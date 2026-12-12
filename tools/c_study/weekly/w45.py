# Week 45 study questions: Packaging and Distributing C Libraries.

QUESTIONS = [
    dict(kind='mc', week=45, title='A Silent ABI Break',
         q='A shared library <code>libfoo.so.2</code> ships a public header. Which change to that header keeps every existing program compiling but still breaks the ABI of programs that are already built?',
         options=[
             'Declaring one additional function at the end of the header.',
             'Renaming an exported function and updating the header to match.',
             'Inserting a member in the middle of a struct defined in the header.',
             'Adding a new parameter to an existing exported function in the header.',
         ], ok=2,
         why='C: callers compiled against the old header use the old size and offsets of the visible struct, so a new member makes them read and write the wrong bytes while their source still compiles. A new function is safe, and a rename or a new parameter breaks the API too, so the compiler reports it.'),

    dict(kind='mc', week=45, title='The Name The Loader Looks For',
         q='The library is installed as <code>libintarray.so</code>, <code>libintarray.so.2</code> and <code>libintarray.so.2.3.0</code>. When an already-built program starts, which name does the dynamic loader look up?',
         options=[
             'libintarray.so, the name that the -lintarray flag resolves to',
             'libintarray.so.2, the soname recorded inside the program',
             'libintarray.so.2.3.0, the real file with the full version',
             'libintarray.a, the archive the program was originally linked with',
         ], ok=1,
         why='B: the linker copies the library\'s soname, set with <code>-Wl,-soname</code>, into every program it links, and the loader searches for exactly that name. Because it holds only the major version, 2.4.0 replaces 2.3.0 for existing programs while 3.0.0 installs alongside. The unversioned name is used only at build time.'),

    dict(kind='mc', week=45, title='A Change That Keeps The ABI',
         q='Which of these changes to a released shared library keeps both the API and the ABI compatible?',
         options=[
             'Inserting a new enumerator in the middle of a public enum.',
             'Reordering two members of a struct defined in the header.',
             'Changing an exported function\'s parameter from int to long.',
             'Adding a member to a struct that the header keeps opaque.',
         ], ok=3,
         why='D: callers of an opaque type never see its definition, so they never allocate it or compute a member offset; only the library\'s own, recompiled code does. The other three compile unchanged (or nearly) but break built programs: the enumerators after the insertion change value, the members move, and the argument is passed in a different size.'),

    dict(kind='mc', week=45, title='An Exported Helper',
         q='Before adding <code>-fvisibility=hidden</code>, <code>nm -D --defined-only</code> lists an internal helper <code>grow_storage</code> among the library\'s symbols. Why is that a problem?',
         options=[
             'The dynamic loader refuses a library with undocumented symbols.',
             'Users can come to depend on it, so removing it breaks the ABI.',
             'It collides with the version macros defined in the public header.',
             'pkg-config adds it to the Libs line, so consumers link it twice.',
         ], ok=1,
         why='B: every exported symbol is something a program can link against, whether or not it is documented. Once one does, renaming or removing the helper breaks that program. Hiding by default and marking the public functions (or a version script with <code>local: *;</code>) keeps the exported set equal to the documented one.'),

    dict(kind='output', week=45, title='An Enumerator In The Middle',
         q='An old program was compiled against version 1 of a color enum and passes the value as an int. Version 2 inserts a new color in the middle; version 3 appends it at the end. What does this program print?',
         code=r'''#include <stdio.h>

enum color_v1 { V1_RED, V1_GREEN, V1_BLUE };

static const char *v2_names[] = { "red", "yellow", "green", "blue" };
static const char *v3_names[] = { "red", "green", "blue", "yellow" };

int main(void)
{
    int sent = V1_BLUE;          /* compiled into the old program */
    printf("old program sends %d\n", sent);
    printf("v2 library reads %s\n", v2_names[sent]);
    printf("v3 library reads %s\n", v3_names[sent]);
    return 0;
}''',
         answer='<pre>old program sends 2\nv2 library reads green\nv3 library reads blue</pre><p>An enumerator is just an integer baked into the caller at compile time. Inserting one in the middle shifts every later value, so the old program\'s 2, which meant blue, now means green: the source still compiles, yet the binary is wrong. Appending at the end leaves the existing values alone, which is why new enumerators go last.</p>'),

    dict(kind='output', week=45, title='A Member Inserted In A Visible Struct',
         q='The struct below was visible in the header, and the library inserted <code>generation</code> in version 2. An old program still reads <code>count</code> at the offset it was compiled with. What does this program print?',
         code=r'''#include <stdio.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

typedef struct { int32_t first, count, capacity; } V1;
typedef struct { int32_t first, generation, count, capacity; } V2;

int main(void)
{
    printf("v1: size %zu, count at %zu\n",
           sizeof(V1), offsetof(V1, count));
    printf("v2: size %zu, count at %zu\n",
           sizeof(V2), offsetof(V2, count));
    V2 obj = { 100, 7, 3, 8 };       /* made by the new library */
    int32_t seen;
    memcpy(&seen, (char *)&obj + offsetof(V1, count), sizeof seen);
    printf("old program reads count = %ld\n", (long)seen);
    return 0;
}''',
         answer='<pre>v1: size 12, count at 4\nv2: size 16, count at 8\nold program reads count = 7</pre><p>The old binary has the offset 4 and the size 12 compiled into it. After the change, offset 4 holds <code>generation</code>, so the program reads 7 instead of 3, and any object it allocates itself is 4 bytes too small for the library. Nothing warned, because nothing was recompiled. With an opaque type the caller never has these numbers at all.</p>'),

    dict(kind='output', week=45, title='Compiled Against, Running With',
         q='A program records the version macros it was compiled against and compares them with the version the runtime accessor reports for the loaded library. What does it print?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

/* from the header the program was compiled against: 2.3 */
#define BUILT_MAJOR 2
#define BUILT_MINOR 3

static bool usable(int major, int minor)
{
    return major == BUILT_MAJOR && minor >= BUILT_MINOR;
}

int main(void)
{
    const int lib[][2] = { { 2, 3 }, { 2, 5 }, { 2, 1 }, { 3, 0 } };
    for (int i = 0; i < 4; i++) {
        int ma = lib[i][0], mi = lib[i][1];
        printf("loaded %d.%d: %s\n", ma, mi,
               usable(ma, mi) ? "ok" : "refuse");
    }
    return 0;
}''',
         answer='<pre>loaded 2.3: ok\nloaded 2.5: ok\nloaded 2.1: refuse\nloaded 3.0: refuse</pre><p>A newer minor version only adds, so 2.5 serves a program built against 2.3. An older minor version may lack functions the program uses, and a different major version is incompatible by definition (its soname differs, so the loader would not normally pick it). The macro says what you compiled against and the accessor says what is loaded; without both, this deployment problem cannot be detected.</p>'),

    dict(kind='classic', week=45, title='Review A Public Header',
         q='This header is about to be installed as the public interface of <code>libstack</code>. List the problems, and for each say what it costs later and how to fix it.',
         code=r'''#ifndef STACK_H
#define STACK_H
#include <stdio.h>

typedef struct { int *items; size_t top, cap; } Stack;

Stack *create(size_t cap);
void   push(Stack *s, int v);
static inline int peek(const Stack *s) { return s->items[s->top - 1]; }
#endif''',
         answer='<p>(1) <b>The struct is visible.</b> Callers compile its size and offsets in, so any member change is an ABI break and a major version. Declare <code>typedef struct Stack Stack;</code> and keep the definition in the .c file.</p><p>(2) <b>Unprefixed names.</b> <code>create</code> and <code>push</code> will collide with other libraries, since C has no namespaces. Use <code>stack_create</code>, <code>stack_push</code>.</p><p>(3) <b>A static inline definition.</b> <code>peek</code> is compiled into every caller, with the layout, so it becomes part of the ABI and cannot be fixed by updating the library. Make it an ordinary exported function.</p><p>(4) <b>The wrong include.</b> <code>&lt;stdio.h&gt;</code> is not needed and is imposed on every user, while <code>size_t</code> needs <code>&lt;stddef.h&gt;</code>.</p><p>(5) <b>Missing pieces:</b> no <code>extern "C"</code> guard for C++ callers, no version macros or runtime version accessor, no destroy function, and <code>push</code> cannot report an allocation failure.</p>'),

    dict(kind='classic', week=45, title='Retiring A Function',
         q='<code>intarray_create(size_t)</code> must be replaced by <code>intarray_create_ex(size_t, unsigned flags)</code>. Describe the sequence that retires the old function without breaking anyone, and show how to make the compiler warn its users.',
         answer='<p>(1) Add <code>intarray_create_ex</code>; both functions work and nothing breaks (a MINOR release). (2) Mark the old one deprecated so every user gets a warning naming the replacement. (3) Record in the changelog the version in which it will be removed. (4) Wait at least one major cycle. (5) Remove it in a MAJOR release, with a new soname, and say so prominently.</p><pre>#if defined(__GNUC__) || defined(__clang__)\n#  define INTARRAY_DEPRECATED(msg) __attribute__((deprecated(msg)))\n#elif defined(_MSC_VER)\n#  define INTARRAY_DEPRECATED(msg) __declspec(deprecated(msg))\n#else\n#  define INTARRAY_DEPRECATED(msg)\n#endif\n\nINTARRAY_DEPRECATED("use intarray_create_ex() instead")\nIntArray *intarray_create(size_t capacity);</pre><p>C23 spells this <code>[[deprecated("...")]]</code>. A new entry point instead of a changed old one is why <code>_ex</code> and <code>2</code> suffixes are so common in long-lived C libraries: the alternative is breaking programs that you cannot recompile.</p>'),

    dict(kind='classic', week=45, title='DESTDIR And pkg-config',
         q='Why must a library\'s <code>install</code> target honor <code>DESTDIR</code>? What does shipping a <code>.pc</code> file give its users, and what goes wrong when <code>Libs.private</code> is missing?',
         answer='<p>Packagers do not install onto the build machine. They run <code>make install DESTDIR=/tmp/stage prefix=/usr</code>, which must place every file under the staging root, and then archive that tree. An install that writes to the real prefix regardless cannot be packaged and may overwrite files on a system it was never meant to touch.</p><p>A <code>.pc</code> file lets consumers write <code>gcc app.c $(pkg-config --cflags --libs intarray)</code> instead of hard-coding include and library paths, and lets build scripts check <code>--modversion</code> or <code>--atleast-version</code>. <code>Requires:</code> pulls in the flags of the libraries you depend on.</p><p><code>Libs.private:</code> lists libraries needed only when linking statically, such as <code>-lm</code> or <code>-lpthread</code>. A shared library records those dependencies itself, but a static archive does not, so without the field a static link fails with undefined references.</p>'),
]
