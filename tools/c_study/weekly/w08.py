QUESTIONS = [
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

    dict(kind='mc', title='The Prompt That Seems Skipped',
         q='The user types <code>42</code> and presses Enter once. What ends up in <code>initial</code>?',
         code=r'''int age;
char initial;
scanf("%d", &age);
scanf("%c", &initial);''',
         options=['The first character of the next line the user types',
                  'The newline character that the first call left behind',
                  'The digit 4, because <code>%c</code> rereads the whole line',
                  'Nothing; the call returns 0 and <code>initial</code> stays unset'],
         ok=1,
         why='B: <code>%d</code> stops at the newline and leaves it in the input buffer. <code>%d</code>, <code>%f</code> and <code>%s</code> skip leading whitespace, but <code>%c</code> does not, so the second call takes the leftover <code>\'\\n\'</code> at once and the program never pauses. Writing <code>" %c"</code>, with a leading space, skips the whitespace first.'),

    dict(kind='mc', title='Storing getchar In A char',
         q='What is wrong with this copy loop?',
         code=r'''char c;
while ((c = getchar()) != EOF) {
    putchar(c);
}''',
         options=['<code>c</code> cannot hold every byte and EOF apart, so the end test can fail',
                  '<code>putchar</code> needs an <code>int</code>, so this call does not compile',
                  'The extra parentheses make the comparison happen before the assignment',
                  'Nothing is wrong; <code>char</code> is the right type for reading characters'],
         ok=0,
         why='A: <code>getchar</code> returns an <code>int</code>: every possible byte value plus a distinct negative EOF. A <code>char</code> cannot represent all of those separately. Where plain <code>char</code> is unsigned, EOF becomes a positive value and the loop never ends; where it is signed, a byte 255 looks like EOF. The parentheses are required, not harmful, and <code>putchar</code> accepts the promoted <code>char</code>.'),

    dict(kind='mc', title='What scanf Returns On Empty Input',
         q='A program calls <code>scanf("%d", &amp;n)</code> and is run as <code>printf "" | ./prog</code>, so standard input is empty. What does <code>scanf</code> return?',
         options=['0, because no item could be converted from the empty input',
                  'EOF, a negative value: input ended before any conversion',
                  '1, and <code>n</code> is quietly set to 0 as a default value',
                  'It does not return; it keeps waiting until a number arrives'],
         ok=1,
         why='B: <code>scanf</code> returns the number of items it assigned, or EOF if input ended first. Empty or exhausted piped input gives EOF, not 0. A retry loop that only handles 0 (or that loops while the result is not 1) spins forever at end of input, which is why EOF must be handled as its own case and why every input program should be tested with empty input.'),

    dict(kind='output', title='What scanf Returns, Shown With sscanf',
         q='<code>sscanf</code> works like <code>scanf</code> but reads from a string, so this program needs no keyboard. What does it print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int a = 0, b = 0;
    int n1 = sscanf("42 17", "%d %d", &a, &b);
    printf("%d %d %d\n", n1, a, b);
    a = b = 0;
    int n2 = sscanf("42abc", "%d %d", &a, &b);
    printf("%d %d %d\n", n2, a, b);
    a = 0;
    int n3 = sscanf("abc", "%d", &a);
    printf("%d %d\n", n3, a);
    int n4 = sscanf("", "%d", &a);
    printf("%d\n", n4 == EOF);
    char c = 'x';
    int n5 = sscanf("7\nz", "%d%c", &a, &c);
    printf("%d %d %d\n", n5, a, c == '\n');
    return 0;
}''',
         answer='<pre>2 42 17\n1 42 0\n0 0\n1\n2 7 1</pre><p>The return value counts the items actually assigned. With <code>"42abc"</code> the first <code>%d</code> reads 42 and stops at <code>a</code>; the second <code>%d</code> cannot convert <code>abc</code>, so the result is 1 and <code>b</code> keeps its old value. With <code>"abc"</code> nothing is converted: the result is 0 and <code>a</code> is untouched. An empty input ends before any conversion, so the result is EOF, not 0. Finally <code>%c</code> does not skip whitespace, so it takes the newline that follows 7.</p>'),

    dict(kind='output', title='More Conversion Specifications',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("[%-6s|%6s]\n", "ab", "cd");
    printf("[%g][%g][%.3g]\n", 2.50, 100.0, 3.14159);
    printf("[%#x][%#o][%c]\n", 255, 8, 'A' + 2);
    float f = 1.5f;
    printf("[%f][%.1f][%6.2f]\n", f, f, -f);
    unsigned u = 4000000000u;
    printf("[%u][%zu]\n", u, sizeof(char));
    return 0;
}''',
         answer='<pre>[ab    |    cd]\n[2.5][100][3.14]\n[0xff][010][C]\n[1.500000][1.5][ -1.50]\n[4000000000][1]</pre><p><code>%-6s</code> left-aligns in six columns and <code>%6s</code> right-aligns. <code>%g</code> drops trailing zeros, and with <code>%.3g</code> the precision is the number of significant digits, not decimals. The <code>#</code> flag adds the <code>0x</code> or leading <code>0</code> prefix. <code>\'A\' + 2</code> is 67, printed by <code>%c</code> as C. A <code>float</code> argument is promoted to <code>double</code>, so <code>%f</code> serves both; plain <code>%f</code> prints six decimals. The width 6 in <code>%6.2f</code> includes the minus sign. <code>%u</code> prints an <code>unsigned</code> and <code>%zu</code> a <code>size_t</code>.</p>'),

    dict(kind='classic', title='Why printf Cannot Check Its Arguments',
         q='<code>printf("%d\\n", 3.14);</code> compiles (with a warning) and prints a meaningless number. Explain why <code>printf</code> itself cannot detect the mistake, who can, and why <code>%f</code> is correct for both <code>float</code> and <code>double</code>.',
         answer='<p><code>printf</code> is a variadic function. At run time it receives the format string and a list of extra arguments with no type information attached; the format string is the only description of them it has. <code>%d</code> tells it to fetch an <code>int</code>, so it reads an int-sized piece from where an <code>int</code> argument would be, while the caller actually passed a <code>double</code>. The behavior is undefined: a wrong number here, and with <code>%s</code> and an integer, usually a crash, because the integer is treated as an address.</p><p>The compiler can check when the format is a string literal it can see. That is <code>-Wformat</code>, enabled by <code>-Wall</code>: "format \'%d\' expects argument of type \'int\', but argument 2 has type \'double\'". Treat it as an error. It cannot help when the format is built at run time.</p><p>There is no length modifier for <code>float</code> because a <code>float</code> passed to a variadic function is promoted to <code>double</code> automatically. By the time <code>printf</code> sees the value it is always a <code>double</code>, so <code>%f</code> is right for both.</p>'),

    dict(kind='classic', title='An Input Loop That Cannot Hang',
         q='Write <code>bool read_positive(int *out)</code> that reads integers with <code>scanf</code> until the user enters one greater than zero, stores it through <code>out</code> and returns <code>true</code>. It must return <code>false</code> if input ends, and must never spin on bad input. Name the three outcomes of each <code>scanf</code> call it has to distinguish.',
         answer='<pre>static bool discard_line(void)\n{\n    int c;\n    while ((c = getchar()) != \'\\n\') {\n        if (c == EOF) {\n            return false;\n        }\n    }\n    return true;\n}\n\nbool read_positive(int *out)\n{\n    for (;;) {\n        printf("positive number: ");\n        fflush(stdout);\n        int value;\n        int got = scanf("%d", &amp;value);\n        if (got == EOF) {\n            return false;\n        }\n        if (!discard_line()) {\n            return false;\n        }\n        if (got == 0) {\n            fprintf(stderr, "not a number\\n");\n        } else if (value &lt;= 0) {\n            fprintf(stderr, "%d is not positive\\n", value);\n        } else {\n            *out = value;\n            return true;\n        }\n    }\n}</pre><p>The three outcomes are: EOF (input ended: give up and return <code>false</code>), 0 (the text was not a number: it is still in the buffer, so it must be discarded before asking again, or the loop spins), and 1 (a number was read, but it may still be out of range). Discarding the rest of the line after every attempt also removes the trailing newline and any text such as <code>42abc</code>. <code>fflush(stdout)</code> makes the prompt appear before the program blocks, and messages go to <code>stderr</code> so they survive output redirection. Test it with <code>abc</code>, <code>-5</code>, <code>42abc</code> and <code>printf "" | ./prog</code>.</p>'),

    dict(kind='classic', title='%s Without A Width, And What Professionals Do',
         q='What is wrong with <code>char name[10]; scanf("%s", name);</code>? Give the minimal fix, and explain the approach most production C uses for reading input instead of <code>scanf</code>.',
         answer='<p><code>%s</code> writes characters until it meets whitespace, with no knowledge of how large the array is. A 50-character word writes 50 bytes plus a terminator into a 10-byte array: a buffer overflow, the same defect class as <code>gets</code>, which C11 removed from the language. (Note also that <code>name</code> needs no <code>&amp;</code>; the array already converts to an address.)</p><p>The minimal fix is a width one less than the array size, leaving room for the terminator: <code>scanf("%9s", name)</code>. Longer input is then left in the buffer for the next call, which still has to be handled.</p><p>Production code usually reads a whole line with <code>fgets(buf, sizeof buf, stdin)</code> and then interprets it with <code>strtol</code> or <code>sscanf</code>. That separates getting the input from interpreting it: <code>fgets</code> is bounded, nothing unpredictable is left in the buffer, and a parse error can be reported without any recovery loop. Week 23 builds that version.</p>'),
]
