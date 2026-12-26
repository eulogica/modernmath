(sec-test-functions)=
# Test functions

A test function on an open subset $\Omega$ of $\mathbb{R}^n$ is an infinitely differentiable function with compact support. Test functions can be localised by multiplication with other test functions, and they can be differentiated arbitrarily often. The space of the test functions on $\Omega$ has a locally convex topology in which a sequence converges if its members vanish outside one compact set and all their derivatives converge uniformly. The continuous linear functionals on this space are the distributions ([](#sec-distributions)).

The uniform convergence of all derivatives is not enough. Let $\theta\ne0$ be a test function on $\mathbb{R}$. The functions $x\mapsto\theta(x-j)/j$ tend to $0$ uniformly with all their derivatives, but their supports move to infinity, and they do not converge as test functions ({prf:ref}`ex-sequences-test-functions`).

This page contains the following statements.

* {prf:ref}`def-functions-supported-in-compact`: the spaces $\mathcal{D}^m_K$ of functions with support in a compact set $K$.
* {prf:ref}`prop-functions-supported-in-compact`: these spaces are Banach spaces or Fréchet spaces.
* {prf:ref}`thm-bounded-sets-smooth-functions`: bounded sets and compact sets of smooth functions.
* {prf:ref}`thm-decomposition-test-functions`: cut-off functions, and the decomposition of a function into functions with small support.
* {prf:ref}`def-test-function-space`: the spaces $\mathcal{D}^m(\Omega)$ and their topology.
* {prf:ref}`thm-continuity-test-functions`: continuity of seminorms and linear maps on $\mathcal{D}^m(\Omega)$.
* {prf:ref}`thm-topology-test-functions`: subspaces, bounded sets, and convergent sequences of $\mathcal{D}^m(\Omega)$.
* {prf:ref}`ex-sequences-test-functions`: sequences that do not converge.
* {prf:ref}`prop-operations-test-functions`: extension by zero, derivatives, products, and integrals.
* {prf:ref}`thm-regularisation-test-functions`: density of the test functions in $\mathcal{D}^m(\Omega)$.

**Conventions.** Throughout, $n\ge1$, the set $\Omega\subseteq\mathbb{R}^n$ is open, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and functions have values in $\mathbb{F}$. The letter $m$ denotes an integer that is at least $0$, or $\infty$, with $\infty-j=\infty$ for integers $j$. Multi-indices $\alpha$, their order $|\alpha|$, and the derivatives $\partial^\alpha$ are as on [](#sec-sobolev-spaces-higher-order). A function is of class $C^m$ if its derivatives $\partial^\alpha$ of all orders $|\alpha|\le m$ exist and are continuous, and it is *smooth* if it is of class $C^\infty$. The *support* $\operatorname{supp}\varphi$ is the closure of the set $\{\varphi\ne0\}$ in the domain of $\varphi$. If $\varphi$ is a function of class $C^m$ on $\Omega$ with compact support, its extension by $0$ is of class $C^m$ on $\mathbb{R}^n$, and we denote it by $\varphi$ too. For such a function and an integer $N$ with $0\le N\le m$ let
$$
\|\varphi\|_{C^N}=\max_{|\alpha|\le N}\,\sup_{x\in\Omega}|\partial^\alpha\varphi(x)|.
$$
In such norms the supremum over the empty set is $0$. By the Leibniz rule there is a number $C$ that depends only on $n$ and $N$ with $\|\varphi\psi\|_{C^N}\le C\,\|\varphi\|_{C^N}\|\psi\|_{C^N}$. The functions $\varrho_\varepsilon$ are those of [](#sec-sobolev-spaces).

## Functions with support in a compact set

:::{prf:definition} Functions with support in a compact set
:label: def-functions-supported-in-compact

Let $K\subseteq\mathbb{R}^n$ be compact. The space $\mathcal{D}^m_K$ is the vector space of the functions $\varphi\colon\mathbb{R}^n\to\mathbb{F}$ of class $C^m$ with $\operatorname{supp}\varphi\subseteq K$, with the topology that is defined by the norms $\|\cdot\|_{C^N}$, where $N$ runs through the integers with $0\le N\le m$. We write $\mathcal{D}_K$ for $\mathcal{D}^\infty_K$.
:::

A sequence $(\varphi_j)$ converges to $\varphi$ in $\mathcal{D}^m_K$ if and only if $\partial^\alpha\varphi_j\to\partial^\alpha\varphi$ uniformly for every multi-index $\alpha$ with $|\alpha|\le m$. For $m<\infty$ the topology of $\mathcal{D}^m_K$ is defined by the single norm $\|\cdot\|_{C^m}$.

:::{prf:proposition} Completeness
:label: prop-functions-supported-in-compact

Let $K\subseteq\mathbb{R}^n$ be compact. For $m<\infty$ the space $\mathcal{D}^m_K$ is a Banach space with the norm $\|\cdot\|_{C^m}$. The space $\mathcal{D}_K$ is a Fréchet space.
:::

:::{prf:proof}
The topology is defined by at most countably many norms, so it is Hausdorff and metrizable ({prf:ref}`prop-seminorm-hausdorff` and {prf:ref}`thm-locally-convex-metrizable`). Let $(\varphi_j)$ be a Cauchy sequence in $\mathcal{D}^m_K$. For every multi-index $\alpha$ with $|\alpha|\le m$ the functions $\partial^\alpha\varphi_j$ are a Cauchy sequence for uniform convergence, and so they converge uniformly to a continuous function $g_\alpha$ that vanishes outside $K$. If $|\alpha|<m$ and $e_i$ is the $i$-th coordinate vector, then
$$
\partial^\alpha\varphi_j(x+te_i)-\partial^\alpha\varphi_j(x)=\int_0^t\partial_i\partial^\alpha\varphi_j(x+se_i)\,ds\qquad(x\in\mathbb{R}^n,\ t\in\mathbb{R}),
$$
and for $j\to\infty$ the same formula holds with $g_\alpha$ and $g_{\alpha+e_i}$. Therefore $\partial_ig_\alpha=g_{\alpha+e_i}$. By induction $g_0$ is of class $C^m$ with $\partial^\alpha g_0=g_\alpha$. Hence $g_0\in\mathcal{D}^m_K$ and $\varphi_j\to g_0$ in $\mathcal{D}^m_K$.
:::

:::{prf:theorem} Bounded sets of smooth functions
:label: thm-bounded-sets-smooth-functions

Let $K\subseteq\mathbb{R}^n$ be compact.

1. A set $B\subseteq\mathcal{D}^m_K$ is bounded if and only if $\sup_{\varphi\in B}\|\varphi\|_{C^N}<\infty$ for every integer $N$ with $0\le N\le m$.
1. Let $m<\infty$. Every sequence that is bounded in $\mathcal{D}^{m+1}_K$ has a subsequence that converges in $\mathcal{D}^m_K$. So bounded subsets of $\mathcal{D}^{m+1}_K$ are relatively compact in $\mathcal{D}^m_K$.
1. The closed bounded subsets of $\mathcal{D}_K$ are compact, and $\mathcal{D}_K$ is a Montel space.

:::

:::{prf:proof}
(1) This is {prf:ref}`prop-bounded-seminorms`.

(2) Let $\|\varphi_j\|_{C^{m+1}}\le M$ for all $j$, and let $|\alpha|\le m$. The functions $\partial^\alpha\varphi_j$ are bounded by $M$. Their partial derivatives are bounded by $M$ too, so by the mean value inequality ({prf:ref}`thm-mean-value-inequality-normed`) $|\partial^\alpha\varphi_j(x)-\partial^\alpha\varphi_j(y)|\le\sqrt n\,M\,|x-y|$. Hence the sequence is equicontinuous. We apply {prf:ref}`cor-arzela-ascoli-sequences`(2) on a closed ball that contains $K$, for one multi-index $\alpha$ after the other. This gives a subsequence $(\varphi_{j_k})$ such that $(\partial^\alpha\varphi_{j_k})_k$ converges uniformly for every $|\alpha|\le m$. It is a Cauchy sequence in the Banach space $\mathcal{D}^m_K$, so it converges. As the space $\mathcal{D}^m_K$ is metrizable, the closure of a bounded subset of $\mathcal{D}^{m+1}_K$ in it is compact.

(3) Let $B$ be a closed bounded subset of $\mathcal{D}_K$, and let $(\varphi_j)$ be a sequence in $B$. By (2) for $m=0,1,2,\dots$ and by passage to a diagonal sequence there is a subsequence that is a Cauchy sequence for all the norms $\|\cdot\|_{C^N}$. By {prf:ref}`prop-functions-supported-in-compact` it converges in $\mathcal{D}_K$, and the limit belongs to $B$. So $B$ is compact, because $\mathcal{D}_K$ is metrizable. As a Fréchet space, $\mathcal{D}_K$ is Hausdorff and barrelled ({prf:ref}`thm-baire-barrelled`), so it is a Montel space.
:::

## Cut-off functions

:::{prf:theorem} Cut-off functions and decompositions
:label: thm-decomposition-test-functions

Let $K\subseteq\mathbb{R}^n$ be compact, and let $(\Omega_i)_{i\in I}$ be a family of open subsets of $\mathbb{R}^n$ with $K\subseteq\bigcup_{i\in I}\Omega_i$.

1. There are indices $i_1,\dots,i_r\in I$ and smooth functions $\chi_1,\dots,\chi_r\colon\mathbb{R}^n\to[0,1]$ such that $\operatorname{supp}\chi_k$ is a compact subset of $\Omega_{i_k}$ for every $k$, the sum $\chi_1+\dots+\chi_r$ has values in $[0,1]$, and it is equal to $1$ on a neighbourhood of $K$.
1. For such functions every $\varphi\in\mathcal{D}^m_K$ is the sum of the functions $\chi_1\varphi,\dots,\chi_r\varphi$. The support of $\chi_k\varphi$ is a compact subset of $K\cap\Omega_{i_k}$, and $\varphi\mapsto\chi_k\varphi$ is a continuous linear map of $\mathcal{D}^m_K$ into itself.
1. If $\Omega$ is an open set with $K\subseteq\Omega$, there is a smooth function $\chi\colon\mathbb{R}^n\to[0,1]$ whose support is a compact subset of $\Omega$ and that is equal to $1$ on a neighbourhood of $K$.

:::

:::{prf:proof}
(1) Every point of $K$ is the centre of an open ball whose closure is contained in one of the sets $\Omega_i$. Finitely many of these balls cover $K$, say $B_1,\dots,B_r$ with $\overline{B_k}\subseteq\Omega_{i_k}$. As $K$ is compact and $B_1\cup\dots\cup B_r$ is open, there is $\delta>0$ such that the compact set $K'=\{x:|x-y|\le\delta\text{ for some }y\in K\}$ is contained in $B_1\cup\dots\cup B_r$. By {prf:ref}`thm-smooth-partition-of-unity` for the manifold $\mathbb{R}^n$ and the closed set $K'$ there are smooth functions $\chi_k\colon\mathbb{R}^n\to[0,1]$ with $\operatorname{supp}\chi_k\subseteq B_k$ and $\sum_k\chi_k\le1$, with equality on $K'$. The support of $\chi_k$ is closed and bounded, so it is compact.

(2) We have $\varphi=\sum_k\chi_k\varphi$, because the sum of the $\chi_k$ is $1$ on $K$ and $\varphi$ vanishes outside $K$. The support of $\chi_k\varphi$ is contained in $\operatorname{supp}\chi_k\cap K$. The inequality $\|\chi_k\varphi\|_{C^N}\le C\,\|\chi_k\|_{C^N}\|\varphi\|_{C^N}$ shows the continuity ({prf:ref}`prop-seminorm-continuity`(4)).

(3) This is (1) for the family with the one member $\Omega$. The functions $\chi_1,\dots,\chi_r$ have their supports in $\Omega$, and $\chi$ is their sum.
:::

## The space of test functions

:::{prf:definition} Test functions
:label: def-test-function-space

The space $\mathcal{D}^m(\Omega)$ is the vector space of the functions $\varphi\colon\Omega\to\mathbb{F}$ of class $C^m$ with compact support. It is the union of the spaces $\mathcal{D}^m_K$ for the compact sets $K\subseteq\Omega$, and it has the topology that is defined by the family of all seminorms on $\mathcal{D}^m(\Omega)$ whose restriction to $\mathcal{D}^m_K$ is continuous for every compact set $K\subseteq\Omega$. We write $\mathcal{D}(\Omega)$ for $\mathcal{D}^\infty(\Omega)$. The elements of this space are the *test functions* on $\Omega$.
:::

As a vector space, $\mathcal{D}(\Omega)$ is the space $C_c^\infty(\Omega)$ of [](#sec-sobolev-spaces), with values in $\mathbb{F}$, and $\mathcal{D}^0(\Omega)$ is the space $C_c(\Omega)$ of the continuous functions with compact support.

:::{prf:theorem} Continuous linear maps on test functions
:label: thm-continuity-test-functions

1. The inclusions $\mathcal{D}^m_K\to\mathcal{D}^m(\Omega)$, for the compact sets $K\subseteq\Omega$, are continuous. The topology of $\mathcal{D}^m(\Omega)$ is the finest locally convex topology on this vector space with this property.
1. A seminorm $p$ on $\mathcal{D}^m(\Omega)$ is continuous if and only if for every compact set $K\subseteq\Omega$ there are an integer $N$ with $0\le N\le m$ and a number $C\ge0$ with $p(\varphi)\le C\,\|\varphi\|_{C^N}$ for all $\varphi\in\mathcal{D}^m_K$.
1. An absolutely convex set $V\subseteq\mathcal{D}^m(\Omega)$ is a neighbourhood of $0$ if and only if $V\cap\mathcal{D}^m_K$ is a neighbourhood of $0$ in $\mathcal{D}^m_K$ for every compact set $K\subseteq\Omega$.
1. Let $G$ be a locally convex space over $\mathbb{F}$ and $T\colon\mathcal{D}^m(\Omega)\to G$ a linear map. The following are equivalent:
   1. $T$ is continuous;
   1. the restriction of $T$ to $\mathcal{D}^m_K$ is continuous for every compact set $K\subseteq\Omega$;
   1. for every compact set $K\subseteq\Omega$ and every sequence $(\varphi_j)$ that converges to $0$ in $\mathcal{D}^m_K$ we have $T\varphi_j\to0$ in $G$;
   1. for every compact set $K\subseteq\Omega$ and every continuous seminorm $q$ on $G$ there are an integer $N$ with $0\le N\le m$ and a number $C\ge0$ with $q(T\varphi)\le C\,\|\varphi\|_{C^N}$ for all $\varphi\in\mathcal{D}^m_K$.

:::

:::{prf:proof}
Let $\mathcal{P}$ be the family of the seminorms in {prf:ref}`def-test-function-space`.

(2) If $p$ is continuous, there are $p_1,\dots,p_r\in\mathcal{P}$ and $C'\ge0$ with $p\le C'\max(p_1,\dots,p_r)$ ({prf:ref}`prop-seminorm-continuity`(3)). So the restriction of $p$ to $\mathcal{D}^m_K$ is continuous, and the same proposition gives the estimate, because the norms $\|\cdot\|_{C^N}$ increase with $N$. Conversely, a seminorm with such estimates belongs to $\mathcal{P}$, and so it is continuous ({prf:ref}`prop-seminorm-topology`(2)).

(1) The inclusions are continuous by {prf:ref}`prop-seminorm-continuity`(4), because the restrictions of the members of $\mathcal{P}$ are continuous. Let $\mathcal{T}$ be a locally convex topology for which the inclusions are continuous. It is defined by the family of all seminorms that are continuous for $\mathcal{T}$ ({prf:ref}`thm-locally-convex-seminorms`). Their restrictions to the spaces $\mathcal{D}^m_K$ are continuous, so they belong to $\mathcal{P}$, and $\mathcal{T}$ is coarser than the topology of $\mathcal{D}^m(\Omega)$.

(3) If $V$ is a neighbourhood of $0$, then so are its intersections with the spaces $\mathcal{D}^m_K$, by (1). Conversely, let all these intersections be neighbourhoods of $0$. Every element of $\mathcal{D}^m(\Omega)$ belongs to some $\mathcal{D}^m_K$, so $V$ absorbs it, and the Minkowski functional $g_V$ is a seminorm with $\{g_V<1\}\subseteq V\subseteq\{g_V\le1\}$ ({prf:ref}`prop-minkowski-functionals`). As $g_V\le1$ on a neighbourhood of $0$ in $\mathcal{D}^m_K$, the restriction of $g_V$ to $\mathcal{D}^m_K$ is continuous ({prf:ref}`prop-seminorm-continuity`(1)). Hence $g_V\in\mathcal{P}$, and $V$ is a neighbourhood of $0$.

(4) By (1), (a) implies (b), and (b) implies (c). Because $\mathcal{D}^m_K$ is metrizable, (c) implies that the restriction of $T$ to $\mathcal{D}^m_K$ is continuous at $0$, and so it is continuous. Thus (b) and (c) are equivalent. By {prf:ref}`prop-seminorm-continuity`(4), (b) implies (d). If (d) holds and $q$ is a continuous seminorm on $G$, then $q\circ T$ is a continuous seminorm on $\mathcal{D}^m(\Omega)$ by (2), and so $T$ is continuous.
:::

For $m<\infty$ one can take $N=m$ in (2) and (4). For $m=\infty$ the number $N$ depends on $K$ in general.

:::{prf:theorem} Bounded sets and convergent sequences of test functions
:label: thm-topology-test-functions

1. The space $\mathcal{D}^m(\Omega)$ is Hausdorff and barrelled.
1. For every compact set $K\subseteq\Omega$ the space $\mathcal{D}^m_K$ is a closed subspace of $\mathcal{D}^m(\Omega)$, and its topology is the subspace topology.
1. A set $B\subseteq\mathcal{D}^m(\Omega)$ is bounded if and only if there is a compact set $K\subseteq\Omega$ such that $B$ is a bounded subset of $\mathcal{D}^m_K$. The space $\mathcal{D}(\Omega)$ is a Montel space.
1. A sequence $(\varphi_j)$ converges to $\varphi$ in $\mathcal{D}^m(\Omega)$ if and only if there is a compact set $K\subseteq\Omega$ that contains the supports of all $\varphi_j$ and of $\varphi$, and $\partial^\alpha\varphi_j\to\partial^\alpha\varphi$ uniformly for every multi-index $\alpha$ with $|\alpha|\le m$. Every Cauchy sequence in $\mathcal{D}^m(\Omega)$ converges.
1. If $\Omega\ne\emptyset$, the space $\mathcal{D}^m(\Omega)$ is not metrizable.

:::

:::{prf:proof}
(1) The norm $\|\cdot\|_{C^0}$ on $\mathcal{D}^m(\Omega)$ is continuous by {prf:ref}`thm-continuity-test-functions`(2), so the space is Hausdorff ({prf:ref}`prop-seminorm-hausdorff`). Let $p$ be a lower semicontinuous seminorm on $\mathcal{D}^m(\Omega)$. Its restriction to $\mathcal{D}^m_K$ is lower semicontinuous, and so it is continuous, because Fréchet spaces and Banach spaces are barrelled ({prf:ref}`prop-functions-supported-in-compact` and {prf:ref}`thm-baire-barrelled`). By {prf:ref}`def-test-function-space` $p$ is continuous.

(2) The subspace topology is coarser than the topology of $\mathcal{D}^m_K$, because the inclusion is continuous. It is finer, because the norms $\|\cdot\|_{C^N}$ are defined and continuous on $\mathcal{D}^m(\Omega)$. The subspace $\mathcal{D}^m_K$ is the intersection of the kernels of the functionals $\varphi\mapsto\varphi(x)$ with $x\in\Omega\setminus K$, and these are continuous.

(3) If $B$ is bounded in $\mathcal{D}^m_K$, it is bounded in $\mathcal{D}^m(\Omega)$ ({prf:ref}`prop-tvs-bounded-sets`(4)). Conversely, let $B$ be bounded in $\mathcal{D}^m(\Omega)$. If $B$ is contained in $\mathcal{D}^m_K$, then it is bounded there by (2) and {prf:ref}`prop-bounded-seminorms`. Suppose that $B$ is not contained in any of these spaces. Let $K_1\subseteq K_2\subseteq\cdots$ be an exhaustion of $\Omega$ by compact sets ({prf:ref}`thm-locally-compact-sigma-compact`). For every $j\ge1$ there are $\varphi_j\in B$ and $x_j\in\Omega\setminus K_j$ with $\varphi_j(x_j)\ne0$. The formula
$$
p(\varphi)=\sum_{j=1}^\infty\frac{j}{|\varphi_j(x_j)|}\,|\varphi(x_j)|\qquad(\varphi\in\mathcal{D}^m(\Omega))
$$
defines a seminorm. In fact, a compact set $K\subseteq\Omega$ is contained in some $K_i$, so $\varphi(x_j)=0$ for $\varphi\in\mathcal{D}^m_K$ and $j\ge i$. This also shows that $p\le C\,\|\cdot\|_{C^0}$ on $\mathcal{D}^m_K$ for some $C$, so $p$ is continuous. But $p(\varphi_j)\ge j$ for all $j$, so $B$ is not bounded, by {prf:ref}`prop-bounded-seminorms`.

A closed bounded subset of $\mathcal{D}(\Omega)$ is therefore a closed bounded subset of some $\mathcal{D}_K$, and it is compact by {prf:ref}`thm-bounded-sets-smooth-functions`(3). Together with (1) this shows that $\mathcal{D}(\Omega)$ is a Montel space.

(4) The members of a convergent sequence and its limit form a compact set, which is bounded, and so by (3) they belong to one space $\mathcal{D}^m_K$. By (2) the sequence converges there. The converse holds because the inclusion of $\mathcal{D}^m_K$ is continuous. A Cauchy sequence is bounded, since every continuous seminorm is bounded on it. So it is a Cauchy sequence in some $\mathcal{D}^m_K$ by (2) and (3), and it converges by {prf:ref}`prop-functions-supported-in-compact`.

(5) Let $K_1\subseteq K_2\subseteq\cdots$ be as in the proof of (3). As $\Omega$ is open and not empty, it is not compact, so $\Omega\setminus K_j$ is open and not empty. By {prf:ref}`thm-decomposition-test-functions`(3) for one point of this set there is $\varphi_j\in\mathcal{D}(\Omega)$ whose support is not contained in $K_j$. If the space were metrizable, there would be a decreasing sequence $U_1\supseteq U_2\supseteq\cdots$ that is a base of neighbourhoods of $0$. As $U_j$ absorbs $\varphi_j$, there would be numbers $c_j>0$ with $c_j\varphi_j\in U_j$, and so $c_j\varphi_j\to0$. This contradicts (4), because the supports of the functions $c_j\varphi_j$ are not contained in one compact subset of $\Omega$.
:::

:::{prf:example} Sequences of test functions that do not converge
:label: ex-sequences-test-functions

Let $\theta\ge0$ be a test function on $\mathbb{R}$ with $\theta\ne0$.

1. Let $\varphi_j(x)=\theta(x-j)/j$ for $j\ge1$. Then $\|\varphi_j\|_{C^N}=\|\theta\|_{C^N}/j\to0$ for all $N$. But the supports of the functions $\varphi_j$ are not contained in one compact set, so the sequence does not converge in $\mathcal{D}(\mathbb{R})$ by {prf:ref}`thm-topology-test-functions`(4).
1. Let $\psi_j(x)=\sum_{i=1}^j2^{-i}\,\theta(x-i)$. For every $N$ this is a Cauchy sequence with respect to the norm $\|\cdot\|_{C^N}$. The functions $\psi_j$ converge uniformly with all their derivatives to a smooth function whose support is not compact. So $C_c^\infty(\mathbb{R})$ is not complete in the topology that is defined by the norms $\|\cdot\|_{C^N}$ with $N\ge0$.

:::

## Operations on test functions

:::{prf:proposition} Continuous operations on test functions
:label: prop-operations-test-functions

1. If $\Omega'\subseteq\Omega$ is open, the extension of functions by $0$ is a continuous injective linear map $\mathcal{D}^m(\Omega')\to\mathcal{D}^m(\Omega)$.
1. For $0\le k\le m$ the inclusion $\mathcal{D}^m(\Omega)\to\mathcal{D}^k(\Omega)$ is continuous.
1. For every multi-index $\alpha$ with $|\alpha|\le m$ the map $\varphi\mapsto\partial^\alpha\varphi$ is a continuous linear map $\mathcal{D}^m(\Omega)\to\mathcal{D}^{m-|\alpha|}(\Omega)$.
1. For every function $a\colon\Omega\to\mathbb{F}$ of class $C^m$ the map $\varphi\mapsto a\varphi$ is a continuous linear map $\mathcal{D}^m(\Omega)\to\mathcal{D}^m(\Omega)$.
1. For every locally integrable function $f\colon\Omega\to\mathbb{F}$ the map $\varphi\mapsto\int_\Omega f\varphi\,dx$ is a continuous linear functional on $\mathcal{D}^m(\Omega)$.

:::

:::{prf:proof}
All these maps are linear, and in each case we verify condition (d) of {prf:ref}`thm-continuity-test-functions`(4) or the continuity on every $\mathcal{D}^m_K$. In (1) and (2) the norms of the image of $\varphi$ are norms of $\varphi$. In (3) $\|\partial^\alpha\varphi\|_{C^N}\le\|\varphi\|_{C^{N+|\alpha|}}$ and $\operatorname{supp}\partial^\alpha\varphi\subseteq\operatorname{supp}\varphi$. In (4) let $\chi$ be a smooth function with compact support in $\Omega$ that is equal to $1$ on a neighbourhood of $K$ ({prf:ref}`thm-decomposition-test-functions`(3)). Then $a\varphi=(\chi a)\varphi$ and $\|a\varphi\|_{C^N}\le C\,\|\chi a\|_{C^N}\|\varphi\|_{C^N}$ for $\varphi\in\mathcal{D}^m_K$. In (5) $\bigl|\int_\Omega f\varphi\,dx\bigr|\le\|\varphi\|_{C^0}\int_K|f|\,dx$ for $\varphi\in\mathcal{D}^m_K$.
:::

:::{prf:theorem} Approximation by test functions
:label: thm-regularisation-test-functions

Let $\varphi\in\mathcal{D}^m(\Omega)$, let $K=\operatorname{supp}\varphi$, and let $\varepsilon_0>0$ be such that the compact set $L=\{x\in\mathbb{R}^n:\operatorname{dist}(x,K)\le\varepsilon_0\}$ is contained in $\Omega$. For $0<\varepsilon\le\varepsilon_0$ we have
$$
\begin{aligned}
&\varrho_\varepsilon*\varphi\in\mathcal{D}_L,\qquad\partial^\alpha(\varrho_\varepsilon*\varphi)=\varrho_\varepsilon*\partial^\alpha\varphi\quad(|\alpha|\le m),\\
&\|\varrho_\varepsilon*\varphi\|_{C^N}\le\|\varphi\|_{C^N}\quad(0\le N\le m),
\end{aligned}
$$
and $\varrho_\varepsilon*\varphi\to\varphi$ in $\mathcal{D}^m(\Omega)$ for $\varepsilon\to0$. In particular $\mathcal{D}(\Omega)$ is dense in $\mathcal{D}^m(\Omega)$.
:::

:::{prf:proof}
Let $K=\emptyset$. Then $\varphi=0$, and there is nothing to prove. Let $K\ne\emptyset$. By {prf:ref}`lem-mollification`(1) $\varrho_\varepsilon*\varphi$ is smooth and vanishes outside $L$. In the formula $(\varrho_\varepsilon*\varphi)(x)=\int\varrho_\varepsilon(z)\,\varphi(x-z)\,dz$ we can differentiate $|\alpha|\le m$ times under the integral sign ({prf:ref}`thm-integrals-with-parameter`), because the derivatives of $\varphi$ are bounded. This gives the second formula. As $\varrho_\varepsilon\ge0$ and $\int\varrho_\varepsilon\,dz=1$, the third formula follows. Moreover
$$
\begin{aligned}
|\partial^\alpha(\varrho_\varepsilon*\varphi)(x)-\partial^\alpha\varphi(x)|&\le\int\varrho_\varepsilon(z)\,|\partial^\alpha\varphi(x-z)-\partial^\alpha\varphi(x)|\,dz\\
&\le\sup_{|y-x|\le\varepsilon}|\partial^\alpha\varphi(y)-\partial^\alpha\varphi(x)|.
\end{aligned}
$$
The right-hand side tends to $0$ uniformly in $x$, because $\partial^\alpha\varphi$ is uniformly continuous. So $\varrho_\varepsilon*\varphi\to\varphi$ in $\mathcal{D}^m_L$ and hence in $\mathcal{D}^m(\Omega)$.
:::

% history

Sobolev used spaces of functions with compact support in his paper of 1936 on the Cauchy problem.
A sequence converges there if its members vanish outside one bounded domain and the derivatives up
to a fixed order converge uniformly (Chapter II, §1, p. 58 of {cite}`Sobolev1936`). For his
definition of a distribution in 1945 Schwartz took the infinitely differentiable functions with compact support. A sequence converges there if its members vanish outside one compact set and all their derivatives converge uniformly (pp. 59–60 of
{cite}`Schwartz1945`).

The space $\mathcal{D}(\Omega)$ is an inductive limit of a sequence of Fréchet spaces. The duality
theory of such limits is the subject of a paper of Dieudonné and Schwartz of 1949
{cite:p}`DieudonneSchwartz1949`, and the theory of distributions was one of its main motivations
(pp. 398–399 of {cite}`Rudin1991`). Rudin defines the topology by the convex balanced sets of
{prf:ref}`thm-continuity-test-functions`(3), and he explains by an example like
{prf:ref}`ex-sequences-test-functions`(2) why the topology defined by the norms $\|\cdot\|_{C^N}$ does not suffice (Section 6.2 and Definition 6.3 of {cite}`Rudin1991`). The book of Treves treats the
spaces for all $m$, and it deduces their properties from general theorems on inductive limits
(Chapters 13 to 16 of {cite}`Treves1967`).

% formalisation-note

The spaces $\mathcal{D}^m_K$ and $\mathcal{D}^m(\Omega)$ are defined in Mathlib, in the files `ContDiffMapSupportedIn.lean` and `TestFunction.lean` of the folder `Mathlib/Analysis/Distribution`, by Anatole Dedecker and Luigi Massacci. There $\mathbb{R}^n$ is replaced by a real normed space, the functions have values in a real normed space, and the topology of $\mathcal{D}^m(\Omega)$ is defined as the finest locally convex topology of {prf:ref}`thm-continuity-test-functions`(1). The results on bounded sets, cut-off functions, decompositions, and approximation are formalised in Tau Ceti by the Tau Ceti contributors, in the files with the names `TestFunction` and `ContDiffMapSupportedIn` of the folder `TauCeti/Analysis/Distribution`. In them $\mathbb{R}^n$ is a real normed space of finite dimension.
