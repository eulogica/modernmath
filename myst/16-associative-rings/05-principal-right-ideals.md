(sec-principal-right-ideals)=
# The lattice of principal right ideals

The principal right ideals of a von Neumann regular ring form a
complemented modular lattice, and von Neumann's coordinatisation theorem
says that every complemented modular lattice with a homogeneous basis of at
least four elements arises in this way from a regular ring, which it
determines. This generalises the classical theorem that the lattice of
linear subspaces of a projective space of dimension at least three is the
lattice of right ideals of a matrix ring over a division ring. When the lattice is a continuous
geometry, its regular ring carries a rank function, the ring-theoretic
counterpart of the dimension function of the geometry.

:::{prf:definition} Complemented modular lattice
:label: def-complemented-modular

Let $L$ be a lattice with least element $0$ and greatest element $1$. It is
*modular* if $a\leq c$ implies $(a\vee b)\wedge c=a\vee(b\wedge c)$
for every $b$, and *complemented* if every $a$ has a
*complement* $x$, with $a\vee x=1$ and $a\wedge x=0$; complements are also
called *inverses*.
Elements are *perspective* if they have a common complement. A family $(a_i)_{i\in I}$
is *independent* if $\bigvee_{i\in J}a_i\wedge\bigvee_{i\in K}a_i=0$
for all disjoint $J,K\subseteq I$. A complemented modular lattice has
*order* $n$ if it has $n$ independent, pairwise perspective elements
with join $1$, a *homogeneous basis* of order $n$.
:::

:::{prf:theorem}
:label: thm-principal-right-ideal-lattice

Let $R$ be a ring. Two right ideals $I$ and $J$ satisfy $I\cap J=0$ and
$I+J=R$ if and only if $I=eR$ and $J=(1-e)R$ for an idempotent $e$, which
is then unique. If $R$ is von
Neumann regular, then:

1. the principal right ideals of $R$, ordered by inclusion, form a
     complemented modular lattice $L(R_R)$, in which the meet is the
     intersection, the join is the sum, $0$ is the zero ideal, and $1$ is $R$;
1. $I\mapsto\{y\in R:yI=0\}$ is an anti-isomorphism of $L(R_R)$ onto the
     lattice of principal left ideals;
1. the principal right ideals that are two-sided ideals are the ideals
     $eR$ with $e$ a central idempotent; they are the elements of $L(R_R)$
     with a unique complement, and they form a Boolean algebra.
:::

:::{prf:proof}
If $I\cap J=0$ and $I+J=R$, write $1=x+y$ with $x\in I$ and $y\in J$. For
$z\in I$ we have $yz=z-xz\in I\cap J=0$, so $z=xz$; hence $I=xR$, $x^2=x$,
and similarly $J=yR=(1-x)R$. The converse is clear. In a regular ring the sum and the
intersection of two principal right ideals are principal, every principal right ideal
$eR$ has the complement $(1-e)R$, and modularity holds for submodules of
any module: if $I\subseteq K$ and $x=y+z\in(I+J)\cap K$ with $y\in I$ and
$z\in J$, then $z=x-y\in J\cap K$, so $x\in I+(J\cap K)$.
:::

:::{prf:theorem} Von Neumann's coordinatisation theorem
:label: thm-coordinatisation

1. Let $R$ be von Neumann regular and $n\geq1$. Then $L(R_R)$ has order
     $n$ if and only if $R$ is isomorphic to a matrix ring $M_n(S)$ over a von
     Neumann regular ring $S$.
1. Every complemented modular lattice of order $n\geq4$ is isomorphic to
     $L(R_R)$ for a von Neumann regular ring $R$, unique up to isomorphism.
:::

:::{prf:remark}
:label: rem-coordinatisation

The ring in (2) is constructed as a matrix ring $M_n(S)$, where $S$
is a ring of "$L$-numbers" defined from a homogeneous basis together with
elements that realise the perspectivities between its members (a
"normalised frame").
The coordinatisation
needs neither the completeness of the lattice nor the continuity of its
operations nor irreducibility. The theorem shows the close connection between regular
rings and direct sum decompositions.
:::

:::{prf:definition} Rank functions
:label: def-rank-function

A *pseudo-rank function* on a von Neumann regular ring $R$ is a
function $N\colon R\to[0,1]$ with $N(1)=1$, with $N(xy)\leq N(x)$ and
$N(xy)\leq N(y)$ for all $x,y$, and with $N(e+f)=N(e)+N(f)$ for orthogonal
idempotents $e,f$; it is a *rank function* if moreover $N(x)>0$ for
every $x\neq0$. Regular rings
with a rank function are called *rank rings*, and those complete in the metric
$(x,y)\mapsto N(x-y)$ *continuous rings*. The regular ring of a
continuous geometry, or of a finite-dimensional projective geometry, has a
rank function.
:::

:::{prf:example}
:label: ex-rank-functions

For a field $K$, the matrix algebra $M_n(K)$ has a unique rank function
$N_n$, and $N((x_n)_n)=\sum_{n\geq1}2^{-n}N_n(x_n)$ is a rank function on
the product $\prod_{n\geq1}M_n(K)$.
:::

% history

That a projective space of dimension at least three has homogeneous coordinates in a division
ring is a theorem of Hilbert and of Veblen and Young, whose *Projective geometry* of 1910
constructs the coordinates {cite:p}`VeblenYoung1910`. In the 1930s Menger and Birkhoff described
projective geometries by axioms on the lattice of their linear subspaces. In the fall of 1935
von Neumann dropped the chain condition from these axioms and arrived at the continuous
geometries, whose dimension function can take all values between $0$ and $1$
{cite:p}`VonNeumann1936Geometry`. The model was the lattice of projections in the rings of
operators that von Neumann had studied with Murray (pp. v–vi of {cite}`VonNeumann1960`).

As a continuous geometry has no points, coordinates had to be attached to all its elements at
once. For this von Neumann restated the classical theorem in terms of the right ideals of a
matrix ring over a division ring, and replaced the division ring by a regular ring and the right
ideals by the principal ones (pp. vi–vii of {cite}`VonNeumann1960`). Von Neumann summarised the
results on regular rings, among them {prf:ref}`thm-principal-right-ideal-lattice`, in a note of
1936 {cite:p}`VonNeumann1936`, and the coordinatisation theorem in one of 1937
{cite:p}`VonNeumann1937`. The rank functions, with the rank rings and the continuous rings,
followed in the same year {cite:p}`VonNeumann1937Rings`. The proofs were given in lectures at
Princeton in 1936–37, which were published in 1960 with a foreword by Halperin
{cite:p}`VonNeumann1960`. The properties of regular rings and the proof of the coordinatisation
theorem are the main content of their Part II, and it is Halperin who remarks that completeness,
continuity, and irreducibility are not used.

Pseudo-rank functions were introduced by Goodearl (Chapter 16 of {cite}`Goodearl1979`), whose
book on regular rings has the definition given here, as Ara states (Section 4 of
{cite}`Ara2009`); von Neumann's definition of rank
rings lists conditions of this kind. Goodearl's later survey starts from the coordinatisation
theorem to explain the part that direct sum decompositions play in the theory (Section 1 of
{cite}`Goodearl1995`). The text follows Part II of von Neumann's lectures
{cite:p}`VonNeumann1960`, and Ara's survey {cite:p}`Ara2009` for the rank functions.
