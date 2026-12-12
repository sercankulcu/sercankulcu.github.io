QUESTIONS = [
    dict(kind='classic', week=12, title='Out Of Range Array Access',
         q='What does C do when a program writes to <code>values[10]</code> on an array of five elements? Why is it worse when the program does not crash, and how can you find such a bug?',
         answer='<p>Nothing checks the index. <code>values[i]</code> is defined as the object at address <code>values + i * sizeof(element)</code>, so the program simply reads or writes whatever lives at that address, and the behavior is undefined. Depending on layout it may hit padding (no visible effect), another local variable (that variable changes for no apparent reason), the saved return address (a crash far from the bug), or an unmapped page (an immediate segmentation fault).</p><p>The silent cases are the dangerous ones. A bug that always crashes gets fixed the same day; one that quietly corrupts a neighboring variable may hide for years and then surface somewhere innocent. It is also the defect class behind many security vulnerabilities.</p><p>Use tools: compile with <code>-Wall -Wextra -g -fsanitize=address</code>, and AddressSanitizer reports the exact line, the array and the offset of the access. In the code itself, keep the length next to the array, use <code>size_t</code> indices in the half-open range <code>[0, n)</code>, and check an index before using it when it comes from outside.</p>'),

    dict(kind='mc', title='A Partial Initializer',
         q='What does <code>int partial[5] = { 1, 2 };</code> contain, when declared inside a function?',
         options=['1, 2, 0, 0, 0: unmentioned elements are set to zero',
                  '1, 2 and then three garbage values, as for any local',
                  '1, 2, 1, 2, 1: the list repeats to fill the array',
                  'Nothing; the code is rejected for too few initializers'],
         ok=0,
         why='A: once an initializer is given, every element it does not mention is set to zero, which is why <code>= { 0 }</code> is the idiom for zeroing a whole array. Only an array declared with no initializer at all holds garbage. Fewer initializers than elements is legal; more is an error.'),

    dict(kind='mc', title='Counting Down With size_t',
         q='<code>n</code> is a <code>size_t</code> that may be 0. Which loop visits indices n-1 down to 0 and terminates for every <code>n</code>?',
         options=['<code>for (size_t i = n - 1; i &gt;= 0; i--)</code>',
                  '<code>for (size_t i = n; i-- &gt; 0; )</code>',
                  '<code>for (size_t i = n; i &gt;= 0; i--)</code>',
                  '<code>for (size_t i = n - 1; i &gt; 0; i--)</code>'],
         ok=1,
         why='B: the condition compares the current value with 0 and then decrements, so the body sees n-1 down to 0, and when the test sees 0 the loop exits; the final decrement wraps <code>i</code>, but that value is never used. For <code>n == 0</code> the body never runs. An unsigned value is always <code>&gt;= 0</code>, so A and C never end, and D skips index 0 and, for <code>n == 0</code>, starts from a huge wrapped value.'),

    dict(kind='mc', title='Passing A Two-Dimensional Array',
         q='A program has <code>int grid[3][4];</code>. Which function declaration can receive <code>grid</code>?',
         options=['<code>void show(int g[][], size_t rows);</code>',
                  '<code>void show(int g[][4], size_t rows);</code>',
                  '<code>void show(int **g, size_t rows);</code>',
                  '<code>void show(int g[3][], size_t rows);</code>'],
         ok=1,
         why='B: every dimension except the first must be given, because the compiler needs the row width to compute where <code>g[r][c]</code> is (offset <code>r * 4 + c</code>). <code>int g[][4]</code> means the same as <code>int (*g)[4]</code>, a pointer to rows of four ints. A and D leave out the column count and do not compile. <code>int **</code> is a pointer to a pointer: a 2D array contains no pointers, so passing <code>grid</code> to it is a type error.'),

    dict(kind='mc', title='Comparing Two Arrays',
         q='With <code>int a[3] = { 1, 2, 3 }, b[3] = { 1, 2, 3 };</code>, what does <code>a == b</code> do?',
         options=['It compares the two arrays\' addresses, so it is false',
                  'It compares the elements one by one, so it is true',
                  'It is rejected, because arrays cannot appear in ==',
                  'It is true only if both arrays are declared const'],
         ok=0,
         why='A: in an expression each array name decays to a pointer to its first element, so <code>==</code> compares two addresses. Two distinct arrays never share an address, so the result is false whatever they contain (compilers often warn that it is always false). Compare contents with an element-by-element loop or with <code>memcmp</code>. Arrays also cannot be assigned with <code>=</code>; copy them element by element or with <code>memcpy</code>.'),

    dict(kind='output', title='Initializers And Length',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int partial[5] = { 1, 2 };
    int sparse[8] = { [2] = 5, [6] = 9 };
    int sized[] = { 4, 8, 15, 16 };
    size_t n = sizeof sized / sizeof sized[0];
    for (size_t i = 0; i < 5; i++) {
        printf("%d ", partial[i]);
    }
    putchar('\n');
    for (size_t i = 0; i < 8; i++) {
        printf("%d", sparse[i]);
    }
    printf("\n%zu\n", n);
    return 0;
}''',
         answer='<pre>1 2 0 0 0 \n00500090\n4</pre><p>Elements an initializer does not mention become zero, both in the partial list and with designated initializers, where <code>[2] = 5</code> names the element directly. For <code>sized</code> the compiler counts the initializers to get a length of 4, and <code>sizeof sized / sizeof sized[0]</code> recovers it: total bytes divided by the size of one element. Writing <code>sized[0]</code> rather than <code>int</code> keeps the expression right if the element type changes.</p>'),

    dict(kind='output', title='Row-Major Layout',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int m[3][4] = {
        { 1, 2, 3, 4 },
        { 5, 6, 7, 8 },
        { 9, 10, 11, 12 }
    };
    const int *flat = &m[0][0];
    printf("%d %d %d\n", flat[5], flat[2 * 4 + 3], m[1][3]);
    for (size_t c = 0; c < 4; c++) {
        int col = 0;
        for (size_t r = 0; r < 3; r++) {
            col += m[r][c];
        }
        printf("%d ", col);
    }
    printf("\n%zu %zu\n", sizeof m / sizeof m[0],
           sizeof m[0] / sizeof m[0][0]);
    return 0;
}''',
         answer='<pre>6 12 8\n15 18 21 24 \n3 4</pre><p>A 2D array is stored one complete row after another, so <code>m[r][c]</code> is at offset <code>r * 4 + c</code> from the start: offset 5 is row 1, column 1 (6), and offset 11 is row 2, column 3 (12). The column sums walk down each column, which is correct but strides across memory; for a large matrix, rows outermost is faster. <code>m</code> is an array of 3 rows and each row <code>m[0]</code> is an array of 4 ints, which the two <code>sizeof</code> divisions show.</p>'),

    dict(kind='output', title='Reverse, Then Walk Backwards',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static void reverse(int v[], size_t n)
{
    for (size_t i = 0; i < n / 2; i++) {
        int temp = v[i];
        v[i] = v[n - 1 - i];
        v[n - 1 - i] = temp;
    }
}

int main(void)
{
    int a[] = { 4, 8, 15, 16, 23 };
    size_t n = sizeof a / sizeof a[0];
    reverse(a, n);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", a[i]);
    }
    putchar('\n');
    for (size_t i = n; i-- > 0; ) {
        printf("%d ", a[i]);
    }
    reverse(a, 2);
    printf("\n%d %d\n", a[0], a[1]);
    return 0;
}''',
         answer='<pre>23 16 15 8 4 \n4 8 15 16 23 \n16 23</pre><p><code>reverse</code> swaps pairs from the two ends and stops at <code>n / 2</code>: for 5 elements it swaps 2 pairs and the middle stays put. The function changes the caller\'s array because what it received is the address of the first element (week 13 explains this). The backward loop <code>i-- &gt; 0</code> prints indices 4 down to 0, undoing the reversal on screen. <code>reverse(a, 2)</code> works on the first two elements only, swapping 23 and 16.</p>'),

    dict(kind='classic', title='Why size_t For Indices',
         q='Give three reasons why <code>size_t</code> is preferred over <code>int</code> for array indices and lengths, and the one hazard it brings with it.',
         answer='<p><strong>It cannot be negative.</strong> <code>size_t</code> is unsigned, so a meaningless negative index cannot even be represented.</p><p><strong>It is wide enough.</strong> It is guaranteed to hold the size of any object the platform supports, while an <code>int</code> may be too small for a very large array.</p><p><strong>It matches the library.</strong> <code>sizeof</code> and <code>strlen</code> yield <code>size_t</code>, so comparing an index with a computed length does not mix signed and unsigned values, which would convert a negative <code>int</code> into a huge unsigned number (week 7) and trigger <code>-Wsign-compare</code>.</p><p>The hazard is counting down and subtracting. <code>i &gt;= 0</code> is always true, so <code>for (size_t i = n - 1; i &gt;= 0; i--)</code> never ends, and <code>n - 1</code> wraps when <code>n</code> is 0. Write backward loops as <code>for (size_t i = n; i-- &gt; 0; )</code> and move subtractions to the other side, as in <code>i + 1 &lt; n</code>.</p>'),

    dict(kind='classic', title='Row-Major Order In Practice',
         q='Explain row-major order. Why should a loop over a large matrix keep rows outermost, why must a function parameter for a 2D array give the column count, and what do many programs use instead of a 2D array parameter?',
         answer='<p>C stores a 2D array as one contiguous block, one complete row after another. For <code>int m[ROWS][COLS]</code>, <code>m[r][c]</code> is at offset <code>r * COLS + c</code> from the start.</p><p>With rows outermost and columns innermost, each step moves to the next address, so the loop walks memory in order and the cache delivers the following elements for free. With columns outermost each step jumps a whole row ahead, and on a large matrix the same work with the same result can take several times longer (week 34 measures it).</p><p>The offset formula needs <code>COLS</code>, so a parameter must say it: <code>void f(int m[][COLS], size_t rows)</code>. Only the first dimension may be left out. That fixes the column count at compile time, so a lot of real code uses a one-dimensional array with manual indexing instead, <code>m[r * cols + c]</code>, passing <code>rows</code> and <code>cols</code> as ordinary parameters. Any shape then works at run time, and week 19 allocates such matrices dynamically.</p>'),
]
