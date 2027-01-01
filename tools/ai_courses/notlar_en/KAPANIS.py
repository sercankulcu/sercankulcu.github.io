# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 40 lecture notes: comparing courses by six criteria, often-confused pairs, sorting a real problem into a course, six roadmaps, choosing electives.',
    lead=('A student who says "I want to work with images" faces Image Processing, Computer Vision, Medical Image '
          'Processing, Remote Sensing and several other courses at once, with names that sound alike and topics that '
          'overlap. The last chapter of the guide exists to sort out this pile. It teaches you to compare courses by '
          'asking the same six questions every time, to tell apart the pairs that tend to get confused, to work out which '
          'course a real problem belongs to, and to choose a track that matches your interests. Rather than repeating the '
          'summaries of the thirty-eight courses, these notes show how to use the map.'),
    ciktilar=[
        ('Six criteria', 'Describe a course by its approach, input, output, success measure, math load and data needs, '
                         'and use these criteria to compare two courses.'),
        ('Telling pairs apart', 'Distinguish often-confused pairs such as Image Processing and Computer Vision by the '
                                'question each one asks.'),
        ('Placing a problem', 'Break a problem into parts and say, with reasons, which course each part belongs to.'),
        ('Roadmaps', 'Describe the six roadmaps in order and choose a suitable track for a given goal.'),
        ('From interest to elective', 'Starting from your interests, rank elective courses by how many of those interests they '
                                'touch.'),
    ],
    bolumler=[
        dict(baslik='Comparing courses by six criteria', govde=[
            'Two courses may use the same algorithm, so a list of algorithms cannot tell them apart. Instead, the guide '
            'describes every course by answering the same six questions: <strong>approach</strong> (how the course treats '
            'a problem), <strong>input</strong>, <strong>output</strong>, <strong>success measure</strong>, '
            '<strong>math load</strong> and <strong>data needs</strong>. The large table in this chapter\'s slides gives each course\'s '
            'profile on these six criteria, the last two on separate slides; the profiles of four courses, taken from that table, are shown below.',
            ('tablo', ['Criterion', 'Image Processing', 'Computer Vision', 'Machine Learning', 'Data Mining'],
             [['<strong>Approach</strong>', 'pixel-level transformations', 'extracting meaning from images',
               'statistical learning', 'discovery-driven analysis'],
              ['<strong>Input</strong>', 'image', 'image or video', 'labeled or unlabeled examples',
               'large tables or transaction data'],
              ['<strong>Output</strong>', 'processed image or regions', 'label, box, depth, 3D structure',
               'a model that makes predictions', 'rules, clusters, outliers'],
              ['<strong>Success measure</strong>', 'visual quality, PSNR (peak signal-to-noise ratio)', 'accuracy, mAP, IoU',
               'error on unseen data', 'interestingness, support, confidence'],
              ['<strong>Math load</strong>', 'medium: convolution, Fourier', 'high: geometry, linear algebra',
               'high: linear algebra, probability, optimization', 'medium'],
              ['<strong>Data needs</strong>', 'little; learning not required', 'many labeled images',
               'moderate to large', 'large']]),
            ('ornek', 'Reading the table', '<p>Two comparisons can be read straight from the table.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Image Processing and Computer Vision.</strong> Both take an image as input, but their outputs '
             'differ: one produces a processed image, the other a label or a box. The success measures follow from this, '
             'visual quality (PSNR) on one side and accuracy, IoU (the overlap of a predicted box with the true one, as '
             'intersection over union) and mAP (average precision, averaged over the classes) on the other. Their data needs differ as well: '
             'image processing needs little data, while computer vision needs many labeled images.</li>'
             '<li><strong>Machine Learning and Data Mining.</strong> Their inputs are similar (examples, a table), but their '
             'outputs and measures diverge. Machine learning aims to reduce error on unseen data, whereas data mining finds '
             'rules, clusters or outliers and judges them by interestingness, support and confidence.</li>'
             '<li><strong>Overall.</strong> Of the six rows, output and success measure say the most. If you can state '
             'what a course produces and how that is judged, you have understood the course.</li></ol>'),
            'The math-load and data-needs rows are a <em>planning</em> tool: before choosing a course, they show whether '
            'you have the mathematics and the data it requires. The Optimization profile, for example, gives its math '
            'load as "the theory itself" and its data needs as "none", while Deep Learning gives its data needs as '
            '"large; needs GPUs".',
            ('hata', '<p>Reading the profiles as a ranking. The table does not say which course is better; it only shows '
             'what a course takes in, what it produces and how it is measured. A course with a medium math load is not '
             'worth less than one with a high load; it simply answers a different question.</p>'),
        ]),
        dict(baslik='Often-confused pairs', govde=[
            'Some pairs of courses are close in name, in algorithms or in applications, and the guide goes through such '
            'pairs one at a time. In most cases what separates them is not the algorithm but <em>the question being '
            'asked</em>. Here are four examples:',
            ('tablo', ['Pair', 'Difference'],
             [['Image Processing ↔ Computer Vision', 'In image processing both the input and the output are images; in '
                                                      'computer vision the input is an image and the output is meaning: '
                                                      'a label, a box, depth.'],
              ['Machine Learning ↔ Data Mining', 'They share algorithms, but machine learning (ML) aims to predict new examples while data '
                                                  'mining aims to discover patterns in data.'],
              ['Artificial Intelligence ↔ Machine Learning', 'Artificial intelligence (AI) is the overall framework; ML is the part of it that '
                                                              'focuses on learning from data.'],
              ['Data Science ↔ Data Mining', 'Data science covers the whole path from question to decision; data mining '
                                              'concentrates on the pattern-finding step.']]),
            'These four rows show three kinds of relation. Image Processing and Computer Vision share <em>the same input '
            'but produce different outputs</em>. Machine Learning and Data Mining have <em>shared methods but different '
            'goals</em>. Artificial Intelligence and Machine Learning, like Data Science and Data Mining, stand in a '
            '<em>framework and part</em> relation, with one contained in the other. Knowing which kind of relation a pair '
            'has will stay with you longer than a memorized table.',
            ('ornek', 'One method, two questions', '<p>Suppose we run the same clustering algorithm on a supermarket\'s '
             'sales table.</p>'
             '<ol class="nt-steps">'
             '<li>If the goal is to find out which customer groups exist, the result is a discovery, and the clusters are '
             'judged by how interesting and interpretable they are. That is a <strong>data mining</strong> question.</li>'
             '<li>If the goal is to decide which group a new customer belongs to and predict their next purchase, the '
             'clusters are used to make predictions on new examples and are measured by error on unseen data. That is a '
             '<strong>machine learning</strong> question.</li>'
             '<li>The algorithm is identical; what changes is how the output is used and how success is measured.</li></ol>'),
            ('hata', '<p>Concluding that two courses teach the same thing and taking one is enough. A shared method does not '
             'make a shared subject: <a href="Chapter_17_Image_Processing.html">Image Processing</a> and '
             '<a href="Chapter_18_Computer_Vision.html">Computer Vision</a> work on the same images for different '
             'purposes, and neither can replace the other.</p>'),
        ]),
        dict(baslik='Placing a real problem in a course', govde=[
            'Real problems do not come labeled with a course name; they come as "a hospital", "an online shop" or "a '
            'drone". To place a problem, first break it into parts. Three questions do most of the work: what is the '
            'input, what should the output be, and how will success be measured? The answers for each part match a row of '
            'the profile table. Most problems belong not to one course but to <strong>two or three</strong>, and the real '
            'work lies in separating each course\'s share.',
            ('ornek', 'Outlining tumors', '<p><em>Problem:</em> Automatically outline the tumors in a hospital\'s MRI '
             'scans.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Input and output.</strong> An image goes in and regions come out: this is segmentation, core '
             'territory for image processing and computer vision.</li>'
             '<li><strong>Context.</strong> The data are clinical, labels are scarce, and the decision concerns health and '
             'carries accountability. Success is measured by how well the outline overlaps the one drawn by an expert. These factors turn generic segmentation into medical image processing.</li>'
             '<li><strong>Answer.</strong> Medical Image Processing, Computer Vision and Image Processing.</li></ol>'),
            ('ornek', '"Customers who bought this also bought"', '<p><em>Problem:</em> Build a "customers who bought this '
             'also bought" list for an online shop.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Part 1.</strong> Finding which products are bought together means searching transaction data '
             'for patterns, that is, association rules, a data mining technique.</li>'
             '<li><strong>Part 2.</strong> Presenting the relations found to the user as a ranked list is the job of '
             'information retrieval and recommender systems. Success means that the products the user goes on to buy appear near '
             'the top of the list.</li>'
             '<li><strong>Answer.</strong> Information Retrieval and Recommender Systems, and Data Mining.</li></ol>'),
            ('ornek', 'A drone staying level in the wind', '<p><em>Problem:</em> A drone learns by trial and error to stay '
             'level in the wind.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Are there labels?</strong> No. No teacher supplies the correct move; there is only a reward for '
             'staying level, and success is the total reward collected. Learning by trial and error from a reward is the question studied in '
             '<a href="Chapter_07_Reinforcement_Learning.html">Reinforcement Learning</a>.</li>'
             '<li><strong>Body and sensors.</strong> The vehicle is a physical system, and sensing and actuation belong to '
             'robotics.</li>'
             '<li><strong>Answer.</strong> Reinforcement Learning and Robotics.</li></ol>'),
            'The same method worked in all three examples: first pin down the input, the output and the measure, then '
            'match each part to a course profile. Every "Which course?" question in the guide can be answered this way.',
        ]),
        dict(baslik='Roadmaps', govde=[
            'Choosing a course is a single decision; choosing a <em>track</em> is a sequence of them. The guide proposes '
            'six tracks of six courses each, ordered from foundations to specialization. The tracks intersect: Linear '
            'Algebra, for example, opens three tracks, and Deep Learning appears in three.',
            ('tablo', ['Track', 'Aim', 'Order'],
             [['<strong>Vision track</strong>', 'Systems that make sense of images',
               'Linear Algebra → Signal Processing → Image Processing → Computer Vision → Deep Learning → '
               'Medical Imaging'],
              ['<strong>Language track</strong>', 'Systems that work with text and speech',
               'Probability &amp; Statistics → Machine Learning → NLP → Deep Learning → Generative Models → '
               'IR &amp; Recommenders'],
              ['<strong>Data track</strong>', 'Turning data into decisions and forecasts',
               'Probability &amp; Statistics → Data Science → Data Mining → Big Data → Time Series → Social Network '
               'Analysis'],
              ['<strong>Robotics track</strong>', 'Sensing and acting in the physical world',
               'Linear Algebra → Optimization → Robotics → Reinforcement Learning → Multi-Agent Systems → Embedded AI'],
              ['<strong>Theory track</strong>', 'Preparing for research',
               'Linear Algebra → Probability &amp; Statistics → Optimization → Information Theory → Graphical Models → '
               'Machine Learning'],
              ['<strong>Production track</strong>', 'Turning a model into a real product',
               'Machine Learning → Deep Learning → GPU &amp; Parallel Computing → MLOps → Embedded AI → '
               'AI in Cybersecurity']]),
            ('ornek', 'Following two tracks together', '<p>A student wants to follow the Language track and the Production '
             'track at the same time.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Find the shared courses.</strong> Language: Probability &amp; Statistics, Machine Learning, '
             'NLP, Deep Learning, Generative Models, IR &amp; Recommenders. Production: Machine Learning, Deep '
             'Learning, GPU, MLOps, Embedded AI, AI in Cybersecurity. Machine Learning and Deep Learning appear in both '
             '(2 courses).</li>'
             '<li><strong>Total.</strong> <span class="m">6 + 6 − 2 = 10</span> courses, since each shared course is taken '
             'only once.</li>'
             '<li><strong>Result.</strong> The second track adds just 4 courses rather than 6. Because tracks intersect, '
             'a second one comes cheap.</li></ol>'),
            'The tracks are a suggested order, not a requirement. They answer the question "for this goal, which course '
            'should I look at first?", and the early courses make the later ones easier; the actual prerequisites are listed in each course chapter.',
        ]),
        dict(baslik='From interest to elective', govde=[
            'The guide also groups courses under eight interests: images and video, language and speech, data and '
            'business, robots and the physical world, mathematics and theory, systems and hardware, trust-society-health, '
            'and games and decision making. A course may appear under several interests. The selection rule is simple: '
            'choose one or more interests and rank the courses by how many of them each one touches.',
            ('ornek', 'Choosing two interests together', '<p>A student chooses "Images and video" and "Trust, society and '
             'health".</p>'
             '<ol class="nt-steps">'
             '<li><strong>First list.</strong> Images and video: Image Processing, Computer Vision, Medical Image '
             'Processing, Remote Sensing, Computer Graphics, Biometric Systems, Digital Signal Processing, Deep '
             'Learning (8 courses).</li>'
             '<li><strong>Second list.</strong> Trust, society and health: Explainable AI and AI Ethics, AI in '
             'Cybersecurity, Medical Image Processing, Bioinformatics, Biometric Systems (5 courses).</li>'
             '<li><strong>Counting.</strong> Medical Image Processing and Biometric Systems are on both lists, so each '
             'touches 2 interests. There are <span class="m">8 + 5 − 2 = 11</span> distinct courses, and the remaining 9 '
             '(6 + 3) touch 1 interest each.</li>'
             '<li><strong>Ranking.</strong> Medical Image Processing and Biometric Systems come first. The student can '
             'start with them and then branch out to single-interest courses such as Computer Vision and Explainable '
             'AI.</li></ol>'),
            'The ranking is a starting point, not a decision. Choosing by interest does not do away with prerequisites: '
            'if a chosen course has any, they come first.',
            ('hata', '<p>Picking only the courses that touch the most interests. A course that touches many interests is '
             'often a crossroads course and may not go deep into any one of them. The course at the top of the ranking '
             'and the course that teaches the topic you care about most may well be different.</p>'),
        ]),
    ],
    ozet=[
        'Courses are distinguished not by their algorithms but by six criteria: approach, input, output, success measure, '
        'math load and data needs. Output and success measure say the most.',
        'Often-confused pairs come in three kinds: same input but different output, shared methods but different goals, '
        'and framework and part.',
        'A problem is broken into parts by input, output and success measure; most problems combine several courses.',
        'Six roadmaps (vision, language, data, robotics, theory and production) lead from foundations to specialization '
        'and intersect one another.',
        'Choosing by interest ranks courses by how many interests they touch; the ranking is a starting point and does not '
        'replace prerequisites.',
    ],
    sorular=[
        ('How do the output and success measure rows differ between the profiles of Image Processing and Computer Vision?',
         'For Image Processing the output is a processed image or regions and the measure is visual quality, PSNR. For '
         'Computer Vision the output is a label, box, depth or 3D structure and the measure is accuracy, mAP and IoU. The '
         'input is the same; it is the goal of extracting meaning that changes the output and the measure.'),
        ('In an interest selection, list A has 6 courses and list B has 4, with 2 courses on both lists. How many '
         'distinct courses are there, and how many of them touch 2 interests?',
         'There are <span class="m">6 + 4 − 2 = 8</span> distinct courses. The 2 courses on both lists touch 2 '
         'interests, and the other 6 touch 1.'),
        ('Each track has 6 courses. A student follows two tracks that share 2 courses. How many courses does the student '
         'take?',
         '<span class="m">6 + 6 − 2 = 10</span> courses. Shared courses are taken only once, so the second track adds 4 '
         'courses.'),
        ('A course appears in position 5, 4 and 2 in the lists of three tracks. Which course is it, and which tracks are '
         'they?',
         'Deep Learning: 5th in the Vision track, 4th in the Language track and 2nd in the Production track (count the '
         'positions in the track orders).'),
        ('Controlling an oven\'s temperature with rules such as "a bit hot" and "very hot": which course is this, and why '
         'is it not Machine Learning?',
         'Fuzzy Logic: control through linguistic rules without sharp boundaries is the classic application of this '
         'course. Nothing is learned from examples here; the rules are written by hand.'),
        ('Which courses are involved in catching unusual connections in a bank\'s network traffic?',
         'Outlier detection comes from data mining. Because attackers adapt, it is also a cybersecurity problem. Answer: '
         'Data Mining and AI in Cybersecurity.'),
    ],
    ileri=[
        'S. Russell and P. Norvig, <em>Artificial Intelligence: A Modern Approach</em>: presents the branches of artificial '
        'intelligence side by side in a single book, giving broad background for the map in this guide.',
        'T. M. Mitchell, <em>Machine Learning</em> (1997): defines machine learning through its measures and methods; a good '
        'place to start for seeing how it differs from data mining and statistics.',
        'T. Hastie, R. Tibshirani and J. Friedman, <em>The Elements of Statistical Learning</em>: treats the methods that '
        'statistics and machine learning share in mathematical depth; suited to readers on the Theory track.',
    ],
)
