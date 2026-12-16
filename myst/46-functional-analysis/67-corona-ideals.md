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
(Definition 2.10 and Theorem 3.1 of {cite}`VignatiYilmaz2026`). The results of this entry need no additional axiom.

The first two subsections treat the blocks and a sufficient condition for an ideal to be nonmeagre, that its
quotient has no uncountable family of orthogonal positive elements. It applies to the ideal of the elements
$x$ with $\sigma(\pi(x^*x))=0$, where $\pi\colon M(A)\to M(A)/A$ is the quotient map and $\sigma$ is a tracial
state of the corona algebra. The next three subsections determine the simple AF algebras whose multiplier
algebras have proper nonmeagre ideals, in terms of the traces of $A$ and of its scaled dimension group, and
the last one contains examples. The results on nonmeagre ideals that are not attributed to other authors are
from a preprint of Lupini posted on Zenodo {cite}`LupiniNonmeagre2026`, which has not been refereed; they
answer a question of Vignati and Yilmaz (Question 4.13 of {cite}`VignatiYilmaz2026`). As in [](#sec-ideals),
the ideals of C*-algebras are closed and two-sided. The set $\mathbb{N}$ is $\{1,2,\dots\}$.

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
