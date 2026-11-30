# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 4 lecture notes: the question, history and core concepts of Artificial '
             'Neural Networks; the artificial neuron and perceptron, multilayer networks and XOR, backpropagation; '
             'worked examples, overlaps and differences with neighboring courses.'),
    lead=('Every day a postal service has to read thousands of handwritten digits on envelopes, yet nobody can write a rule '
          'that describes every way people draw a "four". Neural networks approach the job differently: they connect many '
          'small units, each taking a weighted sum and passing it through a simple function, in layers, and they learn the '
          'weights from examples. This course explains what a single unit does, why units must be stacked in layers, and '
          'how the error is distributed back to the weights. These notes introduce the course and work through its three '
          'core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('The artificial neuron', 'Compute a neuron\'s weighted sum and activation output; apply the perceptron learning '
                                  'rule by hand on a small data set.'),
        ('Linear separability', 'Explain why a single-layer perceptron cannot learn XOR and show how a hidden layer '
                                'solves it.'),
        ('Forward pass', 'Compute the prediction of a small multilayer network layer by layer and count its '
                         'parameters.'),
        ('Backpropagation', 'Compute the gradient of a weight with the chain rule, check it against a numerical '
                            'derivative, and carry out a gradient descent step.'),
        ('Place of the course', 'State what separates neural networks from machine learning, deep learning, '
                                'optimization and neuroevolution.'),
    ],
    giris=[
        'In machine learning a model is a function learned from examples. The neural networks course fixes the shape of '
        'that function: it is built by connecting simple units, all of the same kind, in layers. One unit does very little, '
        'but with enough units and a nonlinear activation function a network can learn complicated boundaries and '
        'relationships. The first question of the course is therefore "what can a single unit compute, and what can it '
        'not?"',
        'The second question is about training: if a network has thousands of weights, how do we find out how much each '
        'one contributed to the error? The answer is backpropagation. It is not a new learning method; it is an efficient '
        'way of computing the gradient of the loss with the chain rule. The weights are then updated by the gradient '
        'descent we already know from <a href="Chapter_03_Machine_Learning.html">Machine Learning</a>.',
        ('h3', 'What does the course assume?'),
        'The chain rule and partial derivatives are the language of this course, and matrix-vector multiplication lets us '
        'write a whole layer in one line. In these notes every calculation is small enough to do by hand: networks with '
        'two or three weights. In real networks the calculation is the same; there is just much more of it.',
    ],
    cekirdek=[
        dict(baslik='The artificial neuron and the perceptron', govde=[
            'An artificial neuron multiplies its inputs by weights, adds them up, adds a bias and passes the result through '
            'an activation function. The weights say how important each input is; the bias says how easily the unit '
            '"fires".',
            ('tanim', 'Artificial neuron', '<span class="m">z = w<sub>1</sub>x<sub>1</sub> + … + w<sub>n</sub>x<sub>n</sub>'
             ' + b</span> is the weighted sum and <span class="m">y = f(z)</span> is the output. In a perceptron '
             '<span class="m">f</span> is a step function: <span class="m">y = 1</span> if <span class="m">z ≥ 0</span>, '
             'otherwise <span class="m">y = 0</span>.'),
            'The perceptron learning rule is very simple. On each example the prediction <span class="m">y</span> is '
            'compared with the target <span class="m">t</span>; if they agree nothing happens, otherwise the weights are '
            'corrected according to the error: <span class="m">w<sub>i</sub> ← w<sub>i</sub> + η(t − y)x<sub>i</sub>'
            '</span>, <span class="m">b ← b + η(t − y)</span>. Here <span class="m">η</span> is the learning rate.',
            ('ornek', 'Learning the OR function', '<p>Four examples: <span class="m">(0,0)→0, (0,1)→1, (1,0)→1, (1,1)→1'
             '</span>. Start with <span class="m">w = (0, 0)</span>, <span class="m">b = 0</span>, '
             '<span class="m">η = 1</span>; the examples are presented in this order, again and again.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Epoch 1, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, target 0. '
             'Error <span class="m">−1</span>: <span class="m">b = −1</span>. Weights stay <span class="m">(0, 0)</span>.</li>'
             '<li><strong>Epoch 1, (0,1):</strong> <span class="m">z = −1</span>, <span class="m">y = 0</span>, target 1. '
             'Error <span class="m">+1</span>: <span class="m">w = (0, 1)</span>, <span class="m">b = 0</span>. '
             'The next two examples are correct.</li>'
             '<li><strong>Epoch 2, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, target 0: '
             '<span class="m">b = −1</span>.</li>'
             '<li><strong>Epoch 2, (1,0):</strong> <span class="m">z = −1</span>, <span class="m">y = 0</span>, target 1: '
             '<span class="m">w = (1, 1)</span>, <span class="m">b = 0</span>. (1,1) is correct.</li>'
             '<li><strong>Epoch 3, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, target 0: '
             '<span class="m">b = −1</span>. The other three are correct.</li>'
             '<li><strong>Epoch 4:</strong> no errors on any of the four examples; training stops.</li></ol>'
             '<p>The result is <span class="m">w = (1, 1)</span>, <span class="m">b = −1</span>: the neuron outputs 1 when '
             '<span class="m">x<sub>1</sub> + x<sub>2</sub> − 1 ≥ 0</span>. Check: '
             '<span class="m">(0,0)→−1→0</span>, <span class="m">(0,1)→0→1</span>, <span class="m">(1,0)→0→1</span>, '
             '<span class="m">(1,1)→1→1</span>. Five corrections were enough to find the right rule.</p>'),
            'The perceptron comes with a guarantee: if the classes can be separated by a line (a hyperplane in higher '
            'dimensions), that is, if they are <em>linearly separable</em>, the rule finds correct weights in a finite '
            'number of steps. OR is a linearly separable function, but the guarantee ends there.',
            ('hata', '<p>Forgetting the bias. A neuron without a bias always has a decision boundary through the origin. In '
             'the example above, without <span class="m">b</span> the value <span class="m">z</span> for the example '
             '<span class="m">(0,0)</span> would always be 0, and that example, whose output must be 0, could not be '
             'classified correctly.</p>'),
        ]),
        dict(baslik='Multilayer networks and XOR', govde=[
            'The decision boundary of a single neuron is a line. In 1969 Minsky and Papert showed that a single-layer '
            'perceptron cannot learn XOR (<span class="m">(0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0</span>). A short proof '
            'shows why: for <span class="m">(0,0)</span> to output 0 we need <span class="m">b &lt; 0</span>. For '
            '<span class="m">(0,1)</span> and <span class="m">(1,0)</span> we need <span class="m">w<sub>2</sub> + b ≥ 0'
            '</span> and <span class="m">w<sub>1</sub> + b ≥ 0</span>. Adding the two gives '
            '<span class="m">w<sub>1</sub> + w<sub>2</sub> + 2b ≥ 0</span>, so '
            '<span class="m">w<sub>1</sub> + w<sub>2</sub> + b ≥ −b &gt; 0</span>; but for '
            '<span class="m">(1,1)</span> we needed <span class="m">w<sub>1</sub> + w<sub>2</sub> + b &lt; 0</span>. '
            'This is a contradiction: no such line exists.',
            'The fix is to put a <strong>hidden layer</strong> between input and output. The hidden units move the inputs '
            'into a new space, and the output unit solves the problem linearly in that new space.',
            ('ornek', 'Solving XOR with two hidden units', '<p>The weights are chosen by hand, not learned. All units use '
             'a step function (output 1 if <span class="m">z ≥ 0</span>).</p>'
             '<ul><li>Hidden unit <span class="m">h<sub>1</sub></span> (like OR): '
             '<span class="m">z = x<sub>1</sub> + x<sub>2</sub> − 0.5</span>.</li>'
             '<li>Hidden unit <span class="m">h<sub>2</sub></span> (like AND): '
             '<span class="m">z = x<sub>1</sub> + x<sub>2</sub> − 1.5</span>.</li>'
             '<li>Output: <span class="m">z = h<sub>1</sub> − h<sub>2</sub> − 0.5</span>.</li></ul>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>(x<sub>1</sub>, x<sub>2</sub>)</th>'
             '<th>h<sub>1</sub></th><th>h<sub>2</sub></th><th>output z</th><th>output</th></tr></thead><tbody>'
             '<tr><td>(0, 0)</td><td>0 (z = −0.5)</td><td>0 (z = −1.5)</td><td>−0.5</td><td>0</td></tr>'
             '<tr><td>(0, 1)</td><td>1 (z = 0.5)</td><td>0 (z = −0.5)</td><td>0.5</td><td>1</td></tr>'
             '<tr><td>(1, 0)</td><td>1 (z = 0.5)</td><td>0 (z = −0.5)</td><td>0.5</td><td>1</td></tr>'
             '<tr><td>(1, 1)</td><td>1 (z = 1.5)</td><td>1 (z = 0.5)</td><td>−0.5</td><td>0</td></tr>'
             '</tbody></table></div>'
             '<p>All four outputs match XOR. The hidden layer moved the points into the '
             '<span class="m">(h<sub>1</sub>, h<sub>2</sub>)</span> space: <span class="m">(0,0)→(0,0)</span>, '
             '<span class="m">(0,1)</span> and <span class="m">(1,0)→(1,0)</span>, <span class="m">(1,1)→(1,1)</span>. '
             'There the two classes are separated by the line <span class="m">h<sub>1</sub> − h<sub>2</sub> = 0.5'
             '</span>.</p>'),
            ('h3', 'Activation functions'),
            'For the hidden layer to be useful, the activation function must be nonlinear. The step function is not '
            'differentiable, so networks trained by gradients use smooth functions. Some values of three common choices:',
            ('tablo', ['z', 'Sigmoid 1/(1 + e<sup>−z</sup>)', 'tanh(z)', 'ReLU max(0, z)'],
             [['−2', '0.1192', '−0.9640', '0'],
              ['0', '0.5', '0', '0'],
              ['2', '0.8808', '0.9640', '2']]),
            ('hata', '<p>Building the hidden layer with a linear activation. Without an activation, two layers collapse into '
             'one: <span class="m">W<sub>2</sub>(W<sub>1</sub>x) = (W<sub>2</sub>W<sub>1</sub>)x</span>. For example '
             '<span class="m">W<sub>1</sub> = [[1, 2], [0, 1]]</span> and <span class="m">W<sub>2</sub> = [[2, 0], [1, 1]]'
             '</span> multiply to <span class="m">[[2, 4], [1, 3]]</span>; however deep the network, it is a single '
             'linear map and still cannot learn XOR.</p>'),
        ]),
        dict(baslik='Backpropagation', govde=[
            'A network computes its prediction from input to output (the forward pass). In training the loss of that '
            'prediction is measured and we need <span class="m">∂L/∂w</span> for every weight. Because the network is '
            'made of nested functions, these derivatives are found with the <strong>chain rule</strong>: the error at the '
            'output is carried backward through the network layer by layer, and each weight receives its share. Since the '
            'same intermediate results are reused, all gradients together cost about as much as one forward pass.',
            ('ornek', 'Gradient in a network with two weights', '<p>Input <span class="m">x = 1</span>, target '
             '<span class="m">t = 1</span>. The network is <span class="m">h = σ(w<sub>1</sub>x)</span>, '
             '<span class="m">ŷ = σ(w<sub>2</sub>h)</span> with loss <span class="m">L = ½(ŷ − t)<sup>2</sup></span>; '
             'σ is the sigmoid function. Start with <span class="m">w<sub>1</sub> = 0.5</span>, '
             '<span class="m">w<sub>2</sub> = −0.4</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Forward pass.</strong> <span class="m">h = σ(0.5) ≈ 0.6225</span>; '
             '<span class="m">z<sub>2</sub> = −0.4 · 0.6225 ≈ −0.2490</span>; '
             '<span class="m">ŷ = σ(−0.2490) ≈ 0.4381</span>; <span class="m">L ≈ 0.1579</span>.</li>'
             '<li><strong>Error at the output.</strong> <span class="m">∂L/∂ŷ = ŷ − t ≈ −0.5619</span>. The sigmoid '
             'derivative is <span class="m">σ\'(z) = σ(z)(1 − σ(z))</span>, so <span class="m">σ\'(z<sub>2</sub>) = '
             '0.4381 · 0.5619 ≈ 0.2462</span>. Hence <span class="m">δ<sub>2</sub> = ∂L/∂z<sub>2</sub> ≈ '
             '−0.5619 · 0.2462 ≈ −0.1383</span>.</li>'
             '<li><strong>Second weight.</strong> <span class="m">∂L/∂w<sub>2</sub> = δ<sub>2</sub> · h ≈ '
             '−0.1383 · 0.6225 ≈ −0.0861</span>.</li>'
             '<li><strong>Carry the error back.</strong> <span class="m">∂L/∂h = δ<sub>2</sub> · w<sub>2</sub> ≈ '
             '−0.1383 · (−0.4) ≈ 0.0553</span>; <span class="m">σ\'(z<sub>1</sub>) = 0.6225 · 0.3775 ≈ 0.2350</span>; '
             '<span class="m">δ<sub>1</sub> ≈ 0.0553 · 0.2350 ≈ 0.0130</span>.</li>'
             '<li><strong>First weight.</strong> <span class="m">∂L/∂w<sub>1</sub> = δ<sub>1</sub> · x ≈ '
             '0.0130</span>.</li>'
             '<li><strong>Numerical check.</strong> With <span class="m">ε = 10<sup>−6</sup></span>, '
             '<span class="m">(L(w<sub>1</sub> + ε) − L(w<sub>1</sub> − ε)) / 2ε</span> is about 0.0130; for '
             '<span class="m">w<sub>2</sub></span> it is about −0.0861. The backpropagation results are correct.</li>'
             '<li><strong>Gradient descent.</strong> With <span class="m">η = 1</span>: '
             '<span class="m">w<sub>1</sub> ← 0.5 − 0.0130 ≈ 0.4870</span>, '
             '<span class="m">w<sub>2</sub> ← −0.4 + 0.0861 ≈ −0.3139</span>. The new loss is '
             '<span class="m">L ≈ 0.1504</span>, smaller than 0.1579.</li></ol>'
             '<p>Look at the signs: the gradient for <span class="m">w<sub>2</sub></span> is negative, so '
             '<span class="m">w<sub>2</sub></span> grew and the output moved a little closer to the target. Notice also '
             'that <span class="m">δ<sub>1</sub> ≈ 0.013</span> is about a tenth of <span class="m">δ<sub>2</sub> ≈ '
             '−0.138</span>: the error carried backward is multiplied by at most 0.25 at every sigmoid layer, so it '
             'shrinks. In deep networks this is the vanishing gradient problem, and it is one reason activations such as '
             'ReLU became common.</p>'),
            'The workflow in this example is the same for every network: store the intermediate values during the forward '
            'pass, start from the output and find each layer\'s δ, write the gradient of a weight as "its own input × its '
            'own δ", then update by gradient descent. Checking the gradient against a numerical derivative is the most '
            'reliable way to test a backpropagation routine you wrote yourself.',
            ('hata', '<p>Initializing all weights with the same value (for example zero). Units in the same layer see the '
             'same inputs with the same weights, so they produce the same output and receive the same gradient. After the '
             'update they are still copies of each other, and the layer behaves like a single unit however many units '
             'it has. Small random initial values break the symmetry.</p>'),
        ]),
    ],
    ozet=[
        'An artificial neuron takes a weighted sum of its inputs, adds a bias and passes the result through an '
        'activation function; the perceptron rule changes the weights by <span class="m">η(t − y)x</span> only on a '
        'wrong prediction.',
        'A single-layer perceptron learns only linearly separable classes; XOR is the classic counterexample.',
        'A hidden layer with a nonlinear activation moves the inputs into a new space where the classes can be '
        'separated; without an activation the layers collapse into one linear map.',
        'Backpropagation computes all gradients with the chain rule at about the cost of one forward pass; gradient '
        'descent updates the weights. Gradients can be checked with a numerical derivative.',
        'In sigmoid layers the derivative is at most 0.25, so the gradient shrinks going backward; initialization, '
        'ReLU and regularization matter for stable training and generalization.',
    ],
    sorular=[
        ('A neuron has weights <span class="m">w = (2, −1)</span>, bias <span class="m">b = 0.5</span> and input '
         '<span class="m">x = (1, 3)</span>. What is its output with a sigmoid activation?',
         '<span class="m">z = 2·1 + (−1)·3 + 0.5 = −0.5</span>. <span class="m">σ(−0.5) = 1/(1 + e<sup>0.5</sup>) '
         '≈ 0.3775</span>.'),
        ('A perceptron has <span class="m">w = (0, 1)</span>, <span class="m">b = −1</span>, <span class="m">η = 1</span>. '
         'The example is <span class="m">x = (1, 0)</span> with target <span class="m">t = 1</span> (step: output 1 if '
         '<span class="m">z ≥ 0</span>). What are the weights after the update?',
         '<span class="m">z = 0·1 + 1·0 − 1 = −1</span>, <span class="m">y = 0</span>, error <span class="m">t − y = 1'
         '</span>. <span class="m">w = (0 + 1·1, 1 + 1·0) = (1, 1)</span>, <span class="m">b = −1 + 1 = 0</span>. '
         'The new z is <span class="m">1</span>, so the example is now correct.'),
        ('How many parameters does a fully connected network with 784 inputs, 30 hidden units and 10 outputs have '
         '(with a bias in each layer)?',
         'First layer <span class="m">784·30 + 30 = 23,550</span>; second layer <span class="m">30·10 + 10 = 310'
         '</span>. Total <span class="m">23,550 + 310 = 23,860</span>.'),
        ('Take <span class="m">W<sub>1</sub> = [[1, 2], [0, 1]]</span>, <span class="m">W<sub>2</sub> = [[2, 0], [1, 1]]'
         '</span> and a two-layer network without activations. Compute the output for <span class="m">x = (1, 1)</span> '
         'in two ways. Can the network be reduced to one layer?',
         '<span class="m">W<sub>1</sub>x = (3, 1)</span>, <span class="m">W<sub>2</sub>(3, 1) = (6, 4)</span>. The product '
         'is <span class="m">W<sub>2</sub>W<sub>1</sub> = [[2, 4], [1, 3]]</span> and <span class="m">[[2, 4], [1, 3]]'
         '(1, 1) = (6, 4)</span>. Yes: two linear layers are equivalent to one linear layer, which is why the hidden '
         'activation must be nonlinear.'),
        ('In the backpropagation example, <span class="m">∂L/∂w<sub>2</sub> ≈ −0.0861</span> and '
         '<span class="m">w<sub>2</sub> = −0.4</span>. After one gradient descent step with <span class="m">η = 0.5'
         '</span>, what is <span class="m">w<sub>2</sub></span>, and does the loss go up or down?',
         '<span class="m">w<sub>2</sub> ← −0.4 − 0.5 · (−0.0861) ≈ −0.357</span>. Because the gradient is negative, '
         '<span class="m">w<sub>2</sub></span> increases; for a small step the loss decreases (the direction opposite to '
         'the gradient is the direction in which the loss falls). If the step is too large, this guarantee no longer '
         'holds.'),
        ('A network\'s training loss falls every epoch, but its validation loss starts to rise after epoch 12. What does '
         'this show and what can be done?',
         'Overfitting: the network has started to learn details specific to the training data. One can stop at epoch 12 '
         '(early stopping), add a weight penalty, shrink the network or use more data. The choice is made with the '
         'validation set, not the test set.'),
    ],
    ileri=[
        'M. Nielsen, <em>Neural Networks and Deep Learning</em> (2015, online): derives backpropagation step by step '
        'with a small network and a handwritten-digit example.',
        'S. Haykin, <em>Neural Networks and Learning Machines</em> (3rd ed., 2009): a textbook treatment of all topics '
        'of the course, from the perceptron to radial basis function networks and the Hopfield network.',
        'I. Goodfellow, Y. Bengio and A. Courville, <em>Deep Learning</em> (2016): presents the forward pass and '
        'backpropagation as the mathematical foundation of deep learning.',
    ],
)
