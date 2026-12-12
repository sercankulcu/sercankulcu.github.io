# Week 54 study questions: Real-Time Operating Systems.

QUESTIONS = [
    dict(kind='mc', week=54, title='Priority Inversion With A Semaphore',
         q='A low-priority task holds a binary semaphore that protects shared data. A high-priority task then blocks on it, and a medium-priority task that never blocks becomes ready. What happens, and what is the usual remedy?',
         options=[
             'The low task inherits the high priority, so the medium task cannot delay anything.',
             'The high task waits behind the medium one without bound; use a mutex.',
             'The high task and the low task deadlock; use a counting semaphore instead.',
             'The high task preempts the low one and takes the semaphore anyway.',
         ], ok=1,
         why='B: the medium task preempts the owner, so the high task waits behind a task it does not interact with. A binary semaphore has no owner and no inheritance. A mutex records its owner and temporarily raises it to the waiter\'s priority, which bounds the wait. This is what reset Mars Pathfinder.'),

    dict(kind='classic', week=54, title='Superloop Or RTOS',
         q='A device runs one superloop with four functions, and one of them takes 50 ms. When is that design still correct, and when should you move to an RTOS? Say what the move costs.',
         answer='<p>A superloop is correct while every deadline is met. It has no concurrency bugs and no per-task stacks, and it is the right design for most small devices. Its flaw is structural: every task\'s period is the sum of all the tasks\' execution times, so a 50 ms operation delays a 10 ms sensor read to about 54 ms, and no tuning of the individual functions fixes that.</p><p>Move to an RTOS when you can point at a measured deadline the superloop demonstrably misses and neither a state machine nor an interrupt can fix it. A preemptive scheduler then runs the sensor task first and does the slow work in the gaps.</p><p>The cost is roughly ten to fifteen kilobytes of flash plus a stack per task, and every concurrency hazard returns on a chip with no memory protection: races, deadlock, priority inversion and silent stack overflow.</p>'),

    dict(kind='mc', title='What Real-Time Means',
         q=r'''Which of these systems is real-time in the sense used in the notes?''',
         options=[
             r'''One that usually answers in 1 ms and now and then takes 50 ms.''',
             r'''One that answers within 10 ms every time, under worst-case load.''',
             r'''One whose average response is the lowest of all designs tried.''',
             r'''One that runs a preemptive RTOS, whatever its measured timing.''',
         ], ok=1,
         why=r'''B: real-time means predictable, not fast: what counts is a guaranteed bound on the response. A has the better average but breaks any guarantee shorter than 50 ms. The average is not the measure, and running an RTOS does not make a system real-time; the worst-case analysis does.'''),

    dict(kind='mc', title='A Period That Drifts',
         q=r'''A task must sample every 10 ms. Its loop is <code>read_sensors(); vTaskDelay(pdMS_TO_TICKS(10));</code> and <code>read_sensors</code> takes 2 to 4 ms. What happens to the period, and what is the fix?''',
         options=[
             r'''It stays exactly 10 ms, since the delay is counted in ticks.''',
             r'''It is 12 to 14 ms and varies; use vTaskDelayUntil instead.''',
             r'''It is 6 to 8 ms because work and delay overlap; use a queue.''',
             r'''It is 10 ms with some jitter; raise the priority of the task.''',
         ], ok=1,
         why=r'''B: <code>vTaskDelay</code> counts from the moment it is called, so the period is the work time plus 10 ms, and it drifts with the work. <code>vTaskDelayUntil</code> counts from the previous wake time, so the period stays 10 ms as long as the work fits into it. The work and the delay never overlap, and a higher priority does not change how the delay is counted.'''),

    dict(kind='mc', title='Sending From An Interrupt',
         q=r'''A UART interrupt handler must pass each received byte to a task through a FreeRTOS queue. Which call belongs in the handler?''',
         options=[
             r'''<code>xQueueSend(q, &amp;b, portMAX_DELAY)</code>, so no byte is lost.''',
             r'''<code>xQueueSend(q, &amp;b, 0)</code>, as a zero timeout never blocks.''',
             r'''<code>xQueueSendFromISR(q, &amp;b, &amp;woken)</code>, made for handlers.''',
             r'''<code>xSemaphoreTake(m, 0)</code>, then a write to a shared global.''',
         ], ok=2,
         why=r'''C: the ordinary API functions may block and are written for task context; blocking inside an interrupt handler deadlocks the system. The <code>FromISR</code> variant never blocks and reports through <code>woken</code> whether a higher-priority task became ready, so the handler can request a context switch on exit. A zero timeout does not make the task-level function legal in a handler, and a mutex has an owning task, so it cannot be taken in an interrupt.'''),

    dict(kind='output', title='Splitting The Slow Task',
         q=r'''The function computes how often the sensor runs in a superloop, where one pass costs the sum of the four tasks' times. The second call models the log write turned into a state machine: 5 ticks of work per pass, 10 passes per log entry. What does the program print?''',
         code=r'''#include <stdio.h>

static void run(const char *name, const int cost[], int steps)
{
    int period = 0, runs = 0;
    for (int i = 0; i < 4; i++) period += cost[i];
    for (int t = 0; t < 2000; t += period) runs++;
    printf("%s: sensor every %d ticks (%d runs), log every %d\n",
           name, period, runs, period * steps);
}

int main(void)
{
    /* sensor, control, log, ui: ticks per pass of the loop */
    const int whole[] = { 2, 1, 50, 1 };
    const int split[] = { 2, 1, 5, 1 };  /* log in 10 steps of 5 */
    run("whole", whole, 1);
    run("split", split, 10);
    return 0;
}''',
         answer=r'''<pre>whole: sensor every 54 ticks (38 runs), log every 54
split: sensor every 9 ticks (223 runs), log every 90</pre><p>As one block, a pass takes 2 + 1 + 50 + 1 = 54 ticks, and the sensor runs at t = 0, 54, ..., 1998: 38 times, with a 54-tick gap instead of 10. Split into steps, a pass takes 9 ticks, which gives 223 runs; a log entry now completes every 10 passes, that is every 90 ticks. The state machine trades log latency for sensor latency without an RTOS, which is the first thing to try before adding a scheduler.</p>'''),

    dict(kind='output', title='vTaskDelay Against vTaskDelayUntil',
         q=r'''A periodic task does work that takes the times in <code>work</code> and wants a 10-tick period. The first loop models <code>vTaskDelay(10)</code> after the work, the second <code>vTaskDelayUntil</code>. Which wake-up times does the program print?''',
         code=r'''#include <stdio.h>

#define PERIOD 10

int main(void)
{
    const int work[] = { 2, 3, 1, 4, 2 };   /* ticks per run */
    int wake = 0;
    printf("vTaskDelay     :");
    for (int i = 0; i < 5; i++) {
        printf(" %d", wake);
        wake = wake + work[i] + PERIOD;      /* counts from now */
    }
    wake = 0;
    printf("\nvTaskDelayUntil:");
    for (int i = 0; i < 5; i++) {
        printf(" %d", wake);
        wake = wake + PERIOD;                /* from the last wake */
    }
    printf("\n");
    return 0;
}''',
         answer=r'''<pre>vTaskDelay     : 0 12 25 36 50
vTaskDelayUntil: 0 10 20 30 40</pre><p>With <code>vTaskDelay</code> each wake-up is the previous one plus the work plus 10: 0 + 2 + 10 = 12, 12 + 3 + 10 = 25, then 36 and 50. The period is the work time plus 10, and it changes with the work. <code>vTaskDelayUntil</code> adds 10 to the previous wake-up time, so the task wakes at 0, 10, 20, 30 and 40 whatever the work takes, as long as it is shorter than the period.</p>'''),

    dict(kind='output', title='A Queue Copies The Data',
         q=r'''A sender fills one <code>Reading</code> variable in a loop and passes it on in two ways: one queue copies the item, as an RTOS queue does, and the other stores only its address. What does the program print?''',
         code=r'''#include <stdio.h>
#include <string.h>

typedef struct { int tick; int value; } Reading;

static Reading copies[3];        /* a queue that copies items */
static const Reading *ptrs[3];   /* a "queue" of pointers */

int main(void)
{
    Reading r;                   /* the sender reuses one buffer */
    for (int i = 0; i < 3; i++) {
        r.tick = i * 10;
        r.value = 100 + i;
        memcpy(&copies[i], &r, sizeof r);
        ptrs[i] = &r;
    }
    for (int i = 0; i < 3; i++)
        printf("copy %d/%d  pointer %d/%d\n", copies[i].tick,
               copies[i].value, ptrs[i]->tick, ptrs[i]->value);
    return 0;
}''',
         answer=r'''<pre>copy 0/100  pointer 20/102
copy 10/101  pointer 20/102
copy 20/102  pointer 20/102</pre><p>The copies keep the values each reading had when it was sent. All three pointers point to the same variable <code>r</code>, which holds the last values, 20/102. An RTOS queue copies the data, so ownership never crosses tasks and the sender may reuse its buffer at once. A queue of pointers requires the object to stay alive and unchanged until the receiver is done with it, for example a pool block whose ownership passes with the pointer.</p>'''),

    dict(kind='classic', title='Assign Priorities And Primitives',
         q=r'''A device has four tasks: motor control (deadline 1 ms, reads its own encoder), sensor sampling (10 ms), user interface (100 ms) and flash logging (no deadline). The sensor task passes readings to the logger; a UART interrupt must wake the UI task; the UI and the motor task share a setpoint struct. Assign priorities and choose a primitive for each of the three connections.''',
         answer=r'''<p>Priorities by deadline, not by importance (deadline-monotonic): motor control highest, then sensor sampling, then the UI, and logging lowest. The logger has no deadline and does its work in the gaps.</p><p>Sensor to logger: a queue. It copies each reading, the logger blocks on it and costs nothing while waiting, and the sensor sends with a zero timeout so it never waits for a slow logger. UART interrupt to UI: a binary semaphore given with <code>xSemaphoreGiveFromISR</code>, or a queue filled with <code>xQueueSendFromISR</code> if the bytes themselves must be passed. Shared setpoint: a mutex, not a binary semaphore, so that priority inheritance bounds the motor task's wait if the UI holds it; the critical section is only the copy of the struct.</p><p>Every task blocks on something: the motor and sensor tasks on <code>vTaskDelayUntil</code>, the logger on its queue, the UI on its semaphore.</p>'''),

    dict(kind='classic', title='Every Task Must Block',
         q=r'''A developer writes a high-priority task as shown. Explain what happens to the rest of the system, and rewrite the task.''',
         code=r'''void uart_task(void *arg)
{
    (void)arg;
    for (;;) {
        if (uart_has_byte()) handle(uart_read_byte());
    }
}''',
         answer=r'''<p>A preemptive scheduler always runs the highest-priority ready task. This task never blocks, so it is always ready: every lower-priority task starves and never runs at all, and the processor can never sleep. Its polling also wastes all of its own time asking whether a byte is there.</p><p>Let the interrupt do the waiting. The UART handler puts each byte into a queue with <code>xQueueSendFromISR</code>, and the task blocks on the queue:</p><pre>void uart_task(void *arg)
{
    (void)arg;
    uint8_t b;
    for (;;) {
        if (xQueueReceive(rx_queue, &amp;b, portMAX_DELAY) == pdTRUE) {
            handle(b);
        }
    }
}</pre><p>While the queue is empty the task is in the Blocked state and costs no cycles, so the lower-priority tasks run and the idle task can put the core to sleep.</p>'''),
]
