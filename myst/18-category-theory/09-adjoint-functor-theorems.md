(sec-adjoint-functor-theorems)=
# Adjoints and limits

Right adjoints preserve limits and left adjoints preserve colimits. The adjoint
functor theorems give converses: a functor between suitable categories that
preserves limits has a left adjoint, provided a size condition holds. The
special adjoint functor theorem, applied to compact Hausdorff spaces, gives
the Stone–Čech compactification.

:::{prf:proposition}
:label: prop-limits-as-adjoints

A category $\mathcal{C}$ has limits of all diagrams indexed by a small
category $\mathcal{J}$ if and only if the functor $\mathcal{C}\to
\mathcal{C}^{\mathcal{J}}$ that sends an object to the constant diagram at it
has a right adjoint, which is then a limit functor; it has all colimits of
such diagrams if and only if this functor has a left adjoint
(Proposition 4.5.1 of {cite}`Riehl2016`).
:::

:::{prf:theorem}
:label: thm-adjoints-preserve-limits

Right adjoints preserve limits, and left adjoints preserve colimits
(Theorems 4.5.2 and 4.5.3 of {cite}`Riehl2016`). In particular, a right adjoint is
left exact and a left adjoint is right exact.
:::

:::{prf:proof}
Let $F\dashv G$ with $G\colon\mathcal{D}\to\mathcal{C}$, and let $\lambda$ be
a limit cone over a diagram $K$ in $\mathcal{D}$. A cone over $GK$ with
summit $c$ is a family $c\to GKj$, compatible with the morphisms of the
diagram; its transposes $Fc\to Kj$ form a cone over $K$, by the naturality of
the bijections, and so factor uniquely through $\lim K$. Transposing back, the
given cone factors uniquely through $G\lambda$, so $G\lambda$ is a limit cone
(proof of Theorem 4.5.2 of {cite}`Riehl2016`). The second statement is dual.
:::

:::{prf:example}
:label: ex-adjoints-preserve-limits

For a function $f$, the inverse image map $f^{-1}$ between power sets
preserves unions and intersections, while the direct image map preserves only
unions, as a consequence of the adjunctions between these maps
(Corollary 4.5.4 of {cite}`Riehl2016`). The tensor
product of vector spaces distributes over direct sums, and $M\otimes_S-$ is
right exact, because tensoring is a left adjoint
(Corollaries 4.5.5 and 4.5.8 of {cite}`Riehl2016`). The free group on a disjoint
union $X\sqcup Y$ is the free product of the free groups on $X$ and on $Y$
(Corollary 4.5.7 of {cite}`Riehl2016`). The forgetful functor from groups to sets
has a left adjoint but no right adjoint, since it does not preserve the
initial object.
:::

:::{prf:theorem} General adjoint functor theorem
:label: thm-general-adjoint-functor

Let $\mathcal{A}$ be a locally small and complete category and
$U\colon\mathcal{A}\to\mathcal{S}$ a continuous functor. Suppose that $U$
satisfies the *solution set condition*: for every object $s$ of
$\mathcal{S}$ there is a set of morphisms $f_i\colon s\to Ua_i$ through one of
which every morphism $s\to Ua$ factors, as $Ug\circ f_i$ for a morphism
$g\colon a_i\to a$. Then $U$ has a left adjoint
(Theorem 4.6.3 of {cite}`Riehl2016`).
:::

:::{prf:proof}
By {prf:ref}`prop-adjoint-universal-arrows` it suffices to find an
initial object in each category $s\downarrow U$. This category is complete,
with limits created by the forgetful functor to $\mathcal{A}$, because $U$
preserves limits (Lemma 4.6.2 of {cite}`Riehl2016`), and the solution set is a set
of objects of $s\downarrow U$ such that every object receives a morphism from
one of them. A locally small complete category with such a set has an initial
object, constructed from the limit of the full subcategory on the set
(Lemma 4.6.5 and proof of Theorem 4.6.3 of {cite}`Riehl2016`).
:::

:::{prf:theorem} Special adjoint functor theorem
:label: thm-special-adjoint-functor

Let $\mathcal{A}$ and $\mathcal{S}$ be locally small, let $\mathcal{A}$ be
complete, have a small coseparating set (a set $\Phi$ of objects such that for
$f\neq g\colon x\to y$ there is $h\colon y\to c$ with $c\in\Phi$ and $hf\neq
hg$), and have intersections of all collections of subobjects of each object.
Then every continuous functor $U\colon\mathcal{A}\to\mathcal{S}$ has a left
adjoint (Definitions 4.6.7–4.6.9 and Theorem 4.6.10 of {cite}`Riehl2016`). A
*subobject* of an object $c$ is a monomorphism with codomain $c$, up to
isomorphism over $c$, and an intersection of subobjects is the limit of the
diagram they form (Definitions 4.6.8 and 4.6.9 of {cite}`Riehl2016`).
:::

:::{prf:example} Stone–Čech compactification
:label: ex-stone-cech

The inclusion of the category of compact Hausdorff spaces in that of
topological spaces satisfies the hypotheses of
{prf:ref}`thm-special-adjoint-functor`: the unit interval $[0,1]$ is a
coseparating object, by Urysohn's lemma. The left adjoint sends a space $X$ to
the closure $\beta X$ of the image of the canonical map from $X$ to the
product $\prod_{\mathrm{Top}(X,[0,1])}[0,1]$, which is its Stone–Čech
compactification (Example 4.6.12 of {cite}`Riehl2016`); see
{prf:ref}`def-stone-cech-compactification` and
{prf:ref}`prop-stone-cech-cube`. The adjunction is the universal property of
{prf:ref}`thm-stone-cech-universal`.
:::

:::{prf:corollary}
:label: cor-saft-cocomplete

A locally small and complete category with a small coseparating set and
intersections of all collections of subobjects of each object is cocomplete
(Corollary 4.6.13 of {cite}`Riehl2016`).
:::
