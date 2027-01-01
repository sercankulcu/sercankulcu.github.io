# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 19 lecture notes, Speech Recognition and Audio Processing: sampling, framing and the spectrum, the mel scale and MFCC.',
    lead=('Ask a phone "what\'s the weather tomorrow" and the right sentence appears within seconds. Yet all the '
          'microphone and the computer actually receive is a stream of sixteen thousand numbers per second, with no '
          'boundaries marking words, syllables or silences. Speech recognition is the course about getting from that '
          'stream of numbers to text: turning sound into numbers, extracting features that resemble what the ear hears, '
          'and choosing the most likely sequence of words. These notes introduce the course and work through its three '
          'core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Digital sound', 'Find the highest frequency a given sampling rate can represent, and compute how many frames a '
                          'recording yields.'),
        ('Spectrum', 'Compute the discrete Fourier transform of a tiny signal by hand and read off which frequency it '
                     'contains.'),
        ('Mel and MFCC', 'Convert Hz to the mel scale and follow the MFCC pipeline of triangular filters, logarithm and '
                         'cosine transform.'),
        ('Decoding and evaluation', 'Combine acoustic and language model scores to choose the most likely sentence, and '
                                    'compute the word error rate for a pair of sentences.'),
        ('Where the course fits', 'Explain how speech recognition differs from signal processing, natural language '
                                'processing, deep learning and biometrics.'),
    ],
    giris=[
        'In written text, words are separated by spaces and each letter is the same symbol every time it appears. In '
        'speech there is often no pause between words, the same sound produces very different waveforms depending on '
        'the speaker, the speed and the surroundings, and neighboring sounds affect one another. A direct mapping from '
        'sound to words therefore does not work. The question the course asks is how to get from an ambiguous, noisy and '
        'variable waveform to the most likely text.',
        'The answer comes in two parts. First, the sound is converted into features that change slowly and that '
        'distinguish speech sounds (the spectrogram, MFCC). Then these features are interpreted using two sources of '
        'knowledge: the <strong>acoustic model</strong>, which asks which sound a stretch of audio resembles, and the '
        '<strong>language model</strong>, which asks which word sequence is more likely in the language. Their '
        'probabilities are multiplied (or their logarithms added), and the sentence with the highest score is chosen.',
        ('h3', 'Beyond speech'),
        'The course is not limited to recognizing speech. The same features are used to identify whose voice it is '
        '(speaker recognition), to distinguish events in the environment such as a siren, breaking glass or a cough, and '
        'to turn text into natural-sounding speech (speech synthesis). The foundations of signal processing are covered '
        'in <a href="Chapter_16_Digital_Signal_Processing.html">Digital Signal Processing</a>; here we use only as much '
        'of it as we need.',
    ],
    cekirdek=[
        dict(baslik='Turning sound into numbers: sampling, frames and the spectrum', govde=[
            'A microphone converts changes in air pressure into a continuous voltage, which the computer measures at equal '
            'intervals. The number of measurements per second is the <em>sampling rate</em>; the most common value in '
            'speech recognition is 16 kHz, and on a telephone line it is 8 kHz. The resulting sequence cannot represent any '
            'frequency above half the sampling rate.',
            ('tanim', 'Nyquist limit', 'With a sampling rate of <span class="m">f<sub>s</sub></span>, the highest '
             'frequency that can be distinguished in the sequence is <span class="m">f<sub>s</sub> / 2</span>. A '
             'frequency between <span class="m">f<sub>s</sub> / 2</span> and <span class="m">f<sub>s</sub></span> shows up '
             'mirrored: it appears as far below <span class="m">f<sub>s</sub> / 2</span> as it actually lies above it (aliasing).'),
            'The properties of speech, such as which sound is being produced, can be treated as constant over a window of '
            'about 25 milliseconds. The signal is therefore cut into short, overlapping <em>frames</em> (for example 25 ms '
            'long, shifted by 10 ms), and the frequency content of each frame is computed with the discrete Fourier '
            'transform (DFT). Placing the spectra of successive frames side by side gives the '
            '<strong>spectrogram</strong>, with time on the horizontal axis, frequency on the vertical axis and energy '
            'shown as color.',
            ('ornek', 'A spectrum from eight samples', '<p>The sampling rate is <span class="m">f<sub>s</sub> = 8000 Hz</span> '
             'and the signal is <span class="m">x = 1, 0, −1, 0, 1, 0, −1, 0</span>, eight samples of the sequence '
             '<span class="m">cos(π n / 2)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Frequency resolution.</strong> In an <span class="m">N = 8</span> point DFT, bin '
             '<span class="m">k</span> corresponds to <span class="m">k · f<sub>s</sub> / N = 1000 k Hz</span>, so the bins '
             'sit at 0, 1000, 2000, … Hz.</li>'
             '<li><strong>The sequence repeats every four samples.</strong> One period spans 4 samples, so the signal\'s '
             'frequency is <span class="m">8000 / 4 = 2000 Hz</span>.</li>'
             '<li><strong>DFT.</strong> The computation gives the magnitudes <span class="m">|X<sub>0</sub>…X<sub>7</sub>| = 0, 0, 4, '
             '0, 0, 0, 4, 0</span>. All the energy is in bin <span class="m">k = 2</span> and its mirror image '
             '<span class="m">k = 6</span>.</li>'
             '<li><strong>Reading it.</strong> Bin <span class="m">k = 2</span> corresponds to <span class="m">2 · 1000 = 2000 Hz</span>, '
             'so the DFT has correctly identified a 2 kHz tone.</li></ol>'
             '<p>A real 25 ms frame at 16 kHz contains 400 samples. The DFT is usually computed after padding it to 512 '
             'points, which gives a bin spacing of <span class="m">16000 / 512 = 31.25 Hz</span>.</p>'),
            ('ornek', 'How many frames in one second?', '<p>At 16 kHz, 1 second is 16000 samples. A frame lasts 25 ms '
             '(<span class="m">0.025 · 16000 = 400</span> samples) and the shift is 10 ms (<span class="m">160</span> samples).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Start of the last frame.</strong> Every frame must fit completely, so the last one can start no '
             'later than sample <span class="m">16000 − 400 = 15600</span>.</li>'
             '<li><strong>Number of starting points.</strong> <span class="m">⌊15600 / 160⌋ + 1 = 97 + 1 = 98</span>.</li></ol>'
             '<p>One second of speech thus becomes 98 frames, each with its own spectrum. Neighboring frames overlap by '
             '15 ms (240 samples), so nothing is lost where one speech sound ends and the next begins.</p>'),
            ('hata', '<p>Choosing a low sampling rate just to keep files small. In a recording made at 8 kHz, a 7 kHz sound '
             'shows up at <span class="m">8000 − 7000 = 1000 Hz</span>, because <span class="m">cos(2π · 7000 n / 8000)</span> '
             'and <span class="m">cos(2π · 1000 n / 8000)</span> produce exactly the same samples. High frequencies are '
             'therefore removed with a low-pass filter before sampling; once aliasing has happened, it cannot be undone.</p>'),
        ]),
        dict(baslik='The mel scale and MFCC', govde=[
            'A spectrogram gives one number per bin in each frame, which for a 512-point DFT means 257 numbers (bins 0 to 256; '
            'the rest mirror them). Most of them are not '
            'needed to tell speech sounds apart, and neighboring bins are strongly correlated. On top of that, our ears do '
            'not perceive frequency linearly: the step from 1000 to 2000 Hz sounds much larger to us than the step from '
            '7000 to 8000 Hz. The <em>mel scale</em> models this perception.',
            ('tanim', 'Mel scale', '<span class="m">mel(f) = 2595 · log<sub>10</sub>(1 + f / 700)</span>, with '
             '<span class="m">f</span> in Hz. In this form, 1000 Hz comes out at about 1000 mel. (Versions with other '
             'constants also exist.)'),
            'MFCCs (mel-frequency cepstral coefficients) are computed in four steps; the cepstrum is what you get by applying a '
            'second transform to the logarithm of a spectrum. (1) Compute the power spectrum of the frame, the squared DFT '
            'magnitudes; (2) pass it through triangular filters spaced evenly on the mel scale and add up the energy in each '
            'filter; (3) take the logarithm of these energies, since our perception of loudness is also logarithmic; and '
            '(4) apply the cosine transform (DCT) to the logarithms and keep the first 12–13 coefficients. The DCT removes '
            'the correlation between neighboring filters.',
            ('ornek', 'Mel values and three triangular filters', '<p>We want to place three triangular filters over '
             '0–4000 Hz, so we start by finding the end points on the mel scale.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Hz → mel.</strong> <span class="m">mel(1000) ≈ 1000</span>, <span class="m">mel(2000) ≈ 1521</span>, '
             '<span class="m">mel(4000) ≈ 2146</span>. The 1000–2000 Hz interval spans 521 mel, while the 7000–8000 Hz '
             'interval spans only 138 mel: high frequencies are compressed.</li>'
             '<li><strong>Equal division on the mel axis.</strong> The range from 0 to 2146 mel is divided into four equal '
             'parts: <span class="m">0, 536.5, 1073.0, 1609.5, 2146.1</span> mel.</li>'
             '<li><strong>Back to Hz.</strong> Using <span class="m">f = 700 · (10<sup>mel/2595</sup> − 1)</span>, these five '
             'points become <span class="m">0, 427, 1114, 2220, 4000 Hz</span>. The filters lie between them, centered at '
             '427, 1114 and 2220 Hz, and they grow wider as frequency rises.</li>'
             '<li><strong>One tone, two filters.</strong> A pure 1000 Hz tone falls on the downward slope of filter 1 and '
             'the upward slope of filter 2. Its weight in filter 2 is <span class="m">(1000 − 427) / (1114 − 427) ≈ 0.834</span> '
             'and in filter 1 <span class="m">(1114 − 1000) / (1114 − 427) ≈ 0.166</span>; filter 3 starts at 1114 Hz, so '
             'its weight is 0. The weights add up to 1.</li></ol>'),
            ('ornek', 'Logarithm and cosine transform', '<p>Suppose the three filter energies in a frame are '
             '<span class="m">E = 100, 10, 1</span> (illustrative values).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Logarithm.</strong> <span class="m">log<sub>10</sub> E = 2, 1, 0</span>.</li>'
             '<li><strong>DCT.</strong> <span class="m">c<sub>k</sub> = Σ<sub>j</sub> log E<sub>j</sub> · '
             'cos(π k (j + 0.5) / 3)</span>, <span class="m">j = 0, 1, 2</span>.</li>'
             '<li><span class="m">c<sub>0</sub> = 2 + 1 + 0 = 3</span> (overall loudness).</li>'
             '<li><span class="m">c<sub>1</sub> = 2 · cos(π/6) + 1 · cos(π/2) + 0 = 2 · 0.866 ≈ 1.73</span> '
             '(how far the energy leans toward low frequencies).</li>'
             '<li><span class="m">c<sub>2</sub> = 2 · cos(π/3) + 1 · cos(π) + 0 · cos(5π/3) = 1 − 1 = 0</span>.</li></ol>'
             '<p>The shape of the spectrum is now captured in three numbers, <span class="m">c = (3, 1.73, 0)</span>. Real '
             'MFCCs use 20–40 filters and keep the first 13 coefficients.</p>'),
            ('hata', '<p>Assuming MFCC is the best feature for every task. MFCC deliberately throws away pitch information '
             'in order to focus on distinguishing speech sounds, so recognizing musical notes or emotions calls for additional '
             'features. Deep acoustic models often take the log-mel spectrogram directly and skip the DCT step '
             'altogether.</p>'),
        ]),
        dict(baslik='Acoustic model, language model and word error rate', govde=[
            'Given a sequence of acoustic features <span class="m">X</span>, we want the most likely word sequence '
            '<span class="m">W</span>. By Bayes\' rule, <span class="m">P(W | X) ∝ P(X | W) · P(W)</span> (∝ means "is proportional to"; '
            '<span class="m">P(X)</span> is the same for every candidate and is left out). Here '
            '<span class="m">P(X | W)</span> comes from the acoustic model and <span class="m">P(W)</span> from the '
            'language model. In practice the log probabilities are added, with a weight <span class="m">λ</span> on the '
            'language model: '
            '<span class="m">score(W) = log P(X | W) + λ · log P(W)</span>. Trying every possible sentence is out of the '
            'question; the Viterbi algorithm and beam search find the best candidates cheaply. The first computes shared partial '
            'results only once (dynamic programming), and the second keeps only the few highest-scoring candidates at each step.',
            ('ornek', 'Two candidate sentences', '<p>The same audio yields two candidates: "recognize speech" and the '
             'similar-sounding "wreck a nice beach". The acoustic model rates the second as slightly more likely, while the '
             'language model rates the first as much more likely. The log<sub>10</sub> values (illustrative) are:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Candidate</th><th>log P(X | W)</th>'
             '<th>log P(W)</th><th>Score, λ = 0</th><th>Score, λ = 1</th></tr></thead><tbody>'
             '<tr><td>recognize speech</td><td>−42</td><td>−5</td><td>−42</td><td>−47</td></tr>'
             '<tr><td>wreck a nice beach</td><td>−41</td><td>−9</td><td>−41</td><td>−50</td></tr>'
             '</tbody></table></div>'
             '<p>Using the acoustic model alone (<span class="m">λ = 0</span>), −41 &gt; −42 and the second sentence wins. '
             'Bringing in the language model (<span class="m">λ = 1</span>), −47 &gt; −50 and the first sentence wins. '
             'At <span class="m">λ = 2</span> the scores are −52 and −59, and the gap grows. The language model is what '
             'separates similar-sounding sentences.</p>'),
            ('h3', 'Word error rate'),
            'A system is evaluated by comparing the text it produces with a correct transcript written by hand (the '
            'reference). The minimum number of edits that turns one sequence into the other is counted, split into three '
            'kinds of error: substitutions (S), deletions (D) and insertions (I).',
            ('tanim', 'Word error rate (WER)', '<span class="m">WER = (S + D + I) / N</span>, where '
             '<span class="m">N</span> is the number of words in the reference. Insertions mean that WER can exceed 1.'),
            ('ornek', 'A five-word sentence', '<p>Reference: <em>tomorrow the weather is nice</em> '
             '(<span class="m">N = 5</span>). System output: <em>tomorrow weather was nice please</em>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Alignment.</strong> tomorrow matches tomorrow, <em>the</em> is deleted, weather matches weather, '
             '<em>is</em> is replaced by <em>was</em>, nice matches nice, and an extra <em>please</em> appears at the '
             'end.</li>'
             '<li><strong>Counting.</strong> <span class="m">S = 1, D = 1, I = 1</span>; the minimum edit distance '
             '(Levenshtein distance) confirms the total of 3.</li>'
             '<li><strong>Rate.</strong> <span class="m">WER = 3 / 5 = 0.6</span>, or 60%.</li></ol>'
             '<p>Most of the words are in place, yet <em>was</em> and <em>please</em> change the meaning. Because it also counts '
             'extra words, WER is a stricter measure than word accuracy.</p>'),
            ('hata', '<p>Reading WER as a percentage of correct words. A WER of 60% does not simply mean that 40% of the '
             'words are right, and WER can even exceed 1. If the reference has five words and the system outputs eight, '
             'none of them correct, the minimum number of edits is 5 substitutions plus 3 insertions, 8 in all, so '
             'WER = 8/5 = 160%. In agglutinative languages such as Turkish, a single wrong suffix makes the whole word '
             'wrong, so WER comes out higher than in English; for this reason some studies also report the character '
             'error rate.</p>'),
        ]),
    ],
    ozet=[
        'Sampling turns sound into a sequence of numbers; frequencies above half the sampling rate cannot be represented '
        '(the Nyquist limit).',
        'The signal is cut into 25 ms frames with a 10 ms shift. The DFT of each frame gives a spectrum, and together the '
        'spectra form the spectrogram (at 16 kHz, 1 second gives 98 frames).',
        'MFCC passes the power spectrum through triangular filters on the mel scale, takes the logarithm and applies the '
        'DCT, mirroring how the ear perceives frequency and loudness.',
        'Recognition searches for the most likely sentence by combining acoustic and language model scores: '
        '<span class="m">log P(X | W) + λ log P(W)</span>.',
        'Success is measured by the word error rate, <span class="m">(S + D + I) / N</span>, which can exceed 1 and is not '
        'simply one minus accuracy.',
    ],
    sorular=[
        ('A telephone line is sampled at 8 kHz. What is the highest frequency the sequence can represent? At what '
         'frequency does a 5 kHz tone appear in the recording?',
         'The highest frequency is 8000 / 2 = 4000 Hz. Since 5 kHz lies above this limit, it is aliased and appears at '
         '8000 − 5000 = 3000 Hz (<span class="m">cos(2π · 5000 n / 8000) = cos(2π · 3000 n / 8000)</span>).'),
        ('A recording lasts 2 seconds at 16 kHz, with 25 ms frames and a 10 ms shift. How many frames does it give?',
         'There are 32000 samples, a frame is 400 samples and the shift is 160. <span class="m">⌊(32000 − 400) / 160⌋ + 1 = '
         '⌊197.5⌋ + 1 = 198</span> frames.'),
        ('A 512-point DFT is used at 16 kHz. What is the bin spacing in Hz, and which bin does a 1000 Hz tone fall into?',
         'The spacing is 16000 / 512 = 31.25 Hz. Since 1000 / 31.25 = 32, the tone falls into bin 32 (counting from 0).'),
        ('The sequence <span class="m">x = 0, 1, 0, −1</span> completes one period in 4 samples, and the sampling rate is '
         '8000 Hz. What is the frequency of the signal?',
         'One period spans 4 samples, so the frequency is 8000 / 4 = 2000 Hz. (The 4-point DFT gives magnitudes '
         '0, 2, 0, 2, with the energy in bin <span class="m">k = 1</span>, and <span class="m">1 · 8000 / 4 = 2000 Hz</span> '
         'agrees.)'),
        ('Reference: <em>please open the door</em>. System: <em>open the doors</em>. What are S, D, I and the WER?',
         'Alignment: <em>please</em> is deleted (D = 1), <em>door</em> is replaced by <em>doors</em> (S = 1), and there '
         'are no insertions (I = 0). N = 4, so WER = (1 + 1 + 0) / 4 = 0.5.'),
        ('For the same audio, candidate A has an acoustic score of −30 and a language model score of −4, and candidate B '
         'has −28 and −8 (log values). Which wins at λ = 1? At what λ do they tie? What does this say about the role of '
         'the language model?',
         'At λ = 1: A = −30 − 4 = −34 and B = −28 − 8 = −36, so A wins. They tie when −30 − 4λ = −28 − 8λ, that is, '
         '4λ = 2 and λ = 0.5. B wins for λ &lt; 0.5 and A for λ &gt; 0.5. B is slightly better acoustically but much less '
         'plausible as language, and as the language model\'s weight grows, candidates like it drop out.'),
    ],
    ileri=[
        'D. Jurafsky and J. H. Martin, <em>Speech and Language Processing</em>: the standard textbook on speech '
        'recognition, acoustic and language models and WER.',
        'L. R. Rabiner and B.-H. Juang, <em>Fundamentals of Speech Recognition</em> (1993): a detailed treatment of '
        'sampling, feature extraction, hidden Markov models and decoding.',
        'X. Huang, A. Acero and H.-W. Hon, <em>Spoken Language Processing</em> (2001): covers speech production, '
        'perception, recognition and synthesis in a single book.',
    ],
)
