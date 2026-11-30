# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 16 lecture notes: the question, history and core concepts of Digital '
             'Signal Processing; sampling and aliasing, convolution and filters, the discrete Fourier transform and the '
             'FFT; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A phone microphone turns sound into thousands of numbers every second; an ECG band records a heartbeat as a '
          'sequence of numbers too. Hum, vibration and noise are mixed into those numbers, and removing them does not '
          'require learning anything: exact rules are enough. Digital signal processing is the course that shows how a '
          'signal that has become a sequence of numbers is measured, filtered and split into its frequencies. These notes '
          'introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Sampling', 'Determine a sufficient sampling rate for a signal and compute the frequency at which aliasing '
                     'will appear.'),
        ('Convolution', 'Convolve two short sequences by hand and interpret the result as a system\'s response to its '
                        'input.'),
        ('Filters', 'Say from the frequency response which frequencies a simple FIR filter passes and which it '
                    'suppresses.'),
        ('Fourier transform', 'Compute a four-point DFT by hand and show with operation counts why the FFT is needed.'),
        ('Place of the course', 'State what separates signal processing from image processing, speech recognition, time '
                                'series analysis and information theory.'),
    ],
    giris=[
        'Signals in nature are continuous: sound pressure, voltage and temperature take a value at every instant. A '
        'computer can only store a sequence of numbers. The course opens with this question: if we measure a continuous '
        'signal at regular intervals, do we lose information? The answer is surprising: if we sample faster than twice '
        'the highest frequency in the signal we lose nothing; if we sample slower, the loss takes the form of the signal '
        'silently turning into a different signal.',
        'The second question is: once we have a sequence of numbers, what can we do with it? We want to delete part of it, '
        'smooth part of it, or isolate certain oscillations. For linear time-invariant systems all of these jobs reduce '
        'to a single operation, convolution. Once the rule of convolution is known, writing a filter, adding an echo or '
        'reducing noise all happen in the same framework.',
        ('h3', 'Two languages: time and frequency'),
        'The same signal can be viewed in two ways. In the time view, the signal is the numbers in order. In the '
        'frequency view, the signal is a sum of sinusoids oscillating at different rates, each with an amplitude. The '
        'Fourier transform is the bridge between the two views. Some questions are hard in one language and easy in the '
        'other: removing 50 Hz hum in time is difficult, while in frequency it is enough to delete a single line. Much of '
        'the course is about moving back and forth between these two languages. The same tools carried to two dimensions '
        'become <a href="Chapter_17_Image_Processing.html">Image Processing</a>; combined with language models they become '
        '<a href="Chapter_19_Speech_and_Audio_Processing.html">Speech and Audio Processing</a>.',
    ],
    cekirdek=[
        dict(baslik='Sampling and aliasing', govde=[
            'If we measure a continuous signal every <span class="m">T<sub>s</sub></span> seconds, our sampling rate is '
            '<span class="m">f<sub>s</sub> = 1/T<sub>s</sub></span>. If the highest frequency in the signal is '
            '<span class="m">f<sub>max</sub></span>, then when <span class="m">f<sub>s</sub> &gt; 2 f<sub>max</sub></span> '
            'the signal can be reconstructed exactly from its samples. This is the Nyquist criterion. The frequency '
            '<span class="m">f<sub>s</sub>/2</span> is called the Nyquist frequency.',
            ('tanim', 'Aliasing', '<p>If the sampling rate is too low, a sinusoid at frequency <span class="m">f</span> '
             'appears in the samples at <span class="m">|f − k · f<sub>s</sub>|</span>, where <span class="m">k</span> is '
             'the integer that brings the result between <span class="m">0</span> and '
             '<span class="m">f<sub>s</sub>/2</span>. From the samples alone it is impossible to tell the two sinusoids '
             'apart.</p>'),
            ('ornek', 'The same eight samples from two different signals', '<p>We take '
             '<span class="m">f<sub>s</sub> = 8</span> samples per second; the two signals are '
             '<span class="m">x<sub>1</sub>(t) = cos(2π · 1 · t)</span> and '
             '<span class="m">x<sub>2</sub>(t) = cos(2π · 7 · t)</span>. Let us compute the first eight samples '
             '(<span class="m">t = n/8</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>1 Hz.</strong> <span class="m">cos(2πn/8)</span> for <span class="m">n = 0…7</span>: '
             '1; 0.71; 0; −0.71; −1; −0.71; 0; 0.71.</li>'
             '<li><strong>7 Hz.</strong> <span class="m">cos(2π · 7n/8)</span>: the angle is '
             '<span class="m">2πn − 2πn/8</span>, and since cosine is even and <span class="m">2π</span>-periodic the '
             'value equals <span class="m">cos(2πn/8)</span>. The same eight numbers: '
             '1; 0.71; 0; −0.71; −1; −0.71; 0; 0.71.</li>'
             '<li><strong>Result.</strong> The samples of the two signals are identical. By the formula: '
             '<span class="m">|7 − 1 · 8| = 1 Hz</span>. There is no way to tell from the samples that 7 Hz was ever '
             'there; the signal looks like 1 Hz.</li></ol>'
             '<p>The Nyquist frequency is <span class="m">8/2 = 4 Hz</span>. Because 7 Hz is above this limit it is '
             '"folded" down to 1 Hz. Another example: 3 Hz and 5 Hz also give identical samples at '
             '<span class="m">f<sub>s</sub> = 8</span> (1; −0.71; 0; 0.71; −1; 0.71; 0; −0.71).</p>'),
            'Real systems prevent this by placing a low-pass filter (an anti-aliasing filter) <em>before</em> the sampler: '
            'frequencies above <span class="m">f<sub>s</sub>/2</span> are suppressed before sampling. Once aliasing has '
            'happened after sampling, it cannot be undone. A higher sampling rate is not always better: beyond the '
            'Nyquist limit no new information arrives, only more data and computation.',
            ('h3', 'Quantization: the second loss'),
            'Sampling discretizes time; <em>quantization</em> discretizes amplitude. A B-bit converter rounds the '
            'amplitude to <span class="m">2<sup>B</sup></span> levels. Over the range ±1, 8 bits give a step of '
            '<span class="m">2/256 = 0.0078125</span>; the error is at most half a step. Each extra bit halves the error, '
            'which raises the signal-to-noise ratio by about 6 dB.',
            ('hata', '<p>Believing that "if the highest frequency is 4 kHz, sampling at 4 kHz is enough". The criterion '
             'asks for twice that: <span class="m">f<sub>s</sub> &gt; 8 kHz</span>. For example, '
             '<span class="m">sin(2π · 4000 · t)</span> sampled at exactly 8 kHz gives all-zero samples: the signal '
             'looks as if it were not there at all.</p>'),
        ]),
        dict(baslik='Convolution and filters', govde=[
            'A system is <em>linear</em> and <em>time-invariant</em> (LTI) if summing inputs sums the outputs, and '
            'shifting the input shifts the output by the same amount. Such a system is completely determined by one '
            'sequence: its response to a single unit impulse, <span class="m">h[n]</span>. Since every input is a sum of '
            'scaled and shifted impulses, the output is the <strong>convolution</strong> of the input with '
            '<span class="m">h</span>.',
            ('tanim', 'Convolution', '<span class="m">y[n] = Σ<sub>k</sub> h[k] · x[n − k]</span>. '
             'The convolution of two sequences of lengths <span class="m">N</span> and <span class="m">M</span> has '
             'length <span class="m">N + M − 1</span>. If <span class="m">h</span> has finite length, the system is '
             'called an FIR (finite impulse response) filter.'),
            ('ornek', 'A three-point sum and a two-point average', '<p>First a small convolution: '
             '<span class="m">x = [1, 2, 3]</span>, <span class="m">h = [1, 1, 1]</span>.</p>'
             '<ol class="nt-steps">'
             '<li>Length <span class="m">3 + 3 − 1 = 5</span>.</li>'
             '<li><span class="m">y[0] = 1</span>.</li>'
             '<li><span class="m">y[1] = 1 + 2 = 3</span>.</li>'
             '<li><span class="m">y[2] = 1 + 2 + 3 = 6</span>.</li>'
             '<li><span class="m">y[3] = 2 + 3 = 5</span>; <span class="m">y[4] = 3</span>.</li></ol>'
             '<p>The result is <span class="m">[1, 3, 6, 5, 3]</span>. Now take <span class="m">h = [0.5, 0.5]</span> '
             '(a two-point moving average) with <span class="m">x = [2, 4, 6, 4, 2, 0]</span>: each output is the '
             'average of the current and the previous sample; the result is '
             '<span class="m">[1, 3, 5, 5, 3, 1, 0]</span>. The sharp peak is smoothed: two 5s in place of a single 6. '
             'Applied to <span class="m">x = [1, −1, 1, −1]</span>, which changes sign at every step, the same filter '
             'gives <span class="m">[0.5, 0, 0, 0, −0.5]</span>: the middle values are zero, so the fastest oscillation '
             'has been removed completely (the two end values come from the sequence starting and ending).</p>'),
            'This example shows what a filter does at the level of <em>frequency</em>. Since every signal is a sum of '
            'sinusoids, to understand a filter we look at how much each sinusoid is amplified as it passes through; this '
            'is the <strong>frequency response</strong> <span class="m">H(ω)</span>. Here '
            '<span class="m">ω = 2πf/f<sub>s</sub></span> in radians per sample; the Nyquist frequency corresponds to '
            '<span class="m">ω = π</span>.',
            ('ornek', 'Frequency response of the moving average', '<p>For <span class="m">h = [0.5, 0.5]</span>, '
             '<span class="m">H(ω) = 0.5 + 0.5 e<sup>−jω</sup></span>.</p>'
             '<ol class="nt-steps">'
             '<li>Magnitude <span class="m">|H(ω)| = |cos(ω/2)|</span>.</li>'
             '<li><span class="m">ω = 0</span> (a constant signal): <span class="m">|H| = 1</span>; passes unchanged.</li>'
             '<li><span class="m">ω = π/2</span> (<span class="m">f<sub>s</sub>/4</span>): '
             '<span class="m">|H| = cos(π/4) ≈ 0.71</span>.</li>'
             '<li><span class="m">ω = π</span> (the fastest oscillation): <span class="m">|H| = cos(π/2) = 0</span>; '
             'fully suppressed.</li></ol>'
             '<p>So the moving average is a <em>low-pass</em> filter. The difference filter '
             '<span class="m">h = [1, −1]</span> gives <span class="m">|H(ω)| = 2|sin(ω/2)|</span>: 0 at '
             '<span class="m">ω = 0</span> and 2 at <span class="m">ω = π</span>; it passes high frequencies and cuts '
             'the constant value (high-pass).</p>'),
            ('hata', '<p>Believing that a filter "recognizes" noise and deletes it. A filter looks only at frequency. If '
             'the noise lies in the same frequency band as the signal, no linear filter can separate them; lengthening '
             'the window reduces noise but also smears sharp detail in the signal, such as the R peak in an ECG.</p>'),
        ]),
        dict(baslik='The discrete Fourier transform and the FFT', govde=[
            'To look through the frequency eye, we split a sequence of <span class="m">N</span> samples into '
            '<span class="m">N</span> complex sinusoids. This operation is the <em>discrete Fourier transform</em> (DFT). '
            'The <span class="m">k</span>-th output measures the component of the sequence at frequency '
            '<span class="m">k · f<sub>s</sub>/N</span>.',
            ('tanim', 'Discrete Fourier transform', '<span class="m">X[k] = Σ<sub>n=0</sub><sup>N−1</sup> x[n] · '
             'e<sup>−j2πkn/N</sup></span>, <span class="m">k = 0, …, N−1</span>. The magnitude '
             '<span class="m">|X[k]|</span> gives the size of the component at that frequency; for a real signal, '
             '<span class="m">k</span> and <span class="m">N − k</span> are two faces of the same component.'),
            ('ornek', 'A four-point DFT', '<p><span class="m">x = [1, 2, 3, 4]</span>, <span class="m">N = 4</span>. '
             'The transform factors are powers of <span class="m">e<sup>−j2π/4</sup> = −j</span>.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">X[0] = 1 + 2 + 3 + 4 = 10</span> (the sum, i.e. 4 times the mean).</li>'
             '<li><span class="m">X[1] = 1 + 2(−j) + 3(−1) + 4(j) = −2 + 2j</span>.</li>'
             '<li><span class="m">X[2] = 1 − 2 + 3 − 4 = −2</span>.</li>'
             '<li><span class="m">X[3] = 1 + 2(j) + 3(−1) + 4(−j) = −2 − 2j</span>.</li>'
             '<li><strong>Check.</strong> Parseval: <span class="m">Σ|x|<sup>2</sup> = 1 + 4 + 9 + 16 = 30</span> and '
             '<span class="m">(1/N) Σ|X|<sup>2</sup> = (100 + 8 + 4 + 8)/4 = 30</span>. Both sides agree.</li></ol>'
             '<p>A more intuitive example: <span class="m">x = [1, 0, −1, 0]</span> is one period of a cosine at '
             '<span class="m">f<sub>s</sub>/4</span>. Its DFT is <span class="m">X = [0, 2, 0, 2]</span>. All the energy '
             'sits at <span class="m">k = 1</span> and <span class="m">k = 3 = N − 1</span>; that is the cosine\'s one '
             'frequency.</p>'),
            'If we compute the definition directly, each <span class="m">X[k]</span> takes <span class="m">N</span> '
            'multiplications, about <span class="m">N<sup>2</sup></span> operations in all. The 1965 algorithm of Cooley '
            'and Tukey splits the sequence into even- and odd-numbered samples and applies the same step recursively, '
            'bringing the count down to the order of <span class="m">N log<sub>2</sub> N</span>. For '
            '<span class="m">N = 1024</span>, <span class="m">N<sup>2</sup> = 1,048,576</span> while '
            '<span class="m">N log<sub>2</sub> N = 10,240</span>: about 100 times fewer operations. The result is the '
            'same; the FFT is not a separate transform but a fast way to compute the DFT.',
            ('h3', 'Resolution and leakage'),
            'The DFT\'s frequency step is <span class="m">f<sub>s</sub>/N</span>; to separate two close frequencies you '
            'need a longer record. For <span class="m">f<sub>s</sub> = 8000 Hz</span> and <span class="m">N = 1024</span> '
            'the step is <span class="m">8000/1024 ≈ 7.81 Hz</span>. Also, if the record does not contain a whole number '
            'of periods of a sinusoid, energy "leaks" into neighboring bins (spectral leakage); to reduce it we multiply '
            'the sequence by a window (such as Hann) that tapers toward the ends.',
            ('hata', '<p>Believing that every line in a spectrum is a real frequency component. In an unwindowed FFT, '
             'leakage produces lines and peaks that are not actually there; interpreting a spectrum without choosing a '
             'suitable window leads to wrong diagnoses.</p>'),
        ]),
    ],
    ozet=[
        'Signal processing measures, filters and transforms sampled signals with exact mathematics; the course rests on '
        'linear system theory, not on learning.',
        'Without <span class="m">f<sub>s</sub> &gt; 2 f<sub>max</sub></span> aliasing occurs: a 7 Hz sinusoid sampled at '
        '8 Hz gives the same samples as a 1 Hz sinusoid and cannot be recovered.',
        'The output of a linear time-invariant system is the convolution of the input with the impulse response; the '
        'length of a convolution is <span class="m">N + M − 1</span>.',
        'A filter works by frequency: <span class="m">[0.5, 0.5]</span> is low-pass '
        '(<span class="m">|H| = cos(ω/2)</span>), <span class="m">[1, −1]</span> is high-pass.',
        'The DFT turns time into frequency; the FFT gives the same result in <span class="m">N log<sub>2</sub> N</span> '
        'operations instead of <span class="m">N<sup>2</sup></span>. Resolution is <span class="m">f<sub>s</sub>/N</span>; '
        'a window is used against leakage.',
    ],
    sorular=[
        ('A sensor\'s highest frequency is 3 kHz. What must the sampling rate be at least? At what frequency does a 5 kHz '
         'sinusoid sampled at 8 kHz appear?',
         'By the Nyquist criterion <span class="m">f<sub>s</sub> &gt; 2 · 3 = 6 kHz</span>. 5 kHz is above the Nyquist '
         'frequency <span class="m">4 kHz</span>; it appears at <span class="m">|5 − 8| = 3 kHz</span>. '
         '(The samples are the same as those of a 3 kHz sinusoid: 1; −0.71; 0; 0.71; −1; 0.71; 0; −0.71.)'),
        ('Convolve <span class="m">x = [1, 2, 1]</span> and <span class="m">h = [1, 3]</span>.',
         'Length <span class="m">3 + 2 − 1 = 4</span>. <span class="m">y[0] = 1·1 = 1</span>; '
         '<span class="m">y[1] = 1·3 + 2·1 = 5</span>; <span class="m">y[2] = 2·3 + 1·1 = 7</span>; '
         '<span class="m">y[3] = 1·3 = 3</span>. The result is <span class="m">[1, 5, 7, 3]</span>.'),
        ('What is the magnitude response of the filter <span class="m">y[n] = x[n] − x[n−1]</span> at '
         '<span class="m">ω = π/2</span> and <span class="m">ω = π</span>? What kind of filter is it?',
         'The impulse response is <span class="m">[1, −1]</span>; <span class="m">|H(ω)| = 2|sin(ω/2)|</span>. '
         'At <span class="m">ω = π/2</span>: <span class="m">2 sin(π/4) ≈ 1.41</span>. '
         'At <span class="m">ω = π</span>: <span class="m">2 sin(π/2) = 2</span>. Since it is 0 at '
         '<span class="m">ω = 0</span>, it is a high-pass filter.'),
        ('Compute the four-point DFT of <span class="m">x = [1, 1, 0, 0]</span>.',
         '<span class="m">X[0] = 1 + 1 = 2</span>. <span class="m">X[1] = 1 + (−j) = 1 − j</span>. '
         '<span class="m">X[2] = 1 − 1 = 0</span>. <span class="m">X[3] = 1 + j</span>. The result is '
         '<span class="m">[2, 1 − j, 0, 1 + j]</span>. Parseval: <span class="m">1 + 1 = 2</span> and '
         '<span class="m">(4 + 2 + 0 + 2)/4 = 2</span>.'),
        ('With <span class="m">f<sub>s</sub> = 44100</span> Hz, what is the frequency step of a '
         '<span class="m">N = 4096</span>-point FFT? For the step to be at most 5 Hz, how many samples and how many '
         'seconds of recording are needed at least?',
         'The step is <span class="m">44100/4096 ≈ 10.77 Hz</span>. For a step of at most 5 Hz we need '
         '<span class="m">N ≥ 44100/5 = 8820</span> samples; the duration is <span class="m">8820/44100 = 0.2</span> s.'),
        ('An ADC is 12-bit over a ±1 V range. What is the quantization step? If the bit count goes to 16, how much '
         'smaller does the step become?',
         'The step is <span class="m">2/2<sup>12</sup> = 2/4096 ≈ 0.000488 V</span>. At 16 bits it is '
         '<span class="m">2/65536 ≈ 0.0000305 V</span>; the step shrinks by <span class="m">2<sup>4</sup> = 16</span> '
         'times. That is an improvement of about <span class="m">4 · 6 = 24 dB</span> in signal-to-noise ratio.'),
    ],
    ileri=[
        'A. V. Oppenheim and R. W. Schafer, <em>Discrete-Time Signal Processing</em> (3rd ed., 2010): the standard '
        'textbook for the course; treats sampling, convolution, the z-transform and the DFT rigorously.',
        'S. W. Smith, <em>The Scientist and Engineer\'s Guide to Digital Signal Processing</em> (1997): light on '
        'mathematics and heavy on intuition; suits anyone meeting convolution and the FFT for the first time.',
        'J. G. Proakis and D. G. Manolakis, <em>Digital Signal Processing</em> (4th ed., 2007): works through filter '
        'design and spectral analysis with many solved examples.',
    ],
)
