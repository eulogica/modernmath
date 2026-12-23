(sec-properly-discontinuous-actions)=
# Properly discontinuous actions

A discrete group acts properly discontinuously on a space when only finitely
many of its elements move a given compact set so little that it still meets
another given compact set. On a locally compact Hausdorff space these are the
proper actions of the discrete group. Their stabilisers are finite, their orbit
spaces are locally compact and Hausdorff, and when they are free the projection
onto the orbit space is a covering map. The discrete subgroups of a Hausdorff
group act in this way by translations, on the group and, in the locally compact
case, on its quotients by compact subgroups; so the discrete subgroups of
$\mathrm{SL}_2(\mathbb{R})$, such as $\mathrm{SL}_2(\mathbb{Z})$, act properly
discontinuously on the upper half-plane.

In this entry a subset of a topological space is *compact* if each of its
open covers has a finite subcover, whether the space is Hausdorff or not, and a
space is locally compact if it is Hausdorff and each of its points has a compact
neighbourhood. For a group $\Gamma$ acting on a set $X$, $\gamma\in\Gamma$ and
$K\subseteq X$ we write $\gamma K=\{\gamma x:x\in K\}$, $\Gamma_x$ for the
stabiliser of $x\in X$, and $\Gamma\backslash X$ for the set of orbits.

:::{prf:definition} Proper actions
:label: def-proper-action

A continuous map $f\colon Y\to Z$ is *proper* if, for every topological
space $T$, the map $f\times\mathrm{id}_T\colon Y\times T\to Z\times T$ is closed
({prf:ref}`def-proper-map`). Let a topological group
$G$ act on a topological space $X$, and let the action $G\times X\to X$ be
continuous. The action is *proper* if the map
$$
G\times X\to X\times X,\qquad(g,x)\mapsto(x,gx),
$$
is proper.
:::

:::{prf:definition} Properly discontinuous actions
:label: def-properly-discontinuous-action

Let a group $\Gamma$ act on a topological space $X$ by homeomorphisms;
equivalently, $\Gamma$ with the discrete topology acts continuously on $X$. The
action is *properly discontinuous* if for all compact subsets $K$ and $L$
of $X$ the set
$$
\{\gamma\in\Gamma:\gamma K\cap L\neq\varnothing\}
$$
is finite. It is enough to know this when $K=L$, since
$\gamma K\cap L\subseteq\gamma(K\cup L)\cap(K\cup L)$.
:::

:::{prf:proposition} Proper actions of discrete groups
:label: prop-properly-discontinuous-proper

Let a group $\Gamma$ act by homeomorphisms on a locally compact space $X$. The
action is properly discontinuous if and only if it is proper for the discrete
topology of $\Gamma$.
:::

:::{prf:proof}
Let $\theta\colon\Gamma\times X\to X\times X$ be the map
$(\gamma,x)\mapsto(x,\gamma x)$. A continuous map of a Hausdorff space, such as
$\Gamma\times X$, into a locally compact space is
proper if and only if the inverse image of every compact set is compact. For compact subsets
$K$ and $L$ of $X$,
$$
\theta^{-1}(K\times L)=\bigcup_{\gamma\in F}\{\gamma\}\times(K\cap\gamma^{-1}L),
\qquad F=\{\gamma\in\Gamma:\gamma K\cap L\neq\varnothing\}.
$$
The projection of this set onto the discrete space $\Gamma$ is $F$, so $F$ is
finite if the set is compact; and if $F$ is finite, the set is a finite union of
compact sets. Every compact subset $C$ of $X\times X$ is contained in such a
product $K\times L$, and $\theta^{-1}(C)$ is closed in $\theta^{-1}(K\times L)$.
:::

The usage of the name varies. It is often used for the proper actions of
discrete groups, which are the same when $X$ is
locally compact, by {prf:ref}`prop-properly-discontinuous-proper`. It is
also used for the actions for which every point has a neighbourhood $U$ such that
$\gamma U$ meets $U$ for only finitely many $\gamma$; on a locally compact space the actions of
{prf:ref}`def-properly-discontinuous-action` have this property.

:::{prf:proposition} Stabilisers and small neighbourhoods
:label: prop-properly-discontinuous-stabilisers

Let a group $\Gamma$ act properly discontinuously on a topological space $X$.
Then the stabiliser $\Gamma_x$ of every $x\in X$ is finite. If $X$ is locally
compact, every $x\in X$ has a neighbourhood $U$ such that
$\gamma U\cap U=\varnothing$ for every $\gamma\in\Gamma\setminus\Gamma_x$.
:::

:::{prf:proof}
The set $\{x\}$ is compact, and $\Gamma_x$ is the set of the $\gamma$ with
$\gamma\{x\}\cap\{x\}\neq\varnothing$. Let $X$ be locally compact, $K$ a compact
neighbourhood of $x$, and $F$ the finite set of the
$\gamma\in\Gamma\setminus\Gamma_x$ with $\gamma K\cap K\neq\varnothing$. For
$\gamma\in F$ there are disjoint neighbourhoods $V_\gamma$ of $\gamma x$ and
$W_\gamma$ of $x$. Then
$U=K\cap\bigcap_{\gamma\in F}(\gamma^{-1}V_\gamma\cap W_\gamma)$ is a
neighbourhood of $x$. If $\gamma\in F$, then $\gamma U\subseteq V_\gamma$ and
$U\subseteq W_\gamma$ are disjoint; if $\gamma\notin F\cup\Gamma_x$, then
$\gamma U\cap U\subseteq\gamma K\cap K=\varnothing$.
:::

:::{prf:proposition} Orbit spaces
:label: prop-properly-discontinuous-quotient

Let a group $\Gamma$ act by homeomorphisms on a topological space $X$, and give
$\Gamma\backslash X$ the quotient topology.

1. The projection $p\colon X\to\Gamma\backslash X$ is continuous, open, and
   surjective. If $X$ has a countable basis of open sets, so does
   $\Gamma\backslash X$.
1. If $X$ is locally compact and the action is properly discontinuous, then
   $\Gamma\backslash X$ is Hausdorff and locally compact.
:::

:::{prf:proof}
(i) If $U\subseteq X$ is open, then $p^{-1}(p(U))=\bigcup_{\gamma}\gamma U$ is
open, so $p(U)$ is open. The images under $p$ of the sets of a basis of $X$ form
a basis of $\Gamma\backslash X$.
(ii) Let $x,y\in X$ have different orbits, let $K$ and $L$ be compact
neighbourhoods of $x$ and $y$, and let $F$ be the finite set of the
$\gamma\in\Gamma$ with $\gamma K\cap L\neq\varnothing$. For $\gamma\in F$ there
are disjoint neighbourhoods $V_\gamma$ of $\gamma x$ and $W_\gamma$ of $y$. Then
$U=K\cap\bigcap_{\gamma\in F}\gamma^{-1}V_\gamma$ and
$W=L\cap\bigcap_{\gamma\in F}W_\gamma$ are neighbourhoods of $x$ and $y$ with
$\gamma U\cap W=\varnothing$ for every $\gamma\in\Gamma$. So $p(U)$ and $p(W)$
are disjoint, and they are neighbourhoods of $p(x)$ and $p(y)$, since $p$ is
open. Finally, $p(K)$ is a compact neighbourhood of $p(x)$.
:::

:::{prf:proposition} Subgroups
:label: prop-properly-discontinuous-subgroups

Let a group $\Gamma$ act by homeomorphisms on a topological space $X$, and let
$\Delta$ and $\Delta'$ be subgroups of $\Gamma$.

1. If $\Delta'$ acts properly discontinuously on $X$ and
   $\Delta\subseteq\Delta'$, then $\Delta$ acts properly discontinuously on $X$.
1. If $\Delta\subseteq\Delta'$ has finite index in $\Delta'$, then $\Delta$
   acts properly discontinuously on $X$ if and only if $\Delta'$ does.
1. If $\Delta$ and $\Delta'$ are commensurable, that is, $\Delta\cap\Delta'$
   has finite index in $\Delta$ and in $\Delta'$, then $\Delta$ acts properly
   discontinuously on $X$ if and only if $\Delta'$ does.
:::

:::{prf:proof}
(i) is clear. (ii) Let $\Delta$ act properly discontinuously and
$\Delta'=\Delta t_1\cup\dots\cup\Delta t_m$. Let $K$ and $L$ be compact. If
$\gamma=\delta t_i$ with $\delta\in\Delta$ and $\gamma K\cap L\neq\varnothing$,
then $\delta(t_iK)\cap L\neq\varnothing$; since $t_iK$ is compact, for each $i$
there are finitely many such $\delta$. The converse is (i). (iii) follows from
(ii), applied to the inclusions of $\Delta\cap\Delta'$ in $\Delta$ and in
$\Delta'$.
:::

(sec-discrete-subgroup-actions)=
## Discrete subgroups

:::{prf:proposition} Translations by a discrete subgroup
:label: prop-discrete-subgroup-translations

Let $G$ be a Hausdorff topological group and $\Gamma$ a discrete subgroup of
$G$. Then $\Gamma\cap K$ is finite for every compact subset $K$ of $G$, and
$\Gamma$ acts properly discontinuously on $G$ by left translations,
$(\gamma,x)\mapsto\gamma x$, and by right translations,
$(\gamma,x)\mapsto x\gamma^{-1}$.
:::

:::{prf:proof}
The subgroup $\Gamma$ is closed ({prf:ref}`prop-open-subgroups`(iv)), so
$\Gamma\cap K$ is a closed subset of $K$, hence compact, and it is discrete; so
it is finite. If $K$ and $L$ are compact and $\gamma K\cap L\neq\varnothing$,
then $\gamma\in LK^{-1}$, and if $K\gamma^{-1}\cap L\neq\varnothing$, then
$\gamma\in L^{-1}K$. The sets $LK^{-1}$ and $L^{-1}K$ are compact, as continuous
images of $L\times K$.
:::

:::{prf:theorem} Discrete subgroups and homogeneous spaces
:label: thm-discrete-subgroups-homogeneous

Let $G$ be a locally compact group, $K$ a compact subgroup, and $\Gamma$ a
subgroup of $G$. Then $\Gamma$ is discrete if and only if $\Gamma$ acts properly
discontinuously on the space $G/K$ by left translations. One implication is a
case of a more general fact: the closed subgroups of $G$ act properly on $G/K$.
:::

:::{prf:proof}
Let $\pi\colon G\to G/K$ be the canonical projection, which is continuous and
open ({prf:ref}`prop-quotient-groups`), and let $C$ be a compact
neighbourhood of $e_G$. Suppose that $\Gamma$ is discrete, and let $L$ and $L'$ be
compact subsets of $G/K$. The sets $\pi(xC)$, for $x\in G$, are neighbourhoods of
the points $\pi(x)$, so finitely many of them cover $L\cup L'$; let $D$ be the
union of the corresponding sets $xC$, a compact set with
$L\cup L'\subseteq\pi(D)$. If $\gamma L\cap L'\neq\varnothing$, then
$\gamma\pi(D)\cap\pi(D)\neq\varnothing$, so $\gamma DK\cap DK\neq\varnothing$. The
set $DK$ is compact ({prf:ref}`prop-compact-sets-in-groups`(i)), and
$\Gamma$ acts properly discontinuously on $G$ by left translations
({prf:ref}`prop-discrete-subgroup-translations`), so there are finitely
many such $\gamma$.

Conversely, suppose that $\Gamma$ acts properly discontinuously on $G/K$. If
$\gamma\in\Gamma\cap C$, then $\gamma\pi(e_G)=\pi(\gamma)$ lies in
$\gamma\pi(C)\cap\pi(C)$, and $\pi(C)$ is compact; so $\Gamma\cap C$ is finite.
Since $G$ is Hausdorff, $e_G$ has a neighbourhood in $C$ that contains no other
point of this finite set, so $\{e_G\}$ is open in $\Gamma$, and $\Gamma$ is
discrete ({prf:ref}`prop-translations`).
:::

:::{prf:proposition} The upper half-plane
:label: prop-discrete-subgroups-half-plane

The group $\mathrm{SL}_2(\mathbb{R})$ acts continuously on the upper half-plane
$\mathbb{H}=\{z\in\mathbb{C}:\operatorname{Im}z>0\}$ by
$$
gz=\frac{az+b}{cz+d},\qquad g=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
$$
Every discrete subgroup of $\mathrm{SL}_2(\mathbb{R})$ acts properly
discontinuously on $\mathbb{H}$. In particular, so do
$\mathrm{SL}_2(\mathbb{Z})$ and every subgroup of
$\mathrm{SL}_2(\mathbb{R})$ commensurable with it.
:::

:::{prf:proof}
For $z\in\mathbb{H}$ one has $\operatorname{Im}(gz)=\operatorname{Im}(z)/|cz+d|^2$,
and the formula defines an action of $\mathrm{SL}_2(\mathbb{R})$ on $\mathbb{H}$,
which is continuous, since $cz+d\neq0$. The stabiliser of $i$ is
$\mathrm{SO}_2(\mathbb{R})=\{g\in\mathrm{SL}_2(\mathbb{R}):g^{\mathsf{T}}g=1\}$, which is
closed and bounded in $\mathrm{M}_2(\mathbb{R})$, hence compact. For $x+iy\in\mathbb{H}$
let
$$
s(x+iy)=\begin{pmatrix}\sqrt{y}&x/\sqrt{y}\\0&1/\sqrt{y}\end{pmatrix}\in\mathrm{SL}_2(\mathbb{R});
$$
then $s(x+iy)\,i=x+iy$, and $s$ is continuous. So the map $g\,\mathrm{SO}_2(\mathbb{R})\mapsto gi$
of $\mathrm{SL}_2(\mathbb{R})/\mathrm{SO}_2(\mathbb{R})$ into $\mathbb{H}$ is a continuous
bijection, whose inverse, the composite of $s$ and the canonical projection, is
continuous; and it commutes with the actions of $\mathrm{SL}_2(\mathbb{R})$. The
group $\mathrm{SL}_2(\mathbb{R})$ is locally compact, so
{prf:ref}`thm-discrete-subgroups-homogeneous` gives the assertion on discrete
subgroups. The subgroup $\mathrm{SL}_2(\mathbb{Z})$ is discrete
({prf:ref}`ex-matrix-groups`(iii)), and
{prf:ref}`prop-properly-discontinuous-subgroups`(iii) applies to the
subgroups commensurable with it.
:::

By the same argument and the converse in
{prf:ref}`thm-discrete-subgroups-homogeneous`, a subgroup of
$\mathrm{SL}_2(\mathbb{R})$ that acts properly discontinuously on $\mathbb{H}$ is
discrete. For every discrete subgroup $\Gamma$, the orbit space
$\Gamma\backslash\mathbb{H}$ is Hausdorff and locally compact, by
{prf:ref}`prop-properly-discontinuous-quotient`.

(sec-covering-actions)=
## Free actions and covering maps

:::{prf:definition} Covering maps
:label: def-covering-map

A continuous map $p\colon Y\to Z$ of topological spaces is a *covering map*
if every point of $Z$ has an open neighbourhood $W$ such that $p^{-1}(W)$ is the
union of a family, possibly empty, of pairwise disjoint open subsets of $Y$, each
of which $p$ maps homeomorphically onto $W$.
:::

:::{prf:theorem} Free properly discontinuous actions
:label: thm-properly-discontinuous-covering

Let a group $\Gamma$ act freely and properly discontinuously on a locally compact
space $X$. Then every point of $X$ has an open neighbourhood $U$ whose translates
$\gamma U$, for $\gamma\in\Gamma$, are pairwise disjoint, and the projection
$X\to\Gamma\backslash X$ is a covering map.
:::

:::{prf:proof}
All the stabilisers are trivial, so by
{prf:ref}`prop-properly-discontinuous-stabilisers` every point of $X$ has
an open neighbourhood $U$ with $\gamma U\cap U=\varnothing$ for every
$\gamma\neq e_\Gamma$. Then the translates of $U$ are pairwise disjoint. Let
$p\colon X\to\Gamma\backslash X$ be the projection and $W=p(U)$, which is open, since $p$
is open ({prf:ref}`prop-properly-discontinuous-quotient`(i)). The inverse
image of $W$ is the union of the sets $\gamma U$, and the restriction of $p$ to
$\gamma U$ is continuous, open, injective, and onto $W$, so it is a homeomorphism
onto $W$.
:::

:::{prf:proposition} Quotients by discrete subgroups
:label: prop-discrete-subgroup-covering

Let $G$ be a topological group, not necessarily Hausdorff, and $\Gamma$ a discrete
subgroup of $G$. Then the canonical projection of $G$ onto the space $G/\Gamma$ of
left cosets is a covering map.
:::

:::{prf:proof}
Since $\Gamma$ is discrete, $e_G$ has a neighbourhood that contains no other
element of $\Gamma$, so there is an open neighbourhood $V$ of $e_G$ with
$V^{-1}V\cap\Gamma=\{e_G\}$. Let $x\in G$, and let $\pi\colon G\to G/\Gamma$ be the
projection, which is continuous and open
({prf:ref}`prop-quotient-groups`). The inverse image of the open
neighbourhood $\pi(xV)$ of $\pi(x)$ is the union of the open sets $xV\gamma$ with
$\gamma\in\Gamma$. If $xv\gamma=xv'\gamma'$ with $v,v'\in V$ and
$\gamma,\gamma'\in\Gamma$, then $v'^{-1}v=\gamma'\gamma^{-1}\in V^{-1}V\cap\Gamma$,
so $\gamma=\gamma'$ and $v=v'$; hence these sets are pairwise disjoint. If
$\pi(xv\gamma)=\pi(xv'\gamma)$, then $v'^{-1}v\in\Gamma$, so $v=v'$; hence $\pi$ is
injective on $xV\gamma$, and it maps $xV\gamma$ homeomorphically onto $\pi(xV)$.
:::

For instance, the projection of $\mathbb{R}$ onto the circle group
$\mathbb{R}/\mathbb{Z}$ is a covering map, and so is that of
$\mathrm{SL}_n(\mathbb{R})$ onto
$\mathrm{SL}_n(\mathbb{R})/\mathrm{SL}_n(\mathbb{Z})$
({prf:ref}`ex-matrix-groups`).

% history

In 1881 and 1882 Poincaré divided the groups of linear substitutions $z\mapsto(az+b)/(cz+d)$ of
a complex variable into continuous ones and discontinuous ones, which contain no substitutions
arbitrarily close to the identity. The discontinuous groups of substitutions with real
coefficients were called Fuchsian. In the memoir of 1882 they appear as groups of motions of the
half-plane, in the sense of non-Euclidean geometry {cite:p}`Poincare1882`. These are the groups
of {prf:ref}`prop-discrete-subgroups-half-plane`.

Free actions came from the study of the spaces of constant curvature. In 1893 Killing reduced
the determination of the manifolds that are now called Clifford–Klein space forms to that of the
discontinuous groups of motions without fixed points of Euclidean, hyperbolic, and spherical
space {cite:p}`Killing1893`. Hopf gave a new account of this in 1925, by means of the universal
covering space of a manifold and the group of its covering transformations {cite:p}`Hopf1925`.
The relation between free actions and covering maps used there is the subject of
{prf:ref}`thm-properly-discontinuous-covering`.

Proper actions of topological groups, which contain the properly discontinuous ones as the case
of a discrete group, were defined by Bourbaki, in the edition of 1960 of the chapter on
topological groups {cite:p}`Bourbaki1960Topologie`, and in a stronger form by Palais in 1961,
for the proof that slices exist for actions of Lie groups that are not compact
{cite:p}`Palais1961`.

The text follows Section 4 of Chapter III of the treatise of Bourbaki {cite:p}`Bourbaki1989`, in
the case of discrete groups. That section also shows that a closed subgroup of a topological
group acts properly on the group by translations (Chapter III, §4, no. 1, Example 1 of
{cite}`Bourbaki1989`). For the stabilisers and for free actions see also the book of tom Dieck
(Section I.3 of {cite}`tomDieck1987`), for covering maps the book of Hatcher (Section 1.3 of
{cite}`Hatcher2002`), and for the action of the modular group on the half-plane (Proposition
2.1.1 of {cite}`DiamondShurman2005`).

The sources use the name in different senses. Tom Dieck records it for the proper actions of
discrete groups (Section I.3 of {cite}`tomDieck1987`). Hatcher records it for the actions for
which every point has a neighbourhood that meets only finitely many of its translates (Section
1.3 of {cite}`Hatcher2002`). Kapovich compared the definitions in use, in particular for spaces
that are not locally compact {cite:p}`Kapovich2024`.

% formalisation-note

Most statements of this entry are
formalised in Mathlib, in the files
`Mathlib/Topology/Algebra/ConstMulAction.lean` (Alex Kontorovich and
Heather Macbeth), `Mathlib/Topology/Algebra/Group/Subgroup.lean`
(Johannes Hölzl, Mario Carneiro, and Patrick Massot),
`Mathlib/Topology/Algebra/OpenSubgroup.lean` (Johan Commelin, Nailin Guan,
Yi Song, and Xuchun Li),
`Mathlib/Topology/Algebra/ProperAction/Basic.lean` (Anatole Dedecker,
Etienne Marion, Florestan Martin-Baillon, and Vincent Guirardel),
`Mathlib/Topology/Algebra/ProperAction/CompactlyGenerated.lean` (Etienne
Marion), `Mathlib/Topology/Covering/Basic.lean` (Thomas Browning),
`Mathlib/Topology/Covering/Quotient.lean` (Junyan Xu), and
`Mathlib/Topology/Algebra/Group/DiscontinuousSubgroup.lean`,
`Mathlib/Analysis/Complex/UpperHalfPlane/ProperAction.lean`, and
`Mathlib/NumberTheory/ModularForms/ProperlyDiscontinuous.lean` (David
Loeffler).
