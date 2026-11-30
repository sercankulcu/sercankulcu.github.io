# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 26 lecture notes: the question and core concepts of Data Science; '
             'tidy and missing data, exploratory analysis and visualization, A/B testing and inference; worked examples, '
             'overlaps and differences with neighboring courses.'),
    lead=('A retail chain wants to know whether the new checkout screen in its mobile app increases sales. It has a table '
          'of users in which some cells are empty, some values are impossible, and the numbers for the two screens are '
          'close to each other. Data science is the course about carrying a question like this from data to a decision: '
          'putting the data in order, coping with what is missing, looking at it to get to know it, and then honestly '
          'testing whether a difference could be chance. These notes introduce the course and work through its three '
          'core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Question and process', 'Turn a business question into one that can be settled by a decision and a metric; list '
                                 'the steps of the data science process.'),
        ('Tidy and missing data', 'Reshape a table into tidy form; tell the kinds of missing values apart and compute how '
                                  'simple imputation changes the result.'),
        ('Exploratory analysis', 'Apply the five-number summary and the interquartile-range rule by hand; explain with '
                                 'Anscombe\'s quartet why we must look at plots.'),
        ('Inference', 'Compute and interpret the z statistic, p-value and confidence interval for a difference of two '
                      'proportions in an A/B test.'),
        ('Place of the course', 'State how data science relates to machine learning, data mining, statistics and big '
                                'data systems.'),
    ],
    giris=[
        'In data science the work starts from a question, not from data. "Did the new checkout screen increase sales?" '
        'is a business question; to make it answerable with data we have to name the metric (checkout completion rate), '
        'the comparison (old screen versus new screen) and the decision (should the new screen be released to everyone?). '
        'The more vague the question, the more likely even the best model is to answer the wrong thing.',
        'Once the question is sharp the process follows a familiar order: get the data, clean it, explore it, model or '
        'test, and communicate the result. In practice most of the time goes into the first three steps, because real '
        'data is incomplete, inconsistent and usually collected for another purpose. The course therefore teaches less '
        'about building models than about knowing <em>what the data says and what it cannot say</em>.',
        ('h3', 'What sets the course apart'),
        'Data science stands one step back from <a href="Chapter_03_Machine_Learning.html">machine learning</a>, which '
        'aims to maximize predictive performance, and from <a href="Chapter_25_Data_Mining.html">data mining</a>, which '
        'looks for patterns in large data: what matters is not the model itself but the decision it supports. That is why '
        'the course asks "could this difference be chance?", "whom does this data represent?" and "is this chart telling '
        'the truth?" more often than it asks about the details of an algorithm.',
    ],
    cekirdek=[
        dict(baslik='Tidy data and missing values', govde=[
            'Before any analysis the table must have the right shape. In <strong>tidy data</strong> every variable is a '
            'column, every observation is a row, and every type of measurement has its own table. A "wide" table that keeps '
            'each month of sales in its own column suits most tools badly; the "long" form, which makes the month a column '
            'too, makes both grouping and plotting easy.',
            ('tablo', ['Wide (untidy)', 'Long (tidy)'],
             [['Store | Jan | Feb<br>A | 10 | 12<br>B | 8 | 9',
               'Store | Month | Sales<br>A | Jan | 10<br>A | Feb | 12<br>B | Jan | 8<br>B | Feb | 9']]),
            'After tidiness, the first problem is missing values. Why a value is missing decides what can be done about '
            'it. Three cases are distinguished. If values are missing at random (<em>missing completely at random</em>, '
            'MCAR; say a sensor switches off now and then), dropping the rows with gaps does not bias the result, it only '
            'shrinks the data. If missingness depends on another observed variable (<em>missing at random</em>, MAR), '
            'methods that account for that variable are needed. If missingness depends on the value itself (<em>missing not '
            'at random</em>, MNAR; high earners leave the income question blank), the information is simply not in the data '
            'and simple methods give wrong answers.',
            ('ornek', 'Missing answers to an income question', '<p>8 households are asked for their monthly income '
             '(thousand TL, values are illustrative). Six answer: <span class="m">20, 22, 25, 28, 30, 35</span>. Two leave '
             'it blank; their true values, learned later, are <span class="m">60</span> and <span class="m">90</span> '
             '(the high earners did not answer).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Complete-case analysis.</strong> Drop the missing rows: mean '
             '<span class="m">160/6 ≈ 26.7</span>, standard deviation <span class="m">≈ 5.5</span>.</li>'
             '<li><strong>The truth.</strong> The mean of all eight is <span class="m">310/8 = 38.75</span>, the median '
             '<span class="m">29</span>, the standard deviation <span class="m">≈ 24.2</span>. The complete-case mean '
             'was about 12 thousand TL too low.</li>'
             '<li><strong>Mean imputation.</strong> Fill both gaps with <span class="m">26.7</span>. The mean stays '
             '<span class="m">26.7</span> (the bias remains) and the standard deviation drops to '
             '<span class="m">≈ 4.6</span>: the data looks less variable than it is.</li>'
             '<li><strong>Conclusion.</strong> Because the missingness is MNAR, neither dropping nor mean imputation fixes '
             'it; the problem has to be addressed at data collection.</li></ol>'),
            'The general rule for missing values is to ask first why they are missing, then choose a method, and show how '
            'much the choice changes the result. Median imputation, group-wise imputation and multiple imputation exist; '
            'none of them brings back information that is not in the data.',
            ('hata', '<p>"Cleaning" missing values by silently deleting them or filling them with the mean, and then '
             'computing the standard deviation or a confidence interval as if the data were real observations. Imputed '
             'values are not observations; the sample looks larger and less variable than it really is.</p>'),
        ]),
        dict(baslik='Exploratory analysis and visualization', govde=[
            'Exploratory data analysis means looking at the data with summary numbers and plots before moving to a model or '
            'a test. Tukey\'s principle: look first, then model. The first tool is the <strong>five-number '
            'summary</strong>: the minimum, the first quartile <span class="m">Q<sub>1</sub></span>, the median, the third '
            'quartile <span class="m">Q<sub>3</sub></span> and the maximum. The mean and standard deviation are strongly '
            'affected by extreme values; the median and the quartiles are not.',
            ('tanim', 'The interquartile-range rule', '<p>The interquartile range is '
             '<span class="m">IQR = Q<sub>3</sub> − Q<sub>1</sub></span>. In a box plot, values below '
             '<span class="m">Q<sub>1</sub> − 1.5·IQR</span> or above <span class="m">Q<sub>3</sub> + 1.5·IQR</span> are '
             'flagged as candidate outliers. A candidate is not deleted until it is shown to be an error.</p>'),
            ('ornek', 'The effect of one outlier', '<p>Basket totals of nine customers (TL, values are illustrative): '
             '<span class="m">12, 14, 15, 15, 16, 18, 19, 21, 95</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Median.</strong> Of nine sorted values the median is the fifth: <span class="m">16</span>.</li>'
             '<li><strong>Quartiles.</strong> The median of the lower half (12, 14, 15, 15) is '
             '<span class="m">Q<sub>1</sub> = 14.5</span>; the median of the upper half (18, 19, 21, 95) is '
             '<span class="m">Q<sub>3</sub> = 20</span>. <span class="m">IQR = 5.5</span>.</li>'
             '<li><strong>Fences.</strong> <span class="m">14.5 − 8.25 = 6.25</span> and '
             '<span class="m">20 + 8.25 = 28.25</span>. 95 lies far outside: a candidate outlier.</li>'
             '<li><strong>Mean.</strong> <span class="m">225/9 = 25</span>; without 95 it is '
             '<span class="m">130/8 = 16.25</span>. The median moves from 16 to 15.5. One value shifted the mean by '
             '8.75 TL and the median by 0.5 TL.</li></ol>'
             '<p>The 95 TL basket may be a data entry error, or it may be the most valuable customer. The decision comes '
             'from knowing the data, not from the arithmetic.</p>'),
            'Summary numbers are not enough; very different data can produce the same numbers. The classic demonstration is '
            'the quartet F. Anscombe published in 1973: four small datasets (11 points each) with almost identical summary '
            'statistics.',
            ('tablo', ['Set', 'Mean of x', 'Mean of y', 'Variance of y', 'Correlation r', 'Line', 'In a plot'],
             [['I', '9.0', '7.50', '4.13', '0.816', 'y = 3.0 + 0.5x', 'scattered but linear'],
              ['II', '9.0', '7.50', '4.13', '0.816', 'y = 3.0 + 0.5x', 'a perfect curve'],
              ['III', '9.0', '7.50', '4.12', '0.816', 'y = 3.0 + 0.5x', 'on a line, with one outlier'],
              ['IV', '9.0', '7.50', '4.12', '0.817', 'y = 3.0 + 0.5x', 'x is always 8, one point at 19']]),
            'The same line, the same r, the same means; yet a linear model makes sense only for the first set. In the '
            'second the line has the wrong shape, in the third removing one point changes the line, and in the fourth a '
            'single point determines the slope. This is why a plot is part of the analysis, not decoration.',
            ('h3', 'Choosing the right chart'),
            'The choice depends on the question. Use a histogram or box plot for the distribution of one variable, a scatter '
            'plot for the relationship between two numeric variables, a line chart for change over time and a bar chart '
            'to compare categories. The axis of a bar chart must start at zero; a truncated axis makes a small difference '
            'look large.',
            ('hata', '<p>Looking only at the correlation coefficient and the mean and saying "I examined the data". The four '
             'sets above give the same summaries; none of them reveals that the second set is a curve or that the fourth '
             'hangs on a single point.</p>'),
        ]),
        dict(baslik='A/B testing and inference', govde=[
            'The most reliable way to compare two options is a randomized experiment. In an <strong>A/B test</strong> users '
            'are split at random into two groups; one sees the old screen (A), the other the new one (B), and the same '
            'metric is measured. Because random assignment evens out other differences between the groups on average, the '
            'measured difference comes from the option; the mere observation that "people who see the new screen buy more" '
            'cannot say that. One question remains: could the observed difference be chance? A <em>hypothesis test</em> '
            'answers it. The underlying probability and sampling distributions belong to '
            '<a href="Chapter_32_Probability_and_Statistics.html">Probability and Statistics</a>; here they are only used.',
            ('tanim', 'The z test for two proportions', '<p>Null hypothesis: both screens have the same conversion rate. '
             'Pooled rate <span class="m">p = (x<sub>A</sub> + x<sub>B</sub>)/(n<sub>A</sub> + n<sub>B</sub>)</span>; '
             'standard error <span class="m">SE = √(p(1 − p)(1/n<sub>A</sub> + 1/n<sub>B</sub>))</span>; '
             '<span class="m">z = (p̂<sub>B</sub> − p̂<sub>A</sub>) / SE</span>. The two-sided p-value is the probability of a '
             'value farther out than <span class="m">|z|</span> under the standard normal distribution.</p>'),
            ('ornek', 'The same difference, two sample sizes', '<p>The new screen seems to convert better than the old one '
             '(the values are illustrative). First each screen is shown to 200 users: 20 complete the purchase in A, 32 in '
             'B.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Rates.</strong> <span class="m">p̂<sub>A</sub> = 20/200 = 0.10</span>, '
             '<span class="m">p̂<sub>B</sub> = 32/200 = 0.16</span>; difference <span class="m">0.06</span>.</li>'
             '<li><strong>Pooled rate.</strong> <span class="m">p = 52/400 = 0.13</span>.</li>'
             '<li><strong>Standard error.</strong> <span class="m">SE = √(0.13·0.87·(2/200)) ≈ 0.0336</span>.</li>'
             '<li><strong>z and p.</strong> <span class="m">z = 0.06/0.0336 ≈ 1.78</span>; two-sided '
             '<span class="m">p ≈ 0.074</span>. Not significant at the 5% level.</li>'
             '<li><strong>Confidence interval.</strong> The 95% interval for the difference is '
             '<span class="m">0.06 ± 1.96·0.0335</span> (here the standard error is computed from each group\'s own rate) '
             '≈ <span class="m">(−0.006, 0.126)</span>: the difference could be anywhere from −0.6 to +12.6 points, '
             'zero included.</li></ol>'
             '<p>Had the same rates been seen with 1000 users per group (100 and 160 conversions): '
             '<span class="m">SE ≈ 0.0150</span>, <span class="m">z ≈ 3.99</span>, '
             '<span class="m">p ≈ 0.00007</span>, and the 95% interval is about <span class="m">(0.031, 0.089)</span>. The '
             'effect size is the same, the evidence much stronger: the larger the sample, the less the same difference '
             'looks like chance.</p>'),
            'The first result does not say "the new screen is worse" or "there is no difference"; it says only that nothing '
            'firm can be claimed from this data. The confidence interval says more than the p-value, because it also shows '
            'how large the effect could be. To decide, this size has to be read together with the cost of the change; even '
            'a small but certain difference may not repay the cost of replacing the screen.',
            ('hata', '<p>Re-running the test every day and stopping the first time p &lt; 0.05. This "peeking" pushes the '
             'false-positive rate far above 5%. The sample size and the stopping time are fixed before the experiment; if '
             'many metrics and subgroups are tried on the same data (p-hacking), something is bound to come out '
             '"significant".</p>'),
        ]),
    ],
    ozet=[
        'Data science starts with a question and ends with a decision; it consists of getting data, cleaning, exploring, '
        'modeling or testing, and communicating.',
        'In tidy data every row is an observation and every column a variable. The reason a value is missing (MCAR, MAR, '
        'MNAR) decides the method; deleting or mean imputation does not remove bias under MNAR.',
        'Exploratory analysis uses the five-number summary and plots; the median and the interquartile range resist '
        'outliers, the mean does not.',
        'Anscombe\'s quartet: data with identical summary statistics can look completely different in a plot; every '
        'analysis starts with a chart.',
        'An A/B test is a randomized experiment; the z test, p-value and confidence interval tell whether a difference could '
        'be chance. The same difference can be insignificant in a small sample and significant in a large one; a small '
        'p-value does not mean the effect is important.',
    ],
    sorular=[
        ('A company wants to "increase customer satisfaction". Turn this into a question data can answer: what could the '
         'metric, the comparison and the decision be?',
         'One possible translation: the metric is the mean score of a 1-5 survey after service; the comparison is a new '
         'call-center script against the old one, with customers split at random; the decision is to apply the new script '
         'to all calls if the mean score rises significantly and by enough. What matters is that the metric, the comparison '
         'group and the decision are named explicitly.'),
        ('Data: <span class="m">4, 6, 7, 9, 10, 12, 40</span>. Find Q<sub>1</sub>, Q<sub>3</sub>, the IQR and the outlier '
         'fences. Is 40 an outlier? How does the mean change when 40 is removed?',
         'The median is 9. Lower half (4, 6, 7): Q<sub>1</sub> = 6; upper half (10, 12, 40): Q<sub>3</sub> = 12; IQR = 6. '
         'The fences are <span class="m">6 − 9 = −3</span> and <span class="m">12 + 9 = 21</span>; 40 &gt; 21, so it is a '
         'candidate outlier. The mean is <span class="m">88/7 ≈ 12.57</span>; without 40 it is '
         '<span class="m">48/6 = 8</span>.'),
        ('In a 10-person survey four income answers are missing, and the six respondents have a mean of 30. How does '
         'filling the missing incomes with 30 affect the mean and the standard deviation?',
         'The mean stays 30, because the filled values equal the mean (<span class="m">(6·30 + 4·30)/10 = 30</span>). The '
         'four filled values do not deviate from the mean, so the standard deviation shrinks; and if missingness depends on '
         'income (MNAR) the mean itself may still be biased.'),
        ('On the old screen 40 of 400 users buy; on the new screen 60 of 400 do. Compute the z statistic and the two-sided '
         'p-value for the difference.',
         'The rates are 0.10 and 0.15; difference 0.05. <span class="m">p = 100/800 = 0.125</span>. '
         '<span class="m">SE = √(0.125·0.875·(2/400)) ≈ 0.02338</span>. <span class="m">z ≈ 2.14</span>; two-sided '
         '<span class="m">p ≈ 0.032</span>. Significant at the 5% level.'),
        ('For the same experiment compute the 95% confidence interval of the difference and interpret it.',
         'With each group\'s own rate, <span class="m">SE = √(0.10·0.90/400 + 0.15·0.85/400) ≈ 0.0233</span>. The interval '
         'is <span class="m">0.05 ± 1.96·0.0233</span> ≈ <span class="m">(0.004, 0.096)</span>. It excludes zero, so the '
         'difference is significant; but the lower end is 0.4 points and the upper end 9.6 points: the effect may be tiny, '
         'so the decision also depends on the cost of the change.'),
        ('An analyst runs tests on 20 different metrics and subgroups and finds p = 0.04 in one of them. Why is it a problem to '
         'report this as "the new screen works in this group"? If there is no real difference anywhere, what is the '
         'probability that at least one p &lt; 0.05 appears?',
         'Each test has probability 0.05 of a false positive when there is no real difference; across 20 independent tests '
         'the probability that at least one is significant is <span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>. A single '
         'p = 0.04 is therefore no evidence; the hypothesis and metric must be fixed before the experiment, or a correction '
         'for multiple testing applied.'),
    ],
    ileri=[
        'H. Wickham, M. Çetinkaya-Rundel and G. Grolemund, <em>R for Data Science</em> (2nd ed., 2023): presents tidy data, '
        'transformation and visualization as one end-to-end workflow.',
        'W. McKinney, <em>Python for Data Analysis</em> (3rd ed., 2022): shows reading, cleaning and grouping data with '
        'pandas in code.',
        'J. W. Tukey, <em>Exploratory Data Analysis</em> (1977): the source of the five-number summary and the box plot; '
        'the classic statement of looking at the data first.',
    ],
)
