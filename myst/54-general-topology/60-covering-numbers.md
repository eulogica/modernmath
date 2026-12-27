(sec-covering-numbers)=
# Covering numbers

An $\varepsilon$-net for a set $A$ in a pseudometric space is a set such that every point of $A$ has distance at most $\varepsilon$ from one of its points, and a set is $\varepsilon$-separated if its points have pairwise distances greater than
$\varepsilon$ ({prf:ref}`def-net-separated`). A maximal $\varepsilon$-separated subset of $A$ is an $\varepsilon$-net for $A$ ({prf:ref}`prop-maximal-separated-sets`). The covering number of $A$ is the least number of points of an
$\varepsilon$-net, and the packing number is the largest number of points of an $\varepsilon$-separated subset ({prf:ref}`def-covering-number`). These numbers are finite for all $\varepsilon>0$ if and only if $A$ is totally bounded
({prf:ref}`thm-covering-totally-bounded`), and they agree up to a factor $2$ in $\varepsilon$ ({prf:ref}`thm-covering-packing`). Their growth for $\varepsilon\to0$ measures the size of $A$ ({prf:ref}`def-covering-exponent`).

The covering and packing numbers take values in $\mathbb{N}\cup\{\infty\}$, and we write $|C|$ for the number of elements of a finite set $C$ and put $|C|=\infty$ if $C$ is infinite.

:::{prf:definition} Net, separated set
:label: def-net-separated

Let $X$ be a pseudometric space, $A,C,S\subseteq X$, and $\varepsilon\ge0$.

1. The set $C$ is an *$\varepsilon$-net* for $A$ if for every $a\in A$ there is $c\in C$ with $d(a,c)\le\varepsilon$, that is, if $A\subseteq\bigcup_{c\in C}B[c,\varepsilon]$.
1. The set $S$ is *$\varepsilon$-separated* if $d(s,t)>\varepsilon$ for all distinct $s,t\in S$.

:::

:::{prf:proposition} Nets and separated sets
:label: prop-nets

Let $X$ and $Y$ be pseudometric spaces, $A,C,S\subseteq X$, $\varepsilon\ge0$, and $f\colon X\to Y$ a map.

1. The set $A$ is an $\varepsilon$-net for $A$. If $C$ is an $\varepsilon$-net for $A$, $A'\subseteq A$, $C\subseteq C'$, and $\varepsilon\le\varepsilon'$, then $C'$ is an $\varepsilon'$-net for $A'$. Subsets of $\varepsilon$-separated sets are
   $\varepsilon$-separated. If $\operatorname{diam}(A)\le\varepsilon$ and $a\in A$, then $\{a\}$ is an $\varepsilon$-net for $A$.
1. If $f$ is $K$-Lipschitz and $C$ is an $\varepsilon$-net for $A$, then $f(C)$ is a $K\varepsilon$-net for $f(A)$. If $f$ is $K$-antilipschitz, $K>0$, and $S$ is $\varepsilon$-separated, then $f(S)$ is $\frac\varepsilon K$-separated.
1. If $f$ is isometric, then $C$ is an $\varepsilon$-net for $A$ if and only if $f(C)$ is an $\varepsilon$-net for $f(A)$.
1. If $A$ is totally bounded and $\varepsilon>0$, there is a finite set $F\subseteq A$ that is an $\varepsilon$-net for $A$.
1. Let $X$ be a proper space. If there is a compact $\varepsilon$-net for $A$, then $\overline{A}$ is compact. So, if $\varepsilon>0$, then $\overline{A}$ is compact if and only if there is a finite $\varepsilon$-net for $A$.
1. Let $X$ be a proper space and $C$ a closed set. Then $C$ is an $\varepsilon$-net for $A$ if and only if $A\subseteq B[C,\varepsilon]$, and if and only if it is an $\varepsilon$-net for $\overline{A}$.

:::

:::{prf:proof}
(1), the first claim of (2), and (3) follow from the definitions. If $f$ is $K$-antilipschitz and $f(s)\ne f(t)$ with $s,t\in S$, then $s\ne t$ and $\varepsilon<d(s,t)\le K\,d(f(s),f(t))$.

(4) This is {prf:ref}`prop-totally-bounded-sets`(1), because $B(x,\varepsilon)\subseteq B[x,\varepsilon]$.

(5) Let $C$ be a compact $\varepsilon$-net for $A$. Then $C$ is bounded ({prf:ref}`prop-bounded-sets`), so $A\subseteq B[C,\varepsilon]$ is bounded ({prf:ref}`prop-thickenings`), and $\overline{A}$ is compact
({prf:ref}`thm-heine-borel`). Finite sets are compact. Conversely, if $\overline{A}$ is compact and $\varepsilon>0$, then $\overline{A}$ and its subset $A$ are totally bounded ({prf:ref}`prop-totally-bounded-sets`), and (4) applies.

(6) If $C$ is empty, then $C$ is an $\varepsilon$-net only for the empty set, and the claim is clear. Otherwise for every $x\in X$ there is $c\in C$ with $d(x,c)=d(x,C)$ ({prf:ref}`prop-minimum-proper-space`). So $C$ is an $\varepsilon$-net for
$A$ if and only if $A\subseteq B[C,\varepsilon]$. This set is closed ({prf:ref}`prop-thickenings`), so it contains $A$ if and only if it contains $\overline{A}$.
:::

:::{prf:proposition} Maximal separated sets
:label: prop-maximal-separated-sets

Let $X$ be a pseudometric space, $A\subseteq X$, and $\varepsilon\ge0$. Every maximal $\varepsilon$-separated subset of $A$ is an $\varepsilon$-net for $A$.
:::

:::{prf:proof}
Let $S$ be a maximal $\varepsilon$-separated subset of $A$ and $a\in A$. If $a\in S$, then $d(a,a)=0\le\varepsilon$. If $a\notin S$, then $S\cup\{a\}$ is not $\varepsilon$-separated, and there is $s\in S$ with $d(a,s)\le\varepsilon$.
:::

The union of a chain of $\varepsilon$-separated subsets of $A$ is $\varepsilon$-separated, because two of its points lie in one member of the chain. So by Zorn's lemma every $\varepsilon$-separated subset of $A$ is contained in a maximal one, and every set $A$ contains
an $\varepsilon$-separated $\varepsilon$-net for $A$.

:::{prf:definition} Covering number, packing number
:label: def-covering-number

Let $X$ be a pseudometric space, $A\subseteq X$, and $\varepsilon\ge0$.

1. The *covering number* $N_\varepsilon(A)$ is the minimum of $|C|$ over all $\varepsilon$-nets $C\subseteq A$ for $A$.
1. The *external covering number* $N^{\mathrm{ext}}_\varepsilon(A)$ is the minimum of $|C|$ over all $\varepsilon$-nets $C\subseteq X$ for $A$.
1. The *packing number* $M_\varepsilon(A)$ is the supremum of $|S|$ over all $\varepsilon$-separated sets $S\subseteq A$.

The number $\log_2N^{\mathrm{ext}}_\varepsilon(A)$ is called the *$\varepsilon$-entropy* of $A$ relative to $X$, and $\log_2M_\varepsilon(A)$ the *$\varepsilon$-capacity* of $A$.
:::

:::{prf:theorem} Covering and packing numbers
:label: thm-covering-packing

Let $X$ be a pseudometric space, $A\subseteq X$, and $\varepsilon\ge0$. Then

$$
M_{2\varepsilon}(A)\le N^{\mathrm{ext}}_\varepsilon(A)\le N_\varepsilon(A)\le M_\varepsilon(A).
$$

In particular $N_{2\varepsilon}(A)\le N^{\mathrm{ext}}_\varepsilon(A)$.
:::

:::{prf:proof}
Let $S\subseteq A$ be $2\varepsilon$-separated and $C\subseteq X$ an $\varepsilon$-net for $A$. For every $s\in S$ choose $c(s)\in C$ with $d(s,c(s))\le\varepsilon$. If $c(s)=c(t)$, then $d(s,t)\le2\varepsilon$, so $s=t$. Thus $s\mapsto c(s)$ is injective, and
$|S|\le|C|$. This proves the first inequality. The second one is clear. For the third one we can assume that $M_\varepsilon(A)$ is finite. Let $S\subseteq A$ be an $\varepsilon$-separated set with $M_\varepsilon(A)$ elements. It is maximal, so it is an
$\varepsilon$-net for $A$ ({prf:ref}`prop-maximal-separated-sets`), and $N_\varepsilon(A)\le|S|$. The last claim is $N_{2\varepsilon}(A)\le M_{2\varepsilon}(A)\le N^{\mathrm{ext}}_\varepsilon(A)$.
:::

:::{prf:proposition} Properties of covering numbers
:label: prop-covering-numbers

Let $X$ be a pseudometric space, $A,B\subseteq X$, and $\varepsilon,\delta\ge0$.

1. Each of the numbers $N_\varepsilon(A)$, $N^{\mathrm{ext}}_\varepsilon(A)$, and $M_\varepsilon(A)$ is at most $|A|$, and it is $0$ if and only if $A$ is empty. If $A$ is nonempty and $\operatorname{diam}(A)\le\varepsilon$, then
   $N_\varepsilon(A)=N^{\mathrm{ext}}_\varepsilon(A)=1$. If $X$ is a metric space, then $N_0(A)=N^{\mathrm{ext}}_0(A)=M_0(A)=|A|$.
1. If $\varepsilon\le\delta$, then $N_\delta(A)\le N_\varepsilon(A)$ and $N^{\mathrm{ext}}_\delta(A)\le N^{\mathrm{ext}}_\varepsilon(A)$.
1. If $A\subseteq B$, then $N^{\mathrm{ext}}_\varepsilon(A)\le N^{\mathrm{ext}}_\varepsilon(B)$ and $N_\varepsilon(A)\le N_{\varepsilon/2}(B)$.
1. If $X$ is a metric space and $f\colon X\to Y$ is an isometric map to a pseudometric space, then $N_\varepsilon(f(A))=N_\varepsilon(A)$.

:::

:::{prf:proof}
(1) The empty set is an $\varepsilon$-net only for the empty set, and a set with one point is $\varepsilon$-separated. The set $A$ is an $\varepsilon$-net for $A$, and the $\varepsilon$-separated subsets of $A$ have at most $|A|$ elements. If
$\operatorname{diam}(A)\le\varepsilon$ and $a\in A$, then $\{a\}$ is an $\varepsilon$-net. If $X$ is a metric space, a $0$-net for $A$ contains $A$, and $A$ is $0$-separated.

(2) An $\varepsilon$-net for $A$ is a $\delta$-net for $A$.

(3) The first inequality is clear, and by {prf:ref}`thm-covering-packing` we have $N_\varepsilon(A)\le N^{\mathrm{ext}}_{\varepsilon/2}(A)\le N^{\mathrm{ext}}_{\varepsilon/2}(B)\le N_{\varepsilon/2}(B)$.

(4) The map $f$ is injective, so $C\mapsto f(C)$ is a bijection from the subsets of $A$ to the subsets of $f(A)$ that preserves the number of elements. By {prf:ref}`prop-nets` a set $C\subseteq A$ is an $\varepsilon$-net for $A$ if and only if $f(C)$ is an
$\varepsilon$-net for $f(A)$.
:::

:::{prf:theorem} Covering numbers and total boundedness
:label: thm-covering-totally-bounded

Let $X$ be a pseudometric space and $A\subseteq X$. The set $A$ is totally bounded if and only if $N_\varepsilon(A)<\infty$ for every $\varepsilon>0$, and if and only if $M_\varepsilon(A)<\infty$ for every $\varepsilon>0$.
:::

:::{prf:proof}
If $A$ is totally bounded, then $N_\varepsilon(A)<\infty$ for every $\varepsilon>0$ ({prf:ref}`prop-nets`). If this holds, then $M_\varepsilon(A)\le N_{\varepsilon/2}(A)<\infty$ for every $\varepsilon>0$ ({prf:ref}`thm-covering-packing`). If this holds and
$B\subseteq A$ is a set with $d(b,b')\ge\varepsilon$ for all distinct $b,b'\in B$, then $B$ is $\frac\varepsilon2$-separated, so it is finite, and $A$ is totally bounded by {prf:ref}`thm-totally-bounded-criteria`.
:::

:::{prf:definition} Covering exponent
:label: def-covering-exponent

Let $X$ be a pseudometric space, $A\subseteq X$ a bounded set, and $s,c\ge0$ real numbers. The set $A$ has *covering exponent $s$ with constant $c$* if $N_\varepsilon(A)\le c\,\varepsilon^{-s}$ for all $\varepsilon\in(0,\operatorname{diam}(A)]$.
:::

For a set $A$ of positive diameter with this property we have
$\limsup_{\varepsilon\to0}\log N_\varepsilon(A)/\log\frac1\varepsilon\le s$. The upper limit on
the left is called the *upper metric dimension* of $A$.

:::{prf:proposition} Covering exponents
:label: prop-covering-exponents

Let $X$ be a pseudometric space, and let $A\subseteq X$ be a bounded set that has covering exponent $s$ with constant $c$. Then $N_\varepsilon(A)<\infty$ for every $\varepsilon>0$, and every set $B\subseteq A$ has covering exponent $s$ with constant $2^sc$.
:::

:::{prf:proof}
For $0<\varepsilon\le\operatorname{diam}(A)$ the first claim holds by definition. For $\varepsilon>\operatorname{diam}(A)$ we have $N_\varepsilon(A)\le1$ ({prf:ref}`prop-covering-numbers`). For the second claim let $0<\varepsilon\le\operatorname{diam}(B)$. Then
$\frac\varepsilon2\le\operatorname{diam}(A)$, and by {prf:ref}`prop-covering-numbers`(3) we have $N_\varepsilon(B)\le N_{\varepsilon/2}(A)\le c\bigl(\frac\varepsilon2\bigr)^{-s}=2^sc\,\varepsilon^{-s}$.
:::

So, by {prf:ref}`thm-covering-totally-bounded`, sets with a covering exponent are totally bounded.

:::{prf:example}
:label: ex-covering-numbers

1. Let $J\subseteq\mathbb{R}$ be a compact interval of length $\ell>0$ and $\varepsilon>0$. Then $M_{2\varepsilon}(J)=N^{\mathrm{ext}}_\varepsilon(J)=N_\varepsilon(J)=\lceil\frac{\ell}{2\varepsilon}\rceil$. So $J$ has covering
   exponent $1$ with constant $\frac{3\ell}2$.
1. Let $A=\{e_n:n\in\mathbb{N}\}$ be the set of the unit vectors in the Hilbert space $\ell^2$. The points of $A$ have distance $1$ from $0$ and pairwise distance $\sqrt2$. So $N^{\mathrm{ext}}_1(A)=1$, but $N_1(A)=\infty$. Moreover
   $N_1(A\cup\{0\})=1$, so $A\subseteq B$ does not imply $N_\varepsilon(A)\le N_\varepsilon(B)$.

:::

:::{prf:proof}
(1) Let $J=[0,\ell]$ and $n=\lceil\frac{\ell}{2\varepsilon}\rceil$, so that $2\varepsilon(n-1)<\ell\le2\varepsilon n$. The $n$ midpoints of the intervals $[\frac{(i-1)\ell}n,\frac{i\ell}n]$ with $1\le i\le n$ form an $\varepsilon$-net, because the intervals have length
$\frac\ell n\le2\varepsilon$. So $N_\varepsilon(J)\le n$. If $n=1$, one point is a $2\varepsilon$-separated set. If $n\ge2$, the points $\frac{i\ell}{n-1}$ with $0\le i\le n-1$ have pairwise distances at least $\frac{\ell}{n-1}>2\varepsilon$. So $M_{2\varepsilon}(J)\ge n$, and
the equalities follow from {prf:ref}`thm-covering-packing`. For $0<\varepsilon\le\ell$ we have $\lceil\frac{\ell}{2\varepsilon}\rceil\le\frac{\ell}{2\varepsilon}+1\le\frac{3\ell}{2\varepsilon}$.

(2) A $1$-net $C\subseteq A$ for $A$ contains every $e_n$, because the other points of $A$ have distance $\sqrt2$ from it.
:::

% history

Hausdorff described totally bounded sets in 1914 ({cite}`Hausdorff1914`; notes to Section 4.3 of
{cite}`Engelking1989`), and measured the size of sets by coverings with small sets in the paper
of 1919 on measures of fractional order {cite:p}`Hausdorff1919`. The idea of measuring a set in
a metric space by the growth of the number of elements of its most economical coverings was
developed by Pontrjagin and Schnirelmann in 1932, who obtained the topological dimension from it
({cite}`PontrjaginSchnirelmann1932`; p. 4 of {cite}`KolmogorovTikhomirov1959`).

In the 1950s Vitushkin estimated these numbers for sets of differentiable functions, in the
proof of a theorem on the representation of functions of several variables by functions of fewer
variables. Kolmogorov simplified the proof, and, also led by the ideas of information theory,
set out a programme for the study of the $\varepsilon$-entropy and the $\varepsilon$-capacity.
The survey of Kolmogorov and Tikhomirov, of 1959, presents this theory and its beginnings (pp.
3–4 of {cite}`KolmogorovTikhomirov1959`).

The text follows the first section of the survey, which treats totally bounded sets in metric
spaces and positive $\varepsilon$: {prf:ref}`thm-covering-totally-bounded` is contained in
Theorem I there, and {prf:ref}`thm-covering-packing` and {prf:ref}`prop-maximal-separated-sets`
in Theorem IV and its proof (§1, pp. 5–8 of {cite}`KolmogorovTikhomirov1959`). The upper metric
dimension is defined in its §3 (§3, p. 21 of {cite}`KolmogorovTikhomirov1959`). The covering
exponents and the values $\varepsilon=0$ and $\infty$ are treated as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in files of the folder `Topology/MetricSpace`. Nets and separated sets are treated in `Cover.lean`, by Yaël Dillies, and `MetricSeparated.lean`, by Yury Kudryashov and Yaël
Dillies. Covering and packing numbers are treated in `CoveringNumbers.lean`, by Rémy Degenne, Markus Himmel, Lorenzo Luccioli, Alessio Rondelli, and Etienne Marion, and covering exponents in `CoveringExponent.lean`, by Rémy
Degenne.
