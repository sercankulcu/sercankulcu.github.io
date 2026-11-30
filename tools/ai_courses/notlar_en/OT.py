# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 8 lecture note: the question, history and key concepts of Pattern '
             'Recognition; Bayesian decision theory, the nearest-neighbor rule and distance, feature space and PCA; '
             'worked examples, overlaps and differences with neighboring courses.'),
    lead=('On a production line the length of each screw is measured, and a machine must sort every screw as "good" or '
          '"defective". Defective screws are slightly longer on average, but some good screws also come out long: the '
          'measurement alone does not settle the decision. Pattern recognition is the course about this situation: '
          'extracting features from measurements, building a decision rule that takes into account how the classes are '
          'distributed and how costly each kind of mistake is, and measuring how often the rule errs. This note '
          'introduces the course and shows its three core ideas with small examples that can be worked by hand.'),
    ciktilar=[
        ('A recognition system', 'Break a problem into sensing, preprocessing, feature extraction, classification and '
                                 'evaluation; explain the feature vector and feature space with an example.'),
        ('Bayes decision', 'Decide an object\'s class from the prior, likelihood and posterior probability; compute how '
                           'the decision boundary shifts when error costs change.'),
        ('Nearest neighbor', 'Make a k-nearest-neighbor decision by hand on a small dataset with Euclidean distance; '
                             'show how the scale of the features changes the decision.'),
        ('Dimensionality reduction', 'Find the principal components from a 2×2 covariance matrix and explain why the '
                                     'direction of largest variance need not be the most discriminative one.'),
        ('Place of the course', 'State what separates pattern recognition from machine learning, computer vision, image '
                                'processing and biometrics.'),
    ],
    giris=[
        'Two objects with the same measurement can belong to different classes: a screw 53.5 mm long may be good or '
        'defective. So pattern recognition is not a problem of finding a rule, but of deciding under uncertainty. The '
        'question is: given only the measurements, and knowing the chance of being wrong and the cost of being wrong, '
        'which class should we choose?',
        'The course treats this question as a chain. A sensor takes a measurement; preprocessing removes noise; feature '
        'extraction reduces the measurement to a few discriminative numbers, the <em>feature vector</em>; a classifier '
        'looks at this vector and picks a class; evaluation counts the errors. Every link affects the result. If the '
        'features do not separate the classes, even the best classifier can do nothing; if the classes truly overlap, '
        'even the best decision errs at a certain rate.',
        ('h3', 'Feature space'),
        '<span class="m">d</span> features span a <span class="m">d</span>-dimensional space, and each example becomes a '
        'point in it. The classifier\'s job is to cut this space into class regions; the surface between the regions is '
        'the <em>decision boundary</em>. With two features it is a line or a curve, with three a surface, and beyond that '
        'we cannot see it but the same idea holds. The three core ideas of the course answer three questions: how to make '
        'the decision with the fewest errors (Bayes), how to classify a new point by looking at its neighbors (nearest '
        'neighbor), and what to do when the feature space is very large (dimensionality reduction).',
    ],
    cekirdek=[
        dict(baslik='Bayesian decision theory: prior, likelihood and cost', govde=[
            'Take two classes: good (G) and defective (D) screws. Before any measurement we already know something about '
            'the classes: what fraction of the screws on the line is defective? This is the <em>prior probability</em>. '
            'After the measurement our knowledge is updated, and Bayes\' rule says how.',
            ('tanim', 'Bayes\' rule and the decision', '<p><span class="m">P(D | x) = P(x | D) · P(D) / P(x)</span>. '
             '<span class="m">P(D)</span> is the prior, <span class="m">P(x | D)</span> the likelihood (how ordinary the '
             'measurement x is in class D), and <span class="m">P(D | x)</span> the posterior. The Bayes decision picks the '
             'class with the largest posterior; with two classes <span class="m">P(x)</span> is the same on both sides, so '
             'we compare <span class="m">P(x | D)·P(D)</span> with <span class="m">P(x | G)·P(G)</span>. Among all possible '
             'decision rules this one minimizes the expected error.</p>'),
            ('ornek', 'Deciding from a screw length', '<p>Good screws have mean length 50 mm and defective ones 56 mm; '
             'assume normal distributions with standard deviation 2 mm in both. 20% of the screws on the line are '
             'defective: <span class="m">P(D) = 0.2</span>, <span class="m">P(G) = 0.8</span> (the values are '
             'illustrative). The measured length is <span class="m">x = 53.5</span> mm.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Likelihood ratio.</strong> The exponent of the normal density is '
             '<span class="m">−(x − μ)<sup>2</sup> / (2σ<sup>2</sup>)</span>, so for good screws it is '
             '<span class="m">3.5<sup>2</sup>/8 = 1.531</span> and for defective ones '
             '<span class="m">2.5<sup>2</sup>/8 = 0.781</span>. The ratio is '
             '<span class="m">P(x|D)/P(x|G) = e<sup>1.531 − 0.781</sup> = e<sup>0.75</sup> ≈ 2.12</span>: the measurement '
             'is about twice as ordinary for defective screws.</li>'
             '<li><strong>Multiply by the prior.</strong> The posterior ratio is '
             '<span class="m">P(D|x)/P(G|x) = 2.12 · (0.2/0.8) ≈ 0.53</span>.</li>'
             '<li><strong>Posterior probability.</strong> <span class="m">P(D|x) = 0.53 / (1 + 0.53) ≈ 0.346</span>, '
             '<span class="m">P(G|x) ≈ 0.654</span>.</li>'
             '<li><strong>Decision.</strong> To make as few errors as possible we say "good". With equal priors '
             '(0.5/0.5) the ratio would stay 2.12, <span class="m">P(D|x) ≈ 0.68</span>, and we would say "defective".</li>'
             '<li><strong>Cost.</strong> Let missing a defective screw be 5 times as costly as scrapping a good one. '
             'The expected loss of saying "good" is <span class="m">5 · 0.346 ≈ 1.73</span>, and of saying "defective" '
             '<span class="m">1 · 0.654 ≈ 0.65</span>. We pick the smaller loss: the decision is now "defective".</li></ol>'
             '<p>The same measurement led to different decisions when the prior and the cost changed. This is the real '
             'lesson of Bayesian theory: the decision depends not only on the measurement but on how common the classes '
             'are and what mistakes cost.</p>'),
            'Because the two variances are equal here, the decision boundary is a single threshold: '
            '<span class="m">x* = (μ<sub>G</sub> + μ<sub>D</sub>)/2 + σ<sup>2</sup>/(μ<sub>D</sub> − μ<sub>G</sub>) · '
            'ln(P(G)/P(D))</span>; if <span class="m">x &gt; x*</span> we say "defective". With equal priors and equal costs '
            'the threshold is the midpoint of the two means, 53 mm. With priors 0.8/0.2 it moves to '
            '<span class="m">53 + (4/6) · ln 4 ≈ 53.92</span> mm, and adding the cost ratio of 5 moves it to '
            '<span class="m">53 + (4/6) · ln(0.8) ≈ 52.85</span> mm. Because missing a defective screw is expensive the '
            'threshold goes down: shorter screws are suspected too.',
            ('hata', '<p>Assuming the decision boundary is always the midpoint of the two class means. The midpoint is correct '
             'only when the classes are equally frequent and the errors equally costly. Above, the threshold came out at '
             '53.92 mm, not 53 mm; the 53.5 mm screw was above the midpoint yet was classified "good". When the classes are '
             'imbalanced the threshold moves away from the common class and toward the rare one.</p>'),
        ]),
        dict(baslik='The nearest-neighbor rule and distance', govde=[
            'The Bayes decision needs the class distributions. In real problems we do not have distributions but labeled '
            'examples. The <em>nearest-neighbor</em> rule skips the estimation and looks straight at the examples: a new '
            'point is assigned to the class of the closest labeled example in feature space. In the '
            '<em>k-nearest-neighbor</em> (k-NN) rule we look at the closest <span class="m">k</span> examples and pick the '
            'class that occurs most often among them. There is no training; all examples are stored and the distances are '
            'computed at decision time.',
            ('tanim', 'Euclidean distance', '<p>For two feature vectors <span class="m">a</span> and <span class="m">b</span>, '
             '<span class="m">d(a, b) = √( Σ (a<sub>j</sub> − b<sub>j</sub>)<sup>2</sup> )</span>. Other distances exist '
             '(Manhattan, Mahalanobis), but the decision always depends on what "close" measures.</p>'),
            ('ornek', 'k-NN with six points', '<p>Six labeled examples with two features: class A has '
             '<span class="m">(1, 1), (2, 1), (1, 3)</span>; class B has <span class="m">(4, 2), (5, 4), (4, 5)</span>. '
             'The point to classify is <span class="m">q = (3, 2)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Distances.</strong> B(4,2): <span class="m">√(1 + 0) = 1</span>; A(2,1): '
             '<span class="m">√(1 + 1) ≈ 1.41</span>; A(1,1): <span class="m">√(4 + 1) ≈ 2.24</span>; '
             'A(1,3): <span class="m">√(4 + 1) ≈ 2.24</span>; B(5,4): <span class="m">√(4 + 4) ≈ 2.83</span>; '
             'B(4,5): <span class="m">√(1 + 9) ≈ 3.16</span>.</li>'
             '<li><strong>k = 1.</strong> The nearest example is B(4,2); the decision is B.</li>'
             '<li><strong>k = 3.</strong> The nearest three are B(4,2), A(2,1) and one of the A examples at distance 2.24; '
             'both are A. Two A, one B: the decision is A.</li>'
             '<li><strong>k = 5.</strong> Three A (up to 2.24) and two B (at 1 and 2.83): the decision is again A.</li></ol>'
             '<p>The same point was classified differently depending on k. With k = 1 the decision hangs on a single '
             'neighbor, possibly a noisy one; as k grows the decision gets smoother. By the 1967 result of Cover and Hart, '
             'as the number of examples goes to infinity the error of the 1-NN rule is at most twice the Bayes error; so '
             'this simple rule gives a reasonable result even with no assumption about the distributions.</p>'),
            'Choosing k is model selection: a very small k leads to overfitting, a very large k to oversmoothing. It is '
            'usually odd (to avoid ties) and chosen with a validation set or cross-validation, which are covered in the '
            '<a href="Chapter_03_Machine_Learning.html">Machine Learning</a> course.',
            ('hata', '<p>Using features directly when their scales differ. Describe a person by age and income: the query is '
             '<span class="m">q = (30 years, 50,000)</span>; two examples are '
             '<span class="m">p<sub>1</sub> = (60, 50,500)</span> and <span class="m">p<sub>2</sub> = (31, 56,000)</span>. '
             'Raw distances: <span class="m">d(q, p<sub>1</sub>) = √(30<sup>2</sup> + 500<sup>2</sup>) ≈ 501</span> and '
             '<span class="m">d(q, p<sub>2</sub>) = √(1 + 6000<sup>2</sup>) ≈ 6000</span>. The nearest is '
             'p<sub>1</sub>; the 30-year age gap is ignored only because the income numbers are large. If we divide each '
             'feature by its range (assume an age range of 50 and an income range of 80,000) the distances become '
             '<span class="m">√(0.6<sup>2</sup> + 0.00625<sup>2</sup>) ≈ 0.60</span> and '
             '<span class="m">√(0.02<sup>2</sup> + 0.075<sup>2</sup>) ≈ 0.078</span>, and now p<sub>2</sub> is the '
             'nearest. In distance-based methods the features are scaled first.</p>'),
        ]),
        dict(baslik='Feature space and dimensionality reduction: PCA', govde=[
            'As the number of measurements grows, the feature space expands while the number of examples stays the same; '
            'examples become sparse and neighbors are no longer really close. This is the <em>curse of '
            'dimensionality</em>. The remedy is to reduce the number of features: either <em>select</em> the most useful '
            'ones, or <em>extract</em> a smaller number of new features as combinations of the old ones. The best-known '
            'method of the second kind is <strong>principal component analysis</strong> (PCA).',
            ('tanim', 'PCA', '<p>Rotates the data to the directions of largest variance. First the mean is subtracted; then '
             'the eigenvectors of the covariance matrix are found. An eigenvalue is the variance along its direction. The '
             'eigenvector with the largest eigenvalue is the first principal component. Projecting the data onto only the '
             'first few components reduces the dimension.</p>'),
            ('ornek', 'Principal components of five points', '<p>Five examples: <span class="m">(1,2), (2,3), (3,5), (4,4), (5,6)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> <span class="m">(3, 4)</span>. After subtracting it the deviations are '
             '<span class="m">(−2,−2), (−1,−1), (0,1), (1,0), (2,2)</span>.</li>'
             '<li><strong>Covariance</strong> (dividing by <span class="m">n − 1 = 4</span>): '
             '<span class="m">s<sub>xx</sub> = (4+1+0+1+4)/4 = 2.5</span>; '
             '<span class="m">s<sub>yy</sub> = (4+1+1+0+4)/4 = 2.5</span>; '
             '<span class="m">s<sub>xy</sub> = (4+1+0+0+4)/4 = 2.25</span>. '
             'The matrix is <span class="m">[[2.5, 2.25], [2.25, 2.5]]</span>.</li>'
             '<li><strong>Eigenvalues.</strong> Since the diagonal entries are equal, '
             '<span class="m">λ = 2.5 ± 2.25</span>: <span class="m">λ<sub>1</sub> = 4.75</span>, '
             '<span class="m">λ<sub>2</sub> = 0.25</span>. The eigenvectors are <span class="m">(1, 1)/√2</span> and '
             '<span class="m">(1, −1)/√2</span>.</li>'
             '<li><strong>Explained variance.</strong> <span class="m">4.75 / (4.75 + 0.25) = 95%</span>. Replacing the two '
             'features with one component keeps 95% of the variance.</li>'
             '<li><strong>Projection.</strong> The values on the first component are '
             '<span class="m">(d<sub>x</sub> + d<sub>y</sub>)/√2</span>: '
             '<span class="m">−2.83, −1.41, 0.71, 0.71, 2.83</span>. The two-dimensional data became one number.</li></ol>'),
            'PCA does not look at labels. It finds the direction in which the data spreads, not the direction that '
            'separates the classes. A method that aims at separation is Fisher linear discriminant analysis (LDA), which '
            'looks for the direction that pushes the class means apart while shrinking the spread inside each class. The '
            'concepts of matrix, eigenvalue and eigenvector are treated in detail in the '
            '<a href="Chapter_31_Linear_Algebra.html">Linear Algebra</a> course.',
            ('hata', '<p>Believing that the direction of largest variance is the most discriminative one. Six points: class A '
             '<span class="m">(1,2), (3,4), (5,6)</span>, class B <span class="m">(2,1), (4,3), (6,5)</span>. The '
             'covariance matrix is <span class="m">[[3.5, 2.9], [2.9, 3.5]]</span>, the eigenvalues are '
             '<span class="m">6.4</span> and <span class="m">0.6</span>, and the first component carries 91% of the '
             'variance. But along this direction (1,1)/√2 the two classes project to the same values (3, 7, 11 over √2 for '
             'both); the classes are completely mixed. The direction that separates them is (1,−1)/√2: always −1/√2 for A '
             'and +1/√2 for B. The component PCA throws away as "low variance" carries all the discriminative '
             'information here.</p>'),
        ]),
    ],
    ozet=[
        'Pattern recognition extracts a feature vector from a measurement and decides a class; the chain is sensing, '
        'preprocessing, feature extraction, classification and evaluation.',
        'The Bayes decision picks the class with the largest posterior; the posterior is proportional to likelihood times '
        'prior, and error costs shift the decision boundary.',
        'If the classes overlap even the best decision errs; this lower bound is the Bayes error.',
        'The nearest-neighbor rule looks straight at labeled examples without knowing the distributions; the result '
        'depends on k and on the distance, hence on the scale of the features.',
        'As the number of features grows, examples become sparse (the curse of dimensionality); PCA reduces to the '
        'directions that keep variance, but it does not guarantee the direction that separates the classes.',
    ],
    sorular=[
        ('10% of the screws on the line are defective. A test flags a defective screw as "defective" with probability 90% '
         'and a good screw as "defective" with probability 20%. A screw is flagged "defective"; what is the probability '
         'that it really is defective?',
         'Bayes\' rule: <span class="m">P(D|+) = 0.9 · 0.1 / (0.9 · 0.1 + 0.2 · 0.9) = 0.09 / 0.27 = 1/3</span>. Although '
         'the test looks good, defective screws are rare, so only a third of the flagged screws are really defective.'),
        ('Let the class means be 10 (good) and 14 (defective), both with standard deviation 2. The priors are 0.9 (good) '
         'and 0.1 (defective). Find the Bayes decision threshold. What would it be with equal priors?',
         'With equal priors the threshold is the midpoint of the means: 12. With priors 0.9/0.1, '
         '<span class="m">x* = 12 + (4/4) · ln(0.9/0.1) = 12 + ln 9 ≈ 14.20</span>. The threshold is even above the '
         'defective mean (14): good screws are so numerous that a measurement of 14 is still decided "good".'),
        ('For the six-point data of the second section, classify <span class="m">q = (3, 2)</span> with k = 1 and k = 5.',
         'Distance order: B(4,2) 1; A(2,1) 1.41; A(1,1) and A(1,3) 2.24; B(5,4) 2.83; B(4,5) 3.16. k = 1: B. k = 5: '
         'three A, two B; the decision is A. The choice of k changed the decision.'),
        ('Find the eigenvalues and the variance fraction explained by the first component for data with covariance matrix '
         '<span class="m">[[3, 1], [1, 3]]</span>.',
         'The diagonal entries are equal, so <span class="m">λ = 3 ± 1</span>: 4 and 2 (eigenvectors (1,1)/√2 and '
         '(1,−1)/√2). The fraction is <span class="m">4 / (4 + 2) = 2/3 ≈ 66.7%</span>. With one component a third of the '
         'variance is lost.'),
        ('The features of both classes come from the same distribution, and the priors are 0.7 and 0.3. What is the lower '
         'bound on the expected error for any classifier?',
         'The measurement says nothing about the class, so the best decision is always to pick the common class; the error '
         'is 0.3. This is the Bayes error: when classes overlap completely, no method can do better.'),
        ('A student first looks at all the data, picks the 20 features most correlated with the class out of 1000, and then '
         'runs cross-validation with these 20 features and reports the error. Why is this misleading?',
         'Feature selection used the labels and also saw the test folds; in every fold of the cross-validation the test '
         'data had leaked into the selection, so the error comes out lower than it really is. Selection must be done '
         'inside each fold, on the training part only.'),
    ],
    ileri=[
        'R. O. Duda, P. E. Hart and D. G. Stork, <em>Pattern Classification</em> (2nd ed., 2001): covers the topics of this '
        'note at textbook level, from Bayesian decision theory to nearest neighbor and PCA.',
        'C. M. Bishop, <em>Pattern Recognition and Machine Learning</em> (2006): builds the probabilistic view more '
        'broadly; a good next step for Bayesian methods and mixture models.',
        'S. Theodoridis and K. Koutroumbas, <em>Pattern Recognition</em> (4th ed., 2009): treats classifiers, feature '
        'selection and clustering from an engineering viewpoint.',
    ],
)
