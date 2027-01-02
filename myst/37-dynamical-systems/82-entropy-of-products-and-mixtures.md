(sec-entropy-of-products-and-mixtures)=
# Entropy of products and mixtures

The Kolmogorov–Sinai entropy of the product of two maps that preserve probability measures is the sum of their entropies, and for a fixed
map the entropy is an affine function of the invariant probability measure. More generally, on a space with a countably generated
$\sigma$-algebra the entropy of a mixture of invariant probability measures is the mean value of their entropies, also if there are
infinitely many of them. So the entropy of an invariant probability measure on a standard Borel space is the mean value of the entropies of
its ergodic components. For example, choose a number $k\geq2$ at random, with the probabilities $p_k$, and then a point of the circle with
the uniform distribution, and multiply its angle by $k$ again and again. This map has the entropy $\sum_kp_k\log k$. The sum can be
infinite, although for each single $k$ the entropy is the finite number $\log k$.

This page contains, as its main results, the bound for the entropy of an arbitrary invariant probability measure on a product by the sum of
the entropies of its marginals ({prf:ref}`thm-entropy-of-joinings`); the formula for the entropy of a product
({prf:ref}`thm-measure-entropy-of-products`); the theorem that the entropy is affine in the measure
({prf:ref}`thm-entropy-is-affine-in-the-measure`); Jacobs' formula for mixtures of invariant probability measures on a countably generated
space ({prf:ref}`thm-entropy-of-mixtures`); and its consequence for the ergodic components on a standard Borel space
({prf:ref}`cor-entropy-of-ergodic-components`).

It also contains the entropy of a product with respect to a product of partitions ({prf:ref}`prop-entropy-of-product-partitions`); an
estimate that compares the entropy of long blocks for an arbitrary probability measure with the entropy of short blocks for its orbit
average ({prf:ref}`thm-entropy-of-orbit-averages`); an example which shows that Jacobs' formula fails on some spaces that are not countably
generated ({prf:ref}`ex-entropy-of-a-mixture-without-countable-generation`); and the example of the random multiplication
({prf:ref}`ex-mixture-of-multiplications`).

**Conventions.** The conventions are those of [](#sec-entropy-of-partitions) and [](#sec-kolmogorov-sinai-entropy). In particular
$H_\mu(\xi)$ is the entropy of a countable partition $\xi$, $\xi^T_n$ is the join of the partitions $T^{-k}\xi$ with $0\leq k<n$,
$h_\mu(T,\xi)$ is the entropy of $T$ with respect to $\xi$, and $h_\mu(T)$ is the Kolmogorov–Sinai entropy. These are elements of
$[0,\infty]$, and $0\cdot\infty=0$. For maps $T\colon X\to X$ and $S\colon Y\to Y$ let $T\times S$ be the map $(x,y)\mapsto(T(x),S(y))$ of
$X\times Y$, and let $\pi_X$ and $\pi_Y$ be the projections of $X\times Y$. The marginals of a probability measure $\varrho$ on $X\times Y$
are its images under $\pi_X$ and $\pi_Y$. The function $\varphi$ with $\varphi(0)=0$ and $\varphi(t)=-t\log t$ for $t>0$ is that of
{prf:ref}`lem-entropy-function`.

(sec-pm-products)=
## Products

Two maps that are observed side by side and do not influence each other bring together the sum of what each of them brings. We begin with
the entropy with respect to a product of two partitions.

:::{prf:proposition} Products of partitions
:label: prop-entropy-of-product-partitions

Let $T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps that preserve the probability measures $\mu$ and $\nu$, let
$\xi=(A_i)_{i\in I}$ and $\eta=(B_j)_{j\in J}$ be countable partitions of $X$ and $Y$, and let
$\xi\times\eta=(A_i\times B_j)_{(i,j)\in I\times J}$, which is a countable partition of $X\times Y$. Then

$$
H_{\mu\otimes\nu}\big((\xi\times\eta)^{T\times S}_n\big)=H_\mu(\xi^T_n)+H_\nu(\eta^S_n)
$$

for every $n\in\mathbb{N}$, and $h_{\mu\otimes\nu}(T\times S,\xi\times\eta)=h_\mu(T,\xi)+h_\nu(S,\eta)$.
:::

:::{prf:proof}
The partition $\xi\times\eta$ is the join of $\pi_X^{-1}\xi$ and $\pi_Y^{-1}\eta$. So, up to the names of the indices, the iterated
partition $(\xi\times\eta)^{T\times S}_n$ is the join of $\pi_X^{-1}(\xi^T_n)$ and $\pi_Y^{-1}(\eta^S_n)$. These two partitions are
independent for $\mu\otimes\nu$, since $(\mu\otimes\nu)(A\times B)=\mu(A)\nu(B)$. So the first equation follows from
{prf:ref}`cor-entropy-of-independent-partitions` and, because the projections are measure-preserving, from
{prf:ref}`prop-entropy-under-measure-preserving-maps`. By {prf:ref}`thm-entropy-of-a-partition-as-a-limit` it gives the second one for
$n\to\infty$, since $T\times S$ preserves $\mu\otimes\nu$.
:::

The next theorem holds for every invariant probability measure on the product, and not only for product measures. If the two coordinates
depend on each other, then the entropy can be smaller than the sum.

:::{prf:theorem} Entropy of an invariant measure on a product
:label: thm-entropy-of-joinings

Let $T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps, let $\varrho$ be a probability measure on $X\times Y$ that is invariant under
$T\times S$, and let $\mu$ and $\nu$ be its marginals. They are invariant under $T$ and $S$.

1. We have $h_\varrho(T\times S)\leq h_\mu(T)+h_\nu(S)$.
1. If $h_\mu(T)=0$, then $h_\varrho(T\times S)=h_\nu(S)$.
:::

:::{prf:proof}
The marginals are invariant by {prf:ref}`prop-images-of-invariant-measures`, and $\pi_X$ and $\pi_Y$ are factor maps from $T\times S$ to $T$
and to $S$.

(1) The finite unions of sets $A\times B$ with measurable sets $A\subseteq X$ and $B\subseteq Y$ form an algebra of sets, which generates
the $\sigma$-algebra of $X\times Y$. Let $\zeta$ be a finite partition of $X\times Y$ whose atoms belong to this algebra. Only finitely many
sets $A$ and $B$ occur in its atoms. So there are finite partitions $\xi$ of $X$ and $\eta$ of $Y$ such that all these sets $A$ belong to
$\sigma(\xi)$ and all these sets $B$ to $\sigma(\eta)$, and then $\zeta\leq\pi_X^{-1}\xi\vee\pi_Y^{-1}\eta$. By
{prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2) and (3) and {prf:ref}`thm-measure-entropy-of-factors`(1)

$$
\begin{aligned}
h_\varrho(T\times S,\zeta)&\leq h_\varrho(T\times S,\pi_X^{-1}\xi)+h_\varrho(T\times S,\pi_Y^{-1}\eta)\\
&=h_\mu(T,\xi)+h_\nu(S,\eta)\leq h_\mu(T)+h_\nu(S) .
\end{aligned}
$$

By {prf:ref}`thm-entropy-by-partitions-in-an-algebra` the supremum of the left-hand sides is $h_\varrho(T\times S)$.

(2) By {prf:ref}`thm-measure-entropy-of-factors`(2) we have $h_\nu(S)\leq h_\varrho(T\times S)$, and (1) is the other inequality.
:::

In particular $h_\varrho(\mathrm{id}\times S)=h_\nu(S)$ for the identity map of $X$. In general the entropy of $\varrho$ lies between the
larger one of the numbers $h_\mu(T)$ and $h_\nu(S)$ and their sum. The lower bound is attained for $S=T$ and the image $\varrho$ of $\mu$
under $x\mapsto(x,x)$, because this map is a factor map from $T$ to $T\times T$, and $\pi_X$ is one from $T\times T$ to $T$
({prf:ref}`thm-measure-entropy-of-factors`). For product measures the upper bound is attained.

:::{prf:theorem} Entropy of products
:label: thm-measure-entropy-of-products

Let $T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps that preserve the probability measures $\mu$ and $\nu$. Then

$$
h_{\mu\otimes\nu}(T\times S)=h_\mu(T)+h_\nu(S) .
$$
:::

:::{prf:proof}
The marginals of $\mu\otimes\nu$ are $\mu$ and $\nu$, and so the left-hand side is at most the right-hand side by
{prf:ref}`thm-entropy-of-joinings`. If $\xi$ and $\eta$ are finite partitions of $X$ and $Y$, then
$h_\mu(T,\xi)+h_\nu(S,\eta)=h_{\mu\otimes\nu}(T\times S,\xi\times\eta)\leq h_{\mu\otimes\nu}(T\times S)$ by
{prf:ref}`prop-entropy-of-product-partitions`. The supremum over $\xi$ and $\eta$ gives the other inequality
({prf:ref}`thm-entropy-by-finite-partitions`).
:::

By induction the entropy of a product of finitely many maps that preserve probability measures is the sum of their entropies.

(sec-pm-affine)=
## The entropy as a function of the measure

For two probability measures the entropy of a partition is concave and nearly affine, with an error that does not depend on the partition
({prf:ref}`thm-entropy-of-a-mixture-of-two-measures`). In the mean over a long time the error disappears.

:::{prf:theorem} The entropy is affine in the measure
:label: thm-entropy-is-affine-in-the-measure

Let $T\colon X\to X$ be a measurable map, let $\mu$ and $\nu$ be invariant probability measures of $T$, let $0\leq t\leq1$, and let
$\varrho=t\mu+(1-t)\nu$.

1. For every countable partition $\xi$ of $X$ we have $h_\varrho(T,\xi)=t\,h_\mu(T,\xi)+(1-t)\,h_\nu(T,\xi)$.
1. We have $h_\varrho(T)=t\,h_\mu(T)+(1-t)\,h_\nu(T)$.
:::

:::{prf:proof}
The measure $\varrho$ is invariant ({prf:ref}`prop-rules-for-measure-preserving-maps`(6)). For $t\in\{0,1\}$ the claims are clear. Let
$0<t<1$.

(1) By {prf:ref}`thm-entropy-of-a-mixture-of-two-measures` for the partition $\xi^T_n$ we have

$$
\tfrac tnH_\mu(\xi^T_n)+\tfrac{1-t}nH_\nu(\xi^T_n)\leq\tfrac1nH_\varrho(\xi^T_n)
\leq\tfrac tnH_\mu(\xi^T_n)+\tfrac{1-t}nH_\nu(\xi^T_n)+\tfrac1n\big(\varphi(t)+\varphi(1-t)\big) ,
$$

and the claim follows for $n\to\infty$ from {prf:ref}`thm-entropy-of-a-partition-as-a-limit`.

(2) By {prf:ref}`thm-entropy-by-finite-partitions` we can compute the entropies with finite partitions. By (1) the left-hand side is at most
the right-hand side. Let $\xi$ and $\eta$ be finite partitions of $X$. By {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2)

$$
\begin{aligned}
t\,h_\mu(T,\xi)+(1-t)\,h_\nu(T,\eta)&\leq t\,h_\mu(T,\xi\vee\eta)+(1-t)\,h_\nu(T,\xi\vee\eta)\\
&=h_\varrho(T,\xi\vee\eta)\leq h_\varrho(T) ,
\end{aligned}
$$

where the equation is item (1) of the theorem. The supremum over $\xi$ and $\eta$ gives the other inequality.
:::

By induction the same holds for every convex combination of finitely many invariant probability measures.

The following estimate concerns a probability measure that need not be invariant. The entropy of a long block for this measure is controlled
by the entropy of a short block for its orbit average. It is useful because the averages over long orbits are nearly invariant.

:::{prf:theorem} Entropy of blocks for orbit averages
:label: thm-entropy-of-orbit-averages

Let $T\colon X\to X$ be a measurable map, let $\mu$ be a probability measure on $X$, and let $\xi$ be a finite partition of $X$, indexed by
a set with $N$ elements. For all integers $n,q\geq1$ and for the orbit average $A_n^{*}\mu=\frac1n\sum_{j=0}^{n-1}T^j_{*}\mu$ we have

$$
q\,H_\mu(\xi^T_n)\leq n\,H_{A_n^{*}\mu}(\xi^T_q)+q^2\log N .
$$
:::

:::{prf:proof}
Let $0\leq r<q$, and let $J_r$ be the set of the integers $j$ with $0\leq j<n$ such that $j-r$ is divisible by $q$ and $j\geq r$. An integer
$k$ with $r\leq k<n$ lies in one of the blocks $\{j,\dots,j+q-1\}$ with $j\in J_r$. So $\xi^T_n$ is refined by the join of the partitions
$T^{-k}\xi$ with $0\leq k<r$ and $T^{-j}\xi^T_q$ with $j\in J_r$. By {prf:ref}`cor-entropy-of-refinements` and
{prf:ref}`cor-subadditivity-of-entropy` and {prf:ref}`thm-largest-entropy-of-a-partition`

$$
H_\mu(\xi^T_n)\leq r\log N+\sum_{j\in J_r}H_\mu(T^{-j}\xi^T_q) .
$$

The sets $J_0,\dots,J_{q-1}$ are disjoint, and their union is $\{0,\dots,n-1\}$. By {prf:ref}`prop-entropy-under-measure-preserving-maps` we
have $H_\mu(T^{-j}\xi^T_q)=H_{T^j_{*}\mu}(\xi^T_q)$. The sum of the inequalities over $r$ is therefore

$$
q\,H_\mu(\xi^T_n)\leq q^2\log N+\sum_{j=0}^{n-1}H_{T^j_{*}\mu}(\xi^T_q) .
$$

{prf:ref}`prop-entropy-under-a-kernel`(3) for the uniform distribution on $\{0,\dots,n-1\}$ and the kernel $j\mapsto T^j_{*}\mu$ says that
the last sum is at most $n\,H_{A_n^{*}\mu}(\xi^T_q)$.
:::

(sec-pm-mixtures)=
## Mixtures and ergodic components

A family of invariant probability measures $\kappa(p)$ that depends measurably on a parameter $p$ is a probability kernel. If $\varrho$ is a
probability measure on the space of the parameters, then the mixture $\kappa\bullet\varrho$ is the measure
$A\mapsto\int\kappa(p)(A)\,d\varrho(p)$ ({prf:ref}`def-composition-of-kernels`).

:::{prf:theorem} Jacobs' formula for the entropy of a mixture
:label: thm-entropy-of-mixtures

Let $(P,\varrho)$ be a probability space, let $X$ be a measurable space, let $T\colon X\to X$ be measurable, and let $\kappa$ be a
probability kernel from $P$ to $X$ such that $T$ preserves $\kappa(p)$ for almost every $p\in P$. Let $\mu=\kappa\bullet\varrho$, which is
an invariant probability measure of $T$.

1. Let $\xi$ be a finite partition of $X$. The function $p\mapsto h_{\kappa(p)}(T,\xi)$, which is defined for almost every $p$, is equal
   almost everywhere to a measurable function from $P$ to $[0,\infty)$, and

   $$
   h_\mu(T,\xi)=\int h_{\kappa(p)}(T,\xi)\,d\varrho(p) .
   $$

1. Let the $\sigma$-algebra of $X$ be countably generated. The function $p\mapsto h_{\kappa(p)}(T)$, which is defined for almost every $p$,
   is equal almost everywhere to a measurable function from $P$ to $[0,\infty]$, and

   $$
   h_\mu(T)=\int h_{\kappa(p)}(T)\,d\varrho(p) .
   $$
:::

:::{prf:proof}
The measure $\mu$ is invariant by {prf:ref}`prop-factor-maps-of-products-with-kernels`(2). There is a measurable set $P_0\subseteq P$ with
$\varrho(P_0)=1$ such that $T$ preserves $\kappa(p)$ for every $p\in P_0$. Let $\xi$ be a finite partition of $X$, indexed by a set with $N$
elements.

(1) *Measurability and lower bound.* The functions $g_n(p)=\frac1nH_{\kappa(p)}(\xi^T_n)$ with $n\geq1$ are measurable by
{prf:ref}`prop-entropy-under-a-kernel`(1), and $0\leq g_n\leq\log N$ by {prf:ref}`thm-largest-entropy-of-a-partition`. For $p\in P_0$ they
converge to $h_{\kappa(p)}(T,\xi)$ ({prf:ref}`thm-entropy-of-a-partition-as-a-limit`). So this function is measurable on $P_0$, and

$$
\int h_{\kappa(p)}(T,\xi)\,d\varrho(p)=\lim_{n\to\infty}\int g_n\,d\varrho\leq\lim_{n\to\infty}\frac1nH_\mu(\xi^T_n)=h_\mu(T,\xi)
$$

by dominated convergence and {prf:ref}`prop-entropy-under-a-kernel`(3).

*Upper bound.* Let $q\geq1$ and $\varepsilon>0$, and let $C_1,\dots,C_M$ be the atoms of $\xi^T_q$, with $M=N^q$. The function $\varphi$ is
uniformly continuous on $[0,1]$. So there is $\delta>0$ with $|\varphi(s)-\varphi(t)|\leq\frac\varepsilon M$ for all $s,t\in[0,1]$ with
$|s-t|\leq\delta$. The $M$ functions $p\mapsto\kappa(p)(C_l)$ are measurable with values in $[0,1]$. Hence $P_0$ is the union of finitely
many disjoint measurable sets on each of which every one of these functions varies by at most $\delta$. Let $P_1,\dots,P_m$ be those of the
sets that have positive measure, let $c_j=\varrho(P_j)$, let $\varrho_j=c_j^{-1}\varrho|_{P_j}$, and let $\mu_j=\kappa\bullet\varrho_j$. The
measures $\mu_j$ are invariant probability measures of $T$, by the same argument as for $\mu$, and $\mu=\sum_jc_j\mu_j$. The number
$\mu_j(C_l)$ is the mean value of $\kappa(p)(C_l)$ over $p\in P_j$, and so it differs by at most $\delta$ from $\kappa(p)(C_l)$ for every
$p\in P_j$. Therefore $H_{\mu_j}(\xi^T_q)\leq H_{\kappa(p)}(\xi^T_q)+\varepsilon$ for $p\in P_j$. By
{prf:ref}`thm-entropy-is-affine-in-the-measure`(1) for the convex combination $\mu$, and by the definition of $h_{\mu_j}(T,\xi)$,

$$
h_\mu(T,\xi)=\sum_{j=1}^mc_jh_{\mu_j}(T,\xi)\leq\sum_{j=1}^m\frac{c_j}qH_{\mu_j}(\xi^T_q)
\leq\frac1q\int H_{\kappa(p)}(\xi^T_q)\,d\varrho(p)+\frac\varepsilon q .
$$

This holds for every $\varepsilon>0$, and so $h_\mu(T,\xi)\leq\int g_q\,d\varrho$ for every $q\geq1$. For $q\to\infty$ the right-hand side
converges to $\int h_{\kappa(p)}(T,\xi)\,d\varrho(p)$.

(2) Let $\xi_1\leq\xi_2\leq\cdots$ be the finite partitions of {prf:ref}`cor-one-sequence-of-partitions-for-all-measures`. For $p\in P_0$
the numbers $h_{\kappa(p)}(T,\xi_n)$ do not decrease with $n$ and converge to $h_{\kappa(p)}(T)$, and the numbers $h_\mu(T,\xi_n)$ converge
to $h_\mu(T)$. So the claim follows from (1) by monotone convergence ({prf:ref}`prop-integral-of-nonnegative-functions`(4)).
:::

The formula in (1) holds for every countable partition $\xi$ with $H_\mu(\xi)<\infty$. We can assume that $\xi$ is indexed by $\mathbb{N}$.
By {prf:ref}`prop-entropy-under-a-kernel`(3) the integral of $H_{\kappa(p)}(\xi)$ is finite, and so $H_{\kappa(p)}(\xi)<\infty$ for almost
every $p$. For the finite partitions $\xi^{(N)}\leq\xi^{(N+1)}\leq\xi$ of {prf:ref}`cor-truncated-partitions` and every invariant
probability measure $\nu$ of $T$ with $H_\nu(\xi)<\infty$ the numbers $h_\nu(T,\xi^{(N)})$ increase to $h_\nu(T,\xi)$, since
$h_\nu(T,\xi)\leq h_\nu(T,\xi^{(N)})+H_\nu(\xi\mid\xi^{(N)})$ ({prf:ref}`thm-entropy-and-conditional-entropy`). So the formula follows from
(1) for the partitions $\xi^{(N)}$ by monotone convergence. Without the condition $H_\mu(\xi)<\infty$ it can fail: let $T$ be the identity
map of $[0,1]$, let $\varrho$ be Lebesgue measure on $[0,1]$, let $\kappa(p)=\delta_p$, and let $\xi$ have infinite entropy for
$\mu=\varrho$. Then $h_\mu(T,\xi)=\infty$, but $h_{\kappa(p)}(T,\xi)=0$ for every $p$.

The condition on the $\sigma$-algebra in (2) cannot be omitted. In the next example every measure $\kappa(p)$ is given by the doubling map
on a circle of its own, but the sets of the $\sigma$-algebra are so few that the mixture gives every one of them the measure $0$ or $1$.

:::{prf:example} Mixtures on a space that is not countably generated
:label: ex-entropy-of-a-mixture-without-countable-generation

Let $X=[0,1]\times\mathbb{T}$ with $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and let $A_p=\{u\in\mathbb{T}:(p,u)\in A\}$ for $A\subseteq X$ and
$p\in[0,1]$. Let $\mathcal{A}$ be the set of the sets $A\subseteq X$ with the following two properties: $A_p$ is a Borel set for every
$p\in[0,1]$, and there is a countable set $S\subseteq[0,1]$ such that $A_p=\varnothing$ for all $p\in[0,1]\setminus S$ or $A_p=\mathbb{T}$
for all $p\in[0,1]\setminus S$. This is a $\sigma$-algebra, and the map $T(p,u)=(p,2u)$ of $X$ is measurable. Let $\lambda$ be the Haar
measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$, let $\varrho$ be Lebesgue measure on $[0,1]$, and let $\kappa(p)(A)=\lambda(A_p)$.
Then $\kappa$ is a probability kernel from $[0,1]$ to $X$, and $T$ preserves every measure $\kappa(p)$. We have

$$
h_{\kappa(p)}(T)=\log2\quad\text{for every }p\in[0,1],\qquad\text{but}\qquad h_{\kappa\bullet\varrho}(T)=0 .
$$

In particular $\mathcal{A}$ is not countably generated.
:::

:::{prf:proof}
We have $X\in\mathcal{A}$. If $A\in\mathcal{A}$ with the set $S$, then $(X\setminus A)_p=\mathbb{T}\setminus A_p$ for every $p$, and so
$X\setminus A\in\mathcal{A}$ with the same set $S$. Let $A^1,A^2,\dots$ be sets in $\mathcal{A}$ with the sets $S_1,S_2,\dots$, let $A$ be
their union, and let $S$ be the union of the sets $S_n$. For $p\notin S$ each of the sets $A^n_p$ is $\varnothing$ or $\mathbb{T}$ and does
not depend on $p$, and so the same is true of $A_p=\bigcup_nA^n_p$. Hence $\mathcal{A}$ is a $\sigma$-algebra. Let $D(u)=2u$ on
$\mathbb{T}$. Then $(T^{-1}(A))_p=D^{-1}(A_p)$ for every $p$. This is a Borel set, and it is $\varnothing$ or $\mathbb{T}$ if $A_p$ is. So
$T$ is measurable.

The set function $\kappa(p)$ is a probability measure. For $A\in\mathcal{A}$ the function $p\mapsto\lambda(A_p)$ has the constant value $0$
or $1$ outside a countable set, and so it is a Borel function. Hence $\kappa$ is a probability kernel. Since $D$ preserves $\lambda$
({prf:ref}`ex-entropy-of-affine-circle-maps`), we have $\kappa(p)(T^{-1}(A))=\lambda(D^{-1}(A_p))=\lambda(A_p)=\kappa(p)(A)$.

Let $p\in[0,1]$. For every Borel set $B\subseteq\mathbb{T}$ the set $\{p\}\times B$ belongs to $\mathcal{A}$, with $S=\{p\}$, and $A_p$ is a
Borel set for every $A\in\mathcal{A}$. So $(p,u)\mapsto u$ is a bijection of the conull set $\{p\}\times\mathbb{T}$ onto $\mathbb{T}$ that
is measurable in both directions, and it is an isomorphism modulo null sets from $T$, for the measure $\kappa(p)$, to $D$, for the measure
$\lambda$. By {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` and {prf:ref}`ex-entropy-of-affine-circle-maps` we have
$h_{\kappa(p)}(T)=h_\lambda(D)=\log2$.

Let $\mu=\kappa\bullet\varrho$ and $A\in\mathcal{A}$. Since countable sets are null sets for $\varrho$, the number
$\mu(A)=\int\lambda(A_p)\,d\varrho(p)$ is $0$ or $1$. So for every countable partition $\xi$ of $X$ one atom has the measure $1$, and
$H_\mu(\xi)=0$ ({prf:ref}`prop-partitions-of-entropy-zero`). Hence $h_\mu(T,\xi)=0$
({prf:ref}`prop-rules-for-the-entropy-of-a-partition`(1)), and $h_\mu(T)=0$. If $\mathcal{A}$ were countably generated, then $h_\mu(T)$
would be $\log2$ by {prf:ref}`thm-entropy-of-mixtures`(2).
:::

By the ergodic decomposition the entropy of every invariant probability measure on a standard Borel space can be computed from the entropies
of ergodic measures.

:::{prf:corollary} Entropy of the ergodic components
:label: cor-entropy-of-ergodic-components

Let $X$ be a standard Borel space, let $T\colon X\to X$ be a measurable map, let $\mu$ be an invariant probability measure of $T$, and let
$x\mapsto\mu_x$ be a regular conditional probability of $\mu$ given the $\sigma$-algebra $\mathcal{I}_T$ of the invariant sets. Then

$$
h_\mu(T)=\int h_{\mu_x}(T)\,d\mu(x) ,
$$

and $\mu_x$ is ergodic for $T$ for almost every $x\in X$.
:::

:::{prf:proof}
By {prf:ref}`thm-ergodic-decomposition` the measures $\mu_x$ are invariant and ergodic for almost every $x$, and
$\mu(A)=\int\mu_x(A)\,d\mu(x)$ for every measurable set $A$. So $\kappa(x)=\mu_x$ is a probability kernel from $X$ to $X$ with
$\kappa\bullet\mu=\mu$. The $\sigma$-algebra of $X$ is countably generated ({prf:ref}`prop-countably-generated`(3)), and the formula is
{prf:ref}`thm-entropy-of-mixtures`(2).
:::

By {prf:ref}`thm-entropy-of-mixtures`(1) and the remark after its proof the same formula holds for $h_\mu(T,\xi)$ and every countable
partition $\xi$ with $H_\mu(\xi)<\infty$. If $h_\mu(T)>c$ for a number $c$, then $h_{\mu_x}(T)>c$ for the points $x$ of a set of positive
measure. So for a measurable map of a standard Borel space the supremum of the entropies over all invariant probability measures is equal to
the supremum over the ergodic ones.

:::{prf:example} Random multiplication
:label: ex-mixture-of-multiplications

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, let $K$ be the set of the integers
$k\geq2$, let $p_k\geq0$ be numbers with $\sum_{k\in K}p_k=1$, and let $X=K\times\mathbb{T}$. The map $T(k,u)=(k,ku)$ of $X$ preserves the
measure $\mu=\sum_{k\in K}p_k\,\delta_k\otimes\lambda$, and

$$
h_\mu(T)=\sum_{k\in K}p_k\log k .
$$

For $p_k=2^{1-k}$ this number is finite. For $p_k=\frac1{ck(\log k)^2}$ with $c=\sum_{k\in K}\frac1{k(\log k)^2}$ it is infinite, although
the measures $\delta_k\otimes\lambda$, which are ergodic for $T$, have the finite entropies $\log k$.
:::

:::{prf:proof}
Let $\kappa(k)=\delta_k\otimes\lambda$, and let $\varrho$ be the measure on $K$ with $\varrho(\{k\})=p_k$. Then $\mu=\kappa\bullet\varrho$.
The set $\{k\}\times\mathbb{T}$ is conull for $\kappa(k)$ and is mapped into itself by $T$, and the map $(k,u)\mapsto u$ on it is an
isomorphism modulo null sets from $T$, for the measure $\kappa(k)$, to the map $u\mapsto ku$, for the measure $\lambda$. This map preserves
$\lambda$, it is ergodic for $\lambda$ ({prf:ref}`thm-ergodic-toral-endomorphisms`), and it has the entropy $\log k$
({prf:ref}`ex-entropy-of-affine-circle-maps`). So $T$ preserves $\kappa(k)$ and is ergodic for it
({prf:ref}`prop-ergodicity-under-isomorphism`), and $h_{\kappa(k)}(T)=\log k$ by {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`.
The $\sigma$-algebra of $X$ is countably generated, and so the formula is {prf:ref}`thm-entropy-of-mixtures`(2). The series
$\sum_k2^{1-k}\log k$ converges. For the other numbers $p_k$, with the finite number $c$ of {prf:ref}`ex-entropies-of-partitions`(3), the
sum is $\frac1c\sum_{k\geq2}\frac1{k\log k}=\infty$, by comparison with $\int_2^\infty\frac{dt}{t\log t}=\infty$.
:::

% history

Rokhlin's note of 1959 on the automorphisms of Lebesgue spaces without atoms lists properties of the entropy, without proofs. Among them are
the formula for the direct product of two automorphisms, and the statement that the entropy is the mean value of the entropies of the
components if a measurable partition decomposes the automorphism into components, which may be ergodic or not (Section 4, p. 982 of
{cite}`Rokhlin1959`).

For the shift on the two-sided sequences over a finite alphabet the same question came from information theory. Breiman showed in 1960 that
the mean entropy is a linear function of the invariant probability measure (Theorem 4, p. 249 of {cite}`Breiman1960`), and that it is upper
semicontinuous, also for the outputs of channels with finite memory (Theorem 5, p. 249 of {cite}`Breiman1960`). Parthasarathy proved in 1961
that it is the mean value of the entropies of ergodic measures, with the theory of Kryloff and Bogoliouboff (Theorem 3.1, p. 302 of
{cite}`Parthasarathy1961`). Jacobs used this theory too, and wrote that the ideas of the two proofs differ in the details (p. 35 of
{cite}`Jacobs1962`). In the form of Jacobs, published in 1962, the mean entropy of an invariant probability measure $p$ is the integral over
the sequences $\omega$, with respect to $p$, of the entropies of ergodic measures $m_\omega$, which are given by the averages along the
orbit of $\omega$ (Satz 1, p. 40 of {cite}`Jacobs1962`). The proof uses the linearity and the upper semicontinuity, and it computes the
integral with finite partitions of the space on which the integrand is nearly constant (Lemma, p. 38 of {cite}`Jacobs1962`). Such partitions
also occur in the proof of {prf:ref}`thm-entropy-of-mixtures`.

The book of Walters proves the formula for products on arbitrary probability spaces (Theorem 4.23, pp. 99–100 of {cite}`Walters1982`). For a
continuous map of a compact metrisable space and its invariant Borel probability measures it shows that the entropy is affine (Theorem 8.1,
p. 183 of {cite}`Walters1982`) and that it is the integral of the entropies over the ergodic decomposition, both for a finite partition and
for the map; the second statement is called Jacobs' theorem there and is derived from the case of a shift (Theorem 8.4, pp. 186–187 of
{cite}`Walters1982`). In {prf:ref}`thm-entropy-of-mixtures` neither a topology nor a standard Borel space is needed, but in (2) a condition
on the $\sigma$-algebra is necessary ({prf:ref}`ex-entropy-of-a-mixture-without-countable-generation`).

The estimate of {prf:ref}`thm-entropy-of-orbit-averages` is a step in proofs of the variational principle. It is contained, for the measures
that occur there, in the proof for continuous maps of compact metric spaces that Walters gives and credits to Misiurewicz (p. 187, and
Theorem 8.6, pp. 188–190 of {cite}`Walters1982`). Kerr and Li have the corresponding step for continuous actions of amenable groups on
compact metrisable spaces (pp. 227–228 of {cite}`KerrLi2016`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors), in the directory
`TauCeti/Dynamics/Ergodic/MeasureEntropy`. The file `Prod.lean` has the entropy of products and of invariant measures on products,
`Mixture.lean` the affinity, `FiniteBlock.lean` the estimate for orbit averages, `KernelMixture.lean` Jacobs' formula, and
`Decomposition.lean` the formula for the ergodic components. That almost every component is ergodic is in
`TauCeti/Probability/Ergodic/Decomposition.lean`. Jacobs' formula is formalised for standard Borel spaces, and its proof there uses the
joint law of the parameter and the point. The two examples of this page are not in these files.
