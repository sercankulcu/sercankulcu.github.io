QUESTIONS = [
    dict(kind='output', week=10, title='Nested Loops With Break And Continue',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    for (int i = 0; i < 4; i++) {
        if (i == 1) {
            continue;
        }
        for (int j = 0; j < 3; j++) {
            if (j == i) {
                break;
            }
            printf("%d%d ", i, j);
        }
    }
    putchar('\n');

    int k = 0;
    while (k < 6) {
        k++;
        if (k % 2 == 0) {
            continue;
        }
        printf("%d ", k);
    }
    putchar('\n');

    size_t n = 0;
    int runs = 0;
    for (size_t i = 0; i + 1 < n; i++) {
        runs++;
    }
    printf("runs = %d\n", runs);

    int m = 0;
    do {
        m += 3;
    } while (m < 0);
    printf("m = %d\n", m);
    return 0;
}''',
         answer='<pre>20 21 30 31 32 \n1 3 5 \nruns = 0\nm = 3</pre><p>In the nested loop, <code>i == 0</code> breaks out of the inner loop immediately (j is 0), <code>i == 1</code> is skipped by <code>continue</code>, and <code>i == 2</code> and <code>i == 3</code> print j from 0 up to just before <code>j == i</code>. In the <code>while</code> loop the increment comes before <code>continue</code>, so only odd values are printed. With <code>n == 0</code> the test <code>i + 1 &lt; n</code> is false at once, so the half-open style handles the empty case; <code>i &lt; n - 1</code> would wrap. The <code>do-while</code> body runs once even though its condition is false from the start.</p>'),

    dict(kind='classic', week=10, title='Loop Invariants And Off-By-One',
         q='State what a loop invariant is. Use one to explain why a "find the maximum" loop starts with <code>maximum = values[0]</code> and <code>i = 1</code>, and why that code is wrong for an empty array. Then explain why the half-open range <code>[0, n)</code> is the preferred way to write a counting loop.',
         answer='<p>An invariant is a statement that is true before the loop starts, true after every iteration, and therefore true when it ends. For the maximum loop it is: <em>maximum is the largest of values[0..i-1]</em>. Initializing <code>maximum</code> with <code>values[0]</code> makes it true for the one-element range before the first iteration, which is why the loop starts at index 1; the body keeps it true, and when the loop ends with <code>i == n</code> the invariant says <code>maximum</code> is the largest of the whole array. The invariant also exposes the edge case: it assumes <code>values[0]</code> exists, so for <code>n == 0</code> the code reads a nonexistent element and needs a guard before the loop.</p><p>In <code>for (size_t i = 0; i &lt; n; i++)</code> the iteration count is visible as <code>n</code>, an empty range needs no special case (the test is false at once), and adjacent ranges <code>[0, k)</code> and <code>[k, n)</code> join with no gap or overlap. The closed form <code>i &lt;= n - 1</code> needs arithmetic, and for <code>n == 0</code> on an unsigned type <code>n - 1</code> wraps to a huge value. When a loop is wrong by one, check the first element, the last element, and the zero-element case.</p>'),

    dict(kind='mc', title='The Loop That Always Runs Once',
         q='Which loop form is guaranteed to execute its body at least once, and is therefore the natural shape for "ask, then check the answer"?',
         options=['<code>while</code>, because the body comes right after the test',
                  '<code>for</code>, because its initialization clause always runs',
                  '<code>do-while</code>, because the test comes after the body',
                  'None of them; any C loop may skip its body entirely'],
         ok=2,
         why='C: a <code>do-while</code> runs the body first and tests the condition afterwards (and needs a semicolon after <code>while (condition)</code>). <code>while</code> and <code>for</code> test first, so a false condition means zero iterations. The <code>for</code> initialization does always run, but that is not the body.'),

    dict(kind='mc', title='continue In A while Loop',
         q='<code>values</code> holds { 3, -1, 4 } and <code>n</code> is 3. What happens?',
         code=r'''size_t i = 0;
int total = 0;
while (i < n) {
    if (values[i] < 0) {
        continue;
    }
    total += values[i];
    i++;
}''',
         options=['It adds 3 and 4, skips -1, and ends with total 7',
                  'It loops forever once it reaches -1, since i stops growing',
                  'It skips -1 and the element after it, ending with total 3',
                  'It does not compile, because continue needs a for loop'],
         ok=1,
         why='B: <code>continue</code> jumps to the next test, past the rest of the body. In a <code>while</code> loop the increment is part of that body, so when <code>values[1]</code> is negative <code>i</code> stays 1 and the same element is tested forever. In a <code>for</code> loop the update clause still runs on <code>continue</code>, which is a strong reason to use <code>for</code> whenever there is a counter.'),

    dict(kind='mc', title='Visiting Adjacent Pairs Safely',
         q='The body uses <code>values[i]</code> and <code>values[i + 1]</code>. <code>n</code> is a <code>size_t</code> and may be 0. Which loop header is correct for every <code>n</code>?',
         options=['<code>for (size_t i = 0; i &lt; n - 1; i++)</code>',
                  '<code>for (size_t i = 0; i + 1 &lt; n; i++)</code>',
                  '<code>for (size_t i = 1; i &lt;= n - 1; i++)</code>',
                  '<code>for (size_t i = 0; i &lt;= n; i++)</code>'],
         ok=1,
         why='B: <code>i + 1 &lt; n</code> keeps both indices inside [0, n) and is simply false when <code>n</code> is 0 or 1. With <code>n == 0</code>, <code>n - 1</code> on an unsigned type wraps to a huge value, so the first and third headers run far past the array. The fourth reads past the end even for a non-empty array, since <code>i == n</code> is not a valid index.'),

    dict(kind='mc', title='Leaving Two Loops At Once',
         q='A nested loop searches a grid and should stop completely when it finds the target. What is usually the cleanest way to leave both loops?',
         options=['Write <code>break</code> twice in a row inside the inner loop',
                  'Move the loops into a function and <code>return</code> when found',
                  'Use <code>continue</code>, which leaves all enclosing loops',
                  'Set the inner counter past its limit so both loops end'],
         ok=1,
         why='B: <code>return</code> leaves every level at once, and giving the search a name (such as <code>contains</code>) usually improves the code anyway. <code>break</code> leaves only the innermost loop, and the second <code>break</code> would never be reached. <code>continue</code> only starts the next iteration of the innermost loop. Changing the inner counter ends only the inner loop. A flag or a <code>goto</code> to a label after the loops also work, but are harder to read.'),

    dict(kind='output', title='Where The Sieve Crosses Out',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdbool.h>
#define LIMIT 30
int main(void)
{
    bool is_prime[LIMIT + 1];
    for (size_t i = 0; i <= LIMIT; i++) {
        is_prime[i] = i >= 2;
    }
    for (size_t p = 2; p * p <= LIMIT; p++) {
        if (!is_prime[p]) {
            continue;
        }
        printf("p=%zu ", p);
        for (size_t m = p * p; m <= LIMIT; m += p) {
            is_prime[m] = false;
        }
    }
    putchar('\n');
    for (size_t i = 0; i <= LIMIT; i++) {
        if (is_prime[i]) printf("%zu ", i);
    }
    putchar('\n');
    return 0;
}''',
         answer='<pre>p=2 p=3 p=5 \n2 3 5 7 11 13 17 19 23 29 </pre><p>The outer loop runs while <code>p * p &lt;= 30</code>, that is for p from 2 to 5. p = 4 was already crossed out by 2, so <code>continue</code> skips it and only 2, 3 and 5 do any crossing out. After p = 5 the next candidate, 6, has 36 &gt; 30, so every composite up to 30 already has a factor that was processed: the sieve is complete. Each inner loop starts at p * p because smaller multiples of p have a smaller factor and were crossed out earlier.</p>'),

    dict(kind='output', title='A Sentinel Search And A do-while',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static size_t find(const int v[], size_t n, int target)
{
    for (size_t i = 0; i < n; i++) {
        if (v[i] == target) {
            return i;
        }
    }
    return n;
}

int main(void)
{
    const int data[] = { 4, 8, 15, 16, 23, 42 };
    printf("%zu %zu %zu\n", find(data, 6, 15),
           find(data, 6, 99), find(data, 0, 4));
    int x = 100, steps = 0;
    do {
        x /= 3;
        steps++;
    } while (x != 0);
    printf("steps=%d\n", steps);
    return 0;
}''',
         answer='<pre>2 6 0\nsteps=5</pre><p><code>find</code> returns the index of the first match, or <code>n</code> for "not found": n is outside the half-open range [0, n), so it can never be confused with a real index. 15 is at index 2, 99 is missing so the result is 6, and an empty array returns 0, which is its <code>n</code>. The <code>do-while</code> body runs before its test, and here it repeats until x reaches 0: x goes 33, 11, 3, 1, 0, five steps.</p>'),

    dict(kind='classic', title='Termination And A Floating-Point Counter',
         q='An invariant shows that a loop computes the right result if it stops. What else must be shown, and how? Then explain why this loop may never terminate, and rewrite it.',
         code=r'''for (double x = 0.0; x != 1.0; x += 0.1) {
    printf("%.1f\n", x);
}''',
         answer='<p>Termination is a separate obligation. Name a quantity that strictly decreases on every iteration and cannot go below a bound. In <code>for (size_t i = 0; i &lt; n; i++)</code> it is <code>n - i</code>; in a loop reading input it is the number of remaining characters. If you cannot name such a quantity, you have not shown that the loop ends.</p><p>Here the quantity would be the distance from <code>x</code> to 1.0, but 0.1 has no exact binary representation, so after ten additions <code>x</code> is very close to 1.0 without being equal to it. The test <code>x != 1.0</code> stays true, <code>x</code> walks past 1.0, and the loop runs forever. Count with an integer and compute the floating-point value from it:</p><pre>for (int i = 0; i &lt; 10; i++) {\n    double x = i / 10.0;\n    printf("%.1f\\n", x);\n}</pre><p>Now <code>10 - i</code> decreases by one each time and the loop clearly runs exactly ten times.</p>'),

    dict(kind='classic', title='Is goto Forbidden?',
         q='Is <code>goto</code> forbidden in professional C? Describe the two uses that survive in modern code, and show the shape of the more important one.',
         answer='<p>No. Using <code>goto</code> as general control flow is obsolete now that C has <code>if</code>, loops and functions, but two patterns are standard practice.</p><p>The first is leaving nested loops: <code>break</code> leaves only one level, and a <code>goto</code> to a label just after the loops leaves all of them. Extracting a function and using <code>return</code> is usually cleaner, so this use is acceptable rather than preferred.</p><p>The second, and far more important, is unwinding resources on an error path. C has no destructors, so a function that acquires several resources must release the ones it already holds when a later step fails:</p><pre>FILE *in = fopen(path, "r");\nif (in == NULL) {\n    goto fail;\n}\nchar *buf = malloc(size);\nif (buf == NULL) {\n    goto close_in;\n}\n/* ... work ... */\nclose_in:\n    fclose(in);\nfail:\n    return NULL;</pre><p>Each failure jumps to the label that releases exactly what has been acquired so far, and the cleanup code is written once. This idiom is everywhere in the Linux kernel and in serious C libraries; week 27 builds it properly.</p>'),
]
