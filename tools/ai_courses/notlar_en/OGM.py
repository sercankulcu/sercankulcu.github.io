# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 12 lecture notes: the question, history and core concepts of Probabilistic '
             'Graphical Models; Bayesian networks and factorization, conditional independence and d-separation, the hidden '
             'Markov model; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A physician is weighing the chance of cancer in a patient who coughs. If the patient smokes the chance goes up; '
          'if the cough has another explanation it goes down. In reasoning like this, dozens of uncertain variables depend '
          'on one another, and keeping their joint probability in a single table is impossible. Probabilistic graphical '
          'models split that table into small pieces with a graph and update the probabilities consistently as evidence '
          'arrives. These notes introduce the course and work through its three core ideas with small examples you can '
          'compute by hand.'),
    ciktilar=[
        ('Factorization', 'Compute the joint probability of an assignment from the conditional probability tables of a '
                          'Bayesian network, and count how many numbers the network saves over the full table.'),
        ('Inference', 'Compute the posterior probability of a variable given observed evidence by hand, using Bayes\' rule '
                      'and summation.'),
        ('Independence', 'Read conditional independence off a graph in chains, forks and colliders; show explaining away '
                         'with numbers.'),
        ('Sequence models', 'Use the forward algorithm to find the probability of an observation sequence in a hidden '
                            'Markov model, and Viterbi to find the most likely state sequence.'),
        ('Place of the course', 'State what separates probabilistic graphical models from probability and statistics, '
                                'machine learning, generative models and expert systems.'),
    ],
    giris=[
        'The joint distribution of three binary (true/false) variables takes eight probabilities; that of <span class="m">n</span> '
        'variables takes <span class="m">2<sup>n</sup></span>. Twenty variables already mean over a million numbers, and '
        'thirty mean over a billion. Nor could such numbers be estimated reliably from data. The course teaches the way '
        'around this wall: most variables do not affect one another <em>directly</em>, so the distribution can be written '
        'as a product of small factors that hold only the direct relations.',
        'The question of the course has two parts. The first is <em>modeling</em>: how do we put our knowledge into a graph '
        'and a small probability table for each node? The second is <em>inference</em>: when some variables are observed, '
        'what are the probabilities of the unobserved ones? Machine learning usually asks a one-directional question, '
        '"given the input, predict the output". Here, once the model is built, any variable can be queried: we can infer '
        'the disease from the symptom and the symptom from the disease.',
        ('h3', 'Three basic representations'),
        'A <strong>Bayesian network</strong> is a directed acyclic graph; every node has a probability table conditioned on '
        'its parents, and an arrow is often read as "influences". A <strong>Markov network</strong> is undirected; it '
        'measures the agreement between neighboring variables with potential functions and suits relations with no '
        'direction, such as pixels. A <strong>hidden Markov model</strong> consists of an unobserved chain of states moving '
        'through time and an observation emitted by each state; it is the basis of speech recognition and sequence labeling. '
        'The three core sections below take these representations in turn; the details of inference and learning (EM) come '
        'later in the course.',
    ],
    cekirdek=[
        dict(baslik='Factorization and Bayesian networks', govde=[
            'The chain rule of probability turns every joint distribution into a product of conditional probabilities: '
            '<span class="m">P(A, B, C) = P(A) · P(B | A) · P(C | A, B)</span>. This is always true and saves nothing by '
            'itself. The saving comes from knowing that some of the conditions are unnecessary. A Bayesian network states '
            'this knowledge with arrows: every variable is conditioned only on its <strong>parents</strong>.',
            ('tanim', 'Factorization in a Bayesian network', '<span class="m">P(X<sub>1</sub>, …, X<sub>n</sub>) = '
             'Π P(X<sub>i</sub> | Parents(X<sub>i</sub>))</span>. The conditional probability table (CPT) of a node holds a '
             'probability distribution for every combination of its parents\' values; each row sums to 1.'),
            ('ornek', 'Smoking, cancer and cough', '<p>A chain-shaped network: Smoking (S) → Cancer (C) → Cough (K), all '
             'binary. CPT values (the values are illustrative): <span class="m">P(S) = 0.3</span>; '
             '<span class="m">P(C | S) = 0.10</span>, <span class="m">P(C | ¬S) = 0.02</span>; '
             '<span class="m">P(K | C) = 0.8</span>, <span class="m">P(K | ¬C) = 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Joint probability.</strong> Someone who smokes, has cancer and coughs: '
             '<span class="m">P(S, C, K) = 0.3 · 0.10 · 0.8 = 0.024</span>.</li>'
             '<li><strong>Table saving.</strong> The full joint table needs <span class="m">2<sup>3</sup> − 1 = 7</span> '
             'independent numbers; the network needs only <span class="m">1 + 2 + 2 = 5</span>. For a chain of 20 variables '
             'the gap is <span class="m">2<sup>20</sup> − 1 = 1,048,575</span> numbers against '
             '<span class="m">1 + 2 · 19 = 39</span>.</li>'
             '<li><strong>Probability of cancer.</strong> <span class="m">P(C) = 0.3 · 0.10 + 0.7 · 0.02 = 0.044</span>.</li>'
             '<li><strong>Probability of cough.</strong> <span class="m">P(K) = 0.044 · 0.8 + 0.956 · 0.1 = 0.0352 + 0.0956 '
             '= 0.1308</span>.</li>'
             '<li><strong>Evidence: the patient coughs.</strong> By Bayes\' rule '
             '<span class="m">P(C | K) = P(C) · P(K | C) / P(K) = 0.0352 / 0.1308 ≈ 0.269</span>.</li>'
             '<li><strong>One more piece of evidence: the patient smokes.</strong> Once cancer is known, cough is independent '
             'of smoking, so <span class="m">P(C | S, K) = 0.10 · 0.8 / (0.10 · 0.8 + 0.90 · 0.1) = 0.08 / 0.17 ≈ 0.471</span>.</li>'
             '</ol>'
             '<p>Observing the cough raised the probability of cancer from 0.044 to 0.269, and learning about the smoking '
             'raised it to 0.471. This computation is called <em>inference</em>: using the network\'s factors to find a '
             'probability conditioned on evidence.</p>'),
            'What we did here is sum the joint distribution over the unobserved variables (marginalization). With four or '
            'five variables we can do it by brute force. With thirty variables the sum has over a billion terms; methods '
            'such as <em>variable elimination</em> push the sums inside the factors and get the same result with far less '
            'work. Exact inference on general graphs is still NP-hard, which is why sampling and variational methods appear '
            'in the middle of the course.',
            ('hata', '<p>Filling in a CPT whose rows do not sum to 1. In the example, once we write '
             '<span class="m">P(C | S) = 0.10</span>, <span class="m">P(¬C | S) = 0.90</span> is fixed automatically; writing '
             'the two as independent pieces of information makes the table inconsistent. Also, every combination of parent '
             'values needs its own row: a node with two binary parents has 4 rows in its table.</p>'),
        ]),
        dict(baslik='Conditional independence and d-separation', govde=[
            'The real power of the graph is that it lets us <em>read off</em> independences. <strong>X and Y are independent '
            'given Z</strong> means that if Z is known, learning Y tells us nothing new about X. In a Bayesian network we '
            'determine this without any arithmetic, by looking at the paths, with the <strong>d-separation</strong> rule. '
            'A path between two nodes is built from three patterns:',
            ('tablo', ['Structure', 'Graph', 'Z unknown', 'Z known'],
             [['Chain', 'X → Z → Y', 'path open, X and Y dependent', 'path blocked, X and Y independent'],
              ['Fork', 'X ← Z → Y', 'path open, X and Y dependent', 'path blocked, X and Y independent'],
              ['Collider', 'X → Z ← Y', 'path blocked, X and Y independent',
               'path opens (if Z or one of its descendants is known), X and Y dependent']]),
            'In the chain of the previous section, once Cancer is known, Smoking and Cough are independent: when the cancer '
            'status is settled, the path from smoking to cough is blocked. The surprising one is the collider: two causes '
            'know nothing about each other until their common effect is observed, but once the effect is observed they '
            'become linked.',
            ('ornek', 'Rain, sprinkler and wet grass', '<p>A collider network: Rain (R) → Wet grass (W) ← Sprinkler (S). '
             'CPT values (the values are illustrative): <span class="m">P(R) = 0.2</span>, <span class="m">P(S) = 0.1</span>; '
             '<span class="m">P(W | R, S) = 0.99</span>, <span class="m">P(W | R, ¬S) = 0.90</span>, '
             '<span class="m">P(W | ¬R, S) = 0.80</span>, <span class="m">P(W | ¬R, ¬S) = 0.05</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Without evidence.</strong> R and S are independent: <span class="m">P(R | S) = P(R) = 0.2</span>.</li>'
             '<li><strong>Four joint probabilities (W true).</strong> '
             '<span class="m">P(R, S, W) = 0.2 · 0.1 · 0.99 = 0.0198</span>; '
             '<span class="m">P(R, ¬S, W) = 0.2 · 0.9 · 0.90 = 0.162</span>; '
             '<span class="m">P(¬R, S, W) = 0.8 · 0.1 · 0.80 = 0.064</span>; '
             '<span class="m">P(¬R, ¬S, W) = 0.8 · 0.9 · 0.05 = 0.036</span>. '
             'Their sum is <span class="m">P(W) = 0.2818</span>.</li>'
             '<li><strong>The grass is wet.</strong> <span class="m">P(R | W) = (0.0198 + 0.162) / 0.2818 ≈ 0.645</span>. '
             'The probability of rain rose from 0.2 to 0.645.</li>'
             '<li><strong>We also learn that the sprinkler is on.</strong> '
             '<span class="m">P(R | W, S) = 0.0198 / (0.0198 + 0.064) = 0.0198 / 0.0838 ≈ 0.236</span>. The probability of rain '
             'fell from 0.645 to 0.236; the sprinkler explains the wet grass.</li>'
             '<li><strong>Proof of dependence.</strong> With W known, '
             '<span class="m">P(R, S | W) = 0.0198 / 0.2818 ≈ 0.070</span>, but '
             '<span class="m">P(R | W) · P(S | W) ≈ 0.645 · 0.297 ≈ 0.192</span>. They are not equal, so R and S are no '
             'longer independent.</li></ol>'
             '<p>This effect is called <em>explaining away</em>: when one of two causes of the same effect is confirmed, the '
             'other becomes less likely.</p>'),
            'The practical value is large. An inference algorithm can read from the graph which variables are irrelevant to '
            'a query and drop them from the computation. For the modeler, independence is an assumption: leaving two nodes '
            'unconnected says "not directly dependent", and if that is wrong the model gives faulty results.',
            ('hata', '<p>Believing that "unconnected variables are always independent", or that "independent variables can '
             'never become dependent". In the example, R and S are independent with no evidence and become dependent once W '
             'is observed. Independence changes with what is observed; this is why one should say "independent given Z" '
             'rather than just "independent".</p>'),
        ]),
        dict(baslik='The hidden Markov model: forward algorithm and Viterbi', govde=[
            'In many problems the process we care about is not observed directly; only signals coming from it are. In speech '
            'recognition the spoken word is hidden and the sound is observed; the weather is hidden and whether people '
            'outside carry umbrellas is observed. The <strong>hidden Markov model</strong> (HMM) rests on two assumptions: '
            'the hidden state chain is Markov, meaning the next state depends only on the current one, and each observation '
            'is generated only from the hidden state at that moment.',
            ('tanim', 'The three parts of an HMM', '<p>The <strong>initial</strong> distribution <span class="m">π</span> (of '
             'the first state), the <strong>transition</strong> probabilities <span class="m">A<sub>ij</sub> = P(state j | '
             'previous state i)</span> and the <strong>emission</strong> probabilities '
             '<span class="m">B<sub>j</sub>(o) = P(observation o | state j)</span>. The probability of a sequence of states '
             'and observations is the product of these factors.</p>'),
            ('ornek', 'Guessing the weather from umbrellas', '<p>Two hidden states: Rainy (R), Sunny (S). '
             'Observation: a person carries an umbrella (U) or does not (¬U). The values are illustrative. '
             '<span class="m">π = (0.5, 0.5)</span>; transitions: <span class="m">P(R→R) = 0.7</span>, '
             '<span class="m">P(R→S) = 0.3</span>, <span class="m">P(S→R) = 0.4</span>, '
             '<span class="m">P(S→S) = 0.6</span>; emissions: <span class="m">P(U | R) = 0.9</span>, '
             '<span class="m">P(U | S) = 0.2</span>. The sequence observed over three days: U, U, ¬U '
             '(umbrella, umbrella, no umbrella).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Forward algorithm, day 1.</strong> <span class="m">α<sub>1</sub>(R) = 0.5 · 0.9 = 0.45</span>; '
             '<span class="m">α<sub>1</sub>(S) = 0.5 · 0.2 = 0.10</span>.</li>'
             '<li><strong>Day 2.</strong> <span class="m">α<sub>2</sub>(j) = [Σ<sub>i</sub> α<sub>1</sub>(i) A<sub>ij</sub>] '
             '· B<sub>j</sub>(U)</span>. '
             '<span class="m">α<sub>2</sub>(R) = (0.45 · 0.7 + 0.10 · 0.4) · 0.9 = 0.355 · 0.9 = 0.3195</span>; '
             '<span class="m">α<sub>2</sub>(S) = (0.45 · 0.3 + 0.10 · 0.6) · 0.2 = 0.195 · 0.2 = 0.039</span>.</li>'
             '<li><strong>Day 3 (no umbrella).</strong> '
             '<span class="m">α<sub>3</sub>(R) = (0.3195 · 0.7 + 0.039 · 0.4) · 0.1 = 0.23925 · 0.1 = 0.023925</span>; '
             '<span class="m">α<sub>3</sub>(S) = (0.3195 · 0.3 + 0.039 · 0.6) · 0.8 = 0.11925 · 0.8 = 0.0954</span>.</li>'
             '<li><strong>Probability of the sequence.</strong> <span class="m">P(U, U, ¬U) = 0.023925 + 0.0954 = 0.119325</span>. '
             'Posterior of the last day: <span class="m">P(S | observations) = 0.0954 / 0.119325 ≈ 0.80</span>.</li>'
             '<li><strong>Viterbi.</strong> Take the maximum instead of the sum. '
             '<span class="m">δ<sub>1</sub> = (0.45, 0.10)</span>. '
             '<span class="m">δ<sub>2</sub>(R) = max(0.45 · 0.7, 0.10 · 0.4) · 0.9 = 0.315 · 0.9 = 0.2835</span> (previous R); '
             '<span class="m">δ<sub>2</sub>(S) = max(0.45 · 0.3, 0.10 · 0.6) · 0.2 = 0.135 · 0.2 = 0.027</span> '
             '(previous R). <span class="m">δ<sub>3</sub>(R) = max(0.2835 · 0.7, 0.027 · 0.4) · 0.1 = 0.019845</span>; '
             '<span class="m">δ<sub>3</sub>(S) = max(0.2835 · 0.3, 0.027 · 0.6) · 0.8 = 0.08505 · 0.8 = 0.06804</span> '
             '(previous R).</li>'
             '<li><strong>Backtracking.</strong> The largest value is <span class="m">δ<sub>3</sub>(S) = 0.06804</span>; the '
             'back-pointers give R, R. The most likely sequence is <strong>Rainy, Rainy, Sunny</strong>. Check: '
             '<span class="m">0.5 · 0.9 · 0.7 · 0.9 · 0.3 · 0.8 = 0.06804</span>.</li></ol>'
             '<p>With three days and two states there are <span class="m">2<sup>3</sup> = 8</span> possible state '
             'sequences, easy to list one by one. With 100 days there would be <span class="m">2<sup>100</sup></span>. The '
             'forward algorithm and Viterbi do only <span class="m">N<sup>2</sup></span> work per day, so they finish in '
             '<span class="m">T · N<sup>2</sup></span> operations: dynamic programming makes the computation tractable.</p>'),
            'The forward algorithm gives the probability of the observation sequence and is used to choose between models '
            '(which word\'s HMM makes this sound more likely?). Viterbi finds the most likely hidden sequence (which word '
            'sequence was spoken?). When the parameters are unknown, the EM algorithm known as Baum-Welch estimates them from '
            'observation sequences. Conditional random fields (CRFs), the discriminative counterpart of the HMM, use a '
            'similar structure for sequence labeling.',
            ('hata', '<p>Taking the Viterbi path to be the sequence of the individually most likely state at each step. '
             'Computing each day\'s posterior separately and choosing the largest may not give the sequence that is most '
             'likely as a whole, because transitions also count toward the consistency of the path. This is why Viterbi '
             'carries the maximum instead of the sum and builds the path backwards with pointers.</p>'),
        ]),
    ],
    ozet=[
        'Probabilistic graphical models split a joint distribution into small factors with a graph; in a Bayesian network '
        'every node is conditioned only on its parents, and far fewer numbers than <span class="m">2<sup>n</sup> − 1</span> '
        'are usually needed for <span class="m">n</span> binary variables.',
        'Inference means finding the conditional probability of unobserved variables once evidence is observed, by summing '
        'the joint distribution and applying Bayes\' rule; exact inference on general graphs is NP-hard.',
        'Independence is read off the graph: in chains and forks the middle node blocks the path when it is known, while in '
        'a collider knowing it opens the path and gives rise to explaining away.',
        'A Bayesian network is directed and a Markov network undirected; Markov networks represent relations without a '
        'direction, such as neighboring pixels, with potential functions.',
        'In a hidden Markov model the forward algorithm gives the probability of the observation sequence and Viterbi the '
        'most likely hidden sequence, both in <span class="m">T · N<sup>2</sup></span> operations.',
    ],
    sorular=[
        ('In the network A → C ← B, C → D all variables are binary. How many independent numbers does the full joint table '
         'need, and how many do the network\'s CPTs need?',
         'The full table needs <span class="m">2<sup>4</sup> − 1 = 15</span> numbers. In the network, A needs 1, B needs 1, '
         'C needs 1 per parent combination, that is 4, and D needs 2: <span class="m">1 + 1 + 4 + 2 = 8</span>.'),
        ('In the smoking-cancer-cough chain (<span class="m">P(S) = 0.3</span>, <span class="m">P(C | S) = 0.10</span>, '
         '<span class="m">P(C | ¬S) = 0.02</span>, <span class="m">P(K | C) = 0.8</span>, '
         '<span class="m">P(K | ¬C) = 0.1</span>), what is the joint probability of someone who does not smoke, does not '
         'have cancer and coughs?',
         '<span class="m">P(¬S, ¬C, K) = P(¬S) · P(¬C | ¬S) · P(K | ¬C) = 0.7 · 0.98 · 0.1 = 0.0686</span>.'),
        ('In the same chain we know the patient coughs. What is the probability of smoking, <span class="m">P(S | K)</span>? '
         'Hint: find <span class="m">P(K | S)</span> first.',
         '<span class="m">P(K | S) = 0.10 · 0.8 + 0.90 · 0.1 = 0.17</span>. '
         '<span class="m">P(S, K) = 0.3 · 0.17 = 0.051</span>, <span class="m">P(K) = 0.1308</span>; '
         '<span class="m">P(S | K) = 0.051 / 0.1308 ≈ 0.39</span>. The cough raises the probability of smoking from 0.3 to '
         '0.39.'),
        ('In the rain-sprinkler network the grass is wet. What is the probability that neither rain nor the sprinkler is the '
         'reason, <span class="m">P(¬R, ¬S | W)</span>? What does this number show?',
         '<span class="m">P(¬R, ¬S, W) = 0.8 · 0.9 · 0.05 = 0.036</span> and <span class="m">P(W) = 0.2818</span>; the '
         'ratio is <span class="m">0.036 / 0.2818 ≈ 0.13</span>. About 87% of the wetness is explained by rain or the '
         'sprinkler; the rest is the 0.05 leak that the model leaves for "other causes".'),
        ('In the same HMM (<span class="m">π = (0.5, 0.5)</span>, transitions and emissions as in the example) find the '
         'probability of the two-day sequence U, ¬U (umbrella, then no umbrella) with the forward algorithm.',
         '<span class="m">α<sub>1</sub> = (0.45, 0.10)</span>. '
         '<span class="m">α<sub>2</sub>(R) = (0.45 · 0.7 + 0.10 · 0.4) · 0.1 = 0.355 · 0.1 = 0.0355</span>; '
         '<span class="m">α<sub>2</sub>(S) = (0.45 · 0.3 + 0.10 · 0.6) · 0.8 = 0.195 · 0.8 = 0.156</span>. '
         'The total is <span class="m">0.0355 + 0.156 = 0.1915</span>.'),
        ('To model the label agreement of neighboring pixels in an image, is a Bayesian network or a Markov network more '
         'suitable? Why?',
         'A Markov network. The relation between neighboring pixels has no natural direction (saying "A influences B" feels '
         'artificial); an undirected graph with potential functions that measure agreement describes it more truthfully. '
         'The MRF used in image segmentation is of this kind.'),
    ],
    ileri=[
        'D. Koller and N. Friedman, <em>Probabilistic Graphical Models: Principles and Techniques</em> (2009): the '
        'comprehensive textbook of the field; covers Bayesian networks, d-separation, inference and learning in detail.',
        'J. Pearl, <em>Probabilistic Reasoning in Intelligent Systems</em> (1988): the classic that brought Bayesian networks '
        'into AI; the original account of belief propagation.',
        'L. R. Rabiner, "A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition" '
        '(<em>Proceedings of the IEEE</em>, 1989): a step-by-step tutorial on the forward algorithm, Viterbi and Baum-Welch.',
    ],
)
