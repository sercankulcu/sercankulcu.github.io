QUESTIONS = [
    dict(kind='mc', week=14, title='Bounded Copy With strncpy',
         q='What is the problem with this code?',
         code=r'''char dst[5];
strncpy(dst, "hello world", 5);
printf("%s\n", dst);''',
         options=['dst holds "hello" with no terminator, so printf reads past the end',
                  '<code>dst</code> holds "hell" and a terminator, so one character is lost to it',
                  '<code>strncpy</code> refuses to copy at all and leaves dst unchanged here',
                  'The code does not compile, because the source is longer than the array'],
         ok=0,
         why='A: when the source is at least <code>n</code> bytes long, <code>strncpy</code> copies exactly <code>n</code> characters and writes no terminator. The next <code>%s</code> or <code>strlen</code> runs off the end of the array. <code>snprintf(dst, sizeof dst, "%s", src)</code> always terminates.'),

    dict(kind='output', week=14, title='Length, Overlap, And strtok',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <string.h>

int main(void)
{
    char buf[16] = "hello";
    printf("%zu %zu\n", strlen(buf), sizeof buf);

    char s[] = "abcdef";
    memmove(s + 2, s, 3);
    printf("%s\n", s);

    printf("%d\n", strcmp("abc", "abc") == 0);

    char t[] = "a,b";
    char *p = strtok(t, ",");
    printf("%s %s\n", p, t);

    const char *lit = "hello";
    char arr[] = "hello";
    arr[0] = 'J';
    printf("%s %s %zu %zu\n", lit, arr, strlen(arr), sizeof arr);
    return 0;
}''',
         answer='<pre>5 16\nababcf\n1\na a\nhello Jello 5 6</pre><p><code>strlen</code> counts characters before the terminator (5) while <code>sizeof</code> is the whole array (16); for <code>char arr[] = "hello"</code> they are 5 and 6. <code>memmove</code> copies "abc" into positions 2 to 4 as if through a temporary, giving "ababcf"; <code>memcpy</code> on overlapping regions would be undefined. <code>strcmp</code> returns 0 for equal strings, so the comparison is 1. <code>strtok</code> writes a terminator over the first comma, so <code>t</code> itself now reads as just "a". Modifying <code>arr</code> is fine because it is a copy; the literal behind <code>lit</code> is left alone.</p>'),

    dict(kind='mc', title='strcmp In A Condition',
         q='With <code>a</code> and <code>b</code> both holding <code>"cat"</code>, what does this print?',
         code=r'''if (strcmp(a, b)) {
    puts("same");
} else {
    puts("different");
}''',
         options=['"same", because <code>strcmp</code> is true for equal strings',
                  '"different", because <code>strcmp</code> gives 0 for equal strings',
                  '"same", because it compares the two pointers, which are equal',
                  'Nothing; <code>strcmp</code> cannot be used as a condition'],
         ok=1,
         why='B: <code>strcmp</code> returns a negative value, 0 or a positive value, by the order of the strings, and 0 means equal. So <code>if (strcmp(a, b))</code> is true when the strings <em>differ</em>, the opposite of how it reads. Always compare explicitly: <code>strcmp(a, b) == 0</code>. <code>strcmp</code> compares contents, not addresses.'),

    dict(kind='mc', title='Writing Into A String Literal',
         q='What happens with this code?',
         code=r'''char *p = "hello";
p[0] = 'H';''',
         options=['p now points at "Hello", since the literal was changed',
                  'Undefined behavior; the literal is in read-only memory',
                  'A compile error, because a literal is always <code>const</code>',
                  'A private copy is made on the first write, so it works'],
         ok=1,
         why='B: <code>p</code> stores the address of the literal itself, which the compiler places in a read-only section, so the write is undefined and usually a crash. C (even C23) does not make literals <code>const</code>, so the code compiles. <code>char a[] = "hello";</code> makes a modifiable copy; declaring the pointer <code>const char *p</code> turns the mistake into a compile error.'),

    dict(kind='mc', title='memset On An int Array',
         q='After <code>int a[4]; memset(a, 1, sizeof a);</code>, what is <code>a[0]</code> with a 32-bit <code>int</code>?',
         options=['1, because every element is set to the value 1',
                  '0x01010101, because every byte is set to 1',
                  '4, because memset counts the elements it fills',
                  'Undefined, because memset may only fill char arrays'],
         ok=1,
         why='B: <code>memset</code> sets bytes, not elements. Each of the four bytes of every <code>int</code> becomes 1, so each element is 0x01010101 (16843009). That is why <code>memset</code> is useful for 0 and for single-byte values, but not for filling an <code>int</code> array with 1; use a loop for that. <code>memset</code> works on any object\'s bytes.'),

    dict(kind='output', title='Truncation Detected, And Searching',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <string.h>

static size_t my_strlen(const char *s)
{
    size_t n = 0;
    while (s[n] != '\0') {
        n++;
    }
    return n;
}

int main(void)
{
    char small[8];
    const char *word = "score";
    int needed = snprintf(small, sizeof small, "%s-%d", word, 1234);
    printf("%d \"%s\" %zu\n", needed, small, my_strlen(small));
    printf("%d %d\n", strcmp("abc", "abd") < 0, strcmp("b", "a") > 0);
    printf("%s\n", strchr("key=value", '=') + 1);
    printf("%s\n", strstr("the quick fox", "quick"));
    return 0;
}''',
         answer='<pre>10 "score-1" 7\n1 1\nvalue\nquick fox</pre><p><code>snprintf</code> writes at most <code>sizeof small</code> bytes including the terminator, so 7 characters fit, and it always terminates. Its return value is the length it <em>would</em> have written, 10, which is how truncation is detected: <code>needed &gt;= sizeof small</code>. <code>strcmp</code> orders by the first differing character, c before d and b after a. <code>strchr</code> returns a pointer to the <code>=</code>, so one past it is "value"; <code>strstr</code> returns a pointer into the original string, so printing it shows the rest of the string from "quick" on.</p>'),

    dict(kind='output', title='Counting Words With ctype',
         q='What does this program print?',
         code=r'''#include <stdio.h>
#include <ctype.h>
#include <stdbool.h>

int main(void)
{
    char text[] = "  r2 d2 and  c3po ";
    size_t words = 0, digits = 0;
    bool in_word = false;
    for (char *s = text; *s != '\0'; s++) {
        unsigned char c = (unsigned char)*s;
        if (isdigit(c)) {
            digits++;
        }
        if (isspace(c)) {
            in_word = false;
        } else if (!in_word) {
            in_word = true;
            words++;
        }
        *s = (char)toupper(c);
    }
    printf("%zu %zu [%s]\n", words, digits, text);
    return 0;
}''',
         answer='<pre>4 3 [  R2 D2 AND  C3PO ]</pre><p>A word starts whenever a non-space character follows a space (or the start), so repeated and trailing spaces do not create extra words: r2, d2, and, c3po. The digits are 2, 2 and 3. <code>toupper</code> changes letters only and returns everything else unchanged, so the spaces and digits stay where they were. The cast to <code>unsigned char</code> matters: the <code>&lt;ctype.h&gt;</code> functions are undefined for a negative <code>char</code>, which a byte above 127 becomes where <code>char</code> is signed.</p>'),

    dict(kind='classic', title='Eleven Bytes, And strlen In A Loop',
         q='Why must a buffer for ten characters be declared with 11 elements? And why is <code>for (size_t i = 0; i &lt; strlen(s); i++)</code> a performance bug? Rewrite the loop.',
         answer='<p>A C string records no length: its end is marked by a <code>\'\\0\'</code> byte, which occupies storage like any other character. <code>strlen</code> counts the characters before it, <code>sizeof</code> counts the whole array, and every buffer needs length + 1 bytes. Sizing for the length alone is not a wrong answer but a buffer overflow: the terminator is written one past the end.</p><p>For the same reason the length of a string is not stored anywhere, so <code>strlen</code> walks to the terminator on every call, which takes time proportional to the length. Calling it in the loop condition does that once per iteration, so a loop that should be O(n) becomes O(n²). Compute the length once, provided the string does not change inside the loop:</p><pre>size_t len = strlen(s);\nfor (size_t i = 0; i &lt; len; i++) {\n    /* ... */\n}</pre><p>Or test for the terminator directly: <code>for (size_t i = 0; s[i] != \'\\0\'; i++)</code>.</p>'),

    dict(kind='classic', title='memcpy Or memmove',
         q='Both <code>memcpy</code> and <code>memmove</code> copy n bytes. Why does the library have both, and what goes wrong with <code>memcpy(buf + 1, buf, 5)</code> on <code>char buf[] = "abcdef";</code>?',
         answer='<p><code>memcpy</code> promises that the source and destination do not overlap. That promise lets it copy in whatever order is fastest, several bytes at a time or even backwards. <code>memmove</code> makes no such assumption: it checks the direction and copies so that the result is as if the bytes went through a temporary buffer. It is marginally slower and always correct.</p><p>In <code>memcpy(buf + 1, buf, 5)</code> the regions overlap, so the behavior is undefined. A simple front-to-back copy would read <code>buf[1]</code> after already overwriting it with <code>a</code>, and the result could be <code>"aaaaaa"</code> or anything else, varying with the library and optimization level. <code>memmove(buf + 1, buf, 5)</code> gives the intended <code>"aabcde"</code>.</p><p>Use <code>memmove</code> whenever the regions can overlap, as when shifting elements within one array, and when in doubt. Neither function looks at terminators; both need an explicit byte count, and both work on any kind of array, not just characters.</p>'),

    dict(kind='classic', title='A Safe String Copy',
         q='Write <code>bool copy_into(char *dst, size_t dst_size, const char *src)</code> that copies <code>src</code> into <code>dst</code>, always leaves <code>dst</code> terminated, and returns <code>false</code> if the copy was truncated. Explain why <code>strcpy</code> and <code>strncpy</code> are not suitable.',
         answer='<pre>static bool copy_into(char *dst, size_t dst_size, const char *src)\n{\n    int needed = snprintf(dst, dst_size, "%s", src);\n    return needed &gt;= 0 &amp;&amp; (size_t)needed &lt; dst_size;\n}</pre><p><code>snprintf</code> writes at most <code>dst_size</code> bytes including the terminator and always terminates (for a non-zero size). It returns the number of characters it <em>would</em> have written, so a value of <code>dst_size</code> or more means the source did not fit. A negative value signals an encoding error. Callers pass <code>sizeof buf</code> for an array they own.</p><p><code>strcpy</code> has no bound at all: a long source overflows the buffer silently. <code>strncpy</code> looks bounded, but when the source fills the limit it writes no terminator, so the next <code>strlen</code> or <code>%s</code> runs off the end; it also pads short copies with zeros. It was designed for fixed-width records, not for safety. Ignoring truncation is a problem too: a cut-off filename or command is a security issue, which is why the function reports it.</p>'),
]
