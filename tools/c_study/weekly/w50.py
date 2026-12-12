# Week 50 study questions: Memory-Mapped I/O and Hardware Registers.

QUESTIONS = [
    dict(kind='mc', week=50, title='Clearing A Write-One-To-Clear Flag',
         q='The manual says bit 4 of <code>ICR</code> is write-one-to-clear and other bits of the same register are also write-one-to-clear flags. A colleague writes the line below to acknowledge only that interrupt. What is wrong with it?',
         code='UART0->ICR |= ICR_RXIC;   /* ICR_RXIC is bit 4 */',
         options=[
             'The |= operator is not allowed on a volatile register object.',
             'It reads every pending flag, and writing them back clears them too.',
             'It writes a zero to bit 4, so the flag is never cleared at all.',
             'Nothing is wrong, because read-modify-write preserves the other bits.',
         ], ok=1,
         why='B: for a write-one-to-clear register the read returns every pending flag, and writing that value back writes a 1 to each of them. The correct code writes only the bit you mean: <code>UART0-&gt;ICR = ICR_RXIC;</code>. The usual preserve-the-others reasoning is backwards for these registers.'),

    dict(kind='mc', title='The Loop That Hangs Only At -O2',
         q=r'''A driver polls the flag register through the macro below. The debug build at <code>-O0</code> works, but the release build at <code>-O2</code> hangs the first time the transmit FIFO is full. Why?''',
         code=r'''#define UART_FR (*(uint32_t *)0x4000C018)
while (UART_FR & (1u << 5)) { }   /* wait while TXFF */''',
         options=[
             r'''At -O2 the loop is moved after the next write to the data register.''',
             r'''The load is hoisted out of the empty loop and a stale copy is tested.''',
             r'''At -O2 the cast from an integer to a pointer is dropped as undefined.''',
             r'''The hardware clears bit 5 too quickly for an optimized loop to see.''',
         ], ok=1,
         why=r'''B: without <code>volatile</code> the compiler may assume that nothing in the empty loop body changes the object, so it loads the register once and tests the copy in a CPU register forever. At <code>-O0</code> every access goes to memory anyway, which hides the bug. The fix is <code>*(volatile uint32_t *)</code>. Reordering is not the problem here, and if the bit really cleared, a real read would see it.'''),

    dict(kind='mc', title='One Reserved Word Too Few',
         q=r'''In a struct overlay for a UART, the gap between <code>RSR</code> (offset 0x004) and <code>FR</code> (offset 0x018) is declared as <code>uint32_t reserved0[3];</code> instead of <code>[4]</code>. What happens?''',
         options=[
             r'''The compiler inserts the missing word itself, so the offsets stay right.''',
             r'''Only FR is wrong; padding realigns the members that come after it.''',
             r'''FR and every register after the gap are addressed 4 bytes too low.''',
             r'''The program does not compile, because the struct size is now wrong.''',
         ], ok=2,
         why=r'''C: the compiler places the members one after another and knows nothing about the hardware map, so a short gap moves <code>FR</code> to 0x014 and every later register by the same 4 bytes, without any warning. No padding is inserted between <code>uint32_t</code> members, and nothing checks the size unless you write <code>static_assert(offsetof(UART_Type, FR) == 0x18, "FR")</code>.'''),

    dict(kind='mc', title='Is volatile Enough For The Device',
         q=r'''A manual says that a write to the control register must complete before the next access to the data register. Both registers are declared <code>volatile</code>. What may still be needed on a core with a write buffer?''',
         options=[
             r'''Nothing, because volatile also orders the accesses inside the processor.''',
             r'''A memory barrier such as <code>__DSB()</code> between the two accesses.''',
             r'''Declaring the pointer to the struct volatile as well as its members.''',
             r'''Building at -O0, so that the compiler cannot reorder the two accesses.''',
         ], ok=1,
         why=r'''B: <code>volatile</code> constrains the compiler only: every access is emitted, in source order. The processor may still buffer or delay the write. Where the manual demands a completed write, a barrier instruction is needed in addition. A volatile pointer adds nothing new, and <code>-O0</code> also affects only the compiler.'''),

    dict(kind='output', title='Read-Modify-Write Versus Assignment',
         q=r'''The line control register holds several fields. The program models one read of it and two ways of setting the word length and the FIFO enable bit. What does it print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

#define WLEN_MASK (3u << 5)
#define WLEN_8    (3u << 5)
#define FEN       (1u << 4)

int main(void)
{
    uint32_t lcrh = 0x4Bu;              /* value read from LCRH */
    uint32_t rmw = lcrh;
    rmw &= ~WLEN_MASK;                  /* clear the field */
    rmw |= WLEN_8 | FEN;                /* set the new value */
    uint32_t assigned = WLEN_8 | FEN;   /* plain assignment */
    printf("before   0x%02X\n", (unsigned)lcrh);
    printf("rmw      0x%02X\n", (unsigned)rmw);
    printf("assigned 0x%02X\n", (unsigned)assigned);
    printf("lost     0x%02X\n", (unsigned)(rmw & ~assigned));
    return 0;
}''',
         answer=r'''<pre>before   0x4B
rmw      0x7B
assigned 0x70
lost     0x0B</pre><p>0x4B is 0100 1011, so bits 0, 1, 3 and 6 are set. Clearing the WLEN field (bits 5 and 6, mask 0x60) leaves 0x0B, and setting <code>WLEN_8 | FEN</code> (0x70) gives 0x7B. A plain assignment writes 0x70 and clears bits 0, 1 and 3, which belong to other fields: that is the "lost" value 0x0B. This is why one field is changed with read-modify-write.</p>'''),

    dict(kind='output', title='Checking An Overlay With offsetof',
         q=r'''Two register overlays differ only in the reserved array after <code>RSR</code>. What does the program print? (<code>%#x</code> prints a hexadecimal number with a <code>0x</code> prefix.)''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#define OFF(T, m) ((unsigned)offsetof(T, m))
typedef struct {
    volatile uint32_t DR, RSR;
    uint32_t reserved0[4];          /* 0x008-0x014 */
    volatile uint32_t FR;           /* 0x018 */
    uint32_t reserved1;             /* 0x01C */
    volatile uint32_t ILPR, IBRD;   /* 0x020, 0x024 */
} Good;
typedef struct {
    volatile uint32_t DR, RSR;
    uint32_t reserved0[3];          /* one word short */
    volatile uint32_t FR;
    uint32_t reserved1;
    volatile uint32_t ILPR, IBRD;
} Bad;

int main(void)
{
    printf("good FR=%#x IBRD=%#x\n", OFF(Good, FR), OFF(Good, IBRD));
    printf("bad  FR=%#x IBRD=%#x\n", OFF(Bad, FR), OFF(Bad, IBRD));
    return 0;
}''',
         answer=r'''<pre>good FR=0x18 IBRD=0x24
bad  FR=0x14 IBRD=0x20</pre><p>In <code>Good</code>, DR is at 0, RSR at 4, the four reserved words cover 0x08 to 0x14, so FR is at 0x18, as the manual says, and IBRD at 0x24. With one reserved word fewer, FR lands at 0x14 and every later register moves 4 bytes down. Neither version produces a warning; a <code>static_assert</code> on each offset turns the check into something the compiler does on every build.</p>'''),

    dict(kind='output', title='A Read That Removes The Byte',
         q=r'''<code>read_dr</code> models a UART data register: each read takes one byte out of the receive FIFO, and it returns -1 when the FIFO is empty. What does the program print?''',
         code=r'''#include <stdio.h>

static const char fifo[] = "ABCDEF";   /* bytes waiting */
static int pos;

static int read_dr(void)               /* each read pops a byte */
{
    return fifo[pos] ? fifo[pos++] : -1;
}

int main(void)
{
    int c;
    printf("buggy:");
    while (read_dr() != -1) {
        c = read_dr();
        printf(" %c", c);
    }
    pos = 0;                           /* refill the FIFO */
    printf("\nfixed:");
    while ((c = read_dr()) != -1) printf(" %c", c);
    printf("\n");
    return 0;
}''',
         answer=r'''<pre>buggy: B D F
fixed: A B C D E F</pre><p>In the buggy loop the condition reads a byte and throws it away, and the body reads the next one. A, C and E are consumed by the test, so only B, D and F are printed; the seventh read finds the FIFO empty and ends the loop. The fixed loop reads once into a variable and uses that value. A register read can have a side effect, so a "redundant" read is not redundant.</p>'''),

    dict(kind='classic', title='From A Register Table To C',
         q=r'''The manual says: <code>UARTFR</code> is at offset 0x018 of the UART at 0x4000C000; bit 7 is TXFE, bit 5 TXFF, bit 4 RXFE and bit 3 BUSY, all read-only. Write macro definitions for the register and its bits, and a function <code>bool uart_tx_full(void)</code>. Say what makes each part correct.''',
         answer=r'''<pre>#define UART0_BASE 0x4000C000u
#define UART_FR (*(volatile uint32_t *)(UART0_BASE + 0x018u))
#define FR_BUSY (1u &lt;&lt; 3)
#define FR_RXFE (1u &lt;&lt; 4)
#define FR_TXFF (1u &lt;&lt; 5)
#define FR_TXFE (1u &lt;&lt; 7)

bool uart_tx_full(void)
{
    return (UART_FR &amp; FR_TXFF) != 0;
}</pre><p>The address is base plus offset, exactly as in the manual. The pointer type is <code>volatile uint32_t *</code>: the register is 32 bits wide and changes without the program writing it, so every read in the source must really happen. The bit masks are unsigned constants (<code>1u</code>), so even a shift into bit 31 is well defined. The function only reads; FR is read-only, so writing it would be ignored at best. In the struct-overlay style the same register is a member <code>FR</code>, and <code>static_assert(offsetof(UART_Type, FR) == 0x18, "FR")</code> proves its place.</p>'''),

    dict(kind='classic', title='Review This Driver',
         q=r'''The overlay members below are all <code>volatile</code>. Find three defects in this driver code and give the corrected version.''',
         code=r'''void uart_init(void)
{
    UART0->CTL  = CTL_UARTEN | CTL_TXE | CTL_RXE;
    UART0->IBRD = 10;
    UART0->FBRD = 54;
    UART0->LCRH = LCRH_WLEN_8;
}

bool uart_getc(char *out)
{
    if ((UART0->DR & 0xFFu) == 0) return false;
    *out = (char)(UART0->DR & 0xFFu);
    return true;
}''',
         answer=r'''<p>(1) The UART is enabled first and configured afterwards, so it runs for a while with the old settings. Disable, configure, enable last. (2) <code>LCRH</code> is assigned, which writes zeros into every other field and into the reserved bits; change one field with read-modify-write. (3) <code>uart_getc</code> reads <code>DR</code> twice. The first read already removes a byte from the FIFO, so every other byte is lost, and a received zero byte is taken as "nothing there". Test the RXFE flag instead and read <code>DR</code> once.</p><pre>void uart_init(void)
{
    UART0-&gt;CTL = 0;                       /* disable */
    UART0-&gt;IBRD = 10;
    UART0-&gt;FBRD = 54;
    uint32_t v = UART0-&gt;LCRH;
    v &amp;= ~LCRH_WLEN_MASK;
    v |= LCRH_WLEN_8;
    UART0-&gt;LCRH = v;
    UART0-&gt;CTL = CTL_UARTEN | CTL_TXE | CTL_RXE;   /* enable last */
}

bool uart_getc(char *out)
{
    if (UART0-&gt;FR &amp; FR_RXFE) return false;     /* FIFO empty */
    *out = (char)(UART0-&gt;DR &amp; 0xFFu);        /* one read */
    return true;
}</pre>'''),

    dict(kind='classic', title='Macros Or A Struct Overlay',
         q=r'''Compare the two styles of register definition from the notes. Give two advantages of the struct overlay, one risk that comes with it, and say where <code>volatile</code> goes.''',
         answer=r'''<p>In the macro style each register is an expression such as <code>(*(volatile uint32_t *)(BASE + 0x018))</code>. It is simple and many vendor headers use it, but a macro has no type and no scope, and a debugger cannot show it.</p><p>The struct overlay describes the whole peripheral as a type whose members are the registers in address order, plus one macro that casts the base address to a pointer. Its advantages: accesses are type-checked, the registers of one peripheral are grouped, several instances (UART0, UART1) share one type, and GDB prints the peripheral as a named structure (<code>print/x *UART0</code>).</p><p>The risk is the layout: the reserved members must reproduce every gap in the hardware map. One wrong gap silently shifts all later registers, so check each offset with <code>offsetof</code> and <code>static_assert</code>. <code>volatile</code> goes on each member (marking the pointed-to type would also work); putting it on the members documents that every one of them is hardware.</p>'''),
]
