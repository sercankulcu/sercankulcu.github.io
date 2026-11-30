# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 21 lecture notes: the question, history and core concepts of Remote '
             'Sensing; spectral signatures and NDVI, pixel classification and map accuracy, change detection; worked '
             'examples, overlaps and differences with neighboring courses.'),
    lead=('To learn how much a forest has shrunk this summer, nobody has to climb every hill; a satellite hundreds of '
          'kilometers up measures the same place every few days. But a satellite does not send a photograph. It sends a '
          'few numbers for every pixel: how much light came back at different wavelengths. Remote sensing is the course '
          'about turning those numbers into trustworthy information on vegetation, water, soil and buildings. These notes '
          'introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Spectral signature', 'Compute an index such as NDVI or NDWI from a pixel\'s band values and interpret the result.'),
        ('Correction', 'Show with an example why digital values must be converted to reflectance and why the atmosphere '
                       'must be corrected.'),
        ('Classification', 'Assign a pixel to a class with the minimum-distance (nearest mean) method.'),
        ('Map accuracy', 'Compute overall accuracy, producer\'s and user\'s accuracy and the kappa coefficient from a '
                         'confusion matrix.'),
        ('Place of the course', 'State what separates remote sensing from image processing, computer vision, time series '
                                'analysis and medical imaging.'),
    ],
    giris=[
        'In an ordinary photograph every pixel carries three numbers: red, green and blue. In a satellite image a pixel '
        'may carry thirteen, or a hundred bands, and many of them lie in the infrared or thermal range that the eye '
        'cannot see. Each band measures how much energy the surface reflects or emits at that wavelength. So the image '
        'is read not as a picture but as <em>a vector of measurements for every point on Earth</em>.',
        'The course asks two questions. The first is physical: why does the same surface behave differently in different '
        'bands, and how closely does the number the sensor records reflect the real surface? The second is about method: '
        'how do we get a map from these numbers (which pixel is forest, which is water), and how do we say how much to '
        'trust the map? The whole course follows one chain: measure, correct, compute, classify, validate.',
        ('h3', 'Four resolutions'),
        'Four kinds of resolution describe a sensor, and each is bought at the expense of the others. '
        '<strong>Spatial</strong> resolution is the side length of a pixel on the ground (10 m, 30 m). '
        '<strong>Spectral</strong> resolution is how many bands there are and how narrow they are. '
        '<strong>Temporal</strong> resolution is how often the satellite returns to the same place. '
        '<strong>Radiometric</strong> resolution is how many levels the measurement is recorded in (256 for 8 bits, 4096 '
        'for 12). Watching a wide area frequently calls for medium spatial resolution, picking out a single building for '
        'very high resolution; so there is no "best" sensor, only the sensor that fits the question.',
    ],
    cekirdek=[
        dict(baslik='Spectral signatures, reflectance and band indices', govde=[
            'Surfaces reflect light differently at different wavelengths. A healthy leaf absorbs red because of '
            'chlorophyll and reflects near-infrared strongly because of its internal structure. Water absorbs almost all '
            'near-infrared. Bare soil reflects moderately and similarly in both bands. The curve of reflectance against band '
            'is a surface\'s <em>spectral signature</em>. This difference lets us guess what lies under a pixel by looking '
            'at it.',
            ('tanim', 'NDVI and NDWI', '<p><strong>NDVI</strong> (normalized difference vegetation index) = '
             '<span class="m">(NIR − R) / (NIR + R)</span>, where NIR is near-infrared and R is red reflectance. '
             '<strong>NDWI</strong> (McFeeters form) = <span class="m">(G − NIR) / (G + NIR)</span>, where G is the green '
             'band. Both lie between −1 and +1; because they are ratios, they cancel part of the lighting differences.</p>'),
            'What the sensor stores is often a <em>digital number</em> (DN). Products first convert it to reflectance; many '
            'products store reflectance as an integer after scaling (for example multiplied by 10,000). The example below '
            'uses that scale. The reflectance values are illustrative; real surfaces vary.',
            ('ornek', 'NDVI and NDWI of three pixels', '<p>Let the corrected reflectances of three pixels be as below '
             '(the values are illustrative). With scale 10,000, a red-band DN of 500 means reflectance '
             '<span class="m">500/10,000 = 0.05</span>.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Pixel</th><th>Green</th><th>Red</th>'
             '<th>Near-infrared</th></tr></thead><tbody>'
             '<tr><td>Vegetation</td><td>0.08</td><td>0.05</td><td>0.50</td></tr>'
             '<tr><td>Water</td><td>0.08</td><td>0.04</td><td>0.02</td></tr>'
             '<tr><td>Bare soil</td><td>0.22</td><td>0.25</td><td>0.30</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Vegetation NDVI.</strong> <span class="m">(0.50 − 0.05)/(0.50 + 0.05) = 0.45/0.55 ≈ 0.82</span>: '
             'high, dense green cover.</li>'
             '<li><strong>Soil NDVI.</strong> <span class="m">(0.30 − 0.25)/(0.30 + 0.25) = 0.05/0.55 ≈ 0.09</span>: '
             'near 0, a surface without plants.</li>'
             '<li><strong>Water NDVI.</strong> <span class="m">(0.02 − 0.04)/(0.02 + 0.04) = −0.02/0.06 ≈ −0.33</span>: '
             'negative.</li>'
             '<li><strong>Water NDWI.</strong> <span class="m">(0.08 − 0.02)/(0.08 + 0.02) = 0.06/0.10 = 0.60</span>: '
             'positive and high; the vegetation pixel\'s NDWI is <span class="m">(0.08 − 0.50)/0.58 ≈ −0.72</span>, '
             'negative.</li></ol>'
             '<p>Two numbers were enough to tell the three surfaces apart: high NDVI means vegetation, NDVI near 0 means '
             'soil, high NDWI means water.</p>'),
            ('h3', 'Why correct for the atmosphere?'),
            'Before light reaches the sensor it is scattered and absorbed in the atmosphere. Scattered light adds a '
            '<em>haze contribution</em> that does not come from the surface and lifts the band. The contribution is larger '
            'at short wavelengths, but for simplicity let us assume the same 0.05 is added to both bands.',
            ('hata', '<p>Computing an index on uncorrected images and comparing dates. If 0.05 of haze is added to both '
             'bands of the vegetation pixel above, red becomes 0.10, near-infrared 0.55, and '
             '<span class="m">NDVI = 0.45/0.65 ≈ 0.69</span>; the true value was 0.82. The surface did not change at all, '
             'yet the index fell by 0.13. If two dates have different amounts of haze, this is read as a false "loss of '
             'vegetation". Atmospheric correction is therefore not a refinement but a precondition for comparison.</p>'),
        ]),
        dict(baslik='Classifying pixels and measuring map accuracy', govde=[
            'Turning a measurement vector into a class is the classification problem of machine learning, set up in '
            'the same pattern: <em>training pixels</em> are collected from the field or from known areas, the band means '
            'of each class are computed, and the remaining pixels are labeled according to these means. The simplest '
            'method is the <strong>minimum-distance</strong> (nearest mean) classifier: the pixel\'s measurement vector is '
            'compared with every class mean by Euclidean distance and the nearest class is chosen.',
            ('ornek', 'Labeling a pixel by the nearest mean', '<p>We use two bands: (red, near-infrared). The class means '
             'from training areas are (the values are illustrative): water <span class="m">(0.04, 0.02)</span>, '
             'vegetation <span class="m">(0.05, 0.50)</span>, soil <span class="m">(0.25, 0.30)</span>. The pixel to label '
             'is <span class="m">P = (0.10, 0.40)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Distance to water.</strong> <span class="m">√(0.06² + 0.38²) = √0.148 ≈ 0.385</span>.</li>'
             '<li><strong>Distance to vegetation.</strong> <span class="m">√(0.05² + 0.10²) = √0.0125 ≈ 0.112</span>.</li>'
             '<li><strong>Distance to soil.</strong> <span class="m">√(0.15² + 0.10²) = √0.0325 ≈ 0.180</span>.</li>'
             '<li><strong>Decision.</strong> The smallest distance belongs to vegetation: P is labeled "vegetation".</li></ol>'
             '<p>For another pixel <span class="m">Q = (0.18, 0.33)</span> the distances are water 0.340, vegetation 0.214, '
             'soil 0.076, so Q is soil. The method assumes that the classes form separate clusters in measurement space. '
             'When classes overlap, methods that also account for the spread of each class, such as maximum likelihood, '
             'or random forests and deep learning are used.</p>'),
            'When the map is finished the real question begins: how accurate is it? The answer comes from '
            '<em>reference points</em> collected independently of the map and summarized in a confusion matrix. In remote '
            'sensing practice, rows are the class on the map and columns the true class confirmed in the field.',
            ('tanim', 'Map accuracy measures', '<p><strong>Overall accuracy</strong> = sum of the diagonal / number of '
             'samples. <strong>Producer\'s accuracy</strong> (for one class) = diagonal / column total: of the places that '
             'really are that class, how many did the map find? (the counterpart of recall). <strong>User\'s accuracy</strong> '
             '= diagonal / row total: of the places the map shows as that class, how many really are? (the counterpart of '
             'precision). <strong>Kappa</strong> κ = (O − E) / (1 − E), where O is overall accuracy and E the agreement '
             'expected by chance: the sum of products of row and column totals divided by <span class="m">N²</span>.</p>'),
            ('ornek', 'Report card of a three-class map', '<p>100 reference points (rows: map, columns: truth; the values '
             'are illustrative):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Map \\ Truth</th><th>Forest</th>'
             '<th>Field</th><th>Water</th><th>Row total</th></tr></thead><tbody>'
             '<tr><td><strong>Forest</strong></td><td>40</td><td>6</td><td>0</td><td>46</td></tr>'
             '<tr><td><strong>Field</strong></td><td>8</td><td>30</td><td>2</td><td>40</td></tr>'
             '<tr><td><strong>Water</strong></td><td>2</td><td>0</td><td>12</td><td>14</td></tr>'
             '<tr><td><strong>Column total</strong></td><td>50</td><td>36</td><td>14</td><td>100</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Overall accuracy.</strong> <span class="m">(40 + 30 + 12)/100 = 0.82</span>.</li>'
             '<li><strong>Forest.</strong> Producer\'s <span class="m">40/50 = 0.80</span>; user\'s '
             '<span class="m">40/46 ≈ 0.87</span>.</li>'
             '<li><strong>Field.</strong> Producer\'s <span class="m">30/36 ≈ 0.83</span>; user\'s '
             '<span class="m">30/40 = 0.75</span>.</li>'
             '<li><strong>Chance agreement.</strong> <span class="m">E = (46·50 + 40·36 + 14·14)/100² = '
             '3936/10,000 = 0.3936</span>.</li>'
             '<li><strong>Kappa.</strong> <span class="m">κ = (0.82 − 0.3936)/(1 − 0.3936) ≈ 0.70</span>.</li></ol>'
             '<p>Overall accuracy is 82% while kappa is 0.70: kappa takes into account that some correct labels could be hit '
             'by chance. Field has the lowest user\'s accuracy: a quarter of the places shown as field on the map belong to '
             'another class.</p>'),
            ('hata', '<p>Measuring accuracy on the pixels used to train the classifier. Training areas have already been '
             'fitted by the map, and neighboring pixels are very similar, so the result is optimistic. Reference points '
             'must be independent of the training areas, sufficient in number for each class, and preferably confirmed in '
             'the field or with a more detailed source.</p>'),
        ]),
        dict(baslik='Change detection', govde=[
            'Comparing images of the same place from two dates is the most powerful use of remote sensing: a burning '
            'forest, an overflowing river, a growing city. The simple way is to compute an index on each date and put a '
            'threshold on the difference. For forest fires a common index is <strong>NBR</strong> (normalized burn ratio), '
            'the normalized difference of near-infrared and shortwave infrared. Healthy vegetation reflects near-infrared '
            'strongly and shortwave infrared weakly; on a burned area this reverses.',
            ('tanim', 'NBR and dNBR', '<p><span class="m">NBR = (NIR − SWIR) / (NIR + SWIR)</span>, where SWIR is shortwave '
             'infrared reflectance. Fire severity is measured by '
             '<span class="m">dNBR = NBR<sub>before</sub> − NBR<sub>after</sub></span>. The larger the difference, the more '
             'severe the change.</p>'),
            ('ornek', 'Measuring a burned area in hectares', '<p>Let a pixel have NIR = 0.40 and SWIR = 0.10 before the '
             'fire, and NIR = 0.20 and SWIR = 0.25 after it (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Before.</strong> <span class="m">NBR = (0.40 − 0.10)/(0.40 + 0.10) = 0.30/0.50 = 0.60</span>.</li>'
             '<li><strong>After.</strong> <span class="m">NBR = (0.20 − 0.25)/(0.20 + 0.25) = −0.05/0.45 ≈ −0.11</span>.</li>'
             '<li><strong>Difference.</strong> <span class="m">dNBR = 0.60 − (−0.11) ≈ 0.71</span>.</li></ol>'
             '<p>Now take the dNBR values of a 4 × 4 pixel patch and a threshold of 0.5:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>0.05</td><td>0.10</td><td><strong>0.72</strong></td><td><strong>0.80</strong></td></tr>'
             '<tr><td>0.08</td><td><strong>0.65</strong></td><td><strong>0.75</strong></td><td><strong>0.70</strong></td></tr>'
             '<tr><td>0.02</td><td>0.12</td><td><strong>0.68</strong></td><td>0.15</td></tr>'
             '<tr><td>0.04</td><td>0.06</td><td>0.09</td><td>0.10</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Pixels above the threshold.</strong> The 6 pixels in bold exceed 0.5.</li>'
             '<li><strong>Pixel area.</strong> The shortwave infrared bands have 20 m resolution; one pixel is '
             '<span class="m">20 × 20 = 400 m²</span>, that is 0.04 ha.</li>'
             '<li><strong>Burned area.</strong> <span class="m">6 × 0.04 = 0.24 ha</span>.</li>'
             '<li><strong>Mean severity.</strong> <span class="m">(0.72 + 0.80 + 0.65 + 0.75 + 0.70 + 0.68)/6 = '
             '4.30/6 ≈ 0.72</span>.</li></ol>'
             '<p>In a real fire the same computation runs over hundreds of thousands of pixels; the logic does not change. '
             'The threshold is chosen for the region and vegetation type and validated in the field.</p>'),
            ('hata', '<p>Taking every large difference for real change. If a wheat field has an NDVI of 0.75 in May and 0.20 '
             'in July after harvest, the difference is 0.55 (the values are illustrative) and may exceed a fire threshold, '
             'yet the field has simply gone through its normal seasonal cycle. Clouds and shadows produce false change in '
             'the same way. So dates are chosen from the same season, clouds and shadows are masked, and the result is '
             'checked in the field or with a higher-resolution image where possible.</p>'),
            'Instead of a single difference, a yearly series of an index can also be built; this is where time series '
            'analysis comes in. In cloudy regions, using radar (SAR) instead of optical images is one solution, because '
            'radar does not depend on clouds or daylight.',
        ]),
    ],
    ozet=[
        'A satellite image is multiband measurement data; because surfaces reflect differently in each band, every '
        'surface has a spectral signature.',
        'Indices such as NDVI and NDWI are the normalized difference of two bands; a few numbers separate vegetation '
        'from water.',
        'Comparing indices across dates without atmospheric correction can show change when the surface has not '
        'changed.',
        'A classifier such as nearest mean assigns a pixel to the nearest class in measurement space; the map is '
        'evaluated with independent reference points by overall, producer\'s and user\'s accuracy and kappa.',
        'Change detection thresholds the index difference between two dates; season, clouds and shadows create false '
        'change, so results are checked in the field.',
    ],
    sorular=[
        ('A pixel has red reflectance 0.08 and near-infrared 0.40. What is its NDVI, and what can be said about the '
         'pixel?',
         '<span class="m">NDVI = (0.40 − 0.08)/(0.40 + 0.08) = 0.32/0.48 ≈ 0.67</span>. A high value: most likely healthy '
         'vegetation.'),
        ('A pixel has green reflectance 0.06 and near-infrared 0.30. What is its NDWI, and can the pixel be water?',
         '<span class="m">NDWI = (0.06 − 0.30)/(0.06 + 0.30) = −0.24/0.36 ≈ −0.67</span>. Negative: not water; vegetation '
         'or soil is likely (in a water pixel green is larger than near-infrared).'),
        ('The class means (red, near-infrared) from training areas are water (0.04, 0.02), vegetation (0.05, 0.50), soil '
         '(0.25, 0.30). With the minimum-distance method, which class does the pixel <span class="m">(0.20, 0.35)</span> '
         'get?',
         'Distances: water <span class="m">√(0.16² + 0.33²) ≈ 0.367</span>; vegetation <span class="m">√(0.15² + 0.15²) ≈ '
         '0.212</span>; soil <span class="m">√(0.05² + 0.05²) ≈ 0.071</span>. The smallest distance belongs to soil: the '
         'pixel is soil.'),
        ('A two-class map has this confusion matrix (rows: map, columns: truth): for places mapped as A, '
         '(true A, true B) = (45, 5); for places mapped as B, (10, 40). Compute overall accuracy and kappa.',
         'Overall accuracy <span class="m">(45 + 40)/100 = 0.85</span>. Row totals are 50 and 50, column totals 55 and 45: '
         '<span class="m">E = (50·55 + 50·45)/100² = 0.50</span>. <span class="m">κ = (0.85 − 0.50)/(1 − 0.50) = 0.70</span>. '
         '(Also, user\'s accuracy for A is 45/50 = 0.90 and producer\'s accuracy is 45/55 ≈ 0.82.)'),
        ('A burned area appears as 2500 pixels in an image with 20 m resolution. How many hectares is it? How many 10 m '
         'pixels cover 1 km²?',
         'One pixel is <span class="m">400 m²</span>; <span class="m">2500 × 400 = 1,000,000 m²</span> = 100 ha (1 km²). '
         'Since 1 km² = 1000 m × 1000 m, 10 m pixels cover it with <span class="m">(1000/10)² = 10,000</span> pixels.'),
        ('A tropical basin is cloudy for much of the year and deforestation is to be monitored monthly. Is an optical '
         'satellite enough, and what else could be used?',
         'An optical sensor cannot see under clouds, so the monthly series fills with gaps. Radar (SAR) gets past clouds and '
         'night and can be combined with optical data. The optical images still have to be cloud-masked and composited.'),
    ],
    ileri=[
        'T. M. Lillesand, R. W. Kiefer and J. W. Chipman, <em>Remote Sensing and Image Interpretation</em> (7th ed., '
        '2015): covers sensors, spectral behavior and image interpretation at textbook level.',
        'J. R. Jensen, <em>Remote Sensing of the Environment: An Earth Resource Perspective</em> (2nd ed., 2007): treats '
        'corrections, classification and accuracy assessment in detail.',
        'J. A. Richards, <em>Remote Sensing Digital Image Analysis</em> (5th ed., 2013): presents the numerical methods of '
        'classification and image analysis mathematically.',
    ],
)
