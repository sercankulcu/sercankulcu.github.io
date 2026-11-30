# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 22 lecture notes: the question, history and core concepts of Computer '
             'Graphics; homogeneous coordinates and transformations, projection, rasterization and the z-buffer, lighting '
             'and ray tracing; worked examples, overlaps and differences with neighboring courses.'),
    lead=('For a character walking past the camera in a game to appear in the right place, at the right size and with the '
          'right light, millions of small calculations are done in every frame. Computer graphics is the course about those '
          'calculations: describing a scene with triangles, matrices and lighting equations, and then turning it into the '
          'pixels of a screen. These notes introduce the course and work through its three core ideas, transformations, the '
          'path from triangle to pixel, and the computation of light, with small examples you can solve by hand.'),
    ciktilar=[
        ('Scene and image', 'Describe a scene as geometry, materials, lights and a camera; explain graphics as the inverse '
                            'of computer vision.'),
        ('Transformations', 'Write translation, rotation and scaling as matrices in homogeneous coordinates and apply a '
                            'composite transformation to a point.'),
        ('Triangle to pixel', 'Work through the perspective divide, barycentric coordinates and the z-buffer by hand on a '
                              'small example.'),
        ('Lighting', 'Compute the ambient, diffuse and specular terms of the Phong model; decide with a quadratic equation '
                     'whether a ray hits a sphere.'),
        ('Place of the course', 'State what separates computer graphics from computer vision, image processing, generative '
                                'models and GPU programming.'),
    ],
    giris=[
        'In computer vision we have an image and try to recover the scene from it. In computer graphics the direction is '
        'reversed: the scene is known and the image is computed. A scene is described by four things: the '
        '<em>geometry</em> of the objects, the <em>materials</em> of the surfaces, the <em>lights</em> and a '
        '<em>camera</em>. The question of the course is how, given these four, to compute the color of every pixel both '
        'correctly and fast enough.',
        '"Fast enough" shapes the second half of the course. A game must produce every frame in a sixtieth of a second, so '
        'real-time graphics computes light with a rough but very fast approximation and spreads the work over the thousands '
        'of cores of a GPU. A film can spend minutes per frame, and there the physics of light is simulated far more '
        'faithfully. The same scene can be rendered in two ways, and the course introduces both.',
        ('h3', 'Two basic approaches'),
        '<strong>Rasterization</strong> is object-centered: for each triangle, find which pixels on the screen see it. '
        '<strong>Ray tracing</strong> is pixel-centered: for each pixel, send a ray from the camera and find the first '
        'surface it hits. Rasterization is fast and is the foundation of graphics cards; ray tracing gives shadows, '
        'reflection and refraction naturally but costs more. The three core sections below build the mathematics the two '
        'share: transformations, rasterization and the computation of light.',
    ],
    cekirdek=[
        dict(baslik='Homogeneous coordinates and transformations', govde=[
            'Placing, rotating or enlarging an object means applying a transformation to the coordinates of its vertices. '
            'Rotation and scaling reduce to multiplication by a matrix, but translation <em>adds</em> a number to the '
            'coordinates and is not a linear multiplication. The fix is to add an extra coordinate to the point: instead of '
            'the 2D point <span class="m">(x, y)</span> we write <span class="m">(x, y, 1)</span>. All three '
            'transformations then take the same form, a matrix product, and transformations applied one after another can '
            'be combined into a single matrix.',
            ('tanim', 'Homogeneous coordinates', 'The 2D point <span class="m">(x, y)</span> is written as the column vector '
             '<span class="m">(x, y, 1)</span>. The last column of the translation matrix '
             '<span class="m">T(t<sub>x</sub>, t<sub>y</sub>)</span> is <span class="m">(t<sub>x</sub>, t<sub>y</sub>, 1)</span>; '
             'the rotation <span class="m">R(θ)</span> by angle <span class="m">θ</span> carries cos and sin in its upper '
             'left 2×2 block. In 3D the same idea uses 4×4 matrices.'),
            ('ornek', 'Rotate, then translate', '<p>Rotate the point <span class="m">P = (2, 1)</span> by 90° about the origin, '
             'then translate it by <span class="m">(4, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Rotation matrix.</strong> <span class="m">R(90°) = [[0, −1, 0], [1, 0, 0], [0, 0, 1]]</span>.</li>'
             '<li><strong>Translation matrix.</strong> <span class="m">T = [[1, 0, 4], [0, 1, 1], [0, 0, 1]]</span>.</li>'
             '<li><strong>Combining.</strong> <span class="m">R</span> is applied first and <span class="m">T</span> second, '
             'so <span class="m">M = T · R = [[0, −1, 4], [1, 0, 1], [0, 0, 1]]</span>; in a matrix product the transformation '
             'applied first is written rightmost.</li>'
             '<li><strong>Applying it.</strong> <span class="m">M · (2, 1, 1) = (0·2 − 1·1 + 4, 1·2 + 0·1 + 1, 1) '
             '= (3, 3, 1)</span>.</li>'
             '<li><strong>Check.</strong> Step by step: <span class="m">R · P = (−1, 2)</span>, then '
             '<span class="m">(−1 + 4, 2 + 1) = (3, 3)</span>. Same result.</li></ol>'
             '<p>The combined matrix is computed once and then applied to thousands of vertices of an object with one '
             'multiplication each. This is why graphics cards can do transformations so cheaply.</p>'),
            'In a real scene the path from object space to the screen is a product of such matrices: the <em>model</em> '
            'matrix places the object in the world, the <em>view</em> matrix expresses the world relative to the camera, and '
            'the <em>projection</em> matrix brings 3D onto the screen. The product of the three is called the '
            'model-view-projection transform.',
            ('hata', '<p>Ignoring the order of transformations. Apply the same two transformations in the opposite order, '
             'translate by <span class="m">(4, 1)</span> first and rotate by 90° second, and '
             '<span class="m">P = (2, 1)</span> first becomes <span class="m">(6, 2)</span> and then goes to '
             '<span class="m">(−2, 6)</span>, a very different place from <span class="m">(3, 3)</span>. Matrix '
             'multiplication is not commutative: <span class="m">T · R ≠ R · T</span>.</p>'),
        ]),
        dict(baslik='From triangle to pixel: projection, rasterization, z-buffer', govde=[
            'Suppose the camera looks along the <span class="m">z</span> axis and the image plane is at distance '
            '<span class="m">d</span> from the camera. A point <span class="m">(x, y, z)</span> in camera space lands on the '
            'screen at <span class="m">(d·x/z, d·y/z)</span>: the <em>perspective divide</em>. As the distance '
            '<span class="m">z</span> grows the object shrinks; near objects look large and far ones small.',
            ('ornek', 'The perspective divide', '<p>Take <span class="m">d = 1</span>. The point '
             '<span class="m">A = (2, 1, 4)</span> lands at <span class="m">(2/4, 1/4) = (0.5, 0.25)</span>. Move the same '
             'point to half the distance, <span class="m">B = (2, 1, 2)</span>, and it lands at '
             '<span class="m">(2/2, 1/2) = (1, 0.5)</span>: the position on screen doubles, the object looks twice as '
             'large.</p>'),
            'Once the vertices are on the screen, rasterization finds which pixels each triangle covers. Whether the center of '
            'a pixel is inside the triangle is tested with <strong>barycentric coordinates</strong>. In a triangle with '
            'vertices <span class="m">A, B, C</span> a point is written '
            '<span class="m">P = λ<sub>A</sub>A + λ<sub>B</sub>B + λ<sub>C</sub>C</span> with '
            '<span class="m">λ<sub>A</sub> + λ<sub>B</sub> + λ<sub>C</sub> = 1</span>. If all three weights are '
            'non-negative the point is inside the triangle. The same weights are used to spread the colors, texture '
            'coordinates and depths of the vertices over the pixel.',
            ('ornek', 'One pixel, two triangles', '<p>Take the triangle with screen vertices '
             '<span class="m">A = (0, 0), B = (4, 0), C = (0, 4)</span> and the pixel center <span class="m">(1, 1)</span>. '
             'The camera distances of the vertices are <span class="m">z<sub>A</sub> = 2, z<sub>B</sub> = 6, '
             'z<sub>C</sub> = 10</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Weights.</strong> In this triangle <span class="m">λ<sub>B</sub> = x/4 = 0.25</span> and '
             '<span class="m">λ<sub>C</sub> = y/4 = 0.25</span>; <span class="m">λ<sub>A</sub> = 1 − 0.25 − 0.25 = 0.5</span>. '
             'None is negative, so the pixel is inside the triangle.</li>'
             '<li><strong>Depth.</strong> Under perspective the quantity that varies linearly on the screen is '
             '<span class="m">1/z</span>, not <span class="m">z</span>: '
             '<span class="m">1/z = 0.5/2 + 0.25/6 + 0.25/10 ≈ 0.3167</span>, so <span class="m">z ≈ 3.16</span>.</li>'
             '<li><strong>Z-buffer.</strong> The buffer starts at infinity; 3.16 is written to the pixel and the triangle\'s '
             'color goes to the frame buffer. Then another triangle arrives at the same pixel with '
             '<span class="m">z = 4</span>. Since <span class="m">4 &gt; 3.16</span> it is behind and is discarded. Had it '
             'arrived with <span class="m">z = 2.5</span>, it would have replaced both depth and color.</li></ol>'
             '<p>The z-buffer solves visibility without sorting the triangles: each pixel keeps only the nearest depth and '
             'color seen so far.</p>'),
            ('hata', '<p>Interpolating depth linearly on the screen. In the triangle above, adding the vertex depths '
             'directly with the weights gives <span class="m">0.5·2 + 0.25·6 + 0.25·10 = 5</span>; the correct value is '
             'about 3.16. Under perspective the relation between screen coordinates and depth is not linear; '
             '<span class="m">1/z</span> is. The same mistake on texture coordinates makes a texture look warped, which is '
             'why graphics cards use perspective-correct interpolation.</p>'),
        ]),
        dict(baslik='Lighting and ray tracing', govde=[
            'The color in which a surface appears at a pixel is determined by light. The most common simple model is the '
            '<strong>Phong model</strong>: the color is a sum of three terms. The <em>ambient</em> term imitates indirect '
            'light that reaches everywhere with a constant. The <em>diffuse</em> term is a matte surface scattering light '
            'equally in all directions; the more directly the light hits the surface, the brighter it is (Lambert\'s '
            'law). The <em>specular</em> term gives the bright highlight for an eye looking along the direction in which '
            'the light reflects as in a mirror.',
            ('tanim', 'The Phong model', '<p><span class="m">I = k<sub>a</sub> + k<sub>d</sub> · max(0, n·L) + '
             'k<sub>s</sub> · max(0, R·V)<sup>p</sup></span>. Here <span class="m">n</span> is the surface normal, '
             '<span class="m">L</span> the unit vector toward the light, <span class="m">V</span> the unit vector toward the '
             'camera, <span class="m">R = 2(n·L)n − L</span> the direction of reflection, and <span class="m">p</span> the '
             'shininess exponent; a larger <span class="m">p</span> gives a smaller, sharper highlight.</p>'),
            ('ornek', 'The brightness of one pixel', '<p>The normal is <span class="m">n = (0, 0, 1)</span>, the camera is '
             'in the direction <span class="m">V = (0, 0, 1)</span>, and the light hits the surface at 45°: '
             '<span class="m">L = (1, 0, 1)/√2 ≈ (0.707, 0, 0.707)</span>. The coefficients are '
             '<span class="m">k<sub>a</sub> = 0.1, k<sub>d</sub> = 0.8, k<sub>s</sub> = 0.5, p = 8</span>; the light '
             'intensity is 1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Diffuse.</strong> <span class="m">n·L = 0.707</span>; '
             '<span class="m">0.8 · 0.707 ≈ 0.566</span>.</li>'
             '<li><strong>Reflection direction.</strong> <span class="m">R = 2 · 0.707 · (0, 0, 1) − L = (−0.707, 0, 0.707)</span>.</li>'
             '<li><strong>Specular.</strong> <span class="m">R·V = 0.707</span>; '
             '<span class="m">0.707<sup>8</sup> = 0.0625</span>; <span class="m">0.5 · 0.0625 ≈ 0.031</span>.</li>'
             '<li><strong>Total.</strong> <span class="m">I = 0.1 + 0.566 + 0.031 ≈ 0.70</span>.</li></ol>'
             '<p>The specular term is small because the camera is 45° away from the reflection direction; on a surface that '
             'reflects the light toward the camera, <span class="m">R·V</span> approaches 1 and a bright highlight '
             'appears.</p>'),
            ('h3', 'Ray tracing: a ray and a sphere'),
            'In ray tracing a ray is sent from the camera through each pixel: '
            '<span class="m">r(t) = o + t·d</span>, with origin <span class="m">o</span>, unit direction '
            '<span class="m">d</span> and distance <span class="m">t ≥ 0</span>. The surface of a sphere with center '
            '<span class="m">c</span> and radius <span class="m">r</span> satisfies '
            '<span class="m">|p − c|<sup>2</sup> = r<sup>2</sup></span>. Substituting the point on the ray gives a '
            'quadratic equation in <span class="m">t</span>: '
            '<span class="m">t<sup>2</sup> + 2(d·(o−c))t + |o−c|<sup>2</sup> − r<sup>2</sup> = 0</span>. If the '
            'discriminant is negative the ray misses the sphere; otherwise the smaller positive root is the first hit.',
            ('ornek', 'Does the ray hit the sphere?', '<p>The camera is at the origin, the sphere has center '
             '<span class="m">c = (0, 0, −5)</span> and radius 1. The ray direction is '
             '<span class="m">d = (0, 0, −1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Coefficients.</strong> <span class="m">o − c = (0, 0, 5)</span>; '
             '<span class="m">B = d·(o−c) = −5</span>; <span class="m">C = |o−c|<sup>2</sup> − 1 = 24</span>. '
             'The equation is <span class="m">t<sup>2</sup> − 10t + 24 = 0</span>.</li>'
             '<li><strong>Discriminant.</strong> <span class="m">100 − 96 = 4 &gt; 0</span>, so the ray hits the sphere.</li>'
             '<li><strong>Roots.</strong> <span class="m">t = (10 ± 2)/2 = 4</span> and <span class="m">6</span>. '
             'The first hit is <span class="m">t = 4</span> at <span class="m">(0, 0, −4)</span>, where the ray enters the '
             'sphere; <span class="m">t = 6</span> is where it leaves.</li>'
             '<li><strong>Normal.</strong> At the hit point <span class="m">n = (p − c)/r = (0, 0, 1)</span>; this normal '
             'goes into the Phong equation.</li>'
             '<li><strong>A missing ray.</strong> With direction <span class="m">(0.6, 0, −0.8)</span>, '
             '<span class="m">B = −4</span>, the equation is <span class="m">t<sup>2</sup> − 8t + 24 = 0</span> and the '
             'discriminant is <span class="m">64 − 96 = −32 &lt; 0</span>: the ray does not hit the sphere.</li></ol>'
             '<p>A ray tracer runs this test for every pixel and every object, keeps the smallest positive '
             '<span class="m">t</span>, and computes the color at the hit point with Phong. For a shadow, one more ray is '
             'sent from the hit point toward the light: if something is in between, the point is in shadow.</p>'),
            ('hata', '<p>Adding <span class="m">n·L</span> as it is when it comes out negative. If the light arrives from '
             'behind the surface, <span class="m">n·L &lt; 0</span> and the surface should be <em>dark</em>, not '
             '"subtract" light. That is why the formula has <span class="m">max(0, ·)</span>. In the same way, a negative '
             '<span class="m">t</span> in the ray equation is a hit behind the camera and is discarded.</p>'),
        ]),
    ],
    ozet=[
        'Computer graphics renders an image from a scene defined by geometry, materials, lights and a camera; it is the '
        'inverse of computer vision.',
        'With homogeneous coordinates translation, rotation and scaling become matrices that are combined by '
        'multiplication; order matters (<span class="m">T·R ≠ R·T</span>).',
        'Under perspective the point <span class="m">(x, y, z)</span> lands at <span class="m">(d·x/z, d·y/z)</span>; '
        'rasterization finds pixels with barycentric coordinates, and the z-buffer keeps the nearest surface at each pixel.',
        'The Phong model computes color as the sum of ambient, diffuse and specular terms; the diffuse term is proportional '
        'to <span class="m">n·L</span>.',
        'Ray tracing sends a ray through each pixel and looks for the nearest hit; a ray and a sphere are solved with a '
        'quadratic equation. Rasterization is fast, ray tracing gives shadows and reflections naturally.',
    ],
    sorular=[
        ('The point <span class="m">(1, 1)</span> is scaled by 2 and then translated by <span class="m">(2, 3)</span>. What '
         'is the result? What if the order is reversed?',
         'Scaling first: <span class="m">(2, 2)</span>; then translation: <span class="m">(4, 5)</span>. As a matrix, '
         '<span class="m">T · S</span>. If the order is reversed, translation first gives <span class="m">(3, 4)</span> and '
         'scaling then gives <span class="m">(6, 8)</span>; the result differs.'),
        ('With <span class="m">d = 1</span>, where on the screen is the point <span class="m">(3, 6, 3)</span>? What '
         'happens if the point stays put in x and y but <span class="m">z</span> becomes 6?',
         '<span class="m">(3/3, 6/3) = (1, 2)</span>. With <span class="m">z = 6</span> it is '
         '<span class="m">(3/6, 6/6) = (0.5, 1)</span>: the position halves and the point moves toward the center.'),
        ('In the triangle with screen vertices <span class="m">(0, 0), (6, 0), (0, 6)</span>, are the points '
         '<span class="m">(3, 1.5)</span> and <span class="m">(4, 4)</span> inside? (In this triangle '
         '<span class="m">λ<sub>B</sub> = x/6, λ<sub>C</sub> = y/6</span>.)',
         'For <span class="m">(3, 1.5)</span>: <span class="m">λ<sub>B</sub> = 0.5, λ<sub>C</sub> = 0.25, '
         'λ<sub>A</sub> = 0.25</span>; none is negative, so it is inside. For <span class="m">(4, 4)</span>: '
         '<span class="m">λ<sub>B</sub> = λ<sub>C</sub> = 2/3</span>, <span class="m">λ<sub>A</sub> = −1/3 &lt; 0</span>: '
         'outside.'),
        ('A surface has <span class="m">k<sub>d</sub> = 0.6</span> and the light intensity is 1. What is the diffuse '
         'contribution when the light makes 60° with the normal, and when it makes 90°? '
         '(<span class="m">cos 60° = 0.5</span>)',
         '60°: <span class="m">0.6 · 0.5 = 0.3</span>. 90°: <span class="m">cos 90° = 0</span>, so the contribution is 0; '
         'the light grazes the surface and does not illuminate it.'),
        ('A ray leaves the origin in direction <span class="m">(0, 0, −1)</span>; the sphere has center '
         '<span class="m">(0, 0, −10)</span> and radius 2. Where is the first hit?',
         '<span class="m">o − c = (0, 0, 10)</span>; the equation is <span class="m">t<sup>2</sup> − 20t + 96 = 0</span> '
         '(<span class="m">|o−c|<sup>2</sup> − r<sup>2</sup> = 100 − 4</span>). The discriminant is '
         '<span class="m">400 − 384 = 16</span>; <span class="m">t = (20 ± 4)/2 = 8, 12</span>. The first hit is '
         '<span class="m">t = 8</span>, at <span class="m">(0, 0, −8)</span>.'),
        ('One team wants to recover an object\'s 3D shape from a photograph; another wants to produce an image from a 3D '
         'model it already has. Which is a computer graphics question and which a computer vision question?',
         'Recovering shape from a photograph is computer vision: from image to scene. Producing an image from a model is '
         'computer graphics: from scene to image. The two share the same camera model but work in opposite directions.'),
    ],
    ileri=[
        'S. Marschner and P. Shirley, <em>Fundamentals of Computer Graphics</em> (4th ed., 2016): covers transformations, '
        'rasterization, ray tracing and shading at textbook level.',
        'T. Akenine-Möller et al., <em>Real-Time Rendering</em> (4th ed., 2018): treats the real-time implementation of the '
        'ideas in the second and third sections of these notes in detail, together with the GPU pipeline.',
        'M. Pharr, W. Jakob and G. Humphreys, <em>Physically Based Rendering</em> (4th ed., 2023): shows the step from ray '
        'tracing to physically based rendering together with the source code of a working renderer.',
    ],
)
