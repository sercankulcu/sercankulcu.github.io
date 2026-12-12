# Week 32 study questions: Linked Data Structures.
# Output programs compiled with: python -m ziglang cc -std=c17 -Wall -Wextra

CODE_32 = r'''#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

static void push_front(Node **head, int value)
{
    Node *n = malloc(sizeof *n);
    if (n == NULL) exit(1);
    n->value = value;
    n->next = *head;
    *head = n;
}

static void remove_value(Node **head, int value)
{
    for (Node **link = head; *link != NULL; link = &(*link)->next) {
        if ((*link)->value == value) {
            Node *dead = *link;
            *link = dead->next;
            free(dead);
            return;
        }
    }
}

static void print_list(const Node *n)
{
    for (; n != NULL; n = n->next) {
        printf("%d ", n->value);
    }
    printf("\n");
}

int main(void)
{
    Node *head = NULL;
    push_front(&head, 30);
    push_front(&head, 20);
    push_front(&head, 20);
    push_front(&head, 10);
    print_list(head);
    remove_value(&head, 20);
    print_list(head);
    remove_value(&head, 10);
    print_list(head);
    remove_value(&head, 99);
    remove_value(&head, 30);
    print_list(head);
    printf("empty: %d\n", head == NULL);
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
'''

CODE_REVERSE = r'''#include <stdio.h>

typedef struct Node { int value; struct Node *next; } Node;

static void show(const Node *n)
{
    for (; n != NULL; n = n->next) printf("%d ", n->value);
    putchar('\n');
}

int main(void)
{
    Node pool[4], *head = NULL, *prev = NULL;
    for (int i = 0; i < 4; i++) {        /* push_front, no malloc */
        pool[i].value = (i + 1) * 10;
        pool[i].next = head;  head = &pool[i];
    }
    show(head);
    while (head != NULL) {
        Node *next = head->next;
        head->next = prev;  prev = head;  head = next;
    }
    show(prev);
    return 0;
}
'''

CODE_RING = r'''#include <stdio.h>

typedef struct DNode { int value; struct DNode *prev, *next; } DNode;
static void insert_before(DNode *pos, DNode *n)
{
    n->prev = pos->prev;  n->next = pos;
    pos->prev->next = n;  pos->prev = n;
}
static void unlink_node(DNode *n)
{
    n->prev->next = n->next;  n->next->prev = n->prev;
}
int main(void)
{
    DNode s = { 0, &s, &s };                       /* the sentinel */
    DNode a = { 1, 0, 0 }, b = { 2, 0, 0 }, c = { 3, 0, 0 };
    insert_before(&s, &a);  insert_before(&s, &b);
    insert_before(&a, &c);  unlink_node(&b);
    for (DNode *p = s.next; p != &s; p = p->next)
        printf("%d ", p->value);
    for (DNode *p = s.prev; p != &s; p = p->prev)
        printf("<%d", p->value);
    putchar('\n');
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=32, title='Removing with a Pointer to Pointer',
         q='What does this program print?',
         code=CODE_32,
         answer='<pre>10 20 20 30 \n10 20 30 \n20 30 \n20 \nempty: 0</pre><p>The first <code>remove_value(&amp;head, 20)</code> removes only the first node holding 20, because the function returns after one removal. Removing 10 changes the caller\'s <code>head</code> through <code>link</code> with no special case, removing 99 changes nothing, and the list ends with the second 20, so it is not empty.</p>'),
    dict(kind='mc', title='The Head That Did Not Change',
         q='A function is declared <code>void push_front(Node *head, int value)</code>. It allocates a node, links it in front of <code>head</code> and sets <code>head = node;</code>. After <code>push_front(list, 5);</code> the caller\'s list does not contain 5. Why?',
         options=['The new node was allocated inside the function, so it is freed when the function returns.',
                  'The function received a copy of the caller\'s pointer, so only the copy was changed.',
                  'The function must return the node, because a <code>void</code> function cannot allocate memory.',
                  'The new node\'s <code>next</code> field was not set to <code>NULL</code>, so the list ends early.'],
         ok=1,
         why="B: arguments are passed by value, so <code>head</code> is a local copy and assigning to it does not reach the caller (and the node leaks). The function must take <code>Node **head</code> and write <code>*head = node;</code>. A is wrong because <code>malloc</code> memory lives until it is freed; D is wrong because the new node's <code>next</code> should point at the old head, not be <code>NULL</code>."),
    dict(kind='mc', title='Freeing a List',
         q='Which loop frees every node of a singly linked list correctly?',
         options=['<code>while (n) { free(n); n = n-&gt;next; }</code>',
                  '<code>while (n) { n = n-&gt;next; free(n); }</code>',
                  '<code>while (n) { Node *t = n-&gt;next; free(n); n = t; }</code>',
                  '<code>while (n-&gt;next) { free(n-&gt;next); n = n-&gt;next; }</code>'],
         ok=2,
         why="C: the successor is saved before the node is freed. A reads <code>n-&gt;next</code> after <code>free(n)</code>, a use-after-free that often appears to work because the memory has not yet been reused. B moves on first and so frees the second node instead of the first, and finally calls <code>free(NULL)</code>, leaking the head. D never frees the first node and reads freed memory."),
    dict(kind='mc', title='A Queue Without a Tail',
         q='A queue is built on a singly linked list that keeps only a <code>head</code> pointer. Enqueue adds at the end, dequeue removes from the front. What do the two operations cost?',
         options=['Both are O(1), because a linked list never needs to move its elements.',
                  'Enqueue is O(1) and dequeue is O(n), because the front must be searched.',
                  'Enqueue is O(n) and dequeue is O(1), because each enqueue walks to the end.',
                  'Both are O(n), because every operation has to visit all of the nodes.'],
         ok=2,
         why="C: removing the head needs only the head pointer, but finding the last node means walking the whole list. Keeping a <code>tail</code> pointer makes enqueue O(1) too; the detail to get right is setting <code>tail</code> back to <code>NULL</code> when the last node is dequeued."),
    dict(kind='mc', title='Middle Insertion, Honestly',
         q='When is inserting into the middle of a linked list really cheaper than inserting into the middle of an array?',
         options=['Always, because a list insertion is O(1) and an array insertion is O(n).',
                  'Only when the list is doubly linked, because a singly linked list must search.',
                  'Only for large elements, because a list never copies the elements it stores.',
                  'Only when you already hold a pointer to the place where the node goes.'],
         ok=3,
         why="D: the splice itself is O(1), but if the position must first be found, the search is O(n) for both structures, and the array then usually wins because it is contiguous and cache-friendly. The textbook claim in A silently assumes the pointer is already in hand. A singly linked list can also insert after a known node in O(1)."),
    dict(kind='output', title='Reversing in Place',
         q='What does this program print?',
         code=CODE_REVERSE,
         answer='<pre>40 30 20 10 \n10 20 30 40 </pre><p>The first loop pushes each node onto the front, so the list is built backwards: 40 30 20 10. The loop then turns every <code>next</code> pointer around with three pointers: it saves the rest of the list, points the current node at the previous one, and advances. When it ends, <code>prev</code> is the new head. No node is allocated, moved or copied; only links change.</p>'),
    dict(kind='output', title='A Ring with a Sentinel',
         q='<code>s</code> is a sentinel: a permanent dummy node that closes the ring. What does this program print?',
         code=CODE_RING,
         answer='<pre>3 1 &lt;1&lt;3</pre><p>Inserting before the sentinel appends, so the ring holds 1, 2. Inserting <code>c</code> before <code>a</code> makes it 3, 1, 2, and unlinking <code>b</code> leaves 3, 1. The forward walk follows <code>next</code> from the sentinel back to itself, the backward walk follows <code>prev</code>. Neither <code>insert_before</code> nor <code>unlink_node</code> needs a test for the first or last node: with the sentinel every real node always has two neighbours.</p>'),
    dict(kind='classic', title='Dequeue and the Tail',
         q='A queue keeps <code>Node *head</code>, <code>Node *tail</code> and <code>size_t count</code> in a <code>Queue</code> struct. Write <code>bool queue_dequeue(Queue *q, int *out)</code>, which removes the front value, stores it in <code>*out</code> and returns <code>false</code> if the queue is empty.',
         answer='<pre>bool queue_dequeue(Queue *q, int *out)\n{\n    Node *front = q-&gt;head;\n    if (front == NULL) return false;\n    *out = front-&gt;value;\n    q-&gt;head = front-&gt;next;\n    if (q-&gt;head == NULL) q-&gt;tail = NULL;   /* became empty */\n    free(front);\n    q-&gt;count--;\n    return true;\n}</pre><p>The value is read and the head advanced before the node is freed. The easy-to-forget line is the one that clears <code>tail</code>: without it, the next enqueue would write <code>tail-&gt;next</code> into the node that was just freed.</p>'),
    dict(kind='classic', title='Same Complexity, Different Speed',
         q='Summing 200 000 ints stored in a linked list takes several times longer than summing them in an array, although both loops are O(n) and do the same additions. Explain the difference, including the memory cost of each element.',
         answer='<p>Memory is fetched in cache lines of about 64 bytes. The array is contiguous, so one fetch brings sixteen ints and the prefetcher, which recognises the sequential pattern, fetches the next lines before they are needed. List nodes are separate allocations scattered through memory; following <code>next</code> pointers defeats the prefetcher, and nearly every step can be a cache miss costing hundreds of cycles.</p><p>Memory tells the same story: the array uses 4 bytes per element, while each list node holds the int, a pointer and padding (typically 16 bytes) plus roughly 16 bytes of allocator bookkeeping, so about eight times as much memory for the same data, and fewer useful bytes per cache line.</p>'),
    dict(kind='classic', title='Why a Sentinel Removes the Branches',
         q='Removing a node from an ordinary doubly linked list needs two <code>if</code> statements; with a circular list and a sentinel node it needs none. Explain why, and say what the sentinel costs.',
         answer='<p>In an ordinary list the first node has no predecessor and the last has no successor, so removal must check <code>node-&gt;prev</code> and <code>node-&gt;next</code> for <code>NULL</code> and update <code>head</code> or <code>tail</code> instead. A sentinel is a permanent dummy node whose <code>next</code> is the first real node and whose <code>prev</code> is the last; the ring is closed through it. Every real node therefore always has a real predecessor and successor, and removal is just</p><pre>node-&gt;prev-&gt;next = node-&gt;next;\nnode-&gt;next-&gt;prev = node-&gt;prev;</pre><p>An empty list is the sentinel pointing at itself. The cost is one extra node per list; the Linux kernel\'s <code>list_head</code> uses exactly this design.</p>'),
]
