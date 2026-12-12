# Week 47 study questions: Event-Driven and Scalable I/O.

QUESTIONS = [
    dict(kind='mc', week=47, title='The Idle Server At 100 Percent',
         q='A single-threaded <code>epoll</code> server with one connected, idle client uses 100% of a core. Every client socket was registered with <code>EPOLLIN | EPOLLOUT</code> and the registration is never changed. What is the most likely cause?',
         options=[
             'The socket is nearly always writable, so epoll_wait returns at once.',
             'Edge-triggered mode is on and the loop did not read until EAGAIN.',
             'epoll_wait scans every registered descriptor, which costs O(n) per call.',
             'recv returned EAGAIN and the loop treated that as a fatal error.',
         ], ok=0,
         why='A: a socket with room in its send buffer is writable nearly all the time, so <code>epoll_wait</code> keeps returning immediately and the loop spins. Ask for writability only while output is pending. An undrained edge-triggered socket makes a connection hang, not spin, and epoll is O(ready), not O(n).'),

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

    dict(kind='mc', week=47, title='recv Returned EAGAIN',
         q='In the event loop, <code>recv</code> on a non-blocking client socket returns -1 and <code>errno</code> is <code>EAGAIN</code>. What should the handler do?',
         options=[
             'Close the connection, because recv has reported an error.',
             'Call recv again at once, in a loop, until data finally arrives.',
             'Return to the loop and wait until epoll reports the socket ready.',
             'Switch the socket back to blocking mode and call recv once more.',
         ], ok=2,
         why='C: on a non-blocking descriptor <code>EAGAIN</code> means "nothing right now", not failure. The handler goes back to <code>epoll_wait</code>, which reports the socket when data arrives. Closing drops a healthy client (the most common beginner error), a tight retry loop burns the CPU, and blocking mode would stall every other connection.'),

    dict(kind='mc', week=47, title='One recv Under EPOLLET',
         q='A socket is registered with <code>EPOLLIN | EPOLLET</code>. 10,000 bytes arrive; the handler calls <code>recv</code> once with a 4096-byte buffer and returns to the loop. What happens to the remaining bytes?',
         options=[
             'They stay in the socket, and no event comes until more data arrives.',
             'epoll_wait reports the socket again at once, so they are read next.',
             'The kernel discards the bytes that did not fit into the buffer.',
             'recv blocks until the caller passes a buffer large enough for all.',
         ], ok=0,
         why='A: edge-triggered mode reports a transition, not a state: you are told once when data arrives. The unread bytes wait in the socket with no further notification, so the connection appears to hang. Under EPOLLET, read in a loop until <code>EAGAIN</code>. Option B describes the default level-triggered mode.'),

    dict(kind='mc', week=47, title='Why The Handler Writes One Byte',
         q='In the worked example the <code>SIGINT</code> handler only writes one byte to <code>wake[1]</code>, and the loop watches <code>wake[0]</code>. Why is the shutdown done this way?',
         options=[
             'A handler may not return until the signal is fully processed.',
             'write is async-signal-safe, and the loop then handles it normally.',
             'Pipes are the only descriptors that epoll can watch for signals.',
             'The byte makes the kernel restart the interrupted epoll_wait call.',
         ], ok=1,
         why='B: a signal handler may call only async-signal-safe functions, and <code>write</code> is one of them. The self-pipe turns the signal into an ordinary readable event, so the shutdown (closing connections, printing statistics) runs in the loop with the full library available. Linux <code>signalfd</code> does the same without a pipe, so pipes are not the only way.'),

    dict(kind='output', week=47, title='The Five Cases Of recv',
         q='This program applies the five-way classification of a non-blocking <code>recv</code> result to a sequence of simulated returns. What does it print?',
         code=r'''#include <stdio.h>

enum err { NONE, AGAIN, INTR, RESET };

static const char *action(long n, enum err e)
{
    if (n > 0) return "got data, read again";
    if (n == 0) return "peer closed, close";
    if (e == AGAIN) return "not ready, back to loop";
    if (e == INTR) return "interrupted, retry";
    return "real error, close";
}

int main(void)
{
    const long n[] = { 120, -1, 40, -1, 0, -1 };
    const enum err e[] = { NONE, INTR, NONE, AGAIN, NONE, RESET };
    for (int i = 0; i < 6; i++)
        printf("recv=%ld: %s\n", n[i], action(n[i], e[i]));
    return 0;
}''',
         answer='<pre>recv=120: got data, read again\nrecv=-1: interrupted, retry\nrecv=40: got data, read again\nrecv=-1: not ready, back to loop\nrecv=0: peer closed, close\nrecv=-1: real error, close</pre><p>A positive result is data, and the handler reads again because more may be waiting. Zero is an orderly close by the peer. A result of -1 means three different things depending on <code>errno</code>: <code>EAGAIN</code> (or <code>EWOULDBLOCK</code>) is the normal end of a drain, <code>EINTR</code> is retried, and only the rest are real errors.</p>'),

    dict(kind='output', week=47, title='Asking For Writability',
         q='This program follows the rule from the notes: request <code>EPOLLOUT</code> only while output is pending, and refuse to queue more than the buffer holds. What does it print?',
         code=r'''#include <stdio.h>

#define BUF_SIZE 8
static size_t out_used, out_sent;

static void show(const char *what)
{
    printf("%-8s used=%zu sent=%zu interest=%s\n", what, out_used,
           out_sent, out_used > out_sent ? "IN|OUT" : "IN");
}

int main(void)
{
    show("start");
    out_used += 6;   show("queue 6");
    out_sent += 4;   show("send 4");
    out_sent += 2;   show("send 2");
    if (out_sent == out_used) out_used = out_sent = 0;
    show("drained");
    size_t n = 9;
    printf("queue %zu: %s\n", n,
           out_used + n > BUF_SIZE ? "too much, close" : "ok");
    return 0;
}''',
         answer='<pre>start    used=0 sent=0 interest=IN\nqueue 6  used=6 sent=0 interest=IN|OUT\nsend 4   used=6 sent=4 interest=IN|OUT\nsend 2   used=6 sent=6 interest=IN\ndrained  used=0 sent=0 interest=IN\nqueue 9: too much, close</pre><p>Writability is requested only while <code>out_used &gt; out_sent</code>; a partial send keeps it, and the moment the buffer is empty it is dropped, so an idle connection does not make <code>epoll_wait</code> spin. After a full drain both counters return to zero. A reply that does not fit means the client is not reading; the server closes it instead of buffering without limit.</p>'),

    dict(kind='classic', week=47, title='Where The Local Variables Went',
         q='A blocking, one-thread-per-connection server keeps a connection\'s progress in local variables. Why can an event loop not do that, what replaces them, and what does the model gain in exchange?',
         answer='<p>A blocking handler waits inside <code>recv</code>, so its stack frame, with the partly read line and the position in the protocol, survives between reads. An event loop handles one event and returns to <code>epoll_wait</code>; the next event on the same connection may come after hundreds of others, and the stack frame is gone.</p><p>Every connection therefore needs an explicit state object: the descriptor, an input buffer with its fill level, an output buffer with used and sent counts, the protocol state (an enum such as reading header, reading body, writing), a flag for closing, and the time of last activity for the idle timeout. What was a sequence of statements becomes a state machine over those fields.</p><p>In exchange, one thread serves thousands of connections at a few hundred bytes to a few kilobytes each, with no per-connection stack, no context switches and no locks.</p>'),

    dict(kind='classic', week=47, title='Event Loop Or Thread Pool',
         q='When is an event loop the right design and when is a thread pool better? How do production servers such as nginx or Redis combine the two?',
         answer='<p>An event loop suits many connections that each need little work: I/O-bound servers such as proxies, chat or caches. It needs no locks and little memory per connection, but it is one thread, so it uses one core, and a single blocking call (a synchronous DNS lookup, a disk read, a slow hash) stalls every connection.</p><p>A thread pool suits fewer connections with heavy or unavoidably blocking work: CPU-bound processing, disk I/O, password hashing, a synchronous third-party library. It uses every core and keeps straight-line code, at the price of locks and per-thread stacks.</p><p>Real servers combine them: one event loop per core, each owning its own connections, plus a separate pool for the genuinely blocking work, whose results come back to the loop as events.</p>'),

    dict(kind='classic', week=47, title='The Lost Goodbye',
         q='A student changes the "quit" handling in <code>conn_process_input</code> as below. Clients now often never receive "bye", and the server sometimes crashes. Explain both problems and give the fix.',
         code=r'''if (len == 4 && memcmp(start, "quit", 4) == 0) {
    conn_queue(c, "bye\n", 4);
    conn_close(c);              /* done with this client */
    return;
}''',
         answer='<p><b>The lost reply.</b> <code>conn_queue</code> only copies "bye" into the output buffer; it is sent later, when the socket is writable. Closing at once discards the buffer, so the last reply is lost.</p><p><b>The crash.</b> <code>conn_close</code> frees <code>c</code>, but the callers continue to use it: <code>conn_readable</code> tests <code>c-&gt;closing</code> after <code>conn_process_input</code> returns, and the main loop then calls <code>conn_writable</code> and <code>conn_update_interest</code> on the same pointer. That is a use after free.</p><p><b>The fix</b> is the one in the notes: mark the connection and let the loop close it once the output has drained.</p><pre>if (len == 4 &amp;&amp; memcmp(start, "quit", 4) == 0) {\n    conn_queue(c, "bye\\n", 4);\n    c-&gt;closing = true;\n    break;\n}\n/* in the loop: */\nif (c-&gt;closing &amp;&amp; c-&gt;out_sent &gt;= c-&gt;out_used) conn_close(c);</pre><p>Only one place closes connections, after the last use of <code>c</code> in that iteration, and <code>conn_close</code> removes the descriptor from epoll before freeing.</p>'),
]
