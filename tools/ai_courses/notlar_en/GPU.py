# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 37 lecture notes: the question, history and core concepts of GPU '
             'Programming and Parallel Computing; the thread model, the memory hierarchy and tiling, Amdahl\'s law and '
             'speedup; worked examples, overlaps and differences with neighboring courses.'),
    lead=('Two arrays of two million numbers have to be added element by element. A single processor core does it one '
          'element after another, yet every addition is independent of the others and all of them are the same operation. '
          'GPU programming is the course about spreading this kind of work over thousands of threads. But fast code is '
          'more than splitting the work: the data has to sit in the right memory, and the gain has to be measured '
          'honestly. These notes introduce the course and work through its three core ideas with small examples you can '
          'compute by hand.'),
    ciktilar=[
        ('Thread organization', 'Compute the number of blocks for a given problem size and find the global index of a '
                                'thread.'),
        ('Memory hierarchy', 'Tell registers, shared memory and global memory apart by speed and size; explain coalesced '
                             'access with an example.'),
        ('Tiling', 'Count the global memory reads in a tiled matrix multiplication by hand and explain why they drop.'),
        ('Speedup', 'Compute the expected speedup with Amdahl\'s law; show how data transfer lowers the speedup.'),
        ('Place of the course', 'State what separates GPU programming from deep learning, big data systems, computer '
                                'graphics and embedded AI.'),
    ],
    giris=[
        'A CPU has a few powerful cores and tries to make every kind of work fast; it has complex branching and large '
        'caches. A GPU has thousands of simple cores and does one thing well: apply the same operation to many data '
        'elements at once. The course therefore turns the question "how do I make this faster?" into "which part of '
        'this work consists of independent, similar operations?"',
        'The first skill of the course is finding parallelism. If every output element can be computed independently of '
        'the others (vector addition, a pixel filter), the work splits easily. If an element depends on the previous one '
        '(a running sum), or the work branches in very different directions across threads, splitting is harder, and '
        'separate patterns are learned for it.',
        ('h3', 'Compute or memory?'),
        'The second skill is asking where the time goes. The compute power of a GPU is very high, but fetching data from '
        'memory and copying between CPU and GPU cannot keep up with it. Most successful GPU programs get faster not by '
        'reducing computation but by organizing memory access. The <a href="Chapter_05_Deep_Learning.html">Deep '
        'Learning</a> course uses this hardware through ready-made libraries; this course teaches how to write the '
        'kernels beneath those libraries.',
    ],
    cekirdek=[
        dict(baslik='The thread model: grid, block, thread', govde=[
            'In a model such as CUDA a program has two parts: host code that runs on the CPU and a <em>kernel</em> that '
            'runs on the GPU. The kernel is written once, but a large number of threads execute it at the same time. '
            'Threads are organized on three levels: threads are gathered into <strong>blocks</strong> and blocks into a '
            '<strong>grid</strong>. Every thread knows its block number and its number inside the block, and from them '
            'it computes which data element it handles.',
            ('tanim', 'Global index and number of blocks', '<p>In a one-dimensional layout the global index of a thread is '
             '<span class="m">i = blockIdx · blockDim + threadIdx</span>. For <span class="m">n</span> elements and blocks '
             'of <span class="m">B</span> threads the number of blocks needed is '
             '<span class="m">⌈n / B⌉</span> (rounded up).</p>'),
            ('ornek', 'Adding vectors of two million elements', '<p>We want <span class="m">c[i] = a[i] + b[i]</span> for '
             'arrays <span class="m">a</span> and <span class="m">b</span> of two million '
             '(<span class="m">n = 2,000,000</span>) elements. One thread per element is used, with '
             '<span class="m">B = 256</span> threads per block.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Number of blocks.</strong> <span class="m">2,000,000 / 256 = 7812.5</span>; rounded up, '
             '<span class="m">7813</span> blocks.</li>'
             '<li><strong>Total threads.</strong> <span class="m">7813 · 256 = 2,000,128</span>. So there are '
             '<span class="m">128</span> extra threads; the kernel leaves them idle with an '
             '<span class="m">if (i &lt; n)</span> check.</li>'
             '<li><strong>Index of one thread.</strong> In block 3 (<span class="m">blockIdx = 3</span>) the thread with '
             '<span class="m">threadIdx = 5</span> adds element <span class="m">i = 3 · 256 + 5 = 773</span>.</li>'
             '<li><strong>Number of warps.</strong> A block is <span class="m">256 / 32 = 8</span> warps. The last block '
             '(numbering starts at 0, so block 7812) handles only '
             '<span class="m">2,000,000 − 7812 · 256 = 128</span> elements: 4 warps work and 4 warps are idle.</li></ol>'
             '<p>These 2 million additions are independent of each other; the GPU distributes them to its cores in '
             'blocks.</p>'),
            ('h3', 'Warps and branch divergence'),
            'The hardware executes threads in groups of 32 called <em>warps</em>; the 32 threads of a warp process the '
            'same instruction at the same time (SIMT). If an <span class="m">if/else</span> makes threads of one warp '
            'choose different paths (<em>branch divergence</em>), the hardware runs one path first and the other '
            'afterwards, and the threads that did not choose the running path wait. The time of a diverging warp is '
            'therefore the sum of the times of the two paths. That is why decisions in kernels should be aligned with warp '
            'boundaries wherever possible.',
            ('hata', '<p>Thinking that every thread behaves like an independent CPU core. The 32 threads of a warp execute '
             'the same instruction together; if half go one way and half the other, the two paths run one after the '
             'other and the gain is halved. Also, because the thread count is rounded up, forgetting the '
             '<span class="m">i &lt; n</span> check makes the kernel write outside the array.</p>'),
        ]),
        dict(baslik='Memory hierarchy, coalescing and tiling', govde=[
            'On a GPU computation is cheap and memory access is expensive. Data lives in three main places: '
            '<strong>registers</strong> private to each thread (fastest, very small); <strong>shared memory</strong> '
            'shared by the threads of one block (fast, a few tens of kilobytes per block); and '
            '<strong>global memory</strong> seen by the whole grid (large, but much slower). A good kernel goes to global '
            'memory as little as possible and reuses data in shared memory.',
            ('h3', 'Coalesced access'),
            'The 32 threads of a warp go to global memory at the same time. If neighboring threads access neighboring '
            'addresses, the hardware merges these 32 requests into a few large reads. In a simplified model (4-byte '
            '<span class="m">float</span>, 128-byte read unit) it looks like this:',
            ('tablo', ['Access pattern', 'Range covered', 'Reads needed'],
             [['32 threads read 32 consecutive elements', '32 · 4 = 128 bytes', '1'],
              ['Stride 2: every second element is read', '256 bytes', '2'],
              ['One column of a row-major matrix with 1024 columns (elements 4096 bytes apart)', '32 separate locations',
               '32']]),
            'Reading the same 32 elements can take 32 times the memory traffic; that is why keeping matrices row-major and '
            'giving neighboring threads neighboring elements is often the cheapest improvement.',
            ('h3', 'Tiled matrix multiplication'),
            'For <span class="m">C = A · B</span> the naive method has each thread compute one '
            '<span class="m">C[i][j]</span> and read a row of A and a column of B from global memory. Neighboring threads '
            'read the same <span class="m">A</span> and <span class="m">B</span> elements too, so the data is fetched many '
            'times for nothing. In <em>tiling</em> the matrices are cut into <span class="m">T × T</span> tiles; at each '
            'step the block brings one tile of A and one tile of B into shared memory once, and all threads reuse it.',
            ('ornek', '4 × 4 matrices, 2 × 2 tiles', '<p><span class="m">A = [[1,2,3,4],[5,6,7,8],[1,0,1,0],[0,1,0,1]]</span>, '
             '<span class="m">B = [[1,0,2,1],[0,1,1,2],[3,1,0,0],[1,2,1,0]]</span> and <span class="m">T = 2</span>. '
             'Each thread computes one <span class="m">C</span> element; there are 16 threads.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Naive method.</strong> A <span class="m">C</span> element reads 4 elements of A and 4 of B: '
             '<span class="m">8</span> global reads. Total <span class="m">16 · 8 = 128</span>.</li>'
             '<li><strong>Tiled.</strong> There are <span class="m">4 / 2 = 2</span> steps. In each step a thread brings '
             '1 element of A and 1 of B into shared memory: 2 reads per step, '
             '<span class="m">2 · 2 = 4</span> per thread. The total is <span class="m">16 · 4 = 64</span>: reads fell by a '
             'factor of <span class="m">T</span>, here half.</li>'
             '<li><strong>Result.</strong> For <span class="m">C[0][0]</span> the first pair of tiles gives '
             '<span class="m">[1, 2]</span> and <span class="m">[1, 0]</span>: '
             '<span class="m">1·1 + 2·0 = 1</span>. The second pair is <span class="m">[3, 4]</span> and '
             '<span class="m">[3, 1]</span>: <span class="m">3·3 + 4·1 = 13</span>. Total '
             '<span class="m">C[0][0] = 1 + 13 = 14</span>.</li></ol>'
             '<p>At real sizes the gain is large: for a <span class="m">1024 × 1024</span> matrix the naive method makes '
             '<span class="m">2 · 1024 = 2048</span> reads per thread; with <span class="m">T = 16</span> tiles this becomes '
             '<span class="m">2048 / 16 = 128</span>.</p>'),
            ('hata', '<p>Not placing a barrier after writing to shared memory. Each thread writes only part of the tile but '
             'reads what all of them wrote; if it reads before the writing is finished, it reads stale data. A barrier '
             '(<span class="m">__syncthreads</span>) is needed in the block after the tile is loaded and before the next '
             'tile is loaded.</p>'),
        ]),
        dict(baslik='Speedup and Amdahl\'s law', govde=[
            'In GPU programming success is measured by speedup: <span class="m">S = T<sub>seq</sub> / T<sub>par</sub></span>. '
            'But if the program cannot be parallelized entirely, the speedup is limited. If the parallelizable fraction of '
            'the run time is <span class="m">p</span> and that part is made <span class="m">N</span> times faster:',
            ('tanim', 'Amdahl\'s law', '<p><span class="m">S(N) = 1 / ((1 − p) + p / N)</span>. As '
             '<span class="m">N → ∞</span>, <span class="m">S → 1 / (1 − p)</span>: the sequential fraction '
             '<span class="m">1 − p</span> sets the upper bound on the speedup.</p>'),
            ('ornek', 'A program that is 90% parallel', '<p>90% of a program\'s run time can be parallelized '
             '(<span class="m">p = 0.9</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>10 times.</strong> <span class="m">S = 1 / (0.1 + 0.9/10) = 1 / 0.19 ≈ 5.26</span>.</li>'
             '<li><strong>100 times.</strong> <span class="m">S = 1 / (0.1 + 0.009) ≈ 9.17</span>.</li>'
             '<li><strong>Unlimited.</strong> <span class="m">S → 1 / 0.1 = 10</span>.</li></ol>'
             '<p>Making the parallel part 100 times faster instead of 10 times raised the total speedup only from 5.26 to '
             '9.17. The most one can ever get is 10.</p>'),
            ('h3', 'Data transfer is part of the time'),
            'The sequential part in Amdahl\'s law is not only CPU code. Copying data from CPU memory to GPU memory and '
            'bringing the result back are part of the time as well. However fast the kernel is, the copy time does not '
            'change. Looking only at the kernel time in a measurement makes the speedup look far larger than it is.',
            ('ornek', 'Speedup including copies (the values are illustrative)', '<p>The sequential CPU version takes '
             '<span class="m">100 ms</span>. In the GPU version, bringing the data takes <span class="m">12 ms</span>, the '
             'kernel <span class="m">4 ms</span> and taking the result back <span class="m">9 ms</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kernel only.</strong> <span class="m">100 / 4 = 25</span> times.</li>'
             '<li><strong>Total time.</strong> <span class="m">12 + 4 + 9 = 25 ms</span>; '
             '<span class="m">100 / 25 = 4</span> times.</li></ol>'
             '<p>Is the speedup of the same program 25 or 4? The second is right: the user waits for the copies too. '
             'That is why keeping data on the GPU and reusing it across several operations, and overlapping copies with '
             'computation (streams), are important improvements.</p>'),
            ('hata', '<p>Reporting a speedup against a weak CPU version. A single-threaded CPU code with compiler '
             'optimization turned off makes the GPU look excellent. An honest measurement uses a well-written CPU version '
             '(parallel with OpenMP if needed) on the same input and includes the copy time.</p>'),
        ]),
    ],
    ozet=[
        'The GPU speeds up data-parallel computation, which applies the same operation to many data elements at once; the '
        'course teaches this with a model such as CUDA.',
        'Threads are gathered into blocks and blocks into a grid; the global index is '
        '<span class="m">blockIdx · blockDim + threadIdx</span> and the number of blocks is <span class="m">⌈n / B⌉</span>. '
        'The hardware works in warps of 32; branch divergence wastes time.',
        'Memory is more expensive than computation: registers, shared memory, global memory. Coalesced access and tiling '
        'reduce global memory traffic.',
        'Speedup is limited by <span class="m">S = 1 / ((1 − p) + p/N)</span>; the sequential part sets the upper bound.',
        'Honest measurement counts data transfer and compares against a good CPU version; parallel code with missing '
        'synchronization produces silent bugs.',
    ],
    sorular=[
        ('A vector of <span class="m">n = 1000</span> elements is processed with 128 threads per block. How many blocks '
         'are needed and how many threads sit idle? What is the global index of the thread with '
         '<span class="m">threadIdx = 17</span> in block 5?',
         '<span class="m">⌈1000/128⌉ = ⌈7.8125⌉ = 8</span> blocks; <span class="m">8 · 128 = 1024</span> threads, so '
         '<span class="m">24</span> are idle. The index is <span class="m">5 · 128 + 17 = 657</span>.'),
        ('80% of a program can be parallelized. What is the total speedup when the parallel part becomes 16 times faster? '
         'What is the most it could ever be with unlimited speedup?',
         '<span class="m">S = 1 / (0.2 + 0.8/16) = 1 / 0.25 = 4</span>. The upper bound is '
         '<span class="m">1 / 0.2 = 5</span>; 4 is already 80% of that bound.'),
        ('Compute the sum of the eight-element array <span class="m">[3, 1, 7, 0, 4, 1, 6, 3]</span> with a binary-tree '
         'reduction: in each step element <span class="m">i</span> is added to element <span class="m">i + s</span> '
         '(<span class="m">s = 4, 2, 1</span>). How many steps does it take?',
         'Step <span class="m">s = 4</span>: <span class="m">[7, 2, 13, 3]</span>. Step <span class="m">s = 2</span>: '
         '<span class="m">[20, 5]</span>. Step <span class="m">s = 1</span>: <span class="m">25</span>. '
         'The sum is 25 (3+1+7+0+4+1+6+3 = 25); <span class="m">log<sub>2</sub> 8 = 3</span> steps. A sequential sum '
         'would need 7 steps.'),
        ('The sequential version takes <span class="m">120 ms</span>. In the GPU version, bringing the data takes 12 ms, '
         'the kernel 8 ms and taking the result back 10 ms. What is the speedup by kernel only and by total time?',
         'Kernel only: <span class="m">120/8 = 15</span>. Total time <span class="m">12 + 8 + 10 = 30 ms</span>: '
         '<span class="m">120/30 = 4</span>. The correct report is 4 times.'),
        ('In a warp, threads with even <span class="m">threadIdx</span> go to a branch taking 10 cycles and odd ones to a '
         'branch taking 6 cycles. How long does the diverging warp take? What if the decision took the whole warp to the '
         'same branch (depending on the warp number)?',
         'A diverging warp runs the two paths one after the other: <span class="m">10 + 6 = 16</span> cycles. If the '
         'decision were aligned with warp boundaries, each warp would go to only one branch: '
         '<span class="m">10</span> or <span class="m">6</span> cycles.'),
        ('Thousands of threads write <span class="m">count = count + 1</span> to the same variable '
         '<span class="m">count</span>. Why is the result smaller than expected, and how is it fixed?',
         'Each thread reads the value, adds 1 and writes it back; if two threads read the same old value, one overwrites '
         'the other\'s update (a race condition). For example two threads that both read <span class="m">0</span> both '
         'write <span class="m">1</span>, so the result is 1 instead of 2. The fix is an atomic operation '
         '(<span class="m">atomicAdd</span>), or reducing inside the block first and doing only one atomic add per block.'),
    ],
    ileri=[
        'D. B. Kirk, W. W. Hwu and I. El Hajj, <em>Programming Massively Parallel Processors</em> (4th ed., 2022): explains '
        'the thread model, coalesced access, tiled matrix multiplication and patterns such as reduction step by step.',
        'J. Sanders and E. Kandrot, <em>CUDA by Example</em> (2010): a beginner-level introduction built on small, '
        'working CUDA C programs.',
        'J. L. Hennessy and D. A. Patterson, <em>Computer Architecture: A Quantitative Approach</em> (6th ed., 2017): '
        'treats Amdahl\'s law and data-parallel architectures such as the GPU at textbook level.',
    ],
)
