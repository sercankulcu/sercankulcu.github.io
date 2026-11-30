# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 28 lecture notes: the question, history and core concepts of '
             'Information Retrieval and Recommender Systems; the inverted index and scoring, evaluating rankings, '
             'collaborative filtering and matrix factorization; worked examples, overlaps and differences with '
             'neighboring courses.'),
    lead=('When we type two words into a search box the answer arrives in milliseconds, although millions of documents '
          'stand behind it and reading them one by one would be impossible. A video platform, meanwhile, suggests the '
          'next video without our typing anything. Both systems produce a ranked list, and the hard part is getting the '
          'first few lines of that list right. These notes introduce the course and work through its three core ideas '
          'with small examples you can compute by hand: the inverted index that makes finding documents fast, the '
          'ranking metrics that measure a list, and the collaborative filtering that recommends from past behavior.'),
    ciktilar=[
        ('Inverted index', 'Build the inverted index of a small collection and answer a two-term Boolean query by '
                           'intersecting lists.'),
        ('Scoring', 'Score and rank documents with term frequency and inverse document frequency.'),
        ('Ranking metrics', 'Compute P@k, recall, AP and NDCG for a ranked list by hand.'),
        ('Recommendation', 'Make a neighborhood-based prediction from a user-item rating table and carry out one '
                           'gradient step of matrix factorization.'),
        ('Place of the course', 'State what separates information retrieval from data mining, natural language '
                                'processing, machine learning and social network analysis.'),
    ],
    giris=[
        'In information retrieval we have a collection of documents and a need in the user\'s mind. The need is usually '
        'expressed as a query of a few words and it is ambiguous: does the person typing "jaguar" want the animal or the '
        'car? So the system produces not "the right answer" but an order that puts the documents most likely to be '
        'relevant at the top. Success is measured by how close to the top of the list the relevant documents stand.',
        'The first half of the course works on the two components of this problem. <strong>Speed</strong>: to reach only '
        'the documents that contain the query terms without scanning millions of them, an inverted index is built. '
        '<strong>Order</strong>: the documents found are scored (TF-IDF, BM25) and arranged by estimated relevance. In the '
        'second half the query disappears; a recommender system tries to guess what a user will want from past behavior.',
        ('h3', 'Why this is not a machine learning course'),
        'In machine learning, success is mostly predicting individual examples correctly. Here it is not the individual '
        'prediction but the order of the list that matters: a user looks at the first three results and never at the '
        'hundredth. That is why rank-aware metrics are used instead of accuracy. Learning methods certainly appear in the '
        'course (learning to rank, matrix factorization), but what defines the problem is the need to produce a ranked '
        'list.',
    ],
    cekirdek=[
        dict(baslik='The inverted index and scoring', govde=[
            'It is impossible to read every document from start to finish for each query. An <em>inverted index</em> is '
            'like the index at the back of a book: for every term in the dictionary, the numbers of the documents that '
            'contain it are kept in a sorted list, the <em>postings list</em>. When a query arrives, only the lists of the '
            'query terms are consulted.',
            ('tanim', 'Boolean query and list intersection', '<p>For the query "A <em>and</em> B" the two postings lists '
             'are scanned together. The pointer at the smaller number is advanced; when the numbers are equal the document '
             'goes into the result. The two lists are scanned in a number of steps equal to the sum of their lengths, '
             'independent of the number of documents.</p>'),
            ('ornek', 'An index of four documents', '<p>Four short documents: '
             '<span class="m">D1</span> = "cat drinks milk, loves milk"; <span class="m">D2</span> = "dog eats bone"; '
             '<span class="m">D3</span> = "cat plays with dog"; <span class="m">D4</span> = "cat likes milk and fish". '
             'The query is "cat milk".</p>'
             '<ol class="nt-steps">'
             '<li><strong>Index.</strong> cat → <span class="m">{1, 3, 4}</span>; milk → '
             '<span class="m">{1, 4}</span>; dog → <span class="m">{2, 3}</span>.</li>'
             '<li><strong>Boolean AND.</strong> Intersect <span class="m">{1, 3, 4}</span> with '
             '<span class="m">{1, 4}</span>: 1 = 1 add; 3 &lt; 4, skip 3; 4 = 4 add. Result <span class="m">{1, 4}</span>.</li>'
             '<li><strong>Inverse document frequency.</strong> <span class="m">N = 4</span> documents. '
             '<span class="m">idf = log<sub>10</sub>(N / df)</span>: for cat '
             '<span class="m">log<sub>10</sub>(4/3) ≈ 0.125</span>, for milk '
             '<span class="m">log<sub>10</sub>(4/2) ≈ 0.301</span>. The rarer "milk" carries more weight.</li>'
             '<li><strong>Term weight.</strong> <span class="m">w = (1 + log<sub>10</sub> tf) · idf</span>. '
             'In D1 "milk" occurs twice: <span class="m">1 + log<sub>10</sub> 2 ≈ 1.301</span>.</li>'
             '<li><strong>Scores.</strong> D1: <span class="m">0.125 · 1 + 0.301 · 1.301 ≈ 0.517</span>; '
             'D4: <span class="m">0.125 + 0.301 ≈ 0.426</span>; D3 (cat only): <span class="m">0.125</span>; '
             'D2: <span class="m">0</span>.</li></ol>'
             '<p>The order is D1, D4, D3, D2. The Boolean query treated D1 and D4 as equal; scoring put D1 first because '
             'it mentions "milk" more often. D2 contains no query term, so it was never even seen in the postings '
             'lists.</p>'),
            'Real systems have the same two steps: the inverted index narrows the candidate set very quickly, and scoring '
            'ranks the candidates. BM25 is the probabilistic form of this scoring that saturates term frequency (a repeated '
            'term\'s contribution does not grow without bound) and corrects for document length; the sum above uses the '
            'same skeleton.',
            ('hata', '<p>Assuming every word is worth the same. If a term occurs in all the documents of the collection, '
             '<span class="m">idf = log<sub>10</sub>(N/N) = 0</span> and it does not separate documents. Had the example index '
             'contained a word in every document, adding it to the query would not have changed the ranking at all. '
             'Dropping words like "the" and "a" (stop words) is the practical consequence of this observation.</p>'),
        ]),
        dict(baslik='Evaluating a ranking', govde=[
            'Is a search system good? To say so we need queries, documents, and human judgments saying whether each '
            'document is relevant (the Cranfield collection is the classic of this approach). The system returns a ranked '
            'list for a query; the metric compares that list with the judgments. Because order matters, the precision '
            'and recall of machine learning are not enough; we need metrics that weight the front of the list.',
            ('tanim', 'The main ranking metrics', '<p><strong>P@k</strong>: the share of the first <span class="m">k</span> '
             'results that are relevant. <strong>Recall@k</strong>: the share of the collection\'s relevant documents found '
             'in the first <span class="m">k</span>. <strong>AP</strong> (average precision): the sum of the P@k values '
             'computed at the rank of each relevant document, divided by the total number of relevant documents in the '
             'collection. <strong>NDCG</strong>: for graded relevance, the gain discounted by position, '
             '<span class="m">DCG = Σ g<sub>i</sub> / log<sub>2</sub>(i + 1)</span>, divided by the DCG of the perfect '
             'ranking.</p>'),
            ('ornek', 'Four metrics on one list', '<p>In the first five results of a query the relevant (1) and non-relevant '
             '(0) documents are, in order, <span class="m">1, 0, 1, 1, 0</span>. The collection holds 4 relevant documents '
             'for this query in total.</p>'
             '<ol class="nt-steps">'
             '<li><strong>P@5.</strong> 3 of the 5 results are relevant: <span class="m">3/5 = 0.6</span>.</li>'
             '<li><strong>Recall@5.</strong> 3 of the 4 relevant documents were retrieved: <span class="m">3/4 = 0.75</span>.</li>'
             '<li><strong>AP.</strong> The relevant documents are at ranks 1, 3 and 4. P@1 = 1/1, P@3 = 2/3, P@4 = 3/4. '
             '<span class="m">AP = (1 + 0.667 + 0.75) / 4 ≈ 0.604</span>. The divisor is 4, not 3: the relevant document that '
             'was not retrieved lowers the score.</li>'
             '<li><strong>NDCG@5.</strong> Let the graded judgments (3 highly relevant, 0 irrelevant) be '
             '<span class="m">3, 2, 3, 0, 1</span> in order. '
             '<span class="m">DCG = 3/1 + 2/1.585 + 3/2 + 0/2.322 + 1/2.585 ≈ 3 + 1.262 + 1.5 + 0 + 0.387 ≈ 6.15</span>. '
             'The perfect order is <span class="m">3, 3, 2, 1, 0</span>: '
             '<span class="m">3 + 1.893 + 1 + 0.431 + 0 ≈ 6.32</span>. '
             '<span class="m">NDCG ≈ 6.15 / 6.32 ≈ 0.97</span>.</li></ol>'
             '<p>(The judgments in the last step are illustrative; the log base is 2 and the gain is the grade itself. '
             'Some sources write the gain as <span class="m">2<sup>g</sup> − 1</span>.)</p>'),
            'On a single query a metric is noisy, so values are averaged over tens or hundreds of queries: the mean of AP '
            'is called MAP. When only the position of the first relevant result matters (for example "I want a single '
            'answer"), the reciprocal rank is used: if the first relevant document is at rank 2, the query scores 1/2.',
            ('hata', '<p>Forgetting that P@k ignores order inside the first k. Whether the two relevant documents are at '
             'ranks 1 and 2 or at ranks 4 and 5, P@5 = 0.4. AP gives <span class="m">(1 + 1)/2 = 1</span> in the first '
             'case and <span class="m">(1/4 + 2/5)/2 = 0.325</span> in the second, and shows the difference.</p>'),
        ]),
        dict(baslik='Collaborative filtering and matrix factorization', govde=[
            'A recommender system has no query; what we have are the ratings users gave to items (or views, or clicks). '
            'The data form a user × item table in which most cells are empty. <em>Collaborative filtering</em> rests on '
            'one assumption: users who showed similar tastes in the past will show similar tastes in the future. There '
            'are two common ways to fill an empty cell: average the ratings of similar users (neighborhood-based) or '
            'split the table into latent factors (matrix factorization).',
            ('ornek', 'A neighborhood-based prediction', '<p>Users rate four items (i1–i4): A = '
             '<span class="m">(5, 4, ?, 1)</span>, B = <span class="m">(5, 5, 4, 1)</span>, C = '
             '<span class="m">(1, 2, 5, 4)</span>. We predict the rating A would give to i3.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Common items.</strong> A and B have both rated i1, i2, i4: '
             '<span class="m">A = (5, 4, 1)</span>, <span class="m">B = (5, 5, 1)</span>, '
             '<span class="m">C = (1, 2, 4)</span>.</li>'
             '<li><strong>Cosine similarity A–B.</strong> <span class="m">(25 + 20 + 1) / (√42 · √51) = 46 / '
             '(6.481 · 7.141) ≈ 0.994</span>.</li>'
             '<li><strong>Cosine similarity A–C.</strong> <span class="m">(5 + 8 + 4) / (√42 · √21) = 17 / '
             '(6.481 · 4.583) ≈ 0.572</span>.</li>'
             '<li><strong>Weighted average.</strong> B gave i3 a 4, C a 5: '
             '<span class="m">(0.994 · 4 + 0.572 · 5) / (0.994 + 0.572) ≈ 4.37</span>.</li></ol>'
             '<p>Item i3 would be recommended to A with a high rating. The prediction sits closer to B\'s rating because B '
             'is more similar to A.</p>'),
            ('hata', '<p>Forgetting that cosine on raw ratings makes all users look alike. Above, A and C have opposite '
             'tastes and still came out 0.57 similar, because every rating is positive. In practice each user\'s mean rating '
             'is subtracted first (the Pearson correlation or centered cosine), so that "above or below one\'s own '
             'average" is what gets compared.</p>'),
            ('h3', 'Matrix factorization'),
            'In matrix factorization every user gets a vector <span class="m">p<sub>u</sub></span> and every item a vector '
            '<span class="m">q<sub>i</sub></span> (latent factors: say "amount of action", "sentimentality"). The prediction is '
            'the dot product <span class="m">r̂ = p<sub>u</sub> · q<sub>i</sub></span>. The vectors are learned by '
            'minimizing the squared error on the known ratings. This idea, which stood out in the Netflix Prize, is trained '
            'with gradient descent in the same way as in a machine learning course.',
            ('ornek', 'One gradient step', '<p>User vector <span class="m">p = (1, 0.5)</span>, item vector '
             '<span class="m">q = (2, 1)</span>, true rating <span class="m">r = 4</span>, learning rate '
             '<span class="m">η = 0.1</span> (no regularization).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Prediction.</strong> <span class="m">r̂ = 1 · 2 + 0.5 · 1 = 2.5</span>; error '
             '<span class="m">e = r − r̂ = 1.5</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">p ← p + η e q = (1 + 0.3, 0.5 + 0.15) = (1.3, 0.65)</span>; '
             '<span class="m">q ← q + η e p = (2 + 0.15, 1 + 0.075) = (2.15, 1.075)</span> (both computed from the old '
             'values).</li>'
             '<li><strong>New prediction.</strong> <span class="m">1.3 · 2.15 + 0.65 · 1.075 ≈ 3.49</span>: the error fell '
             'from 1.5 to 0.51.</li></ol>'),
            'This step is repeated many times over all the known ratings. After training, the prediction for an empty cell '
            'is again a dot product; items are sorted by their predictions and the first few are shown as recommendations. '
            'A new user or item with no ratings gets no learned vector: this is the cold-start problem.',
        ]),
    ],
    ozet=[
        'Information retrieval and recommender systems produce a ranked list, not a single answer; success is how close '
        'to the top the relevant documents stand.',
        'The inverted index maps each term to the documents containing it; a Boolean query is answered by list '
        'intersection, ranking by a TF-IDF or BM25 score.',
        'A term\'s weight grows with its frequency in the document and falls with its commonness in the collection: '
        '<span class="m">idf = log(N/df)</span>.',
        'P@k, recall, AP and NDCG measure a ranked list; AP and NDCG are rank-aware, P@k is not.',
        'Collaborative filtering fills empty cells from similar users or from latent factors (matrix factorization); a '
        'user or item with no history raises the cold-start problem.',
    ],
    sorular=[
        ('The postings list of "tree" is <span class="m">{2, 5, 9, 14}</span> and that of "forest" is '
         '<span class="m">{1, 2, 9, 10, 14, 20}</span>. What is the result of "tree AND forest"?',
         'Intersect the lists: compare 2 with 1, skip 1; 2 = 2 (add); 5 &lt; 9, skip 5; 9 = 9 (add); 14 &gt; 10, skip 10; '
         '14 = 14 (add). The result is <span class="m">{2, 9, 14}</span>.'),
        ('In a collection of <span class="m">N = 1000</span> documents one term occurs in 10 documents and another in all '
         '1000. Compute the inverse document frequency of each (log base 10). What do the results show?',
         '<span class="m">log<sub>10</sub>(1000/10) = log<sub>10</sub> 100 = 2</span> and '
         '<span class="m">log<sub>10</sub>(1000/1000) = 0</span>. A term in every document does not discriminate; its '
         'contribution to ranking is zero.'),
        ('In a list the relevance judgments are, in order, <span class="m">0, 1, 1, 0, 1</span>; the collection holds 3 '
         'relevant documents in total. Find P@5, AP and the reciprocal rank.',
         'P@5 = 3/5 = 0.6. The relevant documents are at ranks 2, 3 and 5: P@2 = 1/2, P@3 = 2/3, P@5 = 3/5. '
         '<span class="m">AP = (0.5 + 0.667 + 0.6) / 3 ≈ 0.589</span>. The first relevant document is at rank 2: '
         'reciprocal rank = 1/2.'),
        ('With graded judgments a system\'s order is <span class="m">2, 0, 1</span>. The perfect order is '
         '<span class="m">2, 1, 0</span>. What is NDCG@3? (gain = grade, log base 2)',
         '<span class="m">DCG = 2/1 + 0/1.585 + 1/2 = 2.5</span>. '
         '<span class="m">IDCG = 2/1 + 1/1.585 + 0 ≈ 2.631</span>. <span class="m">NDCG ≈ 2.5/2.631 ≈ 0.95</span>.'),
        ('In matrix factorization <span class="m">p = (1, 1)</span>, <span class="m">q = (2, 1)</span>, the true rating is 5 '
         'and <span class="m">η = 0.1</span>. What is the prediction after one gradient step?',
         'The first prediction is <span class="m">3</span>, the error <span class="m">2</span>. '
         '<span class="m">p ← (1 + 0.4, 1 + 0.2) = (1.4, 1.2)</span>, <span class="m">q ← (2 + 0.2, 1 + 0.2) = (2.2, 1.2)</span>. '
         'New prediction <span class="m">1.4 · 2.2 + 1.2 · 1.2 = 3.08 + 1.44 = 4.52</span>.'),
        ('Why can collaborative filtering not give good recommendations to a user who has just joined a new movie site? '
         'What can be tried?',
         'The user has no ratings, so no similar users or latent vector can be found (cold start). Options: ask for a few '
         'genres or movies at sign-up, switch to content-based recommendation (movie features), show popular items at '
         'first, and move to the collaborative model as behavior accumulates.'),
    ],
    ileri=[
        'C. D. Manning, P. Raghavan and H. Schütze, <em>Introduction to Information Retrieval</em> (2008): covers the '
        'inverted index, scoring and evaluation at textbook level; freely available on the authors\' site.',
        'C. C. Aggarwal, <em>Recommender Systems: The Textbook</em> (2016): gathers neighborhood methods, matrix '
        'factorization and evaluation in a single book.',
        'Y. Koren, R. Bell and C. Volinsky, "Matrix Factorization Techniques for Recommender Systems" (2009): a short '
        'article showing what objective the gradient step used in these notes trains toward, and why.',
    ],
)
