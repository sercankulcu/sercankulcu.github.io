# Week 51 study questions: Interrupts and Real-Time Behavior.

QUESTIONS = [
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

    dict(kind='mc', title='Which Interrupt Preempts',
         q=r'''On a Cortex-M, the UART interrupt has priority 0x40 and the timer interrupt priority 0x80. The timer handler is running when the UART interrupt arrives. What happens?''',
         options=[
             r'''The UART handler preempts the timer handler at once.''',
             r'''The UART handler waits until the timer handler returns.''',
             r'''The two handlers run interleaved until both are finished.''',
             r'''The UART interrupt is lost, because a handler is active.''',
         ], ok=0,
         why=r'''A: on Cortex-M a lower number means a higher priority, so 0x40 outranks 0x80 and the UART handler nests inside the timer handler. B would be right if bigger numbers meant higher priority, which is most people's first guess. An interrupt that cannot be taken yet is not lost: it stays pending until it can run.'''),

    dict(kind='mc', title='A Hang With No Crash',
         q=r'''After the UART receive interrupt is enabled, the device freezes the moment the first byte arrives. A watchpoint shows <code>isr_entries</code> climbing by millions per second, and <code>main</code> never runs again. What is the most likely cause?''',
         options=[
             r'''The ring buffer is full, so the handler drops every new byte.''',
             r'''The vector table entry for the UART interrupt is still zero.''',
             r'''The handler returns without clearing the source in <code>ICR</code>.''',
             r'''The handler lacks the <code>__attribute__((interrupt))</code> marker.''',
         ], ok=2,
         why=r'''C: the peripheral keeps its request asserted until the event is acknowledged, so the handler returns and is entered again at once, forever. Write the clear bit (<code>UART0-&gt;ICR = ICR_RXIC;</code>) before returning. A full buffer drops bytes, but the loop still runs. A zero vector entry jumps to address 0 and hard-faults, so the handler would never be entered. Cortex-M handlers are ordinary C functions and need no attribute.'''),

    dict(kind='mc', title='Turning Interrupts Back On',
         q=r'''A helper that is called both from <code>main</code> and from inside handlers protects a shared counter like this. What is wrong with it?''',
         code=r'''__asm__ volatile ("cpsid i" ::: "memory");   /* disable */
shared_counter++;
__asm__ volatile ("cpsie i" ::: "memory");   /* enable */''',
         options=[
             r'''Called inside a handler, it turns interrupts on in the handler.''',
             r'''The memory clobber lets the compiler move the increment outside.''',
             r'''cpsid masks only interrupts of lower priority than the caller's.''',
             r'''Disabling interrupts cannot protect a 32-bit counter in any case.''',
         ], ok=0,
         why=r'''A: the enable is unconditional. If interrupts were already disabled when the helper was called, for example inside another critical section, it turns them on in the middle of that code. Save PRIMASK on entry and re-enable only if it was clear before, as <code>enter_critical</code> and <code>exit_critical</code> do. The <code>"memory"</code> clobber is what stops the compiler from moving accesses across the boundary, and <code>cpsid i</code> masks all configurable interrupts.'''),

    dict(kind='output', title='Debouncing In The Handler',
         q=r'''A bouncing button produces the edges in <code>edges</code>, measured in ticks. The handler ignores any edge that comes within 20 ticks of the last accepted one. What does the program print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

#define DEBOUNCE_TICKS 20u

static uint32_t last_press;
static unsigned button_events;

static void gpio_isr(uint32_t now)     /* one call per edge */
{
    if (now - last_press >= DEBOUNCE_TICKS) {
        last_press = now;
        button_events++;
        printf("press at %u\n", (unsigned)now);
    }
}

int main(void)
{
    const uint32_t edges[] = { 100, 101, 103, 108, 130,
                               131, 135, 170, 190, 191 };
    for (int i = 0; i < 10; i++) gpio_isr(edges[i]);
    printf("%u events from 10 edges\n", button_events);
    return 0;
}''',
         answer=r'''<pre>press at 100
press at 130
press at 170
press at 190
4 events from 10 edges</pre><p>The edge at 100 is 100 ticks after <code>last_press</code> (0), so it is accepted. 101, 103 and 108 fall inside the window. 130 is 30 after 100 and is accepted; 131 and 135 are ignored. 170 is 40 after 130. 190 is exactly 20 after 170, and the test is <code>&gt;=</code>, so it counts; 191 is ignored. Ten edges become four events.</p>'''),

    dict(kind='output', title='Elapsed Time Across A Wrap',
         q=r'''A 32-bit tick counter wraps to 0 after 0xFFFFFFFF. The program compares two ways of asking "have 20 ticks passed since <code>start</code>?". What does it print?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>

#define WAIT 20u

static bool by_sub(uint32_t now, uint32_t start)
{
    return now - start >= WAIT;
}
static bool by_add(uint32_t now, uint32_t start)
{
    return now >= start + WAIT;
}

int main(void)
{
    const uint32_t start[] = { 100u, 0xFFFFFFF0u, 0xFFFFFFE0u };
    const uint32_t now[]   = { 125u, 0xFFFFFFFAu, 0x00000005u };
    for (int i = 0; i < 3; i++)
        printf("%08lX %08lX sub=%d add=%d\n", (unsigned long)start[i],
               (unsigned long)now[i], by_sub(now[i], start[i]),
               by_add(now[i], start[i]));
    return 0;
}''',
         answer=r'''<pre>00000064 0000007D sub=1 add=1
FFFFFFF0 FFFFFFFA sub=0 add=1
FFFFFFE0 00000005 sub=1 add=0</pre><p>Unsigned subtraction is defined modulo 2<sup>32</sup>, so <code>now - start</code> is the true distance even across the wrap: 25, 10 and 0x25 = 37 ticks. In the other form <code>start + WAIT</code> can itself wrap: for start 0xFFFFFFF0 it becomes 4, so 0xFFFFFFFA &gt;= 4 reports "elapsed" after only 10 ticks. For start 0xFFFFFFE0 the sum 0xFFFFFFF4 does not wrap but <code>now</code> has, so after 37 ticks the answer is "not yet". Always compare <code>now - start</code>, as the debounce handler does.</p>'''),

    dict(kind='classic', title='From The Event To The Handler',
         q=r'''Describe what a Cortex-M processor does from the moment a peripheral raises an interrupt until the first instruction of the handler runs. Which parts of the latency are fixed, and which are under the programmer's control?''',
         answer=r'''<p>The processor first finishes the instruction it is executing (1 to 30 cycles; a division or a multi-register move takes longest). The hardware then stacks eight registers, fetches the handler address from the vector table and branches to it, about 12 cycles. The handler is an ordinary C function; the hardware restores the registers when it returns.</p><p>Two more delays can come before that. If a handler of higher or equal priority is running, the new one waits until it finishes. If the code has disabled interrupts in a critical section, every interrupt waits until the section ends.</p><p>Hardware entry is fixed, and finishing the instruction is bounded. The waits for other handlers and for critical sections are unbounded unless the programmer keeps them short. Real-time design is about the worst case, not the average, so handlers do the minimum (read the byte, set a flag, enqueue the work) and critical sections are a handful of instructions.</p>'''),

    dict(kind='classic', title='Fix This Handler',
         q=r'''Name the problems in this UART receive handler and rewrite it in the shape the notes recommend.''',
         code=r'''void uart0_handler(void)
{
    char line[64];
    size_t n = 0;
    while ((UART0->FR & FR_RXFE) == 0)
        line[n++] = (char)(UART0->DR & 0xFFu);
    line[n] = '\0';
    printf("got %s\n", line);
    handle_command(line);
}''',
         answer=r'''<p>(1) It never acknowledges the interrupt, so it re-enters forever. (2) <code>printf</code> is not safe in a handler: it is not reentrant, and over a UART it takes milliseconds, the same rule as for signal handlers. (3) Handling the command inside the handler makes it long and delays every other interrupt. (4) <code>line[n++]</code> has no bound, so a long burst overflows the array. In addition, a command split across two interrupts would be handled in pieces.</p><p>The handler should only move bytes into a single-producer, single-consumer ring buffer, count what it drops, and acknowledge:</p><pre>void uart0_handler(void)
{
    while ((UART0-&gt;FR &amp; FR_RXFE) == 0) {
        uint8_t byte = (uint8_t)(UART0-&gt;DR &amp; 0xFFu);
        uint8_t next = (uint8_t)((rx_head + 1u) % RX_SIZE);
        if (next == rx_tail) {
            rx_dropped++;                 /* full: drop, never block */
        } else {
            rx_buf[rx_head] = byte;
            rx_head = next;               /* publish after the data */
        }
    }
    UART0-&gt;ICR = ICR_RXIC;                /* acknowledge */
}</pre><p>The main loop pops bytes with <code>rx_get</code>, collects them into a line with a bounds check, and calls <code>handle_command</code> when a newline arrives.</p>'''),

    dict(kind='classic', title='Polling Or Interrupts',
         q=r'''For each case choose polling or an interrupt, and give the reason. (a) A temperature sensor is read every 100 ms by a loop that has nothing else to do. (b) An emergency-stop button on a battery device is pressed perhaps once a year. (c) A UART receives bursts of bytes at 115200 baud while the main loop runs a control algorithm.''',
         answer=r'''<p>(a) Polling. The event is regular and predictable, and a loop reading the sensor at a known rate has no concurrency, no shared state and deterministic timing. An interrupt would add complexity for nothing.</p><p>(b) An interrupt. The event is rare and urgent, and between events the core should sleep with <code>wfi</code> to save the battery; a polling loop would draw full current for a year. The handler must debounce the button and acknowledge the source.</p><p>(c) An interrupt that fills a ring buffer. At 115200 baud a byte arrives about every 87 µs (10 bits per byte), and the hardware FIFO holds only a few bytes, so a loop that checks the UART once per control step would lose data. The handler drains the FIFO into the buffer; the main loop takes the bytes when it has time.</p>'''),
]
