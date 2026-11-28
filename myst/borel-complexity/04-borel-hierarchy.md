(sec-borel-hierarchy)=
# The Borel hierarchy

The Borel sets are built from the open sets by countably many alternations of
complements and countable unions. Counting the alternations stratifies them
into $\omega_1$ levels, and in every uncountable Polish space each level
contains new sets.

:::{prf:definition} Borel hierarchy
:label: def-borel-hierarchy

Let $X$ be a metrizable space and $\omega_1$ the first uncountable ordinal. For
$1\leq\xi<\omega_1$ define by transfinite recursion
$$
\boldsymbol{\Sigma}^0_1(X)=\{U\subseteq X : U\text{ is open}\},\qquad
\boldsymbol{\Pi}^0_\xi(X)=\{X\setminus A : A\in\boldsymbol{\Sigma}^0_\xi(X)\},
$$
$$
\boldsymbol{\Sigma}^0_\xi(X)=\Bigl\{\bigcup_nA_n : A_n\in\boldsymbol{\Pi}^0_{\xi_n}(X),\ \xi_n<\xi\Bigr\}
\quad\text{for }\xi>1,
$$
and let
$\boldsymbol{\Delta}^0_\xi(X)=\boldsymbol{\Sigma}^0_\xi(X)\cap\boldsymbol{\Pi}^0_\xi(X)$
(Section 11.B of {cite}`Kechris1995`).
:::

:::{prf:example}
:label: ex-borel-hierarchy-low

$\boldsymbol{\Sigma}^0_1$ and $\boldsymbol{\Pi}^0_1$ are the open and the
closed sets, and $\boldsymbol{\Delta}^0_1$ the clopen sets;
$\boldsymbol{\Sigma}^0_2$ consists of the $F_\sigma$ sets,
$\boldsymbol{\Pi}^0_2$ of the $G_\delta$ sets, $\boldsymbol{\Sigma}^0_3$ of
the $G_{\delta\sigma}$ sets and $\boldsymbol{\Pi}^0_3$ of the
$F_{\sigma\delta}$ sets (Section 11.B of {cite}`Kechris1995`).
:::

:::{prf:proposition}
:label: prop-hierarchy-inclusions

Let $X$ be a metrizable space and $1\leq\xi<\omega_1$. Then
$\boldsymbol{\Sigma}^0_\xi(X)\cup\boldsymbol{\Pi}^0_\xi(X)\subseteq\boldsymbol{\Delta}^0_{\xi+1}(X)$,
and
$$
\mathbf{B}(X)=\bigcup_{\xi<\omega_1}\boldsymbol{\Sigma}^0_\xi(X)
=\bigcup_{\xi<\omega_1}\boldsymbol{\Pi}^0_\xi(X)
=\bigcup_{\xi<\omega_1}\boldsymbol{\Delta}^0_\xi(X)
$$
(Section 11.B of {cite}`Kechris1995`).
:::

:::{prf:proposition}
:label: prop-hierarchy-closure

For each $\xi\geq1$, the classes $\boldsymbol{\Sigma}^0_\xi$,
$\boldsymbol{\Pi}^0_\xi$ and $\boldsymbol{\Delta}^0_\xi$ are closed under
finite intersections, finite unions and continuous preimages. Moreover,
$\boldsymbol{\Sigma}^0_\xi$ is closed under countable unions,
$\boldsymbol{\Pi}^0_\xi$ under countable intersections and
$\boldsymbol{\Delta}^0_\xi$ under complements
(Proposition 22.1 of {cite}`Kechris1995`).
:::

:::{prf:definition} Universal sets
:label: def-universal-set

Let $\Gamma$ be a class of sets, such as $\boldsymbol{\Sigma}^0_\xi$, and
$\Gamma(X)$ the sets in $\Gamma$ that are subsets of $X$. A set
$U\subseteq Y\times X$ is *$Y$-universal* for $\Gamma(X)$ if
$U\in\Gamma(Y\times X)$ and $\{U_y : y\in Y\}=\Gamma(X)$, where
$U_y=\{x : (y,x)\in U\}$ (Definition 22.2 of {cite}`Kechris1995`).
:::

:::{prf:theorem}
:label: thm-universal-sets

Let $X$ be a separable metrizable space and $\xi\geq1$. There is a
$2^{\mathbb{N}}$-universal set for $\boldsymbol{\Sigma}^0_\xi(X)$, and
similarly for $\boldsymbol{\Pi}^0_\xi(X)$ (Theorem 22.3 of {cite}`Kechris1995`).
:::

:::{prf:theorem}
:label: thm-hierarchy-proper

Let $X$ be an uncountable Polish space. For each $1\leq\xi<\omega_1$,
$\boldsymbol{\Sigma}^0_\xi(X)\neq\boldsymbol{\Pi}^0_\xi(X)$. Therefore
$\boldsymbol{\Delta}^0_\xi(X)\subsetneq\boldsymbol{\Sigma}^0_\xi(X)\subsetneq\boldsymbol{\Delta}^0_{\xi+1}(X)$,
and similarly for $\boldsymbol{\Pi}^0_\xi(X)$
(Theorem 22.4 of {cite}`Kechris1995`).
:::

:::{prf:proof}
By {prf:ref}`cor-uncountable-polish` we may assume that
$2^{\mathbb{N}}\subseteq X$. The classes relativise to subspaces:
$\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})=\{A\cap2^{\mathbb{N}} : A\in\boldsymbol{\Sigma}^0_\xi(X)\}$,
and similarly for $\boldsymbol{\Pi}^0_\xi$ (Section 22.A of {cite}`Kechris1995`).
So if $\boldsymbol{\Sigma}^0_\xi(X)=\boldsymbol{\Pi}^0_\xi(X)$, then
$\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})=\boldsymbol{\Pi}^0_\xi(2^{\mathbb{N}})$.
Let $U$ be $2^{\mathbb{N}}$-universal for
$\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})$, by
{prf:ref}`thm-universal-sets`, and let $A=\{y : (y,y)\notin U\}$. Then
$A\in\boldsymbol{\Pi}^0_\xi(2^{\mathbb{N}})=\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})$,
so $A=U_{y_0}$ for some $y_0$, and $y_0\in A$ if and only if $y_0\notin A$, a
contradiction.
:::
