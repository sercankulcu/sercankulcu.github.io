# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='classic', week=42, title='Why Undefined Behavior Exists',
         q='C leaves signed integer overflow undefined instead of requiring wraparound. Give the engineering reasons, and say who pays the cost of this decision.',
         answer='<p>Requiring wraparound would have two costs. Machines that trap on overflow or use another representation would need extra instructions on every arithmetic operation, and the optimizer could no longer assume that <code>i + 1 &gt; i</code>, which is what lets it keep loop counters in registers and vectorize loops.</p><p>Leaving the case undefined gives maximum speed and portability to every correct program, and puts the cost on the rare program that actually overflows, which gets no guarantee at all. That is the bargain C makes throughout; whether it was the right one is still debated, but it is a coherent decision, not an accident.</p>'),
    dict(kind='mc', week=42, title='Why Arrays Decay',
         q='Why does C pass an array to a function as a pointer to its first element, instead of copying it?',
         options=['Arrays are always allocated on the heap, so only an address exists',
                  'Copying a whole array on every call was too costly on 1970s machines',
                  'The preprocessor rewrites every array parameter as a pointer',
                  'The linker cannot resolve an array that is passed by value'],
         ok=1,
         why='B: on a PDP-11 with 64 KB of memory, copying an array for each call was unaffordable, while an address costs one word whatever the size. The price is what week 13 showed: inside the function <code>sizeof</code> gives the pointer size, the length must be passed separately, and the function can change the caller\'s data. Arrays can live anywhere, and the preprocessor and linker play no part in this.'),
    dict(kind='mc', week=42, title='Where to Start Reading',
         q='Why is musl libc a better first codebase to read than the Linux kernel?',
         options=['musl is the only C library whose code compiles without warnings',
                  'The kernel is not written in C, so it teaches nothing about C',
                  'musl uses no macros or bit tricks, so every line reads easily',
                  'You already know what each function must do, so you can study how'],
         ok=3,
         why='D: after a year of using <code>strlen</code>, <code>qsort</code> and <code>printf</code>, you have their specification in your head, so all your attention goes to the implementation. In the kernel you must learn the domain and the code at the same time, which is why beginners give up. The kernel is C, and musl does use macros and bit tricks, as its <code>strlen</code> shows.'),
    dict(kind='mc', week=42, title='Reading a Large Codebase',
         q='You must understand a 150,000-line C project quickly. You have already built it. What is the most effective next step?',
         options=['Read every source file in alphabetical order so nothing is missed',
                  'Start with the largest source file, since it holds the core logic',
                  'Pick one command or request and follow its path through the code',
                  'Read the oldest commits first to see how the design began'],
         ok=2,
         why='C: reading a large codebase top to bottom produces nothing that sticks. Following one execution path end to end, helped by <code>grep</code>, a language server and a debugger backtrace, shows how the parts fit together. The size of a file says little about its importance, and history is useful for answering "why", not for a first map.'),
    dict(kind='mc', week=42, title='An Idiom Not Worth Copying',
         q='Which of these idioms from older C code should <em>not</em> be copied into new code?',
         options=['Hungarian notation, such as naming an <code>int</code> pointer <code>piCount</code>',
                  'A <code>goto cleanup</code> label that frees resources on one exit path',
                  'A common prefix on every public name, such as <code>sqlite3_</code>',
                  'Making <code>static</code> every function the module does not export'],
         ok=0,
         why='A: Hungarian notation encodes the type in the name, which the compiler already knows, and the name becomes wrong when the type changes. The other three are worth borrowing: <code>goto cleanup</code> gives one release path, a prefix replaces the namespaces C lacks, and <code>static</code> keeps the interface small and helps the optimizer.'),
    dict(kind='output', week=42, title='Finding a Zero Byte in a Word',
         q='This is the test at the heart of musl\'s <code>strlen</code>, written for 32-bit words. What does the program print?',
         code=r'''#include <stdio.h>
#include <stdint.h>

#define ONES  UINT32_C(0x01010101)
#define HIGHS UINT32_C(0x80808080)
#define HASZERO(x) (((x) - ONES) & ~(x) & HIGHS)

int main(void)
{
    uint32_t words[] = {
        0x41424344, 0x41004344, 0x80808080, 0x00FFFFFF
    };
    for (int i = 0; i < 4; i++) {
        uint32_t w = words[i];
        printf("%08lX -> %08lX\n", (unsigned long)w,
               (unsigned long)HASZERO(w));
    }
    return 0;
}
''',
         answer='<pre>41424344 -&gt; 00000000\n41004344 -&gt; 00800000\n80808080 -&gt; 00000000\n00FFFFFF -&gt; 80000000</pre><p>The result is non-zero exactly when some byte of the word is zero; in these examples its set bit marks the zero byte. Subtracting 1 from each byte borrows out of a zero byte and sets its top bit; <code>~x</code> keeps only the bytes whose top bit was clear in <code>x</code>, which rules out <code>0x80</code> bytes such as the third word; <code>HIGHS</code> keeps one bit per byte. One test thus checks four bytes at once (eight with 64-bit words).</p>'),
    dict(kind='output', week=42, title='One Exit Path',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int run(int fail_at)
{
    int rc = -1;
    puts("open file");
    if (fail_at == 2) goto close_file;
    puts("alloc buffer");
    if (fail_at == 3) goto free_buffer;
    puts("work");
    rc = 0;
free_buffer:
    puts("free buffer");
close_file:
    puts("close file");
    return rc;
}

int main(void)
{
    printf("rc %d\n", run(0));
    printf("rc %d\n", run(2));
    return 0;
}
''',
         answer='<pre>open file\nalloc buffer\nwork\nfree buffer\nclose file\nrc 0\nopen file\nclose file\nrc -1</pre><p>The labels are placed in the reverse order of acquisition, so a jump releases exactly what has been acquired so far: on success the code falls through all of them, and a failure at step 2 skips the buffer and only closes the file. <code>run</code> finishes its output before <code>printf</code> prints the <code>rc</code> line, because arguments are evaluated before the call. This is the <code>goto cleanup</code> style used in the Linux kernel, SQLite and many other mature C projects.</p>'),
    dict(kind='output', week=42, title='Constants Derived, Not Written',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <limits.h>

int main(void)
{
    uint32_t ones32 = (uint32_t)-1 / UCHAR_MAX;
    uint64_t ones64 = (uint64_t)-1 / UCHAR_MAX;
    printf("%08lX\n", (unsigned long)ones32);
    printf("%08lX\n", (unsigned long)(ones32 * (UCHAR_MAX / 2 + 1)));
    printf("%016llX\n", (unsigned long long)ones64);
    unsigned char a = 200, b = 100;
    printf("%d\n", a + b);
    return 0;
}
''',
         answer='<pre>01010101\n80808080\n0101010101010101\n300</pre><p>The largest value of a word divided by 255 is a 1 in every byte, whatever the word size, and multiplying by 128 moves that 1 to the top bit of each byte. This is how musl writes <code>ONES</code> and <code>HIGHS</code> once and gets correct values on 32-bit and 64-bit machines. The last line shows integer promotion: both <code>unsigned char</code> operands become <code>int</code> before the addition, a rule that comes from hardware with no byte-sized arithmetic, so the sum is 300, not 44.</p>'),
    dict(kind='classic', week=42, title='The Three Loops of musl strlen',
         q='musl\'s <code>strlen</code> has three loops: a byte loop until the pointer is aligned, a word loop that tests with <code>HASZERO</code>, and a final byte loop. Explain why each one is needed.',
         answer='<p><b>First loop.</b> A word-sized load is only allowed at an address that is a multiple of the word size: elsewhere it is undefined behavior, crashes on some machines and is slow on others. So the function checks bytes one at a time until the pointer is aligned, at most seven steps, and returns early if the string ends there. Being aligned also means a word load never crosses into the next page, so it cannot fault past the terminator.</p><p><b>Second loop.</b> It reads one whole word per step and uses <code>HASZERO</code> to test all of its bytes for zero at once, which is where the speed comes from.</p><p><b>Third loop.</b> The word loop stops at the word that contains the terminator, not at the terminator itself, so a short byte loop finds the exact position. Each loop is small, but removing the first one makes the function undefined, and removing the third makes it wrong.</p>'),
    dict(kind='classic', week=42, title='Six Questions Before a Patch',
         q='Before changing code in an unfamiliar C project, which six conventions should you find out, and where in the code do you look for each?',
         answer='<p>1. <b>Error reporting</b>: look at the return types of functions that can fail; an <code>int</code> code, a <code>bool</code> with an output parameter, or <code>NULL</code>. 2. <b>Ownership</b>: who frees what; look for <code>_create</code>/<code>_destroy</code> pairs or caller-supplied buffers, and check a few call sites. 3. <b>Naming</b>: prefixes such as <code>sqlite3_</code>, snake_case, <code>_t</code> suffixes. 4. <b>Cleanup</b>: search for <code>goto cleanup</code> or <code>goto fail</code> to see whether one exit path is the house style. 5. <b>Allocation</b>: whether <code>malloc</code> is wrapped, as in <code>zmalloc</code> or <code>sqlite3_malloc</code>, for accounting or failure injection. 6. <b>Public interface</b>: the installed headers; everything else is internal.</p><p>C supplies none of these, so every project invents its own answers, usually consistently and rarely in writing. A patch that follows them looks like it belongs; one that ignores them is rejected on style before anyone reads the logic.</p>'),
]
