(sec-finite-products-of-measures)=
# Finite products and Lebesgue measure on Euclidean space

A product of two measures can be multiplied by a third one, and so on. The result does not depend on the order in which the factors are
taken, and it is best described as one measure on a product with finitely many factors. The most important example is Lebesgue measure on
$\mathbb{R}^n$, the product of $n$ copies of the length on the line, which gives every box the product of its side lengths as its measure.
This page constructs these products, shows how to integrate over some of the variables and in any order, and characterises Lebesgue
measure on $\mathbb{R}^n$ by its invariance under translations.

This page contains, as its main results, the existence and uniqueness of finite products ({prf:ref}`thm-finite-products-of-measures`),
the theorem on iterated integrals in several variables ({prf:ref}`thm-partial-integration`), and the characterisation of Lebesgue
measure on $\mathbb{R}^n$ ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`).

It also contains the rules for regrouping the factors and for images, restrictions, and null sets
({prf:ref}`prop-rules-for-finite-products`); integration over some of the variables ({prf:ref}`def-partial-integration`);
integrals of products of functions of one variable each ({prf:ref}`cor-integrals-of-products-of-functions`); the definition of
Lebesgue measure on $\mathbb{R}^n$ ({prf:ref}`def-lebesgue-measure-on-euclidean-space`); and null sets in $\mathbb{R}^n$
({prf:ref}`prop-null-sets-in-euclidean-space`).

**Conventions.** Throughout, $I$ is a finite set, $(X_i,\mathcal{A}_i,\mu_i)$ is a $\sigma$-finite measure space for every
$i\in I$, and $X=\prod_{i\in I}X_i$ has the product $\sigma$-algebra $\bigotimes_{i\in I}\mathcal{A}_i$. For $J\subseteq I$ we write
$X_J=\prod_{j\in J}X_j$, and $x_J=(x_j)_{j\in J}$ is the restriction of a point $x\in X$ to $J$. We identify $X$ with
$X_J\times X_{I\setminus J}$. If $I$ is empty, then $X$ has exactly one point, and an empty product of numbers is $1$. As before
$0\cdot\infty=0$, and $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$.

(sec-fp-products)=
## Products of finitely many measures

:::{prf:theorem} Finite products of measures
:label: thm-finite-products-of-measures

There is exactly one measure $\mu$ on $X=\prod_{i\in I}X_i$ with

$$
\mu\Big(\prod_{i\in I}A_i\Big)=\prod_{i\in I}\mu_i(A_i)
$$

for all sets $A_i\in\mathcal{A}_i$ ($i\in I$). It is the *product* $\bigotimes_{i\in I}\mu_i$ of the measures $\mu_i$. It is
$\sigma$-finite, and it is finite if all the measures $\mu_i$ are finite.
:::

:::{prf:proof}
We prove the existence by induction on the number of elements of $I$. If $I$ is empty, then $X$ has one point, and $\mu$ is the measure
that gives it the value $1$. Otherwise choose $j\in I$, let $\mu'$ be the product of the measures $\mu_i$ with $i\neq j$, and let $\mu$ be
the image of $\mu_j\otimes\mu'$ under the bijection $X_j\times X_{I\setminus\{j\}}\to X$. This bijection and its inverse are measurable by
{prf:ref}`prop-maps-into-products`(1). By {prf:ref}`thm-product-measure` the measure $\mu$ is $\sigma$-finite and has the
required values. The last claim is clear from the value at $X$.

For the uniqueness let $X_i$ be the union of an increasing sequence of sets $X_{i,n}\in\mathcal{A}_i$ of finite measure. Then $X$ is the
union of the boxes $\prod_iX_{i,n}$, and these have finite measure. The boxes $\prod_iA_i$ form a $\pi$-system that generates the product
$\sigma$-algebra. So the claim follows from {prf:ref}`thm-uniqueness-of-measures`.
:::

:::{prf:proposition} Rules for finite products of measures
:label: prop-rules-for-finite-products

Let $\mu=\bigotimes_{i\in I}\mu_i$.

1. Let $J\subseteq I$. Under the identification of $X$ with $X_J\times X_{I\setminus J}$ we have
   $\mu=\big(\bigotimes_{i\in J}\mu_i\big)\otimes\big(\bigotimes_{i\in I\setminus J}\mu_i\big)$. For two factors, $\mu$ is the product
   measure of {prf:ref}`def-product-measure`.
1. Let $e\colon I'\to I$ be a bijection. Then the bijection $(x_i)_{i\in I}\mapsto(x_{e(k)})_{k\in I'}$ takes $\mu$ to the product of
   the measures $\mu_{e(k)}$ with $k\in I'$.
1. Let $\varphi_i\colon X_i\to Y_i$ be measurable maps such that the measures $(\varphi_i)_{*}\mu_i$ are $\sigma$-finite. Then the map
   $(x_i)_i\mapsto(\varphi_i(x_i))_i$ takes $\mu$ to $\bigotimes_{i\in I}(\varphi_i)_{*}\mu_i$.
1. $\mu|_{\prod_iA_i}=\bigotimes_{i\in I}\mu_i|_{A_i}$ for all sets $A_i\in\mathcal{A}_i$. The image of $\mu$ under the coordinate map
   $X\to X_j$ is $\big(\prod_{i\neq j}\mu_i(X_i)\big)\mu_j$.
1. If a statement about $x_j\in X_j$ holds almost everywhere for $\mu_j$, then it holds for the coordinate $x_j$ of almost every
   $x\in X$. So if $f_i=g_i$ almost everywhere on $X_i$ for every $i\in I$, then $(f_i(x_i))_{i\in I}=(g_i(x_i))_{i\in I}$ for almost every
   $x\in X$.
:::

:::{prf:proof}
In (1), (2), and (3), and in the first claim of (4), one compares two measures, of which the one on the right-hand side is the product of
$\sigma$-finite measures. The two measures have the same values at the boxes $\prod_iA_i$, and so they are equal by the uniqueness in
{prf:ref}`thm-finite-products-of-measures`. The second claim of (4) is the value of $\mu$ at the box $\{x:x_j\in A\}$ with
$A\in\mathcal{A}_j$. If $\mu_j(A)=0$, this value is $0$, because one factor of the product is $0$. This gives the first claim of (5), and
the second one follows since $I$ is finite.
:::

(sec-fp-partial-integration)=
## Integration over some of the variables

:::{prf:definition} Integration over some of the variables
:label: def-partial-integration

Let $f\colon X\to[0,\infty]$ be measurable, and let $J\subseteq I$. The function $\int_Jf\colon X\to[0,\infty]$ is defined by

$$
\Big(\int_Jf\Big)(x)=\int f(y,x_{I\setminus J})\,d\Big(\bigotimes_{j\in J}\mu_j\Big)(y),
$$

where $(y,x_{I\setminus J})$ is the point of $X$ with the coordinates $y_j$ for $j\in J$ and $x_i$ for $i\in I\setminus J$.
:::

The value of $\int_Jf$ at $x$ does not depend on the coordinates $x_j$ with $j\in J$, but it is convenient to regard $\int_Jf$ as a
function on $X$, so that one can integrate again.

:::{prf:theorem} Iterated integrals in several variables
:label: thm-partial-integration

Let $\mu=\bigotimes_{i\in I}\mu_i$, and let $f\colon X\to[0,\infty]$ be measurable.

1. For every $J\subseteq I$ the function $\int_Jf$ is measurable. The function $\int_\emptyset f$ is $f$, and $\int_If$ is the constant
   $\int f\,d\mu$.
1. If $J$ and $K$ are disjoint subsets of $I$, then $\int_{J\cup K}f=\int_J\int_Kf=\int_K\int_Jf$.
1. Let $I=\{1,\dots,n\}$. Then

   $$
   \int f\,d\mu=\int\cdots\int f(x_1,\dots,x_n)\,d\mu_1(x_1)\cdots\,d\mu_n(x_n),
   $$

   and the integrations can be carried out in any order. The same holds for a function $f\colon X\to\mathbb{K}$ that is integrable for $\mu$,
   where each of the successive integrals is defined for almost all values of the remaining variables.
:::

:::{prf:proof}
(1) Under the identification of $X$ with $X_{I\setminus J}\times X_J$ the function $z\mapsto\int f(y,z)\,d(\bigotimes_{j\in J}\mu_j)(y)$
on $X_{I\setminus J}$ is measurable by {prf:ref}`lem-measures-of-sections`, and $\int_Jf$ is its composition with the coordinate map
$x\mapsto x_{I\setminus J}$. The other claims are clear.

(2) We fix $x\in X$ and consider the measurable function $(y,z)\mapsto f(y,z,x_{I\setminus(J\cup K)})$ on $X_J\times X_K$. By
{prf:ref}`prop-rules-for-finite-products`(1) the measure $\bigotimes_{i\in J\cup K}\mu_i$ is the product of the measures for $J$
and for $K$. So the claim is Tonelli's theorem.

(3) For nonnegative functions this follows from (2) by induction, with the sets $\{1\},\{2\},\dots$ in any order. For integrable functions
it follows in the same way from Fubini's theorem. The function that remains after an integration over one variable is defined almost
everywhere, and it is integrable for the product of the remaining measures.
:::

:::{prf:corollary} Integrals of products of functions
:label: cor-integrals-of-products-of-functions

For every $i\in I$ let $f_i$ be a measurable function on $X_i$ with values in $[0,\infty]$, or for every $i\in I$ let
$f_i\colon X_i\to\mathbb{K}$ be integrable for $\mu_i$. Then

$$
\int\prod_{i\in I}f_i(x_i)\,d\Big(\bigotimes_{i\in I}\mu_i\Big)(x)=\prod_{i\in I}\int f_i\,d\mu_i,
$$

and in the second case the function $x\mapsto\prod_if_i(x_i)$ is integrable. If the functions $f_i$ have values in $[0,\infty)$, then
$\bigotimes_{i\in I}f_i\mu_i$ has the density $x\mapsto\prod_if_i(x_i)$ with respect to $\bigotimes_{i\in I}\mu_i$.
:::

:::{prf:proof}
For two factors these are parts (6) and (4) of {prf:ref}`prop-rules-for-product-measures`. The general case follows by induction,
with {prf:ref}`prop-rules-for-finite-products`(1). The measures $f_i\mu_i$ are $\sigma$-finite by
{prf:ref}`prop-finiteness-of-measures-with-density`(2).
:::

(sec-fp-lebesgue-measure)=
## Lebesgue measure on Euclidean space

:::{prf:definition} Lebesgue measure on Euclidean space
:label: def-lebesgue-measure-on-euclidean-space

For $n\geq0$, *Lebesgue measure* $\lambda_n$ on $\mathbb{R}^n$ is the product of $n$ copies of Lebesgue measure on $\mathbb{R}$. It
is defined on the Borel sets of $\mathbb{R}^n$, by {prf:ref}`prop-borel-sets-of-products`(2). The members of the domain of its
completion are the *Lebesgue measurable* subsets of $\mathbb{R}^n$. The integral of a function $f$ with respect to $\lambda_n$ is
also written $\int f(x)\,dx$.
:::

:::{prf:theorem} Characterisation of Lebesgue measure on Euclidean space
:label: thm-lebesgue-measure-on-euclidean-space

Let $n\geq1$.

1. Lebesgue measure $\lambda_n$ is the only measure on the Borel sets of $\mathbb{R}^n$ that has the value $\prod_i(b_i-a_i)$ at the
   box $\prod_i[a_i,b_i]$ for all real numbers $a_i\leq b_i$ with $1\leq i\leq n$.
1. $\lambda_n$ is invariant under translations. If $\mu$ is a measure on the Borel sets of $\mathbb{R}^n$ that is invariant under
   translations, and $c=\mu([0,1)^n)$ is finite, then $\mu=c\lambda_n$.
1. If $c_1,\dots,c_n$ are nonzero real numbers, and $S(x)=(c_1x_1,\dots,c_nx_n)$, then $\lambda_n(S(A))=|c_1\cdots c_n|\,\lambda_n(A)$
   for every Borel set $A$. In particular $\lambda_n(tA)=|t|^n\lambda_n(A)$ for every real number $t\neq0$.
:::

:::{prf:proof}
(1) The product has these values. The closed boxes and the empty set form a $\pi$-system. It generates the Borel sets, since every open
set is the union of the closed boxes with rational corners that it contains. The space $\mathbb{R}^n$ is the union of the boxes
$[-k,k]^n$, which have finite measure. So the uniqueness follows from {prf:ref}`thm-uniqueness-of-measures`.

(2) A translation of $\mathbb{R}^n$ is a product of translations of $\mathbb{R}$, and these preserve Lebesgue measure on $\mathbb{R}$. So
the first claim is {prf:ref}`prop-rules-for-finite-products`(3). Now let $\mu$ be invariant under translations with $c<\infty$, and
let $m\geq1$. The cube $[0,1)^n$ is the disjoint union of $m^n$ translates of the cube $[0,\frac1m)^n$, and so
$\mu([0,\frac1m)^n)=cm^{-n}=c\lambda_n([0,\frac1m)^n)$. A box $\prod_i[a_i,b_i)$ with rational numbers $a_i\leq b_i$ is a finite disjoint
union of translates of such a cube, if $m$ is a common denominator of the numbers $a_i$ and $b_i$. Hence $\mu$ and $c\lambda_n$ have the
same finite values at these boxes. The boxes form a $\pi$-system that generates the Borel sets, and $\mathbb{R}^n$ is the union of
countably many of them. By {prf:ref}`thm-uniqueness-of-measures` we have $\mu=c\lambda_n$.

(3) The measure $A\mapsto\lambda_n(S(A))$ is invariant under translations, because $S(A+x)=S(A)+S(x)$. The set $S([0,1)^n)$ is a product
of intervals of the lengths $|c_i|$, and so its measure is $|c_1\cdots c_n|$. The claim follows from (2).
:::

:::{prf:proposition} Null sets in Euclidean space
:label: prop-null-sets-in-euclidean-space

Let $n\geq1$. The following subsets of $\mathbb{R}^n$ are null sets of $\lambda_n$.

1. The graph $\{(x,f(x)):x\in\mathbb{R}^{n-1}\}$ of a Borel measurable function $f\colon\mathbb{R}^{n-1}\to\mathbb{R}$.
1. Every affine subspace of $\mathbb{R}^n$ that is not equal to $\mathbb{R}^n$.
1. The difference of the boxes $\prod_i[a_i,b_i]$ and $\prod_i(a_i,b_i)$, for real numbers $a_i\leq b_i$. So all the boxes between
   these two have the measure $\prod_i(b_i-a_i)$.
:::

:::{prf:proof}
(1) The graph is a Borel set, because it is the set where the measurable functions $(x,t)\mapsto f(x)$ and $(x,t)\mapsto t$ are equal. Its
section at every $x\in\mathbb{R}^{n-1}$ has one element, and so it is a null set in $\mathbb{R}$. By
{prf:ref}`prop-null-sets-in-products`(1), with $\lambda_n=\lambda_{n-1}\otimes\lambda_1$, the graph is a null set.

(2) Such a subspace is contained in a hyperplane $\{x:c_1x_1+\dots+c_nx_n=b\}$ with $c_j\neq0$ for some $j$. After a permutation of the
coordinates, which preserves $\lambda_n$ by {prf:ref}`prop-rules-for-finite-products`(2), we may assume that $j=n$. Then the
hyperplane is the graph of the continuous function $(b-c_1x_1-\dots-c_{n-1}x_{n-1})/c_n$.

(3) The difference is contained in the union of the $2n$ hyperplanes $\{x_i=a_i\}$ and $\{x_i=b_i\}$. The outer box has the measure
$\prod_i(b_i-a_i)$.
:::

% history

Lebesgue treated in his thesis, after the line, the measure and the integral in the plane, and he noted that the considerations extend to
spaces of any number of dimensions (nos. 10 and 36–39 of {cite}`Lebesgue1902`); his memoir of 1910 is devoted to functions of several
variables {cite:p}`Lebesgue1910`. The product of finitely many $\sigma$-finite measures is sketched by Cohn (p. 149 of {cite}`Cohn2013`) and by
Kallenberg (p. 26 of {cite}`Kallenberg2021`). Cohn constructs Lebesgue measure on $\mathbb{R}^n$ first, by means of an outer measure, and he
then shows that it is a product (Example 5.1.5 of {cite}`Cohn2013`); the characterisation by translations is his Proposition 1.4.5. The
notation for the integration over some of the variables is that of Mathlib, in a simpler form.

% formalisation-note

The formalisation links on this page point to Mathlib, where finite products of measures are treated in
`Mathlib/MeasureTheory/Constructions/Pi.lean` (by Floris van Doorn), integrals of products of functions in
`Mathlib/MeasureTheory/Integral/Pi.lean` (by Xavier Roblot), the integration over some of the variables in
`Mathlib/MeasureTheory/Integral/Marginal.lean` (by Floris van Doorn and Heather Macbeth), and Lebesgue measure on $\mathbb{R}^n$
in the directory `Mathlib/MeasureTheory/Measure/Lebesgue` (by Johannes Hölzl, Sébastien Gouëzel, and Yury Kudryashov).
