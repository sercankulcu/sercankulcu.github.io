# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 11 lecture notes: the question and core concepts of Expert Systems and '
             'Knowledge Representation; rule bases and forward chaining, backward chaining, explanation and certainty '
             'factors, ontologies and knowledge graphs; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A service technician thinks "if the headlights are dim the battery is weak, and if the engine will not turn '
          'over as well the battery is flat", and tests that thought on hundreds of faults over the years. If we write '
          'this knowledge into a program as if-then rules, the program can find the fault without the technician and say '
          'why it thinks so. The course on expert systems and knowledge representation teaches how to write knowledge so '
          'that a computer can reason with it, and how to draw conclusions from it. These notes introduce the course and '
          'work through its three core ideas with small examples you can follow by hand.'),
    ciktilar=[
        ('Rule base', 'Write a domain\'s knowledge as facts and if-then rules; describe the working cycle of an '
                      'inference engine.'),
        ('Forward chaining', 'Run forward chaining step by step on a small rule base and apply conflict resolution.'),
        ('Backward chaining', 'Prove a goal by backward chaining, say which questions will be asked of the user, and '
                              'explain the result.'),
        ('Certainty factors', 'Compute the confidence given by one rule and by two rules together with MYCIN-style '
                              'certainty factors.'),
        ('Place of the course', 'Separate an ontology and a knowledge graph from a rule base; state what sets expert '
                                'systems apart from machine learning, fuzzy logic and probabilistic models.'),
    ],
    giris=[
        'In machine learning, knowledge is extracted from examples. In expert systems, knowledge is taken from a person '
        'and written down explicitly: "if these symptoms are present, this conclusion follows". Writing knowledge '
        'explicitly gives two things. First, the system can show which rules led to its conclusion; it explains itself. '
        'Second, the knowledge can be read and corrected independently of the system: changing a rule does not require '
        'retraining a model.',
        'The question of the course therefore has two parts. <strong>Representation:</strong> in what form must '
        'knowledge be written so that it is meaningful to people and processable by a computer? '
        '<strong>Inference:</strong> by what method do we derive new knowledge from what has been written? Rules, logic, '
        'frames and ontologies are different representation languages; chaining is one of the inference methods that '
        'work on them.',
        ('h3', 'Why is writing knowledge down hard?'),
        'An expert cannot say most of what they know: an experienced technician says "that sound seems wrong to me" but '
        'cannot write the rule. Getting knowledge out of the expert and into rules is called <em>knowledge '
        'acquisition</em>, and it is known as the bottleneck of these systems. As the number of rules grows, rules '
        'shadow or contradict each other. So besides inference methods, the course also covers how to check and maintain '
        'a knowledge base. Nor is knowledge written only as rules: objects, classes and relations are represented with '
        'an ontology (the third core section).',
    ],
    cekirdek=[
        dict(baslik='The rule base and forward chaining', govde=[
            'A rule-based system has three parts: <strong>facts</strong> (what is currently known to be true), '
            '<strong>rules</strong> (IF conditions THEN conclusion) and the <strong>inference engine</strong> that applies '
            'the rules to the facts. <em>Forward chaining</em> starts from the facts: it finds a rule whose conditions '
            'are satisfied by the facts, fires it, and adds its conclusion as a new fact. The new fact may make other rules '
            'applicable; the loop continues until no rule is left.',
            ('tanim', 'The inference engine cycle', '<p><strong>1. Match:</strong> find the rules whose conditions are '
             'satisfied by the facts and that have not fired yet (the conflict set). <strong>2. Select:</strong> pick one '
             'by conflict resolution (for example the rule with the most conditions, i.e. the most specific). '
             '<strong>3. Fire:</strong> add its conclusion to the facts. Stop when the set is empty.</p>'),
            ('ornek', 'Tracing a battery fault', '<p>The rule base (a small piece of a fault diagnosis system):</p>'
             '<ul><li><span class="m">R1:</span> headlights dim → battery weak</li>'
             '<li><span class="m">R2:</span> engine not cranking ∧ battery weak → battery flat</li>'
             '<li><span class="m">R3:</span> battery flat ∧ battery old → replace battery</li>'
             '<li><span class="m">R4:</span> battery flat ∧ battery new → charge battery</li>'
             '<li><span class="m">R5:</span> fuel gauge empty → tank empty</li></ul>'
             '<p>Initial facts: <em>headlights dim</em>, <em>engine not cranking</em>, <em>battery old</em>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Round 1.</strong> The conflict set is {R1}: R2 lacks "battery weak", R3 and R4 lack "battery '
             'flat", R5 has no gauge fact. R1 fires; new fact <em>battery weak</em>.</li>'
             '<li><strong>Round 2.</strong> The conflict set is {R2}. R2 fires; new fact <em>battery flat</em>.</li>'
             '<li><strong>Round 3.</strong> The conflict set is {R3}: R4 has no "battery new" fact, so it does not match. '
             'R3 fires; new fact <em>replace battery</em>.</li>'
             '<li><strong>Round 4.</strong> No unfired rule matches; the system stops.</li></ol>'
             '<p>Three of the five rules fired; R4 and R5 never matched. The chain derived is: headlights dim → battery '
             'weak → battery flat → replace battery. The same chain is the explanation the system would give.</p>'),
            ('h3', 'Conflict resolution'),
            'More than one rule can match in a round. A <em>conflict resolution</em> strategy decides which fires first. '
            'Common strategies are <strong>specificity</strong> (the rule with more conditions first, because it describes '
            'a more particular situation), <strong>priority</strong> (a number given to the rule by hand), '
            '<strong>recency</strong> (the rule that uses the most recently added fact first) and rule order. In large '
            'systems, comparing every rule with the facts from scratch in every round is slow; the Rete algorithm stores '
            'the matches and recomputes only those that depend on changed facts. Rule engines such as CLIPS and Drools '
            'use it.',
            ('hata', '<p>Firing a rule on the same facts forever. If a rule whose conditions hold matches again in every '
             'round, the system never stops. Engines prevent this by letting a rule fire only once for the same set of '
             'facts and removing fired rules from the conflict set (the "not yet fired" condition above). When writing '
             'rules, one also avoids rules that add no fact or that recreate their own condition.</p>'),
        ]),
        dict(baslik='Backward chaining, explanation and certainty factors', govde=[
            '<em>Backward chaining</em> starts from the goal. A rule that gives the goal as its conclusion is found, and '
            'the rule\'s conditions become subgoals. A subgoal that is a fact is proved; if it is the conclusion of '
            'another rule, we descend into that rule\'s conditions; if it is neither a fact nor a conclusion, the user is '
            'asked. This is how Prolog works, and it is natural for diagnosis systems: it asks only the questions '
            'relevant to the goal.',
            ('ornek', 'From the goal backwards', '<p>Using the rule base above, with no facts known at the start. The goal '
             'is <em>charge battery</em>. Conditions are tried left to right, depth first; the user\'s answers are in '
             'parentheses.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Goal:</strong> charge battery. Only R4 gives it; subgoals: battery flat, battery new.</li>'
             '<li><strong>Subgoal:</strong> battery flat. R2 gives it; subgoals: engine not cranking, battery weak.</li>'
             '<li><strong>Question 1:</strong> is the engine not cranking? (yes).</li>'
             '<li><strong>Subgoal:</strong> battery weak. R1 gives it; subgoal: headlights dim.</li>'
             '<li><strong>Question 2:</strong> are the headlights dim? (yes). Battery weak, then battery flat, are '
             'proved.</li>'
             '<li><strong>Question 3:</strong> is the battery new? (no). R4 fails; there is no other rule, so the goal '
             'cannot be proved.</li></ol>'
             '<p>Three questions were asked. Had the first answer been "no", one question (is the engine not cranking?) '
             'would have eliminated R2 and therefore R4, and the system would have stopped. With the goal <em>replace '
             'battery</em> the questions would be the same, the third being "is the battery old?", and a "yes" would '
             'prove the goal. Forward chaining does not ask these questions because the facts are given at the start; '
             'when it is not known in advance which facts to collect, backward chaining needs less data.</p>'),
            ('tablo', ['', 'Forward chaining', 'Backward chaining'],
             [['<strong>Starts from</strong>', 'facts', 'a goal'],
              ['<strong>Direction</strong>', 'from data to conclusions', 'from a conclusion to data'],
              ['<strong>Suited to</strong>', 'monitoring, configuration: many conclusions', 'diagnosis, question answering: tests one hypothesis'],
              ['<strong>Course tools</strong>', 'CLIPS, Drools', 'Prolog']]),
            ('h3', 'The explanation facility'),
            'Explanation is what lets expert systems win trust. The user asks two questions. <em>Why?</em> When the system '
            'asks a question, the answer is "I need this to try this rule"; in the example, the reason for "is the engine '
            'not cranking?" is R2. <em>How?</em> When a conclusion appears, the answer is "I reached it with this rule and '
            'these facts": the chain of rules is the explanation. For learned models, such an explanation has to be sought '
            'afterwards (see <a href="Chapter_15_Explainable_AI_and_Ethics.html">Explainable AI and Ethics</a>).',
            ('h3', 'Uncertainty: certainty factors'),
            'Real rules are not certain. MYCIN attaches a <em>certainty factor</em> (CF) to rules. The factor is a number '
            'between −1 and 1; here only positive values are used. The confidence in a rule\'s conclusion is the smallest '
            'of its conditions\' confidences times the rule\'s own factor. If two rules support the same conclusion with '
            'confidences <span class="m">c₁</span> and <span class="m">c₂</span>, the combined confidence is '
            '<span class="m">c₁ + c₂ · (1 − c₁)</span>.',
            ('ornek', 'Two rules, one hypothesis', '<p>Hypothesis H has two rules. Rule a: A ∧ B → H with rule factor 0.9; '
             'the facts have CF(A) = 0.8 and CF(B) = 0.6. Rule b: C → H with rule factor 1.0 and CF(C) = 0.5 '
             '(the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Rule a.</strong> The smallest condition is <span class="m">min(0.8, 0.6) = 0.6</span>; '
             '<span class="m">0.6 × 0.9 = 0.54</span>.</li>'
             '<li><strong>Rule b.</strong> <span class="m">0.5 × 1.0 = 0.50</span>.</li>'
             '<li><strong>Combine.</strong> <span class="m">0.54 + 0.50 · (1 − 0.54) = 0.54 + 0.23 = 0.77</span>.</li></ol>'
             '<p>Two weak pieces of evidence together gave a stronger conclusion (0.77), but the confidence never exceeds '
             '1. The order of combination does not change the result: <span class="m">0.50 + 0.54 · 0.50 = 0.77</span>.</p>'),
            ('hata', '<p>Taking a certainty factor for a probability. The factors come from the expert\'s degrees of '
             'belief in the rules; they need not obey the axioms of probability, and the conditions are assumed to be '
             'independent. To treat uncertainty consistently, '
             '<a href="Chapter_12_Probabilistic_Graphical_Models.html">Probabilistic Graphical Models</a> are used; '
             'partial truth is the subject of <a href="Chapter_09_Fuzzy_Logic.html">Fuzzy Logic</a>.</p>'),
        ]),
        dict(baslik='Ontologies and knowledge graphs', govde=[
            'Rules are good at writing "what to do", but writing down what a domain <em>contains</em> calls for a '
            'separate language. A dog is a mammal, a mammal is an animal: relations between classes like these are kept in '
            'an <strong>ontology</strong>. If knowledge is written as <em>triples</em> (subject, relation, object), the '
            'whole knowledge base becomes a graph: nodes are concepts or objects, edges are relations. This graph is the '
            'basic data model of RDF and of applications such as Google\'s knowledge graph. OWL adds meanings such as '
            'class, subclass and restriction to the triples.',
            ('tanim', 'Triples and the subclass rule', '<p>A triple has the form <span class="m">(subject, relation, '
             'object)</span>, for example <span class="m">(Rex, type, Dog)</span>. Two basic inferences are enough: '
             '<strong>(1)</strong> if (X, subClassOf, Y) and (Y, subClassOf, Z) then (X, subClassOf, Z); '
             '<strong>(2)</strong> if (a, type, X) and (X, subClassOf, Y) then (a, type, Y). This is also called '
             'inheritance: a subclass inherits the properties of its superclass.</p>'),
            ('ornek', 'A small animal ontology', '<p>Seven triples are written down (asserted):</p>'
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
             '<li><strong>Apply rule 1.</strong> (1)+(3): Dog subClassOf Animal; (2)+(3): Cat subClassOf Animal. '
             'Two new triples.</li>'
             '<li><strong>Apply rule 2.</strong> Rex: Mammal and Animal (2 triples). Tom: Mammal and Animal '
             '(2 triples). Tweety: Animal (1 triple). Five new triples.</li>'
             '<li><strong>Total.</strong> 7 asserted + 2 + 5 = 14 triples; 7 of them were found by inference.</li>'
             '<li><strong>Query.</strong> "All objects that are animals" (in SPARQL the pattern '
             '<span class="m">?x type Animal</span>) returns three results: Rex, Tom, Tweety. "Mammals" returns two: '
             'Rex and Tom.</li></ol>'
             '<p>Nobody wrote that Tweety is an "Animal"; the ontology derived it from the subclass chain. Without '
             'inference the query would find only what was written explicitly, and the animal query would return '
             'nothing.</p>'),
            ('h3', 'Frames and semantic networks'),
            'The same knowledge can also be written in an object-centered way. A <em>frame</em> holds an object\'s slots: '
            'the "type" slot of the Rex frame is Dog, its "owner" slot is a person. If a slot has no value, the default '
            'of the superclass is used; this is inheritance in a class hierarchy and resembles inheritance in Java. A '
            '<em>semantic network</em> draws the same knowledge as nodes and labeled edges; triples are the plain form '
            'of both. Description logics give these structures a consistent, decidable logical foundation.',
            ('hata', '<p>Treating a fact that is not written in the ontology as false. OWL works under the open world '
             'assumption: if "Tweety is not a dog" is not written, the system does not know it, and does not count it as '
             'false either. Prolog and CLIPS, by contrast, work under the closed world assumption: what cannot be proved '
             'is taken as false. R4 above failing to match because "battery new" was never stated is an example. Mixing '
             'the two assumptions leads to unreasonable conclusions.</p>'),
        ]),
    ],
    ozet=[
        'An expert system writes an expert\'s knowledge as facts and if-then rules in a knowledge base; the inference '
        'engine matches, selects and fires rules.',
        'Forward chaining starts from facts and derives every reachable conclusion; conflict resolution (specificity, '
        'priority, recency) decides which of the rules matching in the same round fires first.',
        'Backward chaining starts from the goal, descends into subgoals and asks only for the facts it needs; the chain '
        'of rules is the explanation of the result (the why and how questions).',
        'With certainty factors, a rule\'s conclusion is min(conditions) × rule factor; two rules giving the same '
        'conclusion combine as <span class="m">c₁ + c₂(1 − c₁)</span>.',
        'An ontology writes a domain\'s classes and relations as triples; subclass inference derives knowledge that was '
        'not written. The open world (OWL) and closed world (Prolog, CLIPS) assumptions differ.',
    ],
    sorular=[
        ('Rules: R1: A ∧ B → C; R2: C → D; R3: D ∧ E → F; R4: B → E. Initial facts A and B. Forward chaining tries the '
         'rules in the listed order in every round (a fact added within a round can be used in the same round). Which '
         'facts are added in which round, and how many rounds are needed?',
         'Round 1: R1 adds C, R2 adds D, R3 fails because E is missing, R4 adds E. Round 2: R3 adds F. Round 3: no new '
         'fact is added, the system stops. The facts added are C, D, E, F; three rounds are needed (the third is only the '
         'stopping check).'),
        ('In the rule base of the text, the goal is "charge battery" and the user answers the first question ("is the '
         'engine not cranking?") with "no". How many questions does backward chaining ask, and what is the result?',
         'The goal descends to R4 and its first subgoal "battery flat" to R2; the first condition of R2, "engine not '
         'cranking", is asked, and since the answer is no, R2 fails. "Battery flat" cannot be obtained by any other '
         'rule, so R4 fails. Only 1 question is asked; the goal cannot be proved.'),
        ('A hypothesis has two rules: rule a has factor 0.8 and its conditions have confidences 0.7 and 0.9; rule b has '
         'factor 0.6 and a single condition with confidence 0.5. What is the combined confidence?',
         'Rule a: min(0.7, 0.9) × 0.8 = 0.7 × 0.8 = 0.56. Rule b: 0.5 × 0.6 = 0.30. Combined: '
         '0.56 + 0.30 × (1 − 0.56) = 0.56 + 0.132 = 0.692.'),
        ('An ontology has the triples Eagle subClassOf Bird, Bird subClassOf Animal and Zeus type Eagle. Which new '
         'triples are found by applying the subclass and type inferences?',
         'Eagle subClassOf Animal (transitivity of subclass). Zeus type Bird and Zeus type Animal (type inference). 3 new '
         'triples in all.'),
        ('Rules: R1: A → X; R2: A ∧ B → Y; R3: B → Z. Facts A and B. What is the firing order under specificity '
         'conflict resolution? If every rule fires only once for the fact set, how many firings are there in all?',
         'All three rules match. R2 has two conditions, is the most specific, and fires first. R1 and R3 have one '
         'condition each; if the tie is broken by rule order, the order is R2, R1, R3. Since each rule fires once, '
         'there are 3 firings in all, and then the system stops.'),
        ('An ontology states "Ali type Patient" and does not state "Ali type Healthy". How do OWL and Prolog answer the '
         'question: is Ali healthy?',
         'OWL, under the open world assumption, says "unknown": a fact that is not written is not taken as false. '
         'Prolog, under the closed world assumption, says "no" (cannot be proved). The same knowledge base gives '
         'different query results in the two systems; which assumption is needed depends on the application.'),
    ],
    ileri=[
        'P. Jackson, <em>Introduction to Expert Systems</em> (3rd ed., 1999): covers rule-based systems, chaining and '
        'knowledge acquisition at textbook level.',
        'R. J. Brachman and H. J. Levesque, <em>Knowledge Representation and Reasoning</em> (2004): looks at logic, '
        'rules, frames and description logics from the point of view of representation and inference.',
        'B. G. Buchanan and E. H. Shortliffe (eds.), <em>Rule-Based Expert Systems</em> (1984): lets you read the MYCIN '
        'experiments and certainty factors at their source.',
    ],
)
