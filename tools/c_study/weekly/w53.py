# Week 53 study questions: Constrained-Resource Programming.

QUESTIONS = [
    dict(kind='output', week=53, title='Q16.16 Fixed-Point Arithmetic',
         q='This program uses the Q16.16 format from the notes, with a 64-bit intermediate in the multiplication. What does it print? Note the last line.',
         code='''#include <stdio.h>
#include <stdint.h>

typedef int32_t q16_t;
#define Q16_SHIFT 16
#define INT_TO_Q16(n) ((q16_t)((n) * (1 << Q16_SHIFT)))

static q16_t q16_mul(q16_t a, q16_t b)
{
    return (q16_t)(((int64_t)a * b) >> Q16_SHIFT);
}

static q16_t q16_div(q16_t a, q16_t b)
{
    return (q16_t)((((int64_t)a) << Q16_SHIFT) / b);
}

static void show(const char *label, q16_t q)
{
    unsigned whole = (unsigned)(q >> Q16_SHIFT);
    unsigned frac  = ((unsigned)(q & 0xFFFF) * 1000u) >> Q16_SHIFT;
    printf("%-6s raw=%ld  %u.%03u\\n", label, (long)q, whole, frac);
}

int main(void)
{
    q16_t a = INT_TO_Q16(3);
    q16_t b = q16_div(INT_TO_Q16(1), INT_TO_Q16(4));
    q16_t c = q16_div(INT_TO_Q16(1), INT_TO_Q16(10));
    show("a", a);
    show("b", b);
    show("a*b", q16_mul(a, b));
    show("a/b", q16_div(a, b));
    show("1/10", c);
    return 0;
}''',
         answer='<pre>a      raw=196608  3.000\nb      raw=16384  0.250\na*b    raw=49152  0.750\na/b    raw=786432  12.000\n1/10   raw=6553  0.099</pre><p>3.0 is 3 * 65536 and 0.25 is 16384. The product of the raw values is a Q32.32 number, so the 64-bit intermediate shifted right by 16 gives 49152, which is 0.75. One tenth is not representable: 65536 / 10 truncates to 6553, which prints as 0.099. All values are non-negative here, so the right shifts are well defined.</p>'),

    dict(kind='classic', week=53, title='Pools Instead Of malloc',
         q='Why do embedded coding standards forbid <code>malloc</code> after initialization, and how does a fixed-block pool solve the problem? What does the pool cost you?',
         answer='<p>The decisive reason is fragmentation: a device that runs for months and allocates and frees varying sizes ends up with free memory in pieces too small to use, and nothing restarts it. A general allocator also has unbounded allocation time, which breaks deadlines, and failure has nowhere to be reported. It is impossible to prove that a general heap cannot run out.</p><p>A fixed-block pool keeps every block the same size on a free list stored inside the free blocks, so any free block satisfies any request. Allocation and release are a few pointer assignments with identical timing and no search or coalescing, and fragmentation cannot happen. The only failure is honest exhaustion: <code>pool_alloc</code> returns NULL.</p><p>The cost is flexibility: variable-sized objects need one pool per size class, spare blocks are wasted memory, and the pool needs a critical section if an interrupt can allocate.</p>'),

    dict(kind='mc', title='What Fits In Q16.16',
         q=r'''A Q16.16 value is an <code>int32_t</code> with 16 integer bits, sign included, and 16 fraction bits. Which of these values cannot be represented?''',
         options=[
             r'''-1.5''',
             r'''1/65536''',
             r'''40000.0''',
             r'''32767.5''',
         ], ok=2,
         why=r'''C: the integer part has 16 bits including the sign, so the range is -32768 up to just below 32768. 40000 is outside it, which is why <code>200 * 200</code> in the notes overflows silently. 32767.5 is 0x7FFF8000 and still fits; -1.5 is an ordinary negative value; 1/65536 is exactly one step, the resolution of the format.'''),

    dict(kind='mc', title='Where To Feed The Watchdog',
         q=r'''A device must reset itself if its software stops doing useful work. Where should the code feed the watchdog?''',
         options=[
             r'''In the SysTick handler, so it is fed on time whatever main does.''',
             r'''In the main loop, and only after the real work has been completed.''',
             r'''In the hard fault handler, so that a crash never causes a reset.''',
             r'''Once at startup, with the longest timeout the hardware supports.''',
         ], ok=1,
         why=r'''B: the watchdog exists to detect that useful work has stopped, so it must be fed from the path that does the work, after the work is done. A timer interrupt keeps firing while the main loop is deadlocked, so the device looks alive and does nothing. Feeding from the fault handler blocks the very recovery the watchdog is for, and feeding once means it fires after the timeout whatever happens.'''),

    dict(kind='mc', title='Why --gc-sections Needs Help',
         q=r'''A build links with <code>-Wl,--gc-sections</code> but without <code>-ffunction-sections -fdata-sections</code>. Only one of the twenty functions in <code>util.c</code> is called. Which of its functions end up in the image?''',
         options=[
             r'''Only the called function; the linker removes the other nineteen.''',
             r'''All twenty, because the whole .text of util.o is one section.''',
             r'''None of them, because the two flag sets must always come together.''',
             r'''Only the called function, but util.c's data is kept in RAM.''',
         ], ok=1,
         why=r'''B: the linker discards whole sections, never parts of them. Without the compiler flags each object file has a single .text section, so calling one function keeps all of them. <code>-ffunction-sections</code> puts every function in its own section, so the unused ones can be dropped; <code>-fdata-sections</code> does the same for data.'''),

    dict(kind='mc', title='wfi In The Idle Loop',
         q=r'''An interrupt-driven device changes its idle loop from <code>while (!work_pending) { }</code> to executing <code>wfi</code> whenever there is no work. What does this gain?''',
         options=[
             r'''Interrupts are taken sooner, because wfi shortens their latency.''',
             r'''The core sleeps until an interrupt instead of burning full current.''',
             r'''The watchdog is paused while the core waits for the next interrupt.''',
             r'''Interrupts are masked while waiting, so no race can happen there.''',
         ], ok=1,
         why=r'''B: <code>wfi</code> halts the core until an interrupt arrives, while a busy-wait draws full current doing nothing; on a battery that is the difference between weeks and years. It does not make interrupts faster (waking takes a little time), it does not pause the watchdog, and it does not mask interrupts: an interrupt is exactly what wakes it.'''),

    dict(kind='output', title='The Free List Is A Stack',
         q=r'''This is the fixed-block pool from the notes with four blocks; <code>id</code> prints a block's index, or -1 for NULL. The loop at the start of <code>main</code> frees blocks 0 to 3 to build the free list. What does the program print?''',
         code=r'''#include <stdio.h>
#define BLOCKS 4
typedef union Block { union Block *next; char data[32]; } Block;
static Block pool[BLOCKS];
static Block *head;                 /* the free list */

static void pool_free(Block *b) { b->next = head; head = b; }
static Block *pool_alloc(void)
{
    Block *b = head;
    if (b != NULL) head = b->next;
    return b;
}
static int id(const Block *b) { return b ? (int)(b - pool) : -1; }

int main(void)
{
    for (int i = 0; i < BLOCKS; i++) pool_free(&pool[i]);
    Block *a = pool_alloc(), *b = pool_alloc(), *c = pool_alloc();
    printf("a=%d b=%d c=%d\n", id(a), id(b), id(c));
    pool_free(b);
    Block *d = pool_alloc(), *e = pool_alloc(), *f = pool_alloc();
    printf("d=%d e=%d f=%d\n", id(d), id(e), id(f));
    return 0;
}''',
         answer=r'''<pre>a=3 b=2 c=1
d=2 e=0 f=-1</pre><p>Each <code>pool_free</code> pushes onto the head, so after the loop the head is block 3 and allocation returns 3, 2 and 1. Freeing <code>b</code> puts block 2 back on top, so <code>d</code> gets 2 again. <code>e</code> gets the last free block, 0, and <code>f</code> finds the list empty and gets NULL. The link lives inside the free block itself (the union), so the list costs no extra memory, and each operation is two pointer assignments with no search.</p>'''),

    dict(kind='output', title='Printing Q16.16 Without Floating Point',
         q=r'''<code>put_q16</code> prints a Q16.16 value with three decimals using integer arithmetic only, as in the notes. What does the program print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

typedef int32_t q16_t;               /* Q16.16 */

static void put_q16(q16_t q)
{
    if (q < 0) { putchar('-'); q = -q; }
    unsigned frac = ((unsigned)(q & 0xFFFF) * 1000u) >> 16;
    printf("%ld.%03u\n", (long)(q >> 16), frac);
}

int main(void)
{
    const q16_t v[] = { 163840, -98304, 3277, 655, 65535 };
    for (int i = 0; i < 5; i++) {
        printf("%7ld -> ", (long)v[i]);
        put_q16(v[i]);
    }
    return 0;
}''',
         answer=r'''<pre> 163840 -&gt; 2.500
 -98304 -&gt; -1.500
   3277 -&gt; 0.050
    655 -&gt; 0.009
  65535 -&gt; 0.999</pre><p>163840 is 2 &times; 65536 + 32768, so 2.500. For -98304 the sign is printed first and 98304 is 1.5. 3277 &times; 1000 / 65536 is 50.003, so the fraction is 050. For 655 the result is 9.99, truncated to 9; <code>%03u</code> supplies the leading zeros, without which 0.009 would print as 0.9. 65535 gives 999.98, which is truncated to 0.999: the conversion never rounds up.</p>'''),

    dict(kind='classic', title='Fixed Point Or Float',
         q=r'''A Cortex-M3 without an FPU runs a PID control step 1000 times a second on sensor readings between 0 and 500. Argue for fixed point or floating point, choose a Q format, and say what you must check.''',
         answer=r'''<p>Fixed point. Without an FPU every <code>float</code> operation is a soft-float library call of around a hundred cycles, the library adds two to six kilobytes of flash, and its timing varies with the operands. A Q16.16 multiplication is a few cycles with constant timing and needs no library.</p><p>The range is known, so Q16.16 fits: values up to 500 leave plenty of room below 32768, and the resolution is 1/65536 everywhere. Multiplication must use the 64-bit intermediate, <code>((int64_t)a * b) &gt;&gt; 16</code>, or it overflows already at products of about 0.5.</p><p>What to check: the integral term, which grows with every step and can leave the range unless it is clamped (anti-windup); every product that could exceed 32767; and that 1/65536 is fine enough for the smallest gain used. Floating point is the better choice when the range is not known in advance or when the part has an FPU.</p>'''),

    dict(kind='classic', title='A Crash Log That Survives Reset',
         q=r'''A device in the field sometimes resets after a hard fault, and nobody can attach a debugger to it. What should the fault handler record, where should it keep the record, and how must the startup code and the linker script cooperate?''',
         answer=r'''<p>On a fault the processor stacks eight registers. The handler records a magic number, the faulting PC (<code>frame[6]</code>), the LR (<code>frame[5]</code>) and the PSR (<code>frame[7]</code>), increments a counter, and then resets the device.</p><p>The record must live in RAM that survives the reset: not in .bss, which the startup code clears, and not in .data, which is overwritten by the copy from flash. The linker script gives it its own NOLOAD section, and the startup loops skip that range.</p><p>On the next boot the program checks the magic number. If it is there, it reports the PC over the UART or into its log and clears the magic. The PC, looked up in the map file or with <code>addr2line</code>, usually points to the faulty function. (Reading the stack pointer reliably needs a small naked assembly stub in real code, as the notes point out.)</p>'''),
]
