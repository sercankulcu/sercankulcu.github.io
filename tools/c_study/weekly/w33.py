# Week 33 study questions: Trees, Hash Tables, and Abstract Data Types.
# Output programs compiled with: python -m ziglang cc -std=c17 -Wall -Wextra

CODE_ORDERS = r'''#include <stdio.h>

typedef struct Tree { int key; struct Tree *left, *right; } Tree;
static Tree pool[8];                  /* nodes without malloc */
static int used = 0;

static void insert(Tree **link, int key)
{
    while (*link != NULL)
        link = key < (*link)->key ? &(*link)->left : &(*link)->right;
    pool[used].key = key;         /* children are already NULL */
    *link = &pool[used++];
}
static void pre(const Tree *n)
{ if (n) { printf("%d ", n->key); pre(n->left); pre(n->right); } }
static void post(const Tree *n)
{ if (n) { post(n->left); post(n->right); printf("%d ", n->key); } }
int main(void)
{
    Tree *root = NULL;
    int keys[] = { 50, 30, 70, 20, 40, 60, 45 };
    for (int i = 0; i < 7; i++) insert(&root, keys[i]);
    pre(root);  putchar('\n');  post(root);  putchar('\n');
    return 0;
}
'''

CODE_BUCKETS = r'''#include <stdio.h>

int main(void)
{
    unsigned keys[] = { 3, 11, 19, 6, 27 };
    unsigned sizes[] = { 8, 16 };
    for (int s = 0; s < 2; s++) {
        unsigned chain[16] = { 0 }, longest = 0;
        printf("%u buckets:", sizes[s]);
        for (int i = 0; i < 5; i++) {
            unsigned b = keys[i] % sizes[s];
            printf(" %u->%u", keys[i], b);
            if (++chain[b] > longest) longest = chain[b];
        }
        printf(", longest chain %u\n", longest);
    }
    return 0;
}
'''

CODE_DEPTH = r'''#include <stdio.h>

typedef struct Tree { int key; struct Tree *left, *right; } Tree;
static int insert(Tree **link, Tree *n)      /* returns the depth */
{
    int key = n->key, depth = 1;
    for (; *link != NULL; depth++)
        link = key < (*link)->key ? &(*link)->left : &(*link)->right;
    *link = n;
    return depth;
}

int main(void)
{
    int sorted[] = { 1, 2, 3, 4, 5, 6, 7 };
    int mixed[] = { 4, 2, 6, 1, 3, 5, 7 };
    Tree a[7] = { 0 }, b[7] = { 0 }, *ra = NULL, *rb = NULL;
    for (int i = 0; i < 7; i++) {
        a[i].key = sorted[i];
        b[i].key = mixed[i];
        printf("%d/%d ", insert(&ra, &a[i]), insert(&rb, &b[i]));
    }
    putchar('\n');
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=33, title='Sorted Input and Trees',
         q='A plain binary search tree receives the keys 1, 2, 3, ..., 1000 in that order. What is the shape of the result, and what does a lookup cost?',
         options=['A balanced tree of height about 10, so a lookup takes O(log n) steps.',
                  'A chain of height 1000, because each key becomes the right child of the previous one.',
                  'A tree whose shape depends on the hash function chosen for the keys.',
                  'A chain of height 1000, but lookup stays O(log n) because comparisons halve the range.'],
         ok=1,
         why='B: every new key is larger than all earlier ones, so it goes to the right of the last node and the tree degenerates into a linked list. Lookup becomes O(n). A plain tree has no worst-case guarantee; self-balancing variants such as AVL and red-black trees restore it by rotating.'),
    dict(kind='classic', week=33, title='Growing a Hash Table',
         q='A chained hash table doubles its number of buckets when the load factor passes about 0.75. Why must every existing entry be rehashed, and why is insertion still O(1) amortized?',
         answer='<p>An entry\'s bucket is <code>hash(key) % bucket_count</code>. When the bucket count changes, the result changes for nearly every key, so an entry left in its old bucket would be unreachable at the index the lookup now computes. Growing therefore costs O(n).</p><p>Because the count doubles each time, that expensive step happens rarely: the total work of all resizes over n insertions is proportional to n. Spread over the insertions, each one costs O(1) on average, as with the growable array.</p>'),
    dict(kind='mc', title='Freeing a Tree',
         q='A function frees every node of a binary search tree recursively. In which order must it visit the nodes?',
         options=['In-order: left subtree, node, right subtree, so nodes are freed in sorted order.',
                  'Pre-order: node, left subtree, right subtree, so the root is released first.',
                  'Post-order: left subtree, right subtree, node, so the children go first.',
                  'Any order works, because <code>free</code> releases the subtrees as well.'],
         ok=2,
         why="C: a node holds the only pointers to its children. Freeing it first (pre-order, or in-order for the right child) means reading <code>n-&gt;left</code> or <code>n-&gt;right</code> from freed memory afterwards, a use-after-free, or losing the subtrees as a leak. <code>free</code> releases only the one block it is given, so D is wrong."),
    dict(kind='mc', title='The Borrowed Key',
         q='A hash map\'s <code>map_put</code> stores <code>e-&gt;key = key;</code> without copying the string. A caller fills the map in a loop with <code>snprintf(buf, sizeof buf, "key%03d", i); map_put(m, buf, i);</code>. What happens?',
         options=['Nothing goes wrong, because each call passes the string <code>buf</code> by value.',
                  'Every entry points at the same buffer, so all stored keys change to the last one.',
                  'The compiler rejects the call, because <code>buf</code> is not a <code>const char *</code>.',
                  'Only the first entry is stored, because the later keys are equal by pointer.'],
         ok=1,
         why="B: C passes the address of the array, not a copy of its characters, so every entry stores the same pointer and sees whatever <code>buf</code> holds now; when <code>buf</code> goes out of scope the pointers dangle. The map must copy the key (allocate <code>strlen(key) + 1</code> bytes and <code>memcpy</code>) and free the copy in <code>map_remove</code> and <code>map_destroy</code>. A <code>char *</code> converts to <code>const char *</code> without complaint."),
    dict(kind='mc', title='When O(1) Becomes O(n)',
         q='A web service stores request parameters in a hash table with a simple, publicly known hash function. An attacker sends thousands of parameter names chosen to have the same hash. What happens, and what is the usual defence?',
         options=['Every lookup walks one long chain, so it costs O(n); a randomly seeded hash stops it.',
                  'The table grows until the chains are short again, so lookups stay at O(1) on average.',
                  'The table detects the duplicate hashes and rejects them; nothing has to be done.',
                  'Lookups become O(log n), because a chain is kept sorted; a larger table fixes it.'],
         ok=0,
         why="A: if all keys land in one bucket, each lookup and each insertion walks a chain of length n, so n insertions cost O(n squared): a denial of service. Growing does not help (B), because equal hashes stay together whatever the bucket count. The defence is a hash the attacker cannot predict, such as SipHash with a random seed chosen at start-up."),
    dict(kind='output', title='Pre-Order and Post-Order',
         q='What does this program print?',
         code=CODE_ORDERS,
         answer='<pre>50 30 20 40 45 70 60 \n20 45 40 30 60 70 50 </pre><p>The tree has 50 at the root, 30 and 70 below it, 20 and 40 under 30, 60 under 70 on the left, and 45 as the right child of 40. Pre-order visits a node before its subtrees, so the root comes first. Post-order visits it after both subtrees, so every child is printed before its parent and the root comes last: that is the order in which a tree can be freed safely. The insertion uses the <code>Tree **link</code> idiom, so the empty tree needs no special case.</p>'),
    dict(kind='output', title='Doubling the Buckets',
         q='A table picks a key\'s bucket with <code>key % bucket_count</code>. What does this program print?',
         code=CODE_BUCKETS,
         answer='<pre>8 buckets: 3-&gt;3 11-&gt;3 19-&gt;3 6-&gt;6 27-&gt;3, longest chain 4\n16 buckets: 3-&gt;3 11-&gt;11 19-&gt;3 6-&gt;6 27-&gt;11, longest chain 2</pre><p>With 8 buckets, 3, 11, 19 and 27 differ by multiples of 8, so all four land in bucket 3. Doubling to 16 changes the index of 11 and 27, so they must be moved: this is why every entry is rehashed when a table grows. A key either stays or moves by exactly the old bucket count. The example also shows why a weak hash is dangerous: keys with a regular pattern can all fall into one chain.</p>'),
    dict(kind='output', title='Insertion Order and Depth',
         q='<code>insert</code> returns the depth at which the new node was placed (the root has depth 1). Two trees receive the same seven keys in different orders. What does this program print?',
         code=CODE_DEPTH,
         answer='<pre>1/1 2/2 3/2 4/3 5/3 6/3 7/3 </pre><p>In sorted order every key is larger than all earlier ones, so it goes to the right of the deepest node: the depths grow 1, 2, 3, ..., 7 and the tree is a chain, as slow to search as a linked list. Inserting the middle key first gives a perfectly balanced tree of height 3 for the same keys. The two calls in one <code>printf</code> may run in either order, but they work on different trees, so the output does not depend on it.</p>'),
    dict(kind='classic', title='Counting a Range',
         q='Write a recursive function <code>int count_range(const TreeNode *n, int lo, int hi)</code> that returns how many keys of a binary search tree lie between <code>lo</code> and <code>hi</code> inclusive. It should not visit subtrees that cannot contain such keys.',
         answer='<pre>int count_range(const TreeNode *n, int lo, int hi)\n{\n    if (n == NULL) return 0;\n    if (n-&gt;key &lt; lo) return count_range(n-&gt;right, lo, hi);\n    if (n-&gt;key &gt; hi) return count_range(n-&gt;left, lo, hi);\n    return 1 + count_range(n-&gt;left, lo, hi)\n             + count_range(n-&gt;right, lo, hi);\n}</pre><p>The search-tree invariant does the pruning: if a node\'s key is below <code>lo</code>, everything in its left subtree is smaller still, so only the right subtree can contribute, and symmetrically above <code>hi</code>. Only nodes inside the range explore both sides. Range queries like this are a reason to choose a tree over a hash table, which keeps no order at all.</p>'),
    dict(kind='classic', title='Choosing the Structure',
         q='Choose an array, a binary search tree or a hash table for each case and justify the choice: (a) a spell checker that only asks whether a word is in a 100 000-word dictionary; (b) a calendar that must list all appointments between two dates; (c) the twelve month names, looked up by number or name a few times.',
         answer='<p>(a) A hash table. The only question is exact-key membership, which a hash table answers in O(1) on average; order is never needed.</p><p>(b) A balanced search tree (or a sorted array if the data rarely change). The query is a range, and a tree finds the start in O(log n) and then walks the appointments in order; a hash table scatters the dates and would have to examine every entry.</p><p>(c) A plain array. With twelve elements, a linear scan over contiguous memory beats both structures: big-O hides constants, and the hash computation or the pointer chasing costs more than twelve comparisons.</p>'),
]
