# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 25 lecture notes: the question and core concepts of Data Mining; '
             'support, confidence and lift with Apriori, k-means clustering, preprocessing and outliers; worked examples, '
             'overlaps and differences with neighboring courses.'),
    lead=('A supermarket has kept a year of receipts and asks a question nobody posed in advance: which products end up in '
          'the same basket? There is no hypothesis to test; the answer is in the data, waiting to be found. Data mining is '
          'the course about this kind of discovery: counting frequent itemsets, grouping similar records, picking out the '
          'ones that do not resemble the majority, and telling which of the findings are actually worth acting on. These '
          'notes introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('The discovery problem', 'Split a data mining job into the steps of knowledge discovery; explain with an example '
                                  'how discovery differs from prediction.'),
        ('Association rules', 'Find frequent itemsets in a small basket dataset with Apriori; compute the support, '
                              'confidence and lift of rules.'),
        ('Clustering', 'Carry out two steps of k-means by hand and show how the starting centroids change the result.'),
        ('Preprocessing', 'Scale attributes with min-max and show how scaling changes distances; find an outlier with the '
                          'interquartile range.'),
        ('Place of the course', 'State what separates data mining from machine learning, data science, big data and '
                                'statistics.'),
    ],
    giris=[
        'In machine learning the question is usually "what will the label be on a new example?", and success is measured '
        'on data the model has never seen. In data mining the data at hand is itself the object of curiosity: <em>what '
        'regularities does this data contain?</em> That is why the two courses often share algorithms (clustering, decision '
        'trees) but read the output differently. One wants a prediction; the other wants a pattern to explain to a person.',
        'Discovery has a danger of its own: search long enough and coincidences start to look like patterns. So the '
        'course is not only about finding things but about <em>measuring</em> what is found: support, confidence and lift '
        'for rules, the within-cluster sum of squares for clusters, threshold rules for outliers. None of these says '
        '"this knowledge is valuable" by itself; the last word belongs to a person who knows the domain, at the last link '
        'of the <em>knowledge discovery</em> (KDD) chain.',
        ('h3', 'How data becomes knowledge'),
        'The process has five steps: select the relevant data, clean it (preprocessing), transform it into a suitable form, '
        'run the algorithm (the mining proper) and interpret the pattern that comes out. In practice most of the time goes '
        'into the first three. The third core section shows why: even when the algorithm stays the same, the scale of the '
        'data changes the result.',
    ],
    cekirdek=[
        dict(baslik='Frequent itemsets and association rules', govde=[
            'A <em>transaction</em> (basket) is a set of items. The aim is to find itemsets that occur together often across '
            'many transactions and to turn them into rules of the form "if X then Y". Three numbers are enough.',
            ('tanim', 'Support, confidence, lift', '<p><span class="m">support(X) = transactions containing X / all '
             'transactions</span>. For a rule <span class="m">X → Y</span>: <span class="m">confidence = support(X ∪ Y) / '
             'support(X)</span>, that is, of those who buy X, how many also buy Y. <span class="m">lift = confidence / '
             'support(Y)</span>: how many times more often the two occur together than they would under independence. A lift '
             'near 1 means there is no relation between X and Y; below 1 the items tend to exclude each other.</p>'),
            'Counting every itemset by brute force is hopeless: <span class="m">m</span> items generate '
            '<span class="m">2<sup>m</sup> − 1</span> non-empty sets. <strong>Apriori</strong> prunes with a single '
            'observation: <em>every subset of a frequent itemset is frequent</em>. So if any subset of a set is infrequent, '
            'the set itself is infrequent and need not be counted.',
            ('ornek', 'Eight supermarket receipts', '<p>Eight transactions: '
             'T1 {pasta, sauce, cheese}; T2 {pasta, sauce}; T3 {pasta, bread}; T4 {sauce, cheese}; '
             'T5 {pasta, sauce, bread}; T6 {bread, milk}; T7 {pasta, sauce, milk}; T8 {bread, milk, cheese}. '
             'The minimum support count is 2 (that is, 2/8 = 0.25).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Single items.</strong> pasta 5, sauce 5, bread 4, cheese 3, milk 3. All are ≥ 2, all frequent.</li>'
             '<li><strong>Candidate pairs.</strong> From 5 items there are <span class="m">C(5,2) = 10</span> candidates. '
             'Counts: pasta-sauce 4; bread-pasta 2; bread-milk 2; cheese-sauce 2; bread-cheese 1; bread-sauce 1; '
             'pasta-cheese 1; pasta-milk 1; cheese-milk 1; sauce-milk 1. Four pairs are frequent.</li>'
             '<li><strong>Candidate triples.</strong> Take {bread, pasta, milk}: its subset {pasta, milk} is infrequent '
             '(1), so it is pruned and never counted. {pasta, sauce, bread} is eliminated too, because of {sauce, bread}. '
             'No triple survives pruning; the algorithm stops.</li>'
             '<li><strong>Rules.</strong> Let the minimum confidence be 0.6. For lift: support(pasta) = 5/8, '
             'support(sauce) = 5/8, support(bread) = 4/8, support(milk) = support(cheese) = 3/8.</li></ol>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Rule</th><th>Support</th><th>Confidence</th>'
             '<th>Lift</th></tr></thead><tbody>'
             '<tr><td>pasta → sauce</td><td>4/8 = 0.50</td><td>4/5 = 0.80</td><td>0.80 / 0.625 = 1.28</td></tr>'
             '<tr><td>sauce → pasta</td><td>0.50</td><td>4/5 = 0.80</td><td>1.28</td></tr>'
             '<tr><td>milk → bread</td><td>2/8 = 0.25</td><td>2/3 ≈ 0.67</td><td>0.67 / 0.50 ≈ 1.33</td></tr>'
             '<tr><td>cheese → sauce</td><td>0.25</td><td>2/3 ≈ 0.67</td><td>0.67 / 0.625 ≈ 1.07</td></tr>'
             '</tbody></table></div>'
             '<p>Pasta and sauce really are chosen together (lift 1.28). The rule cheese → sauce looks safe but its lift is '
             'near 1: sauce is already in 62.5% of baskets, and cheese hardly changes that.</p>'),
            ('hata', '<p>Looking at confidence alone. In the example, the rule bread → pasta has a middling confidence of '
             '2/4 = 0.50, but its lift is <span class="m">0.50 / 0.625 = 0.8</span>: people who buy bread buy pasta '
             '<em>less</em> often than a random customer. When the target item is very common, almost every rule gets a high '
             'confidence; a measure such as lift is what tells the interesting rules apart. And an association is not a '
             'cause.</p>'),
        ]),
        dict(baslik='Clustering with k-means', govde=[
            'In clustering there are no labels; the aim is to put similar records in the same group. The most common method is '
            '<strong>k-means</strong>. The number of clusters <span class="m">k</span> is chosen in advance and this loop is '
            'repeated until the clusters stop changing: (1) assign every point to the nearest centroid; (2) move each '
            'centroid to the mean of the points in its cluster. Success is measured by the <em>within-cluster sum of '
            'squares</em> (WCSS): the sum of squared distances from each point to its own centroid. A small WCSS means tight '
            'clusters.',
            ('ornek', 'Two steps on six points', '<p>Six points: A(1,1), B(2,1), C(4,3), D(5,4), E(7,5), F(8,6); '
             '<span class="m">k = 2</span>. We start with A and B as the initial centroids.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Assignment 1.</strong> The centroids are (1,1) and (2,1). A goes to the first. B goes to the second '
             '(distance 0). For C the distances are 3.61 and 2.83; for D 5.00 and 4.24; E and F are also closer to the '
             'second. Clusters: {A} and {B, C, D, E, F}.</li>'
             '<li><strong>Update 1.</strong> The centroids are (1, 1) and ((2+4+5+7+8)/5, (1+3+4+5+6)/5) = (5.2, 3.8).</li>'
             '<li><strong>Assignment 2.</strong> For B the distances are 1.00 and 4.25: it moves to the first. For C they are '
             '3.61 and 1.44: it stays in the second. Clusters: {A, B} and {C, D, E, F}.</li>'
             '<li><strong>Update 2.</strong> The centroids are (1.5, 1) and (6, 4.5). In assignment 3 the distances for C are '
             '3.20 and 2.50; nobody changes cluster and the algorithm stops.</li>'
             '<li><strong>WCSS.</strong> First cluster <span class="m">0.25 + 0.25 = 0.5</span>; second cluster '
             '<span class="m">6.25 + 1.25 + 1.25 + 6.25 = 15</span>; total <span class="m">15.5</span>.</li></ol>'
             '<p>Had we started with A and F instead: the first assignment gives {A, B, C} and {D, E, F}, the centroids are '
             '(7/3, 5/3) and (6.67, 5), WCSS = 14 and the algorithm stops there. Same data, same algorithm, two different '
             'results; the second is better.</p>'),
            'k-means lowers the WCSS only <em>locally</em>; no step increases it, but a poor start can leave it stuck in a '
            'poor solution. So the algorithm is run from several starting points and the result with the smallest WCSS is '
            'kept; initialization schemes such as k-means++ help by placing the centroids far from each other.',
            ('h3', 'Choosing k'),
            'WCSS always shrinks as <span class="m">k</span> grows (it is zero when k equals the number of points), so it '
            'cannot choose <span class="m">k</span> by itself. The elbow method looks for the place where the drop slows '
            'down; measures such as the silhouette score assess how well separated the clusters are. In every case the number '
            'of clusters and the distance measure are interpretive decisions; there is no "one right clustering".',
            ('hata', '<p>Treating the clusters k-means finds as "the real groups in the data". The algorithm returns '
             '<span class="m">k</span> clusters even if the data contains none. Whether the result is meaningful is checked '
             'with cluster validity measures and domain knowledge.</p>'),
        ]),
        dict(baslik='Preprocessing: scaling and outliers', govde=[
            'Real data does not arrive ready for an algorithm: it has missing values, mixed units, typing errors and odd '
            'records. Preprocessing looks dull but can affect the result more than the choice of algorithm. Two classic '
            'examples are scaling and outliers.',
            ('h3', 'Scaling'),
            'Distance-based methods (k-means, nearest neighbor) add up the attributes. If one attribute is measured in '
            'thousands and another in tens, the first rules everything. <strong>Min-max scaling</strong> squeezes a value '
            'into <span class="m">[0, 1]</span>: <span class="m">x\' = (x − min) / (max − min)</span>.',
            ('ornek', 'Age and income together', '<p>Five customers (age, monthly income in TL): P(25; 30,000), Q(55; 31,000), '
             'R(26; 40,000), S(40; 35,000), T(34; 38,000). Question: is P closer to Q or to R?</p>'
             '<ol class="nt-steps">'
             '<li><strong>Raw distance.</strong> <span class="m">d(P,Q) = √(30<sup>2</sup> + 1000<sup>2</sup>) ≈ 1000.4</span>; '
             '<span class="m">d(P,R) = √(1<sup>2</sup> + 10000<sup>2</sup>) ≈ 10000.0</span>. P looks ten times closer to Q: '
             'the 30-year age gap counts for nothing beside thousands of liras.</li>'
             '<li><strong>Scaling.</strong> Age: min 25, max 55, range 30. Income: min 30,000, max 40,000, range '
             '10,000. P → (0, 0), Q → (1, 0.1), R → (0.033, 1).</li>'
             '<li><strong>New distance.</strong> <span class="m">d(P,Q) = √(1<sup>2</sup> + 0.1<sup>2</sup>) ≈ 1.005</span>; '
             '<span class="m">d(P,R) = √(0.033<sup>2</sup> + 1<sup>2</sup>) ≈ 1.001</span>.</li></ol>'
             '<p>After scaling, P is (slightly) closer to R: the ranking has flipped. Scaling gives the two attributes an equal '
             'say; whether that is right is a decision for domain knowledge.</p>'),
            ('h3', 'Outliers'),
            'An outlier is a record that does not fit the rest of the data: it may be an entry error or it may be fraud. A '
            'simple rule uses the <strong>interquartile range</strong> (IQR): <span class="m">IQR = Q3 − Q1</span>; anything '
            'below <span class="m">Q1 − 1.5·IQR</span> or above <span class="m">Q3 + 1.5·IQR</span> is called an outlier.',
            ('ornek', 'Eight income values', '<p>Incomes (thousand TL): 30, 32, 33, 35, 36, 38, 40, 95.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Quartiles.</strong> With 8 sorted values, Q1 = 32 + 0.75 · (33 − 32) = 32.75 and '
             'Q3 = 38 + 0.25 · (40 − 38) = 38.5; <span class="m">IQR = 5.75</span>.</li>'
             '<li><strong>Fences.</strong> Lower <span class="m">32.75 − 8.625 = 24.125</span>, upper '
             '<span class="m">38.5 + 8.625 = 47.125</span>. 95 is far above the upper fence: an outlier.</li>'
             '<li><strong>Compare with the z-score.</strong> The mean is 42.375 and the (population) standard deviation '
             '≈ 20.12. For 95, <span class="m">z = (95 − 42.375)/20.12 ≈ 2.62</span>, below the common threshold of 3; the '
             'z-score <em>misses</em> the outlier.</li></ol>'
             '<p>Why? The outlier pulls both the mean and the standard deviation toward itself and shrinks its own '
             'z-score. Quartiles are robust to extreme values.</p>'),
            ('hata', '<p>Deleting an outlier without asking, or scaling before dealing with the outliers. If the incomes above '
             'are min-max scaled, 95 becomes 1 and 40 becomes only <span class="m">10/65 ≈ 0.15</span>; the other seven '
             'records are squeezed between 0 and 0.15. Look at the outlier first (is it an error or real?), then scale. In '
             'a fraud dataset the outlier is not something to throw away but the thing being looked for.</p>'),
        ]),
    ],
    ozet=[
        'Data mining discovers patterns in the data at hand; the process is selection, preprocessing, transformation, '
        'mining and interpretation, and most of the time goes into the first three.',
        'Apriori prunes the candidates to count with the observation that every subset of a frequent itemset is frequent; '
        'rules are judged by support, confidence and lift.',
        'High confidence alone is not interesting: a lift near or below 1 means the rule is useless; an association is not a '
        'cause.',
        'k-means repeats assignment and centroid updates and lowers the WCSS locally; the result depends on the start and '
        'k is an interpretive decision.',
        'Scaling changes distances and an outlier changes the mean and standard deviation; preprocessing affects the result '
        'at least as much as the algorithm.',
    ],
    sorular=[
        ('In the eight receipts above, compute the support, confidence and lift of the rule cheese → sauce.',
         'Cheese and sauce occur together in T1 and T4: support <span class="m">2/8 = 0.25</span>. Cheese is in 3 receipts: '
         'confidence <span class="m">2/3 ≈ 0.67</span>. Sauce is in 5: lift <span class="m">0.667/0.625 ≈ 1.07</span>; the '
         'association is very close to independence.'),
        ('Among items a, b, c, d the frequent pairs are {a,b}, {a,c}, {b,c}, {b,d}. Which candidate triples does Apriori '
         'count? Why are the others pruned?',
         'A triple is counted only if all its pairs are frequent: {a,b,c} (ab, ac, bc frequent) is counted. {a,b,d} is pruned '
         'because {a,d} is not frequent; {b,c,d} because {c,d} is not; {a,c,d} also because of {a,d}. So only 1 candidate is '
         'counted.'),
        ('One-dimensional points 1, 2, 6, 7, 10; k = 2, initial centroids 1 and 10. Find the clusters and centroids and '
         'compute the WCSS.',
         '1 and 2 go to the first centroid; 6 (distances 5 and 4), 7 and 10 go to the second. The new centroids are 1.5 and '
         '23/3 ≈ 7.67. In the next assignment the distances for 6 are 4.5 and 1.67: nobody changes. WCSS = '
         '<span class="m">0.25 + 0.25 + (1.67<sup>2</sup> + 0.67<sup>2</sup> + 2.33<sup>2</sup>) ≈ 0.5 + 8.67 ≈ 9.17</span>.'),
        ('Min-max scale the income 36 (thousand TL): (a) over the range 30–95, (b) over the range 30–40. What does the '
         'difference show?',
         '(a) <span class="m">(36 − 30)/65 ≈ 0.09</span>. (b) <span class="m">(36 − 30)/10 = 0.6</span>. A single outlier '
         '(95) changes the scale and squeezes the other values together; outliers must be handled before scaling.'),
        ('A rule has confidence 0.90. The target item is in 90% of all baskets. What is the lift, and is the rule '
         'interesting?',
         '<span class="m">0.90 / 0.90 = 1</span>: the item is bought this often anyway, and X does not raise it. The '
         'confidence is high but the rule is not interesting.'),
        ('An analyst tests 1000 randomly generated "rules" at the 5% significance level; none has a real relationship. About '
         'how many come out "significant"? What does this mean for data mining?',
         '<span class="m">1000 × 0.05 = 50</span> rules look significant by chance. When many patterns are searched, false '
         'findings are unavoidable; a multiple-comparison correction and testing the finding on fresh data are needed.'),
    ],
    ileri=[
        'J. Han, M. Kamber, J. Pei, <em>Data Mining: Concepts and Techniques</em> (3rd ed., 2011): Apriori, FP-growth, '
        'clustering and outlier detection at textbook level.',
        'P.-N. Tan, M. Steinbach, A. Karpatne, V. Kumar, <em>Introduction to Data Mining</em> (2nd ed., 2019): association '
        'analysis and clustering worked through with many small examples.',
        'I. H. Witten, E. Frank, M. A. Hall, C. J. Pal, <em>Data Mining: Practical Machine Learning Tools and Techniques</em> '
        '(4th ed., 2017): a hands-on, experiment-driven view built around Weka.',
    ],
)
