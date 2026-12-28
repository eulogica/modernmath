(sec-digraphs-of-matrices)=
# The digraph of a nonnegative matrix

The positions of the positive entries of a square matrix form a digraph on the set of the indices. If no entry is negative, then the paths
in this digraph show which entries of the powers of the matrix are positive. This page contains this relation, the characterisations of
irreducible matrices that follow from it, and the basic properties of primitive matrices.

This page contains the following statements.

* {prf:ref}`def-matrix-digraph`: nonnegative matrices and their digraphs.
* {prf:ref}`thm-matrix-powers-paths`: the positive entries of the powers of a matrix.
* {prf:ref}`def-irreducible-matrix`: irreducible matrices.
* {prf:ref}`thm-irreducible-matrix-powers`: characterisation by the powers of the matrix.
* {prf:ref}`prop-irreducible-matrix-partition`: characterisation by partitions of the indices.
* {prf:ref}`prop-irreducible-matrix-transpose`: the transpose, and the rows of an irreducible matrix.
* {prf:ref}`def-primitive-matrix`: primitive matrices.
* {prf:ref}`prop-primitive-irreducible`: primitive matrices are irreducible.
* {prf:ref}`ex-irreducible-matrices`: matrices of directed cycles.

On this page $I$ is a nonempty set, and $A=(a_{ij})_{i,j\in I}$ is a square matrix with entries in $\mathbb R$. If powers of $A$ occur,
then $I$ is finite. The statements and the proofs are the same for every ordered commutative ring in which products of positive elements
are positive.

:::{prf:definition} Digraph of a matrix
:label: def-matrix-digraph

The matrix $A$ is *nonnegative* if $a_{ij}\geq0$ for all $i,j\in I$. The *digraph* $D(A)$ of $A$ is the digraph on $I$ with
$i\to j$ if and only if $a_{ij}>0$.
:::

For example, the digraph of the adjacency matrix of a finite graph ({prf:ref}`def-adjacency-matrix`) is the digraph in which
$i\to j$ if and only if $i$ and $j$ are adjacent.

:::{prf:theorem} Powers of a matrix and paths
:label: thm-matrix-powers-paths

Let $A$ be a nonnegative matrix, let $I$ be finite, let $k\geq0$, and let $i,j\in I$. The entry of $A^k$ in the row $i$ and the column $j$
is positive if and only if there is a path of length $k$ from $i$ to $j$ in $D(A)$.
:::

:::{prf:proof}
Let the weight of an arrow $i\to j$ of $D(A)$ be $\omega(i\to j)=a_{ij}$. We show by induction on $k$ that

$$
(A^k)_{ij}=\sum_{p}\omega(p),
$$

where the sum is over all paths $p$ of length $k$ from $i$ to $j$. For $k=0$ the matrix $A^0$ is the identity matrix, and there is a path
of length $0$ from $i$ to $j$ only if $i=j$. This path is trivial and has the weight $1$. A path of length $k+1$ from $i$ to $j$ consists
of a path $p$ of length $k$ from $i$ to some $m$ and an arrow $m\to j$. By {prf:ref}`prop-quiver-path-weight` it has the weight
$\omega(p)a_{mj}$. So the sum of the weights of all paths of length $k+1$ from $i$ to $j$ is

$$
\sum_{m\in I,\ a_{mj}>0}(A^k)_{im}a_{mj}=\sum_{m\in I}(A^k)_{im}a_{mj}=(A^{k+1})_{ij}.
$$

The weights of all arrows are positive, so the weights of all paths are positive by {prf:ref}`prop-quiver-path-weight`. So the sum
is positive if and only if there is at least one path.
:::

For the adjacency matrix of a graph all weights are $1$, and the formula in the proof is {prf:ref}`thm-adjacency-matrix-powers`.

:::{prf:definition} Irreducible matrix
:label: def-irreducible-matrix

A nonnegative matrix $A$ is *irreducible* if for all $i,j\in I$ there is a path of positive length from $i$ to $j$ in $D(A)$.
:::

By {prf:ref}`prop-strong-positive-length` the matrix $A$ is irreducible if and only if $D(A)$ is strongly connected and $A\neq0$.
If $I$ has at least two elements, then the condition $A\neq0$ can be omitted. For a matrix $(a)$ with one entry the definition means that
$a>0$. By other definitions the matrix $(0)$ is also irreducible.

:::{prf:theorem} Irreducible matrices and powers
:label: thm-irreducible-matrix-powers

Let $A$ be a nonnegative matrix and let $I$ be finite. Then $A$ is irreducible if and only if for all $i,j\in I$ there is a number $k>0$
such that $(A^k)_{ij}>0$.
:::

:::{prf:proof}
By {prf:ref}`thm-matrix-powers-paths` there is a path of length $k$ from $i$ to $j$ if and only if $(A^k)_{ij}>0$.
:::

:::{prf:proposition} Irreducible matrices and partitions
:label: prop-irreducible-matrix-partition

Let $A$ be a nonnegative matrix, and suppose that $I$ has at least two elements. Then $A$ is irreducible if and only if there is no set
$K$ with $\emptyset\neq K\subsetneq I$ such that $a_{ij}=0$ for all $i\in K$ and $j\in I\setminus K$.
:::

:::{prf:proof}
Since $I$ has at least two elements, $A$ is irreducible if and only if $D(A)$ is strongly connected
({prf:ref}`prop-strong-positive-length`). By {prf:ref}`prop-reachable-boundary` this holds if and only if for every set $K$
with $\emptyset\neq K\subsetneq I$ there is an arrow of $D(A)$ that leaves $K$. This means that $a_{ij}>0$ for some $i\in K$ and
$j\in I\setminus K$.
:::

If $I$ is finite and there is such a set $K$, then we can order the indices in such a way that the elements of $K$ come last. Then $A$ has
the form

$$
\begin{pmatrix}B&C\\0&D\end{pmatrix}
$$

with square matrices $B$ and $D$.

:::{prf:proposition} Transpose and rows
:label: prop-irreducible-matrix-transpose

Let $A$ be a nonnegative matrix.

1. The matrix $A$ is irreducible if and only if its transpose $A^{\mathrm T}$ is irreducible.
1. If $A$ is irreducible and $I$ has at least two elements, then every row and every column of $A$ contains a positive entry.
:::

:::{prf:proof}
(1) The digraph $D(A^{\mathrm T})$ has an arrow $j\to i$ if and only if $D(A)$ has an arrow $i\to j$. So the paths from $j$ to $i$ in
$D(A^{\mathrm T})$ correspond to the paths from $i$ to $j$ in $D(A)$, and the lengths are the same.

(2) There is a path of positive length from $i$ to $i$ in $D(A)$. Its first arrow $i\to j$ gives $a_{ij}>0$. The statement for the columns
follows from (1).
:::

For an index set with one element, the second part is the definition of an irreducible matrix.

:::{prf:definition} Primitive matrix
:label: def-primitive-matrix

Let $I$ be finite. A nonnegative matrix $A$ is *primitive* if there is a number $k>0$ such that all entries of $A^k$ are positive.
:::

:::{prf:proposition} Primitive matrices are irreducible
:label: prop-primitive-irreducible

Every primitive matrix is irreducible.
:::

:::{prf:proof}
If all entries of $A^k$ are positive, then the condition of {prf:ref}`thm-irreducible-matrix-powers` holds for all $i$ and $j$ with the
same number $k$.
:::

The largest absolute value of an eigenvalue of a nonnegative matrix with finitely many rows is itself an eigenvalue
({prf:ref}`thm-perron-frobenius-nonnegative`).

:::{prf:example} Matrices of directed cycles
:label: ex-irreducible-matrices

1. Let $n\geq2$, and let $A$ be the matrix with rows and columns indexed by $\mathbb Z/n\mathbb Z$ and with $a_{i,i+1}=1$ and all other
   entries $0$. Its digraph is the directed cycle $C_n$ of {prf:ref}`ex-connected-quivers`, so $A$ is irreducible. For every $k$ there
   is exactly one path of length $k$ in $C_n$ that begins at $i$. So every power of $A$ has exactly one positive entry in every row, and
   $A$ is not primitive. For $n=2$ this is the matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$.
1. Let $A$ be an irreducible matrix with finite $I$ and with $a_{mm}>0$ for some $m\in I$. Then $A$ is primitive. To see this, choose
   for every $i$ a path $p_i$ of positive length from $i$ to $m$ and a path $q_i$ from $m$ to $i$, and let $k$ be the largest of the
   numbers $|p_i|+|q_j|$. For all $i$ and $j$ we get a path of length $k$ from $i$ to $j$ if we insert the loop $m\to m$ between $p_i$ and
   $q_j$ as often as necessary. So all entries of $A^k$ are positive.
1. The matrix $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ is not irreducible. In {prf:ref}`prop-irreducible-matrix-partition` one can
   take for $K$ the set that contains only the second index.
:::

% history

Frobenius introduced irreducible matrices in 1912, in a paper on matrices with nonnegative entries. He calls a matrix reducible
(*zerfallend* or *zerlegbar*) if there is a set $K$ of indices as in {prf:ref}`prop-irreducible-matrix-partition`
(Section 2 of {cite}`Frobenius1912`). The word *primitive* is also from this paper, but the definition is different. An irreducible matrix
is primitive there if its largest positive characteristic root is larger than the absolute values of all other characteristic roots, and
Frobenius shows that some power of such a matrix and all later powers are positive (p. 456 of {cite}`Frobenius1912`).

Schneider examines a condition that Markov had used in 1908 for the matrices of his chains, and argues that it may have had the same
meaning as irreducibility (Section 3 of {cite}`Schneider1977`). Doeblin used paths in 1938 without defining a graph, and results on irreducible
matrices were stated in terms of graphs only later, by Rosenblatt in 1957 and by Varga in 1962 (Section 4 of
{cite}`Schneider1977`). Rosenblatt defines the graph of a nonnegative matrix, and proves that a matrix with at least two rows is
indecomposable, in the sense of {prf:ref}`prop-irreducible-matrix-partition`, if and only if every point of its graph is connected
to every point by a directed path (Definition 9 and Theorem of correspondence, p. 159 of {cite}`Rosenblatt1957`).

% formalisation-note

The results of this page are formalised in Mathlib by Matteo Cipollina in the file
`Mathlib/LinearAlgebra/Matrix/Irreducible/Defs.lean`, for matrices over ordered rings. The formula in the proof of
{prf:ref}`thm-matrix-powers-paths` and {prf:ref}`prop-irreducible-matrix-partition` are not contained in this file. The
proposition follows from two results in Tau Ceti, in the files `Communication.lean` and `Connected.lean` of the folder
`TauCeti/LinearAlgebra/Matrix` (by the Tau Ceti contributors).
