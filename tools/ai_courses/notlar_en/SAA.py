# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 30 lecture notes, Social Network Analysis: centrality, clustering and small worlds, community detection and modularity, with worked examples.',
    lead=('Imagine asking every student in a school "who are your closest friends?" and writing down the answers. What we '
          'end up with is a record not of the students\' characteristics but of the relationships between them. Social '
          'network analysis studies the graph that such relationships form: who is at the center of the network, who '
          'connects two groups, where the groups divide, and how a rumor travels from person to person. These notes '
          'introduce the course and work through its three core ideas on a six-node network, with examples you can '
          'compute by hand.'),
    ciktilar=[
        ('Building a network', 'Represent relationship data as a graph of nodes and edges, and compute degree and density.'),
        ('Centrality', 'Compute degree, closeness and betweenness centrality by hand on a small network, and explain why '
                       'they sometimes disagree.'),
        ('Clustering and paths', 'Compute the clustering coefficient and the average path length, and show how a single '
                                 'shortcut shortens the average path.'),
        ('Community detection', 'Compute the modularity of a partition and use it to compare two partitions.'),
        ('Where the course fits', 'Explain how social network analysis differs from data mining, information retrieval, '
                                'linear algebra and multi-agent systems.'),
    ],
    giris=[
        'Most data analysis treats the rows as independent, with each customer or each patient as a separate record. In '
        'network data the real information lies between the records. Knowing two people\'s ages tells us nothing about '
        'whether they are friends; friendship is a separate table that needs its own mathematics. The course therefore '
        'teaches you to think about data in two parts: nodes (who) and edges (who is connected to whom).',
        'The questions the course asks fall into three groups. <em>Importance:</em> which nodes occupy critical positions '
        'in the network? <em>Structure:</em> does the network consist of clusters or of one connected whole, and how many '
        'steps separate two people chosen at random? <em>Process:</em> how do news, fashions or diseases spread through '
        'it? The three core sections below deal with importance (centrality) and then with structure (clustering, small '
        'worlds and communities); in the course, diffusion models are built on top of these structures '
        '(for example SIR, which divides people into susceptible, infected and recovered).',
        ('h3', 'The example network used in these notes'),
        'All three sections use the same small network of six people and seven friendships. A, B and C all know one '
        'another, as do D, E and F, and the only link between the two groups is the tie between C and D. The edges are '
        '<span class="m">A–B, A–C, B–C, C–D, D–E, D–F, E–F</span>, and the network is undirected and unweighted. Real '
        'networks have thousands of nodes, but the reasoning is the same; the computation is simply left to software such '
        'as NetworkX.',
        ('tablo', ['Node', 'Neighbors', 'Degree'],
         [['A', 'B, C', '2'], ['B', 'A, C', '2'], ['C', 'A, B, D', '3'], ['D', 'C, E, F', '3'], ['E', 'D, F', '2'],
          ['F', 'D, E', '2']]),
        'The degrees sum to <span class="m">2 + 2 + 3 + 3 + 2 + 2 = 14</span>, which is twice the number of edges '
        '(<span class="m">m = 7</span>), because every edge adds to the degree of two nodes. With '
        '<span class="m">6·5/2 = 15</span> possible edges, the density of the network is '
        '<span class="m">7/15 ≈ 0.47</span>.',
    ],
    cekirdek=[
        dict(baslik='Centrality: who is important?', govde=[
            '"Important" can mean several things. A node may matter because it has many neighbors, because it can reach '
            'everyone in a few steps, or because it lies on the paths between other nodes. Each of these ideas leads to a '
            'different centrality measure.',
            ('tanim', 'Three centrality measures', '<p><strong>Degree:</strong> the number of neighbors a node has. '
             '<strong>Closeness:</strong> <span class="m">(n − 1) / Σ d(v, u)</span>, where '
             '<span class="m">d(v, u)</span> is the length of the shortest path between v and u; a high value means the '
             'node is close to everyone. <strong>Betweenness:</strong> how many of the shortest paths between other pairs '
             'of nodes pass through this node, where a pair with several shortest paths shares its count equally among '
             'them.</p>'),
            ('ornek', 'Centrality in the six-node network', '<p>Using the network above, we first list the distances from '
             'each node to the other five and add them up.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Node C.</strong> A, B and D are one step away, and E and F two steps. The total is '
             '<span class="m">1 + 1 + 1 + 2 + 2 = 7</span>, so the closeness is <span class="m">5/7 ≈ 0.71</span>. D gives the '
             'same result.</li>'
             '<li><strong>Node A.</strong> B and C are one step away, D is two (A–C–D), and E and F are three (A–C–D–E). The '
             'total is <span class="m">1 + 1 + 2 + 3 + 3 = 10</span>, so the closeness is <span class="m">5/10 = 0.50</span>. '
             'B, E and F have the same value.</li>'
             '<li><strong>Betweenness of C.</strong> Every path between {A, B} and {D, E, F} passes through C. That makes '
             '<span class="m">2 × 3 = 6</span> pairs, each with a single shortest path, and no other pair uses C as an '
             'intermediate node, so the betweenness of C is 6. The same holds for D.</li>'
             '<li><strong>Betweenness of A.</strong> A does not lie in the middle of any pair\'s path, so its betweenness is '
             '0, and the same goes for B, E and F.</li>'
             '<li><strong>Normalizing.</strong> With n = 6 nodes the largest possible betweenness is '
             '<span class="m">(n − 1)(n − 2)/2 = 10</span>, so C scores <span class="m">6/10 = 0.6</span>.</li></ol>'
             '<p>C and D come out as the two most important nodes on all three measures, but betweenness shows the gap most '
             'clearly: by degree the contrast is 3 to 2, by betweenness 6 to 0. C and D are the only nodes holding the two '
             'groups together, and if either one leaves the network, the groups are cut off from each other.</p>'),
            'This small example shows why the course teaches more than one measure. A person with many followers on social '
            'media (high degree) is not necessarily the person who connects different communities (high betweenness). The '
            'same point underlies Granovetter\'s finding on "the strength of weak ties": a single acquaintance who links two '
            'groups can be a more valuable source of information than many close ties within one group.',
            'A node can also be important because important nodes point to it. PageRank applies this idea to directed '
            'networks, and the <a href="Chapter_28_PageRank_Simulator.html">PageRank simulator</a> shows how adding a single '
            'link changes the ranking.',
            ('hata', '<p>Treating one measure as "the" centrality, or comparing raw values across different networks. A '
             'betweenness of 6 means nothing on its own: it is large in a 6-node network and tiny in a 1000-node one. Values '
             'should be compared among the nodes of the same network, or normalized as above. The measure must also fit the '
             'question: closeness suits questions about how quickly information spreads, and betweenness suits finding the '
             'people who connect groups.</p>'),
        ]),
        dict(baslik='Clustering and the small world', govde=[
            'In real social networks, a friend of a friend is quite likely to be a friend as well. This tendency, called '
            '<em>triadic closure</em>, produces many triangles, and the clustering coefficient expresses it as a number.',
            ('tanim', 'Clustering coefficient', '<p>The <strong>local clustering coefficient</strong> of a node is the '
             'fraction of pairs of its neighbors that are connected to each other: <span class="m">C<sub>v</sub> = (number of edges among '
             'neighbors) / (k(k − 1)/2)</span>, where k is the node\'s degree. By convention, a node of degree 0 or 1 is given '
             'the value 0. For the network as a whole we use either the average of the local values or the '
             '<strong>transitivity</strong>, <span class="m">3 × (number of triangles) / (number of connected '
             'triples)</span>.</p>'),
            ('ornek', 'Clustering in the same network', '<p>We return to the six-node network.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Node A.</strong> Its neighbors are B and C, which are connected to each other (B–C), so 1 of the '
             '<span class="m">2·1/2 = 1</span> possible edges is present and <span class="m">C<sub>A</sub> = 1</span>. The '
             'same holds for B and, by the same reasoning, for E and F.</li>'
             '<li><strong>Node C.</strong> Its neighbors are A, B and D, and of the <span class="m">3·2/2 = 3</span> possible '
             'pairs only A–B is connected, so <span class="m">C<sub>C</sub> = 1/3</span>. The same holds for D.</li>'
             '<li><strong>Average of the local values.</strong> <span class="m">(1 + 1 + 1/3 + 1/3 + 1 + 1)/6 = 4.67/6 '
             '≈ 0.78</span>.</li>'
             '<li><strong>Transitivity.</strong> There are two triangles (ABC and DEF). The connected triples, each '
             'consisting of a node and two of its neighbors, number <span class="m">1 + 1 + 3 + 3 + 1 + 1 = 10</span>, so the '
             'transitivity is <span class="m">3·2/10 = 0.6</span>.</li></ol>'
             '<p>The two definitions give 0.78 and 0.6 for the same network. The bridge nodes C and D belong to few '
             'triangles but form many triples, and they carry more weight in the transitivity.</p>'),
            ('h3', 'Short paths: the small world'),
            'In Milgram\'s letter experiment, letters were passed from acquaintance to acquaintance toward a stranger, and those that '
            'arrived had taken only a few steps: even in very large networks, the path between two people is usually short. Watts and Strogatz showed that a handful of "shortcut" edges is enough to '
            'achieve this: most edges stay local, keeping clustering high, while a few jump far, making the average path '
            'short. Networks that combine high clustering with a short average path are called <em>small-world</em> '
            'networks.',
            ('ornek', 'The effect of a single shortcut', '<p>Eight people sit in a ring, and each knows only the two people '
             'next to them. We compute the average path length.</p>'
             '<ol class="nt-steps">'
             '<li><strong>The ring.</strong> From any one person, the distances to the other seven are '
             '<span class="m">1, 1, 2, 2, 3, 3, 4</span>, which add up to 16. Since all the nodes are equivalent, the average '
             'path length is <span class="m">16/7 ≈ 2.29</span>.</li>'
             '<li><strong>The shortcut.</strong> Now add a single edge between two people sitting opposite each other (nodes '
             '0 and 4). The average distance over all pairs drops to <span class="m">55/28 ≈ 1.96</span>.</li>'
             '<li><strong>Comparison.</strong> One edge shortened the average path by about 14%. The difference is visible '
             'even in a ring of 8, and the larger the ring, the more pronounced the effect of shortcuts becomes.</li></ol>'),
            ('hata', '<p>Taking "small world" to mean that the network is small. The network may have millions of nodes; '
             'what is small is the average path length. Nor do high clustering and short paths exclude each other: a random '
             'graph has short paths but low clustering, and a regular ring in which everyone is tied to several nearest neighbors has high clustering but long paths (with only two neighbors each, as above, there are no triangles and clustering is 0). The '
             'small-world model captures both properties at once.</p>'),
        ]),
        dict(baslik='Community detection and modularity', govde=[
            'Nodes in social networks often form groups, such as classes, neighborhoods or circles with shared interests. '
            'A <em>community</em> is a group of nodes that are densely connected to one another and only sparsely to the '
            'rest of the network. Dividing a network into communities requires a criterion for judging how good a '
            'partition is, and the most common one is the <strong>modularity</strong> of Newman and Girvan.',
            ('tanim', 'Modularity', '<p>For a network with <span class="m">m</span> edges, the modularity of a '
             'partition is <span class="m">Q = Σ<sub>c</sub> [ L<sub>c</sub>/m − (d<sub>c</sub> / 2m)<sup>2</sup> ]</span>, '
             'where <span class="m">L<sub>c</sub></span> is the number of edges inside community c and '
             '<span class="m">d<sub>c</sub></span> is the sum of the degrees of its nodes. The first term is the fraction of '
             'edges that fall inside communities, and the second is the fraction we would expect if the edges were placed at '
             'random while keeping every node\'s degree the same. The larger Q is, the more clear-cut the partition.</p>'),
            ('ornek', 'Comparing partitions', '<p>In the six-node network <span class="m">m = 7</span> and the total degree '
             'is <span class="m">2m = 14</span>. We test three partitions.</p>'
             '<ol class="nt-steps">'
             '<li><strong>{A, B, C} and {D, E, F}.</strong> Each community has 3 internal edges and a degree sum of '
             '<span class="m">2 + 2 + 3 = 7</span>, so each contributes '
             '<span class="m">3/7 − (7/14)<sup>2</sup> = 0.4286 − 0.25 = 0.1786</span>, and '
             '<span class="m">Q = 2 × 0.1786 ≈ 0.357</span>.</li>'
             '<li><strong>{A, B, C, D} and {E, F}.</strong> The first community has 4 internal edges (A–B, A–C, B–C, C–D) '
             'and a degree sum of 10, the second 1 internal edge (E–F) and a degree sum of 4. Then '
             '<span class="m">Q = (4/7 − (10/14)<sup>2</sup>) + (1/7 − (4/14)<sup>2</sup>) ≈ 0.061 + 0.061 ≈ 0.122</span>.</li>'
             '<li><strong>Everyone in one community.</strong> With <span class="m">L<sub>c</sub> = 7</span> and '
             '<span class="m">d<sub>c</sub> = 14</span>, <span class="m">Q = 7/7 − (14/14)<sup>2</sup> = 0</span>.</li></ol>'
             '<p>The best partition (0.357) is the split into two triangles that we would also choose by eye. Moving D into '
             'C\'s group pulls the bridge inside a community but leaves the edges D–E and D–F outside, so the score drops. A single '
             'large community scores 0 because it explains no structure at all.</p>'),
            'Community detection algorithms try to make this measure as large as possible. The Louvain method checks, node '
            'by node, whether moving a node into a neighbor\'s community would raise Q; once no improving moves are left, it '
            'merges each community into a single node and repeats the process one level up. This makes it fast even on '
            'networks with millions of nodes. Testing the three partitions above by hand is a small-scale version of what '
            'the algorithm does.',
            ('hata', '<p>Assuming that the partition an algorithm finds is the "real" set of groups. Modularity is only a '
             'score: the highest-scoring partition may contradict what is known about the domain, and different methods '
             'produce different partitions. Even a randomly generated network can have partitions with positive Q. The '
             'result should be checked against outside information (schools, neighborhoods, labels) and tested.</p>'),
        ]),
    ],
    ozet=[
        'Social network analysis treats data as nodes and edges; the real information lies not in the records themselves '
        'but in the relationships between them.',
        'Centrality measures capture different meanings of "importance": degree counts neighbors, closeness measures '
        'how short the paths to everyone are, and betweenness measures how much a node acts as a bridge. Betweenness shows '
        'bridge nodes most clearly.',
        'The clustering coefficient is the fraction of a node\'s neighbors who know each other. Small-world networks '
        'combine high clustering with short average paths, and a few shortcuts shorten the paths considerably.',
        'Modularity measures the community structure of a partition as the observed minus the expected number of internal '
        'edges; methods such as Louvain try to maximize it, and the result should be checked against domain knowledge.',
        'This course focuses on the structure of the graph; tabular records (data mining), ranking (information '
        'retrieval), eigenvalues (linear algebra) and agents\' decisions (multi-agent systems) belong to neighboring '
        'courses.',
    ],
    sorular=[
        ('In a star network (one central node connected to four leaves, giving 5 nodes and 4 edges), compute the degree, '
         'betweenness and closeness of the center, and the closeness of a leaf.',
         'The center has degree 4. For betweenness, there are <span class="m">4·3/2 = 6</span> pairs of leaves, and the '
         'single shortest path between each pair passes through the center, so the betweenness is 6. The closeness of the '
         'center is <span class="m">4/(1+1+1+1) = 1</span>. A leaf is 1 step from the center and 2 from each of the other '
         'three leaves, so its closeness is <span class="m">4/(1 + 2 + 2 + 2) = 4/7 ≈ 0.57</span>.'),
        ('For the network with edges A–B, B–C, A–C and C–D (a triangle with one pendant node), find the local clustering '
         'coefficient of each node and the transitivity.',
         'A has neighbors B and C, which are connected, so its value is 1; B likewise has 1. C has neighbors A, B and D, '
         'and of the 3 possible pairs only A–B is connected, giving 1/3. D has degree 1, so by convention its value is 0. '
         'The average is <span class="m">(1 + 1 + 1/3 + 0)/4 ≈ 0.58</span>. For transitivity, there is one triangle and '
         '<span class="m">1 + 1 + 3 + 0 = 5</span> connected triples, so it is <span class="m">3·1/5 = 0.6</span>.'),
        ('For the network made up of two separate edges, A–B and C–D, compute the modularity of the partition {A, B}, {C, D}.',
         'Here <span class="m">m = 2</span> and the total degree is 4. Each community has 1 internal edge and a degree sum '
         'of 2, contributing <span class="m">1/2 − (2/4)<sup>2</sup> = 0.5 − 0.25 = 0.25</span>, so the two communities '
         'together give <span class="m">Q = 0.5</span>. The network consists of two completely separate pieces, so the '
         'partition is very clear-cut.'),
        ('In a ring of six people, each connected to the two beside them, the average path length is 1.8. If one edge is '
         'added between two people sitting opposite each other, what does the average path length become?',
         'In the ring, the distances over the 15 pairs add up to <span class="m">6·1 + 6·2 + 3·3 = 27</span>, and '
         '<span class="m">27/15 = 1.8</span>. The new edge shortens the distance for that one pair only, from 3 to 1 (no '
         'other pair gets a shorter path), so the total becomes 25 and the average <span class="m">25/15 ≈ 1.67</span>.'),
        ('In a school network, is the student with the most friends also the most influential? Use the example network from '
         'these notes in your answer.',
         'Not necessarily. In the example network C and D lead by degree only 3 to 2, but by betweenness they lead 6 to 0, '
         'because they are the only bridges. If all of a popular student\'s friends belong to the student\'s own group, '
         'that student may play only a limited role in carrying information across the network. Influence should be '
         'studied with the measure that fits the question (degree, closeness or betweenness), keeping in mind that being '
         'connected is not the same as having influence: similar people tend to become friends anyway (this is called '
         '<em>homophily</em>).'),
        ('A bank wants (a) to predict which customers will cancel their credit cards and (b) to find rings of fake accounts '
         'that share the same devices and phone numbers. Which of these is more a social network analysis question, and '
         'which more a data mining question?',
         '(a) is a prediction made from a table of each customer\'s own characteristics (age, spending, length of '
         'relationship), which is closer to data mining and machine learning. (b) examines the structure of the links that '
         'shared devices and numbers create between accounts: accounts are nodes, sharing is an edge, and we look for '
         'connected components (pieces that are linked inside but cut off from the rest) and communities. That makes it a social network analysis question. In practice the two are '
         'combined, with measures computed from the network fed into the prediction model as features.'),
    ],
    ileri=[
        'M. Newman, <em>Networks</em> (2nd ed., 2018): the standard reference of the field, covering degree, centrality, '
        'clustering, small worlds and modularity in full mathematical detail.',
        'D. Easley and J. Kleinberg, <em>Networks, Crowds, and Markets</em> (2010): explains weak ties, small worlds and '
        'diffusion through everyday examples and with little mathematics.',
        'S. Wasserman and K. Faust, <em>Social Network Analysis: Methods and Applications</em> (1994): the classic '
        'textbook of the field, covering the collection of network data, network measures and social-science methods.',
    ],
)
