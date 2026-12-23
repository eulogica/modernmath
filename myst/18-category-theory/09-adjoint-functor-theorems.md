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
such diagrams if and only if this functor has a left adjoint.
:::

:::{prf:theorem}
:label: thm-adjoints-preserve-limits

Right adjoints preserve limits, and left adjoints preserve colimits. In particular, a right adjoint is
left exact and a left adjoint is right exact.
:::

:::{prf:proof}
Let $F\dashv G$ with $G\colon\mathcal{D}\to\mathcal{C}$, and let $\lambda$ be
a limit cone over a diagram $K$ in $\mathcal{D}$. A cone over $GK$ with
summit $c$ is a family $c\to GKj$, compatible with the morphisms of the
diagram; its transposes $Fc\to Kj$ form a cone over $K$, by the naturality of
the bijections, and so factor uniquely through $\lim K$. Transposing back, the
given cone factors uniquely through $G\lambda$, so $G\lambda$ is a limit cone. The second statement is dual.
:::

:::{prf:example}
:label: ex-adjoints-preserve-limits

For a function $f$, the inverse image map $f^{-1}$ between power sets
preserves unions and intersections, while the direct image map preserves only
unions, as a consequence of the adjunctions between these maps. The tensor
product of vector spaces distributes over direct sums, and $M\otimes_S-$ is
right exact, because tensoring is a left adjoint. The free group on a disjoint
union $X\sqcup Y$ is the free product of the free groups on $X$ and on $Y$. The forgetful functor from groups to sets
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
$g\colon a_i\to a$. Then $U$ has a left adjoint.
:::

:::{prf:proof}
By {prf:ref}`prop-adjoint-universal-arrows` it suffices to find an
initial object in each category $s\downarrow U$. This category is complete,
with limits created by the forgetful functor to $\mathcal{A}$, because $U$
preserves limits, and the solution set is a set
of objects of $s\downarrow U$ such that every object receives a morphism from
one of them. A locally small complete category with such a set has an initial
object, constructed from the limit of the full subcategory on the set.
:::

:::{prf:theorem} Special adjoint functor theorem
:label: thm-special-adjoint-functor

Let $\mathcal{A}$ and $\mathcal{S}$ be locally small, let $\mathcal{A}$ be
complete, have a small coseparating set (a set $\Phi$ of objects such that for
$f\neq g\colon x\to y$ there is $h\colon y\to c$ with $c\in\Phi$ and $hf\neq
hg$), and have intersections of all collections of subobjects of each object.
Then every continuous functor $U\colon\mathcal{A}\to\mathcal{S}$ has a left
adjoint. A
*subobject* of an object $c$ is a monomorphism with codomain $c$, up to
isomorphism over $c$, and an intersection of subobjects is the limit of the
diagram they form.
:::

:::{prf:example} Stone–Čech compactification
:label: ex-stone-cech

The inclusion of the category of compact Hausdorff spaces in that of
topological spaces satisfies the hypotheses of
{prf:ref}`thm-special-adjoint-functor`: the unit interval $[0,1]$ is a
coseparating object, by Urysohn's lemma. The left adjoint sends a space $X$ to
the closure $\beta X$ of the image of the canonical map from $X$ to the
product $\prod_{\mathrm{Top}(X,[0,1])}[0,1]$, which is its Stone–Čech
compactification; see
{prf:ref}`def-stone-cech-compactification` and
{prf:ref}`prop-stone-cech-cube`. The adjunction is the universal property of
{prf:ref}`thm-stone-cech-universal`.
:::

:::{prf:corollary}
:label: cor-saft-cocomplete

A locally small and complete category with a small coseparating set and
intersections of all collections of subobjects of each object is cocomplete.
:::

% history

Kan (Chapter II of {cite}`Kan1958`) described direct and inverse limits as adjoints of the
functor that sends an object to a constant functor, which is {prf:ref}`prop-limits-as-adjoints`.
That right adjoints preserve limits and left adjoints preserve colimits is stated in the book of
Freyd (Chapter 3, Exercise G of {cite}`Freyd1964`).

The adjoint functor theorems are due to Freyd. They were proved in the thesis of 1960, at
Princeton, which was not published but often cited, and they appeared in print as exercises of
the book of 1964 (Chapter 3, Exercises J and M, and Appendix of {cite}`Freyd1964`). The name
solution set condition comes from there. Bourbaki had stated a condition of this kind in 1957
for the existence of universal arrows, in the language of structures and without categories
(Notes to Chapter V of {cite}`MacLane1998`). The general theorem of Freyd is stated for a
complete category in which the subobjects of each object form a set, an assumption that
{prf:ref}`thm-general-adjoint-functor` does not need. The special theorem was stated for a
single cogenerator, which is a coseparating object. Freyd remarked that the first theorem needs
a smallness condition that relates the functor and both categories, while in the second the
condition is always satisfied.

The Stone–Čech compactification was constructed by Stone (Theorems 78 and 79 of
{cite}`Stone1937`) and by Čech {cite:p}`Cech1937`. The deduction in {prf:ref}`ex-stone-cech`,
with the lemma of Urysohn and the theorem of Tychonoff as the only topological facts, is the
first application of the special theorem in the book of Freyd (Chapter 3, Exercise M of
{cite}`Freyd1964`).

The text follows Sections 4.5 and 4.6 of the book of Riehl {cite:p}`Riehl2016`. The proof of the
general theorem through an initial object of a category of arrows is from there.
