# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 10 lecture notes: the question, history and core concepts of Evolutionary '
             'and Metaheuristic Optimization; genetic algorithms, simulated annealing, multi-objective search and the Pareto '
             'front; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A courier company wants the shortest tour through 50 stops. The number of possible tours is 49!/2, about '
          '3 × 10<sup>62</sup>; trying them all is impossible, and taking a derivative makes no sense. Yet by generating a few '
          'hundred random tours, then selecting and recombining the short ones, we can reach a good tour quickly. '
          'Evolutionary and metaheuristic optimization is the course about this "try, select, vary" loop. These notes '
          'introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('The search problem', 'Define a problem by its representation, fitness function and search space; explain why a '
                               'derivative-based or closed-form solution is not always possible.'),
        ('Genetic algorithm', 'Apply roulette selection, one-point crossover and mutation by hand to a small population '
                              'for one generation.'),
        ('Local search', 'Show why hill climbing gets stuck in a local optimum; compute the acceptance probability in '
                         'simulated annealing.'),
        ('Multi-objective search', 'Decide dominance between solutions; compute a Pareto front and crowding distances.'),
        ('Place of the course', 'State what separates evolutionary methods from optimization, state-space search in AI, '
                                'reinforcement learning and neural networks.'),
    ],
    giris=[
        'In classical optimization the derivative or the convex structure of the objective guides us: we walk against the '
        'gradient. In many real problems this road is closed. The solution may be a tour, a schedule or a circuit layout; '
        'the objective value comes not from a closed formula but from running a simulation; the search space is huge and '
        'rugged. Then we have only one thing: a black box that gives a score when we hand it a solution.',
        'Evolutionary and metaheuristic methods query this black box with a loop: evaluate one or several candidate '
        'solutions, keep the good ones, produce new candidates from them by small changes, repeat. The question of the '
        'course is which parts of this loop (representation, selection, variation operators, stopping criterion) work on '
        'which problem. The methods do not guarantee the optimum; in return they ask for no derivatives, convexity or '
        'smoothness. This trade-off is the main line that separates this course from '
        '<a href="Chapter_33_Optimization.html">Optimization</a>.',
        ('h3', 'Exploration and exploitation'),
        'Every search method balances two urges. <strong>Exploration</strong> tries regions not yet visited; '
        '<strong>exploitation</strong> examines and improves a good region already found. A method that only explores '
        'turns into random search; a method that only exploits gets stuck on the first hill it finds. The three core ideas '
        'below each tune this balance with a different knob: mutation rate and selection pressure in the genetic '
        'algorithm, temperature in annealing, and the crowding distance that preserves diversity in multi-objective search.',
    ],
    cekirdek=[
        dict(baslik='Genetic algorithm: selection, crossover, mutation', govde=[
            'A genetic algorithm (GA) improves a <em>population</em> of solutions together. Each solution is encoded by a '
            '<em>representation</em>; the simplest is a bit string. A <em>fitness</em> function gives each solution a score. '
            'Every generation applies three operations: <em>selection</em>, which gives high scorers more offspring; '
            '<em>crossover</em>, which combines parts of two parents; and <em>mutation</em>, which changes a solution by a '
            'small random step.',
            ('tanim', 'Roulette selection', 'In a population with fitnesses <span class="m">f<sub>i</sub></span>, solution '
             '<span class="m">i</span> is chosen as a parent with probability <span class="m">p<sub>i</sub> = f<sub>i</sub> / '
             'Σ f<sub>j</sub></span>. In one-point crossover a random cut point is chosen; the parts of the two parents '
             'before and after the cut are exchanged to make two children.'),
            ('ornek', 'One generation of OneMax', '<p>The OneMax problem: maximize the number of ones in an 8-bit string '
             '(fitness = number of ones). Take a population of four solutions (the starting values are illustrative):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Solution</th><th>String</th><th>Fitness</th>'
             '<th>Selection probability</th></tr></thead><tbody>'
             '<tr><td>S1</td><td>10110100</td><td>4</td><td>4/17 ≈ 0.235</td></tr>'
             '<tr><td>S2</td><td>01101101</td><td>5</td><td>5/17 ≈ 0.294</td></tr>'
             '<tr><td>S3</td><td>11100111</td><td>6</td><td>6/17 ≈ 0.353</td></tr>'
             '<tr><td>S4</td><td>00010010</td><td>2</td><td>2/17 ≈ 0.118</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Total and mean.</strong> Total fitness <span class="m">4 + 5 + 6 + 2 = 17</span>, mean '
             '<span class="m">17/4 = 4.25</span>.</li>'
             '<li><strong>Selection.</strong> The wheel is spun twice and S2 and S3 come out as parents (a random outcome; '
             'S3 was the most likely, S4 the least likely candidate).</li>'
             '<li><strong>Crossover.</strong> Cut point 3: S2 = 011|01101, S3 = 111|00111. The children are '
             '<span class="m">011|00111 = 01100111</span> (fitness 5) and <span class="m">111|01101 = 11101101</span> '
             '(fitness 6).</li>'
             '<li><strong>Mutation.</strong> The 4th bit of the first child is flipped: '
             '<span class="m">01100111 → 01110111</span>, fitness 6.</li></ol>'
             '<p>The children have fitness 6 and 6; the parents had 5 and 6, and the population mean was 4.25. Crossover '
             'brought good parts of two parents together; mutation can restore a bit that is missing from the population. '
             'After a few generations the population drifts toward all ones.</p>'),
            'In real problems the representation is the heart of the matter. In the traveling salesman problem a solution '
            'is a <em>permutation</em>; one-point crossover would repeat stops, so special order-preserving operators are '
            'needed. In continuous problems a solution is a real vector and mutation adds Gaussian noise. The same skeleton '
            'works in all of them, with the representation and operators changed.',
            ('hata', '<p>Choosing a large mutation rate on the theory that more exploration is better. For a string of length '
             '<span class="m">L</span> a common starting rate is <span class="m">1/L</span>: on average one bit changes per '
             'string. At a rate of 0.5 every bit is flipped like a coin toss, solutions lose their relation to their parents '
             'and the GA degenerates into random search. A rate that is too small leaves the population without diversity '
             'and leads to premature convergence.</p>'),
        ]),
        dict(baslik='Local search and simulated annealing', govde=[
            'Local search works with a single solution: it looks at the solution\'s "neighbors" and moves if one is better. '
            '<em>Hill climbing</em> moves only to an improving neighbor. It is simple and fast, but when it reaches a '
            '<em>local optimum</em>, a point all of whose neighbors are worse, it stops, although a better solution may '
            'lie elsewhere.',
            ('ornek', 'Hill climbing gets stuck', '<p>We want to minimize the cost. The solution <span class="m">x</span> is '
             'an integer from 0 to 7 and its neighbors are <span class="m">x − 1</span> and <span class="m">x + 1</span> '
             '(the values are illustrative):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>x</th><th>0</th><th>1</th><th>2</th>'
             '<th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr></thead><tbody>'
             '<tr><td>cost</td><td>5</td><td>3</td><td>4</td><td>5</td><td>2</td><td>0</td><td>1</td><td>4</td></tr>'
             '</tbody></table></div>'
             '<p>Hill climbing started at <span class="m">x = 1</span> looks at the neighbors: costs 5 and 4, both worse than '
             '3. It stops and reports the local optimum with cost 3, although the best solution is '
             '<span class="m">x = 5</span> (cost 0). To get there it must first take steps that increase the cost.</p>'),
            'Simulated annealing permits such steps with a probability. A worsening neighbor, with cost increase '
            '<span class="m">Δ</span> and temperature <span class="m">T</span>, is accepted by the following rule:',
            ('tanim', 'Metropolis acceptance rule', 'A better neighbor is always accepted. A worse one is accepted with '
             'probability <span class="m">p = e<sup>−Δ/T</sup></span>: a number <span class="m">u</span> is drawn at random '
             'from [0, 1) and the move is made if <span class="m">u &lt; p</span>. When the temperature is high almost every '
             'step is accepted (exploration); as it falls only improvements remain (exploitation). The temperature is '
             'lowered by a <em>cooling schedule</em>; the most common is geometric cooling: '
             '<span class="m">T ← α · T</span>, <span class="m">0 &lt; α &lt; 1</span>.'),
            ('ornek', 'Acceptance probabilities', '<p>In the table above we start at <span class="m">x = 1</span>. '
             'To get out we first need <span class="m">x = 2</span> (Δ = 4 − 3 = 1), then <span class="m">x = 3</span> '
             '(Δ = 5 − 4 = 1); <span class="m">x = 4</span> lowers the cost to 2, and from there only downhill steps lead to '
             '<span class="m">x = 5</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>T = 2.</strong> For each uphill step '
             '<span class="m">p = e<sup>−1/2</sup> ≈ 0.607</span>; both steps together '
             '<span class="m">0.607<sup>2</sup> = e<sup>−1</sup> ≈ 0.368</span>.</li>'
             '<li><strong>T = 0.2.</strong> Per step <span class="m">e<sup>−5</sup> ≈ 0.0067</span>; two steps '
             '<span class="m">e<sup>−10</sup> ≈ 4.5 × 10<sup>−5</sup></span>. Annealing this cold is hardly different from '
             'hill climbing.</li>'
             '<li><strong>One decision.</strong> At T = 2 with Δ = 1 the draw is <span class="m">u = 0.5</span>: '
             '<span class="m">0.5 &lt; 0.607</span>, so the worse neighbor is accepted. With <span class="m">u = 0.7</span> '
             'it would be rejected.</li>'
             '<li><strong>Cooling.</strong> With <span class="m">T<sub>0</sub> = 10</span> and <span class="m">α = 0.9</span>, '
             'after 10 steps <span class="m">T = 10 × 0.9<sup>10</sup> ≈ 3.49</span>.</li></ol>'
             '<p>Early on, with the temperature high, uphill moves are crossed often; as the temperature falls the search '
             'locks into the best valley found. For the same Δ the acceptance probability drops from 0.607 to 0.0067 as '
             'the temperature falls.</p>'),
            ('hata', '<p>Cooling too fast, or starting too cold. The search turns into hill climbing before it has crossed '
             'even the first hill and stays in the first valley it found. The schedule is tuned to the typical Δ values of '
             'the problem: at the start most worsening moves (for example 80 percent) should be accepted, and at the end '
             'very few.</p>'),
        ]),
        dict(baslik='Multi-objective search and the Pareto front', govde=[
            'Real problems often have more than one objective: cost and time, return and risk, accuracy and model size. '
            'When objectives conflict, there is no single "best" solution. Solutions are compared by <em>dominance</em>.',
            ('tanim', 'Pareto dominance', 'Assume all objectives are minimized. Solution A <strong>dominates</strong> B if A '
             'is no worse than B in every objective and better in at least one. Solutions that no other solution dominates '
             'are called <strong>non-dominated</strong>; their set in objective space is the '
             '<em>Pareto front</em>.'),
            ('ornek', 'Finding the front', '<p>Six route candidates have (cost, time) values; we want to minimize both '
             '(the values are illustrative): A (2, 9), B (4, 6), C (5, 7), D (6, 3), E (8, 4), F (9, 1).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Dominance.</strong> B dominates C (4 ≤ 5 and 6 ≤ 7). D dominates E (6 ≤ 8 and 3 ≤ 4). There is '
             'no other dominance.</li>'
             '<li><strong>Front.</strong> The non-dominated solutions are A, B, D and F. C and E form the second '
             'front.</li>'
             '<li><strong>Weighted sum.</strong> With equal weights (0.5 · cost + 0.5 · time) the values are A 5.5; B 5; '
             'C 6; D 4.5; E 6; F 5. A single-objective search returns only D; A, B and F, which are also good '
             'trade-offs, stay invisible.</li>'
             '<li><strong>Crowding distance (NSGA-II).</strong> The solutions on the front are sorted by the first '
             'objective: A, B, D, F. The ends (A and F) get an infinite value. For each inner solution the difference '
             'of its two neighbors is divided by the objective range and summed (ranges: cost 9 − 2 = 7, time '
             '9 − 1 = 8). For B, <span class="m">(6 − 2)/7 + (9 − 3)/8 ≈ 0.571 + 0.750 = 1.321</span>; for D, '
             '<span class="m">(9 − 4)/7 + (6 − 1)/8 ≈ 0.714 + 0.625 = 1.339</span>.</li></ol>'
             '<p>NSGA-II first looks at which front a solution is on and, within the same front, prefers the larger crowding '
             'distance: this moves toward the front and keeps diversity along it. Here D is preferred because it is '
             'slightly more "alone" than B.</p>'),
            'Multi-objective search returns not a single solution but a set; the decision maker picks the trade-off from '
            'this set according to their own priorities. In portfolio selection it is the return-risk curve; in '
            'hyperparameter search it is the accuracy-latency curve.',
            ('hata', '<p>Collapsing the objectives into one number with weights and calling the result "the optimum". The '
             'choice of weights decides the answer in advance, and a weighted sum cannot find solutions in the non-convex '
             'parts of the front with any weights. Extracting the front first and choosing afterwards makes the '
             'preferences explicit.</p>'),
        ]),
    ],
    ozet=[
        'Evolutionary and metaheuristic methods search with a derivative-free, guarantee-free but widely applicable "try, '
        'select, vary" loop; a problem is defined by a representation and a fitness function.',
        'In a genetic algorithm selection gives good solutions more offspring, crossover combines parents and mutation adds '
        'diversity; the representation is chosen to fit the problem.',
        'Hill climbing gets stuck in local optima; simulated annealing gets past them by accepting a worsening step with '
        'probability <span class="m">e<sup>−Δ/T</sup></span>, and the temperature tunes the exploration-exploitation '
        'balance.',
        'With several objectives there is no single best; dominance gives the Pareto front, and NSGA-II approaches the front '
        'while keeping diversity through the crowding distance.',
        'Comparisons use the same evaluation budget and many runs; when derivatives exist, gradient methods usually reach '
        'the result with fewer evaluations.',
    ],
    sorular=[
        ('Three solutions have fitness 3, 1 and 6. What is each one\'s selection probability under roulette selection? If '
         '100 parents are chosen, how many copies of the best solution are expected?',
         'The total is <span class="m">3 + 1 + 6 = 10</span>. The probabilities are 0.3, 0.1 and 0.6. In 100 selections the '
         'expected number of copies of the best solution is <span class="m">100 × 0.6 = 60</span>.'),
        ('The parents are 110011 and 001100, with the cut point at 2 (after the second bit). Write the children of '
         'one-point crossover and give their fitness if fitness is the number of ones.',
         'Child 1 = first 2 bits of the first parent + the rest of the second = <span class="m">11|1100 = 111100</span> '
         '(fitness 4). Child 2 = <span class="m">00|0011 = 000011</span> (fitness 2). The parents had fitness 4 and 2; the '
         'total did not change, the ones were redistributed between the parents.'),
        ('In simulated annealing, what is the probability of moving to a worse neighbor with cost increase Δ = 3 at '
         'T = 1.5 and at T = 0.5? If <span class="m">u = 0.2</span> is drawn, what happens in each case?',
         '<span class="m">T = 1.5</span>: <span class="m">e<sup>−3/1.5</sup> = e<sup>−2</sup> ≈ 0.135</span>. '
         '<span class="m">T = 0.5</span>: <span class="m">e<sup>−6</sup> ≈ 0.0025</span>. '
         '<span class="m">u = 0.2</span> is larger than both probabilities (0.2 &gt; 0.135 and 0.2 &gt; 0.0025), so the '
         'neighbor is rejected in both cases.'),
        ('Minimizing cost and time, the candidates are (3, 5), (4, 4), (5, 6), (2, 8). Which are on the Pareto front?',
         '(4, 4) dominates (5, 6) (4 &lt; 5 and 4 &lt; 6). There is no dominance among the other pairs: (3, 5) and (4, 4) '
         'are each better in one objective and worse in the other; (2, 8) is best in cost. The front is (3, 5), (4, 4) '
         'and (2, 8).'),
        ('In particle swarm optimization (PSO) a particle has position <span class="m">x = 2</span>, velocity '
         '<span class="m">v = 1</span>, personal best <span class="m">p = 3</span> and swarm best <span class="m">g = 5</span>. '
         'Inertia <span class="m">w = 0.5</span>, <span class="m">c<sub>1</sub> = c<sub>2</sub> = 1</span>, random numbers '
         '<span class="m">r<sub>1</sub> = 0.4</span> and <span class="m">r<sub>2</sub> = 0.5</span>. What are the new '
         'velocity and position? The update is <span class="m">v ← w·v + c<sub>1</sub>r<sub>1</sub>(p − x) + '
         'c<sub>2</sub>r<sub>2</sub>(g − x)</span>, <span class="m">x ← x + v</span>.',
         '<span class="m">v = 0.5·1 + 1·0.4·(3 − 2) + 1·0.5·(5 − 2) = 0.5 + 0.4 + 1.5 = 2.4</span>. '
         '<span class="m">x = 2 + 2.4 = 4.4</span>. The particle is pulled both toward the good place it remembers and '
         'toward the best of the swarm.'),
        ('A simulation evaluates one solution in 0.2 seconds. With a population of 40, 250 generations and the evaluation '
         'of the initial population ignored, how many evaluations does a run need and how long does it take? What does '
         'parallel evaluation on 8 cores do to the time? What should you watch when comparing a new method against it?',
         'The number of evaluations is <span class="m">40 × 250 = 10,000</span>; the time is '
         '<span class="m">10,000 × 0.2 = 2000 s ≈ 33.3 minutes</span>. On 8 cores, if the work divides evenly, about '
         '<span class="m">2000/8 = 250 s ≈ 4.2 minutes</span>. In a comparison every method should get the same '
         'evaluation budget (10,000), and because of randomness each method should be reported over many independent '
         'runs, with mean and spread.'),
    ],
    ileri=[
        'A. E. Eiben and J. E. Smith, <em>Introduction to Evolutionary Computing</em> (2nd ed., 2015): teaches genetic '
        'algorithms, evolution strategies and multi-objective search in one orderly framework.',
        'E.-G. Talbi, <em>Metaheuristics: From Design to Implementation</em> (2009): compares local search, annealing and '
        'population methods from the design and implementation side.',
        'S. Luke, <em>Essentials of Metaheuristics</em> (2nd ed., 2013): a short book that gives the algorithms in '
        'pseudocode.',
    ],
)
