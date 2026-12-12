# -*- coding: utf-8 -*-
CODE_37 = r'''#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
#include <string.h>

int main(void)
{
    uint32_t v = 0x12345678u;
    uint8_t b[4];
    b[0] = (uint8_t)(v >> 24);
    b[1] = (uint8_t)(v >> 16);
    b[2] = (uint8_t)(v >> 8);
    b[3] = (uint8_t)v;
    for (int i = 0; i < 4; i++) {
        printf("%02X ", (unsigned)b[i]);
    }
    printf("\n");

    uint32_t back = ((uint32_t)b[0] << 24) | ((uint32_t)b[1] << 16)
                  | ((uint32_t)b[2] << 8)  |  (uint32_t)b[3];
    printf("%" PRIu32 "\n", back);

    const char *s = "h\xC3\xA9llo";
    size_t chars = 0;
    for (const unsigned char *p = (const unsigned char *)s; *p != '\0'; p++) {
        if ((*p & 0xC0) != 0x80) chars++;
    }
    printf("bytes=%zu chars=%zu\n", strlen(s), chars);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=37, title='Bytes and Characters',
         q='What does this program print? (The escape <code>\\xC3\\xA9</code> is the UTF-8 encoding of the letter e with an acute accent.)',
         code=CODE_37,
         answer='<pre>12 34 56 78 \n305419896\nbytes=6 chars=5</pre><p>The shifts work on the value, not on its memory representation, so the bytes come out most significant first on any host, and the decoder rebuilds 0x12345678 = 305419896. The letter e with accent takes two bytes, so <code>strlen</code> says 6; counting only the bytes that are not continuation bytes (<code>10xxxxxx</code>) gives 5 characters.</p>'),
    dict(kind='mc', week=37, title='Choosing a 64-Bit Type',
         q='A program stores file sizes up to several gigabytes in a <code>long</code> and runs correctly on Linux. A colleague wants to build it for 64-bit Windows. What is the problem, and the fix?',
         options=['On Windows <code>long</code> has only 4 bytes, so use <code>int64_t</code> from <code>&lt;stdint.h&gt;</code>.',
                  'On Windows <code>long</code> is always signed, so declare the variable <code>unsigned long</code> instead.',
                  'Windows stores integers big-endian, so convert every value with <code>htonl</code> before using it.',
                  'The <code>long</code> type is 8 bytes on both systems, so no change is needed at all.'],
         ok=0,
         why='A: the standard guarantees only 32 bits for <code>long</code>. It is 8 bytes under LP64 (Linux, macOS) but 4 bytes under LLP64 (64-bit Windows). <code>int64_t</code> states the required width exactly; print it with <code>PRId64</code> from <code>&lt;inttypes.h&gt;</code>.'),
    dict(kind='mc', week=37, title='Printing an int64_t',
         q='Which call prints the <code>int64_t</code> value <code>v</code> correctly on every platform?',
         options=['<code>printf("%ld\\n", v);</code>',
                  '<code>printf("%" PRId64 "\\n", v);</code>',
                  '<code>printf("%d\\n", (int)v);</code>',
                  '<code>printf("%zu\\n", v);</code>'],
         ok=1,
         why='B: <code>PRId64</code> from <code>&lt;inttypes.h&gt;</code> expands to the right conversion for this platform, <code>"ld"</code> or <code>"lld"</code>, and the adjacent string literals are joined at compile time. A is correct only where <code>int64_t</code> is <code>long</code>, which is false on 64-bit Windows. C throws away the upper bits. D uses the conversion for <code>size_t</code>, an unsigned type of another width on some systems.'),
    dict(kind='mc', week=37, title='Searching UTF-8 for a Slash',
         q='A file path is stored as UTF-8 and contains Turkish letters such as ş and ğ. Why does <code>strchr(path, \'/\')</code> still find exactly the slashes?',
         options=['The C library decodes UTF-8 text internally before it compares any two characters',
                  'Turkish letters take a single byte in UTF-8, just like the ASCII letters',
                  'Every byte of a multi-byte UTF-8 sequence is 0x80 or more, so none can equal 0x2F',
                  'In C11 <code>strchr</code> compares whole code points, as <code>char</code> is 32 bits'],
         ok=2,
         why='C: in UTF-8 the lead and continuation bytes of a multi-byte character all have the top bit set, so no byte of ş or ğ can be mistaken for an ASCII character. That is why byte-oriented searching, splitting and comparing keep working on UTF-8 text. <code>strchr</code> knows nothing about encodings, Turkish letters take two bytes, and <code>char</code> is one byte by definition.'),
    dict(kind='mc', week=37, title='Reading an Integer From a Buffer',
         q='A parser has to read a 32-bit integer, in host byte order, that starts at offset 1 of a <code>uint8_t</code> buffer. Which code is correct on every architecture?',
         options=['<code>uint32_t v = *(uint32_t *)(buf + 1);</code>',
                  '<code>uint32_t v = (uint32_t)buf[1];</code>',
                  '<code>uint32_t v = *(uint32_t *)buf + 1;</code>',
                  '<code>uint32_t v; memcpy(&amp;v, buf + 1, sizeof v);</code>'],
         ok=3,
         why='D: <code>memcpy</code> works at any address and is a byte access, so it has neither an alignment problem nor a strict-aliasing problem, and where the hardware allows unaligned loads it compiles to one instruction. A reads through a misaligned <code>uint32_t</code> pointer, which crashes on some architectures and breaks the aliasing rule everywhere. B reads one byte. C reads at offset 0 and then adds 1 to the value.'),
    dict(kind='output', week=37, title='Cutting UTF-8 Safely',
         q='What does this program print? The string is the word "türkçe" in UTF-8; ü is <code>C3 BC</code> and ç is <code>C3 A7</code>. (The literal is split so that <code>\\xA7</code> does not swallow the <code>e</code>.)',
         code=r'''#include <stdio.h>
#include <string.h>

static size_t safe_cut(const char *s, size_t max)
{
    size_t len = strlen(s);
    if (len <= max) return len;
    size_t cut = max;
    while (cut > 0 && ((unsigned char)s[cut] & 0xC0) == 0x80)
        cut--;
    return cut;
}

int main(void)
{
    const char *s = "t\xC3\xBC" "rk\xC3\xA7" "e";
    printf("bytes %zu\n", strlen(s));
    size_t limits[] = { 1, 2, 3, 6, 7 };
    for (int i = 0; i < 5; i++)
        printf("%zu -> %zu\n", limits[i], safe_cut(s, limits[i]));
    return 0;
}
''',
         answer='<pre>bytes 8\n1 -&gt; 1\n2 -&gt; 1\n3 -&gt; 3\n6 -&gt; 5\n7 -&gt; 7</pre><p>The six letters take eight bytes: <code>t C3 BC r k C3 A7 e</code>. <code>safe_cut</code> looks at the byte just after the cut; while it is a continuation byte (<code>10xxxxxx</code>) it moves the cut back. A limit of 2 would end between <code>C3</code> and <code>BC</code>, so only <code>t</code> is kept; a limit of 6 would split ç, so the cut falls back to 5. Limits 1, 3 and 7 already end at a character boundary.</p>'),
    dict(kind='output', week=37, title='Little-Endian Bytes, Big-Endian Reading',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>

static void store_le32(uint8_t *out, uint32_t v)
{
    for (int i = 0; i < 4; i++)
        out[i] = (uint8_t)(v >> (8 * i));
}

static uint32_t load_be32(const uint8_t *in)
{
    return ((uint32_t)in[0] << 24) | ((uint32_t)in[1] << 16)
         | ((uint32_t)in[2] << 8) | (uint32_t)in[3];
}

int main(void)
{
    uint8_t b[4];
    store_le32(b, 0x12345678u);
    for (int i = 0; i < 4; i++) printf("%02X ", (unsigned)b[i]);
    printf("\n%08" PRIX32 "\n", load_be32(b));
    return 0;
}
''',
         answer='<pre>78 56 34 12 \n78563412</pre><p><code>store_le32</code> writes the least significant byte first, whatever the host order is, because it works with shifts on the value. Reading the same bytes as big-endian takes the first byte as the most significant, so the value comes back with its bytes reversed: <code>0x78563412</code>. This is exactly what happens when a writer and a reader disagree about the byte order of a format.</p>'),
    dict(kind='classic', week=37, title='Why a Raw Struct Is Not a File Format',
         q='A program saves its records with the line below and reads them back with <code>fread</code> in the same way. It works on the developer\'s machine. What exactly is written to the file, and why does this make the file unsuitable for exchange between machines? How should the record be written?',
         code=r'''fwrite(&rec, sizeof rec, 1, f);''',
         answer='<p>The call writes the in-memory image of the structure, so the file contains three things that belong to this build, not to the format: the padding that this compiler inserted between the fields (and its contents), the byte order of this machine, and the sizes of the types on this platform (<code>long</code> is 4 bytes on Windows and 8 on Linux). A machine that differs in any of these reads wrong values. Worse, a machine with the same sizes but the opposite byte order reads the file without any error and gets wrong numbers.</p><p>The fix is an explicit wire format: fixed-width fields at fixed offsets, each encoded with shift-based functions such as <code>store_be32</code>, written into a byte buffer, plus a magic number and a version at the start. The reader decodes field by field and checks the magic and the version. Then the record has the same bytes on every machine.</p>'),
    dict(kind='classic', week=37, title='Magic Number and Version',
         q='Why does a well-designed binary format begin with a magic number and a version field? What should the reader do with them?',
         answer='<p>The magic number, a few fixed bytes such as <code>"CREC"</code>, identifies the format. A reader that is given the wrong file, a truncated download or a text file sees the wrong magic and refuses it, instead of interpreting arbitrary bytes as records.</p><p>The version field lets the format change. When a newer writer adds or moves a field, an older reader sees a version it does not know and refuses the data with a clear message, instead of decoding it with the old layout and producing silently wrong values. A wrong value that looks plausible is much worse than an error.</p><p>Both fields only help if they are <em>checked</em>: the reader compares the magic with <code>memcmp</code> and tests the version before it decodes anything else.</p>'),
    dict(kind='classic', week=37, title='Writing Big-Endian 16-Bit Accessors',
         q='Write <code>void store_be16(uint8_t *out, uint16_t v)</code> and <code>uint16_t load_be16(const uint8_t *in)</code>. Explain why they need no test of the host\'s byte order.',
         answer='<pre>void store_be16(uint8_t *out, uint16_t v)\n{\n    out[0] = (uint8_t)(v &gt;&gt; 8);\n    out[1] = (uint8_t)v;\n}\n\nuint16_t load_be16(const uint8_t *in)\n{\n    return (uint16_t)(((uint16_t)in[0] &lt;&lt; 8) | in[1]);\n}</pre><p>Shifts and masks operate on the numeric value of <code>v</code>, not on the way it is stored in memory. <code>v &gt;&gt; 8</code> is the high byte of the number on every machine, so writing it first always produces big-endian output, and the loader rebuilds the value in the same way. A version that copied the bytes of <code>v</code> with <code>memcpy</code> would instead expose the host order and need a conversion such as <code>htons</code>.</p>'),
]
