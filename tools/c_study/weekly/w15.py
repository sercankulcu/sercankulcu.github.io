# Programming with C, week 15 study questions (English).
# The first 2 come unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=15, title='Reverse Loop With Pointers',
         q='A programmer walks an array backwards with the loop below. What is wrong with it?',
         code='for (const int *q = values + n - 1; q >= values; q--) {\n    printf("%d ", *q);\n}',
         options=['The last decrement forms values - 1, a pointer before the array: undefined behavior',
                  'It reads one element past the end of the array on the very first iteration of the loop',
                  'Pointers into the same array may not be compared with the &gt;= operator, only with ==',
                  'It never visits values[0], because the condition stops as soon as q equals values'],
         ok=0,
         why='A: forming a pointer before the first element is undefined behavior even if it is never dereferenced. The safe shape is <code>q = values + n; while (q &gt; values) { q--; ... }</code>. Option B is false (the first element read is values[n-1]), C is false (&lt; and &gt;= are allowed within one array), and D is false (values[0] is visited).'),

    dict(kind='output', week=15, title='Pointer Subtraction And Steps',
         q='What does this program print?',
         code='''#include <stdio.h>
#include <stddef.h>

int main(void)
{
    int v[6] = { 5, 10, 15, 20, 25, 30 };
    int *p = v + 1;
    int *q = v + 5;
    ptrdiff_t d = q - p;

    printf("%td\\n", d);
    printf("%d %d\\n", *(p + 2), p[3]);
    p += 2;
    printf("%d %td\\n", *p, p - v);
    const int *r = v + 6;
    while (r > v) {
        r--;
        printf("%d ", *r);
    }
    putchar('\\n');
    return 0;
}
''',
         answer='<pre>4\n20 25\n20 3\n30 25 20 15 10 5 \n</pre><p>Pointer subtraction counts elements, not bytes, so q - p is 4. <code>p[3]</code> is <code>*(p + 3)</code>, which is v[4]. After <code>p += 2</code> the pointer is at v[3], so the value is 20 and the distance from v is 3. The countdown loop never forms an address before the array.</p>'),

    dict(kind='mc', title='What One Step Means',
         q='Given <code>double d[4];</code>, <code>double *p = d;</code> and <code>char *c = (char *)d;</code>, which statement about <code>p + 1</code> and <code>c + 1</code> is true?',
         options=['p + 1 is sizeof(double) bytes past d, but c + 1 is only one byte past it',
                  'Both are exactly one byte past d, because an address counts single bytes',
                  'Both are sizeof(double) bytes past d, because they point into the same array',
                  'p + 1 is legal, but c + 1 is undefined, since c does not point at a char array'],
         ok=0,
         why='A: pointer arithmetic counts elements of the pointed-to type, so the type supplies the step. A <code>double *</code> steps by <code>sizeof(double)</code>, a <code>char *</code> by 1 by definition. B ignores the scaling, C confuses the object with the pointer type, and D is false: any object may be viewed through a <code>char *</code>, which is exactly how byte offsets are measured.'),

    dict(kind='mc', title='Which Pointer May Not Be Formed',
         q='For <code>int a[5];</code> and <code>int *p = a;</code>, which expression is undefined behavior even if its value is never used to read memory?',
         options=['<code>p + 5</code>, a pointer to the position just after a[4]',
                  '<code>p + 6</code>, a pointer two positions after a[4]',
                  '<code>&amp;a[4] - p</code>, the distance from a[0] to a[4]',
                  '<code>p + 5 == a + 5</code>, a comparison of two end pointers'],
         ok=1,
         why='B: arithmetic is defined only inside the array and one position past its end. <code>p + 5</code> is that one-past-the-end pointer, which may be formed and compared but not dereferenced; <code>p + 6</code> lies beyond it and is undefined just by being computed. C is an ordinary subtraction within one array (the result is 4), and D compares two legal pointers.'),

    dict(kind='mc', title='Pointer To An Array Of Five',
         q='Which declaration makes <code>a</code> a single pointer to an array of five <code>int</code>?',
         options=['<code>int *a[5];</code>',
                  '<code>int (*a)[5];</code>',
                  '<code>int *(a[5]);</code>',
                  '<code>int (a*)[5];</code>'],
         ok=1,
         why='B: brackets bind tighter than the asterisk, so the parentheses are needed to make <code>a</code> a pointer first; then <code>[5]</code> says what it points to. A and C are the same type: an array of five <code>int *</code>. D is not valid syntax at all.'),

    dict(kind='output', title='Walking A String With A Pointer',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stddef.h>

static size_t count_char(const char *s, char c)
{
    size_t n = 0;
    for (; *s != '\0'; s++) {
        if (*s == c)
            n++;
    }
    return n;
}

int main(void)
{
    const char *text = "banana split";
    const char *p = text;
    while (*p != ' ') {
        p++;
    }
    printf("%td [%s]\n", p - text, p + 1);
    printf("%zu\n", count_char(text, 'a'));
    printf("%c%c\n", *(text + 2), 3[text]);
    return 0;
}
''',
         answer='<pre>6 [split]\n3\nna\n</pre><p>The loop stops with <code>p</code> on the space, six characters after the start, and <code>p + 1</code> is the string "split". <code>count_char</code> walks its own copy of the pointer, so the caller\'s <code>text</code> is unchanged; "banana" has three a\'s. <code>*(text + 2)</code> is <code>text[2]</code>, and <code>3[text]</code> is <code>*(3 + text)</code>, the same as <code>text[3]</code>: legal because indexing is defined as addition, but never worth writing.</p>'),

    dict(kind='output', title='Arrays Of Pointers And Double Pointers',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <string.h>

int main(void)
{
    const char *names[] = { "Ada", "Dennis", "Ken" };
    const char **pp = names;
    size_t n = sizeof names / sizeof names[0];

    printf("%zu\n", n);
    pp++;
    printf("%s %c\n", *pp, **pp);
    printf("%c\n", (*pp)[3]);
    printf("%zu\n", strlen(pp[1]));

    int value = 7;
    int *p = &value;
    int **q = &p;
    **q += 5;
    printf("%d\n", value);
    return 0;
}
''',
         answer='<pre>3\nDennis D\nn\n3\n12\n</pre><p><code>names</code> holds three pointers, so the count is 3 whatever the string lengths. After <code>pp++</code>, <code>*pp</code> is the pointer to "Dennis" and <code>**pp</code> its first character. <code>(*pp)[3]</code> is the fourth character of "Dennis", and <code>pp[1]</code> is the next array element, "Ken". <code>**q</code> follows two pointers back to <code>value</code>, so the addition changes it to 12.</p>'),

    dict(kind='classic', title='A Reverse Loop That Stays In Bounds',
         q='Write <code>void print_backwards(const int *values, size_t n)</code> that prints the elements last to first using a pointer, and never forms an address before <code>values</code>. Explain why <code>for (q = values + n - 1; q &gt;= values; q--)</code> is wrong even though it usually works.',
         code=r'''void print_backwards(const int *values, size_t n);''',
         answer='<pre>void print_backwards(const int *values, size_t n)\n{\n    const int *q = values + n;      /* one past the end: legal */\n    while (q &gt; values) {\n        q--;\n        printf("%d ", *q);\n    }\n    putchar(\'\\n\');\n}</pre><p>The pointer starts at the one-past-the-end position, which may be formed. It is decremented only after the test has shown that it is still above <code>values</code>, so the lowest address it ever holds is <code>values</code> itself.</p><p>The tempting loop reads the right elements, but its final <code>q--</code> computes <code>values - 1</code> before the test fails. Forming a pointer before the start of an array is undefined behavior even if it is never dereferenced. Sanitizers do not report it and ordinary machines do not crash, which is why the rule has to be known rather than discovered by testing. (It also handles <code>n == 0</code> correctly: the loop body never runs.)</p>'),

    dict(kind='classic', title='Why ptrdiff_t Is Signed',
         q='What does <code>end - start</code> give for two pointers into the same <code>int</code> array, what is its type, and why is that type signed rather than <code>size_t</code>? How do you print it?',
         answer='<p>It gives the number of elements between the two pointers, not the number of bytes: for <code>&amp;v[4] - &amp;v[1]</code> the result is 3 even though the addresses differ by 12 bytes on a machine with 4-byte <code>int</code>.</p><p>The type is <code>ptrdiff_t</code> from <code>&lt;stddef.h&gt;</code>. It is signed because the difference can be negative (<code>start - end</code> is -3), which an unsigned <code>size_t</code> cannot represent. Print it with <code>%td</code>; <code>%d</code> is a format mismatch on 64-bit systems.</p><p>The subtraction is defined only when both pointers point into the same array (or one past its end). Subtracting pointers to two different objects is undefined.</p>'),

    dict(kind='classic', title='Find The Bug: The Walked Pointer',
         q='This function upper-cases a copy of a string. It prints the right text, but the program aborts or corrupts the heap at the <code>free</code>. Find the defect and fix it.',
         code=r'''void shout(const char *msg)
{
    char *s = malloc(strlen(msg) + 1);
    if (s == NULL) return;
    strcpy(s, msg);
    while (*s != '\0') {
        *s = (char)toupper((unsigned char)*s);
        s++;
    }
    printf("%s\n", s - strlen(msg));
    free(s);
}''',
         answer='<p>The loop advances <code>s</code> itself, so by the time <code>free(s)</code> runs it points at the terminator, not at the start of the block. Only the exact pointer returned by <code>malloc</code> may be passed to <code>free</code>; anything else is an invalid free. The <code>printf</code> works only because it recomputes the start by subtraction.</p><p>Keep the original pointer and walk a copy:</p><pre>char *s = malloc(strlen(msg) + 1);\nif (s == NULL) return;\nstrcpy(s, msg);\nfor (char *q = s; *q != \'\\0\'; q++) {\n    *q = (char)toupper((unsigned char)*q);\n}\nprintf("%s\\n", s);\nfree(s);</pre><p>The cast to <code>unsigned char</code> before <code>toupper</code> is already correct and should stay: passing a negative <code>char</code> to the <code>&lt;ctype.h&gt;</code> functions is undefined.</p>'),
]
