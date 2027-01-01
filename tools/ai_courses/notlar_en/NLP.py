# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 6 lecture notes, Natural Language Processing and Text Mining: tokenization and TF-IDF, n-gram language models and smoothing.',
    lead=('An online store receives thousands of product reviews a day, and the negative ones need to reach customer '
          'service straight away. Nobody can read them all, and to a computer a review is just a string of characters. '
          'Natural language processing shows how to turn that string into numbers and then reason about those numbers '
          'with probability. These notes introduce the course and work through its three core ideas with small examples '
          'you can compute by hand: turning text into vectors, predicting the next word, and classifying text.'),
    ciktilar=[
        ('Quantifying text', 'Split a text into tokens, compute bag-of-words and TF-IDF vectors by hand, and find the '
                             'cosine similarity between two documents.'),
        ('Language model', 'Estimate bigram probabilities by counting a corpus, and compute the probability and '
                           'perplexity of a sentence.'),
        ('Smoothing', 'Explain why unseen n-grams receive zero probability, and apply add-one smoothing.'),
        ('Text classification', 'Classify a short text with naive Bayes, and describe the limits of the bag-of-words '
                                'assumption.'),
        ('Where the course fits', 'Explain how natural language processing differs from speech recognition, information '
                                'retrieval, data mining and generative models.'),
    ],
    giris=[
        'In machine learning the examples are usually numbers, such as the floor area of a house or a patient\'s blood '
        'pressure. Language is different. "The film was very good" is not a measurement but a sequence of symbols of '
        'variable length. The vocabulary keeps growing, word order changes meaning ("Ann saw Bob" and "Bob saw Ann" use '
        'the same words to say different things), and the same idea can be expressed in countless ways. The course '
        'therefore asks a two-part question: <em>how do we turn text into numbers a machine can work with, and which '
        'properties of language can those numbers capture?</em>',
        'The answer comes in three layers. The first is <em>text preprocessing</em>: cutting the text into pieces and '
        'reducing words to a standard form. The second is <em>representation</em>: turning those pieces into numbers, '
        'whether word counts, TF-IDF weights or embedding vectors (lists of numbers that lie close together for words '
        'with similar meanings). The third is <em>modeling</em>: building a language '
        'model, a classifier or a transformer (a deep network built on self-attention, see '
        '<a href="Chapter_05_Deep_Learning.html">Chapter 5</a>) on top of the numbers. The three core sections below cover the classic '
        'versions of these layers, which can be traced by hand; transformers apply the same ideas on a far larger scale.',
        ('h3', 'Why does Turkish need special attention?'),
        'In English, words are mostly separated by spaces and appear in only a few forms (<em>book, books</em>). Turkish '
        'is agglutinative: the root <em>kitap</em> ("book") gives rise to hundreds of forms such as '
        '<em>kitaplarımızdan</em> ("from our books"), and a word count treats each of them as a separate "word". For '
        'Turkish, then, tokenization and morphological analysis are distinct steps that must come before counting. The '
        'Turkish examples throughout the course keep this difference in view.',
    ],
    cekirdek=[
        dict(baslik='Turning text into numbers: tokenization and TF-IDF', govde=[
            'The first task is to split the text into <em>tokens</em>. Splitting on spaces is not enough: punctuation '
            'clings to words, a token like "Ankara\'da" combines a root and a suffix, and capitalization turns one word into '
            'two. Tokenization is therefore followed by <em>normalization</em>, which means lowercasing, removing '
            'punctuation and, where needed, stemming. For Turkish there is an extra step of splitting words into roots and '
            'suffixes (morphological analysis).',
            ('tablo', ['Word', 'Analysis', 'Meaning'],
             [['evlerimizden', 'ev + ler + imiz + den', 'house, plural, "our", ablative (from)'],
              ['kitaplarımızdan', 'kitap + lar + ımız + dan', 'book, plural, "our", ablative (from)'],
              ['gidemedim', 'git + eme + di + m', 'go, inability-negation, past, "I"']]),
            'Below, a <em>document</em> is a single text, such as one review or one news story, and the <em>corpus</em> is '
            'the whole collection of documents. '
            'The simplest way to turn a text into a vector is the <strong>bag of words</strong>: for each word in the '
            'vocabulary we record how often it appears in the document, ignoring order. Raw counts have a weakness, though. '
            'Words that appear everywhere, like "film" and "very", get large values, while the words that actually '
            'distinguish one document from another tend to be rarer. TF-IDF corrects for this.',
            ('tanim', 'TF-IDF', '<span class="m">tf-idf(t, d) = tf(t, d) × idf(t)</span>, where '
             '<span class="m">tf(t, d)</span> is the number of times term <span class="m">t</span> occurs in document '
             '<span class="m">d</span>, <span class="m">idf(t) = log<sub>10</sub>(N / df(t))</span>, <span class="m">N</span> '
             'is the number of documents, and <span class="m">df(t)</span> is the number of documents that contain the term. '
             '(Textbooks differ on the base of the logarithm and on smoothing variants, but only the choice of base is '
             'guaranteed to leave the ranking of the results unchanged.)'),
            ('ornek', 'TF-IDF and cosine in a three-document corpus', '<p>Take the corpus '
             '<span class="m">D1 = "film very good"</span>, <span class="m">D2 = "film very bad"</span>, '
             '<span class="m">D3 = "good good music"</span>, so the number of documents is <span class="m">N = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Document frequency.</strong> film, very and good have <span class="m">df = 2</span>; bad and music have '
             '<span class="m">df = 1</span>.</li>'
             '<li><strong>IDF.</strong> <span class="m">log<sub>10</sub>(3/2) ≈ 0.176</span> for film, very and good; '
             '<span class="m">log<sub>10</sub>(3/1) ≈ 0.477</span> for bad and music.</li>'
             '<li><strong>D1 vector.</strong> Each term appears once, giving film 0.176, very 0.176 and good 0.176, with '
             'length <span class="m">√3 · 0.176 ≈ 0.305</span>.</li>'
             '<li><strong>D2 vector.</strong> film 0.176, very 0.176 and bad 0.477, with length '
             '<span class="m">√(0.031 + 0.031 + 0.228) ≈ 0.538</span>.</li>'
             '<li><strong>Cosine similarity.</strong> The shared terms are film and very, so the dot product is '
             '<span class="m">0.176<sup>2</sup> + 0.176<sup>2</sup> ≈ 0.062</span> and '
             '<span class="m">cos(D1, D2) = 0.062 / (0.305 · 0.538) ≈ 0.38</span>.</li>'
             '<li><strong>Comparison.</strong> With raw counts, the cosine of the same two documents would be '
             '<span class="m">2 / (√3 · √3) ≈ 0.67</span>. Because TF-IDF reduces the weight of words that are shared but '
             'not distinctive, the similarity falls from 0.67 to 0.38. D2 and D3 have no words in common, so their cosine is 0.</li></ol>'
             '<p>In D3, "good" appears twice, so its TF-IDF is <span class="m">2 · 0.176 ≈ 0.352</span>, while "music" gets '
             '<span class="m">0.477</span>: the weight reflects both frequency and rarity.</p>'),
            'Cosine similarity is the cosine of the angle between two vectors: their dot product divided by the product of '
            'their lengths, <span class="m">cos(a, b) = a · b / (|a| |b|)</span>. Since it does not depend on vector length, '
            'it compares long and short documents fairly. The information retrieval course (<a href="Chapter_28_Information_Retrieval_and_'
            'Recommender_Systems.html">Information Retrieval</a>) uses the same vector-space idea to measure how similar a '
            'query is to a document, and embeddings replace count vectors with dense vectors that carry meaning.',
            ('hata', '<p>Assuming that lowercasing works the same way in every language. In many programming languages the '
             'default conversion maps <span class="m">I → i</span>, but the correct Turkish rule is <span class="m">I → ı</span> and '
             '<span class="m">İ → i</span>. Under the default conversion the word "IŞIK" ("light") becomes "işik", which '
             'no dictionary will find. Turkish text needs locale-aware lowercasing or a custom mapping.</p>'),
        ]),
        dict(baslik='Language models: n-grams and smoothing', govde=[
            'A <strong>language model</strong> assigns probabilities to sequences of words. After "the weather today is '
            'very", a word like "nice" is far more likely than "plate", and a language model expresses that intuition as a '
            'number. By the chain rule, the probability of a sequence factors into a product of conditional probabilities: '
            '<span class="m">P(w<sub>1</sub>…w<sub>n</sub>) = Π P(w<sub>i</sub> | w<sub>1</sub>…w<sub>i−1</sub>)</span> '
            '(Π is the product sign). Since we cannot count every possible history, an <strong>n-gram</strong> model looks only at the last few words. '
            'A bigram model uses <span class="m">P(w<sub>i</sub> | w<sub>i−1</sub>)</span>.',
            ('tanim', 'Bigram probability (maximum likelihood)', '<span class="m">P(b | a) = count(a b) / count(a)</span>, the '
             'fraction of occurrences of <span class="m">a</span> that are followed by <span class="m">b</span>. Maximum '
             'likelihood means choosing the value that makes the corpus we have most probable, which here is the ratio of '
             'counts. A sentence-start '
             'marker <span class="m">&lt;s&gt;</span> and a sentence-end marker <span class="m">&lt;/s&gt;</span> are added.'),
            'The quality of the model is measured by its <strong>perplexity</strong>. If the model predicted '
            '<span class="m">n</span> words and gave the sentence probability <span class="m">P</span>, then '
            '<span class="m">PP = P<sup>−1/n</sup></span>. The higher the probabilities it gives to the words, the lower '
            'the perplexity.',
            ('ornek', 'Bigram probabilities and perplexity', '<p>Consider a corpus of three sentences (Turkish words, with '
             'glosses in brackets): '
             '<span class="m">&lt;s&gt; ben kitap okurum &lt;/s&gt;</span> (I read books), '
             '<span class="m">&lt;s&gt; ben film izlerim &lt;/s&gt;</span> (I watch films), '
             '<span class="m">&lt;s&gt; sen kitap okursun &lt;/s&gt;</span> (you read books).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Counts.</strong> <span class="m">&lt;s&gt;</span> appears 3 times, "ben" 2 times, "kitap" 2 times '
             'and "okurum" once.</li>'
             '<li><strong>Probabilities.</strong> <span class="m">P(ben | &lt;s&gt;) = 2/3</span>, '
             '<span class="m">P(kitap | ben) = 1/2</span>, <span class="m">P(okurum | kitap) = 1/2</span> and '
             '<span class="m">P(&lt;/s&gt; | okurum) = 1</span>.</li>'
             '<li><strong>Sentence probability.</strong> <span class="m">P("ben kitap okurum") = 2/3 · 1/2 · 1/2 · 1 = 1/6 '
             '≈ 0.167</span>.</li>'
             '<li><strong>Perplexity.</strong> We multiplied four probabilities, so four words (counting &lt;/s&gt;) were '
             'predicted, and <span class="m">PP = (1/6)<sup>−1/4</sup> = 6<sup>1/4</sup> ≈ 1.57</span>. On average the '
             'model is as uncertain at each step as if it were choosing among about 1.57 options; lower is better.</li>'
             '<li><strong>Unseen bigram.</strong> No sentence in the corpus starts with "kitap", so '
             '<span class="m">P(kitap | &lt;s&gt;) = 0/3 = 0</span>. A single zero factor makes the whole product zero, so even '
             '"kitap okurum" gets zero probability, although it is correct, everyday Turkish for "I read books" (the '
             'pronoun "ben" can be left out).</li></ol>'),
            'The cure for zero probabilities is <strong>smoothing</strong>. Its simplest form is add-one (Laplace) '
            'smoothing, which adds 1 to every bigram count and increases the denominator by the vocabulary size '
            '<span class="m">V</span>: <span class="m">P(b | a) = (count(a b) + 1) / (count(a) + V)</span>.',
            ('ornek', 'Add-one smoothing', '<p>In the same corpus the vocabulary size is '
             '<span class="m">V = 8</span> (ben, kitap, okurum, film, izlerim, sen, okursun, &lt;/s&gt;). '
             '<span class="m">&lt;s&gt;</span> is not counted because it never follows another word.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Seen bigram.</strong> <span class="m">P(kitap | ben) = (1 + 1) / (2 + 8) = 0.2</span>, '
             'down from 0.5 before smoothing.</li>'
             '<li><strong>Unseen bigram.</strong> <span class="m">P(kitap | &lt;s&gt;) = (0 + 1) / (3 + 8) ≈ 0.091</span>, which '
             'is no longer zero.</li>'
             '<li><strong>New sentence.</strong> For "kitap okurum" we get '
             '<span class="m">P(kitap | &lt;s&gt;) ≈ 0.091</span>, '
             '<span class="m">P(okurum | kitap) = (1+1)/(2+8) = 0.2</span> and '
             '<span class="m">P(&lt;/s&gt; | okurum) = (1+1)/(1+8) ≈ 0.222</span>. The product is '
             '<span class="m">≈ 0.00404</span>. Three words were predicted, so the perplexity is '
             '<span class="m">0.00404<sup>−1/3</sup> ≈ 6.28</span>.</li>'
             '<li><strong>The cost.</strong> Smoothing also changes the probability of sentences we have seen: for '
             '"ben kitap okurum" it drops from 1/6 to about 0.0024, and the perplexity rises from 1.57 to 4.51. '
             'Whatever probability mass is reserved for unseen events has to be taken from the seen ones.</li></ol>'
             '<p>The cost is high in real corpora too. The vocabulary runs to tens of thousands of words, most possible '
             'bigrams never occur, and add-one smoothing sets aside far too much probability for them. N-gram models '
             'therefore use more careful methods such as Kneser-Ney smoothing.</p>'),
            'Transformers and large language models answer the same question: how likely is the next word? The '
            'difference is that the history is not limited to the last word or two, and the probabilities are computed by '
            'a neural network rather than by counting (<a href="Chapter_05_Deep_Learning.html">Deep '
            'Learning</a>). Perplexity is still the standard measure of a language model\'s quality.',
            ('hata', '<p>Comparing the perplexity of models with different vocabularies, or evaluating a model on the '
             'sentences it was trained on. A model with a small vocabulary has fewer options to choose from and so looks better than it is, and the score on training sentences '
             'says nothing about real performance. Perplexity should be measured on a held-out test corpus with the same '
             'vocabulary.</p>'),
        ]),
        dict(baslik='Text classification: naive Bayes', govde=[
            'Text classification assigns a class to a document, such as positive/negative, spam/normal or sports/economy. '
            'A classic and surprisingly effective method is <strong>naive Bayes</strong>. By Bayes\' rule, for a document '
            '<span class="m">d</span> we have <span class="m">P(c | d) ∝ P(c) · P(d | c)</span>, where '
            '∝ means "is proportional to" and <span class="m">c</span> is a class. The "naive" assumption '
            'is that, given the class, the words of the document are independent of one another: '
            '<span class="m">P(d | c) = Π P(w<sub>i</sub> | c)</span>. This is simply the bag-of-words idea expressed in '
            'terms of probability. (Bayes\' rule and conditional probability are covered in '
            '<a href="Chapter_32_Probability_and_Statistics.html">Probability and Statistics</a>.)',
            ('tanim', 'Multinomial naive Bayes with add-one smoothing', '<p><span class="m">P(c) = number of documents in class '
             'c / total number of documents</span> and <span class="m">P(w | c) = (count of w in class c + 1) / '
             '(total number of words in class c + V)</span>. The predicted class is the one that maximizes '
             '<span class="m">P(c) · Π P(w<sub>i</sub> | c)</span>.</p>'),
            ('ornek', 'A sentiment classifier on short reviews', '<p>The training corpus has five reviews. Positive: '
             '<span class="m">"very good film"</span>, <span class="m">"good good"</span>. '
             'Negative: <span class="m">"bad film"</span>, <span class="m">"very bad"</span>, '
             '<span class="m">"bad bad film"</span>. The vocabulary has <span class="m">V = 4</span> words '
             '(very, good, film, bad), and the test review is <span class="m">"good film"</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Priors</strong> (the probabilities before looking at the review). <span class="m">P(positive) = 2/5</span> and '
             '<span class="m">P(negative) = 3/5</span>.</li>'
             '<li><strong>Word counts.</strong> The positive class contains 5 words in total: good 3, very 1, film 1. '
             'The negative class contains 7: bad 4, film 2, very 1.</li>'
             '<li><strong>Positive likelihoods.</strong> <span class="m">P(good | positive) = (3+1)/(5+4) = 4/9</span> and '
             '<span class="m">P(film | positive) = (1+1)/9 = 2/9</span>.</li>'
             '<li><strong>Negative likelihoods.</strong> <span class="m">P(good | negative) = (0+1)/(7+4) = 1/11</span> and '
             '<span class="m">P(film | negative) = (2+1)/11 = 3/11</span>.</li>'
             '<li><strong>Scores.</strong> Positive: <span class="m">2/5 · 4/9 · 2/9 ≈ 0.0395</span>. '
             'Negative: <span class="m">3/5 · 1/11 · 3/11 ≈ 0.0149</span>.</li>'
             '<li><strong>Decision.</strong> After normalizing, <span class="m">P(positive | d) = 0.0395 / (0.0395 + 0.0149) '
             '≈ 0.73</span>. Even though the negative class has the higher prior, the positive word "good" tips the '
             'decision towards positive.</li></ol>'
             '<p>For the review "good bad" the scores are 0.0198 (positive) and 0.0248 (negative), or probabilities of '
             'about 0.44 and 0.56. Faced with a mixed review, the model is unsure and chooses negative by a narrow margin.</p>'),
            'Smoothing is needed here as well. The word "good" never appears in the negative class, so without smoothing '
            'we would have <span class="m">P(good | negative) = 0</span>, and any review containing "good" would score zero for the '
            'negative class no matter what else it said. In long documents many small probabilities are multiplied '
            'together, so to avoid underflow we add their logarithms instead. The classifier is evaluated with accuracy, '
            'precision, recall and F1 (<a href="Chapter_03_Machine_Learning.html">Machine Learning</a>).',
            ('hata', '<p>Forgetting that a bag of words is blind to both word order and negation. In the review "the film '
             'is not good", the model counts "good" as positive evidence, and "not" on its own is weak evidence. Possible '
             'remedies are marking negation ("good_NOT"), adding bigram features, or switching to transformer models that '
             'take context into account.</p>'),
        ]),
    ],
    ozet=[
        'Natural language processing first splits text into tokens and normalizes it, then turns it into numbers; for an '
        'agglutinative language like Turkish, root-and-suffix analysis is a separate step.',
        'A bag of words records counts, whereas TF-IDF gives high weight to words that are frequent in a document but rare '
        'in the corpus; documents are compared as vectors using cosine similarity.',
        'A language model assigns probabilities to word sequences; a bigram probability is the ratio '
        '<span class="m">count(a b) / count(a)</span>, and model quality is measured by perplexity.',
        'Unseen n-grams receive zero probability. Smoothing methods such as add-one fix this, but they take probability '
        'mass away from seen events.',
        'Naive Bayes classifies a document by assuming that words are independent given the class; it is fast, but blind '
        'to word order and negation.',
    ],
    sorular=[
        ('"Kitaplarımızdan" takes three words in English ("from our books"). Why does a tokenizer that splits on spaces '
         'cause problems with Turkish text?',
         'In Turkish, suffixes attach directly to the word, so "kitaplarımızdan" becomes a single token, and "kitap", '
         '"kitaplar" and "kitaplarımız" are counted as different words. The vocabulary balloons, each form remains rare, '
         'and the statistics for a single root are spread thin. Morphological analysis or subword tokenization solves this.'),
        ('In a corpus of 100 documents, the word "model" occurs in 10 documents and the word "and" in all 100. If each '
         'occurs 3 times in a given document, what are their TF-IDF values (using a base-10 logarithm)?',
         'idf(model) = log<sub>10</sub>(100/10) = 1, so TF-IDF = 3 · 1 = 3. '
         'idf(and) = log<sub>10</sub>(100/100) = 0, so TF-IDF = 3 · 0 = 0. A word that occurs in every document '
         'distinguishes nothing, so its weight is zero.'),
        ('In a corpus the word "ben" occurs 4 times; it is followed by "okurum" 3 times and by "giderim" once. The '
         'vocabulary size is V = 10. What are P(okurum | ben) and P(yüzerim | ben) under maximum likelihood and under '
         'add-one smoothing?',
         'Maximum likelihood: P(okurum | ben) = 3/4 = 0.75 and P(yüzerim | ben) = 0/4 = 0. '
         'Add-one: P(okurum | ben) = (3+1)/(4+10) = 4/14 ≈ 0.286 and P(yüzerim | ben) = (0+1)/14 ≈ 0.071. '
         'The unseen bigram is no longer zero, and the probability of the seen one has gone down.'),
        ('A language model assigns a 4-word test sentence a probability of 0.0016. What is its perplexity? What '
         'probability would each word have had if all words had received the same probability?',
         'PP = (0.0016)<sup>−1/4</sup>. Since 0.2<sup>4</sup> = 0.0016, PP = 1/0.2 = 5. '
         'With equal probabilities, each word would have received 0.2 (that is, 1/5): the model is as uncertain as if '
         'it were choosing among 5 equally likely options at every step.'),
        ('How does the naive Bayes classifier trained on this chapter\'s corpus classify the one-word review "bad"? '
         'Compute the positive and negative probabilities.',
         'Positive score: P(positive) · P(bad | positive) = 2/5 · (0+1)/9 ≈ 0.0444. Negative score: 3/5 · (4+1)/11 ≈ 0.2727. '
         'After normalizing, P(negative | d) = 0.2727 / (0.0444 + 0.2727) ≈ 0.86 and P(positive | d) ≈ 0.14, so the '
         'review is classified as negative.'),
        ('A call center wants to extract customer complaints from recorded calls. Which courses deal with turning the '
         'audio into text, and which with finding the topic of the complaint in that text?',
         'Turning audio into text is the job of speech recognition (<a href="Chapter_19_Speech_and_Audio_Processing.html">'
         'Speech and Audio Processing</a>). Finding the complaint topic in the resulting text (classification, topic '
         'modeling, entity recognition) belongs to natural language processing and text mining. The two work one after '
         'the other: first the audio is turned into text, then the language is analyzed.'),
    ],
    ileri=[
        'D. Jurafsky and J. H. Martin, <em>Speech and Language Processing</em> (3rd ed., online draft): a textbook '
        'treatment of n-gram language models, smoothing, naive Bayes text classification and vector semantics.',
        'J. Eisenstein, <em>Introduction to Natural Language Processing</em> (2019): a modern account that runs from bags '
        'of words to neural networks.',
        'S. Bird, E. Klein and E. Loper, <em>Natural Language Processing with Python</em> (2009): demonstrates '
        'tokenization, classification and other language processing tasks with NLTK code.',
    ],
)
