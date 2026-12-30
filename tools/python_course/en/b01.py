OZET = {
    'sunum': 'Slides for Chapter 1 of Programming with Python: programs and languages, a short history of Python, setting up, a first program with print, comments and error messages.',
    'not': 'Lecture notes for Chapter 1 of Programming with Python: what a program is, how Python runs it, print and input, comments, and kinds of error, with code you can run.',
    'soru': 'Study questions for Chapter 1 of Programming with Python: the interpreter, print with sep and end, comments, input and kinds of error, each with an answer.',
}
KONULAR = ['Programs and languages', 'History of Python', 'Setting up', 'First program', 'Reading input', 'Errors']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Concepts</strong><p>Explain what a program, an algorithm, a programming language and an interpreter are.</p></div>
  <div class="ds-deck__card"><strong>Working environment</strong><p>Write, save and run a Python program.</p></div>
  <div class="ds-deck__card"><strong>Input and output</strong><p>Show results with <code>print</code> and read from the keyboard with <code>input</code>.</p></div>
  <div class="ds-deck__card"><strong>Errors</strong><p>Read an error message and tell what kind of error it reports.</p></div>
</div>'''),
('Programs and languages', 'What Is a Program?', '', '''
<ul>
  <li>A <strong>program</strong> is a list of instructions that a computer follows in order.</li>
  <li>An <strong>algorithm</strong> is the method, step by step. A program is that method written in a programming language.</li>
  <li>A computer does exactly what is written. It never fills in a missing step.</li>
</ul>
<div class="py-cols" style="margin-top:14px">
<div><h3>Algorithm</h3><ol><li>Take 5 as the length.</li><li>Take 3 as the width.</li><li>Multiply them.</li><li>Show the result.</li></ol></div>
<div><h3>Python program</h3>[[py]]
length = 5
width = 3
area = length * width
print(area)
[[/py]]</div>
</div>'''),
('Programs and languages', 'From Source Code to Machine Code', '', '''
<ul>
  <li>A processor understands only <strong>machine code</strong>: very simple instructions stored as numbers.</li>
  <li><strong>High-level languages</strong> are made for people to read, so something has to translate them.</li>
</ul>
<table class="ds-deck__table">
  <thead><tr><th>Approach</th><th>How it works</th><th>Languages</th></tr></thead>
  <tbody>
    <tr><td><strong>Compiler</strong></td><td>Translates the whole program to machine code before it runs</td><td>C, C++, Rust</td></tr>
    <tr><td><strong>Interpreter</strong></td><td>Reads the program and carries it out while it runs</td><td>Python, Ruby</td></tr>
    <tr><td><strong>Mixed</strong></td><td>Compiles to an intermediate code; a virtual machine runs it and turns the busiest parts into machine code</td><td>Java, C#</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">These are properties of the tool, not of the language. One language can have both compilers and interpreters.</div>'''),
('Programs and languages', 'How Python Runs a Program', '', '''
<div class="ds-deck__figure">[[akis]]Source code / hello.py > Bytecode / compiling > Virtual machine / running > Output / screen[[/akis]]</div>
<ul>
  <li>The interpreter most people use is <strong>CPython</strong>, which is written in C.</li>
  <li>CPython first turns the source code into <strong>bytecode</strong>. You do not have to ask for this step.</li>
  <li>Bytecode is not machine code. The <strong>Python virtual machine</strong> carries it out step by step.</li>
  <li>The same <code>.py</code> file runs on Windows, macOS and Linux because each system has its own interpreter.</li>
</ul>'''),
('History of Python', 'A Short History', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Year</th><th>Event</th></tr></thead>
  <tbody>
    <tr><td><strong>1989</strong></td><td>Guido van Rossum starts work on Python at the CWI research centre in Amsterdam.</td></tr>
    <tr><td><strong>1991</strong></td><td>The first version, 0.9.0, is shared on the internet.</td></tr>
    <tr><td><strong>2000</strong></td><td>Python 2.0 is released.</td></tr>
    <tr><td><strong>2008</strong></td><td>Python 3.0 is released and deliberately breaks with the old version.</td></tr>
    <tr><td><strong>2020</strong></td><td>Support for Python 2 ends. This course uses Python 3.</td></tr>
  </tbody>
</table>
<p style="margin-top:14px">The name has nothing to do with snakes. It comes from the British comedy group <em>Monty Python</em>.</p>'''),
('History of Python', 'Why Is Python So Popular?', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Simple syntax</strong><p>There are few rules to learn, and programs stay short and readable.</p></div>
  <div class="ds-deck__card"><strong>Many libraries</strong><p>Ready-made modules exist for files, the web, data analysis and artificial intelligence.</p></div>
  <div class="ds-deck__card"><strong>Free and open</strong><p>Anyone can read the source code, and it runs on every major system.</p></div>
  <div class="ds-deck__card"><strong>The weak side</strong><p>Heavy calculation is much slower than in C, so libraries written in C do that part.</p></div>
</div>
<div class="ds-deck__callout">Where it is used: data science, artificial intelligence, web servers, automation, scientific computing, teaching.</div>'''),
('Setting up', 'Installing Python', '', '''
<ol>
  <li>Get Python 3 from <strong>python.org</strong>. On Windows, use its <strong>Python install manager</strong>.</li>
  <li>With an older Windows installer, tick the option that adds Python to <strong>PATH</strong>, so that the command line can find it.</li>
  <li>Open the command line (the <strong>Terminal</strong> app) and check the version: <code>python --version</code></li>
  <li>On macOS and Linux the command is usually called <code>python3</code>.</li>
</ol>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Editor</th><th>What to expect</th></tr></thead>
  <tbody>
    <tr><td><strong>IDLE</strong></td><td>Comes with Python and is enough for a beginner.</td></tr>
    <tr><td><strong>VS Code</strong></td><td>Works with many languages; the Python extension is installed separately.</td></tr>
    <tr><td><strong>PyCharm</strong></td><td>A large development environment made for Python.</td></tr>
  </tbody>
</table>'''),
('Setting up', 'The Interactive Shell and Files', '', '''
<div class="py-cols">
<div><h3>Interactive shell</h3>
[[repl]]
7 + 5
"Python" * 2
number = 12
number / 5
[[/repl]]
<ul><li>Each line runs as soon as you press Enter.</li><li>Results appear by themselves.</li><li>Good for quick experiments.</li></ul></div>
<div><h3>Program file</h3>
[[py]]
number = 12
print(number / 5)
[[/py]]
<ul><li>Saved with the extension <code>.py</code>.</li><li>You see only what you <code>print</code>.</li><li>Command: <code>python divide.py</code></li></ul></div>
</div>'''),
('First program', 'A First Program', '', '''
[[py]]
print("Hello, world!")
[[/py]]
<ul style="margin-top:14px">
  <li><code>print</code> is a <strong>function</strong>: ready-made code that you call by its name.</li>
  <li>The value in the parentheses is called an <strong>argument</strong>.</li>
  <li>Text in quotation marks is a <strong>string</strong>. The quotation marks are not printed.</li>
  <li>Single and double quotes do the same job, but a string must end with the kind it started with.</li>
</ul>
<div class="ds-deck__callout">Capital letters matter: <code>Print</code> and <code>print</code> are two different names.</div>'''),
('First program', 'More Ways to Use print', '', '''
[[py]]
print("Total:", 3 + 4)
print("2026", "12", "29", sep="-")
print("Loading", end="...")
print("done")
print("First line\\nSecond line")
[[/py]]
<ul style="margin-top:12px">
  <li>Values separated by commas are printed with a space between them; <code>sep</code> replaces that space.</li>
  <li>Every <code>print</code> moves to a new line at the end; <code>end</code> changes what is written there.</li>
  <li><code>\\n</code> is a new line and <code>\\t</code> is a tab.</li>
</ul>'''),
('First program', 'Instructions Run in Order', 'Step by step', '''
[[iz]]
length = 5  #: The name <code>length</code> now refers to 5.
width = 3  #: The name <code>width</code> now refers to 3.
area = length * width  #: The right side is worked out first, then named <code>area</code>.
print("Area:", area)  #: The value goes to the screen.
length = 10  #: <code>length</code> changes, but <code>area</code> does not. Nothing is recalculated.
print("Area:", area)  #: So the answer is still 15.
[[/iz]]'''),
('First program', 'Comments and Indentation', '', '''
[[py]]
# Turns minutes into hours and minutes
total = 135
hours = total // 60      # whole-number division
minutes = total % 60     # remainder
print(hours, "hours", minutes, "minutes")
[[/py]]
<ul style="margin-top:12px">
  <li>Everything from <code>#</code> to the end of the line is a <strong>comment</strong>. Python skips it.</li>
  <li>A good comment gives the reason for the code instead of repeating it in words.</li>
  <li>Spaces at the start of a line (<strong>indentation</strong>) have a meaning in Python: they show which lines belong together. An extra space there is an error.</li>
</ul>'''),
('Reading input', 'Reading from the Keyboard', '', '''
[[py girdi="Emma|2006"]]
name = input("Your name: ")
year = int(input("Year of birth: "))
print("Hello", name)
print("In 2030 you will turn", 2030 - year)
[[/py]]
<ul style="margin-top:12px">
  <li><code>input</code> shows the text in the parentheses and waits for an answer.</li>
  <li>The answer is always a <strong>string</strong>, and <code>"4" + "6"</code> is <code>"46"</code>, not 10.</li>
  <li>To calculate with it, convert it: <code>int()</code> for whole numbers, <code>float()</code> for decimals.</li>
</ul>'''),
('Errors', 'Three Kinds of Error', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Kind</th><th>When you notice it</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td><strong>Syntax error</strong></td><td>Before the program starts</td><td><code>print("Hello"</code></td></tr>
    <tr><td><strong>Runtime error</strong></td><td>When that line is reached</td><td><code>print(10 / 0)</code></td></tr>
    <tr><td><strong>Logic error</strong></td><td>There is no message; the result is wrong</td><td><code>average = 70 + 90 / 2</code></td></tr>
  </tbody>
</table>
<h3 style="margin-top:16px">A logic error</h3>
[[py]]
print(70 + 90 / 2)      # the division happens first
print((70 + 90) / 2)    # the real average
[[/py]]'''),
('Errors', 'Reading an Error Message', '', '''
[[py hata]]
number = 8
print("Square:", number * number)
print("Cube:", nunber ** 3)
[[/py]]
<ul style="margin-top:12px">
  <li>Start with the <strong>last line</strong>. It names the error and explains it.</li>
  <li>The lines above tell you the file and the line number.</li>
  <li><code>NameError</code> means Python does not know this name. Here a letter was typed wrongly, and Python even suggests the right one. (<code>**</code> means "to the power of".)</li>
  <li>The lines before the error did run, so their output is there.</li>
</ul>'''),
('Reading input', 'Putting It Together: A Receipt', '', '''
[[py girdi="Notebook|3|4.25"]]
item = input("Item: ")
count = int(input("How many: "))
price = float(input("Price each: "))
total = count * price
print("-" * 24)
print(item, "x", count)
print("Total:", total)
[[/py]]
<p style="margin-top:12px">Many programs have this shape: <strong>get the data, work on it, show the result</strong>.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>A program is an algorithm written in a programming language.</li>
  <li>CPython compiles source code to bytecode, and a virtual machine runs it.</li>
  <li>Use the shell for experiments and a <code>.py</code> file for anything you want to keep.</li>
  <li><code>print</code> shows values; <code>input</code> reads a line and always gives a string.</li>
  <li><code>sep</code> goes between the values, <code>end</code> goes after the last one.</li>
  <li>Syntax, runtime and logic errors show themselves at different moments.</li>
</ul>
<div class="ds-deck__callout">The code boxes in the lecture notes run in your browser, and you can change the code and try again.</div>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, docs.python.org/3/tutorial.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'This chapter is for people who have never written a program, so it assumes nothing. We begin with what a program is and what happens when Python runs one. Then we write a first program, print results and read answers from the keyboard. The last part shows how to read error messages, which you will meet from the first day. The output of each program is printed below it. On the web page of these notes you can also run every program with the <strong>Run</strong> button and change it with <strong>Edit</strong>.'
CIKTILAR = [
    ('Concepts', 'Explain what a program, an algorithm, a programming language and an interpreter are.'),
    ('Working environment', 'Write, save and run a Python program.'),
    ('Input and output', 'Show results with <code>print</code> and read from the keyboard with <code>input</code>.'),
    ('Errors', 'Read an error message, and tell syntax, runtime and logic errors apart.'),
]
NOT = [
('Programs and programming languages', '''
<h3>What is a program?</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 1.1</span>
<p>A <strong>program</strong> is a text made of instructions that a computer follows in order. The text itself is also called <strong>source code</strong>.</p></div>
<p>Before you write a program, you need to know how the job is done. That method, broken into steps, is an <strong>algorithm</strong>. You can describe an algorithm in plain English; a program is the same method written in a programming language.</p>
<p>Take the area of a rectangle. You need the two sides, you multiply them, and you show the answer. In Python this takes four lines:</p>
[[py]]
length = 5
width = 3
area = length * width
print(area)
[[/py]]
<p>The first line gives the value 5 the name <code>length</code>. A name like this is called a <strong>variable</strong>, and giving it a value with <code>=</code> is called <strong>assignment</strong>; Chapter 2 explains both in detail. The third line multiplies the two values (Python uses <code>*</code> for multiplication), and the last line shows the answer on the screen.</p>
<p>The computer works through the lines from top to bottom and does exactly what they say. If you forget a step, it will not guess; if you write a wrong step, it will not correct you. Much of learning to program is learning to describe a job without leaving anything out.</p>
<h3>Machine code and high-level languages</h3>
<p>The only language a processor can run directly is <strong>machine code</strong>. Each instruction is a number and does something tiny, such as fetching a value from memory or adding two values. Writing a long program this way is slow and easy to get wrong, and the result works on only one family of processors.</p>
<p><strong>High-level languages</strong> such as Python, Java and C were designed for people to read. A program written in one of them has to be translated, and there are two basic ways to do that:</p>
<ul>
<li>A <strong>compiler</strong> translates the whole program before it runs, usually into machine code. C normally works like this.</li>
<li>An <strong>interpreter</strong> reads the program while it is running and carries out its instructions. Python normally works like this.</li>
</ul>
<p>Strictly speaking, this describes the tool and not the language: nothing stops someone from writing both a compiler and an interpreter for the same language.</p>
<h3>What happens when Python runs your program</h3>
<p>The Python you download from python.org is called <strong>CPython</strong>. It works in two stages. First it turns your source code into <strong>bytecode</strong>, a set of simple instructions that belong to Python and not to any processor. Then a part called the <strong>Python virtual machine</strong> carries out those instructions one after another. So there is a compiler inside Python, yet people still call it an interpreted language. The reason is that your program is not turned into machine code in advance; another program, the virtual machine, reads the bytecode and does the work.</p>
<figure class="nt-fig">[[akis]]Source code / hello.py > Bytecode / compiling > Virtual machine / running > Output / screen[[/akis]]<figcaption>Figure 1.1: How a Python program runs.</figcaption></figure>
<p>You never have to start these stages yourself; running the <code>.py</code> file is enough. There is a version of CPython for each operating system, which is why the same file works on Windows, macOS and Linux.</p>
'''),
('A short history of Python', '''
<p>Python was created by Guido van Rossum, a Dutch programmer. At the end of 1989 he was working at CWI, a research centre in Amsterdam, where he had earlier helped to build a teaching language called ABC. He wanted a language that kept ABC's clean style but was also practical for everyday work. The first version appeared on the internet in 1991. He had been reading the scripts of the comedy series Monty Python's Flying Circus at the time, and that is where the name comes from.</p>
<p>Python 3, released in 2008, repaired some old design mistakes, and the price was that many existing programs no longer worked. The move took years, and support for Python 2 finally ended on 1 January 2020. If you find an old example online with <code>print "Hello"</code> and no parentheses, it is Python 2 and it will not run today.</p>
<p>The Python Software Foundation supports the language, and a new version comes out every October. The examples in this course were tested with Python 3.13, although those in the early chapters also run on older versions of Python 3, except for <code>match</code> in Chapter 3, which needs 3.10.</p>
<p>Why do so many people use it? The syntax is simple, so programs tend to be short and easy to read. A <strong>library</strong> is a collection of ready-made code that you can use in your own programs. Python comes with a large standard library, and there are extra libraries for fields such as data analysis and artificial intelligence. Speed is its weak point: a heavy calculation in pure Python takes far longer than the same one in C. In practice, libraries written in faster languages do the heavy part. NumPy, the subject of Chapter 13, is one of them.</p>
'''),
('Setting up', '''
<h3>Installing Python</h3>
<p>Python 3 is a free download from python.org. On Windows, the site recommends the <strong>Python install manager</strong>, a small tool that installs Python and sets up the <code>python</code> command. If you use one of the older installers, look for the option that adds Python to <strong>PATH</strong> and tick it. PATH is the list of folders where the system looks for commands, and without this step it may not find Python.</p>
<p>The <strong>command line</strong> is a window in which you type commands instead of clicking. On both Windows and macOS you open it with an app called <strong>Terminal</strong>. To check that everything worked, ask there for the version:</p>
<pre class="nt-code"><code>python --version</code></pre>
<p>On macOS and Linux the command is usually <code>python3</code>. A program is plain text, so any text editor will do. IDLE comes with Python, while VS Code and PyCharm are larger tools with more help for programmers. If you would rather not install anything yet, the web page of these notes runs all the examples in your browser.</p>
<h3>The interactive shell</h3>
<p>Type <code>python</code> on its own at the command line and the interactive shell opens. It shows <code>&gt;&gt;&gt;</code>, waits for a line, runs it and prints the result:</p>
[[repl]]
7 + 5
"Python" * 2
number = 12
number / 5
[[/repl]]
<p>In the second command <code>*</code> repeats the text, and the shell shows text with its quotation marks. The third command shows nothing, because giving a name to a value produces no result to print. The shell is the quickest way to find out what an instruction does. It does not save your work, though. Type <code>exit()</code> to leave it.</p>
<h3>Program files</h3>
<p>Anything you want to keep goes into a file whose name ends in <code>.py</code>. You run it by giving its name on the command line, in the folder where you saved the file:</p>
<pre class="nt-code"><code>python divide.py</code></pre>
<p>In IDLE you do not need the command line. Choose <strong>File → New File</strong>, type the program, save it and press <kbd>F5</kbd> to run it.</p>
<p>A program in a file does not show results by itself. If you want to see a value, you have to print it:</p>
[[py]]
number = 12
number / 5
print(number / 5)
[[/py]]
<p>Python does carry out the division on the second line, but nobody uses the answer, so it is thrown away.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Calling your file <code>random.py</code> or <code>math.py</code>. These are the names of modules that come with Python. (A <strong>module</strong> is a unit of ready-made code that a program can load; see Chapter 10.) Later, when a program asks for the real module, Python may find your file first. The error messages that follow are hard to understand. It also helps to avoid spaces in file names.</p></div>
'''),
('A first program', '''
<h3>Printing text</h3>
[[py]]
print("Hello, world!")
[[/py]]
<p>There are three things to notice in this one-line program. The word <code>print</code> is the name of a <strong>function</strong>, a piece of ready-made code that does one job. The parentheses call the function, that is, they tell it to do its job now. The value between them is the <strong>argument</strong>. Here it is a <strong>string</strong>, which is the programmer's word for text in quotation marks.</p>
<p>The quotation marks show where the text begins and ends, and they are not printed. You may use single or double quotes. If the text contains an apostrophe, double quotes are easier:</p>
[[py]]
print('Python 3')
print("It's raining")
[[/py]]
<p>Python treats capital and small letters as different. If you write <code>Print</code>, it will not find the <code>print</code> function and you will get an error.</p>
<h3>Several values: sep and end</h3>
<p>You can give <code>print</code> several values with commas between them. It puts a space between the values and moves to a new line after the last one. Two options change this: <code>sep</code> sets the separator, and <code>end</code> sets what comes at the end.</p>
[[py]]
print("Total:", 3 + 4)
print("2026", "12", "29", sep="-")
print("Loading", end="...")
print("done")
[[/py]]
<p>The third line ends with three dots and no new line, so the word <code>done</code> continues on the same line. Notice also the difference between a calculation and a text that looks like one:</p>
[[py]]
print("3 + 4")
print(3 + 4)
[[/py]]
<h3>Special characters</h3>
<p>Inside a string, a backslash gives the next character a special meaning. A new line is <code>\\n</code>, a tab is <code>\\t</code>, and <code>\\"</code> puts a quotation mark into the text itself.</p>
[[py]]
print("Name\\tMark")
print("Tom\\t85")
print("First line\\nSecond line")
print("\\"Begin,\\" said the teacher.")
[[/py]]
'''),
('Order, comments and indentation', '''
<h3>Instructions run in order</h3>
<p>In the next program we change <code>length</code> after calculating the area. Look at the second line of the output:</p>
[[py]]
length = 5
width = 3
area = length * width
print("Area:", area)
length = 10
print("Area:", area)
[[/py]]
<p>It is still 15. The line <code>area = length * width</code> is not a formula that Python remembers, as it would be in a spreadsheet. Python multiplies once, at that moment, and keeps the answer. If you want the new area, you have to calculate it again. Chapter 2 looks at variables more closely.</p>
<h3>Comments</h3>
<p>Python ignores everything from <code>#</code> to the end of the line. This part is a <strong>comment</strong>, and it is there for the people who read the program. In the example below, <code>//</code> divides and keeps the whole part, and <code>%</code> gives the remainder: 135 = 2 × 60 + 15.</p>
[[py]]
# Turns minutes into hours and minutes
total = 135
hours = total // 60      # whole-number division
minutes = total % 60     # what is left over
print(hours, "hours", minutes, "minutes")
[[/py]]
<p>There is no point in repeating what the code already says. A comment such as <code>x = 5  # set x to 5</code> tells the reader nothing. Write one when the purpose is not clear, or when you made a choice that someone may question later. You can also put <code>#</code> in front of a line to switch it off for a while without deleting it.</p>
<h3>Indentation</h3>
<p>The spaces at the start of a line are its <strong>indentation</strong>. Many languages use them only to make the code look tidy. Python uses them to decide which lines belong together, as we shall see in Chapter 3. Until then, start every line at the left edge, because even one extra space is an error:</p>
[[py hata]]
print("One")
  print("Two")
[[/py]]
<p>The first line did not run either. Python reads the whole file before it starts, and here it stopped at that stage.</p>
'''),
('Reading input', '''
<p>The function <code>input</code> prints the text you give it, then waits until the user types a line and presses Enter. What they typed comes back as a value, and you normally store it under a name. The output below shows what happens when the user types <code>Emma</code>. On the web page you can change the answers in the <strong>Input</strong> box under the code, which has one line for each call to <code>input</code>.</p>
[[py girdi="Emma"]]
name = input("Your name: ")
print("Hello", name)
[[/py]]
<p>The answer is always a string. When the user types 7, you get the text <code>"7"</code> and not the number. You can see the difference as soon as you add two answers, because <code>+</code> joins strings together:</p>
[[py girdi="7|5"]]
a = input("First number: ")
b = input("Second number: ")
print(a + b)
print(int(a) + int(b))
[[/py]]
<p>Use <code>int()</code> to turn text into a whole number and <code>float()</code> for a number with a decimal point. Text, whole numbers and decimal numbers are different <strong>types</strong> of value, which is the subject of Chapter 2. People usually convert the answer straight away, as in <code>count = int(input("How many: "))</code>. Read this from the inside out: <code>input</code> gets the text, and <code>int</code> converts it.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 1.1: A receipt</span>
<p>This program asks for an item, a quantity and a price, and works out the total:</p>
[[py girdi="Notebook|3|4.25"]]
item = input("Item: ")
count = int(input("How many: "))
price = float(input("Price each: "))
total = count * price
print("-" * 24)
print(item, "x", count)
print("Total:", total)
[[/py]]
<p>It has three parts: getting the data, working on it, and showing the result. Most small programs are built this way. The expression <code>"-" * 24</code> repeats the dash 24 times to draw a line.</p></div>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Typing a decimal comma, as many European countries do on paper. <code>float("4,25")</code> is an error; Python expects a point.</p></div>
'''),
('Errors', '''
<p>Everybody makes mistakes when they program, including people who have done it for thirty years. What improves with practice is how quickly you find them. It helps to know which of three kinds you are looking at.</p>
<h3>Syntax errors</h3>
<p>If the text breaks the rules of the language, the program does not even start. A missing parenthesis, a string that is never closed and wrong indentation all belong here.</p>
[[py hata]]
print("Hello"
print("Python")
[[/py]]
<p>The line number tells you where Python noticed the problem. The mistake itself is sometimes on the line before.</p>
<h3>Runtime errors</h3>
<p>Here the text is correct, but something goes wrong while an instruction is being carried out. Everything before that point has already run.</p>
[[py hata]]
number = 8
print("Square:", number * number)
print("Cube:", nunber ** 3)
[[/py]]
<p>The sign <code>**</code> in the last line means "to the power of", so <code>number ** 3</code> is the cube. Read this kind of message from the bottom. The last line gives the type of error and a short explanation, and the lines above it say where it happened. In this program one letter is wrong, and Python guesses which name you meant.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 1.1: Errors you are likely to see in the first weeks.</caption>
<thead><tr><th scope="col">Error</th><th scope="col">What it means</th><th scope="col">Example</th></tr></thead><tbody>
<tr><th scope="row"><code>SyntaxError</code></th><td>The text breaks the rules of the language</td><td><code>print("Hello"</code></td></tr>
<tr><th scope="row"><code>IndentationError</code></th><td>The spaces at the start of a line are wrong</td><td>an extra space</td></tr>
<tr><th scope="row"><code>NameError</code></th><td>Python does not know this name</td><td><code>Print("Hello")</code></td></tr>
<tr><th scope="row"><code>TypeError</code></th><td>The operation does not work with values of this type</td><td><code>"Age: " + 20</code></td></tr>
<tr><th scope="row"><code>ValueError</code></th><td>The type is right, but the value makes no sense</td><td><code>int("ten")</code></td></tr>
<tr><th scope="row"><code>ZeroDivisionError</code></th><td>Division by zero</td><td><code>10 / 0</code></td></tr>
</tbody></table></div>
<h3>Logic errors</h3>
<p>The program runs without complaint and gives the wrong answer. Python cannot warn you, since it does not know what you wanted. The first line below was meant to give the average of two marks, but division comes before addition:</p>
[[py]]
print(70 + 90 / 2)
print((70 + 90) / 2)
[[/py]]
<p>The best protection is to try your program on small numbers for which you already know the answer. You know that the average of 70 and 90 is 80, so 115 looks wrong at once.</p>
'''),
('Summary', '''
<ul>
<li>An algorithm is a method in steps; a program is that method written in a programming language.</li>
<li>CPython compiles source code to bytecode, and the Python virtual machine runs the bytecode.</li>
<li>The interactive shell is for experiments. Programs you want to keep go into <code>.py</code> files.</li>
<li><code>print</code> shows values. Its option <code>sep</code> sets what goes between them, and <code>end</code> what follows the last one.</li>
<li><code>input</code> reads one line and always returns a string; convert it with <code>int()</code> or <code>float()</code> before you calculate.</li>
<li>Python skips comments, but it pays attention to indentation.</li>
<li>A syntax error stops the program before it starts, a runtime error stops it on the way, and a logic error only shows up when you check the result.</li>
</ul>
'''),
]
DENE = [
('<p>What does this program print?</p>[[py yalniz]]\nprint("a", "b", "c", sep="")\nprint("a", end="-")\nprint("b")\n[[/py]]',
 '<p>The first line is <code>abc</code> and the second is <code>a-b</code>. With <code>sep=""</code> there is nothing between the letters. With <code>end="-"</code> the second <code>print</code> writes a dash where the new line would be, so <code>b</code> stays on the same line.</p>'),
('<p>Write a program that reads a temperature in Fahrenheit and prints it in Celsius. The formula is C = (F − 32) × 5 / 9.</p>',
 '[[py girdi="98.6"]]\nf = float(input("Fahrenheit: "))\nc = (f - 32) * 5 / 9\nprint("Celsius:", c)\n[[/py]]<p>The parentheses matter. Without them Python works out 32 × 5 / 9 first and gives a wrong temperature with no warning, which is a logic error.</p>'),
('<p>After <code>age = input("Your age: ")</code>, why does <code>print(age + 1)</code> fail, and how would you repair it?</p>',
 '<p><code>age</code> is a string, and Python will not add a string and a number, so you get a <code>TypeError</code>. Convert the answer when you read it: <code>age = int(input("Your age: "))</code>.</p>'),
('<p>A program has ten lines. Line 7 is missing a parenthesis and line 3 divides by zero. Which error do you see when you run it?</p>',
 '<p>Only the <code>SyntaxError</code> on line 7. Python reads the whole file first, so it never gets as far as running line 3. Once you add the parenthesis and run it again, the <code>ZeroDivisionError</code> appears.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, <a href="https://docs.python.org/3/tutorial/">docs.python.org/3/tutorial</a>.',
    'Python Software Foundation, <em>General Python FAQ</em>, <a href="https://docs.python.org/3/faq/general.html">docs.python.org/3/faq/general.html</a>: the origin and the name of the language.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

P, H, C, G, I = 'Programs and languages', 'Errors', 'First program', 'Reading input', 'Setting up'
SORULAR = [
dict(tur='mc', konu=P, ad='Bytecode', soru='<p class="dsq-q">When CPython runs a program, what does it turn the source code into first?</p>',
     sik=['The machine code of the processor', 'Bytecode for the Python virtual machine', 'Source code in the C language', 'A script for the web browser'], dogru=1,
     neden='CPython compiles the source code to bytecode, and the Python virtual machine runs it. Bytecode is not machine code.'),
dict(tur='klasik', konu=P, ad='Algorithm and Program', soru='<p class="dsq-q">What is the difference between an algorithm and a program? Can one algorithm be written in more than one language?</p>',
     cevap='<p>An algorithm is a method, described step by step, and it does not depend on any language. A program is that method written in a particular language.</p><p>Yes. You could write the same algorithm in Python, Java or C. The syntax would change, but the steps would not.</p>'),
dict(tur='mc', konu=I, ad='Shell or File', soru='<p class="dsq-q">A <code>.py</code> file contains a single line: <code>7 + 5</code>. What happens when you run it?</p>',
     sik=['It prints <code>12</code>', 'It gives a <code>SyntaxError</code>', 'It prints <code>7 + 5</code>', 'It prints nothing at all'], dogru=3,
     neden='Python adds the numbers, but nothing prints the answer. Only the interactive shell shows results by itself; a file needs <code>print(7 + 5)</code>.'),
dict(tur='kod', konu=C, ad='sep and end', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nprint(1, 2, 3, sep="+")\nprint("Result", end=": ")\nprint(1 + 2 + 3)\nprint("1 + 2")\n[[/py]]',
     cevap='<pre>1+2+3\nResult: 6\n1 + 2</pre><ul><li><code>sep="+"</code> puts a plus sign between the values instead of a space.</li><li><code>end=": "</code> replaces the new line, so 6 is printed on the same line.</li><li><code>"1 + 2"</code> is text. Nothing is calculated.</li></ul>'),
dict(tur='iz', konu=C, ad='When Does a Value Change?', soru='<p class="dsq-q">What are the values after each step, and what does the program print?</p>',
     kod='[[iz]]\na = 4  #: <code>a</code> is 4.\nb = a + 1  #: The right side uses the value <code>a</code> has now.\na = b * 2  #: <code>a</code> gets a new value; <code>b</code> stays as it was.\nprint(a, b)  #: The current values are printed.\n[[/iz]]'),
dict(tur='mc', konu=C, ad='Comments', soru='<p class="dsq-q">Which statement about comments is <strong>false</strong>?</p>',
     sik=['They run from <code>#</code> to the end of the line', 'They are not among the instructions that are run', 'The more of them there are, the slower the program', 'They help a reader to understand the code'], dogru=2,
     neden='Comments are not part of the bytecode, so they have no effect on how fast the program runs.'),
dict(tur='mc', konu=C, ad='Counting the Lines', soru='<p class="dsq-q">How many lines appear on the screen, counting empty ones?</p>[[py yalniz]]\nprint("Red", "Green", sep="\\n")\nprint("Blue", end="\\n\\n")\nprint("Black")\n[[/py]]',
     sik=['3', '4', '6', '5'], dogru=3,
     neden='The separator puts Red and Green on two lines. After Blue there are two new lines, and the second one leaves an empty line before Black.'),
dict(tur='kod', konu=G, ad='Adding Two Answers', yan=True, soru='<p class="dsq-q">The user types 4 and then 6. What is printed? What would you change to get 10?</p>[[py yalniz girdi="4|6"]]\nx = input()\ny = input()\nprint(x + y)\n[[/py]]',
     cevap='<p>It prints <strong><code>46</code></strong>. <code>input</code> returns strings, and <code>+</code> joins two strings.</p><p>Convert the answers as you read them:</p><pre>x = int(input())\ny = int(input())</pre>'),
dict(tur='klasik', konu=G, ad='How Far Did You Walk?', yan=True, soru='<p class="dsq-q">Write a program that asks for a number of steps and the length of one step in metres. It should print the distance in kilometres.</p>',
     cevap='[[py girdi="9000|0.7"]]\nsteps = int(input("Steps: "))\nlength = float(input("Length (m): "))\nkm = steps * length / 1000\nprint("You walked", km, "km")\n[[/py]]<p>You cannot take half a step, so <code>int</code> is right for the first answer. The length needs <code>float</code>. Dividing by 1000 turns metres into kilometres.</p>'),
dict(tur='mc', konu=H, ad='Which Error?', soru='<p class="dsq-q">Which error does <code>int("twelve")</code> give?</p>',
     sik=['<code>SyntaxError</code>', '<code>NameError</code>', '<code>ValueError</code>', '<code>TypeError</code>'], dogru=2,
     neden='<code>int</code> accepts strings, so the type is fine, but this text is not a number. A right type with an impossible value is a <code>ValueError</code>.'),
dict(tur='kod', konu=H, ad='Words Without Quotes', soru='<p class="dsq-q">The second line works and the third does not. What is the difference?</p>[[py hata]]\nteam = "Leeds"\nprint(team)\nprint(Goal)\n[[/py]]',
     cevap='<p>Without quotes, Python takes a word for the name of a variable. <code>team</code> was given a value in line 1, but nothing is called <code>Goal</code>, so you get a <code>NameError</code>. To print the word itself, write <code>print("Goal")</code>.</p>'),
dict(tur='kod', konu=H, ad='Reading the Message', soru='<p class="dsq-q">Why does this program fail? Which lines ran before the error, and how can you tell?</p>[[py hata]]\nname = "Alice"\nprint("Hello", name)\nprint("Age: " + 20)\n[[/py]]',
     cevap='<p>The first two lines ran, because <code>Hello Alice</code> is in the output. The third line then tries to join a string and a number with <code>+</code>, which is a <code>TypeError</code>. In the message a string is called <code>str</code> and a whole number <code>int</code>. Writing <code>print("Age:", 20)</code> solves it.</p>'),
dict(tur='klasik', konu=H, ad='A Logic Error', yan=True, soru='<p class="dsq-q">This program should turn 150 minutes into hours and minutes. It runs, but the answer is wrong. Where is the mistake?</p>[[py]]\ntotal = 150\nhours = total // 60\nminutes = total - 60\nprint(hours, "hours", minutes, "minutes")\n[[/py]]',
     cevap='<p>It takes away only one hour, although there are two. The remainder gives the right number:</p><pre>minutes = total % 60</pre><p>150 = 2 × 60 + 30, so the answer is 2 hours 30 minutes. Python gives no message because the code breaks no rule.</p>'),
]
