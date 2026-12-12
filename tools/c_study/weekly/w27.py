# Study questions for "Programming with C", week 27.
# The first entries are copied unchanged from part2.py.

QUESTIONS = [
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

    dict(kind='mc', title='Testing errno Alone',
         q='What is wrong with this check?',
         code=r'''errno = 0;
FILE *f = fopen(path, "r");
if (errno != 0) {
    perror(path);
    return false;
}''',
         options=['Nothing; clearing errno first makes the test completely reliable',
                  'errno may be set even when fopen succeeds; test f == NULL first',
                  'perror clears errno, so the message would always say "Success"',
                  'fopen never sets errno, so the test can never become true here'],
         ok=1,
         why='B: <code>errno</code> is meaningful only after a function has reported failure through its return value. A successful call may still leave a non-zero value in it (for example from an internal attempt that failed and was retried), so this code can reject a file that opened fine and leak the stream. Test <code>f == NULL</code>, and only then read <code>errno</code>. <code>fopen</code> does set errno on failure on POSIX systems, and perror does not clear it.'),

    dict(kind='mc', title='When To Save errno',
         q='Why does the code below copy <code>errno</code> into <code>saved</code> before doing anything else?',
         code=r'''if (fopen(path, "r") == NULL) {
    int saved = errno;
    fprintf(stderr, "opening %s: %s\n", path, strerror(saved));
    return saved;
}''',
         options=['Because reading errno twice in a row is undefined behavior',
                  'Because strerror only accepts a local variable as its argument',
                  'Because any later library call, even fprintf, may overwrite it',
                  'Because errno is reset to 0 automatically when the if begins'],
         ok=2,
         why='C: <code>errno</code> is a single shared location, and every library call is allowed to change it, including the <code>fprintf</code> that reports the problem. By the time the code returns, errno could describe something unrelated. Copying it immediately preserves the cause. Reading errno is harmless, strerror takes any int, and nothing resets errno automatically.'),

    dict(kind='mc', title='What static_assert Checks',
         q='Which statement about <code>static_assert(sizeof(Record) == 48, "Record layout changed");</code> is true?',
         options=['It is checked when the program starts, before main is called',
                  'It is checked at compile time and cannot be turned off by NDEBUG',
                  'It is removed from release builds, exactly like an ordinary assert',
                  'It checks the condition at run time each time a Record is created'],
         ok=1,
         why='B: <code>static_assert</code> is evaluated by the compiler; if the constant expression is false, compilation fails with the message. It costs nothing at run time and <code>NDEBUG</code> does not affect it, which makes it the right tool for assumptions about sizes, alignments and enumeration counts. Before C23 the keyword is <code>_Static_assert</code>, and <code>&lt;assert.h&gt;</code> provides the name static_assert.'),

    dict(kind='output', title='One Status, Untouched Output',
         q='The parser follows a module error contract: it returns a status, and on failure it does not write its output parameter. What does this program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>
typedef enum { ST_OK = 0, ST_BAD_FORMAT, ST_RANGE } Status;
static const char *const NAMES[] = { "ok", "bad format", "range" };

static Status parse_percent(const char *t, int *out)
{
    char *end;
    long v = strtol(t, &end, 10);
    if (end == t || *end != '\0') return ST_BAD_FORMAT;
    if (v < 0 || v > 100) return ST_RANGE;
    *out = (int)v;
    return ST_OK;
}

int main(void)
{
    const char *in[] = { "42", "", "4x", "250", "100" };
    for (int i = 0; i < 5; i++) {
        int v = -1;
        Status s = parse_percent(in[i], &v);
        printf("[%s] %s v=%d\n", in[i], NAMES[s], v);
    }
    return 0;
}
''',
         answer='<pre>[42] ok v=42\n[] bad format v=-1\n[4x] bad format v=-1\n[250] range v=-1\n[100] ok v=100\n</pre><p>Success is 0, and every failure has its own named value, so a caller can write <code>if (s != ST_OK)</code> and still tell the causes apart. The empty string and "4x" fail the format test; 250 converts but fails the range test. Because <code>*out</code> is written only on the success path, <code>v</code> keeps its -1 in every failing case, so a caller cannot mistake a half-finished result for a value.</p>'),

    dict(kind='output', title='A Stale errno',
         q='What does this program print? (The long digit strings are outside the range of <code>long</code> on every platform.)',
         code=r'''#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>

int main(void)
{
    long v;

    errno = 0;
    v = strtol("99999999999999999999", NULL, 10);
    printf("%d %d\n", errno == ERANGE, v == LONG_MAX);
    v = strtol("5", NULL, 10);
    printf("%ld %d\n", v, errno == ERANGE);
    errno = 0;
    v = strtol("-99999999999999999999", NULL, 10);
    printf("%d %d\n", errno == ERANGE, v == LONG_MIN);
    errno = 0;
    v = strtol("5", NULL, 10);
    printf("%ld %d\n", v, errno == ERANGE);
    return 0;
}
''',
         answer='<pre>1 1\n5 1\n1 1\n5 0\n</pre><p>An overflowing conversion returns <code>LONG_MAX</code> (or <code>LONG_MIN</code> for a negative number) and sets <code>errno</code> to ERANGE. The second call succeeds, but nothing clears errno, so the old ERANGE is still there and a check would wrongly report an overflow for "5". Clearing errno immediately before the call, as in the last block, gives the right answer.</p>'),

    dict(kind='output', title='Work Inside assert',
         q='This file defines <code>NDEBUG</code> before including <code>&lt;assert.h&gt;</code>, as a release build does with <code>-DNDEBUG</code>. What does it print?',
         code=r'''#define NDEBUG
#include <assert.h>
#include <stdio.h>

static int pushes = 0;

static int push(int value)
{
    pushes++;
    return value >= 0;
}

int main(void)
{
    assert(push(1));             /* wrong: work inside assert */
    int ok = push(2);            /* right: work outside */
    assert(ok);
    assert(1 + 1 == 3);          /* would abort in a debug build */
    printf("pushes = %d, ok = %d\n", pushes, ok);
    return 0;
}
''',
         answer='<pre>pushes = 1, ok = 1\n</pre><p>With <code>NDEBUG</code> defined, every <code>assert(...)</code> expands to nothing, so the expression is not evaluated at all. The first <code>push</code> silently disappears, and even the false assertion does not abort. Only the call written outside an assertion runs. In a debug build this program would stop at the third assertion; never put a side effect in an assertion, because release and debug builds would then do different work.</p>'),

    dict(kind='classic', title='Four Kinds Of Error',
         q='Name the four kinds of error from the notes and the tool for each. Then classify: (a) <code>malloc</code> returns NULL, (b) a function documented "s must not be NULL" receives NULL, (c) <code>undefined reference to `sqrt\'</code>, (d) a user types "abc" where a number is expected.',
         answer='<p><b>Compile-time</b> errors (syntax, type mismatches) and <b>link-time</b> errors (missing definitions) are fixed in the code or the build command. At run time, a <b>programmer error</b> is a broken precondition or invariant: a bug, documented and caught with <code>assert</code>. An <b>environmental</b> error is a legitimate state of the world (a missing file, a full disk, bad input): it is handled with a real check and a returned status, and the caller decides what to do.</p><p>(a) environmental: check and report, never assert. (b) programmer error: <code>assert(s != NULL)</code>; the bug is in the caller. (c) link time: add <code>-lm</code>. (d) environmental: validate with <code>strtol</code> and report it to the user, since a release build must reject bad input too.</p>'),

    dict(kind='classic', title='Find The Error-Handling Bugs',
         q='List the error-handling mistakes in this function and sketch the corrected structure.',
         code=r'''bool read_config(const char *path, Config *out)
{
    FILE *f = fopen(path, "r");
    assert(f != NULL);
    out->count = 0;
    char line[128];
    while (fgets(line, sizeof line, f) != NULL) {
        if (!parse_entry(line, &out->items[out->count])) {
            fprintf(stderr, "bad line: %s\n", strerror(errno));
            return false;
        }
        out->count++;
    }
    fclose(f);
    return true;
}''',
         answer='<p>1. <code>assert</code> on <code>fopen</code>: a missing file is an environmental error, and under <code>NDEBUG</code> the check disappears, leaving a NULL stream. 2. <code>out</code> is modified before success is known, so a caller sees a half-filled result after a failure. 3. The early <code>return false</code> leaks <code>f</code>. 4. <code>strerror(errno)</code> after a parse failure reports a stale or meaningless errno, since parsing is not a system call. 5. After the loop, <code>ferror(f)</code> is not checked, so a read error looks like a normal end. 6. Nothing stops <code>count</code> from passing the capacity of <code>items</code>.</p><p>Corrected structure: fill a local <code>Config tmp</code>; <code>f = fopen(...)</code>, and on NULL save errno, report and <code>goto cleanup</code>; in the loop check capacity and the parse result and report the line number, then <code>goto cleanup</code>; after the loop <code>if (ferror(f)) goto cleanup;</code>; then <code>*out = tmp; ok = true;</code>, and a single <code>cleanup:</code> block closes <code>f</code> if it is not NULL and returns <code>ok</code>.</p>'),
]
