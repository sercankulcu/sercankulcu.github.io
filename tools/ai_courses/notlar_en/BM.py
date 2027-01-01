# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 9 lecture notes, Fuzzy Logic and Fuzzy Systems: fuzzy sets and operators, Mamdani inference and defuzzification, Sugeno inference and fuzzy control.',
    lead=('A technician installing an air conditioner picks up this rule of thumb from an old hand: "If the room is hot '
          'and humid, run the fan fast; if it\'s just warm, run it at medium." The advice contains not a single number, '
          'yet a good air conditioner follows it. Is 27 °C "hot"? Not quite, but it isn\'t simply "warm" either. Fuzzy '
          'logic is the course that expresses in-between cases like this as degrees between 0 and 1 and turns verbal '
          'rules into a working controller. These notes introduce the course and work through its core ideas with '
          'examples small enough to compute by hand.'),
    ciktilar=[
        ('Fuzzy sets', 'Compute a temperature\'s membership degrees using triangular and trapezoidal membership '
                       'functions, and apply the fuzzy set operations (minimum, maximum, 1 − µ).'),
        ('Linguistic rules', 'Express expert knowledge as linguistic variables and IF-THEN rules, and compute how '
                             'strongly each rule fires.'),
        ('Mamdani inference', 'Clip and combine the rule outputs, then defuzzify the result into a single number using '
                              'the centroid.'),
        ('Sugeno inference', 'Compute the weighted average of rules with constant outputs, and show that, unlike a crisp '
                             'threshold rule, the output changes smoothly with the input.'),
        ('Where the course fits', 'Explain what sets fuzzy logic apart from probability, expert systems, neural networks '
                                'and robot control.'),
    ],
    giris=[
        'In a classical set an element is either in or out: 27 °C either is "hot" or it isn\'t. Such a sharp line does '
        'not match the way people actually use concepts. "Hot" has no clear-cut boundary: 28 °C is slightly hot, 30 °C '
        'fairly hot, 38 °C definitely hot. Fuzzy logic takes this partial membership seriously and draws the boundary '
        'as a gradual transition rather than a sharp line.',
        'The central question of the course has two parts. First, how can a concept with a vague boundary be '
        'represented by a number? The answer is the <em>membership function</em>. Second, how do we compute with rules '
        'phrased in such concepts and arrive at a numerical decision? The answer is fuzzy inference followed by '
        'defuzzification. The computation is exact from start to finish; it is the boundary of the concept that is '
        'vague, not the arithmetic, and the same input always produces the same output.',
        ('h3', 'One example, three sections'),
        'The three core sections below build up a single air-conditioner problem step by step. The inputs are '
        'temperature and relative humidity, and the output is the fan speed as a percentage. The membership functions '
        'match those in the course\'s interactive slide, where you can adjust temperature and humidity and see the same '
        'numbers. The values are chosen for teaching and are not the settings of a real air conditioner.',
    ],
    cekirdek=[
        dict(baslik='Fuzzy sets and membership functions', govde=[
            'A classical set is defined by a function that answers "yes" or "no" (1 or 0) for every element. A fuzzy set '
            'extends this function to every value between 0 and 1: <span class="m">µ<sub>A</sub>(x)</span> is the degree '
            'to which <span class="m">x</span> belongs to the set <span class="m">A</span>. In practice the function is '
            'usually piecewise linear, typically a trapezoid with corners <span class="m">a ≤ b ≤ c ≤ d</span>, which '
            'becomes a triangle when <span class="m">b = c</span>.',
            ('tanim', 'Trapezoidal membership function', '<span class="m">µ(x) = 0</span> (<span class="m">x &lt; a</span> '
             'or <span class="m">x &gt; d</span>); <span class="m">(x − a)/(b − a)</span> (<span class="m">a ≤ x &lt; b</span>); '
             '<span class="m">1</span> (<span class="m">b ≤ x ≤ c</span>); <span class="m">(d − x)/(d − c)</span> '
             '(<span class="m">c &lt; x ≤ d</span>).'),
            'Let us define a temperature variable with three linguistic terms, giving the corners '
            '<span class="m">(a, b, c, d)</span> in order, in °C:',
            ('tablo', ['Term', 'Corners (a, b, c, d)', 'Shape'],
             [['cold', '(10, 10, 16, 22)', 'left shoulder'],
              ['warm', '(18, 24, 24, 30)', 'triangle'],
              ['hot', '(26, 32, 40, 40)', 'right shoulder']]),
            'The variable ranges from 10 to 40 °C. In a shoulder shape the edge at the end of the range is vertical: a left '
            'shoulder has <span class="m">a = b</span> and a right shoulder <span class="m">c = d</span>, so the degree '
            'stays at 1 up to the end.',
            ('ornek', 'Membership degrees and operations', '<p>The room is at <span class="m">27 °C</span> with a relative '
             'humidity of <span class="m">50%</span>. For humidity we use the terms "dry" <span class="m">(20, 20, 40, 60)</span> '
             'and "humid" <span class="m">(40, 60, 100, 100)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Cold.</strong> 27 °C lies beyond the end of the cold base (22), so <span class="m">µ = 0</span>.</li>'
             '<li><strong>Warm.</strong> 27 lies on the falling edge of warm, between 24 and 30: '
             '<span class="m">µ = (30 − 27)/(30 − 24) = 3/6 = 0.5</span>.</li>'
             '<li><strong>Hot.</strong> 27 lies on the rising edge of hot, between 26 and 32: '
             '<span class="m">µ = (27 − 26)/(32 − 26) = 1/6 ≈ 0.17</span>.</li>'
             '<li><strong>Humidity.</strong> Dry: <span class="m">(60 − 50)/(60 − 40) = 0.5</span>; humid: '
             '<span class="m">(50 − 40)/(60 − 40) = 0.5</span>.</li>'
             '<li><strong>AND (minimum).</strong> "warm AND humid" = <span class="m">min(0.5, 0.5) = 0.5</span>; '
             '"hot AND humid" = <span class="m">min(0.17, 0.5) = 0.17</span>.</li>'
             '<li><strong>OR (maximum), NOT.</strong> "warm OR hot" = <span class="m">max(0.5, 0.17) = 0.5</span>; '
             '"NOT warm" = <span class="m">1 − 0.5 = 0.5</span>.</li></ol>'
             '<p>Notice that at 27 °C the degrees sum to <span class="m">0 + 0.5 + 0.17 ≈ 0.67</span>, not 1. A '
             'probability distribution could not behave this way, but membership degrees are assessed independently of '
             'one another.</p>'),
            'At the values 0 and 1, the fuzzy operations reproduce the classical ones exactly: '
            '<span class="m">min(1, 0) = 0</span>, <span class="m">max(1, 0) = 1</span>, <span class="m">1 − 1 = 0</span>. '
            'For values in between, minimum and maximum are not the only option; other pairs exist, such as the product '
            'for AND and the probabilistic sum, <span class="m">a + b − ab</span>, for OR (the family of t-norms and t-conorms). These notes stick to minimum '
            'and maximum, while the course covers the whole family.',
            ('hata', '<p>Carrying over to fuzzy sets the classical rule that a set united with its complement gives '
             'everything and intersected with it gives nothing. In the example above, "warm OR NOT warm" = '
             '<span class="m">max(0.5, 0.5) = 0.5</span>, not 1, and "warm AND NOT warm" = '
             '<span class="m">min(0.5, 0.5) = 0.5</span>, not 0. With minimum and maximum, neither law holds for fuzzy sets. This is not a '
             'mistake in the calculation but a natural consequence of partial membership.</p>'),
        ]),
        dict(baslik='Mamdani inference and defuzzification', govde=[
            'Expert knowledge is written as IF-THEN rules over linguistic variables. For each rule in the rule base, the '
            'antecedent (the IF part) yields a membership degree, called the rule\'s <em>firing degree</em>; when several '
            'conditions are joined by AND, we take their minimum. In Mamdani inference the consequent is also a fuzzy '
            'set, and it is <em>clipped</em> at the firing degree. The clipped sets are then combined using the maximum, '
            'and the resulting shape is <strong>defuzzified</strong> into a single number.',
            'For the fan speed we define three terms (corners in %): low <span class="m">(0, 0, 20, 40)</span>, medium '
            '<span class="m">(25, 50, 50, 75)</span> and high <span class="m">(60, 80, 100, 100)</span>. The rule base '
            'contains five rules:',
            ('tablo', ['Rule', 'IF', 'THEN fan'],
             [['R1', 'cold', 'low'],
              ['R2', 'warm AND dry', 'low'],
              ['R3', 'warm AND humid', 'medium'],
              ['R4', 'hot AND dry', 'medium'],
              ['R5', 'hot AND humid', 'high']]),
            ('tanim', 'Defuzzification by the centroid', '<span class="m">y* = Σ µ(y<sub>j</sub>) · y<sub>j</sub> / '
             'Σ µ(y<sub>j</sub>)</span>, where <span class="m">µ</span> is the value of the combined output set at the points '
             '<span class="m">y<sub>j</sub></span>. As the points become denser, this ratio approaches the centroid of '
             'the shape.'),
            ('ornek', 'Air conditioner: 27 °C and 50% humidity', '<p>From the previous section, the degrees are warm 0.5, '
             'hot 1/6, dry 0.5, humid 0.5 and cold 0.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Firing degrees.</strong> R1 = 0; R2 = min(0.5, 0.5) = 0.5; R3 = min(0.5, 0.5) = 0.5; '
             'R4 = min(1/6, 0.5) = 1/6; R5 = min(1/6, 0.5) = 1/6.</li>'
             '<li><strong>Maximum per term.</strong> Low: max(0, 0.5) = 0.5. Medium: max(0.5, 1/6) = 0.5. '
             'High: 1/6 ≈ 0.17.</li>'
             '<li><strong>Clipping and combining.</strong> Each fan term\'s membership function is capped at its own '
             'degree, and the three terms are then combined with the maximum. At the points <span class="m">y</span> = 0, '
             '10, …, 100 the combined set is 0.5 at the seven points from 0 to 60 (where low or medium reaches at least '
             '0.5 before clipping); 0.2 at 70 (medium is 0.2, while high is 0.5 but clipped to 1/6, so the maximum is '
             '0.2); and 1/6 at 80, 90 and 100.</li>'
             '<li><strong>Sums.</strong> <span class="m">Σµ = 7·0.5 + 0.2 + 3·(1/6) = 3.5 + 0.2 + 0.5 = 4.2</span>. '
             '<span class="m">Σµ·y = 0.5·(0 + 10 + … + 60) + 0.2·70 + (1/6)(80 + 90 + 100) = 105 + 14 + 45 = 164</span>.</li>'
             '<li><strong>Defuzzify.</strong> <span class="m">y* = 164 / 4.2 ≈ 39</span>. A much finer grid (step 0.05) '
             'gives <span class="m">y* ≈ 40.6</span>, so the coarse grid lands in almost the same place.</li></ol>'
             '<p>The fan runs at about 40%, between low and medium, which suits mild weather. If you set the slide to 50% '
             'humidity and 27 °C, you will see the same degrees and a similar fan speed.</p>'),
            ('hata', '<p>Using only the strongest rule. At 27 °C and 50% humidity, R2 and R3 fire to the same degree (0.5) '
             'but recommend different outputs (low and medium). Picking one of them throws information away, whereas the '
             'centroid blends the outputs of all the rules in proportion to their degrees. This smooth blending is the '
             'real strength of fuzzy inference.</p>'),
        ]),
        dict(baslik='Sugeno inference and fuzzy control', govde=[
            'Mamdani inference combines output sets as shapes, and defuzzifying them is computationally expensive. In '
            '<strong>Sugeno</strong> inference, the consequent of a rule is a number (or a function of the inputs). In '
            'the simplest case each rule has a constant <span class="m">z<sub>i</sub></span>, and the output is the '
            'average of these constants weighted by the firing degrees:',
            ('tanim', 'Zero-order Sugeno', '<span class="m">y = Σ w<sub>i</sub> z<sub>i</sub> / Σ w<sub>i</sub></span>, where '
             '<span class="m">w<sub>i</sub></span> is the rule\'s firing degree and <span class="m">z<sub>i</sub></span> '
             'its constant consequent. No shapes need to be combined and no centroid integral computed, which is why '
             'this form is a popular choice for embedded controllers.'),
            'For the same air conditioner, take the consequents <span class="m">z</span> = 10 (low), 50 (medium) and 90 '
            '(high), chosen for illustration: R1 → 10, R2 → 10, R3 → 50, R4 → 50, R5 → 90.',
            ('ornek', 'Fan speed with Sugeno', '<p>At 27 °C and 50% humidity the firing degrees are the same as in the '
             'previous section: R1 = 0, R2 = 0.5, R3 = 0.5, R4 = 1/6, R5 = 1/6.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Numerator.</strong> <span class="m">0.5·10 + 0.5·50 + (1/6)·50 + (1/6)·90 = 5 + 25 + 8.33 + 15 = 53.33</span>.</li>'
             '<li><strong>Denominator.</strong> <span class="m">0.5 + 0.5 + 1/6 + 1/6 = 4/3 ≈ 1.33</span>.</li>'
             '<li><strong>Output.</strong> <span class="m">y = 53.33 / 1.33 = 40</span>.</li>'
             '<li><strong>At 28 °C.</strong> Warm is <span class="m">(30 − 28)/6 = 1/3</span> and hot is '
             '<span class="m">(28 − 26)/6 = 1/3</span>, so R2 = R3 = R4 = R5 = 1/3 and '
             '<span class="m">y = (10 + 50 + 50 + 90)/3 ÷ (4/3) = 50</span>.</li>'
             '<li><strong>At 29 °C.</strong> Warm is 1/6 and hot is 3/6, so R2 = R3 = 1/6 and R4 = R5 = 0.5, giving '
             '<span class="m">y = (10/6 + 50/6 + 25 + 45) ÷ (4/3) = 80 ÷ (4/3) = 60</span>.</li></ol>'
             '<p>As the temperature goes from 27 to 28 to 29 °C, the fan speed goes from 40% to 50% to 60%, rising by the '
             'same step for each degree. At 30 °C warm drops to 0 and R4 = R5 = 0.5, so '
             '<span class="m">y = (0.5·50 + 0.5·90)/1 = 70</span>.</p>'),
            ('tablo', ['Temperature (°C), humidity 50%', 'Fuzzy (Sugeno) fan speed', 'Crisp rule: "above 28 °C → 90, else 10"'],
             [['27', '40%', '10%'], ['28', '50%', '10%'], ['29', '60%', '90%'], ['30', '70%', '90%']]),
            'Under the crisp threshold rule, the speed jumps by 80 points between 28 and 29 °C, and near the threshold '
            'the fan keeps switching between the two speeds. In a fuzzy controller, by contrast, the output changes gradually as the input changes. '
            'That is why fuzzy control has been adopted in household appliances and subway trains: the expert\'s '
            'knowledge is turned directly into rules, without deriving a mathematical model of the process, '
            'and the result is a smooth controller that is easy to understand.',
            ('h3', 'Tuning a controller'),
            'The design parameters are the corners of the membership functions, the number of terms, the rule '
            'consequents and the choice of operations. They are usually tuned by trial and error or from data, using '
            'neuro-fuzzy methods such as ANFIS. Neighboring membership functions must overlap: without overlap, some '
            'inputs fire no rule at all, and the denominator becomes zero. Once tuned, the controller must still be checked '
            'for <em>stability</em>: it should bring the system to the desired value and keep it there without oscillating.',
            ('hata', '<p>Assuming the rule base will stay small on its own. The size of the full rule base is the product '
             'of the numbers of terms of all the inputs: three inputs with 5 terms each give '
             '<span class="m">5 × 5 × 5 = 125</span> rules, and four inputs give <span class="m">625</span>. For any '
             'combination left out, the controller may produce an output nobody anticipated. That is why the number of '
             'inputs and terms is kept small.</p>'),
        ]),
    ],
    ozet=[
        'A fuzzy set assigns each element a membership degree between 0 and 1. The degree is not a probability, and the '
        'degrees need not add up to 1.',
        'A membership function (triangular, trapezoidal or Gaussian) turns a number into a degree. In fuzzy operations, '
        'AND is the minimum, OR the maximum, and NOT is 1 − µ.',
        'In Mamdani inference, each rule\'s output set is clipped at its firing degree; the clipped sets are combined and '
        'then defuzzified into a single number using the centroid.',
        'In Sugeno inference the consequents are constants and the output is their average weighted by the firing '
        'degrees; it is fast, and the output changes smoothly with the input.',
        'A fuzzy system takes its rules from an expert and is easy to read, but the number of rules grows exponentially '
        'with the number of inputs, and stability usually has to be checked separately.',
    ],
    sorular=[
        ('Using the membership functions in these notes, find the degrees of "warm" and "hot" at 29 °C. What are '
         '"warm AND hot", "warm OR hot" and "NOT hot"?',
         'Warm is <span class="m">(30 − 29)/6 = 1/6 ≈ 0.17</span> and hot is <span class="m">(29 − 26)/6 = 0.5</span>. '
         'AND gives <span class="m">min = 0.17</span>, OR gives <span class="m">max = 0.5</span>, and NOT hot is '
         '<span class="m">1 − 0.5 = 0.5</span>.'),
        ('The fuzzy number "about 5" is a triangle with corners 3, 5, 7. What are its membership degrees at 4, 6.5 and 8?',
         'On the left edge, <span class="m">µ(4) = (4 − 3)/(5 − 3) = 0.5</span>. On the right edge, '
         '<span class="m">µ(6.5) = (7 − 6.5)/(7 − 5) = 0.25</span>. 8 lies outside the triangle, so '
         '<span class="m">µ(8) = 0</span>.'),
        ('The combined output set of a Mamdani controller takes the values 0.4, 0.5 and 0.1 at the points '
         '<span class="m">y</span> = 20, 50, 80. What is the centroid?',
         '<span class="m">Σµ·y = 0.4·20 + 0.5·50 + 0.1·80 = 8 + 25 + 8 = 41</span> and '
         '<span class="m">Σµ = 1.0</span>, so <span class="m">y* = 41</span>.'),
        ('In a Sugeno controller at 30 °C and 50% humidity, warm is 0, hot is 2/3, dry is 0.5 and humid is 0.5. If the '
         'consequents are R4 → 50 and R5 → 90, what is the output?',
         'R4 = min(2/3, 0.5) = 0.5 and R5 = min(2/3, 0.5) = 0.5, while all the other rules are 0. So '
         '<span class="m">y = (0.5·50 + 0.5·90)/(0.5 + 0.5) = 70</span>.'),
        ('A student says: "If hot has degree 0.17 at 27 °C, then the probability of not being hot is 0.83." What is '
         'wrong with this?',
         'A membership degree is not a probability; it measures how well a concept applies. The room\'s temperature is '
         'known exactly, and what is vague is the boundary of "hot". The degree of NOT hot is indeed 1 − 0.17 = 0.83, but '
         'that means "not hot to degree 0.83", not "an 83% chance of not being hot".'),
        ('A fuzzy controller has three inputs with 4, 3 and 5 terms. How many rules are in the full rule base? How many '
         'would there be after adding a fourth input with 2 terms?',
         '<span class="m">4 × 3 × 5 = 60</span> rules, and with the fourth input <span class="m">60 × 2 = 120</span>. '
         'Each new input multiplies the number of rules (rule explosion).'),
    ],
    ileri=[
        'L. A. Zadeh, "Fuzzy Sets", <em>Information and Control</em> 8(3), 1965: the original definition of a fuzzy set '
        'and the source of the idea of a membership degree used throughout these notes.',
        'T. J. Ross, <em>Fuzzy Logic with Engineering Applications</em> (4th ed., 2017): membership functions, Mamdani '
        'and Sugeno inference and controller design, illustrated with engineering examples.',
        'G. J. Klir and B. Yuan, <em>Fuzzy Sets and Fuzzy Logic: Theory and Applications</em> (1995): a detailed '
        'treatment of the theoretical foundations of fuzzy sets, families of operations and fuzzy relations.',
    ],
)
