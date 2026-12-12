QUESTIONS = [
    dict(kind='classic', week=11, title='Pass By Value And The Swap',
         q='A student writes <code>void swap(int a, int b)</code> that exchanges its two parameters through a temporary, and calls <code>swap(x, y)</code>. It compiles without warnings, yet <code>x</code> and <code>y</code> are unchanged. Explain why, what the function must receive instead, and how a function that can fail should report it.',
         answer='<p>C passes every argument by value: the parameters <code>a</code> and <code>b</code> are separate variables initialized with copies of <code>x</code> and <code>y</code>. The function swaps the copies and then its stack frame is discarded, so the caller\'s variables are never touched. This is a guarantee, not a defect: a function cannot silently alter variables it was handed.</p><p>To modify the caller\'s variables the function must receive their addresses: <code>void swap(int *a, int *b)</code>, called as <code>swap(&amp;x, &amp;y)</code>, using <code>*a</code> and <code>*b</code> in the body. The addresses are still copied, but both copies refer to the same objects. This is also why <code>scanf</code> needs <code>&amp;</code>.</p><p>C has no exceptions, so a function that can fail reports it through its result: return a value outside the valid range (for example <code>n</code> for "not found"), or return a status such as <code>bool</code> and write the real result through a pointer, or return <code>NULL</code> for pointer results. The caller must check it.</p>'),

    dict(kind='mc', title='Declaration Or Definition',
         q='Which statement about the line <code>int add(int left, int right);</code> is true?',
         options=['It is a definition, and the compiler builds the body from it',
                  'It is a prototype; it may repeat, but the body appears once',
                  'It is a call with two arguments whose result is discarded',
                  'It is invalid, because a prototype may not name its parameters'],
         ok=1,
         why='B: a declaration (prototype) states the name, return type and parameter types and ends with a semicolon; a definition adds the body. A program may contain many identical declarations of a function but exactly one definition, which is why declarations later move into headers. Parameter names in a prototype are optional and worth writing, because they tell the reader which argument is which.'),

    dict(kind='mc', title='Empty Parentheses Before C23',
         q='A file declares <code>int f();</code> and later calls <code>f(1, 2, 3)</code>. Compiled with <code>-std=c17</code>, what happens at the call?',
         options=['A compile error, because <code>f</code> was declared with no parameters',
                  'It compiles with no argument check, since () means "unspecified"',
                  'A link error, because the call does not match the declaration',
                  'The extra arguments are dropped and <code>f</code> receives none'],
         ok=1,
         why='B: before C23, empty parentheses in a declaration mean "the parameters are unspecified", which tells the compiler to check nothing at the call. That switches off the very checking prototypes exist to provide. Write <code>int f(void);</code> and the call with three arguments becomes an error. C23 finally made <code>()</code> mean <code>(void)</code>, but the explicit form is correct everywhere.'),

    dict(kind='mc', title='Returning The Address Of A Local',
         q='What is wrong with this function?',
         code=r'''int *make(void)
{
    int local = 42;
    return &local;
}''',
         options=['Nothing; <code>local</code> lives on until the program ends',
                  'The frame is discarded on return, so the pointer dangles',
                  'It does not compile, since a local\'s address cannot be taken',
                  'Nothing; the compiler moves <code>local</code> to the heap'],
         ok=1,
         why='B: <code>local</code> lives in the function\'s stack frame, which is popped when the function returns; the memory then belongs to whatever is called next. Taking the address is legal and the code compiles (GCC warns "function returns address of local variable"), but using the returned pointer is undefined behavior. It often seems to work because the value has not been overwritten yet, which makes the bug harder to find. Return by value, or let the caller supply the storage.'),

    dict(kind='mc', title='What static Means On A Function',
         q='What does the keyword do in <code>static int helper(int x) { ... }</code>?',
         options=['It keeps the function\'s local variables alive between calls',
                  'It limits the name <code>helper</code> to the current source file',
                  'It makes the compiler evaluate the function at compile time',
                  'It forbids the function from calling itself recursively'],
         ok=1,
         why='B: on a function, <code>static</code> gives the name internal linkage, so no other source file can see or call it. Use it for every helper that is not part of the file\'s public interface: it prevents name collisions at link time, lets the compiler inline more freely, and documents intent. The first option describes <code>static</code> on a local variable, which is a different use of the same keyword.'),

    dict(kind='output', title='Copies In Separate Frames',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static void swap(int a, int b)
{
    int temp = a;
    a = b;
    b = temp;
    printf("inside: a=%d b=%d\n", a, b);
}

static int doubled(int n)
{
    n = n * 2;
    return n;
}

int main(void)
{
    int x = 1, y = 2;
    swap(x, y);
    printf("after: x=%d y=%d\n", x, y);
    int v = 5;
    printf("v=%d w=%d\n", v, doubled(v));
    return 0;
}''',
         answer='<pre>inside: a=2 b=1\nafter: x=1 y=2\nv=5 w=10</pre><p>The swap really happens, but to the copies: <code>a</code> and <code>b</code> are separate variables in <code>swap</code>\'s frame, initialized from <code>x</code> and <code>y</code>, and that frame is discarded on return. <code>doubled</code> also changes only its own copy <code>n</code>; the caller sees the new value because the function <em>returns</em> it, while <code>v</code> stays 5. Returning a result is the normal way for a function to give a value back.</p>'),

    dict(kind='output', title='A Status And An Output Parameter',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

static bool mean(const int v[], size_t n, double *out)
{
    if (n == 0) {
        return false;
    }
    int total = 0;
    for (size_t i = 0; i < n; i++) total += v[i];
    *out = (double)total / (double)n;
    return true;
}

int main(void)
{
    const int s[] = { 88, 92, 79, 95 };
    double m = -1.0;
    bool ok = mean(s, 4, &m);
    printf("%d %.2f\n", ok, m);
    m = -1.0;
    ok = mean(s, 0, &m);
    printf("%d %.2f\n", ok, m);
    return 0;
}''',
         answer='<pre>1 88.50\n0 -1.00</pre><p>The function returns a status and writes the result through a pointer, the convention to use when every value of the result type could be legitimate. For four scores the total is 354 and the mean 88.5; the cast makes the division floating-point. For an empty array the function refuses instead of dividing by zero, returns <code>false</code> (printed as 0) and leaves <code>m</code> untouched, so it still holds -1.00. The caller must check the status before trusting <code>m</code>.</p>'),

    dict(kind='output', title='Frames Pushed And Popped',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int sum(int a, int b)
{
    puts("    enter sum");
    int r = a + b;
    puts("    leave sum");
    return r;
}

static int average(int a, int b)
{
    puts("  enter average");
    int r = sum(a, b) / 2;
    puts("  leave average");
    return r;
}

int main(void)
{
    puts("enter main");
    int r = average(7, 10);
    printf("result %d\n", r);
    return 0;
}''',
         answer='<pre>enter main\n  enter average\n    enter sum\n    leave sum\n  leave average\nresult 8</pre><p>Each call pushes a new frame on top of the caller\'s, and each return pops it, so calls finish in the reverse order in which they started: <code>sum</code> leaves before <code>average</code>, which leaves before <code>main</code> prints. The three variables named <code>r</code> live in three different frames and never interfere. 7 + 10 is 17, and the integer division by 2 gives 8.</p>'),

    dict(kind='classic', title='Why Prototypes Matter',
         q='Explain what a prototype lets the compiler do at a call. What went wrong in C89 when <code>double result = square(3.0);</code> was compiled with no declaration of <code>square</code> in scope, and what does a modern compiler do instead?',
         answer='<p>A prototype gives the compiler the function\'s interface before the call: the number and types of the parameters and the return type. With it the compiler can check the number of arguments, convert each argument to the parameter type, and treat the return value correctly.</p><p>In C89 a call to an undeclared function was allowed: the compiler assumed <code>int square()</code>, returning <code>int</code> with unknown parameters, and checked nothing. The <code>double</code> argument was passed as a <code>double</code> but read by the function as whatever it expected, and the returned <code>double</code> was read as an <code>int</code>. The result was garbage with no diagnostic at all.</p><p>Since C99 an implicit declaration is not allowed, and modern compilers report <code>implicit declaration of function \'square\'</code> as an error. The fix is to define the function above its first use or declare it at the top of the file (later, in a header), and to write <code>(void)</code> for an empty parameter list so the check is not switched off.</p>'),

    dict(kind='classic', title='Decomposing A Long main',
         q='A working program computes the count, mean, highest, lowest and number of passing scores, all inside <code>main</code>, dividing the total by <code>n</code> without a check. Describe how you would split it into functions, and name three concrete benefits of the split.',
         answer='<p>Give each job its own function with a name that needs no "and": <code>sum</code>, <code>mean</code>, <code>maximum</code>, <code>minimum</code>, <code>count_at_least</code>, and <code>print_report</code> to lay out the output. Each takes <code>const int values[]</code> and <code>size_t n</code>, is marked <code>static</code> because it is a file-local helper, and <code>main</code> shrinks to setting up the data and calling <code>print_report</code>.</p><p>Benefits:</p><ul><li><strong>Edge cases become visible.</strong> Writing <code>mean</code> as its own function forces the question "what if <code>n</code> is 0?", and the answer becomes part of its contract, for example <code>bool mean(const int v[], size_t n, double *out)</code>.</li><li><strong>Each piece is testable.</strong> <code>maximum</code> can be called with one element, sorted data or equal values, separately from the rest.</li><li><strong><code>const</code> is enforced.</strong> A function that only reads its array says so, and an accidental write inside it becomes a compile error.</li></ul><p>A reader who wants the report layout can also read <code>print_report</code> alone instead of holding the whole program in mind.</p>'),
]
