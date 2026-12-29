(sec-borel-and-analytic-classes-of-automorphisms)=
# Borel and analytic classes of automorphisms

The automorphisms of a standard probability space form a Polish space, and many properties of an automorphism, such as ergodicity, mixing,
and the value of its entropy, define Borel sets in this space. Each of these properties can be tested on countably many sets, by means of
the measures of the intersections of finitely many of their images under the iterates of the automorphism. For example, the rotation of the
circle by an irrational angle and the shift of the sequences of coin tosses are both ergodic, but only the second one is mixing. The entropy
of the rotation is $0$, and the entropy of the shift is $\log2$. A relation between two automorphisms, such as isomorphism, asks for the
existence of a map, and it defines an analytic set of pairs, which need not be a Borel set.

This page contains, as its main results, the theorem that the K-automorphisms form a Borel set, and that those of a given entropy do so as
well ({prf:ref}`thm-kolmogorov-automorphisms-form-a-borel-set`), and the theorem that the pairs of Kakutani equivalent ergodic automorphisms
form an analytic set ({prf:ref}`thm-kakutani-equivalence-is-analytic`).

It also contains the continuity of the iterates as functions of an automorphism and of a set
({prf:ref}`lem-iterates-of-automorphisms-and-sets`); the statements that the ergodic automorphisms and the weakly mixing ones form
$G_\delta$ sets and that the mixing ones form a Borel set ({prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set` and
{prf:ref}`prop-mixing-automorphisms-form-a-borel-set`); the statement that the entropy is a Borel function of the automorphism
({prf:ref}`prop-entropy-is-a-borel-function`), with examples which show that it is not semicontinuous
({prf:ref}`ex-entropy-is-not-semicontinuous`); the statement that isomorphism and the existence of a factor map are analytic relations
({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`); the continuity of the induced automorphism as a function of the automorphism and
of the set ({prf:ref}`lem-induced-maps-depend-borel-on-the-set`); the description of Kakutani equivalence by one nonsingular automorphism
({prf:ref}`lem-kakutani-equivalence-by-one-automorphism`); and a remark on complete analytic sets of pairs
({prf:ref}`rem-complete-analytic-sets-of-pairs`).

**Conventions.** The notation is that of [](#sec-automorphism-group-of-a-probability-space). A standard probability space $(X,\mu)$ is a
standard Borel space $X$ with a probability measure $\mu$ on its Borel sets, and points of positive measure are allowed. The space
$\mathrm{MALG}_\mu$ consists of the classes of the measurable sets, with the metric $d_\mu(A,B)=\mu(A\mathbin{\triangle}B)$, and we write
the same letter for a set and for its class. The elements of $\operatorname{Aut}(X,\mu)$ are classes of maps, and this group carries the
weak topology, for which it is a Polish group ({prf:ref}`thm-automorphism-group-is-polish`). For $T\in\operatorname{Aut}(X,\mu)$ and
$n\in\mathbb{Z}$ the set $T^n(A)$ is the class of the preimage of $A$ under $T^{-n}$. In particular $T^{-n}(A)$ is the class of the preimage
of $A$ under $T^n$.

Every element of $\operatorname{Aut}(X,\mu)$ is represented by a bijective map $X\to X$ that is measurable together with its inverse
({prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms`). We say that an automorphism is ergodic, weakly mixing, mixing, or a
K-automorphism if a map of this kind that represents it has the property, and its entropy $h_\mu(T)$ is that of such a map. Two maps that
represent the same automorphism are isomorphic modulo null sets ({prf:ref}`prop-conjugation-of-automorphisms`(2)), and so these notions do
not depend on the choice of the map ({prf:ref}`prop-ergodicity-under-isomorphism`,
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` and {prf:ref}`cor-factors-of-kolmogorov-automorphisms`(3)); the properties of
mixing speak only of the measures of finite intersections of sets $T^{-n}(A)$, and weak mixing does so by
{prf:ref}`thm-characterisations-of-weak-mixing`. A set $\mathcal{E}\subseteq\operatorname{Aut}(X,\mu)$ is *invariant under conjugation* if
$STS^{-1}\in\mathcal{E}$ for all $T\in\mathcal{E}$ and $S\in\operatorname{Aut}(X,\mu)$. An $F_\sigma$ set is a countable union of closed
sets, and an $F_{\sigma\delta}$ set is a countable intersection of $F_\sigma$ sets. In a metrizable space these are the classes
$\boldsymbol{\Sigma}^0_2$ and $\boldsymbol{\Pi}^0_3$ of {prf:ref}`def-borel-hierarchy`, and every $G_\delta$ set is an $F_{\sigma\delta}$
set. The indicator function of a set $A$ is $1_A$.

(sec-bca-iterates)=
## Iterates and finitely many sets

:::{prf:lemma} Iterates of automorphisms and sets
:label: lem-iterates-of-automorphisms-and-sets

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. For every $n\in\mathbb{Z}$ the map $\operatorname{Aut}(X,\mu)\times\mathrm{MALG}_\mu\to\mathrm{MALG}_\mu$, $(T,A)\mapsto T^n(A)$, is
   continuous.
1. For all $n_0,\dots,n_k\in\mathbb{Z}$ the function

   $$
     (T,A_0,\dots,A_k)\mapsto\mu\big(T^{n_0}(A_0)\cap\dots\cap T^{n_k}(A_k)\big)
   $$

   is continuous on $\operatorname{Aut}(X,\mu)\times\mathrm{MALG}_\mu^{k+1}$.
1. Let $S\in\operatorname{Iso}(X,Y)$ and $T\in\operatorname{Aut}(X,\mu)$. Then $(STS^{-1})^n(S(A))=S(T^n(A))$ for every $n\in\mathbb{Z}$ and
   every $A\in\mathrm{MALG}_\mu$, and

   $$
     \nu\Big(\bigcap_{i=0}^k(STS^{-1})^{n_i}(S(A_i))\Big)=\mu\Big(\bigcap_{i=0}^kT^{n_i}(A_i)\Big)
   $$

   for all $A_0,\dots,A_k\in\mathrm{MALG}_\mu$ and $n_0,\dots,n_k\in\mathbb{Z}$.
:::

:::{prf:proof}
(1) All spaces are metrizable ({prf:ref}`thm-automorphism-group-is-polish`), and we can work with sequences. Let $T_i\to T$ in
$\operatorname{Aut}(X,\mu)$ and $A_i\to A$ in $\mathrm{MALG}_\mu$. Since $T_i$ acts on $\mathrm{MALG}_\mu$ by an isometry,

$$
d_\mu\big(T_i(A_i),T(A)\big)\leq d_\mu(A_i,A)+d_\mu\big(T_i(A),T(A)\big)\to0 .
$$

This is the claim for $n=1$. The general case follows, because $T\mapsto T^n$ is a continuous map of the topological group
$\operatorname{Aut}(X,\mu)$ into itself.

(2) This follows from (1), since the intersection and the measure are continuous on $\mathrm{MALG}_\mu$
({prf:ref}`prop-properties-of-the-measure-algebra`(1)).

(3) We have $(STS^{-1})^n=ST^nS^{-1}$, and $(\eta\theta)(A)=\eta(\theta(A))$ for a composition of isomorphisms. This gives the first
equation. The second one follows, because $A\mapsto S(A)$ respects intersections and preserves the measure.
:::

In the following propositions $\mathcal{D}$ is a countable dense subset of $\mathrm{MALG}_\mu$. There is one, since $\mathrm{MALG}_\mu$ is
separable ({prf:ref}`prop-properties-of-the-measure-algebra`(1)).

(sec-bca-ergodic-and-mixing)=
## Ergodic automorphisms and mixing automorphisms

:::{prf:proposition} The ergodic automorphisms form a $G_\delta$ set
:label: prop-ergodic-automorphisms-form-a-gdelta-set

Let $(X,\mu)$ be a standard probability space, and let $\mathcal{D}$ be a countable dense subset of $\mathrm{MALG}_\mu$. For
$T\in\operatorname{Aut}(X,\mu)$, a measurable set $D$, and $n\geq1$ let

$$
s_n(T,D)=\Big\|\frac1n\sum_{k=0}^{n-1}1_{T^{-k}(D)}-\mu(D)\Big\|_{L^2(\mu)} .
$$

1. An automorphism $T$ is ergodic if and only if $\inf_{n\geq1}s_n(T,D)=0$ for every $D\in\mathcal{D}$.
1. The set $\operatorname{Erg}(X,\mu)$ of the ergodic automorphisms is a $G_\delta$ subset of $\operatorname{Aut}(X,\mu)$, and it is
   invariant under conjugation. So it is a Polish space.
:::

:::{prf:proof}
(1) If $T$ is ergodic, then $s_n(T,D)\to0$ for every measurable set $D$ by the mean ergodic theorem
({prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`(2)). Conversely, let the condition hold, and let $A$ be an almost invariant set, that
is, $T^{-1}(A)=A$ almost everywhere. We may replace $A$ by a Borel set that is equal to it almost everywhere. Let $\varepsilon>0$. There is
$D\in\mathcal{D}$ with $\mu(A\mathbin{\triangle}D)\leq\varepsilon^2$, and there is $n\geq1$ with $s_n(T,D)\leq\varepsilon$. We have
$1_A=1_{T^{-k}(A)}$ almost everywhere for every $k\in\mathbb{N}$, and hence

$$
\Big\|1_A-\frac1n\sum_{k=0}^{n-1}1_{T^{-k}(D)}\Big\|_2\leq\frac1n\sum_{k=0}^{n-1}\big\|1_{T^{-k}(A)}-1_{T^{-k}(D)}\big\|_2
=\mu(A\mathbin{\triangle}D)^{1/2}\leq\varepsilon .
$$

Moreover $|\mu(A)-\mu(D)|\leq\|1_A-1_D\|_2\leq\varepsilon$. So $\|1_A-\mu(A)\|_2\leq3\varepsilon$ for every $\varepsilon>0$. Hence $1_A$ is
equal to the constant $\mu(A)$ almost everywhere, and $\mu(A)$ is $0$ or $1$.

(2) The function $f=\frac1n\sum_{k<n}1_{T^{-k}(D)}$ has the integral $\mu(D)$, and so $\|f-\mu(D)\|_2^2=\|f\|_2^2-\mu(D)^2$, that is,

$$
s_n(T,D)^2=\frac1{n^2}\sum_{j=0}^{n-1}\sum_{k=0}^{n-1}\mu\big(T^{-j}(D)\cap T^{-k}(D)\big)-\mu(D)^2 .
$$

By {prf:ref}`lem-iterates-of-automorphisms-and-sets`(2) this is a continuous function of $T$. So for $D\in\mathcal{D}$ and $l\geq1$ the set
$\bigcup_{n\geq1}\{T:s_n(T,D)<\frac1l\}$ is open. By (1) $\operatorname{Erg}(X,\mu)$ is the intersection of these countably many open sets,
and it is Polish by {prf:ref}`thm-gdelta-polish`, since $\operatorname{Aut}(X,\mu)$ is Polish ({prf:ref}`thm-automorphism-group-is-polish`).
A countable dense set $\mathcal{D}$ exists by {prf:ref}`prop-properties-of-the-measure-algebra`(1). The set $\operatorname{Erg}(X,\mu)$ is
invariant under conjugation by {prf:ref}`prop-conjugation-of-automorphisms`(2) and {prf:ref}`prop-ergodicity-under-isomorphism`.
:::

A corresponding statement for the actions of a countable group, which are given by several automorphisms, is
{prf:ref}`prop-free-and-ergodic-actions-g-delta`(3). If $\mu$ has a point of positive measure, then an ergodic automorphism exists only if
$\mu$ is the uniform measure on a finite set ({prf:ref}`prop-ergodic-measures-with-atoms`(2)). So the statements of this page are of
interest mainly for atomless measures, but they hold in general.

:::{prf:proposition} Weakly mixing and mixing automorphisms
:label: prop-mixing-automorphisms-form-a-borel-set

Let $(X,\mu)$ be a standard probability space, let $\mathcal{D}$ be a countable dense subset of $\mathrm{MALG}_\mu$, and let
$T\in\operatorname{Aut}(X,\mu)$.

1. The automorphism $T$ is weakly mixing if and only if for every finite set $F\subseteq\mathcal{D}$ and every $l\geq1$ there is
   $n\in\mathbb{N}$ with

   $$
     \big|\mu\big(D\cap T^{-n}(E)\big)-\mu(D)\mu(E)\big|<\frac1l\qquad\text{for all }D,E\in F .
   $$

   The weakly mixing automorphisms form a $G_\delta$ subset of $\operatorname{Aut}(X,\mu)$.
1. Let $k\geq1$. The automorphism $T$ is mixing of order $k$ if and only if for all $D_0,\dots,D_k\in\mathcal{D}$ and every $l\geq1$ there
   is $N\in\mathbb{N}$ with

   $$
     \Big|\mu\big(D_0\cap T^{-n_1}(D_1)\cap\dots\cap T^{-n_k}(D_k)\big)-\prod_{i=0}^k\mu(D_i)\Big|\leq\frac1l
   $$

   for all natural numbers $n_1,\dots,n_k$ with $n_1\geq N$ and $n_{i+1}-n_i\geq N$ for $1\leq i<k$. The automorphisms that are mixing of
   order $k$ form an $F_{\sigma\delta}$ subset of $\operatorname{Aut}(X,\mu)$. In particular the mixing automorphisms form an
   $F_{\sigma\delta}$ set, and so do the automorphisms that are mixing of every order.
1. All these sets are Borel sets, and they are invariant under conjugation.
:::

:::{prf:proof}
We use that $|\prod_ia_i-\prod_ib_i|\leq\sum_i|a_i-b_i|$ for finitely many numbers $a_i,b_i\in[0,1]$, and that

$$
\Big|\mu\Big(\bigcap_iT^{-n_i}(A_i)\Big)-\mu\Big(\bigcap_iT^{-n_i}(D_i)\Big)\Big|\leq\sum_i\mu(A_i\mathbin{\triangle}D_i)
$$

for measurable sets $A_i$ and $D_i$, which follows from {prf:ref}`thm-metric-of-measurable-sets`(2).

(1) Let the additive monoid $\mathbb{N}$ act on $X$ by the iterates of a map that represents $T$. The action $n(x,y)=(T^n(x),T^n(y))$ on
$X\times X$ is the action by the iterates of $T\times T$. So $T$ is weakly mixing if and only if this action of $\mathbb{N}$ is
({prf:ref}`def-weakly-mixing-action` and {prf:ref}`thm-ergodic-maps-as-actions`). By {prf:ref}`thm-characterisations-of-weak-mixing`(b) this
means that for all measurable sets $A_1,\dots,A_r$ and every $\varepsilon>0$ there is $n\in\mathbb{N}$ with $|\mu(A_i\cap
T^{-n}(A_j))-\mu(A_i)\mu(A_j)|<\varepsilon$ for all $i,j$. This contains the condition in (1). Conversely, let the condition in (1) hold,
and let $A_1,\dots,A_r$ and $\varepsilon>0$ be given. We choose $D_i\in\mathcal{D}$ with
$\mu(A_i\mathbin{\triangle}D_i)\leq\frac\varepsilon8$ and $l\geq1$ with $\frac1l\leq\frac\varepsilon2$, and we take the number $n$ for the
set $F=\{D_1,\dots,D_r\}$. If we replace $A_i$ and $A_j$ by $D_i$ and $D_j$, each of the numbers $\mu(A_i\cap T^{-n}(A_j))$ and
$\mu(A_i)\mu(A_j)$ changes by at most $\frac\varepsilon4$. So the condition for $A_1,\dots,A_r$ and $\varepsilon$ holds with this $n$.

For given $F$, $l$, and $n$ the inequalities in (1) define an open set of automorphisms $T$
({prf:ref}`lem-iterates-of-automorphisms-and-sets`(2)). The union over $n$ is open, and there are only countably many pairs $(F,l)$. So the
weakly mixing automorphisms form a $G_\delta$ set.

(2) If $T$ is mixing of order $k$, then the condition holds by {prf:ref}`def-mixing-of-higher-order`. Conversely, let it hold, and let
$A_0,\dots,A_k$ be measurable sets and $\varepsilon>0$. We choose $D_i\in\mathcal{D}$ with
$\mu(A_i\mathbin{\triangle}D_i)\leq\frac\varepsilon{8(k+1)}$ and $l\geq1$ with $\frac1l\leq\frac\varepsilon2$, and we take $N$ for
$D_0,\dots,D_k$ and $l$. For all $n_1,\dots,n_k$ as in (2) the numbers $\mu(A_0\cap T^{-n_1}(A_1)\cap\dots\cap T^{-n_k}(A_k))$ and
$\prod_i\mu(A_i)$ differ by at most $\frac1l+2\cdot\frac\varepsilon8<\varepsilon$. So $T$ is mixing of order $k$.

For given $D_0,\dots,D_k$, $l$, and $N$ the condition on all the numbers $n_1,\dots,n_k$ defines an intersection of closed sets, which is
closed. The union over $N$ is an $F_\sigma$ set, and there are countably many choices of $D_0,\dots,D_k$ and $l$. So the automorphisms that
are mixing of order $k$ form an $F_{\sigma\delta}$ set. For $k=1$ these are the mixing automorphisms
({prf:ref}`prop-mixing-of-order-zero-and-one`). Every map that preserves $\mu$ is mixing of order $0$, and so the automorphisms that are
mixing of every order form the intersection of the sets for $k\geq1$, which is again an $F_{\sigma\delta}$ set.

(3) The sets are Borel sets by their form. Let $S\in\operatorname{Aut}(X,\mu)$. The set $\{S(D):D\in\mathcal{D}\}$ is countable and dense in
$\mathrm{MALG}_\mu$, since $S$ acts by an isometry of $\mathrm{MALG}_\mu$ onto itself. By
{prf:ref}`lem-iterates-of-automorphisms-and-sets`(3) the condition in (1), or in (2), holds for $T$ and the sets of $\mathcal{D}$ if and
only if it holds for $STS^{-1}$ and the sets $S(D)$. So the claim follows from (1) and (2), which are true for every countable dense set.
:::

A mixing automorphism is weakly mixing by {prf:ref}`thm-characterisations-of-weak-mixing`, and a weakly mixing one is ergodic
({prf:ref}`thm-weak-mixing-implies-ergodicity`). A K-automorphism is mixing of every order
({prf:ref}`thm-kolmogorov-automorphisms-are-mixing`). The rotations of the circle by an element of infinite order are ergodic and not weakly
mixing ({prf:ref}`ex-mixing-and-nonmixing-maps`(2) and {prf:ref}`ex-weakly-mixing-actions`(2)). The shift of the sequences of coin tosses is
a K-automorphism ({prf:ref}`thm-bernoulli-shifts-are-kolmogorov`).

(sec-bca-entropy)=
## The entropy

The classes of the atoms of a finite partition of $X$ that is indexed by $\{1,\dots,k\}$ form a $k$-tuple $\xi=(A_1,\dots,A_k)$ in
$\mathrm{MALG}_\mu$ with $A_i\cap A_j=\emptyset$ for $i\neq j$ and $A_1\cup\dots\cup A_k=X$. Conversely, let such a tuple be given. If
representatives of $A_1,\dots,A_k$ are chosen, then the sets $A_i\setminus(A_1\cup\dots\cup A_{i-1})$ with $i<k$ and the complement of their
union form a partition that represents $\xi$.

:::{prf:proposition} The entropy is a Borel function
:label: prop-entropy-is-a-borel-function

Let $(X,\mu)$ be a standard probability space.

1. For $k\geq1$ let $\mathcal{P}_k(X,\mu)$ be the set of the $k$-tuples $\xi=(A_1,\dots,A_k)$ in $\mathrm{MALG}_\mu$ with $A_i\cap
   A_j=\emptyset$ for $i\neq j$ and $A_1\cup\dots\cup A_k=X$, that is, of the classes of the partitions of $X$ with $k$ atoms. This set is
   closed in $\mathrm{MALG}_\mu^k$. The numbers $H_\mu(\xi^T_n)$ and $h_\mu(T,\xi)$ of {prf:ref}`def-entropy-with-respect-to-a-partition`
   are the same for all partitions that represent $\xi$ and all maps that represent $T$. On
   $\operatorname{Aut}(X,\mu)\times\mathcal{P}_k(X,\mu)$ the function $(T,\xi)\mapsto H_\mu(\xi^T_n)$ is continuous for every $n\geq1$, and
   the function $(T,\xi)\mapsto h_\mu(T,\xi)$ is upper semicontinuous.
1. The set $\{T\in\operatorname{Aut}(X,\mu):h_\mu(T)\leq c\}$ is a $G_\delta$ set for every $c\in[0,\infty)$.
1. The function $h_\mu\colon\operatorname{Aut}(X,\mu)\to[0,\infty]$ is a Borel function, and it is invariant under conjugation. For every
   $a\in[0,\infty]$ the set $\{T:h_\mu(T)=a\}$ is an $F_{\sigma\delta}$ set, and for $a=0$ it is a $G_\delta$ set.
:::

:::{prf:proof}
(1) The conditions $\mu(A_i\cap A_j)=0$ and $\mu(X\setminus(A_1\cup\dots\cup A_k))=0$ define closed sets by
{prf:ref}`prop-properties-of-the-measure-algebra`(1). For $\xi=(A_1,\dots,A_k)\in\mathcal{P}_k(X,\mu)$ and $n\geq1$ we have

$$
H_\mu(\xi^T_n)=\sum\varphi\big(\mu\big(A_{i_0}\cap T^{-1}(A_{i_1})\cap\dots\cap T^{-(n-1)}(A_{i_{n-1}})\big)\big)
$$

with the continuous function $\varphi(t)=-t\log t$ ({prf:ref}`lem-entropy-function`(1)), where the sum runs over the finitely many tuples
$(i_0,\dots,i_{n-1})$ in $\{1,\dots,k\}^n$. So it depends only on the classes of $T$ and of the atoms of $\xi$, and it is a continuous
function of $(T,\xi)$ by {prf:ref}`lem-iterates-of-automorphisms-and-sets`(2). For $b\in\mathbb{R}$ the set of the pairs with
$h_\mu(T,\xi)<b$ is the union over $n\geq1$ of the open sets given by $\frac1nH_\mu(\xi^T_n)<b$. So $h_\mu(T,\xi)$ is upper semicontinuous.

(2) Let $B_1,B_2,\dots$ be Borel sets that generate the Borel sets of $X$ ({prf:ref}`prop-countably-generated`(3)), and let $\xi_j$ be the
finite partition $x\mapsto(1_{B_1}(x),\dots,1_{B_j}(x))$. Then $\xi_1\leq\xi_2\leq\cdots$, and

$$
h_\mu(T)=\sup_{j\geq1}h_\mu(T,\xi_j)
$$

for every $T$ by {prf:ref}`cor-entropy-along-increasing-partitions`. So $h_\mu(T)\leq c$ holds if and only if $h_\mu(T,\xi_j)<c+\frac1l$ for
all $j,l\geq1$. By (1) each of these conditions defines an open set.

(3) By (2) the sets $\{h_\mu>c\}$ with $0\leq c<\infty$ are $F_\sigma$ sets. The intervals $(c,\infty]$ with $0\leq c<\infty$ generate the
Borel sets of $[0,\infty]$, and so $h_\mu$ is a Borel function. For $0<a\leq\infty$ the set $\{h_\mu\geq a\}$ is the intersection of the
sets $\{h_\mu>c\}$ for the rational numbers $c$ with $0\leq c<a$, and so it is an $F_{\sigma\delta}$ set. For $a<\infty$ the $G_\delta$ set
$\{h_\mu\leq a\}$ is an $F_{\sigma\delta}$ set as well. So $\{h_\mu=a\}$ is an $F_{\sigma\delta}$ set for $0<a\leq\infty$, and
$\{h_\mu=0\}=\{h_\mu\leq0\}$ is a $G_\delta$ set. The entropy is invariant under conjugation by
{prf:ref}`prop-conjugation-of-automorphisms`(2) and {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`.
:::

For a fixed partition the entropy $h_\mu(T,\xi)$ is upper semicontinuous in $T$, and $h_\mu(T)$ is a supremum of such functions. The
following examples show that the supremum is in general neither upper nor lower semicontinuous.

:::{prf:example} The entropy is not semicontinuous
:label: ex-entropy-is-not-semicontinuous

1. Let $X=\{0,1\}^{\mathbb{Z}}$, let $\mu$ be the product measure for which every coordinate is uniformly distributed, and let $\sigma$ be
   the shift $\sigma(x)_k=x_{k+1}$. For $n\geq1$ let

   $$
     T_n(x)_k=\begin{cases}x_{k+1}&\text{if }-n\leq k<n,\\ x_{-n}&\text{if }k=n,\\ x_k&\text{if }|k|>n .\end{cases}
   $$

   Then $T_n\to\sigma$ in $\operatorname{Aut}(X,\mu)$, and $h_\mu(T_n)=0$ for every $n$, but $h_\mu(\sigma)=\log2$. So $h_\mu$ is not lower
   semicontinuous.
1. Let $Y=[0,1]^{\mathbb{Z}}$ with the product $\nu$ of copies of Lebesgue measure $\lambda$ on $[0,1]$, let $\sigma$ be the shift
   $\sigma(y)_k=y_{k+1}$ of $Y$, and let $X=Y\times[0,1]$ with $\mu=\nu\otimes\lambda$. For $n\geq1$ let

   $$
     R_n(y,t)=\begin{cases}(\sigma(y),t)&\text{if }t\leq\frac1n,\\ (y,t)&\text{if }t>\frac1n .\end{cases}
   $$

   Then $(R_n)$ converges to the identity in $\operatorname{Aut}(X,\mu)$, and $h_\mu(R_n)=\infty$ for every $n$, but the identity has the
   entropy $0$. So $h_\mu$ is not upper semicontinuous.
:::

:::{prf:proof}
(1) The map $T_n$ permutes the coordinates by a permutation of $\mathbb{Z}$ that consists of one cycle of the length $2n+1$. So it is
bijective with a measurable inverse, it preserves $\mu$ ({prf:ref}`prop-reindexing-and-product-measures`), and $T_n^{2n+1}$ is the identity.
Hence $h_\mu(T_n)=0$ by {prf:ref}`cor-measure-entropy-of-periodic-maps`. The sets $C_k=\{x:x_k=1\}$ with $k\in\mathbb{Z}$ generate the Borel
sets of $X$, and $T_n^{-1}(C_k)=\{x:x_{k+1}=1\}=\sigma^{-1}(C_k)$ for all $n>|k|$. So $T_n\to\sigma$ by
{prf:ref}`prop-convergence-of-automorphisms`(c). We have $h_\mu(\sigma)=\log2$ by {prf:ref}`thm-entropy-of-bernoulli-shifts`.

(2) The shift of $Y$ is bijective with a measurable inverse and preserves $\nu$ ({prf:ref}`prop-reindexing-and-product-measures`). For a
Borel set $C\subseteq X$ and $t\in[0,1]$ the sections of $C$ and of $R_n^{-1}(C)$ at $t$ have the same measure $\nu$, and so $R_n$ preserves
$\mu$ ({prf:ref}`thm-product-measure`(4)). It is bijective with a measurable inverse, and it maps $E_n=Y\times[0,\frac1n]$ onto itself.
Outside $E_n$ it is the identity, and so $\mu(R_n^{-1}(C)\mathbin{\triangle}C)\leq\mu(E_n)=\frac1n$. By
{prf:ref}`prop-convergence-of-automorphisms`(c) $(R_n)$ converges to the identity, which has the entropy $0$ by
{prf:ref}`cor-measure-entropy-of-periodic-maps`.

Let $m\geq1$, let $I_1,\dots,I_m$ be a partition of $[0,1]$ into intervals of the length $\frac1m$, and let $\xi$ be the partition of $X$
into $X\setminus E_n$ and the sets $\{(y,t)\in E_n:y_0\in I_i\}$ with $1\leq i\leq m$. For $(y,t)\in E_n$ and $k\in\mathbb{N}$ the first
component of $R_n^k(y,t)$ has the coordinate $y_k$ at $0$. So for $r\geq1$ the atoms of $\xi^{R_n}_r$ that are contained in $E_n$ and not
empty are the $m^r$ sets of the points $(y,t)\in E_n$ with $y_k\in I_{i_k}$ for $0\leq k<r$, and each of them has the measure
$\frac1nm^{-r}$. Hence

$$
\frac1rH_\mu(\xi^{R_n}_r)\geq\frac1r\cdot m^r\cdot\frac1{n\,m^r}\log(n\,m^r)\geq\frac1n\log m .
$$

So $h_\mu(R_n)\geq h_\mu(R_n,\xi)\geq\frac1n\log m$ for every $m$, and $h_\mu(R_n)=\infty$.
:::

(sec-bca-kolmogorov)=
## K-automorphisms

The K-automorphisms are defined by the existence of a $\sigma$-algebra ({prf:ref}`def-kolmogorov-automorphism`), and by the Rokhlin–Sinai
theorem they are the automorphisms for which every set $A$ with $0<\mu(A)<1$ gives a partition of positive entropy
({prf:ref}`thm-kolmogorov-automorphisms-and-the-pinsker-sigma-algebra`). The first description suggests an analytic set, the second one a
coanalytic set, and a set with both properties is a Borel set by Souslin's theorem ({prf:ref}`thm-souslin`). The proof below is more direct.
It uses a third description, in which the quantifiers run through countable sets.

:::{prf:theorem} The K-automorphisms form a Borel set
:label: thm-kolmogorov-automorphisms-form-a-borel-set

Let $(X,\mu)$ be a standard probability space. Let $B_1,B_2,\dots$ be Borel sets that generate the $\sigma$-algebra of the Borel sets of
$X$, let $\xi_j$ be the finite partition $x\mapsto(1_{B_1}(x),\dots,1_{B_j}(x))$, and let $\mathcal{D}$ be a countable dense subset of
$\mathrm{MALG}_\mu$.

1. An automorphism $T\in\operatorname{Aut}(X,\mu)$ is a K-automorphism if and only if for all $j,l\geq1$ and every $D\in\mathcal{D}$ there
   is $m\in\mathbb{N}$ such that for every $r\geq1$

   $$
     \sum_Z\big|\mu\big(D\cap T^{-m}(Z)\big)-\mu(D)\mu(Z)\big|\leq\frac1l,
   $$

   where $Z$ runs through the atoms of the iterated partition $(\xi_j)^T_r$.
1. The set of the K-automorphisms is an $F_{\sigma\delta}$ subset of $\operatorname{Aut}(X,\mu)$. In particular it is a Borel set. It is
   invariant under conjugation.
1. For every $a\in[0,\infty]$ the set of the K-automorphisms $T$ with $h_\mu(T)=a$ is an $F_{\sigma\delta}$ subset of
   $\operatorname{Aut}(X,\mu)$. In particular it is a Borel set. It is invariant under conjugation.
:::

:::{prf:proof}
(1) We represent $T$ by a bijective map with a measurable inverse ({prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms`). The
measure $\mu$ is separable, since the Borel sets of $X$ are countably generated ({prf:ref}`prop-countably-generated`(3) and
{prf:ref}`prop-separable-measure-criterion`(1)). The finite partitions $\xi_1\leq\xi_2\leq\cdots$ generate the Borel sets of $X$. The atoms
of $T^{-m}((\xi_j)^T_r)$ are the sets $T^{-m}(Z)$, and $\mu(T^{-m}(Z))=\mu(Z)$. For $r=0$ the partition is trivial, and the sum is $0$. So
the claim is the equivalence of (a) and (e) in {prf:ref}`thm-kolmogorov-property-on-finite-partitions`, in which the infimum over $m$ is $0$
if and only if for every $l\geq1$ there is $m$ with a supremum of at most $\frac1l$.

(2) Let $j$, $l$, $D$, $m$, and $r$ be given. The atoms of $(\xi_j)^T_r$ are the sets $A_{i_0}\cap T^{-1}(A_{i_1})\cap\dots\cap
T^{-(r-1)}(A_{i_{r-1}})$, where $A_{i_0},\dots,A_{i_{r-1}}$ are atoms of $\xi_j$. So the sum in (1) has finitely many terms, and by
{prf:ref}`lem-iterates-of-automorphisms-and-sets`(2) every term is a continuous function of $T$. The inequality in (1) therefore defines a
closed set of automorphisms $T$. The intersection over $r\geq1$ is closed, the union over $m$ is an $F_\sigma$ set, and there are countably
many triples $(j,l,D)$. So the K-automorphisms form an $F_{\sigma\delta}$ set. It is invariant under conjugation by
{prf:ref}`prop-conjugation-of-automorphisms`(2) and {prf:ref}`cor-factors-of-kolmogorov-automorphisms`(3).

(3) This follows from (2) and {prf:ref}`prop-entropy-is-a-borel-function`(3), since the intersection of two $F_{\sigma\delta}$ sets is an
$F_{\sigma\delta}$ set.
:::

If there is a measurable set $A$ with $0<\mu(A)<1$, then every K-automorphism has positive entropy
({prf:ref}`cor-factors-of-kolmogorov-automorphisms`(1)), and the set in (3) is empty for $a=0$.

(sec-bca-isomorphism)=
## Isomorphism and factors

We now turn to relations between two automorphisms. By {prf:ref}`prop-conjugation-of-automorphisms`(2) the automorphisms
$T\in\operatorname{Aut}(X,\mu)$ and $S\in\operatorname{Aut}(Y,\nu)$ are isomorphic modulo null sets if and only if $S=RTR^{-1}$ for some
$R\in\operatorname{Iso}(X,Y)$. The automorphism $S$ is a factor of $T$ if and only if $\varphi T=S\varphi$ for some $\varphi$ in the space
$M(X,Y)$ of the classes of the measure-preserving maps from $X$ to $Y$ ({prf:ref}`prop-space-of-measure-preserving-maps`).

:::{prf:proposition} Isomorphism of automorphisms is an analytic relation
:label: prop-isomorphism-of-automorphisms-is-analytic

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. The set of the pairs $(T,S)\in\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(Y,\nu)$ for which $T$ and $S$ are isomorphic modulo null
   sets is analytic.
1. The set of the pairs $(T,S)$ for which $S$ is a factor of $T$ is analytic, and so is the set of the pairs for which each of $T$ and $S$
   is a factor of the other.
1. For every $T\in\operatorname{Aut}(X,\mu)$ the set of the $S\in\operatorname{Aut}(Y,\nu)$ that are isomorphic to $T$ modulo null sets is a
   Borel set.
1. Let $\mathcal{C}\subseteq\operatorname{Aut}(X,\mu)$ and $\mathcal{C}'\subseteq\operatorname{Aut}(Y,\nu)$ be Borel sets. Then the
   intersections of the sets in (1) and (2) with $\mathcal{C}\times\mathcal{C}'$ are analytic.
:::

:::{prf:proof}
(1) If $\operatorname{Iso}(X,Y)$ is empty, then the set is empty. Otherwise $\operatorname{Iso}(X,Y)$ is a Polish space, and the maps
$(T,R)\mapsto RT$ and $(S,R)\mapsto SR$ into $\operatorname{Iso}(X,Y)$ are continuous ({prf:ref}`thm-automorphism-group-is-polish`). So the
set of the triples $(T,S,R)$ with $RT=SR$ is closed in
$\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(Y,\nu)\times\operatorname{Iso}(X,Y)$. Its projection to the pairs $(T,S)$ is the set in
(1) ({prf:ref}`prop-conjugation-of-automorphisms`(2)), and it is analytic by {prf:ref}`prop-analytic-projections`.

(2) By {prf:ref}`prop-space-of-measure-preserving-maps` the space $M(X,Y)$ is Polish, the composition of measure-preserving maps is
continuous, and $\operatorname{Aut}(X,\mu)$ and $\operatorname{Aut}(Y,\nu)$ are subspaces of $M(X,X)$ and $M(Y,Y)$. So the triples
$(T,S,\varphi)$ with $\varphi T=S\varphi$ form a closed subset of $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(Y,\nu)\times M(X,Y)$,
and the first set in (2) is its projection. The second set is the intersection of the first one with the set of the pairs $(T,S)$ for which
$T$ is a factor of $S$. This set is analytic for the same reason, and the intersection of two analytic sets is analytic
({prf:ref}`prop-analytic-closure`).

(3) If no automorphism of $(Y,\nu)$ is isomorphic to $T$, then the set is empty. Suppose that $S_0\in\operatorname{Aut}(Y,\nu)$ is
isomorphic to $T$. Isomorphism modulo null sets is an equivalence relation
({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`), and so the set in question consists of the automorphisms of
$(Y,\nu)$ that are isomorphic to $S_0$. This is the orbit of $S_0$ under the action of the Polish group $\operatorname{Aut}(Y,\nu)$ on
itself by conjugation ({prf:ref}`prop-conjugation-of-automorphisms`(3)). The orbits of a Borel action of a Polish group are Borel sets
({prf:ref}`thm-miller`).

(4) The set $\mathcal{C}\times\mathcal{C}'$ is a Borel set. Borel sets are analytic, and so is the intersection of two analytic sets
({prf:ref}`prop-analytic-closure`).
:::

Items (1) and (2) are the case of the group $\mathbb{Z}$ in {prf:ref}`prop-conjugacy-is-analytic`, since an action of $\mathbb{Z}$ is given
by one automorphism. Two automorphisms each of which is a factor of the other are called weakly isomorphic
({prf:ref}`def-weak-isomorphism`). So by (2) weak isomorphism is an
analytic relation as well. Item (4) applies to the ergodic automorphisms, the weakly mixing ones, the mixing ones, the K-automorphisms, and
the K-automorphisms of a given entropy.

(sec-bca-kakutani)=
## Induced automorphisms and Kakutani equivalence

The map $T_A$ that an automorphism $T$ induces on a set $A$ is defined on all of $X$ ({prf:ref}`def-return-time-and-induced-map`), but
outside $A$ it need not be injective. In order to obtain an automorphism of $X$ we replace it by the identity there.

:::{prf:lemma} Induced automorphisms depend continuously on the set
:label: lem-induced-maps-depend-borel-on-the-set

Let $(X,\mu)$ be a standard probability space. For a bijective map $T\colon X\to X$ that is measurable together with its inverse and
preserves $\mu$, and for a measurable set $A\subseteq X$, let $\widehat T_A\colon X\to X$ be the map with

$$
\widehat T_A(x)=T_A(x)\quad\text{if }x\in A,\qquad\widehat T_A(x)=x\quad\text{if }x\notin A .
$$

1. The map $\widehat T_A$ represents an element of $\operatorname{Aut}(X,\mu)$, which depends only on the classes of $T$ and of $A$. Its
   inverse is given by $\widehat{(T^{-1})}_A$. For every measurable set $B$ we have, in $\mathrm{MALG}_\mu$,

   $$
     \widehat T_A^{-1}(B)=(B\setminus A)\cup\bigcup_{n\geq1}\Big(A\cap T^{-n}(A\cap B)\setminus\bigcup_{k=1}^{n-1}T^{-k}(A)\Big).
   $$
1. The map $\operatorname{Aut}(X,\mu)\times\mathrm{MALG}_\mu\to\operatorname{Aut}(X,\mu)$, $(T,A)\mapsto\widehat T_A$, is continuous.
:::

:::{prf:proof}
(1) Let $\tau_A$ be the return time to $A$ under $T$. The maps $T$ and $T^{-1}$ preserve a finite measure, and so they are conservative
({prf:ref}`thm-finite-invariant-measures-are-conservative`(2)), and almost every point of $A$ returns to $A$ under each of them
({prf:ref}`thm-induced-maps-of-conservative-maps`(1)). The map $\widehat T_A$ is measurable by
{prf:ref}`prop-measurability-of-return-times`. Let $x\in A$ with $n=\tau_A(x)<\infty$, and let $y=T^n(x)$. Then $y\in A$, the points
$T^{-i}(y)=T^{n-i}(x)$ with $1\leq i<n$ are not in $A$, and $T^{-n}(y)=x$ is in $A$. So $n$ is the return time of $y$ to $A$ under $T^{-1}$,
and $\widehat{(T^{-1})}_A(\widehat T_A(x))=x$. We can exchange $T$ and $T^{-1}$. So the maps $\widehat T_A$ and $\widehat{(T^{-1})}_A$ are
inverse to each other almost everywhere. For a measurable set $B$ we have

$$
\widehat T_A^{-1}(B)=(B\setminus A)\cup\big(A\cap T_A^{-1}(B)\big),
$$

and $\mu(A\cap T_A^{-1}(B))=\mu(A\cap B)$, because $T_A$ preserves $\mu|_A$ ({prf:ref}`cor-induced-maps-for-finite-measures`). So $\widehat
T_A$ preserves $\mu$, and it represents an element of $\operatorname{Aut}(X,\mu)$ with the stated inverse. A point $x\in A$ satisfies
$\tau_A(x)=n$ if and only if $T^n(x)\in A$ and $T^k(x)\notin A$ for $1\leq k<n$, and then $T_A(x)=T^n(x)$. Since $\tau_A$ is finite almost
everywhere on $A$, this gives the formula. Its right-hand side depends only on the classes of $T$, $A$, and $B$. An element of
$\operatorname{Aut}(X,\mu)$ is determined by the preimages of all measurable sets, for example by the metric in
{prf:ref}`thm-automorphism-group-is-polish`(1). So the class of $\widehat T_A$ depends only on the classes of $T$ and of $A$.

(2) For $n\geq1$, $T\in\operatorname{Aut}(X,\mu)$, and $A\in\mathrm{MALG}_\mu$ let

$$
P_n(T,A)=A\cap T^{-n}(A)\setminus\bigcup_{k=1}^{n-1}T^{-k}(A)
$$

be the class of $\{x\in A:\tau_A(x)=n\}$. These sets are disjoint for different $n$, and $\sum_{n\geq1}\mu(P_n(T,A))=\mu(A)$. Let $T_i\to T$
in $\operatorname{Aut}(X,\mu)$ and $A_i\to A$ in $\mathrm{MALG}_\mu$. Let $B$ be measurable, and let $\varepsilon>0$. We choose $N$ with
$\sum_{n\leq N}\mu(P_n(T,A))>\mu(A)-\varepsilon$. By {prf:ref}`lem-iterates-of-automorphisms-and-sets`(1) and
{prf:ref}`prop-properties-of-the-measure-algebra`(1) the sets $P_n(T,A)$ and

$$
E(T,A)=(B\setminus A)\cup\bigcup_{n=1}^N\big(P_n(T,A)\cap T^{-n}(B)\big)
$$

are continuous functions of $(T,A)$ with values in $\mathrm{MALG}_\mu$. So for all large $i$ we have $d_\mu(E(T_i,A_i),E(T,A))<\varepsilon$
and

$$
\sum_{n=1}^N\mu\big(P_n(T_i,A_i)\big)>\mu(A_i)-\varepsilon .
$$

By (1) the set $E(T,A)$ is contained in $\widehat T_A^{-1}(B)$, and the difference of the two sets is contained in the union of the sets
$P_n(T,A)$ with $n>N$, which has a measure less than $\varepsilon$. The same is true for $T_i$ and $A_i$ in the place of $T$ and $A$, if $i$
is large. We write $\theta=\widehat T_A$, and $\theta_i$ for the automorphism that $T_i$ and $A_i$ define in the same way. Then
$d_\mu(\theta_i^{-1}(B),\theta^{-1}(B))<3\varepsilon$ for all large $i$. Since $B$ and $\varepsilon$ are arbitrary, $\theta_i\to\theta$ by
{prf:ref}`prop-convergence-of-automorphisms`(c).
:::

Two ergodic automorphisms $T\in\operatorname{Aut}(X,\mu)$ and $S\in\operatorname{Aut}(Y,\nu)$ are called Kakutani equivalent if bijective
maps with measurable inverses that represent them are Kakutani equivalent in the sense of {prf:ref}`def-kakutani-equivalence`. The choice of
the maps does not matter. For the set $A=X$ the return time is $1$ at every point, and $T_X=T$. So isomorphic ergodic maps are Kakutani
equivalent, and Kakutani equivalence is an equivalence relation ({prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`). It also
follows that the relation between $T$ and $S$ does not change if $T$ or $S$ is replaced by an isomorphic automorphism.

The definition speaks of isomorphisms between subsets of the two spaces, which vary with the automorphisms. The next lemma replaces them by
elements of the Polish group $\operatorname{Aut}^{*}(X,\mu)$ of the nonsingular automorphisms.

:::{prf:lemma} Kakutani equivalence by one nonsingular automorphism
:label: lem-kakutani-equivalence-by-one-automorphism

Let $(X,\mu)$ be a standard probability space whose measure is atomless, and let $T,S\in\operatorname{Erg}(X,\mu)$. Then $T$ and $S$ are
Kakutani equivalent if and only if there are $A,B\in\mathrm{MALG}_\mu$ of positive measure and $\theta\in\operatorname{Aut}^{*}(X,\mu)$ with
the following properties:

- (i) $\theta(A)=B$;
- (ii) the derivative $r_\theta=d(\theta_{*}\mu)/d\mu$ is equal to $\mu(A)/\mu(B)$ almost everywhere on $B$;
- (iii) $\theta\widehat T_A=\widehat S_B\theta$, with the automorphisms of {prf:ref}`lem-induced-maps-depend-borel-on-the-set`.
:::

:::{prf:proof}
We represent $T$, $S$, and $\theta$ by bijective maps that are measurable together with their inverses
({prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms`). For a set $A$ of positive measure let $\mu^A$ be the probability measure
$\mu(A)^{-1}\mu_A$ on $A$. The induced map $T_A$ maps $A$ into $A$, and its restriction to $A$ preserves $\mu^A$
({prf:ref}`cor-induced-maps-for-finite-measures`).

Let $A$, $B$, and $\theta$ satisfy (i), (ii), and (iii). By (i) we have $\theta(x)\in B$ for almost every $x\in A$, and $\theta(x)\notin B$
for almost every $x\notin A$. We choose points $a_0\in A$ and $b_0\in B$. Let $\varphi\colon A\to B$ be the map with $\varphi(x)=\theta(x)$
if $\theta(x)\in B$ and $\varphi(x)=b_0$ otherwise, and let $\psi\colon B\to A$ be the map with $\psi(y)=\theta^{-1}(y)$ if
$\theta^{-1}(y)\in A$ and $\psi(y)=a_0$ otherwise. These maps are measurable, $\psi(\varphi(x))=x$ for almost every $x\in A$, and
$\varphi(\psi(y))=y$ for almost every $y\in B$. For a measurable set $C\subseteq B$ we have $\varphi^{-1}(C)=\theta^{-1}(C)$ up to a null
set, and by (ii)

$$
\mu\big(\theta^{-1}(C)\big)=\int_Cr_\theta\,d\mu=\frac{\mu(A)}{\mu(B)}\mu(C) .
$$

So $\varphi$ is measure-preserving for $\mu^A$ and $\mu^B$, and then so is $\psi$. Since $T_A(x)\in A$ for $x\in A$, condition (iii) gives

$$
\varphi(T_A(x))=\theta\big(\widehat T_A(x)\big)=\widehat S_B(\theta(x))=S_B(\varphi(x))
$$

for almost every $x\in A$. By {prf:ref}`thm-isomorphism-by-almost-inverse-maps` the restrictions of $T_A$ to $A$ and of $S_B$ to $B$ are
isomorphic modulo null sets for $\mu^A$ and $\mu^B$. So $T$ and $S$ are Kakutani equivalent.

Conversely, let $T$ and $S$ be Kakutani equivalent. There are measurable sets $A_1$ and $B_1$ of positive measure and an isomorphism modulo
null sets $\chi$ from the restriction of $T_{A_1}$ to $A_1$ to the restriction of $S_{B_1}$ to $B_1$, for $\mu^{A_1}$ and $\mu^{B_1}$. It is
a bijection from a conull subset $X_0$ of $A_1$ onto a conull subset of $B_1$. By {prf:ref}`thm-values-of-atomless-measures`(1) there is a
measurable set $A\subseteq X_0$ with $0<\mu(A)<\mu(A_1)$. Let $B=\chi(A)$. This is a measurable set, and $\mu(B)/\mu(B_1)=\mu(A)/\mu(A_1)$.
So $0<\mu(A)<1$ and $0<\mu(B)<1$.

We claim that $\chi(T_A(x))=S_B(\chi(x))$ for every $x\in A$. Let $T'=T_{A_1}$ and $S'=S_{B_1}$. The set $X_0$ is mapped into itself by
$T'$, and $\chi(T'(x))=S'(\chi(x))$ for $x\in X_0$. So for $x\in X_0$ and $n\in\mathbb{N}$ we have $\chi(T'^n(x))=S'^n(\chi(x))$, and
$T'^n(x)\in A$ if and only if $S'^n(\chi(x))\in B$, because $\chi$ is injective. Hence $\chi$ maps the point $T'_A(x)$ to $S'_B(\chi(x))$
for every $x\in A$. By {prf:ref}`prop-inducing-in-steps` we have $T'_A=T_A$ and $S'_B=S_B$.

The sets $X\setminus A$ and $X\setminus B$ have positive measure. With the measures $\mu^{X\setminus A}$ and $\mu^{X\setminus B}$ they are
standard probability spaces ({prf:ref}`cor-borel-subspace-standard`), and these measures are atomless. By
{prf:ref}`thm-atomless-measures-on-standard-borel-spaces` there is an isomorphism modulo null sets $\omega$ from the first space to the
second one. Let $\theta\colon X\to X$ be equal to $\chi$ on $A$, equal to $\omega$ on the conull subset of $X\setminus A$ on which $\omega$
is defined, and constant on the rest. In the same way $\chi^{-1}$ and $\omega^{-1}$ define a measurable map that is inverse to $\theta$
almost everywhere. The measure $\theta_{*}\mu$ has the density $\mu(A)/\mu(B)$ with respect to $\mu$ on $B$ and the density
$(1-\mu(A))/(1-\mu(B))$ on $X\setminus B$. So it has the same null sets as $\mu$, and $\theta$ is a nonsingular automorphism that satisfies
(i) and (ii). For $x\in A$ we have $T_A(x)\in A$, and hence $\theta(\widehat T_A(x))=\chi(T_A(x))=S_B(\chi(x))=\widehat S_B(\theta(x))$. For
almost every $x\in X\setminus A$ we have $\theta(x)\notin B$, and both $\theta(\widehat T_A(x))$ and $\widehat S_B(\theta(x))$ are equal to
$\theta(x)$. So (iii) holds.
:::

:::{prf:theorem} Kakutani equivalence is an analytic relation
:label: thm-kakutani-equivalence-is-analytic

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. The set of the pairs $(T,S)$ of Kakutani equivalent automorphisms $T\in\operatorname{Erg}(X,\mu)$ and $S\in\operatorname{Erg}(Y,\nu)$ is
   an analytic subset of $\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(Y,\nu)$ and of
   $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(Y,\nu)$.
1. Let $\mathcal{C}\subseteq\operatorname{Aut}(X,\mu)$ and $\mathcal{C}'\subseteq\operatorname{Aut}(Y,\nu)$ be Borel sets. Then the pairs of
   Kakutani equivalent ergodic automorphisms that belong to $\mathcal{C}\times\mathcal{C}'$ form an analytic set.
:::

:::{prf:proof}
Statement (2) follows from (1), since $\mathcal{C}\times\mathcal{C}'$ is a Borel set and the intersection of two analytic sets is analytic
({prf:ref}`prop-analytic-closure`). In (1) it is enough to show that the set $\mathcal{K}$ of these pairs is analytic in
$\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(Y,\nu)$, since then its preimage under the inclusion of
$\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(Y,\nu)$ is analytic too.

Let $\mu$ and $\nu$ be atomless. By {prf:ref}`thm-atomless-measures-on-standard-borel-spaces` there is $R\in\operatorname{Iso}(Y,X)$. The
map $S\mapsto RSR^{-1}$ is a homeomorphism from $\operatorname{Aut}(Y,\nu)$ onto $\operatorname{Aut}(X,\mu)$, and $RSR^{-1}$ is isomorphic
to $S$ ({prf:ref}`prop-conjugation-of-automorphisms`). It maps ergodic automorphisms to ergodic ones
({prf:ref}`prop-ergodicity-under-isomorphism`), and $T$ and $S$ are Kakutani equivalent if and only if $T$ and $RSR^{-1}$ are. So we may
assume that $(Y,\nu)=(X,\mu)$. Let $\mathcal{M}$ be the set of the $A\in\mathrm{MALG}_\mu$ with $\mu(A)>0$. It is open in
$\mathrm{MALG}_\mu$ ({prf:ref}`prop-properties-of-the-measure-algebra`(1)), and so it is a Polish space ({prf:ref}`thm-gdelta-polish`). The
group $\operatorname{Aut}^{*}(X,\mu)$ is a Polish group, and $\operatorname{Aut}(X,\mu)$ is a topological subgroup
({prf:ref}`thm-nonsingular-automorphism-group-is-polish`). In the Polish space

$$
\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)\times\mathcal{M}\times\mathcal{M}\times\operatorname{Aut}^{*}(X,\mu)
$$

let $\mathcal{F}$ be the set of the $(T,S,A,B,\theta)$ that satisfy the conditions (i), (ii), and (iii) of
{prf:ref}`lem-kakutani-equivalence-by-one-automorphism`. We show that each condition defines a closed set.

For (i) this holds because $(\theta,A)\mapsto\theta(A)$ is continuous ({prf:ref}`thm-nonsingular-automorphism-group-is-polish`(2)).
Condition (ii) is the equation

$$
r_\theta1_B=\frac{\mu(A)}{\mu(B)}1_B
$$

in $L^1(\mu)$. The right-hand side is a continuous function of $(A,B)$ with values in $L^1(\mu)$. The map $\theta\mapsto r_\theta$ is
continuous ({prf:ref}`thm-nonsingular-automorphism-group-is-polish`(2)), and if $\theta_i\to\theta$ and $B_i\to B$, then

$$
\|r_{\theta_i}1_{B_i}-r_\theta1_B\|_1\leq\|r_{\theta_i}-r_\theta\|_1+\int_{B_i\mathbin{\triangle}B}r_\theta\,d\mu .
$$

The integral is the value of the finite measure $\theta_{*}\mu\ll\mu$ at $B_i\mathbin{\triangle}B$, and it tends to $0$ with
$\mu(B_i\mathbin{\triangle}B)$ ({prf:ref}`prop-absolute-continuity`(4)). So the left-hand side of the equation is continuous as well. For
(iii) the maps $(T,A)\mapsto\widehat T_A$ and $(S,B)\mapsto\widehat S_B$ are continuous
({prf:ref}`lem-induced-maps-depend-borel-on-the-set`(2)), and so is the multiplication of $\operatorname{Aut}^{*}(X,\mu)$.

So $\mathcal{F}$ is closed, and its projection to the pairs $(T,S)$ is analytic ({prf:ref}`prop-analytic-projections`). By
{prf:ref}`lem-kakutani-equivalence-by-one-automorphism` the set $\mathcal{K}$ is the intersection of this projection with the $G_\delta$ set
$\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(X,\mu)$, and so it is analytic.

It remains the case that one of the measures has an atom. It has then a point of positive measure ({prf:ref}`prop-countably-generated` and
{prf:ref}`prop-atoms-of-measures`(3)). By symmetry let $\mu(\{x\})>0$. If $\operatorname{Erg}(X,\mu)$ is empty, then so is $\mathcal{K}$.
Otherwise $\mu$ is concentrated on a finite set by {prf:ref}`prop-ergodic-measures-with-atoms`(2). If there is $y\in Y$ with $\nu(\{y\})>0$,
then for all $T\in\operatorname{Erg}(X,\mu)$ and $S\in\operatorname{Erg}(Y,\nu)$ the maps that they induce on $\{x\}$ and on $\{y\}$ are the
identity maps of these sets, and so they are isomorphic. Then $\mathcal{K}=\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(Y,\nu)$, which
is a $G_\delta$ set. Suppose that $\nu$ is atomless. A measurable set $A\subseteq X$ of positive measure contains a point of positive
measure. An isomorphism modulo null sets maps such a point to a point of positive measure, and no measurable subset of $Y$ has one. So no
two automorphisms are Kakutani equivalent, and $\mathcal{K}$ is empty.
:::

(sec-bca-complete)=
## Complete analytic sets of pairs

:::{prf:remark} Complete analytic sets of pairs
:label: rem-complete-analytic-sets-of-pairs

Let $(X,\mu)$ be a standard probability space whose measure is atomless. Let $\mathcal{R}$ be one of the following two sets: the set of the
pairs $(T,S)$ of ergodic automorphisms of $(X,\mu)$ that are isomorphic modulo null sets, or the set of the pairs of Kakutani equivalent
ergodic automorphisms.

1. The set $\mathcal{R}$ is a complete analytic subset of the Polish space $\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(X,\mu)$, and
   so it is not a Borel set ({prf:ref}`thm-conjugacy-not-borel`(1) and {prf:ref}`rem-kakutani`). In {prf:ref}`def-complete-set` the
   reductions to a complete set are continuous maps, while many proofs give Borel maps. For analytic sets this makes no difference
   ({prf:ref}`thm-borel-maps-and-complete-analytic-sets`).
1. Let $\mathcal{C}\subseteq\operatorname{Erg}(X,\mu)$ be a Borel set. Then $\mathcal{R}\cap(\mathcal{C}\times\mathcal{C})$ is analytic, by
   {prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(4) and {prf:ref}`thm-kakutani-equivalence-is-analytic`(2). If there is a Borel
   map $f\colon\mathrm{Tr}_\infty\to\mathcal{C}\times\mathcal{C}$ on the space of the trees of unbounded height such that a tree $t$ has an
   infinite branch if and only if $f(t)\in\mathcal{R}$, then $\mathcal{R}\cap(\mathcal{C}\times\mathcal{C})$ is a
   $\boldsymbol{\Sigma}^1_1$-complete subset of $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$, and it is not a Borel set
   ({prf:ref}`cor-sets-to-which-ill-founded-trees-reduce`). So for a smaller class of automorphisms it is enough to find such a map, and the
   upper bound comes from the fact that the class is a Borel set.
1. For a given $T\in\operatorname{Erg}(X,\mu)$ the set of the automorphisms that are isomorphic to $T$ is a Borel set
   ({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(3)). So a set of pairs that is not a Borel set can have sections that are all
   Borel sets.
:::

% history

In the 1940s classes of automorphisms were compared by means of Baire category. Halmos showed in 1944 that the weakly mixing automorphisms
form a dense $G_\delta$ set {cite:p}`Halmos1944`, and Rokhlin showed in 1948 that the mixing ones form a meagre set {cite:p}`Rokhlin1948`.
This is reported in Halmos's lectures, which contain proofs of both theorems and add that the ergodic automorphisms form a dense $G_\delta$
set as well (pp. 77–80 of {cite}`Halmos1956`). The survey of Foreman and the monograph of Kechris also contain the statement on the ergodic
automorphisms (Corollary 25, p. 105 of {cite}`Foreman2000`), (Theorem 2.6, p. 9 of {cite}`Kechris2010`), and say that the mixing ones form a
set of the class $\boldsymbol{\Pi}^0_3$ (Theorem 30, p. 108 of {cite}`Foreman2000`), (p. 11 of {cite}`Kechris2010`). Not all classes of this
kind are Borel: the mildly mixing automorphisms, a class between the mixing and the weakly mixing ones, form a coanalytic set that is not a
Borel set (Theorem 2.7, p. 11 of {cite}`Kechris2010`).

The Borel structure was studied by Feldman in 1974, for the automorphisms of the unit interval with Lebesgue measure. The article shows that
every isomorphism class is a Borel set (Proposition 2.1, p. 384 of {cite}`Feldman1974`), that the entropy is a Borel function (Proposition
4.1, p. 388 of {cite}`Feldman1974`), that the ergodic automorphisms form a Borel set, by the mean ergodic theorem (Proposition 4.2, p. 389
of {cite}`Feldman1974`), and that the K-automorphisms do (Proposition 4.3, p. 389 of {cite}`Feldman1974`). The proof for the K-automorphisms
uses finite generators, and so it concerns the automorphisms of finite entropy. The article also shows that no sequence of Borel functions
with real values is a complete set of invariants for the isomorphism of the K-automorphisms, even of those of a given positive and finite
entropy (Theorem 5.1, p. 391 of {cite}`Feldman1974`). Foreman's survey of 2000 contains the statements on the entropy (Proposition 35, p.
111 of {cite}`Foreman2000`) and on the K-automorphisms, which are defined there by finite generators (Definition 42 and Proposition 43, p.
114 of {cite}`Foreman2000`).

The history of Kakutani equivalence is given on [](#sec-kakutani-towers). That the induced automorphism depends continuously on the
automorphism and on the set is stated in the monograph of Kechris (p. 12 of {cite}`Kechris2010`).

The isomorphism relation on the ergodic automorphisms is a complete analytic set by a theorem of Foreman, Rudolph, and Weiss (Corollary 8,
p. 1539 of {cite}`ForemanRudolphWeiss2011`). In their article the reductions between sets are Borel maps, and the map from the trees to the
ergodic automorphisms that they construct is continuous (pp. 1538–1539 of {cite}`ForemanRudolphWeiss2011`). Gerber and Kunde proved the same
for Kakutani equivalence (Theorem 20, p. 14 of {cite}`GerberKunde2021`), in an article that has appeared under a different title
{cite:p}`GerberKunde2025`. In an arXiv preprint of 2023 they treat the K-automorphisms: for isomorphism and for Kakutani equivalence the
pairs of K-automorphisms form complete analytic sets (Corollary A, p. 6 of {cite}`GerberKunde2023`). This preprint also contains a proof
that both relations are analytic on the ergodic automorphisms (Section 3.2, pp. 8–9 of {cite}`GerberKunde2023`). It normalises the sets of
positive measure by their distribution functions, in the place of the nonsingular automorphisms of
{prf:ref}`lem-kakutani-equivalence-by-one-automorphism`.

Two preprints of Lupini, which have not been refereed, use these facts. The preprint on K-automorphisms shows that the K-automorphisms, and
those of a given entropy, form Borel sets, without finite generators and for infinite entropy as well (Corollary 11 of
{cite}`LupiniKolmogorov2026`). The proof there combines an analytic and a coanalytic description by Souslin's theorem, and the test for
ergodicity of {prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set`(1) appears in it. The proof of
{prf:ref}`thm-kolmogorov-automorphisms-form-a-borel-set` uses the test by finite partitions instead, which also shows that the set is an
$F_{\sigma\delta}$ set. The preprint on real-analytic maps of the five-dimensional torus tests the K-property on finite grids. It follows
the preprint of Gerber and Kunde of 2023 in the proof that Kakutani equivalence is analytic, with a formula for the induced maps like that
of {prf:ref}`lem-induced-maps-depend-borel-on-the-set`(1) (Section 8 of {cite}`LupiniFiveTorus2026`).
