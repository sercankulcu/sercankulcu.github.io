OZET = {
    'sunum': 'Slides for Chapter 8 of Programming with Python: keys and values, counting and grouping with dictionaries, why lookup is fast, sets and set operations.',
    'not': 'Lecture notes for Chapter 8 of Programming with Python: dictionaries, counting, grouping, the idea of a hash table, and sets, with code you can run.',
    'soru': 'Study questions for Chapter 8 of Programming with Python: keys and values, get, counting, grouping, hash tables and set operations, each with an answer.',
}
KONULAR = ['Keys and values', 'Walking through', 'Counting and grouping', 'Fast lookup', 'Sets', 'Choosing a structure']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Dictionaries</strong><p>Store values under keys, look them up and change them.</p></div>
  <div class="ds-deck__card"><strong>Two patterns</strong><p>Count the items in a list, and sort them into groups.</p></div>
  <div class="ds-deck__card"><strong>Speed</strong><p>Explain why finding a key is faster than searching a list.</p></div>
  <div class="ds-deck__card"><strong>Sets</strong><p>Remove duplicates, and find what two collections have in common.</p></div>
</div>'''),
('Keys and values', 'What Is a Dictionary?', '', '''
[[py]]
capitals = {"France": "Paris", "Japan": "Tokyo", "Peru": "Lima"}
print(capitals["Japan"])
print(len(capitals))
print(capitals)
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>dictionary</strong> (dict) holds pairs. Each pair has a <strong>key</strong> and a <strong>value</strong>.</li>
  <li>You find an item in a list by its position. In a dictionary you find it by its key.</li>
  <li>Write the pairs in curly brackets, with a colon between key and value.</li>
  <li>A key can appear only once, but many keys may share the same value.</li>
</ul>'''),
('Keys and values', 'When the Key Is Missing', '', '''
[[py hata]]
capitals = {"France": "Paris", "Japan": "Tokyo"}
print("Chile" in capitals)
print(capitals.get("Chile", "unknown"))
print(capitals["Chile"])
[[/py]]
<ul style="margin-top:12px">
  <li><code>in</code> tells you whether a key exists. It does not look at the values.</li>
  <li><code>get</code> never fails. For a missing key it returns its second argument, or <code>None</code> if you gave only one.</li>
  <li>Square brackets with a missing key give a <code>KeyError</code>.</li>
</ul>'''),
('Keys and values', 'Adding, Changing, Deleting', '', '''
[[py]]
basket = {"apples": 4, "bread": 1}
basket["milk"] = 2          # a new key
basket["bread"] = 3         # an existing key
basket["apples"] += 1
print(basket)
del basket["milk"]
count = basket.pop("bread")
print(count, basket)
[[/py]]
<ul style="margin-top:12px">
  <li>Assignment does both jobs: it adds the key if it is new and replaces the value if it is not.</li>
  <li><code>del</code> removes a pair. <code>pop</code> removes it and hands you the value.</li>
  <li>Dictionaries change in place, just like lists, so two names can refer to the same one.</li>
</ul>'''),
('Keys and values', 'What Can Be a Key?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Type</th><th>Allowed as a key?</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td><strong>String, number, bool</strong></td><td>Yes</td><td><code>{"age": 21}</code>, <code>{404: "Not found"}</code></td></tr>
    <tr><td><strong>Tuple</strong></td><td>Yes, if everything in it is allowed</td><td><code>{(0, 2): "X"}</code></td></tr>
    <tr><td><strong>List, dictionary, set</strong></td><td>No, you get a <code>TypeError</code></td><td><code>{[0, 2]: "X"}</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>The built-in types that can change are not allowed. If a key changed, Python could no longer find it.</li>
  <li>Values are free: a number, a list, another dictionary, even a function.</li>
</ul>
<div class="ds-deck__callout">The keys <code>1</code> and <code>"1"</code> are different. The keys <code>1</code> and <code>1.0</code> are equal, so they count as one.</div>'''),
('Walking through', 'Looping over a Dictionary', '', '''
[[py]]
legs = {"spider": 8, "ant": 6, "dog": 4}
for animal in legs:
    print(animal, end=" ")
print()
for animal, n in legs.items():
    print(f"{animal:<8}{n}")
print(sum(legs.values()))
[[/py]]
<ul style="margin-top:12px">
  <li>A plain <code>for</code> loop gives you the <strong>keys</strong>.</li>
  <li><code>items()</code> gives key and value together; <code>values()</code> gives only the values.</li>
  <li>The pairs come in the order in which their keys were added.</li>
</ul>'''),
('Walking through', 'Comprehensions and Sorting by Value', '', '''
[[py]]
scores = {"Emma": 72, "Tom": 48, "Alice": 91}
passed = {name: s for name, s in scores.items() if s >= 50}
print(passed)
print(sorted(scores))
def score_of(name):
    return scores[name]
for name in sorted(scores, key=score_of, reverse=True):
    print(name, scores[name])
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>dictionary comprehension</strong> builds <code>key: value</code> pairs, often from another dictionary.</li>
  <li><code>sorted(scores)</code> returns a sorted list of the keys.</li>
  <li>To sort by value, give <code>key</code> a function that turns a dictionary key into its value.</li>
</ul>'''),
('Counting and grouping', 'Counting', 'Step by step', '''
[[iz]]
counts = {}  #: We start with an empty dictionary.
for letter in "level":  #: Take the next letter.
    counts[letter] = counts.get(letter, 0) + 1  #: For a letter we have not met, <code>get</code> gives 0. Then we add 1.
print(counts)  #: Each letter is a key, and its value says how often it appeared.
[[/iz]]'''),
('Counting and grouping', 'Grouping', '', '''
[[py]]
words = ["bee", "ant", "bear", "cat", "ape"]
groups = {}
for word in words:
    first = word[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(word)
print(groups)
[[/py]]
<ul style="margin-top:12px">
  <li>Each key names a group, and its value is the list of members.</li>
  <li>When a group appears for the first time, it needs an empty list before you can append.</li>
  <li>A shorter form does both steps: <code>groups.setdefault(first, []).append(word)</code></li>
</ul>'''),
('Counting and grouping', 'Dictionaries inside Dictionaries', '', '''
[[py]]
books = {
    "B1": {"title": "Dracula", "copies": 3},
    "B2": {"title": "Emma", "copies": 1},
}
print(books["B1"]["title"])
books["B2"]["copies"] -= 1
for code, book in books.items():
    status = "available" if book["copies"] > 0 else "all out"
    print(code, book["title"], "-", status)
[[/py]]
<ul style="margin-top:12px">
  <li>Read the brackets from left to right: first the book, then one fact about it.</li>
  <li>The outer key should be unique. Two books can have the same title, but not the same code.</li>
</ul>'''),
('Fast lookup', 'How Python Finds a Key', '', '''
<div class="ds-deck__figure">[[akis]]Key / "plum" > Hash value / 446 > Bucket / 446 % 8 = 6 > Value / the pair stored there[[/akis]]</div>
<ul>
  <li>A dictionary is a <strong>hash table</strong>. A hash function turns the key into a number.</li>
  <li>That number says where in the table the pair belongs, so Python can go almost straight to it.</li>
  <li>The number above is the sum of the character codes. Python's own hash functions are more careful than this.</li>
  <li>Two keys may point to the same place. This is a <strong>collision</strong>, and Python settles it by comparing the keys themselves.</li>
</ul>
<div class="ds-deck__callout">Sets are built in the same way, so <code>in</code> is fast for both.</div>'''),
('Fast lookup', 'Searching a List or a Dictionary', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Items</th><th>List, worst case</th><th>Dictionary, average</th></tr></thead>
  <tbody>
    <tr><td>10</td><td>10 comparisons</td><td>a few</td></tr>
    <tr><td>1,000</td><td>1,000 comparisons</td><td>a few</td></tr>
    <tr><td>1,000,000</td><td>1,000,000 comparisons</td><td>a few</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>With a list, <code>in</code> starts at the beginning and checks one item after another.</li>
  <li>With a dictionary, the average time does not depend on how many pairs there are.</li>
  <li>The price is memory: a dictionary needs more of it than a list with as many items.</li>
  <li>Only keys are fast. <code>x in d.values()</code> is an ordinary search from start to end.</li>
</ul>'''),
('Sets', 'Sets', '', '''
[[py]]
rolls = [6, 2, 6, 5, 2, 6]
seen = set(rolls)
print(len(rolls), len(seen))
print(sorted(seen))
seen.add(1)
seen.discard(5)
print(1 in seen, 5 in seen)
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>set</strong> holds each value once. It has no order and no index.</li>
  <li><code>add</code> puts a value in. <code>discard</code> takes it out if it is there; <code>remove</code> fails if it is not.</li>
  <li>A set can hold only values that could also be dictionary keys.</li>
</ul>
<div class="ds-deck__callout">An empty set is <code>set()</code>. The brackets <code>{}</code> alone make an empty dictionary.</div>'''),
('Sets', 'Set Operations', '', '''
[[py yalniz]]
chess = {"Emma", "Tom", "Alice"}
choir = {"Tom", "Ben"}
[[/py]]
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Operation</th><th>Python</th><th>Result</th></tr></thead>
  <tbody>
    <tr><td><strong>Union</strong></td><td><code>chess | choir</code></td><td>Alice, Ben, Emma, Tom</td></tr>
    <tr><td><strong>Intersection</strong></td><td><code>chess &amp; choir</code></td><td>Tom</td></tr>
    <tr><td><strong>Difference</strong></td><td><code>chess - choir</code></td><td>Alice, Emma</td></tr>
    <tr><td><strong>Symmetric difference</strong></td><td><code>chess ^ choir</code></td><td>Alice, Ben, Emma</td></tr>
    <tr><td><strong>Subset?</strong></td><td><code>{"Tom"} &lt;= chess</code></td><td><code>True</code></td></tr>
  </tbody>
</table>
<p style="margin-top:14px">The first four make a new set and leave the two clubs as they were. For the difference, order matters: <code>choir - chess</code> is just Ben.</p>'''),
('Choosing a structure', 'Which One Should You Use?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Structure</th><th>What it is</th><th>Good for</th></tr></thead>
  <tbody>
    <tr><td><strong>List</strong></td><td>Ordered, can change</td><td>A sequence, possibly with repeats</td></tr>
    <tr><td><strong>Tuple</strong></td><td>Ordered, cannot change</td><td>A few values that belong together</td></tr>
    <tr><td><strong>Dictionary</strong></td><td>Leads from a key to a value</td><td>Anything you look up by name or number</td></tr>
    <tr><td><strong>Set</strong></td><td>Values without repeats</td><td>Membership tests, comparing two groups</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>You can combine them: a dictionary of lists, a list of dictionaries, a set of tuples.</li>
  <li>If your program keeps asking <code>in</code> about a long list, turn that list into a set.</li>
</ul>'''),
('Choosing a structure', 'Putting It Together: Who Owes What?', '', '''
[[py]]
paid = [("Emma", 30), ("Tom", 12), ("Emma", 6), ("Alice", 12)]
totals = {}
for name, amount in paid:
    totals[name] = totals.get(name, 0) + amount
share = sum(totals.values()) / len(totals)
print("Each pays", share)
for name, total in totals.items():
    print(f"{name:<6}{total - share:+.2f}")
[[/py]]
<ul style="margin-top:12px">
  <li>The list has one entry for each payment; the dictionary has one for each person.</li>
  <li>The <code>+</code> in the format shows the sign of every number. Plus means that this person gets money back.</li>
</ul>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>A dictionary stores pairs, and you reach each value through its key.</li>
  <li>If a key may be missing, test with <code>in</code> or use <code>get</code>.</li>
  <li><code>items()</code> gives you keys and values together in a loop.</li>
  <li>To count, keep a number for each key. To group, keep a list for each key.</li>
  <li>A hash table works out where a key should be, which is why lookup is fast.</li>
  <li>A set has no duplicates. Combine sets with <code>|</code>, <code>&amp;</code>, <code>-</code> and <code>^</code>.</li>
  <li>Lists and other changeable built-in types cannot be keys or members of a set.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Data Structures”, docs.python.org/3/tutorial/datastructures.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Lists are good at answering “what is in position 3?” Most of the time, though, we have a different question: what does this word mean, what does this item cost, which room is Emma in? A dictionary answers that kind of question directly. In this chapter you will build dictionaries, use them to count and to group, and see what goes on inside that makes them so quick. The last part is about sets, which are close relatives of dictionaries and very good at removing duplicates.'
CIKTILAR = [
    ('Dictionaries', 'Create a dictionary, change it, and deal with keys that may not be there.'),
    ('Two patterns', 'Count and group items with a dictionary, and list the results in order of value.'),
    ('Speed', 'Describe how a hash table works and why finding a key takes so little time.'),
    ('Sets', 'Remove duplicates, and combine sets with union, intersection and difference.'),
]
NOT = [
('Dictionaries: keys and values', '''
<h3>Making a dictionary</h3>
<p>Suppose a program has to know the capitals of a few countries. You could keep two lists, one with the countries and one with the cities, and make sure they stay in the same order. It works until somebody adds a country and forgets the city. From then on every answer is wrong, and Python will not complain. It is safer to store each country together with its capital.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 8.1</span>
<p>A <strong>dictionary</strong> is a collection of pairs. Each pair consists of a <strong>key</strong> and a <strong>value</strong>. No key appears twice, and you use the key to get the value. In Python the type is called <code>dict</code>.</p></div>
[[py]]
capitals = {"France": "Paris", "Japan": "Tokyo", "Peru": "Lima"}
print(capitals["Japan"])
print(len(capitals))
print(capitals)
[[/py]]
<p>The pairs go in curly brackets with commas between them. The key is on the left of each colon and the value is on the right. To look something up, use square brackets as you do with a list, but put a key in them and not a position. A pair of empty curly brackets, <code>{}</code>, is a dictionary with nothing in it.</p>
<h3>Missing keys</h3>
<p>If you ask for a key that is not there, Python <strong>raises</strong> a <code>KeyError</code>. That is the usual word for stopping with an error. The message shows which key was the problem:</p>
[[py hata]]
capitals = {"France": "Paris", "Japan": "Tokyo"}
print(capitals["Chile"])
[[/py]]
<p>Sometimes a missing key is perfectly normal, for example when a user types it. You can check first with <code>in</code>, or you can use the method <code>get</code>, which returns <code>None</code> when it finds nothing. Give <code>get</code> a second argument and you get that back instead.</p>
[[py]]
capitals = {"France": "Paris", "Japan": "Tokyo"}
if "Chile" in capitals:
    print(capitals["Chile"])
else:
    print("Chile is not on the list")
print(capitals.get("Chile"))
print(capitals.get("Chile", "unknown"))
print("Paris" in capitals)
[[/py]]
<p>Look at the last line. Paris is in the dictionary, but as a value, and <code>in</code> only checks keys. Note too that <code>get</code> never adds anything to the dictionary. Should you use it everywhere, just to be safe? No. If the key really ought to be there, square brackets are better, because a <code>KeyError</code> shows you the mistake at once, while a quiet <code>None</code> may cause trouble much later.</p>
<h3>Adding, changing and deleting</h3>
<p>There is no separate command for adding a pair. You assign to a key. If the key is new, Python adds it; if it exists already, the new value takes the place of the old one.</p>
[[py]]
basket = {"apples": 4, "bread": 1}
basket["milk"] = 2          # a new key
basket["bread"] = 3         # an existing key
basket["apples"] += 1
print(basket)
del basket["milk"]
count = basket.pop("bread")
print(count, basket)
[[/py]]
<p>Use <code>del</code> when you only want the pair gone and <code>pop</code> when you still need its value. Both raise a <code>KeyError</code> for a missing key, although <code>pop</code> accepts a second argument to return instead. To copy all the pairs of one dictionary into another, write <code>basket.update(other)</code>. If a key is in both, the value from <code>other</code> replaces the old one; the two are not added together.</p>
<p>What you learned about lists and names in Chapter 7 is true here as well. After <code>b = a</code> there is still only one dictionary, and it has two names. When you need a second one, use <code>a.copy()</code>.</p>
<h3>What can be a key?</h3>
<p>Strings and numbers can be keys, and so can tuples, as long as everything inside the tuple is allowed too. Lists, dictionaries and sets cannot, because their contents may change. Tuples are handy when it takes two facts to find something, such as the row and column of a square on a board:</p>
[[py hata]]
board = {(0, 0): "X", (1, 1): "O"}
print(board[(1, 1)])
board[[0, 2]] = "X"
[[/py]]
<p>For values there are no such limits. A value can be a list or even another dictionary, as we shall see soon.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Looking up a number with the text that the user typed. In a dictionary such as <code>{404: "Not found"}</code> the key is a number, but <code>input</code> returns a string, and <code>"404"</code> is a different key from <code>404</code>. Convert the answer with <code>int()</code> first.</p></div>
'''),
('Walking through a dictionary', '''
<h3>keys, values and items</h3>
<p>When you put a dictionary in a <code>for</code> loop, you get its keys. If you want the values, ask for <code>values()</code>. If you want both, use <code>items()</code>, which gives you tuples of two that you can unpack in the first line of the loop.</p>
[[py]]
legs = {"spider": 8, "ant": 6, "dog": 4}
for animal in legs:
    print(animal)
for animal, n in legs.items():
    print(f"{animal:<8}{n}")
print(sum(legs.values()))
[[/py]]
<p>A dictionary remembers the order in which its keys were added, and loops follow that order. Changing the value of a key does not move it. Still, a dictionary is not a list. <code>legs[0]</code> does not mean “the first pair”; it looks for a key called 0 and fails.</p>
<h3>Dictionary comprehensions</h3>
<p>You already know list comprehensions. The version for dictionaries has curly brackets and produces a <code>key: value</code> pair at each step. Two common uses are joining two lists and picking out some of the pairs:</p>
[[py]]
names = ["Emma", "Tom", "Alice"]
points = [72, 48, 91]
scores = {name: p for name, p in zip(names, points)}
print(scores)
passed = {name: s for name, s in scores.items() if s >= 50}
print(passed)
[[/py]]
<p>If you only want to join two lists, <code>dict(zip(names, points))</code> is shorter still.</p>
<h3>Sorting by value</h3>
<p><code>sorted(scores)</code> gives you a sorted list of the keys, which here means the names in alphabetical order. A results table needs the best score first. For that, <code>sorted</code> has to know what to compare, so you give it a function that takes a name and returns the score:</p>
[[py]]
scores = {"Emma": 72, "Tom": 48, "Alice": 91}
print(sorted(scores))
def score_of(name):
    return scores[name]
for name in sorted(scores, key=score_of, reverse=True):
    print(name, scores[name])
print("Best:", max(scores, key=score_of))
[[/py]]
<p>There are no parentheses after <code>score_of</code> in the call to <code>sorted</code>. You are handing over the function itself, and <code>sorted</code> calls it once for each name. It works with <code>max</code> and <code>min</code> too. Many programmers write <code>key=scores.get</code> and skip the extra function, since <code>get</code> already does exactly this.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Adding or deleting keys while you loop over the dictionary. Python stops with a <code>RuntimeError</code>: <code>dictionary changed size during iteration</code>. Loop over a separate list of the keys, <code>for name in list(scores):</code>, or build a new dictionary with a comprehension that keeps only what you want.</p></div>
'''),
('Counting and grouping', '''
<h3>Counting</h3>
<p>How many times does each letter appear in a word? You need one counter for each letter, but you do not know in advance which letters there will be. A dictionary solves this neatly. The letters are the keys, and the counts are the values.</p>
[[py]]
counts = {}
for letter in "level":
    counts[letter] = counts.get(letter, 0) + 1
    print(letter, counts)
[[/py]]
<p>The important part is <code>get(letter, 0)</code>. The first time a letter turns up, there is no count for it yet, so <code>get</code> says 0 and we store 1. After that it returns the count so far. You will use this line again and again, for votes, for words, for exam results. Python also has a ready-made type for the job, <code>Counter</code>, in a module called <code>collections</code>. Modules are the topic of Chapter 10.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 8.1: The most common words</span>
<p>This program counts the words in a tongue twister and shows the top four:</p>
[[py]]
text = "How much wood would a woodchuck chuck, if a woodchuck could chuck wood?"
counts = {}
for word in text.lower().split():
    word = word.strip(",?")
    counts[word] = counts.get(word, 0) + 1

def count_of(word):
    return counts[word]

for word in sorted(counts, key=count_of, reverse=True)[:4]:
    print(f"{word:<12}{counts[word]}")
[[/py]]
<p>Without <code>strip(",?")</code>, <code>wood</code> and <code>wood?</code> would be two different words. In the same way, <code>lower()</code> makes sure that a capital letter at the start of a sentence does not create a new word. All four words appear twice, and <code>sorted</code> keeps equal items in their original order, so they come out as they appear in the text.</p></div>
<h3>Grouping</h3>
<p>Grouping looks almost the same, except that each value is now a list. When you meet a group for the first time, give it an empty list. Then append.</p>
[[py]]
words = ["bee", "ant", "bear", "cat", "ape"]
groups = {}
for word in words:
    first = word[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(word)
for letter in sorted(groups):
    print(letter, groups[letter])
[[/py]]
<p>There is a method that combines the test and the empty list. <code>groups.setdefault(first, [])</code> returns the list for that key and creates it first if necessary, so the body of the loop can shrink to <code>groups.setdefault(first, []).append(word)</code>. Use whichever you find easier to read.</p>
<h3>Dictionaries inside dictionaries</h3>
<p>One value is often not enough. A library wants to know the title of a book, the number of copies and perhaps the shelf. Then the value can be a small dictionary of its own:</p>
[[py]]
books = {
    "B1": {"title": "Dracula", "copies": 3},
    "B2": {"title": "Emma", "copies": 1},
}
print(books["B1"]["title"])
books["B2"]["copies"] -= 1
for code, book in books.items():
    status = "available" if book["copies"] > 0 else "all out"
    print(code, book["title"], "-", status)
[[/py]]
<p>Read <code>books["B1"]["title"]</code> from the left: <code>books["B1"]</code> is one book, and <code>["title"]</code> picks a fact about it. Why use a code as the key when the title is easier to remember? Because titles repeat. If two books called Emma shared one key, the second would simply replace the first.</p>
'''),
('Why finding a key is so fast', '''
<h3>Searching a list</h3>
<p>Think about how <code>in</code> works on a list. Python looks at the first item, then the second, and goes on until it finds a match or runs out of items. In a list of a million names that can mean a million comparisons. A dictionary with a million keys needs only a few on average, and with ten million keys it still needs only a few.</p>
<h3>The hash table</h3>
<p>The trick is to calculate where a key should be. Inside a dictionary there is a <strong>hash table</strong>, and you can picture it as a row of numbered boxes, usually called <strong>buckets</strong>. A <strong>hash function</strong> turns the key into a number, and that number chooses the bucket. When you ask for the key later, Python repeats the calculation and goes to the same bucket. The others are never opened.</p>
<figure class="nt-fig">[[akis]]Key / "plum" > Hash value / 446 > Bucket / 446 % 8 = 6 > Value / the pair stored there[[/akis]]<figcaption>Figure 8.1: Finding a key in a table with eight buckets.</figcaption></figure>
<p>Here is a very simple hash function. It adds up the Unicode numbers of the letters and takes the remainder after dividing by the number of buckets:</p>
[[py]]
def bucket(key):
    total = 0
    for letter in key:
        total += ord(letter)
    return total % 8

for fruit in ["apple", "pear", "plum", "fig"]:
    print(fruit, bucket(fruit))
[[/py]]
<p>The keys <code>plum</code> and <code>fig</code> land in the same bucket. This is called a <strong>collision</strong>. You cannot avoid it completely, since there are far more possible keys than buckets. So the table stores the key next to the value, and Python compares keys to pick the right pair. While each bucket holds only a few pairs, this takes hardly any time. The real table in Python deals with collisions in a different way and grows as it fills up, but the idea is the one you see here.</p>
<h3>Counting the comparisons</h3>
<p>Let us put a thousand ticket numbers in a list, put the same numbers in a simple table of buckets, and look for the last one in both:</p>
[[py]]
tickets = list(range(50000, 51000))
wanted = 50999

steps = 0
for ticket in tickets:
    steps += 1
    if ticket == wanted:
        break
print("List:", steps, "comparisons")

buckets = [[] for i in range(1024)]
for ticket in tickets:
    buckets[ticket % 1024].append(ticket)
steps = 0
for ticket in buckets[wanted % 1024]:
    steps += 1
    if ticket == wanted:
        break
print("Table:", steps, "comparison")
[[/py]]
<p>These numbers are ideal, because consecutive tickets spread out perfectly and every bucket holds one at most. If all of them fell into the same bucket, we would be back to searching a list. Good hash functions make that very unlikely.</p>
<p>Now you can also see why a list may not be a key. Its place in the table depends on its contents. Change the contents, and the calculation would lead to a different bucket while the pair stayed in the old one. Python calls the values that it can use as keys <strong>hashable</strong>, and this is what the message <code>unhashable type: 'list'</code> is about.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Expecting values to be fast as well. <code>"Lima" in capitals.values()</code> checks the values one by one. If you often need to go from the city to the country, build the reverse dictionary once: <code>{city: country for country, city in capitals.items()}</code>.</p></div>
'''),
('Sets', '''
<h3>Making a set</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 8.2</span>
<p>A <strong>set</strong> is a collection without order in which no value appears more than once. In Python the type is called <code>set</code>.</p></div>
<p>You can write the values in curly brackets, or pass a list, a tuple or a string to <code>set()</code>. Duplicates disappear by themselves:</p>
[[py]]
rolls = [6, 2, 6, 5, 2, 6]
seen = set(rolls)
print(len(rolls), len(seen))
print(sorted(seen))
print(sorted(set("banana")))
print(sorted({len(w) for w in ["tea", "jam", "milk"]}))
[[/py]]
<p>The last line contains a <strong>set comprehension</strong>. It looks like a dictionary comprehension, but there is a single expression where the dictionary version has a pair with a colon.</p>
<p>Do not rely on the order in which a set is printed. For a set of strings it can even be different each time you run the same program. When order matters, use <code>sorted</code>, which gives you a list. And because nothing in a set is “first”, there is no <code>seen[0]</code>.</p>
<h3>Adding, removing and testing</h3>
[[py]]
guests = {"Emma", "Tom"}
guests.add("Alice")
guests.add("Tom")
print(len(guests))
guests.discard("Ben")
guests.remove("Tom")
print("Tom" in guests, "Alice" in guests)
[[/py]]
<p>Tom was already on the list, so adding him again changed nothing. Ben was never invited, and <code>discard</code> does not mind; <code>remove</code> would have raised a <code>KeyError</code>. Sets use a hash table, as dictionaries do. That makes <code>in</code> fast, and it also means that the members have to be hashable. You cannot put a list or another set into a set. There is a type called <code>frozenset</code>, a set that never changes, for the rare case when you need a set of sets.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Writing <code>{}</code> for an empty set. Dictionaries got that notation first, so <code>{}</code> is an empty dictionary, and calling <code>add</code> on it gives an <code>AttributeError</code>. The message means that a value of this type has no such method. Write <code>set()</code>.</p></div>
'''),
('Set operations and choosing a structure', '''
<h3>Union, intersection and difference</h3>
<p>Two school clubs have some members in common. With sets, questions about the two groups take one operator each:</p>
[[py]]
chess = {"Emma", "Tom", "Alice"}
choir = {"Tom", "Ben"}
print(sorted(chess | choir))
print(sorted(chess & choir))
print(sorted(chess - choir))
print(sorted(chess ^ choir))
print({"Tom"} <= chess)
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 8.1: Set operations.</caption>
<thead><tr><th scope="col">Operation</th><th scope="col">Operator</th><th scope="col">What you get</th></tr></thead><tbody>
<tr><th scope="row">Union</th><td><code>a | b</code></td><td>Everything in either set, or in both</td></tr>
<tr><th scope="row">Intersection</th><td><code>a &amp; b</code></td><td>What both sets contain</td></tr>
<tr><th scope="row">Difference</th><td><code>a - b</code></td><td>What is in <code>a</code> but not in <code>b</code></td></tr>
<tr><th scope="row">Symmetric difference</th><td><code>a ^ b</code></td><td>What is in exactly one of them</td></tr>
<tr><th scope="row">Subset</th><td><code>a &lt;= b</code></td><td><code>True</code> if everything in <code>a</code> is also in <code>b</code></td></tr>
</tbody></table></div>
<p>The first four operations create a new set and leave the originals alone. The subset test answers <code>True</code> or <code>False</code>. You may swap the two sets in a union, an intersection or a symmetric difference and get the same answer. You may not do so in a difference: <code>chess - choir</code> gives the people who only play chess, while <code>choir - chess</code> gives those who only sing.</p>
<h3>Which structure should you use?</h3>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 8.2: The four basic collections.</caption>
<thead><tr><th scope="col">Structure</th><th scope="col">Order</th><th scope="col">Can it change?</th><th scope="col">Good for</th></tr></thead><tbody>
<tr><th scope="row">List</th><td>Yes</td><td>Yes</td><td>A sequence, possibly with repeats</td></tr>
<tr><th scope="row">Tuple</th><td>Yes</td><td>No</td><td>A few values that belong together, such as a point</td></tr>
<tr><th scope="row">Dictionary</th><td>As added</td><td>Yes</td><td>Anything you look up by name or number</td></tr>
<tr><th scope="row">Set</th><td>No</td><td>Yes</td><td>Removing repeats, membership tests, comparing groups</td></tr>
</tbody></table></div>
<p>To choose, ask how the program will reach the data. If it always goes from beginning to end, a list is fine. If it starts from a name or a number and wants what belongs to it, use a dictionary. And if the only question is whether something is there, a set is enough.</p>
'''),
('Putting it together', '''
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 8.2: Which recipes can we cook?</span>
<p>The ingredients of each recipe form a set, and so does the content of the fridge. A recipe is possible when its ingredients are a subset of what we have. If they are not, the difference is a shopping list:</p>
[[py]]
fridge = {"eggs", "milk", "flour", "butter"}
recipes = {
    "pancakes": {"eggs", "milk", "flour"},
    "omelette": {"eggs", "cheese"},
    "pizza": {"flour", "cheese", "tomatoes"},
}
shopping = set()
for name, needed in recipes.items():
    if needed <= fridge:
        print(name, "- ready to cook")
    else:
        missing = needed - fridge
        print(name, "- missing:", ", ".join(sorted(missing)))
        shopping = shopping | missing
print("Buy:", ", ".join(sorted(shopping)))
[[/py]]
<p>Two recipes need cheese, yet it is on the final list only once, because a union has no duplicates. Try to imagine the same program with lists. You would need a loop inside a loop to find what is missing and another test to avoid writing cheese twice.</p></div>
<p>The next program is one that you may want to use after a holiday with friends. Everybody has paid for something, and now the costs should be shared equally. The payments are a list of tuples, because each one has a name and an amount and the same person can appear more than once.</p>
[[py]]
paid = [("Emma", 30), ("Tom", 12), ("Emma", 6), ("Alice", 12)]
totals = {}
for name, amount in paid:
    totals[name] = totals.get(name, 0) + amount

share = sum(totals.values()) / len(totals)
print(f"Each pays {share:.2f} euros")
for name, total in totals.items():
    if total > share:
        print(f"{name} gets back {total - share:.2f}")
    elif total < share:
        print(f"{name} still owes {share - total:.2f}")
[[/py]]
<p>The first loop is the counting pattern with a small change: it adds the amount where we used to add 1. Once the totals are in a dictionary, the rest is simple arithmetic. A friend who has paid nothing is not in the dictionary at all, however, and would not be counted in <code>len(totals)</code>. One way to include everybody is to start with <code>("Ben", 0)</code> in the list.</p>
'''),
('Summary', '''
<ul>
<li>A dictionary stores pairs of keys and values. For a missing key, square brackets raise a <code>KeyError</code>, and <code>get</code> returns <code>None</code> or a value you choose.</li>
<li>Assigning to a key adds it or replaces its value. <code>del</code> and <code>pop</code> take a pair out.</li>
<li>A loop gives you the keys, and <code>items()</code> gives you keys and values, in the order they were added.</li>
<li>The line <code>d[x] = d.get(x, 0) + 1</code> counts things. To group them, store a list under each key.</li>
<li>Dictionaries and sets use a hash table. Python calculates where a key belongs, so the average lookup time does not grow with the number of items.</li>
<li>A set keeps each value once and has no order. Four operators give you the union, intersection, difference and symmetric difference.</li>
<li>Keys and set members have to be hashable, which rules out lists, dictionaries and ordinary sets.</li>
</ul>
'''),
]
DENE = [
('<p>What does this program print?</p>[[py yalniz]]\nd = {"x": 10, "y": 20}\nd["y"] = 1\nd["z"] = d["x"] + d["y"]\nprint(len(d), d["z"], 10 in d)\n[[/py]]',
 '<p>It prints <code>3 11 False</code>. The second line does not add a pair; it changes the value of <code>"y"</code> to 1. The number 10 is a value, and <code>in</code> checks only the keys.</p>'),
('<p>A class voted for a trip: <code>["zoo", "beach", "zoo", "museum", "zoo"]</code>. How would you find the winner and its number of votes?</p>',
 '[[py]]\nvotes = ["zoo", "beach", "zoo", "museum", "zoo"]\ncounts = {}\nfor vote in votes:\n    counts[vote] = counts.get(vote, 0) + 1\nwinner = max(counts, key=counts.get)\nprint(winner, counts[winner])\n[[/py]]<p><code>max</code> chooses among the keys, and <code>key=counts.get</code> tells it to compare their counts. If two places had the same number of votes, you would get the one that was added first.</p>'),
('<p>Two strings are anagrams if they use the same letters the same number of times. Is <code>set(a) == set(b)</code> a correct test?</p>',
 '[[py]]\na, b = "listen", "silent"\nprint(set(a) == set(b))\na, b = "too", "to"\nprint(set(a) == set(b))\nprint(sorted(a) == sorted(b))\n[[/py]]<p>No. A set forgets how often each letter occurs, so <code>too</code> and <code>to</code> look the same. Comparing the sorted letters works, and so does comparing two dictionaries of counts.</p>'),
('<p>A program keeps 50,000 user names in a list and checks every new name with <code>in</code>. It has become slow. What is the smallest change that helps?</p>',
 '<p>Turn the list into a set once, with <code>taken = set(names)</code>, and test against <code>taken</code>. In the list, a name that is free costs 50,000 comparisons, because Python has to look at all of them. In the set it takes a few on average. New names then go in with <code>taken.add(name)</code>.</p>'),
('<p>What can go wrong if you swap keys and values with <code>{v: k for k, v in d.items()}</code>?</p>',
 '<p>If two keys have the same value, that value becomes a single key, and only the last pair survives. The others are lost without a message. A list as a value would cause a <code>TypeError</code>, because a list cannot be a key. When values repeat, use the grouping pattern and collect a list of keys for each value.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Data Structures”, <a href="https://docs.python.org/3/tutorial/datastructures.html">docs.python.org/3/tutorial/datastructures.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, “Built-in Types”, <a href="https://docs.python.org/3/library/stdtypes.html">docs.python.org/3/library/stdtypes.html</a>: the methods of <code>dict</code> and <code>set</code>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

A, G, S, H, K, Y = 'Keys and values', 'Walking through', 'Counting and grouping', 'Fast lookup', 'Sets', 'Choosing a structure'
SORULAR = [
dict(tur='mc', konu=A, ad='A Missing Key', soru='<p class="dsq-q">After <code>d = {"x": 1}</code>, which expression raises an error?</p>',
     sik=['<code>d.get("y")</code>', '<code>"y" in d</code>', '<code>d.get("y", 0)</code>', '<code>d["y"]</code>'], dogru=3,
     neden='Square brackets raise a <code>KeyError</code> when the key is missing. The others give <code>None</code>, <code>False</code> and 0.'),
dict(tur='kod', konu=A, ad='Add or Replace?', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nages = {"Tom": 19, "Emma": 21}\nages["Tom"] = 20\nages["Ben"] = 18\nages["Emma"] += 1\nprint(ages.pop("Ben"))\nprint(ages)\n[[/py]]',
     cevap='<pre>18\n{\'Tom\': 20, \'Emma\': 22}</pre><ul><li>Tom is already there, so only his age changes.</li><li>Ben is added and then taken out again by <code>pop</code>, which returns 18.</li></ul>'),
dict(tur='klasik', konu=A, ad='Lists as Keys', soru='<p class="dsq-q">You want to store the names of places by their coordinates. Why does Python accept <code>(52, 13)</code> as a key but refuse <code>[52, 13]</code>?</p>',
     cevap='<p>Python calculates the place of a key in the table from what the key contains. A list can change later, and then the calculation would lead to the wrong place. So lists are not hashable, and using one as a key is a <code>TypeError</code>.</p><p>A tuple cannot change, and neither can the two numbers in it. Its place never changes.</p>'),
dict(tur='mc', konu=G, ad='What the Loop Gives You', soru='<p class="dsq-q">Which values does <code>x</code> take in the loop <code>for x in {"a": 1, "b": 2}:</code>?</p>',
     sik=['<code>("a", 1)</code> and <code>("b", 2)</code>', '<code>"a"</code> and <code>"b"</code>', '<code>1</code> and <code>2</code>', '<code>0</code> and <code>1</code>'], dogru=1,
     neden='A loop over the dictionary itself gives the keys. Use <code>values()</code> for the values and <code>items()</code> for the pairs.'),
dict(tur='kod', konu=G, ad='Clearing Finished Tasks', soru='<p class="dsq-q">This program should remove the tasks that are done. Why does it stop with an error, and what would you write instead?</p>[[py hata]]\ntasks = {"iron": "done", "shop": "open", "cook": "done"}\nfor name in tasks:\n    if tasks[name] == "done":\n        del tasks[name]\nprint(tasks)\n[[/py]]',
     cevap='<p>You may not add or delete keys while a loop is walking through the dictionary. Python notices the new size.</p><p>Build a new dictionary with the pairs you want to keep:</p><pre>tasks = {n: s for n, s in tasks.items() if s != "done"}</pre><p>This leaves <code>{\'shop\': \'open\'}</code>.</p>'),
dict(tur='klasik', konu=S, ad='Who Scored?', yan=True, soru='<p class="dsq-q">A list holds the name of the scorer of each goal. Write a function <code>goals</code> that returns a dictionary with the number of goals for each player. Then use it to print a line for every member of the team, with 0 for those who have not scored.</p>',
     cevap='[[py]]\ndef goals(scorers):\n    tally = {}\n    for name in scorers:\n        tally[name] = tally.get(name, 0) + 1\n    return tally\n\nteam = ["Alice", "Ben", "Emma", "Tom"]\nresult = goals(["Emma", "Tom", "Emma"])\nfor name in team:\n    print(name, result.get(name, 0))\n[[/py]]<p>Alice and Ben are not in the dictionary, because they never appear in the list. <code>get</code> gives 0 for them, while square brackets would raise a <code>KeyError</code>.</p>'),
dict(tur='kod', konu=S, ad='Grouping Numbers', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ng = {}\nfor n in [7, 10, 4, 13]:\n    r = n % 3\n    g.setdefault(r, []).append(n)\nprint(g[1])\nprint(len(g))\n[[/py]]',
     cevap='<pre>[7, 10, 4, 13]\n1</pre><p>The key is the remainder after dividing by 3. All four numbers leave 1, so there is a single group, and it holds everything in the original order.</p>'),
dict(tur='klasik', konu=S, ad='Who Lives Where?', soru='<p class="dsq-q">A dictionary gives the home town of each person. Write a function <code>by_town</code> that turns it around: the towns become the keys, and each value is the list of people who live there.</p>',
     cevap='[[py]]\ndef by_town(homes):\n    towns = {}\n    for name, town in homes.items():\n        towns.setdefault(town, []).append(name)\n    return towns\n\nprint(by_town({"Emma": "Cork", "Tom": "Galway", "Alice": "Cork"}))\n[[/py]]<p>Several people can live in the same town, so one name per town is not enough. Each town needs a list, and that makes this a grouping problem.</p>'),
dict(tur='kod', konu=S, ad='Hotel Rooms', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nrooms = {\n    "101": {"beds": 2, "guests": 1},\n    "102": {"beds": 1, "guests": 0},\n}\nrooms["101"]["guests"] += 1\nrooms["102"]["tv"] = True\nprint(rooms["101"]["guests"])\nprint(len(rooms), len(rooms["102"]))\n[[/py]]',
     cevap='<pre>2\n2 3</pre><ul><li>The first pair of brackets chooses the room, the second one chooses a fact about it.</li><li>The TV is a new key inside room 102. That room now has three pairs, but there are still two rooms.</li></ul>'),
dict(tur='mc', konu=H, ad='Growing Dictionaries', soru='<p class="dsq-q">A dictionary grows from 1,000 pairs to 100,000. What happens to the average time to look up a key?</p>',
     sik=['It is about a hundred times longer', 'It grows with the square of the size', 'It stays more or less the same', 'It gets longer for the newest keys'], dogru=2,
     neden='Python calculates where the key belongs and does not go through the pairs. The time that grows with the size is the time to search a list.'),
dict(tur='klasik', konu=H, ad='Collisions', soru='<p class="dsq-q">What is a collision in a hash table, and how does Python still find the right value?</p>',
     cevap='<p>A collision happens when two different keys lead to the same place in the table. A hash function that just adds up character codes, for example, gives <code>"stop"</code> and <code>"pots"</code> the same number.</p><p>The table stores the keys as well as the values. Python compares the key you asked for with the keys it finds, and returns the value whose key is equal.</p>'),
dict(tur='mc', konu=K, ad='Set Difference', soru='<p class="dsq-q">What is <code>a - b</code> if <code>a = {1, 2, 3}</code> and <code>b = {3, 4}</code>?</p>',
     sik=['<code>{1, 2}</code>', '<code>{3}</code>', '<code>{1, 2, 4}</code>', '<code>{4}</code>'], dogru=0,
     neden='The difference keeps what is in <code>a</code> but not in <code>b</code>. <code>{3}</code> is the intersection, <code>{1, 2, 4}</code> the symmetric difference, and <code>{4}</code> is <code>b - a</code>.'),
dict(tur='iz', konu=K, ad='Finding Repeats', soru='<p class="dsq-q">What do <code>seen</code> and <code>repeats</code> contain after each step?</p>',
     kod='[[iz]]\nseen = set()  #: An empty set.\nrepeats = []\nfor n in [8, 1, 8]:  #: Take the next number.\n    if n in seen:  #: Have we met it before?\n        repeats.append(n)  #: Yes, so it goes on the list.\n    seen.add(n)  #: Adding a value that is already there changes nothing.\nprint(repeats)  #: Only 8 came twice.\n[[/iz]]'),
dict(tur='kod', konu=K, ad='An Empty Set?', soru='<p class="dsq-q">Why does this program fail, and how would you repair it?</p>[[py hata]]\nletters = {}\nfor c in "noon":\n    letters.add(c)\n[[/py]]',
     cevap='<p><code>{}</code> is an empty dictionary, and dictionaries have no <code>add</code> method. Change the first line:</p><pre>letters = set()</pre><p>The set then ends up with two letters, <code>n</code> and <code>o</code>.</p>'),
dict(tur='klasik', konu=Y, ad='Choosing a Structure', soru='<p class="dsq-q">Which structure fits each of these: the songs in a playlist, the phone numbers of your friends, the countries you have visited, the width and height of a picture?</p>',
     cevap='<ul><li>Playlist: a <strong>list</strong>. The order matters and a song may appear twice.</li><li>Phone numbers: a <strong>dictionary</strong> from name to number.</li><li>Countries visited: a <strong>set</strong>. Going twice does not make it two countries.</li><li>Width and height: a <strong>tuple</strong>, two values that belong together.</li></ul>'),
]
