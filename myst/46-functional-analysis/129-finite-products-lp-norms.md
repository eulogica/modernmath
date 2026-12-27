(sec-finite-products-lp-norms)=
# Finite products with the $\ell^p$-norms

On a product of finitely many normed spaces every exponent $p$ with $1\leq p\leq\infty$ gives a norm. This page compares these norms with
each other, with the best constants. It treats the corresponding metrics on finite products of metric spaces, and the norms of a matrix as
an operator between the spaces $\mathbb{R}^n$ or $\mathbb{C}^n$ with different exponents.

This page contains the following statements.

* {prf:ref}`prop-finite-lp-comparison`: comparison of the norms on a finite product.
* {prf:ref}`def-lp-product-metric`: the $\ell^p$-metrics on a finite product.
* {prf:ref}`prop-lp-product-metric`: properties of these metrics.
* {prf:ref}`prop-lp-metric-finite-support`: the $\ell^p$-metrics for infinite families.
* {prf:ref}`def-matrix-lp-norms`: the norms of a matrix.
* {prf:ref}`prop-matrix-lp-norms-rules`: products and transposes.
* {prf:ref}`thm-matrix-column-row-norms`: column sums and row sums.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $1/\infty=0$. For $x\in\mathbb{F}^n$ the norm $\|x\|_p$ is
the norm of $\ell^p(\{1,\dots,n\})$, and $\ell^p_n$ is $\mathbb{F}^n$ with this norm.

:::{prf:proposition} Comparison of the norms
:label: prop-finite-lp-comparison

Let $(E_i)_{i\in I}$ be a family of normed spaces with a finite index set $I$ of $n\geq1$ elements, and let $1\leq p\leq q\leq\infty$. For
every $x\in\prod_{i\in I}E_i$

$$
\|x\|_q\leq\|x\|_p\leq n^{1/p-1/q}\|x\|_q .
$$

1. If $x$ has at most one non-zero coordinate, then $\|x\|_q=\|x\|_p$.
1. If all coordinates of $x$ have the same norm $c$, then $\|x\|_p=n^{1/p}c$, and so $\|x\|_p=n^{1/p-1/q}\|x\|_q$.
1. All norms $\|\cdot\|_p$ on $\prod_{i\in I}E_i$ with $1\leq p\leq\infty$ are equivalent. With each of them the product is a Banach
   space if and only if every $E_i$ is a Banach space.
:::

:::{prf:proof}
The first inequality is {prf:ref}`prop-lp-sum-inclusions`. The second one is clear for $p=q$. For $p<q$ let $s=1/(1/p-1/q)$, so
that $0<s<\infty$. {prf:ref}`thm-lp-sum-holder` for the bilinear maps $(\lambda,v)\mapsto\lambda v$ from $\mathbb{F}\times E_i$ to
$E_i$, the constant family $1$, and the family $x$ gives $\|x\|_p\leq n^{1/s}\|x\|_q$. (1) and (2) follow from the definition, and (3)
from the two inequalities and {prf:ref}`thm-lp-sum-complete`.
:::

By (1) and (2) no constant in the two inequalities can be improved, if $E_i\neq0$ for all $i$.

:::{prf:definition} The $\ell^p$-metrics on a finite product
:label: def-lp-product-metric

Let $(X_i)_{i\in I}$ be a finite nonempty family of pseudometric spaces and $1\leq p\leq\infty$. For $x,y\in\prod_{i\in I}X_i$ let

$$
d_p(x,y)=\Bigl(\sum_{i\in I}d(x_i,y_i)^p\Bigr)^{1/p}\quad\text{for }p<\infty,\qquad d_\infty(x,y)=\max_{i\in I}d(x_i,y_i).
$$
:::

If the $X_i$ are normed spaces, $d_p$ is the metric of the norm $\|\cdot\|_p$. The metrics $d_2$ and $d_\infty$ are also treated in
{prf:ref}`prop-finite-product-metric`.

:::{prf:proposition} Properties of the $\ell^p$-metrics
:label: prop-lp-product-metric

Let $(X_i)_{i\in I}$ be a finite family of $n\geq1$ pseudometric spaces, let $X=\prod_{i\in I}X_i$, and let $1\leq p\leq\infty$.

1. $d_p$ is a pseudometric on $X$. If every $X_i$ is a metric space, it is a metric.
1. $d_\infty\leq d_p\leq n^{1/p}d_\infty$. So the topology of $d_p$ is the product topology, and $d_p$ and $d_\infty$ have the same
   Cauchy sequences and the same uniformly continuous maps to and from other pseudometric spaces.
1. If the spaces $X_i$ are not empty, $X$ is complete for $d_p$ if and only if every $X_i$ is complete.
1. If $x,y\in X$ differ only in the coordinate $j$, then $d_p(x,y)=d(x_j,y_j)$.
1. Let $f_i\colon X_i\to Y_i$, $i\in I$, be maps of pseudometric spaces, and let $f(x)=(f_i(x_i))_{i\in I}$. If every $f_i$ is
   $K$-Lipschitz, so is $f\colon\prod_{i\in I}X_i\to\prod_{i\in I}Y_i$ for the metrics $d_p$. If every $f_i$ is isometric, so is $f$.
:::

:::{prf:proof}
We have $d_p(x,y)=\|(d(x_i,y_i))_{i\in I}\|_p$ in $\ell^p(I)$. (1) By the triangle inequalities in the spaces $X_i$, in every coordinate
the family $(d(x_i,z_i))$ is at most the sum of $(d(x_i,y_i))$ and $(d(y_i,z_i))$. So the triangle inequality for $d_p$ follows from the
one for the norm of $\ell^p(I)$ and {prf:ref}`prop-lp-sum-rules`(1). The other claims are clear. (2) The inequalities are
{prf:ref}`prop-finite-lp-comparison` for $q=\infty$, and the topology of $d_\infty$ is the product topology by
{prf:ref}`prop-finite-product-metric`. (3) follows from (2) and {prf:ref}`prop-complete-subspaces`. (4) is clear, and (5)
follows from $d(f_i(x_i),f_i(y_i))\leq K\,d(x_i,y_i)$, with equality for $K=1$ in the isometric case, and from
{prf:ref}`prop-lp-sum-rules`(1).
:::

:::{prf:proposition} Infinite families
:label: prop-lp-metric-finite-support

Let $(X_i)_{i\in I}$ be a family of pseudometric spaces with an arbitrary index set $I$, and let $o_i\in X_i$ for every $i\in I$. Let $X$
be the set of all $x\in\prod_{i\in I}X_i$ with $x_i=o_i$ for all but finitely many $i$. For $1\leq p\leq\infty$ the formula
$d_p(x,y)=\|(d(x_i,y_i))_{i\in I}\|_p$ defines a pseudometric on $X$. If every $X_i$ is a metric space, it is a metric.
:::

:::{prf:proof}
For $x,y\in X$ all but finitely many of the numbers $d(x_i,y_i)$ are $0$, so $d_p(x,y)<\infty$. For three given points of $X$ there is a
finite nonempty set $F\subseteq I$, unless $I=\emptyset$, such that all their coordinates outside $F$ are the points $o_i$. So the claims
follow from {prf:ref}`prop-lp-product-metric`(1) for the family $(X_i)_{i\in F}$. For $I=\emptyset$ they are clear.
:::

:::{prf:definition} The norms of a matrix
:label: def-matrix-lp-norms

Let $1\leq p,q\leq\infty$, and let $A=(a_{ij})$ be a matrix over $\mathbb{F}$ with $m\geq1$ rows and $n\geq1$ columns. We write
$\|A\|_{p\to q}$ for the norm of the operator $x\mapsto Ax$ from $\ell^p_n$ to $\ell^q_m$, that is,

$$
\|A\|_{p\to q}=\max\{\|Ax\|_q:x\in\mathbb{F}^n,\ \|x\|_p\leq1\}.
$$
:::

The operator is bounded and the maximum exists, because all norms on $\mathbb{F}^n$ are equivalent to $\|\cdot\|_\infty$
({prf:ref}`thm-finite-dimensional-norms`), so that the closed unit ball of $\ell^p_n$ is compact.

:::{prf:proposition} Products and transposes
:label: prop-matrix-lp-norms-rules

Let $1\leq p,q,r\leq\infty$, and let $A$ be a matrix over $\mathbb{F}$ with $m$ rows and $n$ columns.

1. $A\mapsto\|A\|_{p\to q}$ is a norm on the space of matrices with $m$ rows and $n$ columns, and the map that sends $A$ to the
   operator $x\mapsto Ax$ is an isometric isomorphism onto $B(\ell^p_n,\ell^q_m)$.
1. If $B$ is a matrix with $m$ columns, then $\|BA\|_{p\to r}\leq\|B\|_{q\to r}\|A\|_{p\to q}$. For the unit matrix $\|1\|_{p\to p}=1$.
1. Let $p'$ and $q'$ be the conjugate exponents of $p$ and $q$, and let $A^{\mathsf{T}}$ be the transpose of $A$. Then
   $\|A^{\mathsf{T}}\|_{q'\to p'}=\|A\|_{p\to q}$.
:::

:::{prf:proof}
(1) Every linear map from $\mathbb{F}^n$ to $\mathbb{F}^m$ is given by exactly one matrix, and it is bounded. (2) The operator of $BA$ is
the composite of the operators of $A$ and $B$.

(3) For $z\in\mathbb{F}^m$ we have $\|z\|_q=\sup\{|\sum_iz_iy_i|:\|y\|_{q'}\leq1\}$. This is {prf:ref}`thm-lp-sum-dual` for the finite
index set $\{1,\dots,m\}$. For $q>1$ it describes the dual of $\ell^{q'}_m$. For $q=1$ it describes the dual of $\ell^\infty_m$, which is
the $c_0$-sum of $m$ copies of $\mathbb{F}$. So

$$
\|A\|_{p\to q}=\sup\Bigl\{\Bigl|\sum_{i,j}a_{ij}x_jy_i\Bigr|:\|x\|_p\leq1,\ \|y\|_{q'}\leq1\Bigr\}.
$$

This number does not change if $A$, $p$, and $q'$ are replaced by $A^{\mathsf{T}}$, $q'$, and $p$. Since the conjugate exponent of $p'$ is
$p$, it is also $\|A^{\mathsf{T}}\|_{q'\to p'}$.
:::

:::{prf:theorem} Column sums and row sums
:label: thm-matrix-column-row-norms

Let $A=(a_{ij})$ be a matrix over $\mathbb{F}$ with $m$ rows and $n$ columns, let $1\leq p,q\leq\infty$, and let $1/p+1/p'=1$.

1. $\|A\|_{1\to q}$ is the maximum of the norms in $\ell^q_m$ of the columns of $A$.
1. $\|A\|_{p\to\infty}$ is the maximum of the norms in $\ell^{p'}_n$ of the rows of $A$.
1. In particular

   $$
   \|A\|_{1\to1}=\max_{1\leq j\leq n}\sum_{i=1}^m|a_{ij}|\qquad\text{and}\qquad
   \|A\|_{\infty\to\infty}=\max_{1\leq i\leq m}\sum_{j=1}^n|a_{ij}|,
   $$

   and $\|A\|_{1\to\infty}$ is the maximum of the numbers $|a_{ij}|$.
:::

:::{prf:proof}
(1) The space $\ell^1_n$ is the $\ell^1$-sum of $n$ copies of $\mathbb{F}$. By {prf:ref}`thm-universal-property-sums`(1) the number
$\|A\|_{1\to q}$ is the maximum of the norms of the operators $\lambda\mapsto\lambda Ae_j$ from $\mathbb{F}$ to $\ell^q_m$, where
$e_1,\dots,e_n$ is the standard basis of $\mathbb{F}^n$. The norm of this operator is $\|Ae_j\|_q$, and $Ae_j$ is the $j$-th column of
$A$. (2) By {prf:ref}`prop-matrix-lp-norms-rules`(3) we have $\|A\|_{p\to\infty}=\|A^{\mathsf{T}}\|_{1\to p'}$, and the columns of
$A^{\mathsf{T}}$ are the rows of $A$. (3) These are special cases of (1) and (2).
:::

There is no such formula for general exponents. For $p=q=2$ the norm of $A$ is the square root of the largest eigenvalue of $A^*A$,
because $\|A\|^2=\|A^*A\|$ and $A^*A$ is self-adjoint ({prf:ref}`prop-normal-norm`).

% history

In the book of 1932 Banach considered the norms on the product of two Banach spaces for which convergence is the convergence of both
coordinates. The norms $(\|x\|^p+\|y\|^p)^{1/p}$, $p\geq1$, and $\max\{\|x\|,\|y\|\}$ are given as examples, with the remark that all
norms of this kind lead to isomorphic spaces, and that products of finitely many spaces are defined in the same way (Chapter XI,
§7, pp. 181–182 of {cite}`Banach1932`). In the book of Conway it is an exercise that the norms $\|\cdot\|_p$ on a finite product are equivalent
(Section III.4, Exercise 10 of {cite}`Conway1990`).

% formalisation-note

In Mathlib, finite products with the $\ell^p$-metrics are in `Mathlib/Analysis/Normed/Lp/PiLp.lean` by Sébastien Gouëzel and Jireh
Loreaux, and products of two spaces in `Mathlib/Analysis/Normed/Lp/ProdLp.lean` by Moritz Doll, Sébastien Gouëzel, and Jireh
Loreaux. For $1\leq p<\infty$, the metric on the families in one metric space that agree with a fixed point outside a finite set is in
`Mathlib/Analysis/Normed/Lp/Finsupp.lean` by Yaël Dillies, and matrices as
operators between these spaces are in `Mathlib/Analysis/Normed/Lp/Matrix.lean` by Eric
Wieser. The comparison of two arbitrary exponents is linked to Tau Ceti, to the files
`TauCeti/Analysis/Normed/Lp/PiLp/Basic.lean` and `TauCeti/Analysis/Normed/Lp/Basic.lean`.
