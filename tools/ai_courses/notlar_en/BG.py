# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 18 lecture notes, Computer Vision: the camera model and stereo depth, corner features, matching and RANSAC, evaluating object detection with IoU and AP.',
    lead=('When your phone frames a face, or a car spots a pedestrian through its front camera and issues a brake warning, '
          'the computer is looking at nothing but a table of numbers. Yet from that table it concludes that "someone is '
          'there, 8 meters away". Computer vision is the course about this journey from pixels to meaning: using geometry '
          'to understand how an image is formed, finding reliable points and patterns in it, recognizing objects and saying '
          'where they are, and measuring success honestly. These notes introduce the course and work through its three core '
          'ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('The camera model', 'Use the pinhole model to compute the pixel at which a 3D point appears in an image.'),
        ('Stereo depth', 'Recover depth from disparity and show why the depth error grows with distance.'),
        ('Features', 'Use the Harris measure on the structure tensor to tell a corner, an edge and a flat region apart, and '
                     'compute the ratio test and the number of RANSAC iterations.'),
        ('Evaluation', 'Compute by hand the IoU of two boxes, a non-maximum suppression step and the average precision '
                       '(AP).'),
        ('Where the course fits', 'Explain what sets computer vision apart from image processing, deep learning, computer '
                                'graphics and pattern recognition.'),
    ],
    giris=[
        'An image reaches us with one dimension of the world missing. The camera projects a three-dimensional scene onto a '
        'two-dimensional table, and depth is lost along the way. Computer vision asks how to undo that loss and extract '
        'something meaningful from the table: which objects are in the scene, where they are and how far they are from the '
        'camera. The difficulty is that the same object produces very different pixel patterns depending on the lighting, '
        'the viewpoint and the background. The human eye copes with this effortlessly, but for a computer it is an '
        'engineering problem.',
        'The methods of the course have two roots. The first is <strong>geometry</strong>: the camera model, calibration, '
        'stereo and multi-view geometry express the relation between the image and the world in mathematical form. The '
        'second is <strong>learning</strong>: features and convolutional networks learn from examples how to produce '
        'labels, boxes and masks from an image. The output is always information extracted from the image, never the image '
        'itself; transforming images is the subject of <a href="Chapter_17_Image_Processing.html">Image Processing</a>.',
        ('h3', 'Three tasks, three outputs'),
        'The same photograph can be asked three different questions. <em>Classification</em> assigns a single label to the '
        'whole image ("street scene"). <em>Object detection</em> gives a box and a label for every object ("pedestrian, in '
        'this rectangle"). <em>Segmentation</em> assigns a class to every pixel ("this pixel is road, that one is '
        'pedestrian"). The more detailed the output, the more expensive the labeling: drawing a box takes longer than '
        'assigning a label, and drawing a mask takes longer than drawing a box. How convolutional networks are trained is '
        'covered in <a href="Chapter_05_Deep_Learning.html">Deep Learning</a>; this course treats them as a ready-made tool '
        'to apply to vision problems.',
    ],
    cekirdek=[
        dict(baslik='The camera model and stereo depth', govde=[
            'The simplest model of image formation is the <strong>pinhole model</strong>, in which every point of the scene '
            'reaches the image plane along a ray through the camera center. If a point has camera coordinates '
            '<span class="m">(X, Y, Z)</span>, where <span class="m">Z</span> is its distance along the optical axis (its depth), '
            'its pixel position is found by dividing by <span class="m">Z</span>.',
            ('tanim', 'Pinhole projection', '<span class="m">u = f<sub>x</sub> · X / Z + c<sub>x</sub></span>, '
             '<span class="m">v = f<sub>y</sub> · Y / Z + c<sub>y</sub></span>. Here '
             '<span class="m">f<sub>x</sub>, f<sub>y</sub></span> are the focal lengths in pixels and '
             '<span class="m">(c<sub>x</sub>, c<sub>y</sub>)</span> is the principal point of the image, usually its '
             'center. These numbers are the camera\'s <em>intrinsic parameters</em>, and calibration is the process of '
             'measuring them.'),
            ('ornek', 'Projecting a point to a pixel', '<p>Suppose the intrinsics are '
             '<span class="m">f<sub>x</sub> = f<sub>y</sub> = 800</span> pixels and '
             '<span class="m">(c<sub>x</sub>, c<sub>y</sub>) = (320, 240)</span>, and take the point '
             '<span class="m">(X, Y, Z) = (0.5, 0.25, 5)</span> meters in camera coordinates (with <span class="m">Y</span> '
             'increasing downward).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Horizontal position.</strong> <span class="m">u = 800 · 0.5 / 5 + 320 = 80 + 320 = 400</span>.</li>'
             '<li><strong>Vertical position.</strong> <span class="m">v = 800 · 0.25 / 5 + 240 = 40 + 240 = 280</span>.</li>'
             '<li><strong>Moving away.</strong> With the same <span class="m">X, Y</span> but <span class="m">Z = 10</span>, '
             'we get <span class="m">u = 360</span> and <span class="m">v = 260</span>. The point moves toward the image '
             'center, which is why distant objects look smaller.</li></ol>'),
            'Because <span class="m">Z</span> sits in the denominator, a single image cannot reveal depth; a second view is '
            'needed. In <strong>stereo vision</strong>, two cameras a distance <span class="m">B</span> apart (the baseline) '
            'look at the same scene. A given point falls in different columns of the two images, and the difference is the '
            '<em>disparity</em> <span class="m">d</span>. If the cameras are aligned:',
            ('tanim', 'Depth in stereo', '<span class="m">Z = f · B / d</span>. A large disparity means the point is close, '
             'and a small one means it is far away.'),
            ('ornek', 'From disparity to depth', '<p>Let <span class="m">f = 800</span> pixels and '
             '<span class="m">B = 0.12</span> m, so that <span class="m">f · B = 96</span> pixel·meters.</p>'
             '<ol class="nt-steps">'
             '<li><strong>A nearby point.</strong> For <span class="m">d = 16</span> pixels, '
             '<span class="m">Z = 96 / 16 = 6</span> m.</li>'
             '<li><strong>Points farther away.</strong> <span class="m">d = 8</span> gives '
             '<span class="m">Z = 12</span> m, and <span class="m">d = 4</span> gives <span class="m">Z = 24</span> m.</li>'
             '<li><strong>A one-pixel error.</strong> If 15 is measured instead of <span class="m">d = 16</span>, then '
             '<span class="m">Z = 6.4</span> m, an error of 0.4 m. If 3 is measured instead of <span class="m">d = 4</span>, '
             'then <span class="m">Z = 32</span> m, an error of 8 m.</li></ol>'
             '<p>The same one-pixel error produces a 0.4 m mistake at 6 meters but an 8 m mistake at 24 meters. For small '
             'disparity errors, the depth error grows roughly with the square of the distance, which is why stereo cameras are reliable at short range, while long '
             'range calls for a wider baseline or other sensors.</p>'),
            ('hata', '<p>Believing that the geometry of a single image is enough to compute depth. With the camera above, the point '
             '<span class="m">(0.5, 0.25, 5)</span> and the point twice as far away, <span class="m">(1, 0.5, 10)</span>, '
             'both land on the pixel <span class="m">(u, v) = (400, 280)</span>; every point on the same ray maps to the same '
             'pixel. Depth can only come from a second image, from the known size of an object, or from learned prior '
             'knowledge.</p>'),
        ]),
        dict(baslik='Local features: corners, matching and RANSAC', govde=[
            'Relating several images to one another (for panoramas, stereo or structure from motion) first requires points '
            'that can be found again in each of them. A patch of plain wall is hard to distinguish from its surroundings, '
            'and a window slid along an edge does not change either. A good feature is a place where the appearance changes '
            'noticeably when the window is shifted in <strong>any</strong> direction, in other words a <em>corner</em>. The '
            'Harris method measures this with a 2×2 matrix built from the gradients inside the window.',
            ('tanim', 'Structure tensor and the Harris measure', '<p>Over a window, form the matrix '
             '<span class="m">M = [ ΣI<sub>x</sub><sup>2</sup>&nbsp;&nbsp;ΣI<sub>x</sub>I<sub>y</sub> ; '
             'ΣI<sub>x</sub>I<sub>y</sub>&nbsp;&nbsp;ΣI<sub>y</sub><sup>2</sup> ]</span>, '
             'where <span class="m">I<sub>x</sub>, I<sub>y</sub></span> are the horizontal and vertical gradients, that is, how fast '
             'brightness changes in the two directions. The '
             '<strong>Harris response</strong> is <span class="m">R = det(M) − k · trace(M)<sup>2</sup></span>, where det is the '
             'determinant, trace is the sum of the diagonal entries and <span class="m">k</span> is typically between 0.04 and 0.06. A large positive <span class="m">R</span> indicates '
             'a corner, a large negative <span class="m">R</span> an edge, and an <span class="m">R</span> near zero a flat '
             'region. The two eigenvalues of the matrix measure the change along the two perpendicular directions in which '
             'brightness varies most and least: if both are large the window is a corner, and if only one is '
             'large it is an edge.</p>'),
            ('ornek', 'Harris response in three windows', '<p>Take <span class="m">k = 0.05</span> and suppose three windows '
             'have the following structure tensors (the values are illustrative).</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Window</th><th>M</th><th>det</th>'
             '<th>trace</th><th>R</th><th>Eigenvalues</th></tr></thead><tbody>'
             '<tr><td>Corner</td><td>[100 20; 20 80]</td><td>7600</td><td>180</td><td>5980</td>'
             '<td>112.4 and 67.6</td></tr>'
             '<tr><td>Edge</td><td>[200 10; 10 4]</td><td>700</td><td>204</td><td>−1380.8</td>'
             '<td>200.5 and 3.5</td></tr>'
             '<tr><td>Flat</td><td>[2 0; 0 3]</td><td>6</td><td>5</td><td>4.75</td><td>3 and 2</td></tr>'
             '</tbody></table></div>'
             '<p>For the corner, <span class="m">R = 7600 − 0.05 · 180<sup>2</sup> = 7600 − 1620 = 5980</span>; for the edge, '
             '<span class="m">R = 700 − 0.05 · 204<sup>2</sup> = 700 − 2080.8 = −1380.8</span>; and for the flat window, '
             '<span class="m">R = 6 − 0.05 · 25 = 4.75</span>. On the edge one eigenvalue is very large and the other very '
             'small, so the determinant stays small and the measure becomes negative.</p>'),
            ('h3', 'Matching and the ratio test'),
            'Once the corners have been found, each one is described by a <em>descriptor</em> vector (SIFT, ORB), and '
            'descriptors are matched to their nearest counterparts in the other image. The nearest neighbor is often wrong, '
            'however, especially where patterns repeat. Lowe\'s <strong>ratio test</strong> divides the distance to the '
            'nearest neighbor by the distance to the second nearest and rejects the match if the ratio exceeds about 0.8. If '
            'a match has distances 0.30 and 0.80, the ratio is <span class="m">0.30 / 0.80 = 0.375</span> and the match is '
            'accepted, because the nearest neighbor is clearly better than the runner-up. If another match has distances '
            '0.55 and 0.60, the ratio is <span class="m">0.917</span> and the match is rejected: the two candidates are '
            'almost equally good, so the choice between them cannot be trusted.',
            ('h3', 'RANSAC'),
            'Some of the matches that pass the test will still be wrong. <strong>RANSAC</strong> deals with such outliers. '
            'It draws the smallest possible random sample from the data, fits a model to it, '
            'counts how many matches agree with that model, and repeats the process, keeping the model with the most '
            'support. The model is often a <em>homography</em>, the transformation that carries one view of a flat surface onto '
            'another; 4 matches are enough to determine it. If the fraction of correct matches is <span class="m">w</span>, the sample size is '
            '<span class="m">s</span> and the desired probability of success is <span class="m">p</span>, the number of '
            'iterations needed is <span class="m">N = log(1 − p) / log(1 − w<sup>s</sup>)</span>. When half the matches are '
            'correct (<span class="m">w = 0.5</span>), with <span class="m">s = 4</span> and <span class="m">p = 0.99</span>, '
            'we get <span class="m">N = log(0.01) / log(1 − 0.0625) ≈ 71.4</span>, so 72 iterations are enough. If the '
            'fraction of correct matches rises to 0.7, only 17 iterations are needed.',
            ('hata', '<p>Accepting the nearest neighbor as a match and skipping geometric verification. When an image '
             'contains a repeating pattern, such as the windows on a building facade, many matches are wrong. The ratio '
             'test and RANSAC together weed them out by checking whether the matches agree with a single geometric '
             'transformation.</p>'),
        ]),
        dict(baslik='Evaluating detection: IoU, suppression and AP', govde=[
            'In classification a prediction is simply right or wrong. In detection the prediction is a <em>box</em>, and to '
            'count as correct it must overlap the true box sufficiently. Overlap is measured as the ratio of the area where '
            'the two boxes intersect to the area of their union.',
            ('tanim', 'IoU (intersection over union)', '<span class="m">IoU = intersection area / union area</span>. '
             'The value lies between 0 and 1, where 1 means the boxes coincide exactly and 0 means they do not overlap at '
             'all. A common rule counts a prediction as correct when <span class="m">IoU ≥ 0.5</span>.'),
            ('ornek', 'IoU and removing duplicate boxes', '<p>Write each box as <span class="m">(x<sub>1</sub>, '
             'y<sub>1</sub>, x<sub>2</sub>, y<sub>2</sub>)</span>. The true box is '
             '<span class="m">G = (0, 0, 10, 10)</span>, and a network outputs the following three boxes with their '
             'confidences: <span class="m">A = (0, 0, 10, 10)</span> (0.9), <span class="m">B = (1, 1, 11, 11)</span> (0.8) '
             'and <span class="m">C = (20, 20, 30, 30)</span> (0.7).</p>'
             '<ol class="nt-steps">'
             '<li><strong>A and B.</strong> The intersection is <span class="m">9 × 9 = 81</span> and the union is '
             '<span class="m">100 + 100 − 81 = 119</span>, so <span class="m">IoU = 81 / 119 ≈ 0.68</span>.</li>'
             '<li><strong>Non-maximum suppression (NMS).</strong> The boxes are sorted by confidence. A has the highest and is kept. B '
             'overlaps A by 0.68, above the 0.5 threshold, so it is treated as a second guess for the same object and '
             'discarded. C does not overlap A at all (IoU = 0) and is kept.</li>'
             '<li><strong>Result.</strong> Two boxes remain: A, which has IoU = 1 with the true box and is correct, and C, '
             'which overlaps no real object and is a false positive.</li></ol>'),
            'For each class, a <strong>precision–recall curve</strong> is drawn. The predictions are sorted by confidence, '
            'and as the threshold is lowered step by step, precision (the fraction of boxes that are correct) and recall '
            '(the fraction of real objects found) are computed at each step. The area under this curve is the '
            '<strong>average precision</strong> (AP), and its mean over all classes is mAP.',
            ('ornek', 'A small AP calculation', '<p>A class has 4 real objects. Sorted by confidence, the network\'s '
             'predictions turn out to be correct, correct, wrong, correct, wrong.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Rank</th><th>Outcome</th><th>Precision</th>'
             '<th>Recall</th></tr></thead><tbody>'
             '<tr><td>1</td><td>correct</td><td>1/1 = 1.00</td><td>1/4 = 0.25</td></tr>'
             '<tr><td>2</td><td>correct</td><td>2/2 = 1.00</td><td>2/4 = 0.50</td></tr>'
             '<tr><td>3</td><td>wrong</td><td>2/3 ≈ 0.67</td><td>0.50</td></tr>'
             '<tr><td>4</td><td>correct</td><td>3/4 = 0.75</td><td>3/4 = 0.75</td></tr>'
             '<tr><td>5</td><td>wrong</td><td>3/5 = 0.60</td><td>0.75</td></tr>'
             '</tbody></table></div>'
             '<p>At each recall level we take the highest precision reached at that level or beyond: 1 for 0.25, 1 for '
             '0.50 and 0.75 for 0.75. The fourth object is never found, so recall never reaches 1. The area is '
             '<span class="m">AP = 0.25 · 1 + 0.25 · 1 + 0.25 · 0.75 = 0.6875</span>.</p>'),
            ('hata', '<p>Being satisfied with a single figure such as "the network is 95 percent accurate". In detection, '
             'the IoU threshold, the confidence threshold and the size of the objects all change the result considerably, '
             'and the same network can have a much lower AP on small objects. In safety-critical applications an average AP '
             'is not enough, because every missed pedestrian matters on its own.</p>'),
        ]),
    ],
    ozet=[
        'Computer vision extracts meaning from images, producing a label, a box, a mask or a depth value; transforming the '
        'image itself is the job of image processing.',
        'The pinhole model projects a point to a pixel by <span class="m">u = f · X / Z + c</span>. Depth is lost in the '
        'process and is recovered in stereo through <span class="m">Z = f · B / d</span>, with an error that grows roughly with '
        'the square of the distance.',
        'A good feature is a corner, and the Harris measure finds windows in which both eigenvalues of the structure tensor '
        'are large.',
        'Matches are filtered with the ratio test, and RANSAC keeps those that are geometrically consistent; the number of '
        'iterations depends on the inlier fraction and the sample size.',
        'Detection is evaluated using IoU (overlap), suppression of duplicate boxes and the area under the precision–recall '
        'curve (AP, mAP).',
    ],
    sorular=[
        ('A camera has <span class="m">f = 500</span> pixels and <span class="m">(c<sub>x</sub>, c<sub>y</sub>) = (320, 240)'
         '</span>. At which pixel does the point <span class="m">(X, Y, Z) = (0.4, 0.2, 4)</span> m in camera coordinates '
         'appear?',
         '<span class="m">u = 500 · 0.4 / 4 + 320 = 50 + 320 = 370</span> and <span class="m">v = 500 · 0.2 / 4 + 240 = '
         '25 + 240 = 265</span>, so the point appears at pixel <span class="m">(370, 265)</span>.'),
        ('In a stereo pair, <span class="m">f = 700</span> pixels, <span class="m">B = 0.5</span> m, and a point has a '
         'disparity of <span class="m">d = 35</span> pixels. What is its depth? What happens if the disparity is off by one '
         'pixel (34 or 36)?',
         '<span class="m">Z = 700 · 0.5 / 35 = 350 / 35 = 10</span> m. For <span class="m">d = 34</span>, '
         '<span class="m">Z = 350 / 34 ≈ 10.29</span> m, and for <span class="m">d = 36</span>, '
         '<span class="m">350 / 36 ≈ 9.72</span> m. A one-pixel error causes a mistake of about 0.3 m, and the farther away '
         'the point, the larger the mistake.'),
        ('A window has the structure tensor <span class="m">M = [50 0; 0 50]</span>, and <span class="m">k = 0.05</span>. '
         'What is the Harris response, and is the window a corner, an edge or flat?',
         '<span class="m">det = 2500</span>, <span class="m">trace = 100</span>, so <span class="m">R = 2500 − 0.05 · 100<sup>2'
         '</sup> = 2500 − 500 = 2000</span>. The value is large and positive, and both eigenvalues are equal and large (50 '
         'and 50), so the window is a corner.'),
        ('70 percent of the matches are correct, a homography needs a sample of 4 matches, and we want a 0.99 probability '
         'that at least one sample is entirely correct. How many RANSAC iterations are needed?',
         '<span class="m">w<sup>s</sup> = 0.7<sup>4</sup> ≈ 0.2401</span>, so '
         '<span class="m">N = log(0.01) / log(1 − 0.2401) ≈ 4.605 / 0.2745 ≈ 16.8</span>. Rounding up gives 17 '
         'iterations.'),
        ('Given the boxes <span class="m">(0, 0, 4, 4)</span> and <span class="m">(2, 2, 6, 6)</span>, what is the IoU? With '
         'a threshold of 0.5, does the prediction count as correct?',
         'The intersection is <span class="m">2 × 2 = 4</span> and the union is <span class="m">16 + 16 − 4 = 28</span>, so '
         '<span class="m">IoU = 4 / 28 ≈ 0.14</span>. That is far below the threshold, so the prediction does not count as '
         'correct.'),
        ('Is each of the following outputs classification, object detection or segmentation? (a) "This photo shows a '
         'beach." (b) A rectangle around every face in a photo. (c) Marking every pixel that belongs to a tumor in a medical '
         'scan.',
         '(a) Classification: a single label for the whole image. (b) Object detection: a box and a label for each object. '
         '(c) Segmentation: a class for each pixel. The more detailed the output, the more expensive it is to prepare the '
         'labeled data.'),
    ],
    ileri=[
        'R. Szeliski, <em>Computer Vision: Algorithms and Applications</em> (2nd ed., 2022): a reference work that covers '
        'the camera model, features, matching and detection in depth, with many examples.',
        'R. Hartley and A. Zisserman, <em>Multiple View Geometry in Computer Vision</em> (2nd ed., 2004): lays the '
        'mathematical foundations of camera geometry, homographies and stereo.',
        'S. J. D. Prince, <em>Computer Vision: Models, Learning, and Inference</em> (2012): presents vision from the '
        'standpoint of probabilistic models and learning.',
    ],
)
