# Study questions for "Programming with C", week 23.
# The first entries are copied unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=23, title='The End Of argv',
         q='A program <code>main(int argc, char *argv[])</code> is started as <code>./prog 7</code>. Which statement is guaranteed by the C standard?',
         options=['<code>argv[1]</code> points to the text "7" and <code>argv[2]</code> is an undefined pointer',
                  '<code>argv[argc]</code> is a null pointer, so a loop may stop at the first null entry',
                  '<code>argv[0]</code> is always the first argument the user typed after the program name',
                  '<code>argv[1]</code> holds the integer 7 once the shell has finished converting it'],
         ok=1,
         why='B: <code>argv[argc]</code> is a null pointer, which allows <code>for (char **p = argv + 1; *p; p++)</code>. In A the pointer after the last argument is that null pointer, not undefined. C is wrong because argv[0] is the program name as invoked, and D is wrong because every argument arrives as a string.'),
    dict(kind='output', week=23, title='strtol And The End Pointer',
         q='What does this program print?',
         code='''#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>

int main(void)
{
    const char *s;
    char *end;
    long v;

    s = "12abc";
    v = strtol(s, &end, 10);
    printf("%ld [%s] %td\\n", v, end, end - s);

    s = "abc";
    v = strtol(s, &end, 10);
    printf("%ld %d\\n", v, end == s);

    s = "  -7";
    v = strtol(s, &end, 10);
    printf("%ld %d\\n", v, *end == '\\0');
    return 0;
}
''',
         answer='<pre>12 [abc] 2\n0 1\n-7 1\n</pre><p>For "12abc" the conversion stops at the first non-digit, so <code>end</code> points at "abc", two characters in. For "abc" nothing is converted: the result is 0 but <code>end == s</code> reveals that it was not a number. In "  -7" leading white space and the sign are accepted and <code>end</code> reaches the terminator. This is exactly the information <code>atoi</code> throws away.</p>'),

    dict(kind='mc', title='Clearing errno First',
         q='In the full <code>strtol</code> pattern, why is <code>errno = 0;</code> written immediately before the call?',
         options=['<code>strtol</code> reads errno to decide which base to use for the text',
                  'Library functions only set errno, so an old ERANGE could still be there',
                  'Without it <code>strtol</code> returns 0 for every input it is given',
                  'It resets the end pointer, which would otherwise keep its old value'],
         ok=1,
         why='B: nothing in the library ever clears <code>errno</code>; a function sets it on failure and leaves it alone otherwise. A value left from an unrelated earlier failure would make a successful conversion look like an overflow. errno plays no part in choosing the base (A), the return value does not depend on it (C), and the end pointer is written by every call (D).'),

    dict(kind='mc', title='strtoul And A Minus Sign',
         q='What does <code>strtoul("-1", &amp;end, 10)</code> do?',
         options=['It fails: <code>end</code> equals the start, because a sign is not a digit',
                  'It fails with <code>errno</code> set to ERANGE, since -1 is not unsigned',
                  'It succeeds and returns <code>ULONG_MAX</code>, the negated value',
                  'It succeeds and returns 1, because the sign character is skipped'],
         ok=2,
         why='C: <code>strtoul</code> accepts an optional sign, converts the digits, and then negates the result in unsigned arithmetic, so -1 becomes <code>ULONG_MAX</code> with no error and <code>end</code> at the terminator. Every check in the usual pattern passes. A parser for unsigned values must therefore reject a leading <code>-</code> itself.'),

    dict(kind='mc', title='A Friendly Message On stdout',
         q='A filter prints its results to <code>stdout</code> and then <code>printf("Processing complete!\\n");</code>. What is wrong with that last line?',
         options=['Nothing; a summary line helps the user and does no harm',
                  'It becomes part of the data that the next tool in a pipe reads',
                  'It changes the exit status of the program to a non-zero value',
                  'It is lost, because stdout is not flushed before main returns'],
         ok=1,
         why='B: <code>stdout</code> is the channel another program consumes, so in <code>prog | next</code> the message arrives at <code>next</code> as one more record. Progress and summary messages belong on <code>stderr</code>, which stays on the terminal when output is redirected. printf does not change the exit status, and buffered output is flushed at normal termination.'),

    dict(kind='output', title='Validating Integers',
         q='<code>parse_int</code> is the full pattern from the notes, written compactly. What does this program print? (The last string is too large for a 32-bit <code>int</code>, whether <code>long</code> has 32 or 64 bits.)',
         code=r'''#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>

static int parse_int(const char *text, int *out)
{
    char *end;
    errno = 0;
    long v = strtol(text, &end, 10);
    if (end == text || *end != '\0' || errno == ERANGE
        || v < INT_MIN || v > INT_MAX) return 0;
    *out = (int)v;
    return 1;
}

int main(void)
{
    const char *in[] = { "42", "", "12abc", " -7", "99999999999" };
    for (int i = 0; i < 5; i++) {
        int v = -1, ok = parse_int(in[i], &v);
        printf("[%s] %s %d\n", in[i], ok ? "ok " : "bad", v);
    }
    return 0;
}
''',
         answer='<pre>[42] ok  42\n[] bad -1\n[12abc] bad -1\n[ -7] ok  -7\n[99999999999] bad -1\n</pre><p>For the empty string nothing is converted, so <code>end == text</code>. "12abc" leaves <code>end</code> on the letter, so trailing rubbish is refused. Leading white space and a sign are accepted, so " -7" is valid. The last value overflows either <code>long</code> (ERANGE) or the <code>int</code> range check. On failure <code>*out</code> is never written, so <code>v</code> keeps its -1.</p>'),

    dict(kind='output', title='Walking An argv Array',
         q='The array below has exactly the shape the system gives <code>main</code> for <code>./prog -v data.txt "two words"</code>. What does the program print?',
         code=r'''#include <stdio.h>
#include <string.h>

static void show(int argc, char *argv[])
{
    printf("argc=%d name=%s\n", argc, argv[0]);
    for (char **p = argv + 1; *p != NULL; p++) {
        if (strcmp(*p, "-v") == 0)
            puts("  option -v");
        else
            printf("  arg '%s' (%zu chars)\n", *p, strlen(*p));
    }
    printf("argv[argc] is %s\n", argv[argc] == NULL ? "NULL" : "?");
}

int main(void)
{
    char *args[] = { "./prog", "-v", "data.txt", "two words", NULL };
    show(4, args);
    return 0;
}
''',
         answer='<pre>argc=4 name=./prog\n  option -v\n  arg \'data.txt\' (8 chars)\n  arg \'two words\' (9 chars)\nargv[argc] is NULL\n</pre><p>The count includes the program name, so four strings give <code>argc</code> 4, and the real arguments start at <code>argv[1]</code>. The pointer walk stops at the null entry that always follows the last argument, which is also why <code>argv[argc]</code> is NULL. The shell has already removed the quotes, so "two words" is one argument of nine characters.</p>'),

    dict(kind='classic', title='A Ranged Number Parser',
         q='Write <code>bool parse_port(const char *text, int *out)</code> that accepts only a decimal integer from 1 to 65535 with nothing before or after it, and leaves <code>*out</code> untouched on failure. Say which kind of bad input each check rejects.',
         answer='<pre>bool parse_port(const char *text, int *out)\n{\n    if (text == NULL || *text == \'\\0\') {\n        return false;                 /* empty */\n    }\n    errno = 0;\n    char *end;\n    long v = strtol(text, &amp;end, 10);\n    if (end == text)      return false;   /* no digits        */\n    if (*end != \'\\0\')     return false;   /* trailing rubbish */\n    if (errno == ERANGE)  return false;   /* beyond long      */\n    if (v &lt; 1 || v &gt; 65535) return false; /* outside the range */\n    *out = (int)v;\n    return true;\n}</pre><p>The range check also rejects negative numbers and zero. If leading white space or a <code>+</code> sign should be refused as well, test <code>isdigit((unsigned char)text[0])</code> first, because <code>strtol</code> accepts both. Writing <code>*out</code> only on the last line keeps the caller\'s variable intact on every failure path.</p>'),

    dict(kind='classic', title='A Line Longer Than The Buffer',
         q='A loop reads with <code>fgets(line, sizeof line, stdin)</code> into <code>char line[256]</code>. What happens when an input line has 300 characters, how do you detect it, and what must you do with the rest of the line?',
         answer='<p><code>fgets</code> stores at most 255 characters and a terminator, so the first call returns the first 255 characters with no newline, and the next call returns the remaining 45 characters as if they were a separate line. One input line silently becomes two records, and if both halves happen to be valid (a long run of digits, a configuration value) the program accepts wrong data.</p><p>Detect it by the missing newline: <code>if (strchr(line, \'\\n\') == NULL &amp;&amp; !feof(stdin))</code> means the line did not fit (the <code>feof</code> test allows a last line without a newline). Then report it and drain the remainder: <code>int c; while ((c = getchar()) != \'\\n\' &amp;&amp; c != EOF) { }</code>, and skip the record instead of processing half of it.</p>'),

    dict(kind='classic', title='A Well-Behaved Command-Line Tool',
         q='List the conventions a Unix filter should follow so that it works in a pipeline, and say what goes wrong in a script when each one is broken.',
         answer='<p><b>Results to stdout, diagnostics to stderr.</b> Otherwise <code>prog &gt; out.txt</code> hides the errors inside the file, and the next tool in a pipe reads error text as data.</p><p><b>Exit 0 on success, non-zero on failure.</b> <code>prog &amp;&amp; next</code>, <code>if</code> and <code>$?</code> depend on it; a program that always returns 0 makes every failure look like success.</p><p><b>Read standard input when no file is named.</b> Then <code>cat data | prog</code> and <code>other | prog</code> work without temporary files.</p><p><b>Print nothing extra on success.</b> A "done" line becomes a record in the next tool\'s input. Error messages should also start with <code>argv[0]</code>, so that in a long pipeline the user can see which program complained.</p>'),
]
