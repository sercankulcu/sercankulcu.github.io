# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 27 lecture notes, Big Data Systems: partitioning and replication, MapReduce, consistency with quorums, with worked examples.',
    lead=('A video site logs billions of viewing events every day. They will not fit on one computer\'s disk, and even if '
          'they did, a single computer could not read and summarize them overnight. The solution is to spread both the '
          'data and the work across hundreds of inexpensive machines, but machines will fail and the network connecting '
          'them will break. Big Data Systems teaches how to build systems that still give correct results in spite of '
          'such failures. These notes introduce the course and work through its three core ideas with examples small '
          'enough to compute by hand.'),
    ciktilar=[
        ('Partitioning and replication', 'Compute how many blocks a file is split into and how much storage a given '
                                         'replication factor requires, and distribute keys across partitions.'),
        ('MapReduce', 'Carry out a word count by hand through the map, shuffle and reduce steps, and show how a combiner '
                      'cuts network traffic.'),
        ('Scaling limits', 'Compute how a serial fraction limits the speedup gained by adding machines.'),
        ('Consistency', 'Explain why the quorum rule (W + R > N) prevents stale reads, and illustrate the CAP trade-off '
                        'with an example.'),
        ('Where the course fits', 'Explain what sets big data systems apart from data mining, data science, GPU computing '
                                'and MLOps.'),
    ],
    giris=[
        'A program running on a single machine can take memory, disk and processor for granted; if the machine fails, '
        'the program stops, and that is acceptable. Across hundreds of machines the picture changes. Even if each '
        'machine fails only once every three years on average, among a thousand machines we should expect about one to '
        'fail every day. In big data systems, then, failure is not an exception but part of normal operation, and the '
        'system is designed around it from the start.',
        'The central question of the course splits into two. The first is <em>where does the data live?</em> The data is '
        'cut into blocks and partitions, and each piece is replicated on several machines. The second is <em>where does '
        'the computation run?</em> Since pulling data across the network is expensive, the computation is moved to the '
        'machine that holds the data. Every decision in between is a trade-off: more replicas are safer but cost more, '
        'stronger consistency is slower, and more machines need more coordination.',
        ('h3', 'Scaling up and scaling out'),
        'There are two ways to cope with a growing load. <strong>Scaling up</strong> means making a machine more '
        'powerful (more memory, a faster disk). It is simple, but it hits a ceiling, and the price does not rise in '
        'proportion. <strong>Scaling out</strong> means adding more machines. It is not bound by the ceiling of a single machine, but it hands the software the '
        'job of splitting the data, putting the pieces back together and coping with failures. The course studies the '
        'software that makes this second route work.',
    ],
    cekirdek=[
        dict(baslik='Partitioning and replication', govde=[
            'Data that does not fit on one machine has to be cut into pieces, and this happens in two ways. Distributed '
            'file systems (Google\'s GFS and its open-source counterpart, Hadoop\'s HDFS) cut a large file into fixed-size <em>blocks</em>, while data stores spread records '
            'across <em>partitions</em> according to a key. Either way, each piece is <em>replicated</em> on several '
            'machines so that it survives when a machine fails.',
            ('tanim', 'Replication factor', 'The number of machines that store each block. With a factor of '
             '<span class="m">r</span>, a block remains readable even if as many as <span class="m">r − 1</span> machines '
             'fail at once, and the raw storage needed is <span class="m">r</span> times the size of the data.'),
            ('ornek', 'Cutting a file into blocks', '<p>A 1000 MB file is stored in 128 MB blocks with a replication factor '
             'of <span class="m">r = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Number of blocks.</strong> <span class="m">⌈1000 / 128⌉ = 8</span>. Seven blocks are full '
             '(<span class="m">7 × 128 = 896</span> MB), and the eighth holds the remaining '
             '<span class="m">1000 − 896 = 104</span> MB.</li>'
             '<li><strong>Number of replicas.</strong> <span class="m">8 × 3 = 24</span> block replicas, spread across '
             'the machines in the cluster.</li>'
             '<li><strong>Raw storage.</strong> <span class="m">3 × 1000 = 3000</span> MB, so every byte of data takes up '
             'three times its size on disk.</li>'
             '<li><strong>Durability.</strong> The three replicas of each block are kept on different machines (ideally '
             'in different racks), so the block can still be read even if two machines fail at the same time.</li></ol>'
             '<p>The fact that the eighth block holds only 104 MB is no problem, because no space is reserved for the '
             'unused part of a block.</p>'),
            'The simplest partitioning rule for a data store is to take the hash of the key modulo the number of '
            'partitions: <span class="m">partition = hash(key) mod P</span>. To keep the arithmetic simple, the examples below '
            'use the key itself as its hash: <span class="m">partition = key mod P</span>. The rule is easy to apply and usually spreads keys '
            'evenly, but it runs into trouble as soon as the number of partitions changes.',
            ('ornek', 'Adding a node moves keys', '<p>The user ids are <span class="m">17, 22, 35, 40, 51, 64, 78, 90</span>, '
             'and there are initially <span class="m">P = 4</span> partitions.</p>'
             '<ol class="nt-steps">'
             '<li><strong>With 4 partitions.</strong> The remainders are <span class="m">1, 2, 3, 0, 3, 0, 2, 2</span>, so '
             'partition 0 holds 2 records, partition 1 holds 1, partition 2 holds 3 and partition 3 holds 2, a slightly '
             'uneven spread.</li>'
             '<li><strong>Adding a fifth partition.</strong> The remainders become '
             '<span class="m">2, 2, 0, 0, 1, 4, 3, 0</span>.</li>'
             '<li><strong>Comparison.</strong> Only 22 and 40 stay put, while <span class="m">17, 35, 51, 64, 78, '
             '90</span> all move: 6 of the 8 records end up in a different partition.</li></ol>'
             '<p>Adding just one node relocated most of the records. That is why real systems usually rely on '
             '<em>consistent hashing</em>, or on a large, fixed number of small partitions, so that a new node takes over '
             'only a small share of the data.</p>'),
            ('hata', '<p>Assuming that "the keys are spread evenly, so the load is even too". If one key is very popular '
             '(say, the id of a celebrity user), every request for it lands on the same partition, and that machine '
             'becomes a bottleneck known as a <em>hot spot</em>. Balance has to be judged by the number of requests, not '
             'the number of records.</p>'),
        ]),
        dict(baslik='MapReduce and the limit of scaling', govde=[
            'MapReduce offers a simple model, built on two functions, for processing data spread over thousands of '
            'machines. The programmer writes only the <strong>map</strong> and <strong>reduce</strong> functions, and the '
            'framework takes care of splitting the data, distributing the tasks and rerunning any task that fails. Map '
            'turns each input record into <span class="m">(key, value)</span> pairs; the <strong>shuffle</strong> step '
            'in between brings all pairs with the same key to the same reducer; and reduce collapses the values for each '
            'key into a single result.',
            ('ornek', 'Word count', '<p>Three input lines go to three mappers: '
             '<span class="m">"to be or not to be"</span>, <span class="m">"to do or not to do"</span> and '
             '<span class="m">"be or do"</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Map.</strong> Each word produces a pair <span class="m">(word, 1)</span>. The three lines give '
             '6, 6 and 3 pairs, <span class="m">15</span> pairs in all.</li>'
             '<li><strong>Combiner (optional).</strong> Each mapper sums its own output locally before sending it over '
             'the network. The first mapper sends <span class="m">(to,2) (be,2) (or,1) (not,1)</span>, which is 4 pairs; '
             'the second sends <span class="m">(to,2) (do,2) (or,1) (not,1)</span>, also 4 pairs; and the third sends '
             '<span class="m">(be,1) (or,1) (do,1)</span>, 3 pairs. The number of pairs crossing the network '
             'falls: <span class="m">15 → 11</span>.</li>'
             '<li><strong>Shuffle.</strong> Identical words go to the same reducer: for example, reducer 1 receives '
             '<span class="m">to</span> and <span class="m">be</span>, and reducer 2 receives <span class="m">or</span>, '
             '<span class="m">not</span> and <span class="m">do</span>.</li>'
             '<li><strong>Reduce.</strong> The values are summed: <span class="m">to = 2 + 2 = 4</span>, '
             '<span class="m">be = 2 + 1 = 3</span>, <span class="m">or = 1 + 1 + 1 = 3</span>, '
             '<span class="m">not = 1 + 1 = 2</span>, <span class="m">do = 2 + 1 = 3</span>. The total, '
             '<span class="m">4 + 3 + 3 + 2 + 3 = 15</span>, equals the number of words in the input.</li></ol>'
             '<p>Checking that the counts add up to the number of input words is a useful sanity check.</p>'),
            'MapReduce writes the intermediate result of every step to disk. This makes fault tolerance easy but slows '
            'down iterative jobs. Spark keeps the same map-and-reduce idea but holds intermediate results in memory and, '
            'if a piece is lost, recomputes it from its source, so iterative jobs often run considerably faster.',
            'Both systems were first built to process stored data in batches. <em>Stream processing</em> instead handles an endless '
            'flow of events as they arrive and reports results for time slices called <em>windows</em>. Two times matter here: '
            'when the event happened (<em>event time</em>) and when the record reached the system and was processed '
            '(<em>processing time</em>). Network delays can put the two in different windows, as question 6 shows.',
            ('h3', 'How much do more machines help?'),
            'Suppose a fraction <span class="m">f</span> of a job can be parallelized while the remaining '
            '<span class="m">1 − f</span> stays serial (starting the job, handing out tasks, collecting the final result). The '
            'speedup on <span class="m">n</span> machines is then <span class="m">1 / ((1 − f) + f / n)</span>, a '
            'relation known as Amdahl\'s law.',
            ('ornek', 'The ceiling on speedup', '<p>A job takes 100 minutes on one machine, and 90% of it can be '
             'parallelized (<span class="m">f = 0.9</span>).</p>'
             '<ul><li><span class="m">n = 2</span>: the time is <span class="m">10 + 90/2 = 55</span> minutes, a speedup '
             'of <span class="m">1.82</span> (not 2).</li>'
             '<li><span class="m">n = 10</span>: the time is <span class="m">10 + 9 = 19</span> minutes, a speedup of '
             '<span class="m">5.26</span>.</li>'
             '<li><span class="m">n = 100</span>: the time is <span class="m">10 + 0.9 = 10.9</span> minutes, a speedup of '
             '<span class="m">9.17</span>.</li></ul>'
             '<p>However many machines are added, the speedup can never exceed <span class="m">1 / 0.1 = 10</span>; the '
             '10 serial minutes set the ceiling.</p>'),
            ('hata', '<p>Thinking that "doubling the machines halves the time". In the example above, two machines cut the '
             'time from 100 minutes to 55, not to 50. In real clusters, the network traffic of the shuffle and waiting for the '
             'slowest task (the machine that finishes last) add further time that this calculation leaves out.</p>'),
        ]),
        dict(baslik='Replicas and consistency: quorums', govde=[
            'When a value is replicated on three machines and a write finishes before it has reached all three, the '
            'replicas disagree for a while. Which replica will a reader see? Seeing an old value is called a '
            '<em>stale read</em>. The answer depends on the system\'s '
            '<em>consistency model</em>. The <strong>CAP theorem</strong> (consistency, availability, partition tolerance) sets a limit here: when the network splits in '
            'two, the system has to choose between consistency (every read sees the latest write) and availability '
            '(every request gets a response); it cannot have both.',
            ('tanim', 'Quorum', '<p>Suppose there are <span class="m">N</span> replicas. A write counts as successful once '
             'at least <span class="m">W</span> replicas have acknowledged it, and a read counts as complete once '
             '<span class="m">R</span> replicas have responded. If <span class="m">W + R &gt; N</span>, every set of '
             'replicas read from shares at least one replica with every set written to. Each replica also stores a version number, so the '
             'reader takes the newest of the responses and sees the latest successfully written value. A common choice for both '
             '<span class="m">W</span> and <span class="m">R</span> is a majority of the replicas.</p>'),
            ('ornek', 'Choosing W and R for N = 3', '<p>Three replicas, A, B and C, all start with '
             '<span class="m">x = 1</span> (version 1). Then the value <span class="m">x = 5</span> (version 2) is written '
             'while C happens to be unreachable.</p>'
             '<ol class="nt-steps">'
             '<li><strong>W = 2.</strong> The write reaches A and B, two acknowledgments come back, and the write '
             'succeeds. Now A = version 2, B = version 2 and C = version 1 (stale).</li>'
             '<li><strong>R = 2.</strong> A reader queries two replicas, and there are three possible pairs: '
             '(A, B) → 2, 2; (A, C) → 2, 1; (B, C) → 2, 1. Every pair includes version 2, and the reader takes the highest '
             'version. Since <span class="m">W + R = 4 &gt; 3</span>, a stale read cannot happen.</li>'
             '<li><strong>If W = 1, R = 2.</strong> Suppose the write reaches only A. Now <span class="m">W + R = 3</span>, '
             'so the condition fails. If the reader queries the pair (B, C), both return version 1, so one pair in three '
             '(1/3) reads stale data.</li>'
             '<li><strong>The price.</strong> With <span class="m">W = 2</span>, writes keep working when one machine is '
             'down; with two machines down, writes are refused, giving up availability in favor of consistency.</li></ol>'),
            'The right choice depends on the application. A system that needs fast reads can use <span class="m">R = 1</span> '
            'and <span class="m">W = N</span>, while one that wants writes always to succeed can use '
            '<span class="m">W = 1</span> and live with stale reads. A brief inconsistency in a shopping cart is usually '
            'harmless; in a bank balance it is not. Systems such as Cassandra let these numbers be set for each query.',
            ('hata', '<p>Reading the quorum rule as "stale reads never happen". <span class="m">W + R &gt; N</span> only '
             'guarantees that a read after a successful write returns the current value. If a write stops halfway, '
             'before collecting <span class="m">W</span> acknowledgments, a partial write is left among the replicas and '
             'a read may see it. Concurrent writes and clock differences also need additional mechanisms, such as version '
             'numbers or a consensus protocol.</p>'),
        ]),
    ],
    ozet=[
        'Big data systems cut data too large for one machine into blocks and partitions, then store and process it '
        'across many machines, where failure is treated as normal.',
        'Each block is replicated on <span class="m">r</span> machines, which multiplies storage cost by '
        '<span class="m">r</span> and lets the data survive the loss of up to <span class="m">r − 1</span> machines. '
        'With "hash mod P" partitioning, adding a node moves many keys; consistent hashing reduces this.',
        'MapReduce works in map, shuffle and reduce steps. A combiner cuts network traffic, and Spark speeds up '
        'iterative jobs by keeping intermediate results in memory.',
        'A serial fraction limits the speedup (Amdahl\'s law): a job with 10% serial work can be sped up at most 10 '
        'times.',
        'The condition <span class="m">W + R &gt; N</span> prevents stale reads after successful writes, and when the network splits, the CAP '
        'theorem forces a choice between consistency and availability.',
    ],
    sorular=[
        ('A 500 MB file is stored in 64 MB blocks with a replication factor of 3. How many blocks and block replicas are '
         'there, and how much raw storage is needed?',
         'There are <span class="m">⌈500 / 64⌉ = 8</span> blocks (seven full blocks make up 448 MB, and the eighth holds '
         '52 MB), <span class="m">8 × 3 = 24</span> replicas, and <span class="m">3 × 500 = 1500</span> MB of raw '
         'storage.'),
        ('The keys are <span class="m">5, 8, 11, 14, 17, 20</span>, partitioned by "key mod 3". How many records does '
         'each partition get, and what is the problem?',
         'Every remainder is 2, so partition 2 gets all 6 records and partitions 0 and 1 get none. A regular pattern in '
         'the keys (here they go up in steps of 3) makes the partitioning completely lopsided, and one machine carries '
         'the whole load. The number of partitions or the hash function has to be chosen so that such patterns are '
         'broken up.'),
        ('Perform a word count on the two input lines "a b a" and "b a c". How many pairs cross the network with and '
         'without a combiner, and what is the result?',
         'Without a combiner, <span class="m">3 + 3 = 6</span> pairs are sent. With a combiner, the first mapper sends '
         '<span class="m">(a,2) (b,1)</span>, 2 pairs, and the second sends <span class="m">(b,1) (a,1) (c,1)</span>, 3 '
         'pairs, for a total of 5. The result is <span class="m">a = 3</span>, <span class="m">b = 2</span>, '
         '<span class="m">c = 1</span> (6 in total, the number of words in the input).'),
        ('80% of a job can be parallelized. What is the speedup on 4 machines, and what is the most it can reach as the '
         'number of machines grows without limit?',
         'The speedup is <span class="m">1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5</span>. With unlimited machines the parallel '
         'part shrinks to nothing, so the limit is a speedup of <span class="m">1 / 0.2 = 5</span> times.'),
        ('In a system with N = 5 replicas, which of (W, R) = (3, 3) and (2, 3) prevents stale reads, and why?',
         '(3, 3): <span class="m">3 + 3 = 6 &gt; 5</span>, so the read and write sets share at least one replica and '
         'stale reads cannot occur. (2, 3): <span class="m">2 + 3 = 5</span>, so the condition fails; the write might go '
         'to {A, B} and the read to {C, D, E}, in which case no up-to-date replica is seen.'),
        ('Events with event times (in seconds) <span class="m">1, 2, 6, 7, 8, 11</span> are grouped into 5-second tumbling '
         'windows [0,5), [5,10) and [10,15). How many events fall into each window? If the record with event time 6 is '
         'delayed by 5 seconds and arrives at second 11, does the result change?',
         'The counts are [0,5) → 2 (1 and 2), [5,10) → 3 (6, 7, 8) and [10,15) → 1 (11). With windows based on event time, '
         'the late record still falls into [5,10); that window\'s result merely looks incomplete until the record '
         'arrives. With windows based on processing time, the record arrived at second 11 and is counted in '
         '[10,15) instead. This is why stream processing systems use mechanisms such as watermarks to handle event time '
         'and late data.'),
    ],
    ileri=[
        'M. Kleppmann, <em>Designing Data-Intensive Applications</em> (2017): explains partitioning, replication, '
        'consistency and stream processing from first principles; the best place to start reading.',
        'T. White, <em>Hadoop: The Definitive Guide</em> (4th ed., 2015): a detailed treatment of HDFS and MapReduce, '
        'with example programs.',
        'B. Chambers and M. Zaharia, <em>Spark: The Definitive Guide</em> (2018): a hands-on introduction to DataFrames, '
        'Spark SQL and stream processing.',
    ],
)
