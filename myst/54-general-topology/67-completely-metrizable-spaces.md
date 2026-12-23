(sec-completely-metrizable-spaces)=
# Completely metrizable spaces

A complete metric and an incomplete metric can have the same topology. The property that depends only on the topology is that there is some compatible complete metric. Such spaces are called completely metrizable, and Polish if they are also separable ({prf:ref}`def-polish-space`). Completely metrizable spaces are Baire spaces
({prf:ref}`thm-baire-category`). This entry treats the corresponding property for pseudometrics ({prf:ref}`def-completely-pseudometrizable`), the operations under which complete metrizability is stable ({prf:ref}`prop-completely-metrizable-permanence`), and the constructions for open sets and for $G_\delta$ sets
({prf:ref}`prop-complete-metric-open-set` and {prf:ref}`lem-gdelta-closed-embedding`) that are used for {prf:ref}`thm-gdelta-polish`.

:::{prf:definition} Completely pseudometrizable space
:label: def-completely-pseudometrizable

A topological space $X$ is *completely pseudometrizable* if there is a compatible pseudometric on $X$ for which $X$ is complete. It is completely metrizable ({prf:ref}`def-polish-space`) if there is such a metric.
:::

:::{prf:proposition} Completely pseudometrizable spaces
:label: prop-completely-pseudometrizable

Let $X$ be a topological space.

1. $X$ is completely metrizable if and only if it is a completely pseudometrizable $T_0$ space.
1. $X$ is completely pseudometrizable if and only if its topology is the topology of a uniformity with the following two properties. It has a countable fundamental system of entourages, and every proper filter $\mathcal{F}$ on $X$ converges if for every entourage $V$ there is $A\in\mathcal{F}$ with $A\times A\subseteq V$.

:::

:::{prf:proof}
(1) follows from {prf:ref}`prop-metrizable-spaces`(1).

(2) By {prf:ref}`thm-metrizable-uniformity` the uniformities with a countable fundamental system of entourages are the uniformities of pseudometrics. For the uniformity of a pseudometric $d$, the condition on $\mathcal{F}$ says that $\mathcal{F}$ contains a set of diameter less than $\varepsilon$ for every $\varepsilon>0$. So by {prf:ref}`thm-complete-criteria` the
second property holds if and only if $X$ is complete for $d$.
:::

:::{prf:proposition} Permanence of complete metrizability
:label: prop-completely-metrizable-permanence

1. If there is a closed embedding of $X$ into a completely metrizable space, then $X$ is
   completely metrizable. In particular closed subspaces of completely metrizable spaces are
   completely metrizable.
1. The product of a countable family of completely metrizable spaces is completely metrizable.
1. The sum of a family of completely metrizable spaces is completely metrizable.

The same is true for completely pseudometrizable spaces.
:::

:::{prf:proof}
(1) Let $f\colon X\to Y$ be a closed embedding and $d$ a compatible complete pseudometric on $Y$. Then $(x,x')\mapsto d(f(x),f(x'))$ is a compatible pseudometric on $X$ ({prf:ref}`prop-induced-pseudometric`(2)), and $f$ is an isometry onto the closed set $f(X)$, which is complete by {prf:ref}`prop-complete-subspaces`(1).

(2) Let first $(X_i,d_i)_{i\in I}$ be a countable family of complete metric spaces, and let $d$ be the metric of {prf:ref}`def-countable-product-metric` on the product. By {prf:ref}`prop-countable-product-metric` it is compatible, and for a Cauchy sequence $(x^{(n)})$ for $d$ every sequence $(x^{(n)}_i)_n$ is a Cauchy sequence for $d_i$. So all of these
sequences converge, and $(x^{(n)})$ converges in the product. If the $d_i$ are complete pseudometrics, the separation quotients $Y_i$ of the $X_i$ are complete metric spaces by {prf:ref}`prop-metric-identification`, and $\prod_iY_i$ has a compatible complete metric $d$. The map $\pi\colon\prod_iX_i\to\prod_iY_i$ is surjective, and
inducing by the proof of {prf:ref}`prop-metrizable-permanence`(2). So $(x,x')\mapsto d(\pi(x),\pi(x'))$ is a compatible pseudometric, and it is complete because $\pi$ is surjective.

(3) Let $(X_i,d_i)_{i\in I}$ be complete pseudometric spaces. The pseudometric on the sum that is equal to $\min(1,d_i)$ on $X_i$, and equal to $1$ at pairs of points of different summands, is compatible by {prf:ref}`prop-extended-pseudometrics`. From some index on, all terms of a Cauchy sequence lie in one $X_i$, and form a Cauchy sequence for $d_i$ there. If all $d_i$ are
metrics, so is the pseudometric on the sum.
:::

:::{prf:proposition} A complete metric on an open set
:label: prop-complete-metric-open-set

Let $X$ be a metric space with metric $d$ and $U\subseteq X$ an open set with $U\ne X$. For $x,y\in U$ let
$$
d'(x,y)=d(x,y)+\left|\frac1{d(x,X\setminus U)}-\frac1{d(y,X\setminus U)}\right|.
$$
This is a metric on $U$ with $d\le d'$, and its topology is the subspace topology. If $X$ is complete, then $U$ is complete for $d'$. In particular open subspaces of completely metrizable spaces are completely metrizable.
:::

:::{prf:proof}
By {prf:ref}`prop-distance-to-set` the function $\varphi(x)=1/d(x,X\setminus U)$ is defined and continuous on $U$. Clearly $d'$ is a metric with $d\le d'$. For a sequence $(x_n)$ and a point $x$ in $U$ we have $d(x_n,x)\to0$ if and only if $d'(x_n,x)\to0$, because $\varphi$ is continuous. So the two metrics have the same topology on $U$
({prf:ref}`prop-metric-convergence`(5)).

Let $X$ be complete and let $(x_n)$ be a Cauchy sequence for $d'$. It is a Cauchy sequence for $d$ and converges to a point $x\in X$. The numbers $\varphi(x_n)$ form a Cauchy sequence too, and so there is $M>0$ with $\varphi(x_n)\le M$ for all $n$. Then $d(x_n,X\setminus U)\ge\frac1M$ for all $n$, and $d(x,X\setminus U)\ge\frac1M$ by continuity. Hence $x\in U$, and
$(x_n)$ converges to $x$ for $d'$.
:::

:::{prf:lemma} $G_\delta$ sets as closed subspaces
:label: lem-gdelta-closed-embedding

Let $X$ be a metric space, $(U_i)_{i\in I}$ a family of open subsets of $X$, and $G=\bigcap_{i\in I}U_i$. For $x\in G$ let $h_i(x)=1/d(x,X\setminus U_i)$ if $U_i\ne X$, and $h_i(x)=0$ if $U_i=X$. The map

$$
G\to X\times[0,\infty)^I,\qquad x\mapsto\bigl(x,(h_i(x))_{i\in I}\bigr)
$$

is a closed embedding.
:::

:::{prf:proof}
By {prf:ref}`prop-distance-to-set` the functions $h_i$ are defined and continuous on $G$, and so the map is continuous. The projection to $X$ is an inverse of it, and hence the map is an embedding. Its image is the set of all $(x,t)$ with $t_i\,d(x,X\setminus U_i)=1$ for all $i$ with $U_i\ne X$, and $t_i=0$ for all $i$ with $U_i=X$. In fact, if
$(x,t)$ has these properties, then $d(x,X\setminus U_i)>0$ and $x\in U_i$ for all $i$ with $U_i\ne X$, so $x\in G$ and $t_i=h_i(x)$ for all $i$. The image is closed, because the conditions are equations between continuous functions with values in $\mathbb{R}$.
:::

:::{prf:proposition} Irrational numbers
:label: prop-irrational-numbers-gdelta

The set of irrational numbers is a dense $G_\delta$ subset of $\mathbb{R}$. In particular it is comeagre.
:::

:::{prf:proof}
The set is the intersection of the countably many dense open sets $\mathbb{R}\setminus\{q\}$ with $q\in\mathbb{Q}$. So it is a $G_\delta$ set, and it is dense by {prf:ref}`thm-baire-category`. Dense $G_\delta$ sets are comeagre by {prf:ref}`prop-comeagre`(2).
:::

:::{prf:example}
:label: ex-completely-metrizable-spaces

1. Compact metrizable spaces are completely metrizable, because every compatible metric is complete ({prf:ref}`thm-compact-metric-spaces`). Discrete spaces are completely metrizable, and indiscrete spaces are completely pseudometrizable.
1. The irrational numbers form a Polish space, by {prf:ref}`prop-irrational-numbers-gdelta` and {prf:ref}`thm-gdelta-polish`, although their usual metric is not complete.
1. The space $\mathbb{Q}$ is not completely metrizable. Otherwise $\mathbb{Q}$ would be a $G_\delta$ subset of $\mathbb{R}$ by {prf:ref}`thm-gdelta-polish`. Then the dense sets $\mathbb{Q}$ and $\mathbb{R}\setminus\mathbb{Q}$ would both be comeagre, and so would be their intersection. But the empty set is not comeagre in the Baire space $\mathbb{R}$.
1. Locally compact metrizable spaces are completely metrizable. Let $X$ be such a space and $\widehat{X}$ its completion for a compatible metric ({prf:ref}`def-metric-completion`). The set $X$ is locally closed in $\widehat{X}$ by {prf:ref}`prop-locally-compact-subspaces`, that is, open in its closure $\widehat{X}$. So {prf:ref}`prop-complete-metric-open-set` applies.

:::

% history

Fréchet defined complete metric spaces in 1906 {cite:p}`Frechet1906`, and Hausdorff developed
their theory in 1914, with the completion of a metric space {cite:p}`Hausdorff1914`. The
histories of these two notions are in [](#sec-complete-metric-spaces) and
[](#sec-metric-completion). That completeness belongs to the metric, while the existence of a
complete metric belongs to the topology, became important when it was asked which subspaces of a
complete space are homeomorphic to a complete space. Alexandroff gave the answer for separable
spaces in 1924: they are the $G_\delta$ subsets {cite:p}`Alexandroff1924Premiere`. Hausdorff
extended it to all metric spaces, with a simpler proof, in the same year
{cite:p}`Hausdorff1924`. This is {prf:ref}`thm-gdelta-polish`, whose history is told in
[](#sec-polish-spaces). Čech showed in 1937 that a metrizable space is completely metrizable if
and only if it is a $G_\delta$ subset of its largest compactification ({cite}`Cech1937`; Theorem
4.3.26 of {cite}`Engelking1989`).

The idea of {prf:ref}`lem-gdelta-closed-embedding`, to embed a $G_\delta$ set as a closed
subspace of a product by means of the distances to the complements of the open sets, is in
Kuratowski's book on topology of 1933 (Lemma 4.3.22 and notes to Section 4.3 of
{cite}`Engelking1989`). The example of the rational numbers rests on the category theorem of
Baire, whose history is in [](#sec-baire-category).

The text follows Section 4.3 of Engelking's book {cite:p}`Engelking1989`, which treats metrics;
the statements on pseudometrics are obtained from those with the separation quotient.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Metrizable/CompletelyMetrizable.lean` by Etienne Marion, `Topology/MetricSpace/Polish.lean` by Sébastien Gouëzel and Justin Palumbo, and `Topology/Instances/Irrational.lean` by Yury Kudryashov.
