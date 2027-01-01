# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 39 lecture notes, Bioinformatics: Needleman-Wunsch sequence alignment, genome assembly with k-mers and de Bruijn graphs, multiple testing correction.',
    lead=('Sequence a bacterium taken from a patient and you get millions of short DNA fragments, none of which tells you '
          'where it belongs or which gene it comes from. From these fragments we have to assemble a genome, compare its '
          'genes with known sequences in a database, and pick out, from among thousands, the genes that really changed. '
          'Bioinformatics is the course that does this with algorithms and statistics. These notes introduce it and work '
          'through its three core ideas (sequence alignment, genome assembly and multiple testing) using examples small '
          'enough to compute by hand.'),
    ciktilar=[
        ('Biological data', 'Model DNA, RNA and proteins as strings of letters, and count the k-mers in a sequence.'),
        ('Sequence alignment', 'Align two short sequences with Needleman-Wunsch by filling in the score table and '
                               'tracing back through it.'),
        ('Genome assembly', 'Extract k-mers from short reads, build the de Bruijn graph and explain why repeats make '
                            'assembly ambiguous.'),
        ('Multiple testing', 'Apply the Bonferroni and Benjamini-Hochberg corrections to a short list of p-values.'),
        ('Where the course fits', 'Explain what sets bioinformatics apart from machine learning, data mining, probabilistic '
                                'models and medical image processing.'),
    ],
    giris=[
        'An organism\'s genome is a very long string over four letters (A, C, G, T); in humans it runs to about three '
        'billion letters. Proteins are strings over twenty letters, the amino acids. Bioinformatics treats these '
        'sequences much like text, with two important differences. First, similarity between sequences means '
        'something: two similar sequences usually descend from a common ancestor and do similar jobs. Second, the data '
        'is both enormous and noisy, because a sequencing machine reads only short pieces and now and then reports the '
        'wrong letter.',
        'The central question of the course therefore breaks into three. How do we compare sequences (alignment)? How '
        'do we rebuild a whole sequence from short reads (assembly)? And which of thousands of measurements can we '
        'trust (statistics)? The first two are questions about algorithms and data structures, the third about '
        'statistics, and the course ties them together in a single workflow that runs from sequencing to '
        'interpretation.',
        ('h3', 'Biology first, computing second'),
        'Information flows from DNA to RNA to protein: a gene\'s DNA sequence is transcribed into RNA, and each group of '
        'three RNA letters codes for one amino acid. The amount of RNA made from a gene is called its <em>expression</em>; it '
        'shows how active the gene is in that cell. That summary is all the biology the course needs; the real work '
        'lies in comparing and counting these sequences on a computer. Biology is a prerequisite, but the emphasis is '
        'on algorithms and statistics.',
    ],
    cekirdek=[
        dict(baslik='Pairwise sequence alignment: Needleman-Wunsch', govde=[
            'To measure how similar two sequences are, we write one above the other, letter against letter, inserting '
            'gaps where the letters fail to line up. Each alignment receives a score that rewards matches and penalizes '
            'mismatches and gaps, and we want the alignment with the highest score. Trying every alignment is out of the '
            'question, since their number explodes as the sequences grow longer. The Needleman-Wunsch algorithm gets '
            'around this with <strong>dynamic programming</strong>, using a number of operations proportional to the '
            'product of the two lengths.',
            ('tanim', 'The Needleman-Wunsch recurrence', '<p><span class="m">F(i, j)</span> is the best score for aligning '
             'the first <span class="m">i</span> letters of the first sequence with the first <span class="m">j</span> '
             'letters of the second: <span class="m">F(i, j) = max { F(i−1, j−1) + s(a<sub>i</sub>, b<sub>j</sub>), '
             'F(i−1, j) + g, F(i, j−1) + g }</span>, where <span class="m">s</span> is the match or mismatch score and '
             '<span class="m">g</span> is the gap penalty. The table starts from <span class="m">F(i, 0) = i · g</span> '
             'and <span class="m">F(0, j) = j · g</span>.</p>'),
            ('ornek', 'Aligning GACTA with GATA', '<p>Score a match as <span class="m">+1</span>, a mismatch as '
             '<span class="m">−1</span> and a gap as <span class="m">g = −2</span>. The rows of the table stand for the '
             'letters of GACTA and the columns for the letters of GATA.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Borders.</strong> The first row is <span class="m">0, −2, −4, −6, −8</span> and the first column '
             'is <span class="m">0, −2, −4, −6, −8, −10</span>; these are the costs of aligning a sequence entirely '
             'against gaps.</li>'
             '<li><strong>One cell.</strong> For <span class="m">F(1, 1)</span>, G matches G, giving '
             '<span class="m">F(0,0) + 1 = 1</span>, while either route through a gap gives '
             '<span class="m">−2 − 2 = −4</span>. The maximum is 1.</li>'
             '<li><strong>The whole table.</strong> Each row begins with <span class="m">F(i, 0)</span>:<br>'
             'G: <span class="m">−2, 1, −1, −3, −5</span><br>'
             'A: <span class="m">−4, −1, 2, 0, −2</span><br>'
             'C: <span class="m">−6, −3, 0, 1, −1</span><br>'
             'T: <span class="m">−8, −5, −2, 1, 0</span><br>'
             'A: <span class="m">−10, −7, −4, −1, 2</span></li>'
             '<li><strong>Result.</strong> The bottom-right cell, <span class="m">F(5, 4) = 2</span>, is the best '
             'alignment score.</li>'
             '<li><strong>Traceback.</strong> Starting from the bottom-right cell, check which neighbor each value came '
             'from and follow those steps back to the start. The path spells out this alignment:<br>'
             '<span class="m">GACTA<br>GA-TA</span><br>'
             'Four matches give <span class="m">+4</span> and one gap costs <span class="m">−2</span>, for a total of 2.</li></ol>'
             '<p>The C has no partner in the second sequence; biologically, this can be read as a letter deleted '
             'from one sequence, or inserted into the other, during evolution.</p>'),
            'For sequences of lengths <span class="m">n</span> and <span class="m">m</span>, the table has '
            '<span class="m">n · m</span> cells to fill. Filling in a small table like this by hand is the course\'s '
            'first exercise; tools such as Biopython do the same job on far longer sequences.',
            ('h3', 'Global and local alignment'),
            'Needleman-Wunsch aligns the <em>whole</em> of both sequences, end to end (global alignment). Two proteins, '
            'however, may resemble each other only in one small region, such as the active site of an enzyme, and be '
            'unrelated everywhere else. The Smith-Waterman algorithm (local alignment) resets negative values in the '
            'table to zero and searches for the best-scoring <em>sub-region</em>. Take <span class="m">GATA</span> and '
            '<span class="m">CCCGACTACCC</span>, which is GACTA with three Cs added at each end, using the same scores: '
            'the global score is <span class="m">−10</span> but the local score is <span class="m">2</span>. The '
            'mismatched flanks drag the global alignment down, while the local alignment simply ignores them. For '
            'searching large databases, BLAST uses a fast heuristic version of local alignment.',
            ('hata', '<p>Taking a high score as direct evidence of biological relatedness. The score depends on the '
             'scoring scheme (match, mismatch and gap values) and on sequence length, and long sequences can score highly '
             'by chance alone. That is why BLAST reports every score with an <em>E-value</em>, the number of times a '
             'score at least this high would be expected by chance. An alignment score means nothing without its '
             'significance.</p>'),
        ]),
        dict(baslik='Genomes from short reads: k-mers and the de Bruijn graph', govde=[
            'Sequencing machines cannot read a genome in one go. Instead, the common short-read machines produce millions of <em>reads</em>, each a '
            'few hundred letters long, and the genome has to be pieced back together from them like a jigsaw puzzle. The '
            'most common approach is built on <strong>k-mers</strong>, the substrings of length <span class="m">k</span> '
            'that appear in a sequence. A sequence of length <span class="m">L</span> contains '
            '<span class="m">L − k + 1</span> k-mers, counting repeated ones separately. A hash table makes it easy to '
            'build a table of k-mer counts, which is where the course draws on data structures.',
            ('tanim', 'The de Bruijn graph', '<p>The nodes are strings of length <span class="m">k − 1</span>, and each '
             'k-mer becomes an <em>edge</em> from the node spelled by its first <span class="m">k − 1</span> letters to '
             'the node spelled by its last <span class="m">k − 1</span> letters. The genome corresponds to a path that '
             'uses every edge <strong>exactly once</strong>, known as an Eulerian path.</p>'),
            ('ornek', 'Rebuilding a ten-letter sequence', '<p>Suppose the true genome is <span class="m">ATGGCGTGCA</span> '
             '(10 letters) and <span class="m">k = 3</span>. We do not know the genome itself; all we see is its k-mers.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Number of k-mers.</strong> There are <span class="m">10 − 3 + 1 = 8</span>: ATG, TGG, GGC, GCG, '
             'CGT, GTG, TGC and GCA.</li>'
             '<li><strong>Edges.</strong> Each k-mer runs from the node of its first two letters to the node of its last '
             'two: AT→TG, TG→GG, GG→GC, GC→CG, CG→GT, GT→TG, TG→GC, GC→CA.</li>'
             '<li><strong>Start.</strong> No edge enters AT, so the path must begin there, and no edge leaves CA, so it '
             'must end there.</li>'
             '<li><strong>Following the path.</strong> At TG the path can continue either to GG or to GC, and both '
             'choices lead to a path that uses every edge:<br>'
             '<span class="m">AT, TG, GG, GC, CG, GT, TG, GC, CA</span> → ATGGCGTGCA<br>'
             '<span class="m">AT, TG, GC, CG, GT, TG, GG, GC, CA</span> → ATGCGTGGCA</li>'
             '<li><strong>Reading.</strong> Both paths use all eight edges, so two different sequences give exactly the '
             'same set of k-mers.</li></ol>'
             '<p>The ambiguity comes from repetition: TG and GC each appear twice. When a repeat has '
             '<span class="m">k − 1</span> or more letters, the k-mers alone may not tell us the order in which to traverse the path.</p>'),
            'Real genomes are full of repeats, so instead of a single genome, assemblers often return <em>contigs</em> '
            '(contiguous pieces) that break off wherever the ambiguity begins. A larger <span class="m">k</span> helps '
            'to separate repeats but extracts fewer k-mers from each read, while a smaller <span class="m">k</span> '
            'tangles the graph.',
            ('hata', '<p>Assuming the reads are error-free. A single misread letter corrupts <em>every</em> k-mer that '
             'covers it. If the fifth letter of the sequence above were read as A instead of C '
             '(<span class="m">ATGGAGTGCA</span>), then GGC, GCG and CGT would vanish from the k-mer set and GGA, GAG and '
             'AGT would take their place, so <span class="m">k = 3</span> k-mers change. This is why k-mers that occur '
             'only rarely are often treated as errors and discarded.</p>'),
        ]),
        dict(baslik='When thousands of genes are tested: multiple testing', govde=[
            'RNA-seq measures the expression of all genes at once by sequencing and counting the RNA in cells. Such an experiment tests every gene for a difference in expression between two groups (patients and '
            'healthy controls, say), producing one p-value per gene: the probability of seeing a difference at least this '
            'large when there is really none (<a href="Chapter_32_Probability_and_Statistics.html">Probability and '
            'Statistics</a>). For a single test the usual threshold is '
            '<span class="m">p &lt; 0.05</span>, which means accepting a 5% chance of a false alarm when there is no real '
            'difference. A typical experiment, however, tests about 20,000 genes. Even if not a single gene had really '
            'changed, about <span class="m">20,000 × 0.05 = 1000</span> of them would turn out "significant". This is '
            'the multiple testing problem.',
            'The effect is visible even with small numbers. With 20 independent tests and no true difference in any of '
            'them, the probability of at least one false alarm is <span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>.',
            ('tanim', 'Two corrections', '<p><strong>Bonferroni</strong>: with <span class="m">m</span> tests, only results '
             'with <span class="m">p ≤ α / m</span> count as significant. The probability of making <em>any</em> false '
             'discovery at all is then at most <span class="m">α</span>. <strong>Benjamini-Hochberg (BH)</strong>: sort the p-values in increasing order '
             '(<span class="m">p<sub>(1)</sub> ≤ … ≤ p<sub>(m)</sub></span>), find the largest '
             '<span class="m">i</span> for which <span class="m">p<sub>(i)</sub> ≤ (i / m) · q</span>, and declare the '
             'first <span class="m">i</span> genes significant. For independent tests, this keeps the <em>false discovery rate</em> (FDR, '
             'the expected share of false ones among the genes declared significant) at or below <span class="m">q</span>.</p>'),
            ('ornek', 'Ten genes, two corrections', '<p>Take <span class="m">m = 10</span> genes with these sorted p-values '
             '(made up for illustration): <span class="m">0.001, 0.008, 0.012, 0.021, 0.034, 0.041, 0.20, 0.35, 0.62, '
             '0.90</span>, and let <span class="m">α = q = 0.05</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>No correction.</strong> Six genes have <span class="m">p &lt; 0.05</span>.</li>'
             '<li><strong>Bonferroni.</strong> The threshold is <span class="m">0.05 / 10 = 0.005</span>, and only '
             '<span class="m">0.001</span> falls below it, so one gene.</li>'
             '<li><strong>BH thresholds.</strong> These are <span class="m">(i / 10) · 0.05</span>: '
             '<span class="m">0.005, 0.010, 0.015, 0.020, 0.025, 0.030, …</span></li>'
             '<li><strong>Comparison.</strong> <span class="m">0.001 ≤ 0.005</span> ✓, '
             '<span class="m">0.008 ≤ 0.010</span> ✓, <span class="m">0.012 ≤ 0.015</span> ✓, '
             '<span class="m">0.021 ≤ 0.020</span> ✗, and every later value fails too. The largest rank that meets the '
             'condition is <span class="m">i = 3</span>.</li>'
             '<li><strong>Result.</strong> BH declares the first three genes significant.</li></ol>'
             '<p>Six, three and one. Without correction we make the most discoveries but also raise the most false '
             'alarms; Bonferroni is the most cautious, and BH falls in between. BH is widely used in genomics because it '
             'tolerates a few false discoveries in return for catching more real ones.</p>'),
            ('hata', '<p>Saying "the p-value is 0.03, so there is a 97% chance the finding is real". The p-value is the '
             'probability of a result at least this extreme when there is no difference; it is not the probability that '
             'the finding is true. Across thousands of tests some p-values will be small by pure chance, which is exactly '
             'why a correction is needed.</p>'),
        ]),
    ],
    ozet=[
        'Bioinformatics analyzes DNA, RNA and protein sequences with algorithms and statistics, working with data that '
        'is both huge and noisy.',
        'Needleman-Wunsch aligns two sequences by dynamic programming over an <span class="m">n · m</span> score table; '
        'Smith-Waterman applies the same idea to find a matching local region, and BLAST speeds the search up.',
        'A sequence of length <span class="m">L</span> has <span class="m">L − k + 1</span> k-mers. In genome assembly '
        'the k-mers are the edges of a de Bruijn graph, and the genome is an Eulerian path through it.',
        'Repeats and read errors make assembly ambiguous, so the result is often a set of contigs rather than a single '
        'genome.',
        'When thousands of genes are tested, uncorrected p-values produce many false alarms; the Bonferroni and '
        'Benjamini-Hochberg corrections keep them in check.',
    ],
    sorular=[
        ('Using Needleman-Wunsch with match +1, mismatch −1 and gap −2, align AGCT with AGT. What are the score and the '
         'alignment?',
         'The table, with rows A, G, C, T and the border column as the first value of each row, is A: '
         '<span class="m">−2, 1, −1, −3</span>; G: <span class="m">−4, −1, 2, 0</span>; C: '
         '<span class="m">−6, −3, 0, 1</span>; T: <span class="m">−8, −5, −2, 1</span>. The score is '
         '<span class="m">F(4, 3) = 1</span> and the alignment is <span class="m">AGCT / AG-T</span>: three matches '
         'give <span class="m">+3</span> and one gap costs <span class="m">−2</span>, for a total of 1.'),
        ('In a Needleman-Wunsch table, a cell\'s diagonal neighbor is 3, the cell above it is 2 and the cell to its left '
         'is 1. The cell\'s two letters do not match (score −1), and a gap costs −2. What value goes in the cell?',
         '<span class="m">max { 3 − 1, 2 − 2, 1 − 2 } = max { 2, 0, −1 } = 2</span>. The value comes from the diagonal, '
         'that is, from aligning the two letters as a mismatch.'),
        ('How many k-mers with <span class="m">k = 3</span> does GATTACA contain, and what are they? If the fourth letter '
         '(T) were misread, how many k-mers would be affected?',
         'There are <span class="m">7 − 3 + 1 = 5</span> k-mers: GAT, ATT, TTA, TAC and ACA. The ones covering the fourth '
         'letter are ATT, TTA and TAC (starting at positions two, three and four), so three k-mers are affected '
         '(<span class="m">k = 3</span>).'),
        ('An RNA-seq experiment tests 5000 genes at <span class="m">α = 0.05</span>. What is the Bonferroni threshold? If '
         'no gene really changes, how many genes would be expected to come out "significant" without correction?',
         'The threshold is <span class="m">0.05 / 5000 = 0.00001 (10<sup>−5</sup>)</span>. Without correction we would '
         'expect <span class="m">5000 × 0.05 = 250</span> false alarms.'),
        ('Five genes have the sorted p-values <span class="m">0.004, 0.010, 0.030, 0.040, 0.300</span>, with '
         '<span class="m">q = α = 0.05</span>. How many genes do Bonferroni and BH each declare significant?',
         'The Bonferroni threshold is <span class="m">0.05 / 5 = 0.01</span>; <span class="m">0.004</span> and '
         '<span class="m">0.010</span> are at or below it, giving two genes. The BH thresholds are '
         '<span class="m">0.01, 0.02, 0.03, 0.04, 0.05</span>, and <span class="m">0.004 ≤ 0.01</span>, '
         '<span class="m">0.010 ≤ 0.02</span>, <span class="m">0.030 ≤ 0.03</span> and <span class="m">0.040 ≤ 0.04</span> '
         'all hold, while <span class="m">0.300 ≤ 0.05</span> does not. The largest qualifying rank is 4, giving four genes.'),
        ('If two proteins are similar only in a small region in the middle, should you use global or local alignment, '
         'and why?',
         'Local alignment. A global alignment is also penalized for the dissimilar flanks: in the GATA and CCCGACTACCC '
         'example in these notes, the global score is −10 while the local score is 2. Local alignment finds the shared '
         'region regardless of what surrounds it.'),
    ],
    ileri=[
        'N. C. Jones and P. A. Pevzner, <em>An Introduction to Bioinformatics Algorithms</em> (2004): a step-by-step, '
        'algorithmic introduction to alignment, genome assembly and motif finding.',
        'P. Compeau and P. Pevzner, <em>Bioinformatics Algorithms: An Active Learning Approach</em> (3rd ed., 2018): '
        'covers genome assembly with de Bruijn graphs in much more depth than the example in these notes.',
        'R. Durbin, S. Eddy, A. Krogh and G. Mitchison, <em>Biological Sequence Analysis</em> (1998): presents sequence '
        'alignment and hidden Markov models within a probabilistic framework.',
    ],
)
