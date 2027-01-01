# -*- coding: utf-8 -*-
NOT = dict(
    excerpt="Chapter 37 lecture notes, GPU Programming and Parallel Computing: the thread model, the memory hierarchy and tiling, Amdahl's law and speedup.",
    lead=('Suppose two arrays of two million numbers have to be added element by element. A single processor core works '
          'through them one at a time, even though every addition is the same operation and none depends on another. '
          'GPU programming is about spreading work like this across thousands of threads. Fast code takes more than '
          'splitting the work, though: the data must sit in the right kind of memory, and the gain must be measured '
          'honestly. These notes introduce the course and work through its three core ideas with small examples you can '
          'compute by hand.'),
    ciktilar=[
        ('Thread organization', 'Work out how many blocks a problem of a given size needs and find the global index of a '
                                'thread.'),
        ('Memory hierarchy', 'Distinguish registers, shared memory and global memory by speed and size, and explain '
                             'coalesced access with an example.'),
        ('Tiling', 'Count by hand the global memory reads in a tiled matrix multiplication and explain why there are '
                   'fewer of them.'),
        ('Speedup', 'Compute the expected speedup with Amdahl\'s law and show how data transfer reduces it.'),
        ('Where the course fits', 'Explain how GPU programming differs from deep learning, big data systems, computer '
                                'graphics and embedded AI.'),
    ],
    giris=[
        'A CPU has a handful of powerful cores, complex branch handling and large caches, and it tries to make every kind '
        'of work fast. A GPU has thousands of simple cores and does one thing well: it applies the same operation to many '
        'data elements at once. The course therefore replaces the question "how do I make this faster?" with "which part '
        'of this work consists of independent, identical operations?"',
        'The first skill the course teaches is spotting parallelism. When every output element can be computed on its '
        'own, as in vector addition or a pixel filter, the work splits easily. When each element depends on the one '
        'before it (a running sum), or when threads take very different branches, splitting is harder, and the course '
        'teaches separate patterns for those cases.',
        ('h3', 'Compute or memory?'),
        'The second skill is asking where the time actually goes. A GPU has enormous compute power, but reading from '
        'memory and copying data between CPU and GPU cannot keep pace with it. Most successful GPU programs become faster '
        'not by doing less computation but by organizing their memory accesses better. The '
        '<a href="Chapter_05_Deep_Learning.html">Deep Learning</a> course uses this hardware through ready-made '
        'libraries; this course teaches you to write the kernels underneath them.',
    ],
    cekirdek=[
        dict(baslik='The thread model: grid, block, thread', govde=[
            'In a model such as CUDA, a program has two parts: host code that runs on the CPU and a <em>kernel</em> that '
            'runs on the GPU. The kernel is written once and then executed by a very large number of threads at the same '
            'time; a <em>thread</em> is one strand of execution that runs the program on its own share of the data. These '
            'threads are organized on three levels: threads are grouped into <strong>blocks</strong>, and '
            'blocks into a <strong>grid</strong>. Each thread knows its block number and its position within the block, '
            'and from these it works out which data element is its own.',
            ('tanim', 'Global index and number of blocks', '<p>In a one-dimensional layout a thread\'s global index is '
             '<span class="m">i = blockIdx · blockDim + threadIdx</span>. With <span class="m">n</span> elements and '
             '<span class="m">B</span> threads per block, the number of blocks needed is '
             '<span class="m">⌈n / B⌉</span>, rounded up.</p>'),
            ('ornek', 'Adding vectors of two million elements', '<p>We want <span class="m">c[i] = a[i] + b[i]</span> for '
             'arrays <span class="m">a</span> and <span class="m">b</span> of two million '
             '(<span class="m">n = 2,000,000</span>) elements, using one thread per element and '
             '<span class="m">B = 256</span> threads per block.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Number of blocks.</strong> <span class="m">2,000,000 / 256 = 7812.5</span>, which rounds up to '
             '<span class="m">7813</span> blocks.</li>'
             '<li><strong>Total threads.</strong> <span class="m">7813 · 256 = 2,000,128</span>, so '
             '<span class="m">128</span> threads are surplus; an '
             '<span class="m">if (i &lt; n)</span> check in the kernel keeps them idle.</li>'
             '<li><strong>Index of one thread.</strong> The thread with '
             '<span class="m">threadIdx = 5</span> in block 3 (<span class="m">blockIdx = 3</span>) adds element '
             '<span class="m">i = 3 · 256 + 5 = 773</span>.</li>'
             '<li><strong>Number of warps.</strong> Each block contains <span class="m">256 / 32 = 8</span> warps. The '
             'last block (block 7812, since numbering starts at 0) has only '
             '<span class="m">2,000,000 − 7812 · 256 = 128</span> elements to handle, so 4 of its warps work while 4 sit '
             'idle.</li></ol>'
             '<p>The 2 million additions are independent of one another, and the GPU hands them out to its cores block by '
             'block.</p>'),
            ('h3', 'Warps and branch divergence'),
            'NVIDIA hardware runs threads in groups of 32 called <em>warps</em>, and all 32 threads in a warp execute the '
            'same instruction at the same moment (SIMT, single instruction, multiple threads). If an <span class="m">if/else</span> sends threads of the same '
            'warp down different paths (<em>branch divergence</em>), the hardware runs one path and then the other, and '
            'the threads not on the current path simply wait. A divergent warp therefore takes as long as both paths '
            'combined, which is why decisions inside kernels should line up with warp boundaries whenever possible.',
            ('hata', '<p>Treating every thread as an independent CPU core. The 32 threads of a warp execute the same '
             'instruction together; if half take one branch and half the other, the two branches run one after the '
             'other and, if they are equally long, the gain is cut in half. A second trap: because the thread count is rounded up, a kernel without '
             'the <span class="m">i &lt; n</span> check writes past the end of the array.</p>'),
        ]),
        dict(baslik='Memory hierarchy, coalescing and tiling', govde=[
            'On a GPU, computation is cheap and memory access is expensive. Data lives in three main places: '
            '<strong>registers</strong>, private to each thread (the fastest and very small); <strong>shared '
            'memory</strong>, shared by the threads of a block (fast, a few tens of kilobytes per block); and '
            '<strong>global memory</strong>, visible to the whole grid (gigabytes in size but much slower). A good kernel touches '
            'global memory as rarely as possible and reuses data held in shared memory.',
            ('h3', 'Coalesced access'),
            'The 32 threads of a warp access global memory together. When neighboring threads read neighboring addresses, '
            'the hardware combines their 32 requests into a few large reads. In a simplified model with 4-byte '
            '<span class="m">float</span> values and a 128-byte read unit, the picture looks like this:',
            ('tablo', ['Access pattern', 'Range covered', 'Reads needed'],
             [['32 threads read 32 consecutive elements', '32 · 4 = 128 bytes', '1'],
              ['Stride 2: every second element is read', '256 bytes', '2'],
              ['One column of a row-major matrix (rows stored one after another) with 1024 columns (elements 4096 bytes apart)', '32 separate locations',
               '32']]),
            'Reading the same 32 elements can cost 32 times as much memory traffic. Storing matrices in row-major order and '
            'giving neighboring threads neighboring elements is therefore often the cheapest improvement available.',
            ('h3', 'Tiled matrix multiplication'),
            'In the naive way of computing <span class="m">C = A · B</span>, each thread computes one '
            '<span class="m">C[i][j]</span> by reading a row of A and a column of B from global memory. Neighboring '
            'threads read many of the same <span class="m">A</span> and <span class="m">B</span> elements, so the same '
            'data is fetched over and over. <em>Tiling</em> cuts the matrices into <span class="m">T × T</span> tiles '
            'and the threads into blocks of <span class="m">T × T</span>: at '
            'each step the block loads one tile of A and one tile of B into shared memory once, and every thread in the '
            'block reuses them.',
            ('ornek', '4 × 4 matrices, 2 × 2 tiles', '<p>Take <span class="m">A = [[1,2,3,4],[5,6,7,8],[1,0,1,0],[0,1,0,1]]</span>, '
             '<span class="m">B = [[1,0,2,1],[0,1,1,2],[3,1,0,0],[1,2,1,0]]</span> and <span class="m">T = 2</span>. '
             'Each thread computes one element of <span class="m">C</span>, so there are 16 threads.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Naive method.</strong> Each <span class="m">C</span> element reads 4 elements of A and 4 of B, '
             '<span class="m">8</span> global reads in all, for a total of <span class="m">16 · 8 = 128</span>.</li>'
             '<li><strong>Tiled.</strong> There are <span class="m">4 / 2 = 2</span> steps. In each one a thread loads '
             '1 element of A and 1 of B into shared memory, which is 2 reads per step and '
             '<span class="m">2 · 2 = 4</span> per thread. The total is <span class="m">16 · 4 = 64</span>: the reads '
             'drop by a factor of <span class="m">T</span>, here by half.</li>'
             '<li><strong>Result.</strong> For <span class="m">C[0][0]</span>, the first pair of tiles contributes '
             '<span class="m">[1, 2]</span> and <span class="m">[1, 0]</span>, giving '
             '<span class="m">1·1 + 2·0 = 1</span>. The second pair is <span class="m">[3, 4]</span> and '
             '<span class="m">[3, 1]</span>, giving <span class="m">3·3 + 4·1 = 13</span>. So '
             '<span class="m">C[0][0] = 1 + 13 = 14</span>.</li></ol>'
             '<p>At realistic sizes the saving is large. For a <span class="m">1024 × 1024</span> matrix the naive method '
             'makes <span class="m">2 · 1024 = 2048</span> reads per thread; with <span class="m">T = 16</span> tiles that '
             'falls to <span class="m">2048 / 16 = 128</span>.</p>'),
            ('hata', '<p>Leaving out the barrier after writing to shared memory. Each thread writes only part of the tile '
             'but reads what all the others wrote, so if it reads before they have finished, it gets stale data. The block '
             'needs a barrier (<span class="m">__syncthreads</span>, which makes every thread of the block wait until all have '
             'arrived) after loading a tile and again before loading the next one.</p>'),
            'When several threads write to the same address, the result may depend on which of them gets there first; this '
            'is a <em>race condition</em>. An <em>atomic operation</em> reads, changes and writes a value as one step that no '
            'other thread can interrupt. It prevents the race, but it is slow because the threads have to take turns.',
        ]),
        dict(baslik='Speedup and Amdahl\'s law', govde=[
            'GPU programs are judged by their speedup, <span class="m">S = T<sub>seq</sub> / T<sub>par</sub></span>. If '
            'the program cannot be parallelized completely, however, the speedup has a ceiling. Let '
            '<span class="m">p</span> be the fraction of run time that can be parallelized, and suppose that part is made '
            '<span class="m">N</span> times faster:',
            ('tanim', 'Amdahl\'s law', '<p><span class="m">S(N) = 1 / ((1 − p) + p / N)</span>. As '
             '<span class="m">N → ∞</span>, <span class="m">S → 1 / (1 − p)</span>: the sequential fraction '
             '<span class="m">1 − p</span> caps the speedup.</p>'),
            ('ornek', 'A program that is 90% parallel', '<p>Suppose 90% of a program\'s run time can be parallelized '
             '(<span class="m">p = 0.9</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>10 times faster.</strong> <span class="m">S = 1 / (0.1 + 0.9/10) = 1 / 0.19 ≈ 5.26</span>.</li>'
             '<li><strong>100 times faster.</strong> <span class="m">S = 1 / (0.1 + 0.009) ≈ 9.17</span>.</li>'
             '<li><strong>Unlimited.</strong> <span class="m">S → 1 / 0.1 = 10</span>.</li></ol>'
             '<p>Making the parallel part 100 times faster rather than 10 times faster lifts the overall speedup only from '
             '5.26 to 9.17, and no amount of effort can push it past 10.</p>'),
            ('h3', 'Data transfer is part of the time'),
            'The sequential part in Amdahl\'s law is not just CPU code. Copying the data from CPU memory to GPU memory and '
            'copying the result back also count, and no kernel, however fast, shortens them. A measurement that looks only '
            'at kernel time makes the speedup appear far larger than it really is.',
            ('ornek', 'Speedup including copies (the values are illustrative)', '<p>The sequential CPU version takes '
             '<span class="m">100 ms</span>. In the GPU version, copying the data over takes <span class="m">12 ms</span>, '
             'the kernel <span class="m">4 ms</span> and copying the result back <span class="m">9 ms</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kernel only.</strong> <span class="m">100 / 4 = 25</span> times.</li>'
             '<li><strong>Total time.</strong> <span class="m">12 + 4 + 9 = 25 ms</span>, so '
             '<span class="m">100 / 25 = 4</span> times.</li></ol>'
             '<p>So is the speedup 25 or 4? The second figure is right, because the user waits for the copies as well. This is why keeping '
             'data on the GPU and reusing it across several operations, and overlapping copies with computation '
             '(streams), are such important optimizations.</p>'),
            ('hata', '<p>Measuring the speedup against a weak CPU version. Single-threaded CPU code compiled without '
             'optimization makes any GPU look excellent. An honest comparison uses a well-written CPU version (parallelized '
             'with OpenMP if necessary) on the same input, and it includes the copy time.</p>'),
        ]),
    ],
    ozet=[
        'The GPU accelerates data-parallel computation, in which the same operation is applied to many data elements at '
        'once; the course teaches it through a model such as CUDA.',
        'Threads are grouped into blocks and blocks into a grid. The global index is '
        '<span class="m">blockIdx · blockDim + threadIdx</span> and the number of blocks is <span class="m">⌈n / B⌉</span>. '
        'The hardware works in warps of 32, and branch divergence wastes time.',
        'Memory costs more than computation. The hierarchy runs from registers to shared memory to global memory, and '
        'coalesced access and tiling cut global memory traffic.',
        'Speedup is bounded by <span class="m">S = 1 / ((1 − p) + p/N)</span>; the sequential part sets the ceiling.',
        'An honest measurement includes data transfer and compares against a good CPU version. Parallel code with '
        'missing synchronization produces silent bugs.',
    ],
    sorular=[
        ('A vector of <span class="m">n = 1000</span> elements is processed with 128 threads per block. How many blocks '
         'are needed, and how many threads are left idle? What is the global index of the thread with '
         '<span class="m">threadIdx = 17</span> in block 5?',
         '<span class="m">⌈1000/128⌉ = ⌈7.8125⌉ = 8</span> blocks. That gives <span class="m">8 · 128 = 1024</span> '
         'threads, so <span class="m">24</span> are idle. The index is <span class="m">5 · 128 + 17 = 657</span>.'),
        ('80% of a program can be parallelized. What is the overall speedup if the parallel part becomes 16 times faster? '
         'What is the best that could ever be achieved, even with unlimited speedup?',
         '<span class="m">S = 1 / (0.2 + 0.8/16) = 1 / 0.25 = 4</span>. The ceiling is '
         '<span class="m">1 / 0.2 = 5</span>, so 4 already reaches 80% of it.'),
        ('Sum the eight-element array <span class="m">[3, 1, 7, 0, 4, 1, 6, 3]</span> with a binary-tree reduction, where '
         'at each step element <span class="m">i</span> is added to element <span class="m">i + s</span> '
         '(<span class="m">s = 4, 2, 1</span>). How many steps are needed?',
         'Step <span class="m">s = 4</span>: <span class="m">[7, 2, 13, 3]</span>. Step <span class="m">s = 2</span>: '
         '<span class="m">[20, 5]</span>. Step <span class="m">s = 1</span>: <span class="m">25</span>. '
         'The sum is 25 (3+1+7+0+4+1+6+3 = 25), reached in <span class="m">log<sub>2</sub> 8 = 3</span> steps, whereas a '
         'sequential sum would need 7.'),
        ('The sequential version takes <span class="m">120 ms</span>. In the GPU version, copying the data over takes '
         '12 ms, the kernel 8 ms and copying the result back 10 ms. What is the speedup measured by kernel time alone, and '
         'by total time?',
         'Kernel only: <span class="m">120/8 = 15</span>. Total time is <span class="m">12 + 8 + 10 = 30 ms</span>, giving '
         '<span class="m">120/30 = 4</span>. The figure to report is 4 times.'),
        ('In one warp, threads with an even <span class="m">threadIdx</span> take a branch that costs 10 cycles and threads '
         'with an odd one take a branch that costs 6 cycles. How long does the divergent warp take? What if the decision '
         'depended on the warp number, so that the whole warp took the same branch?',
         'A divergent warp runs the two paths one after the other: <span class="m">10 + 6 = 16</span> cycles. With the '
         'decision aligned to warp boundaries, each warp would take only one branch and need '
         '<span class="m">10</span> or <span class="m">6</span> cycles.'),
        ('Thousands of threads execute <span class="m">count = count + 1</span> on the same variable '
         '<span class="m">count</span>. Why does the result come out smaller than expected, and how is this fixed?',
         'Each thread reads the value, adds 1 and writes it back. If two threads read the same old value, one overwrites '
         'the other\'s update (a race condition): two threads that both read <span class="m">0</span> will both write '
         '<span class="m">1</span>, giving 1 instead of 2. The fix is an atomic operation '
         '(<span class="m">atomicAdd</span>), or a reduction within each block followed by a single atomic add per block.'),
    ],
    ileri=[
        'D. B. Kirk, W. W. Hwu and I. El Hajj, <em>Programming Massively Parallel Processors</em> (4th ed., 2022): a '
        'step-by-step account of the thread model, coalesced access, tiled matrix multiplication and patterns such as '
        'reduction.',
        'J. Sanders and E. Kandrot, <em>CUDA by Example</em> (2010): a beginner-level introduction built around small, '
        'working CUDA C programs.',
        'J. L. Hennessy and D. A. Patterson, <em>Computer Architecture: A Quantitative Approach</em> (6th ed., 2017): '
        'covers Amdahl\'s law and data-parallel architectures such as the GPU at textbook level.',
    ],
)
