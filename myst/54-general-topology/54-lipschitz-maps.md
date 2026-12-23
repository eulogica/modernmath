(sec-lipschitz-maps)=
# Lipschitz maps

A map between pseudometric spaces is Lipschitz if it multiplies distances by at most a constant ({prf:ref}`def-lipschitz-map`). Lipschitz maps are uniformly continuous, and they preserve bounded sets
({prf:ref}`prop-lipschitz-maps`). A real-valued Lipschitz function on a subset extends to the whole space with the same constant ({prf:ref}`thm-lipschitz-extension`). A map that is Lipschitz and does not contract distances by more
than a constant factor is bi-Lipschitz, and two pseudometrics related in this way have the same topology, the same bounded sets, and the same Cauchy sequences ({prf:ref}`prop-bi-lipschitz-maps`).

Quasi-isometries, for which the estimates need only hold up to an additive constant, are treated in the section on finitely generated groups ({prf:ref}`def-quasi-isometry`). Hölder maps are treated in a section of their own ({prf:ref}`def-holder-map`).

:::{prf:definition} Lipschitz map
:label: def-lipschitz-map

Let $X$ and $Y$ be pseudometric spaces, $f\colon X\to Y$ a map, and $K\ge0$ a real number.

1. The map $f$ is *$K$-Lipschitz* if $d(f(x),f(x'))\le K\,d(x,x')$ for all $x,x'\in X$, and it is *Lipschitz* if it is $K$-Lipschitz for some $K$.
1. For $A\subseteq X$, the map $f$ is *$K$-Lipschitz on $A$* if its restriction to $A$ is $K$-Lipschitz. It is *locally Lipschitz* if every point of $X$ has a neighbourhood on which $f$ is Lipschitz.
1. The map $f$ is *$K$-antilipschitz* if $d(x,x')\le K\,d(f(x),f(x'))$ for all $x,x'\in X$, and it is *antilipschitz* if it is $K$-antilipschitz for some $K$.

:::

:::{prf:proposition} Lipschitz maps
:label: prop-lipschitz-maps

Let $X$, $Y$, and $Z$ be pseudometric spaces and $f\colon X\to Y$ a $K$-Lipschitz map.

1. The map $f$ is uniformly continuous, and so it is continuous.
1. The map $f$ is $L$-Lipschitz for every $L\ge K$. If $g\colon Y\to Z$ is $L$-Lipschitz, then $g\circ f$ is $LK$-Lipschitz. If $Y=X$, the iterate $f^n$ is $K^n$-Lipschitz for every $n\in\mathbb{N}$.
1. For $x\in X$ and $r>0$ the set $f(B[x,r])$ is contained in $B[f(x),Kr]$, and $f(B(x,r))$ is contained in $B(f(x),Kr)$ if $K>0$. If $A\subseteq X$ is bounded, then $f(A)$ is bounded and $\operatorname{diam}f(A)\le K\operatorname{diam}A$.
1. Let $(Y_i)_{i\in I}$ be a finite nonempty family of pseudometric spaces, and give $\prod_{i\in I}Y_i$ the maximum of the pseudometrics of the $Y_i$. The projections of the product are $1$-Lipschitz. If $f_i\colon X\to Y_i$ is $K_i$-Lipschitz for every
   $i$, then the map $x\mapsto(f_i(x))_{i\in I}$ is $(\max_iK_i)$-Lipschitz.
1. For $y\in X$ and nonempty $A\subseteq X$ the functions $x\mapsto d(x,y)$ and $x\mapsto d(x,A)$ are $1$-Lipschitz. The function $d\colon X\times X\to\mathbb{R}$ is $2$-Lipschitz for the maximum pseudometric on $X\times X$.
1. If $g\colon X\to Y$ is continuous and $K$-Lipschitz on a set $A$, then $g$ is $K$-Lipschitz on $\overline{A}$.
1. If $f$ is a proper map and $Y$ is a proper space, then $X$ is a proper space.

:::

:::{prf:proof}
(1) Let $\varepsilon>0$ and $\delta=\frac{\varepsilon}{K+1}$. If $d(x,x')<\delta$, then $d(f(x),f(x'))\le K\delta<\varepsilon$ ({prf:ref}`prop-metric-convergence`(4)).

(2) The first claim is clear, and $d(g(f(x)),g(f(x')))\le L\,d(f(x),f(x'))\le LK\,d(x,x')$. The last claim follows by induction, because $f^0$ is the identity, which is $1$-Lipschitz.

(3) If $d(x',x)\le r$, then $d(f(x'),f(x))\le Kr$, and if $d(x',x)<r$ and $K>0$, then $d(f(x'),f(x))\le K\,d(x',x)<Kr$. For $x,x'\in A$ we have $d(f(x),f(x'))\le K\operatorname{diam}A$.

(4) The distance of two points of the product is the maximum of the distances of their coordinates. So it is at least the distance of the $i$-th coordinates, and $\max_id(f_i(x),f_i(x'))\le\max_iK_i\cdot d(x,x')$.

(5) By {prf:ref}`prop-distance-function`(1) we have $|d(x,y)-d(x',y')|\le d(x,x')+d(y,y')\le2\max(d(x,x'),d(y,y'))$. For $y=y'$ the middle term is $d(x,x')$. The claim on $d(x,A)$ is {prf:ref}`prop-distance-to-set`(1).

(6) Let $x,x'\in\overline{A}$. There are sequences $(a_n)$ and $(a_n')$ in $A$ that converge to $x$ and $x'$ ({prf:ref}`prop-metric-convergence`(2)). Then $d(g(a_n),g(a_n'))\le K\,d(a_n,a_n')$. For $n\to\infty$ this becomes
$d(g(x),g(x'))\le K\,d(x,x')$, because $g$ and the distances are continuous ({prf:ref}`prop-distance-function`(2)).

(7) By (3) the closed ball $B[x,r]$ is contained in $f^{-1}(B[f(x),Kr])$. This set is compact ({prf:ref}`prop-proper-map-compact`), and $B[x,r]$ is a closed subset of it ({prf:ref}`prop-metric-balls`(3)). So $B[x,r]$ is compact
({prf:ref}`prop-compact-sets`(2)).
:::

:::{prf:proposition} Lipschitz functions
:label: prop-lipschitz-functions

Let $X$ be a pseudometric space and $K,L\ge0$.

1. A function $f\colon X\to\mathbb{R}$ is $K$-Lipschitz if and only if $f(x)\le f(x')+K\,d(x,x')$ for all $x,x'\in X$.
1. If $f\colon X\to\mathbb{R}$ is $K$-Lipschitz and $g\colon X\to\mathbb{R}$ is $L$-Lipschitz, then $\max(f,g)$ and $\min(f,g)$ are $\max(K,L)$-Lipschitz.

:::

:::{prf:proof}
(1) The condition says that $f(x)-f(x')\le K\,d(x,x')$ for all $x$ and $x'$. If we exchange $x$ and $x'$, we get the same bound for $f(x')-f(x)$, and so for $|f(x)-f(x')|$.

(2) Let $M=\max(K,L)$ and $h=\max(f,g)$. Then $f(x)\le f(x')+M\,d(x,x')\le h(x')+M\,d(x,x')$, and the same holds for $g(x)$. So $h(x)\le h(x')+M\,d(x,x')$, and $h$ is $M$-Lipschitz by (1). The claim on the minimum follows, because
$\min(f,g)=-\max(-f,-g)$.
:::

:::{prf:theorem} Extension of Lipschitz functions
:label: thm-lipschitz-extension

Let $X$ be a pseudometric space, $A\subseteq X$ a nonempty subset, and $K\ge0$.

1. Let $f\colon A\to\mathbb{R}$ be $K$-Lipschitz. The formulas
   $$
   g(x)=\inf_{a\in A}\bigl(f(a)+K\,d(x,a)\bigr),\qquad h(x)=\sup_{a\in A}\bigl(f(a)-K\,d(x,a)\bigr)
   $$
   define $K$-Lipschitz functions $g,h\colon X\to\mathbb{R}$ that extend $f$. Every $K$-Lipschitz function $e\colon X\to\mathbb{R}$ that extends $f$ satisfies $h\le e\le g$.
1. Let $I$ be a nonempty set and $\ell^\infty(I)$ the metric space of the bounded functions $u\colon I\to\mathbb{R}$, with $d(u,v)=\sup_{i\in I}|u(i)-v(i)|$. Every $K$-Lipschitz map $A\to\ell^\infty(I)$ extends to a $K$-Lipschitz map
   $X\to\ell^\infty(I)$. In particular every $K$-Lipschitz map from $A$ to $\mathbb{R}^n$ with the maximum metric extends to a $K$-Lipschitz map $X\to\mathbb{R}^n$.

:::

:::{prf:proof}
(1) Let $x,x'\in X$. For $a,b\in A$ we have $f(b)\le f(a)+K\,d(b,a)\le f(a)+K\,d(b,x)+K\,d(x,a)$, so $f(a)+K\,d(x,a)\ge f(b)-K\,d(b,x)$. Hence $g(x)$ is a real number. As $f(a)+K\,d(x,a)\le f(a)+K\,d(x',a)+K\,d(x,x')$ for every $a\in A$, also
$g(x)\le g(x')+K\,d(x,x')$, and $g$ is $K$-Lipschitz ({prf:ref}`prop-lipschitz-functions`(1)). For $x\in A$ all numbers $f(a)+K\,d(x,a)$ are at least $f(x)$, with equality for $a=x$, so $g(x)=f(x)$. The function $-h$ arises from $-f$
in the same way as $g$ from $f$, so $h$ is also a $K$-Lipschitz extension of $f$. If $e$ is a $K$-Lipschitz extension of $f$, then $f(a)-K\,d(x,a)\le e(x)\le f(a)+K\,d(x,a)$ for all $a\in A$, and so $h(x)\le e(x)\le g(x)$.

(2) Let $F\colon A\to\ell^\infty(I)$ be $K$-Lipschitz. For every $i\in I$ the function $a\mapsto F(a)(i)$ is $K$-Lipschitz, and by (1) it has a $K$-Lipschitz extension $G_i\colon X\to\mathbb{R}$. Fix $a\in A$. Then
$|G_i(x)|\le|F(a)(i)|+K\,d(x,a)$ for all $x\in X$ and $i\in I$. So $G(x)=(G_i(x))_{i\in I}$ is a bounded function on $I$, and $\sup_{i\in I}|G_i(x)-G_i(x')|\le K\,d(x,x')$. For $I=\{1,\dots,n\}$ the space $\ell^\infty(I)$ is $\mathbb{R}^n$ with
the maximum metric.
:::

:::{prf:proposition} Locally Lipschitz maps
:label: prop-locally-lipschitz

Let $X$, $Y$, and $Z$ be pseudometric spaces.

1. Lipschitz maps are locally Lipschitz, and locally Lipschitz maps are continuous.
1. If $f\colon X\to Y$ and $g\colon Y\to Z$ are locally Lipschitz, then $g\circ f$ is locally Lipschitz. If $f\colon X\to Y$ and $g\colon X\to Z$ are locally Lipschitz, then so is $(f,g)\colon X\to Y\times Z$, for the maximum pseudometric. If
   $f,g\colon X\to\mathbb{R}$ are locally Lipschitz, then so are $\max(f,g)$ and $\min(f,g)$.
1. If $f\colon X\to Y$ is locally Lipschitz and $C\subseteq X$ is compact, then $f$ is Lipschitz on $C$.

:::

:::{prf:proof}
(1) The first claim is clear. If $f$ is Lipschitz on a neighbourhood $U$ of $x$, then $f|_U$ is continuous ({prf:ref}`prop-lipschitz-maps`(1)), and so $f$ is continuous at $x$.

(2) Let $x\in X$, let $V$ be a neighbourhood of $f(x)$ on which $g$ is Lipschitz, and let $U$ be a neighbourhood of $x$ on which $f$ is Lipschitz. By (1) the set $U\cap f^{-1}(V)$ is a neighbourhood of $x$, and $g\circ f$ is Lipschitz on it by
{prf:ref}`prop-lipschitz-maps`(2). For the other claims take a neighbourhood of $x$ on which both $f$ and $g$ are Lipschitz, and use {prf:ref}`prop-lipschitz-maps`(4) and {prf:ref}`prop-lipschitz-functions`(2).

(3) Suppose that $f$ is not Lipschitz on $C$. Then for every $n\ge1$ there are $x_n,y_n\in C$ with $d(f(x_n),f(y_n))>n\,d(x_n,y_n)$. The set $f(C)$ is compact by (1), so its diameter $M$ is finite ({prf:ref}`prop-compact-sets`(3)
and {prf:ref}`prop-bounded-sets`(4)), and $d(x_n,y_n)\le\frac{M}{n}$. By {prf:ref}`thm-compact-metric-spaces` a subsequence of $(x_n)$ converges to a point $x\in C$. The corresponding subsequence of $(y_n)$ also converges to $x$. Let $U$ be a neighbourhood of $x$ on
which $f$ is $L$-Lipschitz. There is $n\ge L$ with $x_n,y_n\in U$, and then $n\,d(x_n,y_n)<d(f(x_n),f(y_n))\le L\,d(x_n,y_n)\le n\,d(x_n,y_n)$, a contradiction.
:::

:::{prf:proposition} Joint continuity
:label: prop-lipschitz-joint-continuity

Let $T$ be a topological space, $Y$ and $Z$ pseudometric spaces, $D\subseteq Y$ a dense subset, and $K\ge0$. Let $f\colon T\times Y\to Z$ be a map such that $f(t,\cdot)\colon Y\to Z$ is $K$-Lipschitz for every $t\in T$ and $f(\cdot,y)\colon T\to Z$ is continuous for
every $y\in D$. Then $f$ is continuous.
:::

:::{prf:proof}
Let $(t_0,y_0)\in T\times Y$ and $\varepsilon>0$. Choose $y\in D$ with $K\,d(y,y_0)<\frac\varepsilon4$ ({prf:ref}`prop-metric-convergence`(2)), and then a neighbourhood $U$ of $t_0$ with $d(f(t,y),f(t_0,y))<\frac\varepsilon4$ for all $t\in U$. If $t\in U$
and $K\,d(y',y_0)<\frac\varepsilon4$, then
$$
d(f(t,y'),f(t_0,y_0))\le K\,d(y',y)+d(f(t,y),f(t_0,y))+K\,d(y,y_0)<\tfrac\varepsilon2+\tfrac\varepsilon4+\tfrac\varepsilon4=\varepsilon.
$$
The points $(t,y')$ with these properties form a neighbourhood of $(t_0,y_0)$.
:::

:::{prf:proposition} Antilipschitz maps
:label: prop-antilipschitz-maps

Let $X$, $Y$, and $Z$ be pseudometric spaces and $f\colon X\to Y$ a $K$-antilipschitz map.

1. If $X$ is a metric space, then $f$ is injective. If $g\colon Y\to Z$ is $L$-antilipschitz, then $g\circ f$ is $KL$-antilipschitz.
1. If $g\colon Y\to X$ satisfies $f(g(y))=y$ for all $y\in Y$, then $g$ is $K$-Lipschitz. If a $K$-Lipschitz map $f'\colon X\to Y$ and a map $g\colon Y\to X$ satisfy $f'(g(y))=y$ for all $y\in Y$, then $g$ is $K$-antilipschitz.
1. If $B\subseteq Y$ is bounded, then $f^{-1}(B)$ is bounded and $\operatorname{diam}f^{-1}(B)\le K\operatorname{diam}B$.
1. If $f$ is continuous, it is inducing. So a continuous antilipschitz map on a metric space is an embedding.
1. If $f$ is uniformly continuous and $X$ is complete, then $f(X)$ is complete. If moreover $Y$ is a metric space, then $f(X)$ is closed in $Y$, and if $X$ and $Y$ are metric spaces, $f$ is a closed embedding.
1. If $f$ is continuous and surjective and $X$ is a proper metric space, then $Y$ is a proper space.

:::

:::{prf:proof}
(1) If $f(x)=f(x')$, then $d(x,x')\le K\cdot0=0$. The second claim is $d(x,x')\le K\,d(f(x),f(x'))\le KL\,d(g(f(x)),g(f(x')))$.

(2) We have $d(g(y),g(y'))\le K\,d(f(g(y)),f(g(y')))=K\,d(y,y')$ in the first case, and $d(y,y')=d(f'(g(y)),f'(g(y')))\le K\,d(g(y),g(y'))$ in the second case.

(3) For $x,x'\in f^{-1}(B)$ we have $d(x,x')\le K\,d(f(x),f(x'))\le K\operatorname{diam}B$.

(4) As $f$ is continuous, the inverse images of open sets are open. Conversely let $x\in X$, $r>0$, and $s=\frac{r}{K+1}$. If $f(x')\in B(f(x),s)$, then $d(x,x')\le Ks<r$. So $f^{-1}(B(f(x),s))$ is contained in $B(x,r)$, and every open set of $X$ is the inverse image of an
open set of $Y$. If $X$ is a metric space, $f$ is also injective by (1).

(5) Let $(f(x_n))$ be a Cauchy sequence in $f(X)$. As $f$ is antilipschitz, $(x_n)$ is also a Cauchy sequence. It converges to a point $x$, and $f(x_n)\to f(x)\in f(X)$, because $f$ is continuous. The other claims follow from
{prf:ref}`prop-complete-subspaces`(2) and from (4).

(6) Let $B$ be a closed ball in $Y$. It is closed ({prf:ref}`prop-metric-balls`(3)), so its inverse image is closed, and this set is bounded by (3). So it is compact ({prf:ref}`thm-heine-borel`(1)). As $f$ is surjective, $B=f(f^{-1}(B))$, and this set is compact ({prf:ref}`prop-compact-sets`(3)).
:::

:::{prf:proposition} Bi-Lipschitz maps
:label: prop-bi-lipschitz-maps

Let $X$ and $Y$ be pseudometric spaces and $f\colon X\to Y$ a map.

1. The map $f$ is Lipschitz and antilipschitz if and only if it is *bi-Lipschitz*, that is, if there is $L\ge1$ with $L^{-1}d(x,x')\le d(f(x),f(x'))\le L\,d(x,x')$ for all $x,x'\in X$. If $f$ is $K$-Lipschitz and $K'$-antilipschitz, one can take
   $L=\max(1,K,K')$.
1. If $f$ is bi-Lipschitz, it is inducing, a set $A\subseteq X$ is bounded if and only if $f(A)$ is bounded, a sequence $(x_n)$ in $X$ is a Cauchy sequence if and only if $(f(x_n))$ is a Cauchy sequence, and a set $A\subseteq X$ is
   complete if and only if $f(A)$ is complete.
1. Let $d_1$ and $d_2$ be pseudometrics on a set $S$ and $L\ge1$ with $L^{-1}d_1\le d_2\le L\,d_1$. Then $d_1$ and $d_2$ define the same topology and the same uniformity, and they have the same bounded sets and the same Cauchy sequences.

:::

:::{prf:proof}
(1) If $f$ is $K$-Lipschitz and $K'$-antilipschitz, then the inequalities hold for $L=\max(1,K,K')$, because $L^{-1}d(x,x')\le L^{-1}K'\,d(f(x),f(x'))\le d(f(x),f(x'))$. Conversely the inequalities say that $f$ is $L$-Lipschitz and $L$-antilipschitz.

(2) The first claim is {prf:ref}`prop-antilipschitz-maps`(4), since $f$ is continuous. The second one follows from {prf:ref}`prop-lipschitz-maps`(3) and {prf:ref}`prop-antilipschitz-maps`(3), because $A\subseteq f^{-1}(f(A))$. The inequalities of (1) for
$x_m$ and $x_n$ give the third claim. For the last one, the restriction $f|_A$ is also bi-Lipschitz. If $A$ is complete, so is $f(A)$ by {prf:ref}`prop-antilipschitz-maps`(5). Conversely let $f(A)$ be complete and $(x_n)$ a Cauchy sequence in $A$. Then
$(f(x_n))$ converges to a point $f(x)$ with $x\in A$, and $d(x_n,x)\le L\,d(f(x_n),f(x))\to0$.

(3) Apply (2) to the identity map from $(S,d_1)$ to $(S,d_2)$. By {prf:ref}`prop-lipschitz-maps`(1) this map and its inverse are uniformly continuous, so the uniformities agree ({prf:ref}`prop-metric-balls`(5)).
:::

:::{prf:example}
:label: ex-lipschitz-maps

1. The function $x\mapsto x^2$ on $\mathbb{R}$ satisfies $|x^2-y^2|=|x+y|\,|x-y|$. So it is $2r$-Lipschitz on $[-r,r]$, and it is locally Lipschitz, but it is not Lipschitz.
1. The function $x\mapsto\sqrt{x}$ on $[0,1]$ is uniformly continuous, because $|\sqrt{x}-\sqrt{y}|^2\le|x-y|$. It is not Lipschitz, because $\frac{\sqrt{x}-\sqrt{0}}{x-0}=\frac{1}{\sqrt{x}}$ is unbounded for $x\to0$. By
   {prf:ref}`prop-locally-lipschitz`(3) it is not locally Lipschitz.
1. If $J\subseteq\mathbb{R}$ is an interval and $f\colon J\to\mathbb{R}$ is differentiable with $|f'|\le K$, then $f$ is $K$-Lipschitz by the mean value theorem.
1. The Euclidean metric and the maximum metric on $\mathbb{R}^n$ satisfy the inequalities of {prf:ref}`prop-bi-lipschitz-maps`(3) with $L=\sqrt{n}$ ({prf:ref}`prop-finite-product-metric`(2)).

:::

% history

Lipschitz maps take their name from a condition in the theory of differential equations. In 1868
Lipschitz proved the existence and uniqueness of the solutions of a system of ordinary
differential equations whose right-hand side satisfies it in the unknown functions
{cite:p}`Lipschitz1868`. The method, by polygons, was that of Euler and Cauchy; the course that
Moigno published in 1844 after Cauchy's lectures had assumed a bounded and continuous derivative
(Section 5 of {cite}`BufetovZavolokin2025`).

The extension of Lipschitz functions was found in 1934. McShane proved
{prf:ref}`thm-lipschitz-extension`(1) for subsets of an arbitrary metric space (Theorem 1 of
{cite}`McShane1934`), and Whitney gave the same construction in a footnote to the paper on the
extension of differentiable functions (p. 63 of {cite}`Whitney1934`). Both used the formula with
the supremum; the one with the infimum was used by Czipszer and Gehér in 1955
({cite}`CzipszerGeher1955`; {cite}`Gutev2024`). McShane's paper treats in the same way the
functions with a concave modulus of continuity that tends to $0$ at $0$, and so the Hölder
functions (Theorem 2 and Corollary 1 of {cite}`McShane1934`). In the same year 1934 Kirszbraun
showed that Lipschitz maps from a subset of a Euclidean space to a Euclidean space extend with
the same constant {cite:p}`Kirszbraun1934`. For the Euclidean metric this does not follow from
{prf:ref}`thm-lipschitz-extension`(2), which concerns the maximum metric.

The definition and the extension theorem follow the first chapter of the book of Benyamini and
Lindenstrauss {cite:p}`BenyaminiLindenstrauss2000`, whose Lemma 1.1 contains the existence of
the extensions for metric spaces. The results on locally Lipschitz, antilipschitz, and
bi-Lipschitz maps are arranged as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib. The definitions and most results are in the files `Lipschitz.lean` of the two folders `EMetricSpace` and `MetricSpace` of `Topology`, by Rohan Mitta, Kevin Buzzard, Alistair Tucker,
Johannes Hölzl, Yury Kudryashov, and Winston Yin. Antilipschitz and bi-Lipschitz maps are treated in the files `Antilipschitz.lean`, by Yury Kudryashov, and `Bilipschitz.lean`, by Jireh Loreaux, and some results are in files by Sébastien Gouëzel.
