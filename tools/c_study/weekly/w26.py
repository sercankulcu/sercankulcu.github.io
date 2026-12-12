# Study questions for "Programming with C", week 26.
# The first entries are copied unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=26, title='Short Return From fread',
         q='A program calls <code>n = fread(buf, 32, 4, f);</code> and gets <code>n == 3</code>. What does that tell you?',
         options=['Three bytes were read, so the file is almost empty',
                  'The call failed completely and the data in the buffer is invalid',
                  'Three whole items were read; end of file or an error stopped it',
                  'All requested data was read, and the 3 counts the extra terminator'],
         ok=2,
         why='C: <code>fread</code> returns the number of items transferred, not bytes. A value smaller than the requested count means end of file or an error; use <code>feof</code> and <code>ferror</code> afterwards to tell them apart. The three items that were read are valid.'),
    dict(kind='classic', week=26, title='Why Not While feof',
         q='Explain why <code>while (!feof(f)) { fgets(line, sizeof line, f); process(line); }</code> is wrong, show the correct loop, and say how to find out afterwards why it ended.',
         answer='<p><code>feof</code> reports whether a previous read already reached the end of the file; it cannot predict. After the last good line the flag is still false, so the loop runs once more, <code>fgets</code> fails and leaves the buffer unchanged, and <code>process</code> handles stale data (the last line twice).</p><p>Drive the loop on the return value of the read: <code>while (fgets(line, sizeof line, f) != NULL) { process(line); }</code>.</p><p>Afterwards test <code>ferror(f)</code>: if true, a real read error ended the loop (report it with <code>perror</code>); otherwise <code>feof(f)</code> is true and it was the normal end of input.</p>'),

    dict(kind='mc', title='Opening A File To Update It',
         q='A program must change one record in the middle of an existing binary file and keep the rest. Which mode does that?',
         options=['<code>"wb+"</code>, which opens the file for both reading and writing',
                  '<code>"ab"</code>, which keeps the data and writes after the old content',
                  '<code>"r+b"</code>, which needs the file to exist and does not truncate it',
                  '<code>"wb"</code>, followed by fseek to the record that has to change'],
         ok=2,
         why='C: <code>"r+"</code> opens an existing file for reading and writing without changing its length, so you can <code>fseek</code> to the record and overwrite it; <code>b</code> prevents newline translation. Every <code>"w"</code> mode truncates the file to zero length when it opens it, so A and D destroy the data. In append mode every write goes to the end, whatever the position.'),

    dict(kind='mc', title='A Different Order When Redirected',
         q='On the terminal a program\'s normal output and its error messages appear in the order they were printed. After <code>./prog &gt; out.txt 2&gt;&amp;1</code> the errors come first in the file. Why?',
         options=['The shell sorts the two streams by name before it writes the file',
                  'Redirected stdout is fully buffered, while stderr is unbuffered',
                  'Writing to a file is slower than writing to the terminal screen',
                  'stderr has a higher priority, so the kernel writes it first'],
         ok=1,
         why='B: to a terminal <code>stdout</code> is line buffered and each line appears at once; to a file or pipe it is fully buffered and written only when the buffer fills or the program ends. <code>stderr</code> is unbuffered in both cases, so its messages reach the file immediately, ahead of normal output still in the buffer. Call <code>fflush(stdout)</code> where the order matters.'),

    dict(kind='mc', title='Why Check fclose',
         q='A program writes a report with <code>fprintf</code>, every call succeeds, and then it ignores the return value of <code>fclose</code>. What can it miss?',
         options=['That the file name was not valid, which fopen does not check',
                  'Nothing; once fprintf succeeded, the data is already on disk',
                  'That the final flush failed, so the file is incomplete or empty',
                  'That the file was already closed by the last fprintf call'],
         ok=2,
         why='C: <code>fprintf</code> usually only copies into the stream\'s buffer, so its success says little about the disk. <code>fclose</code> flushes what is left, and that write can fail on a full disk, a broken pipe or a network file system. If its result is ignored, the program reports success for a file that never reached the disk. An invalid name already makes <code>fopen</code> fail.'),

    dict(kind='output', title='puts, fputs And printf',
         q='What does this program print? (The value of <code>n</code> is printed too.)',
         code=r'''#include <stdio.h>

int main(void)
{
    fputs("one", stdout);
    puts("two");
    fputs("three\n", stdout);
    putchar('[');
    int n = printf("four\n");
    printf("] n=%d\n", n);
    return 0;
}
''',
         answer='<pre>onetwo\nthree\n[four\n] n=5\n</pre><p><code>puts</code> adds a newline after the string; <code>fputs</code> writes the string exactly as given, so "one" and "two" end up on the same line. <code>printf</code> returns the number of characters it wrote, here four letters and a newline, 5; a negative value would mean an error.</p>'),

    dict(kind='output', title='Seeking In Fixed-Size Records',
         q='The program writes five <code>int</code> records to a binary file and then reads it back. What does it print? (It uses <code>sizeof(int)</code> only in calculations, so the output is the same on every platform.)',
         code=r'''#include <stdio.h>

int main(void)
{
    int data[5] = { 10, 20, 30, 40, 50 }, buf[4], one;
    FILE *f = fopen("q26.dat", "wb+");
    if (f == NULL) return 1;

    printf("%zu\n", fwrite(data, sizeof(int), 5, f));
    fseek(f, 0, SEEK_END);
    printf("%ld records\n", ftell(f) / (long)sizeof(int));
    fseek(f, 2 * (long)sizeof(int), SEEK_SET);
    if (fread(&one, sizeof one, 1, f) == 1)
        printf("record 2 = %d\n", one);
    fseek(f, 3 * (long)sizeof(int), SEEK_SET);
    size_t got = fread(buf, sizeof(int), 4, f);
    printf("asked 4, got %zu, eof=%d\n", got, feof(f) != 0);
    fclose(f);
    remove("q26.dat");
    return 0;
}
''',
         answer='<pre>5\n5 records\nrecord 2 = 30\nasked 4, got 2, eof=1\n</pre><p><code>fwrite</code> returns the number of items written, 5. Seeking to the end and dividing the position by the record size gives the number of records. Because every record has the same size, record n starts at <code>n * sizeof(int)</code>, so the program jumps straight to record 2 without reading 0 and 1. From record 3 only two records remain, so <code>fread</code> returns a short count, 2 items, and the end-of-file indicator is set.</p>'),

    dict(kind='output', title='A Bounded Scan Set',
         q='<code>sscanf</code> returns the number of fields it filled. What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    const char *lines[] = { "1,Ada,95.5", "bad line",
                            "5,Linus,not-a-number",
                            "7,Bartholomew,80" };
    for (int i = 0; i < 4; i++) {
        int id = 0;
        char name[8] = "";
        double score = 0.0;
        int n = sscanf(lines[i], "%d,%7[^,],%lf", &id, name, &score);
        printf("%d: %d [%s] %.1f\n", n, id, name, score);
    }
    return 0;
}
''',
         answer='<pre>3: 1 [Ada] 95.5\n0: 0 [] 0.0\n2: 5 [Linus] 0.0\n2: 7 [Barthol] 0.0\n</pre><p><code>%7[^,]</code> reads at most seven characters that are not a comma, so it can never overflow <code>name[8]</code>. A good line fills all three fields. "bad line" has no leading number, so nothing is filled. For "not-a-number" the id and the name succeed but the double fails, giving 2. "Bartholomew" is cut at seven characters; the next input character is then "o", not the expected comma, so the score is not read either. Always compare the return value with the number of fields you need.</p>'),

    dict(kind='classic', title='Buffering And Flushing',
         q='Name the three buffering modes, which stream uses each by default, and describe two situations in which a program must call <code>fflush</code> (or would lose output without it).',
         answer='<p><b>Fully buffered</b>: data is written when the buffer fills; the default for files, and for <code>stdout</code> when it is redirected to a file or pipe. <b>Line buffered</b>: written at every newline; <code>stdout</code> connected to a terminal. <b>Unbuffered</b>: written immediately; <code>stderr</code>.</p><p>1. A prompt without a newline, <code>printf("Name: ");</code>, may stay in the buffer while the program waits for input, so the user sees nothing; <code>fflush(stdout)</code> before reading fixes it.</p><p>2. If the program crashes, everything still in a buffer is lost; the last <code>printf</code> before a segmentation fault may never appear, which misleads printf debugging. Flush (or write diagnostics to <code>stderr</code>) before a risky step. A related case: output that another process reads through a pipe arrives only when the buffer fills unless it is flushed. <code>fflush(NULL)</code> flushes every output stream; <code>setvbuf</code> changes the mode.</p>'),

    dict(kind='classic', title='Raw Structures In A File',
         q='A program saves its records with <code>fwrite(&amp;r, sizeof r, 1, f)</code>, where <code>Record</code> is <code>{ int id; char name[32]; double score; }</code>. It works on the author\'s machine. Name what can break when the file is read on another machine or by another compiler, and say what to do instead. What does this format do well?',
         answer='<p>The bytes embed three decisions the standard does not fix: the size of <code>int</code> (and of the whole record), the byte order (little- or big-endian), and the padding the compiler puts between <code>name</code> and <code>score</code>, whose contents are also unspecified. Another architecture or compiler can disagree on any of them and read nonsense.</p><p>Instead serialize field by field in a defined format: fixed-width integers (<code>uint32_t</code>) written byte by byte in a chosen order, strings with an explicit length, floating-point values in an agreed representation, or simply a text format such as CSV.</p><p>The strength of fixed-size records is direct access: record n starts at <code>n * sizeof(Record)</code>, so <code>fseek</code> reaches it in constant time without reading anything before it. A portable binary format can keep that property by giving every record a fixed size of its own.</p>'),
]
