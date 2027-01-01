(sec-weak-mixing)=
# Weakly mixing maps, actions, and flows

A map that preserves a probability measure is weakly mixing if two independent copies of the system, run side by side, form an ergodic
system. Equivalently, for any two events, the first one and the $n$th preimage of the second one become independent as $n$ grows, if one
disregards a set of times $n$ of density zero. For example, the map $u\mapsto2u$ of the circle is weakly mixing. An irrational rotation
$u\mapsto u+\alpha$ is ergodic, but it is not weakly mixing, because the distance of two points does not change when both are rotated: the
pairs of points whose distance is less than an eighth of the circle form an invariant set that is neither a null set nor the complement of
one.

This page contains, as its main results, the theorem that weak mixing is equivalent to mixing along some proper filter and to the ergodicity
of the products with all ergodic actions on probability spaces, for all nonempty semigroups
({prf:ref}`thm-characterisations-of-weak-mixing`); the characterisations by finite-dimensional invariant spaces of functions
({prf:ref}`thm-weak-mixing-and-finite-dimensional-subspaces`) and, for commutative semigroups, by eigenfunctions
({prf:ref}`thm-weak-mixing-and-eigenfunctions`), with the case of a single map ({prf:ref}`cor-eigenvalues-of-weakly-mixing-maps`); the
characterisations of the weakly mixing maps by means of correlations and by sets of density zero ({prf:ref}`thm-weak-mixing-of-maps` and
{prf:ref}`cor-mixing-outside-density-zero`), which rest on the Koopman–von Neumann lemma ({prf:ref}`lem-koopman-von-neumann`); the theorem
that a measurable flow is weakly mixing if and only if the time means of the absolute values of the centred correlations tend to $0$
({prf:ref}`thm-weak-mixing-of-flows`), with the characterisation by eigenfunctions ({prf:ref}`cor-eigenfunctions-of-weakly-mixing-flows`);
and the theorem that a measurable flow is weakly mixing if and only if all its maps at times $t\neq0$ are ergodic
({prf:ref}`thm-time-maps-of-weakly-mixing-flows`).

It also contains the definition of weak mixing ({prf:ref}`def-weakly-mixing-action`); the theorem that weak mixing implies ergodicity
({prf:ref}`thm-weak-mixing-implies-ergodicity`); factors ({prf:ref}`thm-factors-of-weakly-mixing-actions`) and products
({prf:ref}`cor-products-of-weakly-mixing-actions`); the theorem that an equicontinuous action on a separable metric space is weakly mixing
only if the measure is a point mass ({prf:ref}`cor-equicontinuous-actions-are-not-weakly-mixing`); the theorem that the ergodic actions of
minimally almost periodic groups are weakly mixing if their Koopman representations are strongly continuous
({prf:ref}`cor-ergodic-actions-of-minimally-almost-periodic-groups`); the powers of a weakly mixing map
({prf:ref}`prop-powers-of-weakly-mixing-maps`); equivalent forms of the convergence of the time means of a flow, also after a change of its
speed ({prf:ref}`prop-time-means-of-correlations`); and examples ({prf:ref}`ex-weakly-mixing-actions`).

**Conventions.** Actions of semigroups, the preimages $s^{-1}(A)=\{x\in X:sx\in A\}$, invariant measures, almost invariant sets, and ergodic
actions are as on [](#sec-ergodic-group-actions). A semigroup $S$ that acts on $X$ and on $Y$ acts on $X\times Y$ by $s(x,y)=(sx,sy)$, and
on $X\times X$ this is the *diagonal action*. If the actions preserve the probability measures $\mu$ and $\nu$, then the action on
$X\times Y$ preserves $\mu\otimes\nu$, by {prf:ref}`prop-rules-for-product-measures`(2). The operators $U_sf(x)=f(sx)$, measurable flows,
and eigenfunctions are as on [](#sec-koopman-representations). For functions $f$ on $X$ and $g$ on $Y$ let $f\otimes g$ be the function
$(x,y)\mapsto f(x)g(y)$. If $f$ and $g$ are square integrable, then so is $f\otimes g$, and $\|f\otimes g\|_2=\|f\|_2\|g\|_2$. Filters and
limits along filters are as on [](#sec-mixing). A continuous map $f$ of a topological space is also called weakly mixing if $f\times f$ is
topologically transitive ({prf:ref}`def-topological-mixing`); that property is about open sets and does not involve a measure, and it is not
meant on this page. As usual $\mathbb{N}=\{0,1,2,\dots\}$.

(sec-wm-definition)=
## Definition and first properties

:::{prf:definition} Weakly mixing actions, maps, and flows
:label: def-weakly-mixing-action

Let $(X,\mathcal{A},\mu)$ be a probability space.

1. Let a semigroup $S$ act on $X$ by measurable maps such that the action preserves $\mu$. The action is *weakly mixing* for $\mu$ if the
   action $s(x,y)=(sx,sy)$ of $S$ on $X\times X$ is ergodic for $\mu\otimes\mu$.
1. A measurable map $T\colon X\to X$ that preserves $\mu$ is *weakly mixing* for $\mu$ if the map $T\times T$, $(x,y)\mapsto(T(x),T(y))$, of
   $X\times X$ is ergodic for $\mu\otimes\mu$.
1. A measurable flow on $X$ that preserves $\mu$ is *weakly mixing* for $\mu$ if the action of $\mathbb{R}$ is.
:::

By {prf:ref}`thm-ergodic-maps-as-actions` for $T\times T$ the map $T$ is weakly mixing if and only if the action of $\mathbb{N}$ by the
iterates of $T$ is. If $T$ is bijective and $T^{-1}$ is measurable, then this is also equivalent to the weak mixing of the action of
$\mathbb{Z}$ by the powers of $T$, because a set is almost invariant under $\mathbb{Z}$ if it is almost invariant under the generator $1$
({prf:ref}`prop-criteria-for-ergodic-actions`(2)). More generally, the definition depends only on the set of the maps $x\mapsto sx$ and not
on the semigroup that indexes them.

The ergodicity of the diagonal action makes sense for every semigroup. The other usual descriptions of weak mixing are equivalent to it for
the following semigroups. No description needs a condition on the probability space.

- *Independent events*, for every nonempty semigroup: for every finite family of events and every $\varepsilon>0$ there is one element $s$
  of the semigroup such that $\mu(A\cap s^{-1}(B))$ differs from $\mu(A)\,\mu(B)$ by less than $\varepsilon$ for all $A$ and $B$ in the
  family. In other words, the action is mixing along some proper filter ({prf:ref}`thm-characterisations-of-weak-mixing`).
- *Products*, for every nonempty semigroup: the product with every ergodic action on a probability space is ergodic
  ({prf:ref}`thm-characterisations-of-weak-mixing`).
- *Finite-dimensional subspaces*, for every semigroup: every finite-dimensional invariant subspace of $L^2(\mu)$ consists of constant
  functions ({prf:ref}`thm-weak-mixing-and-finite-dimensional-subspaces`).
- *Eigenfunctions*, for commutative semigroups: every eigenfunction is constant almost everywhere
  ({prf:ref}`thm-weak-mixing-and-eigenfunctions`). This covers single maps ({prf:ref}`cor-eigenvalues-of-weakly-mixing-maps`) and measurable
  flows ({prf:ref}`cor-eigenfunctions-of-weakly-mixing-flows`). For arbitrary semigroups the condition is necessary, but it is not
  sufficient, even for finite groups ({prf:ref}`ex-weakly-mixing-actions`(4)).
- *Means of correlations*, for single maps and for measurable flows: the means over long intervals of time of the numbers
  $|\mu(A\cap T^{-k}(B))-\mu(A)\,\mu(B)|$, or $|\mu(\varphi_t^{-1}(A)\cap B)-\mu(A)\,\mu(B)|$ for a flow $\varphi$, tend to $0$ for all
  events $A$ and $B$ ({prf:ref}`thm-weak-mixing-of-maps` and {prf:ref}`thm-weak-mixing-of-flows`).
- *Sets of density zero*, for single maps: $\mu(A\cap T^{-n}(B))$ tends to $\mu(A)\,\mu(B)$ as $n$ tends to infinity outside a set of
  density zero that may depend on $A$ and $B$ ({prf:ref}`thm-weak-mixing-of-maps`). If $L^2(\mu)$ is separable, then one such set serves all
  pairs of events ({prf:ref}`cor-mixing-outside-density-zero`(2)).

:::{prf:theorem} Weak mixing implies ergodicity
:label: thm-weak-mixing-implies-ergodicity

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. If the action is weakly mixing
for $\mu$, then it is ergodic for $\mu$.
:::

:::{prf:proof}
The projection $(x,y)\mapsto x$ of $X\times X$ takes $\mu\otimes\mu$ to $\mu$ ({prf:ref}`prop-rules-for-product-measures`(2)), and it
commutes with the actions of $S$. So $\mu$ is ergodic by {prf:ref}`prop-factors-of-ergodic-actions`(1).
:::

By {prf:ref}`cor-diagonal-action-of-a-mixing-action` every action that is mixing along a proper filter is weakly mixing. So for maps, and
for the actions of topological groups that are not compact, weak mixing lies between mixing and ergodicity ({prf:ref}`def-mixing-action`).
The irrational rotations of the circle are ergodic and not weakly mixing ({prf:ref}`ex-weakly-mixing-actions`(2)), and
{prf:ref}`ex-weakly-mixing-actions`(3) gives an action of $\mathbb{Z}^2$ that is weakly mixing and not mixing.

:::{prf:theorem} Factors of weakly mixing actions
:label: thm-factors-of-weakly-mixing-actions

Let a semigroup $S$ act on two probability spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ by measurable maps, and let
$\varphi\colon X\to Y$ be a factor map from the action on $X$ to the action on $Y$. If the action on $X$ preserves $\mu$ and is weakly
mixing, then the action on $Y$ preserves $\nu$ and is weakly mixing.
:::

:::{prf:proof}
The measure $\nu=\varphi_{*}\mu$ is invariant by {prf:ref}`prop-factors-of-ergodic-actions`(1). The map
$(x,x')\mapsto(\varphi(x),\varphi(x'))$ is a factor map from $X\times X$ to $Y\times Y$ by
{prf:ref}`prop-rules-for-factor-maps-of-actions`(5). Hence $\nu\otimes\nu$ is the image of the ergodic measure $\mu\otimes\mu$, and it is
ergodic by {prf:ref}`prop-factors-of-ergodic-actions`(1).
:::

In particular, if two actions on probability spaces are isomorphic modulo null sets ({prf:ref}`def-isomorphism-of-actions`), then one of
them is weakly mixing if and only if the other one is. By {prf:ref}`cor-factor-maps-of-maps-and-actions`(1) the theorem also holds for the
factors of a weakly mixing map.

(sec-wm-filters)=
## Independence, filters, and products

The first theorem expresses the ergodicity of the diagonal action by the correlations $\mu(A\cap s^{-1}(B))$ of pairs of events. It needs no
averages over the semigroup.

:::{prf:theorem} Characterisations of weak mixing
:label: thm-characterisations-of-weak-mixing

Let a nonempty semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. The following are
equivalent:

- (a) the action is weakly mixing;
- (b) for all $A_1,\dots,A_n\in\mathcal{A}$ and every $\varepsilon>0$ there is $s\in S$ with
  $\big|\mu(A_i\cap s^{-1}(A_j))-\mu(A_i)\mu(A_j)\big|<\varepsilon$ for all $i,j\in\{1,\dots,n\}$;
- (c) the action is mixing along some proper filter on $S$;
- (d) for every action of $S$ on a probability space $(Y,\mathcal{B},\nu)$ that is ergodic for $\nu$, the action $s(x,y)=(sx,sy)$ of $S$ on
  $X\times Y$ is ergodic for $\mu\otimes\nu$.
:::

:::{prf:proof}
All functions in this proof are real.

(a)$\Rightarrow$(b): Let $f_i=1_{A_i}-\mu(A_i)$. Since $\int f_j(sx)\,d\mu(x)=\int f_j\,d\mu=0$, we have

$$
c_{ij}(s)=\int f_i(x)\,f_j(sx)\,d\mu(x)=\mu\big(A_i\cap s^{-1}(A_j)\big)-\mu(A_i)\,\mu(A_j)\qquad(s\in S).
$$

Suppose that for every $s\in S$ there are $i$ and $j$ with $|c_{ij}(s)|\geq\varepsilon$. Let $F=\sum_jf_j\otimes f_j\in L^2(\mu\otimes\mu)$.
The Koopman operators $V_s$ of the diagonal action satisfy

$$
\langle V_sF,F\rangle=\sum_{i,j}\int\int f_j(sx)\,f_j(sy)\,f_i(x)\,f_i(y)\,d\mu(x)\,d\mu(y)=\sum_{i,j}c_{ij}(s)^2\geq\varepsilon^2
$$

for every $s\in S$. So $\langle h,F\rangle\geq\varepsilon^2$ for every $h$ in the closed convex hull of $\{V_sF:s\in S\}$. By
{prf:ref}`cor-ergodicity-and-convex-hulls`, applied to the ergodic action on $X\times X$, this hull contains the constant function
$\int F\,d(\mu\otimes\mu)=\sum_j\big(\int f_j\,d\mu\big)^2=0$. This is a contradiction.

(b)$\Rightarrow$(c): For $A_1,\dots,A_n\in\mathcal{A}$ and $\varepsilon>0$ let $M(A_1,\dots,A_n;\varepsilon)$ be the set of the $s\in S$
that satisfy the condition in (b). These sets are not empty, and the intersection of two of them contains the set
$M(A_1,\dots,A_n,B_1,\dots,B_m;\min(\varepsilon,\delta))$ if they are $M(A_1,\dots,A_n;\varepsilon)$ and $M(B_1,\dots,B_m;\delta)$. So the
sets that contain one of them form a proper filter, and the action is mixing along it.

(c)$\Rightarrow$(d): Let the action on $X$ be mixing along the proper filter $\mathcal{F}$, and let $W_s$ be the Koopman operators of the
action on $X\times Y$. Let $F\in L^2(\mu\otimes\nu)$ with $W_sF=F$ for every $s\in S$. We first show that $\langle F,f\otimes g\rangle=0$
for all $f\in L^2(\mu)$ with $\int f\,d\mu=0$ and all $g\in L^2(\nu)$. The linear combinations of functions $a\otimes b$ with
$a\in L^2(\mu)$ and $b\in L^2(\nu)$ are dense in $L^2(\mu\otimes\nu)$. Indeed, let $h\in L^2(\mu\otimes\nu)$ be orthogonal to all of them.
Then the finite measures with the densities $h^+$ and $h^-$ with respect to $\mu\otimes\nu$ agree on the sets $A\times B$ with
$A\in\mathcal{A}$ and $B\in\mathcal{B}$, and so they are equal ({prf:ref}`thm-uniqueness-of-measures`(2) and
{prf:ref}`prop-maps-into-products`(2)). This means that $h=0$, and the density follows from {prf:ref}`prop-orthogonal-complement`(4). Let
$\varepsilon>0$, and let $G=\sum_{k=1}^ma_k\otimes b_k$ be such a combination with $\|F-G\|_2\leq\varepsilon$. For every $s\in S$ the
operator $W_s$ is isometric, and

$$
\begin{aligned}
|\langle F,f\otimes g\rangle|&=|\langle W_sF,W_s(f\otimes g)\rangle|=|\langle F,U_sf\otimes U_sg\rangle|\\
&\leq\varepsilon\,\|f\|_2\|g\|_2+\sum_{k=1}^m\Big|\int a_k(x)\,f(sx)\,d\mu(x)\Big|\,\|b_k\|_2\,\|g\|_2 .
\end{aligned}
$$

By {prf:ref}`thm-mixing-and-square-integrable-functions` the integrals tend to $\int a_k\,d\mu\int f\,d\mu=0$ along $\mathcal{F}$. Since
$\mathcal{F}$ is proper, it follows that $|\langle F,f\otimes g\rangle|\leq\varepsilon\,\|f\|_2\|g\|_2$, and $\varepsilon$ was arbitrary.

Let $h(y)=\int F(x,y)\,d\mu(x)$. This is defined for almost every $y$, and $h\in L^2(\nu)$ by the Cauchy–Schwarz inequality and Fubini's
theorem. For $f\in L^2(\mu)$ with $m=\int f\,d\mu$ and $g\in L^2(\nu)$ we obtain

$$
\langle F,f\otimes g\rangle=\langle F,m\otimes g\rangle=m\int hg\,d\nu=\langle1\otimes h,f\otimes g\rangle .
$$

By the density above, $F=1\otimes h$ in $L^2(\mu\otimes\nu)$, that is, $F(x,y)=h(y)$ for almost every $(x,y)$. For $s\in S$ we have
$F(sx,sy)=F(x,y)$ for almost every $(x,y)$, and so $h(sy)=h(y)$ for almost every $y$ ({prf:ref}`prop-null-sets-in-products`(2)). Since the
action on $Y$ is ergodic, $h$ is constant almost everywhere by {prf:ref}`thm-ergodicity-and-fixed-vectors`, and so is $F$. By the same
theorem the action on $X\times Y$ is ergodic.

(d)$\Rightarrow$(a): Let $Y=\{y\}$ with $\nu(Y)=1$ and $sy=y$ for every $s$. This action is ergodic, and so the action on $X\times Y$ is
ergodic. Its image under the projection to $X$ is $\mu$, and so $\mu$ is ergodic ({prf:ref}`prop-factors-of-ergodic-actions`(1)). Now (d)
for $Y=X$ is (a).
:::

In the condition (b) one element of the semigroup has to work for finitely many pairs of events at the same time. For the action of
$\mathbb{N}$ by the iterates of a map and the filter of the cofinite subsets of $\mathbb{N}$, the condition in (c) is mixing
({prf:ref}`def-mixing-action`(2)). For a map that is weakly mixing, but not mixing, the filter in (c) is another one.

:::{prf:corollary} Products of weakly mixing actions
:label: cor-products-of-weakly-mixing-actions

Let a nonempty semigroup $S$ act on two probability spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ such that the actions preserve
$\mu$ and $\nu$. The action $s(x,y)=(sx,sy)$ of $S$ on $X\times Y$ is weakly mixing for $\mu\otimes\nu$ if and only if both actions are
weakly mixing.
:::

:::{prf:proof}
If the product is weakly mixing, then so are its factors $X$ and $Y$ ({prf:ref}`prop-rules-for-factor-maps-of-actions`(6) and
{prf:ref}`thm-factors-of-weakly-mixing-actions`). Conversely let both actions be weakly mixing. The action on $Y\times Y$ is ergodic. By
{prf:ref}`thm-characterisations-of-weak-mixing`(d) for $X$ the action on $X\times(Y\times Y)$ is ergodic, and by the same theorem the action
on $X\times(X\times(Y\times Y))$ is ergodic. The map $(x,(x',(y,y')))\mapsto((x,y),(x',y'))$ commutes with the actions, and it takes the
product measure on this space to $(\mu\otimes\nu)\otimes(\mu\otimes\nu)$: both measures have the value $\mu(A)\,\nu(B)\,\mu(A')\,\nu(B')$ at
$(A\times B)\times(A'\times B')$, and these sets form a $\pi$-system that generates the $\sigma$-algebra
({prf:ref}`thm-uniqueness-of-measures`(2) and {prf:ref}`prop-maps-into-products`(2)). So the diagonal action on
$(X\times Y)\times(X\times Y)$ is ergodic by {prf:ref}`prop-factors-of-ergodic-actions`(1).
:::

By induction the diagonal action on $X^n$ is weakly mixing for every $n\geq1$ if the action on $X$ is, and in particular it is ergodic.

:::{prf:corollary} Equicontinuous actions are not weakly mixing
:label: cor-equicontinuous-actions-are-not-weakly-mixing

Let $X$ be a separable metric space, let $\mu$ be a Borel probability measure on $X$, and let a nonempty semigroup $S$ act on $X$ such that
the action preserves $\mu$. Suppose that the maps $x\mapsto sx$ with $s\in S$ form an equicontinuous family, for example that all of them
are isometric. If the action is weakly mixing for $\mu$, then $\mu$ is a point mass.
:::

:::{prf:proof}
By {prf:ref}`thm-characterisations-of-weak-mixing` the action is mixing along a proper filter, and so $\mu$ is a point mass by
{prf:ref}`thm-equicontinuous-actions-are-not-mixing`.
:::

(sec-wm-spectrum)=
## Invariant subspaces and eigenfunctions

A function $F$ on $X\times X$ that is invariant under the diagonal action is the kernel of an integral operator which commutes with the
Koopman operators. If $F$ is square integrable, the operator is compact, and its eigenspaces are finite-dimensional invariant spaces of
functions on $X$.

:::{prf:theorem} Weak mixing and finite-dimensional subspaces
:label: thm-weak-mixing-and-finite-dimensional-subspaces

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. The action is weakly mixing if
and only if every finite-dimensional linear subspace $E$ of the complex Hilbert space $L^2(\mu)$ with $U_s(E)\subseteq E$ for every $s\in S$
consists of constant functions.
:::

:::{prf:proof}
For $k\in L^2(\mu\otimes\mu)$ let $T_k$ be the integral operator $(T_kf)(x)=\int k(x,y)f(y)\,d\mu(y)$ of $L^2(\mu)$
({prf:ref}`thm-hilbert-schmidt-integral-operators`).

Let the action be weakly mixing, and let $E$ be a finite-dimensional invariant subspace with the orthonormal basis $f_1,\dots,f_n$. Let
$k(x,y)=\sum_if_i(x)\overline{f_i(y)}$, so that $T_kf=\sum_i\langle f,f_i\rangle f_i$ is the orthogonal projection onto $E$. For $s\in S$
the operator $U_s$ maps $E$ isometrically into itself ({prf:ref}`prop-rules-for-the-koopman-representation`(1)), and so
$U_sf_i=\sum_ju_{ji}f_j$ with a unitary matrix $(u_{ji})$. Hence

$$
k(sx,sy)=\sum_i(U_sf_i)(x)\,\overline{(U_sf_i)(y)}=\sum_{j,l}\Big(\sum_iu_{ji}\overline{u_{li}}\Big)f_j(x)\overline{f_l(y)}=k(x,y)
$$

for almost every $(x,y)$. The diagonal action is ergodic, and so $k$ is equal almost everywhere to a constant $c$
({prf:ref}`thm-ergodicity-and-fixed-vectors`). Therefore the projection $f\mapsto T_kf=c\int f\,d\mu$ has only constant functions in its
range $E$.

Conversely let all finite-dimensional invariant subspaces consist of constant functions, and let $k\in L^2(\mu\otimes\mu)$ with
$k(sx,sy)=k(x,y)$ for every $s\in S$ and almost every $(x,y)$. For $f\in L^2(\mu)$, $s\in S$, and almost every $x$ the invariance of $\mu$
gives

$$
\begin{aligned}
(T_kf)(sx)&=\int k(sx,y)f(y)\,d\mu(y)=\int k(sx,sy)f(sy)\,d\mu(y)\\
&=\int k(x,y)f(sy)\,d\mu(y)=(T_kU_sf)(x),
\end{aligned}
$$

that is, $U_sT_k=T_kU_s$. The adjoint of $T_k$ is the integral operator of the kernel $\overline{k(y,x)}$, by Fubini's theorem, and this
kernel is invariant as well. So $K=T_k^*T_k$ commutes with all operators $U_s$. This is a self-adjoint Hilbert–Schmidt operator
({prf:ref}`prop-hilbert-schmidt-norm`(3)), and hence it is compact ({prf:ref}`thm-hilbert-schmidt-singular-values`). Its eigenspaces for
eigenvalues different from $0$ have finite dimension ({prf:ref}`thm-compact-self-adjoint-spectral-theorem`(2)), and they are invariant under
the operators $U_s$. By assumption they consist of constant functions. Eigenspaces for different eigenvalues are orthogonal, and the sum of
all eigenspaces is dense (parts (1) and (4) of the same theorem). So every function $f$ with $\int f\,d\mu=0$, being orthogonal to the
constant functions, lies in the kernel of $K$, which is also the kernel of $T_k$ ({prf:ref}`prop-hilbert-adjoint`(5)). The function $h=T_k1$
satisfies $U_sh=T_kU_s1=h$, and so the line $\mathbb{C}h$ is invariant and $h$ is a constant $c$. Hence $T_kf=c\int f\,d\mu$ for every
$f\in L^2(\mu)$. This is also the integral operator of the constant kernel $c$, and so $k=c$ almost everywhere
({prf:ref}`thm-hilbert-schmidt-integral-operators`(2)). By {prf:ref}`thm-ergodicity-and-fixed-vectors` the diagonal action is ergodic.
:::

The restriction of the operators $U_s$ to a finite-dimensional invariant subspace is a finite-dimensional unitary representation. Groups
without nontrivial representations of this kind therefore have the following property.

:::{prf:corollary} Ergodic actions of minimally almost periodic groups
:label: cor-ergodic-actions-of-minimally-almost-periodic-groups

Let $G$ be a minimally almost periodic topological group that acts on a probability space $(X,\mathcal{A},\mu)$ such that the action is
ergodic for $\mu$ and the map $g\mapsto\pi(g)f$ from $G$ to $L^2(\mu)$ is continuous for every $f\in L^2(\mu)$. Then the action is weakly
mixing for $\mu$.
:::

:::{prf:proof}
Let $E\neq0$ be a finite-dimensional subspace of $L^2(\mu)$ that is invariant under all operators $U_g=\pi(g^{-1})$. The operators $\pi(g)$
restrict to unitary operators of $E$, and in an orthonormal basis of $E$ this gives a continuous homomorphism from $G$ to the unitary group
$U(d)$ with $d=\dim E$. It is trivial by assumption. So $\pi(g)f=f$ for all $g\in G$ and $f\in E$, and $f$ is constant by
{prf:ref}`thm-ergodicity-and-fixed-vectors`. The claim follows from {prf:ref}`thm-weak-mixing-and-finite-dimensional-subspaces`.
:::

The continuity is satisfied for the actions in {prf:ref}`thm-koopman-operators-of-continuous-actions` and
{prf:ref}`thm-koopman-representations-of-measurable-actions`. For commutative semigroups the finite-dimensional subspaces split into
eigenspaces.

:::{prf:theorem} Weak mixing and eigenfunctions
:label: thm-weak-mixing-and-eigenfunctions

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$.

1. If the action is weakly mixing, then every eigenfunction of the action is constant almost everywhere.
1. If $S$ is commutative and every eigenfunction of the action in $L^2(\mu)$ is constant almost everywhere, then the action is weakly
   mixing.
:::

:::{prf:proof}
(1) Let $f$ be an eigenfunction for $\chi$. The function $F(x,y)=f(x)\overline{f(y)}$ is measurable up to a null set, and
$F(sx,sy)=|\chi(s)|^2F(x,y)=F(x,y)$ for every $s\in S$ and almost every $(x,y)$. Since the diagonal action is ergodic, $F$ is equal almost
everywhere to a constant $c$ ({prf:ref}`thm-invariant-functions-of-ergodic-actions`). For almost every $y$ we have $f(x)\overline{f(y)}=c$
for almost every $x$ ({prf:ref}`prop-null-sets-in-products`(2)). The set of the $y$ with $f(y)\neq0$ is not a null set, and so it contains
such a point $y$. Then $f(x)=c/\overline{f(y)}$ for almost every $x$.

(2) Let $E$ be a finite-dimensional subspace of $L^2(\mu)$ with $U_s(E)\subseteq E$ for every $s\in S$. The restrictions $V_s$ of the
operators $U_s$ to $E$ are isometries of a finite-dimensional space, and so they are unitary. They commute with each other, and hence also
with the operators $V_s^*=V_s^{-1}$. The operators $\frac12(V_s+V_s^*)$ and $\frac1{2i}(V_s-V_s^*)$ with $s\in S$ are self-adjoint and
commute with each other. By {prf:ref}`thm-simultaneous-diagonalisation` the space $E$ is the sum of joint eigenspaces of these operators. On
such an eigenspace every $V_s$ is the multiplication by a number $\chi(s)$, and $|\chi(s)|=1$. So the elements different from $0$ of a joint
eigenspace are eigenfunctions of the action, and they are constant by assumption. Hence $E$ consists of constant functions, and the action
is weakly mixing by {prf:ref}`thm-weak-mixing-and-finite-dimensional-subspaces`.
:::

Commutativity is needed in (2): a finite group can act ergodically without nonconstant eigenfunctions, but not weakly mixing
({prf:ref}`ex-weakly-mixing-actions`(4)). For a single map the theorem reads as follows.

:::{prf:corollary} Eigenvalues of weakly mixing maps
:label: cor-eigenvalues-of-weakly-mixing-maps

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space $(X,\mathcal{A},\mu)$. The following are equivalent:

- (a) $T$ is weakly mixing;
- (b) every eigenfunction of $T$ in $L^2(\mu)$ is constant almost everywhere;
- (c) $T$ is ergodic, and $1$ is the only eigenvalue of $T$ on $L^2(\mu)$.
:::

:::{prf:proof}
The eigenfunctions of $T$ in $L^2(\mu)$ are the eigenfunctions in $L^2(\mu)$ of the action of $\mathbb{N}$ by the iterates of $T$, because
$f\circ T=cf$ implies $f\circ T^n=c^nf$, and $|c|=1$ ({prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(1)). So (a) and (b) are
equivalent by {prf:ref}`thm-weak-mixing-and-eigenfunctions`. If (b) holds, then a function $f\neq0$ in $L^2(\mu)$ with $f\circ T=f$ is
constant, so that $T$ is ergodic by {prf:ref}`thm-ergodicity-and-invariant-functions`(3), and an eigenfunction, being constant and not $0$,
belongs to the eigenvalue $1$. If (c) holds, then every eigenfunction $f$ in $L^2(\mu)$ satisfies $f\circ T=f$, and it is constant almost
everywhere by {prf:ref}`thm-ergodicity-and-invariant-functions`(1).
:::

(sec-wm-means)=
## Means of correlations

For a single map the filter in {prf:ref}`thm-characterisations-of-weak-mixing` can be made explicit: it can be taken to consist of the sets
whose complements have density zero ({prf:ref}`cor-mixing-outside-density-zero`(1)). The following lemma on sequences compares convergence
outside a set of density zero with the convergence of means. The *density-zero ideal* $\mathcal{Z}$ is the family of the sets
$J\subseteq\mathbb{N}$ with $|J\cap\{0,\dots,n-1\}|/n\to0$ as $n\to\infty$ ({prf:ref}`def-density-zero-ideal`).

:::{prf:lemma} Koopman–von Neumann lemma
:label: lem-koopman-von-neumann

Let $a_0,a_1,\dots$ be a bounded sequence of nonnegative real numbers. The following are equivalent:

- (a) $\frac1n\sum_{k=0}^{n-1}a_k\to0$ as $n\to\infty$;
- (b) $\frac1n\sum_{k=0}^{n-1}a_k^2\to0$ as $n\to\infty$;
- (c) there is a set $J\in\mathcal{Z}$ such that $a_n\to0$ as $n$ tends to infinity outside $J$.
:::

:::{prf:proof}
Let $a_k\leq C$ for all $k$. The equivalence of (a) and (b) follows from

$$
\frac1n\sum_{k=0}^{n-1}a_k^2\leq\frac Cn\sum_{k=0}^{n-1}a_k\qquad\text{and}\qquad
\Big(\frac1n\sum_{k=0}^{n-1}a_k\Big)^2\leq\frac1n\sum_{k=0}^{n-1}a_k^2 ,
$$

where the second inequality is the Cauchy–Schwarz inequality.

(c)$\Rightarrow$(a): Let $\varepsilon>0$, and let $m$ be such that $a_n\leq\varepsilon$ for all $n\geq m$ with $n\notin J$. Then
$\sum_{k<n}a_k\leq Cm+C|J\cap\{0,\dots,n-1\}|+\varepsilon n$, and so the upper limit of the means is at most $\varepsilon$.

(a)$\Rightarrow$(c): For $m\geq1$ let $J_m=\{k\in\mathbb{N}:a_k\geq\frac1m\}$. Then $J_1\subseteq J_2\subseteq\cdots$, and
$|J_m\cap\{0,\dots,n-1\}|\leq m\sum_{k<n}a_k$. So $J_m\in\mathcal{Z}$, and there are integers $0<n_1<n_2<\cdots$ with
$|J_m\cap\{0,\dots,n-1\}|\leq\frac nm$ for all $n\geq n_m$. Let $J$ be the union of the sets $J_m\cap\{n_m,\dots,n_{m+1}-1\}$ with $m\geq1$.
If $n_m<n\leq n_{m+1}$, then $J\cap\{0,\dots,n-1\}\subseteq J_m\cap\{0,\dots,n-1\}$ has at most $\frac nm$ elements. So $J\in\mathcal{Z}$.
If $k\geq n_m$ and $k\notin J$, then $n_l\leq k<n_{l+1}$ for some $l\geq m$ and $k\notin J_l$, and hence $a_k<\frac1l\leq\frac1m$.
:::

For sequences that are not bounded (c) does not imply (a). Let $a_n=n$ if $n$ is a power of $2$, and $a_n=0$ otherwise. The powers of $2$
form a set in $\mathcal{Z}$, but for $n=2^m+1$ the mean $\frac1n\sum_{k=0}^{n-1}a_k$ is at least $\frac{2^m}{2^m+1}\geq\frac12$.

:::{prf:theorem} Weakly mixing maps
:label: thm-weak-mixing-of-maps

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space $(X,\mathcal{A},\mu)$. The following are equivalent:

- (a) $T$ is weakly mixing;
- (b) for all $A,B\in\mathcal{A}$

  $$
  \frac1n\sum_{k=0}^{n-1}\big|\mu(A\cap T^{-k}(B))-\mu(A)\,\mu(B)\big|\to0\qquad\text{as }n\to\infty;
  $$

- (c) for all $A,B\in\mathcal{A}$ there is a set $J\in\mathcal{Z}$ such that $\mu(A\cap T^{-n}(B))\to\mu(A)\,\mu(B)$ as $n$ tends to
  infinity outside $J$.
:::

:::{prf:proof}
The conditions (b) and (c) are equivalent by {prf:ref}`lem-koopman-von-neumann`.

(a)$\Rightarrow$(b): Let $g=1_A-\mu(A)$, $f=1_B-\mu(B)$, and $c_k=\int f(T^k(x))\,g(x)\,d\mu(x)$, so that
$c_k=\mu(A\cap T^{-k}(B))-\mu(A)\mu(B)$. Then

$$
\frac1n\sum_{k=0}^{n-1}c_k^2=\int\frac1n\sum_{k=0}^{n-1}(f\otimes f)\circ(T\times T)^k\;(g\otimes g)\,d(\mu\otimes\mu),
$$

and by the mean ergodic theorem for the ergodic map $T\times T$ ({prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`(2)) the right side
tends to $\int f\otimes f\,d(\mu\otimes\mu)\int g\otimes g\,d(\mu\otimes\mu)=0$. By {prf:ref}`lem-koopman-von-neumann` the means of $|c_k|$
tend to $0$.

(b)$\Rightarrow$(a): Let $A_1,\dots,A_m\in\mathcal{A}$ and $\varepsilon>0$. The means over $k<n$ of the sum of the numbers
$|\mu(A_i\cap T^{-k}(A_j))-\mu(A_i)\mu(A_j)|$ over all $i$ and $j$ tend to $0$ as $n\to\infty$. So for some $k$ this sum is less than
$\varepsilon$. Hence the action of $\mathbb{N}$ by the iterates of $T$ satisfies the condition (b) of
{prf:ref}`thm-characterisations-of-weak-mixing`.
:::

:::{prf:corollary} Mixing outside a set of density zero
:label: cor-mixing-outside-density-zero

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space $(X,\mathcal{A},\mu)$.

1. The map $T$ is weakly mixing if and only if the action of $\mathbb{N}$ by its iterates is mixing along the filter of the sets whose
   complements belong to $\mathcal{Z}$.
1. Let $L^2(\mu)$ be separable. The map $T$ is weakly mixing if and only if there is a set $J\in\mathcal{Z}$ such that for all
   $A,B\in\mathcal{A}$ the numbers $\mu(A\cap T^{-n}(B))$ tend to $\mu(A)\,\mu(B)$ as $n$ tends to infinity outside $J$.
:::

:::{prf:proof}
(1) The filter is proper, because $\mathbb{N}\notin\mathcal{Z}$. So if the action is mixing along it, then the action is weakly mixing
({prf:ref}`thm-characterisations-of-weak-mixing`), and hence so is $T$ ({prf:ref}`thm-ergodic-maps-as-actions`). Conversely let $T$ be
weakly mixing, and let $A,B\in\mathcal{A}$ and $\varepsilon>0$. For the set $J$ in {prf:ref}`thm-weak-mixing-of-maps`(c) the numbers $n$
with $|\mu(A\cap T^{-n}(B))-\mu(A)\mu(B)|\geq\varepsilon$ belong to the union of $J$ and a finite set, and so they form a set in
$\mathcal{Z}$.

(2) If there is such a set $J$, then $T$ is weakly mixing by {prf:ref}`thm-weak-mixing-of-maps`(c). Conversely let $T$ be weakly mixing. The
set of the indicator functions is a separable subspace of $L^2(\mu)$ ({prf:ref}`thm-separable-metric-spaces`), and
$\|1_A-1_B\|_2^2=\mu(A\mathbin{\triangle}B)$. So there are $A_1,A_2,\dots\in\mathcal{A}$ such that for every $A\in\mathcal{A}$ and every
$\varepsilon>0$ there is $i$ with $\mu(A\mathbin{\triangle}A_i)<\varepsilon$. Let

$$
a_n=\sum_{i,j\geq1}2^{-i-j}\,\big|\mu(A_i\cap T^{-n}(A_j))-\mu(A_i)\,\mu(A_j)\big|\leq1 .
$$

The means over $k<n$ of each summand tend to $0$ by {prf:ref}`thm-weak-mixing-of-maps`(b). The sum over the pairs with $i+j>m$ is at most
$\varepsilon$ for all $n$ if $m$ is large. So the means of the sequence $(a_n)$ tend to $0$, and by {prf:ref}`lem-koopman-von-neumann` there
is $J\in\mathcal{Z}$ with $a_n\to0$ as $n$ tends to infinity outside $J$. Then $\mu(A_i\cap T^{-n}(A_j))$ tends to $\mu(A_i)\mu(A_j)$
outside $J$ for all $i$ and $j$. Let $A,B\in\mathcal{A}$ and $\varepsilon>0$, and choose $i$ and $j$ with
$\mu(A\mathbin{\triangle}A_i)<\varepsilon$ and $\mu(B\mathbin{\triangle}A_j)<\varepsilon$. Since $T$ preserves $\mu$, the numbers
$\mu(A\cap T^{-n}(B))$ and $\mu(A_i\cap T^{-n}(A_j))$ differ by less than $2\varepsilon$ for every $n$, and so do $\mu(A)\mu(B)$ and
$\mu(A_i)\mu(A_j)$. Hence $|\mu(A\cap T^{-n}(B))-\mu(A)\mu(B)|<5\varepsilon$ for all large $n$ outside $J$.
:::

:::{prf:proposition} Powers of weakly mixing maps
:label: prop-powers-of-weakly-mixing-maps

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space $(X,\mathcal{A},\mu)$, and let $k\geq1$ be an integer. The map $T$ is
weakly mixing if and only if $T^k$ is weakly mixing.
:::

:::{prf:proof}
If $T$ is weakly mixing and $a_n=|\mu(A\cap T^{-n}(B))-\mu(A)\mu(B)|$, then
$\frac1n\sum_{j=0}^{n-1}a_{kj}\leq k\cdot\frac1{kn}\sum_{i=0}^{kn-1}a_i$, and this tends to $0$. So $T^k$ is weakly mixing by
{prf:ref}`thm-weak-mixing-of-maps`. Conversely let $T^k$ be weakly mixing. A set that is almost invariant under $T\times T$ is almost
invariant under $(T\times T)^k=T^k\times T^k$ ({prf:ref}`prop-nonsingular-maps`(3)). So $T\times T$ is ergodic.
:::

The powers of an ergodic map need not be ergodic. If $T$ is the exchange of two points of measure $\frac12$, then $T$ is ergodic and $T^2$
is the identity.

(sec-wm-flows)=
## Flows

For a flow the means over intervals of time take the place of the means over $k<n$. The following conditions are equivalent forms of the
convergence of these means.

:::{prf:proposition} Time means of correlations
:label: prop-time-means-of-correlations

Let $\varphi$ be a measurable flow on a probability space $(X,\mathcal{A},\mu)$ that preserves $\mu$, and let $c\neq0$ be a real number. The
following are equivalent:

- (a) for all $A,B\in\mathcal{A}$

  $$
  \frac1T\int_0^T\big|\mu(\varphi_t^{-1}(A)\cap B)-\mu(A)\,\mu(B)\big|\,dt\to0\qquad\text{as }T\to\infty;
  $$

- (b) for all $A,B\in\mathcal{A}$

  $$
  \frac1T\int_0^T\big(\mu(\varphi_t^{-1}(A)\cap B)-\mu(A)\,\mu(B)\big)^2\,dt\to0\qquad\text{as }T\to\infty;
  $$

- (c) for all $f,g\in L^2(\mu)$

  $$
  \frac1T\int_0^T\Big|\int f(\varphi_t(x))\,\overline{g(x)}\,d\mu(x)-\int f\,d\mu\int\overline g\,d\mu\Big|\,dt\to0
  \qquad\text{as }T\to\infty;
  $$

- (d) for all $A,B\in\mathcal{A}$

  $$
  \frac1T\int_0^T\big|\mu(\varphi_{ct}^{-1}(A)\cap B)-\mu(A)\,\mu(B)\big|\,dt\to0\qquad\text{as }T\to\infty .
  $$
:::

:::{prf:proof}
All integrands are continuous functions of $t$ by {prf:ref}`cor-koopman-group-of-a-flow`. A number $a\in[0,1]$ satisfies $a^2\leq a$, and
$\big(\frac1T\int_0^Ta(t)\,dt\big)^2\leq\frac1T\int_0^Ta(t)^2\,dt$ by the Cauchy–Schwarz inequality. So (a) and (b) are equivalent. The
condition (a) is (c) for $f=1_A$ and $g=1_B$. Let (a) hold, and let $D(f,g)$ be the upper limit as $T\to\infty$ of the means in (c). We have
$D(f,g)\leq2\|f\|_2\|g\|_2$, since every integrand is at most $2\|f\|_2\|g\|_2$, and $D(f+f',g)\leq D(f,g)+D(f',g)$, with the same
inequality in the second variable. By (a) and these inequalities $D(f,g)=0$ if $f$ and $g$ are linear combinations of indicator functions.
Such functions are dense in $L^2(\mu)$ ({prf:ref}`thm-density-simple-functions`(1)). If $f'$ and $g'$ are linear combinations of indicator
functions, then $D(f,g)\leq D(f-f',g)+D(f',g-g')\leq2\|f-f'\|_2\|g\|_2+2\|f'\|_2\|g-g'\|_2$, and this can be made arbitrarily small.

For $A,B\in\mathcal{A}$ and $t\in\mathbb{R}$ let $a_{A,B}(t)=|\mu(\varphi_t^{-1}(A)\cap B)-\mu(A)\,\mu(B)|$. The map $\varphi_t$ preserves
$\mu$, and the preimage of $\varphi_{-t}^{-1}(A)\cap B$ under it is $A\cap\varphi_t^{-1}(B)$. So $a_{A,B}(-t)=a_{B,A}(t)$. By the
substitution $s=|c|t$ the mean of $a_{A,B}(ct)$ over $[0,T]$ is the mean over $[0,|c|T]$ of the function $a_{A,B}$ if $c>0$, and of the
function $a_{B,A}$ if $c<0$. Hence (a) and (d) are equivalent.
:::

:::{prf:theorem} Weak mixing of flows and time means
:label: thm-weak-mixing-of-flows

Let $\varphi$ be a measurable flow on a probability space $(X,\mathcal{A},\mu)$ that preserves $\mu$. The flow is weakly mixing for $\mu$ if
and only if for all $A,B\in\mathcal{A}$

$$
\frac1T\int_0^T\big|\mu(\varphi_t^{-1}(A)\cap B)-\mu(A)\,\mu(B)\big|\,dt\to0\qquad\text{as }T\to\infty .
$$
:::

:::{prf:proof}
Let the flow be weakly mixing. The maps $(x,y)\mapsto(\varphi_t(x),\varphi_t(y))$ form a measurable flow on $X\times X$ by
{prf:ref}`prop-maps-into-products`(1), and it is ergodic for $\mu\otimes\mu$. Let $f=1_A-\mu(A)$ and $g=1_B-\mu(B)$, and let
$c(t)=\int f(\varphi_t(x))g(x)\,d\mu(x)=\mu(\varphi_t^{-1}(A)\cap B)-\mu(A)\mu(B)$. Then $c(t)^2$ is the integral of the product of
$(f\otimes f)(\varphi_t(x),\varphi_t(y))$ and $(g\otimes g)(x,y)$ with respect to $\mu\otimes\mu$, and by
{prf:ref}`thm-averaged-correlations-of-ergodic-flows`

$$
\frac1T\int_0^Tc(t)^2\,dt\to\int f\otimes f\,d(\mu\otimes\mu)\int g\otimes g\,d(\mu\otimes\mu)=0 .
$$

The claim follows from {prf:ref}`prop-time-means-of-correlations`.

Conversely let the condition hold, and let $A_1,\dots,A_n\in\mathcal{A}$ and $\varepsilon>0$. The means over $[0,T]$ of the sum of the
numbers $|\mu(\varphi_t^{-1}(A_j)\cap A_i)-\mu(A_i)\mu(A_j)|$ over all $i$ and $j$ tend to $0$. So this sum is less than $\varepsilon$ for
some $t$, and the action of $\mathbb{R}$ is weakly mixing by {prf:ref}`thm-characterisations-of-weak-mixing`(b).
:::

Often the condition of the theorem is taken as the definition of weak mixing for flows, and the condition (b) or the condition (c) of
{prf:ref}`thm-weak-mixing-of-maps` as the definition for maps.

:::{prf:corollary} Eigenfunctions of weakly mixing flows
:label: cor-eigenfunctions-of-weakly-mixing-flows

Let $\varphi$ be a measurable flow on a probability space $(X,\mathcal{A},\mu)$ that preserves $\mu$. The flow is weakly mixing for $\mu$ if
and only if every function $f\colon X\to\mathbb{C}$ that is measurable for $\mathcal{A}_\mu$, and for which there is $\lambda\in\mathbb{R}$
with $f\circ\varphi_t=e^{i\lambda t}f$ almost everywhere for every $t\in\mathbb{R}$, is constant almost everywhere.
:::

:::{prf:proof}
Such a function is equal to $0$ almost everywhere, or it is an eigenfunction. So one half is
{prf:ref}`thm-weak-mixing-and-eigenfunctions`(1). Conversely let all these functions be constant almost everywhere, and let $f\in L^2(\mu)$
be an eigenfunction for $\chi$. By {prf:ref}`prop-eigenvalues-of-a-measurable-flow`(1) there is $\lambda\in\mathbb{R}$ with
$\chi(t)=e^{i\lambda t}$ for all $t$, and so $f$ is constant almost everywhere. By {prf:ref}`thm-weak-mixing-and-eigenfunctions`(2) the flow
is weakly mixing.
:::

The speed of a measurable flow $\varphi$ does not matter for weak mixing. For a real number $c\neq0$ the measurable flow
$(t,x)\mapsto\varphi_{ct}(x)$ consists of the same maps as $\varphi$. So the same subsets of $X\times X$ are almost invariant under the two
diagonal actions, and this flow is weakly mixing if and only if $\varphi$ is. For $c=-1$ this is the reversal of time. The following theorem
is about the single maps of a flow.

:::{prf:theorem} Time maps of weakly mixing flows
:label: thm-time-maps-of-weakly-mixing-flows

Let $\varphi$ be a measurable flow on a probability space $(X,\mathcal{A},\mu)$ that preserves $\mu$. The following are equivalent:

- (a) the flow is weakly mixing for $\mu$;
- (b) the time map $\varphi_t$ is ergodic for $\mu$ for every $t\neq0$;
- (c) the time map $\varphi_t$ is weakly mixing for $\mu$ for every $t\neq0$;
- (d) the time map $\varphi_t$ is weakly mixing for $\mu$ for some $t\in\mathbb{R}$.
:::

:::{prf:proof}
(a)$\Rightarrow$(b): The flow is ergodic ({prf:ref}`thm-weak-mixing-implies-ergodicity`). If $\varphi_t$ is not ergodic for some $t\neq0$,
then the flow has an eigenvalue $\lambda\neq0$ by {prf:ref}`thm-time-maps-of-ergodic-flows`(1). An eigenfunction for $\lambda$ is not
constant almost everywhere, in contradiction to {prf:ref}`thm-weak-mixing-and-eigenfunctions`(1).

(b)$\Rightarrow$(a): Let $f$ be a function with $f\circ\varphi_t=e^{i\lambda t}f$ almost everywhere for every $t$, where
$\lambda\in\mathbb{R}$. For $t=2\pi/\lambda$, or for $t=1$ if $\lambda=0$, we have $f\circ\varphi_t=f$ almost everywhere, and so $f$ is
constant almost everywhere by {prf:ref}`thm-ergodicity-and-invariant-functions`(1). By {prf:ref}`cor-eigenfunctions-of-weakly-mixing-flows`
the flow is weakly mixing.

(a)$\Rightarrow$(c): The flow $(t,(x,y))\mapsto(\varphi_t(x),\varphi_t(y))$ on $X\times X$ is measurable, and it is weakly mixing by
{prf:ref}`cor-products-of-weakly-mixing-actions`. Since (a) implies (b) for this flow, its time maps $\varphi_t\times\varphi_t$ with
$t\neq0$ are ergodic.

It is clear that (c) implies (d). (d)$\Rightarrow$(a): If $\varphi_t\times\varphi_t$ is ergodic for $\mu\otimes\mu$, then the action of
$\mathbb{R}$ on $X\times X$ contains an ergodic element, and so it is ergodic by {prf:ref}`thm-one-ergodic-element`.
:::

One ergodic time map is not enough: the rotation flow $\varphi_t(u)=u+\pi(t)$ of the circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, where
$\pi\colon\mathbb{R}\to\mathbb{T}$ is the projection, has ergodic time maps for all irrational $t$, but it is not weakly mixing.

(sec-wm-examples)=
## Examples

:::{prf:example} Weakly mixing actions and actions that are not
:label: ex-weakly-mixing-actions

1. The one-sided and the two-sided Bernoulli shifts are weakly mixing, and so is the Bernoulli action of every infinite group. Every toral
   endomorphism that is ergodic for the Haar measure is weakly mixing, for example the map $u\mapsto2u$ of
   $\mathbb{T}=\mathbb{R}/\mathbb{Z}$.
1. Let $G$ be a compact group with more than one element, with the Haar measure $\lambda_G$ of total mass $1$, and let $\Gamma$ be a group
   with a homomorphism $\alpha\colon\Gamma\to G$. The action $(\gamma,x)\mapsto\alpha(\gamma)x$ of $\Gamma$ on $G$ is not weakly mixing for
   $\lambda_G$. In particular no rotation of the circle is weakly mixing.
1. Let $\nu$ be a probability measure on a measurable space $A$ that has a value other than $0$ and $1$, and let $(a,b)\in\mathbb{Z}^2$ act
   on $A^{\mathbb{Z}}$ as $\sigma^{-a}$, where $\sigma$ is the two-sided shift. This action of $\mathbb{Z}^2$ is weakly mixing for
   $\nu^{\mathbb{Z}}$, but it is not mixing.
1. Let $G$ be a finite group with more than one element, for which every homomorphism to the multiplicative group of the complex numbers is
   trivial, for example the alternating group on five letters. The action of $G$ on itself by left translations is ergodic for the uniform
   measure, and all its eigenfunctions are constant, but it is not weakly mixing.
:::

:::{prf:proof}
(1) The maps are mixing by {prf:ref}`thm-bernoulli-shifts-are-mixing` and {prf:ref}`thm-ergodic-toral-endomorphisms-are-mixing`, and the
Bernoulli action of a group is mixing by {prf:ref}`thm-bernoulli-actions-are-mixing`, that is, along the cofinite filter, which is proper if
the group is infinite. So all of them are weakly mixing by {prf:ref}`cor-diagonal-action-of-a-mixing-action`. The map $u\mapsto2u$ is
ergodic by {prf:ref}`ex-eigenvalues-on-the-circle`(2).

(2) Let $f\colon G\to\mathbb{R}$ be a continuous function that is not constant; there is one by Urysohn's lemma
({prf:ref}`thm-urysohn-lemma`). The function $F(x,y)=f(x^{-1}y)$ on $G\times G$ is continuous. By the Stone–Weierstrass theorem
({prf:ref}`thm-stone-weierstrass`(1)) it is a uniform limit of finite sums of functions $a(x)b(y)$ with continuous $a$ and $b$, and so it is
measurable for the product of the two Borel $\sigma$-algebras. For $\gamma\in\Gamma$ we have $F(\alpha(\gamma)x,\alpha(\gamma)y)=F(x,y)$.
For every $x$ the function $y\mapsto F(x,y)$ is continuous and not constant, and so it is not constant almost everywhere, because nonempty
open sets have positive measure ({prf:ref}`prop-haar-measure-properties`(1)). Hence $F$ is not constant almost everywhere
({prf:ref}`prop-null-sets-in-products`(2)), and the diagonal action is not ergodic ({prf:ref}`thm-invariant-functions-of-ergodic-actions`).

(3) The element $(-1,0)$ acts as $\sigma$, which is weakly mixing by (1). So the diagonal action contains an ergodic element and is ergodic
({prf:ref}`thm-one-ergodic-element`). The action is not mixing by {prf:ref}`ex-generalised-bernoulli-actions`(3).

(4) The action is transitive, and so it is ergodic ({prf:ref}`ex-ergodic-actions`(3)). The eigenvalue $\chi$ of an eigenfunction is a
homomorphism to the multiplicative group of the complex numbers, and so it is $1$. The eigenfunction is then invariant under $G$, and it is
constant. By (2) for the discrete group $G$ the action is not weakly mixing. The alternating group on five letters is simple
({prf:ref}`thm-alternating-group-simple`) and not commutative, and so the kernel of every homomorphism from it to a commutative group is the
whole group.
:::

% history

The notion comes from the study of flows in 1932. Hopf considered a flow $(\varphi_t)$ that preserves a finite measure $m$ on a space
$\Omega$, and proved that all maps $\varphi_t$ with $t\neq0$ are ergodic if and only if, for all square integrable functions $f$ and $g$,
the absolute value of $\int f(\varphi_t(x))\,g(x)\,dm(x)-\int f\,dm\int g\,dm/m(\Omega)$ has a mean over the times from $0$ to $T$ that
tends to $0$ as $|T|\to\infty$ (Theorem 1, p. 206 of {cite}`Hopf1932Transitivity`). This is the equivalence of (a) and (b) in
{prf:ref}`thm-time-maps-of-weakly-mixing-flows`, if weak mixing is defined by the means. Hopf had little doubt that such a flow is even
mixing, but he could not prove it (p. 206 of {cite}`Hopf1932Transitivity`); an example of Maruyama, mentioned below, shows that it need not
be. In the same year Koopman and von Neumann proved for flows on a space of finite measure without nonconstant eigenfunctions that
$m(\varphi_t(M)\cap N)$ tends to $m(M)\,m(N)/m(\Omega)$ if $t$ tends to infinity outside a set of times of density zero, which is the same
for all pairs of sets $M$ and $N$ (Theorem I, p. 256 of {cite}`KoopmanVonNeumann1932`). Their proof uses the means of the squares of the
correlations, as in {prf:ref}`prop-time-means-of-correlations`(b), and passes from these to sets of density zero (pp. 257–259 of
{cite}`KoopmanVonNeumann1932`). According to the survey of Bergelson and Gorodnik this paper introduced the weakly mixing systems, under the
name of systems with continuous spectrum (p. 3 of {cite}`BergelsonGorodnik2004`). Von Neumann expected that the flows without nonconstant
eigenfunctions are the general case (p. 631 of {cite}`vonNeumann1932Operatorenmethode`).

The same survey reports that by the time of Hopf's book of 1937 {cite:p}`Hopf1937`, which we have not seen, the following conditions were
known to be equivalent: the convergence of the means, the convergence outside a set of density zero, the ergodicity of the square, the
ergodicity of the products with all ergodic systems, and the absence of nonconstant eigenfunctions. For convenience it formulates them for
bijective maps (p. 3, with Theorem 1.1 of {cite}`BergelsonGorodnik2004`). The existence of weakly mixing maps that are not mixing follows
from two theorems on the size of these classes. In the group of the bijective measure-preserving maps of a nonatomic standard probability
space, with the strong operator topology for the Koopman operators, the weakly mixing maps form a residual set, as Halmos proved in 1944
{cite:p}`Halmos1944`, and the mixing maps form a set of the first category, as Rokhlin proved in 1948 {cite:p}`Rokhlin1948`; the book of
Eisner, Farkas, Haase, and Nagel reports both results (Remark 9.14, p. 173 of {cite}`EisnerFarkasHaaseNagel2015`). A paper of Maruyama of
1949 on stationary processes in continuous time has an example. It calls a process weakly mixing if the means of the squares of the centred
correlations tend to $0$ (p. 56 of {cite}`Maruyama1949`), and proves that a normal process, that is, a Gaussian one, is weakly mixing if and
only if its spectral distribution functions are continuous (Theorem 9(i), p. 58 of {cite}`Maruyama1949`). A normal process whose spectral
distribution function is the Cantor function of the interval from $-\pi$ to $\pi$ is weakly mixing, but not mixing (Theorem 11, p. 59 of
{cite}`Maruyama1949`). The paper says that most of the results of its first six sections, to which these belong, are from a paper in
Japanese of 1947 {cite:p}`Maruyama1947`, which we have not seen (p. 45, footnote 1 of {cite}`Maruyama1949`), and that the results, which it
proves for continuous time, are easily modified for integral time (p. 46 of {cite}`Maruyama1949`). A map with this property was also
constructed by Chacon with a stacking method in a paper of 1969 {cite:p}`Chacon1969`, which we have not seen and which the book of the four
authors reports (Remark 9.14, p. 173 of {cite}`EisnerFarkasHaaseNagel2015`).

Halmos's lectures of 1956 define weakly mixing maps by the condition (b) of {prf:ref}`thm-weak-mixing-of-maps`, for bijective maps, and
state the equivalence with the convergence outside a set of density zero (p. 38 of {cite}`Halmos1956`). Their mixing theorem says that a map
is weakly mixing if and only if the number $1$ is a simple eigenvalue and the only one, and also if and only if the Cartesian square of the
map is ergodic (p. 39 of {cite}`Halmos1956`). Walters's book has the lemma for sequences and the characterisations of
{prf:ref}`thm-weak-mixing-of-maps` for all measure-preserving maps of a probability space (Theorems 1.20, 1.21, and 1.24, pp. 43–47 of
{cite}`Walters1982`), and also {prf:ref}`cor-mixing-outside-density-zero`(2) (Theorem 1.22, p. 45 of {cite}`Walters1982`). In the book of
Eisner, Farkas, Haase, and Nagel the condition (c) of {prf:ref}`thm-weak-mixing-of-maps` is the definition (Definition 9.13, p. 173 of
{cite}`EisnerFarkasHaaseNagel2015`). The book calls {prf:ref}`lem-koopman-von-neumann`, in a form for sequences in Banach spaces, the
Koopman–von Neumann lemma (Lemma 9.16, pp. 174–175 of {cite}`EisnerFarkasHaaseNagel2015`). It proves the characterisation by eigenvalues
with an integral operator, as is done here (Theorem 9.25, pp. 180–181 of {cite}`EisnerFarkasHaaseNagel2015`), and it shows that the ergodic
rotations of nontrivial compact groups are not weakly mixing with the function that is used in {prf:ref}`ex-weakly-mixing-actions`(2)
(Corollary 9.24, p. 180 of {cite}`EisnerFarkasHaaseNagel2015`).

Furstenberg listed in 1967 four equivalent properties of a stationary process: there are no nonconstant eigenfunctions; the square is
ergodic; the product with every ergodic process is ergodic; and, for every $\varepsilon>0$, the correlations of two square integrable
functions differ from their expected limit by more than $\varepsilon$ only for a set of times of density zero. He proved that the last
property implies the third one, which was apparently not well known, as he writes (p. 9, with Proposition 1.3 of {cite}`Furstenberg1967`).
In his book of 1981 the ergodicity of the square is the definition (Definition 4.1, p. 79 of {cite}`Furstenberg1981`). The book also shows
that products and powers of weakly mixing maps are weakly mixing (Propositions 4.6 and 4.7, p. 83 of {cite}`Furstenberg1981`).

For groups there may be no means over large sets, and other conditions take their place. A paper of Dye of 1965 treats the continuous
actions of a topological semigroup that is amenable, which means there that it has a left invariant and a right invariant mean. It proves
that three conditions are equivalent: for all measurable sets $E$ and $F$ every such mean of the function $s\mapsto|m(E\cap
s^{-1}(F))-m(E)\,m(F)|$ is $0$; the diagonal action is ergodic; and the constant functions form the only finite-dimensional
subrepresentation (Corollary 1, pp. 129–130 of {cite}`Dye1965`). The survey of Bergelson and Gorodnik has this theorem for amenable locally
compact groups, with means over Følner sequences (Theorem 1.6 and the text before it, p. 5 of {cite}`BergelsonGorodnik2004`). Moore defined
weak mixing in 1966 by the ergodicity of the diagonal action, as is done here, and proved the equivalence of the last two conditions for all
locally compact groups with a countable base (Proposition 1 and the text before it, pp. 157–158 of {cite}`Moore1966`).
Bergelson and Rosenblatt defined weak mixing in 1988 for the continuous unitary representations of a $\sigma$-compact locally compact group
on a separable infinite-dimensional Hilbert space by means of an invariant mean on the weakly almost periodic functions (p. 65, and
Definition 1.1, p. 66 of {cite}`BergelsonRosenblatt1988`). They proved that it holds if and only if finitely many coefficients can be made
small by one element of the group, and also if and only if there is no nontrivial finite-dimensional subrepresentation (Corollary 1.6 and
Theorem 1.9, pp. 69–70 of {cite}`BergelsonRosenblatt1988`), and that every representation of a minimally almost periodic group without fixed
vectors other than $0$ is weakly mixing (Theorem 3.2, p. 76 of {cite}`BergelsonRosenblatt1988`). Their list of equivalent conditions for
actions on a probability space contains the ergodicity of the diagonal action (Theorem 4.1, p. 78 of {cite}`BergelsonRosenblatt1988`). The
book of Kerr and Li has, for actions of discrete groups, the equivalence of nine conditions, among which are the conditions (b) and (d) of
{prf:ref}`thm-characterisations-of-weak-mixing` and the condition of {prf:ref}`thm-weak-mixing-and-finite-dimensional-subspaces` (Theorem
2.25, pp. 33–34 of {cite}`KerrLi2016`), and it remarks that every ergodic action of a minimally almost periodic group is weakly mixing
(Remark 2.29, p. 36 of {cite}`KerrLi2016`). For countable groups the survey of Bergelson and Gorodnik also characterises weak mixing by
limits along certain ultrafilters, the minimal idempotents (Theorem 1.14, p. 8 of {cite}`BergelsonGorodnik2004`); compare the condition (c)
of {prf:ref}`thm-characterisations-of-weak-mixing`.

% formalisation-note

The formalisation links on this page point to Tau Ceti; Mathlib has no definition of weak mixing. In Tau Ceti there are two definitions. For
an arbitrary action, `WeakMixingSMul` is the ergodicity of the diagonal action, as in {prf:ref}`def-weakly-mixing-action`; this definition,
its consequence for ergodicity, the factors, and the weak mixing of the actions that are mixing along a proper filter are in
`TauCeti/Dynamics/Ergodic/Action/Mixing.lean`, and the factors of single maps are in `TauCeti/Dynamics/Ergodic/Factor/WeakMixing.lean`. For
actions of $\mathbb{R}$, `MeasureTheory.Measure.IsWeaklyMixing` is the convergence of the time means of the absolute values, which is the
condition (a) of {prf:ref}`prop-time-means-of-correlations`. It is in `Basic.lean` of the directory
`TauCeti/Dynamics/Ergodic/Action/WeakMixing`, together with `Square.lean` for the means of the squares, `Koopman.lean` for functions and
eigenfunctions, `Rescale.lean` for the change of speed, and `Product.lean` for the product with an ergodic flow; the factors for this
definition are in `TauCeti/Dynamics/Ergodic/Action/Factor/Descent.lean`. {prf:ref}`thm-weak-mixing-of-flows` says that the two definitions
agree for measurable flows on probability spaces. In Tau Ceti one half of this follows from `Product.lean`, and the other half is not
stated. That Bernoulli shifts are weakly mixing is in `TauCeti/Probability/Ergodic/Bernoulli/Mixing/Basic.lean` (all by the Tau Ceti
contributors). The existence of a filter along which a weakly mixing action is mixing, the characterisation by finite-dimensional subspaces,
the theorems on single maps other than the one on factors, and the theorem on time maps are not among these results.
