(sec-complete-metric-spaces)=
# Complete metric spaces

A pseudometric space is complete if every Cauchy sequence in it converges ({prf:ref}`def-cauchy-sequence`). It is enough that every sequence with summable steps converges
({prf:ref}`thm-complete-criteria`), and completeness is also characterised by the intersections of closed sets whose diameters tend to $0$ ({prf:ref}`thm-cantor-intersection`). In a complete metric
space the complete subspaces are the closed ones ({prf:ref}`prop-complete-subspaces`). Completeness depends on the metric, and not only on its topology ({prf:ref}`ex-complete-metric-spaces`).

Topological spaces that have a complete metric are studied on the page about Polish spaces ({prf:ref}`def-polish-space`). Complete topological groups are treated with their uniformities
({prf:ref}`def-cauchy-nets`). Completions are treated in a section of their own ({prf:ref}`def-metric-completion`), and complete uniform spaces in [](#sec-complete-uniform-spaces).

:::{prf:definition} Cauchy sequence, complete space
:label: def-cauchy-sequence

Let $X$ be a pseudometric space. A sequence $(x_n)$ in $X$ is a *Cauchy sequence* if for every $\varepsilon>0$ there is $N\in\mathbb{N}$ with $d(x_m,x_n)<\varepsilon$ for all $m,n\ge N$. The space $X$ is *complete* if every Cauchy
sequence in $X$ converges. A set $A\subseteq X$ is *complete* if the subspace $A$ is complete.
:::

:::{prf:proposition} Cauchy sequences
:label: prop-cauchy-sequences

Let $X$ be a pseudometric space and $(x_n)$ a sequence in $X$.

1. If $(x_n)$ converges, it is a Cauchy sequence. If $(x_n)$ is a Cauchy sequence, the set of its terms is bounded.
1. If $(x_n)$ is a Cauchy sequence and $x\in X$ is a cluster point of $(x_n)$, for example the limit of a subsequence, then $(x_n)$ converges to $x$.
1. The sequence $(x_n)$ is a Cauchy sequence if and only if for every $\varepsilon>0$ there is $N$ with $d(x_n,x_N)<\varepsilon$ for all $n\ge N$, and if and only if there is a sequence $(b_N)$ of real numbers with $b_N\to0$ and
   $d(x_m,x_n)\le b_N$ for all $N$ and all $m,n\ge N$.
1. If $\sum_{n=0}^\infty d(x_n,x_{n+1})<\infty$, then $(x_n)$ is a Cauchy sequence. If it converges to $x$, then $d(x_n,x)\le\sum_{k=n}^\infty d(x_k,x_{k+1})$ for every $n$.
1. If $(x_n)$ is a Cauchy sequence and $(\varepsilon_n)$ a sequence of positive real numbers, there is a strictly increasing map $\varphi\colon\mathbb{N}\to\mathbb{N}$ such that $d(x_m,x_{\varphi(n)})<\varepsilon_n$ for all $n$ and
   all $m\ge\varphi(n)$.
1. If $f\colon X\to Y$ is a uniformly continuous map to a pseudometric space $Y$ and $(x_n)$ is a Cauchy sequence, then $(f(x_n))$ is a Cauchy sequence.

:::

:::{prf:proof}
(1) If $(x_n)$ converges to $x$, then $d(x_m,x_n)\le d(x_m,x)+d(x,x_n)$, and both terms are small for large $m$ and $n$. If $(x_n)$ is a Cauchy sequence, there is $N$ with $d(x_n,x_N)<1$ for all $n\ge N$. So all terms lie in the ball
with centre $x_N$ and radius $1+\max_{n<N}d(x_n,x_N)$.

(2) Let $\varepsilon>0$ and choose $N$ with $d(x_m,x_n)<\frac\varepsilon2$ for all $m,n\ge N$. There is $m\ge N$ with $d(x_m,x)<\frac\varepsilon2$. So $d(x_n,x)<\varepsilon$ for all $n\ge N$.

(3) If $d(x_n,x_N)<\frac\varepsilon2$ for all $n\ge N$, then $d(x_m,x_n)<\varepsilon$ for all $m,n\ge N$. For the second condition let $b_N=\sup_{m,n\ge N}d(x_m,x_n)$, which is finite by (1) and tends to $0$ if $(x_n)$ is a Cauchy
sequence. The converse is clear.

(4) For $m\ge n\ge N$ we have $d(x_n,x_m)\le\sum_{k=n}^{m-1}d(x_k,x_{k+1})\le\sum_{k=N}^\infty d(x_k,x_{k+1})$ ({prf:ref}`prop-distance-function`(1)), and the last sums tend to $0$ for $N\to\infty$. The second claim follows from
the first inequality for $m\to\infty$, because $d(x_n,x_m)\to d(x_n,x)$ ({prf:ref}`prop-distance-function`(2)).

(5) By recursion let $\varphi(n)$ be a number larger than all $\varphi(k)$ with $k<n$ such that $d(x_m,x_{m'})<\varepsilon_n$ for all $m,m'\ge\varphi(n)$.

(6) Let $\varepsilon>0$, let $\delta>0$ be such that $d(f(x),f(x'))<\varepsilon$ if $d(x,x')<\delta$ ({prf:ref}`prop-metric-convergence`(4)), and let $N$ satisfy $d(x_m,x_n)<\delta$ for all $m,n\ge N$. Then
$d(f(x_m),f(x_n))<\varepsilon$ for all $m,n\ge N$.
:::

:::{prf:theorem} Criteria for completeness
:label: thm-complete-criteria

For a pseudometric space $X$ the following are equivalent:

- (a) $X$ is complete;
- (b) every sequence $(x_n)$ in $X$ with $\sum_{n=0}^\infty d(x_n,x_{n+1})<\infty$ converges;
- (c) every proper filter on $X$ that contains, for every $\varepsilon>0$, a set of diameter less than $\varepsilon$ converges.

:::

:::{prf:proof}
(a)$\Rightarrow$(c) Let $\mathcal{F}$ be such a filter. For $n\in\mathbb{N}$ choose $M_n\in\mathcal{F}$ with $\operatorname{diam}(M_n)<2^{-n}$ and $x_n\in M_0\cap\dots\cap M_n$. If $m\ge n$, then $x_m,x_n\in M_n$ and $d(x_m,x_n)<2^{-n}$. So
$(x_n)$ is a Cauchy sequence, and it converges to a point $x$, with $d(x_n,x)\le2^{-n}$ ({prf:ref}`prop-distance-function`(2)). For $y\in M_n$ we have $d(y,x)\le d(y,x_n)+d(x_n,x)<2^{1-n}$. So $M_n\subseteq B(x,2^{1-n})$, and
$\mathcal{F}$ converges to $x$.

(c)$\Rightarrow$(b) By {prf:ref}`prop-cauchy-sequences`(4) such a sequence is a Cauchy sequence. So the filter generated by the sets $\{x_n:n\ge N\}$ with $N\in\mathbb{N}$ satisfies the condition in (c), and it converges to a point $x$. Then
$(x_n)$ converges to $x$.

(b)$\Rightarrow$(a) Let $(x_n)$ be a Cauchy sequence. By {prf:ref}`prop-cauchy-sequences`(5) it has a subsequence $(y_n)$ with $d(y_n,y_{n+1})<2^{-n}$ for all $n$. This subsequence converges by (b), and so $(x_n)$ converges
({prf:ref}`prop-cauchy-sequences`(2)).
:::

:::{prf:theorem} Cantor's intersection theorem
:label: thm-cantor-intersection

For a pseudometric space $X$ the following are equivalent:

- (a) $X$ is complete;
- (b) if $F_0\supseteq F_1\supseteq F_2\supseteq\cdots$ are nonempty closed subsets of $X$ and $\operatorname{diam}(F_n)\to0$, then $\bigcap_{n\in\mathbb{N}}F_n\ne\emptyset$;
- (c) if a set $\mathcal{C}$ of closed subsets of $X$ has the finite intersection property and contains, for every $\varepsilon>0$, a set of diameter less than $\varepsilon$, then $\bigcap\mathcal{C}\ne\emptyset$.

If $X$ is a metric space, the intersections in (b) and (c) have at most one point.
:::

:::{prf:proof}
(a)$\Rightarrow$(c) The sets that contain a finite intersection of sets of $\mathcal{C}$ form a proper filter. It converges to a point $x\in X$ by {prf:ref}`thm-complete-criteria`. Let $F\in\mathcal{C}$. Every neighbourhood of $x$ belongs to the
filter, so it meets $F$, and $x\in\overline{F}=F$.

(c)$\Rightarrow$(b) The set of all $F_n$ satisfies the conditions of (c).

(b)$\Rightarrow$(a) Let $(x_n)$ be a Cauchy sequence and let $F_n$ be the closure of $\{x_m:m\ge n\}$. Then $\operatorname{diam}(F_n)=\operatorname{diam}\{x_m:m\ge n\}\to0$ ({prf:ref}`prop-bounded-sets`(1)). A point $x$ that lies in all $F_n$ is a cluster
point of $(x_n)$, and $(x_n)$ converges to $x$ ({prf:ref}`prop-cauchy-sequences`(2)).

If $x$ and $y$ lie in such an intersection, then $d(x,y)<\varepsilon$ for every $\varepsilon>0$, and $x=y$ if $X$ is a metric space.
:::

:::{prf:proposition} Complete subspaces and products
:label: prop-complete-subspaces

Let $X$ be a pseudometric space.

1. If $X$ is complete, every closed subset of $X$ is complete.
1. If $X$ is a metric space, every complete subset of $X$ is closed. So a subset of a complete metric space is complete if and only if it is closed.
1. The union of finitely many complete subsets of $X$ is complete.
1. The product of a finite nonempty family $(X_i)_{i\in I}$ of nonempty pseudometric spaces is complete if and only if every $X_i$ is complete.

:::

:::{prf:proof}
(1) A Cauchy sequence in a closed set $A$ converges to a point of $X$, and this point lies in $\overline{A}=A$.

(2) Let $A\subseteq X$ be complete and $x\in\overline{A}$. There is a sequence in $A$ that converges to $x$ ({prf:ref}`prop-metric-convergence`(2)). It is a Cauchy sequence, so it has a limit $a\in A$. As $X$ is a Hausdorff space
({prf:ref}`thm-metric-perfectly-normal`), $x=a\in A$ ({prf:ref}`prop-unique-limits`).

(3) A Cauchy sequence in $A_1\cup\dots\cup A_k$ has a subsequence in some $A_j$. This subsequence is a Cauchy sequence, so it converges in $A_j$, and the whole sequence has the same limit ({prf:ref}`prop-cauchy-sequences`(2)).

(4) A sequence in the product is a Cauchy sequence if and only if all its coordinates are Cauchy sequences, and it converges to $x$ if and only if every coordinate converges to the coordinate of $x$. This shows that the product is
complete if all $X_i$ are. Conversely let the product be complete, $j\in I$, and $(y_n)$ a Cauchy sequence in $X_j$. Choose points $x_i\in X_i$ for $i\ne j$. The points with $j$-th coordinate $y_n$ and other coordinates $x_i$ form a Cauchy
sequence in the product. It converges, and so does $(y_n)$.
:::

:::{prf:proposition} Spaces with compact balls are complete
:label: prop-compact-balls-complete

Let $X$ be a pseudometric space. If there is $r>0$ such that the closed ball $B[x,r]$ is compact for every $x\in X$, then $X$ is complete. In particular proper spaces and compact pseudometric spaces are complete.
:::

:::{prf:proof}
Let $(x_n)$ be a Cauchy sequence and $N$ a number with $d(x_n,x_N)<r$ for all $n\ge N$. The terms with $n\ge N$ lie in the compact set $B[x_N,r]$. So $(x_n)$ has a cluster point ({prf:ref}`prop-compact-cluster-points`(1)), and it
converges by {prf:ref}`prop-cauchy-sequences`(2). Compact pseudometric spaces are proper ({prf:ref}`prop-proper-metric-spaces`(2)).
:::

:::{prf:example}
:label: ex-complete-metric-spaces

1. The spaces $\mathbb{R}^n$ with the Euclidean metric are proper ({prf:ref}`thm-heine-borel`), so they are complete.
1. The subspaces $\mathbb{Q}$ and $(0,1)$ of $\mathbb{R}$ are not closed, so they are not complete. As $(0,1)$ is homeomorphic to $\mathbb{R}$, completeness is not a property of the topology.
1. Let $X$ be a metric space such that for some $\varepsilon>0$ different points have distance at least $\varepsilon$. Then every Cauchy sequence in $X$ is eventually constant, and $X$ is complete. In particular the discrete metric is complete. The metric
   $|x-y|$ on $\{\frac1n:n\ge1\}$ also defines the discrete topology, and it is not complete, because $(\frac1n)$ is a Cauchy sequence without a limit in this set.

:::

% history

The construction of the real numbers from sequences of rational numbers, by Cantor and Méray,
rests on the condition of Cauchy for the convergence of a sequence (pp. 18–19 of
{cite}`Engelking1989`). In the thesis of 1906 Fréchet carried this condition over to abstract
spaces, and distinguished the classes in which it implies convergence (no. 37 of
{cite}`Frechet1906`); the rational numbers are the example of a class in which it does not (no.
38 of {cite}`Frechet1906`). Hausdorff introduced the word complete in 1914 for the metric spaces
in which every Cauchy sequence converges, and showed that every metric space is contained in a
complete one, by the method of Cantor and Méray (p. 315 of {cite}`Hausdorff1914`). Weil extended
the notion to uniform spaces in 1936 (p. 1004 of {cite}`Weil1936`; notes to Section 8.3 of
{cite}`Engelking1989`).

Cantor proved {prf:ref}`thm-cantor-intersection` for the line, in 1880. For complete metric
spaces the implication from (a) to (b) was proved by Hausdorff (Theorem I, p. 318 of
{cite}`Hausdorff1914`). Kuratowski observed in 1930 that the condition also suffices for
completeness, and proved the equivalence with (c) in a book of 1933
({cite}`Kuratowski1930Complets`; notes to Section 4.3 of {cite}`Engelking1989`). That compact
metric spaces are complete, as in {prf:ref}`prop-compact-balls-complete`, was proved by Fréchet
in 1910 ({cite}`Frechet1910Abstraits`; notes to Section 4.3 of {cite}`Engelking1989`).

The text follows Engelking (Section 4.3 of {cite}`Engelking1989`) for metric spaces, and the
sixth chapter of Kelley's book {cite:p}`Kelley1975` for pseudometrics and for the description of
completeness by filters. The equivalence of (a) and (c) in {prf:ref}`thm-complete-criteria` is
Kelley's Theorem 24.

% formalisation-note

The statements are formalised in Mathlib, in the files `Cauchy.lean` of the folders `Topology/UniformSpace` and `Topology/MetricSpace`, by Jeremy Avigad, Robert Y. Lewis, Johannes Hölzl, Mario Carneiro, and Sébastien Gouëzel.
In Mathlib a space is complete if every Cauchy filter on it converges; for pseudometric spaces this is condition (c) of {prf:ref}`thm-complete-criteria`.
