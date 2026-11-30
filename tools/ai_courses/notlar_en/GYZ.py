# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 36 lecture notes: the question, history and core concepts of Embedded '
             'AI; memory and compute budgets, quantization, pruning and knowledge distillation; worked examples, overlaps '
             'and differences with neighboring courses.'),
    lead=('A smartwatch has to notice within a few milliseconds that its wearer has fallen, and it has to do so without '
          'draining the battery; sending the data to the cloud and waiting for an answer is neither fast enough nor cheap '
          'enough. Yet when we train models on a server, memory and energy hardly cross our minds. Embedded AI is the '
          'course that bridges the two worlds: fitting a trained model onto a device with a few hundred kilobytes of '
          'memory, running it fast, and measuring how much energy it uses. These notes introduce the course and work '
          'through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Resource budget', 'Compute by hand the parameter, operation and activation-memory cost of a convolution layer.'),
        ('Efficient architecture', 'Compare the cost of standard and depthwise separable convolution and explain the '
                                   'saving.'),
        ('Quantization', 'Convert weights to 8-bit integers with a scale factor, find the rounding error and show the '
                         'effect of an outlier.'),
        ('Pruning and distillation', 'Apply magnitude pruning and compute how temperature softens a teacher\'s output.'),
        ('Place of the course', 'State what separates embedded AI from deep learning, GPU programming, MLOps and '
                                'robotics.'),
    ],
    giris=[
        'In a deep learning course, success is usually measured by accuracy, and the model grows on the assumption of a '
        'fast server or GPU. In embedded AI that assumption disappears. The device\'s memory, compute and battery are '
        'fixed, and the model has to fit inside them. The question is: <em>how far can we shrink a model while losing '
        'very little accuracy, and how fast and how frugally does the shrunken model run on the device?</em>',
        'That is why the performance table of this course does not list accuracy alone. Model size (flash), peak memory '
        '(SRAM), latency and energy go in the same row. A model with high accuracy is useless if it does not fit in '
        'memory or can only run once a second.',
        ('h3', 'Training on the server, inference on the device'),
        'Many misconceptions in this course are cleared up by one distinction. Training is mostly done on a server in '
        '32-bit floating point; what goes to the device is a trained, frozen model, and the device only performs '
        '<em>inference</em>. The shrinking steps (quantization, pruning, distillation) sit between these two stages. '
        'The three core sections of these notes show in turn how to measure whether a model fits a device and how to '
        'shrink it.',
    ],
    cekirdek=[
        dict(baslik='Memory and compute budget: efficient convolution', govde=[
            'A microcontroller has two separate memories. Weights are stored in <em>flash</em>, like the program; the '
            'intermediate results (activations) are held in <em>SRAM</em> during inference, and SRAM is often only a few '
            'hundred kilobytes. So for each layer we count three things: the number of parameters (flash), the number of '
            'multiply-accumulates (compute, tied to latency and energy) and the activation memory (SRAM).',
            ('tanim', 'Cost of a convolution layer', '<p>With <span class="m">C<sub>in</sub></span> input channels, '
             '<span class="m">C<sub>out</sub></span> output channels and a <span class="m">k × k</span> kernel, the number '
             'of parameters is <span class="m">k<sup>2</sup> · C<sub>in</sub> · C<sub>out</sub></span>. If the output map '
             'is <span class="m">H × H</span>, the number of multiply-accumulates is <span class="m">H<sup>2</sup></span> '
             'times the number of parameters, because the same weights are reused at every position.</p>'),
            'The trick of the MobileNet family is the <strong>depthwise separable convolution</strong>. A standard '
            'convolution mixes the spatial neighborhood and the channels at the same time. This method splits the job in '
            'two: first each channel is filtered on its own with a <span class="m">k × k</span> kernel (depthwise), then '
            'a <span class="m">1 × 1</span> convolution mixes the channels (pointwise).',
            ('ornek', 'Standard versus separable convolution', '<p>Input <span class="m">32 × 32 × 16</span>, output '
             '<span class="m">32 × 32 × 32</span>, kernel <span class="m">3 × 3</span>, same padding (the output map is '
             'also <span class="m">32 × 32</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Standard convolution.</strong> Parameters: <span class="m">3 · 3 · 16 · 32 = 4608</span>. '
             'Multiply-accumulates: <span class="m">4608 · 1024 = 4,718,592</span>.</li>'
             '<li><strong>Depthwise part.</strong> One <span class="m">3 × 3</span> kernel per input channel: '
             '<span class="m">3 · 3 · 16 = 144</span> parameters.</li>'
             '<li><strong>Pointwise part.</strong> <span class="m">1 · 1 · 16 · 32 = 512</span> parameters.</li>'
             '<li><strong>Total.</strong> <span class="m">144 + 512 = 656</span> parameters; multiply-accumulates '
             '<span class="m">656 · 1024 = 671,744</span>.</li>'
             '<li><strong>Ratio.</strong> <span class="m">4608 / 656 ≈ 7.0</span>: both parameters and operations drop '
             'about sevenfold.</li>'
             '<li><strong>Memory (8-bit integers).</strong> Weights: 656 bytes. Activations: input '
             '<span class="m">32 · 32 · 16 = 16,384</span> bytes, output <span class="m">32 · 32 · 32 = 32,768</span> '
             'bytes; while the layer runs both sit in SRAM, so peak memory is <span class="m">49,152</span> bytes '
             '(48 KB).</li></ol>'
             '<p>The parameter count fell from 4608 to 656, but the SRAM need did not change: peak memory comes from '
             'the size of the activations.</p>'),
            'As a rule of thumb, as the number of output channels <span class="m">C<sub>out</sub></span> and the kernel '
            'size <span class="m">k</span> grow, the operation ratio approaches '
            '<span class="m">1/C<sub>out</sub> + 1/k<sup>2</sup></span>; with a 3 × 3 kernel that is about an 8-9 fold '
            'reduction. This is why efficient architectures are the standard choice on small devices.',
            ('hata', '<p>Assuming that fewer parameters means a proportionally faster model. Depthwise convolution does '
             'little work per memory access and on much hardware it does not speed up as much as the parameter count '
             'suggests; speed has to be measured on the hardware. Also, as the example shows, peak SRAM use does not '
             'shrink with the parameter count.</p>'),
        ]),
        dict(baslik='Quantization', govde=[
            'Quantization represents 32-bit floating-point numbers with 8-bit integers. Memory drops fourfold, integer '
            'arithmetic is faster and more energy-efficient than floating point on most hardware, and many small '
            'processors have no floating-point unit at all. The price is rounding error.',
            ('tanim', 'Symmetric 8-bit quantization', '<p>Scale factor <span class="m">s = max|w| / 127</span>. The '
             'quantized value is <span class="m">q = round(w / s)</span> (between −127 and 127), and the recovered '
             'value is <span class="m">ŵ = s · q</span>. The rounding error is at most <span class="m">s / 2</span>.</p>'),
            ('ornek', 'Quantizing five weights', '<p>Let the weights be <span class="m">w = (0.80, −1.27, 0.35, 0.004, '
             '−0.503)</span> and the input <span class="m">x = (1, 2, −1, 3, 0.5)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Scale.</strong> <span class="m">max|w| = 1.27</span>, <span class="m">s = 1.27 / 127 = 0.01</span>.'
             '</li>'
             '<li><strong>Quantize.</strong> <span class="m">q = (80, −127, 35, 0, −50)</span>; '
             '0.004/0.01 = 0.4 rounds to 0, and −0.503/0.01 = −50.3 rounds to −50.</li>'
             '<li><strong>Error.</strong> <span class="m">ŵ = (0.80, −1.27, 0.35, 0, −0.50)</span>; the errors are '
             '<span class="m">0, 0, 0, 0.004, 0.003</span>, all below <span class="m">s/2 = 0.005</span>.</li>'
             '<li><strong>Output.</strong> The true dot product is <span class="m">w · x = 0.8 − 2.54 − 0.35 + 0.012 − '
             '0.2515 = −2.3295</span>. The quantized one is <span class="m">ŵ · x = 0.8 − 2.54 − 0.35 + 0 − 0.25 = −2.34</span>. '
             'The difference is about 0.01: a relative error below 0.5%.</li></ol>'
             '<p>In memory terms, the 5 weights went from 20 bytes (32-bit) to 5 bytes.</p>'),
            ('h3', 'An outlier spoils the scale'),
            'Because the largest absolute value sets the scale factor, a single outlier lowers the resolution of all the '
            'weights. If we add a sixth weight of 12.7 to the same weights, then '
            '<span class="m">s = 12.7 / 127 = 0.1</span>. Now <span class="m">q = (8, −13, 4, 0, −5, 127)</span>; '
            'recovering gives −1.3 for −1.27 and 0.4 for 0.35 (errors 0.03 and 0.05; the largest error before was '
            '0.004). That is why per-channel scales, clipping outliers and <em>quantization-aware training</em> '
            '(imitating the rounding during training) are common remedies in practice.',
            ('hata', '<p>Assuming that quantization always ruins accuracy, or never does. 8-bit post-training '
             'quantization costs very little accuracy in most models, but the loss can grow in layers with outliers or '
             'with narrower formats such as 4 bits. We always re-measure the quantized model on real validation '
             'data.</p>'),
        ]),
        dict(baslik='Pruning and knowledge distillation', govde=[
            'Quantization shrinks each number; <strong>pruning</strong> reduces the number of numbers. Most weights in a '
            'network contribute very little to the output. The simplest method is <em>magnitude pruning</em>: set the '
            'weights with the smallest absolute values to zero, then retrain the model briefly with the remaining '
            'weights.',
            ('ornek', 'Pruning half', '<p>A neuron has eight weights <span class="m">w = (0.9, −0.05, 0.4, 0.02, −0.7, '
             '0.1, −0.03, 0.3)</span> and input <span class="m">x = (1, 2, 0, −1, 1, 3, 2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Full output.</strong> <span class="m">0.9 − 0.1 + 0 − 0.02 − 0.7 + 0.3 − 0.06 + 0.3 = 0.62</span>.</li>'
             '<li><strong>50% pruning.</strong> The four weights with the largest absolute value stay: '
             '<span class="m">0.9, 0.4, −0.7, 0.3</span> (the 1st, 3rd, 5th and 8th weights); the other four are set to '
             'zero.</li>'
             '<li><strong>Pruned output.</strong> <span class="m">0.9·1 + 0.4·0 − 0.7·1 + 0.3·1 = 0.5</span>.</li>'
             '<li><strong>Interpretation.</strong> Half the weights are gone and the output moved from 0.62 to 0.5. If '
             'the remaining weights are retrained, this gap usually closes.</li></ol>'),
            ('hata', '<p>Assuming that when half the weights are zero the model is half the size and twice as fast. '
             'If the zeros are scattered (unstructured pruning), dense hardware still multiplies all of them and the '
             'file stays the same size; a gain needs a sparse format and hardware that supports it. <em>Structured '
             'pruning</em>, which removes whole channels or filters, creates fewer zeros but gives a real '
             'speedup.</p>'),
            'The third route is <strong>knowledge distillation</strong>: a small student model is trained to imitate the '
            'outputs of a large teacher model. What matters is that the teacher provides not just the correct class but '
            'the whole probability distribution over classes; that distribution carries how similar the classes are to '
            'one another. To make this information visible, a <em>temperature</em> <span class="m">T</span> is added to '
            'the softmax: <span class="m">p<sub>i</sub> = exp(z<sub>i</sub>/T) / Σ exp(z<sub>j</sub>/T)</span>.',
            ('ornek', 'The effect of temperature', '<p>The teacher\'s raw outputs (logits) for three classes are '
             '<span class="m">z = (5, 2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>T = 1.</strong> <span class="m">exp(5), exp(2), exp(1) ≈ 148.4, 7.39, 2.72</span>, sum '
             '158.5. The probabilities are <span class="m">≈ (0.936, 0.047, 0.017)</span>: almost one class, and no '
             'information about the other two.</li>'
             '<li><strong>T = 4.</strong> The logits are <span class="m">z/T = (1.25, 0.5, 0.25)</span>; their '
             'exponentials are <span class="m">≈ 3.49, 1.65, 1.28</span>, sum 6.42. The probabilities are '
             '<span class="m">≈ (0.543, 0.257, 0.200)</span>.</li>'
             '<li><strong>Interpretation.</strong> At high temperature the teacher reveals that the second class is '
             'closer to the truth than the third. A student trained on these soft targets learns not only the correct '
             'label but this relationship too.</li></ol>'),
            'In practice the methods are combined: an efficient architecture is chosen, trained by distillation from the '
            'teacher, then pruned and quantized to 8 bits. After each step accuracy, size and latency are measured '
            'together.',
        ]),
    ],
    ozet=[
        'In embedded AI the model has to fit the device\'s memory, compute and energy; success is measured by size, peak '
        'memory, latency and energy together with accuracy.',
        'Training happens on a server and only inference runs on the device; the shrinking steps sit between the two '
        'stages.',
        'Depthwise separable convolution cuts parameters and operations by about seven to eight times with a 3 × 3 kernel, '
        'but peak SRAM use depends on the size of the activations.',
        '8-bit quantization cuts memory to a quarter; the rounding error is at most half the scale factor, and a single '
        'outlier can enlarge the scale and increase the error.',
        'Pruning reduces the number of weights and distillation reduces model size; unstructured zeros do not speed up '
        'hardware automatically.',
    ],
    sorular=[
        ('Compute the parameter count, in standard and depthwise separable form, of a convolution layer with input '
         '<span class="m">16 × 16 × 8</span>, output <span class="m">16 × 16 × 16</span> and a <span class="m">3 × 3</span> '
         'kernel.',
         'Standard: <span class="m">3·3·8·16 = 1152</span>. Separable: depthwise <span class="m">3·3·8 = 72</span>, '
         'pointwise <span class="m">1·1·8·16 = 128</span>, total <span class="m">200</span>. Ratio '
         '<span class="m">1152 / 200 = 5.76</span>.'),
        ('For the standard form of the layer in question 1, how many multiply-accumulates are needed? With 8-bit '
         'integers, how many bytes of SRAM do the input and output activations need together?',
         'The output map has 16 × 16 = 256 positions: <span class="m">1152 · 256 = 294,912</span> multiply-accumulates. '
         'Input <span class="m">16·16·8 = 2048</span> bytes, output <span class="m">16·16·16 = 4096</span> bytes; total '
         '<span class="m">6144</span> bytes (6 KB).'),
        ('The weights are <span class="m">(0.6, −0.2, 0.9)</span>. Find the scale factor and the quantized values for '
         'symmetric 8-bit quantization.',
         '<span class="m">s = 0.9 / 127 ≈ 0.00709</span>. <span class="m">0.6/0.00709 ≈ 84.7 → 85</span>; '
         '<span class="m">−0.2/0.00709 ≈ −28.2 → −28</span>; <span class="m">0.9/0.00709 = 127</span>. So '
         '<span class="m">q = (85, −28, 127)</span>.'),
        ('The weights are <span class="m">(1.27, 0.46, −0.234, 0.007)</span>. (a) Quantize with '
         '<span class="m">s = 0.01</span> and find the errors. (b) If a weight of 12.7 is added to the same weights, the '
         'scale becomes 0.1; find the new quantized values and the errors.',
         '(a) <span class="m">q = (127, 46, −23, 1)</span>; recovered <span class="m">(1.27, 0.46, −0.23, 0.01)'
         '</span>, errors <span class="m">0, 0, 0.004, 0.003</span>. (b) With <span class="m">s = 0.1</span>, '
         '<span class="m">q = (13, 5, −2, 0)</span>; recovered <span class="m">(1.3, 0.5, −0.2, 0)</span>, errors '
         '<span class="m">0.03, 0.04, 0.034, −0.007</span>. A single outlier made the error about ten times larger.'),
        ('Apply 50% pruning (zero the four weights with the smallest absolute value) to <span class="m">w = (0.5, −0.1, '
         '0.3, 0.05, −0.4, 0.2, −0.02, 0.6)</span> and <span class="m">x = (1, 1, 1, 1, 1, 1, 1, 1)</span>; find the full '
         'and the pruned output.',
         'Full output: <span class="m">0.5 − 0.1 + 0.3 + 0.05 − 0.4 + 0.2 − 0.02 + 0.6 = 1.13</span>. The four smallest '
         'absolute values are 0.02, 0.05, 0.1, 0.2; the rest are <span class="m">0.5, 0.3, −0.4, 0.6</span>. Pruned '
         'output <span class="m">0.5 + 0.3 − 0.4 + 0.6 = 1.0</span>.'),
        ('A teacher\'s logits are <span class="m">z = (4, 0)</span>. Find the teacher\'s probabilities for T = 1 and '
         'T = 2. Which gives the student more information?',
         'T = 1: <span class="m">e<sup>4</sup> ≈ 54.6</span>, sum 55.6; <span class="m">p ≈ (0.982, 0.018)</span>. '
         'T = 2: logits <span class="m">(2, 0)</span>, <span class="m">e<sup>2</sup> ≈ 7.39</span>, sum 8.39; '
         '<span class="m">p ≈ (0.881, 0.119)</span>. T = 2 is softer; the probability of the second class rises from '
         '0.018 to 0.119, so the distribution carries more information to the student. With two classes the effect is '
         'limited; the real benefit appears in many-class problems.'),
    ],
    ileri=[
        'P. Warden and D. Situnayake, <em>TinyML</em> (2019): walks through keyword-spotting and image-classification '
        'projects on a microcontroller from start to finish.',
        'V. Sze, Y.-H. Chen, T.-J. Yang and J. Emer, <em>Efficient Processing of Deep Neural Networks</em> (2020): a '
        'systematic account of how memory, dataflow and hardware accelerators shape deep networks.',
        'S. Han, H. Mao and W. Dally, "Deep Compression" (ICLR 2016): the paper that shrinks networks by tens of times by '
        'combining pruning, quantization and coding.',
    ],
)
