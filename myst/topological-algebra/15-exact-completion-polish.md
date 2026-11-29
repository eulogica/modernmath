(sec-exact-completion-polish)=
# The exact completion of the category of Polish groups

The category $\mathbf{P}$ of all Polish groups and continuous homomorphisms is
not additive, but it is homological, and its exact completion as a regular
category ([](#sec-regular-categories)) is the category of groups with
a Polish cover and Borel-definable homomorphisms. For abelian groups this
recovers the description of the left heart of $\mathbf{PAb}$ in
{prf:ref}`thm-left-heart-pab`, by
{prf:ref}`prop-left-heart-exact-completion`. The results of this entry
are taken from the editor's preprint {cite}`LupiniExactCompletion2026`, read in
its version 1 (arXiv, 13 August 2026); it has not been refereed. In the
abelian case, where Solecki's characterisation of Polish subgroups is
available, the preprint relies on {cite}`Lupini2024Heart`; for arbitrary Polish
groups it replaces that characterisation by Brown's theorem on extensions of
Polish groups with a Borel section (Section 1 of {cite}`LupiniExactCompletion2026`).

:::{prf:definition} Group with a Polish cover
:label: def-group-polish-cover

Let $G$ be a Polish group. A subgroup $N$ of $G$ is a Polish subgroup
({prf:ref}`def-cc-polish-subgroup`) if and only if it carries a Polish
group topology for which the inclusion $N\to G$ is continuous; this topology
is unique ({prf:ref}`prop-cc-polish-subgroup-ranges`),
(Section 2.1 of {cite}`LupiniExactCompletion2026`). If $N$ is a normal
Polish subgroup, the quotient $G/N$ is a *group with a Polish cover*
(Section 2.1 of {cite}`LupiniExactCompletion2026`; Definition 3.1 of {cite}`BergfalkLupiniPanagiotopoulos2024a`). Then the action of
$G$ on $N$ by conjugation is continuous for the Polish topology of $N$, and the
coset equivalence relation $E^G_N$ is a Polish subgroup of $G\times G$
(Corollary 2.2 of {cite}`LupiniExactCompletion2026`). Let $G/N$ and $H/M$ be groups
with a Polish cover and $f\colon G/N\to H/M$ a homomorphism. A lift of $f$ is
a function $F\colon G\to H$ with $f(gN)=F(g)M$; the homomorphism $f$ is
*liftable*, *Borel-definable* or *continuously definable* if it
has a lift that is a continuous homomorphism, a Borel function or a
continuous function, and it is a *homomorphism with a Polish cover* if
its lifted graph $\{(g,h)\in G\times H:f(gN)=hM\}$ is a Polish subgroup of
$G\times H$ (Definition 4.5 of {cite}`LupiniExactCompletion2026`). We write
$\mathbf{PC}$ for the category of groups with a Polish cover and
Borel-definable homomorphisms (Section 4.6 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:proposition}
:label: prop-polish-groups-homological

The category $\mathbf{P}$ is regular and pointed, and its regular epimorphisms
are the continuous surjective homomorphisms
(Proposition 4.1 of {cite}`LupiniExactCompletion2026`). Its subobjects correspond to
the Polish subgroups, its equivalence relations to the groups with a Polish
cover, and its kernels to the closed normal subgroups; it satisfies the split
short five lemma, so it is a homological category
(Section 4.1 of {cite}`LupiniExactCompletion2026`). A short exact sequence of
$\mathbf{P}$ is a short exact sequence of groups $1\to N\to G\to H\to1$ whose
homomorphisms are continuous (Section 4.2 of {cite}`LupiniExactCompletion2026`).
The full subcategory $\mathbf{PAb}$ of abelian Polish groups is quasi-abelian
({prf:ref}`prop-polish-abelian-quasi-abelian`).
:::

:::{prf:proof}
The trivial group is a zero object, finite products carry the product
topology, and the equaliser of two continuous homomorphisms is a closed
subgroup, so $\mathbf{P}$ has finite limits. The kernel pair of a continuous
homomorphism $f\colon G\to H$ is the coset relation of the closed normal
subgroup $\ker(f)$, with coequaliser the quotient map $G\to G/\ker(f)$; if $f$
is surjective, the open mapping theorem identifies $H$ with $G/\ker(f)$
({prf:ref}`cor-open-mapping`), so $f$ is a regular epimorphism, while
coequalisers are quotient maps and hence surjective. The pull-back of a
surjective homomorphism along any continuous homomorphism is surjective, and
its domain is a closed subgroup of a product of Polish groups, hence Polish
(proof of Proposition 4.1 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:proposition}
:label: prop-borel-definable-polish-cover

For a homomorphism $\varphi\colon G/N\to H/M$ of groups with a Polish cover,
the following are equivalent (Proposition 4.6 of {cite}`LupiniExactCompletion2026`):

1. $\varphi$ is Borel-definable;
1. $\varphi$ is a homomorphism with a Polish cover;
1. there are a group with a Polish cover $Z/L$, a liftable homomorphism
   $\psi\colon Z/L\to H/M$ and a bijective liftable homomorphism
   $\rho\colon Z/L\to G/N$ that lifts to a surjective continuous homomorphism
   $Z\to G$, with $\varphi=\psi\circ\rho^{-1}$.

If $G$ is non-Archimedean, $\varphi$ is Borel-definable if and only if it is
continuously definable (Proposition 4.8 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:remark}
:label: rem-brown-polishability

The implication from (1) to (2) rests on a theorem that the preprint
attributes to Brown: if $1\to M\to P\to G\to1$ is an exact sequence of standard
Borel groups, with $M$ and $G$ Polish, and $P\to G$ has a Borel right inverse,
then $P$ has a unique Polish group topology inducing its Borel structure, for
which $M\to P$ is a topological embedding and $P\to G$ is continuous and open
(Theorem 4.4 of {cite}`LupiniExactCompletion2026`). Brown's paper was not read for
this entry. For abelian groups, {prf:ref}`prop-borel-definable-polish-cover`
generalises {prf:ref}`thm-borel-definable-graph`
(Section 4.4 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:theorem} Lupini
:label: thm-exact-completion-polish

There is an equivalence of categories
$\mathrm{Ex}(\mathbf{P})\simeq\mathbf{PC}$ that sends each Polish group $G$ to
the group with a Polish cover $G/\{1\}$
(Theorem 4.9 of {cite}`LupiniExactCompletion2026`). Consequently $\mathbf{PC}$ is an
exact homological category (Corollary 4.10 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:proof}
The objects of $\mathrm{Ex}(\mathbf{P})$, the equivalence relations of
$\mathbf{P}$, are the coset relations of normal Polish subgroups, that is, the
groups with a Polish cover. A morphism from $G/N$ to $H/M$ in
$\mathrm{Ex}(\mathbf{P})$ is a relation $T$ from $G$ to $H$ satisfying the
conditions of {prf:ref}`def-exact-completion`; it is a Polish subgroup
of $G\times H$, and the conditions say that it is the lifted graph of a unique
homomorphism $G/N\to H/M$. Conversely the lifted graph of a homomorphism is
such a relation as soon as it is a Polish subgroup, which happens exactly for
the Borel-definable homomorphisms
({prf:ref}`prop-borel-definable-polish-cover`), and composition of
relations corresponds to composition of homomorphisms
(proof of Theorem 4.9 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:theorem}
:label: thm-thick-subcategories-polish

The following full subcategories of $\mathbf{P}$ are thick
({prf:ref}`def-thick-subcategory-homological`): the abelian, the
non-Archimedean, the CLI, the locally compact, the compact, the locally compact
amenable, the solvable, the finite-dimensional locally compact, and the
elementary totally disconnected locally compact Polish groups; the real Lie
groups; the compact pro-$\mathcal{F}$ groups, for an extension-closed variety
$\mathcal{F}$ of finite groups; and the pro-Lie abelian, the compactly
generated locally compact abelian, the locally compact abelian topological
torsion, the locally compact abelian topological $p$-groups and the locally
compact abelian groups of finite ranks
(Section 2.2 and Proposition 4.2 of {cite}`LupiniExactCompletion2026`). The TSI
Polish groups, the non-Archimedean TSI Polish groups, the pro-Lie Polish
groups, the pro-Lie TSI Polish groups and the additive groups of separable real
Hilbert spaces form regular subcategories of $\mathbf{P}$ that are not thick;
for the last, the twisted Hilbert space of Kalton and Peck gives the
counterexample (Proposition 4.3 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:theorem} Lupini
:label: thm-exact-completion-thick

Let $\mathcal{S}$ be a thick subcategory of $\mathbf{P}$. An
$\mathcal{S}$-group with a Polish cover is a group with a Polish cover $G/N$
such that $G$ and $E^G_N$ are in $\mathcal{S}$, equivalently $G$ and $N$ are in
$\mathcal{S}$. The equivalence $\mathrm{Ex}(\mathbf{P})\simeq\mathbf{PC}$
restricts to an equivalence of $\mathrm{Ex}(\mathcal{S})$ with the full
subcategory of $\mathbf{PC}$ of the $\mathcal{S}$-groups with a Polish cover
(Section 4.7 and Theorem 4.11 of {cite}`LupiniExactCompletion2026`). More generally,
for a regular subcategory $\mathcal{S}$ of $\mathbf{P}$, the equivalence
restricts to an equivalence of $\mathrm{Ex}(\mathcal{S})$ with the category of
$\mathcal{S}$-groups with a Polish cover, those with $G$ and $E^G_N$ in
$\mathcal{S}$, and the Borel-definable homomorphisms
whose lifted graph, with its Polish group topology, is isomorphic to an object
of $\mathcal{S}$ (Definition 4.12 and Theorem 4.13 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:remark}
:label: rem-exact-completion-abelian

For $\mathcal{S}=\mathbf{PAb}$, and for the thick subcategories of
$\mathbf{PAb}$ listed in {prf:ref}`thm-thick-subcategories-polish`,
{prf:ref}`thm-exact-completion-thick` describes the same categories as
{prf:ref}`thm-left-heart-pab` and {prf:ref}`thm-left-heart-thick`, in agreement
with {prf:ref}`prop-left-heart-exact-completion`: the left heart of a
quasi-abelian category is its exact completion as a regular category. The
preprint also proves that a homomorphism $G/N\to H/M$ of groups with a Polish
cover with a Borel lift continuous on a neighbourhood of the identity has an
approximately multiplicative, locally continuous Borel lift, provided that $M$
has a basis of neighbourhoods of the identity that are closed for the
topology that $M$ inherits from $H$, as when
$M$ is locally compact (Theorem 5.2 and Corollary 5.3 of {cite}`LupiniExactCompletion2026`).
It deduces descriptions of the Borel-definable homomorphisms $G/N\to H/M$
when $G$ and $M$ are locally compact, and between groups with a real Lie
cover
(Corollaries 5.5 and 5.6 of {cite}`LupiniExactCompletion2026`), which extend
results of Lupini for abelian groups
(Corollaries 6.19 and 6.20 of {cite}`Lupini2024Heart`) to groups that are not
abelian.
:::
