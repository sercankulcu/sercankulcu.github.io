# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 38 lecture notes: the question and core concepts of AI in Cybersecurity; '
             'base rates and false alarms, anomaly-based detection, robustness to adversarial examples; worked examples, '
             'overlaps and differences with neighboring courses.'),
    lead=('A million connections pass through an organization\'s gateway every day, and only a few hundred of them are '
          'attacks. No person can look at every connection, so a model looks and sends what seems suspicious to an '
          'analyst. If the model raises too many false alarms the analyst stops reading them, and an attacker who learns '
          'what the model looks at can behave so as to slip past it. These notes introduce the course and work through its '
          'three core ideas with small examples you can compute by hand: the arithmetic of searching for rare events, '
          'anomaly-based detection, and the fact that a model can be fooled on purpose. The treatment is defensive '
          'throughout: detecting attacks and measuring robustness.'),
    ciktilar=[
        ('The threat setting', 'Say what makes a model different in this field: with an adapting attacker on the other '
                               'side, the data distribution does not stay fixed.'),
        ('Base rate', 'Compute the probability that an alarm is a real attack (precision) from the attack rate, the recall '
                      'and the false alarm rate.'),
        ('Anomaly detection', 'Extract a mean and standard deviation from normal behavior and find the z-score of a new '
                              'observation; explain that the threshold trades false alarms against misses.'),
        ('Robustness', 'Compute how a small, bounded change flips the decision of a linear classifier, and read the '
                       'distance to the decision boundary as a measure of robustness.'),
        ('Place of the course', 'State what separates AI in cybersecurity from machine learning, explainable AI, '
                                'biometrics and data mining.'),
    ],
    giris=[
        'Machine learning courses start from an assumption: the training data and tomorrow\'s data come from the same '
        'distribution. In security this assumption is broken directly. On the other side is someone who tries to '
        'understand how the model works, to behave so that it will not catch them and, if necessary, to fool it. So every '
        'model in security faces two exams: how well does it work under ordinary conditions, and how well does it hold up '
        'against an attacker?',
        'The second feature is that attacks are rare. In a network the vast majority of connections are harmless. This '
        'makes the measures we learned early on (such as accuracy) useless and pushes us toward precision, recall and the '
        'false alarm rate. The first core section of this note builds that arithmetic.',
        ('h3', 'Two separate questions'),
        'The course looks in two directions. The first is <strong>AI for security</strong>: using models as a defensive '
        'tool in intrusion detection, malware classification, phishing and fraud detection. The second is '
        '<strong>the security of AI</strong>: the possibility that a model itself is corrupted by adversarial examples, '
        'data poisoning or prompt injection. Of the three core sections of this note the first two belong to the first '
        'direction and the third to the second. In all of them the aim is to measure and improve from the defender\'s '
        'point of view; attack methods are treated only to test how sturdy a defense is, in an isolated, authorized lab.',
    ],
    cekirdek=[
        dict(baslik='Searching for rare events: base rate and false alarms', govde=[
            'In intrusion detection the positive class (attack) is very rare. On such data accuracy is useless: a model that '
            'calls every connection "normal" is almost always right. Instead three numbers are read together: the attack '
            'rate (the base rate), the recall (what share of attacks is caught) and the false alarm rate (what share of '
            'normal connections raises an alarm by mistake). From these three comes the probability that an alarm is a '
            'real attack, that is, the precision.',
            ('tanim', 'False alarm rate and precision', '<p><strong>False alarm rate</strong> = FP / (FP + TN): the share of '
             'normal events that raise an alarm. <strong>Precision</strong> = TP / (TP + FP): the share of alarms that are '
             'real attacks. When the base rate is low, even a seemingly small false alarm rate makes most alarms false. By '
             'Bayes\' rule: <span class="m">P(attack | alarm) = R·p / (R·p + F·(1 − p))</span>, where '
             '<span class="m">p</span> is the base rate, <span class="m">R</span> the recall and <span class="m">F</span> '
             'the false alarm rate.</p>'),
            ('ornek', 'A million connections a day', '<p><span class="m">1,000,000</span> connections pass through a '
             'gateway per day; <span class="m">0.1%</span> of them, <span class="m">1000</span>, are attacks. A detector has '
             'recall <span class="m">99%</span> and false alarm rate <span class="m">1%</span>. At first sight it looks '
             'excellent.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Attacks.</strong> TP = <span class="m">0.99 · 1000 = 990</span>; FN = '
             '<span class="m">1000 − 990 = 10</span>.</li>'
             '<li><strong>Normal connections.</strong> <span class="m">1,000,000 − 1000 = 999,000</span>. '
             'FP = <span class="m">0.01 · 999,000 = 9990</span>; TN = <span class="m">989,010</span>.</li>'
             '<li><strong>Number of alarms.</strong> <span class="m">990 + 9990 = 10,980</span> alarms.</li>'
             '<li><strong>Precision.</strong> <span class="m">990 / 10,980 ≈ 0.09</span>. About nine of every ten alarms '
             'are false.</li>'
             '<li><strong>Accuracy.</strong> <span class="m">(990 + 989,010) / 1,000,000 = 99%</span>. A model that does '
             'nothing and calls everything "normal" has accuracy <span class="m">99.9%</span>: this detector is behind '
             'it on accuracy.</li></ol>'
             '<p>If the false alarm rate is cut tenfold to <span class="m">0.1%</span>, FP = 999, the number of alarms falls '
             'to <span class="m">1989</span> and precision becomes <span class="m">990 / 1989 ≈ 0.50</span>. The detector\'s '
             'power to find attacks did not change; only the false alarm rate fell, and trust in the alarms doubled.</p>'),
            'The practical consequence of this arithmetic is that an analyst can look at only so many alarms per day. At five '
            'minutes per alarm, 1989 alarms is about 166 hours of work; 10,980 alarms is a pile no one can get through. '
            'That is why security teams choose a model not only by its recall but also by the <em>alarm load it produces</em>, '
            'and rank alarms by score and look only at the top.',
            ('hata', '<p>Reading "99% recall and 1% false alarms" as "99% of the alarms are correct". The two numbers have '
             'different denominators: recall is over the attacks, the false alarm rate is over the normal connections. What '
             'share of alarms is correct is decided by the base rate; with the 0.1% base rate above it came out at only '
             '9%.</p>'),
        ]),
        dict(baslik='Anomaly-based detection', govde=[
            'Intrusion detection has two classic approaches. <strong>Signature-based</strong> detection looks for the traces '
            'of known attacks (a particular byte sequence, a known domain name): it has few false alarms but cannot see a '
            'new attack. <strong>Anomaly-based</strong> detection learns normal behavior and flags whatever deviates '
            'strongly from it: it can catch an attack never seen before, but it also flags everything unusual, harmless '
            'things included.',
            ('tablo', ['', 'Signature-based', 'Anomaly-based'],
             [['<strong>What it knows</strong>', 'known attacks', 'normal behavior'],
              ['<strong>New attack</strong>', 'misses it', 'may catch it'],
              ['<strong>False alarms</strong>', 'few', 'can be many'],
              ['<strong>Needs labels?</strong>', 'yes, attack samples', 'no, only normal data']]),
            'The simplest anomaly model extracts a mean and a standard deviation from normal behavior and checks how many '
            'standard deviations a new observation lies from the mean. This distance is called the <strong>z-score</strong>.',
            ('tanim', 'z-score', '<span class="m">z = (x − μ) / σ</span>, where <span class="m">μ</span> is the mean and '
             '<span class="m">σ</span> the standard deviation of the normal data. A threshold <span class="m">T</span> is '
             'chosen and an alarm is raised when <span class="m">|z| &gt; T</span>. If the data are roughly bell-shaped, '
             '<span class="m">|z| &gt; 3</span> occurs in about 0.27% of normal observations.'),
            ('ornek', 'Connections per hour', '<p>Eight hourly counts, in hundreds of connections, are taken from a normal '
             'day of a server: <span class="m">4, 6, 5, 7, 5, 6, 4, 5</span>. New hours arrive with the values 6, 8, 9 and '
             '12. The threshold is <span class="m">T = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> <span class="m">μ = 42 / 8 = 5.25</span>.</li>'
             '<li><strong>Standard deviation.</strong> The sum of squares is '
             '<span class="m">Σ(x − μ)<sup>2</sup> = 7.5</span>; <span class="m">σ = √(7.5 / 8) = √0.9375 ≈ 0.97</span>.</li>'
             '<li><strong>z-scores.</strong> Observation 6: <span class="m">(6 − 5.25)/0.97 ≈ 0.77</span>. Observation 8: '
             '<span class="m">≈ 2.84</span>. Observation 9: <span class="m">≈ 3.87</span>. Observation 12: '
             '<span class="m">≈ 6.97</span>.</li>'
             '<li><strong>Decision.</strong> With <span class="m">T = 3</span> only 9 and 12 raise an alarm. If the '
             'threshold is lowered to <span class="m">2.5</span>, 8 raises one too: more deviations are caught, but more '
             'normal fluctuation also turns into alarms.</li></ol>'
             '<p>The threshold is the dial that sets the trade between false alarms and misses. This calculation shows the '
             'size of the load: with <span class="m">|z| &gt; 3</span> about '
             '<span class="m">0.0027 · 8760 ≈ 24</span> false alarms per year are expected on one series; if 1000 series '
             'are watched, that is about 65 false alarms a day.</p>'),
            'Because the model is simple, its limits are easy to see. If the distribution of normal behavior is not '
            'bell-shaped, or changes during the day (day and night differ), the z-score misleads. An attacker can also pick '
            'a "low and slow" behavior inside the normal range; in the example above, activity that stays below 8 per hour '
            'raises no alarm at all. So real systems add context such as the hour of the day to the model, work with many '
            'features, and refresh the model regularly with new data (concept drift).',
            ('hata', '<p>Treating an anomaly as malicious. A software update, a new campaign or a busy workday is also '
             'unusual. An anomaly model answers "how unusual is this?", not "how harmful is this?"; the gap between the two '
             'questions is closed by an analyst or a second model.</p>'),
        ]),
        dict(baslik='Adversarial examples and robustness', govde=[
            'The second direction is that the model itself becomes the target. An <em>adversarial example</em> is a small, '
            'carefully chosen change to an input that alters the model\'s decision. In images the change can be '
            'invisible; in areas such as malware or email the input must still be a valid file or message that keeps its '
            'function, which narrows the attacker\'s room to move. The defender asks: how much change is needed to push an '
            'input across to another class? The answer is the model\'s <em>robustness</em>.',
            'The idea is clearest in a linear classifier. The model computes a score <span class="m">s = w · x + b</span> and '
            'says "malicious" if <span class="m">s &gt; 0</span>. Under a bound that lets each feature move by at most '
            '<span class="m">ε</span> (an L<sub>∞</sub> bound), the change that lowers the score most is to step each '
            'feature against the sign of its weight; the score changes by at most '
            '<span class="m">ε · Σ|w<sub>j</sub>|</span>.',
            ('ornek', 'Distance to the decision boundary', '<p>A malware classifier with three features: '
             '<span class="m">w = (2, −1, 3)</span>, <span class="m">b = −4</span>. A file has features '
             '<span class="m">x = (2, 1, 1)</span>. (The values are illustrative.)</p>'
             '<ol class="nt-steps">'
             '<li><strong>Score.</strong> <span class="m">s = 2·2 + (−1)·1 + 3·1 − 4 = 2</span>; positive, the file is '
             'flagged "malicious".</li>'
             '<li><strong>Largest effect.</strong> <span class="m">Σ|w<sub>j</sub>| = 2 + 1 + 3 = 6</span>. Moving every '
             'feature by at most <span class="m">ε</span> changes the score by at most <span class="m">6ε</span>.</li>'
             '<li><strong>Smallest ε that flips the decision.</strong> <span class="m">6ε = 2</span> gives '
             '<span class="m">ε = 1/3 ≈ 0.33</span>. This is the L<sub>∞</sub> distance from the example to the decision '
             'boundary.</li>'
             '<li><strong>Check.</strong> For <span class="m">ε = 0.5</span> the worst-case change is '
             '<span class="m">x\' = (1.5, 1.5, 0.5)</span>: <span class="m">s = 3 − 1.5 + 1.5 − 4 = −1</span>. The decision '
             'turns to "harmless". For <span class="m">ε = 1/3</span> the score is exactly zero.</li></ol>'
             '<p>The lesson for the defender: if an example lies <span class="m">0.33</span> from the boundary, a change '
             'that small can flip the decision. Robustness is measured by how large these distances are across a '
             'dataset.</p>'),
            'One defense is <strong>adversarial training</strong>: during training, altered examples generated from the '
            'model\'s own weak spots are added to the training set with their correct labels, and the model learns to be '
            'stable against such changes. The price is longer training and often slightly lower accuracy on clean data. To '
            'say that a defense is sturdy it must be tested against an <em>adapting</em> attacker; showing a result against '
            'one known attack is not enough.',
            ('hata', '<p>Counting accuracy on the test set as robustness. A model that is 99% correct on clean examples can '
             'be badly wrong after a small shift in each feature; in the example above the distance to the boundary is '
             'only 0.33. Robustness is measured separately: reported as accuracy on altered inputs or as distance to the '
             'boundary.</p>'),
        ]),
    ],
    ozet=[
        'What sets AI in cybersecurity apart is the adversarial setting: with an adapting attacker on the other side the '
        'data distribution does not stay fixed, and a model faces two exams, ordinary conditions and an attacker.',
        'Because attacks are rare, accuracy misleads; the base rate, recall and false alarm rate together decide how '
        'trustworthy the alarms are (in the example, 99% recall gave only 9% precision).',
        'Signature-based detection catches the known with few false alarms; anomaly-based detection can catch the new but '
        'may raise many false alarms; the threshold is the dial of that trade.',
        'A simple anomaly model computes z-scores from the mean and standard deviation of normal data; it must allow for '
        'normal behavior changing and for an attacker staying below the threshold.',
        'Adversarial examples target inputs near the decision boundary; robustness is measured by the distance to the '
        'boundary or by accuracy on altered inputs, and adversarial training is one defense.',
    ],
    sorular=[
        ('On a network carrying 100,000 connections a day, the attack rate is 0.5%, the detector\'s recall is 90% and its '
         'false alarm rate 2%. How many alarms are raised and what is the precision?',
         'There are 500 attacks, TP = <span class="m">0.90 · 500 = 450</span>, FN = 50. There are 99,500 normal connections; '
         'FP = <span class="m">0.02 · 99,500 = 1990</span>. The number of alarms is <span class="m">450 + 1990 = 2440</span>. '
         'Precision is <span class="m">450 / 2440 ≈ 0.18</span>: about 18% of the alarms are real attacks.'),
        ('The normal hourly counts of a server are <span class="m">10, 12, 14, 12</span>. New hours bring 15 and 17. '
         'Which raises an alarm at threshold <span class="m">T = 3</span>?',
         '<span class="m">μ = 12</span>, <span class="m">Σ(x − μ)<sup>2</sup> = 8</span>, '
         '<span class="m">σ = √(8/4) = √2 ≈ 1.41</span>. For 15, <span class="m">z = 3 / 1.41 ≈ 2.12</span>: no alarm. '
         'For 17, <span class="m">z = 5 / 1.41 ≈ 3.54</span>: an alarm.'),
        ('A linear classifier has <span class="m">w = (1, −2, 2)</span>, <span class="m">b = −1</span>, '
         '<span class="m">x = (3, 1, 1)</span>. What is the score? How large an ε flips the decision?',
         '<span class="m">s = 3 − 2 + 2 − 1 = 2</span>, positive. <span class="m">Σ|w<sub>j</sub>| = 1 + 2 + 2 = 5</span>. '
         'Flipping the decision needs <span class="m">5ε ≥ 2</span>: <span class="m">ε = 0.4</span>. With '
         '<span class="m">ε = 0.2</span> the score drops by at most 1, to 1, and the decision stays.'),
        ('A team says "our model is 99.9% accurate"; the attack rate is 0.1%. Why should this number not impress us?',
         'A model that calls every connection "normal" is just as accurate (99.9%) yet catches no attack (recall 0). A '
         'reliable evaluation gives precision, recall and the false alarm rate together.'),
        ('An anomaly detection system works well on the network it was trained on, but a year later false alarms rise. Give '
         'two possible causes and remedies.',
         'First, concept drift: network behavior changed (new applications, working hours) and the old "normal" is no '
         'longer normal; the remedy is to retrain on new data and monitor the drift. Second, the feature distribution has '
         'shifted because the attacker or the environment changed; the remedy is again refreshing the model and using '
         'contextual features.'),
        ('An analyst spends 5 minutes per alarm and has 6 hours a day for reviewing alarms. Up to what alarm volume can '
         'they look at every alarm? What can be done for the detector above with 1% false alarms (10,980 alarms)?',
         '6 hours = 360 minutes; <span class="m">360 / 5 = 72</span> alarms. 10,980 alarms is far beyond that. Remedies: '
         'lower the false alarm rate, rank alarms by score and look only at the top, group similar alarms, and filter '
         'low-risk ones automatically.'),
    ],
    ileri=[
        'C. Chio and D. Freeman, <em>Machine Learning and Security</em> (O\'Reilly, 2018): shows machine learning for '
        'intrusion detection, malware and phishing with code examples.',
        'R. Sommer and V. Paxson, "Outside the Closed World: On Using Machine Learning for Network Intrusion Detection" '
        '(IEEE Symposium on Security and Privacy, 2010): discusses why anomaly-based detection is hard and what false '
        'alarms cost.',
        'I. Goodfellow, J. Shlens and C. Szegedy, "Explaining and Harnessing Adversarial Examples" (ICLR, 2015): explains '
        'adversarial examples through linear models.',
    ],
)
