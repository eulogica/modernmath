(sec-analytic)=
# Analytic and coanalytic sets

Continuous images of Borel sets need not be Borel. They form the class of
analytic sets, the next step of complexity after the Borel sets. Souslin's
theorem identifies the Borel sets as the analytic sets with analytic
complements, and it is the main tool for showing that a set is Borel.

:::{prf:definition} Analytic and coanalytic sets
:label: def-analytic

Let $X$ be a Polish space. A set $A\subseteq X$ is *analytic* if there are
a Polish space $Y$ and a continuous map $f\colon Y\to X$ with $f(Y)=A$
(Definition 14.1 of {cite}`Kechris1995`). The class of analytic subsets of $X$ is
denoted by $\boldsymbol{\Sigma}^1_1(X)$. A set is *coanalytic* if its
complement is analytic; these sets form the class
$\boldsymbol{\Pi}^1_1(X)$, and
$\boldsymbol{\Delta}^1_1(X)=\boldsymbol{\Sigma}^1_1(X)\cap\boldsymbol{\Pi}^1_1(X)$.
In a standard Borel space $X$, the analytic sets are the images of standard
Borel spaces under Borel maps into $X$ (Exercise 14.6 of {cite}`Kechris1995`).
:::

:::{prf:proposition}
:label: prop-analytic-projections

Let $X$ be a Polish space and $A\subseteq X$. The following are equivalent
(Exercise 14.3 of {cite}`Kechris1995`).

1. $A$ is analytic.
1. There are a Polish space $Y$ and a Borel set $B\subseteq X\times Y$ with
   $A=\mathrm{proj}_X(B)$.
1. There is a closed set $F\subseteq X\times\mathcal{N}$ with
   $A=\mathrm{proj}_X(F)$.
:::

:::{prf:proposition}
:label: prop-analytic-closure

Let $X,Y$ be Polish spaces. Countable unions and countable intersections of
analytic subsets of $X$ are analytic. If $f\colon X\to Y$ is Borel and
$A\subseteq X$, $B\subseteq Y$ are analytic, then $f(A)$ and $f^{-1}(B)$ are
analytic (Proposition 14.4 of {cite}`Kechris1995`). Every Borel set is analytic
(Section 14.A of {cite}`Kechris1995`).
:::

:::{prf:theorem} Souslin
:label: thm-analytic-not-borel

Let $X$ be an uncountable Polish space. Then there is an analytic subset of
$X$ that is not Borel, that is, $\mathbf{B}(X)\subsetneq\boldsymbol{\Sigma}^1_1(X)$
(Theorem 14.2 of {cite}`Kechris1995`).
:::

:::{prf:theorem} Lusin separation theorem
:label: thm-lusin-separation

Let $X$ be a standard Borel space and $A,B\subseteq X$ disjoint analytic sets.
Then there is a Borel set $C\subseteq X$ separating $A$ from $B$, that is,
$A\subseteq C$ and $C\cap B=\emptyset$ (Theorem 14.7 of {cite}`Kechris1995`).
:::

:::{prf:theorem} Souslin
:label: thm-souslin

Let $X$ be a standard Borel space. Then
$\mathbf{B}(X)=\boldsymbol{\Delta}^1_1(X)$: a subset of $X$ is Borel if and
only if it is both analytic and coanalytic (Theorem 14.11 of {cite}`Kechris1995`).
:::

:::{prf:proof}
Borel sets are analytic by {prf:ref}`prop-analytic-closure`, and so are
their complements. Conversely, if $A$ and $X\setminus A$ are analytic,
{prf:ref}`thm-lusin-separation` gives a Borel set $C$ with
$A\subseteq C$ and $C\cap(X\setminus A)=\emptyset$, so $A=C$.
:::

:::{prf:theorem}
:label: thm-borel-graph

Let $X,Y$ be standard Borel spaces and $f\colon X\to Y$. The following are
equivalent: $f$ is Borel; the graph of $f$ is Borel; the graph of $f$ is
analytic. In particular, every Borel bijection between standard Borel spaces
is a Borel isomorphism (Theorem 14.12 of {cite}`Kechris1995`).
:::

:::{prf:proof}
It suffices to show that $f$ is Borel when its graph $G$ is analytic, since a
Borel map has a Borel graph. If $A\subseteq Y$ is Borel, then
$f^{-1}(A)=\mathrm{proj}_X(G\cap(X\times A))$ and
$X\setminus f^{-1}(A)=\mathrm{proj}_X(G\cap(X\times(Y\setminus A)))$ are both
analytic, so $f^{-1}(A)$ is Borel by {prf:ref}`thm-souslin`.
:::

:::{prf:theorem} Perfect set theorem for analytic sets
:label: thm-perfect-set-analytic

Let $X$ be a Polish space and $A\subseteq X$ an analytic set. Either $A$ is
countable or $A$ contains a homeomorphic copy of $2^{\mathbb{N}}$. Kechris
attributes the theorem to Souslin (Exercise 14.13 of {cite}`Kechris1995`).
:::
