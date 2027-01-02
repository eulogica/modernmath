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
$\boldsymbol{\Delta}^0_\xi(X)=\boldsymbol{\Sigma}^0_\xi(X)\cap\boldsymbol{\Pi}^0_\xi(X)$.
:::

:::{prf:example}
:label: ex-borel-hierarchy-low

$\boldsymbol{\Sigma}^0_1$ and $\boldsymbol{\Pi}^0_1$ are the open and the
closed sets, and $\boldsymbol{\Delta}^0_1$ the clopen sets;
$\boldsymbol{\Sigma}^0_2$ consists of the $F_\sigma$ sets,
$\boldsymbol{\Pi}^0_2$ of the $G_\delta$ sets, $\boldsymbol{\Sigma}^0_3$ of
the $G_{\delta\sigma}$ sets, and $\boldsymbol{\Pi}^0_3$ of the
$F_{\sigma\delta}$ sets.
:::

:::{prf:proposition}
:label: prop-hierarchy-inclusions

Let $X$ be a metrizable space and $1\leq\xi<\omega_1$. Then
$\boldsymbol{\Sigma}^0_\xi(X)\cup\boldsymbol{\Pi}^0_\xi(X)\subseteq\boldsymbol{\Delta}^0_{\xi+1}(X)$,
and
$$
\mathbf{B}(X)=\bigcup_{\xi<\omega_1}\boldsymbol{\Sigma}^0_\xi(X)
=\bigcup_{\xi<\omega_1}\boldsymbol{\Pi}^0_\xi(X)
=\bigcup_{\xi<\omega_1}\boldsymbol{\Delta}^0_\xi(X).
$$
:::

:::{prf:proposition}
:label: prop-hierarchy-closure

For each $\xi\geq1$, the classes $\boldsymbol{\Sigma}^0_\xi$,
$\boldsymbol{\Pi}^0_\xi$, and $\boldsymbol{\Delta}^0_\xi$ are closed under
finite intersections, finite unions, and continuous preimages. Moreover,
$\boldsymbol{\Sigma}^0_\xi$ is closed under countable unions,
$\boldsymbol{\Pi}^0_\xi$ under countable intersections, and
$\boldsymbol{\Delta}^0_\xi$ under complements.
:::

:::{prf:definition} Universal sets
:label: def-universal-set

Let $\Gamma$ be a class of sets, such as $\boldsymbol{\Sigma}^0_\xi$, and
$\Gamma(X)$ the sets in $\Gamma$ that are subsets of $X$. A set
$U\subseteq Y\times X$ is *$Y$-universal* for $\Gamma(X)$ if
$U\in\Gamma(Y\times X)$ and $\{U_y : y\in Y\}=\Gamma(X)$, where
$U_y=\{x : (y,x)\in U\}$.
:::

:::{prf:theorem}
:label: thm-universal-sets

Let $X$ be a separable metrizable space and $\xi\geq1$. There is a
$2^{\mathbb{N}}$-universal set for $\boldsymbol{\Sigma}^0_\xi(X)$, and
similarly for $\boldsymbol{\Pi}^0_\xi(X)$.
:::

:::{prf:theorem}
:label: thm-hierarchy-proper

Let $X$ be an uncountable Polish space. For each $1\leq\xi<\omega_1$,
$\boldsymbol{\Sigma}^0_\xi(X)\neq\boldsymbol{\Pi}^0_\xi(X)$. Therefore
$\boldsymbol{\Delta}^0_\xi(X)\subsetneq\boldsymbol{\Sigma}^0_\xi(X)\subsetneq\boldsymbol{\Delta}^0_{\xi+1}(X)$,
and similarly for $\boldsymbol{\Pi}^0_\xi(X)$.
:::

:::{prf:proof}
By {prf:ref}`cor-uncountable-polish` we may assume that
$2^{\mathbb{N}}\subseteq X$. The classes relativise to subspaces:
$\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})=\{A\cap2^{\mathbb{N}} : A\in\boldsymbol{\Sigma}^0_\xi(X)\}$,
and similarly for $\boldsymbol{\Pi}^0_\xi$.
So if $\boldsymbol{\Sigma}^0_\xi(X)=\boldsymbol{\Pi}^0_\xi(X)$, then
$\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})=\boldsymbol{\Pi}^0_\xi(2^{\mathbb{N}})$.
Let $U$ be $2^{\mathbb{N}}$-universal for
$\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})$, by
{prf:ref}`thm-universal-sets`, and let $A=\{y : (y,y)\notin U\}$. Then
$A\in\boldsymbol{\Pi}^0_\xi(2^{\mathbb{N}})=\boldsymbol{\Sigma}^0_\xi(2^{\mathbb{N}})$,
so $A=U_{y_0}$ for some $y_0$, and $y_0\in A$ if and only if $y_0\notin A$, a
contradiction.
:::

% history

The hierarchy of functions came before that of sets. Baire arranged in the thesis of 1899 the
functions obtained from the continuous ones by pointwise limits into classes indexed by the
countable ordinals {cite:p}`Baire1899`. One year earlier Borel had introduced the sets that are
now called Borel sets, without dividing them into levels {cite:p}`Borel1898`. Lebesgue joined
the two in 1905, showed that the functions of Baire are exactly those for which the preimages of
intervals are Borel, and ranked the Borel sets through the classes of these functions
{cite:p}`Lebesgue1905`. The same memoir proves that no countable stage exhausts the hierarchy,
by enumerating the functions of each class and applying Cantor's diagonal argument. This is the
origin of {prf:ref}`thm-hierarchy-proper` and of its proof (Section 2.3 of
{cite}`Kanamori2012Cantor`).

A recursion that starts from the open sets and does not use functions, as in
{prf:ref}`def-borel-hierarchy`, is in a paper of Hausdorff of 1916. It is written for Euclidean
spaces, and the classes consist in turn of unions and of intersections of sets of lower classes
(p. 431 of {cite}`Hausdorff1916`). In 1919 Hausdorff treated all metric spaces, again through
classes of functions (pp. 307–308 of {cite}`Hausdorff1919`). Kuratowski noted in 1931 that the
preimage of a set of class $\beta$ under a function of class $\alpha$ has the class $\alpha+\beta$
(no. 1, p. 276 of {cite}`Kuratowski1931Fonctions`), and his textbook of 1933 defines the classes of
sets in metric
spaces directly (§26, II and III, pp. 160–161 of {cite}`Kuratowski1933`). Universal
sets, as in {prf:ref}`def-universal-set`, were defined by Lusin in 1925 for the analytic sets
{cite:p}`Lusin1925Diagonale`; Lusin credited them to Lebesgue, whose memoir has parametrisations
of families of functions instead of sets in a product (Section 1H of {cite}`Moschovakis1980`).

Kuratowski and Tarski observed in 1931 that the operations on sets correspond to the connectives
and quantifiers of logic {cite:p}`KuratowskiTarski1931`, and Kuratowski used this to compute the
Borel class of many sets from the form of their definitions {cite:p}`Kuratowski1931`. The
notation $\boldsymbol{\Sigma}^0_\xi$, $\boldsymbol{\Pi}^0_\xi$, and $\boldsymbol{\Delta}^0_\xi$
comes from logic as well. Addison proposed it in 1959, in a paper on the analogy between these
classes and the hierarchies of recursion theory {cite:p}`Addison1959`. In older works the
classes are named by the letters F and G with indices, as in {prf:ref}`ex-borel-hierarchy-low`,
or are called the additive, the multiplicative, and the ambiguous classes, as in the book of
Kuratowski {cite:p}`Kuratowski1966`.

The text follows Sections 11 and 22 of the book of Kechris {cite:p}`Kechris1995`.
