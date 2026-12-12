# Week 35 study questions: Debugging, Testing, and Analysis.
# Output programs compiled with: python -m ziglang cc -std=c17 -Wall -Wextra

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

CODE_REDUCE = r'''#include <stdio.h>
#include <string.h>

/* The "bug": the program fails when an 'x' comes before a 'y'. */
static int fails(const char *s)
{
    const char *x = strchr(s, 'x');
    return x != NULL && strchr(x, 'y') != NULL;
}

int main(void)
{
    char in[] = "abxcdyxef";
    int tests = 0;
    for (size_t i = 0; in[i] != '\0'; ) {
        char trial[sizeof in];
        memcpy(trial, in, i);
        strcpy(trial + i, in + i + 1);      /* drop character i */
        tests++;
        if (fails(trial)) strcpy(in, trial); /* keep the smaller */
        else i++;
    }
    printf("reduced to \"%s\" after %d tests\n", in, tests);
    return 0;
}
'''

CODE_CHECKEQ = r'''#include <stdio.h>

static int run = 0, failed = 0;

#define CHECK_EQ(actual, expected) do {                     \
    int a_ = (actual), e_ = (expected);  run++;             \
    if (a_ != e_) {                                         \
        failed++;                                           \
        printf("FAIL %s was %d, expected %d\n", #actual, a_, e_); \
    }                                                       \
} while (0)
static int max3(int a, int b, int c)
{
    int m = a > b ? a : b;
    return m > c ? m : b;                       /* bug */
}

int main(void)
{
    CHECK_EQ(max3(3, 2, 1), 3);
    CHECK_EQ(max3(1, 2, 3), 3);
    CHECK_EQ(max3(2, 1, 0), 2);
    printf("%d run, %d failed\n", run, failed);
    return failed != 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=35, title='A Test Macro in Action',
         q='What does this program print?',
         code=CODE_35,
         answer='<pre>FAIL: clamp(10, 0, 10) == 9\n4 run, 1 failed</pre><p>The macro stringifies the failing condition with <code>#cond</code>, so the report shows the tested expression as it was written. Wrapping the body in <code>do { ... } while (0)</code> lets <code>CHECK(...);</code> stand safely in front of <code>else</code>. The first, second and fourth checks pass; the third fails because <code>clamp</code> returns 10, not 9.</p>'),
    dict(kind='mc', title='Who Changed This Variable?',
         q='A variable <code>total</code> is correct after initialization but somehow becomes 0 later, and you have no idea which part of the program writes to it. Which GDB tool finds the culprit most directly?',
         options=['A breakpoint on <code>main</code>, followed by <code>next</code> until the value changes.',
                  'A watchpoint, <code>watch total</code>, which stops at the instruction that changes it.',
                  'The <code>backtrace</code> command, which lists every function that used the variable.',
                  'The <code>info locals</code> command, which shows where each local was last written.'],
         ok=1,
         why="B: a watchpoint stops at whatever instruction modifies the variable and shows the old and new values and the call stack, without your knowing where the write happens. Stepping with <code>next</code> works in principle but can take thousands of steps; <code>backtrace</code> shows the current call chain, not history, and <code>info locals</code> shows current values only."),
    dict(kind='mc', title='Optimized Out',
         q='While debugging, GDB keeps printing <code>&lt;optimized out&gt;</code> for variables, and <code>next</code> jumps back and forth between lines. What should you change?',
         options=['Add <code>-Wall -Wextra</code>, so that the compiler keeps all of the variables.',
                  'Run the program under Valgrind, which restores the missing debug information.',
                  'Rebuild with <code>-O0 -g</code>, so the machine code follows the source line by line.',
                  'Use <code>step</code> instead of <code>next</code>, so that GDB follows each variable.'],
         ok=2,
         why="C: the program was built with optimization, which keeps variables in registers or removes them, merges and reorders lines and inlines functions. At <code>-O0</code> with <code>-g</code> each source line maps to its own instructions and each variable has a home in memory. Warnings do not affect code generation, and <code>step</code> differs from <code>next</code> only in entering calls."),
    dict(kind='mc', title='Full Coverage',
         q='A test suite reaches 100% line coverage of a library. What does that prove?',
         options=['That every line ran at least once, not that any result was checked.',
                  'That the library contains no bugs on any input reachable by its callers.',
                  'That every combination of branches in the library has been executed.',
                  'That the tests will fail whenever a later change introduces a bug.'],
         ok=0,
         why="A: coverage records which lines executed, nothing more. A suite that calls every function and asserts nothing reaches 100% and detects no bugs; even good tests can miss input values and branch combinations (C) that line coverage does not count. Low coverage is a definite warning; high coverage is not proof of quality."),
    dict(kind='mc', title='A Gate That Never Closes',
         q='The CI job runs <code>valgrind --leak-check=full ./tests</code>, and the test program prints <code>FAIL</code> lines but always ends with <code>return 0;</code>. A change that leaks memory and breaks two tests is merged with a green build. Why?',
         options=['Valgrind cannot detect leaks in programs built with <code>-g</code>, so it found nothing.',
                  'CI systems ignore output on standard output and look only at standard error.',
                  'Leaks are reported only when the program is built with <code>-fsanitize=address</code>.',
                  'Both tools exited with status 0, and CI judges a step only by its exit status.'],
         ok=3,
         why="D: Valgrind prints its findings but exits successfully unless given <code>--error-exitcode=1</code>, and a test program that always returns 0 is invisible to <code>make</code>, scripts and CI. A test suite must return non-zero when anything failed, and each tool must be configured to fail the step; otherwise the gate is only a report nobody reads."),
    dict(kind='output', title='Reducing a Failing Input',
         q='The function <code>fails</code> stands for a program that crashes on certain inputs. The loop tries removing one character at a time and keeps every removal after which the input still fails. What does the program print?',
         code=CODE_REDUCE,
         answer='<pre>reduced to "xy" after 9 tests</pre><p>Removing <code>a</code>, <code>b</code>, <code>c</code>, <code>d</code>, the second <code>x</code>, <code>e</code> and <code>f</code> keeps the failure, so those removals are kept; removing the first <code>x</code> or the <code>y</code> makes it pass, so the loop moves past them. Seven kept removals and two rejected ones make 9 tests. The two-character result says at once what triggers the bug, which a nine-character (or nine-megabyte) input does not; tools such as creduce automate the same idea, usually halving instead of removing one character at a time.</p>'),
    dict(kind='output', title='A Test That Shows the Values',
         q='What does this program print?',
         code=CODE_CHECKEQ,
         answer='<pre>FAIL max3(1, 2, 3) was 2, expected 3\n3 run, 1 failed</pre><p><code>max3</code> returns <code>b</code> instead of <code>c</code> when <code>c</code> is the largest. The first and third checks happen to pass because the maximum is not the last argument; only the second exposes the bug, which is why tests must cover each position of the answer. <code>#actual</code> turns the tested expression into text, and printing both values shows at once what went wrong. The program also returns 1, so <code>make test</code> or CI would fail.</p>'),
    dict(kind='classic', title='A GDB Session',
         q='<code>report.c</code> builds totals in a global <code>int total</code>, which should never be reset after start-up, but the final report shows 0. Write the GDB commands you would use to find the line that sets it to 0 and to see how the program got there, and say how the program must be built.',
         answer='<pre>gcc -std=c17 -Wall -Wextra -g -O0 report.c -o report\ngdb ./report\n(gdb) break main\n(gdb) run\n(gdb) watch total\n(gdb) continue          # repeat until New value = 0\n(gdb) backtrace\n(gdb) frame 1\n(gdb) info locals</pre><p>Build with <code>-g</code> for source lines and names, and at <code>-O0</code> so that <code>total</code> really lives in memory and lines are not reordered. The watchpoint stops at every write and shows the old and new value; when the new value is 0, <code>backtrace</code> shows the call chain, and <code>frame</code> and <code>info locals</code> let you inspect the callers. A conditional form, <code>watch total if total == 0</code>, skips the uninteresting changes.</p>'),
    dict(kind='classic', title='What to Test',
         q='List the test cases you would write for <code>bool find_max(const int *a, size_t n, int *out)</code>, which stores the largest element in <code>*out</code> and returns <code>false</code> for an empty array. Say why each case is there.',
         answer='<p><b>Empty array</b> (<code>n == 0</code>): returns <code>false</code> and leaves <code>*out</code> untouched; zero elements is where off-by-one errors live.</p><p><b>One element:</b> loops that assume at least two elements break here.</p><p><b>Maximum first, in the middle, and last:</b> each position exercises a different path; a loop that stops one early misses the last.</p><p><b>All negative values:</b> catches an implementation that starts the maximum at 0 instead of <code>a[0]</code>.</p><p><b>Duplicates of the maximum, and <code>INT_MIN</code> or <code>INT_MAX</code>:</b> the boundaries of the type.</p><p>And every bug ever found in the function gets its own regression test, so it cannot return unnoticed.</p>'),
    dict(kind='classic', title='Forcing the Rare Path',
         q='The tests for a chained hash map create it with <code>map_create(1)</code>, a single bucket, and remove keys from the first, middle and last position of a chain. Why are both choices deliberate?',
         answer='<p>With a normal bucket count, collisions happen only by chance, so the chain-walking code in put, get and remove might not run at all in a small test, or run differently on another platform. One bucket puts every key into the same chain, so collision handling is tested on purpose, every time.</p><p>Removing from the head, the middle and the tail of a chain covers three different situations in linked-list code: updating the bucket pointer itself, relinking around a node, and ending the chain. Testing only one position tests only a third of the function. The general lesson: when a code path depends on luck, arrange the input so that it is certain.</p>'),
]
