QUESTIONS = [
    dict(kind='mc', week=1, title='Which Tool Reports This Error',
         q='A build ends with <code>undefined reference to `printff`</code>. The message has no line and column, and no caret under the source. Which stage of the toolchain produced it?',
         options=['The preprocessor, because it could not paste in the header',
                  'The compiler proper, because it parsed an unknown name',
                  'The linker, because no definition of the called function was found',
                  'The assembler, because it could not encode the instruction'],
         ok=2,
         why='C: "undefined reference" is the linker\'s vocabulary. The call was accepted when the file was compiled; only when the linker searched all object files and libraries did it find that no body for the function exists. Compiler errors, by contrast, carry a file, line and column.'),

    dict(kind='mc', week=2, title='What gcc -c Produces',
         q='You run <code>gcc -c era.c -o era.o</code>. What does <code>era.o</code> contain?',
         options=['Preprocessed C source with the headers pasted in and the comments removed',
                  'Assembly text with the string data and a call instruction',
                  'Machine code in an object file; library functions are still unresolved symbols',
                  'A finished executable in which printf is already connected to the library'],
         ok=2,
         why='C: <code>-c</code> stops after the assembler. The result is an object file with real machine instructions, and the functions it calls but does not define show up as undefined symbols (<code>U</code> in <code>nm</code>). The linker resolves them in the last phase. <code>-E</code> gives the first option and <code>-S</code> the second.'),

    dict(kind='mc', week=3, title='Reporting Failure From Main',
         q='A program cannot open its input file and prints a message to <code>stderr</code>. What should <code>main</code> do so that a shell script running <code>./prog &amp;&amp; next_step</code> behaves correctly?',
         options=['Return 0, because the message already told the user what went wrong',
                  'Return <code>EXIT_FAILURE</code>, a non-zero status the shell can test',
                  'Return <code>EXIT_SUCCESS</code>, because the program itself ran to the end',
                  'Declare <code>void main(void)</code>, so that no status is reported at all'],
         ok=1,
         why='B: the value returned from <code>main</code> is the exit status, and <code>&amp;&amp;</code>, <code>||</code> and <code>$?</code> branch on it; zero means success, anything else means failure. A program that always returns 0 breaks every script around it. <code>void main()</code> is not standard C.'),

    dict(kind='mc', week=4, title='Signed Overflow Of INT_MAX',
         q='On a machine with 32-bit two\'s complement <code>int</code>, what does the C standard say about evaluating <code>INT_MAX + 1</code> at run time?',
         options=['The result wraps around to <code>INT_MIN</code>, as the bit pattern suggests',
                  'The result saturates at <code>INT_MAX</code> and nothing else changes',
                  'The result is implementation-defined, and the compiler must document it',
                  'The behavior is undefined, so the optimizer may assume it never happens'],
         ok=3,
         why='D: signed overflow is undefined behavior, not wrap-around. Only unsigned arithmetic is defined to wrap. Because the compiler may assume signed overflow never occurs, it can delete a bounds check that relies on it, and the program may behave differently at <code>-O0</code> and <code>-O2</code>.'),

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

    dict(kind='mc', week=7, title='Where To Place The Cast',
         q='With <code>int total = 7, count = 2;</code>, which expression evaluates to 3.5?',
         options=['<code>(double)(total / count)</code>',
                  '<code>(double)total / count</code>',
                  '<code>(total / count) + 0.0</code>',
                  '<code>(int)(total / count) * 1.0</code>'],
         ok=1,
         why='B: the cast applies to <code>total</code> first, so the division is double divided by int and is done in floating point. In the other three, <code>total / count</code> is an integer division that already truncated 3.5 to 3, so widening afterwards only gives 3.0.'),

    dict(kind='mc', week=8, title='Retrying scanf On Bad Input',
         q='The user types <code>abc</code> and presses Enter. What does this loop do?',
         code=r'''int n;
while (scanf("%d", &n) != 1) {
    puts("again");
}''',
         options=['It prints "again" once and then waits for a new line of input',
                  'It prints "again" over and over, because <code>abc</code> stays in the input buffer',
                  'It skips the letters, returns 1, and leaves <code>n</code> with a garbage value',
                  'It never prints anything, because <code>scanf</code> blocks until a number arrives'],
         ok=1,
         why='B: <code>%d</code> stops at the first character that cannot be part of a number and leaves it unread. <code>scanf</code> returns 0, the loop retries, meets the same <code>abc</code>, and fails again at full speed. The fix is to discard the rest of the line (for example with a <code>getchar</code> loop) before retrying.'),

    dict(kind='mc', week=9, title='Which If Owns The Else',
         q='What does this program fragment print?',
         code=r'''int a = 1, b = 0;
if (a > 0)
    if (b > 0)
        puts("both");
else
    puts("else");''',
         options=['Nothing, because the outer condition is true and the else is its own',
                  'both, because the inner condition is tested first of all',
                  'else, because it pairs with the nearest <code>if</code>, which tests <code>b</code>',
                  'Nothing; the code is rejected, because the else is indented wrongly'],
         ok=2,
         why='C: an <code>else</code> attaches to the nearest unmatched <code>if</code>, whatever the indentation suggests. Here that is <code>if (b &gt; 0)</code>, which is false, so "else" is printed. Braces around the inner <code>if</code> remove the ambiguity.'),

    dict(kind='mc', week=14, title='Bounded Copy With strncpy',
         q='What is the problem with this code?',
         code=r'''char dst[5];
strncpy(dst, "hello world", 5);
printf("%s\n", dst);''',
         options=['dst holds "hello" with no terminator, so printf reads past the end',
                  '<code>dst</code> holds "hell" and a terminator, so one character is lost to it',
                  '<code>strncpy</code> refuses to copy at all and leaves dst unchanged here',
                  'The code does not compile, because the source is longer than the array'],
         ok=0,
         why='A: when the source is at least <code>n</code> bytes long, <code>strncpy</code> copies exactly <code>n</code> characters and writes no terminator. The next <code>%s</code> or <code>strlen</code> runs off the end of the array. <code>snprintf(dst, sizeof dst, "%s", src)</code> always terminates.'),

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

    dict(kind='output', week=8, title='printf Width And Precision',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("[%5d][%-5d][%05d][%+d]\n", 42, 42, 42, 42);
    printf("[%8.3f][%.2f][%.3s][%*d]\n", 3.14159, 3.14159, "abcdef", 6, 42);
    printf("%x %X %o %c %%\n", 255, 255, 8, 65);
    return 0;
}''',
         answer='<pre>[   42][42   ][00042][+42]\n[   3.142][3.14][abc][    42]\nff FF 10 A %</pre><p>Width pads to a minimum field size, <code>-</code> left-aligns, <code>0</code> pads with zeros and <code>+</code> forces a sign. Precision on <code>%f</code> is the number of digits after the point (the value is rounded), on <code>%s</code> it is a maximum number of characters. <code>%*d</code> takes the width from the argument list (6). 255 is ff in hex, 8 is 10 in octal, 65 is \'A\', and <code>%%</code> prints one percent sign.</p>'),

    dict(kind='output', week=9, title='Switch Without A Break',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static void classify(char grade)
{
    switch (grade) {
    case 'A':
        puts("excellent");
    case 'B':
        puts("good");
        break;
    case 'C':
    case 'D':
        puts("pass");
        break;
    default:
        puts("other");
    }
}

int main(void)
{
    classify('A');
    classify('D');
    classify('B');
    classify('x');
    return 0;
}''',
         answer='<pre>excellent\ngood\npass\ngood\nother</pre><p>A <code>case</code> label is only a jump target. <code>classify(\'A\')</code> enters at <code>case \'A\'</code>, prints "excellent", has no <code>break</code>, and falls through into <code>case \'B\'</code>, printing "good" before the <code>break</code>. <code>\'D\'</code> shares its action with <code>\'C\'</code> through grouped labels, <code>\'B\'</code> prints only "good", and anything else reaches <code>default</code>.</p>'),

    dict(kind='output', week=10, title='Nested Loops With Break And Continue',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    for (int i = 0; i < 4; i++) {
        if (i == 1) {
            continue;
        }
        for (int j = 0; j < 3; j++) {
            if (j == i) {
                break;
            }
            printf("%d%d ", i, j);
        }
    }
    putchar('\n');

    int k = 0;
    while (k < 6) {
        k++;
        if (k % 2 == 0) {
            continue;
        }
        printf("%d ", k);
    }
    putchar('\n');

    size_t n = 0;
    int runs = 0;
    for (size_t i = 0; i + 1 < n; i++) {
        runs++;
    }
    printf("runs = %d\n", runs);

    int m = 0;
    do {
        m += 3;
    } while (m < 0);
    printf("m = %d\n", m);
    return 0;
}''',
         answer='<pre>20 21 30 31 32 \n1 3 5 \nruns = 0\nm = 3</pre><p>In the nested loop, <code>i == 0</code> breaks out of the inner loop immediately (j is 0), <code>i == 1</code> is skipped by <code>continue</code>, and <code>i == 2</code> and <code>i == 3</code> print j from 0 up to just before <code>j == i</code>. In the <code>while</code> loop the increment comes before <code>continue</code>, so only odd values are printed. With <code>n == 0</code> the test <code>i + 1 &lt; n</code> is false at once, so the half-open style handles the empty case; <code>i &lt; n - 1</code> would wrap. The <code>do-while</code> body runs once even though its condition is false from the start.</p>'),

    dict(kind='output', week=14, title='Length, Overlap, And strtok',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <string.h>

int main(void)
{
    char buf[16] = "hello";
    printf("%zu %zu\n", strlen(buf), sizeof buf);

    char s[] = "abcdef";
    memmove(s + 2, s, 3);
    printf("%s\n", s);

    printf("%d\n", strcmp("abc", "abc") == 0);

    char t[] = "a,b";
    char *p = strtok(t, ",");
    printf("%s %s\n", p, t);

    const char *lit = "hello";
    char arr[] = "hello";
    arr[0] = 'J';
    printf("%s %s %zu %zu\n", lit, arr, strlen(arr), sizeof arr);
    return 0;
}''',
         answer='<pre>5 16\nababcf\n1\na a\nhello Jello 5 6</pre><p><code>strlen</code> counts characters before the terminator (5) while <code>sizeof</code> is the whole array (16); for <code>char arr[] = "hello"</code> they are 5 and 6. <code>memmove</code> copies "abc" into positions 2 to 4 as if through a temporary, giving "ababcf"; <code>memcpy</code> on overlapping regions would be undefined. <code>strcmp</code> returns 0 for equal strings, so the comparison is 1. <code>strtok</code> writes a terminator over the first comma, so <code>t</code> itself now reads as just "a". Modifying <code>arr</code> is fine because it is a copy; the literal behind <code>lit</code> is left alone.</p>'),

    dict(kind='classic', week=10, title='Loop Invariants And Off-By-One',
         q='State what a loop invariant is. Use one to explain why a "find the maximum" loop starts with <code>maximum = values[0]</code> and <code>i = 1</code>, and why that code is wrong for an empty array. Then explain why the half-open range <code>[0, n)</code> is the preferred way to write a counting loop.',
         answer='<p>An invariant is a statement that is true before the loop starts, true after every iteration, and therefore true when it ends. For the maximum loop it is: <em>maximum is the largest of values[0..i-1]</em>. Initializing <code>maximum</code> with <code>values[0]</code> makes it true for the one-element range before the first iteration, which is why the loop starts at index 1; the body keeps it true, and when the loop ends with <code>i == n</code> the invariant says <code>maximum</code> is the largest of the whole array. The invariant also exposes the edge case: it assumes <code>values[0]</code> exists, so for <code>n == 0</code> the code reads a nonexistent element and needs a guard before the loop.</p><p>In <code>for (size_t i = 0; i &lt; n; i++)</code> the iteration count is visible as <code>n</code>, an empty range needs no special case (the test is false at once), and adjacent ranges <code>[0, k)</code> and <code>[k, n)</code> join with no gap or overlap. The closed form <code>i &lt;= n - 1</code> needs arithmetic, and for <code>n == 0</code> on an unsigned type <code>n - 1</code> wraps to a huge value. When a loop is wrong by one, check the first element, the last element, and the zero-element case.</p>'),

    dict(kind='classic', week=11, title='Pass By Value And The Swap',
         q='A student writes <code>void swap(int a, int b)</code> that exchanges its two parameters through a temporary, and calls <code>swap(x, y)</code>. It compiles without warnings, yet <code>x</code> and <code>y</code> are unchanged. Explain why, what the function must receive instead, and how a function that can fail should report it.',
         answer='<p>C passes every argument by value: the parameters <code>a</code> and <code>b</code> are separate variables initialized with copies of <code>x</code> and <code>y</code>. The function swaps the copies and then its stack frame is discarded, so the caller\'s variables are never touched. This is a guarantee, not a defect: a function cannot silently alter variables it was handed.</p><p>To modify the caller\'s variables the function must receive their addresses: <code>void swap(int *a, int *b)</code>, called as <code>swap(&amp;x, &amp;y)</code>, using <code>*a</code> and <code>*b</code> in the body. The addresses are still copied, but both copies refer to the same objects. This is also why <code>scanf</code> needs <code>&amp;</code>.</p><p>C has no exceptions, so a function that can fail reports it through its result: return a value outside the valid range (for example <code>n</code> for "not found"), or return a status such as <code>bool</code> and write the real result through a pointer, or return <code>NULL</code> for pointer results. The caller must check it.</p>'),

    dict(kind='classic', week=12, title='Out Of Range Array Access',
         q='What does C do when a program writes to <code>values[10]</code> on an array of five elements? Why is it worse when the program does not crash, and how can you find such a bug?',
         answer='<p>Nothing checks the index. <code>values[i]</code> is defined as the object at address <code>values + i * sizeof(element)</code>, so the program simply reads or writes whatever lives at that address, and the behavior is undefined. Depending on layout it may hit padding (no visible effect), another local variable (that variable changes for no apparent reason), the saved return address (a crash far from the bug), or an unmapped page (an immediate segmentation fault).</p><p>The silent cases are the dangerous ones. A bug that always crashes gets fixed the same day; one that quietly corrupts a neighboring variable may hide for years and then surface somewhere innocent. It is also the defect class behind many security vulnerabilities.</p><p>Use tools: compile with <code>-Wall -Wextra -g -fsanitize=address</code>, and AddressSanitizer reports the exact line, the array and the offset of the access. In the code itself, keep the length next to the array, use <code>size_t</code> indices in the half-open range <code>[0, n)</code>, and check an index before using it when it comes from outside.</p>'),

    dict(kind='classic', week=13, title='Array Decay And sizeof',
         q='Inside a function with the parameter <code>int values[]</code>, <code>sizeof values</code> reports 8 (not 20), yet the function can still modify the caller\'s array. Explain both facts with array decay, and say why the length must be passed separately.',
         answer='<p>In most expressions an array name decays into a pointer to its first element, and <code>values[i]</code> is defined as <code>*(values + i)</code>. Decay does not happen as the operand of <code>sizeof</code> or <code>&amp;</code>, so where the array is declared <code>sizeof values</code> is the full size (20 for five <code>int</code>s). C has no array parameters: a parameter written <code>int values[]</code> is rewritten by the compiler to <code>int *values</code>, so inside the function <code>sizeof values</code> is the size of a pointer, typically 8.</p><p>The function can modify the caller\'s data because what was copied is the pointer: it still points at the caller\'s memory, so writing through it changes the original. Pass-by-value was never broken; the pointer itself was copied faithfully.</p><p>Since the function receives only an address, no length travels with it, so the length has to be passed as a separate parameter, typically a <code>size_t n</code>.</p>'),
]
