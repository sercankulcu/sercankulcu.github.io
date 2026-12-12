# Week 46 study questions: ABI and Interfacing with Other Languages.

QUESTIONS = [
    dict(kind='output', week=46, title='A Callback With Context',
         q='C code offers a visitor callback with a <code>void *</code> context, the pattern recommended for foreign callers. What does this program print?',
         code='''#include <stdio.h>
#include <stddef.h>

typedef int (*Visitor)(double value, void *context);

typedef struct {
    double total;
    int    seen;
} Acc;

static int add_until_negative(double value, void *context)
{
    Acc *a = context;
    if (value < 0.0) return 1;
    a->total += value;
    a->seen++;
    return 0;
}

static void each(const double *values, size_t count, Visitor visit, void *context)
{
    for (size_t i = 0; i < count; i++) {
        if (visit(values[i], context) != 0) break;
    }
}

int main(void)
{
    const double data[] = { 1.5, 2.5, 4.0, -1.0, 8.0 };
    Acc acc = { 0.0, 0 };
    each(data, 5, add_until_negative, &acc);
    printf("seen=%d total=%.1f\\n", acc.seen, acc.total);
    return 0;
}''',
         answer='<pre>seen=3 total=8.0</pre><p>A non-zero return from the visitor stops the iteration, so 1.5, 2.5 and 4.0 are added and the 8.0 after the negative value is never visited. All state travels through the explicit context pointer, with no globals.</p>'),

    dict(kind='mc', week=46, title='The Missing Guard',
         q='A C++ program includes <code>mathlib.h</code> and links with <code>-lmathlib</code>, but the link fails with an undefined reference to <code>ml_add(int, int)</code>. <code>nm -D libmathlib.so</code> does list <code>ml_add</code>. What is the cause?',
         options=[
             'The library was built without -fPIC, so its symbols are hidden.',
             'C++ cannot call a C function that takes its arguments by value.',
             'The header lacks extern "C", so C++ looks for a mangled name.',
             'C++ programs need the C library loaded first with dlopen.',
         ], ok=2,
         why='C: without C linkage the C++ compiler encodes the parameter types in the symbol and asks the linker for <code>_Z6ml_addii</code>, which the C library does not export. The <code>#ifdef __cplusplus extern "C" { ... }</code> guard in the header makes one header serve both languages. Nothing about argument passing or <code>-fPIC</code> is involved.'),

    dict(kind='mc', week=46, title='Where The Arguments Go',
         q='On x86-64 Linux (System V ABI), where does the caller put the four arguments of <code>ml_scale(in, out, count, factor)</code>, declared as <code>(const double *, double *, size_t, double)</code>?',
         options=[
             'All four on the stack, pushed from right to left.',
             'in, out, count, factor in rdi, rsi, rdx and rcx.',
             'in, out, count in rcx, rdx, r8; factor in xmm3.',
             'in, out, count in rdi, rsi, rdx; factor in xmm0.',
         ], ok=3,
         why='D: System V passes the first six integer and pointer arguments in rdi, rsi, rdx, rcx, r8, r9 and the first eight floating-point arguments in xmm0 to xmm7, each class counted separately. Option C is the Windows x64 convention, which assigns registers by position; that difference is why a library built for one does not link against the other.'),

    dict(kind='mc', week=46, title='ctypes Without A restype',
         q='A Python script loads the library with ctypes and calls <code>lib.ml_mean(data, 5, None)</code>, but it never sets <code>lib.ml_mean.restype</code>. What happens?',
         options=[
             'ctypes raises an exception because the return type is unknown.',
             'ctypes assumes int, so the double result is silently wrong.',
             'ctypes reads the debug information and finds the double type.',
             'It works, because a Python number converts to double anyway.',
         ], ok=1,
         why='B: ctypes cannot see the C prototype, so it assumes every function returns int. On x86-64 a double comes back in xmm0, while ctypes reads rax, so the script prints a meaningless integer with no error. That is why the worked example declares <code>argtypes</code> and <code>restype</code> for every function.'),

    dict(kind='mc', week=46, title='Checking Overflow Correctly',
         q='Why is <code>if (__builtin_add_overflow(a, b, &amp;sum))</code> a better test for signed <code>int</code> overflow than computing <code>a + b</code> and then checking whether the sum went negative?',
         options=[
             'It adds without undefined behavior, so it cannot be optimized away.',
             'It uses a 128-bit addition internally, so it is always faster.',
             'It also catches overflow in unsigned types, which the check cannot.',
             'It traps at run time instead of returning a wrong sum to the caller.',
         ], ok=0,
         why='A: signed overflow is undefined, so the compiler may assume <code>a + b</code> never overflows and delete the after-the-fact check. The builtin performs the addition and reports overflow without ever executing the undefined operation, and it returns a flag rather than trapping. C23 standardizes the same idea in <code>&lt;stdckdint.h&gt;</code>.'),

    dict(kind='output', week=46, title='A Caller-Supplied Buffer',
         q='For foreign callers the notes prefer a caller-supplied buffer to returning a pointer to static data. This function copies what fits and returns the length it needed, like <code>snprintf</code>. What does the program print?',
         code=r'''#include <stdio.h>
#include <string.h>

static size_t ml_describe(int code, char *buf, size_t size)
{
    const char *text = code == 0 ? "ok" : "empty input";
    size_t len = strlen(text);
    if (size > 0) {
        size_t n = len < size - 1 ? len : size - 1;
        memcpy(buf, text, n);
        buf[n] = '\0';
    }
    return len;
}

int main(void)
{
    char small[6], big[32];
    size_t need = ml_describe(2, small, sizeof small);
    printf("need %zu, got \"%s\"\n", need, small);
    need = ml_describe(2, big, sizeof big);
    printf("need %zu, got \"%s\"\n", need, big);
    printf("need %zu\n", ml_describe(0, NULL, 0));
    return 0;
}''',
         answer='<pre>need 11, got "empty"\nneed 11, got "empty input"\nneed 2</pre><p>The six-byte buffer receives five characters and the terminator, and the return value tells the caller that 11 characters (plus one byte for the terminator) were needed. Calling with size 0 and NULL is a pure size query. The caller owns the memory throughout, so no language has to free anything that C allocated, and nothing is shared between threads.</p>'),

    dict(kind='output', week=46, title='__builtin_add_overflow At The Edge',
         q='What does this program print? (It prints distances from <code>INT_MAX</code> so the output does not depend on the width of int.)',
         code=r'''#include <stdio.h>
#include <limits.h>

int main(void)
{
    const int b[] = { 1, 2, -5 };
    for (int i = 0; i < 3; i++) {
        int sum;
        if (__builtin_add_overflow(INT_MAX - 1, b[i], &sum))
            printf("INT_MAX - 1 + %d: overflow\n", b[i]);
        else
            printf("INT_MAX - 1 + %d = INT_MAX - %d\n",
                   b[i], INT_MAX - sum);
    }
    return 0;
}''',
         answer='<pre>INT_MAX - 1 + 1 = INT_MAX - 0\nINT_MAX - 1 + 2: overflow\nINT_MAX - 1 + -5 = INT_MAX - 6</pre><p>The builtin returns true exactly when the mathematical result does not fit in <code>sum</code>, and in that case the program never uses the wrapped value. The addition itself is performed without undefined behavior, so there is nothing for the optimizer to assume away, unlike <code>a + b &lt; a</code> written after the fact.</p>'),

    dict(kind='classic', week=46, title='A Callback That Outlives Its Call',
         q='In the ctypes script, <code>lib.ml_each(data, 5, VISITOR(on_value), None)</code> with the callback created inline works. A different C library stores the callback with <code>set_logger(VISITOR(log_fn))</code> and calls it later; that program crashes at random. Explain why, and give the fix.',
         answer='<p><code>VISITOR(log_fn)</code> creates a small piece of executable code (a thunk) owned by a Python object. While a call is in progress, ctypes keeps its arguments alive, so <code>ml_each</code> is safe. After <code>set_logger</code> returns, nothing references the temporary object, the garbage collector frees it, and C keeps a raw function pointer into freed memory. The next log call jumps into it: week 13\'s dangling pointer, across a language boundary.</p><p>Keep a reference for as long as C may call back, for example <code>logger = VISITOR(log_fn)</code> at module level or as an attribute of the object that owns the registration, and clear it only after an explicit unregister call. A C API meant for such callers should make that lifetime explicit with a register and an unregister function.</p>'),

    dict(kind='classic', week=46, title='Make This API Foreign-Friendly',
         q='This header is pleasant to use from C. Explain why each declaration is hard to call from Python or Rust, and propose a replacement.',
         code=r'''typedef struct { double x, y; } Point;

Point       centroid(Point pts[], int n);
int         log_msg(const char *fmt, ...);
const char *last_error(void);
#define     AREA(w, h) ((w) * (h))''',
         answer='<p><b>Struct by value</b> (<code>Point</code> returned and laid out in an array): every binding must replicate the layout, padding and the ABI rule for returning small structs exactly, and any change breaks them silently. Take output pointers, <code>int centroid(const double *xs, const double *ys, size_t n, double *cx, double *cy)</code>, or use an opaque handle.</p><p><b>Variadic</b> <code>log_msg</code>: most FFIs cannot call variadic functions portably. Offer <code>log_text(const char *msg)</code> and let the caller format.</p><p><b>Pointer to static data</b> from <code>last_error</code>: its lifetime is unclear and it is not thread-safe. Return a status code and offer <code>size_t error_text(int code, char *buf, size_t size)</code> with a caller-supplied buffer.</p><p><b>Function-like macro</b> <code>AREA</code>: it does not exist in the library at all, so no other language can see it. Make it a real exported function.</p><p>The rule is a narrow, opaque, explicit surface: handles, arrays plus counts, explicit return codes, and one free function per allocating function.</p>'),

    dict(kind='classic', week=46, title='Who Frees Memory That Crosses',
         q='<code>ml_make_range</code> returns a <code>malloc</code>ed array to Python or Rust. Why does the library also export <code>ml_free</code> instead of letting the caller call <code>free()</code>? Describe the two ownership patterns that avoid the problem.',
         answer='<p>The caller\'s allocator is not necessarily the library\'s. On Windows a library and its host can be linked against different C runtimes, each with its own heap, so a block from one passed to the other\'s <code>free</code> corrupts both heaps. Rust and Python have their own allocators too. Exporting <code>ml_free</code> keeps allocation and deallocation in the same runtime, and the caller never needs to know which allocator produced the block.</p><p><b>C allocates, C frees</b>: every allocating function has a matching release function (<code>ml_make_range</code> and <code>ml_free</code>, <code>ml_acc_create</code> and <code>ml_acc_destroy</code>), and the documentation says which one to use. <b>Caller allocates, caller frees</b>: the function takes a buffer and its size, as <code>ml_scale</code> does, so no ownership crosses the boundary at all. The second is simpler and safer whenever the caller can know the size in advance.</p>'),
]
