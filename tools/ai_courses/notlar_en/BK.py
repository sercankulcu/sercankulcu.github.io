# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 34 lecture notes, Information Theory: entropy and KL divergence, Huffman coding and the compression limit, channel capacity, with worked examples.',
    lead=('In the game of twenty questions you can pin down a number from 1 to 1,000,000 within twenty steps, provided each question cuts '
          'the remaining candidates in half; with questions that do not, the same job takes far longer. Receiving a '
          'message reduces our uncertainty, and that reduction can be measured. Information theory measures it with '
          'probability: the more unexpected an event, the more information it carries. This note introduces the course '
          'and presents its three core ideas (entropy, the limit of compression and channel capacity) through examples '
          'small enough to compute by hand.'),
    ciktilar=[
        ('Measuring information', 'Compute the information of an event and the entropy of a source in bits, and say '
                                  'when entropy is at its largest and smallest.'),
        ('Comparing distributions', 'Compute the KL divergence and cross-entropy of two distributions, and show that '
                                    'the divergence is not symmetric.'),
        ('Compression', 'Build a Huffman code for a source, compare its average length with the entropy, and explain '
                        'why compression has a lower bound.'),
        ('Channels', 'Compute the capacity of a binary symmetric channel and the error probability of a repetition code.'),
        ('Where the course fits', 'Name the measures that link information theory to probability, signal processing, '
                                'machine learning and generative models, and explain where it differs from them.'),
    ],
    giris=[
        'At first sight, asking how much information a message carries sounds like a question about meaning. Yet the '
        'engineer\'s job is to deliver the message accurately and economically, not to interpret it. Shannon\'s great '
        'step was to separate information from meaning and tie it to probability instead. In a desert town where rain '
        'is rare, the message "it is raining" carries more information than it does in a town where it rains every '
        'day, simply because it is less expected. This raises two questions: how short can a source\'s messages be '
        'made, and how fast can they be sent reliably over a noisy line?',
        'Both answers are <em>limits</em>, and the course shows how these limits are derived and how practical systems '
        'get close to them. Data cannot be losslessly compressed below its entropy, and at any rate below the channel '
        'capacity the probability of error can be made as small as we like. Together these two results form the '
        'theoretical foundation for compression software and for the error-correcting codes used in mobile networks.',
        ('h3', 'What is a bit?'),
        'One bit is the information gained by learning which of two equally likely outcomes occurred. A fair coin toss '
        'carries 1 bit, and a roll of a fair die carries <span class="m">log<sub>2</sub> 6 ≈ 2.585</span> bits. In '
        'general, an event of probability <span class="m">p</span> carries <span class="m">log<sub>2</sub>(1/p)</span> '
        'bits. With logarithms to base <span class="m">e</span> instead of 2, the unit becomes the "nat". Machine '
        'learning software usually works with natural logarithms, but the theory is the same.',
    ],
    cekirdek=[
        dict(baslik='Entropy, cross-entropy and KL divergence', govde=[
            'Whatever produces messages is called a <em>source</em>, and the units it emits, such as letters, bits or pixels, '
            'are its <em>symbols</em>. When a source emits symbols with known probabilities, the average information per symbol is called its '
            '<em>entropy</em>. Each symbol carries <span class="m">log<sub>2</sub>(1/p)</span> bits, so the entropy is '
            'the average of these values, weighted by probability.',
            ('tanim', 'Entropy', '<span class="m">H(p) = −Σ p<sub>i</sub> log<sub>2</sub> p<sub>i</sub></span> bits. '
             'It reaches its maximum, <span class="m">log<sub>2</sub> n</span>, when all symbols are equally likely, and '
             'it is zero when the outcome is certain.'),
            ('ornek', 'Entropy of two sources', '<p>The first source emits four symbols with probabilities '
             '<span class="m">p = (1/2, 1/4, 1/8, 1/8)</span>. The second is a loaded coin that lands heads with '
             'probability 0.9 and tails with probability 0.1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Information per symbol.</strong> The symbols of the first source carry 1, 2, 3 and 3 bits '
             '(<span class="m">log<sub>2</sub> 2, log<sub>2</sub> 4, log<sub>2</sub> 8</span>).</li>'
             '<li><strong>Average.</strong> <span class="m">H = 0.5·1 + 0.25·2 + 0.125·3 + 0.125·3 = 1.75</span> '
             'bits. Four equally likely symbols would give 2 bits.</li>'
             '<li><strong>Loaded coin.</strong> Heads carries <span class="m">log<sub>2</sub>(1/0.9) ≈ 0.152</span> '
             'bits and tails <span class="m">log<sub>2</sub> 10 ≈ 3.322</span> bits.</li>'
             '<li><strong>Average.</strong> <span class="m">H = 0.9·0.152 + 0.1·3.322 ≈ 0.469</span> bits, well '
             'below the 1 bit of a fair coin.</li></ol>'
             '<p>When outcomes are close to what we expect, there is little surprise: in a world where the coin almost '
             'always lands heads, each toss carries less than half a bit.</p>'),
            ('h3', 'Comparing two distributions'),
            'Suppose the true distribution is <span class="m">p</span>, but we encode messages with a code designed for '
            'a distribution <span class="m">q</span>. Then we pay, on average, the <em>cross-entropy</em> '
            '<span class="m">H(p, q) = −Σ p<sub>i</sub> log<sub>2</sub> q<sub>i</sub></span> bits per symbol. The extra '
            'cost is the <em>KL divergence</em>, '
            '<span class="m">D(p‖q) = H(p, q) − H(p) = Σ p<sub>i</sub> log<sub>2</sub>(p<sub>i</sub>/q<sub>i</sub>)</span>, '
            'which is also written KL(p‖q). It is never negative and equals zero only when <span class="m">p = q</span>.',
            ('ornek', 'KL divergence is not symmetric', '<p>Suppose the true coin is fair, '
             '<span class="m">p = (0.5, 0.5)</span>, while our mistaken model is <span class="m">q = (0.9, 0.1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Cross-entropy.</strong> <span class="m">H(p, q) = −0.5 log<sub>2</sub> 0.9 − 0.5 '
             'log<sub>2</sub> 0.1 ≈ 0.5·0.152 + 0.5·3.322 ≈ 1.737</span> bits.</li>'
             '<li><strong>Divergence.</strong> <span class="m">D(p‖q) = 1.737 − 1 ≈ 0.737</span> bits, so the wrong '
             'model costs us an extra 0.737 bits per symbol.</li>'
             '<li><strong>Reverse direction.</strong> <span class="m">D(q‖p) = 0.9 log<sub>2</sub>(0.9/0.5) + 0.1 '
             'log<sub>2</sub>(0.1/0.5) ≈ 0.9·0.848 − 0.1·2.322 ≈ 0.531</span> bits.</li></ol>'
             '<p>The two directions give different values, so KL divergence is not a distance. In classification the '
             'true distribution is a vector with a single 1, and the cross-entropy reduces to '
             '<span class="m">−log q</span>, where <span class="m">q</span> is the probability the model gives to the correct '
             'class. This is the familiar '
             '"cross-entropy loss" of machine learning.</p>'),
            ('hata', '<p>Confusing entropy with how "meaningful" a message is. Entropy depends only on the probability '
             'distribution: a string of random characters has higher entropy than meaningful text, and so it '
             'compresses less well.</p>'),
        ]),
        dict(baslik='Source coding: Huffman codes and the compression limit', govde=[
            'When symbols are encoded as binary strings, giving short codewords to frequent symbols and long ones to '
            'rare symbols reduces the average length. A code in which no codeword is the beginning of another is called '
            'a <em>prefix code</em>, and it can be decoded without separators. The codeword lengths '
            '<span class="m">l<sub>i</sub></span> of a prefix code satisfy <span class="m">Σ 2<sup>−l<sub>i</sub></sup> ≤ 1</span> '
            '(the Kraft inequality), and its average length can never fall below the entropy.',
            ('tanim', 'Source coding theorem', 'Every prefix code that encodes a source losslessly has an average length '
             'of <span class="m">L ≥ H</span> bits per symbol, and the best prefix code achieves '
             '<span class="m">H ≤ L &lt; H + 1</span>.'),
            'The Huffman algorithm builds this optimal prefix code greedily: merge the two smallest probabilities, put '
            'their sum back into the list, and repeat until a single node is left. The merges form a tree, and the '
            'branches along the path from the root to a symbol spell out its codeword.',
            ('ornek', 'A Huffman code for four symbols', '<p>Take symbols A, B, C and D with probabilities '
             '<span class="m">0.4, 0.3, 0.2, 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Merge.</strong> The two smallest, 0.2 and 0.1, combine into 0.3, leaving the list 0.4, 0.3, 0.3.</li>'
             '<li><strong>Merge again.</strong> The two values of 0.3 combine into 0.6, leaving 0.4, 0.6.</li>'
             '<li><strong>Final merge.</strong> 0.4 and 0.6 join at the root.</li>'
             '<li><strong>Lengths.</strong> A hangs directly below the root, so it has length 1 (code 0); B has length 2 '
             '(10), and C and D have length 3 (110, 111). The Kraft sum is '
             '<span class="m">1/2 + 1/4 + 1/8 + 1/8 = 1</span>.</li>'
             '<li><strong>Average length.</strong> <span class="m">L = 0.4·1 + 0.3·2 + 0.2·3 + 0.1·3 = 1.9</span> '
             'bits, against an entropy of <span class="m">H ≈ 1.846</span> bits; a fixed-length code would need 2 '
             'bits.</li></ol>'
             '<p>The Huffman code comes within 0.054 bits of the entropy, but it cannot go below it.</p>'),
            'Because a Huffman code spends at least 1 bit on every symbol, it wastes a relatively large amount on sources '
            'with very low entropy. The cure is to encode symbols in groups, and arithmetic coding, which writes the whole '
            'message as a single number, carries this idea to its limit.',
            ('ornek', 'The gain from grouping', '<p>A two-symbol source has probabilities 0.9 and 0.1, and its entropy is '
             '0.469 bits. Coding one symbol at a time, Huffman needs 1 bit. Now group the symbols in pairs.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Pair probabilities.</strong> AA: 0.81; AB: 0.09; BA: 0.09; BB: 0.01.</li>'
             '<li><strong>Huffman.</strong> First 0.01 and 0.09 merge (0.10), then 0.09 and 0.10 (0.19), and finally '
             '0.81 and 0.19. The lengths are 1, 2, 3, 3.</li>'
             '<li><strong>Average.</strong> <span class="m">0.81·1 + 0.09·2 + 0.09·3 + 0.01·3 = 1.29</span> bits '
             'per pair, or <span class="m">0.645</span> bits per symbol.</li></ol>'
             '<p>We have gone from 1 bit down to 0.645, and with triples or longer groups the figure approaches 0.469.</p>'),
        ]),
        dict(baslik='The noisy channel and channel capacity', govde=[
            'Compression strips out the redundancy of a source (the part that is predictable or repeated); transmission does the opposite, adding redundancy on '
            'purpose to protect against errors. The simplest noisy channel is the <em>binary symmetric channel</em> '
            '(BSC), which flips each transmitted bit independently with probability <span class="m">p</span>. The '
            'receiver does not know which bits were corrupted, only how many are corrupted on average.',
            ('tanim', 'Channel capacity', 'The largest number of bits per channel use that can be sent reliably, '
             '<span class="m">C = max I(X; Y)</span>, where <span class="m">I(X; Y) = H(Y) − H(Y | X)</span> is the '
             'mutual information between input and output, and the maximum is taken over all probability distributions of the '
             'input. <span class="m">H(Y | X)</span> is the average uncertainty left in <span class="m">Y</span> once '
             '<span class="m">X</span> is known. In terms of the joint entropy, '
             '<span class="m">I(X; Y) = H(X) + H(Y) − H(X, Y)</span>. For the BSC, <span class="m">C = 1 − H(p)</span>, '
             'where <span class="m">H(p)</span> is the entropy of a coin that lands heads with probability '
             '<span class="m">p</span>.'),
            'The <em>rate</em> <span class="m">R</span> of a code is the number of message bits it carries per bit sent: a code '
            'that sends every message bit three times has rate 1/3. The channel coding theorem makes a promise in two parts. For codes of rate <span class="m">R &lt; C</span>, '
            'the error probability can be made as small as we like by making the blocks longer; for '
            '<span class="m">R &gt; C</span>, no code can achieve this. The theorem does not say how to build such codes; '
            'it only marks the limit. Hamming, LDPC (low-density parity-check), turbo and polar codes are all attempts to '
            'approach it.',
            ('ornek', 'BSC capacity and a repetition code', '<p>Suppose the channel flips each bit with probability '
             '<span class="m">p = 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Capacity.</strong> <span class="m">H(0.1) ≈ 0.469</span>, so '
             '<span class="m">C = 1 − 0.469 ≈ 0.531</span> bits per use. Although the channel corrupts 10% of the bits, '
             'this is how much information it can carry reliably.</li>'
             '<li><strong>Repetition code.</strong> Send each bit three times (rate 1/3) and decode by majority vote. '
             'The decision is wrong only when at least two of the three copies are corrupted.</li>'
             '<li><strong>Error probability.</strong> <span class="m">3p<sup>2</sup>(1 − p) + p<sup>3</sup> = '
             '3·0.01·0.9 + 0.001 = 0.028</span>, so the error rate drops from 10% to 2.8%.</li>'
             '<li><strong>Five repetitions.</strong> The decision is wrong when at least three of the five copies are '
             'corrupted: <span class="m">10p<sup>3</sup>(1 − p)<sup>2</sup> + 5p<sup>4</sup>(1 − p) + p<sup>5</sup> '
             '= 0.0081 + 0.00045 + 0.00001 ≈ 0.0086</span>, at rate 1/5.</li></ol>'
             '<p>Repetition lowers the error, but it lowers the rate as well: as the error approaches zero, so does the '
             'rate. Shannon\'s proof shows that the error can be driven to zero while the rate stays fixed at any value '
             'below 0.531, and LDPC and polar codes with long blocks come close to doing so.</p>'),
            ('hata', '<p>Believing that "below capacity there are no errors". What the theorem says is that the error '
             'probability can be made arbitrarily small as the block length grows; short blocks still make errors, and '
             'the encoding and decoding delay increases. Above capacity, the error probability cannot be pushed toward '
             'zero at all.</p>'),
        ]),
    ],
    ozet=[
        'An event of probability p carries log<sub>2</sub>(1/p) bits. Entropy is the average of this information, and '
        'it is largest when the distribution is uniform.',
        'Cross-entropy is the cost of coding with the wrong distribution, and KL divergence is the excess cost; the '
        'divergence is not symmetric, and it underlies the classification loss.',
        'No lossless prefix code can have an average length below the entropy. The Huffman code is the best prefix code '
        'and comes within 1 bit of the entropy, and grouping symbols narrows the gap further.',
        'A binary symmetric channel has a capacity of 1 − H(p) bits, and with codes whose rate is below capacity the '
        'error can be made as small as we like.',
        'Information theory provides a common language for probability, compression and machine learning losses: it '
        'sets the limits, while other courses develop the methods.',
    ],
    sorular=[
        ('What is the entropy of a fair six-sided die in bits? What is the entropy of a loaded die with probabilities '
         '<span class="m">(1/2, 1/4, 1/8, 1/16, 1/32, 1/32)</span>?',
         'Fair die: <span class="m">log<sub>2</sub> 6 ≈ 2.585</span> bits. Loaded die: '
         '<span class="m">0.5·1 + 0.25·2 + 0.125·3 + 0.0625·4 + 2·(0.03125·5) = 0.5 + 0.5 + 0.375 + 0.25 + 0.3125 '
         '= 1.9375</span> bits. Loading the die lowers its entropy.'),
        ('Two binary variables have the joint distribution <span class="m">p(0,0) = p(1,1) = 0.4</span>, '
         '<span class="m">p(0,1) = p(1,0) = 0.1</span>. What is their mutual information <span class="m">I(X; Y)</span>?',
         'The distributions of <span class="m">X</span> and <span class="m">Y</span> on their own (the marginals) are both '
         '(0.5, 0.5), so <span class="m">H(X) = H(Y) = 1</span>. The joint entropy is '
         '<span class="m">H(X, Y) = −2·0.4 log<sub>2</sub> 0.4 − 2·0.1 log<sub>2</sub> 0.1 ≈ 1.0575 + 0.6644 = 1.722</span>, '
         'so <span class="m">I = 1 + 1 − 1.722 ≈ 0.278</span> bits, which equals the capacity of a BSC with error '
         'probability 0.2.'),
        ('Build a Huffman code for four symbols with probabilities <span class="m">0.5, 0.25, 0.125, 0.125</span> '
         'and compare its average length with the entropy.',
         'First 0.125 and 0.125 merge (0.25), then 0.25 and 0.25 (0.5), and finally 0.5 and 0.5. The lengths are 1, 2, '
         '3, 3, and <span class="m">L = 0.5 + 0.5 + 0.375 + 0.375 = 1.75</span> bits, and the entropy is also '
         '1.75. Because the probabilities are negative powers of 2, Huffman reaches the entropy exactly.'),
        ('A BSC flips each bit with probability 0.2. What is its capacity? Can the error probability be driven to zero '
         'at a rate of 0.4 bits per use?',
         '<span class="m">H(0.2) ≈ 0.722</span>, so <span class="m">C = 1 − 0.722 ≈ 0.278</span> bits per use. A rate '
         'of 0.4 exceeds the capacity, so the answer is no; that is possible only at rates below 0.278.'),
        ('A classifier assigns probability 0.7 to the correct class and 0.2 and 0.1 to the other two, and the true class '
         'is the first. What is the cross-entropy loss in bits and in nats? What would it be if the correct class '
         'received only 0.1?',
         'The true distribution is (1, 0, 0), so the loss is <span class="m">−log(0.7)</span>: '
         '<span class="m">log<sub>2</sub>(1/0.7) ≈ 0.515</span> bits, or <span class="m">ln(1/0.7) ≈ 0.357</span> nats. '
         'With 0.1 it would be <span class="m">log<sub>2</sub> 10 ≈ 3.322</span> bits; being confidently wrong is '
         'expensive.'),
        ('A friend claims to have written a program that compresses every 1000-bit file to at most 999 bits. Is that '
         'possible?',
         'No. There are <span class="m">2<sup>1000</sup></span> different 1000-bit files, but at most '
         '<span class="m">2<sup>1000</sup> − 1</span> strings of 999 bits or fewer. By the pigeonhole principle, two '
         'files must map to the same output, which makes lossless decoding impossible. The source coding theorem says '
         'the same thing in the language of probability.'),
    ],
    ileri=[
        'T. M. Cover and J. A. Thomas, <em>Elements of Information Theory</em> (2nd ed., 2006): the standard textbook, '
        'with proofs of everything in this note, from entropy to channel capacity.',
        'D. J. C. MacKay, <em>Information Theory, Inference, and Learning Algorithms</em> (2003): presents information '
        'theory alongside machine learning and inference, with intuitive examples and exercises.',
        'C. E. Shannon, "A Mathematical Theory of Communication" (1948): the paper that founded the field and first '
        'defined entropy and channel capacity.',
    ],
)
