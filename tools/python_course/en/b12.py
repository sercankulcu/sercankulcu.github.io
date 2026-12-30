OZET = {
    'sunum': 'Slides for Chapter 12 of Programming with Python: recursion and the call stack, linear and binary search, simple sorting methods and how running time grows.',
    'not': 'Lecture notes for Chapter 12 of Programming with Python: recursive functions, the call stack, searching and sorting, counting steps and big O notation.',
    'soru': 'Study questions for Chapter 12 of Programming with Python: base cases, binary search, selection sort and counting steps, each with a full answer.',
}
KONULAR = ['Recursion', 'The call stack', 'Searching', 'Sorting', 'Running time']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Recursion</strong><p>Write a function that calls itself, choose its base case and follow the call stack.</p></div>
  <div class="ds-deck__card"><strong>Searching</strong><p>Write linear and binary search and compare how many steps they take.</p></div>
  <div class="ds-deck__card"><strong>Sorting</strong><p>Explain how selection sort, insertion sort and merge sort work.</p></div>
  <div class="ds-deck__card"><strong>Running time</strong><p>Say how the number of steps grows when the input gets larger.</p></div>
</div>'''),
('Recursion', 'A Function That Calls Itself', '', '''
[[py]]
def total(numbers):
    if numbers == []:                          # base case
        return 0
    return numbers[0] + total(numbers[1:])     # recursive case

print(total([4, 7, 2]))
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>recursive</strong> function solves a problem by calling itself on a smaller one.</li>
  <li>Here the total is the first number plus the total of the rest.</li>
  <li>The <strong>base case</strong> gives an answer without another call. It ends the chain.</li>
  <li>Every call must move towards the base case. This list loses one item each time.</li>
  <li>If the base case is never reached, you get a <code>RecursionError</code>.</li>
</ul>'''),
('The call stack', 'Calls Pile Up, Then Finish', 'Step by step', '''
[[iz]]
def total(numbers):  #: The function is defined but not yet called.
    if numbers == []:  #: Is there anything left to add?
        return 0  #: Base case: the answer is 0, and no new call is made.
    rest = total(numbers[1:])  #: This call waits while a new one goes on the stack.
    return numbers[0] + rest  #: The answer for the rest has arrived, so we can add.

answer = total([4, 7, 2])  #: The first call starts.
print(answer)  #: Only the main program is left on the stack.
[[/iz]]'''),
('The call stack', 'On the Way Down and on the Way Up', '', '''
[[py]]
def dive(depth):
    if depth == 0:
        return               # no value, just stop
    print("down", depth)
    dive(depth - 1)
    print("up", depth)

dive(3)
[[/py]]
<ul style="margin-top:12px">
  <li>For each unfinished call, Python keeps the local variables and the place to return to. This pile is the <strong>call stack</strong>.</li>
  <li>The last call to start is the first to finish, so the <code>up</code> lines come in reverse order.</li>
</ul>'''),
('Recursion', 'Data Inside Data', '', '''
[[py]]
def weigh(box):
    kilos = 0
    for item in box:
        if isinstance(item, list):
            kilos += weigh(item)      # a box inside the box
        else:
            kilos += item             # a single thing
    return kilos

parcel = [2, [3, 4], [1, [5]]]
print(weigh(parcel), "kg")
[[/py]]
<ul style="margin-top:12px">
  <li>A box in a box is still a box, so the same function can weigh it.</li>
  <li>You do not know how deep the boxes go. That makes a plain loop awkward here.</li>
  <li>For a flat job, such as adding up one list, use a loop or <code>sum</code>.</li>
</ul>'''),
('Recursion', 'Doing the Same Work Again', '', '''
[[py]]
calls = []

def fib(n):
    calls.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

for n in [5, 10, 20]:
    calls.clear()
    print(n, fib(n), len(calls))
[[/py]]
<ul style="margin-top:12px">
  <li>The last column counts the calls. <code>fib(20)</code> needs 21,891 of them.</li>
  <li>Most of this work is repeated: <code>fib(5)</code> works out <code>fib(2)</code> three times.</li>
  <li>If you keep the answers in a dictionary, each value is worked out only once.</li>
</ul>'''),
('Recursion', 'Keeping the Answers', '', '''
[[py]]
from functools import cache

calls = []

@cache
def fib(n):
    calls.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(50), len(calls))
[[/py]]
<ul style="margin-top:12px">
  <li>The decorator <code>@cache</code> stores each answer and returns it when the same argument comes again. This is called <strong>memoisation</strong>.</li>
  <li>Now 51 calls are enough. Without it, <code>fib(50)</code> would need about 40 billion.</li>
  <li>Use it only if the same argument always gives the same answer.</li>
</ul>'''),
('Searching', 'Linear Search', '', '''
[[py]]
def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

names = ["Tom", "Emma", "Noah", "Alice"]
print(linear_search(names, "Noah"))
print(linear_search(names, "Zoe"))
[[/py]]
<ul style="margin-top:12px">
  <li>Start at the beginning and look at each item in turn. The order of the list does not matter.</li>
  <li>If the target is missing, you look at all <code>n</code> items.</li>
  <li>For a list, <code>in</code> and <code>index</code> work this way too.</li>
</ul>'''),
('Searching', 'Binary Search', '', '''
[[py]]
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

print(binary_search(["Alice", "Ben", "Emma", "Noah", "Tom"], "Noah"))
[[/py]]
<ul style="margin-top:10px">
  <li>The list must be <strong>sorted</strong>.</li>
  <li>Look at the middle item, then throw away the half that cannot contain the target.</li>
</ul>'''),
('Searching', 'Watching the Range Shrink', '', '''
<p>Looking for Harry in <code>[Alice, Ben, Clara, Emma, Grace, Harry, Lucy, Noah, Tom]</code>:</p>
<table class="ds-deck__table">
  <thead><tr><th>Step</th><th>low</th><th>high</th><th>mid</th><th>Name</th><th>What we learn</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>0</td><td>8</td><td>4</td><td>Grace</td><td>Harry comes later, keep the right</td></tr>
    <tr><td>2</td><td>5</td><td>8</td><td>6</td><td>Lucy</td><td>Harry comes earlier, keep the left</td></tr>
    <tr><td>3</td><td>5</td><td>5</td><td>5</td><td>Harry</td><td>found at index 5</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>With nine names you never need more than four steps.</li>
  <li>If the list doubles in length, the worst case grows by a single step.</li>
  <li>A million names take at most 20 steps. Linear search may need a million.</li>
</ul>'''),
('Sorting', 'Selection Sort', '', '''
[[py]]
def selection_sort(a):
    for i in range(len(a) - 1):
        smallest = i
        for j in range(i + 1, len(a)):
            if a[j] < a[smallest]:
                smallest = j
        a[i], a[smallest] = a[smallest], a[i]
        print(a)

selection_sort([64, 25, 12, 22, 11])
[[/py]]
<ul style="margin-top:10px">
  <li>Find the smallest item that is left and swap it into the next place.</li>
  <li>It always makes n(n − 1) / 2 comparisons, even if the list is already sorted.</li>
</ul>'''),
('Sorting', 'Insertion Sort', '', '''
[[py]]
def insertion_sort(a):
    for i in range(1, len(a)):
        value = a[i]
        j = i
        while j > 0 and a[j - 1] > value:
            a[j] = a[j - 1]          # move the larger item right
            j -= 1
        a[j] = value
        print(a)

insertion_sort([25, 64, 12, 22, 11])
[[/py]]
<ul style="margin-top:10px">
  <li>Take the next item and slide it into its place in the sorted part on the left.</li>
  <li>When the list is almost sorted, there is very little to do.</li>
</ul>'''),
('Sorting', 'Merge Sort', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Stage</th><th>Lists</th></tr></thead>
  <tbody>
    <tr><td>Start</td><td><code>[25, 64, 22, 11]</code></td></tr>
    <tr><td>Split</td><td><code>[25, 64]</code> &nbsp; <code>[22, 11]</code></td></tr>
    <tr><td>Split</td><td><code>[25]</code> &nbsp; <code>[64]</code> &nbsp; <code>[22]</code> &nbsp; <code>[11]</code></td></tr>
    <tr><td>Merge</td><td><code>[25, 64]</code> &nbsp; <code>[11, 22]</code></td></tr>
    <tr><td>Merge</td><td><code>[11, 22, 25, 64]</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>Split the list in two, sort each half with the same function, and merge the results.</li>
  <li>A list with one item is already sorted. That is the base case.</li>
  <li>On long lists it takes far fewer steps than the two simple methods.</li>
  <li>In real programs call <code>sorted</code> or <code>list.sort</code>. They also work by merging sorted pieces.</li>
</ul>'''),
('Running time', 'Count Steps, Not Seconds', '', '''
[[py]]
def halving(n):
    steps = 0
    while n > 0:
        n //= 2
        steps += 1
    return steps

def nested(n):
    steps = 0
    for i in range(n):
        for j in range(i + 1, n):
            steps += 1
    return steps

for n in [10, 100, 1000]:
    print(n, halving(n), nested(n))
[[/py]]
<p style="margin-top:8px">Seconds depend on the computer. The number of steps does not.</p>'''),
('Running time', 'How Things Grow', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Growth</th><th>Example</th><th class="num">n = 10</th><th class="num">n = 1000</th><th>If n doubles</th></tr></thead>
  <tbody>
    <tr><td>O(1)</td><td>reading <code>items[i]</code></td><td class="num">1</td><td class="num">1</td><td>no change</td></tr>
    <tr><td>O(log n)</td><td>binary search</td><td class="num">4</td><td class="num">10</td><td>one more step</td></tr>
    <tr><td>O(n)</td><td>linear search</td><td class="num">10</td><td class="num">1000</td><td>twice as many</td></tr>
    <tr><td>O(n log n)</td><td>merge sort</td><td class="num">33</td><td class="num">9966</td><td>a little over twice</td></tr>
    <tr><td>O(n²)</td><td>selection sort</td><td class="num">100</td><td class="num">1,000,000</td><td>four times as many</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li><strong>Big O notation</strong> names the kind of growth. We leave out constant factors and smaller terms.</li>
  <li>log n tells you how often n can be halved: about 10 times for 1000.</li>
  <li>So n(n − 1) / 2 comparisons count as O(n²).</li>
</ul>'''),
('Running time', 'What Python Operations Cost', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Operation</th><th>Growth</th><th>Why</th></tr></thead>
  <tbody>
    <tr><td><code>items[i]</code></td><td>O(1)</td><td>Python can work out where the item is.</td></tr>
    <tr><td><code>items.append(x)</code></td><td>O(1) on average</td><td>Nothing else has to move.</td></tr>
    <tr><td><code>items.insert(0, x)</code></td><td>O(n)</td><td>Every item moves one place.</td></tr>
    <tr><td><code>x in items</code></td><td>O(n)</td><td>A list is searched from the start.</td></tr>
    <tr><td><code>x in some_set</code></td><td>O(1) on average</td><td>The hash value shows where to look.</td></tr>
    <tr><td><code>sorted(items)</code></td><td>O(n log n)</td><td>Sorted pieces are merged.</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">If you write <code>x in items</code> inside a loop, you have a second loop that you cannot see. For many lookups, turn the list into a set first.</div>'''),
('Searching', 'Putting It Together: A Phone Book', '', '''
[[py girdi="Harry Zoe"]]
from bisect import bisect_left

names = ["Alice", "Ben", "Emma", "Harry", "Noah", "Tom"]
phones = ["0101", "0177", "0142", "0135", "0119", "0160"]

for name in input("Names: ").split():
    i = bisect_left(names, name)
    if i < len(names) and names[i] == name:
        print(name, phones[i])
    else:
        print(name, "is not in the book")
[[/py]]
<ul style="margin-top:10px">
  <li>The module <code>bisect</code> has binary search ready for you.</li>
  <li><code>bisect_left</code> gives the first place where the value would fit in a sorted list.</li>
</ul>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>A recursive function calls itself on a smaller problem until it reaches the base case.</li>
  <li>Unfinished calls wait on the call stack. The last one to start finishes first.</li>
  <li>Linear search works on any list. Binary search needs a sorted one and takes far fewer steps.</li>
  <li>Selection and insertion sort are O(n²) in the worst case; merge sort is O(n log n).</li>
  <li>To compare algorithms, ask how the number of steps grows.</li>
</ul>
<div class="ds-deck__callout">In your own programs you will mostly use <code>sorted</code>, <code>in</code> and <code>bisect</code>. Knowing what happens inside helps you to pick the right one.</div>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>Sorting Techniques</em>, docs.python.org/3/howto/sorting.html.</li>
  <li>Python Software Foundation, <em>bisect</em>, docs.python.org/3/library/bisect.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Two programs can give the same answer and still be very different: one finishes at once, the other keeps you waiting until tomorrow. This chapter is about seeing that difference before you run them. We start with recursion, a way of solving a problem by solving a smaller copy of it. Then we search and sort lists in several ways and count what each method does. We never use a stopwatch, only step counts, so you will get the same numbers as we do here.'
CIKTILAR = [
    ('Recursion', 'Write functions with a base case and a recursive case, and follow their calls on the stack.'),
    ('Searching', 'Write linear and binary search, and explain why binary search needs a sorted list.'),
    ('Sorting', 'Write selection sort and insertion sort, and explain the idea behind merge sort.'),
    ('Running time', 'Count the steps of an algorithm and describe their growth in big O notation.'),
]
NOT = [
('Recursive functions', '''
<h3>A smaller copy of the same problem</h3>
<p>A function may call any other function, and nothing forbids it to call itself. This is useful when a problem contains a smaller version of itself. Think of adding up a list of numbers. If somebody told you the total of everything after the first number, you would only need to add the first one.</p>
[[py]]
def total(numbers):
    if numbers == []:
        return 0
    return numbers[0] + total(numbers[1:])

print(total([4, 7, 2]))
print(total([]))
[[/py]]
<p>The slice <code>numbers[1:]</code> is the list without its first item, so each call gets a shorter list. In the end the list is empty, and the total of an empty list is simply 0.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 12.1</span>
<p>A function is <strong>recursive</strong> if it calls itself, directly or through another function. The <strong>base case</strong> is an input it can answer without a further call. In the <strong>recursive case</strong> it calls itself on something smaller.</p></div>
<p>To write one, ask yourself two questions. For which input do I know the answer at once? And if I had the answer for a slightly smaller input, how would I finish the job? Here is the same recipe for factorials, where 5! means 5 × 4 × 3 × 2 × 1, or 5 × 4!:</p>
[[py]]
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
print(factorial(20))
[[/py]]
<p>It helps to trust the inner call. When you check this function, do not follow all the calls in your head. Assume that <code>factorial(n - 1)</code> is right, and check only that multiplying by <code>n</code> gives <code>n!</code>.</p>
<h3>Never reaching the base case</h3>
<p>What if the chain of calls has no end? Python allows only a limited number of calls inside one another. Beyond that it gives up with a <code>RecursionError</code>:</p>
[[py]]
def countdown(n):
    if n == 0:
        return "Lift-off!"
    return countdown(n - 1)

print(countdown(10))
try:
    print(countdown(2.5))
except RecursionError as error:
    print("Error:", error)
[[/py]]
<p>There is a base case, but this call jumps over it. The values run 2.5, 1.5, 0.5, −0.5 and never hit zero. Testing <code>n &lt;= 0</code> would be safer.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Forgetting <code>return</code> in front of the recursive call:</p>
[[py]]
def first_digit(n):
    if n < 10:
        return n
    first_digit(n // 10)

print(first_digit(7), first_digit(7384))
[[/py]]
<p>For 7384 the innermost call does find 7, and hands it back to the call that made it, which throws it away. A function that ends without <code>return</code> gives back <code>None</code>. The last line should be <code>return first_digit(n // 10)</code>. You can also write <code>return</code> with nothing after it. The function then stops at once and gives back <code>None</code>, which is all you need when there is no answer to pass on.</p></div>
'''),
('The call stack', '''
<p>When a function calls another, it has to wait for the answer. Meanwhile Python must remember its local variables and the place where it stopped. It keeps one record for each waiting call and puts them on top of each other, like plates. This is the <strong>call stack</strong>. A new call goes on top, and when it finishes, its record is taken off again.</p>
<p>We can make the stack visible by printing a line when a call begins and another when it ends, and moving each level a little to the right:</p>
[[py]]
def total(numbers, indent=""):
    print(indent + f"total({numbers}) starts")
    if numbers == []:
        answer = 0
    else:
        answer = numbers[0] + total(numbers[1:], indent + "  ")
    print(indent + f"total({numbers}) = {answer}")
    return answer

total([4, 7, 2])
[[/py]]
<p>During the first four lines nothing is added at all. The calls just pile up. Only when the empty list returns 0 can the call that was waiting for it finish, and then the one before that. All the adding happens on the way back.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 12.1: The stack during <code>total([4, 7, 2])</code>. The newest call is on the right.</caption>
<thead><tr><th scope="col">What happens</th><th scope="col">Waiting or running</th><th scope="col">Answer passed back</th></tr></thead><tbody>
<tr><th scope="row">The first call starts</th><td>[4, 7, 2]</td><td></td></tr>
<tr><th scope="row">The calls pile up</th><td>[4, 7, 2] · [7, 2] · [2] · []</td><td></td></tr>
<tr><th scope="row">The base case ends</th><td>[4, 7, 2] · [7, 2] · [2]</td><td>0</td></tr>
<tr><th scope="row">[2] ends</th><td>[4, 7, 2] · [7, 2]</td><td>2 + 0 = 2</td></tr>
<tr><th scope="row">[7, 2] ends</th><td>[4, 7, 2]</td><td>7 + 2 = 9</td></tr>
<tr><th scope="row">[4, 7, 2] ends</th><td>empty</td><td>4 + 9 = 13</td></tr>
</tbody></table></div>
<p>At the deepest point there are four variables called <code>numbers</code>, one in each record, and they do not disturb each other. This is just the rule about local names from Chapter 5, applied four times.</p>
<p>All these records take memory, which is why there is a limit. In CPython it is normally 1000, and <code>sys.getrecursionlimit()</code> tells you the current value. So our <code>total</code> would fail on a list of 5000 numbers, where an ordinary loop has no trouble.</p>
'''),
('Where recursion helps', '''
<h3>Nested data</h3>
<p>Imagine a parcel that contains some objects and some smaller boxes, and those boxes contain objects and boxes again. We write an object as its weight and a box as a list. How heavy is the parcel?</p>
[[py]]
def weigh(box):
    kilos = 0
    for item in box:
        if isinstance(item, list):
            kilos += weigh(item)
        else:
            kilos += item
    return kilos

parcel = [2, [3, 4], [1, [5]]]
print(weigh(parcel), "kg")
[[/py]]
<p>One loop inside another would handle boxes inside the parcel, a third loop would handle boxes inside those, and you could never be sure you had enough. With recursion the depth does not matter. The base case is hidden here: in a box without boxes, no further call is made. Folders on a disk, comments with replies, and the tags of a web page have the same shape.</p>
<h3>When recursion repeats itself</h3>
<p>In the Fibonacci sequence, 0, 1, 1, 2, 3, 5, 8 and so on, each number is the sum of the two before it. The definition turns into code almost word for word. We record every call in a list so that we can count them:</p>
[[py]]
calls = []

def fib(n):
    calls.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(5), len(calls), calls.count(2))
for n in [10, 15, 20]:
    calls.clear()
    print(n, fib(n), len(calls))
[[/py]]
<p>Even <code>fib(5)</code> makes 15 calls and works out <code>fib(2)</code> three separate times. Add 5 to <code>n</code>, and the number of calls grows about eleven times. At that rate <code>fib(50)</code> would need some 40 billion calls.</p>
<p>The remedy is to write down each answer the first time we find it:</p>
[[py]]
known = {0: 0, 1: 1}

def fib(n):
    if n not in known:
        known[n] = fib(n - 1) + fib(n - 2)
    return known[n]

print(fib(50))
print(len(known))
[[/py]]
<p>Now there are 51 entries, one for each number from 0 to 50, and the answer comes immediately. This trick is called <strong>memoisation</strong>, and it is common enough to have a place in the standard library. Put the decorator <code>@cache</code> from the module <code>functools</code> above a function, and Python keeps the answers for you. The function itself stays as simple as the first version:</p>
[[py]]
from functools import cache

calls = []

@cache
def fib(n):
    calls.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(50), len(calls))
print(fib(50), len(calls))
[[/py]]
<p>The first <code>fib(50)</code> runs the body 51 times. The second does not run it at all, because the answer is already stored. There are two conditions. The same argument must always give the same answer, so a function that rolls a die is no candidate. And the arguments must be values that can be dictionary keys, which rules out lists.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Using recursion because it looks clever. We added up a list recursively in order to learn how it works, but a <code>for</code> loop or <code>sum</code> is shorter, faster and has no limit. Save recursion for nested data and for problems that split naturally into smaller ones.</p></div>
'''),
('Searching', '''
<h3>Linear search</h3>
<p>You have a list of names and want to know where one of them is. The obvious method is to start at the front and look at every item until you find it. That is <strong>linear search</strong>. If we reach the end with empty hands, we return −1, a value that cannot be a normal answer here:</p>
[[py]]
def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

names = ["Tom", "Emma", "Noah", "Alice"]
print(linear_search(names, "Noah"))
print(linear_search(names, "Zoe"))
[[/py]]
<p>Noah turns up at the third look. For Zoe we have to check all four names before we can say she is not there. With <code>n</code> items, the worst case is <code>n</code> comparisons. When you write <code>"Zoe" in names</code> or <code>names.index("Noah")</code>, Python does the same thing for you.</p>
<h3>Binary search</h3>
<p>Nobody reads a dictionary from the first page to find the word “music”. You open it near the middle, see whether you are too early or too late, and forget about the other half. <strong>Binary search</strong> does this with a list, and like the dictionary, the list has to be in order.</p>
[[py]]
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        print("between", low, "and", high, "the middle is", items[mid])
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

names = ["Alice", "Ben", "Clara", "Emma", "Grace", "Harry", "Lucy", "Noah", "Tom"]
print(binary_search(names, "Harry"))
[[/py]]
<p>Nine names, three looks. The variables <code>low</code> and <code>high</code> mark the part of the list that is still possible. If <code>low</code> ever becomes greater than <code>high</code>, nothing is left and the name is not in the list.</p>
<p>How many looks can it take at most? Each one leaves half of the range or less, so we only have to count how often a number can be halved:</p>
[[py]]
def most_steps(n):
    steps = 0
    while n > 0:
        n //= 2
        steps += 1
    return steps

for n in [10, 100, 1000, 1_000_000]:
    print(f"{n:>9,} items: linear {n:>9,}, binary {most_steps(n):>3}")
[[/py]]
<p>Twenty looks are enough for a million items. (The underscores in <code>1_000_000</code> are only there to help the reader; Python ignores them.)</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Running a binary search on a list that is not sorted. There is no error message. You may just be told that a value is missing when it is there. In <code>[7, 3, 9, 1, 5]</code>, a search for 3 looks at 9, moves left, looks at 7, moves left again and gives up. The 3 was right next to it.</p></div>
<p>The details are easy to get wrong. If you leave out the <code>+ 1</code> or <code>- 1</code>, the range may stop shrinking and the loop never ends. In your own programs you can rely on the module <code>bisect</code>: <code>bisect_left(items, x)</code> uses binary search to find the first place where <code>x</code> would fit in a sorted list.</p>
'''),
('Sorting', '''
<h3>Selection sort</h3>
<p>Find the smallest item and put it first. Then find the smallest of the rest and put it second. Go on until nothing is left. That is <strong>selection sort</strong>, and it is probably how you would sort a few cards spread out on a table. The program prints the list after every round:</p>
[[py]]
def selection_sort(a):
    for i in range(len(a) - 1):
        smallest = i
        for j in range(i + 1, len(a)):
            if a[j] < a[smallest]:
                smallest = j
        a[i], a[smallest] = a[smallest], a[i]
        print(a)

selection_sort([64, 25, 12, 22, 11])
[[/py]]
<p>After each round, one more item on the left is in its final place. In the last round 25 is already where it belongs, and nothing changes. The rounds need 4, 3, 2 and 1 comparisons, 10 altogether. For <code>n</code> items the sum is n(n − 1) / 2, and a list that is already sorted takes just as long as any other.</p>
<h3>Insertion sort</h3>
<p><strong>Insertion sort</strong> is what many people do with cards in their hand. The left part is always in order. Pick up the next card, move the larger ones to the right, and put it into the gap.</p>
[[py]]
def insertion_sort(a):
    for i in range(1, len(a)):
        value = a[i]
        j = i
        while j > 0 and a[j - 1] > value:
            a[j] = a[j - 1]
            j -= 1
        a[j] = value
        print(a)

insertion_sort([25, 64, 12, 22, 11])
[[/py]]
<p>In the first round 64 is already in the right place, so one comparison settles it. This is the strength of the method: on a list that is nearly in order, most rounds end at once. A list in reverse order is the worst case. Then every item travels all the way to the front, and the number of comparisons is the same as in selection sort.</p>
<h3>Merge sort</h3>
<p>Suppose you have two piles of exam papers, each already in alphabetical order. Making one ordered pile is easy, because you only ever compare the two papers on top. <strong>Merge sort</strong> builds a whole sorting method on this idea. It splits the list in half, sorts each half by calling itself, and merges the two results. The base case is a list with one item or none.</p>
[[py]]
def merge(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result + a[i:] + b[j:]

def merge_sort(a):
    if len(a) <= 1:
        return a
    middle = len(a) // 2
    return merge(merge_sort(a[:middle]), merge_sort(a[middle:]))

print(merge([25, 64], [11, 12, 22]))
print(merge_sort([64, 25, 12, 22, 11]))
[[/py]]
<p>The line <code>i = j = 0</code> sets both names to 0. They mark the paper on top of each pile. When one pile runs out, the rest of the other can go on the end as it is. The two slices in the <code>return</code> line of <code>merge</code> do that. Unlike the first two functions, <code>merge_sort</code> leaves the original list alone and returns a new one.</p>
<p>Write these functions to understand them, and then use <code>sorted</code> or <code>list.sort</code> in real programs. Python's own method is called Timsort. It looks for stretches that are already in order, makes short ones longer with insertion sort, and merges them, so you now know both of its ingredients.</p>
'''),
('How running time grows', '''
<h3>Why count steps?</h3>
<p>If you time a program twice, you get two different answers, and on another computer a third. The number of steps depends only on the algorithm and its input. The next program counts the comparisons made by our three sorting methods. The lists are shuffled, but <code>random.seed</code> makes sure that they are shuffled in the same way every time: <code>random.sample(range(n), n)</code> gives the numbers from 0 to n − 1 in a mixed order. The first two functions change their list, so we hand them a copy, <code>a[:]</code>. The third returns the sorted list together with the count, and <code>[1]</code> picks out the count.</p>
[[py]]
import random

def selection(a):
    count = 0
    for i in range(len(a) - 1):
        k = i
        for j in range(i + 1, len(a)):
            count += 1
            if a[j] < a[k]:
                k = j
        a[i], a[k] = a[k], a[i]
    return count

def insertion(a):
    count = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            count += 1
            if a[j - 1] <= a[j]:
                break
            a[j - 1], a[j] = a[j], a[j - 1]
            j -= 1
    return count

def merging(a):
    if len(a) <= 1:
        return a, 0
    middle = len(a) // 2
    left, c1 = merging(a[:middle])
    right, c2 = merging(a[middle:])
    count, result, i, j = c1 + c2, [], 0, 0
    while i < len(left) and j < len(right):
        count += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:], count

random.seed(7)
print("   n selection insertion  merge")
for n in [10, 100, 1000]:
    a = random.sample(range(n), n)
    print(f"{n:>4} {selection(a[:]):>9} {insertion(a[:]):>9} {merging(a)[1]:>6}")
[[/py]]
<p>Look down the columns. When the list becomes 10 times as long, selection sort does about 100 times as much work. Insertion sort needs roughly half as many comparisons on a shuffled list, but it climbs at the same rate. Merge sort is in a different class. For 1000 items it makes less than one fiftieth of the comparisons of selection sort.</p>
<h3>Big O notation</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 12.2</span>
<p><strong>Big O notation</strong> gives an upper limit on how fast the number of steps grows as the input gets larger. Constant factors and smaller terms are left out, so an algorithm with n(n − 1) / 2 steps is <strong>O(n²)</strong>.</p></div>
<p>In the table below, log n is the logarithm to base 2. Read it as “how many times can I halve n before I get to 1?” Since 2<sup>10</sup> = 1024, the answer for 1000 is about 10. That is why the steps of binary search grow like log n. Merge sort halves the list about log n times and merges at most n items on each level, which gives n log n.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 12.2: Common kinds of growth, with rough numbers of steps.</caption>
<thead><tr><th scope="col">Growth</th><th scope="col">Example</th><th scope="col">n = 10</th><th scope="col">n = 1000</th><th scope="col">n = 1,000,000</th></tr></thead><tbody>
<tr><th scope="row">O(1)</th><td><code>items[i]</code></td><td>1</td><td>1</td><td>1</td></tr>
<tr><th scope="row">O(log n)</th><td>binary search</td><td>4</td><td>10</td><td>20</td></tr>
<tr><th scope="row">O(n)</th><td>linear search</td><td>10</td><td>1000</td><td>1 million</td></tr>
<tr><th scope="row">O(n log n)</th><td>merge sort</td><td>33</td><td>9966</td><td>20 million</td></tr>
<tr><th scope="row">O(n²)</th><td>selection sort</td><td>100</td><td>1 million</td><td>1 trillion</td></tr>
</tbody></table></div>
<p>With ten items, nobody cares which row you are in. With a million, 20 million steps is a short wait, while a trillion steps in plain Python takes many hours or even days. A faster computer will not rescue you from the last row. A better algorithm will.</p>
<h3>Reading the growth from the code</h3>
<p>One loop over the list is O(n). A loop inside a loop is usually O(n²). A loop that halves what is left on every round is O(log n). The difficult part is noticing loops that are hidden inside other operations. Here we look for numbers that occur in both of two lists, with the hidden loop written out so that we can count:</p>
[[py]]
a = list(range(0, 600, 2))
b = list(range(0, 600, 3))

steps = 0
for x in a:
    for y in b:              # "x in b" would hide this loop
        steps += 1
        if x == y:
            break
print(len(a), len(b), steps)

quick = set(b)
print(len([x for x in a if x in quick]))
[[/py]]
<p>That is 50,000 comparisons for two rather short lists. With a set we ask only 300 questions, one for each number in <code>a</code>, and each takes O(1) steps on average. Chapter 8 explained how the hash value makes that possible. One extra line, <code>quick = set(b)</code>, is all it costs.</p>
'''),
('A phone book', '''
<p>Our last program keeps a small phone book in alphabetical order. Two ideas from this chapter do the work. New entries are put in place with one round of insertion sort, and because the book is always sorted, we can look names up with binary search.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 12.1: A sorted phone book</span>
[[py girdi="Ben Zoe"]]
def add(book, name, phone):
    book.append((name, phone))
    i = len(book) - 1
    while i > 0 and book[i - 1] > book[i]:
        book[i - 1], book[i] = book[i], book[i - 1]
        i -= 1

def find(book, name):
    low, high, looks = 0, len(book) - 1, 0
    while low <= high:
        looks += 1
        mid = (low + high) // 2
        if book[mid][0] == name:
            return book[mid][1], looks
        if book[mid][0] < name:
            low = mid + 1
        else:
            high = mid - 1
    return None, looks

book = []
for entry in ["Tom 0160", "Emma 0142", "Noah 0119", "Alice 0101",
              "Lucy 0188", "Harry 0135", "Ben 0177"]:
    add(book, *entry.split())
print([name for name, phone in book])

for name in input("Look up: ").split():
    phone, looks = find(book, name)
    print(f"{name}: {phone or 'not in the book'} ({looks} looks)")
[[/py]]
</div>
<p>Each entry is a tuple. Python compares tuples by their first items, so the book is sorted by name. The star in <code>add(book, *entry.split())</code> unpacks the list that <code>split</code> returns, which turns its two items into two arguments. And <code>phone or 'not in the book'</code> gives the text on the right when <code>phone</code> is <code>None</code>.</p>
<p>With seven names, no search needs more than three looks. With a thousand it would be ten. A dictionary could find a name in even fewer steps, and for plain lookups it is the better choice. The sorted list earns its place when order matters, for example when you want to print the book from A to Z or show all the names from H to N.</p>
'''),
('Summary', '''
<ul>
<li>A recursive function calls itself on a smaller input. The base case answers without another call.</li>
<li>Waiting calls are kept on the call stack. If there are too many, Python raises a <code>RecursionError</code>.</li>
<li>Recursion suits nested data. When the same answers are needed again and again, store them, for example with <code>@cache</code>.</li>
<li>Linear search works on every list and takes up to n steps. Binary search needs a sorted list, and its steps grow like log n.</li>
<li>Selection sort always makes n(n − 1) / 2 comparisons. Insertion sort is quick on nearly sorted lists but O(n²) in the worst case. Merge sort is O(n log n).</li>
<li>Big O notation describes how the number of steps grows with the input.</li>
<li>For everyday work, use <code>sorted</code>, <code>bisect</code>, sets and dictionaries.</li>
</ul>
'''),
]
DENE = [
('<p>Write a recursive function that adds up the digits of a whole number. For 7384 it should return 22.</p>',
 '[[py]]\ndef digit_sum(n):\n    if n < 10:\n        return n\n    return n % 10 + digit_sum(n // 10)\n\nprint(digit_sum(7384))\n[[/py]]<p>A number with one digit is the base case. Otherwise <code>n % 10</code> is the last digit, and <code>n // 10</code> is the number without it.</p>'),
('<p>What does this program print?</p>[[py yalniz]]\ndef show(n):\n    if n > 0:\n        show(n - 1)\n        print(n, end=" ")\n\nshow(4)\n[[/py]]',
 '<p>It prints <code>1 2 3 4</code>. The <code>print</code> comes after the recursive call, so each number has to wait until all the smaller ones are printed. If you swap the two lines, you get <code>4 3 2 1</code>.</p>'),
('<p>What is the largest number of steps a binary search can take in a sorted list of 5000 items?</p>',
 '<p>Thirteen. Halve 5000 again and again and you get 2500, 1250, 625, 312, 156, 78, 39, 19, 9, 4, 2, 1, 0, which is 13 halvings. Another way to see it: 2<sup>12</sup> = 4096 is too small and 2<sup>13</sup> = 8192 is large enough.</p>'),
('<p>A list of 100 items is already sorted. How many comparisons do selection sort and insertion sort make?</p>',
 '<p>Selection sort does not notice that the list is in order and makes 100 × 99 / 2 = 4950 comparisons. Insertion sort compares each item once with its neighbour on the left and is finished after 99.</p>'),
('<p>This function checks whether a list contains the same value twice. How does its running time grow, and how could you improve it?</p>[[py yalniz]]\ndef has_double(items):\n    for i in range(len(items)):\n        for j in range(i + 1, len(items)):\n            if items[i] == items[j]:\n                return True\n    return False\n[[/py]]',
 '<p>There is a loop inside a loop, so the worst case is O(n²). A set keeps each value only once. If the set is shorter than the list, something was repeated, and building the set takes O(n) steps on average:</p>[[py]]\ndef has_double(items):\n    return len(set(items)) < len(items)\n\nprint(has_double([4, 7, 4]), has_double([4, 7, 2]))\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>Sorting Techniques</em>, <a href="https://docs.python.org/3/howto/sorting.html">docs.python.org/3/howto/sorting.html</a>.',
    'Python Software Foundation, <em>bisect — Array bisection algorithm</em>, <a href="https://docs.python.org/3/library/bisect.html">docs.python.org/3/library/bisect.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, “Defining Functions”, <a href="https://docs.python.org/3/tutorial/controlflow.html">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>functools</em>, <a href="https://docs.python.org/3/library/functools.html">docs.python.org/3/library/functools.html</a>: <code>cache</code>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

R, Y, A, S, C = KONULAR
SORULAR = [
dict(tur='mc', konu=R, ad='The Base Case', soru='<p class="dsq-q">What is the base case of a recursive function for?</p>',
     sik=['It makes each call run faster', 'It gives the parameters default values', 'It returns an answer without another call', 'It remembers the results of earlier calls'], dogru=2,
     neden='The base case ends the chain of calls. If it is never reached, you get a <code>RecursionError</code>.'),
dict(tur='kod', konu=Y, ad='Before and After the Call', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ndef f(s):\n    if s == "":\n        return\n    print(s[0], end="")\n    f(s[1:])\n    print(s[0], end="")\n\nf("tap")\n[[/py]]',
     cevap='<pre>tappat</pre><ul><li>While the calls pile up, the letters are printed in order: <code>tap</code></li><li>The calls finish in reverse order and print their letter again: <code>pat</code></li></ul>'),
dict(tur='kod', konu=Y, ad='One Base Case Is Not Enough', yan=True, soru='<p class="dsq-q">You climb stairs one or two steps at a time. <code>ways(n)</code> should count in how many ways you can climb <code>n</code> steps. What does this program print, and what is missing?</p>[[py yalniz]]\ndef ways(n):\n    if n == 0:\n        return 1\n    return ways(n - 1) + ways(n - 2)\n\nfor n in [0, 3]:\n    try:\n        print(n, ways(n))\n    except RecursionError:\n        print(n, "too deep")\n[[/py]]',
     cevap='<pre>0 1\n3 too deep</pre><p>On the way down, <code>ways(1)</code> calls <code>ways(-1)</code>. That is below zero, and from there the numbers only get smaller. The stack grows until Python stops it.</p><p>A second base case helps. There is no way to climb fewer than zero steps:</p><pre>if n &lt; 0:\n    return 0</pre><p>Now <code>ways(3)</code> gives 3.</p>'),
dict(tur='klasik', konu=R, ad='A Missing Word', yan=True, soru='<p class="dsq-q">This function should work out <code>2 ** 3</code>. Why does it fail?</p>[[py hata]]\ndef power(a, n):\n    if n == 0:\n        return 1\n    a * power(a, n - 1)\n\nprint(power(2, 3))\n[[/py]]',
     cevap='<p>The last line multiplies but does not return the result. So <code>power(2, 1)</code> gives <code>None</code>, and <code>power(2, 2)</code>, which was waiting for it, tries to multiply 2 by <code>None</code>.</p><p>It should be:</p><pre>return a * power(a, n - 1)</pre>'),
dict(tur='klasik', konu=R, ad='A Word Backwards', soru='<p class="dsq-q">Write a recursive function <code>backwards</code> that returns a string in reverse order. Do not use a loop or a slice with step −1.</p>',
     cevap='[[py]]\ndef backwards(text):\n    if text == "":\n        return ""\n    return backwards(text[1:]) + text[0]\n\nprint(backwards("drawer"))\n[[/py]]<p>Suppose the rest of the word is already reversed. Then only the first letter is missing, and it belongs at the end. The empty string is the base case.</p>'),
dict(tur='kod', konu=R, ad='Stored Answers', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nfrom functools import cache\n\ncalls = []\n\n@cache\ndef square(n):\n    calls.append(n)\n    return n * n\n\nfor x in [3, 5, 3, 3]:\n    square(x)\nprint(calls, square(5))\n[[/py]]',
     cevap='<pre>[3, 5] 25</pre><ul><li>The body runs only once for 3 and once for 5.</li><li>After that, <code>@cache</code> returns the stored answers, and nothing more is added to <code>calls</code>.</li></ul>'),
dict(tur='iz', konu=A, ad='Following a Binary Search', soru='<p class="dsq-q">In which step is 11 found? What values do <code>low</code>, <code>high</code> and <code>mid</code> take on the way?</p>',
     kod='[[iz]]\na = [2, 5, 8, 11, 14, 17]  #: A sorted list of six numbers.\nlow, high = 0, len(a) - 1  #: At first the whole list is possible.\nwhile low <= high:  #: Is there anything left to look at?\n    mid = (low + high) // 2  #: The index in the middle.\n    if a[mid] == 11: break  #: Is this the one? A very short block may stay on the same line.\n    if a[mid] < 11:  #: Which half can we forget?\n        low = mid + 1  #: The left half is gone.\n    else:\n        high = mid - 1  #: The right half is gone.\nprint(mid)  #: Found in the third step, at index 3.\n[[/iz]]'),
dict(tur='mc', konu=A, ad='The Worst Case', soru='<p class="dsq-q">A sorted list has 1000 items. How many of them does binary search look at in the worst case?</p>',
     sik=['7', '10', '32', '500'], dogru=1,
     neden='2<sup>9</sup> = 512 is not enough, but 2<sup>10</sup> = 1024 is. You can halve 1000 ten times before nothing is left.'),
dict(tur='kod', konu=A, ad='A List Out of Order', yan=True, soru='<p class="dsq-q">What does this program print? The list contains a 3, so why does it give this answer?</p>[[py yalniz]]\na = [7, 3, 9, 1, 5]\nlow, high, place = 0, 4, -1\nwhile low <= high:\n    mid = (low + high) // 2\n    if a[mid] == 3:\n        place = mid\n        break\n    if a[mid] < 3:\n        low = mid + 1\n    else:\n        high = mid - 1\nprint(place)\n[[/py]]',
     cevap='<pre>-1</pre><ul><li>The first look is at 9. Since 3 is smaller, only the left part is kept.</li><li>The second look is at 7. There is nothing to the left of it, so the search ends.</li><li>The 3 sits to the right of the 7, where it could not be in a sorted list.</li></ul>'),
dict(tur='kod', konu=S, ad='Two Rounds of Selection Sort', yan=True, soru='<p class="dsq-q">What does the list look like after the first two rounds?</p>[[py yalniz]]\na = [6, 2, 9, 1, 5]\nfor i in range(2):\n    k = i\n    for j in range(i + 1, len(a)):\n        if a[j] < a[k]:\n            k = j\n    a[i], a[k] = a[k], a[i]\nprint(a)\n[[/py]]',
     cevap='<pre>[1, 2, 9, 6, 5]</pre><ul><li>Round one finds the 1 and swaps it with the 6.</li><li>Round two finds that 2 is the smallest of the rest. It is already in its place.</li></ul>'),
dict(tur='iz', konu=S, ad='Merging Two Sorted Lists', soru='<p class="dsq-q">This is the merging step of merge sort. Which number moves to <code>out</code> each time, and what is left over at the end?</p>',
     kod='[[iz]]\na, b, out = [2, 9], [4, 5], []  #: Both lists are sorted already.\nwhile a and b:  #: An empty list counts as false, so the loop runs while both lists have items.\n    if a[0] <= b[0]:  #: Only the two front numbers are compared.\n        out.append(a.pop(0))  #: The front of <code>a</code> is smaller, so it moves.\n    else:\n        out.append(b.pop(0))  #: The front of <code>b</code> is smaller, so it moves.\nout = out + a + b  #: Only 9 is left over. It goes to the end without a comparison.\nprint(out)  #: Three comparisons were enough for four numbers.\n[[/iz]]'),
dict(tur='klasik', konu=S, ad='Which One Would You Use?', soru='<p class="dsq-q">A sorted list has 10,000 entries, and one new entry has just been added at the end. You want to sort it again. Which makes fewer comparisons, selection sort or insertion sort?</p>',
     cevap='<p>Insertion sort, by a long way. Every entry that is already in place needs one comparison, and only the new one has to travel. Even if it goes all the way to the front, the total is about 20,000.</p><p>Selection sort does not care that the list is nearly in order. For 10,001 entries it makes 10,001 × 10,000 / 2 comparisons, which is about 50 million.</p>'),
dict(tur='mc', konu=C, ad='Twice the Input', soru='<p class="dsq-q">An O(n²) algorithm takes about 1 million steps for 1000 items. About how many does it take for 2000 items?</p>',
     sik=['1 million', '2 million', '3 million', '4 million'], dogru=3,
     neden='When n doubles, n² becomes four times as large: 2000 × 2000 = 4,000,000.'),
dict(tur='kod', konu=C, ad='Counting Steps', yan=True, soru='<p class="dsq-q">What does this program print? What would it print for <code>n = 128</code>?</p>[[py yalniz]]\nn = 64\nsteps = 0\nfor i in range(n):\n    k = n\n    while k > 1:\n        k //= 2\n        steps += 1\nprint(steps)\n[[/py]]',
     cevap='<pre>384</pre><ul><li>The inner loop halves 64 six times, and the outer loop runs 64 times: 64 × 6 = 384.</li><li>For 128 it is 128 × 7 = 896.</li><li>This kind of growth is O(n log n).</li></ul>'),
dict(tur='mc', konu=C, ad='Many Lookups', soru='<p class="dsq-q">You have a million values and will ask thousands of times whether some value is among them. In which of these does one question take O(1) steps on average?</p>',
     sik=['A set', 'A sorted list', 'A tuple', 'An unsorted list'], dogru=0,
     neden='A set uses the hash value to find the right place. With a list or a tuple, <code>in</code> looks at the items one after another.'),
]
