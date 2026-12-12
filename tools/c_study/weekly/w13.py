QUESTIONS = [
    dict(kind='classic', week=13, title='Array Decay And sizeof',
         q='Inside a function with the parameter <code>int values[]</code>, <code>sizeof values</code> reports 8 (not 20), yet the function can still modify the caller\'s array. Explain both facts with array decay, and say why the length must be passed separately.',
         answer='<p>In most expressions an array name decays into a pointer to its first element, and <code>values[i]</code> is defined as <code>*(values + i)</code>. Decay does not happen as the operand of <code>sizeof</code> or <code>&amp;</code>, so where the array is declared <code>sizeof values</code> is the full size (20 for five <code>int</code>s). C has no array parameters: a parameter written <code>int values[]</code> is rewritten by the compiler to <code>int *values</code>, so inside the function <code>sizeof values</code> is the size of a pointer, typically 8.</p><p>The function can modify the caller\'s data because what was copied is the pointer: it still points at the caller\'s memory, so writing through it changes the original. Pass-by-value was never broken; the pointer itself was copied faithfully.</p><p>Since the function receives only an address, no length travels with it, so the length has to be passed as a separate parameter, typically a <code>size_t n</code>.</p>'),

    dict(kind='mc', title='Where The Asterisk Belongs',
         q='What are the types of <code>a</code> and <code>b</code> after <code>int* a, b;</code>?',
         options=['Both are pointers to <code>int</code>, as the layout suggests',
                  '<code>a</code> is a pointer to <code>int</code>; <code>b</code> is a plain <code>int</code>',
                  '<code>a</code> is a plain <code>int</code>; <code>b</code> is a pointer to <code>int</code>',
                  'Neither; the declaration is rejected because of the spacing'],
         ok=1,
         why='B: the asterisk belongs to the declarator, not to the type: the line declares <code>*a</code> to be an <code>int</code> and <code>b</code> to be an <code>int</code>. Spacing has no meaning. Writing <code>int *a, *b;</code>, or better one declaration per line, makes the intent visible, which is why most style guides attach the asterisk to the name.'),

    dict(kind='mc', title='Why A Pointer Has A Type',
         q='Every address is the same size on a given machine. Why, then, does C distinguish <code>int *</code> from <code>char *</code>?',
         options=['An <code>int *</code> takes more bytes to store than a <code>char *</code>',
                  'The type says how many bytes <code>*p</code> reads and how far <code>p + 1</code> moves',
                  'Only <code>char *</code> may be printed with <code>%p</code> in printf',
                  'The type tells the operating system who may write the memory'],
         ok=1,
         why='B: an address alone does not say how many bytes to read or how to interpret them. <code>*p</code> on an <code>int *</code> reads an <code>int</code> (typically four bytes); on a <code>char *</code> it reads one. Pointer arithmetic also scales by the element size: adding 1 to an <code>int *</code> moves by <code>sizeof(int)</code> bytes, which is what makes <code>p[i]</code> work. <code>%p</code> expects a <code>void *</code>, so any pointer is cast to <code>void *</code> for it.'),

    dict(kind='mc', title='What You Can Do With void *',
         q='After <code>int value = 42; void *anything = &amp;value;</code>, which of these is correct C?',
         options=['<code>printf("%d", *anything);</code> reads 42 directly',
                  '<code>int *back = anything;</code> and then reading <code>*back</code>',
                  '<code>anything + 1</code> moves on to the next <code>int</code> in memory',
                  'None; a <code>void *</code> cannot hold the address of an int'],
         ok=1,
         why='B: a <code>void *</code> is an address with the type deliberately removed. Any object pointer converts to it and back implicitly in C, so <code>int *back = anything;</code> is fine and <code>*back</code> is 42. A <code>void *</code> cannot be dereferenced, because the compiler does not know what is there, and standard C defines no arithmetic on it, because it has no element size. You promise to remember the type yourself.'),

    dict(kind='mc', title='Null Versus Uninitialized',
         q='Both dereferences below are undefined behavior. Why is the first one usually the easier bug to find?',
         code=r'''int *p = NULL;
*p = 1;          /* first  */

int *q;
*q = 1;          /* second */''',
         options=['The compiler rejects the first one, so it never reaches run time',
                  'Page zero is unmapped, so the first stops at once at the error',
                  'NULL is checked by the C library, which prints a clear message',
                  'The first is defined to do nothing, so it cannot cause harm'],
         ok=1,
         why='B: on every mainstream operating system the page at address zero is unmapped, so writing through a null pointer kills the program immediately, at the faulty line. <code>q</code> holds whatever garbage was in its memory; that address may well be writable, so the program corrupts some unrelated object and continues, and the symptom appears far from the cause. Initialize every pointer, to a real address or to NULL.'),

    dict(kind='output', title='Reading And Writing Through A Pointer',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int count = 42;
    int *p = &count;
    printf("%d %d\n", count, *p);
    *p = 99;
    printf("%d\n", count);
    int other = 7;
    p = &other;
    *p += 1;
    printf("%d %d %d\n", count, other, *p);
    int *q = p;
    *q = *q * 10;
    printf("%d %d\n", other, p == q);
    return 0;
}''',
         answer='<pre>42 42\n99\n99 8 8\n80 1</pre><p><code>p</code> and <code>count</code> are different variables, but <code>*p</code> and <code>count</code> are the same object, so writing 99 through <code>p</code> changes <code>count</code>. Assigning <code>p = &amp;other</code> changes which object <code>p</code> refers to, not any value; <code>count</code> keeps 99. Copying the pointer into <code>q</code> gives a second name for <code>other</code>: <code>*q</code> becomes 80, and <code>p == q</code> is 1 because both hold the same address.</p>'),

    dict(kind='output', title='The swap That Works',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static void swap(int *a, int *b)
{
    int temp = *a;
    *a = *b;
    *b = temp;
}

int main(void)
{
    int x = 1, y = 2;
    swap(&x, &y);
    printf("x=%d y=%d\n", x, y);
    swap(&x, &x);
    printf("x=%d\n", x);
    int v[3] = { 7, 8, 9 };
    swap(&v[0], &v[2]);
    swap(v, v + 1);
    printf("%d %d %d\n", v[0], v[1], v[2]);
    return 0;
}''',
         answer='<pre>x=2 y=1\nx=2\n8 9 7</pre><p>The arguments are still copied, but what is copied now is the addresses, so <code>*a</code> and <code>*b</code> are the caller\'s own variables and the exchange reaches them. Swapping a variable with itself is harmless with a temporary: both pointers refer to <code>x</code>, and it keeps 2. The array elements have addresses too: after the first array swap <code>v</code> is 9 8 7, and <code>v</code> and <code>v + 1</code> (which decay to <code>&amp;v[0]</code> and <code>&amp;v[1]</code>) then give 8 9 7.</p>'),

    dict(kind='output', title='Decay And A Function That Changes The Array',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static void scale_all(int values[], size_t n, int factor)
{
    for (size_t i = 0; i < n; i++) {
        values[i] *= factor;
    }
}

int main(void)
{
    int values[5] = { 1, 2, 3, 4, 5 };
    size_t n = sizeof values / sizeof values[0];
    printf("%zu %d\n", n, sizeof values == 5 * sizeof(int));
    printf("%d %d %d\n", *values, *(values + 2), values[2]);
    scale_all(values, n, 10);
    scale_all(values + 3, 2, -1);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", values[i]);
    }
    putchar('\n');
    return 0;
}''',
         answer='<pre>5 1\n1 3 3\n10 20 30 -40 -50 </pre><p>Where the array is declared, <code>sizeof values</code> does not decay and gives the whole array, five <code>int</code>s, so the length computation works. In most other expressions <code>values</code> becomes a pointer to its first element, so <code>*values</code> is <code>values[0]</code> and <code>*(values + 2)</code> is, by definition, <code>values[2]</code>. <code>scale_all</code> receives a copied pointer into the caller\'s array, so its writes change the original. Passing <code>values + 3</code> with length 2 hands it just the last two elements.</p>'),

    dict(kind='classic', title='Three Ways A Pointer Goes Wrong',
         q='Name and explain the three ways a pointer can be invalid that this week describes, with a short example of each, and give the three habits that prevent most of them.',
         answer='<p><strong>Uninitialized (wild).</strong> <code>int *p; *p = 42;</code> A pointer that was never given a value holds garbage, like any uninitialized variable, so the write goes to an arbitrary address. A garbage <code>int</code> gives a wrong number; a garbage pointer corrupts memory somewhere unrelated.</p><p><strong>Null.</strong> <code>int *p = NULL; *p = 42;</code> NULL means "points at nothing" and is the usual "no result" value (<code>fopen</code>, <code>malloc</code>). Dereferencing it is undefined too, but in practice the program stops at once, because page zero is unmapped.</p><p><strong>Dangling.</strong> <code>int *make(void) { int local = 42; return &amp;local; }</code> The address was valid when taken, but the stack frame is gone when the caller uses it. GCC warns for this case; the heap version in week 20 cannot be caught by the compiler.</p><p>Habits: initialize every pointer when you declare it (to a real address or to NULL); set it to NULL when what it pointed to is gone; and check for NULL before dereferencing anything that can legitimately be null.</p>'),

    dict(kind='classic', title='The & That scanf Demands',
         q='Using pass-by-value and pointers, explain why <code>scanf("%d", &amp;age)</code> needs the <code>&amp;</code>. What happens if it is left out, and why is leaving out the <code>&amp;</code> in a call to <code>swap(int *a, int *b)</code> less dangerous?',
         answer='<p>C passes every argument by value, so <code>scanf</code> could never change <code>age</code> if it received only its value. Passing <code>&amp;age</code> copies the address instead; <code>scanf</code> writes through that copy, and the write reaches <code>age</code> itself. C has no pass-by-reference, only pass-by-value applied to addresses.</p><p>Without the <code>&amp;</code>, <code>scanf</code> receives the current value of <code>age</code>, an uninitialized integer, and treats it as an address to store into. That writes to an arbitrary place in memory: corruption or a crash, not a clean error.</p><p>For <code>swap(x, y)</code> the prototype says the parameters are <code>int *</code>, so passing an <code>int</code> is a type error the compiler reports ("makes pointer from integer without a cast"). <code>scanf</code> is a variadic function: its declaration says nothing about the types of the later arguments, so the language itself cannot check them. Only the compiler\'s format checking (<code>-Wformat</code>, in <code>-Wall</code>) catches it, and only when the format string is a literal.</p>'),
]
