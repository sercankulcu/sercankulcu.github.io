# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 33 lecture notes: the question, history and core concepts of '
             'Optimization; linear programming solved graphically, convexity and Lagrange multipliers, step size in '
             'gradient descent and Newton\'s method; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A factory makes two products; machine hours and labor are limited, and the profit differs by product. The '
          'manager\'s question is simple: how many of each should we make? An engineer training a neural network is '
          'asking a similar question: which values of millions of weights make the loss smallest? Optimization is the '
          'course that writes both questions in the same language, an objective function and constraints, and solves '
          'them. These notes introduce the course and work through its three core ideas with small examples you can '
          'compute by hand.'),
    ciktilar=[
        ('Formulating problems', 'Write a problem stated in words as variables, an objective function and constraints.'),
        ('Linear programming', 'Solve a two-variable linear program graphically and show that the optimum lies at a '
                               'vertex.'),
        ('Convexity and optimality', 'Check whether a function is convex; solve a simple equality-constrained problem '
                                     'with a Lagrange multiplier.'),
        ('Gradient methods', 'Carry out a few steps of gradient descent by hand, show how step size affects '
                             'convergence, and tell a Newton step apart.'),
        ('Place of the course', 'State what separates optimization from machine learning, evolutionary optimization, '
                                'reinforcement learning and artificial intelligence.'),
    ],
    giris=[
        'The question of optimization is: <em>among the values I can choose, without breaking the limits I must respect, '
        'which is best?</em> "Best" is measured by a number: cost, loss, profit, time. The formula that gives this number '
        'is the <strong>objective function</strong>. The values we may choose are the <em>variables</em>, and the limits '
        'we must respect are the <em>constraints</em>. Splitting a problem into these three parts is the first habit of '
        'the course: what am I choosing, what am I minimizing or maximizing, and what limits apply?',
        'The same problem can often be written in several ways, and the way it is written decides whether it is easy or '
        'hard to solve. If the objective and constraints are linear, the problem is a linear program and is solved '
        'reliably even at very large scale. If the objective is a convex function, every local optimum is also the global '
        'optimum, so a method cannot "get stuck". Outside these easy classes (neural network losses, integer decisions) '
        'the guarantees weaken, and intuition, experiments and a good choice of method come into play.',
        ('h3', 'Two sides of the course'),
        'The course joins two traditions in one theory: operations research (production, transport, scheduling) and '
        'machine learning (loss functions, stochastic gradient). The first focuses on constrained, usually linear or '
        'convex problems; the second on problems with very many variables that are unconstrained but not convex. Their '
        'shared tools are the gradient, the Hessian and convexity. The <a href="Chapter_03_Machine_Learning.html">Machine '
        'Learning</a> course uses training as a given; this course opens up the mathematics behind it.',
    ],
    cekirdek=[
        dict(baslik='Objective, constraints and linear programming', govde=[
            'A <em>linear program</em> maximizes or minimizes a linear objective function over a region bounded by linear '
            'inequalities. With two variables we can draw the problem in the plane: each inequality is a half-plane, and '
            'their intersection is a polygon called the <strong>feasible region</strong>. The lines of constant objective '
            'value are parallel; we slide such a line in the direction of increasing profit and look at the last point of '
            'the region it touches.',
            ('tanim', 'Vertex theorem', 'If the feasible region is bounded and not empty, the best value of a linear '
             'objective is attained at a <strong>vertex</strong> of the region. So it is enough to try the vertices; the '
             'simplex method does this systematically by moving from vertex to vertex along edges.'),
            ('ornek', 'A production plan', '<p>A workshop makes two products; <span class="m">x</span> and '
             '<span class="m">y</span> are the quantities. Profit is <span class="m">2x + 3y</span> (the values are '
             'illustrative). Machine time: <span class="m">x + y ≤ 4</span>; labor: <span class="m">x + 3y ≤ 6</span>; '
             'also <span class="m">x, y ≥ 0</span>. Maximize the profit.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Find the vertices.</strong> The axes and the two lines give four vertices: '
             '<span class="m">(0, 0)</span>; <span class="m">x + y = 4</span> meets <span class="m">y = 0</span> at '
             '<span class="m">(4, 0)</span>; <span class="m">x + 3y = 6</span> meets <span class="m">x = 0</span> at '
             '<span class="m">(0, 2)</span>; the two lines meet where, subtracting, <span class="m">2y = 2</span>, so '
             '<span class="m">y = 1</span> and <span class="m">x = 3</span>.</li>'
             '<li><strong>Evaluate the objective.</strong> <span class="m">(0,0) → 0</span>, '
             '<span class="m">(4,0) → 8</span>, <span class="m">(3,1) → 9</span>, <span class="m">(0,2) → 6</span>.</li>'
             '<li><strong>Pick the best.</strong> The largest profit is <span class="m">9</span> at the vertex '
             '<span class="m">(3, 1)</span>: 3 units of the first product, 1 of the second. Both constraints are fully '
             'used there.</li></ol>'
             '<p>The number of vertices grows quickly with variables and constraints, so real problems use the simplex or an '
             'interior point method instead of counting vertices.</p>'),
            ('h3', 'Shadow price: the value of a constraint'),
            'The most useful by-product of linear programming is <strong>sensitivity</strong> information. If machine time '
            'goes from 4 hours to 5, the feasible region grows. The new vertex is where <span class="m">x + y = 5</span> '
            'meets <span class="m">x + 3y = 6</span>: <span class="m">y = 0.5</span>, <span class="m">x = 4.5</span>; '
            'profit <span class="m">2·4.5 + 3·0.5 = 10.5</span>. One extra hour of machine time raised the profit by '
            '<span class="m">1.5</span>. This number is the <em>shadow price</em> of the machine constraint and equals the '
            'matching variable of the dual problem: from <span class="m">y<sub>1</sub> + y<sub>2</sub> = 2</span> and '
            '<span class="m">y<sub>1</sub> + 3y<sub>2</sub> = 3</span> we get <span class="m">y<sub>1</sub> = 1.5</span>, '
            '<span class="m">y<sub>2</sub> = 0.5</span>. A shadow price holds for small changes and answers the question '
            '"what is the most worth paying for one more unit of this resource?"',
            ('hata', '<p>Solving an integer problem as a linear one and rounding the result. In the classic knapsack '
             'example let the values be 60, 100, 120, the weights 10, 20, 30 and the capacity 50; each item can be taken '
             'once. In the linear relaxation the first two items are taken whole and two thirds of the third: value '
             '<span class="m">60 + 100 + 80 = 240</span>. But if items cannot be split, the first two give '
             '<span class="m">160</span>, the last two give <span class="m">220</span>; the best is '
             '<span class="m">220</span>. Rounding the fractional solution (dropping the third item) gives '
             '<span class="m">160</span>, far from the best.</p>'),
        ]),
        dict(baslik='Convexity and optimality conditions', govde=[
            'Convexity is the most important structural property in optimization. A <em>set</em> is convex if it contains '
            'the line segment joining any two of its points. A <em>function</em> is convex if the chord between any two '
            'points of its graph lies on or above the graph.',
            ('tanim', 'Convex function', '<p>For all <span class="m">a, b</span> and <span class="m">0 ≤ t ≤ 1</span>: '
             '<span class="m">f(ta + (1−t)b) ≤ t·f(a) + (1−t)·f(b)</span>. For a twice-differentiable function this means '
             'the second derivative (the Hessian, in several variables) is nowhere negative. In a convex problem every '
             'local minimum is also a global minimum.</p>'),
            ('ornek', 'Checking convexity', '<p>Let us test two functions with the midpoint criterion '
             '(<span class="m">t = 1/2</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong><span class="m">f(x) = x<sup>2</sup></span>.</strong> <span class="m">a = 1</span>, '
             '<span class="m">b = 3</span>: the midpoint is 2, <span class="m">f(2) = 4</span>; the middle of the chord is '
             '<span class="m">(1 + 9)/2 = 5</span>. <span class="m">4 ≤ 5</span> holds. Also '
             '<span class="m">f″ = 2 ≥ 0</span>: convex.</li>'
             '<li><strong><span class="m">f(x) = x<sup>4</sup> − 2x<sup>2</sup></span>.</strong> '
             '<span class="m">a = −1</span>, <span class="m">b = 1</span>: the midpoint is 0, <span class="m">f(0) = 0</span>; '
             'the middle of the chord is <span class="m">(−1 + −1)/2 = −1</span>. <span class="m">0 ≤ −1</span> fails: not '
             'convex. Indeed <span class="m">f″(x) = 12x<sup>2</sup> − 4</span> is negative near the origin.</li>'
             '<li><strong>Consequence.</strong> The second function has two separate valleys, '
             '<span class="m">x = −1</span> and <span class="m">x = 1</span>, both with <span class="m">f = −1</span>. '
             'Gradient descent picks the valley according to its starting point. In a convex problem there is no such '
             'dilemma.</li></ol>'),
            ('h3', 'A constrained problem: the Lagrange multiplier'),
            'When the constraint is an equality, at the optimum the gradient of the objective is parallel to the gradient of '
            'the constraint: the objective cannot improve any further along the constraint surface. We write this by setting '
            'the gradient of <span class="m">L(x, λ) = f(x) − λ·g(x)</span> to zero; <span class="m">λ</span> is the Lagrange '
            'multiplier. The generalization of the same idea to inequality constraints is the KKT conditions.',
            ('ornek', 'Solving with a Lagrange multiplier', '<p>Minimize <span class="m">x<sup>2</sup> + y<sup>2</sup></span> '
             'subject to <span class="m">x + y = 2</span>. In other words, find the point of the line closest to the '
             'origin.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Lagrangian.</strong> <span class="m">L = x<sup>2</sup> + y<sup>2</sup> − λ(x + y − 2)</span>.</li>'
             '<li><strong>Set derivatives to zero.</strong> <span class="m">∂L/∂x = 2x − λ = 0</span>, '
             '<span class="m">∂L/∂y = 2y − λ = 0</span>; so <span class="m">x = y = λ/2</span>.</li>'
             '<li><strong>Insert the constraint.</strong> <span class="m">x + y = λ = 2</span>, hence '
             '<span class="m">x = y = 1</span>, <span class="m">f = 2</span>.</li>'
             '<li><strong>Interpret the multiplier.</strong> With the constraint <span class="m">x + y = c</span> we would '
             'get <span class="m">x = y = c/2</span> and <span class="m">f = c<sup>2</sup>/2</span>; at '
             '<span class="m">c = 2</span>, <span class="m">df/dc = c = 2 = λ</span>. The multiplier is the effect on the '
             'objective of relaxing the constraint by one unit, the same idea as the shadow price in a linear '
             'program.</li></ol>'),
            ('hata', '<p>Assuming every point with zero gradient is a minimum. For <span class="m">f(x) = x<sup>3</sup></span> '
             'we have <span class="m">f′(0) = 0</span> but 0 is neither a minimum nor a maximum; for '
             '<span class="m">f(x, y) = x<sup>2</sup> − y<sup>2</sup></span> the origin is a saddle point. A zero gradient '
             'is only a candidate; in a convex problem the candidate is certainly a minimum, in general the second '
             'derivative (the Hessian) must be checked as well.</p>'),
        ]),
        dict(baslik='Gradient descent, step size and Newton\'s method', govde=[
            'When we cannot find the solution by a formula we proceed iteratively: choose a point, decide a direction and a '
            'step size, move to the new point. <strong>Gradient descent</strong> uses the negative gradient as the '
            'direction: <span class="m">x ← x − η·f′(x)</span>. The step size <span class="m">η</span> (the learning rate '
            'in machine learning) decides the success of the method; too small and it is slow, too large and it overshoots '
            'the minimum.',
            ('ornek', 'The effect of step size', '<p>For <span class="m">f(x) = x<sup>2</sup></span> we have '
             '<span class="m">f′(x) = 2x</span>, so the update is <span class="m">x ← (1 − 2η)·x</span>. Start at '
             '<span class="m">x = 1</span>.</p>'
             '<ul><li><span class="m">η = 0.1</span>: <span class="m">x ← 0.8x</span>; the steps '
             '<span class="m">0.8, 0.64, 0.512, …</span> approach zero slowly.</li>'
             '<li><span class="m">η = 0.5</span>: <span class="m">x ← 0</span>; the solution in one step.</li>'
             '<li><span class="m">η = 1</span>: <span class="m">x ← −x</span>; <span class="m">1, −1, 1, …</span> '
             'oscillates in place.</li>'
             '<li><span class="m">η = 1.1</span>: <span class="m">x ← −1.2x</span>; <span class="m">1, −1.2, 1.44, …</span> '
             'diverges.</li></ul>'
             '<p>General rule: it converges when <span class="m">|1 − 2η| &lt; 1</span>, that is '
             '<span class="m">0 &lt; η &lt; 1</span>. The more curved the function, the smaller the allowed step: for '
             '<span class="m">f(x) = 5x<sup>2</sup></span> the condition is <span class="m">η &lt; 0.2</span>.</p>'),
            'The method that takes curvature into account is <strong>Newton\'s method</strong>. It approximates the function '
            'at the current point by a parabola and jumps to the bottom of the parabola: '
            '<span class="m">x ← x − f′(x)/f″(x)</span>. In several variables the Hessian matrix replaces '
            '<span class="m">f″</span>; quasi-Newton methods such as BFGS estimate the Hessian without computing it.',
            ('ornek', 'Newton versus gradient descent', '<p><span class="m">f(x) = e<sup>x</sup> − 2x</span> is convex; '
             '<span class="m">f′(x) = e<sup>x</sup> − 2</span>, <span class="m">f″(x) = e<sup>x</sup></span>. The minimum '
             'is at <span class="m">x* = ln 2 ≈ 0.6931</span>. Both methods start at <span class="m">x = 0</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Newton.</strong> <span class="m">x<sub>1</sub> = 0 − (1 − 2)/1 = 1</span>; '
             '<span class="m">x<sub>2</sub> = 1 − 0.718/2.718 ≈ 0.7358</span>; '
             '<span class="m">x<sub>3</sub> ≈ 0.6940</span>; <span class="m">x<sub>4</sub> ≈ 0.69315</span>.</li>'
             '<li><strong>Gradient descent, <span class="m">η = 0.5</span>.</strong> '
             '<span class="m">x<sub>1</sub> = 0 − 0.5(1 − 2) = 0.5</span>; '
             '<span class="m">x<sub>2</sub> ≈ 0.6756</span>; <span class="m">x<sub>3</sub> ≈ 0.6930</span>; '
             '<span class="m">x<sub>4</sub> ≈ 0.69315</span>.</li>'
             '<li><strong>Reading.</strong> Here <span class="m">η = 0.5</span> happens to be a good choice: at the minimum '
             '<span class="m">f″(ln 2) = 2</span>, so <span class="m">1/f″ = 0.5</span> and gradient descent resembles a '
             'Newton step. Newton tunes its own step size to the curvature; in gradient descent a person does the '
             'tuning.</li></ol>'
             '<p>At every step Newton must compute the Hessian and invert it; with millions of variables this is expensive. '
             'That is why deep learning prefers methods that use only the gradient, such as stochastic gradient, momentum '
             'and Adam.</p>'),
            ('hata', '<p>Assuming one fixed learning rate will work on every problem. In the example above '
             '<span class="m">η = 1.1</span> diverges on one function and <span class="m">η = 0.1</span> converges '
             'slowly; on a function with different curvature the same number behaves quite differently. The step size is '
             'tuned to the curvature of the problem, and the loss curve is watched.</p>'),
        ]),
    ],
    ozet=[
        'Optimization searches for the values of the variables that minimize or maximize an objective function while '
        'respecting constraints; a problem is written as variables, objective and constraints.',
        'The optimum of a linear program lies at a vertex of the feasible region; the shadow price of a constraint '
        'tells the value of a resource. Integer problems are not solved by rounding.',
        'In a convex problem every local minimum is global; convexity is checked with the midpoint criterion or the '
        'second derivative.',
        'In an equality-constrained problem the Lagrange multiplier is an extra unknown solved together with the '
        'constraint; its value is the effect on the objective of relaxing the constraint. A zero gradient is only a '
        'candidate.',
        'In gradient descent the step size is decisive (too large and it diverges); Newton\'s method uses curvature and '
        'converges in few steps but each step is expensive.',
    ],
    sorular=[
        ('Maximize <span class="m">x + 2y</span> subject to <span class="m">x + y ≤ 3</span>, <span class="m">y ≤ 2</span>, '
         '<span class="m">x, y ≥ 0</span>. Find the vertices and solve.',
         'Vertices: <span class="m">(0,0)</span>, <span class="m">(3,0)</span>, <span class="m">(1,2)</span> '
         '(<span class="m">y = 2</span> meets <span class="m">x + y = 3</span>), <span class="m">(0,2)</span>. '
         'Objective values <span class="m">0, 3, 5, 4</span>. The best is <span class="m">(1, 2)</span>, value 5.'),
        ('Is <span class="m">f(x) = x<sup>3</sup></span> convex, using the points <span class="m">a = −2</span>, '
         '<span class="m">b = 0</span> and the midpoint criterion?',
         'The midpoint is <span class="m">−1</span>, <span class="m">f(−1) = −1</span>; the middle of the chord is '
         '<span class="m">(−8 + 0)/2 = −4</span>. <span class="m">−1 ≤ −4</span> fails, so '
         '<span class="m">x<sup>3</sup></span> is not convex (<span class="m">f″ = 6x</span> takes negative values).'),
        ('Minimize <span class="m">x<sup>2</sup> + 2y<sup>2</sup></span> subject to <span class="m">x + y = 3</span>. '
         'Solve with a Lagrange multiplier.',
         '<span class="m">2x = λ</span>, <span class="m">4y = λ</span>; so <span class="m">x = 2y</span>. From the '
         'constraint <span class="m">3y = 3</span>, <span class="m">y = 1</span>, <span class="m">x = 2</span>, '
         '<span class="m">f = 4 + 2 = 6</span>, <span class="m">λ = 4</span>. (With <span class="m">x + y = c</span> we '
         'get <span class="m">f = 2c<sup>2</sup>/3</span>, whose derivative at <span class="m">c = 3</span> is 4: it '
         'agrees with λ.)'),
        ('<span class="m">f(x) = (x − 3)<sup>2</sup></span>, start at <span class="m">x = 0</span>, '
         '<span class="m">η = 0.25</span>. Take two gradient descent steps. How many steps does Newton\'s method need?',
         '<span class="m">f′(x) = 2(x − 3)</span>. <span class="m">x<sub>1</sub> = 0 − 0.25·(−6) = 1.5</span>; '
         '<span class="m">f′(1.5) = −3</span>, <span class="m">x<sub>2</sub> = 1.5 + 0.75 = 2.25</span>. Newton: '
         '<span class="m">f″ = 2</span>, <span class="m">x<sub>1</sub> = 0 − (−6)/2 = 3</span>; for a quadratic '
         'function, the exact solution in one step.'),
        ('Gradient descent on <span class="m">f(x) = 5x<sup>2</sup></span> with <span class="m">η = 0.25</span> starts at '
         '<span class="m">x = 1</span>. Does it converge?',
         '<span class="m">f′ = 10x</span>, the update is <span class="m">x ← (1 − 10η)x = −1.5x</span>. The iterates '
         '<span class="m">1, −1.5, 2.25, …</span> grow in size: it diverges. Convergence needs '
         '<span class="m">|1 − 10η| &lt; 1</span>, that is <span class="m">η &lt; 0.2</span>.'),
        ('A logistics company finds 7.6 trucks in the solution of a linear program, but the number of trucks must be an '
         'integer. Is rounding to 8 enough? Think of the knapsack example (values 60, 100, 120; weights 10, 20, 30; '
         'capacity 50).',
         'Not always. In the knapsack the linear solution has value 240 while the best integer solution is 220; and '
         'rounding can even fall to 160 (60 below the best). Rounding can break constraints or stay far from the '
         'optimum, which is why integer programming and methods such as branch and bound are needed.'),
    ],
    ileri=[
        'S. Boyd and L. Vandenberghe, <em>Convex Optimization</em> (2004), Chapters 2–4: convex sets, functions and '
        'problems, in far more depth and with more examples than these notes; the book is free to download from the '
        'authors\' page.',
        'D. Bertsimas and J. Tsitsiklis, <em>Introduction to Linear Optimization</em> (1997): teaches the simplex method, '
        'duality and sensitivity analysis step by step.',
        'J. Nocedal and S. Wright, <em>Numerical Optimization</em> (2nd ed., 2006): gives gradient, Newton and '
        'quasi-Newton methods, step size selection and convergence analysis.',
    ],
)
