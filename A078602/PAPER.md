# An Exact Enumeration Formula for Restricted Shoelace Arrangements: Extending OEIS A078602

We derive a finite factorial sum for lacing paths with fixed endpoints
that avoid three consecutive neighboring eyelets traversed in order
within one column. The derivation uses signed inclusion–exclusion over
clusters of forbidden triples. Direct path counting agrees through eleven
eyelet pairs. A smaller enumeration using one column at a time agrees
through seventeen.

## Count visits to each side

Label the holes on each side from 1 at the opening to $n$ at the far end. Start at left 1, use every hole once, and finish at right 1. A forbidden triple is three consecutive entries in the path at neighboring levels in a single column, in order up or down. Left 1, left 2, left 3 is forbidden. Left 1, left 3, left 2 is allowed. The original program fixes the endpoints in this way and counts every valid order before applying its separate symmetry calculation. [OEIS entry](https://oeis.org/A078602) · [Sloane's original program](https://oeis.org/A078602/a078602.txt)

A **visit** here means an uninterrupted stretch on one side. The lace alternates left and right visits, beginning on the left and ending on the right. It therefore makes the same number $k$ of visits to each side. Read the right side backward from its endpoint, so both one-side lists begin with hole 1. Reversal preserves the forbidden-triple rule.

Let $B_{n,k}$ count the ways to order the holes on one side, starting at 1, and cut the list into $k$ nonempty visits. Each visit must obey the rule. Given a left list and a right list with the same $k$, reverse the entire right list including its cuts and interleave the visits. This recovers exactly one full lacing. Conversely, following a full lacing recovers both lists and every cut. Consequently

$$a(n)=\sum_{k=1}^{n}B_{n,k}^2.$$

With three pairs, the possible one-side lists are 123 and 132. With one visit only 132 works. With two visits either list can be cut in either gap, giving four choices. With three visits each hole stands alone, so both lists work. This gives $1^2+4^2+2^2=21$. Squaring counts ordered left and right choices, including mirror partners when distinct.

The verifier groups one-side lists by the positions of their forbidden triples. A cut in either gap of such a triple breaks it. At $n=10$ this examines $9!=362{,}880$ one-side lists, then tests the 512 possible cut patterns against the distinct groups. It avoids enumerating $18!$ full paths. A separate direct enumeration tests every interior permutation for $n=1$ through 5.

There is also a check on the intermediate counts. A lacing is symmetric precisely when its two one-side descriptions agree after reading them from their respective endpoints. Therefore $\sum_k B_{n,k}$ counts symmetric lacings. The script checks all eight published symmetric counts as well. [OEIS A078676](https://oeis.org/A078676)

## A finite factorial formula for every positive n

Let $[x^n]$ mean the coefficient of $x^n$ in the expansion at zero. Define

$$W(x)=-\frac{x^3}{1+x+x^2},\qquad
c_{n,i}=[x^n](x+W(x))(x+2W(x))^{i-1}.$$

Then

$$\boxed{a(n)=\sum_{i=1}^{n}\sum_{j=1}^{n}c_{n,i}\,c_{n,j}\,(i+j-2)!}.$$

Only coefficients through degree $n$ are needed. The supplied truncated polynomial multiplication takes $O(n^3)$ integer arithmetic operations per term. This counts each integer operation as one step. Intermediate values can have $O(n\log n)$ bits, since the coefficients arise from signed counts of marked blocks and the factorials have arguments at most $2n-2$. The case $n=1$ gives $0!=1$.

**Proof.** For each three neighboring levels on each side, mark the event that the path traverses all three consecutively in either direction. Inclusion–exclusion counts paths with a selected set of events forced and gives each such set sign $(-1)^{\#\text{events}}$. A path with $t>0$ violations contributes $(1-1)^t=0$ when all its possible markings are summed. A valid path contributes 1.

Overlapping marked triples force an entire interval of levels to appear as one unbroken block, in increasing or decreasing order. For example, marking 123 and 345 forces the block 12345 or its reverse. The common hole 3 can occur only once, with one neighbor on each side of it in the path. More generally the marked triples force both edges of each triple. A connected union of these edges is a path along the levels, so its traversal is determined by its orientation.

For a connected block, sort the marked triples by their lowest level. After the first marked triple, the next start advances by one or two levels. These are exactly the choices that keep the new triple overlapping the preceding one. Conversely, every sequence of these advances describes one marking of a connected interval. The first mark contributes $-x^3$, where the exponent counts holes. Each additional mark contributes either $-x$ or $-x^2$. Summing over all numbers of additional marks gives $W(x)=-x^3/(1+x+x^2)$ for each specified orientation.

A singleton contributes $x$. Every longer block has two orientations, except the block containing the endpoint on that side. The terminal lies at the end of its column, so its block must be traversed away from left 1 or toward right 1, respectively. In spatial order from the endpoint, a side with $i$ blocks therefore has signed weight $[x^n](x+W)(x+2W)^{i-1}$. Two spatially neighboring blocks may touch without sharing an eyelet. The chosen marks still determine their boundary uniquely.

Contract each block to a labeled unit. Expanding any ordering of the units with the fixed orientations gives exactly one path that preserves the marked triples. The left endpoint block is first and the right endpoint block is last. The remaining $i+j-2$ distinguishable units can be ordered arbitrarily. Extra, unmarked violations are allowed at this stage, as inclusion–exclusion requires. This supplies the factorial and proves the formula. For $n=3$ the nonzero weights are $c_{3,1}=-1$ and $c_{3,3}=1$, yielding $4!-2(2!)+0!=21$.

## Coefficient recurrence

Summing the block series over $i$ gives the bivariate series
$$
\sum_{n,i\ge1}c_{n,i}u^i x^n
=\frac{u(x+W(x))}{1-u(x+2W(x))}
=\frac{u(x-x^3)}{1-x^3-u(x-2x^3+x^4)}.
$$
Coefficient extraction from the last denominator gives a constant-length
recurrence for each $c_{n,i}$. The [JavaScript verifier](verify-shoelaces.cjs)
uses this recurrence and checks the coefficients by a separate edge-based
calculation. The final double sum still takes $O(n^2)$ arithmetic
operations for one value of $n$ after its coefficient row is available.

## What the originality check establishes

The OEIS entry credits N. J. A. Sloane with the sequence in 2002 and Hugo Pfoertner with terms 7 and 8 in 2005. The OEIS baseline used here ends at 8. Sean A. Irvine published a recursive implementation for this exact sequence by July 7, 2025. The linked Java file contains the algorithm and gives neither candidate integer explicitly. [OEIS record](https://oeis.org/A078602/internal) · [OEIS data file](https://oeis.org/A078602/b078602.txt) · [Irvine's dated source](https://github.com/archmageirvine/joeis/blob/87dbc58d3290be71e72ec96a57ca88789a3fda5b/src/irvine/oeis/a078/A078602.java)

The four revisions in the OEIS GitHub data mirror, dated February 20 and April 26, 2023 and July 7 and July 21, 2025, each display the same eight terms. [OEIS mirror revision history](https://github.com/oeis/oeisdata/commits/main/seq/A078/A078602.seq)

The November 30 OEIS stripped catalog contains 402,183 sequence records. An exact comma-delimited term search returned zero hits for both integers. To repeat it against a copy of the catalog, run `python3 scan_catalog.py /path/to/stripped.gz`. The downloadable catalog changes over time. The saved output gives the catalog date, SHA-256 checksum and the A078602 row. The catalog covers the terms displayed in sequence entries. Extended tables, comments, articles and unindexed work can contain additional numbers. [Scan output](catalog-scan.txt) · [OEIS catalog download](https://oeis.org/stripped.gz)

Web searches included each integer in quotes, the comma-formatted integers with “shoelace” or “eyelets”, and “A078602” with “formula”, “enumeration”, “Pfoertner” and “jOEIS”. These searches found no earlier explicit publication of either value. One close result, A078698, requires every eyelet to have a direct connection across the shoe and already gives 20 at three pairs. The published work on Hertzsprung patterns treats the underlying consecutive-value pattern and cluster method. The finite formula above specializes that machinery to this shoe and its fixed endpoints. The searches found no prior source giving that particular formula. Publication priority remains open. [Related lacing sequence](https://oeis.org/A078698) · [Anders Claesson on the cluster method](https://arxiv.org/abs/2012.15309)

See the [sequence notes](README.md) for verification ranges and commands and the [repository README](../README.md) for AI assistance.
