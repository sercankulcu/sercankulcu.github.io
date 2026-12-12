# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=4, title='Signed Overflow Of INT_MAX',
         q='On a machine with 32-bit two\'s complement <code>int</code>, what does the C standard say about evaluating <code>INT_MAX + 1</code> at run time?',
         options=['The result wraps around to <code>INT_MIN</code>, as the bit pattern suggests',
                  'The result saturates at <code>INT_MAX</code> and nothing else changes',
                  'The result is implementation-defined, and the compiler must document it',
                  'The behavior is undefined, so the optimizer may assume it never happens'],
         ok=3,
         why='D: signed overflow is undefined behavior, not wrap-around. Only unsigned arithmetic is defined to wrap. Because the compiler may assume signed overflow never occurs, it can delete a bounds check that relies on it, and the program may behave differently at <code>-O0</code> and <code>-O2</code>.'),

    dict(kind='mc', title='Reading A Four-Bit Pattern',
         q='In 4-bit two\'s complement, the place values are -8, 4, 2 and 1. Which value does the pattern <code>1011</code> represent?',
         options=['11, because the bits are read as an unsigned number',
                  '-3, because the top bit is a sign and 011 is three',
                  '-5, because -8 + 2 + 1 gives minus five',
                  '-4, because the bits are flipped and nothing is added'],
         ok=2,
         why='C: in two\'s complement the most significant bit carries a negative weight, so 1011 is -8 + 0 + 2 + 1 = -5. The check: 5 is 0101, flip every bit to 1010 and add one to get 1011. Reading the top bit as a plain sign is sign-magnitude, which gives -3; reading all bits as unsigned gives 11.'),

    dict(kind='mc', title='A Leading Zero',
         q='What happens to the declaration <code>int minutes = 08;</code>?',
         options=['It compiles, and <code>minutes</code> holds the value 8',
                  'It compiles, and <code>minutes</code> holds the value 10',
                  'It does not compile, because 8 is not an octal digit',
                  'It compiles with a warning, and the value is 0'],
         ok=2,
         why='C: in C an integer constant that starts with 0 is octal, and octal digits run from 0 to 7, so <code>08</code> is not a valid constant and the compiler rejects it. With a digit that is valid in octal the mistake is silent: <code>012</code> compiles and means ten. Do not pad decimal constants with zeros.'),

    dict(kind='mc', title='Is Plain char Signed',
         q='A program stores the byte value 200 in a plain <code>char</code> and then tests <code>if (c &gt; 127)</code>. Why does it behave differently on x86 Linux and on ARM Linux?',
         options=['Whether plain <code>char</code> is signed is implementation-defined',
                  'ARM uses sign-magnitude, while x86 uses two\'s complement',
                  'On ARM a <code>char</code> is 16 bits wide, so 200 always fits',
                  'x86 rounds 200 down to 127 when it stores it in a <code>char</code>'],
         ok=0,
         why='A: plain <code>char</code> is signed on x86 Linux, so 200 becomes a negative value and the test is false; on ARM Linux it is unsigned, so the value stays 200 and the test is true. Both use 8-bit bytes and two\'s complement. Use <code>unsigned char</code> for byte values and keep plain <code>char</code> for text.'),

    dict(kind='output', title='Four Ways To Write A Number',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("%d %d %d\n", 012, 0x1F, 0x3A);
    printf("%o %X %x\n", 64u, 255u, 3054u);
    printf("%d\n", 0x10 + 010 + 10);
    printf("%#x %#o\n", 255u, 8u);
    return 0;
}''',
         answer='<pre>10 31 58\n100 FF bee\n34\n0xff 010</pre><p>A leading <code>0</code> means octal, so <code>012</code> is 8 + 2 = 10; <code>0x1F</code> is 16 + 15 = 31 and <code>0x3A</code> is 48 + 10 = 58. <code>%o</code>, <code>%X</code> and <code>%x</code> print the same values in octal, upper-case hex and lower-case hex: 64 is 100 in octal and 3054 is <code>bee</code>. The third line adds 16, 8 and 10. The <code>#</code> flag adds the prefix that marks the base.</p>'),

    dict(kind='output', title='Characters Are Numbers',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("%d %d %d\n", 'A', 'a', '0');
    printf("%c %d %d %c\n", 'A' + 1, '7' - '0', 'a' - 'A', 'q' - 32);
    unsigned char u = 255;
    u = u + 1;
    printf("%d\n", u);
    unsigned char n = (unsigned char)-13;
    printf("%d\n", n);
    return 0;
}''',
         answer='<pre>65 97 48\nB 7 32 Q\n0\n243</pre><p>A character constant is a small integer: in ASCII <code>\'A\'</code> is 65, <code>\'a\'</code> is 97 and <code>\'0\'</code> is 48. So <code>\'A\' + 1</code> is 66, printed with <code>%c</code> as B; <code>\'7\' - \'0\'</code> is the digit value 7; upper and lower case are 32 apart, so <code>\'q\' - 32</code> is Q. Unsigned arithmetic wraps: 256 does not fit in 8 bits and becomes 0. Converting -13 to <code>unsigned char</code> gives 256 - 13 = 243, whose bits are the two\'s complement pattern of -13.</p>'),

    dict(kind='output', title='Two\'s Complement In Eight Bits',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static void bits8(unsigned char v)
{
    for (int bit = 7; bit >= 0; bit--) {
        putchar(((v >> bit) & 1) ? '1' : '0');
    }
    putchar('\n');
}

int main(void)
{
    bits8(13);
    bits8((unsigned char)-13);
    bits8(0x3A);
    bits8((unsigned char)-1);
    return 0;
}''',
         answer='<pre>00001101\n11110011\n00111010\n11111111</pre><p>13 is 8 + 4 + 1. For -13, flip every bit of 00001101 to get 11110010 and add one: 11110011. A hex digit is exactly four bits, so <code>0x3A</code> is 0011 followed by 1010. -1 in two\'s complement has every bit set. The function prints the most significant bit first by shifting each bit down to position 0 and masking it.</p>'),

    dict(kind='classic', title='Why Hexadecimal',
         q='Explain why systems programmers write <code>0xC8</code> rather than 200. Convert <code>0xC8</code> to binary and to decimal, and convert decimal 45 to binary by repeated division.',
         answer='<p>Sixteen is two to the fourth, so one hex digit is exactly four bits, and a byte is always exactly two hex digits. A hex constant can be read as a bit pattern at sight; decimal has no such alignment with the bits.</p><p><code>0xC8</code>: C is 1100 and 8 is 1000, so the byte is 1100 1000. In decimal it is 12 * 16 + 8 = 200.</p><p>45 by repeated division by two: 45 / 2 = 22 r1, 22 / 2 = 11 r0, 11 / 2 = 5 r1, 5 / 2 = 2 r1, 2 / 2 = 1 r0, 1 / 2 = 0 r1. Reading the remainders from last to first gives 101101, that is 32 + 8 + 4 + 1 = 45.</p>'),

    dict(kind='classic', title='Negating In Two\'s Complement',
         q='Write 6 and -6 as 8-bit two\'s complement patterns, showing the negation rule. Then give the two properties that made two\'s complement win over sign-magnitude, and say why <code>INT_MAX + 1</code> still cannot be relied on to give <code>INT_MIN</code>.',
         answer='<p>6 is 0000 0110. Flip every bit: 1111 1001; add one: 1111 1010. Check with the place values: -128 + 64 + 32 + 16 + 8 + 2 = -6.</p><p>Two\'s complement has exactly one zero, while sign-magnitude has two (0000 0000 and 1000 0000). And addition and subtraction work with the same adder circuit for signed and unsigned values, with no special case for the signs. Simpler hardware decided the matter, and since C23 two\'s complement is the only representation the standard allows.</p><p>The bit pattern of <code>INT_MAX + 1</code> would be <code>INT_MIN</code>, but signed overflow is undefined behavior in C. The compiler may assume it never happens and optimize on that basis, so the result can change with the optimization level. Only unsigned arithmetic is defined to wrap.</p>'),

    dict(kind='classic', title='Why 0.1 + 0.2 Is Not 0.3',
         q='<code>0.1 + 0.2 == 0.3</code> evaluates to false. Explain why with the binary representation, say whether this is a flaw in C, and say how two <code>double</code> values should be compared instead. What is special about NaN in a comparison?',
         answer='<p>One tenth in binary is 0.000110011001100... repeating forever, just as one third is 0.333... in decimal. A <code>double</code> keeps 52 bits of fraction, so 0.1, 0.2 and 0.3 are each stored as the nearest representable value. The rounding errors of 0.1 and 0.2 do not cancel, and their sum is a slightly different value from the stored 0.3 (0.30000000000000004 when printed with enough digits).</p><p>It is not a flaw in C: every language that uses IEEE 754 doubles behaves the same way. Compare with a tolerance instead of <code>==</code>, for example <code>fabs(a - b) &lt; tolerance</code>; week 7 shows how to choose a tolerance that scales with the values.</p><p>NaN, the result of an operation such as <code>0.0 / 0.0</code>, is not equal to anything, not even itself, so <code>x != x</code> is true exactly when <code>x</code> is NaN.</p>'),
]
