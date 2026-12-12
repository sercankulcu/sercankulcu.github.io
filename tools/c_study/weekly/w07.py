# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=7, title='Where To Place The Cast',
         q='With <code>int total = 7, count = 2;</code>, which expression evaluates to 3.5?',
         options=['<code>(double)(total / count)</code>',
                  '<code>(double)total / count</code>',
                  '<code>(total / count) + 0.0</code>',
                  '<code>(int)(total / count) * 1.0</code>'],
         ok=1,
         why='B: the cast applies to <code>total</code> first, so the division is double divided by int and is done in floating point. In the other three, <code>total / count</code> is an integer division that already truncated 3.5 to 3, so widening afterwards only gives 3.0.'),

    dict(kind='output', week=7, title='Conversions That Surprise',
         q='What does this program print? (The compiler may warn about the signed/unsigned comparison; the output is still fully defined.)',
         code=r'''#include <stdio.h>

int main(void)
{
    int a = -1;
    unsigned b = 1;
    printf("%d\n", a < b);
    printf("%d\n", a < (int)b);

    char x = 100, y = 100;
    int sum = x + y;
    printf("%d\n", sum);

    printf("%d %d\n", (int)3.99, (int)-3.99);

    int total = 7, count = 2;
    printf("%.1f %.1f\n", (double)total / count, (double)(total / count));

    size_t n = 0;
    printf("%d\n", n - 1 > 5);
    return 0;
}''',
         answer='<pre>0\n1\n200\n3 -3\n3.5 3.0\n1</pre><p>In <code>a &lt; b</code> the <code>int</code> -1 is converted to unsigned and becomes a huge value, so the result is 0; casting <code>b</code> to <code>int</code> makes the comparison signed and gives 1. The two <code>char</code> values are promoted to <code>int</code>, so the sum is 200. Casting a <code>double</code> to <code>int</code> truncates toward zero. <code>(double)total / count</code> is 3.5, but <code>(double)(total / count)</code> widens an already truncated 3. Finally <code>n - 1</code> wraps to the largest <code>size_t</code>, which is greater than 5.</p>'),

    dict(kind='mc', title='The Type Of A Character Constant',
         q='What is <code>sizeof(\'A\')</code> in C?',
         options=['1, because <code>\'A\'</code> is a single <code>char</code>',
                  '<code>sizeof(int)</code>, because <code>\'A\'</code> has type <code>int</code>',
                  '2, because the constant also stores a terminator',
                  'It depends on whether plain <code>char</code> is signed'],
         ok=1,
         why='B: in C a character constant such as <code>\'A\'</code> has type <code>int</code>, so its size is that of an <code>int</code>, typically 4. This differs from C++, where it is a <code>char</code>. Only string literals carry a <code>\'\\0\'</code> terminator; <code>sizeof(char)</code> is 1 by definition.'),

    dict(kind='mc', title='A NaN In The Data',
         q='An array of <code>double</code> contains one NaN. What do <code>x &lt; y</code>, <code>x &gt; y</code> and <code>x == y</code> give when <code>x</code> is that NaN and <code>y</code> is 1.0?',
         options=['1, 0 and 0, because NaN sorts before every number',
                  '0, 1 and 0, because NaN behaves like infinity',
                  '0, 0 and 0, because every comparison with NaN is false',
                  'The comparisons are undefined and may crash the program'],
         ok=2,
         why='C: every ordered comparison and <code>==</code> involving NaN is false; only <code>!=</code> is true. A NaN is not even equal to itself, which is why <code>x != x</code> detects it. A sort assumes that one of less, greater or equal holds, so a single NaN can corrupt the whole result. Test with <code>isnan</code> and filter such values first.'),

    dict(kind='mc', title='A Check That Is Always True',
         q='Why is the condition <code>strlen(s) - 1 &gt;= 0</code> true even when <code>s</code> is the empty string?',
         options=['<code>strlen</code> counts the terminator, so it never returns 0',
                  'The result is <code>size_t</code>, and an unsigned value is never negative',
                  'The compiler rounds -1 up to 0 before the comparison is made',
                  'The comparison is done in <code>double</code>, so -1 becomes 0.0'],
         ok=1,
         why='B: <code>strlen</code> returns <code>size_t</code>, an unsigned type. For the empty string it returns 0, and <code>0 - 1</code> in unsigned arithmetic wraps to the largest <code>size_t</code> value, which is certainly at least 0. The comparison is always true, and <code>-Wextra</code> may say so. Rearrange the test instead of subtracting, for example <code>strlen(s) &gt;= 1</code>.'),

    dict(kind='output', title='The Usual Arithmetic Conversions',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <limits.h>

int main(void)
{
    int i = 3;
    double d = 2.0;
    printf("%d %g %g %d\n", i / 2, i / 2.0, i / d, (i + 1) / 2);
    printf("%g\n", 5 / 2 + 0.5);
    unsigned u = 0;
    printf("%d\n", u - 1 == UINT_MAX);
    printf("%d\n", (unsigned char)300);
    printf("%d %d\n", (int)2.5, (int)-2.5);
    short s = 1000;
    printf("%d\n", s * s);
    return 0;
}''',
         answer='<pre>1 1.5 1.5 2\n2.5\n1\n44\n2 -2\n1000000</pre><p>When both operands are integers the division is an integer division: 3 / 2 is 1 and 4 / 2 is 2. When one operand is a <code>double</code> the other is converted, giving 1.5. In <code>5 / 2 + 0.5</code> the integer division happens first (2), and only the addition is in <code>double</code>. Unsigned arithmetic wraps, so <code>0u - 1</code> is <code>UINT_MAX</code>. Converting 300 to <code>unsigned char</code> keeps it modulo 256, which is 44. A cast from <code>double</code> to <code>int</code> truncates toward zero. Both <code>short</code> operands are promoted to <code>int</code> before the multiplication, so the product is not limited to the range of <code>short</code>.</p>'),

    dict(kind='output', title='Comparing Doubles',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static double abs_diff(double a, double b)
{
    return a > b ? a - b : b - a;
}

int main(void)
{
    double sum = 0.0;
    int cents = 0;
    for (int i = 0; i < 10; i++) {
        sum += 0.1;
        cents += 10;
    }
    printf("%d %.2f\n", sum == 1.0, sum);
    printf("%d\n", abs_diff(sum, 1.0) < 1e-9);
    printf("%d.%02d\n", cents / 100, cents % 100);
    double zero = 0.0;
    double nan_value = zero / zero;
    printf("%d %d\n", nan_value == nan_value, nan_value != nan_value);
    return 0;
}''',
         answer='<pre>0 1.00\n1\n1.00\n0 1</pre><p>0.1 has no exact binary representation, and each of the ten additions rounds, so <code>sum</code> ends slightly below 1.0: the <code>==</code> test fails, even though <code>%.2f</code> rounds the value to 1.00 for display. The difference from 1.0 is far below 1e-9, so the tolerance test succeeds. Counting in integer cents is exact, which is why money is stored in minor units. <code>0.0 / 0.0</code> is NaN, which is not equal to itself.</p>'),

    dict(kind='classic', title='A Cast That Hides A Bug',
         q='A warning about converting <code>int</code> to <code>short</code> is silenced by writing <code>short s = (short)reading;</code>. Explain what the cast actually does and why this is a bug with the alarm disconnected. Rewrite it so that the cast is honest, and give two situations in which a cast is the right tool.',
         answer='<p>The cast does not make the value fit; it only tells the compiler not to complain. If <code>reading</code> is outside the range of <code>short</code>, the high-order bits are discarded and the result is implementation-defined, so a reading of 40000 may silently become a negative number. The warning that would have pointed at the problem is gone, but the problem remains.</p><p>Check the range first, so that the cast only states what you have already verified:</p><pre>if (reading &gt;= SHRT_MIN &amp;&amp; reading &lt;= SHRT_MAX) {\n    short s = (short)reading;\n    /* use s */\n} else {\n    /* report the out-of-range value */\n}</pre><p>A cast is right when it forces floating-point division, as in <code>(double)total / count</code>; when it matches the type a variadic function expects, such as <code>(double)x</code> before <code>printf("%f")</code>; and when it converts a range that has already been checked, as above. If you cannot say out loud why a cast is correct, it is probably hiding a bug.</p>'),

    dict(kind='classic', title='The Loop That Runs Forever',
         q='This loop is meant to compare each character with the next one. It works for most strings but runs (almost) forever for the empty string. Explain the cause step by step, and fix it in two different ways.',
         code=r'''size_t length = strlen(text);
for (size_t i = 0; i < length - 1; i++) {
    if (text[i] == text[i + 1]) {
        count++;
    }
}''',
         answer='<p>For the empty string <code>length</code> is 0. Both <code>length</code> and 1 are converted to <code>size_t</code>, an unsigned type, so <code>length - 1</code> does not give -1: unsigned arithmetic wraps, and the result is <code>SIZE_MAX</code>, about 1.8e19 on a 64-bit machine. The condition <code>i &lt; SIZE_MAX</code> stays true, and the loop reads far past the end of the string.</p><p>Fix 1: rearrange the condition so that nothing is subtracted: <code>for (size_t i = 0; i + 1 &lt; length; i++)</code>. For length 0 the test <code>1 &lt; 0</code> is false at once.</p><p>Fix 2: guard the loop: <code>if (length &gt;= 2) { ... }</code> around the original loop, or start the index at 1 and compare <code>text[i - 1]</code> with <code>text[i]</code> while <code>i &lt; length</code>. The general rule: in expressions with unsigned types, add on the other side instead of subtracting.</p>'),

    dict(kind='classic', title='A Tolerance That Scales',
         q='Explain why <code>fabs(a - b) &lt; 1e-9</code> is not a general way to compare two doubles. Write a function <code>bool nearly_equal(double a, double b, double relative)</code> whose tolerance scales with the values, and explain each step.',
         answer='<p>The gap between neighboring representable doubles grows with the size of the numbers. Near 1e15 that gap is already larger than 1e-9, so two different results of the same calculation never compare equal; near 1e-15 the values themselves are smaller than 1e-9, so almost every pair compares equal. A fixed absolute tolerance is right only for values near 1.</p><pre>#include &lt;math.h&gt;\n#include &lt;float.h&gt;\n#include &lt;stdbool.h&gt;\n\nbool nearly_equal(double a, double b, double relative)\n{\n    double diff = fabs(a - b);\n    if (diff &lt;= DBL_EPSILON) {\n        return true;\n    }\n    double scale = fmax(fabs(a), fabs(b));\n    return diff &lt;= relative * scale;\n}</pre><p>The first test handles equal values and values that are both very close to zero, where a relative test would fail. Otherwise the allowed difference is <code>relative</code> times the larger magnitude, so the tolerance grows and shrinks with the numbers. <code>relative</code> is a judgment about the problem: about 1e-9 after a few operations, larger after a long accumulation. Link with <code>-lm</code>.</p>'),
]
