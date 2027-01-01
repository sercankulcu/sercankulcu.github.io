# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 36 lecture notes, Embedded AI: memory and compute budgets, quantization, pruning and knowledge distillation, with worked examples.',
    lead=('A smartwatch must notice at once that its wearer has fallen, and it must do so without draining the battery. '
          'Streaming the sensor data to the cloud all day would use up the battery, and no answer would come back when the '
          'connection is down. Yet when we train models on a server, memory and energy barely cross our minds. Embedded AI is the '
          'course that bridges these two worlds: it is about fitting a trained model onto a device with a few hundred '
          'kilobytes of memory, making it run fast, and measuring how much energy it uses. These notes introduce the '
          'course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Resource budget', 'Compute by hand the parameters, operations and activation memory of a convolution layer.'),
        ('Efficient architecture', 'Compare the cost of a standard and a depthwise separable convolution and explain '
                                   'where the saving comes from.'),
        ('Quantization', 'Convert weights to 8-bit integers using a scale factor, find the rounding error and show what '
                         'an outlier does.'),
        ('Pruning and distillation', 'Apply magnitude pruning and compute how temperature softens a teacher\'s output.'),
        ('Where the course fits', 'Explain how embedded AI differs from deep learning, GPU programming, MLOps and '
                                'robotics.'),
    ],
    giris=[
        'In a deep learning course success is usually measured by accuracy, and models grow on the assumption that a '
        'fast server or GPU will run them. Embedded AI drops that assumption. The device\'s memory, compute and battery '
        'are fixed, and the model has to fit within them. The question becomes: <em>how far can a model be shrunk while '
        'losing very little accuracy, and how fast and how economically does the smaller model then run on the '
        'device?</em>',
        'For this reason, accuracy is never the only column in this course\'s performance tables. Model size (flash), '
        'peak memory (SRAM), latency and energy sit in the same row. A highly accurate model is useless if it does not '
        'fit in memory or can run only once a second.',
        ('h3', 'Training on the server, inference on the device'),
        'One distinction clears up many of the misconceptions in this course. Training mostly happens on a server in '
        '32-bit floating point; what reaches the device is a trained, frozen model, and the device only performs '
        '<em>inference</em>: it feeds new data to the model and computes the result. The shrinking steps (quantization, pruning and distillation) take place between these two '
        'stages. The three core sections of these notes show, in turn, how to check whether a model fits a device and how '
        'to make it smaller.',
    ],
    cekirdek=[
        dict(baslik='Memory and compute budget: efficient convolution', govde=[
            'A microcontroller is a small, cheap computer with its processor and memory on a single chip. It has two separate '
            'memories. The weights are stored alongside the program in <em>flash</em>, which keeps its contents without '
            'power, while the intermediate results (the outputs of the layers, or activations) are held in <em>SRAM</em> during inference, and SRAM is often '
            'only a few hundred kilobytes. For each layer we therefore count three things: the number of parameters '
            '(flash), the number of multiply-accumulates (compute, which drives latency and energy) and the activation '
            'memory (SRAM).',
            'As a reminder, a convolution layer slides a small square of weights, called the <em>kernel</em>, over the '
            'image and at each position multiplies it with the numbers underneath and adds up the products. Just as a '
            'color image has three channels (red, green and blue), the input and output of every layer are made of '
            'channels. The details are in the <a href="Chapter_05_Deep_Learning.html">Deep Learning</a> chapter.',
            ('tanim', 'Cost of a convolution layer', '<p>With <span class="m">C<sub>in</sub></span> input channels, '
             '<span class="m">C<sub>out</sub></span> output channels and a <span class="m">k × k</span> kernel, the layer '
             'has <span class="m">k<sup>2</sup> · C<sub>in</sub> · C<sub>out</sub></span> parameters (the bias terms, one '
             'per output channel, are few enough to ignore). If the output map is '
             '<span class="m">H × H</span>, the number of multiply-accumulates is <span class="m">H<sup>2</sup></span> '
             'times the parameter count, since the same weights are reused at every position.</p>'),
            'The trick behind the MobileNet family is the <strong>depthwise separable convolution</strong>. A standard '
            'convolution mixes the spatial neighborhood and the channels in one go. The separable version splits this '
            'into two steps: first each channel is filtered on its own with a <span class="m">k × k</span> kernel '
            '(depthwise), and then a <span class="m">1 × 1</span> convolution mixes the channels (pointwise).',
            ('ornek', 'Standard versus separable convolution', '<p>The input is <span class="m">32 × 32 × 16</span>, the '
             'output <span class="m">32 × 32 × 32</span> and the kernel <span class="m">3 × 3</span>; zeros are added '
             'around the edges so that the output map is also <span class="m">32 × 32</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Standard convolution.</strong> Parameters: <span class="m">3 · 3 · 16 · 32 = 4608</span>. '
             'Multiply-accumulates: <span class="m">4608 · 1024 = 4,718,592</span>.</li>'
             '<li><strong>Depthwise part.</strong> One <span class="m">3 × 3</span> kernel for each input channel, giving '
             '<span class="m">3 · 3 · 16 = 144</span> parameters.</li>'
             '<li><strong>Pointwise part.</strong> <span class="m">1 · 1 · 16 · 32 = 512</span> parameters.</li>'
             '<li><strong>Total.</strong> <span class="m">144 + 512 = 656</span> parameters and '
             '<span class="m">656 · 1024 = 671,744</span> multiply-accumulates.</li>'
             '<li><strong>Ratio.</strong> <span class="m">4608 / 656 ≈ 7.0</span>, so both the parameters and the '
             'operations fall roughly sevenfold.</li>'
             '<li><strong>Memory (8-bit integers).</strong> The weights take 656 bytes. For the activations, the input '
             'is <span class="m">32 · 32 · 16 = 16,384</span> bytes and the output <span class="m">32 · 32 · 32 = 32,768</span> '
             'bytes; both must be in SRAM while the layer runs, so peak memory is <span class="m">49,152</span> bytes '
             '(48 KB).</li></ol>'
             '<p>The parameter count dropped from 4608 to 656, yet the SRAM requirement stayed the same, because peak '
             'memory is determined by the size of the activations.</p>'),
            'In general, the ratio of separable to standard operations is '
            '<span class="m">1/C<sub>out</sub> + 1/k<sup>2</sup></span> (1/32 + 1/9 ≈ 0.14 in the example); with many '
            'output channels, a 3 × 3 kernel therefore gives roughly an 8-9 fold reduction. This is why efficient architectures are the standard choice on small devices.',
            ('hata', '<p>Assuming that a model with fewer parameters is proportionally faster. Depthwise convolution does '
             'little work per memory access, and on many kinds of hardware it speeds up less than the parameter count '
             'would suggest, so speed has to be measured on the target hardware. And as the example shows, peak SRAM use '
             'does not shrink along with the parameter count.</p>'),
        ]),
        dict(baslik='Quantization', govde=[
            'Quantization represents 32-bit floating-point numbers with 8-bit integers. Memory use falls by a factor of '
            'four, integer arithmetic is faster and more energy-efficient than floating point on most hardware, and many '
            'small processors have no floating-point unit at all. The price is rounding error.',
            ('tanim', 'Symmetric 8-bit quantization', '<p>The scale factor is <span class="m">s = max|w| / 127</span>. The '
             'quantized value is <span class="m">q = round(w / s)</span>, which lies between −127 and 127, and the '
             'recovered value is <span class="m">ŵ = s · q</span>. The rounding error is at most '
             '<span class="m">s / 2</span>.</p>'),
            ('ornek', 'Quantizing five weights', '<p>Take the weights <span class="m">w = (0.80, −1.27, 0.35, 0.004, '
             '−0.503)</span> and the input <span class="m">x = (1, 2, −1, 3, 0.5)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Scale.</strong> <span class="m">max|w| = 1.27</span>, so <span class="m">s = 1.27 / 127 = 0.01</span>.'
             '</li>'
             '<li><strong>Quantize.</strong> <span class="m">q = (80, −127, 35, 0, −50)</span>, since '
             '0.004/0.01 = 0.4 rounds to 0 and −0.503/0.01 = −50.3 rounds to −50.</li>'
             '<li><strong>Error.</strong> <span class="m">ŵ = (0.80, −1.27, 0.35, 0, −0.50)</span>, with absolute errors of '
             '<span class="m">0, 0, 0, 0.004, 0.003</span>, all below <span class="m">s/2 = 0.005</span>.</li>'
             '<li><strong>Output.</strong> The exact dot product is <span class="m">w · x = 0.8 − 2.54 − 0.35 + 0.012 − '
             '0.2515 = −2.3295</span>, and the quantized one is <span class="m">ŵ · x = 0.8 − 2.54 − 0.35 + 0 − 0.25 = −2.34</span>. '
             'They differ by about 0.01, a relative error of less than 0.5%.</li></ol>'
             '<p>As for memory, the 5 weights shrank from 20 bytes (32-bit) to 5 bytes.</p>'),
            ('h3', 'An outlier spoils the scale'),
            'Because the largest absolute value sets the scale factor, a single outlier reduces the resolution available '
            'to every other weight. Add a sixth weight of 12.7 to the same set and the scale becomes '
            '<span class="m">s = 12.7 / 127 = 0.1</span>. Now <span class="m">q = (8, −13, 4, 0, −5, 127)</span>, and '
            'recovery turns −1.27 into −1.3 and 0.35 into 0.4 (errors of 0.03 and 0.05, where the largest error was '
            'previously 0.004). In practice this is handled with per-channel scales, clipping of outliers, or '
            '<em>quantization-aware training</em>, which simulates the rounding during training.',
            ('hata', '<p>Assuming that quantization always ruins accuracy, or that it never does. Post-training 8-bit '
             'quantization costs most models very little accuracy, but the loss can grow in layers with outliers or with '
             'narrower formats such as 4 bits. The quantized model must always be evaluated again on real validation '
             'data.</p>'),
        ]),
        dict(baslik='Pruning and knowledge distillation', govde=[
            'Quantization makes each number smaller; <strong>pruning</strong> reduces how many numbers there are. Most of '
            'the weights in a network contribute very little to its output. The simplest method, <em>magnitude '
            'pruning</em>, sets the weights with the smallest absolute values to zero and then briefly retrains the model '
            'with the weights that remain.',
            ('ornek', 'Pruning half', '<p>A neuron has eight weights <span class="m">w = (0.9, −0.05, 0.4, 0.02, −0.7, '
             '0.1, −0.03, 0.3)</span> and receives the input <span class="m">x = (1, 2, 0, −1, 1, 3, 2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Full output.</strong> <span class="m">0.9 − 0.1 + 0 − 0.02 − 0.7 + 0.3 − 0.06 + 0.3 = 0.62</span>.</li>'
             '<li><strong>50% pruning.</strong> The four weights with the largest absolute values are kept: '
             '<span class="m">0.9, 0.4, −0.7, 0.3</span> (the 1st, 3rd, 5th and 8th). The other four are set to '
             'zero.</li>'
             '<li><strong>Pruned output.</strong> <span class="m">0.9·1 + 0.4·0 − 0.7·1 + 0.3·1 = 0.5</span>.</li>'
             '<li><strong>Interpretation.</strong> With half the weights gone, the output has moved from 0.62 to 0.5. '
             'Retraining the remaining weights usually closes this gap.</li></ol>'),
            ('hata', '<p>Assuming that a model with half its weights set to zero is half the size and twice as fast. If '
             'the zeros are scattered (unstructured pruning), ordinary hardware still multiplies every one of them and the '
             'file stays the same size; any gain requires a sparse format and hardware that supports it. <em>Structured '
             'pruning</em>, which removes entire channels or filters, produces fewer zeros but delivers a real '
             'speedup.</p>'),
            'The third route is <strong>knowledge distillation</strong>, in which a small student model is trained to '
            'imitate the outputs of a large teacher model. The key point is that the teacher supplies not just the '
            'correct class but its whole probability distribution over the classes, and that distribution encodes how '
            'similar the classes are to one another. To bring this information out, a <em>temperature</em> '
            '<span class="m">T</span> is added to the softmax, the function that turns raw outputs into probabilities '
            'summing to 1: '
            '<span class="m">p<sub>i</sub> = exp(z<sub>i</sub>/T) / Σ exp(z<sub>j</sub>/T)</span>.',
            ('ornek', 'The effect of temperature', '<p>For three classes the teacher\'s raw outputs (logits) are '
             '<span class="m">z = (5, 2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>T = 1.</strong> <span class="m">exp(5), exp(2), exp(1) ≈ 148.4, 7.39, 2.72</span>, with a sum '
             'of 158.5. The probabilities are <span class="m">≈ (0.936, 0.047, 0.017)</span>: nearly all the '
             'probability is on one class, and the other two are barely visible.</li>'
             '<li><strong>T = 4.</strong> The scaled logits are <span class="m">z/T = (1.25, 0.5, 0.25)</span>, their '
             'exponentials are <span class="m">≈ 3.49, 1.65, 1.28</span> and the sum is 6.42. The probabilities become '
             '<span class="m">≈ (0.543, 0.257, 0.200)</span>.</li>'
             '<li><strong>Interpretation.</strong> At a high temperature the teacher reveals that the second class is '
             'closer to the truth than the third. A student trained on these soft targets learns this relationship as '
             'well as the correct label.</li></ol>'),
            'In practice the methods are combined: an efficient architecture is chosen, trained by distillation from the '
            'teacher, then pruned and quantized to 8 bits, with accuracy, size and latency measured together after every '
            'step.',
        ]),
    ],
    ozet=[
        'In embedded AI the model must fit the device\'s memory, compute and energy budget; success is measured by size, '
        'peak memory, latency and energy as well as accuracy.',
        'Training happens on a server and only inference runs on the device; the shrinking steps take place between the '
        'two.',
        'With a 3 × 3 kernel, depthwise separable convolution cuts parameters and operations roughly seven- to ninefold, '
        'but peak SRAM use depends on the size of the activations.',
        '8-bit quantization reduces memory to a quarter. The rounding error is at most half the scale factor, and a '
        'single outlier can inflate the scale and with it the error.',
        'Pruning reduces the number of weights and distillation reduces the size of the model; scattered zeros do not '
        'make hardware faster on their own.',
    ],
    sorular=[
        ('A convolution layer has input <span class="m">16 × 16 × 8</span>, output <span class="m">16 × 16 × 16</span> '
         'and a <span class="m">3 × 3</span> kernel. Compute its parameter count in standard and in depthwise separable '
         'form.',
         'Standard: <span class="m">3·3·8·16 = 1152</span>. Separable: depthwise <span class="m">3·3·8 = 72</span>, '
         'pointwise <span class="m">1·1·8·16 = 128</span>, for a total of <span class="m">200</span>. The ratio is '
         '<span class="m">1152 / 200 = 5.76</span>.'),
        ('How many multiply-accumulates does the standard form of the layer in question 1 need? With 8-bit integers, '
         'how many bytes of SRAM do the input and output activations take together?',
         'The output map has 16 × 16 = 256 positions, so <span class="m">1152 · 256 = 294,912</span> multiply-accumulates. '
         'The input takes <span class="m">16·16·8 = 2048</span> bytes and the output <span class="m">16·16·16 = 4096</span> '
         'bytes, <span class="m">6144</span> bytes (6 KB) in total.'),
        ('Given the weights <span class="m">(0.6, −0.2, 0.9)</span>, find the scale factor and the quantized values for '
         'symmetric 8-bit quantization.',
         '<span class="m">s = 0.9 / 127 ≈ 0.00709</span>. Then <span class="m">0.6/0.00709 ≈ 84.7 → 85</span>, '
         '<span class="m">−0.2/0.00709 ≈ −28.2 → −28</span> and <span class="m">0.9/0.00709 = 127</span>, so '
         '<span class="m">q = (85, −28, 127)</span>.'),
        ('The weights are <span class="m">(1.27, 0.46, −0.234, 0.007)</span>. (a) Quantize them with '
         '<span class="m">s = 0.01</span> and find the absolute errors. (b) Adding a weight of 12.7 to the set raises the scale to '
         '0.1; find the new quantized values and errors.',
         '(a) <span class="m">q = (127, 46, −23, 1)</span>, recovered as <span class="m">(1.27, 0.46, −0.23, 0.01)'
         '</span>, with errors <span class="m">0, 0, 0.004, 0.003</span>. (b) With <span class="m">s = 0.1</span>, '
         '<span class="m">q = (13, 5, −2, 0)</span>, recovered as <span class="m">(1.3, 0.5, −0.2, 0)</span>, with errors '
         '<span class="m">0.03, 0.04, 0.034, 0.007</span>. One outlier made the error about ten times larger.'),
        ('Apply 50% pruning (zeroing the four weights with the smallest absolute values) to <span class="m">w = (0.5, −0.1, '
         '0.3, 0.05, −0.4, 0.2, −0.02, 0.6)</span> with <span class="m">x = (1, 1, 1, 1, 1, 1, 1, 1)</span>, and find the '
         'full and pruned outputs.',
         'Full output: <span class="m">0.5 − 0.1 + 0.3 + 0.05 − 0.4 + 0.2 − 0.02 + 0.6 = 1.13</span>. The four smallest '
         'absolute values are 0.02, 0.05, 0.1 and 0.2, leaving <span class="m">0.5, 0.3, −0.4, 0.6</span>. The pruned '
         'output is <span class="m">0.5 + 0.3 − 0.4 + 0.6 = 1.0</span>.'),
        ('A teacher\'s logits are <span class="m">z = (4, 0)</span>. Find its probabilities at T = 1 and at T = 2. Which '
         'gives the student more information?',
         'T = 1: <span class="m">e<sup>4</sup> ≈ 54.6</span>, sum 55.6, so <span class="m">p ≈ (0.982, 0.018)</span>. '
         'T = 2: the logits become <span class="m">(2, 0)</span>, <span class="m">e<sup>2</sup> ≈ 7.39</span>, sum 8.39, so '
         '<span class="m">p ≈ (0.881, 0.119)</span>. T = 2 gives the softer distribution: the second class rises from '
         '0.018 to 0.119, passing more information to the student. With only two classes the effect is modest; the real '
         'benefit shows up in problems with many classes.'),
    ],
    ileri=[
        'P. Warden and D. Situnayake, <em>TinyML</em> (2019): follows keyword-spotting and image-classification projects '
        'on a microcontroller from start to finish.',
        'V. Sze, Y.-H. Chen, T.-J. Yang and J. Emer, <em>Efficient Processing of Deep Neural Networks</em> (2020): a '
        'systematic account of how memory, dataflow and hardware accelerators shape deep networks.',
        'S. Han, H. Mao and W. Dally, "Deep Compression" (ICLR 2016): the paper that shrinks networks by tens of times by '
        'combining pruning, quantization and coding.',
    ],
)
