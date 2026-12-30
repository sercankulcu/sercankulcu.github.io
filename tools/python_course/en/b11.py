OZET = {
    'sunum': 'Slides for Chapter 11 of Programming with Python: classes and objects, __init__, attributes, methods and self, special methods, inheritance and data classes.',
    'not': 'Lecture notes for Chapter 11 of Programming with Python: write your own classes, add methods and special methods, use inheritance and data classes in a music app.',
    'soru': 'Study questions for Chapter 11 of Programming with Python: self, class attributes, special methods, inheritance and data classes, each with an answer.',
}
KONULAR = ['Classes and objects', 'Attributes', 'Methods', 'Special methods', 'Inheritance', 'Data classes']

SUNUM = [
('Introduction', 'Learning Outcomes', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Classes and objects</strong><p>Define a type of your own and create objects from it.</p></div>
  <div class="ds-deck__card"><strong>Attributes and methods</strong><p>Set up an object in <code>__init__</code> and work with its data through <code>self</code>.</p></div>
  <div class="ds-deck__card"><strong>Special methods</strong><p>Decide what <code>print</code>, <code>==</code> and <code>len</code> do with your objects.</p></div>
  <div class="ds-deck__card"><strong>Inheritance and data classes</strong><p>Build a new class on an old one, and write simple classes in a few lines.</p></div>
</div>'''),
('Classes and objects', 'When Data and Functions Live Apart', '', '''
[[py]]
song = {"title": "Night Bus", "plays": 0}

def play(song):
    song["plays"] += 1

play(song)
song["palys"] = 100        # a typing mistake, but no error
print(song)
[[/py]]
<ul style="margin-top:12px">
  <li>The song is a dictionary, and the function that uses it is somewhere else in the file.</li>
  <li>Nothing in the code says which keys a song must have.</li>
  <li>A <strong>class</strong> keeps the data and the functions that work on it in one place.</li>
</ul>'''),
('Classes and objects', 'A Class and Its Objects', '', '''
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

first = Song("Night Bus", 215)
second = Song("Harbour Lights", 184)
print(first.title, first.seconds)
print(second.title, second.seconds)
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>class</strong> is a new type. It describes what every song has and what it can do.</li>
  <li>An <strong>object</strong> is one particular song made from that description.</li>
  <li>Class names start with a capital letter: <code>Song</code>, <code>FreePlaylist</code>.</li>
</ul>'''),
('Attributes', '__init__ and Attributes', '', '''
<div class="ds-deck__figure">[[akis]]Song("Night Bus", 215) / call > New object / still empty > __init__ / sets attributes > first / name for the object[[/akis]]</div>
<ul>
  <li>You create an object by calling the class. Python then runs <code>__init__</code> for you.</li>
  <li><code>self</code> is the object being set up. You do not write it in the call.</li>
  <li><code>self.title = title</code> stores the parameter in an <strong>attribute</strong>. The parameter disappears when the function ends; the attribute stays with the object.</li>
  <li>From outside, use a dot: <code>first.title</code></li>
  <li>Reading an attribute that does not exist gives an <code>AttributeError</code>.</li>
</ul>
<div class="ds-deck__callout"><code>__init__</code> does not return anything. Its job is to get the new object ready.</div>'''),
('Methods', 'Methods', '', '''
[[py]]
class Song:
    def __init__(self, title, plays=0):
        self.title = title
        self.plays = plays

    def play(self):
        self.plays += 1

song = Song("Night Bus")
song.play()
song.play()
print(song.plays)
[[/py]]
<ul style="margin-top:12px">
  <li>A <strong>method</strong> is a function that belongs to a class. You call it on an object.</li>
  <li>Its first parameter is <code>self</code>, the object to the left of the dot.</li>
</ul>'''),
('Methods', 'Where Does self Come From?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>You write</th><th>Python does</th></tr></thead>
  <tbody>
    <tr><td><code>song.rate(4)</code></td><td><code>Song.rate(song, 4)</code></td></tr>
    <tr><td><code>"tea".upper()</code></td><td><code>str.upper("tea")</code></td></tr>
  </tbody>
</table>
<h3 style="margin-top:14px">If you forget self</h3>
[[py hata]]
class Song:
    def rate(stars):
        print(stars)

Song().rate(4)
[[/py]]
<p style="margin-top:10px">Python counts two arguments, the object and 4, but the definition has room for only one.</p>'''),
('Methods', 'Each Object Has Its Own Data', 'Step by step', '''
[[iz]]
class Song:  #: Python reads the class. There are no songs yet.
    def __init__(self, plays):  #: The method is defined but does not run.
        self.plays = plays  #: The new object gets its <code>plays</code> attribute.
    def play(self):  #: A second method is defined.
        self.plays += 1  #: Only the object called <code>self</code> changes.
    def __repr__(self): return str(vars(self))  #: <code>vars(self)</code> gives the attributes as a dictionary, so the table can show them. A body this short may stay on the same line.
a = Song(0)  #: <code>__init__</code> starts. For now <code>self</code> is empty.
b = Song(12)  #: A second object is made.
a.play()  #: Here <code>self</code> is the object that <code>a</code> refers to.
print(a.plays, b.plays)  #: Nothing happened to <code>b</code>.
[[/iz]]'''),
('Methods', 'Methods Can Protect the Data', '', '''
[[py]]
class Song:
    def __init__(self, title):
        self.title = title
        self.stars = None

    def rate(self, stars):
        if stars < 1 or stars > 5:
            raise ValueError("stars must be from 1 to 5")
        self.stars = stars

try:
    Song("Night Bus").rate(11)
except ValueError as error:
    print(error)
[[/py]]
<ul style="margin-top:10px">
  <li>The check is inside the class, so nobody who calls <code>rate</code> can skip it.</li>
  <li>A name like <code>_stars</code> means “internal, please leave alone”. It is only a convention, and Python does not stop anyone.</li>
</ul>'''),
('Methods', 'Read It Like an Attribute: @property', '', '''
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title, self.seconds = title, seconds

    @property
    def minutes(self):
        return self.seconds / 60

song = Song("Night Bus", 210)
print(song.minutes)
song.seconds = 240
print(song.minutes)
[[/py]]
<ul style="margin-top:12px">
  <li><code>@property</code> lets you read a method without parentheses, like an attribute. A line that starts with <code>@</code> is called a <strong>decorator</strong>.</li>
  <li>The value is worked out each time you read it, so it is never out of date.</li>
  <li>It is read-only: <code>song.minutes = 5</code> gives an <code>AttributeError</code>.</li>
</ul>'''),
('Attributes', 'Class Attributes', '', '''
[[py]]
class Playlist:
    limit = 100                  # class attribute, shared

    def __init__(self, name):
        self.name = name         # one for each object

a, b = Playlist("Running"), Playlist("Study")
Playlist.limit = 200
print(a.limit, b.limit, a.name, b.name)
[[/py]]
<ul style="margin-top:12px">
  <li>A name assigned directly in the class body is shared by all the objects.</li>
  <li>Python looks in the object first, then in its class.</li>
  <li><code>a.limit = 5</code> would not change the class. It would give <code>a</code> an attribute of its own.</li>
</ul>'''),
('Attributes', 'The Shared List Mistake', '', '''
<div class="py-cols">
<div><h3>Wrong</h3>
[[py]]
class Playlist:
    songs = []

a = Playlist()
b = Playlist()
a.songs.append("Night Bus")
print(b.songs)
[[/py]]</div>
<div><h3>Right</h3>
[[py]]
class Playlist:
    def __init__(self):
        self.songs = []

a = Playlist()
b = Playlist()
a.songs.append("Night Bus")
print(b.songs)
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>On the left there is one list, and it belongs to the class. Both playlists use it.</li>
  <li><code>append</code> changes that list; it does not create a new attribute.</li>
  <li>If every object needs its own list, dictionary or set, make it in <code>__init__</code>.</li>
</ul>'''),
('Special methods', 'Printing an Object', '', '''
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title, self.seconds = title, seconds

    def __str__(self):
        return f"{self.title} ({self.seconds // 60} min)"

    def __repr__(self):
        return f"Song({self.title!r}, {self.seconds})"

song = Song("Harbour Lights", 184)
print(song)
print([song])
[[/py]]
<ul style="margin-top:10px">
  <li><code>__str__</code> gives text for the user, <code>__repr__</code> text for the programmer.</li>
  <li>A list shows its items with <code>__repr__</code>. In an f-string, <code>!r</code> asks for the same form.</li>
</ul>'''),
('Special methods', 'Operators and Special Methods', '', '''
<table class="ds-deck__table">
  <thead><tr><th>You write</th><th>Python calls</th><th>It should return</th></tr></thead>
  <tbody>
    <tr><td><code>print(a)</code>, <code>str(a)</code></td><td><code>__str__</code></td><td>a string</td></tr>
    <tr><td><code>len(a)</code></td><td><code>__len__</code></td><td>a whole number, zero or more</td></tr>
    <tr><td><code>a == b</code></td><td><code>__eq__</code></td><td><code>True</code> or <code>False</code></td></tr>
    <tr><td><code>a &lt; b</code>, <code>sorted(...)</code></td><td><code>__lt__</code></td><td><code>True</code> or <code>False</code></td></tr>
    <tr><td><code>a + b</code></td><td><code>__add__</code></td><td>usually a new object</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>You define these methods, and Python calls them when they are needed.</li>
  <li>Without <code>__eq__</code>, two objects are equal only if they are the same object.</li>
  <li>Define an operator only if its meaning is obvious. What would one song minus another be?</li>
</ul>'''),
('Inheritance', 'Inheritance', '', '''
[[py]]
class Playlist:
    limit = 100
    def __init__(self):
        self.songs = []
    def is_full(self):
        return len(self.songs) >= self.limit

class FreePlaylist(Playlist):
    limit = 1

mine = FreePlaylist()
mine.songs.append("Night Bus")
print(mine.is_full(), isinstance(mine, Playlist))
[[/py]]
<ul style="margin-top:10px">
  <li><code>FreePlaylist</code>, the subclass, <strong>inherits</strong> everything in its parent class <code>Playlist</code>. You write only the difference.</li>
  <li>If both define a name, the subclass wins. <code>isinstance</code> says yes for the parent too.</li>
</ul>'''),
('Inheritance', 'Calling the Parent with super', '', '''
[[py]]
class Song:
    def __init__(self, title):
        self.title = title
    def label(self):
        return self.title

class LiveSong(Song):
    def __init__(self, title, city):
        super().__init__(title)
        self.city = city
    def label(self):
        return super().label() + ", live in " + self.city

print(LiveSong("Night Bus", "Dublin").label())
[[/py]]
<ul style="margin-top:8px">
  <li><code>super()</code> reaches the method of the parent class, so you do not repeat its work.</li>
  <li>Use inheritance when “is a” is true: a live song is a song.</li>
</ul>'''),
('Data classes', 'Data Classes', '', '''
[[py]]
from dataclasses import dataclass

@dataclass
class Song:
    title: str
    seconds: int = 180

a = Song("Night Bus")
print(a)
print(a == Song("Night Bus", 180))
[[/py]]
<ul style="margin-top:12px">
  <li><code>@dataclass</code> reads the list of fields and writes <code>__init__</code>, <code>__repr__</code> and <code>__eq__</code> for you.</li>
  <li><code>title: str</code> is a <strong>type hint</strong>. Python does not check it when the program runs.</li>
  <li>Fields with a default value come last.</li>
  <li>For an empty list, write <code>field(default_factory=list)</code>.</li>
</ul>'''),
('Data classes', 'Putting It Together: A Playlist', '', '''
[[py]]
from dataclasses import dataclass, field

@dataclass
class Playlist:
    name: str
    limit: int = 2
    songs: list = field(default_factory=list)

    def add(self, title):
        if len(self.songs) >= self.limit:
            raise ValueError(f"{self.name} is full")
        self.songs.append(title)

running = Playlist("Run")
running.add("Night Bus")
running.add("Rainy Monday")
print(running)
[[/py]]'''),
('Summary', 'Summary', '', '''
<ul>
  <li>A class defines a type, and an object is one value of that type.</li>
  <li><code>__init__</code> sets up the attributes of a new object; <code>self</code> is the object a method is working on.</li>
  <li>Class attributes are shared. Create lists that belong to one object in <code>__init__</code>.</li>
  <li>Special methods connect your objects to <code>print</code>, <code>len</code>, <code>==</code> and the operators.</li>
  <li>A subclass inherits the methods of its parent and can call them with <code>super()</code>.</li>
  <li>A data class saves typing when a class mostly holds data.</li>
</ul>
<div class="ds-deck__callout">Not every program needs a class. A good moment to write one is when you keep passing the same group of values from function to function.</div>'''),
('Summary', 'References', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Classes”, docs.python.org/3/tutorial/classes.html.</li>
  <li>Python Software Foundation, <em>dataclasses</em>, docs.python.org/3/library/dataclasses.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3rd ed., O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'So far you have worked with types that come with Python: numbers, strings, lists, dictionaries. In this chapter you make your own. We build a small music app and let it grow from section to section. It starts with a single song, which soon learns to count how often it is played. Then we teach Python how to print and compare songs, collect them in playlists, and add a new kind of playlist without touching the old one. At the end, data classes make the whole thing shorter.'
CIKTILAR = [
    ('Classes and objects', 'Explain how a class differs from an object, define a class and create objects from it.'),
    ('Attributes and methods', 'Set attributes in <code>__init__</code>, write methods that use <code>self</code>, offer a read-only value with <code>@property</code>, and tell class attributes from the attributes of one object.'),
    ('Special methods', 'Write <code>__str__</code>, <code>__repr__</code>, <code>__eq__</code>, <code>__lt__</code> and <code>__len__</code>.'),
    ('Inheritance and data classes', 'Extend a class, call the parent with <code>super()</code>, and use <code>@dataclass</code>.'),
]
NOT = [
('Classes and objects', '''
<h3>Why write a class?</h3>
<p>Suppose we want to store songs and count how often each one is played. We can already do that with a dictionary and a function:</p>
[[py]]
song = {"title": "Night Bus", "plays": 0}

def play(song):
    song["plays"] += 1

play(song)
song["palys"] = 100
print(song)
[[/py]]
<p>It works, but look at the output. The second assignment was meant for <code>"plays"</code>, but two letters changed places, and Python simply added a new key. Nowhere does the program say what a song should contain. There is a second problem as well: <code>play</code> only makes sense for songs, yet nothing connects it to them. In a file with five kinds of dictionary and thirty functions, you would have to remember which goes with which.</p>
<p>A class puts the data and its functions together under one name.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 11.1</span>
<p>A <strong>class</strong> defines a new type: what data its values hold and what can be done with them. A value made from a class is called an <strong>object</strong>, or an <strong>instance</strong> of the class.</p></div>
<h3>A first class</h3>
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

first = Song("Night Bus", 215)
second = Song("Harbour Lights", 184)
print(first.title, first.seconds)
print(second.title, second.seconds)
[[/py]]
<p>Think of the class as a blank form and the objects as filled-in copies. The definition alone gives us no songs. A song appears when we call the class as if it were a function: <code>Song("Night Bus", 215)</code>. Here we have one class and two objects, each with its own title and length. What <code>__init__</code> and <code>self</code> do inside the definition is the subject of 11.2.</p>
<p>By convention, class names begin with a capital letter, and so does every further word in the name: <code>Song</code>, <code>FreePlaylist</code>. Variables and functions keep their small letters, so you can see at a glance what a name stands for.</p>
<p>You have been using objects since Chapter 1. The string <code>"tea"</code> is an object of the class <code>str</code>, and <code>[1, 2]</code> is an object of the class <code>list</code>. Ask <code>type</code>, and you will see that your own class is treated in the same way:</p>
[[py]]
class Song:
    pass

print(type("tea"))
print(type([1, 2]))
print(type(Song()))
[[/py]]
<p>The word <code>pass</code> does nothing. It fills a block that would otherwise be empty. In the last line, <code>__main__</code> is the module name you met in Chapter 10. It means that the class was defined in the file you are running.</p>
'''),
('Attributes and __init__', '''
<h3>Setting up an object</h3>
<p>The values that an object carries are its <strong>attributes</strong>. You reach them with a dot, as in <code>first.title</code>. The place to create them is a method with the name <code>__init__</code>, short for “initialise”, with two underscores on each side.</p>
<figure class="nt-fig">[[akis]]Song("Night Bus", 215) / call > New object / still empty > __init__ / sets attributes > first / name for the object[[/akis]]<figcaption>Figure 11.1: How an object is made.</figcaption></figure>
<p>When you call the class, Python makes an empty object and hands it to <code>__init__</code> under the name <code>self</code>. Look closely at <code>self.title = title</code>. The <code>title</code> on the right is an ordinary parameter, and it is gone when the function ends. The <code>self.title</code> on the left belongs to the object and lives as long as the object does.</p>
<p>Parameters can have default values here too, and you can change an attribute later:</p>
[[py]]
class Song:
    def __init__(self, title, plays=0):
        self.title = title
        self.plays = plays

song = Song("Rainy Monday")
print(song.plays)
song.plays = 3
print(song.plays)
[[/py]]
<p>What about the spelling mistake from the beginning? If you read an attribute that does not exist, you now get an error, and Python even suggests the right name:</p>
[[py hata]]
class Song:
    def __init__(self, plays):
        self.plays = plays

song = Song(3)
print(song.palys)
[[/py]]
<p>Writing is less safe. The line <code>song.palys = 100</code> would still create a new attribute without a word. This is one reason to create all the attributes in <code>__init__</code> and to let methods make the changes afterwards.</p>
<h3>Class attributes</h3>
<p>Some values are the same for every object. If our app allows at most 100 songs in a playlist, there is no need to store that number in each one. A name assigned in the class body, outside the methods, is a <strong>class attribute</strong>, and all the objects share it:</p>
[[py]]
class Playlist:
    limit = 100

    def __init__(self, name):
        self.name = name

a = Playlist("Running")
b = Playlist("Study")
Playlist.limit = 200
print(a.limit, b.limit)
a.limit = 5
print(a.limit, b.limit, Playlist.limit)
[[/py]]
<p>To find an attribute, Python looks in the object and, if it is not there, in the class. That is why both playlists report 200 at first. The assignment <code>a.limit = 5</code> does not touch the class. It gives <code>a</code> an attribute of its own, which from now on hides the shared one, while <code>b</code> still sees 200.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Putting a list in the class body when each object should have its own:</p>
[[py]]
class Playlist:
    songs = []

a = Playlist()
b = Playlist()
a.songs.append("Night Bus")
print(b.songs)
[[/py]]
<p>We added a song to <code>a</code>, and it turned up in <code>b</code>. There is only one list here, and <code>append</code> changes it for everybody. It is the situation from Chapter 7, two names for one list, in a new disguise. Move the line into <code>__init__</code> as <code>self.songs = []</code>, and every playlist gets a fresh list.</p></div>
'''),
('Methods', '''
<h3>Functions that belong to a class</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Definition 11.2</span>
<p>A <strong>method</strong> is a function defined inside a class and called on an object. Its first parameter, by custom named <code>self</code>, is that object.</p></div>
<p>Playing a song and working out its length in minutes are both jobs for a method:</p>
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds
        self.plays = 0

    def play(self):
        self.plays += 1

    def length(self):
        return f"{self.seconds // 60}:{self.seconds % 60:02d}"

song = Song("Harbour Lights", 184)
song.play()
song.play()
print(song.plays, song.length())
[[/py]]
<p>These two methods are of different kinds. <code>play</code> changes the object and returns nothing. <code>length</code> leaves the object as it is and returns an answer. Classes are easier to use when each method does only one of the two. Notice also that <code>plays</code> is not a parameter at all, because every new song starts at zero.</p>
<h3>What is self?</h3>
<p>We wrote <code>song.play()</code> with nothing in the parentheses, although the definition has a parameter. Python fills it in: the object to the left of the dot becomes the first argument. You could even write that out yourself.</p>
[[py]]
class Song:
    def __init__(self):
        self.plays = 0

    def play(self):
        self.plays += 1

song = Song()
song.play()
Song.play(song)
print(song.plays)
[[/py]]
<p>Both calls do the same thing. Nobody uses the second form in everyday code, but it shows there is no magic in the first. The name <code>self</code> is not a keyword either. Another name would work, but every Python programmer expects <code>self</code>, so keep it.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Leaving <code>self</code> out of the definition:</p>
[[py hata]]
class Song:
    def rate(stars):
        print(stars)

Song().rate(4)
[[/py]]
<p>The message is puzzling the first time you see it, since you clearly gave one argument. The other one is the object. A related slip is writing <code>plays</code> instead of <code>self.plays</code> inside a method. Python then looks for an ordinary variable and usually ends with a <code>NameError</code>.</p></div>
<h3>Keeping the data valid</h3>
<p>Methods are also a good place for rules. If a rating must be between 1 and 5, check it where the rating is set:</p>
[[py]]
class Song:
    def __init__(self, title):
        self.title = title
        self.stars = None

    def rate(self, stars):
        if stars < 1 or stars > 5:
            raise ValueError("stars must be from 1 to 5")
        self.stars = stars

song = Song("Night Bus")
for stars in [4, 11]:
    try:
        song.rate(stars)
        print("Saved:", song.stars)
    except ValueError as error:
        print("Refused:", error)
print(song.stars)
[[/py]]
<p>The check comes before the assignment, so a bad value never gets in, and the old rating survives.</p>
<p>Of course, somebody could still write <code>song.stars = 11</code> and walk around the check. Python will not stop them. If an attribute is meant only for the class itself, give it a name with one leading underscore, such as <code>_stars</code>. Other programmers will read that as “please do not touch”.</p>
<h3>Reading a method like an attribute</h3>
<p>If the rating is now called <code>_stars</code>, how do others read it? You could write a method <code>get_stars()</code>, but Python has a neater way. Put the line <code>@property</code> above a method, and it can be used without parentheses, just like an attribute. A line like this, with an <code>@</code> in front, is called a <strong>decorator</strong>. It changes or extends the definition below it.</p>
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds
        self._stars = None

    def rate(self, stars):
        if stars < 1 or stars > 5:
            raise ValueError("stars must be from 1 to 5")
        self._stars = stars

    @property
    def stars(self):
        return self._stars

    @property
    def minutes(self):
        return self.seconds / 60

song = Song("Night Bus", 210)
song.rate(4)
print(song.stars, song.minutes)
try:
    song.stars = 11
except AttributeError as error:
    print(error)
[[/py]]
<p>The two properties do different jobs. <code>stars</code> shows a value that only <code>rate</code> should change, and an assignment from outside is now refused. <code>minutes</code> is not stored anywhere. It is worked out from <code>seconds</code> each time you ask, so the two can never disagree.</p>
<p>Do not turn every attribute into a property. A plain attribute is fine until you need a rule or a calculation. Since both are read in the same way, you can switch later, and the programs that read the value need no change.</p>
'''),
('Special methods', '''
<p>Methods whose names have two underscores at each end are called <strong>special methods</strong>. You write them, but you rarely call them. Python does that when it meets a certain operation. You already know one: <code>__init__</code>.</p>
<h3>Printing: __str__ and __repr__</h3>
<p>If you print one of our songs now, you get the name of the class and an address in memory, which helps nobody. Two methods improve this:</p>
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

    def __str__(self):
        return f"{self.title} ({self.seconds // 60}:{self.seconds % 60:02d})"

    def __repr__(self):
        return f"Song({self.title!r}, {self.seconds})"

song = Song("Harbour Lights", 184)
print(song)
print([song])
[[/py]]
<p>Neither method prints anything; each returns a string. <code>__str__</code> is for people who use the program. <code>__repr__</code> is for people who write it, and the best ones look like the code that would make the object again. Lists use <code>__repr__</code> for their items, which explains the second line. The <code>!r</code> in the f-string asks for the <code>repr</code> form of the title, so it appears with quotation marks.</p>
<p>If you only have time for one, write <code>__repr__</code>. When there is no <code>__str__</code>, <code>print</code> falls back on it.</p>
<h3>Comparing objects</h3>
<p>Are two songs with the same title and length equal? Python says no, unless you tell it otherwise. For a class without <code>__eq__</code>, <code>==</code> only asks whether both names refer to the very same object. Sorting has a similar gap: Python cannot put songs in order until it knows what “less than” means, and that is the job of <code>__lt__</code>.</p>
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

    def __eq__(self, other):
        return self.title == other.title and self.seconds == other.seconds

    def __lt__(self, other):
        return self.seconds < other.seconds

    def __repr__(self):
        return f"{self.title} {self.seconds}"

a, b, c = Song("Night Bus", 215), Song("Rainy Monday", 170), Song("Night Bus", 215)
print(a == c, a is c)
print(sorted([a, b, c]))
[[/py]]
<p>So <code>a</code> and <code>c</code> are equal without being the same object. There is one side effect to know about: once a class defines <code>__eq__</code>, its objects can no longer be dictionary keys or members of a set, unless you write <code>__hash__</code> as well. And if you need to sort only once, skip <code>__lt__</code> and use <code>sorted(songs, key=...)</code>.</p>
<h3>Length and other operations</h3>
<p>A playlist is an object that holds other objects. It would be natural to ask for its length, and <code>__len__</code> makes that possible:</p>
[[py]]
class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, title):
        self.songs.append(title)

    def __len__(self):
        return len(self.songs)

study = Playlist()
study.add("Rainy Monday")
study.add("Harbour Lights")
print(len(study))
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Table 11.1: Special methods you will use most.</caption>
<thead><tr><th scope="col">Method</th><th scope="col">Python calls it for</th><th scope="col">It returns</th></tr></thead><tbody>
<tr><th scope="row"><code>__init__</code></th><td>A new object</td><td>Nothing</td></tr>
<tr><th scope="row"><code>__str__</code></th><td><code>print(a)</code>, <code>str(a)</code></td><td>Text for the user</td></tr>
<tr><th scope="row"><code>__repr__</code></th><td>The shell, items inside a list</td><td>Text for the programmer</td></tr>
<tr><th scope="row"><code>__eq__</code></th><td><code>a == b</code></td><td><code>True</code> or <code>False</code></td></tr>
<tr><th scope="row"><code>__lt__</code></th><td><code>a &lt; b</code>, <code>sorted</code></td><td><code>True</code> or <code>False</code></td></tr>
<tr><th scope="row"><code>__len__</code></th><td><code>len(a)</code></td><td>A whole number, zero or more</td></tr>
<tr><th scope="row"><code>__add__</code></th><td><code>a + b</code></td><td>Usually a new object</td></tr>
</tbody></table></div>
<p>Use this power with care. Everyone can guess what adding two lengths of time should do. Adding two songs could mean several things, so an ordinary method with a clear name is better.</p>
'''),
('Inheritance', '''
<h3>Building on a class you already have</h3>
<p>Our app gets a free version, where playlists are limited to a few songs. Everything else stays the same. Copying the whole <code>Playlist</code> class to change one number would leave us with two copies to repair whenever we find a mistake. Instead we create a class that <strong>inherits</strong> from the first one:</p>
[[py]]
class Playlist:
    limit = 100

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, title):
        if len(self.songs) >= self.limit:
            print(self.name, "is full")
        else:
            self.songs.append(title)

class FreePlaylist(Playlist):
    limit = 1

for playlist in [Playlist("Paid"), FreePlaylist("Free")]:
    playlist.add("Night Bus")
    playlist.add("Rainy Monday")
    print(playlist.name, playlist.songs)
[[/py]]
<p>The class in the parentheses, <code>Playlist</code>, is the <strong>parent class</strong>, and <code>FreePlaylist</code> is the <strong>subclass</strong>. The subclass has no <code>add</code> and no <code>__init__</code> of its own, so Python takes them from the parent. It does have its own <code>limit</code>, and that one wins.</p>
<p>This works only because <code>add</code> says <code>self.limit</code>. If it said <code>Playlist.limit</code>, free playlists would accept 100 songs too.</p>
<h3>Adding to a method: super</h3>
<p>A subclass can also replace a method by defining it again. Often you do not want to throw the old version away, only to add something to it. <code>super()</code> lets you call the parent's version:</p>
[[py]]
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

    def label(self):
        return f"{self.title}, {self.seconds} s"

class LiveSong(Song):
    def __init__(self, title, seconds, city):
        super().__init__(title, seconds)
        self.city = city

    def label(self):
        return super().label() + f" (live in {self.city})"

song = LiveSong("Night Bus", 260, "Dublin")
print(song.label())
print(isinstance(song, LiveSong), isinstance(song, Song))
[[/py]]
<p><code>isinstance</code> tells you whether an object belongs to a class or to one of its subclasses. A live song counts as both.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Common mistake</span>
<p>Writing <code>__init__</code> in the subclass and forgetting <code>super().__init__(...)</code>. The parent's version does not run by itself, so <code>title</code> and <code>seconds</code> are never set. You can still create the object without trouble. The <code>AttributeError</code> comes later, when something tries to read the title, and that makes the cause harder to find.</p></div>
<h3>Is it, or does it have?</h3>
<p>Before you use inheritance, say the sentence aloud. “A live song is a song” sounds right, so <code>LiveSong</code> may inherit from <code>Song</code>. “A playlist is a song” does not. A playlist <em>has</em> songs, and for that you need only an attribute, such as the list in <code>self.songs</code>. If you hesitate between the two, choose the attribute. It is usually the simpler design and the easier one to change.</p>
'''),
('Data classes', '''
<p>Many classes do little more than hold a few values. Writing <code>__init__</code>, <code>__repr__</code> and <code>__eq__</code> for each of them soon gets boring. The module <code>dataclasses</code> in the standard library does it for you:</p>
[[py]]
from dataclasses import dataclass

@dataclass
class Song:
    title: str
    seconds: int = 180

a = Song("Night Bus")
b = Song("Night Bus", 180)
print(a)
print(a == b)
[[/py]]
<p>Like <code>@property</code>, <code>@dataclass</code> is a decorator. It takes the class defined below it and adds something, in this case the three methods. In the body you list the fields, one per line. Those with a default value have to come after those without.</p>
<p>What follows the colon is a <strong>type hint</strong>. It is useful for readers and for your editor, but Python does not check it while the program runs:</p>
[[py]]
from dataclasses import dataclass

@dataclass
class Song:
    title: str
    seconds: int

print(Song(99, "three minutes"))
[[/py]]
<p>Both values have the wrong type, and nobody complains. If it matters, you still have to check it yourself.</p>
<h3>Fields that hold a list</h3>
<p>Remember the list that all the playlists shared? Data classes refuse to let you make that mistake:</p>
[[py]]
from dataclasses import dataclass, field

try:
    @dataclass
    class Playlist:
        songs: list = []
except ValueError as error:
    print(error)

@dataclass
class Playlist:
    songs: list = field(default_factory=list)

a, b = Playlist(), Playlist()
a.songs.append("Night Bus")
print(a, b)
[[/py]]
<p>With <code>default_factory=list</code>, Python calls <code>list()</code> for each new object, so <code>b</code> stays empty. In every other way a data class is a normal class, and you can give it methods of your own.</p>
'''),
('The finished app', '''
<p>Let us put the pieces together. A song is only data, so it becomes a data class. The rules live in <code>Playlist</code>, and the free version contains nothing but its difference.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Example 11.1: Two kinds of playlist</span>
[[py]]
from dataclasses import dataclass

@dataclass
class Song:
    title: str
    seconds: int

class Playlist:
    limit = 100

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        if len(self) >= self.limit:
            raise ValueError(f"{self.name}: no room for {song.title}")
        self.songs.append(song)

    def __len__(self):
        return len(self.songs)

    def __str__(self):
        total = sum(song.seconds for song in self.songs)
        return f"{self.name:<8}{len(self)} songs {total // 60}:{total % 60:02d}"

class FreePlaylist(Playlist):
    limit = 2

songs = [Song("Night Bus", 215), Song("Rainy Monday", 170), Song("Harbour Lights", 184)]
playlists = [Playlist("Running"), FreePlaylist("Trial")]
for playlist in playlists:
    for song in songs:
        try:
            playlist.add(song)
        except ValueError as error:
            print(error)
for playlist in playlists:
    print(playlist)
print(songs[0])
[[/py]]
</div>
<p>The expression inside <code>sum</code> works like a list comprehension without the square brackets: it hands over the lengths one at a time. The full list lasts 569 seconds, or 9:29. The trial list refuses the third song and stays at 6:25.</p>
<p>Look at the loop once more. It never asks what kind of playlist it has. It just calls <code>add</code>, and each object uses its own <code>limit</code>. When objects of different classes can be used in the same way, we speak of <strong>polymorphism</strong>. The practical benefit is that you could add a <code>FamilyPlaylist</code> tomorrow and the loop would not need to change.</p>
'''),
('Summary', '''
<ul>
<li>A class defines a new type. Call it like a function and you get an object of that type.</li>
<li><code>__init__</code> gives a new object its attributes. In every method, <code>self</code> is the object you are working on.</li>
<li>All objects share a class attribute. A list that belongs to one object must be created in <code>__init__</code>.</li>
<li>Methods can check values before they store them, which keeps the object in a valid state. <code>@property</code> lets others read a value without being able to assign it.</li>
<li>With <code>__str__</code>, <code>__repr__</code>, <code>__eq__</code>, <code>__lt__</code> and <code>__len__</code> your objects can be printed, compared, sorted and measured.</li>
<li>A subclass gets everything from its parent and defines only what is different. <code>super()</code> calls the parent's version of a method.</li>
<li><code>@dataclass</code> writes <code>__init__</code>, <code>__repr__</code> and <code>__eq__</code> for classes that mainly hold data.</li>
</ul>
'''),
]
DENE = [
('<p>Write a class <code>Rectangle</code> that is created from a width and a height and has two methods, <code>area()</code> and <code>perimeter()</code>.</p>',
 '[[py]]\nclass Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        return self.width * self.height\n\n    def perimeter(self):\n        return 2 * (self.width + self.height)\n\nr = Rectangle(5, 3)\nprint(r.area(), r.perimeter())\n[[/py]]<p>You could store the area as an attribute, but then it would be wrong as soon as somebody changed the width. A method always uses the current values.</p>'),
('<p>What does this program print?</p>[[py yalniz]]\nclass Ticket:\n    sold = 0\n\n    def __init__(self):\n        Ticket.sold += 1\n        self.number = Ticket.sold\n\na = Ticket()\nb = Ticket()\nprint(a.number, b.number, a.sold)\n[[/py]]',
 '<p>It prints <code>1 2 2</code>. There is one <code>sold</code>, kept in the class, and each new ticket adds one to it. <code>number</code> belongs to the ticket, so <code>a</code> keeps the 1 it got when it was made.</p>'),
('<p>You print an object and see something with a memory address in it. Why, and what would you do about it?</p>',
 '<p>The class has neither <code>__str__</code> nor <code>__repr__</code>, so Python uses its default text. Add a <code>__repr__</code> that returns a string, and both <code>print</code> and lists will show it. Make sure it returns the text. If it only prints it, the method returns <code>None</code> and you get a <code>TypeError</code>.</p>'),
('<p>A data class <code>Book</code> has the fields <code>title</code> and <code>pages</code>. Sort a list of books by the number of pages without adding a method to the class.</p>',
 '[[py]]\nfrom dataclasses import dataclass\n\n@dataclass\nclass Book:\n    title: str\n    pages: int\n\ndef get_pages(book):\n    return book.pages\n\nbooks = [Book("Emma", 474), Book("The Time Machine", 118), Book("Dracula", 418)]\nfor book in sorted(books, key=get_pages):\n    print(book)\n[[/py]]<p>Python calls the function you pass as <code>key</code> once for every book and sorts by the results.</p>'),
('<p>Someone writes <code>class Car(Engine)</code>. Is that a good idea?</p>',
 '<p>No. A car is not a kind of engine; it has one. Store the engine in an attribute instead: <code>self.engine = Engine(...)</code>. Inheritance would suit something like <code>class ElectricCar(Car)</code>.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Classes”, <a href="https://docs.python.org/3/tutorial/classes.html">docs.python.org/3/tutorial/classes.html</a>.',
    'Python Software Foundation, <em>The Python Language Reference</em>, “Data model”, <a href="https://docs.python.org/3/reference/datamodel.html">docs.python.org/3/reference/datamodel.html</a>: the full list of special methods.',
    'Python Software Foundation, <em>dataclasses — Data Classes</em>, <a href="https://docs.python.org/3/library/dataclasses.html">docs.python.org/3/library/dataclasses.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3rd ed., O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3rd ed., No Starch Press, 2023.',
]

S, N, M, O, K, V = KONULAR
SORULAR = [
dict(tur='mc', konu=S, ad='How Many Objects?', soru='<p class="dsq-q">Python has just read a class definition that starts with <code>class Song:</code>. Nothing else has run yet. How many <code>Song</code> objects are there?</p>',
     sik=['None', 'Exactly one', 'One for each method', 'One for each attribute'], dogru=0,
     neden='A definition only creates the type. You get an object when you call the class, as in <code>Song(...)</code>.'),
dict(tur='kod', konu=M, ad='Calling Methods', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nclass Jar:\n    def __init__(self, coins=1):\n        self.coins = coins\n\n    def add(self, n):\n        self.coins += n\n        return self.coins\n\na = Jar()\nb = Jar(5)\na.add(3)\nprint(a.coins, b.add(2), b.coins)\n[[/py]]',
     cevap='<pre>4 7 7</pre><ul><li><code>a</code> starts with the default value 1 and gets 3 more.</li><li><code>b.add(2)</code> changes the attribute to 7 and also returns it.</li><li>The two jars do not affect each other.</li></ul>'),
dict(tur='iz', konu=S, ad='Two Names, One Object', soru='<p class="dsq-q">What is <code>a.coins</code> at the end? Is <code>b</code> a second object?</p>',
     kod='[[iz]]\nclass Jar:  #: The class is defined.\n    def __init__(self, coins):  #: A method is defined.\n        self.coins = coins  #: The object gets its attribute.\n    def __repr__(self): return str(vars(self))  #: <code>vars(self)</code> gives the attributes as a dictionary, so the table can show them.\na = Jar(1)  #: One object is made.\nb = a  #: No new object. <code>b</code> refers to the same jar.\nb.coins = 9  #: The change is visible through both names.\nprint(a.coins)  #: So <code>a.coins</code> is 9.\n[[/iz]]'),
dict(tur='mc', konu=M, ad='The Value of self', soru='<p class="dsq-q">In the call <code>song.rate(4)</code>, what does the parameter <code>self</code> receive?</p>',
     sik=['The number <code>4</code>', 'The class <code>Song</code> itself', 'The object <code>song</code> refers to', 'The name of the method'], dogru=2,
     neden='The object to the left of the dot becomes the first argument. The 4 goes to the second parameter.'),
dict(tur='mc', konu=M, ad='Reading a Property', soru='<p class="dsq-q">In the class <code>Song</code>, the line <code>@property</code> stands above the method <code>minutes</code>. How do you read the value for an object called <code>song</code>?</p>',
     sik=['<code>song.minutes()</code>', '<code>song.minutes</code>', '<code>Song.minutes</code>', '<code>minutes(song)</code>'], dogru=1,
     neden='A property is read like an attribute. With parentheses, Python would get the number first and then try to call it, which is a <code>TypeError</code>.'),
dict(tur='klasik', konu=M, ad='A Phone Battery', yan=True, soru='<p class="dsq-q">Write a class <code>Phone</code>. A new phone has a battery of 100. Each hour of <code>use(hours)</code> takes 10 from it, and <code>charge()</code> fills it up again. If the battery is too low, <code>use</code> should raise a <code>ValueError</code>.</p>',
     cevap='[[py]]\nclass Phone:\n    def __init__(self):\n        self.battery = 100\n    def use(self, hours):\n        if hours * 10 > self.battery:\n            raise ValueError("battery low")\n        self.battery -= hours * 10\n    def charge(self):\n        self.battery = 100\n\nphone = Phone()\nphone.use(4)\nprint(phone.battery)\n[[/py]]<p>All phones start full, so <code>__init__</code> needs no parameter except <code>self</code>. The test comes before the subtraction, and the battery can never go below zero.</p>'),
dict(tur='kod', konu=M, ad='The Cart That Is Always Empty', yan=True, soru='<p class="dsq-q">There is something in the cart, yet the program says that it is empty. Python reports no error. Where is the mistake?</p>[[py]]\nclass Cart:\n    def __init__(self, items):\n        self.items = items\n    def is_empty(self):\n        return self.items == []\n\ncart = Cart(["tea", "jam"])\nif cart.is_empty:\n    print("Your cart is empty")\nelse:\n    print("Go to checkout")\n[[/py]]',
     cevap='<p>The parentheses are missing. <code>cart.is_empty</code> is the method itself, and nobody has called it. A method counts as true in an <code>if</code>, so the first branch always runs.</p><p>With a call, the program prints <code>Go to checkout</code>:</p><pre>if cart.is_empty():</pre>'),
dict(tur='kod', konu=N, ad='A Class Attribute', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nclass Playlist:\n    limit = 100\n\na = Playlist()\nb = Playlist()\na.limit = 5\nPlaylist.limit = 300\nprint(a.limit, b.limit)\n[[/py]]',
     cevap='<pre>5 300</pre><p><code>a.limit = 5</code> creates an attribute in <code>a</code> only, and Python finds that one first.</p><p><code>b</code> has nothing of its own, so Python reads the current value from the class.</p>'),
dict(tur='klasik', konu=N, ad='A List Everyone Shares', yan=True, soru='<p class="dsq-q">Emma signs up for physics, and suddenly Tom is taking it too. What went wrong, and how do you repair it?</p>[[py]]\nclass Student:\n    courses = []\n\n    def __init__(self, name):\n        self.name = name\n\nemma = Student("Emma")\ntom = Student("Tom")\nemma.courses.append("Physics")\nprint(tom.name, tom.courses)\n[[/py]]',
     cevap='<p><code>courses</code> is a class attribute, so there is a single list for all students, and <code>append</code> changes it.</p><p>Give each student a new list:</p><pre>def __init__(self, name):\n    self.name = name\n    self.courses = []</pre>'),
dict(tur='mc', konu=O, ad='Only __repr__', soru='<p class="dsq-q">A class defines <code>__repr__</code> but not <code>__str__</code>. What happens when you print one of its objects?</p>',
     sik=['You get a <code>TypeError</code>', 'An empty line is printed', 'The memory address is printed', 'The text from <code>__repr__</code> is printed'], dogru=3,
     neden='When there is no <code>__str__</code>, <code>str</code> and <code>print</code> use what <code>__repr__</code> returns.'),
dict(tur='klasik', konu=O, ad='Adding Two Times', soru='<p class="dsq-q">A class <code>Time</code> stores minutes and seconds. You want to write <code>a + b</code> for two times. Which special method do you need, and what should it return?</p>',
     cevap='[[py]]\nclass Time:\n    def __init__(self, m, s):\n        self.m, self.s = m + s // 60, s % 60\n    def __add__(self, other):\n        return Time(self.m + other.m, self.s + other.s)\n    def __str__(self):\n        return f"{self.m}:{self.s:02d}"\n\nprint(Time(3, 45) + Time(2, 30))\n[[/py]]<p>You need <code>__add__</code>. It should return a new <code>Time</code> and leave the other two as they were.</p>'),
dict(tur='kod', konu=K, ad='Which Method Runs?', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nclass Animal:\n    def sound(self):\n        return "..."\n    def speak(self):\n        return "It says " + self.sound()\n\nclass Dog(Animal):\n    def sound(self):\n        return "woof"\n\nprint(Animal().speak())\nprint(Dog().speak())\n[[/py]]',
     cevap='<pre>It says ...\nIt says woof</pre><p><code>Dog</code> inherits <code>speak</code>. Inside it, <code>self</code> is a <code>Dog</code>, so <code>self.sound()</code> finds the version in <code>Dog</code> first.</p>'),
dict(tur='kod', konu=K, ad='The Missing Call', yan=True, soru='<p class="dsq-q">Why does this program fail? Which line is missing?</p>[[py hata]]\nclass Song:\n    def __init__(self):\n        self.plays = 0\n\nclass LiveSong(Song):\n    def __init__(self, city):\n        self.city = city\n\nprint(LiveSong("Dublin").plays)\n[[/py]]',
     cevap='<p>The <code>__init__</code> of the subclass replaces the one in <code>Song</code>, so <code>plays</code> is never created.</p><p>Call the parent first:</p><pre>super().__init__()</pre>'),
dict(tur='mc', konu=V, ad='What @dataclass Writes', soru='<p class="dsq-q">Which of these does a plain <code>@dataclass</code> <strong>not</strong> write for you?</p>',
     sik=['<code>__init__</code>, to set the fields', '<code>__lt__</code>, to sort objects', '<code>__repr__</code>, to print them', '<code>__eq__</code>, to compare them'], dogru=1,
     neden='You get the ordering methods only if you ask for them with <code>@dataclass(order=True)</code>.'),
dict(tur='kod', konu=V, ad='Two Trips to Rome', yan=True, soru='<p class="dsq-q">What does this program print?</p>[[py yalniz]]\nfrom dataclasses import dataclass, field\n\n@dataclass\nclass Trip:\n    city: str\n    days: int = 2\n    photos: list = field(\n        default_factory=list)\n\na = Trip("Rome")\nb = Trip("Rome")\nprint(a == b, a.days)\na.photos.append("bridge.jpg")\nprint(a == b, len(b.photos))\n[[/py]]',
     cevap='<pre>True 2\nFalse 0</pre><ul><li>At first all the fields are equal, so the two trips are equal as well.</li><li><code>default_factory</code> gives every trip a list of its own. The photo goes into <code>a</code> only, and the trips are no longer equal.</li></ul>'),
]
