OZET = {
    'sunum': 'Slides for Chapter 14 of Programming with Python: reading, filtering, grouping and merging tables with pandas, missing data, and Matplotlib charts.',
    'not': 'Lecture notes for Chapter 14 of Programming with Python: pandas tables, grouping, missing values and Matplotlib charts, with examples that run in your browser.',
    'soru': 'Study questions for Chapter 14 of Programming with Python: DataFrames, filtering, groupby, missing data and choosing the right chart, all with answers.',
}
KONULAR = ['DataFrames', 'Selecting and filtering', 'Grouping and merging', 'Missing data', 'Charts', 'A small analysis']

TABLE = '''import pandas as pd

df = pd.DataFrame({
    "city": ["Leeds", "York", "Leeds", "Bath", "York"],
    "item": ["coffee", "scone", "tea", "scone", "tea"],
    "count": [12, 30, 25, 40, 10],
    "price": [3.2, 2.5, 2.0, 2.4, 2.2],
})
'''
CSV = '''from pathlib import Path
import pandas as pd

Path("weather.csv").write_text("""day,city,temp,rain
Mon,Bergen,8,12.5
Tue,Bergen,7,20.0
Wed,Bergen,,6.1
Mon,Oslo,3,0.0
Tue,Oslo,1,2.4
Wed,Oslo,5,0.0
""", encoding="utf8")
'''

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Reading a table</strong><p>Load a CSV file into a DataFrame and check what is in it.</p></div>
  <div class="ds-deck__card"><strong>Selecting and grouping</strong><p>Choose rows and columns, filter by a condition, summarise by group, and join two tables.</p></div>
  <div class="ds-deck__card"><strong>Missing data</strong><p>Find empty values and judge what happens when you drop or fill them.</p></div>
  <div class="ds-deck__card"><strong>Charts</strong><p>Choose a chart that answers the question, and draw it with Matplotlib.</p></div>
</div>'''),
('DataFrames', 'Two New Libraries', '', '''
<ul>
  <li><strong>pandas</strong> works with tables: rows, columns and mixed types.</li>
  <li><strong>Matplotlib</strong> draws charts.</li>
  <li>Both are built on NumPy. Install them with <code>pip install pandas matplotlib</code></li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Word</th><th>Meaning</th></tr></thead>
  <tbody>
    <tr><td><strong>DataFrame</strong></td><td>A two-dimensional table whose columns have names</td></tr>
    <tr><td><strong>Series</strong></td><td>One column: values of one type, with an index</td></tr>
    <tr><td><strong>Index</strong></td><td>The labels of the rows; 0, 1, 2, … unless you choose others</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">The usual short names: <code>import pandas as pd</code>, <code>import matplotlib.pyplot as plt</code></div>'''),
('DataFrames', 'A Table from a Dictionary', '', '[[py]]\n' + TABLE + '''print(df)
print(df.shape)
[[/py]]
<ul style="margin-top:8px">
  <li>Each key becomes a column name, and each list becomes a column.</li>
  <li>The numbers 0 to 4 on the left are the index. They are not part of the data.</li>
</ul>'''),
('DataFrames', 'Reading a File and Looking Around', '', '''
<pre class="is-tight">day,city,temp,rain
Mon,Bergen,8,12.5
Tue,Bergen,7,20.0
Wed,Bergen,,6.1</pre>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Command</th><th>What it tells you</th></tr></thead>
  <tbody>
    <tr><td><code>df = pd.read_csv("weather.csv")</code></td><td>Reads the file into a table</td></tr>
    <tr><td><code>df.head(3)</code></td><td>The first three rows</td></tr>
    <tr><td><code>df.shape</code></td><td>How many rows and columns there are</td></tr>
    <tr><td><code>df.dtypes</code></td><td>The type of each column</td></tr>
    <tr><td><code>df.describe()</code></td><td>Mean, smallest, largest and more for the number columns</td></tr>
    <tr><td><code>df.isna().sum()</code></td><td>How many values are missing in each column</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Do this before anything else. If a column of numbers has the type <code>object</code> or <code>str</code>, there is text hiding in it.</div>'''),
('Selecting and filtering', 'Columns, Old and New', '', '[[py]]\n' + TABLE + '''df["total"] = df["count"] * df["price"]
print(df[["city", "total"]])
print(round(df["total"].sum(), 2))
[[/py]]
<ul style="margin-top:8px">
  <li>One name gives you a Series. A list of names, as in <code>df[["city", "total"]]</code>, gives a smaller table.</li>
  <li>Arithmetic applies to the whole column, exactly as it does with arrays.</li>
</ul>'''),
('Selecting and filtering', 'Filtering and Sorting Rows', '', '[[py]]\n' + TABLE + '''print(df[df["count"] > 20])
print(df.sort_values("price", ascending=False).head(2))
[[/py]]
<ul style="margin-top:8px">
  <li>This is the mask from Chapter 13. Join conditions with <code>&amp;</code> and <code>|</code>.</li>
  <li>The rows that remain keep their old index numbers.</li>
</ul>'''),
('Selecting and filtering', 'loc and iloc', '', '[[py]]\n' + TABLE + '''print(df.loc[df["item"] == "scone", "count"])
print(df.iloc[0, 2], df.iloc[-1, 0])
[[/py]]
<ul style="margin-top:8px">
  <li><code>loc[rows, columns]</code> selects by label or by mask.</li>
  <li><code>iloc[rows, columns]</code> selects by position.</li>
  <li>To change values, use a single <code>loc</code>: <code>df.loc[mask, "count"] = 0</code></li>
</ul>'''),
('Grouping and merging', 'What groupby Does', '', '''
<div class="ds-deck__figure">[[akis]]Split / by city > Apply / sum of each group > Combine / one result[[/akis]]</div>
[[py]]
''' + TABLE + '''print(df.groupby("city")["count"].sum())
[[/py]]'''),
('Grouping and merging', 'Several Summaries at Once', '', '[[py]]\n' + TABLE + '''print(df.groupby("item").agg(
    sold=("count", "sum"),
    mean_price=("price", "mean"),
))
[[/py]]
<ul style="margin-top:8px">
  <li>In <code>agg</code> you name the new column and say where it comes from and how to summarise it.</li>
  <li><code>value_counts</code> tells you how often each value appears.</li>
</ul>'''),
('Grouping and merging', 'Joining Two Tables', '', '''
[[py]]
import pandas as pd

sales = pd.DataFrame({
    "city": ["Leeds", "York", "Leeds", "Bath"],
    "count": [12, 30, 25, 40]})
shops = pd.DataFrame({
    "city": ["Leeds", "York"],
    "manager": ["Emma", "Tom"]})
print(sales.merge(shops, on="city", how="left"))
[[/py]]
<ul style="margin-top:8px">
  <li><code>on</code> names the column that both tables share. Rows with the same city are matched.</li>
  <li><code>how="left"</code> keeps every row of the left table. Bath has no match, so it gets <code>NaN</code>.</li>
  <li>Leave out <code>how</code>, and only cities found in both tables survive. Bath would disappear.</li>
</ul>'''),
('Missing data', 'Empty Values', '', '''
[[py]]
import pandas as pd

s = pd.Series([14.0, 12.0, None, 6.0])
print(s.isna().sum(), "missing")
print(s.mean())
print(s.fillna(0).mean())
print(len(s.dropna()))
[[/py]]
<ul style="margin-top:12px">
  <li>A missing value appears as <code>NaN</code>. Methods such as <code>mean</code> and <code>sum</code> skip it.</li>
  <li><code>fillna</code> replaces missing values and <code>dropna</code> removes them.</li>
  <li>Filling with 0 pulled the average from 10.7 down to 8. A temperature that nobody measured is not a temperature of zero.</li>
</ul>'''),
('Charts', 'Which Chart Answers Your Question?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Question</th><th>Chart</th><th>Command</th></tr></thead>
  <tbody>
    <tr><td>How did it change over time?</td><td>Line</td><td><code>ax.plot(x, y)</code></td></tr>
    <tr><td>Which group is larger?</td><td>Bar</td><td><code>ax.bar(name, value)</code></td></tr>
    <tr><td>Are two quantities related?</td><td>Scatter</td><td><code>ax.scatter(x, y)</code></td></tr>
    <tr><td>How are the values spread?</td><td>Histogram</td><td><code>ax.hist(x, bins=20)</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Give every chart a title and name the axes, with units.</li>
  <li>Start the vertical axis of a bar chart at 0. If you do not, small differences look huge.</li>
</ul>'''),
('Charts', 'A Line Chart', '', '''
[[py yan grafik="Two lines from January to June; Oslo is colder than Bergen in winter and a little warmer in May and June."]]
import matplotlib.pyplot as plt

month = ["Jan", "Feb", "Mar",
         "Apr", "May", "Jun"]
bergen = [2, 2, 4, 7, 11, 14]
oslo = [-3, -3, 1, 6, 12, 16]

fig, ax = plt.subplots()
ax.plot(month, bergen, marker="o",
        label="Bergen")
ax.plot(month, oslo, marker="s",
        label="Oslo")
ax.set_ylabel("Temperature (°C)")
ax.set_title("Made-up data")
ax.legend()
plt.show()
[[/py]]
<ul style="margin-top:12px">
  <li><code>fig</code> is the whole picture; <code>ax</code> is the area you draw on.</li>
  <li>The <code>label</code> of each line appears in the box that <code>legend</code> adds. <code>marker</code> sets the symbol for the points.</li>
</ul>'''),
('Charts', 'A Scatter Chart', '', '''
[[py yan grafik="Marks rise as the hours of study increase; the points form a wide band that goes up to the right."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(5)
hours = rng.uniform(0, 10, 60)
noise = rng.normal(0, 8, 60)
mark = 40 + 5 * hours + noise
fig, ax = plt.subplots()
ax.scatter(hours, mark)
ax.set_title("Made-up data")
ax.set_xlabel("Study (hours)")
ax.set_ylabel("Mark")
plt.show()
r = np.corrcoef(hours, mark)
print(round(r[0, 1], 2))
[[/py]]
<ul style="margin-top:12px">
  <li>Each point is one student. The data were made with random numbers.</li>
  <li>The correlation <code>r[0, 1]</code>, between −1 and 1, measures how well a straight line fits. It says nothing about causes.</li>
</ul>'''),
('Charts', 'A Histogram, Saved to a File', '', '''
[[py yan grafik="Heights of 500 people; a bell-shaped spread with the tallest bars at about 170 and 175 cm."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(3)
height = rng.normal(170, 8, 500)

fig, ax = plt.subplots()
ax.hist(height, bins=20,
        edgecolor="white")
ax.set_xlabel("Height (cm)")
ax.set_ylabel("People")
ax.set_title("Made-up data")
fig.savefig("heights.png")
plt.show()
[[/py]]
<ul style="margin-top:12px">
  <li><code>bins</code> is the number of equal intervals. Each bar counts the values that fall into one of them.</li>
  <li><code>savefig</code> writes the chart to a file. Put it before <code>show</code>.</li>
</ul>'''),
('A small analysis', 'From File to Chart', '', '''
<div class="ds-deck__figure">[[akis]]Read / read_csv > Check / isna, dtypes > Clean / dropna, fillna > Summarise / groupby > Draw / bar[[/akis]]</div>
[[py yan grafik="Total rain by city: Bergen 38.6 mm, Oslo 2.4 mm."]]
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "city": ["Bergen"] * 3
            + ["Oslo"] * 3,
    "rain": [12.5, 20.0, 6.1,
             0.0, 2.4, 0.0]})
t = df.groupby("city")["rain"].sum()
fig, ax = plt.subplots()
ax.bar(t.index, t.values)
ax.set_ylabel("Rain (mm)")
ax.set_title("Rain in three days")
plt.show()
[[/py]]
<ul style="margin-top:8px">
  <li>Nothing is missing in the rain column, so this time no row has to go.</li>
  <li><code>t.index</code> holds the city names and <code>t.values</code> the totals.</li>
</ul>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>A DataFrame is a table with named columns, and each column is a Series.</li>
  <li>After reading a file, check its size, its types and its missing values.</li>
  <li>Filter rows with a mask. Select by label with <code>loc</code> and by position with <code>iloc</code>.</li>
  <li><code>groupby</code> splits the rows, summarises each group and puts the results together.</li>
  <li><code>merge</code> joins two tables that share a column.</li>
  <li>Dropping and filling missing values both change the result, so say which one you did.</li>
  <li>Let the question decide the chart.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>pandas developers, <em>10 minutes to pandas</em>, pandas.pydata.org/docs.</li>
  <li>Matplotlib developers, <em>Quick start guide</em>, matplotlib.org/stable.</li>
  <li>W. McKinney, <em>Python for Data Analysis</em>, 3rd ed., O'Reilly, 2022.</li>
</ul>'''),
]

GIRIS = 'This last chapter puts the whole course to work. We take data from a file, look for problems, summarise it and draw a chart, which is what many people use Python for every day. The tables are handled by pandas and the charts by Matplotlib. At the end we follow one small data set from the raw file to an answer. If you run the examples on the web page, the first one takes longer than usual, because the browser has to download both libraries.'
CIKTILAR = [
    ('Reading a table', 'Load a CSV file into a DataFrame and check its size, its types and its missing values.'),
    ('Selecting and grouping', 'Choose rows and columns, filter by a condition, summarise by group with <code>groupby</code>, and join two tables with <code>merge</code>.'),
    ('Missing data', 'Find missing values and explain how dropping or filling them affects a result.'),
    ('Charts', 'Pick a chart that suits the question and draw a readable one with Matplotlib, and save it to a file.'),
]
NOT = [
('Tables with pandas', '''
<h3>DataFrame and Series</h3>
<p>All the elements of a NumPy array have the same type. Real tables are not like that: one column holds names, another dates, a third prices. pandas was written for exactly this kind of data. Like Matplotlib, it does not come with Python, and you can install both with <code>pip install pandas matplotlib</code>.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 14.1</span>
<p>A <strong>DataFrame</strong> is a two-dimensional table whose columns have names. Each column is a <strong>Series</strong>. The labels of the rows are called the <strong>index</strong>.</p></div>
<p>For a small table you can start from a dictionary. The keys become the column names, and the lists become the columns:</p>
[[py]]
''' + TABLE + '''print(df)
print(df.shape)
[[/py]]
<p>Look at the numbers from 0 to 4 on the left. They are not data. They are the index, which pandas makes for you if you do not supply one.</p>
<h3>Reading a CSV file</h3>
<p>In Chapter 9 we read CSV files line by line and converted the numbers ourselves. <code>read_csv</code> does all of that in one call: it takes the column names from the first line and recognises which columns are numbers. The program below first writes a small file, so that there is something to read.</p>
[[py]]
''' + CSV + '''
df = pd.read_csv("weather.csv")
print(df.head(3))
print(df.dtypes)
[[/py]]
<p>Three double quotation marks start and end a string that runs over several lines; here it holds the whole file. Nobody measured the temperature in Bergen on Wednesday, and the empty field has become <code>NaN</code>, short for "not a number". Since <code>NaN</code> is a kind of decimal, the whole column is now <code>float64</code>. That is why you see 8.0 where the file says 8.</p>
<p>Columns of text have the type <code>object</code>, or <code>str</code> from pandas 3 onwards. If you see one of these where you expected numbers, something in that column could not be read as a number. Files from countries that use a decimal comma are a common example. They often have semicolons between the fields, and you can read them with <code>pd.read_csv(name, sep=";", decimal=",")</code>.</p>
<h3>A first look</h3>
<p>Before you calculate anything, get to know the table. Table 14.1 lists the commands to start with.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 14.1: What to look at in a new table.</caption>
<thead><tr><th scope="col">Command</th><th scope="col">What it tells you</th></tr></thead><tbody>
<tr><th scope="row"><code>df.shape</code></th><td>The number of rows and columns</td></tr>
<tr><th scope="row"><code>df.head()</code></th><td>The first five rows</td></tr>
<tr><th scope="row"><code>df.dtypes</code></th><td>The type of each column</td></tr>
<tr><th scope="row"><code>df.isna().sum()</code></th><td>How many values are missing in each column</td></tr>
<tr><th scope="row"><code>df.describe()</code></th><td>A summary of the number columns</td></tr>
<tr><th scope="row"><code>df["city"].unique()</code></th><td>The different values in a column</td></tr>
</tbody></table></div>
<p>How does <code>df.isna().sum()</code> work? <code>isna</code> puts <code>True</code> or <code>False</code> in every cell, and <code>sum</code> then counts the <code>True</code> values in each column, as it did with masks.</p>
<p>These checks take a few seconds and can save you hours. Perhaps <code>describe</code> shows that the oldest customer is 340. Perhaps <code>unique</code> lists both "York" and "york". It is much better to learn this now than after you have drawn your conclusions.</p>
<p>One detail may puzzle you. The standard deviation (<code>std</code>) in <code>describe</code> is slightly larger than the one NumPy gives for the same numbers. pandas divides the sum of squares by n − 1, while NumPy divides by n unless you tell it otherwise.</p>
'''),
('Selecting, filtering and sorting', '''
<h3>Columns</h3>
<p>Write a column name in square brackets and you get that column as a Series. Write a list of names and you get a smaller DataFrame. If you assign to a name that does not exist yet, pandas adds a new column:</p>
[[py]]
''' + TABLE + '''df["total"] = df["count"] * df["price"]
print(df[["city", "total"]])
print("Sum:", round(df["total"].sum(), 2))
[[/py]]
<h3>Rows</h3>
<p>Filtering works like the masks of the last chapter. A comparison gives one true or false value per row, and only the rows with <code>True</code> are kept:</p>
[[py]]
''' + TABLE + '''print(df[df["count"] > 20])
print(df[(df["city"] == "York") & (df["item"] == "tea")])
[[/py]]
<p>The rows that survive keep their old index numbers, so the first result starts at 1 and the second shows only a 4. If that bothers you, <code>reset_index(drop=True)</code> numbers them again from 0.</p>
<p>With <code>loc</code> you choose rows and columns together: a mask or a label for the rows, a name for the column. <code>iloc</code> does the same with positions. Watch out for slices: <code>df.iloc[0:2]</code> gives two rows, as you would expect, but <code>df.loc[0:2]</code> includes the last label and gives the rows labelled 0, 1 and 2. To sort, call <code>sort_values</code>, which returns a new table and leaves the old one alone:</p>
[[py]]
''' + TABLE + '''print(df.loc[df["item"] == "scone", "count"])
print(df.iloc[0, 2])
print(df.sort_values("price", ascending=False).head(2))
[[/py]]
<p>We chose a single column in the first call, so the result is a Series. Its index is on the left and its values are on the right. The last line of the printout gives the name of the column and its type.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Trying to change a filtered table, as in <code>df[df["count"] &gt; 20]["price"] = 0</code>. The first pair of brackets makes a new, temporary table. Your change goes into that one and is lost. Do it in a single step: <code>df.loc[df["count"] &gt; 20, "price"] = 0</code>.</p></div>
'''),
('Grouping and merging', '''
<h3>A summary for each group</h3>
<p>Many questions about data contain the word "each". How much did each city sell? What was the average mark in each class? <code>groupby</code> answers them in three steps: it splits the rows by the values of a column, applies a summary to each group, and combines the results.</p>
<figure class="nt-fig">[[akis]]Split / by city > Apply / sum of each group > Combine / one result[[/akis]]<figcaption>Figure 14.1: Split, apply, combine.</figcaption></figure>
[[py]]
''' + TABLE + '''print(df.groupby("city")["count"].sum())
[[/py]]
<p>The result is a Series, and the cities have become its index, in alphabetical order. You did the same job in Chapter 8 with a dictionary, adding to the value of a key on every pass through a loop.</p>
<p>When you want more than one summary, use <code>agg</code>. The name on the left of each equals sign will be the new column. On the right, a tuple says which column to use and what to do with it.</p>
[[py]]
''' + TABLE + '''summary = df.groupby("item").agg(
    sold=("count", "sum"),
    mean_price=("price", "mean"),
)
print(summary)
print(df["city"].value_counts())
[[/py]]
<p>The last line uses <code>value_counts</code>, which counts how often each value occurs and puts the most common first. It is a quick way to get to know a column.</p>
<h3>Joining two tables</h3>
<p>The facts you need are often in two places. Here the sales are in one table and the managers of the shops in another. Both have a column with the city, and <code>merge</code> uses it to match the rows:</p>
[[py]]
import pandas as pd

sales = pd.DataFrame({
    "city": ["Leeds", "York", "Leeds", "Bath"],
    "count": [12, 30, 25, 40]})
shops = pd.DataFrame({
    "city": ["Leeds", "York"],
    "manager": ["Emma", "Tom"]})
print(sales.merge(shops, on="city", how="left"))
print(len(sales.merge(shops, on="city")), "rows")
[[/py]]
<p>Emma appears twice, because Leeds has two rows of sales. Bath is not in the second table. With <code>how="left"</code> every row of the left table is kept, so Bath stays and its manager is <code>NaN</code>. Without that option, <code>merge</code> keeps only the cities that both tables have, and we are down to 3 rows. Nothing warns you about the lost one, so make it a habit to compare the number of rows before and after.</p>
'''),
('Missing data', '''
<p>Real data has holes in it. A sensor broke, someone skipped a question, a record was deleted. pandas marks these places with <code>NaN</code> and leaves them out when it calculates a sum or a mean.</p>
[[py]]
import pandas as pd

s = pd.Series([14.0, 12.0, None, 6.0])
print(s.isna().sum(), "missing")
print("Skipping the gap:", round(s.mean(), 2))
print("Filling with 0  :", s.fillna(0).mean())
print("Values left     :", len(s.dropna()))
[[/py]]
<p>Two different averages from the same data! If these are temperatures, filling the gap with 0 is simply wrong, because zero degrees is a real measurement and nobody made it. In a table of sales, however, an empty box under "returns" may well mean that nothing came back, and then 0 is correct. The right choice depends on how the data was collected:</p>
<ul>
<li>If only a few rows have gaps, and the gaps look random, you can remove those rows with <code>dropna</code>.</li>
<li>If you know what an empty value means, write that value with <code>fillna</code>.</li>
<li>If the gaps are mostly in one group, removing them makes that group count for less. At the very least, say so in your report.</li>
</ul>
<p>One more surprise: <code>NaN == NaN</code> is <code>False</code>. You cannot search for missing values with <code>==</code>, so always use <code>isna</code>.</p>
'''),
('Charts with Matplotlib', '''
<h3>A line chart</h3>
<p>A call to <code>plt.subplots()</code> gives you two things. The first, <code>fig</code>, is the whole picture. The second, <code>ax</code>, is the drawing area with its axes, and nearly everything you do goes through it. The temperatures below are invented for the example.</p>
[[py grafik="Two lines from January to June; Oslo is colder than Bergen in winter and a little warmer in May and June."]]
import matplotlib.pyplot as plt

month = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
bergen = [2, 2, 4, 7, 11, 14]
oslo = [-3, -3, 1, 6, 12, 16]

fig, ax = plt.subplots()
ax.plot(month, bergen, marker="o", label="Bergen")
ax.plot(month, oslo, marker="s", label="Oslo")
ax.set_ylabel("Temperature (°C)")
ax.set_title("Average temperature by month (made-up data)")
ax.legend()
plt.show()
[[/py]]
<p>Each call to <code>plot</code> adds one line. The first list goes along the horizontal axis and the second gives the heights. <code>marker</code> chooses the symbol for the points, <code>"o"</code> for a circle and <code>"s"</code> for a square. The names you give as <code>label</code> appear in the box that <code>legend</code> draws.</p>
<p>On your own computer <code>plt.show()</code> opens the chart in a window. If you want a file, write <code>fig.savefig("temperature.png")</code> before that line.</p>
<h3>Choosing a chart</h3>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 14.2: Let the question choose the chart.</caption>
<thead><tr><th scope="col">Question</th><th scope="col">Chart</th><th scope="col">Command</th></tr></thead><tbody>
<tr><th scope="row">How did it change over time?</th><td>Line</td><td><code>ax.plot(x, y)</code></td></tr>
<tr><th scope="row">Which group is larger?</th><td>Bar</td><td><code>ax.bar(name, value)</code></td></tr>
<tr><th scope="row">Are two quantities related?</th><td>Scatter</td><td><code>ax.scatter(x, y)</code></td></tr>
<tr><th scope="row">How are the values spread?</th><td>Histogram</td><td><code>ax.hist(x, bins=20)</code></td></tr>
</tbody></table></div>
<p>A line suggests that there is something between the points. Between March and April there is; between Leeds and York there is not. Use bars for groups that have no natural order.</p>
<h3>A scatter chart</h3>
[[py grafik="Marks rise as the hours of study increase; the points form a wide band that goes up to the right."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(5)
hours = rng.uniform(0, 10, 60)
mark = 40 + 5 * hours + rng.normal(0, 8, 60)

fig, ax = plt.subplots()
ax.scatter(hours, mark)
ax.set_xlabel("Time spent studying (hours)")
ax.set_ylabel("Mark")
ax.set_title("Study time and marks (made-up data)")
plt.show()
print("Correlation:", round(np.corrcoef(hours, mark)[0, 1], 2))
[[/py]]
<p>Each point is one student, and the data come from a random generator. <code>uniform(0, 10, 60)</code> gives 60 numbers between 0 and 10, and the values from <code>normal</code> push the points a little above or below a straight line.</p>
<p>The <strong>correlation</strong> is a number between −1 and 1 that tells you how closely the points follow a straight line. It is positive if the two quantities rise together, negative if one falls while the other rises, and near 0 if there is no straight-line relationship. <code>np.corrcoef</code> returns a table with two rows and two columns, and the number we want is at <code>[0, 1]</code>. Even a high value does not show that one thing causes the other. Both may depend on something you have not measured.</p>
<h3>A histogram</h3>
<p>How are the values of one quantity spread out? Are most of them close together, and are there a few far away? A histogram cuts the range into intervals of equal width, called bins, and counts the values in each. The 500 heights below come from a random generator:</p>
[[py grafik="Heights of 500 people; a bell-shaped spread with the tallest bars at about 170 and 175 cm."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(3)
height = rng.normal(170, 8, 500)

fig, ax = plt.subplots()
ax.hist(height, bins=20, edgecolor="white")
ax.set_xlabel("Height (cm)")
ax.set_ylabel("Number of people")
ax.set_title("Heights of 500 people (made-up data)")
fig.savefig("heights.png")
plt.show()
[[/py]]
<p>Try a few values for <code>bins</code>. With too few, the shape is hidden; with too many, you see mostly random ups and downs. A histogram looks like a bar chart but does a different job. In a bar chart each bar is a separate group, such as a city. In a histogram the horizontal axis is a scale of numbers, and the bars follow one another without a gap.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Leaving the axes without names or units. You know whether 20 means degrees or millimetres, but your reader does not. Another one is a bar chart whose vertical axis does not start at zero, which turns a small difference into a dramatic one.</p></div>
'''),
('A small analysis from start to finish', '''
<p>Let us go back to the weather file and ask two questions. Which city had more rain, and how warm was each of them on average?</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 14.1: Read and check</span>
[[py]]
''' + CSV + '''
df = pd.read_csv("weather.csv")
print(df.shape)
print(df.isna().sum())
[[/py]]
<p>There are six rows, and one temperature is missing. The rain column is complete. If we dropped the whole row, we would also lose the 6.1 mm that fell in Bergen that day. So we keep the row and let the average use the two temperatures we have.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 14.2: Summarise and draw</span>
[[py grafik="Total rain by city: Bergen 38.6 mm, Oslo 2.4 mm."]]
''' + CSV.replace('import pandas as pd', 'import matplotlib.pyplot as plt\nimport pandas as pd') + '''
df = pd.read_csv("weather.csv")
summary = df.groupby("city").agg(
    readings=("temp", "count"),
    temp=("temp", "mean"),
    rain=("rain", "sum"),
)
summary = summary.sort_values("rain", ascending=False)
print(summary.round(1))

fig, ax = plt.subplots()
ax.bar(summary.index, summary["rain"])
ax.set_ylabel("Rain in three days (mm)")
ax.set_title("Rain by city")
plt.show()
[[/py]]
<p>After grouping, the city names are in the index, so <code>summary.index</code> gives the names for the bars. <code>count</code> includes only the values that are present, so the <code>readings</code> column warns the reader that the figure for Bergen rests on two measurements. How much can we conclude? Only something about these three days. Three days cannot tell you what the climate of a city is like.</p></div>
'''),
('Summary', '''
<ul>
<li>A DataFrame is a table with named columns, and <code>read_csv</code> makes one from a file.</li>
<li>Begin by checking the size, the types and the missing values.</li>
<li>Masks filter rows; <code>loc</code> selects by label and <code>iloc</code> by position. Use a single <code>loc</code> when you change values.</li>
<li><code>groupby</code> splits, applies and combines, and <code>agg</code> calculates several summaries together.</li>
<li><code>merge</code> joins two tables on a shared column; <code>how="left"</code> keeps all the rows of the first one.</li>
<li>Find missing values with <code>isna</code>. Think about what they mean before you drop or fill them, and tell your readers what you did.</li>
<li>Use a line for change over time, bars to compare groups, a scatter chart for a relationship and a histogram for a spread of values. Save the result with <code>savefig</code>.</li>
</ul>
<p>In Chapter 1 you wrote a program that printed one line. Now you can read a file, find its problems, summarise it and show the result to other people. The best next step is to find a small data set about something you like, ask it one question, and answer it with the tools you have.</p>
'''),
]
DENE = [
('<p>In the sales table of this chapter, how do you find how much money each city took (count × price)?</p>',
 '[[py]]\n' + TABLE + 'df["total"] = df["count"] * df["price"]\nprint(df.groupby("city")["total"].sum())\n[[/py]]'),
('<p>A column contains 5, NaN and 7. What do <code>sum()</code>, <code>mean()</code> and <code>count()</code> give?</p>',
 '<p>They give 12, 6 and 2. All three skip the missing value, so the mean is 12 / 2.</p>'),
('<p>Which chart would you use to compare the price of milk in five shops? And to show how the price in one shop changed during a year?</p>',
 '<p>Bars for the first, because the shops have no natural order. The second is a change over time, so draw a line.</p>'),
('<p>The type of the "price" column is <code>object</code> and not a number type, and you cannot calculate its mean. What may have happened, and what can you do?</p>',
 '<p>Some values could not be read as numbers. Perhaps the file uses decimal commas, or someone typed "ask in shop". Try the option <code>decimal=","</code> when you read the file. After that, <code>pd.to_numeric(df["price"], errors="coerce")</code> turns whatever is still text into <code>NaN</code>. Count how many values you lose.</p>'),
]
KAYNAK = [
    'pandas developers, <em>10 minutes to pandas</em>, <a href="https://pandas.pydata.org/docs/user_guide/10min.html">pandas.pydata.org</a>.',
    'Matplotlib developers, <em>Quick start guide</em>, <a href="https://matplotlib.org/stable/users/explain/quick_start.html">matplotlib.org</a>.',
    'W. McKinney, <em>Python for Data Analysis</em>, 3rd ed., O\'Reilly, 2022.',
    'J. VanderPlas, <em>Python Data Science Handbook</em>, 2nd ed., O\'Reilly, 2022.',
]

SHORT = 'import pandas as pd\ndf = pd.DataFrame({\n    "name": ["Tom", "Eva", "Max", "Amy"],\n    "group": ["A", "B", "A", "B"],\n    "score": [60, 90, 80, 70]})\n'
F, S, G, E, C = 'DataFrames', 'Selecting and filtering', 'Grouping and merging', 'Missing data', 'Charts'
SORULAR = [
dict(tur='mc', konu=F, ad='One Column', soru='<p class="dsq-q">What does <code>df["score"]</code> give you?</p>',
     sik=['A dictionary with one key', 'A Series with the values of that column', 'A string with the name of that column', 'A copy of the table with all of its rows'], dogru=1,
     neden='One name gives a Series. If you want a DataFrame with a single column, pass a list: <code>df[["score"]]</code>.'),
dict(tur='kod', konu=F, ad='A Very Long Run', yan=True, soru='<p class="dsq-q">Eva ran 21 km in three days. What is this number, and how do you get the right one?</p>[[py]]\nimport pandas as pd\nruns = pd.DataFrame({\n    "day": ["Mon", "Wed", "Sat"],\n    "km": ["4", "6", "11"]})\nprint(runs["km"].sum())\n[[/py]]',
     cevap='<p>The distances are strings, and adding strings joins them: 4, 6 and 11 in a row.</p><p>Convert the column first, and the sum is 21:</p><pre>runs["km"] = runs["km"].astype(int)</pre><p>That is why you look at <code>runs.dtypes</code> before you calculate anything.</p>'),
dict(tur='kod', konu=S, ad='A Filter', yan=True, soru='<p class="dsq-q">Which names are printed?</p>[[py yalniz]]\n' + SHORT + 'x = df[df["score"] >= 70]\nprint(list(x["name"]))\n[[/py]]',
     cevap='<pre>[\'Eva\', \'Max\', \'Amy\']</pre><p>The mask is <code>True</code> for scores of 70 and above. The rows stay in their original order.</p>'),
dict(tur='mc', konu=S, ad='Changing Values', soru='<p class="dsq-q">You want to raise every score below 50 to 50 in the original table. Which line does it?</p>',
     sik=['<code>df[df["score"] &lt; 50]["score"] = 50</code>', '<code>df["score"] &lt; 50 = 50</code>', '<code>df.iloc["score"] = 50</code>', '<code>df.loc[df["score"] &lt; 50, "score"] = 50</code>'], dogru=3,
     neden='A single <code>loc</code> selects the rows and the column together. The first line changes a temporary table and leaves <code>df</code> as it was.'),
dict(tur='klasik', konu=S, ad='Better than Average', soru='<p class="dsq-q">A table has the columns <code>name</code> and <code>score</code>. Write a function <code>above_average(df)</code> that returns a list of the people whose score is higher than the mean.</p>',
     cevap='[[py]]\nimport pandas as pd\ndf = pd.DataFrame({"name": ["Tom", "Eva", "Max", "Amy"],\n                   "score": [60, 90, 80, 70]})\n\ndef above_average(df):\n    mask = df["score"] > df["score"].mean()\n    return list(df.loc[mask, "name"])\n\nprint(above_average(df))\n[[/py]]<p>The mean is 75. Comparing the column with it gives a mask, and <code>loc</code> uses the mask for the rows and the name for the column.</p>'),
dict(tur='kod', konu=S, ad='Position or Label?', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\n' + SHORT + 'x = df.sort_values("score")\nprint(list(x.index))\nprint(x.iloc[3, 0], x.loc[3, "name"])\n[[/py]]',
     cevap='<pre>[0, 3, 2, 1]\nEva Amy</pre><ul><li>Sorting moves the rows, and each row takes its label with it.</li><li><code>iloc[3, 0]</code> is the fourth row as the table stands now. That is Eva, with the highest score.</li><li><code>loc[3, "name"]</code> looks for the label 3, which still belongs to Amy.</li></ul>'),
dict(tur='kod', konu=G, ad='Mean and Maximum', yan=True, soru='<p class="dsq-q">Which values appear for A and B?</p>[[py yalniz]]\n' + SHORT + 'g = df.groupby("group")["score"]\nprint(g.mean())\nprint(g.max())\n[[/py]]',
     cevap='<p>The means are (60 + 80) / 2 = 70 for A and (90 + 70) / 2 = 80 for B.</p><p>The highest scores are 80 for A and 90 for B.</p>'),
dict(tur='klasik', konu=G, ad='Split, Apply, Combine', soru='<p class="dsq-q">What are the three steps of <code>groupby</code>? Explain them with the question "What is the highest score in each group?"</p>',
     cevap='<ul><li><strong>Split:</strong> the rows are divided by the value in the group column.</li><li><strong>Apply:</strong> <code>max</code> is calculated for the scores of each group.</li><li><strong>Combine:</strong> the answers are put into one result, with the group names as its index.</li></ul>'),
dict(tur='kod', konu=G, ad='Counting Rows after a Merge', yan=True, soru='<p class="dsq-q">Which two numbers does this program print?</p>[[py yalniz]]\nimport pandas as pd\na = pd.DataFrame({\n    "id": [1, 2, 3],\n    "name": ["Tom", "Eva", "Max"]})\nb = pd.DataFrame({\n    "id": [1, 3, 4],\n    "score": [60, 80, 90]})\nx = a.merge(b, on="id")\ny = a.merge(b, on="id", how="left")\nprint(len(x), len(y))\n[[/py]]',
     cevap='<pre>2 3</pre><p>Only 1 and 3 are in both tables, so <code>x</code> has two rows.</p><p>With <code>how="left"</code> all three rows of <code>a</code> stay, and the score of Eva is <code>NaN</code>.</p>'),
dict(tur='mc', konu=E, ad='A Gap in the Data', soru='<p class="dsq-q">A Series contains 10, NaN and 20. What does <code>mean()</code> return?</p>',
     sik=['10', '<code>NaN</code>', '15', '30'], dogru=2,
     neden='The missing value is skipped: (10 + 20) / 2 = 15. If it counted as zero, the answer would be 10.'),
dict(tur='klasik', konu=E, ad='Drop or Keep?', soru='<p class="dsq-q">In a survey, most of the people who refused to give their income were rich. What happens if you simply drop those rows?</p>',
     cevap='<p>The average income you calculate will be too low, because the gaps are not random. They are concentrated in one group.</p><p>Report how many answers are missing and warn about the effect. Filling the gaps with the average would not help; it would keep the same error.</p>'),
dict(tur='mc', konu=C, ad='Choosing a Chart', soru='<p class="dsq-q">You have the size and the price of a hundred houses. Which chart shows how the two are related?</p>',
     sik=['A scatter chart', 'A line chart', 'A bar chart', 'A histogram'], dogru=0,
     neden='Each house becomes one point, with its size on one axis and its price on the other.'),
dict(tur='klasik', konu=C, ad='Histogram or Bar Chart?', soru='<p class="dsq-q">How does a histogram differ from a bar chart? What goes wrong if <code>bins</code> is far too small or far too large?</p>',
     cevap='<p>A bar chart compares separate groups. A histogram takes one numerical quantity, divides its range into intervals and counts the values in each.</p><p>With too few bins you cannot see the shape. With too many, each bar holds only a few values, and you are looking at chance.</p>'),
dict(tur='klasik', konu=C, ad='A Misleading Chart', yan=True, soru='<p class="dsq-q">The chart compares how satisfied customers are with two products. Why is it misleading, and how would you repair it?</p>[[py grafik="Two bars; because the vertical axis starts at 95, B looks far taller than A."]]\nimport matplotlib.pyplot as plt\nfig, ax = plt.subplots()\nax.bar(["A", "B"], [96, 98])\nax.set_ylim(95, 99)\nplt.show()\n[[/py]]',
     cevap='<p>The axis starts at 95, so B looks three times as tall as A. The real difference is about 2 per cent.</p><p>Use <code>set_ylim(0, 100)</code>, name the axis and add a title.</p>'),
dict(tur='klasik', konu=C, ad='Ice Cream and Drowning', soru='<p class="dsq-q">In a seaside town, ice cream sales and drowning accidents are strongly correlated. Should the town ban ice cream?</p>',
     cevap='<p>No. Hot weather explains both: people buy more ice cream, and more of them go swimming. Correlation tells you that two things move together. It does not tell you why.</p>'),
dict(tur='klasik', konu=C, ad='Drinks on a Saturday', soru='<p class="dsq-q">On Saturday a café sold 75 coffees, 48 teas, 22 juices and 15 glasses of milk. Write a program that draws these numbers as a bar chart and saves it as <code>drinks.png</code>.</p>',
     cevap='[[py yan grafik="Four bars: 75 coffees, 48 teas, 22 juices and 15 glasses of milk."]]\nimport matplotlib.pyplot as plt\n\ndrink = ["Coffee", "Tea",\n         "Juice", "Milk"]\nsold = [75, 48, 22, 15]\n\nfig, ax = plt.subplots()\nax.bar(drink, sold)\nax.set_ylabel("Number sold")\nax.set_title("Drinks sold on Saturday")\nfig.savefig("drinks.png")\nplt.show()\n[[/py]]'),
]
