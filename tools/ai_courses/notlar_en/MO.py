# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 3 lecture notes: the question, history and core concepts of Machine '
             'Learning; model, loss and gradient descent, generalization and overfitting, evaluating a classifier; '
             'worked examples, overlaps and differences with neighboring courses.'),
    lead=('Instead of writing the rules that recognize spam one by one, we can show an email filter thousands of labeled '
          'messages and let it find the rule itself. Machine learning is the course about that second route: building a '
          'model from examples, training it by minimizing a loss function, and finally measuring honestly how well it does '
          'on examples it has never seen. These notes introduce the course and work through its three core ideas with '
          'small examples you can compute by hand.'),
    ciktilar=[
        ('The learning problem', 'Define a problem by its task, experience and performance measure; tell supervised and '
                                 'unsupervised learning apart with examples.'),
        ('Model and loss', 'Compute the mean squared error of a simple model and carry out one step of gradient descent '
                           'by hand.'),
        ('Generalization', 'Recognize overfitting from training and test error; explain why a validation set and '
                           'cross-validation are needed.'),
        ('Evaluation', 'Compute accuracy, precision and recall from a confusion matrix; show why accuracy misleads on '
                       'imbalanced data.'),
        ('Place of the course', 'State what separates machine learning from artificial intelligence, data mining, '
                                'statistics and deep learning.'),
    ],
    giris=[
        'In classical programming a person writes the rules and the computer applies them: given an input and a program, '
        'it produces an output. Machine learning turns this around. Inputs and the expected outputs are given as examples, '
        'and the computer finds the rule that produced them, the <em>model</em>, by itself. The model is then applied to '
        'new inputs.',
        'The three letters in Mitchell\'s definition are a template for setting up a problem. For a spam filter the task '
        '(T) is to label every message "spam" or "normal"; the experience (E) is the messages users have already labeled; '
        'the performance (P) is how often the filter decides correctly on new messages. Splitting a problem into these '
        'three parts is the most important habit of the first weeks: a project that cannot say what it predicts, what data '
        'it learns from and how success is measured is not yet a machine learning problem.',
        ('h3', 'Supervised and unsupervised learning'),
        'If the examples come with the correct answer (a label), learning is <strong>supervised</strong>. When the label '
        'is a class (spam/normal, sick/healthy) the problem is <em>classification</em>; when it is a number (a house '
        'price, tomorrow\'s demand) it is <em>regression</em>. Without labels, learning is <strong>unsupervised</strong>: '
        'the goal is to find structure in the data, for example grouping customers by their shopping habits (clustering) '
        'or reducing hundreds of measurements to a few meaningful dimensions (dimensionality reduction). Learning from '
        'rewards is covered in a separate course, <a href="Chapter_07_Reinforcement_Learning.html">Reinforcement '
        'Learning</a>.',
    ],
    cekirdek=[
        dict(baslik='Model, loss and gradient descent', govde=[
            'Training a model means choosing its parameters so that its predictions are as close as possible to the '
            'training examples. "Close" is measured by a <em>loss function</em>. The most common loss in regression is '
            'the mean squared error (MSE): for every example the difference between the prediction and the true value is '
            'squared, and the squares are averaged.',
            ('tanim', 'Mean squared error', 'For <span class="m">n</span> examples, '
             '<span class="m">L(w) = (1/n) Σ (ŷ<sub>i</sub> − y<sub>i</sub>)<sup>2</sup></span>, where '
             '<span class="m">ŷ<sub>i</sub></span> is the model\'s prediction for example <span class="m">i</span> and '
             '<span class="m">y<sub>i</sub></span> is the true value.'),
            'The general way to find the parameter that minimizes the loss is <strong>gradient descent</strong>: compute '
            'the derivative of the loss with respect to the parameter (the gradient) and move the parameter a small step '
            'against it: <span class="m">w ← w − η · dL/dw</span>. The step size <span class="m">η</span> is the learning '
            'rate. If the derivative is positive, the loss grows as <span class="m">w</span> grows, so '
            '<span class="m">w</span> is decreased; if it is negative, <span class="m">w</span> is increased.',
            ('ornek', 'One gradient step', '<p>Three examples are given: <span class="m">(x, y) = (1, 2), (2, 4), (3, 5)</span>. '
             'The model is a line with one parameter: <span class="m">ŷ = w · x</span>. We start at '
             '<span class="m">w = 1</span> with learning rate <span class="m">η = 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Predictions and errors.</strong> <span class="m">ŷ = 1, 2, 3</span>; errors '
             '<span class="m">ŷ − y = −1, −2, −2</span>.</li>'
             '<li><strong>Loss.</strong> <span class="m">L(1) = (1 + 4 + 4) / 3 = 3</span>.</li>'
             '<li><strong>Gradient.</strong> <span class="m">dL/dw = (2/n) Σ x<sub>i</sub>(ŷ<sub>i</sub> − y<sub>i</sub>)'
             ' = (2/3)(1·(−1) + 2·(−2) + 3·(−2)) = (2/3)(−11) ≈ −7.33</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">w ← 1 − 0.1 · (−7.33) ≈ 1.73</span>.</li>'
             '<li><strong>New loss.</strong> The errors are about <span class="m">−0.27, −0.53, +0.20</span>; '
             '<span class="m">L(1.73) ≈ 0.13</span>.</li></ol>'
             '<p>One step brought the loss down from 3 to 0.13. For this simple model the best value can also be found in '
             'closed form: <span class="m">w* = Σxy / Σx<sup>2</sup> = 25/14 ≈ 1.79</span>, '
             '<span class="m">L(w*) ≈ 0.12</span>. A few more steps of gradient descent approach this value.</p>'),
            'Real models have thousands to billions of parameters and usually no closed-form solution, but gradient '
            'descent keeps working with the same idea. Logistic regression, neural networks and deep learning models are '
            'all trained with this loop: predict, compute the loss, find the gradient, update the parameters.',
            ('hata', '<p>Thinking that a larger learning rate always means faster learning. In the example above, '
             '<span class="m">η = 0.5</span> gives <span class="m">w ≈ 4.67</span> after the first step, and the loss jumps '
             'from 3 to about 39: the step overshoots the valley and lands on the far slope. A very small '
             '<span class="m">η</span>, on the other hand, slows training down for nothing.</p>'),
        ]),
        dict(baslik='Generalization and overfitting', govde=[
            'A model is judged not by how well it explains the training examples but by how accurately it predicts '
            '<strong>new</strong> ones. This is called generalization. A model that memorizes the training data looks '
            'perfect in training but fails on new data; this is <em>overfitting</em>. The opposite is choosing a model too '
            'simple to capture the pattern in the data: <em>underfitting</em>.',
            ('ornek', 'Choosing a polynomial degree', '<p>Polynomials of degree 1, 3 and 9 are fitted to 10 points taken '
             'from a noisy curve; the error is then measured on 100 new points from the same curve. A typical result looks '
             'like this (the values are illustrative):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Degree</th><th>Training error</th>'
             '<th>Test error</th><th>Reading</th></tr></thead><tbody>'
             '<tr><td>1</td><td>0.90</td><td>1.00</td><td>underfitting: a straight line cannot follow the curve</td></tr>'
             '<tr><td>3</td><td>0.30</td><td>0.40</td><td>good generalization</td></tr>'
             '<tr><td>9</td><td>0.00</td><td>2.50</td><td>overfitting: passes exactly through the 10 points, swings between them</td></tr>'
             '</tbody></table></div>'
             '<p>A degree-9 polynomial has 10 coefficients, so it can pass exactly through 10 points; its training error is '
             'zero. But because it has learned the noise as well, it does worst on new points.</p>'),
            'This example shows the most important rule of the course: <strong>a model is evaluated on data that was not '
            'used for training.</strong> The data is split into three from the start: the training set trains the model, '
            'the validation set chooses the kind of model and its settings (<em>hyperparameters</em> such as the polynomial '
            'degree or the tree depth), and the test set is used once, at the very end, to report the real performance of '
            'the chosen model.',
            ('h3', 'Cross-validation'),
            'With little data, setting aside a separate validation set is expensive. In <em>k-fold cross-validation</em> the '
            'training data is split into <span class="m">k</span> equal parts; the model is trained <span class="m">k</span> '
            'times, each time using one part for validation and the rest for training. The average of the '
            '<span class="m">k</span> validation errors is used to choose the hyperparameters. 5 and 10 are the most '
            'common values of <span class="m">k</span>.',
            ('h3', 'Bias and variance'),
            'Overfitting and underfitting are explained by two sources of error. <em>Bias</em> is the systematic error that '
            'comes from the model\'s assumptions not matching reality (following a curve with a straight line). '
            '<em>Variance</em> is the model\'s oversensitivity to small changes in the training data (the degree-9 '
            'polynomial). As the model grows more complex, bias falls and variance rises; a good model balances the two. '
            'Regularization (adding large coefficients to the loss as a penalty) and more data are the two basic ways to '
            'reduce variance.',
            ('hata', '<p>Choosing a hyperparameter by looking at the result on the test set. Once the test set has been used '
             'for a choice it is no longer independent, and the reported performance is optimistic. The choice is made with '
             'the validation set or cross-validation; the test set is looked at once, at the end.</p>'),
        ]),
        dict(baslik='Evaluating a classifier', govde=[
            'The most obvious measure in classification is <em>accuracy</em>: the share of examples classified correctly. '
            'But when one of the classes is rare, accuracy misleads. To see this, the predictions are placed in a '
            '<strong>confusion matrix</strong>: the class of interest is called "positive" and four numbers are kept.',
            ('tablo', ['', 'Actually positive', 'Actually negative'],
             [['<strong>Predicted positive</strong>', 'TP (true positive)', 'FP (false positive)'],
              ['<strong>Predicted negative</strong>', 'FN (false negative)', 'TN (true negative)']]),
            ('tanim', 'Precision and recall', '<p><strong>Precision</strong> = TP / (TP + FP): of the examples we called '
             'positive, how many really are? <strong>Recall</strong> = TP / (TP + FN): of the real positives, how many did we '
             'catch? Their harmonic mean is called <strong>F1</strong>: F1 = 2 · P · R / (P + R).</p>'),
            ('ornek', '95 percent accurate but useless', '<p>50 of 1000 messages are spam. Two filters are tried.</p>'
             '<ul><li><strong>Filter A</strong> calls every message "normal". TP = 0, FN = 50, TN = 950: accuracy '
             '<span class="m">950/1000 = 95%</span>, recall 0. It does not catch a single spam message.</li>'
             '<li><strong>Filter B</strong> has TP = 40, FN = 10, FP = 30, TN = 920. Accuracy '
             '<span class="m">960/1000 = 96%</span>; precision <span class="m">40/70 ≈ 0.57</span>; recall '
             '<span class="m">40/50 = 0.80</span>; F1 <span class="m">≈ 0.67</span>.</li></ul>'
             '<p>The two filters have almost the same accuracy, but only B does the job. On imbalanced data, accuracy is '
             'never reported on its own.</p>'),
            'Which measure matters depends on the application. In cancer screening, missing a patient (FN) is very costly, '
            'so recall comes first. In an email filter, throwing an important message into the spam folder (FP) is more '
            'annoying, so precision comes first. One of the key skills of the course is choosing the performance measure '
            '(Mitchell\'s P) according to these costs when the problem is set up. In regression, the mean squared error '
            'or the mean absolute error is used.',
        ]),
    ],
    ozet=[
        'Machine learning learns a model from examples instead of writing rules by hand; a problem is defined by its task '
        '(T), experience (E) and performance measure (P).',
        'Learning with labeled data is supervised (classification, regression); learning with unlabeled data is '
        'unsupervised (clustering, dimensionality reduction).',
        'Training means minimizing a loss function; gradient descent updates a parameter in steps of size '
        '<span class="m">η</span> against the gradient.',
        'The real goal is generalization: a model with zero training error may have overfitted. Models are chosen with a '
        'validation set or cross-validation, and the final report uses the test set.',
        'With imbalanced classes accuracy misleads; precision, recall and F1 are computed from the confusion matrix.',
    ],
    sorular=[
        ('Is each of the following supervised or unsupervised? If supervised, is it classification or regression? '
         '(a) Predicting a house\'s price from its floor area and location. (b) Grouping customers by their purchase '
         'history. (c) Deciding whether an X-ray image shows pneumonia.',
         '(a) Supervised, regression: the label is a number. (b) Unsupervised, clustering: the groups are not named or '
         'counted in advance. (c) Supervised, classification: the label is "yes/no".'),
        ('Data <span class="m">(1, 1), (2, 3)</span>, model <span class="m">ŷ = w · x</span>, MSE loss, start at '
         '<span class="m">w = 0</span>, <span class="m">η = 0.1</span>. What is <span class="m">w</span> after one '
         'gradient step?',
         'The errors are <span class="m">−1, −3</span>. <span class="m">dL/dw = (2/2)(1·(−1) + 2·(−3)) = −7</span>. '
         '<span class="m">w ← 0 − 0.1 · (−7) = 0.7</span>. (The best value is <span class="m">Σxy/Σx<sup>2</sup> = 7/5 = 1.4</span>.)'),
        ('A model has 99% training accuracy and 70% test accuracy. What does this show, and what can be done?',
         'Overfitting: the model has memorized the training data. One can try a simpler model or lower complexity '
         '(for example limiting the tree depth), regularization, more training data, and choosing hyperparameters with '
         'cross-validation.'),
        ('A screening test has TP = 30, FP = 10, FN = 20, TN = 940. Compute accuracy, precision and recall. Which number '
         'should worry us most?',
         'Accuracy <span class="m">970/1000 = 97%</span>, precision <span class="m">30/40 = 0.75</span>, recall '
         '<span class="m">30/50 = 0.60</span>. Recall is the worry: 40% of the real cases are missed, and the high '
         'accuracy hides it.'),
        ('A student tries five tree depths, picks the depth that does best on the test set and reports that test result. '
         'What is wrong?',
         'Because the test set was used to choose the model, the reported performance is optimistic (a kind of data '
         'leakage). The depth should be chosen with a validation set or cross-validation, and the test set looked at only '
         'once, at the end.'),
        ('A supermarket chain wants to discover which products are bought together, and also to forecast next week\'s '
         'sales. Which is more a data mining question, and which more a machine learning question?',
         'Discovering products bought together (association rules) is a search for patterns in the data, closer to data '
         'mining. Forecasting next week\'s sales is prediction on a new example, a machine learning (regression) question. '
         'The two courses often share algorithms; the difference is the goal.'),
    ],
    ileri=[
        'T. M. Mitchell, <em>Machine Learning</em> (1997), Chapter 1: defines the learning problem by T, E and P; the '
        'source of the definition used in these notes.',
        'E. Alpaydın, <em>Introduction to Machine Learning</em> (4th ed., 2020), Chapter 2: covers supervised learning, '
        'model complexity and generalization at textbook level.',
        'A. Géron, <em>Hands-On Machine Learning</em> (3rd ed., 2022), Chapters 2–4: runs a project end to end with '
        'scikit-learn and shows cross-validation and the confusion matrix in code.',
    ],
)
