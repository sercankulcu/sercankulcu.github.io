# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 9 lecture notes: the question, history and core concepts of Fuzzy '
             'Logic and Fuzzy Systems; fuzzy sets and operators, Mamdani inference and defuzzification, Sugeno inference '
             'and fuzzy control; worked examples, overlaps and differences with neighboring courses.'),
    lead=('The technician who sets up an air conditioner gets this recipe from an old hand: "If the room is hot and '
          'humid, run the fan fast; if it is only warm, run it at medium." There is not a single number in that sentence, '
          'yet a good air conditioner follows it. Is 27 °C "hot"? Not quite, but it is not simply "warm" either. Fuzzy '
          'logic is the course about expressing such in-between cases as degrees between 0 and 1 and turning verbal rules '
          'into a working controller. These notes introduce the course and work through its core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('Fuzzy sets', 'Compute the membership degrees of a temperature with triangular and trapezoidal membership '
                       'functions; apply the fuzzy set operations (minimum, maximum, 1 − µ).'),
        ('Linguistic rules', 'Write expert knowledge as linguistic variables and IF-THEN rules; compute the firing '
                             'degree of each rule.'),
        ('Mamdani inference', 'Clip and combine rule outputs and defuzzify the result to a single number with the '
                              'centroid.'),
        ('Sugeno inference', 'Compute the weighted average of rules with constant outputs; show that the output changes '
                             'smoothly with the input, in contrast to a crisp threshold rule.'),
        ('Place of the course', 'State what separates fuzzy logic from probability, expert systems, neural networks and '
                                'robot control.'),
    ],
    giris=[
        'In a classical set an element is either in or out: 27 °C either is "hot" or it is not. This sharp line does not '
        'match the way people use concepts. "Hot" has no sharp boundary; 26 °C is slightly hot, 32 °C quite hot, 38 °C '
        'certainly hot. Fuzzy logic takes this partial membership seriously and shows the boundary as a smooth '
        'transition instead of a sharp line.',
        'The question of the course has two parts. First: how do we represent a concept with a vague boundary by a '
        'number? The answer is the <em>membership function</em>. Second: how do we compute with rules written in such '
        'concepts and end up with a numeric decision? The answer is fuzzy inference and defuzzification. The computation '
        'is exact from start to finish; what is vague is the boundary of the concept, not the calculation. The same '
        'input always gives the same output.',
        ('h3', 'One example, three sections'),
        'The three core sections below build a single air-conditioner problem step by step. The inputs are temperature '
        'and relative humidity, the output is the fan speed (in percent). The membership functions are the same as in the '
        'interactive slide of the course; you can change temperature and humidity there and see the same numbers. The '
        'numbers are for teaching, not the settings of a real air conditioner.',
    ],
    cekirdek=[
        dict(baslik='Fuzzy sets and membership functions', govde=[
            'A classical set is defined by a function that says "yes" or "no" for every element (0 or 1). A fuzzy set '
            'extends this function to every number between 0 and 1: <span class="m">µ<sub>A</sub>(x)</span> is the degree '
            'of membership of <span class="m">x</span> in the set <span class="m">A</span>. In practice this function is '
            'usually piecewise linear: a trapezoid with corners <span class="m">a ≤ b ≤ c ≤ d</span> (a triangle when '
            '<span class="m">b = c</span>).',
            ('tanim', 'Trapezoidal membership function', '<span class="m">µ(x) = 0</span> (<span class="m">x &lt; a</span> '
             'or <span class="m">x &gt; d</span>); <span class="m">(x − a)/(b − a)</span> (<span class="m">a ≤ x &lt; b</span>); '
             '<span class="m">1</span> (<span class="m">b ≤ x ≤ c</span>); <span class="m">(d − x)/(d − c)</span> '
             '(<span class="m">c &lt; x ≤ d</span>).'),
            'Let us define a temperature variable with three linguistic terms (corners <span class="m">(a, b, c, d)</span> '
            'in order, in °C):',
            ('tablo', ['Term', 'Corners (a, b, c, d)', 'Shape'],
             [['cold', '(10, 10, 16, 22)', 'left shoulder'],
              ['warm', '(18, 24, 24, 30)', 'triangle'],
              ['hot', '(26, 32, 40, 40)', 'right shoulder']]),
            ('ornek', 'Membership degrees and operations', '<p>The room is at <span class="m">27 °C</span> with relative '
             'humidity <span class="m">50%</span>. For humidity we use the terms "dry" <span class="m">(20, 20, 40, 60)</span> '
             'and "humid" <span class="m">(40, 60, 100, 100)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Cold.</strong> 27 °C is outside the base of cold (22): <span class="m">µ = 0</span>.</li>'
             '<li><strong>Warm.</strong> 27 lies on the falling side of warm (between 24 and 30): '
             '<span class="m">µ = (30 − 27)/(30 − 24) = 3/6 = 0.5</span>.</li>'
             '<li><strong>Hot.</strong> 27 lies on the rising side of hot (between 26 and 32): '
             '<span class="m">µ = (27 − 26)/(32 − 26) = 1/6 ≈ 0.17</span>.</li>'
             '<li><strong>Humidity.</strong> Dry: <span class="m">(60 − 50)/(60 − 40) = 0.5</span>; humid: '
             '<span class="m">(50 − 40)/(60 − 40) = 0.5</span>.</li>'
             '<li><strong>AND (minimum).</strong> "warm AND humid" = <span class="m">min(0.5, 0.5) = 0.5</span>; '
             '"hot AND humid" = <span class="m">min(0.17, 0.5) = 0.17</span>.</li>'
             '<li><strong>OR (maximum), NOT.</strong> "warm OR hot" = <span class="m">max(0.5, 0.17) = 0.5</span>; '
             '"NOT warm" = <span class="m">1 − 0.5 = 0.5</span>.</li></ol>'
             '<p>Note that at 27 °C the degrees add up to <span class="m">0 + 0.5 + 0.17 ≈ 0.67</span>, not 1. A '
             'probability distribution could not do that; membership degrees are measured independently of each '
             'other.</p>'),
            'Fuzzy operations keep the classical ones exactly at the values 0 and 1: <span class="m">min(1, 0) = 0</span>, '
            '<span class="m">max(1, 0) = 1</span>, <span class="m">1 − 1 = 0</span>. In between, minimum and maximum are '
            'not the only choice. There are other operation pairs, such as the product for AND and the probabilistic sum '
            'for OR (the family of t-norms and t-conorms). These notes use minimum and maximum; the course studies the whole '
            'family.',
            ('hata', '<p>Applying the classical rule "a set united with its complement gives everything, intersected '
             'with it gives nothing" to fuzzy sets. In the example above, "warm OR NOT warm" = '
             '<span class="m">max(0.5, 0.5) = 0.5</span>, not 1; "warm AND NOT warm" = '
             '<span class="m">min(0.5, 0.5) = 0.5</span>, not 0. Neither law holds for fuzzy sets; this is not an error '
             'in the calculation but a natural consequence of partial membership.</p>'),
        ]),
        dict(baslik='Mamdani inference and defuzzification', govde=[
            'Expert knowledge is written as IF-THEN rules in linguistic variables. The antecedent (the IF part) of each rule '
            'in the rule base gives a membership degree; this is called the rule\'s <em>firing degree</em>. If several '
            'conditions are joined by AND, the minimum is taken. In Mamdani inference the consequent is also a fuzzy set: '
            'it is <em>clipped</em> at the firing degree. All the clipped sets are combined with the maximum, and the '
            'resulting shape is <strong>defuzzified</strong> to a single number.',
            'For the fan speed let us define three terms (corners, %): low <span class="m">(0, 0, 20, 40)</span>, medium '
            '<span class="m">(25, 50, 50, 75)</span>, high <span class="m">(60, 80, 100, 100)</span>. The rule base has '
            'five rules:',
            ('tablo', ['Rule', 'IF', 'THEN fan'],
             [['R1', 'cold', 'low'],
              ['R2', 'warm AND dry', 'low'],
              ['R3', 'warm AND humid', 'medium'],
              ['R4', 'hot AND dry', 'medium'],
              ['R5', 'hot AND humid', 'high']]),
            ('tanim', 'Defuzzification by the centroid', '<span class="m">y* = Σ µ(y<sub>j</sub>) · y<sub>j</sub> / '
             'Σ µ(y<sub>j</sub>)</span>, where <span class="m">µ</span> is the value of the combined output set at the points '
             '<span class="m">y<sub>j</sub></span>. As the points get denser, the ratio approaches the centroid of the '
             'shape.'),
            ('ornek', 'Air conditioner: 27 °C and 50% humidity', '<p>Degrees from the previous section: warm 0.5; hot 1/6; '
             'dry 0.5; humid 0.5; cold 0.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Firing degrees.</strong> R1 = 0; R2 = min(0.5, 0.5) = 0.5; R3 = min(0.5, 0.5) = 0.5; '
             'R4 = min(1/6, 0.5) = 1/6; R5 = min(1/6, 0.5) = 1/6.</li>'
             '<li><strong>Maximum per term.</strong> Low: max(0, 0.5) = 0.5. Medium: max(0.5, 1/6) = 0.5. '
             'High: 1/6 ≈ 0.17.</li>'
             '<li><strong>Clipping and combining.</strong> Each fan term\'s membership function cannot exceed its own '
             'degree; then the three terms are combined with the maximum. At the points <span class="m">y</span> = 0, 10, '
             '…, 100 the combined set is: 0.5 at the seven points from 0 to 60 (low or medium reaches 0.5 or more before '
             'clipping); 0.2 at 70 (medium is 0.2; high is 0.5 but clipped to 1/6, and the maximum is 0.2); 1/6 at 80, 90 '
             'and 100.</li>'
             '<li><strong>Sums.</strong> <span class="m">Σµ = 7·0.5 + 0.2 + 3·(1/6) = 3.5 + 0.2 + 0.5 = 4.2</span>. '
             '<span class="m">Σµ·y = 0.5·(0 + 10 + … + 60) + 0.2·70 + (1/6)(80 + 90 + 100) = 105 + 14 + 45 = 164</span>.</li>'
             '<li><strong>Defuzzify.</strong> <span class="m">y* = 164 / 4.2 ≈ 39</span>. With much denser points '
             '(step 0.05) one gets <span class="m">y* ≈ 40.6</span>; the coarse grid lands almost in the same place.</li></ol>'
             '<p>The fan speed is about 40%: between low and medium, a decision that suits mild weather. If you set '
             'humidity to 50% and temperature to 27 °C in the slide, you will see the same degrees and a similar fan '
             'speed.</p>'),
            ('hata', '<p>Picking only the strongest rule. At 27 °C and 50% humidity, R2 and R3 fire to the same degree (0.5) '
             'and their outputs differ (low and medium). Choosing one throws information away; the centroid instead blends '
             'the outputs of all rules in proportion to their degrees. The strength of fuzzy inference is this smooth '
             'mixture.</p>'),
        ]),
        dict(baslik='Sugeno inference and fuzzy control', govde=[
            'Mamdani inference combines output sets as shapes, and defuzzification is an expensive step. In '
            '<strong>Sugeno</strong> inference the consequent of a rule is a number (or a function of the inputs). In the '
            'simplest case each rule has a constant <span class="m">z<sub>i</sub></span> and the output is the weighted '
            'average of the firing degrees:',
            ('tanim', 'Zero-order Sugeno', '<span class="m">y = Σ w<sub>i</sub> z<sub>i</sub> / Σ w<sub>i</sub></span>, where '
             '<span class="m">w<sub>i</sub></span> is the firing degree of the rule and <span class="m">z<sub>i</sub></span> '
             'its constant consequent. No shape combination or centroid integral is needed, which is why it is often chosen '
             'for embedded controllers.'),
            'For the same air conditioner take the consequents <span class="m">z</span> = 10 (low), 50 (medium), 90 (high) '
            '(the values are illustrative): R1 → 10, R2 → 10, R3 → 50, R4 → 50, R5 → 90.',
            ('ornek', 'Fan speed with Sugeno', '<p>At 27 °C and 50% humidity the firing degrees are as in the previous '
             'section: R1 = 0, R2 = 0.5, R3 = 0.5, R4 = 1/6, R5 = 1/6.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Numerator.</strong> <span class="m">0.5·10 + 0.5·50 + (1/6)·50 + (1/6)·90 = 5 + 25 + 8.33 + 15 = 53.33</span>.</li>'
             '<li><strong>Denominator.</strong> <span class="m">0.5 + 0.5 + 1/6 + 1/6 = 4/3 ≈ 1.33</span>.</li>'
             '<li><strong>Output.</strong> <span class="m">y = 53.33 / 1.33 = 40</span>.</li>'
             '<li><strong>At 28 °C.</strong> Warm <span class="m">(30 − 28)/6 = 1/3</span>, hot '
             '<span class="m">(28 − 26)/6 = 1/3</span>: R2 = R3 = R4 = R5 = 1/3. '
             '<span class="m">y = (10 + 50 + 50 + 90)/3 ÷ (4/3) = 50</span>.</li>'
             '<li><strong>At 29 °C.</strong> Warm 1/6, hot 3/6: R2 = R3 = 1/6, R4 = R5 = 0.5. '
             '<span class="m">y = (10/6 + 50/6 + 25 + 45) ÷ (4/3) = 80 ÷ (4/3) = 60</span>.</li></ol>'
             '<p>As the temperature goes 27, 28, 29 °C the fan speed goes 40%, 50%, 60%: it rises by an equal step per '
             'degree. At 30 °C warm is 0 and R4 = R5 = 0.5, so <span class="m">y = (0.5·50 + 0.5·90)/1 = 70</span>.</p>'),
            ('tablo', ['Temperature (°C), humidity 50%', 'Fuzzy (Sugeno) fan speed', 'Crisp rule: "above 28 °C → 90, else 10"'],
             [['27', '40%', '10%'], ['28', '50%', '10%'], ['29', '60%', '90%'], ['30', '70%', '90%']]),
            'With the crisp threshold rule the speed jumps by 80 points between 28 and 29 °C, and the compressor keeps '
            'switching on and off. In a fuzzy controller the output changes gradually when the input changes. This is why '
            'fuzzy control has been chosen for appliances and subways: without deriving the process model that a PID '
            'controller needs, the expert\'s knowledge is turned into rules, giving a smooth and understandable '
            'controller.',
            ('h3', 'Tuning a controller'),
            'What is tuned in a design is the corners of the membership functions, the number of terms, the rule consequents '
            'and the choice of operations. These are usually tuned by trial and error or with data (by neuro-fuzzy methods '
            'such as ANFIS). It matters that the membership functions overlap with their neighbors: without overlap, for '
            'some inputs no rule fires at all and the denominator is zero.',
            ('hata', '<p>Assuming the number of rules will stay small by itself. The full rule base is found by multiplying the '
             'number of terms of each input: with three inputs of 5 terms each there are <span class="m">5 × 5 × 5 = 125</span> '
             'rules, with four inputs <span class="m">625</span>. For an omitted combination the controller may produce an '
             'unforeseen output. This is why the numbers of inputs and terms are kept small.</p>'),
        ]),
    ],
    ozet=[
        'A fuzzy set gives each element a membership degree between 0 and 1; the degree is not a probability, and degrees '
        'need not add up to 1.',
        'A membership function (triangle, trapezoid, Gaussian) turns a number into a degree; in fuzzy operations AND is the '
        'minimum, OR the maximum, and NOT is 1 − µ.',
        'In Mamdani inference each rule\'s output set is clipped at its firing degree, the sets are combined and defuzzified '
        'to a single number with the centroid.',
        'In Sugeno inference the consequents are constants and the output is the weighted average of the firing degrees; '
        'it is fast and the output changes smoothly with the input.',
        'A fuzzy system takes its rules from an expert and is readable; but the number of rules grows exponentially with '
        'the number of inputs, and stability usually has to be checked separately.',
    ],
    sorular=[
        ('Using the membership functions of these notes, find the degrees of "warm" and "hot" at 29 °C. What are '
         '"warm AND hot", "warm OR hot" and "NOT hot"?',
         'Warm <span class="m">(30 − 29)/6 = 1/6 ≈ 0.17</span>; hot <span class="m">(29 − 26)/6 = 0.5</span>. AND '
         '<span class="m">min = 0.17</span>; OR <span class="m">max = 0.5</span>; NOT hot '
         '<span class="m">1 − 0.5 = 0.5</span>.'),
        ('The fuzzy number "about 5" is a triangle with corners 3, 5, 7. What is the membership degree at 4, 6.5 and 8?',
         'On the left side <span class="m">µ(4) = (4 − 3)/(5 − 3) = 0.5</span>. On the right side '
         '<span class="m">µ(6.5) = (7 − 6.5)/(7 − 5) = 0.25</span>. 8 lies outside the triangle: <span class="m">µ(8) = 0</span>.'),
        ('The combined output set of a Mamdani controller takes the values 0.4, 0.5, 0.1 at the points '
         '<span class="m">y</span> = 20, 50, 80. What is the centroid?',
         '<span class="m">Σµ·y = 0.4·20 + 0.5·50 + 0.1·80 = 8 + 25 + 8 = 41</span>; '
         '<span class="m">Σµ = 1.0</span>. <span class="m">y* = 41</span>.'),
        ('In a Sugeno controller at 30 °C and 50% humidity, warm is 0, hot is 2/3, dry is 0.5 and humid is 0.5. If the '
         'consequents are R4 → 50 and R5 → 90, what is the output?',
         'R4 = min(2/3, 0.5) = 0.5, R5 = min(2/3, 0.5) = 0.5; the other rules are 0. '
         '<span class="m">y = (0.5·50 + 0.5·90)/(0.5 + 0.5) = 70</span>.'),
        ('A student says: "If the degree of hot at 27 °C is 0.17, the probability of not being hot is 0.83." Why is this '
         'wrong?',
         'A membership degree is not a probability; it measures how far a concept applies. The temperature of the room is '
         'known; what is vague is the boundary of "hot". The degree of NOT hot is computed as 1 − 0.17 = 0.83, but that does '
         'not mean "83% chance of not being hot"; it means "not hot to degree 0.83".'),
        ('A fuzzy controller has three inputs with 4, 3 and 5 terms. How many rules does the full rule base have? How many '
         'if a fourth input with 2 terms is added?',
         '<span class="m">4 × 3 × 5 = 60</span> rules. With the fourth input, <span class="m">60 × 2 = 120</span>: the '
         'number of rules grows multiplicatively as inputs are added (rule explosion).'),
    ],
    ileri=[
        'L. A. Zadeh, "Fuzzy Sets", <em>Information and Control</em> 8(3), 1965: the original definition of a fuzzy set; '
        'the source of the idea of membership degree used in these notes.',
        'T. J. Ross, <em>Fuzzy Logic with Engineering Applications</em> (4th ed., 2017): covers membership functions, '
        'Mamdani and Sugeno inference and controller design with engineering examples.',
        'G. J. Klir and B. Yuan, <em>Fuzzy Sets and Fuzzy Logic: Theory and Applications</em> (1995): treats the theoretical '
        'foundations of fuzzy sets, families of operations and fuzzy relations in detail.',
    ],
)
