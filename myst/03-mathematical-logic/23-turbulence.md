(sec-turbulence)=
# Turbulence

Hjorth's theory of turbulence gives a dynamical obstruction to classification
by countable structures. Actions of $S_\infty$ cannot be turbulent, and a
turbulent orbit equivalence relation is not Borel reducible to any orbit
equivalence relation of $S_\infty$. The translation actions of the classical
sequence spaces are turbulent, and so are the translation actions of all the
nonclosed ranges of operators between separable Fréchet spaces; this last result
is from a preprint of Lupini posted on Zenodo {cite}`LupiniOperatorImages2026`, which
has not been refereed, and is proved here by its arguments.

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

:::{prf:corollary} The closed-range dichotomy, Corollary 8.4 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-translation-dichotomy

Let $T\colon X\to Y$ be an injective operator between separable real or complex
Fréchet spaces, $N=T(X)$, $Z=\overline N$, and $E^Y_N$ the coset equivalence relation
of $N$ on $Y$. The following are equivalent: (i) $N$ is closed in $Y$; (ii) $E^Y_N$ is
smooth; (iii) $E^Y_N$ is classifiable by countable structures. If $N\neq Z$, the action
of $X$ on $Z$ by $x\cdot z=z+Tx$ is turbulent. Moreover, for every nonempty open
$U\subseteq Y$, the restriction of $E^Y_N$ to $U$ is classifiable by countable structures
if and only if $N$ is closed.
:::

:::{prf:proof}
The range $N$ is Borel by the Lusin–Souslin theorem ({prf:ref}`thm-lusin-souslin`).
If $N$ is closed, the continuous quotient map $Y\to Y/N$ witnesses smoothness, also on
$U$, and smooth relations are classifiable by countable structures. Suppose $N\neq Z$.
The orbits $z+N$ are dense in $Z$, and meagre: otherwise the Borel subgroup $N$ would be
nonmeagre in $Z$, hence open by Pettis's theorem ({prf:ref}`thm-pettis`), and an open
dense subgroup is all of $Z$. Let $z\in Z$, let $O$ be an open neighbourhood of $z$ in $Z$,
$V$ a neighbourhood of $0$ in $X$, and $W\subseteq O$ a convex open neighbourhood of $z$.
For $z+Tx\in W$, choose $m\geq1$ with $x/m\in V$; the points $z+jTx/m$, $0\leq j\leq m$,
lie in $W$, so the local orbit $O(z,O,V)$ contains $(z+N)\cap W$, which is dense in $W$.
So the action is turbulent, and by Hjorth's turbulence theorem
({prf:ref}`thm-hjorth-turbulence`) $E^Z_N$ is not classifiable by countable
structures, nor is $E^Y_N$, which contains it. Finally, let $y_0\in U$,
$O_0=(U-y_0)\cap Z$, and $\{d_j\}$ a countable dense subset of $N$. For $z\in Z$ let $j(z)$
be the least $j$ with $z+d_j\in O_0$, which exists by density and depends Borel on $z$ as
$O_0$ is open; then $z\mapsto y_0+z+d_{j(z)}$ reduces $E^Z_N$ to the restriction of
$E^Y_N$ to $U$, as the added vectors lie in $N$.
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
