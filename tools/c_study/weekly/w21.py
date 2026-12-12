# Programming with C, week 21 study questions (English).
# The first 1 come unchanged from part2.py.

QUESTIONS = [
    dict(kind='output', week=21, title='Structure Copy Versus Pointer',
         q='What does this program print?',
         code='''#include <stdio.h>

typedef struct {
    int x;
    int y;
} Point;

static void move_by_value(Point p)
{
    p.x += 10;
}

static void move_by_pointer(Point *p)
{
    p->x += 10;
}

int main(void)
{
    Point a = { .x = 1, .y = 2 };
    Point b = a;

    move_by_value(a);
    printf("%d %d\\n", a.x, a.y);
    move_by_pointer(&a);
    b.y = 9;
    printf("%d %d %d %d\\n", a.x, a.y, b.x, b.y);
    return 0;
}
''',
         answer='<pre>1 2\n11 2 1 9\n</pre><p>Passing a structure by value copies every member, so <code>move_by_value</code> changes only its own copy. <code>move_by_pointer</code> modifies the caller\'s structure. The assignment <code>Point b = a;</code> makes an independent copy, so changing <code>b.y</code> leaves <code>a</code> alone.</p>'),

    dict(kind='mc', title='Dot Or Arrow',
         q='Given <code>Rect r;</code> whose member <code>top_left</code> is a <code>Point</code>, and <code>Rect *rp = &amp;r;</code>, which expression names the x coordinate of the top-left corner?',
         options=['<code>rp-&gt;top_left.x</code>',
                  '<code>rp.top_left-&gt;x</code>',
                  '<code>*rp.top_left.x</code>',
                  '<code>rp-&gt;top_left-&gt;x</code>'],
         ok=0,
         why='A: <code>rp</code> is a pointer, so the first step uses the arrow; <code>top_left</code> is a structure object, not a pointer, so the next step uses the dot. B has the two operators the wrong way round, D uses an arrow on an object, and C parses as <code>*(rp.top_left.x)</code> because <code>.</code> binds tighter than <code>*</code>; it would need <code>(*rp).top_left.x</code>.'),

    dict(kind='mc', title='Members Left Out Of The Initializer',
         q='<code>typedef struct { int x, y, z; } P3;</code> is initialized with <code>P3 p = { .z = 5, .x = 1 };</code>. What is <code>p.y</code>?',
         options=['0, since members not named in an initializer are zeroed',
                  'Indeterminate, since y was never given a value at all',
                  '5, since the positional order continues after .z = 5',
                  '1, since the last value given is copied to the rest'],
         ok=0,
         why='A: once an object has an initializer, every member that is not mentioned is initialized to zero, even for a local variable. The order of the designators does not matter, which is exactly why designated initializers survive a reordering of the members. Without any initializer at all, a local <code>P3</code> would indeed hold garbage.'),

    dict(kind='mc', title='Why memcmp Misleads',
         q='Two structures have identical values in every member, yet <code>memcmp(&amp;a, &amp;b, sizeof a)</code> reports that they differ. What is the explanation?',
         options=['memcmp also compares padding bytes, whose contents are unspecified',
                  'memcmp compares the addresses of the two structures, not contents',
                  'memcmp stops at the first zero byte, as strcmp does with strings',
                  'memcmp reads the members in reverse order on little-endian CPUs'],
         ok=0,
         why='A: the compiler may insert padding between members for alignment, and those bytes hold whatever was in memory before; <code>memcmp</code> compares every byte, padding included. Write a function that compares the members that matter. <code>memcmp</code> does compare contents (not B), does not stop at zero bytes (not C), and byte order does not change whether two identical values compare equal (not D).'),

    dict(kind='mc', title='A Structure That Contains Itself',
         q='Why is <code>struct Node { int value; struct Node next; };</code> rejected, while <code>struct Node *next;</code> is accepted?',
         options=['A Node containing a Node would need infinite size; a pointer has a fixed size',
                  'A member may not have the same type name as the structure that contains it',
                  'Structures cannot contain other structures, only scalars and pointers',
                  'The tag Node is not declared yet, and the pointer form declares it first'],
         ok=0,
         why='A: the size of a structure includes the size of every member, so a Node that contains a whole Node would contain another, and so on without end. A pointer has the same known size whatever it points to, so the type is complete. Structures can contain other structures (C is false), and inside its own definition <code>struct Node</code> is already declared as an incomplete type, which is enough for a pointer.'),

    dict(kind='output', title='An Array Of Structures',
         q='What does this program print?',
         code=r'''#include <stdio.h>

typedef struct {
    char name[8];
    int score;
} Student;

int main(void)
{
    Student s[3] = {
        { .name = "Ada", .score = 95 },
        { .name = "Ken", .score = 91 },
        { .score = 70 },
    };
    Student best = s[0];
    for (int i = 1; i < 3; i++)
        if (s[i].score > best.score)
            best = s[i];
    s[0].name[0] = 'E';
    printf("%s %d [%s]\n", best.name, best.score, s[2].name);
    printf("%s %zu\n", s[0].name, sizeof s / sizeof s[0]);
    return 0;
}
''',
         answer='<pre>Ada 95 []\nEda 3\n</pre><p>Nobody beats 95, so <code>best</code> remains a copy of <code>s[0]</code>. Because <code>name</code> is an array inside the structure, assignment copies the text too, and changing <code>s[0].name</code> afterwards does not affect <code>best</code>. The third element names only <code>score</code>, so its <code>name</code> is all zero bytes: the empty string. The array holds three structures.</p>'),

    dict(kind='output', title='Linking Nodes On The Stack',
         q='What does this program print?',
         code=r'''#include <stdio.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

int main(void)
{
    Node c = { .value = 3, .next = NULL };
    Node b = { .value = 2, .next = &c };
    Node a = { .value = 1, .next = &b };
    int sum = 0;
    for (const Node *n = &a; n != NULL; n = n->next) {
        printf("%d ", n->value);
        sum += n->value;
    }
    printf("| %d\n", sum);
    a.next = &c;
    b.value = 99;
    for (const Node *n = &a; n != NULL; n = n->next)
        printf("%d ", n->value);
    printf("| %d\n", a.next->value);
    return 0;
}
''',
         answer='<pre>1 2 3 | 6\n1 3 | 3\n</pre><p>The loop is the standard list traversal: start at the first node and follow <code>next</code> until it is NULL. Pointing <code>a.next</code> at <code>c</code> unlinks <code>b</code> from the chain, so changing its value has no visible effect on the second walk. The tag <code>struct Node</code> is required inside the definition because the typedef name does not exist yet.</p>'),

    dict(kind='classic', title='Comparing Two Structures',
         q='Write <code>bool point_equal(const Point *a, const Point *b)</code> for <code>typedef struct { int x; int y; } Point;</code>, and explain why neither <code>*a == *b</code> nor <code>memcmp</code> is a good alternative.',
         answer='<pre>bool point_equal(const Point *a, const Point *b)\n{\n    return a-&gt;x == b-&gt;x &amp;&amp; a-&gt;y == b-&gt;y;\n}</pre><p><code>*a == *b</code> does not compile: C defines assignment for structures, but not comparison. <code>memcmp(a, b, sizeof *a)</code> compiles, but it compares every byte, including any padding the compiler inserts for alignment, whose contents are unspecified; two structures with equal members can then compare unequal. (<code>Point</code> happens to have no padding, but the function must not depend on that, and a member added later could introduce some.)</p><p>The explicit function also lets you decide what equal means, for example comparing a name with <code>strcmp</code> or ignoring a cached field. The parameters are <code>const</code> pointers because the function only reads.</p>'),

    dict(kind='classic', title='By Value Or By Pointer',
         q='<code>Student</code> has a 32-character name and two <code>int</code> members. Write prototypes for <code>student_print</code>, which only reads, and <code>student_add_attempt</code>, which changes the record, and justify each. When would passing by value be the better choice?',
         answer='<pre>void student_print(const Student *s);\nvoid student_add_attempt(Student *s, int score);</pre><p><code>student_print</code> takes a <code>const</code> pointer: no 40-byte copy is made on every call, and the <code>const</code> states (and the compiler enforces) that the record is not modified. <code>student_add_attempt</code> must change the caller\'s record, so it needs a non-const pointer; a copy would be modified and then discarded.</p><p>Passing by value is the better choice for small structures of two or three scalars that the function only reads, such as <code>int manhattan(Point a, Point b)</code>, and for returning a freshly built value, such as <code>Point point_make(int x, int y)</code>: the copy is cheap and there is no lifetime question.</p>'),

    dict(kind='classic', title='Find The Bug: *p.x',
         q='This function does not compile. Explain the compiler\'s reading of the expression and give the idiomatic fix.',
         code=r'''void reset(Point *p)
{
    *p.x = 0;
    *p.y = 0;
}''',
         answer='<p>The member operator <code>.</code> binds more tightly than the unary <code>*</code>, so <code>*p.x</code> means <code>*(p.x)</code>: it applies <code>.</code> to <code>p</code>, which is a pointer, not a structure, and the compiler rejects it (GCC suggests using <code>-&gt;</code>).</p><p>The correct spelling is <code>(*p).x</code>, and the arrow exists so that nobody has to write that:</p><pre>void reset(Point *p)\n{\n    p-&gt;x = 0;\n    p-&gt;y = 0;\n}</pre><p>The rule is mechanical: dot for a structure object, arrow for a pointer to one. A whole-structure alternative is <code>*p = (Point){ 0 };</code>, which zeroes every member at once.</p>'),
]
