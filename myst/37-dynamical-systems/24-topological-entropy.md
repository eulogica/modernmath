(sec-topological-entropy)=
# Topological entropy

The topological entropy of a map $T\colon X\to X$ measures the exponential rate at which the
number of orbit segments of length $n$ that can be told apart at a fixed resolution grows with
$n$. For continuous maps of compact spaces it can be defined through the numbers of sets in
minimal subcovers of open covers. For a homeomorphism $T$ of a compact metric space $(E,\rho)$,
it can be expressed through the metrics $\rho_n(x,y)=\max_{0\leq i<n}\rho(T^ix,T^iy)$: it is
$\lim_{\varepsilon\to0}\lim_{n\to\infty}H_n(\varepsilon)/n$, where $H_n(\varepsilon)$ is the
$\varepsilon$-entropy of $(E,\rho_n)$. For uniformly continuous maps of metric spaces, it is
defined by counting spanning sets and separated sets, and the same can be done in uniform
spaces, with uniform neighbourhoods in place of balls. This page works in uniform spaces, with
entourages in place of distances. It defines the entropy $h(T,F)$ of a map on an arbitrary
subset $F$ of the space, with values in $[-\infty,+\infty]$, so that the empty set has entropy
$-\infty$; the entropy of the restriction of $T$ to an invariant subset $F$ is then $h(T,F)$
({prf:ref}`cor-entropy-semiconjugacy`). The definitions by covers and by nets give the same
entropy ({prf:ref}`thm-entropy-nets`), the versions with an upper and a lower limit agree on
invariant subsets ({prf:ref}`thm-entropy-inf-sup`), the entropy of a subset is that of its
closure ({prf:ref}`thm-entropy-closure`), it does not increase under uniformly continuous
semiconjugacies ({prf:ref}`cor-entropy-semiconjugacy`), and on metric spaces it is the Bowen
entropy ({prf:ref}`prop-entropy-metric`).

On this page $\mathbb{N}=\{0,1,2,\dots\}$, $T^0$ is the identity, and $T^{k+1}=T\circ T^k$.
A *relation* on a set $X$ is a subset of $X\times X$. For relations $U$ and
$V$ on $X$, $U^{-1}=\{(y,x):(x,y)\in U\}$,
$U\circ V=\{(x,z):(x,y)\in U\text{ and }(y,z)\in V\text{ for some }y\in X\}$,
and $U(x)=\{y:(x,y)\in U\}$ for $x\in X$; $U$ is *reflexive* if it contains
the diagonal and *symmetric* if $U^{-1}=U$. Uniform spaces are as in
{prf:ref}`def-uniform-structure`; they are not assumed to be Hausdorff.
A subset $K$ of a topological space is *compact* if every cover of $K$ by
open sets has a finite subcover: unlike the other pages of this area
([](#sec-about-dynamical-systems)), this page assumes no separation
axiom for compact sets. Cardinalities are taken in $\mathbb{N}\cup\{\infty\}$,
with $\min\emptyset=\infty$; logarithms are taken in $[-\infty,+\infty]$, with
$\log 0=-\infty$ and $\log\infty=+\infty$, and $\frac1n(\pm\infty)=\pm\infty$ for
$n\geq1$.

(sec-dynamical-covers-nets)=
## Dynamical entourages, covers, and nets

:::{prf:definition} Dynamical entourage
:label: def-dynamical-entourage

Let $X$ be a set, $T\colon X\to X$ a map, $U$ a relation on $X$, and
$n\in\mathbb{N}$. The *dynamical entourage* of $T$, $U$, and $n$ is the relation
$$
U^T_n=\{(x,y)\in X\times X:(T^kx,T^ky)\in U\text{ for }0\leq k<n\}
=\bigcap_{k<n}(T^k\times T^k)^{-1}(U).
$$
Thus $U^T_0=X\times X$ and $U^T_1=U$: two points are $U^T_n$-close when their
orbits stay $U$-close up to time $n$.
:::

:::{prf:proposition}
:label: prop-dynamical-entourage

Let $X$ be a set, $T\colon X\to X$ a map, $U$ and $V$ relations on $X$, and
$m,n\in\mathbb{N}$.

1. If $U\subseteq V$ and $m\leq n$, then $U^T_n\subseteq V^T_m$.
2. $U^T_n\circ V^T_n\subseteq(U\circ V)^T_n$.
3. If $U$ is reflexive, so is $U^T_n$; if $U$ is symmetric, so is $U^T_n$.
4. If $X$ is a uniform space, $T$ is uniformly continuous, and $U$ is an
   entourage, then $U^T_n$ is an entourage.
5. Let $Y$ be a set, $S\colon X\to X$ and $R\colon Y\to Y$ maps, and
   $\varphi\colon X\to Y$ a map with $\varphi\circ S=R\circ\varphi$. For every
   relation $W$ on $Y$,
   $(\varphi\times\varphi)^{-1}(W^R_n)=\bigl((\varphi\times\varphi)^{-1}(W)\bigr)^S_n$.
:::

:::{prf:proof}
(1) If $(x,y)\in U^T_n$ and $k<m$, then $k<n$, so $(T^kx,T^ky)\in U\subseteq V$.
(2) If $(x,y)\in U^T_n$ and $(y,z)\in V^T_n$, then for $k<n$ we have
$(T^kx,T^ky)\in U$ and $(T^ky,T^kz)\in V$, so $(T^kx,T^kz)\in U\circ V$.
(3) If $U$ contains the diagonal, then $(T^kx,T^kx)\in U$ for all $k$ and $x$.
If $U$ is symmetric and $(x,y)\in U^T_n$, then $(T^ky,T^kx)\in U$ for $k<n$, so
$(y,x)\in U^T_n$.
(4) Each $T^k$ is uniformly continuous, as a composite of uniformly continuous
maps, so there is an entourage $V_k$ with $(T^kx,T^ky)\in U$ whenever
$(x,y)\in V_k$, that is, $V_k\subseteq(T^k\times T^k)^{-1}(U)$. As the entourages
form a filter ({prf:ref}`def-uniform-structure`), each
$(T^k\times T^k)^{-1}(U)$ is an entourage, and so is $U^T_n$, the intersection of
finitely many of them.
(5) By induction on $k$, $\varphi\circ S^k=R^k\circ\varphi$ for all $k$. Hence
$(x,x')\in(\varphi\times\varphi)^{-1}(W^R_n)$ if and only if
$(R^k\varphi(x),R^k\varphi(x'))=(\varphi(S^kx),\varphi(S^kx'))\in W$ for all $k<n$,
that is, if and only if $(S^kx,S^kx')\in(\varphi\times\varphi)^{-1}(W)$ for all
$k<n$.
:::

:::{prf:definition} Dynamical covers and nets
:label: def-dynamical-cover

Let $X$ be a set, $T\colon X\to X$ a map, $F\subseteq X$, $U$ a relation on $X$,
and $n\in\mathbb{N}$.

1. A set $s\subseteq X$ is a *$(U,n)$-dynamical cover* of $F$ if for every
   $x\in F$ there is $y\in s$ with $(x,y)\in U^T_n$. The *minimal cardinality
   of a dynamical cover* is
   $$
   \mathrm{cov}_n(T,F,U)=\min\{|s|:s\text{ is a finite }(U,n)\text{-dynamical cover of }F\}
   \in\mathbb{N}\cup\{\infty\}.
   $$
2. A set $s$ is a *$(U,n)$-dynamical net* in $F$ if $s\subseteq F$ and the
   sets $U^T_n(x)$, for $x\in s$, are pairwise disjoint. The *maximal
   cardinality of a dynamical net* is
   $$
   \mathrm{net}_n(T,F,U)=\sup\{|s|:s\text{ is a finite }(U,n)\text{-dynamical net in }F\}
   \in\mathbb{N}\cup\{\infty\}.
   $$
:::

:::{prf:proposition}
:label: prop-cover-numbers

Let $X$ be a set, $T\colon X\to X$ a map, $F,G\subseteq X$, $U,V$ relations on $X$,
and $m,n\in\mathbb{N}$.

1. If $m\leq n$, $F\subseteq G$, and $U\subseteq V$, then
   $\mathrm{cov}_m(T,F,V)\leq\mathrm{cov}_n(T,G,U)$ and
   $\mathrm{net}_m(T,F,V)\leq\mathrm{net}_n(T,G,U)$.
2. $\mathrm{cov}_n(T,F,U)=0$ if and only if $F=\emptyset$, and likewise for
   $\mathrm{net}_n(T,F,U)$. If $F\neq\emptyset$, then
   $\mathrm{cov}_0(T,F,U)=\mathrm{cov}_n(T,F,X\times X)=1$ and
   $\mathrm{net}_0(T,F,U)=\mathrm{net}_n(T,F,X\times X)=1$.
3. $\mathrm{cov}_n(T,F\cup G,U)\leq\mathrm{cov}_n(T,F,U)+\mathrm{cov}_n(T,G,U)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-dynamical-entourage` (1),
$U^T_n\subseteq V^T_m$. Hence a $(U,n)$-dynamical cover of $G$ is a
$(V,m)$-dynamical cover of $F$, which gives the first inequality. For the second,
let $s$ be a finite $(V,m)$-dynamical net in $F$. Then $s\subseteq G$, and the
sets $U^T_n(x)\subseteq V^T_m(x)$, for $x\in s$, are pairwise disjoint, so $s$ is
a $(U,n)$-dynamical net in $G$.
(2) The empty set is a dynamical cover of $F$ if and only if $F=\emptyset$, so
$\mathrm{cov}_n(T,F,U)=0$ exactly when $F=\emptyset$. If $F=\emptyset$, the only
dynamical net in $F$ is the empty set, so $\mathrm{net}_n(T,F,U)=0$; if
$F\neq\emptyset$, every singleton $\{x\}$ with $x\in F$ is a dynamical net in $F$,
so $\mathrm{net}_n(T,F,U)\geq1$. Suppose now that $F\neq\emptyset$ and that $n=0$
or $U=X\times X$. Then the dynamical entourage $U^T_n$ is $X\times X$, so every
singleton $\{x\}$ with $x\in F$ is a dynamical cover of $F$, and
$\mathrm{cov}_n(T,F,U)=1$; and any two of the sets $U^T_n(x)=X$ meet, so every
dynamical net has at most one element, and $\mathrm{net}_n(T,F,U)=1$.
(3) The union of a dynamical cover of $F$ and a dynamical cover of $G$ is a
dynamical cover of $F\cup G$.
:::

(sec-entropy-definition)=
## Definition by covers and by nets

:::{prf:definition} Topological entropy
:label: def-topological-entropy

Let $X$ be a set, $T\colon X\to X$ a map, $F\subseteq X$, and $U$ a relation on
$X$. The *cover entropy* of $U$ is
$$
h_{\mathrm{cov}}(T,F,U)=\limsup_{n\to\infty}\frac1n\log\mathrm{cov}_n(T,F,U),
$$
and $h^-_{\mathrm{cov}}(T,F,U)$ is the same expression with $\liminf$ in place of
$\limsup$. The *net entropies* $h_{\mathrm{net}}(T,F,U)$ and
$h^-_{\mathrm{net}}(T,F,U)$ are defined in the same way from
$\mathrm{net}_n(T,F,U)$. All four lie in $[-\infty,+\infty]$. If $X$ is a uniform
space, the *topological entropy* of $T$ on $F$ is
$$
h(T,F)=\sup\{h_{\mathrm{cov}}(T,F,U):U\text{ an entourage of }X\},
$$
and $h^-(T,F)$ is the supremum of the numbers $h^-_{\mathrm{cov}}(T,F,U)$ over the
entourages $U$. The *topological entropy* of $T$ is $h(T,X)$.
:::

:::{prf:proposition}
:label: prop-covers-nets

Let $X$ be a set, $T\colon X\to X$ a map, $F\subseteq X$, $U$ a relation on $X$,
and $n\in\mathbb{N}$.

1. If $s$ is a finite $(U,n)$-dynamical net in $F$ and $t$ a finite
   $(U,n)$-dynamical cover of $F$, then $|s|\leq|t|$. Hence
   $\mathrm{net}_n(T,F,U)\leq\mathrm{cov}_n(T,F,U)$.
2. If $U$ is reflexive and symmetric, then
   $\mathrm{cov}_n(T,F,U\circ U)\leq\mathrm{net}_n(T,F,U)$.
:::

:::{prf:proof}
(1) For $x\in s$ we have $x\in F$, so we may choose $g(x)\in t$ with
$(x,g(x))\in U^T_n$, that is, $g(x)\in U^T_n(x)$. As the sets $U^T_n(x)$, for
$x\in s$, are pairwise disjoint, $g$ is injective, and $|s|\leq|t|$. Taking the
supremum over $s$ and the minimum over $t$ gives the second statement (if $F$ has
no finite dynamical cover, the right-hand side is $\infty$).

(2) If $\mathrm{net}_n(T,F,U)=\infty$ there is nothing to prove. Otherwise the
cardinalities of the finite $(U,n)$-dynamical nets in $F$ are bounded, and the
empty set is one of these nets, so there is a finite $(U,n)$-dynamical net $s$ in
$F$ with $|s|=\mathrm{net}_n(T,F,U)$. We show that $s$ is a $(U\circ U,n)$-dynamical
cover of $F$, which proves the inequality. Let $x\in F$. If $x\in s$, then
$(x,x)\in(U\circ U)^T_n$, since $U\circ U$ is reflexive and
{prf:ref}`prop-dynamical-entourage` (3) applies. If $x\notin s$, then
$s\cup\{x\}$ is a subset of $F$ with more elements than $s$, so it is not a
$(U,n)$-dynamical net; since the sets $U^T_n(y)$, for $y\in s$, are pairwise
disjoint, there are $y\in s$ and $z\in X$ with $(x,z)\in U^T_n$ and
$(y,z)\in U^T_n$. By {prf:ref}`prop-dynamical-entourage` (3),
$(z,y)\in U^T_n$, so $(x,y)\in U^T_n\circ U^T_n\subseteq(U\circ U)^T_n$ by
{prf:ref}`prop-dynamical-entourage` (2).
:::

:::{prf:theorem} Topological entropy by nets
:label: thm-entropy-nets

Let $X$ be a uniform space, $T\colon X\to X$ a map, and $F\subseteq X$. Then

$$
h(T,F)=\sup_U h_{\mathrm{net}}(T,F,U)\quad\text{and}\quad
h^-(T,F)=\sup_U h^-_{\mathrm{net}}(T,F,U),
$$

where $U$ ranges over the entourages of $X$.
:::

:::{prf:proof}
By {prf:ref}`prop-covers-nets` (1),
$\mathrm{net}_n(T,F,U)\leq\mathrm{cov}_n(T,F,U)$ for all $n$, so
$h_{\mathrm{net}}(T,F,U)\leq h_{\mathrm{cov}}(T,F,U)\leq h(T,F)$ for every
entourage $U$. Conversely, let $U$ be an entourage. By
{prf:ref}`def-uniform-structure` there is an entourage $W$ with
$W\circ W\subseteq U$; then $V=W\cap W^{-1}$ is a symmetric entourage with
$V\circ V\subseteq U$, and $V$ is reflexive, as every entourage contains the
diagonal. By {prf:ref}`prop-cover-numbers` (1) and
{prf:ref}`prop-covers-nets` (2),
$$
\mathrm{cov}_n(T,F,U)\leq\mathrm{cov}_n(T,F,V\circ V)\leq\mathrm{net}_n(T,F,V)
$$
for all $n$, so $h_{\mathrm{cov}}(T,F,U)\leq h_{\mathrm{net}}(T,F,V)$, which is at
most the supremum on the right. The same argument with lower limits proves the
second equality.
:::

(sec-entropy-invariant-compact)=
## Invariant and compact sets

:::{prf:lemma}
:label: lem-cover-multiple

Let $X$ be a set, $T\colon X\to X$ a map, $F\subseteq X$ with $T(F)\subseteq F$,
$U$ a symmetric relation on $X$, and $m,n\in\mathbb{N}$. If $s$ is a finite
$(U,m)$-dynamical cover of $F$, then $F$ has a $(U\circ U,mn)$-dynamical cover $t$
with $|t|\leq|s|^n$. Hence
$\mathrm{cov}_{mn}(T,F,U\circ U)\leq\mathrm{cov}_m(T,F,U)^n$.
:::

:::{prf:proof}
For each sequence $\sigma=(\sigma_0,\dots,\sigma_{n-1})$ of elements of $s$, let
$A_\sigma$ be the set of $y\in X$ with $(T^{mj}y,\sigma_j)\in U^T_m$ for
$0\leq j<n$. Choose $z_\sigma\in A_\sigma$ for each $\sigma$ with
$A_\sigma\neq\emptyset$, and let $t$ be the set of these points; then
$|t|\leq|s|^n$. Let $y\in F$. As $T(F)\subseteq F$, each $T^{mj}y$ lies in $F$, so
there is $\sigma_j\in s$ with $(T^{mj}y,\sigma_j)\in U^T_m$; thus $y\in A_\sigma$
for $\sigma=(\sigma_0,\dots,\sigma_{n-1})$, and $z=z_\sigma$ satisfies
$(T^{mj}z,\sigma_j)\in U^T_m$ for $j<n$. Let $0\leq k<mn$. Then $m\geq1$, and
$k=mj+r$ with $0\leq j<n$ and $0\leq r<m$, so
$(T^ky,T^r\sigma_j)\in U$ and $(T^kz,T^r\sigma_j)\in U$. As $U$ is symmetric,
$(T^ky,T^kz)\in U\circ U$. Hence $(y,z)\in(U\circ U)^T_{mn}$, and $t$ is a
$(U\circ U,mn)$-dynamical cover of $F$. For the inequality, there is nothing to
prove if $\mathrm{cov}_m(T,F,U)=\infty$; otherwise apply the first statement to a
dynamical cover $s$ with $|s|=\mathrm{cov}_m(T,F,U)$.
:::

:::{prf:proposition}
:label: prop-entropy-upper-bound

Let $X$ be a set, $T\colon X\to X$ a map, $F\subseteq X$ with $T(F)\subseteq F$,
$U$ a symmetric relation on $X$, and $n\geq1$. Then
$$
h_{\mathrm{cov}}(T,F,U\circ U)\leq\frac1n\log\mathrm{cov}_n(T,F,U).
$$
Consequently $h_{\mathrm{cov}}(T,F,U\circ U)\leq h^-_{\mathrm{cov}}(T,F,U)$.
:::

:::{prf:proof}
Let $c=\mathrm{cov}_n(T,F,U)$. If $c=\infty$ there is nothing to prove. If $c=0$,
then $F=\emptyset$ by {prf:ref}`prop-cover-numbers` (2), so
$\mathrm{cov}_k(T,F,U\circ U)=0$ for all $k$ and both sides are $-\infty$.
Suppose $1\leq c<\infty$, and let $k\geq1$. Let $j$ be the least integer with
$k\leq jn$, so that $jn<k+n$. By {prf:ref}`prop-cover-numbers` (1) and
{prf:ref}`lem-cover-multiple`,
$\mathrm{cov}_k(T,F,U\circ U)\leq\mathrm{cov}_{jn}(T,F,U\circ U)\leq c^j$, so
$$
\frac1k\log\mathrm{cov}_k(T,F,U\circ U)\leq\frac jk\log c\leq\frac{k+n}{kn}\log c,
$$
as $\log c\geq0$. The right-hand side tends to $\frac1n\log c$ as $k\to\infty$,
which gives the inequality. As it holds for every $n\geq1$, taking the lower limit
over $n$ gives the last statement.
:::

:::{prf:theorem} Lower and upper entropy of invariant sets
:label: thm-entropy-inf-sup

Let $X$ be a uniform space, $T\colon X\to X$ a map, and $F\subseteq X$ with
$T(F)\subseteq F$. Then $h^-(T,F)=h(T,F)$.
:::

:::{prf:proof}
As $h^-_{\mathrm{cov}}(T,F,U)\leq h_{\mathrm{cov}}(T,F,U)$ for every $U$,
$h^-(T,F)\leq h(T,F)$. Conversely, let $U$ be an entourage, and let $V$ be a
symmetric entourage with $V\circ V\subseteq U$ (take
$V=W\cap W^{-1}$, where $W$ is an entourage with $W\circ W\subseteq U$
({prf:ref}`def-uniform-structure`)).
By {prf:ref}`prop-cover-numbers` (1) and
{prf:ref}`prop-entropy-upper-bound`,
$$
h_{\mathrm{cov}}(T,F,U)\leq h_{\mathrm{cov}}(T,F,V\circ V)\leq
h^-_{\mathrm{cov}}(T,F,V)\leq h^-(T,F).
$$
Taking the supremum over $U$ gives $h(T,F)\leq h^-(T,F)$.
:::

:::{prf:proposition}
:label: prop-entropy-compact

Let $X$ be a uniform space, $T\colon X\to X$ a map, $F\subseteq X$ compact, $U$
an entourage of $X$, and $n\in\mathbb{N}$.

1. If $T$ is uniformly continuous, then $\mathrm{cov}_n(T,F,U)<\infty$.
2. If $T(F)\subseteq F$, then $\mathrm{cov}_n(T,F,U)<\infty$ and
   $h_{\mathrm{cov}}(T,F,U)<\infty$.
:::

:::{prf:proof}
We first show: if $V$ is a symmetric entourage such that $V^T_n$ is an entourage,
then $F$ has a finite $(V,n)$-dynamical cover. For each $x\in F$ the set
$V^T_n(x)$ is a neighbourhood of $x$ ({prf:ref}`def-uniform-structure`), so
it contains an open set $O_x$ containing $x$. By compactness,
$F\subseteq O_{x_1}\cup\dots\cup O_{x_r}$ for some $x_1,\dots,x_r\in F$. For $y\in F$
there is $i$ with $(x_i,y)\in V^T_n$, hence $(y,x_i)\in V^T_n$ by
{prf:ref}`prop-dynamical-entourage` (3). So $\{x_1,\dots,x_r\}$ is a
$(V,n)$-dynamical cover of $F$.

(1) $V=U\cap U^{-1}$ is a symmetric entourage contained in $U$, and $V^T_n$ is an
entourage by {prf:ref}`prop-dynamical-entourage` (4). By the first
paragraph, $F$ has a finite $(V,n)$-dynamical cover, which is a
$(U,n)$-dynamical cover by {prf:ref}`prop-dynamical-entourage` (1).

(2) Let $V$ be a symmetric entourage with $V\circ V\subseteq U$ (take
$V=W\cap W^{-1}$, where $W$ is an entourage with $W\circ W\subseteq U$
({prf:ref}`def-uniform-structure`)).
As $V^T_1=V$, the first paragraph gives a
finite $(V,1)$-dynamical cover $s$ of $F$. By {prf:ref}`lem-cover-multiple`, $F$
has a $(V\circ V,n)$-dynamical cover with at most $|s|^n$ elements, which is a
$(U,n)$-dynamical cover by {prf:ref}`prop-dynamical-entourage` (1). By
{prf:ref}`prop-cover-numbers` (1) and
{prf:ref}`prop-entropy-upper-bound` with $n=1$,
$h_{\mathrm{cov}}(T,F,U)\leq h_{\mathrm{cov}}(T,F,V\circ V)\leq\log|s|<\infty$.
:::

:::{prf:proposition}
:label: prop-entropy-basic

Let $X$ be a uniform space, $T\colon X\to X$ a map, and $F,G\subseteq X$.

1. $h(T,\emptyset)=h^-(T,\emptyset)=-\infty$, and
   $h(T,F)\geq h^-(T,F)\geq0$ if $F\neq\emptyset$.
2. If $F\subseteq G$, then $h(T,F)\leq h(T,G)$ and $h^-(T,F)\leq h^-(T,G)$.
3. $h(T,F\cup G)=\max\{h(T,F),h(T,G)\}$. Hence
   $h(T,F_1\cup\dots\cup F_r)=\max_{i\leq r}h(T,F_i)$ for all
   $F_1,\dots,F_r\subseteq X$, the maximum of no numbers being $-\infty$.
4. If $\mathcal{B}$ is a fundamental system of entourages of $X$ (a set of
   entourages such that every entourage contains a member of $\mathcal{B}$), then
   $h(T,F)=\sup_{U\in\mathcal{B}}h_{\mathrm{cov}}(T,F,U)$ and
   $h^-(T,F)=\sup_{U\in\mathcal{B}}h^-_{\mathrm{cov}}(T,F,U)$.
5. Let $\mathcal{U}$ and $\mathcal{U}'$ be uniformities on $X$ such that every
   entourage of $\mathcal{U}'$ is an entourage of $\mathcal{U}$. Then the
   topological entropy of $T$ on $F$ for $\mathcal{U}'$ is at most that for
   $\mathcal{U}$, and likewise for $h^-$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-cover-numbers` (2), $\mathrm{cov}_n(T,\emptyset,U)=0$
for all $n$ and $U$, so every $h_{\mathrm{cov}}(T,\emptyset,U)$ and
$h^-_{\mathrm{cov}}(T,\emptyset,U)$ is $-\infty$, and so are their suprema. If
$F\neq\emptyset$, then $\mathrm{cov}_n(T,F,U)\geq1$, so
$h^-_{\mathrm{cov}}(T,F,U)\geq0$ for every entourage $U$, and
$h^-(T,F)\geq0$; and $h^-(T,F)\leq h(T,F)$ since a lower limit is at most the
upper limit.
(2) By {prf:ref}`prop-cover-numbers` (1),
$\mathrm{cov}_n(T,F,U)\leq\mathrm{cov}_n(T,G,U)$ for all $n$ and $U$.
(3) By (2), the right-hand side is at most the left. Conversely, let $U$ be an
entourage and $n\geq1$. By {prf:ref}`prop-cover-numbers` (3),
$\mathrm{cov}_n(T,F\cup G,U)\leq2\max\{\mathrm{cov}_n(T,F,U),\mathrm{cov}_n(T,G,U)\}$,
so
$$
\frac1n\log\mathrm{cov}_n(T,F\cup G,U)\leq\frac{\log2}n+
\max\Bigl\{\frac1n\log\mathrm{cov}_n(T,F,U),\frac1n\log\mathrm{cov}_n(T,G,U)\Bigr\}.
$$
The upper limit of a maximum of two sequences is the maximum of their upper
limits, and $\frac{\log 2}n\to0$, so
$h_{\mathrm{cov}}(T,F\cup G,U)\leq\max\{h_{\mathrm{cov}}(T,F,U),h_{\mathrm{cov}}(T,G,U)\}
\leq\max\{h(T,F),h(T,G)\}$. Taking the supremum over $U$ proves the equality.
The statement for finite unions follows by induction on $r$, the case $r=0$ being
$h(T,\emptyset)=-\infty$.
(4) The suprema over $\mathcal{B}$ are at most those over all entourages.
Conversely, every entourage $U$ contains some $V\in\mathcal{B}$, and
$h_{\mathrm{cov}}(T,F,U)\leq h_{\mathrm{cov}}(T,F,V)$ and
$h^-_{\mathrm{cov}}(T,F,U)\leq h^-_{\mathrm{cov}}(T,F,V)$ by
{prf:ref}`prop-cover-numbers` (1).
(5) The supremum defining the entropy for $\mathcal{U}'$ is taken over a subset of
the entourages over which that for $\mathcal{U}$ is taken.
:::

:::{prf:theorem} Entropy of the closure
:label: thm-entropy-closure

Let $X$ be a uniform space, $T\colon X\to X$ a continuous map, and $F\subseteq X$.
Then $h(T,\overline F)=h(T,F)$ and $h^-(T,\overline F)=h^-(T,F)$.
:::

:::{prf:proof}
By {prf:ref}`prop-entropy-basic` (2), $h(T,F)\leq h(T,\overline F)$ and
$h^-(T,F)\leq h^-(T,\overline F)$. Conversely, let $U$ be an entourage, and let
$V$ be an entourage with $V\circ V\subseteq U$
({prf:ref}`def-uniform-structure`). We show that every
$(V,n)$-dynamical cover $s$ of $F$ is a $(U,n)$-dynamical cover of $\overline F$.
Let $x\in\overline F$. The set
$V^T_n(x)=\bigcap_{k<n}(T^k)^{-1}\bigl(V(T^kx)\bigr)$ is a neighbourhood of $x$,
since each $V(T^kx)$ is a neighbourhood of $T^kx$
({prf:ref}`def-uniform-structure`) and each $T^k$ is continuous. So it meets
$F$: there is $y\in F$ with $(x,y)\in V^T_n$. There is $z\in s$ with
$(y,z)\in V^T_n$, so
$(x,z)\in V^T_n\circ V^T_n\subseteq(V\circ V)^T_n\subseteq U^T_n$ by
{prf:ref}`prop-dynamical-entourage` (2) and (1). Hence
$\mathrm{cov}_n(T,\overline F,U)\leq\mathrm{cov}_n(T,F,V)$ for all $n$, and
$h_{\mathrm{cov}}(T,\overline F,U)\leq h_{\mathrm{cov}}(T,F,V)\leq h(T,F)$; likewise
$h^-_{\mathrm{cov}}(T,\overline F,U)\leq h^-(T,F)$. Taking the supremum over $U$
completes the proof.
:::

(sec-entropy-semiconjugacy)=
## Semiconjugacies and metric spaces

:::{prf:theorem} Entropy and semiconjugacies
:label: thm-entropy-semiconjugacy

Let $X$ be a set, $Y$ a uniform space, $S\colon X\to X$ and $R\colon Y\to Y$
maps, $\varphi\colon X\to Y$ a map with $\varphi\circ S=R\circ\varphi$, and
$F\subseteq X$. Give $X$ the *inverse image* of the uniformity of $Y$ under
$\varphi$, whose entourages are the subsets of $X\times X$ that contain
$(\varphi\times\varphi)^{-1}(V)$ for some entourage $V$ of $Y$. Then
$h(R,\varphi(F))=h(S,F)$ and $h^-(R,\varphi(F))=h^-(S,F)$.
:::

:::{prf:proof}
Write $\Phi(V)=(\varphi\times\varphi)^{-1}(V)$ for relations $V$ on $Y$. The sets
described form a uniformity ({prf:ref}`def-uniform-structure`): they form a
filter, since $\Phi(V)\cap\Phi(V')=\Phi(V\cap V')$; each contains the diagonal,
since every entourage of $Y$ does; the inverse of a set containing $\Phi(V)$
contains $\Phi(V)^{-1}=\Phi(V^{-1})$; and if $W$ is an entourage of $Y$ with
$W\circ W\subseteq V$, then $\Phi(W)\circ\Phi(W)\subseteq\Phi(W\circ W)\subseteq\Phi(V)$.
Let $n\in\mathbb{N}$.

First, if $s$ is a $(\Phi(V),n)$-dynamical cover of $F$ for $S$, then $\varphi(s)$
is a $(V,n)$-dynamical cover of $\varphi(F)$ for $R$: for $x\in F$ there is $y\in s$
with $(x,y)\in\Phi(V)^S_n=\Phi(V^R_n)$
({prf:ref}`prop-dynamical-entourage` (5)), that is,
$(\varphi(x),\varphi(y))\in V^R_n$. Hence
$\mathrm{cov}_n(R,\varphi(F),V)\leq\mathrm{cov}_n(S,F,\Phi(V))$.

Second, if $V$ is symmetric and $t$ is a finite $(V,n)$-dynamical cover of
$\varphi(F)$ for $R$, then $F$ has a $(\Phi(V\circ V),n)$-dynamical cover for $S$
with at most $|t|$ elements. Indeed, let $t'$ be the set of $w\in t$ for which
some $x\in F$ satisfies $(\varphi(x),w)\in V^R_n$, and choose such an $x_w$ for
each $w\in t'$. Let $x\in F$. There is $w\in t$ with $(\varphi(x),w)\in V^R_n$, so
$w\in t'$, and $(w,\varphi(x_w))\in V^R_n$ by
{prf:ref}`prop-dynamical-entourage` (3). Hence
$(\varphi(x),\varphi(x_w))\in V^R_n\circ V^R_n\subseteq(V\circ V)^R_n$, that is,
$(x,x_w)\in\Phi((V\circ V)^R_n)=\Phi(V\circ V)^S_n$, by
{prf:ref}`prop-dynamical-entourage` (2) and (5). So
$\{x_w:w\in t'\}$ is the required cover. Hence
$\mathrm{cov}_n(S,F,\Phi(V\circ V))\leq\mathrm{cov}_n(R,\varphi(F),V)$ (if
$\varphi(F)$ has no finite dynamical cover, the right-hand side is $\infty$).

Now let $V$ be an entourage of $Y$. By the first step,
$h_{\mathrm{cov}}(R,\varphi(F),V)\leq h_{\mathrm{cov}}(S,F,\Phi(V))\leq h(S,F)$, as
$\Phi(V)$ is an entourage of $X$; so $h(R,\varphi(F))\leq h(S,F)$. Conversely, let
$U$ be an entourage of $X$, containing $\Phi(V)$ for an entourage $V$ of $Y$, and
let $W$ be a symmetric entourage of $Y$ with $W\circ W\subseteq V$ (take $W=W'\cap W'^{-1}$, where $W'$ is an
entourage of $Y$ with $W'\circ W'\subseteq V$ ({prf:ref}`def-uniform-structure`)). Then $\Phi(W\circ W)\subseteq U$, and by
{prf:ref}`prop-cover-numbers` (1) and the second step,
$h_{\mathrm{cov}}(S,F,U)\leq h_{\mathrm{cov}}(S,F,\Phi(W\circ W))\leq
h_{\mathrm{cov}}(R,\varphi(F),W)\leq h(R,\varphi(F))$; so
$h(S,F)\leq h(R,\varphi(F))$. The same argument with lower limits proves the
equality for $h^-$.
:::

:::{prf:corollary}
:label: cor-entropy-semiconjugacy

1. Let $X$ and $Y$ be uniform spaces, $S\colon X\to X$ and $R\colon Y\to Y$
   maps, and $\varphi\colon X\to Y$ a uniformly continuous map with
   $\varphi\circ S=R\circ\varphi$. For every $F\subseteq X$,
   $h(R,\varphi(F))\leq h(S,F)$ and $h^-(R,\varphi(F))\leq h^-(S,F)$.
2. Let $X$ be a uniform space, $T\colon X\to X$ a map, and $F\subseteq G\subseteq X$
   with $T(G)\subseteq G$. Give $G$ the uniformity induced by that of $X$, whose
   entourages are the sets $U\cap(G\times G)$ for entourages $U$ of $X$, and let
   $T|_G\colon G\to G$ be the restriction of $T$. Then $h(T|_G,F)=h(T,F)$ and
   $h^-(T|_G,F)=h^-(T,F)$. In particular, if $T(F)\subseteq F$, then the topological
   entropy of $T|_F$ is $h(T,F)$.

:::

:::{prf:proof}
(1) As $\varphi$ is uniformly continuous, for every entourage $V$ of $Y$ the set
$(\varphi\times\varphi)^{-1}(V)$ contains an entourage of $X$, so it is one; hence
every entourage of the inverse image of the uniformity of $Y$ under $\varphi$ is
an entourage of $X$. By {prf:ref}`thm-entropy-semiconjugacy` and
{prf:ref}`prop-entropy-basic` (5), $h(R,\varphi(F))$, which is the entropy
of $S$ on $F$ for that inverse image, is at most $h(S,F)$; likewise for $h^-$.
(2) Let $\iota\colon G\to X$ be the inclusion. Then $\iota\circ T|_G=T\circ\iota$,
and the uniformity induced on $G$ is the inverse image of that of $X$ under
$\iota$: the sets $U\cap(G\times G)=(\iota\times\iota)^{-1}(U)$ are among its
entourages, and every subset $W$ of $G\times G$ that contains
$U\cap(G\times G)$ equals $(U\cup W)\cap(G\times G)$, where $U\cup W$ is an
entourage of $X$. {prf:ref}`thm-entropy-semiconjugacy`, applied to $\iota$ and
to $F$ as a subset of $G$, gives $h(T,F)=h(T|_G,F)$, and likewise for $h^-$. The
last statement is the case $G=F$, since the topological entropy of $T|_F$ is
$h(T|_F,F)$.
:::

:::{prf:proposition} The Bowen entropy
:label: prop-entropy-metric

Let $(X,d)$ be a metric space, with the uniformity whose entourages are the sets
that contain $U_\varepsilon=\{(x,y):d(x,y)<\varepsilon\}$ for some $\varepsilon>0$
(a uniformity, as $U_{\varepsilon/2}\circ U_{\varepsilon/2}\subseteq U_\varepsilon$ by the
triangle inequality);
let $T\colon X\to X$ be uniformly continuous and $K\subseteq X$ compact and
nonempty. A set $E\subseteq X$
*$(n,\varepsilon)$-spans* $K$ if for every $x\in K$ there is $y\in E$ with
$d(T^jx,T^jy)\leq\varepsilon$ for $0\leq j<n$; $r_n(\varepsilon,K)$ is the smallest
cardinality of a set that $(n,\varepsilon)$-spans $K$,
$\bar r(\varepsilon,K)=\limsup_{n\to\infty}\frac1n\log r_n(\varepsilon,K)$, and
$h_d(T,K)=\lim_{\varepsilon\to0}\bar r(\varepsilon,K)$. Then $h(T,K)=h_d(T,K)$. The *Bowen entropy*
$h_d(T)$ of $T$ is the supremum of $h_d(T,K)$ over the compact sets $K\subseteq X$. If $X$ is
compact, it is $h(T,X)$.
:::

:::{prf:proof}
Let $\varepsilon>0$ and $n\in\mathbb{N}$. A finite $(U_\varepsilon,n)$-dynamical
cover of $K$ $(n,\varepsilon)$-spans $K$, so
$r_n(\varepsilon,K)\leq\mathrm{cov}_n(T,K,U_\varepsilon)$ (if $K$ has no finite
dynamical cover, the right-hand side is $\infty$). A set that
$(n,\varepsilon/2)$-spans $K$ is a $(U_\varepsilon,n)$-dynamical cover of $K$,
since $\varepsilon/2<\varepsilon$; so
$\mathrm{cov}_n(T,K,U_\varepsilon)\leq r_n(\varepsilon/2,K)$ (if $r_n(\varepsilon/2,K)$
is infinite, there is nothing to prove). All these numbers are at least $1$, as
$K\neq\emptyset$. Taking logarithms, dividing by $n$, and passing to the upper
limit,
$$
\bar r(\varepsilon,K)\leq h_{\mathrm{cov}}(T,K,U_\varepsilon)\leq\bar r(\varepsilon/2,K).
$$
The sets $U_\varepsilon$ form a fundamental system of entourages, and
$h_{\mathrm{cov}}(T,K,U_\varepsilon)$ does not decrease as $\varepsilon$ decreases,
by {prf:ref}`prop-cover-numbers` (1); so, by
{prf:ref}`prop-entropy-basic` (4),
$h(T,K)=\sup_{\varepsilon>0}h_{\mathrm{cov}}(T,K,U_\varepsilon)=
\lim_{\varepsilon\to0}h_{\mathrm{cov}}(T,K,U_\varepsilon)$. Letting
$\varepsilon\to0$ in the inequalities above gives $h_d(T,K)\leq h(T,K)\leq h_d(T,K)$.
If $X$ is compact, the Bowen entropy of $T$ is $h_d(T)=h_d(T,X)$, which is $h(T,X)$.
:::

{prf:ref}`thm-entropy-by-spanning-and-separated-sets` extends the formula $h(T,K)=h_d(T,K)$ to arbitrary maps and arbitrary subsets of
pseudometric spaces, by spanning and by separated sets. On a compact space the topological entropy can also be computed by open covers
({prf:ref}`thm-entropy-by-open-covers`). If $X$ is not totally bounded, then $h(T,X)=+\infty$ for every map $T$
({prf:ref}`prop-entropy-on-sets-that-are-not-totally-bounded`), but $h_d(T)$ can be finite: for the identity map of $\mathbb{R}$ it is $0$.

% history

Topological entropy was introduced in 1965 by Adler, Konheim, and McAndrew, as an invariant of continuous maps of compact spaces, defined
through minimal subcovers of open covers (Introduction and Section 1 of {cite}`AdlerKonheimMcAndrew1965`). The model was the entropy of
measure-preserving transformations, which goes back to a note of Kolmogorov of 1958 {cite:p}`Kolmogorov1958`. This entropy is the subject of
[](#sec-kolmogorov-sinai-entropy). Dinaburg gave in 1970 the expression through the metrics $\rho_n$, for homeomorphisms of compact metric
spaces, and credits to Kolmogorov, who had not published it, the idea of relating topological entropy to the growth of $H_n(\varepsilon)$
(Theorem 1 of {cite}`Dinaburg1970`).

The definition by spanning sets and separated sets was given by Bowen in 1971, for uniformly
continuous maps of metric spaces that need not be compact (Section 1 of {cite}`Bowen1971`).
Bowen notes that on compact metric spaces it agrees with the entropy of Adler, Konheim, and
McAndrew (pp. 401 and 403 of {cite}`Bowen1971`). Hood observed in 1974 that this approach
carries over to uniform spaces, with uniform neighbourhoods in place of balls (Section 2 and
Definition 2 of {cite}`Hood1974`).

Several statements of the section have their models in these papers. {prf:ref}`thm-entropy-nets`
corresponds to the comparison of spanning and separated sets in metric spaces (Lemma 1 of
{cite}`Bowen1971`) and in uniform spaces (Lemma 1 of {cite}`Hood1974`). Part (3) of
{prf:ref}`prop-entropy-basic` corresponds to Theorem 4 of {cite}`AdlerKonheimMcAndrew1965`, for
a compact space that is the union of two closed sets mapped into themselves. The first part of
{prf:ref}`cor-entropy-semiconjugacy` corresponds to Theorem 5 of
{cite}`AdlerKonheimMcAndrew1965`, for a quotient of a compact space, and to Theorem 5 of
{cite}`Hood1974`, for a quotient of a uniform space whose quotient map is compact-covering.

% formalisation-note

Mathlib also treats topological entropy in uniform spaces, with entourages in place of
distances.
