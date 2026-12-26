(sec-dense-subspaces-lebesgue-spaces)=
# Dense subspaces of Lebesgue spaces

Many facts about the functions in a Lebesgue space $L^p(\mu)$ with $p<\infty$ are proved in two steps. One checks them for functions of a
simple form, such as indicator functions of sets, step functions, or continuous functions with compact support, and then extends them to
all functions by approximation. This works because these functions form dense subspaces of $L^p(\mu)$. A typical application is the
continuity of translations: if $f$ is a function in $L^p(\mathbb{R}^n)$, then its translates by small vectors are close to $f$ in the
norm, although $f$ need not be continuous at any point.

This page contains, as its main results, the density of the simple functions ({prf:ref}`thm-density-simple-functions`); the density of
the continuous functions, and of the continuous functions with compact support ({prf:ref}`thm-density-continuous-functions`); and the
continuity of the composition with continuous maps that preserve the measure ({prf:ref}`thm-continuity-of-composition-lebesgue`).

It also contains an induction principle for the elements of $L^p(\mu)$ ({prf:ref}`cor-induction-lebesgue-spaces`); a criterion for
the separability of $L^p(\mu)$ ({prf:ref}`prop-separability-lebesgue-spaces`); the comparison of uniform convergence with
convergence in $L^p(\mu)$ for series of continuous functions ({prf:ref}`prop-continuous-functions-lebesgue-spaces`); and the
continuity of translations ({prf:ref}`cor-continuity-of-translations`).

**Conventions.** The conventions of [](#sec-lebesgue-spaces) are in force: $(X,\mathcal{A},\mu)$ is a measure space,
$\mathbb{K}$ stands for $\mathbb{R}$ or $\mathbb{C}$, and an exponent is an element of $(0,\infty]$. All functions on this page have
values in $\mathbb{K}$. For $p<1$ the space $L^p(\mu)$ carries the metric $\|f-g\|_p^p$. In all cases a set $D\subseteq L^p(\mu)$ is dense
if and only if for every $f\in L^p(\mu)$ and every $\varepsilon>0$ there is $g\in D$ with $\|f-g\|_p<\varepsilon$. We write $s=\min(1,p)$,
so that $\|f+g\|_p^s\leq\|f\|_p^s+\|g\|_p^s$ by {prf:ref}`thm-minkowski-inequality-integrals`. For measurable sets $A$ and $B$ and
$p<\infty$ we have

$$
\|1_A-1_B\|_p=\mu(A\mathbin{\triangle}B)^{1/p}.
$$ (eq-norm-symmetric-difference)

(sec-dl-simple)=
## Simple functions

:::{prf:theorem} Density of the simple functions
:label: thm-density-simple-functions

1. Let $p<\infty$. For every $f\in L^p(\mu)$ there are simple functions $g_1,g_2,\dots$ that vanish outside sets of finite measure such
   that $|g_n|\leq|f|$ for every $n$, $g_n\to f$ at every point, and $\|g_n-f\|_p\to0$. So the linear combinations of functions $1_A$ with
   $A\in\mathcal{A}$ and $\mu(A)<\infty$ are dense in $L^p(\mu)$.
1. The simple functions are dense in $L^\infty(\mu)$.
1. Let $p<\infty$, and let $\mathcal{D}$ be a set of measurable sets of finite measure such that for every measurable set $A$ of finite
   measure and every $\varepsilon>0$ there is $B\in\mathcal{D}$ with $\mu(A\mathbin{\triangle}B)<\varepsilon$. Then the linear combinations
   of functions $1_B$ with $B\in\mathcal{D}$ are dense in $L^p(\mu)$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-simple-approximation`(3) there are simple functions $g_n$ with $g_n\to f$ and $|g_n|\leq|f|$ at every point. By
Markov's inequality the sets $\{|g_n|\geq c\}$ with $c>0$ have finite measure, and since $g_n$ has only finitely many values, it vanishes
outside a set of finite measure. We have $|g_n-f|^p\leq2^p|f|^p$, and $\|g_n-f\|_p\to0$ by dominated convergence
({prf:ref}`thm-dominated-convergence`).

(2) We may assume that $f$ is bounded. Divide a disc that contains the values of $f$ into finitely many disjoint Borel sets of diameter
less than $\varepsilon$, and let $g$ be the simple function that is constant on the preimage of each of them, with one of the values of
$f$ there. Then $|f-g|<\varepsilon$.

(3) By (1) it is enough to approximate finite sums $\sum_ic_i1_{A_i}$ with $\mu(A_i)<\infty$. If $B_i\in\mathcal{D}$, then by
{eq}`eq-norm-symmetric-difference`

$$
\Big\|\sum_ic_i1_{A_i}-\sum_ic_i1_{B_i}\Big\|_p^s\leq\sum_i|c_i|^s\,\mu(A_i\mathbin{\triangle}B_i)^{s/p}.
$$
:::

By {prf:ref}`thm-approximation-by-generators` one can take for $\mathcal{D}$ the finite disjoint unions of members of finite measure of
a semiring that generates $\mathcal{A}$, if $X$ is a countable union of such members. For example, the linear combinations of indicator
functions of boxes $(a_1,b_1]\times\dots\times(a_n,b_n]$ are dense in $L^p(\mathbb{R}^n)$ for $p<\infty$.

:::{prf:corollary} Induction principle
:label: cor-induction-lebesgue-spaces

Let $p<\infty$, and let $\mathcal{P}\subseteq L^p(\mu)$ be a closed set with the following properties:

- (a) $c1_A\in\mathcal{P}$ for every $c\in\mathbb{K}$ and every measurable set $A$ of finite measure;
- (b) if $f,g\in\mathcal{P}$ and $fg=0$ almost everywhere, then $f+g\in\mathcal{P}$.

Then $\mathcal{P}=L^p(\mu)$.
:::

:::{prf:proof}
A simple function that vanishes outside a set of finite measure has the form $\sum_{i=1}^nc_i1_{A_i}$ with disjoint measurable sets $A_i$
of finite measure. By (a), (b), and induction on $n$ it belongs to $\mathcal{P}$. Now use {prf:ref}`thm-density-simple-functions`(1).
:::

For example, two continuous linear maps from $L^p(\mu)$ to a normed space are equal if they have the same values at the indicator
functions of the sets of finite measure.

:::{prf:proposition} Separability of Lebesgue spaces
:label: prop-separability-lebesgue-spaces

1. Let $p<\infty$. The space $L^p(\mu)$ is separable if and only if the measure $\mu$ is separable. In particular it is separable if
   $\mu$ is $\sigma$-finite and $\mathcal{A}$ is countably generated.
1. If there is an infinite sequence of disjoint measurable sets of positive measure, then $L^\infty(\mu)$ is not separable.
:::

:::{prf:proof}
(1) Let $\mathcal{D}$ be a countable set of measurable sets of finite measure that is dense for the pseudometric
$\mu(A\mathbin{\triangle}B)$. By {prf:ref}`thm-density-simple-functions`(3) the linear combinations of functions $1_B$ with
$B\in\mathcal{D}$ are dense in $L^p(\mu)$. The coefficients can be taken in a countable dense subset of $\mathbb{K}$, and then there are
only countably many such functions. Conversely, a subset of a separable metric space is separable. By {eq}`eq-norm-symmetric-difference`
this applied to the set of the functions $1_A$ with $\mu(A)<\infty$ shows that $\mu$ is separable. The last claim is
{prf:ref}`prop-separable-measure-criterion`(1).

(2) Let $A_1,A_2,\dots$ be such a sequence. For $I\subseteq\{1,2,\dots\}$ let $f_I$ be the indicator function of $\bigcup_{i\in I}A_i$. If
$I\neq J$, then $\|f_I-f_J\|_\infty=1$. So the uncountably many balls of radius $\frac12$ with centres $f_I$ are disjoint, and a dense set
meets each of them.
:::

(sec-dl-continuous)=
## Continuous functions

:::{prf:theorem} Density of the continuous functions
:label: thm-density-continuous-functions

Let $p<\infty$, let $X$ be a topological space, and let $\mu$ be a measure on a $\sigma$-algebra $\mathcal{A}$ that contains the open
sets.

1. Let $X$ be normal, and suppose that for every $A\in\mathcal{A}$ with $\mu(A)<\infty$ and every $\varepsilon>0$ there are a closed
   set $F$ and an open set $U$ with $F\subseteq A\subseteq U$ and $\mu(U\setminus F)<\varepsilon$. Then the bounded continuous functions
   that belong to $L^p(\mu)$ are dense in $L^p(\mu)$.
1. Let $X$ be a locally compact Hausdorff space, and suppose that for every $A\in\mathcal{A}$ with $\mu(A)<\infty$ and every
   $\varepsilon>0$ there are a compact set $K$ and an open set $U$ with $K\subseteq A\subseteq U$ and $\mu(U\setminus K)<\varepsilon$. Then
   the continuous functions with compact support that belong to $L^p(\mu)$ are dense in $L^p(\mu)$.
1. The assumptions of (1) are satisfied if $X$ is metrizable, $\mathcal{A}$ is the family of the Borel sets, and $\mu$ is finite.
1. The assumptions of (2) are satisfied if $X$ is metrizable, locally compact, and $\sigma$-compact, $\mathcal{A}$ is the family of the
   Borel sets, and $\mu$ is locally finite. This holds in particular for Lebesgue measure on an open subset of $\mathbb{R}^n$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-density-simple-functions`(1) it is enough to approximate $1_A$ for $A\in\mathcal{A}$ with $\mu(A)<\infty$. Let
$F\subseteq A\subseteq U$ be as in the assumption. By Urysohn's lemma ({prf:ref}`thm-urysohn-lemma`) there is a continuous function
$g\colon X\to[0,1]$ that is $1$ on $F$ and $0$ outside $U$. Then $|1_A-g|\leq1_{U\setminus F}$, so $\|1_A-g\|_p\leq\varepsilon^{1/p}$, and
$g\in L^p(\mu)$.

(2) The proof is the same, with a compact set $K$ in place of $F$ and {prf:ref}`thm-urysohn-locally-compact`, which gives a function
$g$ with compact support.

(3) Metrizable spaces are normal by {prf:ref}`prop-metrizable-spaces`(3). Let $\mathcal{B}$ be the family of the Borel sets $A$
such that for every $\varepsilon>0$ there are a closed set $F$ and an open set $U$ with $F\subseteq A\subseteq U$ and
$\mu(U\setminus F)<\varepsilon$. It contains the closed sets $A$, since $A$ is the intersection of the decreasing sequence of the open
sets of points with distance less than $\frac1n$ from $A$, and $\mu$ is finite. With $A$ it contains $X\setminus A$. Let $A=\bigcup_nA_n$
with $A_n\in\mathcal{B}$, and choose $F_n\subseteq A_n\subseteq U_n$ with $\mu(U_n\setminus F_n)<2^{-n-1}\varepsilon$. Let
$U=\bigcup_nU_n$. Then $\mu(U\setminus\bigcup_nF_n)<\frac\varepsilon2$, and since $\mu$ is finite,
$\mu(U\setminus(F_1\cup\dots\cup F_N))<\varepsilon$ for some $N$. So $A\in\mathcal{B}$, and $\mathcal{B}$ consists of all Borel sets.

(4) Let $(K_n)$ be an exhaustion of $X$ by compact sets, which exists by {prf:ref}`thm-locally-compact-sigma-compact`(1), and let $V_n$
be the interior of $K_n$. Then $V_1\subseteq V_2\subseteq\cdots$, the union of these sets is $X$, and $\mu(V_n)<\infty$, because a locally
finite measure is finite on compact sets. Let $A$ be a Borel set with $\mu(A)<\infty$, and let $A_1=A\cap V_1$ and
$A_n=A\cap(V_n\setminus V_{n-1})$ for $n\geq2$. By (3) for the finite measure $B\mapsto\mu(B\cap V_n)$ there are a closed set $F_n$ and an
open set $U_n$ with $F_n\subseteq A_n\subseteq U_n\subseteq V_n$ and $\mu(U_n\setminus F_n)<2^{-n-1}\varepsilon$. The set $F_n$ is
compact, since it is contained in $K_n$. Let $U=\bigcup_nU_n$. Then $\mu(U)\leq\mu(A)+\frac\varepsilon2<\infty$ and
$\mu(U\setminus\bigcup_nF_n)\leq\frac\varepsilon2$. So $\mu(U\setminus(F_1\cup\dots\cup F_N))<\varepsilon$ for some $N$.
:::

The theorem is false for $p=\infty$. On the interval $[0,1]$ with Lebesgue measure every continuous function $g$ satisfies
$\|1_{[0,1/2]}-g\|_\infty\geq\frac12$, because its values near the point $\frac12$ are close to one number. On an open subset of
$\mathbb{R}^n$ with Lebesgue measure even the smooth functions with compact support are dense in $L^p$ for $1\leq p<\infty$; this is
{prf:ref}`lem-mollification`(4).

:::{prf:proposition} Uniform convergence and convergence in the mean
:label: prop-continuous-functions-lebesgue-spaces

Let $X$ be a topological space, let $\mu$ be a finite measure on a $\sigma$-algebra that contains the open sets, let $\mu(U)>0$ for every
nonempty open set $U$, and let $p$ be an exponent.

1. If $f\colon X\to\mathbb{K}$ is bounded and continuous, then $\|f\|_p\leq\mu(X)^{1/p}\,\sup|f|$, and $\|f\|_\infty=\sup|f|$. Two
   bounded continuous functions that are equal almost everywhere are equal.
1. Let $f,f_1,f_2,\dots$ be bounded continuous functions such that $\sum_nf_n$ converges uniformly on $X$ and
   $\big\|f-\sum_{n\leq N}f_n\big\|_p\to0$ as $N\to\infty$. Then $f(x)=\sum_nf_n(x)$ for every $x\in X$.
:::

:::{prf:proof}
(1) The first two claims are {prf:ref}`prop-comparison-of-exponents`(1) and {prf:ref}`prop-essential-supremum-rules`(6). If
$f=g$ almost everywhere, then $\sup|f-g|=\|f-g\|_\infty=0$.

(2) The sum $g=\sum_nf_n$ of the uniformly convergent series is a bounded continuous function, and $\big\|g-\sum_{n\leq N}f_n\big\|_p\to0$
by (1). So $\|f-g\|_p=0$, and $f=g$ by (1).
:::

For example, if the Fourier coefficients of a continuous periodic function on the line have an absolutely convergent sum, then its Fourier
series converges to the function at every point, since it converges in the mean of order $2$.

(sec-dl-compositions)=
## Compositions and translations

For topological spaces $X$ and $Y$ with measures $\mu$ on the Borel sets of $X$ and $\nu$ on the Borel sets of $Y$ we write $M(\mu,\nu)$
for the set of the continuous maps $\varphi\colon X\to Y$ with $\varphi_*\mu=\nu$, with the topology induced by the compact-open topology
of $C(X,Y)$. By {prf:ref}`prop-lebesgue-spaces-and-maps`(1) the function $h\circ\varphi$ belongs to $L^p(\mu)$ and satisfies
$\|h\circ\varphi\|_p=\|h\|_p$ for all $h\in L^p(\nu)$ and $\varphi\in M(\mu,\nu)$.

:::{prf:theorem} Continuity of the composition
:label: thm-continuity-of-composition-lebesgue

Let $X$ be a Hausdorff space, let $Y$ be a topological space, let $\mu$ and $\nu$ be measures on the Borel sets of $X$ and of $Y$, and let
$p<\infty$. Let $M(\mu,\nu)$ be the set of the continuous maps $\varphi\colon X\to Y$ with $\varphi_*\mu=\nu$, with the topology induced
by the compact-open topology of $C(X,Y)$. Suppose that $\mu(A)=\sup\{\mu(K):K\subseteq A\text{ compact}\}$ for every Borel set
$A\subseteq X$ of finite measure, and that the bounded continuous functions that belong to $L^p(\nu)$ are dense in $L^p(\nu)$. Then the
map

$$
L^p(\nu)\times M(\mu,\nu)\to L^p(\mu),\qquad(h,\varphi)\mapsto h\circ\varphi,
$$

is continuous.
:::

:::{prf:proof}
Let $(h,\varphi)$ be a point of the product, and let $\varepsilon>0$. For $h'\in L^p(\nu)$ and $\psi\in M(\mu,\nu)$ we have

$$
\|h'\circ\psi-h\circ\varphi\|_p^s\leq\|h'-h\|_p^s+\|h\circ\psi-h\circ\varphi\|_p^s .
$$

Let $g\in L^p(\nu)$ be bounded and continuous with $\|h-g\|_p^s<\varepsilon$. Then
$\|h\circ\psi-h\circ\varphi\|_p^s\leq2\varepsilon+\|g\circ\psi-g\circ\varphi\|_p^s$. So it is enough to show that
$\|g\circ\psi-g\circ\varphi\|_p$ is small if $\psi$ is close to $\varphi$.

Let $\delta>0$. The sets $A_m=\{|g\circ\varphi|>\frac1m\}$ have finite measure by Markov's inequality, and
$\int_{X\setminus A_m}|g\circ\varphi|^p\,d\mu\to0$ as $m\to\infty$ by dominated convergence. Since $g$ is bounded, there are $m$ and a
compact set $K\subseteq A_m$ with

$$
\int_{X\setminus K}|g\circ\varphi|^p\,d\mu<\delta .
$$

Here $\mu(K)<\infty$. The map $\psi\mapsto g\circ\psi$ is continuous for the compact-open topologies
({prf:ref}`prop-compact-open-maps`(1)). So by {prf:ref}`thm-compact-open-compact-convergence` $g\circ\psi$ is uniformly close to
$g\circ\varphi$ on $K$ if $\psi$ is close to $\varphi$. The function $t\mapsto|t|^p$ is uniformly continuous on bounded sets. Therefore,
if $\psi$ is close enough to $\varphi$,

$$
\int_K|g\circ\psi-g\circ\varphi|^p\,d\mu<\delta\qquad\text{and}\qquad\int_K|g\circ\psi|^p\,d\mu>\int_K|g\circ\varphi|^p\,d\mu-\delta .
$$

The integrals of $|g\circ\psi|^p$ and $|g\circ\varphi|^p$ over $X$ are both equal to $\|g\|_p^p$. Hence

$$
\int_{X\setminus K}|g\circ\psi|^p\,d\mu<\int_{X\setminus K}|g\circ\varphi|^p\,d\mu+\delta<2\delta .
$$

Since $|a-b|^p\leq2^p(|a|^p+|b|^p)$ for $a,b\in\mathbb{K}$, we obtain $\int|g\circ\psi-g\circ\varphi|^p\,d\mu<\delta+2^p\cdot3\delta$.
:::

:::{prf:corollary} Continuity of translations
:label: cor-continuity-of-translations

Let $p<\infty$ and $f\in L^p(\mathbb{R}^n)$. For $h\in\mathbb{R}^n$ let $f_h(x)=f(x+h)$. Then the map $\mathbb{R}^n\to L^p(\mathbb{R}^n)$,
$h\mapsto f_h$, is continuous. In particular $\|f_h-f\|_p\to0$ as $h\to0$.
:::

:::{prf:proof}
Lebesgue measure $\lambda$ is invariant under the translations $\tau_h(x)=x+h$ by
{prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2). If $h\to k$, then $\tau_h\to\tau_k$ uniformly, so $h\mapsto\tau_h$ is a
continuous map from $\mathbb{R}^n$ to $M(\lambda,\lambda)$. The assumptions of {prf:ref}`thm-continuity-of-composition-lebesgue` are
satisfied by {prf:ref}`thm-density-continuous-functions`(2) and (4), and $f_h=f\circ\tau_h$.
:::

The corollary is false for $p=\infty$: for $f=1_{[0,1]}$ on the line we have $\|f_h-f\|_\infty=1$ for all $h\neq0$. Functions with values
in a Banach space are treated in {prf:ref}`prop-bochner-mollification`.

% history

The density of the simple functions for $p\geq1$ is in the books of Cohn (Proposition 3.4.2 of {cite}`Cohn2013`) and Fremlin
(244H of {cite}`Fremlin2003`). The density of the continuous functions with compact support for regular measures on locally compact spaces is
given by Cohn (Proposition 7.4.3 of {cite}`Cohn2013`), and the density of the bounded continuous functions for finite measures on metric
spaces, for all $p>0$, by Kallenberg (Lemma 1.37 of {cite}`Kallenberg2021`). The proof of {prf:ref}`thm-density-continuous-functions`(3)
follows Kallenberg (Lemma 1.36 of {cite}`Kallenberg2021`). The criterion for separability is Cohn's, who also shows that the assumption on the
measure cannot be omitted (Proposition 3.4.5 and Exercise 3.4.6 of {cite}`Cohn2013`). {prf:ref}`thm-continuity-of-composition-lebesgue` is a
form of a theorem in Mathlib, which has weaker assumptions on the measure $\nu$.

% formalisation-note

The formalisation links on this page point to Mathlib. The simple functions are in
`Mathlib/MeasureTheory/Function/SimpleFuncDenseLp.lean` (by Zhouhang Zhou, Yury Kudryashov, and Heather Macbeth), the continuous
functions in `Mathlib/MeasureTheory/Function/ContinuousMapDense.lean` (by Heather Macbeth), and the compositions in
`Mathlib/MeasureTheory/Function/LpSpace/ContinuousCompMeasurePreserving.lean` (by Yury Kudryashov).
