OZET = {
    'sunum': 'Slides for Chapter 7 of Programming with Python: creating and changing lists, two names for one list, sorting, list comprehensions, tuples and unpacking.',
    'not': 'Lecture notes for Chapter 7 of Programming with Python: list methods, enumerate and zip, copying, sort and sorted, comprehensions, tuples and nested lists.',
    'soru': 'Study questions for Chapter 7 of Programming with Python: list methods, shared lists, sorting, list comprehensions and tuples, each with an answer.',
}
KONULAR = ['Creating and reading lists', 'Changing a list', 'Two names, one list', 'Sorting', 'List comprehensions', 'Tuples', 'Nested lists']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Lists</strong><p>Create a list, read its items, add new ones and take old ones out.</p></div>
  <div class="ds-deck__card"><strong>Names and copies</strong><p>Notice when two names refer to the same list, and make a copy when you need one.</p></div>
  <div class="ds-deck__card"><strong>Sorting and comprehensions</strong><p>Choose between <code>sort</code> and <code>sorted</code>, and write a list comprehension.</p></div>
  <div class="ds-deck__card"><strong>Tuples</strong><p>Create and unpack tuples, and decide when a tuple is better than a list.</p></div>
</div>'''),
('Creating and reading lists', 'What Is a List?', '', '''
[[py]]
temps = [14, 17, 11, 20]
print(len(temps), temps[0], temps[-1])
print(temps[1:3])
print(17 in temps, sum(temps) / len(temps))
empty = []
print(empty, list("cat"), list(range(5)))
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>list</strong> keeps several values together, in order. Each value is an <strong>item</strong>.</li>
  <li>Indexes, slices and <code>len</code> work as they do with strings. <code>in</code> looks for an equal item, and <code>sum</code> adds up numbers.</li>
  <li>The items may have different types, but usually they are all of one kind.</li>
  <li><code>list</code> makes a list from anything that a <code>for</code> loop can go through.</li>
</ul>'''),
('Creating and reading lists', 'Going Through a List', '', '''
[[py]]
runners = ["Emma", "Tom", "Alice"]
times = [52, 58, 61]

for place, name in enumerate(runners, start=1):
    print(place, name)
for name, time in zip(runners, times):
    print(name, time, end="; ")
[[/py]]
<ul style="margin-top:12px">
  <li>If you only need the items, write <code>for name in runners:</code>.</li>
  <li><code>enumerate</code> gives you two values each time, a number and an item. Without <code>start</code> it counts from 0.</li>
  <li><code>zip</code> walks through two lists side by side. It stops when the shorter one ends.</li>
</ul>'''),
('Changing a list', 'Adding, Removing and Replacing Items', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Operation</th><th>What it does</th><th>If <code>a = [5, 3, 8]</code></th></tr></thead>
  <tbody>
    <tr><td><code>a[1] = 9</code></td><td>Replaces the item at index 1</td><td><code>[5, 9, 8]</code></td></tr>
    <tr><td><code>a.append(4)</code></td><td>Adds one item at the end</td><td><code>[5, 3, 8, 4]</code></td></tr>
    <tr><td><code>a.insert(1, 7)</code></td><td>Puts an item at index 1</td><td><code>[5, 7, 3, 8]</code></td></tr>
    <tr><td><code>a.extend([1, 2])</code></td><td>Adds all items of another list</td><td><code>[5, 3, 8, 1, 2]</code></td></tr>
    <tr><td><code>a.pop()</code></td><td>Takes out the last item and returns it</td><td><code>[5, 3]</code>, returns 8</td></tr>
    <tr><td><code>a.remove(3)</code></td><td>Deletes the first item equal to 3</td><td><code>[5, 8]</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Lists are <strong>mutable</strong>: they can change. String methods give you a new string, but <code>append</code>, <code>insert</code> and <code>remove</code> change the list itself and return <code>None</code>.</div>'''),
('Changing a list', 'Start Empty and Fill It', 'Step by step', '''
[[iz]]
temps = [14, 21, 25]  #: Three temperatures.
warm = []  #: The result starts as an empty list.
for t in temps:  #: The loop takes the items one by one.
    if t > 20:  #: Is this day warm enough?
        warm.append(t)  #: Yes, so it goes to the end of the result.
print(warm)  #: Only the warm days are left.
[[/iz]]'''),
('Two names, one list', 'Assignment Does Not Copy', 'Step by step', '''
[[iz]]
a = [1, 2, 3]  #: Python creates a list, and <code>a</code> refers to it.
b = a  #: There is still only one list. Now it has two names.
c = a[:]  #: A slice is a new list with the same items.
b.append(4)  #: We changed the list through <code>b</code>, and <code>a</code> shows it too.
a[0] = 9  #: The same is true the other way. Only <code>c</code> stays as it was.
print(a == b, a == c)  #: <code>==</code> compares the items.
print(a is b, a is c)  #: <code>is</code> asks whether both names refer to one and the same list.
[[/iz]]'''),
('Two names, one list', 'Making a Copy', '', '''
<div class="py-cols">
<div><h3>One list</h3>[[py]]
mine = ["tea", "jam"]
yours = mine
yours.append("milk")
print(mine)
print(yours)
[[/py]]</div>
<div><h3>Two lists</h3>[[py]]
mine = ["tea", "jam"]
yours = mine.copy()
yours.append("milk")
print(mine)
print(yours)
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li><code>mine.copy()</code>, <code>mine[:]</code> and <code>list(mine)</code> all make a copy.</li>
  <li>With numbers and strings you never notice this, because they cannot change.</li>
  <li>The copy is <strong>shallow</strong>. If an item is itself a list, both copies share it.</li>
</ul>'''),
('Two names, one list', 'Lists and Functions', '', '''
[[py]]
def double_all(numbers):            # changes the list it is given
    for i in range(len(numbers)):
        numbers[i] *= 2

def doubled(numbers):               # returns a new list
    result = numbers.copy()
    double_all(result)
    return result
data = [10, 20]
print(doubled(data), data)
double_all(data)
print(data)
[[/py]]
<ul style="margin-top:10px">
  <li>Passing a list to a function does not copy it. The parameter is one more name for it.</li>
  <li>So a function can change a list that belongs to its caller.</li>
</ul>'''),
('Sorting', 'sort and sorted', '', '''
[[py]]
ages = [31, 24, 47]
in_order = sorted(ages)
print(in_order, ages)
ages.sort(reverse=True)
print(ages)
print(ages.sort())
[[/py]]
<ul style="margin-top:12px">
  <li><code>sorted(ages)</code> returns a new list and does not touch the old one.</li>
  <li><code>ages.sort()</code> rearranges the list itself and returns <code>None</code>.</li>
  <li><code>reverse=True</code> puts the largest first.</li>
  <li>Never write <code>ages = ages.sort()</code>. You would lose the list and keep <code>None</code>.</li>
</ul>'''),
('Sorting', 'Choosing What to Sort By', '', '''
[[py]]
animals = ["elephant", "bear", "cat", "wolf"]
print(sorted(animals, key=len))

prices = [4.5, 12.0, 3.5]
print(min(prices), max(prices), sum(prices))
print(prices.index(12.0), prices.count(3.5))
[[/py]]
<ul style="margin-top:12px">
  <li>Python calls the <code>key</code> function on each item and sorts by the answers.</li>
  <li>When two answers are equal, the items keep their old order, like <code>bear</code> and <code>wolf</code>.</li>
  <li><code>min</code>, <code>max</code> and <code>sum</code> look at the whole list.</li>
  <li><code>index</code> tells you where an item is. If it is not there, you get a <code>ValueError</code>.</li>
</ul>'''),
('List comprehensions', 'List Comprehensions', '', '''
<div class="py-cols">
<div><h3>With a loop</h3>[[py]]
squares = []
for n in range(6):
    squares.append(n * n)
print(squares)
[[/py]]</div>
<div><h3>As a comprehension</h3>[[py]]
squares = [n * n for n in range(6)]
print(squares)
[[/py]]</div>
</div>
<div style="margin-top:12px">[[py]]
temps = [14, 21, 25]
print([t for t in temps if t > 20])
print([w.title() for w in "salt and pepper".split() if w != "and"])
[[/py]]</div>
<ul style="margin-top:12px">
  <li>Pattern: <code>[expression for name in items if condition]</code>; the <code>if</code> is optional.</li>
  <li>Use it to transform or filter. For longer jobs, write a loop.</li>
</ul>'''),
('Tuples', 'A Tuple Cannot Change', '', '''
[[py hata]]
point = (3, 7)
print(point[0], len(point), point + (5,))
print(type((5)), type((5,)))
point[0] = 4
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>tuple</strong> is a sequence like a list, but once it is made it stays as it is.</li>
  <li>Indexes, slices, <code>len</code> and <code>in</code> all work. There is no <code>append</code>.</li>
  <li>It is the comma that makes the tuple. For a single item, write <code>(5,)</code>.</li>
</ul>'''),
('Tuples', 'Unpacking', '', '''
[[py]]
name, age, city = ("Alice", 23, "Leeds")
print(name, city)
a, b = 3, 8
a, b = b, a                      # swap
print(a, b)
first, *rest = [10, 20, 30, 40]
print(first, rest)
for item, price in [("bread", 3), ("eggs", 4)]:
    print(item, price, end="; ")
[[/py]]
<ul style="margin-top:12px">
  <li>Handing out the items of a sequence to several names is called <strong>unpacking</strong>.</li>
  <li>A name with a star collects everything that is left, as a list.</li>
</ul>'''),
('Tuples', 'List or Tuple?', '', '''
<table class="ds-deck__table">
  <thead><tr><th></th><th>List</th><th>Tuple</th></tr></thead>
  <tbody>
    <tr><td><strong>You write</strong></td><td><code>[1, 2, 3]</code></td><td><code>(1, 2, 3)</code></td></tr>
    <tr><td><strong>Can it change?</strong></td><td>Yes, at any time</td><td>No</td></tr>
    <tr><td><strong>Good for</strong></td><td>Any number of similar things: marks, names, prices</td><td>The parts of one thing: a name, an age and a city</td></tr>
    <tr><td><strong>You often see it</strong></td><td>As a result that a loop fills</td><td>As the result of a function or a key in a dictionary (Chapter 8)</td></tr>
  </tbody>
</table>
<div style="margin-top:14px">[[py]]
print(list((1, 2)), tuple([1, 2]), (1, 5) < (2, 0))
[[/py]]</div>
<p style="margin-top:10px">You can turn one into the other. When Python compares two lists or two tuples, the first items that differ decide.</p>'''),
('Nested lists', 'A Table Made of Lists', '', '''
[[py]]
table = [[7, 9, 8],
         [6, 5, 10]]
print(table[1], table[1][2])
print([sum(row) for row in table])
print([row[0] for row in table])      # the first column
wrong = [[0] * 2] * 3
wrong[0][0] = 7
print(wrong)
[[/py]]
<ul style="margin-top:10px">
  <li><code>table[row][column]</code> picks out one value.</li>
  <li><code>* 3</code> does not make three rows. It repeats one row three times. Write <code>[ [0] * 2 for _ in range(3) ]</code> to get separate rows.</li>
</ul>'''),
('Nested lists', 'Putting It Together: Quiz Night', '', '''
[[py]]
def total(team):
    name, rounds = team
    return sum(rounds)

teams = [("Owls", [7, 5, 8]), ("Foxes", [9, 6, 9]), ("Bears", [4, 8, 6])]
ranking = sorted(teams, key=total, reverse=True)
for place, team in enumerate(ranking, start=1):
    print(f"{place}. {team[0]:<8}{total(team):>3}")
strong = [name for name, rounds in teams if max(rounds) >= 9]
print("Nine or more in a round:", ", ".join(strong))
[[/py]]
<p style="margin-top:10px">Each team is a tuple, and all the teams are in a list. We hand the function <code>total</code> to <code>sorted</code>, so the ranking follows the points.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>Lists can change and tuples cannot. Both keep their items in order.</li>
  <li><code>append</code>, <code>insert</code>, <code>pop</code> and <code>remove</code> change the list itself.</li>
  <li><code>b = a</code> gives one list a second name. Use <code>copy</code> or <code>[:]</code> to get another list.</li>
  <li><code>sorted</code> returns a new list; <code>sort</code> works on the list you have.</li>
  <li>A list comprehension transforms and filters in a single line.</li>
  <li>Unpacking hands out the items of a sequence to several names at once.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, "Data Structures", docs.python.org/3/tutorial/datastructures.html.</li>
  <li>Python Software Foundation, <em>Sorting Techniques</em>, docs.python.org/3/howto/sorting.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Imagine writing a program for the temperatures of a whole year. You would not want 365 variables. A list solves this: it keeps any number of values in order under one name. In this chapter we create lists, change them, sort them and build new ones from old ones. We also look closely at a point that confuses many beginners, namely what happens when two names refer to the same list. The last part introduces tuples, which are like lists that never change.'
CIKTILAR = [
    ('Lists', 'Create a list, read it with indexes and slices, and add or remove items.'),
    ('Loops over lists', 'Number the items with <code>enumerate</code> and go through two lists together with <code>zip</code>.'),
    ('Names and copies', 'Notice when two names refer to the same list, and make a copy when you need one.'),
    ('Sorting and comprehensions', 'Explain how <code>sort</code> differs from <code>sorted</code>, sort by a rule of your own, and write list comprehensions.'),
    ('Tuples', 'Say how a tuple differs from a list, and unpack values into several names.'),
]
NOT = [
('Creating and reading lists', '''
<h3>Items in order</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 7.1</span>
<p>A <strong>list</strong> is a value that holds other values in order and can be changed later. The values inside it are its <strong>items</strong>.</p></div>
<p>To make a list, put the items between square brackets and separate them with commas. You already know how to read it, because everything works as it did with strings. Counting starts at 0, negative indexes count from the end, and a slice stops before its second number.</p>
[[py]]
temps = [14, 17, 11, 20]
print(len(temps))
print(temps[0], temps[-1])
print(temps[1:3])
print(17 in temps, 30 in temps)
[[/py]]
<p>An index gives you one item, but a slice always gives you a list. So <code>temps[1:2]</code> is not the number 17; it is a list with 17 in it. And if you ask for an index that does not exist, you get the <code>IndexError</code> you met in Chapter 6.</p>
<p>The operator <code>in</code> is a little stricter with lists. In a string it finds any piece of the text, but in a list it looks for a whole item. So <code>"cat" in "cathedral"</code> is true, while <code>"cat" in ["cathedral"]</code> is false.</p>
<p>If you leave out the first number of a slice, it starts at the beginning; if you leave out the second, it runs to the end. A third number sets the step, and a step of <code>-1</code> goes backwards. Slices are also more forgiving than indexes. When one reaches past the end, you simply get the items that exist:</p>
[[py]]
temps = [14, 17, 11, 20]
print(temps[:2], temps[-2:])
print(temps[::2], temps[::-1])
print(temps[2:10])
print(temps)
[[/py]]
<p>The last line shows that slicing has not changed <code>temps</code>. Each slice was a new list.</p>
<p>An empty pair of brackets, <code>[]</code>, is a list with nothing in it. The function <code>list</code> builds a list from other things that you can loop over:</p>
[[py]]
print(list("cat"))
print(list(range(5)))
print([1, 2] + [3], [0] * 4)
[[/py]]
<p>With <code>+</code> you get a new list containing the items of both, and with <code>*</code> the items are repeated. Python lets you mix numbers, strings and anything else in one list. In practice most lists hold one kind of thing, since you usually want to do the same with every item.</p>
<h3>Going through a list</h3>
<p>A <code>for</code> loop gives you the items in order. Sometimes you also want to number them, and <code>enumerate</code> does that for you. When you have two lists that belong together, <code>zip</code> takes one item from each at every step. Both hand you two values at a time, so you write two names after <code>for</code>, with a comma between them. The section on tuples explains why this works.</p>
[[py]]
runners = ["Emma", "Tom", "Alice"]
times = [52, 58, 61]

for name in runners:
    print(name, end=" ")
print()
for place, name in enumerate(runners, start=1):
    print(place, name)
for name, time in zip(runners, times):
    print(name, "took", time, "minutes")
[[/py]]
<p>If you leave out <code>start</code>, the numbers begin at 0, like indexes. If the two lists have different lengths, <code>zip</code> stops with the shorter one and quietly ignores the rest of the other. You may also see loops such as <code>for i in range(len(runners))</code>. They are fine, but you only need them when you want to replace items on the way.</p>
'''),
('Changing a list', '''
<p>This is where lists part company with strings. A list is <strong>mutable</strong>, which means that you can replace items, add them and take them out, and it is still the same list.</p>
[[py]]
bag = ["map", "water"]
bag.append("apple")
bag.insert(0, "phone")
print(bag)
bag[1] = "camera"
last = bag.pop()
bag.remove("phone")
print(bag, "taken out:", last)
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 7.1: Ways to change a list. Each row starts again with <code>a = [5, 3, 8]</code>.</caption>
<thead><tr><th scope="col">Operation</th><th scope="col">What it does</th><th scope="col">The list afterwards</th></tr></thead><tbody>
<tr><th scope="row"><code>a[1] = 9</code></th><td>Replaces the item at index 1</td><td><code>[5, 9, 8]</code></td></tr>
<tr><th scope="row"><code>a.append(4)</code></th><td>Adds one item at the end</td><td><code>[5, 3, 8, 4]</code></td></tr>
<tr><th scope="row"><code>a.insert(1, 7)</code></th><td>Puts an item at index 1 and moves the others along</td><td><code>[5, 7, 3, 8]</code></td></tr>
<tr><th scope="row"><code>a.extend([1, 2])</code></th><td>Adds the items of another list</td><td><code>[5, 3, 8, 1, 2]</code></td></tr>
<tr><th scope="row"><code>a.pop()</code></th><td>Takes out the last item and returns it</td><td><code>[5, 3]</code></td></tr>
<tr><th scope="row"><code>a.pop(0)</code></th><td>Takes out the item at index 0 and returns it</td><td><code>[3, 8]</code></td></tr>
<tr><th scope="row"><code>a.remove(3)</code></th><td>Deletes the first item equal to 3, or gives a <code>ValueError</code></td><td><code>[5, 8]</code></td></tr>
<tr><th scope="row"><code>del a[0]</code></th><td>Deletes the item at index 0</td><td><code>[3, 8]</code></td></tr>
<tr><th scope="row"><code>a.clear()</code></th><td>Deletes everything</td><td><code>[]</code></td></tr>
</tbody></table></div>
<p>Two of these are easy to confuse. <code>append</code> adds its argument as one item, whatever it is. If you append a list, you get a list inside a list. To add the items one by one, use <code>extend</code>:</p>
[[py]]
a = [1, 2]
a.append([3, 4])
b = [1, 2]
b.extend([3, 4])
print(a, len(a))
print(b, len(b))
[[/py]]
<p>You will write the next pattern again and again. Start with an empty list, go through some data, and append whatever you want to keep:</p>
[[py]]
temps = [14, 21, 25, 18, 23]
warm = []
for t in temps:
    if t > 20:
        warm.append(t)
print(warm, len(warm), "warm days")
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Removing items from a list while you are looping over it. When an item goes, the ones behind it move up, and the loop steps over one of them. This program should delete all even numbers, but the 6 survives:</p>
[[py]]
numbers = [4, 6, 7, 8]
for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)
print(numbers)
[[/py]]
<p>Build a new list with the items that you want to keep, and the problem never comes up.</p></div>
'''),
('Two names, one list', '''
<h3>Assignment does not copy</h3>
<p>Many people expect <code>b = a</code> to make a second list. It does not. It gives the same list a second name, sometimes called an <strong>alias</strong>. Whatever you do to the list through one name can be seen through the other.</p>
[[py]]
a = [1, 2, 3]
b = a
b.append(4)
print(a)
print(b)
print(a is b)
[[/py]]
<p>Think of a flat with two residents. If one of them buys a sofa, the other one has a sofa too. Every value that Python keeps in memory is called an <strong>object</strong>, and a list is one of them (Chapter 11 has much more about objects). The operator <code>is</code> asks whether two names refer to the same object, while <code>==</code> asks whether the contents are equal. Two flats may have the same furniture and still be two flats.</p>
<p>Why did we not notice this with numbers and strings? Because they cannot change. After <code>b = b + 1</code> the name <code>b</code> refers to a new number, and nothing happens to the old one. The same is true for <code>b = b + [4]</code>, which builds a new list. The short form <code>b += [4]</code>, however, changes the list that is already there, so <code>a</code> would show the 4 as well.</p>
<h3>Making a copy</h3>
<p>If you want a list of your own, ask for a copy. You can write <code>a.copy()</code>, <code>a[:]</code> or <code>list(a)</code>. They all do the same job:</p>
[[py]]
a = [1, 2, 3]
c = a.copy()
c.append(4)
print(a, c)
print(a is c, a[:] == a)
[[/py]]
<p>There is one more thing to know. These copies are <strong>shallow</strong>: the outer list is new, but the items in it are shared. That makes no difference for numbers. If the items are lists, a change inside one of them shows up in both places. When you need a completely separate copy, use the function <code>copy.deepcopy</code> from the standard library. Your program then has to begin with <code>import copy</code>, a kind of line that Chapter 10 explains.</p>
[[py]]
a = [[1, 2], [3, 4]]
c = a.copy()
c.append([5, 6])
c[0][0] = 99
print(a)
print(c)
[[/py]]
<h3>Passing a list to a function</h3>
<p>The same rule holds for arguments. A parameter is a new name for the list that the caller already has. If the function changes the list, the change is still there after the call:</p>
[[py]]
def double_all(numbers):
    for i in range(len(numbers)):
        numbers[i] *= 2

def doubled(numbers):
    result = []
    for n in numbers:
        result.append(n * 2)
    return result

data = [10, 20]
print(doubled(data), data)
double_all(data)
print(data)
[[/py]]
<p>Notice that <code>double_all</code> assigns to <code>numbers[i]</code>. A loop such as <code>for n in numbers</code> with <code>n *= 2</code> in the body would leave the list as it is, because the assignment only makes the name <code>n</code> refer to a new number.</p>
<p>Both kinds of function are useful. If yours changes the list, say so in the docstring, so that nobody is surprised. Do not change the list and return it as well, because then the caller may believe that there are two lists.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Using an empty list as a default value. Python creates the default once, when it reads the definition, and every call without that argument gets the same list:</p>
[[py]]
def add(x, items=[]):
    items.append(x)
    return items

print(add(1))
print(add(2))
[[/py]]
<p>You would expect <code>[2]</code> from the second call, but the 1 is still there. Use <code>None</code> as the default and make the list in the body. Then each call gets a fresh one:</p>
[[py]]
def add(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items

print(add(1))
print(add(2))
[[/py]]</div>
'''),
('Sorting and other whole-list operations', '''
<h3>sort and sorted</h3>
<p>Python offers two ways to put a list in order. The function <code>sorted</code> returns a new list. The method <code>sort</code> rearranges the list you already have, and returns <code>None</code>.</p>
[[py]]
ages = [31, 24, 47]
print(sorted(ages), ages)
ages.sort()
print(ages)
ages.sort(reverse=True)
print(ages)
[[/py]]
<p>In the first line of the output the original list has not moved. Use <code>sorted</code> if you will need the old order again. And watch out for <code>ages = ages.sort()</code>. It looks harmless, but it throws the list away and leaves you with <code>None</code>.</p>
<p>Python can only sort items that it can compare. A list like <code>[3, "a"]</code> gives a <code>TypeError</code>, since a number is neither smaller nor larger than a string. If your words have accents or capitals, remember the function <code>plain</code> from Chapter 6.</p>
<h3>Sorting by a rule of your own</h3>
<p>The argument <code>key</code> takes a function. Python calls it once for each item and sorts by the values that come back:</p>
[[py]]
def last_letter(word):
    return word[-1]

animals = ["elephant", "bear", "cat", "wolf"]
print(sorted(animals, key=len))
print(sorted(animals, key=last_letter))
[[/py]]
<p>There are no parentheses after <code>len</code> or <code>last_letter</code>. We are not calling the function here; we hand it over, and <code>sorted</code> does the calling. If two items have the same key, they stay in the order they had before. That is why <code>bear</code> comes before <code>wolf</code> in the first result, and <code>elephant</code> before <code>cat</code> in the second. For a rule as short as <code>last_letter</code> you can also use a <code>lambda</code> from Chapter 5: <code>sorted(animals, key=lambda w: w[-1])</code>.</p>
<h3>Smallest, largest, total</h3>
<p>For lists of numbers you rarely need a loop to find the usual figures:</p>
[[py]]
prices = [4.5, 12.0, 3.5, 12.0]
print(min(prices), max(prices), sum(prices) / len(prices))
print(prices.index(12.0), prices.count(12.0))
print("Cheapest: number", prices.index(min(prices)) + 1)
[[/py]]
<p><code>index</code> finds the first place where a value occurs. We add 1 in the last line because people count from one. Be careful with empty lists: <code>min</code> and <code>max</code> give an error, and the average would mean dividing by zero. If a list may be empty, check first. An empty list counts as false, so <code>if prices:</code> is all you need.</p>
'''),
('List comprehensions', '''
<p>Making a new list out of an old one is such a common job that Python has a short way to write it, the <strong>list comprehension</strong>. Inside square brackets you first say what each new item should be, and then write the loop:</p>
[[py]]
squares = []
for n in range(6):
    squares.append(n * n)

same = [n * n for n in range(6)]
print(squares)
print(same == squares)
[[/py]]
<p>Read it aloud and it sounds almost like English: "n times n for each n in the range up to 6". You can add an <code>if</code> at the end to choose which items to use:</p>
[[py]]
temps = [14, 21, 25, 18, 23]
print([t for t in temps if t > 20])
print([t * 9 / 5 + 32 for t in temps])
print([w.title() for w in "salt and pepper".split() if w != "and"])

text = "12, 7, 30"
numbers = [int(piece) for piece in text.split(",")]
print(sum(numbers))
[[/py]]
<p>The last example is worth remembering. It turns a line of text into a list of numbers. The space in <code>" 7"</code> does no harm, because <code>int</code> ignores spaces at the ends.</p>
<p>Do not use a comprehension for everything. It is meant for short jobs whose result is a list. If you need several steps for each item, write a normal loop, and your readers will thank you. A comprehension that only calls <code>print</code> is a bad idea too, since it builds a list full of <code>None</code> that nobody wants.</p>
'''),
('Tuples and unpacking', '''
<h3>Tuples</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 7.2</span>
<p>A <strong>tuple</strong> holds values in a fixed order, like a list, but it cannot be changed after it has been created.</p></div>
<p>We usually write a tuple in parentheses, although it is really the comma that makes it one. You can read it in all the ways you know from lists. You just cannot assign to it:</p>
[[py hata]]
point = (3, 7)
print(point[0], len(point), 7 in point)
print(type((5)), type((5,)))
point[0] = 4
[[/py]]
<p>Look at the second line of the output. <code>(5)</code> is only a number in parentheses, as in arithmetic. If you want a tuple with one item, you need the comma: <code>(5,)</code>.</p>
<h3>Unpacking</h3>
<p>In Chapter 5 you saw a function return two values that went straight into two names. That was <strong>unpacking</strong>. Write several names on the left of the equals sign, and each takes one item from the sequence on the right. It works with lists too.</p>
[[py]]
name, age, city = ("Alice", 23, "Leeds")
print(name, age, city)

a, b = 3, 8
a, b = b, a
print(a, b)

first, *rest = [10, 20, 30, 40]
print(first, rest)
[[/py]]
<p>In many languages you need a third variable to swap two values. Here Python first packs the right side into a tuple and only then hands out the items, so nothing gets lost. A name with a star takes whatever is left over, as a list. Without a star, the number of names must equal the number of items, or you get a <code>ValueError</code>. You have used unpacking in loops as well, with <code>enumerate</code> and <code>zip</code>.</p>
<h3>Which one should you use?</h3>
<p>Use a list when you have some number of similar things and that number may change: marks, file names, players waiting for a game. Use a tuple when a few different values together describe one thing, such as the two coordinates of a point or the name and age of a person. Because a tuple cannot change, nobody can spoil it by accident. There is a practical reason as well. In Chapter 8 you will see that a list cannot be a key in a dictionary, but a tuple can, as long as its own items cannot change.</p>
<p>Python compares lists and tuples item by item, and the first difference decides. This gives you a simple way to sort dates, for example, if you write the year first:</p>
[[py]]
dates = [(2026, 12), (2025, 3), (2026, 1)]
print(sorted(dates))
print((1, 5) < (2, 0), tuple([1, 2]), list((3, 4)))
[[/py]]
'''),
('Nested lists, and two programs', '''
<h3>Tables</h3>
<p>The items of a list can be lists themselves. If each inner list is a row, you have a table. The first index chooses the row and the second one the column:</p>
[[py]]
table = [[7, 9, 8],
         [6, 5, 10]]
print(table[1], table[1][2])
for row in table:
    for points in row:
        print(f"{points:>4}", end="")
    print("  total", sum(row))
print([row[0] for row in table])
[[/py]]
<p>A row is easy to get, because it is already a list. A column is not stored anywhere, so we have to collect it: one item from each row, always at the same index. The comprehension in the last line does this for the first column.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Making an empty table with a star. The star repeats the inner list, but it does not copy it. All the rows are then one and the same list:</p>
[[py]]
wrong = [[0] * 2] * 3
wrong[0][0] = 7
print(wrong)

right = [[0] * 2 for _ in range(3)]
right[0][0] = 7
print(right)
[[/py]]
<p>The comprehension works out <code>[0] * 2</code> again for each row and so makes three different lists. The name <code>_</code> is a common choice for a loop variable that you do not use.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 7.1: Quiz night</span>
<p>Four teams play three rounds. We keep each team as a tuple with its name and a list of points. The program prints the ranking, the teams that had an excellent round, and the average total:</p>
[[py]]
def total(team):
    """Add up the points of a (name, rounds) tuple."""
    name, rounds = team
    return sum(rounds)

teams = [("Owls", [7, 5, 8]), ("Foxes", [9, 6, 9]),
         ("Bears", [4, 8, 6]), ("Larks", [6, 9, 6])]

ranking = sorted(teams, key=total, reverse=True)
for place, team in enumerate(ranking, start=1):
    print(f"{place}. {team[0]:<8}{total(team):>3}")

strong = [name for name, rounds in teams if max(rounds) >= 9]
print("Nine or more in a round:", ", ".join(strong))
totals = [total(team) for team in teams]
print(f"Average total: {sum(totals) / len(totals):.1f}")
[[/py]]
<p>The function <code>total</code> does three jobs here: it is the rule for sorting, it gives the number to print, and it fills the list <code>totals</code>. The teams in <code>strong</code> are in the order in which they signed up, since <code>sorted</code> left the original list alone.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 7.2: A running total</span>
<p>Oliver writes down how much he saves each week. He would like to see how much he had at the end of every week:</p>
[[py]]
def running_total(amounts):
    """Return a list with the sum so far after each amount."""
    result = []
    so_far = 0
    for amount in amounts:
        so_far += amount
        result.append(so_far)
    return result

saved = [20, 35, 0, 15, 40]
print(running_total(saved))
for week, amount in enumerate(running_total(saved), start=1):
    if amount >= 60:
        print("60 euros reached in week", week)
        break
[[/py]]
<p>The result has as many items as the input, and the last one equals <code>sum(saved)</code>. The <code>break</code> stops the second loop at the first week that is good enough.</p></div>
'''),
('Summary', '''
<ul>
<li>A list can be changed and a tuple cannot. You read both in the same way, with indexes, slices, <code>len</code> and <code>in</code>.</li>
<li><code>append</code> adds one item and <code>extend</code> adds the items of another list. <code>pop</code> removes by position, <code>remove</code> by value.</li>
<li><code>enumerate</code> numbers the items; <code>zip</code> pairs up two lists.</li>
<li>After <code>b = a</code> there is one list with two names. If you need two lists, make a copy, and remember that the copy is shallow.</li>
<li><code>sorted</code> returns a new list, while <code>sort</code> changes the list and returns <code>None</code>. The <code>key</code> function decides what to sort by.</li>
<li>A comprehension has the form <code>[expression for name in items if condition]</code>.</li>
<li>Unpacking gives each item of a sequence its own name in one assignment.</li>
</ul>
'''),
]
DENE = [
('<p>What does this program print?</p>[[py yalniz]]\na = [6, 2, 9]\nb = a\nc = sorted(a)\nb.append(1)\nprint(a, c)\n[[/py]]',
 '<p>It prints <code>[6, 2, 9, 1] [2, 6, 9]</code>. The names <code>a</code> and <code>b</code> share one list, so you can see the new item through both. <code>sorted</code> made a separate list before that, and it does not change.</p>'),
('<p>Write a function that returns a list without repeated values. The items should stay in the order in which they first appear.</p>',
 '[[py]]\ndef unique(items):\n    result = []\n    for x in items:\n        if x not in result:\n            result.append(x)\n    return result\n\nprint(unique(["tea", "milk", "tea", "jam", "milk"]))\n[[/py]]'),
('<p>Use one comprehension to get the numbers from 1 to 60 that can be divided by 4 but not by 3.</p>',
 '[[py]]\nprint([n for n in range(1, 61) if n % 4 == 0 and n % 3 != 0])\n[[/py]]'),
('<p>Why does this program print <code>None</code>?</p>[[py]]\nnames = ["Tom", "Alice"]\nnames = names.sort()\nprint(names)\n[[/py]]',
 '<p><code>sort</code> does its work on the list itself and returns <code>None</code>. The assignment then puts that <code>None</code> into <code>names</code>, and the list is lost. Write just <code>names.sort()</code>, or <code>names = sorted(names)</code>.</p>'),
('<p>You have a list of tuples, each with the name of a city and its population in millions. Print the cities from the largest to the smallest.</p>',
 '[[py]]\ndef population(city):\n    return city[1]\n\ncities = [("Northport", 1.2), ("Eastham", 3.4), ("Westbury", 0.8)]\nfor name, millions in sorted(cities, key=population, reverse=True):\n    print(f"{name:<10}{millions:>4}")\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, "Data Structures", <a href="https://docs.python.org/3/tutorial/datastructures.html">docs.python.org/3/tutorial/datastructures.html</a>.',
    'Python Software Foundation, <em>Sorting Techniques</em>, <a href="https://docs.python.org/3/howto/sorting.html">docs.python.org/3/howto/sorting.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

O, D, A, S, U, T, I = 'Creating and reading lists', 'Changing a list', 'Two names, one list', 'Sorting', 'List comprehensions', 'Tuples', 'Nested lists'
SORULAR = [
dict(tur='kod', konu=O, ad='enumerate and zip', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\na = ["p", "q", "r"]\nb = [5, 6]\nfor i, x in enumerate(a, start=1):\n    print(i, x, end=" ")\nprint()\nfor x, n in zip(a, b):\n    print(x, n, end=" ")\n[[/py]]',
     cevap='<pre>1 p 2 q 3 r\np 5 q 6</pre><ul><li>With <code>start=1</code> the counting begins at 1.</li><li><code>zip</code> stops when <code>b</code> is finished, so <code>r</code> has no partner and is left out.</li></ul>'),
dict(tur='mc', konu=D, ad='append or extend?', soru='<p class="dsq-q">After <code>a = [1, 2]</code> and <code>a.append([3, 4, 5])</code>, what is <code>len(a)</code>?</p>',
     sik=['3', '5', '2', 'There is a <code>TypeError</code>'], dogru=0,
     neden='<code>append</code> adds its argument as a single item, so the third item is the list <code>[3, 4, 5]</code>. With <code>extend</code> the length would be 5.'),
dict(tur='kod', konu=D, ad='Where Did the Queue Go?', soru='<p class="dsq-q">Two people should be in the queue. Why does the last line fail instead?</p>[[py hata]]\nqueue = ["Alice"]\nqueue = queue.append("Tom")\nprint(len(queue))\n[[/py]]',
     cevap='<p>Tom was added, but <code>append</code> changes the list and returns <code>None</code>. The assignment then puts that <code>None</code> in place of the list, and <code>len</code> cannot count it. Write <code>queue.append("Tom")</code> on its own, without <code>queue =</code>.</p>'),
dict(tur='iz', konu=D, ad='One List, Many Changes', soru='<p class="dsq-q">What does the list look like after each line?</p>',
     kod='[[iz]]\na = [8, 3]  #: A list with two items.\na.append(5)  #: 5 goes to the end.\na.insert(0, 6)  #: 6 takes the first place and the others move along.\nx = a.pop(1)  #: The item at index 1 comes out, and <code>x</code> keeps it.\na.sort()  #: The list itself is put in order.\na[0] = x  #: The first item is replaced.\nprint(a)  #: This is what is left.\n[[/iz]]'),
dict(tur='kod', konu=A, ad='Inside and Outside', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ndef change(items):\n    items.append("z")\n    items = ["new"]\n    return items\n\na = ["x", "y"]\nb = change(a)\nprint(a)\nprint(b)\n[[/py]]',
     cevap='<pre>[\'x\', \'y\', \'z\']\n[\'new\']</pre><ul><li><code>append</code> changes the list that the caller passed in.</li><li>The assignment only makes the local name refer to another list. It has no effect on <code>a</code>.</li></ul>'),
dict(tur='mc', konu=A, ad='Which One Is Not a Copy?', soru='<p class="dsq-q">Let <code>a = [1, 2, 3]</code>. Which line does <strong>not</strong> create a new list?</p>',
     sik=['<code>b = a.copy()</code>', '<code>b = list(a)</code>', '<code>b = a</code>', '<code>b = a[:]</code>'], dogru=2,
     neden='<code>b = a</code> only adds a second name for the same list. The other three build a new list with the same items.'),
dict(tur='klasik', konu=A, ad='The List That Remembers', yan=True, soru='<p class="dsq-q">Why does the second result also contain "pen"? How would you repair the function?</p>[[py]]\ndef pack(item, box=[]):\n    box.append(item)\n    return box\n\npack("pen")\nprint(pack("cup"))\n[[/py]]',
     cevap='<p>The default list is created once, when Python reads the definition. Every call without a box puts its item into that same list.</p><pre>def pack(item, box=None):\n    if box is None:\n        box = []\n    box.append(item)\n    return box</pre>'),
dict(tur='mc', konu=S, ad='The Result of sort', soru='<p class="dsq-q">With <code>a = [5, 9, 1]</code>, what does <code>print(a.sort())</code> show?</p>',
     sik=['<code>[1, 5, 9]</code>', '<code>[5, 9, 1]</code>', '<code>[9, 5, 1]</code>', '<code>None</code>'], dogru=3,
     neden='The method sorts the list but returns nothing useful. To print the numbers in order, write <code>print(sorted(a))</code>.'),
dict(tur='kod', konu=S, ad='Words of Equal Length', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nfruit = ["plum", "fig", "kiwi", "date"]\nprint(sorted(fruit))\nprint(sorted(fruit, key=len))\nprint(sorted(fruit, key=len, reverse=True))\n[[/py]]',
     cevap='<pre>[\'date\', \'fig\', \'kiwi\', \'plum\']\n[\'fig\', \'plum\', \'kiwi\', \'date\']\n[\'plum\', \'kiwi\', \'date\', \'fig\']</pre><ul><li>Without a key, the order is alphabetical.</li><li>With <code>key=len</code> only the length counts. Words of equal length stay in the order of the original list.</li><li><code>reverse=True</code> puts the long words first, but it does not turn equal words round.</li></ul>'),
dict(tur='kod', konu=U, ad='Reading Comprehensions', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ns = [2, -3, 5, -1]\nprint([x for x in s if x > 0])\nprint([-x for x in s if x < 0])\nprint(len([x for x in s if x > 4]))\n[[/py]]',
     cevap='<pre>[2, 5]\n[3, 1]\n1</pre><ul><li>The condition looks at the original item. The expression is worked out only for the items that pass.</li><li>The last line counts: it builds a list of the matching items and takes its length.</li></ul>'),
dict(tur='klasik', konu=U, ad='Close to the Best', yan=True, soru='<p class="dsq-q">Write a function that takes a list of scores and returns those that are at most 5 points below the best one. An empty list should give an empty list.</p>',
     cevap='[[py]]\ndef close_to_best(scores):\n    if not scores:\n        return []\n    best = max(scores)\n    return [s for s in scores if best - s <= 5]\n\nprint(close_to_best([81, 94, 89, 96, 91]))\nprint(close_to_best([]))\n[[/py]]<p>Find the best score once, before the comprehension. <code>max</code> fails for an empty list, so that case is dealt with first.</p>'),
dict(tur='mc', konu=T, ad='A Tuple with One Item', soru='<p class="dsq-q">Which of these is a tuple with one item?</p>',
     sik=['<code>("a")</code>', '<code>("a",)</code>', '<code>["a"]</code>', '<code>{"a"}</code>'], dogru=1,
     neden='The comma makes the tuple. <code>("a")</code> is a string in parentheses, square brackets make a list, and braces make a set, which you will meet in Chapter 8.'),
dict(tur='klasik', konu=T, ad='Swapping Two Values', soru='<p class="dsq-q">Why do the two lines <code>a = b</code> and <code>b = a</code> not swap the values, although <code>a, b = b, a</code> does?</p>',
     cevap='<p>After <code>a = b</code> the old value of <code>a</code> is gone. The second line gives <code>b</code> the value that it already has, so both names end up with the same one.</p><p>In <code>a, b = b, a</code> Python works out the whole right side first and packs both old values into a tuple. Only then does it hand them to the names.</p>'),
dict(tur='klasik', konu=I, ad='Column Totals', yan=True, soru='<p class="dsq-q">All rows of a table have the same length. Write a function that returns the totals of its columns as a list.</p>[[py yalniz]]\ntable = [[2, 4, 6],\n         [1, 1, 1]]\n# expected: [3, 5, 7]\n[[/py]]',
     cevap='[[py]]\ndef column_totals(table):\n    result = []\n    for c in range(len(table[0])):\n        col = [row[c] for row in table]\n        result.append(sum(col))\n    return result\n\nt = [[2, 4, 6], [1, 1, 1]]\nprint(column_totals(t))\n[[/py]]<p>The outer loop goes through the column numbers, and the comprehension collects one column.</p>'),
]
