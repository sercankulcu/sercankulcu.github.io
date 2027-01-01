# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 33 lecture notes, Optimization: linear programming solved graphically, convexity and Lagrange multipliers.',
    lead=('A factory makes two products. Machine hours and labor are limited, and each product earns a different profit. '
          'The manager\'s question is simple: how many of each should we make? An engineer training a neural network is '
          'asking a similar question: which values of millions of weights make the loss as small as possible? '
          'Optimization is the course that expresses both questions in the same language, as an objective function and '
          'constraints, and then solves them. These notes introduce the course and work through its three core ideas with '
          'small examples you can compute by hand.'),
    ciktilar=[
        ('Formulating problems', 'Turn a problem stated in words into variables, an objective function and constraints.'),
        ('Linear programming', 'Solve a two-variable linear program graphically and show that the optimum lies at a '
                               'vertex.'),
        ('Convexity and optimality', 'Check whether a function is convex, and solve a simple equality-constrained problem '
                                     'with a Lagrange multiplier.'),
        ('Gradient methods', 'Carry out a few steps of gradient descent by hand, show how the step size affects '
                             'convergence, and explain how a Newton step differs.'),
        ('Where the course fits', 'Explain how optimization differs from machine learning, evolutionary optimization, '
                                'reinforcement learning and artificial intelligence.'),
    ],
    giris=[
        'Optimization asks: <em>of all the values I am allowed to choose, and without breaking the limits I must respect, '
        'which is best?</em> "Best" is measured by a number such as cost, loss, profit or time, and the formula that '
        'produces this number is the <strong>objective function</strong>. The values we can choose are the '
        '<em>variables</em>, and the limits we must respect are the <em>constraints</em>. The first habit the course '
        'builds is breaking every problem into these three parts: what am I choosing, what am I minimizing or maximizing, '
        'and which limits apply?',
        'The same problem can often be written in several ways, and the formulation determines whether it is easy or hard '
        'to solve. If the objective and constraints are linear, the problem is a linear program, which can be solved '
        'reliably even at very large scale. If we minimize a convex objective over a convex region, every local optimum (the best '
        'point in its neighborhood) is also a global optimum (the best point anywhere), so a method cannot "get stuck"; '
        'convexity is defined in 33.5. Outside these easy classes (neural network losses, integer decisions) the '
        'guarantees weaken, and intuition, experimentation and a good choice of method become important.',
        ('h3', 'Two sides of the course'),
        'The course brings two traditions together in a single theory: operations research (production, transport, '
        'scheduling) and machine learning (loss functions, stochastic gradient). The first is concerned with constrained '
        'problems that are usually linear or convex; the second with problems that have a huge number of variables and no '
        'constraints but are not convex. They share three tools: the <em>gradient</em> (the vector of first derivatives, which points in the '
        'direction of fastest increase), the <em>Hessian</em> (the matrix of second derivatives, which describes curvature) '
        'and convexity. The '
        '<a href="Chapter_03_Machine_Learning.html">Machine Learning</a> course takes training for granted; this course '
        'explains the mathematics behind it.',
    ],
    cekirdek=[
        dict(baslik='Objective, constraints and linear programming', govde=[
            'A <em>linear program</em> maximizes or minimizes a linear objective function over a region bounded by linear '
            'inequalities. With two variables we can draw the problem in the plane. Each inequality defines a half-plane, '
            'and their intersection is a polygon called the <strong>feasible region</strong>. The lines along which the '
            'objective is constant are parallel to one another, so we slide such a line in the direction of increasing '
            'profit and note the last point of the region it touches.',
            ('tanim', 'Vertex theorem', 'If the feasible region is bounded and non-empty, a linear objective attains its '
             'best value at a <strong>vertex</strong> of the region. It is therefore enough to check the vertices, and the '
             'simplex method does this systematically, moving from vertex to vertex along the edges.'),
            ('ornek', 'A production plan', '<p>A workshop makes two products in quantities <span class="m">x</span> and '
             '<span class="m">y</span>, with a profit of <span class="m">2x + 3y</span> (the values are '
             'illustrative, and fractional quantities are allowed). Machine time requires <span class="m">x + y ≤ 4</span>, labor requires <span class="m">x + 3y ≤ 6</span>, '
             'and <span class="m">x, y ≥ 0</span>. We want to maximize the profit.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Find the vertices.</strong> The axes and the two lines give four vertices: '
             '<span class="m">(0, 0)</span>; <span class="m">(4, 0)</span>, where <span class="m">x + y = 4</span> meets '
             '<span class="m">y = 0</span>; <span class="m">(0, 2)</span>, where <span class="m">x + 3y = 6</span> meets '
             '<span class="m">x = 0</span>; and the intersection of the two lines, where subtracting one from the other gives '
             '<span class="m">2y = 2</span>, so <span class="m">y = 1</span> and <span class="m">x = 3</span>.</li>'
             '<li><strong>Evaluate the objective.</strong> <span class="m">(0,0) → 0</span>, '
             '<span class="m">(4,0) → 8</span>, <span class="m">(3,1) → 9</span>, <span class="m">(0,2) → 6</span>.</li>'
             '<li><strong>Pick the best.</strong> The highest profit, <span class="m">9</span>, is at the vertex '
             '<span class="m">(3, 1)</span>: 3 units of the first product and 1 of the second. Both constraints are used '
             'to the full there.</li></ol>'
             '<p>The number of vertices grows rapidly with the number of variables and constraints, so real problems are '
             'solved with the simplex method or an interior point method rather than by enumerating vertices.</p>'),
            ('h3', 'Shadow price: the value of a constraint'),
            'The most useful by-product of linear programming is <strong>sensitivity</strong> information. If machine time '
            'increases from 4 hours to 5, the feasible region grows. The new optimal vertex is where <span class="m">x + y = 5</span> '
            'meets <span class="m">x + 3y = 6</span>, at <span class="m">y = 0.5</span>, <span class="m">x = 4.5</span>, '
            'with profit <span class="m">2·4.5 + 3·0.5 = 10.5</span>. One extra hour of machine time has raised the profit by '
            '<span class="m">1.5</span>. This number is the <em>shadow price</em> of the machine constraint. It can also be '
            'found another way. Every linear program has a partner, the <em>dual problem</em>, which puts prices on the '
            'resources. Let <span class="m">y<sub>1</sub></span> be the price of a machine hour and '
            '<span class="m">y<sub>2</sub></span> that of a labor hour. In the optimal plan, the resources used by each '
            'product we make are worth exactly its profit: from <span class="m">y<sub>1</sub> + y<sub>2</sub> = 2</span> and '
            '<span class="m">y<sub>1</sub> + 3y<sub>2</sub> = 3</span> we get <span class="m">y<sub>1</sub> = 1.5</span> and '
            '<span class="m">y<sub>2</sub> = 0.5</span>. A shadow price is valid for small changes and answers the question '
            '"what is the most we should pay for one more unit of this resource?"',
            ('hata', '<p>Solving an integer problem as if it were linear and rounding the result. Take the classic knapsack '
             'example with values 60, 100, 120, weights 10, 20, 30 and capacity 50, where each item can be taken at most '
             'once. The linear relaxation, which pretends items can be split, goes by value per unit of weight (6, 5 and 4): it takes the first two items whole and two thirds of the third, for a value of '
             '<span class="m">60 + 100 + 80 = 240</span>. If items cannot be split, however, the first two give '
             '<span class="m">160</span> and the last two give <span class="m">220</span>, so the best is '
             '<span class="m">220</span>. Rounding the fractional solution (dropping the third item) gives '
             '<span class="m">160</span>, well short of the best.</p>'),
        ]),
        dict(baslik='Convexity and optimality conditions', govde=[
            'Convexity is the most important structural property in optimization. A <em>set</em> is convex if it contains '
            'the line segment joining any two of its points. A <em>function</em> is convex if the chord joining any two '
            'points on its graph lies on or above the graph.',
            ('tanim', 'Convex function', '<p>For all <span class="m">a, b</span> and <span class="m">0 ≤ t ≤ 1</span>, '
             '<span class="m">f(ta + (1−t)b) ≤ t·f(a) + (1−t)·f(b)</span>. For a twice-differentiable function, this means '
             'that the second derivative is never negative (in several variables, that the Hessian is positive semidefinite, so the curvature is '
             'not negative in any direction). In a convex problem, every '
             'local minimum is also a global minimum.</p>'),
            ('ornek', 'Checking convexity', '<p>We test two functions with the midpoint criterion '
             '(<span class="m">t = 1/2</span>). One pair that breaks the criterion proves that a function is not convex, but '
             'one pair that satisfies it proves nothing, so we also look at the second derivative.</p>'
             '<ol class="nt-steps">'
             '<li><strong><span class="m">f(x) = x<sup>2</sup></span>.</strong> Take <span class="m">a = 1</span> and '
             '<span class="m">b = 3</span>. The midpoint is 2, with <span class="m">f(2) = 4</span>, and the midpoint of the '
             'chord is at <span class="m">(1 + 9)/2 = 5</span>. Since <span class="m">4 ≤ 5</span> holds, and also '
             '<span class="m">f″ = 2 ≥ 0</span>, the function is convex.</li>'
             '<li><strong><span class="m">f(x) = x<sup>4</sup> − 2x<sup>2</sup></span>.</strong> Take '
             '<span class="m">a = −1</span> and <span class="m">b = 1</span>. The midpoint is 0, with <span class="m">f(0) = 0</span>, '
             'and the midpoint of the chord is at <span class="m">(−1 + −1)/2 = −1</span>. Since <span class="m">0 ≤ −1</span> '
             'fails, the function is not convex. Indeed, <span class="m">f″(x) = 12x<sup>2</sup> − 4</span> is negative near the origin.</li>'
             '<li><strong>Consequence.</strong> The second function has two separate valleys, at '
             '<span class="m">x = −1</span> and <span class="m">x = 1</span>, both with <span class="m">f = −1</span>. '
             'Which one gradient descent ends up in depends on where it starts. A convex problem never presents this '
             'dilemma.</li></ol>'),
            ('h3', 'A constrained problem: the Lagrange multiplier'),
            'When the constraint is an equality, the gradient of the objective at the optimum is parallel to the gradient of '
            'the constraint, meaning the objective cannot be improved any further by moving along the constraint surface. '
            'We write the constraint as <span class="m">g(x) = 0</span> and express this by setting the gradient of <span class="m">L(x, λ) = f(x) − λ·g(x)</span> to zero, where '
            '<span class="m">λ</span> is called the Lagrange multiplier. The same idea, extended to inequality constraints, '
            'gives the KKT (Karush-Kuhn-Tucker) conditions.',
            ('ornek', 'Solving with a Lagrange multiplier', '<p>Minimize <span class="m">x<sup>2</sup> + y<sup>2</sup></span> '
             'subject to <span class="m">x + y = 2</span>; in other words, find the point on the line closest to the '
             'origin.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Lagrangian.</strong> <span class="m">L = x<sup>2</sup> + y<sup>2</sup> − λ(x + y − 2)</span>.</li>'
             '<li><strong>Set the derivatives to zero.</strong> <span class="m">∂L/∂x = 2x − λ = 0</span> and '
             '<span class="m">∂L/∂y = 2y − λ = 0</span>, so <span class="m">x = y = λ/2</span>.</li>'
             '<li><strong>Substitute into the constraint.</strong> <span class="m">x + y = λ = 2</span>, so '
             '<span class="m">x = y = 1</span> and <span class="m">f = 2</span>.</li>'
             '<li><strong>Interpret the multiplier.</strong> With the constraint <span class="m">x + y = c</span> we would '
             'get <span class="m">x = y = c/2</span> and <span class="m">f = c<sup>2</sup>/2</span>, and at '
             '<span class="m">c = 2</span>, <span class="m">df/dc = c = 2 = λ</span>. The multiplier measures how much the '
             'objective changes when the constraint is relaxed by one unit, which is the same idea as the shadow price in a '
             'linear program.</li></ol>'),
            ('hata', '<p>Assuming that every point with zero gradient is a minimum. For <span class="m">f(x) = x<sup>3</sup></span> '
             'we have <span class="m">f′(0) = 0</span>, yet 0 is neither a minimum nor a maximum, and for '
             '<span class="m">f(x, y) = x<sup>2</sup> − y<sup>2</sup></span> the origin is a saddle point. A zero gradient '
             'only identifies a candidate. In a convex problem that candidate is guaranteed to be a minimum; in general, the '
             'second derivative (the Hessian) must also be checked.</p>'),
        ]),
        dict(baslik='Gradient descent, step size and Newton\'s method', govde=[
            'When no formula gives the solution, we proceed iteratively: pick a point, choose a direction and a step size, '
            'and move to a new point. <strong>Gradient descent</strong> uses the negative gradient as its direction: '
            '<span class="m">x ← x − η·f′(x)</span>, where the arrow means that x is replaced by the value on the right. The step size <span class="m">η</span> (called the learning rate '
            'in machine learning) determines whether the method succeeds. If it is too small, progress is slow; if it is too '
            'large, the method overshoots the minimum.',
            ('ornek', 'The effect of step size', '<p>For <span class="m">f(x) = x<sup>2</sup></span> we have '
             '<span class="m">f′(x) = 2x</span>, so the update is <span class="m">x ← (1 − 2η)·x</span>. We start at '
             '<span class="m">x = 1</span>.</p>'
             '<ul><li><span class="m">η = 0.1</span>: <span class="m">x ← 0.8x</span>, and the iterates '
             '<span class="m">0.8, 0.64, 0.512, …</span> approach zero slowly.</li>'
             '<li><span class="m">η = 0.5</span>: <span class="m">x ← 0</span>, reaching the solution in one step.</li>'
             '<li><span class="m">η = 1</span>: <span class="m">x ← −x</span>, so the iterates <span class="m">1, −1, 1, …</span> '
             'bounce back and forth without making progress.</li>'
             '<li><span class="m">η = 1.1</span>: <span class="m">x ← −1.2x</span>, and the iterates <span class="m">1, −1.2, 1.44, …</span> '
             'diverge.</li></ul>'
             '<p>In general, the method converges when <span class="m">|1 − 2η| &lt; 1</span>, that is, when '
             '<span class="m">0 &lt; η &lt; 1</span>. The more sharply curved the function, the smaller the step it '
             'tolerates: for <span class="m">f(x) = 5x<sup>2</sup></span> the condition becomes <span class="m">η &lt; 0.2</span>.</p>'),
            'A method that takes curvature into account is <strong>Newton\'s method</strong>. It approximates the function '
            'near the current point by a parabola and jumps straight to the bottom of that parabola: '
            '<span class="m">x ← x − f′(x)/f″(x)</span>, provided <span class="m">f″(x) &gt; 0</span>. In several variables the Hessian matrix takes the place of '
            '<span class="m">f″</span>, and quasi-Newton methods such as BFGS (Broyden, Fletcher, Goldfarb, Shanno) approximate the Hessian without computing it '
            'directly.',
            ('ornek', 'Newton versus gradient descent', '<p>The function <span class="m">f(x) = e<sup>x</sup> − 2x</span> is '
             'convex, with <span class="m">f′(x) = e<sup>x</sup> − 2</span> and <span class="m">f″(x) = e<sup>x</sup></span>. Its '
             'minimum is at <span class="m">x* = ln 2 ≈ 0.6931</span>, and both methods start from <span class="m">x = 0</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Newton.</strong> <span class="m">x<sub>1</sub> = 0 − (1 − 2)/1 = 1</span>; '
             '<span class="m">x<sub>2</sub> = 1 − 0.718/2.718 ≈ 0.7358</span>; '
             '<span class="m">x<sub>3</sub> ≈ 0.6940</span>; <span class="m">x<sub>4</sub> ≈ 0.69315</span>.</li>'
             '<li><strong>Gradient descent, <span class="m">η = 0.5</span>.</strong> '
             '<span class="m">x<sub>1</sub> = 0 − 0.5(1 − 2) = 0.5</span>; '
             '<span class="m">x<sub>2</sub> ≈ 0.6756</span>; <span class="m">x<sub>3</sub> ≈ 0.6930</span>; '
             '<span class="m">x<sub>4</sub> ≈ 0.69315</span>.</li>'
             '<li><strong>Interpretation.</strong> Here <span class="m">η = 0.5</span> happens to be a good choice: at the minimum '
             '<span class="m">f″(ln 2) = 2</span>, so <span class="m">1/f″ = 0.5</span> and each gradient step behaves much '
             'like a Newton step. Newton\'s method adapts its step size to the curvature automatically, whereas in gradient '
             'descent a person has to tune it.</li></ol>'
             '<p>Newton\'s method must compute the Hessian and solve a linear system with it at every step, which becomes '
             'expensive with millions of variables. This is why deep learning favors methods that use only the gradient: '
             'stochastic gradient descent, which estimates the gradient from a small part of the data at each step, and its '
             'refinements momentum and Adam (see <a href="Chapter_05_Deep_Learning.html">Deep Learning</a>).</p>'),
            ('hata', '<p>Assuming that a single fixed learning rate will work for every problem. In the example above, '
             '<span class="m">η = 1.1</span> diverges on one function and <span class="m">η = 0.1</span> converges '
             'slowly, and on a function with different curvature the same values behave quite differently. The step size '
             'has to be matched to the curvature of the problem, and the loss curve should be monitored.</p>'),
        ]),
    ],
    ozet=[
        'Optimization looks for the values of the variables that minimize or maximize an objective function while '
        'respecting the constraints; every problem is written in terms of variables, an objective and constraints.',
        'The optimum of a linear program lies at a vertex of the feasible region, and the shadow price of a constraint '
        'gives the value of the corresponding resource. Integer problems cannot be solved by rounding.',
        'In a convex problem every local minimum is global; convexity is checked with the second derivative, and a single '
        'pair that breaks the midpoint criterion shows that a function is not convex.',
        'In an equality-constrained problem, the Lagrange multiplier is an extra unknown solved for together with the '
        'constraint, and its value is the effect on the objective of relaxing the constraint. A zero gradient only '
        'identifies a candidate.',
        'In gradient descent the step size is decisive (too large and the method diverges); Newton\'s method uses '
        'curvature and converges in a few steps, but each step is expensive.',
    ],
    sorular=[
        ('Maximize <span class="m">x + 2y</span> subject to <span class="m">x + y ≤ 3</span>, <span class="m">y ≤ 2</span> '
         'and <span class="m">x, y ≥ 0</span>. Find the vertices and solve the problem.',
         'The vertices are <span class="m">(0,0)</span>, <span class="m">(3,0)</span>, <span class="m">(1,2)</span> '
         '(where <span class="m">y = 2</span> meets <span class="m">x + y = 3</span>) and <span class="m">(0,2)</span>, '
         'with objective values <span class="m">0, 3, 5, 4</span>. The best is <span class="m">(1, 2)</span>, with value 5.'),
        ('Is <span class="m">f(x) = x<sup>3</sup></span> convex? Use the points <span class="m">a = −2</span> and '
         '<span class="m">b = 0</span> with the midpoint criterion.',
         'The midpoint is <span class="m">−1</span>, with <span class="m">f(−1) = −1</span>, and the midpoint of the chord '
         'is at <span class="m">(−8 + 0)/2 = −4</span>. Since <span class="m">−1 ≤ −4</span> fails, '
         '<span class="m">x<sup>3</sup></span> is not convex (<span class="m">f″ = 6x</span> takes negative values).'),
        ('Minimize <span class="m">x<sup>2</sup> + 2y<sup>2</sup></span> subject to <span class="m">x + y = 3</span>, '
         'using a Lagrange multiplier.',
         '<span class="m">2x = λ</span> and <span class="m">4y = λ</span>, so <span class="m">x = 2y</span>. The '
         'constraint then gives <span class="m">3y = 3</span>, so <span class="m">y = 1</span>, <span class="m">x = 2</span>, '
         '<span class="m">f = 4 + 2 = 6</span> and <span class="m">λ = 4</span>. (With <span class="m">x + y = c</span> we '
         'get <span class="m">f = 2c<sup>2</sup>/3</span>, whose derivative at <span class="m">c = 3</span> is 4, in '
         'agreement with λ.)'),
        ('For <span class="m">f(x) = (x − 3)<sup>2</sup></span>, starting at <span class="m">x = 0</span> with '
         '<span class="m">η = 0.25</span>, take two steps of gradient descent. How many steps does Newton\'s method need?',
         '<span class="m">f′(x) = 2(x − 3)</span>, so <span class="m">x<sub>1</sub> = 0 − 0.25·(−6) = 1.5</span>; then '
         '<span class="m">f′(1.5) = −3</span> and <span class="m">x<sub>2</sub> = 1.5 + 0.75 = 2.25</span>. For Newton, '
         '<span class="m">f″ = 2</span> and <span class="m">x<sub>1</sub> = 0 − (−6)/2 = 3</span>: on a quadratic '
         'function it reaches the exact solution in one step.'),
        ('Gradient descent on <span class="m">f(x) = 5x<sup>2</sup></span> with <span class="m">η = 0.25</span> starts at '
         '<span class="m">x = 1</span>. Does it converge?',
         '<span class="m">f′ = 10x</span>, so the update is <span class="m">x ← (1 − 10η)x = −1.5x</span>. The iterates '
         '<span class="m">1, −1.5, 2.25, …</span> grow in magnitude, so the method diverges. Convergence requires '
         '<span class="m">|1 − 10η| &lt; 1</span>, that is, <span class="m">η &lt; 0.2</span>.'),
        ('A logistics company solves a linear program and gets 7.6 trucks, but the number of trucks must be a whole number. '
         'Is rounding up to 8 good enough? Think back to the knapsack example (values 60, 100, 120; weights 10, 20, 30; '
         'capacity 50).',
         'Not necessarily. In the knapsack, the linear solution has value 240 while the best integer solution is 220, and '
         'rounding can even drop to 160 (60 below the best). Rounding can violate constraints or end up far from the '
         'optimum, which is why integer programming and methods such as branch and bound are needed.'),
    ],
    ileri=[
        'S. Boyd and L. Vandenberghe, <em>Convex Optimization</em> (2004), Chapters 2–4: covers convex sets, functions and '
        'problems in far greater depth and with more examples than these notes; the book can be downloaded free from the '
        'authors\' page.',
        'D. Bertsimas and J. Tsitsiklis, <em>Introduction to Linear Optimization</em> (1997): a step-by-step treatment of '
        'the simplex method, duality and sensitivity analysis.',
        'J. Nocedal and S. Wright, <em>Numerical Optimization</em> (2nd ed., 2006): covers gradient, Newton and '
        'quasi-Newton methods, step size selection and convergence analysis.',
    ],
)
