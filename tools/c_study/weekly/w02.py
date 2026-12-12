# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=2, title='What gcc -c Produces',
         q='You run <code>gcc -c era.c -o era.o</code>. What does <code>era.o</code> contain?',
         options=['Preprocessed C source with the headers pasted in and the comments removed',
                  'Assembly text with the string data and a call instruction',
                  'Machine code in an object file; library functions are still unresolved symbols',
                  'A finished executable in which printf is already connected to the library'],
         ok=2,
         why='C: <code>-c</code> stops after the assembler. The result is an object file with real machine instructions, and the functions it calls but does not define show up as undefined symbols (<code>U</code> in <code>nm</code>). The linker resolves them in the last phase. <code>-E</code> gives the first option and <code>-S</code> the second.'),

    dict(kind='mc', title='The Same File, Two Standards',
         q='<code>era.c</code> declares its loop variable inside the <code>for</code>. It compiles on a classmate\'s laptop but fails on yours with <code>\'for\' loop initial declarations are only allowed in C99 or C11 mode</code>. What is the best fix?',
         options=['Move the declaration of <code>i</code> above the loop in every file you write',
                  'Both of you pass <code>-std=c17</code>, so the standard is chosen on purpose',
                  'Reinstall the compiler, because a correct one accepts any valid C program',
                  'Add <code>-w</code> to the command line, so that the message is suppressed'],
         ok=1,
         why='B: the code did not change between the two machines; the language standard each compiler used by default did. A declaration inside <code>for</code> is C99, and your compiler was running in C89 mode. Naming the standard with <code>-std=</code> makes the question go away. Rewriting the code works but treats the symptom, and <code>-w</code> hides warnings, not errors.'),

    dict(kind='mc', title='What gcc -S Leaves Behind',
         q='Which command stops after the compiler proper and leaves human-readable assembly in a file?',
         options=['<code>gcc -E hello.c -o hello.i</code>',
                  '<code>gcc -S hello.c -o hello.s</code>',
                  '<code>gcc -c hello.c -o hello.o</code>',
                  '<code>gcc hello.o -o hello</code>'],
         ok=1,
         why='B: <code>-S</code> runs the preprocessor and the compiler proper and writes assembly text. <code>-E</code> stops even earlier and gives preprocessed C. <code>-c</code> also runs the assembler and gives a binary object file. The last command runs only the linker and produces the executable.'),

    dict(kind='mc', title='Which Standard Added It',
         q='Which language standard introduced <code>//</code> comments, declarations anywhere in a block and <code>long long</code>?',
         options=['C89, the first ANSI standard',
                  'C99, the 1999 revision',
                  'C11, the 2011 revision',
                  'C17, the 2018 revision'],
         ok=1,
         why='B: all three are C99 features. C89 introduced function prototypes, <code>void</code> and <code>const</code>; C11 added threads, atomics and <code>_Static_assert</code>; C17 added no features at all and only fixed defects in C11. This is why old toolchains in C89 mode reject much modern code.'),

    dict(kind='output', title='Which Standard Am I',
         q='The program is compiled with <code>-std=c17</code>. What does it print?',
         code=r'''#include <stdio.h>

int main(void)
{
#if __STDC_VERSION__ >= 201710L
    puts("C17 or later");
#elif __STDC_VERSION__ >= 199901L
    puts("C99 or C11");
#else
    puts("C89");
#endif
    printf("%ld\n", __STDC_VERSION__);
    return 0;
}''',
         answer='<pre>C17 or later\n201710</pre><p>The predefined macro <code>__STDC_VERSION__</code> holds the year and month of the standard the compiler was asked for: <code>201710L</code> for C17, <code>199901L</code> for C99, <code>202311L</code> for C23. The preprocessor tests it in the <code>#if</code> lines and keeps only one <code>puts</code>; the other two never reach the compiler. With <code>-std=c99</code> the same file would print "C99 or C11" and 199901.</p>'),

    dict(kind='output', title='What The Preprocessor Removes',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    puts("one");
    /* puts("two"); */
    puts("three /* not a comment */");
    // puts("four");
    puts("five // still text");
    return 0;
}''',
         answer='<pre>one\nthree /* not a comment */\nfive // still text</pre><p>The preprocessor replaces each comment with a space before the compiler sees the code, so the calls that print two and four are gone. Inside a string literal, however, <code>/*</code> and <code>//</code> are ordinary characters: comments are recognized only in code, so those strings are printed unchanged.</p>'),

    dict(kind='output', title='Macros Are Text',
         q='What does this program print?',
         code=r'''#include <stdio.h>

#define TIMES 3
#define GREETING "Hello"
#define TOTAL TIMES * 2

int main(void)
{
    printf("%s x%d\n", GREETING, TIMES);
    printf("TIMES\n");
    printf("%d\n", TOTAL + 1);
    printf("%d\n", 10 / TOTAL);
    return 0;
}''',
         answer='<pre>Hello x3\nTIMES\n7\n6</pre><p>The preprocessor replaces each macro name with its text before compilation. Names inside string literals are not replaced, so <code>"TIMES\\n"</code> prints the word itself. <code>TOTAL + 1</code> becomes <code>3 * 2 + 1</code>, which is 7. <code>10 / TOTAL</code> becomes the text <code>10 / 3 * 2</code>, which groups as <code>(10 / 3) * 2</code> = 3 * 2 = 6, not 10 / 6 = 1. The preprocessor knows nothing about C; writing <code>#define TOTAL (TIMES * 2)</code> would give 1.</p>'),

    dict(kind='classic', title='Why Unix In C Mattered',
         q='In 1973 Unix was rewritten from assembly language into C. Explain why this was a decisive event, and connect it to one feature of C that still looks odd today.',
         answer='<p>Assembly language is tied to one processor family: moving an assembly-language operating system to a new machine means rewriting it. Once Unix was written in C, moving it needed only a C compiler for the new machine, and the operating system itself could be recompiled. Portability came from the language rather than from rewriting by hand.</p><p>C was designed as a portable assembler for small machines of the early 1970s. That goal explains several features: there is no bounds checking because it would cost time and memory; strings end with <code>\'\\0\'</code> instead of storing a length; arrays decay into pointers; and the standard leaves some behavior undefined so that the compiler can produce fast code on any hardware.</p>'),

    dict(kind='classic', title='Reading nm Output',
         q='<code>nm hello.o</code> prints <code>T main</code> and <code>U puts</code>. Explain both lines, say which phase resolves the second one, and what you must add when the missing symbol is <code>sqrt</code> instead.',
         answer='<p><code>T main</code> means this object file defines <code>main</code> in its text (code) section. <code>U puts</code> means the file uses <code>puts</code> but does not contain its body: the symbol is undefined. GCC turned a <code>printf</code> of a plain string ending in a newline into the simpler <code>puts</code>.</p><p>The linker, the fourth phase, resolves every undefined symbol by finding a definition in the other object files or in libraries. It searches the C standard library automatically, so <code>puts</code> is found. Functions from other libraries must be named: for <code>sqrt</code> on Linux you add <code>-lm</code> to the link command, or the build ends with an "undefined reference" error.</p>'),

    dict(kind='classic', title='The Loop That Vanished',
         q='You compile <code>era.c</code>, which sums 0 to 4 in a loop, with <code>-O2 -S</code>. The loop is gone from the assembly and the constant 10 appears instead. Is this a compiler bug? Explain what the compiler is allowed to do, and why this freedom makes undefined behavior dangerous.',
         answer='<p>It is not a bug. The standard requires the compiler to preserve the observable behavior of the program, here the text printed, not its literal structure. The compiler can prove that the loop always produces 10, so it may compute the sum at compile time and emit the constant. This freedom is what makes optimizing compilers effective.</p><p>The same freedom becomes dangerous with undefined behavior. The compiler reasons on the assumption that undefined behavior never happens, for example that a signed addition never overflows. If the program does overflow, the compiler has reasoned from a false premise and may remove checks or reorder code, so the program can behave differently at <code>-O0</code> and <code>-O2</code>.</p>'),
]
