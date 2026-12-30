OZET = {
    'sunum': 'Slides for Chapter 3 of Programming with Python: comparisons, if, elif and else, and, or and not, nested decisions, conditional expressions and match.',
    'not': 'Lecture notes for Chapter 3 of Programming with Python: building conditions, if, elif and else, logical operators, nesting and match, with code you can run.',
    'soru': 'Study questions for Chapter 3 of Programming with Python: comparisons, the order of elif, logical operators, nested ifs and match, each with an answer.',
}
KONULAR = ['Comparisons', 'if and else', 'elif', 'Logical operators', 'Nested decisions', 'match']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Conditions</strong><p>Build a condition from comparisons and logical operators, and say whether it is true.</p></div>
  <div class="ds-deck__card"><strong>Choices</strong><p>Send a program down different paths with <code>if</code>, <code>elif</code> and <code>else</code>.</p></div>
  <div class="ds-deck__card"><strong>Nesting</strong><p>Put one decision inside another, and notice when you do not have to.</p></div>
  <div class="ds-deck__card"><strong>match</strong><p>Use <code>match</code> when one value is checked against a list of cases.</p></div>
</div>'''),
('Comparisons', 'Comparison Operators', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Operator</th><th>Meaning</th><th>Example</th><th>Result</th></tr></thead>
  <tbody>
    <tr><td><code>==</code></td><td>is equal to</td><td><code>5 == 5.0</code></td><td><code>True</code></td></tr>
    <tr><td><code>!=</code></td><td>is not equal to</td><td><code>5 != 5</code></td><td><code>False</code></td></tr>
    <tr><td><code>&lt;</code> &nbsp; <code>&gt;</code></td><td>is less than, is greater than</td><td><code>2 &lt; 5</code></td><td><code>True</code></td></tr>
    <tr><td><code>&lt;=</code></td><td>is at most</td><td><code>5 &lt;= 5</code></td><td><code>True</code></td></tr>
    <tr><td><code>&gt;=</code></td><td>is at least</td><td><code>2 &gt;= 5</code></td><td><code>False</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>The answer is always a <code>bool</code>: <code>True</code> or <code>False</code>.</li>
  <li>One equals sign gives a name to a value. Two equals signs ask a question.</li>
  <li>You can check a range the way you write it in mathematics: <code>0 &lt;= mark &lt;= 100</code></li>
</ul>'''),
('Comparisons', 'Comparing Strings', '', '''
[[repl]]
"tea" == "Tea"
"apple" < "pear"
"Zoe" < "adam"
"10" < "9"
[[/repl]]
<ul style="margin-top:12px">
  <li>Strings are equal only if every character is the same, including capitals.</li>
  <li>For <code>&lt;</code> and <code>&gt;</code>, Python looks at the first place where the strings differ, as you do in a dictionary.</li>
  <li>Each character has a number, and capitals have smaller numbers than small letters. That puts Zoe before adam.</li>
  <li><code>"10"</code> comes before <code>"9"</code> because these are strings, and 1 comes before 9. Convert them with <code>int</code> if you mean numbers.</li>
</ul>'''),
('if and else', 'if and else', '', '''
[[py girdi="35"]]
rain = int(input("Chance of rain (%): "))
if rain >= 50:
    print("Take an umbrella.")
else:
    print("Leave it at home.")
print("Have a nice day!")
[[/py]]
<ul style="margin-top:12px">
  <li>If the condition is true, Python runs the block under <code>if</code>. Otherwise it runs the block under <code>else</code>.</li>
  <li>Both the condition and the word <code>else</code> are followed by a colon.</li>
  <li>You can leave <code>else</code> out. Then nothing special happens when the condition is false.</li>
  <li>The last line is not indented, so it runs in both cases.</li>
</ul>'''),
('if and else', 'Indentation Makes the Block', '', '''
<div class="py-cols">
<div><h3>Both lines in the block</h3>
[[py]]
fuel = 40
if fuel < 10:
    print("Fuel is low.")
    print("Stop at the garage.")
print("Drive on.")
[[/py]]</div>
<div><h3>Second line outside</h3>
[[py]]
fuel = 40
if fuel < 10:
    print("Fuel is low.")
print("Stop at the garage.")
print("Drive on.")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>Lines with the same indentation belong together and form a <strong>block</strong>. The usual step is four spaces.</li>
  <li>The program on the right gives no error, but it sends you to the garage with a full tank.</li>
  <li>A block cannot be empty. Write <code>pass</code> if there is nothing to do yet.</li>
</ul>'''),
('elif', 'More Than Two Paths', 'Step by step', '''
[[iz]]
age = 15  #: The visitor is 15.
if age < 6:  #: 15 &lt; 6 is false, so Python goes on to the next condition.
    price = 0
elif age < 18:  #: 15 &lt; 18 is true. This is the path we take.
    price = 7  #: The price is set.
elif age < 65:
    price = 12
else:
    price = 9
print(price)  #: The other conditions were never checked.
[[/iz]]
<p style="margin-top:10px">Python tries the conditions from top to bottom and runs the block of the <strong>first true one</strong>. If none is true, it runs the <code>else</code> block.</p>'''),
('elif', 'The Order Matters', '', '''
<div class="py-cols">
<div><h3>Wrong order</h3>
[[py]]
wind = 95
if wind > 40:
    print("Windy")
elif wind > 90:
    print("Storm")
[[/py]]</div>
<div><h3>Right order</h3>
[[py]]
wind = 95
if wind > 90:
    print("Storm")
elif wind > 40:
    print("Windy")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>On the left, every storm is already caught by the first condition. The word Storm can never be printed.</li>
  <li>Test the narrow case first and the wide one after it.</li>
  <li>If you write separate <code>if</code> statements instead of <code>elif</code>, Python checks all of them, and more than one block may run.</li>
</ul>'''),
('Logical operators', 'and, or, not', '', '''
<table class="ds-deck__table">
  <thead><tr><th><code>a</code></th><th><code>b</code></th><th><code>a and b</code></th><th><code>a or b</code></th><th><code>not a</code></th></tr></thead>
  <tbody>
    <tr><td>True</td><td>True</td><td>True</td><td>True</td><td>False</td></tr>
    <tr><td>True</td><td>False</td><td>False</td><td>True</td><td>False</td></tr>
    <tr><td>False</td><td>True</td><td>False</td><td>True</td><td>True</td></tr>
    <tr><td>False</td><td>False</td><td>False</td><td>False</td><td>True</td></tr>
  </tbody>
</table>
[[py]]
hour = 21
weekend = True
print(hour >= 9 and hour < 18)
print(hour < 18 or weekend)
[[/py]]
<ul style="margin-top:10px">
  <li>Comparisons are done first, then <code>not</code>, then <code>and</code>, and <code>or</code> comes last.</li>
  <li>When you mix <code>and</code> with <code>or</code>, add parentheses for the reader.</li>
</ul>'''),
('Logical operators', 'Stopping Early, and in', '', '''
[[py]]
points = 240
games = 0
if games != 0 and points / games > 50:
    print("A strong player")
else:
    print("Not strong, or no games yet")
print("@" in "tom@example.com")
print("z" not in "apple")
[[/py]]
<ul style="margin-top:12px">
  <li>When the left side of <code>and</code> is false, Python does not look at the right side. That saves us from dividing by zero.</li>
  <li>In the same way, <code>or</code> stops as soon as the left side is true. This is called <strong>short-circuit evaluation</strong>.</li>
  <li><code>in</code> asks whether one string appears inside another.</li>
</ul>'''),
('Logical operators', 'A Value as a Condition', '', '''
[[py]]
name = ""
if name:
    print("Hello", name)
else:
    print("You did not type a name.")

left = 25 % 4
if left:
    print("Not a full number of teams:", left, "left")
[[/py]]
<ul style="margin-top:12px">
  <li>If a condition is not a <code>bool</code>, Python converts it for you.</li>
  <li><code>0</code>, <code>0.0</code>, <code>""</code> and <code>None</code> count as false. All other numbers and strings count as true.</li>
  <li>So <code>if name:</code> means "if there is a name", and <code>if not name:</code> means "if it is empty".</li>
  <li>Be careful with <code>input</code>: the answer <code>"0"</code> is a string with one character, so it counts as true.</li>
</ul>'''),
('Logical operators', 'A Trap with or', '', '''
<div class="py-cols">
<div><h3>Wrong</h3>
[[py]]
pet = "fish"
if pet == "cat" or "dog":
    print("It has fur.")
else:
    print("No fur.")
[[/py]]</div>
<div><h3>Right</h3>
[[py]]
pet = "fish"
if pet == "cat" or pet == "dog":
    print("It has fur.")
else:
    print("No fur.")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>In English we say "a cat or a dog". Python reads the left version as <code>(pet == "cat") or "dog"</code>.</li>
  <li>The string <code>"dog"</code> is not empty, so it counts as true, and the condition is true for every pet.</li>
  <li>Write a full comparison on each side of <code>or</code>.</li>
</ul>'''),
('Nested decisions', 'A Decision Inside a Decision', '', '''
[[py]]
passport = True
visa = False
if passport:
    if visa:
        print("You can board.")
    else:
        print("You need a visa.")
else:
    print("You need a passport.")
[[/py]]
<ul style="margin-top:12px">
  <li>Python looks at the inner <code>if</code> only when the outer condition is true.</li>
  <li>An <code>else</code> belongs to the <code>if</code> with the same indentation.</li>
  <li>If there is nothing between two <code>if</code> lines and no <code>else</code>, you can join the conditions with <code>and</code>.</li>
</ul>'''),
('Nested decisions', 'Conditional Expressions', '', '''
[[py]]
apples = 1
word = "apple" if apples == 1 else "apples"
print(apples, word)

left = 340
right = 275
cheaper = left if left < right else right
print("Lower price:", cheaper)
[[/py]]
<ul style="margin-top:12px">
  <li>A conditional expression picks one of two values: <code>value1 if condition else value2</code></li>
  <li>It is handy for short choices. With longer conditions, ordinary <code>if</code> blocks are easier to read.</li>
  <li>Here you cannot leave out <code>else</code>, because an expression must always have a value.</li>
</ul>'''),
('match', 'The match Statement', '', '''
[[py girdi="w"]]
key = input("Key: ")
match key:
    case "w" | "8":
        print("Up")
    case "s" | "2":
        print("Down")
    case _:
        print("This key does nothing.")
[[/py]]
<ul style="margin-top:12px">
  <li>Python compares the value with each <code>case</code> from top to bottom and runs the first one that fits.</li>
  <li>The bar <code>|</code> means "or" between cases.</li>
  <li>The underscore <code>_</code> fits anything, so it goes last. It takes the values that no other case wanted.</li>
  <li>After one block, <code>match</code> is finished. You need Python 3.10 or later for this statement.</li>
</ul>'''),
('match', 'Cases with a Condition', '', '''
[[py]]
floor = -2
match floor:
    case 0:
        print("Ground floor")
    case n if n < 0:
        print("Basement level", -n)
    case n:
        print("Floor", n)
[[/py]]
<ul style="margin-top:12px">
  <li>A plain name after <code>case</code> is not a comparison. It fits every value and gives that value a name.</li>
  <li>With an <code>if</code> on the same line, the block is chosen only when that condition is true as well.</li>
  <li>Use <code>match</code> for a set of fixed values. For ranges, <code>if</code> and <code>elif</code> are usually simpler.</li>
</ul>'''),
('elif', 'Putting It Together: Bike Rental', '', '''
[[py girdi="5|n"]]
hours = float(input("Hours: "))
helmet = input("Helmet (y/n): ")
if hours <= 2:
    price = 8
elif hours <= 6:
    price = 15
else:
    price = 22
if helmet == "y":
    price += 3
print(f"Price: {price:.2f} euros")
[[/py]]
<p style="margin-top:12px">Only one price can apply, so the prices form a chain. The helmet is a separate question and gets its own <code>if</code>.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>A comparison gives <code>True</code> or <code>False</code>. Use <code>==</code> to ask whether two values are equal.</li>
  <li>The <code>if</code> block runs when the condition is true, the <code>else</code> block when it is false.</li>
  <li>In a chain with <code>elif</code>, only the first true condition counts, so the order matters.</li>
  <li><code>and</code> needs both sides, <code>or</code> needs at least one, and <code>not</code> turns the answer round.</li>
  <li>As a condition, zero, an empty string and <code>None</code> count as false; other numbers and strings count as true.</li>
  <li>Indentation decides which block a line belongs to.</li>
  <li><code>match</code> compares one value with several cases; <code>case _</code> takes whatever is left.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>: More Control Flow Tools, docs.python.org/3/tutorial/controlflow.html.</li>
  <li>Python Software Foundation, <em>The Python Language Reference</em>: Compound Statements, docs.python.org/3/reference/compound_stmts.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Until now, every program has run from the first line to the last and done the same thing each time. Real programs have to react: the ticket costs less if you are a child, and the umbrella stays at home if the sky is clear. In this chapter you learn to write such conditions and to choose between paths with <code>if</code>, <code>elif</code> and <code>else</code>. We then combine conditions, put decisions inside other decisions, and finish with the <code>match</code> statement.'
CIKTILAR = [
    ('Conditions', 'Build a condition from comparisons and logical operators, and say whether it is true.'),
    ('Choices', 'Send a program down different paths with <code>if</code>, <code>elif</code> and <code>else</code>.'),
    ('Nesting', 'Put one decision inside another, and simplify it when that is possible.'),
    ('match', 'Use <code>match</code> to check one value against a set of cases.'),
]
NOT = [
('Asking a question', '''
<h3>Comparisons</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 3.1</span>
<p>A <strong>condition</strong> is an expression that Python treats as true or false. A program uses it to decide what to do next.</p></div>
<p>The simplest conditions compare two values. The answer has the type <code>bool</code>, which you met in Chapter 2:</p>
[[py]]
mark = 62
print(mark >= 50)
print(mark == 100)
print(mark != 0)
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 3.1: Comparison operators.</caption>
<thead><tr><th scope="col">Operator</th><th scope="col">Meaning</th><th scope="col">Example</th><th scope="col">Result</th></tr></thead><tbody>
<tr><th scope="row"><code>==</code></th><td>is equal to</td><td><code>5 == 5.0</code></td><td><code>True</code></td></tr>
<tr><th scope="row"><code>!=</code></th><td>is not equal to</td><td><code>5 != 5</code></td><td><code>False</code></td></tr>
<tr><th scope="row"><code>&lt;</code></th><td>is less than</td><td><code>2 &lt; 5</code></td><td><code>True</code></td></tr>
<tr><th scope="row"><code>&gt;</code></th><td>is greater than</td><td><code>2 &gt; 5</code></td><td><code>False</code></td></tr>
<tr><th scope="row"><code>&lt;=</code></th><td>is at most</td><td><code>5 &lt;= 5</code></td><td><code>True</code></td></tr>
<tr><th scope="row"><code>&gt;=</code></th><td>is at least</td><td><code>2 &gt;= 5</code></td><td><code>False</code></td></tr>
</tbody></table></div>
<p>Read <code>&gt;=</code> as "at least" and you will rarely choose the wrong operator. If 50 is enough to pass, then <code>mark &gt; 50</code> is a mistake, because it fails the student who got exactly 50.</p>
<p>You will often want to know whether a value lies between two limits. Python lets you write this as you would on paper, which many languages do not:</p>
[[py]]
mark = 62
print(0 <= mark <= 100)
[[/py]]
<h3>Comparing text</h3>
<p>Two strings are equal only when they match character by character, so a capital letter makes a difference. The signs <code>&lt;</code> and <code>&gt;</code> work roughly like a dictionary: Python finds the first character that differs and compares only that one.</p>
[[py]]
print("tea" == "Tea")
print("apple" < "pear")
print("Zoe" < "adam")
print("10" < "9")
[[/py]]
<p>The last two answers need an explanation. Inside the computer every character is a number, and the numbers of the capital letters are smaller than those of the small letters. So Zoe comes before adam. As for <code>"10"</code> and <code>"9"</code>, they are pieces of text, and the character 1 comes before the character 9.</p>
<p>You will meet this problem when you read numbers with <code>input</code> and forget to convert them. A string and a number are never equal, so <code>5 == "5"</code> is <code>False</code>. If you ask whether <code>5 &lt; "8"</code>, Python gives a <code>TypeError</code>, since there is no sensible order between a number and a text.</p>
'''),
('if and else', '''
<p>An <code>if</code> statement runs some lines only when a condition is true. The condition ends with a colon, and the lines that depend on it are moved to the right:</p>
[[py girdi="7"]]
fuel = int(input("Fuel (litres): "))
if fuel < 10:
    print("Fuel is low.")
print("Drive on.")
[[/py]]
<p>With 7 litres you see both messages. With 40, the message about fuel disappears, but the last line is still printed. If you want to do something in the other case as well, add <code>else</code>:</p>
[[py girdi="35"]]
rain = int(input("Chance of rain (%): "))
if rain >= 50:
    print("Take an umbrella.")
else:
    print("Leave it at home.")
[[/py]]
<p>There is no condition after <code>else</code>. It covers everything that the <code>if</code> did not, so exactly one of the two blocks runs.</p>
<h3>Blocks and indentation</h3>
<p>Lines that start in the same column, one after another, form a <strong>block</strong>. Many languages mark a block with curly brackets. In Python the empty space on the left does that job, and the usual amount is four spaces. Most editors put them in for you when you press Enter after a colon.</p>
<p>This means that moving a line can change what a program does:</p>
[[py]]
fuel = 40
if fuel < 10:
    print("Fuel is low.")
print("Stop at the garage.")
[[/py]]
<p>The driver has forty litres and is still told to stop. Python sees nothing wrong, because a line after the block is perfectly legal. Only you know that it was supposed to be inside.</p>
<p>If a block has only one line, you may write it straight after the colon, as in <code>if fuel &lt; 10: print("Fuel is low.")</code>. In this course we usually give it a line of its own.</p>
<p>A block must contain at least one statement. While you are still planning a program, you can write <code>pass</code> there. It does nothing and keeps Python happy.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Writing one equals sign in a condition. That is an assignment, and Python does not accept it here:</p>
[[py hata]]
floor = 3
if floor = 3:
    print("Third floor")
[[/py]]
<p>The message even suggests the repair, which is <code>==</code>. (The other suggestion, <code>:=</code>, is a different operator that we do not use in this course.) Another slip that everyone makes is to leave out the colon at the end of the line. That is a syntax error too, and the message says <code>expected ':'</code>.</p></div>
'''),
('Choosing between several paths', '''
<p>Two paths are often not enough. You can add as many conditions as you need with <code>elif</code>, which is short for <em>else if</em>. Here a museum has four prices:</p>
[[py girdi="15"]]
age = int(input("Age: "))
if age < 6:
    price = 0
elif age < 18:
    price = 7
elif age < 65:
    price = 12
else:
    price = 9
print("Ticket:", price, "euros")
[[/py]]
<p>Python starts at the top and stops at the first condition that is true. It runs that block and skips the rest of the chain. This saves you some typing. When Python reaches <code>age &lt; 18</code>, it already knows that the visitor is not under 6, or it would never have come this far. So you do not need to write <code>age &gt;= 6 and age &lt; 18</code>.</p>
<h3>Why the order matters</h3>
<p>Because only the first true condition counts, a chain in the wrong order can hide some of its blocks. What is wrong with this weather report?</p>
[[py]]
wind = 95
if wind > 40:
    print("Windy")
elif wind > 90:
    print("Storm")
[[/py]]
<p>A wind of 95 km/h is also a wind of more than 40. The first block takes it, and no storm will ever be reported. Put the narrower condition, <code>wind &gt; 90</code>, at the top.</p>
<h3>A chain or separate ifs?</h3>
<p>If you write several <code>if</code> statements one after the other, they have nothing to do with each other. Python checks every one, and two or three blocks may run. Sometimes this is exactly what you want:</p>
[[py]]
total = 85
gift = True
if total >= 50:
    print("Free delivery")
if gift:
    print("We wrap it for you")
[[/py]]
<p>An order can have free delivery and gift wrapping at the same time, so these are two questions. A visitor to the museum, on the other hand, pays only one price. Ask yourself whether two of the answers can be true together. If they cannot, use <code>elif</code>.</p>
'''),
('Combining conditions', '''
<h3>and, or and not</h3>
<p>The words mean nearly the same as in English. <code>and</code> is true when both sides are true. <code>or</code> is true when at least one side is, and it does not mind if both are. <code>not</code> turns the answer round.</p>
[[py]]
hour = 21
weekend = True
print(hour >= 9 and hour < 18)
print(hour < 18 or weekend)
print(not weekend)
[[/py]]
<p>In a long condition Python does the arithmetic first and the comparisons next. After that come <code>not</code>, then <code>and</code>, and finally <code>or</code>. This means that <code>a or b and c</code> is read as <code>a or (b and c)</code>. Few people remember this for certain, so it is kind to write the parentheses.</p>
<p>Take care when you turn a condition round. A shop is open when <code>hour &gt;= 9 and hour &lt; 18</code>. It is closed when <code>hour &lt; 9 or hour &gt;= 18</code>. Each comparison is reversed, and <code>and</code> becomes <code>or</code>.</p>
<h3>Python stops as soon as it knows</h3>
<p>If the left side of <code>and</code> is false, nothing on the right can make the whole condition true, so Python does not even look there. With <code>or</code> it stops when the left side is true. The name for this is <strong>short-circuit evaluation</strong>, and you can use it to protect a risky calculation:</p>
[[py]]
points = 240
games = 0
if games != 0 and points / games > 50:
    print("A strong player")
else:
    print("Not strong, or no games yet")
[[/py]]
<p>A new player has no games, and dividing by zero would stop the program. Because the check comes first, the division never happens. Swap the two sides and you will get a <code>ZeroDivisionError</code>.</p>
<h3>Looking inside a string</h3>
<p>The operator <code>in</code> tells you whether one string appears inside another, and <code>not in</code> asks the opposite:</p>
[[py]]
address = "tom@example.com"
if "@" in address and " " not in address:
    print("This looks like an e-mail address")
[[/py]]
<h3>Giving a condition a name</h3>
<p>The result of a comparison is a value like any other, so you can store it. With good names, a long condition almost explains itself:</p>
[[py]]
hour = 23
battery = 12
late = hour >= 22
low = battery < 20
if late and low:
    print("Charge your phone before you go to bed.")
[[/py]]
<p><code>late</code> is already <code>True</code> or <code>False</code>. There is no need to write <code>if late == True:</code>, because <code>if late:</code> says the same.</p>
<h3>Values used as conditions</h3>
<p>A condition does not have to be a comparison. Python applies the conversion rule from Chapter 2 by itself: zero, the empty string and <code>None</code> count as false, and other numbers and strings count as true. That is why you will often see <code>if name:</code>, which means "if the user typed something". Its opposite is <code>if not name:</code>.</p>
[[py]]
answer = "0"    # the text we got from input
if answer:
    print("You typed something.")
if not int(answer):
    print("The number is zero.")
[[/py]]
<p>Both messages appear. The string <code>"0"</code> has one character, so it counts as true. The number 0 counts as false, and <code>not</code> turns that round. When you really want to know whether a number is zero, <code>int(answer) == 0</code> is easier to read.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Translating English word for word. "If the pet is a cat or a dog" turns into this:</p>
[[py]]
pet = "fish"
if pet == "cat" or "dog":
    print("It has fur.")
[[/py]]
<p>Python sees two separate parts, <code>pet == "cat"</code> and <code>"dog"</code>. The second is a string that is not empty, so it counts as true, and even a fish gets fur. Write <code>pet == "cat" or pet == "dog"</code>.</p></div>
'''),
('Nested decisions and conditional expressions', '''
<h3>An if inside an if</h3>
<p>Some questions make sense only after another question has been answered. Nobody at the airport asks about your visa if you have no passport:</p>
[[py]]
passport = True
visa = False
if passport:
    if visa:
        print("You can board.")
    else:
        print("You need a visa.")
else:
    print("You need a passport.")
[[/py]]
<p>There are two <code>else</code> lines here. Follow the indentation to see which <code>if</code> each of them belongs to: an <code>else</code> goes with the <code>if</code> directly above it in the same column.</p>
<p>Every level of nesting is one more thing to keep in mind, so avoid it when you can. Suppose that the only message were "You can board." Then nothing would stand between the two <code>if</code> lines, no <code>else</code> would be needed, and one line would do: <code>if passport and visa:</code></p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 3.1: Leap years</span>
<p>A year is a leap year if it can be divided by 4. Years that can be divided by 100 are an exception, and those that can be divided by 400 are an exception to the exception. In code the rule is shorter than in English:</p>
[[py girdi="1900"]]
year = int(input("Year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")
[[/py]]
<p>How do you test such a program? Pick one year for each part of the rule. 2024 is an ordinary leap year and 2026 an ordinary year. 1900 is not a leap year, although it can be divided by 4. 2000 is one, because of the last part of the rule.</p></div>
<h3>Choosing a value on one line</h3>
<p>Sometimes the whole decision is about which of two values to use. Four lines of <code>if</code> and <code>else</code> feel heavy for that, so Python has a <strong>conditional expression</strong>:</p>
[[py]]
apples = 1
word = "apple" if apples == 1 else "apples"
print(apples, word)
[[/py]]
<p>Read it aloud and it is almost English: the word is "apple" if there is one apple, else "apples". Keep it for short choices like this one. When you feel like putting one conditional expression inside another, go back to ordinary blocks.</p>
'''),
('The match statement', '''
<p>A chain of <code>elif</code> lines that all compare the same variable with one value after another is dull to read. The <code>match</code> statement says the same thing more directly. Imagine a game that is played with the keyboard:</p>
[[py girdi="w"]]
key = input("Key: ")
match key:
    case "w" | "8":
        print("Up")
    case "s" | "2":
        print("Down")
    case "a" | "4":
        print("Left")
    case "d" | "6":
        print("Right")
    case _:
        print("This key does nothing.")
[[/py]]
<p>Python takes the value after <code>match</code> and compares it with the pattern in each <code>case</code>, from top to bottom. It runs the first block that fits and then leaves the statement without looking at the other cases. Python has had <code>match</code> since version 3.10. In an older version you will get a <code>SyntaxError</code>.</p>
<p>The bar joins patterns that lead to the same block. The underscore fits everything, so it belongs in the last case. You may leave it out. Then, if nothing fits, <code>match</code> simply does nothing.</p>
<h3>Patterns with a condition</h3>
<p>You can also write a name where a value would go. A name fits any value and refers to it inside the block. Add an <code>if</code>, and the case is chosen only when that condition is true too:</p>
[[py]]
floor = -2
match floor:
    case 0:
        print("Ground floor")
    case n if n < 0:
        print("Basement level", -n)
    case n:
        print("Floor", n)
[[/py]]
<p>Honestly, <code>if</code> and <code>elif</code> would do this job just as well. As a rule, use them for ranges and combined conditions, and use <code>match</code> for a fixed set of values, such as keys, commands or menu numbers. It can do much more once you know lists and dictionaries, because a pattern can also take a larger value apart.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Expecting <code>case</code> to use the value of a variable:</p>
[[py hata]]
STOP = "red"
light = "green"
match light:
    case STOP:
        print("Cars wait")
    case _:
        print("Cars go")
[[/py]]
<p>Remember that a plain name fits everything. The second case could never be reached, and Python refuses to start the program. Write the value itself, <code>case "red":</code>, or go back to <code>if light == STOP:</code>.</p></div>
<h3>A complete program: bike rental</h3>
<p>The last example uses several ideas from this chapter. It rejects impossible input first, then finds the price for the time, and finally adds the helmet:</p>
[[py girdi="5|n"]]
hours = float(input("Hours: "))
helmet = input("Helmet (y/n): ")

if hours <= 0:
    print("Please enter a positive number.")
else:
    if hours <= 2:
        price = 8
    elif hours <= 6:
        price = 15
    else:
        price = 22
    if helmet == "y":
        price += 3
    print(f"Price: {price:.2f} euros")
[[/py]]
<p>Only one of the three prices can apply, so they form a chain. The helmet has nothing to do with the time, so it gets an <code>if</code> of its own. When you test the program, try the values at the edges: exactly 2 hours should cost 8 euros and exactly 6 hours should cost 15. Mistakes like to hide there.</p>
'''),
('Summary', '''
<ul>
<li>A condition is an expression that counts as true or false. <code>==</code> asks whether two values are equal, while <code>=</code> is an assignment.</li>
<li>The <code>if</code> block runs when the condition is true and the <code>else</code> block when it is false. Indentation shows where a block begins and ends.</li>
<li>In a chain with <code>elif</code>, Python runs the block of the first true condition and skips the rest.</li>
<li><code>and</code> needs both sides, <code>or</code> needs at least one, and <code>not</code> reverses the answer. Python skips the right side when the left side already settles the matter.</li>
<li>A value can be a condition by itself. Zero, the empty string and <code>None</code> count as false, and all other numbers and strings count as true.</li>
<li><code>x == 1 or 2</code> does not compare <code>x</code> with 2. Write both comparisons in full.</li>
<li>Nest one decision inside another when the second depends on the first. Otherwise <code>and</code> is often enough.</li>
<li>A conditional expression, <code>a if condition else b</code>, picks one of two values.</li>
<li><code>match</code> compares a value with a series of patterns, and <code>case _</code> takes everything that is left.</li>
</ul>
'''),
]
DENE = [
('<p>What does this program print?</p>[[py yalniz]]\nx = 15\nif x % 3 == 0:\n    print("three")\nif x % 5 == 0:\n    print("five")\nelif x > 10:\n    print("big")\n[[/py]]',
 '<p>It prints <code>three</code> and then <code>five</code>. The two <code>if</code> statements are independent, so Python checks both. The <code>elif</code> belongs to the second one, whose condition was true, so it is skipped.</p>'),
('<p>Write a program that reads three numbers and prints the largest, using only <code>if</code>.</p>',
 '[[py girdi="8|21|13"]]\na = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nlargest = a\nif b > largest:\n    largest = b\nif c > largest:\n    largest = c\nprint("Largest:", largest)\n[[/py]]<p>We assume that the first number is the largest and change our mind when we see a bigger one. In Chapter 4 a loop does the same with as many numbers as you like.</p>'),
('<p>Write the opposite of <code>age &gt;= 18 and member</code> without putting <code>not</code> in front of the whole condition.</p>',
 '<p><code>age &lt; 18 or not member</code>. Reverse each part, and change <code>and</code> to <code>or</code>. Somebody is turned away if either of the two requirements is missing.</p>'),
('<p>Water is ice below 0 degrees and steam above 100. Write a program that reads a temperature and prints <code>ice</code>, <code>water</code> or <code>steam</code>. Count 0 and 100 as water.</p>',
 '[[py girdi="100"]]\ndegrees = float(input("Temperature: "))\nif degrees < 0:\n    print("ice")\nelif degrees <= 100:\n    print("water")\nelse:\n    print("steam")\n[[/py]]<p>The second condition does not have to mention 0, because everything below 0 has already been dealt with.</p>'),
('<p>A text game knows the commands <code>look</code>, <code>take</code> and <code>quit</code>. Use <code>match</code> to print a different message for each, and a warning for any other command.</p>',
 '[[py girdi="take"]]\ncommand = input("> ")\nmatch command:\n    case "look":\n        print("You see a small lamp.")\n    case "take":\n        print("You pick up the lamp.")\n    case "quit":\n        print("Goodbye!")\n    case _:\n        print("I do not know the word", command)\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, More Control Flow Tools, <a href="https://docs.python.org/3/tutorial/controlflow.html">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>The Python Language Reference</em>, Compound Statements, <a href="https://docs.python.org/3/reference/compound_stmts.html">docs.python.org/3/reference/compound_stmts.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, Built-in Types, <a href="https://docs.python.org/3/library/stdtypes.html">docs.python.org/3/library/stdtypes.html</a>: comparisons and logical operators.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

K, F, E, L, N, M = 'Comparisons', 'if and else', 'elif', 'Logical operators', 'Nested decisions', 'match'
SORULAR = [
dict(tur='mc', konu=K, ad='Comparing Texts', soru='<p class="dsq-q">What is the value of <code>"100" &lt; "20"</code>?</p>',
     sik=['<code>False</code>, because 100 is more than 20', '<code>True</code>, because <code>"1"</code> comes before <code>"2"</code>', '<code>TypeError</code>, because strings have no order', '<code>True</code>, because longer strings come first'], dogru=1,
     neden='Both values are strings, so Python compares the first characters. Convert them with <code>int</code> to compare them as numbers.'),
dict(tur='klasik', konu=K, ad='The Guess That Never Wins', yan=True, soru='<p class="dsq-q">The player types the lucky number and still loses. Why?</p>[[py girdi="7"]]\nguess = input("Your guess: ")\nif guess == 7:\n    print("You win!")\nelse:\n    print("Try again.")\n[[/py]]',
     cevap='<p><code>input</code> returns the string <code>"7"</code>. A string is never equal to a number, so the condition is false whatever the player types. Python does not complain, because <code>==</code> may compare values of any type.</p><p>Convert the answer first:</p><pre>guess = int(input("Your guess: "))</pre>'),
dict(tur='kod', konu=F, ad='Inside or Outside', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nspeed = 40\nif speed > 50:\n    print("Too fast")\n    print("Pay a fine")\nprint("Drive on")\n[[/py]]',
     cevap='<pre>Drive on</pre><p>The condition is false, so both lines of the block are skipped. The last line is outside the block and always runs.</p>'),
dict(tur='iz', konu=F, ad='One if After Another', soru='<p class="dsq-q">Do both blocks run? What is printed at the end?</p>',
     kod='[[iz]]\nenergy = 30  #: The player is tired.\nif energy < 50:  #: 30 &lt; 50 is true.\n    energy += 40  #: A meal brings it to 70.\nif energy > 60:  #: A new question about the new value: 70 &gt; 60 is true.\n    energy -= 20  #: So a run follows the meal.\nprint(energy)  #: With <code>elif</code> there would be no run, and the answer would be 70.\n[[/iz]]'),
dict(tur='iz', konu=E, ad='Following a Chain', soru='<p class="dsq-q">Which lines run, and what does the program print?</p>',
     kod='[[iz]]\nmark = 74  #: The mark is 74.\nif mark >= 85:  #: False. Try the next condition.\n    grade = "A"\nelif mark >= 70:  #: True. This block runs.\n    grade = "B"  #: The rest of the chain is skipped.\nelif mark >= 50:\n    grade = "C"\nelse:\n    grade = "F"\nprint(grade)  #: 74 is also at least 50, but Python never got that far.\n[[/iz]]'),
dict(tur='klasik', konu=E, ad='The Missing Message', yan=True, soru='<p class="dsq-q">At a load of 95 percent this program should print <code>Critical</code>. It prints <code>Busy</code>. Why?</p>[[py]]\nload = 95\nif load > 60:\n    print("Busy")\nelif load > 90:\n    print("Critical")\nelse:\n    print("Normal")\n[[/py]]',
     cevap='<p>Any load above 90 is also above 60. The first condition takes all of them, and Python never reaches the second.</p><p>Put the narrower condition first:</p><pre>if load &gt; 90:\n    print("Critical")\nelif load &gt; 60:\n    print("Busy")</pre>'),
dict(tur='klasik', konu=E, ad='Who Is Older?', yan=True, soru='<p class="dsq-q">Write a program that reads the birth years of Emma and Tom. It should say who was born first, or that they were born in the same year.</p>',
     cevap='[[py girdi="2004|2001"]]\nemma = int(input("Emma: "))\ntom = int(input("Tom: "))\nif emma < tom:\n    print("Emma was born first.")\nelif tom < emma:\n    print("Tom was born first.")\nelse:\n    print("They were born in the same year.")\n[[/py]]<p>The smaller year is the earlier one. When neither year is smaller, they must be equal, so the last part needs only <code>else</code>.</p>'),
dict(tur='mc', konu=L, ad='Which Goes First?', soru='<p class="dsq-q">What is the value of <code>True or False and False</code>?</p>',
     sik=['<code>False</code>', '<code>None</code>', '<code>SyntaxError</code>', '<code>True</code>'], dogru=3,
     neden='<code>and</code> comes before <code>or</code>, so this means <code>True or (False and False)</code>. The left side is true, and that is enough.'),
dict(tur='kod', konu=L, ad='A Safe Division', soru='<p class="dsq-q">This program works. If you swap the two parts of the condition, it fails. Why?</p>[[py]]\nguests = 0\nif guests > 0 and 12 / guests >= 2:\n    print("Two slices each")\nelse:\n    print("No guests, or not enough pizza")\n[[/py]]',
     cevap='<p>When <code>guests &gt; 0</code> is false, <code>and</code> does not look at its right side, so nothing is divided. With <code>12 / guests &gt;= 2 and guests &gt; 0</code> the division comes first and gives a <code>ZeroDivisionError</code>.</p>'),
dict(tur='kod', konu=L, ad='Empty or Not', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ntitle = ""\npages = 0\nif title or pages:\n    print("Started")\nelse:\n    print("Nothing yet")\nif "0":\n    print("Not empty")\n[[/py]]',
     cevap='<pre>Nothing yet\nNot empty</pre><ul><li>An empty string and zero both count as false, so <code>or</code> finds nothing true.</li><li><code>"0"</code> is text with one character in it, and that counts as true.</li></ul>'),
dict(tur='mc', konu=L, ad='The Right Condition', soru='<p class="dsq-q">Which condition is true exactly when <code>drink</code> is <code>"tea"</code> or <code>"coffee"</code>?</p>',
     sik=['<code>drink == "tea" or "coffee"</code>', '<code>drink == ("tea" and "coffee")</code>', '<code>drink == "tea" or drink == "coffee"</code>', '<code>drink == "tea" and drink == "coffee"</code>'], dogru=2,
     neden='Each side of <code>or</code> needs a full comparison. The first option counts as true for every drink, and the last one can never be true.'),
dict(tur='klasik', konu=N, ad='One if Instead of Two', yan=True, soru='<p class="dsq-q">How can you write this more simply?</p>[[py yalniz]]\nheight = 150\nticket = True\nif height >= 140:\n    if ticket:\n        print("Enjoy the ride!")\n[[/py]]',
     cevap='<p>There is nothing between the two <code>if</code> lines and no <code>else</code>, so the conditions can be joined:</p><pre>if height &gt;= 140 and ticket:\n    print("Enjoy the ride!")</pre><p>Keep the nested version if people without a ticket should get a message of their own.</p>'),
dict(tur='kod', konu=N, ad='A Conditional Expression', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nn = 1\nending = "" if n == 1 else "s"\nprint(f"{n} star{ending}")\nn = 4\nprint(f"{n} star{ending}")\n[[/py]]',
     cevap='<pre>1 star\n4 star</pre><p>The expression on line 2 was worked out once, while <code>n</code> was 1. Changing <code>n</code> later does not change <code>ending</code>, so the second line lacks its s.</p>'),
dict(tur='mc', konu=M, ad='Nothing Fits', soru='<p class="dsq-q">No <code>case</code> fits the value, and there is no <code>case _</code>. What happens?</p>',
     sik=['<code>match</code> ends and does nothing', 'You get a <code>ValueError</code>', 'The first <code>case</code> block runs', 'The last <code>case</code> block runs'], dogru=0,
     neden='A <code>match</code> does not have to cover every value. If nothing fits, the program continues with the line after it.'),
dict(tur='klasik', konu=M, ad='Opening Hours', yan=True, soru='<p class="dsq-q">A library is open 10-20 on weekdays and 10-16 on Saturday, and it is closed on Sunday. Write this with <code>match</code>.</p>',
     cevap='[[py]]\nday = "Saturday"\nmatch day:\n    case "Saturday":\n        print("10-16")\n    case "Sunday":\n        print("Closed")\n    case _:\n        print("10-20")\n[[/py]]<p>The day is compared with fixed values, which suits <code>match</code>. There is one weakness: a misspelt day also ends up in the last case. To avoid that, list the five weekdays with <code>|</code>.</p>'),
]
