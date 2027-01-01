# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 24 lecture notes, Biometric Systems: verification, thresholds and error rates, template matching, scale in identification and score fusion.',
    lead=('When you unlock your phone with your face, the device decides in an instant whether you are the owner. Now and '
          'then it fails to recognize you and you have to try again; very rarely it might mistake a stranger for you. '
          'These two errors are two sides of the same threshold: push one down and the other goes up. The Biometric '
          'Systems course studies how such a decision is built, how it is measured and how it can be fooled. These notes '
          'introduce the course and work through its three core ideas with examples small enough to compute by hand.'),
    ciktilar=[
        ('Verification and identification', 'Classify an application as 1:1 verification or 1:N identification, and '
                                            'put the enrollment, matching and decision steps in order.'),
        ('Error rates', 'Compute FAR and FRR at a given threshold from lists of scores, describe how both errors shift '
                        'as the threshold moves, and locate the EER.'),
        ('Template matching', 'Compute by hand the cosine similarity of two feature vectors and the masked Hamming '
                              'distance of two binary codes.'),
        ('Scale and fusion', 'Work out how the chance of a false match grows with gallery size, and normalize and '
                             'combine the scores of two modalities.'),
        ('Where the course fits', 'Explain what sets biometrics apart from pattern recognition, computer vision, '
                                'cybersecurity, and speech and audio processing.'),
    ],
    giris=[
        'In most classification problems the classes are fixed in advance: an image shows either a cat or a dog. In '
        'biometrics each "class" is a person, and there may be millions of people the system has never seen, with new '
        'ones arriving all the time. So instead of training a separate classifier for each person, the system extracts a '
        '<em>template</em> from the person\'s sample, stores it, and later <em>compares</em> new samples against it. '
        'What comes out is not a class label but a similarity score, and the decision is made by applying a threshold '
        'to that score.',
        'This design separates two different questions. In <em>verification</em> (1:1) the person claims an identity and '
        'the system checks it against a single template, as in a phone lock or a banking app. In '
        '<em>identification</em> (1:N) the person makes no claim and the system searches every template in the <em>gallery</em>, the collection of all enrolled people, '
        'as when a fingerprint found at a crime scene is run against a database. Both can use the same matcher, yet '
        'their errors behave very differently, as the numbers in the third core section will show.',
        ('h3', 'Security and privacy are part of the decision'),
        'Compare a biometric trait with a password. A leaked password can be replaced; a fingerprint or a face cannot. A '
        'password must match exactly, whereas a biometric sample varies slightly every time it is measured, so matching '
        'always comes down to asking "is this similar enough?", and some errors are unavoidable. On top of that, an '
        'attacker can present a fake sample, such as a photograph. These three differences explain why error rates, '
        'liveness detection and template protection all have a place in the course.',
    ],
    cekirdek=[
        dict(baslik='Verification, threshold and error rates', govde=[
            'A verification system produces a similarity score for every attempt. Attempts by the claimed person are '
            'called <em>genuine</em>, and attempts by someone else <em>impostor</em>. In a good system genuine scores '
            'are high and impostor scores low, but the two groups usually overlap. An attempt is accepted when its score '
            'reaches the threshold, and this leaves room for two distinct kinds of error.',
            ('tanim', 'FAR and FRR', '<p><strong>FAR</strong> (false accept rate) is the fraction of impostor attempts '
             'that pass the threshold, and <strong>FRR</strong> (false reject rate) is the fraction of genuine attempts '
             'that fail it. Raising the threshold lowers FAR and raises FRR; lowering it does the reverse. The rate at '
             'which the two become equal is the <strong>EER</strong> (equal error rate).</p>'),
            ('ornek', 'Moving the threshold', '<p>Here are the scores of ten genuine and ten impostor attempts (made up '
             'for illustration). An attempt is accepted if its score is greater than or equal to the threshold.</p>'
             '<ul><li>Genuine: <span class="m">0.91 0.84 0.77 0.95 0.62 0.88 0.71 0.80 0.93 0.55</span></li>'
             '<li>Impostor: <span class="m">0.12 0.35 0.48 0.22 0.67 0.30 0.41 0.58 0.18 0.74</span></li></ul>'
             '<ol class="nt-steps">'
             '<li><strong>Threshold 0.5.</strong> No genuine score falls below 0.5, so FRR = 0/10 = 0. Three impostor '
             'scores, 0.67, 0.58 and 0.74, get through, so FAR = 3/10 = 0.3.</li>'
             '<li><strong>Threshold 0.7.</strong> The genuine scores 0.62 and 0.55 are rejected, so FRR = 2/10 = 0.2. Only '
             '0.74 gets through, so FAR = 1/10 = 0.1.</li>'
             '<li><strong>Threshold 0.8.</strong> The genuine scores 0.77, 0.62, 0.71 and 0.55 are rejected, so '
             'FRR = 4/10 = 0.4. No impostor gets through, so FAR = 0.</li>'
             '<li><strong>EER.</strong> At a threshold of 0.65, the genuine scores 0.62 and 0.55 are rejected and the '
             'impostor scores 0.67 and 0.74 are accepted, so FRR = FAR = 0.2. For this data the EER is about 20%.</li></ol>'
             '<p>Raising the threshold from 0.5 to 0.8 brought FAR down from 0.3 to 0 but pushed FRR up from 0 to 0.4. '
             'The right threshold is set by the risks of the application, not by the data.</p>'),
            ('tablo', ['Application', 'Costlier error', 'Threshold'],
             [['Phone lock', 'Repeatedly rejecting the owner (FRR)', 'moderate, since retries are allowed'],
              ['Bank transaction approval', 'Accepting a stranger (FAR)', 'high'],
              ['Border gate', 'Letting a stranger through (FAR)', 'high; rejected travelers are sent to an officer']]),
            'To compare systems, one threshold\'s figures are not enough. Sweeping the threshold and plotting FAR against '
            'FRR gives a <em>DET curve</em> (detection error trade-off), and the closer the curve lies to the origin, the better the system. The EER '
            'condenses that curve into a single number.',
            ('hata', '<p>Claiming that "this system is 98% accurate". That leaves open which threshold, which data set '
             'and which error was counted. With the data above, a threshold of 0.8 gives zero FAR but rejects 40% of '
             'genuine users. Biometric performance is reported as a pair of FAR and FRR values, or as a DET curve.</p>'),
        ]),
        dict(baslik='Templates and matching', govde=[
            'Comparing raw images directly does not work, because the same face looks very different pixel by pixel '
            'under different lighting, pose and viewing angle. Instead, <strong>features</strong> are extracted first, '
            'and the person is represented by a <em>template</em>. What the template looks like depends on the method: '
            'for a fingerprint, the positions of ridge endings and bifurcations (minutiae); for face recognition, a '
            'vector of numbers produced by a deep network (an embedding); for the iris, a binary code. The matcher is '
            'chosen to suit the template.',
            ('h3', 'Cosine similarity for embeddings'),
            'When a face or voice template is a vector, the most common measure of similarity is the cosine of the angle '
            'between two vectors, <span class="m">cos(a, b) = a·b / (‖a‖ ‖b‖)</span>. Here '
            '<span class="m">a·b</span> is the dot product (multiply matching components and add) and '
            '<span class="m">‖a‖</span> is the norm, the length of the vector. Vectors pointing in the same '
            'direction give 1, and perpendicular vectors give 0.',
            ('ornek', 'Comparing two faces', '<p>To keep things simple, take two-dimensional embeddings (made up for '
             'illustration). The enrolled template is <span class="m">a = (3, 4)</span>, the new samples are '
             '<span class="m">b = (4, 3)</span> and <span class="m">c = (4, −3)</span>, and the acceptance threshold is '
             '0.9.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Norms.</strong> <span class="m">‖a‖ = √(9 + 16) = 5</span>, and likewise '
             '<span class="m">‖b‖ = ‖c‖ = 5</span>.</li>'
             '<li><strong>For b.</strong> <span class="m">a·b = 12 + 12 = 24</span>, so '
             '<span class="m">cos = 24/25 = 0.96</span> ≥ 0.9: accept.</li>'
             '<li><strong>For c.</strong> <span class="m">a·c = 12 − 12 = 0</span>, so '
             '<span class="m">cos = 0</span> &lt; 0.9: reject.</li></ol>'
             '<p>Real embeddings have 128 or 512 dimensions, but the calculation is exactly the same.</p>'),
            ('h3', 'Hamming distance for iris codes'),
            'In Daugman\'s method the texture of the iris is converted into a binary code, and two codes are compared by '
            'the fraction of bits in which they differ. Bits hidden by an eyelid or eyelashes are unreliable, so they '
            'are flagged in a <em>mask</em>, and only bits that are valid in both codes are counted.',
            ('ornek', 'Masked Hamming distance', '<p>Take two 16-bit codes (made up for illustration):</p>'
             '<ul><li>a = <span class="m">1011 0011 1010 0101</span>, mask: first 12 bits valid</li>'
             '<li>b = <span class="m">1011 1011 1000 0101</span>, mask: all 16 bits valid</li></ul>'
             '<ol class="nt-steps">'
             '<li><strong>Bits valid in both.</strong> The two masks overlap in the first 12 bits, so 12 bits '
             'count.</li>'
             '<li><strong>Differences.</strong> Counting from the left, the codes differ only in the 5th and 11th bits, '
             'and both lie within the first 12, giving 2 differences.</li>'
             '<li><strong>Distance.</strong> <span class="m">2/12 ≈ 0.17</span>.</li></ol>'
             '<p>Two measurements of the same iris give a small distance. For different irises the bits behave '
             'independently, so the distance stays close to 0.5. The threshold is placed between these two '
             'distributions.</p>'),
            ('hata', '<p>Expecting the distance between two different people to be close to 1. Two random binary codes '
             'agree on about half their bits, so "completely unrelated" corresponds to a distance of 0.5. A distance near '
             '1 would mean that one code is roughly the inverse of the other.</p>'),
        ]),
        dict(baslik='Scale in identification, spoofing and score fusion', govde=[
            'In verification each attempt involves one comparison; in identification the sample is compared with every '
            'template in the gallery. If a single comparison has false accept probability FAR, then in a gallery of '
            '<span class="m">N</span> templates, assuming the comparisons are independent, the probability of at least '
            'one false match is:',
            ('tanim', 'False match in a gallery', '<p><span class="m">P = 1 − (1 − FAR)<sup>N</sup></span>. When '
             '<span class="m">N · FAR</span> is small, <span class="m">P ≈ N · FAR</span>.</p>'),
            ('ornek', 'As the gallery grows', '<p>Suppose the matcher has a FAR of <span class="m">10<sup>−5</sup></span>. '
             'For verification that looks excellent: on average, 1 false accept in 100,000 attempts.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Gallery of N = 100,000 people.</strong> The expected number of false matches is '
             '<span class="m">N · FAR = 1</span>, and the probability of at least one is '
             '<span class="m">1 − (1 − 10<sup>−5</sup>)<sup>100000</sup> ≈ 1 − 0.368 = 0.632</span>.</li>'
             '<li><strong>In other words,</strong> each search has about a 63% chance of turning up an innocent person '
             'as a candidate.</li>'
             '<li><strong>Making the matcher ten times stricter</strong> (FAR = <span class="m">10<sup>−6</sup></span>) '
             'gives <span class="m">1 − (1 − 10<sup>−6</sup>)<sup>100000</sup> ≈ 0.095</span>, which is still about '
             '10%.</li></ol>'
             '<p>This is why large-scale identification systems run their matchers at a very low FAR, pass the list of '
             'results to a human examiner, and rely on indexing and pre-filtering.</p>'),
            'One way to bring error rates down is to combine several <em>modalities</em>, that is, different traits such as '
            'face and voice. Their scores may be on different '
            'scales, so they are first mapped to a common range (for instance with min-max normalization, '
            '<span class="m">(s − min)/(max − min)</span>) and then summed or averaged.',
            ('ornek', 'Combining face and voice', '<p>The face score, already between 0 and 1, is 0.80. The speaker score '
             'runs from 20 to 80 and came out at 62 on this attempt.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Normalize.</strong> Voice: <span class="m">(62 − 20)/(80 − 20) = 42/60 = 0.70</span>.</li>'
             '<li><strong>Combine.</strong> The average is <span class="m">(0.80 + 0.70)/2 = 0.75</span>.</li>'
             '<li><strong>Decide.</strong> With a threshold of 0.7, <span class="m">0.75 ≥ 0.7</span>: accept.</li></ol>'
             '<p>The main benefit of fusion is that when one modality is weak (a noisy room, a dirty finger), the other '
             'can carry the decision. It also forces an attacker to fake both modalities at once.</p>'),
            ('hata', '<p>Assuming that a matcher that performs well in verification will do just as well against a large '
             'gallery. FAR describes a single comparison, and as shown above, the probability of a false match rises '
             'with N as the gallery grows.</p>'),
            ('h3', 'Presentation attacks'),
            'No matter how good the matcher is, a photograph or a molded fake finger held up to the sensor can fool it. '
            '<em>Liveness detection</em> (presentation attack detection) treats this as a classification problem of its '
            'own: is this a live sample or a fake presentation? It has its own error rates, which are reported '
            'separately from the matching errors.',
        ]),
    ],
    ozet=[
        'A biometric system works in three steps: enrollment (extracting a template), matching (computing a similarity '
        'score) and decision (applying a threshold). Verification asks a 1:1 question, identification a 1:N question.',
        'The threshold trades one error for the other: raising it lowers FAR and raises FRR. The EER is the point where '
        'they are equal; systems are compared with DET curves, and a single figure such as "98% accurate" is not enough.',
        'Templates are compared with a matcher suited to them, such as cosine similarity for embeddings and masked '
        'Hamming distance for iris codes. For different people the iris distance is close to 0.5.',
        'As the gallery grows, the probability of at least one false match rises as 1 − (1 − FAR)<sup>N</sup>, so '
        'identification needs a much lower FAR.',
        'Biometric data is personal and cannot be changed; presentation attacks call for liveness detection, and the '
        'risk of leaks calls for template protection.',
    ],
    sorular=[
        ('Using the score lists from the example, what are FAR and FRR at a threshold of 0.8? (Genuine: 0.91 0.84 0.77 '
         '0.95 0.62 0.88 0.71 0.80 0.93 0.55; impostor: 0.12 0.35 0.48 0.22 0.67 0.30 0.41 0.58 0.18 0.74.) A score '
         'greater than or equal to the threshold is accepted.',
         'The rejected genuine scores are 0.77, 0.62, 0.71 and 0.55, so FRR = 4/10 = 0.4; the score 0.80 still passes. '
         'No impostor score reaches 0.8, so FAR = 0. With such a high threshold no stranger gets in, but 40% of genuine '
         'users are turned away.'),
        ('The enrolled template is <span class="m">a = (1, 2)</span> and the new sample is '
         '<span class="m">b = (2, 1)</span>. What is their cosine similarity, and what is the decision at a threshold of '
         '0.9?',
         '<span class="m">a·b = 2 + 2 = 4</span> and <span class="m">‖a‖ = ‖b‖ = √5</span>, so '
         '<span class="m">cos = 4/5 = 0.8</span> &lt; 0.9: reject.'),
        ('Two 8-bit iris codes are a = 10110010 and b = 10010110. The mask marks only the first 6 bits from the left as '
         'valid (in both codes). What is the masked Hamming distance, and what would it be if the mask were ignored?',
         'Counting from the left, the codes differ in the 3rd and 6th bits, both within the first 6, so the masked '
         'distance is 2/6 ≈ 0.33. Ignoring the mask gives 2/8 = 0.25: in this example, counting the unreliable bits as well makes the '
         'distance look smaller than it really is.'),
        ('An identification system has a FAR of <span class="m">10<sup>−4</sup></span> and a gallery of 2,000 people. '
         'Roughly what is the probability of at least one false match in a single search?',
         '<span class="m">1 − (1 − 10<sup>−4</sup>)<sup>2000</sup> ≈ 0.181</span>. The approximation '
         '<span class="m">N · FAR = 0.2</span> is slightly off because N · FAR is not small here.'),
        ('The face score is 0.60 and the speaker score is 50, on a voice scale from 20 to 80. Apply min-max normalization '
         'and average the two. What is the decision at a threshold of 0.6?',
         'Voice: <span class="m">(50 − 20)/60 = 0.5</span>. The average is <span class="m">(0.6 + 0.5)/2 = 0.55</span> '
         '&lt; 0.6: reject.'),
        ('A company keeps all its employees\' fingerprint templates on one server. If the server is breached, how is '
         'that different from a password leak, and what can be done about it?',
         'A fingerprint cannot be changed, so a leaked template puts its owner at risk for life. Templates should be '
         'stored encrypted, kept on the user\'s device where possible, or protected with cancellable biometrics, which '
         'transform the template irreversibly and switch to a new transform after a leak.'),
    ],
    ileri=[
        'A. K. Jain, A. Ross and K. Nandakumar, <em>Introduction to Biometrics</em> (2011): templates, matching, error '
        'rates and system design, all in one book.',
        'D. Maltoni, D. Maio, A. K. Jain and J. Feng, <em>Handbook of Fingerprint Recognition</em> (3rd ed., 2022): a '
        'detailed treatment of fingerprint preprocessing, minutiae and matching.',
        'J. Daugman, "How Iris Recognition Works", <em>IEEE Transactions on Circuits and Systems for Video Technology</em> '
        '(2004): a concise account of the iris code and the Hamming distance method by the man who devised them.',
    ],
)
