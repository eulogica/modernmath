(sec-kolmogorov-extension-theorem)=
# Kolmogorov's extension theorem

Kolmogorov's extension theorem constructs a measure on a product of infinitely many spaces from measures on the finite partial products
that are compatible with each other. In probability theory it gives a family of random variables, for example a stochastic process, whose
finite subfamilies have prescribed joint distributions.

This page contains, as its main result, the theorem for complete separable metric spaces and, more generally, for families of measures
that can be approximated from inside by compact sets ({prf:ref}`thm-kolmogorov-extension`).

It also contains the algebra of the measurable cylinders ({prf:ref}`prop-measurable-cylinders`); the content that a compatible
family defines, and the uniqueness of the measure ({prf:ref}`prop-content-of-projective-family`); the case of sequences
({prf:ref}`cor-kolmogorov-sequences`); and an example which shows that the theorem fails for arbitrary measurable spaces
({prf:ref}`ex-projective-family-without-limit`).

**Conventions.** On this page $(X_i,\mathcal{A}_i)_{i\in I}$ is a family of measurable spaces. For $J\subseteq I$ let
$X_J=\prod_{i\in J}X_i$, with the product $\sigma$-algebra $\mathcal{A}_J=\bigotimes_{i\in J}\mathcal{A}_i$, and let $X=X_I$ and
$\mathcal{A}=\mathcal{A}_I$. The space $X_\varnothing$ has one point. For $J\subseteq K\subseteq I$ let $p_{K,J}\colon X_K\to X_J$ be the
map $(x_i)_{i\in K}\mapsto(x_i)_{i\in J}$, and let $p_J=p_{I,J}$. These maps are measurable, and $p_{K,J}\circ p_{L,K}=p_{L,J}$ for
$J\subseteq K\subseteq L$.

(sec-ket-cylinders)=
## Measurable cylinders

:::{prf:definition} Measurable cylinders
:label: def-measurable-cylinder

Let $(X_i,\mathcal{A}_i)_{i\in I}$ be a family of measurable spaces with product $X$. A *measurable cylinder* is a subset of $X$ of
the form

$$
p_J^{-1}(B)=\{x\in X:(x_i)_{i\in J}\in B\}
$$

where $J$ is a finite subset of $I$ and $B$ is a measurable subset of $X_J=\prod_{i\in J}X_i$.
:::

:::{prf:proposition} Algebra of the measurable cylinders
:label: prop-measurable-cylinders

Let $(X_i,\mathcal{A}_i)_{i\in I}$ be a family of measurable spaces with product $(X,\mathcal{A})$.

1. The measurable cylinders form an algebra of subsets of $X$ that generates the product $\sigma$-algebra $\mathcal{A}$.
1. For every $A\in\mathcal{A}$ there are a countable set $J\subseteq I$ and a measurable set $B\subseteq X_J$ with $A=p_J^{-1}(B)$. So
   if $x\in A$ and $y\in X$ satisfies $y_i=x_i$ for every $i\in J$, then $y\in A$.
:::

:::{prf:proof}
(1) If $J\subseteq K$ are finite, then $p_J^{-1}(B)=p_K^{-1}(p_{K,J}^{-1}(B))$. So two measurable cylinders can be written with the same
finite set $K$, and the measurable sets $B\subseteq X_K$ form an algebra. The map $p_J$ is measurable, so the cylinders belong to
$\mathcal{A}$, and the sets $\{x:x_i\in A\}$ with $A\in\mathcal{A}_i$, which generate $\mathcal{A}$, are cylinders.

(2) The sets $A$ with this property form a family that contains the measurable cylinders and is closed under complements. It is closed
under countable unions, because a sequence of sets $p_{J_n}^{-1}(B_n)$ can be written with the countable set $J=\bigcup_nJ_n$, as in (1).
So it is a $\sigma$-algebra that contains the generators of $\mathcal{A}$. The second claim is clear.
:::

By (2) the product $\sigma$-algebra is small if $I$ is uncountable. For example, let $I=[0,1]$ and $X_i=\mathbb{R}$ for every $i$, so that
$X$ is the set of all functions $[0,1]\to\mathbb{R}$. Then the set of the continuous functions does not belong to $\mathcal{A}$, since a
continuous function can be changed at one point outside a given countable set.

(sec-ket-families)=
## Projective families

:::{prf:definition} Projective families and projective limits
:label: def-projective-family-measures

Let $(X_i,\mathcal{A}_i)_{i\in I}$ be a family of measurable spaces. A *projective family* of measures assigns to every finite set
$J\subseteq I$ a measure $\mu_J$ on $X_J=\prod_{i\in J}X_i$ such that

$$
\mu_J(B)=\mu_K(p_{K,J}^{-1}(B))
$$

for all finite sets $J\subseteq K\subseteq I$ and every measurable set $B\subseteq X_J$; that is, $\mu_J$ is the image of $\mu_K$ under
the projection $p_{K,J}$. A *projective limit* of the family is a measure $\mu$ on the product $X=\prod_{i\in I}X_i$ whose image
under $p_J$ is $\mu_J$ for every finite set $J\subseteq I$.
:::

If $\mu$ is any measure on $X$, then its images under the maps $p_J$ form a projective family, and $\mu$ is a projective limit of this
family. So the condition in the definition is necessary for the existence of a projective limit.

:::{prf:proposition} The content of a projective family
:label: prop-content-of-projective-family

Let $(X_i,\mathcal{A}_i)_{i\in I}$ be a family of measurable spaces with product $(X,\mathcal{A})$, and let $(\mu_J)$ be a projective
family of finite measures.

1. All the measures $\mu_J$ have the same total mass $\mu_J(X_J)$.
1. There is exactly one content $\lambda$ on the algebra of the measurable cylinders with $\lambda(p_J^{-1}(B))=\mu_J(B)$ for every
   finite set $J\subseteq I$ and every measurable set $B\subseteq X_J$.
1. The family has at most one projective limit. It has one if and only if $\lambda$ is countably additive.
:::

:::{prf:proof}
(1) The set $\varnothing\subseteq J$ is finite, and $\mu_J(X_J)=\mu_\varnothing(X_\varnothing)$.

(2) We have to show that $\mu_J(B)=\mu_K(C)$ if $p_J^{-1}(B)=p_K^{-1}(C)$. Let $L=J\cup K$. If $X=\varnothing$, then $X_i=\varnothing$ for
some $i\in I$, so that $\mu_{\{i\}}=0$, and all the measures $\mu_J$ are zero by (1). If $X\neq\varnothing$, then $p_L$ is surjective, and
$p_L^{-1}(p_{L,J}^{-1}(B))=p_L^{-1}(p_{L,K}^{-1}(C))$ gives $p_{L,J}^{-1}(B)=p_{L,K}^{-1}(C)$. Hence
$\mu_J(B)=\mu_L(p_{L,J}^{-1}(B))=\mu_L(p_{L,K}^{-1}(C))=\mu_K(C)$. So $\lambda$ is well defined. Two disjoint measurable cylinders can be
written as $p_K^{-1}(B)$ and $p_K^{-1}(C)$ with the same finite set $K$, and by replacing $C$ with $C\setminus B$ we may assume that $B$
and $C$ are disjoint. So $\lambda$ is additive.

(3) A measure $\mu$ on $\mathcal{A}$ is a projective limit if and only if it extends $\lambda$. The measurable cylinders form a
$\pi$-system that generates $\mathcal{A}$ and contains $X$, and so there is at most one such measure by
{prf:ref}`thm-uniqueness-of-measures`. If there is one, then $\lambda$ is countably additive, and the converse is
{prf:ref}`thm-measure-extension`.
:::

(sec-ket-theorem)=
## The extension theorem

:::{prf:lemma} Compact cylinders
:label: lem-compact-cylinders

Let $(X_i)_{i\in I}$ be a family of Hausdorff spaces with product $X$. The sets $p_J^{-1}(C)$, where $J$ is a finite subset of $I$ and $C$
is a compact subset of $X_J=\prod_{i\in J}X_i$, form a compact system on $X$.
:::

:::{prf:proof}
Let $C_n\subseteq X_{J_n}$ be compact sets, for $n\geq1$, such that $p_{J_1}^{-1}(C_1)\cap\dots\cap p_{J_n}^{-1}(C_n)\neq\varnothing$ for
every $n$. Let $J=\bigcup_nJ_n$. For $i\in J$ let $n(i)$ be the least $n$ with $i\in J_n$, and let $L_i\subseteq X_i$ be the image of
$C_{n(i)}$ under the coordinate map. The set $L_i$ is compact and nonempty. By Tychonoff's theorem the product $L=\prod_{i\in J}L_i$ is
compact. For $n\geq1$ let

$$
D_n=\{x\in L:(x_i)_{i\in J_n}\in C_n\}.
$$

This is a closed subset of $L$, because $C_n$ is closed. We show that $D_1\cap\dots\cap D_n\neq\varnothing$. Let $x$ be a point of
$p_{J_1}^{-1}(C_1)\cap\dots\cap p_{J_n}^{-1}(C_n)$. If $i\in J_1\cup\dots\cup J_n$, then $n(i)\leq n$, and so $x_i\in L_i$. For the other
$i\in J$ we replace $x_i$ by a point of $L_i$. The resulting point of $L$ belongs to $D_1\cap\dots\cap D_n$.

Since $L$ is compact, there is a point $y\in\bigcap_nD_n$. The space $X$ is not empty, and so there is a point $x\in X$ with $x_i=y_i$ for
every $i\in J$. It belongs to $p_{J_n}^{-1}(C_n)$ for every $n$.
:::

:::{prf:theorem} Kolmogorov's extension theorem
:label: thm-kolmogorov-extension

Let $(X_i)_{i\in I}$ be a family of topological spaces, each with the $\sigma$-algebra of its Borel sets, and let $(\mu_J)$ be a
projective family of finite measures.

1. If all the spaces $X_i$ are Hausdorff spaces with a countable base and all the measures $\mu_J$ are inner regular, then the family
   has exactly one projective limit $\mu$.
1. If all the spaces $X_i$ are separable and completely metrizable, then the family has exactly one projective limit $\mu$.

The measure $\mu$ is finite, and it is a probability measure if one of the measures $\mu_J$ is a probability measure.
:::

:::{prf:proof}
(1) Let $\lambda$ be the content of {prf:ref}`prop-content-of-projective-family`. It is a finite content on the algebra of the
measurable cylinders. By {prf:ref}`lem-compact-cylinders` the sets $p_J^{-1}(C)$ with $J$ finite and $C$ compact form a compact system.
For a finite set $J$ the $\sigma$-algebra $\mathcal{A}_J$ consists of the Borel sets of $X_J$ by
{prf:ref}`prop-borel-sets-of-products`(2), and so it contains the compact sets. Let $A=p_J^{-1}(B)$ be a measurable cylinder, and
let $\varepsilon>0$. Since $\mu_J$ is inner regular, there is a compact set $C\subseteq B$ with $\mu_J(B\setminus C)<\varepsilon$. The set
$p_J^{-1}(C)$ is a measurable cylinder that is contained in $A$ and belongs to the compact system, and
$\lambda(A\setminus p_J^{-1}(C))<\varepsilon$. So $\lambda$ is countably additive by {prf:ref}`thm-compact-approximation`, and
{prf:ref}`prop-content-of-projective-family`(3) gives the claim.

(2) For a finite set $J$ the space $X_J$ is separable and completely metrizable, and $\mathcal{A}_J$ consists of its Borel sets. So
$\mu_J$ is inner regular by {prf:ref}`thm-tightness-polish`(1), and (1) applies.

The last statement holds because $\mu(X)=\mu_J(X_J)$ for every finite set $J$.
:::

No condition on the index set $I$ is needed, and in particular $I$ can be uncountable. The theorem needs only the $\sigma$-algebras of the
spaces $X_i$, and not their topologies: it holds for every family of measurable spaces that are isomorphic to separable completely
metrizable spaces with their Borel sets.

:::{prf:corollary} Measures on spaces of sequences of points
:label: cor-kolmogorov-sequences

Let $X_1,X_2,\dots$ be separable completely metrizable spaces, and for every $n\geq1$ let $\mu_n$ be a probability measure on the Borel
sets of $X_1\times\cdots\times X_n$. Suppose that

$$
\mu_{n+1}(B\times X_{n+1})=\mu_n(B)
$$

for every $n\geq1$ and every Borel set $B\subseteq X_1\times\cdots\times X_n$. Then there is exactly one probability measure $\mu$ on the
Borel sets of $\prod_{n\geq1}X_n$ such that $\mu(\{x:(x_1,\dots,x_n)\in B\})=\mu_n(B)$ for every $n\geq1$ and every Borel set
$B\subseteq X_1\times\cdots\times X_n$.
:::

:::{prf:proof}
For a finite set $J$ of positive integers let $n\geq1$ be a number with $J\subseteq\{1,\dots,n\}$, and let $\mu_J$ be the image of $\mu_n$
under the projection to $X_J$. By the assumption $\mu_n$ is the image of $\mu_m$ under the projection for $n\leq m$. So $\mu_J$ does not
depend on $n$, and the measures $\mu_J$ form a projective family. A measure on $\prod_nX_n$ is a projective limit of this family if and
only if it has the property in the statement. By {prf:ref}`prop-borel-sets-of-products`(2) the product $\sigma$-algebra consists of
the Borel sets of $\prod_nX_n$. So the claim is {prf:ref}`thm-kolmogorov-extension`(2).
:::

:::{prf:example} A projective family without a projective limit
:label: ex-projective-family-without-limit

The assumption on the spaces in {prf:ref}`thm-kolmogorov-extension` cannot be omitted. Let $\lambda$ be Lebesgue measure on $[0,1)$. We
first construct sets $S_1\supseteq S_2\supseteq\cdots$ in $[0,1)$ with $\bigcap_nS_n=\varnothing$ and with outer measure
$\lambda^*(S_n)=1$ for every $n$. Let $q_1,q_2,\dots$ be an enumeration without repetitions of the rational numbers in $[0,1)$. Choose one
point of $[0,1)$ in each coset of $\mathbb{Q}$ in $\mathbb{R}$, and let $V$ be the set of these points. The translates $V_k=V+q_k$, taken
modulo $1$, form a partition of $[0,1)$. Let $S_n=\bigcup_{k\geq n}V_k$. Clearly the sequence $(S_n)$ is decreasing and has empty
intersection. Let $E$ be a Borel set that is disjoint from $S_n$, so that $E\subseteq V_1\cup\dots\cup V_{n-1}$. A point $x\in[0,1)$
belongs to the translate $E+q$ modulo $1$ for at most $n-1$ rational numbers $q\in[0,1)$, because $x-q$ belongs to $V_k$ modulo $1$ for
only one $q$, for each $k$. Hence $\sum_q\lambda(E+q)\leq n-1$. All the terms of this infinite sum are equal to $\lambda(E)$, and so
$\lambda(E)=0$. This shows that $\lambda^*(S_n)=1$.

Let $\mathcal{S}_n$ be the trace of the $\sigma$-algebra of the Borel sets on $S_n$. The subspace measure $\nu_n$ on $\mathcal{S}_n$
satisfies $\nu_n(B\cap S_n)=\lambda(B)$ for every Borel set $B\subseteq[0,1)$, because $\lambda^*(S_n)=1$. Let $I=\{1,2,\dots\}$ and
$X_n=S_n$. For a finite nonempty set $J\subseteq I$ with largest element $n$ let $\mu_J$ be the image of $\nu_n$ under the map
$S_n\to X_J$, $s\mapsto(s,\dots,s)$. The image of $\nu_n$ under the inclusion $S_n\to S_m$ is $\nu_m$ for $m\leq n$, and so these measures
form, with the probability measure on $X_\varnothing$, a projective family. Suppose that it has a projective limit $\mu$. For $n\geq1$ let
$A_n$ be the set of the points $x\in\prod_kS_k$ with $x_1=x_2=\dots=x_n$. It is a measurable cylinder with $\mu(A_n)=1$. So the
intersection of the sets $A_n$ has measure $1$. But it is empty, because the common value of the coordinates of one of its points would
belong to $\bigcap_nS_n$. This is a contradiction.
:::

% history

Daniell gave in 1919 the first measures of this kind on a space of infinitely many dimensions. He defined an integral for functions of a
sequence of real variables, first for the uniform distribution on $[0,1]$ in every coordinate, and then for an arbitrary sequence of
distribution functions on the line (pp. 283–287 of {cite}`Daniell1919`). In both cases the coordinates are independent. Kallenberg credits
Daniell also with the theorem for sequences, which is {prf:ref}`cor-kolmogorov-sequences` (p. 859 of {cite}`Kallenberg2021`).

In his book of 1933 on the foundations of probability theory, Kolmogorov considered the space of the families $(x_i)_{i\in I}$ of real
numbers with an arbitrary index set $I$. He showed that a system of finite-dimensional distribution functions that satisfies the obvious
necessary conditions defines a probability measure on the measurable cylinders, and that it extends to the generated $\sigma$-algebra.
This is the fundamental theorem of (Section III.4 of {cite}`Kolmogorov1950`), which we cite from the English edition. He also pointed out that
for an uncountable index set many simple sets do not belong to this $\sigma$-algebra (p. 28 of {cite}`Kolmogorov1950`).

The proof uses the compactness of the closed bounded sets in $\mathbb{R}^n$. In 1948 Sparre Andersen and Jessen showed with an example
that the theorem does not hold for arbitrary measurable spaces, unless the coordinates are independent. They report that Doob, and Sparre
Andersen himself, had published incomplete proofs of the general statement (pp. 3–7 of {cite}`SparreAndersenJessen1948`). Their spaces are the
complements of the members of a partition of the circle into countably many sets that are congruent by rotation.
{prf:ref}`ex-projective-family-without-limit` uses such a partition too, with a decreasing sequence of sets, as in the exercises of
Halmos (§49, Exercise C of {cite}`Halmos1950`) and Cohn (Exercise 10.6.5 of {cite}`Cohn2013`). Marczewski separated the argument from topology with
the notion of a compact system {cite:p}`Marczewski1953`, which is on [](#sec-contents-on-rings-of-sets).

The text proves the theorem with such a system. Cohn deduces it from the Riesz–Markov–Kakutani theorem (Theorem 10.6.2 of {cite}`Cohn2013`),
and Kallenberg from the existence of a sequence of random variables with given conditional distributions (Theorems 8.21
and 8.23 of {cite}`Kallenberg2021`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Constructions`: the files
`Cylinders.lean` (by Rémy Degenne, Peter Pfaffelhuber, Yaël Dillies, and Kin Yau James Wong), `Projective.lean`,
`ProjectiveFamilyContent.lean`, `ClosedCompactCylinders.lean`, and `KolmogorovExtension.lean` (by Rémy
Degenne and Peter Pfaffelhuber). Mathlib states the theorem for spaces with a countable base whose topology is defined by a complete
pseudometric.
