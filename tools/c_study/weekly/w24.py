# Study questions for "Programming with C", week 24.
# The first entries are copied unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=24, title='Reseeding Inside A Loop',
         q='What is the typical symptom of this code?',
         code='for (int i = 0; i < 5; i++) {\n    srand((unsigned)time(NULL));\n    printf("%d ", rand() % 6 + 1);\n}',
         options=['The same number is printed five times: each call restarts the same sequence',
                  'The numbers rise steadily, because time(NULL) grows by one every second',
                  'Five different numbers are printed, because every seed gives a fresh sequence',
                  'The program crashes, because srand may be called only once for each process'],
         ok=0,
         why='A: <code>srand</code> resets the generator to a state fixed by the seed, and <code>time(NULL)</code> changes only once per second, so within one second every iteration starts the same sequence and takes its first value. Seed once, at program start.'),

    dict(kind='mc', title='Undefined Reference To sqrt',
         q='On Linux, <code>gcc -std=c17 prog.c -o prog</code> fails with <code>undefined reference to `sqrt\'</code>, although <code>prog.c</code> includes <code>&lt;math.h&gt;</code>. What is missing?',
         options=['A prototype for sqrt, because the header is included too late in the file',
                  'The math library: <code>-lm</code> after the source files on the command line',
                  'The <code>-std=gnu17</code> option, since strict C17 mode hides sqrt',
                  'A cast to double on the argument, because sqrt rejects an int value'],
         ok=1,
         why='B: "undefined reference" comes from the linker. The header gave the compiler the declaration, so the call compiled; the body of <code>sqrt</code> lives in the separate math library, which the linker searches only when told with <code>-lm</code>. A missing prototype or a wrong argument type would be a compiler diagnostic with a line number, not a linker error.'),

    dict(kind='mc', title='Timing A Program That Waits',
         q='A program spends ten seconds blocked on a network read and almost no time computing. What does <code>(double)(clock() - start) / CLOCKS_PER_SEC</code> report around that wait?',
         options=['About ten seconds, the wall-clock time that has passed meanwhile',
                  'Close to zero, because clock measures processor time actually used',
                  'A negative number, because the clock runs backwards while blocked',
                  'Exactly zero, because clock is stopped until the program exits'],
         ok=1,
         why='B: <code>clock</code> measures the processor time consumed by the program, and a blocked program consumes almost none. For elapsed time use <code>time</code>/<code>difftime</code> for whole seconds or the POSIX <code>clock_gettime(CLOCK_MONOTONIC, …)</code> for precise intervals. clock does not run backwards and does not stop; it simply does not advance while the program is not running.'),

    dict(kind='mc', title='Random Numbers For A Token',
         q='A web service creates password-reset tokens with <code>rand()</code>, seeded once with <code>srand((unsigned)time(NULL))</code>. What is the real problem?',
         options=['The seed is too small, so a 64-bit seed would make the tokens safe',
                  'Seeding once is wrong; it should be reseeded before every token',
                  'The tokens are predictable, since rand is not a secure generator',
                  'rand() % n is biased, which is the only weakness worth fixing'],
         ok=2,
         why='C: <code>rand</code> is a simple deterministic generator; anyone who knows or guesses the seed (here, roughly the start time) or sees a few outputs can compute the rest. A larger seed or more reseeding does not change that, and the modulo bias is minor in comparison. Tokens, keys and passwords need the operating system\'s random source.'),

    dict(kind='output', title='Rounding Functions',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <math.h>

int main(void)
{
    printf("%g %g %g\n", round(2.5), round(-2.5), trunc(-2.7));
    printf("%g %g\n", floor(-2.5), ceil(-2.5));
    printf("%g %g\n", fmod(7.5, 2.0), fmod(-7.5, 2.0));
    printf("%g %g\n", fabs(-3.25), hypot(3.0, 4.0));
    printf("%g\n", pow(2.0, 10.0));
    return 0;
}
''',
         answer='<pre>3 -3 -2\n-3 -2\n1.5 -1.5\n3.25 5\n1024\n</pre><p><code>round</code> sends halves away from zero, so 2.5 gives 3 and -2.5 gives -3. <code>trunc</code> drops the fraction toward zero. <code>floor</code> goes down and <code>ceil</code> up, which for negative numbers means -3 and -2. <code>fmod</code> is the floating-point remainder and takes the sign of the first operand, because <code>%</code> does not work on doubles. <code>hypot(3, 4)</code> is the hypotenuse, 5. On Linux the program must be linked with <code>-lm</code>.</p>'),

    dict(kind='output', title='A Reproducible Sequence',
         q='The values returned by <code>rand</code> differ between libraries, so the program prints only comparisons. What does it print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static int uniform(int n)
{
    int limit = RAND_MAX - (RAND_MAX % n);
    int value;
    do value = rand(); while (value >= limit);
    return value % n;
}

int main(void)
{
    int a[5], b[5], same = 1, in_range = 1;
    srand(42);
    for (int i = 0; i < 5; i++) a[i] = uniform(6);
    srand(42);
    for (int i = 0; i < 5; i++) b[i] = uniform(6);
    for (int i = 0; i < 5; i++) {
        if (a[i] != b[i]) same = 0;
        if (a[i] < 0 || a[i] > 5) in_range = 0;
    }
    printf("same: %d, in range: %d\n", same, in_range);
    return 0;
}
''',
         answer='<pre>same: 1, in range: 1\n</pre><p><code>srand</code> puts the generator into a state fixed by the seed, so seeding twice with 42 replays exactly the same sequence; this is how a test with random data is made reproducible. <code>uniform</code> rejects the values at the top of the range that would make some remainders more frequent, and then <code>value % n</code> is always between 0 and n - 1.</p>'),

    dict(kind='output', title='The struct tm Fields',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <time.h>

int main(void)
{
    struct tm t = { 0 };
    char buf[32];

    t.tm_year = 125;          /* years since 1900 */
    t.tm_mon  = 2;            /* months since January */
    t.tm_mday = 9;
    t.tm_hour = 14;
    t.tm_min  = 5;
    printf("%d %d\n", t.tm_year, t.tm_mon);
    printf("%d-%02d-%02d\n", t.tm_year + 1900, t.tm_mon + 1,
           t.tm_mday);
    strftime(buf, sizeof buf, "%Y-%m-%d %H:%M", &t);
    printf("%s\n", buf);
    return 0;
}
''',
         answer='<pre>125 2\n2025-03-09\n2025-03-09 14:05\n</pre><p><code>tm_year</code> counts years from 1900 and <code>tm_mon</code> counts months from 0, so printing them raw gives 125 and 2. Add 1900 and 1 to get the calendar values. <code>strftime</code> does that conversion itself, and with a bounded buffer it is the safe way to format a date for display.</p>'),

    dict(kind='classic', title='Header Versus Library',
         q='Explain why <code>#include &lt;math.h&gt;</code> lets <code>sqrt(x)</code> compile but does not make the program link without <code>-lm</code>. Relate your answer to the stages of the build.',
         answer='<p>The preprocessor pastes the header into the source. It contains only declarations, such as <code>double sqrt(double);</code>, so the compiler can check the call and emit an instruction that calls a symbol named <code>sqrt</code>; the object file records that symbol as undefined.</p><p>The machine code for <code>sqrt</code> is a definition, and on Linux it lives in the separate math library <code>libm</code>. The linker resolves undefined symbols only from the object files and the libraries it is told to search; the C library is searched by default, the math library is not. Without <code>-lm</code> nothing defines <code>sqrt</code>, so the linker reports "undefined reference". Put <code>-lm</code> after the source or object files, because the linker searches a library only for symbols already known to be missing.</p>'),

    dict(kind='classic', title='Removing The Modulo Bias',
         q='Explain why <code>rand() % n</code> is biased when <code>RAND_MAX + 1</code> is not a multiple of <code>n</code>, using a small example, and write a function that returns an unbiased value from 0 to n - 1.',
         answer='<p>Suppose <code>rand</code> returned 0 to 9 (ten values) and n is 4. The remainders of 0–9 are 0,1,2,3,0,1,2,3,0,1: the results 0 and 1 appear three times, 2 and 3 only twice. The values at the top of the range that do not fill a complete block of n map onto the small remainders. With a real <code>RAND_MAX</code> of two billion and a small n the bias is tiny; for a large n it is not.</p><pre>int uniform(int n)\n{\n    int limit = RAND_MAX - (RAND_MAX % n);\n    int value;\n    do {\n        value = rand();\n    } while (value &gt;= limit);\n    return value % n;\n}</pre><p>Values from <code>limit</code> up are rejected and drawn again, so the accepted range is a whole number of blocks of n and every remainder is equally likely.</p>'),

    dict(kind='classic', title='Choosing The Right Clock',
         q='For each task say which facility to use and why: (a) the CPU time a computation used, (b) the duration of a benchmark that includes waiting for a disk, (c) today\'s date for a report heading. Why is the wall clock a poor choice for (b)?',
         answer='<p>(a) <code>clock()</code>, divided by <code>CLOCKS_PER_SEC</code>: it measures processor time consumed by this program.</p><p>(b) <code>clock_gettime(CLOCK_MONOTONIC, …)</code> (POSIX), or <code>time</code> with <code>difftime</code> if whole seconds are enough. The waiting time counts, so CPU time would understate it.</p><p>(c) <code>time(NULL)</code>, then <code>localtime</code> and <code>strftime</code> into a bounded buffer. Copy the <code>struct tm</code> or use <code>localtime_r</code>, because <code>localtime</code> returns a static buffer that the next call overwrites.</p><p>The wall clock can be adjusted while the program runs, for example when the system synchronizes its time, so an interval measured with it can jump forward or even be negative. A monotonic clock only moves forward.</p>'),
]
