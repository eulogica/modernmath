(sec-analytic)=
# Analytic and coanalytic sets

Continuous images of Borel sets need not be Borel. They form the class of
analytic sets, the next step of complexity after the Borel sets. Souslin's
theorem identifies the Borel sets as the analytic sets with analytic
complements, and it is the main tool for showing that a set is Borel. One
consequence is that a Borel map from a standard Borel space onto a countably
separated space determines the measurable sets of that space
({prf:ref}`thm-borel-surjection`).

:::{prf:definition} Analytic and coanalytic sets
:label: def-analytic

Let $X$ be a Polish space. A set $A\subseteq X$ is *analytic* if there are
a Polish space $Y$ and a continuous map $f\colon Y\to X$ with $f(Y)=A$. The class of analytic subsets of $X$ is
denoted by $\boldsymbol{\Sigma}^1_1(X)$. A set is *coanalytic* if its
complement is analytic; these sets form the class
$\boldsymbol{\Pi}^1_1(X)$, and
$\boldsymbol{\Delta}^1_1(X)=\boldsymbol{\Sigma}^1_1(X)\cap\boldsymbol{\Pi}^1_1(X)$.
In a standard Borel space $X$, the analytic sets are the images of standard
Borel spaces under Borel maps into $X$.
:::

:::{prf:proposition}
:label: prop-analytic-projections

Let $X$ be a Polish space and $A\subseteq X$. The following are equivalent.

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
analytic. Every Borel set is analytic.
:::

:::{prf:theorem} Analytic sets that are not Borel
:label: thm-analytic-not-borel

Let $X$ be an uncountable Polish space. Then there is an analytic subset of
$X$ that is not Borel, that is, $\mathbf{B}(X)\subsetneq\boldsymbol{\Sigma}^1_1(X)$.
:::

:::{prf:theorem} Lusin separation theorem
:label: thm-lusin-separation

Let $X$ be a standard Borel space and $A,B\subseteq X$ disjoint analytic sets.
Then there is a Borel set $C\subseteq X$ separating $A$ from $B$, that is,
$A\subseteq C$ and $C\cap B=\emptyset$.
:::

:::{prf:theorem} Souslin's theorem
:label: thm-souslin

Let $X$ be a standard Borel space. Then
$\mathbf{B}(X)=\boldsymbol{\Delta}^1_1(X)$: a subset of $X$ is Borel if and
only if it is both analytic and coanalytic.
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
is a Borel isomorphism.
:::

:::{prf:proof}
It suffices to show that $f$ is Borel when its graph $G$ is analytic, since a
Borel map has a Borel graph. If $A\subseteq Y$ is Borel, then
$f^{-1}(A)=\mathrm{proj}_X(G\cap(X\times A))$ and
$X\setminus f^{-1}(A)=\mathrm{proj}_X(G\cap(X\times(Y\setminus A)))$ are both
analytic, so $f^{-1}(A)$ is Borel by {prf:ref}`thm-souslin`.
:::

:::{prf:theorem} Borel maps onto countably separated spaces
:label: thm-borel-surjection

Let $X$ be a standard Borel space, let $(Z,\mathcal{T})$ be a measurable space, and let
$f\colon X\to Z$ be a measurable map such that $f(X)$, with the $\sigma$-algebra
$\mathcal{T}|f(X)=\{T\cap f(X):T\in\mathcal{T}\}$, is countably separated.

1. For $S\subseteq Z$, the set $f^{-1}(S)$ is Borel if and only if
   $S\cap f(X)\in\mathcal{T}|f(X)$. If $f(X)\in\mathcal{T}$, this holds if and only if
   $S\cap f(X)\in\mathcal{T}$. So if $f$ is surjective, $f^{-1}(S)$ is Borel if and only if
   $S\in\mathcal{T}$.
1. Let $W$ be a measurable space and $g\colon Z\to W$ a map. Then $g\circ f$ is measurable if
   and only if the restriction of $g$ to $f(X)$ is measurable. So if $f$ is surjective,
   $g\circ f$ is measurable if and only if $g$ is measurable.

If $\mathcal{T}|f(X)$ is countably generated, (1) follows from Blackwell's theorem: a Borel set that is a union of atoms of a countably
generated $\sigma$-algebra $\mathcal{A}$ of Borel sets belongs to $\mathcal{A}$.
:::

:::{prf:proof}
(1) As
$f^{-1}(S)=f^{-1}(S\cap f(X))$, we may replace $Z$ by $f(X)$ and assume that $f$ is surjective
and $Z$ is countably separated. If $S\in\mathcal{T}$, then $f^{-1}(S)$ is Borel, as $f$ is
measurable. Conversely, let $f^{-1}(S)$ be Borel. By
{prf:ref}`prop-countably-generated` there is a measurable injection
$h\colon Z\to2^{\mathbb{N}}$. The map $h\circ f$ is Borel, so the sets
$h(S)=(h\circ f)(f^{-1}(S))$ and $h(Z\setminus S)=(h\circ f)(X\setminus f^{-1}(S))$ are analytic
({prf:ref}`def-analytic` and {prf:ref}`prop-analytic-closure`). They are disjoint,
as $h$ is injective. {prf:ref}`thm-lusin-separation` gives a Borel set
$C\subseteq2^{\mathbb{N}}$ with $h(S)\subseteq C$ and $C\cap h(Z\setminus S)=\emptyset$. So
$S=h^{-1}(C)\in\mathcal{T}$. If $f(X)\in\mathcal{T}$, then $\mathcal{T}|f(X)$ consists of the sets
in $\mathcal{T}$ that are contained in $f(X)$. (2) Apply (1) to the sets $S=g^{-1}(B)$ for the
measurable sets $B\subseteq W$.
:::

:::{prf:theorem} Perfect set theorem for analytic sets
:label: thm-perfect-set-analytic

Let $X$ be a Polish space and $A\subseteq X$ an analytic set. Either $A$ is
countable or $A$ contains a homeomorphic copy of $2^{\mathbb{N}}$.
:::

% history

Analytic sets were found through a mistake. In the memoir of 1905 on the functions that can be
represented analytically, Lebesgue asserted that the projection of a Borel set of the plane is a
Borel set of the line {cite:p}`Lebesgue1905`. Souslin, then a student of Lusin in Moscow, saw
that the proof was wrong. Souslin's note of 1917 introduces the sets obtained from closed
intervals by the operation now called the Souslin operation, shows that they include the
projections of the Borel sets, and announces that some of them are not Borel
({prf:ref}`thm-analytic-not-borel`) and that a set is Borel exactly when it and its complement
are both of this kind ({prf:ref}`thm-souslin`) {cite:p}`Souslin1917`. It was the only
publication of Souslin, who died of typhus in 1919, at the age of 25 (Section 2.5 of
{cite}`Kanamori2012Cantor`).

Lusin added in a companion note that these sets are Lebesgue measurable, and credited to Souslin the
theorem that an uncountable one contains a perfect set ({prf:ref}`thm-perfect-set-analytic`)
{cite:p}`Lusin1917`. According to Moschovakis, the first published proof of {prf:ref}`thm-souslin`
is in a joint paper of Lusin and Sierpiński of 1918 {cite:p}`LusinSierpinski1918`; see p. 114 of
{cite}`Moschovakis1980`. Another followed in 1923, in a paper that describes an analytic set of
numbers and proves that it is not Borel (pp. 58–68 of {cite}`LusinSierpinski1923`); the proof
already separates two disjoint analytic sets (pp. 58–60 of {cite}`LusinSierpinski1923`). Lusin's memoir
of 1927 states this as a theorem, in the general form of {prf:ref}`thm-lusin-separation`, and
shows that Lebesgue's assertions on implicitly defined functions were true although their proof was
not {cite:p}`Lusin1927`. These works treat sets of points of Euclidean spaces; Kuratowski's
textbook of 1933
has the theorems for all complete separable metric spaces (§§34 and 35, pp. 234–254 of
{cite}`Kuratowski1933`). The use of separation to prove that a function with a Borel graph is Borel,
as in {prf:ref}`thm-borel-graph`, belongs to the same circle of ideas; see the historical remarks of
Moschovakis (Section 2I of {cite}`Moschovakis1980`). Blackwell studied countably generated
$\sigma$-algebras of Borel sets in 1956 {cite:p}`Blackwell1956`. The theorem on unions of atoms
mentioned in {prf:ref}`thm-borel-surjection` is called Blackwell's theorem by Cohn, whose proof the
text adapts (Theorem 8.6.7 of {cite}`Cohn2013`), and the Blackwell–Mackey theorem by Srivastava
(Theorem 4.5.7 of {cite}`Srivastava1998`).

The sets were first called sets (A) or Souslin sets. The name analytic set was traced by Lusin
to Lebesgue's memoir, where an example of a non-Borel set turned out to be analytic (Section 2.5
of {cite}`Kanamori2012Cantor`). Continuous images and closed projections as definitions, as in
{prf:ref}`def-analytic` and {prf:ref}`prop-analytic-projections`, are equivalent to the
operation of Souslin. The text follows Section 14 of the book of Kechris {cite:p}`Kechris1995`;
in the notation of logic used there, the analytic sets are the class $\boldsymbol{\Sigma}^1_1$.
