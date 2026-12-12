# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=6, title='Mask Test With Wrong Precedence',
         q='What does this fragment print, and why?',
         code=r'''int flags = 0x08;
int mask  = 0x04;
if (flags & mask == 0) {
    puts("clear");
} else {
    puts("set");
}''',
         options=['clear, because bit 2 of <code>flags</code> is not set',
                  'set, because it parses as <code>flags &amp; (mask == 0)</code>, which is 0',
                  'It does not compile, because <code>&amp;</code> cannot be combined with <code>==</code>',
                  'The behavior is undefined, because the operands are not parenthesized'],
         ok=1,
         why='B: the bitwise operators bind more loosely than <code>==</code>. So <code>mask == 0</code> is evaluated first and gives 0, then <code>flags &amp; 0</code> is 0, which is false, and the else branch prints "set". The intended test needs parentheses: <code>(flags &amp; mask) == 0</code>. The code is legal; only <code>-Wparentheses</code> warns.'),

    dict(kind='output', week=6, title='Division, Increment, Short-Circuit',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int trace(char c, int value)
{
    putchar(c);
    return value;
}

int main(void)
{
    printf("%d %d %d %d\n", 7 / 2, -7 / 2, 7 % 2, -7 % 2);
    printf("%d %d\n", 2 + 3 * 4, 10 - 4 - 3);
    printf("%g\n", 7 / 2 * 2.0);
    int i = 5;
    int a = i++;
    int b = ++i;
    printf("%d %d %d\n", a, b, i);
    if (trace('A', 0) && trace('B', 1)) {
        putchar('X');
    }
    if (trace('C', 1) || trace('D', 1)) {
        putchar('Y');
    }
    putchar('\n');
    return 0;
}''',
         answer='<pre>3 -3 1 -1\n14 3\n6\n5 7 7\nACY</pre><p>Integer division truncates toward zero and the remainder takes the sign of the dividend, so <code>-7 / 2</code> is -3 and <code>-7 % 2</code> is -1. <code>7 / 2 * 2.0</code> is <code>(7 / 2) * 2.0</code> = 3 * 2.0 = 6. Post-increment yields the old value (a = 5), pre-increment the new one (b = 7). The first <code>if</code> prints A and skips B because <code>&amp;&amp;</code> short-circuits on 0; the second prints C and skips D because <code>||</code> stops at 1, then Y.</p>'),

    dict(kind='mc', title='Assignment In A Condition',
         q='With <code>x</code> equal to 2, what does <code>if (x = 5) puts("five");</code> do?',
         options=['Prints nothing, because 2 is not equal to 5',
                  'Sets <code>x</code> to 5 and prints "five", every time',
                  'Fails to compile, since <code>=</code> is not allowed there',
                  'Compares, then sets <code>x</code> to 5 only if they match'],
         ok=1,
         why='B: <code>=</code> is assignment, and an assignment is an expression whose value is the value assigned. The condition stores 5 in <code>x</code> and then tests 5, which is non-zero and therefore true, on every run. The code is legal; <code>-Wall</code> warns "suggest parentheses around assignment used as truth value". Comparison is <code>==</code>.'),

    dict(kind='mc', title='Testing For An Odd Number',
         q='Which test correctly reports that <code>n</code> is odd for every <code>int</code> value, including negative ones?',
         options=['<code>n % 2 == 1</code>',
                  '<code>n % 2 != 0</code>',
                  '<code>n / 2 == 1</code>',
                  '<code>n % 2 &gt; 0</code>'],
         ok=1,
         why='B: in C the remainder takes the sign of the dividend, so <code>-7 % 2</code> is -1, not 1. The tests <code>== 1</code> and <code>&gt; 0</code> therefore call -7 even. <code>!= 0</code> is true for both 1 and -1. <code>n / 2 == 1</code> holds only for 2 and 3.'),

    dict(kind='mc', title='Two Increments In One Expression',
         q='What does the C standard say about <code>int a = i++ + i++;</code>?',
         options=['It is well defined: <code>a</code> is twice the old <code>i</code>, and <code>i</code> grows by 2',
                  'It is unspecified: one of two allowed results, chosen by the compiler',
                  'It is undefined: <code>i</code> is modified twice with no sequence point between',
                  'It is a compile error: the same variable cannot appear twice in an expression'],
         ok=2,
         why='C: modifying the same object twice in one expression without an intervening sequence point is undefined behavior. The standard does not list permitted results; it withdraws all requirements, so any output is possible. Unspecified behavior, such as the call order in <code>f() + g()</code>, is a milder category. The fix is one side effect per statement. GCC warns with <code>-Wsequence-point</code>.'),

    dict(kind='output', title='Precedence And Associativity',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int a, b;
    a = b = 7;
    printf("%d %d\n", a, b);
    int x = 3 < 5;
    printf("%d\n", x);
    printf("%d %d %d\n", 2 + 3 * 4 - 1, 20 / 4 / 2, 20 / (4 / 2));
    printf("%d %d\n", 100 - 10 % 3, -10 % 3);
    printf("%d %d %d\n", !0, !5, !!5);
    return 0;
}''',
         answer='<pre>7 7\n1\n13 2 10\n99 -1\n1 0 1</pre><p>Assignment groups right to left, so <code>a = b = 7</code> is <code>a = (b = 7)</code>. Assignment binds more loosely than comparison, so <code>x = 3 &lt; 5</code> stores the comparison result 1. <code>*</code> binds tighter than <code>+</code> and <code>-</code>, giving 2 + 12 - 1 = 13. <code>/</code> is left-associative: <code>(20 / 4) / 2</code> is 2, while the parentheses give 20 / 2 = 10. <code>%</code> has the precedence of <code>*</code>, so 100 - 1 = 99, and <code>-10 % 3</code> is -1 because the remainder follows the dividend. <code>!</code> gives 1 for zero and 0 for anything else.</p>'),

    dict(kind='output', title='Compound Assignment Evaluates Once',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int counter = 0;
static int next_index(void)
{
    return counter++;
}

int main(void)
{
    int arr[3] = {0};
    arr[next_index()] += 5;
    arr[next_index()] += 7;
    printf("%d %d %d counter=%d\n", arr[0], arr[1], arr[2], counter);
    int t = 10;
    t += 5;
    t *= 2;
    t %= 7;
    t -= 1;
    printf("%d\n", t);
    int k = 5;
    int m = k-- - 1;
    printf("%d %d\n", k, m);
    return 0;
}''',
         answer='<pre>5 7 0 counter=2\n1\n4 4</pre><p>In <code>arr[next_index()] += 5</code> the left operand is evaluated once, so each statement calls <code>next_index</code> exactly once: the first returns 0, the second 1. Written longhand as <code>arr[next_index()] = arr[next_index()] + 5</code> it would call the function twice. <code>t</code> goes 15, 30, 30 % 7 = 2, then 1. <code>k--</code> yields the old value 5, so <code>m</code> is 5 - 1 = 4, and afterwards <code>k</code> is 4.</p>'),

    dict(kind='classic', title='Precedence Is Not Evaluation Order',
         q='Explain the difference between precedence and evaluation order, using <code>f() + g() * h()</code>. What does precedence guarantee here, what is left to the compiler, and how should code be written if the call order matters?',
         answer='<p>Precedence decides grouping, that is, which operands belong to which operator: the expression means <code>f() + (g() * h())</code>, so the product of the results of <code>g</code> and <code>h</code> is added to the result of <code>f</code>. The value is fixed.</p><p>Evaluation order decides when each operand is computed. C does not say in which order the three functions are called; the compiler may call <code>h</code> first and <code>f</code> last, and may choose differently at another optimization level. This is unspecified behavior. If the functions print, modify a shared variable or read input, the program\'s behavior can change.</p><p>When order matters, make it explicit with separate statements, because each <code>;</code> is a sequence point:</p><pre>int a = f();\nint b = g();\nint c = h();\nint result = a + b * c;</pre><p>Only <code>&amp;&amp;</code>, <code>||</code>, <code>?:</code> and the comma operator fix an order inside an expression.</p>'),

    dict(kind='classic', title='The Guard Must Come First',
         q='Which of these two conditions is safe when <code>divisor</code> may be 0, and why? State the language rule that makes it safe and show the same pattern for a pointer <code>p</code> that may be <code>NULL</code>.',
         code=r'''if (total / divisor > 10 && divisor != 0) { ... }   /* A */
if (divisor != 0 && total / divisor > 10) { ... }   /* B */''',
         answer='<p>B is safe; A is not. <code>&amp;&amp;</code> evaluates its left operand first, and if that operand is false the right operand is never evaluated. This short-circuit evaluation is required by the standard, not an optimization. In B, when <code>divisor</code> is 0 the test <code>divisor != 0</code> is false and the division never happens. In A the division comes first, so integer division by zero, which is undefined behavior and typically crashes the program, happens before the check.</p><p>The same rule protects pointers: <code>if (p != NULL &amp;&amp; p-&gt;count &gt; 0)</code> dereferences <code>p</code> only when it is not null. <code>||</code> short-circuits the other way: its right operand runs only if the left one is false.</p>'),

    dict(kind='classic', title='Rewrite Without Undefined Behavior',
         q='Each line below has undefined behavior. Explain why for one of them, then rewrite all three so that the intended meaning is defined: print the value of <code>i</code> before and after an increment, store the old <code>i</code> at index <code>i</code> before increasing it, and add two consecutive values of <code>i</code>.',
         code=r'''printf("%d %d\n", i++, i);
arr[i] = i++;
int a = i++ + i++;''',
         answer='<p>In <code>arr[i] = i++;</code> the expression both modifies <code>i</code> (the <code>i++</code>) and reads it for another purpose (the index) with no sequence point between them. The standard places no requirement on such code, so the index may be the old or the new value, or anything else. The other two lines have the same problem; in a function call the arguments are evaluated in an unspecified order and without sequencing between them.</p><p>Put each side effect in its own statement:</p><pre>int old = i;\ni++;\nprintf("%d %d\\n", old, i);\n\narr[i] = i;\ni++;\n\nint a = i;\ni++;\na += i;\ni++;</pre><p>Each <code>;</code> ends a full expression, so every read and write happens in a defined order. The compiler generates code that is just as fast.</p>'),
]
