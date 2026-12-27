(sec-ordered-fields)=
# Ordered fields

An ordering of a field is determined by its positive cone, and every cone, a set closed under
sums and products and containing all squares, lies in the positive cone of an ordering unless it
contains $-1$. This gives the Artin–Schreier theorem: a field can be ordered if and only if
$-1$ is not a sum of squares, and the sums of squares are exactly the elements positive in every
ordering.

:::{prf:definition} Ordered field
:label: def-ordered-field

An *ordering* of a field $F$ is a total order $<$ such that $x<y$
implies $x+z<y+z$, and $0<x$, $0<y$ imply $0<xy$; an *ordered field* is
a field with an ordering. Its
*positive cone* is $\{x : x\geq0\}$. An ordered field is an ordered
ring in the sense of {prf:ref}`def-po-ring`.
:::

:::{prf:example} Orderings of $\mathbb{R}(X)$
:label: ex-orderings-rx

There is exactly one ordering of $\mathbb{R}(X)$ in which $X$ is positive and
smaller than every positive real number: a polynomial
$a_nX^n+\dots+a_kX^k$ with $a_k\neq0$ is positive if and only if $a_k>0$. This
ordering is not Archimedean. Every ordering of $\mathbb{R}(X)$ is determined
by the cut that $X$ makes in $\mathbb{R}$, and the orderings correspond to the
cuts $a_-$, $a_+$ ($a\in\mathbb{R}$), $-\infty$, and $+\infty$; for the
ordering $a_-$, the sign of $f$ is its sign on a small interval
$]a-\varepsilon,a[$.
:::

:::{figure} ../../figures/orderings-rx.svg
:name: fig-orderings-rx
:figclass: enc-figure
:alt: The orderings of the field of real rational functions as positions of X on the real line: just left of a real number a, just right of it, or beyond all real numbers on the left or on the right
:width: 100%

The orderings of $\mathbb{R}(X)$ of {prf:ref}`ex-orderings-rx`, as the places where $X$ can sit in the real line: just left or just right of a real number $a$ (the cuts $a_-$ and $a_+$), or beyond all real numbers on either side ($-\infty$ and $+\infty$).
:::

:::{prf:definition} Cone
:label: def-cone

A *cone* of a field $F$ is a subset $P$ with $P+P\subseteq P$,
$PP\subseteq P$, and $x^2\in P$ for every $x\in F$; it is *proper* if
$-1\notin P$. The set $\sum F^2$
of sums of squares is a cone, contained in every cone.
:::

:::{prf:proposition}
:label: prop-cone-ordering

The positive cone $P$ of an ordered field is a proper cone with $P\cup-P=F$.
Conversely, if $P$ is a proper cone of $F$ with $P\cup-P=F$, then $x<y$ if and
only if $y-x\in P\setminus\{0\}$ is an ordering of $F$ with positive cone $P$.
:::

:::{prf:lemma}
:label: lem-cone-extension

Let $P$ be a proper cone of $F$. If $-a\notin P$, then $P[a]=\{x+ay : x,y\in
P\}$ is a proper cone. Every proper cone is contained in the positive cone of
an ordering of $F$.
:::

:::{prf:proof}
If $-1=x+ay$ with $x,y\in P$, then either $y=0$ and $-1\in P$, or
$-a=(1/y)^2y(1+x)\in P$. By Zorn's lemma a proper cone lies in a maximal
proper cone $Q$; if $a\notin Q$, then $Q[-a]$ is proper, so $Q[-a]=Q$ and
$-a\in Q$, whence $Q\cup-Q=F$.
:::

:::{prf:theorem} Artin–Schreier theorem
:label: thm-artin-schreier

For a field $F$ the following are equivalent:

1. $F$ can be ordered;
1. $F$ has a proper cone;
1. $-1$ is not a sum of squares in $F$;
1. $\sum_{i=1}^nx_i^2=0$ implies $x_1=\dots=x_n=0$.

Such a field is called *real*; it has characteristic $0$. More generally, a
division ring is called *formally real* if $-1$ is not a sum of products of a
certain form built from squares, which for fields means that $-1$ is not a sum
of squares; a division ring can be ordered if and only if it
is formally real.
:::

:::{prf:proof}
The implications (1)$\Rightarrow$(2)$\Rightarrow$(3)$\Leftrightarrow$(4)
are direct. If (3) holds, then $\sum F^2$ is a proper cone, and
{prf:ref}`lem-cone-extension` gives an ordering.
:::

:::{prf:proposition}
:label: prop-cone-intersection

If $F$ contains $\mathbb{Q}$, every cone $P$ of $F$ is the intersection of the
positive cones of the orderings of $F$ that contain it (the intersection
being $F$ if there are none).
In particular, $\sum F^2$ is the intersection of the positive cones of all
orderings of $F$.
:::

:::{prf:proof}
If $a\notin P$, then $P$ is proper, since otherwise
$a=\frac14\bigl((1+a)^2-(1-a)^2\bigr)\in P$; so $P[-a]$ is a proper cone by
{prf:ref}`lem-cone-extension`, contained in the positive cone of an ordering
that contains $P$ but not $a$.
:::

:::{prf:proposition}
:label: prop-archimedean-fields

Every Archimedean ordered field is order-isomorphic to a unique subfield of
$\mathbb{R}$, by {prf:ref}`thm-archimedean-ring`; the order-isomorphism is
unique.
:::

:::{prf:theorem} Power series fields
:label: thm-power-series-fields

If $G$ is an ordered group and $F$ an ordered division ring, the division ring
$F[[G]]$ of {prf:ref}`thm-malcev-neumann` is ordered by declaring a series
positive if its coefficient at the least element of its support is positive. Hence every ordered group
embeds in the multiplicative group of an ordered division ring.
:::

% history

Systems of numbers with an order, commutative or not and Archimedean or not, appear in Hilbert's
*Grundlagen der Geometrie* of 1899 {cite:p}`Hilbert1899`. Hahn's paper of 1907 on systems of
magnitudes that do not satisfy the axiom of Archimedes contains fields of formal power series
{cite:p}`Hahn1907`. The algebraic theory of ordered fields is due to Artin and Schreier
{cite:p}`ArtinSchreier1927`. In their paper of 1927 a field is called real if $-1$ is not a sum
of squares in it, and the orderings of such a field are found by means of its real closures, the
subject of [](#sec-real-closed). Artin showed in the same year that the sums of squares are the
elements that no ordering makes negative, which is the last statement of
{prf:ref}`prop-cone-intersection`, and used this in the solution of Hilbert's 17th problem
{cite:p}`Artin1927`.

The theorem that a division ring can be ordered if and only if it is formally real is attributed
by Fuchs to Artin and Schreier, to Pickert {cite:p}`Pickert1951`, and to Szele
{cite:p}`Szele1952` (Chapter VII, Corollary 11 of {cite}`Fuchs1963`). B. H. Neumann studied
ordered division rings in 1949 {cite:p}`Neumann1949b`. To Neumann and to Hahn Fuchs credits the
first statement of {prf:ref}`thm-power-series-fields`, and to Hilbert the embedding of ordered
groups into ordered division rings (Chapter VIII, Section 5 of {cite}`Fuchs1963`).

The text follows the book of Bochnak, Coste, and Roy {cite:p}`BochnakCosteRoy1998`, which
presents the theory of Artin and Schreier through cones, and for Archimedean fields and power
series the book of Fuchs {cite:p}`Fuchs1963`, who uses the word field for a division ring.
