# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 40 lecture notes: comparing courses by six criteria, often-confused '
             'pairs, sorting a real problem into a course, six roadmaps and choosing electives by interest.'),
    lead=('When a student says "I want to work with images", Image Processing, Computer Vision, Medical Image Processing, '
          'Remote Sensing and several more courses are all on the table; the names sound alike and the topics overlap. '
          'The last chapter of the guide is there to sort out this pile. We learn to compare courses with the same six '
          'questions every time, to tell apart pairs that tend to get mixed up, to find which course a real problem '
          'belongs to, and to pick a track by interest. These notes do not repeat the summaries of the thirty-eight '
          'courses; they show how to use the map.'),
    ciktilar=[
        ('Six criteria', 'Describe a course by its approach, input, output, success measure, math load and data needs, '
                         'and compare two courses with these criteria.'),
        ('Telling pairs apart', 'Separate often-confused pairs such as Image Processing and Computer Vision by the '
                                'question each one asks.'),
        ('Placing a problem', 'Split a problem into parts and say, with reasons, which course each part belongs to.'),
        ('Roadmaps', 'Describe the six roadmaps in order and choose a suitable track for a goal.'),
        ('Place of the course', 'Starting from interests, rank elective courses by how many interests they touch.'),
    ],
    bolumler=[
        dict(baslik='Comparing courses by six criteria', govde=[
            'Two courses can use the same algorithm, so a list of algorithms does not tell courses apart. The guide '
            'describes every course with the same six questions: <strong>approach</strong> (how the course treats a '
            'problem), <strong>input</strong>, <strong>output</strong>, <strong>success measure</strong>, '
            '<strong>math load</strong> and <strong>data needs</strong>. The big table in Chapter 40 is the six-column '
            'profile of the courses. Below are the profiles of four courses, copied from that table.',
            ('tablo', ['Criterion', 'Image Processing', 'Computer Vision', 'Machine Learning', 'Data Mining'],
             [['<strong>Approach</strong>', 'pixel-level transformations', 'extracting meaning from images',
               'statistical learning', 'discovery-driven analysis'],
              ['<strong>Input</strong>', 'image', 'image or video', 'labeled or unlabeled examples',
               'large tables or transaction data'],
              ['<strong>Output</strong>', 'processed image or regions', 'label, box, depth, 3D structure',
               'a model that makes predictions', 'rules, clusters, outliers'],
              ['<strong>Success measure</strong>', 'visual quality, PSNR', 'accuracy, mAP, IoU',
               'error on unseen data', 'interestingness, support, confidence'],
              ['<strong>Math load</strong>', 'medium: convolution, Fourier', 'high: geometry, linear algebra',
               'high: linear algebra, probability, optimization', 'medium'],
              ['<strong>Data needs</strong>', 'little; learning not required', 'many labeled images',
               'moderate to large', 'large']]),
            ('ornek', 'Reading the table', '<p>Two comparisons can be read off the table.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Image Processing and Computer Vision.</strong> The input is the same (an image) and the output '
             'differs: one gives a processed image, the other a label or a box. The success measure follows: visual '
             'quality (PSNR) versus accuracy, mAP and IoU. Data needs differ too: image processing needs little data, '
             'computer vision needs many labeled images.</li>'
             '<li><strong>Machine Learning and Data Mining.</strong> Their inputs are close (examples, a table); their '
             'outputs and measures part ways. Machine learning wants to reduce error on unseen data, while data mining '
             'finds rules, clusters or outliers and judges them by interestingness, support and confidence.</li>'
             '<li><strong>Overall.</strong> Of the six rows the most telling are output and success measure: whoever can '
             'say what a course produces and how it is judged has understood the course.</li></ol>'),
            'The math-load and data-needs rows are a <em>planning</em> tool. Before choosing a course we can see from '
            'these two rows whether we have the mathematics and the data it needs. For example, the profile of '
            'Optimization lists its math load as "the theory itself" and its data needs as "none"; Deep Learning '
            'lists its data needs as "large; needs GPUs".',
            ('hata', '<p>Reading the profile as a ranking. The table does not answer "which course is better"; it only '
             'shows what a course takes as input, what it produces and how it is measured. A course with a medium math '
             'load is not worth less than one with a high load; it answers a different question.</p>'),
        ]),
        dict(baslik='Often-confused pairs', govde=[
            'Some pairs of courses are close in name, algorithm or application. The guide goes through such pairs one by '
            'one. In most of them what separates the two is not the algorithm but <em>the question asked</em>. '
            'Four examples:',
            ('tablo', ['Pair', 'Difference'],
             [['Image Processing ↔ Computer Vision', 'In image processing both input and output are images; in computer '
                                                      'vision the input is an image and the output is meaning: a label, '
                                                      'a box, depth.'],
              ['Machine Learning ↔ Data Mining', 'They share algorithms; ML aims to predict new examples, data mining to '
                                                  'discover patterns in data.'],
              ['Artificial Intelligence ↔ Machine Learning', 'AI is the framework; ML focuses only on learning from data '
                                                              'within it.'],
              ['Data Science ↔ Data Mining', 'Data science covers the whole path from question to decision; data mining '
                                              'focuses on the pattern-finding step.']]),
            'Three kinds of relation can be read from these four sentences. Image Processing and Computer Vision have '
            '<em>the same input but a different output</em>. Machine Learning and Data Mining have <em>shared methods '
            'but different goals</em>. Artificial Intelligence and Machine Learning, and Data Science and Data Mining, '
            'stand in a <em>framework and part</em> relation: one sits inside the other. Knowing which kind a pair is '
            'lasts longer than memorizing the table.',
            ('ornek', 'One method, two questions', '<p>Let us apply the same clustering algorithm to a supermarket\'s '
             'sales table.</p>'
             '<ol class="nt-steps">'
             '<li>If the aim is "which customer groups exist?", the result is a discovery; the clusters are judged by '
             'interestingness and interpretability. This is a <strong>data mining</strong> question.</li>'
             '<li>If the aim is "which group does a new customer fall into, and can we predict the next purchase?", the '
             'clusters are used to predict on new examples and are measured by error on unseen data. This is a '
             '<strong>machine learning</strong> question.</li>'
             '<li>The algorithm is the same; what changes is how the output is used and how success is measured.</li></ol>'),
            ('hata', '<p>Saying "these two courses teach the same thing, picking one is enough". A shared method does not '
             'mean a shared subject; <a href="Chapter_17_Image_Processing.html">Image Processing</a> and '
             '<a href="Chapter_18_Computer_Vision.html">Computer Vision</a> handle the same images for different '
             'purposes, and one does not replace the other.</p>'),
        ]),
        dict(baslik='Placing a real problem in a course', govde=[
            'Real problems do not arrive with a course name; they arrive as "hospital", "online shop" or "drone". The way '
            'to place a problem is to split it into parts first. Three questions do the work: what is the input, what '
            'should the output be, how will success be measured? The answer for each part fits a row in the profile '
            'table. Most problems fall not into one course but into <strong>two or three</strong>; the real work is '
            'separating each course\'s share.',
            ('ornek', 'Outlining tumors', '<p><em>Problem:</em> Automatically outline tumors in a hospital\'s MRI '
             'scans.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Input and output.</strong> Image in, regions out: segmentation. This is core business for '
             'image processing and computer vision.</li>'
             '<li><strong>Context.</strong> The data are clinical, labels are scarce, the decision concerns health and '
             'carries accountability. These turn the problem from generic segmentation into medical image '
             'processing.</li>'
             '<li><strong>Answer.</strong> Medical Image Processing, Computer Vision and Image Processing.</li></ol>'),
            ('ornek', '"Customers who bought this also bought"', '<p><em>Problem:</em> Build a "customers who bought this '
             'also bought" list for an online shop.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Part 1.</strong> Finding which products are bought together is a search for patterns in '
             'transaction data: association rules, which come from data mining.</li>'
             '<li><strong>Part 2.</strong> Showing the discovered relation to the user as a ranked list is the job of '
             'information retrieval and recommender systems.</li>'
             '<li><strong>Answer.</strong> Information Retrieval and Recommender Systems, and Data Mining.</li></ol>'),
            ('ornek', 'A drone staying level in the wind', '<p><em>Problem:</em> A drone learns to stay level in the '
             'wind by trial and error.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Are there labels?</strong> No. No teacher says the right move; there is only a reward for '
             'staying level. Trial and error with a reward is the question of '
             '<a href="Chapter_07_Reinforcement_Learning.html">Reinforcement Learning</a>.</li>'
             '<li><strong>Body and sensors.</strong> The vehicle is a physical system; sensing and actuation belong to '
             'robotics.</li>'
             '<li><strong>Answer.</strong> Reinforcement Learning and Robotics.</li></ol>'),
            'The same method worked in all three examples: first fix the input, output and measure; then match each part '
            'to a course profile. Every "Which course?" question in the guide is solved with the same pattern.',
        ]),
        dict(baslik='Roadmaps', govde=[
            'Choosing a course is one decision; choosing a <em>track</em> is a series of decisions. The guide proposes '
            'six tracks. Each track has six courses, ordered from prerequisites to specialization. The tracks cross: '
            'for example Linear Algebra opens three tracks, and Deep Learning is inside three tracks.',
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
             'track together.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Find the shared courses.</strong> Language: Probability &amp; Statistics, Machine Learning, '
             'NLP, Deep Learning, Generative Models, IR &amp; Recommenders. Production: Machine Learning, Deep '
             'Learning, GPU, MLOps, Embedded AI, AI in Cybersecurity. The shared ones are Machine Learning and '
             'Deep Learning (2 courses).</li>'
             '<li><strong>Total.</strong> <span class="m">6 + 6 − 2 = 10</span> courses; shared courses are taken '
             'once.</li>'
             '<li><strong>Result.</strong> The second track adds only 4 courses instead of 6. Crossing tracks makes the '
             'second track cheap.</li></ol>'),
            'The tracks are a suggested order, not a requirement: they answer "which course should I look at first for '
            'this goal". Courses early in a track are prerequisites for the ones after them.',
        ]),
        dict(baslik='From interest to elective', govde=[
            'The guide also lists courses under eight interests: images and video, language and speech, data and '
            'business, robots and the physical world, mathematics and theory, systems and hardware, trust-society-health, '
            'games and decision making. A course can appear under several interests. The selection rule is simple: pick '
            'one or more interests and rank the courses by how many of them they touch.',
            ('ornek', 'Choosing two interests together', '<p>A student picks "Images and video" and "Trust, society and '
             'health".</p>'
             '<ol class="nt-steps">'
             '<li><strong>First list.</strong> Images and video: Image Processing, Computer Vision, Medical Image '
             'Processing, Remote Sensing, Computer Graphics, Biometric Systems, Digital Signal Processing, Deep '
             'Learning (8 courses).</li>'
             '<li><strong>Second list.</strong> Trust, society and health: Explainable AI and AI Ethics, AI in '
             'Cybersecurity, Medical Image Processing, Bioinformatics, Biometric Systems (5 courses).</li>'
             '<li><strong>Counting.</strong> The courses on both lists are Medical Image Processing and Biometric '
             'Systems: each touches 2 interests. There are <span class="m">8 + 5 − 2 = 11</span> distinct courses; the '
             'other 9 (6 + 3) touch 1 interest.</li>'
             '<li><strong>Ranking.</strong> Medical Image Processing and Biometric Systems come first. The student can '
             'start there and widen with single-interest courses such as Computer Vision and Explainable AI.</li></ol>'),
            'The ranking is a starting point, not a decision. Choosing by interest does not remove prerequisites; if the '
            'chosen course has prerequisites, they come first.',
            ('hata', '<p>Choosing only the courses that touch the most interests. A course that touches many interests is '
             'often a crossing-point course and may not serve a deep side of the interest. The top-ranked course and the '
             'course that teaches the topic you care about most may be different.</p>'),
        ]),
    ],
    ozet=[
        'Courses are told apart not by algorithm but by six criteria: approach, input, output, success measure, math load, '
        'data needs; the most telling are output and measure.',
        'Often-confused pairs are of three kinds: same input but different output, shared methods but different goals, '
        'and framework and part.',
        'A problem is split into parts by input, output and success measure; most problems are a combination of several '
        'courses.',
        'Six roadmaps (vision, language, data, robotics, theory, production) run from prerequisites to specialization '
        'and cross each other.',
        'Choosing by interest ranks courses by how many interests they touch; the ranking is a starting point and does not '
        'replace prerequisites.',
    ],
    sorular=[
        ('How do the output and success measure rows differ in the profiles of Image Processing and Computer Vision?',
         'In Image Processing the output is a processed image or regions and the measure is visual quality, PSNR. In '
         'Computer Vision the output is a label, box, depth or 3D structure and the measure is accuracy, mAP and IoU. The '
         'input is the same; extracting meaning changes the output and the measure.'),
        ('In an interest selection, list A has 6 courses, list B has 4, and 2 courses are on both lists. How many '
         'distinct courses are there, and how many touch 2 interests?',
         'The number of distinct courses is <span class="m">6 + 4 − 2 = 8</span>. The 2 courses on both lists touch 2 '
         'interests; the other 6 touch 1.'),
        ('A track has 6 courses. A student follows two tracks that share 2 courses. How many courses does the student '
         'take?',
         '<span class="m">6 + 6 − 2 = 10</span> courses. Shared courses are taken once; the second track adds 4 '
         'courses.'),
        ('A course appears at positions 5, 4 and 2 in the lists of three tracks. Which course is it, and which '
         'tracks?',
         'Deep Learning: 5th in the Vision track, 4th in the Language track, 2nd in the Production track (count the '
         'positions in the track orders).'),
        ('Controlling an oven\'s temperature with rules like "a bit hot" and "very hot": which course, and why not '
         'Machine Learning?',
         'Fuzzy Logic: linguistic rules without sharp boundaries, used for control, are the classic application of this '
         'course. Here there is no model learned from examples, only hand-written rules.'),
        ('Which courses are involved in catching unusual connections in a bank\'s network traffic?',
         'Outlier detection comes from data mining. Because an attacker adapts, the problem is also a cybersecurity '
         'problem. Answer: Data Mining and AI in Cybersecurity.'),
    ],
    ileri=[
        'S. Russell and P. Norvig, <em>Artificial Intelligence: A Modern Approach</em>: shows the branches of artificial '
        'intelligence together in one book; a broad background for the map in this guide.',
        'T. M. Mitchell, <em>Machine Learning</em> (1997): defines machine learning by its measures and methods; a good '
        'start for seeing how it differs from data mining and statistics.',
        'T. Hastie, R. Tibshirani and J. Friedman, <em>The Elements of Statistical Learning</em>: covers the methods shared '
        'by statistics and machine learning with mathematical depth; suited to readers on the Theory track.',
    ],
)
