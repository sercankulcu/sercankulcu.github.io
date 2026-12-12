# Programming with C, week 19 study questions (English).
# The first 1 come unchanged from part2.py.

QUESTIONS = [
    dict(kind='classic', week=19, title='Growing A Block Safely',
         q='A growable array is extended with <code>values = realloc(values, new_count * sizeof *values);</code>. What can go wrong, how do you write it correctly, and what must you remember about other pointers into the old block?',
         answer='<p>If <code>realloc</code> fails it returns NULL but leaves the original block allocated. Assigning the result straight to <code>values</code> overwrites the only pointer to that block, so it can never be freed: a leak that happens exactly when memory is short, followed by a null dereference.</p><p>Write it with a temporary: <code>int *bigger = realloc(values, new_count * sizeof *values); if (bigger == NULL) { /* values is still valid: free it or report */ } else { values = bigger; }</code>.</p><p>Also, <code>realloc</code> may move the block. Any other pointer into the old block (for example a pointer to one element) is then dangling, so such pointers must be recomputed from the new base address.</p>'),

    dict(kind='mc', title='The Size That Follows The Type',
         q='<code>p</code> is declared <code>int *p;</code> today and may become <code>long *p;</code> later. Which allocation stays correct without being edited?',
         options=['<code>p = malloc(n * sizeof *p);</code>',
                  '<code>p = malloc(n * sizeof(int));</code>',
                  '<code>p = malloc(n * sizeof p);</code>',
                  '<code>p = (int *)malloc(n);</code>'],
         ok=0,
         why='A: <code>sizeof *p</code> is the size of whatever <code>p</code> points to, so it follows the declaration automatically, and no cast is needed because <code>void *</code> converts implicitly. B goes stale when the type changes. C is the size of the pointer, not of an element. D allocates <code>n</code> bytes rather than <code>n</code> elements, and its cast would also have to be changed.'),

    dict(kind='mc', title='Why calloc Has Two Parameters',
         q='Apart from zeroing the memory, what does <code>calloc(count, size)</code> do that <code>malloc(count * size)</code> cannot?',
         options=['It detects when count × size overflows and returns NULL instead',
                  'It rounds the block up to a whole page so that it is aligned',
                  'It frees the block automatically when the calling function returns',
                  'It allocates from the stack, which is faster than using the heap'],
         ok=0,
         why='A: in <code>malloc(count * size)</code> the product is computed in <code>size_t</code> before the call; if it wraps, a small block is allocated while the program believes it is large, a classic overflow vulnerability when <code>count</code> comes from input. <code>calloc</code> receives the factors separately and fails safely. It does not change alignment, lifetime or where the block comes from.'),

    dict(kind='mc', title='What free(NULL) Does',
         q='What does the C standard say about <code>free(NULL)</code>?',
         options=['It is defined to do nothing, so no NULL check is needed before free',
                  'It is undefined behavior, so every call must be guarded by a check',
                  'It returns an error code that the caller should check and report',
                  'It aborts the program at once, the same way that a double free does'],
         ok=0,
         why='A: passing a null pointer to <code>free</code> is explicitly allowed and has no effect. That is why cleanup code can free every pointer without guarding it, and why setting a pointer to NULL after freeing it turns a later accidental second <code>free</code> into a harmless call. <code>free</code> returns <code>void</code>, so there is no error code.'),

    dict(kind='mc', title='Freeing A Row-Pointer Matrix',
         q='A matrix is allocated as an array of <code>rows</code> row pointers, each row with its own <code>malloc</code>. How many calls to <code>free</code> release it completely?',
         options=['rows + 1: each row first, then the array of row pointers',
                  'Exactly 1: freeing the array of pointers releases the rows',
                  'rows: one per row, since the pointer array is freed with them',
                  'cols + 1: one per column, then the array of row pointers'],
         ok=0,
         why='A: there were rows + 1 allocations, so there must be rows + 1 frees, and the rows must be freed before the array that holds their addresses. Freeing only the pointer array (B) leaks every row. This bookkeeping is one reason to prefer a single flat block indexed as <code>m[r * cols + c]</code>: one allocation, one free.'),

    dict(kind='output', title='Doubling The Capacity',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    size_t cap = 1, count = 0, grows = 0;
    int *data = malloc(cap * sizeof *data);
    if (data == NULL) return 1;
    for (int v = 1; v <= 10; v++) {
        if (count == cap) {
            int *bigger = realloc(data, 2 * cap * sizeof *data);
            if (bigger == NULL) { free(data); return 1; }
            data = bigger;
            cap *= 2;
            grows++;
            printf("grow to %zu\n", cap);
        }
        data[count++] = v * v;
    }
    printf("%zu %zu %zu %d\n", count, cap, grows, data[9]);
    free(data);
    return 0;
}
''',
         answer='<pre>grow to 2\ngrow to 4\ngrow to 8\ngrow to 16\n10 16 4 100\n</pre><p>The array grows only when it is full: before the 2nd, 3rd, 5th and 9th append. Ten appends cost four reallocations, and the copying adds up to 1 + 2 + 4 + 8 = 15 elements, less than twice the final count: that is amortized constant-time append. The result goes into a temporary first, so a failed <code>realloc</code> would still leave <code>data</code> valid and freeable.</p>'),

    dict(kind='output', title='calloc And The Extra Byte',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *duplicate(const char *s)    /* caller frees */
{
    char *copy = malloc(strlen(s) + 1);
    if (copy != NULL)
        memcpy(copy, s, strlen(s) + 1);
    return copy;
}

int main(void)
{
    int *z = calloc(4, sizeof *z);
    char *d = duplicate("heap");
    if (z == NULL || d == NULL) { free(z); free(d); return 1; }
    z[1] = 5;
    d[0] = 'H';
    printf("%d %d %d %d\n", z[0], z[1], z[2], z[3]);
    printf("%s %zu\n", d, strlen(d));
    free(z);
    free(d);
    return 0;
}
''',
         answer='<pre>0 5 0 0\nHeap 4\n</pre><p><code>calloc</code> returns zero-filled memory, so the untouched elements are 0; with <code>malloc</code> reading them would be undefined. <code>duplicate</code> allocates <code>strlen(s) + 1</code> bytes so the terminator fits, and its comment states the ownership rule: the caller frees. The copy is independent of the literal, so it may be modified. The error path frees both pointers safely because <code>free(NULL)</code> does nothing.</p>'),

    dict(kind='output', title='A Flat Matrix',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    size_t rows = 3, cols = 4;
    int *m = malloc(rows * cols * sizeof *m);
    if (m == NULL) return 1;
    for (size_t r = 0; r < rows; r++)
        for (size_t c = 0; c < cols; c++)
            m[r * cols + c] = (int)(10 * r + c);
    printf("%d %d\n", m[1 * cols + 2], m[2 * cols + 3]);
    printf("%d\n", m[5]);
    int sum = 0;
    for (size_t i = 0; i < rows * cols; i++)
        sum += m[i];
    printf("%d\n", sum);
    free(m);
    return 0;
}
''',
         answer='<pre>12 23\n11\n138\n</pre><p>Element (r, c) is stored at index <code>r * cols + c</code> and holds 10r + c, so (1, 2) is 12 and (2, 3) is 23. Index 5 is 1 * 4 + 1, row 1, column 1, which holds 11. Because the block is contiguous it can also be walked as one array: the rows sum to 6, 46 and 86, total 138. One <code>malloc</code>, one <code>free</code>.</p>'),

    dict(kind='classic', title='Ownership In The Interface',
         q='Describe the three workable conventions for who frees memory that crosses a function boundary, with a prototype for each. Which would you choose for a type that owns several allocations internally?',
         answer='<p>1. The caller owns a returned allocation: <code>char *duplicate_string(const char *s); /* caller frees */</code>. Simple, but the obligation lives only in the comment.</p><p>2. The caller supplies the storage, so nothing is allocated: <code>bool copy_into(char *dst, size_t dst_size, const char *src);</code>. It cannot leak and works with stack, static or heap buffers.</p><p>3. Paired create and destroy: <code>Buffer *buffer_create(size_t capacity);</code> and <code>void buffer_destroy(Buffer *b);</code>. Naming them as a pair makes the obligation visible at every call site.</p><p>For a type that owns several allocations, the third: <code>buffer_destroy</code> frees everything inside in the right order, and the caller makes exactly one call. In every case the rule must be written down, because an unstated rule produces either a leak or a double free.</p>'),

    dict(kind='classic', title='Why Grow By Doubling',
         q='A growable array can grow by a fixed amount (say 10 elements) or by doubling its capacity. Compare the total copying cost of n appends in both cases.',
         answer='<p>With doubling, a copy happens only when the array is full, and each copy is twice as large as the previous one. The total copied over n appends is at most n + n/2 + n/4 + ..., which is less than 2n, so the average cost per append is constant: amortized O(1).</p><p>With a fixed increment of 10, a copy happens every 10 appends and copies everything so far: 10 + 20 + 30 + ... + n, which is about n²/20. That is O(n) per append on average and O(n²) in total; for a million elements it is roughly fifty billion element copies instead of two million.</p><p>The price of doubling is unused capacity, at most about half of the block, which is almost always a good trade.</p>'),
]
