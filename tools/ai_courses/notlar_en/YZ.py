# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 2 lecture notes, Artificial Intelligence: intelligent agents and rationality, A* search in a state space, decisions under uncertainty.',
    lead=('When we tell a warehouse robot to go from shelf A to shelf B, it has a map, a goal and hundreds of possible '
          'routes. We do not draw the route for it; the robot chooses one itself. Artificial intelligence is the course about that '
          'choice: designing an <em>agent</em> that perceives its environment and finds the action that best serves '
          'its goal. Sometimes the choice comes from searching through paths, sometimes from logical inference, and '
          'sometimes from computing probabilities on the basis of incomplete information. These notes introduce the course and work '
          'through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Agent and environment', 'Describe a problem in terms of its sensors, actuators, environment and performance measure, and '
                                  'classify an environment by properties such as observability and determinism.'),
        ('Rationality', 'Compute how well a simple agent performs under a given measure, and use the measure to compare two agents.'),
        ('Search', 'Trace breadth-first search and A* by hand on a small graph, and check whether a heuristic function is '
                   'admissible.'),
        ('Uncertainty', 'Update a belief in light of a new observation using Bayes\' rule, and choose the action with the '
                        'highest expected utility.'),
        ('Where the course fits', 'Explain what distinguishes artificial intelligence from machine learning, expert systems, '
                                'optimization and multi-agent systems.'),
    ],
    giris=[
        'An AI course does not teach a single algorithm. It teaches a point of view: intelligent behavior seen as a loop '
        'between an <em>agent</em> and its environment. The agent perceives, chooses an action on the basis of what it knows, '
        'carries it out, and the environment changes in response. The rest of the course is a catalog of what can lie behind the word '
        '"chooses": searching through states systematically, deriving conclusions from rules, reasoning with probabilities, or '
        'constructing a sequence of actions.',
        'This view has two important consequences. First, "intelligent" is defined relative to a measure: an agent is rational if it tries '
        'to maximize the performance measure it has been given, and whether it thinks like a human is a secondary question. '
        'Second, the agent framework describes very different problems in a single language. A chess engine, a route '
        'planner and a diagnosis system are all agents that choose actions based on what they perceive; only their '
        'environments and measures differ.',
        ('h3', 'Every problem starts with an environment'),
        'Before picking an algorithm for a problem, we examine its environment. Can the agent see all of it? Is the '
        'outcome of an action certain, or does it depend on chance? Does the environment change while the agent is '
        'deliberating? The answers determine which technique will work: in a fully observable, deterministic environment, search '
        'is enough, while a partially observable or random one calls for probability. The three core sections below follow '
        'this order: first the agent and its measure, then search, then uncertainty.',
    ],
    cekirdek=[
        dict(baslik='Intelligent agents and rationality', govde=[
            'An agent is anything that perceives its environment through <em>sensors</em> and acts upon it through '
            '<em>actuators</em>. Its behavior is described by an <em>agent function</em>, which maps the sequence of percepts received so '
            'far to an action. A common template for describing an agent is PEAS: performance measure, '
            'environment, actuators, sensors.',
            ('tanim', 'Rational agent', 'For each percept sequence, a rational agent selects the action that <strong>maximizes the expected value of its performance measure</strong>, given everything it has perceived so far. '
             'Rationality does not mean being omniscient or never making mistakes; it means making the best use of the '
             'information available.'),
            ('tablo', ['Element', 'Robot vacuum example'],
             [['Performance measure', 'number of clean squares at the end of each step'],
              ['Environment', 'a two-square room (A and B), each square dirty or clean'],
              ['Actuators', 'suck, move to the other square'],
              ['Sensors', 'which square it is in and whether that square is dirty']]),
            ('ornek', 'Comparing three agents by a measure', '<p>The room has two squares. The robot starts in '
             '<strong>A</strong>, and both squares are dirty. The run lasts four time steps, and at the end of each step we count '
             'the clean squares. We try three agents:</p>'
             '<ol class="nt-steps">'
             '<li><strong>Reflex agent:</strong> sucks if its square is dirty and otherwise moves to the other square. '
             'Step 1: sucks A, 1 clean square. Step 2: moves to B, still 1 clean. Step 3: sucks B, 2 clean. '
             'Step 4: moves to A, 2 clean. Total <span class="m">1 + 1 + 2 + 2 = 6</span>.</li>'
             '<li><strong>Always-suck agent:</strong> never moves and keeps sucking A, so there is 1 clean square at every step. '
             'Total <span class="m">4 × 1 = 4</span>.</li>'
             '<li><strong>Always-move agent:</strong> never sucks, so there are always 0 clean squares. Total <span class="m">0</span>.</li></ol>'
             '<p>Under this measure the ranking is reflex (6), always-suck (4), always-move (0). A simple rule is rational '
             'if it serves the measure well, but the same rule may score differently in another environment, such as '
             'a room where dirt keeps reappearing. An agent is always judged together with its environment.</p>'),
            'The properties of the environment tell us how sophisticated the agent needs to be. The table compares two environments on four '
            'commonly asked questions.',
            ('tablo', ['Property', 'Chess', 'Driving a taxi'],
             [['Is the environment fully observable?', 'yes, the whole board is visible', 'no, other drivers\' intentions are hidden'],
              ['Is the outcome of an action certain?', 'yes', 'no, traffic and road conditions are random'],
              ['Does the environment change while the agent thinks?', 'no (without a clock)', 'yes, traffic keeps moving'],
              ['Are the states discrete?', 'yes', 'no, position and speed are continuous']]),
            'This is why chess lends itself to search, while driving a taxi requires perception, prediction and probability. The '
            'course is ordered the same way: fully observable, deterministic environments first, uncertainty afterwards.',
            ('hata', '<p>Choosing a performance measure that rewards what is easy to measure rather than what we actually want. '
             'If the robot above is scored on "amount of dirt sucked up", a robot that dumps the dirt and sucks it up again earns '
             'the highest score while the room never gets clean. The measure should reward the desired state of the '
             'environment (clean squares), not a particular behavior of the agent.</p>'),
        ]),
        dict(baslik='State-space search and A*', govde=[
            'When the environment is fully observable and actions have certain outcomes, the agent can work out the result in its '
            'head before acting. The problem is formulated as a <em>state space</em>: an initial state, the actions available in each state '
            'together with their costs, and a goal test. A solution is a sequence of actions leading from the start to the goal, and search '
            'finds it by expanding states systematically. Uninformed search has no idea how far away the goal is. Breadth-first search (BFS) looks at the states one action from the start, then those two actions away, then three, and so finds the path with the fewest actions. Uniform-cost search always expands the state that is cheapest to reach from the start, and finds the cheapest path. <strong>A*</strong> additionally '
            'uses a heuristic function that estimates how far away the goal still is.',
            ('tanim', 'A* search', 'For each node we compute <span class="m">f(n) = g(n) + h(n)</span>, where '
             '<span class="m">g(n)</span> is the cost of the path so far from the start to n and <span class="m">h(n)</span> is an '
             'estimate of the remaining cost from n to the goal. At every step, the node with the smallest '
             '<span class="m">f</span> is expanded. If <span class="m">h</span> never overestimates the true cost '
             '(that is, if it is <em>admissible</em>) and a node is reopened when a cheaper path to it turns up, '
             'A* finds the cheapest path.'),
            ('ornek', 'A* on a four-node graph', '<p>The edge costs are S–A 1, S–B 4, A–B 2, A–G 12 and B–G 5, with start S and goal G. '
             'The heuristic values are <span class="m">h(S) = 7, h(A) = 6, h(B) = 5, h(G) = 0</span>. The true remaining costs are '
             '8 from S, 7 from A and 5 from B; no h value exceeds them, so h is admissible.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Expand S</strong> (<span class="m">f = 0 + 7 = 7</span>). Its neighbors are A, with '
             '<span class="m">g = 1, f = 1 + 6 = 7</span>, and B, with <span class="m">g = 4, f = 4 + 5 = 9</span>.</li>'
             '<li><strong>Expand A</strong> (smallest f = 7). Reaching B via A is cheaper: '
             '<span class="m">g = 1 + 2 = 3</span>, so <span class="m">f = 3 + 5 = 8</span>. '
             'G gets <span class="m">g = 1 + 12 = 13, f = 13</span>.</li>'
             '<li><strong>Expand B</strong> (<span class="m">f = 8</span>). Reaching G via B gives '
             '<span class="m">g = 3 + 5 = 8, f = 8</span>, an improvement on the earlier 13.</li>'
             '<li><strong>Expand G</strong> (<span class="m">f = 8</span>): the goal has been reached. The path is '
             'S → A → B → G, with cost <span class="m">8</span>.</li></ol>'
             '<p>Compare the alternatives. BFS looks for the fewest actions: S → A → G (cost 13) and S → B → G (cost 9) have two '
             'actions each, while the cheapest path (8) has three, so BFS prefers the others; if it expands A before B, it returns the path of cost 13. Greedy search, which looks only '
             'at <span class="m">h</span>, chooses B after S because its h is smaller, and reaches G at cost 9. A* adds g '
             'and h together and finds the cheapest path, of cost 8.</p>'),
            ('h3', 'How is a heuristic chosen?'),
            'A good h is close to the true cost but never above it. For a robot moving one cell at a time in four directions on a grid, the Manhattan distance (row difference + column difference) is an admissible estimate, because obstacles can only make the path longer. In the 8-puzzle, eight tiles on a 3 × 3 board are slid into the empty square until they reach a target arrangement; there we add up each tile\'s Manhattan distance from its goal square. The closer h is to the true cost, '
            'the fewer nodes A* has to expand; if h is always 0, A* reduces to uniform-cost search.',
            ('hata', '<p>Choosing a generous heuristic in the hope that it is "a better estimate". In the graph above, if '
             '<span class="m">h(B)</span> is set to 12 instead of 5, B\'s f becomes 15. After A is expanded, G, with '
             '<span class="m">f = 13</span>, is expanded before B (<span class="m">f = 3 + 12 = 15</span>), and A* returns '
             'the path of cost 13 even though the cheapest costs 8. A heuristic that overestimates the true cost can make the search miss the '
             'cheapest path.</p>'),
        ]),
        dict(baslik='Decisions under uncertainty', govde=[
            'In real environments, sensors are noisy and the full state is hidden. All the agent can maintain is a <em>belief</em>, '
            'a probability distribution over the possible states. When a new observation arrives, the belief is updated with '
            '<strong>Bayes\' rule</strong>, and the agent then chooses an action by weighing the utilities of its possible outcomes.',
            ('tanim', 'Bayes\' rule and expected utility', '<p><span class="m">P(H | E) = P(E | H) · P(H) / P(E)</span>, '
             'where H is a hypothesis (for example "there is an obstacle ahead") and E is the observation (the evidence). The '
             '<strong>expected utility</strong> of an action is the sum, over all outcomes, of each outcome\'s utility multiplied by its probability: '
             '<span class="m">EU(a) = Σ P(s) · U(s, a)</span>. A rational agent chooses the action with the '
             'largest EU.</p>'),
            ('ornek', 'A robot sensing an obstacle', '<p>The probability that there is an obstacle in front of a robot is '
             '<span class="m">P(O) = 0.2</span>. The front sensor raises an alarm 90% of the time when an obstacle is present '
             'and 10% of the time when there is none. The alarm goes off. (The values are illustrative.)</p>'
             '<ol class="nt-steps">'
             '<li><strong>Probability of an alarm.</strong> <span class="m">P(alarm) = 0.9 · 0.2 + 0.1 · 0.8 = '
             '0.18 + 0.08 = 0.26</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">P(O | alarm) = 0.18 / 0.26 ≈ 0.69</span>, so '
             'the belief has risen from 0.20 to 0.69.</li>'
             '<li><strong>Utilities.</strong> Braking costs 1 unit if there is no obstacle (an unnecessary stop) and 0 if '
             'there is one. Carrying on costs 100 units if there is an obstacle (a collision) and 0 if there is none.</li>'
             '<li><strong>Expected utilities.</strong> <span class="m">EU(brake) = −1 · 0.31 ≈ −0.31</span> and '
             '<span class="m">EU(continue) = −100 · 0.692 ≈ −69.2</span>, so the robot brakes.</li>'
             '<li><strong>A second alarm.</strong> After the first alarm the odds (the probability of an obstacle divided by the probability of none) are 0.18/0.08 = 2.25. An alarm is 90/10 = 9 times as likely with an obstacle as without one, so if the errors of the two alarms are independent, the second alarm multiplies the odds by 9: 2.25 × 9 = 20.25, and <span class="m">P(O) = 20.25/21.25 ≈ 0.95</span>.</li></ol>'
             '<p>Braking is the right decision even when the belief is low. The two losses are equal when <span class="m">100p = 1 − p</span>; carrying on is better only if '
             '<span class="m">P(O) &lt; 1/101 ≈ 0.01</span>. Because a collision is so costly, the robot slows down even '
             'when it is unsure whether there is an obstacle.</p>'),
            'Three ideas come together here: an observation changes the belief, utility evaluates the outcomes, and a rational '
            'agent weighs the two together. The same framework extends to Bayesian networks, Markov decision processes and '
            'reinforcement learning.',
            ('hata', '<p>Treating the obstacle as certain as soon as the alarm sounds, or reasoning that "the alarm is 90% accurate, so '
             'there is a 90% chance of an obstacle". The 90% is <span class="m">P(alarm | obstacle)</span>, not '
             '<span class="m">P(obstacle | alarm)</span>, and the difference between the two comes from the prior. Here the prior was '
             '0.2, which gives 0.69; if obstacles were very rare, the same alarm would justify much less confidence.</p>'),
        ]),
    ],
    ozet=[
        'Artificial intelligence studies agents that perceive an environment and choose actions. An agent is described '
        'by PEAS: performance measure, environment, actuators, sensors.',
        'A rational agent chooses the action that maximizes the expected value of its performance measure, given what it '
        'knows. If the measure is chosen badly, the agent will do the wrong thing well.',
        'In fully observable, deterministic environments, a problem is formulated as a state space. BFS finds the path with '
        'the fewest actions, uniform-cost search finds the cheapest, and A* focuses the search with a heuristic function.',
        'If the heuristic never exceeds the true cost (that is, it is admissible), A* returns the cheapest path; otherwise the '
        'path it returns may not be the cheapest.',
        'Under uncertainty, an agent updates its belief with Bayes\' rule and chooses the action with the highest expected '
        'utility. The prior and the costs of actions matter as much as the observation itself.',
    ],
    sorular=[
        ('Write a PEAS description of a garden-watering robot and classify its environment on four properties '
         '(observable, deterministic, discrete, changing while the agent thinks).',
         'Performance measure: how long the soil moisture stays within the desired range, and how much water is used. Actuators: valve, wheels. '
         'Sensors: moisture and rain sensors, position. Environment: since it depends on rain and sunshine, it is partially '
         'observable, random and continuous, and it changes while the agent is thinking.'),
        ('A reflex agent ("if dirty, suck; otherwise move to the other square") starts in square B of a two-square room, where B is '
         'clean and A is dirty. Count the clean squares at each of four steps. What is the total?',
         'Step 1: B is clean, so it moves to A; 1 clean square (B). Step 2: A is dirty, so it sucks; 2 clean. Step 3: A is clean, so it '
         'moves to B; 2 clean. Step 4: it moves to A; 2 clean. Total <span class="m">1 + 2 + 2 + 2 = 7</span>.'),
        ('In a tree where every state has 3 actions, the goal lies at depth 4. In the worst case, how many nodes does BFS generate?',
         'The numbers of nodes at depths 0 to 4 are 1, 3, 9, 27 and 81, for a total of <span class="m">1 + 3 + 9 + 27 + 81 = 121</span>. '
         'This grows exponentially with depth: at depth 8 the total is 9841, which is why heuristic search is needed.'),
        ('In the 8-puzzle, the start state is "2 8 3 / 1 6 4 / 7 _ 5" (rows are separated by /, and _ is the empty square) and the goal is "1 2 3 / 8 _ 4 / 7 6 5". Find the '
         'number of misplaced tiles and the Manhattan sum.',
         'The misplaced tiles are 2, 8, 1 and 6, so the count is 4. For the Manhattan sum, 2 is one column away (1), 8 is two squares away (2), '
         '1 is one square away (1) and 6 is one square away (1), while 3, 4, 5 and 7 are already in place. The total is '
         '<span class="m">1 + 2 + 1 + 1 = 5</span>. The Manhattan sum is larger than the misplaced-tile count (5 &gt; 4) and still does '
         'not exceed the true cost; both heuristics are admissible, but Manhattan is more informative.'),
        ('For a burglar alarm, P(burglar) = 0.01; the alarm goes off with probability 0.95 if there is a burglar and 0.05 '
         'if there is not. What is the probability of a burglary given that the alarm goes off? Compare the answer with your intuition.',
         '<span class="m">P(alarm) = 0.95 · 0.01 + 0.05 · 0.99 = 0.0095 + 0.0495 = 0.059</span>, so '
         '<span class="m">P(burglar | alarm) = 0.0095 / 0.059 ≈ 0.16</span>. Even though the alarm is 95% sensitive, burglaries '
         'are so rare that there is actually a burglar only about one time in six.'),
        ('The probability of rain is 0.3. Taking an umbrella has utility 0 if it rains and −1 if it does not (the nuisance of '
         'carrying it). Leaving it at home has utility −10 if it rains and 0 if it does not. Which option is chosen? Above what probability of '
         'rain is it worth taking the umbrella?',
         '<span class="m">EU(take) = −1 · 0.7 = −0.7</span> and <span class="m">EU(leave) = −10 · 0.3 = −3</span>, '
         'so the umbrella is taken. The two are equal when <span class="m">10p = 1 − p</span>, that is, '
         '<span class="m">p = 1/11 ≈ 0.09</span>; above that probability, taking it is the better choice.'),
    ],
    ileri=[
        'S. Russell and P. Norvig, <em>Artificial Intelligence: A Modern Approach</em> (4th ed., 2020): covers the agent '
        'framework, search and probabilistic reasoning at the level closest to this course; the agent and PEAS vocabulary '
        'in these notes comes from it.',
        'D. Poole and A. Mackworth, <em>Artificial Intelligence: Foundations of Computational Agents</em> (3rd ed., 2023): '
        'treats the same topics from an agent perspective, with many worked examples.',
        'N. Nilsson, <em>The Quest for Artificial Intelligence</em> (2010): a readable history of the '
        'field and of where its ideas came from.',
    ],
)
