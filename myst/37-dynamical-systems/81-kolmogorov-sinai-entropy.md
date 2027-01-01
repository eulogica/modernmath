(sec-kolmogorov-sinai-entropy)=
# Kolmogorov–Sinai entropy

The Kolmogorov–Sinai entropy of a map that preserves a probability measure is the supremum of the mean information per step that is gained
by observing in which set of a finite partition the moving point lies. It is a number in $[0,\infty]$, and it is the same for maps that are
isomorphic modulo null sets. For example, the rotations of a circle have the entropy $0$: if one has observed for a long time in which half
of the circle the point lies, then the next observations bring almost nothing new. The map that multiplies the angles by an integer $k\geq2$
has the entropy $\log k$, because each step can reveal one new digit of the angle to the base $k$. So the maps for different numbers $k$ are
not isomorphic modulo null sets, and none of them is isomorphic to a rotation.

This page contains, as its main results, the theorem that the mean entropy of the iterated partitions converges
({prf:ref}`thm-entropy-of-a-partition-as-a-limit`), and its value, for partitions of finite entropy, as the conditional entropy given the
future ({prf:ref}`thm-entropy-and-the-future`); the theorem that finite partitions suffice for the entropy of a map
({prf:ref}`thm-entropy-by-finite-partitions`); the inequality for factors ({prf:ref}`thm-measure-entropy-of-factors`) and the invariance
under isomorphisms modulo null sets ({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`); the entropy of powers and inverses
({prf:ref}`thm-measure-entropy-of-powers` and {prf:ref}`thm-measure-entropy-of-the-inverse`); and the computation of the entropy by the
partitions into sets of a generating algebra ({prf:ref}`thm-entropy-by-partitions-in-an-algebra`) and, on metric spaces, by partitions with
small atoms ({prf:ref}`thm-entropy-by-small-partitions`).

It also contains the definition of the entropy with respect to a partition ({prf:ref}`def-entropy-with-respect-to-a-partition`), a formula
for the entropies of the iterated partitions ({prf:ref}`lem-entropy-of-iterated-partitions`), the rules for the entropy with respect to a
partition ({prf:ref}`prop-rules-for-the-entropy-of-a-partition`), the case in which it is as large as possible
({prf:ref}`prop-partitions-with-maximal-entropy-rate`), and its change with the partition ({prf:ref}`thm-entropy-and-conditional-entropy`
and {prf:ref}`cor-continuity-of-the-entropy-of-a-partition`); the definition of the entropy of a map
({prf:ref}`def-kolmogorov-sinai-entropy`); the entropy of periodic maps ({prf:ref}`cor-measure-entropy-of-periodic-maps`); increasing
sequences of $\sigma$-algebras and of partitions ({prf:ref}`cor-entropy-along-increasing-sigma-algebras` and
{prf:ref}`cor-entropy-along-increasing-partitions`), and one sequence of partitions that serves for all invariant measures
({prf:ref}`cor-one-sequence-of-partitions-for-all-measures`); a lower bound by the conditional entropy given the image of a point
({prf:ref}`thm-entropy-given-the-preimages`), what it means for maps of entropy $0$ ({prf:ref}`cor-zero-entropy-and-the-future`), and a
lower bound for maps with uniformly distributed fibres ({prf:ref}`thm-entropy-and-uniform-fibres`); and the entropy of the maps
$u\mapsto ku+a$ of the circle, for the integers $k\neq0$ ({prf:ref}`ex-entropy-of-affine-circle-maps`).

**Conventions.** The conventions are those of [](#sec-entropy-of-partitions) and
[](#sec-factors-and-isomorphisms-of-measure-preserving-maps). In particular countable partitions are identified with measurable maps to a
countable set, $\xi\leq\eta$ means that $\eta$ refines $\xi$, $H_\mu(\xi)$ and $H_\mu(\xi\mid\mathcal{G})$ are the entropy and the
conditional entropy of a countable partition, $\{\xi\neq\eta\}$ is the set of the points at which the maps $\xi$ and $\eta$ differ, and all
entropies are elements of $[0,\infty]$. Unless something else is said, $(X,\mathcal{A},\mu)$ is a probability space, and $T\colon X\to X$ is
a measurable map that preserves $\mu$. It need not be bijective. For a $\sigma$-algebra $\mathcal{G}\subseteq\mathcal{A}$ let
$T^{-1}(\mathcal{G})=\{T^{-1}(G):G\in\mathcal{G}\}$. Further, $\mathbb{N}=\{0,1,2,\dots\}$, $0\cdot\infty=0$, and logarithms are natural
logarithms.

(sec-ks-partitions)=
## The entropy with respect to a partition

Suppose that one sees at each of the times $0,1,\dots,n-1$ only in which atom of a partition $\xi$ the moving point lies. Together, these
observations tell in which atom of a finer partition the starting point lies.

:::{prf:definition} Entropy with respect to a partition
:label: def-entropy-with-respect-to-a-partition

Let $\xi$ be a countable partition of $X$, indexed by $I$.

1. Let $T\colon X\to X$ be a measurable map. For $n\in\mathbb{N}$ the *iterated partition* $\xi^T_n$ is the join of the partitions
   $T^{-k}\xi$ with $0\leq k<n$. It is the map

   $$
   x\mapsto\big(\xi(x),\xi(T(x)),\dots,\xi(T^{n-1}(x))\big)
   $$

   from $X$ to $I^n$. In particular $\xi^T_1=\xi$, and $\xi^T_0$ is trivial.
1. If $T$ preserves $\mu$, then the *entropy* of $T$ with respect to $\xi$ is

   $$
   h_\mu(T,\xi)=\inf_{n\geq1}\frac1nH_\mu(\xi^T_n)\in[0,\infty] .
   $$
:::

Up to the names of the indices we have $\xi^T_{m+n}=\xi^T_m\vee T^{-m}\xi^T_n$, and $(\xi^T_m)^T_n$ generates the same $\sigma$-algebra as
$\xi^T_{m+n-1}$ if $m,n\geq1$.

For example, let $T(u)=2u$ on the circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with the Haar measure $\lambda$ for which
$\lambda(\mathbb{T})=1$, and let $\xi$ be the partition into the images of the intervals $[0,\frac12)$ and $[\frac12,1)$. If the number
$x\in[0,1)$ represents $u$, then the atoms that contain $u,T(u),\dots,T^{n-1}(u)$ tell the first $n$ binary digits of $x$. So $\xi^T_n$ has
$2^n$ atoms of the measure $2^{-n}$, and $H_\lambda(\xi^T_n)=n\log2$. Hence $h_\lambda(T,\xi)=\log2$. Now let $R$ be a rotation of the
circle, and take the same partition. The preimages of the points $0$ and $\frac12$ of the circle under the maps $R^k$ with $0\leq k<n$ are
at most $2n$ points. An open arc between two neighbouring ones of them is contained in one atom of $\xi^R_n$, because its images under these
maps contain neither $0$ nor $\frac12$. So $H_\lambda(\xi^R_n)\leq\log(2n)$ by {prf:ref}`thm-largest-entropy-of-a-partition`, and
$h_\lambda(R,\xi)=0$. By {prf:ref}`ex-entropy-of-affine-circle-maps` no other partition of finite entropy gives a larger value for these
maps.

The increments of the entropies $H_\mu(\xi^T_n)$ are conditional entropies.

:::{prf:lemma} Entropy of iterated partitions
:label: lem-entropy-of-iterated-partitions

Let $\xi$ be a countable partition of $X$. For every $n\in\mathbb{N}$ we have

$$
H_\mu(\xi^T_{n+1})=H_\mu(\xi^T_n)+H_\mu(\xi\mid T^{-1}\xi^T_n)\qquad\text{and}\qquad
H_\mu(\xi^T_n)=\sum_{k=0}^{n-1}H_\mu(\xi\mid T^{-1}\xi^T_k) .
$$
:::

:::{prf:proof}
We have $\xi^T_{n+1}=\xi\vee T^{-1}\xi^T_n$. So the chain rule ({prf:ref}`thm-chain-rule-for-entropy`) gives
$H_\mu(\xi^T_{n+1})=H_\mu(T^{-1}\xi^T_n)+H_\mu(\xi\mid T^{-1}\xi^T_n)$, and $H_\mu(T^{-1}\xi^T_n)=H_\mu(\xi^T_n)$ because $T$ preserves
$\mu$ ({prf:ref}`prop-entropy-under-measure-preserving-maps`). The second equation follows by induction from $H_\mu(\xi^T_0)=0$.
:::

:::{prf:theorem} The entropy as a limit
:label: thm-entropy-of-a-partition-as-a-limit

Let $\xi$ be a countable partition of $X$. Then

$$
h_\mu(T,\xi)=\lim_{n\to\infty}\frac1nH_\mu(\xi^T_n) .
$$
:::

:::{prf:proof}
Let $a_k=H_\mu(\xi\mid T^{-1}\xi^T_k)$. The partition $T^{-1}\xi^T_{k+1}$ refines $T^{-1}\xi^T_k$, and so $a_{k+1}\leq a_k$ by
{prf:ref}`thm-conditional-entropy-decreases`. By {prf:ref}`lem-entropy-of-iterated-partitions` the number $\frac1nH_\mu(\xi^T_n)$ is the
mean value of $a_0,\dots,a_{n-1}$. Since $a_n$ is at most each of these numbers, the mean value of $a_0,\dots,a_n$ is at most that of
$a_0,\dots,a_{n-1}$. A sequence in $[0,\infty]$ that does not increase converges to its infimum.
:::

The proof shows that the numbers $\frac1nH_\mu(\xi^T_n)$ with $n\geq1$ do not increase with $n$. By {prf:ref}`cor-subadditivity-of-entropy`
we also have $H_\mu(\xi^T_{m+n})\leq H_\mu(\xi^T_m)+H_\mu(\xi^T_n)$ for all $m,n\in\mathbb{N}$. If $H_\mu(\xi)<\infty$, this inequality
alone gives the convergence, by Fekete's lemma ({prf:ref}`lem-fekete`) for the numbers $\exp H_\mu(\xi^T_n)$, but not the monotonicity.

The next theorem says that, for partitions of finite entropy, $h_\mu(T,\xi)$ is the uncertainty about the present observation if all future
observations are known.

:::{prf:theorem} The entropy and the future
:label: thm-entropy-and-the-future

Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$, and let $\mathcal{G}$ be the $\sigma$-algebra that is generated by the
sets $T^{-k}(A)$ with $k\geq1$ and $A\in\sigma(\xi)$. Then the numbers $H_\mu(\xi\mid T^{-1}\xi^T_n)$ do not increase with $n$, and

$$
h_\mu(T,\xi)=\lim_{n\to\infty}H_\mu(\xi\mid T^{-1}\xi^T_n)=H_\mu(\xi\mid\mathcal{G}) .
$$
:::

:::{prf:proof}
Let $a_n=H_\mu(\xi\mid T^{-1}\xi^T_n)$. The $\sigma$-algebras $\sigma(T^{-1}\xi^T_n)$ increase with $n$, and together they generate
$\mathcal{G}$. So the sequence $(a_n)$ does not increase and converges to $H_\mu(\xi\mid\mathcal{G})$ by
{prf:ref}`thm-conditional-entropy-along-increasing-sigma-algebras`. The mean values of $a_0,\dots,a_{n-1}$ have the same limit. By
{prf:ref}`lem-entropy-of-iterated-partitions` they are the numbers $\frac1nH_\mu(\xi^T_n)$, whose limit is $h_\mu(T,\xi)$ by
{prf:ref}`thm-entropy-of-a-partition-as-a-limit`.
:::

The condition $H_\mu(\xi)<\infty$ cannot be omitted. If $H_\mu(\xi)=\infty$, then $h_\mu(T,\xi)=\infty$ for every $T$, since $\xi^T_n$
refines $\xi$ for $n\geq1$. For the identity map of $X$ we have $\mathcal{G}=\sigma(\xi)$ and hence $H_\mu(\xi\mid\mathcal{G})=0$.

The rules for the entropy of partitions give rules for the entropy of $T$ with respect to them.

:::{prf:proposition} Rules for the entropy with respect to a partition
:label: prop-rules-for-the-entropy-of-a-partition

Let $\xi$ and $\eta$ be countable partitions of $X$.

1. $h_\mu(T,\xi)\leq H_\mu(\xi)$.
1. If $\xi\leq\eta$, then $h_\mu(T,\xi)\leq h_\mu(T,\eta)$.
1. $h_\mu(T,\xi\vee\eta)\leq h_\mu(T,\xi)+h_\mu(T,\eta)$.
1. $h_\mu(T,T^{-1}\xi)=h_\mu(T,\xi)$.
1. $h_\mu(T,\xi^T_m)=h_\mu(T,\xi)$ for every $m\geq1$.
:::

:::{prf:proof}
(1) Take $n=1$ in the definition. (2) If $\xi\leq\eta$, then $\xi^T_n\leq\eta^T_n$, and so $H_\mu(\xi^T_n)\leq H_\mu(\eta^T_n)$ by
{prf:ref}`cor-entropy-of-refinements`. (3) The partitions $(\xi\vee\eta)^T_n$ and $\xi^T_n\vee\eta^T_n$ are equal up to the names of the
indices. So $\frac1nH_\mu((\xi\vee\eta)^T_n)\leq\frac1nH_\mu(\xi^T_n)+\frac1nH_\mu(\eta^T_n)$ by {prf:ref}`cor-subadditivity-of-entropy`,
and the claim follows for $n\to\infty$. (4) We have $(T^{-1}\xi)^T_n=T^{-1}\xi^T_n$, and this partition has the entropy $H_\mu(\xi^T_n)$ by
{prf:ref}`prop-entropy-under-measure-preserving-maps`. (5) The partitions $(\xi^T_m)^T_n$ and $\xi^T_{m+n-1}$ generate the same
$\sigma$-algebra, and so they have the same entropy by {prf:ref}`cor-entropy-of-refinements`. By
{prf:ref}`thm-entropy-of-a-partition-as-a-limit`

$$
\frac1nH_\mu(\xi^T_{m+n-1})=\frac{m+n-1}n\cdot\frac1{m+n-1}H_\mu(\xi^T_{m+n-1})
$$

converges to $h_\mu(T,\xi)$ for $n\to\infty$.
:::

In (1) equality holds if and only if the entropies of the iterated partitions grow as fast as possible.

:::{prf:proposition} Partitions with the largest possible growth
:label: prop-partitions-with-maximal-entropy-rate

Let $\xi$ be a countable partition of $X$. Then $h_\mu(T,\xi)=H_\mu(\xi)$ if and only if $H_\mu(\xi^T_n)=nH_\mu(\xi)$ for every
$n\in\mathbb{N}$.
:::

:::{prf:proof}
If the equations hold, then $h_\mu(T,\xi)=H_\mu(\xi)$ by definition. Conversely let $h_\mu(T,\xi)=H_\mu(\xi)$, and let $n\geq1$. By
definition $h_\mu(T,\xi)\leq\frac1nH_\mu(\xi^T_n)$. By {prf:ref}`cor-subadditivity-of-entropy` and
{prf:ref}`prop-entropy-under-measure-preserving-maps` we have $H_\mu(\xi^T_n)\leq\sum_{k=0}^{n-1}H_\mu(T^{-k}\xi)=nH_\mu(\xi)$. So
$H_\mu(\xi)\leq\frac1nH_\mu(\xi^T_n)\leq H_\mu(\xi)$. For $n=0$ both sides are $0$.
:::

By {prf:ref}`cor-entropy-of-independent-partitions` the equations hold for all $n$ if, for every $n\geq1$, the partitions $\xi^T_n$ and
$T^{-n}\xi$ are independent. If $H_\mu(\xi)<\infty$, then the converse holds as well.

If a partition $\eta$ leaves little uncertainty about $\xi$, then the entropy with respect to $\eta$ is not much smaller than the one with
respect to $\xi$. This inequality is the main tool for the computation of the entropy of a map.

:::{prf:theorem} Comparison of two partitions
:label: thm-entropy-and-conditional-entropy

Let $\xi$ and $\eta$ be countable partitions of $X$. Then $h_\mu(T,\xi)\leq h_\mu(T,\eta)+H_\mu(\xi\mid\eta)$.
:::

:::{prf:proof}
Let $n\geq1$. By {prf:ref}`cor-entropy-of-refinements` and the chain rule
$H_\mu(\xi^T_n)\leq H_\mu(\eta^T_n\vee\xi^T_n)=H_\mu(\eta^T_n)+H_\mu(\xi^T_n\mid\eta^T_n)$. For $0\leq k<n$ the partition $\eta^T_n$ refines
$T^{-k}\eta$. So {prf:ref}`cor-subadditivity-of-entropy`, {prf:ref}`thm-conditional-entropy-decreases`, and
{prf:ref}`prop-entropy-under-measure-preserving-maps` give

$$
H_\mu(\xi^T_n\mid\eta^T_n)\leq\sum_{k=0}^{n-1}H_\mu(T^{-k}\xi\mid\eta^T_n)
\leq\sum_{k=0}^{n-1}H_\mu(T^{-k}\xi\mid T^{-k}\eta)=nH_\mu(\xi\mid\eta) .
$$

We divide by $n$ and let $n\to\infty$ ({prf:ref}`thm-entropy-of-a-partition-as-a-limit`).
:::

:::{prf:corollary} Continuity in the partition
:label: cor-continuity-of-the-entropy-of-a-partition

Let $\xi$ and $\eta$ be countable partitions of $X$ with finite entropy. Then

$$
|h_\mu(T,\xi)-h_\mu(T,\eta)|\leq\max\{H_\mu(\xi\mid\eta),H_\mu(\eta\mid\xi)\}\leq d_\mu(\xi,\eta) .
$$
:::

:::{prf:proof}
Both entropies $h_\mu(T,\xi)$ and $h_\mu(T,\eta)$ are finite by {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(1). The first
inequality is {prf:ref}`thm-entropy-and-conditional-entropy` for $(\xi,\eta)$ and for $(\eta,\xi)$. The second one is clear.
:::

(sec-ks-maps)=
## The entropy of a map

The entropy with respect to a partition depends on the choice of the partition. A quantity that belongs to the map and the measure alone is
the supremum over the partitions.

:::{prf:definition} Kolmogorov–Sinai entropy
:label: def-kolmogorov-sinai-entropy

The *Kolmogorov–Sinai entropy*, or *measure entropy*, of $T$ for $\mu$ is

$$
h_\mu(T)=\sup_\xi h_\mu(T,\xi)\in[0,\infty] ,
$$

where $\xi$ runs through the countable partitions of $X$ with $H_\mu(\xi)<\infty$.
:::

Without the condition $H_\mu(\xi)<\infty$ the notion would be useless: we have $h_\mu(T,\xi)=\infty$ for every partition $\xi$ of infinite
entropy, and such partitions exist on the interval $[0,1]$ with Lebesgue measure ({prf:ref}`ex-entropies-of-partitions`(3)). The identity
map has the entropy $h_\mu(\mathrm{id})=0$, because $\inf_{n\geq1}\frac1nH_\mu(\xi)=0$ for the partitions $\xi$ of finite entropy. If
$\mu(A)\in\{0,1\}$ for every $A\in\mathcal{A}$, for example if $\mu$ is a point mass, then every countable partition has the entropy $0$,
and $h_\mu(T)=0$ for every map $T$ that preserves $\mu$. The value $\infty$ also occurs; compare {prf:ref}`ex-mixture-of-multiplications`.

:::{prf:theorem} Finite partitions suffice
:label: thm-entropy-by-finite-partitions

The entropy $h_\mu(T)$ is the supremum of the numbers $h_\mu(T,\xi)$ for the finite partitions $\xi$ of $X$.
:::

:::{prf:proof}
Finite partitions have finite entropy ({prf:ref}`thm-largest-entropy-of-a-partition`), and so the supremum $s$ in the theorem is at most
$h_\mu(T)$. Let $\xi$ be a countable partition with $H_\mu(\xi)<\infty$. We can assume that it is indexed by $\mathbb{N}$. For the finite
partitions $\xi^{(N)}$ of {prf:ref}`cor-truncated-partitions` we have
$h_\mu(T,\xi)\leq h_\mu(T,\xi^{(N)})+H_\mu(\xi\mid\xi^{(N)})\leq s+H_\mu(\xi\mid\xi^{(N)})$ by
{prf:ref}`thm-entropy-and-conditional-entropy`, and the last term tends to $0$ for $N\to\infty$. So $h_\mu(T,\xi)\leq s$.
:::

(sec-ks-factors-and-powers)=
## Factors, powers, and inverses

A partition of a factor can be pulled back, and then it describes the same observations. So a factor has at most the entropy of the map, and
isomorphic maps have the same entropy.

:::{prf:theorem} Entropy of factors
:label: thm-measure-entropy-of-factors

Let $T$ and $S$ be measurable maps of the probability spaces $(X,\mu)$ and $(Y,\nu)$ into themselves that preserve $\mu$ and $\nu$, and let
$\pi$ be a factor map from $T$ to $S$.

1. We have $h_\mu(T,\pi^{-1}\xi)=h_\nu(S,\xi)$ for every countable partition $\xi$ of $Y$.
1. We have $h_\nu(S)\leq h_\mu(T)$.
:::

:::{prf:proof}
(1) For every $k\in\mathbb{N}$ we have $\pi\circ T^k=S^k\circ\pi$ almost everywhere ({prf:ref}`prop-rules-for-factor-maps`(3)). So for
almost every $x$ the sequences $(\xi(\pi(T^k(x))))_{k<n}$ and $(\xi(S^k(\pi(x))))_{k<n}$ are equal, that is,
$(\pi^{-1}\xi)^T_n=\pi^{-1}(\xi^S_n)$ almost everywhere. Hence $H_\mu((\pi^{-1}\xi)^T_n)=H_\nu(\xi^S_n)$ for every $n$ by
{prf:ref}`prop-entropy-under-measure-preserving-maps`. (2) By the same proposition $H_\mu(\pi^{-1}\xi)=H_\nu(\xi)$. So every number in the
supremum for $h_\nu(S)$ occurs in the one for $h_\mu(T)$.
:::

:::{prf:corollary} Isomorphism invariance of the entropy
:label: cor-measure-entropy-is-an-isomorphism-invariant

Let $T$ and $S$ be maps that preserve the probability measures $\mu$ and $\nu$. If $T$ and $S$ are isomorphic modulo null sets, then
$h_\mu(T)=h_\nu(S)$.
:::

:::{prf:proof}
Let $\pi_0$ be an isomorphism modulo null sets from $T$ to $S$. The extension of $\pi_0$ by a constant is a factor map from $T$ to $S$
({prf:ref}`prop-factor-maps-defined-almost-everywhere`(2)). By {prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation` the
same is true of $\pi_0^{-1}$ in the other direction. So both inequalities follow from {prf:ref}`thm-measure-entropy-of-factors`(2).
:::

In particular the entropy does not change if $T$ is replaced by a measurable map that is equal to $T$ almost everywhere
({prf:ref}`prop-factor-maps-defined-almost-everywhere`(1) for the identity map of $X$), or if $T$ is restricted to a measurable conull set
$X_0$ with $T(X_0)\subseteq X_0$ ({prf:ref}`prop-restriction-to-a-conull-invariant-set`). Maps with different entropy are not isomorphic.
Maps with the same entropy need not be isomorphic: all rotations of the circle have the entropy $0$
({prf:ref}`ex-entropy-of-affine-circle-maps`), but two of them, by $\alpha$ and by $\beta\neq\pm\alpha$, are not isomorphic modulo null sets
if $\alpha$ is the class of an irrational number ({prf:ref}`ex-isomorphic-and-nonisomorphic-maps`(5)).

One step of $T^k$ consists of $k$ steps of $T$, and so it brings $k$ times as much information.

:::{prf:theorem} Entropy of powers
:label: thm-measure-entropy-of-powers

We have $h_\mu(T^k)=k\,h_\mu(T)$ for every $k\in\mathbb{N}$.
:::

:::{prf:proof}
The map $T^k$ preserves $\mu$ ({prf:ref}`prop-rules-for-measure-preserving-maps`(1)). For $k=0$ both sides are $0$, since $T^0$ is the
identity map. Let $k\geq1$, and let $\xi$ be a countable partition with $H_\mu(\xi)<\infty$. The partition $\xi^T_k$ has the entropy
$H_\mu(\xi^T_k)\leq kH_\mu(\xi)<\infty$. Its iterated partition $(\xi^T_k)^{T^k}_n$ for the map $T^k$ is $\xi^T_{kn}$ up to the names of the
indices. So {prf:ref}`thm-entropy-of-a-partition-as-a-limit` gives

$$
h_\mu(T^k,\xi^T_k)=\lim_{n\to\infty}\frac1nH_\mu(\xi^T_{kn})=k\,h_\mu(T,\xi) .
$$

Hence $k\,h_\mu(T,\xi)\leq h_\mu(T^k)$, and the supremum over $\xi$ is $k\,h_\mu(T)\leq h_\mu(T^k)$. Since $\xi\leq\xi^T_k$, we also have
$h_\mu(T^k,\xi)\leq h_\mu(T^k,\xi^T_k)=k\,h_\mu(T,\xi)\leq k\,h_\mu(T)$ by {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2), and this
proves the other inequality.
:::

:::{prf:corollary} Entropy of periodic maps
:label: cor-measure-entropy-of-periodic-maps

If there is $p\geq1$ such that $T^p$ is the identity map of $X$, then $h_\mu(T)=0$.
:::

:::{prf:proof}
By {prf:ref}`thm-measure-entropy-of-powers` for the exponents $p$ and $0$ we have $p\,h_\mu(T)=h_\mu(T^p)=h_\mu(T^0)=0$.
:::

It is enough that $T^p(x)=x$ for almost every $x\in X$. Then $T^p$ and the identity map are isomorphic modulo null sets
({prf:ref}`thm-isomorphism-by-almost-inverse-maps`, where $\varphi$ and $\psi$ are the identity map), and so $p\,h_\mu(T)=h_\mu(T^p)=0$ by
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`.

For a bijective map it does not matter whether one observes forwards or backwards in time.

:::{prf:theorem} Entropy of the inverse
:label: thm-measure-entropy-of-the-inverse

Suppose that $T$ is bijective and that $T^{-1}$ is measurable. Then $h_\mu(T^{-1},\xi)=h_\mu(T,\xi)$ for every countable partition $\xi$ of
$X$, and $h_\mu(T^{-1})=h_\mu(T)$.
:::

:::{prf:proof}
The map $S=T^{-1}$ preserves $\mu$ ({prf:ref}`prop-rules-for-measure-preserving-maps`(4)). Let $n\geq1$. The partition $T^{-(n-1)}(\xi^S_n)$
is the map that takes $x$ to the sequence of the indices $\xi(S^k(T^{n-1}(x)))=\xi(T^{n-1-k}(x))$ with $0\leq k<n$. So it is $\xi^T_n$ with
the order of the entries reversed, and $H_\mu(\xi^S_n)=H_\mu(\xi^T_n)$ by {prf:ref}`prop-entropy-under-measure-preserving-maps`. This gives
the first equation, and the second one follows.
:::

So $h_\mu(T^k)=|k|\,h_\mu(T)$ for every $k\in\mathbb{Z}$ if $T$ is as in the theorem. Together with {prf:ref}`thm-entropy-and-the-future`
for $T^{-1}$ it follows for $H_\mu(\xi)<\infty$ that $h_\mu(T,\xi)$ is also the conditional entropy of $\xi$ given the past, that is, given
the $\sigma$-algebra that is generated by the sets $T^k(A)$ with $k\geq1$ and $A\in\sigma(\xi)$.

(sec-ks-sufficient-partitions)=
## Partitions that suffice

The supremum in the definition of $h_\mu(T)$ need not be taken over all finite partitions. An algebra of sets on $X$ is a set of subsets of
$X$ that contains $X$, the complements of its members, and the unions of any two of its members.

:::{prf:theorem} Partitions into sets of an algebra
:label: thm-entropy-by-partitions-in-an-algebra

Let $\mathcal{R}\subseteq\mathcal{A}$ be an algebra of sets such that every set in $\mathcal{A}$ is equal almost everywhere to a set in
$\sigma(\mathcal{R})$. Then $h_\mu(T)$ is the supremum of the numbers $h_\mu(T,\xi)$ for the finite partitions $\xi$ of $X$ whose atoms
belong to $\mathcal{R}$.
:::

:::{prf:proof}
Let $\xi$ be a finite partition of $X$, and let $\varepsilon>0$. By {prf:ref}`prop-partitions-in-an-algebra` there is a finite partition
$\eta$ with atoms in $\mathcal{R}$ and with $H_\mu(\xi\mid\eta)<\varepsilon$, and so $h_\mu(T,\xi)\leq h_\mu(T,\eta)+\varepsilon$ by
{prf:ref}`thm-entropy-and-conditional-entropy`. The claim follows from {prf:ref}`thm-entropy-by-finite-partitions`.
:::

The algebra need not be mapped into itself by $T$. If one partition generates the $\sigma$-algebra together with its preimages, then it
gives the entropy alone ({prf:ref}`thm-kolmogorov-sinai-theorem`).

:::{prf:corollary} Increasing sequences of sigma-algebras
:label: cor-entropy-along-increasing-sigma-algebras

Let $\mathcal{G}_1\subseteq\mathcal{G}_2\subseteq\cdots$ be $\sigma$-algebras contained in $\mathcal{A}$ such that every set in
$\mathcal{A}$ is equal almost everywhere to a set in the $\sigma$-algebra that is generated by their union. Then $h_\mu(T)$ is the supremum
of the numbers $h_\mu(T,\xi)$ for those finite partitions $\xi$ of $X$ for which there is an $n$ such that all atoms of $\xi$ belong to
$\mathcal{G}_n$.
:::

:::{prf:proof}
The union of the $\sigma$-algebras $\mathcal{G}_n$ is an algebra of sets, and finitely many of its members belong to one $\mathcal{G}_n$. So
this is {prf:ref}`thm-entropy-by-partitions-in-an-algebra`.
:::

If the $\sigma$-algebras come from partitions, then the entropy of $T$ is a limit.

:::{prf:corollary} Increasing sequences of partitions
:label: cor-entropy-along-increasing-partitions

Let $\xi_1\leq\xi_2\leq\cdots$ be countable partitions of $X$ with finite entropy such that every set in $\mathcal{A}$ is equal almost
everywhere to a set in the $\sigma$-algebra that is generated by the atoms of all these partitions. Then the numbers $h_\mu(T,\xi_n)$ do not
decrease with $n$, and $h_\mu(T)=\lim_{n\to\infty}h_\mu(T,\xi_n)$.
:::

:::{prf:proof}
The sequence does not decrease by {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2), and its members are at most $h_\mu(T)$. A finite
partition $\xi$ whose atoms belong to $\sigma(\xi_n)$ satisfies $\xi\leq\xi_n$ and so $h_\mu(T,\xi)\leq h_\mu(T,\xi_n)$. Hence the claim
follows from {prf:ref}`cor-entropy-along-increasing-sigma-algebras` for the $\sigma$-algebras $\sigma(\xi_n)$.
:::

The condition of the corollary holds for all measures at once if the partitions generate the $\sigma$-algebra itself.

:::{prf:corollary} One sequence of partitions for all measures
:label: cor-one-sequence-of-partitions-for-all-measures

Let $X$ be a countably generated measurable space. There are finite partitions $\xi_1\leq\xi_2\leq\cdots$ of $X$ such that, for every
measurable map $T\colon X\to X$ and every invariant probability measure $\mu$ of $T$, the numbers $h_\mu(T,\xi_n)$ do not decrease with $n$
and converge to $h_\mu(T)$.
:::

:::{prf:proof}
Let the $\sigma$-algebra of $X$ be generated by the sets $A_1,A_2,\dots$, and let $\xi_n$ be the join of the partitions with the atoms $A_k$
and $X\setminus A_k$ for $1\leq k\leq n$. The $\sigma$-algebras $\sigma(\xi_n)$ increase, and their union contains all sets $A_k$. The
entropies of the finite partitions $\xi_n$ are finite for every probability measure ({prf:ref}`thm-largest-entropy-of-a-partition`). So the
claim is {prf:ref}`cor-entropy-along-increasing-partitions`.
:::

On a metric space the entropy can be computed with partitions whose atoms are small. They need not refine each other. The diameter of a set
$C$ is $\sup_{x,y\in C}d(x,y)$, and $0$ if $C$ is empty.

:::{prf:theorem} Partitions with small atoms
:label: thm-entropy-by-small-partitions

Let $(X,d)$ be a metric space with its Borel $\sigma$-algebra, let $T\colon X\to X$ be a measurable map that preserves the Borel probability
measure $\mu$, and let $\xi_1,\xi_2,\dots$ be countable partitions of $X$ with finite entropy such that the supremum of the diameters of the
atoms of $\xi_n$ tends to $0$ for $n\to\infty$. Then

$$
\lim_{n\to\infty}h_\mu(T,\xi_n)=h_\mu(T) .
$$
:::

:::{prf:proof}
We have $h_\mu(T,\xi_n)\leq h_\mu(T)$ for every $n$. So by {prf:ref}`thm-entropy-by-finite-partitions` it is enough to show that
$h_\mu(T,\eta)\leq\liminf_nh_\mu(T,\xi_n)$ for every finite partition $\eta=(B_1,\dots,B_N)$. For $N=1$ this is clear. Let $N\geq2$ and
$\varepsilon>0$. By {prf:ref}`thm-fano-inequality` there is $\delta>0$ such that $H_\mu(\eta\mid\eta')<\varepsilon$ for every partition
$\eta'$ with the index set $\{1,\dots,N\}$ and $\mu(\{\eta\neq\eta'\})<\delta$.

By {prf:ref}`thm-regularity-metrizable`(1) there are closed sets $F_i\subseteq B_i$ with $\mu(B_i\setminus F_i)<\frac\delta{2N}$. For $r>0$
let $F_i^r$ be the set of the points $x\in F_i$ with $d(x,y)\geq r$ for all $y\in F_j$ with $j\neq i$. The sets $F_j$ with $j\neq i$ are
closed and disjoint from $F_i$, and so the closed sets $F_i^r$ increase to $F_i$ if $r$ decreases to $0$. Hence there is $r>0$ with
$\mu(F_i\setminus F_i^r)<\frac\delta{2N}$ for all $i$. Let $n$ be so large that all atoms of $\xi_n$ have a diameter less than $r$. An atom
$C$ of $\xi_n$ meets at most one of the sets $F_1^r,\dots,F_N^r$: if $x\in C\cap F_i^r$ and $y\in C\cap F_j^r$ with $i\neq j$, then
$d(x,y)\geq r$. Let $\eta'$ be the partition with $\eta'=i$ on the atoms of $\xi_n$ that meet $F_i^r$, and with $\eta'=1$ on the atoms that
meet none of these sets. Then $\eta'\leq\xi_n$, and $\eta'=\eta$ on $\bigcup_iF_i^r$, so that $\mu(\{\eta\neq\eta'\})<\delta$. By
{prf:ref}`thm-conditional-entropy-decreases` we have $H_\mu(\eta\mid\xi_n)\leq H_\mu(\eta\mid\eta')<\varepsilon$, and
$h_\mu(T,\eta)\leq h_\mu(T,\xi_n)+\varepsilon$ by {prf:ref}`thm-entropy-and-conditional-entropy`. This holds for all large $n$.
:::

Such partitions exist, and they can be chosen finite, if $X$ is totally bounded, for example compact: finitely many open balls
$U_1,\dots,U_N$ of radius $\varepsilon$ cover $X$, and the sets $U_i\setminus(U_1\cup\dots\cup U_{i-1})$ are the atoms of a partition whose
diameters are at most $2\varepsilon$.

(sec-ks-preimages)=
## Entropy and the preimages of a point

If $T$ is not injective, then the image $T(x)$ does not determine the point $x$. What remains uncertain about $x$ is a lower bound for the
entropy. The $\sigma$-algebra $T^{-1}(\mathcal{A})$ contains the information on $x$ that is given by $T(x)$.

:::{prf:theorem} Entropy given the image of a point
:label: thm-entropy-given-the-preimages

Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$. Then

$$
H_\mu(\xi\mid T^{-1}(\mathcal{A}))\leq h_\mu(T,\xi)\leq h_\mu(T) .
$$
:::

:::{prf:proof}
Let $\mathcal{G}$ be the $\sigma$-algebra of {prf:ref}`thm-entropy-and-the-future`. For $k\geq1$ and $A\in\sigma(\xi)$ we have
$T^{-k}(A)=T^{-1}(T^{-(k-1)}(A))\in T^{-1}(\mathcal{A})$. So $\mathcal{G}\subseteq T^{-1}(\mathcal{A})$, and
$H_\mu(\xi\mid T^{-1}(\mathcal{A}))\leq H_\mu(\xi\mid\mathcal{G})=h_\mu(T,\xi)$ by {prf:ref}`thm-conditional-entropy-decreases`.
:::

If the entropy is $0$, then up to null sets nothing remains uncertain: the future determines the present, and the image of a point
determines, for every measurable set, whether the point belongs to it.

:::{prf:corollary} Entropy zero and the future
:label: cor-zero-entropy-and-the-future

1. Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$. Then $h_\mu(T,\xi)=0$ if and only if every atom of $\xi$ is equal
   almost everywhere to a set in the $\sigma$-algebra that is generated by the sets $T^{-k}(A)$ with $k\geq1$ and $A\in\sigma(\xi)$.
1. If $h_\mu(T)=0$, then every set in $\mathcal{A}$ is equal almost everywhere to a set in $T^{-1}(\mathcal{A})$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-conditional-entropy-zero` for the $\sigma$-algebra $\mathcal{G}$ of {prf:ref}`thm-entropy-and-the-future`. (2) Let
$A\in\mathcal{A}$, and let $\xi$ be the partition with the atoms $A$ and $X\setminus A$. Its entropy is finite
({prf:ref}`thm-largest-entropy-of-a-partition`). By {prf:ref}`thm-entropy-given-the-preimages` we have
$H_\mu(\xi\mid T^{-1}(\mathcal{A}))=0$, and the claim follows from {prf:ref}`thm-conditional-entropy-zero`.
:::

If $X$ is a standard Borel space, then (2) says that $T$ is invertible modulo null sets: the map $T$ is a factor map from $T$ to itself, and
by {prf:ref}`thm-factor-maps-that-are-isomorphisms` it restricts to an isomorphism modulo null sets.

If one knows how a point is distributed when its image is given, then {prf:ref}`thm-entropy-given-the-preimages` gives an explicit bound.

:::{prf:theorem} Entropy and uniform fibres
:label: thm-entropy-and-uniform-fibres

Let $X$ be a standard Borel space, let $x\mapsto\mu_x$ be a regular conditional probability of $\mu$ given $T^{-1}(\mathcal{A})$, and let
$m\geq1$. Suppose that for almost every $x\in X$ the measure $\mu_x$ is the uniform distribution on a set with $m$ elements. Then
$h_\mu(T)\geq\log m$.
:::

:::{prf:proof}
By {prf:ref}`prop-countably-generated` there is a sequence $A_1,A_2,\dots$ of measurable sets that separates the points of $X$. Let $\xi_n$
be the join of the partitions with the atoms $A_k$ and $X\setminus A_k$ for $1\leq k\leq n$. Let $x$ be a point for which $\mu_x$ is the
uniform distribution on a set $S$ with $m$ elements. For large $n$ the points of $S$ lie in different atoms of $\xi_n$, and then
$H_{\mu_x}(\xi_n)=\log m$. So $H_{\mu_x}(\xi_n)\to\log m$ for almost every $x$. By Fatou's lemma,
{prf:ref}`thm-conditional-entropy-as-an-integral`, and {prf:ref}`thm-entropy-given-the-preimages`

$$
\log m\leq\liminf_{n\to\infty}\int H_{\mu_x}(\xi_n)\,d\mu(x)=\liminf_{n\to\infty}H_\mu(\xi_n\mid T^{-1}(\mathcal{A}))\leq h_\mu(T) .
$$
:::

:::{prf:example} Affine maps of the circle
:label: ex-entropy-of-affine-circle-maps

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, let $k\neq0$ be an integer, and let
$a\in\mathbb{T}$. The map $T(u)=ku+a$ preserves $\lambda$, and $h_\lambda(T)=\log|k|$. In particular all rotations $u\mapsto u+a$ and all
reflections $u\mapsto-u+a$ have the entropy $0$, and the doubling map $u\mapsto2u$ has the entropy $\log2$.
:::

:::{prf:proof}
The map $T$ is the composite of the map $u\mapsto ku$, which preserves $\lambda$ by {prf:ref}`thm-toral-endomorphisms-and-haar-measure`, and
of a translation. Let $m=|k|$, and let $\pi\colon\mathbb{R}\to\mathbb{T}$ be the projection. The elements $w\in\mathbb{T}$ with $kw=0$, that
is, with $mw=0$, are the $m$ points $\pi(\frac ik)$ with $0\leq i<m$ ({prf:ref}`prop-circle-torsion`(2)). So for every $x\in\mathbb{R}$ the
equation $ku=\pi(x)$ has exactly $m$ solutions, the points $\pi(\frac xk)+\pi(\frac ik)$.

*Upper bound.* For $r\geq1$ let $\xi_r$ be the partition of $\mathbb{T}$ into the images of the intervals $[i2^{-r},(i+1)2^{-r})$ with
$0\leq i<2^r$, and let $E$ be the set of the $2^r$ endpoints. Every open subset of $\mathbb{T}$ is a union of atoms of the partitions
$\xi_1\leq\xi_2\leq\cdots$, and so these partitions satisfy the condition of {prf:ref}`cor-entropy-along-increasing-partitions`. Let
$n\geq1$, and let $F$ be the union of the sets $T^{-j}(E)$ with $0\leq j<n$. For every $j$ the map $T^j$ has the form $u\mapsto k^ju+a_j$
with $a_j\in\mathbb{T}$. So $T^{-j}(E)$ has $m^j2^r$ elements, and $F$ has at most $n2^rm^n$ elements. The components of
$\mathbb{T}\setminus F$ are arcs, and there are as many of them as elements of $F$. If $C$ is such an arc, then $T^j(C)$ is connected and
does not meet $E$ for $0\leq j<n$, and so it is contained in an atom of $\xi_r$. So $C$ is contained in an atom of $(\xi_r)^T_n$. Since
$\lambda(F)=0$, {prf:ref}`thm-largest-entropy-of-a-partition` gives $H_\lambda((\xi_r)^T_n)\leq\log n+r\log2+n\log m$. We divide by $n$ and
let $n\to\infty$, and get $h_\lambda(T,\xi_r)\leq\log m$ for every $r$. Hence $h_\lambda(T)\leq\log m$.

*Lower bound.* For $m=1$ there is nothing to prove. Let $\mu_u$ be the uniform distribution on the set $T^{-1}(T(u))$ of the $m$ points
$u+\pi(\frac ik)$ with $0\leq i<m$. We show that $u\mapsto\mu_u$ is a regular conditional probability of $\lambda$ given the
$\sigma$-algebra of the sets $T^{-1}(B)$ with Borel sets $B$. Let $A$ be a Borel set and
$f(u)=\mu_u(A)=\frac1m\sum_{i=0}^{m-1}1_A(u+\pi(\frac ik))$. For $v\in\mathbb{T}$ let $s(v)=\pi(\frac xk)$, where $x\in[0,1)$ represents
$v-a$. The map $s$ is measurable, and $T(s(v))=v$. Since $f$ is constant on the sets $T^{-1}(v)$, we have $f=(f\circ s)\circ T$, and so $f$
is measurable for the $\sigma$-algebra in question. Because $\lambda$ and $T^{-1}(B)$ are invariant under the translations by the elements
$\pi(\frac ik)$,

$$
\int_{T^{-1}(B)}f\,d\lambda=\frac1m\sum_{i=0}^{m-1}\lambda\big((A-\pi(\tfrac ik))\cap T^{-1}(B)\big)=\lambda(A\cap T^{-1}(B)) .
$$

So $f$ is the conditional probability of $A$, and {prf:ref}`thm-entropy-and-uniform-fibres` gives $h_\lambda(T)\geq\log m$.
:::

The topological entropy of the doubling map is $\log2$ as well ({prf:ref}`thm-entropy-of-the-doubling-map`).

% history

In 1948 Shannon considered a source of letters that is described by a Markov process with finitely many states. The mean entropies per
letter of the blocks of $N$ letters decrease to the entropy of the source for $N\to\infty$, and so do the conditional entropies of a letter
given the $N-1$ letters before it (Theorems 5 and 6, p. 398 of {cite}`Shannon1948`). These are the two limits of
{prf:ref}`thm-entropy-of-a-partition-as-a-limit` and {prf:ref}`thm-entropy-and-the-future`.

Kolmogorov introduced the entropy into ergodic theory in a note of 1958. Its purpose was to distinguish automorphisms of Lebesgue spaces
with a countable Lebesgue spectrum, of which it was not known whether they are all isomorphic modulo null sets (p. 861 of
{cite}`Kolmogorov1958`). The definition concerned automorphisms and flows that are called quasi-regular in the note. These have a
$\sigma$-algebra that becomes larger with the time, that generates together with its images all measurable sets, and that has with all of
its images only the null sets and their complements in common. The invariant was to be the conditional entropy of this $\sigma$-algebra at
the time $1$ given the one at the time $0$ (§ 2, pp. 862–863 of {cite}`Kolmogorov1958`). For the shift on the sequences of independent
trials with the probabilities $p_i$ it is $-\sum p_i\log p_i$ (§ 3, pp. 863–864 of {cite}`Kolmogorov1958`). Rokhlin noticed that the proof
of the independence from the choice of the $\sigma$-algebra was not complete, and found an example in which the number depends on the
choice. Kolmogorov published this example in 1959. The same note proves that two $\sigma$-algebras whose images generate all measurable sets
give the same limit of the mean entropies if both limits are finite, so that the number remains an invariant for the shifts (pp. 754–755 of
{cite}`Kolmogorov1959`). In a remark to this note Kolmogorov adds that the idea of using the notions of information theory for invariants of
automorphisms and flows is also contained, without definite results, in a diploma thesis of D. Z. Arov, which was defended at the University
of Odessa in the spring of 1957 (p. 755, remark 2 of {cite}`Kolmogorov1959`). We have not seen this thesis.

In the issue of the journal that contains this note Sinai defined the entropy for all automorphisms of Lebesgue spaces, as the supremum over
the finite partitions of the limits in {prf:ref}`thm-entropy-of-a-partition-as-a-limit` (p. 768 of {cite}`Sinai1959`). For the existence of
these limits Sinai (p. 768 of {cite}`Sinai1959`) and, in the same year, Rokhlin (Section 3, p. 981 of {cite}`Rokhlin1959`) refer to an
article of Khinchin of 1956 on information theory {cite:p}`Khinchin1956`. We have not seen this article. By the theorems of Sinai's note a
finite partition gives the entropy of the automorphism if its images generate the $\sigma$-algebra (Theorem 1 with its corollary, pp.
768–769 of {cite}`Sinai1959`), and the entropy of the power $T^k$ is $|k|$ times the entropy of $T$ for every integer $k$ (Theorem 3, p. 769
of {cite}`Sinai1959`). The note also derives the formula for the entropy of the ergodic automorphisms of the two-dimensional torus (§ 3, pp.
769–771 of {cite}`Sinai1959`).

Also in 1959, Rokhlin replaced the finite partitions by the countable partitions of finite entropy and remarked that the supremum is the
same. For automorphisms of Lebesgue spaces without atoms the note proves the formula by the conditional entropy given the past, the
continuity in the partition, and {prf:ref}`cor-entropy-along-increasing-partitions` for sequences of partitions that generate the
$\sigma$-algebra (Sections 3 and 4, p. 981 of {cite}`Rokhlin1959`). It lists the inequality for factors among the properties of the entropy,
and it proves that automorphisms with pure point spectrum have the entropy $0$ (Sections 4 and 6, p. 982 of {cite}`Rokhlin1959`); the
rotations of the circle by irrational angles are of this kind. Rokhlin's paper of 1961 extends the theory to endomorphisms, with the formula
of {prf:ref}`thm-entropy-and-the-future` (Section 2.7, pp. 514–516 of {cite}`Rokhlin1961`). It proves that the entropy is at least the
conditional entropy of the partition into points given its preimage, and that a map with entropy $0$ is an automorphism modulo null sets
(Section 2.8, p. 516 of {cite}`Rokhlin1961`); compare {prf:ref}`thm-entropy-given-the-preimages` and
{prf:ref}`cor-zero-entropy-and-the-future`. It also computes the entropy of maps of the interval of the form $x\mapsto\varphi(x)$ modulo
$1$, under conditions of Rényi, as the integral of $\log|\varphi'|$ for the invariant measure, if this integral is finite (Section 4.4, p.
526 of {cite}`Rokhlin1961`). The functions $\varphi(x)=rx$ with integers $r\geq2$ are the first example of such maps there (Section 4.1, p.
523 of {cite}`Rokhlin1961`).

The book of Walters treats arbitrary probability spaces and defines the entropy by finite partitions. It has, for them, the convergence by
the subadditivity and the monotonicity by the chain rule (Corollary 4.9.1 and Theorem 4.10, p. 88 of {cite}`Walters1982`), the rules of
{prf:ref}`prop-rules-for-the-entropy-of-a-partition` and {prf:ref}`thm-entropy-and-conditional-entropy` (Theorem 4.12, pp. 89–91 of
{cite}`Walters1982`), the continuity in the partition (Corollary 4.12.1, p. 91 of {cite}`Walters1982`), the formula by the future with its
consequences for the entropy $0$ (Theorem 4.14 and its corollaries, pp. 92–93 of {cite}`Walters1982`), the inequality for factors (p. 89 of
{cite}`Walters1982`), the entropy of the inverse (Theorem 4.13, pp. 91–92 of {cite}`Walters1982`),
{prf:ref}`thm-entropy-by-partitions-in-an-algebra` for algebras that generate the $\sigma$-algebra (Theorem 4.21, pp. 98–99 of
{cite}`Walters1982`), the limit along an increasing sequence of finite algebras (Theorem 4.22, p. 99 of {cite}`Walters1982`), the entropy of
the rotations of the circle (Theorem 4.24, pp. 100–101 of {cite}`Walters1982`), and, for continuous maps of compact metric spaces,
{prf:ref}`thm-entropy-by-small-partitions` for finite partitions (Theorem 8.3, p. 186 of {cite}`Walters1982`). The entropy $h_\mu(T)$ is
also called metric entropy, or Kolmogorov entropy (p. 39 of {cite}`CornfeldSinai1989Entropy`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors), in the directory
`TauCeti/Dynamics/Ergodic/MeasureEntropy`. In `Basic.lean` the iterated partition of a label is `iteratedPartitionLabel`, the number
$h_\mu(T,\xi)$ is the infimum `partitionEntropyRate`, and `measureEntropy` is the supremum over the measurable maps to $\mathbb{N}$ of
finite entropy; every countable partition can be indexed by a subset of $\mathbb{N}$. The definitions are made for all measures and all
maps, and most of the theorems assume that the map preserves a probability measure or the zero measure. The other results are in the files
`Congr.lean`, `Future.lean`, `Join.lean`, `FinitePartition.lean`, `Factor.lean`, `Iterate.lean`, `IncreasingSigmaAlgebras.lean`,
`CountablyGenerated.lean`, `SmallPartitions.lean`, and `Predecessor.lean`. The theorem on small partitions is formalised for finite
partitions of compact spaces, the limit along increasing partitions for finite partitions, and the theorem on partitions into sets of an
algebra for the union of an increasing sequence of $\sigma$-algebras. The file
`TauCeti/Examples/Dynamics/Ergodic/MeasureEntropy/Rotation.lean` proves that the rotations of the circle have the entropy $0$. It does not
use partitions but the inequality between the entropy for an invariant measure and the topological entropy. The entropy of the maps
$u\mapsto ku+a$ with $|k|\geq2$ is not in these files.
