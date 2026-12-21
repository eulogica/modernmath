---
description: "The ideals of the corona and multiplier algebras of a separable C*-algebra without unit, tested on the blocks of an approximate unit, and the simple AF algebras with proper nonmeagre ideals."
---

(sec-corona-ideals)=
# Ideals of corona and multiplier algebras

Let $A$ be a separable C*-algebra without unit. The ideals of the corona algebra $M(A)/A$ correspond to the
ideals of the multiplier algebra $M(A)$ that contain $A$, and an ideal of this kind can be tested on the
blocks of an approximate unit $(e_n)$ of $A$: for which infinite sets of disjoint intervals does the strict
sum of the differences $e_m-e_n$ belong to the ideal? For $A=c_0$ this is the study of the ideals of subsets of
$\mathbb{N}$. Vignati and Yilmaz call an ideal nonmeagre if, for every sequence of disjoint intervals, the sum
over some infinite subsequence belongs to it. The Open Colouring Axiom and Martin's axiom for $\aleph_1$ imply
their noncommutative weak extension principle: every homomorphism between the corona algebras of separable
C*-algebras without unit is the sum of a part that is Borel and of a part with nonmeagre kernel
(Definition 2.10 and Theorem 3.1 of {cite}`VignatiYilmaz2026`). The results on nonmeagre ideals below need no
additional axiom.

The first two subsections treat the blocks and a sufficient condition for an ideal to be nonmeagre, that its
quotient has no uncountable family of orthogonal positive elements. It applies to the ideal of the elements
$x$ with $\sigma(\pi(x^*x))=0$, where $\pi\colon M(A)\to M(A)/A$ is the quotient map and $\sigma$ is a tracial
state of the corona algebra. The next three subsections determine the simple AF algebras whose multiplier
algebras have proper nonmeagre ideals, in terms of the traces of $A$ and of its scaled dimension group, and
[](#sec-nonmeagre-examples) contains examples. The results on nonmeagre ideals that are not attributed to other authors are
from a preprint of Lupini posted on Zenodo {cite}`LupiniNonmeagre2026`, which has not been refereed; they
answer a question of Vignati and Yilmaz (Question 4.13 of {cite}`VignatiYilmaz2026`).

The last two subsections are about the ideals $J$ of the corona algebra $Q$ of $A\otimes\mathcal{K}$ that are defined by the
tracial states of a simple unital AF algebra $A$ of infinite dimension. Every countable subset of $J$ has a
projection in $J$ as a unit, so on a countable set every multiplier of $J$ agrees with an element of $J$. The
algebra $Q$ is contained in $M(J)$, and under the Continuum Hypothesis it is different from $M(J)$. The results of
these subsections that are not attributed to other authors are from a second preprint of Lupini
{cite}`LupiniLocalUnits2026`, which has not been refereed either. As in
[](#sec-ideals), the ideals of C*-algebras are closed and two-sided. The set $\mathbb{N}$ is $\{1,2,\dots\}$.

(sec-strict-blocks)=
## Blocks of approximate units

:::{prf:lemma}
:label: lem-strict-blocks

Let $A$ be a separable C*-algebra without unit and $(e_n)_{n\geq1}$ an approximate unit of $A$ with
$e_{n+1}e_n=e_n$ for all $n$; put $e_n=0$ for $n\leq0$. Let $I_1,I_2,\dots$ be disjoint nonempty finite
intervals of $\mathbb{N}$ with $\min I_1<\min I_2<\cdots$, and let $b_j=e_{\max I_j}-e_{\min I_j-1}$.

1. For every $S\subseteq\mathbb{N}$ the sum $b_S=\sum_{j\in S}b_j$ converges in the strict topology of
   $M(A)$ to a positive element of norm at most $1$. The map $S\mapsto b_S$ is continuous from the product
   topology of $2^{\mathbb{N}}$ to the strict topology.
2. If $|j-k|\geq2$, then $b_jb_k=0$.
3. If $S$ and $T$ are sets of even numbers and $S\cap T$ is finite, then $b_Sb_T\in A$

Lemma 2.3 of {cite}`LupiniNonmeagre2026`.
:::

:::{prf:proof}
By induction, $e_me_n=e_n=e_ne_m$ for $m>n$. Since $(e_n)$ is increasing, the $b_j$ are positive, and a finite
sum of them is at most $e_m$ for some $m$, so it has norm at most $1$.

(1) Let $N\geq1$. If $j>N+1$, then $\min I_j-1\geq j-1>N$, so $b_je_N=e_Nb_j=0$. Hence a finite sum $x$ of
blocks $b_j$ with $j>N+1$ satisfies $\|xa\|\leq\|a-e_Na\|$ and $\|ax\|\leq\|a-ae_N\|$ for $a\in A$. So the
partial sums of $\sum_{j\in S}b_j$ are Cauchy in the strict topology, and they converge, because $M(A)$ is
strictly complete. The limit $b_S$ satisfies $\|b_Sa\|\leq\|a\|$ and $a^*b_Sa\geq0$ for all $a\in A$, so it is
positive and of norm at most $1$. If $S$ and $S'$ contain the same numbers $j\leq N+1$, then
$\|(b_S-b_{S'})a\|\leq2\|a-e_Na\|$ and $\|a(b_S-b_{S'})\|\leq2\|a-ae_N\|$, which gives the continuity.

(2) Let $j+2\leq k$. The interval $I_{j+1}$ lies between $I_j$ and $I_k$, so $\max I_j<\min I_k-1$. Therefore
$e_{\max I_j}$ and $e_{\min I_j-1}$ are not changed by multiplication with $e_{\max I_k}$ or $e_{\min I_k-1}$,
and $b_jb_k=0$.

(3) By (2), $b_Sb_j$ is $b_j^2$ for $j\in S\cap T$ and $0$ for $j\in T\setminus S$. For $a\in A$ the sums
$\sum_{j\in T,\,j\leq m}b_ja$ converge to $b_Ta$ in norm, so $b_Sb_Ta=\sum_{j\in S\cap T}b_j^2a$. Hence
$b_Sb_T=\sum_{j\in S\cap T}b_j^2$ is in $A$.
:::

:::{prf:definition} Nonmeagre ideals
:label: def-nonmeagre-ideal

Let $A$ be a separable C*-algebra without unit. An approximate unit $(e_n)_{n\geq1}$ of $A$ is *good* if,
with $e_n=0$ for $n\leq0$,

1. $e_{n+1}e_n=e_n$ and $\|e_{n+1}-e_n\|=1$ for every $n$;
2. for every nonempty finite interval $I$ of $\mathbb{N}$ there is a positive element
   $h_I\leq e_{\max I+1}-e_{\min I-2}$ of norm at most $1$ such that
   $h_I(e_{\max I}-e_{\min I-1})=e_{\max I}-e_{\min I-1}$, and $h_Ih_J=0$ if $\max I+1<\min J$.

Every separable C*-algebra without unit has a good approximate unit. An ideal $\mathcal{I}$ of $M(A)$ that
contains $A$ is *nonmeagre* if for every good approximate unit $(e_n)$ of $A$ and every sequence $(I_j)$
of disjoint nonempty finite intervals of $\mathbb{N}$ there is an infinite set $L\subseteq\mathbb{N}$ with

$$
\sum_{j\in L}\bigl(e_{\max I_j}-e_{\min I_j-1}\bigr)\in\mathcal{I},
$$

where the sum converges strictly; otherwise it is *meagre*
(Definitions 2.7 and 2.8 of {cite}`VignatiYilmaz2026`). It is enough to check the condition for one good
approximate unit (Lemma 4.2 of {cite}`VignatiYilmaz2026`).
:::

For $A=c_0$, an ideal $\mathcal{I}$ of $M(A)=\ell^\infty$ that contains $c_0$ is nonmeagre if and only if the
family of the sets $S\subseteq\mathbb{N}$ whose characteristic function is in $\mathcal{I}$ is not meagre in
$2^{\mathbb{N}}$. This follows from {prf:ref}`thm-hereditary-nonmeagre` below, with the characteristic
functions of the sets $\{1,\dots,n\}$ as approximate unit.

:::{prf:theorem} Vignati–Yilmaz
:label: thm-no-nonmeagre-ideals

Let $A$ be a separable C*-algebra without unit. In each of the following cases $M(A)$ has no proper nonmeagre
ideal:

1. $A$ is stable, that is, $A\cong A\otimes\mathcal{K}$;
2. $A$ is simple and has continuous scale in the sense of Lin (Definition 2.5 of {cite}`Lin1991`), so that the
   corona algebra $M(A)/A$ is simple (Theorem 2.8 of {cite}`Lin1991`);
3. $A$ is a simple AF algebra with only finitely many extremal traces, that is, if $q$ is a nonzero projection of
   $A$, then the convex set of the homomorphisms $s\colon K_0(A)\to\mathbb{R}$ with $s(g)\geq0$ for $g\in K_0(A)_+$
   and $s([q])=1$ has only finitely many extreme points

Propositions 4.8 and 4.14 of {cite}`VignatiYilmaz2026`.
:::

:::{prf:theorem} Jalali-Naini, Talagrand
:label: thm-hereditary-nonmeagre

Let $\mathcal{J}$ be a family of subsets of $\mathbb{N}$ that contains every subset of each of its members.

1. The family $\mathcal{J}$ is not meagre in $2^{\mathbb{N}}$ if and only if for every sequence
   $(s_i)_{i\geq1}$ of disjoint finite subsets of $\mathbb{N}$ there is an infinite set $a\subseteq\mathbb{N}$ with
   $\bigcup_{i\in a}s_i\in\mathcal{J}$.
2. If moreover $\mathcal{J}$ contains all finite sets, is closed under finite unions and does not contain
   $\mathbb{N}$, then $\mathcal{J}$ has the Baire property if and only if it is meagre

Theorem 3.10.1(a) and Corollary 3.10.2 of {cite}`Farah2000`. Farah attributes the second statement to
Jalali-Naini and Talagrand, whose proofs he follows for the first.
:::

:::{prf:theorem} Lupini
:label: thm-nonmeagre-not-analytic

Let $A$ be a separable C*-algebra without unit and $\mathcal{I}$ a proper nonmeagre ideal of $M(A)$. The closed
unit ball of $M(A)$ is a Polish space in the strict topology, and the closed unit ball of $\mathcal{I}$ is
neither an analytic nor a coanalytic subset of it (Corollary 5.2 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
Let $(a_n)$ be a dense sequence in $A$. On the unit ball of $M(A)$ the strict topology is given by the
seminorms $x\mapsto\|xa_n\|+\|a_nx\|$, so it is metrizable, and complete for the corresponding metric, because
$M(A)$ is strictly complete and the unit ball is strictly closed. If $(e_n)$ is an approximate unit of $A$,
then $e_nxe_n\to x$ strictly for $x\in M(A)$, so the unit ball of $A$, which is separable in norm, is strictly
dense in that of $M(A)$.

Let $(e_n)$ be a good approximate unit and $b_S=\sum_{n\in S}(e_n-e_{n-1})$ for $S\subseteq\mathbb{N}$, as in
{prf:ref}`lem-strict-blocks` with $I_n=\{n\}$. Let $\mathcal{J}$ be the family of the sets $S$ with
$b_S\in\mathcal{I}$. Since $0\leq b_T\leq b_S$ for $T\subseteq S$, $b_{S\cup T}\leq b_S+b_T$, and ideals are
hereditary ({prf:ref}`thm-ideals-hereditary`), $\mathcal{J}$ contains the subsets of its members and is
closed under finite unions. It contains the finite sets because $A\subseteq\mathcal{I}$, and not
$\mathbb{N}$, because $b_{\mathbb{N}}=1$.

Let $(s_i)$ be a sequence of disjoint finite subsets of $\mathbb{N}$. If infinitely many of them are empty,
the union of these is in $\mathcal{J}$. Otherwise there is a subsequence $(s_{i_k})_{k\geq1}$ of nonempty sets
with $\max s_{i_k}<\min s_{i_{k+1}}$ for all $k$. Let $I_k$ be the interval from $\min s_{i_k}$ to
$\max s_{i_k}$. As $\mathcal{I}$ is nonmeagre, there is an infinite set $L$ such that $\bigcup_{k\in L}I_k$ is
in $\mathcal{J}$, and then so is $\bigcup_{k\in L}s_{i_k}$. By {prf:ref}`thm-hereditary-nonmeagre`,
$\mathcal{J}$ is not meagre and does not have the Baire property. Since $S\mapsto b_S$ is continuous,
$\mathcal{J}$ is the preimage of the unit ball of $\mathcal{I}$ under a continuous map from $2^{\mathbb{N}}$.
If this ball were analytic or coanalytic, then $\mathcal{J}$ would be so too, and it would have the Baire
property.
:::

Vignati and Yilmaz gave this argument for ideals that are Borel in the strict topology
(Remark 4.12 of {cite}`VignatiYilmaz2026`), and indicated that it applies to analytic ones
(p. 219 of {cite}`VignatiYilmaz2026`).

(sec-few-orthogonal)=
## Countable families of orthogonal elements

:::{prf:definition} Few orthogonal positive elements
:label: def-few-orthogonal

A C*-algebra $B$ has *few orthogonal positive elements* if every family of nonzero positive elements
of $B$ with $xy=0$ for any two distinct members $x$ and $y$ is countable
(Definition 2.11 of {cite}`EagleVignati2015`). Eagle and Vignati attribute the condition to Masumoto, who states it
for orthogonal hereditary C*-subalgebras and calls it the strong countable chain condition
(Remark 2.12 of {cite}`EagleVignati2015`).
:::

:::{prf:lemma}
:label: lem-faithful-state-few-orthogonal

If a C*-algebra $B$ has a state $\rho$ that is *faithful*, that is, $\rho(x)>0$ for every nonzero
$x\geq0$, then $B$ has few orthogonal positive elements (proof of Corollary 2.5 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
Let $(x_i)$ be a family of nonzero positive elements with $x_ix_j=0$ for $i\neq j$; we may assume that
$\|x_i\|=1$. The sum of finitely many of them has norm $1$, as they are orthogonal. So for $m\geq1$ there are at
most $m$ indices with $\rho(x_i)\geq1/m$. Since $\rho(x_i)>0$ for all $i$, the family is countable.
:::

:::{prf:theorem} Lupini
:label: thm-few-orthogonal-nonmeagre

Let $A$ be a separable C*-algebra without unit and $\mathcal{I}$ an ideal of $M(A)$ that contains $A$. If
$M(A)/\mathcal{I}$ has few orthogonal positive elements, for instance if it has a faithful state, then
$\mathcal{I}$ is nonmeagre (Theorem 2.4 and Corollary 2.5 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
Let $(e_n)$ be a good approximate unit and $(I_j)$ a sequence of disjoint nonempty finite intervals. After a
permutation of the sequence we may assume that $\min I_1<\min I_2<\cdots$; let $b_S$ be as in
{prf:ref}`lem-strict-blocks`. There is an uncountable family $\mathcal{A}$ of infinite sets of even numbers
such that any two of its members have finite intersection: identify the even numbers with the finite sequences
of zeros and ones, and take for each infinite sequence the set of its initial segments. Let
$\pi\colon M(A)\to M(A)/\mathcal{I}$ be the quotient map. If $S$ and $T$ are distinct members of $\mathcal{A}$,
then $b_Sb_T\in A\subseteq\mathcal{I}$, so $\pi(b_S)\pi(b_T)=0$. If $\pi(b_S)\neq0$ for every
$S\in\mathcal{A}$, then these elements would be different for different $S$, since $\pi(b_S)^2\neq0$, and they
would form an uncountable family of orthogonal positive elements. Hence $b_S\in\mathcal{I}$ for some
$S\in\mathcal{A}$, and $\mathcal{I}$ is nonmeagre. If $M(A)/\mathcal{I}$ has a faithful state, then
{prf:ref}`lem-faithful-state-few-orthogonal` applies.
:::

For ideals of subsets of $\mathbb{N}$ this is the known fact that an ideal $\mathcal{J}$ is nonmeagre if every
family of sets outside $\mathcal{J}$ with finite pairwise intersections is countable
(Lemma 3.3.2(c) of {cite}`Farah2000`). It does not suffice to count orthogonal ideals of the quotient: the Calkin
algebra is simple, but the ideal $\mathcal{K}$ of $B(H)=M(\mathcal{K})$ is meagre by
{prf:ref}`thm-no-nonmeagre-ideals`(1).

:::{prf:theorem} Lupini
:label: thm-trace-null-ideals

Let $A$ be a separable C*-algebra without unit, $\pi\colon M(A)\to M(A)/A$ the quotient map and $\sigma$ a
tracial state of the corona algebra $M(A)/A$. Then

$$
\mathcal{I}_\sigma=\{x\in M(A) : \sigma(\pi(x^*x))=0\}
$$

is a proper nonmeagre ideal of $M(A)$ that contains $A$ (Theorem 1.1 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
Let $\varphi=\sigma\circ\pi$, a tracial state of $M(A)$ that vanishes on $A$. By the Cauchy–Schwarz inequality
$x\mapsto\varphi(x^*x)^{1/2}$ is a seminorm, so $\mathcal{I}_\sigma$ is a closed subspace. If $x\in M(A)$ and
$a\in M(A)$, then $\varphi(x^*a^*ax)\leq\|a\|^2\varphi(x^*x)$ and
$\varphi(a^*x^*xa)=\varphi(xaa^*x^*)\leq\|a\|^2\varphi(xx^*)=\|a\|^2\varphi(x^*x)$. So $\mathcal{I}_\sigma$ is
an ideal; it contains $A$, and it does not contain $1$. By the Cauchy–Schwarz inequality $\varphi$ vanishes on
$\mathcal{I}_\sigma$, so it induces a state of $M(A)/\mathcal{I}_\sigma$, which is faithful by the definition
of $\mathcal{I}_\sigma$. Now {prf:ref}`thm-few-orthogonal-nonmeagre` applies.
:::

That the elements $x$ with $\varphi(x^*x)=0$ form an ideal, for a tracial state $\varphi$, is standard
(16.2 of {cite}`Goodearl1996`). The ideals $\mathcal{I}_\sigma$ are different from those defined by the finiteness of a
trace. Let $A$ be a separable C*-algebra without unit and $\tau$ a lower semicontinuous trace on $A$ that is finite
on a dense subset of $A_+$. It extends to a trace on $M(A)$ by $\tau(x)=\sup\{\tau(y) : y\in A,\ 0\leq y\leq x\}$
for $x\geq0$, and the closure of $\{x\in M(A) : \tau(x^*x)<\infty\}$ is an ideal that is either meagre or equal to
$M(A)$ (Lemma 4.10 of {cite}`VignatiYilmaz2026`). The trace $\sigma\circ\pi$, however, is finite everywhere, and
$\mathcal{I}_\sigma$ consists of the $x$ for which it is zero at $x^*x$.

(sec-corona-traces)=
## Traces on the corona algebra

:::{prf:definition} The space of tracial states
:label: def-trace-space

For a C*-algebra $A$ let $T(A)$ be the set of its tracial states, with the weak* topology.
:::

If $A$ has a unit, then $T(A)$ is compact; in general the weak* closure of $T(A)$ can contain
functionals of norm less than $1$. The empty set is compact.

:::{prf:lemma}
:label: lem-trace-extension-multipliers

Let $A$ be a C*-algebra and $\tau$ a positive linear functional on $A$ with $\tau(xy)=\tau(yx)$ for all
$x,y\in A$. There is a positive linear functional $\tau'$ on $M(A)$ that extends $\tau$ and satisfies
$\tau'(xy)=\tau'(yx)$ for all $x,y\in M(A)$, $\tau'(1)=\|\tau\|$ and

$$
\tau'(x)=\sup\{\tau(y) : y\in A,\ 0\leq y\leq x\}\qquad(x\in M(A),\ x\geq0).
$$

If $\rho$ is a positive linear functional on $M(A)$ that extends $\tau$, then $\tau'(x)\leq\rho(x)$ for all
$x\geq0$ (13.2 of {cite}`Goodearl1996`).
:::

:::{prf:proof}
In the universal representation $A\subseteq M(A)\subseteq A''$ there is a vector $\xi$ with
$\tau(a)=\langle a\xi,\xi\rangle$ for $a\in A$ ({prf:ref}`rem-universal-representation`). Let
$\tau'(x)=\langle x\xi,\xi\rangle$ for $x\in M(A)$, and let $(u_\lambda)$ be an approximate unit of $A$, which
converges strongly to $1$. For $x,y\in M(A)$ the elements $xu_\lambda$ and $u_\lambda y$ are in $A$, so

$$
\langle xu_\lambda^2y\,\xi,\xi\rangle=\tau(xu_\lambda\cdot u_\lambda y)=\tau(u_\lambda y\cdot xu_\lambda)
=\langle yxu_\lambda\xi,u_\lambda\xi\rangle,
$$

and in the limit $\tau'(xy)=\tau'(yx)$. If $x\geq0$ in $M(A)$, then $\tau(y)\leq\tau'(x)$ for $y\in A$ with
$0\leq y\leq x$, and the elements $y_\lambda=x^{1/2}u_\lambda x^{1/2}$ are of this kind, with
$\tau(y_\lambda)=\langle u_\lambda x^{1/2}\xi,x^{1/2}\xi\rangle\to\tau'(x)$. This proves the formula. For $x=1$
it gives $\tau'(1)\geq\sup_\lambda\tau(u_\lambda)=\|\tau\|$ ({prf:ref}`lem-positive-continuous`) and
$\tau'(1)\leq\|\tau\|$. Finally $\rho(x)\geq\rho(y)=\tau(y)$ whenever $0\leq y\leq x$ and $y\in A$.
:::

:::{prf:theorem} Lupini
:label: thm-noncompact-traces

Let $A$ be a C*-algebra without unit. If $T(A)$ is not weak* compact, then the corona algebra $M(A)/A$ has a
tracial state. If moreover $A$ is separable, then $M(A)$ has a proper nonmeagre ideal
(Lemma 3.1 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
Suppose that $M(A)/A$ has no tracial state. Let $\rho$ be a tracial state of $M(A)$ and $\tau$ its restriction to
$A$. By {prf:ref}`lem-trace-extension-multipliers`, $\rho-\tau'$ is a positive functional, it vanishes on $A$,
and $(\rho-\tau')(xy)=(\rho-\tau')(yx)$ for all $x$ and $y$. If it were not zero, a multiple of it would induce
a tracial state of $M(A)/A$. So $\rho=\tau'$ and $\|\tau\|=\tau'(1)=1$. Hence the restriction to $A$ maps
$T(M(A))$ into $T(A)$. It is continuous, and it is onto, because $\tau'\in T(M(A))$ for $\tau\in T(A)$. Since
$M(A)$ has a unit, $T(M(A))$ is a weak* closed subset of the unit ball of the dual of $M(A)$, so it is compact,
and so is $T(A)$. The last statement follows from {prf:ref}`thm-trace-null-ideals`.
:::

The argument is that of Elliott and Handelman (proof of Theorem 3.1 of {cite}`ElliottHandelman1989`) and of Goodearl
(13.7 of {cite}`Goodearl1996`); compare Lemma 2.9 and Theorem 2.15 of {cite}`NgRobin2022`.

:::{prf:example}
:label: ex-corona-without-trace

In {prf:ref}`thm-noncompact-traces` it is not enough that $A$ has a tracial state. Let
$A=\mathcal{K}(\ell^2)\oplus\mathbb{C}$. A tracial state takes the same value on all projections of rank one,
and this value is $0$, since the sum of $n$ orthogonal ones has norm $1$. So $T(A)$ consists of the functional
$(k,z)\mapsto z$. The corona algebra $M(A)/A\cong B(\ell^2)/\mathcal{K}(\ell^2)$ has no tracial state: there
are isometries $v$ and $w$ in $B(\ell^2)$ with $vv^*+ww^*=1$, and a tracial state would take the value $1$ on
each of $vv^*$ and $ww^*$ (Section 3 of {cite}`LupiniNonmeagre2026`).
:::

(sec-af-scale)=
## The scale of a simple AF algebra

:::{prf:definition} The scale function
:label: def-af-scale-function

Let $A$ be a simple AF algebra without unit and $q$ a nonzero projection of $A$. Let $S$ be the set of the
group homomorphisms $s\colon K_0(A)\to\mathbb{R}$ with $s(g)\geq0$ for $g\in K_0(A)_+$ and $s([q])=1$, with the
topology of pointwise convergence. The *scale function* of $A$ with respect to $q$ is

$$
d\colon S\to(0,\infty],\qquad d(s)=\sup\{s(g) : g\in\Gamma(A)\},
$$

where $\Gamma(A)$ is the set of the classes of the projections of $A$, and $F=\{s\in S : d(s)<\infty\}$ is its
*finite part*.
:::

:::{prf:lemma}
:label: lem-af-scale-function

In the situation of {prf:ref}`def-af-scale-function`:

1. $S$ is a compact convex metrizable space. If $g\in K_0(A)_+$ is not zero, then $s(g)>0$ for all $s\in S$.
2. If $(u_n)$ is an increasing approximate unit of $A$ that consists of projections, then every projection
   of $A$ is equivalent to a subprojection of some $u_n$, and $d(s)=\sup_ns([u_n])$. The function $d$ is affine
   and lower semicontinuous, $d\geq1$, and $F$ is a convex set and a face of $S$.
3. For $s\in F$ there is exactly one positive linear functional $\tau_s$ on $A$ with
   $\tau_s(xy)=\tau_s(yx)$ for all $x$ and $y$ and $\tau_s(p)=s([p])$ for every projection $p$ of $A$. Its norm
   is $d(s)$, and $\tau_s(q)=1$. Every positive linear functional $\rho\neq0$ on $A$ with
   $\rho(xy)=\rho(yx)$ for all $x$ and $y$ is equal to $\rho(q)\tau_s$ for exactly one $s\in F$, and $\rho(q)>0$

Section 4.1 of {cite}`LupiniNonmeagre2026`; compare Theorem 12.3 and 14.5 of {cite}`Goodearl1996`.
:::

:::{prf:proof}
(1) Since $A$ is simple, the class of every nonzero projection of $A$ is an order unit of $K_0(A)$
(Lemma 14.4 of {cite}`Goodearl1996`). Every $g\in K_0(A)_+$ is a sum of classes of projections of $A$, because a projection
in a matrix algebra over $A$ is equivalent to one over a finite-dimensional C*-subalgebra of $A$, and this one is
equivalent to a direct sum of minimal projections of the subalgebra. So for every $g\in K_0(A)$ there is $m$ with $-m[q]\leq g\leq m[q]$, and
$s(g)\in[-m,m]$ for all $s\in S$. Hence $S$ is a closed subset of a product of compact intervals indexed by the
countable set $K_0(A)$. If $g\in K_0(A)_+$ is not zero, then $[q]\leq mg$ for some $m$, so $s(g)\geq1/m$.

(2) Let $p$ be a projection of $A$. For large $n$ the element $u_npu_n$ is so close to $p$ that its spectrum
does not contain $1/2$, and that its spectral projection for $(1/2,\infty)$ is at distance less than $1$ from
$p$. This projection is in $u_nAu_n$, and it is equivalent to $p$ by {prf:ref}`lem-close-projections`. So
$s([p])\leq s([u_n])$, and the formula for $d$ follows. The functions $s\mapsto s([u_n])$ are continuous and
affine and increase to $d$, so $d$ is affine and lower semicontinuous; $d\geq s([q])=1$. If $0<t<1$, then
$d(ts+(1-t)s')=t\,d(s)+(1-t)\,d(s')$ is finite if and only if $d(s)$ and $d(s')$ are.

(3) Let $A$ be the closure of the union of finite-dimensional C*-subalgebras $A_1\subseteq A_2\subseteq\cdots$,
and let $u_n$ be the unit of $A_n$; then $(u_n)$ is as in (2). The algebra $A_n$ is a direct sum of matrix
algebras. Let $t_n$ be the sum of the usual traces of the summands, multiplied by the values of $s$ at the
classes of their minimal projections. This is the only positive linear functional on $A_n$ with
$t_n(xy)=t_n(yx)$ for all $x$ and $y$ and $t_n(p)=s([p])$ for the projections $p$ of $A_n$. So $t_{n+1}$ extends
$t_n$, and $\|t_n\|=t_n(u_n)=s([u_n])\leq d(s)$. Therefore the $t_n$ extend to a positive linear functional
$\tau_s$ on $A$ with $\tau_s(xy)=\tau_s(yx)$ and norm $\sup_ns([u_n])=d(s)$. Every projection $p$ of $A$ is
equivalent to a projection of some $A_n$, because it is close to one, so $\tau_s(p)=s([p])$. The functional
$\tau_s$ is unique, since the projections of the algebras $A_n$ span their union.

Let $\rho$ be as in the last statement. The set $\{x\in A : \rho(x^*x)=0\}$ is an ideal different from $A$, so
it is $0$ and $\rho(q)>0$. Applied to the diagonal entries of projections of matrix algebras over $A$, $\rho$
defines a homomorphism $K_0(A)\to\mathbb{R}$ that is not negative on $K_0(A)_+$. Its multiple $s$ with $s([q])=1$ is in
$S$, $d(s)\leq\|\rho\|/\rho(q)$, and $\rho=\rho(q)\tau_s$ by uniqueness. Conversely, $\rho=c\,\tau_{s'}$ implies
that $c=\rho(q)$ and that $s'$ agrees with $s$ on the classes of the projections of $A$, which generate $K_0(A)$ by the
proof of (1).
:::

:::{prf:theorem} Goodearl–Handelman, Goodearl
:label: thm-af-trace-compactness

Let $A$ be a simple AF algebra without unit and $S$, $d$ and $F$ as in {prf:ref}`def-af-scale-function`.
Then $T(A)$ is weak* compact if and only if the restriction of $d$ to $F$ is continuous
(Theorem 14.6(a) of {cite}`Goodearl1996`). In this case $F$ is closed in $S$ and $d$ is bounded on $F$
(Lemma 3.6 of {cite}`GoodearlHandelman1982`).
:::

:::{prf:proof}
Let $T(A)$ be compact. By {prf:ref}`lem-af-scale-function`(3), every $\rho\in T(A)$ is $\tau_s/d(s)$ for
exactly one $s\in F$, where $d(s)=1/\rho(q)$, and every $s\in F$ occurs. The map $\rho\mapsto s$ is continuous,
because $s([p])=\rho(p)/\rho(q)$ for the projections $p$ of $A$ and their classes generate $K_0(A)$. So it is a
homeomorphism of the compact space $T(A)$ onto $F$. Hence $F$ is closed, and $d=1/\rho(q)$ is continuous and
bounded on $F$.

Conversely, let $d$ be continuous on $F$. We show first, with the argument of Goodearl and Handelman, that $d$
is bounded on $F$. If not, there are $s_0,s_1,\dots$ in $F$ with $d(s_n)\geq2^n$. Let
$\beta_n=2^{-n}/d(s_n)$ for $n\geq1$ and $\beta=\sum_{n\geq1}\beta_n$; then $0<\beta<1$. Let
$t=(1-\beta)s_0+\sum_{n\geq1}\beta_ns_n$, which is in $S$. Since $d$ is the supremum of an increasing sequence of
evaluations $s\mapsto s([u_m])$ with $[u_m]\in K_0(A)_+$,

$$
d(t)=(1-\beta)d(s_0)+\sum_{n\geq1}\beta_nd(s_n)=(1-\beta)d(s_0)+1,
$$

and $t\in F$. For $k\geq1$ let $\gamma_k=\sum_{n>k}\beta_n$, choose $m(k)$ with $\gamma_kd(s_{m(k)})\geq1$, and
let $t_k=(1-\beta)s_0+\sum_{n=1}^k\beta_ns_n+\gamma_ks_{m(k)}$. This is a point of $F$ with
$d(t_k)\geq(1-\beta)d(s_0)+(1-2^{-k})+1$. But $\gamma_k\to0$, so $t_k\to t$, and $d(t_k)$ does not converge to
$d(t)$, a contradiction.

So $d\leq c$ on $F$ for some $c$, and $F=\{s\in S : d(s)\leq c\}$ is closed, since $d$ is lower semicontinuous.
If $s_i\to s$ in $F$, then $\tau_{s_i}(p)\to\tau_s(p)$ for the projections $p$ of $A$, whose linear span is
dense in $A$, and $\|\tau_{s_i}\|\leq c$, so $\tau_{s_i}\to\tau_s$ in the weak* topology. Hence
$s\mapsto\tau_s/d(s)$ is a continuous map of the compact space $F$ onto $T(A)$.
:::

Goodearl's theorem is about quasitraces, which on AF algebras are traces (proof of Corollary 13.5 of {cite}`Goodearl1996`).
Goodearl and Handelman had proved an analogous equivalence for dimension groups
(Theorem 3.8 of {cite}`GoodearlHandelman1982`). Apart from the boundedness of $d$, the proof above follows
Lemma 4.1 of {cite}`LupiniNonmeagre2026`.

:::{prf:theorem} Elliott, Perera
:label: thm-multiplier-projections-af

For a C*-algebra $B$ let $V(B)$ be the set of the equivalence classes of projections in matrix algebras over $B$,
with the addition $[p]+[p']=[p\oplus p']$. Let $A$ be a simple AF algebra without unit that is not isomorphic to
$\mathcal{K}(\ell^2)$, and let $S$ and $d$ be as in {prf:ref}`def-af-scale-function`. Let $W$ be the set
of the affine lower semicontinuous functions $f\colon S\to(0,\infty]$ for which there are an integer $n\geq1$ and an
affine lower semicontinuous function $g\colon S\to(0,\infty]$ with $f+g=nd$. With the addition of functions and
with $([p]+f)(s)=s([p])+f(s)$, the disjoint union $V(A)\sqcup W$ is a commutative monoid. There is an
isomorphism of monoids

$$
V(M(A))\to V(A)\sqcup W
$$

that is the identity on $V(A)$ and maps the class of a projection $P$ in a matrix algebra $M_n(M(A))$, but not in
$M_n(A)$, to the function

$$
\widehat{P}(s)=\sup\{s([p]) : p\text{ a projection in }PM_n(A)P\}.
$$

In particular it maps $[1]$ to $d$. See Theorem 3.9 of {cite}`Perera2001` and p. 136 of {cite}`KucerovskyPerera2011`.
:::

Perera's theorem holds for a larger class of simple C*-algebras, defined by properties that the simple AF algebras
without unit have, except for $\mathcal{K}(\ell^2)$. It requires that $f$ and $g$ are suprema of increasing sequences of continuous affine
functions; here this holds for every affine lower semicontinuous function $S\to(0,\infty]$, because $V(A)$ is
countable (Lemma 3.7(3) of {cite}`Perera2001`). For simple AF algebras, Elliott had described the classes of the
projections in $M(A)\setminus A$ by such functions (p. 229 of {cite}`Elliott1987`).

(sec-nonmeagre-af)=
## Nonmeagre ideals for simple AF algebras

:::{prf:theorem} Lupini
:label: thm-full-subseries

Let $A$ be a simple AF algebra without unit such that $T(A)$ is weak* compact. There is a good approximate unit
$(e_j)_{j\geq1}$ of $A$ that consists of projections and has the following property: for every infinite set
$B\subseteq\mathbb{N}$ the projection

$$
P_B=\sum_{j\in B}(e_j-e_{j-1})
$$

of $M(A)$, where $e_0=0$ and the sum converges strictly, is not contained in any proper ideal of $M(A)$
(Theorem 4.2 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
An increasing approximate unit $(e_j)$ of projections with $e_j\neq e_{j+1}$ for all $j$ is good: for a finite
interval $I$ one can take $h_I=e_{\max I}-e_{\min I-1}$.

If $A\cong\mathcal{K}(\ell^2)$, let $e_j$ be the projection onto the span of the first $j$ vectors of the
standard basis. Then $P_B$ has infinite rank, so there is an isometry $v\in B(\ell^2)=M(A)$ with $vv^*=P_B$, and
$1=v^*P_Bv$ is in every ideal that contains $P_B$.

Suppose that $A$ is not isomorphic to $\mathcal{K}(\ell^2)$, and let $S$, $d$ and $F$ be as in
{prf:ref}`def-af-scale-function`. By {prf:ref}`thm-af-trace-compactness`, $F$ is closed and $d$ is
continuous on $F$. As $S$ is compact and metrizable, there are compact sets $C_1\subseteq C_2\subseteq\cdots$ with
union $S\setminus F$. Let $(u_n)$ be an increasing approximate unit of $A$ that consists of projections, with
$u_n\neq u_{n+1}$ for all $n$, and $u_0=0$. There are integers $0=n_0<n_1<n_2<\cdots$ with

$$
s([u_{n_j}])-s([u_{n_{j-1}}])>1\qquad(s\in C_j,\ j\geq1).
$$

Indeed, if $n_{j-1}$ has been chosen, the open sets $\{s : s([u_n])>s([u_{n_{j-1}}])+1\}$ increase with $n$, and
they cover $C_j$, because $s([u_n])\to d(s)=\infty$ for $s\in C_j$. Let $e_j=u_{n_j}$.

Let $B$ be infinite and $P=P_B$. The partial sums of the series are projections that form an approximate unit of
$PAP$. The element $P$ is not in $A$, because $(1-e_m)P\geq e_j-e_{j-1}$ for $j\in B$ with $j>m$, and so
$\|(1-e_m)P\|=1$ for all $m$. As in {prf:ref}`lem-af-scale-function`(2), every projection in $PAP$ is equivalent
to a subprojection of a partial sum. So the function $f=\widehat{P}$ of
{prf:ref}`thm-multiplier-projections-af` is

$$
f(s)=\sum_{j\in B}s([e_j-e_{j-1}]).
$$

If $s\in S\setminus F$, then $s\in C_j$ for all large $j$, and $f(s)=\infty$ by the choice of the $n_j$. The sum
of $f$ and of the corresponding function for $\mathbb{N}\setminus B$ is $d$. On $F$ both are finite and lower
semicontinuous and $d$ is continuous, so $f$ is continuous on $F$. Moreover $f$ is strictly positive, by
{prf:ref}`lem-af-scale-function`(1). Since $F$ is compact, there is an integer $k\geq1$ with $kf>d$ on $F$. Let

$$
h(s)=\begin{cases}kf(s)-d(s)&(s\in F),\\\infty&(s\notin F),\end{cases}\qquad
g(s)=\begin{cases}(k+1)d(s)-kf(s)&(s\in F),\\\infty&(s\notin F).\end{cases}
$$

Both functions are strictly positive; for $g$ this holds because $f\leq d$. They are lower semicontinuous, because
they are continuous on the closed set $F$, and affine, because $F$ is convex and a face of $S$. On $F$ and on its
complement one sees that

$$
h+g=kd,\qquad d+h=kf.
$$

By the first identity $h$ is in the set $W$ of {prf:ref}`thm-multiplier-projections-af`, so $h$ is the image of
the class of a projection $Q$ in a matrix algebra over $M(A)$. The second identity gives $[1]+[Q]=k[P]$ in
$V(M(A))$. Hence, in a matrix algebra over $M(A)$, the projection $1\oplus0$ is equivalent to a subprojection of
the direct sum of $k$ copies of $P$. The first column of a partial isometry that implements this consists of
elements $w_1,\dots,w_k$ of $M(A)$, and of zeros, with $Pw_i=w_i$ and $w_1^*w_1+\cdots+w_k^*w_k=1$. So $1=\sum_iw_i^*Pw_i$ is in every ideal
that contains $P$.
:::

:::{prf:theorem} Lupini
:label: thm-af-nonmeagre-ideals

For a simple AF algebra $A$ without unit the following conditions are equivalent, where $d$ is the scale function
of $A$ with respect to a nonzero projection of $A$ and $F$ its finite part:

1. $M(A)$ has a proper nonmeagre ideal;
2. the corona algebra $M(A)/A$ has a tracial state;
3. the space $T(A)$ of tracial states of $A$ is not weak* compact;
4. the restriction of $d$ to $F$ is not continuous

Theorem 1.2 and Lemma 4.1 of {cite}`LupiniNonmeagre2026`.
:::

:::{prf:proof}
By {prf:ref}`thm-af-trace-compactness`, (3) and (4) are equivalent. By {prf:ref}`thm-noncompact-traces`, (3)
implies (2), and by {prf:ref}`thm-trace-null-ideals`, (2) implies (1). If $T(A)$ is compact, take $(e_j)$ as in
{prf:ref}`thm-full-subseries` and the intervals $I_j=\{j\}$. No sum over an infinite set of these intervals
is in a proper ideal of $M(A)$, so no proper ideal is nonmeagre. Therefore (1) implies (3).
:::

:::{prf:remark}
:label: rem-corona-trace-criteria

The equivalence of (2) and (3) was known. Elliott and Handelman stated it for all separable AF algebras without
nonzero unital quotient, together with other conditions (Theorem 3.1 of {cite}`ElliottHandelman1989`). Goodearl
showed that a theorem used in their proof is not correct (13.7 of {cite}`Goodearl1996`); according to Kucerovsky and
Ng, who outline the changes, the equivalence of the nine conditions remains valid if the conditions (v) and (vi) are
omitted (Section 2 of {cite}`KucerovskyNg2007`). Ng and Robin give a counterexample to Lemma 2.9 of {cite}`ElliottHandelman1989`;
they note that most of the arguments and the main result of Elliott and Handelman are correct, and that the main argument
can be repaired (Section 3.4 of {cite}`NgRobin2022`). They also prove, for certain simple C*-algebras that absorb the
Jiang–Su algebra tensorially, that $T(A)$ is compact if and only if $M(A)/A$ has no tracial state, and if and only if
$M(A)/A$ is properly infinite; see Theorem 3.5 of {cite}`NgRobin2023`, and compare Theorem 2.15 of {cite}`NgRobin2022`.

If $d$ is finite and continuous on $S$, then $A$ has continuous scale and $M(A)/A$ is simple
(2.6 and Theorem 2.8 of {cite}`Lin1991`). In this case the conclusion of {prf:ref}`thm-full-subseries` holds for
every good approximate unit that consists of projections. The identity $d+h=kf$ in the proof of that theorem is an
instance of a criterion of Kaftal, Ng and Zhang for a projection to be in the ideal generated by another one
(Proposition 5.3 of {cite}`KaftalNgZhang2019`). For a class of simple C*-algebras that contains the simple AF algebras without
unit, Kucerovsky and Perera characterise the pure infiniteness of the corona algebra by a continuity property of the
scale, if the scale function is infinite at only finitely many extreme points (Theorem 3.4 of {cite}`KucerovskyPerera2011`).
:::

:::{prf:corollary} Lupini
:label: cor-bauer-scale

In the situation of {prf:ref}`def-af-scale-function`, suppose that the set $K$ of the extreme points of $S$ is
compact, and let $F_K=\{s\in K : d(s)<\infty\}$. Then $M(A)$ has no proper nonmeagre ideal if and only if $F_K$
is closed in $K$ and the restriction of $d$ to $F_K$ is continuous (Corollary 4.3 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
By {prf:ref}`thm-af-nonmeagre-ideals` and {prf:ref}`thm-af-trace-compactness`, $M(A)$ has no proper nonmeagre ideal
if and only if $F$ is closed and $d$ is continuous on $F$. If this holds, then $F_K=F\cap K$ is closed and $d$ is
continuous on it.

Conversely, let $F_K$ be closed and $d$ continuous on $F_K$, so that $d\leq c$ on $F_K$ for some $c$. Every
$s\in S$ is represented by a probability measure $\mu$ on $K$, that is, $s(g)=\int_Kx(g)\,d\mu(x)$ for
$g\in K_0(A)$: the points with this property form a convex set, which contains $K$ and is compact, because the set
of probability measures on $K$ is weak* compact, so it is $S$ by the Krein–Milman theorem
({prf:ref}`thm-krein-milman`). Since $d$ is the limit of an increasing sequence of functions
$s\mapsto s([u_n])$, monotone convergence gives $d(s)=\int_Kd\,d\mu$. If $s\in F$, then $\mu(K\setminus F_K)=0$ and
$d(s)\leq c$. So $F=\{s\in S : d(s)\leq c\}$ is closed. Let $s_i\to s$ in $F$, and let $\mu_i$ be a probability
measure on $F_K$ that represents $s_i$. Every subsequence of $(\mu_i)$ has a subsequence that converges in the weak*
topology to a probability measure $\mu$ on $F_K$, which represents $s$, and along it
$d(s_i)=\int_{F_K}d\,d\mu_i\to\int_{F_K}d\,d\mu=d(s)$. Hence $d$ is continuous on $F$.
:::

If $K$ is finite, then every subset of $K$ is closed and every function on it is continuous, so $M(A)$ has no
proper nonmeagre ideal; this is the case of finitely many extremal traces in
{prf:ref}`thm-no-nonmeagre-ideals`.

(sec-nonmeagre-examples)=
## Examples of nonmeagre ideals

:::{prf:theorem} Lupini
:label: thm-nonmeagre-existence

There is a simple AF algebra $A$ without unit such that $M(A)$ has a proper nonmeagre ideal
(Theorem 1.3 of {cite}`LupiniNonmeagre2026`). An example is the algebra of Goodearl that has the following scaled
dimension group (Example 7.1 and 13.7 of {cite}`Goodearl1996`): $K_0(A)$ is the group of the eventually constant
sequences of rational numbers, $K_0(A)_+$ consists of $0$ and of the sequences in it all of whose terms are positive,
and $\Gamma(A)$ consists of the $g\in K_0(A)_+$ with $g(k)<2$ for all $k$ and $\lim_kg(k)<1$.
:::

:::{prf:proof}
Let $q$ be a projection of $A$ whose class is the constant sequence $1/2$. The homomorphisms $s_k(g)=2g(k)$ and
$s_\infty(g)=2\lim_kg(k)$ are in the set $S$ of {prf:ref}`def-af-scale-function`, and $s_k\to s_\infty$. Since
$\Gamma(A)$ contains sequences whose term $g(k)$ is as close to $2$ as one likes, and sequences whose limit is as
close to $1$ as one likes, $d(s_k)=4$ for all $k$ and $d(s_\infty)=2$. So $d$ is not continuous on its finite
part, and {prf:ref}`thm-af-nonmeagre-ideals` applies.
:::

This answers the question of Vignati and Yilmaz whether the multiplier algebra of a simple separable C*-algebra
without unit can have a proper nonmeagre ideal (Question 4.13 of {cite}`VignatiYilmaz2026`). Goodearl had observed
that the multiplier algebra of this algebra has a tracial state that vanishes on $A$
(13.7 of {cite}`Goodearl1996`).

:::{prf:theorem} Lupini
:label: thm-nonmeagre-maximal

There is a simple AF algebra $A$ without unit such that $M(A)$ has uncountably many maximal ideals that contain
$A$ and are nonmeagre (Corollary 5.1 of {cite}`LupiniNonmeagre2026`).
:::

:::{prf:proof}
Goodearl found a simple AF algebra $A$ without unit such that $M(A)$ has uncountably many maximal ideals whose
quotients are factors of type II$_1$ (Corollary 16.7 of {cite}`Goodearl1996`). Let $\mathcal{I}$ be one of them. It is
not $0$, because $M(A)$ has the proper ideal $A$. Since $A$ is an essential ideal of $M(A)$, $\mathcal{I}\cap A\neq0$,
and since $A$ is simple, $A\subseteq\mathcal{I}$. The factor $M(A)/\mathcal{I}$ has a faithful tracial state ({prf:ref}`cor-semifinite-traces`). Its
composition with the quotient map of $M(A)/A$ onto $M(A)/\mathcal{I}$ is a tracial state $\sigma$ of $M(A)/A$ with
$\mathcal{I}_\sigma=\mathcal{I}$. So $\mathcal{I}$ is nonmeagre by {prf:ref}`thm-trace-null-ideals`.
:::

By {prf:ref}`thm-nonmeagre-not-analytic`, the closed unit balls of the ideals in
{prf:ref}`thm-trace-null-ideals` and {prf:ref}`thm-nonmeagre-maximal` are neither analytic nor coanalytic in the
strict topology. That the maximal ideals of Goodearl's algebra have the form $\mathcal{I}_\sigma$ is contained
in his description of such ideals by extremal traces (Theorem 16.4(d) of {cite}`Goodearl1996`).

(sec-trace-ideals)=
## Countable sets in trace ideals

This subsection concerns the ideals of the corona algebra of $A\otimes\mathcal{K}$ that are defined by the tracial
states of a simple unital AF algebra $A$ of infinite dimension. Every countable subset of such an ideal has a projection of the ideal as a unit. The proof
approximates self-adjoint multipliers by diagonal ones.

:::{prf:theorem} Higson–Rørdam, Lin
:label: thm-diagonal-multipliers

Let $D$ be a separable AF algebra, $h\in M(D)$ self-adjoint and $\varepsilon>0$. There are mutually orthogonal
projections $p_1,p_2,\dots$ in $D$ with $\sum_jp_j=1$ in the strict topology, a bounded sequence
$(\lambda_j)$ of real numbers and $d\in D$ with $\|d\|<\varepsilon$ such that

$$
h=\sum_{j=1}^{\infty}\lambda_jp_j+d,
$$

where the sum converges in the strict topology. Lin proved that $M(D)$ has real rank zero
(Corollary 3.7 of {cite}`Lin1991Weyl`), and for separable C*-algebras $D$ of real rank zero this property is equivalent to the
existence of the decompositions (Lemma 1.3 of {cite}`HigsonRordam1991`).
:::

For $D=\mathcal{K}(\ell^2)$ this is the theorem of Weyl and von Neumann on self-adjoint operators. Higson and
Rørdam attribute their lemma to Zhang, who proved the equivalence for $\sigma$-unital C*-algebras of real
rank zero (Theorem 3.1 and Corollary 3.2 of {cite}`Zhang1991`). For a bounded sequence $(\mu_j)$ of real numbers the
sum $\sum_j\mu_jp_j$ converges in the strict topology, and it belongs to $D$ if $\mu_j\to0$.

:::{prf:definition} Trace ideals
:label: def-trace-ideal

Let $A$ be a simple unital AF algebra of infinite dimension, $\tau$ a tracial state of $A$,
$D=A\otimes\mathcal{K}$ and $Q=M(D)/D$. Let $(e_{ij})_{i,j\geq1}$ be the matrix units of
$\mathcal{K}=\mathcal{K}(\ell^2)$. For $x\in M(D)$ let $x_{ij}$ be the element of $A$ with
$(1\otimes e_{ii})x(1\otimes e_{jj})=x_{ij}\otimes e_{ij}$, and for $x\geq0$ let

$$
\bar\tau(x)=\sum_{i=1}^{\infty}\tau(x_{ii})\in[0,\infty].
$$

The *trace ideal* of $\tau$ is the norm closure $I_\tau$ of the set
$\{x\in M(D) : \bar\tau(x^*x)<\infty\}$, and $J_\tau=I_\tau/D$ is its image in the corona algebra $Q$.
:::

:::{prf:lemma} Lin
:label: lem-trace-ideal

In the situation of {prf:ref}`def-trace-ideal`:

1. $\bar\tau(x^*x)=\bar\tau(xx^*)$ for all $x\in M(D)$, and if a sum $p=\sum_jp_j$ of mutually orthogonal
   projections of $M(D)$ converges in the strict topology, then $\bar\tau(p)=\sum_j\bar\tau(p_j)$.
2. $I_\tau$ is an ideal of $M(D)$ that contains $D$ and is different from $D$ and from $M(D)$.
3. $J_\tau$ is an essential ideal of $Q$.

For (2) see Lemma 1 of {cite}`Lin1988`; (3) follows from Lemma 2 of {cite}`Lin1988` and is a special case of
Proposition 6.6 of {cite}`Zhang1990`.
:::

:::{prf:proof}
(1) Since $\sum_i1\otimes e_{ii}=1$ in the strict topology and $1\otimes e_{jj}\in D$, the sums
$(x^*x)_{jj}=\sum_ix_{ij}^*x_{ij}$ and $(xx^*)_{ii}=\sum_jx_{ij}x_{ij}^*$ converge in norm. So both
$\bar\tau(x^*x)$ and $\bar\tau(xx^*)$ are equal to $\sum_{i,j}\tau(x_{ij}^*x_{ij})$. In the same way,
$p_{ii}=\sum_j(p_j)_{ii}$ converges in norm, and the second statement follows.

(2) Let $N=\{x : \bar\tau(x^*x)<\infty\}$. For $x,y\in N$ and $b\in M(D)$ we have
$(x+y)^*(x+y)\leq2x^*x+2y^*y$ and $(bx)^*bx\leq\|b\|^2x^*x$, so $x+y$ and $bx$ are in $N$. By (1), $x^*\in N$,
and $xb=(b^*x^*)^*\in N$. So the closure $I_\tau$ of $N$ is an ideal. It contains $D$, since the finite sums
$\sum a_{ij}\otimes e_{ij}$ are in $N$. If $\|1-z\|<1/2$ for some $z\in M(D)$, then $z^*z\geq\frac14$ and
$\bar\tau(z^*z)\geq\frac14\bar\tau(1)=\infty$, so $1\notin I_\tau$.

If $e$ is a nonzero projection of $A$, then $eAe\neq\mathbb{C}e$. For otherwise
$1=\sum_{k=1}^mx_k^*ex_k$ with $x_k\in A$ ({prf:ref}`prop-simple-algebras`), so $A$ is the span of the
$m^2$ elements $x_j^*ex_k$, and its dimension is finite. As $eAe$ has real rank zero
({prf:ref}`thm-real-rank-zero`), it contains a projection $f$ different from $0$ and $e$, and one of $f$ and
$e-f$ has trace at most $\tau(e)/2$. Hence there are nonzero projections $q_1,q_2,\dots$ in $A$ with
$\tau(q_n)\leq2^{-n}$. The sum $q=\sum_nq_n\otimes e_{nn}$ converges in the strict topology to a projection of
$M(D)$ with $\bar\tau(q)\leq1$. It is not in $D$, because $\|(1\otimes e_{nn})q\|=1$ for all $n$, while
$\|(1\otimes e_{nn})y\|\to0$ for $y\in D$.

(3) The algebra $D$ is simple, AF and without unit, and it is not isomorphic to the algebra of compact operators on a
Hilbert space, since it contains $A\otimes e_{11}$, a corner of infinite dimension. By Lemma 2 of {cite}`Lin1988`,
among the ideals of $M(D)$ that contain $D$ and are different from $D$ there is a smallest one, say $I_0$. If
$L$ is a nonzero ideal of $Q$, then $L$ and $J_\tau$ both contain $I_0/D\neq0$.
:::

:::{prf:lemma}
:label: lem-trace-ideal-projections

In the situation of {prf:ref}`def-trace-ideal`, every projection $r\in I_\tau$ has $\bar\tau(r)<\infty$ (Lemma 2.1 of {cite}`LupiniLocalUnits2026`).
:::

:::{prf:proof}
Let $z\in M(D)$ with $\bar\tau(z^*z)<\infty$ and $\|r-z\|<1/2$. Then $\|r-zr\|<1/2$, so $rz^*zr\geq\frac14r$.
By {prf:ref}`lem-trace-ideal`(1),

$$
\tfrac14\bar\tau(r)\leq\bar\tau(rz^*zr)=\bar\tau(zrz^*)\leq\bar\tau(zz^*)=\bar\tau(z^*z)<\infty.
$$
:::

:::{prf:definition} Projection units
:label: def-projection-units

A projection $e$ of a C*-algebra $J$ is a *projection unit* for a subset $X$ of $J$ if $ex=xe=x$ for all
$x\in X$. The algebra $J$ *has projection units for countable sets* if every countable subset of $J$ has a
projection unit in $J$.
:::

:::{prf:theorem} Lupini
:label: thm-trace-ideal-units

In the situation of {prf:ref}`def-trace-ideal` let $X$ be a countable subset of $J_\tau$ and $\delta>0$.
Then $I_\tau$ contains a projection $p$ with $\bar\tau(p)\leq\delta$ whose image in $J_\tau$ is a projection
unit for $X$. In particular $J_\tau$ has projection units for countable sets
(Theorem 1.1(2) and Proposition 2.2 of {cite}`LupiniLocalUnits2026`).
:::

:::{prf:proof}
Let $\pi\colon M(D)\to Q$ be the quotient map, and let $a_1,a_2,\dots$ be elements of $I_\tau$ whose images are
the elements of $X$, possibly with repetitions; if $X$ is empty, take $p=0$. Put

$$
h=\sum_{n=1}^{\infty}2^{-n}\,\frac{a_n^*a_n+a_na_n^*}{1+\|a_n\|^2}.
$$

The series converges in norm, so $h\in I_\tau$, and $a_n^*a_n$ and $a_na_n^*$ are at most a multiple of $h$. Let
$h=\sum_j\lambda_jp_j+d$ as in {prf:ref}`thm-diagonal-multipliers`. The image of $\sum_j\lambda_jp_j$ in $Q$
is $\pi(h)\geq0$, so its negative part is in $D$, and we may replace $\lambda_j$ by $\max(\lambda_j,0)$ and
change $d$. Then $a=\sum_j\lambda_jp_j\geq0$ is in $I_\tau$.

For $k\geq1$ the projection $E_k=\sum_{\lambda_j\geq1/k}p_j$ satisfies $E_k\leq ka$, so it is in $I_\tau$ ({prf:ref}`thm-ideals-hereditary`), and
$\sum_{\lambda_j\geq1/k}\bar\tau(p_j)=\bar\tau(E_k)$ is finite by {prf:ref}`lem-trace-ideal`
and {prf:ref}`lem-trace-ideal-projections`. Choose integers $1\leq N_1<N_2<\cdots$ such that the sum of $\bar\tau(p_j)$ over the $j\geq N_k$
with $\lambda_j\geq1/k$ is less than $2^{-k}\delta$, and let $p=\sum_{j\in S}p_j$, where $S$ is the set of the
$j$ for which there is $k$ with $N_k\leq j<N_{k+1}$ and $\lambda_j\geq1/k$. Then
$\bar\tau(p)\leq\sum_k2^{-k}\delta=\delta$, and $p\in I_\tau$.

If $j\notin S$ and $N_k\leq j<N_{k+1}$, then $\lambda_j<1/k$. So the $\lambda_j$ with $j\notin S$ form a finite set or a
sequence with limit $0$, and $(1-p)a=a(1-p)=\sum_{j\notin S}\lambda_jp_j$ is in $D$. Hence $(1-p)h$ and
$h(1-p)$ are in $D$, and the image $e=\pi(p)$ satisfies $(1-e)\pi(h)(1-e)=0$. Therefore
$(1-e)\pi(a_n)\pi(a_n)^*(1-e)=0$ and $(1-e)\pi(a_n)^*\pi(a_n)(1-e)=0$, that is, $(1-e)\pi(a_n)=0=\pi(a_n)(1-e)$
for all $n$.
:::

If $X$ contains a nonzero element, the projection $p$ is not in $D$. The threshold $1/k$ has to vary: a
projection $E_k$ with a fixed $k$ has finite trace, but its image is in general not a unit for $X$.

:::{prf:proposition}
:label: prop-local-multipliers

Let $J$ be a C*-algebra that has projection units for countable sets, $m\in M(J)$ and $X\subseteq J$ a countable
set. There is $y\in J$ with $\|y\|\leq\|m\|$ such that $yx=mx$ and $xy=xm$ for all $x\in X$. If $m\geq0$, one can
take $y\geq0$ (Theorem 1.1(3) and Proposition 3.1 of {cite}`LupiniLocalUnits2026`).
:::

:::{prf:proof}
Let $e\in J$ be a projection unit for the countable set $X\cup mX\cup Xm$, and let $y=eme$. For $x\in X$ we have
$yx=emx=mx$ and $xy=xme=xm$.
:::

:::{prf:proposition}
:label: prop-strict-sequences-units

Let $J$ be a C*-algebra that has projection units for countable sets.

1. Every sequence in $M(J)$ that is Cauchy in the strict topology is a Cauchy sequence in norm. So a
   sequence in $M(J)$ converges in the strict topology if and only if it converges in norm.
2. If $J$ has no unit, then $J$ is not $\sigma$-unital. The limits in the strict topology of the sequences in
   $J$ are in $J$, although $J$ is dense in $M(J)$ in this topology

Proposition 3.2 and Corollary 3.3 of {cite}`LupiniLocalUnits2026`.
:::

:::{prf:proof}
(1) Suppose that $(m_n)$ is not a Cauchy sequence in norm. Then there are $\varepsilon>0$, sequences
$r_k,s_k\to\infty$ and elements $x_k$ of $J$ of norm at most $1$ with $\|(m_{r_k}-m_{s_k})x_k\|>\varepsilon$ for
all $k$. Let $e\in J$ be a projection unit for the set of all $x_k$. Then
$\|(m_{r_k}-m_{s_k})e\|\geq\|(m_{r_k}-m_{s_k})ex_k\|>\varepsilon$ for all $k$, so $(m_n)$ is not Cauchy in the strict
topology. Since $M(J)$ is complete in norm, the second statement follows.

(2) A projection unit for the elements of a countable approximate unit is a unit of $J$. The second statement
follows from (1), as $J$ is norm closed in $M(J)$.
:::

The ideals $J_\tau$ have no unit: a unit $f$ of $J_\tau$ would be a central projection of $Q$ different from $1$, and
$(1-f)Q$ would be a nonzero ideal that meets $J_\tau$ only in $0$, against {prf:ref}`lem-trace-ideal`(3). So, by
{prf:ref}`thm-trace-ideal-units` and {prf:ref}`prop-strict-sequences-units`(2), they are not $\sigma$-unital. This is a special case of a theorem of Zhang: if $A$ is a
simple $\sigma$-unital C*-algebra of real rank zero, then no proper nonzero ideal of $M(A)/A$ is
$\sigma$-unital (Theorem 6.5 and Proposition 6.6 of {cite}`Zhang1990`). An infinite sum of nonzero orthogonal projections of $J_\tau$
does not converge in the strict topology of $M(J_\tau)$, since its partial sums are at distance $1$ from each
other.

(sec-corona-ideal-multipliers)=
## Multipliers of ideals of corona algebras

If $J$ is an essential ideal of a unital C*-algebra $B$, then $B$ is a subalgebra of $M(J)$
({prf:ref}`prop-essential-embedding`). This subsection proves that, under the Continuum Hypothesis, the corona
algebra $Q$ is different from $M(J_\tau)$ for the trace ideals of the preceding subsection. A multiplier
outside $Q$ is built by recursion along a chain of projections of length $\omega_1$, the first uncountable
ordinal. The following property of $Q$ is used at the limit steps.

:::{prf:definition} Countable Riesz separation property
:label: def-countable-riesz

A C*-algebra $B$ has the *countable Riesz separation property* if for all sequences $(a_n)$ and $(b_n)$ of
self-adjoint elements of $B$ with $a_n\leq a_{n+1}\leq b_{n+1}\leq b_n$ for all $n$ there is a self-adjoint
$t\in B$ with $a_n\leq t\leq b_n$ for all $n$ (Section 3 of {cite}`OlsenPedersen1989`).
:::

:::{prf:theorem} Olsen–Pedersen
:label: thm-corona-riesz

The corona algebra $M(A)/A$ of a $\sigma$-unital C*-algebra $A$ has the countable Riesz separation property
(Theorem 3.1 of {cite}`OlsenPedersen1989`), Theorem 6.1 of {cite}`Pedersen1990`.
:::

:::{prf:proof}
Let $\pi\colon M(A)\to M(A)/A$ be the quotient map. If $c\leq c'$ are self-adjoint in $M(A)$ and
$\pi(c)\leq z\leq\pi(c')$, then there is $b\in M(A)$ with $c\leq b\leq c'$ and $\pi(b)=z$: by
Proposition 1.5.10 of {cite}`Pedersen2018` there is $y\in M(A)$ with $y^*y\leq c'-c$ and $\pi(y)=(z-\pi(c))^{1/2}$, and one takes
$b=c+y^*y$.

Let $(x_n)$ and $(y_n)$ be sequences in $M(A)/A$ as in {prf:ref}`def-countable-riesz`, and let $h$ be a
strictly positive element of $A$ ({prf:ref}`prop-sigma-unital`). We construct self-adjoint lifts $a_n$ of $x_n$
and $b_n$ of $y_n$ in $M(A)$ with

$$
a_n\leq a_{n+1}\leq b_{n+1}\leq b_n\qquad\text{and}\qquad\|h(b_n-a_n)h\|\leq1/n.
$$

Given $a_n$ and $b_n$, there is a lift $b_{n+1}$ of $y_{n+1}$ with $a_n\leq b_{n+1}\leq b_n$ and a lift $c$ of
$x_{n+1}$ with $a_n\leq c\leq b_{n+1}$; for the first step let $b_1$ be any self-adjoint lift of $y_1$ and $c\leq b_1$ a
lift of $x_1$. Let $(u_\lambda)$ be an approximate unit of $A$. The elements
$c_\lambda=c+(b_{n+1}-c)^{1/2}u_\lambda(b_{n+1}-c)^{1/2}$ are lifts of $x_{n+1}$ with $c\leq c_\lambda\leq b_{n+1}$, and

$$
h(b_{n+1}-c_\lambda)h=h(b_{n+1}-c)^{1/2}(1-u_\lambda)(b_{n+1}-c)^{1/2}h\to0,
$$

because $(b_{n+1}-c)^{1/2}h\in A$. So $a_{n+1}=c_\lambda$ has the required properties for a suitable $\lambda$.

For $m\geq n$ we have $0\leq a_m-a_n\leq b_n-a_n$, so
$\|(a_m-a_n)h\|^2\leq\|a_m-a_n\|\,\|h(a_m-a_n)h\|\leq\|b_1-a_1\|/n$. Since $(a_n)$ is bounded and $hA$ is dense in $A$,
it converges in the strict topology to some $a\in M(A)$, and $a_n\leq a\leq b_n$ for all $n$. Hence
$x_n\leq\pi(a)\leq y_n$.
:::

Let $(a_n)$ and $(b_n)$ be sequences as in {prf:ref}`def-countable-riesz` in the corona algebra of a
$\sigma$-unital C*-algebra, and $E$ a separable subset of this algebra. If $[d,a_n]\to0$ for every $d\in E$, then the
element $t$ between them can be chosen to commute with $E$; Olsen and Pedersen call this property AA-CRISP (Corollary 3.4 of {cite}`OlsenPedersen1989`),
Corollary 6.7 of {cite}`Pedersen1990`. The countably degree-$1$ saturated C*-algebras have it as well, by a theorem that
Eagle and Vignati attribute to Farah and Hart (Theorem 2.8 of {cite}`EagleVignati2015`). Commutation plays no role below.

:::{prf:lemma}
:label: lem-projection-chain

Let $J$ be a C*-algebra without unit that has projection units for countable sets and contains a dense set of
at most $\aleph_1$ elements. There are projections $e_\alpha$ in $J$, for $\alpha<\omega_1$, such that
$e_\alpha\leq e_\beta$ and $e_\alpha\neq e_\beta$ for $\alpha<\beta$, and

$$
J=\bigcup_{\alpha<\omega_1}e_\alpha Je_\alpha
$$

Lemma 4.1 of {cite}`LupiniLocalUnits2026`.
:::

:::{prf:proof}
Let $\{x_\alpha : \alpha<\omega_1\}$ be dense in $J$. Let $e_0$ be a projection unit for $x_0$. Given $e_\alpha$,
there is $y\in J$ with $e_\alpha y\neq y$ or $ye_\alpha\neq y$, since $J$ has no unit; let $e_{\alpha+1}$ be a
projection unit for $\{e_\alpha,y,x_{\alpha+1}\}$. For a limit ordinal $\lambda<\omega_1$ let $e_\lambda$ be a
projection unit for the countable set that consists of $x_\lambda$ and of the $e_\alpha$ with $\alpha<\lambda$. Every $x\in J$ is the limit
of a sequence $(x_{\alpha_n})$, and there is $\alpha<\omega_1$ with $\alpha_n\leq\alpha$ for all $n$. Then $e_\alpha$ is a
projection unit for all $x_{\alpha_n}$, and so for $x$.
:::

:::{prf:lemma}
:label: lem-countable-filling

Let $B$ be a unital C*-algebra with the countable Riesz separation property, $J$ an ideal of $B$,
$\lambda<\omega_1$ a limit ordinal, and $e_\alpha$, for $\alpha\leq\lambda$, projections in $J$ with
$e_\alpha\leq e_\beta$ for $\alpha<\beta$. For $\alpha<\lambda$ let $t_\alpha\in e_\alpha Je_\alpha$ with
$0\leq t_\alpha\leq1$, and suppose that $t_\beta e_\alpha=e_\alpha t_\beta=t_\alpha$ for
$\alpha<\beta<\lambda$. Then there is $t_\lambda\in e_\lambda Je_\lambda$ with $0\leq t_\lambda\leq1$ and
$t_\lambda e_\alpha=e_\alpha t_\lambda=t_\alpha$ for all $\alpha<\lambda$
(Lemma 4.2 of {cite}`LupiniLocalUnits2026`).
:::

:::{prf:proof}
For $\alpha<\beta<\lambda$ the hypotheses give $t_\beta-t_\alpha=(e_\beta-e_\alpha)t_\beta(e_\beta-e_\alpha)$, so
$0\leq t_\beta-t_\alpha\leq e_\beta-e_\alpha$. Let $\alpha_1<\alpha_2<\cdots$ be ordinals with supremum $\lambda$, and let

$$
a_n=t_{\alpha_n},\qquad b_n=e_\lambda-e_{\alpha_n}+t_{\alpha_n}.
$$

Then $0\leq a_n\leq a_{n+1}\leq b_{n+1}\leq b_n\leq e_\lambda$. Let $t$ be self-adjoint in $B$ with
$a_n\leq t\leq b_n$ for all $n$. Since $0\leq t\leq e_\lambda$, $t\in e_\lambda Be_\lambda=e_\lambda Je_\lambda$. The element
$t-t_{\alpha_n}$ is positive, and

$$
e_{\alpha_n}(t-t_{\alpha_n})e_{\alpha_n}\leq e_{\alpha_n}(b_n-a_n)e_{\alpha_n}
=e_{\alpha_n}(e_\lambda-e_{\alpha_n})e_{\alpha_n}=0,
$$

so $(t-t_{\alpha_n})e_{\alpha_n}=0$ and $te_{\alpha_n}=e_{\alpha_n}t=t_{\alpha_n}$. For $\alpha<\lambda$ choose
$n$ with $\alpha<\alpha_n$; multiplication with $e_\alpha$ gives $te_\alpha=e_\alpha t=t_\alpha$. So $t_\lambda=t$ has the
required properties.
:::

:::{prf:theorem} Lupini
:label: thm-multipliers-outside

Let $B$ be a unital C*-algebra that has the countable Riesz separation property and contains a dense set of at
most $\aleph_1$ elements. Let $J$ be a proper essential ideal of $B$ that has projection units for countable
sets, and regard $B$ as a subalgebra of $M(J)$.

1. There is $m\in M(J)$ with $0\leq m\leq1$ whose distance from $B$ is $1/2$.
2. There are $2^{\aleph_1}$ elements $m$ of $M(J)$ with $0\leq m\leq1$ at distance $1$ from each other.
3. $M(J)$ and all its dense subsets have cardinality $2^{\aleph_1}$

Theorem 4.3 of {cite}`LupiniLocalUnits2026`.
:::

:::{prf:proof}
A unit $f$ of the ideal $J$ would be a projection in the centre of $B$ with $(1-f)J=0$, so $f=1$ because $J$ is
essential, and $J$ would not be proper. So $J$ has no unit. Like every subset of $B$, it contains a dense set of at most $\aleph_1$ elements. Let
$(e_\alpha)_{\alpha<\omega_1}$ be as in {prf:ref}`lem-projection-chain`, and let $d_\alpha=e_{\alpha+1}-e_\alpha$.

Let $f\colon\omega_1\to\{0,1\}$ be a function. We define $t_\alpha\in e_\alpha Je_\alpha$ with
$0\leq t_\alpha\leq1$ and

$$
t_\beta e_\alpha=e_\alpha t_\beta=t_\alpha\qquad(\alpha<\beta<\omega_1)
$$

by recursion, so that $t_\alpha$ depends only on the restriction of $f$ to $\alpha$. Let $t_0=0$ and
$t_{\alpha+1}=t_\alpha+f(\alpha)d_\alpha$. The relations pass from $\alpha$ to $\alpha+1$, because $0\leq t_\alpha\leq e_\alpha$ and
$d_\alpha e_\gamma=e_\gamma d_\alpha=0$ for $\gamma\leq\alpha$. For a limit ordinal $\lambda$ let $t_\lambda$ be an element as in
{prf:ref}`lem-countable-filling`, the same for all $f$ with the same restriction to $\lambda$. For
$x\in e_\alpha Je_\alpha$ let $L(x)=t_\alpha x$ and $R(x)=xt_\alpha$. This does not depend on $\alpha$, since
$t_\beta x=t_\beta e_\alpha x=t_\alpha x$ for $\beta>\alpha$, and similarly for $R$. So $L$ and $R$ are defined
on $J$. Any two elements of $J$ are in a common algebra $e_\alpha Je_\alpha$. Therefore $L$ and $R$ are linear, and
$L(xy)=L(x)y$, $R(xy)=xR(y)$ and $R(x)y=xL(y)$ for all $x,y\in J$. By
{prf:ref}`prop-double-centralizers` there is $m_f\in M(J)$ with $m_fx=L(x)$ and $xm_f=R(x)$ for $x\in J$. As
$\|L(x)\|\leq\|x\|$ and $x^*L(x)\geq0$, we have $0\leq m_f\leq1$. Moreover $e_\alpha m_f=m_fe_\alpha=t_\alpha$ for
all $\alpha$, and so

$$
d_\alpha m_fd_\alpha=d_\alpha t_{\alpha+1}d_\alpha=f(\alpha)d_\alpha\qquad(\alpha<\omega_1).
$$

(1) Let $\{b_\alpha : \alpha<\omega_1\}$ be dense in $B$. Since $\|d_\alpha\|=1$, there is
$f(\alpha)\in\{0,1\}$ with $\|f(\alpha)d_\alpha-d_\alpha b_\alpha d_\alpha\|\geq1/2$. For this function $f$,
$\|m_f-b_\alpha\|\geq\|d_\alpha(m_f-b_\alpha)d_\alpha\|\geq1/2$ for all $\alpha$, so the distance of $m_f$ from
$B$ is at least $1/2$. It is at most $\|m_f-\frac12\|\leq1/2$.

(2) If $f\neq g$ and $f(\alpha)\neq g(\alpha)$, then
$\|m_f-m_g\|\geq\|d_\alpha(m_f-m_g)d_\alpha\|=\|d_\alpha\|=1$, and $\|m_f-m_g\|\leq1$ because $m_f$ and $m_g$ are
positive and of norm at most $1$.

(3) By (2), a dense subset of $M(J)$ has at least $2^{\aleph_1}$ elements. Let $E$ be a dense subset of $J$ with
at most $\aleph_1$ elements. Every element of $J$ is the limit of a sequence in $E$, so
$|J|\leq\aleph_1^{\aleph_0}\leq2^{\aleph_0}$. A multiplier $m$ is determined by the map $x\mapsto mx$ from $E$ to
$J$. Hence $|M(J)|\leq(2^{\aleph_0})^{\aleph_1}=2^{\aleph_1}$.
:::

In this proof the net $(t_\alpha)_{\alpha<\omega_1}$ converges to $m_f$ in the strict topology, and $t_\alpha x$ and
$xt_\alpha$ are eventually constant for every $x\in J$. By {prf:ref}`prop-strict-sequences-units`, no
sequence in $J$ converges to an element of $M(J)\setminus J$.

:::{prf:remark}
:label: rem-riesz-density

The hypotheses of {prf:ref}`thm-multipliers-outside` imply the Continuum Hypothesis
$2^{\aleph_0}=\aleph_1$ (Remark 4.4 of {cite}`LupiniLocalUnits2026`). Indeed, $J$ contains projections $e_1<e_2<\cdots$, constructed as in
{prf:ref}`lem-projection-chain`, and the projections $d_n=e_{n+1}-e_n$ are nonzero and mutually orthogonal. For
$S\subseteq\mathbb{N}$ there is $r_S\in B$ with

$$
\sum_{k\leq n,\,k\in S}d_k\leq r_S\leq1-\sum_{k\leq n,\,k\notin S}d_k\qquad(n\geq1).
$$

Then $d_kr_Sd_k$ is $d_k$ for $k\in S$ and $0$ for $k\notin S$, so $\|r_S-r_T\|\geq1$ for $S\neq T$. Hence every dense
subset of $B$ has at least $2^{\aleph_0}$ elements.
:::

:::{prf:theorem} Lupini
:label: thm-corona-ideal-multipliers

Let $A$, $\tau$, $D=A\otimes\mathcal{K}$, $Q=M(D)/D$ and $J_\tau$ be as in {prf:ref}`def-trace-ideal`, and
assume the Continuum Hypothesis. There is $m\in M(J_\tau)$ with $0\leq m\leq1$ whose distance from the
subalgebra $Q$ is $1/2$. In particular $Q\neq M(J_\tau)$. Moreover $M(J_\tau)$ and all its dense subsets have
cardinality $2^{2^{\aleph_0}}$ (Theorem 1.1(1) of {cite}`LupiniLocalUnits2026`).
:::

:::{prf:proof}
By {prf:ref}`lem-trace-ideal`, $J_\tau$ is a proper essential ideal of $Q$. The separable algebra $D$ is
$\sigma$-unital ({prf:ref}`prop-sigma-unital`), so $Q$ has the countable Riesz separation property by {prf:ref}`thm-corona-riesz`, and $J_\tau$
has projection units for countable sets by {prf:ref}`thm-trace-ideal-units`. Every element of $M(D)$ is the
limit of a sequence in $D$ in the strict topology, so $|Q|\leq|M(D)|\leq2^{\aleph_0}=\aleph_1$. Thus
{prf:ref}`thm-multipliers-outside` applies.
:::

The distance $1/2$ is the largest possible one for $0\leq m\leq1$, since $\frac12\in Q$. By
{prf:ref}`prop-local-multipliers` and {prf:ref}`thm-trace-ideal-units`, every multiplier of $J_\tau$ agrees on a given countable
subset of $J_\tau$ with an element of $J_\tau$, so no countable subset distinguishes $M(J_\tau)$ from $Q$. Lupini asks
whether $Q\neq M(J_\tau)$ can be proved without the Continuum Hypothesis
(Section 6 of {cite}`LupiniLocalUnits2026`). The hypothesis gives $Q$ a dense subset of $\aleph_1$ elements. So a chain of
length $\omega_1$ exhausts $J_\tau$ and has a step for every element of that subset, while its limit steps stay
countable, as the countable Riesz separation property requires.

:::{prf:lemma}
:label: lem-multipliers-of-ideals

Let $D$ be a C*-algebra and $I$ an ideal of $M(D)$ that contains $D$. The restriction of multipliers from $I$ to $D$ is an
isomorphism of $M(I)$ onto $M(D)$ (Lemma 5.1 of {cite}`LupiniLocalUnits2026`).
:::

:::{prf:proof}
Let $m\in M(I)$. If $d\in D$ and $(u_\lambda)$ is an approximate unit of $D$, then $md=\lim_\lambda(mu_\lambda)d$ is in
$D$, since $mu_\lambda\in I\subseteq M(D)$; similarly $dm\in D$. So $m$ defines a multiplier of $D$. If this is zero,
then $(mx)d=m(xd)=0$ for all $x\in I$ and $d\in D$, so $mx=0$ for all $x\in I$, and $m=0$. Finally, every element of $M(D)$
defines a multiplier of $I$, because $I$ is an ideal of $M(D)$.
:::

:::{prf:remark} Quotients and multipliers
:label: rem-quotients-multipliers

By {prf:ref}`lem-multipliers-of-ideals` the quotient map $I_\tau\to J_\tau$ induces a homomorphism
$M(I_\tau)=M(D)\to M(J_\tau)$ with image $Q$. So {prf:ref}`thm-corona-ideal-multipliers` says that, under the
Continuum Hypothesis, this homomorphism is not onto, although the kernel $D$ of the quotient map is separable.

1. A surjective homomorphism $A\to B$ of separable C*-algebras induces a surjective homomorphism $M(A)\to M(B)$
   (Theorem 4.2 of {cite}`AkemannPedersenTomiyama1973`). Pedersen proved this for $\sigma$-unital C*-algebras
   (Theorem 4.3 of {cite}`Pedersen1990`). This does not apply to the quotient map $I_\tau\to J_\tau$: the algebra $I_\tau$ is
   not $\sigma$-unital, since its quotient $J_\tau$ is not.
2. A C*-algebra $B$ is an SAW*-algebra if for all orthogonal positive elements $x$ and $y$ of $B$ there is
   $r\in B$ with $0\leq r\leq1$, $xr=x$ and $ry=0$. The countable Riesz separation property implies this
   condition, so corona algebras of $\sigma$-unital C*-algebras satisfy it (3.2 of {cite}`OlsenPedersen1989`). If $L$
   is a $\sigma$-unital ideal of a unital SAW*-algebra $B$, then $M(L)\cong B/L^{\perp}$, where
   $L^\perp=\{b\in B : bL=Lb=0\}$ (Theorem 7.2 of {cite}`Pedersen1990`). The ideals $J_\tau$ are not $\sigma$-unital.
3. Let $D=C(X)\otimes\mathcal{K}(\ell^2)$, where $X=\beta\mathbb{N}\setminus\mathbb{N}$, and let $D_s\subseteq M(D)$ be the
   algebra of the bounded functions $f\colon X\to\mathcal{K}(\ell^2)$ that are continuous for the strong* topology, that is,
   for which $x\mapsto f(x)\xi$ and $x\mapsto f(x)^*\xi$ are continuous for all $\xi\in\ell^2$. Under the Continuum
   Hypothesis $M(D)/D$ is a proper subalgebra of $M(D_s/D)$ (Example 5.4 and Theorem 5.5 of {cite}`ArchboldSomerset2017`). The
   multiplier of Archbold and Somerset is in the centre of $M(D_s/D)$. If $\tau$ is the only tracial state of
   $A$, then $J_\tau$ is simple (Theorem 2 of {cite}`Lin1988`), so the centre of $M(J_\tau)$ is $\mathbb{C}$ by the
   Dauns–Hofmann theorem ({prf:ref}`thm-dauns-hofmann`), and no multiplier outside $Q$ is central.
4. The multipliers of all hereditary C*-subalgebras of a C*-algebra $C$ extend to multipliers of $C$ with the
   same norm if and only if $M(C)$ is an AW*-algebra (Theorem 1.1 of {cite}`Lin1993`), that is, a C*-algebra in which the
   right annihilator of every subset is $pM(C)$ for some projection $p$.
:::

:::{prf:proposition}
:label: prop-moved-corona

Let $J$ be a C*-algebra and $Q$ a unital C*-subalgebra of $M(J)$ containing isometries $s_1,s_2$ with
$s_1s_1^*+s_2s_2^*=1$. Put $p=s_1s_1^*$.
The following are equivalent:

1. $Q\neq M(J)$;
2. there is a unitary $u\in M(J)$ such that $uQu^*\neq Q$;
3. for every $\varepsilon>0$ there is a unitary $u\in M(J)$ with $\|u-1\|<\varepsilon$ and $upu^*\notin Q$.

More precisely, if $m\in M(J)$ is any positive contraction outside $Q$ and
$d=\operatorname{dist}(m,Q)>0$, put

$$
h=s_1ms_2^*+s_2ms_1^*,\qquad u_t=e^{ith}\quad(t\in\mathbb{R}).
$$

Then

$$
\operatorname{dist}(u_tpu_t^*,Q)\geq |t|d-\frac{2}{3}|t|^3
\qquad(t\in\mathbb{R}).
$$
:::

:::{prf:proof}
Since positive contractions linearly span $M(J)$, properness of $Q$ gives a positive contraction
$m\in M(J)\setminus Q$. The isometries identify $M(J)$ with $M_2(M(J))$ by the
isomorphism $x\mapsto(s_i^*xs_j)_{i,j}$, whose inverse sends $(x_{ij})$ to
$\sum_{i,j}s_ix_{ij}s_j^*$. In these coordinates,

$$
h\mapsto\begin{pmatrix}0&m\\m&0\end{pmatrix},\qquad
u_t\mapsto\begin{pmatrix}\cos(tm)&i\sin(tm)\\i\sin(tm)&\cos(tm)\end{pmatrix},\qquad
p\mapsto\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

Hence

$$
s_2^*u_tpu_t^*s_1=i\sin(tm)\cos(tm)=\frac{i}{2}\sin(2tm).
$$

The compression $C(x)=s_2^*xs_1$ is contractive and maps $Q$ into $Q$, so

$$
\operatorname{dist}(u_tpu_t^*,Q)\geq
\operatorname{dist}(C(u_tpu_t^*),Q).
$$

By $|\sin r-r|\leq |r|^3/6$ and continuous functional calculus,

$$
\left\|\frac{i}{2}\sin(2tm)-itm\right\|\leq\frac{2}{3}|t|^3.
$$

Since $Q$ is complex linear, $\operatorname{dist}(itm,Q)=|t|d$. Therefore

$$
\operatorname{dist}(u_tpu_t^*,Q)
\geq\operatorname{dist}\left(\frac{i}{2}\sin(2tm),Q\right)
\geq |t|d-\frac{2}{3}|t|^3.
$$

This is positive whenever $0<|t|<\sqrt{3d/2}$. Also
$\|u_t-1\|\leq |t|\|h\|=|t|\|m\|\leq |t|$. Thus such a $t$ can be chosen with
$|t|<\varepsilon$ for any prescribed $\varepsilon>0$, and then $u_tpu_t^*\notin Q$.
As $p\in Q$, this implies $u_tQu_t^*\neq Q$. The reverse implications are immediate:
if $Q=M(J)$, every inner automorphism preserves $Q$, and (3) implies (2).
:::

:::{prf:corollary}
:label: cor-af-corona-inner-invariance

In the situation of {prf:ref}`def-trace-ideal`, assume the Continuum Hypothesis. There is a unitary
$u\in M(J_\tau)$ such that $uQu^*\neq Q$. In fact, for the positive contraction $m$ supplied by
{prf:ref}`thm-corona-ideal-multipliers` and the unitaries $u_t$ of {prf:ref}`prop-moved-corona`,
one can take $u=u_{1/2}$, for which

$$
\operatorname{dist}(upu^*,Q)\geq\frac16,
$$

where $p=s_1s_1^*$ is formed from the standard pair of isometries in $Q$. The automorphism
$x\mapsto uxu^*$ of $J_\tau$ extends uniquely to an automorphism of $M(J_\tau)$ that does not preserve
the canonical corona subalgebra $Q$.
:::

:::{prf:proof}
By {prf:ref}`thm-corona-ideal-multipliers`, there is a positive contraction
$m\in M(J_\tau)$ with $\operatorname{dist}(m,Q)=1/2$. The corona algebra $Q$ contains the images of
$1\otimes v$ and $1\otimes w$, where $v,w\in B(\ell^2)$ are isometries with $vv^*+ww^*=1$.
Apply {prf:ref}`prop-moved-corona` with this $m$ and $t=1/2$. The quantitative estimate gives
the lower bound $1/6$, so $upu^*\notin Q$ and hence $uQu^*\neq Q$. The unique multiplier extension
of the automorphism of $J_\tau$ is conjugation by $u$, which therefore does not preserve $Q$.
:::

For the AF corona inclusion, {prf:ref}`prop-moved-corona` shows in ZFC that properness,
failure of invariance under some inner automorphism, and failure of invariance under such an
automorphism arbitrarily close to the identity are equivalent. Thus removing the Continuum Hypothesis
from {prf:ref}`cor-af-corona-inner-invariance` is exactly the separate question whether
$Q\subsetneq M(J_\tau)$. The conjugacy argument itself requires no additional set-theoretic hypothesis.
This equivalence does not establish properness in ZFC. The original quantitative statement is
Proposition 6.1 of {cite}`LupiniLocalUnits2026`; the arbitrary-distance estimate and the equivalence above
are the ZFC strengthening.

An isomorphism between two such ideals extends to their multiplier algebras
({prf:ref}`prop-multiplier-extension`), but under the Continuum Hypothesis it need not map one corona algebra
onto the other. Lupini mentions the separate question whether $A\otimes\mathcal{K}$ and $B\otimes\mathcal{K}$ are isomorphic if $A$ and $B$ are nonzero separable unital
C*-algebras and the corona algebras of $A\otimes\mathcal{K}$ and $B\otimes\mathcal{K}$ are isomorphic
(Section 6 of {cite}`LupiniLocalUnits2026`).
