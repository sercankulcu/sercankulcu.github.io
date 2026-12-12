# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=40, title='Meaning of recv Returning Zero',
         q='In a TCP server, <code>recv(conn, buf, sizeof buf, 0)</code> returns 0. What does this mean?',
         options=['The peer sent a message of length zero, and the connection stays open.',
                  'The receive timeout expired and the call should be repeated at once.',
                  'The call was interrupted by a signal, so it must be retried.',
                  'The peer shut the connection down in an orderly way and no more data will arrive.'],
         ok=3,
         why='D: zero means end of stream, a normal close by the peer. An error returns a negative value with the reason in <code>errno</code> (<code>EINTR</code>, <code>EAGAIN</code> on a timeout, <code>ECONNRESET</code> and so on). TCP has no empty messages because it carries a byte stream.'),
    dict(kind='classic', week=40, title='Message Boundaries over TCP',
         q='A client calls <code>send</code> twice, with the 5-byte messages "HELLO" and "WORLD". The server calls <code>recv</code> once with a 100-byte buffer. What may it receive, and how should a protocol deal with this?',
         answer='<p>It may receive all ten bytes at once, only part of the first message, or anything in between, because TCP delivers a byte stream and keeps no record of how the data was sent. One <code>recv</code> is not one <code>send</code>.</p><p>The protocol must mark message boundaries itself, with a delimiter, a fixed size, or a length prefix, and the receiver must accumulate bytes until a complete message is present. A length prefix has to be converted with <code>htonl</code> and <code>ntohl</code> and bounded before anything is allocated, since the peer may be hostile. Sending needs a loop as well, because <code>send</code> can transfer less than requested.</p>'),
    dict(kind='mc', week=40, title='Restarting the Server',
         q='A server is stopped and started again at once. Its <code>bind</code> call now fails with <code>EADDRINUSE</code>, although no other program uses the port. What fixes this?',
         options=['Calling <code>listen</code> before <code>bind</code>, so that the port is reserved first',
                  'Setting <code>SO_REUSEADDR</code> on the listening socket before <code>bind</code>',
                  'Closing the listening socket twice, so that the kernel frees the port',
                  'Passing a larger backlog to <code>listen</code>, so that more ports are free'],
         ok=1,
         why='B: after a connection closes, the kernel keeps the address in the TIME_WAIT state for up to two minutes to catch stray packets, and <code>bind</code> on it fails during that time. <code>SO_REUSEADDR</code>, set with <code>setsockopt</code> before <code>bind</code>, allows the rebind. <code>listen</code> needs a bound socket, closing twice is an error, and the backlog only limits pending connections.'),
    dict(kind='mc', week=40, title='Killed by a Disconnect',
         q='A server disappears without any message when a client disconnects while the server is still sending its reply. What most likely happened?',
         options=['The kernel closes all of a process\'s sockets when one peer disconnects',
                  '<code>send</code> blocked forever, so the system killed the hung process',
                  'Writing to a closed connection raised <code>SIGPIPE</code>, which ends the process',
                  'The client\'s close freed the server\'s buffer, and the server crashed'],
         ok=2,
         why='C: a write to a connection whose peer has closed raises <code>SIGPIPE</code>, and the default action of that signal is to terminate the process quietly. Ignore it at startup with <code>signal(SIGPIPE, SIG_IGN)</code>, or pass <code>MSG_NOSIGNAL</code> to <code>send</code>; then the call fails with <code>EPIPE</code> and the server can close only that connection.'),
    dict(kind='mc', week=40, title='The Server Sequence',
         q='In which order does a TCP server make its calls before it can talk to the first client?',
         options=['<code>socket</code>, <code>bind</code>, <code>listen</code>, <code>accept</code>',
                  '<code>socket</code>, <code>listen</code>, <code>bind</code>, <code>accept</code>',
                  '<code>socket</code>, <code>accept</code>, <code>bind</code>, <code>listen</code>',
                  '<code>socket</code>, <code>connect</code>, <code>listen</code>, <code>accept</code>'],
         ok=0,
         why='A: <code>socket</code> creates the descriptor, <code>bind</code> attaches it to an address and port, <code>listen</code> marks it as passive and sets the queue length, and <code>accept</code> waits for a client and returns a <em>new</em> descriptor for that connection. <code>connect</code> is what a client calls.'),
    dict(kind='output', week=40, title='Collecting Lines From a Stream',
         q='<code>feed</code> receives the bytes of three <code>recv</code> calls in turn. What does this program print?',
         code=r'''#include <stdio.h>
#include <string.h>

static char acc[64];
static size_t used = 0;

static void feed(const char *chunk)
{
    memcpy(acc + used, chunk, strlen(chunk));
    used += strlen(chunk);
    for (char *nl; (nl = memchr(acc, '\n', used)) != NULL; ) {
        printf("line: %.*s\n", (int)(nl - acc), acc);
        used -= (size_t)(nl - acc) + 1;
        memmove(acc, nl + 1, used);
    }
}

int main(void)
{
    feed("HEL");
    feed("LO\nWO");
    feed("RLD\nBY");
    printf("waiting: %zu bytes\n", used);
    return 0;
}
''',
         answer='<pre>line: HELLO\nline: WORLD\nwaiting: 2 bytes</pre><p>The receiver does not treat a chunk as a message. It appends every chunk to an accumulator and takes out a line only when a newline has arrived. "HEL" alone gives nothing; the second chunk completes <code>HELLO</code>; the third completes <code>WORLD</code> and leaves <code>BY</code> waiting for its newline. <code>memmove</code> is needed because the remaining bytes and the start of the buffer overlap. A real server would also refuse a line longer than the buffer.</p>'),
    dict(kind='output', week=40, title='A Length Prefix With a Limit',
         q='Each message starts with a 4-byte big-endian length. What does this program print?',
         code=r'''#include <stdio.h>

static void parse(const unsigned char *in, unsigned long avail)
{
    if (avail < 4) { puts("need header"); return; }
    unsigned long len = ((unsigned long)in[0] << 24)
        | ((unsigned long)in[1] << 16) | (in[2] << 8) | in[3];
    if (len > 64)
        printf("reject %lu\n", len);
    else if (avail - 4 < len)
        printf("need %lu more\n", len - (avail - 4));
    else
        printf("message: %.*s\n", (int)len, (const char *)in + 4);
}

int main(void)
{
    const unsigned char a[] = { 0, 0, 0, 5, 'h', 'e', 'l', 'l', 'o' };
    const unsigned char b[] = { 0, 0, 0, 9, 'p', 'a', 'r' };
    parse(a, sizeof a);
    parse(b, sizeof b);
    parse((const unsigned char[]){ 0, 1, 0, 0 }, 4);
    parse(a, 2);
    return 0;
}
''',
         answer='<pre>message: hello\nneed 6 more\nreject 65536\nneed header</pre><p>The first buffer holds a complete 5-byte message. The second announces 9 bytes but only 3 have arrived, so the receiver must wait for 6 more. The third announces 0x00010000 = 65536 bytes, which is above the limit and is refused <em>before</em> anything is allocated. The last call has only 2 bytes, not even a complete header. Writing <code>avail - 4 &lt; len</code> rather than <code>avail &lt; len + 4</code> avoids an overflow when <code>len</code> is huge.</p>'),
    dict(kind='output', week=40, title='An Address in Network Order',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdint.h>

static void put_be(uint8_t *out, uint32_t v, int bytes)
{
    for (int i = 0; i < bytes; i++)
        out[i] = (uint8_t)(v >> (8 * (bytes - 1 - i)));
}

int main(void)
{
    uint32_t addr = (192u << 24) | (168u << 16) | (1u << 8) | 10u;
    uint8_t wire[6];
    put_be(wire, addr, 4);
    put_be(wire + 4, 8080, 2);
    printf("addr 0x%08lX\n", (unsigned long)addr);
    for (int i = 0; i < 6; i++) printf("%02X ", (unsigned)wire[i]);
    printf("\n%d.%d.%d.%d port %d\n", wire[0], wire[1], wire[2],
           wire[3], wire[4] << 8 | wire[5]);
    return 0;
}
''',
         answer='<pre>addr 0xC0A8010A\nC0 A8 01 0A 1F 90 \n192.168.1.10 port 8080</pre><p>192, 168, 1 and 10 are 0xC0, 0xA8, 0x01 and 0x0A, so the address as a number is <code>0xC0A8010A</code>. Network byte order is big-endian, so the most significant byte goes first, and port 8080 = 0x1F90 becomes the bytes <code>1F 90</code>. On a little-endian host this is what <code>htonl</code> and <code>htons</code> produce; writing the bytes with shifts gives the same result on any host.</p>'),
    dict(kind='classic', week=40, title='Trusting a Length Prefix',
         q='A server reads a 4-byte length from the client and then calls <code>malloc(len)</code> and reads <code>len</code> bytes. Why is this dangerous, and what must the server do?',
         answer='<p>The length comes from the peer, and the peer may be hostile or simply broken. A value near 4 GB makes the server allocate a huge block for every connection, which is an easy denial of service. If the length is later multiplied by an element size, or 1 is added for a terminator, the computation can wrap around, the allocation is small, and the following read overruns it: a heap buffer overflow chosen by the attacker.</p><p>The server must convert the prefix with <code>ntohl</code> (or decode it with shifts), compare it against a protocol maximum <em>before</em> allocating anything, and close the connection if it is too large. Any size arithmetic must be checked for overflow, and the read loop must stop at the announced length, never at the buffer\'s end.</p>'),
    dict(kind='classic', week=40, title='Ignoring a Short send',
         q='The reply in this server is sometimes cut off at the client. Find the bug and write a <code>send_all</code> function that fixes it.',
         code=r'''send(conn, reply, reply_len, 0);''',
         answer='<p><code>send</code> may transfer fewer bytes than requested, for example when the socket buffer is nearly full; the return value says how many were taken. The code ignores it, so the rest of the reply is lost. It also ignores errors, and a signal can interrupt the call with <code>EINTR</code>.</p><pre>int send_all(int fd, const char *buf, size_t len)\n{\n    while (len &gt; 0) {\n        ssize_t n = send(fd, buf, len, MSG_NOSIGNAL);\n        if (n &lt; 0) {\n            if (errno == EINTR) continue;\n            return -1;\n        }\n        buf += n;\n        len -= (size_t)n;\n    }\n    return 0;\n}</pre><p><code>MSG_NOSIGNAL</code> turns a write to a closed connection into an <code>EPIPE</code> error instead of a <code>SIGPIPE</code> that would kill the server. The caller checks the result and closes the connection on failure.</p>'),
]
