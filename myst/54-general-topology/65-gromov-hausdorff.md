(sec-gromov-hausdorff)=
# The Gromov–Hausdorff distance

The Gromov–Hausdorff distance of two nonempty compact metric spaces is the infimum of the
Hausdorff distances of their images under isometric maps to a common metric space
({prf:ref}`def-gromov-hausdorff-distance`). The infimum is attained, and it is $0$ if and only
if the two spaces are isometric ({prf:ref}`thm-gromov-hausdorff-realised`). So it is a metric on
the set of isometry classes of nonempty compact metric spaces, and this metric space is complete
and separable ({prf:ref}`thm-gromov-hausdorff-space`). Gromov's precompactness criterion
describes families of compact metric spaces in which every sequence has a convergent subsequence
({prf:ref}`thm-gromov-precompactness`).

We write $d_H$ for the Hausdorff distance of {prf:ref}`def-hausdorff-distance`. The distance is
defined here for compact spaces only. The definition makes sense for all metric spaces, but then
different spaces can have distance $0$; for example $\mathbb{Q}\cap[0,1]$ and $[0,1]$ do.

:::{prf:definition} Gromov–Hausdorff distance
:label: def-gromov-hausdorff-distance

Let $X$ and $Y$ be nonempty compact metric spaces. The *Gromov–Hausdorff distance* of $X$ and $Y$ is
$$
d_{GH}(X,Y)=\inf d_H(\Phi(X),\Psi(Y)),
$$
where the infimum is taken over all metric spaces $W$ and all isometric maps $\Phi\colon X\to W$ and $\Psi\colon Y\to W$.
:::

The infimum over the metrics on $X\sqcup Y$ that extend the metrics of $X$ and $Y$ is the same
number. The number is finite, because there are isometric maps of $X$ and $Y$ to a common metric
space by {prf:ref}`thm-metric-sums`, and images of compact spaces are bounded.

:::{prf:theorem} The infimum is attained
:label: thm-gromov-hausdorff-realised

Let $X$ and $Y$ be nonempty compact metric spaces.

1. There are a compact metric space $W$ and isometric maps $\Phi\colon X\to W$ and $\Psi\colon Y\to W$ with $W=\Phi(X)\cup\Psi(Y)$ and $d_H(\Phi(X),\Psi(Y))=d_{GH}(X,Y)$.
1. There are isometric maps $\Phi\colon X\to\ell^\infty(\mathbb{N})$ and $\Psi\colon Y\to\ell^\infty(\mathbb{N})$ with $d_H(\Phi(X),\Psi(Y))=d_{GH}(X,Y)$.
1. We have $d_{GH}(X,Y)=0$ if and only if $X$ and $Y$ are isometric.

:::

:::{prf:proof}
(1) Let $m=d_{GH}(X,Y)$. For $n\ge1$ there are a metric space $W_n$ and isometric maps $\Phi_n\colon X\to W_n$ and $\Psi_n\colon Y\to W_n$ with $d_H(\Phi_n(X),\Psi_n(Y))<m+\frac1n$. Let $\delta_n(x,y)=d(\Phi_n(x),\Psi_n(y))$ for $x\in X$ and $y\in Y$. By the triangle inequality in $W_n$ we have
$$
|\delta_n(x,y)-\delta_n(x',y')|\le d(x,x')+d(y,y').
$$
By {prf:ref}`prop-hausdorff-distance`(1) for every $x\in X$ there is $y'\in Y$ with $\delta_n(x,y')<m+1$, and hence $0\le\delta_n(x,y)\le m+1+\operatorname{diam}Y$ for all $x\in X$ and $y\in Y$. Let $D\subseteq X\times Y$ be the product of countable dense subsets of $X$ and $Y$, which exist by {prf:ref}`thm-compact-metric-spaces`. By a diagonal argument
there is a subsequence of $(\delta_n)$ that converges at every point of $D$, and by the inequality above it converges at every point of $X\times Y$. We may assume that $(\delta_n)$ itself converges, and we let $\delta$ be the limit. It satisfies the same inequality.

Let $\varrho_n$ be the pseudometric on $X\sqcup Y$ that is induced from $W_n$ by $\Phi_n$ and $\Psi_n$. It is given by the distances of $X$ and $Y$ and by $\delta_n$, so the sequence $(\varrho_n)$ converges pointwise to a pseudometric $\varrho$, which is given by the distances of $X$ and $Y$ and by $\delta$. Let $W$ be the metric space of
$(X\sqcup Y,\varrho)$ from {prf:ref}`prop-metric-identification`, and $\Phi$ and $\Psi$ the canonical maps, which are isometric. The space $W=\Phi(X)\cup\Psi(Y)$ is compact by {prf:ref}`prop-compact-sets`.

Let $x\in X$. For every $n$ there is $y_n\in Y$ with $\delta_n(x,y_n)<m+\frac1n$, and a subsequence of $(y_n)$ converges to some $y\in Y$. As $\delta_n(x,y)\le\delta_n(x,y_n)+d(y_n,y)$, we get $\delta(x,y)\le m$. So $d(\Phi(x),\Psi(Y))\le m$, and in the same way $d(\Psi(y),\Phi(X))\le m$ for all $y\in Y$. Hence
$d_H(\Phi(X),\Psi(Y))\le m$, and there is equality by the definition of $m$.

(2) The space $W$ in (1) is separable, so there is an isometric map from $W$ to $\ell^\infty(\mathbb{N})$ by {prf:ref}`thm-kuratowski-embedding`, and the claim follows from {prf:ref}`prop-hausdorff-distance`(6).

(3) If $d_{GH}(X,Y)=0$, then in (1) the compact, and hence closed, sets $\Phi(X)$ and $\Psi(Y)$ have Hausdorff distance $0$. So they are equal by {prf:ref}`prop-hausdorff-distance`(3), and $\Psi^{-1}\circ\Phi\colon X\to Y$ is an isometry. The converse is clear.
:::

A *correspondence* between two sets $X$ and $Y$ is a set $R\subseteq X\times Y$ such that every $x\in X$ belongs to some pair $(x,y)\in R$ and every $y\in Y$ belongs to some pair $(x,y)\in R$. For metric spaces the *distortion* of $R$ is
$$
\operatorname{dis}(R)=\sup\{|d(x,x')-d(y,y')|:(x,y),(x',y')\in R\}.
$$

:::{prf:proposition} Correspondences
:label: prop-gromov-hausdorff-correspondences

Let $X$ and $Y$ be nonempty compact metric spaces. Then $d_{GH}(X,Y)=\frac12\inf\operatorname{dis}(R)$, where the infimum is taken over all correspondences $R$ between $X$ and $Y$.
:::

:::{prf:proof}
Let $R$ be a correspondence and $\varepsilon>0$ with $\operatorname{dis}(R)\le2\varepsilon$. The projections $\Phi\colon R\to X$ and $\Psi\colon R\to Y$ satisfy the condition of {prf:ref}`def-glued-distance` with $Z=R$, and by {prf:ref}`prop-glued-distance` the glued distance $d_\varepsilon$ is a metric on $X\sqcup Y$ with
$d_\varepsilon(x,y)=\varepsilon$ for $(x,y)\in R$. So $d_{GH}(X,Y)\le d_H(X,Y)\le\varepsilon$ by {prf:ref}`prop-hausdorff-distance`(1). Hence $d_{GH}(X,Y)\le\frac12\operatorname{dis}(R)$.

Conversely let $r>d_{GH}(X,Y)$. There are isometric maps $\Phi\colon X\to W$ and $\Psi\colon Y\to W$ to a metric space with $d_H(\Phi(X),\Psi(Y))<r$. By {prf:ref}`prop-hausdorff-distance`(1) the set $R$ of all $(x,y)$ with $d(\Phi(x),\Psi(y))<r$ is a correspondence. For $(x,y),(x',y')\in R$ the triangle inequality in $W$ gives
$|d(x,x')-d(y,y')|\le2r$, and so $\frac12\operatorname{dis}(R)\le r$.
:::

:::{prf:proposition} Approximation by maps on subsets
:label: prop-gromov-hausdorff-approximation

Let $X$ and $Y$ be nonempty compact metric spaces, $S\subseteq X$ a set, $\Phi\colon S\to Y$ a map, and $\varepsilon_1,\varepsilon_2,\varepsilon_3\ge0$. Suppose that

1. every $x\in X$ has distance at most $\varepsilon_1$ from some point of $S$;
1. $|d(s,t)-d(\Phi(s),\Phi(t))|\le\varepsilon_2$ for all $s,t\in S$;
1. every $y\in Y$ has distance at most $\varepsilon_3$ from some point of $\Phi(S)$.

Then $d_{GH}(X,Y)\le\varepsilon_1+\frac12\varepsilon_2+\varepsilon_3$.
:::

:::{prf:proof}
Let $R$ be the set of all $(x,y)\in X\times Y$ for which there is $s\in S$ with $d(x,s)\le\varepsilon_1$ and $d(\Phi(s),y)\le\varepsilon_3$. By (1) and (3) it is a correspondence. If $(x,y),(x',y')\in R$ with the points $s,s'\in S$, then $|d(x,x')-d(s,s')|\le2\varepsilon_1$ and $|d(\Phi(s),\Phi(s'))-d(y,y')|\le2\varepsilon_3$. So
$\operatorname{dis}(R)\le2\varepsilon_1+\varepsilon_2+2\varepsilon_3$, and the claim follows from {prf:ref}`prop-gromov-hausdorff-correspondences`.
:::

:::{prf:definition} Gromov–Hausdorff space
:label: def-gromov-hausdorff-space

The *Gromov–Hausdorff space* $\mathcal{GH}$ is the set of isometry classes of nonempty compact metric spaces with the map $d_{GH}$, which depends only on the isometry classes of the two spaces. By {prf:ref}`thm-kuratowski-embedding` every compact metric space is isometric to a subset of $\ell^\infty(\mathbb{N})$, so the isometry classes
form a set. We do not distinguish between a compact metric space and its isometry class.
:::

:::{prf:theorem} The Gromov–Hausdorff space
:label: thm-gromov-hausdorff-space

The map $d_{GH}$ is a metric on $\mathcal{GH}$. The metric space $\mathcal{GH}$ is complete, and it is separable: the isometry classes of finite metric spaces with rational distances are dense in it.
:::

:::{prf:proof}
The map $d_{GH}$ is symmetric, and by {prf:ref}`thm-gromov-hausdorff-realised`(3) it is $0$ only for isometric spaces. Let $X$, $Y$, and $Z$ be nonempty compact metric spaces. By {prf:ref}`thm-gromov-hausdorff-realised`(1) there are a metric space $V$ that contains $X$ and $Y$ with $d_H(X,Y)=d_{GH}(X,Y)$, and a metric space $W$ that
contains $Y$ and $Z$ with $d_H(Y,Z)=d_{GH}(Y,Z)$. In the gluing $V\sqcup_YW$, which contains $V$ and $W$ by {prf:ref}`prop-glued-metric-space`, we have $d_H(X,Z)\le d_H(X,Y)+d_H(Y,Z)$. So $d_{GH}(X,Z)\le d_{GH}(X,Y)+d_{GH}(Y,Z)$.

*Completeness.* By {prf:ref}`prop-cauchy-sequences` it is enough to show that a sequence $(X_n)$ of nonempty compact metric spaces with $d_{GH}(X_n,X_{n+1})<2^{-n}$ for all $n$ converges. By {prf:ref}`thm-gromov-hausdorff-realised`(1) there are metric spaces $W_n$ that contain $X_n$ and $X_{n+1}$ with
$d_H(X_n,X_{n+1})<2^{-n}$. Let $Y_0=X_0$, and let $Y_{n+1}$ be the gluing of $Y_n$ and $W_n$ along $X_n$. It contains $Y_n$ and $X_{n+1}$. Let $Y$ be the completion of the direct limit of the spaces $Y_n$ from {prf:ref}`thm-metric-direct-limit`. It contains all spaces $X_n$, with $d_H(X_n,X_{n+1})<2^{-n}$. So the sets $X_n$ form a
Cauchy sequence in $\mathcal{K}(Y)$, which converges to some $K\in\mathcal{K}(Y)$ by {prf:ref}`thm-hausdorff-metric-complete`(2). As $d_{GH}(X_n,K)\le d_H(X_n,K)$, the sequence $(X_n)$ converges to $K$ in $\mathcal{GH}$.

*Separability.* Let $X$ be a nonempty compact metric space and $\varepsilon>0$. By {prf:ref}`thm-compact-metric-spaces` there is a finite set $S\subseteq X$ such that every point of $X$ has distance at most $\varepsilon$ from some point of $S$. For different $s,t\in S$ choose a rational number $e(s,t)=e(t,s)$ with
$d(s,t)+\varepsilon\le e(s,t)\le d(s,t)+2\varepsilon$, and let $e(s,s)=0$. For different $s,t,u\in S$ we have $e(s,u)\le d(s,t)+d(t,u)+2\varepsilon\le e(s,t)+e(t,u)$. So $e$ is a metric on $S$, and by {prf:ref}`prop-gromov-hausdorff-approximation`, applied to the identity map of $S$, we have $d_{GH}(X,(S,e))\le2\varepsilon$. There are only
countably many isometry classes of finite metric spaces with rational distances.
:::

:::{prf:proposition} Compact subsets of a metric space
:label: prop-hyperspace-gromov-hausdorff

Let $X$ be a metric space. The map from $\mathcal{K}(X)$ to $\mathcal{GH}$ that sends a nonempty compact subset of $X$ to its isometry class is $1$-Lipschitz. In particular it is continuous.
:::

:::{prf:proof}
By the definition of $d_{GH}$ we have $d_{GH}(K,L)\le d_H(K,L)$ for all $K,L\in\mathcal{K}(X)$.
:::

:::{prf:theorem} Gromov's precompactness criterion
:label: thm-gromov-precompactness

Let $\mathcal{X}\subseteq\mathcal{GH}$. Suppose that there is $C\ge0$ with $\operatorname{diam}X\le C$ for all $X\in\mathcal{X}$, and that for every $\varepsilon>0$ there is $N(\varepsilon)\in\mathbb{N}$ such that every $X\in\mathcal{X}$ is the union of at most $N(\varepsilon)$ balls of radius $\varepsilon$. Then $\mathcal{X}$ is totally bounded. So
the closure of $\mathcal{X}$ in $\mathcal{GH}$ is compact, and every sequence in $\mathcal{X}$ has a subsequence that converges in $\mathcal{GH}$.
:::

:::{prf:proof}
Let $\varepsilon>0$ and $N=N(\varepsilon)$. For every $X\in\mathcal{X}$ choose points $x_1,\dots,x_N\in X$, not necessarily different, such that $X$ is the union of the balls $B(x_i,\varepsilon)$, and let $a_{ij}(X)$ be the greatest integer that is at most $d(x_i,x_j)/\varepsilon$. These integers belong to the finite set of integers between $0$ and
$C/\varepsilon$, so there are only finitely many matrices $(a_{ij}(X))$. Let $X,X'\in\mathcal{X}$ have the same matrix, with the chosen points $x_i$ and $x_i'$. Then $|d(x_i,x_j)-d(x'_i,x'_j)|\le\varepsilon$ for all $i$ and $j$. The set $R$ of all $(x,x')\in X\times X'$ for which there is $i$ with $d(x,x_i)<\varepsilon$ and $d(x',x'_i)<\varepsilon$ is
a correspondence with $\operatorname{dis}(R)\le5\varepsilon$, so $d_{GH}(X,X')<3\varepsilon$ by {prf:ref}`prop-gromov-hausdorff-correspondences`. If we choose one space for every matrix that occurs, then $\mathcal{X}$ is contained in the union of the balls of radius $3\varepsilon$ about these finitely many spaces. The other claims follow from
the completeness of $\mathcal{GH}$ by {prf:ref}`cor-compact-closure-complete` and {prf:ref}`thm-compact-metric-spaces`.
:::

Conversely a convergent sequence of compact metric spaces satisfies the conditions of the theorem.

:::{prf:example}
:label: ex-gromov-hausdorff

Let $X$ and $Y$ be nonempty compact metric spaces.

1. We have $\frac12|\operatorname{diam}X-\operatorname{diam}Y|\le d_{GH}(X,Y)\le\frac12\max\{\operatorname{diam}X,\operatorname{diam}Y\}$. If $Y$ has only one point, then $d_{GH}(X,Y)=\frac12\operatorname{diam}X$.
1. For $\lambda>0$ let $\lambda X$ be the set $X$ with the metric $\lambda d$. Then $d_{GH}(\lambda X,\mu X)=\frac12|\lambda-\mu|\operatorname{diam}X$ for all $\lambda,\mu>0$. So the spaces $\lambda X$ converge to a space with one point for $\lambda\to0$.
1. For $n\ge1$ let $D_n$ be a space with $n$ points whose mutual distances are $1$. Then $d_{GH}(D_m,D_n)=\frac12$ for $m\ne n$ with $m,n\ge1$. So $\{D_n:n\ge1\}$ is a bounded subset of $\mathcal{GH}$ that is not totally bounded.
1. The spaces $C_n=\{0,\frac1n,\dots,\frac{n-1}n\}$ with the metric $d(s,t)=\min\{|s-t|,1-|s-t|\}$ converge in $\mathcal{GH}$ to the circle $\mathbb{R}/\mathbb{Z}$ with the metric that is defined by the same formula on $[0,1)$.

:::

:::{prf:proof}
(1) Let $R$ be a correspondence between $X$ and $Y$. For $x,x'\in X$ there are $y,y'\in Y$ with $(x,y),(x',y')\in R$, so $d(x,x')\le d(y,y')+\operatorname{dis}(R)\le\operatorname{diam}Y+\operatorname{dis}(R)$. Hence $\operatorname{diam}X-\operatorname{diam}Y\le\operatorname{dis}(R)$, and the first inequality follows from
{prf:ref}`prop-gromov-hausdorff-correspondences` and symmetry. The correspondence $X\times Y$ has distortion at most $\max\{\operatorname{diam}X,\operatorname{diam}Y\}$. If $Y$ has one point, both bounds are $\frac12\operatorname{diam}X$.

(2) The first inequality in (1) gives $\ge$. The diagonal of $X\times X$ is a correspondence between $\lambda X$ and $\mu X$ with distortion $|\lambda-\mu|\operatorname{diam}X$. By (1) a space with one point has distance $\frac12\lambda\operatorname{diam}X$ from $\lambda X$.

(3) Let $m>n$ and let $R$ be a correspondence between $D_m$ and $D_n$. Two different points of $D_m$ belong to pairs of $R$ with the same point of $D_n$, so $\operatorname{dis}(R)\ge1$. The other inequality is in (1).

(4) Every point of the circle has distance at most $\frac1{2n}$ from some point of $C_n$, so $d_{GH}(C_n,\mathbb{R}/\mathbb{Z})\le\frac1{2n}$ by {prf:ref}`prop-gromov-hausdorff-approximation`.
:::

% history

Edwards defined a distance of compact metric spaces in 1975, in a paper on the space of all such
spaces {cite:p}`Edwards1975`. Tuzhilin showed in a note of 2016 that it is the distance of this
section, in another form, and that the basic properties are already proved there
{cite:p}`Tuzhilin2016`. Gromov introduced the distance in 1981, by the metrics on the disjoint
union of the two spaces, for the proof that a finitely generated group of polynomial growth has
a nilpotent subgroup of finite index, and stated that it is a metric on the compact spaces up to
isometry (§6, p. 63 of {cite}`Gromov1981`).

{prf:ref}`thm-gromov-precompactness` is Gromov's criterion for the convergence of a subsequence,
which was an ingredient of that proof (§6, p. 64 of {cite}`Gromov1981`; Chapter I.5, Theorem
5.41 of {cite}`BridsonHaefliger1999`). Gromov embeds all spaces of the family in one compact
metric space; the proof given here counts matrices of distances. Rouyer observed in 2011 that a
proof of the completeness of the Gromov–Hausdorff space is not easy to find in the literature,
and gave one (Section 2, Theorem 0 of {cite}`Rouyer2011`).

Gromov, and Bridson and Haefliger, define the distance for all metric spaces. The latter use
relations between the two spaces, which are here called correspondences, and their distance is
twice the one used here (Chapter I.5, 5.33–5.36 of {cite}`BridsonHaefliger1999`). The formula of
{prf:ref}`prop-gromov-hausdorff-correspondences` is also in Rouyer's paper (Lemma 1 of
{cite}`Rouyer2011`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/MetricSpace/GromovHausdorff.lean` and `Topology/MetricSpace/GromovHausdorffRealized.lean` by Sébastien Gouëzel, except for {prf:ref}`prop-gromov-hausdorff-correspondences`. The metric, the completeness, and the second countability of the space in {prf:ref}`thm-gromov-hausdorff-space` are instances without names in
the first file.
