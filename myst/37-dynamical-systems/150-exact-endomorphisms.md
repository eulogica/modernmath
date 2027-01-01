(sec-exact-endomorphisms)=
# Exact endomorphisms and natural extensions

A map of a probability space into itself that preserves the probabilities is called exact if it forgets its starting point: every event that
can be decided, at each later time, from the position of the moving point at that time alone has the probability zero or one.

For example, let a fair coin be tossed again and again, and let the map delete the first toss from an infinite sequence of tosses. After $n$
steps only the tosses after the first $n$ are left. An event that can be decided from these tosses for every $n$, such as the event that
heads come up infinitely often, has the probability $0$ or $1$. So this map is exact. An invertible map forgets nothing, and it is exact
only if all events have the probability $0$ or $1$. The two kinds of maps are linked by the natural extension. It replaces every point by a
point together with a possible past, and the map becomes invertible.

This page contains, as its main results, the description of exactness by the adjoint of the Koopman operator
({prf:ref}`prop-exactness-by-the-adjoint`); the theorem that exact endomorphisms are mixing of every order and have completely positive
entropy ({prf:ref}`prop-exact-endomorphisms-are-mixing`); the existence and the uniqueness of the natural extension
({prf:ref}`thm-natural-extension`); the theorem that the natural extensions of the exact endomorphisms are the K-automorphisms, and that the
natural extension of a map is a K-automorphism if and only if the map has completely positive entropy
({prf:ref}`prop-natural-extension-of-an-exact-endomorphism`); the labelling of the preimages for a map with finitely many weighted preimages
({prf:ref}`prop-labels-for-the-preimages`); and the Polish space of the endomorphisms of a standard probability space, in which the exact
ones, those with a given entropy, and those with given weights of the preimages form Borel sets ({prf:ref}`prop-space-of-endomorphisms`).

It also contains the definition of exact endomorphisms ({prf:ref}`def-exact-endomorphism`); a lemma on decreasing sequences of
$\sigma$-algebras ({prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`); rules for factors, powers, and images
({prf:ref}`prop-rules-for-exact-endomorphisms`) and for products ({prf:ref}`cor-products-of-exact-endomorphisms`); examples, among them the
one-sided Bernoulli shifts, the doubling map, and the Gauss map ({prf:ref}`ex-one-sided-bernoulli-shift-exact`); the definition of the
natural extension ({prf:ref}`def-natural-extension`), the properties that it shares with the map
({prf:ref}`prop-invariants-of-the-natural-extension`), and examples ({prf:ref}`ex-natural-extensions`); the conditional measures on the
preimages of the points ({prf:ref}`lem-conditional-measures-on-the-preimages`); the definition of the preimage law and of $p$-endomorphisms
({prf:ref}`def-p-endomorphism`) with a model on a conull set ({prf:ref}`prop-finite-preimages-on-a-conull-set`) and examples
({prf:ref}`ex-p-endomorphisms`); the law of two points that have the same image ({prf:ref}`prop-pairs-with-a-common-image`); and the
statement that isomorphism is an analytic relation between endomorphisms ({prf:ref}`prop-isomorphism-of-endomorphisms-is-analytic`).

**Conventions.** On this page $(X,\mathcal{A},\mu)$ is a probability space. An *endomorphism* of it is a measurable map $T\colon X\to X$
that preserves $\mu$ ({prf:ref}`def-measure-preserving-map`). It need not be injective or surjective. It is *invertible* if it is bijective
and $T^{-1}$ is measurable; then $T^{-1}$ preserves $\mu$ as well ({prf:ref}`prop-rules-for-measure-preserving-maps`(4)). We have
$\mathbb{N}=\{0,1,2,\dots\}$. For a $\sigma$-algebra $\mathcal{G}\subseteq\mathcal{A}$ and $n\in\mathbb{N}$ let
$T^{-n}(\mathcal{G})=\{T^{-n}(G):G\in\mathcal{G}\}$. This is a $\sigma$-algebra, and $T^{-(n+1)}(\mathcal{A})\subseteq T^{-n}(\mathcal{A})$,
since $T^{-(n+1)}(A)=T^{-n}(T^{-1}(A))$. A $\sigma$-algebra contained in $\mathcal{A}$ is *trivial* if all its sets have the measure $0$ or
$1$. A set is conull if its complement is a null set. For $A,B\in\mathcal{A}$ we have $A=B$ almost everywhere if and only if
$T^{-1}(A)=T^{-1}(B)$ almost everywhere, because $T$ preserves $\mu$. The *outer measure* $\mu^*(E)$ of a set $E\subseteq X$ is the infimum
of the numbers $\mu(C)$ for the sets $C\in\mathcal{A}$ with $E\subseteq C$. The infimum is attained by the intersection of a sequence of
such sets whose measures converge to it.

A *standard probability space* is a standard Borel space with a probability measure on its Borel sets, which are then the measurable sets.
Points of positive measure are allowed. The indicator function of $A$ is $1_A$. The Hilbert space $L^2(\mu)$ consists of the classes of the
square integrable complex functions, with $\langle f,g\rangle=\int f\overline{g}\,d\mu$ and with the norm $\|f\|$. The Koopman operator
$U_Tf=f\circ T$ is an isometry of $L^2(\mu)$ into itself ({prf:ref}`def-koopman-operator`), $U_T^*$ is its adjoint
({prf:ref}`def-hilbert-adjoint`), and $U_T^n=U_{T^n}$. The conditional expectation $\mathbb{E}(f\mid\mathcal{G})$ of $f\in L^2(\mu)$ is the
orthogonal projection of $f$ onto the closed subspace of the elements of $L^2(\mu)$ that contain a $\mathcal{G}$-measurable function. This
is {prf:ref}`thm-conditional-expectation-projection` for the functions with values in $\mathbb{C}$, regarded as a real Hilbert space: the
subspace is a complex one, and a function is orthogonal to it for the real part of the inner product if and only if it is orthogonal to it.
Factor maps, extensions, and isomorphisms modulo null sets are those of {prf:ref}`def-factor-map` and
{prf:ref}`def-isomorphism-modulo-null-sets`. The numbers $H_\mu(\xi)$, $h_\mu(T,\xi)$, and $h_\mu(T)$ are the entropies of
[](#sec-kolmogorov-sinai-entropy), with the natural logarithm.

(sec-exa-definition)=
## Exact endomorphisms

A set $A\in\mathcal{A}$ belongs to $T^{-n}(\mathcal{A})$ if the point $T^n(x)$ decides whether $x$ is in $A$. The sets for which this holds
for every $n$ form the following $\sigma$-algebra.

:::{prf:definition} Exact endomorphism
:label: def-exact-endomorphism

Let $T$ be an endomorphism of the probability space $(X,\mathcal{A},\mu)$. The *tail $\sigma$-algebra* of $T$ is

$$
\mathcal{T}_T=\bigcap_{n\in\mathbb{N}}T^{-n}(\mathcal{A}) .
$$

The endomorphism $T$ is *exact* if every set in $\mathcal{T}_T$ has the measure $0$ or $1$.
:::

As the $\sigma$-algebras $T^{-n}(\mathcal{A})$ decrease, $\mathcal{T}_T$ is the $\sigma$-algebra of the tail events of the sequence
$\mathcal{A},T^{-1}(\mathcal{A}),T^{-2}(\mathcal{A}),\dots$ in the sense of {prf:ref}`def-tail-sigma-algebra`. The definition speaks of sets
that belong to $T^{-n}(\mathcal{A})$ exactly. By the first part of the next lemma, sets that belong to it up to null sets give the same
notion. The second part describes the limit of the conditional expectations.

:::{prf:lemma} Decreasing sigma-algebras modulo null sets
:label: lem-decreasing-sigma-algebras-modulo-null-sets

Let $(X,\mathcal{A},\mu)$ be a probability space, let $\mathcal{A}\supseteq\mathcal{G}_0\supseteq\mathcal{G}_1\supseteq\cdots$ be
$\sigma$-algebras, and let $\mathcal{G}_\infty=\bigcap_{n\in\mathbb{N}}\mathcal{G}_n$.

1. A set $A\in\mathcal{A}$ is equal almost everywhere to a set in $\mathcal{G}_\infty$ if and only if, for every $n\in\mathbb{N}$, it is
   equal almost everywhere to a set in $\mathcal{G}_n$.
1. For every $f\in L^2(\mu)$ we have $\mathbb{E}(f\mid\mathcal{G}_n)\to\mathbb{E}(f\mid\mathcal{G}_\infty)$ in $L^2(\mu)$ as $n\to\infty$.
:::

:::{prf:proof}
(1) One direction holds since $\mathcal{G}_\infty\subseteq\mathcal{G}_n$. Conversely let $A=A_n$ almost everywhere with
$A_n\in\mathcal{G}_n$ for every $n$. Let $B=\bigcap_{m\in\mathbb{N}}\bigcup_{n\geq m}A_n$. The unions decrease with $m$, and so for every
$k\in\mathbb{N}$ the set $B$ is the intersection of the unions with $m\geq k$, which belong to $\mathcal{G}_k$. So $B\in\mathcal{G}_\infty$,
and $B=A$ almost everywhere by {prf:ref}`prop-negligible-sets`(4).

(2) Let $H_n$ be the closed subspace of the elements of $L^2(\mu)$ that contain a $\mathcal{G}_n$-measurable function, and let
$f_n=\mathbb{E}(f\mid\mathcal{G}_n)$, which is the projection of $f$ onto $H_n$. Let $m\geq n$. As $H_m\subseteq H_n$, the function $f_m$ is
the projection of $f_n$ onto $H_m$ ({prf:ref}`prop-orthogonal-projection`(7)), and so $\|f_n-f_m\|^2=\|f_n\|^2-\|f_m\|^2$. The numbers
$\|f_n\|^2$ do not increase. So they converge, and $(f_n)$ is a Cauchy sequence. Let $g$ be its limit. For every $n$ the space $H_n$ is
closed and contains $f_m$ for all $m\geq n$. So $g\in H_n$, and there is a $\mathcal{G}_n$-measurable function $g_n$ with $g_n=g$ almost
everywhere. Let $g'(x)=\lim_ng_n(x)$ if this limit exists in $\mathbb{C}$, and $g'(x)=0$ otherwise. For every $k$ the function $g'$ depends
only on the functions $g_n$ with $n\geq k$, and so it is $\mathcal{G}_k$-measurable. Hence $g'$ is $\mathcal{G}_\infty$-measurable. For
almost every $x$ we have $g_n(x)=g(x)$ for all $n$, and so $g'=g$ almost everywhere. For $A\in\mathcal{G}_\infty$ we have
$A\in\mathcal{G}_n$ for every $n$, and hence

$$
\int_Ag'\,d\mu=\lim_{n\to\infty}\int_Af_n\,d\mu=\int_Af\,d\mu .
$$

So $g'=\mathbb{E}(f\mid\mathcal{G}_\infty)$ almost everywhere.
:::

Item (5) of the next proposition explains the name. For an exact endomorphism the images of every set of positive measure fill the space in
the end.

:::{prf:proposition} Rules for exact endomorphisms
:label: prop-rules-for-exact-endomorphisms

Let $T$ be an endomorphism of the probability space $(X,\mathcal{A},\mu)$, and let $S$ be an endomorphism of the probability space
$(Y,\mathcal{B},\nu)$.

1. Let $T'\colon X\to X$ be a measurable map that is equal to $T$ almost everywhere. Then $T'$ is an endomorphism, every set in
   $\mathcal{T}_{T'}$ is equal almost everywhere to a set in $\mathcal{T}_T$, and conversely. In particular $T'$ is exact if and only if $T$
   is.
1. If $T$ is exact and $S$ is a factor of $T$, then $S$ is exact. If $T$ and $S$ are isomorphic modulo null sets, then $S$ is exact if and
   only if $T$ is.
1. For every $k\geq1$ we have $\mathcal{T}_{T^k}=\mathcal{T}_T$. So $T^k$ is exact if and only if $T$ is.
1. Let $T$ be exact, and suppose that every set in $\mathcal{A}$ is equal almost everywhere to a set in $T^{-1}(\mathcal{A})$; for example
   let $T$ be invertible. Then every set in $\mathcal{A}$ has the measure $0$ or $1$.
1. The endomorphism $T$ is exact if and only if $\mu^*(T^n(A))\to1$ as $n\to\infty$ for every $A\in\mathcal{A}$ with $\mu(A)>0$.
:::

:::{prf:proof}
(1) The map $T'$ preserves $\mu$ by {prf:ref}`prop-rules-for-measure-preserving-maps`(2). Let $N\in\mathcal{A}$ be a null set that contains
all points $x$ with $T'(x)\neq T(x)$. If $x$ is not in the null set $\bigcup_{k\in\mathbb{N}}T^{-k}(N)$, then $T'^n(x)=T^n(x)$ for every
$n$, by induction. So $T'^{-n}(A)=T^{-n}(A)$ almost everywhere for all $A\in\mathcal{A}$ and $n\in\mathbb{N}$. A set in $\mathcal{T}_{T'}$
is therefore, for every $n$, equal almost everywhere to a set in $T^{-n}(\mathcal{A})$, and by
{prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1) it is equal almost everywhere to a set in $\mathcal{T}_T$. The converse holds
by symmetry.

(2) Let $\varphi$ be a factor map from $T$ to $S$, and let $B\in\mathcal{T}_S$. For $n\in\mathbb{N}$ let $B=S^{-n}(B_n)$ with
$B_n\in\mathcal{B}$. The map $\varphi$ is a factor map from $T^n$ to $S^n$ ({prf:ref}`prop-rules-for-factor-maps`(3)), and so

$$
\varphi^{-1}(B)=(S^n\circ\varphi)^{-1}(B_n)=(\varphi\circ T^n)^{-1}(B_n)=T^{-n}\big(\varphi^{-1}(B_n)\big)
$$

almost everywhere. By {prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1) the set $\varphi^{-1}(B)$ is equal almost everywhere to a
set in $\mathcal{T}_T$. If $T$ is exact, then $\nu(B)=\mu(\varphi^{-1}(B))\in\{0,1\}$. If $T$ and $S$ are isomorphic modulo null sets, then
each of them is a factor of the other one by {prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation` and
{prf:ref}`prop-factor-maps-defined-almost-everywhere`(2).

(3) The $\sigma$-algebras $T^{-kn}(\mathcal{A})$ with $n\in\mathbb{N}$ form a subsequence of the decreasing sequence of the
$\sigma$-algebras $T^{-n}(\mathcal{A})$, and so they have the same intersection.

(4) Let $A_0\in\mathcal{A}$. By the hypothesis there are $A_1,A_2,\dots$ in $\mathcal{A}$ with $A_n=T^{-1}(A_{n+1})$ almost everywhere for
every $n\in\mathbb{N}$. By induction $A_0=T^{-n}(A_n)$ almost everywhere for every $n$. So $A_0$ is equal almost everywhere to a set in
$\mathcal{T}_T$ by {prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1), and $\mu(A_0)\in\{0,1\}$. If $T$ is invertible, then
$A=T^{-1}(T(A))$ with $T(A)\in\mathcal{A}$ for every $A\in\mathcal{A}$.

(5) Let $T$ be exact, and let $\mu(A)>0$. For $n\in\mathbb{N}$ let $C_n\in\mathcal{A}$ be a set with $T^n(A)\subseteq C_n$ and
$\mu(C_n)=\mu^*(T^n(A))$. Let $B_m=\bigcap_{n\geq m}T^{-n}(C_n)$ and $B=\bigcup_{m\in\mathbb{N}}B_m$. The sets $B_m$ increase with $m$, and
$B_m\in T^{-m}(\mathcal{A})\subseteq T^{-k}(\mathcal{A})$ for $m\geq k$. So $B$ is, for every $k$, the union of the sets $B_m$ with $m\geq
k$ and belongs to $T^{-k}(\mathcal{A})$. Hence $B\in\mathcal{T}_T$. We have $A\subseteq B_0\subseteq B$, and so $\mu(B)>0$ and $\mu(B)=1$.
As $B_m\subseteq T^{-m}(C_m)$, we obtain

$$
\mu^*(T^m(A))=\mu(C_m)=\mu\big(T^{-m}(C_m)\big)\geq\mu(B_m)\to\mu(B)=1 .
$$

Conversely suppose that the condition holds, and let $A\in\mathcal{T}_T$ with $\mu(A)>0$. For $n\in\mathbb{N}$ let $A=T^{-n}(A_n)$ with
$A_n\in\mathcal{A}$. Then $T^n(A)\subseteq A_n$, and so $\mu^*(T^n(A))\leq\mu(A_n)=\mu(A)$. For $n\to\infty$ it follows that $\mu(A)=1$.
:::

(sec-exa-adjoint)=
## Exactness and the adjoint of the Koopman operator

The operator $U_T^*$ averages a function over the preimages of a point (compare {prf:ref}`lem-conditional-measures-on-the-preimages`). Its
powers decide whether $T$ is exact, and it is enough to know them on a set of functions with a dense linear span.

:::{prf:proposition} Exactness and the adjoint of the Koopman operator
:label: prop-exactness-by-the-adjoint

Let $T$ be an endomorphism of the probability space $(X,\mathcal{A},\mu)$, and for $n\in\mathbb{N}$ let $P_n=U_T^n(U_T^*)^n$.

1. The operator $P_n$ is the orthogonal projection of $L^2(\mu)$ onto the image of $U_T^n$, which consists of the elements that contain a
   $T^{-n}(\mathcal{A})$-measurable function. For every $f\in L^2(\mu)$

   $$
     \begin{aligned}
     P_nf&=\mathbb{E}\big(f\mid T^{-n}(\mathcal{A})\big)=\big((U_T^*)^nf\big)\circ T^n,\\
     \|P_nf\|&=\|(U_T^*)^nf\|\leq\|f\| .
     \end{aligned}
   $$

   In particular the numbers $\|(U_T^*)^nf\|$ do not increase with $n$.
1. We have $U_T^*1=1$ and $\int U_T^*f\,d\mu=\int f\,d\mu$ for every $f\in L^2(\mu)$. If $f$ is real, or $f\geq0$, or $0\leq f\leq1$ almost
   everywhere, then $U_T^*f$ has the same property.
1. For every $f\in L^2(\mu)$ we have $P_nf\to\mathbb{E}(f\mid\mathcal{T}_T)$ in $L^2(\mu)$ as $n\to\infty$.
1. The following are equivalent.

   - (a) $T$ is exact.
   - (b) For every $f\in L^2(\mu)$ we have $(U_T^*)^nf\to\int f\,d\mu$ in $L^2(\mu)$ as $n\to\infty$.
   - (c) There is a set $D\subseteq L^2(\mu)$ with a dense linear span such that $(U_T^*)^nf\to\int f\,d\mu$ in $L^2(\mu)$ for every $f\in
     D$.
   - (d) For every $f\in L^2(\mu)$ we have $\mathbb{E}(f\mid T^{-n}(\mathcal{A}))\to\int f\,d\mu$ in $L^2(\mu)$ as $n\to\infty$.
   - (e) The intersection $\bigcap_{n\in\mathbb{N}}U_T^n(L^2(\mu))$ consists of the constant functions.
   - (f) For every $A\in\mathcal{A}$ we have $\sup\{|\mu(A\cap B)-\mu(A)\mu(B)|:B\in T^{-n}(\mathcal{A})\}\to0$ as $n\to\infty$.
:::

:::{prf:proof}
(1) The operator $U_T^n$ is an isometry, and so $(U_T^*)^nU_T^n$ is the identity. Hence $P_n^2=P_n$, and $\langle
P_nf,g\rangle=\langle(U_T^*)^nf,(U_T^*)^ng\rangle=\langle f,P_ng\rangle$ for all $f,g\in L^2(\mu)$. By
{prf:ref}`prop-orthogonal-projection`(6) the operator $P_n$ is the orthogonal projection onto its image. This is the image of $U_T^n$,
because $U_T^n=P_nU_T^n$. The map $T^n$ is a factor map from $T$ to $T$. So by {prf:ref}`thm-koopman-operators-of-factors`(1) the image of
$U_T^nf=f\circ T^n$ consists of the elements of $L^2(\mu)$ that contain a $T^{-n}(\mathcal{A})$-measurable function. The projection onto
this subspace is the conditional expectation ({prf:ref}`thm-conditional-expectation-projection`(2)). The equations for $P_nf$ follow, and
$\|P_nf\|=\|U_T^n(U_T^*)^nf\|=\|(U_T^*)^nf\|$. As a projection does not increase norms, we have $\|(U_T^*)^nf\|\leq\|f\|$. For $n=1$ and the
function $(U_T^*)^nf$ in the place of $f$ this gives $\|(U_T^*)^{n+1}f\|\leq\|(U_T^*)^nf\|$.

(2) We have $U_T1=1$, and so $U_T^*1=U_T^*U_T1=1$ and $\int U_T^*f\,d\mu=\langle U_T^*f,1\rangle=\langle f,U_T1\rangle=\int f\,d\mu$. If $f$
is real, or $f\geq0$, or $0\leq f\leq1$, then $\mathbb{E}(f\mid T^{-1}(\mathcal{A}))=(U_T^*f)\circ T$ has the same property almost
everywhere ({prf:ref}`prop-rules-for-conditional-expectations`). The set of the points at which $U_T^*f$ has the property has the same
measure as its preimage under $T$, and so it is conull.

(3) This is {prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(2) for the $\sigma$-algebras $\mathcal{G}_n=T^{-n}(\mathcal{A})$.

(4) Let (a) hold, and let $f\in L^2(\mu)$ and $c=\int f\,d\mu$. For $A\in\mathcal{T}_T$ we have $\mu(A)\in\{0,1\}$, and in both cases
$\int_Ac\,d\mu=c\,\mu(A)=\int_Af\,d\mu$. So $\mathbb{E}(f\mid\mathcal{T}_T)=c$, and (d) follows from (3). The statements (b) and (d) are
equivalent, because (1) and $U_Tc=c$ give

$$
\Big\|\mathbb{E}\big(f\mid T^{-n}(\mathcal{A})\big)-c\Big\|=\big\|U_T^n\big((U_T^*)^nf-c\big)\big\|=\big\|(U_T^*)^nf-c\big\| .
$$

Clearly (b) implies (c) with $D=L^2(\mu)$. Let (c) hold. The set of the $f\in L^2(\mu)$ with $(U_T^*)^nf\to\int f\,d\mu$ is a linear
subspace. It is closed, since $\|(U_T^*)^nf\|\leq\|f\|$ and $|\int f\,d\mu|\leq\|f\|$ for every $f$. It contains $D$, and so it is
$L^2(\mu)$. This is (b).

Let (d) hold, and let $f$ be in the intersection in (e). Then $P_nf=f$ for every $n$ by (1), and so $f=\int f\,d\mu$. Conversely the
constant functions are in the image of every $U_T^n$. So (e) holds. Let (e) hold, and let $A\in\mathcal{T}_T$. By (1) the function $1_A$ is
in the image of every $U_T^n$. So it is constant almost everywhere, and $\mu(A)\in\{0,1\}$. This is (a).

Let (d) hold, let $A\in\mathcal{A}$, and let $B\in T^{-n}(\mathcal{A})$. By the definition of the conditional expectation and by the
Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`)

$$
\begin{aligned}
|\mu(A\cap B)-\mu(A)\mu(B)|&=\Big|\int_B\big(\mathbb{E}(1_A\mid T^{-n}(\mathcal{A}))-\mu(A)\big)\,d\mu\Big|\\
&\leq\big\|\mathbb{E}(1_A\mid T^{-n}(\mathcal{A}))-\mu(A)\big\| .
\end{aligned}
$$

The right side does not depend on $B$ and tends to $0$. This is (f). Finally let (f) hold, and let $A\in\mathcal{T}_T$. We may take $B=A$
for every $n$, and we obtain $\mu(A)-\mu(A)^2=0$. So (a) holds.
:::

:::{prf:corollary} Products of exact endomorphisms
:label: cor-products-of-exact-endomorphisms

Let $T$ and $S$ be endomorphisms of the probability spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$. The endomorphism $T\times
S\colon(x,y)\mapsto(T(x),S(y))$ of $(X\times Y,\mu\otimes\nu)$ is exact if and only if $T$ and $S$ are exact.
:::

:::{prf:proof}
The projections are factor maps from $T\times S$ to $T$ and to $S$ ({prf:ref}`prop-factor-maps-of-products`(2)). So one direction is
{prf:ref}`prop-rules-for-exact-endomorphisms`(2).

Let $T$ and $S$ be exact. The finite disjoint unions of measurable boxes $A\times B$ form an algebra that generates the $\sigma$-algebra of
the product. By {prf:ref}`thm-approximation-by-generators` and {prf:ref}`thm-density-simple-functions`(3) the functions $1_{A\times B}$ with
$A\in\mathcal{A}$ and $B\in\mathcal{B}$ have a dense linear span in $L^2(\mu\otimes\nu)$. Let $A\in\mathcal{A}$ and $B\in\mathcal{B}$, and
let $u_n=(U_T^*)^n1_A$ and $v_n=(U_S^*)^n1_B$. For all $A'\in\mathcal{A}$ and $B'\in\mathcal{B}$

$$
\begin{aligned}
\big\langle(U_{T\times S}^*)^n1_{A\times B},1_{A'\times B'}\big\rangle
&=\mu\big(A\cap T^{-n}(A')\big)\,\nu\big(B\cap S^{-n}(B')\big)\\
&=\langle u_n,1_{A'}\rangle\langle v_n,1_{B'}\rangle .
\end{aligned}
$$

By Fubini's theorem ({prf:ref}`thm-fubini`) the right side is the inner product of the function $(x,y)\mapsto u_n(x)v_n(y)$ with
$1_{A'\times B'}$. So $(U_{T\times S}^*)^n1_{A\times B}$ is this function, because both have the same inner products with a family of
functions that has a dense linear span. By {prf:ref}`prop-exactness-by-the-adjoint`(4) we have $u_n\to\mu(A)$ and $v_n\to\nu(B)$ in norm,
and

$$
\begin{aligned}
\|u_n(x)v_n(y)-\mu(A)\nu(B)\|&\leq\|(u_n(x)-\mu(A))\,v_n(y)\|+\|\mu(A)\,(v_n(y)-\nu(B))\|\\
&\leq\|u_n-\mu(A)\|+\|v_n-\nu(B)\| ,
\end{aligned}
$$

since $\|v_n\|\leq1$ and $\mu(A)\leq1$. So $T\times S$ satisfies condition (c) of {prf:ref}`prop-exactness-by-the-adjoint`(4) with the
functions $1_{A\times B}$.
:::

(sec-exa-mixing)=
## Mixing, entropy, and examples

The estimate in {prf:ref}`prop-exactness-by-the-adjoint`(4)(f) is uniform in $B$. This is why an exact endomorphism is not only mixing but
mixing of every order.

:::{prf:proposition} Exact endomorphisms are mixing and have positive entropy
:label: prop-exact-endomorphisms-are-mixing

Let $T$ be an exact endomorphism of the probability space $(X,\mathcal{A},\mu)$.

1. The map $T$ is mixing of every order. In particular it is mixing and ergodic.
1. Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$ and $h_\mu(T,\xi)=0$. Then every atom of $\xi$ has the measure $0$ or
   $1$. In particular $T$ has completely positive entropy, and $h_\mu(T)>0$ if there is a set $A\in\mathcal{A}$ with $0<\mu(A)<1$.
:::

:::{prf:proof}
(1) We show by induction on $k$ that $T$ is mixing of order $k$. For $k=0$ this holds by {prf:ref}`prop-mixing-of-order-zero-and-one`. Let
$k\geq1$, and let $A_0,\dots,A_k\in\mathcal{A}$. For $n\in\mathbb{N}$ let $\varepsilon_n$ be the supremum of $|\mu(A_0\cap
B)-\mu(A_0)\mu(B)|$ over the sets $B\in T^{-n}(\mathcal{A})$. By {prf:ref}`prop-exactness-by-the-adjoint`(4) we have $\varepsilon_n\to0$.
Let $n_1\leq\dots\leq n_k$ be natural numbers, and let

$$
B=A_1\cap T^{-(n_2-n_1)}(A_2)\cap\dots\cap T^{-(n_k-n_1)}(A_k) .
$$

Then $T^{-n_1}(B)=T^{-n_1}(A_1)\cap\dots\cap T^{-n_k}(A_k)$, and so

$$
\Big|\mu\big(A_0\cap T^{-n_1}(A_1)\cap\dots\cap T^{-n_k}(A_k)\big)-\mu(A_0)\mu(B)\Big|\leq\varepsilon_{n_1} .
$$

If $n_1$ and the differences $n_{i+1}-n_i$ with $1\leq i<k$ tend to infinity, then $\varepsilon_{n_1}\to0$, and
$\mu(B)\to\mu(A_1)\cdots\mu(A_k)$ because $T$ is mixing of order $k-1$. So $T$ is mixing of order $k$. Mixing of order $1$ is mixing
({prf:ref}`prop-mixing-of-order-zero-and-one`).

If $A$ is almost invariant, then $A$ is equal almost everywhere to a set $A'\in\mathcal{A}$, and $A'=T^{-n}(A')$ almost everywhere for every
$n$. By {prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1) the set $A'$ is equal almost everywhere to a set in $\mathcal{T}_T$,
and so its measure is $0$ or $1$. Hence $T$ is ergodic.

(2) For $n\in\mathbb{N}$ let $\mathcal{S}_n$ be the $\sigma$-algebra that is generated by the sets $T^{-k}(A)$ with $k\geq n$ and
$A\in\sigma(\xi)$. Then $\mathcal{S}_n=T^{-n}(\mathcal{S}_0)$ ({prf:ref}`prop-measurable-maps`(3)). By
{prf:ref}`cor-zero-entropy-and-the-future`(1) every atom of $\xi$ is equal almost everywhere to a set in $\mathcal{S}_1$. The sets in
$\mathcal{A}$ that are equal almost everywhere to a set in $\mathcal{S}_1$ form a $\sigma$-algebra
({prf:ref}`lem-sigma-algebras-modulo-null-sets`(1)). It contains $\sigma(\xi)$ and $\mathcal{S}_1$, and so it contains $\mathcal{S}_0$. We
take preimages under $T^n$ and see that every set in $\mathcal{S}_n$ is equal almost everywhere to a set in $\mathcal{S}_{n+1}$. So every
atom $A$ of $\xi$ is, for every $n$, equal almost everywhere to a set in $\mathcal{S}_n\subseteq T^{-n}(\mathcal{A})$. By
{prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1) it is equal almost everywhere to a set in $\mathcal{T}_T$, and
$\mu(A)\in\{0,1\}$.

If $0<\mu(A)<1$, then this shows that $h_\mu(T,\{A,X\setminus A\})>0$, because a partition into two sets has finite entropy. So $T$ has
completely positive entropy, and $h_\mu(T)\geq h_\mu(T,\{A,X\setminus A\})>0$.
:::

:::{prf:example} Exact endomorphisms, and mixing maps that are not exact
:label: ex-one-sided-bernoulli-shift-exact

1. For every probability space $(E,\mathcal{E},\nu)$ the one-sided Bernoulli shift $\sigma$ with the base $(E,\nu)$ is exact. For
   $n\in\mathbb{N}$ let $\mathcal{E}_n$ be the $\sigma$-algebra on $E^{\mathbb{N}}$ of the sets that depend only on the letter $x_n$. These
   $\sigma$-algebras are independent for the measure $\nu^{\mathbb{N}}$. The preimages under $\sigma^n$ of the measurable sets form the
   $\sigma$-algebra that is generated by all $\mathcal{E}_m$ with $m\geq n$. So the sets in the tail $\sigma$-algebra of $\sigma$ are the
   tail events of the sequence $\mathcal{E}_0,\mathcal{E}_1,\dots$ ({prf:ref}`def-tail-sigma-algebra`). By Kolmogorov's zero-one law
   ({prf:ref}`thm-kolmogorov-zero-one`) they have the measure $0$ or $1$.
1. The doubling map $D(u)=2u$ of $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ is exact for the Haar probability measure. By
   {prf:ref}`cor-doubling-map-and-bernoulli-shift` it is isomorphic modulo null sets to the one-sided Bernoulli shift for a fair coin, and
   we can apply (1) and {prf:ref}`prop-rules-for-exact-endomorphisms`(2).
1. The Gauss map $G$ is exact for the Gauss measure $\gamma$, which it preserves ({prf:ref}`thm-invariance-of-the-gauss-measure`). Let $C$
   be a set in the tail $\sigma$-algebra of $G$ with $\gamma(C)>0$, and for $n\in\mathbb{N}$ let $C=G^{-n}(C_n)$ with a Borel set $C_n$. The
   density of $\gamma$ is at most $\frac1{\log2}$, and so Lebesgue measure $\lambda$ satisfies
   $\lambda(C_n)\geq(\log2)\,\gamma(C_n)=(\log2)\,\gamma(C)$. For the set $\Delta$ of the irrational numbers with $n$ given first partial
   quotients, {prf:ref}`prop-distortion-of-the-gauss-map` gives

   $$
     \lambda(\Delta\cap C)=\lambda\big(\Delta\cap G^{-n}(C_n)\big)\geq\tfrac12\,\lambda(\Delta)\,\lambda(C_n)
     \geq\tfrac{\log2}2\,\gamma(C)\,\lambda(\Delta) .
   $$

   This holds for all $n$ and all $\Delta$. So $\lambda(C)=1$ by {prf:ref}`lem-sets-with-a-proportion-of-every-cylinder`, and $\gamma(C)=1$
   because $\gamma$ and $\lambda$ have the same null sets ({prf:ref}`prop-null-sets-of-the-gauss-measure`).
1. A two-sided Bernoulli shift is a K-automorphism, and hence mixing of every order ({prf:ref}`thm-bernoulli-shifts-are-kolmogorov` and
   {prf:ref}`thm-kolmogorov-automorphisms-are-mixing`). It is invertible. So it is exact only if every measurable subset of its base has the
   probability $0$ or $1$ ({prf:ref}`prop-rules-for-exact-endomorphisms`(4)).
1. Let $\sigma$ and $\tau$ be the one-sided and the two-sided Bernoulli shift for a fair coin. The product $\sigma\times\tau$ is mixing of
   every order, it has completely positive entropy, it is not isomorphic modulo null sets to an invertible map, and it is not exact. To see
   this, let $\pi$ be the map that takes a sequence $((a_n,b_n))_{n\in\mathbb{Z}}$ of pairs to the pair of the sequences
   $(a_n)_{n\in\mathbb{N}}$ and $(b_n)_{n\in\mathbb{Z}}$. It is a factor map from the two-sided Bernoulli shift $\varrho$ whose base is
   $\{0,1\}^2$ with the uniform distribution to $\sigma\times\tau$. As $\varrho$ is a K-automorphism, $\sigma\times\tau$ is mixing of every
   order ({prf:ref}`thm-factors-and-higher-order-mixing`(1)). For a measurable set $C$ whose measure is neither $0$ nor $1$ the entropy of
   $\sigma\times\tau$ for $C$ and its complement is the entropy of $\varrho$ for $\pi^{-1}(C)$ and its complement
   ({prf:ref}`thm-measure-entropy-of-factors`(1)), and it is positive
   ({prf:ref}`thm-kolmogorov-automorphisms-and-the-pinsker-sigma-algebra`(1)). The set of the pairs $(x,y)$ with $x_0=1$ is independent of
   all preimages of measurable sets under $\sigma\times\tau$, and its measure is $\frac12$. So it is not equal almost everywhere to such a
   preimage, whereas for a map that is isomorphic modulo null sets to an invertible one every measurable set is. Finally $\tau$ is a factor
   of $\sigma\times\tau$ ({prf:ref}`prop-factor-maps-of-products`(2)), and it is not exact by (4). So $\sigma\times\tau$ is not exact by
   {prf:ref}`prop-rules-for-exact-endomorphisms`(2).
:::

(sec-exa-natural-extensions)=
## Natural extensions

An endomorphism of a standard probability space is always a factor of an invertible one. Among the invertible maps with this property there
is a smallest one. A point of its space is a point of $X$ together with a possible past.

:::{prf:definition} Natural extension
:label: def-natural-extension

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$, and let $\mathcal{A}$ be the $\sigma$-algebra of the Borel sets of
$X$.

1. An *invertible extension* of $T$ is a quadruple $(Y,\nu,S,\pi)$ that consists of a standard probability space $(Y,\nu)$, an invertible
   endomorphism $S$ of $(Y,\nu)$, and a factor map $\pi\colon Y\to X$ from $S$ to $T$.
1. An invertible extension $(Y,\nu,S,\pi)$ of $T$ is a *natural extension* of $T$ if every measurable subset of $Y$ is equal almost
   everywhere to a set in the $\sigma$-algebra that is generated by the sets $S^n(\pi^{-1}(A))$ with $n\in\mathbb{N}$ and $A\in\mathcal{A}$.
   We also say that $S$ is a natural extension of $T$.
1. The *space of histories* of $T$ is the set

   $$
   \hat X=\big\{(x_n)_{n\in\mathbb{N}}\in X^{\mathbb{N}}:T(x_{n+1})=x_n\text{ for every }n\in\mathbb{N}\big\} .
   $$

   Let $\hat T\colon\hat X\to\hat X$ and $\hat\pi\colon\hat X\to X$ be the maps with $\hat T(x_0,x_1,x_2,\dots)=(T(x_0),x_0,x_1,\dots)$ and
   $\hat\pi(x_0,x_1,x_2,\dots)=x_0$.
:::

The set $S^n(\pi^{-1}(A))$ is the preimage of $A$ under the map $\pi\circ S^{-n}$. So the condition in (2) says that the observations
$\pi(S^{-n}(y))$ of the past determine the point $y$, up to null sets.

:::{prf:theorem} Existence and uniqueness of the natural extension
:label: thm-natural-extension

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$.

1. The space $\hat X$ is a Borel subset of $X^{\mathbb{N}}$, and $\hat T$ is a bijective map of $\hat X$ onto itself that is measurable
   together with its inverse $(x_0,x_1,x_2,\dots)\mapsto(x_1,x_2,\dots)$. There is exactly one probability measure $\hat\mu$ on the Borel
   sets of $\hat X$ such that $\hat T$ preserves $\hat\mu$ and $\hat\pi_{*}\hat\mu=\mu$. The quadruple $(\hat X,\hat\mu,\hat T,\hat\pi)$ is
   a natural extension of $T$.
1. Let $(Y,\nu,S,\pi)$ be an invertible extension of $T$. There is a factor map $\varphi\colon Y\to\hat X$ from $S$ to $\hat T$ with
   $\hat\pi\circ\varphi=\pi$ almost everywhere, and any two such maps are equal almost everywhere. For almost every $y\in Y$ we have
   $\varphi(y)=(\pi(S^{-n}(y)))_{n\in\mathbb{N}}$. The extension $(Y,\nu,S,\pi)$ is a natural extension of $T$ if and only if $\varphi$
   restricts to an isomorphism modulo null sets from $S$ to $\hat T$ between conull sets.
1. Let $(Y,\nu,S,\pi)$ and $(Y',\nu',S',\pi')$ be natural extensions of $T$. There is exactly one $\theta\in\operatorname{Iso}(Y,Y')$ with
   $\pi'\circ\theta=\pi$ and $\theta\circ S=S'\circ\theta$ almost everywhere. In particular $S$ and $S'$ are isomorphic modulo null sets.
:::

:::{prf:proof}
(1) The diagonal of $X\times X$ is a Borel set, because $X$ is a standard Borel space. So each condition $T(x_{n+1})=x_n$ defines a Borel
subset of $X^{\mathbb{N}}$, and $\hat X$ is the intersection of these sets. Hence $\hat X$ is a standard Borel space
({prf:ref}`cor-borel-subspace-standard`). For $(x_n)\in\hat X$ the sequence $(T(x_0),x_0,x_1,\dots)$ is in $\hat X$, and so is
$(x_1,x_2,\dots)$. The two maps are inverse to each other on $\hat X$, because $T(x_1)=x_0$, and their coordinates are measurable.

For $n\in\mathbb{N}$ let $q_n\colon X\to X^{n+1}$ be the map with

$$
q_n(x)=\big(T^n(x),T^{n-1}(x),\dots,T(x),x\big) ,
$$

and let $Q_n$ be the image of $\mu$ under $q_n$. The map $X^{n+2}\to X^{n+1}$ that omits the last coordinate takes $q_{n+1}(x)$ to
$q_n(T(x))$. As $T$ preserves $\mu$, the image of $Q_{n+1}$ is $Q_n$. By {prf:ref}`cor-projective-sequences-on-standard-borel-spaces` there
is exactly one probability measure $P$ on $X^{\mathbb{N}}$ whose image under $(x_k)\mapsto(x_0,\dots,x_n)$ is $Q_n$ for every $n$. Under
$Q_{n+1}$ almost every point $(x_0,\dots,x_{n+1})$ satisfies $T(x_{n+1})=x_n$. So $P(\hat X)=1$. Let $\hat\mu$ be the restriction of $P$ to
the Borel sets of $\hat X$. Then $\hat\pi_{*}\hat\mu=Q_0=\mu$. The map $X^{n+2}\to X^{n+1}$ that omits the first coordinate takes
$q_{n+1}(x)$ to $q_n(x)$, and so the image of $Q_{n+1}$ under it is $Q_n$. Hence the image of $P$ under the map
$(x_0,x_1,\dots)\mapsto(x_1,x_2,\dots)$ has the same finite-dimensional images $Q_n$ as $P$, and it is equal to $P$. So $\hat T^{-1}$
preserves $\hat\mu$, and $\hat T$ does so by {prf:ref}`prop-rules-for-measure-preserving-maps`(4).

Let $\varrho$ be a probability measure on $\hat X$ that is invariant under $\hat T$ and satisfies $\hat\pi_{*}\varrho=\mu$. For $x\in\hat X$
we have $x_n=\hat\pi(\hat T^{-n}(x))$. So the image of $\varrho$ under $x\mapsto x_n$ is $\mu$. Since $(x_0,\dots,x_n)=q_n(x_n)$, the image
of $\varrho$ under $x\mapsto(x_0,\dots,x_n)$ is $Q_n$. By the uniqueness of $P$ we have $\varrho=\hat\mu$.

For $x\in\hat X$ we have $\hat\pi(\hat T(x))=T(x_0)=T(\hat\pi(x))$. The preimages of the Borel sets of $X$ under the coordinates
$x_n=\hat\pi(\hat T^{-n}(x))$ generate the Borel sets of $\hat X$. So $(\hat X,\hat\mu,\hat T,\hat\pi)$ is a natural extension of $T$.

(2) Let $Y_1$ be the set of the points $y\in Y$ with $\pi(S^{-n}(y))=T(\pi(S^{-n-1}(y)))$ for every $n\in\mathbb{N}$. Since $\pi\circ
S=T\circ\pi$ almost everywhere and $S^{-1}$ preserves $\nu$, the set $Y_1$ is conull. Let $\varphi(y)=(\pi(S^{-n}(y)))_{n\in\mathbb{N}}$ for
$y\in Y_1$, and let $\varphi$ be constant with a value in $\hat X$ on $Y\setminus Y_1$. This is a measurable map $Y\to\hat X$ with
$\hat\pi\circ\varphi=\pi$ on $Y_1$. Let $y\in Y_1$ with $S(y)\in Y_1$, which holds for almost every $y$. Then $\pi(S(y))=T(\pi(y))$ by the
condition for $S(y)$ and $n=0$, and so

$$
\begin{aligned}
\varphi(S(y))&=\big(\pi(S(y)),\pi(y),\pi(S^{-1}(y)),\dots\big)\\
&=\big(T(\pi(y)),\pi(y),\pi(S^{-1}(y)),\dots\big)=\hat T(\varphi(y)) .
\end{aligned}
$$

Hence $\hat T$ preserves $\varphi_{*}\nu$ ({prf:ref}`prop-images-of-invariant-measures`), and $\hat\pi_{*}\varphi_{*}\nu=\pi_{*}\nu=\mu$. By
(1) we have $\varphi_{*}\nu=\hat\mu$, and $\varphi$ is a factor map.

Let $\varphi'$ be any factor map from $S$ to $\hat T$ with $\hat\pi\circ\varphi'=\pi$ almost everywhere. Then $\varphi'\circ S^n=\hat
T^n\circ\varphi'$ almost everywhere ({prf:ref}`prop-rules-for-factor-maps`(3)), and so $\varphi'\circ S^{-n}=\hat T^{-n}\circ\varphi'$
almost everywhere, because $S^{-n}$ preserves $\nu$. For almost every $y$ the coordinate of $\varphi'(y)$ with the number $n$ is therefore
$\hat\pi(\hat T^{-n}(\varphi'(y)))=\hat\pi(\varphi'(S^{-n}(y)))=\pi(S^{-n}(y))$. This holds for all $n$ and almost every $y$ at once, and so
$\varphi'=\varphi$ almost everywhere.

Let $\mathcal{G}$ be the $\sigma$-algebra on $Y$ that is generated by the sets $(\pi\circ S^{-n})^{-1}(A)$ with $n\in\mathbb{N}$ and Borel
sets $A\subseteq X$. The preimages under $\varphi$ of the Borel sets of $\hat X$ form the $\sigma$-algebra that is generated by the
preimages of the Borel sets $A\subseteq X$ under the coordinates of $\varphi$ ({prf:ref}`prop-measurable-maps`(3)). These coordinates are
equal almost everywhere to the maps $\pi\circ S^{-n}$. So by {prf:ref}`lem-sigma-algebras-modulo-null-sets`(1) every set in one of the two
$\sigma$-algebras is equal almost everywhere to a set in the other one. Hence $(Y,\nu,S,\pi)$ is a natural extension if and only if every
measurable subset of $Y$ is equal almost everywhere to $\varphi^{-1}(B)$ with a Borel set $B\subseteq\hat X$. By
{prf:ref}`thm-factor-maps-that-are-isomorphisms` this holds if and only if $\varphi$ restricts to an isomorphism modulo null sets between
conull sets.

(3) Let $\varphi\colon Y\to\hat X$ and $\varphi'\colon Y'\to\hat X$ be the maps of (2). They represent elements of
$\operatorname{Iso}(Y,\hat X)$ and $\operatorname{Iso}(Y',\hat X)$. Let $\theta=\varphi'^{-1}\circ\varphi$. Then
$\varphi'\circ\theta=\varphi$, and almost everywhere $\pi'\circ\theta=\hat\pi\circ\varphi'\circ\theta=\hat\pi\circ\varphi=\pi$ and

$$
\varphi'\circ\theta\circ S=\varphi\circ S=\hat T\circ\varphi=\hat T\circ\varphi'\circ\theta=\varphi'\circ S'\circ\theta .
$$

Hence $\theta\circ S=S'\circ\theta$. If $\theta$ is any element of $\operatorname{Iso}(Y,Y')$ with the two properties, then
$\varphi'\circ\theta$ is a factor map from $S$ to $\hat T$ with $\hat\pi\circ\varphi'\circ\theta=\pi'\circ\theta=\pi$ almost everywhere. By
(2) we have $\varphi'\circ\theta=\varphi$, and so $\theta=\varphi'^{-1}\circ\varphi$. The maps $S$ and $S'$ are both isomorphic to $\hat T$
modulo null sets, and hence to each other ({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`).
:::

:::{prf:proposition} Common properties of a map and its natural extension
:label: prop-invariants-of-the-natural-extension

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$, and let $(Y,\nu,S,\pi)$ be a natural extension of $T$.

1. Let $B_1,\dots,B_k\subseteq Y$ be measurable, and let $\varepsilon>0$. There are $n\in\mathbb{N}$ and measurable sets
   $A_1,\dots,A_k\subseteq X$ with $\nu(S^{-n}(B_i)\mathbin{\triangle}\pi^{-1}(A_i))<\varepsilon$ for $1\leq i\leq k$.
1. We have $h_\nu(S)=h_\mu(T)$.
1. The map $S$ is ergodic if and only if $T$ is.
1. For every $k\in\mathbb{N}$ the map $S$ is mixing of order $k$ if and only if $T$ is. In particular $S$ is mixing if and only if $T$ is.
:::

:::{prf:proof}
Let $\mathcal{A}$ be the $\sigma$-algebra of the Borel sets of $X$, and let $\mathcal{K}$ be the $\sigma$-algebra of the measurable subsets
of $Y$ that are equal almost everywhere to a set in $\pi^{-1}(\mathcal{A})$ ({prf:ref}`lem-sigma-algebras-modulo-null-sets`(1)). If
$B=\pi^{-1}(A)$ almost everywhere, then

$$
S^{-1}(B)=S^{-1}(\pi^{-1}(A))=\pi^{-1}(T^{-1}(A))\quad\text{almost everywhere.}
$$ (eq-exa-shifted-past)

So $S^{-1}(\mathcal{K})\subseteq\mathcal{K}$, and the $\sigma$-algebras $S^n(\mathcal{K})$ increase with $n\in\mathbb{N}$. Let $\mathcal{R}$
be their union, which is an algebra of sets. As $S$ is a natural extension, every measurable subset of $Y$ is equal almost everywhere to a
set in $\sigma(\mathcal{R})$.

(1) By {prf:ref}`lem-sigma-algebras-modulo-null-sets`(2) there are sets $R_i\in\mathcal{R}$ with
$\nu(B_i\mathbin{\triangle}R_i)<\varepsilon$, and there is an $n$ with $R_i\in S^n(\mathcal{K})$ for all $i$. So $S^{-n}(R_i)\in\mathcal{K}$
is equal almost everywhere to a set $\pi^{-1}(A_i)$, and
$\nu(S^{-n}(B_i)\mathbin{\triangle}\pi^{-1}(A_i))=\nu(S^{-n}(B_i\mathbin{\triangle}R_i))<\varepsilon$.

(2) We have $h_\mu(T)\leq h_\nu(S)$ by {prf:ref}`thm-measure-entropy-of-factors`(2). By
{prf:ref}`cor-entropy-along-increasing-sigma-algebras` the entropy $h_\nu(S)$ is the supremum of the numbers $h_\nu(S,\xi)$ for the finite
partitions $\xi=(B_1,\dots,B_k)$ of $Y$ whose atoms belong to $S^n(\mathcal{K})$ for some $n$. For such a partition there are
$A_i\in\mathcal{A}$ with $S^{-n}(B_i)=\pi^{-1}(A_i)$ almost everywhere. As $\pi$ is measure-preserving, the sets $A_i$ are disjoint and
cover $X$ up to null sets. So there is a partition $\eta=(A_1',\dots,A_k')$ of $X$ with $A_i'=A_i$ almost everywhere, and the atoms of
$S^{-n}\xi$ and $\pi^{-1}\eta$ are equal almost everywhere. The entropy with respect to a partition depends only on the measures of
intersections of preimages of the atoms, and so by {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(4) and
{prf:ref}`thm-measure-entropy-of-factors`(1)

$$
h_\nu(S,\xi)=h_\nu(S,S^{-n}\xi)=h_\nu(S,\pi^{-1}\eta)=h_\mu(T,\eta)\leq h_\mu(T) .
$$

(3) If $S$ is ergodic, then so is its factor $T$ ({prf:ref}`prop-factors-of-ergodic-maps`(1)). Let $T$ be ergodic, and let $B\subseteq Y$ be
an almost invariant set. We may assume that $B$ is measurable, since it is equal almost everywhere to a measurable set. Let $\varepsilon>0$.
As $S^{-n}(B)=B$ almost everywhere for every $n$, by (1) there is $A\in\mathcal{A}$ with $\nu(B\mathbin{\triangle}\pi^{-1}(A))<\varepsilon$.
So by {prf:ref}`lem-sigma-algebras-modulo-null-sets`(1), with the functions $1_{\pi^{-1}(A)}$, the set $B$ is equal almost everywhere to a
set $\pi^{-1}(A)$ with $A\in\mathcal{A}$. By {eq}`eq-exa-shifted-past` we have $\pi^{-1}(T^{-1}(A))=S^{-1}(B)=B=\pi^{-1}(A)$ almost
everywhere, and hence $T^{-1}(A)=A$ almost everywhere. So $\nu(B)=\mu(A)\in\{0,1\}$.

(4) If $S$ is mixing of order $k$, then so is $T$ ({prf:ref}`thm-factors-and-higher-order-mixing`(1)). Let $T$ be mixing of order $k$, let
$B_0,\dots,B_k\subseteq Y$ be measurable, and let $\varepsilon>0$. Let $n$ and $A_0,\dots,A_k$ be as in (1). Let $n_0=0$, and let
$n_1\leq\dots\leq n_k$ be natural numbers. If one set of a finite intersection is replaced by another one, then the measure of the
intersection changes at most by the measure of the symmetric difference of the two sets. As $S$ preserves $\nu$ and $\pi$ is a factor map
from $S^{n_i}$ to $T^{n_i}$, we obtain

$$
\begin{aligned}
\nu\Big(\bigcap_{i=0}^kS^{-n_i}(B_i)\Big)&=\nu\Big(\bigcap_{i=0}^kS^{-n_i}\big(S^{-n}(B_i)\big)\Big),\\
\mu\Big(\bigcap_{i=0}^kT^{-n_i}(A_i)\Big)&=\nu\Big(\bigcap_{i=0}^kS^{-n_i}\big(\pi^{-1}(A_i)\big)\Big),
\end{aligned}
$$

and the two numbers differ at most by $(k+1)\varepsilon$. In the same way the products $\prod_i\nu(B_i)$ and $\prod_i\mu(A_i)$ differ at
most by $(k+1)\varepsilon$, because $|\nu(B_i)-\mu(A_i)|<\varepsilon$ and all factors are at most $1$. If $n_1$ and the differences
$n_{i+1}-n_i$ with $1\leq i<k$ are large enough, then the second number differs from $\prod_i\mu(A_i)$ by less than $\varepsilon$, and so

$$
\Big|\nu\Big(\bigcap_{i=0}^kS^{-n_i}(B_i)\Big)-\prod_{i=0}^k\nu(B_i)\Big|<(2k+3)\,\varepsilon .
$$

The last statement is the case $k=1$ ({prf:ref}`prop-mixing-of-order-zero-and-one`).
:::

:::{prf:example} Natural extensions
:label: ex-natural-extensions

1. Let $E$ be a standard Borel space, let $m$ be a probability measure on $E^{\mathbb{N}}$ that is invariant under the shift, and let $\hat
   m$ be its two-sided extension on $E^{\mathbb{Z}}$ ({prf:ref}`prop-two-sided-extension-of-an-invariant-measure`). With the map
   $\pi\colon(x_k)_{k\in\mathbb{Z}}\mapsto(x_k)_{k\in\mathbb{N}}$ the two-sided shift $\sigma$ with the measure $\hat m$ is a natural
   extension of the one-sided shift with the measure $m$. Indeed $\pi$ takes $\hat m$ to $m$ and satisfies $\pi\circ\sigma=\sigma\circ\pi$.
   The map $\pi\circ\sigma^{-n}$ takes $x$ to the sequence $(x_{k-n})_{k\in\mathbb{N}}$. So the preimages of the Borel sets under these maps
   with $n\in\mathbb{N}$ generate the Borel sets of $E^{\mathbb{Z}}$. For example let $m$ be the product measure $\nu^{\mathbb{N}}$ of a
   probability measure $\nu$ on $E$. The product measure $\nu^{\mathbb{Z}}$ is invariant under the shift, and its image under $\pi$ is $m$.
   So it is $\hat m$, and the two-sided Bernoulli shift with the base $(E,\nu)$ is a natural extension of the one-sided one.
1. If $T$ is invertible, then $T$ with the identity map of $X$ is a natural extension of $T$.
1. The space of histories of the doubling map $D$ of $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ is the closed subgroup
   $\{(u_n)\in\mathbb{T}^{\mathbb{N}}:2u_{n+1}=u_n\text{ for every }n\}$ of $\mathbb{T}^{\mathbb{N}}$. The map $\hat D$ takes $(u_n)$ to
   $(2u_0,u_0,u_1,\dots)=(2u_0,2u_1,2u_2,\dots)$. So on this compact group multiplication by $2$ is invertible.
:::

:::{prf:proposition} Natural extensions and K-automorphisms
:label: prop-natural-extension-of-an-exact-endomorphism

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$ with the Borel sets $\mathcal{A}$, let $(Y,\nu,S,\pi)$ be a natural
extension of $T$, and let $\mathcal{K}$ be the $\sigma$-algebra of the measurable subsets of $Y$ that are equal almost everywhere to a set
in $\pi^{-1}(\mathcal{A})$.

1. The $\sigma$-algebra $\mathcal{K}$ is exhaustive for $S$. A measurable set $B\subseteq Y$ belongs to the remote future
   $\bigcap_{n\in\mathbb{N}}S^{-n}(\mathcal{K})$ if and only if it is equal almost everywhere to $\pi^{-1}(A)$ with a set
   $A\in\mathcal{T}_T$.
1. The map $T$ is exact if and only if the remote future of $\mathcal{K}$ is trivial. If $T$ is exact, then $S$ is a K-automorphism.
1. The map $S$ is a K-automorphism if and only if $T$ has completely positive entropy.
1. Let $R$ be a K-automorphism of a standard probability space $(Z,\varrho)$, and let $\mathcal{L}$ be an exhaustive $\sigma$-algebra for
   $R$ whose remote future is trivial. Then there are an exact endomorphism $T'$ of a standard probability space $(X',\mu')$ and a factor
   map $\pi'$ from $R$ to $T'$ such that $(Z,\varrho,R,\pi')$ is a natural extension of $T'$ and such that every set in $\mathcal{L}$ is
   equal almost everywhere to the preimage of a Borel set under $\pi'$, and conversely. So every K-automorphism of a standard probability
   space is a natural extension of an exact endomorphism.
:::

:::{prf:proof}
(1) The family $\mathcal{K}$ is a $\sigma$-algebra by {prf:ref}`lem-sigma-algebras-modulo-null-sets`(1). If $B=\pi^{-1}(A)$ almost
everywhere, then $S^{-1}(B)=\pi^{-1}(T^{-1}(A))$ almost everywhere. So $S^{-1}(\mathcal{K})\subseteq\mathcal{K}$. As
$\pi^{-1}(\mathcal{A})\subseteq\mathcal{K}$, the second condition of {prf:ref}`def-exhaustive-sigma-algebra` follows from
{prf:ref}`def-natural-extension`(2). So $\mathcal{K}$ is exhaustive.

The map $\pi$ is a factor map from $S^n$ to $T^n$ ({prf:ref}`prop-rules-for-factor-maps`(3)). So $S^{-n}(\pi^{-1}(A))=\pi^{-1}(T^{-n}(A))$
almost everywhere for every $A\in\mathcal{A}$. Let $B$ be in the remote future. For every $n\in\mathbb{N}$ there is $A_n\in\mathcal{A}$ with
$S^n(B)=\pi^{-1}(A_n)$ almost everywhere, and hence $B=\pi^{-1}(T^{-n}(A_n))$ almost everywhere. In particular $B=\pi^{-1}(A_0)$ almost
everywhere, and $A_0=T^{-n}(A_n)$ almost everywhere for every $n$, because $\pi$ is measure-preserving. By
{prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1) there is $A\in\mathcal{T}_T$ with $A=A_0$ almost everywhere, and
$B=\pi^{-1}(A)$ almost everywhere. Conversely let $B=\pi^{-1}(A)$ almost everywhere with $A\in\mathcal{T}_T$, and for $n\in\mathbb{N}$ let
$A=T^{-n}(A_n)$ with $A_n\in\mathcal{A}$. Then $B=S^{-n}(\pi^{-1}(A_n))$ almost everywhere, and so $S^n(B)=\pi^{-1}(A_n)$ almost everywhere.
Hence $S^n(B)\in\mathcal{K}$ and $B\in S^{-n}(\mathcal{K})$ for every $n$.

(2) By (1) the measures of the sets in the remote future of $\mathcal{K}$ are the numbers $\nu(\pi^{-1}(A))=\mu(A)$ with
$A\in\mathcal{T}_T$. This proves the equivalence. If $T$ is exact, then $\mathcal{K}$ is an exhaustive $\sigma$-algebra for $S$ with a
trivial remote future, and so $S$ is a K-automorphism ({prf:ref}`def-kolmogorov-automorphism`).

(3) For $A\in\mathcal{A}$ we have $h_\nu(S,\{\pi^{-1}(A),Y\setminus\pi^{-1}(A)\})=h_\mu(T,\{A,X\setminus A\})$ by
{prf:ref}`thm-measure-entropy-of-factors`(1). Let $S$ be a K-automorphism. If $h_\mu(T,\{A,X\setminus A\})=0$, then
$\pi^{-1}(A)\in\Pi_\nu(S)$, and $\mu(A)=\nu(\pi^{-1}(A))\in\{0,1\}$ by
{prf:ref}`thm-kolmogorov-automorphisms-and-the-pinsker-sigma-algebra`(1). So $T$ has completely positive entropy. Conversely let $T$ have
completely positive entropy, and let $B\in\Pi_\nu(S)$. By {prf:ref}`prop-tails-of-exhaustive-sigma-algebras` the set $B$ is equal almost
everywhere to a set in the remote future of $\mathcal{K}$, and so by (1) to a set $\pi^{-1}(A)$ with $A\in\mathcal{A}$. The entropies for
sets that are equal almost everywhere agree. Hence $h_\mu(T,\{A,X\setminus A\})=h_\nu(S,\{B,Y\setminus B\})=0$, and
$\nu(B)=\mu(A)\in\{0,1\}$. By {prf:ref}`thm-kolmogorov-automorphisms-and-the-pinsker-sigma-algebra`(2) the map $S$ is a K-automorphism.

(4) As $R^{-1}(\mathcal{L})\subseteq\mathcal{L}$, {prf:ref}`thm-factors-given-by-sigma-algebras` gives a standard Borel space $X'$, a
measurable map $T'\colon X'\to X'$, and a measurable map $\pi'\colon Z\to X'$ with $\pi'\circ R=T'\circ\pi'$ such that every set in
$\mathcal{L}$ is equal almost everywhere to $(\pi')^{-1}(A)$ with a Borel set $A\subseteq X'$, and conversely. Let $\mu'=\pi'_{*}\varrho$.
Then $T'$ preserves $\mu'$ ({prf:ref}`prop-images-of-invariant-measures`), and $\pi'$ is a factor map from $R$ to $T'$. For every $n$ the
sets in $R^n(\mathcal{L})$ are equal almost everywhere to sets $R^n((\pi')^{-1}(A))$. As $\mathcal{L}$ is exhaustive, it follows with
{prf:ref}`lem-sigma-algebras-modulo-null-sets`(1) that $(Z,\varrho,R,\pi')$ is a natural extension of $T'$.

Let $A\in\mathcal{T}_{T'}$, and for $n\in\mathbb{N}$ let $A=T'^{-n}(A_n)$ with a Borel set $A_n$. Then
$(\pi')^{-1}(A)=R^{-n}((\pi')^{-1}(A_n))$, and this set is equal almost everywhere to a set in $R^{-n}(\mathcal{L})$. We apply
{prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1) to the decreasing sequence of the $\sigma$-algebras $R^{-n}(\mathcal{L})$. So
$(\pi')^{-1}(A)$ is equal almost everywhere to a set in the remote future of $\mathcal{L}$, and $\mu'(A)=\varrho((\pi')^{-1}(A))\in\{0,1\}$.
Hence $T'$ is exact. By {prf:ref}`def-kolmogorov-automorphism` every K-automorphism has an exhaustive $\sigma$-algebra with a trivial remote
future.
:::

The converse of the second statement in (2) is false. A K-automorphism of a standard probability space is its own natural extension
({prf:ref}`ex-natural-extensions`(2)), and if there is a set of measure strictly between $0$ and $1$, then it is not exact by
{prf:ref}`prop-rules-for-exact-endomorphisms`(4). The product in {prf:ref}`ex-one-sided-bernoulli-shift-exact`(5) is another example: it is
not exact, and its natural extension is a K-automorphism by (3). The remote future of one exhaustive $\sigma$-algebra can thus be trivial
while that of another one is not.

(sec-exa-preimage-laws)=
## The preimages of a point and their weights

We turn to endomorphisms for which almost every point has finitely many preimages. Each preimage has a weight, namely its conditional
probability given the image. In general there is a conditional probability measure on the set of the preimages.

:::{prf:lemma} Conditional measures on the preimages
:label: lem-conditional-measures-on-the-preimages

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$.

1. There is a probability kernel $\kappa$ from $X$ to $X$, written $y\mapsto\kappa_y$, such that

   $$
     \mu\big(A\cap T^{-1}(C)\big)=\int_C\kappa_y(A)\,d\mu(y)
   $$ (eq-exa-conditional-measures)

   for all Borel sets $A,C\subseteq X$. Two such kernels agree at almost every $y\in X$, and $\kappa_y(T^{-1}(y))=1$ for almost every $y$.
1. Let $f\colon X\to[0,\infty]$ and $g\colon X\to[0,\infty]$ be Borel functions. Then $\int f\cdot(g\circ T)\,d\mu=\int g(y)\big(\int
   f\,d\kappa_y\big)\,d\mu(y)$. For $f\in L^2(\mu)$ the function $f$ is integrable for $\kappa_y$ and $(U_T^*f)(y)=\int f\,d\kappa_y$, for
   almost every $y\in X$.
1. The function $(y,x)\mapsto\kappa_y(\{x\})$ on $X\times X$ is a Borel function.

We call the measures $\kappa_y$ the *conditional measures* of $T$ on the preimages. They are the fibre measures of $\mu$ over the map
$T\colon X\to X$ ({prf:ref}`def-fibre-measures`).
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-disintegration-along-a-map` for the map $T\colon X\to X$, whose image measure is $T_{*}\mu=\mu$.

(2) The equation holds for $f=1_A$ and $g=1_C$ by (1). It extends to linear combinations of such functions with nonnegative coefficients
and, by monotone convergence ({prf:ref}`thm-integral-monotone-convergence`), to the limits of increasing sequences. So it holds for all
nonnegative Borel functions. Let $f\in L^2(\mu)$ be a Borel function. For $g=1$ the equation gives
$\int(\int|f|^2\,d\kappa_y)\,d\mu(y)=\|f\|^2$. So $\int|f|^2\,d\kappa_y$ is finite for almost every $y$. For these $y$ let $h(y)=\int
f\,d\kappa_y$, and let $h(y)=0$ for the other ones. As $\kappa_y$ is a probability measure, $|h(y)|^2\leq\int|f|^2\,d\kappa_y$, and so $h\in
L^2(\mu)$. Let $g\in L^2(\mu)$. The function $f\cdot(\overline{g}\circ T)$ is integrable for $\mu$. We split $f$ and $\overline{g}$ into
linear combinations of nonnegative functions of $L^2(\mu)$ and obtain $\langle f,U_Tg\rangle=\int f\cdot(\overline{g}\circ T)\,d\mu=\int
h\,\overline{g}\,d\mu=\langle h,g\rangle$. So $h=U_T^*f$.

(3) By {prf:ref}`prop-countably-generated`(1) and (3) there are Borel sets $B_1,B_2,\dots$ such that any two distinct points of $X$ are
separated by one of them. Let $\mathcal{D}_m$ be the partition of $X$ into the sets on which the functions $1_{B_1},\dots,1_{B_m}$ are
constant. The atoms of $\mathcal{D}_m$ that contain a point $x$ decrease with $m$, and their intersection is $\{x\}$. So
$\kappa_y(\{x\})=\lim_m\sum_{D\in\mathcal{D}_m}\kappa_y(D)1_D(x)$, and each of the finite sums is a Borel function of $(y,x)$.
:::

:::{prf:definition} Preimage laws and $p$-endomorphisms
:label: def-p-endomorphism

Let $p=(p_1,\dots,p_s)$ be a finite family of positive real numbers with $p_1+\dots+p_s=1$, and let

$$
H(p)=-\sum_{i=1}^sp_i\log p_i .
$$

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$ with the conditional measures $\kappa_y$ on the preimages. The
endomorphism $T$ has the *preimage law* $p$ if for almost every $y\in X$ there are $s$ distinct points $x_1,\dots,x_s\in X$ with
$\kappa_y(\{x_i\})=p_i$ for $1\leq i\leq s$. It is a *$p$-endomorphism* if it has the preimage law $p$ and if moreover $h_\mu(T)=H(p)$.
:::

If $T$ has the preimage law $p$, then $\kappa_y=\sum_ip_i\delta_{x_i}$ for almost every $y$, because the numbers $p_i$ have the sum $1$, and
the points $x_i$ belong to $T^{-1}(y)$. By {prf:ref}`lem-conditional-measures-on-the-preimages`(1) the definition does not depend on the
choice of the kernel. It does not change either if $T$ is changed on a null set, since the left side of {eq}`eq-exa-conditional-measures`
stays the same. The order of the numbers $p_i$ is irrelevant, but their multiplicities count. Up to the order, $T$ has at most one preimage
law.

The definition allows that $T^{-1}(y)$ contains further points, of conditional measure zero. The next proposition removes them.

:::{prf:proposition} Finite preimages on a conull set
:label: prop-finite-preimages-on-a-conull-set

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$ with the preimage law $p=(p_1,\dots,p_s)$, and let $\kappa_y$ be its
conditional measures on the preimages. There is a conull Borel set $X_0\subseteq X$ with $T(X_0)=X_0$ such that the function
$w(x)=\kappa_{T(x)}(\{x\})$ is positive on $X_0$ and the following hold, where $F_n(y)=T^{-n}(y)\cap X_0$ and $w_n(x)=\prod_{0\leq
j<n}w(T^j(x))$ for $n\in\mathbb{N}$, $y\in X_0$, and $x\in X_0$.

1. For every $y\in X_0$ the set $F_1(y)$ has exactly $s$ elements. They can be numbered as $x_1,\dots,x_s$ such that $w(x_i)=p_i$ for every
   $i$, and $\kappa_y=\sum_{i=1}^sp_i\delta_{x_i}$.
1. Let $n\in\mathbb{N}$. For every $y\in X_0$ the set $F_n(y)$ has exactly $s^n$ elements $x$, and their numbers $w_n(x)$ are the products
   $p_{i_1}\cdots p_{i_n}$ with $(i_1,\dots,i_n)\in\{1,\dots,s\}^n$, each as often as it occurs. For every $f\in L^2(\mu)$

   $$
     \big((U_T^*)^nf\big)(y)=\sum_{x\in F_n(y)}w_n(x)f(x)\qquad\text{for almost every }y\in X_0 ,
   $$

   and $\int f\,d\mu=\int\sum_{x\in F_n(y)}w_n(x)f(x)\,d\mu(y)$ for every Borel function $f\colon X\to[0,\infty]$.
1. Let $A\subseteq X_0$ be a Borel set. For every $n\in\mathbb{N}$ the set $T^n(A)$ is a Borel set. The *saturation* of $A$, that is, the
   set of the points $x\in X_0$ for which there are $n\in\mathbb{N}$ and $a\in A$ with $T^n(x)=T^n(a)$, is a Borel set. If $A$ is a null
   set, then all sets $T^n(A)$ and the saturation of $A$ are null sets.
1. A Borel set $A\subseteq X$ is equal almost everywhere to a set in $\mathcal{T}_T$ if and only if it is equal almost everywhere to a Borel
   subset of $X_0$ that is equal to its saturation. So $T$ is exact if and only if every Borel subset of $X_0$ that is equal to its
   saturation has the measure $0$ or $1$.
1. If $s\geq2$, then $\mu(\{x\})=0$ for every $x\in X$.
:::

:::{prf:proof}
The function $w$ is a Borel function on $X$ by {prf:ref}`lem-conditional-measures-on-the-preimages`(3). Let $Y_0\subseteq X$ be a conull
Borel set such that for every $y\in Y_0$ we have $\kappa_y(T^{-1}(y))=1$ and $\kappa_y=\sum_ip_i\delta_{x_i}$ with distinct points
$x_1,\dots,x_s$. For $y\in Y_0$ these points are in $T^{-1}(y)$, and so $w(x_i)=\kappa_y(\{x_i\})=p_i>0$. Hence $\kappa_y(\{x:w(x)=0\})=0$
for $y\in Y_0$, and by {eq}`eq-exa-conditional-measures` with $C=X$ the set $\{x:w(x)=0\}$ is a null set. Let $N_0=(X\setminus
Y_0)\cup\{x:w(x)=0\}$, and for $k\in\mathbb{N}$ let

$$
N_{k+1}=N_k\cup T^{-1}(N_k)\cup\{y\in X:\kappa_y(N_k)>0\} .
$$

All these sets are Borel sets. If $N_k$ is a null set, then so is $T^{-1}(N_k)$, and $\int\kappa_y(N_k)\,d\mu(y)=\mu(N_k)=0$. So all $N_k$
are null sets, and $X_0=X\setminus\bigcup_kN_k$ is a conull Borel set. We have $w>0$ on $X_0$. If $x\in X_0$, then $T(x)\in X_0$, because
$T(x)\in N_k$ would imply $x\in N_{k+1}$.

(1) Let $y\in X_0$, and let $\kappa_y=\sum_ip_i\delta_{x_i}$. We have $\kappa_y(N_k)=0$ for every $k$, since $y\notin N_{k+1}$. So all
points $x_i$ are in $X_0$. They belong to $T^{-1}(y)$, and $w(x_i)=p_i$. Conversely let $x\in F_1(y)$. Then $\kappa_y(\{x\})=w(x)>0$, and so
$x$ is one of the points $x_i$. In particular every $y\in X_0$ is the image of a point of $X_0$, and $T(X_0)=X_0$.

(2) The case $n=0$ is clear. A point $x\in X_0$ belongs to $F_{n+1}(y)$ if and only if $T(x)\in F_n(y)$. So $F_{n+1}(y)$ is the disjoint
union of the sets $F_1(z)$ with $z\in F_n(y)$, and $w_{n+1}(x)=w(x)\,w_n(z)$ for $x\in F_1(z)$. By (1) and by induction this proves the
first statement. For a Borel function $f\colon X\to[0,\infty]$ and $y\in X_0$ let $(Vf)(y)=\int f\,d\kappa_y=\sum_{x\in F_1(y)}w(x)f(x)$,
and let $(Vf)(y)=0$ for $y\notin X_0$. The recursion for $F_n$ and $w_n$ shows that $(V^nf)(y)=\sum_{x\in F_n(y)}w_n(x)f(x)$ for $y\in X_0$,
and {prf:ref}`lem-conditional-measures-on-the-preimages`(2) with $g=1$ gives $\int V^nf\,d\mu=\int f\,d\mu$. For $f\in L^2(\mu)$ the
function $y\mapsto\sum_{x\in F_1(y)}w(x)f(x)$ represents $U_T^*f$ by the same lemma. If two functions agree almost everywhere, then by the
equation just proved, applied to the indicator function of a null set, their sums over $F_n(y)$ with the weights $w_n$ agree for almost
every $y$. So the formula for $(U_T^*)^nf$ follows by induction.

(3) The set $\{(y,x)\in X\times X:x\in A,\ T^n(x)=y\}$ is a Borel set. Its sections $\{x\in A:T^n(x)=y\}$ are finite, because they are
contained in $F_n(y)$ for $y\in X_0$ and are empty for $y\notin X_0$. Its projection to the first coordinate is $T^n(A)$, and this is a
Borel set by the Lusin–Novikov theorem ({prf:ref}`thm-lusin-novikov`). The saturation of $A$ is the union of the sets $X_0\cap
T^{-n}(T^n(A))$ with $n\in\mathbb{N}$, and so it is a Borel set. Let $\mu(A)=0$. By (2) we have $\int\sum_{x\in F_n(y)\cap
A}w_n(x)\,d\mu(y)=\mu(A)=0$. The weights are positive, and so $F_n(y)\cap A$ is empty for almost every $y\in X_0$. This means that $T^n(A)$
is a null set. Then $T^{-n}(T^n(A))$ is a null set, and so is the saturation of $A$.

(4) Let $B\in\mathcal{T}_T$, and for $n\in\mathbb{N}$ let $B=T^{-n}(B_n)$ with a Borel set $B_n$. If $a\in B\cap X_0$ and $x\in X_0$ satisfy
$T^n(x)=T^n(a)$, then $T^n(x)\in B_n$ and $x\in B$. So $B\cap X_0$ is equal to its saturation, and it is equal to $B$ almost everywhere.
Conversely let $A\subseteq X_0$ be a Borel set that is equal to its saturation. Then $A=X_0\cap T^{-n}(T^n(A))$ for every $n$. By (3) the
set $A$ is therefore equal almost everywhere to a set in the $\sigma$-algebra of the preimages of the Borel sets under $T^n$, for every $n$,
and by {prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(1) it is equal almost everywhere to a set in $\mathcal{T}_T$. The second
statement follows from the first one.

(5) Let $s\geq2$, and let $q<1$ be the largest of the numbers $p_i$. Suppose that $\mu(\{x\})>0$. Then $x\in X_0$, and with $y=T(x)$

$$
\mu(\{x\})=\mu\big(\{x\}\cap T^{-1}(\{y\})\big)=\kappa_y(\{x\})\,\mu(\{y\})=w(x)\,\mu(\{y\})\leq q\,\mu(\{T(x)\}) .
$$

So $\{T(x)\}$ has positive measure as well, and we can repeat the argument. By induction $\mu(\{x\})\leq q^n\mu(\{T^n(x)\})\leq q^n$ for
every $n$. This is a contradiction, since $q^n\to0$.
:::

The preimages can be numbered in a measurable way. The numbers of the points of an orbit then form an independent sequence.

:::{prf:proposition} Labels for the preimages
:label: prop-labels-for-the-preimages

Let $T$ be an endomorphism of the standard probability space $(X,\mu)$, let $p=(p_1,\dots,p_s)$ be a finite family of positive real numbers
with the sum $1$, and let $\beta$ be the probability measure on $\{1,\dots,s\}$ with $\beta(\{i\})=p_i$.

1. The endomorphism $T$ has the preimage law $p$ if and only if there are a measurable map $\ell\colon X\to\{1,\dots,s\}$ and a conull Borel
   set $X_1\subseteq X$ such that the map $x\mapsto(\ell(x),T(x))$ is injective on $X_1$ and

   $$
     \mu\big(\{x:\ell(x)=i\}\cap T^{-1}(C)\big)=p_i\,\mu(C)
   $$

   for $1\leq i\leq s$ and all Borel sets $C\subseteq X$. In this case $\kappa_{T(x)}(\{x\})=p_{\ell(x)}$ for almost every $x\in X$.
1. Let $\ell$ be as in (1), and let $n\geq1$. The map

   $$
     x\mapsto\big(\ell(x),\ell(T(x)),\dots,\ell(T^{n-1}(x)),T^n(x)\big)
   $$

   from $X$ to $\{1,\dots,s\}^n\times X$ takes $\mu$ to the measure $\beta^{\otimes n}\otimes\mu$, and it is injective on a conull set. In
   particular the maps $\ell\circ T^k$ with $k\in\mathbb{N}$ are independent and have the law $\beta$, and $T^n$ has the preimage law that
   consists of the products $p_{i_1}\cdots p_{i_n}$ with $(i_1,\dots,i_n)\in\{1,\dots,s\}^n$.
1. Let $\ell$ be as in (1). The map $x\mapsto(\ell(T^k(x)))_{k\in\mathbb{N}}$ is a factor map from $T$ to the one-sided Bernoulli shift with
   the base $(\{1,\dots,s\},\beta)$. So every endomorphism with the preimage law $p$ satisfies $h_\mu(T)\geq H(p)$.
1. Let $T$ have the preimage law $p$, let $X_0$ and $w$ be as in {prf:ref}`prop-finite-preimages-on-a-conull-set`, and let $f\colon
   X\to\mathbb{R}$ be an injective Borel function. There is a map $\ell$ as in (1), with $X_1=X_0$, such that $w(x)=p_{\ell(x)}$ for every
   $x\in X_0$ and such that $\ell(x)<\ell(x')$ for all $x,x'\in X_0$ with $T(x)=T(x')$, $w(x)=w(x')$, and $f(x)<f(x')$. Any two maps with
   these properties agree on $X_0$.
1. Let $S$ be an endomorphism of a standard probability space $(Y,\nu)$ that is isomorphic to $T$ modulo null sets. Then $S$ has the
   preimage law $p$ if and only if $T$ has it, and $S$ is a $p$-endomorphism if and only if $T$ is.
:::

:::{prf:proof}
(4) Let $c$ be one of the numbers $p_i$, and let $I_c=\{i:p_i=c\}$. By {prf:ref}`prop-finite-preimages-on-a-conull-set`(1) the set of the
points $x\in F_1(y)$ with $w(x)=c$ has exactly $|I_c|$ elements for every $y\in X_0$. For $x\in X_0$ with $w(x)=c$ let $j(x)$ be the number
of the points $x'\in F_1(T(x))$ with $w(x')=c$ and $f(x')\leq f(x)$, and let $\ell(x)$ be the element with the number $j(x)$ of $I_c$ in
increasing order. For $x\in X\setminus X_0$ let $\ell(x)=1$. Since $f$ is injective, $\ell$ maps $F_1(y)$ bijectively onto $\{1,\dots,s\}$
for every $y\in X_0$, and it has the properties $w=p_\ell$ and $\ell(x)<\ell(x')$ of the statement. These properties determine $\ell$ on
every set $F_1(y)$, and hence on $X_0$.

To see that $\ell$ is measurable let $g(y,t)=\kappa_y(\{x'\in X_0:w(x')=c,\ f(x')\leq t\})$ for $y\in X$ and $t\in\mathbb{R}$. For fixed $t$
this is a Borel function of $y$. For fixed $y$ it is increasing in $t$ and continuous from the right. For $m\in\mathbb{N}$ let
$t_m=2^{-m}(\lfloor2^mt\rfloor+1)$. These numbers are larger than $t$, they do not increase with $m$, and they converge to $t$. So
$g(y,t)=\lim_mg(y,t_m)$. The function $(y,t)\mapsto g(y,t_m)$ is a Borel function, since $t_m$ takes countably many values, each of them on
a Borel set. Hence $g$ is a Borel function on $X\times\mathbb{R}$. For $x\in X_0$ with $w(x)=c$ we have $g(T(x),f(x))=c\,j(x)$, and so $j$
and $\ell$ are measurable.

For $y\in X_0$ and $1\leq i\leq s$ there is exactly one point $x\in F_1(y)$ with $\ell(x)=i$, and its weight is $p_i$. So
$\kappa_y(\{x:\ell(x)=i\})=p_i$, because $\kappa_y$ is carried by $F_1(y)$. By {eq}`eq-exa-conditional-measures` the set
$\{x:\ell(x)=i\}\cap T^{-1}(C)$ has the measure $p_i\mu(C)$. The map $x\mapsto(\ell(x),T(x))$ is injective on $X_0$, because $\ell$ is
injective on every set $F_1(y)$. So $\ell$ is as in (1).

(1) If $T$ has the preimage law $p$, then we apply (4) with an injective Borel function $f\colon X\to\mathbb{R}$. One exists by
{prf:ref}`cor-standard-borel-real`. Conversely let $\ell$ and $X_1$ be given. By {eq}`eq-exa-conditional-measures` we have
$\int_C\kappa_y(\{x:\ell(x)=i\})\,d\mu(y)=p_i\mu(C)$ for every Borel set $C$, and so $\kappa_y(\{x:\ell(x)=i\})=p_i$ for almost every $y$.
Moreover $\kappa_y(X_1\cap T^{-1}(y))=1$ for almost every $y$. For every $y$ with these properties and for every $i$ the set $\{x\in X_1\cap
T^{-1}(y):\ell(x)=i\}$ has the conditional measure $p_i>0$, and it has at most one element, because $(\ell,T)$ is injective on $X_1$. So it
consists of one point $x_i$, and $\kappa_y(\{x_i\})=p_i$. The points $x_1,\dots,x_s$ are distinct. So $T$ has the preimage law $p$. For
these $y$ the measure $\kappa_y$ is carried by the points $x$ with $\kappa_{T(x)}(\{x\})=p_{\ell(x)}$, and by
{eq}`eq-exa-conditional-measures` almost every $x\in X$ has this property.

(2) We show by induction on $n$ that

$$
\mu\big(\{x:\ell(T^k(x))=i_k\text{ for }0\leq k<n\}\cap T^{-n}(C)\big)=p_{i_0}\cdots p_{i_{n-1}}\,\mu(C)
$$

for all $i_0,\dots,i_{n-1}\in\{1,\dots,s\}$ and all Borel sets $C$. For $n=1$ this is the condition in (1). For $n\geq2$ the set on the left
is $\{x:\ell(x)=i_0\}\cap T^{-1}(E)$, where $E$ is the set of the points $x$ with $\ell(T^{k-1}(x))=i_k$ for $1\leq k<n$ and with
$T^{n-1}(x)\in C$. Its measure is $p_{i_0}\mu(E)$ by (1), and the induction hypothesis gives $\mu(E)$. So the map in (2) is
measure-preserving ({prf:ref}`thm-uniqueness-of-measures`). With $C=X$ we see that the maps $\ell\circ T^k$ are independent with the law
$\beta$.

Let $X_2$ be the conull set of the points $x$ with $T^k(x)\in X_1$ for $0\leq k<n$. Let $x,x'\in X_2$ have the same image. Then
$T^n(x)=T^n(x')$, and if $T^{k+1}(x)=T^{k+1}(x')$ with $0\leq k<n$, then $\ell(T^k(x))=\ell(T^k(x'))$ implies $T^k(x)=T^k(x')$. So $x=x'$.
Thus $T^n$ and the map $(\ell,\ell\circ T,\dots,\ell\circ T^{n-1})$ with values in the set $\{1,\dots,s\}^n$ satisfy the condition in (1)
for the family of the products $p_{i_0}\cdots p_{i_{n-1}}$, and $T^n$ has this preimage law.

(3) The map $L(x)=(\ell(T^k(x)))_{k\in\mathbb{N}}$ satisfies $L\circ T=\sigma\circ L$. By (2) it takes $\mu$ to a measure that agrees with
the product measure $\beta^{\mathbb{N}}$ on the sets that are given by conditions on finitely many coordinates. So it takes $\mu$ to
$\beta^{\mathbb{N}}$ ({prf:ref}`thm-infinite-product-measures`). The entropy of the Bernoulli shift is $H(p)$
({prf:ref}`thm-entropy-of-bernoulli-shifts`), and the entropy of a factor of $T$ is at most $h_\mu(T)$
({prf:ref}`thm-measure-entropy-of-factors`(2)). If $T$ has the preimage law $p$, then a map $\ell$ exists by (1).

(5) Let $\varphi\colon X'\to Y'$ be an isomorphism modulo null sets from $T$ to $S$ between conull sets, and let $T$ have the preimage law
$p$. Let $\ell$ and $X_1$ be as in (1). We put $\ell'=\ell\circ\varphi^{-1}$ on $Y'$ and $\ell'=1$ on $Y\setminus Y'$. For a Borel set
$C\subseteq Y$ and $x\in X'$ we have $\ell'(\varphi(x))=\ell(x)$ and $S(\varphi(x))=\varphi(T(x))$. So

$$
\begin{aligned}
\nu\big(\{y:\ell'(y)=i\}\cap S^{-1}(C)\big)&=\mu\big(\{x\in X':\ell(x)=i,\ T(x)\in\varphi^{-1}(C\cap Y')\}\big)\\
&=p_i\,\mu\big(\varphi^{-1}(C\cap Y')\big)=p_i\,\nu(C) .
\end{aligned}
$$

Let $x,x'\in X'\cap X_1$ be such that $\ell'$ and $S$ take the same values at $\varphi(x)$ and $\varphi(x')$. Then $\ell(x)=\ell(x')$ and
$\varphi(T(x))=\varphi(T(x'))$. As $T(X')\subseteq X'$ and $\varphi$ is injective, $T(x)=T(x')$, and so $x=x'$. The set $\varphi(X'\cap
X_1)$ is a conull Borel set, because it is the preimage of $X'\cap X_1$ under the measurable map $\varphi^{-1}\colon Y'\to X'$ and $\varphi$
is measure-preserving. By (1) the endomorphism $S$ has the preimage law $p$. The converse holds by symmetry
({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`). The entropies of $T$ and $S$ agree by
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`.
:::

:::{prf:example} Endomorphisms with a preimage law
:label: ex-p-endomorphisms

Let $p=(p_1,\dots,p_s)$ be a finite family of positive real numbers with the sum $1$, and let $\sigma$ be the one-sided Bernoulli shift
whose base is $\{1,\dots,s\}$ with the probabilities $p_i$ of the letters.

1. The shift $\sigma$ is an exact $p$-endomorphism. It is exact by {prf:ref}`ex-one-sided-bernoulli-shift-exact`(1). The label $\ell(x)=x_0$
   satisfies the condition in {prf:ref}`prop-labels-for-the-preimages`(1): it is independent of the preimages under $\sigma$, and $x$ is
   determined by $x_0$ and $\sigma(x)$. The entropy is $H(p)$ ({prf:ref}`thm-entropy-of-bernoulli-shifts`). If a one-sided Bernoulli shift
   whose finitely many letters have the positive probabilities $q_1,\dots,q_t$ is isomorphic to $\sigma$ modulo null sets, then the families
   $p$ and $q$ agree up to the order, because the preimage law is preserved ({prf:ref}`prop-labels-for-the-preimages`(5)).
1. The doubling map is an exact $p$-endomorphism with $p=(\frac12,\frac12)$, because it is isomorphic modulo null sets to the one-sided
   Bernoulli shift for a fair coin ({prf:ref}`cor-doubling-map-and-bernoulli-shift`).
1. Let $R$ be a rotation of the circle $\mathbb{T}$ with its Haar probability measure. The product $\sigma\times R$ is a $p$-endomorphism,
   but it is not exact. The label $(x,u)\mapsto x_0$ satisfies the condition in {prf:ref}`prop-labels-for-the-preimages`(1), since $R$ is
   injective. The entropy of $R$ is $0$ ({prf:ref}`ex-entropy-of-affine-circle-maps`), and so that of $\sigma\times R$ is $H(p)$
   ({prf:ref}`thm-measure-entropy-of-products`). The factor $R$ of $\sigma\times R$ ({prf:ref}`prop-factor-maps-of-products`(2)) is
   invertible and has sets of measure $\frac12$. So $\sigma\times R$ is not exact by {prf:ref}`prop-rules-for-exact-endomorphisms`(2) and
   (4).
1. Let $\tau$ be the two-sided Bernoulli shift for a fair coin. In the same way the product $\sigma\times\tau$ has the preimage law $p$. Its
   entropy is $H(p)+\log2$ ({prf:ref}`thm-measure-entropy-of-products` and {prf:ref}`thm-entropy-of-bernoulli-shifts`). So it is not a
   $p$-endomorphism, and the inequality in {prf:ref}`prop-labels-for-the-preimages`(3) can be strict.
1. An endomorphism $T$ of a standard probability space $(X,\mu)$ has the preimage law $(1)$ if and only if it is injective on a conull set.
   This is {prf:ref}`prop-labels-for-the-preimages`(1) with $s=1$. The invertible endomorphisms are of this kind.
:::

(sec-exa-space)=
## The space of endomorphisms

Let $(X,\mu)$ be a standard probability space. The classes of its endomorphisms for equality almost everywhere form a Polish space
({prf:ref}`prop-space-of-measure-preserving-maps`). The properties of this page do not depend on the representative of a class: for
exactness this is {prf:ref}`prop-rules-for-exact-endomorphisms`(1), for the preimage law it was noted after {prf:ref}`def-p-endomorphism`,
and the entropy is determined by the measures of the intersections of preimages. We show that they define Borel sets. One point needs care:
the map $T\mapsto U_T^*f$ is not continuous for the norm of $L^2(\mu)$ in general, as is shown after the proof.

An $F_\sigma$ set is a countable union of closed sets, and an $F_{\sigma\delta}$ set is a countable intersection of $F_\sigma$ sets.

:::{prf:proposition} The space of endomorphisms and its Borel classes
:label: prop-space-of-endomorphisms

Let $(X,\mu)$ be a standard probability space, and let $\operatorname{End}(X,\mu)$ be the set of the classes, for equality almost
everywhere, of its endomorphisms, with the coarsest topology for which the maps $T\mapsto T^{-1}(B)$ from $\operatorname{End}(X,\mu)$ to
$\mathrm{MALG}_\mu$ are continuous for all measurable sets $B\subseteq X$.

1. The space $\operatorname{End}(X,\mu)$ is Polish, the composition is continuous, and $\operatorname{Aut}(X,\mu)$ is a $G_\delta$ subset
   with its weak topology. The topology of $\operatorname{End}(X,\mu)$ is the one that it receives through $T\mapsto U_T$ from the strong
   operator topology on $L^2(\mu)$, and also the one that it receives from the weak operator topology. For every $n\in\mathbb{N}$ the map
   $(T,f)\mapsto U_T^nf$ from $\operatorname{End}(X,\mu)\times L^2(\mu)$ to $L^2(\mu)$ is continuous.
1. Let $n\in\mathbb{N}$. The function $(T,f,g)\mapsto\langle(U_T^*)^nf,g\rangle$ is continuous on $\operatorname{End}(X,\mu)\times
   L^2(\mu)\times L^2(\mu)$. The maps $(T,f)\mapsto(U_T^*)^nf$ and $(T,f)\mapsto P_n(T)f=U_T^n(U_T^*)^nf$ from
   $\operatorname{End}(X,\mu)\times L^2(\mu)$ to $L^2(\mu)$ are Borel maps, and for every $c\geq0$ the set of the pairs $(T,f)$ with
   $\|(U_T^*)^nf\|\leq c$ is closed.
1. The set of the exact endomorphisms is an $F_{\sigma\delta}$ set in $\operatorname{End}(X,\mu)$.
1. The function $h_\mu\colon\operatorname{End}(X,\mu)\to[0,\infty]$ is a Borel function. The set $\{T:h_\mu(T)\leq c\}$ is a $G_\delta$ set
   for every $c\in[0,\infty)$, and $\{T:h_\mu(T)=a\}$ is an $F_{\sigma\delta}$ set for every $a\in[0,\infty]$.
1. Let $p=(p_1,\dots,p_s)$ be a finite family of positive real numbers with the sum $1$. The endomorphisms with the preimage law $p$, the
   $p$-endomorphisms, and the exact $p$-endomorphisms form Borel sets in $\operatorname{End}(X,\mu)$.
1. Let $(Y,\nu)$ be a standard probability space, and let $\theta\in\operatorname{Iso}(X,Y)$. The map $T\mapsto\theta T\theta^{-1}$ is a
   homeomorphism from $\operatorname{End}(X,\mu)$ onto $\operatorname{End}(Y,\nu)$. It preserves exactness, the entropy, and the preimage
   law. In particular the sets in (3), (4), and (5) are invariant under conjugation by $\operatorname{Aut}(X,\mu)$.
:::

:::{prf:proof}
(1) The first three statements are {prf:ref}`prop-space-of-measure-preserving-maps` for $Y=X$. For $T,S\in\operatorname{End}(X,\mu)$ and a
measurable set $B$ we have

$$
\|U_T1_B-U_S1_B\|^2=\mu\big(T^{-1}(B)\mathbin{\triangle}S^{-1}(B)\big) .
$$

Let $(T_i)$ be a net in $\operatorname{End}(X,\mu)$, and let $T\in\operatorname{End}(X,\mu)$. If $U_{T_i}\to U_T$ for the strong operator
topology, then $T_i\to T$. Conversely let $T_i\to T$. The set of the $f\in L^2(\mu)$ with $U_{T_i}f\to U_Tf$ is a linear subspace, it is
closed because the operators are isometries, and it contains the functions $1_B$. So it is $L^2(\mu)$
({prf:ref}`thm-density-simple-functions`(1)). If $U_{T_i}\to U_T$ for the weak operator topology, then

$$
\|U_{T_i}f-U_Tf\|^2=2\|f\|^2-2\operatorname{Re}\langle U_{T_i}f,U_Tf\rangle\to2\|f\|^2-2\|U_Tf\|^2=0
$$

for every $f\in L^2(\mu)$, and so $U_{T_i}\to U_T$ for the strong operator topology. The converse is clear. Finally let $T_i\to T$ and
$f_i\to f$. Then $T_i^n\to T^n$, because the composition is continuous, and
$\|U_{T_i}^nf_i-U_T^nf\|\leq\|f_i-f\|+\|U_{T_i^n}f-U_{T^n}f\|\to0$.

(2) The function is $(T,f,g)\mapsto\langle f,U_T^ng\rangle$, and it is continuous by (1). The space $L^2(\mu)$ is separable
({prf:ref}`prop-separability-lebesgue-spaces`). Let $g_0,g_1,\dots$ be dense in its unit ball. For $h\in L^2(\mu)$ and $c\geq0$

$$
\|(U_T^*)^nf-h\|\leq c\quad\text{if and only if}\quad\big|\langle f,U_T^ng_j\rangle-\langle h,g_j\rangle\big|\leq c\text{ for every }j\in\mathbb{N} .
$$

So the set of the pairs $(T,f)$ with this property is closed. For $h=0$ this is the last statement of (2). Every open subset of $L^2(\mu)$
is a countable union of closed balls. So its preimage under $(T,f)\mapsto(U_T^*)^nf$ is an $F_\sigma$ set, and this map is a Borel map. The
map $(T,f)\mapsto P_n(T)f$ is the composition of the Borel map $(T,f)\mapsto(T,(U_T^*)^nf)$ with the continuous map $(T,h)\mapsto U_T^nh$.

(3) Let $f_0,f_1,\dots$ be dense in the space of the functions $f\in L^2(\mu)$ with $\int f\,d\mu=0$. Together with the constant function
$1$ they have a dense linear span, and $(U_T^*)^n1=1$ for every $n$. So $T$ is exact if and only if $\|(U_T^*)^nf_j\|\to0$ for every $j$, by
condition (c) of {prf:ref}`prop-exactness-by-the-adjoint`(4). As these norms do not increase with $n$, this means that for all
$j\in\mathbb{N}$ and $l\geq1$ there is an $n\in\mathbb{N}$ with $\|(U_T^*)^nf_j\|\leq\frac1l$. By (2) the last condition defines a closed
set.

(4) By (1) and {prf:ref}`prop-properties-of-the-measure-algebra`(1) the map $T\mapsto\mu(A_0\cap T^{-1}(A_1)\cap\dots\cap
T^{-(n-1)}(A_{n-1}))$ is continuous for all measurable sets $A_0,\dots,A_{n-1}$. For a finite partition $\xi$ of $X$ and $n\geq1$ the number
$H_\mu(\xi^T_n)$ is a finite sum of values of the continuous function $\varphi(t)=-t\log t$ ({prf:ref}`lem-entropy-function`(1)) at such
measures. So it depends continuously on $T$, and for $b\in\mathbb{R}$ the set of the $T$ with $h_\mu(T,\xi)=\inf_n\frac1nH_\mu(\xi^T_n)<b$
is open. Let $B_1,B_2,\dots$ be Borel sets that generate the Borel sets of $X$ ({prf:ref}`prop-countably-generated`(3)), and let $\xi_j$ be
the partition $x\mapsto(1_{B_1}(x),\dots,1_{B_j}(x))$. By {prf:ref}`cor-entropy-along-increasing-partitions` we have
$h_\mu(T)=\sup_jh_\mu(T,\xi_j)$. So $h_\mu(T)\leq c$ if and only if $h_\mu(T,\xi_j)<c+\frac1l$ for all $j,l\geq1$, and this defines a
$G_\delta$ set. Hence the sets $\{T:h_\mu(T)>c\}$ are $F_\sigma$ sets, and $h_\mu$ is a Borel function. For $0<a\leq\infty$ the set
$\{T:h_\mu(T)\geq a\}$ is the intersection of the sets $\{T:h_\mu(T)>c\}$ with rational $c\in[0,a)$, and so it is an $F_{\sigma\delta}$ set.
For $a<\infty$ the set $\{T:h_\mu(T)\leq a\}$ is a $G_\delta$ set, and in a metrizable space every $G_\delta$ set is an $F_{\sigma\delta}$
set, because open sets are $F_\sigma$ sets. This gives the statement on $\{T:h_\mu(T)=a\}$.

(5) Let $\mathcal{D}_1,\mathcal{D}_2,\dots$ be finite partitions of $X$ into Borel sets such that $\mathcal{D}_{m+1}$ refines
$\mathcal{D}_m$ and such that any two distinct points lie in different atoms of $\mathcal{D}_m$ for some $m$
({prf:ref}`prop-countably-generated`(1) and (3)). For $T\in\operatorname{End}(X,\mu)$ and integers $m\geq1$ and $r\geq2$ let

$$
G_{m,r}(T)=\sum_{D\in\mathcal{D}_m}(U_T^*1_D)^r\qquad\text{and}\qquad c_r=\sum_{i=1}^sp_i^r .
$$

For almost every $y$ we have $(U_T^*1_D)(y)=\kappa_y(D)$ with the conditional measures $\kappa_y$ of $T$
({prf:ref}`lem-conditional-measures-on-the-preimages`(2)), and then $G_{m,r}(T)(y)$ is the measure of $\bigcup_{D\in\mathcal{D}_m}D^r$ for
the product measure $\kappa_y^{\otimes r}$ on $X^r$. These sets decrease with $m$ to the diagonal $\{(x,\dots,x):x\in X\}$, whose measure is
$\int\kappa_y(\{x\})^{r-1}\,d\kappa_y(x)=\sum_{x\in X}\kappa_y(\{x\})^r$ by Tonelli's theorem ({prf:ref}`thm-tonelli`). So for almost every
$y$

$$
\lim_{m\to\infty}G_{m,r}(T)(y)=\sum_{x\in X}\kappa_y(\{x\})^r .
$$ (eq-exa-power-sums)

We claim that $T$ has the preimage law $p$ if and only if, for every $r\geq2$, the limit in {eq}`eq-exa-power-sums` is $c_r$ for almost
every $y$. One direction is clear. Conversely let $y$ be a point at which the limits for all $r\geq2$ are the numbers $c_r$, and let
$(a_j)_{j\in J}$ be the family of the positive numbers among the $\kappa_y(\{x\})$, with their multiplicities. It is countable, and its sum
is at most $1$. We show that it agrees with $p$ up to the order. For a countable family $(a_j)_{j\in J}$ of positive numbers with a finite
sum let $s_r=\sum_ja_j^r$ with $r\geq2$. If $J$ is empty, then all $s_r$ are $0$, and otherwise they are positive. Let $J$ be nonempty, and
let $a$ be the largest of the numbers $a_j$. Then $a^r\leq s_r\leq a^{r-1}\sum_ja_j$, and so $a=\lim_rs_r^{1/r}$. Further
$a^{-r}s_r=\sum_j(a_j/a)^r$ converges to the number of the indices $j$ with $a_j=a$, by dominated convergence for the sum with the majorant
$(a_j/a)_{j\in J}$. So the numbers $s_r$ determine the largest term and its multiplicity. If two families have the same numbers $s_r$, then
we remove from both the terms that are equal to the largest one, and the new families have the same numbers $s_r$ again. For the families
$(a_j)$ and $p$ we repeat this step. After at most $s$ steps nothing is left of $p$. Then all $s_r$ are $0$ for the rest of the other
family, and so nothing is left of it either. So the points $x$ with $\kappa_y(\{x\})>0$ have the conditional measures $p_1,\dots,p_s$. This
proves the claim.

By (2) the maps $T\mapsto U_T^*1_D$ into $L^2(\mu)$ are Borel maps, and their values are in the closed set $K=\{h\in L^2(\mu):0\leq
h\leq1\}$ ({prf:ref}`prop-exactness-by-the-adjoint`(2)). On $K$ the map $h\mapsto h^r$ is continuous for the norm of $L^2(\mu)$, because
$|h^r-k^r|\leq r|h-k|$ for $h,k\in[0,1]$. So $T\mapsto\|G_{m,r}(T)-c_r\|$ is a Borel function. By dominated convergence
({prf:ref}`thm-dominated-convergence`) the limit in {eq}`eq-exa-power-sums` is $c_r$ for almost every $y$ if and only if
$\|G_{m,r}(T)-c_r\|\to0$ as $m\to\infty$, because $0\leq G_{m,r}(T)\leq1$ almost everywhere. So the endomorphisms with the preimage law $p$
form a Borel set. With (3) and (4) the other two statements follow.

(6) The map is continuous with the continuous inverse $S\mapsto\theta^{-1}S\theta$ by {prf:ref}`prop-space-of-measure-preserving-maps`(2).
The maps $T$ and $S=\theta T\theta^{-1}$ satisfy $\theta T=S\theta$ almost everywhere, and so they are isomorphic modulo null sets
({prf:ref}`thm-isomorphism-by-almost-inverse-maps`). The statement follows from {prf:ref}`prop-rules-for-exact-endomorphisms`(2),
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`, and {prf:ref}`prop-labels-for-the-preimages`(5).
:::

To see that the map $T\mapsto U_T^*f$ need not be continuous for the norm, let $(X,\mu)$ have no points of positive measure, and let $T$ be
an endomorphism that is not injective on any conull set, for example the doubling map. Let $\xi=(A_1,\dots,A_k)$ be a finite partition of
$X$. The sets $T^{-1}(A_i)$ and $A_i$ have the same measure, and so there is an isomorphism modulo null sets from the first set to the
second one ({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`). Together these maps give an automorphism $S$ with
$S^{-1}(A_i)=T^{-1}(A_i)$ almost everywhere for every $i$. We take a sequence of partitions, each of which refines the one before, whose
atoms generate the Borel sets. By {prf:ref}`prop-space-of-measure-preserving-maps`(1) this gives automorphisms $S_j$ that converge to $T$.
For them $\|U_{S_j}^*f\|=\|f\|$ for every $f\in L^2(\mu)$. By {prf:ref}`thm-factor-maps-that-are-isomorphisms` there is a Borel set $A$ that
is not equal almost everywhere to a set $T^{-1}(B)$ with a Borel set $B$. So $1_A$ is not in the image of $U_T$, and
$\|U_T^*1_A\|=\|P_1(T)1_A\|<\|1_A\|$. Hence $U_{S_j}^*1_A$ does not converge to $U_T^*1_A$ in norm.

The next two results serve for questions on pairs of points and on pairs of endomorphisms. The measure $\lambda_{T,n}$ in the first one is
the law of two points that have the same image under $T^n$ and are independent given this image.

:::{prf:proposition} Two points with the same image
:label: prop-pairs-with-a-common-image

Let $(X,\mu)$ be a standard probability space, and let $n\in\mathbb{N}$.

1. For every $T\in\operatorname{End}(X,\mu)$ there is exactly one probability measure $\lambda_{T,n}$ on the Borel sets of $X\times X$ with

   $$
     \lambda_{T,n}(A\times B)=\langle P_n(T)1_A,P_n(T)1_B\rangle
   $$

   for all Borel sets $A,B\subseteq X$, where $P_n(T)1_A$ is the conditional expectation of $1_A$ given the $\sigma$-algebra of the
   preimages of the Borel sets under $T^n$. Both projections of $X\times X$ to $X$ take $\lambda_{T,n}$ to $\mu$, and
   $\lambda_{T,n}(\{(x,x'):T^n(x)=T^n(x')\})=1$. The measure $\lambda_{T,n}$ is the relatively independent square of $\mu$ over the map
   $T^n\colon X\to X$ ({prf:ref}`def-relatively-independent-product`).
1. For every Borel set $C\subseteq X\times X$ the function $T\mapsto\lambda_{T,n}(C)$ on $\operatorname{End}(X,\mu)$ is a Borel function.
1. Let $T$ have the preimage law $p$, and let $X_0$, $F_n$, and $w_n$ be as in {prf:ref}`prop-finite-preimages-on-a-conull-set`. For every
   Borel set $C\subseteq X\times X$

   $$
     \lambda_{T,n}(C)=\int\sum_{x,x'\in F_n(y)}w_n(x)\,w_n(x')\,1_C(x,x')\,d\mu(y) .
   $$

   Moreover $\lambda_{T,n}(C)=0$ holds for every $n\in\mathbb{N}$ if and only if there is a conull Borel set $X'\subseteq X_0$ such that
   $(x,x')\notin C$ for all $x,x'\in X'$ for which there is an $n\in\mathbb{N}$ with $T^n(x)=T^n(x')$.
:::

:::{prf:proof}
(1) Let $\kappa^{(n)}_y$ be the conditional measures of the endomorphism $T^n$ on its preimages, and let
$\lambda_{T,n}(C)=\int(\kappa^{(n)}_y\otimes\kappa^{(n)}_y)(C)\,d\mu(y)$. The integrand is a Borel function of $y$ for $C=A\times B$, and
hence for every Borel set $C$, because the sets $C$ with this property form a Dynkin system ({prf:ref}`thm-pi-lambda`). So $\lambda_{T,n}$
is a probability measure. As the measures $\kappa^{(n)}_y$ are the fibre measures of $\mu$ over $T^n$, it is the relatively independent
square of $\mu$ over $T^n$. By {prf:ref}`lem-conditional-measures-on-the-preimages`(2) and $U_{T^n}=U_T^n$

$$
\begin{aligned}
\lambda_{T,n}(A\times B)&=\int\kappa^{(n)}_y(A)\,\kappa^{(n)}_y(B)\,d\mu(y)=\big\langle(U_T^*)^n1_A,(U_T^*)^n1_B\big\rangle\\
&=\langle P_n(T)1_A,P_n(T)1_B\rangle ,
\end{aligned}
$$

since $U_T^n$ is an isometry. The description of $P_n(T)1_A$ is {prf:ref}`prop-exactness-by-the-adjoint`(1). The boxes $A\times B$ form a
$\pi$-system that generates the Borel sets of $X\times X$, and so the measure is unique ({prf:ref}`thm-uniqueness-of-measures`). We have
$\lambda_{T,n}(A\times X)=\int P_n(T)1_A\,d\mu=\mu(A)$, and likewise for the other projection. For almost every $y$ the measure
$\kappa^{(n)}_y$ is carried by $T^{-n}(y)$, and so $\kappa^{(n)}_y\otimes\kappa^{(n)}_y$ is carried by pairs of points with the same image
$y$.

(2) For $C=A\times B$ the function is $T\mapsto\langle P_n(T)1_A,P_n(T)1_B\rangle$, and it is a Borel function by
{prf:ref}`prop-space-of-endomorphisms`(2). The sets $C$ for which the function is a Borel function form a Dynkin system. So they are all
Borel sets by {prf:ref}`thm-pi-lambda`.

(3) By {prf:ref}`prop-finite-preimages-on-a-conull-set`(2) we have

$$
\kappa^{(n)}_y(A)=\big((U_T^*)^n1_A\big)(y)=\sum_{x\in F_n(y)\cap A}w_n(x)
$$

for almost every $y$, at the same time for all sets $A$ in a countable algebra that generates the Borel sets of $X$. So
$\kappa^{(n)}_y=\sum_{x\in F_n(y)}w_n(x)\delta_x$ for almost every $y$ ({prf:ref}`thm-uniqueness-of-measures`), and the formula follows.

Let $\lambda_{T,n}(C)=0$ for every $n$. The set $Y_n$ of the points $y\in X_0$ for which there are $x,x'\in F_n(y)$ with $(x,x')\in C$ is
the projection of a Borel subset of $X\times X\times X$ with finite sections, and so it is a Borel set ({prf:ref}`thm-lusin-novikov`). As
the weights are positive, the formula shows that $Y_n$ is a null set. Let $X'=X_0\setminus\bigcup_nT^{-n}(Y_n)$. This is a conull Borel set.
If $x,x'\in X'$ satisfy $T^n(x)=T^n(x')=y$, then $y\in X_0\setminus Y_n$ and $x,x'\in F_n(y)$, and so $(x,x')\notin C$. Conversely let $X'$
be given, and let $n\in\mathbb{N}$. By (1) almost every pair $(x,x')$ for $\lambda_{T,n}$ satisfies $x,x'\in X'$ and $T^n(x)=T^n(x')$, and
so it is not in $C$.
:::

:::{prf:proposition} Isomorphism of endomorphisms is an analytic relation
:label: prop-isomorphism-of-endomorphisms-is-analytic

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces. The set of the pairs
$(T,S)\in\operatorname{End}(X,\mu)\times\operatorname{End}(Y,\nu)$ for which $T$ and $S$ are isomorphic modulo null sets is analytic. So are
its intersections with the products $\mathcal{C}\times\mathcal{C}'$ of Borel sets $\mathcal{C}\subseteq\operatorname{End}(X,\mu)$ and
$\mathcal{C}'\subseteq\operatorname{End}(Y,\nu)$, for example of the sets of the exact $p$-endomorphisms.
:::

:::{prf:proof}
By {prf:ref}`thm-isomorphism-by-almost-inverse-maps` the endomorphisms $T$ and $S$ are isomorphic modulo null sets if and only if there is
$\theta\in\operatorname{Iso}(X,Y)$ with $\theta T=S\theta$ almost everywhere. By {prf:ref}`prop-space-of-measure-preserving-maps` the space
$\operatorname{Iso}(X,Y)$ is a $G_\delta$ subset of the Polish space $M(X,Y)$ of the classes of the measure-preserving maps from $X$ to $Y$.
So it is Polish ({prf:ref}`thm-gdelta-polish`). The maps $(T,\theta)\mapsto\theta T$ and $(S,\theta)\mapsto S\theta$ into $M(X,Y)$ are
continuous by the same proposition. So the set of the triples $(T,S,\theta)$ with $\theta T=S\theta$ is closed in
$\operatorname{End}(X,\mu)\times\operatorname{End}(Y,\nu)\times\operatorname{Iso}(X,Y)$. The set of the pairs in question is its projection,
and it is analytic ({prf:ref}`prop-analytic-projections`); if $\operatorname{Iso}(X,Y)$ is empty, then the set is empty. Borel sets are
analytic, and so is the intersection of two analytic sets ({prf:ref}`prop-analytic-closure`). The exact $p$-endomorphisms form Borel sets by
{prf:ref}`prop-space-of-endomorphisms`(5).
:::

% history

Rokhlin introduced exact endomorphisms in a paper of 1961 on maps of Lebesgue spaces (Section 2.2, p. 508 of {cite}`Rokhlin1961`). The paper
describes them by the images of the sets of positive measure, as in {prf:ref}`prop-rules-for-exact-endomorphisms`(5) and there for sets
whose images are measurable (Section 2.2, pp. 508–509 of {cite}`Rokhlin1961`), and by the intersection of the images of the powers of the
Koopman operator (Section 2.5, pp. 510–512 of {cite}`Rokhlin1961`). It proves that exact endomorphisms are mixing of all orders (Section
2.6, pp. 512–514 of {cite}`Rokhlin1961`), and it shows that a class of number-theoretic maps is exact, among them the multiplications
$x\mapsto rx$ modulo $1$ with an integer $r>1$ and the Gauss map (Sections 4.1–4.3, pp. 522–526 of {cite}`Rokhlin1961`).

The same paper defines the natural extension, proves its existence and uniqueness (Section 3.1, pp. 518–519 of {cite}`Rokhlin1961`), and
compares its ergodicity, mixing, and entropy with those of the endomorphism (Section 3.3, pp. 521–522 of {cite}`Rokhlin1961`). It states
that the natural extension is a K-automorphism if and only if the endomorphism is exact, and that every K-automorphism arises in this way
(Section 3.4, p. 522 of {cite}`Rokhlin1961`). The implication from the K-property to exactness does not hold in general, as an invertible
K-automorphism shows. Rokhlin's lectures of 1967, which contain the natural extension (Section 3.7, p. 12 of {cite}`Rokhlin1967`) and its
entropy (Section 9.9, p. 28 of {cite}`Rokhlin1967`), work with completely positive entropy instead. They show that exact endomorphisms have
completely positive entropy (Section 13.9, p. 41 of {cite}`Rokhlin1967`), and that the natural extension of an endomorphism with completely
positive entropy is a K-automorphism (Section 13.11, p. 41 of {cite}`Rokhlin1967`). Walters' book treats exact endomorphisms in a section on
noninvertible maps (Section 4.12, pp. 115–116 of {cite}`Walters1982`).

Lenci reports the following theorem and attributes it to a paper of Lin of 1971 {cite:p}`Lin1971`. Let $T$ be a nonsingular map for a
$\sigma$-finite measure, which may be infinite, and let $P$ be the operator on the space $L^1$ whose dual operator is $f\mapsto f\circ T$ on
$L^\infty$. The map $T$ is exact if and only if $P^ng\to0$ in $L^1$ for every integrable function $g$ with the integral zero (Theorem 3.4,
p. 8 of {cite}`Lenci2013`). {prf:ref}`prop-exactness-by-the-adjoint`(4) is a version for the Hilbert space $L^2$ and for an invariant
probability measure, with $U_T^*$ in the place of $P$. The limit of the conditional expectations in
{prf:ref}`lem-decreasing-sigma-algebras-modulo-null-sets`(2) is, for integrable functions, a theorem that Kallenberg's book names after
Jessen and Lévy (Theorem 9.24, p. 199 of {cite}`Kallenberg2021`).

Jong's thesis of 2003 defines the $p$-endomorphisms (Section 1.3, p. 4 of {cite}`Jong2003`) and numbers the preimages by labels (Section
1.3, p. 6 of {cite}`Jong2003`). For equal weights Hoffman and Rudolph had found a condition on the trees of the preimages, called tree very weak Bernoulli, that
characterises the one-sided Bernoulli shift with $p$ equally likely letters among these maps (Theorem 5.5, p. 98 of {cite}`HoffmanRudolph2002`). The
thesis extends the condition to arbitrary weights (Section 1.2, p. 3 of {cite}`Jong2003`).

A preprint of Lupini, which has not been refereed, sketches the proof that the exact $p$-endomorphisms of the unit interval form a Borel set
(Section 4, p. 7 of {cite}`LupiniExact2026`), with the projections $P_n$ and the power sums of the preimage weights, and that isomorphism is
an analytic relation on this set. It passes to a conull set on which the preimages of a point are the points of positive weight, as in
{prf:ref}`prop-finite-preimages-on-a-conull-set` (Section 4, p. 7 of {cite}`LupiniExact2026`), and it uses the law of two points with the
same image (Section 4, p. 8 of {cite}`LupiniExact2026`), and labels ordered by a Borel function in the case of equal weights (Section 5, p.
8 of {cite}`LupiniExact2026`). {prf:ref}`prop-space-of-endomorphisms` gives the details and adds that the exact endomorphisms form an
$F_{\sigma\delta}$ set. In the place of the density of the polynomials, the proof here finds the weights from their power sums one after the
other.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The files in the folder
`TauCeti/Dynamics/Ergodic/NaturalExtension` construct the space of histories of a map of a standard Borel space and its measure, prove the
universal property and the uniqueness of the natural extension, and identify the natural extension of a one-sided shift with the two-sided
shift. The file `TauCeti/Dynamics/Ergodic/MeasureEntropy/NaturalExtension.lean` proves that the entropy does not change. The file
`TauCeti/Probability/Martingale/Convergence.lean` contains the convergence of the conditional expectations for a decreasing sequence of
$\sigma$-algebras. Exact endomorphisms, the relation of the natural extension to K-automorphisms, endomorphisms with a given preimage law,
and the space of endomorphisms are not in these files.
