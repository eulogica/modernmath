(sec-young-diagrams)=
# Young diagrams

A Young diagram is an arrangement of finitely many cells in rows, in which all rows start in the same column and no row is longer than the
row above it. The lengths of the rows form a partition of the number of the cells, and every partition is obtained in this way from
exactly one diagram. So statements on partitions can be proved by operations on diagrams. The main example is the reflection of a diagram,
which exchanges rows and columns.

This page contains the following statements.

* {prf:ref}`def-young-diagram`: Young diagrams.
* {prf:ref}`prop-young-lattice`: the lattice of the Young diagrams.
* {prf:ref}`def-young-transpose`: the transpose of a Young diagram.
* {prf:ref}`prop-young-transpose`: transposition is an automorphism of the lattice.
* {prf:ref}`def-row-lengths`: the lengths of the rows and columns.
* {prf:ref}`prop-row-lengths`: their basic properties.
* {prf:ref}`thm-young-diagrams-sequences`: Young diagrams and weakly decreasing sequences.
* {prf:ref}`cor-young-diagrams-partitions`: Young diagrams and partitions of integers.
* {prf:ref}`def-conjugate-partition`: the conjugate of a partition.
* {prf:ref}`prop-conjugate-partition`: the parts of the conjugate partition.
* {prf:ref}`cor-partitions-at-most-k-parts`: partitions into at most $k$ parts.
* {prf:ref}`thm-self-conjugate-partitions`: self-conjugate partitions and distinct odd parts.
* {prf:ref}`ex-young-diagrams`: some diagrams.

The set $\mathbb{N}$ contains $0$. We draw the pair $(i,j)\in\mathbb{N}\times\mathbb{N}$ as a cell in row $i$ and column $j$. The rows are
numbered from top to bottom and the columns from left to right, and both numbers start with $0$.

:::{prf:definition} Young diagram
:label: def-young-diagram

A *Young diagram* is a finite subset $\mu$ of $\mathbb{N}\times\mathbb{N}$ with the following property: if $(i,j)\in\mu$, $i'\leq i$,
and $j'\leq j$, then $(i',j')\in\mu$. The elements of $\mu$ are its *cells*, and their number $|\mu|$ is the *size* of $\mu$.
The Young diagrams are ordered by inclusion.
:::

So with every cell a Young diagram contains all cells above it and to the left of it. A Young diagram is also called a *Ferrers
diagram*, in particular if dots are drawn instead of cells.

:::{prf:proposition} Lattice of Young diagrams
:label: prop-young-lattice

If $\mu$ and $\nu$ are Young diagrams, then $\mu\cup\nu$ and $\mu\cap\nu$ are Young diagrams. The set of all Young diagrams is a
distributive lattice with the join $\mu\cup\nu$ and the meet $\mu\cap\nu$. Its least element is the empty diagram, and it has no greatest
element.
:::

:::{prf:proof}
Let $(i,j)$ be a cell of $\mu\cup\nu$. It belongs to one of the two diagrams, and then this diagram contains all cells $(i',j')$ with
$i'\leq i$ and $j'\leq j$. The same argument with both diagrams applies to $\mu\cap\nu$. Since the order is the inclusion, the union is
the least upper bound and the intersection is the greatest lower bound. The distributive law holds for unions and intersections of sets.
The empty set is a Young diagram. For every Young diagram $\mu$ there is a larger one, for example the union of $\mu$ and the set of the
cells $(0,j)$ with $j\leq|\mu|$, which has $|\mu|+1$ elements.
:::

This lattice is called *Young's lattice*.

:::{prf:definition} Transpose
:label: def-young-transpose

The *transpose* of a Young diagram $\mu$ is the Young diagram $\mu'=\{(j,i):(i,j)\in\mu\}$.
:::

The diagram $\mu'$ is the reflection of $\mu$ in the main diagonal, which consists of the cells $(i,i)$.

:::{prf:proposition} Transposition
:label: prop-young-transpose

Let $\mu$ and $\nu$ be Young diagrams.

1. We have $(\mu')'=\mu$ and $|\mu'|=|\mu|$.
1. We have $\mu\subseteq\nu$ if and only if $\mu'\subseteq\nu'$.

So the map $\mu\mapsto\mu'$ is an automorphism of the lattice of the Young diagrams, and it is its own inverse.
:::

:::{prf:proof}
The map $(i,j)\mapsto(j,i)$ is a bijection from $\mathbb{N}\times\mathbb{N}$ to itself, and it is its own inverse. It maps $\mu$ to
$\mu'$. This gives (1) and (2). A bijection between two lattices is an isomorphism if it preserves the order in both directions.
:::

:::{prf:definition} Lengths of rows and columns
:label: def-row-lengths

Let $\mu$ be a Young diagram. For $i\in\mathbb{N}$ let $\mu_i$ be the number of the cells of $\mu$ in row $i$. It is the *length* of
the row $i$. The length of the column $j$ is the number of the cells of $\mu$ in column $j$.
:::

:::{prf:proposition} Properties of the lengths
:label: prop-row-lengths

Let $\mu$ be a Young diagram, and let $i,j\in\mathbb{N}$.

1. We have $(i,j)\in\mu$ if and only if $j<\mu_i$. So the cells in row $i$ are $(i,0),(i,1),\dots,(i,\mu_i-1)$.
1. The length of the column $j$ of $\mu$ is the length $\mu'_j$ of the row $j$ of the transpose, and $(i,j)\in\mu$ if and only if
   $i<\mu'_j$.
1. We have $\mu_0\geq\mu_1\geq\mu_2\geq\cdots$ and $\mu'_0\geq\mu'_1\geq\mu'_2\geq\cdots$.
1. We have $|\mu|=\sum_{i}\mu_i=\sum_j\mu'_j$.
:::

:::{prf:proof}
(1) If $(i,j)\in\mu$, then $(i,j')\in\mu$ for all $j'\leq j$. So the set $\{j:(i,j)\in\mu\}$ is finite and contains with every element all
smaller elements. Since it has $\mu_i$ elements, it is $\{0,\dots,\mu_i-1\}$.

(2) The cells of $\mu$ in column $j$ correspond to the cells of $\mu'$ in row $j$. The second part is (1) for the transpose.

(3) Let $i\leq i'$. If $j<\mu_{i'}$, then $(i',j)\in\mu$ by (1). Hence $(i,j)\in\mu$, and $j<\mu_i$. So $\mu_{i'}\leq\mu_i$. The second
part is the first part for the transpose.

(4) Every cell belongs to exactly one row and to exactly one column.
:::

By (3) and (4), only finitely many of the numbers $\mu_i$ are positive, and they are the numbers $\mu_i$ with $i<\mu'_0$.

:::{prf:theorem} Diagrams and sequences
:label: thm-young-diagrams-sequences

The map that sends a Young diagram $\mu$ to the sequence $(\mu_0,\mu_1,\dots,\mu_{\ell-1})$ of its positive row lengths is a bijection
from the set of the Young diagrams to the set of the finite weakly decreasing sequences of positive integers. The number $\ell$ of the
terms is the length $\mu'_0$ of the column $0$, and the sum of the terms is $|\mu|$. If the sequence $w=(w_0,\dots,w_{\ell-1})$ is given,
then

$$
\mu=\{(i,j):0\leq i<\ell,\ 0\leq j<w_i\}
$$

is the only Young diagram that is mapped to $w$.
:::

:::{prf:proof}
By {prf:ref}`prop-row-lengths` the sequence of the row lengths is weakly decreasing with the sum $|\mu|$, and $\mu_i>0$ holds if
and only if $(i,0)\in\mu$, which means that $i<\mu'_0$. The same proposition shows that $\mu$ is determined by its row lengths.
Conversely, let $w$ be a weakly decreasing sequence of positive integers, and let $\mu$ be the set in the theorem. It is finite. If
$(i,j)\in\mu$, $i'\leq i$, and $j'\leq j$, then $j'\leq j<w_i\leq w_{i'}$, and so $(i',j')\in\mu$. Hence $\mu$ is a Young diagram, and its
row lengths are $w_0,\dots,w_{\ell-1}$, followed by zeros.
:::

:::{prf:corollary} Diagrams and partitions
:label: cor-young-diagrams-partitions

Let $n\geq0$. The map that sends a Young diagram to the multiset of its positive row lengths is a bijection from the set of the Young
diagrams of size $n$ to the set of the partitions of $n$.
:::

:::{prf:proof}
A finite multiset of positive integers can be written in exactly one way as a weakly decreasing sequence. So this follows from
{prf:ref}`thm-young-diagrams-sequences`.
:::

The diagram that corresponds to a partition $\lambda$ is called the Young diagram of $\lambda$. The parts of $\lambda$ in decreasing order
are the lengths of its rows, and they are denoted by $\lambda_0\geq\lambda_1\geq\cdots$. We set $\lambda_i=0$ if $i$ is at least the
number of the parts.

:::{prf:definition} Conjugate partition
:label: def-conjugate-partition

The *conjugate* of a partition $\lambda$ of $n$ is the partition $\lambda'$ of $n$ whose Young diagram is the transpose of the Young
diagram of $\lambda$. The partition $\lambda$ is *self-conjugate* if $\lambda'=\lambda$.
:::

:::{prf:proposition} Parts of the conjugate
:label: prop-conjugate-partition

Let $\lambda$ be a partition. Then $(\lambda')'=\lambda$. For every $j\geq0$ the number $\lambda'_j$ is the number of the parts of
$\lambda$ that are greater than $j$. In particular, the number of the parts of $\lambda$ is the largest part of $\lambda'$ if $\lambda$ is
not empty.
:::

:::{prf:proof}
The first statement is {prf:ref}`prop-young-transpose`. By {prf:ref}`prop-row-lengths` the number $\lambda'_j$ is the number
of the cells in the column $j$ of the diagram of $\lambda$. There is a cell $(i,j)$ in this column if and only if $j<\lambda_i$. For $j=0$
we get the number of all parts of $\lambda$, and $\lambda'_0$ is the largest part of $\lambda'$.
:::

:::{prf:corollary} Partitions into at most $k$ parts
:label: cor-partitions-at-most-k-parts

Let $n$ and $k$ be nonnegative integers. There are as many partitions of $n$ into at most $k$ parts as partitions of $n$ in which every
part is at most $k$.
:::

:::{prf:proof}
By {prf:ref}`prop-conjugate-partition` the map $\lambda\mapsto\lambda'$ is a bijection from the first set to the second set. Its
inverse is $\lambda\mapsto\lambda'$ too.
:::

:::{prf:theorem} Self-conjugate partitions
:label: thm-self-conjugate-partitions

Let $n\geq0$. There are as many self-conjugate partitions of $n$ as partitions of $n$ into different odd parts.
:::

:::{prf:proof}
By {prf:ref}`cor-young-diagrams-partitions` we can count the Young diagrams $\mu$ of size $n$ with $\mu'=\mu$. Let $\mu$ be such a
diagram, and let $d$ be the number of its cells on the main diagonal. These are the cells $(i,i)$ with $i<d$. For $i<d$ let $H_i$ be the
set of the cells $(a,b)\in\mu$ with $\min(a,b)=i$. If $(a,b)\in\mu$, then $(m,m)\in\mu$ for $m=\min(a,b)$. So $\mu$ is the disjoint union
of the sets $H_0,\dots,H_{d-1}$. Let $h_i=\mu_i-i$. The set $H_i$ consists of the $h_i$ cells $(i,b)$ with $i\leq b<\mu_i$ and of their
reflections $(b,i)$, and the cell $(i,i)$ is its own reflection. So $|H_i|=2h_i-1$. We have $h_i\geq1$ since $(i,i)\in\mu$, and
$h_{i+1}<h_i$ since $\mu_{i+1}\leq\mu_i$. Hence the numbers $2h_i-1$ are the parts of a partition of $n$ into different odd parts. It
determines $d$ and the numbers $h_i$, and hence $\mu$.

Conversely, let a partition of $n$ into different odd parts be given. We write its parts as $2h_0-1>2h_1-1>\dots>2h_{d-1}-1$ with integers
$h_0>h_1>\dots>h_{d-1}\geq1$. Let $U$ be the set of the pairs $(i,b)$ with $0\leq i<d$ and $i\leq b<i+h_i$, let $U'=\{(b,i):(i,b)\in U\}$,
and let $\mu=U\cup U'$. We have to show that $\mu$ is a Young diagram. Since $h_i\geq h_{i+1}+1$, the numbers $i+h_i$ are weakly
decreasing. Let $(i,b)\in U$, $i'\leq i$, and $b'\leq b$. If $i'\leq b'$, then $b'\leq b<i+h_i\leq i'+h_{i'}$, and so $(i',b')\in U$. If
$b'<i'$, then $b'<i'\leq i\leq b<i+h_i\leq b'+h_{b'}$, and so $(b',i')\in U$ and $(i',b')\in U'$. By reflection the same holds for the
elements of $U'$. So $\mu$ is a Young diagram with $\mu'=\mu$. Its row $i$ with $i<d$ contains $(i,b)$ with $b\geq i$ if and only if
$b<i+h_i$, and so $\mu_i-i=h_i$. Its diagonal has the $d$ cells $(i,i)$ with $i<d$. Hence $\mu$ is mapped to the given partition by the
first construction.
:::

:::{prf:example} Some diagrams
:label: ex-young-diagrams

1. The Young diagrams of the partition $4+3+1$ of $8$ and of its conjugate $3+2+2+1$ are

   $$
   \begin{array}{cccc}\square&\square&\square&\square\\\square&\square&\square&\\\square&&&\end{array}
   \qquad\text{and}\qquad
   \begin{array}{ccc}\square&\square&\square\\\square&\square&\\\square&\square&\\\square&&\end{array}.
   $$

1. The self-conjugate partitions of $8$ are $4+2+1+1$ and $3+3+2$. By the proof of {prf:ref}`thm-self-conjugate-partitions` they
   correspond to the partitions $7+1$ and $5+3$ into different odd parts.
1. There are three Young diagrams of size $3$. They belong to the partitions $3$, $2+1$, and $1+1+1$. The union of the first and the
   last one is the diagram of $3+1+1$, and their intersection is the diagram with one cell.
:::

% history

The idea to represent a partition by its diagram goes back to Ferrers and Sylvester (Section I.1, Notes and
references of {cite}`Macdonald1995`). The diagrams are named after Alfred Young, who introduced tableaux, which are fillings of diagrams with
numbers. Some authors draw the first row at the bottom, as in coordinate geometry. The proof of
{prf:ref}`thm-self-conjugate-partitions` with the hooks $H_i$ is in the book of Stanley (Proposition 1.8.4 of {cite}`Stanley2012`).

% formalisation-note

Young diagrams, their lattice, transposition, the lengths of the rows and columns, and {prf:ref}`thm-young-diagrams-sequences` are
formalised in Mathlib by Jake Levinson in the file `Mathlib/Combinatorics/Young/YoungDiagram.lean`. The relation to partitions and
the conjugate of a partition are due to Kevin Gomez, in the file `Mathlib/Combinatorics/Enumerative/Partition/YoungDiagram.lean`.
