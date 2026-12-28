(sec-entropy-of-bernoulli-and-markov-shifts)=
# Entropy of Bernoulli and Markov shifts

The entropy of a Bernoulli shift with countably many letters is the entropy of the distribution of one letter, and the entropy of a
stationary Markov shift with finitely many letters is the mean of the entropies of the rows of its transition matrix, weighted with the
stationary distribution. If the letters $a$ of a Bernoulli shift have the probabilities $p_a$, then its entropy is $-\sum_ap_a\log p_a$.

For example, the entropy is $\log2$ for the tosses of a fair coin and $\log6$ for the throws of a fair die. So the two-sided shifts of these
two experiments are not isomorphic modulo null sets, although their Koopman operators on $L^2$ are unitarily equivalent. In a third example
the letters are $0$ and $1$, a $1$ is always followed by a $0$, and a $0$ is followed by another $0$ with the probability $\frac1\lambda$,
where $\lambda$ is the golden ratio $\frac{1+\sqrt5}2$. The entropy of this stationary Markov shift is $\log\lambda$, and no shift-invariant
probability measure on the set of the sequences without the word $11$ has a larger entropy.

This page contains, as its main results, the entropy of the Bernoulli shifts with countably many letters
({prf:ref}`thm-entropy-of-bernoulli-shifts`) and with an arbitrary base ({prf:ref}`thm-entropy-of-bernoulli-shifts-with-arbitrary-base`);
the existence of Bernoulli shifts that are not isomorphic although their Koopman operators are unitarily equivalent
({prf:ref}`cor-nonisomorphic-bernoulli-shifts`); the entropy of the Markov shifts with finitely many letters
({prf:ref}`thm-measure-entropy-of-markov-shifts`) and with countably many letters, if the stationary distribution has finite entropy
({prf:ref}`thm-entropy-of-markov-shifts-with-countably-many-letters`); the Perron–Frobenius theorem for irreducible matrices
({prf:ref}`thm-perron-frobenius-for-irreducible-matrices`); the entropy of the Parry measure of an irreducible matrix with entries $0$ and
$1$, which is the logarithm of the spectral radius ({prf:ref}`thm-entropy-of-the-parry-measure`); and the theorem that no invariant
probability measure of the topological Markov shift has a larger entropy ({prf:ref}`cor-largest-entropy-on-a-topological-markov-shift`).

It also contains the entropy with respect to a partition whose iterates are independent ({prf:ref}`thm-entropy-for-independent-iterates`),
the converse for partitions of finite entropy ({prf:ref}`thm-partitions-with-independent-iterates`), the resulting lower bound for the
entropy of the map ({prf:ref}`prop-independent-iterates-and-the-entropy-of-the-map`), and the case of a generator
({prf:ref}`cor-generators-with-independent-iterates`); the unitary equivalence of the Koopman operators
({prf:ref}`prop-koopman-operators-of-bernoulli-shifts`); two one-sided Bernoulli shifts with the same entropy that are not isomorphic
({prf:ref}`ex-one-sided-bernoulli-shifts-with-the-same-entropy`); the characterisation of the Markov chains with a shift-invariant
distribution ({prf:ref}`prop-markov-chains-and-the-shift`), the definition of Markov measures ({prf:ref}`def-markov-measure`), and the
entropy of their initial words ({prf:ref}`lem-entropy-of-initial-words-of-a-markov-chain`); the Markov chain that belongs to an irreducible
matrix ({prf:ref}`prop-markov-chain-of-an-irreducible-matrix`), the definition of the Parry measure ({prf:ref}`def-parry-measure`), its
values on cylinders ({prf:ref}`prop-cylinders-of-the-parry-measure`), and the fact that the topological Markov shift has full measure
({prf:ref}`prop-parry-measure-on-the-topological-markov-shift`); the definition of measures of maximal entropy
({prf:ref}`def-measure-of-maximal-entropy`), of which the Parry measure is an example ({prf:ref}`cor-parry-measure-has-maximal-entropy`);
and Markov measures with two letters ({prf:ref}`ex-markov-measures-with-two-letters`).

**Conventions.** The conventions are those of [](#sec-entropy-of-partitions), [](#sec-kolmogorov-sinai-entropy), and
[](#sec-generating-partitions). In particular $(X,\mathcal{A},\mu)$ is a probability space, $T\colon X\to X$ is a measurable map that
preserves $\mu$, all subsets of a countable set are measurable, and $\sigma$ is the shift of the one-sided or of the two-sided sequences.
Countable partitions $\xi_0,\xi_1,\dots$ are independent if the $\sigma$-algebras $\sigma(\xi_k)$ are independent in the sense of
{prf:ref}`def-independence`. We write $\varphi(t)=-t\log t$ for $t\geq0$, with $\varphi(0)=0$. The rows and columns of a matrix are indexed
by a countable set, which is finite and not empty unless something else is said, and vectors are columns, unless they are called rows. The
letter $T$ also denotes nonnegative matrices; the map is then the shift $\sigma$.

(sec-bm-independent)=
## Independent iterates

The entropy of the iterated partition $\xi^T_n$ is at most $n\,H_\mu(\xi)$. It is equal to this number if every observation is independent
of the ones before it.

:::{prf:theorem} Entropy for independent iterates
:label: thm-entropy-for-independent-iterates

Let $\xi$ be a countable partition of $X$ such that the partitions $T^{-k}\xi$ with $k\in\mathbb{N}$ are independent. Then
$H_\mu(\xi^T_n)=n\,H_\mu(\xi)$ for every $n\in\mathbb{N}$, and $h_\mu(T,\xi)=H_\mu(\xi)$.
:::

:::{prf:proof}
Let $n\geq1$. The $\sigma$-algebra $\sigma(\xi^T_n)$ is generated by the $\sigma$-algebras $\sigma(T^{-k}\xi)$ with $0\leq k<n$. So it is
independent of $\sigma(T^{-n}\xi)$ ({prf:ref}`prop-independent-blocks`(1)). Since $\xi^T_{n+1}=\xi^T_n\vee T^{-n}\xi$ up to the names of the
indices, {prf:ref}`cor-entropy-of-independent-partitions` and {prf:ref}`prop-entropy-under-measure-preserving-maps` give
$H_\mu(\xi^T_{n+1})=H_\mu(\xi^T_n)+H_\mu(T^{-n}\xi)=H_\mu(\xi^T_n)+H_\mu(\xi)$. With $\xi^T_1=\xi$ the first claim follows by induction for
$n\geq1$, and for $n=0$ both sides are $0$. The second claim follows from the definition of $h_\mu(T,\xi)$ as an infimum.
:::

For partitions of finite entropy there is no other case in which the entropy with respect to $\xi$ is as large as possible.

:::{prf:theorem} Characterisation of independent iterates
:label: thm-partitions-with-independent-iterates

Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$. The following are equivalent:

- (a) $h_\mu(T,\xi)=H_\mu(\xi)$;
- (b) $H_\mu(\xi^T_n)=n\,H_\mu(\xi)$ for every $n\in\mathbb{N}$;
- (c) the partitions $T^{-k}\xi$ with $k\in\mathbb{N}$ are independent.
:::

:::{prf:proof}
(a) and (b) are equivalent by {prf:ref}`prop-partitions-with-maximal-entropy-rate`, and (c) implies (b) by
{prf:ref}`thm-entropy-for-independent-iterates`. Suppose that (b) holds, and let $n\geq1$. By the chain rule
({prf:ref}`thm-chain-rule-for-entropy`) we have $H_\mu(\xi^T_{n+1})=H_\mu(\xi^T_n)+H_\mu(T^{-n}\xi\mid\xi^T_n)$. These numbers are finite,
and so $H_\mu(T^{-n}\xi\mid\xi^T_n)=H_\mu(\xi)=H_\mu(T^{-n}\xi)$ ({prf:ref}`prop-entropy-under-measure-preserving-maps`). By
{prf:ref}`thm-entropy-and-independence` the partition $T^{-n}\xi$ is independent of $\sigma(\xi^T_n)$. Let $B_0,\dots,B_n\in\sigma(\xi)$.
Since $\bigcap_{k<n}T^{-k}(B_k)\in\sigma(\xi^T_n)$,

$$
\mu\Big(\bigcap_{k=0}^nT^{-k}(B_k)\Big)=\mu\Big(\bigcap_{k=0}^{n-1}T^{-k}(B_k)\Big)\mu(T^{-n}(B_n)) .
$$

By induction the left-hand side is the product of the numbers $\mu(T^{-k}(B_k))$ with $0\leq k\leq n$. For sets $B_k=X$ this contains the
products for the subsets of $\{0,\dots,n\}$. So (c) holds.
:::

If $H_\mu(\xi)=\infty$, then (a) and (b) hold for every map $T$, because $\xi^T_n$ refines $\xi$ for $n\geq1$. But (c) can fail. For the
identity map the partitions $T^{-k}\xi$ are all equal to $\xi$, and they are not independent, because there is a set $B\in\sigma(\xi)$ with
$0<\mu(B)<1$.

Partitions of infinite entropy do not occur in the definition of $h_\mu(T)$. If their iterates are independent, then they give a lower bound
for the entropy of the map all the same.

:::{prf:proposition} Lower bound by independent iterates
:label: prop-independent-iterates-and-the-entropy-of-the-map

Let $\xi$ be a countable partition of $X$ such that the partitions $T^{-k}\xi$ with $k\in\mathbb{N}$ are independent. Then
$H_\mu(\xi)\leq h_\mu(T)$.
:::

:::{prf:proof}
We can assume that $\xi=(A_i)_{i\in\mathbb{N}}$. For $N\geq1$ let $\xi^{(N)}$ be the finite partition with the atoms $A_0,\dots,A_{N-1}$ and
$\bigcup_{i\geq N}A_i$. Since $\xi^{(N)}\leq\xi$, the partitions $T^{-k}\xi^{(N)}$ with $k\in\mathbb{N}$ are also independent. By
{prf:ref}`thm-entropy-for-independent-iterates`

$$
\sum_{i=0}^{N-1}\varphi(\mu(A_i))\leq H_\mu(\xi^{(N)})=h_\mu(T,\xi^{(N)})\leq h_\mu(T) .
$$

For $N\to\infty$ the left-hand side converges to $H_\mu(\xi)$.
:::

For a generator there is equality, also if the entropy is infinite.

:::{prf:corollary} Generators with independent iterates
:label: cor-generators-with-independent-iterates

Let $\xi$ be a one-sided or a two-sided generator of $T$ such that the partitions $T^{-k}\xi$ with $k\in\mathbb{N}$ are independent. Then
$h_\mu(T)=H_\mu(\xi)\in[0,\infty]$.
:::

:::{prf:proof}
If $H_\mu(\xi)=\infty$, then $h_\mu(T)=\infty$ by {prf:ref}`prop-independent-iterates-and-the-entropy-of-the-map`. If $H_\mu(\xi)<\infty$,
then $h_\mu(T)=h_\mu(T,\xi)$ by {prf:ref}`thm-kolmogorov-sinai-theorem` or {prf:ref}`thm-kolmogorov-sinai-theorem-for-invertible-maps`, and
$h_\mu(T,\xi)=H_\mu(\xi)$ by {prf:ref}`thm-entropy-for-independent-iterates`.
:::

(sec-bm-bernoulli)=
## Bernoulli shifts

In a Bernoulli shift the letters are independent, and if there are only countably many letters, then the letter at the time $0$ gives a
generator.

:::{prf:theorem} Entropy of Bernoulli shifts
:label: thm-entropy-of-bernoulli-shifts

Let $\nu$ be a probability measure on a countable set $A$, and let $p_a=\nu(\{a\})$ for $a\in A$. The one-sided and the two-sided Bernoulli
shift with the base $(A,\nu)$ have the entropy

$$
-\sum_{a\in A}p_a\log p_a\in[0,\infty] .
$$
:::

:::{prf:proof}
Let $Y=A^{\mathbb{N}}$ with $m=\nu^{\mathbb{N}}$, or $Y=A^{\mathbb{Z}}$ with $m=\nu^{\mathbb{Z}}$. The shift $\sigma$ of $Y$ preserves $m$
({prf:ref}`cor-bernoulli-shifts-are-ergodic`). Let $\zeta$ be the countable partition $x\mapsto x_0$ of $Y$. Then $\sigma^{-k}\zeta$ is the
map $x\mapsto x_k$. These maps generate the $\sigma$-algebra of $Y$. So $\zeta$ is a one-sided generator for $Y=A^{\mathbb{N}}$ and a
two-sided one for $Y=A^{\mathbb{Z}}$. By {prf:ref}`thm-independent-variables-and-products`(2) the partitions $\sigma^{-k}\zeta$ are
independent, and $\zeta$ has the distribution $\nu$, so that $H_m(\zeta)=-\sum_ap_a\log p_a$. By
{prf:ref}`cor-generators-with-independent-iterates` this is $h_m(\sigma)$.
:::

The points of an arbitrary base need not be measurable, and there can be uncountably many of them. Finite partitions of the base take the
place of the partition into points.

:::{prf:theorem} Entropy of Bernoulli shifts with an arbitrary base
:label: thm-entropy-of-bernoulli-shifts-with-arbitrary-base

Let $(A,\mathcal{C},\nu)$ be a probability space. The one-sided and the two-sided Bernoulli shift with the base $(A,\nu)$ have the entropy

$$
\sup_\eta H_\nu(\eta) ,
$$

where $\eta$ runs through the finite partitions of $A$.
:::

:::{prf:proof}
Let $Y=A^{\mathbb{N}}$ with $m=\nu^{\mathbb{N}}$, or $Y=A^{\mathbb{Z}}$ with $m=\nu^{\mathbb{Z}}$. The shift $\sigma$ of $Y$ preserves $m$
({prf:ref}`cor-bernoulli-shifts-are-ergodic`). The map $\zeta\colon Y\to A$ with $\zeta(x)=x_0$ is measure-preserving. Let $\eta$ be a
finite partition of $A$. Then $\zeta^{-1}\eta$ is a finite partition of $Y$, and $H_m(\zeta^{-1}\eta)=H_\nu(\eta)$. The partitions
$\sigma^{-k}(\zeta^{-1}\eta)$ are the maps $x\mapsto\eta(x_k)$, and they are independent for $k\in\mathbb{N}$ because the coordinates are
independent. So $h_m(\sigma,\zeta^{-1}\eta)=H_\nu(\eta)$ by {prf:ref}`thm-entropy-for-independent-iterates`. Hence the supremum $s$ in the
theorem is at most $h_m(\sigma)$.

Conversely let $\mathcal{R}$ be the algebra of sets that is generated by the sets $\{x\in Y:x_k\in C\}$ with $C\in\mathcal{C}$ and all
possible $k$. It generates the $\sigma$-algebra of $Y$. Let $\theta$ be a finite partition of $Y$ with atoms in $\mathcal{R}$. Its atoms are
formed by finitely many of the sets $\{x:x_k\in C\}$. Let $C_1,\dots,C_r$ be the sets $C$ that occur in them, let $n$ be the largest number
$|k|$ that occurs, and let $\eta$ be the finite partition $a\mapsto(1_{C_1}(a),\dots,1_{C_r}(a))$ of $A$. Then $\theta$ is refined by the
partition $\theta'\colon x\mapsto(\eta(x_k))_k$, where $k$ runs through the numbers from $0$ to $n$ if $Y=A^{\mathbb{N}}$ and from $-n$ to
$n$ if $Y=A^{\mathbb{Z}}$. Up to the names of the indices $\theta'$ is the iterated partition $(\zeta^{-1}\eta)^\sigma_{n+1}$ in the first
case, and $\sigma^{-n}\theta'$ is $(\zeta^{-1}\eta)^\sigma_{2n+1}$ in the second case. So
{prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2), (4), and (5) gives
$h_m(\sigma,\theta)\leq h_m(\sigma,\theta')=h_m(\sigma,\zeta^{-1}\eta)=H_\nu(\eta)\leq s$. By
{prf:ref}`thm-entropy-by-partitions-in-an-algebra` it follows that $h_m(\sigma)\leq s$.
:::

For example, let the base be the interval $[0,1]$ with Lebesgue measure. The partition into $N$ intervals of the length $\frac1N$ has the
entropy $\log N$, and so the entropy of the Bernoulli shift is infinite.

The Koopman operator does not distinguish the Bernoulli shifts. In the following proposition the condition on the dimension excludes only
the bases in which every measurable set has the measure $0$ or $1$.

:::{prf:proposition} Koopman operators of Bernoulli shifts
:label: prop-koopman-operators-of-bernoulli-shifts

Let $(A,\nu)$ and $(B,\varrho)$ be probability spaces for which the Hilbert spaces $L^2(\nu)$ and $L^2(\varrho)$ are separable and have at
least the dimension $2$. Then the Koopman operators on $L^2(\nu^{\mathbb{Z}})$ and $L^2(\varrho^{\mathbb{Z}})$ of the two-sided Bernoulli
shifts with these bases are unitarily equivalent.
:::

:::{prf:proof}
By {prf:ref}`thm-orthonormal-basis-existence`(2) the space $L^2(\nu)$ has an orthonormal basis $(e_j)_{j\in J}$ such that $0\in J$ and $e_0$
is the constant function $1$. The distance of two different elements is $\sqrt2$, and so $J$ is countable. It has at least two elements. Let
$E$ be the set of all maps $s\colon\mathbb{Z}\to J$ with $s_i=0$ for all but finitely many $i$. For $s\in E$ let

$$
e_s(x)=\prod_{i\in\mathbb{Z}}e_{s_i}(x_i)\qquad(x\in A^{\mathbb{Z}}) ,
$$

where only finitely many factors are not the constant function $1$.

We show that $(e_s)_{s\in E}$ is an orthonormal basis of $L^2(m)$ for $m=\nu^{\mathbb{Z}}$. The coordinates are independent for $m$ and have
the distribution $\nu$ ({prf:ref}`thm-independent-variables-and-products`(2)). So {prf:ref}`thm-expectation-of-independent-product` shows,
by induction on the number of the factors, that

$$
\int\prod_{i\in F}g_i(x_i)\,dm(x)=\prod_{i\in F}\int g_i\,d\nu
$$

for every finite set $F\subseteq\mathbb{Z}$ and all $g_i\in L^1(\nu)$. For $g_i=e_{s_i}\overline{e_{t_i}}$ this gives
$\langle e_s,e_t\rangle=\prod_i\langle e_{s_i},e_{t_i}\rangle$, which is $1$ for $s=t$ and $0$ otherwise. For $g_i=|f_i|^2$ it says that the
norm of the function $x\mapsto\prod_{i\in F}f_i(x_i)$ with $f_i\in L^2(\nu)$ is $\prod_{i\in F}\|f_i\|$. So this function depends
continuously on every $f_i$. If all $f_i$ are finite linear combinations of the functions $e_j$, then it is a linear combination of
functions $e_s$. Hence it always belongs to the closed linear span of these functions.

Let $f\in L^2(m)$ be orthogonal to all $e_s$. By what has been shown for $f_i=1_{C_i}$, the integral of $f$ over every set
$\{x:x_i\in C_i\text{ for }i\in F\}$ with measurable $C_i\subseteq A$ is $0$. These sets form a $\pi$-system that generates the
$\sigma$-algebra and contains the whole space. Let $g$ be the real or the imaginary part of $f$, and let $g^+$ and $g^-$ be its positive and
its negative part. The finite measures $C\mapsto\int_Cg^+\,dm$ and $C\mapsto\int_Cg^-\,dm$ agree on the $\pi$-system, and so they are equal
({prf:ref}`thm-uniqueness-of-measures`). For $C=\{g>0\}$ and $C=\{g<0\}$ this gives $g=0$ almost everywhere. So $f=0$, and $(e_s)_{s\in E}$
is an orthonormal basis by {prf:ref}`thm-orthonormal-basis-characterisation`.

The Koopman operator $U$ of the shift satisfies $Ue_s=e_{\tau(s)}$ with $\tau(s)_i=s_{i-1}$, because
$e_s(\sigma(x))=\prod_ie_{s_i}(x_{i+1})$. The map $\tau$ is a bijection of $E$. It fixes the constant map $0$. For every other $s\in E$ the
smallest $i$ with $s_i\neq0$ becomes larger by $1$ under $\tau$, and so the maps $\tau^k(s)$ with $k\in\mathbb{Z}$ are all different. The
set $E$ is countable. There are infinitely many orbits of $\tau$: choose $j\in J$ with $j\neq0$; for different $n\geq1$ the maps $s$ with
$s_0=s_n=j$ and $s_i=0$ for all other $i$ lie in different orbits. So the orbits outside of $\{0\}$ can be numbered by $n\in\mathbb{N}$, and
we choose an element in each of them. In this way we get an orthonormal basis of $L^2(m)$ that consists of the function $1$ and of functions
$f_{n,k}$ with $n\in\mathbb{N}$ and $k\in\mathbb{Z}$ such that

$$
U1=1\qquad\text{and}\qquad Uf_{n,k}=f_{n,k+1} .
$$

The space $L^2(\varrho^{\mathbb{Z}})$ has an orthonormal basis with the same properties for the other shift. The unitary operator that takes
one of these bases to the other one takes one Koopman operator to the other one.
:::

The entropy tells Bernoulli shifts apart whose Koopman operators are unitarily equivalent.

:::{prf:corollary} Bernoulli shifts that are not isomorphic
:label: cor-nonisomorphic-bernoulli-shifts

For every $h\in(0,\infty]$ there is a two-sided Bernoulli shift $B_h$ with countably many letters and with the entropy $h$. For $h\neq h'$
the shifts $B_h$ and $B_{h'}$ are not isomorphic modulo null sets, but their Koopman operators on $L^2$ are unitarily equivalent.
:::

:::{prf:proof}
For $h=\infty$ take the probabilities of {prf:ref}`ex-entropies-of-partitions`(3). Let $h<\infty$, and let $N\geq2$ be an integer with
$\log N\geq h$. For $0\leq t\leq1$ consider the base with $N$ letters that have the probabilities $1-t+\frac tN$ and, for all but one of
them, $\frac tN$. By {prf:ref}`thm-entropy-of-bernoulli-shifts` and {prf:ref}`lem-entropy-function`(1) the entropy of the Bernoulli shift is
a continuous function of $t$. It is $0$ for $t=0$ and $\log N$ for $t=1$. So it has the value $h$ for some $t$.

Since $h>0$, at least two letters of the base have positive probability. So the space $L^2$ of the base has at least the dimension $2$, and
it is separable, because the linear combinations of the indicator functions of the letters are dense in it
({prf:ref}`thm-density-simple-functions`(3)). The claims follow from {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` and
{prf:ref}`prop-koopman-operators-of-bernoulli-shifts`.
:::

For instance the two-sided Bernoulli shifts with two and with three letters of equal probability have the entropies $\log2$ and $\log3$, and
so they are not isomorphic modulo null sets. Conversely two-sided Bernoulli shifts with the same entropy are isomorphic modulo null sets if
their bases are standard Borel spaces: compare {prf:ref}`thm-ornstein`. For one-sided shifts this converse fails. If the number of the
letters is finite and every letter has positive probability, then an isomorphism preserves the number of the preimages of almost every
point.

:::{prf:example} One-sided Bernoulli shifts with the same entropy
:label: ex-one-sided-bernoulli-shifts-with-the-same-entropy

The one-sided Bernoulli shifts with the probabilities $\frac12,\frac18,\frac18,\frac18,\frac18$ and $\frac14,\frac14,\frac14,\frac14$ of the
letters both have the entropy $2\log2$. They are not isomorphic modulo null sets.
:::

:::{prf:proof}
The entropies are given by {prf:ref}`thm-entropy-of-bernoulli-shifts`. Let $A$ be a finite set, let $\nu$ be a probability measure on $A$
with $\nu(\{a\})>0$ for all $a\in A$, and let $m=\nu^{\mathbb{N}}$. The preimages of $x\in A^{\mathbb{N}}$ under $\sigma$ are the $|A|$
sequences $ax=(a,x_0,x_1,\dots)$ with $a\in A$. Let $N\subseteq A^{\mathbb{N}}$ be a null set, let $a\in A$, and let $M$ be the set of the
sequences $x$ with $ax\in N$. The set $\{x:x_0=a\}\cap\sigma^{-1}(M)$ is contained in $N$. Its measure is $\nu(\{a\})\,m(M)$, because $x_0$
and $\sigma(x)$ are independent and $\sigma$ preserves $m$. So $m(M)=0$. Hence for almost every $x$ no preimage of $x$ belongs to $N$.

Suppose that $\varphi\colon X_0\to Y_0$ is an isomorphism modulo null sets from the first shift to the second one. Since
$\varphi\circ\sigma=\sigma\circ\varphi$ on $X_0$ and $\varphi$ is bijective, it takes the preimages of $x\in X_0$ that belong to $X_0$
bijectively to the preimages of $\varphi(x)$ that belong to $Y_0$. By what has been shown, applied to the complements of $X_0$ and $Y_0$,
almost every $x\in X_0$ has five preimages in $X_0$, and almost every $y\in Y_0$ has four preimages in $Y_0$. Since $\varphi$ and
$\varphi^{-1}$ take null sets to null sets, there is $x\in X_0$ for which $x$ has five preimages in $X_0$ and $\varphi(x)$ has four in
$Y_0$. This is a contradiction.
:::

(sec-bm-markov)=
## Markov measures

In a Markov chain the distribution of the next letter depends on the present letter, but not on the letters before it. The shift preserves
the distribution of the chain if the letter at the time $1$ has the same distribution as the letter at the time $0$.

:::{prf:proposition} Markov chains and the shift
:label: prop-markov-chains-and-the-shift

Let $S$ be a nonempty countable set, and let $\pi_a\geq0$ and $p_{ab}\geq0$ be numbers for $a,b\in S$ with $\sum_a\pi_a=1$ and with
$\sum_bp_{ab}=1$ for every $a\in S$. There is exactly one probability measure $m$ on $S^{\mathbb{N}}$ with

$$
m(\{x:x_0=a_0,\dots,x_n=a_n\})=\pi_{a_0}p_{a_0a_1}p_{a_1a_2}\cdots p_{a_{n-1}a_n}
$$

for all $n\in\mathbb{N}$ and all $a_0,\dots,a_n\in S$. It is invariant under the shift if and only if $\sum_{a\in S}\pi_ap_{ab}=\pi_b$ for
every $b\in S$.
:::

:::{prf:proof}
By {prf:ref}`ex-kernels`(3) there is a probability kernel $\kappa$ from $S$ to $S$ with $\kappa(a)(\{b\})=p_{ab}$. By
{prf:ref}`cor-existence-of-markov-chains` there is a Markov chain $\xi_0,\xi_1,\dots$ with this transition kernel for which $\xi_0$ has the
distribution $(\pi_a)$. Let $m$ be the distribution of the sequence. For $n=0$ the formula holds. If it holds for $n$, then the definition
of a Markov chain gives

$$
\begin{aligned}
P(\xi_0=a_0,\dots,\xi_{n+1}=a_{n+1})&=\int_{\{\xi_0=a_0,\dots,\xi_n=a_n\}}\kappa(\xi_n)(\{a_{n+1}\})\,dP\\
&=P(\xi_0=a_0,\dots,\xi_n=a_n)\,p_{a_na_{n+1}} ,
\end{aligned}
$$

and so it holds for $n+1$. The sets $\{x:x_0=a_0,\dots,x_n=a_n\}$ together with the empty set form a $\pi$-system that generates the
$\sigma$-algebra of $S^{\mathbb{N}}$. So the measure is unique ({prf:ref}`thm-uniqueness-of-measures`).

For $a_0,\dots,a_n\in S$ the set of the sequences $x$ with $\sigma(x)_0=a_0,\dots,\sigma(x)_n=a_n$ is the disjoint union over $b\in S$ of
the sets of the $x$ with $x_0=b$, $x_1=a_0,\dots,x_{n+1}=a_n$. So its measure is
$\big(\sum_b\pi_bp_{ba_0}\big)p_{a_0a_1}\cdots p_{a_{n-1}a_n}$. If the condition holds, then this is the measure that $m$ gives to the set
of the sequences that begin with $a_0,\dots,a_n$. So the image of $m$ under $\sigma$ satisfies the formula, and it is $m$ by the uniqueness.
If $m$ is invariant, then the case $n=0$ is the condition.
:::

:::{prf:definition} Markov measures
:label: def-markov-measure

Let $S$ be a nonempty countable set, let $P=(p_{ab})_{a,b\in S}$ be a matrix with $p_{ab}\geq0$ and $\sum_bp_{ab}=1$ for every $a\in S$, and
let $\pi=(\pi_a)_{a\in S}$ be a *stationary distribution* of $P$, that is, a row with $\pi_a\geq0$, $\sum_a\pi_a=1$, and $\pi P=\pi$. The
measure $m$ of {prf:ref}`prop-markov-chains-and-the-shift` is the *one-sided Markov measure* of $(\pi,P)$, and its two-sided extension
$\hat m$ is the *two-sided Markov measure* of $(\pi,P)$. The shift of $S^{\mathbb{N}}$ with $m$ and the shift of $S^{\mathbb{Z}}$ with
$\hat m$ are the *one-sided* and the *two-sided Markov shift* of $(\pi,P)$.
:::

By {prf:ref}`prop-two-sided-extension-of-an-invariant-measure` the two-sided Markov measure is given by

$$
\hat m(\{x:x_c=a_0,\dots,x_{c+n}=a_n\})=\pi_{a_0}p_{a_0a_1}\cdots p_{a_{n-1}a_n}
$$

for all $c\in\mathbb{Z}$, $n\in\mathbb{N}$, and $a_0,\dots,a_n\in S$. If $S$ is finite, then every such matrix $P$ has a stationary
distribution, and only one if $P$ is irreducible ({prf:ref}`thm-stationary-distributions`). If all rows of $P$ are equal to $\pi$, then the
Markov shifts are the Bernoulli shifts with the base $(S,\pi)$.

Each new letter adds the mean of the entropies of the rows of $P$ to the entropy of the initial word.

:::{prf:lemma} Entropy of the initial words
:label: lem-entropy-of-initial-words-of-a-markov-chain

Let $S$ be a nonempty countable set, and let $m$ be the one-sided Markov measure of $(\pi,P)$ on $S^{\mathbb{N}}$. Let

$$
H(\pi)=-\sum_{a\in S}\pi_a\log\pi_a\qquad\text{and}\qquad H(P_a)=-\sum_{b\in S}p_{ab}\log p_{ab}\qquad(a\in S)
$$

be the entropies in $[0,\infty]$ of the stationary distribution and of the rows $P_a=(p_{ab})_{b\in S}$ of $P$. For every $n\in\mathbb{N}$
the partition of $S^{\mathbb{N}}$ according to the first $n+1$ letters $(x_0,\dots,x_n)$ has the entropy

$$
H(\pi)+n\sum_{a\in S}\pi_aH(P_a)\in[0,\infty] .
$$
:::

:::{prf:proof}
For $w=(a_0,\dots,a_n)\in S^{n+1}$ let $m(w)$ be the measure of the set of the sequences that begin with $w$, and let
$H_n=\sum_{w\in S^{n+1}}\varphi(m(w))$. Then $H_0=H(\pi)$. By {prf:ref}`lem-entropy-function`(2) we have
$\varphi(m(w)p_{a_nb})=m(w)\varphi(p_{a_nb})+p_{a_nb}\varphi(m(w))$ for $b\in S$. The sum over $b\in S$ and over $w$ is

$$
H_{n+1}=\sum_{w\in S^{n+1}}m(w)H(P_{a_n})+H_n=\sum_{a\in S}\pi_aH(P_a)+H_n ,
$$

because the set of the sequences with $x_n=a$ has the measure $\pi_a$, by the invariance of $m$. The claim follows by induction.
:::

:::{prf:theorem} Entropy of Markov shifts with countably many letters
:label: thm-entropy-of-markov-shifts-with-countably-many-letters

Let $S$ be a nonempty countable set, and let $m$ and $\hat m$ be the one-sided and the two-sided Markov measure of $(\pi,P)$ on
$S^{\mathbb{N}}$ and on $S^{\mathbb{Z}}$. If $-\sum_a\pi_a\log\pi_a<\infty$, then

$$
h_m(\sigma)=h_{\hat m}(\sigma)=-\sum_{a,b\in S}\pi_ap_{ab}\log p_{ab}\leq-\sum_{a\in S}\pi_a\log\pi_a .
$$
:::

:::{prf:proof}
Let $H(\pi)$ and $H(P_a)$ be as in {prf:ref}`lem-entropy-of-initial-words-of-a-markov-chain`, and let $K=\sum_a\pi_aH(P_a)$. By the lemma
the partition according to the first two letters has the entropy $H(\pi)+K$. Both letters have the distribution $\pi$, and so this is at
most $2H(\pi)$ ({prf:ref}`cor-subadditivity-of-entropy`). Hence $K\leq H(\pi)<\infty$. By {prf:ref}`thm-entropy-of-shift-invariant-measures`
the numbers $h_m(\sigma)$ and $h_{\hat m}(\sigma)$ are the limit of the entropies of the partitions according to the first $n+1$ letters,
divided by $n+1$. By the lemma these quotients are $\frac{H(\pi)+nK}{n+1}$, and they converge to $K$.
:::

For a finite set of letters the condition is always satisfied.

:::{prf:theorem} Entropy of Markov shifts
:label: thm-measure-entropy-of-markov-shifts

Let $S$ be a finite nonempty set, and let $m$ be the one-sided Markov measure of $(\pi,P)$ on $S^{\mathbb{N}}$. Then

$$
h_m(\sigma)=-\sum_{a,b\in S}\pi_ap_{ab}\log p_{ab} .
$$
:::

:::{prf:proof}
The sum $-\sum_a\pi_a\log\pi_a$ is finite, and so this is a case of {prf:ref}`thm-entropy-of-markov-shifts-with-countably-many-letters`.
:::

By the same theorem the two-sided Markov shift of $(\pi,P)$ has the same entropy.

(sec-bm-perron-frobenius)=
## Positive eigenvectors of irreducible matrices

By {prf:ref}`thm-perron-frobenius-nonnegative` the spectral radius $r(T)$ of a nonnegative matrix $T$ is an eigenvalue, and it has an
eigenvector with nonnegative entries. If $T$ is irreducible, then the entries of this eigenvector are positive, and it is unique up to a
factor.

:::{prf:theorem} Perron–Frobenius theorem for irreducible matrices
:label: thm-perron-frobenius-for-irreducible-matrices

Let $I$ be a finite nonempty set, and let $T$ be an irreducible nonnegative matrix with rows and columns indexed by $I$.

1. We have $r(T)>0$, and there is a vector $v\in\mathbb{R}^I$ with positive entries and $Tv=r(T)v$. Every vector $w\in\mathbb{C}^I$ with
   $Tw=r(T)w$ is a multiple of $v$.
1. If $w\in\mathbb{R}^I$ is a vector with nonnegative entries, $w\neq0$, and $Tw=\mu w$ for some $\mu\in\mathbb{R}$, then $\mu=r(T)$, and
   all entries of $w$ are positive.
1. There is a row $u$ with positive entries and $uT=r(T)u$, and it is unique up to a positive factor among the rows with positive entries
   that are eigenvectors of $T$ from the left.
:::

:::{prf:proof}
(2) Let $j\in I$ with $w_j>0$, and let $i\in I$. By {prf:ref}`thm-irreducible-matrix-powers` there is $k\geq1$ with $(T^k)_{ij}>0$. So
$\mu^kw_i=(T^kw)_i\geq(T^k)_{ij}w_j>0$, and hence $w_i>0$. All entries of $w$ are therefore positive. By
{prf:ref}`cor-positive-eigenvectors` we have $\mu=r(T)$, and $\mu\neq0$ because $\mu^kw_i>0$.

(1) By {prf:ref}`thm-perron-frobenius-nonnegative` there is a vector $v\neq0$ with nonnegative entries and $Tv=r(T)v$. By (2) its entries
are positive, and $r(T)\neq0$. So $r(T)>0$. Let $w\in\mathbb{C}^I$ with $Tw=r(T)w$. Since $T$ and $r(T)$ are real, the real and the
imaginary part of $w$ satisfy the same equation. So we can assume that $w\in\mathbb{R}^I$. Let $t$ be the smallest of the numbers
$\frac{w_i}{v_i}$ with $i\in I$. The vector $w-tv$ has nonnegative entries, one of them is $0$, and $T(w-tv)=r(T)(w-tv)$. By (2) it is $0$,
and so $w=tv$.

(3) The transposed matrix is irreducible ({prf:ref}`prop-irreducible-matrix-transpose`(1)), and it has the same eigenvalues as $T$. So (3)
follows from (1) and (2) for the transposed matrix.
:::

The irreducibility cannot be omitted. For the matrix with the rows $(1,1)$ and $(0,1)$ the eigenvectors for $r(T)=1$ are the multiples of
the first unit vector, and none of them has only positive entries.

(sec-bm-parry)=
## The Parry measure

Let $T$ be an irreducible matrix with entries in $\{0,1\}$. There is a stationary Markov chain in which exactly the transitions that $T$
allows have positive probability, and in which all allowed words of a given length with the same first and the same last letter have the
same probability. It is found from the positive eigenvectors.

:::{prf:proposition} The Markov chain of an irreducible matrix
:label: prop-markov-chain-of-an-irreducible-matrix

Let $A$ be a finite nonempty set, let $T=(t_{ab})_{a,b\in A}$ be an irreducible matrix with entries in $\{0,1\}$, and let $\lambda=r(T)$.
Let $v=(v_a)$ be a vector and $u=(u_a)$ a row, both with positive entries, such that $Tv=\lambda v$, $uT=\lambda u$, and $\sum_au_av_a=1$;
by {prf:ref}`thm-perron-frobenius-for-irreducible-matrices` there are such $u$ and $v$. Let

$$
\pi_a=u_av_a\qquad\text{and}\qquad p_{ab}=\frac{t_{ab}v_b}{\lambda v_a}\qquad(a,b\in A) .
$$

Then $\pi_a>0$, $\sum_a\pi_a=1$, $\sum_bp_{ab}=1$, and $\sum_a\pi_ap_{ab}=\pi_b$ for all $a,b\in A$, and $p_{ab}>0$ if and only if
$t_{ab}=1$. The numbers $\pi_a$ and $p_{ab}$ do not depend on the choice of $u$ and $v$.
:::

:::{prf:proof}
We have $\lambda>0$ by {prf:ref}`thm-perron-frobenius-for-irreducible-matrices`(1). So

$$
\sum_bp_{ab}=\frac{(Tv)_a}{\lambda v_a}=1\qquad\text{and}\qquad\sum_a\pi_ap_{ab}=\frac1\lambda\sum_au_at_{ab}v_b=\frac{(uT)_bv_b}\lambda=\pi_b .
$$

The sum of the numbers $\pi_a$ is $1$ by assumption, and the claims on the signs hold because $\lambda$ and all entries of $u$ and $v$ are
positive. If $u'$ and $v'$ are another choice, then $u'=cu$ and $v'=dv$ with $c,d>0$ by
{prf:ref}`thm-perron-frobenius-for-irreducible-matrices`, and $cd=1$ by the normalisation. The factors cancel in the formulas.
:::

:::{prf:definition} Parry measure
:label: def-parry-measure

Let $A$ be a finite nonempty set, and let $T$ be an irreducible matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$.
The *one-sided* and the *two-sided Parry measure* of $T$ are the one-sided and the two-sided Markov measure of the distribution $\pi$ and
the matrix $P$ of {prf:ref}`prop-markov-chain-of-an-irreducible-matrix`.
:::

:::{prf:proposition} Cylinders of the Parry measure
:label: prop-cylinders-of-the-parry-measure

Let $T$, $\lambda$, $u$, and $v$ be as in {prf:ref}`prop-markov-chain-of-an-irreducible-matrix`, let $m$ be the one-sided Parry measure of
$T$, and let $n\in\mathbb{N}$ and $a_0,\dots,a_n\in A$. If the word $a_0a_1\cdots a_n$ is admissible for $T$, then

$$
m(\{x:x_0=a_0,\dots,x_n=a_n\})=\frac{u_{a_0}v_{a_n}}{\lambda^n} .
$$

Otherwise this set is a null set.
:::

:::{prf:proof}
By {prf:ref}`prop-markov-chains-and-the-shift` the measure is

$$
u_{a_0}v_{a_0}\prod_{k=0}^{n-1}\frac{t_{a_ka_{k+1}}v_{a_{k+1}}}{\lambda v_{a_k}}=\frac{u_{a_0}v_{a_n}}{\lambda^n}\prod_{k=0}^{n-1}t_{a_ka_{k+1}} .
$$

The last product is $1$ if the word is admissible, and $0$ otherwise.
:::

By {prf:ref}`prop-two-sided-extension-of-an-invariant-measure` the two-sided Parry measure has the same values on the sets
$\{x:x_c=a_0,\dots,x_{c+n}=a_n\}$ with $c\in\mathbb{Z}$.

:::{prf:proposition} The Parry measure on the topological Markov shift
:label: prop-parry-measure-on-the-topological-markov-shift

Let $T$ be an irreducible matrix with entries in $\{0,1\}$ and with rows and columns indexed by a finite nonempty set $A$, and let $m$ and
$\hat m$ be the one-sided and the two-sided Parry measure of $T$. Then $m(X_T^+)=1$ and $\hat m(X_T)=1$.
:::

:::{prf:proof}
Let $T=(t_{ab})_{a,b\in A}$. The complement of $X_T^+$ in $A^{\mathbb{N}}$ is the union of the countably many sets $\{x:x_n=a,\,x_{n+1}=b\}$
with $n\in\mathbb{N}$ and $t_{ab}=0$. By the invariance of $m$ and {prf:ref}`prop-markov-chains-and-the-shift` such a set has the measure
$\pi_ap_{ab}$, which is $0$ by {prf:ref}`prop-markov-chain-of-an-irreducible-matrix`. By
{prf:ref}`prop-two-sided-extension-of-an-invariant-measure` the same holds for $\hat m$ and the sets with $n\in\mathbb{Z}$, whose union is
the complement of $X_T$ in $A^{\mathbb{Z}}$.
:::

So $m$ and $\hat m$ are also regarded as measures on $X_T^+$ and on $X_T$. There they give every nonempty open set a positive measure,
because such a set contains a nonempty set that is described by an admissible word in finitely many successive coordinates.

:::{prf:theorem} Entropy of the Parry measure
:label: thm-entropy-of-the-parry-measure

Let $T$ be an irreducible matrix with entries in $\{0,1\}$ and with rows and columns indexed by a finite nonempty set $A$, and let $m$ and
$\hat m$ be the one-sided and the two-sided Parry measure of $T$. Then

$$
h_m(\sigma)=h_{\hat m}(\sigma)=\log r(T) .
$$
:::

:::{prf:proof}
Let $\lambda$, $u$, and $v$ be as in {prf:ref}`prop-markov-chain-of-an-irreducible-matrix`, and let $c$ be the largest of the numbers
$|\log(u_av_b)|$ with $a,b\in A$. For $w=(a_0,\dots,a_n)\in A^{n+1}$ let $m(w)$ be the measure of the set of the sequences that begin with
$w$. If $m(w)>0$, then $-\log m(w)=n\log\lambda-\log(u_{a_0}v_{a_n})$ by {prf:ref}`prop-cylinders-of-the-parry-measure`. We multiply this
equation by $m(w)$ and take the sum over $w$. Since the numbers $m(w)$ have the sum $1$, we get

$$
\Big|-\sum_{w\in A^{n+1}}m(w)\log m(w)-n\log\lambda\Big|\leq c .
$$

We divide by $n+1$ and let $n\to\infty$. By {prf:ref}`thm-entropy-of-shift-invariant-measures` the first term converges to
$h_m(\sigma)=h_{\hat m}(\sigma)$, and so both numbers are $\log\lambda$.
:::

By {prf:ref}`thm-entropy-of-markov-shifts` the number $\log r(T)$ is also the topological entropy of the shift on $X_T^+$ and on $X_T$. So
the Parry measures are measures of maximal entropy in the following sense.

:::{prf:definition} Measures of maximal entropy
:label: def-measure-of-maximal-entropy

Let $X$ be a compact metrizable space with its uniform structure ({prf:ref}`thm-compact-uniformity`), and let $f\colon X\to X$ be a
continuous map. A *measure of maximal entropy* of $f$ is a Borel probability measure $\mu$ on $X$ that is invariant under $f$ and satisfies
$h_\mu(f)=h(f,X)$.
:::

For a subshift over a finite alphabet the entropy of every invariant measure is at most the topological entropy
({prf:ref}`cor-measure-entropy-of-subshifts`). So if a subshift has a measure of maximal entropy, then the measures of maximal entropy are
exactly the invariant probability measures whose entropy is as large as possible.

:::{prf:corollary} The Parry measure has maximal entropy
:label: cor-parry-measure-has-maximal-entropy

Let $T=(t_{ab})_{a,b\in A}$ be an irreducible matrix with entries in $\{0,1\}$, for a finite nonempty set $A$. The two-sided Parry measure
of $T$ is a measure of maximal entropy of the shift on $X_T$.
:::

:::{prf:proof}
Let $\hat m$ be the Parry measure. By {prf:ref}`prop-parry-measure-on-the-topological-markov-shift` the identity map of $X_T$ is an
isomorphism modulo null sets from the shift of $A^{\mathbb{Z}}$ with $\hat m$ to its restriction to $X_T$. So both have the same entropy
({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`). It is $\log r(T)$ by {prf:ref}`thm-entropy-of-the-parry-measure`, and
$h(\sigma,X_T)=\log r(T)$ by {prf:ref}`thm-entropy-of-markov-shifts`.
:::

Together with the bound for the invariant measures of subshifts this determines the largest entropy of an invariant measure, on the
one-sided and on the two-sided topological Markov shift.

:::{prf:corollary} Largest entropy on a topological Markov shift
:label: cor-largest-entropy-on-a-topological-markov-shift

Let $T$ be an irreducible matrix with entries in $\{0,1\}$ and with rows and columns indexed by a finite nonempty set. Every Borel
probability measure $m$ on $X_T^+$ or on $X_T$ that is invariant under the shift satisfies

$$
h_m(\sigma)\leq\log r(T) .
$$

There is equality for the one-sided Parry measure on $X_T^+$ and for the two-sided Parry measure on $X_T$.
:::

:::{prf:proof}
The sets $X_T^+$ and $X_T$ are subshifts ({prf:ref}`prop-markov-shifts-are-subshifts`), and the topological entropy of the shift on them is
$\log r(T)$ ({prf:ref}`thm-entropy-of-markov-shifts`). So the inequality is {prf:ref}`cor-measure-entropy-of-subshifts`. By
{prf:ref}`prop-parry-measure-on-the-topological-markov-shift` the identity maps of $X_T^+$ and of $X_T$ are isomorphisms modulo null sets
from the shifts of all sequences with the Parry measures to their restrictions. So the restrictions have the entropy $\log r(T)$ by
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` and {prf:ref}`thm-entropy-of-the-parry-measure`.
:::

(sec-bm-examples)=
## Examples

With two letters all these measures and their entropies can be written down.

:::{prf:example} Markov measures with two letters
:label: ex-markov-measures-with-two-letters

The rows and the columns of the matrices are indexed by $0$ and $1$ in this order.

1. Let $s,t\in[0,1]$ with $s+t>0$. The matrix $P=\begin{pmatrix}1-s&s\\t&1-t\end{pmatrix}$ has the stationary distribution
   $\pi=\big(\frac t{s+t},\frac s{s+t}\big)$, and the entropy of its Markov shifts is

   $$
   \frac{t\,(\varphi(s)+\varphi(1-s))+s\,(\varphi(t)+\varphi(1-t))}{s+t} .
   $$

   For $s+t=1$ they are Bernoulli shifts. For $s=t=1$ the entropy is $0$, and the measure is concentrated on the two sequences in which $0$
   and $1$ alternate.
1. Let $T=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, so that $X_T$ is the golden mean shift, and let $\lambda=\frac{1+\sqrt5}2$. The Parry
   measure of $T$ is the Markov measure of

   $$
   \pi=\Big(\frac{\lambda^2}{1+\lambda^2},\frac1{1+\lambda^2}\Big)\qquad\text{and}\qquad
   P=\begin{pmatrix}\frac1\lambda&\frac1{\lambda^2}\\1&0\end{pmatrix} .
   $$

   Its entropy is $\log\lambda$.
1. If all entries of $T$ are $1$, then the Parry measures of $T$ are the Bernoulli measures with $\pi_0=\pi_1=\frac12$, and their entropy is
   $\log2$.
:::

:::{prf:proof}
(1) The equation $\pi P=\pi$ holds because $\pi_0s=\pi_1t$. The entropy is given by {prf:ref}`thm-measure-entropy-of-markov-shifts` and
{prf:ref}`thm-entropy-of-the-two-sided-extension`. For $s+t=1$ both rows of $P$ are $(t,s)=\pi$. For $s=t=1$ the words $00$ and $11$ have
the measure $0$.

(2) We have $\lambda^2=\lambda+1$. So the vector $v$ with the entries $\lambda$ and $1$ satisfies $Tv=\lambda v$, and $r(T)=\lambda$ by
{prf:ref}`cor-positive-eigenvectors`. Since $T$ is symmetric, $u=\frac1{1+\lambda^2}(\lambda,1)$ satisfies $uT=\lambda u$, and
$\sum_au_av_a=1$. The formulas of {prf:ref}`prop-markov-chain-of-an-irreducible-matrix` give $\pi$ and $P$, and
{prf:ref}`thm-entropy-of-the-parry-measure` gives the entropy.

(3) Here $r(T)=2$, and the vectors with equal entries are eigenvectors. So all $p_{ab}$ and $\pi_a$ are $\frac12$.
:::

By item (1) of the example with $t=1$ the Markov measures on the golden mean shift have the entropies $\frac{\varphi(s)+\varphi(1-s)}{1+s}$
with $0\leq s\leq1$. By {prf:ref}`cor-largest-entropy-on-a-topological-markov-shift` the largest one among these numbers is
$\log\lambda\approx0.481$, which belongs to $s=\lambda^{-2}$. For $s=\frac12$ the entropy is $\frac23\log2\approx0.462$.

% history

In 1948 Shannon defined the entropy of a source that is described by a Markov process with finitely many states as the mean value
$-\sum_{i,j}P_ip_i(j)\log p_i(j)$, where $P_i$ is the probability of the state $i$ and $p_i(j)$ the probability that the symbol $j$ is
produced in this state, and added that this is $-\sum_ip_i\log p_i$ if successive symbols are independent and have the probabilities $p_i$
(Section 7, p. 396 of {cite}`Shannon1948`). The paper also has the transition probabilities of the Parry measure. For a discrete channel
with finitely many states, whose symbols may have different durations, Shannon gives the transition probabilities for which the entropy per
unit of time is as large as possible and equal to the capacity of the channel, in terms of a solution of a system of linear equations
(Theorem 8, p. 400 of {cite}`Shannon1948`). If all durations are $1$, then these equations say that the solution is an eigenvector, the
capacity is the logarithm of the eigenvalue, and the transition probabilities are those of
{prf:ref}`prop-markov-chain-of-an-irreducible-matrix`.

Whether the two-sided Bernoulli shifts with two and with three letters of equal probability are isomorphic was an open question of ergodic
theory, which Ornstein ascribes to the lectures of Halmos (p. 338 of {cite}`Ornstein1970`). That the Koopman operators of any two Bernoulli
shifts are unitarily equivalent was known in 1943, according to Walters, whose book indicates a proof by an orthonormal basis of the kind
that is used on this page (pp. 65–66 of {cite}`Walters1982`). Kolmogorov answered the question in 1958 with the entropy, for which the note
gives the value $-\sum p_i\log p_i$ for countably many letters and every value in $(0,\infty]$ (§ 3, pp. 863–864 of {cite}`Kolmogorov1958`).
The proof that this number is an invariant of these shifts was completed in 1959 (pp. 754–755 of {cite}`Kolmogorov1959`); compare the
History of [](#sec-kolmogorov-sinai-entropy).

In 1959 Meshalkin proved that two-sided Bernoulli shifts with finitely many letters and with the same entropy are isomorphic if all
probabilities of both have the form $p^{-k}$ with integers $k$ and one integer $p$. The example of the paper has the probabilities
$\frac14,\frac14,\frac14,\frac14$ and $\frac12,\frac18,\frac18,\frac18,\frac18$ (Theorem 2 and the text before it, p. 41 of
{cite}`Meshalkin1959`); compare {prf:ref}`ex-one-sided-bernoulli-shifts-with-the-same-entropy` for the one-sided shifts with these
probabilities. Ornstein also reports on a paper of Blum and Hanson, with a similar condition on the probabilities, and on a theorem of
Sinai, by which of two Bernoulli shifts with the same entropy each is a factor of the other one (p. 338 of {cite}`Ornstein1970`). We have
not seen these two papers. In 1970 Ornstein proved that two-sided Bernoulli shifts with finitely many letters are isomorphic if they have
the same entropy (p. 337 of {cite}`Ornstein1970`). Walters's book states this for all bases that are Lebesgue spaces (Theorem 4.28, p. 105
of {cite}`Walters1982`).

In the same book the entropy of the Bernoulli shifts and of the Markov shifts with finitely many letters is an application of the
Kolmogorov–Sinai theorem, for Markov shifts under the assumption that all $\pi_a$ are positive (Theorems 4.26 and 4.27, pp. 102–103, and p.
22 of {cite}`Walters1982`). The one-sided shifts are mentioned there. The book also shows that the Bernoulli shift with the base $(0,1]$ has
infinite entropy (p. 103 of {cite}`Walters1982`), and it remarks that the entropy of a two-sided Bernoulli shift with an arbitrary base is
finite if and only if the base has a countable partition of finite entropy that generates its $\sigma$-algebra modulo null sets (p. 105 of
{cite}`Walters1982`). The book of Kerr and Li determines the entropy of the Bernoulli actions of countable amenable groups (Theorem 9.9 and
the text after it, p. 201 of {cite}`KerrLi2016`).

The two-sided Parry measure is the only measure of maximal entropy of the shift on $X_T$. Walters's book proves this together with
{prf:ref}`cor-parry-measure-has-maximal-entropy`, calls the measure the Parry measure, and ascribes the theorem to Parry (Theorem 8.10 and
the text before it, pp. 194–196 of {cite}`Walters1982`); before that it treats the full shift, where the only measure of maximal entropy is
the Bernoulli measure with equal probabilities (Theorem 8.9, p. 194 of {cite}`Walters1982`). Marcus states the same for the edge shifts of
irreducible digraphs, and writes that the construction of the measure is effectively due to Shannon and the uniqueness to a paper of Parry
of 1964 (p. 446, with Theorem 19 of {cite}`Marcus2023`). In this paper Parry considered stochastic processes with finitely many states and
the growth rate of the number of their words of positive probability (pp. 62–63 of {cite}`Parry1964`); we have not seen the part on the
measure. The history of the Perron–Frobenius theorem is told on [](#sec-topological-entropy-of-shifts). Walters's book quotes, for
irreducible matrices, that the largest eigenvalue is simple and has a positive eigenvector on each side (Theorem 0.16, p. 16 of
{cite}`Walters1982`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The files on entropy are in the directory
`TauCeti/Dynamics/Ergodic/MeasureEntropy`: independent iterates in `Independent.lean`, Bernoulli shifts with countably many letters in
`Bernoulli.lean`, Markov shifts in `Markov.lean`, and the Parry measure in `Parry.lean` and `Parry/TwoSided.lean`. A Markov chain is given
there by a probability measure and a kernel on a countable space, and the Parry measure by an eigenvalue with a positive left and a positive
right eigenvector that need not be normalised; the irreducibility is only used for the existence and the uniqueness of these data. For
irreducible matrices the positive eigenvectors are in `TauCeti/LinearAlgebra/Matrix/PerronFrobenius/Irreducible.lean`. The entropy of
Bernoulli shifts with an arbitrary base and of Markov shifts with infinitely many letters, the Koopman operators of Bernoulli shifts, and
{prf:ref}`ex-one-sided-bernoulli-shifts-with-the-same-entropy` are not formalised in these files.
