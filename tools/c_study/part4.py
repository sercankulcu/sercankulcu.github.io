# Study questions for "Programming with C", Professional level (weeks 43-56).

QUESTIONS = [
    # ---------------- multiple choice ----------------
    dict(kind='mc', week=43, title='Exit Code 125 In Bisect',
         q='You run <code>git bisect run ./check.sh</code>. For one commit in the middle of the range the project does not even compile, and the script exits with status 125. What does git do with that commit?',
         options=[
             'It records the commit as bad and searches the older half.',
             'It skips the commit as untestable and tests a neighboring one.',
             'It stops the bisection and reports the build failure to you.',
             'It records the commit as good and searches the newer half.',
         ], ok=1,
         why='B: exit code 125 tells <code>git bisect run</code> that the commit cannot be tested, so it is skipped rather than judged. Without it, a commit that fails to build is blamed and the search converges on the wrong change.'),

    dict(kind='mc', week=45, title='A Silent ABI Break',
         q='A shared library <code>libfoo.so.2</code> ships a public header. Which change to that header keeps every existing program compiling but still breaks the ABI of programs that are already built?',
         options=[
             'Declaring one additional function at the end of the header.',
             'Renaming an exported function and updating the header to match.',
             'Inserting a member in the middle of a struct defined in the header.',
             'Adding a new parameter to an existing exported function in the header.',
         ], ok=2,
         why='C: callers compiled against the old header use the old size and offsets of the visible struct, so a new member makes them read and write the wrong bytes while their source still compiles. A new function is safe, and a rename or a new parameter breaks the API too, so the compiler reports it.'),

    dict(kind='mc', week=47, title='The Idle Server At 100 Percent',
         q='A single-threaded <code>epoll</code> server with one connected, idle client uses 100% of a core. Every client socket was registered with <code>EPOLLIN | EPOLLOUT</code> and the registration is never changed. What is the most likely cause?',
         options=[
             'The socket is nearly always writable, so epoll_wait returns at once.',
             'Edge-triggered mode is on and the loop did not read until EAGAIN.',
             'epoll_wait scans every registered descriptor, which costs O(n) per call.',
             'recv returned EAGAIN and the loop treated that as a fatal error.',
         ], ok=0,
         why='A: a socket with room in its send buffer is writable nearly all the time, so <code>epoll_wait</code> keeps returning immediately and the loop spins. Ask for writability only while output is pending. An undrained edge-triggered socket makes a connection hang, not spin, and epoll is O(ready), not O(n).'),

    dict(kind='mc', week=48, title='Fuzzing Without Sanitizers',
         q='A libFuzzer target for a C parser is built with <code>-fsanitize=fuzzer</code> only. It runs for hours and reports nothing, although the parser has a heap overflow in a rarely used branch. Why can that happen?',
         options=[
             'Coverage guidance is switched off unless a sanitizer is also enabled.',
             'Only crashes, hangs and aborts are observed; the overflow ran silently.',
             'A fuzz target that allocates memory is never allowed to find overflows.',
             'The seed corpus must be empty for an overflow to be reported.',
         ], ok=1,
         why='B: a fuzzer only observes crashes, hangs and aborts. Most C memory errors corrupt a neighbor and let the program finish normally. AddressSanitizer and UBSan turn those silent defects into immediate failures, so the fuzzer supplies the inputs and the sanitizer supplies the detection.'),

    dict(kind='mc', week=49, title='Where Globals Live In The Image',
         q='On a bare-metal Cortex-M target, a program defines the two globals below. Which statement about the firmware image and the startup code is correct?',
         code='static uint32_t boot_marker = 0xDEADBEEF;\nstatic uint32_t counter;',
         options=[
             'Both initial values are stored in flash and startup only copies them to RAM.',
             'Neither is stored in flash, because the hardware initializes RAM at power-on.',
             'The value of counter is stored in flash too, as the zero must be recorded.',
             'The value of boot_marker is stored in flash and copied; counter is just cleared.',
         ], ok=3,
         why='D: <code>boot_marker</code> lives in .data, so its initial value sits in flash and the reset handler copies it to RAM. <code>counter</code> lives in .bss, which takes no space in the image: only its size is recorded and the reset handler clears that much RAM. RAM is not initialized at power-on.'),

    dict(kind='mc', week=50, title='Clearing A Write-One-To-Clear Flag',
         q='The manual says bit 4 of <code>ICR</code> is write-one-to-clear and other bits of the same register are also write-one-to-clear flags. A colleague writes the line below to acknowledge only that interrupt. What is wrong with it?',
         code='UART0->ICR |= ICR_RXIC;   /* ICR_RXIC is bit 4 */',
         options=[
             'The |= operator is not allowed on a volatile register object.',
             'It reads every pending flag, and writing them back clears them too.',
             'It writes a zero to bit 4, so the flag is never cleared at all.',
             'Nothing is wrong, because read-modify-write preserves the other bits.',
         ], ok=1,
         why='B: for a write-one-to-clear register the read returns every pending flag, and writing that value back writes a 1 to each of them. The correct code writes only the bit you mean: <code>UART0-&gt;ICR = ICR_RXIC;</code>. The usual preserve-the-others reasoning is backwards for these registers.'),

    dict(kind='mc', week=51, title='A Torn 64-Bit Read',
         q='On a 32-bit core, an ISR increments the counter below every millisecond. Main code runs <code>uint64_t now = micros;</code> with interrupts enabled. What can go wrong?',
         code='static volatile uint64_t micros;',
         options=[
             'The compiler may hoist the load out of a loop, because volatile is missing.',
             'The ISR is not allowed to write a variable that is 64 bits wide.',
             'The read takes two loads; an interrupt between them gives a mixed value.',
             'Nothing, because volatile makes every access to the variable atomic.',
         ], ok=2,
         why='C: volatile only forces each access to really touch memory. It gives no atomicity, and a 64-bit read on a 32-bit core is two instructions. Read it inside a critical section or use an atomic type.'),

    dict(kind='mc', week=52, title='Reading A Linker Symbol',
         q='A linker script defines <code>_data_start = .;</code>. C code declares and uses the symbol as shown. What does the second line do?',
         code='extern uint32_t _data_start;\nuint32_t v = _data_start;',
         options=[
             'It sets v to the address where .data starts.',
             'It fails at link time, because the symbol has no storage.',
             'It sets v to zero, because a symbol without storage has no value.',
             'It sets v to the word stored at that address, not to the address itself.',
         ], ok=3,
         why='D: the linker records only an address, so the declaration describes a variable located at that address. Reading it reads whatever bytes are there. To get the address write <code>&amp;_data_start</code>, or declare the symbol as an array so that the name already is the address.'),

    dict(kind='mc', week=54, title='Priority Inversion With A Semaphore',
         q='A low-priority task holds a binary semaphore that protects shared data. A high-priority task then blocks on it, and a medium-priority task that never blocks becomes ready. What happens, and what is the usual remedy?',
         options=[
             'The low task inherits the high priority, so the medium task cannot delay anything.',
             'The high task waits behind the medium one without bound; use a mutex.',
             'The high task and the low task deadlock; use a counting semaphore instead.',
             'The high task preempts the low one and takes the semaphore anyway.',
         ], ok=1,
         why='B: the medium task preempts the owner, so the high task waits behind a task it does not interact with. A binary semaphore has no owner and no inheritance. A mutex records its owner and temporarily raises it to the waiter\'s priority, which bounds the wait. This is what reset Mars Pathfinder.'),

    dict(kind='mc', week=55, title='Why The Firmware Takes A Hal',
         q='<code>protocol_poll(Protocol *p)</code> reads bytes and writes replies only through function pointers stored in a <code>Hal</code> struct, and register access lives in a separate device file. What is the main benefit?',
         options=[
             'Calls through function pointers are faster than direct register access.',
             'The compiler can then omit volatile from the register definitions.',
             'The logic can run on the host with a fake Hal under sanitizers and a fuzzer.',
             'The Cortex-M ABI requires peripherals to be reached through function pointers.',
         ], ok=2,
         why='C: with the hardware behind a boundary, the protocol logic becomes ordinary C. A fake Hal scripts the input, captures the output and controls time, so tests, sanitizers and fuzzing run on the host. Only the thin driver layer needs the simulator or the device.'),

    # ---------------- output ----------------
    dict(kind='output', week=44, title='The Inverted strcmp',
         q='A reviewer compared a buggy condition with the intended one. What does this program print?',
         code='''#include <stdio.h>
#include <string.h>

int main(void)
{
    const char *keys[] = { "timeout", "name", "retries" };
    for (int i = 0; i < 3; i++) {
        int buggy = strcmp(keys[i], "timeout") ? 1 : 0;
        int fixed = strcmp(keys[i], "timeout") == 0 ? 1 : 0;
        printf("%-8s buggy=%d fixed=%d\\n", keys[i], buggy, fixed);
    }
    return 0;
}''',
         answer='<pre>timeout  buggy=0 fixed=1\nname     buggy=1 fixed=0\nretries  buggy=1 fixed=0</pre><p><code>strcmp</code> returns 0 when the strings are equal, so the bare condition is true for every key except "timeout". In the reviewed patch this made every other key set the timeout. The compiler cannot warn about it.</p>'),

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

    dict(kind='output', week=47, title='Framing Lines From A Stream',
         q='A stream has no message boundaries, so the event-loop server keeps leftover bytes between reads. What does this program print?',
         code='''#include <stdio.h>
#include <string.h>

#define BUF_SIZE 16

static char   in[BUF_SIZE];
static size_t in_used;

static void feed(const char *chunk)
{
    size_t n = strlen(chunk);
    memcpy(in + in_used, chunk, n);
    in_used += n;

    char *start = in;
    char *nl;
    while ((nl = memchr(start, '\\n', (size_t)(in + in_used - start))) != NULL) {
        printf("line: %.*s\\n", (int)(nl - start), start);
        start = nl + 1;
    }
    size_t leftover = (size_t)(in + in_used - start);
    memmove(in, start, leftover);
    in_used = leftover;
    printf("kept %zu byte(s)\\n", in_used);
}

int main(void)
{
    feed("ab");
    feed("c\\nde");
    feed("f\\ng");
    feed("\\n");
    return 0;
}''',
         answer='<pre>kept 2 byte(s)\nline: abc\nkept 2 byte(s)\nline: def\nkept 1 byte(s)\nline: g\nkept 0 byte(s)</pre><p>A line may arrive in pieces, so incomplete data stays in the buffer and is moved to the front after each read. "abc" is complete only when the second chunk brings the newline, and "g" only when the last chunk does.</p>'),

    dict(kind='output', week=51, title='A Ring Buffer Holds One Less',
         q='This single-producer, single-consumer ring buffer has 8 slots and treats head equal to tail as empty. What does the program print?',
         code='''#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>

#define RING_SIZE 8

static uint8_t data[RING_SIZE];
static uint8_t head, tail;

static bool push(uint8_t v)
{
    uint8_t next = (uint8_t)((head + 1u) % RING_SIZE);
    if (next == tail) return false;
    data[head] = v;
    head = next;
    return true;
}

static bool pop(uint8_t *out)
{
    if (tail == head) return false;
    *out = data[tail];
    tail = (uint8_t)((tail + 1u) % RING_SIZE);
    return true;
}

int main(void)
{
    int accepted = 0;
    for (uint8_t v = 1; v <= 10; v++) {
        if (push(v)) accepted++;
    }
    printf("accepted %d of 10\\n", accepted);

    uint8_t x;
    for (int i = 0; i < 3 && pop(&x); i++) printf("%d ", x);
    printf("\\n");

    for (uint8_t v = 11; v <= 14; v++) {
        printf("push %d: %s\\n", v, push(v) ? "ok" : "refused");
    }
    while (pop(&x)) printf("%d ", x);
    printf("\\n");
    return 0;
}''',
         answer='<pre>accepted 7 of 10\n1 2 3 \npush 11: ok\npush 12: ok\npush 13: ok\npush 14: refused\n4 5 6 7 11 12 13 </pre><p>The buffer must keep one slot unused to tell full from empty, so 8 slots hold 7 values. After three pops there is room for three more, so 14 is refused. The indices wrap with the modulo, and the oldest values come out first. Each line ends with a space after the last number.</p>'),

    dict(kind='output', week=53, title='Q16.16 Fixed-Point Arithmetic',
         q='This program uses the Q16.16 format from the notes, with a 64-bit intermediate in the multiplication. What does it print? Note the last line.',
         code='''#include <stdio.h>
#include <stdint.h>

typedef int32_t q16_t;
#define Q16_SHIFT 16
#define INT_TO_Q16(n) ((q16_t)((n) * (1 << Q16_SHIFT)))

static q16_t q16_mul(q16_t a, q16_t b)
{
    return (q16_t)(((int64_t)a * b) >> Q16_SHIFT);
}

static q16_t q16_div(q16_t a, q16_t b)
{
    return (q16_t)((((int64_t)a) << Q16_SHIFT) / b);
}

static void show(const char *label, q16_t q)
{
    unsigned whole = (unsigned)(q >> Q16_SHIFT);
    unsigned frac  = ((unsigned)(q & 0xFFFF) * 1000u) >> Q16_SHIFT;
    printf("%-6s raw=%ld  %u.%03u\\n", label, (long)q, whole, frac);
}

int main(void)
{
    q16_t a = INT_TO_Q16(3);
    q16_t b = q16_div(INT_TO_Q16(1), INT_TO_Q16(4));
    q16_t c = q16_div(INT_TO_Q16(1), INT_TO_Q16(10));
    show("a", a);
    show("b", b);
    show("a*b", q16_mul(a, b));
    show("a/b", q16_div(a, b));
    show("1/10", c);
    return 0;
}''',
         answer='<pre>a      raw=196608  3.000\nb      raw=16384  0.250\na*b    raw=49152  0.750\na/b    raw=786432  12.000\n1/10   raw=6553  0.099</pre><p>3.0 is 3 * 65536 and 0.25 is 16384. The product of the raw values is a Q32.32 number, so the 64-bit intermediate shifted right by 16 gives 49152, which is 0.75. One tenth is not representable: 65536 / 10 truncates to 6553, which prints as 0.099. All values are non-negative here, so the right shifts are well defined.</p>'),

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

    # ---------------- classic ----------------
    dict(kind='classic', week=44, title='Reviewing Only The Green Lines',
         q='A pull request is mostly additions, but it also deletes one line, <code>if (len &gt;= sizeof buf) return -1;</code>, as a "cleanup". Why is it risky to review only the added lines of a C diff? Name three checks from a memory-safety review list and the defect each one catches.',
         answer='<p>Removing code can introduce a defect just as adding code can, and the eye is drawn to additions. A deleted bounds check, <code>free</code> or NULL guard leaves no trace in the added half, so it is visible only in the removed lines. Read the red half as carefully as the green, and run <code>git log -S</code> on the deleted guard to see which bug it fixed.</p><p>Three checks from the list: (1) every allocation is checked for NULL, which catches a null dereference on failure; (2) every buffer write is bounded and has room for the terminator, which catches stack and heap overflows from <code>strcpy</code> or an unbounded <code>%s</code>; (3) every path, including early returns, frees what it allocated, which catches leaks and, with a cleanup label, double frees.</p>'),

    dict(kind='classic', week=53, title='Pools Instead Of malloc',
         q='Why do embedded coding standards forbid <code>malloc</code> after initialization, and how does a fixed-block pool solve the problem? What does the pool cost you?',
         answer='<p>The decisive reason is fragmentation: a device that runs for months and allocates and frees varying sizes ends up with free memory in pieces too small to use, and nothing restarts it. A general allocator also has unbounded allocation time, which breaks deadlines, and failure has nowhere to be reported. It is impossible to prove that a general heap cannot run out.</p><p>A fixed-block pool keeps every block the same size on a free list stored inside the free blocks, so any free block satisfies any request. Allocation and release are a few pointer assignments with identical timing and no search or coalescing, and fragmentation cannot happen. The only failure is honest exhaustion: <code>pool_alloc</code> returns NULL.</p><p>The cost is flexibility: variable-sized objects need one pool per size class, spare blocks are wasted memory, and the pool needs a critical section if an interrupt can allocate.</p>'),

    dict(kind='classic', week=54, title='Superloop Or RTOS',
         q='A device runs one superloop with four functions, and one of them takes 50 ms. When is that design still correct, and when should you move to an RTOS? Say what the move costs.',
         answer='<p>A superloop is correct while every deadline is met. It has no concurrency bugs and no per-task stacks, and it is the right design for most small devices. Its flaw is structural: every task\'s period is the sum of all the tasks\' execution times, so a 50 ms operation delays a 10 ms sensor read to about 54 ms, and no tuning of the individual functions fixes that.</p><p>Move to an RTOS when you can point at a measured deadline the superloop demonstrably misses and neither a state machine nor an interrupt can fix it. A preemptive scheduler then runs the sensor task first and does the slow work in the gaps.</p><p>The cost is roughly ten to fifteen kilobytes of flash plus a stack per task, and every concurrency hazard returns on a chip with no memory protection: races, deadlock, priority inversion and silent stack overflow.</p>'),

    dict(kind='classic', week=56, title='Characterization Tests Before Refactoring',
         q='You inherit an untested 1990s C function with no specification. What is a characterization test, how do you build one, and why do you keep behavior that you believe is a bug?',
         answer='<p>A characterization test records what the code currently does, not what it should do. Call the function with a wide range of inputs, record the outputs whatever they are, and turn the recordings into assertions. Run them under coverage and add cases until the function is covered.</p><p>Wrong behavior is pinned deliberately. If a test fails during the refactoring, you then know the refactoring caused it. Mixing a fix into the same step means a failing test cannot say which change broke it.</p><p>The refactoring then proceeds in small steps with the tests run after each one. The bug is fixed afterwards in a separate commit that updates exactly the assertions that encoded the old behavior, so it can be reviewed and reverted on its own.</p>'),
]
