OZET = {
    'sunum': 'Slides for Chapter 4 of Programming with Python: while and for loops, range, counting and adding up, break, continue, nested loops and loops that never end.',
    'not': 'Lecture notes for Chapter 4 of Programming with Python: while, for and range, counters and totals, break and continue, nested and endless loops, with examples.',
    'soru': 'Study questions for Chapter 4 of Programming with Python: while, the limits of range, totals and counters, break, continue and nested loops, with answers.',
}
KONULAR = ['while', 'for and range', 'Counting and adding', 'break and continue', 'Nested loops', 'Endless loops']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Writing loops</strong><p>Repeat a job with <code>while</code> or <code>for</code>, and know which one suits it.</p></div>
  <div class="ds-deck__card"><strong>Patterns</strong><p>Count things, add them up and find the largest one.</p></div>
  <div class="ds-deck__card"><strong>Changing the flow</strong><p>Leave a loop with <code>break</code> and skip a turn with <code>continue</code>.</p></div>
  <div class="ds-deck__card"><strong>Tracing</strong><p>Follow a loop inside a loop step by step, and find out why a loop never ends.</p></div>
</div>'''),
('while', 'The while Loop', '', '''
[[py]]
bacteria = 100
hours = 0
while bacteria < 5000:
    bacteria *= 2
    hours += 1
print(bacteria, "bacteria after", hours, "hours")
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>loop</strong> repeats a block. One run of the block is called an <strong>iteration</strong>.</li>
  <li>Python checks the condition before every iteration. While it is true, the block runs again.</li>
  <li>If the condition is false at the start, the block does not run at all.</li>
  <li>Something in the block has to change the condition sooner or later. Here <code>bacteria</code> keeps growing.</li>
</ul>'''),
('while', 'Counting Down', 'Step by step', '''
[[iz]]
count = 3  #: The counter gets its first value.
while count > 0:  #: Python checks the condition again before each iteration.
    print(count)  #: The present value is printed.
    count -= 1  #: One less, and back to the condition.
print("Lift-off!")  #: 0 &gt; 0 is false, so the loop is over.
[[/iz]]
<p style="margin-top:10px">The block runs three times, but the condition is checked four times. The fourth check is the one that ends the loop.</p>'''),
('for and range', 'for and range', '', '''
[[py]]
for i in range(4):
    print("Lap", i)

for n in range(1, 4):
    print(n, "times 12 is", n * 12)
[[/py]]
<ul style="margin-top:12px">
  <li>A <code>for</code> loop takes the items of a sequence one by one. In each iteration the name refers to the next item.</li>
  <li><code>range(4)</code> produces 0, 1, 2 and 3. <strong>The stop value is not included.</strong></li>
  <li>You do not have to increase a counter yourself.</li>
</ul>'''),
('for and range', 'What range Can Do', '', '''
<table class="ds-deck__table">
  <thead><tr><th>You write</th><th>You get</th><th>Remark</th></tr></thead>
  <tbody>
    <tr><td><code>range(5)</code></td><td>0, 1, 2, 3, 4</td><td>Five numbers, starting from 0</td></tr>
    <tr><td><code>range(2, 6)</code></td><td>2, 3, 4, 5</td><td>With the start, without the stop</td></tr>
    <tr><td><code>range(0, 10, 3)</code></td><td>0, 3, 6, 9</td><td>The third number is the step</td></tr>
    <tr><td><code>range(5, 0, -1)</code></td><td>5, 4, 3, 2, 1</td><td>A negative step counts down</td></tr>
    <tr><td><code>range(4, 4)</code></td><td>nothing</td><td>The loop never runs</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>To count from 1 to <code>n</code> with <code>n</code> included, write <code>range(1, n + 1)</code>.</li>
  <li><code>range</code> takes whole numbers only. <code>range(0, 1, 0.1)</code> is a <code>TypeError</code>.</li>
</ul>'''),
('for and range', 'Looping over a String', '', '''
[[py]]
sentence = "the rain in spain"
spaces = 0
for letter in sentence:
    if letter == " ":
        spaces += 1
print("Words:", spaces + 1)
[[/py]]
<ul style="margin-top:12px">
  <li>A <code>for</code> loop goes through a string character by character.</li>
  <li>Choose a name that says what an item is. <code>letter</code> tells the reader more than <code>i</code>.</li>
  <li>Later you will use the same loop for lists (Chapter 7) and for the lines of a file (Chapter 9).</li>
</ul>'''),
('for and range', 'Which Loop Should You Use?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Situation</th><th>Loop</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td>You know how many times</td><td><code>for</code> with <code>range</code></td><td>Read the marks of ten students</td></tr>
    <tr><td>You go through a sequence</td><td><code>for</code></td><td>Look at every letter of a word</td></tr>
    <tr><td>You wait for something to happen</td><td><code>while</code></td><td>Save money until you reach a goal</td></tr>
    <tr><td>The user decides when to stop</td><td><code>while</code></td><td>A menu, a game</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">You could write every <code>for</code> loop as a <code>while</code> loop. With <code>for</code>, the start, the stop and the step are on one line, so there is less to forget.</div>'''),
('Counting and adding', 'Adding Up', 'Step by step', '''
[[iz]]
total = 0  #: Start with nothing, before the loop.
for i in range(1, 5):  #: <code>i</code> gets the next number. When there are no more, the loop ends.
    total += i  #: Add it to what we have so far.
print(total)  #: 1 + 2 + 3 + 4 = 10
[[/iz]]
<ul style="margin-top:10px">
  <li>The first line must stay <strong>outside</strong> the loop. Inside, it would reset the total every time.</li>
  <li>For a product, start with 1. If you start with 0, the result is always 0.</li>
</ul>'''),
('Counting and adding', 'A Counter and a Maximum', '', '''
[[py girdi="8200|11450|9900"]]
good_days = 0
best = 0
for day in range(1, 4):
    steps = int(input(f"Steps on day {day}: "))
    if steps >= 9000:
        good_days += 1
    if steps > best:
        best = steps
print("Good days:", good_days, "- Best:", best)
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>counter</strong> goes up by 1, but only when the condition is true.</li>
  <li>A <strong>maximum</strong> remembers the largest value so far and changes when a larger one arrives.</li>
  <li>Starting <code>best</code> at 0 is safe here, because steps are never negative.</li>
</ul>'''),
('break and continue', 'Leaving Early with break', '', '''
[[py]]
number = 91
for d in range(2, number):
    if number % d == 0:
        print(number, "is not prime:", d, "divides it")
        break
else:
    print(number, "is prime")
[[/py]]
<ul style="margin-top:12px">
  <li><code>break</code> ends the loop at once. When you have found what you need, there is no reason to go on.</li>
  <li>A loop can have an <code>else</code> block. It runs when the loop finishes <em>without</em> a <code>break</code>.</li>
  <li>Look at the indentation: this <code>else</code> belongs to <code>for</code> and not to <code>if</code>.</li>
</ul>'''),
('break and continue', 'Skipping a Turn with continue', '', '''
[[py]]
for row in range(11, 16):
    if row == 13:
        continue
    print("Row", row)
[[/py]]
<ul style="margin-top:12px">
  <li><code>continue</code> skips the rest of the block and goes on with the next iteration.</li>
  <li>A <code>for</code> loop moves to the next item by itself, so nothing can go wrong there.</li>
  <li>In a <code>while</code> loop, make sure that <code>continue</code> does not skip the line that changes the counter. If it does, the loop never ends.</li>
  <li>Often a plain <code>if</code> says the same thing more simply. A block of one line may follow the colon: <code>if row != 13: print("Row", row)</code></li>
</ul>'''),
('break and continue', 'Asking Until the Answer Is Good', '', '''
[[py girdi="0|9|4"]]
while True:
    stars = int(input("Rate us from 1 to 5: "))
    if 1 <= stars <= 5:
        break
    print("Please choose a number from 1 to 5.")
print("Thank you for", stars, "stars!")
[[/py]]
<ul style="margin-top:12px">
  <li>The condition <code>True</code> never becomes false, so the only way out is <code>break</code>.</li>
  <li>This form is useful when you can decide only in the middle of the block. Here we must read an answer before we can check it.</li>
</ul>'''),
('Nested loops', 'A Loop Inside a Loop', 'Step by step', '''
[[iz]]
for week in range(1, 3):  #: The outer loop moves to the next week, or ends if there is none.
    for day in range(1, 3):  #: The inner loop starts again for every week.
        print(week, day)  #: This line runs 2 × 2 = 4 times in all.
[[/iz]]
<ul style="margin-top:10px">
  <li>For each iteration of the outer loop, the inner loop runs <strong>from beginning to end</strong>.</li>
  <li>Multiply the two numbers of iterations to see how often the inner block runs.</li>
  <li><code>break</code> ends only the loop it is in. The other loop goes on.</li>
</ul>'''),
('Nested loops', 'A Multiplication Table', '', '''
[[py]]
for row in range(1, 6):
    for column in range(1, 6):
        print(f"{row * column:4}", end="")
    print()
[[/py]]
<ul style="margin-top:12px">
  <li>The inner loop writes one row. Because of <code>end=""</code>, the numbers stay on the same line.</li>
  <li>The <code>:4</code> gives each number a space four characters wide, so the columns line up.</li>
  <li>The empty <code>print()</code> ends the row. It belongs to the outer loop and runs once per row.</li>
</ul>'''),
('Endless loops', 'Why Does It Never Stop?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Reason</th><th>Code with the mistake</th><th>Repair</th></tr></thead>
  <tbody>
    <tr><td>The counter never changes</td><td><code>while i &lt; 5: print(i)</code></td><td>Add <code>i += 1</code> to the block</td></tr>
    <tr><td>It goes the wrong way</td><td><code>while i &gt; 0: i += 1</code></td><td>Write <code>i -= 1</code></td></tr>
    <tr><td>It jumps over the target</td><td><code>i = 1</code>, <code>while i != 10: i += 2</code></td><td>Use <code>while i &lt; 10</code></td></tr>
    <tr><td>A test for an exact decimal</td><td><code>while x != 1.0: x += 0.1</code></td><td>Count with whole numbers</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>To stop a program at the command line, press <strong>Ctrl + C</strong>.</li>
  <li>If you cannot see the reason, print the variables of the condition inside the loop and watch how they change.</li>
</ul>'''),
('Endless loops', 'Putting It Together: Shopping Total', '', '''
[[py girdi="2.40|1.95|6.10|0"]]
items = 0
total = 0
while True:
    price = float(input("Price (0 to finish): "))
    if price == 0:
        break
    items += 1
    total += price
if items > 0:
    print(f"{items} items, {total:.2f} euros")
else:
    print("Your basket is empty.")
[[/py]]'''),
('Summary', 'Summary', '', '''
<ul>
  <li><code>while</code> repeats a block as long as a condition is true. <code>for</code> runs it once for each item of a sequence.</li>
  <li><code>range(a, b)</code> starts at <code>a</code> and stops just before <code>b</code>.</li>
  <li>Set totals and counters to 0 before the loop and change them inside it.</li>
  <li><code>break</code> leaves the loop; <code>continue</code> goes on to the next iteration.</li>
  <li>In nested loops, multiply the numbers of iterations to find out how often the inner block runs.</li>
  <li>If a loop never ends, nothing in it makes the condition false.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>: More Control Flow Tools, docs.python.org/3/tutorial/controlflow.html.</li>
  <li>Python Software Foundation, <em>The Python Standard Library</em>: Built-in Types (Ranges), docs.python.org/3/library/stdtypes.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Nobody enjoys doing the same thing a thousand times, but a computer does not mind. A loop lets you write an instruction once and have it repeated as often as you need. This chapter introduces the two loops of Python, <code>while</code> and <code>for</code>, and shows how to count, add up and search with them. Then we put loops inside loops. We also look at the loop that never stops, because sooner or later you will write one by accident.'
CIKTILAR = [
    ('Writing loops', 'Repeat a job with <code>while</code> or <code>for</code>, and choose the one that suits it.'),
    ('Patterns', 'Use a loop to count things, add them up and find the largest one.'),
    ('Changing the flow', 'Leave a loop with <code>break</code> and skip a turn with <code>continue</code>.'),
    ('Tracing', 'Follow nested loops step by step, and explain why a loop never ends.'),
]
NOT = [
('The while loop', '''
<h3>Repeat while something is true</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 4.1</span>
<p>A <strong>loop</strong> is a statement that runs a block of code again and again. Each run of the block is one <strong>iteration</strong>.</p></div>
<p>A <code>while</code> statement looks just like an <code>if</code> statement. The difference comes at the end of the block, where Python goes back and checks the condition once more. Suppose that a colony of bacteria doubles every hour. How long does it take to grow from 100 to 5000?</p>
[[py]]
bacteria = 100
hours = 0
while bacteria < 5000:
    bacteria *= 2
    hours += 1
print(bacteria, "bacteria after", hours, "hours")
[[/py]]
<p>After five hours there are 3200, which is still less than 5000, so the block runs again. After the sixth hour there are 6400. Python checks the condition, finds that it is false, and moves on to the line after the loop. Notice that the loop does not stop in the middle of a block at the moment when 5000 is passed. The condition is checked only at the beginning of each iteration.</p>
<p>If the condition is false the first time, the block is skipped completely. Start with 8000 bacteria and the answer is 0 hours.</p>
<h3>Counting with while</h3>
<p>You can also use a counter to decide how many times a loop runs. Three things are needed. The counter gets a first value, the condition checks it, and the block changes it:</p>
[[py]]
count = 3
while count > 0:
    print(count)
    count -= 1
print("Lift-off!")
[[/py]]
<p>The block runs three times and the condition is checked four times, since Python has to find out that <code>count</code> has reached 0. Without a first value, the <code>while</code> line is a <code>NameError</code>. If the block never changes the counter, the loop never ends. We come back to such loops in Section 4.6.</p>
'''),
('The for loop and range', '''
<h3>One item after another</h3>
<p>A <strong>sequence</strong> is a number of items in a fixed order. A <code>for</code> loop goes through it from beginning to end. In each iteration, the name after <code>for</code> refers to the next item, and when there are no more items the loop is finished. A string is a sequence of characters, so we can already use it:</p>
[[py]]
sentence = "the rain in spain"
spaces = 0
for letter in sentence:
    if letter == " ":
        spaces += 1
print("Words:", spaces + 1)
[[/py]]
<p>Four words have three spaces between them, and that is why we add one. (Two spaces in a row would fool this program. Chapter 6 has a better way.)</p>
<h3>Numbers from range</h3>
<p>When you simply want to repeat something a number of times, let <code>range</code> produce the numbers:</p>
[[py]]
for i in range(4):
    print("Lap", i)
[[/py]]
<p>There are four laps, but the numbers go from 0 to 3. Python starts at 0 and stops <em>before</em> the number you give. You can also choose the start and the step yourself. The start is included and the stop never is.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 4.1: The forms of range.</caption>
<thead><tr><th scope="col">You write</th><th scope="col">You get</th><th scope="col">What you gave</th></tr></thead><tbody>
<tr><th scope="row"><code>range(5)</code></th><td>0, 1, 2, 3, 4</td><td>Only the stop</td></tr>
<tr><th scope="row"><code>range(2, 6)</code></th><td>2, 3, 4, 5</td><td>Start and stop</td></tr>
<tr><th scope="row"><code>range(0, 10, 3)</code></th><td>0, 3, 6, 9</td><td>Start, stop and step</td></tr>
<tr><th scope="row"><code>range(5, 0, -1)</code></th><td>5, 4, 3, 2, 1</td><td>A negative step</td></tr>
<tr><th scope="row"><code>range(4, 4)</code></th><td>nothing</td><td>Start and stop are the same</td></tr>
</tbody></table></div>
<p>Leaving out the stop value seems strange at first, but it makes counting easy. <code>range(n)</code> gives exactly <code>n</code> numbers, and <code>range(a, b)</code> gives <code>b - a</code> of them. If you want the last number as well, add one to the stop:</p>
[[py]]
n = 5
for i in range(1, n + 1):
    print(i, "times 12 is", i * 12)
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Trying to loop over a number. The number 5 is a single value and has no items to go through:</p>
[[py hata]]
for i in 5:
    print(i)
[[/py]]
<p>"Not iterable" means that a <code>for</code> loop cannot take this value apart. Write <code>for i in range(5):</code> instead.</p></div>
<h3>for or while?</h3>
<p>Ask whether you know, before the loop starts, how many times it will run. If you do, or if you are going through a sequence, choose <code>for</code>. Everything about the counting is on one line, and you cannot forget to change the counter. If the loop has to wait for something, choose <code>while</code>. Nobody can say in advance how many times a user will type a wrong password.</p>
<p>Compare the two forms. Both loops print the same numbers, but in the first one the counting is spread over three lines. Because of <code>end=" "</code> the numbers stay on one line, and the empty <code>print()</code> after each loop ends that line:</p>
[[py]]
i = 2
while i < 11:
    print(i, end=" ")
    i += 4
print()

for i in range(2, 11, 4):
    print(i, end=" ")
print()
[[/py]]
<p>One warning about <code>for</code>: giving the loop variable a new value inside the block does not change the number of iterations. In the next iteration, <code>range</code> hands out its next number and your value is forgotten.</p>
'''),
('Counting and adding up', '''
<h3>Totals</h3>
<p>Most loops follow one of a few patterns, and it pays to know them by heart. The first is the total. Set a variable to 0 before the loop, add something to it in each iteration, and use it after the loop:</p>
[[py]]
total = 0
for i in range(1, 101):
    total += i
print(total)
[[/py]]
<p>This is the sum of the numbers from 1 to 100. You can check it with the formula 100 × 101 / 2. A product works in the same way, except that you must start with 1. Here is the factorial of 10, that is 1 × 2 × 3 × … × 10. It is also the number of ways in which ten people can stand in a queue:</p>
[[py]]
people = 10
ways = 1
for i in range(2, people + 1):
    ways *= i
print(people, "people can queue in", ways, "ways")
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Putting the first line inside the loop. The total goes back to 0 every time, and only the last number survives:</p>
[[py]]
for i in range(1, 5):
    total = 0
    total += i
print(total)
[[/py]]
<p>The answer should be 10. Move <code>total = 0</code> above the <code>for</code> line.</p></div>
<h3>Counters and maximums</h3>
<p>A counter is a total that grows by 1, and usually only when some condition is true. To find the largest value, remember the best one so far and replace it whenever something better comes along. One loop can do both jobs. This one looks at three days from a step counter:</p>
[[py girdi="8200|11450|9900"]]
good_days = 0
best = 0
for day in range(1, 4):
    steps = int(input(f"Steps on day {day}: "))
    if steps >= 9000:
        good_days += 1
    if steps > best:
        best = steps
print("Good days:", good_days, "- Best:", best)
[[/py]]
<p>Is it right to start <code>best</code> at 0? For steps it is, since you cannot walk fewer than none. For winter temperatures in Helsinki it would be a mistake. If every value is below zero, none of them beats 0, and the program reports a temperature that was never measured. In such a case, use the first value as the starting point, as we did for the largest of three numbers in "Test yourself" in Chapter 3.</p>
'''),
('break and continue', '''
<h3>Leaving a loop early</h3>
<p>If you are looking for your keys, you stop when you find them. <code>break</code> does the same for a loop: it ends the loop immediately, wherever you are in the block. This program looks for the smallest number, apart from 1, that divides 91:</p>
[[py]]
number = 91
for d in range(2, number + 1):
    if number % d == 0:
        break
print("Smallest divisor:", d)
[[/py]]
<p>The loop stops at 7 and never tries the other numbers. The variable <code>d</code> keeps its last value after the loop, so we can still print it.</p>
<p>Sometimes you cannot write the condition at the top, because you do not know enough yet. When you ask a user for a number, you must read the answer before you can check it. For such cases, programmers write <code>while True</code>, which would run for ever, and put a <code>break</code> in the middle:</p>
[[py girdi="0|9|4"]]
while True:
    stars = int(input("Rate us from 1 to 5: "))
    if 1 <= stars <= 5:
        break
    print("Please choose a number from 1 to 5.")
print("Thank you for", stars, "stars!")
[[/py]]
<h3>Skipping one turn</h3>
<p><code>continue</code> is less drastic. It leaves out the rest of the block this time and carries on with the next iteration. In this loop we leave out every multiple of 3:</p>
[[py]]
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()
[[/py]]
<p>Be careful with <code>continue</code> in a <code>while</code> loop. If it jumps over the line that changes the counter, the counter stays where it is and the loop is stuck.</p>
<h3>A loop with else</h3>
<p>Python has a feature that few other languages offer. You can put an <code>else</code> block after a <code>for</code> or a <code>while</code> loop, and it runs only if the loop came to its natural end, without a <code>break</code>. It helps to read it as "if we did not break".</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 4.1: Is it prime?</span>
<p>A whole number greater than 1 is prime if only 1 and the number itself divide it. We try the numbers in between, one by one:</p>
[[py girdi="97"]]
number = int(input("Number: "))
for d in range(2, number):
    if number % d == 0:
        print(number, "is not prime:", d, "divides it")
        break
else:
    print(number, "is prime")
[[/py]]
<p>The <code>else</code> stands in the same column as <code>for</code>. If you move it under the <code>if</code>, the program prints "is prime" again and again, once for every <code>d</code> that does not divide the number. The program is correct from 2 upwards. For 1 the loop never runs, so it wrongly says that 1 is prime. It also does far more work than it needs to, and one of the questions in "Test yourself" shows how to make it faster.</p></div>
'''),
('Loops inside loops', '''
<p>The block of a loop may contain another loop. Think of a clock: for every hour, the minute hand goes all the way round. In the same way, the inner loop runs from start to finish for each iteration of the outer one.</p>
[[py]]
for week in range(1, 3):
    for day in range(1, 4):
        print("week", week, "day", day)
[[/py]]
<p>Two weeks with three days each make 2 × 3 = 6 lines. To find out how often the inner block runs, multiply. This number grows quickly. If both loops have a thousand iterations, the inner block runs a million times, and you will begin to notice the wait.</p>
<h3>Rows and columns</h3>
<p>Nested loops are the natural choice for anything with rows and columns. The outer loop goes down the rows, and the inner loop goes along one row:</p>
[[py]]
for row in range(1, 6):
    for column in range(1, 6):
        print(f"{row * column:4}", end="")
    print()
[[/py]]
<p>Two details make this look like a table. With <code>end=""</code>, <code>print</code> does not start a new line after each number. And <code>:4</code> in the f-string gives every number a space four characters wide, with the number on the right, so that 5 and 25 line up. When a row is complete, the empty <code>print()</code> starts the next one.</p>
<p>The inner loop may also depend on the outer one. Here the first row has one star, the second has two, and so on:</p>
[[py]]
for row in range(1, 5):
    for _ in range(row):
        print("*", end=" ")
    print()
[[/py]]
<p>We never use the variable of the inner loop. An underscore is the usual name in that case, and it tells the reader not to look for it.</p>
<p>Finally, remember that <code>break</code> and <code>continue</code> affect only the nearest loop. In the next program, <code>break</code> stops the search for one number, and the outer loop goes on to the next number:</p>
[[py]]
for n in range(30, 35):
    for d in range(2, n):
        if n % d == 0:
            print(n, "can be divided by", d)
            break
    else:
        print(n, "is prime")
[[/py]]
'''),
('Loops that never end', '''
<h3>Finding the reason</h3>
<p>If the condition of a loop never becomes false, the loop runs for ever. This is called an endless loop, or an <strong>infinite loop</strong>. You have seen a useful one, <code>while True</code> with a <code>break</code> inside. The other kind appears by accident. The program seems to hang, or it fills the screen with the same line. This one prints 1 until you lose patience:</p>
<pre class="nt-code"><code>i = 1
while i &lt;= 5:
    print(i)
i += 1</code></pre>
<p>Can you see it? The last line is not indented, so it is not part of the loop, and Python never gets there. Move it four spaces to the right and all is well.</p>
<p>A counter can also jump over its target. If you start at 1 and add 2 each time, you go from 9 straight to 11, and a loop with <code>while i != 10</code> never stops. It is safer to write <code>&lt;</code> or <code>&lt;=</code> than <code>!=</code>.</p>
<p>Decimal numbers can set the same trap in a less obvious way. As we saw in Chapter 2, 0.1 is not stored exactly. Add it ten times and look at the result:</p>
[[py]]
x = 0.0
for i in range(10):
    x += 0.1
print(x)
print(x == 1.0)
[[/py]]
<p>A loop that waits for <code>x</code> to be exactly 1.0 will wait for ever. Count with whole numbers and calculate the decimal value from the counter, for example as <code>i / 10</code>. The loop then ends when it should, and the small errors do not add up.</p>
<p>When a program is stuck, press <strong>Ctrl + C</strong> at the command line. Python stops and shows a <code>KeyboardInterrupt</code>. On the web page of these notes, use the <strong>Stop</strong> button instead. Then add a <code>print</code> inside the loop that shows the variables in the condition. After a few lines of output the reason is usually clear.</p>
<h3>One too many, one too few</h3>
<p>There is a quieter mistake as well. The loop ends, but it has run once too often or once too rarely. Programmers meet it so often that it has a name, the <strong>off-by-one error</strong>. Perhaps you wrote <code>range(1, 10)</code> and expected the 10, or used <code>&lt;</code> where you needed <code>&lt;=</code>. Test the loop with a very small case, such as three iterations, and look closely at the first and the last value.</p>
<h3>A complete program: a shopping total</h3>
<p>This program does not know how many things you are going to buy. It keeps asking for prices until you type 0, and then it shows the total and the most expensive item:</p>
[[py girdi="2.40|1.95|6.10|0"]]
items = 0
total = 0
highest = 0
while True:
    price = float(input("Price (0 to finish): "))
    if price == 0:
        break
    if price < 0:
        print("A price cannot be negative.")
        continue
    items += 1
    total += price
    if price > highest:
        highest = price

if items > 0:
    print(f"{items} items, {total:.2f} euros")
    print(f"Most expensive: {highest:.2f} euros")
else:
    print("Your basket is empty.")
[[/py]]
<p>You will recognise the pieces: a counter, a total and a maximum, all in one loop. We can use 0 as the signal to stop because nothing in the shop costs 0. The check at the end is there for the customer who buys nothing. For that person, "0 items, 0.00 euros" would be true but not very friendly.</p>
'''),
('Summary', '''
<ul>
<li>A <code>while</code> loop checks its condition before every iteration and goes on as long as it is true.</li>
<li>A <code>for</code> loop takes the items of a sequence in order. Use it with <code>range</code> when you know the number of iterations.</li>
<li><code>range(start, stop, step)</code> includes the start and leaves out the stop.</li>
<li>Totals start at 0 and products at 1, and both are set before the loop.</li>
<li><code>break</code> ends the nearest loop. <code>continue</code> skips the rest of one iteration.</li>
<li>The <code>else</code> block of a loop runs when there was no <code>break</code>.</li>
<li>The inner block of two nested loops runs as many times as the product of their iterations.</li>
<li>When a loop never ends, look for a counter that does not change or that jumps over its target.</li>
</ul>
'''),
]
DENE = [
('<p>What does this program print?</p>[[py yalniz]]\nfor i in range(10, 0, -3):\n    print(i, end=" ")\nprint()\n[[/py]]',
 '<p>It prints <code>10 7 4 1</code>. The next number would be -2, which lies beyond the stop value 0, so the loop ends.</p>'),
('<p>Take a positive whole number. If it is even, halve it; if it is odd, multiply it by 3 and add 1. Repeat until you reach 1. Write a program that counts the steps.</p>',
 '[[py girdi="6"]]\nn = int(input("Start: "))\nsteps = 0\nwhile n != 1:\n    if n % 2 == 0:\n        n //= 2\n    else:\n        n = 3 * n + 1\n    steps += 1\nprint("Steps:", steps)\n[[/py]]<p>You cannot tell in advance how long this takes, so <code>while</code> is the right loop. This is the famous Collatz problem. Nobody has yet proved that every starting number reaches 1.</p>'),
('<p>Two buses leave the station at the same time. One comes back every 4 minutes and the other every 6. Print the minutes in the first hour when both are at the station again.</p>',
 '[[py]]\nfor minute in range(1, 61):\n    if minute % 4 == 0 and minute % 6 == 0:\n        print(minute, end=" ")\nprint()\n[[/py]]<p>They meet every 12 minutes. The stop value is 61 because minute 60 belongs to the first hour as well.</p>'),
('<p>To check whether a number is prime, it is enough to try divisors whose square is not larger than the number. Why? How do you write the loop?</p>',
 '<p>If a number is a product of two factors, they cannot both be larger than its square root. So if you have found no factor up to the square root, there is none above it either.</p>[[py]]\nnumber = 9973\nd = 2\nwhile d * d <= number:\n    if number % d == 0:\n        print(number, "is not prime")\n        break\n    d += 1\nelse:\n    print(number, "is prime")\n    print("Last divisor tried:", d - 1)\n[[/py]]<p>Fewer than a hundred iterations do the work of almost ten thousand.</p>'),
('<p>Why does this code never finish?</p><pre class="nt-code"><code>i = 0\nwhile i &lt; 5:\n    if i == 2:\n        continue\n    print(i)\n    i += 1</code></pre>',
 '<p>When <code>i</code> is 2, <code>continue</code> jumps over the last line, so <code>i</code> stays 2 and the same thing happens again. With <code>for i in range(5)</code> there is no such danger, because the loop itself fetches the next number.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, More Control Flow Tools, <a href="https://docs.python.org/3/tutorial/controlflow.html">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, Built-in Types, <a href="https://docs.python.org/3/library/stdtypes.html#ranges">docs.python.org/3/library/stdtypes.html#ranges</a>: <code>range</code>.',
    'Python Software Foundation, <em>The Python Language Reference</em>, Compound Statements, <a href="https://docs.python.org/3/reference/compound_stmts.html">docs.python.org/3/reference/compound_stmts.html</a>: <code>while</code>, <code>for</code> and the <code>else</code> of a loop.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

W, R, T, B, N, S = 'while', 'for and range', 'Counting and adding', 'break and continue', 'Nested loops', 'Endless loops'
SORULAR = [
dict(tur='iz', konu=W, ad='Halving a Number', soru='<p class="dsq-q">How many iterations are there, and what are the values after each step?</p>',
     kod='[[iz]]\nn = 13  #: We start with 13.\nrounds = 0  #: No rounds yet.\nwhile n > 1:  #: Go on while <code>n</code> is more than 1.\n    n = n // 2  #: Halve it and round down.\n    rounds += 1  #: One more round.\nprint(rounds)  #: 13, 6, 3, 1: three rounds.\n[[/iz]]'),
dict(tur='mc', konu=W, ad='Checking the Condition', soru='<p class="dsq-q">The block of a <code>while</code> loop ran 6 times, and then the condition was false. How many times was the condition checked?</p>',
     sik=['5', '6', '7', '12'], dogru=2,
     neden='Python checks it before each of the 6 iterations and once more when it turns out to be false: 6 + 1 = 7.'),
dict(tur='klasik', konu=W, ad='The Frog in the Well', yan=True, soru='<p class="dsq-q">A frog sits at the bottom of a well that is 10 metres deep. It climbs 3 metres every day and slips back 2 metres every night. Write a program that finds the day on which it gets out.</p>',
     cevap='[[py]]\nheight = 0\nday = 0\nwhile height < 10:\n    day += 1\n    height += 3\n    if height < 10:\n        height -= 2\nprint("Out on day", day)\n[[/py]]<p>The <code>if</code> matters: once the frog is out, it does not slip back. Without it, the answer would be day 10.</p>'),
dict(tur='mc', konu=R, ad='Start, Stop and Step', soru='<p class="dsq-q">Which numbers does <code>range(3, 12, 4)</code> produce?</p>',
     sik=['3, 7, 11', '3, 7, 11, 15', '4, 8, 12', '3, 4, 5, 6'], dogru=0,
     neden='It starts at 3, adds 4 each time, and stops before it reaches 12.'),
dict(tur='kod', konu=R, ad='Building a String', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nresult = ""\nfor letter in "stop":\n    result = letter + result\nprint(result)\n[[/py]]',
     cevap='<pre>pots</pre><p>Each letter is placed <strong>in front of</strong> the text we have so far: <code>s</code>, <code>ts</code>, <code>ots</code>, <code>pots</code>. The loop turns the word round.</p>'),
dict(tur='klasik', konu=T, ad='A Total That Is Too Small', yan=True, soru='<p class="dsq-q">This program should add the numbers from 1 to 10 and print 55. Where is the mistake?</p>[[py]]\ntotal = 0\nfor i in range(1, 10):\n    total += i\nprint(total)\n[[/py]]',
     cevap='<p><code>range(1, 10)</code> ends with 9, so 10 is never added. Move the stop value up by one:</p><pre>for i in range(1, 11):</pre><p>The size of the error is a clue. The answer is exactly 10 too small, and 10 is the number that is missing.</p>'),
dict(tur='klasik', konu=T, ad='Counting Sevens', yan=True, soru='<p class="dsq-q">Write a program that counts how many times the digit 7 appears in the numbers from 1 to 100.</p>',
     cevap='[[py]]\nsevens = 0\nfor n in range(1, 101):\n    for digit in str(n):\n        if digit == "7":\n            sevens += 1\nprint("Sevens:", sevens)\n[[/py]]<p><code>str(n)</code> turns the number into text, and the inner loop looks at its digits. The number 77 counts twice.</p>'),
dict(tur='klasik', konu=T, ad='The Coldest Morning', yan=True, soru='<p class="dsq-q">Write a program that reads the temperature on three mornings and prints the lowest one. What goes wrong if you start the lowest value at 0?</p>',
     cevap='[[py girdi="6|3|8"]]\nlowest = int(input("Day 1: "))\nfor day in range(2, 4):\n    degrees = int(input(f"Day {day}: "))\n    if degrees < lowest:\n        lowest = degrees\nprint("Lowest:", lowest)\n[[/py]]<p>The first morning is the lowest so far, and the loop compares the other two with it. If you start at 0, none of these mornings is colder, and the program prints 0, which nobody measured.</p>'),
dict(tur='kod', konu=B, ad='Two Ways to Jump', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nfor i in range(1, 10):\n    if i == 3:\n        continue\n    if i == 6:\n        break\n    print(i, end=" ")\nprint("done")\n[[/py]]',
     cevap='<pre>1 2 4 5 done</pre><ul><li>At 3, the rest of the block is skipped, but the loop goes on.</li><li>At 6 the loop is over. Python never gets to 7, 8 and 9.</li></ul>'),
dict(tur='klasik', konu=B, ad='Giving Up Too Soon', yan=True, soru='<p class="dsq-q">There is a z in "puzzle", but this program does not find it. Why?</p>[[py]]\nfor letter in "puzzle":\n    if letter == "z":\n        print("Found a z")\n        break\n    else:\n        print("No z here")\n        break\n[[/py]]',
     cevap='<p>The program looks at the p, sees that it is not a z, and stops. One letter is not enough to say "no".</p><p>That answer has to wait until every letter has been checked. Give the <code>else</code> to the loop:</p><pre>for letter in "puzzle":\n    if letter == "z":\n        print("Found a z")\n        break\nelse:\n    print("No z here")</pre>'),
dict(tur='mc', konu=B, ad='else after a Loop', soru='<p class="dsq-q">When does the <code>else</code> block of a <code>for</code> loop run?</p>',
     sik=['When the last <code>if</code> in the loop was false', 'When the loop was ended by <code>break</code>', 'When an item appears twice in the sequence', 'When the loop ended without a <code>break</code>'], dogru=3,
     neden='It runs when the loop has gone through all its items in the normal way. That makes it a good place for the message "not found".'),
dict(tur='mc', konu=N, ad='How Many Times?', soru='<p class="dsq-q">The outer loop uses <code>range(4)</code> and the inner loop uses <code>range(1, 6)</code>. How many times does the inner block run?</p>',
     sik=['9', '20', '24', '30'], dogru=1,
     neden='The outer loop has 4 iterations. Each time, the inner loop has 5: 4 × 5 = 20.'),
dict(tur='kod', konu=N, ad='A Triangle of Digits', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nfor i in range(3, 0, -1):\n    for j in range(1, i + 1):\n        print(j, end="")\n    print()\n[[/py]]',
     cevap='<pre>123\n12\n1</pre><p>The outer loop counts down from 3, and the inner loop counts from 1 to <code>i</code>. The empty <code>print()</code> ends each row.</p>'),
dict(tur='iz', konu=N, ad='A break in the Inner Loop', soru='<p class="dsq-q">Does <code>break</code> stop both loops? Follow the program and see.</p>',
     kod='[[iz]]\nfor letter in "ab":  #: The outer loop takes the next letter, or ends if there is none.\n    for n in range(3):  #: The inner loop takes the next number.\n        if n == 2:  #: Is it time to stop?\n            break  #: Only the inner loop ends. The outer one goes on.\n        print(letter, n)  #: This runs for 0 and 1, never for 2.\nprint("end")  #: Both letters had their turn.\n[[/iz]]'),
dict(tur='klasik', konu=S, ad='The Loop That Runs Away', yan=True, soru='<p class="dsq-q">This code should add 3 until it passes 100, but it never stops. Why?</p><pre class="is-tight">i = 0\nwhile i != 100:\n    i += 3\nprint(i)</pre>',
     cevap='<p><code>i</code> is always a multiple of 3. It goes from 99 to 102 and is never equal to 100, so the condition stays true.</p><p>Ask whether <code>i</code> is still small enough:</p><pre>while i &lt;= 100:</pre><p>Now the loop ends with 102.</p>'),
]
