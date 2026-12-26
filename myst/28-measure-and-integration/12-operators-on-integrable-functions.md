(sec-operators-on-integrable-functions)=
# Operators on integrable functions

The integral of a simple function is a finite sum, in which every set contributes its measure times the value of the function on it. The
same sum makes sense if the measure is replaced by an additive function of sets whose values are operators between Banach spaces. If such
a set function is bounded by a multiple of a measure $\mu$, the sums extend to a bounded operator on the space of all functions that are
integrable for $\mu$, and every bounded operator on this space arises in this way. This page proves this correspondence, of which the
Bochner integral is one case, and it gives some further facts about integrals of functions with values in a Banach space, among them
Fubini's theorem.

This page contains, as its main results, the correspondence between set functions and operators
({prf:ref}`thm-operators-from-set-functions`) and Fubini's theorem for the Bochner integral ({prf:ref}`thm-bochner-fubini`).

It also contains the definition of the set functions ({prf:ref}`def-dominated-set-function`) with examples
({prf:ref}`ex-operators-from-set-functions`); rules for the operators, among them dominated convergence and the change of the measure
({prf:ref}`prop-rules-for-operators-from-set-functions`); means over small sets around a point of continuity
({prf:ref}`prop-means-over-small-sets`); and integrals of functions whose values are continuous functions on a compact space
({prf:ref}`prop-integrals-in-spaces-of-continuous-functions`).

**Conventions.** The conventions are those of [](#sec-bochner-integral). So $(S,\mathcal{S},\mu)$ is a $\sigma$-finite
measure space, $X$, $Y$, and $Z$ are real Banach spaces, and a simple function is a finite sum $\sum_i1_{A_i}x_i$ with $x_i\in X$ and sets
$A_i\in\mathcal{S}$ of finite measure. We write $\mathcal{S}_\mu$ for the family of the sets $A\in\mathcal{S}$ with $\mu(A)<\infty$, and
$\mathcal{L}(X,Y)$ for the Banach space of the bounded operators from $X$ to $Y$. The space $L^1(\mu;X)$ is the one of
{prf:ref}`def-bochner-lp`.

(sec-oi-set-functions)=
## Set functions and operators

:::{prf:definition} Dominated additive set functions
:label: def-dominated-set-function

A function $T\colon\mathcal{S}_\mu\to\mathcal{L}(X,Y)$ is *additive* if $T(A\cup B)=T(A)+T(B)$ for all disjoint sets
$A,B\in\mathcal{S}_\mu$. It is *dominated* by $\mu$ with the constant $C\geq0$ if $\|T(A)\|\leq C\mu(A)$ for every
$A\in\mathcal{S}_\mu$.
:::

:::{prf:theorem} Operators defined by set functions
:label: thm-operators-from-set-functions

Let $T\colon\mathcal{S}_\mu\to\mathcal{L}(X,Y)$ be additive and dominated by $\mu$. There is exactly one bounded operator
$I_T\colon L^1(\mu;X)\to Y$ with

$$
I_T(1_Ax)=T(A)x\qquad(A\in\mathcal{S}_\mu,\ x\in X).
$$

Its norm is the smallest constant with which $T$ is dominated by $\mu$. The map $T\mapsto I_T$ is a linear bijection from the space of the
additive set functions $\mathcal{S}_\mu\to\mathcal{L}(X,Y)$ that are dominated by $\mu$ onto the space of the bounded operators from
$L^1(\mu;X)$ to $Y$.
:::

:::{prf:proof}
Let $C$ be a constant with which $T$ is dominated, and let $A_1,\dots,A_m\in\mathcal{S}_\mu$ and $x_1,\dots,x_m\in X$. The union of the
sets $A_i$ is divided into finitely many nonempty disjoint sets $B_1,\dots,B_n\in\mathcal{S}_\mu$, where two points are in the same $B_j$
if they belong to the same of the sets $A_i$. Every $A_i$ is a union of some of the sets $B_j$. The function $g=\sum_i1_{A_i}x_i$ has a
constant value $y_j$ on $B_j$, namely the sum of all $x_i$ with $B_j\subseteq A_i$. Since $T$ is additive,

$$
\sum_iT(A_i)x_i=\sum_jT(B_j)y_j,\qquad\Big\|\sum_iT(A_i)x_i\Big\|\leq C\sum_j\mu(B_j)\|y_j\|=C\int\|g\|\,d\mu.
$$

In particular the sum is $0$ if $g=0$ almost everywhere. Applied to the difference of two such representations, this shows that
$\sum_iT(A_i)x_i$ depends only on the class of $g$ in $L^1(\mu;X)$. So $g\mapsto\sum_iT(A_i)x_i$ is a well-defined linear map on the
simple functions, and it is bounded by $C$. The simple functions are dense in $L^1(\mu;X)$ by {prf:ref}`thm-bochner-lp`(2), and $Y$ is
complete. So the map has exactly one continuous extension $I_T$ to $L^1(\mu;X)$, and $\|I_T\|\leq C$. An operator with the property in the
theorem has these values at the simple functions, which proves the uniqueness.

Conversely, let $U\colon L^1(\mu;X)\to Y$ be a bounded operator, and let $T(A)x=U(1_Ax)$. Then $T(A)$ is linear, and
$\|T(A)x\|\leq\|U\|\,\|1_Ax\|_1=\|U\|\,\mu(A)\|x\|$. So $T$ is dominated with the constant $\|U\|$. It is additive, and $U=I_T$. For
$U=I_T$ this also shows that $\|I_T\|$ is a constant with which $T$ is dominated, and by the first part it is the smallest one. It is
clear that $T\mapsto I_T$ is linear.
:::

:::{prf:example} Operators defined by set functions
:label: ex-operators-from-set-functions

1. If $X=Y$ and $T(A)x=\mu(A)x$, then $I_Tf=\int f\,d\mu$ is the Bochner integral.
1. Let $g\colon S\to\mathcal{L}(X,Y)$ be strongly measurable with $\|g(s)\|\leq C$ for almost every $s$, and let $T(A)=\int_Ag\,d\mu$.
   Then $T$ is dominated by $\mu$ with the constant $C$, and $I_Tf=\int g(s)f(s)\,d\mu(s)$, because both sides are bounded operators on
   $L^1(\mu;X)$ with the value $T(A)x$ at $1_Ax$.
1. Let $\mu$ be Lebesgue measure on $[0,1]$, let $X=\mathbb{R}$ and $Y=L^1(\mu)$, and let $T(A)=1_A$. Then $I_T$ is the identity map of
   $L^1(\mu)$. There is no strongly measurable function $g\colon[0,1]\to L^1(\mu)$ with $T(A)=\int_Ag\,d\mu$ for every $A$, so that not
   every dominated set function is of the form in (2). For suppose that there is such a $g$, and let $B\subseteq[0,1]$ be an interval.
   Integration over $B$ is a bounded functional on $L^1(\mu)$, and it takes $\int_Ag\,d\mu=1_A$ to $\mu(A\cap B)$. Hence
   $\int_A\int_Bg(s)\,d\mu\,d\mu(s)=\int_A1_B\,d\mu$ for every $A$, and so $\int_Bg(s)\,d\mu=1_B(s)$ for almost every $s$. So there is
   $s\in(0,1)$ for which this holds for all intervals $B\subseteq[0,1]$ with rational endpoints. Among these intervals there are
   arbitrarily short ones that contain $s$, and for them $\int_Bg(s)\,d\mu=1$. This contradicts
   {prf:ref}`prop-integral-absolute-continuity`, since $g(s)$ is integrable.
:::

:::{prf:proposition} Rules for operators defined by set functions
:label: prop-rules-for-operators-from-set-functions

Let $T\colon\mathcal{S}_\mu\to\mathcal{L}(X,Y)$ be additive and dominated by $\mu$.

1. If $V\colon Y\to Z$ is a bounded operator, then $VI_T=I_{T'}$ for the set function $T'(A)=VT(A)$.
1. (Dominated convergence) Let $f_1,f_2,\dots$ be strongly measurable functions $S\to X$ with $f_k\to f$ almost everywhere, and let $g$
   be an integrable real-valued function with $\|f_k\|\leq g$ almost everywhere for every $k$. Then $I_Tf_k\to I_Tf$.
1. If $A\in\mathcal{S}$ is the disjoint union of $A_1,A_2,\dots\in\mathcal{S}$ and $f\in L^1(\mu;X)$, then
   $I_T(1_Af)=\sum_kI_T(1_{A_k}f)$ with an absolutely convergent series. If $\mu(A)<\infty$, then $T(A)=\sum_kT(A_k)$ with an absolutely
   convergent series in $\mathcal{L}(X,Y)$.
1. (Change of the measure) Let $\nu$ be a $\sigma$-finite measure on $\mathcal{S}$, and let
   $T'\colon\mathcal{S}_\nu\to\mathcal{L}(X,Y)$ be additive and dominated by $\nu$. If $T(A)=T'(A)$ for every $A$ in
   $\mathcal{S}_\mu\cap\mathcal{S}_\nu$, then $I_Tf=I_{T'}f$ for every $f\in L^1(\mu+\nu;X)$.
:::

:::{prf:proof}
(1) Both operators have the value $VT(A)x$ at $1_Ax$, and the claim follows from the uniqueness in
{prf:ref}`thm-operators-from-set-functions`.

(2) By {prf:ref}`prop-bochner-integral-properties`(2) we have $f_k\to f$ in $L^1(\mu;X)$, and $I_T$ is continuous.

(3) The first series converges absolutely, since $\|I_T(1_{A_k}f)\|\leq\|I_T\|\int_{A_k}\|f\|\,d\mu$. Its sum is $I_T(1_Af)$ by (2),
applied to the partial sums. If $\mu(A)<\infty$, then $\|T(A_k)\|\leq\|I_T\|\mu(A_k)$, so that the second series converges absolutely, and
by the first claim for the functions $1_Ax$ its sum is $T(A)$.

(4) The measure $\mu+\nu$ is $\sigma$-finite, because $S$ is the union of countably many sets that have finite measure for both $\mu$ and
$\nu$. By {prf:ref}`prop-integrals-for-derived-measures`(3) an element $f$ of $L^1(\mu+\nu;X)$ belongs to $L^1(\mu;X)$ and to
$L^1(\nu;X)$, and its norms in these spaces are at most the one in $L^1(\mu+\nu;X)$. So $I_T$ and $I_{T'}$ are bounded operators on
$L^1(\mu+\nu;X)$. They are equal at $1_Ax$ if $\mu(A)+\nu(A)<\infty$, and the linear combinations of these functions are dense in
$L^1(\mu+\nu;X)$.
:::

(sec-oi-bochner)=
## Integrals of functions with values in a Banach space

:::{prf:theorem} Fubini's theorem for the Bochner integral
:label: thm-bochner-fubini

Let $(R,\mathcal{R},\nu)$ be a second $\sigma$-finite measure space, and let $f\colon S\times R\to X$ be strongly measurable for
$\mu\otimes\nu$.

1. The function $f$ is Bochner integrable if and only if $\int\int\|f(s,t)\|\,d\nu(t)\,d\mu(s)<\infty$.
1. Let $f$ be Bochner integrable. Then $f(s,\cdot)\colon R\to X$ is Bochner integrable for almost every $s\in S$. The function
   $s\mapsto\int f(s,t)\,d\nu(t)$, which is defined almost everywhere, is Bochner integrable, and

   $$
   \int f\,d(\mu\otimes\nu)=\int\int f(s,t)\,d\nu(t)\,d\mu(s)=\int\int f(s,t)\,d\mu(s)\,d\nu(t).
   $$
:::

:::{prf:proof}
(1) The function $\|f\|$ is measurable by {prf:ref}`thm-pettis-measurability`. The claim follows from
{prf:ref}`thm-bochner-integrability`(2) and Tonelli's theorem, with {prf:ref}`prop-null-sets-in-products`(3).

(2) By symmetry it is enough to prove the first formula. The function $f$ is the limit almost everywhere of simple functions $h_k$ on
$S\times R$. For almost every $s$ the functions $h_k(s,\cdot)$ are simple functions on $R$, and they converge to $f(s,\cdot)$ almost
everywhere, by {prf:ref}`prop-null-sets-in-products`. So $f(s,\cdot)$ is strongly measurable for almost every $s$. By Tonelli's
theorem $\int\|f(s,t)\|\,d\nu(t)<\infty$ for almost every $s$, and for these $s$ the function $f(s,\cdot)$ is Bochner integrable. Let
$F(s)=\int f(s,t)\,d\nu(t)$.

If $f=1_{A\times B}x$ with $A\in\mathcal{S}_\mu$ and $B\in\mathcal{R}_\nu$, then $F=1_A\nu(B)x$ is a simple function and
$\int F\,d\mu=\mu(A)\nu(B)x=\int f\,d(\mu\otimes\nu)$. Hence the claim holds for the linear combinations of such functions. The sets
$A\times B$ with $A\in\mathcal{S}_\mu$ and $B\in\mathcal{R}_\nu$ form a semiring that generates the product $\sigma$-algebra, and
countably many of them cover $S\times R$. So by {prf:ref}`thm-approximation-by-generators` every measurable set $E$ of finite measure
can be approximated by finite disjoint unions of these sets, so that the measure of the symmetric difference is arbitrarily small. Hence
the linear combinations of the functions $1_{A\times B}$ approximate $1_E$ in $L^1(\mu\otimes\nu)$, and they are dense in this space,
because the simple functions are. So by {prf:ref}`thm-bochner-lp`(2) there are linear combinations $f_k$ of functions $1_{A\times B}x$
with $\int\|f_k-f\|\,d(\mu\otimes\nu)\to0$. Let $F_k(s)=\int f_k(s,t)\,d\nu(t)$ and $d_k(s)=\int\|f_k(s,t)-f(s,t)\|\,d\nu(t)$. Then
$\|F_k(s)-F(s)\|\leq d_k(s)$ for almost every $s$, and by Tonelli's theorem

$$
\int d_k\,d\mu=\int\|f_k-f\|\,d(\mu\otimes\nu)\to0.
$$

By {prf:ref}`thm-bochner-lp`(1) a subsequence of $(d_k)$ converges to $0$ almost everywhere, and so a subsequence of the simple
functions $F_k$ converges to $F$ almost everywhere. Hence $F$ is strongly measurable. Since $\int\|F_k-F\|\,d\mu\leq\int d_k\,d\mu\to0$,
it is Bochner integrable, and $\int F_k\,d\mu\to\int F\,d\mu$. On the other hand
$\int F_k\,d\mu=\int f_k\,d(\mu\otimes\nu)\to\int f\,d(\mu\otimes\nu)$.
:::

:::{prf:proposition} Means over small sets
:label: prop-means-over-small-sets

Let $S$ be a topological space whose open sets are in $\mathcal{S}$, and let $s_0\in S$ be a point that has a neighbourhood of finite
measure. Let $f\colon S\to X$ be strongly measurable and continuous at $s_0$. For every $\varepsilon>0$ there is a neighbourhood $U$ of
$s_0$ such that $f$ is Bochner integrable on every measurable set $A\subseteq U$, and

$$
\Big\|\int_Af\,d\mu-\mu(A)f(s_0)\Big\|\leq\varepsilon\mu(A).
$$

So if $A_1,A_2,\dots$ are measurable sets with $0<\mu(A_n)<\infty$, and every neighbourhood of $s_0$ contains all but finitely many of
them, then $\frac1{\mu(A_n)}\int_{A_n}f\,d\mu\to f(s_0)$.
:::

:::{prf:proof}
There is an open neighbourhood $U$ of $s_0$ with $\mu(U)<\infty$ and $\|f(s)-f(s_0)\|\leq\varepsilon$ for every $s\in U$. For
$A\subseteq U$ the function $1_A(f-f(s_0))$ is bounded by $\varepsilon1_A$, and so $f$ is Bochner integrable on $A$, and the norm of
$\int_A(f-f(s_0))\,d\mu$ is at most $\varepsilon\mu(A)$. The second claim follows, with $\varepsilon$ arbitrary.
:::

:::{prf:proposition} Integrals of functions with values in a space of continuous functions
:label: prop-integrals-in-spaces-of-continuous-functions

Let $K$ be a compact space, let $C(K;X)$ be the Banach space of the continuous functions $K\to X$ with the norm
$\|u\|=\sup_{y\in K}\|u(y)\|$, and let $f\colon S\times K\to X$ be a function such that $F(s)=f(s,\cdot)$ is in $C(K;X)$ for every
$s\in S$.

1. If $F\colon S\to C(K;X)$ is strongly measurable, and if there is an integrable function $g\colon S\to[0,\infty)$ such that for
   almost every $s$ we have $\|f(s,y)\|\leq g(s)$ for all $y\in K$, then $F$ is Bochner integrable, and

   $$
   \Big(\int F\,d\mu\Big)(y)=\int f(s,y)\,d\mu(s)\qquad(y\in K).
   $$

   In particular the right-hand side is a continuous function of $y$.
1. If $S$ is a topological space with a countable base whose open sets are in $\mathcal{S}$, and $f$ is continuous on $S\times K$, then
   $F$ is continuous and strongly measurable.
:::

:::{prf:proof}
(1) We have $\|F(s)\|\leq g(s)$ for almost every $s$, and so $F$ is Bochner integrable by {prf:ref}`thm-bochner-integrability`(2). The
formula is {prf:ref}`prop-bochner-integral-properties`(1) for the bounded operator $u\mapsto u(y)$ from $C(K;X)$ to $X$.

(2) Let $s_0\in S$ and $\varepsilon>0$. Every $y\in K$ has an open neighbourhood $V_y$ such that $\|f(s,z)-f(s_0,y)\|<\varepsilon$ for all
$z\in V_y$ and all $s$ in a neighbourhood $U_y$ of $s_0$. Finitely many of the sets $V_y$ cover $K$. For $s$ in the intersection $U$ of
the corresponding sets $U_y$ we have $\|f(s,z)-f(s_0,z)\|<2\varepsilon$ for every $z\in K$, and so $\|F(s)-F(s_0)\|\leq2\varepsilon$.
Hence $F$ is continuous. The space $S$ has a countable dense subset, and so the closed linear span of $F(S)$ is separable. For every
continuous functional $u^*$ on $C(K;X)$ the function $s\mapsto\langle u^*,F(s)\rangle$ is continuous, and hence measurable. So $F$ is
strongly measurable by {prf:ref}`thm-pettis-measurability`.
:::

% history

Diestel and Uhl treat bounded operators on $L^1(\mu)$ for a finite measure $\mu$ by means of the set function $A\mapsto T(1_A)$, and they
ask when it has a density, that is, when the operator is of the form in {prf:ref}`ex-operators-from-set-functions`(2)
(Section III.1 of {cite}`DiestelUhl1977`). They show that for a Banach space $Y$ this holds for all bounded operators $L^1(\mu)\to Y$ if and
only if every $\mu$-continuous vector measure of bounded variation with values in $Y$ has a density with respect to $\mu$
([](#sec-vector-measures)). The history of
the Bochner integral is told on [](#sec-bochner-integral).

The construction for set functions with values in the operators from $X$ to $Y$ is the one by which Mathlib defines the Bochner integral,
and the statements of this page follow Mathlib. The text gives them for $\sigma$-finite measures.

% formalisation-note

The formalisation links on this page point to Mathlib. The set functions are treated in
`Mathlib/MeasureTheory/Integral/FinMeasAdditive.lean`, and the operators in the directory
`Mathlib/MeasureTheory/Integral/SetToL1` (by Zhouhang Zhou, Yury Kudryashov, Sébastien Gouëzel, and Rémy Degenne). Fubini's
theorem is in `Mathlib/MeasureTheory/Integral/Prod.lean` (by Floris van Doorn), and functions with values in a space of
continuous functions are in `Mathlib/MeasureTheory/SpecificCodomains/ContinuousMap.lean` (by Anatole Dedecker).
