(sec-regular-categories)=
# Regular, exact and homological categories

Regular and exact categories, in the sense of Barr, recapture the exactness
properties of abelian categories without additivity
(Preface, pp. xi–xii of {cite}`Borceux1994Vol2`). A regular category has quotients
by the equivalence relations that come from morphisms; it is exact when every
internal equivalence relation is of this kind; and the exact completion of a
regular category adds the missing quotients freely. Sets, groups, categories
of presheaves and Grothendieck toposes are exact, and an additive category is
exact in this sense exactly when it is abelian. Homological categories, such
as the category of groups, also satisfy the short five lemma. The left heart
of [](#sec-quasi-abelian-categories) has an analogue for categories
that are not additive, such as the category of all Polish groups: for a
quasi-abelian category, the exact completion is the left heart
({prf:ref}`prop-left-heart-exact-completion`). Some of the statements
below are taken from Section 3 of Lupini's preprint
{cite}`LupiniExactCompletion2026`, read in its version 1 (arXiv, 13 August
2026), which has not been refereed; they are marked by citations of it.

:::{prf:definition} Regular category
:label: def-regular-category

A *regular epimorphism* is a morphism that is the coequaliser of some pair
of parallel morphisms; it is then the coequaliser of its kernel pair, when
this exists ((1.1) of {cite}`Barr1971`). A category $\mathcal{C}$ is
*regular* if every morphism has a kernel pair, every kernel pair has a
coequaliser, and the pullback of a regular epimorphism along any morphism
exists and is a regular epimorphism (Definition 2.1.1 of {cite}`Borceux1994Vol2`);
the regular categories with finite limits are those of
(Sections 3.1 and 3.3 and Definition 3.1 of {cite}`LupiniExactCompletion2026`),
and Barr's definition is ((1.3) of {cite}`Barr1971`). In a regular category every
morphism factors as $f=mq$ with $q$ a regular epimorphism and $m$ a
monomorphism, uniquely up to isomorphism (Theorem 2.1.3 of {cite}`Borceux1994Vol2`),
and the factorisation is stable under pull-back
(Section 3.3 of {cite}`LupiniExactCompletion2026`). A functor between regular
categories is *regular*, or *exact* in Borceux's terminology, if it
preserves finite limits and regular epimorphisms
(Definition 2.3.5 and Proposition 2.3.7 of {cite}`Borceux1994Vol2`; Section 3.9 of {cite}`LupiniExactCompletion2026`), and a *regular
subcategory* of a regular category $\mathcal{C}$ is a full subcategory that is
regular and whose inclusion functor is regular
(Definition 3.6 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:example}
:label: ex-regular-categories

The categories of sets and of groups are regular, and so is every abelian
category, every functor category $\mathcal{C}^{\mathcal{D}}$ with
$\mathcal{C}$ regular and $\mathcal{D}$ small, every slice category of a
regular category, and every category in which every morphism is a
monomorphism, such as an ordered set or the category of fields
(Examples 2.4.1–2.4.4 and 2.4.7–2.4.9 of {cite}`Borceux1994Vol2`). The category
of topological spaces is not regular, because quotient maps are not stable
under pullback, and the category of small categories is not regular
(Counterexamples 2.4.5 and 2.4.6 of {cite}`Borceux1994Vol2`).
:::

:::{prf:definition} Exact category in the sense of Barr
:label: def-barr-exact-category

Let $\mathcal{C}$ be a category. A *relation* on an object $X$ is a pair
of morphisms $R\to X$ that is jointly monic, and it is an *equivalence
relation* (or congruence) if, for every object $T$, the induced relation on
$\mathcal{C}(T,X)$ is an equivalence relation
(Definitions 2.5.1 and 2.5.2 of {cite}`Borceux1994Vol2`). More generally, a
*relation* from $X$ to $Y$, in a category with finite limits, is a
subobject of $X\times Y$ (Section 3.4 of {cite}`LupiniExactCompletion2026`; Definition 2.8.1 of {cite}`Borceux1994Vol2`). The kernel pair of a morphism is an
equivalence relation; an equivalence relation is *effective* if it is the
kernel pair of some morphism ((1.2) of {cite}`Barr1971`; Section 3.5 of {cite}`LupiniExactCompletion2026`). In a regular category this holds
exactly when the relation is the kernel pair of its coequaliser, which is
Borceux's definition (Definition 2.5.3 of {cite}`Borceux1994Vol2`): kernel pairs
have coequalisers there, and a morphism with that kernel pair factors through
the coequaliser. A regular category is *exact*, or Barr-exact, if
every equivalence relation in it is effective
(Definition 2.6.1 of {cite}`Borceux1994Vol2`; (1.3) of {cite}`Barr1971`; Sections 3.4 and 3.5 of {cite}`LupiniExactCompletion2026`). An *exact
subcategory* of an exact category is a regular subcategory that is exact
(Definition 3.7 of {cite}`LupiniExactCompletion2026`). Exact categories in this
sense are different from the exact categories of Quillen
(compare {prf:ref}`def-exact-structure`) (Section 1 of {cite}`Buhler2010`).
:::

:::{prf:theorem}
:label: thm-abelian-additive-exact

The categories of sets and of groups, every abelian category and every
category of set-valued functors on a small category are exact
(p. 105 of {cite}`Borceux1994Vol2`); so is every Grothendieck topos
({prf:ref}`prop-topos-properties`). The category of torsion-free
abelian groups is regular but not exact
(Counterexample 2.6.12 of {cite}`Borceux1994Vol2`), and the category of Stone spaces
is regular but not exact ((1.4) of {cite}`Barr1971`). A category is abelian if and
only if it is additive and exact, if and only if it is non-empty, preadditive
and exact (Theorem 2.6.11 of {cite}`Borceux1994Vol2`); Barr proves that a non-empty
additive exact category is abelian and attributes the theorem to Tierney
(Section 3, (3.1) of {cite}`Barr1971`).
:::

:::{prf:definition} Homological and semi-abelian categories
:label: def-homological-category

A category is *pointed* if it has an object that is both initial and
terminal. Consider, in a pointed category with pull-backs of split
epimorphisms, a commutative diagram formed by two split epimorphisms
$\alpha'\colon A'\to B$ and $\alpha\colon A\to B$ with chosen right inverses
$\beta'$ and $\beta$ and kernels $\kappa'\colon K\to A'$ and
$\kappa\colon K\to A$, and a morphism $\theta\colon A'\to A$ with
$\theta\kappa'=\kappa$, $\alpha\theta=\alpha'$ and $\theta\beta'=\beta$. The
category satisfies the *split short five lemma* if in every such diagram
$\theta$ is an isomorphism. A pointed category with pull-backs of split
epimorphisms is *protomodular* (in the sense of Bourn) if and only if it
satisfies the split short five lemma, and a category is *homological* if
it is pointed, regular and protomodular
(Section 3.7, Proposition 3.3 and Definitions 3.4 and 3.5 of {cite}`LupiniExactCompletion2026`; Definition 3.1.1, Proposition 3.1.2, Definition 3.1.3 and
Definition 4.1.1 of {cite}`BorceuxBourn2004`). The category of groups is protomodular,
and so is every abelian category (Section 3.8 of {cite}`LupiniExactCompletion2026`; Examples 3.1.4 and 3.1.5 of {cite}`BorceuxBourn2004`). A pointed regular category
is homological if and only if the short five lemma holds in it
(Theorem 4.1.10 of {cite}`BorceuxBourn2004`). In a homological category a
*short exact sequence* $*\to K\xrightarrow{k}X\xrightarrow{p}Y\to*$ is a
pair $(k,p)$ in which $p$ is a regular epimorphism and $k$ is a kernel of $p$
(Section 3.13 of {cite}`LupiniExactCompletion2026`); equivalently, $k$ is a kernel
of $p$ and $p$ a cokernel of $k$ (Definition 4.1.5 and
Lemma 4.1.6 of {cite}`BorceuxBourn2004`). A category is *semi-abelian* if it is
pointed, exact and protomodular and has binary coproducts
(Definition 5.1.1 of {cite}`BorceuxBourn2004`); so an exact homological category
falls short of being semi-abelian only in that it need not have binary
coproducts (Section 3.11 of {cite}`LupiniExactCompletion2026`). The varieties of
groups, of rings without unit and of modules over a ring are semi-abelian,
and a category is abelian if and only if both it and its opposite are
semi-abelian (Example 5.1.4 and Remark 5.1.11 of {cite}`BorceuxBourn2004`).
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
$X\mapsto(X,\Delta_X)$, sending a morphism to its graph
(Section 3.12 of {cite}`LupiniExactCompletion2026`; Section 2.3, Definition 11 and Proposition 12 of {cite}`CarboniVitale1998`).
Carboni and Vitale recall this construction, which describes the left
biadjoint of the inclusion of exact categories in regular categories, and
note that the exact completion of a regular category is an idempotent process
(Section 2.3 of {cite}`CarboniVitale1998`). Other exact completions, such as that
of a category with finite limits, need not agree with this one on a regular
category (Section 3.12 of {cite}`LupiniExactCompletion2026`). If $\mathcal{C}$ is
homological, then $\mathrm{Ex}(\mathcal{C})$ is an exact homological category
(Section 3.12 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:definition} Thick subcategory of a homological category
:label: def-thick-subcategory-homological

Let $\mathcal{C}$ be a homological category. A *thick subcategory* of
$\mathcal{C}$ is a regular full subcategory $\mathcal{S}$ such that, for every
subobject $X$ of an object of $\mathcal{S}$ and every short exact sequence
$*\to K\to X\to Y\to*$ of $\mathcal{C}$, the object $X$ is isomorphic to an
object of $\mathcal{S}$ if and only if both $K$ and $Y$ are
(Definition 3.8 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:proposition}
:label: prop-thick-exact-completion

Let $\mathcal{C}$ be a homological category and $\mathcal{S}$ a thick
subcategory of $\mathcal{C}$. The functor
$\mathrm{Ex}(\mathcal{S})\to\mathrm{Ex}(\mathcal{C})$ given by the universal
property of $\mathrm{Ex}(\mathcal{S})$ applied to the composite of the
inclusions $\mathcal{S}\to\mathcal{C}\to\mathrm{Ex}(\mathcal{C})$ is an
equivalence of $\mathrm{Ex}(\mathcal{S})$ with an exact subcategory of
$\mathrm{Ex}(\mathcal{C})$ (Proposition 3.9 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:proposition}
:label: prop-left-heart-exact-completion

A quasi-abelian category $\mathcal{A}$ is homological, and it is exact if and
only if it is abelian. The inclusion $\mathcal{A}\to\mathrm{LH}(\mathcal{A})$
is fully faithful and regular, its image is closed under subobjects, and every
object of $\mathrm{LH}(\mathcal{A})$ is a quotient of an object of
$\mathcal{A}$; by the recognition criterion for exact completions, the left
heart $\mathrm{LH}(\mathcal{A})$ is the exact completion
$\mathrm{Ex}(\mathcal{A})$ of $\mathcal{A}$ as a regular category
(Section 3.14 of {cite}`LupiniExactCompletion2026`). The preprint takes the
properties of the inclusion from Henrard, Kvamme, van Roosmalen and Wegner
and the recognition criterion from Carboni and Vitale.
:::
