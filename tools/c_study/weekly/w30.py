# Week 30 study questions: Function Pointers, Callbacks, and Generic Programming.
# Output programs compiled with: python -m ziglang cc -std=c17 -Wall -Wextra

CODE_30 = r'''#include <stdio.h>
#include <stdlib.h>

static int cmp_int(const void *a, const void *b)
{
    int x = *(const int *)a;
    int y = *(const int *)b;
    return (x > y) - (x < y);
}

static int add(int a, int b) { return a + b; }
static int mul(int a, int b) { return a * b; }

typedef struct {
    const char *name;
    int (*fn)(int, int);
} Command;

int main(void)
{
    int v[] = { 30, -5, 12, 7, -20 };
    size_t n = sizeof v / sizeof v[0];
    qsort(v, n, sizeof v[0], cmp_int);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", v[i]);
    }
    printf("\n");

    int key = 12;
    int *hit = bsearch(&key, v, n, sizeof v[0], cmp_int);
    printf("index of 12: %td\n", hit - v);
    key = 8;
    printf("8 found: %d\n", bsearch(&key, v, n, sizeof v[0], cmp_int) != NULL);

    static const Command table[] = { { "add", add }, { "mul", mul } };
    for (size_t i = 0; i < 2; i++) {
        printf("%s(6, 7) = %d\n", table[i].name, table[i].fn(6, 7));
    }
    return 0;
}
'''

CODE_SHAPES = r'''#include <stdio.h>

typedef struct Shape {
    const char *name;
    int (*area)(const struct Shape *);
} Shape;
typedef struct { Shape base; int w, h; } Rect;
typedef struct { Shape base; int side; } Square;

static int rect_area(const Shape *s)
{ const Rect *r = (const Rect *)s; return r->w * r->h; }
static int square_area(const Shape *s)
{ const Square *q = (const Square *)s; return q->side * q->side; }

int main(void)
{
    Rect r = { { "rect", rect_area }, 3, 4 };
    Square q = { { "square", square_area }, 5 };
    Shape *all[] = { &q.base, (Shape *)&r, &q.base };
    for (int i = 0; i < 3; i++)
        printf("%s %d\n", all[i]->name, all[i]->area(all[i]));
    return 0;
}
'''

CODE_GENERIC = r'''#include <stdio.h>
#include <stdarg.h>

#define type_name(x) _Generic((x), \
    int: "int", double: "double",  \
    char: "char", default: "other")
static int sum_all(int count, ...)
{
    va_list args;
    va_start(args, count);
    int total = 0;
    for (int i = 0; i < count; i++) total += va_arg(args, int);
    va_end(args);
    return total;
}

int main(void)
{
    char c = 'a';
    printf("%s %s %s\n", type_name('a'), type_name(c),
           type_name(c + 1));
    printf("%s %s\n", type_name(1.5f), type_name(2.0));
    printf("%d %d\n", sum_all(3, 10, 20, 30), sum_all(2, 10, 20, 30));
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=30, title='Sorting and Dispatching',
         q='What does this program print?',
         code=CODE_30,
         answer='<pre>-20 -5 7 12 30 \nindex of 12: 3\n8 found: 0\nadd(6, 7) = 13\nmul(6, 7) = 42</pre><p><code>qsort</code> orders the array with the comparator, and <code>bsearch</code> works because the array is now sorted by that same comparator. The table stores one function pointer per row, so <code>table[i].fn(6, 7)</code> calls <code>add</code> and then <code>mul</code>. The first line ends with a space because every number is followed by one.</p>'),
    dict(kind='mc', week=30, title='Variadic Promotions',
         q='Inside a variadic function that was called as <code>f(2, 1.5f, 2.5f)</code>, how must the two float arguments be read?',
         options=['With <code>va_arg(args, float)</code>, because that is the type the caller wrote.',
                  'With <code>va_arg(args, double)</code>, because a float in <code>...</code> is promoted.',
                  'With <code>va_arg(args, int)</code>, because the count argument fixes the type of the rest.',
                  'With <code>va_arg(args, long double)</code>, because the widest floating type is always used.'],
         ok=1,
         why='B: arguments in the variable part undergo the default promotions, so a <code>float</code> arrives as a <code>double</code> (and anything narrower than <code>int</code> arrives as <code>int</code>). Asking <code>va_arg</code> for <code>float</code> is always wrong, and nothing at run time checks the type you name.'),
    dict(kind='mc', title='Reading the Declaration',
         q='Which declaration makes <code>op</code> a variable that can hold the address of <code>int add(int a, int b)</code>?',
         options=['<code>int *op(int, int);</code>',
                  '<code>int (*op)(int, int);</code>',
                  '<code>int (op*)(int, int);</code>',
                  '<code>int *(op)(int, int);</code>'],
         ok=1,
         why="B: by the right-left rule, the parentheses force <code>op</code> to be read as a pointer first, then as a function taking two ints, returning int. A declares a <i>function</i> named <code>op</code> returning <code>int *</code>; D is the same thing with redundant parentheses; C is not valid syntax."),
    dict(kind='mc', title='The Textbook Comparator',
         q='A comparator for <code>qsort</code> is written as <code>return *(const int *)a - *(const int *)b;</code>. What can go wrong?',
         options=['Nothing; any negative, zero or positive result is accepted by <code>qsort</code>.',
                  'It sorts in descending order, because the operands are taken in the wrong order.',
                  'For values such as <code>INT_MAX</code> and <code>-1</code> the subtraction overflows.',
                  'It cannot be passed to <code>qsort</code>, because it does not return exactly -1, 0 or 1.'],
         ok=2,
         why="C: <code>INT_MAX - (-1)</code> overflows a signed int, which is undefined behaviour; in practice it wraps and the sign comes out wrong, so the sort silently misorders the array. A is the trap: <code>qsort</code> does accept any sign, but only if the sign is right. <code>(x &gt; y) - (x &lt; y)</code> gives the same three-way answer without arithmetic that can overflow."),
    dict(kind='mc', title='Byte Arithmetic in a Generic Container',
         q='A generic vector stores its elements in <code>void *data</code> with a size of <code>element_size</code> bytes each. Which expression gives the address of element <code>i</code> in portable C?',
         options=['<code>v-&gt;data + i * v-&gt;element_size</code>',
                  '<code>(char *)v-&gt;data + i * v-&gt;element_size</code>',
                  '<code>(int *)v-&gt;data + i * v-&gt;element_size</code>',
                  '<code>&amp;v-&gt;data[i * v-&gt;element_size]</code>'],
         ok=1,
         why="B: arithmetic on <code>void *</code> is not standard C, because the size of what it points to is unknown; GCC allows it only as an extension (A), and indexing a <code>void *</code> (D) is not allowed at all. Converting to <code>char *</code>, whose element size is 1 by definition, makes the offset count bytes. C scales by <code>sizeof(int)</code>, so the offset is four times too large."),
    dict(kind='output', title='Virtual Methods by Hand',
         q='What does this program print?',
         code=CODE_SHAPES,
         answer='<pre>square 25\nrect 12\nsquare 25</pre><p>Each object carries a pointer to its own area function in its <code>Shape</code> base, so the same call <code>all[i]-&gt;area(all[i])</code> runs <code>square_area</code> or <code>rect_area</code>. Because <code>base</code> is the first member, <code>&amp;q.base</code> and <code>(Shape *)&amp;r</code> are both addresses of the whole object, and converting back to <code>Square *</code> or <code>Rect *</code> inside the function is well defined.</p>'),
    dict(kind='output', title='Types Chosen at Compile Time',
         q='What does this program print?',
         code=CODE_GENERIC,
         answer="<pre>int char int\nother double\n60 30</pre><p>In C a character constant such as <code>'a'</code> has type <code>int</code>, so it selects the <code>int</code> branch; the variable <code>c</code> is a <code>char</code>, but <code>c + 1</code> is promoted to <code>int</code>. <code>1.5f</code> is a <code>float</code>, which has no branch, so <code>default</code> is used. <code>sum_all</code> reads exactly as many arguments as its count says: with a count of 2 the third argument is never read, so the result is 30.</p>"),
    dict(kind='classic', title='A Two-Key Comparator',
         q='Write a comparator for <code>qsort</code> that orders an array of <code>typedef struct { char name[16]; int score; } Student;</code> by score from highest to lowest and, for equal scores, by name in alphabetical order.',
         answer='<pre>static int cmp_student(const void *a, const void *b)\n{\n    const Student *x = a, *y = b;\n    if (x-&gt;score != y-&gt;score) {\n        return (y-&gt;score &gt; x-&gt;score) - (y-&gt;score &lt; x-&gt;score);\n    }\n    return strcmp(x-&gt;name, y-&gt;name);\n}</pre><p>The <code>const void *</code> parameters are converted to <code>const Student *</code>; in C this needs no cast. Comparing <code>y</code> with <code>x</code> reverses the order, giving the descending score, and the comparison form cannot overflow as a subtraction would. Only when the scores are equal does <code>strcmp</code> decide, so names give the ascending tie-break.</p>'),
    dict(kind='classic', title='Two Bugs Around bsearch',
         q='The code below is meant to report whether 42 is in the array. Find two bugs and correct them.',
         code=r'''int values[] = { 90, 42, 7, 15 };
size_t n = sizeof values / sizeof values[0];
int key = 42;
int *found = bsearch(key, values, n, sizeof values[0], compare_int);''',
         answer='<p>First, the key is passed by value. <code>bsearch</code> passes the key\'s address to the comparator, which takes <code>const void *</code>, so the call must be <code>bsearch(&amp;key, ...)</code>; as written it either fails to compile or treats 42 as an address.</p><p>Second, the array is not sorted. Binary search works only on an array sorted by the same comparator, so call <code>qsort(values, n, sizeof values[0], compare_int);</code> first. On an unsorted array <code>bsearch</code> does not crash; it silently gives wrong answers, which is worse.</p>'),
    dict(kind='classic', title='What void * Costs',
         q='A vector created with <code>vector_init(&amp;ints, sizeof(int), 4)</code> is passed a <code>double</code>: <code>double w = 3.14; vector_push(&amp;ints, &amp;w);</code> It compiles without a warning. What happens, why does the compiler not object, and what is the alternative design?',
         answer='<p><code>vector_push</code> takes <code>const void *</code>, so any object pointer converts to it silently, and the function copies <code>element_size</code> bytes, here the size of an int, out of the double. The vector now holds an int made of part of a double\'s bit pattern: wrong data, no diagnostic.</p><p>The compiler cannot object because the element type was erased when the pointer became <code>void *</code>; this lack of type checking is the price of one implementation for all types. The alternative is a macro that generates a separate typed container for each element type: the compiler then checks every push, at the cost of harder-to-read macros and duplicated code.</p>'),
]
