(sec-group-uniformities)=
# Uniform structures on groups

A topological group carries uniform structures compatible with its topology,
obtained by translating pairs of points to the identity on the left or on the
right. These two uniformities coincide for abelian and for compact groups, but
not in general; their least upper bound, the two-sided uniformity, governs
completions ([](#sec-group-completions)), and their greatest lower
bound, the Roelcke uniformity, gives compactifications of many large groups.
The right uniformity is the one of the right uniformly continuous functions of
the pages on topological dynamics ({prf:ref}`def-ruc`). A
*uniform group* is a group with a uniformity for which the group
operations are uniformly continuous; a topological group carries such a
uniformity, compatible with its topology, exactly when its left and right
uniformities coincide, and the uniformity is then unique.

:::{prf:definition} Uniform structures
:label: def-uniform-structure

A *uniformity* on a set $X$ is a filter $\mathcal{U}$ on $X\times X$,
whose members are called *entourages*, such that every entourage contains
the diagonal, $V^{-1}=\{(y,x):(x,y)\in V\}$ is an entourage whenever $V$ is,
and for every entourage $V$ there is an entourage $W$ with $W\circ W\subseteq V$. The sets
$V(x)=\{y:(x,y)\in V\}$, for entourages $V$, are the neighbourhoods of $x$ for
a unique topology, the topology of the uniformity. A map $f$ of
uniform spaces is *uniformly continuous* if for every entourage $V'$ of
the target there is an entourage $V$ of the source with $(f(x),f(y))\in V'$
whenever $(x,y)\in V$.
Uniformly continuous maps are continuous for the topologies of the
uniformities, and composites of uniformly continuous maps are uniformly
continuous.
The *product* of uniform spaces $X$ and $Y$ is $X\times Y$ with the
coarsest uniformity for which both projections are uniformly continuous; the
sets $\{((x,y),(x',y')):(x,x')\in V\text{ and }(y,y')\in W\}$, for entourages
$V$ of $X$ and $W$ of $Y$, form a fundamental system of its entourages, its
topology is the product topology, and a map into $X\times Y$ is uniformly
continuous if and only if its two components are.
:::

:::{prf:definition} Left, right, two-sided, and Roelcke uniformities
:label: def-group-uniformities

Let $G$ be a topological group. The *right uniformity* of $G$ is the
uniformity with fundamental system of entourages the sets
$\{(x,y):yx^{-1}\in V\}$, and the *left uniformity* the one with the sets
$\{(x,y):x^{-1}y\in V\}$, for $V\in\mathcal{V}(e_G)$; both are compatible with
the topology of $G$, the neighbourhoods they give of $x$ being the sets $Vx$
and $xV$. The least
upper bound of the two is again compatible with the topology; it is the
*two-sided uniformity*. The greatest lower bound of
the two is the *Roelcke uniformity*, also called the *lower
uniformity*; for $U\in\mathcal{V}(e_G)$, the covers
$\{xU:x\in G\}$, $\{Ux:x\in G\}$, $\{xU\cap Ux:x\in G\}$, and
$\{UxU:x\in G\}$ are uniform for the left, right, two-sided, and Roelcke
uniformities respectively and generate them.
A bounded function $f\colon G\to\mathbb{C}$ is right uniformly continuous in
the sense of {prf:ref}`def-ruc` if and only if it is uniformly
continuous for the right uniformity ({prf:ref}`rem-ruc-conventions`).
:::

:::{prf:proposition}
:label: prop-uniformities-properties

Let $G$ be a topological group.

1. Left and right translations are isomorphisms of the right uniformity
   onto itself, and likewise of the left uniformity; inner automorphisms
   preserve both.
1. The inversion $x\mapsto x^{-1}$ is an isomorphism of the right
   uniformity onto the left uniformity.
1. Every continuous homomorphism of topological groups is uniformly
   continuous for the right uniformities, and for the left uniformities.
1. The right uniformity induces on a subgroup its own right uniformity,
   and the right uniformity of a product is the product of the right
   uniformities; similarly for the left uniformity.
1. The left and right uniformities coincide if $G$ is commutative or
   compact.
1. The right uniformity is the only uniformity compatible with the topology
   of $G$ that has a fundamental system of entourages invariant under all maps
   $(x,y)\mapsto(xa,ya)$.

:::

:::{prf:proposition}
:label: prop-equal-uniformities

For a topological group $G$ the following are equivalent.

1. The left and right uniformities of $G$ coincide.
1. For every $V\in\mathcal{V}(e_G)$ there is $W\in\mathcal{V}(e_G)$ with
   $xWx^{-1}\subseteq V$ for all $x\in G$.
1. The inversion is uniformly continuous from $G$ with its right uniformity
   to itself.
1. The multiplication is uniformly continuous from one of the products of
   $G$ with its left or right uniformity with itself to $G$ with its left or
   right uniformity.

For metrizable groups, compare condition (ii) with Klee's theorem
({prf:ref}`thm-klee`).
:::

:::{prf:example}
:label: ex-distinct-uniformities

The group $\mathrm{GL}(2,\mathbb{R})$, with the sets $V_n$ of
matrices
$\begin{pmatrix}x&y\\z&t\end{pmatrix}$ with $|x-1|<1/n$, $|y|<1/n$,
$|z|<1/n$, and $|t-1|<1/n$ as a basis of neighbourhoods of the identity, is a
locally compact group whose left and right uniformities are distinct. The left and right
uniformities of a product of topological groups coincide if and only if they
coincide on each factor.
:::

:::{prf:definition} Uniform groups
:label: def-uniform-group

A *uniform group* is a group $G$ with a uniformity for which the map
$(x,y)\mapsto xy^{-1}$ from $G\times G$, with the product uniformity, to $G$
is uniformly continuous. The topology of a uniform group is the topology of
its uniformity.
:::

:::{prf:proposition} Uniform groups and topological groups
:label: prop-uniform-groups

Let $G$ be a group with a uniformity $\mathcal{U}$, and give $G$ the topology
of $\mathcal{U}$. The following are equivalent.

1. $G$ with $\mathcal{U}$ is a uniform group.
1. The multiplication $(x,y)\mapsto xy$ from $G\times G$, with the product
   uniformity, to $G$ and the inversion $x\mapsto x^{-1}$ of $G$ are uniformly
   continuous.
1. $G$ is a topological group, and $\mathcal{U}$ is both its left and its
   right uniformity.

Consequently a topological group has a uniformity compatible with its topology
that makes it a uniform group if and only if its left and right uniformities
coincide, and this uniformity is then unique: it is the right uniformity,
which is the left one. In particular every abelian topological group and every
compact group is a uniform group with its right uniformity. The topological groups whose left and right uniformities
coincide, such as the abelian and the
compact groups, are also called *SIN-groups*, for the small invariant neighbourhoods of their
identity:
if $W$ is as in condition (ii) of {prf:ref}`prop-equal-uniformities`
for a neighbourhood $V$ of the identity, the union of the sets $xWx^{-1}$,
$x\in G$, is a neighbourhood of the identity contained in $V$ and invariant
under all inner automorphisms.
:::

:::{prf:proof}
All the maps below are uniformly continuous because their components are, or
because they are composites of uniformly continuous maps
({prf:ref}`def-uniform-structure`). If (i) holds, the inversion
$x\mapsto e_Gx^{-1}$ is the composite of $x\mapsto(e_G,x)$ with
$(x,y)\mapsto xy^{-1}$, and then the multiplication $(x,y)\mapsto x(y^{-1})^{-1}$
is the composite of $(x,y)\mapsto(x,y^{-1})$ with $(x,y)\mapsto xy^{-1}$; so
(ii) holds. Conversely, if (ii) holds, $(x,y)\mapsto xy^{-1}$ is the composite
of $(x,y)\mapsto(x,y^{-1})$ with the multiplication, and (i) holds.

Suppose (ii). Uniformly continuous maps are continuous, and the topology of
the product uniformity is the product topology
({prf:ref}`def-uniform-structure`), so the multiplication and the
inversion are continuous and $G$ is a topological group
({prf:ref}`def-topological-group`). Let $W\in\mathcal{U}$. By the
uniform continuity of the multiplication there is $W'\in\mathcal{U}$ with
$(ab,a'b')\in W$ whenever $(a,a')\in W'$ and $(b,b')\in W'$, and
$V=\{z:(e_G,z)\in W'\}$ is a neighbourhood of $e_G$. If $yx^{-1}\in V$, then
$(e_G,yx^{-1})\in W'$ and $(x,x)\in W'$, so $(x,y)=(e_Gx,(yx^{-1})x)\in W$;
if $x^{-1}y\in V$, then likewise $(x,y)=(xe_G,x(x^{-1}y))\in W$. Hence $W$
belongs to the right and to the left uniformity of $G$
({prf:ref}`def-group-uniformities`). Conversely, let $V$ be a
neighbourhood of $e_G$, and $W\in\mathcal{U}$ with $\{z:(e_G,z)\in W\}\subseteq V$.
The map $(p,q)\mapsto qp^{-1}$ is uniformly continuous, so there is
$W''\in\mathcal{U}$ with $(qp^{-1},q'p'^{-1})\in W$ whenever $(p,p')\in W''$
and $(q,q')\in W''$. For $(x,y)\in W''$, taking $p=p'=q=x$ and $q'=y$ gives
$(e_G,yx^{-1})\in W$, so $yx^{-1}\in V$; thus $\{(x,y):yx^{-1}\in V\}$
contains $W''$ and belongs to $\mathcal{U}$. In the same way, with the map
$(p,q)\mapsto p^{-1}q$, the set $\{(x,y):x^{-1}y\in V\}$ belongs to
$\mathcal{U}$. So $\mathcal{U}$ is the right and the left uniformity of $G$,
which is (iii).

Suppose (iii). The sets $\{(x,y):yx^{-1}\in V\}$, for $V$ a neighbourhood of
$e_G$, form a fundamental system of entourages of $\mathcal{U}$, and so do
the sets $\{(x,y):x^{-1}y\in V\}$ ({prf:ref}`def-group-uniformities`).
Let $V$ be a neighbourhood of $e_G$. If $x^{-1}y\in V^{-1}$, then
$y^{-1}(x^{-1})^{-1}=y^{-1}x\in V$; so the inversion maps an entourage of
$\mathcal{U}$ into $\{(x,y):yx^{-1}\in V\}$ and is uniformly continuous. For
the multiplication, choose a neighbourhood $V_1$ of $e_G$ with
$V_1V_1\subseteq V$ ({prf:ref}`thm-identity-neighbourhoods`). As
$\{(x,y):yx^{-1}\in V_1\}$ belongs to $\mathcal{U}$, there is a neighbourhood
$W$ of $e_G$ with $yx^{-1}\in V_1$ whenever $x^{-1}y\in W$; given $x\in G$
and $w\in W$, taking $y=xw$ gives $xwx^{-1}\in V_1$, so $xWx^{-1}\subseteq
V_1$ for every $x\in G$. If $a'a^{-1}\in V_1\cap W$ and $b'b^{-1}\in
V_1\cap W$, then

$$
a'b'(ab)^{-1}=\bigl(a'(b'b^{-1})a'^{-1}\bigr)\,(a'a^{-1})\in V_1V_1\subseteq V.
$$

So the multiplication maps the product of the entourage
$\{(x,y):yx^{-1}\in V_1\cap W\}$ with itself into
$\{(x,y):yx^{-1}\in V\}$ and is uniformly continuous; this is (ii).

Finally, let $G$ be a topological group. If a uniformity compatible with its
topology makes $G$ a uniform group, it is the left and the right uniformity of
$G$ by (i)$\Rightarrow$(iii), so these coincide and the uniformity is unique.
If the left and right uniformities coincide, the right uniformity, which is
compatible with the topology ({prf:ref}`def-group-uniformities`),
satisfies (iii) and so makes $G$ a uniform group. For abelian and for compact
groups the two uniformities coincide by
{prf:ref}`prop-uniformities-properties`.
:::

:::{prf:corollary} Homomorphisms of uniform groups
:label: cor-uniform-homomorphisms

Let $G$ and $H$ be uniform groups and $f\colon G\to H$ a homomorphism. Then
$f$ is uniformly continuous if and only if it is continuous, if and only if it
is continuous at $e_G$. If the topology of $H$ is discrete, these conditions
hold if and only if the kernel of $f$ is open in $G$. That continuous
homomorphisms of uniform groups are uniformly continuous is a case of
{prf:ref}`prop-uniformities-properties`(iii).
:::

:::{prf:proof}
By {prf:ref}`prop-uniform-groups`, $G$ and $H$ are topological groups
whose uniformities are their right uniformities. A uniformly continuous map
is continuous ({prf:ref}`def-uniform-structure`); a homomorphism of
topological groups is continuous if and only if it is continuous at $e_G$
({prf:ref}`prop-continuous-homomorphisms`); and a continuous
homomorphism is uniformly continuous for the right uniformities
({prf:ref}`prop-uniformities-properties`). If $H$ is discrete, then
$\{e_H\}$ is a neighbourhood of $e_H$, so $f$ is continuous at $e_G$ if and
only if $\ker f=f^{-1}(e_H)$ is a neighbourhood of $e_G$. A subgroup that is
a neighbourhood of $e_G$ has non-empty interior, so it is open by
{prf:ref}`prop-open-subgroups`, and an open subgroup is a
neighbourhood of $e_G$.
:::

:::{prf:definition} Roelcke precompact groups
:label: def-roelcke-precompact

Let $G$ be a Hausdorff topological group. A uniform space is
*precompact* if its completion is compact, equivalently if every uniform
cover has a finite subcover. The group $G$ is precompact for its left
uniformity if and only if it is precompact for its right, or for its
two-sided, uniformity, if and only if it is a topological subgroup of a
compact group; and this holds if and only if for every $U\in\mathcal{V}(e_G)$
there is a finite $F\subseteq G$ with $UF=FU=G$. The group $G$ is
*Roelcke precompact* if it is precompact for its Roelcke uniformity, that
is, if for every $U\in\mathcal{V}(e_G)$ there is a finite $F\subseteq G$ with
$UFU=G$; the completion of $G$ for its Roelcke uniformity is its
*Roelcke completion*, a compactification of $G$ when $G$ is Roelcke
precompact.
:::

:::{prf:example}
:label: ex-roelcke-precompact

Every precompact group is Roelcke precompact, but not conversely: the unitary
group of an infinite-dimensional Hilbert space and the group of all
permutations of an infinite discrete set,
both with the topology of pointwise convergence, are Roelcke precompact and
not precompact. Roelcke precompactness does not pass to subgroups; indeed
every Hausdorff topological group is a subgroup of a Roelcke precompact
group. If $X$ is a zero-dimensional
compact space whose non-empty clopen subsets are all homeomorphic to each
other, such as the Cantor set, then the group of homeomorphisms of $X$ with
the compact-open topology is Roelcke precompact, its Roelcke compactification
is the semigroup of closed relations on $X$ with domain and range $X$, and the
group is topologically simple and *minimal*, that is, it admits no
strictly coarser Hausdorff group topology.
:::

% history

Uniform spaces were introduced by Weil in a memoir of 1937 (notes to Section 35, p. 316 of
{cite}`Willard1970`), as a tool that, unlike metrics, suits topological spaces without assumptions
of countability (introduction to Chapter 8 of {cite}`Engelking1989`). According to its review in
the *Jahrbuch über die Fortschritte der Mathematik*, the memoir describes a uniform structure by
neighbourhoods $U_\sigma(x)$ of all points, indexed by the same set, and for topological groups
adds an axiom that makes these neighbourhoods correspond to each other under the operations of the
group. It also characterises the uniform spaces with a compact completion, the precompact ones. The
definition by a filter of entourages, used here, is that of Bourbaki (Chapter II, §1 of
{cite}`Bourbaki1989`).

The systematic study of the uniformities of a group and of its quotients is the subject of the
monograph of Roelcke and Dierolf of 1981 {cite:p}`RoelckeDierolf1981`. It contains the greatest
lower bound of the left and right uniformities under the name of lower uniformity, and shows
that a group that is precompact for it need not be precompact. Uspenskij named this uniformity
after Roelcke, who was the first to introduce and investigate it (Section 1 of
{cite}`Uspenskij2008`). Uspenskij found the Roelcke compactification of the unitary group of a
Hilbert space, the unit ball of the bounded operators with the weak operator topology
{cite:p}`Uspenskij1998`, and that of the homeomorphism group of the Cantor set in
{prf:ref}`ex-roelcke-precompact` {cite:p}`Uspenskij2001`. A question that Roelcke raised in
1990, which topological groups are subgroups of Roelcke precompact groups, was answered by
Uspenskij: all of them {cite:p}`Uspenskij2008`. That the homeomorphism group of the Cantor set
is minimal is due to Gamarnik (Section 1 of {cite}`Uspenskij2008`).

The text follows Chapters II and III of Bourbaki {cite:p}`Bourbaki1989`, where the group
$\mathrm{GL}(2,\mathbb{R})$ of {prf:ref}`ex-distinct-uniformities` is an exercise, and, for the
Roelcke uniformity, the introduction of {cite}`Uspenskij2001`. The uniform groups and
{prf:ref}`prop-uniform-groups` are from the monograph of Roelcke and Dierolf (Propositions 2.17
and 2.23 of {cite}`RoelckeDierolf1981`). They compare with the left and right uniformities any
three uniformities on a topological group for which the multiplication is uniformly continuous
from the product of the first two to the third; their argument is used in the proof given here,
for the step that every member of $\mathcal{U}$ belongs to both uniformities.

% formalisation-note

Uniform structures
and their products are defined in Mathlib, in the files
`Mathlib/Topology/UniformSpace/Defs.lean` and
`Mathlib/Topology/UniformSpace/Basic.lean` (Johannes Hölzl, Mario
Carneiro, and Patrick Massot); the left and right uniformities and uniform
groups are defined, and the statements on them that are formalised are
proved, in the files
`Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean` (Patrick Massot,
Johannes Hölzl, and Anatole Dedecker) and
`Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean` (Patrick Massot
and Johannes Hölzl).
