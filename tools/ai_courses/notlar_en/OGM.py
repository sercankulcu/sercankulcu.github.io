# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 12 lecture notes, Probabilistic Graphical Models: Bayesian networks and factorization, conditional independence and d-separation, the hidden Markov model.',
    lead=('A physician is weighing the chance that a coughing patient has cancer. If the patient smokes, the chance goes '
          'up; if something else explains the cough, it goes down. Reasoning of this kind involves dozens of uncertain, '
          'interdependent variables, and storing their joint probability in a single table is out of the question. '
          'Probabilistic graphical models use a graph to break that table into small pieces, and they update the '
          'probabilities consistently as evidence comes in. These notes introduce the course and work through its three '
          'core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Factorization', 'Compute the joint probability of an assignment from the conditional probability tables of a '
                          'Bayesian network, and count how many numbers the network saves compared with the full table.'),
        ('Inference', 'Compute by hand the posterior probability of a variable given observed evidence, using Bayes\' rule '
                      'and summation.'),
        ('Independence', 'Read conditional independence off the graph for chains, forks and colliders, and demonstrate '
                         'explaining away with numbers.'),
        ('Sequence models', 'Use the forward algorithm to find the probability of an observation sequence in a hidden '
                            'Markov model, and the Viterbi algorithm to find the most likely state sequence.'),
        ('Where the course fits', 'Explain how probabilistic graphical models differ from probability and statistics, '
                                'machine learning, generative models and expert systems.'),
    ],
    giris=[
        'The joint distribution of three binary (true/false) variables requires eight probabilities, and that of '
        '<span class="m">n</span> variables requires <span class="m">2<sup>n</sup></span>. Twenty variables already mean '
        'more than a million numbers, and thirty mean more than a billion, far too many to estimate reliably from data. '
        'The course shows how to get past this barrier. Most variables do not influence one another <em>directly</em>, so '
        'the distribution can be written as a product of small factors, each covering only the direct relationships.',
        'The course asks a two-part question. The first part is <em>modeling</em>: how do we express what we know as a '
        'graph, with a small probability table at each node? The second is <em>inference</em>: once some variables have '
        'been observed, what are the probabilities of the others? Machine learning usually asks a question that runs in '
        'one direction, "given the input, predict the output". Here, once the model is built, any variable can be '
        'queried, so we can reason from symptom to disease just as easily as from disease to symptom.',
        ('h3', 'Three basic representations'),
        'A <strong>Bayesian network</strong> is a directed acyclic graph in which every node has a probability table '
        'conditioned on its parents; an arrow is often read as "influences". A <strong>Markov network</strong> is '
        'undirected: it measures how well neighboring variables agree using potential functions, which makes it suitable '
        'for relationships with no natural direction, such as those between pixels. A <strong>hidden Markov model</strong> '
        'consists of an unobserved chain of states evolving over time, with each state emitting an observation; it '
        'underlies speech recognition and sequence labeling. The first two core sections below deal with Bayesian networks '
        'and the third with the hidden Markov model; Markov networks and the details of inference and learning come later '
        'in the course.',
    ],
    cekirdek=[
        dict(baslik='Factorization and Bayesian networks', govde=[
            'The chain rule of probability turns any joint distribution into a product of conditional probabilities: '
            '<span class="m">P(A, B, C) = P(A) · P(B | A) · P(C | A, B)</span>. This always holds, but on its own it saves '
            'nothing. The saving comes from knowing that some of the conditioning variables are unnecessary, and a Bayesian '
            'network records that knowledge with arrows: each variable is conditioned only on its <strong>parents</strong>.',
            ('tanim', 'Factorization in a Bayesian network', '<span class="m">P(X<sub>1</sub>, …, X<sub>n</sub>) = '
             'Π P(X<sub>i</sub> | Parents(X<sub>i</sub>))</span>, where <span class="m">Π</span> denotes a product. A node\'s conditional probability table (CPT) holds a '
             'probability distribution for each combination of its parents\' values, so every row sums to 1.'),
            ('ornek', 'Smoking, cancer and cough', '<p>Consider a chain-shaped network Smoking (S) → Cancer (C) → Cough (K), '
             'with all variables binary (<span class="m">¬S</span> means "not S") and the following CPT values (chosen for '
             'illustration): <span class="m">P(S) = 0.3</span>; '
             '<span class="m">P(C | S) = 0.10</span>, <span class="m">P(C | ¬S) = 0.02</span>; '
             '<span class="m">P(K | C) = 0.8</span>, <span class="m">P(K | ¬C) = 0.1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Joint probability.</strong> For someone who smokes, has cancer and coughs, '
             '<span class="m">P(S, C, K) = 0.3 · 0.10 · 0.8 = 0.024</span>.</li>'
             '<li><strong>Savings over the full table.</strong> The full joint table needs <span class="m">2<sup>3</sup> − 1 = 7</span> '
             'independent numbers (the last one follows because they sum to 1), while the network needs only <span class="m">1 + 2 + 2 = 5</span>. For a chain of 20 '
             'variables the comparison is <span class="m">2<sup>20</sup> − 1 = 1,048,575</span> numbers against '
             '<span class="m">1 + 2 · 19 = 39</span>.</li>'
             '<li><strong>Probability of cancer.</strong> <span class="m">P(C) = 0.3 · 0.10 + 0.7 · 0.02 = 0.044</span>.</li>'
             '<li><strong>Probability of a cough.</strong> <span class="m">P(K) = 0.044 · 0.8 + 0.956 · 0.1 = 0.0352 + 0.0956 '
             '= 0.1308</span>.</li>'
             '<li><strong>Evidence: the patient coughs.</strong> By Bayes\' rule, '
             '<span class="m">P(C | K) = P(C) · P(K | C) / P(K) = 0.0352 / 0.1308 ≈ 0.269</span>.</li>'
             '<li><strong>Further evidence: the patient smokes.</strong> Given cancer, a cough is independent of smoking, '
             'so <span class="m">P(C | S, K) = 0.10 · 0.8 / (0.10 · 0.8 + 0.90 · 0.1) = 0.08 / 0.17 ≈ 0.471</span>.</li>'
             '</ol>'
             '<p>Observing the cough raised the probability of cancer from 0.044 to 0.269, and learning that the patient '
             'smokes raised it further to 0.471. This kind of computation, using the network\'s factors to find a '
             'probability conditioned on evidence, is called <em>inference</em>.</p>'),
            'What we did above was to sum the joint distribution over the unobserved variables (marginalization). With four '
            'or five variables this can be done by brute force, but with thirty the sum has more than a billion terms. '
            'Methods such as <em>variable elimination</em> push the sums inside the factors and reach the same result with '
            'far less work. Even so, exact inference on general graphs is NP-hard, meaning that no method is known that '
            'is fast in every case, which is why approximate methods based on sampling and variational techniques come up '
            'midway through the course.',
            ('hata', '<p>Filling in a CPT whose rows do not sum to 1. In the example, writing '
             '<span class="m">P(C | S) = 0.10</span> automatically fixes <span class="m">P(¬C | S) = 0.90</span>; treating '
             'them as two independent pieces of information makes the table inconsistent. In addition, every combination of '
             'parent values needs its own row, so a node with two binary parents has 4 rows in its table.</p>'),
        ]),
        dict(baslik='Conditional independence and d-separation', govde=[
            'The real strength of the graph is that we can <em>read</em> independences directly from it. <strong>X and Y are '
            'independent given Z</strong> means that once Z is known, learning Y tells us nothing new about X. In a Bayesian '
            'network we can decide this without any arithmetic, simply by examining paths with the '
            '<strong>d-separation</strong> rule. Every path between two nodes is made up of three patterns:',
            ('tablo', ['Structure', 'Graph', 'Z unknown', 'Z known'],
             [['Chain', 'X → Z → Y', 'path open, X and Y dependent', 'path blocked, X and Y independent'],
              ['Fork', 'X ← Z → Y', 'path open, X and Y dependent', 'path blocked, X and Y independent'],
              ['Collider', 'X → Z ← Y', 'path blocked, X and Y independent',
               'path opens (if Z or one of its descendants is known), X and Y dependent']]),
            'A path is blocked as soon as one node along it blocks it. If every path between two nodes is blocked, the two '
            'nodes are d-separated, that is, independent.',
            'In the chain from the previous section, Smoking and Cough become independent once Cancer is known: with the '
            'cancer status settled, the only path from smoking to cough is blocked. The collider is the surprising case. Two '
            'causes tell us nothing about each other until their common effect is observed, but as soon as it is, they '
            'become linked.',
            ('ornek', 'Rain, sprinkler and wet grass', '<p>Consider the collider network Rain (R) → Wet grass (W) ← Sprinkler (S), '
             'with these CPT values (chosen for illustration): <span class="m">P(R) = 0.2</span>, <span class="m">P(S) = 0.1</span>; '
             '<span class="m">P(W | R, S) = 0.99</span>, <span class="m">P(W | R, ¬S) = 0.90</span>, '
             '<span class="m">P(W | ¬R, S) = 0.80</span>, <span class="m">P(W | ¬R, ¬S) = 0.05</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>No evidence.</strong> R and S are independent: <span class="m">P(R | S) = P(R) = 0.2</span>.</li>'
             '<li><strong>The four joint probabilities with W true.</strong> '
             '<span class="m">P(R, S, W) = 0.2 · 0.1 · 0.99 = 0.0198</span>; '
             '<span class="m">P(R, ¬S, W) = 0.2 · 0.9 · 0.90 = 0.162</span>; '
             '<span class="m">P(¬R, S, W) = 0.8 · 0.1 · 0.80 = 0.064</span>; '
             '<span class="m">P(¬R, ¬S, W) = 0.8 · 0.9 · 0.05 = 0.036</span>. '
             'They add up to <span class="m">P(W) = 0.2818</span>.</li>'
             '<li><strong>The grass is wet.</strong> <span class="m">P(R | W) = (0.0198 + 0.162) / 0.2818 ≈ 0.645</span>, '
             'so the probability of rain has risen from 0.2 to 0.645.</li>'
             '<li><strong>We also learn that the sprinkler is on.</strong> '
             '<span class="m">P(R | W, S) = 0.0198 / (0.0198 + 0.064) = 0.0198 / 0.0838 ≈ 0.236</span>. The probability of rain '
             'drops from 0.645 to 0.236, because the sprinkler accounts for the wet grass.</li>'
             '<li><strong>Proof of dependence.</strong> Given W, '
             '<span class="m">P(R, S | W) = 0.0198 / 0.2818 ≈ 0.070</span>. On the other hand, '
             '<span class="m">P(S | W) = 0.0838 / 0.2818 ≈ 0.297</span>, so '
             '<span class="m">P(R | W) · P(S | W) ≈ 0.645 · 0.297 ≈ 0.192</span>. Since these differ, R and S are no '
             'longer independent.</li></ol>'
             '<p>This effect is known as <em>explaining away</em>: when one of two possible causes of an effect is confirmed, '
             'the other becomes less likely.</p>'),
            'This has considerable practical value. An inference algorithm can read from the graph which variables are '
            'irrelevant to a query and leave them out of the computation. For the modeler, independence is an assumption: '
            'leaving two nodes unconnected asserts that they are "not directly dependent", and if that is wrong the model '
            'will give faulty answers.',
            ('hata', '<p>Believing that "unconnected variables are always independent" or that "independent variables can '
             'never become dependent". In the example, R and S are independent when there is no evidence, yet become '
             'dependent once W is observed. Independence depends on what has been observed, which is why we should say '
             '"independent given Z" rather than simply "independent".</p>'),
        ]),
        dict(baslik='The hidden Markov model: forward algorithm and Viterbi', govde=[
            'In many problems we cannot observe the process we care about directly, only the signals it produces. In speech '
            'recognition the spoken word is hidden and the sound is observed; in another setting the weather is hidden and '
            'we only see whether people outside are carrying umbrellas. The <strong>hidden Markov model</strong> (HMM) '
            'rests on two assumptions: the chain of hidden states is Markov, so the next state depends only on the current '
            'one, and each observation is generated solely by the hidden state at that moment.',
            ('tanim', 'The three parts of an HMM', '<p>The <strong>initial</strong> distribution <span class="m">π</span> '
             'over the first state, the <strong>transition</strong> probabilities <span class="m">A<sub>ij</sub> = P(state j | '
             'previous state i)</span>, and the <strong>emission</strong> probabilities '
             '<span class="m">B<sub>j</sub>(o) = P(observation o | state j)</span>. The probability of a given sequence of '
             'states and observations is the product of these factors.</p>'),
            ('ornek', 'Guessing the weather from umbrellas', '<p>There are two hidden states, Rainy (R) and Sunny (S), and '
             'the observation is whether a person carries an umbrella (U) or not (¬U). The values are chosen for '
             'illustration: <span class="m">π = (0.5, 0.5)</span>; transitions <span class="m">P(R→R) = 0.7</span>, '
             '<span class="m">P(R→S) = 0.3</span>, <span class="m">P(S→R) = 0.4</span>, '
             '<span class="m">P(S→S) = 0.6</span>; emissions <span class="m">P(U | R) = 0.9</span>, '
             '<span class="m">P(U | S) = 0.2</span>. Over three days we observe U, U, ¬U '
             '(umbrella, umbrella, no umbrella).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Forward algorithm, day 1.</strong> Let <span class="m">α<sub>t</sub>(j)</span> be the joint '
             'probability of seeing the observations of the first t days and being in state j on day t. Then <span class="m">α<sub>1</sub>(R) = 0.5 · 0.9 = 0.45</span> and '
             '<span class="m">α<sub>1</sub>(S) = 0.5 · 0.2 = 0.10</span>.</li>'
             '<li><strong>Day 2.</strong> <span class="m">α<sub>2</sub>(j) = [Σ<sub>i</sub> α<sub>1</sub>(i) A<sub>ij</sub>] '
             '· B<sub>j</sub>(U)</span>, which gives '
             '<span class="m">α<sub>2</sub>(R) = (0.45 · 0.7 + 0.10 · 0.4) · 0.9 = 0.355 · 0.9 = 0.3195</span> and '
             '<span class="m">α<sub>2</sub>(S) = (0.45 · 0.3 + 0.10 · 0.6) · 0.2 = 0.195 · 0.2 = 0.039</span>.</li>'
             '<li><strong>Day 3 (no umbrella).</strong> '
             '<span class="m">α<sub>3</sub>(R) = (0.3195 · 0.7 + 0.039 · 0.4) · 0.1 = 0.23925 · 0.1 = 0.023925</span> and '
             '<span class="m">α<sub>3</sub>(S) = (0.3195 · 0.3 + 0.039 · 0.6) · 0.8 = 0.11925 · 0.8 = 0.0954</span>.</li>'
             '<li><strong>Probability of the sequence.</strong> <span class="m">P(U, U, ¬U) = 0.023925 + 0.0954 = 0.119325</span>. '
             'For the last day, the posterior is <span class="m">P(S | observations) = 0.0954 / 0.119325 ≈ 0.80</span>.</li>'
             '<li><strong>Viterbi.</strong> Here we take the maximum instead of the sum; <span class="m">δ<sub>t</sub>(j)</span> is the '
             'probability of the most likely sequence ending in state j on day t. '
             '<span class="m">δ<sub>1</sub> = (0.45, 0.10)</span>. '
             '<span class="m">δ<sub>2</sub>(R) = max(0.45 · 0.7, 0.10 · 0.4) · 0.9 = 0.315 · 0.9 = 0.2835</span> (previous state R); '
             '<span class="m">δ<sub>2</sub>(S) = max(0.45 · 0.3, 0.10 · 0.6) · 0.2 = 0.135 · 0.2 = 0.027</span> '
             '(previous state R). <span class="m">δ<sub>3</sub>(R) = max(0.2835 · 0.7, 0.027 · 0.4) · 0.1 = 0.019845</span>; '
             '<span class="m">δ<sub>3</sub>(S) = max(0.2835 · 0.3, 0.027 · 0.6) · 0.8 = 0.08505 · 0.8 = 0.06804</span> '
             '(previous state R).</li>'
             '<li><strong>Backtracking.</strong> The largest value is <span class="m">δ<sub>3</sub>(S) = 0.06804</span>, and '
             'following the back-pointers gives R, R. The most likely sequence is therefore <strong>Rainy, Rainy, Sunny</strong>. '
             'As a check, <span class="m">0.5 · 0.9 · 0.7 · 0.9 · 0.3 · 0.8 = 0.06804</span>.</li></ol>'
             '<p>With three days and two states there are only <span class="m">2<sup>3</sup> = 8</span> possible state '
             'sequences, few enough to list one by one, but 100 days would give <span class="m">2<sup>100</sup></span>. The '
             'forward and Viterbi algorithms do only <span class="m">N<sup>2</sup></span> work per day and so finish in '
             '<span class="m">T · N<sup>2</sup></span> operations (T is the number of days, N the number of states); dynamic programming is what makes the computation '
             'feasible.</p>'),
            'The forward algorithm gives the probability of an observation sequence and is used to choose between models '
            '(which word\'s HMM makes this sound more likely?). Viterbi finds the most likely hidden sequence (which sequence '
            'of words was spoken?). When the parameters are unknown, the Baum-Welch algorithm estimates them from '
            'observation sequences; it is a special case of the EM algorithm, which alternates between computing the '
            'probabilities of the hidden states and updating the parameters accordingly. Conditional random fields (CRFs) '
            'use a similar structure for sequence labeling but, unlike the HMM, model the probability of the states given '
            'the observations directly.',
            ('hata', '<p>Assuming that the Viterbi path is just the sequence of the individually most likely states. If we '
             'compute each day\'s posterior separately and pick the largest, the resulting sequence may not be the most likely '
             'one overall, because the transitions also determine how consistent a path is. That is why Viterbi carries the '
             'maximum rather than the sum forward and then reconstructs the path backwards using pointers.</p>'),
        ]),
    ],
    ozet=[
        'Probabilistic graphical models use a graph to break a joint distribution into small factors. In a Bayesian '
        'network each node is conditioned only on its parents, so far fewer than <span class="m">2<sup>n</sup> − 1</span> '
        'numbers are usually needed for <span class="m">n</span> binary variables.',
        'Inference means finding the conditional probabilities of unobserved variables once evidence is in, by summing '
        'over the joint distribution and applying Bayes\' rule; exact inference on general graphs is NP-hard.',
        'Independence can be read off the graph. In chains and forks, knowing the middle node blocks the path; in a '
        'collider, knowing it opens the path and gives rise to explaining away.',
        'A Bayesian network is directed, a Markov network undirected; Markov networks use potential functions to '
        'represent relationships with no direction, such as those between neighboring pixels.',
        'In a hidden Markov model, the forward algorithm gives the probability of the observation sequence and Viterbi the '
        'most likely hidden sequence, both in <span class="m">T · N<sup>2</sup></span> operations.',
    ],
    sorular=[
        ('In the network A → C ← B, C → D, all variables are binary. How many independent numbers does the full joint table '
         'need, and how many do the network\'s CPTs need?',
         'The full table needs <span class="m">2<sup>4</sup> − 1 = 15</span> numbers. In the network, A needs 1, B needs 1, '
         'C needs 1 for each parent combination, or 4 in all, and D needs 2, giving <span class="m">1 + 1 + 4 + 2 = 8</span>.'),
        ('In the smoking-cancer-cough chain (<span class="m">P(S) = 0.3</span>, <span class="m">P(C | S) = 0.10</span>, '
         '<span class="m">P(C | ¬S) = 0.02</span>, <span class="m">P(K | C) = 0.8</span>, '
         '<span class="m">P(K | ¬C) = 0.1</span>), what is the joint probability that someone does not smoke, does not '
         'have cancer and coughs?',
         '<span class="m">P(¬S, ¬C, K) = P(¬S) · P(¬C | ¬S) · P(K | ¬C) = 0.7 · 0.98 · 0.1 = 0.0686</span>.'),
        ('In the same chain, we know that the patient coughs. What is the probability that the patient smokes, '
         '<span class="m">P(S | K)</span>? Hint: find <span class="m">P(K | S)</span> first.',
         '<span class="m">P(K | S) = 0.10 · 0.8 + 0.90 · 0.1 = 0.17</span>. '
         'Then <span class="m">P(S, K) = 0.3 · 0.17 = 0.051</span> and <span class="m">P(K) = 0.1308</span>, so '
         '<span class="m">P(S | K) = 0.051 / 0.1308 ≈ 0.39</span>. The cough raises the probability of smoking from 0.3 to '
         '0.39.'),
        ('In the rain-sprinkler network the grass is wet. What is the probability that it did not rain and the '
         'sprinkler was off, <span class="m">P(¬R, ¬S | W)</span>? What does this number tell us?',
         '<span class="m">P(¬R, ¬S, W) = 0.8 · 0.9 · 0.05 = 0.036</span> and <span class="m">P(W) = 0.2818</span>, so the '
         'ratio is <span class="m">0.036 / 0.2818 ≈ 0.13</span>. About 87% of the wetness is explained by rain or the '
         'sprinkler; the remainder comes from the 0.05 leak the model leaves for "other causes".'),
        ('Using the same HMM (<span class="m">π = (0.5, 0.5)</span>, with transitions and emissions as in the example), '
         'find the probability of the two-day sequence U, ¬U (umbrella, then no umbrella) with the forward algorithm.',
         '<span class="m">α<sub>1</sub> = (0.45, 0.10)</span>. '
         '<span class="m">α<sub>2</sub>(R) = (0.45 · 0.7 + 0.10 · 0.4) · 0.1 = 0.355 · 0.1 = 0.0355</span>; '
         '<span class="m">α<sub>2</sub>(S) = (0.45 · 0.3 + 0.10 · 0.6) · 0.8 = 0.195 · 0.8 = 0.156</span>. '
         'The total is <span class="m">0.0355 + 0.156 = 0.1915</span>.'),
        ('To model whether neighboring pixels in an image share the same label, is a Bayesian network or a Markov network '
         'more suitable? Why?',
         'A Markov network. The relationship between neighboring pixels has no natural direction (saying "A influences B" '
         'would be artificial), so an undirected graph with potential functions that measure agreement describes it more '
         'faithfully. Markov random field (MRF), the term common in image segmentation, is another name for a Markov network.'),
    ],
    ileri=[
        'D. Koller and N. Friedman, <em>Probabilistic Graphical Models: Principles and Techniques</em> (2009): the '
        'field\'s comprehensive textbook, covering Bayesian networks, d-separation, inference and learning in detail.',
        'J. Pearl, <em>Probabilistic Reasoning in Intelligent Systems</em> (1988): the classic that brought Bayesian networks '
        'into AI, with a detailed account of belief propagation.',
        'L. R. Rabiner, "A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition" '
        '(<em>Proceedings of the IEEE</em>, 1989): a step-by-step tutorial on the forward algorithm, Viterbi and Baum-Welch.',
    ],
)
