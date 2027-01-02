(sec-gauges-over-valued-fields)=
# Gauges over fields with an absolute value

The gauge of a subset $S$ of a real vector space measures how far $S$ has to be enlarged to contain a given vector. Over a field with an absolute value there are no positive scalars in general. But one can still multiply $S$ by the elements $c$ of the field and take the infimum of the absolute values $|c|$ for which $cS$ contains the vector. For example, if $S$ is the ring $\mathbb{Z}_p$ of the $p$-adic integers in the field $\mathbb{Q}_p$, then the gauge of $x$ is the absolute value of $x$.

Gauges describe a vector space topology by its neighbourhoods of $0$, without convexity and for all such fields at once. They take the place of the norm if one wants to compare the sizes of vectors in spaces that have no norm. If $S$ is a ball of a seminorm and the absolute value is not trivial, then the gauge agrees with the seminorm up to a constant that depends only on the field and the radius of the ball.

This page contains the following statements.

* {prf:ref}`def-gauge-over-a-valued-field` and {prf:ref}`prop-gauges-and-minkowski-functionals`: gauges, and the comparison with Minkowski functionals over the real and the complex numbers.
* {prf:ref}`prop-rules-for-gauges`: inclusions, unions, linear maps, scalar multiples, and zeros.
* {prf:ref}`prop-gauges-of-products-and-sums` and {prf:ref}`cor-gauges-and-sums-of-vectors`: products and sums of balanced sets, and the gauge of a sum of two vectors.
* {prf:ref}`prop-gauges-of-balls` and {prf:ref}`ex-gauges-over-valued-fields`: gauges of the balls of a seminorm.

Throughout, $K$ is a field with an absolute value $|\cdot|$ ({prf:ref}`def-absolute-value`), and $V$ and $W$ are vector spaces over $K$. The absolute value is *nontrivial* if there is $c\in K$ with $c\ne0$ and $|c|\ne1$. For $S,T\subseteq V$ and $c\in K$ let $cS=\{cx:x\in S\}$ and $S+T=\{x+y:x\in S,\ y\in T\}$. As over the real numbers, a set $S\subseteq V$ is *balanced* if $aS\subseteq S$ for all $a\in K$ with $|a|\le1$. A *seminorm* on $V$ is a function $p\colon V\to[0,\infty)$ with $p(x+y)\le p(x)+p(y)$ and $p(ax)=|a|p(x)$ for all $x,y\in V$ and $a\in K$. The set $[0,\infty]$ has its usual order, with $0\cdot\infty=0$ and $\inf\emptyset=\infty$.

:::{prf:definition} Gauge
:label: def-gauge-over-a-valued-field

The *gauge* of a set $S\subseteq V$ is the function $g_S\colon V\to[0,\infty]$ with

$$
g_S(x)=\inf\{|c|:c\in K,\ x\in cS\}.
$$
:::

So $g_S(x)=\infty$ means that no multiple of $S$ contains $x$. For $r\in[0,\infty]$ we have $g_S(x)<r$ if and only if there is $c\in K$ with $|c|<r$ and $x\in cS$.

:::{prf:proposition} Gauges and Minkowski functionals
:label: prop-gauges-and-minkowski-functionals

Let $K$ be $\mathbb{R}$ or $\mathbb{C}$ with the usual absolute value, and let $S\subseteq V$ be balanced and absorbent. Then $g_S$ is the Minkowski functional of $S$.
:::

:::{prf:proof}
Let $c\in K$ with $c\ne0$. Since $|c/|c||=1$ and $S$ is balanced, $cS=|c|S$. So $\{|c|:c\ne0,\ x\in cS\}=\{t>0:x\in tS\}$. If $x\in0S$, then $x=0$, and both functions have the value $0$ at $0$, because $0\in S$.
:::

The set $S$ must be balanced here. For $S=(-1,2)$ in $K=\mathbb{R}$ the Minkowski functional has the value $\frac32$ at $x=-\frac32$. But $x\in cS$ for all $c<-\frac34$, and so $g_S(x)=\frac34$.

:::{prf:proposition} Rules for gauges
:label: prop-rules-for-gauges

Let $S,T\subseteq V$ and $x\in V$.

1. If $S\subseteq T$, then $g_T(x)\le g_S(x)$. Moreover $g_{S\cup T}(x)=\min(g_S(x),g_T(x))$ and $g_{S\cap T}(x)\ge\max(g_S(x),g_T(x))$.
1. If $u\colon V\to W$ is linear, $T'\subseteq W$, and $u(S)\subseteq T'$, then $g_{T'}(u(x))\le g_S(x)$.
1. If $S\ne\emptyset$, then $g_S(0)=0$. For $a\in K$ with $a\ne0$ we have

   $$
   g_{aS}(x)=|a|^{-1}g_S(x)\qquad\text{and}\qquad g_S(ax)=|a|\,g_S(x).
   $$

1. Let $S$ be balanced and $c\in K$. If $g_S(x)<|c|$, then $x\in cS$. In particular

   $$
   \{y\in V:g_S(y)<1\}\subseteq S\subseteq\{y\in V:g_S(y)\le1\}.
   $$

   The second inclusion holds for every set $S$.
1. We have $g_S(x)=0$ if and only if for every $\varepsilon>0$ there is $c\in K$ with $|c|<\varepsilon$ and $x\in cS$. If the absolute value is nontrivial, then $g_V=0$.
:::

:::{prf:proof}
(1) We have $cS\subseteq cT$ if $S\subseteq T$, and $c(S\cup T)=cS\cup cT$.

(2) If $x\in cS$, then $u(x)\in cu(S)\subseteq cT'$.

(3) We have $0\in0S$ if $S\ne\emptyset$. Let $a\ne0$. Then $x\in c(aS)$ if and only if $x\in(ca)S$, and $|c|=|a|^{-1}|ca|$. Also $ax\in cS$ if and only if $x\in(a^{-1}c)S$, and $|c|=|a||a^{-1}c|$.

(4) Let $b\in K$ with $x\in bS$ and $|b|<|c|$. Then $c\ne0$ and $bS=c(bc^{-1})S\subseteq cS$, because $|bc^{-1}|\le1$. The first inclusion is the case $c=1$, and the second one holds because $S=1S$.

(5) The first assertion is the definition of the infimum. If the absolute value is nontrivial, there is $c\in K$ with $0<|c|<1$, and $x\in c^nV$ for all $n$.
:::

:::{prf:proposition} Gauges of products and sums
:label: prop-gauges-of-products-and-sums

1. Let $I$ be a finite nonempty set, let $V_i$ be a vector space over $K$ for $i\in I$, and let $S_i\subseteq V_i$ be balanced. For $S=\prod_{i\in I}S_i$ and $x=(x_i)_{i\in I}$ in $\prod_{i\in I}V_i$ we have

   $$
   g_S(x)=\max_{i\in I}g_{S_i}(x_i).
   $$

1. If $S,T\subseteq V$ are balanced, then $g_{S+T}(x+y)\le\max(g_S(x),g_T(y))$ for all $x,y\in V$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-gauges`(2) for the projections, $g_S(x)\ge g_{S_i}(x_i)$ for all $i$. Let $r$ be larger than the maximum. For every $i$ there is $c_i\in K$ with $|c_i|<r$ and $x_i\in c_iS_i$. Let $c$ be one of the $c_i$ with the largest absolute value. Then $c_iS_i\subseteq cS_i$ for all $i$. This is clear if $c=0$, because then all $c_i$ are $0$. If $c\ne0$, it holds because $S_i$ is balanced and $|c_ic^{-1}|\le1$. So $x\in cS$ and $g_S(x)<r$.

(2) This follows from (1) and {prf:ref}`prop-rules-for-gauges`(2) for the linear map $V\times V\to V$, $(x,y)\mapsto x+y$, which maps $S\times T$ to $S+T$.
:::

:::{prf:corollary} Gauges and sums of vectors
:label: cor-gauges-and-sums-of-vectors

Let $S\subseteq V$ be balanced, and let $a\in K$ with $a\ne0$ and $S+S\subseteq aS$. Then

$$
g_S(x+y)\le|a|\max(g_S(x),g_S(y))\qquad\text{for all }x,y\in V.
$$

If $S$ is an additive subgroup of $V$, then $g_S(x+y)\le\max(g_S(x),g_S(y))$.
:::

:::{prf:proof}
We have $|a|^{-1}g_S(x+y)=g_{aS}(x+y)\le g_{S+S}(x+y)\le\max(g_S(x),g_S(y))$ by {prf:ref}`prop-rules-for-gauges`(3) and (1) and {prf:ref}`prop-gauges-of-products-and-sums`(2). If $S$ is a subgroup, we take $a=1$.
:::

For a nonempty set $S$ as in the last statement with $g_S(x)<\infty$ for all $x$, the gauge is a seminorm. A nonzero balanced subgroup that is not a subspace exists only if the absolute value is non-Archimedean. Over $\mathbb{R}$ a convex balanced set satisfies $S+S=2S$.

:::{prf:proposition} Gauges of balls
:label: prop-gauges-of-balls

Let $p$ be a seminorm on $V$, let $r>0$, and let $B=\{x\in V:p(x)<r\}$ and $\bar B=\{x\in V:p(x)\le r\}$.

1. We have $\frac1rp(x)\le g_{\bar B}(x)\le g_B(x)$ for all $x\in V$.
1. If $c\in K$ and $|c|>1$, then $g_B(x)\le\frac{|c|}r\,p(x)$ for all $x\in V$.
1. If the numbers $|c|$ with $c\in K$ are dense in $[0,\infty)$, for example if $K$ is $\mathbb{R}$ or $\mathbb{C}$, then $g_B=g_{\bar B}=\frac1rp$.
:::

:::{prf:proof}
(1) If $x=cy$ with $p(y)\le r$, then $p(x)=|c|p(y)\le|c|r$. So $p(x)\le r\,g_{\bar B}(x)$. The second inequality is {prf:ref}`prop-rules-for-gauges`(1).

(2) and (3) If $b\in K$ and $|b|>\frac1rp(x)$, then $p(b^{-1}x)<r$, and so $x\in bB$ and $g_B(x)\le|b|$. This gives (3). In (2) let first $p(x)=0$. Then $g_B(x)\le|c|^{-n}$ for all $n$, and $g_B(x)=0$. If $p(x)>0$, there is an integer $n$ with $|c|^{n-1}\le\frac1rp(x)<|c|^n$. So $g_B(x)\le|c|^n\le\frac{|c|}rp(x)$.
:::

:::{prf:example} Discrete and trivial absolute values
:label: ex-gauges-over-valued-fields

1. Let $K=V=\mathbb{Q}_p$ with the absolute value for which $|p|=\frac1p$, and let the seminorm be this absolute value. For $r=1$ we have $\bar B=\mathbb{Z}_p$ and $B=p\mathbb{Z}_p$. So $x\in c\bar B$ if and only if $|x|\le|c|$, and $x\in cB$ if and only if $|x|\le\frac1p|c|$. Hence $g_{\bar B}(x)=|x|$ and $g_B(x)=p|x|$. This shows that the constant in {prf:ref}`prop-gauges-of-balls`(2) cannot be improved, since $|p^{-1}|=p$ is the smallest value $|c|>1$.
1. If the absolute value of $K$ is trivial, then the gauge of a nonempty set $S$ has only the values $0$, $1$, and $\infty$. We have $g_S(0)=0$, and for $x\ne0$ we have $g_S(x)=1$ if $x\in cS$ for some $c\in K$, and $g_S(x)=\infty$ otherwise. In particular $g_V$ is not $0$ if $V\ne\{0\}$.
:::

% history

Schneider's textbook of 2002 on functional analysis over non-Archimedean fields defines the gauge of a lattice, that is, of a submodule over the ring of the elements of absolute value at most $1$ for which every vector has a nonzero multiple in the submodule. It shows that these gauges are seminorms, and that every seminorm agrees up to a constant with the gauge of its closed unit ball (§2, p. 8 of {cite}`Schneider2002`). Gauges of arbitrary sets over a normed division ring, with values in $[0,\infty]$, are defined in the library Mathlib. They serve there to compare the growth of functions with values in topological vector spaces that have no norm.

% formalisation-note

The gauges of this page are formalised in Mathlib, in `Mathlib/Analysis/Convex/EGauge.lean` (by Yury Kudryashov). There $K$ is a division ring with a multiplicative norm, or only a set with a norm that acts on $V$.
