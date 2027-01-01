# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 26 lecture notes, Data Science: tidy and missing data, exploratory analysis and visualization, A/B testing and inference, with worked examples.',
    lead=('A retail chain wants to know whether the new checkout screen in its mobile app increases sales. It has a table '
          'of users in which some cells are empty, some values are impossible, and the figures for the two screens are '
          'close together. Data science is the course that takes a question like this from raw data to a decision: '
          'putting the data in order, dealing with what is missing, looking at it until you know it, and then testing '
          'honestly whether a difference could be due to chance. These notes introduce the course and work through its three '
          'core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Question and process', 'Turn a business question into one that a decision and a metric can settle, and list '
                                 'the steps of the data science process.'),
        ('Tidy and missing data', 'Reshape a table into tidy form, distinguish the kinds of missing values, and compute how '
                                  'simple imputation changes the result.'),
        ('Exploratory analysis', 'Apply the five-number summary and the interquartile-range rule by hand, and use '
                                 'Anscombe\'s quartet to explain why we must look at plots.'),
        ('Inference', 'Compute and interpret the z statistic, the p-value and the confidence interval for a difference of two '
                      'proportions in an A/B test.'),
        ('Where the course fits', 'Explain how data science relates to machine learning, data mining, statistics and big '
                                'data systems.'),
    ],
    giris=[
        'Data science work starts from a question, not from data. "Did the new checkout screen increase sales?" '
        'is a business question. To make it answerable with data we have to name the metric (checkout completion rate), '
        'the comparison (old screen versus new screen) and the decision (should the new screen be rolled out to everyone?). '
        'The vaguer the question, the more likely it is that even the best model answers the wrong thing.',
        'Once the question is sharp, the process follows a familiar order: get the data, clean it, explore it, model or '
        'test it, and communicate the result. In practice the first three steps take most of the time, because real '
        'data is incomplete, inconsistent and usually collected for some other purpose. So the course teaches less '
        'about building models than about knowing <em>what the data says and what it cannot say</em>.',
        ('h3', 'What sets the course apart'),
        'Data science stands one step back from <a href="Chapter_03_Machine_Learning.html">machine learning</a>, whose '
        'aim is the best possible predictive performance, and from <a href="Chapter_25_Data_Mining.html">data mining</a>, which '
        'searches large data sets for patterns. What matters here is not the model itself but the decision it supports. That is why '
        'the course asks "could this difference be chance?", "whom does this data represent?" and "is this chart telling '
        'the truth?" more often than it asks about the details of an algorithm.',
    ],
    cekirdek=[
        dict(baslik='Tidy data and missing values', govde=[
            'Before any analysis, the table must have the right shape. In <strong>tidy data</strong> each variable is a '
            'column, each observation is a row, and each type of measurement has its own table. A "wide" table that gives '
            'every month of sales its own column works badly with most tools; the "long" form, in which the month is also a column, '
            'makes both grouping and plotting easy.',
            ('tablo', ['Wide (untidy)', 'Long (tidy)'],
             [['Store | Jan | Feb<br>A | 10 | 12<br>B | 8 | 9',
               'Store | Month | Sales<br>A | Jan | 10<br>A | Feb | 12<br>B | Jan | 8<br>B | Feb | 9']]),
            'Once the table is tidy, the first problem is usually missing values, and why a value is missing determines what '
            'can be done about it. Three cases are distinguished. If values are missing purely at random (<em>missing completely at random</em>, '
            'MCAR; say a sensor occasionally switches off), dropping the incomplete rows does not bias the result; it only '
            'shrinks the data. If the missingness depends on some other observed variable (<em>missing at random</em>, MAR), '
            'you need methods that take that variable into account. If it depends on the missing value itself (<em>missing not '
            'at random</em>, MNAR; high earners leave the income question blank), the information is simply not in the data, '
            'and simple methods give wrong answers.',
            ('ornek', 'Missing answers to an income question', '<p>A group of 8 households is asked for their monthly income '
             '(in thousand TL; the values are illustrative). Six of them answer: <span class="m">20, 22, 25, 28, 30, 35</span>. The other two leave '
             'it blank; their true incomes, found out later, are <span class="m">60</span> and <span class="m">90</span> '
             '(it was the high earners who did not answer).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Complete-case analysis.</strong> Dropping the incomplete rows gives a mean of '
             '<span class="m">160/6 ≈ 26.7</span> and a standard deviation of <span class="m">≈ 5.5</span> (the sample '
             'standard deviation, which divides the sum of squared deviations by n − 1).</li>'
             '<li><strong>The truth.</strong> Across all eight households the mean is <span class="m">310/8 = 38.75</span>, the median '
             '<span class="m">29</span> and the standard deviation <span class="m">≈ 24.2</span>. The complete-case mean '
             'was about 12 thousand TL too low.</li>'
             '<li><strong>Mean imputation.</strong> Filling both gaps with <span class="m">26.7</span> leaves the mean at '
             '<span class="m">26.7</span> (so the bias remains) and lowers the standard deviation to '
             '<span class="m">≈ 4.6</span>: the data now looks less variable than it really is.</li>'
             '<li><strong>Conclusion.</strong> Because the data are MNAR, neither dropping rows nor mean imputation fixes '
             'the problem; it has to be tackled when the data are collected.</li></ol>'),
            'The general rule for missing values is to ask first why they are missing, then choose a method, and then show how '
            'much that choice changes the result. Median imputation, group-wise imputation and multiple imputation (filling the gaps several times with a model and '
            'pooling the results) are all available, '
            'but none of them can bring back information that is not in the data.',
            ('hata', '<p>"Cleaning" missing values by quietly deleting them or filling them in with the mean, and then '
             'computing a standard deviation or a confidence interval as if every value were a real observation. Imputed '
             'values are not observations; they make the sample look larger and less variable than it really is.</p>'),
        ]),
        dict(baslik='Exploratory analysis and visualization', govde=[
            'Exploratory data analysis means getting to know the data through summary numbers and plots before any model or '
            'test is fitted. Tukey\'s principle is to look first and model afterwards. The first tool is the <strong>five-number '
            'summary</strong>: the minimum, the first quartile <span class="m">Q<sub>1</sub></span>, the median, the third '
            'quartile <span class="m">Q<sub>3</sub></span> and the maximum. The mean and standard deviation are pulled around a lot '
            'by extreme values; the median and the quartiles hardly move.',
            ('tanim', 'The interquartile-range rule', '<p>The interquartile range is '
             '<span class="m">IQR = Q<sub>3</sub> − Q<sub>1</sub></span>. In a box plot, values below '
             '<span class="m">Q<sub>1</sub> − 1.5·IQR</span> or above <span class="m">Q<sub>3</sub> + 1.5·IQR</span> are '
             'flagged as candidate outliers. A candidate is not deleted unless it is shown to be an error.</p>'),
            ('ornek', 'The effect of a single outlier', '<p>The basket totals of nine customers (in TL; the values are illustrative) are '
             '<span class="m">12, 14, 15, 15, 16, 18, 19, 21, 95</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Median.</strong> With nine sorted values, the median is the fifth one: <span class="m">16</span>.</li>'
             '<li><strong>Quartiles.</strong> The median of the lower half (12, 14, 15, 15) gives '
             '<span class="m">Q<sub>1</sub> = 14.5</span>, and the median of the upper half (18, 19, 21, 95) gives '
             '<span class="m">Q<sub>3</sub> = 20</span>, so <span class="m">IQR = 5.5</span>. (Software may use a '
             'slightly different quartile rule; the result changes little.)</li>'
             '<li><strong>Fences.</strong> The fences are <span class="m">14.5 − 8.25 = 6.25</span> and '
             '<span class="m">20 + 8.25 = 28.25</span>. At 95, the last value lies far outside them and is a candidate outlier.</li>'
             '<li><strong>Mean.</strong> The mean is <span class="m">225/9 = 25</span>; without 95 it falls to '
             '<span class="m">130/8 = 16.25</span>, while the median only moves from 16 to 15.5. One value shifted the mean by '
             '8.75 TL but the median by just 0.5 TL.</li></ol>'
             '<p>The 95 TL basket might be a data entry error, or it might belong to the most valuable customer. That decision comes '
             'from knowing the data, not from the arithmetic.</p>'),
            'Summary numbers are not enough on their own, because very different data can produce the same numbers. The classic demonstration is '
            'the quartet F. Anscombe published in 1973: four small data sets (11 points each) whose summary '
            'statistics are almost identical. In the table, the variance is the square of the standard deviation, and the '
            'correlation coefficient r runs from −1 to 1 and measures how closely two variables follow a straight line.',
            ('tablo', ['Set', 'Mean of x', 'Mean of y', 'Variance of y', 'Correlation r', 'Line', 'In a plot'],
             [['I', '9.0', '7.50', '4.13', '0.816', 'y = 3.0 + 0.5x', 'scattered but linear'],
              ['II', '9.0', '7.50', '4.13', '0.816', 'y = 3.0 + 0.5x', 'a perfect curve'],
              ['III', '9.0', '7.50', '4.12', '0.816', 'y = 3.0 + 0.5x', 'on a line, with one outlier'],
              ['IV', '9.0', '7.50', '4.12', '0.817', 'y = 3.0 + 0.5x', 'x is always 8, one point at 19']]),
            'All four share the same line, the same r and the same means, yet a linear model makes sense only for the first. In the '
            'second the line has the wrong shape, in the third removing a single point changes the line, and in the fourth one '
            'point alone determines the slope. This is why a plot is part of the analysis and not decoration.',
            ('h3', 'Choosing the right chart'),
            'The right chart depends on the question. A histogram or box plot shows the distribution of one variable, a scatter '
            'plot the relationship between two numeric variables, a line chart change over time, and a bar chart '
            'a comparison between categories. The axis of a bar chart must start at zero, since a truncated axis makes a small difference '
            'look large.',
            ('hata', '<p>Checking only the correlation coefficient and the mean and then claiming "I examined the data". The four '
             'sets above have the same summaries, and none of those summaries reveals that the second set is a curve or that the fourth '
             'hangs on a single point.</p>'),
        ]),
        dict(baslik='A/B testing and inference', govde=[
            'The most reliable way to compare two options is a randomized experiment. In an <strong>A/B test</strong>, users '
            'are split at random into two groups: one sees the old screen (A), the other the new one (B), and the same '
            'metric is measured in both. Random assignment balances out the other differences between the groups on average, so if '
            'there is a real difference, it comes from the option itself; merely observing that "people who see the new screen buy more" '
            'does not allow that conclusion. One question remains: could the observed difference be chance? A <em>hypothesis test</em> '
            'answers it. The probability theory and sampling distributions behind it belong to '
            '<a href="Chapter_32_Probability_and_Statistics.html">Probability and Statistics</a>; here we simply use them.',
            ('tanim', 'The z test for two proportions', '<p>In each group, <span class="m">x</span> of <span class="m">n</span> users complete a purchase, '
             'so the observed conversion rate is <span class="m">p̂ = x/n</span>. The null hypothesis is that both screens have the same '
             'true conversion rate. '
             'The pooled rate is <span class="m">p = (x<sub>A</sub> + x<sub>B</sub>)/(n<sub>A</sub> + n<sub>B</sub>)</span>, the '
             'standard error is <span class="m">SE = √(p(1 − p)(1/n<sub>A</sub> + 1/n<sub>B</sub>))</span>, and '
             '<span class="m">z = (p̂<sub>B</sub> − p̂<sub>A</sub>) / SE</span>. The standard error measures how much the '
             'difference varies from sample to sample. The two-sided p-value is the probability of a difference at least this extreme '
             'when the null hypothesis is true: the area of the two tails of the standard normal distribution beyond '
             '<span class="m">|z|</span>, read from a table or computed by software. If p is below a threshold chosen in advance '
             '(usually 0.05), the difference is called <em>significant</em>. A <strong>95% confidence interval</strong> has the form '
             '"difference ± 1.96·SE"; if the experiment were repeated many times, about 95% of the intervals built this way '
             'would contain the true difference.</p>'),
            ('ornek', 'The same difference with two sample sizes', '<p>The new screen appears to convert better than the old one '
             '(the values are illustrative). In the first run each screen is shown to 200 users; 20 complete a purchase with A and 32 with '
             'B.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Rates.</strong> <span class="m">p̂<sub>A</sub> = 20/200 = 0.10</span> and '
             '<span class="m">p̂<sub>B</sub> = 32/200 = 0.16</span>, a difference of <span class="m">0.06</span>.</li>'
             '<li><strong>Pooled rate.</strong> <span class="m">p = 52/400 = 0.13</span>.</li>'
             '<li><strong>Standard error.</strong> <span class="m">SE = √(0.13·0.87·(2/200)) ≈ 0.0336</span>.</li>'
             '<li><strong>z and p.</strong> <span class="m">z = 0.06/0.0336 ≈ 1.78</span>, giving a two-sided '
             '<span class="m">p ≈ 0.074</span>. This is not significant at the 5% level.</li>'
             '<li><strong>Confidence interval.</strong> The 95% interval for the difference is '
             '<span class="m">0.06 ± 1.96·0.0335</span> (here the standard error uses each group\'s own rate) '
             '≈ <span class="m">(−0.006, 0.126)</span>. The true difference could lie anywhere from −0.6 to +12.6 points, '
             'and zero is included.</li></ol>'
             '<p>Suppose the same rates had been observed with 1000 users per group (100 and 160 conversions). Then '
             '<span class="m">SE ≈ 0.0150</span>, <span class="m">z ≈ 3.99</span>, '
             '<span class="m">p ≈ 0.00007</span>, and the 95% interval is roughly <span class="m">(0.031, 0.089)</span>. The '
             'effect size has not changed, but the evidence is much stronger: the larger the sample, the less the same difference '
             'looks like chance.</p>'),
            'The first result does not say "the new screen is worse" or "there is no difference"; it only says that this data '
            'does not support a firm claim. The confidence interval tells us more than the p-value, because it also shows '
            'how large the effect might be. A decision has to weigh that size against the cost of the change: even '
            'a small but certain improvement may not justify the cost of replacing the screen.',
            ('hata', '<p>Rerunning the test every day and stopping the first time p &lt; 0.05. This kind of "peeking" pushes the '
             'false-positive rate far above 5%. The sample size and the stopping point must be fixed before the experiment starts. Likewise, if '
             'enough metrics and subgroups are tried on the same data (p-hacking), something is almost bound to turn out '
             '"significant".</p>'),
        ]),
    ],
    ozet=[
        'Data science begins with a question and ends with a decision; in between come getting the data, cleaning, exploring, '
        'modeling or testing, and communicating the result.',
        'In tidy data each row is an observation and each column a variable. Why a value is missing (MCAR, MAR, '
        'MNAR) determines the method; under MNAR, neither deletion nor mean imputation removes the bias.',
        'Exploratory analysis relies on the five-number summary and on plots. The median and the interquartile range are robust to '
        'outliers; the mean is not.',
        'Anscombe\'s quartet shows that data with identical summary statistics can look completely different when plotted, so every '
        'analysis should start with a chart.',
        'An A/B test is a randomized experiment, and the z test, p-value and confidence interval tell us whether a difference could '
        'be chance. The same difference can be insignificant in a small sample and significant in a large one, and a small '
        'p-value does not mean the effect is important.',
    ],
    sorular=[
        ('A company wants to "increase customer satisfaction". Turn this into a question that data can answer: what could the '
         'metric, the comparison and the decision be?',
         'One possible version: the metric is the mean score on a 1-5 survey taken after service; the comparison is a new '
         'call-center script against the old one, with customers assigned at random; and the decision is to use the new script '
         'for all calls if the mean score rises significantly and by a large enough amount. The point is to name the metric, the comparison '
         'group and the decision explicitly.'),
        ('The data are <span class="m">4, 6, 7, 9, 10, 12, 40</span>. Find Q<sub>1</sub>, Q<sub>3</sub>, the IQR and the outlier '
         'fences. Is 40 an outlier? How does the mean change when 40 is removed?',
         'The median is 9. The lower half (4, 6, 7) gives Q<sub>1</sub> = 6 and the upper half (10, 12, 40) gives Q<sub>3</sub> = 12, so IQR = 6. '
         'The fences are <span class="m">6 − 9 = −3</span> and <span class="m">12 + 9 = 21</span>. Since 40 &gt; 21, it is a '
         'candidate outlier. The mean is <span class="m">88/7 ≈ 12.57</span>; without 40 it drops to '
         '<span class="m">48/6 = 8</span>.'),
        ('In a 10-person survey, four income answers are missing and the six people who answered have a mean income of 30. How does '
         'filling in the missing incomes with 30 affect the mean and the standard deviation?',
         'The mean stays at 30, because the filled-in values equal the mean (<span class="m">(6·30 + 4·30)/10 = 30</span>). The '
         'four filled-in values do not deviate from the mean at all, so the standard deviation shrinks. And if the missingness depends on '
         'income (MNAR), the mean itself may still be biased.'),
        ('On the old screen 40 of 400 users make a purchase; on the new screen 60 of 400 do. Compute the z statistic and the two-sided '
         'p-value for the difference.',
         'The rates are 0.10 and 0.15, a difference of 0.05, and <span class="m">p = 100/800 = 0.125</span>. Then '
         '<span class="m">SE = √(0.125·0.875·(2/400)) ≈ 0.02338</span> and <span class="m">z ≈ 2.14</span>, giving a two-sided '
         '<span class="m">p ≈ 0.032</span>. The difference is significant at the 5% level.'),
        ('For the same experiment, compute the 95% confidence interval for the difference and interpret it.',
         'Using each group\'s own rate, <span class="m">SE = √(0.10·0.90/400 + 0.15·0.85/400) ≈ 0.0233</span>. The interval '
         'is <span class="m">0.05 ± 1.96·0.0233</span> ≈ <span class="m">(0.004, 0.096)</span>. It excludes zero, so the '
         'difference is significant; but the lower end is 0.4 points and the upper end 9.6 points. The effect may be tiny, '
         'so the decision also depends on the cost of the change.'),
        ('An analyst runs tests on 20 different metrics and subgroups and finds p = 0.04 in one of them. Why is it a problem to '
         'report this as "the new screen works in this group"? If there is no real difference anywhere, what is the '
         'probability that at least one p &lt; 0.05 turns up?',
         'When there is no real difference, each test has a 0.05 probability of a false positive. Across 20 independent tests, '
         'the probability that at least one comes out significant is <span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>. A single '
         'p = 0.04 is therefore not enough evidence. The hypothesis and metric must be fixed before the experiment, or a correction '
         'for multiple testing must be applied.'),
    ],
    ileri=[
        'H. Wickham, M. Çetinkaya-Rundel and G. Grolemund, <em>R for Data Science</em> (2nd ed., 2023): presents tidy data, '
        'transformation and visualization as a single end-to-end workflow.',
        'W. McKinney, <em>Python for Data Analysis</em> (3rd ed., 2022): shows in code how to read, clean and group data with '
        'pandas.',
        'J. W. Tukey, <em>Exploratory Data Analysis</em> (1977): the origin of the five-number summary and the box plot, and '
        'the classic case for looking at the data first.',
    ],
)
