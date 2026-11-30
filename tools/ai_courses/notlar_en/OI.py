# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 32 lecture notes: the question, history and core concepts of '
             'Probability and Statistics; conditional probability and Bayes\' rule, expectation, variance and the central '
             'limit theorem, estimation and hypothesis testing; worked examples, overlaps and differences with '
             'neighboring courses.'),
    lead=('A hospital introduces a new screening test, and the manufacturer says it is "95 percent reliable". What should '
          'we tell a patient whose test comes back positive? The answer can be a much lower number than most people '
          'expect, and the way to find it runs through probability. Probability and Statistics teaches how to express '
          'uncertainty with numbers and how to say how sure we can be when we draw conclusions from limited data. These '
          'notes introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Probability and Bayes', 'Define conditional probability and use Bayes\' rule to compute the probability of '
                                  'disease from a test result.'),
        ('Random variables', 'Compute the expected value and variance of a discrete random variable; find the standard '
                             'error of a mean.'),
        ('Estimation', 'Estimate a proportion from a sample and compute its approximate 95% confidence interval.'),
        ('Hypothesis testing', 'Find the z statistic and the p-value for a difference of two proportions; interpret the '
                               'p-value correctly.'),
        ('Place of the course', 'State how probability and statistics relate to machine learning, data science, '
                                'probabilistic graphical models and information theory.'),
    ],
    giris=[
        'Certain knowledge is rare in the real world. We do not know a coin\'s probability of heads, we see a drug\'s '
        'effect in only a few hundred patients, we measure a model\'s quality only on the test sample we happen to have. '
        'In this situation the course asks two questions. The first is a <em>probability</em> question: when the process '
        'is known, which outcomes should we expect, and how often? The second is a <em>statistics</em> question: when the '
        'outcomes have been observed, what can we say about the process? Probability goes from cause to effect, statistics '
        'from effect to cause.',
        'Mixing up these directions is the most common thinking error. "Does a sick person test positive?" and "is a '
        'person who tested positive sick?" are two different questions with very different answers; the bridge between '
        'them is Bayes\' rule. The first core section builds that bridge.',
        ('h3', 'Sample and population'),
        'The basic distinction in statistics is between the <em>sample</em> we observe and the <em>population</em> we care '
        'about. In an A/B test, the 4000 users who saw the new screen are the sample; the population is everyone who '
        'will use the system in the future. When the sample is chosen at random, every number computed from it (a mean, '
        'a proportion) is itself a random variable: another sample would have given another value. Knowing how much it '
        'varies determines how far a result can be trusted. Estimation and hypothesis testing are the tools that measure '
        'this variation. The same tools appear in machine learning: the test-set accuracy in '
        '<a href="Chapter_03_Machine_Learning.html">Machine Learning</a> is also a number computed from a sample.',
    ],
    cekirdek=[
        dict(baslik='Conditional probability and Bayes\' rule', govde=[
            'When we learn something about an event, its probability changes. <em>Conditional probability</em> is the '
            'probability of event A given that event B has happened. Bayes\' rule turns the two directions around: knowing '
            'the probability of the evidence under a hypothesis, it gives the probability of the hypothesis under the '
            'evidence.',
            ('tanim', 'Conditional probability and Bayes\' rule', '<p><span class="m">P(A | B) = P(A ∩ B) / P(B)</span> '
             '(when <span class="m">P(B) &gt; 0</span>). Bayes\' rule: '
             '<span class="m">P(H | E) = P(E | H) · P(H) / P(E)</span>, where '
             '<span class="m">P(H)</span> is the prior, <span class="m">P(E | H)</span> the likelihood and '
             '<span class="m">P(H | E)</span> the posterior. The denominator comes from the law of total probability: '
             '<span class="m">P(E) = P(E | H) P(H) + P(E | H<sup>c</sup>) P(H<sup>c</sup>)</span>.</p>'),
            ('ornek', 'What does a positive test tell us?', '<p>Let a disease occur in <span class="m">1%</span> of the '
             'population (the base rate). The test is positive for <span class="m">90%</span> of sick people '
             '(sensitivity 0.90) and negative for <span class="m">95%</span> of healthy people (specificity 0.95, so the '
             'false alarm rate is 0.05). What is the probability that a person with a positive test is sick? The easiest '
             'way is to imagine 10,000 people (natural frequencies).</p>'
             '<ol class="nt-steps">'
             '<li><strong>The sick.</strong> 1% of 10,000 are sick: 100 sick, 9,900 healthy.</li>'
             '<li><strong>True positives.</strong> 90% of the 100 sick test positive: <span class="m">90</span> people.</li>'
             '<li><strong>False alarms.</strong> 5% of the 9,900 healthy test positive: '
             '<span class="m">495</span> people.</li>'
             '<li><strong>All positives.</strong> <span class="m">90 + 495 = 585</span> people.</li>'
             '<li><strong>Posterior.</strong> <span class="m">P(sick | positive) = 90 / 585 ≈ 0.154</span>.</li>'
             '</ol>'
             '<p>The formula gives the same result: <span class="m">0.90 · 0.01 / (0.90 · 0.01 + 0.05 · 0.99) = '
             '0.009 / 0.0585 ≈ 0.154</span>. Even with a "very reliable" test, a person who tests positive is sick with '
             'a probability of only about 15%, because the disease is rare and healthy people vastly outnumber the sick. '
             '(The values are illustrative.)</p>'
             '<p>Now the same person takes the test a second time and is positive again (treat the two tests as '
             'independent). The prior is now 0.154. In odds form: '
             '<span class="m">0.154 / 0.846 ≈ 0.182</span>; each positive result multiplies the odds by '
             '<span class="m">0.90 / 0.05 = 18</span>: <span class="m">0.182 · 18 ≈ 3.27</span>, '
             'so the probability is <span class="m">3.27 / 4.27 ≈ 0.77</span>. After a second positive result the '
             'probability of being sick rises to about 77%.</p>'),
            'This calculation is not only for physicians. The Naive Bayes classifier used as a spam filter performs the '
            'same operation: when the word "discount" appears in a message, it updates the probability that the message '
            'is spam using the prior odds and the frequency of the word in the two classes. Updating a probability as '
            'evidence accumulates is the heart of Bayesian inference.',
            ('hata', '<p>Reading "the test is 95% accurate" as "a person who tests positive is sick with 95% '
             'probability". The first statement is about <span class="m">P(positive | sick)</span>, the second about '
             '<span class="m">P(sick | positive)</span>. The difference between them is the base rate: the gap between '
             '0.90 and 0.154 in the example above comes from it. Reasoning that ignores the base rate is called the '
             '<em>base rate fallacy</em>.</p>'),
        ]),
        dict(baslik='Expectation, variance and the central limit theorem', govde=[
            'A random experiment whose outcomes are numbers is described by a <em>random variable</em>. The center of a '
            'distribution is measured by the <em>expected value</em>, its spread by the <em>variance</em>. The square '
            'root of the variance is the <em>standard deviation</em>, which has the same units as the variable.',
            ('tanim', 'Expected value and variance', '<p>For a discrete <span class="m">X</span>, '
             '<span class="m">E[X] = Σ x · P(X = x)</span> and '
             '<span class="m">Var(X) = E[(X − E[X])<sup>2</sup>] = E[X<sup>2</sup>] − (E[X])<sup>2</sup></span>. '
             'For a linear transformation, <span class="m">E[aX + b] = a E[X] + b</span> and '
             '<span class="m">Var(aX + b) = a<sup>2</sup> Var(X)</span>.</p>'),
            ('ornek', 'The mean of a fair die and the spread of the average', '<p>Let <span class="m">X</span> be the '
             'number on the top face of a fair die.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Expected value.</strong> <span class="m">E[X] = (1 + 2 + 3 + 4 + 5 + 6) / 6 = 3.5</span>.</li>'
             '<li><strong>Second moment.</strong> <span class="m">E[X<sup>2</sup>] = (1 + 4 + 9 + 16 + 25 + 36) / 6 '
             '= 91/6 ≈ 15.167</span>.</li>'
             '<li><strong>Variance.</strong> <span class="m">Var(X) = 91/6 − 3.5<sup>2</sup> = 35/12 ≈ 2.917</span>; '
             'standard deviation <span class="m">σ ≈ 1.708</span>.</li>'
             '<li><strong>Linear transformation.</strong> For <span class="m">Y = 2X + 1</span>, '
             '<span class="m">E[Y] = 2 · 3.5 + 1 = 8</span> and <span class="m">Var(Y) = 4 · 35/12 ≈ 11.67</span>.</li>'
             '<li><strong>Average of 36 rolls.</strong> For the mean <span class="m">X̄</span> of '
             '<span class="m">n</span> independent observations, <span class="m">E[X̄] = 3.5</span> and '
             '<span class="m">Var(X̄) = σ<sup>2</sup>/n</span>. Its standard deviation (the standard error) is '
             '<span class="m">σ/√n = 1.708 / 6 ≈ 0.285</span>.</li>'
             '<li><strong>Central limit theorem.</strong> <span class="m">X̄</span> is approximately normal. For the '
             'probability that the average exceeds 4, <span class="m">z = (4 − 3.5) / 0.285 ≈ 1.76</span>; from the '
             'normal distribution, <span class="m">P(X̄ &gt; 4) ≈ 0.039</span>.</li></ol>'
             '<p>A single roll can be as far as 2.5 from 3.5, but the average of 36 rolls stays in a very narrow region '
             'around 3.5: fewer than 4% of averages exceed 4.</p>'),
            ('h3', 'Why is the normal distribution everywhere?'),
            'The <em>central limit theorem</em> says that the average of independent, identically distributed observations '
            'approaches the normal distribution as <span class="m">n</span> grows, even when the individual observations '
            'are not normal. A single die is uniform and looks nothing like a bell curve, yet its averages do. The '
            'practical value of the theorem is that we can build confidence intervals and tests for means even when we '
            'do not know the distribution of the process. The <em>law of large numbers</em> says that '
            '<span class="m">X̄</span> approaches the expected value as <span class="m">n</span> grows; this is the '
            'justification for using the sample mean as an estimate.',
            ('hata', '<p>Confusing the standard deviation with the standard error. The standard deviation (1.708) is the '
             'spread of a single observation; the standard error (0.285) is the spread of the <em>mean</em> and shrinks '
             'with <span class="m">√n</span>. To halve the margin of error one needs four times as many observations.</p>'),
        ]),
        dict(baslik='Estimation, confidence intervals and hypothesis testing', govde=[
            'When we sample from a distribution whose parameter we do not know, the first step is an <em>estimate</em> (a '
            'point estimate). In a Bernoulli or binomial model, for example for a click rate <span class="m">p</span>, '
            'the maximum likelihood estimate is the observed proportion: <span class="m">p̂ = k / n</span>. The second '
            'step is to measure the uncertainty of the estimate. The standard error of a proportion is '
            '<span class="m">√(p̂(1 − p̂)/n)</span>, and the approximate 95% confidence interval is '
            '<span class="m">p̂ ± 1.96 · SE</span>.',
            ('ornek', 'A/B test: is the new model really better?', '<p>We ask whether a new recommendation model raises '
             'clicks. Users are split at random into two groups. Old model (A): 200 clicks from 2000 users; new model '
             '(B): 250 clicks from 2000 users (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Estimates.</strong> <span class="m">p̂<sub>A</sub> = 200/2000 = 0.100</span>, '
             '<span class="m">p̂<sub>B</sub> = 250/2000 = 0.125</span>; difference <span class="m">0.025</span>.</li>'
             '<li><strong>Standard error of the difference.</strong> '
             '<span class="m">√(0.1·0.9/2000 + 0.125·0.875/2000) = √(9.97·10<sup>−5</sup>) ≈ 0.00998</span>.</li>'
             '<li><strong>95% confidence interval.</strong> '
             '<span class="m">0.025 ± 1.96 · 0.00998</span> → about <span class="m">[0.0054, 0.0446]</span>. '
             'The interval does not contain 0.</li>'
             '<li><strong>Test.</strong> The null hypothesis is <span class="m">H<sub>0</sub>: p<sub>A</sub> = p<sub>B</sub></span>. '
             'The pooled proportion is <span class="m">450/4000 = 0.1125</span>; the standard error is '
             '<span class="m">√(0.1125 · 0.8875 · (1/2000 + 1/2000)) ≈ 0.00999</span>.</li>'
             '<li><strong>z statistic.</strong> <span class="m">z = 0.025 / 0.00999 ≈ 2.50</span>.</li>'
             '<li><strong>p-value.</strong> Two-sided, <span class="m">p = 2 · P(Z &gt; 2.50) ≈ 0.012</span>.</li></ol>'
             '<p>Since p = 0.012 &lt; 0.05, the null hypothesis is rejected at the 5% level: if the two models were the '
             'same, a difference this large would appear by chance only about 1.2% of the time. The confidence interval '
             'says more: the difference may be anywhere between 0.5 and 4.5 percentage points, so the increase may be '
             'real but small. A decision should also ask whether an effect of that size is worth its cost.</p>'),
            ('tanim', 'p-value', '<p>The probability, if the null hypothesis is true, of a result as extreme as the one '
             'observed or more extreme. A small p-value makes the data surprising under the null hypothesis; it is '
             '<em>not</em> the probability that the null hypothesis is true.</p>'),
            ('hata', '<p>Saying "p = 0.012, so the probability that the new model is better is 98.8%". The p-value is not '
             'the probability of a hypothesis; computing the probability of hypotheses takes Bayesian inference and a '
             'prior. Also, running hundreds of comparisons on the same data and reporting only those with p &lt; 0.05 '
             '(p-hacking, multiple testing) manufactures false findings: when none of 20 independent tests has a real '
             'effect, the probability that at least one comes out "significant" is '
             '<span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>.</p>'),
        ]),
    ],
    ozet=[
        'Probability goes from process to outcomes, statistics from outcomes to process; estimation and testing account '
        'for the fact that a number computed from a sample varies at random.',
        'Bayes\' rule derives <span class="m">P(sick | positive)</span> from <span class="m">P(positive | sick)</span>; for '
        'a rare disease most positive tests can be false alarms, because the base rate determines the result.',
        'The expected value measures the center and the variance the spread; the standard error of the mean of '
        '<span class="m">n</span> observations is <span class="m">σ/√n</span>, and by the central limit theorem the mean '
        'is approximately normal.',
        'A point estimate gives a single number; a confidence interval gives the uncertainty of the estimate, and a '
        'hypothesis test tells whether a difference is chance.',
        'The p-value is not the probability of the null hypothesis; multiple testing and p-hacking manufacture false '
        'findings. The course is the foundation of machine learning, data science and probabilistic graphical models.',
    ],
    sorular=[
        ('A disease has a base rate of 2%, and the test has sensitivity 0.80 and specificity 0.90. What is the '
         'probability that a person who tests positive is sick?',
         'Among 10,000 people there are 200 sick and 9,800 healthy. True positives: <span class="m">200 · 0.80 = 160</span>. '
         'False alarms: <span class="m">9,800 · 0.10 = 980</span>. '
         '<span class="m">P = 160 / (160 + 980) = 160/1140 ≈ 0.140</span>. Even with high sensitivity, only about 14% of '
         'those who test positive are sick.'),
        ('For the sum <span class="m">S</span> of two fair dice, what are <span class="m">E[S]</span> and '
         '<span class="m">Var(S)</span>? Use the fact that the variance of one die is 35/12.',
         'Expectation is additive: <span class="m">E[S] = 3.5 + 3.5 = 7</span>. Because the dice are independent, the '
         'variances add too: <span class="m">Var(S) = 35/12 + 35/12 = 35/6 ≈ 5.83</span>.'),
        ('Five measurements: 4, 6, 5, 7, 8. Compute the mean, the sample standard deviation (denominator '
         '<span class="m">n − 1</span>) and the standard error of the mean.',
         'The mean is <span class="m">30/5 = 6</span>. The squared deviations are 4, 0, 1, 1, 4, summing to 10. The sample '
         'variance is <span class="m">10/4 = 2.5</span> and the standard deviation <span class="m">≈ 1.58</span>. The '
         'standard error is <span class="m">1.58/√5 ≈ 0.71</span>.'),
        ('A coin shows heads 60 times in 100 tosses. Find the 95% confidence interval for the probability of heads and '
         'the z statistic for <span class="m">H<sub>0</sub>: p = 0.5</span>. Is the coin biased?',
         'For the interval, <span class="m">SE = √(0.6 · 0.4 / 100) ≈ 0.049</span>; '
         '<span class="m">0.6 ± 1.96 · 0.049</span> → about <span class="m">[0.504, 0.696]</span>. For the test, the '
         'standard error under the null hypothesis is <span class="m">√(0.5 · 0.5 / 100) = 0.05</span>; '
         '<span class="m">z = (0.6 − 0.5) / 0.05 = 2</span>, two-sided <span class="m">p ≈ 0.046</span>. The evidence is '
         'borderline: the null is rejected at the 5% level, but p is very close to 0.05 and the lower end of the '
         'interval is very close to 0.5. It is too early to call the coin biased from one experiment; it should be '
         'repeated.'),
        ('A paper reports "p = 0.03" and claims "the result is true with 97% probability". Why is this wrong?',
         'The p-value is the probability of data this extreme when the null hypothesis is true, not the probability that '
         'the hypothesis is true. The probability of a hypothesis also needs a prior (Bayes\' rule); for a hypothesis '
         'with a low prior, even p = 0.03 often does not make it true.'),
        ('A researcher compares 20 different features with the outcome in the same data set, running a test at the 0.05 '
         'level for each; in truth, no feature has any effect. How many "significant" results are expected, and what '
         'is the probability of at least one? What should be done?',
         'The expected number is <span class="m">20 · 0.05 = 1</span>. The probability of at least one is '
         '<span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>. The number of tests should be declared in advance and a '
         'correction applied (for example Bonferroni: a threshold of <span class="m">0.05/20 = 0.0025</span> per test); '
         'the finding should be confirmed on separate data.'),
    ],
    ileri=[
        'L. Wasserman, <em>All of Statistics</em> (2004): a short, dense account of probability and inference; its '
        'chapters on estimation and hypothesis testing deepen the second half of these notes.',
        'M. DeGroot and M. Schervish, <em>Probability and Statistics</em> (4th ed., 2012): covers the topics of these '
        'notes at textbook level with many worked examples.',
        'J. Blitzstein and J. Hwang, <em>Introduction to Probability</em> (2nd ed., 2019): presents ideas such as Bayes\' '
        'rule and conditional probability with intuitive examples and plenty of exercises.',
    ],
)
