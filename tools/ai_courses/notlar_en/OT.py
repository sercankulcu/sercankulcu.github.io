# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 8 lecture notes, Pattern Recognition: Bayesian decision theory, the nearest-neighbor rule and distance, feature space and PCA, with worked examples.',
    lead=('On a production line every screw is measured for length, and a machine has to sort each one as "good" or '
          '"defective". Defective screws tend to be a little longer, but some good screws come out long as well, so the '
          'measurement alone cannot settle the matter. Pattern recognition is the study of exactly this situation: how to '
          'extract features from measurements, how to build a decision rule that accounts for the way the classes are '
          'distributed and for what each kind of mistake costs, and how to measure how often that rule is wrong. This '
          'note introduces the course and illustrates its three core ideas with small examples you can work by hand.'),
    ciktilar=[
        ('A recognition system', 'Break a problem down into sensing, preprocessing, feature extraction, classification '
                                 'and evaluation, and explain feature vectors and feature space with an example.'),
        ('Bayes decision', 'Decide an object\'s class from its prior, likelihood and posterior probability, and compute '
                           'how the decision boundary moves when the error costs change.'),
        ('Nearest neighbor', 'Carry out a k-nearest-neighbor decision by hand on a small dataset using Euclidean distance, '
                             'and show how the scale of the features affects the result.'),
        ('Dimensionality reduction', 'Find the principal components of a 2×2 covariance matrix and explain why the '
                                     'direction of largest variance is not necessarily the most discriminative one.'),
        ('Where the course fits', 'Explain how pattern recognition differs from machine learning, computer vision, image '
                                'processing and biometrics.'),
    ],
    giris=[
        'Two objects with identical measurements can belong to different classes: a screw 53.5 mm long might be good or '
        'it might be defective. Pattern recognition is therefore less about finding a rule than about deciding under '
        'uncertainty. Given nothing but the measurements, and knowing both how likely and how costly a mistake is, which '
        'class should we choose?',
        'The course approaches this question as a chain of steps. A sensor takes a measurement, preprocessing removes the '
        'noise, and feature extraction boils the measurement down to a few discriminative numbers, the <em>feature '
        'vector</em>. A classifier then examines this vector and chooses a class, and evaluation counts the errors. Every '
        'link matters. If the features fail to separate the classes, not even the best classifier can help; if the '
        'classes genuinely overlap, even the best possible decision will be wrong at some rate.',
        ('h3', 'Feature space'),
        'With <span class="m">d</span> features we get a <span class="m">d</span>-dimensional space in which every example '
        'is a point. The classifier\'s job is to divide this space into regions, one per class, and the surface between '
        'regions is the <em>decision boundary</em>. With two features it is a line or curve, with three a surface; in '
        'higher dimensions we can no longer picture it, but the idea is the same. The three core ideas of the course '
        'answer three questions: how to decide with as few errors as possible (Bayes), how to classify a new point by '
        'looking at its neighbors (nearest neighbor), and what to do when the feature space is very large '
        '(dimensionality reduction).',
    ],
    cekirdek=[
        dict(baslik='Bayesian decision theory: prior, likelihood and cost', govde=[
            'Consider two classes of screws, good (G) and defective (D). Even before measuring anything we know something '
            'about them, namely what fraction of the screws on the line are defective. This is the <em>prior '
            'probability</em>. A measurement updates what we know, and Bayes\' rule tells us how.',
            ('tanim', 'Bayes\' rule and the decision', '<p><span class="m">P(D | x) = P(x | D) · P(D) / P(x)</span>. '
             'Here <span class="m">P(D)</span> is the prior, <span class="m">P(x | D)</span> is the likelihood (how typical '
             'the measurement x is for class D) and <span class="m">P(D | x)</span> is the posterior. The Bayes decision '
             'chooses the class with the largest posterior. With two classes <span class="m">P(x)</span> appears on both '
             'sides, so it is enough to compare <span class="m">P(x | D)·P(D)</span> with <span class="m">P(x | G)·P(G)</span>. '
             'No other decision rule achieves a lower expected error; the error that still remains, because the classes '
             'overlap, is called the <em>Bayes error</em>.</p>'),
            ('ornek', 'Deciding from a screw length', '<p>Suppose good screws have a mean length of 50 mm and defective ones '
             '56 mm, both normally distributed (the bell curve, see '
             '<a href="Chapter_32_Probability_and_Statistics.html">Chapter 32</a>) with a standard deviation of 2 mm. On this line 20% of the screws are '
             'defective, so <span class="m">P(D) = 0.2</span> and <span class="m">P(G) = 0.8</span> (the values are '
             'illustrative). We measure a screw at <span class="m">x = 53.5</span> mm.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Likelihood ratio.</strong> The exponent of the normal density is '
             '<span class="m">−(x − μ)<sup>2</sup> / (2σ<sup>2</sup>)</span>, which gives '
             '<span class="m">3.5<sup>2</sup>/8 = 1.531</span> for good screws and '
             '<span class="m">2.5<sup>2</sup>/8 = 0.781</span> for defective ones. The ratio is therefore '
             '<span class="m">P(x|D)/P(x|G) = e<sup>1.531 − 0.781</sup> = e<sup>0.75</sup> ≈ 2.12</span>, meaning this '
             'length is about twice as typical of a defective screw as of a good one.</li>'
             '<li><strong>Multiply by the prior.</strong> The ratio of the posteriors is '
             '<span class="m">P(D|x)/P(G|x) = 2.12 · (0.2/0.8) ≈ 0.53</span>.</li>'
             '<li><strong>Posterior probability.</strong> <span class="m">P(D|x) = 0.53 / (1 + 0.53) ≈ 0.346</span> and '
             '<span class="m">P(G|x) ≈ 0.654</span>.</li>'
             '<li><strong>Decision.</strong> To keep errors to a minimum we call the screw "good". Had the priors been '
             'equal (0.5/0.5), the ratio would have stayed at 2.12, giving <span class="m">P(D|x) ≈ 0.68</span>, and we would have called it "defective".</li>'
             '<li><strong>Cost.</strong> Now suppose that letting a defective screw through costs 5 times as much as '
             'scrapping a good one. Calling the screw "good" has an expected loss of <span class="m">5 · 0.346 ≈ 1.73</span>, '
             'while calling it "defective" has <span class="m">1 · 0.654 ≈ 0.65</span>. Choosing the smaller loss, we now say "defective".</li></ol>'
             '<p>The same measurement led to different decisions once the prior and the costs changed, and this is the '
             'central lesson of Bayesian decision theory: the right decision depends not just on the measurement but also '
             'on how common each class is and on what mistakes cost.</p>'),
            'Since the two variances are equal here, the decision boundary is a single threshold, '
            '<span class="m">x* = (μ<sub>G</sub> + μ<sub>D</sub>)/2 + σ<sup>2</sup>/(μ<sub>D</sub> − μ<sub>G</sub>) · '
            'ln(P(G)/P(D))</span>, and we say "defective" whenever <span class="m">x &gt; x*</span>. With equal priors and '
            'equal costs the threshold sits at the midpoint of the two means, 53 mm. Priors of 0.8/0.2 push it up to '
            '<span class="m">53 + (4/6) · ln 4 ≈ 53.92</span> mm. If a missed defect costs 5 times as much, <span class="m">P(D)</span> is multiplied by 5, the ratio becomes '
            '<span class="m">0.8 / (5 · 0.2) = 0.8</span>, and the threshold drops to '
            '<span class="m">53 + (4/6) · ln(0.8) ≈ 52.85</span> mm. Because a missed defective screw is '
            'expensive, shorter screws now come under suspicion too.',
            ('hata', '<p>Assuming the decision boundary always lies at the midpoint of the two class means. That is true only '
             'when the classes are equally common and both errors cost the same. In the example above the threshold came '
             'out at 53.92 mm rather than 53 mm, which is why the 53.5 mm screw, although above the midpoint, was '
             'classified as "good". When the classes are imbalanced, the threshold moves away from the common class and '
             'toward the rare one.</p>'),
        ]),
        dict(baslik='The nearest-neighbor rule and distance', govde=[
            'The Bayes decision requires the class distributions, but in real problems what we have is not distributions '
            'but labeled examples. The <em>nearest-neighbor</em> rule skips estimation altogether and works directly with '
            'the examples: a new point is given the class of the closest labeled example in feature space. The '
            '<em>k-nearest-neighbor</em> (k-NN) rule looks at the <span class="m">k</span> closest examples instead and '
            'chooses the class that appears most often among them. There is no training step; all the examples are '
            'stored, and distances are computed only when a decision is needed.',
            ('tanim', 'Euclidean distance', '<p>For two feature vectors <span class="m">a</span> and <span class="m">b</span>, '
             '<span class="m">d(a, b) = √( Σ (a<sub>j</sub> − b<sub>j</sub>)<sup>2</sup> )</span>. Other distances such as '
             'Manhattan and Mahalanobis are also used, and in every case the decision depends on what we mean by "close".</p>'),
            ('ornek', 'k-NN with six points', '<p>We have six labeled examples with two features each: class A contains '
             '<span class="m">(1, 1), (2, 1), (1, 3)</span> and class B contains <span class="m">(4, 2), (5, 4), (4, 5)</span>. '
             'We want to classify the point <span class="m">q = (3, 2)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Distances.</strong> B(4,2): <span class="m">√(1 + 0) = 1</span>; A(2,1): '
             '<span class="m">√(1 + 1) ≈ 1.41</span>; A(1,1): <span class="m">√(4 + 1) ≈ 2.24</span>; '
             'A(1,3): <span class="m">√(4 + 1) ≈ 2.24</span>; B(5,4): <span class="m">√(4 + 4) ≈ 2.83</span>; '
             'B(4,5): <span class="m">√(1 + 9) ≈ 3.16</span>.</li>'
             '<li><strong>k = 1.</strong> The nearest example is B(4,2), so the decision is B.</li>'
             '<li><strong>k = 3.</strong> The three nearest are B(4,2), A(2,1) and one of the two A examples at distance 2.24, '
             'which are both A. With two votes for A and one for B, the decision is A.</li>'
             '<li><strong>k = 5.</strong> Three A examples (up to 2.24) and two B examples (at 1 and 2.83) give A again.</li></ol>'
             '<p>The same point received different classes depending on k. With k = 1 the decision rests on a single '
             'neighbor, which may be noisy; larger values of k make the decision smoother. Cover and Hart showed in 1967 that, '
             'as the number of examples goes to infinity, the error of the 1-NN rule is at most twice the Bayes error, so '
             'this simple rule performs reasonably well without any assumptions about the distributions.</p>'),
            'Choosing k is a matter of model selection: too small a k overfits, too large a k oversmooths. With two '
            'classes it is usually taken to be odd, to avoid ties, and it is chosen with a validation set or with cross-validation, both of which are '
            'covered in the <a href="Chapter_03_Machine_Learning.html">Machine Learning</a> course.',
            ('hata', '<p>Using features as they are when their scales differ. Suppose people are described by age and income, '
             'the query is <span class="m">q = (30 years, 50,000)</span>, and there are two examples, '
             '<span class="m">p<sub>1</sub> = (60, 50,500)</span> and <span class="m">p<sub>2</sub> = (31, 56,000)</span>. '
             'The raw distances are <span class="m">d(q, p<sub>1</sub>) = √(30<sup>2</sup> + 500<sup>2</sup>) ≈ 501</span> and '
             '<span class="m">d(q, p<sub>2</sub>) = √(1 + 6000<sup>2</sup>) ≈ 6000</span>, so p<sub>1</sub> is the '
             'nearest; the 30-year age gap is ignored simply because income is measured in large numbers. If we divide each '
             'feature by its range (say 50 for age and 80,000 for income), the distances become '
             '<span class="m">√(0.6<sup>2</sup> + 0.00625<sup>2</sup>) ≈ 0.60</span> and '
             '<span class="m">√(0.02<sup>2</sup> + 0.075<sup>2</sup>) ≈ 0.078</span>, and p<sub>2</sub> is now the '
             'nearest. Distance-based methods should always scale the features first.</p>'),
        ]),
        dict(baslik='Feature space and dimensionality reduction: PCA', govde=[
            'As we add measurements, the feature space grows while the number of examples does not. The examples become '
            'sparse, and a point\'s neighbors are no longer really close to it. This is the <em>curse of '
            'dimensionality</em>. The remedy is to reduce the number of features, either by <em>selecting</em> the most '
            'useful ones or by <em>extracting</em> a smaller set of new features that combine the old ones. The best-known '
            'method of the second kind is <strong>principal component analysis</strong> (PCA).',
            ('tanim', 'PCA', '<p>PCA rotates the data onto the directions of largest variance. The mean is subtracted first, '
             'and then the eigenvectors of the covariance matrix are computed; each eigenvalue is the variance along its '
             'eigenvector. The eigenvector with the largest eigenvalue is the first principal component. Projecting the data '
             'onto just the first few components reduces its dimension.</p>'),
            ('ornek', 'Principal components of five points', '<p>Take five examples: <span class="m">(1,2), (2,3), (3,5), (4,4), (5,6)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> The mean is <span class="m">(3, 4)</span>, and subtracting it leaves the deviations '
             '<span class="m">(−2,−2), (−1,−1), (0,1), (1,0), (2,2)</span>.</li>'
             '<li><strong>Covariance</strong> (dividing by <span class="m">n − 1 = 4</span>): '
             '<span class="m">s<sub>xx</sub> = (4+1+0+1+4)/4 = 2.5</span>; '
             '<span class="m">s<sub>yy</sub> = (4+1+1+0+4)/4 = 2.5</span>; '
             '<span class="m">s<sub>xy</sub> = (4+1+0+0+4)/4 = 2.25</span>. '
             'This gives the matrix <span class="m">[[2.5, 2.25], [2.25, 2.5]]</span>.</li>'
             '<li><strong>Eigenvalues.</strong> A matrix of the form <span class="m">[[a, b], [b, a]]</span> has '
             'eigenvalues <span class="m">a ± b</span>. Because the diagonal entries are equal here, '
             '<span class="m">λ = 2.5 ± 2.25</span>, so <span class="m">λ<sub>1</sub> = 4.75</span> and '
             '<span class="m">λ<sub>2</sub> = 0.25</span>, with eigenvectors <span class="m">(1, 1)/√2</span> and '
             '<span class="m">(1, −1)/√2</span>.</li>'
             '<li><strong>Explained variance.</strong> <span class="m">4.75 / (4.75 + 0.25) = 95%</span>, so replacing the two '
             'features with a single component keeps 95% of the variance.</li>'
             '<li><strong>Projection.</strong> The values along the first component are '
             '<span class="m">(d<sub>x</sub> + d<sub>y</sub>)/√2</span>: '
             '<span class="m">−2.83, −1.41, 0.71, 0.71, 2.83</span>. Each two-dimensional point has become a single number.</li></ol>'),
            'PCA ignores the labels. It finds the direction in which the data spreads out, not the one that separates the '
            'classes. A method that does aim at separation is Fisher\'s linear discriminant analysis (LDA), which looks for '
            'the direction that pushes the class means apart while keeping the spread within each class small. (It shares '
            'only its abbreviation with the topic modeling method in '
            '<a href="Chapter_06_Natural_Language_Processing.html">Chapter 6</a>.) Matrices, '
            'eigenvalues and eigenvectors are treated in detail in the '
            '<a href="Chapter_31_Linear_Algebra.html">Linear Algebra</a> course.',
            ('hata', '<p>Believing that the direction of largest variance is always the most discriminative. Take six points, '
             'class A at <span class="m">(1,2), (3,4), (5,6)</span> and class B at <span class="m">(2,1), (4,3), (6,5)</span>. '
             'Their covariance matrix is <span class="m">[[3.5, 2.9], [2.9, 3.5]]</span>, with eigenvalues '
             '<span class="m">6.4</span> and <span class="m">0.6</span>, so the first component carries 91% of the '
             'variance. Yet along this direction, (1,1)/√2, the two classes project onto the same values (3, 7 and 11, each '
             'divided by √2), so they are completely mixed. The direction that separates them is (1,−1)/√2, where every A '
             'point lands at −1/√2 and every B point at +1/√2. Here the component PCA discards as "low variance" carries all '
             'of the discriminative information.</p>'),
        ]),
    ],
    ozet=[
        'Pattern recognition extracts a feature vector from a measurement and assigns a class; the chain runs through '
        'sensing, preprocessing, feature extraction, classification and evaluation.',
        'The Bayes decision chooses the class with the largest posterior, which is proportional to likelihood times prior; '
        'error costs shift the decision boundary.',
        'When the classes overlap, even the best decision makes errors; this lower bound is the Bayes error.',
        'The nearest-neighbor rule works directly with labeled examples and needs no knowledge of the distributions; its '
        'result depends on k and on the distance, and therefore on the scale of the features.',
        'As the number of features grows, the examples become sparse (the curse of dimensionality). PCA reduces the data to '
        'the directions that preserve variance, but these are not guaranteed to be the directions that separate the classes.',
    ],
    sorular=[
        ('On a production line 10% of the screws are defective. A test flags a defective screw as "defective" with '
         'probability 90% and a good screw with probability 20%. If a screw is flagged "defective", what is the probability '
         'that it really is defective?',
         'By Bayes\' rule, <span class="m">P(D|+) = 0.9 · 0.1 / (0.9 · 0.1 + 0.2 · 0.9) = 0.09 / 0.27 = 1/3</span>. The test '
         'looks good, but because defective screws are rare, only a third of the flagged screws are actually defective.'),
        ('The class means are 10 (good) and 14 (defective), both with standard deviation 2, and the priors are 0.9 (good) '
         'and 0.1 (defective). Find the Bayes decision threshold. What would it be with equal priors?',
         'With equal priors the threshold is the midpoint of the means, 12. With priors of 0.9/0.1, '
         '<span class="m">x* = 12 + (4/4) · ln(0.9/0.1) = 12 + ln 9 ≈ 14.20</span>. The threshold now lies above even the '
         'defective mean (14): good screws are so common that a measurement of 14 is still classified as "good".'),
        ('Using the six-point data from Example 8.2, classify <span class="m">q = (3, 2)</span> with k = 1 and with k = 5.',
         'In order of distance: B(4,2) 1; A(2,1) 1.41; A(1,1) and A(1,3) 2.24; B(5,4) 2.83; B(4,5) 3.16. With k = 1 the '
         'decision is B. With k = 5 there are three A and two B, so the decision is A. Changing k changed the result.'),
        ('For data with covariance matrix <span class="m">[[3, 1], [1, 3]]</span>, find the eigenvalues and the fraction of '
         'variance explained by the first component.',
         'The diagonal entries are equal, so <span class="m">λ = 3 ± 1</span>, giving 4 and 2 (with eigenvectors (1,1)/√2 '
         'and (1,−1)/√2). The fraction is <span class="m">4 / (4 + 2) = 2/3 ≈ 66.7%</span>, so keeping one component '
         'loses a third of the variance.'),
        ('The features of two classes come from the same distribution, and the priors are 0.7 and 0.3. What is the lowest '
         'expected error any classifier can achieve?',
         'Since the measurement says nothing about the class, the best strategy is always to choose the more common class, '
         'which gives an error of 0.3. This is the Bayes error: when the classes overlap completely, no method can do better.'),
        ('A student looks at all the data, picks the 20 of 1000 features most correlated with the class, then runs '
         'cross-validation with these 20 features and reports the error. Why is this result misleading?',
         'The feature selection used the labels and saw the test folds as well, so in every fold of the cross-validation '
         'the test data had already leaked into the selection, and the reported error is lower than the true one. '
         'Selection has to be done inside each fold, using only the training part.'),
    ],
    ileri=[
        'R. O. Duda, P. E. Hart and D. G. Stork, <em>Pattern Classification</em> (2nd ed., 2001): covers the topics of this '
        'note at textbook level, from Bayesian decision theory to nearest neighbor and PCA.',
        'C. M. Bishop, <em>Pattern Recognition and Machine Learning</em> (2006): develops the probabilistic view more '
        'broadly and is a good next step for Bayesian methods and mixture models.',
        'S. Theodoridis and K. Koutroumbas, <em>Pattern Recognition</em> (4th ed., 2009): treats classifiers, feature '
        'selection and clustering from an engineering point of view.',
    ],
)
