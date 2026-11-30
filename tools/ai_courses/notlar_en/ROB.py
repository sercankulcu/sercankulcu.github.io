# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 23 lecture note: the question and core ideas of Robotics and Robot '
             'Vision; kinematics, feedback control and Kalman-filter localization; worked examples, overlaps and '
             'differences with neighboring courses.'),
    lead=('Suppose we ask a warehouse robot to take a box from a shelf and put it on a bench. Saying where the tip of '
          'the arm should go is easy, but the motors are given joint angles, not a tip position. Wheels slip, sensors '
          'measure with noise, and the robot is not even sure where it is. Robotics is the course about these three '
          'problems: describing motion with geometry, reaching a goal with feedback, and estimating position from '
          'uncertain measurements. This note introduces the course and shows its three core ideas with small examples '
          'you can compute by hand.'),
    ciktilar=[
        ('Frames', 'Move a point from the robot frame to the world frame with a rotation and a translation; compute '
                   'the forward kinematics of a two-joint arm.'),
        ('Inverse kinematics', 'Find the joint angles of a two-joint arm, explain where the two solutions (elbow up and '
                               'elbow down) come from, and recognize an unreachable target.'),
        ('Feedback', 'Run a few steps of proportional and proportional-integral control by hand; show how a larger gain '
                     'produces oscillation and then instability.'),
        ('Localization', 'Compute the predict and update steps of a one-dimensional Kalman filter; say which step '
                         'increases uncertainty and which decreases it.'),
        ('Place of the course', 'State what separates robotics from computer vision, artificial intelligence, '
                                'reinforcement learning and embedded AI.'),
    ],
    giris=[
        'In ordinary software a program takes an input, produces an output and is done. A robot lives in a closed loop '
        'with its surroundings: it senses, estimates, plans, controls and acts; the action changes the world, and the '
        'changed world determines the next measurement. Every link of this loop is imperfect. A camera is sensitive to '
        'light, a lidar to reflective surfaces; wheels slip; there is a delay between a motor command and the motion '
        'that follows. Robotics teaches how a system built from imperfect links can still do its job.',
        'So the course asks "what should the robot do?" and just as much "how will the robot know what is going on?" In '
        'an artificial intelligence course a plan is searched for among abstract states; in robotics the same plan is '
        'executed in a continuous space, in real time and with measurement error. However good the plan is, what keeps '
        'the robot on it is continuous feedback.',
        ('h3', 'Which tools does the course combine?'),
        'The course brings together three bodies of knowledge. Geometry and linear algebra '
        '(<a href="Chapter_31_Linear_Algebra.html">Linear Algebra</a>) express the position of the robot and of objects '
        'with frames and transformation matrices. Control theory forces the robot to follow the desired motion. '
        'Probability and statistics (<a href="Chapter_32_Probability_and_Statistics.html">Probability and Statistics</a>) '
        'account for the uncertainty in measurements and in motion. The three core sections below give one example of '
        'each: kinematics, control and localization. Path planning and robot vision are built on top of them in the '
        'course.',
    ],
    cekirdek=[
        dict(baslik='Frames and kinematics', govde=[
            'In a robot the same point is written with different numbers in different frames: the world frame (the room), '
            'the robot frame (the robot body) and the camera frame. Moving between frames takes two things: a rotation '
            'and a translation. In the plane, if the robot frame sits at <span class="m">(t<sub>x</sub>, t<sub>y</sub>)</span> '
            'in the world with heading <span class="m">θ</span>, a point <span class="m">(x, y)</span> in the robot frame '
            'lands in the world at:',
            ('tanim', 'Frame transformation in the plane',
             '<span class="m">x<sub>w</sub> = t<sub>x</sub> + x cos θ − y sin θ</span>, '
             '<span class="m">y<sub>w</sub> = t<sub>y</sub> + x sin θ + y cos θ</span>. In matrix form: multiply by the '
             'rotation matrix <span class="m">R(θ)</span> and add <span class="m">t</span>.'),
            ('ornek', 'An object in front of the robot', '<p>The robot is at <span class="m">(2, 1)</span> in the world with '
             'heading <span class="m">θ = 90°</span>, so it faces along the world <span class="m">y</span> axis. It sees an '
             'object exactly 1 m ahead: <span class="m">(x, y) = (1, 0)</span> in the robot frame.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Trigonometry.</strong> <span class="m">cos 90° = 0</span>, <span class="m">sin 90° = 1</span>.</li>'
             '<li><strong>Transform.</strong> <span class="m">x<sub>w</sub> = 2 + 1·0 − 0·1 = 2</span>; '
             '<span class="m">y<sub>w</sub> = 1 + 1·1 + 0·0 = 2</span>.</li></ol>'
             '<p>The object is at <span class="m">(2, 2)</span> in the world: the robot faces up, so its "front" points in '
             'the world <span class="m">y</span> direction.</p>'),
            'The frame transformation is also the basis for computing where the tip of an arm is. In a two-joint planar '
            'arm the first link has length <span class="m">L<sub>1</sub></span>, the second <span class="m">L<sub>2</sub></span>, '
            'and the joint angles are <span class="m">θ<sub>1</sub></span> and <span class="m">θ<sub>2</sub></span>; the '
            'second angle is measured relative to the first link. <strong>Forward kinematics</strong> gives the tip from '
            'the angles:',
            ('tanim', 'Forward kinematics of a two-joint arm',
             '<span class="m">x = L<sub>1</sub> cos θ<sub>1</sub> + L<sub>2</sub> cos(θ<sub>1</sub> + θ<sub>2</sub>)</span>, '
             '<span class="m">y = L<sub>1</sub> sin θ<sub>1</sub> + L<sub>2</sub> sin(θ<sub>1</sub> + θ<sub>2</sub>)</span>.'),
            ('ornek', 'Forward and inverse kinematics', '<p>Both links are 1 m: <span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Forward.</strong> For <span class="m">θ<sub>1</sub> = 30°</span>, <span class="m">θ<sub>2</sub> = 60°</span>: '
             '<span class="m">x = cos 30° + cos 90° = 0.866 + 0 = 0.866</span>, '
             '<span class="m">y = sin 30° + sin 90° = 0.5 + 1 = 1.5</span>. The tip is at <span class="m">(0.87, 1.5)</span>.</li>'
             '<li><strong>Inverse: second angle.</strong> Let the target be <span class="m">(1, 1)</span>. From the law of cosines, '
             '<span class="m">cos θ<sub>2</sub> = (x² + y² − L<sub>1</sub>² − L<sub>2</sub>²) / (2 L<sub>1</sub> L<sub>2</sub>) '
             '= (1 + 1 − 1 − 1) / 2 = 0</span>, so <span class="m">θ<sub>2</sub> = ±90°</span>.</li>'
             '<li><strong>Inverse: first angle.</strong> <span class="m">θ<sub>1</sub> = atan2(y, x) − atan2(L<sub>2</sub> sin θ<sub>2</sub>, '
             'L<sub>1</sub> + L<sub>2</sub> cos θ<sub>2</sub>)</span>. For <span class="m">θ<sub>2</sub> = +90°</span>: '
             '<span class="m">45° − atan2(1, 1) = 0°</span>; for <span class="m">θ<sub>2</sub> = −90°</span>: '
             '<span class="m">45° − atan2(−1, 1) = 45° + 45° = 90°</span>.</li>'
             '<li><strong>Check.</strong> <span class="m">(0°, 90°)</span>: <span class="m">x = 1 + cos 90° = 1</span>, '
             '<span class="m">y = 0 + 1 = 1</span>. <span class="m">(90°, −90°)</span>: <span class="m">x = cos 90° + cos 0° = 1</span>, '
             '<span class="m">y = sin 90° + sin 0° = 1</span>. Both reach the target.</li></ol>'
             '<p>Two different arm postures (elbow down and elbow up) reach the same tip position. In inverse kinematics '
             'there are usually several solutions; if the target lies outside the arm\'s workspace there are none: '
             '<span class="m">cos θ<sub>2</sub></span> falls outside <span class="m">[−1, 1]</span>.</p>'),
            ('hata', '<p>Solving inverse kinematics as if "the angles have a single answer". Two postures reach the target '
             'above, and which one to pick depends on obstacles, joint limits and the current posture. Also, an arm with '
             '<span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span> cannot reach <span class="m">(2.5, 0)</span>: the '
             'maximum reach is 2 m, and <span class="m">cos θ<sub>2</sub> = (6.25 − 2)/2 = 2.125 &gt; 1</span>.</p>'),
        ]),
        dict(baslik='Feedback control', govde=[
            'A plan tells the robot where to go, but the measured position drifts from the plan. The job of control is to '
            'keep measuring this deviation, the <em>error</em>, and change the motor command accordingly. The most widely '
            'used controller is the PID: the command is proportional to the error itself (proportional), to the sum of '
            'past errors (integral) and to the change of the error (derivative).',
            ('tanim', 'PID controller (discrete time)',
             'The error is <span class="m">e<sub>k</sub> = r − x<sub>k</sub></span> and the command is '
             '<span class="m">u<sub>k</sub> = K<sub>p</sub> e<sub>k</sub> + K<sub>i</sub> Σ e<sub>j</sub> + '
             'K<sub>d</sub> (e<sub>k</sub> − e<sub>k−1</sub>)</span>; <span class="m">r</span> is the desired value. '
             'The proportional term shrinks the error at once, the integral term removes a lasting error, the derivative '
             'term smooths sudden changes.'),
            ('ornek', 'Three behaviors of proportional control', '<p>A simple model: at each step the position changes by the '
             'command, <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub></span>. The desired position is '
             '<span class="m">r = 10</span>, start <span class="m">x<sub>0</sub> = 0</span>, proportional term only '
             '(<span class="m">K<sub>i</sub> = K<sub>d</sub> = 0</span>). At every step the error is multiplied by '
             '<span class="m">e<sub>k+1</sub> = (1 − K<sub>p</sub>) e<sub>k</sub></span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>K<sub>p</sub> = 0.5.</strong> The factor is 0.5: the position goes '
             '<span class="m">5, 7.5, 8.75, 9.375, …</span>, approaching without overshoot.</li>'
             '<li><strong>K<sub>p</sub> = 1.5.</strong> The factor is −0.5: the position goes '
             '<span class="m">15, 7.5, 11.25, 9.375, 10.31, …</span>, settling while swinging on both sides of the goal.</li>'
             '<li><strong>K<sub>p</sub> = 2.5.</strong> The factor is −1.5: the position goes '
             '<span class="m">25, −12.5, 43.75, −40.63, …</span>; the swings grow and the system is unstable.</li></ol>'
             '<p>If the absolute value of the factor is below 1 the error shrinks; in this model '
             '<span class="m">K<sub>p</sub> &lt; 2</span> is the stability limit. A larger gain speeds things up, but past '
             'some point it destroys stability.</p>'),
            'A real robot also faces a steady disturbance: a slope, friction or a load. Proportional control then cannot '
            'quite reach the goal, because to produce a command the error must stay above zero. The integral term '
            'removes this.',
            ('ornek', 'A lasting error and the integral', '<p>The same model, but a disturbance of <span class="m">−1</span> '
             'is added to the position at every step: <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub> − 1</span>; '
             '<span class="m">r = 10</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Proportional only, K<sub>p</sub> = 0.5.</strong> The position goes '
             '<span class="m">4, 6, 7, 7.5, …</span> and stalls at <span class="m">8</span>: there '
             '<span class="m">0.5·(10 − 8) = 1</span> exactly cancels the disturbance.</li>'
             '<li><strong>Proportional + integral, K<sub>p</sub> = 0.5, K<sub>i</sub> = 0.1.</strong> Step 1: '
             '<span class="m">e = 10</span>, sum 10, <span class="m">u = 5 + 1 = 6</span>, '
             '<span class="m">x = 6 − 1 = 5</span>. Step 2: <span class="m">e = 5</span>, sum 15, '
             '<span class="m">u = 2.5 + 1.5 = 4</span>, <span class="m">x = 8</span>. Step 3: '
             '<span class="m">e = 2</span>, sum 17, <span class="m">u = 1 + 1.7 = 2.7</span>, '
             '<span class="m">x = 9.7</span>. Step 4: <span class="m">x = 10.58</span>.</li></ol>'
             '<p>The integral term adds the accumulated error to the command and removes the lasting error; the price is '
             'a short overshoot (the position passes 10). Tuning the proportional, integral and derivative gains (PID '
             'tuning) is a balance between speed, overshoot and stability.</p>'),
            ('hata', '<p>Raising the gain without limit to make the robot "faster and more robust". The '
             '<span class="m">K<sub>p</sub> = 2.5</span> case throws the robot away from the goal. In a real system delay '
             'and sensor noise push the stability limit even lower; gains are raised starting from small values.</p>'),
        ]),
        dict(baslik='Localization under uncertainty', govde=[
            'A robot cannot read its position directly; it knows only noisy measurements and its motion commands. The '
            'probabilistic approach keeps the position not as a single number but as a probability distribution. In the '
            'simplest case the distribution is Gaussian and is described by two numbers: the mean (the best estimate) '
            'and the variance (the uncertainty). The Kalman filter repeats two steps in turn.',
            ('tanim', 'One-dimensional Kalman filter',
             '<strong>Predict (motion):</strong> if the robot moves by <span class="m">u</span>, the mean becomes '
             '<span class="m">μ ← μ + u</span> and the variance <span class="m">σ² ← σ² + q</span>; motion noise '
             '<span class="m">q</span> increases uncertainty. <strong>Update (measurement):</strong> for a measurement '
             '<span class="m">z</span> with variance <span class="m">r</span> the gain is '
             '<span class="m">K = σ² / (σ² + r)</span>; the mean becomes <span class="m">μ ← μ + K (z − μ)</span> and the '
             'variance <span class="m">σ² ← (1 − K) σ²</span>.'),
            ('ornek', 'Position in a corridor', '<p>A robot moves along one axis of a corridor. Initial belief: mean '
             '<span class="m">μ = 10</span> m, variance <span class="m">σ² = 4</span>. A lidar measures the position '
             '<span class="m">z = 12</span> m with measurement variance <span class="m">r = 1</span>. Then the robot moves '
             '<span class="m">u = 2</span> m (motion variance <span class="m">q = 1</span>) and a second measurement '
             '<span class="m">z = 14</span> arrives, again with <span class="m">r = 1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>First update.</strong> <span class="m">K = 4 / (4 + 1) = 0.8</span>; '
             '<span class="m">μ = 10 + 0.8 · (12 − 10) = 11.6</span>; <span class="m">σ² = 0.2 · 4 = 0.8</span>.</li>'
             '<li><strong>Predict.</strong> <span class="m">μ = 11.6 + 2 = 13.6</span>; '
             '<span class="m">σ² = 0.8 + 1 = 1.8</span>. Uncertainty grew.</li>'
             '<li><strong>Second update.</strong> <span class="m">K = 1.8 / 2.8 ≈ 0.643</span>; '
             '<span class="m">μ = 13.6 + 0.643 · (14 − 13.6) ≈ 13.86</span>; <span class="m">σ² = (1 − 0.643) · 1.8 ≈ 0.64</span>.</li></ol>'
             '<p>Each update shrinks the uncertainty (4 → 0.8 → 0.64), each motion enlarges it (0.8 → 1.8). The gain decides '
             'how much to trust the measurement: in the first step the estimate was uncertain, so the measurement got weight '
             '<span class="m">0.8</span>. The result is a mean between the measurement and the prediction, closer to '
             'the more reliable of the two.</p>'),
            'The Kalman filter is optimal for linear models and Gaussian noise. If the robot may be in several places '
            '(as in a symmetric corridor) a single-peaked Gaussian is not enough; the <strong>particle filter</strong> '
            'represents the position with many weighted samples. Particles that agree with a measurement gain weight, '
            'those that do not are dropped. When a robot in an unknown place must estimate its position while building '
            'the map, the problem is called <strong>SLAM</strong>; the course extends these ideas to mapping.',
            ('hata', '<p>Trusting the measurement and dropping the prediction, or the reverse. If only measurements are '
             'used, their noise passes straight through; if only the motion model is used, uncertainty '
             '(<span class="m">σ² + q</span>) grows step by step and the robot gets lost. The value of the Kalman filter '
             'is that it weights the two by their variances.</p>'),
        ]),
    ],
    ozet=[
        'A robot works in a sense-estimate-plan-control-act loop; every link of the loop is noisy and delayed.',
        'A frame transformation moves a point from the robot frame to the world frame; forward kinematics gives the tip '
        'from joint angles, and inverse kinematics usually gives several solutions (or none).',
        'Feedback control keeps measuring the error and correcting the command; a larger gain speeds things up but past a '
        'limit causes oscillation and instability.',
        'Proportional control leaves a lasting error under a steady disturbance; the integral term removes it and brings a '
        'short overshoot.',
        'The Kalman filter keeps position as a mean and a variance: motion increases uncertainty, a measurement decreases '
        'it; the particle filter and SLAM carry the same idea to multi-peaked and mapping problems.',
    ],
    sorular=[
        ('The robot frame is at <span class="m">(3, 2)</span> in the world with heading <span class="m">θ = 0°</span>. '
         'Where in the world is the point <span class="m">(2, 1)</span> of the robot frame?',
         '<span class="m">cos 0° = 1</span>, <span class="m">sin 0° = 0</span>: <span class="m">x<sub>w</sub> = 3 + 2 = 5</span>, '
         '<span class="m">y<sub>w</sub> = 2 + 1 = 3</span>. The heading does not change, so only the translation applies: '
         '<span class="m">(5, 3)</span>.'),
        ('For an arm with <span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span>, <span class="m">θ<sub>1</sub> = 90°</span> and '
         '<span class="m">θ<sub>2</sub> = −90°</span>, where is the tip? Is the target <span class="m">(2.5, 0)</span> '
         'reachable?',
         '<span class="m">x = cos 90° + cos 0° = 1</span>, <span class="m">y = sin 90° + sin 0° = 1</span>: the tip is at '
         '<span class="m">(1, 1)</span>. For <span class="m">(2.5, 0)</span>, <span class="m">cos θ<sub>2</sub> = '
         '(6.25 − 2)/2 = 2.125 &gt; 1</span>; there is no solution, the point is beyond the maximum reach of 2 m.'),
        ('Proportional control only, <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub></span>, '
         '<span class="m">r = 10</span>, <span class="m">x<sub>0</sub> = 0</span>, <span class="m">K<sub>p</sub> = 1.2</span>. '
         'What is the position after the first two steps? Is the control stable?',
         'Step 1: <span class="m">e = 10</span>, <span class="m">u = 12</span>, <span class="m">x = 12</span>. Step 2: '
         '<span class="m">e = −2</span>, <span class="m">u = −2.4</span>, <span class="m">x = 9.6</span>. The error factor is '
         '<span class="m">1 − 1.2 = −0.2</span>, with absolute value below 1: it approaches the goal while oscillating '
         'and is stable.'),
        ('From its wheel encoders a robot reads that the left wheel moved 0.9 m and the right wheel 1.1 m; the distance '
         'between the wheels is 0.4 m. What are the heading change and the mean advance? If the robot was at '
         '<span class="m">(0, 0)</span> with <span class="m">θ = 0</span>, what is the approximate new position?',
         '<span class="m">Δθ = (1.1 − 0.9)/0.4 = 0.5</span> rad; <span class="m">Δs = (0.9 + 1.1)/2 = 1.0</span> m. '
         'Using the mean heading (<span class="m">θ + Δθ/2 = 0.25</span> rad): <span class="m">x ≈ 1.0 · cos 0.25 ≈ 0.97</span>, '
         '<span class="m">y ≈ 1.0 · sin 0.25 ≈ 0.25</span>; the new heading is 0.5 rad.'),
        ('Prior belief: mean 0, variance 9. Measurement 4 with measurement variance 3. What are the mean and variance after '
         'the Kalman update? Why is the result closer to the measurement?',
         '<span class="m">K = 9/(9 + 3) = 0.75</span>; <span class="m">μ = 0 + 0.75 · 4 = 3</span>; '
         '<span class="m">σ² = 0.25 · 9 = 2.25</span>. The measurement variance (3) is smaller than the prior variance (9), '
         'so the measurement is more reliable; the gain is above 0.5 and pulls the mean toward the measurement. The new '
         'variance is smaller than both.'),
        ('A team proposes tracking position with the motion model alone (no measurements), adding variance '
         '<span class="m">q = 0.5</span> at every step. What is the position variance after 20 steps? Why is this a problem?',
         'If the initial variance is 0, <span class="m">σ² = 20 · 0.5 = 10</span>. Uncertainty grows linearly with the number '
         'of steps and with no measurement nothing pulls it back; the drift (odometry drift) accumulates. That is why the '
         'motion model is corrected with measurements from a lidar or a camera.'),
    ],
    ileri=[
        'K. M. Lynch and F. C. Park, <em>Modern Robotics</em> (2017): a modern textbook that treats frames, forward and '
        'inverse kinematics and control in one consistent language.',
        'S. Thrun, W. Burgard and D. Fox, <em>Probabilistic Robotics</em> (2005): the standard reference for the Kalman '
        'filter, the particle filter and SLAM.',
        'R. Siegwart, I. Nourbakhsh and D. Scaramuzza, <em>Introduction to Autonomous Mobile Robots</em> (2nd ed., 2011): '
        'mobile robot kinematics, perception and localization.',
    ],
)
