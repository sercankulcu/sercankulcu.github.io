# Week 56 study questions: Maintaining Long-Lived C Codebases.

QUESTIONS = [
    dict(kind='output', week=56, title='Pinning The Parser Behavior',
         q='This is the modernized <code>parse_record</code> from the notes, which keeps the legacy behavior of returning 0 for a malformed number. What does the program print?',
         code='''#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <errno.h>
#include <stdbool.h>

static const char *skip_space(const char *s)
{
    while (*s == ' ' || *s == '\\t') s++;
    return s;
}

static void trim_trailing(char *s)
{
    size_t n = strlen(s);
    while (n > 0 && (s[n - 1] == ' ' || s[n - 1] == '\\t')) s[--n] = '\\0';
}

static bool parse_long(const char *text, long *out)
{
    if (text == NULL || *text == '\\0') return false;
    errno = 0;
    char *end;
    long v = strtol(text, &end, 10);
    if (end == text || errno == ERANGE) return false;
    *out = v;
    return true;
}

static bool parse_record(const char *line, char *out_name, size_t name_size,
                         int *out_value)
{
    char work[256];
    if ((size_t)snprintf(work, sizeof work, "%s", line) >= sizeof work) return false;
    char *equals = strchr(work, '=');
    if (equals == NULL) return false;
    *equals = '\\0';
    char *name = work;
    while (*name == ' ' || *name == '\\t') name++;
    trim_trailing(name);
    if ((size_t)snprintf(out_name, name_size, "%s", name) >= name_size) return false;
    const char *value_text = skip_space(equals + 1);
    long v;
    *out_value = parse_long(value_text, &v) ? (int)v : 0;
    return true;
}

int main(void)
{
    const char *inputs[] = { "timeout = 30", "  name = 42  ", "noequals",
                             "= 5", "empty =", "x = abc" };
    for (size_t i = 0; i < sizeof inputs / sizeof inputs[0]; i++) {
        char name[32] = { 0 };
        int value = -999;
        bool ok = parse_record(inputs[i], name, sizeof name, &value);
        printf("\\"%s\\" -> %d \\"%s\\" %d\\n", inputs[i], ok ? 1 : 0, name, value);
    }
    return 0;
}''',
         answer='<pre>"timeout = 30" -&gt; 1 "timeout" 30\n"  name = 42  " -&gt; 1 "name" 42\n"noequals" -&gt; 0 "" -999\n"= 5" -&gt; 1 "" 5\n"empty =" -&gt; 1 "empty" 0\n"x = abc" -&gt; 1 "x" 0</pre><p>A line with no equals sign is rejected and leaves both outputs untouched. An empty name is accepted, and an empty or non-numeric value becomes 0, which is indistinguishable from a real 0. These are the questionable results that a characterization test pins before any behavior fix.</p>'),

    dict(kind='classic', week=56, title='Characterization Tests Before Refactoring',
         q='You inherit an untested 1990s C function with no specification. What is a characterization test, how do you build one, and why do you keep behavior that you believe is a bug?',
         answer='<p>A characterization test records what the code currently does, not what it should do. Call the function with a wide range of inputs, record the outputs whatever they are, and turn the recordings into assertions. Run them under coverage and add cases until the function is covered.</p><p>Wrong behavior is pinned deliberately. If a test fails during the refactoring, you then know the refactoring caused it. Mixing a fix into the same step means a failing test cannot say which change broke it.</p><p>The refactoring then proceeds in small steps with the tests run after each one. The bug is fixed afterwards in a separate commit that updates exactly the assertions that encoded the old behavior, so it can be reviewed and reverted on its own.</p>'),

    dict(kind='mc', title='An Empty Parameter List',
         q=r'''A legacy header declares <code>int process();</code>. Compiled as C17, what does this declaration say about the arguments?''',
         options=[
             r'''process takes no arguments, and a call with one is an error.''',
             r'''The arguments are unspecified, and calls are not checked.''',
             r'''process takes exactly one int, the old implicit default.''',
             r'''process is variadic, exactly as if it were declared with ...''',
         ], ok=1,
         why=r'''B: before C23, empty parentheses in a declaration mean "unspecified", so any call compiles without checking and the arguments get the default promotions. <code>int process(void)</code> is what says "no arguments"; C23 finally makes <code>()</code> mean the same. It is not variadic: a variadic function needs a prototype with <code>...</code>.'''),

    dict(kind='mc', title='Which Step Keeps The Assembly',
         q=r'''You compile a pure function before and after one refactoring step with <code>gcc -O2 -S</code> and diff the output. For which step do you expect identical assembly?''',
         options=[
             r'''Extracting a block into a new non-static function in another file.''',
             r'''Replacing atoi with strtol while keeping the same return values.''',
             r'''Turning the K&amp;R definition into a prototype with the same types.''',
             r'''Moving the global buffer into a local array to make it reentrant.''',
         ], ok=2,
         why=r'''C: converting a K&amp;R definition to a prototype, renaming, adding <code>const</code> and naming a constant change no machine code, so identical assembly proves the behavior is unchanged. A function in another file adds a call, <code>strtol</code> is a different library call, and a local buffer lives on the stack instead of at a fixed address. Those steps need the tests.'''),

    dict(kind='mc', title='Which Debt To Pay First',
         q=r'''You have time to fix one of these. Which one does the reasoning in the notes put first?''',
         options=[
             r'''A 400-line function nobody has edited in eight years, with no known bugs.''',
             r'''A strcpy of a field from a network packet into a fixed-size parser buffer.''',
             r'''Old register keywords scattered through a stable, well-tested math library.''',
             r'''Inconsistent naming in a module that is scheduled to be deleted next month.''',
         ], ok=1,
         why=r'''B: danger comes first, and an unbounded copy of untrusted input is a memory-safety hole, even in code that is otherwise clean. The other three are cosmetic or in code that does not change, where a fix carries risk and returns nothing; the long function is not a priority however it reads.'''),

    dict(kind='mc', title='One Standard At A Time',
         q=r'''A codebase builds with <code>-std=c89</code> and is moved one standard at a time. What does each step remove?''',
         options=[
             r'''C99: K&amp;R definitions; C11: implicit int; C23: <code>gets</code>.''',
             r'''C99: implicit int; C11: <code>gets</code>; C23: K&amp;R definitions.''',
             r'''C99: <code>gets</code>; C11: K&amp;R definitions; C23: implicit int.''',
             r'''C99: implicit int and <code>gets</code>; C11: K&amp;R definitions.''',
         ], ok=1,
         why=r'''B: C99 removed implicit int and implicit function declarations, C11 removed <code>gets</code>, and C23 removed K&amp;R definitions and made <code>bool</code>, <code>true</code> and <code>false</code> keywords. Moving one step at a time, with the full test suite in between, makes every failure traceable to one of these changes.'''),

    dict(kind='output', title='atoi Against strtol',
         q=r'''The legacy parser uses <code>atoi</code>; the modernized one uses <code>strtol</code> with an end pointer. For each input the program prints both results and how many characters <code>strtol</code> consumed. What does it print?''',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    const char *in[] = { "42", "  42  ", "42abc", "abc", "", "-7x" };
    for (int i = 0; i < 6; i++) {
        char *end;
        long v = strtol(in[i], &end, 10);
        printf("[%s] atoi=%d strtol=%ld used=%d\n", in[i],
               atoi(in[i]), v, (int)(end - in[i]));
    }
    return 0;
}''',
         answer=r'''<pre>[42] atoi=42 strtol=42 used=2
[  42  ] atoi=42 strtol=42 used=4
[42abc] atoi=42 strtol=42 used=2
[abc] atoi=0 strtol=0 used=0
[] atoi=0 strtol=0 used=0
[-7x] atoi=-7 strtol=-7 used=2</pre><p>Both functions skip leading white space and stop at the first character that is not part of a number, so their values agree. <code>strtol</code> also says where it stopped. For "abc" and the empty string nothing is consumed (used=0), and that is how the new code can tell "no number" from "0"; <code>atoi</code> returns 0 for both. "42abc" is accepted by both with 2 characters used; rejecting the trailing text would need a check that <code>*end</code> is the terminator. All inputs are within range, so <code>atoi</code> is well defined here.</p>'''),

    dict(kind='output', title='The Pinned Tests Notice',
         q=r'''The expected values in the <code>CHECK</code> lines were recorded from the legacy <code>atoi</code>-based parser. During the refactoring a developer also made <code>new_parse</code> return -1 when there is no number at all. What does the test program print?''',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static int new_parse(const char *s)  /* the refactored parser */
{
    char *end;
    long v = strtol(s, &end, 10);
    return end == s ? -1 : (int)v;
}
static int checks, failures;
#define CHECK(in, want) do { checks++; int got = new_parse(in); \
    if (got != (want)) { failures++;                           \
        printf("FAIL \"%s\": got %d, pinned %d\n", in, got, want); } \
    } while (0)

int main(void)
{
    /* pinned from the legacy atoi version */
    CHECK("42", 42);
    CHECK("42abc", 42);
    CHECK("abc", 0);
    CHECK("", 0);
    printf("%d checks, %d failed\n", checks, failures);
    return 0;
}''',
         answer=r'''<pre>FAIL "abc": got -1, pinned 0
FAIL "": got -1, pinned 0
4 checks, 2 failed</pre><p>"42" and "42abc" still give 42. "abc" and the empty string now give -1 instead of the pinned 0, and the tests report it: it is a change of behavior. Because the change was mixed into the refactoring, two failures cannot say whether the refactoring broke something or the deliberate fix changed it. Keep the legacy 0 during the refactoring, as <code>parse_record</code> does with its TODO, commit, and then make the change in a separate commit that updates exactly these two pinned assertions.</p>'''),

    dict(kind='classic', title='Reading A K&R Function',
         q=r'''List the old constructs in this function, what each one means, and which standard removed or changed it. Then write the modern version without changing its behavior.''',
         code=r'''static count;

lookup(table, key)
char *table[];
char *key;
{
    register int i;
    for (i = 0; table[i]; i++)
        if (!strcmp(table[i], key)) { count++; return i; }
    return -1;
}''',
         answer=r'''<p><code>static count;</code> uses implicit int: it means <code>static int count;</code>, invalid since C99. <code>lookup(table, key)</code> has an implicit int return type and a K&amp;R definition: the parameter types are listed separately and calls are not checked against them; C23 removes such definitions. <code>register</code> has no effect on a modern compiler. <code>key</code> is never written through, so it should be <code>const</code>.</p><pre>static int count;

int lookup(char *const table[], const char *key)
{
    for (int i = 0; table[i] != NULL; i++) {
        if (strcmp(table[i], key) == 0) {
            count++;
            return i;
        }
    }
    return -1;
}</pre><p>The table parameter becomes <code>char *const table[]</code>, not <code>const char *const table[]</code>: C converts <code>char **</code> to <code>char *const *</code> implicitly but not to <code>const char *const *</code>, so the stricter type would break existing callers. The counter is kept, because removing it is a separate change. Put the prototype in a header, build with <code>-Wstrict-prototypes -Wold-style-definition</code>, and pin the behavior with characterization tests before the edit.</p>'''),

    dict(kind='classic', title='A Migration Plan',
         q=r'''A product builds with GCC 9 and <code>-std=c89</code>. It must move to GCC 14 and C17. Put the steps in order and say what each one guards against.''',
         answer=r'''<p>1. Bring the code under tests first: characterization tests for the parts that have none, run under coverage until the important functions are covered. Without them no later step can be verified.</p><p>2. Run the suite under UBSan and AddressSanitizer on the old compiler. A new compiler optimizes differently, and latent undefined behavior that happens to work today surfaces as a "compiler bug"; it is better to find it while only one thing has changed.</p><p>3. Move the standard one step at a time, <code>c89</code> to <code>c99</code> (implicit int and implicit declarations go) to <code>c11</code> (<code>gets</code> goes) to <code>c17</code>, with the full suite after each step and <code>-Wstrict-prototypes -Wold-style-definition -Wmissing-prototypes</code> turned on.</p><p>4. Change the compiler as a separate migration, at the optimization level you ship, with the sanitizers on, plus clang as a second opinion and <code>-fanalyzer</code>. Each step is its own commit, so a failure can be bisected to one change.</p>'''),
]
