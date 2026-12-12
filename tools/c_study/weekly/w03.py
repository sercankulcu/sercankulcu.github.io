# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=3, title='Reporting Failure From Main',
         q='A program cannot open its input file and prints a message to <code>stderr</code>. What should <code>main</code> do so that a shell script running <code>./prog &amp;&amp; next_step</code> behaves correctly?',
         options=['Return 0, because the message already told the user what went wrong',
                  'Return <code>EXIT_FAILURE</code>, a non-zero status the shell can test',
                  'Return <code>EXIT_SUCCESS</code>, because the program itself ran to the end',
                  'Declare <code>void main(void)</code>, so that no status is reported at all'],
         ok=1,
         why='B: the value returned from <code>main</code> is the exit status, and <code>&amp;&amp;</code>, <code>||</code> and <code>$?</code> branch on it; zero means success, anything else means failure. A program that always returns 0 breaks every script around it. <code>void main()</code> is not standard C.'),

    dict(kind='mc', title='The Stray Semicolon',
         q='With <code>x</code> equal to -3, what does this fragment print?',
         code=r'''if (x > 0);
{
    puts("positive");
}
puts("done");''',
         options=['Only "done", because the condition is false and the block is skipped',
                  '"positive" and then "done", because the <code>if</code> controls an empty statement',
                  'Nothing, because the compiler rejects a semicolon after the condition',
                  'Only "positive", because the second <code>puts</code> belongs to the <code>if</code>'],
         ok=1,
         why='B: the semicolon after the condition is an empty statement, and that empty statement is all the <code>if</code> controls. The braces that follow form an ordinary block that always runs. The code is legal; at best a warning such as <code>-Wempty-body</code> points it out.'),

    dict(kind='mc', title='Angle Brackets Or Quotes',
         q='What is the difference between <code>#include &lt;stdio.h&gt;</code> and <code>#include "grid.h"</code>?',
         options=['Angle brackets search the system include directories; quotes look next to the source first',
                  'Angle brackets paste in the whole library; quotes paste in only the declarations',
                  'Angle brackets are C syntax; quotes are a GNU extension that other compilers reject',
                  'Angle brackets include the file once; quotes include it again at every use'],
         ok=0,
         why='A: both forms paste a header\'s text in place. The difference is where the preprocessor looks: <code>&lt;...&gt;</code> searches the system include directories, while <code>"..."</code> first looks in the directory of the source file and then falls back to the system directories. Headers hold declarations, never library bodies, whichever form is used.'),

    dict(kind='mc', title='The Useful Comment',
         q='Which comment is most useful to the next reader of the code?',
         options=['<code>count = count + 1; /* add one to count */</code>',
                  '<code>count = count + 1; /* increment the variable */</code>',
                  '<code>count = count + 1; /* first byte is lost, so retry */</code>',
                  '<code>count = count + 1; /* count is an int variable */</code>'],
         ok=2,
         why='C: a comment should say why, because the code already says what. The other three only restate the statement, which doubles the maintenance burden and eventually contradicts the code when it changes. The third records a reason that cannot be seen in the code itself.'),

    dict(kind='output', title='Conversion Specifiers',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int count = 42;
    double ratio = 0.5;
    char grade = 'A';
    printf("count = %d\n", count);
    printf("ratio = %f\n", ratio);
    printf("grade = %c\n", grade);
    printf("%d items at %f each\n", 3, 1.25);
    printf("100%% done, say \"%s\"\n", "hi");
    return 0;
}''',
         answer='<pre>count = 42\nratio = 0.500000\ngrade = A\n3 items at 1.250000 each\n100% done, say "hi"</pre><p>Each <code>%</code> conversion takes the next argument in order. <code>%f</code> prints six digits after the decimal point by default. <code>%c</code> prints the character, not its code. <code>%%</code> prints a single percent sign, and <code>\\"</code> puts a double quote inside the string.</p>'),

    dict(kind='output', title='A Block Makes A Scope',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int value = 1;
    {
        int value = 2;
        printf("inner %d\n", value);
    }
    printf("outer %d\n", value);
    {
        int extra = value + 10;
        printf("extra %d\n", extra);
    }
    return 0;
}''',
         answer='<pre>inner 2\nouter 1\nextra 11</pre><p>A block creates a new scope. The inner <code>value</code> is a separate variable that hides the outer one only inside its braces; when the block ends it no longer exists, and the outer <code>value</code>, still 1, is visible again. <code>extra</code> likewise exists only inside the second block. Reusing a name like this is legal but makes code hard to read.</p>'),

    dict(kind='output', title='The Unreadable Program',
         q='This is the "before" version of the week\'s worked example. It compiles cleanly. What does it print?',
         code=r'''#include <stdio.h>
int main(void){int a=5,b=3,c;c=a*b;printf("%d\n",c);
int d=0;for(int i=1;i<=c;i++){d+=i;}printf("%d\n",d);return 0;}''',
         answer='<pre>15\n120</pre><p><code>c</code> is 5 * 3 = 15, the number of cells in a 5 by 3 grid. The loop adds 1 + 2 + ... + 15, which is 15 * 16 / 2 = 120. The compiler accepts this layout without complaint, but a reader has to work out what the two numbers mean; the rewritten version names them <code>cell_count</code> and <code>running_total</code> and labels its output.</p>'),

    dict(kind='classic', title='Three Defects In Main',
         q='The program below compiles on some compilers and prints the name. Find three things that are wrong with it and give the corrected code.',
         code=r'''#include <stdio.h>

void main(void)
{
    FILE *in = fopen("names.txt", "r");
    if (in == NULL) {
        printf("cannot open names.txt\n");
        return;
    }
    char name[] = "Ada";
    printf(name);
}''',
         answer='<p>1. <code>void main</code> is not standard C. The portable forms are <code>int main(void)</code> and <code>int main(int argc, char *argv[])</code>.</p><p>2. On failure the program reports no failure status, so a script running it sees success. That path should print to <code>stderr</code> and <code>return EXIT_FAILURE;</code>, and the normal path should return <code>EXIT_SUCCESS</code> (both from <code>&lt;stdlib.h&gt;</code>).</p><p>3. <code>printf(name)</code> uses data as the format string. If the text ever contains <code>%</code>, <code>printf</code> reads arguments that were never passed. Write <code>printf("%s\\n", name)</code>.</p><pre>int main(void)\n{\n    FILE *in = fopen("names.txt", "r");\n    if (in == NULL) {\n        fprintf(stderr, "cannot open names.txt\\n");\n        return EXIT_FAILURE;\n    }\n    char name[] = "Ada";\n    printf("%s\\n", name);\n    fclose(in);\n    return EXIT_SUCCESS;\n}</pre>'),

    dict(kind='classic', title='What Goes Into The Repository',
         q='You start a Git repository for the course. Explain why <code>a.out</code> and <code>.o</code> files should not be committed, write a short <code>.gitignore</code> for a C project, and give an example of a good and a poor commit message.',
         answer='<p>Build products are derived data: the build can recreate them from the source at any time. Committing them makes the repository large, makes every rebuild appear as a change, and causes merge conflicts in binary files that cannot be merged. Track the inputs, not the outputs.</p><pre>*.o\n*.a\n*.so\n*.exe\na.out\n/build/\n.vscode/</pre><p>Create this file before the first commit. A good commit message describes one change in the imperative mood, for example <code>Fix off-by-one in row count</code>. <code>updated main.c</code> is poor: it names a file but does not say what changed or why. Small commits that each contain one idea make the history readable and a bad change easy to find.</p>'),

    dict(kind='classic', title='Why Format At All',
         q='The compiler ignores whitespace, so <code>int main(void){printf("ready\\n");return 0;}</code> on one line is a correct program. Give two reasons to format and name code carefully anyway, and say how a team avoids arguing about style.',
         answer='<p>First, the compiler is not the audience; people are. Code is read many more times than it is written, often by someone else or by you months later, and names such as <code>cell_count</code> instead of <code>c</code> say what a value means. Second, dense formatting hides bugs: a misplaced brace or a stray semicolon is easy to miss in a long line and obvious in indented code.</p><p>A team settles style once with a tool. A <code>.clang-format</code> file at the root of the project and <code>clang-format -i</code> on every file formats all the code the same way, so nobody spends time on brace placement. The tool handles layout; people still choose names, keep one statement per line, and write comments that explain why.</p>'),
]
