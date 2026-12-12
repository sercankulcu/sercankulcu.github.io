# Programming with C, week 17 study questions (English).
# The first 1 come unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=17, title='Zeroed Global Array Size',
         q='A program declares <code>int table[2500000];</code> at file scope with no initializer, yet its executable file is only a few kilobytes. Why?',
         options=['The array is placed in .data and the linker compresses the long run of zero bytes',
                  'The array is placed in .rodata, because every byte is constant and can be shared',
                  'It goes in .bss: only its size is recorded, and the loader zeroes it at startup',
                  'The array is allocated on the heap at startup, so nothing of it is stored in the file'],
         ok=2,
         why='C: zero-initialized statics live in .bss. Only the total size is recorded in the executable; the loader reserves and clears that much memory before <code>main</code> runs. .data would have to store the contents, .rodata is for read-only data, and static objects are not taken from the heap.'),

    dict(kind='mc', title='Block Scope, Whole-Run Lifetime',
         q='Which kind of variable has block scope but static storage duration?',
         options=['A <code>static</code> variable declared inside a function body',
                  'A <code>static</code> variable declared at file scope, outside functions',
                  'A plain local variable declared at the top of a function body',
                  'A function parameter, which lives in the frame of each call'],
         ok=0,
         why='A: a static local can be named only inside its block, yet it exists for the whole run and keeps its value between calls. That is the standard example of scope and duration being independent. B has file scope (static there restricts linkage), and C and D have automatic duration: they die when the call returns.'),

    dict(kind='mc', title='Which Variables Start At Zero',
         q='In the code below, which variables are guaranteed to be zero when <code>f</code> is first entered?',
         code=r'''int g;

void f(void)
{
    int a;
    static int b;
    /* ... */
}''',
         options=['Only <code>g</code> and <code>b</code>, the two objects with static duration',
                  'All three, because C zeroes every variable that has no initializer',
                  'Only <code>g</code>, because file-scope objects are the only ones zeroed',
                  'Only <code>a</code> and <code>b</code>, the two declared inside the function'],
         ok=0,
         why='A: every object with static storage duration, at file scope or a static local, is zero-initialized before <code>main</code> runs (it lives in .bss). <code>a</code> is automatic: it is created by moving the stack pointer and holds whatever the previous call left there, so reading it before assigning is undefined.'),

    dict(kind='mc', title='Writing To A String Literal',
         q='<code>char *s = "hello"; s[0] = \'H\';</code> compiles, then crashes on a typical Linux system. Why?',
         options=['The literal is in .rodata, which the hardware marks as read-only',
                  'The literal is on the stack, and that frame has already been popped',
                  'The literal is on the heap, and it was freed when the line finished',
                  'The literal is in .bss, which is reserved for zero-valued data only'],
         ok=0,
         why='A: string literals are stored in the read-only data section, and the memory management unit refuses the write, so the process gets a fatal signal. In C terms, modifying a literal is undefined behavior; declaring the pointer <code>const char *</code> turns the mistake into a compile error. If you need a writable copy, use an array: <code>char s[] = "hello";</code>.'),

    dict(kind='output', title='A Static Local Keeps Its Value',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int next_id(void)
{
    static int id = 100;
    return id++;
}

static int fresh(void)
{
    int n = 100;
    return n++;
}

int main(void)
{
    for (int i = 0; i < 3; i++) {
        int a = next_id();
        int b = fresh();
        printf("%d %d\n", a, b);
    }
    return 0;
}
''',
         answer='<pre>100 100\n101 100\n102 100\n</pre><p><code>id</code> is initialized once, before <code>main</code>, and survives between calls, so each call returns the current value and leaves it one higher. <code>n</code> is automatic: it is created and set to 100 on every call, and the increment is lost when the frame is popped.</p>'),

    dict(kind='output', title='Shadowing In Nested Blocks',
         q='What does this program print? (It compiles without warnings unless <code>-Wshadow</code> is added.)',
         code=r'''#include <stdio.h>

int count = 1;

static void show(void)
{
    printf("%d\n", count);
}

int main(void)
{
    int count = 2;
    printf("%d\n", count);
    {
        int count = 3;
        count++;
        printf("%d\n", count);
    }
    count += 10;
    printf("%d\n", count);
    show();
    return 0;
}
''',
         answer='<pre>2\n4\n12\n1\n</pre><p>Each inner declaration hides the outer one for the rest of its block. The innermost <code>count</code> becomes 4 and disappears at its closing brace; the <code>count</code> of <code>main</code> was never touched, so adding 10 gives 12. <code>show</code> is outside <code>main</code> and sees only the file-scope variable, which is still 1. <code>-Wshadow</code> is not part of <code>-Wall</code> or <code>-Wextra</code>, so this kind of accident goes unreported unless you ask.</p>'),

    dict(kind='output', title='Statics Start At Zero',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int table[5];
static double ratio;

static int bump(void)
{
    static int calls;
    return ++calls;
}

int main(void)
{
    static char name[8];
    table[2] = 7;
    printf("%d %d %d\n", table[0], table[2], table[4]);
    printf("%.1f [%s]\n", ratio, name);
    bump();
    bump();
    printf("%d\n", bump());
    return 0;
}
''',
         answer='<pre>0 7 0\n0.0 []\n3\n</pre><p>Every object here has static storage duration, so each starts at zero without an initializer: the untouched array elements are 0, the <code>double</code> is 0.0, and the static <code>char</code> array is all zero bytes, which is the empty string. <code>calls</code> starts at 0 and keeps its value, so the third call returns 3. An automatic array or counter would have held garbage instead.</p>'),

    dict(kind='classic', title='Two Meanings Of static',
         q='The keyword <code>static</code> means different things at file scope and inside a function. Explain both with an example, and name one cost of a static local.',
         answer='<p>Inside a function, <code>static</code> changes the storage duration: <code>static int calls = 0;</code> has block scope but lives for the whole run, is initialized once before <code>main</code>, and keeps its value between calls. It suits a counter or cache private to one function.</p><p>At file scope every variable already has static duration, so there <code>static</code> changes linkage instead: <code>static int helper_count;</code> or <code>static void helper(void)</code> cannot be referenced from another <code>.c</code> file. This is how C hides a module\'s internals (week 28).</p><p>The cost of a static local is that the function is no longer reentrant: nested calls and threads share the one variable. <code>strtok</code> is the standard library\'s example of the problem.</p>'),

    dict(kind='classic', title='The Large Local Array',
         q='This function crashes with a segmentation fault and no message as soon as it is called. Explain why, why there is no error to check, and give two fixes.',
         code=r'''void analyse(void)
{
    int samples[4000000];
    samples[0] = 1;
    /* ... */
}''',
         answer='<p><code>samples</code> is a local, so it lives in the stack frame. Four million <code>int</code> is about 16 MB, more than the whole stack (typically 8 MB on Linux, 1 MB on Windows). The frame runs past the stack into an unmapped guard page and the operating system delivers a fatal signal.</p><p>There is nothing to check because creating a frame is just a stack-pointer adjustment: there is no allocation call that could return NULL. AddressSanitizer reports it as stack-overflow, but the language gives you no error code.</p><p>Fixes: allocate the array on the heap with <code>malloc(4000000 * sizeof *samples)</code>, check the result and free it; or, if one instance for the whole run is enough and the function need not be reentrant, make it <code>static</code> so it moves to .bss. Large data belongs on the heap by default.</p>'),

    dict(kind='classic', title='From Global State To A Parameter',
         q='Rewrite these three functions so that they no longer share a global variable, and name two concrete costs of the original design.',
         code=r'''int total = 0;
void add(int n)   { total += n; }
void reset(void)  { total = 0; }
int  report(void) { return total; }''',
         answer='<pre>typedef struct { int total; } Accumulator;\n\nvoid add(Accumulator *a, int n)   { a-&gt;total += n; }\nvoid reset(Accumulator *a)        { a-&gt;total = 0; }\nint  report(const Accumulator *a) { return a-&gt;total; }</pre><p>The state is now passed explicitly. Each caller can have as many independent accumulators as it needs, and the <code>const</code> on <code>report</code> states that it only reads.</p><p>Costs of the global version (any two): you cannot understand <code>report</code> without tracing every call to <code>add</code> and <code>reset</code> anywhere in the program; tests must reset the shared state and cannot run in parallel; there can only ever be one total, so the code cannot be reused for two sums; and two threads calling <code>add</code> at once corrupt the value.</p>'),
]
