# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 15 lecture notes, Explainable AI and AI Ethics: Shapley values and counterfactual explanations, measuring fairness across groups.',
    lead=('A bank turns down your loan application, and the only reason it offers is "our model did not approve it". Which '
          'piece of information decided the outcome? What would have had to change for the answer to be different? And '
          'does the same model treat applicants from another neighborhood the same way? These are the three questions of '
          'this course: explaining a decision, measuring whether decisions are distributed fairly across groups, and '
          'choosing among metrics that can contradict one another. These notes introduce the course and work through its '
          'three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Kinds of explanation', 'Distinguish interpretable models, black-box models, and local and global explanations, '
                                 'with examples.'),
        ('Shapley values', 'Compute by hand the Shapley values of a small three-feature model by going through every '
                           'ordering, and check that they add up.'),
        ('Counterfactuals', 'Find the smallest change that flips the decision of a linear score, and present it as a path '
                            'to approval.'),
        ('Fairness metrics', 'Compute the selection rate, recall and false positive rate of each group from its confusion '
                             'matrix, and use base rates to show why the metrics cannot all hold at once.'),
        ('Where the course fits', 'Explain what sets this course apart from machine learning, data science, cybersecurity '
                                'and expert systems.'),
    ],
    giris=[
        'Machine learning usually measures success with a single number such as accuracy. Yet a model that makes correct '
        'predictions can still be unacceptable: nobody may be able to understand its decisions, it may make systematically '
        'more errors on some groups, or nobody may be accountable for what it decides. This course takes seriously two '
        'questions that accuracy cannot answer: "why did the model decide this?" and "who could this decision harm, and '
        'how?"',
        'The first question is technical, and there are two ways to approach it. One is to choose an '
        '<strong>interpretable</strong> model from the outset, such as a small decision tree or a linear model that can be '
        'read directly. The other is to leave the model as a <strong>black box</strong> (a deep network, a tree ensemble) '
        'and explain its behavior after the fact. An explanation of a single prediction is <em>local</em>; an explanation '
        'of the model\'s overall behavior is <em>global</em>.',
        'The second question is as much social as technical. Measuring what can be measured (error rates across groups) is '
        'not the same as deciding what counts as fair (which metric, which threshold). The course teaches the first with '
        'numbers and states plainly that the second is a value judgement. A good audit addresses both: explanation, '
        'fairness measurement and documentation are parts of a single job. The documentation usually takes the form of a '
        '<em>model card</em>, which summarizes the model\'s purpose, data, measured results and limits.',
        ('h3', 'How this differs from machine learning'),
        'Training and evaluating a model is the subject of <a href="Chapter_03_Machine_Learning.html">Machine Learning</a>. '
        'Here the model is taken as given and examined from the outside: what does a decision rest on, whom do its errors '
        'fall on, and who will audit it? The course therefore reuses tools such as the confusion matrix, but it reads every '
        'number as belonging to a group and to real people.',
    ],
    cekirdek=[
        dict(baslik='Explaining one prediction: Shapley values and counterfactuals', govde=[
            'A credit model gives an applicant a 35 percent chance of approval, while the average over all applicants is '
            '50 percent. Which features account for the 15-point drop? The <strong>Shapley value</strong> answers this with '
            'an idea from game theory. The features are treated as players on a team, and the change in the prediction is '
            'the payoff they share. Each feature\'s share is the average amount it adds to the prediction when it joins the '
            'others, taken over <em>every possible order</em> of joining.',
            ('tanim', 'Shapley value', '<span class="m">v(S)</span> is the average prediction when only the features in '
             '<span class="m">S</span> are set to the applicant\'s values and the rest take their values from the data. '
             'The Shapley value of feature <span class="m">i</span> is the average change it causes when added to the '
             'features that precede it, taken over all orderings: '
             '<span class="m">φ<sub>i</sub> = average [ v(S ∪ {i}) − v(S) ]</span>, where <span class="m">S</span> is the '
             'set of features that come before <span class="m">i</span> and <span class="m">∅</span> is the empty set. Additivity: '
             '<span class="m">Σ φ<sub>i</sub> = v(all) − v(∅)</span>.'),
            ('ornek', 'The share of three features', '<p>The features are debt ratio (D), income (I) and credit history (H). '
             'The applicant\'s prediction is <span class="m">v(D,I,H) = 0.35</span>, and with nothing known it is the '
             'average, <span class="m">v(∅) = 0.50</span>. The remaining values are illustrative: '
             '<span class="m">v(D) = 0.30</span>, <span class="m">v(I) = 0.55</span>, <span class="m">v(H) = 0.45</span>, '
             '<span class="m">v(D,I) = 0.40</span>, <span class="m">v(D,H) = 0.25</span>, '
             '<span class="m">v(I,H) = 0.55</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Orderings.</strong> Three features can be added in 3! = 6 different orders. In each order, a '
             'feature\'s contribution is the value of <span class="m">v</span> after it is added minus the value of '
             '<span class="m">v</span> before. For the order D, I, H, D contributes <span class="m">0.30 − 0.50 = '
             '−0.20</span>, I contributes <span class="m">0.40 − 0.30 = +0.10</span> and H contributes '
             '<span class="m">0.35 − 0.40 = −0.05</span>.</li>'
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
             '<li><strong>Check.</strong> <span class="m">−0.19 + 0.08 − 0.04 = −0.15 = 0.35 − 0.50</span>, so the shares '
             'account for the whole difference.</li></ol>'
             '<p>In words: the debt ratio lowers the approval probability by about 19 points, income raises it by 8, and '
             'credit history lowers it by 4. This is what justifies telling the applicant that the rejection is mainly due '
             'to the debt ratio.</p>'),
            'With <span class="m">n</span> features there are <span class="m">n!</span> orderings, so exact computation soon '
            'becomes infeasible. SHAP, the widely used explanation method built on these values, therefore uses a fast exact algorithm for tree models and approximates '
            'the values by sampling for models in general. In the second case the result is an estimate.',
            ('h3', 'Counterfactual explanations'),
            'What the applicant usually wants to know is "what would have had to change for me to be approved?" A '
            '<em>counterfactual explanation</em> finds the smallest change that flips the decision and so points to a path '
            'to approval.',
            ('ornek', 'The smallest change that flips the decision', '<p>Take an illustrative linear score '
             '<span class="m">s = 0.04 · i − 5 · d</span>, where <span class="m">i</span> is income in thousands and '
             '<span class="m">d</span> is the debt ratio. The loan is approved if <span class="m">s ≥ 0</span>. The '
             'applicant has <span class="m">i = 40</span> and <span class="m">d = 0.5</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Decision.</strong> <span class="m">s = 0.04 · 40 − 5 · 0.5 = 1.6 − 2.5 = −0.9</span>, so the '
             'application is rejected.</li>'
             '<li><strong>Changing only the debt ratio.</strong> <span class="m">1.6 − 5d ≥ 0</span> gives '
             '<span class="m">d ≤ 0.32</span>.</li>'
             '<li><strong>Changing only income.</strong> <span class="m">0.04 i − 2.5 ≥ 0</span> gives '
             '<span class="m">i ≥ 62.5</span>.</li>'
             '<li><strong>Changing both.</strong> With <span class="m">i = 50</span>, <span class="m">2.0 − 5d ≥ 0</span> '
             'gives <span class="m">d ≤ 0.40</span>.</li></ol>'
             '<p>The applicant can be offered three paths. Which of them is realistic depends on the context, and features '
             'that cannot be changed, such as age, are left out of the advice.</p>'),
            ('hata', '<p>Treating a Shapley value, or any feature contribution, as evidence of <em>causation</em>. The shares '
             'above describe how the model divides up its prediction. They say nothing about whether lowering the debt '
             'ratio in the real world would make the borrower more creditworthy. Explanation methods are also '
             'approximations and can be misleading.</p>'),
        ]),
        dict(baslik='Measuring fairness across groups', govde=[
            'A model can have high average accuracy while its errors are concentrated on one group. The first step of a '
            'fairness analysis is to break errors and decisions down by a <strong>protected attribute</strong> (for '
            'example gender, age or region) and compare the groups. The course uses three metrics:',
            ('tanim', 'Three group metrics', '<p><strong>Demographic parity:</strong> the rate of favorable decisions '
             '(approvals) should be the same in every group. <strong>Equal opportunity:</strong> among people who truly '
             'qualify, the approval rate (recall) should be the same. <strong>Calibration (here in its yes/no form, equal precision):</strong> among '
             'people who are approved, the share who truly qualify should be the same in every group.</p>'),
            ('ornek', 'Confusion matrices of two groups', '<p>Consider two groups of 200 applicants each (the values are '
             'illustrative). "Positive" means the person will repay the loan, and an approval counts as a positive '
             'prediction. TP and TN are the numbers of true positives and true negatives, FP and FN those of false '
             'positives and false negatives.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Group</th><th>TP</th><th>FP</th><th>FN</th>'
             '<th>TN</th></tr></thead><tbody>'
             '<tr><td>A</td><td>80</td><td>20</td><td>40</td><td>60</td></tr>'
             '<tr><td>B</td><td>45</td><td>15</td><td>55</td><td>85</td></tr>'
             '</tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Selection rate.</strong> A: <span class="m">(80 + 20)/200 = 0.50</span>; B: '
             '<span class="m">(45 + 15)/200 = 0.30</span>. The ratio is <span class="m">0.30/0.50 = 0.60</span>.</li>'
             '<li><strong>Recall</strong> (equal opportunity). A: <span class="m">80/(80 + 40) ≈ 0.67</span>; B: '
             '<span class="m">45/(45 + 55) = 0.45</span>. The gap is about 0.22.</li>'
             '<li><strong>False positive rate.</strong> A: <span class="m">20/(20 + 60) = 0.25</span>; B: '
             '<span class="m">15/(15 + 85) = 0.15</span>.</li>'
             '<li><strong>Precision</strong> (calibration). A: <span class="m">80/100 = 0.80</span>; B: '
             '<span class="m">45/60 = 0.75</span>.</li>'
             '<li><strong>Accuracy.</strong> A: <span class="m">140/200 = 0.70</span>; B: '
             '<span class="m">130/200 = 0.65</span>.</li></ol>'
             '<p>Group B is approved at only 60 percent of A\'s rate. Only 45 percent of the B applicants who qualify for a '
             'loan receive one, compared with 67 percent in A. The "80 percent rule" from US hiring practice treats a ratio '
             'of selection rates below 0.80 as a warning sign, and here the ratio is 0.60. Precision, by contrast, is '
             'similar in the two groups (0.80 and 0.75).</p>'),
            'The same model on the same data looks different depending on which metric we use: by precision it is nearly '
            'fair, by recall it is clearly unfair. A fairness report is therefore not a single "fairness score" but a table '
            'broken down by group, together with the reasons each metric was chosen.',
            ('h3', 'Reducing bias'),
            'Once a disparity has been found, there are three stages at which to intervene: <em>pre-processing</em> '
            '(reweighting or rebalancing the data), <em>in-processing</em> (adding a fairness constraint to the loss) and '
            '<em>post-processing</em> (setting a separate decision threshold for each group). Any intervention that fixes '
            'one problem can worsen another metric or the accuracy, so the results must be measured again afterwards.',
            ('hata', '<p>Believing that removing the protected attribute (gender, race) from the data makes a model fair. '
             'Proxy features such as postal code, school or name can carry the same information. Fairness is judged not by '
             'whether the attribute appears in the model but by how decisions are distributed across groups, and measuring '
             'that requires the attribute to be present in the evaluation data.</p>'),
        ]),
        dict(baslik='Why fairness metrics conflict', govde=[
            'The previous section introduced three metrics. It would be convenient to satisfy all of them at once, but in '
            'most cases that is impossible, and the reason lies in base rates. The <strong>base rate</strong> is the share '
            'of actual positives in a group (for example, the share of people who will repay). When base rates differ '
            'between groups, a model that makes any mistaken approvals cannot be calibrated and have equal error rates at the same time. The '
            'debate over COMPAS, a score used in US courts to predict reoffending, turned on exactly this conflict: the news '
            'organization ProPublica pointed to the gap in false positive rates, while the '
            'company behind the risk score pointed to its calibration.',
            ('tanim', 'Base rate and error rates', '<p>For base rate <span class="m">p</span>, precision '
             '<span class="m">P</span> and false negative rate <span class="m">FNR</span>, the false positive rate is '
             '<span class="m">FPR = p/(1 − p) · (1 − P)/P · (1 − FNR)</span>. If two groups share the same '
             '<span class="m">P</span> and <span class="m">FNR</span> but have different <span class="m">p</span>, their '
             '<span class="m">FPR</span> values must differ as well.</p>'),
            ('ornek', 'Same precision, same recall, different false positive rate', '<p>In both groups the precision is '
             '<span class="m">P = 0.8</span> and the false negative rate is <span class="m">FNR = 0.2</span>. Group A has 100 '
             'people with a base rate of 0.5, and group B has 100 people with a base rate of 0.2 (the values are '
             'illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Group A.</strong> There are 50 positives and 50 negatives. Recall is 0.8, so TP = 40 and FN = 10. '
             'The number of positive predictions is <span class="m">TP/P = 40/0.8 = 50</span>, which gives FP = 10 and '
             'TN = 40. The false positive rate is <span class="m">10/50 = 0.20</span>.</li>'
             '<li><strong>Group B.</strong> There are 20 positives and 80 negatives, so TP = 16 and FN = 4. There are '
             '<span class="m">16/0.8 = 20</span> positive predictions, which gives FP = 4 and TN = 76. The false positive '
             'rate is <span class="m">4/80 = 0.05</span>.</li>'
             '<li><strong>Check with the formula.</strong> A: <span class="m">(0.5/0.5) · (0.2/0.8) · 0.8 = 0.20</span>; '
             'B: <span class="m">(0.2/0.8) · (0.2/0.8) · 0.8 = 0.05</span>. Both match the counts.</li>'
             '<li><strong>Selection rate.</strong> A: <span class="m">50/100 = 0.50</span>; B: '
             '<span class="m">20/100 = 0.20</span>, so demographic parity fails too.</li></ol>'
             '<p>Precision and recall are identical in the two groups, yet a member of A who will not repay is four times '
             'as likely as a member of B to be approved by mistake. These three rates could '
             'all be equal only if there were no mistaken approvals at all (<span class="m">P = 1</span>).</p>'),
            'In practice this means that choosing a metric is a value judgement, not a mathematical detail. When a false '
            'positive is very costly (wrongful detention, for instance), equal error rates take priority; when a score '
            'should "mean the same thing in every group", calibration does. The choice should be made together with the '
            'people affected and with domain experts, and recorded in the model card along with the reasons for it.',
            ('hata', '<p>Concluding that a model is "broken" because one metric fails, or that the job is done because one '
             'metric is satisfied. When base rates differ between groups, violating at least one metric is mathematically '
             'unavoidable; the real task is to report which metric was chosen, why, and what happens to the others. '
             'Differences in base rates are also often the product of past inequality, which deserves careful thought '
             'before a model amplifies it.</p>'),
        ]),
    ],
    ozet=[
        'Explainability asks "why did the model decide this?" and ethics asks "who could this decision harm, and who is '
        'accountable?"; accuracy answers neither question.',
        'The Shapley value measures a feature\'s contribution as the average of what it adds over all orderings. The '
        'contributions add up to the difference between the prediction and the average, but in practice they are often '
        'approximated, and they do not show causation.',
        'A counterfactual explanation finds the smallest change that flips a decision and shows the applicant a way '
        'forward; features that cannot be changed are left out of the advice.',
        'Fairness is computed group by group from confusion matrices: selection rate (demographic parity), recall (equal '
        'opportunity) and precision (calibration). Because of proxy features, removing the protected attribute is not '
        'enough.',
        'When base rates differ, calibration and equal error rates cannot both hold; choosing a metric is a value judgement '
        'and must be documented.',
    ],
    sorular=[
        ('A two-feature model has <span class="m">v(∅) = 0.5</span>, <span class="m">v(a) = 0.6</span>, '
         '<span class="m">v(b) = 0.4</span> and <span class="m">v(a,b) = 0.7</span>. Compute the Shapley values of a and b '
         'and check that they add up.',
         'There are two orders. For a, the order a, b gives <span class="m">0.6 − 0.5 = 0.1</span> and the order b, a gives '
         '<span class="m">0.7 − 0.4 = 0.3</span>, so the average is <span class="m">φ<sub>a</sub> = 0.2</span>. For b, the '
         'order a, b gives <span class="m">0.7 − 0.6 = 0.1</span> and the order b, a gives <span class="m">0.4 − 0.5 = '
         '−0.1</span>, so the average is <span class="m">φ<sub>b</sub> = 0</span>. The total is '
         '<span class="m">0.2 + 0 = 0.2 = 0.7 − 0.5</span>.'),
        ('With the score <span class="m">s = 0.04 · i − 5 · d</span>, an application is approved if '
         '<span class="m">s ≥ 0</span>. An applicant has <span class="m">i = 30</span> and <span class="m">d = 0.3</span>. '
         'What is the decision? If it is a rejection, what is the smallest change in income alone, or in the debt ratio '
         'alone, that would reverse it?',
         '<span class="m">s = 1.2 − 1.5 = −0.3</span>, so the application is rejected. Income alone: '
         '<span class="m">0.04 i ≥ 1.5</span> gives <span class="m">i ≥ 37.5</span>. Debt ratio alone: '
         '<span class="m">5d ≤ 1.2</span> gives <span class="m">d ≤ 0.24</span>.'),
        ('In group X, 20 of 50 applicants are approved; in group Y, 48 of 80. Compute the selection rates and their ratio. '
         'What does the 80 percent rule say?',
         'X: <span class="m">20/50 = 0.40</span>; Y: <span class="m">48/80 = 0.60</span>. The ratio is '
         '<span class="m">0.40/0.60 ≈ 0.67</span>, which is below 0.80. That is a warning sign calling for a closer look, '
         'though not proof of discrimination in itself.'),
        ('In group X, 18 of the 30 people who qualify are approved; in group Y, 30 of 40. What is the equal opportunity '
         'gap, and which group is at a disadvantage?',
         'The recall is <span class="m">18/30 = 0.60</span> for X and <span class="m">30/40 = 0.75</span> for Y, a gap of '
         '0.15. Qualified applicants in X are rejected more often, so X is at a disadvantage.'),
        ('A team removes the gender column from a hiring model and declares the model fair with respect to gender. Why is '
         'that not enough, and what should be done instead?',
         'Features such as school, hobbies or the wording of a résumé can act as proxies for gender, so the model will still '
         'learn the bias in past hiring decisions. Fairness must be measured by examining how decisions are distributed '
         'between women and men (selection rate, recall, false positive rate), which requires keeping gender information '
         'in the evaluation data.'),
        ('The base rate is 0.5 in group A and 0.2 in group B; in both groups the precision is 0.75 and the false negative '
         'rate is 0.2. Use the formula to compute the false positive rates. What does the result show?',
         'A: <span class="m">(0.5/0.5) · (0.25/0.75) · 0.8 ≈ 0.267</span>. B: <span class="m">(0.2/0.8) · (0.25/0.75) '
         '· 0.8 ≈ 0.067</span>. Even though precision and recall are equal, the false positive rates differ by a factor of '
         'four. When base rates differ, calibration and equal error rates cannot both hold.'),
    ],
    ileri=[
        'C. Molnar, <em>Interpretable Machine Learning</em> (2nd ed., 2022; online): an accessible reference full of '
        'examples, covering Shapley values, LIME (which explains one prediction with a simple local model) and counterfactual '
        'explanations.',
        'S. Barocas, M. Hardt and A. Narayanan, <em>Fairness and Machine Learning</em> (MIT Press, 2023): a rigorous '
        'treatment of fairness metrics and the conflicts between them.',
        'C. O\'Neil, <em>Weapons of Math Destruction</em> (2016): a book that requires no mathematics and shows the social '
        'harm of algorithmic decisions through real cases.',
    ],
)
