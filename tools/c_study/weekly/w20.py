# Programming with C, week 20 study questions (English).
# The first 1 come unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=20, title='Reading A Sanitizer Report',
         q='AddressSanitizer reports <em>heap-buffer-overflow</em>, <em>WRITE of size 4</em>, "0 bytes to the right of 40-byte region", and the block was created by <code>malloc(10 * sizeof(int))</code>. What is the most likely defect?',
         options=['An off-by-one write such as <code>a[10] = 0</code> just past the last of ten ints',
                  'A leak, because the block was allocated but never released before exit',
                  'A double free, because the same pointer was passed to free twice',
                  'A use after free, because the block was written after it was released'],
         ok=0,
         why='A: the access is a write that begins exactly at the end of the 40-byte block, which is element 10 of a 10-element array. A leak is reported at exit as a leak, a double free is reported as double-free, and a use after free as heap-use-after-free; the error type names the class.'),

    dict(kind='mc', title='Name The Error Class',
         q='Which class of memory error does this fragment contain?',
         code=r'''char *p = malloc(100);
if (p == NULL) return;
strcpy(p, "header:body");
free(p + 7);''',
         options=['Invalid free: the pointer is not the start of a block',
                  'Overrun: the copy writes past the end of the block',
                  'Double free: the same block is released two times',
                  'Leak: the block is allocated but never released'],
         ok=0,
         why='A: only the exact pointer returned by <code>malloc</code>, <code>calloc</code> or <code>realloc</code> may be freed; <code>p + 7</code> points inside the block, and the allocator typically aborts at once. The 12-byte string fits easily in 100 bytes (not B), there is only one <code>free</code> (not C), and while the block is in fact never released correctly, the defect on this line is the invalid free. Keep the original pointer and walk a copy.'),

    dict(kind='mc', title='What Valgrind Adds',
         q='Which kind of defect does Valgrind detect that AddressSanitizer does not?',
         options=['Reads of uninitialized memory inside a block that is owned',
                  'Writes one element past the end of a block from malloc',
                  'Reads through a pointer after its block has been freed',
                  'Calling free a second time on a block already released'],
         ok=0,
         why='A: reading <code>malloc</code>\'d memory before writing it is undefined, but the memory is legitimately owned, so AddressSanitizer has nothing to flag (MemorySanitizer is the compiler tool for that). Valgrind tracks definedness and, with <code>--track-origins=yes</code>, reports where the uninitialized value came from. Both tools catch overruns, use after free and double free.'),

    dict(kind='mc', title='NULL After free',
         q='What does the habit <code>free(p); p = NULL;</code> buy you?',
         options=['A later use crashes at once, and a later free(p) is harmless',
                  'The block is returned to the operating system immediately',
                  'Every other pointer to the same block becomes NULL as well',
                  'The allocator can reuse the block sooner than it could before'],
         ok=0,
         why='A: a later dereference through <code>p</code> now fails at the guilty line instead of silently reading a reused block, and a second <code>free(p)</code> becomes <code>free(NULL)</code>, which does nothing. It does not reach other copies of the pointer (C): those are still dangling, which is why ownership must be clear. It has no effect on the allocator.'),

    dict(kind='output', title='Release Through A Double Pointer',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static void release(int **pp)
{
    free(*pp);
    *pp = NULL;
}

int main(void)
{
    int *a = malloc(3 * sizeof *a);
    if (a == NULL) return 1;
    a[0] = 1;
    release(&a);
    printf("%s\n", a == NULL ? "null" : "dangling");
    release(&a);
    free(NULL);
    puts("second release is harmless");
    return 0;
}
''',
         answer='<pre>null\nsecond release is harmless\n</pre><p><code>release</code> receives the address of the caller\'s pointer, so it can both free the block and set the caller\'s variable to NULL. The second call frees a null pointer, which the standard defines to do nothing, so what would have been a double free is harmless. A plain <code>free(a)</code> could not have changed <code>a</code>, because arguments are passed by value.</p>'),

    dict(kind='output', title='Keep An Index, Not A Pointer',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int *v = malloc(2 * sizeof *v);
    if (v == NULL) return 1;
    v[0] = 10;
    v[1] = 20;
    size_t keep = 1;              /* an index, not a pointer */
    int *bigger = realloc(v, 1000 * sizeof *v);
    if (bigger == NULL) { free(v); return 1; }
    v = bigger;
    for (size_t i = 2; i < 1000; i++)
        v[i] = (int)i;
    printf("%d %d %d\n", v[keep], v[999], v[0] + v[2]);
    free(v);
    return 0;
}
''',
         answer='<pre>20 999 12\n</pre><p><code>realloc</code> preserves the old contents but may move the block, so a saved <code>int *</code> to <code>v[1]</code> could dangle after the call. An index stays valid because it is applied to the new base address. The two old values survive the move, and the new elements are filled in by the loop: 10 + 2 is 12.</p>'),

    dict(kind='classic', title='The Leak On The Error Path',
         q='Find the leak in this function and rewrite it with a single cleanup path.',
         code=r'''bool load(const char *path)
{
    char *buffer = malloc(4096);
    if (buffer == NULL) return false;
    FILE *f = fopen(path, "r");
    if (f == NULL) return false;
    size_t n = fread(buffer, 1, 4096, f);
    if (n == 0) return false;
    process(buffer, n);
    fclose(f);
    free(buffer);
    return true;
}''',
         answer='<p>Both early returns after the allocation skip the <code>free</code>, and the <code>n == 0</code> return also leaves the file open. Leaks on error paths are the most common kind, because the happy path is the one that gets tested.</p><pre>bool load(const char *path)\n{\n    bool ok = false;\n    FILE *f = NULL;\n    char *buffer = malloc(4096);\n    if (buffer == NULL) goto done;\n    f = fopen(path, "r");\n    if (f == NULL) goto done;\n    size_t n = fread(buffer, 1, 4096, f);\n    if (n == 0) goto done;\n    process(buffer, n);\n    ok = true;\ndone:\n    if (f != NULL) fclose(f);\n    free(buffer);              /* free(NULL) is fine */\n    return ok;\n}</pre><p>Every exit now passes through one place that releases everything acquired so far. Week 27 names this the goto cleanup idiom; nested <code>if</code> blocks achieve the same with more indentation.</p>'),

    dict(kind='classic', title='Two Owners, One Block',
         q='The program below aborts with a double-free report. Explain the cause in terms of ownership and give two ways to fix it.',
         code=r'''typedef struct { char *name; } Logger;

void logger_destroy(Logger *lg) { free(lg->name); }

char *name = malloc(16);
strcpy(name, "audit");
Logger lg = { .name = name };
/* ... */
logger_destroy(&lg);
free(name);''',
         answer='<p>Two pieces of code both believe they own the block: <code>logger_destroy</code> frees <code>lg.name</code>, and the caller frees <code>name</code>, which holds the same address. The second <code>free</code> corrupts the allocator\'s bookkeeping; modern allocators detect this simple case and abort, subtler cases silently corrupt the heap.</p><p>Fix 1: decide that the logger takes ownership. Document it ("the logger frees name"), and after handing the pointer over the caller sets <code>name = NULL</code> and never frees it.</p><p>Fix 2: the logger makes its own copy (<code>lg.name = malloc(strlen(name) + 1)</code> plus a copy), so each side owns and frees its own block.</p><p>Either way, the rule must be decided once and written in the interface. That is the week 19 ownership question, which a double free reveals when it was left unanswered.</p>'),

    dict(kind='classic', title='Why The Crash Happens Elsewhere',
         q='A program writes one <code>int</code> past the end of a heap block in <code>parse_header</code>, but it crashes several seconds later inside an unrelated <code>malloc</code> call. Explain why, and what you would do to find the real defect.',
         answer='<p>The overrun is legal at the machine level, so nothing fails when it happens. On the heap the bytes just past a block are usually the allocator\'s metadata for the next block (its size and links). The write corrupts that metadata silently, and the damage only shows when a later <code>malloc</code> or <code>free</code> walks those links. The backtrace then points at innocent code.</p><p>Reading the code and adding <code>printf</code> calls rarely finds this. Rebuild with <code>-fsanitize=address -g</code> and run the same input: AddressSanitizer checks every access and stops at the faulty write itself, reporting heap-buffer-overflow, "0 bytes to the right of" the block, the line of the write and the line where the block was allocated. If rebuilding is not possible, run the binary under Valgrind.</p>'),

    dict(kind='classic', title='Reading A Use-After-Free Report',
         q='AddressSanitizer prints the report below. What happened, and which lines of <code>list.c</code> do you look at first?',
         code=r'''ERROR: AddressSanitizer: heap-use-after-free
READ of size 4 at 0x602000000010 thread T0
    #0 in print_all list.c:58
0x602000000010 is located 0 bytes inside of 16-byte region
freed by thread T0 here:
    #0 in free
    #1 in remove_node list.c:41
previously allocated by thread T0 here:
    #0 in malloc
    #1 in add_node list.c:22''',
         answer='<p>Read it in four parts. The error type, heap-use-after-free, names the class. The access, READ of size 4, says an <code>int</code> was read. The offset, 0 bytes inside a 16-byte region, says it was the first member of a small block, such as a list node\'s value. And there are three stack traces: used at line 58, freed at line 41, allocated at line 22.</p><p>So <code>remove_node</code> freed a node at line 41 while a pointer to it remained reachable (probably the previous node\'s <code>next</code> was not updated, or <code>print_all</code> kept a stale pointer), and <code>print_all</code> read through that pointer at line 58. Look at line 41 first and check that every link to the node is removed before it is freed; setting the freed pointer to NULL turns such a bug into an immediate crash at the guilty line.</p>'),
]
