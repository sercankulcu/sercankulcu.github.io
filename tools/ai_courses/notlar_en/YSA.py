# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 4 lecture notes, Artificial Neural Networks: the artificial neuron and the perceptron, multilayer networks and XOR, backpropagation, with worked examples.',
    lead=('Every day a postal service has to read thousands of handwritten digits on envelopes, yet nobody can write a rule '
          'that covers every way people draw a "four". Neural networks tackle the job differently. They connect many '
          'small units in layers, each unit taking a weighted sum and passing it through a simple function, and they learn the '
          'weights from examples. This course explains what a single unit does, why units have to be stacked in layers, and '
          'how the error is passed back to the weights. These notes introduce the course and work through its three '
          'core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('The artificial neuron', 'Compute a neuron\'s weighted sum and activation output, and apply the perceptron learning '
                                  'rule by hand to a small data set.'),
        ('Linear separability', 'Explain why a single-layer perceptron cannot learn XOR and show how a hidden layer '
                                'solves the problem.'),
        ('Forward pass', 'Compute the prediction of a small multilayer network layer by layer, and count its '
                         'parameters.'),
        ('Backpropagation', 'Compute the gradient of a weight with the chain rule, check it against a numerical '
                            'derivative, and carry out a gradient descent step.'),
        ('Where the course fits', 'Explain what distinguishes neural networks from machine learning, deep learning, '
                                'optimization and neuroevolution.'),
    ],
    giris=[
        'In machine learning, a model is a function learned from examples. The neural networks course fixes the form of '
        'that function: it is built by connecting simple, identical units in layers. A single unit does very little, '
        'but with enough units and a nonlinear activation function, a network can learn complicated boundaries and '
        'relationships. So the first question of the course is "what can a single unit compute, and what is beyond '
        'it?"',
        'The second question is about training. If a network has thousands of weights, how do we work out how much each '
        'one contributed to the error? The answer is backpropagation. It is not a new learning method but an efficient '
        'way of computing the gradient of the loss with the chain rule. The weights are then updated by the gradient '
        'descent already familiar from <a href="Chapter_03_Machine_Learning.html">Machine Learning</a>.',
        ('h3', 'What does the course assume?'),
        'The chain rule and partial derivatives are the language of this course, and matrix-vector multiplication lets us '
        'write a whole layer in a single line. Every calculation in these notes is small enough to do by hand, using networks with '
        'two or three weights. Real networks involve exactly the same calculation, only far more of it.',
    ],
    cekirdek=[
        dict(baslik='The artificial neuron and the perceptron', govde=[
            'An artificial neuron multiplies its inputs by weights, sums them, adds a bias and passes the result through '
            'an activation function. The weights express how important each input is, and the bias determines how easily the unit '
            '"fires".',
            ('tanim', 'Artificial neuron', '<span class="m">z = w<sub>1</sub>x<sub>1</sub> + … + w<sub>n</sub>x<sub>n</sub>'
             ' + b</span> is the weighted sum and <span class="m">y = f(z)</span> is the output. In a perceptron, '
             '<span class="m">f</span> is a step function: <span class="m">y = 1</span> if <span class="m">z ≥ 0</span>, '
             'and <span class="m">y = 0</span> otherwise.'),
            'The perceptron learning rule is very simple. For each example, the prediction <span class="m">y</span> is '
            'compared with the target <span class="m">t</span>. If they agree, nothing happens; otherwise the weights are '
            'corrected in proportion to the error: <span class="m">w<sub>i</sub> ← w<sub>i</sub> + η(t − y)x<sub>i</sub>'
            '</span> and <span class="m">b ← b + η(t − y)</span>, where <span class="m">η</span> is the learning rate.',
            ('ornek', 'Learning the OR function', '<p>There are four examples: <span class="m">(0,0)→0, (0,1)→1, (1,0)→1, (1,1)→1'
             '</span>. We start with <span class="m">w = (0, 0)</span>, <span class="m">b = 0</span> and '
             '<span class="m">η = 1</span>, and present the examples repeatedly in this order. One pass through all four examples is called an <em>epoch</em>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Epoch 1, (0,0):</strong> <span class="m">z = 0</span>, so <span class="m">y = 1</span>, but the target is 0. '
             'The error is <span class="m">−1</span>, giving <span class="m">b = −1</span>; the weights stay at <span class="m">(0, 0)</span>.</li>'
             '<li><strong>Epoch 1, (0,1):</strong> <span class="m">z = −1</span>, so <span class="m">y = 0</span>, but the target is 1. '
             'The error is <span class="m">+1</span>, giving <span class="m">w = (0, 1)</span> and <span class="m">b = 0</span>. '
             'The next two examples are classified correctly.</li>'
             '<li><strong>Epoch 2, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, target 0, so '
             '<span class="m">b = −1</span>.</li>'
             '<li><strong>Epoch 2, (1,0):</strong> <span class="m">z = −1</span>, <span class="m">y = 0</span>, target 1, so '
             '<span class="m">w = (1, 1)</span> and <span class="m">b = 0</span>. (1,1) is classified correctly.</li>'
             '<li><strong>Epoch 3, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, target 0, so '
             '<span class="m">b = −1</span>. The other three examples are correct.</li>'
             '<li><strong>Epoch 4:</strong> all four examples are classified without error, and training stops.</li></ol>'
             '<p>The result is <span class="m">w = (1, 1)</span>, <span class="m">b = −1</span>: the neuron outputs 1 whenever '
             '<span class="m">x<sub>1</sub> + x<sub>2</sub> − 1 ≥ 0</span>. As a check, '
             '<span class="m">(0,0)→−1→0</span>, <span class="m">(0,1)→0→1</span>, <span class="m">(1,0)→0→1</span> and '
             '<span class="m">(1,1)→1→1</span>. Five corrections were enough to find the right rule.</p>'),
            'The perceptron comes with a guarantee: if the classes can be separated by a line (a hyperplane in higher '
            'dimensions), that is, if they are <em>linearly separable</em>, the rule finds correct weights in a finite '
            'number of steps. OR is linearly separable. For classes that are not, there is no such guarantee.',
            ('hata', '<p>Leaving out the bias. Without a bias, a neuron\'s decision boundary always passes through the origin. In '
             'the example above, without <span class="m">b</span> the value of <span class="m">z</span> for '
             '<span class="m">(0,0)</span> would always be 0, so that example, whose output must be 0, could never be '
             'classified correctly.</p>'),
        ]),
        dict(baslik='Multilayer networks and XOR', govde=[
            'The decision boundary of a single neuron is a straight line. In 1969 Minsky and Papert showed that a single-layer '
            'perceptron cannot learn XOR, the function that gives 1 when exactly one of its two inputs is 1 (<span class="m">(0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0</span>), and a short proof '
            'shows why. For <span class="m">(0,0)</span> to give 0 we need <span class="m">b &lt; 0</span>. For '
            '<span class="m">(0,1)</span> and <span class="m">(1,0)</span> we need <span class="m">w<sub>2</sub> + b ≥ 0'
            '</span> and <span class="m">w<sub>1</sub> + b ≥ 0</span>. Adding these gives '
            '<span class="m">w<sub>1</sub> + w<sub>2</sub> + 2b ≥ 0</span>, and therefore '
            '<span class="m">w<sub>1</sub> + w<sub>2</sub> + b ≥ −b &gt; 0</span>. But for '
            '<span class="m">(1,1)</span> we needed <span class="m">w<sub>1</sub> + w<sub>2</sub> + b &lt; 0</span>. '
            'This is a contradiction, so no such line exists.',
            'The remedy is to place a <strong>hidden layer</strong> between the input and the output. The hidden units map the inputs '
            'into a new space, and in that space the output unit can solve the problem linearly.',
            ('ornek', 'Solving XOR with two hidden units', '<p>Here the weights are chosen by hand rather than learned. Every unit uses '
             'a step function (output 1 if <span class="m">z ≥ 0</span>).</p>'
             '<ul><li>Hidden unit <span class="m">h<sub>1</sub></span> (acts like OR): '
             '<span class="m">z = x<sub>1</sub> + x<sub>2</sub> − 0.5</span>.</li>'
             '<li>Hidden unit <span class="m">h<sub>2</sub></span> (acts like AND: 1 only if both inputs are 1): '
             '<span class="m">z = x<sub>1</sub> + x<sub>2</sub> − 1.5</span>.</li>'
             '<li>Output: <span class="m">z = h<sub>1</sub> − h<sub>2</sub> − 0.5</span>.</li></ul>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>(x<sub>1</sub>, x<sub>2</sub>)</th>'
             '<th>h<sub>1</sub></th><th>h<sub>2</sub></th><th>output z</th><th>output</th></tr></thead><tbody>'
             '<tr><td>(0, 0)</td><td>0 (z = −0.5)</td><td>0 (z = −1.5)</td><td>−0.5</td><td>0</td></tr>'
             '<tr><td>(0, 1)</td><td>1 (z = 0.5)</td><td>0 (z = −0.5)</td><td>0.5</td><td>1</td></tr>'
             '<tr><td>(1, 0)</td><td>1 (z = 0.5)</td><td>0 (z = −0.5)</td><td>0.5</td><td>1</td></tr>'
             '<tr><td>(1, 1)</td><td>1 (z = 1.5)</td><td>1 (z = 0.5)</td><td>−0.5</td><td>0</td></tr>'
             '</tbody></table></div>'
             '<p>All four outputs agree with XOR. The hidden layer has mapped the points into the '
             '<span class="m">(h<sub>1</sub>, h<sub>2</sub>)</span> space, sending <span class="m">(0,0)→(0,0)</span>, '
             '<span class="m">(0,1)</span> and <span class="m">(1,0)→(1,0)</span>, and <span class="m">(1,1)→(1,1)</span>. '
             'In that space the two classes are separated by the line <span class="m">h<sub>1</sub> − h<sub>2</sub> = 0.5'
             '</span>.</p>'),
            ('h3', 'Activation functions'),
            'A hidden layer is only useful if its activation function is nonlinear. The derivative of the step '
            'function is 0 everywhere except at the jump, so networks trained with gradients use functions with an informative derivative instead. Here are some values of three common choices:',
            ('tablo', ['z', 'Sigmoid 1/(1 + e<sup>−z</sup>)', 'tanh(z)', 'ReLU max(0, z)'],
             [['−2', '0.1192', '−0.9640', '0'],
              ['0', '0.5', '0', '0'],
              ['2', '0.8808', '0.9640', '2']]),
            ('hata', '<p>Giving the hidden layer a linear activation. Without a nonlinear activation, two layers collapse into '
             'one: <span class="m">W<sub>2</sub>(W<sub>1</sub>x) = (W<sub>2</sub>W<sub>1</sub>)x</span>. For example, '
             '<span class="m">W<sub>1</sub> = [[1, 2], [0, 1]]</span> and <span class="m">W<sub>2</sub> = [[2, 0], [1, 1]]'
             '</span> multiply to <span class="m">[[2, 4], [1, 3]]</span>. However deep such a network is, it remains a single '
             'linear map and still cannot learn XOR.</p>'),
        ]),
        dict(baslik='Backpropagation', govde=[
            'A network computes its prediction by working from the input to the output (the forward pass). During training, the loss of that '
            'prediction is measured, and we need <span class="m">∂L/∂w</span> for every weight. Because the network is '
            'a composition of nested functions, these derivatives come from the <strong>chain rule</strong>: the error at the '
            'output is passed backward through the network layer by layer, and each weight receives its share. Since the '
            'same intermediate results are reused, computing all the gradients costs roughly as much as one forward pass.',
            ('ornek', 'The gradient in a network with two weights', '<p>The input is <span class="m">x = 1</span> and the target '
             '<span class="m">t = 1</span>. The network is <span class="m">h = σ(w<sub>1</sub>x)</span>, '
             '<span class="m">ŷ = σ(w<sub>2</sub>h)</span> with loss <span class="m">L = ½(ŷ − t)<sup>2</sup></span>, '
             'where σ is the sigmoid function. We start with <span class="m">w<sub>1</sub> = 0.5</span> and '
             '<span class="m">w<sub>2</sub> = −0.4</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Forward pass.</strong> <span class="m">z<sub>1</sub> = w<sub>1</sub>x = 0.5</span>, <span class="m">h = σ(0.5) ≈ 0.6225</span>, '
             '<span class="m">z<sub>2</sub> = −0.4 · 0.6225 ≈ −0.2490</span>, '
             '<span class="m">ŷ = σ(−0.2490) ≈ 0.4381</span> and <span class="m">L ≈ 0.1579</span>.</li>'
             '<li><strong>Error at the output.</strong> <span class="m">∂L/∂ŷ = ŷ − t ≈ −0.5619</span>. The derivative of the sigmoid '
             'is <span class="m">σ\'(z) = σ(z)(1 − σ(z))</span>, so <span class="m">σ\'(z<sub>2</sub>) = '
             '0.4381 · 0.5619 ≈ 0.2462</span>, and therefore <span class="m">δ<sub>2</sub> = ∂L/∂z<sub>2</sub> ≈ '
             '−0.5619 · 0.2462 ≈ −0.1383</span>.</li>'
             '<li><strong>Second weight.</strong> <span class="m">∂L/∂w<sub>2</sub> = δ<sub>2</sub> · h ≈ '
             '−0.1383 · 0.6225 ≈ −0.0861</span>.</li>'
             '<li><strong>Passing the error back.</strong> <span class="m">∂L/∂h = δ<sub>2</sub> · w<sub>2</sub> ≈ '
             '−0.1383 · (−0.4) ≈ 0.0553</span>, <span class="m">σ\'(z<sub>1</sub>) = 0.6225 · 0.3775 ≈ 0.2350</span>, and so '
             '<span class="m">δ<sub>1</sub> ≈ 0.0553 · 0.2350 ≈ 0.0130</span>.</li>'
             '<li><strong>First weight.</strong> <span class="m">∂L/∂w<sub>1</sub> = δ<sub>1</sub> · x ≈ '
             '0.0130</span>.</li>'
             '<li><strong>Numerical check.</strong> With <span class="m">ε = 10<sup>−6</sup></span>, '
             '<span class="m">(L(w<sub>1</sub> + ε) − L(w<sub>1</sub> − ε)) / 2ε</span> comes to about 0.0130, and the same check for '
             '<span class="m">w<sub>2</sub></span> gives about −0.0861, confirming the backpropagation results.</li>'
             '<li><strong>Gradient descent.</strong> With <span class="m">η = 1</span>, '
             '<span class="m">w<sub>1</sub> ← 0.5 − 0.0130 ≈ 0.4870</span> and '
             '<span class="m">w<sub>2</sub> ← −0.4 + 0.0861 ≈ −0.3139</span>. The new loss is '
             '<span class="m">L ≈ 0.1504</span>, lower than 0.1579.</li></ol>'
             '<p>Look at the signs: the gradient for <span class="m">w<sub>2</sub></span> is negative, so '
             '<span class="m">w<sub>2</sub></span> increased and the output moved slightly closer to the target. Notice too '
             'that <span class="m">δ<sub>1</sub> ≈ 0.013</span> is only about a tenth of <span class="m">δ<sub>2</sub> ≈ '
             '−0.138</span>. At every sigmoid layer the backward-flowing error is multiplied by the weight and by a derivative of at most 0.25, so '
             'unless the weights are large it keeps shrinking. In deep networks this is the vanishing gradient problem, and it is one reason activations such as '
             'ReLU became popular.</p>'),
            'The procedure in this example is the same for any network. Store the intermediate values during the forward '
            'pass; starting from the output, compute each layer\'s δ; write the gradient of each weight as "its own input × the '
            'δ of its unit"; and then update the weights by gradient descent. Comparing the gradient with a numerical derivative is the most '
            'reliable way to test a backpropagation routine you have written yourself.',
            'Gradients are not the only way to set the weights. In the <a href="Chapter_10_Learning_Cars_Simulator.html">Learning Cars Simulator</a>, a genetic '
            'algorithm finds them for a small network without any derivatives. That helps when nobody knows the right '
            'answer and only the final result can be scored.',
            ('hata', '<p>Initializing all the weights to the same value (zero, for example). Units in the same layer then see the '
             'same inputs through the same weights, so they produce the same output and receive the same gradient. After the '
             'update they are still identical, and the layer behaves like a single unit no matter how many units '
             'it has. Small random initial values break this symmetry.</p>'),
        ]),
    ],
    ozet=[
        'An artificial neuron forms a weighted sum of its inputs, adds a bias and passes the result through an '
        'activation function. The perceptron rule changes the weights by <span class="m">η(t − y)x</span>, and only after a '
        'wrong prediction.',
        'A single-layer perceptron can learn only linearly separable classes; XOR is the classic counterexample.',
        'A hidden layer with a nonlinear activation maps the inputs into a new space where the classes become '
        'separable. Without such an activation, the layers collapse into a single linear map.',
        'Backpropagation computes all the gradients with the chain rule at roughly the cost of one forward pass, and gradient '
        'descent then updates the weights. Gradients can be verified against a numerical derivative.',
        'In sigmoid layers the derivative is at most 0.25, so the gradient shrinks as it flows backward. Initialization, '
        'ReLU and regularization all matter for stable training and good generalization.',
    ],
    sorular=[
        ('A neuron has weights <span class="m">w = (2, −1)</span>, bias <span class="m">b = 0.5</span> and input '
         '<span class="m">x = (1, 3)</span>. What is its output with a sigmoid activation?',
         '<span class="m">z = 2·1 + (−1)·3 + 0.5 = −0.5</span>, so the output is <span class="m">σ(−0.5) = 1/(1 + e<sup>0.5</sup>) '
         '≈ 0.3775</span>.'),
        ('A perceptron has <span class="m">w = (0, 1)</span>, <span class="m">b = −1</span> and <span class="m">η = 1</span>. '
         'It is shown the example <span class="m">x = (1, 0)</span> with target <span class="m">t = 1</span> (step: output 1 if '
         '<span class="m">z ≥ 0</span>). What are the weights after the update?',
         '<span class="m">z = 0·1 + 1·0 − 1 = −1</span>, so <span class="m">y = 0</span> and the error is <span class="m">t − y = 1'
         '</span>. Then <span class="m">w = (0 + 1·1, 1 + 1·0) = (1, 1)</span> and <span class="m">b = −1 + 1 = 0</span>. '
         'The new z is <span class="m">1</span>, so the example is now classified correctly.'),
        ('How many parameters does a fully connected network with 784 inputs, 30 hidden units and 10 outputs have '
         '(with biases in each layer)?',
         'The first layer has <span class="m">784·30 + 30 = 23,550</span> and the second <span class="m">30·10 + 10 = 310'
         '</span>, for a total of <span class="m">23,550 + 310 = 23,860</span>.'),
        ('Take <span class="m">W<sub>1</sub> = [[1, 2], [0, 1]]</span>, <span class="m">W<sub>2</sub> = [[2, 0], [1, 1]]'
         '</span> and a two-layer network with no activations. Compute the output for <span class="m">x = (1, 1)</span> '
         'in two different ways. Can the network be reduced to a single layer?',
         '<span class="m">W<sub>1</sub>x = (3, 1)</span> and <span class="m">W<sub>2</sub>(3, 1) = (6, 4)</span>. Alternatively, the product '
         'is <span class="m">W<sub>2</sub>W<sub>1</sub> = [[2, 4], [1, 3]]</span>, and <span class="m">[[2, 4], [1, 3]]'
         '(1, 1) = (6, 4)</span>. So yes: two linear layers are equivalent to one linear layer, which is why the hidden '
         'activation has to be nonlinear.'),
        ('In the backpropagation example, <span class="m">∂L/∂w<sub>2</sub> ≈ −0.0861</span> and '
         '<span class="m">w<sub>2</sub> = −0.4</span>. After one gradient descent step with <span class="m">η = 0.5'
         '</span>, what is <span class="m">w<sub>2</sub></span>, and does the loss rise or fall?',
         '<span class="m">w<sub>2</sub> ← −0.4 − 0.5 · (−0.0861) ≈ −0.357</span>. Since the gradient is negative, '
         '<span class="m">w<sub>2</sub></span> increases, and for a small enough step the loss falls (the loss decreases in the direction opposite to '
         'the gradient). If the step is too large, this guarantee no longer '
         'holds.'),
        ('A network\'s training loss falls every epoch, but its validation loss starts rising after epoch 12. What does '
         'this indicate, and what can be done about it?',
         'This is overfitting: the network has begun to learn details peculiar to the training data. Possible remedies are to stop at epoch 12 '
         '(early stopping), add a weight penalty, make the network smaller or use more data. The choice is made on the '
         'validation set, not the test set.'),
    ],
    ileri=[
        'M. Nielsen, <em>Neural Networks and Deep Learning</em> (2015, online): derives backpropagation step by step '
        'using a small network and a handwritten-digit example.',
        'S. Haykin, <em>Neural Networks and Learning Machines</em> (3rd ed., 2009): a textbook treatment of every topic '
        'in the course, from the perceptron to radial basis function networks and the Hopfield network.',
        'I. Goodfellow, Y. Bengio and A. Courville, <em>Deep Learning</em> (2016): presents the forward pass and '
        'backpropagation as the mathematical foundation of deep learning.',
    ],
)
