(sec-prokhorov-theorem)=
# Tight sets of measures and Prokhorov's theorem

A set of probability measures on a topological space is tight if for every $\varepsilon>0$ there is one compact set that has measure at
least $1-\varepsilon$ for all of them. Tightness prevents that mass escapes to infinity: the point masses $\delta_1,\delta_2,\dots$ on the
real line do not form a tight set, and no subsequence of them converges weakly. By Prokhorov's theorem tightness is the condition for
compactness in the weak topology.

This page contains, as its main results, Prokhorov's theorem, which says that a tight set of probability measures has a compact closure,
and that the converse holds on a Polish space ({prf:ref}`thm-prokhorov`); the theorem that the weak topology on the probability
measures on a separable metric space is the topology of the Lévy–Prokhorov metric ({prf:ref}`thm-levy-prokhorov`); and the theorem
that the probability measures on a Polish space form a Polish space ({prf:ref}`thm-polish-space-of-measures`).

It also contains the basic rules for tight sets ({prf:ref}`def-tight-set-of-measures` and
{prf:ref}`prop-rules-for-tight-sets` and {prf:ref}`prop-tight-sets-in-proper-spaces`); the case of a compact space
({prf:ref}`thm-measures-on-compact-spaces`) and a more general theorem on compact sets of finite measures
({prf:ref}`thm-compact-sets-of-measures`); two criteria for the weak convergence of a tight net ({prf:ref}`prop-tight-nets` and
{prf:ref}`thm-tight-separating-subalgebra`); the definition and the properties of the Lévy–Prokhorov metric
({prf:ref}`def-levy-prokhorov` and {prf:ref}`prop-levy-prokhorov`); and the form of Prokhorov's theorem for sequences
({prf:ref}`cor-prokhorov-sequences`).

**Conventions.** On this page all topological spaces are Hausdorff spaces, and all measures on a topological space $X$ are Borel
measures. The space $\mathcal{M}(X)$ of the finite measures and the space $\mathcal{P}(X)$ of the probability measures carry the weak
topology ({prf:ref}`def-weak-topology-on-measures`). Limits along nets, $\limsup_i$, and $\liminf_i$ are as on
[](#sec-weak-convergence-of-measures). In a metric space with the metric $d$ the open and the closed ball are $B(x,r)$ and $B[x,r]$,
and $B(A,\varepsilon)$ is the set of the points $x$ with $d(x,A)<\varepsilon$ ({prf:ref}`def-thickening`). The scalar field
$\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$.

(sec-pt-tight-sets)=
## Tight sets

:::{prf:definition} Tight sets of measures
:label: def-tight-set-of-measures

A set $\mathcal{S}$ of measures on $X$ is *tight* if for every $\varepsilon>0$ there is a compact set $K\subseteq X$ with
$\mu(X\setminus K)\leq\varepsilon$ for every $\mu\in\mathcal{S}$.
:::

:::{prf:proposition} Rules for tight sets
:label: prop-rules-for-tight-sets

Let $X$ and $Y$ be Hausdorff spaces.

1. Subsets and finite unions of tight sets of measures on $X$ are tight. If $X$ is compact, then every set of measures on $X$ is tight.
1. If $\mu$ is a finite and inner regular measure on $X$, then the set $\{\mu\}$ is tight. In particular every finite set of finite
   measures on a Polish space is tight.
1. If $\mathcal{S}$ is a tight set of measures on $X$ and $h\colon X\to Y$ is continuous, then $\{h_{*}\mu:\mu\in\mathcal{S}\}$ is a
   tight set of measures on $Y$.
1. A set $\mathcal{S}$ of measures on $X\times Y$ is tight if and only if the images of the members of $\mathcal{S}$ under the
   projections to $X$ and to $Y$ form tight sets.
:::

:::{prf:proof}
(1) The union of finitely many compact sets is compact. If $X$ is compact, we take $K=X$.

(2) If $\mu$ is inner regular and $\varepsilon>0$, there is a compact set $K$ with $\mu(K)\geq\mu(X)-\varepsilon$. Finite measures on a
Polish space are inner regular ({prf:ref}`thm-tightness-polish`), and (1) applies.

(3) If $K\subseteq X$ is compact, then $h(K)$ is compact, and $h_{*}\mu(Y\setminus h(K))\leq\mu(X\setminus K)$.

(4) The projections are continuous, so one direction follows from (3). Conversely, let $K\subseteq X$ and $L\subseteq Y$ be compact sets
such that $\mu((X\setminus K)\times Y)\leq\frac\varepsilon2$ and $\mu(X\times(Y\setminus L))\leq\frac\varepsilon2$ for every
$\mu\in\mathcal{S}$. The set $K\times L$ is compact, and its complement is the union of $(X\setminus K)\times Y$ and
$X\times(Y\setminus L)$.
:::

:::{prf:proposition} Tight sets on Euclidean spaces
:label: prop-tight-sets-in-proper-spaces

Let $\mathcal{S}$ be a set of measures on a metric space $X$, and let $(\mu_n)$ be a sequence of finite measures on $X$.

1. Let $X$ be proper, that is, let all closed balls be compact, and let $x_0\in X$. Then $\mathcal{S}$ is tight if and only if
   $\sup_{\mu\in\mathcal{S}}\mu(X\setminus B[x_0,r])\to0$ for $r\to\infty$. The set $\{\mu_1,\mu_2,\dots\}$ is tight if and only if
   $\limsup_n\mu_n(X\setminus B[x_0,r])\to0$ for $r\to\infty$.
1. Let $X$ be a finite-dimensional inner product space over $\mathbb{K}$. Then $\mathcal{S}$ is tight if and only if
   $\sup_{\mu\in\mathcal{S}}\mu(\{x:|\langle x,y\rangle|>r\})\to0$ for $r\to\infty$ and every $y\in X$. The set $\{\mu_1,\mu_2,\dots\}$ is
   tight if and only if $\limsup_n\mu_n(\{x:|\langle x,y\rangle|>r\})\to0$ for $r\to\infty$ and every $y\in X$. In both statements it is
   enough to consider the members $y$ of one orthonormal basis.
:::

:::{prf:proof}
(1) A compact set is contained in a ball $B[x_0,r]$, and these balls are compact. This proves the first claim, and it shows that the
condition on the sequence is necessary. Conversely, suppose that it holds, and let $\varepsilon>0$. There are $r_0$ and $n_0$ with
$\mu_n(X\setminus B[x_0,r_0])\leq\varepsilon$ for all $n\geq n_0$. The measures $\mu_1,\dots,\mu_{n_0}$ are finite, and the intersection
of the sets $X\setminus B[x_0,k]$ with $k\in\mathbb{N}$ is empty. So there is $r\geq r_0$ with $\mu_n(X\setminus B[x_0,r])\leq\varepsilon$
for all $n$.

(2) The space $X$ is proper, and we take $x_0=0$. By the Cauchy–Schwarz inequality $|\langle x,y\rangle|>r$ implies $\|x\|\,\|y\|>r$. So
the conditions are necessary. Let $e_1,\dots,e_m$ be an orthonormal basis of $X$. If $\|x\|>r$, then $|\langle x,e_j\rangle|>r/\sqrt m$
for some $j$, and hence

$$
\mu(\{x:\|x\|>r\})\leq\sum_{j=1}^m\mu\big(\big\{x:|\langle x,e_j\rangle|>\tfrac r{\sqrt m}\big\}\big)
$$

for every measure $\mu$ on $X$. So the conditions for $y=e_1,\dots,e_m$ imply those in (1).
:::

:::{prf:example} Tight sets of point masses
:label: ex-tight-point-masses

Let $A\subseteq X$. The set $\{\delta_x:x\in A\}$ is tight if and only if $A$ is contained in a compact subset of $X$. So the set
$\{\delta_n:n\in\mathbb{N}\}$ of measures on $\mathbb{R}$ is not tight.
:::

:::{prf:proof}
If $K\subseteq X$ is a compact set with $\delta_x(X\setminus K)\leq\frac12$ for every $x\in A$, then $A\subseteq K$. The converse is
clear.
:::

(sec-pt-compactness)=
## Compact sets of measures

:::{prf:theorem} Measures on a compact space
:label: thm-measures-on-compact-spaces

Let $X$ be a compact Hausdorff space, and let $C\geq0$. The sets $\{\mu\in\mathcal{M}(X):\mu(X)\leq C\}$ and
$\{\mu\in\mathcal{M}(X):\mu(X)=C\}$ are compact. In particular $\mathcal{P}(X)$ is a compact space.
:::

:::{prf:proof}
The space $C_b(X,\mathbb{R})$ is the space $C(X,\mathbb{R})$ of all continuous functions. The topology of $\mathcal{M}(X)$ is induced by
the weak* topology of the dual $C(X,\mathbb{R})^{*}$ under the map $\Phi$ with $\Phi(\mu)(f)=\int f\,d\mu$
({prf:ref}`prop-weak-topology-on-measures`(5)). Let $\mathcal{M}_C$ be the first set in the theorem. Its image
$\Phi(\mathcal{M}_C)$ consists of the positive linear functionals $I$ on $C(X,\mathbb{R})$ with $I(1)\leq C$: every positive linear
functional has the form $\Phi(\mu)$ for a finite measure $\mu$ by the Riesz–Markov–Kakutani theorem
({prf:ref}`thm-riesz-markov-kakutani`), and $\mu(X)=I(1)$. For such a functional $|I(f)|\leq I(|f|)\leq C\sup_X|f|$. So
$\Phi(\mathcal{M}_C)$ is contained in the ball of radius $C$, which is weak* compact by the Banach–Alaoglu theorem
({prf:ref}`thm-banach-alaoglu`), and it is weak* closed, because it is defined by the inequalities $I(f)\geq0$ for $f\geq0$ and
$I(1)\leq C$. Hence $\Phi(\mathcal{M}_C)$ is compact, and so is $\mathcal{M}_C$, because $\Phi$ is inducing
({prf:ref}`prop-compact-sets`(4)). The second set is closed in $\mathcal{M}_C$, because $\mu\mapsto\mu(X)$ is continuous.
:::

If $X$ is not metrizable, then $\mathcal{M}(X)$ need not be a Hausdorff space, because different measures may have the same integrals. The
theorem says in this case that every net in the set has a subnet that converges, but the limit need not be unique.

The next theorem extends this result to spaces that are not compact. The values $\mu(X\setminus K_n)$ are bounded by numbers that converge
to $0$, and this replaces the compactness of $X$.

:::{prf:theorem} Compact sets of finite measures
:label: thm-compact-sets-of-measures

Let $X$ be a Hausdorff space, let $K_1,K_2,\dots$ be compact subsets of $X$, let $u_1,u_2,\dots$ be nonnegative real numbers with
$u_n\to0$, and let $C\geq0$. The sets

$$
\{\mu\in\mathcal{M}(X):\mu(X)\leq C\text{ and }\mu(X\setminus K_n)\leq u_n\text{ for every }n\}
$$

and

$$
\{\mu\in\mathcal{M}(X):\mu(X)=C\text{ and }\mu(X\setminus K_n)\leq u_n\text{ for every }n\}
$$

are compact.
:::

:::{prf:proof}
Let $\mathcal{A}$ be the first set. The second set is closed in $\mathcal{A}$, because $\mu\mapsto\mu(X)$ is continuous. So it is enough
to show that an ultrafilter $\mathcal{U}$ on $\mathcal{M}(X)$ with $\mathcal{A}\in\mathcal{U}$ converges to a point of $\mathcal{A}$
({prf:ref}`thm-compact-criteria`). We write $\lim_\varrho$ for limits along $\mathcal{U}$. Bounded functions of $\varrho\in\mathcal{A}$
with real values have such limits. Let $L_n=K_1\cup\dots\cup K_n$ and $v_n=\min(u_1,\dots,u_n)$. These sets are compact, $v_n\to0$, and
$\varrho(X\setminus L_n)\leq v_n$ for all $\varrho\in\mathcal{A}$.

*Construction of the limit.* The restrictions of the measures $\varrho\in\mathcal{A}$ to $L_n$ belong to the compact set of the
measures on $L_n$ of mass at most $C$ ({prf:ref}`thm-measures-on-compact-spaces`). So they converge along $\mathcal{U}$ to a finite
measure on $L_n$. By {prf:ref}`cor-regular-measure-same-integrals` we may replace it by a regular measure $\lambda_n$ on $L_n$ with
the same integrals. Thus

$$
\lim_\varrho\int_{L_n}f\,d\varrho=\int_{L_n}f\,d\lambda_n\qquad\text{for every }f\in C(L_n,\mathbb{R}).
$$

We regard $\lambda_n$ also as a measure on $X$ with $\lambda_n(X\setminus L_n)=0$. We claim that $\lambda_n(A)\leq\lambda_{n+1}(A)$ for
every Borel set $A$. Let $K\subseteq L_n$ be compact, and let $\varepsilon>0$. There is a set $U\supseteq K$ that is open in $L_{n+1}$
with $\lambda_{n+1}(U)\leq\lambda_{n+1}(K)+\varepsilon$. The compact space $L_{n+1}$ is normal, so there is a continuous function
$f\colon L_{n+1}\to[0,1]$ that is $1$ on $K$ and $0$ outside $U$. Hence

$$
\begin{gathered}
\lambda_n(K)\leq\int_{L_n}f\,d\lambda_n=\lim_\varrho\int_{L_n}f\,d\varrho\leq\lim_\varrho\int_{L_{n+1}}f\,d\varrho\\
=\int_{L_{n+1}}f\,d\lambda_{n+1}\leq\lambda_{n+1}(K)+\varepsilon.
\end{gathered}
$$

So the claim holds for compact sets, and it holds for all Borel sets, because finite regular measures are inner regular
({prf:ref}`prop-regular-measures`(3)). Therefore $\mu(A)=\lim_n\lambda_n(A)$ defines a measure on $X$
({prf:ref}`prop-sums-of-measures`(3)), and $\mu(X)=\lim_n\lambda_n(L_n)\leq C$.

*Convergence.* For $m\geq n$ we have $\lambda_m(X)-\lambda_n(X)=\lim_\varrho\varrho(L_m\setminus L_n)\leq v_n$, and so
$\mu(X)-\lambda_n(X)\leq v_n$. Let $f\in C_b(X,\mathbb{R})$ and $c=\sup_X|f|$. Because $\lambda_n\leq\mu$,

$$
\Big|\int f\,d\varrho-\int f\,d\mu\Big|\leq\Big|\int_{L_n}f\,d\varrho-\int_{L_n}f\,d\lambda_n\Big|+2cv_n
$$

for every $\varrho\in\mathcal{A}$ and every $n$. The first term on the right-hand side has the limit $0$ along $\mathcal{U}$, and
$v_n\to0$. So $\lim_\varrho\int f\,d\varrho=\int f\,d\mu$, and $\mathcal{U}$ converges to $\mu$.

*The limit belongs to $\mathcal{A}$.* Let $m\geq n$, and let $K\subseteq L_m\setminus K_n$ be compact. There is a continuous function
$f\colon L_m\to[0,1]$ that is $1$ on $K$ and $0$ on $K_n$. So

$$
\lambda_m(K)\leq\int_{L_m}f\,d\lambda_m=\lim_\varrho\int_{L_m}f\,d\varrho\leq u_n,
$$

because $\varrho(X\setminus K_n)\leq u_n$ for $\varrho\in\mathcal{A}$. The measure $\lambda_m$ is inner regular, and therefore
$\lambda_m(X\setminus K_n)\leq u_n$. For $m\to\infty$ we obtain $\mu(X\setminus K_n)\leq u_n$.
:::

:::{prf:theorem} Prokhorov's theorem
:label: thm-prokhorov

Let $X$ be a Hausdorff space, and let $\mathcal{S}\subseteq\mathcal{P}(X)$.

1. If $\mathcal{S}$ is tight, then the closure of $\mathcal{S}$ in $\mathcal{P}(X)$ is compact.
1. Let $X$ be a Polish space. If the closure of $\mathcal{S}$ in $\mathcal{P}(X)$ is compact, then $\mathcal{S}$ is tight.
:::

:::{prf:proof}
(1) For $n\geq1$ let $K_n$ be a compact set with $\mu(X\setminus K_n)\leq\frac1n$ for every $\mu\in\mathcal{S}$. By
{prf:ref}`thm-compact-sets-of-measures` the set $\mathcal{A}$ of the $\mu\in\mathcal{P}(X)$ with $\mu(X\setminus K_n)\leq\frac1n$ for
every $n$ is compact, and $\mathcal{S}\subseteq\mathcal{A}$. Let $\Phi$ be the inducing map from $\mathcal{P}(X)$ to the dual of
$C_b(X,\mathbb{R})$ with the weak* topology ({prf:ref}`prop-weak-topology-on-measures`(5)). The dual is a Hausdorff space, so the
compact set $\Phi(\mathcal{A})$ is closed. Hence $\Phi^{-1}(\Phi(\mathcal{A}))$ is closed, and it contains the closure of $\mathcal{S}$.
It is compact, because its image $\Phi(\mathcal{A})$ is compact and $\Phi$ is inducing ({prf:ref}`prop-compact-sets`(4)). So the
closure of $\mathcal{S}$ is compact.

(2) Let $d$ be a complete metric that defines the topology of $X$, and let $\varepsilon>0$.

We claim: if $U_1\subseteq U_2\subseteq\cdots$ are open sets with union $X$ and $\eta>0$, then there is $k$ with $\mu(U_k)>1-\eta$ for
every $\mu\in\mathcal{S}$. The sets $\mathcal{W}_k=\{\mu\in\mathcal{P}(X):\mu(U_k)>1-\eta\}$ are open, because a weakly convergent net
satisfies the condition (c) of {prf:ref}`thm-portmanteau`. They increase with $k$, and their union is $\mathcal{P}(X)$, because
$\mu(U_k)\to\mu(X)=1$ for every $\mu$. So the closure of $\mathcal{S}$ is contained in one of them.

Let $x_1,x_2,\dots$ be a dense sequence in $X$; we may assume that $X\neq\emptyset$. For $m\geq1$ the open sets
$\bigcup_{i\leq k}B(x_i,\frac1m)$ increase with $k$, and their union is $X$. By the claim there is $k_m$ such that the set
$V_m=\bigcup_{i\leq k_m}B[x_i,\frac1m]$ has measure at least $1-2^{-m}\varepsilon$ for every $\mu\in\mathcal{S}$. The set $K=\bigcap_mV_m$
is closed and totally bounded, so it is compact, because $X$ is complete ({prf:ref}`thm-compact-metric-spaces`). Finally
$\mu(X\setminus K)\leq\sum_m2^{-m}\varepsilon=\varepsilon$ for every $\mu\in\mathcal{S}$.
:::

(sec-pt-convergence)=
## Weak convergence of tight nets

For a tight net it is enough to test the convergence on compact sets, or on the members of an algebra of functions.

:::{prf:proposition} Tight nets and compact sets
:label: prop-tight-nets

Let $X$ be a Hausdorff space, let $\mu\in\mathcal{P}(X)$, and let $(\mu_i)$ be a net in $\mathcal{P}(X)$ such that the set of all the
$\mu_i$ is tight. If $\limsup_i\mu_i(K)\leq\mu(K)$ for every compact set $K\subseteq X$, then $\mu_i\to\mu$.
:::

:::{prf:proof}
Let $F\subseteq X$ be closed and $\varepsilon>0$. There is a compact set $K$ with $\mu_i(X\setminus K)\leq\varepsilon$ for all $i$. The
set $F\cap K$ is compact, so

$$
\limsup_i\mu_i(F)\leq\limsup_i\mu_i(F\cap K)+\varepsilon\leq\mu(F\cap K)+\varepsilon\leq\mu(F)+\varepsilon.
$$

Hence the condition (b) of {prf:ref}`thm-portmanteau` holds, and it implies that $\mu_i\to\mu$ in every topological space.
:::

:::{prf:theorem} Tight nets and separating subalgebras
:label: thm-tight-separating-subalgebra

Let $X$ be a Polish space, and let $\mathcal{A}\subseteq C_b(X,\mathbb{K})$ be a subalgebra that contains the constant functions and
separates the points of $X$. If $\mathbb{K}=\mathbb{C}$, suppose also that $\overline{g}\in\mathcal{A}$ for every $g\in\mathcal{A}$. Let
$\mu\in\mathcal{P}(X)$, and let $(\mu_i)$ be a net in $\mathcal{P}(X)$ such that the set of all the $\mu_i$ is tight. If

$$
\int g\,d\mu_i\to\int g\,d\mu\qquad\text{for every }g\in\mathcal{A},
$$

then $\mu_i\to\mu$.
:::

:::{prf:proof}
Suppose that $(\mu_i)$ does not converge to $\mu$. Then there are an open neighbourhood $\mathcal{V}$ of $\mu$ and an ultrafilter
$\mathcal{U}$ on the index set that contains the set $\{i:\mu_i\notin\mathcal{V}\}$ and all the sets $\{i:i\geq j\}$. By
{prf:ref}`thm-prokhorov` the measures $\mu_i$ belong to a compact subset of $\mathcal{P}(X)$, and so they have a limit
$\nu\in\mathcal{P}(X)$ along $\mathcal{U}$. The complement of $\mathcal{V}$ is closed, so $\nu\notin\mathcal{V}$. For $g\in\mathcal{A}$
the integrals $\int g\,d\mu_i$ converge along $\mathcal{U}$ to $\int g\,d\nu$ and to $\int g\,d\mu$. Hence $\nu=\mu$ by
{prf:ref}`thm-separating-subalgebras`. This contradicts $\mu\in\mathcal{V}$.
:::

(sec-pt-levy-prokhorov)=
## The Lévy–Prokhorov metric

:::{prf:definition} Lévy–Prokhorov distance
:label: def-levy-prokhorov

Let $X$ be a metric space. The *Lévy–Prokhorov distance* $d_{\mathrm{LP}}(\mu,\nu)$ of two finite measures $\mu$ and $\nu$ on $X$ is
the infimum of the numbers $\varepsilon>0$ such that

$$
\mu(A)\leq\nu(B(A,\varepsilon))+\varepsilon\qquad\text{and}\qquad\nu(A)\leq\mu(B(A,\varepsilon))+\varepsilon
$$

for every Borel set $A\subseteq X$.
:::

If the two inequalities hold for $\varepsilon$, then they hold for every larger number. They hold for all $\varepsilon$ that are at least
$\max(\mu(X),\nu(X))$, so the distance is finite.

:::{prf:proposition} Properties of the Lévy–Prokhorov distance
:label: prop-levy-prokhorov

Let $X$ be a metric space.

1. The Lévy–Prokhorov distance is a metric on $\mathcal{M}(X)$.
1. Let $\mu,\nu\in\mathcal{P}(X)$ and $\delta\geq0$. If $\mu(A)\leq\nu(B(A,\varepsilon))+\varepsilon$ for every Borel set
   $A\subseteq X$ and every $\varepsilon>\delta$, then $d_{\mathrm{LP}}(\mu,\nu)\leq\delta$.
:::

:::{prf:proof}
(1) It is clear that $d_{\mathrm{LP}}(\mu,\nu)=d_{\mathrm{LP}}(\nu,\mu)$ and $d_{\mathrm{LP}}(\mu,\mu)=0$. The triangle inequality holds
because $B(B(A,\varepsilon),\eta)\subseteq B(A,\varepsilon+\eta)$ ({prf:ref}`prop-thickenings`(7)): if the inequalities hold for
$\mu$, $\nu$, and $\varepsilon$, and for $\nu$, $\kappa$, and $\eta$, then

$$
\mu(A)\leq\nu(B(A,\varepsilon))+\varepsilon\leq\kappa(B(B(A,\varepsilon),\eta))+\eta+\varepsilon\leq
\kappa(B(A,\varepsilon+\eta))+\varepsilon+\eta,
$$

and in the same way for $\kappa$ and $\mu$. Let $d_{\mathrm{LP}}(\mu,\nu)=0$, and let $F\subseteq X$ be closed. Then
$\mu(F)\leq\nu(B(F,\varepsilon))+\varepsilon$ for every $\varepsilon>0$. The intersection of the sets $B(F,\frac1n)$ is $F$, so
$\mu(F)\leq\nu(F)$. By symmetry $\mu$ and $\nu$ agree on the closed sets, and hence they are equal
({prf:ref}`thm-uniqueness-of-measures`).

(2) Let $\varepsilon>\delta$, let $A$ be a Borel set, and let $D=X\setminus B(A,\varepsilon)$. No point of $A$ has a distance less than
$\varepsilon$ from a point of $D$, so $B(D,\varepsilon)\subseteq X\setminus A$. The hypothesis for the set $D$ gives

$$
1-\mu(B(A,\varepsilon))=\mu(D)\leq\nu(B(D,\varepsilon))+\varepsilon\leq1-\nu(A)+\varepsilon,
$$

that is, $\nu(A)\leq\mu(B(A,\varepsilon))+\varepsilon$. So $d_{\mathrm{LP}}(\mu,\nu)\leq\varepsilon$ for every $\varepsilon>\delta$.
:::

:::{prf:theorem} Metrization of the weak topology
:label: thm-levy-prokhorov

Let $X$ be a metric space, let $\mu\in\mathcal{P}(X)$, and let $(\mu_i)$ be a net in $\mathcal{P}(X)$.

1. If $d_{\mathrm{LP}}(\mu_i,\mu)\to0$, then $\mu_i\to\mu$ weakly.
1. If $X$ is separable, then $\mu_i\to\mu$ weakly if and only if $d_{\mathrm{LP}}(\mu_i,\mu)\to0$. So the weak topology on
   $\mathcal{P}(X)$ is the topology of the metric $d_{\mathrm{LP}}$.

In particular $\mathcal{P}(X)$ is metrizable for every separable metrizable space $X$.
:::

:::{prf:proof}
(1) Let $F\subseteq X$ be closed and $\varepsilon>0$. For all large $i$ we have $d_{\mathrm{LP}}(\mu_i,\mu)<\varepsilon$, and hence
$\mu_i(F)\leq\mu(B(F,\varepsilon))+\varepsilon$. So $\limsup_i\mu_i(F)\leq\mu(B(F,\varepsilon))+\varepsilon$, and for $\varepsilon\to0$
the right-hand side converges to $\mu(F)$. The claim follows from {prf:ref}`thm-portmanteau`.

(2) Let $\mu_i\to\mu$, and let $\varepsilon>0$. The space $X$ is covered by countably many balls of radius $\frac\varepsilon3$, and so it
is the union of a sequence of disjoint Borel sets $A_1,A_2,\dots$ of diameter less than $\varepsilon$. We choose $N$ with
$\mu(\bigcup_{n>N}A_n)<\varepsilon$. For $J\subseteq\{1,\dots,N\}$ let $A_J=\bigcup_{n\in J}A_n$. The set $B(A_J,\varepsilon)$ is open.
There are finitely many sets $J$, so by {prf:ref}`thm-portmanteau` we have

$$
\mu_i(B(A_J,\varepsilon))\geq\mu(B(A_J,\varepsilon))-\varepsilon\qquad\text{for all }J\subseteq\{1,\dots,N\}
$$

for all large $i$. Let $i$ be such an index. Let $A$ be a Borel set, and let $J$ be the set of the $n\leq N$ with
$A\cap A_n\neq\emptyset$. Then $A\subseteq A_J\cup\bigcup_{n>N}A_n$, and $A_J\subseteq B(A,\varepsilon)$, because the sets $A_n$ have
diameter less than $\varepsilon$. Therefore

$$
\mu(A)\leq\mu(A_J)+\varepsilon\leq\mu(B(A_J,\varepsilon))+\varepsilon\leq\mu_i(B(A_J,\varepsilon))+2\varepsilon\leq
\mu_i(B(A,2\varepsilon))+2\varepsilon.
$$

By {prf:ref}`prop-levy-prokhorov`(2) we get $d_{\mathrm{LP}}(\mu,\mu_i)\leq2\varepsilon$ for all large $i$. The other direction is
(1).
:::

:::{prf:corollary} Prokhorov's theorem for sequences
:label: cor-prokhorov-sequences

Let $X$ be a separable metrizable space, and let $\mathcal{S}\subseteq\mathcal{P}(X)$. If $\mathcal{S}$ is tight, then every sequence in
$\mathcal{S}$ has a subsequence that converges weakly to a measure in $\mathcal{P}(X)$. If $X$ is a Polish space, the converse holds.
:::

:::{prf:proof}
The space $\mathcal{P}(X)$ is metrizable by {prf:ref}`thm-levy-prokhorov`. In a metrizable space the closure of a set is compact if and
only if every sequence in the set has a convergent subsequence: if this holds and $(\nu_n)$ is a sequence in the closure, then there are
$\nu_n'$ in the set such that the distance of $\nu_n$ and $\nu_n'$ is less than $\frac1n$, and a subsequence of $(\nu_n')$ converges, and
so does the corresponding subsequence of $(\nu_n)$; now {prf:ref}`thm-compact-metric-spaces` applies. So the claims follow from
{prf:ref}`thm-prokhorov`.
:::

:::{prf:theorem} Polish spaces of probability measures
:label: thm-polish-space-of-measures

1. If $X$ is a separable metrizable space, then so is $\mathcal{P}(X)$.
1. If $X$ is a compact metrizable space, then so is $\mathcal{P}(X)$.
1. If $X$ is a Polish space, then so is $\mathcal{P}(X)$.
:::

:::{prf:proof}
(2) This follows from {prf:ref}`thm-measures-on-compact-spaces` and {prf:ref}`thm-levy-prokhorov`, because compact metrizable spaces are
separable.

(1) There is an embedding $h$ of $X$ in the Hilbert cube $Q=[0,1]^{\mathbb{N}}$ ({prf:ref}`thm-hilbert-cube`), which is a compact
metrizable space. We show that the map $\mathcal{P}(X)\to\mathcal{P}(Q)$, $\mu\mapsto h_{*}\mu$, is an embedding. It is continuous
({prf:ref}`prop-images-weak-topology`). Every closed set $F\subseteq X$ has the form $h^{-1}(F')$ with a closed set
$F'\subseteq Q$. So $h_{*}\mu$ determines the measures of the closed sets and hence $\mu$. If $h_{*}\mu_i\to h_{*}\mu$, then

$$
\limsup_i\mu_i(F)=\limsup_ih_{*}\mu_i(F')\leq h_{*}\mu(F')=\mu(F),
$$

and $\mu_i\to\mu$ by {prf:ref}`thm-portmanteau`. So $\mathcal{P}(X)$ is homeomorphic to a subspace of $\mathcal{P}(Q)$. By (2) the
space $\mathcal{P}(Q)$ is compact and metrizable, so it is second countable, and every subspace of it is metrizable, second countable, and
separable.

(3) In this case $h(X)$ is a $G_\delta$ set, say $h(X)=\bigcap_nU_n$ with open sets $U_n\subseteq Q$ ({prf:ref}`thm-gdelta-polish`).
The image of $\mathcal{P}(X)$ in $\mathcal{P}(Q)$ is the set of the $\nu$ with $\nu(h(X))=1$: if $\nu$ has this property, then
$\mu(A)=\nu(h(A))$ defines a probability measure on $X$ with $h_{*}\mu=\nu$, because $h(A)$ is a Borel set in $Q$ for every Borel set
$A\subseteq X$. This image is the intersection of the sets $\{\nu:\nu(U_n)>1-\frac1m\}$ with $m,n\geq1$, which are open by
{prf:ref}`thm-portmanteau`. So it is a $G_\delta$ subset of the Polish space $\mathcal{P}(Q)$, and it is a Polish space
({prf:ref}`thm-gdelta-polish`).
:::

% history

Prokhorov defined the distance of {prf:ref}`def-levy-prokhorov` in his paper of 1956, for finite measures on a separable complete
metric space, and he proved that the measures with this distance form a separable complete metric space in which convergence is weak
convergence (Section 1.4 and Theorem 1.11, pp. 187–188 of {cite}`Prokhorov1956`). In the same paper he characterised the compact sets of
measures by two conditions: the total masses are bounded, and up to $\varepsilon$ the measures are concentrated on the
$\delta$-neighbourhood of one finite set, for all $\varepsilon$ and $\delta$. He remarked that the second condition is equivalent to
tightness, and that it is analogous to a condition of Alexandroff, the absence of an escaping load (p. 188 and Theorem 1.12,
p. 191 of {cite}`Prokhorov1956`). For two measures on the line he uses the name ``Lévy distance'' (p. 191 of {cite}`Prokhorov1956`). According to
Kallenberg, Le Cam, Varadarajan, and Dudley extended the theory in several directions (p. 874 of {cite}`Kallenberg2021`).

The converse part of Prokhorov's theorem needs a hypothesis on the space. Fremlin calls a Hausdorff space a Prokhorov space if every
compact set of regular probability measures on it is tight, and he proves that Polish spaces have this property (437V
and 437W of {cite}`Fremlin2003Vol4`). The space of the rational numbers is not a Prokhorov space; Fremlin gives a proof of this theorem and credits
it to Preiss (439S of {cite}`Fremlin2003Vol4`).

The text follows Mathlib. The proof of {prf:ref}`thm-compact-sets-of-measures` constructs the limit from the restrictions of the
measures to compact sets and does not need a metric on $X$. Billingsley proves the theorem for metric spaces by a diagonal argument
(Section 5 of {cite}`Billingsley1999`), and Kallenberg reduces it to the case of Euclidean spaces (pp. 507–509 of {cite}`Kallenberg2021`). The
proof of the converse, and that of {prf:ref}`thm-levy-prokhorov`, are close to those of Billingsley (p. 60 and
pp. 72–73 of {cite}`Billingsley1999`). The proof of {prf:ref}`thm-polish-space-of-measures` by an embedding in a compact metrizable space is
that of Kechris (pp. 109–112 of {cite}`Kechris1995`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Measure`: the files
`Tight.lean` (by Rémy Degenne, Josha Dekker, and Arav Bhattacharyya), `TightNormed.lean` and
`LevyConvergence.lean` (by Rémy Degenne), `Prokhorov.lean` (by Sébastien Gouëzel), and
`LevyProkhorovMetric.lean` and `Portmanteau.lean` (by Kalle Kytölä).
