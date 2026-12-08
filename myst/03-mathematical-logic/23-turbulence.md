(sec-turbulence)=
# Turbulence

Hjorth's theory of turbulence gives a dynamical obstruction to classification
by countable structures. Actions of $S_\infty$ cannot be turbulent, and a
turbulent orbit equivalence relation is not Borel reducible to any orbit
equivalence relation of $S_\infty$. The translation actions of the classical
sequence spaces are turbulent.

:::{prf:definition} Local orbits
:label: def-local-orbit

Let $X$ be a Polish $G$-space, $U\subseteq X$ open, $x\in U$, and
$V\subseteq G$ an open neighbourhood of the identity. The *local
$U$-$V$-orbit* $O(x,U,V)$ of $x$ is the set of $y\in U$ for which there are
$x=x_0,x_1,\dots,x_l=y$ in $U$ and $g_0,\dots,g_{l-1}\in V$ with
$x_{i+1}=g_i\cdot x_i$ for all $i<l$ (Definition 10.2.1 of {cite}`Gao2009`).
:::

:::{prf:definition} Turbulent actions
:label: def-turbulent

The action of a Polish group $G$ on a nonempty Polish $G$-space $X$ is
*turbulent* if every orbit is dense, every orbit is meagre, and every local
orbit $O(x,U,V)$ is somewhere dense (Definition 10.3.1 of {cite}`Gao2009`); see
(Definition 3.13 of {cite}`Hjorth2000`) for Hjorth's original formulation. The empty
space, which satisfies these conditions vacuously, is excluded: Hjorth's
turbulence theorem fails for it. The action is
*generically turbulent* if it is turbulent on a comeagre subset of $X$
(Definition 10.3.2 of {cite}`Gao2009`).
:::

:::{prf:theorem} Hjorth's turbulence theorem
:label: thm-hjorth-turbulence

Let $G$ be a Polish group and $X$ a turbulent Polish $G$-space. Then
$E^X_G\not\leq_BE^Y_{S_\infty}$ for every Polish $S_\infty$-space $Y$. In
particular, $E^X_G$ does not admit classification by countable structures
(Corollary 3.19 of {cite}`Hjorth2000`; Corollary 10.4.3 of {cite}`Gao2009`).
:::

:::{prf:definition} Translation relations of sequence spaces
:label: def-ellp

For $1\leq p<\infty$, $\ell^p$ is the set of $x\in\mathbb{R}^{\mathbb{N}}$
with $\sum_n|x_n|^p<\infty$, and $c_0$ the set of sequences converging to
$0$. They are Polish subgroups of $\mathbb{R}^{\mathbb{N}}$
({prf:ref}`def-cc-polish-subgroup`): their Banach space topologies are
Polish group topologies generating their Borel structure; in the terminology
of Definition 8.2.3 of {cite}`Gao2009` they are *Polishable*. The coset
equivalence relations $x\mathrel{E_{\ell^p}}y\iff x-y\in\ell^p$ and
$x\mathrel{E_{c_0}}y\iff x-y\in c_0$ on $\mathbb{R}^{\mathbb{N}}$ are the
orbit equivalence relations of the translation actions of these Polish groups
(Sections 8.2 and 8.4 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-translation-turbulent

Let $G\subseteq\mathbb{R}^{\mathbb{N}}$ be a Polish subgroup that is
*strongly dense*: $G\neq\mathbb{R}^{\mathbb{N}}$, but every finite
sequence $(x_0,\dots,x_{n-1})$ of reals is the beginning of some element of
$G$. Then the translation action of $G$ on $\mathbb{R}^{\mathbb{N}}$ is
turbulent (Theorem 10.5.2 of {cite}`Gao2009`).
:::

:::{prf:corollary}
:label: cor-ellp-not-classifiable

For $1\leq p<\infty$, neither $E_{\ell^p}$ nor $E_{c_0}$ is Borel reducible to
an orbit equivalence relation of a Borel action of $S_\infty$; in particular
they do not admit classification by countable structures
(Corollary 10.5.3 of {cite}`Gao2009`).
:::

:::{prf:proof}
The groups $\ell^p$ and $c_0$ are strongly dense Polish subgroups of
$\mathbb{R}^{\mathbb{N}}$, so their translation actions are turbulent by
{prf:ref}`thm-translation-turbulent`. A Borel $S_\infty$-space is Borel
isomorphic to a Polish $S_\infty$-space
({prf:ref}`thm-topological-realisation`), so
{prf:ref}`thm-hjorth-turbulence` applies.
:::

:::{prf:theorem} {cite:t}`DoughertyHjorth1999`
:label: thm-dougherty-hjorth

For $1\leq p<q<\infty$, $E_{\ell^p}<_BE_{\ell^q}$
{cite}`DoughertyHjorth1999`, (Theorem 8.4.3 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-e0-below-ellp

$E_0\leq_BE_{\ell^p}$ for every $1\leq p<\infty$
(Lemma 8.4.1 of {cite}`Gao2009`).
:::
