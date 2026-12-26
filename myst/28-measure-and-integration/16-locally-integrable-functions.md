(sec-locally-integrable-functions)=
# Locally integrable functions

Many functions in analysis are not integrable, but every point of the space has a neighbourhood on which they are integrable. Examples are
the continuous functions on $\mathbb{R}$, and more generally the functions whose derivatives in the weak sense are studied in the theory
of partial differential equations. Such functions are called locally integrable. A locally integrable function is not determined by one
number, its integral, but by its integrals over many small sets, and this page also answers the question which families of sets are large
enough for this purpose: two functions are equal almost everywhere if they have the same integrals over the sets of a $\pi$-system that
generates the measurable sets, for example over all closed sets or over all boxes.

This page contains, as its main results, the theorem that functions are determined by their integrals over the sets of a $\pi$-system
({prf:ref}`thm-functions-determined-by-integrals`) and its form for topological spaces
({prf:ref}`cor-determined-by-closed-or-compact-sets`).

It also contains the definition of locally integrable functions ({prf:ref}`def-locally-integrable-function`); their properties
({prf:ref}`prop-rules-for-locally-integrable-functions`); examples ({prf:ref}`ex-locally-integrable-functions`); and the lemma
that reduces functions with values in a normed space to functions with values in the scalars ({prf:ref}`lem-vanishing-functionals`).

**Conventions.** The letter $\mathbb{K}$ stands for $\mathbb{R}$ or $\mathbb{C}$. In the first part of the page $X$ is a Hausdorff
space, and $\mu$ is a measure on a $\sigma$-algebra $\mathcal{A}$ that contains the open subsets of $X$. So closed sets and compact sets
are measurable. A measurable function $f$ is integrable on a measurable set $A$ if $1_Af$ is integrable
({prf:ref}`def-integrable-function`). The support of a function $g$ on $X$ is the closure of the set $\{g\neq0\}$.

(sec-lf-definition)=
## Local integrability

:::{prf:definition} Locally integrable functions
:label: def-locally-integrable-function

Let $S\subseteq X$ be a measurable set. A measurable function $f\colon X\to\mathbb{K}$ is *locally integrable on $S$* if every point
of $S$ has an open neighbourhood $U$ in $X$ such that $f$ is integrable on $U\cap S$. It is *locally integrable* if it is locally
integrable on $X$.
:::

The measure $\mu$ is locally finite ({prf:ref}`def-locally-finite-measure`) if and only if the constant function $1$ is locally
integrable.

:::{prf:proposition} Properties of locally integrable functions
:label: prop-rules-for-locally-integrable-functions

Let $f$ and $h$ be measurable functions $X\to\mathbb{K}$, and let $S\subseteq X$ be a measurable set.

1. The function $f$ is locally integrable if and only if the measure $|f|\mu$ with density $|f|$ is locally finite. If $f$ and $h$ are
   locally integrable on $S$ and $a,b\in\mathbb{K}$, then $af+bh$ is locally integrable on $S$, and so is every measurable function $k$
   with $|k|\leq|f|$ almost everywhere.
1. If $f$ is locally integrable on $S$ and $K\subseteq S$ is compact, then there is an open set $U\supseteq K$ such that $f$ is
   integrable on $U\cap S$. In particular $f$ is integrable on $K$. If $X$ is locally compact and $S$ is open, then $f$ is locally
   integrable on $S$ if and only if $f$ is integrable on every compact set $K\subseteq S$.
1. Let $X$ be second countable, and let $f$ be locally integrable on $S$. Then there are open sets $U_1\subseteq U_2\subseteq\cdots$ in
   $X$ with $S\subseteq\bigcup_nU_n$ such that $f$ is integrable on $U_n\cap S$ for every $n$.
1. The function $f$ is integrable if and only if it is locally integrable and there is a compact set $K\subseteq X$ such that $f$ is
   integrable on $X\setminus K$. In particular, a locally integrable function on the interval $X=[a,\infty)$ is integrable if and only if
   it is integrable on $[b,\infty)$ for some $b\geq a$.
1. If $f$ is locally integrable and $g\colon X\to\mathbb{K}$ is continuous, then $gf$ is locally integrable. If moreover the support of
   $g$ is compact, then $gf$ is integrable.
1. Let $\mu$ be locally finite. If $f$ is continuous, or if $X\subseteq\mathbb{R}$ is an interval and $f$ is monotone, or if
   $\int|f|^p\,d\mu<\infty$ for some $p\geq1$, then $f$ is locally integrable.
:::

:::{prf:proof}
(1) For every open set $U$ we have $(|f|\mu)(U)=\int_U|f|\,d\mu$, which proves the first claim. If $f$ is integrable on $U\cap S$ and $h$
is integrable on $V\cap S$, then the other functions are integrable on $U\cap V\cap S$ or on $U\cap S$ by
{prf:ref}`prop-rules-for-integrable-functions`.

(2) The set $K$ is covered by finitely many open sets $U_1,\dots,U_m$ such that $f$ is integrable on $U_i\cap S$ for every $i$. On the
union $U$ of these sets we have $\int_{U\cap S}|f|\,d\mu\leq\sum_i\int_{U_i\cap S}|f|\,d\mu<\infty$. For the last claim, if $X$ is locally
compact and $S$ is open, then every point of $S$ has a compact neighbourhood $K\subseteq S$, and $f$ is integrable on the interior of $K$
if it is integrable on $K$.

(3) The subspace $S$ of $X$ is second countable. By {prf:ref}`thm-second-countable-lindelof` it is covered by a sequence of open sets
$V_1,V_2,\dots$ of $X$ such that $f$ is integrable on $V_n\cap S$. The sets $U_n=V_1\cup\dots\cup V_n$ have the required properties, as in
(2).

(4) If $f$ is integrable, then it is locally integrable, and one can take $K=\emptyset$. Conversely, if $f$ is locally integrable, then it
is integrable on $K$ by (2), and $\int|f|\,d\mu=\int_K|f|\,d\mu+\int_{X\setminus K}|f|\,d\mu$. For $X=[a,\infty)$ the interval $[a,b]$ is
compact, and every compact set is contained in such an interval.

(5) Every point $x$ has an open neighbourhood $U$ on which $f$ is integrable and $|g|\leq|g(x)|+1$. So $gf$ is integrable on $U$. If the
support $K$ of $g$ is compact, then $gf$ is integrable on $K$ by (2), and it is $0$ outside $K$.

(6) Every point $x$ has an open neighbourhood $U$ of finite measure. If $f$ is continuous, we may assume that $|f|\leq|f(x)|+1$ on $U$,
and then $f$ is integrable on $U$. If $f$ is monotone on the interval $X$, then $x$ has a neighbourhood in $X$ that is an interval with
endpoints $c,d\in X$, and on it the values of $f$ are between $f(c)$ and $f(d)$. In the last case $|f|\leq1+|f|^p$.
:::

:::{prf:example} Powers on the line
:label: ex-locally-integrable-functions

Consider Lebesgue measure on $\mathbb{R}$ and its restrictions to intervals. Let $a>0$, and let $f_a(x)=x^{-a}$ for $x>0$ and $f_a(x)=0$
for $x\leq0$.

1. On the space $(0,\infty)$ the function $f_a$ is continuous, and so it is locally integrable for every $a$. It is not integrable for
   any $a$.
1. On the space $\mathbb{R}$ the function $f_a$ is locally integrable if and only if $a<1$. Hence being locally integrable on the
   subset $(0,\infty)$ is weaker than being locally integrable.
1. The function $f_{1/2}$ is locally integrable on $\mathbb{R}$, but its square $f_1$ is not. So the product of two locally integrable
   functions need not be locally integrable.

These claims follow from $\int_\varepsilon^1x^{-a}\,dx=\frac{1-\varepsilon^{1-a}}{1-a}$ for $a\neq1$ and
$\int_\varepsilon^1x^{-1}\,dx=\log\frac1\varepsilon$, as $\varepsilon\to0$, and from the corresponding formulas on $[1,b]$, as
$b\to\infty$.
:::

(sec-lf-determined)=
## Functions determined by their integrals

:::{prf:theorem} Functions determined by their integrals
:label: thm-functions-determined-by-integrals

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f$ and $g$ be measurable functions $X\to\mathbb{K}$.

1. Let $\mu$ be $\sigma$-finite, let $f$ and $g$ be integrable on every measurable set of finite measure, and suppose that
   $\int_Af\,d\mu=\int_Ag\,d\mu$ for every such set $A$. Then $f=g$ almost everywhere. If $f$ and $g$ have real values and only
   $\int_Af\,d\mu\leq\int_Ag\,d\mu$ is assumed for every such $A$, then $f\leq g$ almost everywhere.
1. Let $f$ and $g$ be integrable, and let $\mathcal{C}$ be a $\pi$-system that generates $\mathcal{A}$. Suppose that
   $\int_Af\,d\mu=\int_Ag\,d\mu$ for every $A\in\mathcal{C}$, and either that the same holds for $A=X$ or that $X$ is the union of
   countably many members of $\mathcal{C}$. Then $f=g$ almost everywhere.
:::

For example, in (2) let $\mathcal{A}$ be the product of two $\sigma$-algebras. Integrable functions on the product space are equal almost
everywhere if they have the same integrals over all measurable rectangles.

:::{prf:proof}
(1) Let the values be real, and let $X$ be the union of the measurable sets $X_1,X_2,\dots$ of finite measure. Let
$A_n=\{x\in X_n:f(x)>g(x)\}$. The function $f-g$ is positive on $A_n$, and $\int_{A_n}(f-g)\,d\mu\leq0$. By
{prf:ref}`prop-rules-for-integrable-functions`(3) we have $1_{A_n}(f-g)=0$ almost everywhere, so $\mu(A_n)=0$. Hence $f\leq g$
almost everywhere. If the integrals are equal, exchange $f$ and $g$. For complex values consider the real and the imaginary parts.

(2) Let $\mathcal{D}$ be the family of all $A\in\mathcal{A}$ with $\int_Af\,d\mu=\int_Ag\,d\mu$. If $X\in\mathcal{D}$, then $\mathcal{D}$
contains the complements of its members, and by {prf:ref}`cor-integration-of-series` the unions of disjoint sequences of its members.
So it is a Dynkin system that contains $\mathcal{C}$, and $\mathcal{D}=\mathcal{A}$ by {prf:ref}`thm-pi-lambda`. Then $f=g$ almost
everywhere by {prf:ref}`prop-rules-for-integrable-functions`(5).

It remains to show that $X\in\mathcal{D}$ if $X$ is the union of $C_1,C_2,\dots\in\mathcal{C}$. We have

$$
1_{C_1\cup\dots\cup C_n}=1-\prod_{i\leq n}(1-1_{C_i}).
$$

If the product is expanded, this is a linear combination of indicator functions of intersections of some of the sets $C_i$, which belong
to $\mathcal{C}$. So $C_1\cup\dots\cup C_n\in\mathcal{D}$ for every $n$. Now let $n\to\infty$ and use dominated convergence
({prf:ref}`thm-dominated-convergence`).
:::

:::{prf:corollary} Integrals over closed sets, compact sets, and boxes
:label: cor-determined-by-closed-or-compact-sets

Let $X$ be a Hausdorff space, let $\mu$ be a measure on the Borel sets of $X$, and let $f\colon X\to\mathbb{K}$ be measurable.

1. If $f$ is integrable and $\int_Ff\,d\mu=0$ for every closed set $F$, or if $f$ is integrable and $\int_Uf\,d\mu=0$ for every open
   set $U$, then $f=0$ almost everywhere.
1. If $X$ is $\sigma$-compact, $f$ is locally integrable, and $\int_Kf\,d\mu=0$ for every compact set $K$, then $f=0$ almost
   everywhere.
1. If $X=\mathbb{R}^n$, $f$ is locally integrable, and $\int_Qf\,d\mu=0$ for every box $Q=(a_1,b_1]\times\dots\times(a_n,b_n]$ with
   $a_i<b_i$, then $f=0$ almost everywhere.
:::

:::{prf:proof}
(1) The closed sets form a $\pi$-system that contains $X$ and generates the Borel sets, and so do the open sets. The claim is
{prf:ref}`thm-functions-determined-by-integrals`(2) for $g=0$.

(2) Let $X$ be the union of the compact sets $K_1,K_2,\dots$. By {prf:ref}`prop-rules-for-locally-integrable-functions`(2) the
function $1_{K_n}f$ is integrable. For every closed set $F$ the set $F\cap K_n$ is compact, and so $\int_F1_{K_n}f\,d\mu=0$. By (1) we
have $f=0$ almost everywhere on $K_n$.

(3) Let $P=(-m,m]^n$ with $m\geq1$. The function $1_Pf$ is integrable by {prf:ref}`prop-rules-for-locally-integrable-functions`(2),
since $P$ is contained in a compact set. The boxes and the empty set form a $\pi$-system that generates the Borel sets of $\mathbb{R}^n$,
and $\mathbb{R}^n$ is a countable union of boxes. The intersection of a box with $P$ is empty or a box, so $\int_Q1_Pf\,d\mu=0$ for every
box $Q$. By {prf:ref}`thm-functions-determined-by-integrals`(2) we have $f=0$ almost everywhere on $P$.
:::

On an open subset of $\mathbb{R}^n$ with Lebesgue measure it is also enough to know the integrals of the products $f\varphi$ with smooth
functions $\varphi$ of compact support; this is {prf:ref}`lem-fundamental-lemma-calculus-variations`.

:::{prf:lemma} Functions on which all functionals vanish
:label: lem-vanishing-functionals

Let $(X,\mathcal{A},\mu)$ be a measure space, let $E$ be a normed space, and let $f\colon X\to E$ be a function for which there is a
separable set $T\subseteq E$ with $f(x)\in T$ for almost every $x$. This holds, for example, if $f$ is almost everywhere strongly
measurable. If $\varphi\circ f=0$ almost everywhere for every continuous linear functional $\varphi$ on $E$, then $f=0$ almost everywhere.
:::

:::{prf:proof}
The example is {prf:ref}`thm-strongly-measurable-separable-range`(2). We may assume that $E\neq0$. Let $\{y_1,y_2,\dots\}$ be a
countable subset of $E$ whose closure contains $T$. By {prf:ref}`cor-norming-functionals` there are continuous linear functionals
$\varphi_n$ of norm $1$ with $\varphi_n(y_n)=\|y_n\|$. For almost every $x$ we have $f(x)\in T$ and $\varphi_n(f(x))=0$ for every $n$. For
such $x$ and $\varepsilon>0$ let $n$ be such that $\|y_n-f(x)\|<\varepsilon$. Then

$$
\|y_n\|=\varphi_n(y_n)=\varphi_n(y_n-f(x))\leq\varepsilon,
$$

and $\|f(x)\|\leq\|y_n\|+\varepsilon\leq2\varepsilon$. So $f(x)=0$.
:::

A continuous linear functional can be interchanged with the Bochner integral ({prf:ref}`prop-bochner-integral-properties`). So by
the lemma, {prf:ref}`thm-functions-determined-by-integrals` and {prf:ref}`cor-determined-by-closed-or-compact-sets` hold also for
Bochner integrable functions with values in a Banach space, for $\sigma$-finite measures, apart from the statement on inequalities. The
lemma is false without the separable set $T$: for the first function in {prf:ref}`ex-weakly-not-strongly-measurable`, which has no
zeros, all compositions with continuous functionals are $0$ almost everywhere.

% history

{prf:ref}`thm-functions-determined-by-integrals` is given by Billingsley, for nonnegative and for integrable functions
(Theorem 16.10 of {cite}`Billingsley1995`). For Lebesgue measure on an interval, the case of intervals in
{prf:ref}`cor-determined-by-closed-or-compact-sets`(3) follows also from the theorem that an integrable function is almost everywhere
the derivative of its indefinite integral. The other results on this page are formulated as in Mathlib, for real and complex functions on
Hausdorff spaces.

% formalisation-note

The formalisation links on this page point to Mathlib, where functions with values in a normed space are considered. Locally integrable
functions are in `Mathlib/MeasureTheory/Function/LocallyIntegrable.lean` (by Floris van Doorn), and the functions with given
integrals in `Mathlib/MeasureTheory/Function/AEEqOfIntegral.lean` and
`Mathlib/MeasureTheory/Function/AEEqOfLIntegral.lean` (by Rémy Degenne).
