# -*- coding: utf-8 -*-
NOT = dict(
    excerpt="Chapter 17 lecture notes, Image Processing: convolution and spatial filters, histogram equalization, thresholding and Otsu's method, with worked examples.",
    lead=('When we scan an old document, the page has turned gray, specks are scattered across it and the writing has '
          'faded. Our eyes can still read it, but to the computer the page is just a table of numbers. Image processing '
          'teaches how to turn that table into a better one: removing the specks, stretching the contrast and separating '
          'the writing from the background. These notes introduce the course and present its three core ideas, '
          'filtering and convolution, histogram equalization and thresholding, with small numbers you can compute by '
          'hand.'),
    ciktilar=[
        ('An image is a matrix', 'Read a gray-level image as a matrix of pixels; compute its memory requirement from its '
                                 'size and bit depth.'),
        ('Convolution and filters', 'Compute the convolution of one pixel with a 3×3 kernel by hand; explain what the '
                                    'averaging, sharpening and Sobel kernels do.'),
        ('Histogram equalization', 'Build the equalization table of a small image from its histogram and cumulative '
                                   'distribution.'),
        ('Thresholding', 'Compute the between-class variance for each threshold in Otsu\'s method and pick the best one.'),
        ('Where the course fits', 'State what separates image processing from computer vision, signal processing, computer '
                                'graphics and medical image processing.'),
    ],
    giris=[
        'Image processing asks: <em>how do we turn an image into another, more useful image?</em> The input is a matrix '
        'of numbers, each giving the brightness of one pixel. In an 8-bit gray-level image the '
        'values run from 0 (black) to 255 (white); in a color image every pixel has three numbers (the red, green and '
        'blue channels). The output is a matrix too: an image with less noise or more contrast, with its edges '
        'emphasized, or converted to black and white.',
        'Most methods in the course are therefore arithmetic on a table and involve no learning: the method is fixed in '
        'advance, and a single image is all it needs. The methods fall into two groups. <em>Point operations</em> change '
        'each pixel by looking only at its own value (raising brightness, histogram equalization, thresholding); '
        '<em>neighborhood operations</em> also look at the surrounding pixels (filters, edge detection, morphology).',
        ('h3', 'Counting memory'),
        'The memory an image needs follows directly from its size: width × height × number of channels × bytes per '
        'pixel. A 512×512 gray-level image with 8 bits per pixel takes 262,144 bytes (256 KiB, where 1 KiB = 1024 bytes); in color (3 channels) '
        'it would take 786,432 bytes (768 KiB). Compression (JPEG, PNG) exists to reduce this number, and it is one of '
        'the last topics in the course.',
    ],
    cekirdek=[
        dict(baslik='Spatial filters and convolution', govde=[
            'The most common neighborhood operation is <strong>convolution</strong>. A small table of weights, the '
            '<em>kernel</em>, slides over the image. At each position the pixels under the kernel are multiplied by the '
            'corresponding weights, the products are added up, and the sum becomes the new value at that position. What '
            'the operation does depends entirely on the kernel\'s weights.',
            ('tanim', 'Convolution (3×3 kernel)', '<span class="m">g(x, y) = Σ<sub>i=−1..1</sub> Σ<sub>j=−1..1</sub> '
             'h(i, j) · f(x−i, y−j)</span>, where <span class="m">f</span> is the input, <span class="m">h</span> the '
             'kernel and <span class="m">g</span> the output. In true convolution the kernel is first rotated by 180°; '
             'the same sum without the rotation is called <em>correlation</em>. For symmetric kernels such as the '
             'averaging kernel the two give the same result. In practice the kernel is often used without rotating it and '
             'the operation is still called convolution; the calculations below do the same.'),
            'The course starts with two example kernels. The <strong>averaging kernel</strong> has all nine weights '
            'equal to <span class="m">1/9</span>; it blurs the image and reduces noise. The <strong>Sobel '
            'kernels</strong> measure how brightness changes horizontally and vertically, and so find edges. Not every filter '
            'has a kernel: the <strong>median filter</strong> sorts the nine values in the neighborhood and takes the middle '
            'one, which removes isolated outlier pixels without leaving a trace.',
            ('ornek', 'One patch, two kernels', '<p>In a 5×5 image the left three columns are dark (10) and the right two '
             'are bright (90), except that the second pixel of the third row is 20 (noise). The 3×3 patch at the center '
             'of the image is:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>10</td><td>10</td><td>90</td></tr>'
             '<tr><td>20</td><td>10</td><td>90</td></tr>'
             '<tr><td>10</td><td>10</td><td>90</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Average.</strong> The sum is <span class="m">10+10+90+20+10+90+10+10+90 = 340</span>; '
             '<span class="m">340/9 ≈ 37.8</span>. The center pixel goes from 10 to 38: the edge has been softened and blurred.</li>'
             '<li><strong>Sobel G<sub>x</sub>.</strong> The kernel is '
             '<span class="m">[−1 0 1; −2 0 2; −1 0 1]</span>. Left column: <span class="m">−1·10 − 2·20 − 1·10 = −60</span>; '
             'right column: <span class="m">1·90 + 2·90 + 1·90 = 360</span>. '
             '<span class="m">G<sub>x</sub> = −60 + 360 = 300</span>.</li>'
             '<li><strong>Sobel G<sub>y</sub>.</strong> The kernel is <span class="m">[−1 −2 −1; 0 0 0; 1 2 1]</span>. Top row: '
             '<span class="m">−10 − 20 − 90 = −120</span>; bottom row: <span class="m">10 + 20 + 90 = 120</span>. '
             '<span class="m">G<sub>y</sub> = 0</span>.</li>'
             '<li><strong>Edge strength.</strong> <span class="m">√(300² + 0²) = 300</span>. The large value signals a '
             'jump in brightness in the horizontal direction, and since <span class="m">G<sub>y</sub> = 0</span>, the edge '
             'is vertical.</li>'
             '<li><strong>True convolution.</strong> If the kernel is rotated by 180° we get '
             '<span class="m">G<sub>x</sub> = −300</span>; only the sign changes, the strength stays the same.</li></ol>'
             '<p>The same patch was smoothed by one kernel and revealed an edge under the other; the two filters differ '
             'only in their kernels.</p>'),
            ('h3', 'Sharpening'),
            'The sharpening kernel gives the center pixel a large positive weight and its four neighbors negative weights '
            '(<span class="m">[0 −1 0; −1 5 −1; 0 −1 0]</span>), so any difference between a pixel and its neighbors is '
            'amplified. Noise is also a "difference", and sharpening amplifies it too. That is why noise is reduced first '
            'and sharpening applied afterwards; and sharpening cannot bring back detail that was never recorded.',
            ('hata', '<p>Forgetting the <span class="m">1/9</span> factor in the averaging kernel. On the patch above the '
             'sum is 340, but an 8-bit image can store at most 255, so the value is clipped to 255 and this area turns white. '
             'Kernels whose weights add up to 1 preserve brightness; derivative kernels such as Sobel add up to 0 and can '
             'give negative results, which must be rescaled for display. At the border of the image the kernel sticks out '
             'past the edge, so a rule is needed, such as replicating the border pixels or padding with zeros.</p>'),
        ]),
        dict(baslik='Histogram equalization', govde=[
            'The <strong>histogram</strong> of an image shows how many pixels there are at each gray level. In a dim '
            'photo the histogram piles up on the left: only part of the 256 available levels is used, and the picture '
            'looks flat. <em>Histogram equalization</em> redistributes the levels so that the histogram spreads over the '
            'whole range. It is a point operation: each gray level is replaced by a new one through a lookup table that '
            'depends only on that level.',
            ('tanim', 'Equalization transform', '<p>For <span class="m">L</span> levels and <span class="m">N</span> pixels, '
             '<span class="m">T(v) = round( (CDF(v) − CDF<sub>min</sub>) / (N − CDF<sub>min</sub>) · (L − 1) )</span>. '
             'Here <span class="m">CDF(v)</span> is the number of pixels with value <span class="m">v</span> or less '
             '(the cumulative distribution) and <span class="m">CDF<sub>min</sub></span> is the first nonzero CDF value.</p>'),
            ('ornek', 'A dim eight-level image', '<p>In an image of 8×8 = 64 pixels the gray levels run from 0 to 7. '
             'The histogram for levels 0..7 is <span class="m">16, 14, 8, 7, 7, 6, 5, 1</span> pixels (the values are '
             'illustrative). The image is dim: the mean level is <span class="m">146/64 ≈ 2.28</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Cumulative distribution.</strong> <span class="m">CDF = 16, 30, 38, 45, 52, 58, 63, 64</span>. '
             'The smallest nonzero value is 16.</li>'
             '<li><strong>Transform.</strong> <span class="m">T(v) = (CDF − 16)/48 · 7</span>: '
             '<span class="m">0; 2.04; 3.21; 4.23; 5.25; 6.13; 6.85; 7</span>.</li>'
             '<li><strong>Rounding.</strong> The new levels are <span class="m">0→0, 1→2, 2→3, 3→4, 4→5, 5→6, 6→7, 7→7</span>.</li>'
             '<li><strong>New histogram.</strong> Level 0: 16, level 2: 14, level 3: 8, level 4: 7, level 5: 7, level 6: 6, '
             'level 7: <span class="m">5 + 1 = 6</span>; level 1 is empty. The mean level is '
             '<span class="m">193/64 ≈ 3.02</span>.</li></ol>'
             '<p>Most pixels have moved up to higher levels, and the mean has risen. The histogram is still not flat: a '
             'perfectly even distribution would have 8 pixels at each level, but pixels that share a level cannot be '
             'separated, so the 16 pixels at level 0 stay together. What equalization does is move the crowded levels '
             'apart. The transform never decreases, so a dark pixel never ends up '
             'brighter than a pixel that was brighter to begin with.</p>'),
            ('hata', '<p>Believing that equalization adds information. In the example above levels 6 and 7 were both '
             'mapped to 7: two levels merged, and this cannot be undone. Level 1 is no longer used at all. Equalization '
             'stretches the existing differences, but it stretches the noise as well; and because it changes brightness, '
             'the original must be kept whenever measurements are to be made on medical or forensic images.</p>'),
        ]),
        dict(baslik='Thresholding and Otsu\'s method', govde=[
            'The simplest way to separate an object from its background is <strong>thresholding</strong>: a threshold '
            '<span class="m">t</span> is chosen; pixels less than or equal to <span class="m">t</span> count as '
            '"background" and larger ones as "foreground". The result is a black-and-white mask. The real question is how to '
            'choose the threshold. Picking one by hand is easy but fails as soon as the lighting changes. Otsu\'s method '
            'finds the threshold automatically from the histogram.',
            'The idea is that a good threshold splits the pixels into two classes that are as far apart as possible. For '
            'each candidate <span class="m">t</span> we compute the weights of the two classes '
            '<span class="m">ω<sub>0</sub>, ω<sub>1</sub></span> (the fractions of pixels) and their means '
            '<span class="m">μ<sub>0</sub>, μ<sub>1</sub></span>, and choose the <span class="m">t</span> with the largest '
            '<strong>between-class variance</strong>.',
            ('tanim', 'Between-class variance', '<span class="m">σ<sub>b</sub><sup>2</sup>(t) = ω<sub>0</sub> · '
             'ω<sub>1</sub> · (μ<sub>0</sub> − μ<sub>1</sub>)<sup>2</sup></span>. The farther apart and the more evenly '
             'sized the two groups are, the larger this value.'),
            ('ornek', 'Otsu on an eight-level histogram', '<p>The histogram of a 20-pixel image for levels 0..7 is '
             '<span class="m">1, 5, 3, 1, 0, 2, 6, 2</span> pixels (the values are illustrative). There are two peaks, '
             'dark levels around 1–2 and bright levels around 6. The values for each <span class="m">t</span> are:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>t</th><th>ω<sub>0</sub></th>'
             '<th>μ<sub>0</sub></th><th>μ<sub>1</sub></th><th>σ<sub>b</sub><sup>2</sup></th></tr></thead><tbody>'
             '<tr><td>0</td><td>0.05</td><td>0.00</td><td>3.89</td><td>0.72</td></tr>'
             '<tr><td>1</td><td>0.30</td><td>0.83</td><td>4.93</td><td>3.52</td></tr>'
             '<tr><td>2</td><td>0.45</td><td>1.22</td><td>5.73</td><td>5.02</td></tr>'
             '<tr><td>3</td><td>0.50</td><td>1.40</td><td>6.00</td><td>5.29</td></tr>'
             '<tr><td>4</td><td>0.50</td><td>1.40</td><td>6.00</td><td>5.29</td></tr>'
             '<tr><td>5</td><td>0.60</td><td>2.00</td><td>6.25</td><td>4.34</td></tr>'
             '<tr><td>6</td><td>0.90</td><td>3.33</td><td>7.00</td><td>1.21</td></tr>'
             '</tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Classes for <span class="m">t = 3</span>.</strong> The dark class is levels 0–3: '
             '<span class="m">1+5+3+1 = 10</span> pixels, weight 0.5; mean '
             '<span class="m">(0·1 + 1·5 + 2·3 + 3·1)/10 = 1.4</span>. The bright class is levels 4–7: 10 pixels; mean '
             '<span class="m">(5·2 + 6·6 + 7·2)/10 = 6.0</span>.</li>'
             '<li><strong>Variance.</strong> <span class="m">σ<sub>b</sub><sup>2</sup> = 0.5 · 0.5 · (1.4 − 6.0)<sup>2</sup> '
             '= 0.25 · 21.16 = 5.29</span>.</li>'
             '<li><strong>Decision.</strong> The largest value occurs at <span class="m">t = 3</span> and '
             '<span class="m">t = 4</span>. Since level 4 has no pixels, the two thresholds give the same split. With '
             'threshold 3, levels 0–3 are background and 4–7 are foreground.</li></ol>'
             '<p>The threshold has landed in the valley between the two peaks. Otsu\'s method works less well on images '
             'whose histogram has a single peak, or in which one class is very small.</p>'),
            ('hata', '<p>Using a threshold found once for every image, or for every part of an image. In the example above, '
             'if a shadow darkens the image by two levels, the two bright pixels at level 5 drop to 3, and '
             '<span class="m">t = 3</span> puts them in the background. When the lighting is uneven, the threshold is '
             'computed region by region (locally), or the image first goes through illumination correction.</p>'),
            'After thresholding there are often stray noise pixels and small gaps in the letters. <em>Morphological '
            'operations</em> repair these: <em>erosion</em> strips a thin layer from the edges of the shapes, and '
            '<em>dilation</em> adds one. Labeling the connected components then lets us count and measure the objects. The course thus ends by assembling a preprocessing pipeline: filter out the noise, '
            'stretch the contrast, threshold, and clean up the shapes.',
        ]),
    ],
    ozet=[
        'An image is a matrix of numbers, and image processing turns one matrix into another. The methods are fixed in '
        'advance rather than learned from data.',
        'Point operations change each pixel based on its own value, while neighborhood operations also look at the '
        'surrounding pixels; the most common neighborhood operation is convolution with a kernel.',
        'On the same patch the averaging kernel blurs and the Sobel kernel finds edges; the kernel weights decide the '
        'result.',
        'Histogram equalization spreads the gray levels over the whole range using the cumulative distribution; it '
        'raises contrast but adds no information.',
        'Otsu\'s method finds, from the histogram, the threshold that maximizes the between-class variance; uneven '
        'lighting calls for a local threshold.',
    ],
    sorular=[
        ('Apply the sharpening kernel <span class="m">[0 −1 0; −1 5 −1; 0 −1 0]</span> to the center of a 3×3 patch whose '
         'center is 40 and whose four sides (top, bottom, left, right) and corners are all 10. What is the result?',
         'The corners have weight 0. Center: <span class="m">5·40 = 200</span>; four neighbors: '
         '<span class="m">−4·10 = −40</span>. Total <span class="m">160</span>. The center goes from 40 to 160: the '
         'difference has been amplified.'),
        ('A 16-pixel image has four levels (0–3) and the histogram <span class="m">4, 4, 0, 8</span>. Work out the '
         'histogram equalization table.',
         'CDF = 4, 8, 8, 16; minimum 4. <span class="m">T(v) = (CDF − 4)/12 · 3</span>: '
         '<span class="m">0; 1; 1; 3</span>. So 0→0, 1→1, 2→1, 3→3. Level 2 has no pixels, so where it is mapped makes '
         'no difference to the new histogram.'),
        ('An image has the histogram <span class="m">3, 1, 1, 0, 0, 1, 1, 3</span> for levels 0..7. Compare the '
         'thresholds <span class="m">t = 1</span> and <span class="m">t = 2</span> with the Otsu criterion.',
         '<span class="m">t = 1</span>: ω<sub>0</sub> = 0.4, μ<sub>0</sub> = 1/4 = 0.25, ω<sub>1</sub> = 0.6, '
         'μ<sub>1</sub> = 34/6 ≈ 5.67; <span class="m">σ<sub>b</sub><sup>2</sup> = 0.4·0.6·5.42<sup>2</sup> ≈ 7.04</span>. '
         '<span class="m">t = 2</span>: ω = 0.5 and 0.5, μ<sub>0</sub> = 3/5 = 0.6, μ<sub>1</sub> = 32/5 = 6.4; '
         '<span class="m">σ<sub>b</sub><sup>2</sup> = 0.25·5.8<sup>2</sup> = 8.41</span>. 2 is better (3 and 4 give the '
         'same split and the same value).'),
        ('In a 3×3 patch eight pixels are 10 and the center pixel is 255 (salt noise). Compute the center output of the '
         'mean and the median filter; which suits this noise?',
         'Mean: <span class="m">(8·10 + 255)/9 = 335/9 ≈ 37.2</span>; the noise is not removed but smeared into a '
         'blotch of about 37. Median: the median of the nine sorted values (the 5th) is <span class="m">10</span>, so the '
         'noise disappears completely. For isolated outlier pixels the median filter is the right choice.'),
        ('How many bytes does an 8-bit gray-level image of 1024×768 pixels take? And a 24-bit color image of the same '
         'size?',
         'Gray: <span class="m">1024·768 = 786,432</span> bytes (768 KiB). Color: 3 bytes per pixel, '
         '<span class="m">786,432·3 = 2,359,296</span> bytes (2.25 MiB, where 1 MiB = 1024 KiB).'),
        ('A scanned invoice is first cleaned of specks, its contrast is raised, it is converted to black and white, and '
         'then its letters are read to extract the total. Which steps belong to image processing and which to computer '
         'vision?',
         'Speck removal (median filter), contrast (histogram equalization) and conversion to black and white (Otsu) are '
         'image processing, since input and output are both images. Reading the letters and extracting the total means '
         'extracting meaning from the image, and that is computer vision.'),
    ],
    ileri=[
        'R. C. Gonzalez and R. E. Woods, <em>Digital Image Processing</em> (4th ed., 2018): the classic textbook for the '
        'course; covers every topic from point operations, filters and thresholding to compression.',
        'W. Burger and M. J. Burge, <em>Digital Image Processing: An Algorithmic Introduction</em> (3rd ed., 2022): gives '
        'every method as an algorithm with code; good for moving hand calculations like those in these notes onto the '
        'computer.',
        'A. K. Jain, <em>Fundamentals of Digital Image Processing</em> (1989): a theoretical framework from the side of '
        'linear systems and transforms.',
    ],
)
