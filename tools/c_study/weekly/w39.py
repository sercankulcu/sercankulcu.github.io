# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=39, title='The Silent Pipe Reader',
         q='A parent creates a pipe, forks, and the child reads from the pipe until end of file. The parent writes its data, then waits for the child, but the child never finishes. What is the most likely cause?',
         options=['The child should have called <code>exit</code> instead of <code>_exit</code> after reading.',
                  'The pipe buffer is full, because a pipe can hold at most one byte at a time.',
                  'The parent still has the write end open, so the reader never sees end of file.',
                  'The child must call <code>waitpid</code> on the parent before it may read.'],
         ok=2,
         why='C: the reader sees end of file only when every copy of the write end is closed, including the parent\'s own. Each process must close the pipe ends it does not use, so the parent has to close its write end before it waits.'),
    dict(kind='mc', week=39, title='Parent or Child',
         q='After <code>pid_t pid = fork();</code> succeeds, how does the code tell which of the two processes it is running in?',
         options=['<code>pid</code> is the parent\'s process id in the child and 0 in the parent',
                  '<code>pid</code> is 0 in the child and the child\'s process id in the parent',
                  '<code>getpid()</code> returns 0 in the child until the child calls <code>exec</code>',
                  'Only the parent returns from <code>fork</code>; the child starts again at <code>main</code>'],
         ok=1,
         why='B: both processes continue from the same instruction with identical copies of memory, so the return value is the only difference: 0 in the child, the new child\'s id in the parent, and a negative value if no child was created. The child can find its parent with <code>getppid()</code>; its own <code>getpid()</code> is never 0.'),
    dict(kind='mc', week=39, title='Zombies Under a Server',
         q='<code>ps</code> shows many processes in state <code>Z</code> (defunct) under a long-running server that forks a child per request. What is the cause?',
         options=['The children exited, but the server never collected their status with <code>waitpid</code>',
                  'The children are stuck in a loop and no longer respond to any signal at all',
                  'The server has exited, so its children have no parent left to report to',
                  'The children called <code>_exit</code> instead of <code>exit</code> and skipped cleanup'],
         ok=0,
         why='A: a zombie is a child that has finished but whose exit status has not been collected; the kernel keeps its process-table entry until the parent calls <code>wait</code> or <code>waitpid</code>. The cure is to reap every child, for example with <code>waitpid(-1, &amp;st, WNOHANG)</code> in a loop, or to set <code>SIGCHLD</code> to <code>SIG_IGN</code>. Children whose parent has died are adopted and reaped by init, so option C does not produce zombies.'),
    dict(kind='mc', week=39, title='Inside a Signal Handler',
         q='Which of these is safe to do inside a <code>SIGINT</code> handler?',
         options=['Call <code>printf</code> to report which signal has arrived',
                  'Call <code>malloc</code> to save a copy of the current state',
                  'Lock the mutex that protects the program\'s shared data',
                  'Set a <code>volatile sig_atomic_t</code> flag and return'],
         ok=3,
         why='D: a handler can interrupt the program anywhere, even inside <code>printf</code> or <code>malloc</code> while their internal state is half updated; calling them again corrupts that state or deadlocks. Locking a mutex that the interrupted code already holds deadlocks too. Only async-signal-safe functions may be called, and the safe pattern is to set a flag and do the real work in the main loop.'),
    dict(kind='output', week=39, title='The Flag Pattern',
         q='What does this program print? (<code>signal</code> and <code>raise</code> are part of standard C.)',
         code=r'''#include <stdio.h>
#include <signal.h>

static volatile sig_atomic_t stop = 0;

static void on_int(int sig) { (void)sig; stop = 1; }

int main(void)
{
    signal(SIGINT, on_int);
    int work = 0;
    while (!stop) {
        work++;
        if (work == 3) raise(SIGINT);
    }
    printf("stopped after %d steps\n", work);
    stop = 0;
    signal(SIGINT, on_int);
    raise(SIGINT);
    printf("stop = %d\n", (int)stop);
    return 0;
}
''',
         answer='<pre>stopped after 3 steps\nstop = 1</pre><p><code>raise</code> delivers the signal before it returns, so the handler runs during the third step and only sets the flag; the loop sees it at its next test and ends. The handler does no printing, which is the safe discipline. The handler is installed again before the second <code>raise</code> because with <code>signal</code> some systems reset the action to the default after one delivery; <code>sigaction</code> avoids this difference.</p>'),
    dict(kind='output', week=39, title='Writing Everything',
         q='<code>fake_write</code> imitates a <code>write</code> on a pipe that accepts at most 5 bytes per call. What does this program print?',
         code=r'''#include <stdio.h>

static long fake_write(const char *buf, size_t len)
{
    size_t n = len < 5 ? len : 5;
    printf("[%.*s]", (int)n, buf);
    return (long)n;
}

static int write_all(const char *buf, size_t len)
{
    while (len > 0) {
        long n = fake_write(buf, len);
        if (n < 0) return -1;
        buf += n;
        len -= (size_t)n;
    }
    return 0;
}

int main(void)
{
    if (write_all("hello, pipe!", 12) == 0) puts("\nall sent");
    return 0;
}
''',
         answer='<pre>[hello][, pip][e!]\nall sent</pre><p>A short write is not an error: the call reports how much it accepted, and the caller must advance the pointer and try again with the rest. The twelve bytes go out in three calls, as 5 + 5 + 2. A program that calls <code>write</code> once and ignores the return value silently loses data on pipes and sockets. A real <code>write_all</code> also retries when the call fails with <code>EINTR</code>.</p>'),
    dict(kind='output', week=39, title='exit Versus _Exit',
         q='What does this program print? What would it print if <code>main</code> called <code>finish(1)</code> instead?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static void first(void)  { puts("handler 1"); }
static void second(void) { puts("handler 2"); }

static void finish(int quick)
{
    fflush(stdout);
    if (quick) _Exit(EXIT_SUCCESS);
    exit(EXIT_SUCCESS);
}

int main(void)
{
    atexit(first);
    atexit(second);
    puts("work done");
    finish(0);
}
''',
         answer='<pre>work done\nhandler 2\nhandler 1</pre><p><code>exit</code> runs the functions registered with <code>atexit</code> in the reverse order of registration, then flushes and closes the streams. With <code>finish(1)</code> only <code>work done</code> appears: <code>_Exit</code> (and POSIX <code>_exit</code>) ends the process at once, without the handlers. That is why a child whose <code>exec</code> failed calls <code>_exit</code>: it has copies of the parent\'s handlers and buffers, and running them a second time would repeat their effects.</p>'),
    dict(kind='classic', week=39, title='Printed Twice',
         q='Run as <code>./prog &gt; out.txt</code>, this program writes <code>start end</code> twice. Explain why <code>start</code> appears twice although it is printed before <code>fork</code>, and fix it.',
         code=r'''printf("start ");
fork();
printf("end\n");''',
         answer='<p><code>printf</code> does not write to the file at once; it puts <code>"start "</code> into the stdio buffer inside the process. When output goes to a file, the buffer is flushed only when it is full or at exit (and even on a terminal there is no newline to flush it). <code>fork</code> copies the whole memory of the process, including the unwritten buffer, so both processes hold <code>"start "</code>, both add <code>"end\\n"</code>, and both flush at exit.</p><p>The fix is to empty the buffer before forking: <code>fflush(stdout);</code> right before <code>fork()</code>. Every program that forks should flush its streams first; the same applies before <code>exec</code>, which discards the buffer.</p>'),
    dict(kind='classic', week=39, title='Running ls > out.txt',
         q='Write the code a shell runs for the command <code>ls -l &gt; out.txt</code>: start <code>ls</code> with its standard output going to the file, and wait for it. Check the errors.',
         answer='<pre>pid_t pid = fork();\nif (pid &lt; 0) { perror("fork"); return -1; }\nif (pid == 0) {\n    int fd = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\n    if (fd &lt; 0) { perror("open"); _exit(127); }\n    if (dup2(fd, STDOUT_FILENO) &lt; 0) { perror("dup2"); _exit(127); }\n    close(fd);\n    char *argv[] = { "ls", "-l", NULL };\n    execvp("ls", argv);\n    perror("execvp");\n    _exit(127);\n}\nint status;\nif (waitpid(pid, &amp;status, 0) &lt; 0) { perror("waitpid"); return -1; }</pre><p>The redirection happens in the child, between <code>fork</code> and <code>exec</code>, so the shell\'s own output is not affected. <code>dup2</code> makes descriptor 1 refer to the file, and the original descriptor is closed because it is no longer needed. <code>exec</code> keeps open descriptors, so <code>ls</code> writes to the file without knowing it. If <code>exec</code> returns, it failed, and the child ends with <code>_exit</code>. The parent reaps the child with <code>waitpid</code>, so no zombie is left.</p>'),
    dict(kind='classic', week=39, title='Why the Child Uses _exit',
         q='After a failed <code>execvp</code>, the child process calls <code>_exit(127)</code>, not <code>exit(127)</code>. What would go wrong with <code>exit</code>?',
         answer='<p>After <code>fork</code> the child has a copy of everything in the parent: the unwritten stdio buffers and the list of <code>atexit</code> handlers. <code>exit</code> flushes those buffers and runs those handlers, so text the parent had printed but not yet flushed would be written twice, once by the child and once later by the parent. Handlers that delete temporary files, write a log line or send a goodbye message on a connection would also run twice.</p><p><code>_exit</code> ends the process at once and does neither. The status 127 is the shell convention for "command not found", so the parent can tell a failed <code>exec</code> from the command\'s own failure.</p>'),
]
