(sec-riesz-markov-kakutani-theorem)=
# The Riesz–Markov–Kakutani theorem

The Riesz–Markov–Kakutani theorem says that on a locally compact Hausdorff space the positive linear functionals on the continuous
functions with compact support are the integrals with respect to the regular Borel measures. It is one of the main ways to construct
measures: a rule that assigns a number to every continuous function with compact support, and that is linear and positive, already is a
measure.

This page contains, as its main results, the construction of a regular measure from a content on the compact sets
({prf:ref}`thm-measure-from-content`) and the Riesz–Markov–Kakutani theorem ({prf:ref}`thm-riesz-markov-kakutani`).

It also contains the regular measure that has the same integrals as a given measure ({prf:ref}`cor-regular-measure-same-integrals`);
the description of the bounded functionals among the positive ones ({prf:ref}`prop-bounded-positive-functionals`); and examples
({prf:ref}`ex-riesz-measures`). The space of all bounded linear functionals on the continuous functions on a compact space is described
in {prf:ref}`thm-riesz-representation`.

**Conventions.** On this page $X$ is a locally compact Hausdorff space. We denote by $C_c(X)$ the vector space of the continuous
functions $f\colon X\to\mathbb{R}$ with compact support. A *Borel measure* on $X$ is a measure on the $\sigma$-algebra of the Borel
sets of $X$. For a set $A\subseteq X$ we write $1_A$ for its indicator function.

(sec-rmk-contents)=
## Contents on the compact sets

:::{prf:definition} Content on the compact sets
:label: def-content-on-compact-sets

Let $X$ be a locally compact Hausdorff space. A *content on the compact sets* of $X$ is a map $\lambda$ that assigns to every compact
set $K\subseteq X$ a number $\lambda(K)\in[0,\infty)$ such that

1. $\lambda(K)\leq\lambda(L)$ for compact sets $K\subseteq L$,
1. $\lambda(K\cup L)\leq\lambda(K)+\lambda(L)$ for all compact sets $K$ and $L$,
1. $\lambda(K\cup L)=\lambda(K)+\lambda(L)$ for disjoint compact sets $K$ and $L$.

It is *regular* if $\lambda(K)=\inf\{\lambda(L):L\text{ compact and }K\text{ is contained in the interior of }L\}$ for every compact
set $K$.
:::

The third property for $K=L=\varnothing$ gives $\lambda(\varnothing)=0$. The restriction of a Borel measure that is finite on compact sets
is a content on the compact sets. A content need not be regular. For example, on $\mathbb{R}$ let $\lambda(K)=1$ if $0$ is an accumulation
point of $K$, and $\lambda(K)=0$ otherwise. This map has the three properties, since a compact set of the first kind contains $0$. But
$\lambda(\{0\})=0$, although $\lambda(L)=1$ for every compact neighbourhood $L$ of $0$.

:::{prf:theorem} Measure defined by a content
:label: thm-measure-from-content

Let $X$ be a locally compact Hausdorff space, and let $\lambda$ be a content on the compact sets of $X$. Put

$$
\begin{gathered}
\mu^*(U)=\sup\{\lambda(K):K\subseteq U,\ K\text{ compact}\},\\
\mu^*(A)=\inf\{\mu^*(U):U\supseteq A,\ U\text{ open}\}
\end{gathered}
$$

for open sets $U\subseteq X$ and for arbitrary sets $A\subseteq X$; for open sets the two definitions agree. Then $\mu^*$ is an outer
measure, every Borel set is measurable for $\mu^*$, and the restriction $\mu$ of $\mu^*$ to the Borel sets is a regular measure. For every
compact set $K$ with interior $K^\circ$,

$$
\mu(K^\circ)\leq\lambda(K)\leq\mu(K).
$$

If $\lambda$ is regular, then $\mu(K)=\lambda(K)$ for every compact set $K$.
:::

:::{prf:proof}
*Outer measure.* On the open sets the first formula is monotone in $U$, so the two definitions agree for open sets. Clearly $\mu^*$
is monotone with $\mu^*(\varnothing)=0$. We first show that $\mu^*(\bigcup_nU_n)\leq\sum_n\mu^*(U_n)$ for every sequence of open sets
$U_n$. Let $K\subseteq\bigcup_nU_n$ be compact. Then $K\subseteq U_1\cup\dots\cup U_N$ for some $N$, and we claim that
$K=K_1\cup\dots\cup K_N$ with compact sets $K_n\subseteq U_n$. For $N=2$ the compact sets $K\setminus U_1$ and $K\setminus U_2$ are
disjoint, so they have disjoint open neighbourhoods $V_1$ and $V_2$ ({prf:ref}`prop-compact-sets-r1`), and $K_1=K\setminus V_1$ and
$K_2=K\setminus V_2$ have the required properties. The general case follows by induction. So
$\lambda(K)\leq\sum_{n\leq N}\lambda(K_n)\leq\sum_n\mu^*(U_n)$, and the claim for the open sets follows. Now let $A_n\subseteq X$ be sets
with $\sum_n\mu^*(A_n)<\infty$, and let $\varepsilon>0$. Choose open sets $U_n\supseteq A_n$ with
$\mu^*(U_n)<\mu^*(A_n)+2^{-n}\varepsilon$ for $n\geq1$. Then $\mu^*(\bigcup_nA_n)\leq\mu^*(\bigcup_nU_n)\leq\sum_n\mu^*(A_n)+\varepsilon$.

*Borel sets.* The measurable sets form a $\sigma$-algebra on which $\mu^*$ is a measure ({prf:ref}`thm-caratheodory-measurable`).
So it is enough to show that every open set $U$ is measurable, that is, $\mu^*(A)\geq\mu^*(A\cap U)+\mu^*(A\setminus U)$ for every set $A$
with $\mu^*(A)<\infty$. Let $\varepsilon>0$, and let $V\supseteq A$ be open with $\mu^*(V)<\mu^*(A)+\varepsilon$. Choose a compact set
$K\subseteq V\cap U$ with $\lambda(K)>\mu^*(V\cap U)-\varepsilon$, and then a compact subset $L$ of the open set $V\setminus K$ with
$\lambda(L)>\mu^*(V\setminus K)-\varepsilon$. The sets $K$ and $L$ are disjoint, and so

$$
\begin{gathered}
\mu^*(V)\geq\lambda(K\cup L)=\lambda(K)+\lambda(L)>\mu^*(V\cap U)+\mu^*(V\setminus K)-2\varepsilon\\
\geq\mu^*(A\cap U)+\mu^*(A\setminus U)-2\varepsilon .
\end{gathered}
$$

Hence $\mu^*(A)+3\varepsilon>\mu^*(A\cap U)+\mu^*(A\setminus U)$.

*Regularity.* If $K$ is compact and $U\supseteq K$ is open, then $\lambda(K)\leq\mu^*(U)$, and so $\lambda(K)\leq\mu(K)$. If
$L\subseteq K^\circ$ is compact, then $\lambda(L)\leq\lambda(K)$, and so $\mu(K^\circ)\leq\lambda(K)$. Every compact set $K$ is contained
in the interior of a compact set $L$, because $X$ is locally compact, and so $\mu(K)\leq\mu(L^\circ)\leq\lambda(L)<\infty$. The measure
$\mu$ is outer regular by definition. For an open set $U$ we have $\mu(U)=\sup_K\lambda(K)\leq\sup_K\mu(K)\leq\mu(U)$, where $K$ ranges
over the compact subsets of $U$. So $\mu$ is regular. Finally let $\lambda$ be regular and $K$ compact. Then
$\mu(K)\leq\mu(L^\circ)\leq\lambda(L)$ for all compact sets $L$ with $K\subseteq L^\circ$, and the infimum of the right-hand side is
$\lambda(K)$.
:::

(sec-rmk-functionals)=
## Positive functionals

:::{prf:definition} Positive linear functional on $C_c(X)$
:label: def-positive-functional-compact-support

Let $X$ be a locally compact Hausdorff space. A linear functional $I\colon C_c(X)\to\mathbb{R}$ is *positive* if $I(f)\geq0$ for
every $f\in C_c(X)$ with $f\geq0$.
:::

A positive functional is monotone: if $f\leq g$, then $I(f)\leq I(g)$. If $\mu$ is a Borel measure on $X$ that is finite on the compact
sets, then every function in $C_c(X)$ is integrable, because it is bounded and it vanishes outside a compact set, and
$f\mapsto\int f\,d\mu$ is a positive linear functional.

:::{prf:theorem} Riesz–Markov–Kakutani representation theorem
:label: thm-riesz-markov-kakutani

Let $X$ be a locally compact Hausdorff space, and let $I$ be a positive linear functional on $C_c(X)$. There is a unique regular Borel
measure $\mu$ on $X$ such that

$$
I(f)=\int f\,d\mu\qquad\text{for every }f\in C_c(X).
$$

For every compact set $K\subseteq X$ and every open set $U\subseteq X$,

$$
\begin{gathered}
\mu(K)=\inf\{I(f):f\in C_c(X),\ f\geq1_K\},\\
\mu(U)=\sup\{I(f):f\in C_c(X),\ 0\leq f\leq1,\ \operatorname{supp}(f)\subseteq U\}.
\end{gathered}
$$

So the map that sends a regular Borel measure $\mu$ to the functional $f\mapsto\int f\,d\mu$ is a bijection from the set of the regular
Borel measures on $X$ to the set of the positive linear functionals on $C_c(X)$.
:::

:::{prf:proof}
*The content.* For a compact set $K$ let $\lambda(K)=\inf\{I(f):f\in C_c(X),\ f\geq1_K\}$. By
{prf:ref}`thm-urysohn-locally-compact` there are functions $f$ of this kind, and so $\lambda(K)\in[0,\infty)$. We show that $\lambda$
is a regular content. It is clearly monotone. If $f\geq1_K$ and $g\geq1_L$, then $f+g\geq1_{K\cup L}$, and so
$\lambda(K\cup L)\leq\lambda(K)+\lambda(L)$. Let $K$ and $L$ be disjoint and $f\geq1_{K\cup L}$. By
{prf:ref}`thm-urysohn-locally-compact` there is a continuous function $\varphi\colon X\to[0,1]$ that is $1$ on $K$ and $0$ on $L$. Then
$\varphi f\geq1_K$ and $(1-\varphi)f\geq1_L$, and so $I(f)=I(\varphi f)+I((1-\varphi)f)\geq\lambda(K)+\lambda(L)$. Hence
$\lambda(K\cup L)=\lambda(K)+\lambda(L)$. For the regularity let $f\geq1_K$ and $t>1$. The set $L=\{f\geq t^{-1}\}$ is compact, and its
interior contains the open set $\{f>t^{-1}\}$, which contains $K$. Since $tf\geq1_L$, we have $\lambda(L)\leq tI(f)$. Here $I(f)$ can be
arbitrarily close to $\lambda(K)$, and $t$ to $1$.

Let $\mu$ be the regular Borel measure that $\lambda$ defines by {prf:ref}`thm-measure-from-content`. Then $\mu(K)=\lambda(K)$ for
every compact set $K$, which is the first formula.

*The integral.* Let $f\in C_c(X)$. We show that $I(f)=\int f\,d\mu$. Since $f$ is the difference of the functions $\max(f,0)$ and
$\max(-f,0)$ in $C_c(X)$, and both sides are linear, we may suppose that $0\leq f\leq1$. Let $n\geq1$. For $1\leq k\leq n$ let

$$
f_k=\min\Bigl(\max\Bigl(f-\frac{k-1}n,0\Bigr),\frac1n\Bigr),\qquad K_k=\Bigl\{f\geq\frac kn\Bigr\},
$$

and let $K_0=\operatorname{supp}(f)$. Then $f=f_1+\dots+f_n$, the sets $K_0\supseteq K_1\supseteq\dots\supseteq K_n$ are compact, and
$1_{K_k}\leq nf_k\leq1_{K_{k-1}}$. The first inequality gives $\mu(K_k)=\lambda(K_k)\leq I(nf_k)$. If $g\in C_c(X)$ satisfies
$g\geq1_{K_{k-1}}$, then $nf_k\leq g$, and so $I(nf_k)\leq I(g)$; hence $I(nf_k)\leq\mu(K_{k-1})$. The same two inequalities hold for the
integral in place of $I$. So the numbers $nI(f)$ and $n\int f\,d\mu$ both lie in the interval

$$
\Bigl[\sum_{k=1}^n\mu(K_k),\ \sum_{k=0}^{n-1}\mu(K_k)\Bigr],
$$

whose length is at most $\mu(K_0)$. Hence $|I(f)-\int f\,d\mu|\leq\frac1n\mu(K_0)$ for every $n$.

*Open sets.* Let $U$ be open. If $0\leq f\leq1$ and $\operatorname{supp}(f)\subseteq U$, then $I(f)=\int f\,d\mu\leq\mu(U)$. For a
compact set $K\subseteq U$ there is a function $f$ of this kind that is $1$ on $K$ ({prf:ref}`thm-urysohn-locally-compact` with the
closed set $X\setminus U$), and $\mu(K)\leq I(f)$. The second formula follows, since $\mu(U)$ is the supremum of the numbers $\mu(K)$.

*Uniqueness.* Let $\nu$ be a regular Borel measure with $I(f)=\int f\,d\nu$ for every $f\in C_c(X)$, and let $K$ be compact. If
$f\geq1_K$, then $\nu(K)\leq I(f)$, and so $\nu(K)\leq\lambda(K)$. Let $U\supseteq K$ be open, and let $f\in C_c(X)$ with $0\leq f\leq1$
and $\operatorname{supp}(f)\subseteq U$ that is $1$ on $K$. Then $\lambda(K)\leq I(f)\leq\nu(U)$, and so $\lambda(K)\leq\nu(K)$, because
$\nu$ is outer regular. So $\nu$ and $\mu$ agree on the compact sets, and $\nu=\mu$ by {prf:ref}`prop-regular-measures`(5).
:::

:::{prf:corollary} Regular measure with the same integrals
:label: cor-regular-measure-same-integrals

Let $X$ be a locally compact Hausdorff space, and let $\nu$ be a Borel measure on $X$ that is finite on the compact sets. There is a
unique regular Borel measure $\mu$ on $X$ such that $\int f\,d\mu=\int f\,d\nu$ for every continuous function $f\colon X\to\mathbb{R}$
with compact support. Moreover

$$
\mu(U)\leq\nu(U)\text{ for every open set }U,\qquad\nu(K)\leq\mu(K)\text{ for every compact set }K,
$$

and $\mu=\nu$ if $X$ has a countable base. If $X$ is compact, then $\mu(X)=\nu(X)$.
:::

:::{prf:proof}
The existence and the uniqueness are {prf:ref}`thm-riesz-markov-kakutani` for the functional $I(f)=\int f\,d\nu$. If $0\leq f\leq1$ and
$\operatorname{supp}(f)\subseteq U$, then $I(f)\leq\nu(U)$, and if $f\geq1_K$, then $\nu(K)\leq I(f)$. So the inequalities follow from the
formulas in the theorem. If $X$ has a countable base, then $\nu$ is regular by {prf:ref}`thm-regularity-metrizable`(3), and so
$\nu=\mu$. If $X$ is compact, the function $1$ belongs to $C_c(X)$.
:::

:::{prf:proposition} Bounded positive functionals
:label: prop-bounded-positive-functionals

Let $X$ be a locally compact Hausdorff space, let $I$ be a positive linear functional on $C_c(X)$, and let $\mu$ be the regular Borel
measure with $I(f)=\int f\,d\mu$ for every $f\in C_c(X)$.

1. For every compact set $K\subseteq X$ there is a number $c\geq0$ such that $|I(f)|\leq c\,\sup|f|$ for every $f\in C_c(X)$ whose
   support is contained in $K$.
1. $\mu(X)=\sup\{I(f):f\in C_c(X),\ 0\leq f\leq1\}=\sup\{|I(f)|:f\in C_c(X),\ |f|\leq1\}$. So $\mu$ is finite if and only if $I$ is
   bounded for the supremum norm, and $\mu(X)$ is its norm.
:::

:::{prf:proof}
(1) One can take $c=\mu(K)$. (2) The first equality is the formula for $\mu(U)$ in {prf:ref}`thm-riesz-markov-kakutani` with $U=X$. If
$|f|\leq1$, then $|I(f)|\leq I(|f|)$, and $|f|$ is one of the functions in the first supremum.
:::

If $X$ is not compact, a bounded positive functional on $C_c(X)$ has a unique continuous extension to the Banach space $C_0(X)$ of the
continuous functions that vanish at infinity, in which $C_c(X)$ is dense, and the extension is again the integral with respect to $\mu$.

For linear functionals on the test functions on an open set $\Omega\subseteq\mathbb{R}^n$, the estimate in
{prf:ref}`prop-bounded-positive-functionals`(1) defines the distributions of order $0$ ({prf:ref}`def-distribution`).
Those with real values are the functionals $\varphi\mapsto\int\varphi\,d\mu-\int\varphi\,d\nu$, where $\mu$ and $\nu$
are Borel measures on $\Omega$ that are finite on the compact sets ({prf:ref}`thm-distributions-order-zero`). They need not be
positive.

:::{prf:example} Measures defined by functionals
:label: ex-riesz-measures

1. For $f\in C_c(\mathbb{R}^n)$ let $I(f)$ be the Riemann integral of $f$ over a cube that contains the support of $f$. Since the
   Riemann integral of a continuous function over a cube is its Lebesgue integral, the corresponding regular Borel measure is Lebesgue
   measure. So the theorem gives another construction of Lebesgue measure.
1. Let $x\in X$. The functional $f\mapsto f(x)$ corresponds to the point mass at $x$. If $X$ is discrete, then $C_c(X)$ consists of the
   functions with finite support, and the regular Borel measures are the measures $A\mapsto\sum_{x\in A}w(x)$ with functions
   $w\colon X\to[0,\infty)$.
1. Let $\nu$ be the measure of {prf:ref}`prop-dieudonne-measure` on the Borel sets of $\omega_1$. Every compact subset of
   $\omega_1$ is a null set of $\nu$, so the corresponding functional on $C_c(\omega_1)$ is zero, and the regular measure with the same
   integrals is $\mu=0$. On the compact space $\omega_1+1$ let $\nu'$ be the image of $\nu$ under the inclusion. A continuous function on
   $\omega_1+1$ is constant on the interval $[\alpha,\omega_1]$ for some $\alpha<\omega_1$. So the regular measure with the same integrals
   as $\nu'$ is the point mass at the point $\omega_1$, although $\nu'(\{\omega_1\})=0$.
:::

% history

F. Riesz proved in 1909 that every bounded linear functional on the continuous functions on an interval is a Stieltjes integral
{cite:p}`Riesz1909Operations`. In a paper of 1914 he recalls that he had only sketched the proof in 1909, that he had given it in detail in
1911, and that Helly had published another proof in 1912; and he gives a more elementary proof, in which the functional is first extended
to the bounded limits of increasing sequences of continuous functions (pp. 9–13 of {cite}`Riesz1914`). Markoff studied positive functionals
on normal spaces in 1938 {cite:p}`Markoff1938`. For a compact metric space Banach proved the theorem in a note to the book of Saks
(Note II, p. 326 of {cite}`Saks1937`), and Saks gave a more elementary proof in 1938 {cite:p}`Saks1938`. Kakutani gave the theorem for compact
Hausdorff spaces in 1941 (Theorem 9 of {cite}`Kakutani1941M`). More on
the history of the theorem is on [](#sec-duality).

The text follows Cohn (Sections 7.2 and 9.2 of {cite}`Cohn2013`). There the measure in the representation theorem is defined by its values
at the open sets, and the construction from a content is a part of the proof of the existence of Haar measure; here, as in Mathlib, both
are cases of {prf:ref}`thm-measure-from-content`. Kallenberg proves the representation theorem for spaces with a countable base (Theorem
2.25 of {cite}`Kallenberg2021`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory`: the files
`Measure/Content.lean` (by Floris van Doorn), `Integral/CompactlySupported.lean` (by Yongxi Lin and Thomas Zhu), and,
in `Integral/RieszMarkovKakutani`, the files `Basic.lean` (by Jesse Reimann and Kalle Kytölä), `NNReal.lean`
(by Yoh Tanimoto), and `Real.lean` (by Yoh Tanimoto and Oliver Butterley). Mathlib states the theorem for functions with real
values, and also for functions with nonnegative values.
