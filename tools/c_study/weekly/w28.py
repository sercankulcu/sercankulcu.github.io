# Study questions for "Programming with C", week 28.
# The first entries are copied unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=28, title='Variable Defined In Header',
         q='<code>config.h</code> contains <code>int verbose = 0;</code> with a correct include guard, and two .c files include it. What happens?',
         options=['The linker reports a multiple definition of verbose, defined in each file',
                  'The compiler reports a redefinition error, because the guard fails across files',
                  'The program links, and the two files each use their own private verbose',
                  'The program links, and the files share one verbose, as extern was assumed'],
         ok=0,
         why='A: the guard only stops a second inclusion within one translation unit. Each .c file gets its own definition of an external name, so the linker finds two. The fix is <code>extern int verbose;</code> in the header and the single definition <code>int verbose = 0;</code> in one .c file. Static would give private copies, but this declaration is not static.'),
    dict(kind='output', week=28, title='Macro Pitfalls',
         q='What does this program print?',
         code='''#include <stdio.h>

#define SQUARE_BAD(x) x * x
#define SQUARE(x) ((x) * (x))
#define MAX(a, b) ((a) > (b) ? (a) : (b))
#define STR(x) #x

int main(void)
{
    int i = 5;
    int j = 3;
    int m;

    printf("%d %d\\n", SQUARE_BAD(2 + 3), SQUARE(2 + 3));
    m = MAX(i++, j);
    printf("%d %d\\n", m, i);
    printf("%s\\n", STR(SQUARE(2 + 3)));
    return 0;
}
''',
         answer='<pre>11 25\n6 7\nSQUARE(2 + 3)\n</pre><p><code>SQUARE_BAD(2 + 3)</code> expands to <code>2 + 3 * 2 + 3</code>, which is 11; the parenthesized version gives 25. <code>MAX(i++, j)</code> evaluates its first argument twice: the comparison sees 5 and increments i to 6, and the chosen branch yields 6 and increments i to 7. The <code>#</code> operator turns its argument into a string without expanding it.</p>'),

    dict(kind='mc', title='static On A Helper Function',
         q='In <code>intarray.c</code>, the helper is declared <code>static bool grow(IntArray *a)</code>. What does <code>static</code> do here?',
         options=['It keeps the function in memory for the whole run of the program',
                  'It gives the name internal linkage, so other files cannot call it',
                  'It makes the compiler inline every call to grow in this file',
                  'It lets grow keep the value of its local variables between calls'],
         ok=1,
         why='B: at file scope <code>static</code> means internal linkage: the name is visible only in this translation unit. Another file may define its own <code>grow</code> without a link-time collision, the reader knows it is an implementation detail, and the compiler can optimize knowing all callers. All functions exist for the whole run (A); inlining is the compiler\'s choice (C); D describes a <code>static</code> local variable, a different use of the keyword.'),

    dict(kind='mc', title='The Branch Nobody Builds',
         q='A project has a large <code>#ifdef _WIN32 … #else … #endif</code> block and is built only on Linux. What is the risk?',
         options=['The Windows branch makes the Linux executable larger than needed',
                  'The preprocessor rejects the file, since _WIN32 is not defined',
                  'Errors in the Windows branch go unseen; it is never compiled',
                  'Both branches are compiled, so the program defines everything twice'],
         ok=2,
         why='C: the preprocessor removes the branch that is not selected before the compiler sees the file, so a syntax error, a stale function call or a type mismatch in the Windows code is reported only when someone builds on Windows. The unselected text does not reach the executable (A), an undefined macro in <code>#ifdef</code> is simply false (B), and only one branch is compiled (D). Keep conditional regions small.'),

    dict(kind='mc', title='A Semicolon In A Macro',
         q='A header contains <code>#define LIMIT 10;</code>. Which use of it fails to compile?',
         options=['<code>int table[LIMIT];</code>, since it becomes <code>int table[10;];</code>',
                  '<code>int n = LIMIT</code>, since the line has no semicolon of its own',
                  '<code>return LIMIT;</code>, since a return cannot use a macro name',
                  '<code>printf("LIMIT\\n");</code>, since the macro is replaced inside the string'],
         ok=0,
         why='A: the replacement text is everything after the name, including the semicolon, so the array size becomes <code>10;</code>. B happens to compile because the macro supplies the missing semicolon, and C becomes <code>return 10;;</code>, an extra empty statement, which is legal. Macros are never replaced inside string literals, so D prints the word LIMIT. The fix is <code>#define LIMIT 10</code>, or better a <code>const</code> or <code>enum</code> constant.'),

    dict(kind='output', title='Stringify, Paste And Predefined Names',
         q='The program is compiled with <code>-std=c17</code>. What does it print?',
         code=r'''#include <stdio.h>

#define STR(x) #x
#define CAT(a, b) a ## b
#define SHOW(e) printf("%s = %d\n", #e, (e))

int main(void)
{
    int width = 4, height = 3;
    int CAT(are, a) = width * height;

    SHOW(width + height * 2);
    SHOW(area);
    printf("%s\n", STR(CAT(x, y)));
    printf("%s %ld\n", __func__, (long)__STDC_VERSION__);
    return 0;
}
''',
         answer='<pre>width + height * 2 = 10\narea = 12\nCAT(x, y)\nmain 201710\n</pre><p><code>#e</code> turns the argument text into a string literal, so <code>SHOW</code> prints the expression it evaluates, which is the idea behind a TRACE macro. <code>##</code> pastes two tokens into one, so <code>CAT(are, a)</code> declares a variable named <code>area</code>. An argument of <code>#</code> is not macro-expanded first, so <code>STR(CAT(x, y))</code> gives the text "CAT(x, y)". <code>__func__</code> is the name of the enclosing function, and <code>__STDC_VERSION__</code> is 201710L for C17.</p>'),

    dict(kind='output', title='Conditional Compilation And do-while(0)',
         q='<code>DEBUG</code> is not defined. What does this program print?',
         code=r'''#include <stdio.h>

#define LEVEL 2
#define RESET(a, b) a = 0; b = 0
#define RESET_OK(a, b) do { a = 0; b = 0; } while (0)

int main(void)
{
#if LEVEL >= 2
    puts("verbose");
#elif LEVEL == 1
    puts("normal");
#endif
#ifdef DEBUG
    puts("debug build");
#endif
    int x = 5, y = 7, flag = 0;
    if (flag) RESET(x, y);
    printf("%d %d\n", x, y);
    x = 5, y = 7;
    if (flag) RESET_OK(x, y);
    printf("%d %d\n", x, y);
    return 0;
}
''',
         answer='<pre>verbose\n5 0\n5 7\n</pre><p><code>#if</code> evaluates the integer expression at preprocessing time and keeps only the first true branch; the <code>#ifdef DEBUG</code> block is removed because the macro is not defined (a <code>-DDEBUG</code> option would add it). <code>RESET</code> expands to two statements, and <code>if</code> controls only the first, so <code>b = 0</code> always runs and <code>y</code> becomes 0. Wrapping the body in <code>do { … } while (0)</code> makes it one statement that also needs the usual semicolon.</p>'),

    dict(kind='classic', title='A Shared Variable Across Files',
         q='Several source files need to read and write one program-wide setting <code>verbose</code>, and they also call <code>void set_verbose(int level)</code>. Write <code>config.h</code> and <code>config.c</code> correctly, and say what each line achieves.',
         answer='<pre>/* config.h */\n#ifndef CONFIG_H\n#define CONFIG_H\n\nextern int verbose;            /* declaration: it exists somewhere */\nvoid set_verbose(int level);   /* declaration of the function      */\n\n#endif /* CONFIG_H */\n\n/* config.c */\n#include "config.h"\n\nint verbose = 0;               /* the one definition */\n\nstatic int clamp(int v)        /* helper: internal linkage */\n{\n    return v &lt; 0 ? 0 : v &gt; 3 ? 3 : v;\n}\n\nvoid set_verbose(int level)\n{\n    verbose = clamp(level);\n}</pre><p>The include guard stops a second inclusion within one translation unit. The header only <em>declares</em> the variable with <code>extern</code>, so every file that includes it refers to the same object; exactly one source file <em>defines</em> it, so the linker finds one definition instead of one per file. <code>config.c</code> includes its own header, so the compiler checks that the declarations and definitions agree. The helper is <code>static</code>, because it is not part of the interface.</p>'),

    dict(kind='classic', title='Designing An Opaque Stack',
         q='Write the header of a stack of <code>int</code> whose layout is completely hidden from callers. Then say what a caller can no longer do, what the library author gains, and what it costs.',
         answer='<pre>/* stack.h */\n#ifndef STACK_H\n#define STACK_H\n#include &lt;stdbool.h&gt;\n#include &lt;stddef.h&gt;\n\ntypedef struct Stack Stack;          /* incomplete type */\n\nStack *stack_create(void);           /* NULL on failure */\nvoid   stack_destroy(Stack *s);      /* NULL is allowed */\nbool   stack_push(Stack *s, int value);\nbool   stack_pop(Stack *s, int *out);\nsize_t stack_size(const Stack *s);\n\n#endif</pre><p>The definition <code>struct Stack { … };</code> appears only in <code>stack.c</code>. A caller can hold and pass a <code>Stack *</code>, but cannot declare a <code>Stack</code> variable, apply <code>sizeof</code> to it, or reach a member; those are compile errors on an incomplete type.</p><p>Gain: the author may change the representation (array, linked list, extra fields) without breaking or even recompiling callers, and the invariants cannot be violated from outside. Cost: every object is allocated by a create function (usually on the heap), every access is a function call that cannot be inlined across files, and callers must remember to call <code>stack_destroy</code>.</p>'),

    dict(kind='classic', title='Macro Or Inline Function',
         q='Replace <code>#define MAX(a, b) ((a) &gt; (b) ? (a) : (b))</code> with a function for <code>int</code>. Explain which problem of the macro the function removes, which one the parentheses had already solved, and what the macro can do that the function cannot.',
         answer='<pre>static inline int max_int(int a, int b)\n{\n    return a &gt; b ? a : b;\n}</pre><p>Put it in a header if several files need it; <code>static inline</code> lets each file have its own copy without a multiple-definition error, and the compiler can inline it at <code>-O2</code>, so it costs nothing.</p><p>The parentheses already fix <b>precedence</b>: <code>MAX(x, y) + 1</code> and arguments such as <code>a &amp; b</code> group correctly. They cannot fix <b>double evaluation</b>: the chosen argument appears twice in the expansion, so <code>MAX(i++, j)</code> increments <code>i</code> twice when it is larger and <code>MAX(f(), g())</code> calls one function twice. A function evaluates each argument exactly once, and its parameters are type-checked.</p><p>What is lost is genericity: the macro works for <code>int</code>, <code>double</code> and pointers alike, while the function needs one version per type (or <code>_Generic</code> in C11 to choose among them).</p>'),
]
