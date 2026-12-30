OZET = {
    'sunum': 'Slides for Chapter 9 of Programming with Python: reading and writing text and CSV files, the with statement, catching errors with try and except, and raise.',
    'not': 'Lecture notes for Chapter 9 of Programming with Python: file modes, with, reading line by line, CSV, exceptions, else, finally and raise, with runnable code.',
    'soru': 'Study questions for Chapter 9 of Programming with Python: file modes, reading lines, CSV files, try, except, finally and raise, each with an answer.',
}
KONULAR = ['Writing files', 'Reading files', 'CSV files', 'Catching errors', 'Raising errors', 'A small program']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Text files</strong><p>Write to a file and read it line by line, using <code>open</code> and <code>with</code>.</p></div>
  <div class="ds-deck__card"><strong>CSV files</strong><p>Read and write tables with the <code>csv</code> module.</p></div>
  <div class="ds-deck__card"><strong>Catching errors</strong><p>Deal with the errors you expect, using <code>try</code> and <code>except</code>.</p></div>
  <div class="ds-deck__card"><strong>Raising errors</strong><p>Report a value that makes no sense with <code>raise</code>.</p></div>
</div>'''),
('Writing files', 'Writing to a File', '', '''
[[py]]
with open("diary.txt", "w", encoding="utf-8") as file:
    file.write("Monday: ran 5 km\\n")
    file.write("Tuesday: rested\\n")
print("Is it closed?", file.closed)
[[/py]]
<ul style="margin-top:12px">
  <li>Variables disappear when a program ends. Files stay.</li>
  <li><code>open</code> gives you a <strong>file object</strong>. The mode <code>"w"</code> means that you want to write.</li>
  <li><code>write</code> does not start a new line by itself, so you add <code>\\n</code>.</li>
  <li>At the end of the <code>with</code> block Python closes the file, even if something went wrong inside. After that, <code>file.closed</code> is <code>True</code>.</li>
</ul>'''),
('Writing files', 'File Modes', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Mode</th><th>Use it to</th><th>If the file exists</th><th>If it does not</th></tr></thead>
  <tbody>
    <tr><td><code>"r"</code></td><td>read (the default)</td><td>Reading starts at the top</td><td>Error</td></tr>
    <tr><td><code>"w"</code></td><td>write</td><td>The old content is deleted</td><td>It is created</td></tr>
    <tr><td><code>"a"</code></td><td>append</td><td>New text goes at the end</td><td>It is created</td></tr>
    <tr><td><code>"x"</code></td><td>write a new file only</td><td>Error</td><td>It is created</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>For pictures, sound and other files that are not text, add a <code>b</code>: <code>"rb"</code>, <code>"wb"</code>.</li>
  <li>Write <code>encoding="utf-8"</code> every time, and accented letters will survive on every computer.</li>
</ul>
<div class="ds-deck__callout">Mode <code>"w"</code> empties the file at the moment you open it, before you write a single character.</div>'''),
('Reading files', 'Reading Line by Line', '', '''
[[py]]
with open("planets.txt", "w", encoding="utf-8") as file:
    file.write("Mars\\nVenus\\nSaturn\\n")

with open("planets.txt", encoding="utf-8") as file:
    for line in file:
        print(repr(line), len(line.strip()))
[[/py]]
<ul style="margin-top:12px">
  <li>Loop over the file object and you get one line at a time.</li>
  <li><code>repr</code> shows a string with its quotation marks and special characters. Every line still has its <code>\\n</code> at the end. Remove it with <code>strip()</code> or <code>rstrip("\\n")</code>.</li>
  <li>Python does not load the whole file first, so even a huge one is no problem.</li>
</ul>'''),
('Reading files', 'Other Ways to Read, and Where Files Are', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Call</th><th>What you get</th></tr></thead>
  <tbody>
    <tr><td><code>file.read()</code></td><td>Everything, as one string</td></tr>
    <tr><td><code>file.readline()</code></td><td>The next line, or an empty string at the end</td></tr>
    <tr><td><code>file.readlines()</code></td><td>A list of lines, each with its <code>\\n</code></td></tr>
    <tr><td><code>file.read().splitlines()</code></td><td>A list of lines without <code>\\n</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Reading moves forward only. Once you are at the end, another <code>read()</code> returns an empty string.</li>
  <li>A plain file name is looked up in the <strong>working folder</strong>, the one you started the program from. That may not be the folder of your <code>.py</code> file.</li>
  <li>For other folders give a path with forward slashes, such as <code>"data/planets.txt"</code>. This works on Windows too.</li>
</ul>'''),
('CSV files', 'What Is a CSV File?', '', '''
<div class="py-cols">
<div><h3>books.csv</h3>
<pre class="is-tight">title,author,year
Dracula,Bram Stoker,1897
"Me, Myself",A. Reader,2020
Emma,Jane Austen,1815</pre></div>
<div><h3>The same table</h3>
<table class="ds-deck__table">
  <thead><tr><th>title</th><th>author</th><th>year</th></tr></thead>
  <tbody>
    <tr><td>Dracula</td><td>Bram Stoker</td><td>1897</td></tr>
    <tr><td>Me, Myself</td><td>A. Reader</td><td>2020</td></tr>
    <tr><td>Emma</td><td>Jane Austen</td><td>1815</td></tr>
  </tbody>
</table></div>
</div>
<ul style="margin-top:14px">
  <li><strong>CSV</strong> stands for comma-separated values. It is a table stored as plain text, one row per line.</li>
  <li>Spreadsheet programs can open and save it, which makes it a good way to exchange data.</li>
  <li>A value with a comma in it goes in quotation marks. <code>split(",")</code> cuts such a value in two, but the <code>csv</code> module does not.</li>
  <li>In countries with a decimal comma, files often use semicolons. Then add <code>delimiter=";"</code>.</li>
</ul>'''),
('CSV files', 'Writing and Reading CSV', '', '''
[[py]]
import csv
with open("a.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["title", "year"])
    writer.writerow(["Me, Myself", 2020])

with open("a.csv", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)
[[/py]]
<ul style="margin-top:12px">
  <li>The line <code>import csv</code> makes the ready-made <code>csv</code> module available (more in Chapter 10).</li>
  <li><code>writerow</code> turns a list into one line and adds quotation marks where they are needed.</li>
  <li>When you read, each row is a list and every value in it is a <strong>string</strong>.</li>
  <li><code>newline=""</code> leaves line endings to the module. Without it you get empty lines on Windows.</li>
</ul>'''),
('CSV files', 'Reading by Column Name', '', '''
[[py]]
import csv
with open("t.csv", "w", newline="", encoding="utf-8") as file:
    file.write("city,min,max\\nOslo,-4,3\\nRome,8,17\\n")

with open("t.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        middle = (int(row["min"]) + int(row["max"])) / 2
        print(row["city"], middle)
[[/py]]
<ul style="margin-top:12px">
  <li><code>DictReader</code> treats the first line as a header and gives you a dictionary for each row.</li>
  <li><code>row["max"]</code> is easier to read than <code>row[2]</code>, and it still works if someone moves a column.</li>
  <li>Convert the values with <code>int</code> or <code>float</code> before you calculate.</li>
</ul>'''),
('Catching errors', 'try and except', '', '''
[[py girdi="lots|3"]]
while True:
    try:
        count = int(input("How many tickets? "))
        break
    except ValueError:
        print("Please type a whole number.")
print("That is", count * 12, "euros.")
[[/py]]
<ul style="margin-top:12px">
  <li>An error that happens while a program runs is called an <strong>exception</strong>. If nobody catches it, the program stops.</li>
  <li>Put the line that may fail in the <code>try</code> block, and say in the <code>except</code> block what to do then.</li>
  <li>Only the kind of error you name is caught.</li>
  <li>After an error, Python leaves the <code>try</code> block at once. For the first answer here, <code>break</code> never runs.</li>
</ul>'''),
('Catching errors', 'Following the Path', 'Step by step', '''
[[iz]]
total = 0
for text in ["5", "five", "7"]:  #: Take the next text.
    try:
        total += int(text)  #: If the text is a number, it is added.
    except ValueError:  #: <code>"five"</code> is not a number, so nothing was added and we jump here.
        print("Skipped:", text)  #: The error is dealt with, and the loop goes on.
print("Total:", total)  #: Only 5 and 7 were added.
[[/iz]]'''),
('Catching errors', 'More Than One Kind of Error', '', '''
[[py]]
def share(cake, people):
    try:
        print(float(cake) / float(people))
    except ValueError as error:
        print("Not a number:", error)
    except ZeroDivisionError:
        print("Nobody came!")

share("6", "two")
share("6", "0")
[[/py]]
<ul style="margin-top:12px">
  <li>Python takes the first <code>except</code> that fits. With <code>as</code> you give the error a name, and printing it shows the message.</li>
  <li>To treat several kinds alike, put them in a tuple: <code>except (ValueError, TypeError):</code></li>
</ul>'''),
('Catching errors', 'else and finally', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Block</th><th>When does it run?</th></tr></thead>
  <tbody>
    <tr><td><code>try</code></td><td>Always, but only up to the first error</td></tr>
    <tr><td><code>except</code></td><td>If an error of that kind happens</td></tr>
    <tr><td><code>else</code></td><td>If the <code>try</code> block finishes without an error</td></tr>
    <tr><td><code>finally</code></td><td>In every case, at the very end</td></tr>
  </tbody>
</table>
[[py]]
try:
    n = int("42")
except ValueError:
    print("not a number")
else:
    print("got", n)
finally:
    print("finished")
[[/py]]'''),
('Catching errors', 'When the File Is Not There', '', '''
[[py]]
def read_lines(name):
    try:
        with open(name, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        print("There is no", name)
        return []

print(read_lines("missing.txt"))
[[/py]]
<ul style="margin-top:12px">
  <li>Files get moved, renamed and deleted, and your program has no control over that. So expect it.</li>
  <li><code>FileNotFoundError</code> says the file is not there. <code>PermissionError</code> says you are not allowed to use it.</li>
  <li>Both are special cases of <code>OSError</code>, so <code>except OSError</code> catches the two together.</li>
</ul>'''),
('Raising errors', 'Raising Your Own Errors', '', '''
[[py]]
def average(marks):
    if not marks:
        raise ValueError("there are no marks")
    return sum(marks) / len(marks)

try:
    print(average([7, 9]))
    print(average([]))
except ValueError as error:
    print("Problem:", error)
[[/py]]
<ul style="margin-top:12px">
  <li><code>raise</code> creates an exception and ends the function on the spot.</li>
  <li>The function only reports the problem. The code that called it decides what to do.</li>
  <li>An exception that is not caught goes to the caller, then to the caller's caller, and in the end it stops the program.</li>
</ul>'''),
('Raising errors', 'What Should You Catch?', '', '''
<div class="py-cols">
<div><h3>Hides a typing mistake</h3>
[[py]]
price = "45"
try:
    print(int(prise) * 2)
except:
    print("bad price")
[[/py]]</div>
<div><h3>Catches what you expect</h3>
[[py]]
price = "45"
try:
    print(int(price) * 2)
except ValueError:
    print("bad price")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>There is nothing wrong with the price on the left. The name is misspelt, and a bare <code>except</code> catches that error as well.</li>
  <li>Keep the <code>try</code> block short: just the line that may fail.</li>
  <li>An <code>except</code> block that does nothing leaves the problem where it was and takes away the message.</li>
</ul>'''),
('A small program', 'Putting It Together: A Step Counter', '', '''
[[py]]
import csv
with open("s.csv", "w", newline="", encoding="utf-8") as file:
    file.write("Mon,8200\\nTue,battery empty\\nWed,10400\\n")
steps = []
with open("s.csv", newline="", encoding="utf-8") as file:
    for day, value in csv.reader(file):
        try:
            steps.append(int(value))
        except ValueError:
            print("No data for", day)
print("Average:", sum(steps) / len(steps))
[[/py]]
<p style="margin-top:12px">Notice where <code>try</code> is. If it were outside the loop, reading would stop on Tuesday.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>Open files with <code>with open(...) as file:</code> and they are closed for you.</li>
  <li><code>"w"</code> deletes the old content, <code>"a"</code> adds to the end, <code>"r"</code> reads.</li>
  <li>A <code>for</code> loop over a file gives you its lines, one at a time.</li>
  <li>Use the <code>csv</code> module for tables. What you read are strings.</li>
  <li>Name the error you expect after <code>except</code>.</li>
  <li><code>else</code> runs when there was no error, and <code>finally</code> runs always.</li>
  <li><code>raise</code> tells the calling code that a value cannot be used.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Input and Output” and “Errors and Exceptions”, docs.python.org/3/tutorial.</li>
  <li>Python Software Foundation, <em>csv — CSV File Reading and Writing</em>, docs.python.org/3/library/csv.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'So far everything our programs learned was forgotten when they ended. In this chapter they get a memory: you will write text to files and read it back, and do the same with tables in the CSV format. Files also bring trouble from outside. The file may be missing, a line may be damaged, a user may type “lots” when you ask for a number. The second half of the chapter shows how a program can notice such problems and carry on. Every example creates the files it needs. If you run one on the course page, they stay in the memory of the browser; if you run it on your own computer, they appear in your working folder.'
CIKTILAR = [
    ('Text files', 'Open a file with <code>with</code>, choose the right mode and read the file line by line.'),
    ('CSV files', 'Read and write tables with the <code>csv</code> module.'),
    ('Catching errors', 'Deal with expected exceptions using <code>try</code>, <code>except</code>, <code>else</code> and <code>finally</code>.'),
    ('Raising errors', 'Report a bad value with <code>raise</code>, and explain how an exception travels to the caller.'),
]
NOT = [
('Writing to files', '''
<h3>open and with</h3>
<p>Working with a file is a bit like working with a book. You open it, you read or write, and you close it again. In Python the function <code>open</code> returns a <strong>file object</strong>, and you do the rest with its methods.</p>
[[py]]
with open("diary.txt", "w", encoding="utf-8") as file:
    file.write("Monday: ran 5 km\\n")
    file.write("Tuesday: rested\\n")
print("Is it closed?", file.closed)
[[/py]]
<p>The first argument is the name of the file. The second, <code>"w"</code>, is the <strong>mode</strong> and says that we want to write. After <code>as</code> comes the name we choose for the file object. <code>write</code> puts exactly your text into the file and nothing more, so you have to add the <code>\\n</code> yourself. It accepts only strings. If you have a number, use <code>str()</code> or an f-string. Notice that <code>closed</code> in the last line has no parentheses. It is not a method but a value that the file object carries, and it becomes <code>True</code> when the file is closed.</p>
<p>Who closes the file? The <code>with</code> statement does, as soon as the block ends. This matters more than it seems. To save time, Python collects what you write in memory and sends it to the disk in larger portions. If a file is never closed properly, the last portion may be missing. And <code>with</code> closes the file even when the block ends with an error. You can check this yourself (we will come to <code>try</code> and <code>except</code> later in the chapter):</p>
[[py]]
try:
    with open("test.txt", "w", encoding="utf-8") as file:
        file.write("first line\\n")
        number = int("ten")
except ValueError:
    print("There was an error. Closed?", file.closed)
[[/py]]
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 9.1</span>
<p>The <strong>with</strong> statement keeps something open for the length of a block and makes sure that it is released afterwards, however the block ends. For a file, being released means being closed.</p></div>
<h3>Modes</h3>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 9.1: Modes for text files.</caption>
<thead><tr><th scope="col">Mode</th><th scope="col">Use it to</th><th scope="col">If the file exists</th><th scope="col">If it does not</th></tr></thead><tbody>
<tr><th scope="row"><code>"r"</code></th><td>read (the default)</td><td>Reading starts at the top</td><td><code>FileNotFoundError</code></td></tr>
<tr><th scope="row"><code>"w"</code></th><td>write</td><td>The old content is deleted</td><td>It is created</td></tr>
<tr><th scope="row"><code>"a"</code></th><td>append</td><td>New text goes at the end</td><td>It is created</td></tr>
<tr><th scope="row"><code>"x"</code></th><td>write a new file only</td><td><code>FileExistsError</code></td><td>It is created</td></tr>
</tbody></table></div>
<p>The next program opens the same file three times: to write, to append and to read. It also shows a second way of writing. If you give <code>print</code> the argument <code>file</code>, its output goes to the file and not to the screen, with spaces and new lines as usual.</p>
[[py]]
with open("todo.txt", "w", encoding="utf-8") as file:
    print("water the plants", file=file)
with open("todo.txt", "a", encoding="utf-8") as file:
    print("buy", 2, "tickets", file=file)
with open("todo.txt", encoding="utf-8") as file:
    print(file.read())
[[/py]]
<p>Pictures, music and zip files are not text. For those you add a <code>b</code> to the mode, as in <code>"rb"</code>, and you get bytes instead of strings. We shall not need this here.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Opening a file with <code>"w"</code> when you wanted to add something to it. The old text is gone the moment the file is opened, and there is no undo. When a file must never be overwritten, use <code>"x"</code>; it refuses to open a file that already exists.</p></div>
'''),
('Reading from files', '''
<h3>One line at a time</h3>
<p>A file object works in a <code>for</code> loop, and each step gives you the next line. The function <code>repr</code> shows a string with its quotation marks and special characters, so here you can see what a line really looks like:</p>
[[py]]
with open("planets.txt", "w", encoding="utf-8") as file:
    file.write("Mars\\nVenus\\nSaturn\\n")

with open("planets.txt", encoding="utf-8") as file:
    for line in file:
        print(repr(line), "->", line.strip())
[[/py]]
<p>The <code>\\n</code> belongs to the line, and you will nearly always want to remove it. <code>strip()</code> takes away all spaces at both ends as well. If the spaces at the start mean something, use <code>rstrip("\\n")</code>. Since the loop holds only one line at a time, you can go through a file that is bigger than the memory of your computer.</p>
<h3>Everything at once</h3>
<p>For a small file it is easier to get the whole text with <code>read()</code>. You can then cut it into lines with <code>splitlines()</code>, which leaves out the <code>\\n</code> characters.</p>
[[py]]
with open("points.txt", "w", encoding="utf-8") as file:
    file.write("12\\n7\\n21\\n")

with open("points.txt", encoding="utf-8") as file:
    points = [int(s) for s in file.read().splitlines()]
    rest = file.read()
print(points, sum(points))
print(repr(rest))
[[/py]]
<p>Why is <code>rest</code> empty? A file object remembers how far you have read, and the first <code>read()</code> took you to the end. There is nothing left for the second one. If you need the text twice, keep it in a variable.</p>
<h3>Encodings</h3>
<p>What is stored on the disk are bytes and not letters. An <strong>encoding</strong> is the rule that connects the two. If you write with one rule and read with another, letters outside the English alphabet turn into nonsense. You have probably seen something like this in an old e-mail. Here we write the file as UTF-8 and first read it with <code>latin-1</code>, an older encoding that uses one byte for every character:</p>
[[py]]
with open("order.txt", "w", encoding="utf-8") as file:
    file.write("café")
with open("order.txt", encoding="latin-1") as file:
    print(file.read())
with open("order.txt", encoding="utf-8") as file:
    print(file.read())
[[/py]]
<p>If you do not name an encoding, the choice may depend on the settings of the computer. The program then works for you and fails for a friend. Make it a habit to write <code>encoding="utf-8"</code>.</p>
<h3>Where does Python look?</h3>
<p>If you give only a name, Python looks in the <strong>working folder</strong>, that is, the folder from which the program was started. It is often a different folder from the one with your <code>.py</code> file. When Python cannot find a file that you can clearly see, this is the first thing to check. To reach another folder, write a path such as <code>"data/planets.txt"</code>. Forward slashes are fine on Windows too.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Copying a Windows path into a string: <code>"C:\\data\\new.txt"</code>. Inside a string <code>\\n</code> is a new line, so Python looks for a file with a very strange name. Use <code>"C:/data/new.txt"</code>.</p></div>
'''),
('CSV files', '''
<h3>A table as plain text</h3>
<p>If you save a spreadsheet as <strong>CSV</strong> (comma-separated values) and open it in a text editor, you can read it. Each row is a line, commas separate the columns, and the first line usually holds the names of the columns. Because the format is so simple, almost every program that deals with tables understands it.</p>
<p>It is tempting to read such a file with <code>split(",")</code>. That works until a value contains a comma. CSV puts quotation marks around such a value, but <code>split</code> knows nothing about them. The <code>csv</code> module does. It comes with Python, and the line <code>import csv</code> makes it available; Chapter 10 explains modules properly.</p>
[[py]]
import csv
line = '"Me, Myself",A. Reader,2020'
print(line.split(","))
print(next(csv.reader([line])))
[[/py]]
<p>You give <code>csv.reader</code> a list of lines or an open file, and it hands you the rows one by one. Here there is only one row, and <code>next</code> asks for it.</p>
<h3>Writing and reading</h3>
[[py]]
import csv
rows = [["title", "year"], ["Dracula", 1897], ["Me, Myself", 2020]]
with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    for row in rows:
        writer.writerow(row)

with open("books.csv", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)
[[/py]]
<p><code>writerow</code> makes a line from a list and adds quotation marks where they are necessary. Look closely at what comes back. We wrote the number 1897 and got the string <code>'1897'</code>, because a CSV file does not record types. Converting is your job.</p>
<p>And what is <code>newline=""</code> for? It tells <code>open</code> not to touch the line endings, because the <code>csv</code> module takes care of them itself. If you leave it out, files written on Windows have an empty line after every row.</p>
<h3>Rows as dictionaries</h3>
<p>Column numbers are hard to read and easy to get wrong. <code>DictReader</code> uses the first line of the file as keys and gives you each row as a dictionary, so you can write <code>row["max"]</code>. The program keeps working if someone adds or moves a column.</p>
[[py]]
import csv
with open("weather.csv", "w", newline="", encoding="utf-8") as file:
    file.write("city,min,max\\nOslo,-4,3\\nRome,8,17\\n")

with open("weather.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        middle = (int(row["min"]) + int(row["max"])) / 2
        print(row["city"], middle)
[[/py]]
<p>In much of Europe the comma is the decimal sign, and spreadsheet programs there often put semicolons between the columns. You can read such a file with <code>csv.reader(file, delimiter=";")</code>. A number like <code>4,25</code> needs one more step: <code>float(text.replace(",", "."))</code>.</p>
<p>Excel may show strange characters instead of accented letters when it opens a CSV file in UTF-8. Write the file with <code>encoding="utf-8-sig"</code>, and Python puts a small mark at the beginning that tells Excel which encoding to use. Files that Excel itself saves as “CSV UTF-8” start with the same mark. Read them with <code>"utf-8-sig"</code> too, or the mark ends up in the name of the first column.</p>
'''),
('Catching errors', '''
<h3>try and except</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 9.2</span>
<p>An <strong>exception</strong> is an event that interrupts a running program because something could not be done. If no part of the program catches it, the program ends with an error message.</p></div>
<p>Imagine a ticket machine that breaks down whenever somebody types “lots”. The sensible reaction is to ask again. In Python you put the line that may fail in a <code>try</code> block and the reaction in an <code>except</code> block:</p>
[[py girdi="lots|3"]]
while True:
    try:
        count = int(input("How many tickets? "))
        break
    except ValueError:
        print("Please type a whole number.")
print("That is", count * 12, "euros.")
[[/py]]
<p>With the first answer, <code>int</code> raises a <code>ValueError</code>. Python leaves the <code>try</code> block immediately, so it never gets to <code>break</code>, and the loop asks again. With the second answer nothing goes wrong. Python skips the <code>except</code> block, and <code>break</code> ends the loop.</p>
<h3>Different kinds of error</h3>
<p>You can write several <code>except</code> blocks. Python goes through them from top to bottom and uses the first one that fits. The word <code>as</code> gives the exception a name, and if you print it, you see the explanation.</p>
[[py]]
def share(cake, people):
    try:
        return float(cake) / float(people)
    except ValueError as error:
        print("Not a number:", error)
    except ZeroDivisionError:
        print("Nobody came!")

print(share("6", "4"))
print(share("6", "two"))
print(share("6", "0"))
[[/py]]
<p>In the last two calls the function reaches its end without a <code>return</code>, which is why you see <code>None</code>. If the reaction is the same for several errors, list them in parentheses: <code>except (ValueError, ZeroDivisionError):</code>.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 9.2: Exceptions that programs often catch.</caption>
<thead><tr><th scope="col">Exception</th><th scope="col">What happened</th><th scope="col">Example</th></tr></thead><tbody>
<tr><th scope="row"><code>ValueError</code></th><td>Right type, impossible value</td><td><code>int("ten")</code></td></tr>
<tr><th scope="row"><code>KeyError</code></th><td>No such key in the dictionary</td><td><code>{}["a"]</code></td></tr>
<tr><th scope="row"><code>IndexError</code></th><td>No such position in the list</td><td><code>[1, 2][5]</code></td></tr>
<tr><th scope="row"><code>ZeroDivisionError</code></th><td>Division by zero</td><td><code>10 / 0</code></td></tr>
<tr><th scope="row"><code>FileNotFoundError</code></th><td>No such file</td><td><code>open("nofile.txt")</code></td></tr>
<tr><th scope="row"><code>PermissionError</code></th><td>You may not use this file</td><td>writing to a protected file</td></tr>
</tbody></table></div>
<h3>else and finally</h3>
<p>Two more blocks are possible. <code>else</code> runs when the <code>try</code> block has finished without an exception, so you can keep the <code>try</code> block down to the one risky line. <code>finally</code> runs at the end no matter what happened, and it is the place for tidying up.</p>
[[py]]
for text in ["42", "forty"]:
    try:
        n = int(text)
    except ValueError:
        print(text, "is not a number")
    else:
        print("got", n)
    finally:
        print("finished")
[[/py]]
<p>With files you will rarely write <code>finally</code>, since <code>with</code> already does the tidying up.</p>
<h3>Missing files</h3>
<p>This is what you see when a file is not there. The number in square brackets comes from the operating system and can be different on your computer.</p>
[[py hata]]
with open("missing.txt", encoding="utf-8") as file:
    print(file.read())
[[/py]]
<p>Sometimes that is no reason to stop. A program that keeps a to-do list has no file yet on the first day, and an empty list is the right way to begin:</p>
[[py]]
def read_lines(name):
    try:
        with open(name, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        print("There is no", name, "yet. Starting with an empty list.")
        return []

tasks = read_lines("missing.txt")
print(tasks)
[[/py]]
<p>Exceptions come in families. <code>FileNotFoundError</code> and <code>PermissionError</code> are both kinds of <code>OSError</code>, and <code>except OSError</code> catches either. (Chapter 11 shows how one type can be a special kind of another.) If you use a general and a special type together, put the special one first. Otherwise the general one takes everything and the special one never gets its turn.</p>
'''),
('Raising errors, and catching the right ones', '''
<h3>raise</h3>
<p>What should a function do when it is given a value that makes no sense? Printing a message is not enough. The code that called the function cannot read the screen, so it would go on with a wrong result. The function should raise an exception:</p>
[[py]]
def average(marks):
    if not marks:
        raise ValueError("there are no marks")
    for m in marks:
        if m < 0 or m > 10:
            raise ValueError(f"impossible mark: {m}")
    return sum(marks) / len(marks)

for marks in [[7, 9], [], [8, 85]]:
    try:
        print(average(marks))
    except ValueError as error:
        print("Problem:", error)
[[/py]]
<p><code>raise</code> ends the function at that point, and no value is returned. There is usually a built-in type that fits: <code>ValueError</code> for a bad value, <code>TypeError</code> for a value of the wrong type. Put the bad value into the message. Whoever has to find the mistake will be grateful, and it may well be you.</p>
<h3>How an exception travels</h3>
<p>If a function does not catch an exception, the function ends and the exception goes to the code that called it. If that code does not catch it either, it goes up another level. When there are no levels left, the program stops. The lines you see in the error message are the route:</p>
[[py hata]]
def square(text):
    return int(text) ** 2

def sum_of_squares(texts):
    return sum([square(t) for t in texts])

print(sum_of_squares(["3", "4"]))
print(sum_of_squares(["3", "x"]))
[[/py]]
<p>So you do not have to catch an error where it happens. Catch it where you know what to do about it. The function <code>square</code> cannot decide whether a bad value should be skipped or whether the user should be asked again. The program that uses it can.</p>
<h3>Check first, or try and catch?</h3>
<p>You can often choose. To avoid dividing by zero, you could test the number with <code>if</code> before you divide, or you could divide and catch the exception. When the test is short and obvious, as it is here, <code>if</code> is easier to read. But how would you test whether a text can be turned into a number? You would have to think of minus signs, decimal points and spaces. It is simpler to call <code>float</code> and see.</p>
<p>For files, trying is also safer. Between the moment you check that a file exists and the moment you open it, another program may delete it.</p>
<h3>Do not catch too much</h3>
<p>An <code>except</code> without a type catches everything, including your own typing mistakes:</p>
[[py]]
price = "45"
try:
    print(int(prise) * 2)
except:
    print("bad price")
[[/py]]
<p>The price is fine. The name is wrong, and the program sends you looking in the wrong place. With <code>except ValueError:</code> the <code>NameError</code> would have appeared, together with the line number. A program that stops is annoying, but a program that hides its mistakes is worse.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Putting the whole program in one <code>try</code> block with <code>except: pass</code> at the end. The word <code>pass</code> means “do nothing”, so every error vanishes without a trace while its cause is still there. Keep the block short and name the error you expect.</p></div>
'''),
('Putting it together', '''
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 9.1: A week of steps</span>
<p>A watch writes the number of steps for each day into a CSV file. Some days are missing or damaged. The program calculates the average of the good days and tells us about the others:</p>
[[py]]
import csv
with open("steps.csv", "w", newline="", encoding="utf-8") as file:
    file.write("Mon,8200\\nTue,battery empty\\nWed,10400\\nThu\\n")

steps = []
with open("steps.csv", newline="", encoding="utf-8") as file:
    for number, row in enumerate(csv.reader(file), start=1):
        try:
            steps.append(int(row[1]))
        except ValueError:
            print(f"Line {number}: not a number ({row[1]})")
        except IndexError:
            print(f"Line {number}: no value at all")
if steps:
    print(f"Average of {len(steps)} days:", sum(steps) / len(steps))
[[/py]]
<p>The <code>try</code> block is inside the loop, so each line gets its own chance. If you moved it outside, the first bad line would end the reading, and Wednesday would be lost. The test <code>if steps:</code> protects the last line, because with no good days at all we would divide by zero.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 9.2: From one file to another</span>
<p>Many useful programs read a file, work something out and write a new file. This one adds up the working hours of each person, using the counting pattern from Chapter 8:</p>
[[py]]
import csv
with open("hours.csv", "w", newline="", encoding="utf-8") as file:
    file.write("name,hours\\nEmma,6\\nTom,4.5\\nEmma,3\\nTom,2\\n")

totals = {}
with open("hours.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        name = row["name"]
        totals[name] = totals.get(name, 0) + float(row["hours"])

with open("totals.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "total"])
    for name, total in totals.items():
        writer.writerow([name, total])

with open("totals.csv", encoding="utf-8") as file:
    print(file.read())
[[/py]]
<p>The results go into a second file. You could write them over the first one, but then a mistake in the program would destroy your data. Keep the original, at least until you trust the result.</p></div>
'''),
('Summary', '''
<ul>
<li><code>open</code> opens a file and <code>with</code> closes it at the end of the block. Without a mode, the file is opened for reading.</li>
<li>Mode <code>"w"</code> wipes out what was there, and <code>"a"</code> adds to it. <code>write</code> does not add new lines.</li>
<li>Loop over a file to get its lines. Each one ends in <code>\\n</code>, except perhaps the last.</li>
<li>Always name the encoding of a text file: <code>encoding="utf-8"</code>.</li>
<li><code>csv.reader</code> gives you lists and <code>csv.DictReader</code> gives you dictionaries. The values are strings in both cases.</li>
<li>An <code>except</code> block catches only the types it names. <code>else</code> is for the case without errors, and <code>finally</code> runs every time.</li>
<li><code>raise</code> reports a problem. An exception that nobody catches moves up from caller to caller and finally stops the program.</li>
</ul>
'''),
]
DENE = [
('<p>What is in the file when this program ends?</p>[[py yalniz]]\nfor day in ["Mon", "Tue", "Wed"]:\n    with open("d.txt", "w", encoding="utf-8") as file:\n        file.write(day)\n[[/py]]',
 '<p>Only <code>Wed</code>. The file is opened again in every step, and mode <code>"w"</code> empties it each time. Open it once before the loop, or use mode <code>"a"</code>, and all three days will be there.</p>'),
('<p>How would you find the longest line in a text file?</p>',
 '[[py]]\nwith open("poem.txt", "w", encoding="utf-8") as file:\n    file.write("a short one\\na much longer line\\nthe end\\n")\n\nlongest = ""\nwith open("poem.txt", encoding="utf-8") as file:\n    for line in file:\n        line = line.rstrip("\\n")\n        if len(line) > len(longest):\n            longest = line\nprint(longest, len(longest))\n[[/py]]<p>Remove the <code>\\n</code> before you measure, or every length will be one too large.</p>'),
('<p>What does this program print?</p>[[py yalniz]]\ntry:\n    numbers = [10, 20]\n    print(numbers[1])\n    print(numbers[2])\n    print("done")\nexcept IndexError:\n    print("no such item")\n[[/py]]',
 '<p>It prints <code>20</code> and then <code>no such item</code>. What was printed before the error stays on the screen. The line with <code>"done"</code> comes after the error and is skipped.</p>'),
('<p>Write a function <code>read_month(text)</code> that returns a whole number from 1 to 12 and raises an exception for anything else.</p>',
 '[[py]]\ndef read_month(text):\n    month = int(text)\n    if not 1 <= month <= 12:\n        raise ValueError(f"no such month: {month}")\n    return month\n\nfor t in ["7", "13", "May"]:\n    try:\n        print(read_month(t))\n    except ValueError as error:\n        print("Problem:", error)\n[[/py]]<p>For <code>"May"</code> you do not need a test of your own, because <code>int</code> raises a <code>ValueError</code> by itself. Using the same type for the range check means that the caller needs only one <code>except</code>.</p>'),
('<p>Someone writes <code>except Exception:</code> first and <code>except ValueError:</code> below it. Why is the second block useless?</p>',
 '<p>Almost every error is a kind of <code>Exception</code>, and <code>ValueError</code> is no different. Python takes the first block that fits, so the second is never reached. Put special types above general ones.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Input and Output”, <a href="https://docs.python.org/3/tutorial/inputoutput.html">docs.python.org/3/tutorial/inputoutput.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, “Errors and Exceptions”, <a href="https://docs.python.org/3/tutorial/errors.html">docs.python.org/3/tutorial/errors.html</a>.',
    'Python Software Foundation, <em>csv — CSV File Reading and Writing</em>, <a href="https://docs.python.org/3/library/csv.html">docs.python.org/3/library/csv.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

W, R, C, E, V = 'Writing files', 'Reading files', 'CSV files', 'Catching errors', 'Raising errors'
SORULAR = [
dict(tur='mc', konu=W, ad='Choosing a Mode', soru='<p class="dsq-q">A program should add one line to the same log file every time it runs. Which mode do you need?</p>',
     sik=['<code>"a"</code>', '<code>"r"</code>', '<code>"w"</code>', '<code>"x"</code>'], dogru=0,
     neden='<code>"a"</code> keeps the old lines and adds the new one at the end. <code>"w"</code> would delete them, <code>"x"</code> fails if the file exists, and <code>"r"</code> cannot write.'),
dict(tur='klasik', konu=W, ad='Why with?', soru='<p class="dsq-q">You could call <code>open</code> at the start and <code>close</code> at the end. Why is <code>with</code> the better choice?</p>',
     cevap='<p>If an error happens between <code>open</code> and <code>close</code>, the program never gets to <code>close</code> and the file stays open. <code>with</code> closes it however the block ends.</p><p>It matters because Python keeps the last things you wrote in memory for a while. In a file that is never closed, they may be missing.</p>'),
dict(tur='kod', konu=W, ad='Saving the Bill', soru='<p class="dsq-q">The bill should go into a file. What is wrong here, and how would you repair it?</p>[[py hata]]\nprices = [4.5, 8.0]\nwith open("bill.txt", "w", encoding="utf-8") as file:\n    file.write("Total: ")\n    file.write(sum(prices))\n[[/py]]',
     cevap='<p>Unlike <code>print</code>, <code>write</code> does not turn a number into text. It accepts a string and nothing else.</p><p>An f-string does the conversion, and you can add the new line at the same time:</p><pre>file.write(f"Total: {sum(prices)}\\n")</pre>'),
dict(tur='kod', konu=R, ad='Reading Twice', soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nwith open("s.txt", "w", encoding="utf-8") as file:\n    file.write("one\\ntwo\\n")\nwith open("s.txt", encoding="utf-8") as file:\n    first = file.readline()\n    second = file.read()\n    third = file.read()\nprint(len(first), repr(second), repr(third))\n[[/py]]',
     cevap="<pre>4 'two\\n' ''</pre><ul><li><code>readline</code> keeps the new line, so the first string has three letters and <code>\\n</code>.</li><li>Each call goes on where the last one stopped. For the third call nothing is left.</li></ul>"),
dict(tur='klasik', konu=R, ad='Names from a Guest List', soru='<p class="dsq-q">A text file has one name on each line. Write a function <code>names_with(file_name, letter)</code> that returns a list of the names starting with that letter.</p>',
     cevap='[[py]]\ndef names_with(file_name, letter):\n    found = []\n    with open(file_name, encoding="utf-8") as file:\n        for line in file:\n            if line.startswith(letter):\n                found.append(line.strip())\n    return found\n\nwith open("guests.txt", "w", encoding="utf-8") as file:\n    file.write("Maya\\nLeo\\nMartin\\n")\nprint(names_with("guests.txt", "M"))\n[[/py]]<p>The loop looks at one line at a time and keeps only what it needs. Without <code>strip</code>, each name in the list would end with <code>\\n</code>.</p>'),
dict(tur='mc', konu=C, ad='A Row from a CSV File', soru='<p class="dsq-q">A line in the file is <code>Oslo,3</code>. What does <code>csv.reader</code> give you for it?</p>',
     sik=['<code>["Oslo", 3]</code>', '<code>"Oslo,3"</code>', '<code>["Oslo", "3"]</code>', '<code>("Oslo", 3)</code>'], dogru=2,
     neden='Each row is a list, and every value in it is a string. Use <code>int</code> or <code>float</code> if you want to calculate.'),
dict(tur='klasik', konu=C, ad='Why Not split?', soru='<p class="dsq-q">When does <code>line.split(",")</code> give a wrong result for a CSV line?</p>',
     cevap='<p>When a value has a comma inside it. The line <code>"Paris, Texas",1984</code> has two columns, but <code>split</code> makes three pieces and leaves the quotation marks in the text.</p><p><code>csv.reader</code> knows that a comma between quotation marks is part of the value, and it removes the marks.</p>'),
dict(tur='kod', konu=C, ad='The Longest Stay', yan=True, soru='<p class="dsq-q"><code>csv.DictReader</code> also accepts a list of lines. What does this program print?</p>[[py yalniz]]\nimport csv\nlines = ["city,days", "Rome,9", "Oslo,11"]\ndays = []\nfor row in csv.DictReader(lines):\n    days.append(row["days"])\nprint(len(days))\nprint(max(days))\nwhole = [int(n) for n in days]\nprint(max(whole))\n[[/py]]',
     cevap='<pre>2\n9\n11</pre><ul><li>The first line is the header, so there are only two rows of data.</li><li>The values are strings, and strings are compared character by character. <code>"9"</code> comes after <code>"11"</code> because 9 comes after 1.</li><li>After <code>int</code> they are compared as numbers.</li></ul>'),
dict(tur='iz', konu=E, ad='Which Lines Run?', soru='<p class="dsq-q">What does the program print, and in what order?</p>',
     kod='[[iz]]\nages = {"Tom": 19}\ntry:\n    x = ages["Ben"]  #: There is no Ben, so this raises an exception.\n    print("A")\nexcept KeyError:  #: The type fits, and this block runs.\n    print("B")  #: The error has been dealt with.\nfinally:\n    print("C")  #: This runs with or without an error.\nprint("D")  #: The program goes on as usual.\n[[/iz]]'),
dict(tur='mc', konu=E, ad='The else Block', soru='<p class="dsq-q">When does the <code>else</code> block of a <code>try</code> statement run?</p>',
     sik=['When none of the <code>except</code> blocks fits', 'In every case, after all the other blocks', 'Right after an error has been caught', 'When <code>try</code> finishes with no error'], dogru=3,
     neden='<code>else</code> is for the case in which nothing went wrong. The block that always runs is <code>finally</code>.'),
dict(tur='kod', konu=E, ad='Catching Too Much', yan=True, soru='<p class="dsq-q">This program says <code>bad data</code>, although the data is fine. What is the real error, and why do you not see it?</p>[[py]]\ndata = ["3", "4"]\ntry:\n    total = 0\n    for d in data:\n        total += int(d)\n    print(totl)\nexcept:\n    print("bad data")\n[[/py]]',
     cevap='<p>The last line of the <code>try</code> block says <code>totl</code>, a name that does not exist. That is a <code>NameError</code>, and an <code>except</code> without a type catches it like any other.</p><p>With <code>except ValueError:</code> the program would stop and show you the wrong name and its line.</p>'),
dict(tur='mc', konu=V, ad='After raise', soru='<p class="dsq-q">A function reaches the line <code>raise ValueError("negative")</code>. What happens?</p>',
     sik=['The function returns the string <code>"negative"</code>', 'The function ends and its caller gets the exception', 'The message is printed and the next line runs', 'The function ends and returns <code>None</code>'], dogru=1,
     neden='Nothing after <code>raise</code> runs and no value is returned. The exception moves up through the callers until one of them catches it.'),
dict(tur='kod', konu=V, ad='Who Catches It?', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ndef inner(n):\n    if n > 9:\n        raise ValueError("too big")\n    return n + 1\n\ndef outer(n):\n    s = inner(n)\n    print("outer:", s)\n\ntry:\n    outer(5)\n    outer(50)\nexcept ValueError as e:\n    print("Problem:", e)\n[[/py]]',
     cevap='<pre>outer: 6\nProblem: too big</pre><p>In the second call <code>inner</code> raises an exception. <code>outer</code> does not catch it, so it ends before its own <code>print</code>. The <code>try</code> statement at the bottom catches it.</p>'),
dict(tur='klasik', konu=E, ad='Inside or Outside the Loop?', soru='<p class="dsq-q">A file has a thousand lines and three of them are damaged. Does it matter whether <code>try</code> is inside the loop or around it?</p>',
     cevap='<p><strong>Around the loop:</strong> the first damaged line ends the loop, and you lose everything after it.</p><p><strong>Inside the loop:</strong> you lose only the three bad lines. Print them, so that the user knows the result does not include them.</p>'),
]
