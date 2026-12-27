---
description: "A Polish space is a separable topological space admitting a compatible complete metric. Examples, Gδ subspaces, the Baire category theorem, and continuous images."
---

(sec-polish-spaces)=
# Polish spaces

A *Polish space* is a topological space with a countable dense subset and a
compatible complete metric ({prf:ref}`def-polish-space`). Completeness is
required for some compatible metric, not necessarily for every compatible
metric. For example, the open interval $(0,1)$ is Polish although its usual
metric is not complete ({prf:ref}`ex-polish-spaces`).

Polish spaces are the setting of descriptive set theory. They include
Euclidean spaces, the Cantor and Baire spaces, and separable Banach spaces.
They are closed under countable products, closed subspaces, and $G_\delta$
subspaces. Every nonempty Polish space is a continuous image of the Baire
space.

This page contains:

- {prf:ref}`def-polish-space` and {prf:ref}`ex-polish-spaces`: the definition and examples;
- {prf:ref}`prop-polish-operations`: completions, closed subspaces, products, and sums;
- {prf:ref}`thm-gdelta-polish` and {prf:ref}`thm-hilbert-cube`: the characterisation by $G_\delta$ sets;
- {prf:ref}`thm-baire-category`: the Baire category theorem;
- {prf:ref}`thm-baire-space-surjection`: continuous images of the Baire space;
- {prf:ref}`thm-zero-dimensional`: zero-dimensional Polish spaces.

:::{prf:definition} Polish space
:label: def-polish-space

A topological space $X$ is *completely metrizable* if it admits a
compatible metric $d$ such that $(X,d)$ is complete. A separable completely
metrizable space is called *Polish*.
:::

:::{prf:example}
:label: ex-polish-spaces

The following spaces are Polish.

1. Every countable set with the discrete topology, in particular $\mathbb{N}$.
1. $\mathbb{R}^n$, $\mathbb{C}^n$, $\mathbb{R}^{\mathbb{N}}$, the unit
   interval $[0,1]$, and the Hilbert cube $[0,1]^{\mathbb{N}}$.
1. The Baire space $\mathcal{N}=\mathbb{N}^{\mathbb{N}}$. A compatible
   complete metric is $d(x,y)=2^{-n-1}$, where $n$ is least with
   $x(n)\neq y(n)$, and $d(x,x)=0$.
1. The Cantor space $2^{\mathbb{N}}$, a closed subspace of $\mathcal{N}$.
1. Every separable Banach space, such as $c_0$ and $\ell^p$ for
   $1\leq p<\infty$; the space $\ell^\infty$ is not separable, so it is not
   Polish.
1. Every compact metrizable space.
1. The open interval $(0,1)$, although its usual metric is not complete.
:::

:::{prf:proposition}
:label: prop-polish-operations

1. The completion of a separable metric space
   ({prf:ref}`def-metric-completion`) is Polish.
1. A closed subspace of a Polish space is Polish.
1. The product of a sequence of Polish spaces is Polish, and so is the
   sum of a sequence of Polish spaces.
:::

:::{prf:proof}
By {prf:ref}`prop-separable-pseudometrizable`(1) a metrizable space is
separable if and only if it is second countable.
(1) The completion is a complete metric space with a dense separable subspace, and so
it is separable.
(2) A closed subspace of a completely metrizable space is completely metrizable by
{prf:ref}`prop-completely-metrizable-permanence`(1), and subspaces of second
countable spaces are second countable ({prf:ref}`prop-second-countable`(3)).
(3) Products and sums are completely metrizable by
{prf:ref}`prop-completely-metrizable-permanence`(2) and (3). A countable
product of second countable spaces is second countable
({prf:ref}`prop-second-countable`(3)), and in a sum of a sequence of separable
spaces the union of countable dense subsets of the summands is dense.
:::

:::{prf:theorem}
:label: thm-gdelta-polish

If $X$ is metrizable and $Y\subseteq X$ is completely metrizable, then $Y$ is
a $G_\delta$ subset of $X$. Conversely, if $X$ is completely metrizable and
$Y\subseteq X$ is $G_\delta$, then $Y$ is completely metrizable. In
particular, a subspace of a Polish space is Polish if and only if it is a
$G_\delta$ subset.
:::

:::{prf:proof}
Let $d$ be a compatible metric on $X$ and $e$ a compatible complete metric on $Y$.
For $n\geq1$ let $W_n$ be the union of all open sets $U\subseteq X$ such that
$e(y,y')\leq\frac1n$ for all $y,y'\in U\cap Y$. We show that
$Y=\overline{Y}\cap\bigcap_{n\geq1}W_n$. If $y\in Y$, the ball of radius $\frac1{2n}$
about $y$ for $e$ is open in $Y$, so it is $U\cap Y$ for some open set
$U\subseteq X$, and $y\in U\subseteq W_n$. Conversely, let $x$ belong to the right
side. For every $n\geq1$ there is an open set $U_n$ with $x\in U_n$ such that
$e(y,y')\leq\frac1n$ for all $y,y'\in U_n\cap Y$. As $x\in\overline{Y}$, there is
$y_n\in Y\cap U_1\cap\dots\cap U_n$ with $d(x,y_n)<\frac1n$. Then
$e(y_m,y_n)\leq\frac1k$ for $m,n\geq k$, so $(y_n)$ is a Cauchy sequence for $e$ and
converges to a point $y\in Y$. It also converges to $x$ in $X$, and so $x=y\in Y$. The
closed set $\overline{Y}$ is a $G_\delta$ set ({prf:ref}`prop-closed-gdelta`),
and hence $Y$ is one ({prf:ref}`prop-gdelta-operations`).

Now let $X$ be completely metrizable and $Y$ the intersection of a sequence of open
sets. By {prf:ref}`lem-gdelta-closed-embedding` there is a closed embedding of $Y$
into $X\times[0,\infty)^{\mathbb{N}}$, which is completely metrizable by
{prf:ref}`prop-completely-metrizable-permanence`(2). So $Y$ is completely
metrizable by {prf:ref}`prop-completely-metrizable-permanence`(1). The last
claim follows, because subspaces of separable metrizable spaces are separable
({prf:ref}`prop-separable-pseudometrizable`(1)
and {prf:ref}`prop-second-countable`(3)).
:::

:::{prf:theorem}
:label: thm-hilbert-cube

Every separable metrizable space is homeomorphic to a subspace of the Hilbert
cube $[0,1]^{\mathbb{N}}$. Hence the Polish spaces are, up to homeomorphism,
exactly the $G_\delta$ subspaces of $[0,1]^{\mathbb{N}}$.
:::

:::{prf:proof}
A separable metrizable space is second countable
({prf:ref}`prop-separable-pseudometrizable`(1)), and so the first claim is
part of {prf:ref}`thm-urysohn-metrization`(2). The Hilbert cube is a Polish space
({prf:ref}`ex-polish-spaces`). So the second claim follows from the first one and
{prf:ref}`thm-gdelta-polish`.
:::

:::{prf:remark}
:label: rem-polish-quotient

A quotient space of a Polish space need not be Polish. This is one reason why the quotient of a
Polish space by an equivalence relation is studied through Borel reductions
rather than through its quotient topology; see
[](#sec-borel-reducibility).
:::

:::{prf:theorem} Baire category theorem
:label: thm-baire-category

Every completely metrizable space is a Baire space
({prf:ref}`def-baire-space`): the intersection of a sequence of dense open
sets is dense.
:::

:::{prf:proof}
Let $(X,d)$ be a complete metric space, let $(U_n)$ be dense open sets, and
let $U$ be a nonempty open set. Since $U\cap U_0\neq\emptyset$, there is an
open ball $B_0$ of radius less than $1/2$ whose closure is contained in
$U\cap U_0$. Since $B_0\cap U_1\neq\emptyset$, there is an open ball $B_1$ of
radius less than $1/3$ whose closure is contained in $B_0\cap U_1$, and so on.
The centres of the balls $B_n$ form a Cauchy sequence, whose limit lies in the
closure of every $B_n$, hence in $U\cap\bigcap_nU_n$.
:::

:::{prf:theorem}
:label: thm-baire-space-surjection

Let $X$ be a Polish space. There are a closed set $F\subseteq\mathcal{N}$ and
a continuous bijection $f\colon F\to X$. In particular, if $X$ is nonempty,
there is a continuous surjection $g\colon\mathcal{N}\to X$ extending $f$.
:::

:::{prf:proof}
The first claim is given here without proof. For the second, $F$ is
nonempty, as $f$ maps it onto the nonempty space $X$, and $\mathcal{N}$ is a
product of discrete spaces. By {prf:ref}`thm-retraction` there is a
continuous map $r\colon\mathcal{N}\to F$ with $r(x)=x$ for every $x\in F$, and
$g=f\circ r$ is a continuous surjection extending $f$.
:::

:::{prf:theorem}
:label: thm-zero-dimensional

A space is zero-dimensional if it has a basis of clopen sets
({prf:ref}`def-zero-dimensional-space`). Every zero-dimensional Polish space is homeomorphic to a closed subspace of
$\mathcal{N}$ and to a $G_\delta$ subspace of $2^{\mathbb{N}}$.
:::

% history

Fréchet introduced the metric spaces in 1906, and with them completeness, as the convergence of
all the sequences that satisfy Cauchy's condition {cite:p}`Frechet1906`. Hausdorff developed the
theory of complete spaces in the book of 1914, with the completion of a metric space and the
category theorem, whose history is in [](#sec-baire-category) (Chapter VIII, §§8–9 of
{cite}`Hausdorff1914`). The credits of these two sentences are those of Engelking (notes to
Sections 4.1 and 4.3 of {cite}`Engelking1989`).

The description of the completely metrizable subspaces was found in 1924. Alexandroff proved
that the separable metric spaces that are $G_\delta$ sets are exactly those that are
homeomorphic to a complete metric space {cite:p}`Alexandroff1924Premiere`. Hausdorff gave a
simpler proof that the $G_\delta$ sets in a complete space are of this kind, without the
assumption of separability {cite:p}`Hausdorff1924`. In the same year Lavrentieff showed that a
homeomorphism between two subsets of Euclidean spaces extends to a homeomorphism between
$G_\delta$ sets that contain them, and deduced that the classes of the Borel sets are invariant
under homeomorphisms {cite:p}`Lavrentieff1924`; for the $G_\delta$ sets in Euclidean spaces the
invariance had been proved by Mazurkiewicz in 1916 (notes to Section 4.3 of
{cite}`Engelking1989`). Also in 1924, Urysohn proved that every separable metric space is
homeomorphic to a subset of Hilbert space {cite:p}`Urysohn1924Hilbert`; the Hilbert cube serves
equally well, as in {prf:ref}`thm-hilbert-cube`.

The continuous images of the space of sequences of natural numbers entered the subject in 1917
with the work of Souslin and Lusin on the sets that are now called analytic
{cite:p}`Souslin1917, Lusin1917`. Lusin's note already contains, in a different form, the
statement that every Borel set of real numbers is the image of a closed set of such sequences
under an injective continuous map (historical remarks to Chapter 2 of {cite}`Moschovakis1980`).
Sierpiński proved in 1921, by means of continued fractions, that every zero-dimensional subset of a
Euclidean space is homeomorphic to a set of irrational numbers (§2, pp. 89–94 of
{cite}`Sierpinski1921`). More generally, every separable metrizable zero-dimensional space is
homeomorphic to a subspace of the Cantor set, and so to a subspace of the space of irrational
numbers (Theorem 1.3.15 of {cite}`Engelking1978`); Engelking credits this theorem to Sierpiński's
paper (p. 28 of {cite}`Engelking1978`).

Bourbaki calls separable completely metrizable spaces Polish (Chapter IX, §6, no. 1 of
{cite}`Bourbaki1989b`), and remarks that the development of the theory of metric spaces after
1910 was largely the work of the Russian and Polish schools (Historical Note to Chapter IX of
{cite}`Bourbaki1989b`). The text follows Kechris (Sections 3, 4, 7, and 8 of {cite}`Kechris1995`)
and Gao (Section 1.1 of {cite}`Gao2009`).
