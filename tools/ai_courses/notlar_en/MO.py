# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 3 lecture notes: the question, history and core concepts of Machine '
             'Learning; model, loss and gradient descent, generalization and overfitting, evaluating a classifier; '
             'worked examples, overlaps and differences with neighboring courses.'),
    lead=('Rather than writing the rules that recognize spam one by one, we can show an email filter thousands of labeled '
          'messages and let it work out the rule for itself. Machine learning is the course about this second approach: '
          'building a model from examples, training it by minimizing a loss function, and then measuring honestly how well '
          'it does on examples it has never seen. These notes introduce the course and work through its three core ideas '
          'with small examples you can compute by hand.'),
    ciktilar=[
        ('The learning problem', 'Define a problem by its task, experience and performance measure, and distinguish '
                                 'supervised from unsupervised learning with examples.'),
        ('Model and loss', 'Compute the mean squared error of a simple model and carry out one step of gradient descent '
                           'by hand.'),
        ('Generalization', 'Recognize overfitting by comparing training and test error, and explain why we need a '
                           'validation set and cross-validation.'),
        ('Evaluation', 'Compute accuracy, precision and recall from a confusion matrix, and show why accuracy is '
                       'misleading on imbalanced data.'),
        ('Where the course fits', 'Explain how machine learning differs from artificial intelligence, data mining, '
                                'statistics and deep learning.'),
    ],
    giris=[
        'In classical programming a person writes the rules and the computer applies them, turning an input and a program '
        'into an output. Machine learning reverses this. We supply inputs together with the outputs we expect, and the '
        'computer finds the rule that connects them, the <em>model</em>, on its own. That model is then applied to new '
        'inputs.',
        'The three letters in Mitchell\'s definition give us a template for setting up any problem. For a spam filter, the '
        'task (T) is to label each message as "spam" or "normal"; the experience (E) is the set of messages users have '
        'already labeled; and the performance (P) is how often the filter decides correctly on new messages. Breaking a '
        'problem into these three parts is the most important habit to build in the first weeks. If a project cannot say '
        'what it predicts, what data it learns from and how success will be measured, it is not yet a machine learning '
        'problem.',
        ('h3', 'Supervised and unsupervised learning'),
        'When each example comes with the correct answer (a label), learning is <strong>supervised</strong>. If the label '
        'is a class (spam/normal, sick/healthy), the problem is <em>classification</em>; if it is a number (a house price, '
        'tomorrow\'s demand), it is <em>regression</em>. When there are no labels, learning is '
        '<strong>unsupervised</strong> and the aim is to find structure in the data, such as grouping customers by their '
        'shopping habits (clustering) or reducing hundreds of measurements to a few meaningful dimensions (dimensionality '
        'reduction). Learning from rewards has a course of its own, <a href="Chapter_07_Reinforcement_Learning.html">'
        'Reinforcement Learning</a>.',
    ],
    cekirdek=[
        dict(baslik='Model, loss and gradient descent', govde=[
            'Training a model means choosing its parameters so that its predictions come as close as possible to the '
            'training examples. We measure "close" with a <em>loss function</em>. In regression the most common choice is '
            'the mean squared error (MSE): take the difference between the prediction and the true value for each example, '
            'square it, and average the squares.',
            ('tanim', 'Mean squared error', 'For <span class="m">n</span> examples, '
             '<span class="m">L(w) = (1/n) Σ (ŷ<sub>i</sub> − y<sub>i</sub>)<sup>2</sup></span>, where '
             '<span class="m">ŷ<sub>i</sub></span> is the model\'s prediction for example <span class="m">i</span> and '
             '<span class="m">y<sub>i</sub></span> is the true value.'),
            'The standard way to find the parameter that minimizes the loss is <strong>gradient descent</strong>. We '
            'compute the derivative of the loss with respect to the parameter (the gradient) and move the parameter a small '
            'step in the opposite direction: <span class="m">w ← w − η · dL/dw</span>. The step size '
            '<span class="m">η</span> is called the learning rate. A positive derivative means the loss grows as '
            '<span class="m">w</span> grows, so <span class="m">w</span> is decreased; a negative derivative means '
            '<span class="m">w</span> should be increased.',
            ('ornek', 'One gradient step', '<p>Suppose we have three examples, <span class="m">(x, y) = (1, 2), (2, 4), (3, 5)</span>, '
             'and a line with a single parameter as our model: <span class="m">ŷ = w · x</span>. We start at '
             '<span class="m">w = 1</span> with a learning rate of <span class="m">η = 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Predictions and errors.</strong> <span class="m">ŷ = 1, 2, 3</span>, so the errors are '
             '<span class="m">ŷ − y = −1, −2, −2</span>.</li>'
             '<li><strong>Loss.</strong> <span class="m">L(1) = (1 + 4 + 4) / 3 = 3</span>.</li>'
             '<li><strong>Gradient.</strong> <span class="m">dL/dw = (2/n) Σ x<sub>i</sub>(ŷ<sub>i</sub> − y<sub>i</sub>)'
             ' = (2/3)(1·(−1) + 2·(−2) + 3·(−2)) = (2/3)(−11) ≈ −7.33</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">w ← 1 − 0.1 · (−7.33) ≈ 1.73</span>.</li>'
             '<li><strong>New loss.</strong> The errors are now roughly <span class="m">−0.27, −0.53, +0.20</span>, giving '
             '<span class="m">L(1.73) ≈ 0.13</span>.</li></ol>'
             '<p>A single step has cut the loss from 3 to 0.13. For a model this simple we can also find the best value in '
             'closed form, <span class="m">w* = Σxy / Σx<sup>2</sup> = 25/14 ≈ 1.79</span> with '
             '<span class="m">L(w*) ≈ 0.12</span>, and a few more gradient steps bring us close to it.</p>'),
            'Real models have anywhere from thousands to billions of parameters and rarely have a closed-form solution, '
            'yet gradient descent still works on the same principle. Logistic regression, neural networks and deep learning '
            'models are all trained with the same loop: predict, compute the loss, find the gradient, update the parameters.',
            ('hata', '<p>Assuming that a larger learning rate always means faster learning. In the example above, '
             '<span class="m">η = 0.5</span> gives <span class="m">w ≈ 4.67</span> after the first step, and the loss jumps from 3 to about 39: the step overshoots the bottom of the valley and lands '
             'high on the opposite slope. A very small <span class="m">η</span>, on the other hand, just makes training '
             'needlessly slow.</p>'),
        ]),
        dict(baslik='Generalization and overfitting', govde=[
            'We judge a model not by how well it explains the training examples but by how accurately it predicts '
            '<strong>new</strong> ones; this ability is called generalization. A model that memorizes its training data '
            'looks perfect during training and then fails on new data, which is known as <em>overfitting</em>. The opposite '
            'mistake is a model too simple to capture the pattern in the data: <em>underfitting</em>.',
            ('ornek', 'Choosing a polynomial degree', '<p>We fit polynomials of degree 1, 3 and 9 to 10 points sampled '
             'from a noisy curve, then measure the error on 100 fresh points from the same curve. A typical outcome looks '
             'like this (the values are illustrative):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Degree</th><th>Training error</th>'
             '<th>Test error</th><th>Interpretation</th></tr></thead><tbody>'
             '<tr><td>1</td><td>0.90</td><td>1.00</td><td>underfitting: a straight line cannot follow the curve</td></tr>'
             '<tr><td>3</td><td>0.30</td><td>0.40</td><td>good generalization</td></tr>'
             '<tr><td>9</td><td>0.00</td><td>2.50</td><td>overfitting: passes exactly through the 10 points and swings wildly between them</td></tr>'
             '</tbody></table></div>'
             '<p>With 10 coefficients, a degree-9 polynomial can pass exactly through 10 points, so its training error is '
             'zero. Because it has learned the noise along with the signal, however, it does worst of all on new points.</p>'),
            'This example illustrates the most important rule of the course: <strong>a model is evaluated on data that was '
            'not used to train it.</strong> From the outset the data is split three ways. The training set is used to fit '
            'the model; the validation set is used to choose the type of model and its settings (<em>hyperparameters</em>, '
            'such as the polynomial degree or the depth of a tree); and the test set is used just once, at the very end, to '
            'report how well the chosen model really performs.',
            ('h3', 'Cross-validation'),
            'When data is scarce, holding back a separate validation set is costly. <em>k-fold cross-validation</em> gets '
            'around this by splitting the training data into <span class="m">k</span> equal parts and training the model '
            '<span class="m">k</span> times, each time validating on one part and training on the rest. The hyperparameters '
            'are then chosen using the average of the <span class="m">k</span> validation errors. The most common values of '
            '<span class="m">k</span> are 5 and 10.',
            ('h3', 'Bias and variance'),
            'Overfitting and underfitting can be explained by two sources of error. <em>Bias</em> is the systematic error '
            'that arises when the model\'s assumptions do not match reality, as when we follow a curve with a straight line. '
            '<em>Variance</em> is the model\'s excessive sensitivity to small changes in the training data, as with the '
            'degree-9 polynomial. As a model becomes more complex its bias falls and its variance rises, and a good model '
            'strikes a balance between the two. The two basic ways to reduce variance are regularization (adding a penalty '
            'for large coefficients to the loss) and collecting more data.',
            ('hata', '<p>Choosing a hyperparameter by looking at results on the test set. Once the test set has influenced '
             'a decision it is no longer independent, and the reported performance will be optimistic. Make such choices with '
             'a validation set or cross-validation, and look at the test set only once, at the end.</p>'),
        ]),
        dict(baslik='Evaluating a classifier', govde=[
            'The most obvious measure for a classifier is <em>accuracy</em>, the fraction of examples it classifies '
            'correctly. When one class is rare, however, accuracy can be misleading. To see why, we arrange the predictions '
            'in a <strong>confusion matrix</strong>: we call the class we care about "positive" and count four quantities.',
            ('tablo', ['', 'Actually positive', 'Actually negative'],
             [['<strong>Predicted positive</strong>', 'TP (true positive)', 'FP (false positive)'],
              ['<strong>Predicted negative</strong>', 'FN (false negative)', 'TN (true negative)']]),
            ('tanim', 'Precision and recall', '<p><strong>Precision</strong> = TP / (TP + FP): of the examples we labeled '
             'positive, how many really are positive? <strong>Recall</strong> = TP / (TP + FN): of the actual positives, how '
             'many did we catch? Their harmonic mean is called <strong>F1</strong>: F1 = 2 · P · R / (P + R).</p>'),
            ('ornek', '95 percent accurate but useless', '<p>Of 1000 messages, 50 are spam, and we try two filters.</p>'
             '<ul><li><strong>Filter A</strong> labels every message "normal". With TP = 0, FN = 50 and TN = 950, its '
             'accuracy is <span class="m">950/1000 = 95%</span> but its recall is 0: it does not catch a single spam '
             'message.</li>'
             '<li><strong>Filter B</strong> has TP = 40, FN = 10, FP = 30 and TN = 920. Its accuracy is '
             '<span class="m">960/1000 = 96%</span>, its precision <span class="m">40/70 ≈ 0.57</span>, its recall '
             '<span class="m">40/50 = 0.80</span> and its F1 <span class="m">≈ 0.67</span>.</li></ul>'
             '<p>The two filters have almost identical accuracy, yet only B does its job. On imbalanced data, accuracy '
             'should never be reported on its own.</p>'),
            'Which measure matters most depends on the application. In cancer screening, missing a patient (FN) is very '
            'costly, so recall comes first. In an email filter, sending an important message to the spam folder (FP) is '
            'the bigger annoyance, so precision takes priority. A key skill in this course is choosing the performance '
            'measure (Mitchell\'s P) to reflect these costs when the problem is first set up. For regression, the usual '
            'measures are the mean squared error and the mean absolute error.',
        ]),
    ],
    ozet=[
        'Machine learning learns a model from examples instead of relying on hand-written rules; a problem is defined by '
        'its task (T), experience (E) and performance measure (P).',
        'Learning from labeled data is supervised (classification, regression); learning from unlabeled data is '
        'unsupervised (clustering, dimensionality reduction).',
        'Training means minimizing a loss function; gradient descent moves a parameter against the gradient in steps of '
        'size <span class="m">η</span>.',
        'The real goal is generalization, and a model with zero training error may simply have overfitted. Models are '
        'chosen with a validation set or cross-validation, and the final result is reported on the test set.',
        'When classes are imbalanced, accuracy is misleading; precision, recall and F1 are computed from the confusion '
        'matrix instead.',
    ],
    sorular=[
        ('Is each of the following supervised or unsupervised? If supervised, is it classification or regression? '
         '(a) Predicting a house\'s price from its floor area and location. (b) Grouping customers by their purchase '
         'history. (c) Deciding whether an X-ray image shows pneumonia.',
         '(a) Supervised regression, because the label is a number. (b) Unsupervised clustering, because the groups are '
         'neither named nor counted in advance. (c) Supervised classification, because the label is "yes/no".'),
        ('Given the data <span class="m">(1, 1), (2, 3)</span>, the model <span class="m">ŷ = w · x</span> and MSE loss, '
         'starting at <span class="m">w = 0</span> with <span class="m">η = 0.1</span>, what is <span class="m">w</span> '
         'after one gradient step?',
         'The errors are <span class="m">−1, −3</span>, so <span class="m">dL/dw = (2/2)(1·(−1) + 2·(−3)) = −7</span> and '
         '<span class="m">w ← 0 − 0.1 · (−7) = 0.7</span>. (The best value is <span class="m">Σxy/Σx<sup>2</sup> = 7/5 = 1.4</span>.)'),
        ('A model reaches 99% accuracy on the training data but only 70% on the test data. What does this show, and what '
         'can be done about it?',
         'It is overfitting: the model has memorized the training data. Remedies to try include a simpler model or lower '
         'complexity (for example a limit on tree depth), regularization, more training data, and choosing '
         'hyperparameters by cross-validation.'),
        ('A screening test has TP = 30, FP = 10, FN = 20 and TN = 940. Compute its accuracy, precision and recall. Which '
         'number should worry us most?',
         'Accuracy is <span class="m">970/1000 = 97%</span>, precision <span class="m">30/40 = 0.75</span> and recall '
         '<span class="m">30/50 = 0.60</span>. Recall is the worrying figure: 40% of real cases are missed, and the high '
         'accuracy hides this.'),
        ('A student tries five tree depths, picks the one that does best on the test set and reports that test result. '
         'What is wrong with this?',
         'Because the test set was used to choose the model, the reported performance is optimistic (a form of data '
         'leakage). The depth should be chosen with a validation set or cross-validation, and the test set consulted only '
         'once, at the end.'),
        ('A supermarket chain wants to find out which products are bought together and also to forecast next week\'s '
         'sales. Which of these is more of a data mining question, and which more of a machine learning question?',
         'Finding products that are bought together (association rules) is a search for patterns in existing data, which '
         'puts it closer to data mining. Forecasting next week\'s sales means predicting a new case, so it is a machine '
         'learning (regression) question. The two courses often share algorithms; what differs is the goal.'),
    ],
    ileri=[
        'T. M. Mitchell, <em>Machine Learning</em> (1997), Chapter 1: defines the learning problem in terms of T, E and P '
        'and is the source of the definition used in these notes.',
        'E. Alpaydın, <em>Introduction to Machine Learning</em> (4th ed., 2020), Chapter 2: a textbook treatment of '
        'supervised learning, model complexity and generalization.',
        'A. Géron, <em>Hands-On Machine Learning</em> (3rd ed., 2022), Chapters 2–4: takes a project from start to finish '
        'with scikit-learn and shows cross-validation and the confusion matrix in code.',
    ],
)
