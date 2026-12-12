# Week 34 study questions: Performance and Memory Layout.
# Output programs compiled with: python -m ziglang cc -std=c17 -Wall -Wextra

CODE_LINES = r'''#include <stdio.h>

#define ROWS 4
#define COLS 16
#define LINE 64           /* bytes per cache line */
#define ELEM 4            /* bytes per element */
static int fetches = 0;
static long last = -1;    /* the one line this "cache" holds */
static void touch(int r, int c)
{
    long line = (long)(r * COLS + c) * ELEM / LINE;
    if (line != last) { fetches++; last = line; }
}

int main(void)
{
    for (int r = 0; r < ROWS; r++)
        for (int c = 0; c < COLS; c++) touch(r, c);
    printf("row-outer:    %d fetches\n", fetches);
    fetches = 0;  last = -1;
    for (int c = 0; c < COLS; c++)
        for (int r = 0; r < ROWS; r++) touch(r, c);
    printf("column-outer: %d fetches\n", fetches);
    return 0;
}
'''

CODE_AMDAHL = r'''#include <stdio.h>

/* overall speed-up when a fraction `part` of the run time
   is made `speedup` times faster */
static double amdahl(double part, double speedup)
{
    return 1.0 / ((1.0 - part) + part / speedup);
}

int main(void)
{
    printf("%.2f\n", amdahl(0.05, 2.0));
    printf("%.2f\n", amdahl(0.80, 2.0));
    printf("%.2f\n", amdahl(0.80, 4.0));
    printf("%.2f\n", amdahl(0.80, 1e9));
    return 0;
}
'''

CODE_MINIMUM = r'''#include <stdio.h>

int main(void)
{
    /* five timings of the same function, in milliseconds */
    double t[] = { 131.0, 118.0, 122.0, 240.0, 119.0 };
    double min = t[0], sum = 0.0;
    for (int i = 0; i < 5; i++) {
        sum += t[i];
        if (t[i] < min) min = t[i];
    }
    printf("mean %.1f ms\n", sum / 5);
    printf("min  %.1f ms\n", min);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=34, title='Loop Order and Cache Lines',
         q='A program sums every element of a large <code>int m[ROWS][COLS]</code> twice, once with the row index in the outer loop and once with the column index in the outer loop. Both give the same sum. Which statement is correct?',
         options=['The two loops cost the same, because the number of additions and the big-O are identical.',
                  'The column-outer loop is faster, because the compiler turns it into a vectorized loop.',
                  'The row-outer loop is faster, because it reads memory sequentially and reuses each cache line.',
                  'The row-outer loop is faster, because it executes fewer additions than the other loop.'],
         ok=2,
         why='C: C stores arrays row by row, and the hardware fetches whole cache lines of about 64 bytes. The row-outer loop uses every int of each fetched line and lets the prefetcher help; the column-outer loop jumps a whole row at each step. The operation count is the same, but the number of cache misses is not.'),
    dict(kind='mc', title='Which Build to Benchmark',
         q='A student times two versions of a function in the default debug build (<code>-O0 -g</code>) and finds version B 30% faster. What is the problem with this result?',
         options=['None; the relative difference between two versions is the same at every level.',
                  'The <code>-g</code> flag adds timing code that slows down whichever version runs first.',
                  'It measures unoptimized code, whose bottlenecks differ from those of the <code>-O2</code> build.',
                  'Debug builds are faster than release builds, so the gain will be larger at <code>-O2</code>.'],
         ok=2,
         why="C: at <code>-O0</code> every variable lives in memory and nothing is inlined or vectorized, so the code is typically three to ten times slower and spends its time in different places. A change that helps there may vanish or reverse at <code>-O2</code>. <code>-g</code> adds debugging information only and does not change the generated instructions; benchmarks belong in the release configuration."),
    dict(kind='mc', title='A Loop That Takes No Time',
         q='A benchmark sums a large array in a timed loop, but the sum is never used afterwards. At <code>-O2</code> it reports 0.0000 s. What is the most likely explanation?',
         options=['The loop was vectorized, which makes it too fast to be measured.',
                  'The result was unused, so the compiler deleted the whole loop.',
                  'The clock was adjusted by the system while the loop was running.',
                  'The array fitted in L1 cache, so no memory access took any time.'],
         ok=1,
         why="B: the optimizer may remove any computation whose result has no observable effect. Printing the sum, or storing it in a <code>volatile</code> variable, keeps the work. Vectorization and a warm cache make a loop faster, not free; and a monotonic clock is not adjusted, which is why benchmarks use <code>CLOCK_MONOTONIC</code>."),
    dict(kind='mc', title='Reading perf stat',
         q='<code>perf stat</code> on a slow program shows very few instructions per cycle and a high cache-miss rate. What kind of problem does that indicate, and what is a sensible next step?',
         options=['A memory problem: look at data layout and access order in the hottest code.',
                  'A computation problem: replace the arithmetic with cheaper operations.',
                  'A compiler problem: rebuild everything at <code>-O3 -march=native</code>.',
                  'A disk problem: move the input files to a faster solid-state drive.'],
         ok=0,
         why="A: few instructions per cycle means the processor spends most cycles waiting, and the cache-miss count says what it waits for: memory. The fix is locality: loop order, structure of arrays, fewer pointer chases, found with <code>perf record</code>. Cheaper arithmetic does not help a program that is not limited by arithmetic, and <code>-march=native</code> produces binaries that may not run on other CPUs."),
    dict(kind='output', title='Counting Line Fetches',
         q='This program models a tiny cache that holds a single 64-byte line, and counts how many lines must be fetched when a 4 x 16 matrix of 4-byte elements is walked in two orders. What does it print?',
         code=CODE_LINES,
         answer='<pre>row-outer:    4 fetches\ncolumn-outer: 64 fetches</pre><p>A row is 16 elements of 4 bytes, exactly one 64-byte line. Walking row by row uses each fetched line 16 times, so 64 accesses need only 4 fetches. Walking column by column jumps a whole row at every step, so each access lands in a different line from the previous one: 64 fetches for the same 64 additions. A real cache holds more than one line, but on a large matrix the rows no longer fit, and the effect is the same.</p>'),
    dict(kind='output', title="Amdahl's Law",
         q='What does this program print?',
         code=CODE_AMDAHL,
         answer='<pre>1.03\n1.67\n2.50\n5.00</pre><p>Making 5% of the run time twice as fast saves only 2.5% overall. When 80% is sped up, the untouched 20% quickly dominates: even making that 80% essentially free (the last line) can never give more than 1 / 0.2 = 5 times. This is why the profiler\'s top entry is where optimization effort belongs.</p>'),
    dict(kind='output', title='Mean or Minimum?',
         q='What does this program print?',
         code=CODE_MINIMUM,
         answer='<pre>mean 146.0 ms\nmin  118.0 ms</pre><p>The sum is 730, so the mean is 146.0, pulled up by one run of 240 ms that was disturbed by other activity on the machine. Noise can only make a run slower, never faster than the code allows, so the minimum (118 ms) is the run closest to the true cost and is much more stable between repetitions. That is why measurements are repeated and the minimum is reported.</p>'),
    dict(kind='classic', title='From Records to Columns',
         q='A loop sums one field of two million records: <code>typedef struct { int id; char name[32]; double score; } Record;</code> and <code>for (i...) total += r[i].score;</code>. Explain why it wastes memory bandwidth, show the structure-of-arrays version, and say when the change is worth making.',
         answer='<p>Each record is about 48 bytes, but the loop needs only the 8-byte <code>score</code>. Every 64-byte line fetched brings little more than one score and about 40 bytes the loop never reads.</p><pre>typedef struct {\n    int    *id;\n    char  (*name)[32];\n    double *score;\n} Columns;\n\nfor (size_t i = 0; i &lt; n; i++) total += c.score[i];</pre><p>Now the scores are contiguous, so every line carries eight of them and the loop is sequential over exactly the data it uses; typical gains are two to four times. The layout is harder to read and maintain (one record is spread over several arrays), so it is worth it only for a hot loop that reads a few fields of many large records, as shown by a profiler.</p>'),
    dict(kind='classic', title='Correct at -O0, Wrong at -O2',
         q='A program gives the right answers in the debug build and wrong answers in the release build at <code>-O2</code>. A colleague says it must be a compiler bug. What is the much more likely cause, and how would you find it?',
         answer='<p>Far more likely, the program contains undefined behaviour: a signed overflow, a strict-aliasing violation, an out-of-bounds access or an uninitialized read. The optimizer is entitled to assume none of these happens and reasons from that assumption, for example removing an overflow check it can prove is "impossible". At <code>-O0</code> the code happens to do the obvious thing, so the bug stays hidden.</p><p>To find it: build with <code>-fsanitize=address,undefined</code> and run the failing case, turn on more warnings (<code>-Wall -Wextra</code>, perhaps <code>-fanalyzer</code>), and if needed compare <code>-O1</code> with <code>-O2</code> or reduce the failing input until the faulty line is obvious. Real compiler bugs exist but are rare; the language rules are the usual explanation.</p>'),
    dict(kind='classic', title='What to Look For in the Assembly',
         q='You compile a file with <code>gcc -O2 -S</code> to check whether the compiler did what you hoped with a small helper function and a summing loop. Name four things you can look for in the output and what each one tells you.',
         answer='<p>1. <b>No <code>call</code> to the helper:</b> it was inlined, so the call overhead is gone and the optimizer can see through it.</p><p>2. <b>A constant <code>mov</code> where you wrote arithmetic:</b> the value was computed at compile time.</p><p>3. <b>Packed instructions</b> such as <code>addpd</code>, <code>addps</code> or <code>vpaddd</code>: the loop was vectorized and handles several elements per instruction.</p><p>4. <b>The loop body repeated several times:</b> the loop was unrolled.</p><p>Comparing with the <code>-O0</code> output, where every variable is loaded and stored around each operation, shows how much the optimizer changed. Compiler Explorer shows source and assembly side by side, which makes the correspondence easy to see.</p>'),
]
