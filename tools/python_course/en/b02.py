OZET = {
    'sunum': 'Slides for Chapter 2 of Programming with Python: variables and assignment, the basic types, order of operations, conversion, decimal numbers and f-strings.',
    'not': 'Lecture notes for Chapter 2 of Programming with Python: naming values, int, float, str, bool and None, operators, conversion, rounding, and code you can run.',
    'soru': 'Study questions for Chapter 2 of Programming with Python: assignment, names, division and remainders, precedence, conversion and rounding, each with an answer.',
}
KONULAR = ['Variables', 'Basic types', 'Operators', 'Conversion', 'Decimal numbers', 'f-strings']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Variables</strong><p>Say what an assignment does, and choose names that are legal and clear.</p></div>
  <div class="ds-deck__card"><strong>Types</strong><p>Recognise whole numbers, decimal numbers, strings, truth values and <code>None</code>.</p></div>
  <div class="ds-deck__card"><strong>Expressions</strong><p>Work out what an expression gives, using the order of operations.</p></div>
  <div class="ds-deck__card"><strong>Conversion</strong><p>Turn a value into another type, and know how far to trust decimal numbers.</p></div>
</div>'''),
('Variables', 'Giving a Value a Name', '', '''
[[py]]
nights = 3
price = 64
total = nights * price
print(total)
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>variable</strong> is a name that refers to a value.</li>
  <li>The sign <code>=</code> is an <strong>assignment</strong>. Python works out the right side, then attaches the name on the left to the result.</li>
  <li>The two sides cannot be swapped: <code>nights * price = total</code> is a syntax error.</li>
  <li>You do not announce the type. Python sees it from the value.</li>
</ul>'''),
('Variables', 'Choosing Names', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Name</th><th>Allowed?</th><th>Why</th></tr></thead>
  <tbody>
    <tr><td><code>room_count</code></td><td>Yes</td><td>Words are joined with underscores.</td></tr>
    <tr><td><code>player2</code></td><td>Yes</td><td>A digit is fine, except at the start.</td></tr>
    <tr><td><code>2nd_player</code></td><td>No</td><td>It starts with a digit.</td></tr>
    <tr><td><code>room-count</code></td><td>No</td><td>Python reads the dash as a minus sign.</td></tr>
    <tr><td><code>class</code></td><td>No</td><td>The language keeps this word for itself.</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>Capital letters count: <code>Total</code> and <code>total</code> are different names.</li>
  <li>By convention, a value that never changes is written in capitals, as in <code>VAT_RATE = 0.19</code>.</li>
</ul>'''),
('Variables', 'Swapping Two Values', 'Step by step', '''
[[iz]]
first = "Emma"  #: Emma is first in the queue.
second = "Tom"  #: Tom is second.
spare = first  #: A third name now refers to <code>"Emma"</code>.
first = second  #: <code>first</code> moves to <code>"Tom"</code>. We can still reach Emma through <code>spare</code>.
second = spare  #: The saved value goes to <code>second</code>.
print(first, second)  #: They have changed places.
[[/iz]]
<p style="margin-top:10px">Python also has a one-line version, <code>first, second = second, first</code>. It reads both values on the right before it changes any name.</p>'''),
('Variables', 'Updating a Value', '', '''
[[py]]
battery = 80
battery = battery - 15
print(battery)
battery += 30
print(battery)
[[/py]]
<ul style="margin-top:12px">
  <li>Read the second line from the right: take the present value, subtract 15, and call the result <code>battery</code> again.</li>
  <li><code>battery += 30</code> is short for <code>battery = battery + 30</code>. There are also <code>-=</code>, <code>*=</code> and <code>/=</code>.</li>
  <li>The name needs a value before you can update it. Otherwise you get a <code>NameError</code>.</li>
</ul>'''),
('Basic types', 'Five Basic Types', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Type</th><th>What it holds</th><th>Examples</th></tr></thead>
  <tbody>
    <tr><td><code>int</code></td><td>A whole number</td><td><code>42</code>, <code>-7</code>, <code>1_000_000</code></td></tr>
    <tr><td><code>float</code></td><td>A number with a decimal point</td><td><code>3.14</code>, <code>-0.5</code>, <code>2.0</code></td></tr>
    <tr><td><code>str</code></td><td>Text, called a string</td><td><code>"Lisbon"</code>, <code>"42"</code></td></tr>
    <tr><td><code>bool</code></td><td>A truth value</td><td><code>True</code>, <code>False</code></td></tr>
    <tr><td><code>NoneType</code></td><td>"There is no value"</td><td><code>None</code></td></tr>
  </tbody>
</table>
[[py]]
print(type(42), type("42"))
print(type(2.0), type(True))
[[/py]]
<p style="margin-top:8px">Ask <code>type</code> if you are not sure; <code>class</code> in the output means type. With quotation marks, 42 is text.</p>'''),
('Basic types', 'Two Kinds of Number', '', '''
[[py]]
print(2 ** 80)
print(9 / 3, 9 // 3)
print(4 + 1.5)
population = 448_000_000
print(population)
[[/py]]
<ul style="margin-top:12px">
  <li>An <code>int</code> can be as large as your memory allows.</li>
  <li>A <code>float</code> has a fixed size and keeps about 15 to 17 significant digits.</li>
  <li>Mix the two in one calculation and the result is a <code>float</code>.</li>
  <li>The operator <code>/</code> always gives a <code>float</code>, even for 9 / 3.</li>
</ul>'''),
('Operators', 'Arithmetic Operators', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Operator</th><th>What it does</th><th>Example</th><th>Result</th></tr></thead>
  <tbody>
    <tr><td><code>+</code> &nbsp; <code>-</code></td><td>Add, subtract</td><td><code>23 - 4</code></td><td><code>19</code></td></tr>
    <tr><td><code>*</code></td><td>Multiply</td><td><code>23 * 4</code></td><td><code>92</code></td></tr>
    <tr><td><code>/</code></td><td>Divide</td><td><code>23 / 4</code></td><td><code>5.75</code></td></tr>
    <tr><td><code>//</code></td><td>Divide and round down</td><td><code>23 // 4</code></td><td><code>5</code></td></tr>
    <tr><td><code>%</code></td><td>Remainder</td><td><code>23 % 4</code></td><td><code>3</code></td></tr>
    <tr><td><code>**</code></td><td>Power</td><td><code>2 ** 6</code></td><td><code>64</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">With strings, <code>+</code> joins and <code>*</code> repeats: <code>"no" * 3</code> gives <code>"nonono"</code>.</div>'''),
('Operators', 'What // and % Are Good For', '', '''
[[py]]
eggs = 100
boxes = eggs // 12
left = eggs % 12
print(boxes, "boxes,", left, "eggs left")
[[/py]]
<ul style="margin-top:12px">
  <li><code>//</code> counts how many full groups there are, and <code>%</code> tells you what is left over.</li>
  <li><code>n % 2</code> is 0 for even numbers and 1 for odd ones.</li>
  <li>For a positive whole number, <code>n % 10</code> is the last digit and <code>n // 10</code> is everything before it.</li>
  <li><code>//</code> rounds down even below zero, so <code>-7 // 2</code> is <code>-4</code>.</li>
</ul>'''),
('Operators', 'Order of Operations', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Order</th><th>Operator</th><th>Remark</th></tr></thead>
  <tbody>
    <tr><td>1</td><td><code>( )</code></td><td>Whatever is in parentheses comes first.</td></tr>
    <tr><td>2</td><td><code>**</code></td><td>Works from the right: <code>2 ** 3 ** 2</code> = 2⁹</td></tr>
    <tr><td>3</td><td><code>-x</code></td><td>That is why <code>-3 ** 2</code> = -9</td></tr>
    <tr><td>4</td><td><code>*</code> <code>/</code> <code>//</code> <code>%</code></td><td>From left to right</td></tr>
    <tr><td>5</td><td><code>+</code> <code>-</code></td><td>From left to right</td></tr>
  </tbody>
</table>
[[py]]
print(30 - 8 / 4 * 5)
print((30 - 8) / (4 * 5))
[[/py]]'''),
('Conversion', 'From One Type to Another', '', '''
[[repl]]
int("365")
int(7.8)
float("7.8")
"Room " + str(12)
bool(0)
bool("0")
[[/repl]]
<ul style="margin-top:12px">
  <li><code>int</code> cuts off the decimal part. It does not round.</li>
  <li><code>str</code> turns a number into text, so that you can join it to other text.</li>
  <li><code>bool</code> gives <code>False</code> for zero, for an empty string and for <code>None</code>. All other numbers and strings are <code>True</code>.</li>
</ul>'''),
('Conversion', 'When Conversion Fails', '', '''
[[py hata]]
answer = "1.5"    # the text we got from input
hours = int(answer)
print(hours * 2)
[[/py]]
<ul style="margin-top:12px">
  <li>Given a string, <code>int</code> accepts only a whole number. <code>"1.5"</code> is not one.</li>
  <li>If the answer may have a decimal part, read it with <code>float(input(...))</code>.</li>
</ul>'''),
('Decimal numbers', 'Why 0.1 + 0.2 Is Not 0.3', '', '''
[[py]]
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)   # are they equal?
print(f"{0.1:.20f}")      # 20 decimal places
print(0.5 + 0.25)
[[/py]]
<ul style="margin-top:12px">
  <li>The computer stores a <code>float</code> in binary (only 0s and 1s), with a limited number of digits.</li>
  <li>In decimal, 1/3 goes on for ever. In binary, 0.1 does the same, so Python keeps the nearest number it can store.</li>
  <li>One half and one quarter are exact in binary, so the last sum is exact too.</li>
  <li>Most other languages use the same number format and give the same result.</li>
</ul>'''),
('Decimal numbers', 'Rounding and Comparing', '', '''
[[py]]
total = 0.1 + 0.2
print(round(total, 2))
print(abs(total - 0.3) < 0.000001)
print(round(0.5), round(1.5))
[[/py]]
<ul style="margin-top:12px">
  <li><code>round(x, n)</code> keeps <code>n</code> decimal places. Without <code>n</code> you get a whole number.</li>
  <li>Do not test floats with <code>==</code>. Check that the difference is tiny; <code>abs</code> removes its minus sign.</li>
  <li>A number exactly in the middle goes to the nearest <strong>even</strong> number.</li>
  <li>For money, count in cents. Whole numbers add up exactly.</li>
</ul>'''),
('f-strings', 'Printing with f-strings', '', '''
[[py]]
city = "Lisbon"
degrees = 23.456
print(f"{city}: {degrees} degrees")
print(f"{city}: {degrees:.1f} degrees")
print(f"{degrees * 9 / 5 + 32 = }")
[[/py]]
<ul style="margin-top:12px">
  <li>Put an <code>f</code> before the quotation mark. Whatever you write in curly brackets is worked out and placed in the text.</li>
  <li><code>:.1f</code> shows one decimal place. The variable itself does not change.</li>
  <li>With <code>=</code> at the end, the expression is printed as well, which helps when you look for a mistake.</li>
</ul>'''),
('f-strings', 'Putting It Together: Sharing a Bill', '', '''
[[py girdi="86.40|10|3"]]
bill = float(input("Bill: "))
percent = float(input("Tip in percent: "))
people = int(input("How many people: "))
tip = bill * percent / 100
total = bill + tip
print(f"Tip: {tip:.2f} euros")
print(f"Total: {total:.2f} euros")
print(f"Each person pays {total / people:.2f} euros")
[[/py]]
<p style="margin-top:12px">The number of people is an <code>int</code>, and the other two may have decimals. We round only when we print, so no small error is carried into the next step.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>In an assignment the right side is worked out first, and then the name is attached to the result.</li>
  <li>The basic types are <code>int</code>, <code>float</code>, <code>str</code>, <code>bool</code> and <code>NoneType</code>.</li>
  <li><code>/</code> gives a <code>float</code>, <code>//</code> counts full groups, <code>%</code> gives the remainder.</li>
  <li>Powers come before multiplication, and multiplication before addition.</li>
  <li><code>int</code> cuts, <code>round</code> rounds.</li>
  <li>Most decimal numbers are stored approximately, so do not compare them with <code>==</code>.</li>
  <li>An f-string puts values into text and controls how they look.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>: An Informal Introduction to Python; Floating-Point Arithmetic, docs.python.org/3/tutorial.</li>
  <li>Python Software Foundation, <em>The Python Standard Library</em>: Built-in Types, docs.python.org/3/library/stdtypes.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'A program needs a way to remember things: a price, a name, the number of people at a table. This chapter is about the values a program works with and the names we give them. You will meet the basic types, the operators that combine values, and the rules for what is calculated first. We also look at a famous surprise, the reason why 0.1 + 0.2 is not quite 0.3. At the end, f-strings let you print results that are pleasant to read.'
CIKTILAR = [
    ('Variables', 'Say what an assignment does, and choose names that are legal and clear.'),
    ('Types', 'Recognise whole numbers, decimal numbers, strings, truth values and <code>None</code>.'),
    ('Expressions', 'Work out the value and the type of an expression, using the order of operations.'),
    ('Conversion', 'Turn values into other types, and round and compare decimal numbers safely.'),
]
NOT = [
('Variables and assignment', '''
<h3>Naming a value</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 2.1</span>
<p>A <strong>variable</strong> is a name that refers to a value. Attaching a name to a value is called <strong>assignment</strong>, and we write it with the sign <code>=</code>.</p></div>
<p>Suppose you are booking a hotel room. You know the number of nights and the price of one night, and you want the total:</p>
[[py]]
nights = 3
price = 64
total = nights * price
print(total)
[[/py]]
<p>Read the third line from right to left. Python first calculates <code>nights * price</code>, and only then attaches the name <code>total</code> to the answer. The sign looks like the equals sign from school, but it is an instruction and not a statement about two equal things. That is why you cannot turn it round: <code>nights * price = total</code> is a syntax error, because there must be a name on the left.</p>
<p>You do not have to create a variable before you use it, as you do in some languages. The first assignment creates it. If you use a name that has never been given a value, Python stops with a <code>NameError</code>.</p>
<h3>Changing a value</h3>
<p>You can attach a name to a new value at any time. Very often the new value depends on the old one:</p>
[[py]]
battery = 80
battery = battery - 15
print(battery)
battery += 30
print(battery)
[[/py]]
<p>As an equation, the second line would be nonsense. As an instruction it is perfectly sensible: take the battery level we have now, subtract 15, and use the same name for the result. Programmers do this so often that there is a shorter form. <code>battery += 30</code> means <code>battery = battery + 30</code>, and the other arithmetic <strong>operators</strong> (signs such as <code>+</code> and <code>*</code>) have short forms too, such as <code>-=</code>, <code>*=</code> and <code>/=</code>.</p>
<h3>Swapping two values</h3>
<p>Emma and Tom want to change places in a queue. The first attempt loses somebody:</p>
[[py]]
first = "Emma"
second = "Tom"
first = second
second = first
print(first, second)
[[/py]]
<p>After the third line no name refers to <code>"Emma"</code> any more, so the fourth line can only copy Tom back. You could save Emma under a third name first: <code>spare = first</code>, then <code>first = second</code>, and finally <code>second = spare</code>. Python also lets you do the whole swap on one line:</p>
[[py]]
first = "Emma"
second = "Tom"
first, second = second, first
print(first, second)
[[/py]]
<p>This works because Python reads both values on the right before it touches the names on the left.</p>
<h3>Good names</h3>
<p>A name may contain letters, digits and underscores, but it cannot start with a digit, and spaces and dashes are not allowed. A few words, such as <code>if</code>, <code>for</code> and <code>class</code>, belong to the language, so you cannot use them either. Capital letters matter: <code>Total</code> and <code>total</code> are two variables.</p>
<p>Within these rules, choose a name that says what the value is. A month from now you will understand <code>room_price</code> at once, while <code>rp</code> will send you back through the program to find out what it meant. Python programmers write names in small letters and join words with underscores. When a value is meant to stay the same for the whole program, they write it in capitals, as in <code>VAT_RATE = 0.19</code>. Python does not enforce this. It is a message to other people.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Using the name of a built-in function for a variable. In this program <code>str</code> now means a street, and the function <code>str</code> is out of reach:</p>
[[py hata]]
str = "Baker Street"
print("Number " + str(221))
[[/py]]
<p>Python accepts the first line without a word. The trouble starts later, when you need the function. The words <code>not callable</code> in the message mean that a piece of text cannot be used like a function. The names <code>input</code> and <code>int</code> are popular victims, and so are <code>sum</code> and <code>max</code>, two functions you will meet later.</p></div>
'''),
('The basic types', '''
<p>Every value has a <strong>type</strong>. The type tells Python what sort of thing the value is and what you may do with it. You can ask for it with the function <code>type</code>:</p>
[[py]]
print(type(42))
print(type(2.0))
print(type("42"))
print(type(True))
print(type(None))
[[/py]]
<p>The word <code>class</code> in the output is another word for type. Classes are the subject of Chapter 11; for now, look at the name in quotation marks.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 2.1: The basic types.</caption>
<thead><tr><th scope="col">Type</th><th scope="col">What it holds</th><th scope="col">Examples</th></tr></thead><tbody>
<tr><th scope="row"><code>int</code></th><td>A whole number</td><td><code>42</code>, <code>-7</code></td></tr>
<tr><th scope="row"><code>float</code></th><td>A number with a decimal point</td><td><code>3.14</code>, <code>2.0</code></td></tr>
<tr><th scope="row"><code>str</code></th><td>Text</td><td><code>"Lisbon"</code></td></tr>
<tr><th scope="row"><code>bool</code></th><td>A truth value</td><td><code>True</code>, <code>False</code></td></tr>
<tr><th scope="row"><code>NoneType</code></th><td>Only the value <code>None</code></td><td><code>None</code></td></tr>
</tbody></table></div>
<h3>Numbers</h3>
<p>Whole numbers in Python can grow as large as you like, or at least until the memory is full. Long numbers are hard to read, so you may put underscores between the digits. Python ignores them.</p>
[[py]]
print(2 ** 80)
print(448_000_000)
[[/py]]
<p>A <code>float</code> is different. It has a fixed size and keeps roughly 15 to 17 significant digits, which is plenty for measurements but not perfect, as we shall see. The decimal point decides the type: <code>2</code> is an <code>int</code> and <code>2.0</code> is a <code>float</code>, although they are equal. For very large or very small numbers you can write a power of ten, so <code>1.5e3</code> means 1.5 × 10³.</p>
<h3>Text, truth values and None</h3>
<p>Anything in quotation marks is a string, even if it contains only digits. A telephone number is a good example of digits that are really text, since nobody adds up telephone numbers. Chapter 6 is all about strings.</p>
<p>The type <code>bool</code> has just two values, <code>True</code> and <code>False</code>, both with a capital letter. You will not often type them yourself. They usually come from a comparison:</p>
[[py]]
speed = 57
print(speed > 50)
print(speed < 30)
[[/py]]
<p>We use comparisons in Chapter 3 to make decisions. The last value in the table, <code>None</code>, means that there is no value. It is not the same as zero. A shop that sold zero umbrellas today and a shop that has not sent its report yet are in different situations.</p>
<h3>The type belongs to the value</h3>
<p>A name has no type of its own. It can refer to a number now and to a string later:</p>
[[py]]
answer = 7
print(type(answer))
answer = "seven"
print(type(answer))
[[/py]]
<p>Python allows this, but it makes a program harder to follow. It is better to use a second name for the second thing.</p>
'''),
('Operators and precedence', '''
<h3>Arithmetic</h3>
<p>A piece of code that produces a value is called an <strong>expression</strong>. <code>23 / 4</code> is an expression, and so is <code>nights * price</code>. Table 2.2 lists the arithmetic operators you can use in one.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 2.2: Arithmetic operators.</caption>
<thead><tr><th scope="col">Operator</th><th scope="col">What it does</th><th scope="col">Example</th><th scope="col">Result</th></tr></thead><tbody>
<tr><th scope="row"><code>+</code>, <code>-</code></th><td>Add, subtract</td><td><code>23 - 4</code></td><td><code>19</code></td></tr>
<tr><th scope="row"><code>*</code></th><td>Multiply</td><td><code>23 * 4</code></td><td><code>92</code></td></tr>
<tr><th scope="row"><code>/</code></th><td>Divide</td><td><code>23 / 4</code></td><td><code>5.75</code></td></tr>
<tr><th scope="row"><code>//</code></th><td>Divide and round down</td><td><code>23 // 4</code></td><td><code>5</code></td></tr>
<tr><th scope="row"><code>%</code></th><td>Remainder</td><td><code>23 % 4</code></td><td><code>3</code></td></tr>
<tr><th scope="row"><code>**</code></th><td>Power</td><td><code>2 ** 6</code></td><td><code>64</code></td></tr>
</tbody></table></div>
<p>Adding, subtracting or multiplying two whole numbers gives a whole number. As soon as one <code>float</code> takes part, the result is a <code>float</code>. Ordinary division gives a <code>float</code> every time, even when nothing is left over:</p>
[[py]]
print(5 * 4)
print(5 * 4.0)
print(8 / 2)
[[/py]]
<h3>Full groups and leftovers</h3>
<p>The operators <code>//</code> and <code>%</code> belong together. If you pack 100 eggs into boxes of twelve, the first tells you how many boxes you fill and the second how many eggs stay on the table:</p>
[[py]]
eggs = 100
boxes = eggs // 12
left = eggs % 12
print(boxes, "boxes,", left, "eggs left")
[[/py]]
<p>You will find more uses for the remainder than you might expect. A number is even when <code>n % 2</code> is 0. The last digit of a positive whole number is <code>n % 10</code>. Ten hours after 20:00 it is <code>(20 + 10) % 24</code>, that is, six in the morning.</p>
<p>Be careful with negative numbers. <code>//</code> does not cut off the decimal part, it rounds <em>down</em>:</p>
[[py]]
print(7 // 2, 7 % 2)
print(-7 // 2, -7 % 2)
[[/py]]
<p>Exactly, -7 / 2 is -3.5, and the next whole number below that is -4. The remainder fits this answer, because -4 × 2 + 1 = -7.</p>
<h3>What comes first?</h3>
<p>The order is the one you know from mathematics: parentheses, then powers, then multiplication and division, then addition and subtraction. Operators on the same level are applied from left to right. Powers are the exception and go from right to left.</p>
[[py]]
print(30 - 8 / 4 * 5)
print((30 - 8) / (4 * 5))
print(2 ** 3 ** 2)
print(-3 ** 2)
[[/py]]
<p>In the first line Python divides 8 by 4, multiplies by 5, and subtracts the result from 30. The third line means 2 ** 9. The last line surprises many people: the power is applied before the minus sign, so the answer is -9. If you want to square minus three, write <code>(-3) ** 2</code>.</p>
<p>You do not get extra marks for leaving out parentheses. If you had to think about the order, the next reader will have to think about it too, so put them in.</p>
<h3>Operators and strings</h3>
<p>Two of these operators also work with text. A plus sign joins strings, and a star repeats one:</p>
[[py]]
print("sun" + "flower")
print("no" * 3)
[[/py]]
'''),
('Converting between types', '''
<p>What should <code>"5" + 3</code> be, 8 or <code>"53"</code>? Python refuses to guess and gives a <code>TypeError</code>. You have to say what you want by converting one of the values. The functions have the same names as the types:</p>
[[py]]
days = int("365")
print(days + 1)
print("Room " + str(12))
print(float("7.8"))
print(int(7.8), int(-7.8))
[[/py]]
<p>Look at the last line. When <code>int</code> gets a decimal number, it simply drops everything after the point, so 7.8 becomes 7 and not 8. Use <code>round</code> if you want the nearest whole number.</p>
<p>A conversion makes a new value and leaves the old one alone. If you write <code>int(age)</code> on a line by itself, the result is lost. Write <code>age = int(age)</code> to keep it.</p>
<h3>Converting to True or False</h3>
<p>Any value can be turned into a truth value. Zero, the empty string and <code>None</code> count as <code>False</code>; all other numbers and strings count as <code>True</code>.</p>
[[py]]
print(bool(0), bool(0.0), bool(""), bool(None))
print(bool(-5), bool("0"), bool(" "))
[[/py]]
<p>The strings <code>"0"</code> and <code>" "</code> each contain one character, so they are not empty. In the other direction, <code>True</code> behaves like 1 and <code>False</code> like 0 in a calculation.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Reading a decimal number with <code>int</code>. Given a string, <code>int</code> accepts only a whole number:</p>
[[py hata]]
answer = "1.5"    # the text we got from input
hours = int(answer)
print(hours * 2)
[[/py]]
<p>The message says that this text is not a whole number written in ordinary decimal digits (<code>base 10</code>). Write <code>float(answer)</code> if the user may type half hours. It may seem odd that <code>int(1.5)</code> works and <code>int("1.5")</code> does not. The first one converts a number, and the second has to understand a piece of text.</p></div>
'''),
('Working with decimal numbers', '''
<h3>Close, but not exact</h3>
<p>Sooner or later every beginner sees something like this and suspects a bug in Python:</p>
[[py]]
print(0.1 + 0.2)
print(0.5 + 0.25)
[[/py]]
<p>There is no bug. A computer stores a <code>float</code> in binary, that is, with the digits 0 and 1 only, and it has room for a limited number of them. You know the same problem from ordinary decimals: 1/3 is 0.333... and never ends, so on paper you stop somewhere and accept a small error. In binary, one tenth is a number of that kind. Python stores the nearest value it can, and if you ask for twenty decimal places you can see the difference. (The notation in the next example does exactly that. It is an f-string, which the next section explains.)</p>
[[py]]
print(f"{0.1:.20f}")
print(f"{0.5:.20f}")
[[/py]]
<p>One half and one quarter end quickly in binary, so they are stored exactly. Why, then, does <code>print(0.1)</code> show a clean <code>0.1</code>? When Python prints a <code>float</code>, it picks the shortest text that still identifies the stored number. The stored number is approximate all the same. C, Java and most other languages use this number format too, and you will get the same sum there.</p>
<h3>Rounding</h3>
<p>The function <code>round(x, n)</code> rounds to <code>n</code> decimal places. Leave out <code>n</code> and you get a whole number.</p>
[[py]]
print(round(2.71828, 3))
print(round(6.7))
print(round(0.5), round(1.5))
[[/py]]
<p>You probably learned at school that a half goes up. Python sends it to the nearest even number, so 0.5 becomes 0 and 1.5 becomes 2. If halves always went up, the total of a long list of rounded numbers would come out a little too high. Choosing the even neighbour keeps the ups and downs in balance.</p>
<h3>Comparing</h3>
<p>The operator <code>==</code> asks whether two values are equal. For decimal numbers this question is too strict, because a tiny difference is enough to make the answer <code>False</code>. Ask instead whether the difference is small. The function <code>abs</code> gives the size of a number without its sign.</p>
[[py]]
total = 0.1 + 0.2
print(total == 0.3)
print(abs(total - 0.3) < 0.000001)
[[/py]]
<p>With money, you can avoid the problem completely. Store the amounts in cents as whole numbers, which always add up exactly, and change to euros only when you print:</p>
[[py]]
coffee = 280
cake = 395
total = coffee + cake
print(total // 100, "euros and", total % 100, "cents")
[[/py]]
'''),
('Printing with f-strings', '''
<p>So far we have printed text and values by putting commas between them. In a longer sentence that becomes messy. An <strong>f-string</strong> lets you write the sentence as it should look and place the values inside it. Put the letter <code>f</code> before the first quotation mark, and put each value in curly brackets:</p>
[[py]]
city = "Lisbon"
degrees = 23.456
print(f"It is {degrees} degrees in {city}.")
print(f"It is {degrees:.1f} degrees in {city}.")
print(f"In Fahrenheit: {degrees * 9 / 5 + 32:.1f}")
[[/py]]
<p>The brackets can hold any expression, as the last line shows. After a colon you can say how the value should look. Here <code>.1f</code> asks for one decimal place. This changes only the printed text; <code>degrees</code> is still 23.456.</p>
<p>Prices show why this is not the same as rounding. <code>round(4.5, 2)</code> is still printed as <code>4.5</code>, but <code>:.2f</code> writes <code>4.50</code>, as you would expect on a receipt.</p>
<p>There is also a handy trick for finding mistakes. Put <code>=</code> after the expression, and Python prints the expression together with its value:</p>
[[py]]
width = 4
height = 7
print(f"{width * height = }")
[[/py]]
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 2.1: Sharing a bill</span>
<p>Some friends have eaten together. They want to add a tip and divide the bill equally:</p>
[[py girdi="86.40|10|3"]]
bill = float(input("Bill: "))
percent = float(input("Tip in percent: "))
people = int(input("How many people: "))

tip = bill * percent / 100
total = bill + tip
print(f"Tip: {tip:.2f} euros")
print(f"Total: {total:.2f} euros")
print(f"Each person pays {total / people:.2f} euros")
[[/py]]
<p>You cannot have two and a half people at the table, so that answer is an <code>int</code>. The other two may contain decimals. Notice that <code>tip</code> and <code>total</code> are never rounded. We leave the rounding to the lines that print, so that small errors do not travel from one step to the next.</p></div>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Forgetting the <code>f</code>. You will not get an error message, only the brackets themselves:</p>
[[py]]
score = 85
print("Score: {score}")
print(f"Score: {score}")
[[/py]]</div>
'''),
('Summary', '''
<ul>
<li>A variable is a name for a value. An assignment works out the right side first and then attaches the name.</li>
<li>Names are made of letters, digits and underscores and do not start with a digit. Leave the names of built-in functions alone.</li>
<li>The basic types are <code>int</code>, <code>float</code>, <code>str</code> and <code>bool</code>, together with the type of <code>None</code>. A type belongs to the value, not to the name.</li>
<li><code>/</code> always gives a <code>float</code>. <code>//</code> divides and rounds down, and <code>%</code> gives the remainder.</li>
<li>Parentheses come first, then powers, then multiplication and division, then addition and subtraction.</li>
<li><code>int</code> drops the decimal part. <code>round</code> goes to the nearest number, and to the even one if there is a tie.</li>
<li>Most decimal numbers are stored approximately, so check whether two of them are close instead of equal.</li>
<li>An f-string places values in text, and <code>:.2f</code> shows two decimal places.</li>
</ul>
'''),
]
DENE = [
('<p>What does this program print?</p>[[py yalniz]]\na = 10\nb = a\na = a + 5\nprint(a, b)\n[[/py]]',
 '<p>It prints <code>15 10</code>. The line <code>b = a</code> attaches <code>b</code> to the value that <code>a</code> has at that moment, which is 10. When <code>a</code> gets a new value later, <code>b</code> stays where it is.</p>'),
('<p>A clock shows 22:00. Write a program that asks how many hours pass and prints the hour the clock will show.</p>',
 '[[py girdi="30"]]\nhour = 22\npassed = int(input("Hours: "))\nprint((hour + passed) % 24)\n[[/py]]<p>After 23 the clock starts again at 0, and the remainder does exactly this. 22 + 30 = 52, and 52 = 2 × 24 + 4.</p>'),
('<p>What are the values of <code>9 / 2</code>, <code>9 // 2</code>, <code>int(-4.5)</code> and <code>-9 // 2</code>?</p>',
 '<p>They are <code>4.5</code>, <code>4</code>, <code>-4</code> and <code>-5</code>. Dropping the decimal part of -4.5 moves it towards zero, while <code>//</code> always moves down. For positive numbers you would not see the difference.</p>'),
('<p>A bus has 52 seats. Write a program that reads the number of passengers and prints how many buses are full and how many people are left for one more bus.</p>',
 '[[py girdi="230"]]\npeople = int(input("Passengers: "))\nprint(f"{people // 52} full buses, {people % 52} people left")\n[[/py]]<p>4 × 52 = 208, and 230 - 208 = 22.</p>'),
('<p>Why is <code>0.1 * 3 == 0.3</code> <code>False</code>? How should the comparison be written?</p>',
 '<p>0.1 is stored approximately, and after the multiplication the result is a tiny bit away from the number stored for 0.3. Ask whether they are close: <code>abs(0.1 * 3 - 0.3) &lt; 0.000001</code> is <code>True</code>.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, An Informal Introduction to Python, <a href="https://docs.python.org/3/tutorial/introduction.html">docs.python.org/3/tutorial/introduction.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, Floating-Point Arithmetic: Issues and Limitations, <a href="https://docs.python.org/3/tutorial/floatingpoint.html">docs.python.org/3/tutorial/floatingpoint.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, Built-in Types, <a href="https://docs.python.org/3/library/stdtypes.html">docs.python.org/3/library/stdtypes.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

D, T, O, C, F, Y = 'Variables', 'Basic types', 'Operators', 'Conversion', 'Decimal numbers', 'f-strings'
SORULAR = [
dict(tur='mc', konu=D, ad='A Legal Name', soru='<p class="dsq-q">Which of these can be the name of a variable?</p>',
     sik=['<code>_score2</code>', '<code>2score</code>', '<code>high-score</code>', '<code>high score</code>'], dogru=0,
     neden='A name may start with an underscore and may contain digits. It cannot start with a digit or contain a dash or a space.'),
dict(tur='iz', konu=D, ad='Following the Updates', soru='<p class="dsq-q">What are the values after each step, and what does the program print?</p>',
     kod='[[iz]]\nx = 6  #: <code>x</code> is 6.\ny = x // 4  #: 4 fits into 6 once, so <code>y</code> is 1.\nx += y  #: <code>x</code> grows by 1.\ny = x * y  #: The new <code>x</code> times the old <code>y</code>.\nx = x % 4  #: 7 divided by 4 leaves 3.\nprint(x, y)  #: The current values are printed.\n[[/iz]]'),
dict(tur='kod', konu=D, ad='Two Signs in the Wrong Order', yan=True, soru='<p class="dsq-q">The player loses one of three lives, so this should print 2. What does the second line really do?</p>[[py]]\nlives = 3\nlives =- 1\nprint(lives)\n[[/py]]',
     cevap='<p>Python reads it as <code>lives = -1</code>. The minus belongs to the 1, and the old value is simply replaced.</p><p>The operator is written the other way round:</p><pre>lives -= 1</pre><p>There is no error message, because giving a variable the value −1 is perfectly legal.</p>'),
dict(tur='klasik', konu=D, ad='The Lost Value', yan=True, soru='<p class="dsq-q">This program should swap two cities, but both names end up with the same one. Why?</p>[[py]]\nstart = "Rome"\nend = "Vienna"\nstart = end\nend = start\nprint(start, end)\n[[/py]]',
     cevap='<p>After line 3, no name refers to <code>"Rome"</code>. Line 4 can only copy the new value of <code>start</code> back.</p><p>Save the old value first:</p><pre>spare = start\nstart = end\nend = spare</pre><p>Or do it on one line: <code>start, end = end, start</code></p>'),
dict(tur='mc', konu=T, ad='Type of a Result', soru='<p class="dsq-q">What is the result of <code>8 / 4</code>?</p>',
     sik=['The <code>int</code> value <code>2</code>', 'The <code>str</code> value <code>"2"</code>', 'The <code>float</code> value <code>2.0</code>', 'The <code>bool</code> value <code>True</code>'], dogru=2,
     neden='The operator <code>/</code> gives a <code>float</code> even when the division works out exactly. For a whole number, write <code>8 // 4</code>.'),
dict(tur='iz', konu=T, ad='One Name, Three Types', soru='<p class="dsq-q">What value does <code>x</code> have after each line, and of which type is it?</p>',
     kod='[[iz]]\nx = "4"  #: A string with one character.\nx = x * 2  #: Still a string. It was repeated, not doubled.\nx = int(x)  #: Now it is an <code>int</code>, so we can calculate with it.\nx = x / 8  #: Division gives a <code>float</code>.\nprint(type(x))  #: The type goes with the value, not with the name.\n[[/iz]]'),
dict(tur='kod', konu=O, ad='What Comes First', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nprint(4 + 6 * 2)\nprint((4 + 6) * 2)\nprint(3 * 2 ** 3)\nprint(20 % 6 * 5)\n[[/py]]',
     cevap='<pre>16\n20\n24\n10</pre><ul><li>Multiplication comes before addition, unless parentheses say otherwise.</li><li>The power comes first: 3 × 8.</li><li><code>%</code> and <code>*</code> are on the same level, so Python goes from left to right: 2 × 5.</li></ul>'),
dict(tur='klasik', konu=O, ad='Weeks and Days', yan=True, soru='<p class="dsq-q">A ship is at sea for 45 days. Write a program that prints this as weeks and days.</p>',
     cevap='[[py]]\ntrip = 45\nweeks = trip // 7\ndays = trip % 7\nprint(f"{weeks} weeks, {days} days")\n[[/py]]<p><code>//</code> counts the full weeks and <code>%</code> gives the days that are left.</p>'),
dict(tur='klasik', konu=O, ad='Coins for the Change', yan=True, soru='<p class="dsq-q">A machine has to give back 87 cents. It holds coins of 50, 10 and 1 cent. Write a program that prints how many of each it needs, with as few coins as possible.</p>',
     cevap='[[py]]\ncents = 87\nfifties = cents // 50\ncents = cents % 50\ntens = cents // 10\nones = cents % 10\nprint(f"{fifties} x 50, {tens} x 10, {ones} x 1")\n[[/py]]<p>Start with the largest coin. <code>//</code> tells you how many fit, and <code>%</code> leaves the amount for the smaller coins.</p>'),
dict(tur='mc', konu=C, ad='Text Times a Number', soru='<p class="dsq-q">What is the value of <code>"4" * 3</code>?</p>',
     sik=['<code>12</code>', '<code>"12"</code>', '<code>TypeError</code>', '<code>"444"</code>'], dogru=3,
     neden='A string times a whole number repeats the string. To multiply numbers, write <code>int("4") * 3</code>.'),
dict(tur='kod', konu=C, ad='Four Conversions', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nprint(int(9.99))\nprint(int(-9.99))\nprint(float(5))\nprint(bool("False"))\n[[/py]]',
     cevap='<pre>9\n-9\n5.0\nTrue</pre><ul><li><code>int</code> drops the decimal part and never rounds.</li><li><code>float(5)</code> is equal to 5 but has a different type.</li><li><code>"False"</code> is a string with five characters. It is not empty, so it counts as true.</li></ul>'),
dict(tur='mc', konu=F, ad='Rounding a Half', soru='<p class="dsq-q">What does <code>round(4.5)</code> give?</p>',
     sik=['<code>4</code>', '<code>5</code>', '<code>4.5</code>', '<code>5.0</code>'], dogru=0,
     neden='4.5 lies exactly between two whole numbers. Python then takes the even one, which is 4.'),
dict(tur='klasik', konu=F, ad='A Strange Sum', soru='<p class="dsq-q">Why is <code>0.1 + 0.2</code> not exactly <code>0.3</code>? How can a program that handles money avoid the problem?</p>',
     cevap='<p>A <code>float</code> is stored in binary with a limited number of digits. In binary, 0.1 and 0.2 never end, so the computer keeps the nearest values it can. The small errors become visible in the sum.</p><p>A shop program can store every amount in cents as an <code>int</code>. Whole numbers add up exactly, and you change to euros only when you print.</p>'),
dict(tur='kod', konu=Y, ad='Reading an f-string', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nprice = 12.5\ncount = 3\nprint(f"{count} x {price:.2f}")\nprint("{count} items")\nprint(f"{price * count:.0f}")\n[[/py]]',
     cevap='<pre>3 x 12.50\n{count} items\n38</pre><ul><li><code>:.2f</code> writes two decimal places.</li><li>The second string has no <code>f</code>, so the brackets are ordinary text.</li><li>37.5 without decimals is rounded, and 38 is the even neighbour.</li></ul>'),
]
