# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 35 lecture notes: the question, history and core concepts of Machine '
             'Learning Systems and MLOps; model serving, latency and capacity, measuring data drift, canary deployment and '
             'A/B testing; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A bank\'s credit model may score beautifully in a notebook; the real test begins in the months when it answers '
          'thousands of applications a day, the applicant population slowly changes, and nobody is watching the screen. '
          'MLOps is the course about that second period: running a model as a service, knowing how fast it is and how many '
          'requests it can keep up with, tracking drift in the data with numbers, and releasing a new version without '
          'putting users at risk. These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('The production question', 'Explain, with examples, the gap between a model\'s notebook performance and its '
                                    'performance in production; recognize training-serving skew.'),
        ('Serving', 'Compute the mean, median and percentiles of latency measurements; estimate the number of replicas '
                    'with Little\'s law.'),
        ('Monitoring', 'Compute the drift between two distributions with the population stability index (PSI) and '
                       'interpret the result.'),
        ('Deployment', 'Show how to read a canary rollout and an A/B test; compute z for a difference of two proportions '
                       'and the sample size needed.'),
        ('Place of the course', 'State what separates MLOps from machine learning, big data, data science and embedded AI.'),
    ],
    giris=[
        'In a machine learning course the data is fixed: a dataset is given, a model is trained, the number on the test set '
        'is reported, and the job is done. In production nothing is fixed. Data flows and changes, the model must answer '
        'new requests every second, and a mistake reaches a real user. The question of the MLOps course is: '
        '<em>how does the system that runs the model, not the model itself, become reliable?</em>',
        'As the 2015 paper by Sculley and colleagues stresses, in a real machine learning system the model code is a small '
        'box; around it sit data collection, validation, configuration, serving and monitoring infrastructure. This is why '
        'the course talks less about the model than about the <em>pipeline</em>: a chain in which every step is recorded, '
        'can be rerun and can be rolled back.',
        ('h3', 'Training-serving skew'),
        'One of the most insidious production bugs is a feature computed differently in training and in serving. For '
        'example, the code that prepares the training data may compute "average spend over the last 30 days" with one '
        'script, while the live system computes the same feature with different code and a 28-day window. The model looks '
        'good in testing, then receives a slightly different input live and quietly predicts badly; no error message '
        'appears. Feature stores and a single shared feature code exist to prevent this skew.',
        'The rest of the course comes down to three questions: how do we run and size a model as a service (serving), how '
        'do we notice that it degrades live (monitoring), and how do we decide with confidence that a new version is '
        'really better (deployment)? The core sections take these three questions in turn.',
    ],
    cekirdek=[
        dict(baslik='Serving a model: latency, scale and capacity', govde=[
            'Once a model sits behind an API, accuracy is not the only measure of success; <strong>latency</strong> (the '
            'time to answer one request) and <strong>throughput</strong> (requests answered per second) are part of it too. '
            'Looking at latency through the mean is misleading, because a heavy tail hides inside the average. That is why '
            'monitoring dashboards use the median and percentiles (p95, p99).',
            ('tanim', 'Percentile', '<span class="m">p95</span>: the time within which 95% of requests are answered. By the '
             'nearest-rank method, the <span class="m">p</span> percentile of <span class="m">n</span> sorted measurements '
             'is the measurement at rank <span class="m">⌈p · n⌉</span>.'),
            ('ornek', 'Why the mean is not enough', '<p>The latencies of 20 requests to a model service are measured in '
             'milliseconds (the values are illustrative): <span class="m">12, 13, 13, 14, 14, 15, 15, 15, 16, 16, 17, 17, '
             '18, 18, 19, 20, 22, 25, 60, 180</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> The total is <span class="m">539</span>, so the mean is '
             '<span class="m">539 / 20 = 26.95 ms</span>.</li>'
             '<li><strong>Median.</strong> In the sorted list the 10th value is <span class="m">16</span> and the 11th is '
             '<span class="m">17</span>; the median is <span class="m">(16 + 17) / 2 = 16.5 ms</span>.</li>'
             '<li><strong>p95.</strong> <span class="m">⌈0.95 · 20⌉ = 19</span>, so the 19th value: '
             '<span class="m">60 ms</span>.</li>'
             '<li><strong>p99.</strong> <span class="m">⌈0.99 · 20⌉ = 20</span>, so the 20th value: '
             '<span class="m">180 ms</span>.</li>'
             '<li><strong>Target.</strong> For the target "every request within 20 ms", 16 requests '
             '(<span class="m">80%</span>) meet it and 4 miss it.</li></ol>'
             '<p>The mean (about 27 ms) and the median (16.5 ms) look healthy, yet one user in twenty waits 60 ms and one '
             'waits 180 ms. Targets and contracts are therefore written in terms of p95 or p99.</p>'),
            'The second question is how many replicas to run. The number of requests being processed at the same time in a '
            'system is given by <strong>Little\'s law</strong>: <span class="m">L = λ · W</span>, where '
            '<span class="m">λ</span> is the number of requests per second, <span class="m">W</span> is the average time a '
            'request spends in the system, and <span class="m">L</span> is the average number of requests in the system at '
            'the same moment.',
            ('ornek', 'How many replicas?', '<p>The service receives <span class="m">λ = 200</span> requests per second and '
             'a request takes <span class="m">W = 50 ms = 0.05 s</span> on average. One replica can handle at most 4 requests '
             'at the same time (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Concurrent requests.</strong> <span class="m">L = 200 · 0.05 = 10</span>.</li>'
             '<li><strong>Minimum replicas.</strong> <span class="m">10 / 4 = 2.5</span>, so at least 3 replicas.</li>'
             '<li><strong>Utilization.</strong> With 3 replicas the capacity is 12 and utilization '
             '<span class="m">10 / 12 ≈ 83%</span>; with 4 replicas the capacity is 16 and utilization '
             '<span class="m">10 / 16 = 62.5%</span>.</li>'
             '<li><strong>Decision.</strong> To leave room for sudden load spikes and for one replica crashing, we choose '
             '4 replicas.</li></ol>'
             '<p>Very high utilization makes latency climb quickly: requests start to queue. That is why capacity is sized '
             'for peak load and for the loss of one replica, not for the average load.</p>'),
            ('h3', 'Online and batch serving'),
            'Not every model needs an instant answer. In online serving (an API) latency is critical: a fraud decision must '
            'come in milliseconds. In batch serving (a demand forecast that runs overnight) predictions are computed ahead '
            'of time and stored; there the total processing time and the cost matter instead of latency. Ways to speed up '
            'inference include batching requests, shrinking the model and caching results; each trades off accuracy, '
            'latency and cost.',
            ('hata', '<p>Looking only at mean latency. In the example above the mean is about 27 ms while the slowest '
             'request took 180 ms. The heavy tail is the slowness the user actually feels; targets are set on p95 or '
             'p99.</p>'),
        ]),
        dict(baslik='Monitoring decay in production: data drift', govde=[
            'A model is tuned to the distribution it was trained on. If the distribution of inputs changes in production '
            '(the customer base ages, a new campaign starts, a sensor loses its calibration), the model degrades without '
            'raising an error. Two kinds of drift are distinguished: <em>data drift</em>, where the input distribution '
            'changes, and <em>concept drift</em>, where the relation between input and output changes (an application '
            'with the same features now carries a different risk). Because true labels often arrive late (whether a loan '
            'was repaid is known months later), monitoring first looks at the input distribution.',
            ('tanim', 'Population stability index (PSI)', '<p>The values of a feature are divided into '
             '<span class="m">k</span> bins. Let <span class="m">e<sub>i</sub></span> be the share falling in bin '
             '<span class="m">i</span> in training and <span class="m">a<sub>i</sub></span> the share in production. Then '
             '<span class="m">PSI = Σ (a<sub>i</sub> − e<sub>i</sub>) · ln(a<sub>i</sub> / e<sub>i</sub>)</span>. '
             'Every term is zero or positive; if the distributions are identical, PSI is zero.</p>'),
            ('ornek', 'Computing the drift of one feature', '<p>In the training data the values of a feature are divided into '
             'four equally populated bins: each bin holds <span class="m">25%</span>. A month later the production data '
             'gives the shares <span class="m">10%, 20%, 30%, 40%</span> (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Bin 1.</strong> <span class="m">(0.10 − 0.25) · ln(0.10 / 0.25) = (−0.15)(−0.916) ≈ '
             '0.137</span>.</li>'
             '<li><strong>Bin 2.</strong> <span class="m">(0.20 − 0.25) · ln(0.20 / 0.25) = (−0.05)(−0.223) ≈ '
             '0.011</span>.</li>'
             '<li><strong>Bin 3.</strong> <span class="m">(0.30 − 0.25) · ln(0.30 / 0.25) = (0.05)(0.182) ≈ '
             '0.009</span>.</li>'
             '<li><strong>Bin 4.</strong> <span class="m">(0.40 − 0.25) · ln(0.40 / 0.25) = (0.15)(0.470) ≈ '
             '0.071</span>.</li>'
             '<li><strong>Total.</strong> <span class="m">PSI ≈ 0.137 + 0.011 + 0.009 + 0.071 ≈ 0.228</span>.</li></ol>'
             '<p>A common rule of thumb in credit-risk practice: a PSI below 0.1 is stable, 0.1 to 0.25 is moderate drift, '
             'and above 0.25 is major drift. These thresholds are a convention, not a proven law; each team tunes them to '
             'its own data. Here 0.228 is in the "moderate" zone and is enough to raise an alert. The largest contribution '
             'comes from bin 1: low values are less than half as common in production as expected.</p>'),
            'PSI is a single number; the per-bin contributions show <em>where</em> the drift is. In practice it is computed '
            'daily or weekly for every feature and for the model output, and features that cross the threshold raise an '
            'alert. What follows an alert is an investigation of the cause: a data pipeline may have broken, a real change '
            'may have occurred, or retraining may be needed.',
            ('h3', 'When to retrain?'),
            'Retraining can be triggered by the calendar (every month), by an event (the PSI threshold is crossed) or by '
            'performance (accuracy falls as labels arrive). Whichever is chosen, the new model is not released without '
            'going through the same validation process as the old one; that is the subject of the next section.',
            ('hata', '<p>Planning to monitor drift only through accuracy. Labels arrive days or months later, so accuracy '
             'reports late; drift in the input distribution can be measured at once. On the other hand, drift does not '
             'always mean lost performance: a feature may drift while the model\'s decision is unaffected. Monitoring uses '
             'both together.</p>'),
        ]),
        dict(baslik='Deploying with confidence: canary and A/B testing', govde=[
            'A new model version may behave differently on live data even when it beats the old one in offline tests. '
            'That is why a new version is not opened to everyone at once. In a <strong>canary deployment</strong> the new '
            'version first receives a small share of the traffic (say 1%), the error rate and latency are watched, and if '
            'nothing is wrong the share is raised step by step. In a <strong>shadow deployment</strong> the new model '
            'receives real requests but its answers never reach users; its outputs are only compared with the old '
            'model\'s. In an <strong>A/B test</strong> users are randomly split into two groups and a business metric (such '
            'as the conversion rate) is compared.',
            ('ornek', 'Is the A/B result significant?', '<p>The old model (A) and the new model (B) are shown to '
             '10,000 randomly assigned users each. Group A has 500 conversions (<span class="m">5.0%</span>), group B has '
             '560 conversions (<span class="m">5.6%</span>) (the values are illustrative). Is the difference real or '
             'chance?</p>'
             '<ol class="nt-steps">'
             '<li><strong>Difference.</strong> <span class="m">0.056 − 0.050 = 0.006</span>; relative increase '
             '<span class="m">12%</span>.</li>'
             '<li><strong>Pooled rate.</strong> Pretend there is no difference and merge the groups: '
             '<span class="m">p = 1060 / 20000 = 0.053</span>.</li>'
             '<li><strong>Standard error.</strong> <span class="m">SE = √(p(1 − p) · (2 / 10000)) = '
             '√(0.053 · 0.947 · 0.0002) ≈ 0.00317</span>.</li>'
             '<li><strong>Test statistic.</strong> <span class="m">z = 0.006 / 0.00317 ≈ 1.89</span>.</li>'
             '<li><strong>Decision.</strong> At the two-sided 5% level the threshold is <span class="m">1.96</span>; since '
             '<span class="m">1.89 &lt; 1.96</span>, the difference is not statistically significant.</li></ol>'
             '<p>A 12% relative increase looks impressive, but in this sample it can also be explained by chance. To decide, '
             'either more data is needed or we accept that the difference may be small.</p>'),
            'How many users would we have needed? If the true rates are <span class="m">5.0%</span> and '
            '<span class="m">5.6%</span>, at the 5% significance level and 80% power the sample needed in each group is about '
            '<span class="m">n ≈ (1.96 + 0.84)<sup>2</sup> · (0.05·0.95 + 0.056·0.944) / 0.006<sup>2</sup> ≈ 21,900</span> '
            'users; our 10,000 are not enough to see this small a difference reliably. The required sample grows with the '
            'inverse square of the difference as the difference shrinks.',
            ('h3', 'Enough evidence in a canary'),
            'In a canary the question is "is the new version broken?", and it often has to be answered with little traffic. '
            'A practical estimate is the <strong>rule of three</strong>: if no errors are observed in <span class="m">n</span> '
            'requests, the 95% upper bound on the error rate is about <span class="m">3 / n</span>. If 1% of 200 requests per '
            'second goes to the canary, 10 minutes bring <span class="m">200 · 0.01 · 600 = 1200</span> requests; with no '
            'errors the upper bound is <span class="m">3 / 1200 = 0.0025</span>, that is 0.25%. If the old version\'s error '
            'rate is much lower, say 0.01%, this evidence is not enough to show the new version is equally good; we wait '
            'longer or give it more traffic before raising the share.',
            ('hata', '<p>Checking the A/B test every day and stopping as soon as the difference looks significant. The '
             'significance threshold is valid when we look once, at a sample size fixed in advance; looking repeatedly and '
             'stopping at the first significant moment greatly inflates false positives. The required sample is computed '
             'beforehand and the test is evaluated when it reaches that size.</p>'),
        ]),
    ],
    ozet=[
        'MLOps deals not with the model but with the system that runs it: pipeline, versioning, deployment and monitoring; '
        'the model code is a small part of the system.',
        'In serving, success is accuracy together with latency and cost; latency is read through the median and percentiles '
        '(p95, p99), not the mean, and capacity is estimated with Little\'s law (<span class="m">L = λ · W</span>).',
        'Input distributions drift in production; a measure such as PSI compares the training and production distributions '
        'and raises an alert before labels arrive.',
        'A new version is opened gradually through a canary, a shadow deployment or an A/B test; whether a difference is '
        'significant is judged with a statistic such as z and a sample size computed in advance.',
        'Training-serving skew, silent decay and untraceable versions are the failures MLOps tries to prevent.',
    ],
    sorular=[
        ('In a fraud model the feature "transaction count over the last 7 days" is computed in UTC in training and in local '
         'time in the live system. What problem is this and how is it prevented?',
         'It is training-serving skew: the same feature is computed differently in two places, so the model tests well, '
         'performs badly live and raises no error. The fix is to produce the feature from one shared piece of code (a '
         'feature store) for training and serving, and to compare live feature values with training values.'),
        ('The latencies of 10 requests (ms): <span class="m">10, 11, 12, 12, 13, 14, 15, 16, 18, 100</span>. Find the mean, '
         'the median and p90.',
         'The total is <span class="m">221</span>, the mean <span class="m">22.1 ms</span>. The median is the average of '
         'the 5th and 6th values: <span class="m">(13 + 14) / 2 = 13.5 ms</span>. p90: <span class="m">⌈0.9 · 10⌉ = 9</span>, '
         'so the 9th value, <span class="m">18 ms</span>. A single heavy request has inflated the mean.'),
        ('A service receives 120 requests per second, a request takes 80 ms on average, and one replica handles 3 requests '
         'at once. How many replicas are needed at least? What is the utilization with 5 replicas?',
         '<span class="m">L = 120 · 0.08 = 9.6</span>; <span class="m">9.6 / 3 = 3.2</span>, so at least 4 replicas. '
         'With 5 replicas the capacity is 15 and utilization is <span class="m">9.6 / 15 = 64%</span>.'),
        ('In training a feature falls in three equally populated bins with shares <span class="m">1/3, 1/3, 1/3</span>; in '
         'production the shares are <span class="m">0.2, 0.3, 0.5</span>. Compute the PSI.',
         'Per-bin contributions: <span class="m">(0.2 − 0.3333) · ln(0.2/0.3333) ≈ 0.0681</span>; '
         '<span class="m">(0.3 − 0.3333) · ln(0.3/0.3333) ≈ 0.0035</span>; '
         '<span class="m">(0.5 − 0.3333) · ln(0.5/0.3333) ≈ 0.0676</span>. The total is '
         '<span class="m">PSI ≈ 0.139</span>: moderate drift.'),
        ('In an A/B test, group A has 50 conversions out of 1000 users and group B has 56 out of 1000. Is the difference '
         'significant?',
         'The difference is <span class="m">0.006</span>; the pooled rate is <span class="m">106/2000 = 0.053</span>; '
         '<span class="m">SE = √(0.053 · 0.947 · 2/1000) ≈ 0.0100</span>; <span class="m">z ≈ 0.60</span>. '
         'This is far below 1.96: not significant. The same rates with 10,000 users each give z ≈ 1.89, which is still '
         'below the threshold. The sample size must be chosen for the size of the difference we want to detect.'),
        ('A team retrains its model every night and puts it into the product every morning, without recording which version '
         'was trained on which data. What happens when a customer questions a decision from a month ago? Which MLOps '
         'elements solve this?',
         'Because the model and data versions are unknown, the decision cannot be reproduced, explained or, if needed, '
         'rolled back. The fix is to version data, code and model together (Git, DVC), to record every training run with '
         'its parameters and metrics (experiment tracking such as MLflow), and to keep approved versions in a model '
         'registry.'),
    ],
    ileri=[
        'C. Huyen, <em>Designing Machine Learning Systems</em> (2022): covers production systems end to end, from data to '
        'deployment and from monitoring to drift; it spans most topics of these notes.',
        'D. Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015): the short, foundational '
        'paper on why machine learning systems are expensive to maintain.',
        'A. Burkov, <em>Machine Learning Engineering</em> (2020): a practical account of a project from requirements '
        'through production and maintenance.',
    ],
)
