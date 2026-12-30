OZET = {
    'sunum': 'Slides for Chapter 10 of Programming with Python: your own modules, math, random, datetime, json and pathlib, pip and virtual environments.',
    'not': 'Lecture notes for Chapter 10 of Programming with Python: import, your own modules, math, random, datetime, json, pathlib, pip and virtual environments.',
    'soru': 'Study questions for Chapter 10 of Programming with Python: import, __name__, math, random, datetime, json, pathlib and pip, all with answers.',
}
KONULAR = ['Modules and import', 'Your own modules', 'math and random', 'datetime', 'json', 'pathlib and more', 'Packages and pip']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>import</strong><p>Know the different ways to import a module and when to use which.</p></div>
  <div class="ds-deck__card"><strong>Your own modules</strong><p>Move functions to a file of their own and use them in other programs.</p></div>
  <div class="ds-deck__card"><strong>The standard library</strong><p>Work with <code>math</code>, <code>random</code>, <code>datetime</code>, <code>json</code> and <code>pathlib</code>.</p></div>
  <div class="ds-deck__card"><strong>Packages</strong><p>Set up a virtual environment and install packages with <code>pip</code>.</p></div>
</div>'''),
('Modules and import', 'What Is a Module?', '', '''
<ul>
  <li>A <strong>module</strong> is a Python file with functions and values that other programs can use.</li>
  <li><code>import</code> runs the module and gives you access to what it defines.</li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Kind</th><th>Where it comes from</th><th>Examples</th></tr></thead>
  <tbody>
    <tr><td><strong>Standard library</strong></td><td>It is installed together with Python</td><td><code>math</code>, <code>json</code>, <code>csv</code></td></tr>
    <tr><td><strong>Your own</strong></td><td>You write a <code>.py</code> file in the same folder</td><td><code>prices.py</code></td></tr>
    <tr><td><strong>Third-party</strong></td><td>You install it with <code>pip</code></td><td><code>numpy</code>, <code>pandas</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Splitting a long program into modules makes each part easier to read, to test and to use again somewhere else.</div>'''),
('Modules and import', 'Ways to Import', '', '''
[[py]]
import math
import datetime as dt
from random import seed, choice

print(math.sqrt(81), math.pi)
print(dt.date(2027, 5, 1))
seed(4)
print(choice(["heads", "tails"]))
[[/py]]
<ul style="margin-top:12px">
  <li><code>import math</code>: you write <code>math.</code> in front of each name, so a reader can see where it comes from.</li>
  <li><code>import ... as</code>: the module gets a shorter name.</li>
  <li><code>from ... import</code>: you take only the names you want and use them without a prefix. We come to these two on the slide about <code>random</code>.</li>
  <li><code>from math import *</code> takes everything. Avoid it, because it can silently replace names of your own.</li>
</ul>'''),
('Your own modules', 'A Program in Two Files', '', '''
<div class="py-cols">
<div><h3>prices.py</h3>
<pre class="is-tight">"""Helpers for shop prices."""
VAT = 0.2

def with_tax(price):
    """Add VAT to a net price."""
    return price * (1 + VAT)

def discount(price, percent):
    return price * (1 - percent / 100)</pre></div>
<div><h3>shop.py</h3>
<pre class="is-tight">import prices

total = prices.with_tax(50)
print(f"{total:.2f}")
print(prices.discount(80, 25))
print(prices.VAT)</pre>
<pre class="is-tight py-out" aria-label="Output">60.00
60.0
0.2</pre></div>
</div>
<ul style="margin-top:14px">
  <li>The name of the module is the name of the file without <code>.py</code>.</li>
  <li>If both files are in the same folder, nothing else is needed.</li>
  <li>However many times a program imports a module, its code runs only once.</li>
  <li>The string at the top is the docstring of the module. <code>help(prices)</code> shows it.</li>
</ul>'''),
('Your own modules', 'The Variable __name__', '', '''
<pre class="is-tight">def double(n):
    return 2 * n

if __name__ == "__main__":
    print("Test:", double(21))</pre>
<table class="ds-deck__table" style="margin-top:14px">
  <thead><tr><th>How the file is used</th><th>Value of <code>__name__</code></th><th>The if block</th></tr></thead>
  <tbody>
    <tr><td><code>python tools.py</code></td><td><code>"__main__"</code></td><td>runs</td></tr>
    <tr><td><code>import tools</code></td><td><code>"tools"</code></td><td>is skipped</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Python sets <code>__name__</code> in every module. You never assign it yourself.</li>
  <li>With this test, one file can be both a program and a module.</li>
  <li>Without it, everybody who imports the file would see the test output.</li>
</ul>'''),
('math and random', 'The math Module', '', '''
[[py]]
import math
print(math.sqrt(10), math.hypot(5, 12))
print(math.floor(-1.2), math.ceil(-1.2), int(-1.2))
print(math.factorial(6), math.gcd(24, 36))
print(round(math.cos(math.radians(60)), 4))
print(math.isclose(1.1 + 2.2, 3.3))
[[/py]]
<ul style="margin-top:12px">
  <li><code>floor</code> goes down and <code>ceil</code> goes up. <code>int</code> just cuts off the decimals.</li>
  <li>Angles are in <strong>radians</strong>, so convert degrees with <code>radians</code> first.</li>
  <li><code>isclose</code> compares two floats and forgives a tiny difference.</li>
  <li><code>hypot(5, 12)</code> is the longest side of a right triangle with sides 5 and 12, <code>factorial(6)</code> is 6!, and <code>gcd</code> is the greatest common divisor.</li>
</ul>'''),
('math and random', 'The random Module', '', '''
[[py]]
import random
random.seed(11)
print(random.randint(1, 6), random.random())
snacks = ["apple", "nuts", "cake", "crisps"]
print(random.choice(snacks))
print(random.sample(snacks, 2))
random.shuffle(snacks)
print(snacks)
[[/py]]
<ul style="margin-top:12px">
  <li><code>randint(1, 6)</code> can give both 1 and 6. <code>random()</code> gives a float from 0 up to, but not including, 1.</li>
  <li><code>choice</code> picks one item and <code>sample</code> picks several without repeating. <code>shuffle</code> mixes the list itself.</li>
  <li>After <code>seed</code> with the same number, you always get the same “random” results.</li>
</ul>'''),
('datetime', 'Working with Dates', '', '''
[[py]]
from datetime import date, timedelta
today = date(2026, 12, 29)
trip = date(2027, 2, 14)
print((trip - today).days, "days to go")
print(today + timedelta(weeks=2))
print(f"{trip:%d %B %Y}", trip.weekday())
print(date.fromisoformat("2027-02-14") == trip)
[[/py]]
<ul style="margin-top:12px">
  <li>A <code>date</code> has a year, a month and a day. A <code>datetime</code> also has a time.</li>
  <li>Subtract two dates and you get a <code>timedelta</code>, a length of time. You can also add one to a date.</li>
  <li><code>%d</code> is the day, <code>%B</code> the name of the month and <code>%Y</code> the year. <code>fromisoformat</code> reads a date written as year-month-day.</li>
  <li><code>weekday()</code> counts from 0 for Monday to 6 for Sunday.</li>
  <li><code>date.today()</code> gives the current date. We use a fixed one here.</li>
</ul>'''),
('datetime', 'The First Monday of the Year', 'Step by step', '''
[[iz]]
from datetime import date, timedelta
day = date(2027, 1, 1)  #: 1 January 2027 is a Friday, so <code>weekday()</code> is 4.
while day.weekday() != 0:  #: Go on until it is Monday.
    day += timedelta(days=1)  #: Move to the next day.
print(day)  #: This is the first Monday.
[[/iz]]'''),
('json', 'The JSON Format', '', '''
[[py]]
import json
film = {"title": "Amélie", "votes": (9, 8), "seen": None}
text = json.dumps(film, ensure_ascii=False)
print(text)
back = json.loads(text)
print(back["votes"], back["seen"])
[[/py]]
<ul style="margin-top:12px">
  <li><strong>JSON</strong> stores nested data as text. Programs written in different languages use it to exchange data.</li>
  <li><code>dumps</code> turns Python data into text, and <code>loads</code> turns the text back into data.</li>
  <li><code>None</code> becomes <code>null</code> and <code>True</code> becomes <code>true</code>. A tuple comes back as a list.</li>
  <li>Without <code>ensure_ascii=False</code>, the letter é would be written as <code>\\u00e9</code>.</li>
</ul>'''),
('json', 'JSON Files', '', '''
[[py]]
import json
game = {"player": "Tom", "level": 7, "bag": ["map", "rope"]}
with open("save.json", "w", encoding="utf-8") as file:
    json.dump(game, file, indent=2)

with open("save.json", encoding="utf-8") as file:
    loaded = json.load(file)
loaded["bag"].append("torch")
print(loaded)
[[/py]]
<ul style="margin-top:12px">
  <li>The names with an <code>s</code>, <code>dumps</code> and <code>loads</code>, work with strings. <code>dump</code> and <code>load</code> work with files.</li>
  <li><code>indent=2</code> spreads the text over several lines, which is easier on the eye.</li>
  <li>Choose CSV for flat tables and JSON for nested data. JSON also remembers which values are numbers.</li>
</ul>'''),
('pathlib and more', 'Files and Folders with pathlib', '', '''
[[py]]
from pathlib import Path

diary = Path("diary")
diary.mkdir(exist_ok=True)
for name in ["tuesday.txt", "monday.txt", "costs.csv"]:
    (diary / name).write_text("Draft", encoding="utf-8")

for path in sorted(diary.glob("*.txt")):
    print(path.name, path.stem, path.suffix)
print((diary / "friday.txt").exists())
[[/py]]
<ul style="margin-top:12px">
  <li>A <code>Path</code> stands for a file or a folder. The <code>/</code> joins its parts.</li>
  <li><code>name</code> is the file name, <code>stem</code> the name without its ending, and <code>suffix</code> the ending.</li>
  <li><code>glob("*.txt")</code> finds the files whose names match the pattern.</li>
  <li><code>write_text</code> and <code>read_text</code> open the file, do the job and close it.</li>
</ul>'''),
('pathlib and more', 'More from the Standard Library', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Module</th><th>What it is for</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td><code>collections</code></td><td>Counting, extra data types</td><td><code>Counter("level")</code></td></tr>
    <tr><td><code>statistics</code></td><td>Mean, median, deviation</td><td><code>median([3, 9, 4])</code></td></tr>
    <tr><td><code>secrets</code></td><td>Passwords, secret codes</td><td><code>token_hex(8)</code></td></tr>
    <tr><td><code>time</code></td><td>Measuring time, waiting</td><td><code>perf_counter()</code></td></tr>
    <tr><td><code>re</code></td><td>Finding patterns in text (here, numbers)</td><td><code>findall("[0-9]+", text)</code></td></tr>
    <tr><td><code>sqlite3</code></td><td>A database in a single file</td><td><code>connect("shop.db")</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>You will find the complete list at docs.python.org/3/library.</li>
  <li><code>dir(module)</code> lists the names in a module, and <code>help(module.name)</code> explains one of them.</li>
</ul>'''),
('Packages and pip', 'Installing Packages with pip', '', '''
<ul>
  <li>Packages that do not come with Python are published on <strong>PyPI</strong>, at pypi.org.</li>
  <li><strong>pip</strong> downloads a package together with everything it needs. You type these commands at the command line, not inside Python:</li>
</ul>
<pre class="is-tight">python -m pip install pandas
python -m pip list
python -m pip install --upgrade pandas
python -m pip uninstall pandas</pre>
<ul style="margin-top:14px">
  <li>Starting with <code>python -m</code> makes sure that the package goes to the Python you are using.</li>
  <li>Some packages have two names. You install <code>scikit-learn</code>, but you import <code>sklearn</code>.</li>
</ul>
<div class="ds-deck__callout">Anyone can upload a package to PyPI. Check the spelling of the name first, because harmful packages sometimes hide behind a name that is one letter different.</div>'''),
('Packages and pip', 'Virtual Environments', '', '''
<ul>
  <li>A <strong>virtual environment</strong> is a folder that holds the packages of one project, so two projects can use different versions of the same package.</li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>To do this</th><th>Type this</th></tr></thead>
  <tbody>
    <tr><td>Create it</td><td><code>python -m venv .venv</code></td></tr>
    <tr><td>Activate it (Windows, PowerShell)</td><td><code>.venv\\Scripts\\Activate.ps1</code></td></tr>
    <tr><td>Activate it (macOS, Linux)</td><td><code>source .venv/bin/activate</code></td></tr>
    <tr><td>Save the list of packages</td><td><code>python -m pip freeze &gt; requirements.txt</code></td></tr>
    <tr><td>Install everything on a list</td><td><code>python -m pip install -r requirements.txt</code></td></tr>
    <tr><td>Leave it</td><td><code>deactivate</code></td></tr>
  </tbody>
</table>
<p style="margin-top:14px">While it is active, you see <code>(.venv)</code> at the start of the line. Do not send the <code>.venv</code> folder to other people. Send <code>requirements.txt</code>, and they can build their own.</p>'''),
('Packages and pip', 'Putting It Together: Birthdays', '', '''
[[py]]
import json
from datetime import date
text = '{"Emma": "2004-03-08", "Tom": "2005-01-17"}'
today = date(2026, 12, 29)
for name, born in json.loads(text).items():
    birth = date.fromisoformat(born)
    party = date(2027, birth.month, birth.day)
    age = party.year - birth.year
    print(name, "turns", age, "in", (party - today).days, "days")
[[/py]]
<p style="margin-top:12px">JSON has no type for dates. The usual solution is to store them as text in the form <code>year-month-day</code> and to convert them after loading.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>A module is a Python file. <code>import</code> runs it once and gives you its names.</li>
  <li>The block under <code>if __name__ == "__main__":</code> runs only when you start the file directly.</li>
  <li>Use <code>math</code> for calculations, <code>random</code> for chance and <code>datetime</code> for the calendar.</li>
  <li><code>json</code> turns nested data into text or a file, and back again.</li>
  <li><code>pathlib</code> joins paths and finds the files in a folder.</li>
  <li><code>pip</code> installs packages, and a virtual environment keeps them inside one project.</li>
  <li>Never call your own file <code>random.py</code>. Python would import it in place of the real module.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Modules” and “Virtual Environments and Packages”, docs.python.org/3/tutorial.</li>
  <li>Python Software Foundation, <em>The Python Standard Library</em>, docs.python.org/3/library.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Somebody has already written much of the code you need. Square roots, dice, calendars and common file formats all come with Python, in files called modules. This chapter shows how to import them, and how to write modules of your own once a program gets too long for one file. Then we take a tour of five modules that you will use often: <code>math</code>, <code>random</code>, <code>datetime</code>, <code>json</code> and <code>pathlib</code>. At the end you will learn how to install packages that other people have published, and how to keep them from getting in each other\'s way.'
CIKTILAR = [
    ('import', 'Tell the ways of importing apart and choose a suitable one.'),
    ('Your own modules', 'Put functions in a separate file, and explain what the <code>__name__</code> test is for.'),
    ('The standard library', 'Write small programs with <code>math</code>, <code>random</code>, <code>datetime</code>, <code>json</code> and <code>pathlib</code>.'),
    ('Packages', 'Create a virtual environment, install packages with <code>pip</code> and share the list with others.'),
]
NOT = [
('Modules and import', '''
<h3>What is a module?</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 10.1</span>
<p>A <strong>module</strong> is a Python file whose functions, values and classes (Chapter 11) can be used in other programs. A <strong>package</strong> is a folder that groups several modules under one name. What you install with <code>pip</code> is called a package too.</p></div>
<p>Every <code>.py</code> file you write is a module, whether you think of it that way or not. Python itself brings about two hundred others with it, and together they are called the <strong>standard library</strong>. Hundreds of thousands more can be installed from the internet.</p>
<p>You have to import a module before you can use it. This may look like extra work, but it has a purpose. Python loads only what your program needs, and the first lines of a file tell the reader which tools to expect.</p>
<h3>Three ways to import</h3>
[[py]]
import math
import datetime as dt
from random import seed, choice

print(math.sqrt(81), math.pi)
print(dt.date(2027, 5, 1))
seed(4)
print(choice(["heads", "tails"]))
[[/py]]
<p>With <code>import math</code> you write the name of the module, a dot, and the name you want. It is a little longer to type, but nobody has to wonder where <code>sqrt</code> comes from. <code>sqrt</code> is a function that gives the square root. <code>math.pi</code> is simply a number, so it has no parentheses. The second line gives the module a shorter name. For some packages there is a custom that everybody follows, such as <code>np</code> for <code>numpy</code> and <code>pd</code> for <code>pandas</code>, which you will meet in Chapters 13 and 14. The third line takes two names out of the module, and you can use them directly. What <code>seed</code> and <code>choice</code> do is explained below, in the part about <code>random</code>.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 10.1: Ways to import.</caption>
<thead><tr><th scope="col">You write</th><th scope="col">You use it like this</th><th scope="col">When</th></tr></thead><tbody>
<tr><th scope="row"><code>import math</code></th><td><code>math.sqrt(9)</code></td><td>Most of the time</td></tr>
<tr><th scope="row"><code>import numpy as np</code></th><td><code>np.array([1, 2])</code></td><td>Long names that you type often</td></tr>
<tr><th scope="row"><code>from math import sqrt</code></th><td><code>sqrt(9)</code></td><td>One or two names, used many times</td></tr>
<tr><th scope="row"><code>from math import *</code></th><td><code>sqrt(9)</code></td><td>Not in a program you want to keep</td></tr>
</tbody></table></div>
<p>What is wrong with the star? It brings in every public name of the module, including those you did not think of. In the next program we have a variable called <code>e</code>. The <code>math</code> module has one as well, and it wins:</p>
[[py]]
e = 5
from math import *
print(e)
[[/py]]
<p>Put your imports at the top of the file. To find out what a module offers, use <code>dir(math)</code> for a list of names and <code>help(math.gcd)</code> for the description of a single function.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Saving your dice game as <code>random.py</code>. When it says <code>import random</code>, Python looks in the folder of your program first, finds your own file and imports that. You then see a message such as <code>module 'random' has no attribute 'randint'</code>, which sounds absurd until you know the reason. Newer versions of Python add a hint about the file name. Rename the file and all is well.</p></div>
'''),
('Writing your own module', '''
<h3>Splitting a program into two files</h3>
<p>Suppose several of your programs work with prices. You could copy the same functions into each of them, but then every correction has to be made several times. It is better to keep the functions in one place. Here is a file called <code>prices.py</code>:</p>
<pre class="nt-code"><code>"""Helpers for shop prices."""
VAT = 0.2

def with_tax(price):
    """Add VAT to a net price."""
    return price * (1 + VAT)

def discount(price, percent):
    """Take a percentage off a price."""
    return price * (1 - percent / 100)</code></pre>
<p>Any program in the same folder can now say <code>import prices</code>, without the <code>.py</code>. A code box on this page is a single program, so the one below first writes the module file and then imports it. On your own computer you would simply create the two files in your editor.</p>
[[py]]
with open("prices.py", "w", encoding="utf-8") as file:
    file.write("""
VAT = 0.2
def with_tax(price):
    return price * (1 + VAT)
def discount(price, percent):
    return price * (1 - percent / 100)
""")

import prices
print(f"{prices.with_tax(50):.2f}")
print(prices.discount(80, 25))
print(prices.VAT)
[[/py]]
<p>The names in a module live apart from the names in your program. If you have a variable <code>VAT</code> of your own, it has nothing to do with <code>prices.VAT</code>, and neither can overwrite the other by accident.</p>
<h3>What happens during an import</h3>
<p>Python finds the file, runs it from top to bottom, and keeps the names it has defined in a module object. Running a <code>def</code> only creates the function; the body waits until somebody calls it. If another part of the program imports the same module again, Python does not run the file a second time. It hands out the module it already has.</p>
<p>Where does Python search? In the folders on a list called <code>sys.path</code>, which belongs to the module <code>sys</code>, one after another. The folder of the program you started comes first, followed by the standard library and the installed packages. If the module is in none of them, you get this:</p>
[[py hata]]
import pricess
[[/py]]
<p>After your first import you will notice a new folder called <code>__pycache__</code>. Python keeps the bytecode of imported modules there, so that they load faster next time. You can ignore it, or even delete it; Python will make a new one.</p>
<h3>The __name__ test</h3>
<p>It is useful to have a few lines at the end of a module that try out its functions. But those lines should not run each time another program imports the module. Python helps with a variable called <code>__name__</code>. In the file you start, its value is <code>"__main__"</code>. In an imported file, it is the name of the module.</p>
[[py]]
with open("distance.py", "w", encoding="utf-8") as file:
    file.write("""
def to_km(miles):
    return miles * 1.609344

if __name__ == "__main__":
    print("Test:", to_km(100))
""")

import distance
print("This program:", __name__)
print("The module:", distance.__name__)
print(distance.to_km(26))
[[/py]]
<p>The word <code>Test</code> does not appear, because <code>distance</code> was imported and the condition was false. If you typed <code>python distance.py</code> at the command line, you would see the test line.</p>
'''),
('math and random', '''
<h3>math</h3>
<p>The <code>math</code> module has the functions that you know from a scientific calculator, and a few more. In this example <code>hypot</code> finds the longest side of a right triangle from the two short ones, <code>factorial(6)</code> is 6!, and <code>gcd</code> is the greatest common divisor of two numbers.</p>
[[py]]
import math
print(math.sqrt(10), math.hypot(5, 12))
print(math.floor(-1.2), math.ceil(-1.2), int(-1.2))
print(math.factorial(6), math.gcd(24, 36))
print(round(math.cos(math.radians(60)), 4))
print(math.isclose(1.1 + 2.2, 3.3))
[[/py]]
<p>The second line of the output deserves a closer look. <code>floor</code> always goes down, so -1.2 becomes -2. <code>int</code> throws the decimals away, which for negative numbers means going up. The trigonometric functions expect radians (180 degrees are π radians). If you forget this and write <code>math.cos(60)</code>, you get a number, but not the one you want. Finally, <code>isclose</code> is the right way to compare floats. As you saw in Chapter 2, small rounding errors can make <code>==</code> say <code>False</code> when you would say “yes, of course”.</p>
<h3>random</h3>
<p>Games need dice, and scientists need random samples. The numbers from the <code>random</code> module look random, but they come from a formula. That is why they are called <strong>pseudo-random</strong>. The formula starts from a number called the <strong>seed</strong>.</p>
[[py]]
import random
random.seed(11)
print(random.randint(1, 6), random.random())
snacks = ["apple", "nuts", "cake", "crisps"]
print(random.choice(snacks))
print(random.sample(snacks, 2))
random.shuffle(snacks)
print(snacks)
[[/py]]
<p>Be careful with <code>randint</code>: unlike <code>range</code>, it includes both ends, so <code>randint(1, 6)</code> is a proper die. <code>choice</code> takes one item from a list. <code>sample</code> takes several and never picks the same position twice, like drawing cards from a pack. <code>shuffle</code> mixes the list you give it and returns nothing.</p>
<p>If you do not set a seed, you get different numbers each time you run the program. That is what you want in a game. When you are looking for a bug, though, it helps if the same thing happens every time, and then a fixed seed is your friend:</p>
[[py]]
import random
for attempt in range(2):
    random.seed(99)
    print([random.randint(1, 50) for i in range(6)])
[[/py]]
<p>Since the numbers follow from a formula, somebody clever could predict them. So never use <code>random</code> to make passwords. The module <code>secrets</code> was written for that.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Writing <code>cards = random.shuffle(cards)</code>. The function changes the list in place and returns <code>None</code>, so you have just lost your cards. Call <code>random.shuffle(cards)</code> on its own line. If you want to keep the original order as well, <code>random.sample(cards, len(cards))</code> gives you a new, mixed list.</p></div>
'''),
('Dates with datetime', '''
<p>How many days are there between Christmas and Easter? Doing this by hand means remembering which months have 30 days and whether it is a leap year. The <code>datetime</code> module knows the rules of the calendar. It has three types that you will use a lot: <code>date</code> for a day, <code>datetime</code> for a day with a time, and <code>timedelta</code> for a length of time. Yes, the module and one of its types have the same name. The line <code>from datetime import datetime</code> takes the type out of the module.</p>
[[py]]
from datetime import date, timedelta
today = date(2026, 12, 29)
trip = date(2027, 2, 14)
gap = trip - today
print(gap.days, "days to go")
print(today + timedelta(weeks=2))
print(trip > today, trip.year, trip.month)
[[/py]]
<p>Taking one date from another gives a <code>timedelta</code>, and <code>gap.days</code>, written without parentheses, is the number we want. You can add a <code>timedelta</code> to a date to move forward, or subtract it to move back. Dates can also be compared, and the later one is the greater. In a real program you would get the current date from <code>date.today()</code>, or the date and time from <code>datetime.now()</code>. The examples here use fixed dates, because otherwise the output would be different every day.</p>
<h3>From text to date and back</h3>
<p>Inside an f-string you can describe how a date should look, using codes that start with a percent sign. The most useful are <code>%d</code> for the day, <code>%m</code> for the month as a number, <code>%B</code> for its name, <code>%Y</code> for the year, and <code>%H</code> and <code>%M</code> for hours and minutes. To go the other way, give <code>strptime</code> a text and the pattern it follows. If the text looks like <code>2027-02-14</code>, the simpler <code>fromisoformat</code> is enough.</p>
[[py]]
from datetime import date, datetime
start = datetime.strptime("14/02/2027 18:45", "%d/%m/%Y %H:%M")
print(start)
print(f"See you on {start:%A, %d %B} at {start:%H:%M}.")
print(start.weekday())
print(date.fromisoformat("2027-02-14"))
[[/py]]
<p><code>weekday()</code> starts with 0 for Monday, so 6 is a Sunday. And be careful with dates such as 03/04/2027. In Britain that is the third of April, in the United States it is the fourth of March. The form year-month-day avoids the question, which is one reason why programmers like it.</p>
<p>A date that does not exist is a <code>ValueError</code>. You can use this to check what a user has typed:</p>
[[py]]
from datetime import date
for year in [2027, 2028]:
    try:
        print(date(year, 2, 29), "is fine")
    except ValueError:
        print("There is no 29 February in", year)
[[/py]]
'''),
('Storing data with json', '''
<p>A CSV file is a table, and not everything is a table. Think of a saved game: a name, a level, a bag full of things, a group of settings. In Python this would be a dictionary with lists and other dictionaries inside. <strong>JSON</strong> (JavaScript Object Notation) is the usual way to write such data as text. The name comes from JavaScript, but practically every language can read it, and most web services send their data in this form.</p>
[[py]]
import json
film = {"title": "Amélie", "votes": (9, 8), "seen": None}
text = json.dumps(film, ensure_ascii=False)
print(text)
back = json.loads(text)
print(type(back), back["votes"], back["seen"])
[[/py]]
<p>The function <code>dumps</code> makes a string from the data, and <code>loads</code> makes data from a string. The text looks very much like a Python dictionary, but there are differences. JSON allows only double quotes, writes <code>null</code> for <code>None</code>, and spells <code>true</code> and <code>false</code> with small letters. By default, letters such as é are written as codes, for example <code>\\u00e9</code>. Nothing is lost, but it is ugly to read, and <code>ensure_ascii=False</code> keeps the letters as they are.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 10.2: Python types in JSON.</caption>
<thead><tr><th scope="col">Python</th><th scope="col">JSON</th><th scope="col">What you get back</th></tr></thead><tbody>
<tr><th scope="row"><code>dict</code></th><td>object <code>{"a": 1}</code></td><td><code>dict</code>, but all the keys are strings</td></tr>
<tr><th scope="row"><code>list</code>, <code>tuple</code></th><td>array <code>[1, 2]</code></td><td><code>list</code></td></tr>
<tr><th scope="row"><code>str</code></th><td>string <code>"a"</code></td><td><code>str</code></td></tr>
<tr><th scope="row"><code>int</code>, <code>float</code></th><td>number</td><td><code>int</code> or <code>float</code></td></tr>
<tr><th scope="row"><code>True</code>, <code>None</code></th><td><code>true</code>, <code>null</code></td><td><code>True</code>, <code>None</code></td></tr>
<tr><th scope="row"><code>set</code>, <code>date</code></th><td>nothing suitable</td><td>You get a <code>TypeError</code>; convert to a list or a string first</td></tr>
</tbody></table></div>
<h3>JSON files</h3>
<p>For files there are two more functions, <code>dump</code> and <code>load</code>, without the <code>s</code> at the end. The argument <code>indent</code> puts each item on its own line, so that you can read the file or even edit it by hand.</p>
[[py]]
import json
game = {"player": "Tom", "level": 7, "bag": ["map", "rope"]}
with open("save.json", "w", encoding="utf-8") as file:
    json.dump(game, file, indent=2)

with open("save.json", encoding="utf-8") as file:
    print(file.read())
with open("save.json", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded["level"] + 1)
[[/py]]
<p>The level came back as a number, so we could add 1 to it at once. With CSV we would have had to convert it. If the text is not proper JSON, you get a <code>json.JSONDecodeError</code>. It is a kind of <code>ValueError</code>, so <code>except ValueError</code> will catch it.</p>
'''),
('Files and folders with pathlib', '''
<h3>Path objects</h3>
<p>In Chapter 9 we gave <code>open</code> the name of a file as a string. That is fine for a file or two. Once a program works with folders, you want to join names, take them apart and ask what is there. The module <code>pathlib</code> has a type for this, called <code>Path</code>:</p>
[[py]]
from pathlib import Path

diary = Path("diary")
diary.mkdir(exist_ok=True)
for name in ["tuesday.txt", "monday.txt", "costs.csv"]:
    (diary / name).write_text("Draft", encoding="utf-8")

for path in sorted(diary.glob("*.txt")):
    print(path.name, path.stem, path.suffix)
print((diary / "friday.txt").exists())
[[/py]]
<p>The <code>/</code> does not divide anything here. Between a path and a name it builds a longer path, and Python uses the separator that your system expects. <code>mkdir</code> creates the folder; without <code>exist_ok=True</code> it would raise an error on the second run, when the folder is already there. <code>glob</code> looks for names that fit a pattern, and the star stands for any characters. That is why <code>costs.csv</code> is missing from the output. For each file, <code>name</code> is the full name, <code>stem</code> is the name without the ending, and <code>suffix</code> is the ending. The files come in no particular order, so we sort them.</p>
<p>For short files, <code>write_text</code> and <code>read_text</code> save you the <code>with</code> block. Like the mode <code>"w"</code>, <code>write_text</code> replaces whatever was in the file. The next program reads every text file in a folder and counts the words:</p>
[[py]]
from pathlib import Path

folder = Path("letters")
folder.mkdir(exist_ok=True)
(folder / "anna.txt").write_text("Dear Anna, thank you", encoding="utf-8")
(folder / "ben.txt").write_text("Hi Ben", encoding="utf-8")

for path in sorted(folder.glob("*.txt")):
    words = path.read_text(encoding="utf-8").split()
    print(f"{path.stem:<6}{len(words)} words")
[[/py]]
<p>A <code>Path</code> also works with <code>open</code>, so everything you know from Chapter 9 still applies: <code>with open(folder / "ben.txt", encoding="utf-8") as file:</code>. A path without a folder in front of it is still looked up in the working folder. If a file seems to be missing, print <code>Path.cwd()</code> to see which folder that is.</p>
<h3>A look at the rest</h3>
<p>There is much more in the standard library. Remember the counting pattern from Chapter 8? <code>Counter</code> from the module <code>collections</code> does it in one step, and <code>most_common(2)</code> gives the two most frequent items with their counts. The module <code>statistics</code> has the mean, the median (the value in the middle when you put them in order) and similar functions ready for you.</p>
[[py]]
from collections import Counter
from statistics import mean, median
print(Counter("level").most_common(2))
rents = [500, 520, 560, 600, 1820]
print(mean(rents), median(rents))
[[/py]]
<p>Other modules worth knowing by name are <code>time</code> for measuring how long something takes, <code>re</code> for finding patterns in text, and <code>sqlite3</code> for small databases. Before you spend an evening on a function, spend five minutes with the documentation. It may be there already.</p>
'''),
('Packages, pip and virtual environments', '''
<h3>Installing with pip</h3>
<p>Packages that are not part of Python are collected on a website called <strong>PyPI</strong>, the Python Package Index, at pypi.org. The tool that fetches them is <strong>pip</strong>. It downloads the package you ask for and any others that this package depends on. These are commands for the command line, and Python will give you a <code>SyntaxError</code> if you type them at the <code>&gt;&gt;&gt;</code> prompt.</p>
<pre class="nt-code"><code>python -m pip install pandas
python -m pip list
python -m pip install --upgrade pandas
python -m pip uninstall pandas</code></pre>
<p>In this order, the commands install a package, list everything that is installed, move a package to its newest version and remove it.</p>
<p>Many instructions on the web say just <code>pip install pandas</code>. That usually works too. But if there is more than one Python on your computer, the longer form is safer, because it installs the package for exactly the Python that the command <code>python</code> starts. Now and then a package has one name on PyPI and another in your code: you install <code>pillow</code> and write <code>import PIL</code>.</p>
<p>Keep in mind that anyone can publish on PyPI. There have been harmful packages with names that differ from a popular one by a single letter. Copy the name from the official documentation of the package if you are not sure.</p>
<h3>One environment for each project</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 10.2</span>
<p>A <strong>virtual environment</strong> is a folder with its own set of installed packages, separate from those of other projects. You can delete it and create it again at any time.</p></div>
<p>Why bother? Imagine that last year's project needs version 1 of some package, and the new one needs version 2. If all packages are in one place, only one of the projects can work. With a virtual environment for each, both do. Go to the folder of your project and type:</p>
<pre class="nt-code"><code>python -m venv .venv

.venv\\Scripts\\Activate.ps1        # Windows, PowerShell
source .venv/bin/activate         # macOS and Linux

python -m pip install pandas matplotlib
python -m pip freeze &gt; requirements.txt
deactivate</code></pre>
<p>The first command creates the folder <code>.venv</code>. The second activates it, and you will see <code>(.venv)</code> at the start of the line. From then on <code>python</code> and <code>pip</code> use this environment, until you type <code>deactivate</code> or close the window. On some Windows computers PowerShell refuses to run the activation script. In that case open the Command Prompt instead and type <code>.venv\\Scripts\\activate.bat</code>. <code>pip freeze</code> lists the installed packages with their versions, and <code>&gt; requirements.txt</code> sends the list to a file instead of the screen. With that file, another person can create an environment of their own and install the same packages with one command:</p>
<pre class="nt-code"><code>python -m pip install -r requirements.txt</code></pre>
<p>Share <code>requirements.txt</code>, but not the <code>.venv</code> folder. The folder is large, and it works only on the computer where it was made.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Installing a package in one environment and running the program in another. If you get a <code>ModuleNotFoundError</code> for a package that you are sure you installed, suspect this first. <code>import sys</code> and <code>print(sys.executable)</code> show which Python is running your program. In an editor such as VS Code, you also have to choose the right interpreter.</p></div>
'''),
('Putting it together', '''
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 10.1: A birthday list</span>
<p>The birthdays of a few friends are in a JSON file. The program works out when each birthday comes next and prints them in that order:</p>
[[py]]
import json
from datetime import date

with open("friends.json", "w", encoding="utf-8") as file:
    file.write("""{"Emma": "2004-03-08", "Tom": "2005-01-17",
                  "Alice": "2004-12-31"}""")

def next_birthday(birth, today):
    day = date(today.year, birth.month, birth.day)
    if day < today:
        day = date(today.year + 1, birth.month, birth.day)
    return day

today = date(2026, 12, 29)
with open("friends.json", encoding="utf-8") as file:
    friends = json.load(file)

coming = []
for name, text in friends.items():
    birth = date.fromisoformat(text)
    day = next_birthday(birth, today)
    coming.append((day, name, day.year - birth.year))
for day, name, age in sorted(coming):
    print(f"{day:%d %b}  {name} turns {age} ({(day - today).days} days)")
[[/py]]
<p>JSON has no dates, so the file contains text and <code>fromisoformat</code> does the conversion. The list <code>coming</code> holds tuples that begin with the date, and sorting tuples compares their first items first. That is enough to put the birthdays in order. To use the program for real, replace the fixed date with <code>date.today()</code>.</p></div>
<p>There is one case that this program does not handle. For a friend born on 29 February, <code>date</code> raises a <code>ValueError</code> in most years. You know from Chapter 9 how to catch it. What the program should do then, celebrate on 28 February or on 1 March, is something Python cannot decide for you. If you move <code>next_birthday</code> to a module of its own, you can use it in other programs, for example in one that sends a reminder.</p>
'''),
('Summary', '''
<ul>
<li>A module is a Python file. The first <code>import</code> runs it, and you reach its contents through the name of the module.</li>
<li>Use <code>as</code> for a shorter name and <code>from ... import</code> for a few selected names. Avoid the star.</li>
<li><code>__name__</code> is <code>"__main__"</code> in the file you start and the name of the module in a file you import.</li>
<li><code>randint</code> includes both ends. The same seed gives the same numbers.</li>
<li>The difference between two dates is a <code>timedelta</code>. Use <code>strptime</code> or <code>fromisoformat</code> to read dates and <code>%</code> codes to print them.</li>
<li>JSON is for nested data. <code>dump</code> and <code>load</code> work with files, <code>dumps</code> and <code>loads</code> with strings.</li>
<li>A <code>Path</code> from <code>pathlib</code> joins folders and names with <code>/</code>, and <code>glob</code> finds the files that match a pattern.</li>
<li><code>pip</code> installs packages from PyPI. Give each project its own virtual environment and list its packages in <code>requirements.txt</code>.</li>
</ul>
'''),
]
DENE = [
('<p>After the line <code>from math import sqrt</code>, which of these works: <code>sqrt(16)</code> or <code>math.sqrt(16)</code>?</p>',
 '<p>Only <code>sqrt(16)</code>. This kind of import brings in the name <code>sqrt</code> but not the name <code>math</code>, so the second one is a <code>NameError</code>. If you want both, add <code>import math</code>.</p>'),
('<p>You toss a coin 1000 times. How would you find the longest run of heads?</p>',
 '[[py]]\nimport random\nrandom.seed(2)\nlongest = 0\nrun = 0\nfor i in range(1000):\n    if random.choice("HT") == "H":\n        run += 1\n        longest = max(longest, run)\n    else:\n        run = 0\nprint(longest)\n[[/py]]<p><code>choice</code> also works with a string. The counter <code>run</code> goes back to 0 at every tail, and <code>longest</code> remembers the best run so far. Change the seed and see how the result varies. Runs of eight or more are quite normal, although most people would not expect them.</p>'),
('<p>How can you find out on which day of the week you were born? Take 9 November 1989 as an example.</p>',
 '[[py]]\nfrom datetime import date\nborn = date(1989, 11, 9)\nprint(f"{born:%A}")\nprint((date(2026, 12, 29) - born).days, "days ago")\n[[/py]]<p>The code <code>%A</code> gives the name of the day. The second line shows how many days had passed by 29 December 2026.</p>'),
('<p>You save <code>{1: "one", 2: "two"}</code> as JSON and load it again. Why does <code>back[1]</code> fail?</p>',
 '[[py]]\nimport json\nback = json.loads(json.dumps({1: "one", 2: "two"}))\nprint(back)\nprint(back["1"])\n[[/py]]<p>In JSON a key is always a string. The numbers become strings when they are written, and that is how they come back.</p>'),
('<p>You have deleted the <code>.venv</code> folder of a project by accident, but you still have <code>requirements.txt</code>. What now?</p>',
 '<p>No harm done. Create the environment again with <code>python -m venv .venv</code>, activate it, and run <code>python -m pip install -r requirements.txt</code>. Your own code is not in that folder, so you have lost only packages that you can download again.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Modules”, <a href="https://docs.python.org/3/tutorial/modules.html">docs.python.org/3/tutorial/modules.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, “Virtual Environments and Packages”, <a href="https://docs.python.org/3/tutorial/venv.html">docs.python.org/3/tutorial/venv.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, <a href="https://docs.python.org/3/library/">docs.python.org/3/library</a>: the pages on <code>math</code>, <code>random</code>, <code>datetime</code>, <code>json</code> and <code>pathlib</code>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

M, K, R, D, J, F, P = KONULAR
SORULAR = [
dict(tur='mc', konu=M, ad='import with as', soru='<p class="dsq-q">A program begins with <code>import math as m</code>. Which expression works?</p>',
     sik=['<code>math.sqrt(9)</code>', '<code>sqrt(9)</code>', '<code>m(sqrt(9))</code>', '<code>m.sqrt(9)</code>'], dogru=3,
     neden='The only new name is <code>m</code>. Neither <code>math</code> nor <code>sqrt</code> exists on its own, so the others give a <code>NameError</code>.'),
dict(tur='klasik', konu=M, ad='Importing Everything', soru='<p class="dsq-q">Why do most programmers avoid <code>from module import *</code>?</p>',
     cevap='<p>It brings in all the public names of the module. If one of them is the same as a name of yours, yours is replaced, and there is no warning.</p><p>It also makes the code harder to read. When two modules are imported like this, how do you know which of them a function comes from?</p>'),
dict(tur='mc', konu=K, ad='The Value of __name__', soru='<p class="dsq-q">Another program runs <code>import tools</code>. What is <code>__name__</code> inside <code>tools.py</code>?</p>',
     sik=['<code>"__main__"</code>', '<code>"tools.py"</code>', '<code>"tools"</code>', '<code>None</code>'], dogru=2,
     neden='In an imported module, <code>__name__</code> is the name of the module. It is <code>"__main__"</code> only in the file that you start.'),
dict(tur='klasik', konu=K, ad='A Badly Chosen File Name', soru='<p class="dsq-q">Ben saves his dice program as <code>random.py</code>. The line <code>random.randint(1, 6)</code> gives an <code>AttributeError</code>. What has happened?</p>',
     cevap='<p>Python looks for modules in the folder of the program before it looks in the standard library. So <code>import random</code> finds Ben\'s own file, and there is no <code>randint</code> in it.</p><p>He should give the file a different name, for example <code>dice.py</code>.</p>'),
dict(tur='iz', konu=R, ad='Rounding Up and Down', soru='<p class="dsq-q">A bakery packs 40 rolls in boxes of 12. What is the value of each variable after each step?</p>',
     kod='[[iz]]\nimport math\nrolls = 40\nratio = rolls / 12  #: Division gives a float.\nfull = math.floor(ratio)  #: Round down to get the full boxes.\nboxes = math.ceil(ratio)  #: Round up to get all the boxes needed.\nlast = rolls - full * 12  #: What goes in the last box.\nprint(boxes, "boxes,", last, "in the last")\n[[/iz]]'),
dict(tur='mc', konu=R, ad='The Range of randint', soru='<p class="dsq-q">Which values can <code>random.randint(1, 4)</code> return?</p>',
     sik=['1, 2, 3 and 4', 'Only 1, 2 and 3', 'Only 2 and 3', 'Any float from 1 to 4'], dogru=0,
     neden='<code>randint</code> includes both ends. It is <code>range(1, 4)</code> and <code>random.randrange(1, 4)</code> that stop before 4.'),
dict(tur='kod', konu=R, ad='Setting the Seed', yan=True, soru='<p class="dsq-q">What does this program print, and why?</p>[[py yalniz]]\nimport random\nrandom.seed(8)\nx = [random.randint(1, 6),\n     random.randint(1, 6)]\nrandom.seed(8)\ny = [random.randint(1, 6),\n     random.randint(1, 6)]\nprint(x == y)\n[[/py]]',
     cevap='<p>It prints <strong><code>True</code></strong>. After the same seed, the generator gives the same numbers in the same order.</p><p>Without the second <code>seed</code>, <code>y</code> would get the next two numbers of the sequence.</p>'),
dict(tur='kod', konu=R, ad='A Random Running Order', soru='<p class="dsq-q">The names should appear in random order. What goes wrong?</p>[[py hata]]\nimport random\nspeakers = ["Maya", "Leo", "Ben"]\nfor name in random.shuffle(speakers):\n    print(name)\n[[/py]]',
     cevap='<p><code>shuffle</code> does not return a list. It mixes the one you give it and returns <code>None</code>, and a loop cannot go through <code>None</code>.</p><p>Do it in two steps:</p><pre>random.shuffle(speakers)\nfor name in speakers:</pre><p>If you want to keep the old order too, loop over <code>random.sample(speakers, 3)</code>, which gives a new list.</p>'),
dict(tur='kod', konu=D, ad='Adding Days', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nfrom datetime import date\nfrom datetime import timedelta\na = date(2026, 12, 30)\nb = a + timedelta(days=5)\nprint(b)\nprint((a - b).days)\nprint(b > a)\n[[/py]]',
     cevap='<pre>2027-01-04\n-5\nTrue</pre><ul><li>The date moves into the next month and the next year by itself.</li><li><code>a - b</code> is negative because <code>a</code> is earlier. The later date is the greater one.</li></ul>'),
dict(tur='klasik', konu=D, ad='Counting Weekend Days', soru='<p class="dsq-q">Write a function <code>weekend_days(first, last)</code> that counts the Saturdays and Sundays from one date to another, both included.</p>',
     cevap='[[py]]\nfrom datetime import date, timedelta\n\ndef weekend_days(first, last):\n    count = 0\n    while first <= last:\n        if first.weekday() >= 5:\n            count += 1\n        first += timedelta(days=1)\n    return count\n\nprint(weekend_days(date(2027, 5, 1), date(2027, 5, 31)))\n[[/py]]<p>Dates can be compared, so the loop simply goes on until it has passed the last day. <code>weekday()</code> is 5 for Saturday and 6 for Sunday.</p>'),
dict(tur='mc', konu=J, ad='Four Similar Names', soru='<p class="dsq-q">Which function turns a dictionary into a JSON <strong>string</strong>?</p>',
     sik=['<code>json.dump</code>', '<code>json.dumps</code>', '<code>json.loads</code>', '<code>json.load</code>'], dogru=1,
     neden='The <code>s</code> stands for string. <code>dump</code> writes to a file, and the two <code>load</code> functions go in the other direction.'),
dict(tur='klasik', konu=J, ad='CSV or JSON?', soru='<p class="dsq-q">Which format would you choose for a list of daily temperatures, and which for a recipe with a title, a list of ingredients and a list of steps?</p>',
     cevap='<p><strong>Temperatures: CSV.</strong> Every row has the same columns, and you can open the file in a spreadsheet.</p><p><strong>Recipe: JSON.</strong> There are lists inside it, and their lengths differ from recipe to recipe. That does not fit in a table, but it fits in a dictionary.</p>'),
dict(tur='kod', konu=F, ad='A Path to a Picture', yan=True, soru='<p class="dsq-q">There is no folder called <code>trip</code>. What does this program print?</p>[[py yalniz]]\nfrom pathlib import Path\np = Path("trip") / "map.png"\nprint(p.name)\nprint(p.stem)\nprint(p.exists())\n[[/py]]',
     cevap='<pre>map.png\nmap\nFalse</pre><ul><li><code>name</code> is the last part of the path, and <code>stem</code> is the same without the ending.</li><li>Making a <code>Path</code> does not create a file or a folder. It only describes where one would be, so there is no error.</li></ul>'),
dict(tur='kod', konu=F, ad='Writing to the Same Note', soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nfrom pathlib import Path\nnote = Path("shopping.txt")\nnote.write_text("milk", encoding="utf-8")\nnote.write_text("bread", encoding="utf-8")\ntext = note.read_text(encoding="utf-8")\nprint(text, len(text))\nprint(note.exists(), note.suffix)\n[[/py]]',
     cevap='<pre>bread 5\nTrue .txt</pre><ul><li><code>write_text</code> works like mode <code>"w"</code>: it replaces what was in the file. The milk is gone.</li><li>The first call created the file, so <code>exists()</code> is <code>True</code>.</li></ul>'),
dict(tur='klasik', konu=P, ad='Why Virtual Environments?', soru='<p class="dsq-q">Two projects on your computer need different versions of the same package. How do virtual environments help?</p>',
     cevap='<p>Each environment has its own folder for packages. Create one in each project and install the version that this project needs. While one of them is active, the other is not affected.</p><p>If you also save the versions in <code>requirements.txt</code>, you can build the same environment on another computer.</p>'),
]
