# Week 31 study questions: Command-Line Interfaces and the Environment.
# Output programs compiled with: python -m ziglang cc -std=c17 -Wall -Wextra

CODE_ATEXIT = r'''#include <stdio.h>
#include <stdlib.h>

static void first(void)  { puts("first handler"); }
static void second(void) { puts("second handler"); }

static void fail(const char *why)
{
    printf("fatal: %s\n", why);
    exit(EXIT_FAILURE);
}

int main(void)
{
    atexit(first);
    atexit(second);
    puts("working");
    fail("disk full");
    puts("never printed");
    return 0;
}
'''

CODE_PARSE = r'''#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
static int parse_long(const char *text, long *out)
{
    char *end;
    if (*text == '\0') return 0;
    errno = 0;
    long value = strtol(text, &end, 10);
    if (*end != '\0' || errno == ERANGE) return 0;
    *out = value;
    return 1;
}

int main(void)
{
    const char *in[] = { "42", "", "12abc", "-7", " 5",
                         "99999999999999999999" };
    for (int i = 0; i < 6; i++) {
        long v = 0;
        if (parse_long(in[i], &v)) printf("[%s] -> %ld\n", in[i], v);
        else printf("[%s] rejected\n", in[i]);
    }
    return 0;
}
'''

CODE_ARGS = r'''#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void)
{
    char *args[] = { "tool", "-v", "-n", "3", "--", "-x.txt",
                     "b.txt", NULL };
    int count = 7, verbose = 0, n = 1, i = 1;
    for (; i < count && args[i][0] == '-'; i++) {
        if (strcmp(args[i], "--") == 0) { i++; break; }
        if (strcmp(args[i], "-v") == 0) verbose = 1;
        else if (strcmp(args[i], "-n") == 0 && i + 1 < count)
            n = atoi(args[++i]);
        else printf("unknown option %s\n", args[i]);
    }
    printf("verbose=%d n=%d\n", verbose, n);
    for (; i < count; i++) printf("operand %s\n", args[i]);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=31, title='Ways Out of a Program',
         q='A program registers a cleanup function with <code>atexit</code> that deletes a temporary file. In which case does the file still get deleted?',
         options=['The program calls <code>_Exit(1)</code> from deep inside a helper function.',
                  'The program calls <code>abort()</code> after detecting corrupted data.',
                  'The program calls <code>exit(1)</code> from deep inside a helper function.',
                  'The program is killed by a segmentation fault in the middle of its work.'],
         ok=2,
         why='C: <code>exit</code> (like returning from <code>main</code>) runs the registered handlers and flushes the streams. <code>_Exit</code> and <code>abort</code> skip both, and a fatal signal never reaches the handlers, so cleanup that must always happen cannot rely on <code>atexit</code> alone.'),
    dict(kind='mc', title='A File Named with a Dash',
         q='A user needs to run a well-behaved filter on a file called <code>-report.txt</code>. Which command works?',
         options=['<code>./filter -report.txt</code>, because getopt knows that file names end in <code>.txt</code>.',
                  '<code>./filter -- -report.txt</code>, because <code>--</code> ends the options.',
                  '<code>./filter - -report.txt</code>, because <code>-</code> marks the next word as a file.',
                  '<code>./filter -o -report.txt</code>, because <code>-o</code> takes the next word as its value.'],
         ok=1,
         why="B: after <code>--</code> every argument is an operand, even if it begins with a dash, and getopt leaves <code>optind</code> pointing at it. A would be parsed as the options <code>-r</code>, <code>-e</code> and so on. A lone <code>-</code> conventionally means standard input, and <code>-o</code> names the output file, not an input. The path <code>./-report.txt</code> would also work."),
    dict(kind='mc', title='Which Layer Wins?',
         q='The filter reads its prefix from a configuration file, from the environment variable <code>FILTER_PREFIX</code>, and from the option <code>-p</code>. A user runs <code>FILTER_PREFIX=\'env: \' ./filter -p \'flag: \'</code> and the file sets <code>prefix = file:</code>. Which prefix is used?',
         options=['<code>file:</code>, because a configuration file records a lasting choice.',
                  '<code>env: </code>, because the environment is read after the options.',
                  '<code>flag: </code>, because the command line is the most specific layer.',
                  'None; the program must stop with an error, since the settings disagree.'],
         ok=2,
         why="C: the layers are applied in the order defaults, file, environment, command line, each overriding the one before. The most specific source wins, so a flag changes one run without editing the file or the session. Conflicting layers are the normal case, not an error; a <code>--show-config</code> option helps the user see which layer won."),
    dict(kind='mc', title='An Exit Status of 256',
         q='A program ends with <code>exit(256)</code> to report a special failure. What status does a shell script see in <code>$?</code>?',
         options=['256, because <code>exit</code> passes its full <code>int</code> argument to the parent.',
                  '1, because any non-zero argument is turned into the general failure code.',
                  '255, because larger values are clamped to the largest status a shell shows.',
                  '0, because only the low eight bits of the status reach the parent process.'],
         ok=3,
         why="D: the parent receives only the low eight bits, and 256 is 1 0000 0000 in binary, so the script sees 0, which means success. The failure is silently reported as success. Keep exit codes in 0 to 125; values above 128 conventionally mean the process was killed by a signal."),
    dict(kind='output', title='Leaving from Deep Inside',
         q='What does this program print?',
         code=CODE_ATEXIT,
         answer='<pre>working\nfatal: disk full\nsecond handler\nfirst handler</pre><p><code>exit</code> called from <code>fail</code> ends the program at once, so the last <code>puts</code> in <code>main</code> never runs. Before the process ends, <code>exit</code> calls the registered handlers in the reverse order of registration, then flushes the streams, so the handlers\' output still appears. The exit status is 1.</p>'),
    dict(kind='output', title='Validating a Number',
         q='What does this program print? (Note the space before the 5.)',
         code=CODE_PARSE,
         answer='<pre>[42] -&gt; 42\n[] rejected\n[12abc] rejected\n[-7] -&gt; -7\n[ 5] -&gt; 5\n[99999999999999999999] rejected</pre><p><code>strtol</code> stops at the first character that cannot belong to the number and stores its position in <code>end</code>; requiring <code>*end == \'\\0\'</code> rejects trailing junk such as <code>abc</code>. It skips leading white space, so <code>" 5"</code> is accepted. The twenty-digit number does not fit in any <code>long</code>, so <code>strtol</code> sets <code>errno</code> to <code>ERANGE</code>, and the value is rejected instead of being silently clamped.</p>'),
    dict(kind='output', title='A Hand-Written Option Loop',
         q='The array <code>args</code> plays the part of <code>argv</code>. What does this program print?',
         code=CODE_ARGS,
         answer='<pre>verbose=1 n=3\noperand -x.txt\noperand b.txt</pre><p>The loop consumes <code>-v</code>, then <code>-n</code> together with its value 3 (the <code>++i</code> skips over it). At <code>--</code> it steps past the separator and stops, so <code>-x.txt</code> is treated as an operand even though it begins with a dash. The second loop continues from the same <code>i</code>, as an operand loop starting at <code>optind</code> would.</p>'),
    dict(kind='classic', title='Where Help and Errors Go',
         q='A tool prints its usage text to <code>stderr</code> both for <code>--help</code> and after an unknown option, and exits with status 1 in both cases. What is wrong with this, and what should it do instead?',
         answer='<p>For <code>--help</code> the usage text is what the user asked for: it is the program\'s output, so it belongs on <code>stdout</code>, where it can be piped to a pager or to <code>grep</code>, and the status should be 0 because the request succeeded.</p><p>After an unknown option nothing the user wanted was produced, so the message and the usage are diagnostics: they go to <code>stderr</code>, which keeps them visible when the output is redirected and keeps them out of a pipeline. The status should be non-zero; by convention 2 means misuse, which lets a script tell a usage error from a runtime failure (1).</p>'),
    dict(kind='classic', title='Find the Problems with getenv',
         q='Find three problems in this function, which builds the path of the user\'s configuration file.',
         code=r'''char config_path[64];

void find_config(void)
{
    char *home = getenv("HOME");
    strcpy(config_path, home);
    strcat(config_path, "/.toolrc");
}''',
         answer='<p>1. <code>getenv</code> returns <code>NULL</code> when <code>HOME</code> is not set, and <code>strcpy</code> then dereferences a null pointer. There must be a fallback or an error.</p><p>2. The value is under the user\'s control and its length is not checked: a long <code>HOME</code> overflows the 64-byte array. Environment values are untrusted input, exactly like <code>argv</code>.</p><p>3. A truncated or failed path is never reported. A safer version:</p><pre>const char *home = getenv("HOME");\nif (home == NULL) home = ".";\nint n = snprintf(config_path, sizeof config_path,\n                 "%s/.toolrc", home);\nif (n &lt; 0 || (size_t)n &gt;= sizeof config_path) {\n    return false;              /* path too long: report it */\n}</pre><p>(If the pointer from <code>getenv</code> were kept for later, it should also be copied, because a later <code>setenv</code> may invalidate it.)</p>'),
    dict(kind='classic', title='exit Inside a Library',
         q='A parsing library calls <code>exit(1)</code> when it meets a malformed line. Why is this a poor design, and what should the library do instead?',
         answer='<p>Only the program knows what a failure means for it. A text editor that uses the library might want to show a message and let the user correct the file; a server might want to reject one request and carry on. <code>exit</code> takes that decision away from the caller and ends the whole process, skipping any cleanup that is not registered with <code>atexit</code>, such as an unsaved document or an open transaction.</p><p>The library should return a status (an error code, or <code>false</code> plus details such as the line number) and leave the decision to its caller. Only <code>main</code>, which knows the whole program, should decide to end it.</p>'),
]
