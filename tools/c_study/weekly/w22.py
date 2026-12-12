# Study questions for "Programming with C", week 22.
# The first entries are copied unchanged from part2.py.

QUESTIONS = [
    dict(kind='mc', week=22, title='Default In Enum Switch',
         q='Why is it usually a mistake to add a <code>default</code> label to a <code>switch</code> over an enumeration type?',
         options=['The compiler no longer warns when a newly added enumerator has no case',
                  'A default label makes every switch slower because it adds a runtime check',
                  'The standard forbids a default label in a switch over an enumeration type',
                  'A default label would be taken even when a matching case label exists'],
         ok=0,
         why='A: with no <code>default</code>, <code>-Wswitch</code> lists every enumerator that has no case, so adding a value later points at every site to update. A default label silences that check. It is legal, it has no runtime cost worth mentioning, and it is only chosen when no case matches. Handle the out-of-range value after the switch instead.'),
    dict(kind='classic', week=22, title='Tagged Union Design',
         q='Why is a bare <code>union</code> almost always wrong in an interface, and how does a tagged union fix it? Sketch the declaration and say how a value is read safely.',
         answer='<p>A union stores its members in the same space, and nothing in it records which member was written last. Reading a different member gives an unspecified value, and every caller would have to track the live member by hand.</p><p>A tagged union pairs it with an enumeration inside a structure: <code>typedef struct { ValueKind kind; union { int as_int; double as_double; char as_text[24]; } data; } Value;</code>, where <code>ValueKind</code> is <code>VAL_INT</code>, <code>VAL_DOUBLE</code>, <code>VAL_TEXT</code>.</p><p>Every access goes through a <code>switch (v-&gt;kind)</code> that reads only the member named by the tag. Because the switch is over an enumeration without <code>default</code>, the compiler warns at each site when a new kind is added.</p>'),

    dict(kind='mc', title='Const And A Pointer Typedef',
         q='Given <code>typedef int *IntPtr;</code>, what is <code>p</code> in the declaration <code>const IntPtr p = &amp;x;</code>?',
         options=['A pointer to a const int, so <code>*p = 1</code> is rejected',
                  'A const pointer to int, so <code>p = &amp;y</code> is rejected',
                  'A const int that holds the address of <code>x</code> as a number',
                  'A pointer whose target and address are both const at once'],
         ok=1,
         why='B: a typedef is not a text substitution. <code>const</code> applies to the whole alias, and the alias is "pointer to int", so the pointer itself becomes read-only while <code>*p = 1</code> is still allowed. A is what most readers expect, which is exactly why hiding <code>*</code> behind a typedef is discouraged. Nothing makes the target const, so D is wrong too.'),

    dict(kind='mc', title='The Size Of A Union',
         q='What does the C standard let you rely on for <code>sizeof(union U)</code>, where <code>union U { int i; double d; char s[16]; };</code>?',
         options=['It equals the sum of the member sizes, as for a structure',
                  'It equals the size of the first member that was declared',
                  'It is at least the largest member, rounded up for alignment',
                  'It is always exactly 16, the size of the char array member'],
         ok=2,
         why='C: all members of a union start at offset 0 and share the same storage, so the union must be large enough for its largest member; the compiler may add padding at the end so that every member is correctly aligned in an array of unions. A describes a structure, and B and D confuse the union with one of its members. On a typical platform the answer is 16, but "at least" is what is guaranteed.'),

    dict(kind='mc', title='Equal Members, Unequal Bytes',
         q='Two variables of type <code>struct Wasteful { char a; double b; char c; }</code> have equal <code>a</code>, <code>b</code> and <code>c</code>, yet <code>memcmp(&amp;p1, &amp;p2, sizeof p1)</code> is not 0. Why?',
         options=['<code>memcmp</code> compares the padding bytes, whose contents are unspecified',
                  '<code>memcmp</code> cannot compare double values that it reads byte by byte',
                  'The two structures are at different addresses, and memcmp compares those',
                  'The char members are signed on one variable and unsigned on the other one'],
         ok=0,
         why='A: the compiler places unnamed padding after <code>a</code> and after <code>c</code> to align <code>b</code>, and nothing defines what those bytes hold, not even <code>= {0}</code>. <code>memcmp</code> compares every byte, padding included. Compare the members one by one instead. memcmp compares contents, not addresses, and the signedness of char is a property of the type, not of a variable.'),

    dict(kind='output', title='Enumerator Values',
         q='What does this program print?',
         code=r'''#include <stdio.h>

typedef enum { RED, GREEN, BLUE, COLOR_COUNT } Color;
typedef enum { A, B = 5, C, D = 2, E } Letter;
typedef enum {
    PERM_READ  = 1 << 0,
    PERM_WRITE = 1 << 1,
    PERM_EXEC  = 1 << 2
} Permission;

int main(void)
{
    printf("%d %d\n", BLUE, COLOR_COUNT);
    printf("%d %d %d %d %d\n", A, B, C, D, E);
    unsigned p = PERM_READ | PERM_EXEC;
    printf("%u %d\n", p, (p & PERM_WRITE) != 0);
    return 0;
}
''',
         answer='<pre>2 3\n0 5 6 2 3\n5 0\n</pre><p>Enumerators start at 0 and each one is one more than the previous, so <code>BLUE</code> is 2 and the last entry <code>COLOR_COUNT</code> counts the colors. An explicit value restarts the count: <code>C</code> follows <code>B = 5</code> and is 6, and <code>E</code> follows <code>D = 2</code> and is 3; values may repeat or go down. The flag enumerators are powers of two, so READ | EXEC is 1 + 4 = 5 and the WRITE bit is clear.</p>'),

    dict(kind='output', title='A Tagged Union Of Shapes',
         q='What does this program print?',
         code=r'''#include <stdio.h>

typedef enum { SQUARE, RECT, TRIANGLE } Kind;
typedef struct { Kind kind;
    union { double side; struct { double w, h; } r; } u; } Shape;

static double area(const Shape *s)
{
    switch (s->kind) {
    case SQUARE:   return s->u.side * s->u.side;
    case RECT:     return s->u.r.w * s->u.r.h;
    case TRIANGLE: return 0.5 * s->u.r.w * s->u.r.h;
    }
    return -1.0;
}

int main(void)
{
    Shape s[3] = { [0].kind = SQUARE, [0].u.side = 3.0,
        [1].kind = RECT, [1].u.r.w = 2.0, [1].u.r.h = 4.5,
        [2].kind = TRIANGLE, [2].u.r.w = 6.0, [2].u.r.h = 5.0 };
    for (int i = 0; i < 3; i++)
        printf("%d: %.1f\n", (int)s[i].kind, area(&s[i]));
    return 0;
}
''',
         answer='<pre>0: 9.0\n1: 9.0\n2: 15.0\n</pre><p>Each element stores one shape, and the tag says which union member is live. <code>area</code> reads only the member named by the tag: 3 × 3 = 9, 2 × 4.5 = 9 and 0.5 × 6 × 5 = 15. The switch has no <code>default</code>, so adding a fourth kind would make the compiler warn here. The final <code>return -1.0</code> is reached only for an out-of-range tag.</p>'),

    dict(kind='output', title='Union Versus Structure Size',
         q='What does this program print? (All members are <code>char</code> arrays, so no padding is needed.)',
         code=r'''#include <stdio.h>
#include <string.h>
#include <stddef.h>

union U  { char small[3]; char big[7]; };
struct S { char small[3]; char big[7]; };

int main(void)
{
    union U u;
    struct S s;

    printf("%zu %zu %zu\n", sizeof u, sizeof s,
           offsetof(struct S, big));
    strcpy(u.big, "abcdef");
    printf("%.3s\n", u.small);
    strcpy(s.big, "abcdef");
    memcpy(s.small, "xyz", 3);
    printf("%.3s %s\n", s.small, s.big);
    return 0;
}
''',
         answer='<pre>7 10 3\nabc\nxyz abcdef\n</pre><p>A union is as large as its largest member, 7 bytes, because both arrays start at offset 0. A structure places its members one after the other: 3 + 7 = 10, with <code>big</code> at offset 3. Writing <code>u.big</code> therefore also changes the bytes seen through <code>u.small</code>, which now shows "abc". In the structure the two members are separate, so writing one leaves the other alone.</p>'),

    dict(kind='classic', title='Reorder To Remove Padding',
         q='On a typical 64-bit platform (<code>double</code> aligned to 8, <code>int</code> to 4), <code>struct Rec { char tag; double value; char flag; int id; };</code> takes 24 bytes. Give the offset of each member, reorder the members to save space, and give the new size.',
         answer='<p>As declared: <code>tag</code> at 0, then 7 bytes of padding so that <code>value</code> sits at 8; <code>flag</code> at 16, 3 bytes of padding, <code>id</code> at 20, total 24. The members themselves need only 1 + 8 + 1 + 4 = 14 bytes.</p><p>Declare them from largest to smallest: <code>struct Rec { double value; int id; char tag; char flag; };</code>. Now <code>value</code> is at 0, <code>id</code> at 8, <code>tag</code> at 12, <code>flag</code> at 13, and 2 bytes of tail padding make the size 16, a multiple of 8, so arrays stay aligned.</p><p>Eight bytes per record is eight megabytes in an array of a million. Verify with <code>sizeof</code> and <code>offsetof</code> rather than computing by hand, because the exact numbers depend on the platform.</p>'),

    dict(kind='classic', title='An Enum Is Not A Closed Set',
         q='A program reads a state number from a file and stores it in a <code>State</code> variable (<code>STATE_IDLE</code> … <code>STATE_STOPPED</code>, values 0 to 3). Why is the <code>-Wswitch</code> warning not enough protection here? Write a function <code>bool state_from_int(int v, State *out)</code> that closes the gap.',
         code=r'''typedef enum {
    STATE_IDLE, STATE_RUNNING, STATE_PAUSED, STATE_STOPPED
} State;''',
         answer='<p>An enumeration type is just an integer type chosen by the implementation, so a variable of that type can hold any value of it: <code>(State)99</code> compiles. The warning checks that every named enumerator has a case; it says nothing about values that arrive from outside. A switch over 99 matches no case and falls through to whatever follows.</p><pre>bool state_from_int(int v, State *out)\n{\n    if (v &lt; STATE_IDLE || v &gt; STATE_STOPPED) {\n        return false;\n    }\n    *out = (State)v;\n    return true;\n}</pre><p>Validate at the boundary, where the number enters the program; inside, every switch can then omit <code>default</code> and keep the compiler check. The test relies on the values being consecutive; if they are not, check each value explicitly.</p>'),
]
