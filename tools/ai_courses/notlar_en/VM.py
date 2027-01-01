# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 25 lecture notes, Data Mining: support, confidence and lift with Apriori, k-means clustering, preprocessing and outliers, with worked examples.',
    lead=('A supermarket has kept a year of receipts and asks a question nobody thought to ask in advance: which products end up in '
          'the same basket? There is no hypothesis to test; the answer is already in the data, waiting to be found. Data mining is '
          'the course about this kind of discovery: counting frequent itemsets, grouping similar records, singling out the '
          'ones that do not resemble the majority, and judging which findings are actually worth acting on. These '
          'notes introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('The discovery problem', 'Break a data mining job into the steps of knowledge discovery, and explain with an example '
                                  'how discovery differs from prediction.'),
        ('Association rules', 'Find the frequent itemsets in a small basket data set with Apriori, and compute the support, '
                              'confidence and lift of rules.'),
        ('Clustering', 'Carry out two iterations of k-means by hand and show how the initial centroids change the result.'),
        ('Preprocessing', 'Apply min-max scaling to attributes and show how it changes distances; find an outlier with the '
                          'interquartile range.'),
        ('Where the course fits', 'Explain what distinguishes data mining from machine learning, data science, big data and '
                                'statistics.'),
    ],
    giris=[
        'In machine learning the question is usually "what label will a new example get?", and success is measured '
        'on data the model has never seen. In data mining the data at hand is itself the object of interest: <em>what '
        'regularities does this data contain?</em> So although the two courses often share algorithms (clustering, decision '
        'trees), they read the output differently. One wants a prediction; the other wants a pattern that can be explained to a person.',
        'Discovery has a danger of its own: search long enough and coincidences start to look like patterns. That is why the '
        'course is as much about <em>measuring</em> what is found as about finding it: support, confidence and lift '
        'for rules, the within-cluster sum of squares for clusters, threshold rules for outliers. None of these measures says '
        '"this knowledge is valuable" on its own. The final judgment belongs to someone who knows the domain, at the last link '
        'of the <em>knowledge discovery</em> (KDD) chain.',
        ('h3', 'How data becomes knowledge'),
        'The process has five steps: select the relevant data, clean it (preprocessing), transform it into a suitable form, '
        'run the algorithm (the mining proper) and interpret the resulting pattern. In practice the first three take most '
        'of the time. The third core section shows why: even with the same algorithm, the scale of the '
        'data changes the result.',
    ],
    cekirdek=[
        dict(baslik='Frequent itemsets and association rules', govde=[
            'A <em>transaction</em> (basket) is a set of items. The goal is to find itemsets that occur together in '
            'many transactions and turn them into rules of the form "if X, then Y". Three numbers are all we need.',
            ('tanim', 'Support, confidence, lift', '<p><span class="m">support(X) = transactions containing X / all '
             'transactions</span>. For a rule <span class="m">X → Y</span>, <span class="m">confidence = support(X ∪ Y) / '
             'support(X)</span>: of the customers who buy X, what fraction also buy Y. Here <span class="m">X ∪ Y</span> '
             'stands for the baskets that contain all the items of both sets. <span class="m">lift = confidence / '
             'support(Y)</span>: how many times more often the two occur together than they would if they were independent. A lift '
             'near 1 means X and Y are unrelated; a lift below 1 means the items occur together less often than expected.</p>'),
            'Counting every possible itemset by brute force is hopeless, since <span class="m">m</span> items give '
            '<span class="m">2<sup>m</sup> − 1</span> non-empty sets. <strong>Apriori</strong> prunes the search using a single '
            'observation: <em>every subset of a frequent itemset is frequent</em>. Hence if any subset of a set is infrequent, '
            'the set itself is infrequent and does not need to be counted.',
            ('ornek', 'Eight supermarket receipts', '<p>There are eight transactions: '
             'T1 {pasta, sauce, cheese}; T2 {pasta, sauce}; T3 {pasta, bread}; T4 {sauce, cheese}; '
             'T5 {pasta, sauce, bread}; T6 {bread, milk}; T7 {pasta, sauce, milk}; T8 {bread, milk, cheese}. '
             'The minimum support count is 2 (that is, 2/8 = 0.25).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Single items.</strong> The counts are pasta 5, sauce 5, bread 4, cheese 3 and milk 3. All are ≥ 2, so all are frequent.</li>'
             '<li><strong>Candidate pairs.</strong> The 5 items give <span class="m">C(5,2) = 5·4/2 = 10</span> candidate pairs, '
             'with counts pasta-sauce 4; bread-pasta 2; bread-milk 2; cheese-sauce 2; bread-cheese 1; bread-sauce 1; '
             'pasta-cheese 1; pasta-milk 1; cheese-milk 1; sauce-milk 1. Four of the pairs are frequent.</li>'
             '<li><strong>Candidate triples.</strong> Consider {bread, pasta, milk}: its subset {pasta, milk} is infrequent '
             '(1), so the triple is pruned without ever being counted. {pasta, sauce, bread} is eliminated as well, because of {sauce, bread}. '
             'No triple survives pruning, and the algorithm stops.</li>'
             '<li><strong>Rules.</strong> Take the minimum confidence to be 0.6. The supports needed for lift are support(pasta) = 5/8, '
             'support(sauce) = 5/8, support(bread) = 4/8 and support(milk) = support(cheese) = 3/8.</li></ol>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Rule</th><th>Support</th><th>Confidence</th>'
             '<th>Lift</th></tr></thead><tbody>'
             '<tr><td>pasta → sauce</td><td>4/8 = 0.50</td><td>4/5 = 0.80</td><td>0.80 / 0.625 = 1.28</td></tr>'
             '<tr><td>sauce → pasta</td><td>0.50</td><td>4/5 = 0.80</td><td>1.28</td></tr>'
             '<tr><td>milk → bread</td><td>2/8 = 0.25</td><td>2/3 ≈ 0.67</td><td>0.67 / 0.50 ≈ 1.33</td></tr>'
             '<tr><td>cheese → sauce</td><td>0.25</td><td>2/3 ≈ 0.67</td><td>0.67 / 0.625 ≈ 1.07</td></tr>'
             '</tbody></table></div>'
             '<p>Pasta and sauce genuinely go together (lift 1.28). The rule cheese → sauce looks reliable, but its lift is '
             'close to 1: sauce is already in 62.5% of baskets, and buying cheese hardly changes that.</p>'),
            ('hata', '<p>Judging rules by confidence alone. In the example, the rule bread → pasta has a moderate confidence of '
             '2/4 = 0.50, but its lift is <span class="m">0.50 / 0.625 = 0.8</span>: customers who buy bread buy pasta '
             '<em>less</em> often than a randomly chosen customer. When the target item is very common, almost any rule gets a high '
             'confidence, and it takes a measure such as lift to pick out the interesting rules. Remember, too, that an association is not a '
             'cause.</p>'),
        ]),
        dict(baslik='Clustering with k-means', govde=[
            'Clustering works without labels; the goal is to put similar records in the same group. The most widely used method is '
            '<strong>k-means</strong>. The number of clusters <span class="m">k</span> is fixed in advance, and the following loop is '
            'repeated until the clusters stop changing: (1) assign each point to the nearest centroid by Euclidean distance; (2) move each '
            'centroid to the mean of the points in its cluster. Quality is measured by the <em>within-cluster sum of '
            'squares</em> (WCSS), the sum of the squared distances from each point to its own centroid. A small WCSS means compact '
            'clusters.',
            ('ornek', 'Two iterations on six points', '<p>Take six points, A(1,1), B(2,1), C(4,3), D(5,4), E(7,5) and F(8,6), with '
             '<span class="m">k = 2</span>. We start with A and B as the initial centroids.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Assignment 1.</strong> With centroids (1,1) and (2,1), A goes to the first and B to the second '
             '(distance 0). C is at distances 3.61 and 2.83, and D at 5.00 and 4.24; E and F are also closer to the '
             'second centroid. The clusters are {A} and {B, C, D, E, F}.</li>'
             '<li><strong>Update 1.</strong> The centroids become (1, 1) and ((2+4+5+7+8)/5, (1+3+4+5+6)/5) = (5.2, 3.8).</li>'
             '<li><strong>Assignment 2.</strong> B is now at distances 1.00 and 4.25, so it moves to the first cluster. C is at '
             '3.61 and 1.44 and stays in the second. The clusters are {A, B} and {C, D, E, F}.</li>'
             '<li><strong>Update 2.</strong> The centroids become (1.5, 1) and (6, 4.5). In assignment 3, C is at distances '
             '3.20 and 2.50; no point changes cluster, so the algorithm stops.</li>'
             '<li><strong>WCSS.</strong> The first cluster contributes <span class="m">0.25 + 0.25 = 0.5</span> and the second '
             '<span class="m">6.25 + 1.25 + 1.25 + 6.25 = 15</span>, for a total of <span class="m">15.5</span>.</li></ol>'
             '<p>If we had started with A and F instead, the first assignment would give {A, B, C} and {D, E, F}, with centroids '
             '(7/3, 5/3) and (6.67, 5) and WCSS = 14, and the algorithm would stop there. The same data and the same algorithm produce two different '
             'results, and the second is better.</p>'),
            'k-means reduces the WCSS only <em>locally</em>: no step ever increases it, but a bad start can leave it stuck in a '
            'bad solution. In practice the algorithm is therefore run from several starting points and the result with the smallest WCSS is '
            'kept. Initialization schemes such as k-means++ help by spreading the initial centroids far apart.',
            ('h3', 'Choosing k'),
            'WCSS always falls as <span class="m">k</span> grows (it reaches zero when k equals the number of points), so it '
            'cannot be used on its own to choose <span class="m">k</span>. The elbow method looks for the point where the decrease levels '
            'off, and measures such as the silhouette score assess how well separated the clusters are. Either way, the number '
            'of clusters and the distance measure are matters of interpretation; there is no single "right clustering".',
            ('hata', '<p>Treating the clusters found by k-means as "the real groups in the data". The algorithm returns '
             '<span class="m">k</span> clusters even when the data has no cluster structure at all. Whether the result means anything has to be checked '
             'with cluster validity measures and domain knowledge.</p>'),
        ]),
        dict(baslik='Preprocessing: scaling and outliers', govde=[
            'Real data never arrives ready for an algorithm: it has missing values, mixed units, typos and strange '
            'records. Preprocessing looks dull, but it can affect the result more than the choice of algorithm. Two classic '
            'examples are scaling and outliers.',
            ('h3', 'Scaling'),
            'Distance-based methods (k-means, nearest neighbor) combine all the attributes into a single distance. If one attribute is measured in '
            'thousands and another in tens, the first dominates everything. <strong>Min-max scaling</strong> maps each value '
            'into <span class="m">[0, 1]</span>: <span class="m">x\' = (x − min) / (max − min)</span>.',
            ('ornek', 'Age and income together', '<p>Consider five customers (age, monthly income in TL): P(25; 30,000), Q(55; 31,000), '
             'R(26; 40,000), S(40; 35,000) and T(34; 38,000). Is P closer to Q or to R?</p>'
             '<ol class="nt-steps">'
             '<li><strong>Raw distance.</strong> <span class="m">d(P,Q) = √(30<sup>2</sup> + 1000<sup>2</sup>) ≈ 1000.4</span> and '
             '<span class="m">d(P,R) = √(1<sup>2</sup> + 10000<sup>2</sup>) ≈ 10000.0</span>, so P looks ten times closer to Q. '
             'An age gap of 30 years counts for nothing next to thousands of liras.</li>'
             '<li><strong>Scaling.</strong> Age has min 25, max 55 and range 30; income has min 30,000, max 40,000 and range '
             '10,000. Thus P → (0, 0), Q → (1, 0.1) and R → (0.033, 1).</li>'
             '<li><strong>New distance.</strong> <span class="m">d(P,Q) = √(1<sup>2</sup> + 0.1<sup>2</sup>) ≈ 1.005</span> and '
             '<span class="m">d(P,R) = √(0.033<sup>2</sup> + 1<sup>2</sup>) ≈ 1.001</span>.</li></ol>'
             '<p>After scaling, P is (slightly) closer to R, so the ranking has reversed. Scaling gives both attributes an equal '
             'say; whether that is appropriate is a question for domain knowledge.</p>'),
            ('h3', 'Outliers'),
            'An outlier is a record that does not fit the rest of the data. It may be a data entry error, or it may be fraud. In '
            'sorted data, a quarter of the values lie below the first quartile (Q1) and three quarters below the third (Q3). A '
            'simple rule is based on the <strong>interquartile range</strong> (IQR), <span class="m">IQR = Q3 − Q1</span>: anything '
            'below <span class="m">Q1 − 1.5·IQR</span> or above <span class="m">Q3 + 1.5·IQR</span> is treated as an outlier.',
            ('ornek', 'Eight income values', '<p>The incomes (in thousand TL) are 30, 32, 33, 35, 36, 38, 40 and 95.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Quartiles.</strong> Number the sorted values from 0 to 7. Q1 sits at position 0.25 · 7 = 1.75 and Q3 at '
             '0.75 · 7 = 5.25, so we go that fraction of the way between the two neighboring values: Q1 = 32 + 0.75 · (33 − 32) = 32.75 and '
             'Q3 = 38 + 0.25 · (40 − 38) = 38.5, so <span class="m">IQR = 5.75</span>.</li>'
             '<li><strong>Fences.</strong> The lower fence is <span class="m">32.75 − 8.625 = 24.125</span> and the upper fence '
             '<span class="m">38.5 + 8.625 = 47.125</span>. At 95, the last value is far above the upper fence: an outlier.</li>'
             '<li><strong>Comparison with the z-score.</strong> The z-score says how many standard deviations a value lies from '
             'the mean. The mean is 42.375 and the standard deviation (dividing the sum of squares by 8) is '
             '≈ 20.12. For 95, <span class="m">z = (95 − 42.375)/20.12 ≈ 2.62</span>, which is below the usual threshold of 3, so the '
             'z-score <em>misses</em> the outlier.</li></ol>'
             '<p>Why? The outlier drags both the mean and the standard deviation toward itself, which shrinks its own '
             'z-score. Quartiles, by contrast, are robust to extreme values.</p>'),
            ('hata', '<p>Deleting an outlier without investigating it, or scaling before dealing with outliers. If the incomes above '
             'are min-max scaled, 95 becomes 1 while 40 becomes only <span class="m">10/65 ≈ 0.15</span>, and the other seven '
             'records are crammed between 0 and 0.15. Examine the outlier first (is it an error or a real value?), and only then scale. In '
             'a fraud data set, the outlier is not something to throw away; it is exactly what you are looking for.</p>'),
        ]),
    ],
    ozet=[
        'Data mining discovers patterns in the data at hand. The process consists of selection, preprocessing, transformation, '
        'mining and interpretation, and the first three steps take most of the time.',
        'Apriori cuts down the candidates to be counted using the fact that every subset of a frequent itemset is frequent; '
        'rules are judged by support, confidence and lift.',
        'High confidence alone does not make a rule interesting: a lift near or below 1 means the rule is useless. An association is not a '
        'cause.',
        'k-means alternates assignment and centroid updates and reduces the WCSS locally; the result depends on the starting point, and '
        'the choice of k is a matter of interpretation.',
        'Scaling changes distances, and an outlier changes the mean and standard deviation; preprocessing affects the result '
        'at least as much as the algorithm does.',
    ],
    sorular=[
        ('For the eight receipts above, compute the support, confidence and lift of the rule cheese → sauce.',
         'Cheese and sauce appear together in T1 and T4, so the support is <span class="m">2/8 = 0.25</span>. Cheese is in 3 receipts, so the '
         'confidence is <span class="m">2/3 ≈ 0.67</span>. Sauce is in 5, so the lift is <span class="m">0.667/0.625 ≈ 1.07</span>; the '
         'association is very close to independence.'),
        ('Among the items a, b, c, d, the frequent pairs are {a,b}, {a,c}, {b,c} and {b,d}. Which candidate triples does Apriori '
         'count, and why are the others pruned?',
         'A triple is counted only if all of its pairs are frequent. {a,b,c} (ab, ac and bc are frequent) is counted. {a,b,d} is pruned '
         'because {a,d} is not frequent, {b,c,d} because {c,d} is not, and {a,c,d} also because of {a,d}. So only 1 candidate is '
         'counted.'),
        ('Take the one-dimensional points 1, 2, 6, 7, 10 with k = 2 and initial centroids 1 and 10. Find the clusters and centroids, and '
         'compute the WCSS.',
         'Points 1 and 2 go to the first centroid; 6 (distances 5 and 4), 7 and 10 go to the second. The new centroids are 1.5 and '
         '23/3 ≈ 7.67. In the next assignment, 6 is at distances 4.5 and 1.67, and no point changes cluster. WCSS = '
         '<span class="m">0.25 + 0.25 + (1.67<sup>2</sup> + 0.67<sup>2</sup> + 2.33<sup>2</sup>) ≈ 0.5 + 8.67 ≈ 9.17</span>.'),
        ('Min-max scale an income of 36 (thousand TL) (a) over the range 30–95 and (b) over the range 30–40. What does the '
         'difference show?',
         '(a) <span class="m">(36 − 30)/65 ≈ 0.09</span>. (b) <span class="m">(36 − 30)/10 = 0.6</span>. A single outlier '
         '(95) changes the scale and crowds the other values together, so outliers must be dealt with before scaling.'),
        ('A rule has confidence 0.90, and the target item appears in 90% of all baskets. What is the lift, and is the rule '
         'interesting?',
         '<span class="m">0.90 / 0.90 = 1</span>: the item is bought this often anyway, and X does not make it more likely. The '
         'confidence is high, but the rule is not interesting.'),
        ('An analyst tests 1000 randomly generated "rules" at the 5% significance level, so each test has a 5% chance of reporting a relationship that is not there. None of the rules reflects a real one. Roughly '
         'how many will come out "significant"? What does this imply for data mining?',
         'About <span class="m">1000 × 0.05 = 50</span> rules will look significant by chance. When a large number of patterns is searched, false '
         'findings are unavoidable; a stricter threshold as the number of tests grows (a multiple-comparison correction) and testing each finding on fresh data are needed.'),
    ],
    ileri=[
        'J. Han, M. Kamber, J. Pei, <em>Data Mining: Concepts and Techniques</em> (3rd ed., 2011): Apriori, FP-growth, '
        'clustering and outlier detection at textbook level.',
        'P.-N. Tan, M. Steinbach, A. Karpatne, V. Kumar, <em>Introduction to Data Mining</em> (2nd ed., 2019): association '
        'analysis and clustering, worked through with many small examples.',
        'I. H. Witten, E. Frank, M. A. Hall, C. J. Pal, <em>Data Mining: Practical Machine Learning Tools and Techniques</em> '
        '(4th ed., 2017): a hands-on, experiment-driven treatment built around Weka.',
    ],
)
