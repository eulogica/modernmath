(sec-hausdorff-distance)=
# The Hausdorff distance

The Hausdorff distance of two nonempty sets in a pseudometric space is at most $r$ if and only if every point of each of the two sets has distance at most $r$ from the other set ({prf:ref}`def-hausdorff-distance`). It is a metric on the
set of nonempty closed bounded subsets of a metric space $X$ ({prf:ref}`def-hausdorff-metric`), and this space of subsets is complete, or totally bounded, if $X$ is ({prf:ref}`thm-hausdorff-metric-complete`
and {prf:ref}`thm-hausdorff-metric-compact`). On the set of nonempty compact subsets the topology of the Hausdorff metric depends only on the topology of $X$ ({prf:ref}`thm-hausdorff-vietoris`).

As in {prf:ref}`def-distance-to-set` and {prf:ref}`def-thickening` we write $d(x,A)$ for the
distance of a point to a nonempty set, and $B(A,r)$ and $B[A,r]$ for the open and the closed
$r$-thickening. The Hausdorff distance is used only for nonempty sets.

:::{prf:definition} Hausdorff distance
:label: def-hausdorff-distance

Let $A$ and $C$ be nonempty subsets of a pseudometric space $X$. The *Hausdorff distance* of $A$ and $C$ is

$$
d_H(A,C)=\max\Bigl\{\sup_{a\in A}d(a,C),\ \sup_{c\in C}d(c,A)\Bigr\}\in[0,\infty]
$$
:::

:::{prf:proposition} Hausdorff distance
:label: prop-hausdorff-distance

Let $X$ be a pseudometric space and let $A,C,E\subseteq X$ be nonempty sets.

1. For $r\ge0$ we have $d_H(A,C)\le r$ if and only if $A\subseteq B[C,r]$ and
   $C\subseteq B[A,r]$. If $d_H(A,C)<r$, then $A\subseteq B(C,r)$ and $C\subseteq B(A,r)$,
   so every point of one of the two sets has distance less than $r$ from some point of the
   other. Hence $d_H(A,C)$ is the infimum of all $r>0$ with $A\subseteq B(C,r)$ and
   $C\subseteq B(A,r)$.
1. We have $d_H(A,A)=0$, $d_H(A,C)=d_H(C,A)$, and $d_H(A,E)\le d_H(A,C)+d_H(C,E)$.
1. We have $d_H(A,C)=0$ if and only if $\overline{A}=\overline{C}$. Moreover
   $d_H(\overline{A},\overline{C})=d_H(A,C)$.
1. If $A$ and $C$ are bounded, then $d_H(A,C)\le\operatorname{diam}(A\cup C)<\infty$.
1. For every $x\in X$ we have $d(x,C)\le d(x,A)+d_H(A,C)$.
1. If $f$ is an isometric map from $X$ to a pseudometric space, then $d_H(f(A),f(C))=d_H(A,C)$.
   For $x,y\in X$ we have $d_H(\{x\},\{y\})=d(x,y)$.
1. If $(A_i)_{i\in I}$ and $(C_i)_{i\in I}$ are nonempty families of nonempty subsets of $X$, then
   $d_H\bigl(\bigcup_{i\in I}A_i,\bigcup_{i\in I}C_i\bigr)\le\sup_{i\in I}d_H(A_i,C_i)$. If $A'$
   and $C'$ are nonempty subsets of a pseudometric space $X'$, then
   $d_H(A\times A',C\times C')\le\max\{d_H(A,C),d_H(A',C')\}$ in $X\times X'$ with the maximum of
   the two distances.

:::

:::{prf:proof}
(1) The first claim is the definition, because $\sup_{a\in A}d(a,C)\le r$ means $A\subseteq B[C,r]$. If $d_H(A,C)<r$, all numbers $d(a,C)$ and $d(c,A)$ are less than $r$. So the infimum is at most $d_H(A,C)$, and it is not smaller by the first claim.

(2) The first two claims are clear. For the third one we may assume that $d_H(A,C)$ and $d_H(C,E)$ are finite. Let $r>d_H(A,C)$ and $s>d_H(C,E)$. By (1) and {prf:ref}`prop-thickenings` we have $A\subseteq B(C,r)\subseteq B(B(E,s),r)\subseteq B(E,r+s)$, and in the same way
$E\subseteq B(A,r+s)$. So $d_H(A,E)\le r+s$ by (1).

(3) By (1) with $r=0$ and {prf:ref}`prop-thickenings`(1), $d_H(A,C)=0$ means $A\subseteq\overline{C}$ and $C\subseteq\overline{A}$, which is $\overline{A}=\overline{C}$. In particular $d_H(A,\overline{A})=0=d_H(C,\overline{C})$, and the second claim follows from (2).

(4) For $a\in A$ and $c\in C$ we have $d(a,C)\le d(a,c)\le\operatorname{diam}(A\cup C)$ and $d(c,A)\le\operatorname{diam}(A\cup C)$. The union of two bounded sets is bounded.

(5) For $a\in A$ we have $d(x,C)\le d(x,a)+d(a,C)\le d(x,a)+d_H(A,C)$ by {prf:ref}`prop-distance-to-set`(1). The infimum over all $a\in A$ gives the claim.

(6) We have $d(f(a),f(C))=d(a,C)$ for $a\in A$, and $d(f(c),f(A))=d(c,A)$ for $c\in C$. The second claim is clear.

(7) We may assume that the right-hand sides are finite. Let $r$ be greater than the right-hand side. A point of $\bigcup_{i\in I}A_i$ belongs to some $A_i$, and by (1) it has distance less than $r$ from some point of $C_i$. For $(a,a')\in A\times A'$ there are $c\in C$ and $c'\in C'$ with $d(a,c)<r$ and
$d(a',c')<r$, so $(a,a')$ has distance less than $r$ from $(c,c')$. The two sets can be exchanged, and the claims follow from (1).
:::

:::{prf:definition} Hausdorff metric
:label: def-hausdorff-metric

Let $X$ be a metric space. We write $\mathcal{F}(X)$ for the set of nonempty closed bounded subsets of $X$, and $\mathcal{K}(X)$ for the set of nonempty compact subsets of $X$. Compact sets are closed and bounded, so $\mathcal{K}(X)\subseteq\mathcal{F}(X)$. By
{prf:ref}`prop-hausdorff-distance`(2)–(4) the Hausdorff distance is a metric on $\mathcal{F}(X)$. It is called the *Hausdorff metric*, and $\mathcal{F}(X)$ and $\mathcal{K}(X)$ are metric spaces with it.
:::

:::{prf:proposition} Maps between spaces of subsets
:label: prop-hausdorff-metric-maps

Let $X$ and $Y$ be metric spaces.

1. The map $x\mapsto\{x\}$ from $X$ to $\mathcal{K}(X)$ is isometric, and its image is closed.
1. For $x,y\in X$ and $A,C\in\mathcal{F}(X)$ we have $|d(x,A)-d(y,C)|\le d(x,y)+d_H(A,C)$. So $(x,A)\mapsto d(x,A)$ is a $2$-Lipschitz function on $X\times\mathcal{F}(X)$.
1. The map $(A,C)\mapsto A\cup C$ from $\mathcal{F}(X)\times\mathcal{F}(X)$ to $\mathcal{F}(X)$ is $1$-Lipschitz, and it maps $\mathcal{K}(X)\times\mathcal{K}(X)$ to $\mathcal{K}(X)$.
1. The map $(A,C)\mapsto A\times C$ from $\mathcal{F}(X)\times\mathcal{F}(Y)$ to $\mathcal{F}(X\times Y)$ is $1$-Lipschitz, and it maps $\mathcal{K}(X)\times\mathcal{K}(Y)$ to $\mathcal{K}(X\times Y)$.
1. If $f\colon X\to Y$ is uniformly continuous, then $K\mapsto f(K)$ is a uniformly continuous map from $\mathcal{K}(X)$ to $\mathcal{K}(Y)$. It is isometric if $f$ is isometric.

:::

:::{prf:proof}
(1) The map is isometric by {prf:ref}`prop-hausdorff-distance`(6). If $K\in\mathcal{K}(X)$ contains two different points $y$ and $z$, and $d_H(\{x\},K)<r$, then $d(y,z)\le d(y,x)+d(x,z)<2r$. So the ball with centre $K$ and radius $\frac12d(y,z)$ contains no set with exactly one point.

(2) By {prf:ref}`prop-distance-to-set`(1) and {prf:ref}`prop-hausdorff-distance`(5) we have $d(y,C)\le d(x,y)+d(x,C)\le d(x,y)+d(x,A)+d_H(A,C)$, and the two pairs can be exchanged.

(3) and (4) follow from {prf:ref}`prop-hausdorff-distance`(7). Finite unions and products of compact sets are compact by {prf:ref}`prop-compact-sets` and {prf:ref}`thm-tychonoff`, and unions and products of two closed bounded sets are closed and bounded.

(5) Let $\varepsilon>0$, and let $\delta>0$ be such that $d(x,y)<\delta$ implies $d(f(x),f(y))<\varepsilon$. If $d_H(K,L)<\delta$, every point of $K$ has distance less than $\delta$ from some point of $L$, so every point of $f(K)$ has distance less than $\varepsilon$ from some point of $f(L)$.
The sets can be exchanged, and hence $d_H(f(K),f(L))\le\varepsilon$. The last claim is {prf:ref}`prop-hausdorff-distance`(6).
:::

:::{prf:proposition} Hausdorff metric and distance functions
:label: prop-hausdorff-distance-functions

Let $X$ be a metric space and $A,C\in\mathcal{F}(X)$. Then

$$
d_H(A,C)=\sup_{x\in X}|d(x,A)-d(x,C)|.
$$

So for every $x_0\in X$ the map that sends $A$ to the function $x\mapsto d(x,A)-d(x,x_0)$ is an isometric map from $\mathcal{F}(X)$ to the space of bounded continuous real-valued functions on $X$ with the supremum metric.
:::

:::{prf:proof}
By {prf:ref}`prop-hausdorff-distance`(5) we have $|d(x,A)-d(x,C)|\le d_H(A,C)$ for all $x\in X$. For $a\in A$ the number $|d(a,A)-d(a,C)|$ is $d(a,C)$, and for $c\in C$ the number $|d(c,A)-d(c,C)|$ is $d(c,A)$. So the supremum is at least $d_H(A,C)$. The function
$x\mapsto d(x,A)-d(x,x_0)$ is continuous by {prf:ref}`prop-distance-to-set`(1), and it is bounded, because its absolute value is at most $d_H(A,\{x_0\})$.
:::

:::{prf:theorem} Completeness of the Hausdorff metric
:label: thm-hausdorff-metric-complete

Let $X$ be a metric space.

1. If $X$ is complete, then $\mathcal{F}(X)$ is complete.
1. If $X$ is complete, then $\mathcal{K}(X)$ is a closed subset of $\mathcal{F}(X)$, and $\mathcal{K}(X)$ is complete.
1. If $\mathcal{K}(X)$ is complete, then $X$ is complete.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-cauchy-sequences` it is enough to show that a sequence $(A_n)$ in $\mathcal{F}(X)$ with $d_H(A_n,A_{n+1})<2^{-n}$ for all $n$ converges. By {prf:ref}`prop-hausdorff-distance` we have $d_H(A_n,A_m)<2^{1-n}$ for $m\ge n$ and
$|d(x,A_n)-d(x,A_m)|\le d_H(A_n,A_m)$ for all $x\in X$. So the continuous functions $x\mapsto d(x,A_n)$ converge uniformly to a continuous function $g$ on $X$, and $L=\{x\in X:g(x)=0\}$ is closed.

Let $x\in A_n$. By {prf:ref}`prop-hausdorff-distance`(1) there are points $x_k\in A_k$ for $k\ge n$ with $x_n=x$ and $d(x_k,x_{k+1})<2^{-k}$. They form a Cauchy sequence, whose limit $y$ satisfies $d(x,y)\le2^{1-n}$ by {prf:ref}`prop-cauchy-sequences`(4). As
$d(y,A_k)\le d(y,x_k)$, we have $g(y)=0$. So $L$ is not empty and $A_n\subseteq B[L,2^{1-n}]$. For $y\in L$ and $m\ge n$ we have $d(y,A_n)\le d(y,A_m)+2^{1-n}$, and $m\to\infty$ gives $d(y,A_n)\le2^{1-n}$. So $L\subseteq B[A_n,2^{1-n}]$. In particular $L$ is
bounded by {prf:ref}`prop-thickenings`(6), and $d_H(A_n,L)\le2^{1-n}$. Hence $L\in\mathcal{F}(X)$ is the limit of $(A_n)$.

(2) Let $L\in\mathcal{F}(X)$ be the limit of a sequence in $\mathcal{K}(X)$, and let $\varepsilon>0$. There is $K\in\mathcal{K}(X)$ with $d_H(K,L)<\varepsilon$. The compact set $K$ is contained in a finite union of balls of radius $\varepsilon$, and $L$ is contained in the union of the balls of radius
$2\varepsilon$ with the same centres. So $L$ is totally bounded. It is a closed subset of a complete space, so it is complete, and by {prf:ref}`thm-compact-metric-spaces` it is compact. The second claim follows from (1), because closed subsets of complete spaces are complete.

(3) By {prf:ref}`prop-hausdorff-metric-maps`(1) the space $X$ is isometric to a closed subset of $\mathcal{K}(X)$, which is complete by {prf:ref}`prop-complete-subspaces`.
:::

:::{prf:theorem} Compactness and separability
:label: thm-hausdorff-metric-compact

Let $X$ be a metric space.

1. If $D$ is dense in $X$, the nonempty finite subsets of $D$ are dense in $\mathcal{K}(X)$. The
   space $\mathcal{K}(X)$ is separable if and only if $X$ is separable.
1. If $X$ is totally bounded, then $\mathcal{F}(X)$ and $\mathcal{K}(X)$ are totally bounded.
1. The space $\mathcal{K}(X)$ is compact if and only if $X$ is compact. If $X$ is compact, then
   $\mathcal{F}(X)=\mathcal{K}(X)$.

:::

:::{prf:proof}
(1) Let $K\in\mathcal{K}(X)$ and $\varepsilon>0$. There are $x_1,\dots,x_n\in K$ such that $K$ is contained in the union of the balls $B(x_i,\varepsilon)$, and there are $y_i\in D$ with $d(x_i,y_i)<\varepsilon$. The set $S=\{y_1,\dots,y_n\}$ satisfies $K\subseteq B(S,2\varepsilon)$ and
$S\subseteq B(K,\varepsilon)$, so $d_H(K,S)\le2\varepsilon$. If $D$ is countable, it has only countably many finite subsets. Conversely $X$ is isometric to a subspace of $\mathcal{K}(X)$ by {prf:ref}`prop-hausdorff-metric-maps`(1), and subspaces of separable metric spaces are separable by
{prf:ref}`thm-separable-metric-spaces`.

(2) Let $\varepsilon>0$, and let $S\subseteq X$ be a finite set such that $X$ is the union of the balls $B(s,\varepsilon)$ with $s\in S$. For $A\in\mathcal{F}(X)$ let $S_A$ be the set of all $s\in S$ with $d(s,A)<\varepsilon$. Every $a\in A$ belongs to a ball $B(s,\varepsilon)$ with $s\in S$, and then $s\in S_A$. So
$S_A$ is not empty, and $d_H(A,S_A)\le\varepsilon$. The set $S$ has only finitely many nonempty subsets, and these belong to $\mathcal{K}(X)$. So $\mathcal{F}(X)$ and $\mathcal{K}(X)$ are covered by finitely many balls of radius $2\varepsilon$.

(3) If $X$ is compact, it is complete and totally bounded by {prf:ref}`thm-compact-metric-spaces`, and so is $\mathcal{K}(X)$ by (2) and {prf:ref}`thm-hausdorff-metric-complete`. Hence $\mathcal{K}(X)$ is compact. All closed subsets of $X$ are compact by {prf:ref}`prop-compact-sets`.
Conversely, if $\mathcal{K}(X)$ is compact, then $X$ is compact, because it is isometric to a closed subset of $\mathcal{K}(X)$.
:::

:::{prf:example}
:label: ex-hausdorff-distance

1. For closed bounded intervals $[a,b]$ and $[a',b']$ of $\mathbb{R}$ the Hausdorff distance is $\max\{|a-a'|,|b-b'|\}$.
1. In $\mathbb{R}$ we have $d_H(\mathbb{Z},\mathbb{R})=\frac12$ and $d_H(\{0\},\mathbb{R})=\infty$, and the Hausdorff distance of $\mathbb{Q}\cap[0,1]$ and $[0,1]$ is $0$.
1. Let $K_0\supseteq K_1\supseteq\dots$ be nonempty compact subsets of a metric space. Then $(K_n)$ converges to $\bigcap_{n\in\mathbb{N}}K_n$ in the Hausdorff metric. For example, the unions of $2^n$ intervals of length $3^{-n}$ in the construction of the
   Cantor set converge to the Cantor set.
1. Two metrics on a set can define the same topology and the same nonempty closed bounded subsets, but Hausdorff metrics with different topologies. On $\mathbb{N}$ let $d(m,n)=1$ for $m\ne n$ and $d'(m,n)=|2^{-m}-2^{-n}|$. For both metrics the topology is discrete and all subsets are closed and bounded. The
   sets $A_n=\{0,1,\dots,n\}$ converge to $\mathbb{N}$ for $d'_H$, but not for $d_H$.

:::

:::{prf:proof}
(1) For $x\in\mathbb{R}$ we have $d(x,[a',b'])=\max\{a'-x,x-b',0\}$. The supremum of these numbers for $x\in[a,b]$ is $\max\{a'-a,b-b',0\}$. The other supremum is $\max\{a-a',b'-b,0\}$, and the greater one of the two is $\max\{|a-a'|,|b-b'|\}$.

(2) The distance of $\frac12$ to $\mathbb{Z}$ is $\frac12$, and no real number has a greater distance to $\mathbb{Z}$. The second claim is clear, and the last one is {prf:ref}`prop-hausdorff-distance`(3).

(3) Let $K=\bigcap_{n\in\mathbb{N}}K_n$ and $\varepsilon>0$. By {prf:ref}`thm-compact-sets-hausdorff`(4) the open set $B(K,\varepsilon)$ contains some $K_n$, and then it contains $K_m$ for all $m\ge n$. If $K$ were empty, some $K_n$ would be empty by the same theorem. As $K\subseteq K_m$, we have
$d_H(K,K_m)\le\varepsilon$ for $m\ge n$.

(4) For $k>n$ we have $d'(k,A_n)\le2^{-n}$ and $d(k,A_n)=1$. So $d'_H(A_n,\mathbb{N})\le2^{-n}$ and $d_H(A_n,\mathbb{N})=1$.
:::

% history

In 1905 Pompeiu studied the convergence of bounded closed sets of the plane, with the sum of the
two suprema of {prf:ref}`def-hausdorff-distance` as their distance ({cite}`Pompeiu1905`; Problem
4.5.23(a) of {cite}`Engelking1989`). Hausdorff asked in 1914 whether the sets of a metric space
can be given distances that satisfy the axioms of a metric, and answered the question by the
larger of the two suprema (Chapter VIII, §6, p. 293 of {cite}`Hausdorff1914`). The same section
treats the first properties of the distance and the sets of subsets of a totally bounded or
compact space (Chapter VIII, §6, pp. 294–295 of {cite}`Hausdorff1914`).

For the completeness of the space of closed bounded sets Engelking refers to a work of Hahn of
1932, and for that of the space of compact sets and for the isometric map of
{prf:ref}`prop-hausdorff-distance-functions` to works of Kuratowski of 1956 and 1948 (Problem
4.5.23(c), (d), and (f) of {cite}`Engelking1989`). Gromov used the compactness of the space of
compact subsets of a compact space in 1981 in the proof of the criterion of
[](#sec-gromov-hausdorff) (§6, p. 65 of {cite}`Gromov1981`).

The text follows the problems of Engelking (Problem 4.5.23 of {cite}`Engelking1989`) and the
section of Kechris on spaces of compact sets, where the empty set is added as an isolated point
(Section 4.F of {cite}`Kechris1995`). Bridson and Haefliger define the distance by the
neighbourhoods of the two sets, as in {prf:ref}`prop-hausdorff-distance`(1), and prove that the
space of closed subsets of a compact metric space is compact (Chapter I.5, Definition 5.30 and
Lemma 5.31 of {cite}`BridsonHaefliger1999`).

% formalisation-note

The statements are formalised in Mathlib, except for {prf:ref}`prop-hausdorff-distance-functions`. The Hausdorff distance is in `Topology/MetricSpace/HausdorffDistance.lean` and the Hausdorff metric in `Topology/MetricSpace/Closeds.lean`, both by Sébastien Gouëzel, and the uniform
structure on sets of subsets is in `Topology/UniformSpace/Closeds.lean`, by Attila Gáspár.
