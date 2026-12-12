# Study questions for "Programming with C", week 25.
# The first entries are copied unchanged from part2.py.

QUESTIONS = [
    dict(kind='output', week=25, title='Flags And Precedence',
         q='What does this program print?',
         code='''#include <stdio.h>

#define FLAG_READ  (1u << 0)
#define FLAG_WRITE (1u << 1)
#define FLAG_EXEC  (1u << 2)

int main(void)
{
    unsigned flags = 0;

    flags |= FLAG_READ | FLAG_EXEC;
    printf("%u\\n", flags);
    flags ^= FLAG_READ;
    flags &= ~FLAG_EXEC;
    flags |= FLAG_WRITE;
    printf("%u\\n", flags);
    printf("%d\\n", (flags & FLAG_WRITE) != 0);
    printf("%d\\n", (flags & (FLAG_READ | FLAG_WRITE)) == (FLAG_READ | FLAG_WRITE));
    printf("%u\\n", flags & FLAG_WRITE == 0);
    return 0;
}
''',
         answer='<pre>5\n2\n1\n0\n0\n</pre><p>Set gives 0101 = 5. Toggling READ gives 0100, clearing EXEC gives 0000, and setting WRITE gives 0010 = 2. WRITE is set (1). Comparing against the whole mask tests "all of them", and READ is missing (0). The last line parses as <code>flags &amp; (FLAG_WRITE == 0)</code>, that is <code>flags &amp; 0</code>, which is always 0 even though the bit is set; the comparison needs parentheses.</p>'),

    dict(kind='mc', title='Bitwise Or Logical AND',
         q='What are the values of <code>1 &amp; 2</code> and <code>1 &amp;&amp; 2</code>?',
         options=['Both are 1, because both operands are non-zero values',
                  '<code>1 &amp; 2</code> is 0 and <code>1 &amp;&amp; 2</code> is 1',
                  '<code>1 &amp; 2</code> is 3 and <code>1 &amp;&amp; 2</code> is 1',
                  'Both are 0, because 1 and 2 share no set bit at all'],
         ok=1,
         why='B: <code>&amp;</code> works on each bit: 01 AND 10 is 00, so the result is 0. <code>&amp;&amp;</code> treats each operand as true or false and yields 0 or 1; both are non-zero, so the result is 1. C confuses AND with OR (1 | 2 is 3). Mixing the two operators compiles without complaint, which is why it is a common bug.'),

    dict(kind='mc', title='Shifting By 32',
         q='<code>uint32_t x = 1;</code> What does the C standard say about <code>x &lt;&lt; 32</code>?',
         options=['The result is 0, because every bit has been shifted out of the value',
                  'The result is 1, because the count is taken modulo the type width',
                  'The behavior is undefined, since the count equals the type width',
                  'The result is the 64-bit value 4294967296, as the type is widened'],
         ok=2,
         why='C: shifting by the width of the (promoted) type or more is undefined behavior. On x86 the hardware uses only the low five bits of the count, so you will often see 1, which is why B looks plausible, but nothing guarantees it, and the optimizer may assume it never happens. <code>uint32_t</code> is not widened to 64 bits. Guard the shift count.'),

    dict(kind='mc', title='What v &amp; (v - 1) Does',
         q='For <code>unsigned v = 0x58;</code> (binary 0101 1000), what is <code>v &amp; (v - 1)</code>?',
         options=['0x50, the value with its lowest set bit cleared',
                  '0x57, the value with its low bits all set to one',
                  '0x08, the lowest set bit isolated on its own here',
                  '0x00, because v and v - 1 never share any bits'],
         ok=0,
         why='A: v - 1 is 0101 0111: the lowest set bit (bit 3) becomes 0 and every bit below it becomes 1, while the higher bits stay. ANDing with v keeps only the higher bits, 0101 0000 = 0x50. 0x57 is v - 1 itself, and isolating the lowest bit is <code>v &amp; -v</code>. Kernighan\'s popcount repeats this step once per set bit.'),

    dict(kind='mc', title='Bit-Fields For A Packet Header',
         q='Why should a bit-field structure not be used to read the header of a network packet directly from its bytes?',
         options=['Bit-fields may only be declared with the type plain <code>int</code>',
                  'Reading a bit-field is much slower than a shift and a mask',
                  'The order and packing of the fields are not fixed by the standard',
                  'A bit-field cannot hold a value that is wider than four bits'],
         ok=2,
         why='C: the standard leaves to the implementation whether fields are allocated from the low or the high end of a unit, whether a field may straddle units, and the alignment of the unit, so two compilers can lay out the same declaration differently. An external format needs explicit shifts and masks. Bit-fields should be declared <code>unsigned</code> (A is backwards), their speed is not the issue, and a field can be much wider than four bits.'),

    dict(kind='output', title='Packing A Color',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdint.h>

int main(void)
{
    uint8_t r = 255, g = 128, b = 64;
    uint32_t rgb = ((uint32_t)r << 16) | ((uint32_t)g << 8) | b;

    printf("%06X\n", (unsigned)rgb);
    printf("%u %u %u\n", (unsigned)((rgb >> 16) & 0xFF),
           (unsigned)((rgb >> 8) & 0xFF), (unsigned)(rgb & 0xFF));
    printf("%X\n", (unsigned)(rgb >> 8));
    rgb &= ~(uint32_t)0xFF00;
    rgb |= (uint32_t)0x11 << 8;
    printf("%06X\n", (unsigned)rgb);
    return 0;
}
''',
         answer='<pre>FF8040\n255 128 64\nFF80\nFF1140\n</pre><p>Each component is shifted into its own byte and the three are combined with OR. Unpacking shifts the field down and masks off everything above it. Without the mask, <code>rgb &gt;&gt; 8</code> still carries the red bits above the green ones (FF80). To replace the green field, first clear its bits with an inverted mask, then OR in the new value at the same position.</p>'),

    dict(kind='output', title='Counting And Masking Bits',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int popcount(unsigned v)
{
    int count = 0;
    while (v != 0) {
        v &= v - 1;          /* clears the lowest set bit */
        count++;
    }
    return count;
}

int main(void)
{
    printf("%d %d %d\n", popcount(0xF0u), popcount(0x8001u),
           popcount(0xFFFFu));
    printf("%X %X\n", (1u << 5) - 1, 0xABCDu & ((1u << 8) - 1));
    unsigned f = 0x6u, m = 0x3u;
    printf("%d %d\n", (f & m) != 0, (f & m) == m);
    return 0;
}
''',
         answer='<pre>4 2 16\n1F CD\n1 0\n</pre><p>Each pass of <code>v &amp;= v - 1</code> clears one set bit, so the loop runs once per 1 bit: four passes for 0xF0 and only two for 0x8001, although its highest bit is bit 15. <code>(1u &lt;&lt; n) - 1</code> is a mask of the low n bits: 0x1F for five bits, and ANDing with 0xFF keeps the low byte, 0xCD. 0110 &amp; 0011 is 0010: non-zero, so "any" of the two bits is set, but not equal to the mask, so not "all".</p>'),

    dict(kind='classic', title='Four Bit Helpers',
         q='Write four small functions on <code>uint32_t</code>: <code>bit_set</code>, <code>bit_clear</code>, <code>bit_toggle</code> (each returns the new value) and <code>bit_test</code> (returns <code>bool</code>), each taking a bit number <code>n</code>. What must be true of <code>n</code>?',
         answer='<pre>uint32_t bit_set(uint32_t x, unsigned n)    { return x |  (UINT32_C(1) &lt;&lt; n); }\nuint32_t bit_clear(uint32_t x, unsigned n)  { return x &amp; ~(UINT32_C(1) &lt;&lt; n); }\nuint32_t bit_toggle(uint32_t x, unsigned n) { return x ^  (UINT32_C(1) &lt;&lt; n); }\nbool     bit_test(uint32_t x, unsigned n)   { return (x &gt;&gt; n) &amp; 1u; }</pre><p>OR with a 1 forces the bit on, AND with the inverted mask forces it off, XOR flips it, and shifting the bit down and masking with 1 tests it. <code>n</code> must be below 32: shifting by the width or more is undefined, so a caller passing an untrusted number must check it, or the functions can <code>assert(n &lt; 32)</code>. The mask is built in the 32-bit unsigned type, never as a plain <code>1 &lt;&lt; n</code>, which is a signed <code>int</code> and overflows at bit 31.</p>'),

    dict(kind='classic', title='Clearing With A Narrow Mask',
         q='<code>uint64_t x = 0xFFFFFFFFFFFFFFFF; x &amp;= ~MASK;</code> with <code>#define MASK 0x10u</code> leaves <code>x</code> as 0x00000000FFFFFFEF instead of 0xFFFFFFFFFFFFFFEF. Explain why and fix it.',
         answer='<p><code>MASK</code> is an <code>unsigned int</code>, 32 bits on common platforms, so <code>~MASK</code> is computed in 32 bits: 0xFFFFFFEF. Only then is it converted to <code>uint64_t</code> for the AND, and the conversion fills the upper 32 bits with zeros. ANDing with those zeros clears the whole upper half of <code>x</code>.</p><p>Build the mask in the type of the value before inverting it: <code>x &amp;= ~(uint64_t)MASK;</code>, or define the mask with <code>UINT64_C(0x10)</code>. The same trap appears with any mask narrower than the variable, so write masks in the variable\'s type.</p>'),

    dict(kind='classic', title='Why Unsigned For Bits',
         q='What is the difference between an arithmetic and a logical right shift, and what does C say about <code>-16 &gt;&gt; 2</code>? Give the three reasons bit manipulation should be done on unsigned types.',
         answer='<p>A logical right shift fills the vacated high bits with zeros; an arithmetic shift copies the sign bit into them, so that a negative number stays negative (-16 &gt;&gt; 2 gives -4). For a negative signed value C leaves the choice to the implementation, so <code>-16 &gt;&gt; 2</code> is implementation-defined; mainstream compilers give -4, but portable code may not rely on it.</p><p>The three reasons: right shift of a negative value is implementation-defined; left shift of a negative value, or a left shift that moves a 1 into or past the sign bit, is undefined; and signed overflow in the arithmetic around the bits is undefined. None of these exist for unsigned types, where every shift below the width and every wrap-around is fully defined. When a value is a row of bits, signedness has no meaning, so use <code>unsigned</code> or <code>uint32_t</code>.</p>'),
]
