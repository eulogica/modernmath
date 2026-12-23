(sec-polish-spaces)=
# Polish spaces

Polish spaces are the setting of descriptive set theory. They include the
spaces of classical analysis, and they are closed under the countable
operations that the theory needs: countable products, closed and $G_\delta$
subspaces. Every Polish space is a continuous image of a single space, the
Baire space.

:::{prf:definition} Polish space
:label: def-polish-space

A topological space $X$ is *completely metrizable* if it admits a
compatible metric $d$ such that $(X,d)$ is complete. A separable completely
metrizable space is called *Polish* (Definition 3.1 of {cite}`Kechris1995`).
:::

:::{prf:example}
:label: ex-polish-spaces

The following spaces are Polish (Section 3.A of {cite}`Kechris1995`; Example 1.1.3 of {cite}`Gao2009`).

1. Every countable set with the discrete topology, in particular $\mathbb{N}$.
1. $\mathbb{R}^n$, $\mathbb{C}^n$, $\mathbb{R}^{\mathbb{N}}$, the unit
   interval $[0,1]$ and the Hilbert cube $[0,1]^{\mathbb{N}}$.
1. The Baire space $\mathcal{N}=\mathbb{N}^{\mathbb{N}}$. A compatible
   complete metric is $d(x,y)=2^{-n-1}$, where $n$ is least with
   $x(n)\neq y(n)$, and $d(x,x)=0$.
1. The Cantor space $2^{\mathbb{N}}$, a closed subspace of $\mathcal{N}$.
1. Every separable Banach space, such as $c_0$ and $\ell^p$ for
   $1\leq p<\infty$; the space $\ell^\infty$ is not separable, so it is not
   Polish.
1. Every compact metrizable space.
1. The open interval $(0,1)$, although its usual metric is not complete
   (Exercise 3.2 of {cite}`Kechris1995`).
:::

:::{prf:proposition}
:label: prop-polish-operations

1. The completion of a separable metric space
   ({prf:ref}`def-metric-completion`) is Polish.
1. A closed subspace of a Polish space is Polish.
1. The product of a sequence of Polish spaces is Polish, and so is the
   sum of a sequence of Polish spaces.

This is Proposition 3.3 of {cite}`Kechris1995`.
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
$G_\delta$ subset (Theorem 3.11 of {cite}`Kechris1995`).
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
exactly the $G_\delta$ subspaces of $[0,1]^{\mathbb{N}}$
(Theorem 4.14 of {cite}`Kechris1995`).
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

A quotient space of a Polish space need not be Polish
(Proposition 1.1.2 of {cite}`Gao2009`). This is one reason why the quotient of a
Polish space by an equivalence relation is studied through Borel reductions
rather than through its quotient topology; see
[](#sec-borel-reducibility).
:::

:::{prf:theorem} Baire category theorem
:label: thm-baire-category

Every completely metrizable space is a Baire space
({prf:ref}`def-baire-space`): the intersection of a sequence of dense open
sets is dense (Theorem 8.4 of {cite}`Kechris1995`).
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
there is a continuous surjection $g\colon\mathcal{N}\to X$ extending $f$
(Theorem 7.9 of {cite}`Kechris1995`).
:::

:::{prf:proof}
The first claim is Theorem 7.9 of {cite}`Kechris1995`. For the second, $F$ is
nonempty, as $f$ maps it onto the nonempty space $X$, and $\mathcal{N}$ is a
product of discrete spaces. By {prf:ref}`thm-retraction` there is a
continuous map $r\colon\mathcal{N}\to F$ with $r(x)=x$ for every $x\in F$, and
$g=f\circ r$ is a continuous surjection extending $f$.
:::

:::{prf:theorem}
:label: thm-zero-dimensional

A space is zero-dimensional if it has a basis of clopen sets
({prf:ref}`def-zero-dimensional-space`). Every zero-dimensional Polish space is homeomorphic to a closed subspace of
$\mathcal{N}$ and to a $G_\delta$ subspace of $2^{\mathbb{N}}$
(Theorem 7.8 of {cite}`Kechris1995`).
:::
