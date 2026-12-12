QUESTIONS = [
    dict(kind='mc', week=9, title='Which If Owns The Else',
         q='What does this program fragment print?',
         code=r'''int a = 1, b = 0;
if (a > 0)
    if (b > 0)
        puts("both");
else
    puts("else");''',
         options=['Nothing, because the outer condition is true and the else is its own',
                  'both, because the inner condition is tested first of all',
                  'else, because it pairs with the nearest <code>if</code>, which tests <code>b</code>',
                  'Nothing; the code is rejected, because the else is indented wrongly'],
         ok=2,
         why='C: an <code>else</code> attaches to the nearest unmatched <code>if</code>, whatever the indentation suggests. Here that is <code>if (b &gt; 0)</code>, which is false, so "else" is printed. Braces around the inner <code>if</code> remove the ambiguity.'),

    dict(kind='output', week=9, title='Switch Without A Break',
         q='What does this program print?',
         code=r'''#include <stdio.h>

static void classify(char grade)
{
    switch (grade) {
    case 'A':
        puts("excellent");
    case 'B':
        puts("good");
        break;
    case 'C':
    case 'D':
        puts("pass");
        break;
    default:
        puts("other");
    }
}

int main(void)
{
    classify('A');
    classify('D');
    classify('B');
    classify('x');
    return 0;
}''',
         answer='<pre>excellent\ngood\npass\ngood\nother</pre><p>A <code>case</code> label is only a jump target. <code>classify(\'A\')</code> enters at <code>case \'A\'</code>, prints "excellent", has no <code>break</code>, and falls through into <code>case \'B\'</code>, printing "good" before the <code>break</code>. <code>\'D\'</code> shares its action with <code>\'C\'</code> through grouped labels, <code>\'B\'</code> prints only "good", and anything else reaches <code>default</code>.</p>'),

    dict(kind='mc', title='Which Condition Is False',
         q='C has no boolean requirement for conditions. Which of these <code>if</code> statements does <em>not</em> run its body?',
         options=['<code>if (-1) { ... }</code>',
                  '<code>if (\'0\') { ... }</code>',
                  '<code>if (!5) { ... }</code>',
                  '<code>if (0.001) { ... }</code>'],
         ok=2,
         why='C: zero is false and every other value is true. <code>!5</code> is 0, so that body is skipped. -1 is non-zero, so it is true even though it is negative. <code>\'0\'</code> is the character code 48, not the number zero, so it is true. 0.001 is not exactly zero, so it is true as well; testing a <code>double</code> this way asks whether it is exactly zero.'),

    dict(kind='mc', title='The Stray Semicolon',
         q='What does this fragment print?',
         code=r'''int x = -5;
if (x > 0);
{
    puts("positive");
}
puts("done");''',
         options=['Only "done", because the condition <code>x &gt; 0</code> is false',
                  '"positive" and then "done", because the block always runs',
                  'Nothing; an <code>if</code> followed by a semicolon is rejected',
                  'Only "positive", because the block replaces the next line'],
         ok=1,
         why='B: the semicolon is an empty statement, and it is the whole body of the <code>if</code>. The block that follows is an ordinary block, executed unconditionally, so "positive" is printed for a negative number. The code is legal; <code>-Wextra</code> reports "suggest braces around empty body", which is one reason that flag is not optional.'),

    dict(kind='mc', title='What A switch Accepts',
         q='Which of these is allowed in a C <code>switch</code>?',
         options=['<code>switch (price)</code> where <code>price</code> is a <code>double</code> value',
                  '<code>case limit:</code> where <code>limit</code> is an <code>int</code> variable',
                  '<code>case "yes":</code> inside a <code>switch</code> on a string value',
                  '<code>case \'a\': case \'e\':</code> with one shared body'],
         ok=3,
         why='D: grouped labels are ordinary, deliberate fall-through: execution enters at either label and runs the shared statements. The controlling expression must have an integer type (<code>int</code>, <code>char</code>, an enumeration), so a <code>double</code> or a string is rejected, and every <code>case</code> label must be a constant expression known at compile time, so a variable is rejected too. Strings are compared with <code>strcmp</code> in an <code>if</code> chain.'),

    dict(kind='output', title='The Same Chain In Two Orders',
         q='Both chains are meant to classify a temperature as hot (above 30), mild (above 10) or cold. What does the program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int temps[] = { 35, 20, 5 };
    for (int i = 0; i < 3; i++) {
        int t = temps[i];
        const char *a = "cold", *b = "cold";
        if (t > 10) {
            a = "mild";
        } else if (t > 30) {
            a = "hot";
        }
        if (t > 30) {
            b = "hot";
        } else if (t > 10) {
            b = "mild";
        }
        printf("%d %s %s\n", t, a, b);
    }
    return 0;
}''',
         answer='<pre>35 mild hot\n20 mild mild\n5 cold cold</pre><p>An <code>else if</code> chain tests its conditions in order and runs at most one branch. In the first chain <code>t &gt; 10</code> is tested first, so 35 is caught as "mild" and the "hot" branch can never run: any value above 30 is also above 10. The second chain tests the most specific condition first, so each later test can assume the earlier ones failed. The compiler gives no warning for the wrong order; only a test at the boundary values finds it.</p>'),

    dict(kind='output', title='Truth Values And The Conditional Operator',
         q='What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    int count = 0, status = 3;
    if (count) {
        puts("A");
    }
    if (!count) {
        puts("B");
    }
    if (-1) {
        puts("C");
    }
    if ((status = 0)) {
        puts("D");
    }
    printf("status=%d\n", status);
    for (int n = 1; n <= 2; n++) {
        printf("%d item%s\n", n, (n == 1) ? "" : "s");
    }
    int a = 4, b = 9;
    printf("%d\n", a > b ? a : b);
    return 0;
}''',
         answer='<pre>B\nC\nstatus=0\n1 item\n2 items\n9</pre><p><code>if (count)</code> means <code>if (count != 0)</code>, so A is skipped and B runs. -1 is non-zero, so C runs. <code>(status = 0)</code> is an assignment, not a comparison: it stores 0 and the condition is the stored value, 0, so D never runs and the old status is destroyed. (The extra parentheses tell the compiler the assignment is deliberate; without them <code>-Wall</code> warns.) The conditional operator is an expression, so it can sit inside a function call: it picks the empty suffix for one item and "s" otherwise, and <code>a &gt; b ? a : b</code> gives the larger value.</p>'),

    dict(kind='classic', title='Omitted Braces',
         q='Find the bug in this fragment, explain why the compiler accepts it, and state the rule that prevents this and two other classic conditional traps.',
         code=r'''if (error)
    log_error();
    return -1;''',
         answer='<p>Indentation is not syntax in C. Without braces the body of the <code>if</code> is exactly one statement, <code>log_error();</code>. The <code>return -1;</code> is the next statement after the <code>if</code> and runs every time, so the function fails even when there is no error. The code is perfectly legal, so the compiler has nothing to reject (GCC\'s <code>-Wmisleading-indentation</code> may notice the layout). This is the shape of Apple\'s "goto fail" bug.</p><p>The rule is to use braces on every <code>if</code>, <code>else</code> and loop body, even for a single statement:</p><pre>if (error) {\n    log_error();\n    return -1;\n}</pre><p>It also removes the dangling else (with braces it is always clear which <code>if</code> an <code>else</code> belongs to) and makes the stray semicolon after <code>if (x &gt; 0);</code> stand out. MISRA C and the CERT C rules require braces for this reason, and clang-format can enforce it.</p>'),

    dict(kind='classic', title='switch Or if?',
         q='The week\'s grade program uses an <code>if</code> chain for <code>grade_from_score</code> (score to letter) and a <code>switch</code> for <code>describe</code> (letter to "excellent", "good", ...). Explain why each construct fits its job, and name the safety check a <code>switch</code> on an enumeration offers that an <code>if</code> chain does not.',
         answer='<p><code>grade_from_score</code> tests ranges: <code>score &gt;= 90</code>, <code>score &gt;= 80</code>, and so on. A <code>switch</code> can only compare one integer value against constant labels, so it would need a separate label for every possible score. The chain also relies on order: each test is written assuming the earlier ones failed, which is why <code>score &gt;= 80</code> needs no upper bound.</p><p><code>describe</code> maps a small, closed set of discrete values to results, each branch doing the same kind of thing with a different constant. That is the shape <code>switch</code> was designed for; as an <code>if</code> chain it would repeat <code>grade ==</code> five times.</p><p>When a <code>switch</code> works on an enumeration and has no <code>default</code>, <code>-Wswitch</code> (part of <code>-Wall</code>) warns about every enumerator that has no <code>case</code>. Adding a new value to the enum later makes the compiler point at every <code>switch</code> that must be updated. An <code>if</code> chain offers no such check. The jump-table speed argument is rarely decisive; choose on clarity.</p>'),

    dict(kind='classic', title='Declarations And Fall-Through In A switch',
         q='This <code>switch</code> fails to compile under <code>-std=c17</code>, and one of its cases has a second problem that compiles silently. Find both and fix them.',
         code=r'''switch (n) {
case 1:
    int x = 5;
    printf("%d\n", x);
    break;
case 2:
    bonus += 10;
case 3:
    passed = true;
    break;
}''',
         answer='<p>Before C23 a label must be followed by a statement, and a declaration is not a statement, so <code>case 1: int x = 5;</code> is an error. Wrap the case body in braces, which also limits the scope of <code>x</code> to that case.</p><p><code>case 2</code> has no <code>break</code>, so it falls through into <code>case 3</code> and also sets <code>passed</code>. A <code>case</code> label is only a jump target, so execution continues until a <code>break</code> or the closing brace. If that is a mistake, add <code>break;</code>. If it is deliberate, say so, so readers and <code>-Wimplicit-fallthrough</code> know: <code>[[fallthrough]];</code> in C23, or a <code>/* fall through */</code> comment, which GCC also recognizes.</p><pre>switch (n) {\ncase 1: {\n    int x = 5;\n    printf("%d\\n", x);\n    break;\n}\ncase 2:\n    bonus += 10;\n    /* fall through */\ncase 3:\n    passed = true;\n    break;\n}</pre>'),
]
