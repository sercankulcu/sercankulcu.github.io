# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 19 lecture notes: the question and core concepts of Speech Recognition '
             'and Audio Processing; sampling, framing and the spectrum, the mel scale and MFCC, combining the acoustic and '
             'language models, word error rate; worked examples, overlaps and differences with neighboring courses.'),
    lead=('When we say "what\'s the weather tomorrow" to a phone, the right sentence appears within seconds. Yet all the '
          'microphone and the computer receive is a sequence of sixteen thousand numbers per second, with no word, '
          'syllable or silence boundaries marked. Speech recognition is the course about the road from that sequence of '
          'numbers to text: turning sound into numbers, extracting features that resemble what the ear hears, and choosing '
          'the most likely word sequence. These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('Digital sound', 'Find the highest representable frequency from the sampling rate; compute the number of frames '
                          'in a recording.'),
        ('Spectrum', 'Compute the discrete Fourier transform of a tiny signal by hand and read off which frequency it '
                     'contains.'),
        ('Mel and MFCC', 'Convert Hz to the mel scale and follow the MFCC pipeline of triangular filters, logarithm and '
                         'cosine transform.'),
        ('Decoding and evaluation', 'Combine acoustic and language model scores to pick the most likely sentence; '
                                    'compute the word error rate of a sentence pair.'),
        ('Place of the course', 'State what separates speech recognition from signal processing, natural language '
                                'processing, deep learning and biometrics.'),
    ],
    giris=[
        'In written text words are separated by spaces and every letter is the same symbol each time. In speech there is '
        'often no silence between words, the same sound produces a very different waveform depending on the speaker, the '
        'speed and the surroundings, and neighboring sounds influence one another. That is why "map sound directly to '
        'words" does not work. The course asks: how do we get from an ambiguous, noisy and variable waveform to the '
        'most likely text?',
        'The answer has two parts. First, sound is converted into features that change slowly and distinguish speech '
        'sounds (spectrogram, MFCC). Then the features are interpreted with two sources of knowledge: the '
        '<strong>acoustic model</strong> answers "which sound does this stretch of audio resemble?", and the '
        '<strong>language model</strong> answers "which word sequence is more likely in this language?". The two are '
        'multiplied, or their logarithms added, and the highest-scoring sentence is chosen.',
        ('h3', 'Beyond speech'),
        'The course is not only about recognizing speech. The same features are used to find out whose voice it is '
        '(speaker recognition), to tell events in the environment apart (a siren, breaking glass, a cough) and to turn '
        'text into natural-sounding speech (speech synthesis). The foundations of signal processing are covered in '
        '<a href="Chapter_16_Digital_Signal_Processing.html">Digital Signal Processing</a>; here we use only as much of '
        'it as we need.',
    ],
    cekirdek=[
        dict(baslik='Turning sound into numbers: sampling, frames and the spectrum', govde=[
            'A microphone converts the changes in air pressure into a continuous voltage. The computer measures this voltage '
            'at equal intervals; the number of measurements per second is the <em>sampling rate</em>. The most common value '
            'in speech recognition is 16 kHz, and 8 kHz on a telephone line. In the resulting sequence no frequency above '
            'half the sampling rate can be represented.',
            ('tanim', 'Nyquist limit', 'If the sampling rate is <span class="m">f<sub>s</sub></span>, the highest '
             'frequency that can be told apart in the sequence is <span class="m">f<sub>s</sub> / 2</span>. A higher '
             'frequency appears as if it were as far below <span class="m">f<sub>s</sub></span> as it really is above it '
             '(aliasing).'),
            'The properties of speech (which sound is being uttered) can be treated as constant within a window of about 25 '
            'milliseconds. So the signal is cut into short, overlapping <em>frames</em> (for example 25 ms long, shifted '
            'by 10 ms) and the frequency content of every frame is computed with the discrete Fourier transform (DFT). '
            'Putting the spectra of the frames side by side gives the <strong>spectrogram</strong>: time on the '
            'horizontal axis, frequency on the vertical axis, energy as color.',
            ('ornek', 'A spectrum from eight samples', '<p>The sampling rate is <span class="m">f<sub>s</sub> = 8000 Hz</span> '
             'and the signal is <span class="m">x = 1, 0, −1, 0, 1, 0, −1, 0</span> (eight samples; this is the sequence '
             '<span class="m">cos(π n / 2)</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Frequency resolution.</strong> In an <span class="m">N = 8</span> point DFT, bin '
             '<span class="m">k</span> corresponds to <span class="m">k · f<sub>s</sub> / N = 1000 k Hz</span>: the bins are '
             '0, 1000, 2000, … Hz.</li>'
             '<li><strong>The sequence repeats every four samples.</strong> One period takes 4 samples, so the signal has '
             'frequency <span class="m">8000 / 4 = 2000 Hz</span>.</li>'
             '<li><strong>DFT.</strong> Computing it gives magnitudes <span class="m">|X<sub>0</sub>…X<sub>7</sub>| = 0, 0, 4, '
             '0, 0, 0, 4, 0</span>. All the energy is in bin <span class="m">k = 2</span> (and its mirror image '
             '<span class="m">k = 6</span>).</li>'
             '<li><strong>Reading it.</strong> Bin <span class="m">k = 2</span> means <span class="m">2 · 1000 = 2000 Hz</span>; '
             'the DFT has correctly found a 2 kHz tone.</li></ol>'
             '<p>In a real frame, 25 ms at 16 kHz is 400 samples; the DFT is usually computed after padding to 512 points, '
             'which gives a bin spacing of <span class="m">16000 / 512 = 31.25 Hz</span>.</p>'),
            ('ornek', 'How many frames in one second?', '<p>At 16 kHz, 1 second = 16000 samples. The frame is 25 ms '
             '(<span class="m">0.025 · 16000 = 400</span> samples), the shift is 10 ms (<span class="m">160</span> samples).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Start of the last frame.</strong> A frame must fit completely: it can start at sample '
             '<span class="m">16000 − 400 = 15600</span> at the latest.</li>'
             '<li><strong>Number of starts.</strong> <span class="m">⌊15600 / 160⌋ + 1 = 97 + 1 = 98</span>.</li></ol>'
             '<p>So one second of speech becomes 98 frames, each with one spectrum. Neighboring frames overlap by 15 ms '
             '(240 samples), so no information is lost at the boundary of a speech sound.</p>'),
            ('hata', '<p>Choosing a low sampling rate just to save file size. In a recording made at 8 kHz, a 7 kHz sound '
             'appears as <span class="m">8000 − 7000 = 1000 Hz</span>: <span class="m">cos(2π · 7000 n / 8000)</span> and '
             '<span class="m">cos(2π · 1000 n / 8000)</span> give exactly the same samples. That is why high frequencies '
             'are removed with a low-pass filter before sampling; aliasing cannot be repaired afterwards.</p>'),
        ]),
        dict(baslik='The mel scale and MFCC', govde=[
            'A spectrogram gives one number per bin, which is 257 numbers for a 512-point DFT. Most of them are '
            'unnecessary for telling speech sounds apart, and neighboring bins depend strongly on each other. Moreover, '
            'our ears do not perceive frequency linearly: we hear the difference between 1000 and 2000 Hz as much larger '
            'than the difference between 7000 and 8000 Hz. The <em>mel scale</em> models this perception.',
            ('tanim', 'Mel scale', '<span class="m">mel(f) = 2595 · log<sub>10</sub>(1 + f / 700)</span>, with '
             '<span class="m">f</span> in Hz. This form sets the scale to about 1000 mel at 1000 Hz. (Versions with other '
             'constants also exist.)'),
            'MFCCs (mel-frequency cepstral coefficients) are produced in four steps: (1) compute the power spectrum of the '
            'frame; (2) pass the spectrum through triangular filters equally spaced on the mel scale and sum the energy in '
            'each filter; (3) take the logarithm of the energies (our perception of loudness is also logarithmic); '
            '(4) apply the cosine transform (DCT) to the logarithms and keep the first 12–13 coefficients. The DCT removes '
            'the dependence between neighboring filters.',
            ('ornek', 'Mel values and three triangular filters', '<p>We place three triangular filters over 0–4000 Hz. '
             'First we find the end points on the mel scale.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Hz → mel.</strong> <span class="m">mel(1000) ≈ 1000</span>, <span class="m">mel(2000) ≈ 1521</span>, '
             '<span class="m">mel(4000) ≈ 2146</span>. The 1000–2000 Hz interval is 521 mel; the 7000–8000 Hz interval is '
             'only 138 mel: high frequencies are compressed.</li>'
             '<li><strong>Equal division on the mel axis.</strong> The range 0 to 2146 mel is split into four equal parts: '
             '<span class="m">0, 536.5, 1073.0, 1609.5, 2146.1</span> mel.</li>'
             '<li><strong>Back to Hz.</strong> With <span class="m">f = 700 · (10<sup>mel/2595</sup> − 1)</span> these five '
             'points become <span class="m">0, 427, 1114, 2220, 4000 Hz</span>. The filters lie between these points: '
             'their centers are 427, 1114 and 2220 Hz, and their widths grow with frequency.</li>'
             '<li><strong>One tone, two filters.</strong> A pure 1000 Hz tone lies on the falling side of filter 1 and the '
             'rising side of filter 2. The weights: for filter 2, <span class="m">(1000 − 427) / (1114 − 427) ≈ 0.834</span>; '
             'for filter 1, <span class="m">(1114 − 1000) / (1114 − 427) ≈ 0.166</span>; filter 3 starts at 1114 Hz, '
             'so its weight is 0. The weights sum to 1.</li></ol>'),
            ('ornek', 'Logarithm and cosine transform', '<p>Suppose the energies of the three filters in one frame are '
             '<span class="m">E = 100, 10, 1</span> (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Logarithm.</strong> <span class="m">log<sub>10</sub> E = 2, 1, 0</span>.</li>'
             '<li><strong>DCT.</strong> <span class="m">c<sub>k</sub> = Σ<sub>j</sub> log E<sub>j</sub> · '
             'cos(π k (j + 0.5) / 3)</span>, <span class="m">j = 0, 1, 2</span>.</li>'
             '<li><span class="m">c<sub>0</sub> = 2 + 1 + 0 = 3</span> (overall loudness).</li>'
             '<li><span class="m">c<sub>1</sub> = 2 · cos(π/6) + 1 · cos(π/2) + 0 = 2 · 0.866 ≈ 1.73</span> '
             '(the tilt of the energy toward low frequencies).</li>'
             '<li><span class="m">c<sub>2</sub> = 2 · cos(π/3) + 1 · cos(π) + 0 · cos(5π/3) = 1 − 1 = 0</span>.</li></ol>'
             '<p>The shape of the spectrum fits into three numbers: <span class="m">c = (3, 1.73, 0)</span>. Real MFCCs use '
             '20–40 filters and keep the first 13 coefficients.</p>'),
            ('hata', '<p>Assuming MFCC is the best feature in every situation. MFCC deliberately discards pitch '
             'information and concentrates on telling speech sounds apart. For recognizing musical notes or emotion, '
             'other features are needed. Deep acoustic models often take the log-mel spectrogram directly and skip '
             'the DCT step.</p>'),
        ]),
        dict(baslik='Acoustic model, language model and word error rate', govde=[
            'Given the acoustic feature sequence <span class="m">X</span>, we look for the most likely word sequence '
            '<span class="m">W</span>. Bayes\' rule gives <span class="m">P(W | X) ∝ P(X | W) · P(W)</span>: '
            '<span class="m">P(X | W)</span> comes from the acoustic model and <span class="m">P(W)</span> from the '
            'language model. In practice the logarithms of the probabilities are added and the language model gets a '
            'weight <span class="m">λ</span>: '
            '<span class="m">score(W) = log P(X | W) + λ · log P(W)</span>. Trying every candidate sentence is impossible; '
            'the Viterbi algorithm and beam search find the best candidates cheaply.',
            ('ornek', 'Two candidate sentences', '<p>For the same audio there are two candidates: "recognize speech" and '
             'the similar-sounding "wreck a nice beach". The acoustic model finds the second slightly more likely; the '
             'language model finds the first much more likely. The log<sub>10</sub> values (illustrative):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Candidate</th><th>log P(X | W)</th>'
             '<th>log P(W)</th><th>Score, λ = 0</th><th>Score, λ = 1</th></tr></thead><tbody>'
             '<tr><td>recognize speech</td><td>−42</td><td>−5</td><td>−42</td><td>−47</td></tr>'
             '<tr><td>wreck a nice beach</td><td>−41</td><td>−9</td><td>−41</td><td>−50</td></tr>'
             '</tbody></table></div>'
             '<p>With the acoustic model alone (<span class="m">λ = 0</span>), −41 &gt; −42, so the second sentence wins; '
             'with the language model (<span class="m">λ = 1</span>), −47 &gt; −50, so the first sentence wins. '
             'For <span class="m">λ = 2</span> the scores are −52 and −59 and the gap widens. The language model is '
             'decisive in separating similar sounds.</p>'),
            ('h3', 'Word error rate'),
            'A system is evaluated by comparing the text it recognizes with a hand-written correct text (the reference). '
            'The minimum number of edits between the two sequences is counted in three kinds of error: substitutions (S), '
            'deletions (D) and insertions (I).',
            ('tanim', 'Word error rate (WER)', '<span class="m">WER = (S + D + I) / N</span>, where '
             '<span class="m">N</span> is the number of words in the reference. Because of insertions, WER can exceed 1.'),
            ('ornek', 'A five-word sentence', '<p>Reference: <em>tomorrow the weather is nice</em> '
             '(<span class="m">N = 5</span>). System output: <em>tomorrow weather was nice please</em>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Alignment.</strong> tomorrow = tomorrow, <em>the</em> deleted, weather = weather, '
             '<em>is</em> replaced by <em>was</em>, nice = nice, an extra <em>please</em> at the end.</li>'
             '<li><strong>Counting.</strong> <span class="m">S = 1, D = 1, I = 1</span>; the minimum edit distance '
             '(Levenshtein distance) confirms it is 3.</li>'
             '<li><strong>Rate.</strong> <span class="m">WER = 3 / 5 = 0.6</span>, that is 60%.</li></ol>'
             '<p>Although most words are in place, <em>was</em> and <em>please</em> change the meaning; WER is a harsher '
             'measure than word accuracy.</p>'),
            ('hata', '<p>Reading WER as "percent accuracy". WER = 60% does not simply mean 50% of the words are right; '
             'WER can also exceed 1. If the reference has five words and the system outputs eight words, none of them '
             'matching, the minimum number of edits is 5 substitutions and 3 insertions, that is 8: WER = 8/5 = 160%. '
             'Also, in agglutinative languages such as Turkish a single suffix difference makes a whole word wrong, so WER '
             'comes out higher than in English; some studies therefore also report the character error rate.</p>'),
        ]),
    ],
    ozet=[
        'Sound is converted to a sequence of numbers by sampling; frequencies above half the sampling rate cannot be '
        'represented (the Nyquist limit).',
        'The signal is cut into 25 ms frames with a 10 ms shift; the DFT of each frame gives a spectrum, and the spectra '
        'together form the spectrogram (at 16 kHz, 1 second = 98 frames).',
        'MFCC passes the power spectrum through triangular filters on the mel scale, takes the logarithm and applies the '
        'DCT, matching the ear\'s perception of frequency and loudness.',
        'Recognition searches for the most likely sentence by combining the acoustic and language model scores: '
        '<span class="m">log P(X | W) + λ log P(W)</span>.',
        'Success is measured by the word error rate, <span class="m">(S + D + I) / N</span>; it can exceed 1 and is not '
        'simply one minus accuracy.',
    ],
    sorular=[
        ('A telephone line is sampled at 8 kHz. What is the highest frequency that can be represented in the sequence? '
         'At what frequency does a 5 kHz tone appear in the recording?',
         'The highest frequency is 8000 / 2 = 4000 Hz. 5 kHz is above this limit, so it aliases: it appears at '
         '8000 − 5000 = 3000 Hz (<span class="m">cos(2π · 5000 n / 8000) = cos(2π · 3000 n / 8000)</span>).'),
        ('A recording lasts 2 seconds at 16 kHz; the frame is 25 ms and the shift is 10 ms. How many frames are obtained?',
         'There are 32000 samples, the frame is 400 and the shift is 160. <span class="m">⌊(32000 − 400) / 160⌋ + 1 = '
         '⌊197.5⌋ + 1 = 198</span> frames.'),
        ('A 512-point DFT is used at 16 kHz. What is the bin spacing in Hz? Which bin does a 1000 Hz tone fall into?',
         'The spacing is 16000 / 512 = 31.25 Hz. 1000 / 31.25 = 32, so bin 32 (counting bins from 0).'),
        ('The sequence <span class="m">x = 0, 1, 0, −1</span> completes one period in 4 samples and the sampling rate is '
         '8000 Hz. What is the frequency of the signal?',
         'One period takes 4 samples; the frequency is 8000 / 4 = 2000 Hz. (The magnitudes of the 4-point DFT come out as '
         '0, 2, 0, 2; the energy is in bin <span class="m">k = 1</span>, and <span class="m">1 · 8000 / 4 = 2000 Hz</span> '
         'agrees.)'),
        ('Reference: <em>please open the door</em>. System: <em>open the doors</em>. What are S, D, I and the WER?',
         'Alignment: <em>please</em> deleted (D = 1), <em>door</em> replaced by <em>doors</em> (S = 1), no insertions '
         '(I = 0). N = 4, WER = (1 + 1 + 0) / 4 = 0.5.'),
        ('For the same audio, candidate A has acoustic score −30 and language model score −4; candidate B has −28 and −8 '
         '(log values). Which wins for λ = 1? At which λ do they tie? What does this say about the role of the language model?',
         'λ = 1: A = −30 − 4 = −34, B = −28 − 8 = −36; A wins. Tie: −30 − 4λ = −28 − 8λ, so 4λ = 2 and λ = 0.5. '
         'For λ &lt; 0.5 B wins, for λ &gt; 0.5 A wins. B is slightly better acoustically but much less likely as language; '
         'as the weight of the language model grows, such candidates are eliminated.'),
    ],
    ileri=[
        'D. Jurafsky and J. H. Martin, <em>Speech and Language Processing</em>: the standard textbook for speech '
        'recognition, acoustic and language models and WER.',
        'L. R. Rabiner and B.-H. Juang, <em>Fundamentals of Speech Recognition</em> (1993): a detailed account of sampling, '
        'feature extraction, hidden Markov models and decoding.',
        'X. Huang, A. Acero and H.-W. Hon, <em>Spoken Language Processing</em> (2001): speech production, perception, '
        'recognition and synthesis in one book.',
    ],
)
