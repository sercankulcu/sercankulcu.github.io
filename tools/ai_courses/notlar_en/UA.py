# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 21 lecture notes, Remote Sensing: spectral signatures and NDVI, pixel classification and map accuracy, change detection, with worked examples.',
    lead=('Finding out how much a forest shrank this summer does not require anyone to climb every hill: a satellite '
          'hundreds of kilometers overhead measures the same spot every few days. What it sends back, though, is not a '
          'photograph but a handful of numbers for each pixel, recording how much light returned at different '
          'wavelengths. Remote sensing is the course about turning those numbers into reliable information on '
          'vegetation, water, soil and buildings. These notes introduce the course and work through its three core ideas '
          'with small examples you can compute by hand.'),
    ciktilar=[
        ('Spectral signature', 'Compute an index such as NDVI or NDWI from a pixel\'s band values and interpret the '
                               'result.'),
        ('Correction', 'Use an example to show why digital values have to be converted to reflectance and why '
                       'atmospheric effects have to be corrected.'),
        ('Classification', 'Assign a pixel to a class with the minimum-distance (nearest mean) method.'),
        ('Map accuracy', 'Compute overall accuracy, producer\'s and user\'s accuracy, and the kappa coefficient from a '
                         'confusion matrix.'),
        ('Where the course fits', 'Explain how remote sensing differs from image processing, computer vision, time '
                                  'series analysis and medical imaging.'),
    ],
    giris=[
        'In an ordinary photograph each pixel holds three numbers: red, green and blue. In a satellite image a pixel may '
        'hold thirteen bands (narrow ranges of wavelength), or even a hundred, and many of them fall in the infrared or thermal range that the eye '
        'cannot see. Each band records how much energy the surface reflects or emits at that wavelength. The image is '
        'therefore read not as a picture but as <em>a vector of measurements for every point on Earth</em>.',
        'The course asks two questions. The first is physical: why does the same surface behave differently from one '
        'band to the next, and how faithfully does the number recorded by the sensor reflect the real surface? The '
        'second is about method: how do we turn these numbers into a map showing which pixels are forest and which are '
        'water, and how do we say how far the map can be trusted? The whole course follows a single chain: measure, '
        'correct, compute, classify, validate.',
        ('h3', 'Four resolutions'),
        'A sensor is described by four kinds of resolution, and improving one always comes at the cost of the others. '
        '<strong>Spatial</strong> resolution is the length of a pixel\'s side on the ground (10 m, 30 m). '
        '<strong>Spectral</strong> resolution is the number of bands and how narrow they are. '
        '<strong>Temporal</strong> resolution is how often the satellite revisits the same place. '
        '<strong>Radiometric</strong> resolution is the number of levels in which a measurement is recorded (256 for 8 '
        'bits, 4096 for 12). Monitoring a large area frequently calls for medium spatial resolution, while picking out a '
        'single building needs very high resolution. There is no "best" sensor, only the one that suits the question.',
    ],
    cekirdek=[
        dict(baslik='Spectral signatures, reflectance and band indices', govde=[
            'Surfaces reflect light differently at different wavelengths. <em>Reflectance</em> is the fraction of incoming '
            'light that a surface sends back: 0 means none, 1 means all of it. A healthy leaf absorbs red light because of its '
            'chlorophyll and strongly reflects near-infrared because of its internal structure. Water absorbs almost all '
            'near-infrared, and bare soil reflects a moderate, similar amount in both bands. Plotting reflectance against '
            'band gives a surface\'s <em>spectral signature</em>, and these differences let us infer what lies beneath a '
            'pixel just by looking at its values.',
            ('tanim', 'NDVI and NDWI', '<p><strong>NDVI</strong> (normalized difference vegetation index) = '
             '<span class="m">(NIR − R) / (NIR + R)</span>, where NIR is the near-infrared and R the red reflectance. '
             '<strong>NDWI</strong> (McFeeters form) = <span class="m">(G − NIR) / (G + NIR)</span>, where G is the green '
             'band. Both range from −1 to +1, and because they are ratios they cancel out part of the variation in '
             'lighting.</p>'),
            'What the sensor stores is usually a <em>digital number</em> (DN), which products first convert to '
            'reflectance. Many products then store reflectance as a scaled integer (for example multiplied by 10,000), '
            'and the example below uses that scale. The reflectance values are illustrative; real surfaces vary.',
            ('ornek', 'NDVI and NDWI of three pixels', '<p>Suppose three pixels have the corrected reflectances shown below '
             '(the values are illustrative). On a scale of 10,000, a red-band DN of 500 corresponds to a reflectance of '
             '<span class="m">500/10,000 = 0.05</span>.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Pixel</th><th>Green</th><th>Red</th>'
             '<th>Near-infrared</th></tr></thead><tbody>'
             '<tr><td>Vegetation</td><td>0.08</td><td>0.05</td><td>0.50</td></tr>'
             '<tr><td>Water</td><td>0.08</td><td>0.04</td><td>0.02</td></tr>'
             '<tr><td>Bare soil</td><td>0.22</td><td>0.25</td><td>0.30</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Vegetation NDVI.</strong> <span class="m">(0.50 − 0.05)/(0.50 + 0.05) = 0.45/0.55 ≈ 0.82</span>, '
             'a high value indicating dense green cover.</li>'
             '<li><strong>Soil NDVI.</strong> <span class="m">(0.30 − 0.25)/(0.30 + 0.25) = 0.05/0.55 ≈ 0.09</span>, '
             'close to 0, as expected for a surface without plants.</li>'
             '<li><strong>Water NDVI.</strong> <span class="m">(0.02 − 0.04)/(0.02 + 0.04) = −0.02/0.06 ≈ −0.33</span>, '
             'which is negative.</li>'
             '<li><strong>Water NDWI.</strong> <span class="m">(0.08 − 0.02)/(0.08 + 0.02) = 0.06/0.10 = 0.60</span>, '
             'positive and high. By contrast, the vegetation pixel has an NDWI of '
             '<span class="m">(0.08 − 0.50)/0.58 ≈ −0.72</span>, which is negative.</li></ol>'
             '<p>Two numbers were enough to tell the three surfaces apart: a high NDVI means vegetation, an NDVI near 0 '
             'means soil, and a high NDWI means water.</p>'),
            ('h3', 'Why correct for the atmosphere?'),
            'On its way to the sensor, light is scattered and absorbed by the atmosphere. The scattered light adds a '
            '<em>haze contribution</em> that does not come from the surface and raises the value in each band. The '
            'effect is stronger at short wavelengths, but to keep things simple we will assume the same 0.05 is added to '
            'both bands.',
            ('hata', '<p>Computing an index on uncorrected images and comparing dates. If 0.05 of haze is added to both '
             'bands of the vegetation pixel above, red becomes 0.10 and near-infrared 0.55, so '
             '<span class="m">NDVI = 0.45/0.65 ≈ 0.69</span> instead of the true 0.82. The surface has not changed at all, '
             'yet the index has dropped by 0.13. If two dates have different amounts of haze, the drop will be read as a '
             'false "loss of vegetation". Atmospheric correction therefore has to come before any '
             'comparison.</p>'),
        ]),
        dict(baslik='Classifying pixels and measuring map accuracy', govde=[
            'Turning a measurement vector into a class is a classification problem in the machine learning sense, and it '
            'is set up the same way. <em>Training pixels</em> are collected in the field or from areas whose cover is '
            'known, the band means of each class are computed, and the remaining pixels are labeled using these means. '
            'The simplest approach is the <strong>minimum-distance</strong> (nearest mean) classifier, which measures the '
            'Euclidean distance from the pixel\'s measurement vector to each class mean (the square root of the sum of the '
            'squared band differences) and picks the nearest class.',
            ('ornek', 'Labeling a pixel by the nearest mean', '<p>We use two bands, (red, near-infrared). The class means '
             'obtained from training areas are (the values are illustrative) water <span class="m">(0.04, 0.02)</span>, '
             'vegetation <span class="m">(0.05, 0.50)</span> and soil <span class="m">(0.25, 0.30)</span>. The pixel to '
             'be labeled is <span class="m">P = (0.10, 0.40)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Distance to water.</strong> <span class="m">√(0.06² + 0.38²) = √0.148 ≈ 0.385</span>.</li>'
             '<li><strong>Distance to vegetation.</strong> <span class="m">√(0.05² + 0.10²) = √0.0125 ≈ 0.112</span>.</li>'
             '<li><strong>Distance to soil.</strong> <span class="m">√(0.15² + 0.10²) = √0.0325 ≈ 0.180</span>.</li>'
             '<li><strong>Decision.</strong> Vegetation is the closest, so P is labeled "vegetation".</li></ol>'
             '<p>For another pixel, <span class="m">Q = (0.18, 0.33)</span>, the distances are 0.340 to water, 0.214 to '
             'vegetation and 0.076 to soil, so Q is soil. The method assumes that the classes form well-separated '
             'clusters in measurement space. When they overlap, other methods are used: maximum likelihood, which also '
             'takes the spread of each class into account, or random forests (Chapter 3) and deep learning (Chapter 5).</p>'),
            'Once the map is finished, the real question begins: how accurate is it? The answer comes from '
            '<em>reference points</em> collected independently of the map and summarized in a confusion matrix. By '
            'convention in remote sensing, the rows give the class on the map and the columns the true class confirmed in '
            'the field.',
            ('tanim', 'Map accuracy measures', '<p><strong>Overall accuracy</strong> = sum of the diagonal / number of '
             'samples. <strong>Producer\'s accuracy</strong> (for a single class) = diagonal / column total: of the places '
             'that really belong to the class, how many did the map find? (the counterpart of recall). '
             '<strong>User\'s accuracy</strong> = diagonal / row total: of the places the map assigns to the class, how '
             'many really belong to it? (the counterpart of precision). <strong>Kappa</strong> κ = (O − E) / (1 − E), '
             'where O is the overall accuracy and E the agreement expected by chance, computed as the sum of the products '
             'of row and column totals divided by <span class="m">N²</span>.</p>'),
            ('ornek', 'Report card of a three-class map', '<p>The map is checked against 100 reference points (rows: map, '
             'columns: truth; the values are illustrative):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Map \\ Truth</th><th>Forest</th>'
             '<th>Field</th><th>Water</th><th>Row total</th></tr></thead><tbody>'
             '<tr><td><strong>Forest</strong></td><td>40</td><td>6</td><td>0</td><td>46</td></tr>'
             '<tr><td><strong>Field</strong></td><td>8</td><td>30</td><td>2</td><td>40</td></tr>'
             '<tr><td><strong>Water</strong></td><td>2</td><td>0</td><td>12</td><td>14</td></tr>'
             '<tr><td><strong>Column total</strong></td><td>50</td><td>36</td><td>14</td><td>100</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Overall accuracy.</strong> <span class="m">(40 + 30 + 12)/100 = 0.82</span>.</li>'
             '<li><strong>Forest.</strong> Producer\'s accuracy is <span class="m">40/50 = 0.80</span> and user\'s '
             'accuracy <span class="m">40/46 ≈ 0.87</span>.</li>'
             '<li><strong>Field.</strong> Producer\'s accuracy is <span class="m">30/36 ≈ 0.83</span> and user\'s '
             'accuracy <span class="m">30/40 = 0.75</span>.</li>'
             '<li><strong>Chance agreement.</strong> <span class="m">E = (46·50 + 40·36 + 14·14)/100² = '
             '3936/10,000 = 0.3936</span>.</li>'
             '<li><strong>Kappa.</strong> <span class="m">κ = (0.82 − 0.3936)/(1 − 0.3936) ≈ 0.70</span>.</li></ol>'
             '<p>The overall accuracy is 82%, but kappa is only 0.70, because kappa allows for the fact that some labels '
             'would be right by chance alone. Field has the lowest user\'s accuracy: a quarter of the places the map shows '
             'as field actually belong to another class.</p>'),
            ('hata', '<p>Measuring accuracy on the same pixels that were used to train the classifier. The map has already '
             'been fitted to the training areas, and neighboring pixels are very similar to each other, so the result is '
             'too optimistic. Reference points must be independent of the training areas, numerous enough for every class, '
             'and ideally confirmed in the field or against a more detailed source.</p>'),
        ]),
        dict(baslik='Change detection', govde=[
            'Comparing images of the same place taken on two dates is the most powerful use of remote sensing: think of a '
            'forest on fire, a river breaking its banks or a city spreading outward. The simplest approach is to compute '
            'an index for each date and apply a threshold to the difference. For forest fires a common choice is the '
            '<strong>NBR</strong> (normalized burn ratio), the normalized difference between near-infrared and shortwave '
            'infrared. Healthy vegetation reflects near-infrared strongly and shortwave infrared weakly, and on burned '
            'ground the pattern is reversed.',
            ('tanim', 'NBR and dNBR', '<p><span class="m">NBR = (NIR − SWIR) / (NIR + SWIR)</span>, where SWIR is the '
             'shortwave infrared reflectance. Fire severity is measured by '
             '<span class="m">dNBR = NBR<sub>before</sub> − NBR<sub>after</sub></span>: the larger the difference, the '
             'more severe the change.</p>'),
            ('ornek', 'Measuring a burned area in hectares', '<p>Suppose a pixel has NIR = 0.40 and SWIR = 0.10 before '
             'the fire, and NIR = 0.20 and SWIR = 0.25 after it (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Before.</strong> <span class="m">NBR = (0.40 − 0.10)/(0.40 + 0.10) = 0.30/0.50 = 0.60</span>.</li>'
             '<li><strong>After.</strong> <span class="m">NBR = (0.20 − 0.25)/(0.20 + 0.25) = −0.05/0.45 ≈ −0.11</span>.</li>'
             '<li><strong>Difference.</strong> <span class="m">dNBR = 0.60 − (−0.11) ≈ 0.71</span>.</li></ol>'
             '<p>Now take the dNBR values for a 4 × 4 patch of pixels and a threshold of 0.5:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>0.05</td><td>0.10</td><td><strong>0.72</strong></td><td><strong>0.80</strong></td></tr>'
             '<tr><td>0.08</td><td><strong>0.65</strong></td><td><strong>0.75</strong></td><td><strong>0.70</strong></td></tr>'
             '<tr><td>0.02</td><td>0.12</td><td><strong>0.68</strong></td><td>0.15</td></tr>'
             '<tr><td>0.04</td><td>0.06</td><td>0.09</td><td>0.10</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Pixels above the threshold.</strong> The 6 pixels shown in bold exceed 0.5.</li>'
             '<li><strong>Pixel area.</strong> The main shortwave infrared bands of Sentinel-2 have a resolution of 20 m, so one pixel covers '
             '<span class="m">20 × 20 = 400 m²</span>, or 0.04 ha.</li>'
             '<li><strong>Burned area.</strong> <span class="m">6 × 0.04 = 0.24 ha</span>.</li>'
             '<li><strong>Mean severity.</strong> <span class="m">(0.72 + 0.80 + 0.65 + 0.75 + 0.70 + 0.68)/6 = '
             '4.30/6 ≈ 0.72</span>.</li></ol>'
             '<p>For a real fire the same calculation runs over hundreds of thousands of pixels, but the logic is the '
             'same. The threshold is chosen to suit the region and the vegetation type, and it is validated in the '
             'field.</p>'),
            ('hata', '<p>Treating every large difference as real change. Suppose a wheat field has an NDVI of 0.75 in May '
             'and 0.20 in July after the harvest. The difference of 0.55 (the values are illustrative) exceeds a change '
             'threshold of 0.5, yet the field has simply gone through its normal seasonal cycle. Clouds and shadows create '
             'false change in the same way. That is why the dates are chosen from the same season, cloudy and shaded pixels are '
             'left out of the calculation (masked), and where possible the result is checked in the field or against a higher-resolution image.</p>'),
            'Instead of a single difference, one can also build a yearly series of an index, which is where time series '
            'analysis comes in. In cloudy regions, one solution is to use radar (SAR, synthetic aperture radar) instead of optical images, since '
            'radar sends its own signal and works at night and through clouds.',
        ]),
    ],
    ozet=[
        'A satellite image is multiband measurement data. Because surfaces reflect differently in each band, every '
        'surface has its own spectral signature.',
        'Indices such as NDVI and NDWI are normalized differences of two bands, and just a few numbers are enough to '
        'separate vegetation from water.',
        'Comparing indices across dates without atmospheric correction can suggest change where the surface has not '
        'changed at all.',
        'A classifier such as nearest mean assigns each pixel to the closest class in measurement space. The map is '
        'evaluated against independent reference points using overall, producer\'s and user\'s accuracy and kappa.',
        'Change detection applies a threshold to the difference in an index between two dates. Seasons, clouds and '
        'shadows create false change, so results are checked in the field.',
    ],
    sorular=[
        ('A pixel has a red reflectance of 0.08 and a near-infrared reflectance of 0.40. What is its NDVI, and what can '
         'you say about the pixel?',
         '<span class="m">NDVI = (0.40 − 0.08)/(0.40 + 0.08) = 0.32/0.48 ≈ 0.67</span>. This is a high value, so the '
         'pixel is most likely healthy vegetation.'),
        ('A pixel has a green reflectance of 0.06 and a near-infrared reflectance of 0.30. What is its NDWI, and could '
         'the pixel be water?',
         '<span class="m">NDWI = (0.06 − 0.30)/(0.06 + 0.30) = −0.24/0.36 ≈ −0.67</span>. The value is negative, so the '
         'pixel is not water; vegetation or soil is more likely (in a water pixel, green exceeds near-infrared).'),
        ('The class means (red, near-infrared) from training areas are water (0.04, 0.02), vegetation (0.05, 0.50) and '
         'soil (0.25, 0.30). Which class does the minimum-distance method assign to the pixel '
         '<span class="m">(0.20, 0.35)</span>?',
         'The distances are <span class="m">√(0.16² + 0.33²) ≈ 0.367</span> to water, <span class="m">√(0.15² + 0.15²) ≈ '
         '0.212</span> to vegetation and <span class="m">√(0.05² + 0.05²) ≈ 0.071</span> to soil. Soil is the closest, so '
         'the pixel is labeled soil.'),
        ('A two-class map has the following confusion matrix (rows: map, columns: truth). For places mapped as A, '
         '(true A, true B) = (45, 5); for places mapped as B, (10, 40). Compute the overall accuracy and kappa.',
         'The overall accuracy is <span class="m">(45 + 40)/100 = 0.85</span>. The row totals are 50 and 50 and the '
         'column totals 55 and 45, so <span class="m">E = (50·55 + 50·45)/100² = 0.50</span> and '
         '<span class="m">κ = (0.85 − 0.50)/(1 − 0.50) = 0.70</span>. '
         '(In addition, the user\'s accuracy for A is 45/50 = 0.90 and its producer\'s accuracy 45/55 ≈ 0.82.)'),
        ('A burned area covers 2500 pixels in an image with 20 m resolution. How many hectares is that? How many 10 m '
         'pixels does it take to cover 1 km²?',
         'One pixel is <span class="m">400 m²</span>, so <span class="m">2500 × 400 = 1,000,000 m²</span> = 100 ha (1 km²). '
         'Since 1 km² = 1000 m × 1000 m, it takes <span class="m">(1000/10)² = 10,000</span> pixels of 10 m to cover it.'),
        ('A tropical river basin is under cloud for much of the year, and deforestation there needs to be monitored every '
         'month. Is an optical satellite enough, and what else could be used?',
         'An optical sensor cannot see through clouds, so the monthly series would be full of gaps. Radar (SAR) works '
         'through clouds and at night, and it can be combined with optical data. In the optical images, cloudy pixels are '
         'masked and the clear pixels of nearby dates are merged into a single image (a composite).'),
    ],
    ileri=[
        'T. M. Lillesand, R. W. Kiefer and J. W. Chipman, <em>Remote Sensing and Image Interpretation</em> (7th ed., '
        '2015): a textbook-level treatment of sensors, spectral behavior and image interpretation.',
        'J. R. Jensen, <em>Remote Sensing of the Environment: An Earth Resource Perspective</em> (2nd ed., 2007): '
        'covers sensing systems and applications to vegetation, water, soils and cities in detail.',
        'J. A. Richards, <em>Remote Sensing Digital Image Analysis</em> (5th ed., 2013): gives a mathematical '
        'presentation of the numerical methods used in classification and image analysis.',
    ],
)
