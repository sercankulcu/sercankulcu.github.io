# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 18 lecture notes: the question, history and core concepts of Computer '
             'Vision; the camera model and stereo depth, corner features, matching and RANSAC, evaluating object detection '
             'with IoU and AP; worked examples, overlaps and differences with neighboring courses.'),
    lead=('When your phone frames a face, or a car notices a pedestrian in the front camera and issues a brake warning, the '
          'computer is looking at nothing more than a table of numbers; yet from that table it concludes "someone is there, '
          '8 meters away". Computer vision is the course about this road from pixels to meaning: understanding with geometry '
          'how an image is formed, finding reliable points and patterns in it, recognizing objects and saying where they '
          'are, and measuring success honestly. These notes introduce the course and work through its three core ideas with '
          'small examples you can compute by hand.'),
    ciktilar=[
        ('The camera model', 'Use the pinhole model to compute the pixel at which a 3D point appears in an image.'),
        ('Stereo depth', 'Recover depth from disparity and show why depth error grows with distance.'),
        ('Features', 'Tell a corner, an edge and a flat region apart from the structure tensor with the Harris measure; '
                     'compute the ratio test and the number of RANSAC iterations.'),
        ('Evaluation', 'Compute the IoU of two boxes, a non-maximum suppression step and the average precision (AP) '
                       'by hand.'),
        ('Place of the course', 'State what separates computer vision from image processing, deep learning, computer '
                                'graphics and pattern recognition.'),
    ],
    giris=[
        'An image arrives with one dimension lost to the world: the camera projects a three-dimensional scene onto a '
        'two-dimensional table, and depth is thrown away on the way. The question of computer vision is to undo that loss '
        'and extract something meaningful from the table: which objects are in the scene, where they are, how far from the '
        'camera. The difficulty is that the same object produces very different pixel patterns depending on light, '
        'viewpoint and background; the human eye handles this effortlessly, but for a computer it is an engineering problem.',
        'The methods of the course come from two roots. The first is <strong>geometry</strong>: the camera model, '
        'calibration, stereo and multi-view geometry write the relation between image and world in mathematics. The second '
        'is <strong>learning</strong>: features and convolutional networks learn from examples to produce labels, boxes '
        'and masks from an image. The output is always information extracted from the image, not the image itself; '
        'transforming the image is the subject of <a href="Chapter_17_Image_Processing.html">Image Processing</a>.',
        ('h3', 'Three tasks, three outputs'),
        'Three different questions can be asked of the same photograph. <em>Classification</em> gives one label to the whole '
        'image ("street scene"). <em>Object detection</em> gives a box and a label for every object ("pedestrian, this '
        'rectangle"). <em>Segmentation</em> gives a class to every pixel ("this pixel is road, this one is pedestrian"). The '
        'more detailed the output, the more expensive the labeling; drawing a box takes longer than giving one label, and '
        'drawing a mask takes longer than drawing a box. How convolutional networks are trained is covered in '
        '<a href="Chapter_05_Deep_Learning.html">Deep Learning</a>; in this course networks are used as a ready-made tool '
        'applied to vision problems.',
    ],
    cekirdek=[
        dict(baslik='The camera model and stereo depth', govde=[
            'The simplest model of how a camera forms an image is the <strong>pinhole model</strong>: every point in the '
            'scene falls on the image plane along a ray through the camera center. If a point in camera coordinates is '
            '<span class="m">(X, Y, Z)</span> (<span class="m">Z</span> is the distance from the camera, the depth), the pixel '
            'position is found by dividing by <span class="m">Z</span>.',
            ('tanim', 'Pinhole projection', '<span class="m">u = f<sub>x</sub> · X / Z + c<sub>x</sub></span>, '
             '<span class="m">v = f<sub>y</sub> · Y / Z + c<sub>y</sub></span>. Here '
             '<span class="m">f<sub>x</sub>, f<sub>y</sub></span> are the focal lengths in pixels and '
             '<span class="m">(c<sub>x</sub>, c<sub>y</sub>)</span> is the principal point of the image (usually its '
             'center). These numbers are the camera\'s <em>intrinsic parameters</em>; calibration means measuring them.'),
            ('ornek', 'Projecting a point to a pixel', '<p>Let the intrinsics be '
             '<span class="m">f<sub>x</sub> = f<sub>y</sub> = 800</span> pixels and '
             '<span class="m">(c<sub>x</sub>, c<sub>y</sub>) = (320, 240)</span>. Take the point '
             '<span class="m">(X, Y, Z) = (0.5, 0.25, 5)</span> meters in camera coordinates (<span class="m">Y</span> '
             'increases downward).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Horizontal position.</strong> <span class="m">u = 800 · 0.5 / 5 + 320 = 80 + 320 = 400</span>.</li>'
             '<li><strong>Vertical position.</strong> <span class="m">v = 800 · 0.25 / 5 + 240 = 40 + 240 = 280</span>.</li>'
             '<li><strong>Moving away.</strong> With the same <span class="m">X, Y</span> and <span class="m">Z = 10</span>, '
             '<span class="m">u = 360</span> and <span class="m">v = 260</span>: the point moves toward the image center, '
             'that is, distant things look smaller.</li></ol>'),
            'Because <span class="m">Z</span> is in the denominator, depth cannot be recovered from a single image. A second '
            'view is needed. In <strong>stereo vision</strong> two cameras a distance <span class="m">B</span> apart (the '
            'baseline) see the same scene. The same point lands on different columns in the two images; the difference is '
            'the <em>disparity</em> <span class="m">d</span>. If the cameras are aligned:',
            ('tanim', 'Depth in stereo', '<span class="m">Z = f · B / d</span>. A large disparity means the point is near, '
             'a small one means it is far.'),
            ('ornek', 'From disparity to depth', '<p><span class="m">f = 800</span> pixels, '
             '<span class="m">B = 0.12</span> m. The product <span class="m">f · B = 96</span> pixel·meters.</p>'
             '<ol class="nt-steps">'
             '<li><strong>A near point.</strong> For <span class="m">d = 16</span> pixels, '
             '<span class="m">Z = 96 / 16 = 6</span> m.</li>'
             '<li><strong>Farther points.</strong> <span class="m">d = 8</span> gives '
             '<span class="m">Z = 12</span> m; <span class="m">d = 4</span> gives <span class="m">Z = 24</span> m.</li>'
             '<li><strong>A one-pixel error.</strong> If 15 is measured instead of <span class="m">d = 16</span>, '
             '<span class="m">Z = 6.4</span> m: an error of 0.4 m. If 3 is measured instead of <span class="m">d = 4</span>, '
             '<span class="m">Z = 32</span> m: an error of 8 m.</li></ol>'
             '<p>The same one-pixel error causes a 0.4 m mistake at 6 meters and an 8 m mistake at 24 meters. Depth error '
             'grows with the square of the distance; this is why stereo cameras are reliable at short range and long range '
             'needs a wider baseline or other sensors.</p>'),
            ('hata', '<p>Believing that depth can also be estimated from a single image. In the camera above, the point '
             '<span class="m">(0.5, 0.25, 5)</span> and the point twice as far, <span class="m">(1, 0.5, 10)</span>, both '
             'land on the pixel <span class="m">(u, v) = (400, 280)</span>: all points on the same ray give the same pixel. '
             'Depth comes only from a second image, from the known size of an object, or from learned prior knowledge.</p>'),
        ]),
        dict(baslik='Local features: corners, matching and RANSAC', govde=[
            'To relate several images (panoramas, stereo, structure from motion) we first need points that can be found '
            'again in each of them. A patch of flat wall is hard to tell apart; a window slid along an edge does not change '
            'either. A good feature is a place where the appearance changes noticeably when the window is shifted in '
            '<strong>every</strong> direction: a <em>corner</em>. The Harris method measures this with a 2×2 matrix built from '
            'the gradients inside the window.',
            ('tanim', 'Structure tensor and the Harris measure', '<p>Over a window, form the matrix '
             '<span class="m">M = [ ΣI<sub>x</sub><sup>2</sup>&nbsp;&nbsp;ΣI<sub>x</sub>I<sub>y</sub> ; '
             'ΣI<sub>x</sub>I<sub>y</sub>&nbsp;&nbsp;ΣI<sub>y</sub><sup>2</sup> ]</span> '
             '(<span class="m">I<sub>x</sub>, I<sub>y</sub></span> are the horizontal and vertical gradients). The '
             '<strong>Harris response</strong> is <span class="m">R = det(M) − k · trace(M)<sup>2</sup></span>, with '
             '<span class="m">k</span> usually between 0.04 and 0.06. A large positive <span class="m">R</span> means a '
             'corner, a large negative <span class="m">R</span> an edge, and <span class="m">R</span> near zero a flat '
             'region. If both eigenvalues of the matrix are large it is a corner; if only one is large it is an '
             'edge.</p>'),
            ('ornek', 'Harris response in three windows', '<p>Take <span class="m">k = 0.05</span>. Let the structure '
             'tensors of three windows be as follows (the values are illustrative).</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Window</th><th>M</th><th>det</th>'
             '<th>trace</th><th>R</th><th>Eigenvalues</th></tr></thead><tbody>'
             '<tr><td>Corner</td><td>[100 20; 20 80]</td><td>7600</td><td>180</td><td>5980</td>'
             '<td>112.4 and 67.6</td></tr>'
             '<tr><td>Edge</td><td>[200 10; 10 4]</td><td>700</td><td>204</td><td>−1380.8</td>'
             '<td>200.5 and 3.5</td></tr>'
             '<tr><td>Flat</td><td>[2 0; 0 3]</td><td>6</td><td>5</td><td>4.75</td><td>3 and 2</td></tr>'
             '</tbody></table></div>'
             '<p>For the corner, <span class="m">R = 7600 − 0.05 · 180<sup>2</sup> = 7600 − 1620 = 5980</span>; for the edge, '
             '<span class="m">R = 700 − 0.05 · 204<sup>2</sup> = 700 − 2080.8 = −1380.8</span>; for the flat window, '
             '<span class="m">R = 6 − 0.05 · 25 = 4.75</span>. On the edge one eigenvalue is very large and the other '
             'very small; because the determinant stays small, the measure turns negative.</p>'),
            ('h3', 'Matching and the ratio test'),
            'Once corners are found, each is described by a <em>descriptor</em> vector (SIFT, ORB) and the nearest '
            'descriptors are matched between two images. But the nearest neighbor is often wrong, especially with repeating '
            'patterns. The <strong>ratio test</strong> proposed by Lowe divides the distance to the nearest neighbor by the '
            'distance to the second nearest and discards the match if the ratio is above about 0.8. If a match has distances '
            '0.30 and 0.80, the ratio is <span class="m">0.30 / 0.80 = 0.375</span> and the match is accepted: the nearest '
            'neighbor is clearly better. If another match has 0.55 and 0.60, the ratio is <span class="m">0.917</span> and '
            'it is discarded: the two candidates are almost equally good and the choice is unreliable.',
            ('h3', 'RANSAC'),
            'Even among the matches that pass the test, some are wrong. <strong>RANSAC</strong> copes with such outliers: it '
            'draws the smallest possible random sample from the data (4 matches for a homography), builds the model, counts '
            'how many matches agree with it, repeats this, and keeps the model with the most support. If the fraction of '
            'correct matches is <span class="m">w</span>, the sample size is <span class="m">s</span> and the desired success '
            'probability is <span class="m">p</span>, the number of iterations needed is '
            '<span class="m">N = log(1 − p) / log(1 − w<sup>s</sup>)</span>. With half the matches correct '
            '(<span class="m">w = 0.5</span>), <span class="m">s = 4</span> and <span class="m">p = 0.99</span>, '
            '<span class="m">N = log(0.01) / log(1 − 0.0625) ≈ 71.4</span>, so 72 iterations suffice. If the correct '
            'fraction rises to 0.7, only 17 iterations are needed.',
            ('hata', '<p>Counting the nearest neighbor as a match and skipping geometric verification. If the image has a '
             'repeating pattern (the windows of a building facade), many matches are wrong; the ratio test and RANSAC '
             'together remove these by checking whether the matches agree with a single geometric transformation.</p>'),
        ]),
        dict(baslik='Evaluating detection: IoU, suppression and AP', govde=[
            'In classification a prediction is simply right or wrong; in detection the prediction is a <em>box</em>, and to be '
            'counted as right it must overlap the true box enough. Overlap is measured by the ratio of the intersection area '
            'of two boxes to their union area.',
            ('tanim', 'IoU (intersection over union)', '<span class="m">IoU = intersection area / union area</span>. '
             'The value lies between 0 and 1; 1 means the boxes coincide, 0 that they do not overlap at all. A common '
             'rule counts a prediction as correct when <span class="m">IoU ≥ 0.5</span>.'),
            ('ornek', 'IoU and removing duplicate boxes', '<p>Let boxes be given as <span class="m">(x<sub>1</sub>, '
             'y<sub>1</sub>, x<sub>2</sub>, y<sub>2</sub>)</span>. The true box is '
             '<span class="m">G = (0, 0, 10, 10)</span>; a network produces these three boxes with their confidences: '
             '<span class="m">A = (0, 0, 10, 10)</span> (0.9), <span class="m">B = (1, 1, 11, 11)</span> (0.8) and '
             '<span class="m">C = (20, 20, 30, 30)</span> (0.7).</p>'
             '<ol class="nt-steps">'
             '<li><strong>A and B.</strong> The intersection is <span class="m">9 × 9 = 81</span>, the union '
             '<span class="m">100 + 100 − 81 = 119</span>; <span class="m">IoU = 81 / 119 ≈ 0.68</span>.</li>'
             '<li><strong>Suppression (NMS).</strong> Boxes are sorted by confidence. A is highest and is kept. B overlaps A '
             'by 0.68 (threshold 0.5), so it counts as a second guess for the same object and is dropped. C does not '
             'overlap A at all (IoU = 0) and is kept.</li>'
             '<li><strong>Result.</strong> Two boxes remain: A (IoU = 1 with the true box, correct) and C (overlaps no true '
             'object, a false positive).</li></ol>'),
            'For each class a <strong>precision–recall curve</strong> is drawn: predictions are sorted by confidence, and as '
            'the threshold is lowered, precision (how many of the boxes are right) and recall (how many of the real objects '
            'were found) are computed at every step. The area under the curve is the <strong>average precision</strong> (AP); '
            'its mean over classes is mAP.',
            ('ornek', 'A small AP calculation', '<p>A class has 4 true objects. The network\'s predictions, sorted by '
             'confidence, turn out as: correct, correct, wrong, correct, wrong.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Rank</th><th>Outcome</th><th>Precision</th>'
             '<th>Recall</th></tr></thead><tbody>'
             '<tr><td>1</td><td>correct</td><td>1/1 = 1.00</td><td>1/4 = 0.25</td></tr>'
             '<tr><td>2</td><td>correct</td><td>2/2 = 1.00</td><td>2/4 = 0.50</td></tr>'
             '<tr><td>3</td><td>wrong</td><td>2/3 ≈ 0.67</td><td>0.50</td></tr>'
             '<tr><td>4</td><td>correct</td><td>3/4 = 0.75</td><td>3/4 = 0.75</td></tr>'
             '<tr><td>5</td><td>wrong</td><td>3/5 = 0.60</td><td>0.75</td></tr>'
             '</tbody></table></div>'
             '<p>For each recall level we take the highest precision reached at that level or beyond: 1 for 0.25, 1 for 0.50, '
             '0.75 for 0.75. The fourth object is never found, so recall never reaches 1. The area is '
             '<span class="m">AP = 0.25 · 1 + 0.25 · 1 + 0.25 · 0.75 = 0.6875</span>.</p>'),
            ('hata', '<p>Settling for a single number such as "the network is 95 percent accurate". In detection, which IoU '
             'threshold is used, at which confidence threshold one looks, and how large the object is all change the result '
             'a great deal; for small objects the same network can have a markedly lower AP. In safety-critical uses the '
             'average AP is not enough: every missed pedestrian counts separately.</p>'),
        ]),
    ],
    ozet=[
        'Computer vision extracts meaning from images: the output is a label, a box, a mask or depth; transforming the image '
        'is the job of image processing.',
        'The pinhole model projects a point to a pixel with <span class="m">u = f · X / Z + c</span>; depth is lost and is '
        'recovered in stereo with <span class="m">Z = f · B / d</span>. Depth error grows with the square of the distance.',
        'A good feature is a corner: the Harris measure finds windows where both eigenvalues of the structure tensor are '
        'large.',
        'Matches are filtered by the ratio test, and RANSAC selects those that are geometrically consistent; the number of '
        'iterations follows from the inlier fraction and the sample size.',
        'Detection is evaluated with IoU (overlap), suppression of duplicate boxes and the area under the '
        'precision–recall curve (AP, mAP).',
    ],
    sorular=[
        ('A camera has <span class="m">f = 500</span> pixels and <span class="m">(c<sub>x</sub>, c<sub>y</sub>) = (320, 240)'
         '</span>. At which pixel does the point <span class="m">(X, Y, Z) = (0.4, 0.2, 4)</span> m in camera coordinates '
         'land?',
         '<span class="m">u = 500 · 0.4 / 4 + 320 = 50 + 320 = 370</span>, <span class="m">v = 500 · 0.2 / 4 + 240 = '
         '25 + 240 = 265</span>. The point is at pixel <span class="m">(370, 265)</span>.'),
        ('In a stereo pair <span class="m">f = 700</span> pixels, <span class="m">B = 0.5</span> m and a point has '
         'disparity <span class="m">d = 35</span> pixels. What is the depth? What happens if the disparity is measured '
         'wrongly by one pixel (34 or 36)?',
         '<span class="m">Z = 700 · 0.5 / 35 = 350 / 35 = 10</span> m. For <span class="m">d = 34</span>, '
         '<span class="m">Z = 350 / 34 ≈ 10.29</span> m; for <span class="m">d = 36</span>, '
         '<span class="m">350 / 36 ≈ 9.72</span> m. A one-pixel error causes about a 0.3 m mistake; the farther the point, '
         'the larger it gets.'),
        ('A window has structure tensor <span class="m">M = [50 0; 0 50]</span> and <span class="m">k = 0.05</span>. What is '
         'the Harris response, and is the window a corner, an edge or flat?',
         '<span class="m">det = 2500</span>, <span class="m">trace = 100</span>, <span class="m">R = 2500 − 0.05 · 100<sup>2'
         '</sup> = 2500 − 500 = 2000</span>. A large positive value and two equal large eigenvalues (50 and 50): a corner.'),
        ('70 percent of the matches are correct, 4 matches are sampled for a homography, and we want a 0.99 probability '
         'that at least one sample is all correct. How many RANSAC iterations are needed?',
         '<span class="m">w<sup>s</sup> = 0.7<sup>4</sup> ≈ 0.2401</span>. '
         '<span class="m">N = log(0.01) / log(1 − 0.2401) ≈ 4.605 / 0.2745 ≈ 16.8</span>; rounding up gives 17 '
         'iterations.'),
        ('Two boxes <span class="m">(0, 0, 4, 4)</span> and <span class="m">(2, 2, 6, 6)</span> are given. What is the IoU; '
         'with a threshold of 0.5, is the prediction counted as correct?',
         'The intersection is <span class="m">2 × 2 = 4</span>, the union <span class="m">16 + 16 − 4 = 28</span>; '
         '<span class="m">IoU = 4 / 28 ≈ 0.14</span>. Far below the threshold: the prediction is not counted as correct.'),
        ('In each case, is the output classification, object detection or segmentation? (a) "This photo is a beach." '
         '(b) A rectangle for every face in a photo. (c) Marking every pixel that belongs to a tumor in a medical scan.',
         '(a) Classification: one label for the whole image. (b) Object detection: a box and a label per object. '
         '(c) Segmentation: a class per pixel. The more detailed the output, the more expensive it is to prepare the '
         'labeled data.'),
    ],
    ileri=[
        'R. Szeliski, <em>Computer Vision: Algorithms and Applications</em> (2nd ed., 2022): a reference book covering the '
        'camera model, features, matching and detection in depth and with many examples.',
        'R. Hartley and A. Zisserman, <em>Multiple View Geometry in Computer Vision</em> (2nd ed., 2004): gives the '
        'mathematical foundation of camera geometry, homographies and stereo.',
        'S. J. D. Prince, <em>Computer Vision: Models, Learning, and Inference</em> (2012): presents vision through '
        'probabilistic models and learning.',
    ],
)
