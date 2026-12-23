(sec-szemeredi-regularity-lemma)=
# Szemerédi's regularity lemma

Szemerédi's regularity lemma says that the vertices of every large graph can be divided into a bounded number of parts of
almost equal size such that the edges between most pairs of parts are distributed almost as evenly as in a random graph.
The number of parts depends only on the precision, and not on the graph. The lemma is one of the main tools of extremal
graph theory. [](#sec-triangle-removal-lemma) contains one of its applications.

This page contains the following statements.

* {prf:ref}`def-edge-density`: the edge density of two sets of vertices.
* {prf:ref}`prop-edge-density`: basic properties of the edge density.
* {prf:ref}`def-uniform-pair`: $\varepsilon$-uniform pairs of sets of vertices.
* {prf:ref}`prop-uniform-pair`: basic properties of uniform pairs.
* {prf:ref}`def-uniform-partition`: equipartitions and $\varepsilon$-uniform partitions.
* {prf:ref}`prop-uniform-partition`: basic properties of these partitions.
* {prf:ref}`lem-equitable-refinement`: dividing a partition into parts of almost equal size.
* {prf:ref}`def-partition-energy`: the energy of a partition.
* {prf:ref}`prop-partition-energy`: the energy is at most $1$.
* {prf:ref}`lem-mean-of-squares`: the mean of the squares.
* {prf:ref}`prop-energy-increment`: increasing the energy.
* {prf:ref}`thm-szemeredi-regularity`: Szemerédi's regularity lemma.

Graphs are defined in {prf:ref}`def-graph`. All graphs on this page are finite. Partitions of a set are defined
in {prf:ref}`def-set-partition`. Their blocks are called parts on this page.

:::{prf:definition} Edge density
:label: def-edge-density

Let $G$ be a graph and let $A$ and $B$ be sets of vertices of $G$. Let $e(A,B)$ be the number of pairs
$(a,b)\in A\times B$ such that $a$ and $b$ are adjacent. If $A$ and $B$ are nonempty, the *edge density* of $A$ and
$B$ is

$$
d(A,B)=\frac{e(A,B)}{|A|\,|B|},
$$

and otherwise $d(A,B)=0$.
:::

If $A$ and $B$ are disjoint, then $e(A,B)$ is the number of edges with one end in $A$ and one end in $B$. In general an edge
with both ends in $A\cap B$ is counted twice.

:::{prf:proposition} Properties of the edge density
:label: prop-edge-density

Let $A$ and $B$ be sets of vertices of a graph $G$.

1. We have $d(A,B)=d(B,A)$ and $0\leq d(A,B)\leq1$.
1. Let $P$ be a partition of $A$, and let $Q$ be a partition of $B$. Then $e(A,B)=\sum_{U\in P}\sum_{W\in Q}e(U,W)$. So
   if $A$ and $B$ are nonempty, then

   $$
   d(A,B)=\sum_{U\in P}\sum_{W\in Q}\frac{|U|\,|W|}{|A|\,|B|}\,d(U,W).
   $$

1. Let $\delta\in[0,1)$, and let $A'\subseteq A$ and $B'\subseteq B$ be sets with $|A'|\geq(1-\delta)|A|$ and
   $|B'|\geq(1-\delta)|B|$. Then $|d(A',B')-d(A,B)|\leq2\delta$.
:::

:::{prf:proof}
(1) The map $(a,b)\mapsto(b,a)$ is a bijection between the pairs that are counted in $e(A,B)$ and in $e(B,A)$, and there
are at most $|A|\,|B|$ such pairs.

(2) Every pair in $A\times B$ belongs to $U\times W$ for exactly one $U\in P$ and one $W\in Q$. This gives the first
equality. The second one follows, because $e(U,W)=|U|\,|W|\,d(U,W)$.

(3) If $A$ or $B$ is empty, both densities are $0$. Let $A$ and $B$ be nonempty. Then $A'$ and $B'$ are nonempty. Let
$p=\frac{|A'|\,|B'|}{|A|\,|B|}$. Then $p\geq(1-\delta)^2\geq1-2\delta$. The number of the pairs in $A\times B$ that are not
in $A'\times B'$ is $(1-p)|A|\,|B|$. So $d(A,B)=p\,d(A',B')+q$ with $0\leq q\leq1-p$, and

$$
d(A,B)-d(A',B')=q-(1-p)\,d(A',B').
$$

This number lies between $-(1-p)$ and $1-p$, and $1-p\leq2\delta$.
:::

:::{prf:definition} Uniform pair
:label: def-uniform-pair

Let $G$ be a graph, let $A$ and $B$ be sets of vertices of $G$, and let $\varepsilon>0$. The pair $(A,B)$ is
*$\varepsilon$-uniform*, or *$\varepsilon$-regular*, if

$$
|d(A',B')-d(A,B)|<\varepsilon
$$

for all sets $A'\subseteq A$ and $B'\subseteq B$ with $|A'|\geq\varepsilon|A|$ and $|B'|\geq\varepsilon|B|$.
:::

The word is also used for the weaker condition $|d(A',B')-d(A,B)|\leq\varepsilon$. This makes no difference for the regularity lemma, because a
pair that is $\varepsilon$-uniform in this weaker sense is $\varepsilon'$-uniform in the sense of
{prf:ref}`def-uniform-pair` for every $\varepsilon'>\varepsilon$.

:::{prf:proposition} Properties of uniform pairs
:label: prop-uniform-pair

Let $A$ and $B$ be sets of vertices of a graph $G$, and let $\varepsilon>0$.

1. If $(A,B)$ is $\varepsilon$-uniform, then $(B,A)$ is $\varepsilon$-uniform.
1. If $(A,B)$ is $\varepsilon$-uniform and $\varepsilon'\geq\varepsilon$, then $(A,B)$ is $\varepsilon'$-uniform.
1. If $\varepsilon\geq1$, then $(A,B)$ is $\varepsilon$-uniform.
1. If $A$ and $B$ have exactly one element, then $(A,B)$ is $\varepsilon$-uniform.
:::

:::{prf:proof}
(1) This follows from $d(A,B)=d(B,A)$.

(2) Every pair $(A',B')$ that satisfies the conditions for $\varepsilon'$ satisfies them for $\varepsilon$.

(3) By (2) we may assume that $\varepsilon=1$. If $|A'|\geq|A|$ and $|B'|\geq|B|$, then $A'=A$ and $B'=B$.

(4) If $|A'|\geq\varepsilon|A|$ and $|B'|\geq\varepsilon|B|$, then $A'$ and $B'$ are nonempty. So $A'=A$ and $B'=B$.
:::

:::{prf:definition} Equipartition, uniform partition
:label: def-uniform-partition

A partition of a finite set is an *equipartition* if the numbers of elements of any two parts differ by at most $1$.

Let $G$ be a graph, let $P$ be a partition of $V(G)$ into $k$ parts, and let $\varepsilon>0$. The partition $P$ is
*$\varepsilon$-uniform* if there are at most $\varepsilon k(k-1)$ pairs $(U,W)$ of different parts of $P$ that are not
$\varepsilon$-uniform.
:::

The number of all pairs $(U,W)$ of different parts is $k(k-1)$. The definition is also used with the bound $\varepsilon k^2$ in place of $\varepsilon k(k-1)$.

:::{prf:proposition} Properties of equipartitions and uniform partitions
:label: prop-uniform-partition

Let $G$ be a graph with $n\geq1$ vertices and let $\varepsilon>0$.

1. The parts of an equipartition of $V(G)$ into $k$ parts have $\lfloor n/k\rfloor$ or $\lceil n/k\rceil$ elements. For
   every integer $k$ with $1\leq k\leq n$ there is an equipartition of $V(G)$ into $k$ parts.
1. If a partition is $\varepsilon$-uniform and $\varepsilon'\geq\varepsilon$, then it is $\varepsilon'$-uniform.
1. If $\varepsilon\geq1$, every partition of $V(G)$ is $\varepsilon$-uniform.
1. The partition of $V(G)$ into sets with one element is an $\varepsilon$-uniform equipartition.
:::

:::{prf:proof}
(1) Let $a$ be the least number of elements of a part and let $b<k$ be the number of the parts with $a+1$ elements. Then
$n=ak+b$, so $a=\lfloor n/k\rfloor$, and $a+1=\lceil n/k\rceil$ if $b>0$. If $1\leq k\leq n$, we write $n=ak+b$ with
$0\leq b<k$ and divide $V(G)$ into $b$ sets with $a+1$ elements and $k-b$ sets with $a\geq1$ elements.

(2), (3), and (4) follow from the corresponding assertions of {prf:ref}`prop-uniform-pair`.
:::

The lemma is proved in the following way. If a partition is not $\varepsilon$-uniform, one can divide its parts in such a way
that a certain number, the energy, increases by a fixed amount. The energy is at most $1$, so this can be done only a
bounded number of times. The new parts have to be of almost equal size, and for this we need the following lemma.

:::{prf:lemma} Division into parts of almost equal size
:label: lem-equitable-refinement

Let $P$ be a partition of a finite set $S$, and let $a,b\geq0$ and $m\geq1$ be integers such that $|S|=am+b(m+1)$. Then
there is a partition $Q$ of $S$ into $a$ sets with $m$ elements and $b$ sets with $m+1$ elements such that for every part $U$
of $P$ at most $m$ elements of $U$ are not contained in the union of the parts of $Q$ that are subsets of $U$.
:::

:::{prf:proof}
We choose pairwise disjoint subsets of $S$, each of which is contained in a part of $P$, namely $a'\leq a$ sets with $m$
elements and $b'\leq b$ sets with $m+1$ elements, in such a way that $a'+b'$ is as large as possible. Let $R$ be the set of
the elements of $S$ that belong to none of these sets. Then $|R|=(a-a')m+(b-b')(m+1)$. We divide $R$ into $a-a'$ sets with
$m$ elements and $b-b'$ sets with $m+1$ elements in an arbitrary way. Together with the chosen sets they form a partition
$Q$ of $S$.

Let $U$ be a part of $P$. The elements of $U\setminus R$ belong to chosen sets that are contained in $U$. Suppose that
$|U\cap R|>m$. Then $R\neq\emptyset$, so $a'<a$ or $b'<b$, and $U\cap R$ has a subset with $m$ elements and a subset with
$m+1$ elements. So we could have chosen one more set, a contradiction.
:::

:::{prf:definition} Energy
:label: def-partition-energy

Let $G$ be a graph, and let $P$ be a partition of $V(G)$ into $k\geq1$ parts. The *energy* of $P$ is

$$
q(P)=\frac{1}{k^2}\sum_{(U,W)}d(U,W)^2,
$$

where the sum is over the pairs $(U,W)$ of different parts of $P$.
:::

There are other versions of this definition. One can take the sum over the pairs $\{U,W\}$, which gives half of this number, or
weight the squares with the sizes of the parts.

:::{prf:proposition} Bounds for the energy
:label: prop-partition-energy

We have $0\leq q(P)\leq1$ for every partition $P$ of the set of vertices of a graph with at least one vertex.
:::

:::{prf:proof}
There are $k(k-1)\leq k^2$ summands, and each of them lies between $0$ and $1$.
:::

:::{prf:lemma} Mean of the squares
:label: lem-mean-of-squares

Let $I$ be a nonempty finite set, let $x_i$ be a real number for every $i\in I$, and let $\mu$ be the mean of these numbers.
Let $J$ be a nonempty subset of $I$, and let $\mu_J$ be the mean of the numbers $x_i$ for $i\in J$. Then

$$
\frac{1}{|I|}\sum_{i\in I}x_i^2\geq\mu^2+\frac{|J|}{|I|}\,(\mu_J-\mu)^2.
$$
:::

:::{prf:proof}
We have $\sum_{i\in I}(x_i-\mu)^2=\sum_{i\in I}x_i^2-|I|\mu^2$. By the Cauchy–Schwarz inequality

$$
\sum_{i\in I}(x_i-\mu)^2\geq\sum_{i\in J}(x_i-\mu)^2\geq\frac{1}{|J|}\Bigl(\sum_{i\in J}(x_i-\mu)\Bigr)^2=|J|(\mu_J-\mu)^2.
$$
:::

:::{prf:proposition} Energy increment
:label: prop-energy-increment

Let $0<\varepsilon\leq1$, and let $k\geq7$ be an integer with $4^k\varepsilon^5\geq100$. Let $G$ be a graph with
$n\geq k\,16^k$ vertices, and let $P$ be an equipartition of $V(G)$ into $k$ parts that is not $\varepsilon$-uniform. Then
there is an equipartition $Q$ of $V(G)$ into $k\,4^k$ parts such that

$$
q(Q)\geq q(P)+\frac{\varepsilon^5}{4}.
$$
:::

:::{prf:proof}
Let $V_1,\dots,V_k$ be the parts of $P$, let $N=4^k$, and let $m=\lfloor n/(kN)\rfloor$. Since $n\geq kN^2$, we have
$m\geq N\geq100/\varepsilon^5$.

*Construction of $Q$.* Let $1\leq i<j\leq k$. If $(V_i,V_j)$ is not $\varepsilon$-uniform, we choose sets
$X_{ij}\subseteq V_i$ and $X_{ji}\subseteq V_j$ such that

$$
|X_{ij}|\geq\varepsilon|V_i|,\qquad|X_{ji}|\geq\varepsilon|V_j|,\qquad|d(X_{ij},X_{ji})-d(V_i,V_j)|\geq\varepsilon.
$$

For a fixed $i$ there are at most $k-1$ sets $X_{ij}$. They divide $V_i$ into at most $2^{k-1}$ nonempty sets, the
*atoms* of $V_i$, where two elements belong to the same atom if they belong to the same sets $X_{ij}$. Each of the sets
$X_{ij}$ is a union of atoms.

We have $kNm\leq n<kN(m+1)$, so $Nm\leq|V_i|\leq N(m+1)$ by {prf:ref}`prop-uniform-partition`. Hence
$|V_i|=am+b(m+1)$ with $b=|V_i|-Nm$ and $a=N-b$. By {prf:ref}`lem-equitable-refinement`, applied to the atoms of $V_i$,
there is a partition $Q_i$ of $V_i$ into $N$ sets with $m$ or $m+1$ elements such that for every atom $U$ at most $m$
elements of $U$ are not contained in the union of the elements of $Q_i$ that are subsets of $U$. Let
$Q=Q_1\cup\dots\cup Q_k$. This is an equipartition of $V(G)$ into $kN$ parts.

*The sets $X_{ij}$.* Let $\mathcal{A}_{ij}$ be the set of the elements of $Q_i$ that are subsets of $X_{ij}$, and let
$X_{ij}^*$ be their union. Then $|X_{ij}\setminus X_{ij}^*|\leq2^{k-1}m$. On the other hand $|X_{ij}|\geq\varepsilon4^km$,
and $2^k\varepsilon\geq2^k\varepsilon^{5/2}\varepsilon^{-1}\geq10\,\varepsilon^{-1}$. So

$$
\frac{|X_{ij}\setminus X_{ij}^*|}{|X_{ij}|}\leq\frac{1}{2\cdot2^k\varepsilon}\leq\frac{\varepsilon}{20}.
$$

By {prf:ref}`prop-edge-density` we have $|d(X_{ij}^*,X_{ji}^*)-d(X_{ij},X_{ji})|\leq\frac{\varepsilon}{10}$. Moreover
$\mathcal{A}_{ij}$ has at least

$$
\frac{|X_{ij}^*|}{m+1}\geq\frac{19}{20}\cdot\frac{\varepsilon Nm}{m+1}\geq\frac{9}{10}\,\varepsilon N
$$

elements, because $m\geq100$.

*Means of densities.* Let $i\neq j$, and let $\mathcal{A}\subseteq Q_i$ and $\mathcal{B}\subseteq Q_j$ be nonempty sets
with the unions $A$ and $B$. By {prf:ref}`prop-edge-density` the density $d(A,B)$ is a sum of the numbers
$\frac{|U||W|}{|A||B|}d(U,W)$ for $U\in\mathcal{A}$ and $W\in\mathcal{B}$. Since all the sets $U$ and $W$ have $m$ or $m+1$
elements, the factor $\frac{|U||W|}{|A||B|}$ lies between
$\bigl(\frac{m}{m+1}\bigr)^2\frac{1}{|\mathcal{A}||\mathcal{B}|}$ and
$\bigl(\frac{m+1}{m}\bigr)^2\frac{1}{|\mathcal{A}||\mathcal{B}|}$. So $d(A,B)$ differs from the mean of the numbers $d(U,W)$ by
at most

$$
\Bigl(\frac{m+1}{m}\Bigr)^2-1=\frac{2}{m}+\frac{1}{m^2}\leq\frac3m\leq\eta,\qquad\text{where }\eta=\frac{3\varepsilon^5}{100}.
$$

*Means of squares.* For $i\neq j$ let $\mu_{ij}$ be the mean of the numbers $d(U,W)$ for $U\in Q_i$ and $W\in Q_j$, and
let $s_{ij}$ be the mean of their squares. We have $|\mu_{ij}-d(V_i,V_j)|\leq\eta$. All these numbers lie between $0$ and $1$,
so $\mu_{ij}^2\geq d(V_i,V_j)^2-2\eta$. By {prf:ref}`lem-mean-of-squares`

$$
s_{ij}\geq\mu_{ij}^2\geq d(V_i,V_j)^2-2\eta.
$$

Suppose that $(V_i,V_j)$ is not $\varepsilon$-uniform. Let $\mu'$ be the mean of the numbers $d(U,W)$ for
$U\in\mathcal{A}_{ij}$ and $W\in\mathcal{A}_{ji}$. Then

$$
|\mu'-\mu_{ij}|\geq|d(X_{ij},X_{ji})-d(V_i,V_j)|-\frac{\varepsilon}{10}-2\eta
\geq\varepsilon-\frac{\varepsilon}{10}-\frac{6\varepsilon}{100}\geq\frac45\,\varepsilon.
$$

The set $\mathcal{A}_{ij}\times\mathcal{A}_{ji}$ contains at least the part $\frac{81}{100}\varepsilon^2$ of
$Q_i\times Q_j$. So {prf:ref}`lem-mean-of-squares` gives

$$
s_{ij}\geq\mu_{ij}^2+\frac{81}{100}\,\varepsilon^2\cdot\frac{16}{25}\,\varepsilon^2
\geq d(V_i,V_j)^2-2\eta+\frac{\varepsilon^4}{2}.
$$

*Conclusion.* In the sum that defines $q(Q)$ we omit the pairs of sets that are contained in the same set $V_i$. Since
$P$ is not $\varepsilon$-uniform, more than $\varepsilon k(k-1)$ of the pairs $(V_i,V_j)$ with $i\neq j$ are not
$\varepsilon$-uniform. So

$$
q(Q)\geq\frac{1}{k^2N^2}\sum_{i\neq j}N^2s_{ij}
\geq q(P)+\frac{k(k-1)}{k^2}\Bigl(\frac{\varepsilon^5}{2}-\frac{6\varepsilon^5}{100}\Bigr).
$$

Since $k\geq7$, the right hand side is at least $q(P)+\frac67\cdot\frac{44}{100}\,\varepsilon^5\geq
q(P)+\frac{\varepsilon^5}{4}$.
:::

:::{prf:theorem} Szemerédi's regularity lemma
:label: thm-szemeredi-regularity

For every $\varepsilon>0$ and every integer $l\geq1$ there is an integer $M$ with the following property. Every graph $G$
with at least $l$ vertices has an $\varepsilon$-uniform equipartition of $V(G)$ into $k$ parts for some $k$ with
$l\leq k\leq M$.

Let $k_0$ be the largest of the numbers $7$, $l$, and $\lfloor\log_4(100/\varepsilon^5)\rfloor+1$, and let $N$ be the number
that we get from $k_0$ if we apply the map $k\mapsto k\,4^k$ exactly $\lfloor4/\varepsilon^5\rfloor$ times. Then
$M=N\,16^N$ has this property.
:::

:::{prf:proof}
Let $G$ be a graph with $n\geq l$ vertices, and let $M=N\,16^N$. We have $l\leq k_0\leq N\leq M$. If $\varepsilon\geq1$, then
every equipartition into $l$ parts is $\varepsilon$-uniform by {prf:ref}`prop-uniform-partition`. If $n\leq M$, the
partition into sets with one element is $\varepsilon$-uniform and has $n$ parts. So let $\varepsilon<1$ and $n>M$.

We construct equipartitions $P_0,P_1,\dots$ of $V(G)$. Let $P_0$ be an equipartition into $k_0$ parts. Suppose that $P_i$ has
been constructed, that it has $k_i$ parts, and that $i\leq4/\varepsilon^5$. If $P_i$ is $\varepsilon$-uniform, we stop.
Suppose that it is not. Since $k_0\leq k_i\leq N$, we have $k_i\geq7$, $4^{k_i}\varepsilon^5\geq100$, and
$k_i16^{k_i}\leq M<n$. So by {prf:ref}`prop-energy-increment` there is an equipartition $P_{i+1}$ into
$k_{i+1}=k_i4^{k_i}$ parts with $q(P_{i+1})\geq q(P_i)+\varepsilon^5/4$.

If none of the partitions $P_i$ with $i\leq4/\varepsilon^5$ were $\varepsilon$-uniform, then we would have
$q(P_j)\geq j\varepsilon^5/4>1$ for $j=\lfloor4/\varepsilon^5\rfloor+1$, which contradicts
{prf:ref}`prop-partition-energy`. So we stop at an $\varepsilon$-uniform equipartition $P_i$ with
$i\leq4/\varepsilon^5$. The number $k_i$ of its parts satisfies $l\leq k_0\leq k_i\leq N\leq M$.
:::

The number $M$ grows extremely fast if $\varepsilon$ becomes small: it is an iterated exponential whose height is about
$4/\varepsilon^5$.

% history

Diestel's book and the *Handbook of combinatorics* attribute the regularity lemma to a paper of Szemerédi in the
proceedings of a conference that took place in Orsay in 1976 (Chapter 7, notes of {cite}`Diestel2025`, Chapter 23,
Section 1.4 of {cite}`HandbookCombinatorics1995`). We have not seen this paper. Szemerédi needed a first version of the lemma for his
proof that every set of integers of positive upper density contains arbitrarily long arithmetic progressions, which appeared
in 1975. Diestel writes that he did not think of it then as a structure theorem for graphs
(Section 7.7 of {cite}`Diestel2025`).

According to Zhao, Gowers showed in 1997 that iterated exponentials whose height is a power of $1/\varepsilon$ cannot be avoided
in the bound for the number of parts (Theorem 2.1.17 of {cite}`Zhao2023`).

The version with parts of almost equal size and the constants of this page are those of Dillies and Mehta, who formalised the
lemma in Lean and followed lectures of Andrew Thomason. In the definition of a uniform pair, Diestel and Zhao require only
$|d(A',B')-d(A,B)|\leq\varepsilon$ (Section 7.4 of {cite}`Diestel2025`, Definition 2.1.2 of {cite}`Zhao2023`), and Diestel allows a small
exceptional part. Zhao's energy is weighted with the sizes of the parts (Definition 2.1.10 of {cite}`Zhao2023`). A version without the condition on the sizes was formalised in
Isabelle at the same time by Edmonds, Koutsoukou-Argyraki, and Paulson (Introduction of {cite}`DilliesMehta2022`).

% formalisation-note

The results of this page are formalised in Mathlib by Yaël Dillies and Bhavik Mehta: the edge density in the file
`Mathlib/Combinatorics/SimpleGraph/Density.lean`, the regularity lemma in the folder
`Mathlib/Combinatorics/SimpleGraph/Regularity`, and equipartitions in the file
`Mathlib/Order/Partition/Equipartition.lean`.
