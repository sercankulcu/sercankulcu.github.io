# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=1, title='Which Tool Reports This Error',
         q='A build ends with <code>undefined reference to `printff`</code>. The message has no line and column, and no caret under the source. Which stage of the toolchain produced it?',
         options=['The preprocessor, because it could not paste in the header',
                  'The compiler proper, because it parsed an unknown name',
                  'The linker, because no definition of the called function was found',
                  'The assembler, because it could not encode the instruction'],
         ok=2,
         why='C: "undefined reference" is the linker\'s vocabulary. The call was accepted when the file was compiled; only when the linker searched all object files and libraries did it find that no body for the function exists. Compiler errors, by contrast, carry a file, line and column.'),

    dict(kind='mc', title='Compiled Ahead Of Time',
         q='Which statement describes how a C program reaches the processor, compared with a Python script?',
         options=['C is translated once into machine code, and the executable runs with no translator',
                  'C is translated line by line each time the program starts, just like Python',
                  'C source is read by the processor directly, so no translation step is needed',
                  'C is first turned into Python bytecode and then run by the Python interpreter'],
         ok=0,
         why='A: a compiler translates the whole program ahead of time into machine code for one processor family and writes a standalone executable. An interpreter, the usual way to run Python, translates while the program runs, every time. The processor itself understands only machine code, never source text.'),

    dict(kind='mc', title='Where Did My Program Go',
         q='In an empty directory you run <code>gcc hello.c</code> and then <code>./hello</code>. The shell answers <code>No such file or directory</code>. Why?',
         options=['The compile failed silently, because no warning flags were given',
                  'Without <code>-o hello</code> the executable was written as <code>a.out</code>',
                  'The executable was written next to the compiler, not in this directory',
                  'The program must be run as <code>./hello.c</code>, with the source extension'],
         ok=1,
         why='B: when no output name is given, the compiler writes <code>a.out</code>, a name inherited from early Unix. <code>./a.out</code> would run. Name the output explicitly with <code>-o hello</code>. A failed compile prints an error; it does not fail silently.'),

    dict(kind='mc', title='A Warning Is Not An Error',
         q='You add <code>int x = 5;</code> to <code>main</code> and never use <code>x</code>. With <code>-Wall -Wextra</code> the compiler prints <code>warning: unused variable \'x\'</code>. What is the state of the build?',
         options=['No executable was produced, because any diagnostic stops the build',
                  'An executable was produced; the compiler doubts the code but accepts it',
                  'An executable was produced, but it will crash when it reaches that line',
                  'The linker will remove <code>main</code>, because it contains dead code'],
         ok=1,
         why='B: a warning means the code is legal C and a program was built, but the compiler thinks it is probably not what you meant. An error means no program was produced. Nothing crashes because of an unused variable; the professional habit is still to fix every warning the day it appears.'),

    dict(kind='output', title='One Line From Three Calls',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("Hello, ");
    printf("world");
    printf("\n");
    printf("one\ntwo\n");
    printf("A\\n is %s\n", "one character");
    return 0;
}''',
         answer='<pre>Hello, world\none\ntwo\nA\\n is one character</pre><p><code>printf</code> writes exactly what it is given and adds no newline of its own, so the first three calls build one line. Inside a string literal <code>\\n</code> is a single newline character, so <code>"one\\ntwo\\n"</code> prints two lines. The escape <code>\\\\</code> is one backslash, so the last line shows a backslash followed by the letter n.</p>'),

    dict(kind='output', title='Counting Characters',
         q='<code>printf</code> returns the number of characters it wrote. What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int n = printf("Hello, world\n");
    printf("%d\n", n);
    n = printf("abc");
    printf("\n%d\n", n);
    return 0;
}''',
         answer='<pre>Hello, world\n13\nabc\n3</pre><p>"Hello, world" has 12 characters and <code>\\n</code> adds one more, a single newline character, so the first call returns 13. The second call writes three characters and no newline, so the next <code>printf</code> starts by ending that line and then prints 3.</p>'),

    dict(kind='output', title='Return Ends Main',
         q='What does this program print? (It compiles cleanly with <code>-Wall -Wextra</code>.)',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("start\n");
    printf("working\n");
    return 0;
    printf("finished\n");
}''',
         answer='<pre>start\nworking</pre><p><code>return 0;</code> ends <code>main</code> at once and hands 0, success, back to the operating system. The last <code>printf</code> is never reached. Statements run in order from the top of <code>main</code>, and nothing after the <code>return</code> is executed.</p>'),

    dict(kind='classic', title='The Error On The Wrong Line',
         q='This program fails to compile, and GCC reports <code>error: expected \';\' before \'return\'</code> on line 6. Find the real mistake, explain why the compiler names line 6, and state the general rule for reading such messages.',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("Hello, world\n")
    return 0;
}''',
         answer='<p>The semicolon is missing at the end of line 5, after the <code>printf</code> call. The compiler read the call, found no semicolon, and kept reading; only when it met <code>return</code> on line 6 could it be sure that something was wrong. A diagnostic reports where the compiler gave up, which is often one token after the real mistake.</p><p>The rules: read the file, line and column, then the word after them (<code>error</code>, <code>warning</code> or <code>note</code>); look at the caret and then at the line above it; fix only the first error and rebuild, because later messages are often caused by the first one.</p>'),

    dict(kind='classic', title='sqrt Is Declared But Not Found',
         q='A program includes <code>&lt;math.h&gt;</code> and calls <code>sqrt</code>. It compiles, but the build ends with <code>undefined reference to `sqrt\'</code>. Explain what the header did, what is missing, and how to fix it.',
         answer='<p>The header contains only the declaration of <code>sqrt</code>: its name, return type and parameter types. That was enough for the compile stage, which checked the call and left an unresolved reference in the object file. The body of the function lives in the math library, and the linker searches only the libraries it is told about. "undefined reference" is the linker reporting that no definition was found.</p><p>The fix is to name the library when linking: <code>gcc -Wall -Wextra -o prog prog.c -lm</code>. The difference between a declaration (in a header) and a definition (in a library or another object file) returns in week 28.</p>'),

    dict(kind='classic', title='The Change That Had No Effect',
         q='You fix a bug in <code>hello.c</code>, run <code>./hello</code>, and the old wrong output appears again. Give two likely causes and the habit that prevents this. Then explain, using what a running program is, why editing the source cannot change a program without a rebuild.',
         answer='<p>Likely causes: you did not rebuild after saving; you rebuilt a different file (for example <code>hello2.c</code>) or wrote the executable under another name such as <code>a.out</code>; or you are running a binary from another directory. The habit is to rebuild with an explicit command, <code>gcc -Wall -Wextra -g -o hello hello.c &amp;&amp; ./hello</code>, so that the run uses exactly what was just built.</p><p>The source file is only text on storage. What runs is the executable: machine code that the compiler produced from the source at the moment of the build. The operating system copies that file into memory and points the processor at its first instruction. Until the compiler runs again, the executable still contains the old instructions, whatever the source now says.</p>'),
]
