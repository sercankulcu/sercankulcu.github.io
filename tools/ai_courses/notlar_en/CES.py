# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 14 lecture notes: the question, history and core concepts of '
             'Multi-Agent Systems; Nash equilibrium, task allocation and auctions, emergent behavior; worked examples, '
             'overlaps and differences with neighboring courses.'),
    lead=('Two drivers meet on a narrow road. Both want to get through and neither knows what the other will do; if both '
          'go they collide, and if both wait they lose time. Each driver\'s best move depends on the other\'s move. '
          'Multi-agent systems is the course about situations like this: what happens when several autonomous decision '
          'makers share one environment, how they can reach agreement, and how simple rules produce a collective order. '
          'These notes introduce the course and work through its three core ideas with small examples you can compute '
          'by hand.'),
    ciktilar=[
        ('Agents and environment', 'Describe a system as autonomous agents, their goals and their interactions; tell a '
                                   'single-agent problem from a multi-agent one.'),
        ('Nash equilibrium', 'Find the Nash equilibrium of a two-player payoff matrix by marking best responses, and '
                             'interpret the prisoner\'s dilemma.'),
        ('Auctions and task allocation', 'Run a Contract Net allocation by hand; show why bidding one\'s true value is '
                                         'best in a second-price auction.'),
        ('Emergent behavior', 'Follow a simple agent-based simulation step by step and explain how small preferences '
                              'can produce a large collective outcome.'),
        ('Place of the course', 'State what separates multi-agent systems from artificial intelligence, reinforcement '
                                'learning, robotics and evolutionary computation.'),
    ],
    giris=[
        'In a single-agent problem the world is taken as fixed from the decision maker\'s point of view: the agent picks '
        'an action and the environment responds. In a multi-agent problem part of the environment is other decision '
        'makers with goals of their own. The value of one agent\'s action therefore cannot be defined alone; it depends '
        'on what the others choose. In an aisle where a hundred warehouse robots work, every robot is part of every '
        'other robot\'s environment.',
        'The course draws three questions from this. When the agents\' interests conflict, what is a reasonable outcome? '
        '(game theory, Nash equilibrium.) How is work divided without a central manager? (communication protocols, task '
        'allocation, auctions.) When every agent follows only a local rule, what does the collective behavior look like? '
        '(agent-based simulation, emergent behavior.) The three core sections below take these questions in turn.',
        ('h3', 'What does autonomy mean?'),
        'Three properties are asked of a piece of software before it is called an agent: it perceives its environment and '
        'reacts to it, it can start goal-directed action on its own, and it can interact with other agents. Two threads '
        'on one computer are not agents in this sense: both serve one goal of one programmer. Agents may have conflicting '
        'goals, and none of them may look into the internal state of the others; they learn what the others know through '
        'messages.',
    ],
    cekirdek=[
        dict(baslik='Game theory and Nash equilibrium', govde=[
            'When an agent\'s reward also depends on the others\' choices, the situation is written as a <em>game</em>. For '
            'two agents, the actions each can choose (<em>strategies</em>) and the rewards of every pair of actions are '
            'collected in a <strong>payoff matrix</strong>. An agent\'s <em>best response</em> is the strategy that '
            'maximizes its own reward when the other\'s choice is held fixed.',
            ('tanim', 'Nash equilibrium', '<p>A combination of strategies is a Nash equilibrium if each agent\'s strategy is '
             'a best response to the others\' strategies. Put differently, no agent can gain by changing its strategy '
             'alone while the others stay put.</p>'),
            ('ornek', 'The prisoner\'s dilemma', '<p>Two agents either cooperate (C) or defect (D). Each cell holds the '
             'pair (reward of agent 1, reward of agent 2); larger is better (the values are illustrative).</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th></th><th>Agent 2 C</th><th>Agent 2 D</th>'
             '</tr></thead><tbody><tr><td><strong>Agent 1 C</strong></td><td>(3, 3)</td><td>(0, 5)</td></tr>'
             '<tr><td><strong>Agent 1 D</strong></td><td>(5, 0)</td><td>(1, 1)</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Agent 1\'s best response.</strong> If agent 2 plays C, agent 1 gets 3 with C and 5 with D: D is '
             'better. If agent 2 plays D, agent 1 gets 0 with C and 1 with D: D is better again. Whatever the other does, '
             'D dominates.</li>'
             '<li><strong>Agent 2\'s best response.</strong> The table is symmetric, so the same holds: D is better in '
             'every case.</li>'
             '<li><strong>Equilibrium.</strong> The only Nash equilibrium is (D, D) with rewards (1, 1). An agent that '
             'switches back to C alone gets 0 instead of 1.</li>'
             '<li><strong>Reading.</strong> The reward (3, 3) of (C, C) is better for both agents but is not an '
             'equilibrium: there each agent can switch to D alone and get 5 instead of 3.</li></ol>'
             '<p>Individually rational choices lead to an outcome that is bad for everyone.</p>'),
            'The prisoner\'s dilemma shows why multi-agent systems need <em>rule design</em>: if the reward structure left '
            'to the agents does not produce a good collective outcome, the way to improve the outcome is to change the '
            'rewards (penalties, repeated interaction, agreements).',
            ('h3', 'Mixed strategies'),
            'Not every game has a pure equilibrium, and some have several. Then agents can choose their actions at random. '
            'Think of the two drivers on the narrow road: each chooses G (go) or W (wait). The payoffs (driver 1, driver 2) '
            'are (−10, −10) for (G, G), a collision; (2, 0) for (G, W); (0, 2) for (W, G); and (−1, −1) for (W, W), lost '
            'time. (G, W) and (W, G) are two pure equilibria, but two symmetric drivers cannot tell which one to pick. '
            'If driver 2 goes with probability <span class="m">q</span>, driver 1 expects '
            '<span class="m">−10q + 2(1 − q) = 2 − 12q</span> from G and <span class="m">0·q − 1·(1 − q) = −1 + q</span> '
            'from W. At the value that leaves driver 1 indifferent the two are equal: '
            '<span class="m">2 − 12q = −1 + q</span>, so <span class="m">q = 3/13 ≈ 0.23</span>. By symmetry, if both '
            'drivers go with probability 3/13 this is a mixed equilibrium. The expected payoff is '
            '<span class="m">−1 + 3/13 = −10/13 ≈ −0.77</span>, and the probability of a collision is '
            '<span class="m">(3/13)<sup>2</sup> = 9/169 ≈ 0.05</span>.',
            ('hata', '<p>Thinking that a Nash equilibrium is the best outcome for society. An equilibrium only says that '
             '"nobody wants to deviate alone." In the prisoner\'s dilemma the equilibrium is (1, 1) while the best joint '
             'outcome is (3, 3); the equilibrium and the outcome with the largest total reward are often different.</p>'),
        ]),
        dict(baslik='Task allocation and auctions', govde=[
            'How do we distribute jobs among agents without a central planner? One answer is to announce the job by message '
            'and collect bids. In the <strong>Contract Net</strong> protocol the agent that has a job takes the '
            '"manager" role and goes through three steps: (1) it announces the job; (2) interested agents send their costs '
            'as bids; (3) it awards the job to the lowest bidder. What a bid means depends on the application; for a '
            'warehouse robot it is usually the extra distance.',
            ('ornek', 'Two jobs, two robots', '<p>In a straight corridor R1 is at position 0 and R2 at position 10. Jobs '
             'arrive one after another: job A at position 4, job B at position 8. A bid is the distance from the robot\'s '
             'current last position to the job (the bids happen not to tie in this example).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Announcement of A.</strong> R1 bids <span class="m">|0 − 4| = 4</span>, R2 bids '
             '<span class="m">|10 − 4| = 6</span>. The lowest bid is R1\'s: A goes to R1, whose planned last position '
             'becomes 4.</li>'
             '<li><strong>Announcement of B.</strong> R1 now counts as being at 4: its bid is '
             '<span class="m">|4 − 8| = 4</span>. R2 is still at 10: <span class="m">|10 − 8| = 2</span>. B goes to '
             'R2.</li>'
             '<li><strong>Total.</strong> Distance <span class="m">4 + 2 = 6</span>.</li>'
             '<li><strong>Comparison.</strong> Count the four assignments: R1 does both, 0→4→8, gives 8; R2 does both, '
             '10→8→4, gives <span class="m">2 + 4 = 6</span>; R1 takes A and R2 takes B gives 4 + 2 = 6; R1 takes B and '
             'R2 takes A gives 8 + 6 = 14. The best total is 6, and the auction reached it. In larger problems this '
             'sequential auction does not guarantee the best solution, but it works without central information.</li></ol>'),
            'Agents with conflicting interests may try to hide their true values. <strong>Auctions</strong> aim to design '
            'the rule so that giving the true information is in the agent\'s own interest. This idea is called '
            '<em>mechanism design</em>.',
            ('h3', 'The sealed-bid second-price auction'),
            'Everyone submits a sealed bid; the highest bidder wins but pays the <strong>second-highest bid</strong>. If '
            'the true value you place on the item is <span class="m">v</span> and the price you pay is '
            '<span class="m">p</span>, your gain is <span class="m">v − p</span> if you win and 0 if you lose.',
            ('ornek', 'Three bidders', '<p>The bidders\' values for the item are 10, 7 and 4. If all bid their true '
             'values:</p>'
             '<ol class="nt-steps">'
             '<li><strong>Outcome.</strong> The bidder with value 10 wins and pays 7, the second-highest bid. The gain is '
             '<span class="m">10 − 7 = 3</span>.</li>'
             '<li><strong>Bidding less.</strong> If the bidder with value 10 bids 6, it loses to 7 and gains 0: it '
             'lost out.</li>'
             '<li><strong>Bidding more.</strong> Bidding 12 still pays 7 and still gains 3: nothing is gained.</li>'
             '<li><strong>Someone else deviating.</strong> If the bidder with value 7 bids 11, it wins but pays 10: '
             '<span class="m">7 − 10 = −3</span>. Deviating hurts.</li></ol>'
             '<p>The general reason: the threshold for winning and for the price is the highest other bid (m). If your '
             'value is above m, the honest bid wins; an inflated bid pays the same price. If your value is below m, the '
             'honest bid loses; a bid that would win costs more than the item is worth to you. So bidding the true value '
             'is a dominant strategy.</p>'),
            ('hata', '<p>Thinking that the same holds in a first-price auction. There the winner pays its own bid. If a '
             'bidder with value 10 knows the highest rival bid is 7, an honest bid gains '
             '<span class="m">10 − 10 = 0</span>, while a bid of 8 gains 2. In first-price auctions agents shade their '
             'bids below their true values.</p>'),
        ]),
        dict(baslik='Emergent behavior and agent-based simulation', govde=[
            'In some systems it is hard to derive the collective behavior by calculation but easy to observe it by writing '
            'the agents\' rules and running them. This is called <strong>agent-based simulation</strong>. Unexpected '
            'collective patterns are called <em>emergent behavior</em>: an order that none of the rules states but that '
            'arises from the interaction.',
            ('tanim', 'The Schelling segregation model', '<p>Agents are of two types (X and O) arranged on a line; some '
             'cells are empty. An agent is happy if at least half of its <em>occupied</em> neighbors (the cell to the left '
             'and the cell to the right) are of its own type; with no neighbors it is also happy. An unhappy agent moves '
             'to the first empty cell where it would be happy.</p>'),
            ('ornek', 'Blocks in three moves', '<p>The line has 10 cells ("." is an empty cell): '
             '<span class="m">OOXOX.XOX.</span>. At each step the leftmost unhappy agent moves.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Start.</strong> The O\'s in cells 0 and 1 are happy (cell 1\'s neighbors are O and X, so 1/2). '
             'The other six agents have no occupied neighbor of their own type and are all unhappy. The share of '
             'same-type neighbors is <span class="m">2/12 ≈ 0.17</span>.</li>'
             '<li><strong>Move 1.</strong> The X in cell 2 goes to cell 5, the first empty cell where it is happy: '
             '<span class="m">OO.OXXXOX.</span>.</li>'
             '<li><strong>Move 2.</strong> The only occupied neighbor of the O in cell 3 is an X; it moves to cell 2: '
             '<span class="m">OOO.XXXOX.</span>.</li>'
             '<li><strong>Move 3.</strong> Both neighbors of the O in cell 7 are X; it moves to cell 3: '
             '<span class="m">OOOOXXX.X.</span>. Now everyone is happy (cell 8 has no occupied neighbor).</li>'
             '<li><strong>Result.</strong> The share of same-type neighbors is <span class="m">10/12 ≈ 0.83</span>: the '
             'line has separated into two blocks.</li></ol>'
             '<p>Although each agent found "half and half" good enough, the collective outcome is almost complete '
             'separation. No rule asks for separation.</p>'),
            'Schelling\'s finding is the basic lesson of emergent behavior: reading a collective pattern off individual '
            'intentions is misleading. The same approach is used to simulate the flocking of birds (boids), traffic jams and '
            'the spread of epidemics. The results of a simulation, however, depend on the assumptions in the rules and the '
            'starting state; to see the outcome one runs it from many random starts.',
            ('hata', '<p>Assuming that when we see a collective pattern, every agent wanted that pattern. In the line above '
             'no agent wanted separation; each only said "at least half of my neighbors should be my type." The '
             'separation arose from the sum of local rules, without any order from a center. A simulation is for showing '
             'which rules can produce which outcomes, not for predicting a real city.</p>'),
        ]),
    ],
    ozet=[
        'In multi-agent systems the value of an agent\'s action depends on the others\' choices, so the course treats game '
        'theory, communication and coordination together.',
        'At a Nash equilibrium no agent gains by changing strategy alone; in the prisoner\'s dilemma the equilibrium is '
        '(1, 1) although the best joint outcome is (3, 3).',
        'Contract Net distributes work without a center through announcement, bids and award; a sequential auction does not '
        'guarantee the best solution.',
        'In a sealed-bid second-price auction bidding the true value is a dominant strategy; in a first-price auction it '
        'is not.',
        'Simple local rules can produce unexpected collective patterns (the Schelling model); a simulation is for showing '
        'this, not for predicting a real system exactly.',
    ],
    sorular=[
        ('In a stag hunt the payoffs (agent 1, agent 2) are (4, 4) for (S, S), (0, 3) for (S, H), (3, 0) for (H, S) and '
         '(3, 3) for (H, H), where S is hunting stag and H is hunting hare. Find the pure Nash equilibria.',
         'Check a unilateral deviation in each cell. (S, S): deviating gives 3 instead of 4, so it is an equilibrium. '
         '(H, H): deviating gives 0 instead of 3, an equilibrium. (S, H): agent 1 gets 0 with S and would get 3 with H, '
         'so it is not one; (H, S) fails for the same reason. There are two pure equilibria: (S, S) is better for both, '
         'while (H, H) carries no risk. Which one is chosen depends on communication and trust.'),
        ('Three bidders with values 12, 9 and 5 bid their true values in a sealed-bid second-price auction. Who wins, what '
         'does the winner pay and what is its gain? What would have happened if the bidder with value 9 had bid 13?',
         'The bidder with value 12 wins and pays 9; its gain is <span class="m">12 − 9 = 3</span>. If the bidder with '
         'value 9 had bid 13 it would have won but paid 12: gain <span class="m">9 − 12 = −3</span>. Deviating would '
         'have hurt.'),
        ('R1 is at position 2 and R2 at position 9. A job is announced first at position 5 and then a second job at '
         'position 8. A bid is the distance from the robot\'s planned last position. Who gets the jobs and what is the '
         'total distance?',
         'First job: R1 bids <span class="m">|2 − 5| = 3</span>, R2 bids <span class="m">|9 − 5| = 4</span>; R1 wins and '
         'now counts as being at 5. Second job: R1 bids <span class="m">|5 − 8| = 3</span>, R2 bids '
         '<span class="m">|9 − 8| = 1</span>; R2 wins. Total distance <span class="m">3 + 1 = 4</span>.'),
        ('In the narrow-road game the payoffs are (−10, −10) for (G, G), (2, 0) for (G, W), (0, 2) for (W, G) and (−1, −1) '
         'for (W, W). If we change the payoff of (G, G) to (−6, −6), what is the probability q of going in the mixed '
         'equilibrium?',
         'For driver 1, G gives <span class="m">−6q + 2(1 − q) = 2 − 8q</span> and W gives <span class="m">−1 + q</span>. '
         'Setting them equal: <span class="m">2 − 8q = −1 + q</span>, <span class="m">3 = 9q</span>, '
         '<span class="m">q = 1/3</span>. Because a collision is cheaper, drivers go more often (1/3 instead of 3/13).'),
        ('On the line <span class="m">XOOX.XO</span> ("." is empty; the neighbors are the occupied cells to the left and '
         'right), how many agents are unhappy? Compute the share of same-type neighbors.',
         'Count cells from 0. Cell 0, X: its neighbor is O, unhappy. Cell 1, O: neighbors X and O, 1/2, happy. Cell 2, '
         'O: neighbors O and X, happy. Cell 3, X: its occupied neighbor is O, unhappy. Cell 5, X: its occupied neighbor '
         'is O, unhappy. Cell 6, O: its neighbor is X, unhappy. Four agents are unhappy. Same-type neighbors number 2 '
         'out of 8 in total; the share is <span class="m">2/8 = 0.25</span>.'),
        ('In reinforcement learning with one agent, the environment\'s response is a fixed probability distribution. Why '
         'does this break in multi-agent reinforcement learning?',
         'The other agents also learn and change their strategies, so the environment one agent sees is not stationary: '
         'the same action gives different results at different times. Convergence guarantees for a single agent '
         'therefore do not carry over directly, and game-theoretic notions such as the Nash equilibrium come in.'),
    ],
    ileri=[
        'M. Wooldridge, <em>An Introduction to MultiAgent Systems</em> (2nd ed., 2009): covers agent architectures, '
        'communication, coordination and the basics of game theory together at textbook level.',
        'Y. Shoham and K. Leyton-Brown, <em>Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations</em> '
        '(2009): treats game theory, mechanism design and social choice from an algorithmic angle.',
        'T. C. Schelling, <em>Micromotives and Macrobehavior</em> (1978): the original account of the segregation model '
        'used in these notes.',
    ],
)
