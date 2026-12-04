(sec-constructing-limits)=
# Constructing and preserving limits

All limits can be built from products and equalisers, and all finite limits
from pullbacks and a terminal object. Limits in functor categories are
computed objectwise, representable functors preserve limits, and in the
category of sets filtered colimits commute with finite limits. A functor
*preserves*, *reflects* or *creates* limits according to how
it transports limit cones.

:::{prf:theorem}
:label: thm-limits-products-equalisers

The limit of a diagram $F\colon\mathcal{J}\to\mathcal{C}$ is an equaliser of
a pair of morphisms
$$
\prod_{j\in\mathrm{ob}\,\mathcal{J}}Fj\rightrightarrows
\prod_{f\in\mathrm{mor}\,\mathcal{J}}F(\mathrm{cod}\,f),
$$
whose components at $f$ are the projection to $F(\mathrm{cod}\,f)$ and the
composite of the projection to $F(\mathrm{dom}\,f)$ with $Ff$, whenever these
products and this equaliser exist. In particular, a category with all
products and equalisers is complete, and dually a category with all
coproducts and coequalisers is cocomplete (Theorems 3.2.13
and 3.4.12 of {cite}`Riehl2016`). Similarly, a category with pullbacks and a terminal
object has all finite limits, binary products being pullbacks over the
terminal object and the equaliser of $f,g\colon A\to B$ being the pullback of
$(1_B,1_B)\colon B\to B\times B$ along $(f,g)$; dually for pushouts and an
initial object (Lemmas 3.4.16 and 3.4.17 and Theorem 3.4.18 of {cite}`Riehl2016`).
:::

:::{prf:proof}
In $\mathbf{Set}$, an element of the product $\prod_jFj$ is a family $(x_j)$,
and it is equalised by the two morphisms exactly when $Ff(x_{\mathrm{dom}\,f})=
x_{\mathrm{cod}\,f}$ for all $f$, that is, when it is a cone with summit a
point; so the equaliser is the limit of {prf:ref}`ex-limits`
(Theorem 3.2.13 of {cite}`Riehl2016`). In general, apply $\mathcal{C}(X,-)$: by
{prf:ref}`thm-limits-representable` it turns the products and the
equaliser in $\mathcal{C}$ into the corresponding diagram of sets, whose
equaliser is $\lim_j\mathcal{C}(X,Fj)$, the set of cones over $F$ with summit
$X$; so the equaliser in $\mathcal{C}$ represents the cones over $F$
(dual of the proof of Theorem 3.4.12 of {cite}`Riehl2016`).
:::

:::{prf:definition} Preservation, reflection and creation of limits
:label: def-preserve-reflect-create

A functor $F\colon\mathcal{C}\to\mathcal{D}$ *preserves* the limits of a
class of diagrams $K$ if it sends every limit cone over $K$ to a limit cone
over $FK$; it *reflects* them if every cone over $K$ whose image is a
limit cone over $FK$ is a limit cone; and it *creates* them if, whenever
$FK$ has a limit, some limit cone over $FK$ lifts to a limit cone over $K$,
and $F$ reflects these limits. The same terms are used for colimits
(Definition 3.3.1 of {cite}`Riehl2016`). A functor is *continuous*
(respectively, *cocontinuous*) if it preserves all limits (respectively,
all colimits) of small diagrams (p. 145 of {cite}`Riehl2016`), and *left
exact* (respectively, *right exact*) if it preserves finite limits
(respectively, finite colimits) (Definition 4.5.9 of {cite}`Riehl2016`).
:::

:::{prf:proposition}
:label: prop-creation

1. If $F\colon\mathcal{C}\to\mathcal{D}$ creates the limits of a class of
   diagrams and $\mathcal{D}$ has limits of these diagrams, then $\mathcal{C}$
   has these limits and $F$ preserves them (Proposition 3.3.3 of {cite}`Riehl2016`).
1. A fully faithful functor reflects all limits and colimits, and an
   equivalence of categories preserves, reflects and creates all limits and
   colimits (Lemmas 3.3.5 and 3.3.6 of {cite}`Riehl2016`).

:::

:::{prf:proposition}
:label: prop-representables-preserve-limits

Let $\mathcal{C}$ be locally small. The functors $\mathcal{C}(X,-)$ preserve
all limits that exist in $\mathcal{C}$, and the functors $\mathcal{C}(-,X)$
send colimits in $\mathcal{C}$ to limits of sets. The Yoneda embedding
$\mathcal{C}\to\mathbf{Set}^{\mathcal{C}^{\mathrm{op}}}$ preserves and
reflects limits (Theorems 3.4.6 and 3.4.11 of {cite}`Riehl2016`).
:::

:::{prf:proposition} Limits in functor categories
:label: prop-limits-functor-categories

Let $\mathcal{A}$ be a small category. The limits and colimits of diagrams in
$\mathcal{C}^{\mathcal{A}}$ that exist objectwise in $\mathcal{C}$ exist in
$\mathcal{C}^{\mathcal{A}}$ and are computed objectwise: each evaluation
functor $\mathcal{C}^{\mathcal{A}}\to\mathcal{C}$ preserves them
(Proposition 3.3.9 of {cite}`Riehl2016`). In particular, for a small category
$\mathcal{A}$, the category of presheaves $\mathbf{Set}^{\mathcal{A}^{\mathrm{op}}}$
is complete and cocomplete.
:::

:::{prf:theorem} Interchange of limits
:label: thm-interchange-limits

For a diagram $F\colon\mathcal{I}\times\mathcal{J}\to\mathcal{C}$, if the
iterated limits $\lim_i\lim_jF(i,j)$ and $\lim_j\lim_iF(i,j)$ exist, they are
isomorphic, and both are limits of $F$ (Theorem 3.8.1 of {cite}`Riehl2016`). For
colimits and limits there is only a canonical morphism
$\mathrm{colim}_i\lim_jF(i,j)\to\lim_j\mathrm{colim}_iF(i,j)$, when these
exist (Lemma 3.8.3 of {cite}`Riehl2016`).
:::

:::{prf:definition} Filtered category
:label: def-filtered

A category $\mathcal{J}$ is *filtered* if every diagram in $\mathcal{J}$
with finitely many morphisms has a cone under it. The ordered set $\omega$ is
filtered; a parallel pair of morphisms, the category
$\bullet\leftarrow\bullet\to\bullet$ and a discrete category with more than
one object are not (Definition 3.8.7 and Example 3.8.8 of {cite}`Riehl2016`). A
colimit of a diagram indexed by a filtered category is a *filtered
colimit*, and a functor is *finitary* if it preserves filtered colimits
(Definition 5.5.4 of {cite}`Riehl2016`).
:::

:::{prf:theorem}
:label: thm-filtered-colimits-finite-limits

In the category of sets, filtered colimits commute with finite limits: for a
diagram $F\colon\mathcal{I}\times\mathcal{J}\to\mathbf{Set}$ with $\mathcal{I}$
small and filtered and $\mathcal{J}$ finite, the canonical map
$\mathrm{colim}_i\lim_jF(i,j)\to\lim_j\mathrm{colim}_iF(i,j)$ is a bijection
(Theorem 3.8.9 of {cite}`Riehl2016`). The key point is that a filtered colimit of
sets $\mathrm{colim}_iF_i$ is the quotient of $\coprod_iF_i$ that identifies
$x\in F_i$ with $y\in F_k$ when they have the same image in some $F_t$
(p. 114 of {cite}`Riehl2016`).
:::
