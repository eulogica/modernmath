(sec-borel-orbit-relations)=
# Hypersmooth relations and Borel orbit equivalence relations

Two classes of Borel equivalence relations lie beyond the countable ones. The
hypersmooth relations, increasing unions of smooth relations, are those
reducible to $E_1$, and $E_1$ is not reducible to any countable Borel
equivalence relation, nor to any orbit equivalence relation of a Polish group
action. The Borel orbit equivalence relations are recognised by
the Borel complexity of their orbits (Sami) or of their stabilisers (Becker and
Kechris); the coset relations of Polish subgroups are the main examples.

:::{prf:proposition}
:label: prop-hypersmooth-closure

Let $E$ and $F$ be equivalence relations on standard Borel spaces $X$ and $Y$
(Propositions 8.1.3 and 8.1.4 of {cite}`Gao2009`).

1. If $F$ is hypersmooth and $E\leq_BF$, then $E$ is hypersmooth.
1. If $E$ is hypersmooth, so is its restriction to every Borel subset of
   $X$, and if $E$ and $F$ are hypersmooth, so is $E\times F$.
1. $E$ is hypersmooth if and only if $E\leq_BE_1$, if and only if
   $E\sqsubseteq_BE_1$.
:::

:::{prf:theorem} Dougherty–Jackson–Kechris
:label: thm-hypersmooth-countable

A countable Borel equivalence relation that is hypersmooth is hyperfinite
(Theorem 8.1.5 of {cite}`Gao2009`).
:::

:::{prf:theorem} Kechris–Louveau
:label: thm-e1-not-countable

Let $F$ be a countable Borel equivalence relation on a standard Borel space $X$
and $f\colon(2^{\mathbb{N}})^{\mathbb{N}}\to X$ a Borel map such that
$x\mathrel{E_1}y$ implies $f(x)\mathrel{F}f(y)$. Then there are
$x=(x_n)$ and $y=(y_n)$ with $x_n\neq x_m$ and $y_n\neq y_m$ for $n\neq m$,
$x_n\neq y_m$ for all $n,m$, and $f(x)=f(y)$. In particular, $E_1$ is not
Borel reducible to any countable Borel equivalence relation
(Theorem 8.1.6 of {cite}`Gao2009`).
:::

:::{prf:theorem} Kechris–Louveau
:label: thm-e1-orbit

Let $G$ be a Polish group and $X$ a Borel $G$-space. Then
$E_1\not\leq_BE^X_G$ (Theorem 10.6.1 of {cite}`Gao2009`). Gao gives a proof due to
Hjorth, by the methods of turbulence (Section 10.6 of {cite}`Gao2009`).
:::

:::{prf:theorem} Becker–Kechris
:label: thm-borel-orbit-stabilisers

Let $G$ be a Polish group and $X$ a Borel $G$-space. For $x,y\in X$ let
$G_{x,y}=\{g\in G : g\cdot x=y\}$. The following are equivalent
(Theorem 8.2.1 of {cite}`Gao2009`).

1. $E^X_G$ is Borel.
1. The map $x\mapsto G_x$ from $X$ to the Effros Borel space $F(G)$ is
   Borel.
1. The map $(x,y)\mapsto G_{x,y}$ from $X\times X$ to $F(G)$ is Borel.
:::

:::{prf:theorem} Sami
:label: thm-sami

Let $G$ be a Polish group and $X$ a Polish $G$-space. Then $E^X_G$ is Borel if
and only if there is $\alpha<\omega_1$ such that every orbit is
$\boldsymbol{\Pi}^0_\alpha$ (Theorem 8.2.2 of {cite}`Gao2009`). Hjorth gives a
proof by a generalised Scott analysis, with a bound: if every orbit is
$\boldsymbol{\Pi}^0_\alpha$, then $E^X_G$ is
$\boldsymbol{\Pi}^0_{\alpha+\omega}$ (Corollary 6.55 of {cite}`Hjorth2000`).
:::

:::{prf:remark}
:label: rem-borel-orbit-examples

Free Borel actions of Polish groups have Borel orbit equivalence relations
({prf:ref}`prop-orbit-er-analytic`). In particular, if $H$ is a Polish
subgroup of a Polish group $G$ ({prf:ref}`def-cc-polish-subgroup`), a
*Polishable* subgroup in the terminology of
Definition 8.2.3 of {cite}`Gao2009`, then its coset equivalence relation on $G$ is
a Borel orbit equivalence relation. This covers the relations $E_{\ell^p}$ and
$E_{c_0}$ of {prf:ref}`def-ellp`; Gao notes that the Borel reducibility
order among such coset relations is extremely complicated and that many
questions about it remain open (Section 8.2 of {cite}`Gao2009`).
:::
