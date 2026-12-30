OZET = {
    'sunum': 'Slides for Chapter 13 of Programming with Python: NumPy arrays, whole-array arithmetic, indexing, masks, the broadcasting rule and random simulation.',
    'not': 'Lecture notes for Chapter 13 of Programming with Python: creating NumPy arrays, fast arithmetic, masks, axes, broadcasting and simulation, with runnable code.',
    'soru': 'Study questions for Chapter 13 of Programming with Python: NumPy arrays, slices, masks, axes, broadcasting and simulation, each with a worked answer.',
}
KONULAR = ['NumPy arrays', 'Array arithmetic', 'Indexing and masks', 'Two dimensions', 'Broadcasting', 'Simulation']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Arrays</strong><p>Create a NumPy array and describe its shape and data type.</p></div>
  <div class="ds-deck__card"><strong>Array arithmetic</strong><p>Calculate with a whole array at once, without writing a loop.</p></div>
  <div class="ds-deck__card"><strong>Selecting data</strong><p>Pick elements with slices and masks, and summarise along an axis.</p></div>
  <div class="ds-deck__card"><strong>Simulation</strong><p>Apply the broadcasting rule and run experiments with random numbers.</p></div>
</div>'''),
('NumPy arrays', 'Why Not Just Use Lists?', '', '''
<ul>
  <li><strong>NumPy</strong> is a library for working with large amounts of numbers. It is installed separately: <code>pip install numpy</code></li>
  <li>pandas, SciPy and scikit-learn are all built on NumPy arrays.</li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th></th><th>List</th><th>NumPy array</th></tr></thead>
  <tbody>
    <tr><td><strong>Elements</strong></td><td>Any mixture of types</td><td>All of one type</td></tr>
    <tr><td><strong>In memory</strong></td><td>References to separate objects</td><td>The numbers themselves, side by side</td></tr>
    <tr><td><strong>Length</strong></td><td>Grows with <code>append</code></td><td>Fixed once it is created</td></tr>
    <tr><td><strong>Arithmetic</strong></td><td>You write the loop in Python</td><td>The loop runs in compiled C code</td></tr>
  </tbody>
</table>'''),
('NumPy arrays', 'Making an Array from a List', '', '''
[[py]]
import numpy as np

rain = np.array([2.5, 0.0, 7.5, 4.0])
print(rain)
print(rain.shape, rain.size, rain.dtype)
[[/py]]
<ul style="margin-top:12px">
  <li>Almost everyone imports the library under the short name <code>np</code>.</li>
  <li><code>shape</code> is a tuple with the length of each dimension; <code>size</code> is the number of elements.</li>
  <li><code>dtype</code> is the type of the elements. Here it is <code>float64</code>, a 64-bit decimal number.</li>
</ul>'''),
('NumPy arrays', 'Ready-Made Arrays', '', '''
[[py]]
import numpy as np

print(np.zeros(4))
print(np.full(3, 7))
print(np.arange(0, 20, 5))
print(np.linspace(0, 1, 5))
[[/py]]
<ul style="margin-top:12px">
  <li><code>zeros</code>, <code>ones</code> and <code>full</code> fill an array with one value.</li>
  <li><code>arange</code> takes a step and stops before the end, just like <code>range</code>.</li>
  <li><code>linspace</code> takes the number of points you want, and it does include the end.</li>
</ul>'''),
('NumPy arrays', 'An Array Keeps Its Type', '', '''
[[py]]
import numpy as np

a = np.array([10, 20, 30])
a[0] = 7.9
print(a)
b = a.astype(float)
b[0] = 7.9
print(b)
[[/py]]
<ul style="margin-top:12px">
  <li>Make an array from whole numbers and it will only ever hold whole numbers.</li>
  <li>Put 7.9 into it and you get no error. NumPy quietly drops the decimal part and stores 7.</li>
  <li><code>astype</code> returns a new array of another type. You can also ask for decimals at the start with <code>dtype=float</code>.</li>
</ul>'''),
('Array arithmetic', 'Arithmetic without a Loop', '', '''
[[py]]
import numpy as np

price = np.array([2.0, 3.5, 5.0])
count = np.array([3, 2, 1])
print(price * count)
print(price * 0.9)
print((price * count).sum())
[[/py]]
<ul style="margin-top:12px">
  <li>An operator between two arrays works on the pairs of elements in the same position.</li>
  <li>With a single number, it works on every element. Here all prices drop by ten per cent.</li>
  <li>Lists behave differently: <code>[1, 2] * 2</code> gives <code>[1, 2, 1, 2]</code>.</li>
</ul>'''),
('Array arithmetic', 'Functions for Whole Arrays', '', '''
[[py]]
import numpy as np

x = np.array([1.0, 4.0, 9.0, 16.0])
print(np.sqrt(x))
print(x.mean(), x.min(), x.max())
print(x.argmax(), round(x.std(), 2))
[[/py]]
<ul style="margin-top:12px">
  <li><code>np.sqrt</code>, <code>np.sin</code> and <code>np.exp</code> return a new array with the result for each element.</li>
  <li><code>sum</code>, <code>mean</code>, <code>min</code>, <code>max</code> and <code>std</code> reduce an array to one number. <code>std</code> is the standard deviation: how far the values typically lie from the mean.</li>
  <li><code>argmax</code> tells you where the largest value is, not what it is.</li>
</ul>'''),
('Indexing and masks', 'Slices Are Views', '', '''
[[py]]
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print(a[0], a[-1], a[1:4])
part = a[1:4]
part[0] = 99
print(a)
[[/py]]
<ul style="margin-top:12px">
  <li>Indexes and slices look the same as with lists.</li>
  <li>There is one big difference. A slice of an array is a <strong>view</strong>: it shares its memory with the original.</li>
  <li>Change the view and you change the original. If you need a separate array, write <code>a[1:4].copy()</code>.</li>
</ul>'''),
('Indexing and masks', 'Choosing with a Mask', '', '''
[[py]]
import numpy as np

marks = np.array([45, 72, 90, 38, 66])
passed = marks >= 50
print(passed)
print(marks[passed])
print(passed.sum(), passed.mean())
print(marks[(marks >= 50) & (marks < 80)])
[[/py]]
<ul style="margin-top:12px">
  <li>Comparing an array gives an array of <code>True</code> and <code>False</code>, called a <strong>mask</strong>.</li>
  <li>Put the mask in square brackets and you get the elements where it is <code>True</code>.</li>
  <li>Combine conditions with <code>&amp;</code>, <code>|</code> and <code>~</code>, never with <code>and</code>. Each one needs its own parentheses.</li>
</ul>'''),
('Indexing and masks', 'Replacing Values with where', 'Step by step', '''
[[iz]]
import numpy as np
x = np.array([4, -2, 7, -5])
m = x < 0  #: One comparison gives four answers.
count = int(m.sum())  #: <code>True</code> counts as 1, so there are two negative values. <code>int</code> turns the NumPy number into an ordinary Python one.
y = np.where(m, 0, x)  #: 0 where the mask is <code>True</code>, the element of <code>x</code> elsewhere.
x[m] = 0  #: Assigning through a mask changes <code>x</code> itself.
print(count, y.sum())
[[/iz]]'''),
('Two dimensions', 'Rows and Columns', '', '''
[[py]]
import numpy as np

m = np.array([[70, 80, 90],
              [50, 60, 40]])
print(m.shape)
print(m[0, 2], m[1])
print(m[:, 0])
[[/py]]
<ul style="margin-top:12px">
  <li>The shape gives the number of rows first, then the number of columns.</li>
  <li><code>m[row, column]</code> picks one element.</li>
  <li>A colon means "everything along this axis", so <code>m[:, 0]</code> is the first column.</li>
</ul>'''),
('Two dimensions', 'Summaries along an Axis', '', '''
[[py]]
import numpy as np

# each row is a student, each column an exam
m = np.array([[70, 80, 90],
              [50, 60, 40]])
print("Mean of each exam   :", m.mean(axis=0))
print("Mean of each student:", m.mean(axis=1))
print("Mean of everything  :", m.mean())
[[/py]]
<ul style="margin-top:12px">
  <li><code>axis=0</code> goes down the rows and gives one result per column.</li>
  <li><code>axis=1</code> goes across the columns and gives one result per row.</li>
  <li>A useful trick: the axis you name disappears from the shape. (2, 3) with <code>axis=0</code> becomes (3,).</li>
</ul>'''),
('Two dimensions', 'Reshaping and Matrix Products', '', '''
[[py]]
import numpy as np

a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.T.shape)
print(a @ np.array([1, 0, 2]))
[[/py]]
<ul style="margin-top:12px">
  <li><code>reshape</code> arranges the same elements in a new shape. Their number cannot change.</li>
  <li><code>a.T</code> swaps rows and columns.</li>
  <li><code>@</code> is matrix multiplication: the first row gives 1·1 + 2·0 + 3·2 = 7. By contrast, <code>*</code> multiplies element by element.</li>
</ul>'''),
('Broadcasting', 'The Broadcasting Rule', '', '''
<p>NumPy can combine arrays of different shapes. It compares the shapes from right to left. Two lengths fit together if they are <strong>equal</strong> or if <strong>one of them is 1</strong>.</p>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>First</th><th>Second</th><th>Result</th></tr></thead>
  <tbody>
    <tr><td>(2, 3)</td><td>a number</td><td>(2, 3)</td></tr>
    <tr><td>(2, 3)</td><td>(3,)</td><td>(2, 3), the same change in every row</td></tr>
    <tr><td>(2, 3)</td><td>(2, 1)</td><td>(2, 3), the same change in every column</td></tr>
    <tr><td>(2, 3)</td><td>(2,)</td><td>An error, because 3 and 2 do not fit</td></tr>
  </tbody>
</table>
[[py]]
import numpy as np
m = np.array([[70, 80, 90], [50, 60, 40]])
print(m + np.array([5, 0, 10]))
[[/py]]'''),
('Simulation', 'Random Numbers', '', '''
[[py]]
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=10))
print(rng.random(3).round(3))
print(rng.normal(170, 8, size=4).round(1))
[[/py]]
<ul style="margin-top:12px">
  <li><code>default_rng</code> makes a generator. The number 42 is its <strong>seed</strong>: the same seed always gives the same numbers.</li>
  <li><code>integers(1, 7)</code> gives whole numbers from 1 to 6. The upper limit is left out.</li>
  <li><code>random</code> gives values between 0 and 1; <code>normal(170, 8)</code> gives values with mean 170 and standard deviation 8.</li>
</ul>'''),
('Simulation', 'Putting It Together: Two Dice', '', '''
[[py]]
import numpy as np

rng = np.random.default_rng(1)
rolls = rng.integers(1, 7, size=(100_000, 2))
total = rolls.sum(axis=1)
print(rolls[:3])
print("Share of sevens :", (total == 7).mean())
print("True probability:", round(6 / 36, 5))
[[/py]]
<ul style="margin-top:12px">
  <li>Each row of the array is one throw of two dice.</li>
  <li>We add along the rows, compare with 7, and take the mean of the mask.</li>
  <li>With more throws, the share tends to move closer to the true probability.</li>
</ul>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>All elements of an array have the same type and sit side by side in memory.</li>
  <li>Operators and NumPy functions work on whole arrays, so you rarely need a loop.</li>
  <li>A slice is a view of the original; <code>copy</code> gives you a separate array.</li>
  <li>A mask selects the elements that satisfy a condition.</li>
  <li>The axis you name is the one that disappears.</li>
  <li>For broadcasting, compare shapes from the right: equal, or one of them 1.</li>
  <li>Set a seed when you want to repeat a random experiment.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>NumPy developers, <em>NumPy: the absolute basics for beginners</em>, numpy.org/doc.</li>
  <li>C. R. Harris et al., "Array programming with NumPy", <em>Nature</em> 585, 2020.</li>
  <li>J. VanderPlas, <em>Python Data Science Handbook</em>, 2nd ed., O'Reilly, 2022.</li>
</ul>'''),
]

GIRIS = 'A list can hold anything, and that freedom makes it slow when you have a million numbers to add up. NumPy is the library that solves this problem, and nearly all scientific work in Python rests on it. In this chapter we create arrays, calculate with all their elements at once, and pick out the parts we need. We then move to tables of numbers and see how NumPy combines arrays of different shapes. At the end we use random numbers to answer questions by experiment. If you run the examples on the web page, the first one takes a little longer, because the browser has to download NumPy as well.'
CIKTILAR = [
    ('Arrays', 'Create NumPy arrays and explain what shape, size and data type mean.'),
    ('Array arithmetic', 'Calculate with whole arrays and summarise them without writing loops.'),
    ('Selecting data', 'Pick elements with indexes, slices and masks, and tell a view from a copy.'),
    ('Broadcasting and simulation', 'Use the broadcasting rule, and write a small simulation with random numbers.'),
]
NOT = [
('The NumPy array', '''
<h3>How it differs from a list</h3>
<p>A Python list does not contain its elements directly. It contains references to objects that live elsewhere in memory, which is why one list can hold numbers and text together. When you add up a million numbers this way, Python has to visit a million objects, check the type of each one and create new objects for the results.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 13.1</span>
<p>A <strong>NumPy array</strong> (its type is called <code>ndarray</code>) stores elements of a single type in a regular block of memory. It can have one dimension or more.</p></div>
<p>Because every element has the same type, NumPy checks it once and then runs a loop written in C. For large arrays this is often tens of times faster than the same loop in Python. You give up some freedom in return: the length of an array is fixed, and there is no <code>append</code> method. To join two arrays you make a new one with <code>np.concatenate([a, b])</code>.</p>
<p>NumPy does not come with Python. You install it with <code>pip install numpy</code> and import it under the name <code>np</code>, a habit so common that you will see it in nearly every example online.</p>
[[py]]
import numpy as np

rain = np.array([2.5, 0.0, 7.5, 4.0])
print(rain)
print(type(rain))
[[/py]]
<p>Notice that there are no commas when an array is printed. That is a quick way to see whether you are looking at an array or a list.</p>
<h3>Shape and data type</h3>
[[py]]
import numpy as np

rain = np.array([2.5, 0.0, 7.5, 4.0])
print(rain.shape)
print(rain.ndim)
print(rain.size)
print(rain.dtype)
[[/py]]
<p>The shape is a tuple with one number for each dimension, so <code>(4,)</code> means one dimension with four elements. The number of dimensions is <code>ndim</code>, and <code>size</code> counts all the elements. The type of the elements is in <code>dtype</code>; <code>float64</code> is a decimal number that takes 64 bits.</p>
<p>If you mix whole numbers and decimals, NumPy turns them all into decimals. You can also choose the type yourself:</p>
[[py]]
import numpy as np

print(np.array([1, 2.5, 3]))
print(np.array([1, 2, 3], dtype=float))
print(np.array([1.9, 2.1, 3.7]).astype(int))
[[/py]]
<p>Be careful with the last line: <code>astype(int)</code> does not round. It simply cuts off the decimal part.</p>
<p>The same thing can happen without your asking for it. An array never changes its type after it has been created, so watch what happens to a decimal number in an array of whole numbers:</p>
[[py]]
import numpy as np

a = np.array([10, 20, 30])
a[0] = 7.9
print(a)
b = np.array([10, 20, 30], dtype=float)
b[0] = 7.9
print(b)
[[/py]]
<p>The first array has stored 7, and there was no warning. If an array is going to hold decimals, say so when you create it.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Forgetting the square brackets. <code>np.array(1, 2, 3)</code> is an error, because the function wants one list and not three numbers. Write <code>np.array([1, 2, 3])</code>.</p></div>
'''),
('Creating arrays', '''
<p>You will seldom type the elements of an array by hand. Most arrays are read from a file or produced by one of the functions in Table 13.1.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 13.1: Functions that create arrays.</caption>
<thead><tr><th scope="col">Call</th><th scope="col">What you get</th></tr></thead><tbody>
<tr><th scope="row"><code>np.zeros(4)</code></th><td>Four zeros</td></tr>
<tr><th scope="row"><code>np.ones((2, 3))</code></th><td>Two rows and three columns of ones</td></tr>
<tr><th scope="row"><code>np.full(3, 7)</code></th><td>The number 7, three times</td></tr>
<tr><th scope="row"><code>np.arange(0, 20, 5)</code></th><td>From 0 in steps of 5, stopping before 20</td></tr>
<tr><th scope="row"><code>np.linspace(0, 1, 5)</code></th><td>Five evenly spaced values from 0 to 1, both ends included</td></tr>
</tbody></table></div>
[[py]]
import numpy as np

print(np.zeros(4))
print(np.ones((2, 3)))
print(np.arange(0, 20, 5))
print(np.linspace(0, 1, 5))
[[/py]]
<p>By default <code>zeros</code> and <code>ones</code> make decimals, which is why you see <code>0.</code> with a point. When there is more than one dimension, the shape is a tuple, so <code>ones((2, 3))</code> has two pairs of parentheses.</p>
<p>How do you choose between the last two? If you know the step, take <code>arange</code>. If you know how many points you want, take <code>linspace</code>. The second is also the safer choice for decimal steps, because rounding errors can make <code>arange</code> produce one element more than you expected. It is also the usual way to get the points on the horizontal axis when you draw the graph of a function.</p>
'''),
('Arithmetic with whole arrays', '''
<h3>Element by element</h3>
<p>When you put an operator between two arrays, NumPy applies it to each pair of elements in the same position. Programmers call this <strong>vectorised</strong> code. There is no loop to write and none to read:</p>
[[py]]
import numpy as np

price = np.array([2.0, 3.5, 5.0])
count = np.array([3, 2, 1])
print(price * count)
print(price * 0.9)
print((price * count).sum())
[[/py]]
<p>In the second line of output, one multiplication has given a ten per cent discount on every price. Lists use the same symbols for something quite different:</p>
[[py]]
import numpy as np

numbers = [1, 2, 3]
array = np.array([1, 2, 3])
print(numbers * 2, numbers + numbers)
print(array * 2, array + array)
[[/py]]
<p>A list is repeated or joined, while an array behaves like a number. Neither gives an error, so if a list ends up where you expected an array, you may get a wrong result without any warning.</p>
<h3>Mathematical functions</h3>
<p>NumPy has its own versions of <code>sqrt</code>, <code>exp</code>, <code>log</code>, <code>sin</code> and many others, and they accept whole arrays. The functions in the <code>math</code> module take only one number at a time. Arrays also have a <code>round</code> method, and <code>round(2)</code> rounds every element to two decimal places.</p>
[[py]]
import numpy as np

angle = np.array([0, 30, 90])
print(np.sin(np.radians(angle)).round(2))
print(np.sqrt(np.array([1.0, 4.0, 9.0])))
[[/py]]
<h3>Summaries</h3>
[[py]]
import numpy as np

x = np.array([12, 7, 25, 18])
print(x.sum(), x.mean(), x.min(), x.max())
print("Largest value is at index", x.argmax())
print("Standard deviation:", round(x.std(), 2))
print(x.cumsum())
[[/py]]
<p>The <strong>standard deviation</strong> tells you how spread out the values are. Take the distance of each value from the mean, square it, find the average of the squares, and take the square root. Values that lie close together give a small result.</p>
<p>It is easy to confuse <code>max</code> and <code>argmax</code>: the first gives the value, the second its position. For the smallest value the pair is <code>min</code> and <code>argmin</code>. The position is what you need when another array holds the matching names or dates. The last method, <code>cumsum</code>, keeps a running total, so each element is the sum of everything up to that point.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 13.1: Fuel consumption</span>
<p>Four cars drove different distances. We want the number of litres each one needs for 100 kilometres:</p>
[[py]]
import numpy as np

km = np.array([420.0, 310.0, 515.0, 280.0])
litres = np.array([27.3, 24.8, 30.9, 19.6])
per_100 = litres / km * 100
print(per_100.round(1))
print("Most economical: car", per_100.argmin() + 1)
[[/py]]
<p>One line does the calculation for all four cars, and it would look the same for four thousand.</p></div>
'''),
('Indexing and masks', '''
<h3>A slice is a view</h3>
<p>In one dimension, you index and slice an array just as you would a list. What you get is not the same, however. Slicing a list makes a new list. Slicing an array gives you a <strong>view</strong>, a second way of looking at the same memory:</p>
[[py]]
import numpy as np

a = np.array([10, 20, 30, 40, 50])
part = a[1:4]
part[0] = 99
print(a)

b = np.array([10, 20, 30, 40, 50])
separate = b[1:4].copy()
separate[0] = 99
print(b)
[[/py]]
<p>The designers did this on purpose. If you slice an array with a hundred million elements, you do not want to copy half of it each time. When you do need an independent piece, call <code>copy</code>.</p>
<h3>Masks</h3>
<p>Compare an array with a number and you get an array of <code>True</code> and <code>False</code>. This is called a <strong>mask</strong>. Put a mask in square brackets, and only the elements at the <code>True</code> positions come through:</p>
[[py]]
import numpy as np

marks = np.array([45, 72, 90, 38, 66])
passed = marks >= 50
print(passed)
print(marks[passed])
print("How many passed:", passed.sum())
print("Pass rate      :", passed.mean())
[[/py]]
<p>In a sum, <code>True</code> counts as 1 and <code>False</code> as 0. The sum of a mask is therefore a count, and its mean is a proportion. You will use this trick again and again.</p>
<p>To combine conditions, use <code>&amp;</code> for "and", <code>|</code> for "or" and <code>~</code> for "not"; <code>marks[~passed]</code>, for instance, gives the marks of those who failed. Python applies these before comparisons, so you must put each comparison in parentheses.</p>
[[py]]
import numpy as np

marks = np.array([45, 72, 90, 38, 66])
print(marks[(marks >= 50) & (marks < 80)])
print(np.where(marks >= 50, "pass", "fail"))
marks[marks < 50] += 5
print(marks)
[[/py]]
<p>The function <code>np.where</code> takes a mask and two values, and chooses the first where the mask is <code>True</code> and the second where it is <code>False</code>. In the last step we gave five extra points, but only to the students below 50.</p>
<p>A selection made with a mask is not a view. After <code>x = marks[marks &gt;= 50]</code> you have a new array, and changing <code>x</code> does nothing to <code>marks</code>. It is different when the mask is on the left of an assignment, as in <code>marks[marks &lt; 50] += 5</code>: then <code>marks</code> itself changes.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Joining masks with <code>and</code>. That word needs a single true or false value, and an array has many. Python answers with this message:</p>
<pre class="nt-code"><code>ValueError: The truth value of an array with more than one element
is ambiguous. Use a.any() or a.all()</code></pre></div>
'''),
('Two-dimensional arrays', '''
<h3>Rows, columns and axes</h3>
<p>A list of lists becomes a two-dimensional array. In this example each row is a student and each column is an exam.</p>
[[py]]
import numpy as np

m = np.array([[70, 80, 90],
              [50, 60, 40]])
print(m.shape)
print(m[0, 2])
print(m[1])
print(m[:, 0])
[[/py]]
<p>Both indexes go into one pair of brackets, the row first and then the column. A colon on its own means "all of them", so <code>m[:, 0]</code> gives the first exam for every student. A slice can take the place of an index too: <code>m[0, 1:]</code> is the last two marks of the first student.</p>
<p>Summary functions accept an <strong>axis</strong>, which says in which direction to work. Many people find this confusing at first. It helps to remember that the axis you name is the one that disappears.</p>
[[py]]
import numpy as np

m = np.array([[70, 80, 90],
              [50, 60, 40]])
print("axis=0 :", m.mean(axis=0))
print("axis=1 :", m.mean(axis=1))
print("no axis:", m.mean())
[[/py]]
<p>The shape is (2, 3). With <code>axis=0</code> the 2 disappears and we are left with three exam averages. With <code>axis=1</code> the 3 disappears, leaving one average for each of the two students.</p>
<h3>Changing the shape, multiplying matrices</h3>
[[py]]
import numpy as np

a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.T)
print(a @ np.array([1, 0, 2]))
[[/py]]
<p><code>reshape</code> takes the same elements and lays them out row by row in a new shape; the total number must stay the same. <code>T</code> stands for transpose and swaps rows with columns. The operator <code>@</code> is matrix multiplication, so the first result is 1·1 + 2·0 + 3·2 = 7 and the second is 4·1 + 5·0 + 6·2 = 16. If you know matrices from mathematics, take care: <code>*</code> does not do this, but multiplies element by element.</p>
'''),
('Broadcasting', '''
<p>So far our arrays had the same shape, or one of them was a single number. NumPy allows more than that. When the shapes are different but fit together, it behaves as if the smaller array were repeated until the shapes match. This is <strong>broadcasting</strong>, and no copy is actually made in memory.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 13.2: The broadcasting rule</span>
<p>Compare the two shapes from right to left. Two lengths fit if they are equal or if one of them is 1. If one shape is shorter, imagine 1s added on its left. If any pair does not fit, the operation is an error.</p></div>
[[py]]
import numpy as np

m = np.array([[70, 80, 90],
              [50, 60, 40]])
per_exam = np.array([5, 0, 10])        # shape (3,)
per_student = np.array([[1], [2]])     # shape (2, 1)
print(m + per_exam)
print(m + per_student)
[[/py]]
<p>The array with three elements is added to every row. The array with a single column is added to every column. What about a plain array with two elements, one for each student? The rule starts from the right, finds 3 opposite 2, and stops:</p>
[[py]]
import numpy as np

m = np.array([[70, 80, 90],
              [50, 60, 40]])
try:
    print(m + np.array([1, 2]))
except ValueError as error:
    print("Error:", error)
[[/py]]
<p>One place where you will often meet broadcasting is in centring data. The expression <code>m - m.mean(axis=0)</code> takes an array of shape (3,) away from one of shape (2, 3), so that each mark becomes its distance from the average of that exam.</p>
'''),
('Random numbers and simulation', '''
<h3>A generator and its seed</h3>
<p>In NumPy you first create a generator and then ask it for numbers. The number you give to <code>default_rng</code> is the <strong>seed</strong>; it does the same job as <code>random.seed</code> in Chapter 10. A generator with the same seed always produces the same sequence, which means that someone else can repeat your experiment and get your result. Leave the seed out, and every run is different.</p>
[[py]]
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=10))
print(rng.random(3).round(3))
print(rng.normal(170, 8, size=4).round(1))
[[/py]]
<p>The first line rolls a die ten times; as usual, the upper limit 7 is not included. The second gives three values between 0 and 1, where every part of the range is equally likely. The third could be the heights of four people. They come from a <strong>normal distribution</strong> with mean 170 and standard deviation 8: most values are close to 170, and the further away you go, the rarer they become. About two thirds of them fall between 162 and 178.</p>
<h3>Rolling two dice</h3>
<p>If you repeat an experiment often enough, the share of successes comes close to the probability. The chance that two dice add up to 7 is 6/36, or about 0.167. Let us check it with a hundred thousand throws:</p>
[[py]]
import numpy as np

rng = np.random.default_rng(1)
rolls = rng.integers(1, 7, size=(100_000, 2))
total = rolls.sum(axis=1)
print(rolls[:3])
print("Share of sevens:", (total == 7).mean())
[[/py]]
<p>Every row is one throw. We add along the rows, compare the totals with 7, and the mean of the mask is the share we were looking for. A hundred thousand throws, and not a single loop.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 13.2: Estimating pi</span>
<p>Imagine throwing darts at random into a square with sides of length 1. Call one corner (0, 0). By the theorem of Pythagoras, a dart is less than 1 away from it when x² + y² &lt; 1, and those darts are inside a quarter of a circle with radius 1. Its area is π/4, so four times the share of darts inside should be close to π.</p>
[[py]]
import numpy as np

rng = np.random.default_rng(7)
for n in (100, 10_000, 1_000_000):
    x, y = rng.random(n), rng.random(n)
    inside = x ** 2 + y ** 2 < 1
    print(n, 4 * inside.mean())
[[/py]]
<p>Calculations like this one, based on random numbers, are called <strong>Monte Carlo methods</strong>. They improve slowly. The typical error shrinks with the square root of the number of points, so one more correct digit costs about a hundred times as many darts.</p></div>
'''),
('Summary', '''
<ul>
<li>An array holds elements of one type. Its <code>shape</code>, <code>size</code> and <code>dtype</code> tell you what you have.</li>
<li>An array keeps its type. A decimal number loses its decimal part when you put it into an array of whole numbers.</li>
<li>Use <code>arange</code> when you know the step and <code>linspace</code> when you know the number of points.</li>
<li>Operators and NumPy functions apply to every element; <code>sum</code>, <code>mean</code> and similar methods reduce an array to one value.</li>
<li>A slice shares its memory with the original array. Call <code>copy</code> if you want your own.</li>
<li>Masks select elements by a condition. Join conditions with <code>&amp;</code>, <code>|</code> and <code>~</code>, each in parentheses.</li>
<li>When you summarise along an axis, that axis disappears from the shape.</li>
<li>Shapes are compared from the right; lengths must be equal, or one of them must be 1.</li>
<li>With a fixed seed, a random experiment gives the same result every time.</li>
</ul>
'''),
]
DENE = [
('<p>What is the difference between <code>np.linspace(0, 10, 5)</code> and <code>np.arange(0, 10, 5)</code>?</p>',
 '[[py]]\nimport numpy as np\n\nprint(np.linspace(0, 10, 5))\nprint(np.arange(0, 10, 5))\n[[/py]]<p>The third argument is the number of points in the first call and the step in the second.</p>'),
('<p>An array holds the temperature of each day. How do you select the days that were warmer than average?</p>',
 '[[py]]\nimport numpy as np\n\nt = np.array([18, 22, 25, 19, 27, 21])\nprint(t.mean())\nprint(t[t > t.mean()])\n[[/py]]'),
('<p>Can you add an array of shape (4,) to one of shape (4, 3)? What about shape (4, 1)?</p>',
 '<p>Not the first: starting from the right, 3 and 4 do not fit. The second works, because 3 fits with 1 and 4 with 4, and the result has shape (4, 3). You can turn the first into the second with <code>reshape(4, 1)</code>.</p>'),
('<p>You write <code>b = a[:3]</code> and then <code>b[0] = 0</code>. What happens to <code>a</code> if it is a list? And if it is an array?</p>',
 '<p>A list stays as it was, because the slice is a new list. In an array, <code>a[0]</code> becomes 0 as well, because the slice is a view. Use <code>a[:3].copy()</code> to protect the original.</p>'),
]
KAYNAK = [
    'NumPy developers, <em>NumPy: the absolute basics for beginners</em>, <a href="https://numpy.org/doc/stable/user/absolute_beginners.html">numpy.org</a>.',
    'NumPy developers, <em>Broadcasting</em>, <a href="https://numpy.org/doc/stable/user/basics.broadcasting.html">numpy.org</a>.',
    'C. R. Harris et al., "Array programming with NumPy", <em>Nature</em> 585, 357–362, 2020.',
    'J. VanderPlas, <em>Python Data Science Handbook</em>, 2nd ed., O\'Reilly, 2022.',
]

D, V, M, I, B, R = 'NumPy arrays', 'Array arithmetic', 'Indexing and masks', 'Two dimensions', 'Broadcasting', 'Simulation'
SORULAR = [
dict(tur='mc', konu=D, ad='Arrays and Lists', soru='<p class="dsq-q">Which statement about NumPy arrays is true?</p>',
     sik=['All the elements have the same type', 'They can store only whole numbers', 'They grow when you call append on them', 'They cannot be sliced as lists can'], dogru=0,
     neden='An array has one <code>dtype</code> for all its elements. That is the main reason why its arithmetic is fast.'),
dict(tur='kod', konu=D, ad='A Decimal in the Wrong Place', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nimport numpy as np\nx = np.array([1, 2, 3])\nx[1] = 9.7\ny = x / 2\nprint(x)\nprint(y)\n[[/py]]',
     cevap='<pre>[1 9 3]\n[0.5 4.5 1.5]</pre><p><code>x</code> holds whole numbers, so 9.7 is cut to 9. Division makes a new array, and that one contains decimals.</p>'),
dict(tur='kod', konu=V, ad='Times Three', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nimport numpy as np\na = [1, 2]\nb = np.array([1, 2])\nprint(a * 3)\nprint(b * 3)\n[[/py]]',
     cevap='<pre>[1, 2, 1, 2, 1, 2]\n[3 6]</pre><p>The list is repeated three times. In the array, each element is multiplied by 3.</p>'),
dict(tur='klasik', konu=V, ad='Votes as Percentages', soru='<p class="dsq-q">An array holds the number of votes for each candidate. Write a function <code>percentages</code> that returns the share of each one as a percentage, rounded to one decimal place. Do not use a loop.</p>',
     cevap='[[py]]\nimport numpy as np\n\ndef percentages(votes):\n    return (votes / votes.sum() * 100).round(1)\n\nprint(percentages(np.array([120, 45, 75])))\n[[/py]]<p><code>votes.sum()</code> is a single number, so the division applies to every element. The array that you pass in stays as it was.</p>'),
dict(tur='mc', konu=M, ad='Adding Up a Mask', soru='<p class="dsq-q">Let <code>x = np.array([3, 8, 5, 9])</code>. What is <code>(x &gt; 4).sum()</code>?</p>',
     sik=['22', '25', '3', '4'], dogru=2,
     neden='The mask is <code>[False, True, True, True]</code>. We are adding the answers and not the elements, and three of them are <code>True</code>.'),
dict(tur='kod', konu=M, ad='Missing Parentheses', soru='<p class="dsq-q">You want the ages from 13 to 19. The operator <code>&amp;</code> is right, so why does the program fail?</p>[[py hata]]\nimport numpy as np\nages = np.array([11, 15, 19, 42])\nprint(ages[ages > 12 & ages < 20])\n[[/py]]',
     cevap='<p><code>&amp;</code> is stronger than <code>&gt;</code> and <code>&lt;</code>. Python works out <code>12 &amp; ages</code> first, and what remains is a chain of two comparisons. A chain needs one answer, true or false, but it gets a whole array.</p><p>Put each condition in parentheses, and you get <code>[15 19]</code>:</p><pre>ages[(ages &gt; 12) &amp; (ages &lt; 20)]</pre>'),
dict(tur='kod', konu=M, ad='View or Copy?', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nimport numpy as np\na = np.array([1, 2, 3, 4])\nb = a[2:]\nc = a[2:].copy()\nb[0] = 30\nc[1] = 40\nprint(a)\n[[/py]]',
     cevap='<pre>[ 1  2 30  4]</pre><p><code>b</code> is a view, so the change shows up in <code>a</code>. <code>c</code> is a separate array, and writing 40 into it does nothing to <code>a</code>.</p>'),
dict(tur='iz', konu=M, ad='Assigning through a Mask', soru='<p class="dsq-q">Which elements are in the array after each step?</p>',
     kod='[[iz]]\nimport numpy as np\na = np.arange(6)  #: Six elements, from 0 to 5.\neven = a % 2 == 0  #: <code>True</code> wherever the number is even.\na[even] = -1  #: Only the even elements change.\na = a[a > 0]  #: The positive ones go into a new array.\nprint(a.sum())\n[[/iz]]'),
dict(tur='mc', konu=I, ad='Which Axis?', soru='<p class="dsq-q">The array <code>a</code> has shape (5, 3). What is the shape of <code>a.sum(axis=0)</code>?</p>',
     sik=['(5,)', '(3,)', '(5, 1)', '(1, 5)'], dogru=1,
     neden='The axis you name disappears. <code>axis=0</code> removes the 5 and leaves one total for each column.'),
dict(tur='kod', konu=I, ad='Seats in a Theatre', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nimport numpy as np\nseats = np.arange(10, 22)\nseats = seats.reshape(3, 4)\nprint(seats[1])\nprint(seats[:, -1])\nprint(seats[:2, 0])\n[[/py]]',
     cevap='<pre>[14 15 16 17]\n[13 17 21]\n[10 14]</pre><ul><li>The rows start with 10, 14 and 18.</li><li>One index picks a whole row, here the second.</li><li><code>[:, -1]</code> is the last seat of every row.</li><li><code>[:2, 0]</code> is the first seat of the first two rows.</li></ul>'),
dict(tur='klasik', konu=I, ad='Two Kinds of Multiplication', soru='<p class="dsq-q">How do <code>a * b</code> and <code>a @ b</code> differ for two-dimensional arrays?</p>[[py]]\nimport numpy as np\na = np.array([[1, 2], [3, 4]])\nb = np.array([[10, 0], [0, 10]])\nprint(a * b)\nprint(a @ b)\n[[/py]]',
     cevap='<p><code>*</code> multiplies the elements that are in the same place. <code>@</code> is the matrix product: each row of the first array is multiplied by each column of the second, and the products are added.</p>'),
dict(tur='mc', konu=B, ad='Shapes That Fit', soru='<p class="dsq-q">Which two shapes do <strong>not</strong> fit under the broadcasting rule?</p>',
     sik=['(4, 3) and (3,)', '(4, 3) and (4, 1)', '(1, 3) and (4, 1)', '(4, 3) and (4,)'], dogru=3,
     neden='From the right, 3 meets 4. They are not equal, and neither of them is 1.'),
dict(tur='klasik', konu=B, ad='Distance from the Average', yan=True, soru='<p class="dsq-q">In <code>m</code>, rows are students and columns are exams. How do you find how far each mark is from that student\'s own average?</p>',
     cevap='[[py]]\nimport numpy as np\nm = np.array([[70, 80, 90],\n              [50, 60, 40]])\navg = m.mean(axis=1)\nprint(m - avg.reshape(2, 1))\n[[/py]]<p>The averages have shape (2,). They must become a column, (2, 1), before they fit the rows.</p>'),
dict(tur='klasik', konu=R, ad='Why Set a Seed?', soru='<p class="dsq-q">What do you gain by writing <code>default_rng(42)</code> in a simulation? What can you learn by trying other seeds?</p>',
     cevap='<p>The same seed gives the same numbers, so the program always prints the same result. That makes it easier to find bugs and lets other people check your work.</p><p>If different seeds give nearly the same answer, your simulation is large enough. If the answer jumps around, you need more trials.</p>'),
dict(tur='kod', konu=R, ad='Three Coins', soru='<p class="dsq-q">What does this program estimate, and what value would you expect?</p>[[py]]\nimport numpy as np\nrng = np.random.default_rng(3)\na = rng.integers(0, 2, size=(50_000, 3))\nprint((a.sum(axis=1) == 3).mean())\n[[/py]]',
     cevap='<p>It throws three coins 50,000 times and finds how often all three are heads (1). The probability is 1/2 × 1/2 × 1/2 = 0.125.</p>'),
]
