OZET = {
    'sunum': 'Slides for Chapter 6 of Programming with Python: indexing and slicing strings, why they cannot change, useful methods, f-string formats, Unicode and accents.',
    'not': 'Lecture notes for Chapter 6 of Programming with Python: string indexes, slices and methods, f-string formats, Unicode, UTF-8 and letters such as é and ß.',
    'soru': 'Study questions for Chapter 6 of Programming with Python: indexes, slices, string methods, f-string formats, Unicode and accented letters, with answers.',
}
KONULAR = ['Indexes and slices', 'Strings cannot change', 'Methods', 'Formatting', 'Unicode', 'Letters beyond English']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Indexes and slices</strong><p>Pick out characters and parts of a string, and know why a string cannot be changed.</p></div>
  <div class="ds-deck__card"><strong>Methods</strong><p>Clean, search, split and join text with the methods that every string has.</p></div>
  <div class="ds-deck__card"><strong>Formatting</strong><p>Use f-strings to line up columns and control how numbers look.</p></div>
  <div class="ds-deck__card"><strong>Unicode</strong><p>Explain how characters are stored, and handle letters such as é and ß.</p></div>
</div>'''),
('Indexes and slices', 'Strings and Indexes', '', '''
<table class="ds-deck__table">
  <tbody>
    <tr><th>Character</th><td><code>p</code></td><td><code>l</code></td><td><code>a</code></td><td><code>n</code></td><td><code>e</code></td><td><code>t</code></td></tr>
    <tr><th>Index</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>
    <tr><th>From the end</th><td>−6</td><td>−5</td><td>−4</td><td>−3</td><td>−2</td><td>−1</td></tr>
  </tbody>
</table>
<div style="margin-top:12px">[[py]]
s = "planet"
print(len(s), s[0], s[3], s[-1])
[[/py]]</div>
<ul style="margin-top:12px">
  <li>A <strong>string</strong> is a row of characters. Each has an <strong>index</strong>, and counting starts at 0.</li>
  <li><code>len</code> gives the number of characters, so the last index is <code>len(s) - 1</code>.</li>
  <li>Negative indexes count from the end.</li>
  <li>If the index does not exist, as in <code>s[6]</code>, you get an <code>IndexError</code>.</li>
</ul>'''),
('Indexes and slices', 'Slicing', '', '''
[[py]]
s = "strawberry"
print(s[0:5])       # indexes 0 to 4
print(s[:5], s[5:])
print(s[-3:])
print(s[::2])       # every second character
print(s[::-1])      # backwards
[[/py]]
<ul style="margin-top:12px">
  <li><code>s[start:stop]</code> begins at start and ends just <strong>before</strong> stop.</li>
  <li>Leave out start to begin at the beginning. Leave out stop to go to the end.</li>
  <li>The third number is the step, and a negative step walks backwards.</li>
  <li>A slice may run past the end. Python simply takes what is there.</li>
</ul>'''),
('Strings cannot change', 'Strings Cannot Be Changed', '', '''
[[py hata]]
s = "cat"
new = "h" + s[1:]
print(new, s)
s[0] = "h"
[[/py]]
<ul style="margin-top:12px">
  <li>Once a string exists, its characters are fixed. The technical word is <strong>immutable</strong>.</li>
  <li>If you need a different text, build a <strong>new</strong> string from pieces of the old one.</li>
  <li>String methods do the same. They leave the original alone and return a new string.</li>
</ul>'''),
('Strings cannot change', 'Walking Through a String', 'Step by step', '''
[[iz]]
word = "tide"  #: The word that we want to turn round.
result = ""  #: We start with an empty string.
for ch in word:  #: The loop takes the characters from left to right.
    result = ch + result  #: The new character goes in front, which makes a new string.
print(result)  #: The letters have come out in the opposite order.
print(result == word)  #: This word is different when read backwards.
[[/iz]]'''),
('Methods', 'Methods You Will Use Often', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Method</th><th>What it returns</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td><code>upper()</code>, <code>lower()</code></td><td>The text in capitals or small letters</td><td><code>"Tom".upper()</code> → <code>"TOM"</code></td></tr>
    <tr><td><code>strip()</code></td><td>The text without spaces at the two ends</td><td><code>" tea ".strip()</code> → <code>"tea"</code></td></tr>
    <tr><td><code>replace(a, b)</code></td><td>The text with every <code>a</code> replaced by <code>b</code></td><td><code>"3,5".replace(",", ".")</code> → <code>"3.5"</code></td></tr>
    <tr><td><code>find(a)</code></td><td>The first index of <code>a</code>, or −1</td><td><code>"river".find("v")</code> → <code>2</code></td></tr>
    <tr><td><code>count(a)</code></td><td>How many times <code>a</code> appears</td><td><code>"banana".count("a")</code> → <code>3</code></td></tr>
    <tr><td><code>startswith(a)</code></td><td><code>True</code> if the text begins with <code>a</code></td><td><code>"notes.txt".startswith("notes")</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">A <strong>method</strong> is a function that belongs to a value. You call it with a dot: <code>value.method(arguments)</code>.</div>'''),
('Methods', 'Cleaning Up Text', '', '''
[[py]]
typed = "  Emma WATTS "
clean = typed.strip()
print("[" + typed + "]", "[" + clean + "]")
typed.lower()                        # the result is lost
print(typed)
print(typed.strip().lower().replace(" ", "."))
[[/py]]
<ul style="margin-top:12px">
  <li>You can chain methods. Each one works on the result of the one before.</li>
  <li>On its own, <code>typed.lower()</code> has no lasting effect. Keep the result: <code>typed = typed.lower()</code></li>
  <li>People type extra spaces without noticing, so clean their answers before you compare them.</li>
</ul>'''),
('Methods', 'Searching and Checking', '', '''
[[py]]
email = "tom@example.org"
at = email.find("@")
print(email[:at], email[at + 1:])
print("example" in email, email.endswith(".com"))
print("1999".isdigit(), "19.99".isdigit(), "Leeds".isalpha())
[[/py]]
<ul style="margin-top:12px">
  <li>Use <code>in</code> to ask whether something is there, and <code>find</code> to ask where it is.</li>
  <li><code>find</code> returns −1 when it finds nothing. In a condition −1 counts as true, so <code>if s.find("x"):</code> is wrong.</li>
  <li><code>isdigit</code> is true only if every character is a digit. A point or a minus sign is not one.</li>
</ul>'''),
('Methods', 'Splitting and Joining', '', '''
[[py]]
line = "Helsinki;Finland;1550"
city, country, year = line.split(";")
print(city, "|", country, "|", year)

for word in "a  short   sentence".split():
    print(word, end="/")
print()
print("-".join(["2026", "12", "29"]))
[[/py]]
<ul style="margin-top:12px">
  <li><code>split(separator)</code> cuts a string into pieces and gives them to you in a <strong>list</strong>. Lists are the subject of Chapter 7.</li>
  <li>With no separator it cuts at spaces, and several spaces in a row count as one.</li>
  <li><code>separator.join(pieces)</code> puts the pieces together again.</li>
</ul>'''),
('Formatting', 'Width and Alignment in f-Strings', '', '''
[[py]]
print(f"{'Item':<10}{'Count':>6}{'Price':>9}")
print(f"{'Bread':<10}{2:>6}{5.8:>9.2f}")
print(f"{'Apples':<10}{12:>6}{3.25:>9.2f}")
print(f"{' THANKS ':*^25}")
[[/py]]
<ul style="margin-top:12px">
  <li>Inside the braces, a colon starts the <strong>format</strong>: <code>{value:format}</code></li>
  <li>The number is the minimum width. <code>&lt;</code> means left, <code>&gt;</code> right and <code>^</code> centre.</li>
  <li>A character before the sign fills the empty space, as the star does in <code>*^25</code>.</li>
  <li>Without a sign, text goes to the left and numbers to the right.</li>
</ul>'''),
('Formatting', 'Formats for Numbers', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Format</th><th>Meaning</th><th>Example</th><th>Result</th></tr></thead>
  <tbody>
    <tr><td><code>.2f</code></td><td>Two digits after the point</td><td><code>f"{2.71828:.2f}"</code></td><td><code>2.72</code></td></tr>
    <tr><td><code>,</code></td><td>Commas between thousands</td><td><code>f"{8900000:,}"</code></td><td><code>8,900,000</code></td></tr>
    <tr><td><code>.1%</code></td><td>Multiply by 100, add a percent sign</td><td><code>f"{0.125:.1%}"</code></td><td><code>12.5%</code></td></tr>
    <tr><td><code>03d</code></td><td>Fill up to three digits with zeros</td><td><code>f"{42:03d}"</code></td><td><code>042</code></td></tr>
    <tr><td><code>b</code></td><td>Binary</td><td><code>f"{5:b}"</code></td><td><code>101</code></td></tr>
  </tbody>
</table>
<div style="margin-top:14px">[[py]]
width, height = 2.5, 4
print(f"{width * height = }")
[[/py]]</div>
<p style="margin-top:10px">Put <code>=</code> after an expression and Python prints the expression too. It is a quick way to check values while you look for a mistake.</p>'''),
('Unicode', 'A Number for Every Character', '', '''
[[py]]
for ch in "Aaé€":
    print(ch, ord(ch), end="   ")
print()
print(chr(66), chr(233), "\\u00e9")
print("Zoe" < "adam", "éclair" < "fudge")
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Unicode</strong> gives a number, called a code point, to the characters of the world's writing systems.</li>
  <li><code>ord</code> turns a character into its number, and <code>chr</code> does the opposite.</li>
  <li>Strings are compared by these numbers. A to Z come before a to z, so <code>"Zoe" &lt; "adam"</code> is true.</li>
  <li><code>é</code> is number 233 and <code>z</code> is only 122, so é comes after z.</li>
</ul>'''),
('Unicode', 'From Characters to Bytes', '', '''
[[py]]
for text in ("cafe", "café", "5 €"):
    data = text.encode("utf-8")
    print(text, len(text), len(data), data)
[[/py]]
<ul style="margin-top:12px">
  <li>Files and networks carry <strong>bytes</strong>, which are numbers from 0 to 255. An <strong>encoding</strong> is the rule that turns code points into bytes.</li>
  <li><strong>UTF-8</strong> is by far the most common. It uses 1 to 4 bytes for a character.</li>
  <li>An English letter takes 1 byte, <code>é</code> takes 2 and <code>€</code> takes 3.</li>
  <li>If you read a file with the wrong encoding, <code>café</code> turns into something like <code>cafÃ©</code>.</li>
</ul>'''),
('Letters beyond English', 'When Two Texts Only Look the Same', '', '''
[[py]]
import unicodedata      # a module: see Chapter 10
a = "café"
b = "cafe\\u0301"        # e followed by a separate accent
print(a, b, a == b, len(a), len(b))
print(a == unicodedata.normalize("NFC", b))
print("ß".upper(), "Straße".lower() == "STRASSE".lower())
print("Straße".casefold() == "STRASSE".casefold())
[[/py]]
<ul style="margin-top:10px">
  <li>An accented letter can be one character or a letter plus an accent. <code>normalize</code> gives both the same form.</li>
  <li>The German <code>ß</code> becomes two letters in capitals, so the length changes.</li>
  <li>To ignore capitals in any language, compare with <code>casefold</code>.</li>
</ul>'''),
('Letters beyond English', 'Sorting Words with Accents', '', '''
[[py]]
import unicodedata

def plain(text):
    result = ""
    for ch in unicodedata.normalize("NFD", text.casefold()):
        if not unicodedata.combining(ch):
            result += ch
    return result

words = ["zebra", "éclair", "Banana", "apple"]
print(sorted(words))
print(sorted(words, key=plain))
[[/py]]
<ul style="margin-top:10px">
  <li><code>sorted</code> puts a list in order, normally by code point. With <code>key</code> it compares the results of a function instead.</li>
</ul>'''),
('Letters beyond English', 'Putting It Together: A Web Address', '', '''
[[py]]
import unicodedata

def slug(title):
    result = ""
    for ch in unicodedata.normalize("NFD", title.lower()):
        if ch.isalnum():
            result += ch
        elif not unicodedata.combining(ch) and not result.endswith("-"):
            result += "-"
    return result.strip("-")

print(slug("Crème Brûlée: The 10-Minute Version!"))
[[/py]]
<p style="margin-top:10px">Letters and digits are kept and accents are dropped. Anything else becomes a hyphen, but never two in a row. Many websites make their page addresses in this way.</p>'''),
('Summary', 'Summary', '', '''
<ul>
  <li>Indexes start at 0 and negative ones count from the end. The slice <code>s[a:b]</code> stops before <code>b</code>.</li>
  <li>A string cannot be changed. Methods give you a new one, so keep the result.</li>
  <li><code>strip</code>, <code>replace</code>, <code>find</code>, <code>split</code> and <code>join</code> do most everyday jobs.</li>
  <li><code>{value:format}</code> sets width, alignment and number of digits.</li>
  <li>Unicode numbers the characters, and UTF-8 turns the numbers into bytes.</li>
  <li>Accents, <code>ß</code> and sorting need extra care: use <code>normalize</code>, <code>casefold</code> and a <code>key</code>.</li>
</ul>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>Text Sequence Type: str</em>, docs.python.org/3/library/stdtypes.html.</li>
  <li>Python Software Foundation, <em>Unicode HOWTO</em>, docs.python.org/3/howto/unicode.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Names, messages, web pages, file names: a large part of the data in everyday programs is text. So far we have only printed strings and read them. In this chapter we look inside them. You will learn to pick out characters and slices, and to clean, search and split text with methods. Then we use f-strings to print tidy tables. The last part explains what a character really is to a computer, and what to do with letters that English does not have.'
CIKTILAR = [
    ('Indexes and slices', 'Get a character with an index and part of a string with a slice.'),
    ('Strings cannot change', 'Explain why a string cannot be changed, and build the text you need as a new string.'),
    ('Methods', 'Use <code>strip</code>, <code>replace</code>, <code>find</code>, <code>split</code>, <code>join</code> and other common methods.'),
    ('Formatting', 'Set the width, alignment and number of digits in an f-string.'),
    ('Unicode', 'Tell a code point from the bytes that store it, and compare and sort words with accented letters.'),
]
NOT = [
('Indexes and slices', '''
<h3>Getting one character</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 6.1</span>
<p>A <strong>string</strong> is a sequence of characters, which means that the characters stand in a fixed order. The position of a character is its <strong>index</strong>.</p></div>
<p>Programmers count from 0. The first character of <code>s</code> is <code>s[0]</code>, the second is <code>s[1]</code>, and so on. You can also count from the other end with negative numbers, where <code>s[-1]</code> is the last character. The function <code>len</code> tells you how many characters there are.</p>
[[py]]
s = "planet"
print(len(s))
print(s[0], s[3])
print(s[-1], s[-2])
print(s[len(s) - 1])
[[/py]]
<p>There are six characters, but the largest index is 5. This catches everybody at some point. If you ask for number 6, Python stops:</p>
[[py hata]]
s = "planet"
print(s[6])
[[/py]]
<p>Some languages have a special type for a single character. Python does not; <code>s[0]</code> is just a very short string.</p>
<h3>Getting a slice</h3>
<p>Two numbers with a colon between them give you a part of the string, called a <strong>slice</strong>. The slice <code>s[start:stop]</code> includes the character at start but not the one at stop. That may feel odd, but it has two advantages. The length of the slice is simply stop minus start, and <code>s[:k]</code> and <code>s[k:]</code> always fit together with nothing lost and nothing repeated.</p>
[[py]]
s = "strawberry"
print(s[0:5])
print(s[:5])
print(s[5:])
print(s[-3:])
print(s[:5] + s[5:] == s)
[[/py]]
<p>As you see, you can leave out either number. Without a start, the slice begins at the beginning; without a stop, it runs to the end. Slices are also more forgiving than indexes. <code>"planet"[2:100]</code> is no error; you get <code>"anet"</code>, because that is all there is.</p>
<p>A third number sets the step. A step of 2 takes every second character, and a step of −1 reads the string backwards:</p>
[[py]]
s = "strawberry"
print(s[::2])
print(s[::-1])
word = "level"
print(word == word[::-1])
[[/py]]
<p>The last line asks whether a word reads the same in both directions. Such a word is called a palindrome.</p>
'''),
('Strings cannot change', '''
<h3>What immutable means</h3>
<p>You can read any character of a string, but you cannot replace it. Strings are <strong>immutable</strong>. If you try to assign to an index, you get a <code>TypeError</code>:</p>
[[py hata]]
s = "cat"
s[0] = "h"
[[/py]]
<p>So how do you turn a cat into a hat? You make a new string out of parts of the old one. You may even give it the same name:</p>
[[py]]
s = "cat"
old = s
s = "h" + s[1:]
print(s, old)
[[/py]]
<p>No string was changed here. The name <code>s</code> moved to a new string, while <code>old</code> still refers to the first one. This makes strings safe to share: no other part of the program can alter a text behind your back. The lists in Chapter 7 behave differently, and there you will have to be more careful.</p>
<h3>Walking through the characters</h3>
<p>A <code>for</code> loop takes the characters one at a time, from left to right. Many small tasks follow the same pattern. Start with an empty result, look at each character, and add to the result when you need to.</p>
[[py]]
def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

def digits_only(text):
    result = ""
    for ch in text:
        if ch in "0123456789":
            result += ch
    return result

print(count_vowels("An Orange Umbrella"))
print(digits_only("+44 (0)20 7946 0123"))
[[/py]]
<p>Sometimes you need the position as well as the character. Then loop over <code>range(len(text))</code>. The next function compares two words letter by letter and counts the places where they differ:</p>
[[py]]
def differences(a, b):
    count = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            count += 1
    return count

print(differences("house", "mouse"), differences("cold", "warm"))
[[/py]]
<p>The function expects two words of the same length. What would happen if <code>b</code> were shorter? At some point <code>b[i]</code> would ask for a character that is not there, and the program would stop with an <code>IndexError</code>.</p>
'''),
('String methods', '''
<h3>Calling a method</h3>
<p>A <strong>method</strong> is a function that belongs to a value. You write the value, a dot and the name of the method, as in <code>"tom".upper()</code>. No string method ever changes the string it is called on. It returns a new value and leaves the rest to you.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 6.1: String methods that you will use often.</caption>
<thead><tr><th scope="col">Method</th><th scope="col">What it returns</th><th scope="col">Example</th></tr></thead><tbody>
<tr><th scope="row"><code>upper()</code>, <code>lower()</code></th><td>The text in capitals or in small letters</td><td><code>"Tom".lower()</code> → <code>"tom"</code></td></tr>
<tr><th scope="row"><code>strip()</code></th><td>The text without spaces at the ends</td><td><code>" tea ".strip()</code> → <code>"tea"</code></td></tr>
<tr><th scope="row"><code>replace(a, b)</code></th><td>The text with every <code>a</code> replaced by <code>b</code></td><td><code>"3,5".replace(",", ".")</code> → <code>"3.5"</code></td></tr>
<tr><th scope="row"><code>find(a)</code></th><td>The first index of <code>a</code>, or −1</td><td><code>"river".find("v")</code> → <code>2</code></td></tr>
<tr><th scope="row"><code>count(a)</code></th><td>How many times <code>a</code> appears</td><td><code>"banana".count("a")</code> → <code>3</code></td></tr>
<tr><th scope="row"><code>startswith(a)</code>, <code>endswith(a)</code></th><td><code>True</code> if the text begins or ends with <code>a</code></td><td><code>"photo.jpg".endswith(".jpg")</code> → <code>True</code></td></tr>
<tr><th scope="row"><code>isdigit()</code>, <code>isalpha()</code></th><td><code>True</code> if there are only digits, or only letters</td><td><code>"1999".isdigit()</code> → <code>True</code></td></tr>
<tr><th scope="row"><code>split(separator)</code></th><td>A list of the pieces</td><td><code>"a;b".split(";")</code> → <code>['a', 'b']</code></td></tr>
<tr><th scope="row"><code>separator.join(list)</code></th><td>The pieces joined into one string</td><td><code>"-".join(["a", "b"])</code> → <code>"a-b"</code></td></tr>
</tbody></table></div>
<p>There are two more methods for capitals. <code>capitalize</code> gives a capital to the first letter of the text only, and <code>title</code> gives one to every word. Both turn the other letters into small ones, so <code>"emma WATTS".title()</code> is <code>"Emma Watts"</code>.</p>
<h3>Cleaning up</h3>
<p>People do not type exactly what you expect. They add spaces, and they use capitals where you did not. You can chain methods to deal with this, and each one works on what the previous one returned:</p>
[[py girdi="  YES "]]
answer = input("Shall we go on? ")
if answer.strip().lower() == "yes":
    print("On we go")
else:
    print("Stopping here")
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Calling a method and throwing the result away. The line <code>name.strip()</code> does not clean <code>name</code>. It creates a clean copy that nobody keeps. Write <code>name = name.strip()</code>.</p></div>
<h3>Searching</h3>
<p>The operator <code>in</code> tells you whether a piece of text is there. If you also want to know where, use <code>find</code>:</p>
[[py]]
email = "tom@example.org"
at = email.find("@")
print("User:", email[:at])
print("Domain:", email[at + 1:])
print("example" in email, email.find("#"))
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Writing <code>if text.find("x"):</code>. When nothing is found, <code>find</code> returns −1, and −1 counts as true. When the text begins with x, it returns 0, and 0 counts as false. So both answers are the wrong way round. Write <code>if "x" in text:</code>.</p></div>
<h3>Splitting and joining</h3>
<p>Data often arrives as one long line with a separator in it. The method <code>split</code> cuts the line into pieces and returns them as a <strong>list</strong>, which you can recognise by its square brackets. Chapter 7 explains lists properly. For now, it is enough to know two ways to use one: give each piece a name, or go through the pieces with a <code>for</code> loop.</p>
[[py]]
line = "Helsinki;Finland;1550"
city, country, year = line.split(";")
print(city, 2026 - int(year), "years")

for word in "a  short   sentence".split():
    print(word, len(word))

print("-".join(["2026", "12", "29"]))
[[/py]]
<p>Without a separator, <code>split</code> cuts at spaces and does not mind if there are several of them together. The pieces are always strings, which is why the year had to go through <code>int</code>. The method <code>join</code> goes the other way. It looks back to front at first, because the separator comes before the dot and the pieces go between the parentheses.</p>
'''),
('Formatting with f-strings', '''
<p>You know that an f-string replaces <code>{expression}</code> with a value. After the expression you can add a colon and a <strong>format</strong>, which says how the value should look.</p>
<h3>Width and alignment</h3>
<p>A number in the format is the minimum width. Put <code>&lt;</code> before it to push the value to the left, <code>&gt;</code> to push it to the right, or <code>^</code> to centre it. With fixed widths, columns line up by themselves:</p>
[[py]]
print(f"{'Item':<10}{'Count':>6}{'Price':>9}")
print("-" * 25)
print(f"{'Bread':<10}{2:>6}{5.8:>9.2f}")
print(f"{'Apples':<10}{12:>6}{3.25:>9.2f}")
print(f"{' THANKS ':*^25}")
[[/py]]
<p>Notice the single quotes inside the double ones; they keep the code readable. If you leave out the sign, text goes to the left and numbers to the right. A character in front of the sign fills the empty space, which is where the stars in the last line come from. If a value is longer than its column, Python does not cut it. The column just gets wider on that line.</p>
<h3>Numbers</h3>
[[py]]
print(f"{2.71828:.2f}")
print(f"{8900000:,}")
print(f"{0.125:.1%}")
print(f"{42:05d}")
print(f"{5:b} {255:x}")
[[/py]]
<p>From top to bottom: <code>.2f</code> rounds to two digits after the point. The comma separates the thousands. The percent sign multiplies by 100 and adds the sign for you. <code>05d</code> fills the number up with zeros to five digits; the <code>d</code> stands for a whole number in decimal. The letters <code>b</code> and <code>x</code> write a whole number in binary and in base 16. Base 16 needs digits for ten to fifteen and uses the letters <code>a</code> to <code>f</code>, so <code>ff</code> means 15 × 16 + 15 = 255. All of this changes only the text that is printed, never the number itself.</p>
<p>A format can be combined with a loop to print a table. The width of each column is chosen once and used in the heading and in the rows:</p>
[[py]]
print(f"{'km':>4}{'miles':>8}")
for km in range(5, 26, 5):
    print(f"{km:>4}{km * 0.621371:>8.2f}")
[[/py]]
<h3>Looking at values while you work</h3>
<p>When a program gives a strange answer, you want to see the values on the way. If you put <code>=</code> after the expression, Python prints the expression as well, which saves typing:</p>
[[py]]
width = 2.5
height = 4
print(f"{width = }, {height = }, {width * height = :.1f}")
[[/py]]
'''),
('Characters and Unicode', '''
<h3>Code points</h3>
<p>Computers store everything as numbers, and characters are no exception. <strong>Unicode</strong> is the international standard that says which number stands for which character. The number is called a <strong>code point</strong>. More than 150,000 characters have one, among them letters of many alphabets, punctuation marks, musical signs and arrows. With <code>ord</code> and <code>chr</code> you can go from character to number and back:</p>
[[py]]
print(ord("A"), ord("a"), ord("é"), ord("€"))
print(chr(66), chr(9835))
print("\\u00e9", ord("é") == 0xe9)
[[/py]]
<p>Code points are usually written in base 16. The letter é has the number 233, which is e9 in that base (14 × 16 + 9). In code, <code>0x</code> marks a number written in base 16. In a string you can type the letter as <code>\\u00e9</code>. This is useful when your keyboard does not have the character.</p>
<p>Python also uses code points to compare strings. It starts at the left and goes on until it finds two characters that differ. Those two decide.</p>
[[py]]
print("carrot" < "cat")
print("Zoe" < "adam")
print("10" < "9")
[[/py]]
<p>In the first line <code>r</code> comes before <code>t</code>. The second line surprises people: capital A to Z have smaller numbers than a to z, so any word with an English capital comes before all words in small letters. The third compares the characters <code>"1"</code> and <code>"9"</code>, not the numbers ten and nine. If you mean numbers, convert the strings first.</p>
<h3>UTF-8</h3>
<p>A code point is only a number on a list. To save text in a file or send it over a network, you need a rule for turning these numbers into bytes. Such a rule is an <strong>encoding</strong>, and today nearly everyone uses UTF-8. A <strong>byte</strong> is the basic unit of storage: eight binary digits, enough for a value from 0 to 255. UTF-8 is economical with English: letters, digits and common signs need one byte each. Other characters take two, three or four. The loop below goes through three strings, written in parentheses with commas between them:</p>
[[py]]
for text in ("cafe", "café", "5 €"):
    data = text.encode("utf-8")
    print(text, len(text), len(data), data)

print(b"caf\\xc3\\xa9".decode("utf-8"))
[[/py]]
<p>The method <code>encode</code> makes bytes from text and <code>decode</code> makes text from bytes. Python shows bytes with a <code>b</code> in front, and writes those that are not plain English characters as <code>\\x</code> and two digits. Note that <code>len</code> counts characters in a string but bytes in bytes.</p>
<p>You have probably seen a web page where <code>café</code> had turned into <code>cafÃ©</code>. The data was fine. Somebody had stored it as UTF-8 and somebody else had read it with another encoding. Chapter 9 shows how to name the encoding when you open a file.</p>
'''),
('Letters beyond English', '''
<h3>One letter or two characters?</h3>
<p>Sooner or later your program will meet a Zoë, a café or a Straße. Most things simply work, but there are a few traps. The first is that an accented letter can be stored in two ways: as a single character, or as a plain letter followed by an accent that is drawn over it. On the screen they look the same.</p>
[[py]]
import unicodedata

a = "café"
b = "cafe\\u0301"
print(a, b)
print(len(a), len(b), a == b)
print(unicodedata.normalize("NFC", b) == a)
print(len(unicodedata.normalize("NFD", a)))
[[/py]]
<p>The first line loads a module, a file of extra tools that comes with Python. Modules are covered in Chapter 10. Its function <code>normalize</code> brings both spellings to the same form. The form called NFC puts letter and accent together where it can, and NFD takes them apart. If a program compares text from different sources, it should normalise both sides first.</p>
<h3>Capitals and small letters</h3>
<p>The second trap is changing case. In English every small letter has one capital, but other languages have their own habits. The German <code>ß</code> is normally written SS in capitals:</p>
[[py]]
print("ß".upper(), len("ß"), len("ß".upper()))
print("Straße".lower() == "STRASSE".lower())
print("Straße".casefold() == "STRASSE".casefold())
[[/py]]
<p>So changing case can change the length of a string, and <code>lower</code> is not always enough to compare two words. The method <code>casefold</code> was made for comparing. Use it whenever you want to ignore capitals and the text may not be English. Even <code>casefold</code> does not know which language it is reading. In Turkish the capital of <code>i</code> is <code>İ</code>, with a dot, and a program for Turkish text has to take care of that itself.</p>
<h3>Sorting</h3>
<p>The third trap is order. The function <code>sorted</code> takes a list and returns it in order, and it compares words by code points. That puts capitals first and <code>é</code> after <code>z</code>, which no dictionary does. As with <code>min</code> in Chapter 5, you can give <code>sorted</code> a function through the argument <code>key</code>. It then calls the function on each word and compares the results:</p>
[[py]]
import unicodedata

def plain(text):
    """Return text in small letters and without accents."""
    result = ""
    for ch in unicodedata.normalize("NFD", text.casefold()):
        if not unicodedata.combining(ch):
            result += ch
    return result

words = ["zebra", "éclair", "Banana", "apple", "Eton"]
print(plain("Éclair"), plain("Zoë"))
print(sorted(words))
print(sorted(words, key=plain))
[[/py]]
<p>NFD separates the accents, and <code>combining</code> recognises them, so the loop can leave them out. The words in the result still have their accents, because <code>plain</code> is used only for comparing. This is good enough for English and French word lists. It would not please a Swedish reader, since <code>å</code>, <code>ä</code> and <code>ö</code> are separate letters there and come after <code>z</code>. There is no single correct order for all languages.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Testing a program only with names like Tom and Emma. If people can type their own names into it, try José, Zoë, Strauß and Łukasz as well. The last one is a good test for <code>plain</code>: <code>ł</code> is a letter of its own and not an l with an accent, so it stays as it is.</p></div>
'''),
('Putting it together: a web address from a title', '''
<p>Look at the address of a news story and you will usually find its title in it, in small letters, with hyphens for the spaces and no accents. This part of the address is often called a <strong>slug</strong>. The same treatment is useful for file names.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 6.1: Making a slug</span>
<p>We go through the title one character at a time. Letters and digits are kept. An accent is dropped. Anything else becomes a hyphen, unless the result already ends with one:</p>
[[py]]
import unicodedata

def slug(title):
    """Return the title as small letters, digits and hyphens."""
    result = ""
    for ch in unicodedata.normalize("NFD", title.lower()):
        if ch.isalnum():
            result += ch
        elif unicodedata.combining(ch):
            pass
        elif not result.endswith("-"):
            result += "-"
    return result.strip("-")

print(slug("Crème Brûlée: The 10-Minute Version!"))
print(slug("  Ten Tips for Zoë & Friends "))
assert slug("Fish & Chips") == "fish-chips"
[[/py]]
<p><code>isalnum</code> is true for a letter or a digit. <code>pass</code> means "do nothing" and fills the place where Python expects an instruction. The spaces around <code>&amp;</code> and the sign itself produce only one hyphen, because of the test with <code>endswith</code>. At the end, <code>strip("-")</code> removes a hyphen that was left at either end.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 6.2: A very old secret code</span>
<p>Julius Caesar is said to have hidden his messages by moving every letter three places along the alphabet. With <code>ord</code> and <code>chr</code> this takes only a few lines. The remainder <code>% 26</code> brings us back to the start of the alphabet after <code>z</code>:</p>
[[py]]
def caesar(text, shift):
    result = ""
    for ch in text.lower():
        if "a" <= ch <= "z":
            place = (ord(ch) - ord("a") + shift) % 26
            result += chr(ord("a") + place)
        else:
            result += ch
    return result

secret = caesar("Meet me at the zoo", 3)
print(secret)
print(caesar(secret, -3))
[[/py]]
<p>Shifting back by the same number gives the message again. The sum may then be negative, but that does no harm: when Python divides by a positive number, the remainder is never negative, and <code>-3 % 26</code> is 23. There are only 25 useful shifts, so anyone can try them all, and the code protects nothing today.</p></div>
'''),
('Summary', '''
<ul>
<li>Indexes start at 0, and <code>s[-1]</code> is the last character. The slice <code>s[a:b]</code> includes index <code>a</code> but stops before <code>b</code>.</li>
<li>Strings are immutable. Every method returns a new value, and you have to give it a name if you want to keep it.</li>
<li>Use <code>in</code> to find out whether some text is there and <code>find</code> to find out where. <code>split</code> cuts, <code>join</code> glues.</li>
<li>In an f-string, whatever follows the colon sets the width, the alignment, the number of digits or the base.</li>
<li>Unicode gives each character a code point. UTF-8 stores a code point in one to four bytes.</li>
<li>Two strings can look the same and still be different, so normalise before you compare. <code>casefold</code> is the safest way to ignore capitals.</li>
<li><code>sorted</code> follows code points unless you give it a <code>key</code> function.</li>
</ul>
'''),
]
DENE = [
('<p>If <code>s = "blackboard"</code>, what are <code>s[4]</code>, <code>s[-5:]</code>, <code>s[:5]</code> and <code>s[0:6:2]</code>?</p>',
 '[[py]]\ns = "blackboard"\nprint(s[4], s[-5:], s[:5], s[0:6:2])\n[[/py]]<p>The last slice takes the characters at 0, 2 and 4.</p>'),
('<p>Why does the name come out just as it went in?</p>[[py]]\nname = " oliver "\nname.strip()\nname.title()\nprint("[" + name + "]")\n[[/py]]',
 '<p>Strings cannot be changed. Both methods return a new string, and the program does not keep either of them. Write <code>name = name.strip().title()</code>.</p>'),
('<p>Write a function that returns the longest word in a sentence.</p>',
 '[[py]]\ndef longest(sentence):\n    best = ""\n    for word in sentence.split():\n        if len(word) > len(best):\n            best = word\n    return best\n\nprint(longest("Every cloud has a silver lining"))\n[[/py]]<p>There are two words with six letters here. The first one wins, because <code>&gt;</code> replaces <code>best</code> only when a word is really longer.</p>'),
('<p>Two files contain the name Zoë, but <code>name1 == name2</code> is <code>False</code>. What could be the reason?</p>',
 '<p>One file may store <code>ë</code> as a single character and the other as <code>e</code> followed by a separate pair of dots. The strings look alike but have different lengths. Normalise both with <code>unicodedata.normalize("NFC", ...)</code> before you compare them. An extra space at the end is another common reason, and <code>strip</code> removes it.</p>'),
('<p>Print the numbers from 1 to 5 with their squares and cubes in columns that are aligned on the right.</p>',
 '[[py]]\nprint(f"{\'n\':>3}{\'square\':>8}{\'cube\':>6}")\nfor n in range(1, 6):\n    print(f"{n:>3}{n ** 2:>8}{n ** 3:>6}")\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>Text Sequence Type: str</em>, <a href="https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str">docs.python.org/3/library/stdtypes.html</a>.',
    'Python Software Foundation, <em>Format Specification Mini-Language</em>, <a href="https://docs.python.org/3/library/string.html#formatspec">docs.python.org/3/library/string.html</a>.',
    'Python Software Foundation, <em>Unicode HOWTO</em>, <a href="https://docs.python.org/3/howto/unicode.html">docs.python.org/3/howto/unicode.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

D, G, M, B, U, T = 'Indexes and slices', 'Strings cannot change', 'Methods', 'Formatting', 'Unicode', 'Letters beyond English'
SORULAR = [
dict(tur='kod', konu=D, ad='Four Slices', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ns = "SUNFLOWER"\nprint(s[3:])\nprint(s[:3])\nprint(s[-1] + s[0])\nprint(s[::4])\n[[/py]]',
     cevap='<pre>FLOWER\nSUN\nRS\nSLR</pre><ul><li>Index 3 is the letter <code>F</code>. The first slice starts there, and the second stops just before it.</li><li>A step of 4 takes the characters at 0, 4 and 8.</li></ul>'),
dict(tur='mc', konu=D, ad='Past the End', soru='<p class="dsq-q">If <code>s = "lamp"</code>, which expression gives an error?</p>',
     sik=['<code>s[4]</code>', '<code>s[-4]</code>', '<code>s[4:]</code>', '<code>s[1:99]</code>'], dogru=0,
     neden='The last index is 3, so <code>s[4]</code> is an <code>IndexError</code>. A slice may go past the end; <code>s[4:]</code> is just an empty string.'),
dict(tur='klasik', konu=D, ad='Double Letters', yan=True, soru='<p class="dsq-q">This program looks for double letters. It finds both, and then it crashes. Why?</p>[[py hata]]\ns = "coffee"\nfor i in range(len(s)):\n    if s[i] == s[i + 1]:\n        print("Double", s[i])\n[[/py]]',
     cevap='<p>Each letter is compared with the one after it, but the last letter has nothing after it. When <code>i</code> is 5, the program asks for <code>s[6]</code>.</p><p>Stop one step earlier:</p><pre>for i in range(len(s) - 1):</pre><p>Six letters have only five pairs of neighbours, so five steps are enough.</p>'),
dict(tur='klasik', konu=G, ad='A New First Letter', soru='<p class="dsq-q">With <code>s = "ball"</code>, why does <code>s[0] = "t"</code> fail, and how can you get <code>"tall"</code>?</p>',
     cevap='<p>Strings are immutable, so assigning to an index is a <code>TypeError</code>.</p><p>Build a new string: <code>s = "t" + s[1:]</code>. Here <code>s.replace("b", "t")</code> gives the same answer, but in a longer text it would change every b.</p>'),
dict(tur='iz', konu=G, ad='Each Letter Once', soru='<p class="dsq-q">What is the value of <code>seen</code> after each step?</p>',
     kod='[[iz]]\ntext = "noon"  #: The string to look through.\nseen = ""  #: Nothing has been seen yet.\nfor ch in text:  #: The next character is taken.\n    if ch not in seen:  #: Is this letter new?\n        seen += ch  #: Yes, so it is added.\nprint(seen)  #: Each letter appears once.\n[[/iz]]'),
dict(tur='mc', konu=M, ad='What Is Left in s?', soru='<p class="dsq-q">What is <code>s</code> after these lines?</p>[[py yalniz]]\ns = "ship"\ns.replace("i", "o")\ns = s.upper()\n[[/py]]',
     sik=['<code>"SHOP"</code>', '<code>"shop"</code>', '<code>"ship"</code>', '<code>"SHIP"</code>'], dogru=3,
     neden='Nobody kept the result of <code>replace</code>, so it is gone. The result of <code>upper</code> was assigned to <code>s</code>.'),
dict(tur='kod', konu=M, ad='split and join', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\ntime = "18:45:07"\nh, m, s = time.split(":")\nprint(h + m)\nprint(".".join([h, m]))\nprint(len("x   y z".split()))\n[[/py]]',
     cevap='<pre>1845\n18.45\n3</pre><ul><li>The pieces are strings, so <code>+</code> joins them and does not add.</li><li>Without a separator, <code>split</code> treats several spaces as one, so there are three pieces.</li></ul>'),
dict(tur='klasik', konu=M, ad='Checking a User Name', yan=True, soru='<p class="dsq-q">A user name must have 3 to 12 characters. It starts with a letter and contains only letters and digits. Write a function that returns whether a name follows these rules.</p>',
     cevap='[[py]]\ndef is_valid(name):\n    if len(name) < 3 or len(name) > 12:\n        return False\n    return name[0].isalpha() and name.isalnum()\n\nprint(is_valid("oliver99"))\nprint(is_valid("9lives"), is_valid("tom w"))\nprint(is_valid(""))\n[[/py]]<p>The length is checked first for a reason. An empty name has no <code>name[0]</code>, but it never gets that far.</p>'),
dict(tur='mc', konu=M, ad='Nothing Found', soru='<p class="dsq-q">What does <code>"orange".find("z")</code> return?</p>',
     sik=['<code>None</code>', '<code>-1</code>', '<code>0</code>', '<code>False</code>'], dogru=1,
     neden='−1 is the signal for "not found". It cannot be 0, because 0 means that the text was found at the very beginning.'),
dict(tur='kod', konu=B, ad='Reading Formats', yan=True, soru='<p class="dsq-q">What is printed between the square brackets?</p>[[py yalniz]]\nx = 9.8765\nprint(f"[{x:.1f}]")\nprint(f"[{x:7.2f}]")\nprint(f"[{\'tea\':<6}]")\nprint(f"[{8:04d}]")\n[[/py]]',
     cevap='<pre>[9.9]\n[   9.88]\n[tea   ]\n[0008]</pre><ul><li><code>7.2f</code> means at least 7 characters, 2 of them after the point. Numbers go to the right.</li><li><code>04d</code> fills up to 4 digits with zeros.</li></ul>'),
dict(tur='mc', konu=U, ad='Characters and Bytes', soru='<p class="dsq-q">What are <code>len("née")</code> and <code>len("née".encode("utf-8"))</code>, if é is one character?</p>',
     sik=['3 and 3', '4 and 4', '3 and 4', '3 and 6'], dogru=2,
     neden='The string has 3 characters. In UTF-8 the letters <code>n</code> and <code>e</code> take one byte each, and <code>é</code> takes two.'),
dict(tur='iz', konu=U, ad='Capitals by Numbers', soru='<p class="dsq-q">In Unicode, each small letter from a to z comes 32 places after its capital. How does this program use that?</p>',
     kod='[[iz]]\nresult = ""  #: Nothing yet.\nfor ch in "ok5":  #: The next character is taken.\n    if "a" <= ch <= "z":  #: Is it a small letter from a to z?\n        ch = chr(ord(ch) - 32)  #: Go back 32 places to the capital.\n    result += ch  #: The character is added, changed or not.\nprint(result)  #: The digit was left alone.\n[[/iz]]'),
dict(tur='klasik', konu=T, ad='A Street That Is Not Found', yan=True, soru='<p class="dsq-q">The user types <code>GROSSE STRASSE</code>, but the program does not find the street. Why? How would you repair it?</p>[[py girdi="GROSSE STRASSE"]]\nstreet = input("Street: ").lower()\nprint(street == "große straße")\n[[/py]]',
     cevap='<p><code>lower</code> gives <code>grosse strasse</code>. It cannot know that ss was once ß.</p><p>Use <code>casefold</code> on both sides, since it turns ß into ss:</p><pre>known = "große straße"\nstreet = input("Street: ")\nprint(street.casefold()\n      == known.casefold())</pre>'),
dict(tur='klasik', konu=T, ad='An Odd Order', soru='<p class="dsq-q">In what order does <code>sorted(["pear", "Plum", "état", "fig"])</code> put the words, and why?</p>',
     cevap='[[py]]\nprint(sorted(["pear", "Plum", "état", "fig"]))\n[[/py]]<p>Python compares code points: <code>P</code> is 80, <code>f</code> is 102, <code>p</code> is 112 and <code>é</code> is 233. For the order of a dictionary, give <code>sorted</code> a <code>key</code> function that removes accents and capitals before comparing.</p>'),
]
