(sec-groups-of-units)=
# Groups of units and matrix groups

The invertible elements of a monoid with a continuous multiplication, for
instance of a topological ring, form a topological group for the topology in
which two units are close when both the units and their inverses are close. This
topology can be finer than the induced one, and the group of ideles, the units
of the ring of adeles, is the classical example; the two agree when inversion is
continuous for the induced topology, as in topological division rings and in Gelfand
rings, whose group of units is moreover open. Applied to matrix rings, the
construction gives the topological groups $\mathrm{GL}_n(R)$, and with them
$\mathrm{SL}_n(R)$, for every commutative topological ring $R$.
Throughout, rings have an identity, which homomorphisms of rings preserve.

:::{prf:definition} Topological monoids and the unit topology
:label: def-unit-topology

A *topological monoid* is a monoid $M$ with a topology for which the
multiplication $M\times M\to M$ is continuous. Topological groups are
topological monoids, and so is the multiplicative monoid of every topological
ring. Let $M^\times$ be the group of invertible elements, or *units*, of
$M$. The *unit topology* on $M^\times$ is the topology induced by the
injective map
$$
j\colon M^\times\to M\times M,\qquad j(u)=(u,u^{-1}),
$$
where $M\times M$ has the product topology. Groups of units carry this topology,
unless another one is mentioned.
:::

:::{prf:proposition} Continuous maps into groups of units
:label: prop-unit-topology-maps

Let $M$ and $N$ be topological monoids.

1. A map $f$ of a topological space $X$ into $M^\times$ is continuous if and
   only if the maps $x\mapsto f(x)$ and $x\mapsto f(x)^{-1}$ of $X$ into $M$ are
   continuous.
1. The unit topology is the coarsest topology on $M^\times$ for which the
   maps $u\mapsto u$ and $u\mapsto u^{-1}$ of $M^\times$ into $M$ are continuous.
1. If $h\colon M\to N$ is a continuous homomorphism of monoids, the
   homomorphism $h^\times\colon M^\times\to N^\times$ that it induces is
   continuous; and if $h$ is a homeomorphism of $M$ onto a subspace of $N$, then
   $h^\times$ is a homeomorphism of $M^\times$ onto a subspace of $N^\times$.
:::

:::{prf:proof}
By the definition of the induced topology, $f$ is continuous if and only if
$j\circ f$ is, that is, if and only if its two components are; this is (i). The
topology induced by $j$ is the coarsest one for which $j$, that is, both
components of $j$, are continuous; this is (ii). The maps $u\mapsto h(u)$ and
$u\mapsto h(u)^{-1}=h(u^{-1})$ of $M^\times$ into $N$ are continuous, so
$h^\times$ is continuous by (i). Let $h$ be a homeomorphism onto a subspace.
Then so is $h\times h\colon M\times M\to N\times N$, so the unit topology of
$M^\times$ is induced by $(h\times h)\circ j_M=j_N\circ h^\times$, hence by
$h^\times$ from the unit topology of $N^\times$. Since $h^\times$ is injective,
it is a homeomorphism onto its image.
:::

:::{prf:proposition} Groups of units are topological groups
:label: prop-units-topological-group

Let $M$ be a topological monoid. With the unit topology, $M^\times$ is a
topological group, and the inclusion of $M^\times$ in $M$ is continuous. If $M$ is Hausdorff (respectively, discrete),
then so is $M^\times$.
:::

:::{prf:proof}
The maps $u\mapsto u$ and $u\mapsto u^{-1}$ of $M^\times$ into $M$ are
continuous, by {prf:ref}`prop-unit-topology-maps`(ii). So the maps
$(u,v)\mapsto uv$ and $(u,v)\mapsto(uv)^{-1}=v^{-1}u^{-1}$ of
$M^\times\times M^\times$ into $M$ are continuous, and
{prf:ref}`prop-unit-topology-maps`(i) shows that the multiplication and
the inversion of $M^\times$ are continuous. Products and subspaces of Hausdorff
spaces are Hausdorff, and finite products and subspaces of discrete spaces are
discrete.
:::

:::{prf:proposition} The induced topology
:label: prop-unit-topology-induced

Let $M$ be a topological monoid. If the map $u\mapsto u^{-1}$ of $M^\times$ into
$M$ is continuous for the topology that $M$ induces on $M^\times$, then the unit
topology is the induced topology. In particular, if $M$ is a topological group,
the unit topology of $M^\times=M$ is the topology of $M$, and if $K$ is a
topological division ring, the unit topology of $K^\times=K^*$ is the topology
induced by $K$.
:::

:::{prf:proof}
The unit topology is finer than the induced topology, since the inclusion of
$M^\times$ in $M$ is continuous for it. By
{prf:ref}`prop-unit-topology-maps`(ii) it is coarser than every topology
for which $u\mapsto u$ and $u\mapsto u^{-1}$ are continuous maps into $M$, and
by hypothesis the induced topology is one. Inversion is continuous in a
topological group, and on $K^*$ for the topology induced by $K$
({prf:ref}`def-topological-division-ring`).
:::

Conversely, when the unit topology is the induced topology, inversion is
continuous for the induced topology, by
{prf:ref}`prop-units-topological-group`. This can fail.

:::{prf:example} Finite adeles
:label: ex-finite-adeles-units

Let $\mathbb{A}$ be the ring of the families $(x_p)_p$, indexed by the primes,
with $x_p\in\mathbb{Q}_p$ for every $p$ and $x_p\in\mathbb{J}_p$ for all but
finitely many $p$, where $\mathbb{J}_p$ is the ring of $p$-adic integers. It is a
topological ring for the topology in which the subring
$O=\prod_p\mathbb{J}_p$ is open and carries the product topology. For a prime $q$ let $a(q)\in\mathbb{A}$
have the component $q$ at the prime $q$ and $1$ at all the others. Then
$a(q)\in\mathbb{A}^\times$, and $a(q)$ converges to $1$ in $\mathbb{A}$ as
$q\to\infty$, but not in $\mathbb{A}^\times$ with the unit topology. So inversion is not continuous on
$\mathbb{A}^\times$ for the topology induced by $\mathbb{A}$. The elements of
$\mathbb{A}$ are the *finite adeles* of $\mathbb{Q}$, and $\mathbb{A}^\times$,
with the unit topology, is the group of its *finite ideles*; the adeles of $\mathbb{Q}$ have one more factor, $\mathbb{R}$.
:::

:::{prf:proof}
The element $a(q)-1$ lies in $O$, and its component at a given prime $p$ is $0$
for every $q\neq p$, so $a(q)-1\to0$ in $O$. The component of $a(q)^{-1}-1$ at
$q$ is $q^{-1}-1$, which is not in $\mathbb{J}_q$, so $a(q)^{-1}$ does not lie in
the neighbourhood $1+O$ of $1$, and $a(q)^{-1}$ does not converge to $1$ in
$\mathbb{A}$. Since $u\mapsto u^{-1}$ is a continuous map of $\mathbb{A}^\times$, with
the unit topology, into $\mathbb{A}$
({prf:ref}`prop-unit-topology-maps`(ii)), $a(q)$ does not converge to $1$ in
$\mathbb{A}^\times$.
:::

In the next two propositions a space is *compact* if each of its open covers
has a finite subcover, whether it is Hausdorff or not.

:::{prf:proposition} Closed embedding and compactness
:label: prop-units-closed-embedding

Let $M$ be a topological monoid whose points are closed.

1. The map $j$ is a homeomorphism of $M^\times$ onto the closed subset
   $\{(x,y):xy=1=yx\}$ of $M\times M$.
1. If $h$ is a homomorphism of $M$ into a topological monoid $N$ that is a
   homeomorphism of $M$ onto a closed subset of $N$, then $h^\times$ is a
   homeomorphism of $M^\times$ onto a closed subgroup of $N^\times$.
1. If $M$ is compact, then so is $M^\times$; if every point of $M$ has a
   compact neighbourhood, then so does every point of $M^\times$.
:::

:::{prf:proof}
(i) By definition $j$ is a homeomorphism onto its image, which is the set of the
pairs $(x,y)$ with $xy=1=yx$. This set is closed, as the inverse image of the
closed set $\{(1,1)\}$ under the continuous map $(x,y)\mapsto(xy,yx)$.
(ii) By {prf:ref}`prop-unit-topology-maps`(iii), $h^\times$ is a
homeomorphism onto its image. The map $h\times h$ is a homeomorphism of
$M\times M$ onto a closed subset of $N\times N$, so by (i) the image of
$(h\times h)\circ j_M=j_N\circ h^\times$ is closed in $N\times N$; the image of
$h^\times$ is its inverse image under the injective continuous map $j_N$.
(iii) By (i), $M^\times$ is homeomorphic to a closed subset of $M\times M$. If
$M$ is compact, so are $M\times M$ and its closed subsets. If $x$ and $y$ have
compact neighbourhoods $K$ and $L$, then $K\times L$ is a compact neighbourhood
of $(x,y)$, and its intersection with a closed subset is compact.
:::

:::{prf:proposition} Products and submonoids
:label: prop-units-products

The unit topology is compatible with products and with submonoids, as follows.

1. Let $(M_i)_{i\in I}$ be a family of topological monoids. The canonical
   isomorphism of $\bigl(\prod_iM_i\bigr)^\times$ onto $\prod_iM_i^\times$ is a
   topological isomorphism.
1. Let $S$ be a submonoid of a topological monoid $M$. The unit topology of
   $S^\times=\{u\in M^\times:u\in S\text{ and }u^{-1}\in S\}$ is the topology
   induced by $M^\times$. If $S$ is open in $M$, then $S^\times$ is an open
   subgroup of $M^\times$; if the points of $M$ are closed and $S$ is compact, then
   $S^\times$ is compact.
:::

:::{prf:proof}
(i) By {prf:ref}`prop-unit-topology-maps`(i), a map $x\mapsto(u_i(x))_i$
into either of the two groups is continuous if and only if, for every $i$, the
maps $x\mapsto u_i(x)$ and $x\mapsto u_i(x)^{-1}$ into $M_i$ are. Applying this
to the isomorphism and to its inverse gives the claim.
(ii) The first assertion is {prf:ref}`prop-unit-topology-maps`(iii) for
the inclusion of $S$ in $M$. If $S$ is open, $S^\times$ is the intersection of
the inverse images of $S$ under the continuous maps $u\mapsto u$ and
$u\mapsto u^{-1}$ of $M^\times$ into $M$. If the points of $M$ are closed, so are
those of $S$, and {prf:ref}`prop-units-closed-embedding`(iii) applies to
$S$.
:::

(sec-open-units)=
## Open groups of units

:::{prf:definition} Gelfand rings
:label: def-gelfand-ring

A topological ring $A$ is a *Gelfand ring* if $A^\times$ is open in $A$ and
the topology that $A$ induces on $A^\times$ is compatible with its group
structure. Since the
multiplication of $A^\times$ is always continuous for the induced topology, the
second condition says that $u\mapsto u^{-1}$ is continuous for it, or that the
induced topology is the unit topology
({prf:ref}`prop-unit-topology-induced`).
:::

:::{prf:proposition} Interior points of the group of units
:label: prop-open-units-criterion

Let $A$ be a topological ring. If $A^\times$ contains a non-empty open subset of
$A$, for instance a neighbourhood of $1$, then $A^\times$ is open in $A$.
:::

:::{prf:proof}
Let $U\subseteq A^\times$ be open in $A$ and $u\in U$. For $v\in A^\times$ the
left multiplication by $vu^{-1}$ is a homeomorphism of $A$, with inverse the
left multiplication by $uv^{-1}$; so $vu^{-1}U$ is an open subset of $A$, and
$v\in vu^{-1}U\subseteq A^\times$.
:::

:::{prf:proposition} Examples of Gelfand rings
:label: prop-gelfand-ring-examples

The following topological rings $A$ are Gelfand rings.

1. Hausdorff topological division rings, and discrete rings.
1. Rings whose topology is given by a complete norm, that is, by a complete
   metric $(x,y)\mapsto N(x-y)$, where the function $N$ with values in $[0,\infty)$
   vanishes only at $0$ and satisfies $N(-x)=N(x)$, $N(x+y)\leq N(x)+N(y)$, and
   $N(xy)\leq N(x)N(y)$.
1. Locally compact Hausdorff rings in which $A^\times$ is open.
1. Products of finitely many Gelfand rings.
:::

:::{prf:proof}
In a Hausdorff topological division ring $K$ the set $\{0\}$ is closed, so
$K^\times=K\setminus\{0\}$ is open, and inversion is continuous by definition.
For discrete rings there is nothing to prove. Let $A=\prod_iA_i$ be a finite
product of Gelfand rings. Then $A^\times=\prod_iA_i^\times$ is open in $A$, and
the topology that $A$ induces on it is the product of those of the groups
$A_i^\times$, so inversion is continuous. Statements (ii) and (iii) are given here without
proof.
:::

:::{prf:proposition} Adic topologies
:label: prop-adic-open-units

Let $A$ be a commutative ring and $I$ an ideal of $A$ contained in the Jacobson
radical of $A$. With the $I$-adic topology, $A$ is a Gelfand ring.
:::

:::{prf:proof}
If $x\in I$, then $1+x$ lies in no maximal ideal, since $x$ lies in all of them,
so $1+x$ is a unit. Hence $1+I\subseteq A^\times$, and $A^\times$ is open by
{prf:ref}`prop-open-units-criterion`. Let $u\in A^\times$, $n\geq1$, and
$x\in I^n$. Then $u+x=u(1+u^{-1}x)$ is a unit and
$(u+x)^{-1}-u^{-1}=-(u+x)^{-1}xu^{-1}\in I^n$, so inversion is continuous at $u$.
:::

(sec-matrix-groups)=
## Matrix groups

:::{prf:definition} Topologies of the matrix groups
:label: def-matrix-groups

Let $R$ be a topological ring and $n\geq1$. The ring $\mathrm{M}_n(R)$ of
$n\times n$ matrices over $R$, with the product topology of $R^{n\times n}$, is
a topological ring, since the entries of the difference and of the product of two
matrices are sums of products of their entries, up to sign. The *general
linear group* $\mathrm{GL}_n(R)=\mathrm{M}_n(R)^\times$ carries the unit topology,
for which it is a topological group
({prf:ref}`prop-units-topological-group`). If $R$ is commutative, the
*special linear group*
$\mathrm{SL}_n(R)=\{g\in\mathrm{M}_n(R):\det g=1\}$ carries the topology induced by
$\mathrm{M}_n(R)$. In this case the entries of $g^{-1}$ are products of
$\det(g)^{-1}$ and polynomials in the entries of $g$, and
$\det(g)^{-1}=\det(g^{-1})$ is a polynomial in those of $g^{-1}$, so the topology of
$\mathrm{GL}_n(R)$ is also the one induced by the injective map
$g\mapsto(g,\det(g)^{-1})$ of $\mathrm{GL}_n(R)$ into $\mathrm{M}_n(R)\times R$.
:::

:::{prf:proposition} General linear groups
:label: prop-general-linear-groups

Let $R$ and $R'$ be commutative topological rings and $n\geq1$.

1. The determinant is a continuous homomorphism of $\mathrm{GL}_n(R)$ into
   $R^\times$, with the unit topologies.
1. A continuous homomorphism of rings $f\colon R\to R'$ induces a continuous
   homomorphism of $\mathrm{GL}_n(R)$ into $\mathrm{GL}_n(R')$. If $f$ is a
   homeomorphism onto a subspace, so is the induced homomorphism; and if $R$ is
   Hausdorff and $f$ is a homeomorphism onto a closed subspace, so is the induced
   homomorphism.
:::

:::{prf:proof}
(i) The maps $g\mapsto\det g$ and $g\mapsto(\det g)^{-1}=\det(g^{-1})$ of
$\mathrm{GL}_n(R)$ into $R$ are continuous, since $\det$ is a polynomial in the
entries, so {prf:ref}`prop-unit-topology-maps`(i) applies.
(ii) The homomorphism $\mathrm{M}_n(R)\to\mathrm{M}_n(R')$ that applies $f$ to the
entries is continuous, and it is a homeomorphism onto a subspace, or onto a
closed subspace, when $f$ is. So the assertions follow from
{prf:ref}`prop-unit-topology-maps`(iii)
and {prf:ref}`prop-units-closed-embedding`(ii).
:::

:::{prf:proposition} Special linear groups
:label: prop-special-linear-groups

Let $R$ and $R'$ be commutative topological rings and $n\geq1$.

1. $\mathrm{SL}_n(R)$ is a topological group, and its topology is the one
   induced by $\mathrm{GL}_n(R)$.
1. If $R$ is Hausdorff, $\mathrm{SL}_n(R)$ is closed in $\mathrm{M}_n(R)$ and
   in $\mathrm{GL}_n(R)$.
1. A continuous homomorphism of rings $f\colon R\to R'$ induces a continuous
   homomorphism of $\mathrm{SL}_n(R)$ into $\mathrm{SL}_n(R')$. If $f$ is a
   homeomorphism onto a subspace, so is the induced homomorphism; and if $R$ is
   Hausdorff and $f$ is a homeomorphism onto a closed subspace, so is the induced
   homomorphism.
:::

:::{prf:proof}
(i) On $\mathrm{SL}_n(R)$, the entries of $g^{-1}$ are polynomials in those of
$g$, so $g\mapsto g^{-1}$ is continuous for the topology induced by
$\mathrm{M}_n(R)$. By {prf:ref}`prop-unit-topology-maps`(i) the inclusion
of $\mathrm{SL}_n(R)$ in $\mathrm{GL}_n(R)$ is continuous for this topology, so
the topology induced by $\mathrm{GL}_n(R)$ is coarser than that induced by
$\mathrm{M}_n(R)$; it is also finer, since the inclusion of $\mathrm{GL}_n(R)$ in
$\mathrm{M}_n(R)$ is continuous. So $\mathrm{SL}_n(R)$ is a subgroup of a
topological group with the induced topology.
(ii) $\mathrm{SL}_n(R)$ is the inverse image of the closed set $\{1\}$ under the
continuous maps $\det\colon\mathrm{M}_n(R)\to R$ and
$\det\colon\mathrm{GL}_n(R)\to R$.
(iii) The homomorphism induced by $f$ is the restriction of the homomorphism
$\mathrm{M}_n(R)\to\mathrm{M}_n(R')$ that applies $f$ to the entries, which is
continuous, and is a homeomorphism onto a subspace, or onto a closed subspace,
when $f$ is. In the last case the image of $\mathrm{SL}_n(R)$, which is closed in
$\mathrm{M}_n(R)$ by (ii), is closed in $\mathrm{M}_n(R')$, hence in
$\mathrm{SL}_n(R')$.
:::

:::{prf:proposition} Matrix rings over Gelfand rings
:label: prop-matrix-gelfand

Let $A$ be a Gelfand ring and $n\geq1$. Then $\mathrm{M}_n(A)$ is a Gelfand ring; that is,
$\mathrm{GL}_n(A)$ is open in $\mathrm{M}_n(A)$, and its topology is the one
induced by $\mathrm{M}_n(A)$.
:::

:::{prf:proof}
We argue by induction on $n$; the case $n=1$ is the hypothesis. Let $n\geq2$ and
write the elements of $\mathrm{M}_n(A)$ as block matrices
$$
g=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad a\in A,\quad d\in\mathrm{M}_{n-1}(A).
$$
Let $V$ be the set of those $g$ for which $a\in A^\times$ and
$s=d-ca^{-1}b\in\mathrm{GL}_{n-1}(A)$. Since $A^\times$ is open in $A$, the map
$a\mapsto a^{-1}$ is continuous on it and $\mathrm{GL}_{n-1}(A)$ is open in
$\mathrm{M}_{n-1}(A)$, the set $V$ is open, and it contains $1$. Every $g\in V$ is
invertible, since
$$
\begin{aligned}
g&=\begin{pmatrix}1&0\\ca^{-1}&1\end{pmatrix}\begin{pmatrix}a&0\\0&s\end{pmatrix}\begin{pmatrix}1&a^{-1}b\\0&1\end{pmatrix},\\
g^{-1}&=\begin{pmatrix}1&-a^{-1}b\\0&1\end{pmatrix}\begin{pmatrix}a^{-1}&0\\0&s^{-1}\end{pmatrix}\begin{pmatrix}1&0\\-ca^{-1}&1\end{pmatrix}.
\end{aligned}
$$
So $\mathrm{GL}_n(A)$ is open in $\mathrm{M}_n(A)$, by
{prf:ref}`prop-open-units-criterion`, and $g\mapsto g^{-1}$ is continuous
on $V$, by this formula and the induction hypothesis. For
$h\in\mathrm{GL}_n(A)$ the set $hV$ is an open neighbourhood of $h$, and
$g^{-1}=(h^{-1}g)^{-1}h^{-1}$ for $g\in hV$, so inversion is continuous on
$\mathrm{GL}_n(A)$.
:::

:::{prf:example} Matrix groups over fields, compact rings, and the integers
:label: ex-matrix-groups

(i) The fields $\mathbb{R}$ and $\mathbb{C}$ are Gelfand rings, so the topologies
of $\mathrm{GL}_n(\mathbb{R})$ and $\mathrm{GL}_n(\mathbb{C})$ in
{prf:ref}`ex-topological-groups` are the unit topologies, and these groups are
open in $\mathrm{M}_n(\mathbb{R})$ and $\mathrm{M}_n(\mathbb{C})$. The same holds
for every Hausdorff topological field.

(ii) Let $R$ be a commutative Hausdorff topological ring. If $R$ is compact, then
so are $\mathrm{GL}_n(R)$ and $\mathrm{SL}_n(R)$, by
{prf:ref}`prop-units-closed-embedding`(iii)
and {prf:ref}`prop-special-linear-groups`(ii), since $\mathrm{M}_n(R)$ is compact; and
if every point of $R$ has a compact neighbourhood, the same is true of
$\mathrm{GL}_n(R)$ and $\mathrm{SL}_n(R)$. For instance, for a prime $p$ the group
$\mathrm{GL}_n(\mathbb{J}_p)$ is compact, and it is open in
$\mathrm{GL}_n(\mathbb{Q}_p)$, by
{prf:ref}`prop-units-products`(ii), since $\mathrm{M}_n(\mathbb{J}_p)$ is
open in $\mathrm{M}_n(\mathbb{Q}_p)$.

(iii) The ring $\mathbb{Z}$, with the discrete topology, is a subspace of
$\mathbb{R}$, so
$\mathrm{GL}_n(\mathbb{Z})$ and $\mathrm{SL}_n(\mathbb{Z})$ are discrete subgroups
of $\mathrm{GL}_n(\mathbb{R})$ and $\mathrm{SL}_n(\mathbb{R})$, by
{prf:ref}`prop-general-linear-groups`(ii)
and {prf:ref}`prop-special-linear-groups`(iii).
:::

% history

The group of ideles, the example that explains the unit topology, was introduced by Chevalley in
1936 as a group of ideal elements, in order to describe the abelian extensions of infinite
degree of a number field {cite:p}`Chevalley1936`. The name idele is used in the paper of 1940 on
class field theory {cite:p}`Chevalley1940`. Artin and Whaples defined in 1945 the additive
counterpart, the ring of valuation vectors, now called adeles {cite:p}`ArtinWhaples1945`. In the
thesis of Tate of 1950 the group of ideles has a topology of its own, as a restricted direct
product, which is finer than the topology of a subspace of the ring {cite:p}`Tate1967`. Cassels
obtains the same topology from the injection $x\mapsto(x,x^{-1})$, defined for the units of
every commutative topological ring, and remarks that the inversion need not be continuous for
the induced topology (Section 16 of {cite}`Cassels1967`). The example of the elements $a(q)$ is
from a footnote there. Cassels works with all the adeles of a global field, and not only with
the finite ones.

Rings with a complete norm are the subject of the memoir of Gelfand of 1941
{cite:p}`Gelfand1941`. Bourbaki uses the name Gelfand ring for a topological ring in which the
group of units is open and is a topological group for the induced topology (Chapter III, §6,
Exercise 11 of {cite}`Bourbaki1989`); the statement on matrix rings is part of the same
exercise.

The continuity of the inversion in a locally compact division ring was first proved by Otobe in
1944, and Kaplansky extended the result to more general rings in 1947 {cite:p}`Kaplansky1947`.
The statement on locally compact rings in {prf:ref}`prop-gelfand-ring-examples` follows from a
theorem of Ellis of 1957: a group with a locally compact topology for which the multiplication
is continuous in each variable is a topological group {cite:p}`Ellis1957`. This account of the
matter is that of Warner {cite:p}`Warner1993`, whose book is also the source for complete norms
and for the criterion for open groups of units.

The unit topology is defined here for all topological monoids. The examples on groups of
matrices over the $p$-adic integers follow the book of Platonov and Rapinchuk (Section 3.1 of
{cite}`PlatonovRapinchuk1994`).

% formalisation-note

Most statements of this entry are formalised in Mathlib, in the files
`Mathlib/Topology/Algebra/Constructions.lean` (Nicolò Cavalleri),
`Mathlib/Topology/Algebra/Group/Units.lean` (Ruben Van de Velde and David
Ledvinka), `Mathlib/Topology/Algebra/GroupWithZero.lean` (Yury
Kudryashov), `Mathlib/Topology/Algebra/IsOpenUnits.lean` (Andrew Yang),
`Mathlib/Analysis/Normed/Ring/Units.lean` (Heather Macbeth),
and `Mathlib/Topology/Algebra/Group/Matrix.lean` (David Loeffler).
