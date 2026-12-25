(sec-compact-metric-spaces)=
# Compact metric spaces

A set in a pseudometric space is totally bounded if, for every $\varepsilon>0$, it is covered by finitely many balls of radius $\varepsilon$ ({prf:ref}`def-totally-bounded`). This holds if and only if every sequence in the set has a Cauchy
subsequence ({prf:ref}`thm-totally-bounded-criteria`). For sets in pseudometric spaces compactness, countable compactness, and sequential compactness are equivalent, and they mean that the set is complete and totally bounded
({prf:ref}`thm-compact-metric-spaces`). Every open cover of a compact set has a Lebesgue number ({prf:ref}`thm-lebesgue-number`).

:::{prf:definition} Totally bounded set
:label: def-totally-bounded

Let $X$ be a pseudometric space. A set $A\subseteq X$ is *totally bounded* if for every $\varepsilon>0$ there is a finite set $F\subseteq X$ with $A\subseteq\bigcup_{x\in F}B(x,\varepsilon)$. The space $X$ is *totally bounded* if the set $X$ is totally
bounded.
:::

:::{prf:proposition} Totally bounded sets
:label: prop-totally-bounded-sets

Let $X$ be a pseudometric space and $A\subseteq X$.

1. If $A$ is totally bounded, then for every $\varepsilon>0$ there is a finite set $F\subseteq A$ with $A\subseteq\bigcup_{x\in F}B(x,\varepsilon)$. So $A$ is a totally bounded set if and only if the subspace $A$ is totally bounded.
1. Subsets, closures, and finite unions of totally bounded sets are totally bounded.
1. Compact sets are totally bounded. Totally bounded sets are bounded and separable.
1. If $f\colon X\to Y$ is a uniformly continuous map to a pseudometric space $Y$ and $A$ is totally bounded, then $f(A)$ is totally bounded.
1. Let $(X_i)_{i\in I}$ be a finite nonempty family of pseudometric spaces, and let $A_i\subseteq X_i$ be nonempty for every $i\in I$. The set $\prod_{i\in I}A_i$ is totally bounded in $\prod_{i\in I}X_i$ if and only if every $A_i$ is totally bounded.
1. If $X$ is proper, $A$ is totally bounded if and only if it is bounded.

:::

:::{prf:proof}
(1) Let $F_0\subseteq X$ be a finite set with $A\subseteq\bigcup_{x\in F_0}B(x,\frac\varepsilon2)$. For every $x\in F_0$ such that $B(x,\frac\varepsilon2)$ meets $A$ choose a point $a_x\in A\cap B(x,\frac\varepsilon2)$. Then
$B(x,\frac\varepsilon2)\subseteq B(a_x,\varepsilon)$, and the points $a_x$ form the required set.

(2) For subsets and unions this is clear. If $A\subseteq\bigcup_{x\in F}B(x,\frac\varepsilon2)$, then $\overline{A}$ is contained in the closed set $\bigcup_{x\in F}B[x,\frac\varepsilon2]$, and so in $\bigcup_{x\in F}B(x,\varepsilon)$.

(3) If $A$ is compact, it is covered by finitely many of the open balls $B(x,\varepsilon)$ with $x\in X$. If $A$ is totally bounded, it is contained in a finite union of balls, so it is bounded ({prf:ref}`prop-bounded-sets`). Let
$F_n$ be a finite set with $A\subseteq\bigcup_{x\in F_n}B(x,\frac1n)$ for $n\ge1$. Then $A$ is contained in the closure of the countable set $\bigcup_{n\ge1}F_n$ ({prf:ref}`prop-metric-convergence`(2)).

(4) Let $\varepsilon>0$, let $\delta>0$ be such that $d(f(x),f(x'))<\varepsilon$ if $d(x,x')<\delta$ ({prf:ref}`prop-metric-convergence`(4)), and let $F$ be a finite set with $A\subseteq\bigcup_{x\in F}B(x,\delta)$. Then
$f(A)\subseteq\bigcup_{y\in f(F)}B(y,\varepsilon)$.

(5) If $A_i\subseteq\bigcup_{x\in F_i}B(x,\varepsilon)$ for every $i\in I$, then the balls of radius $\varepsilon$ whose centres lie in the finite set $\prod_{i\in I}F_i$ cover $\prod_{i\in I}A_i$. The converse follows from (4), because the projections do not
increase distances.

(6) If $A$ is bounded, $\overline{A}$ is compact ({prf:ref}`thm-heine-borel`(1)), so $A$ is totally bounded by (2) and (3). The converse is in (3).
:::

:::{prf:theorem} Criteria for total boundedness
:label: thm-totally-bounded-criteria

Let $X$ be a pseudometric space. For a set $A\subseteq X$ the following are equivalent:

- (a) $A$ is totally bounded;
- (b) for every $\varepsilon>0$ the set $A$ is a union of finitely many sets of diameter less than $\varepsilon$;
- (c) every sequence in $A$ has a subsequence that is a Cauchy sequence;
- (d) for every $\varepsilon>0$, every set $B\subseteq A$ with $d(b,b')\ge\varepsilon$ for all distinct $b,b'\in B$ is finite.

:::

:::{prf:proof}
(a)$\Rightarrow$(b) If $A$ is covered by the balls $B(x,\frac\varepsilon3)$ with $x$ in a finite set $F$, it is the union of the sets $A\cap B(x,\frac\varepsilon3)$ with $x\in F$, whose diameters are at most $\frac{2\varepsilon}3$
({prf:ref}`prop-bounded-sets`(1)).

(b)$\Rightarrow$(c) Let $(x_n)$ be a sequence in $A$. By recursion we choose infinite sets $\mathbb{N}\supseteq N_0\supseteq N_1\supseteq\cdots$ such that $\{x_n:n\in N_k\}$ has diameter less than $2^{-k}$. This is possible, because $A$ is a union of finitely many sets of diameter
less than $2^{-k}$, and one of them contains $x_n$ for infinitely many $n$ in the infinite set chosen before. Let $\varphi\colon\mathbb{N}\to\mathbb{N}$ be a strictly increasing map with $\varphi(k)\in N_k$ for all $k$. For $j\ge k$ we have
$d(x_{\varphi(j)},x_{\varphi(k)})<2^{-k}$, so $(x_{\varphi(k)})$ is a Cauchy sequence.

(c)$\Rightarrow$(d) If $B$ is infinite, there is a sequence of pairwise distinct points of $B$. No subsequence of it is a Cauchy sequence.

(d)$\Rightarrow$(a) If $A$ is not totally bounded, there is $\varepsilon>0$ such that $A$ is not covered by finitely many balls of radius $\varepsilon$. So we can choose recursively points $a_n\in A\setminus\bigcup_{m<n}B(a_m,\varepsilon)$ for $n\in\mathbb{N}$. The set of these points
is infinite, and it contradicts (d).
:::

:::{prf:theorem} Compactness in pseudometric spaces
:label: thm-compact-metric-spaces

Let $X$ be a pseudometric space. For a set $A\subseteq X$ the following are equivalent:

- (a) $A$ is compact;
- (b) $A$ is countably compact;
- (c) $A$ is sequentially compact;
- (d) $A$ is complete and totally bounded.

In particular every compact pseudometric space is complete, totally bounded, and second countable.
:::

:::{prf:proof}
(a)$\Rightarrow$(b) is clear, and (b)$\Leftrightarrow$(c) is {prf:ref}`thm-sequentially-countably-compact`(2), because $X$ is first countable ({prf:ref}`prop-metric-balls`(2)).

(c)$\Rightarrow$(d) Every sequence in $A$ has a subsequence that converges to a point of $A$, and convergent sequences are Cauchy sequences ({prf:ref}`prop-cauchy-sequences`(1)). So $A$ is totally bounded by {prf:ref}`thm-totally-bounded-criteria`.
A Cauchy sequence in $A$ converges to the limit of a convergent subsequence ({prf:ref}`prop-cauchy-sequences`(2)), so $A$ is complete.

(d)$\Rightarrow$(a) Every sequence in $A$ has a Cauchy subsequence ({prf:ref}`thm-totally-bounded-criteria`), and this subsequence converges to a point of $A$. So $A$ is sequentially compact, hence countably compact. The set $A$ is separable
({prf:ref}`prop-totally-bounded-sets`(3)), so the subspace $A$ is a Lindelöf space ({prf:ref}`thm-separable-metric-spaces`) and $A$ is a Lindelöf set ({prf:ref}`prop-lindelof-sets`(4)). Countably compact Lindelöf sets are compact ({prf:ref}`thm-compact-countably-compact`(1)).

A compact pseudometric space is separable by (d) and {prf:ref}`prop-totally-bounded-sets`(3), so it is second countable ({prf:ref}`thm-separable-metric-spaces`).
:::

:::{prf:corollary} Compact sets in complete spaces
:label: cor-compact-closure-complete

Let $X$ be a complete pseudometric space and $A\subseteq X$. Then $\overline{A}$ is compact if and only if $A$ is totally bounded. If $X$ is a metric space, $A$ is compact if and only if it is closed and totally bounded.
:::

:::{prf:proof}
The closed set $\overline{A}$ is complete ({prf:ref}`prop-complete-subspaces`(1)), and it is totally bounded if and only if $A$ is ({prf:ref}`prop-totally-bounded-sets`(2)). So the first claim follows from {prf:ref}`thm-compact-metric-spaces`. If $X$ is a
metric space and $A$ is compact, then $A$ is complete, hence closed ({prf:ref}`prop-complete-subspaces`(2)).
:::

:::{prf:theorem} Lebesgue numbers
:label: thm-lebesgue-number

Let $X$ be a pseudometric space, $K\subseteq X$ a compact set, and $(U_i)_{i\in I}$ a family of open subsets of $X$ with $K\subseteq\bigcup_{i\in I}U_i$. There is $\varepsilon>0$ such that for every $x\in K$ there is $i\in I$ with $B(x,\varepsilon)\subseteq U_i$. In particular every set
$A\subseteq X$ that meets $K$ and has a diameter less than $\varepsilon$ is contained in some $U_i$.
:::

:::{prf:proof}
For every $x\in K$ choose $i(x)\in I$ and $\varepsilon_x>0$ with $B(x,2\varepsilon_x)\subseteq U_{i(x)}$. There is a finite set $F\subseteq K$ with $K\subseteq\bigcup_{x\in F}B(x,\varepsilon_x)$. Let $\varepsilon$ be the least of the numbers $\varepsilon_x$ with $x\in F$, and $\varepsilon=1$ if
$F=\emptyset$. If $y\in K$, there is $x\in F$ with $d(x,y)<\varepsilon_x$, and $B(y,\varepsilon)\subseteq B(x,2\varepsilon_x)\subseteq U_{i(x)}$ ({prf:ref}`prop-metric-balls`(1)). If $\operatorname{diam}(A)<\varepsilon$ and $y\in A\cap K$, then
$A\subseteq B(y,\varepsilon)$.
:::

:::{prf:example}
:label: ex-compact-metric-spaces

1. The interval $(0,1)$ with the metric $|x-y|$ is bounded in the proper space $\mathbb{R}$, so it is totally bounded. It is not complete, and it is not compact.
1. An infinite set with the discrete metric is complete and bounded, but it is not totally bounded, because it is not covered by finitely many balls of radius $1$.
1. The space $\mathbb{R}$ with the metric $\min(1,|x-y|)$ is complete and bounded, but it is not totally bounded, because it contains the infinite set $\mathbb{Z}$, whose points have pairwise distance $1$.

:::

% history

Compact sets were introduced by Fréchet in 1906, as those in which every infinite subset has a
limit point {cite:p}`Frechet1906`. In a second paper, of 1910, Fréchet examined them in metric
spaces {cite:p}`Frechet1910Abstraits`, and according to Engelking proved there the results which
show that a metrizable space is compact if and only if it is complete and totally bounded for
some metric, without having a name for the second property (notes to Section 4.3 of
{cite}`Engelking1989`).

Totally bounded sets were defined by Hausdorff in 1914, together with the criterion (d) of
{prf:ref}`thm-totally-bounded-criteria` (Theorem I, p. 311 of {cite}`Hausdorff1914`). Hausdorff
showed that compact sets are totally bounded, and that in a complete space the two properties
agree (pp. 312 and 316 of {cite}`Hausdorff1914`). This is the first claim of
{prf:ref}`cor-compact-closure-complete`, because compactness is understood there by limit points
in the whole space. The equivalences of {prf:ref}`thm-compact-metric-spaces` have the same date:
Engelking credits Gross, in a paper of 1914, with that of compactness and countable compactness
for metric spaces, and Hausdorff with that of countable and sequential compactness (notes to
Section 4.1 of {cite}`Engelking1989`). In 1936 Weil extended the notions of complete and totally
bounded spaces to uniform spaces (p. 1004 of {cite}`Weil1936`; notes to Section 8.3 of
{cite}`Engelking1989`).

{prf:ref}`thm-lebesgue-number` goes back to a paper of Lebesgue of 1921 on the invariance of
dimension {cite:p}`Lebesgue1921`. It is stated there in a dual form, for closed sets (notes to
Section 4.3 of {cite}`Engelking1989`).

The text follows Engelking (Section 4.3 of {cite}`Engelking1989`), whose statements for metric
spaces are extended to pseudometric spaces.

% formalisation-note

The statements are formalised in Mathlib, in the folders `Topology/UniformSpace` and `Topology/MetricSpace` and in the file `Topology/Sequences.lean`. The authors are Jeremy Avigad, Robert Y. Lewis, Johannes Hölzl, Mario Carneiro,
Sébastien Gouëzel, Jan-David Salchow, Patrick Massot, and Yury Kudryashov. Mathlib treats total boundedness and most of the results for uniform spaces.
