# Study questions for "Programming with C", Intermediate level (weeks 15-28).

QUESTIONS = [
    # ---- Week 15 ----
    dict(kind='mc', week=15, title='Reverse Loop With Pointers',
         q='A programmer walks an array backwards with the loop below. What is wrong with it?',
         code='for (const int *q = values + n - 1; q >= values; q--) {\n    printf("%d ", *q);\n}',
         options=['The last decrement forms values - 1, a pointer before the array: undefined behavior',
                  'It reads one element past the end of the array on the very first iteration of the loop',
                  'Pointers into the same array may not be compared with the &gt;= operator, only with ==',
                  'It never visits values[0], because the condition stops as soon as q equals values'],
         ok=0,
         why='A: forming a pointer before the first element is undefined behavior even if it is never dereferenced. The safe shape is <code>q = values + n; while (q &gt; values) { q--; ... }</code>. Option B is false (the first element read is values[n-1]), C is false (&lt; and &gt;= are allowed within one array), and D is false (values[0] is visited).'),
    dict(kind='output', week=15, title='Pointer Subtraction And Steps',
         q='What does this program print?',
         code='''#include <stdio.h>
#include <stddef.h>

int main(void)
{
    int v[6] = { 5, 10, 15, 20, 25, 30 };
    int *p = v + 1;
    int *q = v + 5;
    ptrdiff_t d = q - p;

    printf("%td\\n", d);
    printf("%d %d\\n", *(p + 2), p[3]);
    p += 2;
    printf("%d %td\\n", *p, p - v);
    const int *r = v + 6;
    while (r > v) {
        r--;
        printf("%d ", *r);
    }
    putchar('\\n');
    return 0;
}
''',
         answer='<pre>4\n20 25\n20 3\n30 25 20 15 10 5 \n</pre><p>Pointer subtraction counts elements, not bytes, so q - p is 4. <code>p[3]</code> is <code>*(p + 3)</code>, which is v[4]. After <code>p += 2</code> the pointer is at v[3], so the value is 20 and the distance from v is 3. The countdown loop never forms an address before the array.</p>'),

    # ---- Week 16 ----
    dict(kind='mc', week=16, title='Which Statement Compiles',
         q='Given the declarations below, exactly one of the statements compiles without an error. Which one?',
         code='char buf[8] = "abc";\nconst char *p = buf;\nchar * const q = buf;',
         options=["p[0] = 'X';",
                  "q[0] = 'X';",
                  'q = buf + 1;',
                  'p = q; q = p;'],
         ok=1,
         why='B: <code>q</code> is a constant pointer to writable characters, so writing through it is fine. A fails because <code>p</code> points to const characters. C fails because the pointer <code>q</code> itself is const. D fails on its second half: <code>q = p</code> assigns to a const pointer (and would also drop the const from the target).'),

    # ---- Week 17 ----
    dict(kind='mc', week=17, title='Zeroed Global Array Size',
         q='A program declares <code>int table[2500000];</code> at file scope with no initializer, yet its executable file is only a few kilobytes. Why?',
         options=['The array is placed in .data and the linker compresses the long run of zero bytes',
                  'The array is placed in .rodata, because every byte is constant and can be shared',
                  'It goes in .bss: only its size is recorded, and the loader zeroes it at startup',
                  'The array is allocated on the heap at startup, so nothing of it is stored in the file'],
         ok=2,
         why='C: zero-initialized statics live in .bss. Only the total size is recorded in the executable; the loader reserves and clears that much memory before <code>main</code> runs. .data would have to store the contents, .rodata is for read-only data, and static objects are not taken from the heap.'),

    # ---- Week 18 ----
    dict(kind='output', week=18, title='Frames Down And Back Up',
         q='What does this program print?',
         code='''#include <stdio.h>

static void f(int n)
{
    if (n == 0) {
        printf("base ");
        return;
    }
    printf("%d ", n);
    f(n - 1);
    printf("%d ", n);
}

int main(void)
{
    f(3);
    putchar('\\n');
    return 0;
}
''',
         answer='<pre>3 2 1 base 1 2 3 \n</pre><p>The first <code>printf</code> runs on the way down, so it prints 3, 2, 1 before the base case. Each suspended frame still holds its own <code>n</code>; as the stack unwinds the second <code>printf</code> runs in the reverse order, giving 1, 2, 3.</p>'),

    # ---- Week 19 ----
    dict(kind='classic', week=19, title='Growing A Block Safely',
         q='A growable array is extended with <code>values = realloc(values, new_count * sizeof *values);</code>. What can go wrong, how do you write it correctly, and what must you remember about other pointers into the old block?',
         answer='<p>If <code>realloc</code> fails it returns NULL but leaves the original block allocated. Assigning the result straight to <code>values</code> overwrites the only pointer to that block, so it can never be freed: a leak that happens exactly when memory is short, followed by a null dereference.</p><p>Write it with a temporary: <code>int *bigger = realloc(values, new_count * sizeof *values); if (bigger == NULL) { /* values is still valid: free it or report */ } else { values = bigger; }</code>.</p><p>Also, <code>realloc</code> may move the block. Any other pointer into the old block (for example a pointer to one element) is then dangling, so such pointers must be recomputed from the new base address.</p>'),

    # ---- Week 20 ----
    dict(kind='mc', week=20, title='Reading A Sanitizer Report',
         q='AddressSanitizer reports <em>heap-buffer-overflow</em>, <em>WRITE of size 4</em>, "0 bytes to the right of 40-byte region", and the block was created by <code>malloc(10 * sizeof(int))</code>. What is the most likely defect?',
         options=['An off-by-one write such as <code>a[10] = 0</code> just past the last of ten ints',
                  'A leak, because the block was allocated but never released before exit',
                  'A double free, because the same pointer was passed to free twice',
                  'A use after free, because the block was written after it was released'],
         ok=0,
         why='A: the access is a write that begins exactly at the end of the 40-byte block, which is element 10 of a 10-element array. A leak is reported at exit as a leak, a double free is reported as double-free, and a use after free as heap-use-after-free; the error type names the class.'),

    # ---- Week 21 ----
    dict(kind='output', week=21, title='Structure Copy Versus Pointer',
         q='What does this program print?',
         code='''#include <stdio.h>

typedef struct {
    int x;
    int y;
} Point;

static void move_by_value(Point p)
{
    p.x += 10;
}

static void move_by_pointer(Point *p)
{
    p->x += 10;
}

int main(void)
{
    Point a = { .x = 1, .y = 2 };
    Point b = a;

    move_by_value(a);
    printf("%d %d\\n", a.x, a.y);
    move_by_pointer(&a);
    b.y = 9;
    printf("%d %d %d %d\\n", a.x, a.y, b.x, b.y);
    return 0;
}
''',
         answer='<pre>1 2\n11 2 1 9\n</pre><p>Passing a structure by value copies every member, so <code>move_by_value</code> changes only its own copy. <code>move_by_pointer</code> modifies the caller\'s structure. The assignment <code>Point b = a;</code> makes an independent copy, so changing <code>b.y</code> leaves <code>a</code> alone.</p>'),

    # ---- Week 22 ----
    dict(kind='mc', week=22, title='Default In Enum Switch',
         q='Why is it usually a mistake to add a <code>default</code> label to a <code>switch</code> over an enumeration type?',
         options=['The compiler no longer warns when a newly added enumerator has no case',
                  'A default label makes every switch slower because it adds a runtime check',
                  'The standard forbids a default label in a switch over an enumeration type',
                  'A default label would be taken even when a matching case label exists'],
         ok=0,
         why='A: with no <code>default</code>, <code>-Wswitch</code> lists every enumerator that has no case, so adding a value later points at every site to update. A default label silences that check. It is legal, it has no runtime cost worth mentioning, and it is only chosen when no case matches. Handle the out-of-range value after the switch instead.'),
    dict(kind='classic', week=22, title='Tagged Union Design',
         q='Why is a bare <code>union</code> almost always wrong in an interface, and how does a tagged union fix it? Sketch the declaration and say how a value is read safely.',
         answer='<p>A union stores its members in the same space, and nothing in it records which member was written last. Reading a different member gives an unspecified value, and every caller would have to track the live member by hand.</p><p>A tagged union pairs it with an enumeration inside a structure: <code>typedef struct { ValueKind kind; union { int as_int; double as_double; char as_text[24]; } data; } Value;</code>, where <code>ValueKind</code> is <code>VAL_INT</code>, <code>VAL_DOUBLE</code>, <code>VAL_TEXT</code>.</p><p>Every access goes through a <code>switch (v-&gt;kind)</code> that reads only the member named by the tag. Because the switch is over an enumeration without <code>default</code>, the compiler warns at each site when a new kind is added.</p>'),

    # ---- Week 23 ----
    dict(kind='mc', week=23, title='The End Of argv',
         q='A program <code>main(int argc, char *argv[])</code> is started as <code>./prog 7</code>. Which statement is guaranteed by the C standard?',
         options=['<code>argv[1]</code> points to the text "7" and <code>argv[2]</code> is an undefined pointer',
                  '<code>argv[argc]</code> is a null pointer, so a loop may stop at the first null entry',
                  '<code>argv[0]</code> is always the first argument the user typed after the program name',
                  '<code>argv[1]</code> holds the integer 7 once the shell has finished converting it'],
         ok=1,
         why='B: <code>argv[argc]</code> is a null pointer, which allows <code>for (char **p = argv + 1; *p; p++)</code>. In A the pointer after the last argument is that null pointer, not undefined. C is wrong because argv[0] is the program name as invoked, and D is wrong because every argument arrives as a string.'),
    dict(kind='output', week=23, title='strtol And The End Pointer',
         q='What does this program print?',
         code='''#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>

int main(void)
{
    const char *s;
    char *end;
    long v;

    s = "12abc";
    v = strtol(s, &end, 10);
    printf("%ld [%s] %td\\n", v, end, end - s);

    s = "abc";
    v = strtol(s, &end, 10);
    printf("%ld %d\\n", v, end == s);

    s = "  -7";
    v = strtol(s, &end, 10);
    printf("%ld %d\\n", v, *end == '\\0');
    return 0;
}
''',
         answer='<pre>12 [abc] 2\n0 1\n-7 1\n</pre><p>For "12abc" the conversion stops at the first non-digit, so <code>end</code> points at "abc", two characters in. For "abc" nothing is converted: the result is 0 but <code>end == s</code> reveals that it was not a number. In "  -7" leading white space and the sign are accepted and <code>end</code> reaches the terminator. This is exactly the information <code>atoi</code> throws away.</p>'),

    # ---- Week 24 ----
    dict(kind='mc', week=24, title='Reseeding Inside A Loop',
         q='What is the typical symptom of this code?',
         code='for (int i = 0; i < 5; i++) {\n    srand((unsigned)time(NULL));\n    printf("%d ", rand() % 6 + 1);\n}',
         options=['The same number is printed five times: each call restarts the same sequence',
                  'The numbers rise steadily, because time(NULL) grows by one every second',
                  'Five different numbers are printed, because every seed gives a fresh sequence',
                  'The program crashes, because srand may be called only once for each process'],
         ok=0,
         why='A: <code>srand</code> resets the generator to a state fixed by the seed, and <code>time(NULL)</code> changes only once per second, so within one second every iteration starts the same sequence and takes its first value. Seed once, at program start.'),

    # ---- Week 25 ----
    dict(kind='output', week=25, title='Flags And Precedence',
         q='What does this program print?',
         code='''#include <stdio.h>

#define FLAG_READ  (1u << 0)
#define FLAG_WRITE (1u << 1)
#define FLAG_EXEC  (1u << 2)

int main(void)
{
    unsigned flags = 0;

    flags |= FLAG_READ | FLAG_EXEC;
    printf("%u\\n", flags);
    flags ^= FLAG_READ;
    flags &= ~FLAG_EXEC;
    flags |= FLAG_WRITE;
    printf("%u\\n", flags);
    printf("%d\\n", (flags & FLAG_WRITE) != 0);
    printf("%d\\n", (flags & (FLAG_READ | FLAG_WRITE)) == (FLAG_READ | FLAG_WRITE));
    printf("%u\\n", flags & FLAG_WRITE == 0);
    return 0;
}
''',
         answer='<pre>5\n2\n1\n0\n0\n</pre><p>Set gives 0101 = 5. Toggling READ gives 0100, clearing EXEC gives 0000, and setting WRITE gives 0010 = 2. WRITE is set (1). Comparing against the whole mask tests "all of them", and READ is missing (0). The last line parses as <code>flags &amp; (FLAG_WRITE == 0)</code>, that is <code>flags &amp; 0</code>, which is always 0 even though the bit is set; the comparison needs parentheses.</p>'),

    # ---- Week 26 ----
    dict(kind='mc', week=26, title='Short Return From fread',
         q='A program calls <code>n = fread(buf, 32, 4, f);</code> and gets <code>n == 3</code>. What does that tell you?',
         options=['Three bytes were read, so the file is almost empty',
                  'The call failed completely and the data in the buffer is invalid',
                  'Three whole items were read; end of file or an error stopped it',
                  'All requested data was read, and the 3 counts the extra terminator'],
         ok=2,
         why='C: <code>fread</code> returns the number of items transferred, not bytes. A value smaller than the requested count means end of file or an error; use <code>feof</code> and <code>ferror</code> afterwards to tell them apart. The three items that were read are valid.'),
    dict(kind='classic', week=26, title='Why Not While feof',
         q='Explain why <code>while (!feof(f)) { fgets(line, sizeof line, f); process(line); }</code> is wrong, show the correct loop, and say how to find out afterwards why it ended.',
         answer='<p><code>feof</code> reports whether a previous read already reached the end of the file; it cannot predict. After the last good line the flag is still false, so the loop runs once more, <code>fgets</code> fails and leaves the buffer unchanged, and <code>process</code> handles stale data (the last line twice).</p><p>Drive the loop on the return value of the read: <code>while (fgets(line, sizeof line, f) != NULL) { process(line); }</code>.</p><p>Afterwards test <code>ferror(f)</code>: if true, a real read error ended the loop (report it with <code>perror</code>); otherwise <code>feof(f)</code> is true and it was the normal end of input.</p>'),

    # ---- Week 27 ----
    dict(kind='mc', week=27, title='Assert Or Real Check',
         q='Which of these conditions belongs in a real runtime check that stays in the release build, not in an <code>assert</code>?',
         options=['The caller passed NULL although the header forbids it',
                  'An internal invariant: count never exceeds capacity',
                  'The result of fopen for a path typed by the user',
                  'An index that your own loop keeps below the array size'],
         ok=2,
         why='C: a missing file is a legitimate state of the world, not a bug, and assertions vanish under <code>NDEBUG</code>, so the release build would silently continue with a NULL stream. A, B and D are programmer errors or invariants that should be impossible if the code is correct; those are what <code>assert</code> documents.'),
    dict(kind='classic', week=27, title='The goto Cleanup Idiom',
         q='A function opens an input file, opens an output file, and allocates a buffer, and each step can fail. Describe the <code>goto cleanup</code> structure that releases exactly what was acquired on every path, and say why it is better than releasing in each early return.',
         answer='<p>Declare every resource at the top, initialized to a null value (<code>FILE *in = NULL, *out = NULL; char *buffer = NULL; bool ok = false;</code>). Acquire each one in turn and on failure report and <code>goto cleanup;</code>. After the last step set <code>ok = true;</code> and fall into a single <code>cleanup:</code> block that releases everything: <code>free(buffer);</code> (safe on NULL), <code>if (out != NULL) fclose(out);</code>, <code>if (in != NULL) fclose(in);</code>, then <code>return ok;</code>. Check <code>fclose</code> on the written file, since the final flush can fail.</p><p>With a release in every early return, each new resource must be added to every branch, and the error paths are the least tested, so one branch eventually forgets a release. One exit makes correctness structural: adding a resource means one acquisition and one release.</p>'),

    # ---- Week 28 ----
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
]
