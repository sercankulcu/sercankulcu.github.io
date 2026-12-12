# Programming with C, week 16 study questions (English).
# The first 1 come unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=16, title='Which Statement Compiles',
         q='Given the declarations below, exactly one of the statements compiles without an error. Which one?',
         code='char buf[8] = "abc";\nconst char *p = buf;\nchar * const q = buf;',
         options=["p[0] = 'X';",
                  "q[0] = 'X';",
                  'q = buf + 1;',
                  'p = q; q = p;'],
         ok=1,
         why='B: <code>q</code> is a constant pointer to writable characters, so writing through it is fine. A fails because <code>p</code> points to const characters. C fails because the pointer <code>q</code> itself is const. D fails on its second half: <code>q = p</code> assigns to a const pointer (and would also drop the const from the target).'),

    dict(kind='mc', title='When Every Value Is Valid',
         q='A function computes the average of a list of temperatures. Any <code>int</code>, including -1 and 0, is a possible average, and an empty list is an error. Which interface reports failure honestly?',
         options=['<code>bool average(const int *v, size_t n, int *out);</code>',
                  '<code>int average(const int *v, size_t n); /* -1 = error */</code>',
                  '<code>int average(int *v, size_t n); /* 0 if n is zero */</code>',
                  '<code>int *average(const int *v, size_t n); /* local */</code>'],
         ok=0,
         why='A: when every value is a legitimate result, no value can serve as a failure sentinel, so success is returned separately and the answer goes through an output parameter. B and C pick sentinels that are also real averages (C also drops the <code>const</code> for no reason), and D would return the address of a local variable, which dangles as soon as the function returns.'),

    dict(kind='mc', title='Reading A Hard Declaration',
         q='Using the right-left rule, what is <code>f</code> in <code>char *(*f[3])(int);</code>?',
         options=['An array of 3 pointers to functions taking int and returning char *',
                  'A pointer to an array of 3 functions that take int and return char *',
                  'A function taking int and returning a pointer to an array of 3 char *',
                  'An array of 3 functions, each taking int and returning a char pointer'],
         ok=0,
         why='A: start at <code>f</code>; to the right is <code>[3]</code> (array of 3); the parenthesis closes, so go left to <code>*</code> (pointers to); outside the parentheses go right to <code>(int)</code> (functions taking int); then left to <code>char *</code> (returning pointer to char). D is impossible in C: arrays of functions do not exist, only arrays of pointers to functions.'),

    dict(kind='mc', title='The Unsafe Returned Pointer',
         q='Four functions each return a <code>char *</code> or <code>const char *</code>. Which returned pointer is always wrong to use after the call?',
         options=['The address of <code>buf</code>, a local <code>char buf[32]</code> in the function',
                  'The address of <code>"ok"</code>, a string literal written in the function',
                  'The <code>dst</code> pointer that the caller passed in together with its size',
                  'The pointer that <code>malloc</code> returned, documented as "caller frees"'],
         ok=0,
         why='A: a local array lives in the function\'s stack frame, which is discarded on return, so the caller gets a dangling pointer. It often appears to work because the bytes are not overwritten at once. A string literal has static storage duration (B), the caller already owns its own buffer (C), and a heap block lives until someone frees it (D).'),

    dict(kind='output', title='Status Return Leaves The Output Alone',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

static bool safe_div(int a, int b, int *out)
{
    if (b == 0) {
        return false;
    }
    *out = a / b;
    return true;
}

int main(void)
{
    int r = -1;
    bool ok = safe_div(17, 5, &r);
    printf("%d %d\n", ok, r);
    ok = safe_div(4, 0, &r);
    printf("%d %d\n", ok, r);
    ok = safe_div(-9, 2, &r);
    printf("%d %d\n", ok, r);
    return 0;
}
''',
         answer='<pre>1 3\n0 3\n1 -4\n</pre><p>The first call succeeds and writes 17 / 5 = 3. The second fails, and because the function writes <code>*out</code> only on the success path, <code>r</code> keeps its previous value 3; the caller must not use it anyway. Integer division truncates toward zero, so -9 / 2 is -4. A <code>bool</code> passed to <code>printf</code> is promoted to <code>int</code> and prints as 1 or 0.</p>'),

    dict(kind='output', title='Two Output Parameters',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

static bool min_max(const int *v, size_t n, int *lo, int *hi)
{
    if (n == 0)
        return false;
    *lo = *hi = v[0];
    for (size_t i = 1; i < n; i++) {
        if (v[i] < *lo) *lo = v[i];
        if (v[i] > *hi) *hi = v[i];
    }
    return true;
}

int main(void)
{
    int data[] = { 4, -2, 9, 0, 7 };
    int lo = 100, hi = 100;
    bool ok = min_max(data, 5, &lo, &hi);
    printf("%d %d %d\n", ok, lo, hi);
    ok = min_max(data + 2, 2, &lo, &hi);
    printf("%d %d %d\n", ok, lo, hi);
    return 0;
}
''',
         answer='<pre>1 -2 9\n1 0 9\n</pre><p>Over the whole array the extremes are -2 and 9. <code>data + 2</code> with a count of 2 is the sub-array { 9, 0 }, giving 0 and 9: a pointer plus a count describes any slice of an array. The function only reads <code>v</code>, so it takes <code>const int *</code>; it writes both results through the two output parameters. Two outputs are fine; a third would suggest returning a structure instead. Called with a count of 0 it would return false and leave <code>lo</code> and <code>hi</code> untouched.</p>'),

    dict(kind='output', title='A Pointer To A Row',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int sum_row(int (*grid)[3], int row)
{
    int s = 0;
    for (int c = 0; c < 3; c++) {
        s += grid[row][c];
    }
    return s;
}

int main(void)
{
    int m[2][3] = { { 1, 2, 3 }, { 4, 5, 6 } };
    int (*r)[3] = m;
    printf("%d %d\n", r[1][2], (*r)[1]);
    printf("%zu\n", sizeof *r / sizeof (*r)[0]);
    printf("%d %d\n", sum_row(m, 0), sum_row(m, 1));
    r++;
    printf("%d\n", **r);
    return 0;
}
''',
         answer='<pre>6 2\n3\n6 15\n4\n</pre><p><code>r</code> is a pointer to an array of three <code>int</code>, which is what <code>m</code> decays to, so <code>r[1][2]</code> is <code>m[1][2]</code> and <code>(*r)[1]</code> is <code>m[0][1]</code>. <code>*r</code> is a whole row, so its size divided by one element is 3. The parameter <code>int (*grid)[3]</code> is how a two-dimensional array with a fixed width is passed. <code>r++</code> steps over one whole row, so <code>**r</code> is <code>m[1][0]</code>.</p>'),

    dict(kind='classic', title='const As A Contract',
         q='Why should every pointer parameter that a function only reads be declared <code>const</code>? Describe what happens when a caller holding a <code>const char *</code> must call a function declared as <code>size_t count_vowels(char *s);</code>.',
         answer='<p><code>const</code> states in the signature which way data flows, and the compiler checks it: a write through a <code>const T *</code> parameter is a compile error, re-verified on every build. A comment saying "does not modify" is unchecked and goes out of date.</p><p>The guarantee also has to propagate. A caller holding a <code>const char *</code> cannot pass it to <code>count_vowels(char *)</code> without a diagnostic, because that would silently drop the promise. The caller is forced either to give up <code>const</code> in its own code or to cast it away, and a cast that removes <code>const</code> hides a real bug if the object is truly read-only (writing through it, for example into a string literal, is undefined).</p><p>The fix is in the callee: <code>size_t count_vowels(const char *s);</code>. Adding <code>const</code> from the start is cheap; retrofitting it later means changing every caller up the chain.</p>'),

    dict(kind='classic', title='Fix The Dangling Return',
         q='This function returns a greeting. Explain what is wrong and rewrite it so that the caller supplies the storage.',
         code=r'''char *make_greeting(const char *name)
{
    char buf[64];
    snprintf(buf, sizeof buf, "Hello, %s!", name);
    return buf;
}''',
         answer='<p><code>buf</code> is a local array, so it lives in the function\'s stack frame and ceases to exist when the function returns. The caller receives a dangling pointer into memory that the next call will reuse. GCC warns (<code>-Wreturn-local-addr</code>), and AddressSanitizer reports stack-use-after-return when that check is enabled.</p><pre>/* Writes the greeting into dst. Returns false if it did not fit. */\nbool make_greeting(char *dst, size_t dst_size, const char *name)\n{\n    int n = snprintf(dst, dst_size, "Hello, %s!", name);\n    return n &gt;= 0 &amp;&amp; (size_t)n &lt; dst_size;\n}</pre><p>The buffer now comes with its size, truncation is reported, and nothing can leak because nothing is allocated. Note that the fix changed the interface, not just the body: lifetime is an interface question.</p>'),

    dict(kind='classic', title='Why atoi Is Not Enough',
         q='Name three things <code>atoi</code> cannot tell you about its input, and show how <code>strtol</code> with an end pointer and <code>errno</code> detects each of them.',
         answer='<p><code>atoi("abc")</code> returns 0, the same as <code>atoi("0")</code>, so "no digits" cannot be told apart from zero. It ignores trailing garbage, so <code>"12abc"</code> silently becomes 12. And it cannot report overflow; out-of-range input is undefined.</p><pre>errno = 0;\nchar *end = NULL;\nlong v = strtol(text, &amp;end, 10);\nif (end == text)     /* no digits at all */\nif (*end != \'\\0\')    /* trailing rubbish */\nif (errno == ERANGE) /* outside long */</pre><p><code>end</code> is itself an output parameter: <code>strtol</code> writes where it stopped. A final range check against <code>INT_MIN</code> and <code>INT_MAX</code> is still needed before narrowing to <code>int</code>. Wrapped in <code>bool parse_int(const char *text, int *out)</code>, the result is written only when every check passes.</p>'),
]
