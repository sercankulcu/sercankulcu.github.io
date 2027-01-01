# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 5 lecture notes, Deep Learning: convolution and pooling, momentum, Adam and normalization, self-attention and transformers, with worked examples.',
    lead=('To build a phone app that recognizes plant diseases from a photo of a leaf, the engineer does not write rules '
          'or features describing each disease. Instead, the photos and their labels are fed to a network, which learns '
          'the edges, textures and spots on its own. Deep learning is the course about this idea: learning representations from raw '
          'data, layer by layer. These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand: convolution and pooling on images, the tools that make a deep network '
          'trainable, and the self-attention at the heart of transformers.'),
    ciktilar=[
        ('Representation learning', 'Explain, with an example, what separates deep learning from hand-designed features: '
                                    'layers learn increasingly abstract representations from raw data.'),
        ('Convolution and pooling', 'Apply a filter to a small image, compute output sizes and parameter counts, and '
                                    'do pooling by hand.'),
        ('Training tools', 'Compute a few steps of SGD, momentum and Adam; say why we use batch normalization and '
                           'residual connections.'),
        ('Attention', 'Compute self-attention weights and output for a three-element sequence; explain why '
                      'transformers need position information supplied separately.'),
        ('Where the course fits', 'State what separates deep learning from neural networks, classical machine learning, '
                                'computer vision and generative models.'),
    ],
    giris=[
        'In classical machine learning much of the work goes into feature design: edge histograms are extracted from an '
        'image or word counts from a text, and the model is built on those features. In deep learning the model takes the '
        'raw data (pixels, audio samples, words) directly and discovers the intermediate features, the '
        '<em>representations</em>, during training. Early layers pick up simple patterns (edges, audio frequencies), '
        'later layers combine them (corners, eyes, syllables), and the final layers capture the abstract concepts that '
        'decide the class (a leaf spot, the meaning of a word).',
        'Three things make this practical: very large labeled datasets, GPUs that compute in parallel, and architectures '
        'that can actually be trained. Most of the ideas are decades old; the breakthrough of 2012 came when they finally '
        'met these three resources. The course is therefore about more than just "more layers". Each architecture builds '
        'an <em>assumption</em> into the model: a convolutional network says "the same pattern can occur anywhere in the image", a recurrent network '
        'says "a sequence is read in order", a transformer says "every element may look directly at any other, however '
        'far away it is". Choosing the right assumption matters at least as much as depth.',
        ('h3', 'How the course is organized'),
        'The course falls into three parts: <strong>architectures</strong> (convolutional networks, recurrent '
        'networks, transformers), <strong>training techniques</strong> (optimizers, which update the weights; normalization; dropout, which switches off random units during training; and data augmentation, which adds cropped and rotated copies of the examples) and <strong>transfer</strong> (adapting a pretrained model to a new task). Backpropagation and '
        'gradient descent are assumed from <a href="Chapter_04_Neural_Networks.html">Neural Networks</a>; loss, '
        'generalization and the validation set come from <a href="Chapter_03_Machine_Learning.html">Machine '
        'Learning</a>. On that foundation the course builds architectures and training practice.',
    ],
    cekirdek=[
        dict(baslik='Convolution and pooling', govde=[
            'Feeding an image to an ordinary fully connected network raises two problems. The first is the number of '
            'parameters: producing an intermediate output of 24×24×6 = 3456 values from a tiny 28×28 image takes '
            '784 · 3456 = 2,709,504 weights in a fully connected layer. The second is that a pattern such as a vertical '
            'edge means the same thing anywhere in the image, yet such a layer has to learn it separately for every '
            'position. <strong>Convolution</strong> solves both problems: a small <em>filter</em> (kernel) slides over '
            'the image and computes a weighted sum with the same weights at every position, so the weights are shared '
            'across positions.',
            ('tanim', 'Convolution (strictly, cross-correlation)', 'Apply a <span class="m">k × k</span> filter to an '
             '<span class="m">n × n</span> image, moving it <span class="m">s</span> pixels at a time (the <em>stride</em>) and adding <span class="m">p</span> rows or columns of zeros on every side (the <em>padding</em>), and the output has side <span class="m">(n − k + 2p)/s + 1</span> (with the division rounded down). Each output '
             'value is the sum of the element-wise products of the filter and the image window beneath it. Libraries do '
             'not flip the filter; mathematicians call this cross-correlation, while deep learning calls it '
             '"convolution".'),
            ('ornek', 'A vertical-edge filter', '<p>In a 5×5 binary image the left two columns are 1 and the rest are 0, '
             'except that the third column is also 1 in the third and fourth rows (so the edge is not straight). The '
             'filter is a 3×3 kernel with every row equal to <span class="m">[1, 0, −1]</span>; with stride 1 and no '
             'padding the output side is <span class="m">(5 − 3)/1 + 1 = 3</span>.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Image</th><td></td><td></td><td></td><td></td>'
             '</tr></thead><tbody><tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Top-left window</strong> (rows 1–3, columns 1–3): the three rows contribute '
             '<span class="m">(1 + 0 − 0) + (1 + 0 − 0) + (1 + 0 − 1) = 1 + 1 + 0 = 2</span>.</li>'
             '<li><strong>Top-middle window</strong> (columns 2–4): <span class="m">(1 − 0) + (1 − 0) + (1 − 0) = 3</span>.</li>'
             '<li><strong>Top-right window</strong> (columns 3–5): <span class="m">0 + 0 + (1 − 0) = 1</span>.</li>'
             '<li><strong>The other six windows</strong> are computed the same way. The output is '
             '<span class="m">[[2, 3, 1], [1, 3, 2], [1, 3, 2]]</span>; the large values in the middle column mark the '
             'edge where the image changes from 1 to 0.</li>'
             '<li><strong>Pooling.</strong> Take another 4×4 feature map '
             '<span class="m">[[1,3,2,0],[4,2,0,1],[0,1,5,2],[2,3,1,1]]</span>. Taking the largest value in each '
             'non-overlapping 2×2 window (<em>max pooling</em>) gives <span class="m">[[4, 2], [3, 5]]</span>; taking '
             'the average gives <span class="m">[[2.5, 0.75], [1.5, 2.25]]</span>. Either way, the map shrinks to a quarter of its size.</li></ol>'
             '<p>In a real network nobody writes the filter by hand; its weights are learned during training. First-layer '
             'filters typically end up as detectors of edges and color transitions.</p>'),
            ('tablo', ['Layer', 'Output size', 'Parameters'],
             [['Input', '28 × 28 × 1', '0'],
              ['Convolution 5×5, 6 filters', '24 × 24 × 6', '5·5·1·6 + 6 = 156'],
              ['Max pooling 2×2', '12 × 12 × 6', '0'],
              ['Convolution 5×5, 16 filters', '8 × 8 × 16', '5·5·6·16 + 16 = 2416'],
              ['Max pooling 2×2', '4 × 4 × 16', '0']]),
            'The table shows a small LeNet-style network. When the input consists of several maps, a filter covers all of them: in the second convolution each filter has 5·5·6 weights and one bias. The first convolution layer needs only 156 parameters, whereas '
            'a fully connected layer would need 2.7 million weights for the same output. Pooling has no learned '
            'parameters; it reduces the size and makes the network robust to shifts of a few pixels. From layer to layer '
            'the image gets smaller and the number of filters grows, as spatial detail gives way to abstract features.',
            ('hata', '<p>Believing that convolution also makes the network robust to rotation or scaling. Weight sharing '
             'helps only with <em>translation</em>: if a pattern moves elsewhere in the image, the same filter gives the '
             'same response. To handle rotation and changes of scale, the network has to see them in the data, which '
             'means teaching them through data augmentation.</p>'),
        ]),
        dict(baslik='Training a deep network: momentum, Adam and normalization', govde=[
            'The loss of a deep network depends on millions of parameters, and it is not a smooth bowl: it is steep in '
            'some directions and almost flat in others, with valleys and saddle points (points that are a minimum in one direction and a maximum in another). In deep learning the gradient is computed not from all the data but from a small random part of it, a <em>mini-batch</em>; gradient descent done this way is called <em>SGD</em> (stochastic gradient descent). SGD looks only at the current gradient at each step, and there are two common ways to improve on '
            'it. <em>Momentum</em> also takes accumulated past gradients into account: <span class="m">v ← βv + g</span>, '
            '<span class="m">w ← w − ηv</span>; it picks up speed in directions where the gradient is consistent '
            'and damps itself out where the gradient oscillates. <em>Adam</em> keeps both an exponential average of the gradient '
            '(<span class="m">m</span>) and of its square (<span class="m">v</span>) and sets the step to '
            '<span class="m">η · m̂ / (√v̂ + ε)</span>. The updates are <span class="m">m ← β<sub>1</sub>m + (1 − β<sub>1</sub>)g</span> and <span class="m">v ← β<sub>2</sub>v + (1 − β<sub>2</sub>)g<sup>2</sup></span>; at step <span class="m">t</span> the averages are corrected as <span class="m">m̂ = m/(1 − β<sub>1</sub><sup>t</sup>)</span> and <span class="m">v̂ = v/(1 − β<sub>2</sub><sup>t</sup>)</span>, and <span class="m">ε</span> is a small number that prevents division by zero. In this way each parameter\'s step is divided by the scale of its own gradient.',
            ('ornek', 'Three optimizers, one loss', '<p>Loss <span class="m">L(w) = w<sup>2</sup></span> (gradient '
             '<span class="m">2w</span>), start <span class="m">w = 1</span>, <span class="m">η = 0.1</span>. Momentum '
             'uses <span class="m">β = 0.9</span>; Adam uses <span class="m">β<sub>1</sub> = 0.9</span>, '
             '<span class="m">β<sub>2</sub> = 0.999</span>, and <span class="m">ε</span> is negligibly small.</p>'
             '<ol class="nt-steps">'
             '<li><strong>SGD.</strong> <span class="m">g = 2</span>: <span class="m">w = 1 − 0.1·2 = 0.8</span>. '
             'Then <span class="m">g = 1.6</span>: <span class="m">w = 0.64</span>.</li>'
             '<li><strong>Momentum.</strong> <span class="m">v = 0.9·0 + 2 = 2</span>, <span class="m">w = 1 − 0.2 = 0.8</span>. '
             'Second step: <span class="m">g = 1.6</span>, <span class="m">v = 0.9·2 + 1.6 = 3.4</span>, '
             '<span class="m">w = 0.8 − 0.34 = 0.46</span>.</li>'
             '<li><strong>Adam, step 1.</strong> <span class="m">m = 0.1·2 = 0.2</span>, '
             '<span class="m">v = 0.001·4 = 0.004</span>. Because both averages start at zero, they are bias-corrected: '
             '<span class="m">m̂ = 0.2/(1 − 0.9) = 2</span>, <span class="m">v̂ = 0.004/(1 − 0.999) = 4</span>. The step is '
             '<span class="m">0.1 · 2/√4 = 0.1</span>, so <span class="m">w = 0.9</span>.</li>'
             '<li><strong>Adam, step 2.</strong> <span class="m">g = 1.8</span>; <span class="m">m = 0.36</span>, '
             '<span class="m">v ≈ 0.007236</span>; <span class="m">m̂ = 0.36/(1 − 0.9<sup>2</sup>) ≈ 1.895</span>, <span class="m">v̂ = 0.007236/(1 − 0.999<sup>2</sup>) ≈ 3.620</span>. '
             'The step is <span class="m">≈ 0.0996</span>, <span class="m">w ≈ 0.8004</span>.</li></ol>'
             '<p>Whether the gradient is 2 or 200, Adam\'s first two steps are almost exactly <span class="m">η</span>, '
             'because the scale of the gradient cancels out. Momentum drops to <span class="m">w ≈ 0.062</span> at the '
             'third step and overshoots 0 at the fourth, while SGD is still creeping along at 0.512 after the third '
             'step.</p>'),
            ('h3', 'Batch normalization'),
            'Learning becomes harder when the distribution of each layer\'s inputs drifts during training. <em>Batch '
            'normalization</em> rescales the values in a mini-batch to mean 0 and variance 1, then scales and shifts them '
            'again with learned parameters <span class="m">γ</span> and <span class="m">β</span>: '
            '<span class="m">y = γ · (x − μ)/√(σ<sup>2</sup> + ε) + β</span>.',
            ('ornek', 'Normalizing four values', '<p>The inputs of one neuron over a mini-batch are '
             '<span class="m">2, 4, 6, 8</span>; <span class="m">γ = 2</span>, <span class="m">β = 1</span>, and '
             '<span class="m">ε</span> is neglected.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean</strong> <span class="m">μ = 5</span>; <strong>variance</strong> '
             '<span class="m">σ<sup>2</sup> = (9 + 1 + 1 + 9)/4 = 5</span>, <span class="m">σ ≈ 2.236</span>.</li>'
             '<li><strong>Normalize:</strong> <span class="m">(x − 5)/2.236 ≈ −1.342, −0.447, 0.447, 1.342</span>.</li>'
             '<li><strong>Scale and shift:</strong> <span class="m">2z + 1 ≈ −1.683, 0.106, 1.894, 3.683</span>.</li></ol>'
             '<p>During training, batch normalization uses the statistics of the current batch; at inference time it '
             'uses moving averages accumulated during training.</p>'),
            'Very deep networks face one more problem: on its way back, the gradient is multiplied layer after layer and '
            'can vanish. A <em>residual connection</em> builds the layer as <span class="m">y = x + F(x)</span>; its '
            'derivative is <span class="m">1 + F\'(x)</span>, so the gradient can flow straight through the skip path. In '
            'a plain 20-layer network where every layer has a local derivative of 0.5, the gradient shrinks to '
            '<span class="m">0.5<sup>20</sup> ≈ 10<sup>−6</sup></span>; with residual connections and '
            '<span class="m">F\' = 0.05</span> the product is <span class="m">1.05<sup>20</sup> ≈ 2.65</span> (the '
            'values are illustrative). This direct path is one reason ResNet\'s 152 layers can be trained.',
            ('hata', '<p>Assuming that Adam removes the need to tune the learning rate. In the example above, taking '
             '<span class="m">η = 2</span> gives <span class="m">w = 1 − 2 = −1</span> at the first step: the loss does '
             'not decrease, it stays at <span class="m">L = 1</span>. The step size is typically about <span class="m">η</span>, '
             'and choosing the right scale is still up to you.</p>'),
        ]),
        dict(baslik='Self-attention and transformers', govde=[
            'Recurrent networks (RNN, LSTM) read a sequence step by step while carrying a state, so information '
            'connecting two distant elements has to pass through that state many times. <em>Attention</em> shortens this '
            'path: each element looks directly at every element of the sequence and uses weights to decide how much '
            'importance to give each one. The transformer architecture drops recurrence entirely and moves information between elements by attention alone.',
            ('tanim', 'Scaled dot-product self-attention', 'For every element a query <span class="m">q</span>, a key '
             '<span class="m">k</span> and a value <span class="m">v</span> vector are produced (the input times learned '
             'matrices). The output is <span class="m">softmax(QK<sup>T</sup>/√d) · V</span>: the dot product of the '
             'query with each key is divided by <span class="m">√d</span> and turned into a weight by softmax, and the values are summed using those weights. Here Q, K and V are the matrices whose rows are the q, k and v vectors of the elements, and <span class="m">d</span> is the length of a key vector. <em>Softmax</em> raises <span class="m">e</span> to each number and divides by the sum of the results, so the weights are positive and add up to 1.'),
            ('ornek', 'Attention in a three-element sequence', '<p>The vectors of three elements are '
             '<span class="m">x<sub>1</sub> = (1, 0)</span>, <span class="m">x<sub>2</sub> = (0, 1)</span>, '
             '<span class="m">x<sub>3</sub> = (1, 1)</span>. To keep the numbers small we take the query, key and value '
             'matrices to be the identity (so <span class="m">q = k = v = x</span>), with '
             '<span class="m">d = 2</span>. We compute the output for the third element.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Dot products.</strong> <span class="m">q<sub>3</sub>·k<sub>1</sub> = 1</span>, '
             '<span class="m">q<sub>3</sub>·k<sub>2</sub> = 1</span>, <span class="m">q<sub>3</sub>·k<sub>3</sub> = 2</span>.</li>'
             '<li><strong>Scaling.</strong> Dividing by <span class="m">√2 ≈ 1.414</span> gives '
             '<span class="m">0.707; 0.707; 1.414</span>.</li>'
             '<li><strong>Softmax.</strong> <span class="m">e<sup>0.707</sup> ≈ 2.028</span>, '
             '<span class="m">e<sup>1.414</sup> ≈ 4.113</span>; the sum is <span class="m">≈ 8.169</span>. The weights are '
             '<span class="m">≈ 0.248; 0.248; 0.503</span>.</li>'
             '<li><strong>Output.</strong> <span class="m">0.248·(1, 0) + 0.248·(0, 1) + 0.503·(1, 1) ≈ (0.752; 0.752)</span>.</li></ol>'
             '<p>The third element paid the most attention to itself (weight 0.503) and split the rest equally between '
             'the other two. During training the matrices are learned so that the weights concentrate on whichever '
             'elements are useful for the task; in translation, for example, a pronoun attends to '
             'the noun it refers to.</p>'),
            'Why divide by <span class="m">√d</span>? As the dimension grows, dot products get larger in magnitude, and '
            'at extreme values softmax puts nearly all the weight on a single element, so its gradient starts to vanish. '
            'The division counteracts this. A transformer block runs several copies of this attention in parallel as '
            '<em>heads</em>, then adds a small feedforward network, residual connections and layer normalization, and '
            'many such blocks are stacked. Because the attention matrix covers every pair of elements, its cost grows '
            'with the square of the sequence length; but all the positions can be computed in parallel, so training on '
            'GPUs is usually much faster than for an RNN. This scalability underlies the large language models you will meet in '
            '<a href="Chapter_06_Natural_Language_Processing.html">Natural Language Processing</a>.',
            ('hata', '<p>Assuming that self-attention knows the order of the elements. In the calculation above, '
             'permuting the elements simply permutes the outputs in the same way; attention treats the elements as a '
             '<em>set</em>. That is why '
             'transformers add a <em>positional encoding</em> to every input. Without it, "dog bit man" cannot be told '
             'from "man bit dog".</p>'),
        ]),
    ],
    ozet=[
        'Deep learning learns representations from raw data, layer by layer, instead of using hand-designed features; '
        'each architecture builds in an assumption (convolution: the same pattern can occur anywhere; attention: every '
        'element can look at every other).',
        'Convolution scans the image with a small shared filter; the output side is '
        '<span class="m">(n − k + 2p)/s + 1</span>, and the parameter count depends on the filter size, not the image '
        'size. Pooling shrinks the size.',
        'Momentum accumulates past gradients and Adam divides the step by the gradient scale; batch normalization and '
        'residual connections make very deep networks trainable.',
        'Self-attention turns each element into a weighted sum of all elements with '
        '<span class="m">softmax(QK<sup>T</sup>/√d)V</span>; because it does not know order, positional encoding is '
        'needed.',
        'Deep learning needs large datasets and GPUs; on small tabular data, classical methods are often good enough '
        'and cheaper.',
    ],
    sorular=[
        ('The input is 32×32×3 (RGB). A convolution layer with 16 filters of 3×3, stride 1, padding 1 on every side is '
         'applied, followed by 2×2 max pooling (stride 2). Find the output sizes and the parameter count of the '
         'convolution layer.',
         'The convolution output is <span class="m">(32 − 3 + 2)/1 + 1 = 32</span>, so 32×32×16. Parameters: '
         '<span class="m">3·3·3·16 + 16 = 448</span>. After pooling: 16×16×16. (A fully connected layer producing '
         '16384 outputs from the same 3072 inputs would need 3072·16384 = 50,331,648 weights.)'),
        ('<span class="m">L(w) = w<sup>2</sup></span>, <span class="m">w = 2</span>, <span class="m">η = 0.1</span>, '
         'momentum <span class="m">β = 0.9</span>. What is <span class="m">w</span> after two momentum steps?',
         'Step 1: <span class="m">g = 4</span>, <span class="m">v = 4</span>, <span class="m">w = 2 − 0.4 = 1.6</span>. '
         'Step 2: <span class="m">g = 3.2</span>, <span class="m">v = 0.9·4 + 3.2 = 6.8</span>, '
         '<span class="m">w = 1.6 − 0.68 = 0.92</span>. (Two SGD steps would have given '
         '<span class="m">1.6</span> and then <span class="m">1.28</span>.)'),
        ('The inputs of a neuron over a batch are <span class="m">3, 5, 9, 11</span>. Let <span class="m">γ = 1</span>, '
         '<span class="m">β = 0</span> and neglect <span class="m">ε</span>. Find the batch normalization outputs.',
         '<span class="m">μ = 7</span>; deviations <span class="m">−4, −2, 2, 4</span>; '
         '<span class="m">σ<sup>2</sup> = (16 + 4 + 4 + 16)/4 = 10</span>, <span class="m">σ ≈ 3.162</span>. The outputs '
         'are <span class="m">≈ −1.265, −0.632, 0.632, 1.265</span>: mean 0, variance 1.'),
        ('In self-attention let <span class="m">x<sub>1</sub> = (2, 0)</span>, <span class="m">x<sub>2</sub> = (0, 2)</span>, '
         '<span class="m">q = k = v = x</span>, <span class="m">d = 2</span>. Compute the attention weights and the '
         'output of the first element.',
         'The dot products are <span class="m">4</span> and <span class="m">0</span>; dividing by <span class="m">√2</span> '
         'gives <span class="m">2.828</span> and <span class="m">0</span>. <span class="m">e<sup>2.828</sup> ≈ 16.92</span>, '
         '<span class="m">e<sup>0</sup> = 1</span>; the weights are <span class="m">16.92/17.92 ≈ 0.944</span> and '
         '<span class="m">0.056</span>. The output is <span class="m">0.944·(2, 0) + 0.056·(0, 2) ≈ (1.888; 0.112)</span>.'),
        ('In a plain 20-layer network every layer has local derivative 0.5. By how much does the gradient reaching a '
         'weight at the start of the network shrink under this product? What would the result be if every layer were a '
         'residual block <span class="m">y = x + F(x)</span> with <span class="m">F\' = 0.05</span>?',
         'In the plain network <span class="m">0.5<sup>20</sup> ≈ 9.5 × 10<sup>−7</sup></span>: the gradient all but '
         'disappears. With residual blocks the product is <span class="m">1.05<sup>20</sup> ≈ 2.65</span>: the gradient '
         'does not vanish. (The values are illustrative; in reality derivatives vary from layer to layer.)'),
        ('A hospital wants to predict patient readmission from a table of 600 rows and 15 columns. Would you suggest a '
         'deep network or a classical method? Why?',
         'A classical method (logistic regression or gradient-boosted trees, that is, many decision trees in which each new one reduces the error left by the earlier ones). On small tabular data a deep network tends '
         'to overfit and is costly to set up and tune, and the table\'s features are already meaningful. Deep learning '
         'shines on raw, high-dimensional data (images, audio, text) and on large datasets. This distinction extends the '
         'model-selection theme of <a href="Chapter_03_Machine_Learning.html">Machine Learning</a>.'),
    ],
    ileri=[
        'I. Goodfellow, Y. Bengio and A. Courville, <em>Deep Learning</em> (2016), Chapters 8 and 9: optimization for '
        'deep models and convolutional networks at textbook level.',
        'A. Zhang, Z. Lipton, M. Li and A. Smola, <em>Dive into Deep Learning</em> (2023): covers every topic with '
        'running code, so you can run the convolution, Adam and attention examples yourself.',
        'S. Prince, <em>Understanding Deep Learning</em> (2023): explains the same architectures and training '
        'techniques with intuitive figures and plain mathematics.',
    ],
)
