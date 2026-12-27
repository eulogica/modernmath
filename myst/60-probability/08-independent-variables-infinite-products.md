(sec-independent-variables-infinite-products)=
# Infinite products of probability spaces and independent random variables

A sequence of experiments that do not influence each other is described by independent random variables. The product of the distributions
of the single experiments gives a probability space for the whole sequence. For example, infinitely many tosses of a coin are described by
a measure on the set of all sequences of zeros and ones.

This page contains, as its main results, the theorem that every family of probability measures has a product, without any assumption on
the spaces or on the number of factors ({prf:ref}`thm-infinite-product-measures`), and the theorem that random variables are
independent if and only if their joint distribution is the product of their distributions, with the consequence that independent random
variables with given distributions exist ({prf:ref}`thm-independent-variables-and-products`).

It also contains the rules for infinite products ({prf:ref}`prop-rules-for-infinite-products`); the measure for infinitely many
tosses of a coin ({prf:ref}`ex-infinite-coin-tossing`); and random subsets of a set and random graphs
({prf:ref}`def-random-subset` and {prf:ref}`prop-random-subsets-and-graphs`).

**Conventions.** On this page $(X_i,\mathcal{A}_i,\mu_i)_{i\in I}$ is a family of probability spaces with an arbitrary index set
$I$. As on [](#sec-kolmogorov-extension-theorem), we write $X_J=\prod_{i\in J}X_i$ for $J\subseteq I$, with the product
$\sigma$-algebra $\mathcal{A}_J$, and $p_J\colon X_I\to X_J$ for the map $x\mapsto(x_i)_{i\in J}$. We put $X=X_I$ and
$\mathcal{A}=\mathcal{A}_I$. The product of infinitely many numbers $a_i\in[0,1]$ is the infimum of the products of finitely many of them.

(sec-ivp-products)=
## Infinite products of measures

:::{prf:theorem} Products of arbitrarily many probability measures
:label: thm-infinite-product-measures

Let $(X_i,\mathcal{A}_i,\mu_i)_{i\in I}$ be a family of probability spaces. There is exactly one measure $\mu$ on the product
$\sigma$-algebra of $X=\prod_{i\in I}X_i$ such that

$$
\mu(\{x\in X:x_i\in A_i\text{ for all }i\in J\})=\prod_{i\in J}\mu_i(A_i)
$$

for every finite set $J\subseteq I$ and all $A_i\in\mathcal{A}_i$. It is a probability measure. We call it the *product* of the
measures $\mu_i$ and denote it by $\bigotimes_{i\in I}\mu_i$.
:::

:::{prf:proof}
For a finite set $J$ let $\mu_J$ be the product of the measures $\mu_i$ with $i\in J$ ({prf:ref}`thm-finite-products-of-measures`). For
finite sets $J\subseteq K$ the image of $\mu_K$ under the projection to $X_J$ has the values $\prod_{i\in J}\mu_i(A_i)$ on the products of
measurable sets, so it is $\mu_J$. Hence the measures $\mu_J$ form a projective family. A measure $\mu$ has the property in the theorem if
and only if it is a projective limit of this family. So by {prf:ref}`prop-content-of-projective-family` there is at most one, and
there is one if the content $\lambda$ on the measurable cylinders with $\lambda(p_J^{-1}(B))=\mu_J(B)$ is countably additive. By
{prf:ref}`thm-countably-additive-contents` it is enough to show the following: if $A_1\supseteq A_2\supseteq\dots$ are measurable
cylinders and $\varepsilon>0$ is a number with $\lambda(A_n)\geq\varepsilon$ for all $n$, then $\bigcap_nA_n\neq\varnothing$.

If there is one finite set $J$ with $A_n=p_J^{-1}(B_n)$ for all $n$, this holds because $\mu_J$ is a measure. Otherwise there is a sequence
$i_1,i_2,\dots$ of distinct indices such that every $A_n$ has the form $p_J^{-1}(B)$ with a finite set $J$ of members of the sequence. We
put the set $X$ in front of the sequence $(A_n)$ and repeat each set sufficiently often, so that we may assume that $A_n$ depends only on
the coordinates with the indices $i_1,\dots,i_n$. For a cylinder $A$ and points $y_j\in X_{i_j}$ with $j\leq k$ let $A(y_1,\dots,y_k)$ be
the set of all $x\in X$ with the following property: if we replace the coordinates $x_{i_1},\dots,x_{i_k}$ of $x$ by $y_1,\dots,y_k$, we
obtain a point of $A$. This is a measurable cylinder, and by integration over one variable ({prf:ref}`thm-partial-integration`)

$$
\lambda(A(y_1,\dots,y_k))=\int\lambda(A(y_1,\dots,y_k,y))\,d\mu_{i_{k+1}}(y)\qquad(k\geq0) .
$$

We construct points $y_1,y_2,\dots$ such that $\lambda(A_n(y_1,\dots,y_k))\geq\varepsilon$ for all $n$ and $k$. For $k=0$ this is the
assumption. Suppose that $y_1,\dots,y_k$ have been found. The functions $f_n(y)=\lambda(A_n(y_1,\dots,y_k,y))$ decrease with $n$, and
their integrals are at least $\varepsilon$. By the dominated convergence theorem the integral of their limit $f$ is at least
$\varepsilon$. So there is a point $y_{k+1}$ with $f(y_{k+1})\geq\varepsilon$, as claimed.

The set $X$ is not empty, because $\lambda(A_1)>0$. Let $x\in X$ be a point with $x_{i_k}=y_k$ for all $k$. Since $A_n$ depends only on
the first $n$ indices of the sequence, the set $A_n(y_1,\dots,y_n)$ is either empty or equal to $X$. Its content is positive, so it is
$X$, and $x\in A_n$. This holds for all $n$, so $x\in\bigcap_nA_n$.
:::

For complete separable metric spaces $X_i$ the theorem is a case of Kolmogorov's extension theorem
({prf:ref}`thm-kolmogorov-extension`). The proof above does not use a topology. The hypothesis that all $\mu_i$ are probability measures
is necessary: the formula of the theorem gives $\mu(X)=1$ for $J=\emptyset$, and $\mu(X)=\mu_i(X_i)$ for $J=\{i\}$ and $A_i=X_i$.

:::{prf:proposition} Rules for infinite products
:label: prop-rules-for-infinite-products

Let $(X_i,\mathcal{A}_i,\mu_i)_{i\in I}$ be a family of probability spaces with the product measure $\mu=\bigotimes_{i\in I}\mu_i$.

1. If $J$ is a countable subset of $I$ and $A_i\in\mathcal{A}_i$ for $i\in J$, then

   $$
   \mu(\{x\in X:x_i\in A_i\text{ for all }i\in J\})=\prod_{i\in J}\mu_i(A_i) .
   $$

1. For every subset $J$ of $I$ the image of $\mu$ under the map $x\mapsto(x_i)_{i\in J}$ is $\bigotimes_{i\in J}\mu_i$. For a finite
   set $J$ this is the product of finitely many measures.
1. Let $f_i\colon X_i\to Y_i$ be measurable maps to measurable spaces. The image of $\mu$ under the map $x\mapsto(f_i(x_i))_{i\in I}$
   is the product of the image measures $(f_i)_{*}\mu_i$.
1. Let $I$ be the disjoint union of sets $I_k$ with $k\in K$. If we identify $\prod_{i\in I}X_i$ with
   $\prod_{k\in K}\big(\prod_{i\in I_k}X_i\big)$, then $\bigotimes_{i\in I}\mu_i=\bigotimes_{k\in K}\big(\bigotimes_{i\in I_k}\mu_i\big)$.
:::

:::{prf:proof}
(1) For an infinite set $J$ choose finite sets $J_1\subseteq J_2\subseteq\dots$ with the union $J$. The set on the left-hand side is the
intersection of the decreasing sequence of the sets for $J_n$, and the numbers $\prod_{i\in J_n}\mu_i(A_i)$ decrease to the infimum. (2)
and (3) The image measures have the values that characterise the product measures in {prf:ref}`thm-infinite-product-measures`, since
$\mu_i(f_i^{-1}(B))=((f_i)_{*}\mu_i)(B)$. (4) Both products of $\sigma$-algebras are generated by the sets $\{x:x_i\in A\}$ with $i\in I$
and $A\in\mathcal{A}_i$. For a finite set $J\subseteq I$ the set $\{x:x_i\in A_i\text{ for }i\in J\}$ has the measure
$\prod_k\prod_{i\in J\cap I_k}\mu_i(A_i)$ with respect to the measure on the right-hand side, and
{prf:ref}`thm-infinite-product-measures` applies.
:::

(sec-ivp-independent)=
## Independent random variables with given distributions

:::{prf:theorem} Independence and product measures
:label: thm-independent-variables-and-products

1. Let $(X_i)_{i\in I}$ be a family of random variables on a probability space, where $X_i$ has values in a measurable space $E_i$ and
   the distribution $\mu_i$. The family is independent if and only if the random variable $(X_i)_{i\in I}$ with values in
   $\prod_{i\in I}E_i$ has the distribution $\bigotimes_{i\in I}\mu_i$.
1. For every family $(E_i,\mathcal{E}_i,\mu_i)_{i\in I}$ of probability spaces there are a probability space and an independent family
   $(X_i)_{i\in I}$ of random variables on it such that $X_i$ has the distribution $\mu_i$. One can take the coordinates on the product
   space $\big(\prod_{i\in I}E_i,\bigotimes_{i\in I}\mu_i\big)$.
1. For every probability measure $\mu$ there is a sequence of independent random variables that all have the distribution $\mu$.
:::

:::{prf:proof}
(1) The map $(X_i)_{i\in I}$ is measurable by {prf:ref}`prop-maps-into-products`. The family is independent if and only if

$$
P(X_i\in A_i\text{ for all }i\in J)=\prod_{i\in J}P(X_i\in A_i)=\prod_{i\in J}\mu_i(A_i)
$$

for all finite sets $J\subseteq I$ and all measurable sets $A_i$. This is the property that characterises the product measure. (2) The
family of the coordinates is the identity of the product space, and its distribution is the product measure. The coordinate $x\mapsto x_i$
has the distribution $\mu_i$. So (1) applies. (3) This is the case $I=\{1,2,\dots\}$ of (2) with $\mu_i=\mu$ for all $i$.
:::

:::{prf:example} Infinitely many tosses of a coin
:label: ex-infinite-coin-tossing

Let $p\in[0,1]$, and let $\beta_p$ be the product measure on $\{0,1\}^{\mathbb{N}}$ for which every factor is the Bernoulli distribution
with the parameter $p$.

1. If $0<p<1$, then $\beta_p(\{x\})=0$ for every sequence $x$.
1. The image of $\beta_{1/2}$ under the map $x\mapsto\sum_{n\geq0}x_n2^{-n-1}$ is Lebesgue measure on $[0,1]$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-infinite-products`(1) the measure of $\{x\}$ is a product of infinitely many factors that are at
most $\max(p,1-p)<1$. (2) Let $d_1,d_2,\dots$ be the binary digits on $[0,1)$ with Lebesgue measure. They are independent and have the
Bernoulli distribution with the parameter $\frac12$ ({prf:ref}`ex-binary-digits`). So the sequence $(d_1,d_2,\dots)$ has the
distribution $\beta_{1/2}$ by {prf:ref}`thm-independent-variables-and-products`(1). The map in the statement sends this sequence to
$\sum_nd_n(t)2^{-n}=t$.
:::

(sec-ivp-random-subsets)=
## Random subsets and random graphs

:::{prf:definition} Random subsets and random graphs
:label: def-random-subset

Let $p\in[0,1]$.

1. Let $U$ be a set. We identify a subset of $U$ with its indicator function, a point of $\{0,1\}^U$. A random variable $S$ with values
   in the set of all subsets of $U$ is a *random subset with the density* $p$ if its distribution is the product
   $\bigotimes_{u\in U}\beta$, where $\beta$ is the Bernoulli distribution with the parameter $p$. In other words, the events $u\in S$ for
   $u\in U$ are independent, and each of them has the probability $p$.
1. Let $V$ be a set. A *binomial random graph* on $V$ with the edge probability $p$ is a random graph with the vertex set $V$
   whose set of edges is a random subset with the density $p$ of the set of all pairs $\{v,w\}$ of distinct points of $V$.
:::

:::{prf:proposition} Finite random subsets and graphs
:label: prop-random-subsets-and-graphs

Let $p\in[0,1]$.

1. Let $U$ be a set with $n$ elements, and let $S$ be a random subset of $U$ with the density $p$. For every $T\subseteq U$ the
   probability of $S=T$ is $p^{|T|}(1-p)^{n-|T|}$. The number $|S|$ of elements has the binomial distribution with the parameters $n$
   and $p$.
1. Let $V$ be a set with $n$ elements, and let $N=\frac{n(n-1)}2$. A binomial random graph on $V$ with the edge probability $p$ is
   equal to a given graph with $m$ edges with the probability $p^m(1-p)^{N-m}$. The number of its edges has the binomial distribution with
   the parameters $N$ and $p$. For $p=\frac12$ it is uniformly distributed on the set of the $2^N$ graphs with the vertex set $V$.
:::

:::{prf:proof}
(1) The first claim is the formula for the product measure, since $S=T$ means that $u\in S$ for the $u\in T$ and $u\notin S$ for the other
$u$. The number $|S|$ is the sum of the $n$ independent indicator variables of the events $u\in S$, and
{prf:ref}`thm-binomial-distribution` applies. (2) This is (1) for the set of the $N$ pairs of points.
:::

% history

The theorem on infinite products is due to Łomnicki and Ulam, who proved it in 1934 for sequences of spaces with a countably additive
measure (Théorème 2, p. 252 of {cite}`LomnickiUlam1934`). They mention that their results on products had been presented in 1932, and they
derive from the theorem uniform statements of the main theorems on independent variables (pp. 237–240 of {cite}`LomnickiUlam1934`). Kallenberg
notes that no assumptions on a topology are needed for independent random elements, in contrast to the theorem of Kolmogorov on general
joint distributions, and that Ionescu Tulcea extended the result to sequences of conditional distributions (p. 859 of {cite}`Kallenberg2021`).

According to Kallenberg, Borel was the first to use countably additive probability measures, and constructed random variables as
measurable functions on the unit interval with Lebesgue measure (p. 855 of {cite}`Kallenberg2021`). Billingsley constructs independent
sequences of real random variables in this way, from the binary digits of one number (Theorem 20.4, p. 265 of {cite}`Billingsley1995`). Gilbert
studied in 1959 the random graphs that arise from independent random choices for all pairs of points, and estimated the probability that
such a graph is connected (pp. 1141–1144 of {cite}`Gilbert1959`).

The text follows Mathlib and Kallenberg (Chapter 8 of {cite}`Kallenberg2021`). Mathlib proves the theorem for sequences with the theorem of
Ionescu Tulcea, and then for arbitrary families by an argument with contents that is close to the one above.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability`: the files
`ProductMeasure.lean` and `Independence/InfinitePi.lean` (by Etienne Marion), `HasLawExists.lean` (by David
Ledvinka), and `Distributions/SetBernoulli.lean` and `Combinatorics/BinomialRandomGraph/Defs.lean` (by Yaël Dillies).
