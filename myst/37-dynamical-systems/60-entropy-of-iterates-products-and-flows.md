(sec-entropy-of-iterates-products-and-flows)=
# Topological entropy of iterates, products, and flows

The topological entropy of a map is a growth rate per unit of time, and so it follows simple rules when the map is iterated, inverted, or
combined with another map. If $k\geq1$ steps of a uniformly continuous map are taken as one step, then the entropy is multiplied by $k$. A
bijective map, for example a homeomorphism, has the same entropy as its inverse. If two maps act side by side on a product space, then their
entropies are added. For a flow of the real line on a nonempty compact space the first two rules extend to all real times: the entropy of
the time-$t$ map is $|t|$ times the entropy of the time-one map. On a space that is not compact these are rules for the entropy on the whole
space. For the supremum of the entropies on the compact subsets, which is often called the entropy of the map as well, the rule for the
inverse can fail.

For example, the maps $\varphi_t(x)=e^tx$ form a flow on the real line. For $t>0$ the map $\varphi_t$ moves two points of the interval
$[0,1]$ apart by the factor $e^{nt}$ in $n$ steps, and its entropy on this interval is $t$. For $t\leq0$ the maps do not increase distances,
and the entropy on the interval is $0$ ({prf:ref}`ex-entropy-of-a-linear-flow`). So on a set that is not mapped onto itself the entropy of a
bijective map and that of its inverse can be different. On every set $F$ with $T(F)=F$ a bijective map $T$ and its inverse have the same
entropy ({prf:ref}`thm-entropy-of-the-inverse`).

This page contains, as its main results, the power rule for iterates ({prf:ref}`thm-entropy-of-iterates`); the entropy of the inverse of a
bijective map ({prf:ref}`thm-entropy-of-the-inverse`); the sum formulas for products of two maps ({prf:ref}`thm-entropy-of-products`) and of
arbitrary families of maps ({prf:ref}`thm-entropy-of-infinite-products`); the bound for the entropy of a continuous map of a compact space
by the entropy of a factor and the entropies on the fibres ({prf:ref}`thm-entropy-and-fibres`); the dependence of the entropy of the time
maps of a flow on the time ({prf:ref}`thm-entropy-of-time-maps` and {prf:ref}`thm-entropy-of-flows`); and the computation of the entropy of
a flow in continuous time ({prf:ref}`thm-entropy-of-flows-in-continuous-time`).

It also contains the rules for the dynamical entourages and covers of iterates ({prf:ref}`prop-dynamical-entourages-of-iterates`), of the
inverse of a bijective map ({prf:ref}`prop-dynamical-entourages-of-the-inverse`), and of products
({prf:ref}`prop-covers-and-nets-of-products`); the entropy of integer powers ({prf:ref}`cor-entropy-of-integer-powers`); examples that show
that uniform continuity and invariance are needed in the rules for iterates and for products ({prf:ref}`ex-iterates-of-a-discontinuous-map`
and {prf:ref}`ex-products-of-sets-that-are-not-invariant`); the nets of a factor ({prf:ref}`prop-nets-of-factors`); the equality of the
entropies of a continuous map of a compact space and of a factor on a Hausdorff space, if the fibres are finite or if the map does not
increase distances in the fibres ({prf:ref}`cor-entropy-of-factors-with-small-fibres`); the uniform equicontinuity of the time maps of a
flow on a compact space for a compact set of times ({prf:ref}`lem-compact-sets-of-times`); the definition of the entropy of a flow
({prf:ref}`def-entropy-of-a-flow`) with an example ({prf:ref}`ex-entropy-of-a-linear-flow`); the dynamical entourages of a flow
({prf:ref}`def-flow-dynamical-entourage` and {prf:ref}`prop-flow-dynamical-entourages`); and the entropy $0$ of the time maps on compact
pieces of orbits ({prf:ref}`thm-entropy-of-orbit-segments`).

**Conventions.** The definition of the entropy, its first properties, and the notation are taken from [](#sec-topological-entropy), as on
[](#sec-computing-topological-entropy). In particular $U\circ V=\{(x,z):(x,y)\in U\text{ and }(y,z)\in V\text{ for some }y\}$ for relations
$U$ and $V$, the numbers $h(T,F)$ and $h^-(T,F)$ belong to $[-\infty,+\infty]$, and $h(T,X)$ is the topological entropy of $T\colon X\to X$.
In $[-\infty,+\infty]$ we put $-\infty+(+\infty)=-\infty$, $0\cdot(\pm\infty)=0$, and $c\cdot(\pm\infty)=\pm\infty$ for real numbers $c>0$;
the supremum of the empty set is $-\infty$; in $\mathbb{N}\cup\{\infty\}$ we put $0\cdot\infty=0$. Uniform spaces and compact spaces need
not be Hausdorff spaces, and maps need not be continuous unless this is said. Products of uniform spaces carry the product uniformity
({prf:ref}`def-initial-uniformity`). A flow is a flow in the sense of {prf:ref}`def-topological-flow`, and the time maps of a flow $\varphi$
are written $\varphi_t$.

(sec-entropy-of-iterates-and-inverses)=
## Iterates and inverses

The orbit of a point under $T^k$ consists of every $k$-th point of the orbit under $T$. Two orbits of $T$ are close to each other for $kn$
steps if and only if the orbits of $T^k$ are close for $n$ steps, where now the closeness includes the $k-1$ points that $T^k$ leaves out.

:::{prf:proposition} Dynamical entourages of iterates
:label: prop-dynamical-entourages-of-iterates

Let $X$ be a set, let $T\colon X\to X$ be a map, let $U$ be a relation on $X$, and let $k,m,n\in\mathbb{N}$.

1. If $(x,y)\in U^T_m$ and $(T^m(x),T^m(y))\in U^T_n$, then $(x,y)\in U^T_{m+n}$.
1. Let $W=U^T_k$. Then $W^{T^k}_n=U^T_{kn}$.
1. For every $F\subseteq X$ we have $\mathrm{cov}_n(T^k,F,U^T_k)=\mathrm{cov}_{kn}(T,F,U)$. A set is a $(U^T_k,n)$-dynamical net in $F$ for
   $T^k$ if and only if it is a $(U,kn)$-dynamical net in $F$ for $T$.
1. If $k\geq1$, then $h_{\mathrm{cov}}(T^k,F,U^T_k)=k\,h_{\mathrm{cov}}(T,F,U)$ and
   $h^-_{\mathrm{cov}}(T^k,F,U^T_k)=k\,h^-_{\mathrm{cov}}(T,F,U)$ for every $F\subseteq X$.
:::

:::{prf:proof}
(1) Let $0\leq j<m+n$. If $j<m$, then $(T^j(x),T^j(y))\in U$ by the first assumption. If $j\geq m$, then $T^j(x)=T^{j-m}(T^m(x))$ and
$j-m<n$, and the second assumption applies.

(2) A pair $(x,y)$ belongs to $W^{T^k}_n$ if and only if $(T^{kj+i}(x),T^{kj+i}(y))\in U$ for all $j$ and $i$ with $0\leq j<n$ and
$0\leq i<k$. The numbers $kj+i$ are the numbers from $0$ to $kn-1$.

(3) Dynamical covers and nets are defined by the dynamical entourages. So the claims follow from (2).

(4) The numbers $\mathrm{cov}_m(T,F,U)$ do not decrease with $m$ ({prf:ref}`prop-cover-numbers`(1)). So by (3) and by
{prf:ref}`lem-growth-rates-along-sequences`, applied to $m_n=kn$, we have

$$
h_{\mathrm{cov}}(T^k,F,U^T_k)=\limsup_{n\to\infty}\frac1n\log\mathrm{cov}_{kn}(T,F,U)=k\,h_{\mathrm{cov}}(T,F,U),
$$

and the same equation with lower limits.
:::

:::{prf:theorem} Power rule for the entropy
:label: thm-entropy-of-iterates

Let $X$ be a uniform space, let $T\colon X\to X$ be a map, let $F\subseteq X$, and let $k\geq1$.

1. We have $h(T^k,F)\leq k\,h(T,F)$ and $h^-(T^k,F)\leq k\,h^-(T,F)$.
1. If $T$ is uniformly continuous, then $h(T^k,F)=k\,h(T,F)$ and $h^-(T^k,F)=k\,h^-(T,F)$.
:::

:::{prf:proof}
Let $U$ be an entourage of $X$.

(1) Since $k\geq1$, we have $U^T_k\subseteq U$. By {prf:ref}`prop-cover-numbers`(1) and {prf:ref}`prop-dynamical-entourages-of-iterates`(4)
it follows that $h_{\mathrm{cov}}(T^k,F,U)\leq h_{\mathrm{cov}}(T^k,F,U^T_k)=k\,h_{\mathrm{cov}}(T,F,U)\leq k\,h(T,F)$. Take the supremum
over $U$. The same argument applies to the lower limits.

(2) If $T$ is uniformly continuous, then $U^T_k$ is an entourage by {prf:ref}`prop-dynamical-entourage`(4). So
$k\,h_{\mathrm{cov}}(T,F,U)=h_{\mathrm{cov}}(T^k,F,U^T_k)\leq h(T^k,F)$ by {prf:ref}`prop-dynamical-entourages-of-iterates`(4). Take the
supremum over $U$, and argue in the same way for the lower limits. The opposite inequalities are (1).
:::

By the Heine–Cantor theorem ({prf:ref}`thm-heine-cantor`(1)) the equalities hold for every continuous map $T$ of a compact uniform space.
Without uniform continuity it can happen, even on a compact set, that the entropy of $T$ is infinite and that of $T^2$ is $0$.

:::{prf:example} Iterates of a discontinuous map
:label: ex-iterates-of-a-discontinuous-map

Let $X$ consist of the points $(s,0)$ and $(s,1)$ with $s\in[0,1]$ and of a further point $c$. Let the distance of $(s,0)$ and $(t,0)$ be
$|s-t|$, and let any other two different points have the distance $1$. This is a metric. Let $T(s,0)=(s,1)$, $T(s,1)=c$, and $T(c)=c$. For
the compact set $F=\{(s,0):s\in[0,1]\}$ we have $h(T^2,F)=0$ and $h(T,F)=+\infty$.
:::

:::{prf:proof}
The triangle inequality holds because the distance of two points $(s,0)$ and $(t,0)$ is at most $1$. The map $T^2$ is constant. So for every
entourage $U$ and $n\geq1$ we have $U^{T^2}_n=U$, and $\mathrm{cov}_n(T^2,F,U)=\mathrm{cov}_1(T^2,F,U)$ is finite by
{prf:ref}`prop-entropy-compact`(1), since $T^2$ is uniformly continuous. By {prf:ref}`prop-entropy-of-bounded-covers` we get $h(T^2,F)=0$.
Let $U$ be the entourage of all pairs of points whose distance is less than $1$. If $n\geq2$ and $((s,0),y)\in U^T_n$, then
$((s,1),T(y))\in U$, and so $T(y)=(s,1)$ and $y=(s,0)$. Hence every $(U,n)$-dynamical cover of $F$ contains $F$. So
$\mathrm{cov}_n(T,F,U)=\infty$ for all $n\geq2$, and $h(T,F)=+\infty$.
:::

The orbit segments of length $n+1$ of the inverse $T^{-1}$ of a bijective map $T$ are those of $T$, run through in the opposite direction.
The segment of $T^{-1}$ that begins at $x$ is the segment of $T$ that begins at $T^{-n}(x)$.

:::{prf:proposition} Dynamical entourages and covers of the inverse
:label: prop-dynamical-entourages-of-the-inverse

Let $T\colon X\to X$ be a bijective map of a set $X$, let $U$ be a relation on $X$, let $F\subseteq X$, and let $n\in\mathbb{N}$.

1. For $x,y\in X$ we have $(x,y)\in U^{T^{-1}}_{n+1}$ if and only if $(T^{-n}(x),T^{-n}(y))\in U^T_{n+1}$.
1. We have $\mathrm{cov}_{n+1}(T^{-1},F,U)=\mathrm{cov}_{n+1}(T,T^{-n}(F),U)$.
:::

:::{prf:proof}
(1) The second condition says that $(T^{j-n}(x),T^{j-n}(y))\in U$ for $0\leq j\leq n$. The numbers $j-n$ are the numbers $-i$ with
$0\leq i\leq n$, and so this is the first condition.

(2) Let $s\subseteq X$ be a finite set. By (1) it is a $(U,n+1)$-dynamical cover of $F$ for $T^{-1}$ if and only if $T^{-n}(s)$ is a
$(U,n+1)$-dynamical cover of $T^{-n}(F)$ for $T$. The map $T^{-n}$ is bijective. So $T^{-n}(s)$ has as many elements as $s$, and every
finite subset of $X$ is of the form $T^{-n}(s)$. Hence the two least numbers are equal.
:::

So a bijective map and its inverse have the same entropy on every set that is mapped onto itself. No continuity is needed.

:::{prf:theorem} Entropy of the inverse
:label: thm-entropy-of-the-inverse

Let $X$ be a uniform space, let $T\colon X\to X$ be a bijective map, and let $F\subseteq X$ with $T(F)=F$. Then $h(T^{-1},F)=h(T,F)$ and
$h^-(T^{-1},F)=h^-(T,F)$. In particular $h(T^{-1},X)=h(T,X)$ for every bijective map $T\colon X\to X$, for example for every homeomorphism.
:::

:::{prf:proof}
From $T(F)=F$ it follows that $T^{-n}(F)=F$ for all $n\in\mathbb{N}$. So for every entourage $U$ and every $n\in\mathbb{N}$ we have
$\mathrm{cov}_{n+1}(T^{-1},F,U)=\mathrm{cov}_{n+1}(T,F,U)$ by {prf:ref}`prop-dynamical-entourages-of-the-inverse`(2). Hence $T$ and $T^{-1}$
have the same cover entropies on $F$ for every entourage $U$, with upper and with lower limits. Take the suprema over $U$.
:::

The condition $T(F)=F$ cannot be replaced by $T(F)\subseteq F$. For the map $T(x)=\frac x2$ of $\mathbb{R}$ with the metric $|x-y|$ and for
$F=[0,1]$ we have $T(F)\subseteq F$, $h(T,F)=0$, and $h(T^{-1},F)=\log2$ by {prf:ref}`ex-entropy-depends-on-the-metric`(1).

On a space $X$ that is not compact the theorem speaks of the number $h(T,X)$ and not of the Bowen entropy, the supremum of the entropies on
the compact subsets ({prf:ref}`prop-entropy-metric`). For the map $T(x)=2x$ of $\mathbb{R}$ with the metric $|x-y|$ the Bowen entropy is at
least $\log2$ by the same example. The Bowen entropy of $T^{-1}$ is $0$, because $T^{-1}$ is $1$-Lipschitz and compact sets are totally
bounded ({prf:ref}`cor-entropy-of-nonexpansive-maps`(1) and {prf:ref}`prop-totally-bounded-sets`(3)). But
$h(T,\mathbb{R})=h(T^{-1},\mathbb{R})=+\infty$, because $\mathbb{R}$ is not totally bounded
({prf:ref}`prop-entropy-on-sets-that-are-not-totally-bounded`).

:::{prf:corollary} Entropy of integer powers
:label: cor-entropy-of-integer-powers

Let $X$ be a uniform space, let $T\colon X\to X$ be a bijective and uniformly continuous map, and let $F\subseteq X$ with $T(F)=F$. Then
$h(T^k,F)=|k|\,h(T,F)$ for every integer $k\neq0$. If $F$ is nonempty and totally bounded, then this holds for $k=0$ as well.
:::

:::{prf:proof}
For $k\geq1$ this is {prf:ref}`thm-entropy-of-iterates`(2). Let $k\leq-1$. The map $T^{|k|}$ is bijective, it maps $F$ onto itself, and
$T^k$ is its inverse. So $h(T^k,F)=h(T^{|k|},F)=|k|\,h(T,F)$ by {prf:ref}`thm-entropy-of-the-inverse`. For $k=0$ both sides are $0$, by
{prf:ref}`cor-entropy-of-nonexpansive-maps`(2) and since $0\cdot(+\infty)=0$.
:::

(sec-entropy-of-products)=
## Products

Two points of a product are close to each other if both coordinates are. So one can make dynamical covers and nets of a product from those
of the factors. Covers give an upper bound for the entropy, and nets give a lower bound.

:::{prf:proposition} Covers and nets of products
:label: prop-covers-and-nets-of-products

Let $X$ and $Y$ be sets, let $S\colon X\to X$ and $T\colon Y\to Y$ be maps, and let $S\times T$ be the map $(x,y)\mapsto(S(x),T(y))$ of
$X\times Y$. Let $F\subseteq X$ and $G\subseteq Y$, let $U$ be a relation on $X$ and $V$ a relation on $Y$, and let $n\in\mathbb{N}$. Let
$U\otimes V$ be the relation on $X\times Y$ that consists of all pairs $((x,y),(x',y'))$ with $(x,x')\in U$ and $(y,y')\in V$.

1. We have $(U\otimes V)^{S\times T}_n=U^S_n\otimes V^T_n$.
1. If $s$ is a $(U,n)$-dynamical cover of $F$ for $S$ and $t$ a $(V,n)$-dynamical cover of $G$ for $T$, then $s\times t$ is a
   $(U\otimes V,n)$-dynamical cover of $F\times G$ for $S\times T$. If $s$ is a $(U,n)$-dynamical net in $F$ and $t$ a $(V,n)$-dynamical net
   in $G$, then $s\times t$ is a $(U\otimes V,n)$-dynamical net in $F\times G$.
1. We have $\mathrm{cov}_n(S\times T,F\times G,U\otimes V)\leq\mathrm{cov}_n(S,F,U)\cdot\mathrm{cov}_n(T,G,V)$ and
   $\mathrm{net}_n(S,F,U)\cdot\mathrm{net}_n(T,G,V)\leq\mathrm{net}_n(S\times T,F\times G,U\otimes V)$.
:::

:::{prf:proof}
(1) We have $(S\times T)^k(x,y)=(S^k(x),T^k(y))$. So both sides consist of the pairs $((x,y),(x',y'))$ with $(S^k(x),S^k(x'))\in U$ and
$(T^k(y),T^k(y'))\in V$ for $0\leq k<n$.

(2) For $x\in F$ and $y\in G$ there are $x'\in s$ and $y'\in t$ with $(x,x')\in U^S_n$ and $(y,y')\in V^T_n$. By (1) the pair
$((x,y),(x',y'))$ belongs to $(U\otimes V)^{S\times T}_n$. This proves the claim on covers. For the nets let $(x,y)$ and $(x',y')$ be
elements of $s\times t$ such that a point $(z,w)$ is related to both of them by $(U\otimes V)^{S\times T}_n$. Then
$z\in U^S_n(x)\cap U^S_n(x')$ and $w\in V^T_n(y)\cap V^T_n(y')$ by (1). So $x=x'$ and $y=y'$.

(3) If $F$ or $G$ is empty, then all the numbers of covers and nets of $F\times G$ are $0$, and both products are $0$
({prf:ref}`prop-cover-numbers`(2)). Otherwise none of the numbers is $0$. The first inequality is clear if one of the two factors is
infinite. If both are finite, it follows from (2) for covers with the least possible numbers of elements. The second inequality follows from
(2) if one takes the suprema over the finite nets $s$ and $t$.
:::

:::{prf:theorem} Entropy of products
:label: thm-entropy-of-products

Let $X$ and $Y$ be uniform spaces, let $S\colon X\to X$ and $T\colon Y\to Y$ be maps, let $S\times T$ be the map $(x,y)\mapsto(S(x),T(y))$
of $X\times Y$, and let $F\subseteq X$ and $G\subseteq Y$.

1. We have $h(S\times T,F\times G)\leq h(S,F)+h(T,G)$.
1. If $T(G)\subseteq G$, then $h(S\times T,F\times G)=h(S,F)+h(T,G)$. In particular $h(S\times T,X\times Y)=h(S,X)+h(T,Y)$.
:::

:::{prf:proof}
If $F$ or $G$ is empty, then both sides are $-\infty$ in (1) and in (2), by {prf:ref}`prop-entropy-basic`(1). So let both sets be nonempty.
Then all numbers of covers and nets are at least $1$, and all logarithms and growth rates below belong to $[0,+\infty]$
({prf:ref}`prop-cover-numbers`(2)). The relation $U\otimes V$ is that of {prf:ref}`prop-covers-and-nets-of-products`. By
{prf:ref}`def-uniform-structure` these relations with entourages $U$ of $X$ and $V$ of $Y$ form a fundamental system of entourages of
$X\times Y$.

(1) Let $W$ be an entourage of $X\times Y$. It contains $U\otimes V$ for some entourages $U$ of $X$ and $V$ of $Y$. By
{prf:ref}`prop-cover-numbers`(1) and {prf:ref}`prop-covers-and-nets-of-products`(3) we have

$$
\frac1n\log\mathrm{cov}_n(S\times T,F\times G,W)\leq\frac1n\log\mathrm{cov}_n(S,F,U)+\frac1n\log\mathrm{cov}_n(T,G,V).
$$

The upper limit of a sum is at most the sum of the upper limits. So
$h_{\mathrm{cov}}(S\times T,F\times G,W)\leq h_{\mathrm{cov}}(S,F,U)+h_{\mathrm{cov}}(T,G,V)\leq h(S,F)+h(T,G)$. Take the supremum over $W$.

(2) Let $U$ be an entourage of $X$ and $V$ an entourage of $Y$. Then $U\otimes V$ is an entourage of $X\times Y$. The upper limit of a sum
is at least the sum of the upper limit of one sequence and the lower limit of the other. So by
{prf:ref}`prop-covers-and-nets-of-products`(3) and {prf:ref}`thm-entropy-nets`

$$
h_{\mathrm{net}}(S,F,U)+h^-_{\mathrm{net}}(T,G,V)\leq h_{\mathrm{net}}(S\times T,F\times G,U\otimes V)\leq h(S\times T,F\times G).
$$

Take the supremum over $U$ and over $V$. By {prf:ref}`thm-entropy-nets` we get $h(S,F)+h^-(T,G)\leq h(S\times T,F\times G)$, and
$h^-(T,G)=h(T,G)$ by {prf:ref}`thm-entropy-inf-sup`. Together with (1) this proves the equality.
:::

By symmetry the equality holds also if $S(F)\subseteq F$. If neither set is mapped into itself, then the inequality can be strict. The
reason is that the numbers of covers for the two maps can grow at different times.

:::{prf:example} Products of sets that are not invariant
:label: ex-products-of-sets-that-are-not-invariant

Let $\sigma$ be the shift of $X=\{0,1\}^{\mathbb{N}}$, where $\{0,1\}$ carries the discrete uniformity and $X$ the product uniformity. Let
$A\subseteq\mathbb{N}$ be the set of the numbers $i$ with $(2j)!\leq i<(2j+1)!$ for some $j\in\mathbb{N}$. Let $F$ be the set of the
sequences $x\in X$ with $x_i=0$ for all $i\notin A$, and let $G$ be the set of the sequences $x\in X$ with $x_i=0$ for all $i\in A$. Then

$$
h(\sigma,F)=h(\sigma,G)=h(\sigma\times\sigma,F\times G)=\log2\quad\text{and}\quad h^-(\sigma,F)=h^-(\sigma,G)=0 .
$$
:::

:::{prf:proof}
For $m\in\mathbb{N}$ let $E_m$ be the set of the pairs $(x,y)$ with $x_i=y_i$ for all $i<m$. By {prf:ref}`def-initial-uniformity` the sets
$E_m$ with $m\geq1$ form a fundamental system of entourages of $X$. Let $m,n\geq1$. Then $(E_m)^\sigma_n=E_{m+n-1}$. This is an equivalence
relation, whose classes are given by the first $m+n-1$ letters. A dynamical cover of a set contains a point of every class that meets the
set, and one such point for each of these classes suffices. So $\mathrm{cov}_n(\sigma,F,E_m)$ is the number of the words of length $m+n-1$
with which the sequences in $F$ begin. For $l\in\mathbb{N}$ let $\alpha(l)$ be the number of the elements of $A$ that are less than $l$, and
let $\beta(l)=l-\alpha(l)$. Then

$$
\mathrm{cov}_n(\sigma,F,E_m)=2^{\alpha(m+n-1)}\qquad\text{and}\qquad\mathrm{cov}_n(\sigma,G,E_m)=2^{\beta(m+n-1)}.
$$

In the same way $(E_m\otimes E_m)^{\sigma\times\sigma}_n=E_{m+n-1}\otimes E_{m+n-1}$ by {prf:ref}`prop-covers-and-nets-of-products`(1), and
$\mathrm{cov}_n(\sigma\times\sigma,F\times G,E_m\otimes E_m)=2^{\alpha(m+n-1)+\beta(m+n-1)}=2^{m+n-1}$. The sets $E_m\otimes E_m$ form a
fundamental system of entourages of $X\times X$. So $h(\sigma\times\sigma,F\times G)=\log2$ by {prf:ref}`prop-entropy-basic`(4).

We have $\alpha((2j+1)!)\geq(2j+1)!-(2j)!$ and $\alpha((2j)!)\leq(2j-1)!$ for $j\geq1$. So the numbers $\frac{\alpha(l)}l$, which lie in
$[0,1]$, have the upper limit $1$ and the lower limit $0$ for $l\to\infty$, and the same holds for $\frac{\beta(l)}l=1-\frac{\alpha(l)}l$.
By {prf:ref}`lem-growth-rates-along-sequences`, applied to the sequences $2^{\alpha(l)}$ and $2^{\beta(l)}$ and to the numbers $m+n-1$, we
get $h_{\mathrm{cov}}(\sigma,F,E_m)=h_{\mathrm{cov}}(\sigma,G,E_m)=\log2$ and
$h^-_{\mathrm{cov}}(\sigma,F,E_m)=h^-_{\mathrm{cov}}(\sigma,G,E_m)=0$ for every $m\geq1$. The claims follow from
{prf:ref}`prop-entropy-basic`(4).
:::

The example shows also that $h^-(T,F)$ can be less than $h(T,F)$ if $T(F)$ is not contained in $F$.

The equation $h(S\times T,X\times Y)=h(S,X)+h(T,Y)$ is again about the entropies on the whole spaces. For uniformly continuous maps of
metric spaces the Bowen entropy of $S\times T$ is at most the sum of the Bowen entropies of $S$ and $T$, by
{prf:ref}`thm-entropy-of-products`(1), because a compact subset of $X\times Y$ is contained in the product of its two projections, which are
compact. On spaces that are not compact it can be less than the sum, as examples show that are named in the History.

For numbers $t_i\in[0,+\infty]$ with $i\in I$ let $\sum_{i\in I}t_i$ be the supremum of the sums $\sum_{i\in J}t_i$ over all finite sets
$J\subseteq I$. The entropy of an infinite product is the sum of the entropies in this sense, because every entourage of the product
contains one that restricts only finitely many coordinates.

:::{prf:theorem} Entropy of infinite products
:label: thm-entropy-of-infinite-products

Let $(X_i)_{i\in I}$ be a family of nonempty uniform spaces, and let $T_i\colon X_i\to X_i$ be maps. Let $T$ be the map
$(x_i)_{i\in I}\mapsto(T_i(x_i))_{i\in I}$ of $X=\prod_{i\in I}X_i$. Then

$$
h(T,X)=\sum_{i\in I}h(T_i,X_i).
$$
:::

:::{prf:proof}
If $I=\emptyset$, then $X$ has exactly one point, and both sides are $0$ by {prf:ref}`cor-entropy-of-a-point`. Let $I\neq\emptyset$. For a
nonempty finite set $J\subseteq I$ let $X_J=\prod_{i\in J}X_i$, let $T_J$ be the product of the maps $T_i$ with $i\in J$, and let
$\pi_J\colon X\to X_J$ be the projection. We have

$$
h(T_J,X_J)=\sum_{i\in J}h(T_i,X_i).
$$

This is clear if $J$ has one element. Let $J=J'\cup\{j\}$ with $j\notin J'\neq\emptyset$. By {prf:ref}`prop-initial-uniformity`(3) the
bijection $X_J\to X_{J'}\times X_j$ is a uniform isomorphism, and it transforms $T_J$ into $T_{J'}\times T_j$. So by
{prf:ref}`cor-entropy-semiconjugacy`(1), applied to this map and to its inverse, and by {prf:ref}`thm-entropy-of-products`(2) we have
$h(T_J,X_J)=h(T_{J'},X_{J'})+h(T_j,X_j)$, and the equation follows by induction.

The projection $\pi_J$ is uniformly continuous, it is surjective, because the spaces $X_i$ are nonempty, and $\pi_J\circ T=T_J\circ\pi_J$.
So $h(T_J,X_J)\leq h(T,X)$ by {prf:ref}`cor-entropy-semiconjugacy`(1). Hence the sum is at most $h(T,X)$.

Conversely, let $U$ be an entourage of $X$. By {prf:ref}`def-initial-uniformity` it contains a set $U'=(\pi_J\times\pi_J)^{-1}(V)$ with a
nonempty finite set $J\subseteq I$ and an entourage $V$ of $X_J$. The set $U'$ is an entourage of the inverse image under $\pi_J$ of the
uniformity of $X_J$. By {prf:ref}`thm-entropy-semiconjugacy` the entropy of $T$ on $X$ for this uniformity is $h(T_J,X_J)$. So

$$
h_{\mathrm{cov}}(T,X,U)\leq h_{\mathrm{cov}}(T,X,U')\leq h(T_J,X_J)=\sum_{i\in J}h(T_i,X_i)\leq\sum_{i\in I}h(T_i,X_i)
$$

by {prf:ref}`prop-cover-numbers`(1). Take the supremum over $U$. All summands are at least $0$ by {prf:ref}`prop-entropy-basic`(1), so that
the sums are defined.
:::

So continuous maps of compact metrizable spaces can have infinite entropy. For example, the map $x\mapsto2x$ of the circle
$\mathbb{R}/\mathbb{Z}$ has positive entropy by {prf:ref}`thm-specification-and-entropy`, because it has strong specification
({prf:ref}`ex-specification-property`(3)). Hence the product of countably infinitely many copies of this map has the entropy $+\infty$.

(sec-entropy-and-fibres)=
## Factors and fibres

Let $\varphi\colon X\to Y$ be a map with $\varphi\circ S=R\circ\varphi$. If $\varphi$ is uniformly continuous and surjective, then the
entropy of $R$ is at most that of $S$, by {prf:ref}`cor-entropy-semiconjugacy`(1). For the numbers of nets such an inequality holds at every
scale and for every time, without uniform continuity.

:::{prf:proposition} Nets of factors
:label: prop-nets-of-factors

Let $X$ and $Y$ be sets, let $S\colon X\to X$, $R\colon Y\to Y$, and $\varphi\colon X\to Y$ be maps with $\varphi\circ S=R\circ\varphi$, and
let $g\colon Y\to X$ be a map with $\varphi(g(y))=y$ for all $y\in Y$. Let $U$ be a relation on $Y$, let $G\subseteq Y$, and let
$n\in\mathbb{N}$. If $s$ is a $(U,n)$-dynamical net in $G$ for $R$, then $g(s)$ is a $((\varphi\times\varphi)^{-1}(U),n)$-dynamical net in
$\varphi^{-1}(G)$ for $S$.
:::

:::{prf:proof}
Since $\varphi(g(y))=y$, we have $g(s)\subseteq\varphi^{-1}(G)$. Let $U'=(\varphi\times\varphi)^{-1}(U)$. By
{prf:ref}`prop-dynamical-entourage`(5) we have $U'^S_n=(\varphi\times\varphi)^{-1}(U^R_n)$. Let $y,y'\in s$, and let $z\in X$ belong to
$U'^S_n(g(y))$ and to $U'^S_n(g(y'))$. Then $(y,\varphi(z))\in U^R_n$ and $(y',\varphi(z))\in U^R_n$. So $y=y'$, because $s$ is a
$(U,n)$-dynamical net.
:::

The map $g$ is injective. So $\mathrm{net}_n(R,G,U)\leq\mathrm{net}_n(S,\varphi^{-1}(G),(\varphi\times\varphi)^{-1}(U))$ for every
surjective map $\varphi$ with $\varphi\circ S=R\circ\varphi$.

In the other direction, for a continuous map $S$ of a compact space and a factor $R$ on a Hausdorff space, the entropy of $S$ is at most the
sum of the entropy of $R$ and the supremum of the entropies of $S$ on the fibres of $\varphi$. In general a fibre is not mapped into itself,
but it is mapped into another fibre.

:::{prf:theorem} Entropy and fibres
:label: thm-entropy-and-fibres

Let $X$ be a compact uniform space, let $Y$ be a uniform space that is a Hausdorff space, let $S\colon X\to X$ and $\varphi\colon X\to Y$ be
continuous maps, and let $R\colon Y\to Y$ be a map with $\varphi\circ S=R\circ\varphi$. Then

$$
h(S,X)\leq h(R,\varphi(X))+\sup_{y\in\varphi(X)}h(S,\varphi^{-1}(y)).
$$
:::

:::{prf:proof}
If $X$ is empty, then all terms are $-\infty$ ({prf:ref}`prop-entropy-basic`(1)). Let $X$ be nonempty. We have
$R(\varphi(X))=\varphi(S(X))\subseteq\varphi(X)$. By {prf:ref}`cor-entropy-semiconjugacy`(2) the number $h(R,\varphi(X))$ is the entropy of
the restriction of $R$ to the uniform subspace $\varphi(X)$. So we may replace $Y$ by $\varphi(X)$ and assume that $\varphi$ is surjective.
Then $Y$ is a compact Hausdorff space ({prf:ref}`prop-compact-sets`(3) and {prf:ref}`prop-hausdorff-permanence`). Let
$a=\sup_{y\in Y}h(S,\varphi^{-1}(y))$. We may assume that $a<+\infty$. Since the fibres are nonempty, $a\geq0$ by
{prf:ref}`prop-entropy-basic`(1).

Let $U$ be an entourage of $X$, and let $\gamma>0$. By {prf:ref}`prop-entourage-bases`(2) and {prf:ref}`prop-uniform-topology`(3) there is
an open and symmetric entourage $W$ of $X$ with $W\circ W\subseteq U$. Let $y\in Y$. Since
$h_{\mathrm{cov}}(S,\varphi^{-1}(y),W)\leq a<a+\gamma$, there are a number $m(y)\geq1$ and a finite $(W,m(y))$-dynamical cover $E_y$ of
$\varphi^{-1}(y)$ with $|E_y|\leq e^{(a+\gamma)m(y)}$. The set

$$
O_y=\{u\in X:\text{there is }z\in E_y\text{ with }(S^t(u),S^t(z))\in W\text{ for }0\leq t<m(y)\}
$$

is open, because $W$ is open and $S$ is continuous ({prf:ref}`prop-product-sections`), and it contains $\varphi^{-1}(y)$. The closed set
$X\setminus O_y$ is compact, and so $\varphi(X\setminus O_y)$ is compact ({prf:ref}`prop-compact-sets`(2) and (3)) and closed in $Y$
({prf:ref}`thm-compact-sets-hausdorff`(2)). Its complement $P_y$ is an open set with $y\in P_y$ and $\varphi^{-1}(P_y)\subseteq O_y$.

Since $Y$ is compact, there are $y_1,\dots,y_p\in Y$ with $Y=P_{y_1}\cup\dots\cup P_{y_p}$. By {prf:ref}`thm-lebesgue-uniform` there is an
entourage $Q$ of $Y$ such that every set $Q(y)$ with $y\in Y$ is contained in one of the sets $P_{y_i}$. Let $M$ be the largest of the
numbers $m(y_1),\dots,m(y_p)$.

Let $n\geq1$, and let $D$ be a finite $(Q^{-1},n)$-dynamical cover of $Y$ for $R$ with $|D|=\mathrm{cov}_n(R,Y,Q^{-1})$. It exists by
{prf:ref}`prop-entropy-compact`(2). Let $q\in D$. We define numbers $t_0<t_1<\dots$ and indices $c_0,c_1,\dots$ as follows. Let $t_0=0$. If
$t_i$ is defined and $t_i<n$, choose $c_i\in\{1,\dots,p\}$ with $Q(R^{t_i}(q))\subseteq P_{y_{c_i}}$, and let $t_{i+1}=t_i+m(y_{c_i})$. Let
$l$ be the index with $t_l<n\leq t_{l+1}$. Then $t_{l+1}<n+M$. For every sequence $z=(z_0,\dots,z_l)$ with $z_i\in E_{y_{c_i}}$ let

$$
A(q,z)=\{u\in X:(S^{t_i+t}(u),S^t(z_i))\in W\text{ for }0\leq i\leq l\text{ and }0\leq t<m(y_{c_i})\}.
$$

The number of these sequences $z$ is at most

$$
\prod_{i=0}^le^{(a+\gamma)m(y_{c_i})}=e^{(a+\gamma)t_{l+1}}\leq e^{(a+\gamma)(n+M)}.
$$

The sets $A(q,z)$ for all $q\in D$ and all $z$ cover $X$. Indeed, let $u\in X$. There is $q\in D$ with $(R^j(\varphi(u)),R^j(q))\in Q^{-1}$
for $0\leq j<n$. For $0\leq i\leq l$ we have $t_i<n$, and so
$\varphi(S^{t_i}(u))=R^{t_i}(\varphi(u))\in Q(R^{t_i}(q))\subseteq P_{y_{c_i}}$. Hence $S^{t_i}(u)\in O_{y_{c_i}}$, and there is
$z_i\in E_{y_{c_i}}$ with $(S^{t_i+t}(u),S^t(z_i))\in W$ for $0\leq t<m(y_{c_i})$. So $u\in A(q,z)$.

Let $u$ and $v$ belong to the same set $A(q,z)$, and let $0\leq j<n$. There is an index $i\leq l$ with $t_i\leq j<t_{i+1}$. For $t=j-t_i$
the pairs $(S^j(u),S^t(z_i))$ and $(S^t(z_i),S^j(v))$ belong to the symmetric relation $W$, and so $(S^j(u),S^j(v))\in U$. Hence, if we
choose one point in every set $A(q,z)$ that is not empty, then these points form a $(U,n)$-dynamical cover of $X$. So

$$
\mathrm{cov}_n(S,X,U)\leq\mathrm{cov}_n(R,Y,Q^{-1})\,e^{(a+\gamma)(n+M)}.
$$

We take logarithms, divide by $n$, and let $n$ tend to $\infty$. This gives
$h_{\mathrm{cov}}(S,X,U)\leq h_{\mathrm{cov}}(R,Y,Q^{-1})+a+\gamma\leq h(R,Y)+a+\gamma$. Since $\gamma>0$ and $U$ are arbitrary, the theorem
follows.
:::

The space $Y$ has to be a Hausdorff space. If $X$ is nonempty, $Y$ is the set $X$ with the coarsest uniformity $\{X\times X\}$, $\varphi$ is
the identity map, and $R=S$, then $h(R,Y)=0$, and all fibres have one point, whatever the entropy of $S$ is. The space $X$ has to be
compact. Let $X=\mathbb{N}$ with the discrete uniformity, let $Y=\{\frac1{n+1}:n\in\mathbb{N}\}$ with the metric $|x-y|$, let
$\varphi(n)=\frac1{n+1}$, and let $S$ and $R$ be the identity maps. The fibres have one point, and $h(R,Y)=0$ by
{prf:ref}`cor-entropy-of-nonexpansive-maps`(2), because $Y$ is a subset of $[0,1]$ and so totally bounded
({prf:ref}`prop-totally-bounded-sets`(1) to (3)). But $h(S,X)=+\infty$ by {prf:ref}`prop-entropy-on-sets-that-are-not-totally-bounded`.

:::{prf:corollary} Factors with small fibres
:label: cor-entropy-of-factors-with-small-fibres

Let $X$ be a compact uniform space, let $Y$ be a uniform space that is a Hausdorff space, let $S\colon X\to X$ and $\varphi\colon X\to Y$ be
continuous maps, let $\varphi$ be surjective, and let $R\colon Y\to Y$ be a map with $\varphi\circ S=R\circ\varphi$. In each of the
following cases $h(S,X)=h(R,Y)$.

1. All sets $\varphi^{-1}(y)$ with $y\in Y$ are finite.
1. The uniformity of $X$ is that of a pseudometric $d$, and $d(S(u),S(v))\leq d(u,v)$ for all $u,v\in X$ with $\varphi(u)=\varphi(v)$.
:::

:::{prf:proof}
If $X$ is empty, then so is $Y$, and both numbers are $-\infty$ ({prf:ref}`prop-entropy-basic`(1)). Let $X$ be nonempty. The map $\varphi$
is uniformly continuous ({prf:ref}`thm-heine-cantor`(1)). So $h(R,Y)\leq h(S,X)$ by {prf:ref}`cor-entropy-semiconjugacy`(1). By
{prf:ref}`thm-entropy-and-fibres` it is enough to show that $h(S,\varphi^{-1}(y))=0$ for every $y\in Y$. In the case (1) this follows from
{prf:ref}`cor-entropy-of-a-point` and {prf:ref}`prop-entropy-basic`(3).

In the case (2) let $L=\varphi^{-1}(y)$. If $u,v\in L$, then $\varphi(S^k(u))=R^k(y)=\varphi(S^k(v))$ for all $k\in\mathbb{N}$, and by
induction $d(S^k(u),S^k(v))\leq d(u,v)$. Let $\varepsilon>0$. The compact pseudometric space $X$ is totally bounded, and so is its subset
$L$. Hence there is a finite set $G\subseteq L$ such that every point of $L$ has a distance less than $\varepsilon$ from a point of $G$
({prf:ref}`prop-totally-bounded-sets`(1) to (3)). So $G$ is a $(U_\varepsilon,n)$-dynamical cover of $L$ for
$U_\varepsilon=\{(u,v):d(u,v)<\varepsilon\}$ and for all $n$. Every entourage contains some $U_\varepsilon$
({prf:ref}`prop-metric-balls`(5)). So by {prf:ref}`prop-cover-numbers`(1) the numbers $\mathrm{cov}_n(S,L,U)$ are bounded for every
entourage $U$, and $h(S,L)=0$ by {prf:ref}`prop-entropy-of-bounded-covers`.
:::

For example, let $R$ be a continuous map of a nonempty compact metric space $Y$ into itself, and let $f\colon Y\to\mathbb{R}/\mathbb{Z}$ be
continuous. The map $S(y,z)=(R(y),z+f(y))$ of $Y\times\mathbb{R}/\mathbb{Z}$ rotates the fibres of the projection onto $Y$. So for the
maximum of the two metrics it satisfies the condition in (2), and $h(S,Y\times\mathbb{R}/\mathbb{Z})=h(R,Y)$.

(sec-entropy-of-flows)=
## Flows

The time maps $\varphi_n$ of a flow with integer times are the powers of $\varphi_1$, so that the power rule applies to them. For real times
one needs that two points that are close to each other stay close during a bounded interval of time. On a compact space this holds uniformly
in the points.

:::{prf:lemma} Compact sets of times
:label: lem-compact-sets-of-times

Let $\varphi$ be a flow of $\mathbb{R}$ on a compact uniform space $X$, and let $K\subseteq\mathbb{R}$ be compact. Then the family
$(\varphi_u)_{u\in K}$ is uniformly equicontinuous: for every entourage $U$ of $X$ there is an entourage $V$ of $X$ with
$(\varphi_u(x),\varphi_u(y))\in U$ for all $(x,y)\in V$ and $u\in K$.
:::

:::{prf:proof}
Let $W$ be a symmetric entourage with $W\circ W\circ W\subseteq U$ ({prf:ref}`prop-entourage-bases`(2)). By
{prf:ref}`prop-uniform-convergence-of-time-maps` every $s\in K$ has a neighbourhood $N_s$ in $\mathbb{R}$ with
$(\varphi_s(x),\varphi_u(x))\in W$ for all $u\in N_s$ and $x\in X$. Since $K$ is compact, there are $s_1,\dots,s_p\in K$ such that
$N_{s_1},\dots,N_{s_p}$ cover $K$. The maps $\varphi_{s_i}$ are continuous ({prf:ref}`prop-time-maps`(1)), and hence uniformly continuous
({prf:ref}`thm-heine-cantor`(1)). So the intersection $V$ of the sets $\{(x,y):(\varphi_{s_i}(x),\varphi_{s_i}(y))\in W\}$ with
$1\leq i\leq p$ is an entourage. Let $(x,y)\in V$ and $u\in K$, and choose $i$ with $u\in N_{s_i}$. The pairs
$(\varphi_u(x),\varphi_{s_i}(x))$, $(\varphi_{s_i}(x),\varphi_{s_i}(y))$, and $(\varphi_{s_i}(y),\varphi_u(y))$ belong to $W$, and so
$(\varphi_u(x),\varphi_u(y))\in U$.
:::

The proof uses of $\mathbb{R}$ only that it is a topological monoid. So the lemma holds for flows of every topological monoid, in particular
for semiflows.

:::{prf:theorem} Entropy of the time maps
:label: thm-entropy-of-time-maps

Let $\varphi$ be a flow of $\mathbb{R}$ on a compact uniform space $X$, let $F\subseteq X$, and let $s,t>0$. Then

$$
h(\varphi_t,F)=\frac ts\,h(\varphi_s,F)\qquad\text{and}\qquad h^-(\varphi_t,F)=\frac ts\,h^-(\varphi_s,F).
$$
:::

:::{prf:proof}
Let $U$ be an entourage. By {prf:ref}`lem-compact-sets-of-times` there is an entourage $V$ with $(\varphi_u(x),\varphi_u(y))\in U$ for all
$(x,y)\in V$ and $0\leq u\leq s$. For $n\in\mathbb{N}$ let $m_n$ be the least integer with $m_n\geq\frac{nt}s$. We show that

$$
V^{\varphi_s}_{m_n}\subseteq U^{\varphi_t}_n .
$$

Let $(x,y)$ belong to the left-hand side, and let $0\leq j<n$. Write $jt=ks+u$ with $k\in\mathbb{N}$ and $0\leq u<s$. Then
$ks\leq jt<nt\leq m_ns$, and so $k<m_n$. Hence $(\varphi_{ks}(x),\varphi_{ks}(y))\in V$, and $(\varphi_{jt}(x),\varphi_{jt}(y))\in U$,
because $\varphi_{jt}=\varphi_u\circ\varphi_{ks}$. Since $\varphi_{jt}=(\varphi_t)^j$ and $\varphi_{ks}=(\varphi_s)^k$
({prf:ref}`prop-time-maps`(1)), this proves the inclusion.

So $\mathrm{cov}_n(\varphi_t,F,U)\leq\mathrm{cov}_{m_n}(\varphi_s,F,V)$ for all $n$. The numbers $\mathrm{cov}_m(\varphi_s,F,V)$ do not
decrease with $m$ ({prf:ref}`prop-cover-numbers`(1)), and $\frac{m_n}n\to\frac ts$. By {prf:ref}`lem-growth-rates-along-sequences` we get

$$
h_{\mathrm{cov}}(\varphi_t,F,U)\leq\frac ts\,h_{\mathrm{cov}}(\varphi_s,F,V)\leq\frac ts\,h(\varphi_s,F).
$$

Take the supremum over $U$. This gives $h(\varphi_t,F)\leq\frac ts\,h(\varphi_s,F)$, and if we exchange $s$ and $t$, we get the opposite
inequality. The same argument applies to the lower limits.
:::

The proof uses only the times $u\geq0$ and the fact that the family $(\varphi_u)_{0\leq u\leq r}$ is uniformly equicontinuous for every
$r>0$. So the equations hold for every semiflow on a uniform space, compact or not, for which these families are uniformly equicontinuous.
By {prf:ref}`lem-compact-sets-of-times`, which holds for semiflows too, this is the case for every semiflow on a compact uniform space.

:::{prf:definition} Entropy of a flow
:label: def-entropy-of-a-flow

Let $\varphi$ be a flow of $\mathbb{R}$, or a semiflow, on a uniform space $X$. The *topological entropy* of $\varphi$ is the number
$h(\varphi)=h(\varphi_1,X)$.
:::

:::{prf:theorem} Entropy of flows
:label: thm-entropy-of-flows

Let $\varphi$ be a flow of $\mathbb{R}$ on a nonempty compact uniform space $X$. Then $h(\varphi_t,X)=|t|\,h(\varphi)$ for every
$t\in\mathbb{R}$, where $0\cdot(+\infty)=0$. The same holds for the lower limits: $h^-(\varphi_t,X)=|t|\,h^-(\varphi_1,X)$.
:::

:::{prf:proof}
For $t>0$ the first equation is {prf:ref}`thm-entropy-of-time-maps` with $s=1$. For $t<0$ the map $\varphi_t$ is the inverse of
$\varphi_{-t}$ ({prf:ref}`prop-time-maps`(3)), and so $h(\varphi_t,X)=h(\varphi_{-t},X)=|t|\,h(\varphi)$ by
{prf:ref}`thm-entropy-of-the-inverse`. The map $\varphi_0$ is the identity, and the compact space $X$ is totally bounded
({prf:ref}`thm-compact-uniform`). So $h(\varphi_0,X)=0$ by {prf:ref}`cor-entropy-of-nonexpansive-maps`(2). The second equation follows from
the first one, because $h^-(\varphi_t,X)=h(\varphi_t,X)$ for every $t$ by {prf:ref}`thm-entropy-inf-sup`.
:::

So the entropy of a flow depends on the unit of time. Let $\varphi$ be a flow of $\mathbb{R}$ on a nonempty compact uniform space $X$. For
$c\in\mathbb{R}$ the change of time $t\mapsto\varphi_{ct}$ ({prf:ref}`def-operations-on-flows`(1)) has the entropy
$h(\varphi_c,X)=|c|\,h(\varphi)$. The reversed flow $t\mapsto\varphi_{-t}$ ({prf:ref}`def-operations-on-flows`(2)) has the same entropy as
$\varphi$. A change of time with $c\neq0$ preserves whether the entropy is $0$, positive and finite, or infinite.

:::{prf:example} A linear flow
:label: ex-entropy-of-a-linear-flow

Let $\mathbb{R}$ carry the metric $|x-y|$, and let $\varphi_t(x)=e^tx$. This is a flow of $\mathbb{R}$ on $\mathbb{R}$, and
$h(\varphi_t,[0,1])=\max(t,0)$ for every $t\in\mathbb{R}$.
:::

:::{prf:proof}
Let $t>0$ and $n\geq1$. The dynamical pseudometric of $\varphi_t$ is $e^{(n-1)t}|x-y|$. So $r_n(\varepsilon,[0,1])$ is the external covering
number of $[0,1]$ for the radius $e^{-(n-1)t}\varepsilon$, which is the least integer that is not less than
$\frac{e^{(n-1)t}}{2\varepsilon}$ by {prf:ref}`ex-covering-numbers`(1). Hence $\frac1n\log r_n(\varepsilon,[0,1])$ tends to $t$ for every
$\varepsilon>0$, and $h(\varphi_t,[0,1])=t$ by {prf:ref}`thm-entropy-by-spanning-and-separated-sets`. For $t\leq0$ the map $\varphi_t$ is
$1$-Lipschitz, and the compact interval $[0,1]$ is totally bounded ({prf:ref}`prop-totally-bounded-sets`(3)). So $h(\varphi_t,[0,1])=0$ by
{prf:ref}`cor-entropy-of-nonexpansive-maps`(1).
:::

For a flow it is natural to compare two orbits at all times of an interval, and not only at the multiples of one time.

:::{prf:definition} Dynamical entourages of a flow
:label: def-flow-dynamical-entourage

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $U$ be a relation on $X$, and let $t\geq0$. The *dynamical
entourage* of $\varphi$, $U$, and $t$ is the relation

$$
U^\varphi_t=\{(x,y)\in X\times X:(\varphi_s(x),\varphi_s(y))\in U\text{ for }0\leq s\leq t\}.
$$
:::

:::{prf:proposition} Dynamical entourages of flows
:label: prop-flow-dynamical-entourages

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $U$ and $V$ be relations on $X$, let $a,b,t\geq0$ be real numbers,
and let $n\in\mathbb{N}$.

1. If $(x,y)\in U^\varphi_a$ and $(\varphi_a(x),\varphi_a(y))\in U^\varphi_b$, then $(x,y)\in U^\varphi_{a+b}$.
1. We have $U^\varphi_t\circ V^\varphi_t\subseteq(U\circ V)^\varphi_t$ and $(U^\varphi_t)^{-1}=(U^{-1})^\varphi_t$.
1. We have $U^\varphi_n\subseteq U^{\varphi_1}_n$. If $V\subseteq U^\varphi_1$ and $n\geq1$, then $V^{\varphi_1}_n\subseteq U^\varphi_n$.
1. Let $c>0$, and let $\psi$ be the change of time $t\mapsto\varphi_{ct}$ of $\varphi$. Then $U^\psi_t=U^\varphi_{ct}$.
:::

:::{prf:proof}
(1) Let $0\leq s\leq a+b$. If $s\leq a$, then $(\varphi_s(x),\varphi_s(y))\in U$ by the first assumption. Otherwise $0\leq s-a\leq b$ and
$\varphi_s=\varphi_{s-a}\circ\varphi_a$, and the second assumption applies.

(2) If $(x,y)\in U^\varphi_t$ and $(y,z)\in V^\varphi_t$, then for $0\leq s\leq t$ the pairs $(\varphi_s(x),\varphi_s(y))$ and
$(\varphi_s(y),\varphi_s(z))$ belong to $U$ and to $V$, and so $(\varphi_s(x),\varphi_s(z))\in U\circ V$. The second equation is clear.

(3) We have $(\varphi_1)^k=\varphi_k$ for $k\in\mathbb{N}$ ({prf:ref}`prop-time-maps`(1)), and $0\leq k<n$ implies $0\leq k\leq n$. This
gives the first inclusion. For the second one let $(x,y)\in V^{\varphi_1}_n$ and $0\leq s\leq n$. Let $k$ be the largest integer with
$k\leq s$ and $k\leq n-1$. Then $0\leq s-k\leq1$. Since $(\varphi_k(x),\varphi_k(y))\in V\subseteq U^\varphi_1$, we get
$(\varphi_s(x),\varphi_s(y))\in U$.

(4) If $s$ runs through the interval $[0,t]$, then $cs$ runs through the interval $[0,ct]$.
:::

The equation in (4) holds for $c=0$ too, because then both sides are equal to $U$.

:::{prf:theorem} Entropy of flows in continuous time
:label: thm-entropy-of-flows-in-continuous-time

Let $\varphi$ be a flow of $\mathbb{R}$ on a compact uniform space $X$, and let $F\subseteq X$. For an entourage $U$ and a real number
$t\geq0$ let $\mathrm{cov}_t(\varphi,F,U)\in\mathbb{N}\cup\{\infty\}$ be the least number of elements of a finite set $G\subseteq X$ such
that for every $x\in F$ there is $y\in G$ with $(x,y)\in U^\varphi_t$. Then

$$
\begin{aligned}
h(\varphi_1,F)&=\sup_U\limsup_{t\to\infty}\frac1t\log\mathrm{cov}_t(\varphi,F,U),\\
h^-(\varphi_1,F)&=\sup_U\liminf_{t\to\infty}\frac1t\log\mathrm{cov}_t(\varphi,F,U),
\end{aligned}
$$

where $U$ runs through the entourages of $X$. In particular the first formula with $F=X$ gives the entropy $h(\varphi)$ of the flow.
:::

:::{prf:proof}
If $F$ is empty, then all terms are $-\infty$ ({prf:ref}`prop-entropy-basic`(1)). Let $F$ be nonempty. Then all numbers of covers are at
least $1$. For $s\leq t$ we have $U^\varphi_t\subseteq U^\varphi_s$, and so $\mathrm{cov}_s(\varphi,F,U)\leq\mathrm{cov}_t(\varphi,F,U)$.

Let $U$ be an entourage. Let $t\geq1$, and let $n$ be the largest integer with $n\leq t$. By {prf:ref}`prop-flow-dynamical-entourages`(3) we
have $U^\varphi_t\subseteq U^\varphi_n\subseteq U^{\varphi_1}_n$, and so

$$
\frac1t\log\mathrm{cov}_t(\varphi,F,U)\geq\frac nt\cdot\frac1n\log\mathrm{cov}_n(\varphi_1,F,U).
$$

Since $\frac nt\to1$ for $t\to\infty$, the upper limit of the left-hand side is at least $h_{\mathrm{cov}}(\varphi_1,F,U)$, and the lower
limit is at least $h^-_{\mathrm{cov}}(\varphi_1,F,U)$.

By {prf:ref}`lem-compact-sets-of-times` for the set $K=[0,1]$ there is an entourage $V$ with $V\subseteq U^\varphi_1$. Let $t\geq1$, and let
$n$ be the least integer with $n\geq t$. By {prf:ref}`prop-flow-dynamical-entourages`(3) we have
$V^{\varphi_1}_n\subseteq U^\varphi_n\subseteq U^\varphi_t$, and so

$$
\frac1t\log\mathrm{cov}_t(\varphi,F,U)\leq\frac nt\cdot\frac1n\log\mathrm{cov}_n(\varphi_1,F,V).
$$

Hence the upper limit of the left-hand side is at most $h_{\mathrm{cov}}(\varphi_1,F,V)\leq h(\varphi_1,F)$. For the lower limit it is
enough to let $t$ run through the integers, and we get the bound $h^-_{\mathrm{cov}}(\varphi_1,F,V)\leq h^-(\varphi_1,F)$. Take the suprema
over $U$ in both estimates.
:::

The numbers $\mathrm{cov}_t(\varphi,F,U)$ do not decrease if $U$ becomes smaller. So for a pseudometric $d$ with the uniformity of $X$ it is
enough to take the entourages $\{(x,y):d(x,y)\leq\varepsilon\}$ and to let $\varepsilon$ tend to $0$. Then $\mathrm{cov}_t(\varphi,F,U)$ is
the least number of points such that every point of $F$ has a distance of at most $\varepsilon$ from one of them for the pseudometric
$\max_{0\leq s\leq t}d(\varphi_s(x),\varphi_s(y))$.

Two points of the same orbit run through the same path with a fixed difference in time. So they do not separate at an exponential rate, and
on a compact piece of an orbit every time map has the entropy $0$.

:::{prf:theorem} Entropy on orbit segments
:label: thm-entropy-of-orbit-segments

Let $\varphi$ be a flow of a commutative topological monoid $T$ on a compact uniform space $X$, let $K\subseteq T$ be nonempty and compact,
and let $x\in X$ and $t\in T$. Then the entropy of $\varphi_t$ on the set $\{\varphi_u(x):u\in K\}$ is $0$.
:::

:::{prf:proof}
Let $U$ be an entourage. By {prf:ref}`prop-uniform-convergence-of-time-maps` every $v\in K$ has a neighbourhood $N_v$ in $T$ with
$(\varphi_v(z),\varphi_u(z))\in U^{-1}$ for all $u\in N_v$ and $z\in X$. Since $K$ is compact, there are $v_1,\dots,v_p\in K$ such that
$N_{v_1},\dots,N_{v_p}$ cover $K$. Let $u\in K$, and choose $i$ with $u\in N_{v_i}$. For $k\in\mathbb{N}$ let $z=(\varphi_t)^k(x)$. Since
$T$ is commutative, all time maps commute ({prf:ref}`prop-time-maps`(2)). So

$$
\bigl((\varphi_t)^k(\varphi_u(x)),(\varphi_t)^k(\varphi_{v_i}(x))\bigr)=(\varphi_u(z),\varphi_{v_i}(z))\in U .
$$

Hence the points $\varphi_{v_1}(x),\dots,\varphi_{v_p}(x)$ form a $(U,n)$-dynamical cover of $\{\varphi_u(x):u\in K\}$ for $\varphi_t$ and
for every $n$. So the numbers of the minimal dynamical covers are at most $p$, and the claim follows from
{prf:ref}`prop-entropy-of-bounded-covers`.
:::

For example, let $\varphi$ be a flow of $\mathbb{R}$ on a compact uniform space, and let $\varphi_p(x)=x$ for some $p>0$. Then the orbit of
$x$ is $\{\varphi_u(x):0\leq u\leq p\}$, and all time maps have the entropy $0$ on it.

% history

The rules for iterates and products go back to the paper of 1965 in which Adler, Konheim, and McAndrew introduced topological entropy, for
continuous maps of compact spaces. It has the power rule, the equality of the entropies of a homeomorphism and of its inverse, and the rule
for all integer powers of a homeomorphism (Property 11, p. 310, and Theorem 2 with its corollary, pp. 311–312 of
{cite}`AdlerKonheimMcAndrew1965`). It also states the sum formula for products (Theorem 3, p. 312 of {cite}`AdlerKonheimMcAndrew1965`).
Goodwyn remarked in 1971 that one half of the proof uses an equation for the numbers of sets in products of open covers that does not hold
in general, and proved the formula for continuous maps of compact Hausdorff spaces (p. 445 and Theorem 2 of {cite}`Goodwyn1971`), and for
arbitrary families of such maps (Theorem 3, p. 450 of {cite}`Goodwyn1971`).

For maps of metric spaces that need not be compact Bowen and Walters mean by the entropy the Bowen entropy, the supremum of the entropies on
the compact subsets ({prf:ref}`prop-entropy-metric`). In 1971 Bowen proved the power rule for the Bowen entropy of uniformly continuous maps
of metric spaces (Proposition 4, p. 403 of {cite}`Bowen1971`). Hood gave a shorter proof of the product formula for compact Hausdorff spaces
in 1974, by means of uniformities and with limits in place of upper limits. Hood also reports a remark of Walters: since upper limits are
not additive, Bowen's proof of the product formula for the Bowen entropy of uniformly continuous maps of metric spaces has a gap (p. 635 of
{cite}`Hood1974`). Walters's book proves that the Bowen entropy of a product of two uniformly continuous maps of metric spaces is at most
the sum of the two Bowen entropies, with equality if one of the two spaces is compact. The proof takes an upper limit for one map and a
lower limit for the other one, as the proof of {prf:ref}`thm-entropy-of-products` does. The book mentions examples of Hulse, translations of
the real line with special metrics, for which the Bowen entropy of the product is less than the sum, and it notes that for the usual metric
of $\mathbb{R}$ the maps $x\mapsto2x$ and $x\mapsto\frac x2$ have different Bowen entropies (Theorem 7.10, pp. 174–176, and Remark 16, p.
176 of {cite}`Walters1982`).

Adler, Konheim, and McAndrew asked about continuous maps of a product of two compact spaces that map every fibre over the first factor
homeomorphically onto itself: is the entropy the largest entropy on a fibre (Conjecture 5, pp. 318–319 of {cite}`AdlerKonheimMcAndrew1965`)?
Dinaburg proved in 1970, for homeomorphisms of compact metric spaces of finite dimension, that it is the supremum of these entropies
(Corollary 3, p. 21 of {cite}`Dinaburg1970`). Bowen obtained this in 1971 for all continuous maps $S$ of a compact metric space with
$\varphi\circ S=\varphi$ for a continuous map $\varphi$ to a compact metric space, from the inequality of {prf:ref}`thm-entropy-and-fibres`,
which Bowen proved for continuous maps of compact metric spaces and surjective $\varphi$ (Theorem 17 and Corollary 18, pp. 409–410 of
{cite}`Bowen1971`). The paper says that R. Ellis and H. Keynes helped to formulate the theorem and that Keynes had treated isometric
extensions before {cite:p}`Keynes1970`, (p. 410 of {cite}`Bowen1971`); we have not seen the paper of Keynes. The proof on this page is
Bowen's, with entourages in place of distances and with covers in place of separated sets.

For flows on compact spaces the equation $h(\varphi_t)=|t|\,h(\varphi_1)$ was another conjecture of Adler, Konheim, and McAndrew, who knew
it for rational $t$ (Conjecture 4, p. 318 of {cite}`AdlerKonheimMcAndrew1965`). The corresponding formula for the entropy of measurable
flows that preserve a probability measure, on a Lebesgue space, is due to Abramov, in 1959 {cite:p}`Abramov1959`, as Ito reports in 1971 (p.
1 of {cite}`Ito1971`). For the topological entropy the equation was proved by Ito in 1969 {cite:p}`Ito1969`, as Ohno reports in a paper on
flows on compact metric spaces (Section 3, Remark, p. 293 of {cite}`Ohno1980`). We have not seen Abramov's note and Ito's note of 1969.
Dinaburg deduced the equation in 1970 for compact metric spaces of finite dimension from the variational principle, and wrote that Stepin
had proved it before, without publishing the proof (Corollary 2, p. 21 of {cite}`Dinaburg1970`). In 1971 Dinaburg proved it for flows on all
compact metric spaces, as a corollary of the formula for the entropy by the distances of orbits during time intervals (Theorem 1.3 and
Corollary 1.4, pp. 345–346 of {cite}`Dinaburg1971`). This formula is {prf:ref}`thm-entropy-of-flows-in-continuous-time` for compact metric
spaces and $F=X$. In the same year Bowen published the short proof that is followed here, for the Bowen entropy, for $t>0$, and for
semiflows of maps of a metric space that are uniformly equicontinuous on bounded intervals of time (Proposition 21, p. 413 of
{cite}`Bowen1971`).

That the entropy of the time maps is $0$ on a compact piece of an orbit was used by Bowen in 1972 for flows on compact metric spaces, in the
proof that the time maps of certain flows are entropy-expansive (Example 1.6, pp. 325–326 of {cite}`Bowen1972EntropyExpansive`). The rules
for iterates, inverses, products of two maps, and time maps on arbitrary subsets of uniform spaces are stated in the form that they have in
Tau Ceti.

% formalisation-note

The formalisation links on this page point to Tau Ceti, in the directory `TauCeti/Dynamics` (by the Tau Ceti contributors; the author named
in the headers of `Iterate.lean`, `Inverse.lean`, `Prod.lean`, `Semiconj.lean`, and `Flow.lean` is Claude). It builds on the definition of
the topological entropy in Mathlib, in the directory `Mathlib/Dynamics/TopologicalEntropy` (by Damien Thomine and Pietro Monticone), which
has the results on factors that are on [](#sec-topological-entropy), but none on iterates, inverses, products, or flows. In Tau Ceti
iterates are in `TopologicalEntropy/Iterate.lean` and `TopologicalEntropy/DynamicalEntourage.lean`, inverses in
`TopologicalEntropy/Inverse.lean`, products of two maps in `TopologicalEntropy/Prod.lean`, nets of factors in
`TopologicalEntropy/Semiconj.lean`, flows and their dynamical entourages in `TopologicalEntropy/Flow.lean`, and orbit segments in
`Entropy/FlowOrbitSegment.lean`. The flows of `TopologicalEntropy/Flow.lean` are flows of $\mathbb{R}$. The formulas in continuous time are
there for the topological pressure of a flow, in `Entropy/Pressure/Flow/Bowen.lean` and `Entropy/Pressure/Flow/LowerGrowth.lean`. The
potential $0$ gives the entropy on the whole space (`Entropy/Pressure/Flow.lean`), by dynamical nets in place of covers. The entropy of
integer powers, infinite products, the theorem on fibres and its corollary, the formulas in continuous time for covers and for subsets,
semiflows, and the examples are not in these files.
