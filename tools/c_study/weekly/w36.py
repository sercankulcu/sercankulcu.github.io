# -*- coding: utf-8 -*-
CODE_36 = r'''#include <stdio.h>
#include <limits.h>

static int add_fits(int a, int b)
{
    if (b > 0 && a > INT_MAX - b) return 0;
    if (b < 0 && a < INT_MIN - b) return 0;
    return 1;
}

int main(void)
{
    printf("%d\n", add_fits(INT_MAX, 1));
    printf("%d\n", add_fits(INT_MAX, -1));
    printf("%d\n", add_fits(INT_MIN, -1));
    printf("%d\n", add_fits(INT_MIN, 1));
    printf("%d\n", add_fits(5, 6));

    unsigned int u = UINT_MAX;
    u = u + 1;
    printf("%u\n", u);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=36, title='Checking Before Adding',
         q='What does this program print? (<code>INT_MAX</code> and <code>INT_MIN</code> are the largest and smallest <code>int</code> values.)',
         code=CODE_36,
         answer='<pre>0\n1\n0\n1\n1\n0</pre><p><code>add_fits</code> tests the operands against the limits before any addition happens, so no signed overflow ever occurs. <code>INT_MAX + 1</code> and <code>INT_MIN + (-1)</code> are refused (0), the other sums fit (1). The last line is <code>0</code> because unsigned arithmetic is defined to wrap around modulo 2 to the power of the width.</p>'),
    dict(kind='mc', week=36, title='A Check the Optimizer Removes',
         q='A function contains <code>if (a + b &lt; a) return ERROR;</code> to detect overflow of the <code>int</code> sum <code>a + b</code>, with <code>b</code> known to be non-negative. Why may an optimizing compiler delete it?',
         options=['Signed overflow is undefined, so the compiler may assume it never happens and treat the test as always false.',
                  'Signed overflow is implementation-defined, and the compiler documents that it wraps, so the test is redundant.',
                  'The comparison of two <code>int</code> values is unspecified, so the compiler may pick either result.',
                  'The expression <code>a + b</code> is promoted to <code>unsigned</code>, so it can never be smaller than <code>a</code>.'],
         ok=0,
         why='A: overflow of a signed addition is undefined behavior, so the compiler reasons as if it cannot occur; for non-negative <code>b</code> the sum is then never less than <code>a</code> and the branch is dead code. The check must come before the operation, for example by comparing <code>a</code> with <code>INT_MAX - b</code>.'),
    dict(kind='mc', week=36, title='Which Category Is It',
         q='Which of these is <em>implementation-defined</em> behavior, rather than unspecified or undefined behavior?',
         options=['The order in which the arguments of one function call are evaluated',
                  'Whether plain <code>char</code> is a signed or an unsigned type',
                  'Shifting a <code>uint32_t</code> value left by 32 bit positions',
                  'Reading a local <code>int</code> before any value is stored in it'],
         ok=1,
         why='B: the signedness of plain <code>char</code> is chosen by each implementation and documented, so you can look it up and rely on it for that platform. Argument evaluation order is unspecified: several orders are allowed and nothing records which one is used. A shift by the full width and a read of an uninitialized local are undefined: the standard places no requirement on the program at all.'),
    dict(kind='mc', week=36, title='Reading the Bits of a Float',
         q='Which statement copies the bit pattern of <code>float f</code> into <code>uint32_t u</code> in a way that the standard defines?',
         options=['<code>u = (uint32_t)f;</code>',
                  '<code>u = *(uint32_t *)&amp;f;</code>',
                  '<code>u = *(uint32_t *)(void *)&amp;f;</code>',
                  '<code>memcpy(&amp;u, &amp;f, sizeof u);</code>'],
         ok=3,
         why='D: <code>memcpy</code> copies bytes, and accessing any object as bytes is always allowed; compilers turn this small copy into a single register move. Options B and C read a <code>float</code> through a <code>uint32_t</code> lvalue, which breaks the strict aliasing rule; going through <code>void *</code> changes nothing. Option A converts the <em>value</em> 1.5 to 1, it does not reinterpret the bits.'),
    dict(kind='mc', week=36, title='Copying Inside One Array',
         q='To drop the first character of the string in <code>char buf[64]</code>, a programmer writes <code>memcpy(buf, buf + 1, strlen(buf));</code>. What is wrong with it?',
         options=['Nothing, because <code>memcpy</code> copies left to right and so overlap is harmless',
                  'The call does not compile, because source and destination are the same array',
                  'The regions overlap, and <code>memcpy</code> promises with <code>restrict</code> that they do not',
                  'The terminating null byte is not copied, so the result is no longer a string'],
         ok=2,
         why='C: the parameters of <code>memcpy</code> are <code>restrict</code>-qualified, so overlapping regions are undefined behavior with no diagnostic; an implementation may copy in any order or in blocks. <code>memmove</code> is the function for overlapping copies. Option D is wrong: the source holds <code>strlen(buf) - 1</code> characters plus the null byte, exactly <code>strlen(buf)</code> bytes.'),
    dict(kind='output', week=36, title='Refusing a Wrapped Size',
         q='What does this program print? (It gives the same output with a 32-bit and with a 64-bit <code>size_t</code>.)',
         code=r'''#include <stdio.h>
#include <stdint.h>

static int mul_fits(size_t count, size_t size)
{
    return size == 0 || count <= SIZE_MAX / size;
}

int main(void)
{
    size_t huge = SIZE_MAX / 48 + 2;
    printf("%d\n", mul_fits(10, 48));
    printf("%d\n", mul_fits(huge, 48));
    printf("%d\n", mul_fits(SIZE_MAX, 1));
    printf("%d\n", mul_fits(SIZE_MAX / 2 + 1, 2));
    printf("%zu\n", huge * 48);
    return 0;
}
''',
         answer='<pre>1\n0\n1\n0\n80</pre><p><code>mul_fits</code> divides instead of multiplying, so the test itself can never overflow. <code>huge</code> is two more than the largest count that fits, and <code>SIZE_MAX / 2 + 1</code> times 2 is exactly one more than <code>SIZE_MAX</code>, so both are refused. The last line shows what an unchecked <code>malloc(count * size)</code> would receive: the product wraps to 80 bytes, a tiny buffer for an enormous count. Unsigned wrapping is defined, which is why the program may print it.</p>'),
    dict(kind='output', week=36, title='Bits Without Breaking the Rules',
         q='What does this program print? (Assume the usual IEEE 754 32-bit <code>float</code>.)',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <string.h>

static uint32_t bits_of(float f)
{
    uint32_t u;
    memcpy(&u, &f, sizeof u);
    return u;
}

int main(void)
{
    union { float f; uint32_t u; } conv = { .f = -2.0f };
    printf("%08X\n", (unsigned)bits_of(1.0f));
    printf("%08X\n", (unsigned)conv.u);
    uint32_t one = 1;
    unsigned shift = 32;
    if (shift < 32) printf("%08X\n", (unsigned)(one << shift));
    else puts("refused");
    shift = 31;
    if (shift < 32) printf("%08X\n", (unsigned)(one << shift));
    return 0;
}
''',
         answer='<pre>3F800000\nC0000000\nrefused\n80000000</pre><p>1.0 has sign 0, exponent 127 and an empty fraction, which is <code>0x3F800000</code>; -2.0 has the sign bit set and exponent 128, which is <code>0xC0000000</code>. Both reads are defined: <code>memcpy</code> copies bytes, and reading another member of a union is allowed in C. Shifting a 32-bit value by 32 would be undefined, so the guard refuses it; a shift by 31 is fine.</p>'),
    dict(kind='classic', week=36, title='The Null Check After the Dereference',
         q='This function was meant to return -1 for a null pointer. Testing at <code>-O0</code> showed nothing wrong. Explain what an optimizing compiler may do with it, and correct it.',
         code=r'''int first_or_default(const int *p)
{
    int value = *p;
    if (p == NULL) {
        return -1;
    }
    return value;
}''',
         answer='<p>The pointer is dereferenced before it is tested. Dereferencing a null pointer is undefined, so the compiler may assume that a correct program never reaches the first line with <code>p == NULL</code>. From that it concludes that the test is always false and deletes the branch. At <code>-O2</code> a null argument then crashes, or reads whatever lies at address zero, although the source seems to handle it. The 2009 Linux kernel bug had exactly this shape.</p><p>The test has to come first:</p><pre>int first_or_default(const int *p)\n{\n    if (p == NULL) {\n        return -1;\n    }\n    return *p;\n}</pre><p>The general rule: check the preconditions before the operation, so that the operation is provably defined. A check placed after the undefined act can be removed exactly when it would matter.</p>'),
    dict(kind='classic', week=36, title='A Log Function With a Hole',
         q='A server logs text received from clients with the function below. What can a client make it do, and how is it fixed? Which compiler option reports the problem?',
         code=r'''void log_message(const char *user_text)
{
    printf(user_text);
    putchar('\n');
}''',
         answer='<p>The client controls the format string. If the text contains <code>%s</code> or <code>%x</code>, <code>printf</code> reads arguments that were never passed, which leaks stack contents or crashes. If it contains <code>%n</code>, <code>printf</code> writes the number of characters printed so far to an address taken from the stack, which can be turned into a write to chosen memory. This has been a route to remote code execution since the 1990s.</p><p>The fix is to pass the text as data, never as a format: <code>printf("%s\\n", user_text);</code> or <code>puts(user_text);</code>. Then <code>%n</code> is just two characters.</p><p><code>-Wformat-security</code> warns about a non-literal format string with no arguments. It is not part of <code>-Wall</code> or <code>-Wextra</code>, so it has to be added to the warning flags explicitly.</p>'),
    dict(kind='classic', week=36, title='The Allocation That Is Too Small',
         q='Find the security bug in this code, explain how an attacker uses it, and give two ways to fix it. <code>count</code> comes from a network packet and <code>sizeof(Record)</code> is 48.',
         code=r'''Record *r = malloc(count * sizeof(Record));
if (r == NULL) {
    return -1;
}
for (size_t i = 0; i < count; i++) {
    r[i] = read_record(conn);
}''',
         answer='<p>The product <code>count * sizeof(Record)</code> is computed in <code>size_t</code> and wraps around when it is larger than <code>SIZE_MAX</code>. An attacker sends a count just above <code>SIZE_MAX / 48</code>; the product wraps to a few dozen bytes, <code>malloc</code> succeeds, and the null check passes. The loop then writes records far past the end of the small block, with contents chosen by the attacker: an integer overflow has become a heap buffer overflow.</p><p>Fix 1: refuse the count before multiplying, <code>if (count &gt; SIZE_MAX / sizeof(Record)) return -1;</code>. Fix 2: allocate with <code>calloc(count, sizeof(Record))</code>, which takes the two factors separately and must return <code>NULL</code> when their product does not fit. In practice a protocol should also bound <code>count</code> to a sensible maximum before allocating anything.</p>'),
]
