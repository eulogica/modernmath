(sec-polish-metric-spaces)=
# Classification of Polish metric spaces

Polish metric spaces are uncountable structures, but they can be coded by points
of a standard Borel space, in two equivalent ways: by the distances between the
points of a dense sequence, or as closed subsets of the Urysohn space. Isometry
of compact metric spaces is smooth (Gromov), while isometry of all Polish metric
spaces is as complicated as an orbit equivalence relation can be (Clemens, Gao
and Kechris). Homeomorphism of compact metric spaces lies strictly in between
the smooth relations and the analytic ones.

:::{prf:definition} The Urysohn space
:label: def-urysohn-space

A Polish metric space is *universal* if every Polish metric space embeds
isometrically into it, and *ultrahomogeneous* if every isometry between
finite subsets extends to an isometry of the whole space. The *Urysohn
space* $\mathbb{U}$ is a universal, ultrahomogeneous Polish metric space; any
two Polish metric spaces with these properties are isometric
(Section 1.2, Theorem 1.2.5 and Exercises 1.2.7–1.2.9 of {cite}`Gao2009`). Its
isometry group $\mathrm{Iso}(\mathbb{U})$ is a universal Polish group
({prf:ref}`thm-uspenskij-urysohn`).
:::

:::{prf:definition} Codes of Polish metric spaces
:label: def-metric-codes

Let $\mathcal{X}$ be the set of $r=(r_{i,j})\in\mathbb{R}^{\mathbb{N}\times\mathbb{N}}$
such that $r_{i,j}\geq0$ with equality exactly when $i=j$, $r_{i,j}=r_{j,i}$, and
$r_{i,j}\leq r_{i,k}+r_{k,j}$ for all $i,j,k$; it is a $G_\delta$ subset of
$\mathbb{R}^{\mathbb{N}\times\mathbb{N}}$, hence Polish. For $r\in\mathcal{X}$, $X_r$
is the completion of the metric space $(\mathbb{N},r)$
(Section 14.1 of {cite}`Gao2009`). Alternatively, Polish metric spaces are coded by
the closed subsets of $\mathbb{U}$, in the Effros Borel space $F(\mathbb{U})$.
The two codings are equivalent. There is a Borel embedding
$J\colon\mathcal{X}\to F(\mathbb{U})$ such that $J(r)$ is isometric with $X_r$, and a
Borel embedding $j\colon F(\mathbb{U})\to J(\mathcal{X})$ such that $j(F)$ is
isometric with $F$; from them one obtains a Borel isomorphism between
$J(\mathcal{X})$ and $F(\mathbb{U})$ that preserves isometry types
(Theorems 14.1.1–14.1.3 of {cite}`Gao2009`). Write $\cong_i$
for isometry of Polish metric spaces, on either space of codes.
:::

:::{prf:theorem} Gromov
:label: thm-gromov-compact

Isometry of compact metric spaces is smooth (Theorem 14.2.1 of {cite}`Gao2009`).
Clemens, Gao and Kechris state it in this form, as concrete classifiability,
and credit it to Gromov's book on metric structures
(Theorem 3.9 of {cite}`ClemensGaoKechris2001`).
:::

:::{prf:theorem}
:label: thm-graphs-below-isometry

Isomorphism of countable graphs is Borel reducible to isometry of Polish metric
spaces; in particular, isometry of Polish metric spaces is not smooth
(Theorem 14.2.2 of {cite}`Gao2009`).
:::

:::{prf:theorem} Gao–Kechris
:label: thm-isometry-orbit

Let $E_I$ be the orbit equivalence relation of the action of
$\mathrm{Iso}(\mathbb{U})$ on $F(\mathbb{U})$. Then ${\cong_i}\leq_BE_I$: isometry of
Polish metric spaces is Borel reducible to an orbit equivalence relation of a
Polish group action (Theorem 14.2.3 of {cite}`Gao2009`).
:::

:::{prf:theorem} Clemens–Gao–Kechris
:label: thm-clemens-gao-kechris

For every Polish group $G$ and Borel $G$-space $X$, $E^X_G\leq_B{\cong_i}$
(Theorem 14.3.4 of {cite}`Gao2009`; Theorem 2.1 of {cite}`ClemensGaoKechris2001`). Consequently $E_I$ is a universal orbit
equivalence relation, and isometry of Polish metric spaces is Borel bireducible
with the universal orbit equivalence relation $E_{\mathrm{orb}}$
(Corollaries 14.3.5 and 14.3.6 of {cite}`Gao2009`). Clemens, Gao and Kechris
announce that Gao and Kechris proved this and that Clemens independently proved
the reduction of every orbit equivalence relation to $\cong_i$ by a different
method (Section 2 of {cite}`ClemensGaoKechris2001`); Gao presents Clemens's proof
(Section 14.3 of {cite}`Gao2009`).
:::

:::{prf:remark}
:label: rem-metric-subclasses

Clemens, Gao and Kechris determine the complexity of isometry on several classes
of Polish metric spaces (Section 3 of {cite}`ClemensGaoKechris2001`). Isometry of
ultrametric Polish spaces, and isometry of zero-dimensional locally compact Polish
metric spaces, are Borel bireducible with isomorphism of countable graphs (Gao
and Kechris) (Theorems 3.1 and 3.10 of {cite}`ClemensGaoKechris2001`); isometry of
zero-dimensional Polish metric spaces is not Borel reducible to isomorphism of
countable graphs (Clemens) (Theorem 3.2 of {cite}`ClemensGaoKechris2001`); and
isometry of connected locally compact Polish metric spaces is Borel bireducible
with $E_\infty$ (Hjorth) (Theorem 3.11 of {cite}`ClemensGaoKechris2001`).
:::

:::{prf:definition} Other classifications of metric spaces
:label: def-metric-equivalences

Metric spaces $X$ and $Y$ are *homeomorphic*, *uniformly
homeomorphic* or *Lipschitz isomorphic* if there is a bijection $f\colon X\to Y$
such that $f$ and $f^{-1}$ are continuous, uniformly continuous or Lipschitz, and
*isometrically biembeddable* if each embeds isometrically into the other
(Definition 14.4.1 of {cite}`Gao2009`). On the space of codes of Polish metric spaces,
uniform homeomorphism, Lipschitz isomorphism and isometric biembeddability are
analytic equivalence relations (Exercise 14.4.1 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-homeomorphism-compact

Let ${\approx}$ be homeomorphism of Polish metric spaces and ${\approx_c}$ its
restriction to compact metric spaces.

1. ${\approx}$ is $\boldsymbol{\Sigma}^1_2$ (Proposition 14.4.2 of {cite}`Gao2009`).
1. ${\approx_c}$ is analytic (Proposition 14.4.3 of {cite}`Gao2009`).
1. ${=^+}\leq_B{\approx_c}$; in particular homeomorphism of compact metric
   spaces is not smooth (Proposition 14.4.4 of {cite}`Gao2009`). The same holds for
   connected compact metric spaces (Exercise 14.4.2 of {cite}`Gao2009`).

Gao notes that ${\approx_c}$ is Borel reducible to the universal orbit
equivalence relation, and that the exact complexity of ${\approx_c}$ was unknown
when he wrote (Section 14.4 of {cite}`Gao2009`). Hjorth records the observation of
Kechris and Solecki that ${\approx_c}$ is Borel reducible to the orbit equivalence
relation of the action of the homeomorphism group of the Hilbert cube
$[0,1]^{\mathbb{N}}$ on the space of its closed subsets
(Section 4.4 of {cite}`Hjorth2000`).
:::
