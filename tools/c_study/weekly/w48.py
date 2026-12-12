# Week 48 study questions: Fuzzing and Security Testing.

QUESTIONS = [
    dict(kind='mc', week=48, title='Fuzzing Without Sanitizers',
         q='A libFuzzer target for a C parser is built with <code>-fsanitize=fuzzer</code> only. It runs for hours and reports nothing, although the parser has a heap overflow in a rarely used branch. Why can that happen?',
         options=[
             'Coverage guidance is switched off unless a sanitizer is also enabled.',
             'Only crashes, hangs and aborts are observed; the overflow ran silently.',
             'A fuzz target that allocates memory is never allowed to find overflows.',
             'The seed corpus must be empty for an overflow to be reported.',
         ], ok=1,
         why='B: a fuzzer only observes crashes, hangs and aborts. Most C memory errors corrupt a neighbor and let the program finish normally. AddressSanitizer and UBSan turn those silent defects into immediate failures, so the fuzzer supplies the inputs and the sanitizer supplies the detection.'),

    dict(kind='mc', week=48, title='What Coverage Guidance Does',
         q='Random bytes almost never get past a parser\'s first check, yet a coverage-guided fuzzer reaches deep into the same parser within minutes. What makes the difference?',
         options=[
             'It reads the parser source and derives a grammar for the format.',
             'It tries every possible input in order, starting from the shortest.',
             'It keeps inputs that reach new branches and mutates them further.',
             'It replays crashing inputs collected from projects with similar formats.',
         ], ok=2,
         why='C: the target is instrumented so the fuzzer sees which branches each input reached. An input that reaches new code is kept in the corpus and mutated; the rest are discarded. Each small step builds on one that worked, so the fuzzer learns the format without being told it. Enumerating all inputs would take forever, and no source is read.'),

    dict(kind='mc', week=48, title='A Target With A Random Mode',
         q='A fuzz target calls <code>srand(time(NULL))</code> and, for each input, picks one of three parsing modes with <code>rand()</code>. What goes wrong?',
         options=[
             'libFuzzer refuses to link a target that calls the C library.',
             'The same input can behave differently, so crashes cannot be replayed.',
             'Coverage cannot be measured inside a function that calls rand.',
             'Every iteration leaks the seed, so the leak checker always fires.',
         ], ok=1,
         why='B: a fuzz target must be deterministic. When libFuzzer writes <code>crash-&lt;hash&gt;</code> and you replay it, a different mode may be chosen and the crash disappears; minimization also depends on reproducing it. Remove time and randomness from the target, or write one target per mode, which is better anyway.'),

    dict(kind='mc', week=48, title='Where To Validate',
         q='A server reads untrusted configuration text from the network. According to the threat-modeling section, where should that data be validated?',
         options=[
             'In every function that uses a value, so that no check is ever missed.',
             'Only in debug builds, since validation slows the release build down.',
             'Nowhere, as long as the server is built with AddressSanitizer.',
             'Once, at the point where the data crosses the trust boundary.',
         ], ok=3,
         why='D: data is validated exactly once, where it enters, and code inside the boundary may then assume it is well-formed. Validating everywhere produces code in which nobody is sure whether a check already happened. Sanitizers detect memory errors in testing; they are not input validation, and release builds face the attacker.'),

    dict(kind='output', week=48, title='The Allocation That Wraps',
         q='The planted defect 3 computes <code>n * sizeof *c-&gt;values</code> from an unchecked <code>atoi</code>. This program does the same arithmetic in 32-bit unsigned types so that the output is the same everywhere. What does it print?',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

int main(void)
{
    const char *inputs[] = { "4", "1073741825", "-1" };
    for (int i = 0; i < 3; i++) {
        uint32_t n = (uint32_t)atoi(inputs[i]);
        uint32_t bytes = n * (uint32_t)sizeof(int32_t);
        printf("values = %-10s n=%lu bytes=%lu\n", inputs[i],
               (unsigned long)n, (unsigned long)bytes);
    }
    return 0;
}''',
         answer='<pre>values = 4          n=4 bytes=16\nvalues = 1073741825 n=1073741825 bytes=4\nvalues = -1         n=4294967295 bytes=4294967292</pre><p>1073741825 times 4 is 2<sup>32</sup> + 4, which wraps to 4: <code>malloc</code> succeeds with a 4-byte block and the loop then writes over a billion elements into it. -1 converts to the largest value, and the product is still enormous. This is week 36\'s integer-overflow-to-heap-overflow chain. The fix bounds <code>n</code> before allocating and uses <code>calloc</code>, which checks the multiplication.</p>'),

    dict(kind='output', week=48, title='atoi Versus A Checked Parse',
         q='The planted defect 1 used <code>atoi</code> for the timeout; the fixed parser uses <code>strtol</code> with a range check. What does this program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>
#include <errno.h>

static int parse_timeout(const char *s, long *out)
{
    char *end;
    errno = 0;
    long v = strtol(s, &end, 10);
    if (end == s || *end != '\0' || errno == ERANGE) return 0;
    if (v < 0 || v > 3600) return 0;
    *out = v;
    return 1;
}

int main(void)
{
    const char *in[] = { "30", "abc", "30x", "-5", "99999" };
    for (int i = 0; i < 5; i++) {
        long v = 0;
        printf("%-6s atoi=%-6d checked=%s\n", in[i], atoi(in[i]),
               parse_timeout(in[i], &v) ? "ok" : "rejected");
    }
    return 0;
}''',
         answer='<pre>30     atoi=30     checked=ok\nabc    atoi=0      checked=rejected\n30x    atoi=30     checked=rejected\n-5     atoi=-5     checked=rejected\n99999  atoi=99999  checked=rejected</pre><p><code>atoi</code> cannot report failure: "abc" becomes 0 and "30x" becomes 30 without any sign of a problem, and it accepts any value that fits. None of these crash, so a fuzzer with sanitizers is blind to them. The checked parse refuses all four bad inputs instead of quietly substituting a default.</p>'),

    dict(kind='output', week=48, title='Reject, Do Not Truncate',
         q='The fixed parser stores the name with <code>snprintf</code> and rejects it when the result does not fit. Here the buffer is only 8 bytes. What does the program print?',
         code=r'''#include <stdio.h>

#define MAX_NAME 8

int main(void)
{
    const char *values[] = { "server", "averylongname", "" };
    for (int i = 0; i < 3; i++) {
        char name[MAX_NAME];
        int n = snprintf(name, sizeof name, "%s", values[i]);
        if (n < 0 || (size_t)n >= sizeof name)
            printf("n=%2d rejected (truncated to \"%s\")\n", n, name);
        else
            printf("n=%2d stored \"%s\"\n", n, name);
    }
    return 0;
}''',
         answer='<pre>n= 6 stored "server"\nn=13 rejected (truncated to "averylo")\nn= 0 stored ""</pre><p><code>snprintf</code> never writes past the buffer and always terminates it, so the long name leaves seven characters and a terminator. Its return value is the length it wanted to write; 13 is not less than 8, so the name did not fit. Silently keeping "averylo" could match a different server, so the parser rejects the line, unlike <code>strcpy</code>, which overflowed.</p>'),

    dict(kind='classic', week=48, title='Write The Fuzz Target',
         q='Write a libFuzzer target for <code>int header_parse(const uint8_t *data, size_t size, Header *out)</code>, which returns 0 on success and allocates <code>out-&gt;fields</code>, released by <code>header_free(Header *)</code>. Give the build command, and name the properties a good target must have.',
         answer='<pre>#include &lt;stdint.h&gt;\n#include &lt;stddef.h&gt;\n#include "header.h"\n\nint LLVMFuzzerTestOneInput(const uint8_t *data, size_t size)\n{\n    if (size &gt; 4096) return 0;          /* keep iterations fast */\n    Header h;\n    if (header_parse(data, size, &amp;h) == 0) {\n        header_free(&amp;h);               /* or the leak checker fires */\n    }\n    return 0;                           /* non-zero is reserved */\n}</pre><pre>clang -g -O1 -fsanitize=fuzzer,address,undefined \\\n      -o fuzz_header fuzz_header.c header.c\n./fuzz_header corpus/ -max_len=4096</pre><p>The target must be <b>deterministic</b> (no time, randomness, network or files), so that a crash replays; <b>fast</b>, thousands of executions per second, so cap the size and avoid I/O; <b>free of carried state</b>, so one input cannot affect the next; and it must <b>free what it allocates</b>. It exercises one entry point, it has no <code>main</code>, and it is built with sanitizers and without <code>NDEBUG</code>, so that assertions count as findings.</p>'),

    dict(kind='classic', week=48, title='What The Fuzzer Cannot See',
         q='After the three fixes the fuzzer runs overnight under ASan and UBSan and finds nothing. Yet a user reports that <code>timeout = abc</code> in the original parser silently gave a timeout of 0. Why could the fuzzer not find that, and how can you make such logic errors findable?',
         answer='<p>A fuzzer observes only crashes, hangs and aborts, and sanitizers add memory and undefined-behavior errors to that list. <code>atoi("abc")</code> returning 0 is none of those: the program runs correctly by the machine\'s rules and produces a wrong answer. Fuzzing finds memory-safety defects, not wrong results.</p><p>To make a logic error findable, turn the invariant into an abort. An assertion such as <code>assert(c-&gt;timeout &gt;= 0 &amp;&amp; c-&gt;timeout &lt;= 3600);</code> in the fuzz build makes out-of-range values a finding, which is why the target is built without <code>NDEBUG</code>. But "abc" becomes 0, which is in range, so the assertion still passes: the real fix is the parser that refuses instead of defaulting (<code>strtol</code> with an end pointer and a range check). Unit tests for known bad inputs cover what neither tool can see.</p>'),

    dict(kind='classic', week=48, title='From Crash File To Regression Test',
         q='libFuzzer has written <code>crash-3f2a1b</code>, a 4000-byte input. Describe the steps from this file to a fix that stays fixed, with the commands, and explain why the saved input is worth more than the fix itself.',
         answer='<p>(1) <b>Reproduce</b>: <code>./fuzz_parser crash-3f2a1b</code> replays that one input and prints the sanitizer report with the stack. (2) <b>Minimize</b>: <code>./fuzz_parser -minimize_crash=1 -runs=100000 crash-3f2a1b</code> removes bytes while the crash persists, typically down to a few dozen, and the defect becomes visible from the input alone (here, <code>name=</code> followed by 48 letters). (3) <b>Fix</b> the cause, for example with a bounded, checked <code>snprintf</code>. (4) <b>Keep</b> the minimized input: copy it to <code>tests/regressions/</code> and replay every file there in CI with <code>for f in tests/regressions/*; do ./fuzz_parser "$f" || exit 1; done</code>.</p><p>The saved input replays in milliseconds on every build and proves the bug stays fixed. A fix can be undone by a later refactoring without anyone noticing; a failing regression test cannot be ignored quietly, and without it the fuzzer would spend hours rediscovering a known bug.</p>'),
]
