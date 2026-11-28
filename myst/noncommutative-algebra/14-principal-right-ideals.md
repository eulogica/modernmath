(sec-principal-right-ideals)=
# The lattice of principal right ideals

The principal right ideals of a von Neumann regular ring form a
complemented modular lattice, and von Neumann's coordinatisation theorem
says that every complemented modular lattice with a homogeneous basis of at
least four elements arises in this way from a regular ring, which it
determines. This generalises the classical theorem that the lattice of
linear subspaces of a projective space of dimension at least three is the
lattice of right ideals of a matrix ring over a division ring
(pp. vi–vii of {cite}`VonNeumann1960`). When the lattice is a continuous
geometry, its regular ring carries a rank function, the ring-theoretic
counterpart of the dimension function of the geometry.

:::{prf:definition} Complemented modular lattice
:label: def-complemented-modular

Let $L$ be a lattice with least element $0$ and greatest element $1$. It is
*modular* if $a\leq c$ implies $(a\vee b)\wedge c=a\vee(b\wedge c)$
for every $b$, and *complemented* if every $a$ has a
*complement* $x$, with $a\vee x=1$ and $a\wedge x=0$; von Neumann
calls complements *inverses* (Part I, Axioms IV and V of {cite}`VonNeumann1960`).
Elements are *perspective* if they have a common complement
(Part I, Definition 3.1 of {cite}`VonNeumann1960`). A family $(a_i)_{i\in I}$
is *independent* if $\bigvee_{i\in J}a_i\wedge\bigvee_{i\in K}a_i=0$
for all disjoint $J,K\subseteq I$ (Part I,
Definition 2.1 of {cite}`VonNeumann1960`). A complemented modular lattice has
*order* $n$ if it has $n$ independent, pairwise perspective elements
with join $1$, a *homogeneous basis* of order $n$ (Part II,
Definitions 3.1 and 3.2 of {cite}`VonNeumann1960`).
:::

:::{prf:theorem}
:label: thm-principal-right-ideal-lattice

Let $R$ be a ring. Two right ideals $I$ and $J$ satisfy $I\cap J=0$ and
$I+J=R$ if and only if $I=eR$ and $J=(1-e)R$ for an idempotent $e$, which
is then unique (Part II, Theorem 2.1 of {cite}`VonNeumann1960`). If $R$ is von
Neumann regular, then:

1. the principal right ideals of $R$, ordered by inclusion, form a
     complemented modular lattice $L(R_R)$, in which the meet is the
     intersection, the join is the sum, $0$ is the zero ideal and $1$ is $R$
     (Part II, Theorem 2.4 of {cite}`VonNeumann1960`);
1. $I\mapsto\{y\in R:yI=0\}$ is an anti-isomorphism of $L(R_R)$ onto the
     lattice of principal left ideals (Part II, Lemma 2.2 and its
     Corollary 2 of {cite}`VonNeumann1960`);
1. the principal right ideals that are two-sided ideals are the ideals
     $eR$ with $e$ a central idempotent; they are the elements of $L(R_R)$
     with a unique complement, and they form a Boolean algebra
     (Part II, Lemma 2.6 and Theorems 2.8 and 2.10 of {cite}`VonNeumann1960`).
:::

:::{prf:proof}
If $I\cap J=0$ and $I+J=R$, write $1=x+y$ with $x\in I$ and $y\in J$. For
$z\in I$ we have $yz=z-xz\in I\cap J=0$, so $z=xz$; hence $I=xR$, $x^2=x$,
and similarly $J=yR=(1-x)R$. The converse is clear (Part II,
Theorem 2.1 of {cite}`VonNeumann1960`). In a regular ring the sum and the
intersection of two principal right ideals are principal (Part II,
Theorem 2.3 and Lemma 2.4 of {cite}`VonNeumann1960`), every principal right ideal
$eR$ has the complement $(1-e)R$, and modularity holds for submodules of
any module: if $I\subseteq K$ and $x=y+z\in(I+J)\cap K$ with $y\in I$ and
$z\in J$, then $z=x-y\in J\cap K$, so $x\in I+(J\cap K)$ (Part II,
proof of Theorem 2.4 of {cite}`VonNeumann1960`).
:::

:::{prf:theorem} Von Neumann's coordinatisation theorem
:label: thm-coordinatisation

1. Let $R$ be von Neumann regular and $n\geq1$. Then $L(R_R)$ has order
     $n$ if and only if $R$ is isomorphic to a matrix ring $M_n(S)$ over a von
     Neumann regular ring $S$ (Part II, Theorem 3.3 of {cite}`VonNeumann1960`).
1. Every complemented modular lattice of order $n\geq4$ is isomorphic to
     $L(R_R)$ for a von Neumann regular ring $R$, unique up to isomorphism
     (Part II, Theorem 14.1 of {cite}`VonNeumann1960`).
:::

:::{prf:remark}
:label: rem-coordinatisation

Von Neumann constructs the ring in (2) as a matrix ring $M_n(S)$, where $S$
is a ring of ``$L$-numbers'' defined from a homogeneous basis together with
elements that realise the perspectivities between its members (a
``normalised frame''); the properties of regular rings and this proof are
the main content of Part II of his notes (Part II,
Theorem 14.1 of {cite}`VonNeumann1960`; pp. vii and 287 of {cite}`VonNeumann1960`).
Halperin notes that the coordinatisation
needs neither the completeness of the lattice nor the continuity of its
operations nor irreducibility (p. vii of {cite}`VonNeumann1960`). Goodearl
recalls the theorem as the source of the close connection between regular
rings and direct sum decompositions (Section 1 of {cite}`Goodearl1995`).
:::

:::{prf:definition} Rank functions
:label: def-rank-function

A *pseudo-rank function* on a von Neumann regular ring $R$ is a
function $N\colon R\to[0,1]$ with $N(1)=1$, with $N(xy)\leq N(x)$ and
$N(xy)\leq N(y)$ for all $x,y$, and with $N(e+f)=N(e)+N(f)$ for orthogonal
idempotents $e,f$; it is a *rank function* if moreover $N(x)>0$ for
every $x\neq0$ (Section 4 of {cite}`Ara2009`), following Goodearl's book on
regular rings. According to Halperin, von Neumann called regular rings
with a rank function *rank rings*, and those complete in the metric
$(x,y)\mapsto N(x-y)$ *continuous rings* (p. vii of {cite}`VonNeumann1960`);
von Neumann's own definition of rank rings lists conditions of this kind
(Part II, Definition 18.1 of {cite}`VonNeumann1960`). The regular ring of a
continuous geometry, or of a finite-dimensional projective geometry, has a
rank function (Part II, p. 231 of {cite}`VonNeumann1960`).
:::

:::{prf:example}
:label: ex-rank-functions

For a field $K$, the matrix algebra $M_n(K)$ has a unique rank function
$N_n$, and $N((x_n)_n)=\sum_{n\geq1}2^{-n}N_n(x_n)$ is a rank function on
the product $\prod_{n\geq1}M_n(K)$ (Section 4 of {cite}`Ara2009`).
:::
