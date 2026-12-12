# -*- coding: utf-8 -*-
CODE_38 = r'''#include <stdio.h>

struct point { int x, y; };

static inline int dist2(const struct point *p)
{
    return p->x * p->x + p->y * p->y;
}

int main(void)
{
    printf("%d\n", dist2(&(struct point){ 3, 4 }));

    int *a = (int[]){ 1, 2, 3 };
    a[1] = 20;
    printf("%d %d %d\n", a[0], a[1], a[2]);

    int total = 0;
    for (int i = 0; i < 3; i++) {
        struct point *p = &(struct point){ i, i + 1 };
        total += dist2(p);
    }
    printf("%d\n", total);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=38, title='Compound Literals',
         q='What does this program print?',
         code=CODE_38,
         answer='<pre>25\n1 20 3\n19</pre><p>A compound literal is an unnamed object. <code>(struct point){ 3, 4 }</code> gives 9 + 16 = 25, and <code>(int[]){ 1, 2, 3 }</code> is a modifiable array, so <code>a[1] = 20</code> is legal. A compound literal inside a block lasts until the end of that block, so each loop pass has its own point: 1 + 5 + 13 = 19.</p>'),
    dict(kind='mc', week=38, title='What volatile Guarantees',
         q='Two threads execute <code>counter++</code> on a global declared <code>volatile int counter</code>. What does <code>volatile</code> do for this program?',
         options=['It makes the increment atomic, so no update can be lost between the two threads.',
                  'It forces every access to reach memory, but the increment is still a data race.',
                  'It orders the increment before all other memory operations of the same thread.',
                  'It tells the compiler that the variable is thread-local, so each thread has a copy.'],
         ok=1,
         why='B: <code>volatile</code> only guarantees that each read and write really happens, in program order. It gives no atomicity and no ordering with respect to other variables, and the increment is still load, add, store. Use <code>&lt;stdatomic.h&gt;</code> or a mutex.'),
    dict(kind='mc', week=38, title='Plain inline in a Header',
         q='A header defines <code>inline int max_int(int a, int b) { return a &gt; b ? a : b; }</code> without <code>static</code>. Built at <code>-O0</code>, the program fails to link with <code>undefined reference to `max_int\'</code>. Why?',
         options=['An <code>inline</code> function may only be defined in a <code>.c</code> file, never in a header',
                  'Every file including the header defines <code>max_int</code>, so the linker drops all copies',
                  'Plain <code>inline</code> gives no external definition, and a call that is not inlined needs one',
                  'The <code>inline</code> keyword is a C++ feature that C compilers accept but ignore'],
         ok=2,
         why='C: in C a plain <code>inline</code> definition is an inline definition only, not an external one. At <code>-O0</code> the compiler does not inline the call, so it emits a call to an external <code>max_int</code>, and no translation unit provides it. <code>static inline</code> gives each file its own internal copy and avoids both the missing symbol and a multiple definition. Option B describes the opposite error, and <code>inline</code> has been standard C since C99.'),
    dict(kind='mc', week=38, title='An Array Sized by the Network',
         q='A server function begins with <code>int buffer[count];</code>, where <code>count</code> was read from a client. What is the main danger?',
         options=['The array is zeroed on every call, which wastes time when count is large',
                  'A variable-length array lives on the heap and leaks unless the caller frees it',
                  'The compiler rounds count up to a power of two, so writes go past the end',
                  'A large count overflows the stack, and the program cannot detect or handle it'],
         ok=3,
         why='D: a variable-length array is allocated on the stack, and there is no failure value to test. A count of ten million exceeds the stack and the process dies with a fatal signal, so any client can crash the server. <code>malloc</code> returns <code>NULL</code> on failure, which can be checked. VLAs are not initialized, are not on the heap, and are not rounded.'),
    dict(kind='mc', week=38, title='A Correct Use of volatile',
         q='Which of these is a correct use of <code>volatile</code>?',
         options=['A counter that two threads increment at the same time',
                  'A <code>sig_atomic_t</code> flag that a signal handler sets',
                  'A large array, so that the compiler keeps it in the cache',
                  'A loop index, so that the loop runs faster at <code>-O2</code>'],
         ok=1,
         why='B: a flag shared with a signal handler must be <code>volatile sig_atomic_t</code>, otherwise the main loop may keep the value in a register and never see the change. The other legitimate uses are memory-mapped hardware registers and locals modified between <code>setjmp</code> and <code>longjmp</code>. <code>volatile</code> does not make a shared counter atomic, says nothing about caches, and makes a loop slower, not faster.'),
    dict(kind='output', week=38, title='Macro or static inline',
         q='What does this program print?',
         code=r'''#include <stdio.h>

#define MAX_MACRO(a, b) ((a) > (b) ? (a) : (b))

static inline int max_int(int a, int b)
{
    return a > b ? a : b;
}

static int calls = 0;
static int f(int v) { calls++; return v; }

int main(void)
{
    int m = MAX_MACRO(f(3), f(5));
    printf("%d %d\n", m, calls);
    calls = 0;
    m = max_int(f(3), f(5));
    printf("%d %d\n", m, calls);
    return 0;
}
''',
         answer='<pre>5 3\n5 2</pre><p>The macro is pasted as text: <code>((f(3)) &gt; (f(5)) ? (f(3)) : (f(5)))</code>. Both arguments are evaluated for the comparison, and the larger one is evaluated again as the result, so <code>f</code> runs three times. The <code>static inline</code> function evaluates each argument exactly once, like any function call, and the compiler can still inline it. The order of the two calls is unspecified, but the count is not.</p>'),
    dict(kind='output', week=38, title='Jumping Out of a Recursion',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <setjmp.h>

static jmp_buf env;
static int code;

static void dive(int depth)
{
    printf("depth %d\n", depth);
    if (depth == 3) { code = depth * 10; longjmp(env, 1); }
    dive(depth + 1);
    printf("leaving %d\n", depth);
}

int main(void)
{
    volatile int passes = 0;
    if (setjmp(env) == 0) {
        passes++;
        dive(1);
    } else {
        printf("jumped back, code %d, passes %d\n", code, ++passes);
    }
    return 0;
}
''',
         answer='<pre>depth 1\ndepth 2\ndepth 3\njumped back, code 30, passes 2</pre><p><code>setjmp</code> returns 0 the first time, so <code>main</code> starts the recursion. At depth 3 <code>longjmp</code> returns control to the <code>setjmp</code> call a second time, now with the value 1, and the three <code>dive</code> frames are discarded: no "leaving" line is printed. <code>passes</code> is changed between <code>setjmp</code> and <code>longjmp</code>, so it must be <code>volatile</code>; then it reliably holds 2.</p>'),
    dict(kind='classic', week=38, title='Returning a Compound Literal',
         q='Find the bug in this function and give two correct alternatives.',
         code=r'''int *default_limits(void)
{
    return (int[]){ 10, 20, 30 };
}''',
         answer='<p>A compound literal inside a function has automatic storage: it lives until the end of the enclosing block, like a local array. The function returns its address, so the caller receives a dangling pointer, and reading through it is undefined behavior. It may even seem to work until the next call overwrites that part of the stack.</p><p>Alternatives: make the data static, <code>static const int limits[] = { 10, 20, 30 }; return limits;</code> (and return <code>const int *</code>); or let the caller supply the storage, <code>void default_limits(int out[3])</code>; or wrap the values in a structure and return it by value. Allocating with <code>malloc</code> also works, but then the caller must free the block.</p>'),
    dict(kind='classic', week=38, title='The Loop That Never Ends',
         q='A signal handler sets <code>ready = 1</code>, and <code>main</code> waits with the loop below. Built with <code>-O0</code> it works; with <code>-O2</code> it never ends. Explain, and fix it. Would the same fix be right if a second <em>thread</em> set <code>ready</code>?',
         code=r'''static int ready = 0;

/* in main */
while (ready == 0) {
}''',
         answer='<p>Nothing in the loop body changes <code>ready</code>, and the compiler cannot see the handler running in between. So at <code>-O2</code> it loads <code>ready</code> once, before the loop, and the loop becomes infinite. The fix for a signal handler is <code>static volatile sig_atomic_t ready = 0;</code>: <code>volatile</code> forces a real load on every iteration, and <code>sig_atomic_t</code> is the type that can be read and written safely across a signal.</p><p>For a second thread the fix is not <code>volatile</code>. Unsynchronized access from two threads is a data race even with <code>volatile</code>, and <code>volatile</code> gives no ordering with respect to the data that <code>ready</code> announces. Use <code>atomic_int</code> from <code>&lt;stdatomic.h&gt;</code>, or better a mutex with a condition variable, so the waiting thread sleeps instead of spinning.</p>'),
    dict(kind='classic', week=38, title='What longjmp Skips',
         q='In the code below, <code>parse_all</code> may call <code>longjmp(on_error, 1)</code> from deep inside the parser. What goes wrong when it does, and what would you use instead?',
         code=r'''if (setjmp(on_error) == 0) {
    FILE *f = fopen(path, "r");
    char *buf = malloc(4096);
    parse_all(f, buf);
    free(buf);
    fclose(f);
} else {
    fprintf(stderr, "parse error\n");
}''',
         answer='<p><code>longjmp</code> restores the state saved by <code>setjmp</code> and discards every frame in between without running any code there. C has no destructors, so the <code>free</code> and <code>fclose</code> after <code>parse_all</code> are skipped: the buffer leaks and the file stays open. Each parse error leaks again. Moreover, <code>f</code> and <code>buf</code> are local to the first branch and cannot be reached from the <code>else</code> branch to clean up; a local that must be read after the jump would have to be declared outside, before <code>setjmp</code>, and be <code>volatile</code> if it is modified in between.</p><p>The better tool is the error contract from week 27: every parse function returns a status, each caller checks it and passes it up, and the top level releases the resources on one <code>goto cleanup</code> path. <code>setjmp</code>/<code>longjmp</code> is worth considering only when no resources are held between the two points.</p>'),
]
