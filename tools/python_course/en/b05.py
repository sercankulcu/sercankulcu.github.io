OZET = {
    'sunum': 'Slides for Chapter 5 of Programming with Python: defining and calling functions, parameters, return values, default and keyword arguments, and scope.',
    'not': 'Lecture notes for Chapter 5 of Programming with Python: def and return, default and keyword arguments, local and global names, docstrings and small tests.',
    'soru': 'Study questions for Chapter 5 of Programming with Python: the order of a call, return against print, default arguments and scope, each with an answer.',
}
KONULAR = ['Defining and calling', 'Parameters', 'Return values', 'Default and keyword arguments', 'Scope', 'Splitting a problem']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Defining</strong><p>Write a function with <code>def</code> and follow what happens when it is called.</p></div>
  <div class="ds-deck__card"><strong>Passing data</strong><p>Take values in through parameters and give a result back with <code>return</code>.</p></div>
  <div class="ds-deck__card"><strong>Arguments</strong><p>Use default values and call functions with keyword arguments.</p></div>
  <div class="ds-deck__card"><strong>Scope and design</strong><p>Tell local names from global ones, split a problem into small functions, and track down mistakes.</p></div>
</div>'''),
('Defining and calling', 'Why Write Functions?', '', '''
<div class="py-cols">
<div><h3>Copy and paste</h3>[[py]]
print("*" * 18)
print("Menu")
print("*" * 18)
print("Soup      4.50")
print("*" * 18)
[[/py]]</div>
<div><h3>With a function</h3>[[py]]
def stars():
    print("*" * 18)

stars()
print("Menu")
stars()
print("Soup      4.50")
stars()
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li><strong>One place to change:</strong> want a longer line? Edit one number.</li>
  <li><strong>A name for the job:</strong> a good name tells the reader what the code does.</li>
</ul>'''),
('Defining and calling', 'Defining and Calling', '', '''
[[py]]
def greet(name):
    print("Hello,", name)
    print("Nice to see you.")

print("The program starts here")
greet("Emma")
[[/py]]
<ul style="margin-top:12px">
  <li>The <code>def</code> line gives the name and the <strong>parameters</strong>, and ends with a colon.</li>
  <li>The indented lines under it are the <strong>body</strong>.</li>
  <li>Reading a definition does not run the body. Only a <strong>call</strong> does that.</li>
  <li>Python must reach the definition before it reaches the first call.</li>
</ul>'''),
('Defining and calling', 'Following a Call', 'Step by step', '''
[[iz]]
def double(n):  #: Python creates the function. The body does not run yet.
    result = n * 2  #: <code>result</code> belongs to this call only.
    return result  #: The value goes back to the caller, and the local names disappear.

x = double(4)  #: The call begins, and <code>n</code> is 4.
y = double(x + 1)  #: <code>x + 1</code> is worked out first, so <code>n</code> is 9 this time.
print(x, y)  #: Both returned values are printed.
[[/iz]]'''),
('Parameters', 'Parameters and Arguments', '', '''
[[py]]
def order(pizzas, drinks):
    total = pizzas * 9 + drinks * 2
    print("Please pay", total, "euros")

order(2, 3)
order(3, 2)
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>parameter</strong> is a name in the definition. An <strong>argument</strong> is a value in the call.</li>
  <li>The first argument goes to the first parameter, the second to the second, and so on.</li>
  <li>You can use any expression as an argument. Python works it out before the call.</li>
  <li>With too few or too many arguments you get a <code>TypeError</code>.</li>
</ul>'''),
('Return values', 'Giving Back a Result', '', '''
[[py]]
def add_tip(bill):
    return bill * 110 / 100

lunch = add_tip(20)
print(lunch)
print(add_tip(30) + add_tip(10))
[[/py]]
<ul style="margin-top:12px">
  <li><code>return</code> sends a value back to the place where the function was called.</li>
  <li>The call then stands for that value, so you can store it, add to it or pass it on.</li>
  <li><code>return</code> also ends the function at once.</li>
</ul>'''),
('Return values', 'return Is Not print', '', '''
<div class="py-cols">
<div><h3>Prints the answer</h3>[[py]]
def half(n):
    print(n / 2)

h = half(9)
print("h is", h)
[[/py]]</div>
<div><h3>Returns the answer</h3>[[py]]
def half(n):
    return n / 2

h = half(9)
print("h is", h)
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li><code>print</code> is for people. It shows a value, but the program cannot use it afterwards.</li>
  <li><code>return</code> is for the program. The caller decides what to do with the value.</li>
  <li>A function without a <code>return</code> gives back <code>None</code>.</li>
</ul>'''),
('Return values', 'Returning Early', '', '''
[[py]]
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

print(is_prime(29), is_prime(51))
[[/py]]
<ul style="margin-top:12px">
  <li>A function may have several <code>return</code> statements. The first one it reaches ends it.</li>
  <li>One divisor is enough to say no, so there is no reason to finish the loop.</li>
  <li>The last line runs only when the loop has found nothing.</li>
</ul>'''),
('Return values', 'Returning Several Values', '', '''
[[py]]
def share(sweets, children):
    return sweets // children, sweets % children

each, left = share(23, 4)
print("Each child gets", each, "and", left, "are left")
print(share(10, 3))
[[/py]]
<ul style="margin-top:12px">
  <li>Put commas between the values after <code>return</code>.</li>
  <li>Write the same number of names on the left, and each name takes one value.</li>
  <li>What really comes back is a single <strong>tuple</strong>, as the parentheses in the output show. Tuples are part of Chapter 7.</li>
</ul>'''),
('Default and keyword arguments', 'Default Values', '', '''
[[py]]
def add_tip(bill, percent=10):
    return bill * (100 + percent) / 100

print(add_tip(40))
print(add_tip(40, 15))
[[/py]]
<ul style="margin-top:12px">
  <li><code>percent=10</code> in the definition means "use 10 if the caller says nothing".</li>
  <li>An argument in the call replaces the default.</li>
  <li>Parameters with a default come <strong>after</strong> those without one. The other order is a <code>SyntaxError</code>.</li>
</ul>'''),
('Default and keyword arguments', 'Keyword Arguments', '', '''
[[py]]
def book(name, day, people=2, outside=False):
    print(name, day, "| people:", people, "| outside:", outside)

book("Tom", "Friday")
book("Tom", "Friday", outside=True)
book(day="Sunday", name="Emma", people=5)
[[/py]]
<ul style="margin-top:12px">
  <li>If you name the parameter in the call, the order no longer matters.</li>
  <li>You can skip a default in the middle, as the second call skips <code>people</code>.</li>
  <li>Arguments without a name must come first.</li>
  <li>You already know two keyword arguments: <code>sep</code> and <code>end</code> of <code>print</code>.</li>
</ul>'''),
('Scope', 'Local and Global Names', '', '''
[[py]]
rate = 5              # global

def interest(amount):
    extra = amount * rate / 100      # extra is local
    return extra

print(interest(200))
[[/py]]
<ul style="margin-top:12px">
  <li>The <strong>scope</strong> of a name is the part of the program where you can use it.</li>
  <li>Parameters and names assigned in the body are <strong>local</strong>. They live as long as the call.</li>
  <li>Names assigned at the outer level of the file are <strong>global</strong>. Functions can read them.</li>
  <li>Outside the function, <code>print(extra)</code> is a <code>NameError</code>.</li>
</ul>'''),
('Scope', 'Same Name, Two Variables', '', '''
[[py]]
score = 10

def cheat():
    score = 1000       # a new local name
    print("Inside:", score)

cheat()
print("Outside:", score)
[[/py]]
<ul style="margin-top:12px">
  <li>If a body assigns to a name, that name is local in the <strong>whole</strong> body.</li>
  <li>So <code>score = score + 1</code> in there gives an <code>UnboundLocalError</code>: the local <code>score</code> has no value yet.</li>
  <li><code>global score</code> would let the function change the outer variable. Taking a value and returning a new one is usually easier to follow.</li>
</ul>'''),
('Scope', 'Functions Calling Functions', 'Step by step', '''
[[iz]]
def area(side):  #: The first function is created.
    return side * side  #: The answer goes to <code>frame</code>, which is waiting for it.

def frame(outer, inner):  #: The second function is created.
    big = area(outer)  #: <code>frame</code> waits here while <code>area</code> works.
    small = area(inner)  #: The same function runs again with a new <code>side</code>.
    return big - small  #: Now <code>frame</code> can finish.

f = frame(6, 4)  #: <code>frame</code> is placed on the call stack.
print(f)  #: Only the main program is left on the stack.
[[/iz]]'''),
('Splitting a problem', 'Docstrings and Quick Tests', '', '''
[[py]]
def is_leap(year):
    """Return True if year is a leap year."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

print(is_leap.__doc__)
assert is_leap(2028)
assert not is_leap(2100)
print("All good")
[[/py]]
<ul style="margin-top:12px">
  <li>A string on the first line of the body is a <strong>docstring</strong>. <code>help</code> and most editors show it.</li>
  <li><code>assert</code> does nothing when its condition is true. When it is false, the program stops with an <code>AssertionError</code>.</li>
  <li>Small functions that return a value are easy to test like this.</li>
</ul>'''),
('Splitting a problem', 'Type Hints and lambda', '', '''
[[py]]
def distance(guess: int) -> int:
    return abs(guess - 42)

print(min(30, 47, 60, key=distance))
print(min(30, 47, 60, key=lambda guess: abs(guess - 42)))
[[/py]]
<ul style="margin-top:12px">
  <li><code>guess: int</code> says which type the parameter should have, and <code>-&gt; int</code> does the same for the result. Python does not check these <strong>type hints</strong>.</li>
  <li>Without parentheses, <code>distance</code> is the function itself, and you can pass it to another function. <code>min</code> finds the smallest value. Given a <code>key</code>, it compares the results of that function, so here it picks the number closest to 42.</li>
  <li><code>lambda parameter: expression</code> makes a short function without a name. It returns the value of the expression.</li>
</ul>'''),
('Splitting a problem', 'Debugging: Reading a Traceback', '', '''
[[py hata]]
def with_tip(text):
    return float(text) * 1.1

print(with_tip("20 euros"))
[[/py]]
<ul style="margin-top:10px">
  <li>Start at the <strong>last line</strong>. It names the error and gives the reason.</li>
  <li>Going up, you see the line that failed and then the calls. Line 4 needs the repair.</li>
  <li>No message? Look at the values with <code>print</code> or <code>breakpoint()</code>.</li>
</ul>'''),
('Splitting a problem', 'Putting It Together: An Online Order', '', '''
[[py]]
def delivery(amount):
    if amount >= 50:
        return 0
    return 5

def print_order(name, price, count):
    amount = price * count
    cost = delivery(amount)
    print(f"{name}: {amount} + {cost} = {amount + cost} euros")

print_order("Tom", 12, 3)
print_order("Emma", 12, 5)
[[/py]]
<p style="margin-top:10px">The delivery rules live in one function and the printing in another. If the shop changes its prices, you know where to look.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li><code>def</code> creates a function; its body waits until someone calls it.</li>
  <li>Arguments reach the parameters by position or by name.</li>
  <li><code>return</code> hands back a value and ends the function. Without it you get <code>None</code>.</li>
  <li>A default value is used when the caller leaves the argument out.</li>
  <li>Names assigned in the body are local; global names can be read from inside.</li>
  <li>Small functions with one job each are easier to read, test and reuse.</li>
  <li>Read a traceback from the bottom: first the error, then the line, then the calls that led to it.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, "Defining Functions", docs.python.org/3/tutorial/controlflow.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'You have been using functions since Chapter 1: <code>print</code>, <code>input</code> and <code>int</code> are all functions that somebody else wrote. Now you will write your own. We first follow a call from beginning to end, then look at how values get into a function and how a result comes back. After that come default and keyword arguments, and the rules that decide where a name can be used. You will also learn how to test a function and how to find a mistake in it. At the end we take a problem and split it into small functions.'
CIKTILAR = [
    ('Defining', 'Write a function with <code>def</code> and follow the order in which a program runs when it is called.'),
    ('Passing data', 'Take values in through parameters and give back one or more results with <code>return</code>.'),
    ('Arguments', 'Choose sensible default values and use keyword arguments to make calls clear.'),
    ('Scope', 'Tell local names from global ones and explain where an <code>UnboundLocalError</code> comes from.'),
    ('Debugging', 'Read a traceback, and use <code>print</code> and <code>breakpoint</code> to find out why an answer is wrong.'),
    ('Splitting a problem', 'Turn a program into functions that do one job each, with a docstring and a few tests.'),
]
NOT = [
('Defining and calling a function', '''
<h3>Your first function</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 5.1</span>
<p>A <strong>function</strong> is a piece of code with a name. To run it, you <strong>call</strong> it by that name.</p></div>
<p>Suppose your program prints a line of stars in three places. You could copy the instruction three times. You could also write it once, give it a name, and use the name:</p>
[[py]]
def stars():
    print("*" * 18)

stars()
print("Menu")
stars()
print("Soup      4.50")
stars()
[[/py]]
<p>A definition starts with the word <code>def</code>, followed by the name, a pair of parentheses and a colon. The indented lines below it are the <strong>body</strong>. If you decide that the line of stars is too short, you change one number and all three lines grow. With copied code you would have to find every copy, and sooner or later you would miss one.</p>
<p>The name helps as well. Someone who reads <code>stars()</code> knows what will appear without studying the details.</p>
<h3>What happens during a call</h3>
<p>When Python meets a <code>def</code>, it does not run the body. It creates the function, attaches the name to it and moves on. The body runs when you call the function, and afterwards the program continues from the place where the call was made.</p>
[[py]]
def greet():
    print("  Hello!")
    print("  Nice to see you.")

print("Before the call")
greet()
print("After the call")
[[/py]]
<p>It follows that the definition has to come before the first call. If you put it at the bottom of the file, Python will not know the name yet and will report a <code>NameError</code>. Most people write all their functions at the top of the file and the code that uses them below.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Forgetting the parentheses. The line <code>greet</code> is not an error, which makes this hard to spot. It only mentions the function and does not run it. You need <code>greet()</code>.</p></div>
'''),
('Parameters and arguments', '''
<p>A function that always does exactly the same thing has limited use. Parameters let you give it something different to work on each time. A <strong>parameter</strong> is a name in the parentheses of the definition, and an <strong>argument</strong> is the value you supply for it in the call.</p>
[[py]]
def greet(name):
    print("Hello,", name)

greet("Emma")
greet("Tom")
[[/py]]
<p>During the first call <code>name</code> refers to <code>"Emma"</code>, and during the second to <code>"Tom"</code>. If you need more than one parameter, separate them with commas. Python matches the arguments to them from left to right:</p>
[[py]]
def order(pizzas, drinks):
    total = pizzas * 9 + drinks * 2
    print("Please pay", total, "euros")

order(2, 3)
order(3, 2)
order(1 + 1, 4 // 2)
[[/py]]
<p>Two pizzas and three drinks cost less than three pizzas and two drinks, so the order of the arguments clearly matters. The last call shows that an argument may be a calculation. Python finishes the calculation first and passes on the answers, here 2 and 2.</p>
<p>What if you forget one? The body does not run at all, and the message tells you which value is missing. A <em>positional argument</em> is one that is matched by its position, as all of ours have been so far:</p>
[[py hata]]
def order(pizzas, drinks):
    print(pizzas * 9 + drinks * 2)

order(2)
[[/py]]
<p>Python does count the arguments, but it does not check their types. A call such as <code>order("2", 3)</code> is accepted, and the trouble starts inside the body, where <code>"2" * 9</code> turns out to be the string <code>"222222222"</code>, which cannot be added to a number.</p>
'''),
('Return values', '''
<h3>The return statement</h3>
<p>Usually you want to do something with the answer that a function has found. The <code>return</code> statement sends it back to the caller, and the call itself then behaves like a value:</p>
[[py]]
def add_tip(bill):
    return bill * 110 / 100

lunch = add_tip(20)
print(lunch)
print(add_tip(30) + add_tip(10))
print(round(add_tip(12.5)))
[[/py]]
<p>You can store the result, use it in a calculation or hand it straight to another function, as the last line does with <code>round</code>. A <code>return</code> also ends the function. If you write another line directly under it with the same indentation, that line will never run.</p>
<h3>Return or print?</h3>
<p>Beginners often mix these up, because in small programs they seem to do the same thing. They do not. <code>print</code> puts characters on the screen for a person to read. <code>return</code> gives a value to the program. The difference shows when you try to keep the answer:</p>
[[py]]
def show_half(n):
    print(n / 2)

def half(n):
    return n / 2

a = show_half(9)
b = half(9)
print("a is", a)
print("b is", b)
[[/py]]
<p>The first line of the output was printed by <code>show_half</code> while it was running. When the function ended it had nothing to give back, so <code>a</code> became <code>None</code>, the special value that means "nothing here". As a rule, let a function that calculates return its answer, and leave the printing to whoever called it. You can print a returned value at any time, but you cannot calculate with a printed one.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Working out the answer and then forgetting to return it. Python says nothing at that point. The error comes later, when the <code>None</code> is used somewhere: <code>unsupported operand type(s) for +: 'NoneType' and 'int'</code>. If you see <code>NoneType</code> in a message, look for a missing <code>return</code>.</p></div>
<h3>More than one return</h3>
<p>A body may contain several <code>return</code> statements, and the first one that is reached ends the function. This is handy when the answer becomes clear before all the work is done. Here is a test for prime numbers:</p>
[[py]]
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

for number in range(20, 50):
    if is_prime(number):
        print(number, end=" ")
[[/py]]
<p>As soon as one divisor turns up, we know that the number is not prime, and <code>return False</code> leaves both the loop and the function. We can only answer <code>True</code> after trying them all, which is why the last line stands outside the loop. Move it inside by accident and the function decides after a single test. It would then call 9 a prime, because 9 is not divisible by 2.</p>
<h3>Returning several values</h3>
<p>Write several values after <code>return</code>, with commas between them, and they all come back. If you put the same number of names on the left of the equals sign, each one receives a value:</p>
[[py]]
def share(sweets, children):
    return sweets // children, sweets % children

each, left = share(23, 4)
print("Each child gets", each, "and", left, "are left")
print(share(10, 3))
[[/py]]
<p>The parentheses in the last line of the output give away what is going on. Python packs the two values into one object called a <strong>tuple</strong>, a fixed row of values. Chapter 7 is about tuples and lists.</p>
'''),
('Default and keyword arguments', '''
<h3>Default values</h3>
<p>Some parameters have the same value nearly every time. You can write that value in the definition as a <strong>default</strong>, and then callers only mention it when they want something else:</p>
[[py]]
def add_tip(bill, percent=10):
    return bill * (100 + percent) / 100

print(add_tip(40))
print(add_tip(40, 15))
[[/py]]
<p>Parameters with a default have to come last. Python refuses a definition such as <code>def add_tip(percent=10, bill)</code> with a <code>SyntaxError</code>. Think about the call <code>add_tip(40)</code> and you will see why: nobody could tell which parameter the 40 was meant for.</p>
<h3>Keyword arguments</h3>
<p>You may also write the name of the parameter in the call. Then the position does not matter:</p>
[[py]]
def book(name, day, people=2, outside=False):
    print(name, day, "| people:", people, "| outside:", outside)

book("Tom", "Friday")
book("Tom", "Friday", outside=True)
book(day="Sunday", name="Emma", people=5)
[[/py]]
<p>In the second call we were happy with two people, so we skipped that parameter and changed only the last one. Names also make a call easier to read. Compare it with <code>book("Tom", "Friday", 2, True)</code>, where you have to look up the definition to find out what <code>True</code> stands for.</p>
<p>You can mix the two styles as long as the arguments without names come first. Be careful not to give the same parameter two values:</p>
[[py hata]]
def book(name, day, people=2):
    print(name, day, people)

book("Tom", "Friday", day="Sunday")
[[/py]]
<p><code>"Friday"</code> is the second argument, so it already went to <code>day</code>. Then the call tries to set <code>day</code> again.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 5.1: Calling a function defined as <code>def f(a, b=2)</code>.</caption>
<thead><tr><th scope="col">Call</th><th scope="col">What happens</th></tr></thead><tbody>
<tr><th scope="row"><code>f(1)</code></th><td><code>a</code> is 1 and <code>b</code> is 2, the default</td></tr>
<tr><th scope="row"><code>f(1, 5)</code></th><td><code>a</code> is 1 and <code>b</code> is 5</td></tr>
<tr><th scope="row"><code>f(b=5, a=1)</code></th><td><code>a</code> is 1 and <code>b</code> is 5</td></tr>
<tr><th scope="row"><code>f()</code></th><td><code>TypeError</code>: there is no value for <code>a</code></td></tr>
<tr><th scope="row"><code>f(b=5, 1)</code></th><td><code>SyntaxError</code>: the argument without a name comes too late</td></tr>
</tbody></table></div>
'''),
('Scope: where a name can be used', '''
<h3>Local and global names</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 5.2</span>
<p>The <strong>scope</strong> of a name is the part of the program in which it can be used. Names created inside a function are <strong>local</strong> to it. Names created at the outer level of the file are <strong>global</strong>.</p></div>
<p>Parameters are local, and so is every name to which the body assigns a value. They are created afresh for each call and disappear when the call ends. A function can also read global names:</p>
[[py]]
rate = 5

def interest(amount):
    extra = amount * rate / 100
    return extra

print(interest(200))
[[/py]]
<p>The opposite does not work. Nobody outside the function can see <code>extra</code>:</p>
[[py hata]]
def interest(amount):
    extra = amount * 5 / 100
    return extra

print(interest(200))
print(extra)
[[/py]]
<p>This may look like a nuisance, but it is a great help in larger programs. You can call a variable <code>i</code> or <code>total</code> in one function without worrying about the <code>i</code> or <code>total</code> in another.</p>
<h3>Assigning inside a function</h3>
<p>If you assign to a name inside a function, you get a new local variable, even when a global one with the same name exists. The global one is left alone.</p>
[[py]]
score = 10

def cheat():
    score = 1000
    print("Inside:", score)

cheat()
print("Outside:", score)
[[/py]]
<p>Python decides whether a name is local by looking at the whole body. One assignment anywhere is enough to make the name local everywhere in that function. This explains an error that surprises nearly everyone the first time:</p>
[[py hata]]
visits = 0

def count_visit():
    visits = visits + 1

count_visit()
[[/py]]
<p>Because of the assignment, <code>visits</code> is local. Python then tries to work out the right side, and the local <code>visits</code> has no value yet. There are two ways out. You can write <code>global visits</code> to say that you mean the outer variable, or you can pass the value in and return the new one:</p>
[[py]]
visits = 0

def count_visit():
    global visits
    visits = visits + 1

def one_more(n):
    return n + 1

count_visit()
visits = one_more(visits)
print(visits)
[[/py]]
<p>Most programmers prefer the second way. The line <code>visits = one_more(visits)</code> tells you what changes. The line <code>count_visit()</code> does not; you have to open the function to find out. Global names that never change, such as a tax rate, cause no such trouble.</p>
<h3>Functions that call other functions</h3>
<p>A function can call another one. While the second is working, the first waits and keeps its own local names. Python keeps all the waiting calls on the <strong>call stack</strong>, with the newest one on top.</p>
[[py]]
def area(side):
    return side * side

def frame(outer, inner):
    big = area(outer)
    small = area(inner)
    return big - small

print(frame(6, 4))
[[/py]]
<p>You have already seen this stack: it is the <code>Traceback</code> in an error message. It is printed with the oldest call first, so the main program is at the top, and the function where the error happened is at the bottom. Section 5.8 shows how to read it. We will need the call stack again in Chapter 12, where functions call themselves.</p>
'''),
('Passing a function to a function', '''
<h3>Functions are values too</h3>
<p>We said that <code>def</code> creates a function and attaches a name to it. If you write that name without parentheses, you get the function itself and not its result. This means that you can hand one function to another, just like a number or a string:</p>
[[py]]
def double(n):
    return n * 2

def show(f):
    for n in range(1, 6):
        print(f(n), end=" ")
    print()

show(double)
show(float)
[[/py]]
<p>Inside <code>show</code>, the name <code>f</code> refers to whatever function you passed in. Some built-in functions work in the same way. Normally <code>min</code> returns the smallest of the values you give it, and <code>max</code> the largest. Give either of them a function through the argument <code>key</code>, and it calls that function on every value and compares the results. Suppose that three people guess a number and the answer is 42. Who was closest?</p>
[[py]]
def distance(guess):
    return abs(guess - 42)

print(min(30, 47, 60))
print(min(30, 47, 60, key=distance))
[[/py]]
<p>The distances are 12, 5 and 18. The smallest is 5, so the answer is 47. Notice that you get the guess back and not its distance. In Chapters 6 and 7 you will use <code>key</code> again, to choose the order in which things are sorted.</p>
<h3>Small functions with lambda</h3>
<p>The function <code>distance</code> has a single line in its body, and we use it once. For such cases there is a shorter form. A <code>lambda</code> expression makes a function without a name. The parameters go before the colon, and the value of the expression after the colon is returned:</p>
[[py]]
print(min(30, 47, 60, key=lambda guess: abs(guess - 42)))
print(max("ant", "crocodile", "horse", key=lambda word: len(word)))
[[/py]]
<p>The built-in function <code>len</code> counts the characters in a string, so the second line finds the longest word. You will meet <code>len</code> again in Chapter 6. We did not really need that <code>lambda</code>, because <code>key=len</code> does the same job. A <code>lambda</code> can hold only a single expression. As soon as you need a second step, or want to use the function somewhere else, go back to <code>def</code> and give it a good name.</p>
'''),
('Documenting and testing', '''
<h3>Docstrings</h3>
<p>If the first line of a body is a string, Python treats it as the <strong>docstring</strong> of the function. It says in a sentence or two what the function does and what it returns. A comment is only visible in the source code, while a docstring stays with the function, so <code>help</code> and your editor can show it. Docstrings are normally written between three double quotes, which lets the text run over several lines.</p>
[[py]]
def is_leap(year):
    """Return True if year is a leap year."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0

print(is_leap.__doc__)
print(is_leap(2028), is_leap(2100))
[[/py]]
<p>To get the docstring, write the name of the function, a dot and <code>__doc__</code>, with two underscores on each side. Python reserves names of this form for its own use. You can also call <code>help(is_leap)</code> to read the same text.</p>
<h3>Testing with assert</h3>
<p>How do you know that the function is right? Try it on values whose answers you know. With <code>assert</code> you can keep these checks in the program. If the condition is true, nothing happens. If it is false, the program stops with an <code>AssertionError</code>.</p>
[[py]]
def is_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

assert is_leap(2028)
assert is_leap(2000)
assert not is_leap(2100)
assert not is_leap(2027)
print("All four checks passed")
[[/py]]
<p>The four years were not picked at random. There is one for each part of the rule: a normal leap year, a year divisible by 400, a century that is not a leap year, and an ordinary year. When you improve the function next month, run the same checks again.</p>
<h3>Type hints</h3>
<p>A docstring tells the reader what a function does. A <strong>type hint</strong> tells the reader what kind of values it works with. Write a colon and a type after a parameter, and an arrow and a type before the final colon:</p>
[[py]]
def add_tip(bill: float, percent: int = 10) -> float:
    """Return the bill with a tip added."""
    return bill * (100 + percent) / 100

print(add_tip(40))
print(add_tip(40, percent=15))
[[/py]]
<p>As the word says, these are only hints. Python does not check them, and a call with the wrong type is still accepted. They help the people who read your code, and a good editor uses them to underline suspicious calls. You do not need them in a ten-line program, but you will often see them in large ones.</p>
'''),
('Finding mistakes', '''
<h3>Reading a traceback</h3>
<p>Every programmer makes mistakes. Finding and repairing them is called <strong>debugging</strong>. If the program stopped with an error, Python has already told you a great deal. Here is an example with two levels:</p>
[[py hata]]
def with_tip(text):
    return float(text) * 1.1

print(with_tip("20 euros"))
[[/py]]
<p>Read it from the bottom. The last line gives the type of the error, <code>ValueError</code>, and the reason: the text <code>"20 euros"</code> cannot be turned into a number. The part above it shows where this happened, in line 2, inside <code>with_tip</code>. The part above that shows who called <code>with_tip</code>, namely line 4. The signs <code>~</code> and <code>^</code> point to the exact piece of the line.</p>
<p>The line that fails is not always the line to repair. There is nothing wrong with the function here. The call gave it a text that is not a number, and line 4 is where you have to look.</p>
<h3>Printing values on the way</h3>
<p>A wrong answer is harder, because there is no message at all. The next function should count the divisors of a number. The divisors of 6 are 1, 2, 3 and 6, so we expect 4, but we get 3. A temporary <code>print</code> inside the loop shows why:</p>
[[py]]
def count_divisors(n):
    count = 0
    for d in range(1, n):
        print("d:", d, "remainder:", n % d)   # temporary
        if n % d == 0:
            count += 1
    return count

print(count_divisors(6))
[[/py]]
<p>The loop stops at 5 and never tries 6 itself. The stop value has to be <code>n + 1</code>. When you have repaired it, delete the extra line and add a check such as <code>assert count_divisors(6) == 4</code>. If the same mistake ever comes back, you will know at once.</p>
<h3>Stopping with breakpoint</h3>
<p>If there are many values to look at, it is easier to stop the program and ask questions. At the line <code>breakpoint()</code> the program pauses and Python opens its debugger, <code>pdb</code>. Suppose you delete the temporary <code>print</code>, put this line just before <code>return count</code> and run the program from the command line. You will see something like this:</p>
<pre class="nt-code"><code>&gt; program.py(6)count_divisors()
-&gt; breakpoint()
(Pdb) p count
3
(Pdb) p d
5
(Pdb) c
3</code></pre>
<p>You type what comes after <code>(Pdb)</code>. The command <code>p</code> prints the value of an expression, <code>n</code> runs the next line and stops again, <code>c</code> continues, and <code>q</code> quits. Versions before Python 3.13 stop one line later, so there the first two lines show line 7 and <code>return count</code>. Most code editors offer the same thing with the mouse: click beside a line number to set a breakpoint, and the variables appear in a panel.</p>
<p>Whichever tool you choose, work in the same order. Find the smallest example that goes wrong. Work out by hand what each value should be, and compare. Start looking at the first value that differs. Chapter 9 shows how a program can deal with errors by itself.</p>
'''),
('Splitting a problem into functions', '''
<p>A long program written in one piece is hard to read and harder to repair. It is better to look for the separate jobs in it and to give each job a function. A few habits help:</p>
<ul>
<li>Let each function do one thing. If you cannot find a short name for it, it probably does too much.</li>
<li>Pass in what the function needs, and return what it finds out.</li>
<li>Keep calculating and printing apart.</li>
<li>Use verbs for actions, such as <code>print_order</code>, and names like <code>is_prime</code> for functions that answer yes or no.</li>
</ul>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 5.1: An online order</span>
<p>A shop charges 5 euros for delivery, but nothing for orders of 50 euros or more. Express delivery always costs 9 euros. We want to print the total for each customer. The delivery rule is a job of its own, so it gets its own function:</p>
[[py]]
def delivery(amount, express=False):
    """Return the delivery cost for an order."""
    if express:
        return 9
    if amount >= 50:
        return 0
    return 5

def print_order(name, price, count, express=False):
    amount = price * count
    cost = delivery(amount, express)
    print(f"{name}: {amount} + {cost} = {amount + cost} euros")

print_order("Tom", 12, 3)
print_order("Emma", 12, 5)
print_order("Oliver", 12, 5, express=True)
[[/py]]
<p>When the shop raises its delivery price, there is one function to change. And because <code>delivery</code> prints nothing, you can test it with a line like <code>assert delivery(50) == 0</code>.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 5.2: The road to 1</span>
<p>In Chapter 4 there was an exercise about the Collatz problem. Halve a number if it is even, multiply it by 3 and add 1 if it is odd, and repeat until you reach 1. That program did everything in one loop. But the rule for one step and the counting of steps are two different jobs:</p>
[[py]]
def next_number(n):
    """Return the number that follows n."""
    if n % 2 == 0:
        return n // 2
    return 3 * n + 1

def count_steps(n):
    """Return how many steps it takes to get from n to 1."""
    steps = 0
    while n != 1:
        n = next_number(n)
        steps += 1
    return steps

for start in range(5, 10):
    print(start, "needs", count_steps(start), "steps")
[[/py]]
<p>With the rule out of the way, the loop in <code>count_steps</code> is easy to read. We can also call it for as many starting numbers as we like.</p></div>
'''),
('Summary', '''
<ul>
<li><code>def</code> creates a function. Its body runs when the function is called, not when it is defined.</li>
<li>Parameters are the names in the definition, arguments the values in the call. They are matched by position or by name.</li>
<li><code>return</code> sends a value back and ends the function. A function that ends without it gives <code>None</code>.</li>
<li>To return several values, separate them with commas.</li>
<li>Parameters with a default value come last, and callers may leave them out.</li>
<li>A name assigned in the body is local. You can read global names inside a function. Changing them needs <code>global</code>, but returning a value is usually clearer.</li>
<li>You can pass a function to another function. <code>lambda</code> makes a small one from a single expression.</li>
<li>A docstring explains a function, and type hints say which types it expects. <code>assert</code> checks that it gives the answers you expect.</li>
<li>The last line of a traceback names the error and the reason. When an answer is wrong, look at the values on the way with <code>print</code> or <code>breakpoint</code>.</li>
</ul>
'''),
]
DENE = [
('<p>What does this program print?</p>[[py yalniz]]\ndef f(a, b=3):\n    return a - b\n\nprint(f(10), f(10, 4), f(b=1, a=2))\n[[/py]]',
 '<p>It prints <code>7 6 1</code>. The first call uses the default 3, and the second replaces it with 4. In the third the arguments have names, so their order is not important.</p>'),
('<p>Write a function that returns the smallest of three numbers. Do not use the built-in <code>min</code>.</p>',
 '[[py]]\ndef smallest(a, b, c):\n    result = a\n    if b < result:\n        result = b\n    if c < result:\n        result = c\n    return result\n\nprint(smallest(4, 9, 7), smallest(5, -8, -3))\n[[/py]]<p>Start by assuming that the first number is the smallest, then let the other two correct you.</p>'),
('<p>Why does this program print <code>None</code>, and what is missing?</p>[[py]]\ndef add(a, b):\n    total = a + b\n\nprint(add(3, 4))\n[[/py]]',
 '<p>The function adds the numbers but never returns the total. Put <code>return total</code> at the end of the body.</p>'),
('<p>Write a function that takes two numbers and returns both of them, the larger one first. How do you give each result its own name?</p>',
 '[[py]]\ndef larger_first(a, b):\n    if a >= b:\n        return a, b\n    return b, a\n\nhigh, low = larger_first(3, 8)\nprint("High:", high)\nprint("Low:", low)\n[[/py]]<p>Separate the values with a comma after <code>return</code>, and write two names on the left of the call. The first value goes to <code>high</code> and the second to <code>low</code>.</p>'),
('<p>Write a function that takes a price and a discount in percent and returns the reduced price. If no discount is given, it should take off 20%.</p>',
 '[[py]]\ndef sale_price(price, discount=20):\n    """Return the price after the discount."""\n    return price * (100 - discount) / 100\n\nprint(sale_price(80))\nprint(sale_price(80, discount=50))\n[[/py]]'),
('<p>Inside a function, <code>print(total)</code> works with a global <code>total</code>, but <code>total = total + x</code> does not. Why?</p>',
 '<p>An assignment makes <code>total</code> local in the whole body, and the local variable has no value when the right side is worked out. That is an <code>UnboundLocalError</code>. A body that only reads <code>total</code> has no local variable of that name, so Python finds the global one.</p>'),
('<p>Use <code>max</code> and a <code>lambda</code> to find which of the numbers 40, 52 and 47 has the largest last digit.</p>',
 '[[py]]\nprint(max(40, 52, 47, key=lambda n: n % 10))\n[[/py]]<p>Python compares the last digits 0, 2 and 7. The 7 belongs to 47, so 47 is printed.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, "Defining Functions", <a href="https://docs.python.org/3/tutorial/controlflow.html#defining-functions">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>Programming FAQ</em>, <a href="https://docs.python.org/3/faq/programming.html">docs.python.org/3/faq/programming.html</a>: the rules for local and global variables.',
    'Python Software Foundation, <em>The Python Standard Library</em>, pdb, <a href="https://docs.python.org/3/library/pdb.html">docs.python.org/3/library/pdb.html</a>: the commands of the debugger.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

T, P, D, V, K, B = 'Defining and calling', 'Parameters', 'Return values', 'Default and keyword arguments', 'Scope', 'Splitting a problem'
SORULAR = [
dict(tur='kod', konu=T, ad='In Which Order?', yan=True, soru='<p class="dsq-q">Which lines does this program print, and in what order?</p>[[py yalniz]]\ndef inner():\n    print("B")\n\ndef outer():\n    print("A")\n    inner()\n    print("C")\n\nprint("D")\nouter()\n[[/py]]',
     cevap='<pre>D\nA\nB\nC</pre><ul><li>Definitions print nothing, so <code>D</code> comes first.</li><li><code>outer</code> waits while <code>inner</code> runs, then carries on with its last line.</li></ul>'),
dict(tur='mc', konu=P, ad='Parameter or Argument?', soru='<p class="dsq-q">A program has <code>def area(width, height):</code> and later <code>area(4, 6)</code>. Which statement is right?</p>',
     sik=['4 and 6 are parameters; <code>width</code> and <code>height</code> are arguments', '4 and 6 are arguments; <code>width</code> and <code>height</code> are parameters', '4 and <code>width</code> are parameters; 6 and <code>height</code> are arguments', 'The two words mean the same, so any of these is correct'], dogru=1,
     neden='Parameters are the names in the definition, and arguments are the values in the call.'),
dict(tur='kod', konu=D, ad='Two Lines of Output', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ndef triple(x):\n    print(x * 3)\n\ny = triple(5)\nprint(y)\n[[/py]]',
     cevap='<pre>15\nNone</pre><p>The 15 is printed inside the function. The function returns nothing, so <code>y</code> is <code>None</code>.</p>'),
dict(tur='klasik', konu=D, ad='The Largest Digit', yan=True, soru='<p class="dsq-q">Write a function <code>largest_digit(n)</code> that returns the largest digit of a positive whole number, for example 8 for 2835.</p>',
     cevap='[[py]]\ndef largest_digit(n):\n    best = 0\n    while n > 0:\n        best = max(best, n % 10)\n        n //= 10\n    return best\n\nprint(largest_digit(2835))\nprint(largest_digit(1000))\n[[/py]]<p>Each time round, <code>% 10</code> reads the last digit and <code>// 10</code> removes it. <code>max</code> keeps the larger of this digit and the best one so far.</p>'),
dict(tur='mc', konu=D, ad='The First return', soru='<p class="dsq-q">What does <code>size(3)</code> return?</p>[[py yalniz]]\ndef size(n):\n    if n < 10:\n        return "small"\n    if n < 100:\n        return "medium"\n    return "large"\n[[/py]]',
     sik=['<code>"small"</code>', '<code>"medium"</code>', '<code>"small medium"</code>', '<code>"large"</code>'], dogru=0,
     neden='3 passes both tests, but the function ends at the first <code>return</code> it reaches. The second test is never made.'),
dict(tur='klasik', konu=D, ad='Home Too Early', yan=True, soru='<p class="dsq-q">There are three a\'s in "banana". Why does this function find none?</p>[[py]]\ndef count_a(word):\n    count = 0\n    for letter in word:\n        if letter == "a":\n            count += 1\n        return count\n\nprint(count_a("banana"))\n[[/py]]',
     cevap='<p>Look at the indentation of <code>return</code>. It belongs to the loop, so the function ends after the first letter, and that is a b.</p><p>Move the line to the left, level with <code>for</code>:</p><pre>    for letter in word:\n        if letter == "a":\n            count += 1\n    return count</pre><p>Now the answer is 3.</p>'),
dict(tur='iz', konu=K, ad='Two Variables Called x', soru='<p class="dsq-q">Is the <code>x</code> in the function the same variable as the <code>x</code> outside? What is printed?</p>',
     kod='[[iz]]\nx = 1  #: This <code>x</code> is global.\ndef f(x):  #: The function is created.\n    x = x * 10  #: Only the local <code>x</code> changes.\n    return x  #: 70 goes back and the local <code>x</code> is gone.\n\ny = f(7)  #: The local <code>x</code> starts as 7.\nprint(x, y)  #: The global <code>x</code> is still 1.\n[[/iz]]'),
dict(tur='mc', konu=V, ad='Which Call Fails?', soru='<p class="dsq-q">A function is defined as <code>def box(width, height, colour="blue"):</code>. Which call gives an <strong>error</strong>?</p>',
     sik=['<code>box(3, 4)</code>', '<code>box(3, 4, "green")</code>', '<code>box(height=4, width=3)</code>', '<code>box(3, colour="red")</code>'], dogru=3,
     neden='The last call gives no value for <code>height</code>, which has no default, so Python raises a <code>TypeError</code>.'),
dict(tur='klasik', konu=V, ad='The Place of a Default', soru='<p class="dsq-q">Why does Python reject <code>def rent(days=1, price):</code>, and how would you repair it?</p>',
     cevap='<p>A parameter without a default cannot follow one that has a default, so this is a <code>SyntaxError</code>. If it were allowed, nobody could say what the 30 in <code>rent(30)</code> meant.</p><p>Swap them: <code>def rent(price, days=1):</code></p>'),
dict(tur='kod', konu=K, ad='Which n?', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nn = 8\n\ndef clear():\n    n = 0\n    return n\n\nclear()\nprint(n)\nn = clear()\nprint(n)\n[[/py]]',
     cevap='<pre>8\n0</pre><ul><li>The assignment in the body creates a local <code>n</code>. The first call changes nothing outside, and its result is thrown away.</li><li>The second time, the returned 0 is assigned to the global <code>n</code>.</li></ul>'),
dict(tur='mc', konu=K, ad='UnboundLocalError', soru='<p class="dsq-q">Why does calling <code>add_visit()</code> give an <code>UnboundLocalError</code>?</p>[[py yalniz]]\nvisits = 0\n\ndef add_visit():\n    visits = visits + 1\n[[/py]]',
     sik=['A function is not able to read global variables', 'The function does not have a <code>return</code> statement', 'In the body <code>visits</code> is local and has no value yet', 'A variable must be a parameter before it can be used'], dogru=2,
     neden='The assignment makes the name local in the whole body, so the right side asks for a local value that does not exist yet.'),
dict(tur='kod', konu=B, ad='Handing Over a Function', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ndef show(f, a, b):\n    print("Result:", f(a, b))\n\nshow(max, 4, 9)\nshow(lambda x, y: x * y, 4, 9)\nprint(max(-7, 4, 5, key=abs))\n[[/py]]',
     cevap='<pre>Result: 9\nResult: 36\n-7</pre><ul><li>Inside <code>show</code>, the name <code>f</code> stands for <code>max</code> in the first call and for the <code>lambda</code> in the second.</li><li>With <code>key=abs</code> the numbers 7, 4 and 5 are compared, but <code>max</code> returns the original value.</li></ul>'),
dict(tur='klasik', konu=B, ad='Two Jobs in One Function', yan=True, soru='<p class="dsq-q">This function calculates and prints. How would you change it so that the volume can be used in other calculations too?</p>[[py]]\ndef cube(side):\n    print("Volume:", side ** 3)\n\ncube(5)\n[[/py]]',
     cevap='<p>Return the volume and let the caller print it:</p><pre>def cube_volume(side):\n    return side ** 3\n\nprint("Volume:", cube_volume(5))\nboth = cube_volume(5) + cube_volume(2)</pre><p>The new function is also easy to check with <code>assert</code>.</p>'),
dict(tur='klasik', konu=B, ad='Reading a Traceback', yan=True, soru='<p class="dsq-q">In which line did the error happen? Is that the line to repair?</p>[[py hata]]\ndef each(total, people):\n    return total / people\n\nprint(each(90, 3))\nprint(each(60, 0))\n[[/py]]',
     cevap='<p>The last part of the traceback says line 2, where the division is.</p><p>But the function works for 90 and 3. The part above shows the real reason: the call in line 5 gives 0 for <code>people</code>. If 0 is a value that can really occur, the function needs an <code>if</code> for that case.</p>'),
dict(tur='klasik', konu=B, ad='Perfect Numbers', soru='<p class="dsq-q">A perfect number equals the sum of its smaller divisors, as 6 = 1 + 2 + 3. Use a function for the sum of the divisors, and find the perfect numbers up to 1000.</p>',
     cevap='[[py]]\ndef divisor_sum(n):\n    total = 0\n    for d in range(1, n // 2 + 1):\n        if n % d == 0:\n            total += d\n    return total\n\nfor n in range(2, 1001):\n    if divisor_sum(n) == n:\n        print(n, end=" ")\n[[/py]]<p>No divisor smaller than the number itself can be larger than half of it, so the loop stops at <code>n // 2</code>.</p>'),
]
