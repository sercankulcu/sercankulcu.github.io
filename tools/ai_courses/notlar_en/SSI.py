# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 16 lecture notes, Digital Signal Processing: sampling and aliasing, convolution and filters, the discrete Fourier transform and the FFT.',
    lead=('A phone microphone turns sound into thousands of numbers every second, and an ECG band records each heartbeat '
          'as a sequence of numbers too. Those numbers carry hum, vibration and noise along with the signal, and getting '
          'rid of them requires no learning at all, only exact rules. Digital signal processing is the course that '
          'teaches how such a sequence of numbers is measured, filtered and broken down into its frequencies. These notes '
          'introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Sampling', 'Choose a sampling rate that is high enough for a given signal, and work out the frequency at which '
                     'aliasing will appear.'),
        ('Convolution', 'Convolve two short sequences by hand and read the result as a system\'s response to its '
                        'input.'),
        ('Filters', 'Read off from its frequency response which frequencies a simple FIR filter passes and which it '
                    'suppresses.'),
        ('Fourier transform', 'Compute a four-point DFT by hand and use operation counts to show why the FFT is needed.'),
        ('Where the course fits', 'Explain how signal processing differs from image processing, speech recognition, '
                                  'time series analysis and information theory.'),
    ],
    giris=[
        'Signals in nature are continuous: sound pressure, voltage and temperature have a value at every instant. A '
        'computer, however, can only store a sequence of numbers. The course opens with an obvious question: if we '
        'measure a continuous signal at regular intervals, do we lose information? The answer is surprising. If we '
        'sample faster than twice the highest frequency in the signal, we lose nothing; if we sample more slowly, the '
        'loss shows up as the signal quietly turning into a different one.',
        'The second question follows naturally: once we have a sequence of numbers, what can we do with it? We may want '
        'to remove part of it, smooth it, or pick out particular oscillations. For linear time-invariant systems, all '
        'of these jobs come down to a single operation, convolution. Once you know how convolution works, designing a '
        'filter, adding an echo and reducing noise all fit into the same framework.',
        ('h3', 'Two languages: time and frequency'),
        'Any signal can be viewed in two ways. In the time view it is simply the sequence of numbers in order. In the '
        'frequency view it is a sum of sinusoids, each oscillating at its own rate with its own amplitude. The Fourier '
        'transform is the bridge between the two. Some problems are hard in one language and easy in the other: '
        'removing 50 Hz hum is awkward in the time domain, but in the frequency domain you only have to delete a single '
        'line. Much of the course is about moving back and forth between these two languages. Carried over to two '
        'dimensions, the same tools become <a href="Chapter_17_Image_Processing.html">Image Processing</a>; combined '
        'with language models, they become '
        '<a href="Chapter_19_Speech_and_Audio_Processing.html">Speech and Audio Processing</a>.',
    ],
    cekirdek=[
        dict(baslik='Sampling and aliasing', govde=[
            'If we measure a continuous signal every <span class="m">T<sub>s</sub></span> seconds, the sampling rate is '
            '<span class="m">f<sub>s</sub> = 1/T<sub>s</sub></span>. If the highest frequency in the signal is '
            '<span class="m">f<sub>max</sub></span>, the signal can be reconstructed exactly from its samples as long as '
            '<span class="m">f<sub>s</sub> &gt; 2 f<sub>max</sub></span>. This is the Nyquist criterion, and the '
            'frequency <span class="m">f<sub>s</sub>/2</span> is called the Nyquist frequency.',
            ('tanim', 'Aliasing', '<p>When the sampling rate is too low, a sinusoid at frequency <span class="m">f</span> '
             'shows up in the samples at <span class="m">|f − k · f<sub>s</sub>|</span>, where <span class="m">k</span> '
             'is the integer that puts the result between <span class="m">0</span> and '
             '<span class="m">f<sub>s</sub>/2</span>. The samples alone give no way of telling the two sinusoids '
             'apart.</p>'),
            ('ornek', 'The same eight samples from two different signals', '<p>Take '
             '<span class="m">f<sub>s</sub> = 8</span> samples per second and the two signals '
             '<span class="m">x<sub>1</sub>(t) = cos(2π · 1 · t)</span> and '
             '<span class="m">x<sub>2</sub>(t) = cos(2π · 7 · t)</span>. We compute the first eight samples of each '
             '(<span class="m">t = n/8</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>1 Hz.</strong> <span class="m">cos(2πn/8)</span> for <span class="m">n = 0…7</span> gives '
             '1; 0.71; 0; −0.71; −1; −0.71; 0; 0.71.</li>'
             '<li><strong>7 Hz.</strong> For <span class="m">cos(2π · 7n/8)</span> the angle is '
             '<span class="m">2πn − 2πn/8</span>. Because cosine is even and <span class="m">2π</span>-periodic, the '
             'value equals <span class="m">cos(2πn/8)</span>, so we get exactly the same eight numbers: '
             '1; 0.71; 0; −0.71; −1; −0.71; 0; 0.71.</li>'
             '<li><strong>Result.</strong> The two signals have identical samples. The formula agrees: '
             '<span class="m">|7 − 1 · 8| = 1 Hz</span>. Nothing in the samples reveals that a 7 Hz component was ever '
             'present; the signal simply looks like 1 Hz.</li></ol>'
             '<p>The Nyquist frequency here is <span class="m">8/2 = 4 Hz</span>. Since 7 Hz lies above this limit, it is '
             '"folded" down to 1 Hz. In the same way, 3 Hz and 5 Hz produce identical samples at '
             '<span class="m">f<sub>s</sub> = 8</span> (1; −0.71; 0; 0.71; −1; 0.71; 0; −0.71).</p>'),
            'Real systems avoid this by placing a low-pass filter, called an anti-aliasing filter, <em>before</em> the '
            'sampler, so that frequencies above <span class="m">f<sub>s</sub>/2</span> are suppressed before sampling '
            'takes place. Once aliasing has happened, it cannot be undone. Nor is a higher sampling rate always better: '
            'beyond the Nyquist limit it brings no new information, only more data and more computation.',
            ('h3', 'Quantization: the second loss'),
            'Sampling makes time discrete; <em>quantization</em> does the same to amplitude. The circuit that takes the '
            'measurements is an analog-to-digital converter (ADC). A B-bit ADC rounds '
            'each amplitude to one of <span class="m">2<sup>B</sup></span> levels. Over a range of ±1, 8 bits give a '
            'step of <span class="m">2/256 = 0.0078125</span>, and the error is never more than half a step. Every '
            'extra bit halves the error, which improves the signal-to-noise ratio by about 6 dB. The decibel (dB) expresses a '
            'ratio of two powers on a logarithmic scale, <span class="m">10 · log<sub>10</sub>(ratio)</span>. Halving the '
            'error cuts the noise power to a quarter, and <span class="m">10 · log<sub>10</sub> 4 ≈ 6 dB</span>.',
            ('hata', '<p>Thinking that "if the highest frequency is 4 kHz, sampling at 4 kHz is enough". The criterion '
             'requires more than twice that: <span class="m">f<sub>s</sub> &gt; 8 kHz</span>. Sample '
             '<span class="m">sin(2π · 4000 · t)</span> at exactly 8 kHz, for example, and every sample is zero: the '
             'signal seems not to be there at all.</p>'),
        ]),
        dict(baslik='Convolution and filters', govde=[
            'A system is <em>linear</em> and <em>time-invariant</em> (LTI) if adding or scaling inputs adds or '
            'scales the corresponding outputs, and shifting the input in time shifts the output by the same amount. Such a system is fully '
            'described by a single sequence, its impulse response <span class="m">h[n]</span>: the output it gives for the unit '
            'impulse, a sequence that is 1 at <span class="m">n = 0</span> and 0 everywhere else. Because any '
            'input can be written as a sum of scaled and shifted impulses, the output is the <strong>convolution</strong> '
            'of the input with <span class="m">h</span>.',
            ('tanim', 'Convolution', '<span class="m">y[n] = Σ<sub>k</sub> h[k] · x[n − k]</span>, where values outside a sequence count as 0. '
             'Convolving sequences of lengths <span class="m">N</span> and <span class="m">M</span> gives a sequence of '
             'length <span class="m">N + M − 1</span>. When <span class="m">h</span> is finite, the system is called an '
             'FIR (finite impulse response) filter. A filter that also feeds back its own past outputs has a response that in '
             'theory never ends; it is called IIR (infinite impulse response).'),
            ('ornek', 'A three-point sum and a two-point average', '<p>Start with a small convolution: '
             '<span class="m">x = [1, 2, 3]</span> and <span class="m">h = [1, 1, 1]</span>.</p>'
             '<ol class="nt-steps">'
             '<li>The length is <span class="m">3 + 3 − 1 = 5</span>.</li>'
             '<li><span class="m">y[0] = 1</span>.</li>'
             '<li><span class="m">y[1] = 1 + 2 = 3</span>.</li>'
             '<li><span class="m">y[2] = 1 + 2 + 3 = 6</span>.</li>'
             '<li><span class="m">y[3] = 2 + 3 = 5</span>; <span class="m">y[4] = 3</span>.</li></ol>'
             '<p>The result is <span class="m">[1, 3, 6, 5, 3]</span>. Now take <span class="m">h = [0.5, 0.5]</span>, '
             'a two-point moving average, and <span class="m">x = [2, 4, 6, 4, 2, 0]</span>. Each output is the average '
             'of the current sample and the one before it, giving '
             '<span class="m">[1, 3, 5, 5, 3, 1, 0]</span>. The sharp peak has been smoothed into two 5s where there was '
             'a single 6. Applied to <span class="m">x = [1, −1, 1, −1]</span>, which flips sign at every step, the same '
             'filter gives <span class="m">[0.5, 0, 0, 0, −0.5]</span>. The middle values are all zero, so the fastest '
             'possible oscillation has been wiped out completely; the two end values are only there because the '
             'sequence starts and stops.</p>'),
            'The example hints at what a filter does in terms of <em>frequency</em>. Since every signal is a sum of '
            'sinusoids, we can understand a filter by asking how much it amplifies each sinusoid that passes through it. '
            'The answer is the <strong>frequency response</strong> <span class="m">H(ω)</span>, where '
            '<span class="m">ω = 2πf/f<sub>s</sub></span> is measured in radians per sample and the Nyquist frequency '
            'corresponds to <span class="m">ω = π</span>. The calculation packs cosine and sine into one complex number: with '
            '<span class="m">j = √(−1)</span>, Euler\'s formula says <span class="m">e<sup>jθ</sup> = cos θ + j sin θ</span>, '
            'a number whose magnitude is always 1.',
            ('ornek', 'Frequency response of the moving average', '<p>For <span class="m">h = [0.5, 0.5]</span> we have '
             '<span class="m">H(ω) = 0.5 + 0.5 e<sup>−jω</sup></span>.</p>'
             '<ol class="nt-steps">'
             '<li>Take out a common factor: <span class="m">H(ω) = e<sup>−jω/2</sup> · (e<sup>jω/2</sup> + e<sup>−jω/2</sup>)/2 '
             '= e<sup>−jω/2</sup> cos(ω/2)</span>. The exponential has magnitude 1, so the magnitude is '
             '<span class="m">|H(ω)| = |cos(ω/2)|</span>.</li>'
             '<li>At <span class="m">ω = 0</span> (a constant signal), <span class="m">|H| = 1</span>, so the signal '
             'passes unchanged.</li>'
             '<li>At <span class="m">ω = π/2</span> (<span class="m">f<sub>s</sub>/4</span>), '
             '<span class="m">|H| = cos(π/4) ≈ 0.71</span>.</li>'
             '<li>At <span class="m">ω = π</span> (the fastest oscillation), <span class="m">|H| = cos(π/2) = 0</span>, '
             'so it is suppressed entirely.</li></ol>'
             '<p>The moving average is therefore a <em>low-pass</em> filter. The difference filter '
             '<span class="m">h = [1, −1]</span> does the opposite: <span class="m">|H(ω)| = 2|sin(ω/2)|</span> is 0 at '
             '<span class="m">ω = 0</span> and 2 at <span class="m">ω = π</span>, so it passes high frequencies and '
             'blocks the constant component (high-pass).</p>'),
            ('hata', '<p>Thinking that a filter "recognizes" noise and removes it. A filter responds only to frequency. '
             'If the noise occupies the same frequency band as the signal, no linear filter can separate the two. A '
             'longer averaging window does reduce noise, but it also blurs sharp features of the signal, such as the R '
             'peak, the sharp spike of each heartbeat in an ECG.</p>'),
        ]),
        dict(baslik='The discrete Fourier transform and the FFT', govde=[
            'To see a signal in terms of frequency, we break a sequence of <span class="m">N</span> samples into '
            '<span class="m">N</span> complex sinusoids. This operation is the <em>discrete Fourier transform</em> (DFT), '
            'and its <span class="m">k</span>-th output measures how much of the sequence lies at frequency '
            '<span class="m">k · f<sub>s</sub>/N</span>.',
            ('tanim', 'Discrete Fourier transform', '<span class="m">X[k] = Σ<sub>n=0</sub><sup>N−1</sup> x[n] · '
             'e<sup>−j2πkn/N</sup></span>, <span class="m">k = 0, …, N−1</span>. The magnitude '
             '<span class="m">|X[k]|</span> tells you how large the component at that frequency is. For a real signal, '
             '<span class="m">k</span> and <span class="m">N − k</span> are two views of the same component.'),
            ('ornek', 'A four-point DFT', '<p>Let <span class="m">x = [1, 2, 3, 4]</span> with <span class="m">N = 4</span>. '
             'The transform factors are powers of <span class="m">e<sup>−j2π/4</sup> = −j</span>.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">X[0] = 1 + 2 + 3 + 4 = 10</span>, the sum of the samples (4 times their mean).</li>'
             '<li><span class="m">X[1] = 1 + 2(−j) + 3(−1) + 4(j) = −2 + 2j</span>.</li>'
             '<li><span class="m">X[2] = 1 − 2 + 3 − 4 = −2</span>.</li>'
             '<li><span class="m">X[3] = 1 + 2(j) + 3(−1) + 4(−j) = −2 − 2j</span>.</li>'
             '<li><strong>Check.</strong> By Parseval\'s theorem the energy is the same in both views: <span class="m">Σ|x|<sup>2</sup> = 1 + 4 + 9 + 16 = 30</span> '
             'and <span class="m">(1/N) Σ|X|<sup>2</sup> = (100 + 8 + 4 + 8)/4 = 30</span>. The two sides agree.</li></ol>'
             '<p>A more intuitive case is <span class="m">x = [1, 0, −1, 0]</span>, one period of a cosine at '
             '<span class="m">f<sub>s</sub>/4</span>. Its DFT is <span class="m">X = [0, 2, 0, 2]</span>: all the energy '
             'sits at <span class="m">k = 1</span> and <span class="m">k = 3 = N − 1</span>, which together represent '
             'the cosine\'s single frequency.</p>'),
            'Computing the definition directly costs <span class="m">N</span> multiplications for each '
            '<span class="m">X[k]</span>, or about <span class="m">N<sup>2</sup></span> operations in total. The '
            'algorithm Cooley and Tukey published in 1965 splits the sequence into its even- and odd-numbered samples '
            'and repeats the same step recursively, which brings the cost down to the order of '
            '<span class="m">N log<sub>2</sub> N</span>. For <span class="m">N = 1024</span>, '
            '<span class="m">N<sup>2</sup> = 1,048,576</span> while <span class="m">N log<sub>2</sub> N = 10,240</span>, '
            'roughly 100 times fewer operations. The result is identical: the FFT is not a different transform but a '
            'fast way of computing the DFT.',
            ('h3', 'Resolution and leakage'),
            'The frequency step of the DFT is <span class="m">f<sub>s</sub>/N</span>, so separating two nearby '
            'frequencies takes a longer record. With <span class="m">f<sub>s</sub> = 8000 Hz</span> and '
            '<span class="m">N = 1024</span>, the step is <span class="m">8000/1024 ≈ 7.81 Hz</span>. In addition, if '
            'the record does not hold a whole number of periods of a sinusoid, its energy "leaks" into neighboring bins. '
            'This spectral leakage is reduced by multiplying the sequence by a window, such as the Hann window, that '
            'tapers off toward both ends.',
            ('hata', '<p>Assuming that every line in a spectrum is a genuine frequency component. Without a window, '
             'leakage in an FFT creates lines and peaks that are not really there, and reading a spectrum without '
             'choosing a suitable window leads to wrong conclusions.</p>'),
        ]),
    ],
    ozet=[
        'Signal processing uses exact mathematics to measure, filter and transform sampled signals; the course is built '
        'on linear system theory, not on learning.',
        'If <span class="m">f<sub>s</sub> &gt; 2 f<sub>max</sub></span> does not hold, aliasing occurs: a 7 Hz sinusoid '
        'sampled at 8 Hz gives the same samples as a 1 Hz sinusoid, and the original cannot be recovered.',
        'The output of a linear time-invariant system is the convolution of its input with its impulse response, and a '
        'convolution has length <span class="m">N + M − 1</span>.',
        'Filters act on frequency: <span class="m">[0.5, 0.5]</span> is low-pass '
        '(<span class="m">|H| = |cos(ω/2)|</span>) and <span class="m">[1, −1]</span> is high-pass.',
        'The DFT takes a signal from time to frequency, and the FFT gets the same result in '
        '<span class="m">N log<sub>2</sub> N</span> operations instead of <span class="m">N<sup>2</sup></span>. The '
        'resolution is <span class="m">f<sub>s</sub>/N</span>, and windowing is used to reduce leakage.',
    ],
    sorular=[
        ('The highest frequency a sensor produces is 3 kHz. What is the minimum sampling rate? At what frequency does a '
         '5 kHz sinusoid sampled at 8 kHz appear?',
         'By the Nyquist criterion, <span class="m">f<sub>s</sub> &gt; 2 · 3 = 6 kHz</span>. A 5 kHz sinusoid lies above '
         'the Nyquist frequency of <span class="m">4 kHz</span>, so it appears at '
         '<span class="m">|5 − 8| = 3 kHz</span>. (With cosines, its samples match those of a 3 kHz cosine: '
         '1; −0.71; 0; 0.71; −1; 0.71; 0; −0.71.)'),
        ('Convolve <span class="m">x = [1, 2, 1]</span> with <span class="m">h = [1, 3]</span>.',
         'The length is <span class="m">3 + 2 − 1 = 4</span>. <span class="m">y[0] = 1·1 = 1</span>; '
         '<span class="m">y[1] = 1·3 + 2·1 = 5</span>; <span class="m">y[2] = 2·3 + 1·1 = 7</span>; '
         '<span class="m">y[3] = 1·3 = 3</span>. The result is <span class="m">[1, 5, 7, 3]</span>.'),
        ('What is the magnitude response of the filter <span class="m">y[n] = x[n] − x[n−1]</span> at '
         '<span class="m">ω = π/2</span> and at <span class="m">ω = π</span>? What kind of filter is it?',
         'Its impulse response is <span class="m">[1, −1]</span>, so <span class="m">|H(ω)| = 2|sin(ω/2)|</span>. '
         'At <span class="m">ω = π/2</span> this is <span class="m">2 sin(π/4) ≈ 1.41</span>, and '
         'at <span class="m">ω = π</span> it is <span class="m">2 sin(π/2) = 2</span>. Because the response is 0 at '
         '<span class="m">ω = 0</span>, it is a high-pass filter.'),
        ('Compute the four-point DFT of <span class="m">x = [1, 1, 0, 0]</span>.',
         '<span class="m">X[0] = 1 + 1 = 2</span>. <span class="m">X[1] = 1 + (−j) = 1 − j</span>. '
         '<span class="m">X[2] = 1 − 1 = 0</span>. <span class="m">X[3] = 1 + j</span>. The result is '
         '<span class="m">[2, 1 − j, 0, 1 + j]</span>. Parseval check: <span class="m">1 + 1 = 2</span> and '
         '<span class="m">(4 + 2 + 0 + 2)/4 = 2</span>.'),
        ('With <span class="m">f<sub>s</sub> = 44100</span> Hz, what is the frequency step of an '
         '<span class="m">N = 4096</span>-point FFT? To get a step of 5 Hz or less, what is the minimum number of '
         'samples, and how many seconds of recording does that take?',
         'The step is <span class="m">44100/4096 ≈ 10.77 Hz</span>. A step of 5 Hz or less requires '
         '<span class="m">N ≥ 44100/5 = 8820</span> samples, which takes <span class="m">8820/44100 = 0.2</span> s.'),
        ('An ADC has 12 bits over a range of ±1 V. What is its quantization step? By what factor does the step shrink '
         'if the converter has 16 bits instead?',
         'The step is <span class="m">2/2<sup>12</sup> = 2/4096 ≈ 0.000488 V</span>. With 16 bits it becomes '
         '<span class="m">2/65536 ≈ 0.0000305 V</span>, smaller by a factor of <span class="m">2<sup>4</sup> = 16</span>. '
         'That improves the signal-to-noise ratio by about <span class="m">4 · 6 = 24 dB</span>.'),
    ],
    ileri=[
        'A. V. Oppenheim and R. W. Schafer, <em>Discrete-Time Signal Processing</em> (3rd ed., 2010): the standard '
        'textbook for the course, with a rigorous treatment of sampling, convolution, the z-transform and the DFT.',
        'S. W. Smith, <em>The Scientist and Engineer\'s Guide to Digital Signal Processing</em> (1997): light on '
        'mathematics and strong on intuition, a good choice for anyone meeting convolution and the FFT for the first '
        'time.',
        'J. G. Proakis and D. G. Manolakis, <em>Digital Signal Processing</em> (4th ed., 2007): covers filter design '
        'and spectral analysis through a large number of worked examples.',
    ],
)
