# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 20 lecture notes: the question, history and core concepts of Medical '
             'Image Processing; the Hounsfield unit and windowing, region growing and the Dice coefficient, image '
             'registration; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A radiologist sees a nodule on a lung CT scan and wants to know whether it has grown by the scan taken three '
          'months later. To answer, she has to outline the nodule, measure its volume and bring the two scans into the '
          'same alignment. Medical image processing is the course about these three jobs: displaying the image '
          'correctly, separating a structure, and comparing images. These notes introduce the course and show its core '
          'ideas with small numbers you can compute by hand.'),
    ciktilar=[
        ('Pixel values', 'Compute the Hounsfield unit from an attenuation coefficient; turn a CT value into a display '
                         'gray level with a window level and width.'),
        ('Segmentation', 'Apply region growing step by step on a small image and show how the tolerance changes the '
                         'result.'),
        ('Measurement', 'Compute Dice and intersection over union; find a volume from the voxel count and voxel size.'),
        ('Registration', 'Search for the shift that minimizes a similarity measure; apply a rigid transform to landmarks '
                         'and find the target registration error.'),
        ('Place of the course', 'State what separates medical image processing from image processing, computer vision, '
                                'explainable AI and bioinformatics.'),
    ],
    giris=[
        'In an ordinary photograph a pixel describes brightness, and changing the brightness a little does not spoil the '
        'picture. In a medical image the values carry physical meaning: in CT a pixel tells how strongly the tissue '
        'absorbs X-rays, in MRI it reflects the magnetic properties of the tissue. So every operation also asks: does it '
        'keep the meaning of the measurement?',
        'The question of the course can be summed up in three steps. First the image is read and displayed correctly '
        '(DICOM, windowing). Then the structure of interest, an organ or a tumor, is separated and measured '
        '(segmentation). Finally the images of the same patient at different times or from different scanners are placed '
        'in the same coordinate system (registration). Success is also measured differently from ordinary image '
        'processing: the result is compared with a boundary drawn by a physician and with clinical decision criteria.',
        ('h3', 'Pixel or voxel?'),
        'CT and MRI give not a single image but a <strong>volume</strong> made of stacked slices. The smallest element of a '
        'volume is the voxel, and a voxel has size in three directions, for example 0.8 × 0.8 × 2.5 mm. The slice '
        'thickness is often larger than the in-plane pixel spacing. To find the volume of a structure the voxel count '
        'must be multiplied by these dimensions; a measurement made without knowing them comes out wrong.',
    ],
    cekirdek=[
        dict(baslik='The Hounsfield unit and windowing', govde=[
            'A CT scanner measures how much an X-ray beam weakens as it passes through tissue and computes an attenuation '
            'coefficient <span class="m">μ</span> for every voxel. This number depends on the scanner and the beam energy, '
            'so scanners convert it to a unit scaled against water.',
            ('tanim', 'Hounsfield unit (HU)', '<span class="m">HU = 1000 · (μ − μ<sub>water</sub>) / μ<sub>water</sub></span>. '
             'Water is 0 HU and air is about −1000 HU; soft tissue lies between 0 and 100, bone from a few hundred HU '
             'upward.'),
            'Medical images are stored with 12 bits or more (for example −1024 to 3071, 4096 levels); a display shows 256 gray '
            'levels, and the eye cannot tell that many apart anyway. <strong>Windowing</strong> spreads one range of HU '
            'values linearly over 0–255. The range is given by two numbers: the window level <span class="m">L</span> '
            '(the center) and the window width <span class="m">W</span>. Everything below <span class="m">L − W/2</span> '
            'becomes black and everything above <span class="m">L + W/2</span> becomes white: '
            '<span class="m">g = 255 · (HU − (L − W/2)) / W</span> (clipped to 0–255).',
            ('ornek', 'From attenuation coefficient to window', '<p>The attenuation values are illustrative; the '
             'coefficient of water is taken as <span class="m">μ<sub>water</sub> = 0.20 cm<sup>−1</sup></span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Fat</strong>, <span class="m">μ = 0.18</span>: <span class="m">HU = 1000 · (0.18 − 0.20)/0.20 = −100</span>.</li>'
             '<li><strong>Soft tissue</strong>, <span class="m">μ = 0.208</span>: <span class="m">HU = 1000 · 0.008/0.20 = 40</span>.</li>'
             '<li><strong>Bone</strong>, <span class="m">μ = 0.38</span>: <span class="m">HU = 1000 · 0.18/0.20 = 900</span>.</li>'
             '<li><strong>Soft-tissue window</strong>, <span class="m">L = 40, W = 400</span>: the range is '
             '<span class="m">[−160, 240]</span>. For fat, <span class="m">g = 255 · (−100 + 160)/400 ≈ 38</span>; for '
             'tissue <span class="m">255 · 200/400 = 127.5 ≈ 128</span>; for a lesion of 70 HU '
             '<span class="m">255 · 230/400 ≈ 147</span>; bone is above 240, so it is 255 (white).</li>'
             '<li><strong>Lung window</strong>, <span class="m">L = −600, W = 1500</span>: the range is '
             '<span class="m">[−1350, 150]</span>. For lung tissue (−800 HU), '
             '<span class="m">g = 255 · 550/1500 = 93.5</span>; for soft tissue (40 HU) '
             '<span class="m">255 · 1390/1500 ≈ 236</span>, almost white.</li></ol>'
             '<p>The same 40 HU tissue is mid-gray (128) in one window and almost white (236) in the other. The 140 HU '
             'difference between fat and tissue is spread over 89 gray levels in the soft-tissue window but gets only 24 '
             'in the lung window. A narrow window magnifies small differences; a wide window keeps very different tissues '
             'in one picture.</p>'),
            'This is why a radiologist looks at the same slice through lung, soft-tissue and bone windows. A window changes '
            'only the <em>display</em>; the data stays at its 12-bit values. For measurement and model training the '
            'original HU values or a deliberately chosen window are used.',
            ('hata', '<p>Saving a windowed 8-bit image and later using it as if it held "HU values". Every value outside '
             'the window has been clipped to 0 or 255 and cannot be recovered: in the soft-tissue window above, a '
             'material of 300 HU and bone at 900 HU both come out the same white. For measurement the original DICOM '
             'values are kept.</p>'),
        ]),
        dict(baslik='Segmentation and the Dice coefficient', govde=[
            'Segmentation assigns every voxel to a class; in its simplest form "tumor" or "not tumor". The result is a '
            '<em>mask</em>: 1 for the voxels of interest and 0 for the rest. The most intuitive classical method is '
            '<strong>region growing</strong>: the user places a seed inside the tumor; a neighbor of the seed joins the '
            'region if its value differs from the seed by at most <span class="m">T</span>, the neighbors of the new '
            'members are examined by the same rule, and growing stops when no neighbor is left to join.',
            ('ornek', 'Region growing on a 5 by 5 slice', '<p>A small part of a contrast-enhanced slice (the values are '
             'illustrative). The tumor is bright, its surroundings dark:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>40</td><td>42</td><td>45</td><td>41</td><td>38</td></tr>'
             '<tr><td>39</td><td><strong>85</strong></td><td><strong>90</strong></td><td>44</td><td>40</td></tr>'
             '<tr><td>41</td><td><strong>88</strong></td><td><strong>92</strong></td><td><strong>87</strong></td><td>43</td></tr>'
             '<tr><td>40</td><td>43</td><td><strong>86</strong></td><td>41</td><td>42</td></tr>'
             '<tr><td>38</td><td>40</td><td>41</td><td>39</td><td>40</td></tr></tbody></table></div>'
             '<p>The seed is the central 92, the neighborhood is four-way (up, down, left, right), the tolerance is '
             '<span class="m">T = 10</span>: the acceptance range is <span class="m">82–102</span>.</p>'
             '<ol class="nt-steps">'
             '<li>The neighbors of the seed are 90 (up), 88 (left), 87 (right) and 86 (down). All four are in range and '
             'all join.</li>'
             '<li>The new neighbors of 90 are 42 (up) and 44 (right); of 88, 41 and 43; of 87, 44, 43 and 41; of 86, 43, '
             '41 and 41. All of them are below 45, nowhere near 82, so none joins. The one exception is the 85 at the '
             'upper left, a neighbor of both 90 and 88: it is in range and joins.</li>'
             '<li>The neighbors of 85 are 42, 39, 88 and 90: nothing new joins, growing stops.</li>'
             '<li>The region has 6 pixels: 85, 90, 88, 92, 87, 86.</li></ol>'
             '<p>Suppose the expert\'s mask contains all six of these pixels and also the 44 to the right of the 90, so 7 '
             'pixels. The intersection of the two masks is 6 pixels.</p>'),
            ('tanim', 'Dice coefficient and IoU', '<p>Let the two masks be <span class="m">A</span> (algorithm) and '
             '<span class="m">B</span> (expert). <span class="m">Dice = 2 |A ∩ B| / (|A| + |B|)</span>; '
             '<span class="m">IoU = |A ∩ B| / |A ∪ B|</span> (intersection over union). Both run from 0 (no overlap) to '
             '1 (perfect overlap), and they convert into each other by <span class="m">Dice = 2·IoU / (1 + IoU)</span>.</p>'),
            'In the example <span class="m">|A| = 6</span>, <span class="m">|B| = 7</span>, <span class="m">|A ∩ B| = 6</span>: '
            '<span class="m">Dice = 2·6/(6 + 7) = 12/13 ≈ 0.92</span>; the union has 7 pixels, so '
            '<span class="m">IoU = 6/7 ≈ 0.86</span>. Volume also comes from the segmentation: with a voxel size of '
            '1 × 1 × 3 mm one voxel is 3 mm³, and 6 voxels make 18 mm³. This is how region volumes are found in '
            'radiotherapy, tumor follow-up and brain MRI.',
            ('h3', 'Why Dice and not accuracy?'),
            'A lesion is a tiny part of the scanned volume. Even a completely empty mask that finds nothing classifies most '
            'voxels correctly: its accuracy is high but its Dice is 0. In segmentation, success is therefore reported with '
            'measures that look at the lesion itself (Dice, IoU, surface distance).',
            ('hata', '<p>Expecting a "better" result from a larger tolerance. In the same example, with '
             '<span class="m">T = 50</span> the acceptance range becomes 42–142; surrounding values such as 42, 43, 44 and 45 '
             'also join and the region leaks to 12 pixels. Then <span class="m">Dice = 2·6/(12 + 7) ≈ 0.63</span>. The '
             'tolerance is tuned to the image; denoising comes first and the result is always compared with the expert '
             'mask.</p>'),
        ]),
        dict(baslik='Image registration', govde=[
            'Two scans of the same patient are never taken in exactly the same position: the patient may have shifted, '
            'rotated or held the breath differently. <strong>Registration</strong> finds the transform that brings a '
            '<em>moving</em> image into the same coordinate system as a <em>fixed</em> one. The transform can be rigid '
            '(translation and rotation only) or deformable, which also describes the stretching of tissue. Finding it is an '
            'optimization problem: change the transform, measure how similar the two images are with a '
            '<em>similarity measure</em>, and keep the transform that makes the measure best.',
            ('tanim', 'Similarity measures', '<p>For images from the same scanner the sum of squared differences '
             '(<span class="m">SSD = Σ (f<sub>i</sub> − m<sub>i</sub>)<sup>2</sup></span>) is used; the transform that '
             'makes it smallest is the best one. In different modalities such as CT and MRI the same tissue has a '
             'different brightness, so measures based on the information two intensity distributions share '
             '(mutual information) are used.</p>'),
            ('ornek', 'Finding a shift on a one-dimensional profile', '<p>A profile from the fixed image is '
             '<span class="m">f = [0, 1, 5, 9, 5, 1, 0, 0]</span> and one from the moving image is '
             '<span class="m">m = [0, 0, 0, 1, 5, 9, 5, 1]</span>. The moving profile looks like a copy of the fixed one '
             'shifted to the right. We compare <span class="m">f<sub>i</sub></span> with '
             '<span class="m">m<sub>i+s</sub></span> (that is, <span class="m">m</span> is pulled left by '
             '<span class="m">s</span>) and compute the mean squared difference only over the points that overlap.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>s</th><th>Overlapping points</th>'
             '<th>Sum of squared differences</th><th>Mean</th></tr></thead><tbody>'
             '<tr><td>0</td><td>8</td><td>180</td><td>22.5</td></tr>'
             '<tr><td>1</td><td>7</td><td>66</td><td>9.43</td></tr>'
             '<tr><td>2</td><td>6</td><td>0</td><td>0</td></tr>'
             '<tr><td>3</td><td>5</td><td>65</td><td>13</td></tr>'
             '<tr><td>4</td><td>4</td><td>153</td><td>38.25</td></tr></tbody></table></div>'
             '<p>For <span class="m">s = 0</span> the differences are <span class="m">0, −1, 5, 8, 0, −8, −5, −1</span>; '
             'their squares sum to <span class="m">0 + 1 + 25 + 64 + 0 + 64 + 25 + 1 = 180</span>. For '
             '<span class="m">s = 2</span> the two profiles coincide and the difference is zero. So the moving image is '
             'shifted 2 pixels to the right, and registration pulls it 2 pixels to the left.</p>'),
            'Real registration applies the same logic in three dimensions, with rotations and many parameters. Because '
            'trying every transform is impossible, an optimizer such as gradient descent is used. The transform can also '
            'be found from landmarks (the same anatomical points marked by hand or automatically in both images). The '
            'quality of the result is measured by the <strong>target registration error</strong> (TRE): the distance '
            'between the transformed position of a point that was not used in the registration and its true position.',
            ('hata', '<p>Assuming that registration is correct because the similarity measure went down. If the two '
             'images share little structure, or the measure has several good solutions, the optimizer can stop in the '
             'wrong place. The result is checked with TRE on landmarks that were not used in the registration, and by '
             'eye.</p>'),
        ]),
    ],
    ozet=[
        'Pixel values in medical images carry physical meaning; CT values are given in Hounsfield units, scaled against '
        'water, and the element of a volume is the voxel.',
        'Windowing spreads a range of HU over 0–255 and changes only the display; the window level and width decide which '
        'tissue is visible, and the original data must be kept.',
        'Segmentation assigns classes to voxels; in region growing the tolerance decides the result directly. A volume is '
        'the voxel count times the voxel size.',
        'Segmentation is measured against an expert mask with Dice or IoU; accuracy alone is not used because it misleads '
        'for small lesions.',
        'Registration searches for the transform that makes a similarity measure best; success is checked with the target '
        'registration error on landmarks that were not used.',
    ],
    sorular=[
        ('The attenuation coefficient of water is 0.20 and that of a material is 0.30 cm<sup>−1</sup>. What is the '
         'material\'s HU value? Compute it also for a material (air-like) with coefficient 0.12.',
         '<span class="m">HU = 1000 · (0.30 − 0.20)/0.20 = 500</span>. For the second material '
         '<span class="m">1000 · (0.12 − 0.20)/0.20 = −400</span>. A coefficient smaller than water\'s gives a negative HU.'),
        ('In the soft-tissue window (<span class="m">L = 40, W = 400</span>), what gray levels do voxels of 140, 300 and '
         '−200 HU get?',
         'The range is <span class="m">[−160, 240]</span>. For 140: <span class="m">255 · 300/400 = 191.25 ≈ 191</span>. '
         '300 is above 240, so it is 255. −200 is below −160, so it is 0.'),
        ('The algorithm\'s mask has 50 voxels, the expert\'s has 60, and they overlap on 40 voxels. What are Dice and '
         'IoU?',
         '<span class="m">Dice = 2·40/(50 + 60) = 80/110 ≈ 0.73</span>. The union is <span class="m">50 + 60 − 40 = 70</span>, '
         '<span class="m">IoU = 40/70 ≈ 0.57</span>.'),
        ('In a CT with a voxel size of 0.8 × 0.8 × 2.5 mm, a segmented organ has 12 500 voxels. What is its volume in '
         'mL? (1 mL = 1000 mm³)',
         'One voxel is <span class="m">0.8 · 0.8 · 2.5 = 1.6 mm³</span>. The volume is '
         '<span class="m">12 500 · 1.6 = 20 000 mm³ = 20 mL</span>. Forgetting the slice thickness (2.5) and multiplying '
         'by 0.64 only would give a result about 4 times too small.'),
        ('In the fixed image two landmarks are A′ = (1, 1) and B′ = (−1, 2); in the moving image they are A = (2, 0) and '
         'B = (2, 2). The moving points are first rotated by 90° counterclockwise, <span class="m">(x, y) → (−y, x)</span>, '
         'then translated by <span class="m">(1, −1)</span>. Where do the points end up, and what is the error for B?',
         'A: rotation gives <span class="m">(0, 2)</span>, translation <span class="m">(1, 1)</span>; it coincides with '
         'A′ (error 0). B: rotation gives <span class="m">(−2, 2)</span>, translation <span class="m">(−1, 1)</span>; '
         'since B′ = (−1, 2) the difference is <span class="m">(0, −1)</span>, an error of 1 unit.'),
        ('A CT volume has 1 000 000 voxels and the lesion has 100. What are the accuracy and the Dice of an empty mask '
         'that finds nothing? What does this show?',
         '999 900 voxels are classified correctly: accuracy <span class="m">999 900/1 000 000 = 99.99%</span>. The '
         'intersection is 0, so <span class="m">Dice = 0</span>. Because the lesion is a tiny part of the volume, accuracy '
         'does not show segmentation success; measures that look at the lesion, such as Dice, are used.'),
    ],
    ileri=[
        'P. Suetens, <em>Fundamentals of Medical Imaging</em> (3rd ed., 2017): explains the physics of X-ray, CT, MRI and '
        'ultrasound and how the image is formed.',
        'I. Bankman (ed.), <em>Handbook of Medical Image Processing and Analysis</em> (2nd ed., 2008): a broad reference '
        'covering segmentation, registration and quantification methods chapter by chapter.',
        'G. Litjens et al., "A Survey on Deep Learning in Medical Image Analysis", <em>Medical Image Analysis</em> 42 '
        '(2017): reviews deep learning applications in medical image classification, segmentation and registration.',
    ],
)
