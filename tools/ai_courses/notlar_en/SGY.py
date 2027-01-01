# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 38 lecture notes, AI in Cybersecurity: base rates and false alarms, anomaly-based detection, robustness to adversarial examples, with worked examples.',
    lead=('Every day a million connections pass through an organization\'s gateway, and only about a thousand of them are '
          'attacks. No one can inspect every connection, so a model does the inspecting and passes anything suspicious on '
          'to an analyst. If the model raises too many false alarms, the analyst stops reading them, and an attacker who '
          'learns what the model looks for can adjust their behavior to slip past it. These notes introduce the course '
          'and work through its three core ideas with small examples you can compute by hand: the arithmetic of searching '
          'for rare events, anomaly-based detection, and the fact that a model can be deliberately fooled. The perspective '
          'throughout is defensive: detecting attacks and measuring robustness.'),
    ciktilar=[
        ('The threat setting', 'Explain what makes modeling different in this field: because an attacker on the other side '
                               'keeps adapting, the data distribution does not stay fixed.'),
        ('Base rate', 'Compute the probability that an alarm is a real attack (the precision) from the attack rate, the '
                      'recall and the false alarm rate.'),
        ('Anomaly detection', 'Estimate a mean and standard deviation from normal behavior, compute the z-score of a new '
                              'observation, and explain how the threshold trades false alarms against misses.'),
        ('Robustness', 'Compute how a small, bounded change can flip the decision of a linear classifier, and interpret '
                       'the distance to the decision boundary as a measure of robustness.'),
        ('Where the course fits', 'Explain how AI in cybersecurity differs from machine learning, explainable AI, '
                                'biometrics and data mining.'),
    ],
    giris=[
        'Machine learning courses start from the assumption that the training data and the data the model will see '
        'tomorrow come from the same distribution. In security this assumption is violated head-on. On the other side '
        'is someone trying to work out how the model operates, to behave in ways it will not catch and, if necessary, to '
        'fool it outright. Every security model therefore has to pass two tests: how well it works under ordinary '
        'conditions, and how well it holds up against an attacker.',
        'The second distinctive feature is that attacks are rare; the vast majority of connections on a network are '
        'harmless. This makes familiar measures such as accuracy useless and forces us to rely on precision, recall and '
        'the false alarm rate instead. The first core section of this note works out that arithmetic.',
        ('h3', 'Two separate questions'),
        'The course looks in two directions. The first is <strong>AI for security</strong>, where models serve as '
        'defensive tools for intrusion detection, malware classification, and phishing and fraud detection. The second '
        'is <strong>the security of AI</strong>, the risk that a model itself is subverted through adversarial examples, '
        'data poisoning or prompt injection. Of the three core sections in this note, the first two belong to the first '
        'direction and the third to the second. Throughout, the aim is to measure and improve from the defender\'s point '
        'of view; attack methods appear only as a way of testing how sturdy a defense is, in an isolated and authorized '
        'lab.',
    ],
    cekirdek=[
        dict(baslik='Searching for rare events: base rate and false alarms', govde=[
            'In intrusion detection the positive class (attack) is very rare, and on such data accuracy tells us nothing: '
            'a model that labels every connection "normal" is almost always right. Instead we read three numbers together: '
            'the attack rate (the base rate), the recall (the fraction of attacks that are caught) and the false alarm rate '
            '(the fraction of normal connections that trigger an alarm by mistake). Together they determine the probability '
            'that an alarm is a real attack, which is the precision.',
            ('tanim', 'False alarm rate and precision', '<p><strong>False alarm rate</strong> = FP / (FP + TN), the fraction '
             'of normal events that trigger an alarm. <strong>Precision</strong> = TP / (TP + FP), the fraction of alarms '
             'that are real attacks. Here TP (true positives) counts attacks that trigger an alarm, FP (false positives) normal '
             'events that do, TN (true negatives) normal events that do not, and FN (false negatives) the attacks that are '
             'missed. When the base rate is low, even a false alarm rate that looks small makes most alarms '
             'false. By Bayes\' rule, <span class="m">P(attack | alarm) = R·p / (R·p + F·(1 − p))</span>, where '
             '<span class="m">p</span> is the base rate, <span class="m">R</span> the recall and <span class="m">F</span> '
             'the false alarm rate.</p>'),
            ('ornek', 'A million connections a day', '<p>Each day <span class="m">1,000,000</span> connections pass through a '
             'gateway, and <span class="m">0.1%</span> of them, <span class="m">1000</span>, are attacks. A detector has a '
             'recall of <span class="m">99%</span> and a false alarm rate of <span class="m">1%</span>, which at first sight '
             'looks excellent.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Attacks.</strong> TP = <span class="m">0.99 · 1000 = 990</span> and FN = '
             '<span class="m">1000 − 990 = 10</span>.</li>'
             '<li><strong>Normal connections.</strong> There are <span class="m">1,000,000 − 1000 = 999,000</span>, so '
             'FP = <span class="m">0.01 · 999,000 = 9990</span> and TN = <span class="m">989,010</span>.</li>'
             '<li><strong>Number of alarms.</strong> <span class="m">990 + 9990 = 10,980</span> alarms in total.</li>'
             '<li><strong>Precision.</strong> <span class="m">990 / 10,980 ≈ 0.09</span>, so roughly nine out of every ten '
             'alarms are false.</li>'
             '<li><strong>Accuracy.</strong> <span class="m">(990 + 989,010) / 1,000,000 = 99%</span>. A model that does '
             'nothing and labels everything "normal" has an accuracy of <span class="m">99.9%</span>, so on accuracy this '
             'detector actually does worse.</li></ol>'
             '<p>If the false alarm rate is cut tenfold to <span class="m">0.1%</span>, FP = 999, the number of alarms drops '
             'to <span class="m">1989</span> and the precision rises to <span class="m">990 / 1989 ≈ 0.50</span>. The '
             'detector is no better at finding attacks than before; only the false alarm rate has fallen, yet the precision '
             'is more than five times higher.</p>'),
            'In practice this arithmetic matters because an analyst can only review so many alarms a day. At five minutes '
            'per alarm, 1989 alarms add up to about 166 hours of work, and 10,980 alarms are a backlog nobody could ever '
            'clear. Security teams therefore choose a model not only by its recall but also by the <em>alarm load it '
            'produces</em>, and they rank alarms by score and review only those at the top.',
            ('hata', '<p>Reading "99% recall and 1% false alarms" as "99% of the alarms are correct". The two figures have '
             'different denominators: recall is a fraction of the attacks, the false alarm rate a fraction of the normal '
             'connections. The fraction of alarms that are correct depends on the base rate, and with the 0.1% base rate '
             'above it came out at only 9%.</p>'),
        ]),
        dict(baslik='Anomaly-based detection', govde=[
            'There are two classic approaches to intrusion detection. <strong>Signature-based</strong> detection looks for '
            'traces of known attacks, such as a particular byte sequence or a known domain name; it produces few false '
            'alarms but is blind to new attacks. <strong>Anomaly-based</strong> detection learns what normal behavior looks '
            'like and flags anything that deviates strongly from it; it can catch attacks never seen before, but it also '
            'flags anything unusual, including harmless activity.',
            ('tablo', ['', 'Signature-based', 'Anomaly-based'],
             [['<strong>What it knows</strong>', 'known attacks', 'normal behavior'],
              ['<strong>New attack</strong>', 'misses it', 'may catch it'],
              ['<strong>False alarms</strong>', 'few', 'can be many'],
              ['<strong>Needs labels?</strong>', 'yes, attack samples', 'no, only normal data']]),
            'The simplest anomaly model estimates a mean and a standard deviation from normal behavior and checks how many '
            'standard deviations a new observation lies from the mean. This distance is called the <strong>z-score</strong>.',
            ('tanim', 'z-score', '<span class="m">z = (x − μ) / σ</span>, where <span class="m">μ</span> is the mean and '
             '<span class="m">σ</span> the standard deviation of the normal data. We choose a threshold <span class="m">T</span> '
             'and raise an alarm whenever <span class="m">|z| &gt; T</span>. If the data are roughly bell-shaped, '
             '<span class="m">|z| &gt; 3</span> occurs for about 0.27% of normal observations.'),
            ('ornek', 'Connections per hour', '<p>On a normal day a server records eight hourly counts, in hundreds of '
             'connections: <span class="m">4, 6, 5, 7, 5, 6, 4, 5</span>. New hours then come in with the values 6, 8, 9 '
             'and 12. The threshold is <span class="m">T = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> <span class="m">μ = 42 / 8 = 5.25</span>.</li>'
             '<li><strong>Standard deviation.</strong> The sum of squared deviations is '
             '<span class="m">Σ(x − μ)<sup>2</sup> = 7.5</span>, so <span class="m">σ = √(7.5 / 8) = √0.9375 ≈ 0.97</span>.</li>'
             '<li><strong>z-scores.</strong> For 6, <span class="m">(6 − 5.25)/0.97 ≈ 0.77</span>; for 8, '
             '<span class="m">≈ 2.84</span>; for 9, <span class="m">≈ 3.87</span>; and for 12, '
             '<span class="m">≈ 6.97</span>.</li>'
             '<li><strong>Decision.</strong> With <span class="m">T = 3</span>, only 9 and 12 trigger an alarm. Lowering the '
             'threshold to <span class="m">2.5</span> adds 8 as well: more deviations are caught, but more of the normal '
             'fluctuation turns into alarms too.</li></ol>'
             '<p>The threshold is the dial that sets the balance between false alarms and misses. A quick calculation shows '
             'the scale of the load: with <span class="m">|z| &gt; 3</span>, one quantity measured every hour (8760 hours a year) can be expected to '
             'produce about <span class="m">0.0027 · 8760 ≈ 24</span> false alarms a year, and if 1000 such quantities are '
             'monitored, that comes to '
             'about 65 false alarms a day.</p>'),
            'Because the model is simple, its limitations are easy to see. If normal behavior is not bell-shaped, or if it '
            'changes over the day (night differs from day), the z-score is misleading. An attacker can also choose a "low '
            'and slow" pattern that stays within the normal range; in the example above, activity kept below 800 connections per hour '
            'never triggers an alarm. Real systems therefore add context such as the hour of the day, work with many '
            'features, and retrain the model regularly on fresh data; when the data changes over time and makes a model out of '
            'date, this is called <em>concept drift</em>.',
            ('hata', '<p>Equating anomalous with malicious. A software update, a new marketing campaign or a busy working '
             'day is unusual too. An anomaly model answers "how unusual is this?", not "how harmful is this?", and the gap '
             'between the two questions has to be closed by an analyst or a second model.</p>'),
        ]),
        dict(baslik='Adversarial examples and robustness', govde=[
            'In the second direction, the model itself becomes the target. An <em>adversarial example</em> is an input '
            'altered by a small, carefully chosen change that flips the model\'s decision. In images the change can be '
            'invisible; in domains such as malware or email, the altered input must still be a valid file or message that '
            'does its job, which limits the attacker\'s room for maneuver. The defender\'s question is how much change it '
            'takes to push an input into another class, and the answer is the model\'s <em>robustness</em>.',
            'The idea is easiest to see in a linear classifier. The model computes a score <span class="m">s = w · x + b</span> '
            'and outputs "malicious" if <span class="m">s &gt; 0</span>. If each feature may move by at most '
            '<span class="m">ε</span> (an L<sub>∞</sub> bound), the change that lowers the score the most is to shift every '
            'feature against the sign of its weight, and the score can change by at most '
            '<span class="m">ε · Σ|w<sub>j</sub>|</span>.',
            ('ornek', 'Distance to the decision boundary', '<p>Consider a malware classifier with three features, '
             '<span class="m">w = (2, −1, 3)</span> and <span class="m">b = −4</span>, and a file with features '
             '<span class="m">x = (2, 1, 1)</span>. (The values are illustrative.)</p>'
             '<ol class="nt-steps">'
             '<li><strong>Score.</strong> <span class="m">s = 2·2 + (−1)·1 + 3·1 − 4 = 2</span>, which is positive, so the '
             'file is flagged as "malicious".</li>'
             '<li><strong>Largest possible effect.</strong> <span class="m">Σ|w<sub>j</sub>| = 2 + 1 + 3 = 6</span>, so moving '
             'each feature by at most <span class="m">ε</span> changes the score by at most <span class="m">6ε</span>.</li>'
             '<li><strong>Smallest ε that flips the decision.</strong> Setting <span class="m">6ε = 2</span> gives '
             '<span class="m">ε = 1/3 ≈ 0.33</span>. This is the L<sub>∞</sub> distance from the example to the decision '
             'boundary.</li>'
             '<li><strong>Check.</strong> For <span class="m">ε = 0.5</span> the worst-case input is '
             '<span class="m">x\' = (1.5, 1.5, 0.5)</span>, with <span class="m">s = 3 − 1.5 + 1.5 − 4 = −1</span>, so the '
             'decision flips to "harmless". For <span class="m">ε = 1/3</span> the score is exactly zero.</li></ol>'
             '<p>The lesson for the defender is that if an example lies <span class="m">0.33</span> from the boundary, a '
             'change of that size is enough to flip the decision. Robustness is measured by how large these distances are '
             'across a dataset.</p>'),
            'One defense is <strong>adversarial training</strong>: altered examples that exploit the model\'s own weak spots '
            'are generated during training and added to the training set with their correct labels, so the model learns to '
            'stay stable under such changes. The price is longer training and, often, slightly lower accuracy on clean '
            'data. A defense can be called sturdy only after it has been tested against an <em>adaptive</em> attacker; good '
            'results against one known attack are not enough.',
            ('hata', '<p>Mistaking test-set accuracy for robustness. A model that is 99% correct on clean examples can go '
             'badly wrong after a small shift in each feature; in the example above the distance to the boundary was only '
             '0.33. Robustness has to be measured separately and reported either as accuracy on altered inputs or as '
             'distance to the boundary.</p>'),
        ]),
    ],
    ozet=[
        'What sets AI in cybersecurity apart is the adversarial setting: an attacker on the other side keeps adapting, so '
        'the data distribution does not stay fixed, and every model faces two tests, ordinary conditions and an attacker.',
        'Because attacks are rare, accuracy is misleading; the base rate, recall and false alarm rate together determine '
        'how far the alarms can be trusted (in the example, 99% recall gave a precision of only 9%).',
        'Signature-based detection catches known attacks with few false alarms; anomaly-based detection can catch new ones '
        'but may raise many false alarms, and the threshold is the dial that sets this balance.',
        'A simple anomaly model computes z-scores from the mean and standard deviation of normal data; it has to allow for '
        'normal behavior changing over time and for attackers who stay below the threshold.',
        'Adversarial examples exploit inputs that lie close to the decision boundary; robustness is measured by the '
        'distance to the boundary or by accuracy on altered inputs, and adversarial training is one defense.',
    ],
    sorular=[
        ('A network carries 100,000 connections a day, the attack rate is 0.5%, and the detector has a recall of 90% and a '
         'false alarm rate of 2%. How many alarms are raised, and what is the precision?',
         'There are 500 attacks, so TP = <span class="m">0.90 · 500 = 450</span> and FN = 50. There are 99,500 normal '
         'connections, so FP = <span class="m">0.02 · 99,500 = 1990</span>. The number of alarms is <span class="m">450 + 1990 = 2440</span>, '
         'and the precision is <span class="m">450 / 2440 ≈ 0.18</span>: only about 18% of the alarms are real attacks.'),
        ('A server\'s normal hourly counts are <span class="m">10, 12, 14, 12</span>, and new hours bring 15 and 17. Which '
         'of them triggers an alarm with threshold <span class="m">T = 3</span>?',
         '<span class="m">μ = 12</span>, <span class="m">Σ(x − μ)<sup>2</sup> = 8</span> and '
         '<span class="m">σ = √(8/4) = √2 ≈ 1.41</span>. For 15, <span class="m">z = 3 / 1.41 ≈ 2.12</span>, so there is '
         'no alarm; for 17, <span class="m">z = 5 / 1.41 ≈ 3.54</span>, which triggers one.'),
        ('A linear classifier has <span class="m">w = (1, −2, 2)</span> and <span class="m">b = −1</span>, and the input is '
         '<span class="m">x = (3, 1, 1)</span>. What is the score, and how large must ε be to flip the decision?',
         '<span class="m">s = 3 − 2 + 2 − 1 = 2</span>, which is positive, and <span class="m">Σ|w<sub>j</sub>| = 1 + 2 + 2 = 5</span>. '
         'Flipping the decision requires <span class="m">5ε ≥ 2</span>, that is, <span class="m">ε = 0.4</span>. With '
         '<span class="m">ε = 0.2</span> the score can drop by at most 1, to 1, so the decision stands.'),
        ('A team claims "our model is 99.9% accurate", and the attack rate is 0.1%. Why should this figure not impress us?',
         'A model that labels every connection "normal" is just as accurate (99.9%) but catches no attacks at all (recall '
         '0). A trustworthy evaluation reports precision, recall and the false alarm rate together.'),
        ('An anomaly detection system works well on the network it was trained on, but a year later its false alarms have '
         'increased. Give two possible causes and how to deal with them.',
         'The first is concept drift: the network\'s behavior has changed (new applications, different working hours), so '
         'the old "normal" is no longer normal; the remedy is to retrain on recent data and monitor the drift. The second '
         'is a change in how the data is collected (a new sensor, a different log format); the remedy is to fix the '
         'feature extraction and measure normal behavior again.'),
        ('An analyst spends 5 minutes on each alarm and has 6 hours a day for reviewing alarms. How many alarms a day can '
         'they review in full? What can be done about the detector above with 1% false alarms (10,980 alarms)?',
         '6 hours is 360 minutes, and <span class="m">360 / 5 = 72</span> alarms. 10,980 alarms is far beyond that. '
         'Possible remedies are to lower the false alarm rate, rank the alarms by score and review only the top ones, '
         'group similar alarms together, and filter out low-risk alarms automatically.'),
    ],
    ileri=[
        'C. Chio and D. Freeman, <em>Machine Learning and Security</em> (O\'Reilly, 2018): presents machine learning for '
        'intrusion detection, malware and phishing with code examples.',
        'R. Sommer and V. Paxson, "Outside the Closed World: On Using Machine Learning for Network Intrusion Detection" '
        '(IEEE Symposium on Security and Privacy, 2010): discusses why anomaly-based detection is hard and what false '
        'alarms cost.',
        'I. Goodfellow, J. Shlens and C. Szegedy, "Explaining and Harnessing Adversarial Examples" (ICLR, 2015): explains '
        'adversarial examples by way of linear models.',
    ],
)
