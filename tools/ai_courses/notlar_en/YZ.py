# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 2 lecture notes: the question, history and core concepts of Artificial '
             'Intelligence; intelligent agents and rationality, A* search in a state space, decisions under uncertainty; '
             'worked examples, overlaps and differences with neighboring courses.'),
    lead=('When we tell a warehouse robot to go from shelf A to shelf B, it has a map, a goal and hundreds of possible '
          'routes. We do not draw the route; the robot chooses it. Artificial intelligence is the course about that '
          'choosing: designing an <em>agent</em> that perceives its environment and finds the action that best serves '
          'its goal. Sometimes the choice is made by searching through paths, sometimes by logical inference, and '
          'sometimes by computing probabilities from incomplete information. These notes introduce the course and work '
          'through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Agent and environment', 'Describe a problem by its sensors, actuators, environment and performance measure; '
                                  'classify an environment by properties such as observability and determinism.'),
        ('Rationality', 'Compute the performance of a simple agent under a measure and compare two agents by it.'),
        ('Search', 'Trace breadth-first search and A* by hand on a small graph; check whether a heuristic function is '
                   'admissible.'),
        ('Uncertainty', 'Update a belief with a new observation using Bayes\' rule and choose the action with the '
                        'highest expected utility.'),
        ('Place of the course', 'State what separates artificial intelligence from machine learning, expert systems, '
                                'optimization and multi-agent systems.'),
    ],
    giris=[
        'An AI course does not teach a single algorithm; it teaches a point of view: seeing intelligent behavior as a loop '
        'between an <em>agent</em> and its environment. The agent perceives, chooses an action based on what it knows, '
        'carries it out, and the environment changes. The rest of the course lists what can stand behind the word '
        '"chooses": searching states systematically, deriving conclusions from rules, reasoning with probability, or '
        'building a sequence of actions.',
        'Two consequences of this view matter. First, "intelligent" is tied to a measure: an agent is rational if it tries '
        'to maximize the performance measure it was given. Whether it thinks like a human stays in the background. '
        'Second, the same agent framework describes very different problems in one language: a chess engine, a route '
        'planner and a diagnosis system are all agents that choose actions from what they perceive; only their '
        'environments and measures differ.',
        ('h3', 'Every problem starts with an environment'),
        'Before choosing an algorithm for a problem, we question its environment. Can the agent see all of it? Is the '
        'outcome of an action certain, or does it depend on chance? Does the environment change while the agent is '
        'thinking? The answers decide which technique will work: in a fully observable, deterministic environment search '
        'is enough; in a partially observable or random one we need probability. The three core sections below follow '
        'this order: agent and measure first, then search, then uncertainty.',
    ],
    cekirdek=[
        dict(baslik='Intelligent agents and rationality', govde=[
            'An agent is anything that perceives its environment through <em>sensors</em> and acts on it through '
            '<em>actuators</em>. Its behavior is an <em>agent function</em>: a mapping from the sequence of percepts so '
            'far to an action. A common template for describing an agent is known as PEAS: performance measure, '
            'environment, actuators, sensors.',
            ('tanim', 'Rational agent', 'For each percept sequence, a rational agent selects the action that is expected to '
             '<strong>maximize the expected value of its performance measure</strong>, given what it has perceived so far. '
             'Rationality does not mean knowing everything or never making mistakes; it means doing the best with the '
             'information at hand.'),
            ('tablo', ['Element', 'Robot vacuum example'],
             [['Performance measure', 'number of clean squares at each time step'],
              ['Environment', 'a two-square room (A and B), each square dirty or clean'],
              ['Actuators', 'suck, move to the other square'],
              ['Sensors', 'which square it is in and whether that square is dirty']]),
            ('ornek', 'Comparing two agents by a measure', '<p>The room has two squares. The robot starts in '
             '<strong>A</strong> and both squares are dirty. There are four time steps; at the end of each step the number '
             'of clean squares is scored. We try three agents:</p>'
             '<ol class="nt-steps">'
             '<li><strong>Reflex agent:</strong> if its square is dirty it sucks, otherwise it moves to the other square. '
             'Step 1: sucks A, clean squares 1. Step 2: moves to B, clean 1. Step 3: sucks B, clean 2. '
             'Step 4: moves to A, clean 2. Total <span class="m">1 + 1 + 2 + 2 = 6</span>.</li>'
             '<li><strong>Always-suck agent:</strong> never moves, sucks A. Clean squares 1 at every step. '
             'Total <span class="m">4 × 1 = 4</span>.</li>'
             '<li><strong>Always-move agent:</strong> never sucks. Clean squares always 0. Total <span class="m">0</span>.</li></ol>'
             '<p>By this measure the ranking is reflex (6), always-suck (4), always-move (0). A simple rule is rational '
             'when it serves the measure well; but the same rule may not score the same in another environment, for '
             'example a room where dirt reappears. An agent is judged together with its environment.</p>'),
            'The properties of an environment tell us how complex the agent must be. Let us compare four commonly asked '
            'questions for two environments.',
            ('tablo', ['Property', 'Chess', 'Driving a taxi'],
             [['Is the environment fully observable?', 'yes, the board is in view', 'no, other drivers\' intentions are hidden'],
              ['Is the outcome of an action certain?', 'yes', 'no, traffic and road conditions are random'],
              ['Does the environment change while the agent thinks?', 'no (without a clock)', 'yes, traffic keeps moving'],
              ['Are the states discrete?', 'yes', 'no, position and speed are continuous']]),
            'This is why chess suits search, while driving a taxi needs perception, prediction and probability. The '
            'order of the course follows it: fully observable, deterministic environments first, then uncertainty.',
            ('hata', '<p>Choosing a performance measure that rewards what is easy to measure rather than what we want. '
             'If we score the robot above by "amount of dirt sucked", a robot that dumps dirt and sucks it up again gets '
             'the highest score and the room is never cleaned. The measure should reward the desired state of the '
             'environment (clean squares), not how the agent behaves.</p>'),
        ]),
        dict(baslik='State-space search and A*', govde=[
            'When the environment is fully observable and actions are certain, the agent can try out the outcome in its '
            'head. The problem is set up as a <em>state space</em>: an initial state, the actions available in each state '
            'with their costs, and a goal test. A solution is a sequence of actions from the start to the goal; search '
            'expands states systematically to find it. Uninformed searches look only at cost: breadth-first search (BFS) '
            'finds the path with the fewest actions, uniform-cost search the cheapest path. <strong>A*</strong> also '
            'uses a heuristic function that estimates how far the goal still is.',
            ('tanim', 'A* search', 'For each node we compute <span class="m">f(n) = g(n) + h(n)</span>, where '
             '<span class="m">g(n)</span> is the cost so far from the start to n and <span class="m">h(n)</span> is an '
             'estimate of the remaining cost from n to the goal. At every step the node with the smallest '
             '<span class="m">f</span> is expanded. If <span class="m">h</span> never overestimates the true cost '
             '(it is <em>admissible</em>), A* finds the cheapest path.'),
            ('ornek', 'A* on a four-node graph', '<p>Edge costs: S–A 1, S–B 4, A–B 2, A–G 12, B–G 5. Start S, goal G. '
             'Heuristic values <span class="m">h(S) = 7, h(A) = 6, h(B) = 5, h(G) = 0</span>. The true remaining costs are '
             '8 from S, 7 from A and 5 from B, so no h value exceeds them: h is admissible.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Expand S</strong> (<span class="m">f = 0 + 7 = 7</span>). Neighbors: A, '
             '<span class="m">g = 1, f = 1 + 6 = 7</span>; B, <span class="m">g = 4, f = 4 + 5 = 9</span>.</li>'
             '<li><strong>Expand A</strong> (smallest f = 7). Reaching B through A is cheaper: '
             '<span class="m">g = 1 + 2 = 3</span>, <span class="m">f = 3 + 5 = 8</span>. '
             'G gets <span class="m">g = 1 + 12 = 13, f = 13</span>.</li>'
             '<li><strong>Expand B</strong> (<span class="m">f = 8</span>). G through B: '
             '<span class="m">g = 3 + 5 = 8, f = 8</span>, better than the earlier 13.</li>'
             '<li><strong>Expand G</strong> (<span class="m">f = 8</span>) and the goal is found. The path is '
             'S → A → B → G with cost <span class="m">8</span>.</li></ol>'
             '<p>Comparison: BFS looks for the fewest actions; S → A → G (cost 13) and S → B → G (cost 9) have two '
             'actions each, while the cheapest path (8) has three and looks worse to it. Greedy search, which looks only '
             'at <span class="m">h</span>, picks B after S because its h is smaller and reaches G at cost 9. A* adds g '
             'and h and finds the cheapest path, 8.</p>'),
            ('h3', 'How is a heuristic chosen?'),
            'A good h is close to the truth but never above it. For a robot moving on a grid, Manhattan distance is an '
            'admissible estimate, because obstacles can only lengthen the path. The same holds for the 8-puzzle: sum '
            'each tile\'s distance to its goal square (row difference + column difference). The closer h is to the truth, '
            'the fewer nodes A* expands. If h is always 0, A* becomes uniform-cost search.',
            ('hata', '<p>Choosing a generous heuristic "to be a good estimate". In the graph above, if '
             '<span class="m">h(B)</span> is taken as 12 instead of 5, B\'s f becomes 15. After A is expanded, G with '
             '<span class="m">f = 13</span> is expanded before B (<span class="m">f = 3 + 12 = 15</span>) and A* returns '
             'the path of cost 13, although the cheapest is 8. An h that exceeds the true cost can make search miss the '
             'cheapest path.</p>'),
        ]),
        dict(baslik='Decisions under uncertainty', govde=[
            'In real environments sensors are noisy and the full state is hidden. The agent keeps only a <em>belief</em>: '
            'a probability distribution over possible states. When a new observation arrives, the belief is updated with '
            '<strong>Bayes\' rule</strong>; then the agent picks an action by looking at the utility of its outcomes.',
            ('tanim', 'Bayes\' rule and expected utility', '<p><span class="m">P(H | O) = P(O | H) · P(H) / P(O)</span>; '
             'here H is a hypothesis (for example "there is an obstacle ahead") and O is the observation. The '
             '<strong>expected utility</strong> of an action is the utility of each outcome times its probability, '
             'summed: <span class="m">EU(a) = Σ P(s) · U(s, a)</span>. A rational agent picks the action with the '
             'largest EU.</p>'),
            ('ornek', 'A robot sensing an obstacle', '<p>The probability that there is an obstacle ahead of a robot is '
             '<span class="m">P(O) = 0.2</span>. The front sensor raises an alarm 90% of the time when there is an '
             'obstacle and 10% of the time when there is none. The alarm sounds. (The values are illustrative.)</p>'
             '<ol class="nt-steps">'
             '<li><strong>Probability of an alarm.</strong> <span class="m">P(alarm) = 0.9 · 0.2 + 0.1 · 0.8 = '
             '0.18 + 0.08 = 0.26</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">P(O | alarm) = 0.18 / 0.26 ≈ 0.69</span>. '
             'The belief rose from 0.20 to 0.69.</li>'
             '<li><strong>Utilities.</strong> Braking costs 1 unit if there is no obstacle (an unnecessary stop) and 0 if '
             'there is one. Continuing costs 100 units if there is an obstacle (a crash) and 0 if there is none.</li>'
             '<li><strong>Expected utilities.</strong> <span class="m">EU(brake) = −1 · 0.31 ≈ −0.31</span>; '
             '<span class="m">EU(continue) = −100 · 0.69 ≈ −69.2</span>. The robot brakes.</li>'
             '<li><strong>A second alarm.</strong> If the sensor errors are independent, the second alarm multiplies the '
             'odds by the likelihood ratio (90/10 = 9): odds 2.25 × 9 = 20.25, so <span class="m">P(O) ≈ 0.95</span>.</li></ol>'
             '<p>Braking is the right decision even at a small belief: continuing is better only when '
             '<span class="m">P(O) &lt; 1/101 ≈ 0.01</span>. Because a crash is so costly, the robot slows down even '
             'when it is not sure about the obstacle.</p>'),
            'Three things connect here: an observation changes the belief, utility judges the outcomes, and a rational '
            'agent weighs both together. This framework extends to Bayesian networks, Markov decision processes and '
            'reinforcement learning.',
            ('hata', '<p>Treating the obstacle as certain once the alarm sounds, or reasoning "the alarm is 90% accurate, so '
             'the obstacle is 90% likely". The 90% is <span class="m">P(alarm | obstacle)</span>, not '
             '<span class="m">P(obstacle | alarm)</span>; the difference between them is the prior. Here the prior was '
             '0.2, so the result is 0.69; if obstacles were very rare, the same alarm would give much less confidence.</p>'),
        ]),
    ],
    ozet=[
        'Artificial intelligence studies agents that perceive an environment and choose actions; an agent is described '
        'by PEAS: performance measure, environment, actuators, sensors.',
        'A rational agent chooses the action that maximizes the expected value of its performance measure given what it '
        'knows; if the measure is chosen wrongly, the agent does the wrong thing well.',
        'In fully observable, deterministic environments a problem is set up as a state space; BFS finds the path with '
        'the fewest actions, uniform-cost search the cheapest, and A* narrows the search with a heuristic function.',
        'If the heuristic never exceeds the true cost (admissible), A* returns the cheapest path; if it does, the '
        'returned path may not be the cheapest.',
        'Under uncertainty an agent updates its belief with Bayes\' rule and picks the action with the highest expected '
        'utility; the prior and the cost of actions matter as much as the observation.',
    ],
    sorular=[
        ('Write the PEAS description of a garden-watering robot and describe its environment on four properties '
         '(observable, deterministic, discrete, changing while the agent thinks).',
         'Performance measure: time the soil moisture stays in the desired range, water used. Actuators: valve, wheels. '
         'Sensors: moisture and rain sensors, position. Environment: because it depends on rain and sun it is partially '
         'observable, random, continuous and changes while the agent thinks.'),
        ('A reflex agent ("if dirty, suck; otherwise move to the other square") starts in B of a two-square room; B is '
         'clean and A is dirty. Score the number of clean squares at each of four steps. What is the total?',
         'Step 1: B is clean, moves to A; clean squares 1 (B). Step 2: A is dirty, sucks; clean 2. Step 3: A is clean, '
         'moves to B; clean 2. Step 4: moves to A; clean 2. Total <span class="m">1 + 2 + 2 + 2 = 7</span>.'),
        ('In a tree where every state has 3 actions, the goal is at depth 4. How many nodes does BFS generate in the '
         'worst case?',
         'The number of nodes at depths 0 to 4 is 1, 3, 9, 27, 81. Total <span class="m">1 + 3 + 9 + 27 + 81 = 121</span>. '
         'This grows exponentially with depth: at depth 8 it is 9841, which is why heuristic search is needed.'),
        ('In the 8-puzzle the start state is "2 8 3 / 1 6 4 / 7 _ 5" and the goal is "1 2 3 / 8 _ 4 / 7 6 5". Find the '
         'number of misplaced tiles and the Manhattan sum.',
         'The misplaced tiles are 2, 8, 1 and 6: count 4. Manhattan: 2 is one column away (1), 8 is two squares away (2), '
         '1 is one square away (1), 6 is one square away (1); 3, 4, 5 and 7 are in place. Total '
         '<span class="m">1 + 2 + 1 + 1 = 5</span>. The Manhattan sum is larger than the misplaced count (5 &gt; 4) and does '
         'not exceed the true cost; both are admissible, but Manhattan is more informative.'),
        ('For a burglar alarm, P(burglar) = 0.01; the alarm sounds with probability 0.95 if there is a burglar and 0.05 '
         'if there is none. What is the probability of a burglary when the alarm sounds? Compare with your intuition.',
         '<span class="m">P(alarm) = 0.95 · 0.01 + 0.05 · 0.99 = 0.0095 + 0.0495 = 0.059</span>. '
         '<span class="m">P(burglar | alarm) = 0.0095 / 0.059 ≈ 0.16</span>. Although the alarm is 95% sensitive, the '
         'event is so rare that there is a burglar only about one time in six.'),
        ('The probability of rain is 0.3. Taking an umbrella has utility 0 in rain and −1 without rain (the nuisance of '
         'carrying it). Not taking it has utility −10 in rain and 0 without. Which is chosen? Above which probability of '
         'rain is taking the umbrella worthwhile?',
         '<span class="m">EU(take) = −1 · 0.7 = −0.7</span>; <span class="m">EU(leave) = −10 · 0.3 = −3</span>. '
         'The umbrella is taken. They are equal when <span class="m">10p = 1 − p</span>, that is '
         '<span class="m">p = 1/11 ≈ 0.09</span>; above that probability, taking it is better.'),
    ],
    ileri=[
        'S. Russell and P. Norvig, <em>Artificial Intelligence: A Modern Approach</em> (4th ed., 2020): presents the agent '
        'framework, search and probabilistic reasoning at the level closest to a course; the agent and PEAS vocabulary '
        'of these notes comes from it.',
        'D. Poole and A. Mackworth, <em>Artificial Intelligence: Foundations of Computational Agents</em> (3rd ed., 2023): '
        'covers the same topics from an agent point of view with many worked examples.',
        'N. Nilsson, <em>The Quest for Artificial Intelligence</em> (2010): a readable account of the history of the '
        'field and where its ideas came from.',
    ],
)
