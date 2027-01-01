# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 7 lecture notes, Reinforcement Learning: reward, return and policy, the Bellman equation and value iteration, Q-learning and exploration.',
    lead=('Nobody can write down a list of rules that teaches a child to ride a bicycle. The child tries, falls, tries '
          'again, and gradually works out how to keep balance, with nothing to go on but late and crude feedback such as '
          '"you fell" or "you moved forward". Reinforcement learning studies this kind of learning: an agent interacts '
          'with an environment, receives nothing but a reward signal, and tries to find the behavior that earns the most '
          'reward in the long run. These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('The interaction loop', 'Formulate a problem in terms of agent, environment, state, action and reward, and '
                                 'distinguish reinforcement learning from supervised learning.'),
        ('Return', 'Compute the discounted return of a sequence of rewards and explain how the discount factor affects '
                   'behavior.'),
        ('Value iteration', 'Apply the Bellman optimality equation by hand for a few sweeps on a small Markov decision '
                            'process and read off the best policy.'),
        ('Q-learning and exploration', 'Carry out a Q-learning update, and explain ε-greedy selection and the trade-off '
                                       'between exploration and exploitation.'),
        ('Where the course fits', 'Explain how reinforcement learning differs from machine learning, optimization, '
                                'multi-agent systems and robotics.'),
    ],
    giris=[
        'In supervised learning every example comes labeled with the right answer. Reinforcement learning has no such '
        'teacher: the agent takes an action, and the environment responds with a new state and a number, the '
        '<em>reward</em>. The reward can say "that went well", but never "this is what you should have done". Worse, it '
        'is often delayed; in chess, the worth of a move becomes clear only once the game is over. The question the agent '
        'faces is which action to take now so that the total <em>future</em> reward is as large as possible.',
        'This raises two difficulties. The first is <em>credit assignment</em>: when a reward finally arrives, which of '
        'the earlier actions earned it? The second concerns <em>data</em>: the agent gathers its own data through its own '
        'actions, so its choices determine which examples it gets to see. It has no way of knowing whether an untried '
        'action is any good, so it must balance making use of what it already knows against trying something new '
        '(exploitation versus exploration).',
        ('h3', 'The framework of the course'),
        'The course begins by stating the problem as a formal model, the <em>Markov decision process</em> (MDP), made up '
        'of states, actions, transition probabilities and rewards. "Markov" means that the next state depends only on the '
        'current state and the chosen action, not on anything that happened earlier. If the model of the environment is known, the best '
        'behavior can be computed by dynamic programming. If it is not, the agent has to learn from experience; Monte '
        'Carlo and temporal-difference methods, Q-learning and SARSA are the classic examples. When there are too many '
        'states for a table, a function approximator takes its place, these days usually a neural network, and this is '
        'deep reinforcement learning. The three core sections below cover the first links in this chain (the return, the '
        'Bellman equation and Q-learning) using a single small corridor world.',
    ],
    cekirdek=[
        dict(baslik='Reward, return and policy', govde=[
            'At each step the agent observes a <em>state</em>, chooses an <em>action</em>, and gets back a <em>reward</em> '
            'and a new state from the environment. The rule it uses to choose actions is its <strong>policy</strong>. The '
            'aim is to maximize not the reward of any single step but the long-run sum of rewards, called the '
            '<em>return</em>. Rewards in the future count for less than rewards now, so each step further away is weighted '
            'by a <em>discount factor</em> <span class="m">γ</span> (0 ≤ γ ≤ 1).',
            ('tanim', 'Discounted return', '<span class="m">G<sub>t</sub> = r<sub>t+1</sub> + γ r<sub>t+2</sub> + '
             'γ<sup>2</sup> r<sub>t+3</sub> + … = r<sub>t+1</sub> + γ G<sub>t+1</sub></span>. With γ close to zero the '
             'agent cares only about rewards that come soon; with γ close to one, distant rewards matter as well.'),
            'The world we will work with by hand is a corridor in which states <span class="m">1, 2, 3</span> and a goal '
            'state <span class="m">G</span> lie in a row (1 − 2 − 3 − G). There are two actions, "right" and "left": right '
            'moves to the next state and left to the previous one, except that left in state 1 leaves the agent where it is. '
            'Every step earns −1 (wasted time has a price), except that the step into the goal earns +10 instead. Reaching '
            'the goal ends the <em>episode</em>, which is one complete attempt from start to finish. The discount factor is <span class="m">γ = 0.9</span>.',
            ('ornek', 'The return of two policies', '<p>The agent starts in state 1, and we compare two policies.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Go straight.</strong> The actions are right, right, right, with rewards <span class="m">−1, −1, +10</span>, so '
             '<span class="m">G = −1 + 0.9·(−1) + 0.9<sup>2</sup>·10 = −1 − 0.9 + 8.1 = 6.2</span>.</li>'
             '<li><strong>Take a detour.</strong> The agent first goes left (staying put) and then right three times, '
             'collecting <span class="m">−1, −1, −1, +10</span>. Now <span class="m">G = −1 − 0.9 − 0.81 + 0.9<sup>3</sup>·10 = '
             '−2.71 + 7.29 = 4.58</span>.</li>'
             '<li><strong>Comparison.</strong> The straight path has the larger return (6.2 &gt; 4.58). The return lets '
             'us rank two sequences of rewards by a single number.</li>'
             '<li><strong>The recursive form.</strong> Using <span class="m">G<sub>t</sub> = r + γ G<sub>t+1</sub></span> '
             'we can work backward. Going right from state 3 has a return of 10; from state 2 it is '
             '<span class="m">−1 + 0.9·10 = 8</span>, and from state 1 it is <span class="m">−1 + 0.9·8 = 6.2</span>, '
             'matching the first calculation.</li></ol>'
             '<p>The discount factor shapes behavior. With <span class="m">γ = 0</span> both paths have a return equal to '
             'their first reward (−1), and the agent never sees the goal at all. With <span class="m">γ = 1</span> the '
             'straight path gives <span class="m">−2 + 10 = 8</span> and the detour <span class="m">−3 + 10 = 7</span>, so '
             'the ranking holds, but in tasks that never end the sum can grow without limit. This is why γ is usually set '
             'a little below 1.</p>'),
            'A policy may be deterministic, always choosing the same action in a given state ("in state 1, go right"), or stochastic ("go right 90% of the time and left 10%"). '
            'The rest of the course is about ways to find the <em>best policy</em>, the one that maximizes the return.',
            ('hata', '<p>Confusing reward with return. The reward is the immediate number the environment hands out in a '
             'single step, whereas the return is the discounted sum of all rewards from that point on. In the corridor '
             'above, the first step to the right from state 1 has a reward of −1 but a return of 6.2. The agent must base '
             'its decisions on the return, not on the immediate reward.</p>'),
        ]),
        dict(baslik='The Bellman equation and value iteration', govde=[
            'Rather than adding up the return from scratch every time, we use the <strong>value function</strong>, the '
            'expected return from starting in a given state and following a given policy. The value under the best policy '
            'is the <em>optimal value</em> <span class="m">V*</span>. Applying the recursive form '
            '(<span class="m">G = r + γ G\'</span>) to optimal values gives the equation below, an idea Bellman introduced '
            'in 1957.',
            ('tanim', 'Bellman optimality equation (deterministic world)', '<span class="m">V*(s) = max<sub>a</sub> '
             '[ r(s, a) + γ · V*(s\') ]</span>, where <span class="m">s\'</span> is the state that action '
             '<span class="m">a</span> leads to from <span class="m">s</span>, and '
             '<span class="m">max<sub>a</sub></span> is the largest value over all the actions. In a deterministic world an '
             'action always leads to the same state. The goal state is given value 0.'),
            'Since the unknown <span class="m">V*</span> values appear on the right-hand side as well, we do not solve the '
            'equation in one go but use <strong>value iteration</strong>: start with every value at zero, evaluate the '
            'right-hand side for each state, update the values, and repeat until nothing changes. Each sweep brings the '
            'values a little closer to the true ones.',
            ('ornek', 'Value iteration in the corridor', '<p>We use the corridor from the previous section, with '
             '<span class="m">γ = 0.9</span>, +10 for entering the goal and −1 for every other step. We start from '
             '<span class="m">V = (0, 0, 0)</span> for states 1, 2 and 3, and each sweep computes new values from those of '
             'the sweep before.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Sweep 1.</strong> In state 3, right gives <span class="m">10 + 0.9·0 = 10</span> and left '
             '<span class="m">−1 + 0 = −1</span>, so the value is 10. In states 2 and 1 both actions give '
             '<span class="m">−1 + 0.9·0 = −1</span>. The result is <span class="m">V = (−1, −1, 10)</span>.</li>'
             '<li><strong>Sweep 2.</strong> In state 2, right gives <span class="m">−1 + 0.9·10 = 8</span> and left '
             '<span class="m">−1 + 0.9·(−1) = −1.9</span>, so the value is 8. In state 1 both actions give '
             '<span class="m">−1 + 0.9·(−1) = −1.9</span>, and state 3 stays at 10, so '
             '<span class="m">V = (−1.9, 8, 10)</span>.</li>'
             '<li><strong>Sweep 3.</strong> In state 1, right gives <span class="m">−1 + 0.9·8 = 6.2</span> and left '
             '<span class="m">−1 + 0.9·(−1.9) = −2.71</span>, so the value is 6.2. States 2 and 3 stay at 8 and 10, giving '
             '<span class="m">V = (6.2, 8, 10)</span>.</li>'
             '<li><strong>Sweep 4.</strong> In state 1 the left action is now worth <span class="m">−1 + 0.9·6.2 = 4.58</span>, '
             'but right (6.2) still wins. Since no value changed, the iteration has converged to '
             '<span class="m">V* = (6.2, 8, 10)</span>.</li>'
             '<li><strong>Reading off the policy.</strong> In every state the best action is right, so the optimal policy '
             'is "always go right". The value 6.2 for state 1 is exactly the return of the straight path we computed by hand '
             'in the previous section.</li></ol>'
             '<p>Information travelled backward from the goal: state 3 had its correct value after the first sweep, state 2 '
             'after the second and state 1 after the third. It takes as many sweeps as there are steps to the goal.</p>'),
            'Value iteration needs a model of the environment, that is, it must know which state each action leads to and '
            'what reward it brings. It is a dynamic programming method, closely related to ideas from the '
            '<a href="Chapter_33_Optimization.html">Optimization</a> and Algorithms courses. When there are a great many '
            'states, sweeping through all of them is impossible, and when the model is unknown the computation cannot be '
            'carried out at all. The third core section gets around both obstacles.',
            ('hata', '<p>Stopping the iteration too early. After sweep 1 the value of state 2 is −1, even though its optimal '
             'value is 8, because the reward at the goal propagates back only one state per sweep. An iteration that is '
             'stopped before the values settle can produce the wrong policy: with the values after sweep 1, for instance, '
             'right and left look equally good in state 1 (both −1 + 0.9·(−1) = −1.9).</p>'),
        ]),
        dict(baslik='Q-learning and exploration', govde=[
            'When the model of the environment is unknown, the agent has to learn from experience. For this we store '
            'values for <em>state-action pairs</em> rather than for states: <span class="m">Q(s, a)</span> is the expected '
            'return from taking action <span class="m">a</span> in state <span class="m">s</span> and behaving optimally '
            'afterward. Once the Q table is known the policy is straightforward: in each state, choose the action with the '
            'largest Q. <strong>Q-learning</strong>, proposed by Watkins in 1989, updates the Q values after every step '
            'using the transition that was just observed.',
            ('tanim', 'Q-learning update', '<span class="m">Q(s, a) ← Q(s, a) + α · [ r + γ · max<sub>a\'</sub> '
             'Q(s\', a\') − Q(s, a) ]</span>. The quantity in brackets is the <em>temporal-difference (TD) error</em>, the '
             'gap between the "target" (<span class="m">r + γ max Q(s\', ·)</span>) and the old estimate, and '
             '<span class="m">α</span> is the learning rate. Here <span class="m">a\'</span> runs over the actions available '
             'in the new state, and <span class="m">max Q(s\', ·)</span> is the largest of their Q values.'),
            'This is similar to gradient descent, in that the estimate is nudged a small step toward the target. The target, '
            'however, itself contains an estimate (the Q value of the next state), which is why the method is described as '
            'correcting one prediction with the next one; this is the temporal-difference idea Sutton introduced in 1988.',
            ('ornek', 'One Q-learning update', '<p>We return to the same corridor. Suppose the Q table currently holds '
             '<span class="m">Q(2, right) = 0</span> and, for state 3, <span class="m">max Q(3, ·) = 4</span> '
             '(illustrative values), with <span class="m">α = 0.5</span> and <span class="m">γ = 0.9</span>. In state 2 '
             'the agent goes right, arrives in state 3 and receives a reward of −1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Target.</strong> <span class="m">r + γ max Q(3, ·) = −1 + 0.9·4 = 2.6</span>.</li>'
             '<li><strong>TD error.</strong> <span class="m">2.6 − Q(2, right) = 2.6 − 0 = 2.6</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">Q(2, right) ← 0 + 0.5 · 2.6 = 1.3</span>.</li>'
             '<li><strong>Interpretation.</strong> The true value is 8, so the estimate has moved only part of the way. Q '
             'values do not reach the truth in a single step; they get there by seeing the same transitions many times, '
             'with information spreading backward from the goal just as in value iteration.</li></ol>'),
            ('h3', 'Exploration and exploitation'),
            'An agent that always picks the action with the largest Q (the greedy policy) may never try a better action if '
            'its early estimates happen to be wrong, so now and then it should choose an action at random. The most common '
            'rule is <strong>ε-greedy</strong>: with probability <span class="m">1 − ε</span> take the best-known action, '
            'and with probability <span class="m">ε</span> take a random one. Because the random choice is drawn from all '
            'the actions, the greedy action has a total probability of <span class="m">1 − ε + ε/k</span>, where '
            '<span class="m">k</span> is the number of actions.',
            ('ornek', 'Estimates in a multi-armed bandit', '<p>A multi-armed bandit is a slot machine '
             'whose arms pay different average rewards; there are no states, and the only question is which arm to pull. '
             'Consider a machine with two arms. The agent pulls arm 1 three '
             'times and receives rewards <span class="m">1, 0, 1</span>. After each reward the value estimate is updated '
             'as an <em>incremental average</em>, <span class="m">Q<sub>n</sub> = Q<sub>n−1</sub> + '
             '(r<sub>n</sub> − Q<sub>n−1</sub>)/n</span>.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">Q<sub>1</sub> = 0 + (1 − 0)/1 = 1</span>.</li>'
             '<li><span class="m">Q<sub>2</sub> = 1 + (0 − 1)/2 = 0.5</span>.</li>'
             '<li><span class="m">Q<sub>3</sub> = 0.5 + (1 − 0.5)/3 ≈ 0.667</span>, which equals the mean of the three '
             'rewards.</li>'
             '<li>Arm 2 has never been pulled, so its estimate is still 0. A greedy agent will go on pulling arm 1 and never '
             'discover that arm 2 might be better. With <span class="m">ε = 0.1</span> and two arms, arm 2 gets tried with '
             'probability <span class="m">ε/2 = 5%</span> at every step.</li></ol>'),
            'Q-learning is an <em>off-policy</em> method: its update assumes the best action (the max) in the next state, '
            'whichever action the agent actually goes on to take. Its close relative <strong>SARSA</strong> (on-policy) '
            'uses the action the agent really chose instead; the name lists the five things it needs: state, action, reward, '
            'state, action. When there are very many states, a neural network replaces the '
            'table, giving a deep Q-network (see <a href="Chapter_05_Deep_Learning.html">Deep Learning</a> for the shared '
            'ground).',
            ('hata', '<p>Expecting Q-learning to find the right value from a single transition, or turning exploration off '
             'entirely. In the update above Q rose from 0 to only 1.3, while the true value was 8. A related mistake is to '
             'evaluate a trained agent with the same ε used in training, which makes it look worse than it is; evaluation '
             'normally uses ε = 0 or a very small value.</p>'),
        ]),
    ],
    ozet=[
        'In reinforcement learning the agent receives only states and rewards from the environment; it is never told the '
        'right action, and the reward may come late.',
        'The aim is to maximize not the immediate reward but the discounted return, <span class="m">G = r<sub>1</sub> + γ '
        'r<sub>2</sub> + γ<sup>2</sup> r<sub>3</sub> + …</span>; a policy is a rule that maps states to actions.',
        'The value function is the expected return. When the model is known, the Bellman optimality equation '
        '<span class="m">V*(s) = max<sub>a</sub> [r + γ V*(s\')]</span> and value iteration find the best policy.',
        'When the model is unknown, Q-learning learns from experience with the update <span class="m">Q ← Q + α(r + γ '
        'max Q\' − Q)</span>, where the term in parentheses is the temporal-difference error.',
        'Exploration and exploitation have to be balanced; ε-greedy selection occasionally tries a random action so that '
        'the agent does not get stuck with wrong estimates.',
    ],
    sorular=[
        ('The rewards are <span class="m">2, 0, 4</span> and <span class="m">γ = 0.5</span>. What is the return?',
         '<span class="m">G = 2 + 0.5·0 + 0.5<sup>2</sup>·4 = 2 + 0 + 1 = 3</span>.'),
        ('In the corridor world, take <span class="m">γ = 0.8</span>, +10 for entering the goal and −1 for every other '
         'step. If state 3 has value 10, what is the optimal value of state 2?',
         'Going right gives <span class="m">−1 + 0.8·10 = 7</span>. Going left would give less, so the optimal value is 7.'),
        ('Suppose <span class="m">Q(s, a) = 2</span>, the reward is <span class="m">r = 1</span>, the next state has '
         '<span class="m">max Q = 5</span>, <span class="m">α = 0.1</span> and <span class="m">γ = 0.9</span>. What is '
         '<span class="m">Q(s, a)</span> after the Q-learning update?',
         'The target is <span class="m">1 + 0.9·5 = 5.5</span>, the TD error is <span class="m">5.5 − 2 = 3.5</span>, and '
         'the new value is <span class="m">2 + 0.1·3.5 = 2.35</span>.'),
        ('In the situation of the third question, the agent explores in the next state and chooses an action whose Q value '
         'is 2. How would SARSA update Q for the same transition, and what does the difference show?',
         'SARSA builds its target from the Q value of the action actually chosen: <span class="m">1 + 0.9·2 = 2.8</span>, '
         'so the TD error is <span class="m">2.8 − 2 = 0.8</span> and the new value is <span class="m">2 + 0.1·0.8 = 2.08</span>. '
         'Q-learning, which uses the max, gave 2.35. Q-learning ignores the agent\'s own exploratory moves (off-policy), '
         'while SARSA takes them into account (on-policy).'),
        ('For an ε-greedy policy with <span class="m">ε = 0.2</span> and four actions, what is the probability of the best '
         'action, and of each of the others? Do they add up to 1?',
         'The random choice gives each action <span class="m">ε/4 = 0.05</span>. The greedy action therefore has '
         '<span class="m">0.8 + 0.05 = 0.85</span> and each of the other three 0.05. The total is '
         '<span class="m">0.85 + 3·0.05 = 1</span>.'),
        ('A chess agent is rewarded "+1 for every piece captured". Why is this risky, and what would be a better '
         'reward?',
         'The agent may learn to maximize captures rather than wins, exploiting the reward (reward hacking); it might, for '
         'example, risk checkmate just to take a piece. A reward that reflects the actual goal is better: +1 for a win at '
         'the end, −1 for a loss and 0 for every move in between. The price is a sparse, delayed reward that makes credit '
         'assignment harder.'),
    ],
    ileri=[
        'R. S. Sutton and A. G. Barto, <em>Reinforcement Learning: An Introduction</em> (2nd ed., 2018): the standard '
        'textbook of the field, covering MDPs, dynamic programming, temporal-difference learning and Q-learning in the same '
        'order as these notes.',
        'C. Szepesvári, <em>Algorithms for Reinforcement Learning</em> (2010): a short, theory-oriented overview for '
        'readers who want to see why the algorithms converge.',
        'D. P. Bertsekas, <em>Reinforcement Learning and Optimal Control</em> (2019): approaches reinforcement learning '
        'from the perspective of dynamic programming and optimal control.',
    ],
)
