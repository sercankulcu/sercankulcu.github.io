# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 31 lecture notes: the question, history and core concepts of Linear '
             'Algebra; vectors, dot products and matrix multiplication, eigenvalues and eigenvectors, the singular value '
             'decomposition; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A movie recommender keeps the ratings that millions of users gave to millions of films in a single table. That '
          'table is a matrix, and how alike two users\' tastes are is measured by the angle between two vectors. Linear '
          'algebra is the course that teaches how to understand such tables and the directions hidden in them: turning '
          'data into vectors, transforming it with matrices, and breaking a matrix into meaningful parts. These notes '
          'introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Vectors and dot products', 'Compute the dot product and norm of vectors and the cosine of the angle between '
                                     'them; recognize perpendicular vectors.'),
        ('Matrix multiplication', 'Compute by hand how a matrix transforms a vector; write a neural network layer as a '
                                  'matrix product.'),
        ('Systems and least squares', 'Set up and solve the normal equations to fit the best line to three points, and '
                                      'explain why the error is perpendicular.'),
        ('Eigenvalues and SVD', 'Find the eigenvalues and eigenvectors of a 2×2 matrix; build the best low-rank '
                                'approximation from the singular values of a matrix.'),
        ('Place of the course', 'State how linear algebra relates to optimization, probability, machine learning and '
                                'computer graphics, and where it differs from them.'),
    ],
    giris=[
        'The question of linear algebra is this: if data is a list of numbers, what can we do with those numbers, and how '
        'can we understand what we did? A grayscale image is a list of pixel values, a word embedding is a few hundred '
        'numbers, a user is a list of the ratings they gave. All of these are vectors; stacking vectors gives a matrix. '
        'The course teaches which operations on these objects make sense beyond adding and scaling, what they mean '
        'geometrically, and how to compute them.',
        'Two main ideas run through the course. The first is that a matrix is less a table of numbers than a '
        '<em>transformation</em>: it takes a vector and turns it into another, and because it is linear its whole '
        'behavior is stored in a handful of numbers. The second is that a matrix that looks complicated is often a '
        'combination of simple pieces: the eigenvalue decomposition and the singular value decomposition (SVD) split a '
        'matrix into parts that each work along a single direction. By the end of the course you should be able to look '
        'at a matrix and say what it does.',
        ('h3', 'Why a calculator is not enough'),
        'Libraries already multiply, solve and decompose. But interpreting the result, knowing which operation is stable '
        'in which situation, and spotting shape or rank errors takes theory. For example, a data matrix with two nearly '
        'identical features has low rank, and a least squares problem built on it is ill-conditioned; this is hard to see '
        'from strangely large coefficients alone. The course teaches you to see such warnings in advance.',
    ],
    cekirdek=[
        dict(baslik='Vectors, dot products and matrix multiplication', govde=[
            'A vector is an ordered list of numbers; geometrically it is a point in space, or the arrow from the origin to '
            'that point. The <strong>dot product</strong> of two vectors is the sum of the products of matching entries. '
            'The <strong>norm</strong> (length) of a vector is the square root of its dot product with itself, and the '
            'cosine of the angle between two vectors is their dot product divided by the product of the norms.',
            ('tanim', 'Dot product, norm and cosine similarity', '<span class="m">a · b = Σ a<sub>i</sub>b<sub>i</sub></span>; '
             '<span class="m">‖a‖ = √(a · a)</span>; <span class="m">cos θ = (a · b) / (‖a‖ ‖b‖)</span>. '
             'If the dot product is zero the vectors are <em>perpendicular</em> (orthogonal).'),
            ('ornek', 'Similarity of vectors in three dimensions', '<p>Take three items described by three features (the '
             'values are illustrative): <span class="m">u = (1, 2, 2)</span>, <span class="m">v = (2, 1, 2)</span>, '
             '<span class="m">w = (2, −2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Norms.</strong> <span class="m">‖u‖ = √(1 + 4 + 4) = 3</span>; '
             '<span class="m">‖v‖ = √(4 + 1 + 4) = 3</span>; <span class="m">‖w‖ = √(4 + 4 + 1) = 3</span>.</li>'
             '<li><strong>Dot products.</strong> <span class="m">u · v = 2 + 2 + 4 = 8</span>; '
             '<span class="m">u · w = 2 − 4 + 2 = 0</span>.</li>'
             '<li><strong>Cosines.</strong> <span class="m">cos θ(u, v) = 8/9 ≈ 0.89</span> (an angle of about 27°): '
             'they are very similar. <span class="m">cos θ(u, w) = 0</span>: perpendicular, that is, independent '
             'directions.</li></ol>'
             '<p>In recommender systems and word embeddings, "similarity" is very often exactly this cosine.</p>'),
            'Matrix multiplication is the dot product in bulk. An <span class="m">m × n</span> matrix '
            '<span class="m">A</span> turns an <span class="m">n</span>-dimensional vector <span class="m">x</span> into an '
            '<span class="m">m</span>-dimensional vector <span class="m">Ax</span>; each entry of the result is the dot '
            'product of a row of <span class="m">A</span> with <span class="m">x</span>. The same result can be seen as a '
            'weighted sum of the columns of <span class="m">A</span> with the entries of <span class="m">x</span> as weights. '
            'This second view is the source of the sentence "a matrix product is a linear combination of columns" and the '
            'starting point of rank and basis.',
            ('ornek', 'A neural network layer', '<p>A layer multiplies its input by a weight matrix '
             '<span class="m">W</span>, adds a bias <span class="m">b</span> and applies ReLU (negatives become zero). Let '
             '<span class="m">W = [[1, 0, 2], [−1, 1, 0]]</span>, <span class="m">b = (−8, 0)</span> and the input '
             '<span class="m">x = (1, 2, 3)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Row times input.</strong> <span class="m">Wx = (1·1 + 0·2 + 2·3, −1·1 + 1·2 + 0·3) = (7, 1)</span>.</li>'
             '<li><strong>Bias.</strong> <span class="m">Wx + b = (7 − 8, 1 + 0) = (−1, 1)</span>.</li>'
             '<li><strong>ReLU.</strong> <span class="m">(0, 1)</span>.</li></ol>'
             '<p>A three-dimensional input became a two-dimensional output. In real networks <span class="m">W</span> has '
             'hundreds of rows and columns, but this is the work every layer does.</p>'),
            ('h3', 'Linear systems and least squares'),
            'The system <span class="m">Ax = b</span> asks: "which combination of the columns of <span class="m">A</span> '
            'gives <span class="m">b</span>?" Data almost always outnumbers the unknowns, so the system has no exact '
            'solution; we then look for the <span class="m">x</span> that minimizes the squared error. The error is smallest '
            'when the error vector is perpendicular to every column of <span class="m">A</span>; this condition gives the '
            '<strong>normal equations</strong>: <span class="m">AᵀA x = Aᵀb</span>.',
            ('ornek', 'Fitting a line to three points', '<p>Fit <span class="m">y = c + d·x</span> to the points '
             '<span class="m">(1, 1), (2, 2), (3, 2)</span>. The rows of <span class="m">A</span> are '
             '<span class="m">(1, 1), (1, 2), (1, 3)</span> and <span class="m">b = (1, 2, 2)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Normal equations.</strong> <span class="m">AᵀA = [[3, 6], [6, 14]]</span>, '
             '<span class="m">Aᵀb = (5, 11)</span>; that is, <span class="m">3c + 6d = 5</span> and '
             '<span class="m">6c + 14d = 11</span>.</li>'
             '<li><strong>Solution.</strong> The determinant is <span class="m">42 − 36 = 6</span>. '
             '<span class="m">c = (14·5 − 6·11)/6 = 2/3</span>, <span class="m">d = (3·11 − 6·5)/6 = 1/2</span>.</li>'
             '<li><strong>Line and error.</strong> The line\'s values are <span class="m">7/6, 5/3, 13/6</span>; the errors '
             '(actual − predicted) are <span class="m">−1/6, 1/3, −1/6</span>; the sum of squares is '
             '<span class="m">6/36 = 1/6</span>.</li>'
             '<li><strong>Checking perpendicularity.</strong> The errors sum to <span class="m">−1/6 + 1/3 − 1/6 = 0</span> '
             'and their x-weighted sum is <span class="m">−1/6 + 2/3 − 1/2 = 0</span>: the error is perpendicular to both '
             'columns.</li></ol>'),
            ('hata', '<p>Always solving least squares by forming <span class="m">AᵀA</span> and inverting it. The normal '
             'equations are fine for small examples, but <span class="m">AᵀA</span> squares the condition number; if the '
             'features are close to each other the result can be badly damaged. In practice the problem is solved with QR '
             'or SVD (this is how <code>numpy.linalg.lstsq</code> works).</p>'),
        ]),
        dict(baslik='Eigenvalues and eigenvectors', govde=[
            'Most vectors change both direction and length when multiplied by a matrix. Some special vectors keep their '
            'direction and are only stretched or shrunk. A nonzero vector <span class="m">v</span> with '
            '<span class="m">Av = λv</span> is an <strong>eigenvector</strong>, and the number <span class="m">λ</span> is '
            'its <strong>eigenvalue</strong>. Eigenvectors give the matrix\'s "natural axes" and eigenvalues the scale '
            'factors along those axes.',
            ('tanim', 'The eigenvalue equation', 'The values <span class="m">λ</span> that satisfy the characteristic '
             'equation <span class="m">det(A − λI) = 0</span> are the eigenvalues. The trace (sum of the diagonal) equals '
             'the sum of the eigenvalues and the determinant equals their product.'),
            ('ornek', 'Eigenvalues of a 2×2 matrix', '<p>Let <span class="m">A = [[2, 1], [1, 2]]</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Characteristic equation.</strong> <span class="m">det(A − λI) = (2 − λ)<sup>2</sup> − 1 = '
             'λ<sup>2</sup> − 4λ + 3 = (λ − 3)(λ − 1) = 0</span>; so <span class="m">λ = 3</span> and '
             '<span class="m">λ = 1</span>. (Check: the sum 4 is the trace, the product 3 is the determinant.)</li>'
             '<li><strong>Eigenvector for λ = 3.</strong> <span class="m">(A − 3I)v = 0</span> gives '
             '<span class="m">−v<sub>1</sub> + v<sub>2</sub> = 0</span>; <span class="m">v = (1, 1)</span>.</li>'
             '<li><strong>Eigenvector for λ = 1.</strong> <span class="m">v<sub>1</sub> + v<sub>2</sub> = 0</span>; '
             '<span class="m">v = (1, −1)</span>.</li>'
             '<li><strong>Check.</strong> <span class="m">A(1, 1) = (3, 3) = 3·(1, 1)</span> and '
             '<span class="m">A(1, −1) = (1, −1) = 1·(1, −1)</span>.</li></ol>'
             '<p>The matrix triples vectors along <span class="m">(1, 1)</span> and leaves the <span class="m">(1, −1)</span> '
             'direction as it is. The two eigenvectors are perpendicular because the matrix is symmetric.</p>'),
            'Eigenvectors also tell us what happens when a matrix is applied again and again. If a vector is written as a '
            'combination of eigenvectors, applying <span class="m">A</span> <span class="m">k</span> times multiplies each '
            'component by <span class="m">λ<sup>k</sup></span>. The component with the largest eigenvalue eventually '
            'dominates. PageRank, the steady state of Markov chains and vibration modes all come from this observation.',
            ('ornek', 'A weather chain and its steady state', '<p>Suppose a sunny day is followed by a sunny day with '
             'probability 0.9, and a rainy day is followed by a sunny day with probability 0.5. The state of the day '
             '(sunny, rainy) is a probability vector, multiplied every day by '
             '<span class="m">P = [[0.9, 0.5], [0.1, 0.5]]</span> (the values are illustrative). The start is a rainy day: '
             '<span class="m">(0, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>First days.</strong> <span class="m">(0.5, 0.5)</span> → <span class="m">(0.7, 0.3)</span> → '
             '<span class="m">(0.78, 0.22)</span> → <span class="m">(0.812, 0.188)</span>.</li>'
             '<li><strong>Steady state.</strong> <span class="m">Pπ = π</span>, an eigenvector with eigenvalue 1: '
             '<span class="m">0.9a + 0.5b = a</span> and <span class="m">a + b = 1</span> give '
             '<span class="m">a = 5/6 ≈ 0.833</span>, <span class="m">b = 1/6</span>.</li>'
             '<li><strong>Speed of convergence.</strong> The second eigenvalue is, from the trace, '
             '<span class="m">1.4 − 1 = 0.4</span>; the gap to the steady value shrinks by a factor of 0.4 each day: '
             '<span class="m">0.333 → 0.133 → 0.053</span>.</li></ol>'
             '<p>In the long run the starting condition is forgotten and the chain converges to the dominant '
             'eigenvector.</p>'),
            ('hata', '<p>Assuming every square matrix has enough independent eigenvectors. The matrix '
             '<span class="m">[[1, 1], [0, 1]]</span> has the single eigenvalue 1 and its eigenvectors lie only along '
             '<span class="m">(1, 0)</span>; it cannot be diagonalized. Symmetric matrices do not have this problem, which '
             'is why the course gives them a week of their own.</p>'),
        ]),
        dict(baslik='The singular value decomposition (SVD)', govde=[
            'Eigenvalues behave well only for square matrices, and mostly symmetric ones. Data matrices are rectangular. '
            'The SVD works for every matrix: any matrix <span class="m">A</span> can be written as '
            '<span class="m">A = UΣVᵀ</span>. <span class="m">V</span> and <span class="m">U</span> are rotation (or '
            'reflection) matrices; <span class="m">Σ</span> is a scaling matrix with the <em>singular values</em> on its '
            'diagonal in decreasing order. So every linear transformation is a rotation, a scaling along the axes and '
            'another rotation.',
            ('tanim', 'Singular values and low-rank approximation', 'The singular values are <span class="m">σ<sub>i</sub> = '
             '√(eigenvalues of AᵀA)</span>. Rebuilding <span class="m">A</span> from only its <span class="m">k</span> '
             'largest singular values gives the rank-<span class="m">k</span> matrix closest to <span class="m">A</span> '
             '(Eckart-Young).'),
            ('ornek', 'The SVD of a matrix and its rank-1 approximation', '<p>Let <span class="m">A = [[3, 0], [4, 5]]</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>AᵀA.</strong> <span class="m">AᵀA = [[25, 20], [20, 25]]</span>. Its eigenvalues are '
             '<span class="m">45</span> and <span class="m">5</span>, with eigenvectors <span class="m">(1, 1)/√2</span> '
             'and <span class="m">(1, −1)/√2</span> (the matrix is symmetric, so they are found as in the previous '
             'section).</li>'
             '<li><strong>Singular values.</strong> <span class="m">σ<sub>1</sub> = √45 ≈ 6.71</span>, '
             '<span class="m">σ<sub>2</sub> = √5 ≈ 2.24</span>. (Note: the eigenvalues of <span class="m">A</span> itself '
             'are 3 and 5; they are not the singular values.)</li>'
             '<li><strong>Left vectors.</strong> <span class="m">u<sub>1</sub> = Av<sub>1</sub>/σ<sub>1</sub> = '
             '(1, 3)/√10</span>, <span class="m">u<sub>2</sub> = Av<sub>2</sub>/σ<sub>2</sub> = (3, −1)/√10</span>.</li>'
             '<li><strong>Rank-1 approximation.</strong> <span class="m">A<sub>1</sub> = σ<sub>1</sub> u<sub>1</sub> '
             'v<sub>1</sub>ᵀ = 1.5 · [[1, 1], [3, 3]] = [[1.5, 1.5], [4.5, 4.5]]</span>.</li>'
             '<li><strong>Error.</strong> <span class="m">A − A<sub>1</sub> = [[1.5, −1.5], [−0.5, 0.5]]</span>; the sum '
             'of the squared entries is <span class="m">2.25 + 2.25 + 0.25 + 0.25 = 5 = σ<sub>2</sub><sup>2</sup></span>. '
             '90% of the total "energy" (<span class="m">45 + 5 = 50</span>) is concentrated in a single direction.</li></ol>'),
            'The same idea is used in two ways at scale. The first is <strong>compression</strong>: rebuilding an image or a '
            'user-item matrix from its few largest singular values cuts the number of values to store sharply and filters '
            'out noise. The second is <strong>PCA</strong>: the SVD of the mean-centered data matrix gives the directions '
            'of greatest spread (the principal components), and projecting the data onto the first few of them reduces '
            'the dimension. Eigenfaces in face recognition and matrix factorization in recommender systems are the same '
            'computation.',
            ('hata', '<p>Confusing singular values with eigenvalues, or applying PCA without subtracting the mean and '
             'scaling the features. In the example above the matrix has eigenvalues 3 and 5 but singular values 6.71 and '
             '2.24. If the mean is not removed in PCA, the first component may capture the data\'s distance from the '
             'origin rather than its spread.</p>'),
        ]),
    ],
    ozet=[
        'Data becomes vectors and tables become matrices; the dot product and cosine measure similarity, and matrix '
        'multiplication applies a transformation or a neural network layer.',
        'When Ax = b has no exact solution, least squares minimizes the error; the error is perpendicular to the column '
        'space, and the normal equations AᵀAx = Aᵀb express that perpendicularity.',
        'An eigenvector is a vector whose direction a matrix leaves unchanged; the eigenvalue is its scale factor. The '
        'trace is the sum of the eigenvalues and the determinant their product.',
        'The SVD splits every matrix into rotate, scale, rotate; the k largest singular values give the best rank-k '
        'approximation and underlie PCA and compression.',
        'Linear algebra is the language of the optimization, probability, machine learning and graphics courses; it does '
        'not learn from data itself, it carries out and explains their computation.',
    ],
    sorular=[
        ('Find the cosine of the angle between <span class="m">a = (1, 0)</span> and <span class="m">b = (1, 1)</span>. '
         'How many degrees is it?',
         '<span class="m">a · b = 1</span>, <span class="m">‖a‖ = 1</span>, <span class="m">‖b‖ = √2</span>. '
         '<span class="m">cos θ = 1/√2 ≈ 0.71</span>; the angle is 45°.'),
        ('For <span class="m">A = [[1, 2], [3, 4]]</span> and <span class="m">S = [[0, 1], [1, 0]]</span> compute '
         '<span class="m">AS</span> and <span class="m">SA</span>. Are the results equal?',
         '<span class="m">AS = [[2, 1], [4, 3]]</span> (the columns of A swap places), '
         '<span class="m">SA = [[3, 4], [1, 2]]</span> (the rows swap places). They are not equal: matrix multiplication '
         'is not commutative.'),
        ('Find the eigenvalues and eigenvectors of <span class="m">A = [[4, 1], [2, 3]]</span>.',
         'The trace is 7 and the determinant 10: <span class="m">λ<sup>2</sup> − 7λ + 10 = 0</span>, so '
         '<span class="m">λ = 5</span> and <span class="m">λ = 2</span>. For <span class="m">λ = 5</span>: '
         '<span class="m">−v<sub>1</sub> + v<sub>2</sub> = 0</span>, <span class="m">v = (1, 1)</span>. For '
         '<span class="m">λ = 2</span>: <span class="m">2v<sub>1</sub> + v<sub>2</sub> = 0</span>, '
         '<span class="m">v = (1, −2)</span>. Check: <span class="m">A(1, −2) = (2, −4) = 2(1, −2)</span>.'),
        ('A 1000 × 1000 grayscale image is approximated with the SVD using 50 singular values. How many numbers are stored, '
         'and what fraction of the original is that? (For each singular value we store a left vector, a right vector and '
         'the singular value itself.)',
         'Each term needs <span class="m">1000 + 1000 + 1</span> numbers: <span class="m">50 · 2001 = 100,050</span> '
         'numbers. The original has <span class="m">1,000,000</span>; the fraction is about 10%. How good the approximation '
         'is depends on how small the discarded singular values are.'),
        ('A student solves <span class="m">Ax = b</span> with <span class="m">x = A<sup>−1</sup>b</span>. Why is this '
         'not preferred in practice?',
         'Computing the inverse costs more than solving the system directly and is numerically less stable. Solving '
         'directly with LU, QR or Cholesky is both faster and magnifies rounding error less. Also, if '
         '<span class="m">A</span> is rectangular or singular the inverse does not exist; then least squares or the SVD '
         'is needed.'),
        ('A team says it is searching for the best weights of a neural network. Is linear algebra or optimization the '
         'main course for this job? What does linear algebra contribute?',
         'Searching for the weights is optimization (gradient descent). Linear algebra is the language of what is computed '
         'inside that search: the weights are matrices, a layer\'s output is a matrix product, the gradient and Hessian are '
         'vectors and matrices. The two courses complement each other; the difference is the goal.'),
    ],
    ileri=[
        'G. Strang, <em>Introduction to Linear Algebra</em> (6th ed., 2023): the textbook-level source for this course; '
        'explains the four fundamental subspaces, eigenvalues and the SVD with geometric intuition.',
        'M. P. Deisenroth, A. A. Faisal, C. S. Ong, <em>Mathematics for Machine Learning</em> (2020), Chapters 2–4: '
        'linear algebra, analytic geometry and matrix decompositions with machine learning examples.',
        'L. N. Trefethen, D. Bau, <em>Numerical Linear Algebra</em> (1997): shows how to compute the SVD, QR and least '
        'squares on a computer and why stability matters.',
    ],
)
