# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 23 lecture notes, Robotics and Robot Vision: kinematics, feedback control and Kalman-filter localization, with worked examples.',
    lead=('Suppose we ask a warehouse robot to take a box off a shelf and put it on a bench. It is easy to say where the '
          'tip of the arm should go, but the motors are driven by joint angles, not by tip positions. On top of that, the '
          'wheels slip, the sensors are noisy, and the robot is not even sure where it is. Robotics deals with these three '
          'problems: describing motion with geometry, reaching a goal through feedback, and estimating position from '
          'uncertain measurements. This note introduces the course and illustrates its three core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('Frames', 'Transform a point from the robot frame to the world frame using a rotation and a translation, and '
                   'compute the forward kinematics of a two-joint arm.'),
        ('Inverse kinematics', 'Find the joint angles of a two-joint arm, explain where its two solutions (elbow up and '
                               'elbow down) come from, and recognize when a target is out of reach.'),
        ('Feedback', 'Work through a few steps of proportional and proportional-integral control by hand, and show how '
                     'raising the gain leads first to oscillation and then to instability.'),
        ('Localization', 'Compute the predict and update steps of a one-dimensional Kalman filter, and say which step '
                         'increases the uncertainty and which reduces it.'),
        ('Where the course fits', 'Explain how robotics differs from computer vision, artificial intelligence, '
                                'reinforcement learning and embedded AI.'),
    ],
    giris=[
        'An ordinary program takes an input, produces an output and is finished. A robot, by contrast, lives in a closed '
        'loop with its surroundings: it senses, estimates, plans, controls and acts, its actions change the world, and '
        'the changed world determines what it measures next. Every link in this loop is imperfect. Cameras are sensitive '
        'to lighting and lidars (laser range sensors) to reflective surfaces, wheels slip, and there is a delay between a motor command and the '
        'motion it produces. Robotics teaches how a system built from imperfect parts can still get its job done.',
        'The course therefore asks not only "what should the robot do?" but, just as much, "how will the robot know what '
        'is happening?" In an artificial intelligence course a plan is found by searching among abstract states; in '
        'robotics that same plan has to be carried out in continuous space, in real time and with measurement errors. '
        'However good the plan, it is continuous feedback that keeps the robot on track.',
        ('h3', 'Which tools does the course combine?'),
        'The course draws on three bodies of knowledge. Geometry and linear algebra '
        '(<a href="Chapter_31_Linear_Algebra.html">Linear Algebra</a>) describe where the robot and the objects around it '
        'are, using frames and transformation matrices. Control theory makes the robot follow the desired motion. '
        'Probability and statistics (<a href="Chapter_32_Probability_and_Statistics.html">Probability and Statistics</a>) '
        'account for the uncertainty in measurement and motion. The three core sections below give one example of each: '
        'kinematics, control and localization. In the course, path planning and robot vision are built on top of these.',
    ],
    cekirdek=[
        dict(baslik='Frames and kinematics', govde=[
            'In robotics the same point has different coordinates in different frames: the world frame (the room), the '
            'robot frame (attached to the robot\'s body) and the camera frame. Getting from one frame to another takes two '
            'operations, a rotation and a translation. In the plane, if the robot frame is located at '
            '<span class="m">(t<sub>x</sub>, t<sub>y</sub>)</span> in the world with heading <span class="m">θ</span>, then '
            'a point <span class="m">(x, y)</span> in the robot frame has world coordinates',
            ('tanim', 'Frame transformation in the plane',
             '<span class="m">x<sub>w</sub> = t<sub>x</sub> + x cos θ − y sin θ</span>, '
             '<span class="m">y<sub>w</sub> = t<sub>y</sub> + x sin θ + y cos θ</span>. In matrix form, we multiply by the '
             'rotation matrix <span class="m">R(θ)</span> and add <span class="m">t</span>.'),
            ('ornek', 'An object in front of the robot', '<p>The robot is at <span class="m">(2, 1)</span> in the world with '
             'heading <span class="m">θ = 90°</span>, so it faces along the world <span class="m">y</span> axis. It sees an '
             'object exactly 1 m ahead, at <span class="m">(x, y) = (1, 0)</span> in the robot frame.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Trigonometry.</strong> <span class="m">cos 90° = 0</span>, <span class="m">sin 90° = 1</span>.</li>'
             '<li><strong>Transform.</strong> <span class="m">x<sub>w</sub> = 2 + 1·0 − 0·1 = 2</span>; '
             '<span class="m">y<sub>w</sub> = 1 + 1·1 + 0·0 = 2</span>.</li></ol>'
             '<p>The object is at <span class="m">(2, 2)</span> in the world. Because the robot is facing up, its "ahead" '
             'points in the world <span class="m">y</span> direction.</p>'),
            'The same frame transformation is what lets us work out where the tip of an arm is. Consider a planar arm with '
            'two joints, whose first link has length <span class="m">L<sub>1</sub></span> and second link '
            '<span class="m">L<sub>2</sub></span>, with joint angles <span class="m">θ<sub>1</sub></span> and '
            '<span class="m">θ<sub>2</sub></span>, the second measured relative to the first link. <strong>Forward '
            'kinematics</strong> gives the tip position from the angles:',
            ('tanim', 'Forward kinematics of a two-joint arm',
             '<span class="m">x = L<sub>1</sub> cos θ<sub>1</sub> + L<sub>2</sub> cos(θ<sub>1</sub> + θ<sub>2</sub>)</span>, '
             '<span class="m">y = L<sub>1</sub> sin θ<sub>1</sub> + L<sub>2</sub> sin(θ<sub>1</sub> + θ<sub>2</sub>)</span>.'),
            ('ornek', 'Forward and inverse kinematics', '<p>Both links are 1 m long: <span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Forward.</strong> For <span class="m">θ<sub>1</sub> = 30°</span> and <span class="m">θ<sub>2</sub> = 60°</span>, '
             '<span class="m">x = cos 30° + cos 90° = 0.866 + 0 = 0.866</span> and '
             '<span class="m">y = sin 30° + sin 90° = 0.5 + 1 = 1.5</span>, so the tip is at <span class="m">(0.87, 1.5)</span>.</li>'
             '<li><strong>Inverse: second angle.</strong> Take the target <span class="m">(1, 1)</span>. By the law of cosines, '
             '<span class="m">cos θ<sub>2</sub> = (x² + y² − L<sub>1</sub>² − L<sub>2</sub>²) / (2 L<sub>1</sub> L<sub>2</sub>) '
             '= (1 + 1 − 1 − 1) / 2 = 0</span>, so <span class="m">θ<sub>2</sub> = ±90°</span>.</li>'
             '<li><strong>Inverse: first angle.</strong> <span class="m">θ<sub>1</sub> = atan2(y, x) − atan2(L<sub>2</sub> sin θ<sub>2</sub>, '
             'L<sub>1</sub> + L<sub>2</sub> cos θ<sub>2</sub>)</span>, where <span class="m">atan2(y, x)</span> is the angle of '
             'the direction from the origin to the point <span class="m">(x, y)</span>. For <span class="m">θ<sub>2</sub> = +90°</span> this gives '
             '<span class="m">45° − atan2(1, 1) = 0°</span>, and for <span class="m">θ<sub>2</sub> = −90°</span> it gives '
             '<span class="m">45° − atan2(−1, 1) = 45° + 45° = 90°</span>.</li>'
             '<li><strong>Check.</strong> For <span class="m">(0°, 90°)</span>, <span class="m">x = 1 + cos 90° = 1</span> and '
             '<span class="m">y = 0 + 1 = 1</span>; for <span class="m">(90°, −90°)</span>, <span class="m">x = cos 90° + cos 0° = 1</span> and '
             '<span class="m">y = sin 90° + sin 0° = 1</span>. Both reach the target.</li></ol>'
             '<p>Two different postures of the arm, elbow down and elbow up, put the tip in the same place. Inverse '
             'kinematics usually has more than one solution, and if the target lies outside the arm\'s workspace it has '
             'none, which shows up as <span class="m">cos θ<sub>2</sub></span> falling outside <span class="m">[−1, 1]</span>.</p>'),
            ('hata', '<p>Treating inverse kinematics as if the angles had a single answer. Two postures reach the target '
             'above, and which one to use depends on obstacles, joint limits and the arm\'s current posture. Note also that '
             'an arm with <span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span> cannot reach <span class="m">(2.5, 0)</span>: '
             'its maximum reach is 2 m, and <span class="m">cos θ<sub>2</sub> = (6.25 − 2)/2 = 2.125 &gt; 1</span>.</p>'),
        ]),
        dict(baslik='Feedback control', govde=[
            'A plan tells the robot where to go, but the measured position drifts away from the plan. The task of control '
            'is to measure this deviation, the <em>error</em>, continuously and adjust the motor command to match. The most '
            'widely used controller is the PID controller, whose command is made up of a term proportional to the error '
            'itself (proportional), one proportional to the sum of past errors (integral) and one proportional to the rate '
            'at which the error is changing (derivative).',
            ('tanim', 'PID controller (discrete time)',
             'The error is <span class="m">e<sub>k</sub> = r − x<sub>k</sub></span> and the command is '
             '<span class="m">u<sub>k</sub> = K<sub>p</sub> e<sub>k</sub> + K<sub>i</sub> Σ e<sub>j</sub> + '
             'K<sub>d</sub> (e<sub>k</sub> − e<sub>k−1</sub>)</span>, where <span class="m">r</span> is the desired value, '
             '<span class="m">K<sub>p</sub>, K<sub>i</sub>, K<sub>d</sub></span> are the coefficients of the three terms, '
             'called <em>gains</em>, and <span class="m">Σ e<sub>j</sub></span> is the sum of all errors so far. '
             'The proportional term reduces the error immediately, the integral term removes any persistent error, and the '
             'derivative term damps sudden changes.'),
            ('ornek', 'Three behaviors of proportional control', '<p>Take a simple model in which the position changes by '
             'the command at each step, <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub></span>. The desired '
             'position is <span class="m">r = 10</span>, the robot starts at <span class="m">x<sub>0</sub> = 0</span>, and '
             'only the proportional term is used (<span class="m">K<sub>i</sub> = K<sub>d</sub> = 0</span>). At each step the '
             'error is then multiplied by a constant factor: <span class="m">e<sub>k+1</sub> = (1 − K<sub>p</sub>) e<sub>k</sub></span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>K<sub>p</sub> = 0.5.</strong> The factor is 0.5, and the position runs '
             '<span class="m">5, 7.5, 8.75, 9.375, …</span>, approaching the goal without overshooting.</li>'
             '<li><strong>K<sub>p</sub> = 1.5.</strong> The factor is −0.5, and the position runs '
             '<span class="m">15, 7.5, 11.25, 9.375, 10.31, …</span>, swinging from one side of the goal to the other as it settles.</li>'
             '<li><strong>K<sub>p</sub> = 2.5.</strong> The factor is −1.5, and the position runs '
             '<span class="m">25, −12.5, 43.75, −40.63, …</span>; the swings keep growing and the system is unstable.</li></ol>'
             '<p>The error shrinks whenever the factor has absolute value below 1, so in this model '
             '<span class="m">0 &lt; K<sub>p</sub> &lt; 2</span> is the condition for stability. A larger gain makes the response faster, '
             'but beyond a certain point it destroys stability.</p>'),
            'A real robot also has to contend with steady disturbances such as a slope, friction or a load. Proportional '
            'control alone then falls just short of the goal, because it can only produce a command while the error is '
            'nonzero. The integral term fixes this.',
            ('ornek', 'A persistent error and the integral term', '<p>We use the same model, but now a disturbance of '
             '<span class="m">−1</span> is added to the position at every step, so <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub> − 1</span>, '
             'with <span class="m">r = 10</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Proportional only, K<sub>p</sub> = 0.5.</strong> The position runs '
             '<span class="m">4, 6, 7, 7.5, …</span> and stalls at <span class="m">8</span>, where '
             '<span class="m">0.5·(10 − 8) = 1</span> exactly cancels the disturbance.</li>'
             '<li><strong>Proportional + integral, K<sub>p</sub> = 0.5, K<sub>i</sub> = 0.1.</strong> Step 1: '
             '<span class="m">e = 10</span>, sum 10, <span class="m">u = 5 + 1 = 6</span>, '
             '<span class="m">x = 6 − 1 = 5</span>. Step 2: <span class="m">e = 5</span>, sum 15, '
             '<span class="m">u = 2.5 + 1.5 = 4</span>, <span class="m">x = 8</span>. Step 3: '
             '<span class="m">e = 2</span>, sum 17, <span class="m">u = 1 + 1.7 = 2.7</span>, '
             '<span class="m">x = 9.7</span>. Step 4: <span class="m">x = 10.58</span>.</li></ol>'
             '<p>By adding the accumulated error to the command, the integral term eliminates the persistent error, at the '
             'cost of a brief overshoot (the position goes past 10). Tuning the proportional, integral and derivative gains '
             '(PID tuning) is a matter of balancing speed, overshoot and stability.</p>'),
            ('hata', '<p>Turning the gain up without limit to make the robot "faster and more robust". With '
             '<span class="m">K<sub>p</sub> = 2.5</span> the robot is flung away from the goal. In a real system, delay and '
             'sensor noise push the stability limit lower still, which is why gains are increased gradually, starting from '
             'small values.</p>'),
        ]),
        dict(baslik='Localization under uncertainty', govde=[
            'A robot cannot read off its position directly; all it has are noisy measurements and its own motion commands. '
            'The probabilistic approach therefore represents the position not as a single number but as a probability '
            'distribution. In the simplest case this distribution is Gaussian and is described by two numbers, the mean '
            '(the best estimate) and the variance (the uncertainty). The Kalman filter alternates between two steps.',
            'The robot works out how far it has moved from the turning of its wheels; the sensor that counts the turns is '
            'called an encoder, and the calculation is <em>odometry</em>. On a robot with two wheels a distance '
            '<span class="m">b</span> apart, if the left wheel travels <span class="m">s<sub>left</sub></span> and the right '
            'wheel <span class="m">s<sub>right</sub></span>, the distance moved is '
            '<span class="m">Δs = (s<sub>left</sub> + s<sub>right</sub>)/2</span> and the change in heading is '
            '<span class="m">Δθ = (s<sub>right</sub> − s<sub>left</sub>)/b</span> radians. The <span class="m">u</span> below '
            'is this distance moved.',
            ('tanim', 'One-dimensional Kalman filter',
             '<strong>Predict (motion):</strong> when the robot moves by <span class="m">u</span>, the mean becomes '
             '<span class="m">μ ← μ + u</span> and the variance <span class="m">σ² ← σ² + q</span>, so the motion noise '
             '<span class="m">q</span> increases the uncertainty. <strong>Update (measurement):</strong> given a measurement '
             '<span class="m">z</span> with variance <span class="m">r</span> (not the desired value of the control section), the gain is '
             '<span class="m">K = σ² / (σ² + r)</span>, the mean becomes <span class="m">μ ← μ + K (z − μ)</span> and the '
             'variance <span class="m">σ² ← (1 − K) σ²</span>.'),
            ('ornek', 'Position in a corridor', '<p>A robot moves along a corridor in one dimension. Its initial belief has '
             'mean <span class="m">μ = 10</span> m and variance <span class="m">σ² = 4</span>. A lidar measures its position '
             'as <span class="m">z = 12</span> m with measurement variance <span class="m">r = 1</span>. The robot then moves '
             '<span class="m">u = 2</span> m (motion variance <span class="m">q = 1</span>), and a second measurement of '
             '<span class="m">z = 14</span> arrives, again with <span class="m">r = 1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>First update.</strong> <span class="m">K = 4 / (4 + 1) = 0.8</span>; '
             '<span class="m">μ = 10 + 0.8 · (12 − 10) = 11.6</span>; <span class="m">σ² = 0.2 · 4 = 0.8</span>.</li>'
             '<li><strong>Predict.</strong> <span class="m">μ = 11.6 + 2 = 13.6</span>; '
             '<span class="m">σ² = 0.8 + 1 = 1.8</span>. The uncertainty has grown.</li>'
             '<li><strong>Second update.</strong> <span class="m">K = 1.8 / 2.8 ≈ 0.643</span>; '
             '<span class="m">μ = 13.6 + 0.643 · (14 − 13.6) ≈ 13.86</span>; <span class="m">σ² = (1 − 0.643) · 1.8 ≈ 0.64</span>.</li></ol>'
             '<p>Every update shrinks the uncertainty (4 → 0.8 and 1.8 → 0.64) and every motion enlarges it (0.8 → 1.8). The gain '
             'determines how far to trust the measurement; in the first step the estimate was quite uncertain, so the '
             'measurement received a weight of <span class="m">0.8</span>. The resulting mean lies between the measurement '
             'and the prediction, closer to whichever is more reliable.</p>'),
            'For linear models with Gaussian noise, the Kalman filter gives the estimate with the smallest mean squared error. When the robot could be in several places '
            'at once (in a symmetric corridor, say), a single-peaked Gaussian is no longer enough, and the <strong>particle '
            'filter</strong> instead represents the position by many weighted samples. Particles that agree with a '
            'measurement gain weight and those that do not are discarded. When a robot in an unfamiliar place has to '
            'estimate its position while building a map at the same time, the problem is called <strong>SLAM</strong> (simultaneous localization and mapping), and '
            'the course extends these ideas to mapping.',
            ('hata', '<p>Trusting the measurement and ignoring the prediction, or the other way round. If only measurements '
             'are used, their noise passes straight into the estimate; if only the motion model is used, the uncertainty '
             '(<span class="m">σ² + q</span>) grows with every step until the robot is lost. The strength of the Kalman '
             'filter is that it weights the two according to their variances.</p>'),
        ]),
    ],
    ozet=[
        'A robot operates in a sense-estimate-plan-control-act loop in which every link is noisy and delayed.',
        'A frame transformation carries a point from the robot frame to the world frame; forward kinematics gives the tip '
        'position from the joint angles, while inverse kinematics usually has several solutions (or none).',
        'Feedback control keeps measuring the error and correcting the command; a larger gain makes the response faster, '
        'but beyond a limit it causes oscillation and instability.',
        'Under a steady disturbance, proportional control leaves a persistent error; the integral term removes it at the '
        'cost of a brief overshoot.',
        'The Kalman filter represents position by a mean and a variance: motion increases the uncertainty and measurements '
        'reduce it. The particle filter and SLAM carry the same idea over to multi-peaked and mapping problems.',
    ],
    sorular=[
        ('The robot frame is at <span class="m">(3, 2)</span> in the world with heading <span class="m">θ = 0°</span>. '
         'Where in the world is the point <span class="m">(2, 1)</span> of the robot frame?',
         'Since <span class="m">cos 0° = 1</span> and <span class="m">sin 0° = 0</span>, <span class="m">x<sub>w</sub> = 3 + 2 = 5</span> and '
         '<span class="m">y<sub>w</sub> = 2 + 1 = 3</span>. With no change of heading only the translation applies, giving '
         '<span class="m">(5, 3)</span>.'),
        ('For an arm with <span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span>, <span class="m">θ<sub>1</sub> = 90°</span> and '
         '<span class="m">θ<sub>2</sub> = −90°</span>, where is the tip? Can the arm reach the target <span class="m">(2.5, 0)</span>?',
         '<span class="m">x = cos 90° + cos 0° = 1</span> and <span class="m">y = sin 90° + sin 0° = 1</span>, so the tip is at '
         '<span class="m">(1, 1)</span>. For <span class="m">(2.5, 0)</span>, <span class="m">cos θ<sub>2</sub> = '
         '(6.25 − 2)/2 = 2.125 &gt; 1</span>, so there is no solution; the point lies beyond the maximum reach of 2 m.'),
        ('With proportional control only, <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub></span>, '
         '<span class="m">r = 10</span>, <span class="m">x<sub>0</sub> = 0</span> and <span class="m">K<sub>p</sub> = 1.2</span>, '
         'what is the position after each of the first two steps? Is the control stable?',
         'Step 1: <span class="m">e = 10</span>, <span class="m">u = 12</span>, <span class="m">x = 12</span>. Step 2: '
         '<span class="m">e = −2</span>, <span class="m">u = −2.4</span>, <span class="m">x = 9.6</span>. The error factor is '
         '<span class="m">1 − 1.2 = −0.2</span>, whose absolute value is below 1, so the position oscillates toward the '
         'goal and the control is stable.'),
        ('A robot\'s wheel encoders report that the left wheel moved 0.9 m and the right wheel 1.1 m, and the wheels are '
         '0.4 m apart. What are the change in heading and the average distance travelled? If the robot started at '
         '<span class="m">(0, 0)</span> with <span class="m">θ = 0</span>, roughly where is it now?',
         '<span class="m">Δθ = (1.1 − 0.9)/0.4 = 0.5</span> rad and <span class="m">Δs = (0.9 + 1.1)/2 = 1.0</span> m. '
         'Using the average heading (<span class="m">θ + Δθ/2 = 0.25</span> rad), <span class="m">x ≈ 1.0 · cos 0.25 ≈ 0.97</span> and '
         '<span class="m">y ≈ 1.0 · sin 0.25 ≈ 0.25</span>; the new heading is 0.5 rad.'),
        ('The prior belief has mean 0 and variance 9, and a measurement of 4 arrives with measurement variance 3. What are '
         'the mean and variance after the Kalman update, and why does the result lie closer to the measurement?',
         '<span class="m">K = 9/(9 + 3) = 0.75</span>, <span class="m">μ = 0 + 0.75 · 4 = 3</span> and '
         '<span class="m">σ² = 0.25 · 9 = 2.25</span>. The measurement variance (3) is smaller than the prior variance (9), '
         'so the measurement is the more reliable of the two; the gain is above 0.5 and pulls the mean toward it. The new '
         'variance is smaller than either.'),
        ('A team proposes tracking position with the motion model alone, without measurements, adding a variance of '
         '<span class="m">q = 0.5</span> at every step. What is the position variance after 20 steps, and why is this a problem?',
         'Starting from a variance of 0, <span class="m">σ² = 20 · 0.5 = 10</span>. The uncertainty grows linearly with '
         'the number of steps, and without measurements nothing brings it back down, so the error accumulates (odometry '
         'drift). This is why the motion model is corrected with measurements from a lidar or a camera.'),
    ],
    ileri=[
        'K. M. Lynch and F. C. Park, <em>Modern Robotics</em> (2017): a modern textbook that treats frames, forward and '
        'inverse kinematics and control in a single consistent language.',
        'S. Thrun, W. Burgard and D. Fox, <em>Probabilistic Robotics</em> (2005): the standard reference on the Kalman '
        'filter, the particle filter and SLAM.',
        'R. Siegwart, I. Nourbakhsh and D. Scaramuzza, <em>Introduction to Autonomous Mobile Robots</em> (2nd ed., 2011): '
        'kinematics, perception and localization for mobile robots.',
    ],
)
