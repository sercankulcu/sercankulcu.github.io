# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 11 lecture notes, Expert Systems and Knowledge Representation: rule bases and forward chaining, backward chaining, explanation and certainty factors.',
    lead=('A car mechanic reasons, "if the headlights are dim, the battery is weak; and if the engine won\'t turn over '
          'either, the battery is flat", and checks that reasoning against hundreds of faults over the years. Write this '
          'knowledge into a program as if-then rules, and the program can track down the fault without the mechanic and '
          'explain why it reached its conclusion. The course on expert systems and knowledge representation teaches how '
          'to write knowledge down so that a computer can reason with it, and how to draw conclusions from it. These '
          'notes introduce the course and work through its three core ideas with small examples you can follow by '
          'hand.'),
    ciktilar=[
        ('Rule base', 'Express a domain\'s knowledge as facts and if-then rules, and describe the working cycle of an '
                      'inference engine.'),
        ('Forward chaining', 'Run forward chaining step by step on a small rule base, applying conflict resolution.'),
        ('Backward chaining', 'Prove a goal by backward chaining, say which questions the user will be asked, and '
                              'explain the result.'),
        ('Certainty factors', 'Use MYCIN-style certainty factors to compute the confidence given by a single rule and by '
                              'two rules together.'),
        ('Where the course fits', 'Distinguish an ontology and a knowledge graph from a rule base, and explain how expert '
                                  'systems differ from machine learning, fuzzy logic and probabilistic models.'),
    ],
    giris=[
        'In machine learning, knowledge is extracted from examples. In an expert system, knowledge is obtained from a '
        'person and written down explicitly: "if these symptoms are present, this conclusion follows". Making the '
        'knowledge explicit brings two benefits. First, the system can show which rules led to its conclusion, so it '
        'can explain itself. Second, the knowledge can be read and corrected separately from the system: changing a '
        'rule does not mean retraining a model.',
        'The course\'s question therefore has two parts. <strong>Representation:</strong> in what form should knowledge '
        'be written so that it makes sense to people and can be processed by a computer? <strong>Inference:</strong> '
        'how do we derive new knowledge from what has been written? Rules, logic, frames and ontologies are different '
        'representation languages, and chaining is one of the inference methods that operate on them.',
        ('h3', 'Why is writing knowledge down hard?'),
        'Experts cannot put most of what they know into words: an experienced mechanic may say "that noise doesn\'t '
        'sound right" yet be unable to write down the rule behind it. Drawing knowledge out of an expert and turning it '
        'into rules is called <em>knowledge acquisition</em>, and it is well known as the bottleneck of these systems. '
        'As the number of rules grows, rules begin to shadow one another (one keeps another from ever firing) or to contradict one another, so besides inference methods '
        'the course also covers how to check and maintain a knowledge base. Rules are not the only way to write '
        'knowledge, either: objects, classes and the relations between them are represented with an ontology (the '
        'third core section).',
    ],
    cekirdek=[
        dict(baslik='The rule base and forward chaining', govde=[
            'A rule-based system has three parts: <strong>facts</strong> (what is currently known to be true), '
            '<strong>rules</strong> (IF conditions THEN conclusion), and the <strong>inference engine</strong> that '
            'applies the rules to the facts. <em>Forward chaining</em> starts from the facts. It finds a rule whose '
            'conditions are all satisfied by the facts, fires it, and adds its conclusion as a new fact. That new fact '
            'may make other rules applicable, and the loop continues until no rule is left to fire.',
            ('tanim', 'The inference engine cycle', '<p><strong>1. Match:</strong> find the rules whose conditions are '
             'satisfied by the facts and which have not yet fired (the conflict set). <strong>2. Select:</strong> choose '
             'one of them by conflict resolution (for example the rule with the most conditions, i.e. the most specific '
             'one). <strong>3. Fire:</strong> add its conclusion to the facts. Stop when the conflict set is empty.</p>'),
            ('ornek', 'Tracing a battery fault', '<p>Here is the rule base, a small piece of a fault diagnosis system (∧ means "and"):</p>'
             '<ul><li><span class="m">R1:</span> headlights dim → battery weak</li>'
             '<li><span class="m">R2:</span> engine not cranking ∧ battery weak → battery flat</li>'
             '<li><span class="m">R3:</span> battery flat ∧ battery old → replace battery</li>'
             '<li><span class="m">R4:</span> battery flat ∧ battery new → charge battery</li>'
             '<li><span class="m">R5:</span> fuel gauge empty → tank empty</li></ul>'
             '<p>The initial facts are <em>headlights dim</em>, <em>engine not cranking</em> and <em>battery old</em>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Round 1.</strong> The conflict set is {R1}: R2 is missing "battery weak", R3 and R4 are missing '
             '"battery flat", and there is no fact about the gauge for R5. R1 fires, adding the fact '
             '<em>battery weak</em>.</li>'
             '<li><strong>Round 2.</strong> The conflict set is {R2}. R2 fires, adding <em>battery flat</em>.</li>'
             '<li><strong>Round 3.</strong> The conflict set is {R3}; R4 does not match because there is no "battery new" '
             'fact. R3 fires, adding <em>replace battery</em>.</li>'
             '<li><strong>Round 4.</strong> No unfired rule matches, so the system stops.</li></ol>'
             '<p>Three of the five rules fired, while R4 and R5 never matched. The derived chain is headlights dim → '
             'battery weak → battery flat → replace battery, and this same chain is the explanation the system would '
             'give.</p>'),
            ('h3', 'Conflict resolution'),
            'Several rules may match in the same round, and a <em>conflict resolution</em> strategy decides which one '
            'fires first. Common strategies are <strong>specificity</strong> (rules with more conditions go first, since '
            'they describe a more particular situation), <strong>priority</strong> (a number assigned to each rule by '
            'hand), <strong>recency</strong> (the rule that uses the most recently added fact goes first) and simple rule '
            'order. In large systems, comparing every rule against the facts from scratch in every round is slow. The '
            'Rete algorithm stores earlier matches and recomputes only the ones that depend on facts that have changed; '
            'of the widely used rule engines, CLIPS uses it, and Drools uses Phreak, an algorithm derived from it.',
            ('hata', '<p>Letting a rule fire on the same facts forever. If a rule whose conditions hold is matched again '
             'in every round, the system never stops. Engines prevent this by allowing a rule to fire only once for a '
             'given set of facts and by removing fired rules from the conflict set (the "not yet fired" condition above). '
             'When writing rules, you should also avoid rules that add no new fact or that recreate their own '
             'conditions.</p>'),
        ]),
        dict(baslik='Backward chaining, explanation and certainty factors', govde=[
            '<em>Backward chaining</em> starts from the goal. It finds a rule whose conclusion is the goal, and that '
            'rule\'s conditions become subgoals. A subgoal that is a known fact is proved; one that is the conclusion of '
            'another rule leads down into that rule\'s conditions; and one that is neither is put to the user as a '
            'question. This is how the logic programming language Prolog works, and it suits diagnosis systems well because it asks only the questions '
            'that matter for the goal.',
            ('ornek', 'From the goal backwards', '<p>We use the rule base above, starting with no known facts. The goal '
             'is <em>charge battery</em>. Conditions are tried from left to right, depth first, and the user\'s answers '
             'are given in parentheses.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Goal:</strong> charge battery. Only R4 concludes it, giving the subgoals battery flat and '
             'battery new.</li>'
             '<li><strong>Subgoal:</strong> battery flat. R2 concludes it, giving the subgoals engine not cranking and '
             'battery weak.</li>'
             '<li><strong>Question 1:</strong> is the engine not cranking? (yes).</li>'
             '<li><strong>Subgoal:</strong> battery weak. R1 concludes it, giving the subgoal headlights dim.</li>'
             '<li><strong>Question 2:</strong> are the headlights dim? (yes). This proves battery weak, and then battery '
             'flat.</li>'
             '<li><strong>Question 3:</strong> is the battery new? (no). R4 fails, and since no other rule concludes the '
             'goal, it cannot be proved.</li></ol>'
             '<p>Three questions were asked. Had the first answer been "no", that one question (is the engine not '
             'cranking?) would have ruled out R2 and with it R4, and the system would have stopped. With the goal '
             '<em>replace battery</em> the questions would be the same except that the third would be "is the battery '
             'old?", and a "yes" would prove the goal. Forward chaining never asks these questions because its facts are '
             'supplied at the start; when it is not known in advance which facts are worth collecting, backward chaining '
             'gets by with less data.</p>'),
            ('tablo', ['', 'Forward chaining', 'Backward chaining'],
             [['<strong>Starts from</strong>', 'facts', 'a goal'],
              ['<strong>Direction</strong>', 'from data to conclusions', 'from a conclusion to data'],
              ['<strong>Suited to</strong>', 'monitoring and configuration, where many conclusions are possible', 'diagnosis and question answering, where one hypothesis is tested'],
              ['<strong>Course tools</strong>', 'CLIPS, Drools', 'Prolog']]),
            ('h3', 'The explanation facility'),
            'Explanation is what earns expert systems their users\' trust. Users ask two kinds of question. '
            '<em>Why?</em> When the system asks a question, the answer is "I need this in order to try this rule"; in the '
            'example, the reason for asking "is the engine not cranking?" is R2. <em>How?</em> When a conclusion '
            'appears, the answer is "I reached it with these rules and these facts", so the chain of rules is itself the '
            'explanation. With learned models, an explanation like this has to be reconstructed after the fact (see '
            '<a href="Chapter_15_Explainable_AI_and_Ethics.html">Explainable AI and Ethics</a>).',
            ('h3', 'Uncertainty: certainty factors'),
            'Real-world rules are rarely certain. MYCIN, a 1970s expert system for blood infections, attaches a <em>certainty factor</em> (CF) to each rule, a number '
            'between −1 and 1; here we use only positive values. The confidence in a rule\'s conclusion is the smallest '
            'confidence among its conditions multiplied by the rule\'s own factor. If two rules support the same '
            'conclusion with confidences <span class="m">c₁</span> and <span class="m">c₂</span>, the combined confidence '
            'is <span class="m">c₁ + c₂ · (1 − c₁)</span>.',
            ('ornek', 'Two rules, one hypothesis', '<p>Hypothesis H is supported by two rules. Rule a is A ∧ B → H with a '
             'rule factor of 0.9, and the facts have CF(A) = 0.8 and CF(B) = 0.6. Rule b is C → H with a rule factor of '
             '1.0, and CF(C) = 0.5 (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Rule a.</strong> The weakest condition gives <span class="m">min(0.8, 0.6) = 0.6</span>, so '
             '<span class="m">0.6 × 0.9 = 0.54</span>.</li>'
             '<li><strong>Rule b.</strong> <span class="m">0.5 × 1.0 = 0.50</span>.</li>'
             '<li><strong>Combination.</strong> <span class="m">0.54 + 0.50 · (1 − 0.54) = 0.54 + 0.23 = 0.77</span>.</li></ol>'
             '<p>Two weak pieces of evidence together produce a stronger conclusion (0.77), yet the confidence can never '
             'exceed 1. The order in which they are combined makes no difference: '
             '<span class="m">0.50 + 0.54 · 0.50 = 0.77</span>.</p>'),
            ('hata', '<p>Mistaking a certainty factor for a probability. The factors reflect the expert\'s degree of '
             'belief in the rules; they need not obey the rules of probability, and the pieces of evidence supporting the '
             'same conclusion are simply assumed to be independent. For a consistent treatment of uncertainty, '
             '<a href="Chapter_12_Probabilistic_Graphical_Models.html">Probabilistic Graphical Models</a> are used, while '
             'partial truth is the subject of <a href="Chapter_09_Fuzzy_Logic.html">Fuzzy Logic</a>.</p>'),
        ]),
        dict(baslik='Ontologies and knowledge graphs', govde=[
            'Rules are good for writing down "what to do", but describing what a domain <em>contains</em> calls for a '
            'different language. A dog is a mammal and a mammal is an animal: relations between classes like these are '
            'kept in an <strong>ontology</strong>. If knowledge is written as <em>triples</em> (subject, relation, '
            'object), the whole knowledge base becomes a <em>knowledge graph</em>, whose nodes are concepts or objects and whose edges are '
            'relations. Triples are the basic data model of RDF, the web standard for describing data, and of applications '
            'like Google\'s knowledge graph. The ontology language OWL adds meanings such as class, subclass and restriction on top of the triples.',
            ('tanim', 'Triples and the subclass rule', '<p>A triple has the form <span class="m">(subject, relation, '
             'object)</span>, for example <span class="m">(Rex, type, Dog)</span>. Two basic inferences are enough: '
             '<strong>(1)</strong> if (X, subClassOf, Y) and (Y, subClassOf, Z), then (X, subClassOf, Z); '
             '<strong>(2)</strong> if (a, type, X) and (X, subClassOf, Y), then (a, type, Y). This is also known as '
             'inheritance: a subclass inherits the properties of its superclass.</p>'),
            ('ornek', 'A small animal ontology', '<p>We start with seven triples that are stated explicitly (asserted):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>No.</th><th>Subject</th><th>Relation</th>'
             '<th>Object</th></tr></thead><tbody>'
             '<tr><td>1</td><td>Dog</td><td>subClassOf</td><td>Mammal</td></tr>'
             '<tr><td>2</td><td>Cat</td><td>subClassOf</td><td>Mammal</td></tr>'
             '<tr><td>3</td><td>Mammal</td><td>subClassOf</td><td>Animal</td></tr>'
             '<tr><td>4</td><td>Bird</td><td>subClassOf</td><td>Animal</td></tr>'
             '<tr><td>5</td><td>Rex</td><td>type</td><td>Dog</td></tr>'
             '<tr><td>6</td><td>Tom</td><td>type</td><td>Cat</td></tr>'
             '<tr><td>7</td><td>Tweety</td><td>type</td><td>Bird</td></tr>'
             '</tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Applying rule 1.</strong> (1)+(3) gives Dog subClassOf Animal, and (2)+(3) gives Cat subClassOf '
             'Animal: two new triples.</li>'
             '<li><strong>Applying rule 2.</strong> Rex is a Mammal and an Animal (2 triples), Tom is a Mammal and an '
             'Animal (2 triples), and Tweety is an Animal (1 triple): five new triples.</li>'
             '<li><strong>Total.</strong> 7 asserted + 2 + 5 = 14 triples, 7 of which were found by inference.</li>'
             '<li><strong>Query.</strong> Asking for "all objects that are animals" (in SPARQL, the query language for such graphs, the pattern '
             '<span class="m">?x type Animal</span>) returns three results: Rex, Tom and Tweety. Asking for "mammals" '
             'returns two: Rex and Tom.</li></ol>'
             '<p>Nobody stated that Tweety is an "Animal"; the ontology derived it from the subclass chain. Without '
             'inference, a query would find only what was stated explicitly, and the animal query would come back '
             'empty.</p>'),
            ('h3', 'Frames and semantic networks'),
            'The same knowledge can also be written in an object-centered way. A <em>frame</em> holds the slots of an '
            'object: in the Rex frame, the "type" slot is Dog and the "owner" slot is a person. When a slot has no value, '
            'the default from the superclass is used. This is inheritance in a class hierarchy, much like inheritance in '
            'Java. A <em>semantic network</em> draws the same knowledge as nodes joined by labeled edges, and triples are '
            'the plain form underlying both. Description logics give these structures a consistent and decidable logical '
            'foundation (decidable means that every question can be answered in a finite number of steps).',
            ('hata', '<p>Treating a fact that the ontology does not state as false. OWL works under the open world '
             'assumption: if "Tweety is not a dog" is not stated, the system simply does not know it, and it does not '
             'count it as false either. Prolog and CLIPS, by contrast, work under the closed world assumption, where '
             'whatever cannot be proved is taken to be false. For example, a rule with the condition "not battery new" treats that condition as true '
             'for as long as "battery new" has not been stated. Mixing the two assumptions leads to unreasonable conclusions.</p>'),
        ]),
    ],
    ozet=[
        'An expert system stores an expert\'s knowledge in a knowledge base as facts and if-then rules, and its '
        'inference engine matches, selects and fires rules.',
        'Forward chaining starts from the facts and derives every conclusion it can reach. When several rules match in '
        'the same round, conflict resolution (specificity, priority, recency) decides which fires first.',
        'Backward chaining starts from the goal, works down through subgoals and asks only for the facts it needs. The '
        'chain of rules serves as the explanation of the result (answering the why and how questions).',
        'With certainty factors, a rule\'s conclusion gets min(conditions) × rule factor, and two rules leading to the '
        'same conclusion combine as <span class="m">c₁ + c₂(1 − c₁)</span>.',
        'An ontology records a domain\'s classes and relations as triples, and subclass inference derives knowledge that '
        'was never stated. The open world (OWL) and closed world (Prolog, CLIPS) assumptions differ.',
    ],
    sorular=[
        ('The rules are R1: A ∧ B → C; R2: C → D; R3: D ∧ E → F; R4: B → E, and the initial facts are A and B. In every '
         'round, forward chaining tries the rules in the order listed (a fact added during a round can be used later in '
         'the same round). Which facts are added in which round, and how many rounds are needed?',
         'Round 1: R1 adds C, R2 adds D, R3 fails because E is missing, and R4 adds E. Round 2: R3 adds F. Round 3: no '
         'new fact is added, so the system stops. The facts added are C, D, E and F, and three rounds are needed (the '
         'third serves only to detect that nothing more can be done).'),
        ('Using the rule base from the text, the goal is "charge battery" and the user answers "no" to the first '
         'question ("is the engine not cranking?"). How many questions does backward chaining ask, and what is the '
         'result?',
         'The goal leads to R4, and R4\'s first subgoal, "battery flat", leads to R2. The first condition of R2, "engine '
         'not cranking", is asked about, and since the answer is no, R2 fails. No other rule yields "battery flat", so R4 '
         'fails too. Only 1 question is asked, and the goal cannot be proved.'),
        ('A hypothesis is supported by two rules. Rule a has a factor of 0.8 and two conditions with confidences 0.7 and '
         '0.9; rule b has a factor of 0.6 and a single condition with confidence 0.5. What is the combined confidence?',
         'Rule a: min(0.7, 0.9) × 0.8 = 0.7 × 0.8 = 0.56. Rule b: 0.5 × 0.6 = 0.30. Combined: '
         '0.56 + 0.30 × (1 − 0.56) = 0.56 + 0.132 = 0.692.'),
        ('An ontology contains the triples Eagle subClassOf Bird, Bird subClassOf Animal and Zeus type Eagle. Which new '
         'triples follow from the subclass and type inferences?',
         'Eagle subClassOf Animal (by transitivity of subclass), plus Zeus type Bird and Zeus type Animal (by type '
         'inference): 3 new triples in all.'),
        ('The rules are R1: A → X; R2: A ∧ B → Y; R3: B → Z, and the facts are A and B. In what order do the rules fire '
         'under specificity-based conflict resolution? If each rule fires only once for a given set of facts, how many '
         'firings are there in total?',
         'All three rules match. R2 has two conditions, which makes it the most specific, so it fires first. R1 and R3 '
         'have one condition each; if the tie is broken by rule order, the sequence is R2, R1, R3. Since each rule fires '
         'once, there are 3 firings in total, after which the system stops.'),
        ('An ontology states "Ali type Patient" but does not state "Ali type Healthy". How do OWL and Prolog answer the '
         'question "is Ali healthy?"',
         'OWL, working under the open world assumption, answers "unknown", because a fact that is not stated is not '
         'taken to be false. Prolog, under the closed world assumption, answers "no" (it cannot be proved). The same '
         'knowledge base thus gives different answers in the two systems, and which assumption is appropriate depends '
         'on the application.'),
    ],
    ileri=[
        'P. Jackson, <em>Introduction to Expert Systems</em> (3rd ed., 1999): a textbook-level treatment of rule-based '
        'systems, chaining and knowledge acquisition.',
        'R. J. Brachman and H. J. Levesque, <em>Knowledge Representation and Reasoning</em> (2004): examines logic, '
        'rules, frames and description logics from the standpoint of representation and inference.',
        'B. G. Buchanan and E. H. Shortliffe (eds.), <em>Rule-Based Expert Systems</em> (1984): the original account of '
        'the MYCIN experiments and certainty factors.',
    ],
)
