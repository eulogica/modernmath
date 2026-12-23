(sec-regular-categories)=
# Regular, exact, and homological categories

Regular categories and Barr-exact categories recapture the exactness
properties of abelian categories without additivity. A regular category has quotients
by the equivalence relations that come from morphisms; it is exact, or Barr-exact, when every
internal equivalence relation is of this kind; and the exact completion of a
regular category adds the missing quotients freely. Sets, groups, categories
of presheaves, and Grothendieck toposes are exact, and an additive category is
exact in this sense exactly when it is abelian. Homological categories, such
as the category of groups, also satisfy the short five lemma. The left heart
of [](#sec-quasi-abelian-categories) has an analogue for categories
that are not additive, such as the category of all Polish groups: for a
quasi-abelian category, the exact completion is the left heart
({prf:ref}`prop-left-heart-exact-completion`).

:::{prf:definition} Regular category
:label: def-regular-category

A *regular epimorphism* is a morphism that is the coequaliser of some pair
of parallel morphisms; it is then the coequaliser of its kernel pair, when
this exists. A category $\mathcal{C}$ is
*regular* if every morphism has a kernel pair, every kernel pair has a
coequaliser, and the pullback of a regular epimorphism along any morphism
exists and is a regular epimorphism. Often a regular category is also required to have finite limits. In a regular category every
morphism factors as $f=mq$ with $q$ a regular epimorphism and $m$ a
monomorphism, uniquely up to isomorphism,
and the factorisation is stable under pull-back. A functor between regular
categories is *regular*, or *exact*, if it
preserves finite limits and regular epimorphisms, and a *regular
subcategory* of a regular category $\mathcal{C}$ is a full subcategory that is
regular and whose inclusion functor is regular.
:::

:::{prf:example}
:label: ex-regular-categories

The categories of sets and of groups are regular, and so is every abelian
category, every functor category $\mathcal{C}^{\mathcal{D}}$ with
$\mathcal{C}$ regular and $\mathcal{D}$ small, every slice category of a
regular category, and every category in which every morphism is a
monomorphism, such as an ordered set or the category of fields. The category
of topological spaces is not regular, because quotient maps are not stable
under pullback, and the category of small categories is not regular.
:::

:::{prf:definition} Barr-exact category
:label: def-barr-exact-category

Let $\mathcal{C}$ be a category. A *relation* on an object $X$ is a pair
of morphisms $R\to X$ that is jointly monic, and it is an *equivalence
relation* (or congruence) if, for every object $T$, the induced relation on
$\mathcal{C}(T,X)$ is an equivalence relation. More generally, a
*relation* from $X$ to $Y$, in a category with finite limits, is a
subobject of $X\times Y$. The kernel pair of a morphism is an
equivalence relation; an equivalence relation is *effective* if it is the
kernel pair of some morphism. In a regular category this holds
exactly when the relation is the kernel pair of its coequaliser, because kernel pairs
have coequalisers there, and a morphism with that kernel pair factors through
the coequaliser. A regular category is *exact*, or Barr-exact, if
every equivalence relation in it is effective. An *exact
subcategory* of an exact category is a regular subcategory that is exact. Exact categories in this
sense are different from the Quillen-exact categories (compare {prf:ref}`def-exact-structure`).
:::

:::{prf:theorem}
:label: thm-abelian-additive-exact

The categories of sets and of groups, every abelian category, and every
category of set-valued functors on a small category are exact; so is every Grothendieck topos
({prf:ref}`prop-topos-properties`). The category of torsion-free
abelian groups is regular but not exact, and the category of Stone spaces
is regular but not exact. A category is abelian if and
only if it is additive and exact, if and only if it is non-empty, preadditive,
and exact.
:::

:::{prf:definition} Homological and semi-abelian categories
:label: def-homological-category

A category is *pointed* if it has an object that is both initial and
terminal. Consider, in a pointed category with pull-backs of split
epimorphisms, a commutative diagram formed by two split epimorphisms
$\alpha'\colon A'\to B$ and $\alpha\colon A\to B$ with chosen right inverses
$\beta'$ and $\beta$ and kernels $\kappa'\colon K\to A'$ and
$\kappa\colon K\to A$, and a morphism $\theta\colon A'\to A$ with
$\theta\kappa'=\kappa$, $\alpha\theta=\alpha'$, and $\theta\beta'=\beta$. The
category satisfies the *split short five lemma* if in every such diagram
$\theta$ is an isomorphism. A pointed category with pull-backs of split
epimorphisms is *protomodular*, or Bourn-protomodular, if and only if it
satisfies the split short five lemma, and a category is *homological* if
it is pointed, regular, and protomodular. The category of groups is protomodular,
and so is every abelian category. A pointed regular category
is homological if and only if the short five lemma holds in it. In a homological category a
*short exact sequence* $*\to K\xrightarrow{k}X\xrightarrow{p}Y\to*$ is a
pair $(k,p)$ in which $p$ is a regular epimorphism and $k$ is a kernel of $p$; equivalently, $k$ is a kernel
of $p$ and $p$ a cokernel of $k$. A category is *semi-abelian* if it is
pointed, exact, and protomodular and has binary coproducts; so an exact homological category
falls short of being semi-abelian only in that it need not have binary
coproducts. The varieties of
groups, of rings without unit, and of modules over a ring are semi-abelian,
and a category is abelian if and only if both it and its opposite are
semi-abelian.
:::

:::{prf:definition} Exact completion of a regular category
:label: def-exact-completion

Let $\mathcal{C}$ be a regular category. Its *exact completion*, or ex/reg
completion, is an exact category $\mathrm{Ex}(\mathcal{C})$ containing
$\mathcal{C}$ as a regular subcategory such that, for every regular functor $F$
from $\mathcal{C}$ to an exact category $\mathcal{E}$, there is a regular
functor $\hat F\colon\mathrm{Ex}(\mathcal{C})\to\mathcal{E}$, unique up to
isomorphism, whose restriction to $\mathcal{C}$ is isomorphic to $F$.
Explicitly, the objects of $\mathrm{Ex}(\mathcal{C})$ are the pairs $(X,R)$ of
an object $X$ of $\mathcal{C}$ and an equivalence relation $R$ on $X$; a
morphism $(X,R)\to(Y,S)$ is a relation $T$ from $X$ to $Y$ with
$$
TR=T=ST,\qquad R\leq T^\circ T,\qquad TT^\circ\leq S,
$$
where relations are composed by pull-back followed by regular image and
$T^\circ$ is the opposite relation; and $\mathcal{C}$ embeds by
$X\mapsto(X,\Delta_X)$, sending a morphism to its graph.
This construction describes the left
biadjoint of the inclusion of exact categories in regular categories, and the exact completion of a regular category is an idempotent process. Other exact completions, such as that
of a category with finite limits, need not agree with this one on a regular
category. If $\mathcal{C}$ is
homological, then $\mathrm{Ex}(\mathcal{C})$ is an exact homological category.
:::

:::{prf:definition} Thick subcategory of a homological category
:label: def-thick-subcategory-homological

Let $\mathcal{C}$ be a homological category. A *thick subcategory* of
$\mathcal{C}$ is a regular full subcategory $\mathcal{S}$ such that, for every
subobject $X$ of an object of $\mathcal{S}$ and every short exact sequence
$*\to K\to X\to Y\to*$ of $\mathcal{C}$, the object $X$ is isomorphic to an
object of $\mathcal{S}$ if and only if both $K$ and $Y$ are.
:::

:::{prf:proposition}
:label: prop-thick-exact-completion

Let $\mathcal{C}$ be a homological category and $\mathcal{S}$ a thick
subcategory of $\mathcal{C}$. The functor
$\mathrm{Ex}(\mathcal{S})\to\mathrm{Ex}(\mathcal{C})$ given by the universal
property of $\mathrm{Ex}(\mathcal{S})$ applied to the composite of the
inclusions $\mathcal{S}\to\mathcal{C}\to\mathrm{Ex}(\mathcal{C})$ is an
equivalence of $\mathrm{Ex}(\mathcal{S})$ with an exact subcategory of
$\mathrm{Ex}(\mathcal{C})$.
:::

:::{prf:proposition}
:label: prop-left-heart-exact-completion

A quasi-abelian category $\mathcal{A}$ is homological, and it is exact if and
only if it is abelian. The inclusion $\mathcal{A}\to\mathrm{LH}(\mathcal{A})$
is fully faithful and regular, its image is closed under subobjects, and every
object of $\mathrm{LH}(\mathcal{A})$ is a quotient of an object of
$\mathcal{A}$; by the recognition criterion for exact completions, the left
heart $\mathrm{LH}(\mathcal{A})$ is the exact completion
$\mathrm{Ex}(\mathcal{A})$ of $\mathcal{A}$ as a regular category.
:::

% history

Exact categories in the sense of this entry were defined by Barr {cite:p}`Barr1971`, who proved
with them an embedding theorem without additivity. By Barr's account the study was begun by
Tierney, who found that a category is abelian if and only if it is additive, has finite limits
and colimits, and has universally effective equivalence relations. Tierney did not publish this.
Barr (Section 3 of {cite}`Barr1971`) proved it in the form of
{prf:ref}`thm-abelian-additive-exact`, for a slightly weaker definition. In the same volume,
Grillet {cite:p}`Grillet1971` and Van Osdol {cite:p}`VanOsdol1971` studied sheaves with values
in regular categories, a notion that they formulated independently according to Johnstone
(Introduction of {cite}`Johnstone1977`). Borceux (Preface, pp. xi–xii of
{cite}`Borceux1994Vol2`) presents both notions as a way to keep the exactness properties of
abelian categories without additivity.

Protomodular categories were introduced by Bourn {cite:p}`Bourn1991`, and semi-abelian
categories by Janelidze, Márki, and Tholen {cite:p}`JanelidzeMarkiTholen2002`. Borceux and Bourn
(Preface and Chapter 4 of {cite}`BorceuxBourn2004`) chose the name homological for the pointed,
regular, and protomodular categories, because the usual lemmas of homological algebra hold in
them.

Carboni and Vitale (Section 2.3 of {cite}`CarboniVitale1998`) recall the exact completion of a
regular category, which to their knowledge appeared first in lecture notes of Lawvere of 1973 at
Perugia. They describe it by relations, as in {prf:ref}`def-exact-completion`, and compare it
with the completion of a category with weak finite limits.

The text on regular and exact categories follows Borceux {cite:p}`Borceux1994Vol2` and Barr
{cite:p}`Barr1971`, and that on homological categories follows Borceux and Bourn
{cite:p}`BorceuxBourn2004`. Borceux calls the regular functors exact. The warning that exact
categories have two meanings is also in the survey of Bühler (Section 1 of {cite}`Buhler2010`).
The regular subcategories, the thick subcategories, {prf:ref}`prop-thick-exact-completion`, and
{prf:ref}`prop-left-heart-exact-completion` are taken from Section 3 of a preprint of Lupini
{cite:p}`LupiniExactCompletion2026`, read in version 1 of 13 August 2026, which has not been
refereed. Regular categories have finite limits there. For
{prf:ref}`prop-left-heart-exact-completion` the preprint takes the properties of the inclusion
in the left heart from Henrard, Kvamme, van Roosmalen, and Wegner
{cite:p}`HenrardKvammeVanRoosmalenWegner2023`, and the recognition criterion from Carboni and
Vitale {cite:p}`CarboniVitale1998`.
