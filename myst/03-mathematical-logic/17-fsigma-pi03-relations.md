(sec-fsigma-pi03-relations)=
# $F_\sigma$ equivalence relations and countable powers

Low in the Borel hierarchy there are already many benchmark equivalence
relations. Among the $F_\sigma$ ones, every $K_\sigma$ equivalence relation is
Borel reducible to the coset relation of $\ell^\infty$, which is itself Borel
bireducible with a $K_\sigma$ equivalence relation (Rosendal). Countable powers
and Friedman–Stanley jumps of $F_\sigma$ relations give $\boldsymbol{\Pi}^0_3$
relations, the simplest of which, $E_0^{\mathbb{N}}$, is not reducible to any
$\boldsymbol{\Sigma}^0_3$ equivalence relation.

:::{prf:definition} $K_\sigma$ equivalence relations
:label: def-ell-infinity

An equivalence relation on a Polish space $X$ is $K_\sigma$ if it is a
countable union of compact subsets of $X\times X$. Then $X$ is
$\sigma$-compact, since the diagonal $\{(x,x):x\in X\}$ is a closed subset of
the relation homeomorphic to $X$ (p. 194 of {cite}`Gao2009`). Let $\ell^\infty$ be the
set of bounded sequences in $\mathbb{R}^{\mathbb{N}}$. For $1\leq p\leq\infty$,
$\ell^p$ is an $F_\sigma$ subgroup of $\mathbb{R}^{\mathbb{N}}$, and its coset
equivalence relation $x\mathrel{E_{\ell^p}}y\iff x-y\in\ell^p$ is an $F_\sigma$
equivalence relation on $\mathbb{R}^{\mathbb{N}}$ (Section 8.4 of {cite}`Gao2009`).
The relations $E_0$ on $2^{\mathbb{N}}$, $E_\infty$ on $2^{F_2}$ and $E_1$ on
$(2^{\mathbb{N}})^{\mathbb{N}}$ are $K_\sigma$ (Exercise 8.4.3 of {cite}`Gao2009`).
:::

:::{prf:theorem} Rosendal
:label: thm-rosendal

Every $K_\sigma$ equivalence relation on a Polish space is Borel reducible to
$E_{\ell^\infty}$ (Theorem 8.4.2 of {cite}`Gao2009`). Moreover $E_{\ell^\infty}$ is
Borel bireducible with the relation $E_{K_\sigma}$ on the compact space
$\prod_{n\geq1}\{0,\dots,n-1\}$ given by $\alpha\mathrel{E_{K_\sigma}}\beta$ if and
only if there is $N$ with $|\alpha(k)-\beta(k)|\leq N$ for all $k$
(Definition 18 and Proposition 19 of {cite}`Rosendal2005`); $E_{K_\sigma}$ is $K_\sigma$, as the union over $N$ of
the closed, hence compact, sets
$\{(\alpha,\beta):|\alpha(k)-\beta(k)|\leq N\text{ for all }k\}$. Also
$E_0\leq_BE_{\ell^p}$ for every $1\leq p\leq\infty$ (Lemma 8.4.1 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-ellp-not-ksigma

The space $\mathbb{R}^{\mathbb{N}}$ is not $\sigma$-compact. Hence no
equivalence relation on $\mathbb{R}^{\mathbb{N}}$ is $K_\sigma$; in particular,
$E_{\ell^p}$ is not $K_\sigma$ for $1\leq p\leq\infty$.
:::

:::{prf:proof}
Let $K_0,K_1,\dots$ be compact subsets of $\mathbb{R}^{\mathbb{N}}$. For every
$k$, the set of $k$-th coordinates of the points of $K_k$ is a compact subset of
$\mathbb{R}$, so there is a real number $x_k$ larger than all of them. The point
$x=(x_k)$ is not in any $K_k$, so $\mathbb{R}^{\mathbb{N}}\neq\bigcup_kK_k$. The
underlying space of a $K_\sigma$ equivalence relation is $\sigma$-compact
(p. 194 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-ellp-compact-realisation

Let $1\leq p<\infty$, and let $\mathbb{X}=\prod_n\{k/2^n:0\leq k\leq2^n\}$, a
compact subset of $\mathbb{R}^{\mathbb{N}}$. Then $E_{\ell^p}$ is Borel
bireducible with its restriction to $\mathbb{X}$
(Definition 5.4 and Lemma 5.5 of {cite}`KanoveiVaria2006`), which is $K_\sigma$. Hence
$E_{\ell^p}\leq_BE_{\ell^\infty}$ (Theorem 5.13 of {cite}`KanoveiVaria2006`).
:::

:::{prf:proof}
The inclusion of $\mathbb{X}$ in $\mathbb{R}^{\mathbb{N}}$ reduces the
restriction of $E_{\ell^p}$ to $E_{\ell^p}$, and
Lemma 5.5 of {cite}`KanoveiVaria2006` gives a Borel reduction of $E_{\ell^p}$ to the
restriction. The restriction is the union over $M\in\mathbb{N}$ of the sets
$\{(x,y)\in\mathbb{X}^2:\sum_{n<m}|x_n-y_n|^p\leq M\text{ for all }m\}$, each an
intersection of closed subsets of the compact space $\mathbb{X}^2$, hence
compact; so it is $K_\sigma$. By {prf:ref}`thm-rosendal`, it is Borel
reducible to $E_{\ell^\infty}$, and so is $E_{\ell^p}$.
:::

:::{prf:corollary}
:label: cor-ell-infinity-not-orbit

$E_1\leq_BE_{\ell^\infty}$, so $E_{\ell^\infty}$ is not Borel reducible to the
orbit equivalence relation of any Borel action of a Polish group, and
$\ell^\infty$ is not a Polishable subgroup of $\mathbb{R}^{\mathbb{N}}$. For $1\leq p<\infty$, on the other hand,
$E_1\not\leq_BE_{\ell^p}$ (Section 8.4 of {cite}`Gao2009`).
:::

:::{prf:proof}
$E_1$ is $K_\sigma$, so $E_1\leq_BE_{\ell^\infty}$ by
{prf:ref}`thm-rosendal`. By {prf:ref}`thm-e1-orbit`, $E_1$ is not Borel
reducible to an orbit equivalence relation of a Borel action of a Polish group,
hence neither is $E_{\ell^\infty}$. The coset relation of a Polishable subgroup
is such an orbit equivalence relation, and so is $E_{\ell^p}$ for $p<\infty$,
since $\ell^p$ is a Polishable subgroup of $\mathbb{R}^{\mathbb{N}}$
({prf:ref}`def-ellp`).
:::

:::{prf:definition} Countable powers
:label: def-power

The *power* of an equivalence relation $E$ on a standard Borel space $X$ is
the equivalence relation $E^{\mathbb{N}}$ on $X^{\mathbb{N}}$ given by
$(x_n)\mathrel{E^{\mathbb{N}}}(y_n)\iff x_n\mathrel{E}y_n$ for all $n$
(Definition 8.5.1 of {cite}`Gao2009`). Then $E\leq_BE^{\mathbb{N}}$, $E\leq_BF$
implies $E^{\mathbb{N}}\leq_BF^{\mathbb{N}}$, and
$(E^{\mathbb{N}})^{\mathbb{N}}\sim_BE^{\mathbb{N}}$; if $E$ is
$\boldsymbol{\Pi}^0_\alpha$, so is $E^{\mathbb{N}}$; and if $E$ is the orbit
equivalence relation of an action of a Polish group $G$, then $E^{\mathbb{N}}$
is that of an action of $G^{\mathbb{N}}$ (Section 8.5 of {cite}`Gao2009`). In
particular $E_0^{\mathbb{N}}$ is a $\boldsymbol{\Pi}^0_3$ equivalence
relation.
:::

:::{prf:theorem}
:label: thm-e0-power-not-sigma3

$E_0^{\mathbb{N}}$ is not Borel reducible to any $\boldsymbol{\Sigma}^0_3$
equivalence relation on a Polish space (Theorem 8.5.2 of {cite}`Gao2009`). Hence
the same holds for $E^{\mathbb{N}}$ whenever $E_0\leq_BE$.
:::

:::{prf:proof}

*Proof of the second statement.* If $E_0\leq_BE$, then $E_0^{\mathbb{N}}\leq_BE^{\mathbb{N}}$ by
{prf:ref}`def-power`, so a reduction of $E^{\mathbb{N}}$ to a
$\boldsymbol{\Sigma}^0_3$ relation would give one of $E_0^{\mathbb{N}}$.
:::

:::{prf:definition} Measure equivalence
:label: def-measure-equivalence

Let $M$ be the Polish space of Borel probability measures on $2^{\mathbb{N}}$.
For $\mu,\nu\in M$, $\mu\ll\nu$ if $\nu(A)=0$ implies $\mu(A)=0$ for every Borel
set $A$, and $\mu\equiv_m\nu$ if $\mu\ll\nu$ and $\nu\ll\mu$. The relation
$\ll$ is $\boldsymbol{\Pi}^0_3$, so the *measure equivalence relation*
$\equiv_m$ is a $\boldsymbol{\Pi}^0_3$ equivalence relation
(Section 8.5 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-pi03-reductions

The following reductions hold among $\boldsymbol{\Pi}^0_3$ equivalence
relations.

1. $E_0^{\mathbb{N}}\leq_BE_{c_0}$ (Lemma 8.5.3 of {cite}`Gao2009`), and
   $(E_{c_0})^{\mathbb{N}}\sim_BE_{c_0}$ (Exercise 8.5.2 of {cite}`Gao2009`).
1. $E_0^{\mathbb{N}}\leq_B{=^+}$ (Lemma 8.5.4 of {cite}`Gao2009`).
1. ${=^+}\leq_B{\equiv_m}$ (Lemma 8.5.5 of {cite}`Gao2009`).
1. $({=^+})^{\mathbb{N}}\sim_B{=^+}$ and
   $(\equiv_m)^{\mathbb{N}}\sim_B{\equiv_m}$ (Exercise 8.5.4 of {cite}`Gao2009`).
:::

:::{prf:proof}

*Proof of (3).* Assign to each sequence $(s_n)$ in $2^{\mathbb{N}}$ the probability measure
$\mu=\sum_n2^{-n-1}\delta_{s_n}$, where $\delta_s$ is the point mass at $s$.
This map is continuous, and $\mu(A)=0$ exactly when $A$ misses
$\{s_n : n\in\mathbb{N}\}$, so two such measures are equivalent if and only if
the sequences enumerate the same set (proof of Lemma 8.5.5 of {cite}`Gao2009`).
:::

:::{prf:remark}
:label: rem-measure-equivalence

Gao records, without proof, that the spectral theorem makes $\equiv_m$ Borel
bireducible with the orbit equivalence relation of the conjugation action of
the unitary group of a separable Hilbert space on itself, so that $E_1$ is not
Borel reducible to $\equiv_m$ by {prf:ref}`thm-e1-orbit`; that Kakutani's
work on product measures shows $E_{\ell^2}\leq_B{\equiv_m}$, hence
$E_{\ell^p}\leq_B{\equiv_m}$ for $1\leq p\leq2$ by
{prf:ref}`thm-dougherty-hjorth`; and that Hjorth and Kechris proved that an
equivalence relation Borel reducible to $E_0^{\mathbb{N}}$ is either
hyperfinite or Borel bireducible with $E_0^{\mathbb{N}}$
(Section 8.5 of {cite}`Gao2009`).
:::
