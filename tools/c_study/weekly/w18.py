# Programming with C, week 18 study questions (English).
# The first 1 come unchanged from part2.py.

QUESTIONS = [
    dict(kind='output', week=18, title='Frames Down And Back Up',
         q='What does this program print?',
         code='''#include <stdio.h>

static void f(int n)
{
    if (n == 0) {
        printf("base ");
        return;
    }
    printf("%d ", n);
    f(n - 1);
    printf("%d ", n);
}

int main(void)
{
    f(3);
    putchar('\\n');
    return 0;
}
''',
         answer='<pre>3 2 1 base 1 2 3 \n</pre><p>The first <code>printf</code> runs on the way down, so it prints 3, 2, 1 before the base case. Each suspended frame still holds its own <code>n</code>; as the stack unwinds the second <code>printf</code> runs in the reverse order, giving 1, 2, 3.</p>'),

    dict(kind='mc', title='The Equality Base Case',
         q='What happens when this function is called as <code>fact(0)</code>?',
         code=r'''long fact(int n)
{
    if (n == 1) {
        return 1;
    }
    return n * fact(n - 1);
}''',
         options=['It recurses through -1, -2, ... until the stack overflows',
                  'It returns 1, because the empty product is defined as 1',
                  'It returns 0, because the first multiplication is by n = 0',
                  'It does not compile, because n can be zero or negative here'],
         ok=0,
         why='A: the base case stops only on the exact value 1. Starting from 0, every call moves further away from it, so the recursion never ends and the program dies with a stack overflow (or, since that is undefined, anything else). Guard the whole range the function cannot handle: <code>if (n &lt;= 1) return 1;</code>.'),

    dict(kind='mc', title='Which Call Is A Tail Call',
         q='In which <code>return</code> statement is the recursive call a tail call?',
         options=['<code>return n * fact(n - 1);</code>',
                  '<code>return fact_acc(n - 1, acc * n);</code>',
                  '<code>return 1 + count(list-&gt;next);</code>',
                  '<code>return fib(n - 1) + fib(n - 2);</code>'],
         ok=1,
         why='B: its result is returned directly, with nothing left to do afterwards, so a compiler may reuse the current frame. In A and C a multiplication or addition still has to happen after the call returns, and in D there are two calls whose results must be added. Remember that C does not require the optimization: GCC and Clang do it at <code>-O2</code>, not at <code>-O0</code>.'),

    dict(kind='mc', title='What Limits Recursion Depth',
         q='A recursive function reaches about 150,000 levels before the stack overflows. A <code>char buffer[1024];</code> is then added to it as a local. What happens to the maximum depth, and why?',
         options=['It falls sharply, to a few thousand: each frame is now about 1 KB larger',
                  'It stays the same: the limit is a fixed number of calls, not a number of bytes',
                  'It falls by exactly 1024 levels, one level for every byte of the new array',
                  'It rises, because the compiler moves large local arrays onto the heap for you'],
         ok=0,
         why='A: the depth limit is roughly the stack size divided by the frame size. With an 8 MB stack and a frame of a few dozen bytes the limit is in the hundreds of thousands; once each frame holds 1 KB more, it collapses to about 8,000. Frame size, not call count, consumes the stack, and C never moves locals to the heap on its own.'),

    dict(kind='mc', title='Why Naive Fibonacci Is Slow',
         q='<code>fib(n) = fib(n - 1) + fib(n - 2)</code>, written directly as a recursive function, takes seconds for n = 40. What is the cause?',
         options=['The same subproblems are recomputed again and again, so the work is exponential',
                  'Each function call is expensive, and any recursion is slower than a loop',
                  'The recursion is about 40 levels deep, which is close to the stack limit',
                  'The values overflow <code>long</code>, and the overflow handling is slow'],
         ok=0,
         why='A: each call spawns two more, and fib(10) alone is computed more than a million times inside fib(40). Memoizing the results makes the same recursive function linear, so recursion itself is not the problem. The depth is only about 40, far below any stack limit, and fib(40) easily fits in a <code>long</code>.'),

    dict(kind='output', title='Counting Calls In Naive Fibonacci',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static long calls = 0;

static long fib(int n)
{
    calls++;
    if (n <= 1) {
        return n;
    }
    return fib(n - 1) + fib(n - 2);
}

int main(void)
{
    for (int n = 0; n <= 6; n += 2) {
        calls = 0;
        long r = fib(n);
        printf("fib(%d) = %ld, %ld calls\n", n, r, calls);
    }
    return 0;
}
''',
         answer='<pre>fib(0) = 0, 1 calls\nfib(2) = 1, 3 calls\nfib(4) = 3, 9 calls\nfib(6) = 8, 25 calls\n</pre><p>The number of calls follows calls(n) = 1 + calls(n - 1) + calls(n - 2), with one call for n = 0 and n = 1, which works out to 2·fib(n + 1) - 1. It grows by roughly a factor of 1.6 per step, the same rate as the Fibonacci numbers themselves: for n = 30 it is already about 2.7 million calls.</p>'),

    dict(kind='output', title='Tracing A Recursive Binary Search',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static int find(const int *a, int lo, int hi, int t, int d)
{
    if (lo > hi) {
        printf("depth %d: empty\n", d);
        return -1;
    }
    int mid = lo + (hi - lo) / 2;
    printf("depth %d: [%d..%d] mid %d\n", d, lo, hi, mid);
    if (a[mid] == t) return mid;
    if (a[mid] < t) return find(a, mid + 1, hi, t, d + 1);
    return find(a, lo, mid - 1, t, d + 1);
}

int main(void)
{
    int a[] = { 2, 5, 8, 12, 16, 23, 38 };
    printf("-> %d\n", find(a, 0, 6, 23, 0));
    printf("-> %d\n", find(a, 0, 6, 7, 0));
    return 0;
}
''',
         answer='<pre>depth 0: [0..6] mid 3\ndepth 1: [4..6] mid 5\n-&gt; 5\ndepth 0: [0..6] mid 3\ndepth 1: [0..2] mid 1\ndepth 2: [2..2] mid 2\ndepth 3: empty\n-&gt; -1\n</pre><p>The arguments of each outer <code>printf</code> are evaluated first, so the trace appears before the result line. For 23: a[3] = 12 is too small, so the search moves right, and a[5] = 23 matches. For 7: 12 is too large, 5 too small, 8 too large, and the range becomes empty, which is the base case. Each step halves the range, so the depth is about log2 n.</p>'),

    dict(kind='classic', title='Write It Recursively: Digit Sum',
         q='Write <code>int digit_sum(unsigned n)</code> recursively, so that <code>digit_sum(4096)</code> is 19. State the base case and the quantity that strictly decreases.',
         answer='<pre>int digit_sum(unsigned n)\n{\n    if (n &lt; 10) {\n        return (int)n;            /* base case: one digit */\n    }\n    return (int)(n % 10) + digit_sum(n / 10);\n}</pre><p>The base case is any single-digit number, which is its own digit sum. The recursive call receives <code>n / 10</code>, which is strictly smaller than <code>n</code> whenever <code>n &gt;= 10</code> and is bounded below by 0, so the recursion must reach the base case. The depth equals the number of digits, at most 10 for a 32-bit <code>unsigned</code>, so stack use is no concern. Using <code>unsigned</code> also removes the negative inputs that would otherwise need their own guard.</p>'),

    dict(kind='classic', title='Recursion Or A Loop',
         q='For each task, say whether you would write it recursively or with a loop, and why: (a) summing the values in a singly linked list of a million nodes; (b) visiting every node of a balanced binary tree of a million nodes; (c) Towers of Hanoi.',
         answer='<p>(a) A loop. The structure is a linear sequence, so recursion would use one stack frame per node: a million frames can overflow the stack, and C does not guarantee tail-call optimization even if the call is written in tail position.</p><p>(b) Recursion. A tree contains subtrees, so the recursive version mirrors the data, and a balanced tree of a million nodes is only about 20 levels deep, which costs almost no stack.</p><p>(c) Recursion. The problem is defined recursively (move n - 1 disks aside, move the largest, move n - 1 back on top), the depth is only n, and the iterative version is hard to read.</p><p>The rule: use recursion when the data or the definition is recursive and the depth is logarithmic or otherwise bounded; use iteration for linear sequences.</p>'),

    dict(kind='classic', title='Two Fixes For Fibonacci',
         q='Show two ways to make Fibonacci linear instead of exponential, and say which one you would ship and why.',
         answer='<p>Memoization keeps the recursive structure but remembers each result, so every subproblem is computed once:</p><pre>long fib_memo(int n, long cache[])   /* cache zeroed, n + 1 slots */\n{\n    if (n &lt;= 1)        return n;\n    if (cache[n] != 0) return cache[n];\n    cache[n] = fib_memo(n - 1, cache) + fib_memo(n - 2, cache);\n    return cache[n];\n}</pre><p>Iteration keeps only the last two values:</p><pre>long fib_iter(int n)\n{\n    long a = 0, b = 1;\n    for (int i = 0; i &lt; n; i++) {\n        long next = a + b;\n        a = b;\n        b = next;\n    }\n    return a;\n}</pre><p>Both are O(n) in time. The iterative version is the one to ship: O(1) extra memory, no cache to size and zero, and no stack depth proportional to n. For fib(30) the memoized version makes 59 calls where the naive one makes about 2.7 million.</p>'),
]
