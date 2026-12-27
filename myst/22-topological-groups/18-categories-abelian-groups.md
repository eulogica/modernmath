(sec-categories-abelian-groups)=
# Categories of abelian topological groups

Hausdorff abelian topological groups and continuous homomorphisms form an
additive category in which kernels are closed subgroups and cokernels are
quotients by the closure of the image. The Hausdorff, the locally compact, and the Polish
abelian groups form quasi-abelian categories that are not abelian, and many
classes of abelian Polish groups form thick subcategories of the last one. We
write $\mathbf{TAb}$ for the category of Hausdorff abelian topological groups,
$\mathbf{LCAb}$ for its full subcategory of locally compact groups,
$\mathbf{PAb}$ for the category of abelian Polish groups
([](#sec-abelian)), and $\mathbf{LCPAb}$ for that of locally compact
abelian Polish groups, all with the continuous homomorphisms as morphisms. The
left heart of $\mathbf{PAb}$ is the subject of
[](#sec-left-heart-polish).

:::{prf:proposition}
:label: prop-hausdorff-abelian-quasi-abelian

The categories $\mathbf{TAb}$ and $\mathbf{LCAb}$ are additive. A morphism
$f\colon A\to B$ of either has the kernel $f^{-1}(0)$, with the subspace
topology, and the cokernel $B\to B/\overline{f(A)}$, with the quotient
topology; so $f$ is monic if and only if it is injective, and epic if and only
if $f(A)$ is dense in $B$. The morphism $f$ is strict if and only if the
induced injective homomorphism $A/\ker(f)\to B$ is a homeomorphism onto a
closed subgroup of $B$; a monomorphism is strict if and only if it is a closed
map, and an epimorphism is strict if and only if it is open. Both categories
are quasi-abelian. The
strict morphisms of $\mathbf{LCAb}$ are elsewhere also called proper.
:::

:::{prf:example}
:label: ex-rationals-in-reals

The inclusion of $\mathbb{Q}$, with the discrete topology, in $\mathbb{R}$ is
monic and epic, but not an isomorphism, in $\mathbf{TAb}$ and in
$\mathbf{LCAb}$, and also in
$\mathbf{PAb}$ and in $\mathbf{LCPAb}$, since $\mathbb{Q}$ is a
countable discrete group. So none of these four categories is abelian.
:::

:::{prf:proof}
The inclusion is injective with dense image, so it is monic and epic by
{prf:ref}`prop-hausdorff-abelian-quasi-abelian`
and {prf:ref}`prop-polish-abelian-quasi-abelian`, and it is not a homeomorphism.
In an abelian category a monic and epic morphism $f$ is an isomorphism: its
kernel and its cokernel are zero, so its coimage and its image are the
identities of its source and of its target, and $f=\bar f$ is an isomorphism
because $f$ is strict ({prf:ref}`def-abelian-category`).
:::

:::{prf:proposition}
:label: prop-polish-abelian-quasi-abelian

The category $\mathbf{PAb}$ is quasi-abelian and has all countable limits.

1. The kernel of a morphism $\varphi\colon X\to Y$ is the closed subgroup
   $\{x\in X:\varphi(x)=0\}$, and its cokernel is the quotient of $Y$ by the
   closure of $\varphi(X)$. The kernels of $\mathbf{PAb}$ are the injective
   continuous homomorphisms with closed image, and its cokernels are the
   surjective continuous homomorphisms.
1. The push-out of $\varphi_0\colon X\to Y_0$ and $\varphi_1\colon X\to Y_1$
   is the quotient of $Y_0\oplus Y_1$ by the closure of
   $\{(-\varphi_0(x),\varphi_1(x)):x\in X\}$, and the pull-back of
   $\varphi_0\colon Y_0\to Z$ and $\varphi_1\colon Y_1\to Z$ is the closed
   subgroup $\{(y_0,y_1):\varphi_0(y_0)=\varphi_1(y_1)\}$ of $Y_0\oplus Y_1$.
1. The monomorphisms of $\mathbf{PAb}$ are the injective continuous
   homomorphisms and its epimorphisms are the continuous homomorphisms with
   dense image.
1. A morphism $\varphi\colon X\to Y$ is strict if and only if $\varphi(X)$
   is closed in $Y$; it is then open as a map onto $\varphi(X)$.

The first assertion and items (1) and (2) hold more generally for the Polish modules
over a Polish ring; here the ring is $\mathbb{Z}$. The forgetful functor from $\mathbf{PAb}$ to
the category of abelian groups is not finitely cocontinuous.
:::

:::{prf:proof}
We prove (4). By (1), $\ker(\varphi)$ is the inclusion of the closed subgroup
$K=\varphi^{-1}(0)$, so $\mathrm{coim}(\varphi)$ is the quotient map
$X\to X/K$, and $\mathrm{im}(\varphi)$ is the inclusion of the closed subgroup
$\overline{\varphi(X)}$ in $Y$; the morphism $\bar\varphi$ of
{prf:ref}`def-strict-morphism` is the injective homomorphism
$X/K\to\overline{\varphi(X)}$ induced by $\varphi$. If $\varphi$ is strict,
$\bar\varphi$ is surjective and $\varphi(X)$ is closed. Conversely, if
$\varphi(X)$ is closed, it is a Polish group
({prf:ref}`prop-closed-subgroups`), and $\varphi\colon X\to\varphi(X)$
is a continuous surjective homomorphism of Polish groups; so it is open and
$\bar\varphi$ is an isomorphism of topological groups
({prf:ref}`cor-open-mapping`).
:::

:::{prf:theorem}
:label: thm-thick-subcategories-pab

Each of the following full subcategories of $\mathbf{PAb}$ is thick
({prf:ref}`def-thick-subcategory`):

1. the non-Archimedean abelian Polish groups;
1. the locally compact abelian Polish groups;
1. the finite-dimensional locally compact abelian Polish groups;
1. the abelian real Lie groups;
1. the totally disconnected locally compact abelian Polish groups, which are
   the locally compact non-Archimedean ones;
1. the compactly generated abelian Polish groups, those with a compact
   generating set;
1. the locally compact abelian Polish groups that are topological torsion
   groups, that is, $\lim_{n\to\infty}n!x=0$ for every $x$;
1. for a prime $p$, the locally compact abelian Polish groups that are
   topological $p$-groups, that is, $\lim_{n\to\infty}p^nx=0$ for every $x$;
1. the locally compact abelian Polish groups of finite ranks, that is, the groups $A$ for which the
   real vector spaces $\mathrm{Hom}(A,\mathbb{R})$ and $\mathrm{Hom}(\mathbb{R},A)$ of continuous
   homomorphisms are finite-dimensional and, for every prime $p$, the endomorphism $x\mapsto px$ of
   $A$ is strict with finite kernel and cokernel;
1. the pro-Lie abelian Polish groups, the abelian Polish groups that are
   limits of inverse sequences of Lie groups.

The pro-Lie abelian Polish
groups that are topological $p$-groups, and those that are inverse limits of
countable torsion groups, form thick subcategories of the category of pro-Lie
abelian Polish groups.
:::

:::{prf:remark}
:label: rem-thick-subcategories-pab

The non-Archimedean abelian Polish groups are the inverse limits of inverse
sequences of countable discrete abelian groups ({prf:ref}`thm-abelian-non-archimedean`);
that an extension of non-Archimedean Polish groups is non-Archimedean is also
in {prf:ref}`prop-non-archimedean-closure`. The pro-Lie abelian Polish
groups contain the locally compact and the non-Archimedean abelian Polish
groups, and form the smallest class of abelian Polish groups that contains
both and is closed under extensions.
:::

:::{prf:theorem} Pontryagin duality as an equivalence
:label: thm-pontryagin-duality-equivalence

The assignments $G\mapsto\widehat G$ and $f\mapsto\hat f$, where
$\hat f(\chi)=\chi\circ f$, form a contravariant functor from $\mathbf{LCAb}$
to itself, and the maps $\omega_G\colon G\to\widehat{\widehat G}$ of
{prf:ref}`thm-pontryagin-van-kampen` form a natural isomorphism from the
identity functor of $\mathbf{LCAb}$ to the double dual functor. Hence:

1. duality is an equivalence of the opposite category of $\mathbf{LCAb}$
   with $\mathbf{LCAb}$, which is its own quasi-inverse;
1. it carries every short exact sequence $0\to A\to B\to C\to0$ of
   $\mathbf{LCAb}$ to a short exact sequence
   $0\to\widehat C\to\widehat B\to\widehat A\to0$, and strict morphisms to
   strict morphisms; a morphism $f$ has
   dense image if and only if $\hat f$ is injective, so duality exchanges
   epimorphisms and monomorphisms;
1. it restricts to an equivalence of the opposite category of
   $\mathbf{LCPAb}$ with $\mathbf{LCPAb}$, which exchanges the compact
   metrizable abelian groups with the countable discrete abelian groups.

:::

:::{prf:proof}
(1) Write $D$ for the duality functor, regarded as a functor from the opposite
category $\mathbf{LCAb}^{\mathrm{op}}$ to $\mathbf{LCAb}$. Both composites of
$D$ with its opposite functor send $G$ to $\widehat{\widehat G}$, and $\omega$
and its opposite are natural isomorphisms from the identity functors to these
composites, so $D$ and its opposite are quasi-inverse equivalences. (2) An
equivalence carries kernels to kernels and cokernels to cokernels; the kernels
of $\mathbf{LCAb}^{\mathrm{op}}$ are the cokernels of $\mathbf{LCAb}$, and
conversely. So $D$ carries kernel–cokernel pairs to kernel–cokernel pairs,
with the arrows reversed, and preserves images, coimages, and hence strictness.
(3) A Hausdorff locally compact group is Polish if and only if it is
metrizable and $\sigma$-compact ({prf:ref}`prop-lc-polish`), and
duality exchanges these two properties
({prf:ref}`prop-dual-group-properties`), so the dual of a locally
compact Polish group is Polish. Duality exchanges compact and discrete groups
({prf:ref}`cor-compact-discrete-duality`); a compact group is
$\sigma$-compact, so it is Polish if and only if it is metrizable, and a
discrete group, which is metrizable, is $\sigma$-compact if and only if it is
countable.
:::

:::{prf:proposition}
:label: prop-compact-discrete-abelian

Let $\mathbf{C}$ be the full subcategory of $\mathbf{PAb}$ of compact
metrizable abelian groups and $\mathbf{D}$ that of countable discrete abelian
groups.

1. $\mathbf{C}$ and $\mathbf{D}$ are thick subcategories of $\mathbf{PAb}$,
   every morphism between objects of $\mathbf{C}$, or of $\mathbf{D}$, is
   strict in $\mathbf{PAb}$, and $\mathbf{C}$ and $\mathbf{D}$ are abelian
   categories, equal to their left hearts.
1. Pontryagin duality restricts to an equivalence of the opposite category
   of $\mathbf{C}$ with $\mathbf{D}$, and of the opposite category of
   $\mathbf{D}$ with $\mathbf{C}$.
1. The countable free abelian groups are projective, and the countable
   divisible abelian groups are injective, in $\mathbf{D}$; their duals are
   injective, respectively projective, in $\mathbf{C}$. The category $\mathbf{D}$
   has enough projectives, and $\mathbf{C}$ has enough injectives.

:::

:::{prf:proof}
(1) Let $f\colon A\to B$ be a morphism of $\mathbf{C}$ (respectively,
$\mathbf{D}$). Its kernel in $\mathbf{PAb}$ is a closed subgroup of $A$, hence
compact (respectively, countable and discrete). The image $f(A)$ is compact
(respectively, a subgroup of a discrete group), hence closed, so the cokernel
$B/f(A)$ is compact (respectively, countable and discrete), and $f$ is strict
in $\mathbf{PAb}$ by {prf:ref}`prop-polish-abelian-quasi-abelian`(4).
If $0\to A\to B\to C\to0$ is a short exact sequence of $\mathbf{PAb}$, then by
{prf:ref}`prop-polish-abelian-quasi-abelian` we may take $A$ to be a
closed subgroup of $B$ and $C=B/A$. If $A$ and $B/A$ are compact, then so is $B$
({prf:ref}`prop-compact-sets-in-groups`). If $A$ and $B/A$ are countable
and discrete, then $B$ is a countable union of cosets of $A$, hence countable,
and a countable Polish group has an isolated point by the Baire category
theorem ({prf:ref}`thm-baire-category`), so it is discrete. By
{prf:ref}`lem-thick-subcategory-criterion`, $\mathbf{C}$ and $\mathbf{D}$ are
thick. Their kernels and cokernels are those of $\mathbf{PAb}$, so every
morphism is strict in them too, and they are abelian
({prf:ref}`def-abelian-category`); an abelian category is its own left
heart ({prf:ref}`rem-left-heart-abelian`). (2) is
{prf:ref}`thm-pontryagin-duality-equivalence`(3). (3) The short exact
sequences of $\mathbf{D}$ are short exact sequences of the category of
non-Archimedean abelian Polish groups, which is thick in $\mathbf{PAb}$
({prf:ref}`thm-thick-subcategories-pab`), and $\mathbf{D}$ is a full
subcategory of it; so the projective and injective objects of the latter that
lie in $\mathbf{D}$ are projective and injective in $\mathbf{D}$. The countable
free abelian groups are projective there, and the countable divisible
groups are injective there.
Every countable abelian group is a quotient of the free abelian group on its
elements, which is countable, so $\mathbf{D}$ has enough projectives. An
equivalence of $\mathbf{D}$ with the opposite of $\mathbf{C}$ exchanges
projective and injective objects and carries the first assertion to the
second.
:::

:::{prf:theorem}
:label: thm-projectives-injectives-pab

Let $\mathbb{Z}^{(\omega)}$ be the free abelian group of countable rank, with
the discrete topology, and let exponents $\alpha,\beta,\gamma\in\omega+1$
denote products of $\alpha$, $\beta$, or $\gamma$ copies.

1. In the category of pro-Lie abelian Polish groups, the projective objects
   are the groups isomorphic to
   $\mathbb{Z}^\alpha\oplus(\mathbb{Z}^{(\omega)})^\beta\oplus\mathbb{R}^\gamma$, and the injective objects
   are the groups isomorphic to $\mathbb{R}^\alpha\oplus\mathbb{T}^\beta$,
   equivalently the path-connected ones. This category has enough
   projectives and homological dimension $1$, but not enough injectives: no
   nonzero countable discrete divisible group is a closed subgroup of an
   injective object.
1. In the category of non-Archimedean abelian Polish groups, the projective
   objects are the groups isomorphic to
   $\mathbb{Z}^\alpha\oplus(\mathbb{Z}^{(\omega)})^\beta$, equivalently the
   groups $A$ with $\mathrm{Ext}(A,\mathbb{Z})=0$ and
   $\mathrm{Ext}(A,\mathbb{Z}^{(\omega)})=0$; the injective objects are
   the divisible groups with a basis of neighbourhoods of $0$ consisting of
   divisible subgroups, equivalently the products of countable divisible
   groups. This category has
   enough projectives and enough injectives, and homological dimension $1$.
1. The categories of pro-Lie abelian Polish groups that are topological
   $p$-groups, for a prime $p$, and of those that are inverse limits of
   countable torsion groups, have enough injectives and homological dimension
   $1$.

Here $\mathrm{Ext}(A,B)$ is the group of isomorphism classes of extensions of
$A$ by $B$; for objects of a thick subcategory it is the same whether it is
computed there or in $\mathbf{PAb}$.
:::

:::{prf:remark}
:label: rem-locally-compact-projectives

By contrast, the category of locally
compact abelian groups does not have
enough injective or projective objects. Its second $\mathrm{Ext}$
groups vanish,
$\mathbf{LCPAb}$ has homological dimension $1$, and the left heart of
$\mathbf{LCPAb}$ has no
nonzero injective objects. The functor
$\mathrm{Hom}$ on the category of pro-Lie abelian Polish groups has a total
right derived functor on bounded derived categories, and there is a derived functor of $\mathrm{Hom}$ from the bounded derived category
of locally compact abelian groups to that of Hausdorff abelian groups.
:::

% history

Moskowitz began the systematic homological algebra of locally compact abelian groups in a paper
of 1967 {cite:p}`Moskowitz1967`. The category is not abelian, and only the homomorphisms that
are open onto their images were admitted in exact sequences there. Moskowitz called them proper,
as Armacost did later {cite:p}`Armacost1981`; on $\mathbf{LCAb}$ they are the strict morphisms
of {prf:ref}`prop-hausdorff-abelian-quasi-abelian`. The paper showed that duality carries proper
exact sequences to proper exact sequences, and determined the injective and the projective
objects, of which there are not enough. In 1971 Fulp and Griffith studied the groups
$\mathrm{Ext}$ of locally compact abelian groups by means of extensions and proved that
$\mathrm{Ext}^2$ vanishes {cite:p}`FulpGriffith1971`.

The derived categories of such categories became available with the theory of quasi-abelian
categories of Schneiders {cite:p}`Schneiders1999`. Hoffmann and Spitzweck showed in 2007 that
the Hausdorff and the locally compact abelian groups form quasi-abelian categories, and
constructed the derived functor of $\mathrm{Hom}$ of {prf:ref}`rem-locally-compact-projectives`
{cite:p}`HoffmannSpitzweck2007`. The groups of finite ranks of
{prf:ref}`thm-thick-subcategories-pab` are theirs.

Lupini treated the category of abelian Polish groups in 2024, together with many of its thick
subcategories, in order to describe their left hearts {cite:p}`Lupini2024Heart`.
{prf:ref}`prop-polish-abelian-quasi-abelian` comes from this paper, where the first assertion
and items (1) and (2) are proved for the Polish modules over a Polish ring and (3) is observed
in the introduction. Items (1)–(9) of {prf:ref}`thm-thick-subcategories-pab` are the items (1),
(2), (3), (7), (8), (9), (10), (11), and (12) of Theorem 6.18 of {cite}`Lupini2024Heart` for the
ring $\mathbb{Z}$. Item (10) is due to Casarosa, Codenotti, and Lupini
{cite:p}`CasarosaCodenottiLupini2026`, whose paper on the pro-Lie abelian Polish groups also
contains {prf:ref}`thm-projectives-injectives-pab`. Its introduction records the results on
locally compact groups that are recalled in {prf:ref}`rem-locally-compact-projectives`; those on
$\mathbf{LCPAb}$ and its left heart are attributed there to a further work of Lupini (Section 1
of {cite}`CasarosaCodenottiLupini2026`).

The equivalence of {prf:ref}`thm-pontryagin-duality-equivalence` restates the duality theorem of
Pontryagin and van Kampen, whose history is told in [](#sec-pontryagin-duality); the functorial
statements are taken from the book of Außenhofer, Dikranjan, and Giordano Bruno
{cite:p}`AussenhoferDikranjanGiordanoBruno2022`.
