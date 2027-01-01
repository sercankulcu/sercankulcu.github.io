# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 20 lecture notes, Medical Image Processing: the Hounsfield unit and windowing, region growing and the Dice coefficient, image registration.',
    lead=('A radiologist spots a nodule on a computed tomography (CT) scan of the lungs and wants to know whether it has grown on the follow-up scan '
          'taken three months later. To find out, she has to outline the nodule, measure its volume and line the two '
          'scans up with each other. Medical image processing is the course about exactly these three jobs: displaying '
          'an image correctly, separating out a structure, and comparing images. These notes introduce the course and '
          'illustrate its core ideas with small numbers you can work out by hand.'),
    ciktilar=[
        ('Pixel values', 'Compute the Hounsfield unit from an attenuation coefficient, and convert a CT value into a '
                         'display gray level using a window level and width.'),
        ('Segmentation', 'Carry out region growing step by step on a small image and show how the tolerance affects the '
                         'result.'),
        ('Measurement', 'Compute Dice and intersection over union, and find a volume from the voxel count and voxel '
                        'size.'),
        ('Registration', 'Search for the shift that minimizes the squared differences, apply a rigid transform to landmarks '
                         'and find the target registration error.'),
        ('Where the course fits', 'Explain how medical image processing differs from image processing, computer vision, '
                                  'explainable AI and bioinformatics.'),
    ],
    giris=[
        'In an ordinary photograph a pixel records brightness, and nudging the brightness a little does no harm to the '
        'picture. In a medical image the values have physical meaning: in CT a pixel says how strongly the tissue '
        'absorbs X-rays, and in magnetic resonance imaging (MRI) it reflects the tissue\'s magnetic properties. Every operation therefore has to '
        'answer a further question: does it preserve the meaning of the measurement?',
        'The course\'s question can be summed up in three steps. First, the image has to be read and displayed '
        'correctly (DICOM, the standard file format for medical images, and windowing). Next, the structure of interest, such as an organ or a tumor, is separated out '
        'and measured (segmentation). Finally, images of the same patient taken at different times or on different '
        'scanners are brought into one coordinate system (registration). Success is also judged differently than in '
        'ordinary image processing: results are compared with a boundary drawn by a physician and with clinical '
        'decision criteria.',
        ('h3', 'Pixel or voxel?'),
        'CT and MRI produce not a single image but a <strong>volume</strong> built from stacked slices. The smallest '
        'element of a volume is the voxel, which has a size in all three directions, for example 0.8 × 0.8 × 2.5 mm. '
        'The slice thickness is often larger than the pixel spacing within a slice. To find the volume of a structure, '
        'you multiply the voxel count by these dimensions; a measurement made without knowing them will be wrong.',
    ],
    cekirdek=[
        dict(baslik='The Hounsfield unit and windowing', govde=[
            'A CT scanner measures how much an X-ray beam is weakened as it passes through tissue and computes an '
            'attenuation coefficient <span class="m">μ</span> for each voxel. Because this number depends on the scanner '
            'and the beam energy, scanners convert it to a unit scaled relative to water.',
            ('tanim', 'Hounsfield unit (HU)', '<span class="m">HU = 1000 · (μ − μ<sub>water</sub>) / μ<sub>water</sub></span>. '
             'Water is 0 HU and air about −1000 HU; soft tissue falls between 0 and 100, and bone starts at a few '
             'hundred HU and goes up from there.'),
            'Medical images are stored with 12 bits or more (for example −1024 to 3071, which is 4096 levels), whereas a '
            'display shows 256 gray levels, and the eye could not tell that many apart anyway. <strong>Windowing</strong> '
            'maps one range of HU values linearly onto 0–255. The range is set by two numbers, the window level '
            '<span class="m">L</span> (its center) and the window width <span class="m">W</span>. Everything below '
            '<span class="m">L − W/2</span> becomes black and everything above <span class="m">L + W/2</span> becomes '
            'white: <span class="m">g = 255 · (HU − (L − W/2)) / W</span>, clipped to 0–255.',
            ('ornek', 'From attenuation coefficient to window', '<p>The attenuation values here are illustrative, and the '
             'coefficient of water is taken to be <span class="m">μ<sub>water</sub> = 0.20 cm<sup>−1</sup></span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Fat</strong>, <span class="m">μ = 0.18</span>: <span class="m">HU = 1000 · (0.18 − 0.20)/0.20 = −100</span>.</li>'
             '<li><strong>Soft tissue</strong>, <span class="m">μ = 0.208</span>: <span class="m">HU = 1000 · 0.008/0.20 = 40</span>.</li>'
             '<li><strong>Bone</strong>, <span class="m">μ = 0.38</span>: <span class="m">HU = 1000 · 0.18/0.20 = 900</span>.</li>'
             '<li><strong>Soft-tissue window</strong>, <span class="m">L = 40, W = 400</span>: the range is '
             '<span class="m">[−160, 240]</span>. Fat gets <span class="m">g = 255 · (−100 + 160)/400 ≈ 38</span>, '
             'soft tissue <span class="m">255 · 200/400 = 127.5 ≈ 128</span>, and a 70 HU lesion '
             '<span class="m">255 · 230/400 ≈ 147</span>. Bone lies above 240, so it is shown as 255 (white).</li>'
             '<li><strong>Lung window</strong>, <span class="m">L = −600, W = 1500</span>: the range is '
             '<span class="m">[−1350, 150]</span>. Lung tissue (−800 HU) gets '
             '<span class="m">g = 255 · 550/1500 = 93.5</span>, while soft tissue (40 HU) gets '
             '<span class="m">255 · 1390/1500 ≈ 236</span>, close to white.</li></ol>'
             '<p>The same 40 HU tissue is mid-gray (128) in one window and nearly white (236) in the other. The 140 HU '
             'difference between fat and soft tissue spans 89 gray levels in the soft-tissue window but only 24 in the '
             'lung window. A narrow window magnifies small differences, while a wide one fits very different tissues into '
             'a single picture.</p>'),
            'That is why a radiologist examines the same slice through lung, soft-tissue and bone windows. A window '
            'changes only the <em>display</em>; the data keeps its 12-bit values. Measurement and model training use '
            'either the original HU values or a deliberately chosen window.',
            ('hata', '<p>Saving a windowed 8-bit image and later treating it as if it held "HU values". Every value '
             'outside the window has been clipped to 0 or 255 and is lost for good: in the soft-tissue window above, a '
             '300 HU material and 900 HU bone come out as the same white. Measurements are made on the original DICOM '
             'values, which must be kept.</p>'),
        ]),
        dict(baslik='Segmentation and the Dice coefficient', govde=[
            'Segmentation assigns every voxel to a class, in the simplest case "tumor" or "not tumor". The result is a '
            '<em>mask</em> with 1 for the voxels of interest and 0 everywhere else. The most intuitive classical method '
            'is <strong>region growing</strong>. The user places a seed inside the tumor, and any neighbor whose value '
            'differs from the seed by at most <span class="m">T</span> joins the region. The neighbors of each new member '
            'are then tested by the same rule, and growing stops when no neighbor is left that can join.',
            ('ornek', 'Region growing on a 5 by 5 slice', '<p>Below is a small part of a slice taken after a contrast agent was given (the '
             'values are illustrative). The tumor is bright and its surroundings are dark:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>40</td><td>42</td><td>45</td><td>41</td><td>38</td></tr>'
             '<tr><td>39</td><td><strong>85</strong></td><td><strong>90</strong></td><td>44</td><td>40</td></tr>'
             '<tr><td>41</td><td><strong>88</strong></td><td><strong>92</strong></td><td><strong>87</strong></td><td>43</td></tr>'
             '<tr><td>40</td><td>43</td><td><strong>86</strong></td><td>41</td><td>42</td></tr>'
             '<tr><td>38</td><td>40</td><td>41</td><td>39</td><td>40</td></tr></tbody></table></div>'
             '<p>The seed is the central 92, neighbors are taken in four directions (up, down, left, right), and the '
             'tolerance is <span class="m">T = 10</span>, so the acceptance range is <span class="m">82–102</span>.</p>'
             '<ol class="nt-steps">'
             '<li>The seed\'s neighbors are 90 (up), 88 (left), 87 (right) and 86 (down). All four fall in the range, so '
             'all of them join.</li>'
             '<li>The new neighbors are 45 (up) and 44 (right) for 90; 41 and 43 for 88; 44, 43 and 41 for 87; and 43, '
             '41 and 41 for 86. None of these exceeds 45, which is nowhere near 82, so none of them joins. The one exception is '
             'the 85 in the upper left, which neighbors both 90 and 88: it is in range and joins.</li>'
             '<li>The neighbors of 85 are 42, 39, 88 and 90. Nothing new joins, so growing stops.</li>'
             '<li>The region contains 6 pixels: 85, 90, 88, 92, 87, 86.</li></ol>'
             '<p>Some versions compare a neighbor with the current mean of the region instead of the seed; the Try It slide '
             'in the presentation works that way.</p>'
             '<p>Suppose the expert\'s mask contains all six of these pixels plus the 44 to the right of the 90, making 7 '
             'pixels. The two masks then share 6 pixels.</p>'),
            ('tanim', 'Dice coefficient and IoU', '<p>Call the two masks <span class="m">A</span> (algorithm) and '
             '<span class="m">B</span> (expert). Then <span class="m">Dice = 2 |A ∩ B| / (|A| + |B|)</span> and '
             '<span class="m">IoU = |A ∩ B| / |A ∪ B|</span> (intersection over union). Both range from 0 (no overlap) to '
             '1 (perfect overlap), and one can be converted to the other with <span class="m">Dice = 2·IoU / (1 + IoU)</span>.</p>'),
            'In the example <span class="m">|A| = 6</span>, <span class="m">|B| = 7</span> and <span class="m">|A ∩ B| = 6</span>, '
            'so <span class="m">Dice = 2·6/(6 + 7) = 12/13 ≈ 0.92</span>. The union has 7 pixels, giving '
            '<span class="m">IoU = 6/7 ≈ 0.86</span>. The segmentation also yields a volume: with a voxel size of '
            '1 × 1 × 3 mm, each voxel is 3 mm³, and 6 voxels make 18 mm³. Region volumes in radiotherapy, tumor '
            'follow-up and brain MRI are found in exactly this way.',
            ('h3', 'Why Dice and not accuracy?'),
            'A lesion occupies a tiny fraction of the scanned volume. Even a completely empty mask that detects nothing '
            'classifies most voxels correctly, so its accuracy is high while its Dice is 0. That is why segmentation '
            'results are reported with measures that focus on the lesion itself (Dice, IoU, surface distance).',
            ('hata', '<p>Expecting a larger tolerance to give a "better" result. In the same example, '
             '<span class="m">T = 50</span> widens the acceptance range to 42–142, so surrounding values such as 42, 43, '
             '44 and 45 also join and the region leaks out to 12 pixels. Then <span class="m">Dice = 2·7/(12 + 7) ≈ 0.74</span>. '
             'The tolerance has to be tuned to the image, noise should be reduced first, and the result should always be '
             'compared with the expert mask.</p>'),
        ]),
        dict(baslik='Image registration', govde=[
            'Two scans of the same patient are never taken in exactly the same position: the patient may have shifted, '
            'turned, or held their breath differently. <strong>Registration</strong> finds the transform that brings a '
            '<em>moving</em> image into the coordinate system of a <em>fixed</em> one. The transform may be rigid '
            '(translation and rotation only) or deformable, in which case it also captures how tissue stretches. Finding '
            'it is an optimization problem: adjust the transform, use a <em>similarity measure</em> to score how alike '
            'the two images are, and keep the transform with the best score.',
            ('tanim', 'Similarity measures', '<p>For images from the same scanner, the sum of squared differences '
             '(<span class="m">SSD = Σ (f<sub>i</sub> − m<sub>i</sub>)<sup>2</sup></span>) is used, and the transform '
             'that minimizes it is the best one. Across modalities such as CT and MRI, the same tissue appears with '
             'different brightness, so measures based on how much information the two intensity distributions share '
             '(mutual information) are used instead.</p>'),
            ('ornek', 'Finding a shift on a one-dimensional profile', '<p>Take a profile '
             '<span class="m">f = [0, 1, 5, 9, 5, 1, 0, 0]</span> from the fixed image and a profile '
             '<span class="m">m = [0, 0, 0, 1, 5, 9, 5, 1]</span> from the moving image. The moving profile looks like a '
             'copy of the fixed one shifted to the right. We compare <span class="m">f<sub>i</sub></span> with '
             '<span class="m">m<sub>i+s</sub></span> (in other words, we pull <span class="m">m</span> left by '
             '<span class="m">s</span>) and compute the mean squared difference over the overlapping points only.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>s</th><th>Overlapping points</th>'
             '<th>Sum of squared differences</th><th>Mean</th></tr></thead><tbody>'
             '<tr><td>0</td><td>8</td><td>180</td><td>22.5</td></tr>'
             '<tr><td>1</td><td>7</td><td>66</td><td>9.43</td></tr>'
             '<tr><td>2</td><td>6</td><td>0</td><td>0</td></tr>'
             '<tr><td>3</td><td>5</td><td>65</td><td>13</td></tr>'
             '<tr><td>4</td><td>4</td><td>153</td><td>38.25</td></tr></tbody></table></div>'
             '<p>For <span class="m">s = 0</span> the differences are <span class="m">0, −1, 5, 8, 0, −8, −5, −1</span>, '
             'and their squares add up to <span class="m">0 + 1 + 25 + 64 + 0 + 64 + 25 + 1 = 180</span>. At '
             '<span class="m">s = 2</span> the two profiles match exactly and the difference is zero. The moving image is '
             'therefore shifted 2 pixels to the right, and registration moves it 2 pixels back to the left.</p>'),
            'Real registration follows the same logic in three dimensions, with rotations and many more parameters. Since '
            'trying every possible transform is out of the question, an optimizer such as gradient descent is used. The '
            'transform can also be computed from landmarks, the same anatomical points marked by hand or automatically in '
            'both images. The quality of the result is measured by the <strong>target registration error</strong> (TRE): '
            'the distance between where a point not used in the registration ends up after the transform and where it '
            'really is.',
            ('hata', '<p>Assuming a registration is correct just because the similarity measure improved. If the two '
             'images have little structure in common, or the measure has several good solutions, the optimizer can stop '
             'in the wrong place. The result should be checked visually and with TRE on landmarks that were not used in '
             'the registration.</p>'),
        ]),
    ],
    ozet=[
        'Pixel values in medical images have physical meaning: CT values are given in Hounsfield units, scaled relative '
        'to water, and the basic element of a volume is the voxel.',
        'Windowing maps a range of HU values onto 0–255 and affects only the display. The window level and width decide '
        'which tissue is visible, and the original data must be kept.',
        'Segmentation assigns a class to each voxel, and in region growing the tolerance directly determines the result. '
        'A volume is the voxel count multiplied by the voxel size.',
        'Segmentation is evaluated against an expert mask using Dice or IoU; accuracy alone is not used because it is '
        'misleading for small lesions.',
        'Registration searches for the transform that gives the best value of a similarity measure, and its success is '
        'checked with the target registration error on landmarks that were not used.',
    ],
    sorular=[
        ('The attenuation coefficient of water is 0.20 and that of a certain material is 0.30 cm<sup>−1</sup>. What is the '
         'material\'s HU value? Compute it also for a tissue containing air, with a coefficient of 0.12.',
         '<span class="m">HU = 1000 · (0.30 − 0.20)/0.20 = 500</span>. For the tissue containing air it is '
         '<span class="m">1000 · (0.12 − 0.20)/0.20 = −400</span>. Any coefficient smaller than that of water gives a '
         'negative HU.'),
        ('In the soft-tissue window (<span class="m">L = 40, W = 400</span>), what gray levels do voxels of 140, 300 and '
         '−200 HU receive?',
         'The range is <span class="m">[−160, 240]</span>. For 140, <span class="m">255 · 300/400 = 191.25 ≈ 191</span>. '
         'Since 300 is above 240, it becomes 255, and since −200 is below −160, it becomes 0.'),
        ('The algorithm\'s mask has 50 voxels and the expert\'s has 60, with 40 voxels in common. What are Dice and '
         'IoU?',
         '<span class="m">Dice = 2·40/(50 + 60) = 80/110 ≈ 0.73</span>. The union is <span class="m">50 + 60 − 40 = 70</span>, '
         'so <span class="m">IoU = 40/70 ≈ 0.57</span>.'),
        ('In a CT scan with a voxel size of 0.8 × 0.8 × 2.5 mm, a segmented organ covers 12,500 voxels. What is its '
         'volume in mL? (1 mL = 1000 mm³)',
         'One voxel is <span class="m">0.8 · 0.8 · 2.5 = 1.6 mm³</span>, so the volume is '
         '<span class="m">12,500 · 1.6 = 20,000 mm³ = 20 mL</span>. Forgetting the slice thickness (2.5) and multiplying '
         'by 0.64 alone would give a result 2.5 times too small.'),
        ('Two landmarks lie at A′ = (1, 1) and B′ = (−1, 2) in the fixed image and at A = (2, 0) and B = (2, 2) in the '
         'moving image. The moving points are first rotated 90° counterclockwise, <span class="m">(x, y) → (−y, x)</span>, '
         'and then translated by <span class="m">(1, −1)</span>. Where do the points end up, and what is the error for B?',
         'A: the rotation gives <span class="m">(0, 2)</span> and the translation <span class="m">(1, 1)</span>, which '
         'coincides with A′ (error 0). B: the rotation gives <span class="m">(−2, 2)</span> and the translation '
         '<span class="m">(−1, 1)</span>. Since B′ = (−1, 2), the difference is <span class="m">(0, −1)</span>, an error '
         'of 1 unit.'),
        ('A CT volume has 1,000,000 voxels, 100 of which belong to a lesion. What are the accuracy and the Dice of an '
         'empty mask that detects nothing? What does this show?',
         '999,900 voxels are classified correctly, so the accuracy is <span class="m">999,900/1,000,000 = 99.99%</span>. '
         'The intersection is 0, so <span class="m">Dice = 0</span>. Because the lesion is such a small part of the '
         'volume, accuracy says nothing about segmentation quality; measures that focus on the lesion, such as Dice, are '
         'used instead.'),
    ],
    ileri=[
        'P. Suetens, <em>Fundamentals of Medical Imaging</em> (3rd ed., 2017): explains the physics of X-ray, CT, MRI and '
        'ultrasound imaging and how the images are formed.',
        'I. Bankman (ed.), <em>Handbook of Medical Image Processing and Analysis</em> (2nd ed., 2008): a broad reference '
        'that covers segmentation, registration and quantification methods chapter by chapter.',
        'G. Litjens et al., "A Survey on Deep Learning in Medical Image Analysis", <em>Medical Image Analysis</em> 42 '
        '(2017): reviews applications of deep learning to medical image classification, segmentation and registration.',
    ],
)
