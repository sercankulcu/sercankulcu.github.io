# -*- coding: utf-8 -*-
NOT = dict(
    excerpt="Chapter 32 lecture notes, Probability and Statistics: conditional probability and Bayes' rule, expectation, variance and the central limit theorem.",
    lead=('A hospital adopts a new screening test that the manufacturer describes as "95 percent reliable". What should '
          'we tell a patient whose test comes back positive? The answer may be far lower than most people expect, and '
          'finding it requires probability. Probability and Statistics teaches how to express uncertainty in numbers and '
          'how to state how confident we can be when drawing conclusions from limited data. These notes introduce the '
          'course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Probability and Bayes', 'Define conditional probability and use Bayes\' rule to compute the probability of '
                                  'disease from a test result.'),
        ('Random variables', 'Compute the expected value and variance of a discrete random variable, and find the '
                             'standard error of a mean.'),
        ('Estimation', 'Estimate a proportion from a sample and compute an approximate 95% confidence interval for it.'),
        ('Hypothesis testing', 'Find the z statistic and p-value for a difference between two proportions, and interpret '
                               'the p-value correctly.'),
        ('Where the course fits', 'Explain how probability and statistics relate to machine learning, data science, '
                                'probabilistic graphical models and information theory.'),
    ],
    giris=[
        'In the real world we rarely know anything for certain. We do not know a coin\'s probability of landing heads, we '
        'see a drug\'s effect in only a few hundred patients, and we measure a model\'s quality only on whatever test '
        'sample we happen to have. Faced with this, the course asks two questions. The first is a question of '
        '<em>probability</em>: if we know the process, which outcomes should we expect, and how often? The second is a '
        'question of <em>statistics</em>: having observed the outcomes, what can we say about the process? Probability '
        'reasons from the process to its outcomes, statistics from the outcomes back to the process.',
        'Confusing these two directions is a common error in reasoning. "Does a sick person test positive?" and '
        '"Is a person who tests positive sick?" are different questions with very different answers, and Bayes\' rule is '
        'the bridge between them. The first core section builds that bridge.',
        ('h3', 'Sample and population'),
        'The fundamental distinction in statistics is between the <em>sample</em> we observe and the <em>population</em> '
        'we care about. An A/B test splits users at random into two groups and compares two versions of a product. In such '
        'a test, the 4000 users who saw the new screen form the sample, while the population is '
        'everyone who will use the system in the future. When the sample is drawn at random, any number computed from it '
        '(a mean, a proportion) is itself a random variable, since a different sample would have produced a different '
        'value. How much it varies determines how far we can trust the result, and estimation and hypothesis testing are '
        'the tools that measure this variation. The same tools turn up in machine learning: the test-set accuracy in '
        '<a href="Chapter_03_Machine_Learning.html">Machine Learning</a> is also a number computed from a sample.',
    ],
    cekirdek=[
        dict(baslik='Conditional probability and Bayes\' rule', govde=[
            'Learning something new about an event changes its probability. <em>Conditional probability</em> is the '
            'probability of event A given that event B has occurred. Bayes\' rule reverses the direction: from the '
            'probability of the evidence given a hypothesis, it gives the probability of the hypothesis given the evidence.',
            ('tanim', 'Conditional probability and Bayes\' rule', '<p><span class="m">P(A | B) = P(A ∩ B) / P(B)</span> '
             '(provided <span class="m">P(B) &gt; 0</span>), where <span class="m">A ∩ B</span> means that both events '
             'occur. Bayes\' rule states that '
             '<span class="m">P(H | E) = P(E | H) · P(H) / P(E)</span>, where '
             '<span class="m">P(H)</span> is the prior, <span class="m">P(E | H)</span> the likelihood and '
             '<span class="m">P(H | E)</span> the posterior. The denominator comes from the law of total probability: '
             '<span class="m">P(E) = P(E | H) P(H) + P(E | H<sup>c</sup>) P(H<sup>c</sup>)</span>, where <span class="m">H<sup>c</sup></span> means that '
             'the hypothesis is false.</p>'),
            ('ornek', 'What does a positive test tell us?', '<p>Suppose a disease affects <span class="m">1%</span> of the '
             'population (the base rate). The test is positive for <span class="m">90%</span> of people who have the disease '
             '(sensitivity 0.90) and negative for <span class="m">95%</span> of those who do not (specificity 0.95, so the '
             'false alarm rate is 0.05). What is the probability that someone who tests positive is actually sick? The '
             'easiest approach is to imagine 10,000 people (natural frequencies).</p>'
             '<ol class="nt-steps">'
             '<li><strong>The sick.</strong> 1% of 10,000 people are sick, so there are 100 sick and 9,900 healthy people.</li>'
             '<li><strong>True positives.</strong> 90% of the 100 sick people test positive, which is <span class="m">90</span> people.</li>'
             '<li><strong>False alarms.</strong> 5% of the 9,900 healthy people test positive, which is '
             '<span class="m">495</span> people.</li>'
             '<li><strong>All positives.</strong> <span class="m">90 + 495 = 585</span> people.</li>'
             '<li><strong>Posterior.</strong> <span class="m">P(sick | positive) = 90 / 585 ≈ 0.154</span>.</li>'
             '</ol>'
             '<p>The formula gives the same answer: <span class="m">0.90 · 0.01 / (0.90 · 0.01 + 0.05 · 0.99) = '
             '0.009 / 0.0585 ≈ 0.154</span>. So even with a "very reliable" test, someone who tests positive has only about '
             'a 15% chance of being sick, because the disease is rare and healthy people vastly outnumber sick ones. '
             '(The values are illustrative.)</p>'
             '<p>Now suppose the same person takes the test again and is positive a second time (treating the two tests as '
             'independent). The prior is now 0.154. The calculation is shorter with <em>odds</em>, a probability divided '
             'by its complement: '
             '<span class="m">0.154 / 0.846 ≈ 0.182</span>. Each positive result multiplies the odds by '
             '<span class="m">0.90 / 0.05 = 18</span>, giving <span class="m">0.182 · 18 ≈ 3.27</span>, '
             'so the probability becomes <span class="m">3.27 / 4.27 ≈ 0.77</span>. After a second positive result, the '
             'probability of being sick rises to about 77%.</p>'),
            'This calculation is not just for physicians. A naive Bayes spam filter does exactly the same thing: when the '
            'word "discount" appears in a message, it updates the probability that the message is spam using the prior odds '
            'and how often the word occurs in each of the two classes. Updating probabilities as evidence accumulates is '
            'the essence of Bayesian inference.',
            ('hata', '<p>Reading "the test is 95% accurate" as "a person who tests positive is sick with 95% '
             'probability". The first statement concerns <span class="m">P(positive | sick)</span>, the second '
             '<span class="m">P(sick | positive)</span>. What separates them is the base rate, which accounts for the gap '
             'between 0.90 and 0.154 in the example above. Reasoning that ignores the base rate is known as the '
             '<em>base rate fallacy</em>.</p>'),
        ]),
        dict(baslik='Expectation, variance and the central limit theorem', govde=[
            'A random experiment with numerical outcomes is described by a <em>random variable</em>. The center of its '
            'distribution is measured by the <em>expected value</em> and its spread by the <em>variance</em>. The square '
            'root of the variance, the <em>standard deviation</em>, is in the same units as the variable itself.',
            ('tanim', 'Expected value and variance', '<p>For a discrete <span class="m">X</span>, '
             '<span class="m">E[X] = Σ x · P(X = x)</span> and '
             '<span class="m">Var(X) = E[(X − E[X])<sup>2</sup>] = E[X<sup>2</sup>] − (E[X])<sup>2</sup></span>. '
             'Under a linear transformation, <span class="m">E[aX + b] = a E[X] + b</span> and '
             '<span class="m">Var(aX + b) = a<sup>2</sup> Var(X)</span>.</p>'),
            ('ornek', 'The mean of a fair die and the spread of the average', '<p>Let <span class="m">X</span> be the '
             'number showing on the top face of a fair die.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Expected value.</strong> <span class="m">E[X] = (1 + 2 + 3 + 4 + 5 + 6) / 6 = 3.5</span>.</li>'
             '<li><strong>Second moment.</strong> <span class="m">E[X<sup>2</sup>] = (1 + 4 + 9 + 16 + 25 + 36) / 6 '
             '= 91/6 ≈ 15.167</span>.</li>'
             '<li><strong>Variance.</strong> <span class="m">Var(X) = 91/6 − 3.5<sup>2</sup> = 35/12 ≈ 2.917</span>, so the '
             'standard deviation is <span class="m">σ ≈ 1.708</span>.</li>'
             '<li><strong>Linear transformation.</strong> For <span class="m">Y = 2X + 1</span>, '
             '<span class="m">E[Y] = 2 · 3.5 + 1 = 8</span> and <span class="m">Var(Y) = 4 · 35/12 ≈ 11.67</span>.</li>'
             '<li><strong>Average of 36 rolls.</strong> The mean <span class="m">X̄</span> of '
             '<span class="m">n</span> independent observations has <span class="m">E[X̄] = 3.5</span> and '
             '<span class="m">Var(X̄) = σ<sup>2</sup>/n</span>, so its standard deviation (the standard error) is '
             '<span class="m">σ/√n = 1.708 / 6 ≈ 0.285</span>.</li>'
             '<li><strong>Central limit theorem.</strong> <span class="m">X̄</span> is approximately normal, that is, '
             'bell-shaped. The z value says how many standard deviations a result lies from the center. To find the '
             'probability that the average exceeds 4, we compute <span class="m">z = (4 − 3.5) / 0.285 ≈ 1.76</span>, and the '
             'normal distribution gives <span class="m">P(X̄ &gt; 4) ≈ 0.039</span>.</li></ol>'
             '<p>A single roll can land as far as 2.5 from 3.5, but the average of 36 rolls stays within a narrow band '
             'around 3.5: fewer than 4% of such averages exceed 4.</p>'),
            ('h3', 'Why is the normal distribution everywhere?'),
            'The <em>central limit theorem</em> states that the average of independent, identically distributed '
            'observations with finite variance approaches a normal distribution as <span class="m">n</span> grows, even when the individual '
            'observations are not normal. A single die is uniform and looks nothing like a bell curve, yet its averages do. '
            'In practice, the theorem lets us build confidence intervals and tests for means without knowing the '
            'distribution of the underlying process. The <em>law of large numbers</em> states that '
            '<span class="m">X̄</span> approaches the expected value as <span class="m">n</span> grows, which justifies '
            'using the sample mean as an estimate.',
            ('hata', '<p>Confusing the standard deviation with the standard error. The standard deviation (1.708) describes '
             'the spread of a single observation, while the standard error (0.285) describes the spread of the '
             '<em>mean</em> and shrinks with <span class="m">√n</span>. Halving the margin of error takes four times as many '
             'observations.</p>'),
        ]),
        dict(baslik='Estimation, confidence intervals and hypothesis testing', govde=[
            'When we sample from a distribution with an unknown parameter, the first step is to <em>estimate</em> it (a '
            'point estimate). If <span class="m">k</span> of <span class="m">n</span> users click, the <em>maximum '
            'likelihood</em> estimate of the click probability <span class="m">p</span>, the value that makes the observed '
            'data most likely, is the observed proportion <span class="m">p̂ = k / n</span> (read "p hat"). The second step '
            'is to quantify the uncertainty of that estimate. The standard error of a proportion is '
            '<span class="m">√(p̂(1 − p̂)/n)</span>, and an approximate 95% confidence interval is '
            '<span class="m">p̂ ± 1.96 · SE</span>, where SE is the standard error. The factor 1.96 comes from the normal '
            'distribution, in which 95% of values lie within 1.96 standard deviations of the center. If the sampling were '
            'repeated many times, about 95% of the intervals built this way would contain the true '
            '<span class="m">p</span>. The third step is a <em>hypothesis test</em>: we assume a null hypothesis of "no '
            'difference" and ask how well the observed result fits it. The measure of fit is the p-value, defined after '
            'the example; if it is small, usually below 0.05 (the 5% significance level), the null hypothesis is rejected.',
            ('ornek', 'A/B test: is the new model really better?', '<p>We want to know whether a new recommendation model '
             'increases clicks, so users are randomly split into two groups. The old model (A) gets 200 clicks from 2000 '
             'users and the new model (B) gets 250 clicks from 2000 users (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Estimates.</strong> <span class="m">p̂<sub>A</sub> = 200/2000 = 0.100</span> and '
             '<span class="m">p̂<sub>B</sub> = 250/2000 = 0.125</span>, a difference of <span class="m">0.025</span>.</li>'
             '<li><strong>Standard error of the difference.</strong> '
             '<span class="m">√(0.1·0.9/2000 + 0.125·0.875/2000) = √(9.97·10<sup>−5</sup>) ≈ 0.00998</span>.</li>'
             '<li><strong>95% confidence interval.</strong> '
             '<span class="m">0.025 ± 1.96 · 0.00998</span> → roughly <span class="m">[0.0054, 0.0446]</span>, an '
             'interval that does not contain 0.</li>'
             '<li><strong>Test.</strong> The null hypothesis is <span class="m">H<sub>0</sub>: p<sub>A</sub> = p<sub>B</sub></span>. '
             'The pooled proportion is <span class="m">450/4000 = 0.1125</span>, and the standard error is '
             '<span class="m">√(0.1125 · 0.8875 · (1/2000 + 1/2000)) ≈ 0.00999</span>.</li>'
             '<li><strong>z statistic.</strong> <span class="m">z = 0.025 / 0.00999 ≈ 2.50</span>.</li>'
             '<li><strong>p-value.</strong> For a two-sided test, <span class="m">p = 2 · P(Z &gt; 2.50) ≈ 0.012</span>.</li></ol>'
             '<p>Since p = 0.012 &lt; 0.05, we reject the null hypothesis at the 5% level: if the two models were equally '
             'good, a difference this large would arise by chance only about 1.2% of the time. The confidence interval tells '
             'us more. The true difference could lie anywhere between 0.5 and 4.5 percentage points, so the improvement may '
             'be real but small, and any decision should also weigh whether an effect of that size justifies its cost.</p>'),
            ('tanim', 'p-value', '<p>The probability, assuming the null hypothesis is true, of a result at least as extreme '
             'as the one observed. A small p-value means the data would be surprising under the null hypothesis; it is '
             '<em>not</em> the probability that the null hypothesis is true.</p>'),
            ('hata', '<p>Saying "p = 0.012, so there is a 98.8% probability that the new model is better". A p-value is not '
             'the probability of a hypothesis; that requires Bayesian inference and a prior. Running hundreds of comparisons '
             'on the same data and reporting only those with p &lt; 0.05 (p-hacking, multiple testing) also manufactures '
             'false findings: if none of 20 independent tests involves a real effect, the probability that at least one '
             'comes out "significant" is <span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>.</p>'),
        ]),
    ],
    ozet=[
        'Probability reasons from a process to its outcomes, statistics from outcomes back to the process; estimation and '
        'testing take into account that any number computed from a sample varies at random.',
        'Bayes\' rule obtains <span class="m">P(sick | positive)</span> from <span class="m">P(positive | sick)</span>. For '
        'a rare disease, most positive tests may be false alarms, because the base rate drives the result.',
        'The expected value measures the center and the variance the spread. The standard error of the mean of '
        '<span class="m">n</span> observations is <span class="m">σ/√n</span>, and by the central limit theorem the mean '
        'is approximately normal.',
        'A point estimate gives a single number; a confidence interval expresses its uncertainty, and a hypothesis test '
        'tells us whether a difference could be due to chance.',
        'The p-value is not the probability of the null hypothesis, and multiple testing and p-hacking manufacture false '
        'findings. This course is the foundation for machine learning, data science and probabilistic graphical models.',
    ],
    sorular=[
        ('A disease has a base rate of 2%, and the test has a sensitivity of 0.80 and a specificity of 0.90. What is the '
         'probability that someone who tests positive is sick?',
         'Out of 10,000 people, 200 are sick and 9,800 healthy. There are <span class="m">200 · 0.80 = 160</span> true '
         'positives and <span class="m">9,800 · 0.10 = 980</span> false alarms, so '
         '<span class="m">P = 160 / (160 + 980) = 160/1140 ≈ 0.140</span>. Despite the high sensitivity, only about 14% of '
         'those who test positive are sick.'),
        ('Let <span class="m">S</span> be the sum of two fair dice. What are <span class="m">E[S]</span> and '
         '<span class="m">Var(S)</span>? Use the fact that the variance of a single die is 35/12.',
         'Expectations add: <span class="m">E[S] = 3.5 + 3.5 = 7</span>. Because the dice are independent, their '
         'variances add as well: <span class="m">Var(S) = 35/12 + 35/12 = 35/6 ≈ 5.83</span>.'),
        ('Given the five measurements 4, 6, 5, 7, 8, compute the mean, the sample standard deviation (with denominator '
         '<span class="m">n − 1</span>) and the standard error of the mean.',
         'The mean is <span class="m">30/5 = 6</span>. The squared deviations are 4, 0, 1, 1, 4, which sum to 10, so the '
         'sample variance is <span class="m">10/4 = 2.5</span> and the standard deviation <span class="m">≈ 1.58</span>. The '
         'standard error is <span class="m">1.58/√5 ≈ 0.71</span>.'),
        ('A coin comes up heads 60 times in 100 tosses. Find a 95% confidence interval for the probability of heads and '
         'the z statistic for <span class="m">H<sub>0</sub>: p = 0.5</span>. Is the coin biased?',
         'For the interval, <span class="m">SE = √(0.6 · 0.4 / 100) ≈ 0.049</span> and '
         '<span class="m">0.6 ± 1.96 · 0.049</span> → roughly <span class="m">[0.504, 0.696]</span>. For the test, the '
         'standard error under the null hypothesis is <span class="m">√(0.5 · 0.5 / 100) = 0.05</span>, so '
         '<span class="m">z = (0.6 − 0.5) / 0.05 = 2</span>, with a two-sided <span class="m">p ≈ 0.046</span>. The evidence is '
         'borderline. The null is rejected at the 5% level, but p is very close to 0.05 and the lower end of the '
         'interval is very close to 0.5. One experiment is not enough to declare the coin biased; it should be '
         'repeated.'),
        ('A paper reports "p = 0.03" and claims that "the result is true with 97% probability". Why is this wrong?',
         'The p-value is the probability of data at least this extreme if the null hypothesis is true, not the probability '
         'that the hypothesis is true. The probability of a hypothesis also requires a prior (Bayes\' rule), and for a '
         'hypothesis with a low prior, even p = 0.03 often does not make it likely to be true.'),
        ('A researcher tests 20 different features against an outcome in the same data set, using the 0.05 level for each '
         'test, although in reality none of the features has any effect. How many "significant" results should be '
         'expected, and what is the probability of getting at least one? What should be done?',
         'The expected number is <span class="m">20 · 0.05 = 1</span>, and, treating the tests as independent, the probability of at least one is '
         '<span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>. The number of tests should be declared in advance and a '
         'correction applied (for example Bonferroni, with a per-test threshold of <span class="m">0.05/20 = 0.0025</span>), '
         'and any finding should be confirmed on separate data.'),
    ],
    ileri=[
        'L. Wasserman, <em>All of Statistics</em> (2004): a short, dense account of probability and inference whose '
        'chapters on estimation and hypothesis testing go deeper into the second half of these notes.',
        'M. DeGroot and M. Schervish, <em>Probability and Statistics</em> (4th ed., 2012): a textbook covering the topics '
        'of these notes with many worked examples.',
        'J. Blitzstein and J. Hwang, <em>Introduction to Probability</em> (2nd ed., 2019): presents ideas such as Bayes\' '
        'rule and conditional probability through intuitive examples, with plenty of exercises.',
    ],
)
