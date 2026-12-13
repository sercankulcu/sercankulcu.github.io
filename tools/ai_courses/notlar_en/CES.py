# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 14 lecture notes: the question, history and core concepts of '
             'Multi-Agent Systems; Nash equilibrium, task allocation and auctions, emergent behavior; worked examples, '
             'overlaps and differences with neighboring courses.'),
    lead=('Two drivers meet on a narrow road. Both want to get through, and neither knows what the other will do: if '
          'both go, they collide; if both wait, they waste time. What each driver should do depends on what the other '
          'does. Multi-agent systems is the course that studies situations like this: what happens when several '
          'autonomous decision makers share an environment, how they can come to an agreement, and how simple rules give '
          'rise to collective order. '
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
        ('Where the course fits', 'State what separates multi-agent systems from artificial intelligence, reinforcement '
                                'learning, robotics and evolutionary computation.'),
    ],
    giris=[
        'In a single-agent problem the decision maker can treat the world as fixed: it picks an action and the '
        'environment responds. In a multi-agent problem, part of the environment consists of other decision makers with '
        'goals of their own, so the value of an agent\'s action cannot be judged in isolation; it depends on what the '
        'others choose. When a hundred robots share a warehouse aisle, each robot is part of every other robot\'s '
        'environment.',
        'Three questions follow from this, and they shape the course. If the agents\' interests conflict, what counts as '
        'a reasonable outcome? (Game theory, Nash equilibrium.) How can work be shared out without a central manager? '
        '(Communication protocols, task allocation, auctions.) And if each agent follows only a local rule, how does the '
        'group behave as a whole? (Agent-based simulation, emergent behavior.) The three core sections below take up '
        'these questions in turn.',
        ('h3', 'What does autonomy mean?'),
        'A piece of software is called an agent only if it has three properties: it perceives its environment and reacts '
        'to it, it can take goal-directed action on its own initiative, and it can interact with other agents. Two '
        'threads on the same computer are not agents in this sense, because both serve a single goal set by a single '
        'programmer. Agents may have conflicting goals, and none can inspect another\'s internal state; they find out '
        'what the others know only through messages.',
    ],
    cekirdek=[
        dict(baslik='Game theory and Nash equilibrium', govde=[
            'When an agent\'s reward depends on the others\' choices as well as its own, the situation is modeled as a '
            '<em>game</em>. With two agents, the actions open to each (their <em>strategies</em>) and the rewards for every '
            'pair of actions are collected in a <strong>payoff matrix</strong>. An agent\'s <em>best response</em> is the '
            'strategy that maximizes its own reward, taking the other agent\'s choice as given.',
            ('tanim', 'Nash equilibrium', '<p>A combination of strategies is a Nash equilibrium if each agent\'s strategy is '
             'a best response to the others\' strategies. In other words, no agent can do better by changing its own '
             'strategy while the others keep theirs.</p>'),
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
             '<li><strong>Interpretation.</strong> The outcome (C, C), with rewards (3, 3), is better for both agents, '
             'yet it is not an equilibrium: from there either agent can switch to D on its own and get 5 instead of 3.</li></ol>'
             '<p>Choices that are rational for each agent individually lead to an outcome that is bad for everyone.</p>'),
            'The prisoner\'s dilemma shows why multi-agent systems need <em>rule design</em>: if the rewards the agents face '
            'do not lead to a good collective outcome, the way to improve it is to change those rewards (through '
            'penalties, repeated interaction or agreements).',
            ('h3', 'Mixed strategies'),
            'Not every game has a pure equilibrium, and some have more than one. In such cases agents can choose their '
            'actions at random. Take the two drivers on the narrow road again: each chooses G (go) or W (wait). The payoffs (driver 1, driver 2) '
            'are (−10, −10) for (G, G), a collision; (2, 0) for (G, W); (0, 2) for (W, G); and (−1, −1) for (W, W), lost '
            'time. (G, W) and (W, G) are both pure equilibria, but two drivers in identical positions have no way of '
            'knowing which one to aim for. '
            'If driver 2 goes with probability <span class="m">q</span>, driver 1 expects '
            '<span class="m">−10q + 2(1 − q) = 2 − 12q</span> from G and <span class="m">0·q − 1·(1 − q) = −1 + q</span> '
            'from W. Driver 1 is indifferent between the two when they are equal: '
            '<span class="m">2 − 12q = −1 + q</span>, so <span class="m">q = 3/13 ≈ 0.23</span>. By symmetry, both '
            'drivers going with probability 3/13 is a mixed equilibrium. The expected payoff is '
            '<span class="m">−1 + 3/13 = −10/13 ≈ −0.77</span>, and the probability of a collision is '
            '<span class="m">(3/13)<sup>2</sup> = 9/169 ≈ 0.05</span>.',
            ('hata', '<p>Assuming that a Nash equilibrium is the best outcome for society. An equilibrium only says that '
             '"nobody wants to deviate alone." In the prisoner\'s dilemma the equilibrium is (1, 1) while the best joint '
             'outcome is (3, 3). The equilibrium and the outcome with the largest total reward often differ.</p>'),
        ]),
        dict(baslik='Task allocation and auctions', govde=[
            'How can jobs be shared among agents without a central planner? One answer is to announce each job in a '
            'message and collect bids. In the <strong>Contract Net</strong> protocol the agent with a job to give out acts '
            'as "manager" and goes through three steps: (1) it announces the job; (2) interested agents send their costs '
            'as bids; (3) it awards the job to the lowest bidder. What a bid means depends on the application; for a '
            'warehouse robot it is usually the extra distance.',
            ('ornek', 'Two jobs, two robots', '<p>In a straight corridor R1 is at position 0 and R2 at position 10. Jobs '
             'arrive one after another: job A at position 4, job B at position 8. A robot\'s bid is the distance from its '
             'planned last position to the job (no two bids happen to tie in this example).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Announcement of A.</strong> R1 bids <span class="m">|0 − 4| = 4</span>, R2 bids '
             '<span class="m">|10 − 4| = 6</span>. R1 has the lowest bid, so A goes to R1, whose planned last '
             'position becomes 4.</li>'
             '<li><strong>Announcement of B.</strong> R1 now counts as being at 4: its bid is '
             '<span class="m">|4 − 8| = 4</span>. R2 is still at 10: <span class="m">|10 − 8| = 2</span>. B goes to '
             'R2.</li>'
             '<li><strong>Total.</strong> Distance <span class="m">4 + 2 = 6</span>.</li>'
             '<li><strong>Comparison.</strong> There are four possible assignments: R1 does both, 0→4→8, gives 8; R2 does both, '
             '10→8→4, gives <span class="m">2 + 4 = 6</span>; R1 takes A and R2 takes B gives 4 + 2 = 6; R1 takes B and '
             'R2 takes A gives 8 + 6 = 14. The best total is 6, and the auction found it. In larger problems a '
             'sequential auction like this does not guarantee the best solution, but it needs no central information.</li></ol>'),
            'Agents with conflicting interests may try to conceal their true values. A well-designed '
            '<strong>auction</strong> sets its rules so that telling the truth is in each agent\'s own interest. Designing '
            'rules with this aim is called <em>mechanism design</em>.',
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
             '<p>The general argument: let m be the highest of the other bids; it decides both whether you win and what '
             'you pay. If your value is above m, an honest bid wins, and an inflated bid would win at the same price. If '
             'your value is below m, an honest bid loses, and any bid high enough to win would cost you more than the item '
             'is worth to you. Bidding your true value is therefore a dominant strategy.</p>'),
            ('hata', '<p>Thinking that the same holds in a first-price auction. There the winner pays its own bid. If a '
             'bidder with value 10 knows the highest rival bid is 7, an honest bid gains '
             '<span class="m">10 − 10 = 0</span>, while a bid of 8 gains 2. In first-price auctions agents shade their '
             'bids below their true values.</p>'),
        ]),
        dict(baslik='Emergent behavior and agent-based simulation', govde=[
            'In some systems the collective behavior is hard to derive by calculation but easy to observe by writing down '
            'the agents\' rules and running them. This approach is called <strong>agent-based simulation</strong>. '
            'Unexpected collective patterns that appear this way are called <em>emergent behavior</em>: an order that no '
            'rule states but that arises from the interactions.',
            ('tanim', 'The Schelling segregation model', '<p>Agents of two types (X and O) sit on a line, and some cells '
             'are empty. An agent is happy if at least half of its <em>occupied</em> neighbors (the cell to the left '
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
             '<p>Every agent was content with "half and half", yet the collective outcome is almost complete separation, '
             'even though no rule asks for it.</p>'),
            'Schelling\'s finding is the basic lesson of emergent behavior: inferring individual intentions from a '
            'collective pattern is misleading. The same approach is used to simulate the flocking of birds (boids), traffic jams and '
            'the spread of epidemics. The results of a simulation, however, depend on the assumptions built into the rules '
            'and on the starting state, so to see the typical outcome it is run from many random starts.',
            ('hata', '<p>Assuming that a collective pattern must be what every agent wanted. In the line above no agent '
             'wanted separation; each only asked that "at least half of my neighbors should be my type." The separation '
             'arose from the combined effect of local rules, with no central instruction. A simulation is for showing '
             'which rules can produce which outcomes, not for predicting a real city.</p>'),
        ]),
    ],
    ozet=[
        'In multi-agent systems the value of an agent\'s action depends on what the others choose, which is why the '
        'course treats game theory, communication and coordination together.',
        'At a Nash equilibrium no agent gains by changing strategy alone; in the prisoner\'s dilemma the equilibrium is '
        '(1, 1) although the best joint outcome is (3, 3).',
        'Contract Net shares out work without a central planner through announcement, bidding and award; a sequential '
        'auction does not guarantee the best solution.',
        'In a sealed-bid second-price auction bidding the true value is a dominant strategy; in a first-price auction it '
        'is not.',
        'Simple local rules can produce unexpected collective patterns (the Schelling model); a simulation is for showing '
        'this, not for predicting a real system exactly.',
    ],
    sorular=[
        ('In a stag hunt the payoffs (agent 1, agent 2) are (4, 4) for (S, S), (0, 3) for (S, H), (3, 0) for (H, S) and '
         '(3, 3) for (H, H), where S is hunting stag and H is hunting hare. Find the pure Nash equilibria.',
         'In each cell, check whether one agent gains by deviating alone. (S, S): deviating gives 3 instead of 4, so it is an equilibrium. '
         '(H, H): deviating gives 0 instead of 3, an equilibrium. (S, H): agent 1 gets 0 with S and would get 3 with H, '
         'so it is not one; (H, S) fails for the same reason. There are two pure equilibria: (S, S) is better for both, '
         'while (H, H) carries no risk. Which one the agents end up in depends on communication and trust.'),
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
         'The other agents are learning too and keep changing their strategies, so the environment each agent sees is '
         'not stationary: the same action gives different results at different times. Convergence guarantees from the '
         'single-agent setting therefore do not carry over directly, and game-theoretic notions such as the Nash '
         'equilibrium come into play.'),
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
