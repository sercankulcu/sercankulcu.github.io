# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 35 lecture notes, Machine Learning Systems and MLOps: model serving, latency and capacity, measuring data drift, canary deployment and A/B testing.',
    lead=('A bank\'s credit model may score beautifully in a notebook, but the real test comes in the months that follow, '
          'when it answers thousands of applications a day, the population of applicants slowly shifts, and nobody is '
          'watching the screen. MLOps is the course about that second phase: running a model as a service, knowing how '
          'fast it is and how many requests it can handle, tracking drift in the data with numbers, and releasing new '
          'versions without putting users at risk. These notes introduce the course and work through its three core ideas '
          'with small examples you can compute by hand.'),
    ciktilar=[
        ('The production question', 'Explain, with examples, the gap between how a model performs in a notebook and how '
                                    'it performs in production, and recognize training-serving skew.'),
        ('Serving', 'Compute the mean, median and percentiles of a set of latency measurements, and estimate the number '
                    'of replicas with Little\'s law.'),
        ('Monitoring', 'Compute the drift between two distributions with the population stability index (PSI) and '
                       'interpret the result.'),
        ('Deployment', 'Explain how to read a canary rollout and an A/B test, and compute z for a difference of two '
                       'proportions and the required sample size.'),
        ('Where the course fits', 'Explain how MLOps differs from machine learning, big data, data science and embedded AI.'),
    ],
    giris=[
        'In a machine learning course the data stays fixed: you are given a dataset, train a model, report its score on '
        'the test set, and the job is done. In production nothing stays fixed. Data keeps arriving and changing, the '
        'model has to answer new requests every second, and every mistake reaches a real user. The question the MLOps '
        'course asks is <em>how to make reliable not the model itself but the system that runs it</em>.',
        'As the 2015 paper by Sculley and colleagues emphasizes, the model code in a real machine learning system is a '
        'small box surrounded by infrastructure for data collection, validation, configuration, serving and monitoring. '
        'For this reason the course talks less about the model and more about the <em>pipeline</em>: a chain in which '
        'every step is recorded, can be rerun and can be rolled back.',
        ('h3', 'Training-serving skew'),
        'One of the most insidious production bugs is a feature that is computed one way in training and another way in '
        'serving. Suppose the code that prepares the training data computes "average spend over the last 30 days" with '
        'one script, while the live system computes the same feature with different code and a 28-day window. The model '
        'looks good in testing, then receives slightly different inputs in production and quietly makes poor '
        'predictions, without a single error message. Feature stores and a single shared piece of feature code exist to '
        'prevent exactly this kind of skew.',
        'The rest of the course comes down to three questions. How do we run a model as a service and size it '
        '(serving)? How do we notice when it degrades in production (monitoring)? And how do we decide with confidence '
        'that a new version really is better (deployment)? The core sections take up these questions in turn.',
    ],
    cekirdek=[
        dict(baslik='Serving a model: latency, scale and capacity', govde=[
            'Once a model sits behind an API (an interface through which other programs send requests and get answers), accuracy is no longer the only measure of success; '
            '<strong>latency</strong> (the time taken to answer a single request) and <strong>throughput</strong> '
            '(requests answered per second) count as well. The mean is a misleading way to look at latency, because an '
            'average hides the few very slow requests (the heavy tail). Monitoring dashboards therefore show the median and percentiles (p95, p99).',
            ('tanim', 'Percentile', '<span class="m">p95</span> is the time within which 95% of requests are answered. '
             'Using the nearest-rank method, the <span class="m">p</span> percentile of <span class="m">n</span> sorted '
             'measurements is the measurement at rank <span class="m">⌈p · n⌉</span>, where <span class="m">⌈ ⌉</span> means '
             'rounding up.'),
            ('ornek', 'Why the mean is not enough', '<p>A model service answers 20 requests with the following latencies in '
             'milliseconds (illustrative values): <span class="m">12, 13, 13, 14, 14, 15, 15, 15, 16, 16, 17, 17, '
             '18, 18, 19, 20, 22, 25, 60, 180</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> The total is <span class="m">539</span>, so the mean is '
             '<span class="m">539 / 20 = 26.95 ms</span>.</li>'
             '<li><strong>Median.</strong> In the sorted list the 10th value is <span class="m">16</span> and the 11th is '
             '<span class="m">17</span>, so the median is <span class="m">(16 + 17) / 2 = 16.5 ms</span>.</li>'
             '<li><strong>p95.</strong> <span class="m">⌈0.95 · 20⌉ = 19</span>, so p95 is the 19th value, '
             '<span class="m">60 ms</span>.</li>'
             '<li><strong>p99.</strong> <span class="m">⌈0.99 · 20⌉ = 20</span>, so p99 is the 20th value, '
             '<span class="m">180 ms</span>.</li>'
             '<li><strong>Target.</strong> Against a target of "every request within 20 ms", 16 requests '
             '(<span class="m">80%</span>) succeed and 4 fail.</li></ol>'
             '<p>The mean (about 27 ms) and the median (16.5 ms) look healthy, yet one user in twenty waits 60 ms and one '
             'waits 180 ms. That is why targets and service contracts are written in terms of p95 or p99.</p>'),
            'The second question is how many replicas (identical copies of the model service) to run. <strong>Little\'s law</strong> gives the number of requests '
            'a system is handling at any moment: <span class="m">L = λ · W</span>, where '
            '<span class="m">λ</span> is the number of requests arriving per second, <span class="m">W</span> is the '
            'average time a request spends in the system, and <span class="m">L</span> is the average number of requests '
            'in the system at once.',
            ('ornek', 'How many replicas?', '<p>A service receives <span class="m">λ = 200</span> requests per second, and '
             'each request takes <span class="m">W = 50 ms = 0.05 s</span> on average. A single replica can handle at most '
             '4 requests at a time (illustrative values).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Concurrent requests.</strong> <span class="m">L = 200 · 0.05 = 10</span>.</li>'
             '<li><strong>Minimum replicas.</strong> <span class="m">10 / 4 = 2.5</span>, so at least 3 replicas are '
             'needed.</li>'
             '<li><strong>Utilization.</strong> With 3 replicas the capacity is 12 and utilization is '
             '<span class="m">10 / 12 ≈ 83%</span>; with 4 replicas the capacity is 16 and utilization is '
             '<span class="m">10 / 16 = 62.5%</span>.</li>'
             '<li><strong>Decision.</strong> To leave headroom for sudden load spikes and for the failure of a replica, we '
             'choose 4 replicas.</li></ol>'
             '<p>When utilization gets very high, requests start to queue and latency climbs quickly. Capacity is therefore '
             'sized for peak load with one replica lost, not for average load.</p>'),
            ('h3', 'Online and batch serving'),
            'Not every model needs to answer instantly. In online serving (through an API) latency is critical: a fraud '
            'decision must arrive within milliseconds. In batch serving, such as a demand forecast run overnight, '
            'predictions are computed in advance and stored, and total processing time and cost matter more than latency. '
            'Inference can be sped up by batching requests, shrinking the model or caching results, and each of these '
            'trades accuracy, latency and cost against one another.',
            ('hata', '<p>Watching only the mean latency. In the example above the mean is about 27 ms, while the slowest '
             'request took 180 ms. The heavy tail is the slowness users actually feel, which is why targets are set on p95 '
             'or p99.</p>'),
        ]),
        dict(baslik='Monitoring decay in production: data drift', govde=[
            'A model is tuned to the distribution it was trained on. If the input distribution changes in production '
            '(the customer base ages, a new campaign starts, a sensor drifts out of calibration), the model degrades '
            'without raising any error. Two kinds of drift are distinguished: <em>data drift</em>, in which the input '
            'distribution changes, and <em>concept drift</em>, in which the relation between input and output changes, so '
            'that an application with the same features now carries a different risk. Because true labels often arrive '
            'late (whether a loan is repaid becomes known only months later), monitoring looks at the input distribution '
            'first.',
            ('tanim', 'Population stability index (PSI)', '<p>The values of a feature are divided into '
             '<span class="m">k</span> bins. Let <span class="m">e<sub>i</sub></span> be the share of values falling in bin '
             '<span class="m">i</span> during training and <span class="m">a<sub>i</sub></span> the share in production. '
             'Then <span class="m">PSI = Σ (a<sub>i</sub> − e<sub>i</sub>) · ln(a<sub>i</sub> / e<sub>i</sub>)</span>, where ln is the natural logarithm. '
             'Each term is zero or positive, and PSI is zero when the two distributions are identical.</p>'),
            ('ornek', 'Computing the drift of one feature', '<p>In the training data a feature\'s values are split into '
             'four equally populated bins, each holding <span class="m">25%</span>. A month later the production data '
             'gives shares of <span class="m">10%, 20%, 30%, 40%</span> (illustrative values).</p>'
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
             '<p>A common rule of thumb in credit-risk practice treats a PSI below 0.1 as stable, 0.1 to 0.25 as moderate '
             'drift and anything above 0.25 as major drift. These thresholds are a convention rather than a proven law, and '
             'each team tunes them to its own data. Here 0.228 falls in the "moderate" zone, which is enough to raise an '
             'alert. The largest contribution comes from bin 1: low values appear in production less than half as often '
             'as expected.</p>'),
            'PSI is a single number, but the per-bin contributions show <em>where</em> the drift lies. In practice PSI is '
            'computed daily or weekly for every feature and for the model output, and an alert is raised for any feature '
            'that crosses the threshold. An alert is followed by a search for the cause: a data pipeline may have broken, '
            'the world may really have changed, or the model may need retraining.',
            ('h3', 'When to retrain?'),
            'Retraining can be triggered by the calendar (every month), by an event (the PSI threshold is crossed) or by '
            'performance (accuracy drops as labels come in). Whichever trigger is used, the new model is not released '
            'until it has passed the same validation process as the old one, which is the subject of the next section.',
            ('hata', '<p>Planning to detect drift through accuracy alone. Labels arrive days or months later, so accuracy '
             'reports late, whereas drift in the input distribution can be measured immediately. Conversely, drift does '
             'not always mean lost performance: a feature may drift without affecting the model\'s decisions. Monitoring '
             'uses both signals together.</p>'),
        ]),
        dict(baslik='Deploying with confidence: canary and A/B testing', govde=[
            'A new model version may behave differently on live data even if it beats the old one in offline tests on past data, so a '
            'new version is never opened to everyone at once. In a <strong>canary deployment</strong> the new version '
            'first receives a small share of the traffic (say 1%); its error rate and latency are watched, and if all is '
            'well its share is increased step by step. In a <strong>shadow deployment</strong> the new model receives real '
            'requests, but its answers never reach users; its outputs are only compared with those of the old model. In an '
            '<strong>A/B test</strong> users are split randomly into two groups and a business metric is compared between them. '
            'This is often the conversion rate, the share of users who do what we hope for, such as buying. Whether chance '
            'could explain the difference is judged with a <em>z value</em>: how many of its own standard errors is the '
            'difference? Standard errors and significance levels are explained in '
            '<a href="Chapter_32_Probability_and_Statistics.html">Probability and Statistics</a>.',
            ('ornek', 'Is the A/B result significant?', '<p>The old model (A) and the new model (B) are each shown to '
             '10,000 randomly assigned users. Group A produces 500 conversions (<span class="m">5.0%</span>) and group B '
             '560 conversions (<span class="m">5.6%</span>) (illustrative values). Is the difference real, or could it be '
             'chance?</p>'
             '<ol class="nt-steps">'
             '<li><strong>Difference.</strong> <span class="m">0.056 − 0.050 = 0.006</span>, a relative increase of '
             '<span class="m">12%</span>.</li>'
             '<li><strong>Pooled rate.</strong> Assume there is no difference and merge the two groups: '
             '<span class="m">p = 1060 / 20,000 = 0.053</span>.</li>'
             '<li><strong>Standard error.</strong> <span class="m">SE = √(p(1 − p) · (2 / 10,000)) = '
             '√(0.053 · 0.947 · 0.0002) ≈ 0.00317</span>.</li>'
             '<li><strong>Test statistic.</strong> <span class="m">z = 0.006 / 0.00317 ≈ 1.89</span>.</li>'
             '<li><strong>Decision.</strong> At the two-sided 5% level the threshold is <span class="m">1.96</span>, and '
             'since <span class="m">1.89 &lt; 1.96</span>, the difference is not statistically significant.</li></ol>'
             '<p>A 12% relative increase looks impressive, but with this sample it could also be due to chance. Reaching a '
             'decision requires either more data or accepting that the difference may be small.</p>'),
            'How many users would we have needed? If the true rates are <span class="m">5.0%</span> and '
            '<span class="m">5.6%</span>, then at a 5% significance level and 80% power (an 80% chance of detecting the difference) each group needs about '
            '<span class="m">n ≈ (1.96 + 0.84)<sup>2</sup> · (0.05·0.95 + 0.056·0.944) / 0.006<sup>2</sup> ≈ 21,900</span> '
            'users, so our 10,000 are too few to detect such a small difference reliably. The numbers 1.96 and 0.84 are the '
            'normal-distribution values for this level and this power. As the difference shrinks, the '
            'required sample grows with the inverse of its square.',
            ('h3', 'Enough evidence in a canary'),
            'In a canary the question is whether the new version is broken, and it often has to be answered with little '
            'traffic. A practical estimate is the <strong>rule of three</strong>: if no errors occur in '
            '<span class="m">n</span> requests, the 95% upper bound on the error rate is about <span class="m">3 / n</span>. '
            'If 1% of 200 requests per second goes to the canary, 10 minutes bring in '
            '<span class="m">200 · 0.01 · 600 = 1200</span> requests, and with no errors the upper bound is '
            '<span class="m">3 / 1200 = 0.0025</span>, or 0.25%. If the old version\'s error rate is much lower, say 0.01%, '
            'this evidence is not enough to show that the new version is just as good; we wait longer or send it more '
            'traffic before increasing its share.',
            ('hata', '<p>Checking an A/B test every day and stopping as soon as the difference looks significant. The '
             'significance threshold holds only for a single look at a sample size fixed in advance; looking repeatedly and '
             'stopping at the first significant moment greatly inflates the false-positive rate. The required sample size '
             'is computed beforehand, and the test is evaluated once it reaches that size.</p>'),
        ]),
    ],
    ozet=[
        'MLOps is concerned not with the model but with the system that runs it: the pipeline, versioning, deployment and '
        'monitoring. The model code is only a small part of that system.',
        'In serving, success means accuracy together with latency and cost. Latency is read through the median and '
        'percentiles (p95, p99) rather than the mean, and capacity is estimated with Little\'s law '
        '(<span class="m">L = λ · W</span>).',
        'Input distributions drift in production; a measure such as PSI compares the training and production '
        'distributions and raises an alert before labels arrive.',
        'A new version is rolled out gradually through a canary, a shadow deployment or an A/B test, and whether a '
        'difference is significant is judged with a statistic such as z and a sample size fixed in advance.',
        'Training-serving skew, silent decay and untraceable versions are the failures MLOps sets out to prevent.',
    ],
    sorular=[
        ('In a fraud model, the feature "number of transactions over the last 7 days" is computed in UTC during training '
         'and in local time in the live system. What problem is this, and how is it prevented?',
         'It is training-serving skew: the same feature is computed differently in two places, so the model tests well '
         'but performs poorly in production without raising any error. The fix is to produce the feature from a single '
         'shared piece of code (a feature store) for both training and serving, and to compare live feature values with '
         'the training values.'),
        ('A sample of 10 requests has these latencies (ms): <span class="m">10, 11, 12, 12, 13, 14, 15, 16, 18, 100</span>. Find '
         'the mean, the median and p90.',
         'The total is <span class="m">221</span>, so the mean is <span class="m">22.1 ms</span>. The median is the '
         'average of the 5th and 6th values, <span class="m">(13 + 14) / 2 = 13.5 ms</span>. For p90, '
         '<span class="m">⌈0.9 · 10⌉ = 9</span>, so it is the 9th value, <span class="m">18 ms</span>. A single slow '
         'request has inflated the mean.'),
        ('A service receives 120 requests per second, each request takes 80 ms on average, and one replica can handle 3 '
         'requests at a time. What is the minimum number of replicas? What is the utilization with 5 replicas?',
         '<span class="m">L = 120 · 0.08 = 9.6</span> and <span class="m">9.6 / 3 = 3.2</span>, so at least 4 replicas '
         'are needed. With 5 replicas the capacity is 15 and utilization is <span class="m">9.6 / 15 = 64%</span>.'),
        ('During training a feature falls into three equally populated bins with shares '
         '<span class="m">1/3, 1/3, 1/3</span>; in production the shares are <span class="m">0.2, 0.3, 0.5</span>. '
         'Compute the PSI.',
         'The per-bin contributions are <span class="m">(0.2 − 0.3333) · ln(0.2/0.3333) ≈ 0.0681</span>, '
         '<span class="m">(0.3 − 0.3333) · ln(0.3/0.3333) ≈ 0.0035</span> and '
         '<span class="m">(0.5 − 0.3333) · ln(0.5/0.3333) ≈ 0.0676</span>, giving '
         '<span class="m">PSI ≈ 0.139</span>: moderate drift.'),
        ('In an A/B test, group A has 50 conversions from 1000 users and group B has 56 from 1000. Is the difference '
         'significant?',
         'The difference is <span class="m">0.006</span> and the pooled rate is <span class="m">106/2000 = 0.053</span>, '
         'so <span class="m">SE = √(0.053 · 0.947 · 2/1000) ≈ 0.0100</span> and <span class="m">z ≈ 0.60</span>. '
         'That is far below 1.96, so the difference is not significant. The same rates with 10,000 users per group give '
         'z ≈ 1.89, still below the threshold. The sample size has to be chosen to match the size of the difference you '
         'want to detect.'),
        ('A team retrains its model every night and puts it into the product every morning, without recording which '
         'version was trained on which data. What happens when a customer challenges a decision made a month ago? Which '
         'MLOps practices solve this?',
         'Since the model and data versions are unknown, the decision cannot be reproduced, explained or, if necessary, '
         'rolled back. The fix is to version data, code and model together (with tools such as Git for code and DVC for data and models), to record every training run with '
         'its parameters and metrics (experiment tracking such as MLflow), and to keep approved versions in a model '
         'registry.'),
    ],
    ileri=[
        'C. Huyen, <em>Designing Machine Learning Systems</em> (2022): covers production systems end to end, from data to '
        'deployment and from monitoring to drift, spanning most of the topics in these notes.',
        'D. Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015): the short, foundational '
        'paper on why machine learning systems are expensive to maintain.',
        'A. Burkov, <em>Machine Learning Engineering</em> (2020): a practical account of a project from requirements '
        'through production and maintenance.',
    ],
)
