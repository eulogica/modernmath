(sec-regular-categories)=
# Regular, exact and homological categories

The left heart has an analogue for categories that are not additive, such as
the category of all Polish groups. A regular category has quotients by the
equivalence relations that come from morphisms; it is exact, in the sense of
Barr, when every internal equivalence relation is of this kind; and the exact
completion of a regular category adds the missing quotients freely. For a
quasi-abelian category the exact completion is the left heart
({prf:ref}`prop-left-heart-exact-completion`). This entry recalls these
notions as they are set out in Section 3 of the editor's preprint
{cite}`LupiniExactCompletion2026`, read in its version 1 (arXiv, 13 August
2026), which recalls them in turn from Gran's introduction to regular
categories, from Carboni and Vitale and from Borceux and Bourn; those works
were not read for this entry. The preprint has not been refereed. Like the
notions of [](#sec-quasi-abelian-categories), these belong to the part
Category theory.

:::{prf:definition} Regular category
:label: def-regular-category

Let $\mathcal{C}$ be a category with finite limits. The *kernel pair* of a
morphism $f\colon D\to C$ is the pull-back $D\times_CD$ of $f$ along itself,
with its two projections to $D$. A *regular epimorphism* is a morphism
that is the coequaliser of some pair of parallel morphisms; it is then the
coequaliser of its kernel pair. The category $\mathcal{C}$ is *regular*
if the kernel pair of every morphism has a coequaliser and the pull-back of a
regular epimorphism along any morphism is a regular epimorphism. In a regular
category every morphism factors as $f=mq$ with $q$ a regular epimorphism and
$m$ a monomorphism, essentially uniquely and in a way stable under pull-back
(Sections 3.1 and 3.3 and Definition 3.1 of {cite}`LupiniExactCompletion2026`). A
functor between regular categories is *regular* if it preserves finite
limits and regular epimorphisms, and a *regular subcategory* of a regular
category $\mathcal{C}$ is a full subcategory that is regular and whose
inclusion functor is regular
(Section 3.9 and Definition 3.6 of {cite}`LupiniExactCompletion2026`).
:::

:::{prf:definition} Exact category in the sense of Barr
:label: def-barr-exact-category

Let $\mathcal{C}$ be a category with finite limits. A *relation* from $X$
to $Y$ in $\mathcal{C}$ is a subobject $R$ of $X\times Y$, that is, a pair of
morphisms $R\to X$ and $R\to Y$ that are jointly monic; a relation on $X$ is
an *equivalence relation* (or congruence) if it is reflexive, symmetric
and transitive in the sense of internal relations. The kernel pair of a
morphism is an equivalence relation; an equivalence relation is
*effective* if it is the kernel pair of some morphism. A regular category
is *exact*, or Barr-exact, if every equivalence relation in it is
effective (Sections 3.4 and 3.5 of {cite}`LupiniExactCompletion2026`). An
*exact subcategory* of an exact category is a regular subcategory that is
exact (Definition 3.7 of {cite}`LupiniExactCompletion2026`). Exact categories in
this sense are different from the exact categories of Quillen
(Section 1 of {cite}`LupiniExactCompletion2026`; {cite}`Buhler2010`).
:::

:::{prf:definition} Homological category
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
(Section 3.7, Proposition 3.3 and Definitions 3.4 and 3.5 of {cite}`LupiniExactCompletion2026`).
The category of groups is protomodular, and so is every abelian category
(Section 3.8 of {cite}`LupiniExactCompletion2026`). In a homological category a
*short exact sequence* $*\to K\xrightarrow{k}X\xrightarrow{p}Y\to*$ is a
pair $(k,p)$ in which $p$ is a regular epimorphism and $k$ is a kernel of $p$
(Section 3.13 of {cite}`LupiniExactCompletion2026`). An exact homological category
falls short of being semi-abelian only in that it need not have binary
coproducts (Section 3.11 of {cite}`LupiniExactCompletion2026`).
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
(Section 3.12 of {cite}`LupiniExactCompletion2026`). Other exact completions, such
as that of a category with finite limits, need not agree with this one on a
regular category (Section 3.12 of {cite}`LupiniExactCompletion2026`). If
$\mathcal{C}$ is homological, then $\mathrm{Ex}(\mathcal{C})$ is an exact
homological category (Section 3.12 of {cite}`LupiniExactCompletion2026`).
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
