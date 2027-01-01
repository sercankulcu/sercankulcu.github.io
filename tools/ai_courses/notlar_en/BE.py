# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 28 lecture notes, Information Retrieval and Recommender Systems: the inverted index, ranking metrics and collaborative filtering, with examples.',
    lead=('Type two words into a search box and the answer comes back in milliseconds, even though millions of documents lie '
          'behind it and reading them one by one would be out of the question. A video platform, meanwhile, suggests what '
          'to watch next without our typing anything at all. Both systems produce a ranked list, and the hard part is '
          'getting the first few entries right. These notes introduce the course and work through its three core ideas '
          'with small examples you can compute by hand: the inverted index that makes finding documents fast, the ranking '
          'metrics that measure the quality of a list, and collaborative filtering, which makes recommendations from past '
          'behavior.'),
    ciktilar=[
        ('Inverted index', 'Build the inverted index of a small collection and answer a two-term Boolean query by '
                           'intersecting postings lists.'),
        ('Scoring', 'Score and rank documents using term frequency and inverse document frequency.'),
        ('Ranking metrics', 'Compute P@k, recall, AP and NDCG for a ranked list by hand.'),
        ('Recommendation', 'Make a neighborhood-based prediction from a user-item rating table, and carry out one gradient '
                           'step of matrix factorization.'),
        ('Where the course fits', 'Explain what sets information retrieval apart from data mining, natural language '
                                'processing, machine learning and social network analysis.'),
    ],
    giris=[
        'Information retrieval starts from a collection of documents and a need in the user\'s mind. That need is usually '
        'expressed as a query of a few words, and it is often ambiguous: does someone typing "jaguar" want the animal or '
        'the car? The system therefore does not produce "the right answer" but an ordering that places the documents most '
        'likely to be relevant at the top. Success is measured by how near the top the relevant documents appear.',
        'The first half of the course deals with the two parts of this problem. <strong>Speed</strong>: an inverted index '
        'is built so that the system can go straight to the documents containing the query terms without scanning millions '
        'of others. <strong>Order</strong>: the documents found are scored (TF-IDF and BM25, both explained below) and sorted by estimated '
        'relevance. In the second half the query disappears, and a recommender system tries to predict what a user will '
        'want from past behavior.',
        ('h3', 'Why this is not a machine learning course'),
        'In machine learning, success mostly means predicting individual examples correctly. Here what matters is not each '
        'individual prediction but the order of the list, since a user looks at the first three results and never at the '
        'hundredth. That is why rank-aware metrics take the place of accuracy. Learning methods do appear in the course '
        '(learning to rank, matrix factorization), but what defines the problem is the need to produce a ranked list.',
    ],
    cekirdek=[
        dict(baslik='The inverted index and scoring', govde=[
            'Reading every document from beginning to end for each query is not feasible. An <em>inverted index</em> works '
            'like the index at the back of a book: for every term in the vocabulary it keeps a sorted list of the documents '
            'that contain it, called the <em>postings list</em>. When a query arrives, only the lists for the query terms '
            'need to be consulted.',
            ('tanim', 'Boolean query and list intersection', '<p>For the query "A <em>and</em> B", the two postings lists '
             'are walked through together. Whichever pointer is at the smaller document number moves forward, and when the '
             'numbers match, that document goes into the result. The number of steps is at most the combined length of the two '
             'lists; the rest of the collection is never scanned.</p>'),
            ('ornek', 'An index of four documents', '<p>Take four short documents: '
             '<span class="m">D1</span> = "cat drinks milk, loves milk"; <span class="m">D2</span> = "dog eats bone"; '
             '<span class="m">D3</span> = "cat plays with dog"; <span class="m">D4</span> = "cat likes milk and fish". '
             'The query is "cat milk".</p>'
             '<ol class="nt-steps">'
             '<li><strong>Index.</strong> cat → <span class="m">{1, 3, 4}</span>; milk → '
             '<span class="m">{1, 4}</span>; dog → <span class="m">{2, 3}</span>.</li>'
             '<li><strong>Boolean AND.</strong> Intersect <span class="m">{1, 3, 4}</span> with '
             '<span class="m">{1, 4}</span>: 1 = 1, add it; 3 &lt; 4, skip 3; 4 = 4, add it. The result is '
             '<span class="m">{1, 4}</span>.</li>'
             '<li><strong>Inverse document frequency (idf).</strong> There are <span class="m">N = 4</span> documents, and '
             '<span class="m">df</span> is the number of documents that contain the term. Then '
             '<span class="m">idf = log<sub>10</sub>(N / df)</span>, which gives '
             '<span class="m">log<sub>10</sub>(4/3) ≈ 0.125</span> for cat and '
             '<span class="m">log<sub>10</sub>(4/2) ≈ 0.301</span> for milk. The rarer word, "milk", carries more '
             'weight.</li>'
             '<li><strong>Term weight.</strong> The term frequency <span class="m">tf</span> is how many times the term occurs in '
             'that document. <span class="m">w = (1 + log<sub>10</sub> tf) · idf</span>. '
             '"Milk" appears twice in D1, giving <span class="m">1 + log<sub>10</sub> 2 ≈ 1.301</span>.</li>'
             '<li><strong>Scores.</strong> A document\'s score is the sum of the weights of the query terms in it; this is '
             'TF-IDF scoring. D1: <span class="m">0.125 · 1 + 0.301 · 1.301 ≈ 0.517</span>; '
             'D4: <span class="m">0.125 + 0.301 ≈ 0.426</span>; D3 (cat only): <span class="m">0.125</span>; '
             'D2: <span class="m">0</span>.</li></ol>'
             '<p>The ranking is D1, D4, D3, D2. The Boolean query treated D1 and D4 as equals, but scoring puts D1 first '
             'because it mentions "milk" more often. D2 contains none of the query terms, so the postings lists never '
             'even touch it.</p>'),
            'Real systems follow the same two steps: the inverted index narrows down the candidates very quickly, and '
            'scoring ranks them. BM25 is a probabilistic version of this scoring that saturates term frequency (so a '
            'repeated term\'s contribution cannot grow without limit) and corrects for document length, but it rests on the '
            'same skeleton as the sum above.',
            'Web search has one more clue besides the text: which pages link to which. The '
            '<a href="Chapter_28_PageRank_Simulator.html">PageRank simulator</a> follows a random surfer and shows where '
            'they end up spending most of their time.',
            ('hata', '<p>Assuming that every word carries the same weight. A term that appears in every document of the '
             'collection has <span class="m">idf = log<sub>10</sub>(N/N) = 0</span> and does nothing to distinguish '
             'documents. If some word had appeared in all of the example documents, adding it to the query would not have '
             'changed the ranking at all. Removing words such as "the" and "a" (stop words) is the practical consequence of '
             'this observation.</p>'),
        ]),
        dict(baslik='Evaluating a ranking', govde=[
            'How do we know whether a search system is good? We need a set of queries, a set of documents and human '
            'judgments of whether each document is relevant; the Cranfield collection is the classic example of this '
            'approach. The system returns a ranked list for each query, and a metric compares that list with the judgments. '
            'Because order matters, the precision (how much of what was retrieved is relevant) and recall (how much of what is relevant '
            'was retrieved) of <a href="Chapter_03_Machine_Learning.html">machine learning</a> are not enough. We need metrics that give '
            'more weight to the top of the list.',
            ('tanim', 'The main ranking metrics', '<p><strong>P@k</strong>: the fraction of the first <span class="m">k</span> '
             'results that are relevant. <strong>Recall@k</strong>: the fraction of all relevant documents in the collection '
             'that appear in the first <span class="m">k</span>. <strong>AP</strong> (average precision): the P@k values taken '
             'at the rank of each relevant document, summed and divided by the total number of relevant documents in the '
             'collection. <strong>NDCG</strong> (normalized discounted cumulative gain) is used for graded relevance. If the document at '
             'rank <span class="m">i</span> has grade <span class="m">g<sub>i</sub></span>, the gain discounted by position is '
             '<span class="m">DCG = Σ g<sub>i</sub> / log<sub>2</sub>(i + 1)</span>, and NDCG is this value divided by the DCG '
             'of the ideal ranking.</p>'),
            ('ornek', 'Four metrics on one list', '<p>In the first five results for a query, the relevant (1) and '
             'non-relevant (0) documents appear in the order <span class="m">1, 0, 1, 1, 0</span>. The collection contains '
             '4 relevant documents for this query in all.</p>'
             '<ol class="nt-steps">'
             '<li><strong>P@5.</strong> 3 of the 5 results are relevant: <span class="m">3/5 = 0.6</span>.</li>'
             '<li><strong>Recall@5.</strong> 3 of the 4 relevant documents were retrieved: <span class="m">3/4 = 0.75</span>.</li>'
             '<li><strong>AP.</strong> The relevant documents are at ranks 1, 3 and 4, where P@1 = 1/1, P@3 = 2/3 and '
             'P@4 = 3/4. <span class="m">AP = (1 + 0.667 + 0.75) / 4 ≈ 0.604</span>. The divisor is 4, not 3, because the '
             'relevant document that was never retrieved pulls the score down.</li>'
             '<li><strong>NDCG@5.</strong> Suppose the graded judgments (3 for highly relevant, 0 for irrelevant) are '
             '<span class="m">3, 0, 2, 3, 0</span> in order, and the relevant document that was not retrieved has grade 1. Then '
             '<span class="m">DCG = 3/1 + 0/1.585 + 2/2 + 3/2.322 + 0/2.585 ≈ 3 + 0 + 1 + 1.292 + 0 ≈ 5.29</span>. '
             'The ideal order is <span class="m">3, 3, 2, 1, 0</span>, giving '
             '<span class="m">3 + 1.893 + 1 + 0.431 + 0 ≈ 6.32</span>, so '
             '<span class="m">NDCG ≈ 5.29 / 6.32 ≈ 0.84</span>.</li></ol>'
             '<p>(The judgments in the last step are illustrative; the logarithm is base 2 and the gain is the grade itself. '
             'Some sources define the gain as <span class="m">2<sup>g</sup> − 1</span> instead.)</p>'),
            'A metric computed on a single query is noisy, so values are averaged over tens or hundreds of queries; the mean '
            'of AP is called MAP. When only the position of the first relevant result matters (as in "I just want one '
            'answer"), the reciprocal rank is used instead: if the first relevant document is at rank 2, the query scores '
            '1/2. Its mean over all queries is called MRR.',
            ('hata', '<p>Forgetting that P@k ignores the order within the first k results. Whether the only two relevant documents '
             'sit at ranks 1 and 2 or at ranks 4 and 5, P@5 = 0.4 either way. AP gives <span class="m">(1 + 1)/2 = 1</span> '
             'in the first case and <span class="m">(1/4 + 2/5)/2 = 0.325</span> in the second, so it captures the '
             'difference.</p>'),
        ]),
        dict(baslik='Collaborative filtering and matrix factorization', govde=[
            'A recommender system has no query. What it has instead are the ratings users have given to items (or their '
            'views or clicks), arranged in a user × item table in which most cells are empty. <em>Collaborative '
            'filtering</em> rests on a single assumption: users whose tastes were similar in the past will have similar '
            'tastes in the future. There are two common ways to fill an empty cell: average the ratings of similar users '
            '(the neighborhood-based approach), or decompose the table into latent factors (matrix factorization).',
            ('ornek', 'A neighborhood-based prediction', '<p>Three users rate four items (i1–i4): A = '
             '<span class="m">(5, 4, ?, 1)</span>, B = <span class="m">(5, 5, 4, 1)</span>, C = '
             '<span class="m">(1, 2, 5, 4)</span>. We want to predict the rating A would give to i3.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Common items.</strong> All three users have rated i1, i2 and i4: '
             '<span class="m">A = (5, 4, 1)</span>, <span class="m">B = (5, 5, 1)</span>, '
             '<span class="m">C = (1, 2, 4)</span>.</li>'
             '<li><strong>Cosine similarity of A and B.</strong> Divide the dot product of the two vectors by the product of their '
             'lengths; the closer the value is to 1, the more the vectors point the same way. <span class="m">(25 + 20 + 1) / (√42 · √51) = 46 / '
             '(6.481 · 7.141) ≈ 0.994</span>.</li>'
             '<li><strong>Cosine similarity of A and C.</strong> <span class="m">(5 + 8 + 4) / (√42 · √21) = 17 / '
             '(6.481 · 4.583) ≈ 0.572</span>.</li>'
             '<li><strong>Weighted average.</strong> B rated i3 a 4 and C rated it a 5: '
             '<span class="m">(0.994 · 4 + 0.572 · 5) / (0.994 + 0.572) ≈ 4.37</span>.</li></ol>'
             '<p>Item i3 would be recommended to A with a high predicted rating. The prediction lies closer to B\'s rating '
             'because B is more similar to A.</p>'),
            ('hata', '<p>Forgetting that cosine similarity on raw ratings makes all users look alike. In the example, A and '
             'C have opposite tastes yet still come out 0.57 similar, simply because every rating is positive. In practice '
             'each user\'s mean rating is subtracted first (Pearson correlation, or centered cosine), so that what gets '
             'compared is whether a rating is above or below that user\'s own average.</p>'),
            ('h3', 'Matrix factorization'),
            'In matrix factorization every user is given a vector <span class="m">p<sub>u</sub></span> and every item a '
            'vector <span class="m">q<sub>i</sub></span> of latent factors, such as "amount of action" or "sentimentality". '
            'The prediction is the dot product <span class="m">r̂ = p<sub>u</sub> · q<sub>i</sub></span>. The vectors are '
            'learned by minimizing the squared error on the known ratings. This idea, which came to prominence in the '
            'Netflix Prize competition that began in 2006, is trained with gradient descent (small steps in the direction that '
            'reduces the error), just as in a machine learning course.',
            ('ornek', 'One gradient step', '<p>Take the user vector <span class="m">p = (1, 0.5)</span>, the item vector '
             '<span class="m">q = (2, 1)</span>, the true rating <span class="m">r = 4</span> and the learning rate '
             '<span class="m">η = 0.1</span>, with no regularization.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Prediction.</strong> <span class="m">r̂ = 1 · 2 + 0.5 · 1 = 2.5</span>, so the error is '
             '<span class="m">e = r − r̂ = 1.5</span>.</li>'
             '<li><strong>Update.</strong> <span class="m">p ← p + η e q = (1 + 0.3, 0.5 + 0.15) = (1.3, 0.65)</span>; '
             '<span class="m">q ← q + η e p = (2 + 0.15, 1 + 0.075) = (2.15, 1.075)</span> (both computed from the old '
             'values).</li>'
             '<li><strong>New prediction.</strong> <span class="m">1.3 · 2.15 + 0.65 · 1.075 ≈ 3.49</span>, so the error has '
             'dropped from 1.5 to 0.51.</li></ol>'),
            'This step is repeated many times over all the known ratings. Once training is finished, the prediction for an '
            'empty cell is again a dot product; the items are sorted by predicted rating and the top few are shown as '
            'recommendations. A new user or item with no ratings has no learned vector, which is known as the cold-start '
            'problem.',
        ]),
    ],
    ozet=[
        'Information retrieval and recommender systems produce a ranked list rather than a single answer, and success '
        'depends on how near the top the relevant documents appear.',
        'The inverted index maps each term to the documents that contain it. Boolean queries are answered by intersecting '
        'lists, and ranking uses a TF-IDF or BM25 score.',
        'A term\'s weight rises with its frequency in the document and falls with how common it is in the collection: '
        '<span class="m">idf = log(N/df)</span>.',
        'P@k, recall, AP and NDCG measure the quality of a ranked list; AP and NDCG take rank into account, while P@k does '
        'not.',
        'Collaborative filtering fills empty cells using similar users or latent factors (matrix factorization); a user or '
        'item with no history leads to the cold-start problem.',
    ],
    sorular=[
        ('The postings list of "tree" is <span class="m">{2, 5, 9, 14}</span> and that of "forest" is '
         '<span class="m">{1, 2, 9, 10, 14, 20}</span>. What is the result of "tree AND forest"?',
         'Intersect the lists: compare 2 with 1 and skip 1; 2 = 2 (add); 5 &lt; 9, skip 5; 9 = 9 (add); 14 &gt; 10, skip '
         '10; 14 = 14 (add). The result is <span class="m">{2, 9, 14}</span>.'),
        ('In a collection of <span class="m">N = 1000</span> documents, one term appears in 10 documents and another in all '
         '1000. Compute the inverse document frequency of each (log base 10). What do the results show?',
         '<span class="m">log<sub>10</sub>(1000/10) = log<sub>10</sub> 100 = 2</span> and '
         '<span class="m">log<sub>10</sub>(1000/1000) = 0</span>. A term that appears in every document cannot tell '
         'documents apart, so it contributes nothing to the ranking.'),
        ('The relevance judgments of a list are, in order, <span class="m">0, 1, 1, 0, 1</span>, and the collection holds 3 '
         'relevant documents in all. Find P@5, AP and the reciprocal rank.',
         'P@5 = 3/5 = 0.6. The relevant documents are at ranks 2, 3 and 5, with P@2 = 1/2, P@3 = 2/3 and P@5 = 3/5, so '
         '<span class="m">AP = (0.5 + 0.667 + 0.6) / 3 ≈ 0.589</span>. The first relevant document is at rank 2, so the '
         'reciprocal rank is 1/2.'),
        ('With graded judgments, a system returns the order <span class="m">2, 0, 1</span>, while the ideal order is '
         '<span class="m">2, 1, 0</span>. What is NDCG@3? (gain = grade, log base 2)',
         '<span class="m">DCG = 2/1 + 0/1.585 + 1/2 = 2.5</span>. '
         '<span class="m">IDCG = 2/1 + 1/1.585 + 0 ≈ 2.631</span>. <span class="m">NDCG ≈ 2.5/2.631 ≈ 0.95</span>.'),
        ('In matrix factorization, <span class="m">p = (1, 1)</span>, <span class="m">q = (2, 1)</span>, the true rating is 5 '
         'and <span class="m">η = 0.1</span>. What is the prediction after one gradient step?',
         'The initial prediction is <span class="m">3</span> and the error is <span class="m">2</span>. '
         '<span class="m">p ← (1 + 0.4, 1 + 0.2) = (1.4, 1.2)</span>, <span class="m">q ← (2 + 0.2, 1 + 0.2) = (2.2, 1.2)</span>. '
         'The new prediction is <span class="m">1.4 · 2.2 + 1.2 · 1.2 = 3.08 + 1.44 = 4.52</span>.'),
        ('Why can collaborative filtering not make good recommendations to someone who has just joined a new movie site? '
         'What can be done about it?',
         'The user has no ratings yet, so neither similar users nor a latent vector can be found (the cold-start problem). '
         'Options include asking for a few favorite genres or movies at sign-up, switching to content-based recommendation '
         '(using movie features), showing popular items at first, and moving to the collaborative model as behavior '
         'accumulates.'),
    ],
    ileri=[
        'C. D. Manning, P. Raghavan and H. Schütze, <em>Introduction to Information Retrieval</em> (2008): a textbook '
        'treatment of the inverted index, scoring and evaluation, freely available on the authors\' website.',
        'C. C. Aggarwal, <em>Recommender Systems: The Textbook</em> (2016): brings neighborhood methods, matrix '
        'factorization and evaluation together in a single book.',
        'Y. Koren, R. Bell and C. Volinsky, "Matrix Factorization Techniques for Recommender Systems" (2009): a short '
        'article explaining what objective the gradient step in these notes optimizes, and why.',
    ],
)
