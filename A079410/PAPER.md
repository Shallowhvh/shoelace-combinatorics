# An Exact Counting Formula for Noncrossing Shoelace Arrangements: Extending OEIS A079410

We count the mirror classes of lacings that visit every eyelet once and
have no crossings in the open strip between the columns. The formula
separates the possible cross-side edge sets from the ways to connect
their components into a single path. It reproduces the published range
and gives $a(9)=278414$, $a(10)=3340384$, and $a(11)=42378258$.
Separate exact enumeration agrees at all three indices.

## Model

Let $P_n$ count paths oriented from the top left to the top right. Index both
columns by height, increasing away from the top. Every internal eyelet needs
a cross-side neighbor. The two terminal eyelets can use either kind of edge.
Crossings are tested only in the open strip. Same-side segments can join
any two permitted eyelets in one column, with no further geometric test.
Pfoertner’s FORTRAN program applies the neighbor rule only to internal
positions and skips same-side segments in its crossing test. Its numerical
crossing test uses $0.001<t<0.999$. In the exact model, for a proper
crossing $t=u/(u+v)$ for positive integers $u,v\le n-1$, giving
$1/n\le t\le 1-1/n$. Thus the two tests agree for $n<1000$,
including the whole table here. The theorem uses the exact open-strip
criterion at all sizes. [Pfoertner’s FORTRAN and output](https://www.randomwalk.de/shoelace/lacros.txt)

## Ordered cross-side components

For two cross-side edges `(i,j)` and `(k,l)`, the difference of the
heights of their segments at horizontal coordinate `t` is
`(1-t)(i-k)+t(j-l)`. Distinct segments meet for `0 < t < 1` exactly
when their endpoint differences have opposite signs.

Consequently, sort all cross-side edges lexicographically by `(i,j)`.
Both coordinates are weakly increasing. Every height from $2$ to $n$
occurs in each coordinate because each internal eyelet has a cross-side
neighbor. Thus the first pair uses the smallest occupied height in each
column, either $1$ or $2$, and the last pair is $(n,n)$. A jump by at
least two in either coordinate would skip a height of at least $2$.
Monotonicity would prevent that height from appearing elsewhere. Since
pairs are distinct, the possible steps are exactly `H = (1,0)`,
`V = (0,1)`, and `D = (1,1)`.

A $D$ step separates components because the edges on its two sides have
disjoint sets of heights in each column. Within a component, two
successive $H$ steps would give the common right eyelet degree at least
three, and two successive $V$ steps would do the same to a left eyelet.
So the steps alternate. Each step introduces a new eyelet in the
coordinate it increases, so it cannot create a cycle. After the initial
edge, alternation makes each extension attach at the endpoint introduced
by the previous step. Each run therefore forms a path, including a run
with only one edge.

The ends of a component still need one same-side edge apiece, except when a
component end is an actual lacing terminal. Call an end needing a connector
a *stub*, colored $L$ or $R$ according to its column. When both termini
have a cross-side edge, the first pair must be the two top eyelets. This
would connect the two degree-one terminals directly and leave other
eyelets unvisited for n ≥ 2.

If both terminals use same-side edges, treat them as singleton components
with one stub each, of colors $L$ and $R$. Otherwise, by reflection it
suffices to count the case with just the right terminal using a same-side
edge. The first cross-side component then starts at $(1,2)$ and contains the left
terminal. Its initial step, if any, must be $H$ so the left terminal has degree
one. The remaining stub lies on $R$ after an even number of steps and
on $L$ after an odd number. It must be the first component in traversal
as well as in height order.

## Counting shapes in height order

Use $x,y$ to mark left and right eyelets, and put $z=xy$. An ordinary
component has two stubs. Its possible shapes have these generating
functions, obtained by choosing the length and starting direction of
its alternating run.

| Stub colors | Shape series | Reason |
| --- | --- | --- |
| $LL$ | $xz/(1-z)$ | Odd run starting with $H$ |
| $RR$ | $yz/(1-z)$ | Odd run starting with $V$ |
| $LR$ | $z(1+z)/(1-z)$ | Empty run, or a positive even run with either starting direction |

For a first component containing the left terminal, the series is
$z/(1-z)$ for remaining stub $R$ and $xz/(1-z)$ for stub $L$.
Specifying the shapes in height order determines all cross-side edges,
since each component uses the next consecutive heights on both sides.

Write $p,q,m$ for the numbers of ordinary $LL,RR,LR$ components, with
$k=p+q+m$, and $s=1$ when there is a first component containing the
left terminal and $s=0$ otherwise. The number of height-ordered shapes
for the required counts is
$$
B(p,q,m;s,e)=\binom{k}{p}\binom{k-p}{q}
[z^e]\frac{(1+z)^m}{(1-z)^{k+s}},\qquad
e=n-1-q-k-s.
$$
Here the right side has $n-1$ cross-side eyelets in every case counted
directly. The left side has $n-1$ if both terminals are singletons and
$n$ if only the right terminal is a singleton. Balancing the difference
between the two sides forces $p-q$ as shown below. The coefficient is
zero for $e<0$. For $k+s>0$, expand it as
$$
\sum_{j=0}^{\min(m,e)}\binom{m}{j}\binom{k+s+e-j-1}{e-j}.
$$
For $k+s=0$, the coefficient is $1$ exactly when $e=0$.

## Counting connections in traversal order

Join the components along the lace through their stubs. A connector can
join any two stubs in the same column. A completed lacing corresponds
bijectively to an ordered chain from the start component to the right
terminal singleton. Any allowed chain uses every eyelet once, preserves
each component's cross edges, and adds at most one same-side edge at
each eyelet. Contracting the cross-side components of a valid lacing
recovers the ordered chain, including the entry and exit stub of each piece.

Let $b$ be the color of the starting stub. Each ordinary $LR$ component
flips the current color, so $m$ must be odd for $b=L$ and even for
$b=R$. The $m$ flips leave $m+1$ slots for ordinary components that
preserve color. The slot colors alternate, beginning with $b$. Write
$\ell=\lfloor(m+1+[b=L])/2\rfloor$ for the number of left slots and
$r=m+1-\ell$ for the number of right slots. Define
$W(j,t)=\binom{j+t-1}{j}$ for $t>0$, and $W(j,0)=[j=0]$.
The number of connections for each fixed shape is
$$
C(p,q,m;b)=m!p!q!\,2^{p+q} W(p,\ell)W(q,r)
$$
when parity permits, and zero otherwise. The $m!$ orders the flip
components and their entry color determines their orientation. The
$p!q!$ orders the color-preserving components, $W$ splits each
ordered list among its slots, and each color-preserving component has
two orientations. The pieces are distinct because they contain
different labeled eyelets.

## Formula and reflection

Sum $B(p,q,m;s,e)C(p,q,m;b)$ over nonnegative $q,m$, with the parameters below.

| Terminal configuration | $p-q$ | $s$ | $b$ | Weight in Pₙ |
| --- | ---: | ---: | --- | ---: |
| Both use same-side edges | 0 | 0 | $L$ | 1 |
| Only the right does, first component has an $R$ stub | 1 | 1 | $R$ | 2 |
| Only the right does, first component has an $L$ stub | 0 | 1 | $L$ | 2 |

Reflection gives the factor two in the last two rows. These sums are
finite because $e\ge 0$.

Reflect across the centerline and reverse traversal to restore the fixed
orientation. In any fixed path the cross-side edge set is invariant. A
nonhorizontal cross-side edge `(i,j)` would have to occur alongside its
reflection $(j,i)$, and they would cross. Thus all cross-side edges of a
fixed path are horizontal. Each such edge is individually invariant under
reflection, so, under reversal, it must be the unique middle edge. Every
nonterminal eyelet requires a cross-side edge, so the $n-1$ internal
heights require $n-1$ horizontal edges. For n ≥ 2, the only possibility
is $n=2$, where 1234 is indeed fixed. The single edge for $n=1$
is fixed too. Hence $a(n)=P_n/2$ for the OEIS range n ≥ 3.


## Arithmetic and bit costs

With factorials and Pascal binomial coefficients precomputed through $n$,
one term takes $\Theta(n^3)$ arithmetic operations and $O(n^2)$ stored
integers. There are $O(n^2)$ pairs $(q,m)$ and at most $O(n)$ coefficient
summands per pair. For the first row, take $q$ and odd $m$ between
$n/16$ and $n/8$ for large $n$. This gives $\Theta(n^2)$ admissible
pairs, each with $\Theta(n)$ coefficient summands. Computing the table
through $N$ by this evaluation takes $\Theta(N^4)$ arithmetic operations,
with a single precomputation through $N$.

The intermediate integers have $O(n\log n)$ bits. Factorials have
that bound, the binomials have $O(n)$ bits, and the number of summands
is polynomial. If $M(b)$ is the bit cost of multiplying $b$-bit integers,
a bit-time upper bound is $O(n^3 M(n\log n))$ for one term under the
usual assumption $M(b)\ge b$. The arithmetic count alone treats
each integer operation as one step.

## Prior work and evidence

Theorem 8 of Khrabrov and Kokhas gives an exact non-self-crossing count
for a path from upper left to lower right, with the geometric
non-intersection convention used in their proof restricting vertical links
to neighboring eyelets. It counts that fixed-endpoint model directly.
Here the finish is upper right, same-side segments are unrestricted by the
geometric test, and mirror partners form one class. At three eyelet
pairs their count is 5 and A079410 gives 2. The A079410 value 7
belongs to four pairs. Their theorem also gives a separate formula for
top-to-top lacings with crossings allowed, the model of A078698.
[Khrabrov and Kokhas, Theorem 8](https://arxiv.org/html/1505.06309)

The [sequence notes](README.md) identify the published indices, list the
verification methods and ranges, and describe the scope of the prior-work
search. See the [repository README](../README.md) for AI assistance.
