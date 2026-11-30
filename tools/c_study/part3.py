# Study questions, Advanced level (weeks 29-42) of "Programming with C".
# Every output program was compiled with: python -m ziglang cc -std=c17 -Wall -Wextra
# and run; the printed text in each answer is the verbatim output.

CODE_30 = r'''#include <stdio.h>
#include <stdlib.h>

static int cmp_int(const void *a, const void *b)
{
    int x = *(const int *)a;
    int y = *(const int *)b;
    return (x > y) - (x < y);
}

static int add(int a, int b) { return a + b; }
static int mul(int a, int b) { return a * b; }

typedef struct {
    const char *name;
    int (*fn)(int, int);
} Command;

int main(void)
{
    int v[] = { 30, -5, 12, 7, -20 };
    size_t n = sizeof v / sizeof v[0];
    qsort(v, n, sizeof v[0], cmp_int);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", v[i]);
    }
    printf("\n");

    int key = 12;
    int *hit = bsearch(&key, v, n, sizeof v[0], cmp_int);
    printf("index of 12: %td\n", hit - v);
    key = 8;
    printf("8 found: %d\n", bsearch(&key, v, n, sizeof v[0], cmp_int) != NULL);

    static const Command table[] = { { "add", add }, { "mul", mul } };
    for (size_t i = 0; i < 2; i++) {
        printf("%s(6, 7) = %d\n", table[i].name, table[i].fn(6, 7));
    }
    return 0;
}
'''

CODE_32 = r'''#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

static void push_front(Node **head, int value)
{
    Node *n = malloc(sizeof *n);
    if (n == NULL) exit(1);
    n->value = value;
    n->next = *head;
    *head = n;
}

static void remove_value(Node **head, int value)
{
    for (Node **link = head; *link != NULL; link = &(*link)->next) {
        if ((*link)->value == value) {
            Node *dead = *link;
            *link = dead->next;
            free(dead);
            return;
        }
    }
}

static void print_list(const Node *n)
{
    for (; n != NULL; n = n->next) {
        printf("%d ", n->value);
    }
    printf("\n");
}

int main(void)
{
    Node *head = NULL;
    push_front(&head, 30);
    push_front(&head, 20);
    push_front(&head, 20);
    push_front(&head, 10);
    print_list(head);
    remove_value(&head, 20);
    print_list(head);
    remove_value(&head, 10);
    print_list(head);
    remove_value(&head, 99);
    remove_value(&head, 30);
    print_list(head);
    printf("empty: %d\n", head == NULL);
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
'''

CODE_35 = r'''#include <stdio.h>

static int tests_run = 0, tests_failed = 0;

#define CHECK(cond) do {                          \
    tests_run++;                                  \
    if (!(cond)) {                                \
        tests_failed++;                           \
        printf("FAIL: %s\n", #cond);              \
    }                                             \
} while (0)

static int clamp(int x, int lo, int hi)
{
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

int main(void)
{
    CHECK(clamp(5, 0, 10) == 5);
    CHECK(clamp(-3, 0, 10) == 0);
    CHECK(clamp(10, 0, 10) == 9);
    if (tests_run > 2)
        CHECK(clamp(99, 0, 10) == 10);
    else
        CHECK(0);
    printf("%d run, %d failed\n", tests_run, tests_failed);
    return tests_failed != 0;
}
'''

CODE_36 = r'''#include <stdio.h>
#include <limits.h>

static int add_fits(int a, int b)
{
    if (b > 0 && a > INT_MAX - b) return 0;
    if (b < 0 && a < INT_MIN - b) return 0;
    return 1;
}

int main(void)
{
    printf("%d\n", add_fits(INT_MAX, 1));
    printf("%d\n", add_fits(INT_MAX, -1));
    printf("%d\n", add_fits(INT_MIN, -1));
    printf("%d\n", add_fits(INT_MIN, 1));
    printf("%d\n", add_fits(5, 6));

    unsigned int u = UINT_MAX;
    u = u + 1;
    printf("%u\n", u);
    return 0;
}
'''

CODE_37 = r'''#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
#include <string.h>

int main(void)
{
    uint32_t v = 0x12345678u;
    uint8_t b[4];
    b[0] = (uint8_t)(v >> 24);
    b[1] = (uint8_t)(v >> 16);
    b[2] = (uint8_t)(v >> 8);
    b[3] = (uint8_t)v;
    for (int i = 0; i < 4; i++) {
        printf("%02X ", (unsigned)b[i]);
    }
    printf("\n");

    uint32_t back = ((uint32_t)b[0] << 24) | ((uint32_t)b[1] << 16)
                  | ((uint32_t)b[2] << 8)  |  (uint32_t)b[3];
    printf("%" PRIu32 "\n", back);

    const char *s = "h\xC3\xA9llo";
    size_t chars = 0;
    for (const unsigned char *p = (const unsigned char *)s; *p != '\0'; p++) {
        if ((*p & 0xC0) != 0x80) chars++;
    }
    printf("bytes=%zu chars=%zu\n", strlen(s), chars);
    return 0;
}
'''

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
    dict(kind='mc', week=29, title='Reading nm Output',
         q='Running <code>nm helpers.o</code> lists a function <code>grow</code> with the letter <code>t</code> and a function <code>stack_create</code> with the letter <code>T</code>. What does the difference tell you?',
         options=['Both are defined in this file, but <code>grow</code> was declared <code>static</code> and is invisible to other files.',
                  'Both are defined in this file, but <code>grow</code> is still undefined and must be supplied by another object.',
                  'The function <code>grow</code> lives in the data section, while <code>stack_create</code> lives in the text section.',
                  'The function <code>grow</code> is exported from the library, while <code>stack_create</code> stays private to the file.'],
         ok=0,
         why='A: both letters mean the symbol is defined in the text section of this object. Uppercase means external linkage; lowercase means internal linkage, which is what <code>static</code> produces. An undefined symbol would be shown as <code>U</code>.'),
    dict(kind='mc', week=29, title='Library After the Objects',
         q='<code>gcc -lintarray main.c -o app</code> fails with "undefined reference to <code>intarray_create</code>", although <code>libintarray.a</code> contains that function. What is the fix?',
         options=['Add <code>-fPIC</code> so that the library can be loaded at any address.',
                  'Move the library after the source file: <code>gcc main.c -lintarray -o app</code>.',
                  'Rename the archive so that it no longer begins with the prefix <code>lib</code>.',
                  'Remove <code>-L.</code> because the linker already searches the current directory.'],
         ok=1,
         why='B: the linker reads its arguments from left to right and takes from a library only the members that satisfy symbols already known to be undefined. Listed first, the library is examined before <code>main.c</code> has asked for anything, so nothing is extracted. Libraries go after the files that use them.'),
    dict(kind='output', week=30, title='Sorting and Dispatching',
         q='What does this program print?',
         code=CODE_30,
         answer='<pre>-20 -5 7 12 30 \nindex of 12: 3\n8 found: 0\nadd(6, 7) = 13\nmul(6, 7) = 42</pre><p><code>qsort</code> orders the array with the comparator, and <code>bsearch</code> works because the array is now sorted by that same comparator. The table stores one function pointer per row, so <code>table[i].fn(6, 7)</code> calls <code>add</code> and then <code>mul</code>. The first line ends with a space because every number is followed by one.</p>'),
    dict(kind='mc', week=30, title='Variadic Promotions',
         q='Inside a variadic function that was called as <code>f(2, 1.5f, 2.5f)</code>, how must the two float arguments be read?',
         options=['With <code>va_arg(args, float)</code>, because that is the type the caller wrote.',
                  'With <code>va_arg(args, double)</code>, because a float in <code>...</code> is promoted.',
                  'With <code>va_arg(args, int)</code>, because the count argument fixes the type of the rest.',
                  'With <code>va_arg(args, long double)</code>, because the widest floating type is always used.'],
         ok=1,
         why='B: arguments in the variable part undergo the default promotions, so a <code>float</code> arrives as a <code>double</code> (and anything narrower than <code>int</code> arrives as <code>int</code>). Asking <code>va_arg</code> for <code>float</code> is always wrong, and nothing at run time checks the type you name.'),
    dict(kind='mc', week=31, title='Ways Out of a Program',
         q='A program registers a cleanup function with <code>atexit</code> that deletes a temporary file. In which case does the file still get deleted?',
         options=['The program calls <code>_Exit(1)</code> from deep inside a helper function.',
                  'The program calls <code>abort()</code> after detecting corrupted data.',
                  'The program calls <code>exit(1)</code> from deep inside a helper function.',
                  'The program is killed by a segmentation fault in the middle of its work.'],
         ok=2,
         why='C: <code>exit</code> (like returning from <code>main</code>) runs the registered handlers and flushes the streams. <code>_Exit</code> and <code>abort</code> skip both, and a fatal signal never reaches the handlers, so cleanup that must always happen cannot rely on <code>atexit</code> alone.'),
    dict(kind='output', week=32, title='Removing with a Pointer to Pointer',
         q='What does this program print?',
         code=CODE_32,
         answer='<pre>10 20 20 30 \n10 20 30 \n20 30 \n20 \nempty: 0</pre><p>The first <code>remove_value(&amp;head, 20)</code> removes only the first node holding 20, because the function returns after one removal. Removing 10 changes the caller\'s <code>head</code> through <code>link</code> with no special case, removing 99 changes nothing, and the list ends with the second 20, so it is not empty.</p>'),
    dict(kind='mc', week=33, title='Sorted Input and Trees',
         q='A plain binary search tree receives the keys 1, 2, 3, ..., 1000 in that order. What is the shape of the result, and what does a lookup cost?',
         options=['A balanced tree of height about 10, so a lookup takes O(log n) steps.',
                  'A chain of height 1000, because each key becomes the right child of the previous one.',
                  'A tree whose shape depends on the hash function chosen for the keys.',
                  'A chain of height 1000, but lookup stays O(log n) because comparisons halve the range.'],
         ok=1,
         why='B: every new key is larger than all earlier ones, so it goes to the right of the last node and the tree degenerates into a linked list. Lookup becomes O(n). A plain tree has no worst-case guarantee; self-balancing variants such as AVL and red-black trees restore it by rotating.'),
    dict(kind='classic', week=33, title='Growing a Hash Table',
         q='A chained hash table doubles its number of buckets when the load factor passes about 0.75. Why must every existing entry be rehashed, and why is insertion still O(1) amortized?',
         answer='<p>An entry\'s bucket is <code>hash(key) % bucket_count</code>. When the bucket count changes, the result changes for nearly every key, so an entry left in its old bucket would be unreachable at the index the lookup now computes. Growing therefore costs O(n).</p><p>Because the count doubles each time, that expensive step happens rarely: the total work of all resizes over n insertions is proportional to n. Spread over the insertions, each one costs O(1) on average, as with the growable array.</p>'),
    dict(kind='mc', week=34, title='Loop Order and Cache Lines',
         q='A program sums every element of a large <code>int m[ROWS][COLS]</code> twice, once with the row index in the outer loop and once with the column index in the outer loop. Both give the same sum. Which statement is correct?',
         options=['The two loops cost the same, because the number of additions and the big-O are identical.',
                  'The column-outer loop is faster, because the compiler turns it into a vectorized loop.',
                  'The row-outer loop is faster, because it reads memory sequentially and reuses each cache line.',
                  'The row-outer loop is faster, because it executes fewer additions than the other loop.'],
         ok=2,
         why='C: C stores arrays row by row, and the hardware fetches whole cache lines of about 64 bytes. The row-outer loop uses every int of each fetched line and lets the prefetcher help; the column-outer loop jumps a whole row at each step. The operation count is the same, but the number of cache misses is not.'),
    dict(kind='output', week=35, title='A Test Macro in Action',
         q='What does this program print?',
         code=CODE_35,
         answer='<pre>FAIL: clamp(10, 0, 10) == 9\n4 run, 1 failed</pre><p>The macro stringifies the failing condition with <code>#cond</code>, so the report shows the tested expression as it was written. Wrapping the body in <code>do { ... } while (0)</code> lets <code>CHECK(...);</code> stand safely in front of <code>else</code>. The first, second and fourth checks pass; the third fails because <code>clamp</code> returns 10, not 9.</p>'),
    dict(kind='output', week=36, title='Checking Before Adding',
         q='What does this program print? (<code>INT_MAX</code> and <code>INT_MIN</code> are the largest and smallest <code>int</code> values.)',
         code=CODE_36,
         answer='<pre>0\n1\n0\n1\n1\n0</pre><p><code>add_fits</code> tests the operands against the limits before any addition happens, so no signed overflow ever occurs. <code>INT_MAX + 1</code> and <code>INT_MIN + (-1)</code> are refused (0), the other sums fit (1). The last line is <code>0</code> because unsigned arithmetic is defined to wrap around modulo 2 to the power of the width.</p>'),
    dict(kind='mc', week=36, title='A Check the Optimizer Removes',
         q='A function contains <code>if (a + b &lt; a) return ERROR;</code> to detect overflow of the <code>int</code> sum <code>a + b</code>, with <code>b</code> known to be non-negative. Why may an optimizing compiler delete it?',
         options=['Signed overflow is undefined, so the compiler may assume it never happens and treat the test as always false.',
                  'Signed overflow is implementation-defined, and the compiler documents that it wraps, so the test is redundant.',
                  'The comparison of two <code>int</code> values is unspecified, so the compiler may pick either result.',
                  'The expression <code>a + b</code> is promoted to <code>unsigned</code>, so it can never be smaller than <code>a</code>.'],
         ok=0,
         why='A: overflow of a signed addition is undefined behavior, so the compiler reasons as if it cannot occur; for non-negative <code>b</code> the sum is then never less than <code>a</code> and the branch is dead code. The check must come before the operation, for example by comparing <code>a</code> with <code>INT_MAX - b</code>.'),
    dict(kind='output', week=37, title='Bytes and Characters',
         q='What does this program print? (The escape <code>\\xC3\\xA9</code> is the UTF-8 encoding of the letter e with an acute accent.)',
         code=CODE_37,
         answer='<pre>12 34 56 78 \n305419896\nbytes=6 chars=5</pre><p>The shifts work on the value, not on its memory representation, so the bytes come out most significant first on any host, and the decoder rebuilds 0x12345678 = 305419896. The letter e with accent takes two bytes, so <code>strlen</code> says 6; counting only the bytes that are not continuation bytes (<code>10xxxxxx</code>) gives 5 characters.</p>'),
    dict(kind='mc', week=37, title='Choosing a 64-Bit Type',
         q='A program stores file sizes up to several gigabytes in a <code>long</code> and runs correctly on Linux. A colleague wants to build it for 64-bit Windows. What is the problem, and the fix?',
         options=['On Windows <code>long</code> has only 4 bytes, so use <code>int64_t</code> from <code>&lt;stdint.h&gt;</code>.',
                  'On Windows <code>long</code> is always signed, so declare the variable <code>unsigned long</code> instead.',
                  'Windows stores integers big-endian, so convert every value with <code>htonl</code> before using it.',
                  'The <code>long</code> type is 8 bytes on both systems, so no change is needed at all.'],
         ok=0,
         why='A: the standard guarantees only 32 bits for <code>long</code>. It is 8 bytes under LP64 (Linux, macOS) but 4 bytes under LLP64 (64-bit Windows). <code>int64_t</code> states the required width exactly; print it with <code>PRId64</code> from <code>&lt;inttypes.h&gt;</code>.'),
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
    dict(kind='mc', week=39, title='The Silent Pipe Reader',
         q='A parent creates a pipe, forks, and the child reads from the pipe until end of file. The parent writes its data, then waits for the child, but the child never finishes. What is the most likely cause?',
         options=['The child should have called <code>exit</code> instead of <code>_exit</code> after reading.',
                  'The pipe buffer is full, because a pipe can hold at most one byte at a time.',
                  'The parent still has the write end open, so the reader never sees end of file.',
                  'The child must call <code>waitpid</code> on the parent before it may read.'],
         ok=2,
         why='C: the reader sees end of file only when every copy of the write end is closed, including the parent\'s own. Each process must close the pipe ends it does not use, so the parent has to close its write end before it waits.'),
    dict(kind='mc', week=40, title='Meaning of recv Returning Zero',
         q='In a TCP server, <code>recv(conn, buf, sizeof buf, 0)</code> returns 0. What does this mean?',
         options=['The peer sent a message of length zero, and the connection stays open.',
                  'The receive timeout expired and the call should be repeated at once.',
                  'The call was interrupted by a signal, so it must be retried.',
                  'The peer shut the connection down in an orderly way and no more data will arrive.'],
         ok=3,
         why='D: zero means end of stream, a normal close by the peer. An error returns a negative value with the reason in <code>errno</code> (<code>EINTR</code>, <code>EAGAIN</code> on a timeout, <code>ECONNRESET</code> and so on). TCP has no empty messages because it carries a byte stream.'),
    dict(kind='classic', week=40, title='Message Boundaries over TCP',
         q='A client calls <code>send</code> twice, with the 5-byte messages "HELLO" and "WORLD". The server calls <code>recv</code> once with a 100-byte buffer. What may it receive, and how should a protocol deal with this?',
         answer='<p>It may receive all ten bytes at once, only part of the first message, or anything in between, because TCP delivers a byte stream and keeps no record of how the data was sent. One <code>recv</code> is not one <code>send</code>.</p><p>The protocol must mark message boundaries itself, with a delimiter, a fixed size, or a length prefix, and the receiver must accumulate bytes until a complete message is present. A length prefix has to be converted with <code>htonl</code> and <code>ntohl</code> and bounded before anything is allocated, since the peer may be hostile. Sending needs a loop as well, because <code>send</code> can transfer less than requested.</p>'),
    dict(kind='mc', week=41, title='Waiting on a Condition',
         q='Why must <code>pthread_cond_wait</code> be called inside a <code>while</code> loop that re-tests the predicate, rather than inside an <code>if</code>?',
         options=['The call can wake without the condition being true, or another thread may take the item first.',
                  'The call returns at once unless the mutex has been released before it was made.',
                  'The loop keeps the mutex locked, which an <code>if</code> statement would release.',
                  'The loop is what counts the signals, so that none of them is ever lost.'],
         ok=0,
         why='A: spurious wakeups are allowed, and between the signal and the moment the waiter reacquires the mutex another thread may consume what it was waiting for. Re-testing the predicate after every wakeup is the only correct pattern, and an <code>if</code> produces a bug that shows up rarely and under load.'),
    dict(kind='classic', week=41, title='Why a Data Race Is Undefined',
         q='Two threads execute <code>counter++</code> on a shared <code>int</code> without any synchronization. Explain why the standard calls this undefined behavior rather than saying that the result is merely a wrong number.',
         answer='<p>The increment is three steps (load, add, store), so two interleaved threads can lose an update. That alone would only give a wrong value. But the standard goes further: two threads accessing one object without synchronization, with at least one writing, is a data race, and a data race withdraws all requirements from the program.</p><p>The compiler may therefore keep the variable in a register, reorder the accesses, or optimize on the assumption that no race exists. Asking which interleaving happened already presumes a guarantee that the language does not give. The fix is a mutex or an atomic type from <code>&lt;stdatomic.h&gt;</code>; <code>volatile</code> does not help.</p>'),
    dict(kind='classic', week=42, title='Why Undefined Behavior Exists',
         q='C leaves signed integer overflow undefined instead of requiring wraparound. Give the engineering reasons, and say who pays the cost of this decision.',
         answer='<p>Requiring wraparound would have two costs. Machines that trap on overflow or use another representation would need extra instructions on every arithmetic operation, and the optimizer could no longer assume that <code>i + 1 &gt; i</code>, which is what lets it keep loop counters in registers and vectorize loops.</p><p>Leaving the case undefined gives maximum speed and portability to every correct program, and puts the cost on the rare program that actually overflows, which gets no guarantee at all. That is the bargain C makes throughout; whether it was the right one is still debated, but it is a coherent decision, not an accident.</p>'),
]
