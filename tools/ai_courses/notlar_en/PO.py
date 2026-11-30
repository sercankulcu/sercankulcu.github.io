# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 7 lecture notes: the question, history and core concepts of '
             'Reinforcement Learning; reward, return and policy, the Bellman equation and value iteration, Q-learning '
             'and exploration; worked examples, overlaps and differences with neighboring courses.'),
    lead=('It is almost impossible to write a list of rules that teaches a child to ride a bicycle; the child tries, falls, '
          'tries again and works out how balance is kept. The only feedback is delayed and crude, such as "you fell" or '
          '"you moved forward". Reinforcement learning is the course about this way of learning: an agent interacts with '
          'an environment, sees nothing but a reward signal, and tries to find the behavior that maximizes the total '
          'reward in the long run. These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('The interaction loop', 'Set up a problem in terms of agent, environment, state, action and reward; tell '
                                 'reinforcement learning apart from supervised learning.'),
        ('Return', 'Compute the discounted return of a reward sequence and explain how the discount factor changes '
                   'behavior.'),
        ('Value iteration', 'Apply the Bellman optimality equation by hand for a few sweeps on a small Markov decision '
                            'process and read off the best policy.'),
        ('Q-learning and exploration', 'Compute one Q-learning update; explain ε-greedy selection and the balance of '
                                       'exploration and exploitation.'),
        ('Place of the course', 'State what separates reinforcement learning from machine learning, optimization, '
                                'multi-agent systems and robotics.'),
    ],
    giris=[
        'In supervised learning every example comes with the right answer. In reinforcement learning there is no such '
        'teacher: the agent takes an action, and the environment returns a new state and a number, the <em>reward</em>. '
        'The reward says "that went well" but never "you should have done this". Worse, the reward is often delayed: in '
        'chess the value of a move becomes clear only after the game ends. The agent\'s question is: which action should '
        'I choose now so that the total <em>future</em> reward is as large as possible?',
        'This question brings two difficulties. The first is <em>credit assignment</em>: which of the earlier actions '
        'deserve the reward that finally arrives? The second is <em>data</em>: the agent collects its own data with its own '
        'actions, so its choices decide which examples it will see. It cannot know whether an action it has never tried is '
        'good; a balance is needed between using what is known and trying something new (exploration and exploitation).',
        ('h3', 'The framework of the course'),
        'The course first states the problem with a formal model, the <em>Markov decision process</em> (MDP): states, '
        'actions, transition probabilities and rewards. If the model of the environment is known, the best behavior can be '
        'computed with dynamic programming. If it is not, the agent learns from experience: Monte Carlo and '
        'temporal-difference methods, Q-learning and SARSA are the classic examples. When the number of states grows, a '
        'function approximator, today usually a neural network, replaces the table; this is deep reinforcement learning. '
        'The three core sections below work through the first links of this chain, namely the return, the Bellman equation '
        'and Q-learning, in one small corridor world.',
    ],
    cekirdek=[
        dict(baslik='Reward, return and policy', govde=[
            'At each step the agent sees a <em>state</em>, chooses an <em>action</em>, and receives a <em>reward</em> and a '
            'new state from the environment. The rule for choosing actions is the <strong>policy</strong>. The goal is to '
            'maximize not the reward of a single step but the long-run sum of rewards, the <em>return</em>. Future rewards '
            'count for less than present ones; a <em>discount factor</em> <span class="m">γ</span> (0 ≤ γ ≤ 1) is applied '
            'for every step.',
            ('tanim', 'Discounted return', '<span class="m">G<sub>t</sub> = r<sub>t+1</sub> + γ r<sub>t+2</sub> + '
             'γ<sup>2</sup> r<sub>t+3</sub> + … = r<sub>t+1</sub> + γ G<sub>t+1</sub></span>. If γ is near zero the agent '
             'looks only at near rewards; if it is near one, distant rewards matter too.'),
            'The world we compute by hand is a corridor: states <span class="m">1, 2, 3</span> and a goal state '
            '<span class="m">G</span> lie side by side (1 − 2 − 3 − G). The actions are "right" and "left". Right moves to '
            'the next state, left to the previous one; in state 1, left stays in place. Every step gives −1 (lost time is a '
            'cost), entering the goal gives +10, and the episode ends when the goal is reached. The discount factor is '
            '<span class="m">γ = 0.9</span>.',
            ('ornek', 'The return of two policies', '<p>The agent starts in state 1. Let us compare two policies.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Go straight.</strong> Actions right, right, right; rewards <span class="m">−1, −1, +10</span>. '
             '<span class="m">G = −1 + 0.9·(−1) + 0.9<sup>2</sup>·10 = −1 − 0.9 + 8.1 = 6.2</span>.</li>'
             '<li><strong>Take a detour.</strong> First left (stays in place), then right, right, right; rewards '
             '<span class="m">−1, −1, −1, +10</span>. <span class="m">G = −1 − 0.9 − 0.81 + 0.9<sup>3</sup>·10 = '
             '−2.71 + 7.29 = 4.58</span>.</li>'
             '<li><strong>Comparison.</strong> The straight path has the larger return (6.2 &gt; 4.58). The return lets '
             'us rank two reward sequences with a single number.</li>'
             '<li><strong>The recursive form.</strong> With <span class="m">G<sub>t</sub> = r + γ G<sub>t+1</sub></span> '
             'we can work backward: going right from state 3 gives a return of 10; in state 2 it is '
             '<span class="m">−1 + 0.9·10 = 8</span>; in state 1 it is <span class="m">−1 + 0.9·8 = 6.2</span>. The same '
             'result as the first calculation.</li></ol>'
             '<p>The discount factor changes behavior. With <span class="m">γ = 0</span> the return of both paths is just '
             'the first reward (−1); the agent never sees the goal. With <span class="m">γ = 1</span> the straight path '
             'gives <span class="m">−2 + 10 = 8</span> and the detour <span class="m">−3 + 10 = 7</span>; the ranking '
             'is kept, but in tasks that never end the sum can grow without bound. That is why γ is usually chosen a little '
             'below 1.</p>'),
            'A policy can be deterministic ("in state 1, right") or stochastic ("90% right, 10% left"). The rest of the '
            'course is about ways of finding the <em>best policy</em>, the one that maximizes the return.',
            ('hata', '<p>Confusing reward with return. The reward is the immediate number the environment gives in one '
             'step; the return is the discounted sum of all rewards from that moment on. In the corridor above, the reward of '
             'the first right step in state 1 is −1, but its return is 6.2. The agent must decide by the return, not by the '
             'immediate reward.</p>'),
        ]),
        dict(baslik='The Bellman equation and value iteration', govde=[
            'Instead of summing the return from scratch each time, we use the <strong>value function</strong>: the expected '
            'return when starting from a state and following a policy. The value of the best policy is the <em>optimal '
            'value</em> <span class="m">V*</span>. The recursive form (<span class="m">G = r + γ G\'</span>) leads, for '
            'optimal values, to the equation below; Bellman introduced the idea in 1957.',
            ('tanim', 'Bellman optimality equation (deterministic world)', '<span class="m">V*(s) = max<sub>a</sub> '
             '[ r(s, a) + γ · V*(s\') ]</span>, where <span class="m">s\'</span> is the state reached from '
             '<span class="m">s</span> by action <span class="m">a</span>. The value of the goal state is taken as 0.'),
            'The right-hand side contains the unknown <span class="m">V*</span> values, so instead of solving in one go we '
            'use <strong>value iteration</strong>: start with all values at zero, compute the right-hand side for every '
            'state and update the values, and stop when the values no longer change. Each sweep brings the values a little '
            'closer to the truth.',
            ('ornek', 'Value iteration in the corridor', '<p>The corridor from the previous section: '
             '<span class="m">γ = 0.9</span>, +10 on entering the goal, −1 on other steps. At the start '
             '<span class="m">V = (0, 0, 0)</span> (states 1, 2, 3). In each sweep we compute the values from the values '
             'of the previous sweep.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Sweep 1.</strong> State 3: right <span class="m">10 + 0.9·0 = 10</span>, left '
             '<span class="m">−1 + 0 = −1</span>; the larger is 10. In states 2 and 1 both actions give '
             '<span class="m">−1 + 0.9·0 = −1</span>. Result <span class="m">V = (−1, −1, 10)</span>.</li>'
             '<li><strong>Sweep 2.</strong> State 2: right <span class="m">−1 + 0.9·10 = 8</span>, left '
             '<span class="m">−1 + 0.9·(−1) = −1.9</span>; the larger is 8. State 1: both actions give '
             '<span class="m">−1 + 0.9·(−1) = −1.9</span>. State 3 stays at 10. '
             '<span class="m">V = (−1.9, 8, 10)</span>.</li>'
             '<li><strong>Sweep 3.</strong> State 1: right <span class="m">−1 + 0.9·8 = 6.2</span>, left '
             '<span class="m">−1 + 0.9·(−1.9) = −2.71</span>; 6.2. State 2 stays at 8 and state 3 at 10. '
             '<span class="m">V = (6.2, 8, 10)</span>.</li>'
             '<li><strong>Sweep 4.</strong> In state 1 the left action is now <span class="m">−1 + 0.9·6.2 = 4.58</span>; '
             'right (6.2) still wins. No value changed: the iteration is done. '
             '<span class="m">V* = (6.2, 8, 10)</span>.</li>'
             '<li><strong>Reading off the policy.</strong> In every state the action with the largest value is right: the '
             'best policy is "always go right". The value 6.2 of state 1 is the return of the straight path we found by hand '
             'in the previous section.</li></ol>'
             '<p>Information flowed backward from the goal: state 3 got its correct value in the first sweep, state 2 in the '
             'second, state 1 in the third. As many sweeps are needed as the goal is steps away.</p>'),
            'Value iteration requires the model of the environment, that is, knowing which action leads to which state and '
            'what reward it gives. It is a dynamic programming method, a relative of ideas from the '
            '<a href="Chapter_33_Optimization.html">Optimization</a> and Algorithms courses. If the number of states is very '
            'large it is impossible to sweep all of them; if the model is unknown the computation cannot be done at all. The '
            'third core section gets around both obstacles.',
            ('hata', '<p>Stopping the iteration early. At the end of sweep 1 the value of state 2 is −1, although its best '
             'value is 8; the reward information at the goal reaches only one more state back per sweep. An iteration '
             'that does not run until the values stop changing can give a wrong policy: at the end of sweep 2, right and '
             'left look equal in state 1 (−1.9).</p>'),
        ]),
        dict(baslik='Q-learning and exploration', govde=[
            'If the model of the environment is unknown, the agent learns from experience. For this we store the value of a '
            '<em>state-action pair</em> instead of a state: <span class="m">Q(s, a)</span> is the expected return of taking '
            'action <span class="m">a</span> in state <span class="m">s</span> and then behaving optimally. Once the Q table '
            'is known the policy is easy: in every state choose the action with the largest Q. <strong>Q-learning</strong>, '
            'proposed by Watkins in 1989, updates the Q values after every step, using the transition just seen.',
            ('tanim', 'Q-learning update', '<span class="m">Q(s, a) ← Q(s, a) + α · [ r + γ · max<sub>a\'</sub> '
             'Q(s\', a\') − Q(s, a) ]</span>. The bracket is the <em>temporal-difference (TD) error</em>: the difference '
             'between the "target" (<span class="m">r + γ max Q(s\', ·)</span>) and the old estimate. '
             '<span class="m">α</span> is the learning rate.'),
            'This resembles gradient descent: the estimate is pulled toward the target by a small step. The target itself '
            'contains an estimate (the Q value of the next state); that is why the method is described as correcting a '
            'prediction with the next prediction (Sutton\'s 1988 temporal-difference idea).',
            ('ornek', 'One Q-learning update', '<p>The same corridor. The current values in the Q table are '
             '<span class="m">Q(2, right) = 0</span> and, in state 3, <span class="m">max Q(3, ·) = 4</span> '
             '(the values are illustrative). <span class="m">α = 0.5</span>, <span class="m">γ = 0.9</span>. The agent '
             'chooses right in state 2, moves to state 3 and receives a reward of −1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Target.</strong> <span class="m">r + γ max Q(3, ·) = −1 + 0.9·4 = 2.6</span>.</li>'
             '<li><strong>TD error.</strong> <span class="m">2.6 − Q(2, right) = 2.6 − 0 = 2.6</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">Q(2, right) ← 0 + 0.5 · 2.6 = 1.3</span>.</li>'
             '<li><strong>Reading.</strong> The true value is 8, so the estimate moved only a little closer. Q values '
             'approach the truth not in one step but by seeing the same transitions many times; information spreads '
             'backward from the goal, as in value iteration.</li></ol>'),
            ('h3', 'Exploration and exploitation'),
            'If the agent always picks the action with the largest Q (the greedy policy), it may never try a better action '
            'when its early estimates are wrong. So an action is sometimes chosen at random. The most common rule is '
            '<strong>ε-greedy</strong>: with probability <span class="m">1 − ε</span> choose the best-known action, with '
            'probability <span class="m">ε</span> a random action. Because the random choice is made among all actions, the '
            'total probability of the greedy action is <span class="m">1 − ε + ε/k</span> '
            '(<span class="m">k</span> is the number of actions).',
            ('ornek', 'Estimates in a multi-armed bandit', '<p>A machine with two arms. The agent pulls arm 1 three times and '
             'receives the rewards <span class="m">1, 0, 1</span>. The value estimate is updated after every reward with an '
             '<em>incremental average</em>: <span class="m">Q<sub>n</sub> = Q<sub>n−1</sub> + '
             '(r<sub>n</sub> − Q<sub>n−1</sub>)/n</span>.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">Q<sub>1</sub> = 0 + (1 − 0)/1 = 1</span>.</li>'
             '<li><span class="m">Q<sub>2</sub> = 1 + (0 − 1)/2 = 0.5</span>.</li>'
             '<li><span class="m">Q<sub>3</sub> = 0.5 + (1 − 0.5)/3 ≈ 0.667</span>; the same as the mean of the three '
             'rewards.</li>'
             '<li>Arm 2 has never been pulled and its estimate is still 0. A greedy agent keeps pulling arm 1 and never '
             'finds out that arm 2 may be better. With <span class="m">ε = 0.1</span> and two arms, arm 2 is tried with '
             'probability <span class="m">ε/2 = 5%</span> at every step.</li></ol>'),
            'Q-learning is an <em>off-policy</em> method: in its update it assumes the best action (the max) in the next '
            'state, whatever action the agent actually chooses. Its relative that uses the action the agent really chose is '
            '<strong>SARSA</strong> (on-policy). When the number of states is very large a neural network replaces the table '
            '(deep Q-network; for the common ground see <a href="Chapter_05_Deep_Learning.html">Deep Learning</a>).',
            ('hata', '<p>Expecting Q-learning to find the right value after a single transition, or switching exploration '
             'off completely. In the update above Q rose from 0 to 1.3 while the target was 8 away. Also, evaluating with '
             'the training ε after learning is over makes performance look lower than it is; evaluation usually uses ε = 0 or '
             'a very small value.</p>'),
        ]),
    ],
    ozet=[
        'In reinforcement learning the agent receives only a state and a reward from the environment; the right action is '
        'never given and the reward may be delayed.',
        'The goal is not the immediate reward but the discounted return: <span class="m">G = r<sub>1</sub> + γ '
        'r<sub>2</sub> + γ<sup>2</sup> r<sub>3</sub> + …</span>; a policy is a rule from states to actions.',
        'The value function is the expected return; the Bellman optimality equation <span class="m">V*(s) = '
        'max<sub>a</sub> [r + γ V*(s\')]</span> and value iteration find the best policy when the model is known.',
        'When the model is unknown, Q-learning learns from experience with the update <span class="m">Q ← Q + α(r + γ '
        'max Q\' − Q)</span>; the bracket is the temporal-difference error.',
        'Exploration and exploitation must be balanced: ε-greedy selection tries a random action now and then, which '
        'keeps the agent from getting stuck with wrong estimates.',
    ],
    sorular=[
        ('The rewards are <span class="m">2, 0, 4</span> and <span class="m">γ = 0.5</span>. What is the return?',
         '<span class="m">G = 2 + 0.5·0 + 0.5<sup>2</sup>·4 = 2 + 0 + 1 = 3</span>.'),
        ('In the corridor world let <span class="m">γ = 0.8</span>, +10 on entering the goal and −1 on other steps. If the '
         'value of state 3 is 10, what is the best value of state 2?',
         'Right: <span class="m">−1 + 0.8·10 = 7</span>. Left would be lower, so the best value is 7.'),
        ('<span class="m">Q(s, a) = 2</span>, reward <span class="m">r = 1</span>, <span class="m">max Q = 5</span> in '
         'the next state, <span class="m">α = 0.1</span>, <span class="m">γ = 0.9</span>. What is '
         '<span class="m">Q(s, a)</span> after the Q-learning update?',
         'Target <span class="m">1 + 0.9·5 = 5.5</span>; TD error <span class="m">5.5 − 2 = 3.5</span>; new value '
         '<span class="m">2 + 0.1·3.5 = 2.35</span>.'),
        ('In the situation of the third question the agent explored in the next state and chose the action whose Q value is '
         '2. What does SARSA do to Q in the same transition? What does the difference show?',
         'SARSA builds the target from the Q value of the chosen action: <span class="m">1 + 0.9·2 = 2.8</span>; TD error '
         '<span class="m">2.8 − 2 = 0.8</span>; new value <span class="m">2 + 0.1·0.8 = 2.08</span>. Q-learning, taking '
         'the max, had given 2.35. Q-learning ignores the agent\'s own exploratory steps (off-policy); SARSA takes them '
         'into account (on-policy).'),
        ('For an ε-greedy policy with <span class="m">ε = 0.2</span> and four actions, what is the probability of the best '
         'action and of each other action? Do they sum to 1?',
         'In the random choice each action gets <span class="m">ε/4 = 0.05</span>. The greedy action gets '
         '<span class="m">0.8 + 0.05 = 0.85</span>, the other three 0.05 each. The sum is '
         '<span class="m">0.85 + 3·0.05 = 1</span>.'),
        ('A chess agent is given the reward "+1 for every piece captured". Why is this risky? What could be a better '
         'reward?',
         'The agent may maximize pieces captured instead of winning, that is, the reward gets exploited (reward hacking); it '
         'may risk checkmate to take a piece. A reward that reflects the goal directly is better: +1 for a win at the end, '
         '−1 for a loss, 0 on intermediate steps. The price is that the reward is sparse and delayed, which makes credit '
         'assignment harder.'),
    ],
    ileri=[
        'R. S. Sutton and A. G. Barto, <em>Reinforcement Learning: An Introduction</em> (2nd ed., 2018): the standard '
        'textbook of the field; MDPs, dynamic programming, temporal-difference learning and Q-learning follow the same '
        'path as these notes.',
        'C. Szepesvári, <em>Algorithms for Reinforcement Learning</em> (2010): a short, theory-oriented summary, for '
        'readers who want to see why the algorithms converge.',
        'D. P. Bertsekas, <em>Reinforcement Learning and Optimal Control</em> (2019): looks at reinforcement learning from '
        'the side of dynamic programming and optimal control.',
    ],
)
