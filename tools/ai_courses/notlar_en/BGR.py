# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 22 lecture notes, Computer Graphics: homogeneous coordinates and transformations, projection, rasterization and the z-buffer, lighting and ray tracing.',
    lead=('When a character walks past the camera in a game, millions of small calculations are carried out in every frame '
          'so that it appears in the right place, at the right size and in the right light. Computer graphics is the course '
          'about those calculations: describing a scene with triangles, matrices and lighting equations, and then turning '
          'it into the pixels on a screen. These notes introduce the course and work through its three core ideas, namely '
          'transformations, the path from triangle to pixel, and the computation of light, with small examples you can '
          'solve by hand.'),
    ciktilar=[
        ('Scene and image', 'Describe a scene in terms of geometry, materials, lights and a camera, and explain graphics as '
                            'the inverse of computer vision.'),
        ('Transformations', 'Write translation, rotation and scaling as matrices in homogeneous coordinates, and apply a '
                            'composite transformation to a point.'),
        ('Triangle to pixel', 'Carry out the perspective divide, barycentric coordinates and the z-buffer by hand on a '
                              'small example.'),
        ('Lighting', 'Compute the ambient, diffuse and specular terms of the Phong model, and use a quadratic equation to '
                     'decide whether a ray hits a sphere.'),
        ('Where the course fits', 'Explain what sets computer graphics apart from computer vision, image processing, '
                                'generative models and GPU programming.'),
    ],
    giris=[
        'Computer vision starts from an image and tries to recover the scene behind it. Computer graphics works in the '
        'opposite direction: the scene is known and the image has to be computed. A scene is described by four things: '
        'the <em>geometry</em> of its objects, the <em>materials</em> of their surfaces, the <em>lights</em> and a '
        '<em>camera</em>. The question of the course is how to use these four to compute the color of every pixel both '
        'correctly and fast enough.',
        'The words "fast enough" shape the second half of the course. A game has to produce each frame in a sixtieth of a '
        'second, so real-time graphics computes light with a rough but very fast approximation and spreads the work across '
        'the thousands of cores of a graphics processing unit (GPU). A film can afford minutes per frame, and there the physics of light is simulated '
        'far more faithfully. The same scene can be rendered either way, and the course introduces both.',
        ('h3', 'Two basic approaches'),
        '<strong>Rasterization</strong> is object-centered: for each triangle, it finds which pixels on the screen it '
        'covers. <strong>Ray tracing</strong> is pixel-centered: for each pixel, it sends a ray from the camera and finds '
        'the first surface the ray hits. Rasterization is fast and forms the basis of graphics cards, while ray tracing '
        'produces shadows, reflection and refraction naturally but at a higher cost. The three core sections below develop '
        'the mathematics the two approaches share: transformations, rasterization and the computation of light.',
    ],
    cekirdek=[
        dict(baslik='Homogeneous coordinates and transformations', govde=[
            'Positioning, rotating or enlarging an object means applying a transformation to the coordinates of its '
            'vertices. Rotation and scaling amount to multiplying by a matrix, but translation <em>adds</em> a constant to '
            'the coordinates and is not a linear multiplication. The solution is to give each point an extra coordinate, '
            'writing the 2D point <span class="m">(x, y)</span> as <span class="m">(x, y, 1)</span>. All three '
            'transformations then take the same form, a matrix product, and a sequence of transformations can be combined '
            'into a single matrix.',
            ('tanim', 'Homogeneous coordinates', 'The 2D point <span class="m">(x, y)</span> is written as the column vector '
             '<span class="m">(x, y, 1)</span>. The last column of the translation matrix '
             '<span class="m">T(t<sub>x</sub>, t<sub>y</sub>)</span> is <span class="m">(t<sub>x</sub>, t<sub>y</sub>, 1)</span>, '
             'and the rotation by an angle <span class="m">θ</span> is '
             '<span class="m">R(θ) = [[cos θ, −sin θ, 0], [sin θ, cos θ, 0], [0, 0, 1]]</span>, where each inner bracket is '
             'one row of the matrix. A scaling <span class="m">S</span> has the scale factors on its diagonal. In 3D the same idea uses 4×4 matrices.'),
            ('ornek', 'Rotate, then translate', '<p>Rotate the point <span class="m">P = (2, 1)</span> by 90° about the '
             'origin, then translate it by <span class="m">(4, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Rotation matrix.</strong> <span class="m">R(90°) = [[0, −1, 0], [1, 0, 0], [0, 0, 1]]</span>, '
             'because <span class="m">cos 90° = 0</span> and <span class="m">sin 90° = 1</span>.</li>'
             '<li><strong>Translation matrix.</strong> <span class="m">T = [[1, 0, 4], [0, 1, 1], [0, 0, 1]]</span>.</li>'
             '<li><strong>Combining.</strong> <span class="m">R</span> is applied first and <span class="m">T</span> second, '
             'so <span class="m">M = T · R = [[0, −1, 4], [1, 0, 1], [0, 0, 1]]</span>. In a matrix product, the '
             'transformation applied first is written on the right.</li>'
             '<li><strong>Applying it.</strong> Multiply each row by the point entry by entry and add up: <span class="m">M · (2, 1, 1) = (0·2 − 1·1 + 4, 1·2 + 0·1 + 1, 1) '
             '= (3, 3, 1)</span>.</li>'
             '<li><strong>Check.</strong> Doing it step by step, <span class="m">R · P = (−1, 2)</span>, and then '
             '<span class="m">(−1 + 4, 2 + 1) = (3, 3)</span>, the same result.</li></ol>'
             '<p>The combined matrix is computed once and then applied to each of an object\'s thousands of vertices with a '
             'single multiplication. This is what makes transformations so cheap for graphics cards.</p>'),
            'In a real scene, the path from object space to the screen is a product of such matrices. The <em>model</em> '
            'matrix places the object in the world, the <em>view</em> matrix expresses the world relative to the camera, and '
            'the <em>projection</em> matrix maps 3D onto the screen. The product of all three is called the '
            'model-view-projection transform.',
            ('hata', '<p>Ignoring the order of transformations. If the same two transformations are applied in the opposite '
             'order, first translating by <span class="m">(4, 1)</span> and then rotating by 90°, the point '
             '<span class="m">P = (2, 1)</span> first becomes <span class="m">(6, 2)</span> and then ends up at '
             '<span class="m">(−2, 6)</span>, far from <span class="m">(3, 3)</span>. Matrix multiplication is not '
             'commutative: <span class="m">T · R ≠ R · T</span>.</p>'),
        ]),
        dict(baslik='From triangle to pixel: projection, rasterization, z-buffer', govde=[
            'Suppose the camera looks along the <span class="m">z</span> axis and the image plane lies at distance '
            '<span class="m">d</span> from it. A point <span class="m">(x, y, z)</span> in camera space then appears on the '
            'screen at <span class="m">(d·x/z, d·y/z)</span>; this is the <em>perspective divide</em>. As the distance '
            '<span class="m">z</span> grows the object shrinks, so nearby objects look large and distant ones small.',
            ('ornek', 'The perspective divide', '<p>Take <span class="m">d = 1</span>. The point '
             '<span class="m">A = (2, 1, 4)</span> appears at <span class="m">(2/4, 1/4) = (0.5, 0.25)</span>. Bring the same '
             'point to half the distance, <span class="m">B = (2, 1, 2)</span>, and it appears at '
             '<span class="m">(2/2, 1/2) = (1, 0.5)</span>: its screen coordinates double, and the object looks twice as '
             'large.</p>'),
            'Once the vertices are on the screen, rasterization determines which pixels each triangle covers. Whether a '
            'pixel\'s center lies inside a triangle is tested with <strong>barycentric coordinates</strong>. In a triangle '
            'with vertices <span class="m">A, B, C</span>, a point is written as '
            '<span class="m">P = λ<sub>A</sub>A + λ<sub>B</sub>B + λ<sub>C</sub>C</span>, where '
            '<span class="m">λ<sub>A</sub> + λ<sub>B</sub> + λ<sub>C</sub> = 1</span>. If none of the three weights is '
            'negative, the point is inside the triangle. The same weights are used to blend the colors, texture '
            'coordinates (positions in the image wrapped onto the surface) and depths of the vertices across the pixel.',
            ('ornek', 'One pixel, two triangles', '<p>Take the triangle with screen vertices '
             '<span class="m">A = (0, 0), B = (4, 0), C = (0, 4)</span> and the pixel center <span class="m">(1, 1)</span>. '
             'The vertices are at camera distances <span class="m">z<sub>A</sub> = 2, z<sub>B</sub> = 6, '
             'z<sub>C</sub> = 10</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Weights.</strong> In this triangle <span class="m">λ<sub>B</sub> = x/4 = 0.25</span> and '
             '<span class="m">λ<sub>C</sub> = y/4 = 0.25</span>, so <span class="m">λ<sub>A</sub> = 1 − 0.25 − 0.25 = '
             '0.5</span>. None of them is negative, so the pixel lies inside the triangle.</li>'
             '<li><strong>Depth.</strong> Under perspective, the quantity that varies linearly across the screen is '
             '<span class="m">1/z</span>, not <span class="m">z</span>: '
             '<span class="m">1/z = 0.5/2 + 0.25/6 + 0.25/10 ≈ 0.3167</span>, so <span class="m">z ≈ 3.16</span>.</li>'
             '<li><strong>Z-buffer.</strong> The buffer starts out at infinity. The value 3.16 is written for this pixel and '
             'the triangle\'s color goes into the frame buffer, the memory that holds the colors to be shown on the screen. Later another triangle reaches the same pixel with '
             '<span class="m">z = 4</span>; since <span class="m">4 &gt; 3.16</span>, it lies behind and is discarded. Had it '
             'arrived with <span class="m">z = 2.5</span>, it would have replaced both the depth and the color.</li></ol>'
             '<p>The z-buffer solves visibility without sorting the triangles, because each pixel simply keeps the nearest '
             'depth and color it has seen so far.</p>'),
            ('hata', '<p>Interpolating depth linearly across the screen, that is, treating it as if it changed at a steady rate between the vertices. In the triangle above, combining the vertex depths '
             'directly with the weights gives <span class="m">0.5·2 + 0.25·6 + 0.25·10 = 5</span>, whereas the correct value '
             'is about 3.16. Under perspective, depth is not a linear function of screen coordinates, but '
             '<span class="m">1/z</span> is. Making the same mistake with texture coordinates makes textures look warped, '
             'which is why graphics cards use perspective-correct interpolation.</p>'),
        ]),
        dict(baslik='Lighting and ray tracing', govde=[
            'The color a surface shows at a pixel is determined by light. The most widely used simple model is the '
            '<strong>Phong model</strong>, which computes color as the sum of three terms. The <em>ambient</em> term uses a '
            'constant to imitate indirect light that reaches everywhere. The <em>diffuse</em> term models a matte surface '
            'that scatters light equally in all directions; the more directly the light strikes the surface, the brighter it '
            'looks (Lambert\'s law). The <em>specular</em> term produces the bright highlight seen by an eye looking along '
            'the direction in which the light is reflected, as in a mirror.',
            ('tanim', 'The Phong model', '<p><span class="m">I = k<sub>a</sub> + k<sub>d</sub> · max(0, n·L) + '
             'k<sub>s</sub> · max(0, R·V)<sup>p</sup></span> (for a light of intensity 1). Here <span class="m">k<sub>a</sub>, '
             'k<sub>d</sub>, k<sub>s</sub></span> are the ambient, diffuse and specular coefficients of the surface, '
             '<span class="m">n</span> is the surface normal, the unit vector perpendicular to the surface, '
             '<span class="m">L</span> is the unit vector toward the light, <span class="m">V</span> is the unit vector '
             'toward the camera, <span class="m">R = 2(n·L)n − L</span> is the direction of reflection, and '
             '<span class="m">p</span> is the shininess exponent; the larger <span class="m">p</span> is, the smaller and '
             'sharper the highlight. <span class="m">n·L</span> is a dot product: multiply matching components and add. For '
             'unit vectors it equals the cosine of the angle between them.</p>'),
            ('ornek', 'The brightness of one pixel', '<p>The normal is <span class="m">n = (0, 0, 1)</span>, the camera lies '
             'in the direction <span class="m">V = (0, 0, 1)</span>, and the light strikes the surface at 45°: '
             '<span class="m">L = (1, 0, 1)/√2 ≈ (0.707, 0, 0.707)</span>. The coefficients are '
             '<span class="m">k<sub>a</sub> = 0.1, k<sub>d</sub> = 0.8, k<sub>s</sub> = 0.5, p = 8</span>, and the light '
             'intensity is 1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Diffuse.</strong> <span class="m">n·L = 0.707</span>, so the term is '
             '<span class="m">0.8 · 0.707 ≈ 0.566</span>.</li>'
             '<li><strong>Reflection direction.</strong> <span class="m">R = 2 · 0.707 · (0, 0, 1) − L = (−0.707, 0, 0.707)</span>.</li>'
             '<li><strong>Specular.</strong> <span class="m">R·V = 0.707</span> and '
             '<span class="m">0.707<sup>8</sup> = 0.0625</span>, so the term is <span class="m">0.5 · 0.0625 ≈ 0.031</span>.</li>'
             '<li><strong>Total.</strong> <span class="m">I = 0.1 + 0.566 + 0.031 ≈ 0.70</span>.</li></ol>'
             '<p>The specular term is small because the camera is 45° away from the reflection direction. On a surface that '
             'reflects the light toward the camera, <span class="m">R·V</span> approaches 1 and a bright highlight '
             'appears.</p>'),
            ('h3', 'Ray tracing: a ray and a sphere'),
            'In ray tracing, a ray is sent from the camera through each pixel: '
            '<span class="m">p(t) = o + t·d</span>, with origin <span class="m">o</span>, unit direction '
            '<span class="m">d</span> and distance <span class="m">t ≥ 0</span>. The surface of a sphere with center '
            '<span class="m">c</span> and radius <span class="m">r</span> is given by '
            '<span class="m">|p − c|<sup>2</sup> = r<sup>2</sup></span>. Substituting the point on the ray yields a quadratic '
            'equation in <span class="m">t</span>: '
            '<span class="m">t<sup>2</sup> + 2(d·(o−c))t + |o−c|<sup>2</sup> − r<sup>2</sup> = 0</span>. With '
            '<span class="m">B = d·(o−c)</span> and <span class="m">C = |o−c|<sup>2</sup> − r<sup>2</sup></span> it reads '
            '<span class="m">t<sup>2</sup> + 2Bt + C = 0</span>, and its discriminant is '
            '<span class="m">4B<sup>2</sup> − 4C</span>. If the discriminant is negative the ray misses the sphere; otherwise the smaller positive root gives the first hit.',
            ('ornek', 'Does the ray hit the sphere?', '<p>This time the camera sits at the origin and looks along −z; the sphere has center '
             '<span class="m">c = (0, 0, −5)</span> and radius 1. The ray direction is '
             '<span class="m">d = (0, 0, −1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Coefficients.</strong> <span class="m">o − c = (0, 0, 5)</span>, '
             '<span class="m">B = d·(o−c) = −5</span> and <span class="m">C = |o−c|<sup>2</sup> − 1 = 24</span>, so the '
             'equation is <span class="m">t<sup>2</sup> − 10t + 24 = 0</span>.</li>'
             '<li><strong>Discriminant.</strong> <span class="m">100 − 96 = 4 &gt; 0</span>, so the ray hits the sphere.</li>'
             '<li><strong>Roots.</strong> <span class="m">t = (10 ± 2)/2 = 4</span> and <span class="m">6</span>. '
             'The first hit is at <span class="m">t = 4</span>, the point <span class="m">(0, 0, −4)</span>, where the ray '
             'enters the sphere; <span class="m">t = 6</span> is where it exits.</li>'
             '<li><strong>Normal.</strong> At the hit point <span class="m">n = (p − c)/r = (0, 0, 1)</span>, and this '
             'normal is what goes into the Phong equation.</li>'
             '<li><strong>A ray that misses.</strong> With direction <span class="m">(0.6, 0, −0.8)</span> we get '
             '<span class="m">B = −4</span> and the equation <span class="m">t<sup>2</sup> − 8t + 24 = 0</span>, whose '
             'discriminant is <span class="m">64 − 96 = −32 &lt; 0</span>, so the ray misses the sphere.</li></ol>'
             '<p>A ray tracer runs this test for every pixel and every object, keeps the smallest positive '
             '<span class="m">t</span>, and computes the color at the hit point with the Phong model. To handle shadows, it '
             'sends one more ray from the hit point toward the light; if anything lies in between, the point is in '
             'shadow.</p>'),
            ('hata', '<p>Using <span class="m">n·L</span> as it is when it comes out negative. If the light arrives from '
             'behind the surface, then <span class="m">n·L &lt; 0</span>, and the surface should simply be <em>dark</em> '
             'rather than having light "subtracted" from it. That is why the formula contains '
             '<span class="m">max(0, ·)</span>. Likewise, a negative <span class="m">t</span> in the ray equation means a hit '
             'behind the camera, and it is discarded.</p>'),
        ]),
    ],
    ozet=[
        'Computer graphics renders an image from a scene defined by geometry, materials, lights and a camera, making it the '
        'inverse of computer vision.',
        'In homogeneous coordinates, translation, rotation and scaling become matrices that combine by multiplication, and '
        'their order matters (<span class="m">T·R ≠ R·T</span>).',
        'Under perspective, the point <span class="m">(x, y, z)</span> appears at <span class="m">(d·x/z, d·y/z)</span>. '
        'Rasterization finds the covered pixels using barycentric coordinates, and the z-buffer keeps the nearest surface '
        'at each pixel.',
        'The Phong model computes color as the sum of ambient, diffuse and specular terms, with the diffuse term '
        'proportional to <span class="m">n·L</span>.',
        'Ray tracing sends a ray through each pixel and looks for the nearest hit, and the intersection of a ray with a '
        'sphere comes down to a quadratic equation. Rasterization is fast, while ray tracing produces shadows and '
        'reflections naturally.',
    ],
    sorular=[
        ('The point <span class="m">(1, 1)</span> is scaled by 2 and then translated by <span class="m">(2, 3)</span>. What '
         'is the result, and what happens if the order is reversed?',
         'Scaling first gives <span class="m">(2, 2)</span>, and translating then gives <span class="m">(4, 5)</span>; as a '
         'matrix this is <span class="m">T · S</span>. In the reverse order, translating first gives '
         '<span class="m">(3, 4)</span> and scaling then gives <span class="m">(6, 8)</span>, a different result.'),
        ('With <span class="m">d = 1</span>, where does the point <span class="m">(3, 6, 3)</span> appear on the screen? '
         'What happens if x and y stay the same but <span class="m">z</span> becomes 6?',
         '<span class="m">(3/3, 6/3) = (1, 2)</span>. With <span class="m">z = 6</span> it appears at '
         '<span class="m">(3/6, 6/6) = (0.5, 1)</span>: the coordinates are halved and the point moves toward the center.'),
        ('In the triangle with screen vertices <span class="m">(0, 0), (6, 0), (0, 6)</span>, are the points '
         '<span class="m">(3, 1.5)</span> and <span class="m">(4, 4)</span> inside? (In this triangle '
         '<span class="m">λ<sub>B</sub> = x/6, λ<sub>C</sub> = y/6</span>.)',
         'For <span class="m">(3, 1.5)</span>: <span class="m">λ<sub>B</sub> = 0.5, λ<sub>C</sub> = 0.25, '
         'λ<sub>A</sub> = 0.25</span>. None is negative, so the point is inside. For <span class="m">(4, 4)</span>: '
         '<span class="m">λ<sub>B</sub> = λ<sub>C</sub> = 2/3</span> and <span class="m">λ<sub>A</sub> = −1/3 &lt; 0</span>, '
         'so the point is outside.'),
        ('A surface has <span class="m">k<sub>d</sub> = 0.6</span> and the light intensity is 1. What is the diffuse '
         'contribution when the light makes an angle of 60° with the normal, and when it makes 90°? '
         '(<span class="m">cos 60° = 0.5</span>)',
         '60°: <span class="m">0.6 · 0.5 = 0.3</span>. 90°: <span class="m">cos 90° = 0</span>, so the contribution is 0, '
         'because the light only grazes the surface and does not illuminate it.'),
        ('A ray leaves the origin in the direction <span class="m">(0, 0, −1)</span>, and a sphere has center '
         '<span class="m">(0, 0, −10)</span> and radius 2. Where is the first hit?',
         '<span class="m">o − c = (0, 0, 10)</span>, and the equation is <span class="m">t<sup>2</sup> − 20t + 96 = 0</span> '
         '(<span class="m">|o−c|<sup>2</sup> − r<sup>2</sup> = 100 − 4</span>). The discriminant is '
         '<span class="m">400 − 384 = 16</span>, so <span class="m">t = (20 ± 4)/2 = 8, 12</span>. The first hit is at '
         '<span class="m">t = 8</span>, the point <span class="m">(0, 0, −8)</span>.'),
        ('One team wants to recover an object\'s 3D shape from a photograph; another wants to produce an image from a 3D '
         'model it already has. Which is a computer graphics problem and which is a computer vision problem?',
         'Recovering shape from a photograph is computer vision, going from image to scene. Producing an image from a model '
         'is computer graphics, going from scene to image. The two share the same camera model but work in opposite '
         'directions.'),
    ],
    ileri=[
        'S. Marschner and P. Shirley, <em>Fundamentals of Computer Graphics</em> (4th ed., 2016): a textbook treatment of '
        'transformations, rasterization, ray tracing and shading.',
        'T. Akenine-Möller et al., <em>Real-Time Rendering</em> (4th ed., 2018): covers in detail how the ideas in the '
        'rasterization and lighting sections of these notes are implemented in real time, together with the GPU pipeline.',
        'M. Pharr, W. Jakob and G. Humphreys, <em>Physically Based Rendering</em> (4th ed., 2023): takes the step from ray '
        'tracing to physically based rendering, with the full source code of a working renderer.',
    ],
)
