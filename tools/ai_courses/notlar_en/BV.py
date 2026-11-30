# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 27 lecture notes: the question, history and core concepts of Big Data '
             'Systems; partitioning and replication, MapReduce, consistency with quorums; worked examples, overlaps and '
             'differences with neighboring courses.'),
    lead=('A video site records billions of viewing events every day; they do not fit on one computer\'s disk, and even if '
          'they did, one computer could not read and summarize them overnight. The answer is to split both the work and '
          'the data across hundreds of cheap machines, but machines will fail and the network between them will break. '
          'Big data systems teaches how to build systems that give correct results despite those failures. These notes '
          'introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Partitioning and replication', 'Compute how many blocks a file splits into and how much storage a replication '
                                         'factor needs; distribute keys over partitions.'),
        ('MapReduce', 'Run a word count by hand through the map, shuffle and reduce steps; show how a combiner cuts '
                      'network traffic.'),
        ('Scaling limits', 'Compute how a serial fraction limits the speedup from adding machines.'),
        ('Consistency', 'Explain why the quorum rule (W + R > N) prevents stale reads; describe the CAP trade-off with '
                        'an example.'),
        ('Place of the course', 'State what separates big data systems from data mining, data science, GPU computing '
                                'and MLOps.'),
    ],
    giris=[
        'For a program on a single machine, memory, disk and processor are ready-made resources; if the machine fails, the '
        'program stops, and that is acceptable. On hundreds of machines the situation changes: even if each machine has '
        'a small chance of failing in a year, out of a thousand machines one is expected to fail every day. So in big '
        'data systems failure is not an exception but part of normal operation, and the system is designed for it from '
        'the start.',
        'We can split the question of the course into two parts. The first is <em>where does the data live?</em> The data '
        'is cut into blocks and partitions, and every piece is replicated on several machines. The second is <em>where '
        'does the computation run?</em> Because pulling data across the network is expensive, the computation is moved to '
        'the machine where the data sits. Every decision between the two parts is a trade-off: more replicas are safer '
        'but cost more, stricter consistency is slower, and more machines mean more coordination.',
        ('h3', 'Scaling up and scaling out'),
        'A growing load can be met in two ways. <strong>Scaling up</strong> means making the machine stronger (more memory, '
        'a faster disk); it is simple but has a ceiling, and the price does not grow linearly. <strong>Scaling '
        'out</strong> means adding machines; it has no ceiling, but it pushes the work of splitting the data, putting the '
        'pieces back together and handling failures onto software. The course studies the software of the second route.',
    ],
    cekirdek=[
        dict(baslik='Partitioning and replication', govde=[
            'If the data does not fit on one machine we must cut it into pieces. This comes in two forms. In distributed '
            'file systems (GFS, HDFS) a large file is cut into fixed-size <em>blocks</em>. In data stores, records are '
            'spread over <em>partitions</em> by a key. In both cases every piece is <em>replicated</em> on several '
            'machines so that it is not lost when a machine fails.',
            ('tanim', 'Replication factor', 'The number of machines that store each block. With factor '
             '<span class="m">r</span>, a block stays readable even if up to <span class="m">r − 1</span> machines fail '
             'at the same time; the raw storage requirement is <span class="m">r</span> times the data size.'),
            ('ornek', 'Cutting a file into blocks', '<p>A 1000 MB file is stored with 128 MB blocks and replication factor '
             '<span class="m">r = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Number of blocks.</strong> <span class="m">⌈1000 / 128⌉ = 8</span>: seven blocks are full '
             '(<span class="m">7 × 128 = 896</span> MB) and the eighth holds <span class="m">1000 − 896 = 104</span> MB.</li>'
             '<li><strong>Number of replicas.</strong> <span class="m">8 × 3 = 24</span> block replicas, spread over the '
             'machines of the cluster.</li>'
             '<li><strong>Raw storage.</strong> <span class="m">3 × 1000 = 3000</span> MB: three times the space is paid '
             'for each byte of data.</li>'
             '<li><strong>Durability.</strong> The three replicas of a block sit on different machines (preferably '
             'different racks); even if two machines fail at once, the block can be read.</li></ol>'
             '<p>That the eighth block holds only 104 MB is not a problem: no space is reserved for the unused part of a '
             'block.</p>'),
            'The simplest partitioning rule in a data store is to take the hash of the key modulo the number of partitions: '
            '<span class="m">partition = key mod P</span>. The rule is easy and usually spreads keys evenly, but it runs '
            'into trouble when the number of partitions changes.',
            ('ornek', 'Adding a node moves keys', '<p>The user ids are <span class="m">17, 22, 35, 40, 51, 64, 78, 90</span>; '
             'at first there are <span class="m">P = 4</span> partitions.</p>'
             '<ol class="nt-steps">'
             '<li><strong>With 4 partitions.</strong> The remainders are <span class="m">1, 2, 3, 0, 3, 0, 2, 2</span>. '
             'Partition 0 holds 2 records, partition 1 holds 1, partition 2 holds 3, partition 3 holds 2 (a slightly '
             'uneven spread).</li>'
             '<li><strong>We add a fifth partition.</strong> The new remainders are '
             '<span class="m">2, 2, 0, 0, 1, 4, 3, 0</span>.</li>'
             '<li><strong>Comparison.</strong> Only 22 and 40 stay where they were; <span class="m">17, 35, 51, 64, 78, '
             '90</span> move, that is 6 of the 8 records go to a different partition.</li></ol>'
             '<p>Adding a single node moved most of the records. That is why real systems usually use <em>consistent '
             'hashing</em> or a fixed, large number of small partitions, so that adding a node moves only a small share '
             'of the data.</p>'),
            ('hata', '<p>Assuming that "we spread the keys evenly, so the load is even too". If one key is very popular (the '
             'id of a celebrity user, say), all requests for it land on one partition and that machine becomes the '
             'bottleneck; this is called a <em>hot spot</em>. The spread must be judged by the number of requests, not '
             'the number of records.</p>'),
        ]),
        dict(baslik='MapReduce and the limit of scaling', govde=[
            'MapReduce offers a simple two-function model for processing data spread over thousands of machines. The '
            'programmer writes only the <strong>map</strong> and <strong>reduce</strong> functions; splitting the data, '
            'distributing the tasks and rerunning a failed task are the framework\'s job. Map produces '
            '<span class="m">(key, value)</span> pairs from each input record. The <strong>shuffle</strong> step in '
            'between gathers the pairs with the same key at the same reducer. Reduce collapses the values of each key '
            'into one result.',
            ('ornek', 'Word count', '<p>Three input lines go to three mappers: '
             '<span class="m">"to be or not to be"</span>, <span class="m">"to do or not to do"</span>, '
             '<span class="m">"be or do"</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Map.</strong> For every word, <span class="m">(word, 1)</span> is produced. The lines give 6, 6 '
             'and 3 pairs: <span class="m">15</span> pairs in all.</li>'
             '<li><strong>Combiner (optional).</strong> Each mapper adds up its own output locally before sending it over '
             'the network. The first mapper sends <span class="m">(to,2) (be,2) (or,1) (not,1)</span> = 4 pairs, the '
             'second <span class="m">(to,2) (do,2) (or,1) (not,1)</span> = 4 pairs, the third '
             '<span class="m">(be,1) (or,1) (do,1)</span> = 3 pairs. The number of pairs on the network goes '
             '<span class="m">15 → 11</span>.</li>'
             '<li><strong>Shuffle.</strong> The same words go to the same reducer; for example reducer 1 gets '
             '<span class="m">to</span> and <span class="m">be</span>, reducer 2 gets <span class="m">or</span>, '
             '<span class="m">not</span> and <span class="m">do</span>.</li>'
             '<li><strong>Reduce.</strong> The values are added: <span class="m">to = 2 + 2 = 4</span>, '
             '<span class="m">be = 2 + 1 = 3</span>, <span class="m">or = 1 + 1 + 1 = 3</span>, '
             '<span class="m">not = 1 + 1 = 2</span>, <span class="m">do = 2 + 1 = 3</span>. The total is '
             '<span class="m">4 + 3 + 3 + 2 + 3 = 15</span>, the number of words in the input.</li></ol>'
             '<p>That the counts add up to the number of input words is a good sanity check.</p>'),
            'In MapReduce the intermediate result of every step is written to disk; this makes fault tolerance easy but '
            'iterative jobs slow. Spark keeps the same map-and-reduce idea, holds intermediate results in memory and '
            'recomputes a lost piece from its source. As a result iterative jobs are often markedly faster.',
            ('h3', 'How much do more machines help?'),
            'If a fraction <span class="m">f</span> of a job can be parallelized and the remaining '
            '<span class="m">1 − f</span> stays serial (reading the input, shuffling, waiting for the slowest task), the '
            'speedup on <span class="m">n</span> machines is <span class="m">1 / ((1 − f) + f / n)</span>; this relation '
            'is called Amdahl\'s law.',
            ('ornek', 'The ceiling on speedup', '<p>A job takes 100 minutes on one machine and 90% of it can be parallelized '
             '(<span class="m">f = 0.9</span>).</p>'
             '<ul><li><span class="m">n = 2</span>: time <span class="m">10 + 90/2 = 55</span> minutes, speedup '
             '<span class="m">1.82</span> (not 2).</li>'
             '<li><span class="m">n = 10</span>: time <span class="m">10 + 9 = 19</span> minutes, speedup '
             '<span class="m">5.26</span>.</li>'
             '<li><span class="m">n = 100</span>: time <span class="m">10 + 0.9 = 10.9</span> minutes, speedup '
             '<span class="m">9.17</span>.</li></ul>'
             '<p>No matter how many machines are added, the speedup cannot pass <span class="m">1 / 0.1 = 10</span>; the '
             'serial 10 minutes set the ceiling.</p>'),
            ('hata', '<p>Saying "if I double the machines the time halves". In the example above two machines cut the time '
             'from 100 to 55 minutes, not to 50. And in real clusters the shuffle and the slowest task (the machine that '
             'finishes last) make the serial fraction even larger.</p>'),
        ]),
        dict(baslik='Replicas and consistency: quorums', govde=[
            'If a value is replicated on three machines and a write ends before reaching all three, the replicas differ for '
            'a while. Which replica will a reader see? The answer is the system\'s <em>consistency model</em>. The '
            '<strong>CAP theorem</strong> sets a limit: when the network splits in two, the system must choose either '
            'consistency (every read sees the latest write) or availability (every request gets an answer); it cannot give '
            'both.',
            ('tanim', 'Quorum', '<p>Let there be <span class="m">N</span> replicas. A write counts as successful when at '
             'least <span class="m">W</span> replicas acknowledge it, and a read counts as complete when '
             '<span class="m">R</span> replicas have answered. If <span class="m">W + R &gt; N</span>, every read set '
             'overlaps every write set in at least one replica, so a read sees the latest written value.</p>'),
            ('ornek', 'Choosing W and R for N = 3', '<p>There are three replicas A, B and C, all starting with '
             '<span class="m">x = 1</span> (version 1). The value <span class="m">x = 5</span> (version 2) is written, but C '
             'is unreachable at that moment.</p>'
             '<ol class="nt-steps">'
             '<li><strong>W = 2.</strong> The write reaches A and B, two acknowledgments arrive, the write succeeds. State: '
             'A = version 2, B = version 2, C = version 1 (stale).</li>'
             '<li><strong>R = 2.</strong> A reader asks two replicas; there are three possible pairs: '
             '(A, B) → 2, 2; (A, C) → 2, 1; (B, C) → 2, 1. All three pairs include version 2, and the highest version is '
             'taken. Because <span class="m">W + R = 4 &gt; 3</span>, a stale read is impossible.</li>'
             '<li><strong>If W = 1, R = 2.</strong> Let the write reach only A. <span class="m">W + R = 3</span>, the '
             'condition fails. If the reader asks the pair (B, C), both return version 1: one of the three pairs (1/3) '
             'reads stale data.</li>'
             '<li><strong>The price.</strong> With <span class="m">W = 2</span> writes continue even if one machine is '
             'down; if two are down, the write is refused (availability is given up for consistency).</li></ol>'),
            'The choice depends on the application. A system that wants fast reads can take <span class="m">R = 1</span>, '
            '<span class="m">W = N</span>; a system that wants writes to always succeed can take '
            '<span class="m">W = 1</span> and accept stale reads. In a shopping cart a brief inconsistency is usually '
            'harmless; in a bank balance it is not. In systems such as Cassandra these numbers can be set per query.',
            ('hata', '<p>Reading the quorum rule as "stale reads never happen". <span class="m">W + R &gt; N</span> only '
             'says that after a successful write the value read is current. If a write stops halfway without collecting '
             '<span class="m">W</span> acknowledgments, a partial write remains among the replicas and a read may see it; '
             'concurrent writes and clock differences also need extra mechanisms (version numbers, a consensus '
             'protocol).</p>'),
        ]),
    ],
    ozet=[
        'Big data systems cut data that does not fit on one machine into blocks and partitions and store and process it on '
        'many machines; failure is treated as normal in this setting.',
        'Every block is replicated on <span class="m">r</span> machines: storage cost grows <span class="m">r</span> times, '
        'and up to <span class="m">r − 1</span> machine losses are survived. With "key mod P" partitioning, adding a '
        'node moves many keys; consistent hashing reduces this.',
        'MapReduce works through map, shuffle and reduce; a combiner reduces network traffic, and Spark speeds up '
        'iterative jobs by keeping intermediate results in memory.',
        'A serial fraction limits the speedup (Amdahl): a job with 10% serial work can be sped up at most 10 times.',
        'The condition <span class="m">W + R &gt; N</span> prevents stale reads; the CAP theorem forces a choice between '
        'consistency and availability when the network splits.',
    ],
    sorular=[
        ('A 500 MB file is stored with 64 MB blocks and replication factor 3. How many blocks, how many block replicas '
         'and how much raw storage are needed?',
         'Number of blocks <span class="m">⌈500 / 64⌉ = 8</span> (seven full blocks make 448 MB, the eighth holds 52 MB). '
         'Replicas <span class="m">8 × 3 = 24</span>. Raw storage <span class="m">3 × 500 = 1500</span> MB.'),
        ('The keys are <span class="m">5, 8, 11, 14, 17, 20</span> and the partitioning is "key mod 3". How many records '
         'does each partition get? What is wrong with this?',
         'All remainders are 2: partition 2 gets 6 records, partitions 0 and 1 get none. A common pattern in the keys '
         '(here they rise by 3) makes the partitioning completely uneven; one machine takes the whole load. The number '
         'of partitions or the hash function must be chosen so that such patterns are broken up.'),
        ('Run a word count on the two input lines "a b a" and "b a c". How many pairs go over the network without and with a '
         'combiner? What is the result?',
         'Without a combiner <span class="m">3 + 3 = 6</span> pairs go. With a combiner the first mapper sends '
         '<span class="m">(a,2) (b,1)</span> = 2 pairs, the second <span class="m">(b,1) (a,1) (c,1)</span> = 3 pairs; '
         'total 5. Result: <span class="m">a = 3</span>, <span class="m">b = 2</span>, <span class="m">c = 1</span> '
         '(total 6, the number of words in the input).'),
        ('80% of a job can be parallelized. What is the speedup on 4 machines? What is the most it can reach as the number '
         'of machines goes to infinity?',
         'The speedup is <span class="m">1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5</span>. With infinitely many machines the '
         'parallel part shrinks to zero: the limit is <span class="m">1 / 0.2 = 5</span> times.'),
        ('In a system with N = 5 replicas, which of (W, R) = (3, 3) and (2, 3) prevents stale reads? Why?',
         '(3, 3): <span class="m">3 + 3 = 6 &gt; 5</span>, the read and write sets overlap in at least one replica, so '
         'there are no stale reads. (2, 3): <span class="m">2 + 3 = 5</span>, the condition fails; the write may go to '
         '{A, B} and the read to {C, D, E}, and no up-to-date replica is seen.'),
        ('Events with event times (in seconds) <span class="m">1, 2, 6, 7, 8, 11</span> are grouped into 5-second tumbling '
         'windows: [0,5), [5,10), [10,15). How many events are in each window? If a record with event time 6 is delayed '
         'by 3 seconds in processing and arrives at second 9, does the result change?',
         'Counts: [0,5) → 2 (1 and 2), [5,10) → 3 (6, 7, 8), [10,15) → 1 (11). With windows by event time the late '
         'record still falls in [5,10); only that window\'s result looks incomplete until the record arrives. With '
         'windows by processing time the record arrived at second 9 and may be written to a different window. This is why '
         'stream systems use mechanisms such as watermarks to deal with event time and late data.'),
    ],
    ileri=[
        'M. Kleppmann, <em>Designing Data-Intensive Applications</em> (2017): covers partitioning, replication, consistency '
        'and stream processing together with their principles; the best single source for the course.',
        'T. White, <em>Hadoop: The Definitive Guide</em> (4th ed., 2015): treats HDFS and MapReduce in detail, with '
        'example programs.',
        'B. Chambers and M. Zaharia, <em>Spark: The Definitive Guide</em> (2018): shows DataFrames, Spark SQL and stream '
        'processing in hands-on form.',
    ],
)
