(sec-regular-representation-and-disjointness)=
# The regular representation and disjoint representations

The regular representation of a group is its representation by translations on the square-summable functions on the group, and two unitary
representations are disjoint if no nonzero part of one of them is equivalent to a part of the other. For the group of the integers the
regular representation is, up to a Fourier transform, multiplication by the powers $z^n$ on $L^2(m)$, where $m$ is the rotation invariant
probability measure on the circle. The same formula on $L^2(\mu)$, for another finite measure $\mu$ on the circle, gives a representation
that is disjoint from the regular one if and only if $\mu$ is singular with respect to $m$
({prf:ref}`prop-representations-of-the-integers`). The matrix coefficients of the regular representation of a group tend to $0$ at infinity,
and so do those of every representation contained in a multiple of it. The converse fails: every countably infinite group has a
representation with coefficients that tend to $0$ at infinity and yet with nothing in common with the regular representation.

This page contains, as its main results, the existence of such a representation, which can be chosen faithful and bounded by the regular
representation ({prf:ref}`thm-mixing-representation-disjoint-from-the-regular`), with a form for real Hilbert spaces
({prf:ref}`cor-real-mixing-representation-disjoint-from-the-regular`); the theorem that the von Neumann algebra of an infinite group has no
minimal projections and that its projections can be divided into equal parts ({prf:ref}`prop-infinite-group-diffuse-von-neumann-algebra`);
the criterion by which a representation with square-summable matrix coefficients embeds in a multiple of the regular representation
({prf:ref}`prop-square-summable-coefficients`); the theorem that a tensor product with the regular representation is a multiple of the
regular representation ({prf:ref}`prop-tensoring-the-regular-representation`); and elements of the group ring that separate the regular
representation from a representation disjoint from it ({prf:ref}`prop-separating-group-ring-elements`), with their behaviour when the
coefficients outside a subgroup are deleted ({prf:ref}`prop-truncation-to-a-finite-index-subgroup` and
{prf:ref}`prop-weak-limits-of-truncated-elements`).

It also contains the definitions of intertwiners, embeddings, and multiples ({prf:ref}`def-representation-of-the-group-ring`), of mixing
representations ({prf:ref}`def-mixing-representation`), of the regular representation ({prf:ref}`def-regular-representation`), of
representations bounded by it ({prf:ref}`def-bounded-by-the-regular-representation`), of disjoint representations
({prf:ref}`def-disjoint-representations`), and of induced representations ({prf:ref}`def-induced-representation`); the elementary properties
of mixing representations ({prf:ref}`prop-mixing-representations`), of the regular representation
({prf:ref}`prop-rules-for-the-regular-representation`), of the representations bounded by it
({prf:ref}`prop-bounded-by-the-regular-representation`), and of the trace of the group von Neumann algebra
({prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`); characterisations of disjointness
({prf:ref}`prop-disjoint-representations`) and the decomposition of a representation into a part inside a multiple of the regular
representation and a part disjoint from it ({prf:ref}`prop-decomposition-with-respect-to-the-regular-representation`); the case of finite
groups ({prf:ref}`rem-finite-groups-and-disjointness`) and the case of the group of the integers
({prf:ref}`prop-representations-of-the-integers`); a lemma on the random halving of projections
({prf:ref}`lem-random-halving-of-a-projection`); singular measures on the circle with vanishing Fourier coefficients
({prf:ref}`cor-singular-measures-with-vanishing-fourier-coefficients`); and the behaviour of the regular representation and of disjointness
under restriction and induction ({prf:ref}`prop-restriction-and-induction-of-the-regular-representation` and
{prf:ref}`prop-disjointness-after-restriction-to-finite-index` and {prf:ref}`cor-disjointness-after-restriction-and-reindexing`).

**Conventions.** Groups carry the discrete topology, and $e$ is the identity element. A countable set may be finite, and
$\mathbb{N}=\{0,1,2,\dots\}$. Hilbert spaces are complex unless real ones are mentioned, and they may be $0$; inner products are linear in
the first variable. A subset of a Hilbert space is *total* if its linear span is dense. A function $f\colon X\to\mathbb{C}$ on a set $X$
*vanishes at infinity* if $\{x\in X:|f(x)|\geq\varepsilon\}$ is finite for every $\varepsilon>0$; on a finite set every function does. The
functions that vanish at infinity form a subspace of $\ell^\infty(X)$ that is closed for the supremum norm, and every function in
$\ell^2(X)$ belongs to it. For $x\in X$ the function $\delta_x$ is $1$ at $x$ and $0$ elsewhere, and $(\delta_x)_{x\in X}$ is an orthonormal
basis of $\ell^2(X)$.

(sec-rrd-representations)=
## Representations of a discrete group

:::{prf:definition} The group ring, intertwiners, and multiples
:label: def-representation-of-the-group-ring

Let $G$ be a group with the discrete topology. A unitary representation of $G$ is then any homomorphism $\pi$ from $G$ to the group of the
unitary operators of a Hilbert space $H_\pi$.

1. The elements of the group ring $\mathbb{C}[G]$ are regarded as the functions $p\colon G\to\mathbb{C}$ that are $0$ outside a finite set,
   so that $p=\sum_{g\in G}p(g)\delta_g$. The product is the convolution $(p*q)(g)=\sum_{h\in G}p(h)q(h^{-1}g)$. We put
   $p^*(g)=\overline{p(g^{-1})}$, $\|p\|_1=\sum_g|p(g)|$, and $\|p\|_2=(\sum_g|p(g)|^2)^{1/2}$. For a unitary representation $\pi$ of $G$
   let

   $$
     \pi(p)=\sum_{g\in G}p(g)\pi(g).
   $$

   Then $\pi(p*q)=\pi(p)\pi(q)$, $\pi(p^*)=\pi(p)^*$, and $\|\pi(p)\|\leq\|p\|_1$. We write $\|p\|_{\max}$ for the supremum of $\|\pi(p)\|$
   over all unitary representations $\pi$ of $G$. This is the norm of $p$ in the group C*-algebra $C^*(G)$, in which $\mathbb{C}[G]$ is
   dense.
1. The *matrix coefficients* of $\pi$ are the functions $g\mapsto\langle\pi(g)\xi,\eta\rangle$ on $G$ with $\xi,\eta\in H_\pi$. A vector
   $\xi$ is *cyclic* for $\pi$ if the vectors $\pi(g)\xi$ with $g\in G$ form a total set. The representation $\pi$ is *faithful* if it is
   injective on $G$.
1. An *intertwiner* from $\pi$ to a unitary representation $\rho$ of $G$ is a bounded linear operator $T\colon H_\pi\to H_\rho$ with
   $T\pi(g)=\rho(g)T$ for every $g\in G$. An *embedding* of $\pi$ in $\rho$ is an isometric intertwiner from $\pi$ to $\rho$, and $\pi$
   *embeds* in $\rho$ if there is one. This means that $\pi$ is equivalent to a subrepresentation of $\rho$.
1. The *sum* $\bigoplus_{i\in I}\pi_i$ of a family of unitary representations acts on the Hilbert sum of the spaces $H_{\pi_i}$ by
   $(\xi_i)_i\mapsto(\pi_i(g)\xi_i)_i$. For a set $I$ the *multiple* $\pi^{(I)}$ is the sum of the family of copies of $\pi$ indexed by $I$;
   it acts on $\ell^2(I,H_\pi)$. The tensor product $\pi\otimes\rho$ acts on $H_\pi\otimes H_\rho$ by the operators $\pi(g)\otimes\rho(g)$.
1. The *conjugate* $\overline H$ of a Hilbert space $H$ has the same vectors and the same sum, the scalar multiplication
   $(c,\xi)\mapsto\overline c\,\xi$, and the inner product $(\xi,\eta)\mapsto\overline{\langle\xi,\eta\rangle}$. The *conjugate
   representation* $\overline\pi$ of $\pi$ acts on $\overline{H_\pi}$ by the same maps $\pi(g)$.
:::

The Haar measure of a discrete group is the counting measure, up to a constant factor, so that $\mathbb{C}[G]$ is a dense subspace of
$L^1(G)=\ell^1(G)$, and hence of $C^*(G)$. If $T$ is an intertwiner from $\pi$ to $\rho$, then $T\pi(p)=\rho(p)T$ for every
$p\in\mathbb{C}[G]$, and $T^*$ is an intertwiner from $\rho$ to $\pi$, because $T^*\rho(g)=(\rho(g^{-1})T)^*=(T\pi(g^{-1}))^*=\pi(g)T^*$.
The orthogonal projection of $H_\pi$ onto a closed invariant subspace $K$ commutes with $\pi(g)$, since $K^\perp$ is invariant as well:
$\langle\pi(g)\xi,\eta\rangle=\langle\xi,\pi(g^{-1})\eta\rangle=0$ for $\xi\in K^\perp$ and $\eta\in K$.

:::{prf:definition} Mixing representations
:label: def-mixing-representation

A unitary representation $\pi$ of a group $G$ with the discrete topology is *mixing*, or a *$c_0$-representation*, if for all $\xi,\eta\in
H_\pi$ the function $g\mapsto\langle\pi(g)\xi,\eta\rangle$ vanishes at infinity on $G$, that is, if $\{g\in
G:|\langle\pi(g)\xi,\eta\rangle|\geq\varepsilon\}$ is finite for every $\varepsilon>0$.
:::

It is enough to consider the functions $g\mapsto\langle\pi(g)\xi,\xi\rangle$, because
$4\langle\pi(g)\xi,\eta\rangle=\sum_{k=0}^3i^k\langle\pi(g)(\xi+i^k\eta),\xi+i^k\eta\rangle$. Every unitary representation of a finite group
is mixing. A measure-preserving action of a group with the discrete topology on a probability space is mixing (compare
{prf:ref}`def-mixing-action`) if and only if its Koopman representation on the functions with integral $0$ is mixing; compare
{prf:ref}`thm-mixing-and-square-integrable-functions`.

:::{prf:proposition} Rules for mixing representations
:label: prop-mixing-representations

Let $\pi$ be a unitary representation of a group $G$.

1. Let $D\subseteq H_\pi$ be a total set such that $g\mapsto\langle\pi(g)\xi,\eta\rangle$ vanishes at infinity for all $\xi,\eta\in D$. Then
   $\pi$ is mixing. If $\xi$ is a cyclic vector for $\pi$ and $g\mapsto\langle\pi(g)\xi,\xi\rangle$ vanishes at infinity, then $\pi$ is
   mixing.
1. Every representation that embeds in a mixing representation is mixing. The sum of a family of mixing representations is mixing, and so is
   the conjugate of a mixing representation. If $\pi$ is mixing, then $\pi\otimes\rho$ is mixing for every unitary representation $\rho$ of
   $G$, and the restriction of $\pi$ to every subgroup of $G$ is mixing.
1. Let $G$ be infinite and $\pi$ mixing. If $\xi\in H_\pi$ is not $0$, then the set $\pi(G)\xi$ is not relatively compact for the norm. The
   only finite-dimensional invariant subspace of $H_\pi$ is $0$, and $0$ is the only intertwiner from $\pi$ to a finite-dimensional unitary
   representation of $G$ and the only one from such a representation to $\pi$.
:::

:::{prf:proof}
(1) The matrix coefficients are linear in $\xi$ and conjugate linear in $\eta$, so they vanish at infinity for all $\xi$ and $\eta$ in the
span of $D$. For arbitrary $\xi,\eta\in H_\pi$ and $\xi',\eta'$ in the span of $D$

$$
\bigl|\langle\pi(g)\xi,\eta\rangle-\langle\pi(g)\xi',\eta'\rangle\bigr|\leq\|\xi-\xi'\|\,\|\eta\|+\|\xi'\|\,\|\eta-\eta'\|
\qquad(g\in G).
$$

So $g\mapsto\langle\pi(g)\xi,\eta\rangle$ is a uniform limit of functions that vanish at infinity, and vanishes at infinity. If $\xi$ is
cyclic and $\varphi(g)=\langle\pi(g)\xi,\xi\rangle$, let $D=\{\pi(h)\xi:h\in G\}$. Then
$\langle\pi(g)\pi(h)\xi,\pi(k)\xi\rangle=\varphi(k^{-1}gh)$, and $g\mapsto k^{-1}gh$ is a bijection of $G$. So these functions vanish at
infinity if $\varphi$ does.

(2) If $V$ is an embedding of $\sigma$ in $\pi$, then $\langle\sigma(g)\xi,\eta\rangle=\langle\pi(g)V\xi,V\eta\rangle$. For sums use (1)
with the set of the vectors with at most one nonzero coordinate; the coefficient of two vectors that live in different summands is $0$. The
coefficients of $\overline\pi$ are the complex conjugates of those of $\pi$. For $\pi\otimes\rho$ use (1) with the set of the elementary
tensors, which is total ({prf:ref}`prop-elementary-tensors`): the function
$g\mapsto\langle\pi(g)\xi,\xi'\rangle\langle\rho(g)\zeta,\zeta'\rangle$ is the product of a function that vanishes at infinity and a bounded
function. The restriction to a subgroup $H$ of a function that vanishes at infinity on $G$ vanishes at infinity on $H$.

(3) Suppose that $\pi(G)\xi$ is relatively compact. Choose distinct elements $g_1,g_2,\dots$ of $G$. After passing to a subsequence,
$\pi(g_n)\xi$ converges in norm to a vector $\zeta$, and $\|\zeta\|=\|\xi\|$. Then $\langle\pi(g_n)\xi,\zeta\rangle\to\|\zeta\|^2$. The left
side tends to $0$, because $\pi$ is mixing and the $g_n$ are distinct. So $\xi=0$. In a finite-dimensional invariant subspace every orbit is
bounded and hence relatively compact, so the subspace is $0$. The range of an intertwiner from a finite-dimensional representation to $\pi$
is a finite-dimensional invariant subspace. If $T$ is an intertwiner from $\pi$ to a finite-dimensional representation, then $T^*$ is one in
the other direction, so $T^*=0$ and $T=0$.
:::

(sec-rrd-regular)=
## The regular representation

:::{prf:definition} The regular representation
:label: def-regular-representation

Let $G$ be a group with the discrete topology. The *left regular representation* $\lambda=\lambda_G$ and the *right regular representation*
$\rho=\rho_G$ of $G$ are the unitary representations on $\ell^2(G)$ with

$$
(\lambda(g)f)(h)=f(g^{-1}h),\qquad(\rho(g)f)(h)=f(hg)\qquad(g,h\in G,\ f\in\ell^2(G)).
$$

The left regular representation is also called *the regular representation*. A *multiple of the regular representation* is a representation
$\lambda^{(I)}$ on $\ell^2(I,\ell^2(G))$ for a set $I$. For $I=\mathbb{N}$ it is the *countably infinite multiple* $\lambda^{(\mathbb{N})}$.
:::

For a finite group this is the left regular representation of the group algebra; compare
{prf:ref}`def-permutation-and-regular-representations`.

:::{prf:proposition} Rules for the regular representation
:label: prop-rules-for-the-regular-representation

Let $G$ be a group with the regular representations $\lambda$ and $\rho$.

1. For $g,h\in G$ we have $\lambda(g)\delta_h=\delta_{gh}$, $\rho(g)\delta_h=\delta_{hg^{-1}}$, and $\lambda(g)\rho(h)=\rho(h)\lambda(g)$.
   The vector $\delta_e$ is cyclic for $\lambda$ and for $\rho$. The unitary operator $(Jf)(h)=f(h^{-1})$ satisfies $J\lambda(g)J=\rho(g)$,
   so $\lambda$ and $\rho$ are equivalent; and $f\mapsto\overline f$ is an equivalence of $\lambda$ with its conjugate representation
   $\overline\lambda$.
1. For $p\in\mathbb{C}[G]$ we have $\lambda(p)\delta_e=p$ and $\|p\|_2\leq\|\lambda(p)\|$. In particular $\lambda(p)=0$ only if $p=0$.
1. If $p=a^**a$ with $a\in\mathbb{C}[G]$, then $|p(g)|\leq\|\lambda(a)\delta_e\|^2=\|a\|_2^2$ for every $g\in G$.
1. Every representation that embeds in a multiple of $\lambda$ is mixing. More precisely, if $u,w\in\ell^2(I,\ell^2(G))$ and $u$ is
   different from $0$ at only finitely many points of $G\times I$, then $g\mapsto\langle\lambda^{(I)}(g)u,w\rangle$ belongs to $\ell^2(G)$;
   if $w$ has the same property, then this function is $0$ outside a finite set.
1. If a unitary representation of $G$ on a separable Hilbert space embeds in $\lambda^{(I)}$ for some set $I$, then it embeds in
   $\lambda^{(\mathbb{N})}$.
:::

:::{prf:proof}
(1) The first formulas follow from the definitions, and so does the commutation, since $f(g^{-1}(kh))=f((g^{-1}k)h)$. The orbits of
$\delta_e$ under $\lambda$ and under $\rho$ consist of all $\delta_h$. We have
$(J\lambda(g)Jf)(h)=(\lambda(g)Jf)(h^{-1})=(Jf)(g^{-1}h^{-1})=f(hg)$. The map $f\mapsto\overline f$ is a linear isometry of $\ell^2(G)$ onto
its conjugate Hilbert space, and $\overline{\lambda(g)f}=\lambda(g)\overline f$.

(2) By (1), $\lambda(p)\delta_e=\sum_gp(g)\delta_g=p$. Since $\|\delta_e\|=1$, the inequality follows.

(3) We have $\delta_g=\rho(g^{-1})\delta_e$, and $\rho(g^{-1})$ commutes with $\lambda(a)$. So

$$
p(g)=\langle\lambda(p)\delta_e,\delta_g\rangle=\langle\lambda(a)\delta_e,\lambda(a)\delta_g\rangle=\langle\lambda(a)\delta_e,\rho(g^{-1})\lambda(a)\delta_e\rangle ,
$$

and the Cauchy–Schwarz inequality gives the claim.

(4) By linearity we may take $u=\delta_{(h,i)}$, the vector whose $i$th coordinate is $\delta_h$ and whose other coordinates are $0$. Then
$\langle\lambda^{(I)}(g)u,w\rangle=\overline{w(gh,i)}$, where $w(k,i)$ is the value at $k$ of the $i$th coordinate of $w$. This is
square-summable in $g$, and it is $0$ for all but finitely many $g$ if $w$ is $0$ outside a finite set. The vectors $u$ of this kind are
total, so $\lambda^{(I)}$ is mixing, and so is everything that embeds in it ({prf:ref}`prop-mixing-representations`).

(5) Let $V$ be an embedding of $\sigma$ in $\lambda^{(I)}$, and let $\xi_1,\xi_2,\dots$ be a dense sequence in $H_\sigma$. Each vector
$V\xi_n$ has only countably many nonzero coordinates, so there is a countable set $I_0\subseteq I$ such that
$V\xi_n\in\ell^2(I_0,\ell^2(G))$ for all $n$, and then $V$ maps $H_\sigma$ into this closed subspace. So $\sigma$ embeds in
$\lambda^{(I_0)}$, and hence in $\lambda^{(\mathbb{N})}$.
:::

:::{prf:definition} Representations bounded by the regular representation
:label: def-bounded-by-the-regular-representation

Let $G$ be a group. A unitary representation $\pi$ of $G$ is *bounded by the regular representation* if

$$
\|\pi(p)\|\leq\|\lambda(p)\|\qquad\text{for every }p\in\mathbb{C}[G].
$$
:::

:::{prf:proposition} Representations bounded by the regular representation
:label: prop-bounded-by-the-regular-representation

Let $G$ be a group, and let $A$ be the norm closure of $\lambda(\mathbb{C}[G])$ in $B(\ell^2(G))$, a C*-algebra that contains the identity.

1. Every representation that embeds in a multiple of $\lambda$ is bounded by the regular representation. Sums of representations bounded by
   the regular representation, their subrepresentations, and their conjugates are bounded by the regular representation.
1. For a unitary representation $\pi$ of $G$ the following are equivalent: $\pi$ is bounded by the regular representation; there is a unital
   $*$-homomorphism $\widetilde\pi\colon A\to B(H_\pi)$ with $\widetilde\pi(\lambda(p))=\pi(p)$ for every $p\in\mathbb{C}[G]$; and $\pi$ is
   weakly contained in $\{\lambda\}$ in the sense of {prf:ref}`thm-unitary-dual`(2).
:::

:::{prf:proof}
(1) The operator $\bigl(\bigoplus_i\pi_i\bigr)(p)$ acts in each coordinate by $\pi_i(p)$, so its norm is $\sup_i\|\pi_i(p)\|$. This gives
the claim for sums, and for multiples of $\lambda$. A restriction to an invariant subspace has at most the same norm. For the conjugate let
$\overline p$ be the function with the values $\overline{p(g)}$. The map $\overline\pi(p)$ is the map $\pi(\overline p)$, so
$\|\overline\pi(p)\|=\|\pi(\overline p)\|\leq\|\lambda(\overline p)\|=\|\overline\lambda(p)\|=\|\lambda(p)\|$, where the last equation holds
because $\overline\lambda$ is equivalent to $\lambda$ ({prf:ref}`prop-rules-for-the-regular-representation`(1)).

(2) If $\pi$ is bounded by the regular representation, then $\lambda(p)\mapsto\pi(p)$ is a well-defined contractive $*$-homomorphism on a
dense subalgebra of $A$, and it extends by continuity. Suppose that $\widetilde\pi$ exists. The representations of $C^*(G)$ that extend
$\pi$ and $\lambda$ satisfy $\pi(x)=\widetilde\pi(\lambda(x))$ for $x\in\mathbb{C}[G]$, and by density for $x\in C^*(G)$. So
$\ker\lambda\subseteq\ker\pi$, which is the weak containment. If finally $\ker\lambda\subseteq\ker\pi$, then $\pi$ factors through
$C^*(G)/\ker\lambda$, and the norm of the image of $p$ in this quotient is $\|\lambda(p)\|$ by {prf:ref}`thm-homomorphisms`. A
$*$-homomorphism between C*-algebras is contractive by the same theorem, so $\|\pi(p)\|\leq\|\lambda(p)\|$.
:::

:::{prf:proposition} Tensor products with the regular representation
:label: prop-tensoring-the-regular-representation

Let $\pi$ be a unitary representation of a group $G$ on a Hilbert space $H$, and let $B$ be an orthonormal basis of $H$.

1. Identify $\ell^2(G)\otimes H$ with $\ell^2(G,H)$ such that $f\otimes\xi$ is the function $h\mapsto f(h)\xi$. The formula
   $(WF)(h)=\pi(h)^{-1}F(h)$ defines a unitary operator $W$ on $\ell^2(G,H)$ with

   $$
     W\bigl(\lambda(g)\otimes\pi(g)\bigr)W^*=\lambda(g)\otimes1\qquad(g\in G).
   $$

   So $\lambda\otimes\pi$ is equivalent to $\lambda^{(B)}$.
1. If a unitary representation $\sigma$ of $G$ embeds in $\lambda^{(I)}$ for a set $I$, then $\sigma\otimes\pi$ and $\pi\otimes\sigma$ embed
   in $\lambda^{(I\times B)}$. If in addition $H$ and $H_\sigma$ are separable, then they embed in $\lambda^{(\mathbb{N})}$.
:::

:::{prf:proof}
(1) The identification is given by {prf:ref}`prop-elementary-tensors`(4): the map $(f,\xi)\mapsto(h\mapsto f(h)\xi)$ is bilinear, it
respects the products of the inner products, and its values span a dense subspace, which contains all functions with finite support. Each
$\pi(h)^{-1}$ is unitary, so $W$ is unitary. The operator $\lambda(g)\otimes\pi(g)$ maps $F$ to the function $h\mapsto\pi(g)F(g^{-1}h)$,
because this holds for the elementary tensors. We have

$$
\pi(h)^{-1}\pi(g)F(g^{-1}h)=\pi(g^{-1}h)^{-1}F(g^{-1}h)=(WF)(g^{-1}h).
$$

So $W(\lambda(g)\otimes\pi(g))=(\lambda(g)\otimes1)W$. The map that sends $F\in\ell^2(G,H)$ to the family of the functions $h\mapsto\langle
F(h),b\rangle$ with $b\in B$ is a unitary operator onto $\ell^2(B,\ell^2(G))$: it is isometric because $\|F(h)\|^2=\sum_b|\langle
F(h),b\rangle|^2$, and the family $(f_b)_b$ is the image of the function $h\mapsto\sum_bf_b(h)b$. It is an equivalence of $\lambda\otimes1$
with $\lambda^{(B)}$.

(2) Let $V$ be an embedding of $\sigma$ in $\lambda^{(I)}$. Then $V\otimes1$ is an intertwiner from $\sigma\otimes\pi$ to
$\lambda^{(I)}\otimes\pi$, and it is an isometry since $(V\otimes1)^*(V\otimes1)=V^*V\otimes1=1$. The map
$(f_i)_i\otimes\xi\mapsto(f_i\otimes\xi)_i$ extends to an equivalence of $\lambda^{(I)}\otimes\pi$ with the multiple
$(\lambda\otimes\pi)^{(I)}$, again by {prf:ref}`prop-elementary-tensors`(4). This multiple is equivalent to $\lambda^{(I\times B)}$ by (1).
The interchange of the factors is an equivalence of $\pi\otimes\sigma$ with $\sigma\otimes\pi$. If $H$ and $H_\sigma$ are separable, then so
is $H_\sigma\otimes H$, and {prf:ref}`prop-rules-for-the-regular-representation`(5) gives the last claim.
:::

(sec-rrd-disjoint)=
## Disjoint representations

:::{prf:definition} Disjoint representations
:label: def-disjoint-representations

Two unitary representations $\pi$ and $\rho$ of a group $G$ are *disjoint* if no subrepresentation of $\pi$ on a nonzero space is equivalent
to a subrepresentation of $\rho$.
:::

The condition is symmetric in $\pi$ and $\rho$. A representation on the zero space is disjoint from every representation, and a
representation on a nonzero space is not disjoint from itself.

:::{prf:proposition} Characterisations of disjoint representations
:label: prop-disjoint-representations

Let $\pi$ and $\rho$ be unitary representations of a group $G$.

1. Let $T$ be an intertwiner from $\pi$ to $\rho$. Then $(\ker T)^\perp$ and the closure of $T(H_\pi)$ are invariant subspaces, and there is
   an intertwiner $U$ from $\pi$ to $\rho$ that is a partial isometry with initial space $(\ker T)^\perp$ and final space
   $\overline{T(H_\pi)}$. So $U$ is an equivalence of the subrepresentations of $\pi$ and $\rho$ on these two spaces. If $T$ is injective,
   then $\pi$ embeds in $\rho$.
1. The following are equivalent:

   - (a) $\pi$ and $\rho$ are disjoint;
   - (b) the only intertwiner from $\pi$ to $\rho$ is $0$;
   - (c) the only intertwiner from $\rho$ to $\pi$ is $0$;
   - (d) the orthogonal projection of $H_\pi\oplus H_\rho$ onto $H_\pi\oplus0$ belongs to the double commutant $\{\pi(g)\oplus\rho(g):g\in
     G\}''$.
1. If $\rho$ is disjoint from every member of a family $(\pi_i)_{i\in I}$ of unitary representations of $G$, then $\rho$ is disjoint from
   $\bigoplus_{i\in I}\pi_i$ and from every representation that embeds in it. In particular, for a nonempty set $I$, the representation
   $\rho$ is disjoint from $\pi$ if and only if it is disjoint from $\pi^{(I)}$.
:::

:::{prf:proof}
(1) If $T\xi=0$, then $T\pi(g)\xi=\rho(g)T\xi=0$. So $\ker T$ is invariant, and so are its orthogonal complement and the closure of the
range. On $H=H_\pi\oplus H_\rho$ let $S(\xi,\eta)=(0,T\xi)$. Then $S$ belongs to the commutant $N=\{\pi(g)\oplus\rho(g):g\in G\}'$, which is
a von Neumann algebra because the set of the operators $\pi(g)\oplus\rho(g)$ contains the adjoints of its members. Let $S=W|S|$ be the polar
decomposition ({prf:ref}`thm-polar-decomposition`). The partial isometry $W$ belongs to the von Neumann algebra generated by $S$, and so to
$N$. Its initial space is the closure of the range of $|S|$, which is $(\ker S)^\perp=(\ker T)^\perp\oplus0$, because $|S|$ is self-adjoint
with the same kernel as $S$. Its final space is $\overline{S(H)}=0\oplus\overline{T(H_\pi)}$. So $W(\xi,\eta)=(0,U\xi)$ for a partial
isometry $U$ with the asserted initial and final spaces, and $U$ is an intertwiner because $W\in N$. If $T$ is injective, then the initial
space of $U$ is $H_\pi$, so $U$ is an embedding.

(2) If there is an intertwiner $T\neq0$ from $\pi$ to $\rho$, then $(\ker T)^\perp\neq0$, and by (1) the representations are not disjoint.
So (a) implies (b). If $K\subseteq H_\pi$ is a nonzero closed invariant subspace and $V$ is an equivalence of the subrepresentation on $K$
with a subrepresentation of $\rho$, then $\xi\mapsto VP_K\xi$ is a nonzero intertwiner from $\pi$ to $\rho$, because the orthogonal
projection $P_K$ commutes with $\pi$. So (b) implies (a). The statements (b) and (c) are equivalent since $T\mapsto T^*$ exchanges the
intertwiners in the two directions. An operator on $H_\pi\oplus H_\rho$ is a matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ of bounded
operators, and it belongs to $N$ if and only if $a\in\pi(G)'$, $d\in\rho(G)'$, $c$ is an intertwiner from $\pi$ to $\rho$, and $b$ is one
from $\rho$ to $\pi$. The projection in (d) is $E=\begin{pmatrix}1&0\\0&0\end{pmatrix}$, and it commutes with such a matrix if and only if
$b=0$ and $c=0$. So $E\in N'$ if and only if (b) and (c) hold.

(3) Let $T$ be an intertwiner from $\rho$ to $\bigoplus_i\pi_i$, and let $P_i$ be the $i$th coordinate map, which is an intertwiner from the
sum to $\pi_i$. Then $P_iT=0$ for every $i$ by (2), so $T=0$. If $V$ is an embedding of $\sigma$ in the sum and $T$ is an intertwiner from
$\rho$ to $\sigma$, then $VT=0$, and $T=0$. So the assertions follow from (2). The last claim holds because $\pi$ embeds in $\pi^{(I)}$.
:::

:::{prf:remark} Finite groups and finite-dimensional representations
:label: rem-finite-groups-and-disjointness

If $G$ is a finite group, then only the representations on the zero space are disjoint from $\lambda$: for a unitary representation $\pi$ of
$G$ and a vector $\xi\neq0$ in $H_\pi$ the map $f\mapsto\sum_{g\in G}f(g)\pi(g)\xi$ is an intertwiner from $\lambda$ to $\pi$, and it maps
$\delta_e$ to $\xi$. If $G$ is infinite, then every finite-dimensional unitary representation of $G$ is disjoint from $\lambda$, by
{prf:ref}`prop-mixing-representations`(3), since $\lambda$ is mixing. So for an infinite group it is easy to find representations disjoint
from the regular one, and the difficulty is to find one that is mixing.
:::

:::{prf:proposition} The part of a representation inside a multiple of the regular representation
:label: prop-decomposition-with-respect-to-the-regular-representation

Let $\pi$ be a unitary representation of a group $G$ on a separable Hilbert space $H$. Let $H_s$ be the intersection of the kernels of all
intertwiners from $\pi$ to $\lambda$, and let $H_r=H_s^\perp$. Then $H=H_r\oplus H_s$, both summands are invariant, the subrepresentation on
$H_r$ embeds in $\lambda^{(\mathbb{N})}$, and the subrepresentation on $H_s$ is disjoint from $\lambda$. If $H=K_r\oplus K_s$ is any
orthogonal decomposition into closed invariant subspaces such that the subrepresentation on $K_r$ embeds in a multiple of $\lambda$ and the
subrepresentation on $K_s$ is disjoint from $\lambda$, then $K_r=H_r$ and $K_s=H_s$.
:::

:::{prf:proof}
The kernels are closed invariant subspaces, so $H_s$ and $H_r$ are. Let $T$ be an intertwiner from the subrepresentation on $H_s$ to
$\lambda$, and let $P$ be the orthogonal projection onto $H_s$. Then $TP$ is an intertwiner from $\pi$ to $\lambda$, so it vanishes on
$H_s$, and $T=0$. So the subrepresentation on $H_s$ is disjoint from $\lambda$ ({prf:ref}`prop-disjoint-representations`(2)).

The open sets $\{\xi\in H:T\xi\neq0\}$, for the intertwiners $T$ from $\pi$ to $\lambda$, have the union $H\setminus H_s$. A separable
metric space is second countable, and so are its subspaces. So by {prf:ref}`thm-second-countable-lindelof` countably many of these sets have
the same union. So there is a sequence $T_0,T_1,\dots$ of intertwiners with $\bigcap_i\ker T_i=H_s$; if finitely many suffice, let the
others be $0$. We may assume that $\|T_i\|\leq1$. The formula $T\xi=(2^{-i}T_i\xi)_{i\in\mathbb{N}}$ defines an intertwiner from $\pi$ to
$\lambda^{(\mathbb{N})}$ with the kernel $H_s$. Its restriction to $H_r$ is injective, and {prf:ref}`prop-disjoint-representations`(1) gives
an embedding of the subrepresentation on $H_r$ in $\lambda^{(\mathbb{N})}$.

Let $H=K_r\oplus K_s$ be as in the last assertion. An intertwiner from $\pi$ to $\lambda$ restricts to one from the subrepresentation on
$K_s$, so it vanishes there, and $K_s\subseteq H_s$. Let $V$ be an embedding of the subrepresentation on $K_r$ in $\lambda^{(I)}$. If
$\xi\in K_r$ is not $0$, then some coordinate of $V\xi$ is not $0$. The orthogonal projection of $H$ onto $K_r$, followed by $V$ and by the
$i$th coordinate map, is an intertwiner from $\pi$ to $\lambda$, and for a suitable $i$ it does not vanish at $\xi$. So $\xi\notin H_s$, and
therefore $K_r\cap H_s=0$. A vector $\xi\in H_s$ is a sum $\xi_r+\xi_s$ with $\xi_r\in K_r$ and $\xi_s\in K_s\subseteq H_s$. Then $\xi_r\in
K_r\cap H_s=0$, so $\xi\in K_s$. So $K_s=H_s$ and $K_r=K_s^\perp=H_r$.
:::

:::{prf:proposition} Square-summable matrix coefficients
:label: prop-square-summable-coefficients

Let $\sigma$ be a unitary representation of a group $G$ on a Hilbert space $H$.

1. Let $H$ be separable. If there is a total set $D\subseteq H$ such that the function $g\mapsto\langle\sigma(g)\xi,\eta\rangle$ belongs to
   $\ell^2(G)$ for all $\xi,\eta\in D$, then $\sigma$ embeds in $\lambda^{(\mathbb{N})}$. Conversely, if $\sigma$ embeds in a multiple of
   $\lambda$, then there is a dense linear subspace $D$ of $H$ with this property.
1. If $\sigma$ embeds in $\lambda^{(\mathbb{N})}$, then $\sigma\oplus\lambda^{(\mathbb{N})}$ is equivalent to $\lambda^{(\mathbb{N})}$. If
   moreover $\lambda^{(\mathbb{N})}$ embeds in $\sigma$, then $\sigma$ is equivalent to $\lambda^{(\mathbb{N})}$.
1. Let $(\xi_i)_{i\in I}$ be a family of vectors of $H$ such that the vectors $\sigma(g)\xi_i$ with $(g,i)\in G\times I$ form an orthonormal
   family. Then $\lambda^{(I)}$ embeds in $\sigma$.
:::

:::{prf:proof}
(1) Let $\xi\in D$. Let $\operatorname{dom}(A)$ be the set of the $f\in H$ for which $g\mapsto\langle f,\sigma(g)\xi\rangle$ belongs to
$\ell^2(G)$, and for $f\in \operatorname{dom}(A)$ let $Af$ be this function. The operator $A$ is linear, and $\operatorname{dom}(A)$
contains $D$, because $\langle\eta,\sigma(g)\xi\rangle$ is the complex conjugate of $\langle\sigma(g)\xi,\eta\rangle$. So
$\operatorname{dom}(A)$ is dense. The operator $A$ is closed ({prf:ref}`def-closed-operator`): if $f_n\to f$ in $H$ and $Af_n\to k$ in
$\ell^2(G)$, then $k(g)=\lim_n\langle f_n,\sigma(g)\xi\rangle=\langle f,\sigma(g)\xi\rangle$ for every $g$, so that $f\in
\operatorname{dom}(A)$ and $Af=k$. Moreover

$$
\langle\sigma(h)f,\sigma(g)\xi\rangle=\langle f,\sigma(h^{-1}g)\xi\rangle\qquad(g,h\in G),
$$

so $\sigma(h)$ maps $\operatorname{dom}(A)$ into itself and $A\sigma(h)f=\lambda(h)Af$. Hence the graph $\Gamma=\{(f,Af):f\in
\operatorname{dom}(A)\}$ is a closed subspace of $H\oplus\ell^2(G)$ that is invariant under $\sigma\oplus\lambda$, and the orthogonal
projection $Q$ onto $\Gamma$ commutes with $\sigma\oplus\lambda$. For $f\in H$ let $T_\xi f$ be the second coordinate of $Q(f,0)$. This is
an intertwiner from $\sigma$ to $\lambda$.

We claim that $\langle f,\xi\rangle=0$ if $T_\xi f=0$. In this case $Q(f,0)=(v,0)$ with $v\in \operatorname{dom}(A)$ and $Av=0$. The vector
$(f,0)-(v,0)=(f-v,0)$ is orthogonal to $\Gamma$, so $f-v$ is orthogonal to $\operatorname{dom}(A)$, which is dense. So $f=v$, and $\langle
f,\xi\rangle=(Af)(e)=0$.

A vector $f$ in the kernels of all intertwiners from $\sigma$ to $\lambda$ is therefore orthogonal to $D$, and $f=0$. In the notation of
{prf:ref}`prop-decomposition-with-respect-to-the-regular-representation` this says that $H_s=0$, so $\sigma$ embeds in
$\lambda^{(\mathbb{N})}$.

Conversely, let $V$ be an embedding of $\sigma$ in $\lambda^{(I)}$. Let $D$ be the set of the vectors $V^*u$ where $u\in\ell^2(I,\ell^2(G))$
is different from $0$ at only finitely many points of $G\times I$. Since $V^*V=1$, the operator $V^*$ is surjective, and it is continuous.
So $D$ is a dense subspace of $H$. For two such vectors $\langle\sigma(g)V^*u,V^*w\rangle=\langle
V^*\lambda^{(I)}(g)u,V^*w\rangle=\langle\lambda^{(I)}(g)u,VV^*w\rangle$, and this function of $g$ belongs to $\ell^2(G)$ by
{prf:ref}`prop-rules-for-the-regular-representation`(4).

(2) The representation $\lambda^{(\mathbb{N})}$ is equivalent to $\sigma\oplus\sigma'$, where $\sigma'$ is its subrepresentation on the
orthogonal complement of the image of an embedding of $\sigma$. A bijection of $\mathbb{N}\times\mathbb{N}$ with $\mathbb{N}$ gives an
equivalence of $\lambda^{(\mathbb{N})}$ with its own multiple $(\lambda^{(\mathbb{N})})^{(\mathbb{N})}$. Writing $\cong$ for equivalence, we
get

$$
\lambda^{(\mathbb{N})}\cong(\sigma\oplus\sigma')^{(\mathbb{N})}\cong\sigma^{(\mathbb{N})}\oplus(\sigma')^{(\mathbb{N})}
\cong\sigma\oplus\sigma^{(\mathbb{N})}\oplus(\sigma')^{(\mathbb{N})}\cong\sigma\oplus\lambda^{(\mathbb{N})}.
$$

If $\lambda^{(\mathbb{N})}$ embeds in $\sigma$, then $\sigma\cong\lambda^{(\mathbb{N})}\oplus\sigma_0$ for a subrepresentation $\sigma_0$ of
$\sigma$. It embeds in $\lambda^{(\mathbb{N})}$ as well, so $\sigma\cong\lambda^{(\mathbb{N})}$ by what we have proved.

(3) Let $\delta_{(g,i)}$ be the vector of $\ell^2(I,\ell^2(G))$ whose $i$th coordinate is $\delta_g$ and whose other coordinates are $0$.
There is an isometry $U$ with $U\delta_{(g,i)}=\sigma(g)\xi_i$ for all $(g,i)$, because it maps an orthonormal basis to an orthonormal
family. And $U\lambda^{(I)}(h)\delta_{(g,i)}=\sigma(hg)\xi_i=\sigma(h)U\delta_{(g,i)}$.
:::

By (2), the countably infinite multiple of the regular representation absorbs every representation that embeds in it. A single vector $\xi$
whose orbit is orthonormal generates a copy of the regular representation; this is the case $|I|=1$ of (3).

:::{prf:proposition} The group of the integers
:label: prop-representations-of-the-integers

Let $\mathbb{T}=\{z\in\mathbb{C}:|z|=1\}$, and let $m$ be the image of Lebesgue measure on $[0,1)$ under $t\mapsto e^{2\pi it}$. For a
finite Borel measure $\mu$ on $\mathbb{T}$ let $\pi_\mu$ be the unitary representation of $\mathbb{Z}$ on $L^2(\mu)$ with

$$
(\pi_\mu(n)f)(z)=z^nf(z).
$$

1. The unitary operator $\ell^2(\mathbb{Z})\to L^2(m)$ that maps $\delta_n$ to the function $z^n$ is an equivalence of the regular
   representation of $\mathbb{Z}$ with $\pi_m$. So for $p\in\mathbb{C}[\mathbb{Z}]$ and $\widehat p(z)=\sum_np(n)z^n$ we have
   $\|\lambda(p)\|=\sup_{z\in\mathbb{T}}|\widehat p(z)|$, and every $\pi_\mu$ is bounded by the regular representation.
1. For finite Borel measures $\mu$ and $\nu$ on $\mathbb{T}$ the representations $\pi_\mu$ and $\pi_\nu$ are disjoint if and only if $\mu$
   and $\nu$ are mutually singular. The representation $\pi_\mu$ embeds in a multiple of the regular representation if and only if $\mu\ll
   m$.
1. The representation $\pi_\mu$ is mixing if and only if $\int z^n\,d\mu(z)\to0$ as $|n|\to\infty$.
:::

:::{prf:proof}
Finite linear combinations of the functions $z^n$ with $n\in\mathbb{Z}$ are called trigonometric polynomials here. They are uniformly dense
in the space $C(\mathbb{T})$ of the continuous functions ({prf:ref}`thm-stone-weierstrass-complex`), and $C(\mathbb{T})$ is dense in
$L^2(\mu)$ for every finite Borel measure $\mu$ ({prf:ref}`thm-density-continuous-functions`). So the functions $z^n$ form a total set in
$L^2(\mu)$.

(1) The functions $z^n$ form an orthonormal basis of $L^2(m)$ by {prf:ref}`thm-fourier-series-on-the-torus` for the torus of dimension $1$,
which is identified with $\mathbb{T}$ by $t+\mathbb{Z}\mapsto e^{2\pi it}$. Multiplication by $z^k$ maps $z^n$ to $z^{n+k}$, so the operator
is an equivalence. The operator $\pi_\mu(p)$ is the multiplication by $\widehat p$, so its norm is at most $\sup|\widehat p|$. For $\mu=m$
the norm is equal to this number, because the continuous function $\widehat p$ is close to its largest absolute value on a nonempty open
set, and such a set has positive measure for $m$.

(2) Let $T$ be an intertwiner from $\pi_\mu$ to $\pi_\nu$, and let $h=T1\in L^2(\nu)$. Then $T(z^n)=z^nh$, so $Tq=qh$ for every
trigonometric polynomial $q$, and

$$
\int|q|^2|h|^2\,d\nu\leq\|T\|^2\int|q|^2\,d\mu .
$$ (eq-rrd-domination)

By uniform approximation this holds for every $q\in C(\mathbb{T})$. Let $B\subseteq\mathbb{T}$ be a Borel set. Since $C(\mathbb{T})$ is
dense in $L^2$ of the finite measure $\mu+|h|^2\nu$, we can approximate $1_B$ there by functions in $C(\mathbb{T})$, and
{eq}`eq-rrd-domination` holds for $q=1_B$: $\int_B|h|^2\,d\nu\leq\|T\|^2\mu(B)$. If $\mu$ and $\nu$ are mutually singular, choose $B$ with
$\mu(B)=0$ and $\nu(\mathbb{T}\setminus B)=0$. We get $h=0$ almost everywhere for $\nu$, so $T$ vanishes on the trigonometric polynomials,
and $T=0$. So $\pi_\mu$ and $\pi_\nu$ are disjoint ({prf:ref}`prop-disjoint-representations`(2)).

Suppose that $\mu$ and $\nu$ are not mutually singular. By the Lebesgue decomposition ({prf:ref}`thm-lebesgue-decomposition`)
$\nu=f\mu+\nu_s$ with a measurable function $f\geq0$ and a measure $\nu_s$ that vanishes outside a set $N$ with $\mu(N)=0$. The function $f$
is finite almost everywhere for $\mu$, since $\nu$ is finite, and it is not $0$ almost everywhere for $\mu$. So the set
$B=\{z\in\mathbb{T}\setminus N:0<f(z)<\infty\}$ has $\mu(B)>0$, and $\nu(E)=\int_Ef\,d\mu$ for every Borel set $E\subseteq B$. The map
$k\mapsto f^{1/2}k$ is a unitary operator from the space of the functions in $L^2(\nu)$ that vanish outside $B$ onto the space of the
functions in $L^2(\mu)$ that vanish outside $B$; the inverse map is $k\mapsto f^{-1/2}k$. Both spaces are closed and invariant, they are not
$0$ since $\nu(B)>0$, and the operator commutes with the multiplication by $z^n$. So $\pi_\mu$ and $\pi_\nu$ are not disjoint.

If $\mu\ll m$, then $\mu=fm$ for a function $f\geq0$ with $0\leq f<\infty$, and $k\mapsto f^{1/2}k$ is an embedding of $\pi_\mu$ in $\pi_m$.
If $\mu$ is not absolutely continuous with respect to $m$, let $\mu_s\neq0$ be its singular part, and let $N$ be a Borel set with $m(N)=0$
and $\mu_s(\mathbb{T}\setminus N)=0$. The functions in $L^2(\mu)$ that vanish outside $N$ form a closed invariant subspace on which
$\pi_\mu$ is equivalent to $\pi_{\mu_s}$. This nonzero representation is disjoint from $\pi_m$ by what we have proved, and so from all
multiples of $\pi_m$ ({prf:ref}`prop-disjoint-representations`(3)). So $\pi_\mu$ does not embed in a multiple of $\pi_m$.

(3) We have $\langle\pi_\mu(n)z^k,z^l\rangle=\int z^{n+k-l}\,d\mu(z)$. For $k=l$ this gives one direction. The other one is
{prf:ref}`prop-mixing-representations`(1), since the functions $z^k$ form a total set.
:::

A finite Borel measure $\mu$ on $\mathbb{T}$ with $\int z^n\,d\mu(z)\to0$ as $|n|\to\infty$ is called a *Rajchman measure*. So $\pi_\mu$ is
mixing and disjoint from the regular representation if and only if $\mu$ is a Rajchman measure that is singular with respect to $m$.

(sec-rrd-von-neumann)=
## The von Neumann algebra of an infinite group

:::{prf:proposition} The trace of the group von Neumann algebra
:label: prop-canonical-trace-of-a-group-von-neumann-algebra

Let $G$ be a group, $M=L(G)=\lambda(G)''$ its von Neumann algebra on $\ell^2(G)$, and $\tau(x)=\langle x\delta_e,\delta_e\rangle$ for $x\in
M$.

1. Every $x\in M$ commutes with the operators $\rho(g)$ of the right regular representation, and $\|x\delta_g\|=\|x\delta_e\|$ for every
   $g\in G$. If $x_1,x_2,\dots\in M$, $\sup_j\|x_j\|<\infty$, and $x_j\delta_e\to0$, then $x_j\to0$ in the strong operator topology.
1. The functional $\tau$ is continuous for the strong operator topology, $\tau(1)=1$, and

   $$
     \tau(xy)=\tau(yx),\qquad\tau(x^*x)=\|x\delta_e\|^2=\|x^*\delta_e\|^2\qquad(x,y\in M).
   $$

   If $\tau(x^*x)=0$, then $x=0$. Projections of $M$ that are Murray–von Neumann equivalent in $M$ have the same trace.
1. Let $q\in M$ be a projection and $x\in M$. Then $|\tau(q\lambda(g))|\leq\tau(q)$ for every $g\in G$,
   $|\tau(qx)|\leq\tau(q)^{1/2}\|x\delta_e\|$, and

   $$
     \sum_{g\in G}|\tau(x\lambda(g))|^2=\|x\delta_e\|^2 .
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-the-regular-representation`(1) the operators $\rho(g)$ belong to $\lambda(G)'$, so they commute with $M$.
Since $\delta_g=\rho(g^{-1})\delta_e$, we get $x\delta_g=\rho(g^{-1})x\delta_e$ and the equality of the norms. For the sequence,
$x_j\delta_g\to0$ for every $g$, so $x_jf\to0$ for all $f$ in the span of the vectors $\delta_g$, and because of the uniform bound for all
$f\in\ell^2(G)$.

(2) The first claims are clear. The span of $\lambda(G)$ is a self-adjoint algebra with $1$, and it is dense in $M$ for the weak operator
topology ({prf:ref}`thm-double-commutant`, applied to its norm closure). For a fixed $y$ both $\tau(xy)$ and $\tau(yx)$ are continuous in
$x$ for this topology, and the same holds with $x$ and $y$ interchanged. So the trace property follows from the case $x=\lambda(g)$,
$y=\lambda(h)$, in which $\tau(\lambda(gh))$ is $1$ if $gh=e$ and $0$ otherwise, and $gh=e$ if and only if $hg=e$. Now
$\tau(x^*x)=\|x\delta_e\|^2$ and $\tau(xx^*)=\|x^*\delta_e\|^2$, and these numbers are equal by the trace property. If they are $0$, then
$x\delta_g=0$ for every $g$ by (1), and $x=0$. If $u^*u=p$ and $uu^*=q$ with $u\in M$, then $\tau(p)=\tau(q)$.

(3) We have $\tau(qx)=\langle x\delta_e,q\delta_e\rangle$ and $\|q\delta_e\|^2=\tau(q)$. This gives the second inequality. For
$x=\lambda(g)$ we have moreover $\tau(q\lambda(g))=\langle q\delta_g,q\delta_e\rangle$, and both vectors have the norm $\tau(q)^{1/2}$ by
(1). Finally $\tau(x\lambda(g))=\langle x\delta_g,\delta_e\rangle=\langle\delta_g,x^*\delta_e\rangle$, so the sum of the squares is
$\|x^*\delta_e\|^2=\|x\delta_e\|^2$.
:::

:::{prf:proposition} The von Neumann algebra of an infinite group is diffuse
:label: prop-infinite-group-diffuse-von-neumann-algebra

Let $G$ be an infinite group, $M=L(G)$, and $\tau(x)=\langle x\delta_e,\delta_e\rangle$.

1. The algebra $M$ has no minimal projection: for every projection $p\neq0$ in $M$ there is a projection $q\in M$ with $q\leq p$, $q\neq0$,
   and $q\neq p$.
1. For every projection $p\in M$ and every real number $t$ with $0\leq t\leq\tau(p)$ there is a projection $q\in M$ with $q\leq p$ and
   $\tau(q)=t$.
1. For every projection $p\in M$ and every $n\geq1$ there are mutually orthogonal projections $p_1,\dots,p_n\in M$ with $p=p_1+\dots+p_n$
   and $\tau(p_i)=\tau(p)/n$ for every $i$.
:::

:::{prf:proof}
(1) Suppose that $p\neq0$ is a projection in $M$ such that $0$ and $p$ are the only projections $q\leq p$ in $M$. Let $N$ be the set of the
restrictions to $p\ell^2(G)$ of the operators $y\in M$ with $y=pyp$. It is a self-adjoint algebra of operators on this space that contains
the identity. If a net of such restrictions converges in the weak operator topology to an operator $z$ on $p\ell^2(G)$, then the operators
themselves converge in this topology to $zp$, so $zp\in M$ and $z\in N$. So $N$ is a von Neumann algebra. By assumption its only projections
are $0$ and $1$, and it is the closed linear span of its projections ({prf:ref}`thm-projections-von-neumann`). So

$$
pMp=\mathbb{C}p .
$$ (eq-rrd-corner)

Let $p_1,\dots,p_n$ be mutually orthogonal projections in $M$ that are equivalent to $p$ in $M$. Then $n\tau(p)=\tau(p_1+\dots+p_n)\leq1$,
and $\tau(p)>0$, by {prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`(2). So the numbers $n$ that occur are bounded, and we
choose such a family with the largest possible $n$. Then $n\geq1$, since $p$ alone is such a family. Let $f=p_1+\dots+p_n$.

We claim that $(1-f)xp=0$ for every $x\in M$. Let $y=(1-f)xp$, and suppose that $y\neq0$. By {eq}`eq-rrd-corner` $y^*y=cp$ with a number
$c>0$. The operator $u=c^{-1/2}y\in M$ satisfies $u^*u=p$ and $u=up$, so $uu^*$ is a projection, because $(uu^*)^2=u(u^*u)u^*=uu^*$. It is
equivalent to $p$, and $uu^*\leq1-f$ since $(1-f)u=u$. So $p_1,\dots,p_n,uu^*$ is a longer family of the same kind, a contradiction.

Choose $u_i\in M$ with $u_i^*u_i=p$ and $u_iu_i^*=p_i$; then $u_i=u_ip$ and $p_i=u_ipu_i^*$. For $x\in M$ the claim gives
$xp_i=(xu_i)p\,u_i^*=f(xu_i)p\,u_i^*=fxp_i$, and so $xf=fxf$. For $x^*$ in the place of $x$ and after taking adjoints, $fx=fxf$. So $f$
commutes with every $x\in M$, and

$$
Mf=fMf=\sum_{i,j=1}^np_iMp_j,\qquad p_iMp_j=u_i\,(p\,u_i^*Mu_j\,p)\,u_j^*\subseteq\mathbb{C}\,u_iu_j^* .
$$

So $Mf$ has finite dimension. Then $K=\{xf\delta_e:x\in M\}$ is a finite-dimensional subspace of $\ell^2(G)$, and it is invariant under
$\lambda(G)\subseteq M$. It is not $0$, because it contains $f\delta_e$ and $\|f\delta_e\|^2=\tau(f)>0$. But $\lambda$ is mixing
({prf:ref}`prop-rules-for-the-regular-representation`(4)) and $G$ is infinite, so this contradicts
{prf:ref}`prop-mixing-representations`(3).

(2) First, every projection $p\neq0$ in $M$ has nonzero subprojections in $M$ of arbitrarily small trace: with $q$ as in (1), one of the
nonzero projections $q$ and $p-q$ has a trace of at most $\tau(p)/2$, and we can repeat this step.

Let $\mathcal{S}$ be the set of the projections $q\in M$ with $q\leq p$ and $\tau(q)\leq t$. It contains $0$. A nonempty chain in
$\mathcal{S}$ is an increasing net, which converges in the strong operator topology to a projection $q$ that is its least upper bound
({prf:ref}`lem-monotone-convergence`). Then $q\in M$, $q\leq p$, and $\tau(q)\leq t$, since $\tau$ is continuous for this topology. So
$\mathcal{S}$ has a maximal element $q$ by Zorn's lemma ({prf:ref}`thm-zorn-lemma`). Suppose that $\tau(q)<t$. Then $p-q\neq0$, and there is
a nonzero projection $r\leq p-q$ in $M$ with $\tau(r)\leq t-\tau(q)$. The projection $q+r$ belongs to $\mathcal{S}$ and is larger than $q$,
a contradiction. So $\tau(q)=t$.

(3) Choose $p_1\leq p$ with $\tau(p_1)=\tau(p)/n$ by (2), then $p_2\leq p-p_1$ with $\tau(p_2)=\tau(p)/n$, and so on. After $n-1$ steps let
$p_n=p-p_1-\dots-p_{n-1}$.
:::

For a projection $p\neq0$ in $L(G)$ the functional $x\mapsto\tau(px)/\tau(p)=\tau(pxp)/\tau(p)$ is a state of $L(G)$. For $p=1$ it is the
trace itself, whose values at the operators $\lambda(g)$ with $g\neq e$ are $0$. The next lemma allows us to pass to a projection of half
the trace such that the values at the operators $\lambda(g)$ change very little, uniformly in $g$.

:::{prf:lemma} Random halving of a projection
:label: lem-random-halving-of-a-projection

Let $G$ be an infinite group and $\tau(x)=\langle x\delta_e,\delta_e\rangle$ for $x\in L(G)$. For a projection $p\neq0$ in $L(G)$ let
$\varphi_p(x)=\tau(px)/\tau(p)$. For every such $p$ and every $\eta>0$ there is a projection $q\in L(G)$ with $q\leq p$,
$\tau(q)=\tau(p)/2$, and

$$
\sup_{g\in G}|\varphi_q(\lambda(g))-\varphi_p(\lambda(g))|\leq\eta .
$$
:::

:::{prf:proof}
Let $t=\tau(p)$, and choose $N\geq1$ with $3/(Nt)\leq\eta^4$. By {prf:ref}`prop-infinite-group-diffuse-von-neumann-algebra`(3) $p$ is a sum
of mutually orthogonal projections $e_1,\dots,e_{2N}$ in $L(G)$ of trace $t/(2N)$. For a vector of signs $\varepsilon\in\{1,-1\}^N$ let
$q_\varepsilon$ be the sum over $i=1,\dots,N$ of $e_{2i}$ if $\varepsilon_i=1$ and of $e_{2i-1}$ if $\varepsilon_i=-1$. This is a projection
with $q_\varepsilon\leq p$ and $\tau(q_\varepsilon)=t/2$. Since $2q_\varepsilon-p=\sum_i\varepsilon_i(e_{2i}-e_{2i-1})$,

$$
\varphi_{q_\varepsilon}(\lambda(g))-\varphi_p(\lambda(g))=\sum_{i=1}^N\varepsilon_iz_i(g),\qquad z_i(g)=\frac1t\,\tau\bigl((e_{2i}-e_{2i-1})\lambda(g)\bigr).
$$

By {prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`(3)

$$
\begin{gathered}
|z_i(g)|\leq\frac{\tau(e_{2i})+\tau(e_{2i-1})}t=\frac1N,\\
\sum_{g\in G}|z_i(g)|^2=\frac{\|(e_{2i}-e_{2i-1})\delta_e\|^2}{t^2}=\frac{\tau(e_{2i}+e_{2i-1})}{t^2}=\frac1{Nt}.
\end{gathered}
$$

Here $\|(e_{2i}-e_{2i-1})\delta_e\|^2=\tau((e_{2i}-e_{2i-1})^2)$, and $(e_{2i}-e_{2i-1})^2=e_{2i}+e_{2i-1}$ because the two projections are
orthogonal. So the function $v(g)=\sum_{i=1}^N|z_i(g)|^2$ satisfies $v(g)\leq1/N$ for every $g$ and $\sum_gv(g)=1/t$.

For complex numbers $z_1,\dots,z_N$ the average over all $\varepsilon\in\{1,-1\}^N$ satisfies

$$
2^{-N}\sum_\varepsilon\Bigl|\sum_{i=1}^N\varepsilon_iz_i\Bigr|^4\leq3\Bigl(\sum_{i=1}^N|z_i|^2\Bigr)^2 .
$$ (eq-rrd-fourth-moment)

Indeed, the left side is the sum over all $i,j,k,l$ of $z_i\overline{z_j}z_k\overline{z_l}$ times the average of
$\varepsilon_i\varepsilon_j\varepsilon_k\varepsilon_l$. This average is $1$ if every number that occurs among $i,j,k,l$ occurs an even
number of times, and it is $0$ otherwise. In the first case $i=j$ and $k=l$, or $i=k$ and $j=l$, or $i=l$ and $j=k$. The sum of
$|z_iz_jz_kz_l|$ over all quadruples of any one of these three kinds is $(\sum_i|z_i|^2)^2$.

By {eq}`eq-rrd-fourth-moment` the average over $\varepsilon$ of $\sum_{g\in G}|\sum_i\varepsilon_iz_i(g)|^4$ is at most
$3\sum_gv(g)^2\leq\frac3N\sum_gv(g)=\frac3{Nt}\leq\eta^4$. So this sum is at most $\eta^4$ for at least one $\varepsilon$, and then each of
its terms is at most $\eta^4$. The projection $q=q_\varepsilon$ has the required properties.
:::

(sec-rrd-mixing-disjoint)=
## A mixing representation disjoint from the regular representation

:::{prf:theorem} Mixing representations disjoint from the regular representation
:label: thm-mixing-representation-disjoint-from-the-regular

Let $G$ be a countably infinite group. There are a unitary representation $\pi$ of $G$ on a separable Hilbert space and a cyclic unit vector
$\xi$ for $\pi$ with the following properties.

1. $\pi$ is bounded by the regular representation: $\|\pi(p)\|\leq\|\lambda(p)\|$ for every $p\in\mathbb{C}[G]$.
1. $\pi$ is disjoint from the regular representation, and from every representation that embeds in a multiple of it.
1. $\pi$ is mixing.
1. $|\langle\pi(g)\xi,\xi\rangle|\leq\frac14$ for every $g\in G$ with $g\neq e$. In particular $\pi$ is faithful.
:::

:::{prf:proof}
Let $M=L(G)$, let $\tau(x)=\langle x\delta_e,\delta_e\rangle$ for $x\in M$, and let $\varphi_p(x)=\tau(px)/\tau(p)$ for a projection
$p\neq0$ in $M$.

*Approximation of projections.* We claim that for every projection $p\in M$ and every $\varepsilon>0$ there is $b\in\mathbb{C}[G]$ with
$0\leq\lambda(b)\leq1$ and $\|(\lambda(b)-p)\delta_e\|<\varepsilon$. The self-adjoint algebra $\lambda(\mathbb{C}[G])$ contains $1$ and is
dense in $M$ for the strong operator topology ({prf:ref}`thm-double-commutant`, applied to its norm closure). By Kaplansky's density theorem
({prf:ref}`thm-kaplansky-density`) there is $c\in\mathbb{C}[G]$ with $\|\lambda(c)\|\leq1$ and $\|(\lambda(c)-p)\delta_e\|<\varepsilon/2$.
Let $b=c^{*}*c$. Then $\lambda(b)=\lambda(c)^*\lambda(c)$, so $0\leq\lambda(b)\leq1$, and

$$
\lambda(b)-p=\lambda(c)^*\bigl(\lambda(c)-p\bigr)+\bigl(\lambda(c)^*-p\bigr)p .
$$

The first summand maps $\delta_e$ to a vector of norm less than $\varepsilon/2$. The second is the adjoint of $p(\lambda(c)-p)$, so by
{prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`(2) it maps $\delta_e$ to a vector of norm
$\|p(\lambda(c)-p)\delta_e\|<\varepsilon/2$.

*The construction.* Let $p_0=1$. We choose projections $p_0\geq p_1\geq p_2\geq\cdots$ in $M$ with $\tau(p_n)=2^{-n}$ and elements
$b_1,b_2,\dots$ of $\mathbb{C}[G]$ such that, for every $n\geq0$,

$$
\sup_{g\in G}|\varphi_{p_{n+1}}(\lambda(g))-\varphi_{p_n}(\lambda(g))|\leq\eta_n,\qquad\eta_n=\frac{2^{-n-3}}{1+\sum_{i=1}^n\|b_i\|_1},
$$ (eq-rrd-step)

and

$$
0\leq\lambda(b_{n+1})\leq1,\qquad\|(\lambda(b_{n+1})-p_{n+1})\delta_e\|\leq2^{-n-1}\tau(p_{n+1})^{1/2}.
$$ (eq-rrd-approximation)

If $p_0,\dots,p_n$ and $b_1,\dots,b_n$ are chosen, then $\eta_n$ is defined. {prf:ref}`lem-random-halving-of-a-projection` gives $p_{n+1}$,
and the claim above gives $b_{n+1}$. We write $\varphi_n=\varphi_{p_n}$.

*The limit state.* Let $A$ be the norm closure of $\lambda(\mathbb{C}[G])$, a C*-algebra. For $a\in\mathbb{C}[G]$ and $m\geq0$ we have
$|\varphi_{m+1}(\lambda(a))-\varphi_m(\lambda(a))|\leq\eta_m\|a\|_1$ by {eq}`eq-rrd-step`, and $\sum_m\eta_m\leq\sum_m2^{-m-3}=\frac14$. So
the sequence $(\varphi_n(\lambda(a)))_n$ converges. The functionals $\varphi_n$ are states of $M$, so they have norm $1$. As
$\lambda(\mathbb{C}[G])$ is dense in $A$, the sequence $(\varphi_n(x))_n$ converges for every $x\in A$. Its limit $\varphi(x)$ defines a
state $\varphi$ of $A$.

(i) For $g\neq e$ we have $\varphi_0(\lambda(g))=\tau(\lambda(g))=0$, and so $|\varphi(\lambda(g))|\leq\sum_m\eta_m\leq\frac14$.

(ii) The function $g\mapsto\varphi_n(\lambda(g))=2^n\tau(p_n\lambda(g))$ belongs to $\ell^2(G)$ by
{prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`(3), so it vanishes at infinity. It differs from $g\mapsto\varphi(\lambda(g))$
by at most $\sum_{m\geq n}\eta_m$, which tends to $0$ as $n\to\infty$. So $g\mapsto\varphi(\lambda(g))$ vanishes at infinity as a uniform
limit of such functions.

(iii) Let $n\geq1$. For $m\geq n$ we have $\eta_m\|b_n\|_1\leq2^{-m-3}$, so $|\varphi(\lambda(b_n))-\varphi_n(\lambda(b_n))|\leq\sum_{m\geq
n}2^{-m-3}=2^{-n-2}$. By {eq}`eq-rrd-approximation` and {prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`(3)

$$
|\varphi_n(\lambda(b_n))-1|=\frac{|\tau(p_n(\lambda(b_n)-p_n))|}{\tau(p_n)}\leq\frac{\|(\lambda(b_n)-p_n)\delta_e\|}{\tau(p_n)^{1/2}}\leq2^{-n}.
$$

So $\varphi(\lambda(b_n))\to1$ as $n\to\infty$.

(iv) By {eq}`eq-rrd-approximation` $\|\lambda(b_n)\delta_e\|\leq\|p_n\delta_e\|+2^{-n}\tau(p_n)^{1/2}\leq2\cdot2^{-n/2}$. This tends to $0$,
and $\|\lambda(b_n)\|\leq1$. So $\lambda(b_n)\to0$ in the strong operator topology by
{prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`(1).

*The representation.* Let $\theta$ be the representation of $A$ on a Hilbert space $H$ with cyclic vector $\xi$ such that
$\varphi(x)=\langle\theta(x)\xi,\xi\rangle$ for $x\in A$ and $\|\xi\|=\|\varphi\|^{1/2}=1$ ({prf:ref}`thm-gns`). It is unital, since
$\theta(1)$ is a projection that fixes the dense subspace $\theta(A)\xi$. So $\pi(g)=\theta(\lambda(g))$ defines a unitary representation of
$G$, and $\pi(p)=\theta(\lambda(p))$ for $p\in\mathbb{C}[G]$. The vectors $\pi(p)\xi$ are dense in $\theta(A)\xi$, so $\xi$ is cyclic for
$\pi$, and $H$ is separable because $G$ is countable. We have $\langle\pi(g)\xi,\xi\rangle=\varphi(\lambda(g))$.

We prove the four properties. A $*$-homomorphism between C*-algebras does not increase the norm ({prf:ref}`thm-homomorphisms`), so
$\|\pi(p)\|\leq\|\lambda(p)\|$, which is (1). Property (3) follows from (ii) by {prf:ref}`prop-mixing-representations`(1). The inequality in
(4) is (i); and if $\pi(g)=1$, then $\langle\pi(g)\xi,\xi\rangle=1$, so $g=e$.

For (2) let $x_n=\lambda(b_n)$. Since $0\leq x_n\leq1$ and $(1-s)^2\leq1-s$ for $0\leq s\leq1$, we have $(1-x_n)^2\leq1-x_n$
({prf:ref}`prop-functional-calculus-order`). So

$$
\|\pi(b_n)\xi-\xi\|^2=\varphi\bigl((1-x_n)^2\bigr)\leq\varphi(1-x_n)=1-\varphi(\lambda(b_n))\to0
$$

by (iii). Let $T$ be an intertwiner from $\pi$ to $\lambda$. Then $T\pi(b_n)\xi\to T\xi$ and $T\pi(b_n)\xi=\lambda(b_n)T\xi\to0$ by (iv). So
$T\xi=0$, and $T\pi(g)\xi=\lambda(g)T\xi=0$ for every $g$. As $\xi$ is cyclic, $T=0$. So $\pi$ and $\lambda$ are disjoint, and
{prf:ref}`prop-disjoint-representations` gives the rest of (2).
:::

By {prf:ref}`rem-finite-groups-and-disjointness` there is no such representation for a finite group. The matrix coefficients of $\pi$ vanish
at infinity, but by {prf:ref}`prop-square-summable-coefficients`(1) there is no total set of vectors whose mutual matrix coefficients are
all square-summable.

:::{prf:corollary} Singular measures with vanishing Fourier coefficients
:label: cor-singular-measures-with-vanishing-fourier-coefficients

There is a Borel probability measure $\mu$ on $\mathbb{T}=\{z\in\mathbb{C}:|z|=1\}$ that is singular with respect to the rotation invariant
probability measure and satisfies $\int z^n\,d\mu(z)\to0$ as $|n|\to\infty$.
:::

:::{prf:proof}
Let $\pi$ and $\xi$ be as in {prf:ref}`thm-mixing-representation-disjoint-from-the-regular` for $G=\mathbb{Z}$. By
{prf:ref}`prop-representations-of-the-integers`(1) the map $\lambda(p)\mapsto\widehat p$ is an isometric $*$-homomorphism, and it extends to
an isomorphism of the norm closure $A$ of $\lambda(\mathbb{C}[\mathbb{Z}])$ with the algebra $C(\mathbb{T})$, in which the functions
$\widehat p$ are dense by {prf:ref}`thm-stone-weierstrass-complex`. So by {prf:ref}`prop-bounded-by-the-regular-representation`(2) there is
a unital $*$-homomorphism $\theta\colon C(\mathbb{T})\to B(H_\pi)$ with $\theta(\widehat p)=\pi(p)$. The functional
$f\mapsto\langle\theta(f)\xi,\xi\rangle$ is positive and has the value $1$ at the constant function $1$. By
{prf:ref}`thm-riesz-markov-kakutani` it is the integral for a Borel probability measure $\mu$. In particular $\int
z^n\,d\mu=\langle\pi(n)\xi,\xi\rangle$, and these numbers tend to $0$ because $\pi$ is mixing.

We have $\langle z^k,z^l\rangle_{L^2(\mu)}=\int z^{k-l}\,d\mu=\langle\pi(k)\xi,\pi(l)\xi\rangle$. The functions $z^k$ form a total set in
$L^2(\mu)$ ({prf:ref}`thm-stone-weierstrass-complex` and {prf:ref}`thm-density-continuous-functions`), and the vectors $\pi(k)\xi$ form a
total set in $H_\pi$. So there is a unitary operator $L^2(\mu)\to H_\pi$ that maps $z^k$ to $\pi(k)\xi$ for every $k$, and it is an
equivalence of the representation $\pi_\mu$ of {prf:ref}`prop-representations-of-the-integers` with $\pi$. Since $\pi$ is disjoint from the
regular representation, $\mu$ is singular with respect to the rotation invariant probability measure by
{prf:ref}`prop-representations-of-the-integers`(1) and (2).
:::

The measure constructed in the proof also satisfies $|\int z^n\,d\mu(z)|\leq\frac14$ for every $n\neq0$, by
{prf:ref}`thm-mixing-representation-disjoint-from-the-regular`(4). Conversely, by {prf:ref}`prop-representations-of-the-integers` every
nonzero finite measure on $\mathbb{T}$ that is singular with respect to the rotation invariant one and whose Fourier coefficients tend to
$0$ defines a mixing representation of $\mathbb{Z}$ that is disjoint from the regular one and bounded by it.

:::{prf:corollary} Orthogonal representations
:label: cor-real-mixing-representation-disjoint-from-the-regular

Let $G$ be a countably infinite group. There are a separable real Hilbert space $K$ and a homomorphism $o$ from $G$ to the group of the
orthogonal operators of $K$ such that the unitary representation

$$
o_{\mathbb{C}}(g)(x+iy)=o(g)x+i\,o(g)y
$$

of $G$ on the complexification $K_{\mathbb{C}}=K\oplus iK$, with the inner product that extends the one of $K$, is faithful, mixing, bounded
by the regular representation, and disjoint from it and from every representation that embeds in a multiple of it. If $\pi$ is a
representation as in {prf:ref}`thm-mixing-representation-disjoint-from-the-regular`, then one can take for $K$ the real Hilbert space
$H_\pi$ with the inner product $\operatorname{Re}\langle\cdot,\cdot\rangle$ and $o(g)=\pi(g)$, and then $o_{\mathbb{C}}$ is equivalent to
$\pi\oplus\overline\pi$.
:::

:::{prf:proof}
Let $\pi$, $K$, and $o$ be as in the last assertion, and let $J\colon K\to K$ be the multiplication by $i$ in $H_\pi$, which is an
orthogonal operator with $J^2=-1$ that commutes with every $\pi(g)$. Define $\Phi\colon K_{\mathbb{C}}\to H_\pi\oplus\overline{H_\pi}$ by

$$
\Phi(x+iy)=\tfrac1{\sqrt2}\,(x+Jy,\ x-Jy)\qquad(x,y\in K).
$$

This map is linear over $\mathbb{C}$: we have $i(x+iy)=-y+ix$, and $-y+Jx=J(x+Jy)$ is $i$ times $x+Jy$ in $H_\pi$, while $-y-Jx=-J(x-Jy)$ is
$i$ times $x-Jy$ in $\overline{H_\pi}$. It is isometric because $\frac12(\|x+Jy\|^2+\|x-Jy\|^2)=\|x\|^2+\|y\|^2$. It is surjective, since
the equations $x+Jy=\sqrt2\,u$ and $x-Jy=\sqrt2\,v$ can be solved for $x$ and $y$. And $\Phi
o_{\mathbb{C}}(g)=(\pi(g)\oplus\overline\pi(g))\Phi$. So $o_{\mathbb{C}}$ is equivalent to $\pi\oplus\overline\pi$.

The representation $\pi\oplus\overline\pi$ is faithful because $\pi$ is, it is mixing by {prf:ref}`prop-mixing-representations`(2), and it
is bounded by the regular representation by {prf:ref}`prop-bounded-by-the-regular-representation`(1). An intertwiner from $\overline\pi$ to
$\lambda$ is, as a map, an intertwiner from $\pi$ to $\overline\lambda$, which is equivalent to $\lambda$
({prf:ref}`prop-rules-for-the-regular-representation`(1)). So it is $0$, and $\overline\pi$ is disjoint from $\lambda$. By
{prf:ref}`prop-disjoint-representations`(3) the sum $\pi\oplus\overline\pi$ is disjoint from $\lambda$, and hence from every representation
that embeds in a multiple of $\lambda$.
:::

(sec-rrd-separation)=
## Elements of the group ring that separate disjoint representations

:::{prf:proposition} Separation by elements of the group ring
:label: prop-separating-group-ring-elements

Let $G$ be a countable group, and let $\sigma$ be a unitary representation of $G$ on a separable Hilbert space that is disjoint from the
regular representation $\lambda$. There are elements $a_1,a_2,\dots$ of $\mathbb{C}[G]$ with the following properties, where
$p_j=a_j^{*}*a_j$.

1. $\|a_j\|_{\max}\leq1$, that is, $\|\eta(a_j)\|\leq1$ for every unitary representation $\eta$ of $G$. So $0\leq\eta(p_j)\leq1$ for every
   $\eta$.
1. $\sigma(a_j)\to1$ and $\sigma(p_j)\to1$ in the strong operator topology as $j\to\infty$.
1. $V(a_j)\to0$ and $V(p_j)\to0$ in the strong operator topology for every unitary representation $V$ of $G$ that embeds in a multiple of
   $\lambda$.
1. $\|a_j\|_2\to0$ and $\|p_j\|_2\to0$. In particular $\sup_{g\in G}|p_j(g)|\to0$.
:::

:::{prf:proof}
Let $\kappa=\sigma\oplus\lambda$, a representation on the separable space $H=H_\sigma\oplus\ell^2(G)$. We write $\kappa$ also for its
extension to a unital $*$-homomorphism from $C^*(G)$ to $B(H)$ ({prf:ref}`thm-unitary-dual`). Its range $B$ is a C*-algebra that contains
$1$ ({prf:ref}`thm-homomorphisms`), and $B''=\{\kappa(g):g\in G\}''$, since $\kappa(\mathbb{C}[G])$ is dense in $B$ for the norm. By
{prf:ref}`prop-disjoint-representations`(2) the orthogonal projection $E$ onto $H_\sigma\oplus0$ belongs to $B''$. By Kaplansky's density
theorem ({prf:ref}`thm-kaplansky-density`), and because $H$ is separable, there are $x_1,x_2,\dots\in B$ with $\|x_j\|\leq1$ and $x_j\to E$
in the strong operator topology.

By {prf:ref}`thm-homomorphisms` $\kappa$ induces an isometry of $C^*(G)/\ker\kappa$ onto $B$. So $x_j=\kappa(y_j)$ for some $y_j\in C^*(G)$
with $\|y_j\|\leq1+\frac1j$. Choose $c_j\in\mathbb{C}[G]$ with $\|c_j-y_j\|_{\max}\leq\frac1j$, and let $a_j=(1+\frac2j)^{-1}c_j$. Then
$\|c_j\|_{\max}\leq1+\frac2j$, so $\|a_j\|_{\max}\leq1$, and

$$
\|\kappa(a_j)-x_j\|\leq\|a_j-c_j\|_{\max}+\|c_j-y_j\|_{\max}\leq\frac2j+\frac1j=\frac3j .
$$

So $\kappa(a_j)=\sigma(a_j)\oplus\lambda(a_j)\to E$ in the strong operator topology, that is, $\sigma(a_j)\to1$ and $\lambda(a_j)\to0$.

This proves the first half of (1), and $\eta(p_j)=\eta(a_j)^*\eta(a_j)$ gives the second one. For $\zeta\in H_\sigma$

$$
\|\sigma(a_j)^*\zeta-\zeta\|^2\leq2\|\zeta\|^2-2\operatorname{Re}\langle\zeta,\sigma(a_j)\zeta\rangle\to0 ,
$$

so $\sigma(a_j)^*\to1$, and $\sigma(p_j)\zeta-\zeta=\sigma(a_j)^*(\sigma(a_j)\zeta-\zeta)+(\sigma(a_j)^*\zeta-\zeta)\to0$. This is (2).

For a set $I$ and a vector $u\in\ell^2(I,\ell^2(G))$ with finitely many nonzero coordinates $\lambda^{(I)}(a_j)u\to0$, and since
$\|\lambda^{(I)}(a_j)\|\leq1$ this holds for every $u$. If $W$ is an embedding of $V$ in $\lambda^{(I)}$, then
$\|V(a_j)\zeta\|=\|\lambda^{(I)}(a_j)W\zeta\|\to0$ for every $\zeta\in H_V$, and $\|V(p_j)\zeta\|\leq\|V(a_j)\zeta\|$. This is (3). Finally
$a_j=\lambda(a_j)\delta_e$ and $p_j=\lambda(p_j)\delta_e$ by {prf:ref}`prop-rules-for-the-regular-representation`(2), so (4) follows from
(3) for $V=\lambda$.
:::

(sec-rrd-induced)=
## Subgroups and induced representations

:::{prf:definition} Induced representations
:label: def-induced-representation

Let $H$ be a subgroup of a group $G$, and let $\eta$ be a unitary representation of $H$ on a Hilbert space $K$. Let $\mathcal{H}$ be the
space of the functions $f\colon G\to K$ with

$$
f(gh)=\eta(h)^{-1}f(g)\quad(g\in G,\ h\in H),\qquad\sum_{gH\in G/H}\|f(g)\|^2<\infty .
$$

By the first condition $\|f(g)\|$, and $\langle f(g),k(g)\rangle$ for two such functions, depend only on the coset $gH$. The space
$\mathcal{H}$ is a Hilbert space with the inner product $\langle f,k\rangle=\sum_{gH\in G/H}\langle f(g),k(g)\rangle$, because the
restriction to a set $R$ of representatives of the cosets in $G/H$ is an isometric bijection of $\mathcal{H}$ onto $\ell^2(R,K)$. The
representation $\operatorname{Ind}_H^G\eta$ of $G$ on $\mathcal{H}$ with

$$
\bigl((\operatorname{Ind}_H^G\eta)(g)f\bigr)(x)=f(g^{-1}x)\qquad(g,x\in G)
$$

is the representation *induced* by $\eta$. For the trivial representation of $H$ on $\mathbb{C}$ it is the *quasi-regular representation*
$\lambda_{G/H}$ on $\ell^2(G/H)$, with $(\lambda_{G/H}(g)f)(x)=f(g^{-1}x)$ for $x\in G/H$.
:::

The operator $(\operatorname{Ind}_H^G\eta)(g)$ is unitary, because left multiplication by $g^{-1}$ permutes the cosets. For $H=\{e\}$ and
the trivial representation on $\mathbb{C}$ we get the regular representation of $G$. Right cosets can be used as well: the condition is then
$f(hx)=\eta(h)f(x)$, and $G$ acts by right translations. The map $f\mapsto(x\mapsto f(x^{-1}))$ is an equivalence of the two versions.
Compare also the induced modules of {prf:ref}`def-induced-module`.

:::{prf:proposition} Restriction, induction, and the regular representation
:label: prop-restriction-and-induction-of-the-regular-representation

Let $H$ be a subgroup of a group $G$.

1. The restriction of $\lambda_G$ to $H$ is equivalent to the multiple $\lambda_H^{(H\backslash G)}$, where $H\backslash G$ is the set of
   the right cosets $Hr$. More generally, let $\theta\colon H\to K$ be an injective homomorphism of groups and $V$ a unitary representation
   of $K$ that embeds in a multiple of $\lambda_K$. Then the representation $V\circ\theta$ of $H$ embeds in a multiple of $\lambda_H$.
1. The representation $\operatorname{Ind}_H^G\lambda_H$ is equivalent to $\lambda_G$. If a unitary representation $\eta$ of $H$ embeds in a
   multiple of $\lambda_H$, then $\operatorname{Ind}_H^G\eta$ embeds in a multiple of $\lambda_G$.
:::

:::{prf:proof}
(1) The space $\ell^2(G)$ is the Hilbert sum of the subspaces $\ell^2(Hr)$ of the functions that vanish outside a right coset $Hr$. They are
invariant under $\lambda_G(H)$, and for a fixed representative $r$ the map $f\mapsto(h\mapsto f(hr))$ is an equivalence of the restriction
of $\lambda_G|_H$ to $\ell^2(Hr)$ with $\lambda_H$, because $(\lambda_G(k)f)(hr)=f((k^{-1}h)r)$ for $k\in H$. For the second claim let $V$
embed in $\lambda_K^{(I)}$. Then $V\circ\theta$ embeds in $(\lambda_K\circ\theta)^{(I)}$. The homomorphism $\theta$ is an isomorphism of $H$
with the subgroup $\theta(H)$ of $K$, under which $\lambda_{\theta(H)}$ corresponds to $\lambda_H$. So $\lambda_K\circ\theta$ is equivalent
to a multiple of $\lambda_H$ by the first claim, and so is $(\lambda_K\circ\theta)^{(I)}$.

(2) For $f\in\ell^2(G)$ and $g\in G$ let $(Uf)(g)\in\ell^2(H)$ be the function $h\mapsto f(gh)$. For $k\in H$

$$
\bigl((Uf)(gk)\bigr)(h)=f(gkh)=\bigl((Uf)(g)\bigr)(kh)=\bigl(\lambda_H(k)^{-1}(Uf)(g)\bigr)(h),
$$

and $\sum_{gH\in G/H}\|(Uf)(g)\|^2=\sum_{gH\in G/H}\sum_{h\in H}|f(gh)|^2=\|f\|^2$. So $U$ is an isometry from $\ell^2(G)$ to the space of
$\operatorname{Ind}_H^G\lambda_H$. It is surjective: for $F$ in this space let $f(g)=F(g)(e)$. Then
$F(g)(h)=(\lambda_H(h)^{-1}F(g))(e)=F(gh)(e)=f(gh)$, so that $f\in\ell^2(G)$ by the same computation, and $Uf=F$. Both representations of
$G$ act by left translation of the argument in $G$, so $U$ is an equivalence.

Let $W$ be an embedding of $\eta$ in a unitary representation $\eta'$ of $H$. Then $f\mapsto W\circ f$ is an embedding of
$\operatorname{Ind}_H^G\eta$ in $\operatorname{Ind}_H^G\eta'$. For $\eta'=\lambda_H^{(I)}$ the map that sends $f$ to the family of its
coordinate functions is an equivalence of $\operatorname{Ind}_H^G\eta'$ with $(\operatorname{Ind}_H^G\lambda_H)^{(I)}$, and hence with
$\lambda_G^{(I)}$.
:::

:::{prf:proposition} Disjointness after restriction to a subgroup of finite index
:label: prop-disjointness-after-restriction-to-finite-index

Let $H$ be a subgroup of finite index in a group $G$, let $\sigma$ be a unitary representation of $G$, and let $\eta$ be a unitary
representation of $H$. If $\sigma$ is disjoint from $\operatorname{Ind}_H^G\eta$, then the restriction $\sigma|_H$ of $\sigma$ to $H$ is
disjoint from $\eta$. In particular, if $\sigma$ is disjoint from $\lambda_G$, then $\sigma|_H$ is disjoint from $\lambda_H$ and from every
representation of $H$ that embeds in a multiple of $\lambda_H$.
:::

:::{prf:proof}
Let $T$ be an intertwiner from $\sigma|_H$ to $\eta$. For $\zeta\in H_\sigma$ let $(\widehat T\zeta)(g)=T\sigma(g)^{-1}\zeta$. For $h\in H$

$$
(\widehat T\zeta)(gh)=T\sigma(h)^{-1}\sigma(g)^{-1}\zeta=\eta(h)^{-1}(\widehat T\zeta)(g),
$$

and $\sum_{gH\in G/H}\|(\widehat T\zeta)(g)\|^2\leq[G:H]\,\|T\|^2\|\zeta\|^2$. So $\widehat T$ is a bounded operator from $H_\sigma$ to the
space of $\operatorname{Ind}_H^G\eta$. It is an intertwiner, since $(\widehat T\sigma(k)\zeta)(g)=T\sigma(k^{-1}g)^{-1}\zeta=(\widehat
T\zeta)(k^{-1}g)$ for $k\in G$. If $\sigma$ is disjoint from $\operatorname{Ind}_H^G\eta$, then $\widehat T=0$ by
{prf:ref}`prop-disjoint-representations`(2), and $T\zeta=(\widehat T\zeta)(e)=0$ for every $\zeta$. So $T=0$, and $\sigma|_H$ is disjoint
from $\eta$. If $\sigma$ is disjoint from $\lambda_G$, then it is disjoint from $\operatorname{Ind}_H^G\lambda_H$ by
{prf:ref}`prop-restriction-and-induction-of-the-regular-representation`(2), so $\sigma|_H$ is disjoint from $\lambda_H$. The rest follows
from {prf:ref}`prop-disjoint-representations`(3).
:::

The index has to be finite here. If $G$ is infinite and $H=\{e\}$, then the restriction of a representation $\sigma$ on a nonzero space to
$H$ is a multiple of the trivial representation of $H$, which is $\lambda_H$, even if $\sigma$ is disjoint from $\lambda_G$.

:::{prf:corollary} Disjointness after restriction and change of the group
:label: cor-disjointness-after-restriction-and-reindexing

Let $\sigma$ be a unitary representation of a group $G$ that is disjoint from the regular representation of $G$, let $H$ be a subgroup of
finite index in $G$, let $\theta\colon H\to K$ be an injective homomorphism of groups, and let $V$ be a unitary representation of $K$ that
embeds in a multiple of the regular representation of $K$. Then $\sigma|_H$ and $V\circ\theta$ are disjoint representations of $H$. So $0$
is the only bounded operator $T\colon H_\sigma\to H_V$ with $T\sigma(h)=V(\theta(h))T$ for every $h\in H$.
:::

:::{prf:proof}
By {prf:ref}`prop-restriction-and-induction-of-the-regular-representation`(1) $V\circ\theta$ embeds in a multiple of $\lambda_H$, and by
{prf:ref}`prop-disjointness-after-restriction-to-finite-index` $\sigma|_H$ is disjoint from it. The last statement is
{prf:ref}`prop-disjoint-representations`(2).
:::

The same conclusion can be reached with the elements $p_j$ of {prf:ref}`prop-separating-group-ring-elements`, if their coefficients outside
$H$ are deleted. This gives estimates that do not refer to an intertwiner, and the next two propositions contain what is needed.

:::{prf:proposition} Deleting the coefficients outside a subgroup
:label: prop-truncation-to-a-finite-index-subgroup

Let $H$ be a subgroup of a group $G$, let $p\in\mathbb{C}[G]$, and let $p|_H=\sum_{h\in H}p(h)\delta_h\in\mathbb{C}[H]$.

1. Let $\eta$ be a unitary representation of $H$ on $K$. For $v\in K$ let $\iota v\colon G\to K$ be the function with $(\iota
   v)(h)=\eta(h)^{-1}v$ for $h\in H$ and $(\iota v)(g)=0$ for $g\in G\setminus H$. Then $\iota$ is an isometry from $K$ to the space of
   $\operatorname{Ind}_H^G\eta$, and

   $$
     \iota^*\,(\operatorname{Ind}_H^G\eta)(p)\,\iota=\eta(p|_H).
   $$
1. For every unitary representation $\eta$ of $H$ we have $\|\eta(p|_H)\|\leq\|p\|_{\max}$. If $0\leq\pi(p)\leq1$ for every unitary
   representation $\pi$ of $G$, then $0\leq\eta(p|_H)\leq1$ for every unitary representation $\eta$ of $H$.
1. Let $H$ have finite index $n=[G:H]$ in $G$, and suppose that $\pi(p)\geq0$ for every unitary representation $\pi$ of $G$. Then for every
   unitary representation $\pi$ of $G$

   $$
     \pi(p|_H)=\sum_{h\in H}p(h)\pi(h)\ \geq\ \frac1n\,\pi(p).
   $$
:::

:::{prf:proof}
(1) The function $\iota v$ satisfies the condition $f(gh)=\eta(h)^{-1}f(g)$, and it is $0$ outside the coset $H$, at whose element $e$ it
has the value $v$. So $\|\iota v\|=\|v\|$. For $g\in G$ and $v,w\in K$ only the coset $H$ contributes to the inner product, and

$$
\langle(\operatorname{Ind}_H^G\eta)(g)\iota v,\iota w\rangle=\langle(\iota v)(g^{-1}),w\rangle=
\begin{cases}\langle\eta(g)v,w\rangle&\text{if }g\in H,\\0&\text{if }g\notin H.\end{cases}
$$

Multiply by $p(g)$ and take the sum over $g$.

(2) By (1) $\eta(p|_H)=\iota^*\pi(p)\iota$ for $\pi=\operatorname{Ind}_H^G\eta$, and $\iota$ is an isometry.

(3) Let $\pi$ be a unitary representation of $G$, $\pi'=\pi\otimes\lambda_{G/H}$, and $\varepsilon=\delta_H\in\ell^2(G/H)$. For $v,w\in
H_\pi$

$$
\langle\pi'(p)(v\otimes\varepsilon),w\otimes\varepsilon\rangle=\sum_{g\in G}p(g)\langle\pi(g)v,w\rangle\langle\delta_{gH},\delta_H\rangle
=\langle\pi(p|_H)v,w\rangle .
$$ (eq-rrd-coset-vector)

Let $c\in\ell^2(G/H)$ be the constant function $1$. Then $\|c\|^2=n$, and $\varepsilon=\frac1nc+r$ with $r$ orthogonal to $c$. We have
$\lambda_{G/H}(g)c=c$ for every $g$, so the subspaces $H_\pi\otimes\mathbb{C}c$ and $H_\pi\otimes c^\perp$ are invariant under $\pi'$, and
they are orthogonal to each other. So by {eq}`eq-rrd-coset-vector` and because $\pi'(p)\geq0$

$$
\begin{aligned}
\langle\pi(p|_H)v,v\rangle&=\frac1{n^2}\langle\pi'(p)(v\otimes c),v\otimes c\rangle+\langle\pi'(p)(v\otimes r),v\otimes r\rangle\\
&\geq\frac1{n^2}\langle\pi(p)v,v\rangle\,\|c\|^2=\frac1n\langle\pi(p)v,v\rangle .
\end{aligned}
$$
:::

:::{prf:proposition} Weak limits in multiples of the regular representation
:label: prop-weak-limits-of-truncated-elements

Let $H$ be a subgroup of a group $G$, let $\theta\colon H\to K$ be an injective homomorphism of groups, and let
$p_1,p_2,\dots\in\mathbb{C}[G]$ be such that $0\leq\pi(p_j)\leq1$ for every unitary representation $\pi$ of $G$ and every $j$, and
$p_j(h)\to0$ as $j\to\infty$ for every $h\in H$. Let

$$
q_j=\sum_{h\in H}p_j(h)\,\delta_{\theta(h)}\in\mathbb{C}[K].
$$

Then $0\leq V(q_j)\leq1$ for every unitary representation $V$ of $K$, and $V(q_j)\to0$ in the strong operator topology if $V$ embeds in a
multiple of the regular representation of $K$.
:::

:::{prf:proof}
We have $V(q_j)=(V\circ\theta)(p_j|_H)$, and $V\circ\theta$ is a unitary representation of $H$. So $0\leq V(q_j)\leq1$ by
{prf:ref}`prop-truncation-to-a-finite-index-subgroup`(2). Since $\theta$ is injective, $q_j(\theta(h))=p_j(h)$ for $h\in H$, and $q_j(k)=0$
for $k\notin\theta(H)$. So $q_j(k)\to0$ for every $k\in K$.

First let $V=\lambda_K^{(I)}$. For $a,b\in K$ and $i,i'\in I$ let $\delta_{(a,i)}$ be the vector whose $i$th coordinate is $\delta_a$ and
whose other coordinates are $0$. Then $\langle V(q_j)\delta_{(a,i)},\delta_{(b,i')}\rangle$ is $q_j(ba^{-1})$ if $i=i'$ and $0$ otherwise,
so it tends to $0$. These vectors are total and $\|V(q_j)\|\leq1$, so $\langle V(q_j)u,w\rangle\to0$ for all vectors $u$ and $w$. Let
$x_j=V(q_j)$. Since $0\leq x_j\leq1$, we have $\|x_ju\|^2\leq\|x_j^{1/2}u\|^2=\langle x_ju,u\rangle\to0$. If $W$ is an embedding of $V$ in
$\lambda_K^{(I)}$, then $\|V(q_j)\zeta\|=\|\lambda_K^{(I)}(q_j)W\zeta\|$, and the general case follows.
:::

The elements $p_j$ of {prf:ref}`prop-separating-group-ring-elements` satisfy the assumptions for every subgroup $H$ of $G$. Let $\sigma$,
$\theta$, and $V$ be as in {prf:ref}`cor-disjointness-after-restriction-and-reindexing`, let $n$ be the index of $H$ in $G$, and let
$T\colon H_\sigma\to H_V$ be a bounded operator with $T\sigma(h)=V(\theta(h))T$ for $h\in H$. Then $\sigma(h)T^*=T^*V(\theta(h))$, and for
$\zeta\in H_V$

$$
\begin{aligned}
\frac1n\|\sigma(a_j)T^*\zeta\|^2=\frac1n\langle\sigma(p_j)T^*\zeta,T^*\zeta\rangle&\leq\langle\sigma(p_j|_H)T^*\zeta,T^*\zeta\rangle\\
&=\langle V(q_j)\zeta,TT^*\zeta\rangle\to0 .
\end{aligned}
$$

As $\sigma(a_j)\to1$, we get $T^*\zeta=0$. This is a second proof of the corollary for countable $G$ and separable $H_\sigma$.

% history

The von Neumann algebra that the translations of a discrete group generate was studied by Murray and von Neumann. Bekka and de la Harpe say
that these two authors observed the properties of the trace in {prf:ref}`prop-canonical-trace-of-a-group-von-neumann-algebra`, and they
prove them (p. 213 of {cite}`BekkaHarpe2020`). The fact that a representation with a cyclic vector whose coefficient is square-integrable is
contained in the regular representation is stated by Dixmier for unimodular locally compact groups (14.1.1, p. 309 of {cite}`Dixmier1977`).
It rests on a theorem on square-integrable functions of positive type, for which he refers to a paper of Godement of 1948 (13.8.6 and p. 303
of {cite}`Dixmier1977`), {cite:p}`Godement1948`. We have not seen that paper.

Mackey studied in 1952 the representations of a separable locally compact group that are induced by those of a closed subgroup (Section 2,
pp. 106–107 of {cite}`Mackey1952`). He proved that the regular representation of the subgroup induces the regular representation of the
group (Theorem 4.2, p. 113 of {cite}`Mackey1952`), and that the regular representation of a group that is not compact has no
finite-dimensional direct summand (Corollary to Theorem 8.2, p. 120 of {cite}`Mackey1952`). For disjoint representations Dixmier refers to
the second part of this work, of 1953, and to notes of lectures of Mackey (p. 118 of {cite}`Dixmier1977`), {cite:p}`Mackey1953`. Dixmier
also describes the decomposition of one representation with respect to another, of which
{prf:ref}`prop-decomposition-with-respect-to-the-regular-representation` is a case (5.7.2, p. 129 of {cite}`Dixmier1977`). For the theorem
that the tensor product of the regular representation with any representation is a multiple of the regular representation he refers to a
paper of Fell of 1962 (13.11.3, p. 306 of {cite}`Dixmier1977`), {cite:p}`Fell1962Induced`. We have not seen the papers of Mackey of 1953 and
of Fell.

Singular measures on the circle whose Fourier coefficients tend to $0$ were first constructed by Menchoff in 1916, according to
Figà-Talamanca (p. 355 of {cite}`FigaTalamanca1977`), {cite:p}`Menchoff1916`; we have not seen Menchoff's note. Figà-Talamanca extended this
theorem in 1977 to the separable unimodular locally compact groups whose von Neumann algebra is not purely atomic. He showed that such a
group has a function of positive type that vanishes at infinity, belongs to a representation weakly contained in the regular representation,
and is not a coefficient of the regular representation (pp. 355–356, and Theorem, p. 358 of {cite}`FigaTalamanca1977`). His proof divides a
projection repeatedly into halves of the same trace, and forms from the differences of the halves products like those of Riesz. In 1978 he
improved the construction and removed the assumption of separability (Theorem 1, p. 49, and Theorem 2, p. 51 of {cite}`FigaTalamanca1978`).

The representations whose coefficients vanish at infinity are called mixing representations or $c_0$-representations in the book of Kechris
of 2010 (p. 79 and p. 217 of {cite}`Kechris2010`), which refers for them, among others, to the paper of Bergelson and Rosenblatt on mixing
actions of groups {cite:p}`BergelsonRosenblatt1988`. The name of Rajchman for the measures on the circle with this property is also found
there (p. 36 of {cite}`Kechris2010`). The book of Bekka and de la Harpe of 2020 contains the characterisations of disjoint representations
(pp. 15–16 of {cite}`BekkaHarpe2020`), the comparison of the representations by multiplication on $L^2$ spaces (Proposition 2.A.9, p. 71 of
{cite}`BekkaHarpe2020`), several models of induced representations (pp. 42–43 of {cite}`BekkaHarpe2020`), and the theorem that the regular
representation of an infinite discrete group has no irreducible subrepresentation (Proposition 7.A.4, p. 213 of {cite}`BekkaHarpe2020`).

{prf:ref}`thm-mixing-representation-disjoint-from-the-regular` in the form given here, with a faithful representation, is a lemma in a
preprint of Lupini, which has not been refereed (Section 2, Lemma 2 of {cite}`LupiniMixingActions2026`). The preprint remarks that the
existence of a representation with the properties (1), (2), and (3) follows from the theorem of Figà-Talamanca, and that faithfulness does
not. The proof by the random halving of projections in {prf:ref}`lem-random-halving-of-a-projection` comes from it, and so does the idea of
the proof of {prf:ref}`prop-infinite-group-diffuse-von-neumann-algebra`, that a minimal projection would give a finite-dimensional part of
the regular representation. So do the separating elements of {prf:ref}`prop-separating-group-ring-elements` (Section 2, equation (1) of
{cite}`LupiniMixingActions2026`), the inequality in {prf:ref}`prop-truncation-to-a-finite-index-subgroup`(3) (Section 9 of
{cite}`LupiniMixingActions2026`), and the proof of {prf:ref}`prop-square-summable-coefficients` by the graph of an unbounded operator
(Section 10 of {cite}`LupiniMixingActions2026`). We have not found {prf:ref}`prop-disjointness-after-restriction-to-finite-index` and
{prf:ref}`cor-disjointness-after-restriction-and-reindexing` in the works that we have read; their proofs here are elementary.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Mathlib defines continuous representations and their intertwiners in
`Mathlib/RepresentationTheory/Continuous/Basic.lean`. In Tau Ceti the folder `TauCeti/RepresentationTheory/Continuous` contains the unitary
representations (`Unitary/Basic.lean`) and their sums (`Unitary/HilbertSum.lean`), the regular representations on the $L^p$ spaces of an
invariant measure (`LeftRegular/Basic.lean` and `RightRegular.lean`), and the representations induced from a subgroup of finite index
(`Unitary/Induced.lean`). The von Neumann algebra of a group and its trace are found in
`TauCeti/Analysis/VonNeumannAlgebra/Group/Basic.lean`. Disjoint representations, tensor products with the regular representation, the
division of projections in the von Neumann algebra of an infinite group, {prf:ref}`thm-mixing-representation-disjoint-from-the-regular`, and
the results on separating elements have no links.
