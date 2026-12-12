# Week 52 study questions: Linker Scripts and Firmware Memory Layout.

QUESTIONS = [
    dict(kind='mc', week=52, title='Reading A Linker Symbol',
         q='A linker script defines <code>_data_start = .;</code>. C code declares and uses the symbol as shown. What does the second line do?',
         code='extern uint32_t _data_start;\nuint32_t v = _data_start;',
         options=[
             'It sets v to the address where .data starts.',
             'It fails at link time, because the symbol has no storage.',
             'It sets v to zero, because a symbol without storage has no value.',
             'It sets v to the word stored at that address, not to the address itself.',
         ], ok=3,
         why='D: the linker records only an address, so the declaration describes a variable located at that address. Reading it reads whatever bytes are there. To get the address write <code>&amp;_data_start</code>, or declare the symbol as an array so that the name already is the address.'),

    dict(kind='mc', title='Which Variable Costs Flash And RAM',
         q=r'''Which of these four file-scope definitions takes space both in the flash image and in RAM?''',
         code=r'''static const uint32_t table[16] = { 1, 2, 3 };
static uint8_t  scratch[1024];
static uint32_t marker  = 0xA5A5A5A5u;
static uint32_t counter = 0;''',
         options=[
             r'''<code>table</code>, because its initializer list is copied to RAM.''',
             r'''<code>scratch</code>, because 1024 bytes are reserved in both regions.''',
             r'''<code>marker</code>, whose value is stored in flash and copied to RAM.''',
             r'''<code>counter</code>, because an explicit zero is stored in the image.''',
         ], ok=2,
         why=r'''C: <code>marker</code> is in .data: its initial value is stored in flash (the LMA) and the reset handler copies it to the variable in RAM (the VMA). <code>table</code> is const, so it stays in .rodata in flash and costs no RAM. <code>scratch</code> and <code>counter</code>, even with its explicit zero, go to .bss: only the size is recorded, and the startup code clears that RAM.'''),

    dict(kind='mc', title='What AT> FLASH Says',
         q=r'''In the linker script the .data output section ends with <code>} &gt; RAM AT&gt; FLASH</code>. What does that line say?''',
         options=[
             r'''The section is addressed in RAM, and its bytes are stored in flash.''',
             r'''The section is stored in RAM, and it is executed from flash at reset.''',
             r'''The section goes into RAM if it fits there, and into flash otherwise.''',
             r'''The linker copies the section from flash to RAM before main is called.''',
         ], ok=0,
         why=r'''A: <code>&gt; RAM</code> sets the VMA, the address the code uses for the variables; <code>AT&gt; FLASH</code> sets the LMA, where the initial values are stored in the image. The linker copies nothing at run time: the reset handler does, using <code>_data_load</code>, <code>_data_start</code> and <code>_data_end</code>. There is no fallback: a section that does not fit its region is a link error.'''),

    dict(kind='mc', title='Reading The size Output',
         q=r'''<code>arm-none-eabi-size</code> reports <code>text 1632</code>, <code>data 8</code> and <code>bss 1028</code> for an image. How much flash and how much RAM do these sections use (the stack not counted)?''',
         options=[
             r'''Flash 1632 bytes and RAM 1036 bytes.''',
             r'''Flash 1640 bytes and RAM 1036 bytes.''',
             r'''Flash 1640 bytes and RAM 1028 bytes.''',
             r'''Flash 2668 bytes and RAM 8 bytes.''',
         ], ok=1,
         why=r'''B: .data counts twice. Its initial values are stored in flash (1632 + 8 = 1640) and the variables live in RAM (8 + 1028 = 1036). .bss takes no flash at all. 2668 is the <code>dec</code> column, the plain sum of the three numbers, which is neither figure.'''),

    dict(kind='output', title='The Reset Handler, Simulated',
         q=r'''This program models the reset handler on an array that stands for RAM at power-on (every word 0xEEEEEEEE). <code>ram[0..1]</code> is .data, <code>ram[2..4]</code> is .bss and <code>ram[5]</code> belongs to the stack. What does it print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

static const uint32_t flash_init[] = { 0xA5A5A5A5u, 42u };  /* LMA */
static uint32_t ram[6] = { 0xEEEEEEEEu, 0xEEEEEEEEu, 0xEEEEEEEEu,
                           0xEEEEEEEEu, 0xEEEEEEEEu, 0xEEEEEEEEu };

int main(void)
{
    uint32_t *data_start = &ram[0], *data_end = &ram[2];
    uint32_t *bss_start = &ram[2], *bss_end = &ram[5];
    const uint32_t *src = flash_init;
    for (uint32_t *p = data_start; p < data_end; p++) *p = *src++;
    for (uint32_t *p = bss_start; p < bss_end; p++) *p = 0;
    for (int i = 0; i < 6; i++)
        printf("ram[%d] = 0x%08lX\n", i, (unsigned long)ram[i]);
    printf(".data %d words, .bss %d words\n",
           (int)(data_end - data_start), (int)(bss_end - bss_start));
    return 0;
}''',
         answer=r'''<pre>ram[0] = 0xA5A5A5A5
ram[1] = 0x0000002A
ram[2] = 0x00000000
ram[3] = 0x00000000
ram[4] = 0x00000000
ram[5] = 0xEEEEEEEE
.data 2 words, .bss 3 words</pre><p>The first loop copies the initial values from <code>flash_init</code> (the LMA) into .data (the VMA): 0xA5A5A5A5 and 42, which is 0x2A. The second loop clears .bss. <code>ram[5]</code> lies outside both ranges and keeps whatever was there, just as the stack does. The sizes are pointer differences counted in <code>uint32_t</code> elements, the way <code>_data_end - _data_start</code> is used in the real startup code.</p>'''),

    dict(kind='output', title='Laying Out The Image',
         q=r'''<code>align</code> rounds an address up the way <code>ALIGN(n)</code> does in a linker script. With a .text section of 0x65A bytes, .data of 6 bytes, .bss of 0x403 bytes and a 4 KB stack aligned to 8, what does the program print?''',
         code=r'''#include <stdio.h>

typedef unsigned long addr_t;

static addr_t align(addr_t a, addr_t n)    /* like ALIGN(n) */
{
    return (a + n - 1) & ~(n - 1);
}

int main(void)
{
    addr_t etext = align(0x00000000ul + 0x65Aul, 4); /* .text size */
    addr_t data = 0x20000000ul;
    addr_t edata = align(data + 0x6ul, 4);           /* .data size */
    addr_t ebss = align(edata + 0x403ul, 4);         /* .bss size */
    addr_t stack = align(ebss, 8);
    printf(".text  %08lX..%08lX\n", 0ul, etext);
    printf(".data  %08lX..%08lX  LMA %08lX\n", data, edata, etext);
    printf(".bss   %08lX..%08lX\n", edata, ebss);
    printf("stack  %08lX..%08lX\n", stack, stack + 0x1000ul);
    printf("flash  %lu bytes\n", etext + (edata - data));
    return 0;
}''',
         answer=r'''<pre>.text  00000000..0000065C
.data  20000000..20000008  LMA 0000065C
.bss   20000008..2000040C
stack  20000410..20001410
flash  1636 bytes</pre><p>.text ends at 0x65A, rounded up to 0x65C. The initial values of .data are stored there (the LMA), while the section itself starts at 0x20000000 in RAM; 6 bytes rounded up end at 0x20000008. .bss follows: 0x20000008 + 0x403 = 0x2000040B, rounded to 0x2000040C. The stack needs 8-byte alignment, so it starts at 0x20000410 and ends 0x1000 later. Flash holds .text and the 8 bytes of .data values: 0x65C + 8 = 1628 + 8 = 1636.</p>'''),

    dict(kind='output', title='A Painted Stack Remembers',
         q=r'''The stack is modeled as 16 words painted with a pattern; it grows down from <code>stack[15]</code>. Each call overwrites the words it uses, and <code>used_bytes</code> searches upward from the bottom for the first changed word. What does the program print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#define WORDS 16
#define PAINT 0xC0DEC0DEu
static uint32_t stack[WORDS];        /* stack[0] is the bottom */

static void call_using(int words)    /* the stack grows down */
{
    for (int i = WORDS - words; i < WORDS; i++) stack[i] = 0;
}
static unsigned used_bytes(void)
{
    int i = 0;
    while (i < WORDS && stack[i] == PAINT) i++;
    return (unsigned)(WORDS - i) * 4u;
}

int main(void)
{
    for (int i = 0; i < WORDS; i++) stack[i] = PAINT;
    call_using(3); printf("3 words : %u bytes\n", used_bytes());
    call_using(7); printf("7 words : %u bytes\n", used_bytes());
    call_using(2); printf("2 words : %u bytes\n", used_bytes());
    return 0;
}''',
         answer=r'''<pre>3 words : 12 bytes
7 words : 28 bytes
2 words : 28 bytes</pre><p>A call that needs 3 words changes <code>stack[13..15]</code>: 12 bytes. The call that needs 7 changes <code>stack[9..15]</code>: 28 bytes. The last call uses only 2 words, but nothing repaints the deeper words, so the measurement stays at 28. Painting measures the high-water mark, the deepest the stack has ever been, which is exactly the number needed to size it after running the worst-case workload.</p>'''),

    dict(kind='classic', title='Two Lines Every Script Needs',
         q=r'''Explain what goes wrong without each of these lines in a firmware linker script: (a) <code>KEEP(*(.vectors))</code> in a build that links with <code>--gc-sections</code>; (b) <code>ASSERT(_stack_top &lt;= ORIGIN(RAM) + LENGTH(RAM), "RAM overflow")</code>.''',
         answer=r'''<p>(a) No C code refers to the vector table: the processor reads it directly from address 0. Section garbage collection therefore sees an unused section and discards it. The image links without an error, and the device does not boot. <code>KEEP</code> forbids discarding it, and the table must also come first in .text, or the processor reads the wrong initial stack pointer.</p><p>(b) Without the check, a stack that is too large for the remaining RAM is found only at run time, when it grows into .bss and changes variables silently. The <code>ASSERT</code> fails the link instead: the build breaks rather than the device. When the stack is its own section, GNU ld also reports a region overflow; the assertion matters most when the stack top is only a symbol, such as the end of RAM, which nothing else checks.</p>'''),

    dict(kind='classic', title='LMA And VMA In objdump',
         q=r'''<code>objdump -h</code> prints these rows. Explain each one, and write the reset-handler code that makes .data and .bss valid, with the linker symbols declared as arrays.''',
         code=r'''Idx Name   Size      VMA       LMA
  0 .text  00000660  00000000  00000000
  1 .data  00000008  20000000  00000660
  2 .bss   00000404  20000008  20000008''',
         answer=r'''<p>.text has equal VMA and LMA: the code runs straight from flash where it is stored. .data is addressed at 0x20000000 in RAM, but its 8 bytes of initial values are stored in flash at 0x660, right after .text, because RAM is empty at power-on. .bss starts after .data in RAM; it is NOLOAD, so nothing of it is stored in the file, and its LMA simply equals its VMA.</p><pre>extern uint32_t _data_start[], _data_end[], _data_load[];
extern uint32_t _bss_start[], _bss_end[];
int main(void);

void reset_handler(void)
{
    const uint32_t *src = _data_load;
    uint32_t *dst = _data_start;
    while (dst &lt; _data_end) *dst++ = *src++;   /* LMA -&gt; VMA */
    for (dst = _bss_start; dst &lt; _bss_end; dst++) *dst = 0;
    main();
    for (;;) { }
}</pre><p>Declared as arrays, each symbol name already is its address, so no <code>&amp;</code> is needed and the value cannot be read by mistake.</p>'''),

    dict(kind='classic', title='Measure The Stack, Do Not Guess',
         q=r'''A colleague sets the stack to 1 KB "because the last project used that". Describe how to size the stack with evidence, and name two other defenses against overflow with their cost.''',
         answer=r'''<p>Fill the whole stack region with a known pattern early in the reset handler, run the worst-case workload (deepest call chains, every interrupt nested as deeply as it can), then search from the bottom for the first word whose pattern was overwritten. The distance from there to the top is the high-water mark. Add a margin, set the size, and keep the linker <code>ASSERT</code> so that the regions are checked to fit on every build.</p><p>A canary: one word with a known value at the bottom of the stack, checked periodically. It costs almost nothing, but it detects an overflow only after it has happened. An MPU region with no access just below the stack: the overflow becomes a fault at the moment it happens, at the cost of configuring the MPU and using up one of its regions. Cortex-M has no guard page by default, so without these an overflow runs silently into .bss.</p>'''),
]
