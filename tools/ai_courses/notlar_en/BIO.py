# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 24 lecture notes: the question and core concepts of Biometric '
             'Systems; verification, thresholds and error rates, template matching, scale in identification and score '
             'fusion; worked examples, overlaps and differences with neighboring courses.'),
    lead=('When we unlock a phone with our face, the device decides in a moment: "this is the owner" or "this is not the '
          'owner". Sometimes it fails to recognize the owner and we try again; very rarely it may take a stranger for the '
          'owner. The two errors are two faces of the same threshold, and one goes down as the other goes up. The '
          'Biometric Systems course studies how this decision is built, how it is measured and how it can be fooled. '
          'These notes introduce the course and work through its three core ideas with small examples you can compute '
          'by hand.'),
    ciktilar=[
        ('Verification and identification', 'Classify an application as 1:1 verification or 1:N identification and '
                                            'order the enrollment, matching and decision steps.'),
        ('Error rates', 'Compute FAR and FRR for a threshold from lists of scores, see how the two errors move when the '
                        'threshold moves, and locate the EER.'),
        ('Template matching', 'Compute by hand the cosine similarity of two feature vectors and the masked Hamming '
                              'distance of two binary codes.'),
        ('Scale and fusion', 'Compute how the chance of a false match grows with gallery size; normalize and combine '
                             'the scores of two modalities.'),
        ('Place of the course', 'Tell what separates biometrics from pattern recognition, computer vision, cybersecurity '
                                'and speech and audio processing.'),
    ],
    giris=[
        'In most classification problems the classes are known in advance: an image is a cat or a dog. In biometrics the '
        '"class" is a person; there may be millions of people the system has never seen, and new ones keep arriving. '
        'So the system does not train a separate classifier for each person. Instead it extracts a <em>template</em> from '
        'the person\'s sample, stores it, and later <em>compares</em> a new sample with the template. The main output is '
        'not a class name but a similarity score; the decision comes from applying a threshold to it.',
        'This structure separates two different questions. In <em>verification</em> (1:1) the person claims an identity '
        'and the system compares against a single template: a phone lock, a banking app. In <em>identification</em> (1:N) '
        'the person claims nothing and the system looks at every template in the gallery: searching a database for a '
        'fingerprint found at a crime scene. Both can use the same matcher, but their error behavior is very different; '
        'we will see this with numbers in the third core section.',
        ('h3', 'Security and privacy are part of the decision'),
        'Compare a biometric trait with a password. A leaked password is replaced; a fingerprint or a face cannot be. A '
        'password asks for an exact match; a biometric sample changes a little with every measurement, so matching is '
        'always the question "similar enough?" and errors are unavoidable. And an attacker can present a fake sample, '
        'such as a photograph. These three differences explain why the course carries error rates, liveness detection '
        'and template protection as topics.',
    ],
    cekirdek=[
        dict(baslik='Verification, threshold and error rates', govde=[
            'A verification system produces a similarity score for every attempt. Call attempts from the same person '
            '<em>genuine</em> and attempts from a different person <em>impostor</em>. In a good system genuine scores are '
            'high and impostor scores are low, but the two groups usually overlap. An attempt is accepted if its score '
            'reaches the threshold. This gives two separate errors.',
            ('tanim', 'FAR and FRR', '<p><strong>FAR</strong> (false accept rate) = the fraction of impostor attempts '
             'that pass the threshold. <strong>FRR</strong> (false reject rate) = the fraction of genuine attempts that '
             'fail it. Raising the threshold lowers FAR and raises FRR; lowering it does the opposite. The rate at the '
             'point where the two are equal is the <strong>EER</strong>.</p>'),
            ('ornek', 'Moving the threshold', '<p>Scores of ten genuine and ten impostor attempts (the values are '
             'illustrative). An attempt is accepted if its score is greater than or equal to the threshold.</p>'
             '<ul><li>Genuine: <span class="m">0.91 0.84 0.77 0.95 0.62 0.88 0.71 0.80 0.93 0.55</span></li>'
             '<li>Impostor: <span class="m">0.12 0.35 0.48 0.22 0.67 0.30 0.41 0.58 0.18 0.74</span></li></ul>'
             '<ol class="nt-steps">'
             '<li><strong>Threshold 0.5.</strong> No genuine score is below 0.5: FRR = 0/10 = 0. Among impostors 0.67, '
             '0.58 and 0.74 pass: FAR = 3/10 = 0.3.</li>'
             '<li><strong>Threshold 0.7.</strong> 0.62 and 0.55 are rejected: FRR = 2/10 = 0.2. Only 0.74 passes: '
             'FAR = 1/10 = 0.1.</li>'
             '<li><strong>Threshold 0.8.</strong> Of the genuine scores 0.77, 0.62, 0.71 and 0.55 are rejected: '
             'FRR = 4/10 = 0.4. No impostor passes: FAR = 0.</li>'
             '<li><strong>EER.</strong> At threshold 0.65 the rejected genuine scores are 0.62 and 0.55 and the passing '
             'impostors are 0.67 and 0.74: FRR = FAR = 0.2. On this data the EER is about 20%.</li></ol>'
             '<p>Moving the threshold from 0.5 to 0.8 took FAR from 0.3 to 0 and FRR from 0 to 0.4. Which threshold is '
             'right comes from the risk of the application, not from the data.</p>'),
            ('tablo', ['Application', 'Costlier error', 'Threshold'],
             [['Phone lock', 'Repeatedly rejecting the owner (FRR)', 'moderate; retries are allowed'],
              ['Bank transaction approval', 'Accepting a stranger (FAR)', 'high'],
              ['Border gate', 'Letting a stranger through (FAR)', 'high; rejected travelers go to an officer']]),
            'Comparing systems needs more than the number at one threshold. Sweeping the threshold and plotting FAR on '
            'one axis against FRR on the other gives a <em>DET curve</em>; the closer the curve is to the origin, the '
            'better the system. The EER is a one-number summary of that curve.',
            ('hata', '<p>Saying "this system is 98% accurate". It is not clear at which threshold, on which data set, '
             'and with which error counted. In the data above, at threshold 0.8 FAR is zero but 40% of genuine users '
             'are rejected. Biometric performance is reported as a FAR and FRR pair, or as a DET curve.</p>'),
        ]),
        dict(baslik='Templates and matching', govde=[
            'Comparing raw images directly does not work: the same face looks very different pixel by pixel under '
            'different light, pose and angle. So <strong>features</strong> are extracted first and the person is '
            'represented by a <em>template</em>. The kind of template depends on the method: positions of ridge endings '
            'and bifurcations in a fingerprint (minutiae), a vector of numbers from a deep network in face recognition '
            '(an embedding), a binary code in the iris. The matcher fits the kind of template.',
            ('h3', 'Cosine similarity for embeddings'),
            'If a face or voice template is a vector, the most common similarity is the cosine of the angle between two '
            'vectors: <span class="m">cos(a, b) = a·b / (‖a‖ ‖b‖)</span>. Vectors pointing the same way give 1, '
            'perpendicular ones give 0.',
            ('ornek', 'Comparing two faces', '<p>For illustration take two-dimensional embeddings (the values are '
             'illustrative). The enrolled template is <span class="m">a = (3, 4)</span>; new samples are '
             '<span class="m">b = (4, 3)</span> and <span class="m">c = (4, −3)</span>. The accept threshold is 0.9.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Norms.</strong> <span class="m">‖a‖ = √(9 + 16) = 5</span>; '
             '<span class="m">‖b‖ = ‖c‖ = 5</span>.</li>'
             '<li><strong>For b.</strong> <span class="m">a·b = 12 + 12 = 24</span>; '
             '<span class="m">cos = 24/25 = 0.96</span> ≥ 0.9: accept.</li>'
             '<li><strong>For c.</strong> <span class="m">a·c = 12 − 12 = 0</span>; '
             '<span class="m">cos = 0</span> &lt; 0.9: reject.</li></ol>'
             '<p>Real embeddings have 128 or 512 dimensions, but the computation is the same.</p>'),
            ('h3', 'Hamming distance for iris codes'),
            'In Daugman\'s method the iris texture is turned into a binary code, and the fraction of differing bits between '
            'two codes is measured. Bits covered by an eyelid or eyelashes are unreliable; they are marked by a '
            '<em>mask</em>, and only bits valid in both codes are counted.',
            ('ornek', 'Masked Hamming distance', '<p>Two 16-bit codes (the values are illustrative):</p>'
             '<ul><li>a = <span class="m">1011 0011 1010 0101</span>, mask: first 12 bits valid</li>'
             '<li>b = <span class="m">1011 1011 1000 0101</span>, mask: all 16 bits valid</li></ul>'
             '<ol class="nt-steps">'
             '<li><strong>Jointly valid bits.</strong> The intersection of the two masks is the first 12 bits: 12 '
             'bits.</li>'
             '<li><strong>Differences.</strong> The codes differ only at the 5th and 11th bits (counting from the left); '
             'both are within the first 12: 2 differences.</li>'
             '<li><strong>Distance.</strong> <span class="m">2/12 ≈ 0.17</span>.</li></ol>'
             '<p>Two measurements of the same iris give a small distance; for different irises the bits behave '
             'independently, so the distance stays near 0.5. The threshold goes between these two distributions.</p>'),
            ('hata', '<p>Expecting the distance between two different people to be close to 1. Two random binary codes '
             'agree on about half of their bits; "completely unrelated" means a distance of 0.5. A distance near 1 would '
             'mean one code is the inverse of the other.</p>'),
        ]),
        dict(baslik='Scale in identification, spoofing and score fusion', govde=[
            'In verification each attempt is a single comparison; in identification the sample is compared with every '
            'template in the gallery. If the false accept probability of one comparison is FAR, the probability of at '
            'least one false match in a gallery of <span class="m">N</span> templates (assuming the comparisons are '
            'independent) is:',
            ('tanim', 'False match in a gallery', '<p><span class="m">P = 1 − (1 − FAR)<sup>N</sup></span>. When '
             '<span class="m">N · FAR</span> is small, <span class="m">P ≈ N · FAR</span>.</p>'),
            ('ornek', 'As the gallery grows', '<p>The matcher has FAR <span class="m">10<sup>−5</sup></span>. That looks '
             'very good for verification (on average 1 false accept in 100,000 attempts).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Gallery of N = 100,000 people.</strong> Expected false matches: '
             '<span class="m">N · FAR = 1</span>. Probability: '
             '<span class="m">1 − (1 − 10<sup>−5</sup>)<sup>100000</sup> ≈ 1 − 0.368 = 0.632</span>.</li>'
             '<li><strong>So</strong> in each search an innocent person shows up as a candidate with about 63% '
             'probability.</li>'
             '<li><strong>Tightening the matcher ten times</strong> (FAR = <span class="m">10<sup>−6</sup></span>) gives '
             '<span class="m">1 − (1 − 10<sup>−6</sup>)<sup>100000</sup> ≈ 0.095</span>; still about 10%.</li></ol>'
             '<p>This is why large-scale identification sets matchers to a very low FAR, hands the result list to a human '
             'examiner, and uses indexing and pre-filtering.</p>'),
            'One way to lower the error rates is to combine several modalities. Scores may be on different scales, so '
            'they are first brought to the same range (for example min-max normalization: '
            '<span class="m">(s − min)/(max − min)</span>) and then added or averaged.',
            ('ornek', 'Combining face and voice', '<p>The face score is already between 0 and 1: 0.80. The speaker score '
             'is scaled between 20 and 80 and came out as 62 in this attempt.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Normalize.</strong> Voice: <span class="m">(62 − 20)/(80 − 20) = 42/60 = 0.70</span>.</li>'
             '<li><strong>Combine.</strong> Average: <span class="m">(0.80 + 0.70)/2 = 0.75</span>.</li>'
             '<li><strong>Decide.</strong> With threshold 0.7, <span class="m">0.75 ≥ 0.7</span>: accept.</li></ol>'
             '<p>The main gain of fusion is that when one modality is weak (a noisy room, a dirty finger) the other can '
             'carry the decision; an attacker also has to fake both modalities at once.</p>'),
            ('hata', '<p>Assuming that a matcher that does well in verification will do equally well on a large gallery. '
             'FAR measures one comparison; as the gallery grows, the probability of a false match grows with N as shown '
             'above.</p>'),
            ('h3', 'Presentation attacks'),
            'However good the matcher is, a photograph or a molded finger held to the sensor can fool it. <em>Liveness '
            'detection</em> (presentation attack detection) treats this as a separate classification problem: is this a '
            'live sample or a fake presentation? It has its own error rates, reported separately from matching errors.',
        ]),
    ],
    ozet=[
        'A biometric system has enrollment (template extraction), matching (similarity score) and decision (threshold) '
        'steps; verification is a 1:1 question and identification a 1:N question.',
        'The threshold trades the two errors: raising it lowers FAR and raises FRR. The EER is where they are equal; '
        'systems are compared with DET curves, and a single number such as "98% accurate" is not enough.',
        'Templates are compared with a matcher that fits them: cosine similarity for embeddings, masked Hamming distance '
        'for iris codes; for different people the iris distance is near 0.5.',
        'As the gallery grows, the probability of at least one false match rises as 1 − (1 − FAR)<sup>N</sup>, so '
        'identification needs a much lower FAR.',
        'Biometric data is personal data and cannot be changed; presentation attacks call for liveness detection and '
        'leaks call for template protection.',
    ],
    sorular=[
        ('With the score lists from the example, what are FAR and FRR at threshold 0.8? (Genuine: 0.91 0.84 0.77 0.95 '
         '0.62 0.88 0.71 0.80 0.93 0.55; impostor: 0.12 0.35 0.48 0.22 0.67 0.30 0.41 0.58 0.18 0.74.) A score greater '
         'than or equal to the threshold is accepted.',
         'Rejected genuine scores are 0.77, 0.62, 0.71, 0.55: FRR = 4/10 = 0.4. The score 0.80 passes. No impostor '
         'reaches 0.8: FAR = 0. The threshold is high, so no stranger gets in, but 40% of genuine users are '
         'rejected.'),
        ('The enrolled template is <span class="m">a = (1, 2)</span> and the new sample is '
         '<span class="m">b = (2, 1)</span>. What is the cosine similarity? What is the outcome with threshold 0.9?',
         '<span class="m">a·b = 2 + 2 = 4</span>; <span class="m">‖a‖ = ‖b‖ = √5</span>; '
         '<span class="m">cos = 4/5 = 0.8</span> &lt; 0.9: reject.'),
        ('Two 8-bit iris codes: a = 10110010, b = 10010110. Mask: only the first 6 bits from the left are valid (in both '
         'codes). What is the masked Hamming distance? What would it be if the mask were ignored?',
         'Counting from the left the codes differ at the 3rd and 6th bits; both are within the first 6. Masked '
         'distance 2/6 ≈ 0.33. Ignoring the mask gives 2/8 = 0.25; counting unreliable bits too makes the distance look '
         'smaller than it is.'),
        ('An identification system has FAR <span class="m">10<sup>−4</sup></span> and a gallery of 2,000 people. What is '
         'the approximate probability of at least one false match in one search?',
         '<span class="m">1 − (1 − 10<sup>−4</sup>)<sup>2000</sup> ≈ 0.181</span>. The approximation '
         '<span class="m">N · FAR = 0.2</span> is a little off because N · FAR is not small.'),
        ('The face score is 0.60 and the speaker score is 50 (voice scores range from 20 to 80). Min-max normalize and '
         'average. What is the outcome with threshold 0.6?',
         'Voice: <span class="m">(50 − 20)/60 = 0.5</span>. Average <span class="m">(0.6 + 0.5)/2 = 0.55</span> '
         '&lt; 0.6: reject.'),
        ('A company stores its employees\' fingerprint templates on a single server. If the server leaks, how does this '
         'differ from a password leak, and what can be done?',
         'A fingerprint cannot be changed; a leaked template is a lifelong risk for its owner. Templates should be '
         'stored encrypted, kept on the device where possible, or protected with cancelable biometrics (transforming '
         'the template irreversibly and changing the transform after a leak).'),
    ],
    ileri=[
        'A. K. Jain, A. Ross and K. Nandakumar, <em>Introduction to Biometrics</em> (2011): covers templates, matching, '
        'error rates and system design in one book.',
        'D. Maltoni, D. Maio, A. K. Jain and J. Feng, <em>Handbook of Fingerprint Recognition</em> (3rd ed., 2022): '
        'treats fingerprint preprocessing, minutiae and matching in detail.',
        'J. Daugman, "How Iris Recognition Works", <em>IEEE Transactions on Circuits and Systems for Video Technology</em> '
        '(2004): a concise account of the iris code and Hamming distance method from its author.',
    ],
)
