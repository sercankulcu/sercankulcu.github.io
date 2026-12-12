# Week 55 study questions: Embedded Debugging and Testing.

QUESTIONS = [
    dict(kind='mc', week=55, title='Why The Firmware Takes A Hal',
         q='<code>protocol_poll(Protocol *p)</code> reads bytes and writes replies only through function pointers stored in a <code>Hal</code> struct, and register access lives in a separate device file. What is the main benefit?',
         options=[
             'Calls through function pointers are faster than direct register access.',
             'The compiler can then omit volatile from the register definitions.',
             'The logic can run on the host with a fake Hal under sanitizers and a fuzzer.',
             'The Cortex-M ABI requires peripherals to be reached through function pointers.',
         ], ok=2,
         why='C: with the hardware behind a boundary, the protocol logic becomes ordinary C. A fake Hal scripts the input, captures the output and controls time, so tests, sanitizers and fuzzing run on the host. Only the thin driver layer needs the simulator or the device.'),

    dict(kind='mc', title='The Bug That printf Hides',
         q=r'''A timing bug in an interrupt handler disappears as soon as a <code>printf</code> over the UART is added to trace it. What should replace the <code>printf</code>?''',
         options=[
             r'''Semihosting, so that the text appears in the debugger console.''',
             r'''A breakpoint in the handler, to inspect the variables directly.''',
             r'''A RAM trace buffer, or a GPIO pin watched with an oscilloscope.''',
             r'''A higher UART baud rate, so that each message takes less time.''',
         ], ok=2,
         why=r'''C: a UART message costs about a millisecond, often longer than the event under study, so observing it changes the timing enough to hide the bug. A RAM trace buffer costs about 100 ns per event and a toggled pin about 5 ns. Semihosting also takes about a millisecond and halts the core, a breakpoint stops the core while the peripherals keep running, and a faster baud rate still leaves the cost far too high.'''),

    dict(kind='mc', title='The Seventh Breakpoint',
         q=r'''You debug code in flash on a Cortex-M over SWD and set breakpoints in seven functions. When you continue, GDB reports that it cannot insert a breakpoint. Why?''',
         options=[
             r'''Code in flash needs hardware comparators, and there are about six.''',
             r'''SWD has only two wires, so few breakpoints fit into one halt.''',
             r'''GDB allows at most six breakpoints per program on any target.''',
             r'''Flash must be erased and rewritten for every breakpoint after six.''',
         ], ok=0,
         why=r'''A: a software breakpoint replaces an instruction, which code in flash does not allow, so the debugger uses the comparators of the debug unit: typically six for breakpoints and four for watchpoints on Cortex-M. Delete the ones you no longer need. GDB itself has no such limit, and the number of wires has nothing to do with it.'''),

    dict(kind='mc', title='Halted, But Not Stopped',
         q=r'''You set a breakpoint inside the UART receive handler, inspect the state for a minute, and continue. The device now reports a receive overrun and soon resets. What happened?''',
         options=[
             r'''The breakpoint changed the handler, which now remains in flash.''',
             r'''The peripherals and the watchdog kept running while the core halted.''',
             r'''GDB disabled the UART at the breakpoint, as it always does on halt.''',
             r'''Resuming from a breakpoint always resets a Cortex-M processor.''',
         ], ok=1,
         why=r'''B: halting stops only the core. Bytes kept arriving and overflowed the FIFO, and the watchdog was not fed, so it reset the device. The resumed system is in a state that never occurs in normal running. For interrupt-level code, tracing is the alternative that does not disturb the system.'''),

    dict(kind='output', title='A Line Split Across Two Reads',
         q=r'''The protocol logic reads bytes only through a function pointer, and a fake supplies scripted input in place of the UART. The first poll gets "hel", the second "lo\nok\n". What does the program print?''',
         code=r'''#include <stdio.h>
#include <stdbool.h>
static const char *input;            /* the fake: scripted bytes */
static int pos, used, lines;
static char line[16];
static bool fake_read(char *out)     /* stands in for the UART */
{
    if (input[pos] == '\0') return false;
    *out = input[pos++];
    return true;
}
static void poll(bool (*read)(char *))
{
    char b;
    while (read(&b)) {
        if (b != '\n') { line[used++] = b; continue; }
        line[used] = '\0';
        used = 0;
        printf("%d:%s\n", ++lines, line);
    }
}

int main(void)
{
    input = "hel";                 poll(fake_read);
    printf("after poll 1: %d line(s)\n", lines);
    input = "lo\nok\n"; pos = 0;   poll(fake_read);
    return 0;
}''',
         answer=r'''<pre>after poll 1: 0 line(s)
1:hello
2:ok</pre><p>The first poll stores h, e and l and returns when the fake has no more bytes; there was no newline, so no line is complete. The second poll appends l and o, sees the newline and prints "1:hello", then collects "ok". A line split across two UART reads depends on exact timing on the device; with the fake it is two assignments, and the test gives the same result every time.</p>'''),

    dict(kind='output', title='Reading A Trace Buffer',
         q=r'''A trace buffer of four events is indexed by a counter that never stops counting; the slot is the counter modulo 4. Six events (ids 1 to 6 at ticks 100 to 600) are logged. What does the program print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#define TRACE_SIZE 4                 /* a power of two */
typedef struct { uint32_t tick; uint16_t id; } TraceEvent;
static TraceEvent trace[TRACE_SIZE];
static uint8_t trace_index;          /* counts every event */
static void trace_log(uint32_t tick, uint16_t id)
{
    uint8_t i = trace_index++ % TRACE_SIZE;
    trace[i] = (TraceEvent){ tick, id };
}

int main(void)
{
    for (uint16_t e = 1; e <= 6; e++) trace_log(e * 100u, e);
    printf("slots:");
    for (int i = 0; i < TRACE_SIZE; i++)
        printf(" %u", (unsigned)trace[i].id);
    printf("\noldest first:");
    for (int k = 0; k < TRACE_SIZE; k++) {
        TraceEvent *t = &trace[(trace_index + k) % TRACE_SIZE];
        printf(" %u@%lu", (unsigned)t->id, (unsigned long)t->tick);
    }
    printf("\n");
    return 0;
}''',
         answer=r'''<pre>slots: 5 6 3 4
oldest first: 3@300 4@400 5@500 6@600</pre><p>Event k goes to slot (k - 1) % 4: events 1 to 4 fill slots 0 to 3, then 5 and 6 overwrite slots 0 and 1. <code>trace_index</code> is now 6, so the next slot to be written is 6 % 4 = 2, and that slot holds the oldest event; reading from there gives 3, 4, 5, 6. The buffer always keeps the most recent history, which is what you want to read after a crash.</p>'''),

    dict(kind='output', title='Time Under Test Control',
         q=r'''This is the timeout check from the protocol, with ticks supplied by the test. A partial line arrived at tick 100, and the test then polls at the times in <code>when</code>. What does the program print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#define TIMEOUT_TICKS 1000u
static uint32_t fake_now;            /* the test sets the time */
static uint32_t last_byte_tick;
static unsigned used;

static const char *poll(void)
{
    if (used > 0 && fake_now - last_byte_tick > TIMEOUT_TICKS) {
        used = 0;                    /* drop the partial line */
        return "TIMEOUT";
    }
    return "OK";
}

int main(void)
{
    last_byte_tick = 100; used = 7;  /* "partial" arrived at 100 */
    const uint32_t when[] = { 600, 1100, 1101, 5000 };
    for (int i = 0; i < 4; i++) {
        fake_now = when[i];
        printf("t=%lu %s\n", (unsigned long)fake_now, poll());
    }
    return 0;
}''',
         answer=r'''<pre>t=600 OK
t=1100 OK
t=1101 TIMEOUT
t=5000 OK</pre><p>At 600 the line has been quiet for 500 ticks: OK. At 1100 it is exactly 1000, which is not greater than 1000: still OK. At 1101 the test is true, so the partial line is dropped and the result is TIMEOUT. At 5000 <code>used</code> is already 0, so there is nothing to time out. With a fake clock the boundary between 1100 and 1101 is tested exactly and at once; on hardware you would wait a second and could never hit that tick.</p>'''),

    dict(kind='classic', title='Make This Function Testable',
         q=r'''This function mixes logic with register access. Split it with a Hal so that the logic can run on the host, and write one host test with a fake.''',
         code=r'''void handle_input(void)
{
    while ((UART0_FR & (1u << 4)) == 0) {          /* RXFE */
        char c = (char)(UART0_DR & 0xFFu);
        if (c == '?') {
            for (const char *s = "ready\n"; *s; s++) {
                while (UART0_FR & (1u << 5)) { }   /* TXFF */
                UART0_DR = (uint32_t)*s;
            }
        }
    }
}''',
         answer=r'''<p>The logic only needs "read a byte if there is one" and "write a byte", so those become the Hal. Only the device file touches registers.</p><pre>typedef struct {
    bool (*uart_read)(void *ctx, uint8_t *out);
    void (*uart_write)(void *ctx, uint8_t byte);
    void *ctx;
} Hal;

void handle_input(const Hal *h)              /* logic.c */
{
    uint8_t c;
    while (h-&gt;uart_read(h-&gt;ctx, &amp;c)) {
        if (c == '?') {
            for (const char *s = "ready\n"; *s; s++)
                h-&gt;uart_write(h-&gt;ctx, (uint8_t)*s);
        }
    }
}

/* test_logic.c: the fake reads a string and records output */
static void test_two_queries(void)
{
    Fake f; Hal hal;
    fake_init(&amp;f, "x?y?", &amp;hal);
    handle_input(&amp;hal);
    CHECK(strcmp(f.output, "ready\nready\n") == 0);
}</pre><p>On the device, <code>dev_read</code> tests RXFE and reads <code>DR</code> once, and <code>dev_write</code> waits on TXFF and writes <code>DR</code>, exactly the register code that was removed. The logic now builds on the host with sanitizers, and a fuzzer can drive it with the same fake.</p>'''),

    dict(kind='classic', title='What A Fake Must Model',
         q=r'''A team's fake Hal returns one complete command per read and never runs out of input. All host tests pass, yet the device fails in the field. What should the fake model, and which tests would you add?''',
         answer=r'''<p>The fake must produce the awkward behavior of the real device, not only the happy path: reads that return nothing, data that arrives split across several polls, several lines arriving in one burst, time that advances by arbitrary amounts, and error conditions such as an overrun.</p><p>Tests to add: a line split across two polls; a poll that finds no data; a partial line followed by silence, checked at the timeout boundary and one tick past it; a line of exactly the maximum length and one byte longer, run under UBSan to catch an off-by-one; three lines in one burst; and a fuzzer that feeds arbitrary bytes through the same fake. A fake that always delivers a whole message tests a situation the device never produces.</p>'''),

    dict(kind='classic', title='Three Gates In Firmware CI',
         q=r'''Describe the three gates of a firmware CI pipeline from the notes. For each, say what it catches and what it cannot catch.''',
         answer=r'''<p>(1) Host tests of the logic under AddressSanitizer and UBSan, with coverage and a fuzz corpus. They catch memory errors and logic bugs with file and line. They cannot catch errors in the drivers, the startup code or anything that depends on real timing.</p><p>(2) The real image run under a simulator such as QEMU, with scripted input and the output checked by a script. This exercises the startup code, the linker script and the drivers against emulated peripherals. It cannot show electrical behavior or exact timing, because the simulator is not cycle-accurate.</p><p>(3) A size check against the flash and RAM budget. It fails the build when the image will no longer fit, instead of finding out when the part is programmed. It says nothing about behavior. What all three leave over (timing, electrical effects) is tested on hardware with an oscilloscope or a logic analyzer.</p>'''),
]
