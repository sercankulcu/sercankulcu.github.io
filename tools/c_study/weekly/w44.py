# Week 44 study questions: Collaborative Development and Code Review.

QUESTIONS = [
    dict(kind='output', week=44, title='The Inverted strcmp',
         q='A reviewer compared a buggy condition with the intended one. What does this program print?',
         code='''#include <stdio.h>
#include <string.h>

int main(void)
{
    const char *keys[] = { "timeout", "name", "retries" };
    for (int i = 0; i < 3; i++) {
        int buggy = strcmp(keys[i], "timeout") ? 1 : 0;
        int fixed = strcmp(keys[i], "timeout") == 0 ? 1 : 0;
        printf("%-8s buggy=%d fixed=%d\\n", keys[i], buggy, fixed);
    }
    return 0;
}''',
         answer='<pre>timeout  buggy=0 fixed=1\nname     buggy=1 fixed=0\nretries  buggy=1 fixed=0</pre><p><code>strcmp</code> returns 0 when the strings are equal, so the bare condition is true for every key except "timeout". In the reviewed patch this made every other key set the timeout. The compiler cannot warn about it.</p>'),

    dict(kind='classic', week=44, title='Reviewing Only The Green Lines',
         q='A pull request is mostly additions, but it also deletes one line, <code>if (len &gt;= sizeof buf) return -1;</code>, as a "cleanup". Why is it risky to review only the added lines of a C diff? Name three checks from a memory-safety review list and the defect each one catches.',
         answer='<p>Removing code can introduce a defect just as adding code can, and the eye is drawn to additions. A deleted bounds check, <code>free</code> or NULL guard leaves no trace in the added half, so it is visible only in the removed lines. Read the red half as carefully as the green, and run <code>git log -S</code> on the deleted guard to see which bug it fixed.</p><p>Three checks from the list: (1) every allocation is checked for NULL, which catches a null dereference on failure; (2) every buffer write is bounded and has room for the terminator, which catches stack and heap overflows from <code>strcpy</code> or an unbounded <code>%s</code>; (3) every path, including early returns, frees what it allocated, which catches leaks and, with a cleanup label, double frees.</p>'),

    dict(kind='mc', week=44, title='Merge Or Rebase',
         q='Which rule for choosing between <code>git merge</code> and <code>git rebase</code> does this week recommend?',
         options=[
             'Rebase every branch before merging, so history is always linear.',
             'Merge only your own unpushed work; rebase what is already shared.',
             'Rebase only your own unpushed work; merge what others have pulled.',
             'Never rebase, because rebasing loses the commits that it replays.',
         ], ok=2,
         why='C: rebase replays commits and gives them new identities. On your own unpushed branch that only tidies history, but on a branch someone has pulled it rewrites history they already have, and their next pull brings duplicates or conflicts. Rebase does not lose commits, and C has it backwards.'),

    dict(kind='mc', week=44, title='A realloc On The Checklist',
         q='A patch grows a buffer as shown. The review checklist flags the first line. What is the defect?',
         code='buf = realloc(buf, new_size);\nif (buf == NULL) return -1;',
         options=[
             'realloc may move the block, so the old buf must be freed first.',
             'On failure the old block stays allocated, but its only pointer is lost.',
             'realloc never fails when the new size is larger than the old one.',
             'The new size must be a multiple of the old size, or realloc fails.',
         ], ok=1,
         why='B: when <code>realloc</code> fails it returns NULL and leaves the original block untouched. Assigning straight to <code>buf</code> overwrites the only pointer to it, so the block leaks and the data is gone. Assign to a temporary, check it, then replace <code>buf</code>. Freeing the old block yourself would be a double free when realloc succeeds.'),

    dict(kind='mc', week=44, title='The Next Version Number',
         q='A library is at version 2.3.1. The next release adds a new function <code>config_reload()</code> and fixes a memory leak; no existing function, type or struct changes. What should the new version be under semantic versioning?',
         options=[
             '2.3.2, because nothing that already existed was changed.',
             '2.4.0, because new backwards-compatible functionality was added.',
             '3.0.0, because adding a function changes the library interface.',
             '2.4.1, because there is both a new feature and a bug fix.',
         ], ok=1,
         why='B: new functionality that keeps existing users working is a MINOR bump, and the PATCH number resets to 0. The bug fix rides along. PATCH alone would hide the new function from users checking versions, and MAJOR is for changes that force consumers to change their code or break already-built programs.'),

    dict(kind='mc', week=44, title='Labelling Two Findings',
         q='Reviewing a patch, you find that <code>buf</code> leaks on one error path, and that a new variable uses camelCase in a file that uses snake_case. How should the two comments be labelled?',
         options=[
             'nit for both, since neither of them crashes the program at once.',
             'suggestion for the leak and blocking for the naming style.',
             'question for both, so that the author decides which one matters.',
             'blocking for the leak and nit for the naming style.',
         ], ok=3,
         why='D: a leak is a defect and must change before merge; a style mismatch is minor and the author may ignore it if they disagree. Without labels the two comments look identical and the author has to guess which one blocks the merge. A question is for something you do not understand, not for a defect you have found.'),

    dict(kind='output', week=44, title='What sscanf Returns',
         q='The revised <code>config_reload</code> checks that <code>sscanf(line, "%31s = %63s", ...)</code> returns 2 and skips the line otherwise. What does this program print?',
         code=r'''#include <stdio.h>

int main(void)
{
    const char *lines[] = { "timeout = 30", "name=server",
                            "# comment", "", "retries = 3 x" };
    for (int i = 0; i < 5; i++) {
        char key[32] = "-", value[64] = "-";
        int r = sscanf(lines[i], "%31s = %63s", key, value);
        printf("%d key=%s value=%s\n", r, key, value);
    }
    return 0;
}''',
         answer='<pre>2 key=timeout value=30\n1 key=name=server value=-\n1 key=# value=-\n-1 key=- value=-\n2 key=retries value=3</pre><p><code>%s</code> stops only at white space, so <code>name=server</code> becomes one key and the <code>=</code> in the format finds nothing to match. <code>#</code> is read as a key and then <code>c</code> does not match <code>=</code>. An empty line ends the input before the first conversion, so the result is EOF (-1). Extra text after the value is simply not read. Only the return value tells these cases apart, which is why the original patch, which ignored it, used uninitialized buffers.</p>'),

    dict(kind='output', week=44, title='One Cleanup Label',
         q='This function follows the single-exit pattern of the revised <code>config_reload</code>. <code>fail_at</code> simulates a failure after the first or the second step. What does the program print?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static int load(int fail_at)
{
    int status = -1;
    char *a = NULL, *b = NULL;
    a = malloc(16);
    if (a == NULL || fail_at == 1) goto cleanup;
    b = malloc(16);
    if (b == NULL || fail_at == 2) goto cleanup;
    status = 0;
cleanup:
    printf("fail_at=%d a=%s b=%s status=%d\n", fail_at,
           a ? "set" : "NULL", b ? "set" : "NULL", status);
    free(b);
    free(a);
    return status;
}

int main(void)
{
    for (int f = 0; f <= 2; f++) load(f);
    return 0;
}''',
         answer='<pre>fail_at=0 a=set b=set status=0\nfail_at=1 a=set b=NULL status=-1\nfail_at=2 a=set b=set status=-1</pre><p>Every pointer starts as NULL and every exit goes through the same label, so whatever was allocated is released on every path. A pointer that was never allocated is still NULL, and <code>free(NULL)</code> does nothing. Adding a new failure check later cannot forget a <code>free</code>, which is the leak the review found in the original patch.</p>'),

    dict(kind='classic', week=44, title='Review This Function',
         q='Review the function below against the memory-safety checklist. Write each finding as a labelled review comment that names the line, the consequence and a fix.',
         code=r'''/* Join two strings. */
char *join(const char *a, const char *b)
{
    char *out = malloc(strlen(a) + strlen(b));
    strcpy(out, a);
    strcat(out, b);
    return out;
}''',
         answer='<p><b>blocking</b>, line 4: the allocation has no room for the terminator. <code>strcat</code> writes <code>strlen(a) + strlen(b) + 1</code> bytes, one past the end of the block: a heap overflow. Allocate <code>len_a + len_b + 1</code>.</p><p><b>blocking</b>, line 4: <code>malloc</code> is not checked. On failure <code>strcpy</code> writes through NULL. Return NULL to the caller instead.</p><p><b>suggestion</b>, lines 5 and 6: with the size fixed, <code>strcpy</code> and <code>strcat</code> are safe here, but the checklist flags them and <code>strcat</code> rescans <code>out</code>. Two <code>memcpy</code> calls with the lengths already computed are both clearly bounded and faster.</p><p><b>nit</b>, line 1: the comment says what the function does; the interesting part is ownership. State that the caller must <code>free</code> the result and that NULL means out of memory.</p>'),

    dict(kind='classic', week=44, title='A Description The Reviewer Can Use',
         q='A pull request has a title, a description and a diff. What four parts should the description of a C bug fix contain, and why do reviewers value the Risk part most? Why should the whole request stay under about 400 lines?',
         answer='<p><b>What</b>: the defect and its consequence (the old config was freed before the new one was validated, so a malformed file left a dangling pointer). <b>Why this fix</b>: the approach and the alternative you rejected, with the reason. <b>Testing</b>: the new regression test and the suite you ran, for example under ASan and UBSan. <b>Risk</b>: what this change does not fix and why, such as a race that already existed and has its own issue.</p><p>The Risk part saves the reviewer from spending the review rediscovering a known limitation, and it shows that the author has thought about the edges. It is also the part authors most often leave out.</p><p>Size matters because a reviewer can hold a few hundred lines in mind and check them against a list. A 2000-line request is approved without being read. One logical change per request also keeps the change easy to revert and to backport.</p>'),
]
