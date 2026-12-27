(sec-l-rings)=
# Lattice-ordered rings and f-rings

A lattice-ordered ring is a partially ordered ring whose additive group is
lattice-ordered. Little can be said about them in general, but the function
rings, or f-rings, the subrings and sublattices of products of ordered rings,
have a structure theory resembling that of commutative rings: they are
defined by identities, their squares are positive, and in the Archimedean case
they are commutative and associative. The complex numbers admit no lattice
order at all as an algebra over the reals.

:::{prf:definition} Lattice-ordered ring
:label: def-l-ring

A *lattice-ordered ring*, or *$\ell$-ring*, is a partially ordered
ring whose additive group is lattice-ordered. An *$L$-ideal* is a ring ideal $I$ that is a convex
sublattice, or equivalently such that $a\in I$ and $|x|\leq|a|$ imply $x\in
I$; the quotient by an $L$-ideal is again a lattice-ordered ring.
:::

:::{prf:proposition}
:label: prop-l-ring-basic

In a lattice-ordered ring the results on lattice-ordered groups of
[](#sec-l-groups) hold for the additive group, and
$-|a||b|\leq ab\leq|a||b|$ for all $a,b$.
:::

:::{prf:example}
:label: ex-complex-no-lattice

The field $\mathbb{C}$, as an algebra over $\mathbb{R}$, admits no lattice
order. Its positive cone $P$ would generate $\mathbb{C}$ as a group, so it
would contain two complex numbers not collinear with $0$, and with them a
sector with angle $\alpha>0$. Since $P^2\subseteq P$, the products of the
elements of this sector, which fill a sector with angle $2\alpha$, would lie
in $P$ too, and so on, until $P$ contained a sector with angle at least $\pi$,
and with it some $z\neq0$ together with $-z$.
:::

:::{prf:definition} f-ring
:label: def-f-ring

An *f-ring*, or *function ring*, is a lattice-ordered ring that is
a subring and a sublattice of a product of ordered rings, with the
coordinatewise order; f- rings are also called F-rings.
:::

:::{prf:proposition}
:label: prop-f-ring-properties

In an f-ring, $|ab|=|a||b|$ and $a^2\geq0$ for all $a,b$, and $a\wedge b=0$
implies $ab=0$. Hence an f-ring without zero divisors is totally ordered.
:::

:::{prf:theorem}
:label: thm-f-ring-characterisation

For a lattice-ordered ring $R$ the following are equivalent:

1. $R$ is an f-ring;
1. $a\wedge b=0$ and $c\geq0$ imply $ca\wedge b=0$ and $ac\wedge b=0$;
1. for every subset $X$ of $R$, the set of elements orthogonal to all
   elements of $X$ is an $L$-ideal.

In particular, the f-rings form a class defined by identities.
:::

:::{prf:theorem}
:label: thm-archimedean-f-ring

An f-ring whose additive group is Archimedean is associative and commutative.
:::

:::{prf:theorem}
:label: thm-prime-l-ideals

For an $L$-ideal $P$ of an associative f-ring $R$ the following are
equivalent:

1. $ab\in P$ implies $a\in P$ or $b\in P$;
1. $AB\subseteq P$ for ideals $A,B$ implies $A\subseteq P$ or
   $B\subseteq P$;
1. the analogous condition holds for products of $L$-ideals;
1. $R/P$ is an ordered ring without zero divisors.

Moreover, an $L$-ideal disjoint
from a multiplicative subsemigroup $M$ lies in a prime $L$-ideal disjoint from
$M$.
:::

:::{prf:theorem}
:label: thm-reduced-f-ring

An associative f-ring is isomorphic, as a lattice-ordered ring, to a
subdirect product of ordered rings without zero divisors if and only if it
has no non-zero nilpotent elements.
:::

:::{prf:proof}
If $x\neq0$ is not nilpotent, the powers of $x$ form a multiplicative
semigroup not containing $0$, so there is a prime $L$-ideal $P_x$ containing
no power of $x$ by {prf:ref}`thm-prime-l-ideals`. The intersection of the
$P_x$ is $\{0\}$, and each $R/P_x$ is an ordered ring without zero divisors.
:::

% history

The theory of lattice-ordered rings was begun by Birkhoff and Pierce in a paper of 1956
{cite:p}`BirkhoffPierce1956`. They listed the lattice-ordered algebras of dimension two over the
real numbers, and found that the complex numbers are not among them, as in
{prf:ref}`ex-complex-no-lattice`. They also singled out the f-rings. Their definition is
condition (2) of {prf:ref}`thm-f-ring-characterisation`, and they proved that it holds exactly
in the rings that are embedded in products of ordered rings as subrings and sublattices, which
is the definition used here (Chapter IX, Sections 1 and 2 of {cite}`Fuchs1963`). That the
f-rings are defined by identities, and that the Archimedean ones are associative and commutative
({prf:ref}`thm-archimedean-f-ring`), is attributed by Fuchs to the same paper.

In the same year Pierce studied the radicals of these rings {cite:p}`Pierce1956`;
{prf:ref}`thm-reduced-f-ring` is attributed to Pierce. D. G. Johnson developed a structure
theory of f-rings in 1960, along the lines of the structure theory of rings
{cite:p}`Johnson1960`. From it come the prime $L$-ideals of {prf:ref}`thm-prime-l-ideals`
(Chapter IX, Theorem 4 and Proposition 5 of {cite}`Fuchs1963`).

The text follows Chapter IX of Fuchs's book {cite:p}`Fuchs1963`, where the f-rings are called
F-rings and rings need not be associative. In {prf:ref}`ex-complex-no-lattice` Fuchs stops at
the sector with angle $2\alpha$; the text continues the doubling until the sector contains an
element and its negative.
