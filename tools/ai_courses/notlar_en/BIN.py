# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 39 lecture notes: the question, history and core concepts of '
             'Bioinformatics; Needleman-Wunsch sequence alignment, genome assembly with k-mers and de Bruijn graphs, '
             'multiple testing correction; worked examples, overlaps and differences with neighboring courses.'),
    lead=('When a bacterium taken from a patient is sequenced, we end up with millions of short DNA fragments, and none of '
          'them says where it belongs or which gene it is part of. We have to assemble the fragments into a genome, '
          'compare its genes with known sequences in a database, and pick out the genes that really changed among '
          'thousands. Bioinformatics is the course about doing this with algorithms and statistics. These notes '
          'introduce the course and work through its three core ideas, sequence alignment, genome assembly and multiple '
          'testing, with small examples you can compute by hand.'),
    ciktilar=[
        ('Biological data', 'Model DNA, RNA and proteins as strings of letters; compute the number of k-mers in a '
                            'sequence.'),
        ('Sequence alignment', 'Align two short sequences with Needleman-Wunsch; fill in the score table and trace '
                               'back.'),
        ('Genome assembly', 'Extract k-mers from short reads, build the de Bruijn graph and explain why repeats cause '
                            'ambiguity.'),
        ('Multiple testing', 'Apply the Bonferroni and Benjamini-Hochberg corrections to a small list of p-values.'),
        ('Place of the course', 'State what separates bioinformatics from machine learning, data mining, probabilistic '
                                'models and medical image processing.'),
    ],
    giris=[
        'The genome of an organism is a very long string over four letters (A, C, G, T): about three billion letters in '
        'humans. Proteins are strings over twenty letters (amino acids). Bioinformatics treats these sequences like text, '
        'but they differ from ordinary text in two ways. First, similarity between sequences is meaningful: if two '
        'sequences are similar, they usually descend from a common ancestor and do similar work. Second, the data is both '
        'huge and noisy: a sequencing machine reads short pieces and sometimes reports a wrong letter.',
        'So the question of the course splits into three parts. How do we compare sequences (alignment)? How do we '
        'build a whole sequence from short reads (assembly)? Which findings can we trust among thousands of measurements '
        '(statistics)? The first two are algorithm and data structure questions; the third is a statistics question. The '
        'course joins them in one workflow that runs from sequencing to interpretation.',
        ('h3', 'Biology first, computing second'),
        'Information flows from DNA to RNA to protein: the DNA sequence of a gene is transcribed into RNA, and every three '
        'letters of the RNA specify one amino acid. This summary is enough for the course; the real work is how these '
        'sequences are compared and counted on a computer. Biology is a prerequisite, but the weight of the course is on '
        'algorithms and statistics.',
    ],
    cekirdek=[
        dict(baslik='Pairwise sequence alignment: Needleman-Wunsch', govde=[
            'To say how similar two sequences are, we place them one above the other letter by letter, and we may insert '
            'gaps where letters do not match. Every alignment gets a score: matches are rewarded, mismatches and gaps are '
            'penalized. The goal is to find the alignment with the highest score. Trying all alignments is impossible, '
            'because their number grows extremely fast with the length of the sequences. The Needleman-Wunsch algorithm '
            'solves this with <strong>dynamic programming</strong>, in a number of operations proportional to the product '
            'of the two lengths.',
            ('tanim', 'The Needleman-Wunsch recurrence', '<p><span class="m">F(i, j)</span> is the best alignment score of '
             'the first <span class="m">i</span> letters of the first sequence with the first <span class="m">j</span> '
             'letters of the second. <span class="m">F(i, j) = max { F(i−1, j−1) + s(a<sub>i</sub>, b<sub>j</sub>), '
             'F(i−1, j) + g, F(i, j−1) + g }</span>. Here <span class="m">s</span> is the match or mismatch score and '
             '<span class="m">g</span> is the gap penalty. Initialization: <span class="m">F(i, 0) = i · g</span>, '
             '<span class="m">F(0, j) = j · g</span>.</p>'),
            ('ornek', 'Aligning GACTA with GATA', '<p>Let a match be <span class="m">+1</span>, a mismatch '
             '<span class="m">−1</span> and a gap <span class="m">g = −2</span>. The rows correspond to the letters of '
             'GACTA, the columns to those of GATA.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Borders.</strong> The first row is <span class="m">0, −2, −4, −6, −8</span> and the first column '
             '<span class="m">0, −2, −4, −6, −8, −10</span>: the cost of matching a whole sequence against gaps.</li>'
             '<li><strong>One cell.</strong> For <span class="m">F(1, 1)</span>, G matches G: '
             '<span class="m">F(0,0) + 1 = 1</span>; the routes through gaps give <span class="m">−2 − 2 = −4</span>. '
             'The maximum is 1.</li>'
             '<li><strong>The whole table.</strong> Each row starts with <span class="m">F(i, 0)</span>:<br>'
             'G: <span class="m">−2, 1, −1, −3, −5</span><br>'
             'A: <span class="m">−4, −1, 2, 0, −2</span><br>'
             'C: <span class="m">−6, −3, 0, 1, −1</span><br>'
             'T: <span class="m">−8, −5, −2, 1, 0</span><br>'
             'A: <span class="m">−10, −7, −4, −1, 2</span></li>'
             '<li><strong>Result.</strong> The bottom right cell is <span class="m">F(5, 4) = 2</span>: the best alignment '
             'score.</li>'
             '<li><strong>Traceback.</strong> From the bottom right, look in each cell at which neighbor the value came '
             'from and walk back to the start. The path gives this alignment:<br>'
             '<span class="m">GACTA<br>GA-TA</span><br>'
             'Four matches <span class="m">+4</span>, one gap <span class="m">−2</span>: total 2.</li></ol>'
             '<p>The letter C is left without a partner in the second sequence; in biology this can be read as a deletion '
             'of a letter during evolution.</p>'),
            'If the two sequences have lengths <span class="m">n</span> and <span class="m">m</span>, the table has '
            '<span class="m">n · m</span> cells to fill. Filling this small table by hand is the first exercise of the '
            'course; tools such as Biopython do the same job on much longer sequences.',
            ('h3', 'Global and local alignment'),
            'Needleman-Wunsch aligns the <em>whole</em> of both sequences (global alignment). But two proteins may be '
            'similar only in a small region, for example the active site of an enzyme, with the rest unrelated. The '
            'Smith-Waterman algorithm (local alignment) clips negative values to zero in the table and looks for the best '
            '<em>sub-region</em>. Compare <span class="m">GATA</span> with <span class="m">CCCGACTACCC</span>, which is '
            'GACTA with three Cs added on each side (same scores): the global score is <span class="m">−10</span>, the '
            'local score is <span class="m">2</span>. The mismatching flanks penalize the global alignment; the local '
            'alignment ignores them. In large databases BLAST uses a fast, heuristic version of local alignment.',
            ('hata', '<p>Reading a high score directly as biological relatedness. The score depends on the chosen scoring '
             'scheme (match, mismatch, gap) and on sequence length; long sequences can reach a high score by chance. This '
             'is why BLAST reports a score together with an <em>E-value</em>: how many times a score this high is expected '
             'to occur by chance. An alignment score given without its significance is not interpreted.</p>'),
        ]),
        dict(baslik='Genomes from short reads: k-mers and the de Bruijn graph', govde=[
            'Sequencing machines cannot read a genome as a whole; they produce millions of <em>reads</em> a few hundred '
            'letters long. The genome has to be rebuilt from them like a jigsaw puzzle. The most common method rests on '
            '<strong>k-mers</strong>: consecutive substrings of length <span class="m">k</span>. A sequence of length '
            '<span class="m">L</span> contains <span class="m">L − k + 1</span> k-mers (identical ones counted separately). '
            'A k-mer count table is easy to build with a hash table; the course uses its data structures knowledge here.',
            ('tanim', 'The de Bruijn graph', '<p>Its nodes are strings of length <span class="m">k − 1</span>. Each k-mer '
             'becomes an <em>edge</em> from the node of its first <span class="m">k − 1</span> letters to the node of its '
             'last <span class="m">k − 1</span> letters. The genome corresponds to a path that uses every edge '
             '<strong>exactly once</strong>, an Eulerian path.</p>'),
            ('ornek', 'Rebuilding a ten-letter sequence', '<p>Let the true genome be <span class="m">ATGGCGTGCA</span> '
             '(10 letters) and <span class="m">k = 3</span>. We do not know the genome; we only see its k-mers.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Number of k-mers.</strong> <span class="m">10 − 3 + 1 = 8</span>: ATG, TGG, GGC, GCG, CGT, GTG, '
             'TGC, GCA.</li>'
             '<li><strong>Edges.</strong> Each k-mer goes from the node of its first two letters to the node of its last '
             'two: AT→TG, TG→GG, GG→GC, GC→CG, CG→GT, GT→TG, TG→GC, GC→CA.</li>'
             '<li><strong>Start.</strong> No edge enters AT, so the path starts at AT; no edge leaves CA, so the path ends '
             'there.</li>'
             '<li><strong>Following the path.</strong> On reaching TG there are two choices: TG→GG or TG→GC. Two paths use '
             'all the edges:<br>'
             '<span class="m">AT, TG, GG, GC, CG, GT, TG, GC, CA</span> → ATGGCGTGCA<br>'
             '<span class="m">AT, TG, GC, CG, GT, TG, GG, GC, CA</span> → ATGCGTGGCA</li>'
             '<li><strong>Reading.</strong> Both paths use all eight edges; two different sequences produce the same set '
             'of k-mers.</li></ol>'
             '<p>The source of the ambiguity is repetition: TG and GC each occur twice. When a repeat is longer than '
             '<span class="m">k</span>, the k-mers cannot tell in which order the path should be followed.</p>'),
            'Real genomes are full of repeats, so assemblers often return not a single genome but <em>contigs</em> '
            '(contiguous pieces) that stop where the ambiguity begins. A larger <span class="m">k</span> separates repeats '
            'but yields fewer k-mers from each read; a smaller <span class="m">k</span> tangles the graph.',
            ('hata', '<p>Assuming the reads have no errors. If one letter is misread during sequencing, <em>every</em> '
             'k-mer that covers it is corrupted. If the fifth letter of the sequence above were read as A instead of C '
             '(<span class="m">ATGGAGTGCA</span>), GGC, GCG and CGT would disappear from the k-mer set and GGA, GAG and AGT '
             'would appear: <span class="m">k = 3</span> k-mers change. This is why rarely seen k-mers are often treated '
             'as errors and removed.</p>'),
        ]),
        dict(baslik='When thousands of genes are tested: multiple testing', govde=[
            'In an RNA-seq experiment we test, for each gene, the difference in expression between two groups (say patients '
            'and healthy controls) and obtain one p-value per gene. For a single test, <span class="m">p &lt; 0.05</span> is '
            'the usual threshold: even when there is no difference we accept a 5% false alarm rate. But an experiment tests '
            'about 20,000 genes. Even if no gene truly changed, <span class="m">20,000 × 0.05 = 1000</span> genes would come '
            'out "significant". This is the multiple testing problem.',
            'The effect shows up with small numbers too: if 20 independent tests all have no true difference, the '
            'probability of at least one false alarm is <span class="m">1 − 0.95<sup>20</sup> ≈ 0.64</span>.',
            ('tanim', 'Two corrections', '<p><strong>Bonferroni</strong>: with <span class="m">m</span> tests, use the '
             'threshold <span class="m">α / m</span>; this protects the probability of making <em>no</em> false discovery '
             'at all. <strong>Benjamini-Hochberg (BH)</strong>: sort the p-values from smallest to largest '
             '(<span class="m">p<sub>(1)</sub> ≤ … ≤ p<sub>(m)</sub></span>); find the largest '
             '<span class="m">i</span> with <span class="m">p<sub>(i)</sub> ≤ (i / m) · q</span> and declare the first '
             '<span class="m">i</span> genes significant. This keeps the <em>false discovery rate</em> (FDR) at the level '
             '<span class="m">q</span>.</p>'),
            ('ornek', 'Ten genes, two corrections', '<p><span class="m">m = 10</span> genes with sorted p-values (the '
             'values are illustrative): <span class="m">0.001, 0.008, 0.012, 0.021, 0.034, 0.041, 0.20, 0.35, 0.62, '
             '0.90</span>. <span class="m">α = q = 0.05</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>No correction.</strong> Six genes have <span class="m">p &lt; 0.05</span>.</li>'
             '<li><strong>Bonferroni.</strong> The threshold is <span class="m">0.05 / 10 = 0.005</span>; only '
             '<span class="m">0.001</span> is below it. One gene.</li>'
             '<li><strong>BH thresholds.</strong> <span class="m">(i / 10) · 0.05</span>: '
             '<span class="m">0.005, 0.010, 0.015, 0.020, 0.025, 0.030, …</span></li>'
             '<li><strong>Comparison.</strong> <span class="m">0.001 ≤ 0.005</span> ✓, '
             '<span class="m">0.008 ≤ 0.010</span> ✓, <span class="m">0.012 ≤ 0.015</span> ✓, '
             '<span class="m">0.021 ≤ 0.020</span> ✗, and the rest ✗ as well. The largest rank that satisfies the '
             'condition is <span class="m">i = 3</span>.</li>'
             '<li><strong>Result.</strong> BH declares the first three genes significant.</li></ol>'
             '<p>Six, three and one: no correction gives the most discoveries but also the most false alarms; Bonferroni is '
             'the most cautious; BH lies between them. BH is very common in genomics because it accepts a few false '
             'discoveries in exchange for catching more real findings.</p>'),
            ('hata', '<p>Saying "the p-value is 0.03, so the finding is real with 97% probability". The p-value is the '
             'probability of seeing a result this extreme when there is no difference; it is not the probability that the '
             'finding is true. Among thousands of tests, some small p-values arise by chance alone, which is why a '
             'correction is needed.</p>'),
        ]),
    ],
    ozet=[
        'Bioinformatics analyzes DNA, RNA and protein sequences with algorithms and statistics; the data is huge and noisy.',
        'Needleman-Wunsch aligns two sequences by dynamic programming with an <span class="m">n · m</span> score table; '
        'Smith-Waterman uses the same idea to find a local region, and BLAST speeds this up.',
        'A sequence of length <span class="m">L</span> has <span class="m">L − k + 1</span> k-mers; in genome assembly '
        'the k-mers are the edges of a de Bruijn graph and the genome is an Eulerian path.',
        'Repeats and read errors make assembly ambiguous; the result is often contigs rather than a single genome.',
        'When thousands of genes are tested, uncorrected p-values produce many false alarms; Bonferroni and '
        'Benjamini-Hochberg control this.',
    ],
    sorular=[
        ('With match +1, mismatch −1 and gap −2, align AGCT with AGT using Needleman-Wunsch. What are the score and the '
         'alignment?',
         'The table (rows A, G, C, T; the first value of each row is the border column): A: '
         '<span class="m">−2, 1, −1, −3</span>; G: <span class="m">−4, −1, 2, 0</span>; C: '
         '<span class="m">−6, −3, 0, 1</span>; T: <span class="m">−8, −5, −2, 1</span>. The score is '
         '<span class="m">F(4, 3) = 1</span>. The alignment is <span class="m">AGCT / AG-T</span>: three matches '
         '<span class="m">+3</span>, one gap <span class="m">−2</span>, total 1.'),
        ('In a Needleman-Wunsch table, the diagonal neighbor of a cell is 3, the cell above is 2 and the cell to the left '
         'is 1. The two letters of the cell mismatch (score −1); a gap is −2. What is the value of the cell?',
         '<span class="m">max { 3 − 1, 2 − 2, 1 − 2 } = max { 2, 0, −1 } = 2</span>. The value comes from the diagonal, '
         'that is, through the mismatch.'),
        ('How many k-mers with <span class="m">k = 3</span> does GATTACA contain, and which are they? If the fourth letter '
         '(T) were misread, how many k-mers would be affected?',
         '<span class="m">7 − 3 + 1 = 5</span> k-mers: GAT, ATT, TTA, TAC, ACA. The k-mers covering the fourth letter are '
         'ATT, TTA and TAC (those starting at positions two, three and four); so three k-mers are affected '
         '(<span class="m">k = 3</span>).'),
        ('An RNA-seq experiment tests 5000 genes with <span class="m">α = 0.05</span>. What is the Bonferroni threshold? If '
         'no gene truly changes, how many genes are expected to come out "significant" without correction?',
         'The threshold is <span class="m">0.05 / 5000 = 0.00001 (10<sup>−5</sup>)</span>. Without correction the expected '
         'number of false alarms is <span class="m">5000 × 0.05 = 250</span> genes.'),
        ('Five genes have sorted p-values <span class="m">0.004, 0.010, 0.030, 0.040, 0.300</span>; '
         '<span class="m">q = α = 0.05</span>. How many genes do Bonferroni and BH declare significant?',
         'The Bonferroni threshold is <span class="m">0.05 / 5 = 0.01</span>: <span class="m">0.004</span> and '
         '<span class="m">0.010</span> are at or below it, so two genes. The BH thresholds are '
         '<span class="m">0.01, 0.02, 0.03, 0.04, 0.05</span>: <span class="m">0.004 ≤ 0.01</span>, '
         '<span class="m">0.010 ≤ 0.02</span>, <span class="m">0.030 ≤ 0.03</span>, <span class="m">0.040 ≤ 0.04</span> '
         'hold, <span class="m">0.300 ≤ 0.05</span> does not. The largest rank is 4, so four genes.'),
        ('If two proteins are similar only in a small region in the middle, should global or local alignment be used? '
         'Why?',
         'Local alignment. Global alignment also penalizes the dissimilar flanks; in the example of GATA and CCCGACTACCC in '
         'these notes the global score is −10 and the local score is 2. Local alignment finds the shared region '
         'independently of the flanks.'),
    ],
    ileri=[
        'N. C. Jones and P. A. Pevzner, <em>An Introduction to Bioinformatics Algorithms</em> (2004): teaches alignment, '
        'genome assembly and motif finding from an algorithmic point of view, step by step.',
        'P. Compeau and P. Pevzner, <em>Bioinformatics Algorithms: An Active Learning Approach</em> (3rd ed., 2018): '
        'treats genome assembly with de Bruijn graphs in more detail than the example in these notes.',
        'R. Durbin, S. Eddy, A. Krogh and G. Mitchison, <em>Biological Sequence Analysis</em> (1998): presents sequence '
        'alignment and hidden Markov models in a probabilistic framework.',
    ],
)
