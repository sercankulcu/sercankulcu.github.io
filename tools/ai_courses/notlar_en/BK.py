# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 34 lecture note: the question, history and core concepts of '
             'Information Theory; entropy and KL divergence, Huffman coding and the compression limit, channel '
             'capacity; worked examples, overlaps and differences with neighboring courses.'),
    lead=('In the game of twenty questions we can find a number within twenty steps if every question splits the '
          'remaining candidates in half; if the questions do not split them, the same job takes far longer. '
          'Learning a message reduces uncertainty, and that reduction can be counted. Information theory measures '
          'this with probability: the more unexpected an event, the more information it carries. This note '
          'introduces the course and shows its three core ideas, entropy, the compression limit and channel '
          'capacity, with small examples you can compute by hand.'),
    ciktilar=[
        ('Measuring information', 'Compute the information of an event and the entropy of a source in bits; say when '
                                  'entropy is largest and smallest.'),
        ('Comparing distributions', 'Compute KL divergence and cross-entropy for two distributions and show that '
                                    'the divergence is not symmetric.'),
        ('Compression', 'Build a Huffman code for a source, compare its average length with the entropy and explain '
                        'why compression has a lower bound.'),
        ('Channels', 'Compute the capacity of a binary symmetric channel and the error probability of a repetition code.'),
        ('Place of the course', 'Name the measures that connect information theory to probability, signal processing, '
                                'machine learning and generative models, and where it differs from them.'),
    ],
    giris=[
        'The question of how much information a message carries seems at first to be about meaning, yet the '
        'engineer\'s job is to carry the message correctly and economically, not to interpret it. Shannon\'s '
        'big step was to separate information from meaning and tie it to probability. In a desert town where rain '
        'is rare, the message "it is raining" carries more information than the same message in a town where it rains '
        'every day, because it is less expected. Two questions follow: how far can the messages of a source be '
        'shortened, and how fast can they be sent reliably over a noisy line?',
        'Both answers are <em>limits</em>, and the course shows how the limits are derived and how practice '
        'approaches them. Data cannot be compressed losslessly below its entropy; at rates below the channel '
        'capacity the error probability can be made as small as we like. These two results are the theoretical '
        'frame for compression programs and for the error-correcting codes in mobile networks.',
        ('h3', 'What is a bit?'),
        'A bit is the information in learning which of two equally likely outcomes occurred. A fair coin toss '
        'carries 1 bit, a fair die roll <span class="m">log<sub>2</sub> 6 ≈ 2.585</span> bits. In general an event '
        'of probability <span class="m">p</span> carries <span class="m">log<sub>2</sub>(1/p)</span> bits. If the '
        'logarithm base is <span class="m">e</span> instead of 2 the unit is the "nat"; machine learning software '
        'usually uses natural logarithms, the theory is the same.',
    ],
    cekirdek=[
        dict(baslik='Entropy, cross-entropy and KL divergence', govde=[
            'If a source produces symbols with given probabilities, the average information per symbol is called '
            '<em>entropy</em>. The information of each symbol is <span class="m">log<sub>2</sub>(1/p)</span> bits, '
            'so entropy is the probability-weighted average of these values.',
            ('tanim', 'Entropy', '<span class="m">H(p) = −Σ p<sub>i</sub> log<sub>2</sub> p<sub>i</sub></span> bits. '
             'It is largest when all symbols are equally likely (<span class="m">log<sub>2</sub> n</span>) and zero '
             'when the outcome is certain.'),
            ('ornek', 'Entropy of two sources', '<p>The first source produces four symbols with probabilities '
             '<span class="m">p = (1/2, 1/4, 1/8, 1/8)</span>. The second is a loaded coin: heads has probability '
             '0.9, tails 0.1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Information of each symbol.</strong> In the first source the symbols carry 1, 2, 3 and 3 '
             'bits (<span class="m">log<sub>2</sub> 2, log<sub>2</sub> 4, log<sub>2</sub> 8</span>).</li>'
             '<li><strong>Average.</strong> <span class="m">H = 0.5·1 + 0.25·2 + 0.125·3 + 0.125·3 = 1.75</span> '
             'bits. With four equally likely symbols it would be 2 bits.</li>'
             '<li><strong>Loaded coin.</strong> Heads carries <span class="m">log<sub>2</sub>(1/0.9) ≈ 0.152</span> '
             'bits, tails <span class="m">log<sub>2</sub> 10 ≈ 3.322</span> bits.</li>'
             '<li><strong>Average.</strong> <span class="m">H = 0.9·0.152 + 0.1·3.322 ≈ 0.469</span> bits, far '
             'below the 1 bit of a fair coin.</li></ol>'
             '<p>When the outcome is close to what we expect, there is little surprise: in a world where heads '
             'usually comes up, each toss carries less than half a bit.</p>'),
            ('h3', 'Comparing two distributions'),
            'If the true distribution is <span class="m">p</span> but we write the messages with a code built for a '
            'distribution <span class="m">q</span>, we pay on average the <em>cross-entropy</em> '
            '<span class="m">H(p, q) = −Σ p<sub>i</sub> log<sub>2</sub> q<sub>i</sub></span> bits per symbol. The '
            'extra amount we pay is the <em>KL divergence</em>: '
            '<span class="m">D(p‖q) = H(p, q) − H(p) = Σ p<sub>i</sub> log<sub>2</sub>(p<sub>i</sub>/q<sub>i</sub>)</span>. '
            'It is never negative and is zero only when <span class="m">p = q</span>.',
            ('ornek', 'KL divergence is not symmetric', '<p>Let the true coin be fair, '
             '<span class="m">p = (0.5, 0.5)</span>, and the wrong model <span class="m">q = (0.9, 0.1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Cross-entropy.</strong> <span class="m">H(p, q) = −0.5 log<sub>2</sub> 0.9 − 0.5 '
             'log<sub>2</sub> 0.1 ≈ 0.5·0.152 + 0.5·3.322 ≈ 1.737</span> bits.</li>'
             '<li><strong>Divergence.</strong> <span class="m">D(p‖q) = 1.737 − 1 ≈ 0.737</span> bits: with the '
             'wrong model we pay 0.737 bits extra per symbol.</li>'
             '<li><strong>Reverse direction.</strong> <span class="m">D(q‖p) = 0.9 log<sub>2</sub>(0.9/0.5) + 0.1 '
             'log<sub>2</sub>(0.1/0.5) ≈ 0.9·0.848 − 0.1·2.322 ≈ 0.531</span> bits.</li></ol>'
             '<p>The two directions differ, so KL divergence is not a distance. In classification the true '
             'distribution is a vector with a single 1, and the cross-entropy reduces to '
             '<span class="m">−log p</span> of the probability given to the correct class: this is the '
             '"cross-entropy loss" of machine learning.</p>'),
            ('hata', '<p>Confusing entropy with how "meaningful" a message is. Entropy depends only on the probability '
             'distribution: a text of random characters has higher entropy than a meaningful text and therefore '
             'compresses less.</p>'),
        ]),
        dict(baslik='Source coding: Huffman codes and the compression limit', govde=[
            'When symbols are coded as binary strings, giving frequent symbols short codes and rare ones long codes '
            'lowers the average length. A code in which no codeword is the beginning of another is a <em>prefix '
            'code</em>; it can be decoded without separators. The codeword lengths '
            '<span class="m">l<sub>i</sub></span> of a prefix code satisfy <span class="m">Σ 2<sup>−l<sub>i</sub></sup> ≤ 1</span> '
            '(the Kraft inequality), and the average length cannot fall below the entropy.',
            ('tanim', 'Source coding theorem', 'Any prefix code that losslessly encodes a source has average length '
             '<span class="m">L ≥ H</span> bits per symbol; the best prefix code satisfies '
             '<span class="m">H ≤ L &lt; H + 1</span>.'),
            'The Huffman algorithm builds this best prefix code greedily: merge the two smallest probabilities, put '
            'the sum back in the list and repeat until one node remains. The merges draw a tree; the branches on the '
            'path from the root to a symbol give its codeword.',
            ('ornek', 'A Huffman code for four symbols', '<p>Symbols A, B, C, D with probabilities '
             '<span class="m">0.4, 0.3, 0.2, 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Merge.</strong> The two smallest are 0.2 and 0.1: sum 0.3. The list is now 0.4, 0.3, 0.3.</li>'
             '<li><strong>Merge again.</strong> The two 0.3 merge into 0.6. The list is 0.4, 0.6.</li>'
             '<li><strong>Final merge.</strong> 0.4 and 0.6 join at the root.</li>'
             '<li><strong>Lengths.</strong> A sits right under the root, length 1 (code 0); B has length 2 (10); C and '
             'D length 3 (110, 111). Kraft sum <span class="m">1/2 + 1/4 + 1/8 + 1/8 = 1</span>.</li>'
             '<li><strong>Average length.</strong> <span class="m">L = 0.4·1 + 0.3·2 + 0.2·3 + 0.1·3 = 1.9</span> '
             'bits. The entropy is <span class="m">H ≈ 1.846</span> bits; a fixed-length code would need 2 bits.</li></ol>'
             '<p>The Huffman code comes within 0.054 bits of the entropy, but cannot go below it.</p>'),
            'A Huffman code spends at least 1 bit per symbol, so for sources with very small entropy the waste is '
            'relatively large. The remedy is to code symbols in groups; arithmetic coding takes this idea to its '
            'limit.',
            ('ornek', 'The gain from grouping', '<p>A two-symbol source has probabilities 0.9 and 0.1; the entropy is '
             '0.469 bits. Coding symbol by symbol, Huffman gives 1 bit. Now group the symbols in pairs.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Pair probabilities.</strong> AA: 0.81; AB: 0.09; BA: 0.09; BB: 0.01.</li>'
             '<li><strong>Huffman.</strong> 0.01 and 0.09 merge (0.10); then 0.09 with 0.10 (0.19); finally '
             '0.81 with 0.19. Lengths 1, 2, 3, 3.</li>'
             '<li><strong>Average.</strong> <span class="m">0.81·1 + 0.09·2 + 0.09·3 + 0.01·3 = 1.29</span> bits '
             'per pair, that is <span class="m">0.645</span> bits per symbol.</li></ol>'
             '<p>We went from 1 bit down to 0.645; with triples or longer groups the value approaches 0.469.</p>'),
        ]),
        dict(baslik='The noisy channel and channel capacity', govde=[
            'Compression throws away the redundancy of the source; in transmission, by contrast, redundancy is added '
            'on purpose to guard against errors. The simplest noisy channel is the <em>binary symmetric channel</em> '
            '(BSC): each transmitted bit is flipped, independently, with probability <span class="m">p</span>. The '
            'receiver does not know which bit was corrupted, only how many are corrupted on average.',
            ('tanim', 'Channel capacity', 'The highest number of bits per channel use that can be sent reliably: '
             '<span class="m">C = max I(X; Y)</span>, where <span class="m">I(X; Y) = H(Y) − H(Y | X)</span> is the '
             'mutual information the input carries about the output. For the BSC, <span class="m">C = 1 − H(p)</span>.'),
            'The channel coding theorem makes a two-sided promise: for a code family of rate <span class="m">R &lt; C</span> '
            'the error probability can be made as small as we like by lengthening the block; for '
            '<span class="m">R &gt; C</span> no code can do it. The theorem does not tell us how, it only draws the '
            'limit; Hamming, LDPC, turbo and polar codes are efforts to approach it.',
            ('ornek', 'BSC capacity and a repetition code', '<p>The channel flips each bit with probability '
             '<span class="m">p = 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Capacity.</strong> <span class="m">H(0.1) ≈ 0.469</span>, so '
             '<span class="m">C = 1 − 0.469 ≈ 0.531</span> bits per use. Even though the channel corrupts 10% of '
             'the bits, this is the most information that can be sent reliably.</li>'
             '<li><strong>Repetition code.</strong> Send every bit three times (rate 1/3) and decode by majority. '
             'The decision is wrong only if at least two of the three bits are corrupted.</li>'
             '<li><strong>Error probability.</strong> <span class="m">3p<sup>2</sup>(1 − p) + p<sup>3</sup> = '
             '3·0.01·0.9 + 0.001 = 0.028</span>. The error fell from 10% to 2.8%.</li>'
             '<li><strong>Five repetitions.</strong> Wrong if at least three of five are corrupted: '
             '<span class="m">10p<sup>3</sup>(1 − p)<sup>2</sup> + 5p<sup>4</sup>(1 − p) + p<sup>5</sup> '
             '= 0.0081 + 0.00045 + 0.00001 ≈ 0.0086</span>; rate 1/5.</li></ol>'
             '<p>The repetition code lowers the error but also the rate: as the error goes to zero, so does the rate. '
             'Shannon\'s proof says the error can be driven to zero while the rate stays fixed below 0.531; clever '
             'codes such as Hamming codes open the way.</p>'),
            ('hata', '<p>Believing that "if the rate is below capacity, there are no errors". The theorem says the '
             'error probability can be made as small as we like as the block length grows; short blocks still err '
             'and encoding and decoding delay grows. If the rate is above capacity the error probability cannot be '
             'driven toward zero.</p>'),
        ]),
    ],
    ozet=[
        'An event of probability p carries log<sub>2</sub>(1/p) bits; entropy is the average of this information and is '
        'largest when the distribution is uniform.',
        'Cross-entropy is the cost of coding with the wrong distribution; KL divergence is the excess, it is not '
        'symmetric, and it underlies the classification loss.',
        'The average length of a lossless prefix code cannot fall below the entropy; the Huffman code is the best '
        'prefix code and is within 1 bit of the entropy, and grouping closes the gap further.',
        'The capacity of a binary symmetric channel is 1 − H(p) bits; with codes of rate below capacity the error can '
        'be made as small as we like.',
        'Information theory becomes the common language of probability, compression and machine learning losses; it '
        'draws the limits, and other courses develop the methods.',
    ],
    sorular=[
        ('What is the entropy of a fair six-sided die in bits? What is the entropy of a loaded die with probabilities '
         '<span class="m">(1/2, 1/4, 1/8, 1/16, 1/32, 1/32)</span>?',
         'Fair die: <span class="m">log<sub>2</sub> 6 ≈ 2.585</span> bits. Loaded die: '
         '<span class="m">0.5·1 + 0.25·2 + 0.125·3 + 0.0625·4 + 2·(0.03125·5) = 0.5 + 0.5 + 0.375 + 0.25 + 0.3125 '
         '= 1.9375</span> bits; loading lowers the entropy.'),
        ('Two binary variables have joint distribution <span class="m">p(0,0) = p(1,1) = 0.4</span>, '
         '<span class="m">p(0,1) = p(1,0) = 0.1</span>. What is the mutual information <span class="m">I(X; Y)</span>?',
         'Both marginals are (0.5, 0.5), so <span class="m">H(X) = H(Y) = 1</span>. The joint entropy is '
         '<span class="m">H(X, Y) = −2·0.4 log<sub>2</sub> 0.4 − 2·0.1 log<sub>2</sub> 0.1 ≈ 1.0575 + 0.6644 = 1.722</span>. '
         '<span class="m">I = 1 + 1 − 1.722 ≈ 0.278</span> bits (the same as the capacity of a BSC with error '
         'probability 0.2).'),
        ('Build the Huffman code for four symbols with probabilities <span class="m">0.5, 0.25, 0.125, 0.125</span> '
         'and compare the average length with the entropy.',
         '0.125 and 0.125 merge (0.25); then 0.25 with 0.25 (0.5); finally 0.5 with 0.5. Lengths 1, 2, 3, 3. '
         '<span class="m">L = 0.5 + 0.5 + 0.375 + 0.375 = 1.75</span> bits; the entropy is also 1.75. Because the '
         'probabilities are negative powers of 2, Huffman reaches the entropy exactly.'),
        ('A BSC flips a bit with probability 0.2. What is its capacity? Can the error probability be driven to zero '
         'at a rate of 0.4 bits per use?',
         '<span class="m">H(0.2) ≈ 0.722</span>; <span class="m">C = 1 − 0.722 ≈ 0.278</span> bits per use. A rate '
         'of 0.4 exceeds the capacity, so no; it is possible only at rates below 0.278.'),
        ('A classifier gives probability 0.7 to the correct class and 0.2 and 0.1 to the other two. The true class '
         'is the first. What is the cross-entropy loss in bits and in nats? What would it be if the correct class got 0.1?',
         'The true distribution is (1, 0, 0), so the loss is <span class="m">−log(0.7)</span>: '
         '<span class="m">log<sub>2</sub>(1/0.7) ≈ 0.515</span> bits, <span class="m">ln(1/0.7) ≈ 0.357</span> nats. '
         'With 0.1 it would be <span class="m">log<sub>2</sub> 10 ≈ 3.322</span> bits: being confidently wrong is costly.'),
        ('A friend claims to have written a program that compresses every 1000-bit file to at most 999 bits. Is this '
         'possible?',
         'No. There are <span class="m">2<sup>1000</sup></span> different 1000-bit files, but strings of 999 bits or '
         'fewer number at most <span class="m">2<sup>1000</sup> − 1</span>. By the pigeonhole principle two files '
         'map to the same output and lossless decoding becomes impossible. The source coding theorem says the same '
         'thing in terms of probability.'),
    ],
    ileri=[
        'T. M. Cover and J. A. Thomas, <em>Elements of Information Theory</em> (2nd ed., 2006): the standard textbook, '
        'with proofs of every topic in this note from entropy to channel capacity.',
        'D. J. C. MacKay, <em>Information Theory, Inference, and Learning Algorithms</em> (2003): information theory '
        'together with machine learning and inference, with intuitive examples and exercises.',
        'C. E. Shannon, "A Mathematical Theory of Communication" (1948): the paper that founded the field, where '
        'entropy and channel capacity were first defined.',
    ],
)
