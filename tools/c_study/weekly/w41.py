# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=41, title='Waiting on a Condition',
         q='Why must <code>pthread_cond_wait</code> be called inside a <code>while</code> loop that re-tests the predicate, rather than inside an <code>if</code>?',
         options=['The call can wake without the condition being true, or another thread may take the item first.',
                  'The call returns at once unless the mutex has been released before it was made.',
                  'The loop keeps the mutex locked, which an <code>if</code> statement would release.',
                  'The loop is what counts the signals, so that none of them is ever lost.'],
         ok=0,
         why='A: spurious wakeups are allowed, and between the signal and the moment the waiter reacquires the mutex another thread may consume what it was waiting for. Re-testing the predicate after every wakeup is the only correct pattern, and an <code>if</code> produces a bug that shows up rarely and under load.'),
    dict(kind='classic', week=41, title='Why a Data Race Is Undefined',
         q='Two threads execute <code>counter++</code> on a shared <code>int</code> without any synchronization. Explain why the standard calls this undefined behavior rather than saying that the result is merely a wrong number.',
         answer='<p>The increment is three steps (load, add, store), so two interleaved threads can lose an update. That alone would only give a wrong value. But the standard goes further: two threads accessing one object without synchronization, with at least one writing, is a data race, and a data race withdraws all requirements from the program.</p><p>The compiler may therefore keep the variable in a register, reorder the accesses, or optimize on the assumption that no race exists. Asking which interleaving happened already presumes a guarantee that the language does not give. The fix is a mutex or an atomic type from <code>&lt;stdatomic.h&gt;</code>; <code>volatile</code> does not help.</p>'),
    dict(kind='mc', week=41, title='Two Locks, Two Orders',
         q='Thread 1 locks mutex A and then B; thread 2 locks B and then A. Now and then both threads stop for good. What is the reliable fix?',
         options=['Declare both mutexes <code>volatile</code>, so the threads see their state',
                  'Lock each mutex twice, to be sure that it is really held',
                  'Make every thread take the mutexes in one fixed global order',
                  'Replace both mutexes with one shared condition variable'],
         ok=2,
         why='C: this is a deadlock: each thread holds one mutex and waits for the other, a cycle in the wait-for graph. If all threads rank the mutexes and always lock in increasing rank, no cycle can form. <code>volatile</code> has nothing to do with locks, locking a normal mutex twice deadlocks a thread with itself, and a condition variable always needs a mutex.'),
    dict(kind='mc', week=41, title='Passing &i to a Thread',
         q='A program starts its workers with <code>for (int i = 0; i &lt; 4; i++) pthread_create(&amp;t[i], NULL, worker, &amp;i);</code> and each worker prints <code>*(int *)arg</code>. The output often repeats a number, or shows 4. Why?',
         options=['<code>pthread_create</code> copies the <code>int</code>, but only after the thread starts',
                  'Every thread gets the address of one variable that the loop keeps changing',
                  'The threads run in reverse order, so each one sees the next iteration',
                  'An <code>int</code> is too small to pass to a thread, so its high bits are lost'],
         ok=1,
         why='B: <code>pthread_create</code> passes the pointer, not the value. All four threads share <code>&amp;i</code>, and by the time a thread reads it the loop may have moved on or finished (and after the loop <code>i</code> no longer exists). Each thread needs its own object, for example an element of an array <code>int ids[4]</code> that lives until the threads are joined.'),
    dict(kind='mc', week=41, title='What _Thread_local Gives',
         q='What does the declaration <code>static _Thread_local int depth;</code> give a multi-threaded program?',
         options=['One copy shared by all threads, and every access to it is atomic',
                  'A copy on each thread\'s stack that is lost when the function returns',
                  'A variable that only the main thread may write and others may read',
                  'Each thread has its own copy of <code>depth</code>, so it needs no lock'],
         ok=3,
         why='D: thread storage duration means every thread gets its own instance, created when the thread starts and destroyed when it ends. Because no other thread can reach it, there is nothing to synchronize. It is useful for per-thread state such as a recursion depth or an error code (<code>errno</code> itself is thread-local). It is not atomic sharing and does not live on the stack.'),
    dict(kind='output', week=41, title='Nested strtok',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <string.h>

int main(void)
{
    char text[] = "a,b;c,d;e";
    for (char *g = strtok(text, ";"); g != NULL;
         g = strtok(NULL, ";")) {
        printf("group:");
        for (char *t = strtok(g, ","); t != NULL;
             t = strtok(NULL, ","))
            printf(" %s", t);
        printf("\n");
    }
    puts("done");
    return 0;
}
''',
         answer='<pre>group: a b\ndone</pre><p><code>strtok</code> keeps its position in one hidden static variable. The inner loop\'s <code>strtok(g, ",")</code> replaces the outer loop\'s saved position with its own. When the inner loop reaches the end of <code>"a,b"</code> (the <code>;</code> there was already replaced by a null byte), the saved position is at that end, so the outer <code>strtok(NULL, ";")</code> also returns <code>NULL</code> and the groups <code>c,d</code> and <code>e</code> are never seen. The same shared state is why <code>strtok</code> is unsafe in threads; <code>strtok_r</code> takes the position as an argument.</p>'),
    dict(kind='output', week=41, title='Atomic Operations',
         q='What does this program print? (It is single-threaded; it only shows what each operation returns.)',
         code=r'''#include <stdio.h>
#include <stdatomic.h>
#include <stdbool.h>

int main(void)
{
    atomic_int n = 5;
    int old = atomic_fetch_add(&n, 3);
    printf("%d %d\n", old, atomic_load(&n));
    int expected = 5;
    bool ok = atomic_compare_exchange_strong(&n, &expected, 100);
    printf("%d %d %d\n", ok, expected, atomic_load(&n));
    ok = atomic_compare_exchange_strong(&n, &expected, 100);
    printf("%d %d %d\n", ok, expected, atomic_load(&n));
    return 0;
}
''',
         answer='<pre>5 8\n0 8 8\n1 8 100</pre><p><code>atomic_fetch_add</code> adds as one indivisible step and returns the <em>old</em> value. <code>atomic_compare_exchange_strong</code> stores the new value only if the object still equals <code>expected</code>. The first time it holds 8, not 5, so the exchange fails and the current value 8 is written into <code>expected</code>. The second attempt therefore succeeds. This retry pattern is the basis of lock-free updates.</p>'),
    dict(kind='output', week=41, title='A Function With a Static Buffer',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static const char *name_static(int n)
{
    static char buf[16];
    snprintf(buf, sizeof buf, "item-%d", n);
    return buf;
}

static const char *name_r(int n, char *buf, size_t size)
{
    snprintf(buf, size, "item-%d", n);
    return buf;
}

int main(void)
{
    const char *a = name_static(1);
    const char *b = name_static(2);
    printf("%s %s\n", a, b);
    char x[16], y[16];
    printf("%s %s\n", name_r(1, x, sizeof x), name_r(2, y, sizeof y));
    return 0;
}
''',
         answer='<pre>item-2 item-2\nitem-1 item-2</pre><p><code>name_static</code> returns the same static buffer every time, so the second call overwrites the text the first pointer refers to. In one thread that already gives a surprising result; with two threads calling it at once it is a data race. <code>name_r</code> is reentrant: the caller supplies the storage, so the function keeps no state of its own. This is what the <code>_r</code> variants such as <code>localtime_r</code> and <code>strtok_r</code> do.</p>'),
    dict(kind='classic', week=41, title='Returning With the Lock Held',
         q='After some hours under load every thread that touches an account hangs. Find the bug and fix it.',
         code=r'''int account_withdraw(Account *a, long amount)
{
    pthread_mutex_lock(&a->lock);
    if (a->balance < amount)
        return -1;
    a->balance -= amount;
    pthread_mutex_unlock(&a->lock);
    return 0;
}''',
         answer='<p>The early <code>return -1</code> leaves the function with the mutex still locked. The next thread that calls <code>pthread_mutex_lock</code> on this account waits forever. It only happens when a withdrawal is refused, which is why it shows up late and under load.</p><pre>int account_withdraw(Account *a, long amount)\n{\n    int result = 0;\n    pthread_mutex_lock(&amp;a-&gt;lock);\n    if (a-&gt;balance &lt; amount) {\n        result = -1;\n    } else {\n        a-&gt;balance -= amount;\n    }\n    pthread_mutex_unlock(&amp;a-&gt;lock);\n    return result;\n}</pre><p>A single exit path makes it impossible to forget the unlock; in longer functions the same is done with <code>goto unlock</code>. Every path between lock and unlock must be checked, including error paths.</p>'),
    dict(kind='classic', week=41, title='Taking From a Bounded Queue',
         q='A queue has <code>items[CAP]</code>, <code>head</code>, <code>count</code>, a mutex <code>lock</code> and condition variables <code>not_empty</code> and <code>not_full</code>. Write <code>int queue_pop(Queue *q)</code>, which waits while the queue is empty, and explain each step.',
         answer='<pre>int queue_pop(Queue *q)\n{\n    pthread_mutex_lock(&amp;q-&gt;lock);\n    while (q-&gt;count == 0) {\n        pthread_cond_wait(&amp;q-&gt;not_empty, &amp;q-&gt;lock);\n    }\n    int v = q-&gt;items[q-&gt;head];\n    q-&gt;head = (q-&gt;head + 1) % CAP;\n    q-&gt;count--;\n    pthread_cond_signal(&amp;q-&gt;not_full);\n    pthread_mutex_unlock(&amp;q-&gt;lock);\n    return v;\n}</pre><p>The mutex protects <code>items</code>, <code>head</code> and <code>count</code>, which producers change too. <code>pthread_cond_wait</code> releases the mutex while the thread sleeps and takes it back before returning, so a producer can add an item in the meantime. The test is a <code>while</code>, not an <code>if</code>, because a wakeup can be spurious or another consumer may take the item first. After removing an item the function signals <code>not_full</code>, so that a producer waiting for space wakes up.</p>'),
]
