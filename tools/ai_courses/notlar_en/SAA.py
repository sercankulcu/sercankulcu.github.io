# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 30 lecture notes: the question, history and core concepts of Social '
             'Network Analysis; centrality, clustering and small worlds, community detection and modularity; worked '
             'examples, overlaps and differences with neighboring courses.'),
    lead=('Imagine asking every student in a school "who are your closest friends?" and writing the answers on paper. We '
          'now hold not the students\' traits but the relationships between them. Social network analysis is the course '
          'about the graph those relationships form: who sits at the center of the network, who links two groups, where '
          'the groups separate, and how a rumor moves through it. These notes introduce the course and work through its '
          'three core ideas on a six-node network, with examples you can compute by hand.'),
    ciktilar=[
        ('Building a network', 'Write relationship data as a graph of nodes and edges; compute degree and density.'),
        ('Centrality', 'Compute degree, closeness and betweenness centrality by hand on a small network, and explain why '
                       'they disagree when they do.'),
        ('Clustering and paths', 'Compute the clustering coefficient and the average path length; show how a single '
                                 'shortcut turns a network into a "small world".'),
        ('Community detection', 'Compute the modularity of a partition and compare two partitions by this measure.'),
        ('Place of the course', 'State what separates social network analysis from data mining, information retrieval, '
                                'linear algebra and multi-agent systems.'),
    ],
    giris=[
        'In most data analysis the rows are treated as independent: every customer and every patient is one record. In '
        'network data the real information lies between the records. Knowing the ages of two people does not tell us '
        'whether they are friends; friendship is a separate table and needs its own mathematics. The course therefore '
        'teaches two-part thinking about data: nodes (who) and edges (who is tied to whom).',
        'The questions of the course fall into three groups. <em>Importance:</em> which node sits at a critical place in the '
        'network? <em>Structure:</em> is the network made of clusters or of one piece, and how many steps separate two '
        'random people? <em>Process:</em> how does news, a fashion or a disease spread through the network? The three core '
        'sections below take importance (centrality) and structure (clustering and small worlds, communities) in turn; the '
        'diffusion models (SIR) are built on top of these structures in the course.',
        ('h3', 'The example network used in these notes'),
        'We use the same small network in all three sections: six people and seven friendships. A, B and C know one '
        'another; D, E and F know one another; the two groups are joined only by the single tie between C and D. The '
        'edges are <span class="m">A–B, A–C, B–C, C–D, D–E, D–F, E–F</span>. It is undirected and unweighted. Real '
        'networks have thousands of nodes, but the way of thinking is the same, and the computing is left to software '
        '(such as NetworkX).',
        ('tablo', ['Node', 'Neighbors', 'Degree'],
         [['A', 'B, C', '2'], ['B', 'A, C', '2'], ['C', 'A, B, D', '3'], ['D', 'C, E, F', '3'], ['E', 'D, F', '2'],
          ['F', 'D, E', '2']]),
        'The degrees add up to <span class="m">2 + 2 + 3 + 3 + 2 + 2 = 14</span>, twice the number of edges '
        '(<span class="m">m = 7</span>), since every edge contributes to the degree of two nodes. There are '
        '<span class="m">6·5/2 = 15</span> possible edges, so the density of the network is '
        '<span class="m">7/15 ≈ 0.47</span>.',
    ],
    cekirdek=[
        dict(baslik='Centrality: who is important?', govde=[
            '"Important" has no single meaning. A node can matter because it has many neighbors, because it reaches '
            'everyone by short routes, or because it stands on the paths between other nodes. Each idea corresponds to a '
            'different centrality measure.',
            ('tanim', 'Three centrality measures', '<p><strong>Degree:</strong> the number of neighbors of the node. '
             '<strong>Closeness:</strong> <span class="m">(n − 1) / Σ d(v, u)</span>, where '
             '<span class="m">d(v, u)</span> is the length of the shortest path between v and u. A large value means the '
             'node is close to everyone. <strong>Betweenness:</strong> for the other pairs of nodes, how many of their '
             'shortest paths pass through this node; if a pair has several shortest paths, each gets an equal share.</p>'),
            ('ornek', 'Centrality in the six-node network', '<p>Take the network above. First write down the distances '
             'from each node to the other five and add them up.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Node C.</strong> A, B, D are one step away; E, F are two steps away. The total is '
             '<span class="m">1 + 1 + 1 + 2 + 2 = 7</span>. Closeness is <span class="m">5/7 ≈ 0.71</span>. D gives the same '
             'result.</li>'
             '<li><strong>Node A.</strong> B, C are one step away; D is two (A–C–D); E, F are three (A–C–D–E). The total is '
             '<span class="m">1 + 1 + 2 + 3 + 3 = 10</span>. Closeness is <span class="m">5/10 = 0.50</span>. B, E and F '
             'give the same value.</li>'
             '<li><strong>Betweenness of C.</strong> Every path between {A, B} and {D, E, F} goes through C: '
             '<span class="m">2 × 3 = 6</span> pairs of nodes, each with a single shortest path. No other pair uses C as '
             'an intermediate node. Betweenness = 6. The same for D.</li>'
             '<li><strong>Betweenness of A.</strong> A is in the middle of no pair\'s path: 0. The same for B, E, F.</li>'
             '<li><strong>Normalizing.</strong> With n = 6 nodes the largest possible betweenness is '
             '<span class="m">(n − 1)(n − 2)/2 = 10</span>, so C gets <span class="m">6/10 = 0.6</span>.</li></ol>'
             '<p>Result: C and D are the two most important nodes by all three measures, but betweenness shows the gap '
             'most clearly. By degree the contrast is 3 against 2; by betweenness it is 6 against 0. C and D alone join '
             'the two groups. If either leaves the network the two groups fall apart.</p>'),
            'This small example shows why the course teaches more than one measure. Someone with many followers on social '
            'media (high degree) need not be the same person as someone who connects different communities (high '
            'betweenness). Granovetter\'s "strength of weak ties" finding can be read from here too: a single acquaintance '
            'who joins two groups may be a more valuable source of information than hundreds of close ties inside a group.',
            ('hata', '<p>Treating one measure as "the" centrality, or comparing raw values across different networks. '
             '"Betweenness 6" says nothing by itself: it is large in a 6-node network and tiny in a 1000-node one. We '
             'compare the measure among the nodes of the same network, or normalize as above. The measure must also '
             'match the question: closeness suits how fast information spreads, betweenness suits finding the person '
             'who links groups.</p>'),
        ]),
        dict(baslik='Clustering and the small world', govde=[
            'In real social networks a friend of my friend is quite likely to be my friend too. This tendency is called '
            '<em>triadic closure</em> and it creates many triangles. The clustering coefficient turns the tendency into a '
            'number.',
            ('tanim', 'Clustering coefficient', '<p>The <strong>local clustering coefficient</strong> of a node is the '
             'share of its neighbors that are tied to one another: <span class="m">C<sub>v</sub> = (number of edges among '
             'neighbors) / (k(k − 1)/2)</span>, where k is the degree of the node. By convention a node of degree 1 gets '
             '0. For the network as a whole one uses either the average of the local values or the '
             '<strong>transitivity</strong>: <span class="m">3 × (number of triangles) / (number of connected '
             'triples)</span>.</p>'),
            ('ornek', 'Clustering in the same network', '<p>Take the six-node network again.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Node A.</strong> Its neighbors are B and C, and these two are tied (B–C): 1 edge out of '
             '<span class="m">2·1/2 = 1</span> possible. <span class="m">C<sub>A</sub> = 1</span>. The same for B, and (by the '
             'same reasoning) for E and F.</li>'
             '<li><strong>Node C.</strong> Its neighbors are A, B, D; of the <span class="m">3·2/2 = 3</span> possible pairs '
             'only A–B is tied. <span class="m">C<sub>C</sub> = 1/3</span>. The same for D.</li>'
             '<li><strong>Average of the local values.</strong> <span class="m">(1 + 1 + 1/3 + 1/3 + 1 + 1)/6 = 4.67/6 '
             '≈ 0.78</span>.</li>'
             '<li><strong>Transitivity.</strong> There are two triangles (ABC, DEF). The connected triples, i.e. a node '
             'with two of its neighbors, number <span class="m">1 + 1 + 3 + 3 + 1 + 1 = 10</span>. Transitivity is '
             '<span class="m">3·2/10 = 0.6</span>.</li></ol>'
             '<p>The two definitions give 0.78 and 0.6 on the same network: the bridge nodes (C and D) lie in few triangles '
             'but form many triples, and they weigh more in the transitivity.</p>'),
            ('h3', 'Short paths: the small world'),
            'Since Milgram\'s letter experiment it has been known that even in very large networks two people can reach '
            'each other in a few steps. Watts and Strogatz showed that a few "shortcut" edges are enough for this: most '
            'edges stay local (clustering is high) and a few jump far (the average path becomes short). Networks that show '
            'high clustering and a short average path together are called <em>small-world</em> networks.',
            ('ornek', 'The effect of a single shortcut', '<p>Eight people sit in a ring and each knows only the two '
             'neighbors beside them. Let us compute the average path length.</p>'
             '<ol class="nt-steps">'
             '<li><strong>The ring.</strong> From one person the distances to the other seven are '
             '<span class="m">1, 1, 2, 2, 3, 3, 4</span>, a total of 16. Since all nodes are equivalent the average path '
             'is <span class="m">16/7 ≈ 2.29</span>.</li>'
             '<li><strong>The shortcut.</strong> Add one edge between two people sitting opposite each other (nodes 0 and '
             '4). The average distance over all pairs becomes <span class="m">55/28 ≈ 1.96</span>.</li>'
             '<li><strong>Comparison.</strong> One edge shortened the average path by about 14%. Even in a ring of 8 the '
             'difference shows; as the ring grows, the effect of shortcuts becomes more pronounced.</li></ol>'),
            ('hata', '<p>Reading "small world" as "the network is small". The network can have millions of nodes; what is '
             'small is the average path. Nor are high clustering and short paths mutually exclusive: in a random graph '
             'paths are short but clustering is low; in a regular ring clustering is high but paths are long. The '
             'small-world model captures both together.</p>'),
        ]),
        dict(baslik='Community detection and modularity', govde=[
            'In social networks nodes often gather in groups: classes, neighborhoods, shared interests. A '
            '<em>community</em> is a group of nodes densely linked inside and sparsely to the outside. To split a network '
            'into communities we need a criterion for how good a partition is. The most common is the '
            '<strong>modularity</strong> of Newman and Girvan.',
            ('tanim', 'Modularity', '<p>If the network has <span class="m">m</span> edges, the modularity of a '
             'partition is <span class="m">Q = Σ<sub>c</sub> [ L<sub>c</sub>/m − (d<sub>c</sub> / 2m)<sup>2</sup> ]</span>. '
             'Here <span class="m">L<sub>c</sub></span> is the number of edges inside community c and '
             '<span class="m">d<sub>c</sub></span> is the sum of the degrees of its nodes. The first term is "what share of '
             'the edges lies inside communities"; the second is "how much of that would be expected if the degrees stayed '
             'the same but the edges were placed at random". The larger Q is, the sharper the partition.</p>'),
            ('ornek', 'Comparing partitions', '<p>In the six-node network <span class="m">m = 7</span> and the total degree '
             'is <span class="m">2m = 14</span>. Let us test three partitions.</p>'
             '<ol class="nt-steps">'
             '<li><strong>{A, B, C} and {D, E, F}.</strong> Each community has 3 internal edges and a degree sum of '
             '<span class="m">2 + 2 + 3 = 7</span>. Each contributes '
             '<span class="m">3/7 − (7/14)<sup>2</sup> = 0.4286 − 0.25 = 0.1786</span>. '
             '<span class="m">Q = 2 × 0.1786 ≈ 0.357</span>.</li>'
             '<li><strong>{A, B, C, D} and {E, F}.</strong> The first community has 4 internal edges (A–B, A–C, B–C, C–D) '
             'and degree sum 10; the second has 1 internal edge (E–F) and degree sum 4. '
             '<span class="m">Q = (4/7 − (10/14)<sup>2</sup>) + (1/7 − (4/14)<sup>2</sup>) ≈ 0.061 + 0.061 ≈ 0.122</span>.</li>'
             '<li><strong>Everyone in one community.</strong> <span class="m">L<sub>c</sub> = 7</span>, '
             '<span class="m">d<sub>c</sub> = 14</span>: <span class="m">Q = 7/7 − (14/14)<sup>2</sup> = 0</span>.</li></ol>'
             '<p>The best partition is the triangle–triangle split we would also pick by eye (0.357). Putting C and D in '
             'different groups takes the bridge edge inside a community and lowers the score. One big community gives 0: '
             'it explains no structure.</p>'),
            'Community detection algorithms try to increase this measure. The Louvain method checks whether moving each '
            'node into a neighbor\'s community raises Q; when no more good moves remain, it collapses the communities '
            'into single nodes and repeats the process one level up. This makes it fast on networks with millions of nodes. '
            'Testing the three partitions above by hand is a small imitation of what the algorithm does.',
            ('hata', '<p>Taking the partition an algorithm finds as "the real groups". Modularity is a score; the '
             'highest-scoring partition can conflict with domain knowledge, and different methods give different '
             'partitions. Even a randomly built network can have partitions with positive Q. The result should be '
             'compared with outside information (schools, neighborhoods, labels) and tested.</p>'),
        ]),
    ],
    ozet=[
        'Social network analysis treats data as nodes and edges; the real information lies not in the records themselves '
        'but in the relationships between them.',
        'Centrality measures different meanings of "importance": degree counts neighbors, closeness the distance to '
        'everyone, betweenness being a bridge. Bridge nodes stand out by betweenness, not by degree.',
        'The clustering coefficient is the share of neighbors who know each other; small-world networks combine high '
        'clustering with short average paths, and a few shortcuts shorten the paths markedly.',
        'Modularity measures the community structure of a partition as observed minus expected internal edges; methods '
        'such as Louvain increase it, and the result is tested against domain knowledge.',
        'This course focuses on the structure of the graph; tabular records (data mining), ranking (information '
        'retrieval), eigenvalues (linear algebra) and agent decisions (multi-agent systems) belong to the neighboring '
        'courses.',
    ],
    sorular=[
        ('In a star network (one center node tied to four leaf nodes; 5 nodes, 4 edges), compute the degree, betweenness '
         'and closeness of the center and the closeness of a leaf.',
         'The center has degree 4. Betweenness: there are <span class="m">4·3/2 = 6</span> pairs among the four leaves, '
         'and the single shortest path of each passes through the center: 6. Closeness of the center is '
         '<span class="m">4/(1+1+1+1) = 1</span>. A leaf is 1 step from the center and 2 from each of the other three '
         'leaves: <span class="m">4/(1 + 2 + 2 + 2) = 4/7 ≈ 0.57</span>.'),
        ('In the network with edges A–B, B–C, A–C, C–D (a triangle with one pendant node), find the local clustering '
         'coefficient of each node and the transitivity.',
         'A: neighbors B, C, and B–C is tied: 1. B: the same, 1. C: neighbors A, B, D; of 3 possible pairs only A–B is '
         'tied: 1/3. D: degree 1, so 0 by convention. Average <span class="m">(1 + 1 + 1/3 + 0)/4 ≈ 0.58</span>. '
         'Transitivity: one triangle, connected triples <span class="m">1 + 1 + 3 + 0 = 5</span>: '
         '<span class="m">3·1/5 = 0.6</span>.'),
        ('In the network made of two separate edges, A–B and C–D, compute the modularity of the partition {A, B}, {C, D}.',
         '<span class="m">m = 2</span>, total degree 4. Each community has 1 internal edge and degree sum 2: '
         '<span class="m">1/2 − (2/4)<sup>2</sup> = 0.5 − 0.25 = 0.25</span>. The two communities give '
         '<span class="m">Q = 0.5</span>. The network consists of two completely separate pieces, so the partition is very '
         'sharp.'),
        ('In a ring of six people (each tied to the two beside them) the average path length is 1.8. If one edge is added '
         'between two people sitting opposite each other, what does the average path become?',
         'In the ring the distances over the 15 pairs add up to <span class="m">6·1 + 6·2 + 3·3 = 27</span>, and '
         '<span class="m">27/15 = 1.8</span>. The new edge only reduces the distance of that one pair from 3 to 1 (no other '
         'pair gets a shorter path). The total is 25 and the average <span class="m">25/15 ≈ 1.67</span>.'),
        ('In a school network, is the student with the most friends the most influential student? Argue using the '
         'example network of these notes.',
         'Not necessarily. In the example network C and D lead by degree by only 3 against 2, but by betweenness they '
         'lead 6 against 0: they are the only bridges. If the friends of a well-connected student are all in his or her '
         'own group, the student\'s place in carrying information across the network may be limited. Influence should '
         'be studied with the measure that fits the question (degree, closeness, betweenness), and one must remember '
         'that being connected does not mean influencing (homophily).'),
        ('A bank wants (a) to predict which customer will give up a credit card and (b) to find rings of fake accounts that '
         'share the same device and phone number. Which is more a social network analysis question and which more a data '
         'mining question?',
         '(a) is prediction on a table built from each customer\'s own traits (age, spending, tenure), closer to data '
         'mining and machine learning. (b) studies the structure of the links between accounts through shared devices and '
         'numbers: accounts are nodes, sharing is an edge, and one looks for connected components and communities. This is '
         'a social network analysis question. In practice the two are combined: measures taken from the network enter the '
         'prediction model as features.'),
    ],
    ileri=[
        'M. Newman, <em>Networks</em> (2nd ed., 2018): gives degree, centrality, clustering, small-world and modularity '
        'in full mathematical detail; the reference book of the field.',
        'D. Easley and J. Kleinberg, <em>Networks, Crowds, and Markets</em> (2010): explains weak ties, small worlds and '
        'diffusion with everyday examples and little mathematics.',
        'S. Wasserman and K. Faust, <em>Social Network Analysis: Methods and Applications</em> (1994): the classic '
        'textbook of the field; collecting network data, measures and social science methods.',
    ],
)
