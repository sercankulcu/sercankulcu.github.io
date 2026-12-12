# Week 29 study questions: Building Programs and Libraries.
# Output programs compiled with: python -m ziglang cc -std=c17 -Wall -Wextra

CODE_BUILD = r'''#include <stdio.h>

#ifndef LEVEL
#define LEVEL 1
#endif

int main(void)
{
#ifdef DEBUG
    puts("debug build");
#endif
#ifndef NDEBUG
    puts("assertions on");
#else
    puts("assertions off");
#endif
    printf("level %d\n", LEVEL);
    return 0;
}
'''

CODE_STATIC = r'''#include <stdio.h>

static int calls = 0;            /* internal linkage: nm shows b */

static int next_id(void)         /* internal linkage: nm shows t */
{
    static int id = 100;         /* initialized once, kept */
    calls++;
    return id++;
}

int main(void)
{
    int a = next_id();
    int b = next_id();
    int c = next_id();
    printf("%d %d %d\n", a, b, c);
    printf("calls = %d\n", calls);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=29, title='Reading nm Output',
         q='Running <code>nm helpers.o</code> lists a function <code>grow</code> with the letter <code>t</code> and a function <code>stack_create</code> with the letter <code>T</code>. What does the difference tell you?',
         options=['Both are defined in this file, but <code>grow</code> was declared <code>static</code> and is invisible to other files.',
                  'Both are defined in this file, but <code>grow</code> is still undefined and must be supplied by another object.',
                  'The function <code>grow</code> lives in the data section, while <code>stack_create</code> lives in the text section.',
                  'The function <code>grow</code> is exported from the library, while <code>stack_create</code> stays private to the file.'],
         ok=0,
         why='A: both letters mean the symbol is defined in the text section of this object. Uppercase means external linkage; lowercase means internal linkage, which is what <code>static</code> produces. An undefined symbol would be shown as <code>U</code>.'),
    dict(kind='mc', week=29, title='Library After the Objects',
         q='<code>gcc -lintarray main.c -o app</code> fails with "undefined reference to <code>intarray_create</code>", although <code>libintarray.a</code> contains that function. What is the fix?',
         options=['Add <code>-fPIC</code> so that the library can be loaded at any address.',
                  'Move the library after the source file: <code>gcc main.c -lintarray -o app</code>.',
                  'Rename the archive so that it no longer begins with the prefix <code>lib</code>.',
                  'Remove <code>-L.</code> because the linker already searches the current directory.'],
         ok=1,
         why='B: the linker reads its arguments from left to right and takes from a library only the members that satisfy symbols already known to be undefined. Listed first, the library is examined before <code>main.c</code> has asked for anything, so nothing is extracted. Libraries go after the files that use them.'),
    dict(kind='mc', title='Missing Separator',
         q="Running <code>make</code> stops at once with <code>*** missing separator. Stop.</code>, pointing at line 4, the command under a rule. What is the most likely cause?",
         options=['The command is indented with spaces, but Make requires a tab there.',
                  'The rule has no <code>.PHONY</code> line, so Make treats the target as a real file.',
                  'The variable used on that line was set with <code>=</code> where <code>:=</code> was needed.',
                  'The dependency files are missing because <code>-MMD -MP</code> was never added.'],
         ok=0,
         why="A: a recipe line must begin with a real tab character. Spaces look identical in most editors, which is why this is the most common Make error. A missing <code>.PHONY</code> or a recursive <code>=</code> changes behaviour but does not break parsing, and missing <code>.d</code> files are ignored by <code>-include</code>."),
    dict(kind='mc', title='A Header Change Rebuilds Nothing',
         q='A project\'s Makefile compiles each <code>.c</code> file with a pattern rule. After a field is added to a struct in <code>intarray.h</code>, <code>make</code> answers <code>\'app\' is up to date.</code> What is missing?',
         options=['A <code>clean</code> target, so that the old objects are removed before every build.',
                  'The <code>-MMD -MP</code> flags and an <code>-include $(DEPS)</code> line for the headers.',
                  'The <code>-j8</code> option, so that every source file is compiled again in parallel.',
                  'A <code>.PHONY: all</code> line, so that Make does not look for a file called all.'],
         ok=1,
         why="B: without generated dependency files Make knows only that <code>main.o</code> depends on <code>main.c</code>. <code>-MMD -MP</code> makes the compiler write a <code>.d</code> file listing every included header, and <code>-include $(DEPS)</code> adds those as rules. Without them, objects compiled against the old and new struct layouts are linked together, and the result is memory corruption, not a build error. <code>make clean</code> hides the problem only until the next edit."),
    dict(kind='output', title='Which Configuration Was Built?',
         q='The Makefile has a <code>debug</code> target that adds <code>-DDEBUG</code> and a <code>release</code> target that adds <code>-DNDEBUG</code>. This file is built with plain <code>make</code>, so neither macro is defined and <code>LEVEL</code> is not set on the command line. What does it print?',
         code=CODE_BUILD,
         answer='<pre>assertions on\nlevel 1</pre><p><code>DEBUG</code> is not defined, so the first <code>puts</code> is removed by the preprocessor. <code>NDEBUG</code> is not defined either, so the <code>#ifndef</code> branch is kept; this is also why <code>assert</code> stays active in a default build. <code>LEVEL</code> takes its fallback value 1; a <code>-DLEVEL=3</code> on the command line would have replaced it.</p>'),
    dict(kind='output', title='What static Hides',
         q='What does this program print? (The comments say how <code>nm</code> would list the names.)',
         code=CODE_STATIC,
         answer='<pre>100 101 102\ncalls = 3</pre><p>The <code>static</code> local <code>id</code> is initialized once and keeps its value between calls, so the three calls return 100, 101 and 102, and <code>calls</code> counts them. Both <code>calls</code> and <code>next_id</code> have internal linkage: <code>nm</code> shows them with lowercase letters, and another translation unit cannot link against them even if it declares them <code>extern</code>.</p>'),
    dict(kind='classic', title='Expanding the Automatic Variables',
         q='In this Makefile, <code>OBJS</code> is <code>main.o intarray.o</code> and <code>TARGET</code> is <code>app</code>. Write the two commands Make runs to build <code>intarray.o</code> and then <code>app</code>, with every variable expanded.',
         code=r'''CC     := gcc
CFLAGS := -std=c17 -Wall -Wextra -g

$(TARGET): $(OBJS)
	$(CC) $^ -o $@

%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@''',
         answer='<pre>gcc -std=c17 -Wall -Wextra -g -c intarray.c -o intarray.o\ngcc main.o intarray.o -o app</pre><p><code>$@</code> is the target, <code>$&lt;</code> is the first prerequisite and <code>$^</code> is the list of all prerequisites. In the pattern rule <code>%</code> matches <code>intarray</code>, so the target is <code>intarray.o</code> and the first prerequisite is <code>intarray.c</code>. In the link rule every object is a prerequisite, so <code>$^</code> expands to both of them.</p>'),
    dict(kind='classic', title='Static or Shared?',
         q='A team ships a command-line tool and, separately, a library used by forty programs on the same server. For each, would you link the library statically or as a shared library? Give the reasons.',
         answer='<p><b>The tool:</b> static. The executable is then one self-contained file, which is easy to copy to another machine, and nothing has to be found at run time. Its larger size does not matter for a single program.</p><p><b>The library used by forty programs:</b> shared. One copy of its code is mapped into all the processes, the programs are smaller, and a bug fix reaches all forty by replacing one <code>.so</code> file instead of relinking every program. The price is that the library must be present and findable when the programs start, and dynamic linking costs a little at start-up.</p>'),
    dict(kind='classic', title='Two Errors with a Shared Library',
         q='A student builds a shared library and meets two errors in turn. First the link of <code>libintarray.so</code> fails with a relocation error. After fixing that, <code>./app</code> fails with <code>cannot open shared object file</code>. Explain both and give the fixes.',
         answer='<p>The relocation error means <code>intarray.c</code> was compiled without <code>-fPIC</code>. A shared library can be loaded at a different address in every process, so its code must not contain absolute addresses; position-independent code reaches everything relative to the program counter or through a table. Fix: <code>gcc -fPIC -c intarray.c</code>, then <code>gcc -shared intarray.o -o libintarray.so</code>.</p><p>The second error comes from the loader at run time, not from the linker: it searches only the standard directories, not the one the library was built in. For development, <code>LD_LIBRARY_PATH=. ./app</code> adds the current directory; for real use the library is installed or a search path is embedded in the executable (week 45).</p>'),
    dict(kind='classic', title='Making Warnings Fatal',
         q='Why should a project eventually build with <code>-Werror</code>, and why is the continuous integration build a better place for it than every developer\'s everyday build?',
         answer='<p>A warning that nobody fixes becomes noise, and noise hides the next real warning. Making the build fail on any warning is the only mechanism that reliably keeps the count at zero.</p><p>During development, though, a half-finished change often has an unused variable or parameter for a while. If the everyday build used <code>-Werror</code>, such work in progress could not even be run. Putting <code>-Werror</code> in the CI configuration (week 35) means every change that is merged is warning-free, while developers keep a fast, forgiving local build.</p>'),
]
