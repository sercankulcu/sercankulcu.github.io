# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=5, title='The Countdown That Never Ends',
         q='What is wrong with this loop?',
         code=r'''size_t n = 3;
for (size_t i = n - 1; i >= 0; i--) {
    printf("%zu ", i);
}''',
         options=['Nothing is wrong; it prints 2 1 0 and then stops cleanly',
                  'It does not compile, because size_t cannot be decremented',
                  'It prints 3 2 1, because the start value is off by one here',
                  'The test <code>i &gt;= 0</code> always holds for unsigned, so the loop never ends'],
         ok=3,
         why='D: <code>size_t</code> is unsigned, so every value is at least 0. When <code>i</code> is 0, <code>i--</code> wraps to the largest <code>size_t</code> and the loop keeps going. Loop upward, use a signed type, or restructure the condition, for example <code>for (size_t i = n; i-- &gt; 0; )</code>.'),

    dict(kind='mc', title='What An Uninitialized Local Holds',
         q='A function declares <code>int count;</code> and prints it before assigning anything. What does the C standard say?',
         options=['<code>count</code> is guaranteed to be 0, like every variable',
                  'Reading <code>count</code> is undefined; it holds whatever bytes were there',
                  '<code>count</code> holds a random number that differs on every run',
                  'The program does not compile until <code>count</code> is initialized'],
         ok=1,
         why='B: C does not zero local variables. The bytes are leftovers from earlier use of that memory, and reading them is undefined behavior. The value is not random in any useful sense: it is often 0 by accident during development, which is what makes the bug hide. The compiler may warn but must accept the code. Initialize every variable where you declare it.'),

    dict(kind='mc', title='Printing A Size',
         q='Which call prints the result of <code>sizeof(double)</code> correctly on every platform?',
         options=['<code>printf("%d\\n", sizeof(double));</code>',
                  '<code>printf("%u\\n", sizeof(double));</code>',
                  '<code>printf("%zu\\n", sizeof(double));</code>',
                  '<code>printf("%f\\n", sizeof(double));</code>'],
         ok=2,
         why='C: <code>sizeof</code> yields a <code>size_t</code>, an unsigned type that is typically 64 bits on a 64-bit machine, and <code>%zu</code> is its specifier. <code>%d</code> and <code>%u</code> expect a 32-bit <code>int</code> or <code>unsigned</code>, so they are format mismatches and undefined behavior; <code>%f</code> expects a <code>double</code>.'),

    dict(kind='mc', title='A Legal Name To Use',
         q='Which of these is a valid identifier that you may also safely choose for your own variable?',
         options=['<code>2nd_student</code>',
                  '<code>student-count</code>',
                  '<code>student_count</code>',
                  '<code>_Student_count</code>'],
         ok=2,
         why='C: names may contain letters, digits and underscores and must not start with a digit, so <code>2nd_student</code> is invalid, and <code>student-count</code> is a subtraction of two names, not one name. <code>_Student_count</code> is valid syntax, but names that start with an underscore and a capital letter are reserved for the implementation, so you should not invent them.'),

    dict(kind='output', title='The Type Of A Literal',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("%d %g\n", 1 / 2, 1.0 / 2);
    printf("%d %d\n", 7 / 2, 7 % 2);
    printf("%g %g\n", 1 / 2 * 4.0, 4.0 * 1 / 2);
    printf("%d %d\n", 052, 0x2A);
    printf("%c%c\n", '\x41', 66);
    return 0;
}''',
         answer='<pre>0 0.5\n3 1\n0 2\n42 42\nAB</pre><p>A literal\'s type decides the arithmetic. <code>1 / 2</code> divides two <code>int</code>s and truncates to 0; <code>1.0</code> is a <code>double</code>, so <code>1.0 / 2</code> is 0.5. In <code>1 / 2 * 4.0</code> the integer division happens first and gives 0, so the product is 0; in <code>4.0 * 1 / 2</code> the left part is already a <code>double</code>, so the result is 2. <code>052</code> (octal) and <code>0x2A</code> (hex) are both 42. <code>\'\\x41\'</code> is the character with code 0x41, A, and 66 printed with <code>%c</code> is B.</p>'),

    dict(kind='output', title='#define Is Only Text',
         q='What does this program print?',
         code=r'''#include <stdio.h>

#define HALF 1/2
#define SQUARE(x) x*x

int main(void)
{
    double x = HALF;
    printf("%g\n", x);
    printf("%d %d\n", SQUARE(5), SQUARE(2+3));
    const double half = 0.5;
    printf("%g\n", half * 10);
    enum { MAX_ITEMS = 4 };
    int items[MAX_ITEMS] = {0};
    printf("%zu\n", sizeof items / sizeof items[0]);
    return 0;
}''',
         answer='<pre>0\n25 11\n5\n4</pre><p>The preprocessor pastes text. <code>double x = HALF;</code> becomes <code>double x = 1/2;</code>, an integer division that gives 0 before the conversion to <code>double</code>. <code>SQUARE(2+3)</code> becomes <code>2+3*2+3</code>, which is 11, not 25. A <code>const double</code> has a real type, so <code>half * 10</code> is 5. An <code>enum</code> constant is a compile-time integer and can size an array; the array has 4 elements.</p>'),

    dict(kind='output', title='Sizes And Truth Values',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdbool.h>
#include <limits.h>

int main(void)
{
    printf("%zu %zu %zu\n", sizeof(char), sizeof "text", sizeof "");
    bool b = 5;
    bool z = 0;
    printf("%d %d %d\n", b, z, true + true);
    printf("%d %d\n", CHAR_BIT, 10 > 3);
    int count = 7;
    if (count) {
        puts("count is non-zero");
    }
    return 0;
}''',
         answer='<pre>1 5 1\n1 0 2\n8 1\ncount is non-zero</pre><p><code>sizeof(char)</code> is 1 by definition. A string literal is an array that includes the terminating <code>\'\\0\'</code>, so <code>"text"</code> occupies 5 bytes and <code>""</code> occupies 1. Converting any non-zero value to <code>bool</code> gives 1. <code>true</code> is 1, so <code>true + true</code> is the <code>int</code> 2. <code>CHAR_BIT</code> is 8 on every machine you will meet, and a comparison yields 1 for true. In a condition every non-zero value counts as true.</p>'),

    dict(kind='classic', title='#define, const Or enum',
         q='Compare <code>#define MAX_STUDENTS 100</code>, <code>const int max_students = 100;</code> and <code>enum { MAX_STUDENTS = 100 };</code>. For each, say whether it has a type, whether it respects scope, and whether it can be used as the size of an ordinary array. Which would you choose for a single <code>double</code> constant such as a tax rate, and why?',
         answer='<p><code>#define</code> is textual substitution by the preprocessor: no type, no memory, no scope (it is visible from the definition to the end of the file), invisible in a debugger, and usable anywhere, including array sizes and <code>#if</code> conditions.</p><p><code>const int</code> is a real, read-only object: it has a type the compiler checks, obeys scope and appears in the debugger. In C it is not a constant expression, so it can size an ordinary array only as a C99 variable-length array.</p><p>An <code>enum</code> constant is a named <code>int</code>: type-checked as an integer, scoped, with no memory cost, and usable as an array size. It cannot hold a non-integer.</p><p>For a tax rate, use <code>const double tax_rate = 0.18;</code>: an <code>enum</code> cannot hold 0.18, and a macro would lose the type and scope. A family of related integer constants suits <code>enum</code>.</p>'),

    dict(kind='classic', title='The Sum That Changes Between Runs',
         q='This function sometimes returns the right total and sometimes a nonsense value, depending on the machine and the optimization level. Find the bug, explain why it is hard to notice, and fix it.',
         code=r'''int sum_scores(const int scores[], int n)
{
    int total;
    for (int i = 0; i < n; i++) {
        total += scores[i];
    }
    return total;
}''',
         answer='<p><code>total</code> is never initialized. C does not zero local variables, so the first <code>+=</code> reads whatever bytes happen to be at that location, which is undefined behavior. During development those bytes are often 0 by accident, so the function seems correct; later, on another machine or after an unrelated change, leftovers from an earlier call appear and the total is wrong in a way nobody can reproduce.</p><p>The fix is to initialize at the point of declaration: <code>int total = 0;</code>. Compiling with <code>-Wall -Wextra</code> (and optimization, which helps the analysis) usually warns that <code>total</code> is used uninitialized; week 20 shows sanitizers that catch the remaining cases.</p>'),

    dict(kind='classic', title='What The Standard Guarantees',
         q='On your laptop <code>int</code> is 4 bytes and <code>long</code> is 8 bytes. Explain why code that relies on these sizes is not portable: what does the standard actually guarantee for <code>int</code> and <code>long</code>, where does <code>long</code> differ in practice, and how can a program find out its own limits?',
         answer='<p>The standard guarantees minimum ranges, not exact sizes. <code>int</code> must hold at least -32767 to 32767 (16 bits), <code>long</code> at least about plus or minus 2.1 billion (32 bits), and <code>long long</code> at least 64 bits. A 4-byte <code>int</code> is the common case, not a promise.</p><p><code>long</code> is the usual trap: it is 8 bytes on 64-bit Linux and macOS but 4 bytes on 64-bit Windows, so code that stores a value above 2^31 in a <code>long</code> works on one system and overflows on the other. Use <code>long long</code>, or <code>int64_t</code> from <code>&lt;stdint.h&gt;</code> (week 37), when you need 64 bits.</p><p>A program can ask: <code>&lt;limits.h&gt;</code> defines <code>INT_MIN</code>, <code>INT_MAX</code>, <code>LONG_MAX</code>, <code>CHAR_BIT</code> and others, <code>&lt;float.h&gt;</code> defines <code>DBL_DIG</code> and <code>DBL_EPSILON</code>, and <code>sizeof</code> (printed with <code>%zu</code>) gives each type\'s size in bytes.</p>'),
]
