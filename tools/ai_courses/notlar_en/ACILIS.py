# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 1 lecture notes: why the guide exists, how AI, ML, ANN and DL nest, the six parts, four kinds of relation between courses, and how to read the map.',
    lead=('A student who says "I want to build a system that finds disease in images" could reasonably end up in any of four '
          'courses: Machine Learning, Image Processing, Computer Vision or Medical Image Processing. Each of them is a correct '
          'answer, and none of them is enough on its own. AI and data as a field consists of thirty-eight courses that build '
          'on one another and borrow one another\'s methods, so before studying them one at a time it pays to know where each '
          'one sits. These notes accompany the opening chapter of the guide. They explain how the map is drawn, how to read '
          'its symbols and what its numbers tell us.'),
    ciktilar=[
        ('Purpose of the guide', 'Explain that the guide maps the courses instead of teaching them, and list the questions '
                                 'it answers about each one.'),
        ('Nested terms', 'Draw artificial intelligence, machine learning, neural networks and deep learning as nested sets, '
                         'and place a given system in the correct ring.'),
        ('Six parts', 'Know how the thirty-eight courses are divided among the six parts, and assign a problem to the right '
                      'part.'),
        ('Kinds of relation', 'Distinguish the subfield, builds-on, shares-methods and application relations, and read a '
                              'single relation from the side of either course.'),
        ('Where the course fits', 'Interpret the counts of links between parts and the hub courses, and read the guide front '
                                'to back, by interest or by comparison.'),
    ],
    bolumler=[
        dict(baslik='What does the guide map?', govde=[
            'The guide has forty chapters. The first is this introduction and the last covers comparisons and roadmaps; each '
            'of the thirty-eight chapters in between, 2 to 39, presents one university course. The goal is not to teach those '
            'courses but to map them: what question each course asks, which tools it shares with other courses, and where '
            'it goes its own way.',
            'For that reason every chapter follows the same pattern: the course\'s question in one sentence, a definition, a '
            'brief history, the core concepts, prerequisites, neighboring courses, applications and tools. The full syllabus, '
            'formula derivations, assignments and code examples are left out on purpose, since they belong in the course\'s '
            'own textbook. The lecture notes that accompany each chapter stay within the same limits: they illustrate the '
            'three main ideas of the course\'s first week with small examples and go no further.',
            ('tablo', ['In the guide', 'Not in the guide'],
             [['The core question and concepts of each course', 'The full syllabus of any course'],
              ['A short history and a typical workflow', 'Formula derivations'],
              ['Prerequisites and neighboring courses', 'Assignments and coding exercises'],
              ['Overlap and difference tables', 'A textbook that could replace the course'],
              ['Applications and tools', '']]),
            ('tanim', 'Map and course', 'A <em>course</em> teaches a subject; a <em>map</em> shows how courses relate to one '
             'another. The map tells us which course to choose, and the course teaches us what is in it.'),
            ('ornek', 'Four courses, one problem', '<p>"A system that detects pneumonia in chest X-rays" lies where four '
             'courses meet, which is exactly the situation in which a map proves useful.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Generalization.</strong> The system learns from labeled X-rays, which is the subject of '
             '<a href="Chapter_03_Machine_Learning.html">Machine Learning</a>.</li>'
             '<li><strong>The image itself.</strong> Operations such as denoising and segmentation come from '
             '<a href="Chapter_17_Image_Processing.html">Image Processing</a>.</li>'
             '<li><strong>What the image shows.</strong> Finding the region with pneumonia and naming it is the job of <a href="Chapter_18_Computer_Vision.html">Computer Vision</a>.</li><li><strong>The rules of the domain.</strong> Medical image formats, labeling and accountability in diagnosis '
             'are covered by <a href="Chapter_20_Medical_Image_Processing.html">Medical Image Processing</a>.</li>'
             '</ol><p>The guide\'s relation table lists Medical Image Processing as an application '
             'area of both Image Processing and Computer Vision, so those two should come first.</p>'
             '<p>The map replaces the question "which course should I take?" with "which part of this problem belongs to '
             'which course?"</p>'),
        ]),
        dict(baslik='Nested terms: AI ⊃ ML ⊃ ANN ⊃ DL', govde=[
            'In everyday speech, "artificial intelligence", "machine learning" and "deep learning" are often used '
            'interchangeably. In fact they form four nested rings, each one a subfield of the ring that surrounds it. Read the ⊃ sign in the heading as "contains": AI ⊃ ML says that artificial intelligence contains machine learning.',
            ('tablo', ['Ring', 'Examples of methods it contains', 'Course in the guide'],
             [['Artificial Intelligence (AI)', 'search, planning, logic, expert systems', 'Chapter 2'],
              ['Machine Learning (ML)', 'decision trees, support vector machines, k-means', 'Chapter 3'],
              ['Artificial Neural Networks (ANN)', 'perceptron, multilayer network', 'Chapter 4'],
              ['Deep Learning (DL)', 'convolutional networks, transformers', 'Chapter 5']]),
            'There is no need to know the methods named in the table yet; each is explained in its own chapter. The guide\'s relation table records the same nesting: Machine Learning is a subfield of Artificial Intelligence, '
            'Neural Networks is a subfield of Machine Learning, and Deep Learning is a subfield of Neural Networks. Every deep '
            'learning model is therefore a neural network, every neural network is a learning method, and every learning '
            'method is part of AI. The reverse does not hold, because not every AI system learns.',
            ('ornek', 'Placing four systems in the rings', '<p>To find the innermost ring a system reaches, ask three '
             'questions in turn: (1) Does it rely on rules or search, or does it learn from examples? (2) If it learns, is '
             'the model a neural network? (3) Does the network have many layers, and does it find the useful features of raw data (its representation) by itself?</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>System</th><th>Question 1</th>'
             '<th>Question 2</th><th>Question 3</th><th>Innermost ring</th></tr></thead><tbody>'
             '<tr><td>A chess program that searches through moves and picks the best one</td><td>search</td><td>—</td>'
             '<td>—</td><td>AI only</td></tr>'
             '<tr><td>A decision-tree filter trained on labeled emails</td><td>learns</td><td>no</td><td>—</td>'
             '<td>ML</td></tr>'
             '<tr><td>A small network with one hidden layer</td><td>learns</td><td>yes</td><td>no</td><td>ANN</td></tr>'
             '<tr><td>A convolutional network with hundreds of layers that learns from raw images</td><td>learns</td>'
             '<td>yes</td><td>yes</td><td>DL</td></tr></tbody></table></div>'
             '<p>A system belongs to its innermost ring and to every ring outside it, so the network in the last row is '
             'also an example of ANN, ML and AI. The question "which rings does it belong to?" has more than one answer, '
             'but "which is the innermost?" has exactly one.</p>'),
            ('hata', '<p>Treating "AI" and "deep learning" as synonyms. Deep learning is currently the most visible part of '
             'AI, but search, logic and rule-based systems are AI as well. Data mining is another term that often gets '
             'mixed in. It is not one of these rings; it is a neighboring course that shares methods with machine learning '
             '(see below).</p>'),
        ]),
        dict(baslik='Six parts, thirty-eight courses', govde=[
            'The guide groups the thirty-eight courses into six parts by subject, placing each course alongside the courses '
            'with which it shares the most questions.',
            ('tablo', ['Part', 'Courses', 'Course list (chapter numbers)'],
             [['I. Core', '4', 'Artificial Intelligence (2), Machine Learning (3), Neural Networks (4), Deep Learning (5)'],
              ['II. Branches of AI', '10', 'Natural language processing (6), reinforcement learning (7), pattern recognition '
               '(8), fuzzy logic (9), evolutionary optimization (10), expert systems (11), probabilistic graphical models '
               '(12), generative models (13), multi-agent systems (14), explainable AI and ethics (15)'],
              ['III. Signals, Images and Audio', '9', 'Digital signal processing (16), image processing (17), computer '
               'vision (18), speech and audio (19), medical image processing (20), remote sensing (21), computer graphics '
               '(22), robotics (23), biometrics (24)'],
              ['IV. Data', '6', 'Data mining (25), data science (26), big data (27), information retrieval and '
               'recommenders (28), time series (29), social network analysis (30)'],
              ['V. Mathematical Foundations', '4', 'Linear algebra (31), probability and statistics (32), optimization '
               '(33), information theory (34)'],
              ['VI. Systems and Applications', '5', 'MLOps, that is, putting machine learning models into service and running them (35), embedded AI (36), GPU programming and parallel computing '
               '(37), AI in cybersecurity (38), bioinformatics (39)'],
              ['<strong>Total</strong>', '<strong>38</strong>', '']]),
            'The counts add up to 4 + 10 + 9 + 6 + 4 + 5 = 38. Branches of AI is the largest part, because artificial '
            'intelligence divides into many subfields that ask very different questions. Core and Mathematical Foundations '
            'tie for smallest, yet they have the most relations per course (see below).',
            ('ornek', 'Assigning a problem to a part', '<p>The six parts can also be used to place a problem. Consider three '
             'examples.</p>'
             '<ul><li><strong>"Recommend a film to a viewer."</strong> The input is past user behavior and the output is a '
             'ranked list, which puts the problem in part IV, Data, under Information Retrieval and Recommender Systems. The '
             'guide links this course to Linear Algebra (matrix factorization), Data Mining and Social Network Analysis.</li>'
             '<li><strong>"Identify the speaker and the words in a recording."</strong> The input is a signal, so this is '
             'part III, Speech and Audio, with Digital Signal Processing as a prerequisite.</li>'
             '<li><strong>"Fit a trained model onto the chip inside a watch."</strong> The difficulty lies not in the model '
             'but in running it, which makes this part VI, Embedded AI. The guide treats this course as an application area '
             'of Deep Learning (storing numbers in fewer bits, dropping unimportant weights, building small models).</li></ul>'
             '<p>The deciding questions are "what is the input?" and "is the course about methods, data or systems?" A '
             'problem often touches several parts. The map does not hide this; the relation table makes it visible.</p>'),
        ]),
        dict(baslik='Four kinds of relation between courses', govde=[
            'Knowing that two courses are neighbors is not enough; we also need to know what kind of neighbors they are. The '
            'guide assigns every relation to one of four kinds.',
            ('tablo', ['Kind', 'Meaning', 'Example in the guide', 'Number of relations'],
             [['<strong>subfield</strong>', 'Inherits all of the other course\'s concepts and adds new ones',
               'Deep Learning → Neural Networks', '10'],
              ['<strong>builds on</strong>', 'The other course comes first and this one is built on top of it',
               'Computer Vision → Image Processing', '21'],
              ['<strong>shares methods</strong>', 'Uses the same tools but asks different questions',
               'Data Mining ↔ Machine Learning', '54'],
              ['<strong>application</strong>', 'Applies the other course\'s methods to one domain, subject to that domain\'s '
               'rules', 'Medical Image Processing → Computer Vision', '11'],
              ['<strong>Total</strong>', '', '', '<strong>96</strong>']]),
            'That makes 10 + 21 + 54 + 11 = 96 relations in total. More than half of them (54, or about 56 percent) are '
            'shared methods. Most courses in the field borrow the same tools, most often from machine learning, data mining '
            'and natural language processing, and they differ mainly in their questions, goals and data. Of the 21 builds-on relations, 14 '
            'point to just two courses: seven courses build on Probability and Statistics and seven on Linear Algebra.',
            'The ten subfield relations point in four directions: six to Artificial Intelligence (Machine Learning, Natural '
            'Language Processing, Fuzzy Logic, Evolutionary Optimization, Expert Systems, Multi-Agent Systems), two to '
            'Machine Learning (Neural Networks, Reinforcement Learning), one to Neural Networks (Deep Learning) and one to '
            'Deep Learning (Generative Models). The eleven application relations come from only seven courses: Medical Image '
            'Processing, Remote Sensing, Biometrics, MLOps, Embedded AI, AI in Cybersecurity and Bioinformatics.',
            ('ornek', 'Reading a relation from both sides', '<p>The guide stores each relation once and shows it in the '
             'presentations of both courses. Whatever A\'s presentation says about B, B\'s presentation states the same '
             'relation about A. Here are two relations read from both sides.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Record</th><th>In the first course\'s '
             'presentation</th><th>In the second course\'s presentation</th></tr></thead><tbody>'
             '<tr><td>Deep Learning — subfield — Neural Networks</td><td>This course is a subfield of Artificial Neural Networks</td><td>Deep Learning is a subfield of this course</td></tr>'
             '<tr><td>Medical Image Processing — application — Image Processing</td><td>This course applies the methods of Image Processing</td><td>Medical Image Processing applies the methods of this course</td></tr></tbody></table></div>'
             '<p>Each sentence is phrased from the reader\'s own course, but the content is the same. Direction matters: '
             '"subfield", "builds on" and "application" are asymmetric (Neural Networks is not a subfield of Deep '
             'Learning), whereas "shares methods" reads the same from either side.</p>'),
            ('hata', '<p>Taking "share methods" to mean "are the same course". The guide\'s note on Data Mining and Machine '
             'Learning reads: same algorithms, but the goal is discovery, not prediction. When the same tool is aimed at a '
             'different question, the result is a separate course.</p>'),
        ]),
        dict(baslik='Comparison criteria', govde=[
            'To separate two courses that look similar, the guide puts the same six questions to every course and shows the '
            'answers in the "At a glance" table of each chapter. The chapter opens with the course\'s core question in one sentence, '
            'followed by these six criteria.',
            ('tablo', ['Criterion', 'What it asks'],
             [['Approach', 'The way of thinking the course brings to a problem: search, statistics, logic, transforms…'],
              ['Input', 'What kind of data or specification does the course start from?'],
              ['Output', 'What does it produce in the end: a decision, a model, an image, a report…'],
              ['Success measure', 'How do we know a solution is good?'],
              ['Math load', 'How much mathematics does it depend on, and of what kind?'],
              ['Data needs', 'How much data does it need, and can it work without any?']]),
            ('ornek', 'Telling two neighbors apart with six criteria', '<p>Machine Learning and '
             '<a href="Chapter_25_Data_Mining.html">Data Mining</a> share methods. Here are their profiles from the guide '
             'side by side.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Criterion</th><th>Machine Learning</th>'
             '<th>Data Mining</th></tr></thead><tbody>'
             '<tr><td>Approach</td><td>statistical learning</td><td>discovery-driven analysis</td></tr>'
             '<tr><td>Input</td><td>labeled or unlabeled examples</td><td>large tables or transaction data</td></tr>'
             '<tr><td>Output</td><td>a model that makes predictions</td><td>rules, clusters, outliers</td></tr>'
             '<tr><td>Success measure</td><td>error on unseen data</td><td>interestingness, support, confidence</td></tr>'
             '<tr><td>Math load</td><td>high: linear algebra, probability, optimization</td><td>medium</td></tr>'
             '<tr><td>Data needs</td><td>moderate to large</td><td>large</td></tr></tbody></table></div>'
             '<p>Support and confidence measure how often a discovered rule occurs in the data and how often it turns out to be true (Chapter 25). The answers differ on all six rows, but most of the difference lies in the approach, the output and the '
             'success measure. The two courses may run the same algorithms, yet one uses them to make predictions on new '
             'examples and the other to discover patterns in the data. The same clustering algorithm might appear both in '
             'a data mining study that segments customers and in the unsupervised learning part of a machine learning '
             'course. What separates the two is how success is measured.</p>'),
            'The same six criteria underlie the comparison tables in the guide\'s final chapter. Whenever two courses get '
            'confused, the quickest fix is to put their "At a glance" tables side by side and see which criteria they differ on.',
        ]),
        dict(baslik='Links, hubs and how to read the guide', govde=[
            'Summarizing the map in numbers shows which courses touch many others. The table below counts the relations '
            'between each pair of parts, with each part\'s internal relations on the diagonal.',
            ('tablo', ['', 'I', 'II', 'III', 'IV', 'V', 'VI'],
             [['<strong>I. Core</strong>', '3', '13', '2', '3', '8', '5'],
              ['<strong>II. Branches</strong>', '13', '7', '9', '3', '5', '2'],
              ['<strong>III. Signals, Images, Audio</strong>', '2', '9', '10', '2', '3', '3'],
              ['<strong>IV. Data</strong>', '3', '3', '2', '5', '5', '4'],
              ['<strong>V. Mathematics</strong>', '8', '5', '3', '5', '2', '0'],
              ['<strong>VI. Systems and Applications</strong>', '5', '2', '3', '4', '0', '2']]),
            'The diagonal sums to 3 + 7 + 10 + 5 + 2 + 2 = 29, so 29 of the 96 relations stay within a part and 67 (about '
            '70 percent) bridge two parts. The densest bridge links Core and Branches of AI (13), followed by Branches with '
            'Signals, Images and Audio (9) and Core with Mathematical Foundations (8). The table also contains a zero: no '
            'relation is recorded directly between the Mathematical Foundations courses and the Systems and Applications '
            'courses, so any connection between them passes through another course.',
            ('h3', 'Hub courses'),
            'The number of relations a course has is its degree in the map. Averaged over the thirty-eight courses, the '
            'degree is 2 · 96 / 38 ≈ 5.05, since each relation counts for two courses. Courses well above this average are '
            'the hubs.',
            ('tablo', ['Course', 'Relations', 'By kind'],
             [['Machine Learning', '15', '3 subfield, 3 builds on, 6 shares methods, 3 application'],
              ['Deep Learning', '9', '2 subfield, 1 builds on, 5 shares methods, 1 application'],
              ['Artificial Intelligence', '8', '6 subfield, 1 builds on, 1 shares methods'],
              ['Computer Vision', '8', '1 builds on, 4 shares methods, 3 application'],
              ['Data Mining', '8', '1 builds on, 6 shares methods, 1 application'],
              ['Probability and Statistics', '8', '7 courses build on it, 1 shares methods'],
              ['Natural Language Processing', '7', '1 subfield, 6 shares methods'],
              ['Linear Algebra', '7', '7 courses build on it']]),
            'Machine Learning leads by a wide margin with 15 relations (3 + 3 + 6 + 3 = 15). Two of the top eight, '
            'Probability and Statistics and Linear Algebra, are mathematical foundations, and they are also the courses that '
            'the most other courses build on (seven each). Skipping a hub makes many neighboring courses harder, because '
            'those courses rest on it.',
            ('ornek', 'The fifteen neighbors of Machine Learning', '<p>Let us sort the fifteen relations by kind and name '
             'the neighbors in each group, reading from the course\'s own point of view.</p>'
             '<ul><li><strong>Subfield (3).</strong> Machine Learning is a subfield of Artificial Intelligence, and Neural '
             'Networks and Reinforcement Learning are subfields of it.</li>'
             '<li><strong>Builds on (3).</strong> Linear Algebra (feature vectors), Probability and Statistics '
             '(generalization error) and Optimization (loss minimization) come before it.</li>'
             '<li><strong>Shares methods (6).</strong> Pattern Recognition, Probabilistic Graphical Models, Explainable AI, '
             'Data Mining, Data Science and Information Theory.</li>'
             '<li><strong>Application (3).</strong> MLOps, AI in Cybersecurity and Bioinformatics apply machine '
             'learning methods.</li></ul>'
             '<p>This is why machine learning is both a region of the map and one of its hubs: some courses are built on '
             'top of it (Neural Networks, Reinforcement Learning), its foundations lie beneath it, courses that share its methods sit beside it, and its '
             'applications lie beyond it.</p>'),
            ('h3', 'How to read the guide'),
            'There are four ways to read the guide. <strong>Front to back:</strong> the core courses (Chapters 2–5) provide '
            'the shared vocabulary for the whole map, so start with them. <strong>By interest</strong> (images, language, '
            'data, robotics): begin with the part that interests you and work backwards through the prerequisite tables. '
            '<strong>By comparison:</strong> open the "Where It Differs" slides of two courses you tend to confuse and read '
            'them side by side. <strong>Choosing electives:</strong> consult the '
            '<a href="Chapter_40_Comparisons_and_Roadmaps.html">roadmaps</a> in the last chapter, which suggest groups of '
            'courses that fit well together. The relation badges in each chapter and the interactive map (click a course '
            'and its neighbors light up) bring all four approaches together.',
        ]),
    ],
    ozet=[
        'The guide does not teach the thirty-eight courses; it maps them, showing what question each one asks, what it '
        'shares with others and where it differs.',
        'The terms are nested: AI ⊃ ML ⊃ ANN ⊃ DL. Every deep learning model is a neural network, but not every AI system '
        'learns (a chess program that searches is AI and nothing more).',
        'The courses fall into six parts: Core 4, Branches 10, Signals-Images-Audio 9, Data 6, Mathematics 4, Systems and '
        'Applications 5 (38 in all).',
        'There are four kinds of relation (subfield 10, builds on 21, shares methods 54, application 11; 96 in all), and each '
        'relation appears in the same form in the presentations of both courses.',
        'Machine learning (15 relations) and the mathematical foundations (probability and statistics, linear algebra) are '
        'the hubs of the map, and about 70 percent of the 96 relations (67) are bridges between two parts.',
    ],
    sorular=[
        ('How far into the rings AI ⊃ ML ⊃ ANN ⊃ DL does each system reach? (a) A navigation app that finds the shortest '
         'route on a map with the A* search algorithm. (b) A decision tree trained on labeled data that presents its decision as a set of '
         '"if–then" rules. (c) A convolutional network with dozens of layers for face recognition.',
         '(a) AI only, because it searches and does not learn. (b) ML, because it learns but is not a neural network. '
         '(c) DL, because it is a neural network with many layers, which also makes it an example of ANN, ML and AI.'),
        ('The six parts contain 4, 10, 9, 6, 4 and 5 courses. How many courses is that in total, and how many chapters does '
         'the guide have?',
         '4 + 10 + 9 + 6 + 4 + 5 = 38 courses. The guide has 40 chapters: 38 course chapters (2–39), an opening chapter (1) '
         'and a closing chapter (40).'),
        ('The relation counts are subfield 10, builds on 21, shares methods 54 and application 11. How many relations are '
         'there in all? What percentage of the total is shares methods? What is the average number of neighbors per '
         'course?',
         'The total is 10 + 21 + 54 + 11 = 96. Shares methods accounts for 54/96 = 0.5625, about 56 percent. Since each '
         'relation counts for two courses, the average number of neighbors is 2 · 96 / 38 = 192/38 ≈ 5.05.'),
        ('One record reads "Bioinformatics — application — Data Mining". Write this relation as a sentence from the point '
         'of view of Data Mining. Which kinds of relation are directional, that is, read differently from the two sides?',
         'In the Data Mining presentation: "Bioinformatics applies the methods of this course." In the Bioinformatics '
         'presentation: "This course applies the methods of Data Mining." Subfield, builds on and application are '
         'directional; shares methods reads the same from both sides.'),
        ('Row I of the part-to-part table reads 3, 13, 2, 3, 8, 5. How many relations does the Core part have with other '
         'parts, and what percentage of the 67 cross-part relations is that?',
         'The diagonal entry (3) lies within the part and the rest are bridges: 13 + 2 + 3 + 8 + 5 = 31. Since 31/67 ≈ '
         '0.46, about 46 percent of all bridges touch Core.'),
        ('Machine Learning and Data Mining use the same clustering algorithm. Which criteria still separate the two '
         'courses?',
         'Approach (statistical learning / discovery-driven analysis), output (a model that makes predictions / rules, '
         'clusters, outliers) and success measure (error on unseen data / interestingness, support, confidence). Even with '
         'a shared algorithm, the goal and the definition of success differ; as the guide\'s note puts it, same algorithms, '
         'but the goal is discovery, not prediction.'),
    ],
    ileri=[
        'S. Russell and P. Norvig, <em>Artificial Intelligence: A Modern Approach</em>: covers the whole field of AI through '
        'search, knowledge, uncertainty and learning, and is the standard textbook for the "Artificial Intelligence" ring '
        'of the map.',
        'I. Goodfellow, Y. Bengio and A. Courville, <em>Deep Learning</em> (2016): brings deep learning together in one book, '
        'including its mathematical foundations (linear algebra, probability, numerical computation), and lays the '
        'groundwork for the innermost ring.',
    ],
)
