(sec-measurable-umf)=
# Universal minimal flows of groups of measurable maps and of measure-space transformations

Groups of measurable maps with convergence in measure, and groups of transformations of a
standard probability space, are extremely amenable when the measure has no atoms
({prf:ref}`thm-giordano-pestov`). In the presence of atoms, the atomless part contributes an
extremely amenable factor, which can be divided out ({prf:ref}`prop-ea-normal`), and the atoms
contribute compact coordinates and permutations, which make the universal minimal flow explicit.
This entry computes it for groups of measurable maps and sections ([](#sec-pw-measure)), for
groups of smooth maps with mixed sampling topologies ([](#sec-mixed-sampling-umf)), for the
automorphism groups of a standard probability space and the isometry groups of its $L^p$-spaces
([](#sec-measure-aut-umf)), and for full groups of measured equivalence relations
([](#sec-full-groups-umf)). Groups of continuous maps with the pointwise topology are treated in
[](#sec-maps-transformations), and wreath products in [](#sec-wreath-umf).

(sec-pw-measure)=
## Groups of measurable maps

Let $(Y,\mu)$ be a standard probability space and let

$$
A_\mu=\{a\in Y:\mu(\{a\})>0\}
$$

be its at most countable set of atomic points.

:::{prf:proposition}
:label: prop-pw-l0-umf

For every compact metrizable group $K$, with $L^0(Y,\mu;K)$ carrying
convergence in measure,

$$
M(L^0(Y,\mu;K))\cong K^{A_\mu}.
$$

In particular, $L^0(Y,\mu;K)$ is extremely amenable when $\mu$ is
atomless.
:::

:::{prf:proof}
Let $Y_{\mathrm c}=Y\setminus A_\mu$. Restriction gives a topological group
isomorphism

$$
L^0(Y,\mu;K)
\cong L^0(Y_{\mathrm c},\mu;K)\times K^{A_\mu}.
$$

Indeed, for a bounded compatible bi-invariant metric $d_K$, the atomic
factor carries the weighted metric

$$
\sum_{a\in A_\mu}\mu(\{a\})d_K(k_a,\ell_a),
$$

which induces the product topology. For an atomless measure, the
$L^0$-group is extremely amenable, for $K$ and more generally for every topological
group that is amenable; this is given here without
proof. If $\mu(Y_{\mathrm c})>0$, normalise the
restriction of $\mu$ to $Y_{\mathrm c}$, which does not change the
convergence-in-measure topology; the resulting standard atomless probability
space is isomorphic modulo null sets to the standard model. If
$\mu(Y_{\mathrm c})=0$, the first factor is trivial. The compact group $K$
is amenable, so {prf:ref}`prop-ea-normal` applies to the projection onto
$K^{A_\mu}$.
:::

The same argument permits the compact group to vary measurably.  Say that a
Borel bundle of compact metrizable groups $\mathcal H\to Y$ is
*countably trivializable* if there is a countable Borel partition
$Y=\bigsqcup_jY_j$ and compact metrizable groups $H_j$ such that
$\mathcal H|_{Y_j}$ is Borel-isomorphic, as a group bundle, to
$Y_j\times H_j$.

:::{prf:theorem}
:label: thm-pw-measurable-bundle-umf

Let $(Y,\mu)$ be a standard probability space and let
$\mathcal H\to Y$ be a countably trivializable Borel bundle of compact
metrizable groups.  Equip the measurable-section group
$L^0(Y,\mu;\mathcal H)$ with convergence in measure. Then

$$
M(L^0(Y,\mu;\mathcal H))
 \cong\prod_{a\in A_\mu}\mathcal H_a.
$$

In particular, this measurable-section group is extremely amenable when
$\mu$ is atomless.
:::

:::{prf:proof}
Restriction to the atoms is a continuous surjective homomorphism onto the
displayed compact product. Its kernel is the measurable-section group over
$Y\setminus A_\mu$. After applying the countable trivializing partition,
this kernel is a product of groups of the form
$L^0(Y_j\setminus A_\mu,\mu;H_j)$. Each nontrivial factor is extremely
amenable by {prf:ref}`prop-pw-l0-umf`, and products of extremely amenable
groups are extremely amenable. Here convergence in measure gives the product
topology on the partitioned group: after finitely many pieces the remaining
total measure is arbitrarily small. {prf:ref}`prop-ea-normal` now
identifies the universal minimal flow with the compact quotient.
:::

:::{prf:corollary}
:label: cor-pw-measurable-gauge-umf

Let $Y$ be a compact manifold with a regular Borel probability measure
$\mu$, let $K$ be a compact Lie group, and let $P\to Y$ be a smooth
principal $K$-bundle.  Put

$$
\operatorname{Gau}^0_\mu(P)=L^0(Y,\mu;\operatorname{Ad}P)
$$

be its measurable gauge group, modulo equality almost everywhere, with
convergence in measure. Then

$$
M(\operatorname{Gau}^0_\mu(P))
\cong\prod_{a\in A_\mu}\operatorname{Ad}(P)_a.
$$

In particular, the measurable gauge group is extremely amenable when
$\mu$ is atomless.
:::

:::{prf:proof}
A finite or countable Borel partition subordinate to bundle trivializations
shows that $\operatorname{Ad}(P)$ is countably trivializable. Apply
{prf:ref}`thm-pw-measurable-bundle-umf`.
:::

The next corollary concerns groups attached to a compact Lie group $K$ and a class of regularity
that contains the smooth maps. A path group consists of the paths in $K$ whose pair of endpoints
lies in a closed subgroup of $K\times K$; among them are the loop groups and the loop groups
twisted by an automorphism of $K$. A finite endpoint pullback consists of finite families of
paths, together with an auxiliary coordinate in a compact group, for which this coordinate and the endpoints form an element of a
fixed closed subgroup of the product group. A one-dimensional gauge group consists of the gauge
transformations of a principal $K$-bundle over a compact one-dimensional manifold.

:::{prf:corollary}
:label: cor-pw-measure-topology-umf

Suppose that $K$ is connected. Equip any of these path, loop, twisted loop, finite
endpoint-pullback, or one-dimensional gauge groups with the
coarser topology induced solely by convergence of its map or section
coordinate in normalised volume measure. If this topology does not separate
auxiliary coordinates of a pullback, take its Hausdorff quotient. Then the
resulting group is extremely amenable, and its universal minimal flow is a
point. The same conclusion holds after imposing finitely many basepoint or
framing conditions.
:::

:::{prf:proof}
The map into the appropriate measurable-map or measurable-section group
induces precisely the stated topology on its Hausdorff image. That image is
dense. For maps, approximate a measurable map by a finite-valued simple map,
approximate its level sets by finite unions of intervals, and join the
finitely many values across transition intervals of arbitrarily small total
measure. For gauge groups, cut the one-manifold into finitely many trivializing
arcs and place the transitions in neighbourhoods of arbitrarily small total
measure; equivalently, use a finite Borel partition subordinate to bundle
trivializations to identify the measurable-section group with an
$L^0$-group. Connectedness of $K$ supplies the joining paths. Endpoint,
derivative-matching, twisting, and framing conditions can be repaired on
neighbourhoods whose measures tend to zero. Thus the completion is an
atomless $L^0$-group, which is extremely amenable by
{prf:ref}`prop-pw-l0-umf`. Universal minimal flows are unchanged on
passing to a dense completion.
:::

Only the map or section coordinate enters this corollary. For example, in an
NCCW pullback a unitary vertex coordinate need not be determined by the path
almost everywhere. If that coordinate is retained with its compact topology,
the completion instead retains it: for connected unitary fibres it is
$L^0(I;\mathrm U(F))\times\mathrm U(E)$, and its universal minimal flow
is $\mathrm U(E)$. Endpoint conditions can be repaired on intervals of
arbitrarily small measure, so they impose no relation between these two
completion coordinates. This is a different topology from the one in the
corollary.

:::{prf:remark}
:label: rem-pw-disconnected-measure-umf

For disconnected $K$, the component restriction does not disappear under
completion. We use the same Hausdorff-quotient convention for auxiliary
coordinates as in {prf:ref}`cor-pw-measure-topology-umf`. Let $C=K/K_0$, let $\overline L$ be the image of
$L\leq K\times K$ in $C\times C$, and set

$$
C_L=\{c\in C:(c,c)\in\overline L\}.
$$

For a finite endpoint pullback with convergence in Lebesgue measure, the
completion has an extremely amenable normal $L^0(I,K_0)$-kernel and compact
quotient $C_L$, and hence its universal minimal flow is $C_L$. The original dense endpoint pullback has the same
universal minimal flow. Thus unbased paths and ordinary loops give $C$,
based groups give a point, and an $\alpha$-twisted loop group gives
$\operatorname{Fix}(\pi_0(\alpha))$.
:::

(sec-mixed-sampling-umf)=
## Mixed sampling topologies

There is a continuum of useful group topologies between convergence in measure
and evaluation at every point. Let $X$ be a compact connected smooth
manifold, let $\mu$ be an atomless regular Borel probability measure of full
support, let $K$ be a connected compact Lie group, and fix an arbitrary set
$D\subseteq X$. Define $\tau_{\mu,D}$ to be the topology on
$C^\infty(X,K)$ induced by

$$
\jmath_D:C^\infty(X,K)\longrightarrow
 L^0(X,\mu;K)\times K^D,
 \qquad f\longmapsto([f],(f(d))_{d\in D}).
$$

Full support makes this homomorphism injective.

:::{prf:theorem}
:label: thm-pw-mixed-sampling-umf

For every $D\subseteq X$,

$$
M(C^\infty(X,K),\tau_{\mu,D})\cong K^D.
$$

Thus $D=\varnothing$ gives extreme amenability, while for $D=X$ the
universal minimal flow agrees with the one for the pointwise topology.
:::

:::{prf:proof}
Smooth maps are dense in $L^0(X,\mu;K)$. One way to see this is to
approximate a measurable map by a finite-valued simple map, approximate its
level sets inside finitely many coordinate charts, and insert smooth transition
regions of arbitrarily small measure; connectedness of $K$ supplies paths
between the finitely many values.

This approximation can be made simultaneously with any finite prescription on
$D$. After first choosing a smooth approximation, multiply it by corrections
supported in pairwise disjoint coordinate balls around the finitely many sampled
points. The balls can be chosen with arbitrarily small total measure, so the
corrections impose the prescribed point values without changing the limit in
measure. Hence $\jmath_D$ has dense image and the two-sided completion is

$$
L^0(X,\mu;K)\times K^D.
$$

The first factor is extremely amenable by {prf:ref}`prop-pw-l0-umf`; it is a
closed normal subgroup and the quotient is the compact group $K^D$.
{prf:ref}`prop-ea-normal` gives the formula.
:::

The Hausdorff completion underlying {prf:ref}`thm-pw-mixed-sampling-umf` can be computed for
arbitrary measurable maps, without connectedness or smoothness assumptions.
Let $\mathcal M(Y,K)$ be the group of Borel maps $Y\to K$, with no
almost-everywhere identification. For $D\subseteq Y$, let

$$
 \jmath_{\mu,D}:\mathcal M(Y,K)\longrightarrow
 L^0(Y,\mu;K)\times K^D,
 \qquad f\longmapsto([f],f|_D),
$$

and write $G_{\mu,D}(K)$ for its image with the subspace topology.
Equivalently, this is the Hausdorff quotient of $\mathcal M(Y,K)$ by maps
which equal the identity almost everywhere and at every point of $D$.

:::{prf:theorem}
:label: thm-pw-sampled-measurable-umf

Let $(Y,\mu)$ be a standard probability space, let $K$ be a compact
metrizable group, and let $D\subseteq Y$ be arbitrary. Then

$$
 M(G_{\mu,D}(K))\cong K^{A_\mu\cup D}.
$$

More precisely, the two-sided completion of $G_{\mu,D}(K)$ is naturally

$$
 L^0(Y_{\mathrm c},\mu;K)\times K^{A_\mu\cup D},
$$

where an atomic coordinate occurring also in $D$ is included only once.
:::

:::{prf:proof}
An element of $L^0(Y,\mu;K)$ has a well-defined value on every atom. Hence
the closure of the image of $\jmath_{\mu,D}$ is the closed subgroup

$$
 \{(g,w)\in L^0(Y,\mu;K)\times K^D:
        w_a=g(a)\text{ for }a\in A_\mu\cap D\}.
$$

It is isomorphic to the displayed product. To prove density, choose a Borel
representative of $g$. A basic neighbourhood specifies only finitely many
coordinates in $D$; changing the representative at the non-atomic points
among them does not alter its $L^0$-class, while compatibility at the atomic
points is already part of the definition of the closed subgroup.

By {prf:ref}`prop-pw-l0-umf`, the first factor is extremely amenable. Projection
onto $K^{A_\mu\cup D}$ therefore has an extremely amenable kernel and compact
quotient. {prf:ref}`prop-ea-normal`, together with invariance under
two-sided completion, proves the formula.
:::

For an atomless smooth probability space and connected compact Lie target, the
dense smooth subgroup of $G_{\mu,D}(K)$ is precisely the group in
{prf:ref}`thm-pw-mixed-sampling-umf`. Thus
{prf:ref}`thm-pw-sampled-measurable-umf` both explains that result and adds
arbitrary atoms and arbitrary compact metrizable targets.

(sec-measure-aut-umf)=
## Automorphism groups and isometry groups of measure spaces

Let $(Y,\mu)$ be a standard probability space, let $A_\mu$ be its set of
atomic points, as in [](#sec-pw-measure), and put

$$
Y_{\mathrm c}=Y\setminus A_\mu,
\qquad
R_\mu=\{\mu(\{a\}):a\in A_\mu\},
\qquad
A_r=\{a\in A_\mu:\mu(\{a\})=r\}.
$$

Every $A_r$ is finite. Write $\operatorname{Aut}(Y,\mu)_{\mathrm w}$ for the
measure-preserving automorphism group with its weak topology and
$\operatorname{Aut}^*(Y,\mu)_{\mathrm w}$ for the nonsingular automorphism group with
the corresponding weak topology. Equivalently, the latter is the topology
induced by the quasi-regular representation

$$
 U_\tau^{(p)}f=
 \left(\frac{d(\mu\circ\tau^{-1})}{d\mu}\right)^{1/p}
 f\circ\tau^{-1}
$$

in the strong operator topology of $L^p(Y,\mu)$, for one (and hence every)
$1\leq p<\infty$. The same convention applies to
vector-valued quasi-regular representations.

:::{prf:theorem}
:label: thm-lupini-aut-measure

Let $(Y,\mu)$ be a standard probability space, let $A_\mu$ be its at most
countable set of atoms, let $R_\mu=\{\mu(\{a\}) : a\in A_\mu\}$, and for
$r\in R_\mu$ let $A_r$ be the finite set of atoms of mass $r$. With the weak
topologies,

$$
\begin{aligned}
M(\mathrm{Aut}(Y,\mu))&\cong\prod_{r\in R_\mu}\mathrm{Sym}(A_r),
\end{aligned}
$$ (eq-pw-measure-preserving-aut-umf)

$$
\begin{aligned}
M(\mathrm{Aut}^*(Y,\mu))&\cong\mathrm{LO}(A_\mu),
\end{aligned}
$$ (eq-pw-nonsingular-aut-umf)

where $\mathrm{Aut}(Y,\mu)$ is the group of measure-preserving automorphisms,
$\mathrm{Aut}^*(Y,\mu)$ is the group of nonsingular automorphisms, and
$\mathrm{LO}(A_\mu)$ is the space of linear orders on $A_\mu$, with the
natural permutation action. For a finite set of atoms this flow is the regular
translation flow of $\mathrm{Sym}(A_\mu)$, and for an empty one it is a point.
:::

:::{prf:proof}
A measure-preserving automorphism preserves atom masses, while a nonsingular
automorphism may permute all atoms. Restriction to the atomic and nonatomic
parts gives topological direct-product decompositions

$$
\begin{aligned}
\operatorname{Aut}(Y,\mu)_{\mathrm w}
 &\cong \operatorname{Aut}(Y_{\mathrm c},\mu)_{\mathrm w}
   \times\prod_{r\in R_\mu}\operatorname{Sym}(A_r),\\
\operatorname{Aut}^*(Y,\mu)_{\mathrm w}
 &\cong \operatorname{Aut}^*(Y_{\mathrm c},\mu)_{\mathrm w}
   \times\operatorname{Sym}(A_\mu).
\end{aligned}
$$

The product topology on the atomic coordinates is the induced weak topology:
control of finitely many positive-mass atoms gives a basic coordinate
condition, and the remaining atomic mass can be made arbitrarily small.

Both nonatomic factors above are extremely
amenable; this is given here without proof, compare {prf:ref}`thm-giordano-pestov` for the first. The remaining factor in the
first decomposition is compact, which proves
{eq}`eq-pw-measure-preserving-aut-umf`. If $A_\mu$ is countably infinite, then
$M(\operatorname{Sym}(A_\mu))=\operatorname{LO}(A_\mu)$
by {prf:ref}`thm-glasner-weiss`. For finite $A_\mu$, the permutation action on its linear orders
is simply transitive, so it is the compact group's own universal minimal flow.
{prf:ref}`prop-ea-normal` proves
{eq}`eq-pw-nonsingular-aut-umf` in every case.
:::

:::{figure} ../../figures/atoms.svg
:name: fig-atoms
:figclass: enc-figure
:alt: A measure space split into its atomless part and its atoms, grouped by mass; measure-preserving automorphisms permute atoms of equal mass, nonsingular ones may permute all atoms
:width: 100%

The decompositions in the proofs of {prf:ref}`prop-pw-l0-umf` and {prf:ref}`thm-lupini-aut-measure`. A standard probability space $(Y,\mu)$ is the union of its atomless part $Y_{\mathrm c}$ and its set $A_\mu$ of atomic points, which is the union of the finite sets $A_r$ of atoms of mass $r\in R_\mu$. (a) A measure-preserving automorphism preserves atom masses, so it permutes each $A_r$. (b) A nonsingular automorphism may permute all the atoms. Since the factors on $Y_{\mathrm c}$ are extremely amenable, the universal minimal flows are $K^{A_\mu}$, $\prod_{r\in R_\mu}\operatorname{Sym}(A_r)$, and $\operatorname{LO}(A_\mu)$. (Illustration added for the encyclopaedia.)
:::

For the isometry groups of $L^p$-spaces, put

$$
\mathbb S_{\mathbb C}=\mathbb T,
\qquad
\mathbb S_{\mathbb R}=\{-1,1\}.
$$

:::{prf:theorem}
:label: thm-lupini-lp

Let $(Y,\mu)$ be a standard probability space with set of atoms $A_\mu$, let
$\mathbb{F}$ be $\mathbb{R}$ or $\mathbb{C}$, let $S_{\mathbb{F}}$ be the
group of scalars of modulus one, and let $1\leq p<\infty$ with $p\neq2$. The
universal minimal flow of the group of surjective linear isometries of
$L^p(Y,\mu;\mathbb{F})$, with the strong operator topology, has phase space
$S_{\mathbb{F}}^{A_\mu}\times\mathrm{LO}(A_\mu)$, with the skew action of the
group $S_{\mathbb{F}}^{A_\mu}\rtimes\mathrm{Sym}(A_\mu)$ of monomial
isometries of the atomic part; the isometries of the atomless part act
trivially.
In particular, the isometry group is extremely amenable when $\mu$ has no
atoms.
:::

:::{prf:proof}
The Banach–Lamperti description of the isometries preserves the atomic and nonatomic bands and gives

$$
\operatorname{Iso}(L^p(Y,\mu;\mathbb F))
\cong E_{\mathrm c}\times
 \bigl(\mathbb S_{\mathbb F}^{A_\mu}\rtimes
       \operatorname{Sym}(A_\mu)\bigr).
$$

Here $E_{\mathrm c}$ is the isometry group of the nonatomic summand and is
extremely amenable by {prf:ref}`thm-giordano-pestov`. On the atomic summand, after
normalising the characteristic function of every atom, the strong operator
topology is the product topology on the scalar coordinates together with
pointwise convergence on the permutation coordinate.

The group $\mathbb S_{\mathbb F}^{A_\mu}$ is compact and normal. The
semidirect-product formula for universal minimal flows with a compact normal
factor, together with {prf:ref}`thm-lupini-aut-measure`,
identifies the phase space with
$\mathbb S_{\mathbb F}^{A_\mu}\times\operatorname{LO}(A_\mu)$ and supplies
the stated skew action. The extremely amenable direct factor does not change
the universal minimal flow by {prf:ref}`prop-ea-normal`.
:::

:::{prf:remark}
:label: rem-lupini-lp

{prf:ref}`thm-lupini-lp` combines the formula for purely atomic $\mu$
with the extreme amenability of the isometry group of the atomless part.
:::

(sec-full-groups-umf)=
## Full groups of measured equivalence relations

Let $\mathcal R$ be a countable nonsingular measured equivalence relation on
the standard probability space $(Y,\mu)$. Its full group $[\mathcal R]$
is endowed with the uniform metric

$$
 d_{\mathrm u}(S,T)=\mu\{y\in Y:S(y)\ne T(y)\}.
$$

Put $\mathcal R_{\mathrm c}=\mathcal R|_{Y_{\mathrm c}}$, and let

$$
 \mathcal C_{\mathcal R}=A_\mu/\mathcal R
$$

be the countable family of $\mathcal R$-classes contained in the atomic
part. We regard $\operatorname{LO}(C)$ as a singleton when $|C|\leq1$.

:::{prf:theorem}
:label: thm-pw-full-group-atomic-umf

Assume that $[\mathcal R_{\mathrm c}]$, with the uniform topology, is
extremely amenable. Then

$$
 M([\mathcal R])
 \cong \prod_{C\in\mathcal C_{\mathcal R}}\operatorname{LO}(C),
$$

with the coordinatewise order action. In particular, the conclusion applies
when $\mathcal R_{\mathrm c}$ is ergodic and amenable. If $\mathcal R$ is
measure preserving, every atomic class $C$ is finite, and the displayed flow
is equivariantly isomorphic to the left-translation flow of the compact group

$$
 \prod_{C\in\mathcal C_{\mathcal R}}\operatorname{Sym}(C).
$$
:::

:::{prf:proof}
Quasi-invariance prevents an atom from being $\mathcal R$-equivalent to a
point of $Y_{\mathrm c}$: the saturation of a null singleton is null and
therefore cannot contain an atom. Restriction consequently gives a topological
direct-product decomposition

$$
 [\mathcal R]
 \cong [\mathcal R_{\mathrm c}]
 \times\prod_{C\in\mathcal C_{\mathcal R}}\operatorname{Sym}(C).
$$

The topology on the second factor is pointwise convergence. Indeed, fixing a
positive-mass atom is a uniform open condition, while outside a sufficiently
large finite set of atoms the total mass is arbitrarily small.

Write $H=\prod_C\operatorname{Sym}(C)$. For each countably infinite $C$,
choose an order $<_C$ of type $\mathbb Q$, and choose the unique order type
on each finite $C$. The subgroup

$$
 H^*=\prod_C\operatorname{Aut}(C,<_C)
$$

is extremely amenable by the Ramsey theorem and closure of extreme amenability
under products. It is co-precompact in $H$, the completion of $H/H^*$ is
$\prod_C\operatorname{LO}(C)$, and the resulting action is minimal. The
co-precompact-subgroup description of universal minimal flows therefore gives

$$
 M(H)=\prod_C\operatorname{LO}(C);
$$

equivalently, this is the coordinatewise product of the flows of
{prf:ref}`thm-glasner-weiss`. The extremely amenable first direct factor does not
change the universal minimal flow by {prf:ref}`prop-ea-normal`.

If $\mathcal R$ is measure preserving, atoms in the same class have equal
mass. Such a class is finite, and the action of $\operatorname{Sym}(C)$ on
$\operatorname{LO}(C)$ is simply transitive. Finally, the asserted extreme amenability when $\mathcal R_{\mathrm c}$ is
ergodic and amenable is part of
{prf:ref}`thm-giordano-pestov`.
:::

The extreme amenability of the full group of the atomless part, assumed in
{prf:ref}`thm-pw-full-group-atomic-umf`, holds when the equivalence relation there is amenable
({prf:ref}`thm-giordano-pestov`); retaining the atoms exposes the order flows of the individual
atomic equivalence classes.

% history

In the notation of {prf:ref}`prop-pw-l0-umf`, the extreme amenability of the group of measurable
maps from the unit interval to the circle was proved by Glasner, whose proof appeared in 1998
(Theorems 1.2–1.3 of {cite}`Glasner1998`), and independently by Furstenberg and Weiss, who did
not publish it. Giordano and Pestov credit them also with the case of compact target groups. For
target groups that are locally compact and amenable the result is Pestov's of 2002
{cite:p}`Pestov2002`, and a proof is sketched by Giordano and Pestov (Theorem 2.20 of
{cite}`GiordanoPestov2007`), who asked whether local compactness is needed. Pestov and Schneider
showed in 2017 that it is not (Theorem 1.1 of {cite}`PestovSchneider2017`), and the proofs in
[](#sec-measurable-umf) use their theorem.

The groups of automorphisms of an atomless measure space, preserving the measure or only its
null sets, were shown to be extremely amenable by Giordano and Pestov in 2002 (Theorems 2.1 and
2.4 of {cite}`GiordanoPestov2002`), with fuller proofs in 2007 (Theorems 4.2 and 6.1 of
{cite}`GiordanoPestov2007`). The second paper also treats the full groups of ergodic amenable
equivalence relations (Theorem 5.7 of {cite}`GiordanoPestov2007`) and the isometry groups of
atomless $L^p$-spaces (Section 6.2 and Theorem 6.6 of {cite}`GiordanoPestov2007`). The
description of the isometries of $L^p$ was stated by Banach {cite:p}`Banach1932`; according to
Giordano and Pestov, the first available proof, of a more general result, is Lamperti's of 1958
{cite:p}`Lamperti1958`. For purely atomic measures the formula of {prf:ref}`thm-lupini-lp` was
stated by Pestov (Theorem 4.13 and Remark 4.14 of {cite}`PestovRemarks2002`). The contribution
of the atoms to the other formulas rests on the theorem of Glasner and Weiss on the infinite
symmetric group {cite:p}`GlasnerWeiss2002`.

The formulas that keep the atoms, and the results on topologies that combine convergence in
measure with evaluation at points, are taken from a preprint of Lupini of 2026, which has not
been refereed {cite:p}`LupiniPointwise2026`. Its proofs use the formula of Kechris and Sokić for
semidirect products with a compact normal subgroup (Proposition 6.1 of
{cite}`KechrisSokic2012`), the theorem of Ben Yaacov, Melleray, and Tsankov on metrizable
universal minimal flows (Theorem 1.1 of {cite}`BYMT2017`), and the invariance of the universal
minimal flow under dense completions, in the form given by Basso and Zucker (Fact 2.3 of
{cite}`BassoZucker2021`).
