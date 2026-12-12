# Week 49 study questions: Embedded C and Cross-Compilation.

QUESTIONS = [
    dict(kind='mc', week=49, title='Where Globals Live In The Image',
         q='On a bare-metal Cortex-M target, a program defines the two globals below. Which statement about the firmware image and the startup code is correct?',
         code='static uint32_t boot_marker = 0xDEADBEEF;\nstatic uint32_t counter;',
         options=[
             'Both initial values are stored in flash and startup only copies them to RAM.',
             'Neither is stored in flash, because the hardware initializes RAM at power-on.',
             'The value of counter is stored in flash too, as the zero must be recorded.',
             'The value of boot_marker is stored in flash and copied; counter is just cleared.',
         ], ok=3,
         why='D: <code>boot_marker</code> lives in .data, so its initial value sits in flash and the reset handler copies it to RAM. <code>counter</code> lives in .bss, which takes no space in the image: only its size is recorded and the reset handler clears that much RAM. RAM is not initialized at power-on.'),

    dict(kind='mc', week=49, title='The none In The Triple',
         q='What does the middle part, <code>none</code>, of the cross-compiler name <code>arm-none-eabi-gcc</code> say?',
         options=[
             'No C library is linked, so -nostdlib is always implied.',
             'No floating-point unit exists, so float math is emulated.',
             'No operating system: the vendor/OS field, meaning bare metal.',
             'No optimization by default, so every build behaves like -O0.',
         ], ok=2,
         why='C: a target triple names the architecture (arm), the vendor or operating system (none, so bare metal) and the ABI (eabi, the embedded ABI). No OS means no process loader and no system calls, which selects a freestanding environment. The toolchain still ships a C library (newlib), and the triple says nothing about the FPU or optimization.'),

    dict(kind='mc', week=49, title='printf Links But Prints Nothing',
         q='A first bare-metal program calls <code>printf("hello\\n")</code>. It compiles and links with the newlib that ships with <code>arm-none-eabi-gcc</code>, but nothing appears on the UART. What is the usual reason?',
         options=[
             'newlib\'s printf ends in _write, which the program must supply.',
             'A freestanding compiler silently removes every call to printf.',
             'printf output is kept in flash until the device is restarted.',
             'printf cannot work until the UART register is declared volatile.',
         ], ok=0,
         why='A: newlib provides the formatting, but the last step, writing the bytes somewhere, is a call to <code>_write</code>, which only you can implement for your hardware. With a stub (or a default that does nothing) the program links cleanly and the output vanishes. Supply <code>_write</code> that sends bytes to the UART, or write small output helpers as the worked example does.'),

    dict(kind='mc', week=49, title='The Odd Address Of main',
         q='Under QEMU the worked example prints <code>code address : 0x000000C1</code> for <code>main</code>. An instruction address on this core cannot be odd. What does the odd value mean?',
         options=[
             'The linker misaligned main, and calling it will cause a hard fault.',
             'Bit 0 marks a Thumb function; the code itself starts at 0x000000C0.',
             'Flash is byte-addressed on this chip, so odd code addresses are normal.',
             'QEMU adds one to every guest address that the program prints.',
         ], ok=1,
         why='B: on a Cortex-M the low bit of a function pointer selects the Thumb instruction set, the only one the core runs, so every function pointer is odd and the instruction is at the even address below. The same rule is why the reset handler entry in the vector table is odd. The detail is invisible from C and obvious in the output.'),

    dict(kind='output', week=49, title='Output Without printf',
         q='These are the worked example\'s <code>uart_put_hex</code> and <code>uart_put_uint</code>, with <code>putchar</code> in place of the UART. What does the program print?',
         code=r'''#include <stdio.h>
#include <stdint.h>

static void put_hex(uint32_t v)
{
    fputs("0x", stdout);
    for (int shift = 28; shift >= 0; shift -= 4)
        putchar("0123456789ABCDEF"[(v >> shift) & 0xFu]);
}

static void put_uint(uint32_t v)
{
    char tmp[11]; int i = 0;
    if (v == 0) { putchar('0'); return; }
    while (v > 0) { tmp[i++] = (char)('0' + v % 10); v /= 10; }
    while (i > 0) putchar(tmp[--i]);
}

int main(void)
{
    put_hex(0xDEADBEEFu); putchar(' '); put_hex(255); putchar('\n');
    put_uint(0); putchar(' '); put_uint(4096); putchar(' ');
    put_uint(4294967295u); putchar('\n');
    return 0;
}''',
         answer='<pre>0xDEADBEEF 0x000000FF\n0 4096 4294967295</pre><p><code>put_hex</code> always prints eight digits, taking four bits at a time from the top. <code>put_uint</code> produces the decimal digits from the least significant end into a buffer and prints them in reverse; ten digits are enough for any <code>uint32_t</code>, and zero needs its own case because the loop would print nothing. On a small target such helpers replace <code>printf</code> at a fraction of its size.</p>'),

    dict(kind='output', week=49, title='The Startup Code, Simulated',
         q='This program imitates the reset handler on an array that stands for RAM, which holds garbage (<code>AAAAAAAA</code>) at power-on. Words 0 and 1 are .data, whose initial values are in flash; words 2 to 4 are .bss. What does it print?',
         code=r'''#include <stdio.h>
#include <stdint.h>

static const uint32_t data_load[2] = { 0xDEADBEEFu, 42u }; /* flash */
static uint32_t ram[5] = { 0xAAAAAAAAu, 0xAAAAAAAAu, 0xAAAAAAAAu,
                           0xAAAAAAAAu, 0xAAAAAAAAu };

static void reset(int copy_data, int zero_bss)
{
    if (copy_data)
        for (int i = 0; i < 2; i++) ram[i] = data_load[i];
    if (zero_bss)
        for (int i = 2; i < 5; i++) ram[i] = 0;
    for (int i = 0; i < 5; i++)
        printf("%s%08lX", i ? " " : "", (unsigned long)ram[i]);
    printf("\n");
}

int main(void)
{
    reset(0, 1);           /* someone deleted the copy loop */
    reset(1, 1);
    return 0;
}''',
         answer='<pre>AAAAAAAA AAAAAAAA 00000000 00000000 00000000\nDEADBEEF 0000002A 00000000 00000000 00000000</pre><p>Without the copy loop the initialized globals hold whatever RAM contained, while the zeroed ones look correct. With both loops <code>boot_marker</code> gets 0xDEADBEEF from flash and 42 appears as 0000002A. Only the values of .data have to be stored in flash; for .bss the startup code needs just the start and end addresses.</p>'),

    dict(kind='output', week=49, title='The First Eight Bytes Of The Image',
         q='The first two words of <code>firmware.bin</code> are the initial stack pointer and the reset handler address, stored little-endian. This program writes them out byte by byte, as <code>xxd</code> would show them. What does it print?',
         code=r'''#include <stdio.h>
#include <stdint.h>

int main(void)
{
    const uint32_t vectors[2] = { 0x20010000u, 0x000000C1u };
    for (int w = 0; w < 2; w++)
        for (int b = 0; b < 4; b++)
            printf("%s%02X", (w || b) ? " " : "",
                   (unsigned)((vectors[w] >> (8 * b)) & 0xFFu));
    printf("\n");
    printf("sp=%08lX handler=%08lX thumb=%lu\n",
           (unsigned long)vectors[0],
           (unsigned long)(vectors[1] & ~1u),
           (unsigned long)(vectors[1] & 1u));
    return 0;
}''',
         answer='<pre>00 00 01 20 C1 00 00 00\nsp=20010000 handler=000000C0 thumb=1</pre><p>Little-endian puts the least significant byte first, so 0x20010000, the top of the 64 KB RAM at 0x20000000, appears as <code>00 00 01 20</code>. The processor loads it into SP at reset and then jumps to the second word, whose low bit marks Thumb code. The program builds the bytes with shifts, so its output does not depend on the byte order of the host.</p>'),

    dict(kind='classic', week=49, title='Freestanding Versus Hosted',
         q='What does a freestanding C implementation guarantee, and what does it not? Why does that make <code>&lt;stdint.h&gt;</code> more important on a microcontroller than on a desktop?',
         answer='<p>A freestanding implementation guarantees the language itself and a small set of headers that need no operating system: <code>&lt;stddef.h&gt;</code>, <code>&lt;stdint.h&gt;</code>, <code>&lt;limits.h&gt;</code>, <code>&lt;stdbool.h&gt;</code>, <code>&lt;stdarg.h&gt;</code>, <code>&lt;float.h&gt;</code> and a few more. It does not guarantee <code>printf</code>, <code>malloc</code>, file I/O, or even that <code>main</code> is the entry point: the entry is implementation-defined, and on a Cortex-M it is the reset handler you write.</p><p>A hosted implementation calls <code>main</code> for you and provides the whole library. Toolchains such as arm-none-eabi ship newlib, which fills in part of the library, but anything that needs the outside world (<code>_write</code>, <code>_sbrk</code>) is yours to supply.</p><p><code>&lt;stdint.h&gt;</code> matters more because <code>int</code> may really be 16 bits on a small part, and register layouts and protocols have exact widths. <code>uint32_t</code> and <code>uint8_t</code> say exactly what is meant, on every target.</p>'),

    dict(kind='classic', week=49, title='A Wild Pointer Without An MMU',
         q='On a desktop, writing through a wild pointer usually ends in a segmentation fault. Explain why the same bug is more dangerous on a microcontroller, and what you can do about it.',
         answer='<p>A desktop has a memory management unit: an address that is not mapped into the process faults at once, at the faulting instruction. A typical microcontroller has no MMU (at most a small, optional protection unit), and the whole address space is real: flash, RAM and peripheral registers. A wild write lands on another variable, on the stack, or on a peripheral register, and the program continues. The symptom appears later and elsewhere, perhaps as a reconfigured pin or a corrupted return address.</p><p>Defenses: treat every pointer as unchecked and keep indexes provably in range; avoid dynamic allocation; run the portable logic on the host under AddressSanitizer and a fuzzer before it reaches the device; enable the MPU where there is one, for example to make the bottom of the stack a no-access guard region; and use a debugger with watchpoints to catch the write when it happens.</p>'),

    dict(kind='classic', week=49, title='Lives In RAM, Stored In Flash',
         q='Explain the line <code>.data : { ... } &gt; RAM AT&gt; FLASH</code> in the linker script, how the startup code uses <code>_data_load</code>, <code>_data_start</code> and <code>_data_end</code>, and why <code>reset_handler</code> ends with <code>for (;;) { }</code>.',
         answer='<p><code>.data</code> has two addresses. Its run-time address (<code>&gt; RAM</code>) is where the variables live and where the code refers to them; its load address (<code>AT&gt; FLASH</code>) is where the linker stores the initial values in the image, because RAM is empty at power-on. <code>_data_load = LOADADDR(.data)</code> marks the flash copy, and <code>_data_start</code> and <code>_data_end</code> mark the RAM range.</p><p>These are linker symbols with an address but no storage, so C uses their addresses:</p><pre>uint32_t *src = &amp;_data_load;\nfor (uint32_t *dst = &amp;_data_start; dst &lt; &amp;_data_end; )\n    *dst++ = *src++;</pre><p>Then .bss is cleared the same way, and only after both may C code that uses globals run. <code>main</code> is called from the reset handler, not from an operating system, so there is nowhere to return to: if <code>main</code> ever returns, the loop stops execution from running off into whatever follows in flash.</p>'),
]
