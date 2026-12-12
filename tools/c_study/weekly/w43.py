# Week 43 study questions: Working in an Existing Codebase.

QUESTIONS = [
    dict(kind='mc', week=43, title='Exit Code 125 In Bisect',
         q='You run <code>git bisect run ./check.sh</code>. For one commit in the middle of the range the project does not even compile, and the script exits with status 125. What does git do with that commit?',
         options=[
             'It records the commit as bad and searches the older half.',
             'It skips the commit as untestable and tests a neighboring one.',
             'It stops the bisection and reports the build failure to you.',
             'It records the commit as good and searches the newer half.',
         ], ok=1,
         why='B: exit code 125 tells <code>git bisect run</code> that the commit cannot be tested, so it is skipped rather than judged. Without it, a commit that fails to build is blamed and the search converges on the wrong change.'),

    dict(kind='mc', week=43, title='Text Search Or Language Server',
         q='You want every real reference to a variable named <code>count</code> in a 200,000-line C project. <code>grep -rn count</code> returns four hundred lines. Which tool gives the short, exact list, and why?',
         options=[
             'grep with -w, because whole words exclude comments and strings.',
             'ctags, because its index lists every place a symbol is used.',
             'clangd, because it resolves names through macros and scopes.',
             'git blame, because it shows who last touched each matching line.',
         ], ok=2,
         why='C: a language server such as clangd parses the code with the real compile flags (from <code>compile_commands.json</code>), so it knows which <code>count</code> you mean and finds every reference and no others. <code>grep -w</code> still matches comments, strings and other variables with the same name; ctags finds definitions, not uses; <code>git blame</code> answers a different question.'),

    dict(kind='mc', week=43, title='How Many Builds Does Bisect Need',
         q='A feature worked in v2.1 and fails in v2.4, with about 400 commits in between. Roughly how many builds does <code>git bisect</code> need to name the first bad commit, if every commit builds?',
         options=[
             'About 9, because each test halves the remaining range.',
             'About 20, because each commit is tested twice to be sure.',
             'About 200, because on average half the commits are tested.',
             'About 400, because every commit in the range is tested once.',
         ], ok=0,
         why='A: bisection is binary search over history. Each good or bad verdict halves the candidates, so 400 commits need about log2(400), which is just under 9 tests. That is the whole reason it beats reading diffs: nine builds instead of four hundred reviews.'),

    dict(kind='mc', week=43, title='The Redundant-Looking Check',
         q='While fixing a bug you find <code>if (len == 0) return NULL;</code> at the top of a function. Every caller you read already checks <code>len</code>, so the guard looks redundant. What should you do first?',
         options=[
             'Delete it in the same commit, since dead code hides the real logic.',
             'Run git log -S on the line to find the commit that added it and why.',
             'Turn it into an assert, which documents it and costs nothing at run time.',
             'Leave it, but add a comment saying that it is probably unnecessary.',
         ], ok=1,
         why='B: this is Chesterton\'s fence. A one-line guard often has a commit message naming the bug it fixed, and <code>git log -S</code> finds that commit. Deleting it or turning it into an assert (which vanishes under <code>NDEBUG</code>) removes the protection before you know why it is there, and an unrelated cleanup does not belong in a bug-fix commit anyway.'),

    dict(kind='output', week=43, title='Bisection By Hand',
         q='This program performs the search that <code>git bisect</code> does. Commit 0 is known good, commit 15 is known bad, and the bug was introduced in commit 11. What does it print?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

static bool is_bad(int commit) { return commit >= 11; }

int main(void)
{
    int good = 0, bad = 15, steps = 0;
    while (bad - good > 1) {
        int mid = good + (bad - good) / 2;
        bool b = is_bad(mid);
        printf("test %d: %s\n", mid, b ? "bad" : "good");
        if (b) bad = mid; else good = mid;
        steps++;
    }
    printf("first bad commit %d after %d tests\n", bad, steps);
    return 0;
}''',
         answer='<pre>test 7: good\ntest 11: bad\ntest 9: good\ntest 10: good\nfirst bad commit 11 after 4 tests</pre><p>The range between the last good and the first bad commit halves on every test: 15, 8, 4, 2 and finally 1 candidate. Four tests are enough for fifteen commits, and the count grows only with the logarithm of the range. The search ends when good and bad are neighbors, and the bad one is the commit that introduced the bug.</p>'),

    dict(kind='output', week=43, title='The Bound That Looked Like A Cleanup',
         q='The regression in the worked example changed the loop bound in <code>maximum</code> from <code>i &lt; n</code> to <code>i &lt;= n</code>. This program only counts the iterations, without touching an array. What does it print for <code>n = 3</code>?',
         code=r'''#include <stdio.h>

int main(void)
{
    const size_t n = 3;
    size_t iters = 0, last = 0;
    for (size_t i = 1; i < n; i++) { iters++; last = i; }
    printf("i <  n: %zu iterations, last index %zu\n", iters, last);
    iters = 0;
    for (size_t i = 1; i <= n; i++) { iters++; last = i; }
    printf("i <= n: %zu iterations, last index %zu\n", iters, last);
    return 0;
}''',
         answer='<pre>i &lt;  n: 2 iterations, last index 2\ni &lt;= n: 3 iterations, last index 3</pre><p>An array of three elements has indices 0, 1 and 2. The changed bound makes one extra iteration that reads <code>v[3]</code>, one element past the end. The visible output of <code>maximum</code> is often still right, because the int beyond the array happens to be small, which is why the bisect script needs AddressSanitizer to catch the commit.</p>'),

    dict(kind='output', week=43, title='Why grep Returns Too Much',
         q='This program counts the lines that a plain text search for <code>count</code> would hit, and the hits that are whole words. What does it print?',
         code=r'''#include <stdio.h>
#include <string.h>
#include <ctype.h>
static int is_w(char c)
{
    return isalnum((unsigned char)c) || c == '_';
}

int main(void)
{
    const char *lines[] = { "size_t count = 0;", "account_open(&a);",
                            "/* count the records */", "counter++;",
                            "return count;" };
    int text = 0, word = 0;
    for (int i = 0; i < 5; i++) {
        const char *s = lines[i], *p = s;
        while ((p = strstr(p, "count")) != NULL) {
            text++;
            if ((p == s || !is_w(p[-1])) && !is_w(p[5])) word++;
            p += 5;
        }
    }
    printf("text matches: %d, whole-word matches: %d\n", text, word);
    return 0;
}''',
         answer='<pre>text matches: 5, whole-word matches: 3</pre><p>The plain search also hits <code>account_open</code> and <code>counter</code>. A word-boundary search (<code>grep -rn "\\bcount\\b"</code>) removes those two but still counts the word inside the comment. Only a language server, which knows what the compiler sees, separates the variable from the comment, a string, or another variable with the same name in a different scope.</p>'),

    dict(kind='classic', week=43, title='Four Things Before Changing A Function',
         q='Before modifying an unfamiliar function you should establish four things that are rarely written down. Name them, say how you find each one, and explain why you read three call sites rather than one.',
         answer='<p>(1) <b>Preconditions</b>, what must be true on entry: read the call sites and see what they all check before the call. (2) <b>Postconditions</b>, what callers rely on: see what they do with the result without checking it. (3) <b>Ownership</b>, who frees what: follow one allocation from creation to <code>free</code>. (4) <b>Error convention</b>, how failure travels: look at the return type and at what the callers test.</p><p>One call site shows what is possible; three show what is normal. A precondition such as <code>n &gt; 0</code> appears as a check every caller performs first, and three samples tell a real invariant from one caller\'s local habit.</p>'),

    dict(kind='classic', week=43, title='A Bisect Script That Passes The Bad Commit',
         q='The first <code>check.sh</code> in the worked example built the program and ran <code>./stats 1 2 3 | grep -q "count 3 mean 2.00 max 3"</code>. Bisecting with it often fails to find the off-by-one commit. Why, and how do you fix the script?',
         code=r'''#!/bin/sh
gcc -std=c17 -Wall -Wextra -o stats stats.c 2>/dev/null || exit 125
./stats 1 2 3 | grep -q "count 3 mean 2.00 max 3"''',
         answer='<p>The defect reads one element past the end of the array. Without instrumentation that read usually returns a small value, so <code>maximum</code> still prints 3 and the check reports the commit as good. A bisect script is only as good as its test: if the test cannot see the defect, git converges on the wrong commit or on none.</p><p>Build with <code>-g -fsanitize=address</code> and fail when the sanitizer reports anything, in addition to checking the output:</p><pre>gcc -std=c17 -Wall -Wextra -g -fsanitize=address -o stats stats.c \\\n    2&gt;/dev/null || exit 125\n./stats 1 2 3 2&gt;&amp;1 | grep -q "count 3 mean 2.00 max 3" || exit 1\n./stats 1 2 3 2&gt;&amp;1 | grep -q "AddressSanitizer" &amp;&amp; exit 1\nexit 0</pre><p>Now the check fails on the memory error itself, even when the visible answer happens to be right. Keep <code>exit 125</code> for commits that do not build.</p>'),

    dict(kind='classic', week=43, title='One Character, Four Temptations',
         q='The fix for the regression is one character: <code>i &lt;= n</code> back to <code>i &lt; n</code>. While there you notice that <code>atoi</code> should be <code>strtol</code>, the precondition is undocumented, an allocation failure is silent, and the comments are noise. What goes into this commit, what goes elsewhere, and what should its message say?',
         answer='<p>The commit contains the one-character fix and a regression test (here, the sanitizer build in <code>check.sh</code>), nothing else. The four other improvements are real, but each goes into a separate commit on a separate branch with its own review.</p><p>The reasons are practical: a small change is actually reviewed, it bisects and reverts cleanly, and it can be backported to a release branch today. Mixing in a cleanup delays the fix, hides it in a larger diff, and means a revert removes the good with the bad.</p><p>The message explains why, not what: which commit introduced the bug and how (<code>i &lt;= n</code> reads one element past the end), why it was not noticed (the wrong value was usually plausible), what the fix restores (the half-open bound), and what prevents a recurrence (the sanitizer check).</p>'),
]
