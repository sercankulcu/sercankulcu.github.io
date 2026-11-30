# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 15 lecture notes: the question, history and core concepts of Explainable '
             'AI and AI Ethics; Shapley values and counterfactual explanations, measuring fairness across groups, why '
             'fairness metrics conflict; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A bank rejects your loan application and the only reason it gives is "our model did not approve it". Which piece '
          'of information decided it, what would have had to change for the answer to flip, and does the same model look at '
          'applicants from another neighborhood in the same way? This course asks these three questions: explaining a '
          'decision, measuring whether decisions are spread fairly across groups, and choosing among metrics that can '
          'contradict each other. These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('Kinds of explanation', 'Tell interpretable models, black-box models, local and global explanations apart with '
                                 'examples.'),
        ('Shapley values', 'Compute the Shapley values of a small three-feature model by hand by walking through all '
                           'orderings, and check that they add up.'),
        ('Counterfactuals', 'Find the smallest change that flips a decision for a linear score and present it as a path '
                            'to approval.'),
        ('Fairness metrics', 'Compute selection rate, recall and false positive rate per group from confusion matrices; '
                             'show with base rates why the metrics cannot all hold together.'),
        ('Place of the course', 'State what separates this course from machine learning, data science, cybersecurity and '
                                'expert systems.'),
    ],
    giris=[
        'In machine learning, success is usually measured by one number, such as accuracy. A model that predicts correctly '
        'can still be unacceptable: if nobody can understand its decisions, if it makes systematically more errors on some '
        'groups, or if nobody is responsible for what it decides. This course takes seriously two questions that accuracy '
        'does not answer: "why did the model decide this?" and "whom can this decision harm, and how?"',
        'The first question is technical and has two routes. On the first, an <strong>interpretable</strong> model is '
        'chosen from the start: a small decision tree or a linear model can be read directly. On the second, the model '
        'stays a <strong>black box</strong> (a deep network, a tree ensemble) and its behavior is explained afterwards. An '
        'explanation of one prediction is <em>local</em>; an explanation of the model\'s overall behavior is <em>global</em>.',
        'The second question is as social as it is technical. Measuring something measurable (error rates across groups) is '
        'not the same as deciding what counts as fair (which metric, which threshold). The course teaches the first with '
        'numbers and says openly that the second is a value judgement. A good audit answers both together: explanation, '
        'fairness measurement and documentation (the model card) are parts of one piece of work.',
        ('h3', 'How this differs from machine learning'),
        'Training and evaluating a model is learned in <a href="Chapter_03_Machine_Learning.html">Machine Learning</a>. '
        'Here the model is taken as given and examined through an outside lens: what does the decision rest on, on whom do '
        'its errors pile up, who will audit it? That is why the course reuses tools such as the confusion matrix, but '
        'reads every number as tied to a group and to people.',
    ],
    cekirdek=[
        dict(baslik='Explaining one prediction: Shapley values and counterfactuals', govde=[
            'A credit model gives an applicant a 35 percent chance of approval; the average over all applicants is 50 '
            'percent. Which features account for the 15-point drop? The <strong>Shapley value</strong> answers this with '
            'an idea from game theory: the features are players on a team and the difference in the prediction is the '
            'payoff to be shared. A feature\'s share is the average of what it adds to the prediction when it joins the '
            'others <em>in every possible order</em>.',
            ('tanim', 'Shapley value', '<span class="m">v(S)</span> is the prediction when only the features in '
             '<span class="m">S</span> are fixed at the applicant\'s values and the rest are filled in with the data '
             'average. The Shapley value of feature <span class="m">i</span> is the average change it produces when added '
             'to the features before it, over all orderings: '
             '<span class="m">φ<sub>i</sub> = average [ v(S ∪ {i}) − v(S) ]</span>. Additivity: '
             '<span class="m">Σ φ<sub>i</sub> = v(all) − v(∅)</span>.'),
            ('ornek', 'The share of three features', '<p>Features: debt ratio (D), income (I), credit history (H). The '
             'applicant\'s prediction is <span class="m">v(D,I,H) = 0.35</span>; with nothing known the average is '
             '<span class="m">v(∅) = 0.50</span>. The other values (illustrative): '
             '<span class="m">v(D) = 0.30</span>, <span class="m">v(I) = 0.55</span>, <span class="m">v(H) = 0.45</span>, '
             '<span class="m">v(D,I) = 0.40</span>, <span class="m">v(D,H) = 0.25</span>, '
             '<span class="m">v(I,H) = 0.55</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Orderings.</strong> Three features can be added in 3! = 6 orders. In each order a feature\'s '
             'contribution is the <span class="m">v</span> after it is added minus the <span class="m">v</span> before. '
             'For the order D, I, H: D contributes <span class="m">0.30 − 0.50 = −0.20</span>; I contributes '
             '<span class="m">0.40 − 0.30 = +0.10</span>; H contributes <span class="m">0.35 − 0.40 = −0.05</span>.</li>'
             '<li><strong>Contributions in all six orders.</strong>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Order</th><th>D</th><th>I</th><th>H</th>'
             '</tr></thead><tbody>'
             '<tr><td>D, I, H</td><td>−0.20</td><td>+0.10</td><td>−0.05</td></tr>'
             '<tr><td>D, H, I</td><td>−0.20</td><td>+0.10</td><td>−0.05</td></tr>'
             '<tr><td>I, D, H</td><td>−0.15</td><td>+0.05</td><td>−0.05</td></tr>'
             '<tr><td>I, H, D</td><td>−0.20</td><td>+0.05</td><td>0.00</td></tr>'
             '<tr><td>H, D, I</td><td>−0.20</td><td>+0.10</td><td>−0.05</td></tr>'
             '<tr><td>H, I, D</td><td>−0.20</td><td>+0.10</td><td>−0.05</td></tr>'
             '</tbody></table></div></li>'
             '<li><strong>Average.</strong> <span class="m">φ<sub>D</sub> = −1.15/6 ≈ −0.19</span>; '
             '<span class="m">φ<sub>I</sub> = 0.50/6 ≈ +0.08</span>; <span class="m">φ<sub>H</sub> = −0.25/6 ≈ −0.04</span>.</li>'
             '<li><strong>Check.</strong> <span class="m">−0.19 + 0.08 − 0.04 = −0.15 = 0.35 − 0.50</span>. The shares '
             'divide the difference exactly.</li></ol>'
             '<p>Reading: the debt ratio pulls the approval probability down by about 19 points, income pushes it up by 8, '
             'and credit history pulls it down by 4. Telling the applicant "your rejection is mainly due to your debt '
             'ratio" is grounded this way.</p>'),
            'With <span class="m">n</span> features there are <span class="m">n!</span> orderings, so the exact computation '
            'quickly becomes impossible; SHAP therefore computes Shapley values for special structures such as tree models '
            'by clever shortcuts, or approximately by sampling. For the same reason, calling the result "exact" is a mistake.',
            ('h3', 'Counterfactual explanations'),
            'For the applicant the most useful question is often "what would have had to change for me to be approved?" A '
            '<em>counterfactual explanation</em> finds the smallest change that flips the decision and points to a path to '
            'approval.',
            ('ornek', 'The smallest change that flips the decision', '<p>A linear score (illustrative): '
             '<span class="m">s = 0.04 · i − 5 · d</span>, where <span class="m">i</span> is income (thousands) and '
             '<span class="m">d</span> is the debt ratio. The loan is approved if <span class="m">s ≥ 0</span>. The '
             'applicant has <span class="m">i = 40</span>, <span class="m">d = 0.5</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Decision.</strong> <span class="m">s = 0.04 · 40 − 5 · 0.5 = 1.6 − 2.5 = −0.9</span>: rejected.</li>'
             '<li><strong>Only the debt ratio changes.</strong> <span class="m">1.6 − 5d ≥ 0</span> gives '
             '<span class="m">d ≤ 0.32</span>.</li>'
             '<li><strong>Only income changes.</strong> <span class="m">0.04 i − 2.5 ≥ 0</span> gives '
             '<span class="m">i ≥ 62.5</span>.</li>'
             '<li><strong>Both change.</strong> With <span class="m">i = 50</span>, <span class="m">2.0 − 5d ≥ 0</span> '
             'gives <span class="m">d ≤ 0.40</span>.</li></ol>'
             '<p>Three paths can be offered to the applicant. Which one is realistic depends on the context: features that '
             'cannot be changed, such as age, are not used in the advice.</p>'),
            ('hata', '<p>Taking a Shapley value, or a feature contribution, as evidence of <em>causation</em>. The share above '
             'describes how the model divides its prediction; it does not say whether lowering the debt ratio in the real '
             'world would make the borrower any more creditworthy. Explanation methods are also approximations and can '
             'mislead.</p>'),
        ]),
        dict(baslik='Measuring fairness across groups', govde=[
            'A model can have high average accuracy while its errors pile up on one group. The first job of a fairness '
            'analysis is to split errors and decisions by the <strong>protected attribute</strong> (gender, age, region, '
            'for example) and compare. The course\'s three metrics are:',
            ('tanim', 'Three group metrics', '<p><strong>Demographic parity:</strong> the rate of favorable decisions '
             '(approval) should be equal across groups. <strong>Equal opportunity:</strong> among those who truly deserve '
             'it, the approval rate (recall) should be equal. <strong>Calibration (equal precision):</strong> of those '
             'approved, the share who truly deserve it should be equal across groups.</p>'),
            ('ornek', 'Confusion matrices of two groups', '<p>Two groups of 200 applicants each (the values are '
             'illustrative). "Positive" means the person will repay the loan; if the model approves, the prediction is '
             'positive.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Group</th><th>TP</th><th>FP</th><th>FN</th>'
             '<th>TN</th></tr></thead><tbody>'
             '<tr><td>A</td><td>80</td><td>20</td><td>40</td><td>60</td></tr>'
             '<tr><td>B</td><td>45</td><td>15</td><td>55</td><td>85</td></tr>'
             '</tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Selection rate.</strong> A: <span class="m">(80 + 20)/200 = 0.50</span>; B: '
             '<span class="m">(45 + 15)/200 = 0.30</span>. Ratio <span class="m">0.30/0.50 = 0.60</span>.</li>'
             '<li><strong>Recall</strong> (equal opportunity). A: <span class="m">80/(80 + 40) ≈ 0.67</span>; B: '
             '<span class="m">45/(45 + 55) = 0.45</span>. The gap is about 0.22.</li>'
             '<li><strong>False positive rate.</strong> A: <span class="m">20/(20 + 60) = 0.25</span>; B: '
             '<span class="m">15/(15 + 85) = 0.15</span>.</li>'
             '<li><strong>Precision</strong> (calibration). A: <span class="m">80/100 = 0.80</span>; B: '
             '<span class="m">45/60 = 0.75</span>.</li>'
             '<li><strong>Accuracy.</strong> A: <span class="m">140/200 = 0.70</span>; B: '
             '<span class="m">130/200 = 0.65</span>.</li></ol>'
             '<p>Reading: group B\'s approval rate is only 60 percent of A\'s. Of the B applicants who deserve a loan only 45 '
             'percent get one; in A the figure is 67 percent. The "80 percent rule" known from US hiring practice treats a '
             'ratio of selection rates below 0.80 as a warning sign; here the ratio is 0.60. Precision, on the other hand, '
             'is close in the two groups (0.80 and 0.75).</p>'),
            'The same model on the same data looks different depending on the metric: by precision it is close to fair, by '
            'recall it is clearly unfair. A report is therefore not a single "fairness score" but a table across groups '
            'and an explanation of why each metric was chosen.',
            ('h3', 'Reducing bias'),
            'When a disparity is found there are three stages at which to intervene: <em>pre-processing</em> (reweighting '
            'or balancing the data), <em>in-processing</em> (adding a fairness constraint to the loss) and '
            '<em>post-processing</em> (adjusting the decision threshold per group). Every intervention that fixes one thing '
            'can disturb another metric or accuracy, so the result must be measured again.',
            ('hata', '<p>Believing that dropping the protected attribute (gender, race) from the data makes a model fair. '
             'Proxy features such as postal code, school or name can carry the same information. Fairness is measured not by '
             'whether the attribute is in the model but by how decisions are distributed across groups, and for that the '
             'attribute has to be available in the evaluation data.</p>'),
        ]),
        dict(baslik='Why fairness metrics conflict', govde=[
            'The previous section had three metrics. It would be nice to satisfy all of them at once, but most of the time '
            'it is impossible. The reason lies in base rates. The <strong>base rate</strong> is the share of true positives '
            'in a group (for example, the share of people who will repay). When base rates differ between groups, a model '
            'that is not perfect cannot have calibration and equal error rates together. The COMPAS debate was exactly this '
            'conflict: ProPublica pointed to the difference in false positive rates, while the company that produced the '
            'risk score pointed to calibration.',
            ('tanim', 'Base rate and error rates', '<p>With base rate <span class="m">p</span>, precision '
             '<span class="m">P</span> and false negative rate <span class="m">FNR</span>, the false positive rate is '
             '<span class="m">FPR = p/(1 − p) · (1 − P)/P · (1 − FNR)</span>. If two groups have the same '
             '<span class="m">P</span> and <span class="m">FNR</span>, then as long as <span class="m">p</span> differs, '
             '<span class="m">FPR</span> differs too.</p>'),
            ('ornek', 'Same precision, same recall, different false positive rate', '<p>In both groups precision is '
             '<span class="m">P = 0.8</span> and the false negative rate is <span class="m">FNR = 0.2</span>. Group A has 100 '
             'people with base rate 0.5; group B has 100 people with base rate 0.2 (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Group A.</strong> 50 positives, 50 negatives. Recall is 0.8, so TP = 40, FN = 10. The number of '
             'positive predictions is <span class="m">TP/P = 40/0.8 = 50</span>, so FP = 10 and TN = 40. The false positive '
             'rate is <span class="m">10/50 = 0.20</span>.</li>'
             '<li><strong>Group B.</strong> 20 positives, 80 negatives. TP = 16, FN = 4; positive predictions '
             '<span class="m">16/0.8 = 20</span>, FP = 4, TN = 76. The false positive rate is '
             '<span class="m">4/80 = 0.05</span>.</li>'
             '<li><strong>Check with the formula.</strong> A: <span class="m">(0.5/0.5) · (0.2/0.8) · 0.8 = 0.20</span>; '
             'B: <span class="m">(0.2/0.8) · (0.2/0.8) · 0.8 = 0.05</span>. Same as the counts.</li>'
             '<li><strong>Selection rate.</strong> A: <span class="m">50/100 = 0.50</span>; B: '
             '<span class="m">20/100 = 0.20</span>. Demographic parity fails as well.</li></ol>'
             '<p>Precision and recall are equal in the two groups; yet a member of A who will not repay is four times as '
             'likely as a member of B to be approved by mistake. Except for a perfect predictor '
             '(<span class="m">P = 1</span> and <span class="m">FNR = 0</span>), these cannot all be equalized.</p>'),
            'The practical consequence is that choosing a metric is not a mathematical detail but a value judgement. When '
            'a false positive is very costly (wrongful detention, for instance), equal error rates come first; when the '
            'score should "mean the same thing in every group", calibration does. The choice should be made with the '
            'people affected and with domain experts, and written into the model card with its reasons.',
            ('hata', '<p>Concluding that the model is "broken" when one metric fails, or that the work is done once one metric '
             'is satisfied. When base rates differ between groups, violating one of the metrics is mathematically '
             'unavoidable; the real work is to report which one was chosen, why, and what happens to the others. Differences '
             'in base rates are also often the result of past inequality, and that deserves thought before a model scales '
             'it up.</p>'),
        ]),
    ],
    ozet=[
        'Explainability asks "why did the model decide this?" and ethics asks "whom can this decision harm, and who is '
        'responsible?"; accuracy answers neither.',
        'The Shapley value gives a feature\'s contribution as the average of what it adds over all orderings; the '
        'contributions sum to the difference between the prediction and the average, but they are computed approximately '
        'and do not show causation.',
        'A counterfactual explanation finds the smallest change that flips a decision and points the applicant to a way '
        'forward; features that cannot be changed stay out of the advice.',
        'Fairness is computed from confusion matrices group by group: selection rate (demographic parity), recall (equal '
        'opportunity), precision (calibration); dropping the protected attribute is not enough because of proxy features.',
        'When base rates differ, calibration and equal error rates cannot hold together; choosing a metric is a value '
        'judgement and must be documented.',
    ],
    sorular=[
        ('In a two-feature model <span class="m">v(∅) = 0.5</span>, <span class="m">v(a) = 0.6</span>, '
         '<span class="m">v(b) = 0.4</span>, <span class="m">v(a,b) = 0.7</span>. Compute the Shapley values of a and b '
         'and check that they add up.',
         'There are two orders. For a: order a, b gives <span class="m">0.6 − 0.5 = 0.1</span>; order b, a gives '
         '<span class="m">0.7 − 0.4 = 0.3</span>; average <span class="m">φ<sub>a</sub> = 0.2</span>. For b: order a, b '
         'gives <span class="m">0.7 − 0.6 = 0.1</span>; order b, a gives <span class="m">0.4 − 0.5 = −0.1</span>; average '
         '<span class="m">φ<sub>b</sub> = 0</span>. Total <span class="m">0.2 + 0 = 0.2 = 0.7 − 0.5</span>.'),
        ('Score <span class="m">s = 0.04 · i − 5 · d</span>, approved if <span class="m">s ≥ 0</span>. An applicant has '
         '<span class="m">i = 30</span>, <span class="m">d = 0.3</span>. What is the decision? If rejected, what is the '
         'smallest change in income alone, or in the debt ratio alone?',
         '<span class="m">s = 1.2 − 1.5 = −0.3</span>: rejected. Income alone: <span class="m">0.04 i ≥ 1.5</span> gives '
         '<span class="m">i ≥ 37.5</span>. Debt ratio alone: <span class="m">5d ≤ 1.2</span> gives '
         '<span class="m">d ≤ 0.24</span>.'),
        ('In group X, 20 of 50 applicants are approved; in group Y, 48 of 80. Compute the selection rates and their ratio. '
         'What does the 80 percent rule say?',
         'X: <span class="m">20/50 = 0.40</span>; Y: <span class="m">48/80 = 0.60</span>. The ratio is '
         '<span class="m">0.40/0.60 ≈ 0.67</span>, below 0.80: a warning sign that calls for a closer look (it is not '
         'proof of discrimination by itself).'),
        ('In group X, 18 of the 30 people who deserve approval get it; in group Y, 30 of 40. What is the equal opportunity '
         'gap? Which group is disadvantaged?',
         'Recalls: for X <span class="m">18/30 = 0.60</span>, for Y <span class="m">30/40 = 0.75</span>. The gap is 0.15. '
         'Deserving applicants in X are rejected more often, so X is disadvantaged.'),
        ('A team removes the gender column from a hiring model and says the model is now fair with respect to gender. Why '
         'is that not enough, and what should be done?',
         'Features such as school, hobbies or words in the résumé can act as proxies for gender, and the model will still '
         'learn the bias in past hiring. Fairness has to be measured by looking at how decisions are distributed between '
         'women and men (selection rate, recall, false positive rate), and for that the gender information must be kept in '
         'the evaluation data.'),
        ('The base rate is 0.5 in group A and 0.2 in group B; in both groups precision is 0.75 and the false negative '
         'rate is 0.2. Compute the false positive rates with the formula. What does this show?',
         'A: <span class="m">(0.5/0.5) · (0.25/0.75) · 0.8 ≈ 0.267</span>. B: <span class="m">(0.2/0.8) · (0.25/0.75) '
         '· 0.8 ≈ 0.067</span>. Although precision and recall are equal, the false positive rates differ by a factor of '
         'four: when base rates differ, calibration and equal error rates cannot hold together.'),
    ],
    ileri=[
        'C. Molnar, <em>Interpretable Machine Learning</em> (2nd ed., 2022; online): an easy-to-use, example-rich reference '
        'for Shapley values, LIME and counterfactual explanations.',
        'S. Barocas, M. Hardt and A. Narayanan, <em>Fairness and Machine Learning</em> (MIT Press, 2023): a rigorous '
        'treatment of fairness metrics and the conflicts between them.',
        'C. O\'Neil, <em>Weapons of Math Destruction</em> (2016): a read that needs no mathematics, showing the social harm '
        'of algorithmic decisions through real cases.',
    ],
)
