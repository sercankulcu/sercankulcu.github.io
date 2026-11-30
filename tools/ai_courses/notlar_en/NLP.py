# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 6 lecture notes: the question and core concepts of Natural Language '
             'Processing and Text Mining; tokenization and TF-IDF, n-gram language models and smoothing, text '
             'classification with naive Bayes; worked examples, overlaps and differences with neighboring courses.'),
    lead=('An online store receives thousands of product reviews a day, and the negative ones must reach customer service '
          'at once. Reading them one by one is impossible, and to a computer a review is only a string of characters. '
          'Natural language processing teaches how to turn that string into numbers first, and then to reason about the '
          'numbers with probability. These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand: turning text into vectors, predicting the next word, and classifying text.'),
    ciktilar=[
        ('Quantifying text', 'Split a text into tokens; compute a bag-of-words and TF-IDF vector by hand and find the '
                             'cosine similarity between two documents.'),
        ('Language model', 'Estimate bigram probabilities by counting a corpus, and compute the probability and '
                           'perplexity of a sentence.'),
        ('Smoothing', 'Explain why unseen n-grams get zero probability and apply add-one smoothing.'),
        ('Text classification', 'Classify a short text with naive Bayes; state the limits of the bag-of-words '
                                'assumption.'),
        ('Place of the course', 'State what separates natural language processing from speech recognition, information '
                                'retrieval, data mining and generative models.'),
    ],
    giris=[
        'The examples in machine learning are mostly numbers: the floor area of a house, a patient\'s blood pressure. '
        'Language is not numbers. "The film was very good" is not a measurement but a sequence of symbols of varying '
        'length; the vocabulary grows without bound, order changes meaning ("Ann saw Bob" and "Bob saw Ann" say different '
        'things with the same words), and the same thing can be written in countless ways. The question of the course '
        'is therefore twofold: <em>how do we turn text into numbers a machine can process, and which properties of '
        'language can we capture with those numbers?</em>',
        'The course answers in three layers. The first is <em>text preprocessing</em>: cutting the text into pieces and '
        'bringing words to a normal form. The second is <em>representation</em>: turning the pieces into numbers as word '
        'counts, TF-IDF weights or embedding vectors. The third is <em>modeling</em>: building a language model, a '
        'classifier or a transformer on top of those numbers. The three core sections below work through the classic, '
        'hand-traceable forms of these layers; transformers are the same ideas at a much larger scale.',
        ('h3', 'Why is Turkish a topic of its own?'),
        'In English a word is mostly delimited by spaces and takes few forms (<em>book, books</em>). Turkish is '
        'agglutinative: from the root <em>kitap</em> ("book") hundreds of forms such as <em>kitaplarımızdan</em> ("from '
        'our books") are derived, and in a word count each of them looks like a separate "word". For Turkish, tokenization '
        'and morphological analysis are therefore separate steps to take before counting. The Turkish examples in the '
        'course keep reminding us of this difference.',
    ],
    cekirdek=[
        dict(baslik='Turning text into numbers: tokenization and TF-IDF', govde=[
            'The first job is to split the text into <em>tokens</em>. Splitting on spaces is not enough: punctuation sticks to '
            'words, a token like "Ankara\'da" carries a root and a suffix together, and upper and lower case split the same '
            'word in two. So tokenization is followed by <em>normalization</em>: lowercasing, stripping punctuation and, if '
            'needed, stemming. In Turkish, splitting words into root and suffixes (morphology) is an extra step.',
            ('tablo', ['Word', 'Analysis', 'Meaning'],
             [['evlerimizden', 'ev + ler + imiz + den', 'house, plural, "our", ablative (from)'],
              ['kitaplarımızdan', 'kitap + lar + ımız + dan', 'book, plural, "our", ablative (from)'],
              ['gidemedim', 'git + eme + di + m', 'go, inability-negation, past, "I"']]),
            'The simplest way to turn text into a vector is the <strong>bag of words</strong>: for every word in a vocabulary '
            'we write how many times it occurs in the document and ignore the order. But raw counts have a flaw: words that '
            'occur everywhere, like "film" and "very", get large numbers, while the words that actually tell documents apart '
            'are rarer. TF-IDF corrects this.',
            ('tanim', 'TF-IDF', '<span class="m">tf-idf(t, d) = tf(t, d) × idf(t)</span>, where '
             '<span class="m">tf(t, d)</span> is the count of term <span class="m">t</span> in document '
             '<span class="m">d</span>, <span class="m">idf(t) = log<sub>10</sub>(N / df(t))</span>, <span class="m">N</span> '
             'is the number of documents and <span class="m">df(t)</span> is the number of documents containing the term. '
             '(The base of the logarithm and the smoothing variants differ between books; the ordering of the results stays '
             'the same.)'),
            ('ornek', 'TF-IDF and cosine in a three-document corpus', '<p>Corpus: '
             '<span class="m">D1 = "film very good"</span>, <span class="m">D2 = "film very bad"</span>, '
             '<span class="m">D3 = "good good music"</span>. Number of documents <span class="m">N = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Document frequency.</strong> film, very, good: <span class="m">df = 2</span>; bad, music: '
             '<span class="m">df = 1</span>.</li>'
             '<li><strong>IDF.</strong> <span class="m">log<sub>10</sub>(3/2) ≈ 0.176</span> (film, very, good); '
             '<span class="m">log<sub>10</sub>(3/1) ≈ 0.477</span> (bad, music).</li>'
             '<li><strong>D1 vector.</strong> Each term occurs once: film 0.176; very 0.176; good 0.176; '
             'length <span class="m">√3 · 0.176 ≈ 0.305</span>.</li>'
             '<li><strong>D2 vector.</strong> film 0.176; very 0.176; bad 0.477; length '
             '<span class="m">√(0.031 + 0.031 + 0.228) ≈ 0.538</span>.</li>'
             '<li><strong>Cosine similarity.</strong> The shared terms are film and very: dot product '
             '<span class="m">0.176<sup>2</sup> + 0.176<sup>2</sup> ≈ 0.062</span>; '
             '<span class="m">cos(D1, D2) = 0.062 / (0.305 · 0.538) ≈ 0.38</span>.</li>'
             '<li><strong>Comparison.</strong> With raw counts the cosine of the same two documents is '
             '<span class="m">2 / (√3 · √3) ≈ 0.67</span>. TF-IDF lowers the weight of shared but non-distinctive '
             'words, so the similarity drops from 0.67 to 0.38. D2 and D3 share no word at all: the cosine is 0.</li></ol>'
             '<p>In D3 "good" occurs twice, so its TF-IDF is <span class="m">2 · 0.176 ≈ 0.352</span> and that of "music" '
             'is <span class="m">0.477</span>: count and rarity together set the weight.</p>'),
            'Cosine similarity is the cosine of the angle between two vectors; it does not depend on length, so long and short '
            'documents are compared fairly. The information retrieval course (<a href="Chapter_28_Information_Retrieval_and_'
            'Recommender_Systems.html">Information Retrieval</a>) uses the same vector-space idea for the similarity between a '
            'query and a document; embeddings replace count vectors with dense vectors that carry meaning.',
            ('hata', '<p>Assuming that lowercasing is the same in every language. In many programming languages the default '
             'conversion maps <span class="m">I → i</span>; in Turkish the correct rule is <span class="m">I → ı</span> and '
             '<span class="m">İ → i</span>. The word "IŞIK" ("light") becomes "işik" under the default conversion and '
             'cannot be found in a dictionary. For Turkish text a locale-aware lowercasing or a custom mapping is '
             'used.</p>'),
        ]),
        dict(baslik='Language models: n-grams and smoothing', govde=[
            'A <strong>language model</strong> assigns probabilities to word sequences. After "the weather today is very" a '
            'word like "nice" is far more likely than "plate"; a language model turns this intuition into a number. The '
            'probability of a sequence is split by the chain rule into a product of conditional probabilities: '
            '<span class="m">P(w<sub>1</sub>…w<sub>n</sub>) = Π P(w<sub>i</sub> | w<sub>1</sub>…w<sub>i−1</sub>)</span>. '
            'Counting the whole history is impossible, so an <strong>n-gram</strong> model looks only at the last few words. '
            'A bigram model uses <span class="m">P(w<sub>i</sub> | w<sub>i−1</sub>)</span>.',
            ('tanim', 'Bigram probability (maximum likelihood)', '<span class="m">P(b | a) = count(a b) / count(a)</span>: the '
             'share of times that <span class="m">a</span> is followed by <span class="m">b</span>. Sentence-start '
             '<span class="m">&lt;s&gt;</span> and sentence-end <span class="m">&lt;/s&gt;</span> markers are added.'),
            ('ornek', 'Bigram probabilities and perplexity', '<p>A three-sentence corpus (Turkish words, glossed in '
             'brackets): '
             '<span class="m">&lt;s&gt; ben kitap okurum &lt;/s&gt;</span> (I read books), '
             '<span class="m">&lt;s&gt; ben film izlerim &lt;/s&gt;</span> (I watch films), '
             '<span class="m">&lt;s&gt; sen kitap okursun &lt;/s&gt;</span> (you read books).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Counts.</strong> <span class="m">&lt;s&gt;</span> occurs 3 times, "ben" 2 times, "kitap" 2 times, '
             '"okurum" once.</li>'
             '<li><strong>Probabilities.</strong> <span class="m">P(ben | &lt;s&gt;) = 2/3</span>; '
             '<span class="m">P(kitap | ben) = 1/2</span>; <span class="m">P(okurum | kitap) = 1/2</span>; '
             '<span class="m">P(&lt;/s&gt; | okurum) = 1</span>.</li>'
             '<li><strong>Sentence probability.</strong> <span class="m">P("ben kitap okurum") = 2/3 · 1/2 · 1/2 · 1 = 1/6 '
             '≈ 0.167</span>.</li>'
             '<li><strong>Perplexity.</strong> Four probabilities were multiplied, so four words (including &lt;/s&gt;) were '
             'predicted. <span class="m">PP = (1/6)<sup>−1/4</sup> = 6<sup>1/4</sup> ≈ 1.57</span>. At each step the model '
             'is on average as unsure as if choosing among about 1.57 options; the smaller, the better.</li>'
             '<li><strong>Unseen bigram.</strong> "sen film" is not in the corpus: '
             '<span class="m">P(film | sen) = 0/1 = 0</span>. If one factor of the product is zero, the whole sentence '
             'gets zero probability, even a plausible one like "sen film okurum".</li></ol>'),
            'The remedy for zero probabilities is <strong>smoothing</strong>. The simplest form is add-one (Laplace) '
            'smoothing: 1 is added to every bigram count and the denominator grows by the vocabulary size '
            '<span class="m">V</span>: <span class="m">P(b | a) = (count(a b) + 1) / (count(a) + V)</span>.',
            ('ornek', 'Add-one smoothing', '<p>In the same corpus the vocabulary is '
             '<span class="m">V = 8</span> (ben, kitap, okurum, film, izlerim, sen, okursun, &lt;/s&gt;).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Seen bigram.</strong> <span class="m">P(kitap | ben) = (1 + 1) / (2 + 8) = 0.2</span> '
             '(0.5 before smoothing).</li>'
             '<li><strong>Unseen bigram.</strong> <span class="m">P(film | sen) = (0 + 1) / (1 + 8) ≈ 0.111</span>; '
             'no longer zero.</li>'
             '<li><strong>New sentence.</strong> For "sen film okurum": '
             '<span class="m">P(sen | &lt;s&gt;) = (1+1)/(3+8) ≈ 0.182</span>; '
             '<span class="m">P(film | sen) ≈ 0.111</span>; <span class="m">P(okurum | film) = 1/9 ≈ 0.111</span>; '
             '<span class="m">P(&lt;/s&gt; | okurum) = (1+1)/(1+8) ≈ 0.222</span>. The product is '
             '<span class="m">≈ 0.0005</span>, the perplexity <span class="m">≈ 6.69</span>.</li>'
             '<li><strong>The price.</strong> The same smoothing also changes the probability of a seen sentence: for '
             '"ben kitap okurum" it falls from 1/6 to about 0.0024 and the perplexity rises from 1.57 to 4.51. '
             'Setting aside mass for unseen events takes it from the seen ones.</li></ol>'
             '<p>With a tiny corpus the price is large; with a real corpus V is large, counts are high and the effect '
             'is much milder. In practice finer smoothing methods such as Kneser-Ney are used.</p>'),
            'Transformers and large language models answer the same question: what is the probability of the next word? '
            'The differences are that the history is not limited to the last word or two, and that the probabilities are '
            'computed by a neural network instead of by counting (<a href="Chapter_05_Deep_Learning.html">Deep '
            'Learning</a>). The quality of a language model is still measured by perplexity.',
            ('hata', '<p>Comparing perplexity between models with different vocabularies, or measuring a model on the '
             'sentences it was trained on. A model with a small vocabulary looks easy; the value on training sentences '
             'does not reflect real performance. Perplexity is measured on a held-out test corpus with the same '
             'vocabulary.</p>'),
        ]),
        dict(baslik='Text classification: naive Bayes', govde=[
            'Text classification assigns a class to a document: positive/negative, spam/normal, sports/economy. A classic and '
            'surprisingly strong method is <strong>naive Bayes</strong>. With Bayes\' rule, for a document '
            '<span class="m">d</span> we write <span class="m">P(c | d) ∝ P(c) · P(d | c)</span>; the "naive" assumption '
            'is that the words of the document are independent of one another given the class: '
            '<span class="m">P(d | c) = Π P(w<sub>i</sub> | c)</span>. This is the bag-of-words idea restated in terms of '
            'probability. (For Bayes\' rule and conditional probability see '
            '<a href="Chapter_32_Probability_and_Statistics.html">Probability and Statistics</a>.)',
            ('tanim', 'Multinomial naive Bayes with add-one smoothing', '<p><span class="m">P(c) = number of documents in class '
             'c / total number of documents</span>; <span class="m">P(w | c) = (count of w in class c + 1) / '
             '(total number of words in class c + V)</span>. The chosen class is the one that maximizes '
             '<span class="m">P(c) · Π P(w<sub>i</sub> | c)</span>.</p>'),
            ('ornek', 'A sentiment classifier on three-word reviews', '<p>Training corpus (five reviews): '
             'positive: <span class="m">"very good film"</span>, <span class="m">"good good"</span>; '
             'negative: <span class="m">"bad film"</span>, <span class="m">"very bad"</span>, '
             '<span class="m">"bad bad film"</span>. Vocabulary <span class="m">V = 4</span> '
             '(very, good, film, bad). Test review: <span class="m">"good film"</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Priors.</strong> <span class="m">P(positive) = 2/5</span>, '
             '<span class="m">P(negative) = 3/5</span>.</li>'
             '<li><strong>Word counts.</strong> The positive class has 5 words in total: good 3, very 1, film 1. '
             'The negative class has 7 words in total: bad 4, film 2, very 1.</li>'
             '<li><strong>Positive likelihoods.</strong> <span class="m">P(good | positive) = (3+1)/(5+4) = 4/9</span>; '
             '<span class="m">P(film | positive) = (1+1)/9 = 2/9</span>.</li>'
             '<li><strong>Negative likelihoods.</strong> <span class="m">P(good | negative) = (0+1)/(7+4) = 1/11</span>; '
             '<span class="m">P(film | negative) = (2+1)/11 = 3/11</span>.</li>'
             '<li><strong>Scores.</strong> Positive: <span class="m">2/5 · 4/9 · 2/9 ≈ 0.0395</span>. '
             'Negative: <span class="m">3/5 · 1/11 · 3/11 ≈ 0.0149</span>.</li>'
             '<li><strong>Decision.</strong> Normalizing gives <span class="m">P(positive | d) = 0.0395 / (0.0395 + 0.0149) '
             '≈ 0.73</span>. Although the negative class has the larger prior, the positive word "good" tips the choice '
             'to positive.</li></ol>'
             '<p>For the review "good bad" the scores are 0.0198 (positive) and 0.0248 (negative); the probabilities are '
             'about 0.44 and 0.56: on a mixed review the model is undecided and picks negative by a small margin.</p>'),
            'Smoothing is needed here too: had we never seen "good" in the negative class, '
            '<span class="m">P(good | negative) = 0</span> and every review containing "good", whatever else it said, '
            'would get zero score for the negative class. In long documents many small probabilities are multiplied, so to '
            'avoid underflow the sum of logarithms is taken instead of the product. Evaluation uses accuracy, '
            'precision, recall and F1 (<a href="Chapter_03_Machine_Learning.html">Machine Learning</a>).',
            ('hata', '<p>Forgetting that a bag of words sees neither order nor negation. In the review "the film is not good" '
             'the model counts "good" as positive evidence, and "not" alone is weak evidence. Remedies are to mark '
             'negation ("good_NOT"), to add bigram features, or to move to transformer models that see the '
             'context.</p>'),
        ]),
    ],
    ozet=[
        'Natural language processing first splits text into tokens and normalizes it, then turns it into numbers; in '
        'agglutinative Turkish, root-suffix analysis is a separate step.',
        'A bag of words records counts, while TF-IDF gives high weight to words frequent in a document but rare in the '
        'corpus; documents are compared as vectors by cosine similarity.',
        'A language model assigns probabilities to word sequences; a bigram probability is the ratio '
        '<span class="m">count(a b) / count(a)</span> and quality is measured by perplexity.',
        'Unseen n-grams get zero probability; smoothing such as add-one fixes this, but takes probability mass from seen '
        'events.',
        'Naive Bayes classifies a document by assuming words are independent given the class; it is fast, but sees neither '
        'order nor negation.',
    ],
    sorular=[
        ('"Kitaplarımızdan" is three words in English ("from our books"). Why does a tokenizer that splits on spaces cause '
         'trouble in Turkish text?',
         'In Turkish suffixes attach to the word; "kitaplarımızdan" becomes one token, and "kitap", "kitaplar", '
         '"kitaplarımız" count as different words. The vocabulary swells, each form stays rare and the statistics '
         'of one root are scattered. Morphological analysis or subword tokenization solves this.'),
        ('In a corpus of 100 documents the word "model" occurs in 10 documents and the word "and" in 100. If each occurs '
         '3 times in a document, what are their TF-IDF values (base-10 logarithm)?',
         'idf(model) = log<sub>10</sub>(100/10) = 1, TF-IDF = 3 · 1 = 3. '
         'idf(and) = log<sub>10</sub>(100/100) = 0, TF-IDF = 3 · 0 = 0. A word that occurs in every document does not '
         'distinguish anything, so its weight is zero.'),
        ('In a corpus the word "ben" occurs 4 times; it is followed by "okurum" 3 times and by "giderim" once. The '
         'vocabulary is V = 10. What are P(okurum | ben) and P(yüzerim | ben) by maximum likelihood and by add-one '
         'smoothing?',
         'Maximum likelihood: P(okurum | ben) = 3/4 = 0.75; P(yüzerim | ben) = 0/4 = 0. '
         'Add-one: P(okurum | ben) = (3+1)/(4+10) = 4/14 ≈ 0.286; P(yüzerim | ben) = (0+1)/14 ≈ 0.071. '
         'The unseen bigram is no longer zero, and the probability of the seen one went down.'),
        ('A language model gives a 4-word test sentence probability 0.0016. What is its perplexity? What probability would '
         'it have had if every word had received the same probability?',
         'PP = (0.0016)<sup>−1/4</sup>. Since 0.2<sup>4</sup> = 0.0016, PP = 1/0.2 = 5. '
         'With the same probability for every word it would be 0.2 (that is, 1/5) per word: the model is as unsure '
         'as if choosing among 5 equally likely options at each step.'),
        ('How does the naive Bayes classifier trained on the corpus of this chapter classify the one-word review "bad"? '
         'Compute the positive and negative probabilities.',
         'Positive score: P(positive) · P(bad | positive) = 2/5 · (0+1)/9 ≈ 0.0444. Negative score: 3/5 · (4+1)/11 ≈ 0.2727. '
         'Normalizing, P(negative | d) = 0.2727 / (0.0444 + 0.2727) ≈ 0.86 and P(positive | d) ≈ 0.14: the review is '
         'classified as negative.'),
        ('A call center wants to extract customer complaints from recorded calls. Which courses handle turning the audio '
         'into text, and finding the complaint topic in the text?',
         'Turning audio into text is the job of speech recognition (<a href="Chapter_19_Speech_and_Audio_Processing.html">'
         'Speech and Audio Processing</a>). Finding the complaint topic in the resulting text (classification, topic '
         'modeling, entity recognition) is the job of natural language processing and text mining. The two courses work in '
         'sequence: audio becomes text first, then the language is analyzed.'),
    ],
    ileri=[
        'D. Jurafsky and J. H. Martin, <em>Speech and Language Processing</em> (3rd ed., online draft): covers n-gram '
        'language models, smoothing, text classification with naive Bayes and vector semantics at textbook level.',
        'J. Eisenstein, <em>Introduction to Natural Language Processing</em> (2019): a modern view that runs from bags of '
        'words to neural networks.',
        'S. Bird, E. Klein and E. Loper, <em>Natural Language Processing with Python</em> (2009): shows tokenization, '
        'classification and language processing with NLTK code.',
    ],
)
