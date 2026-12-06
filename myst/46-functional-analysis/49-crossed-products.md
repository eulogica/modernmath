(sec-crossed-products)=
# C*-dynamical systems and crossed products

An action of a locally compact group on a C*-algebra gives a C*-algebra, the
crossed product, whose representations are the covariant representations of
the action: pairs of a representation of the algebra and a unitary
representation of the group that implement the action. For commutative
algebras $C_0(X)$ these are the transformation group C*-algebras of
topological dynamical systems; for the trivial algebra they are the group
C*-algebras. There are a full and a reduced crossed product, which coincide
for amenable groups, and for abelian groups Takai's duality theorem recovers
the original algebra, up to stabilisation, from the crossed product with its
dual action. This section follows Blackadar's book {cite}`Blackadar2006` and
Pedersen's book {cite}`Pedersen2018`.

:::{prf:definition} C*-dynamical systems and covariant representations
:label: def-cstar-dynamical-system

A *C\*-dynamical system*, or *covariant system*, $(A,G,\alpha)$
consists of a C*-algebra $A$, a locally compact group $G$ and a homomorphism
$\alpha\colon G\to\operatorname{Aut}(A)$, $t\mapsto\alpha_t$, continuous for
the point-norm topology; it is *separable* if $A$ is separable and $G$ is
second countable (II.10.3.1 of {cite}`Blackadar2006`). A *covariant
representation* of $(A,G,\alpha)$ is a pair $(\pi,u)$ of a nondegenerate
representation $\pi$ of $A$ and a strongly continuous unitary representation
$u$ of $G$ on the same Hilbert space such that
$u_t\pi(a)u_t^*=\pi(\alpha_t(a))$ for all $a\in A$ and $t\in G$
(II.10.3.4 of {cite}`Blackadar2006`).
:::

:::{prf:definition} Crossed products
:label: def-crossed-product

Let $(A,G,\alpha)$ be a C*-dynamical system and $\Delta$ the modular function of
a left Haar measure on $G$. The space $C_c(G,A)$ of continuous functions with
compact support is a $*$-algebra under
$$
(y\times z)(t)=\int_Gy(s)\,\alpha_s\bigl(z(s^{-1}t)\bigr)\,ds,\qquad
y^*(t)=\Delta(t)^{-1}\alpha_t\bigl(y(t^{-1})^*\bigr),
$$
and its completion $L^1(G,A)$ in the norm $\|y\|_1=\int_G\|y(t)\|\,dt$ is a
Banach $*$-algebra (7.6.1 of {cite}`Pedersen2018`). The *(full) crossed
product* $A\rtimes_\alpha G$ is the enveloping C*-algebra of $L^1(G,A)$, the
completion in the largest C*-seminorm (II.10.3.7 of {cite}`Blackadar2006`). When
$A=C_0(X)$ is commutative it is called a *transformation group
C\*-algebra* (II.10.3.7 of {cite}`Blackadar2006`).
:::

:::{prf:theorem}
:label: thm-covariant-representations

For every covariant representation $(\pi,u)$ of $(A,G,\alpha)$ on $H$ there is a
nondegenerate representation $\pi\times u$ of $L^1(G,A)$, hence of
$A\rtimes_\alpha G$, with $(\pi\times u)(y)=\int_G\pi(y(t))u_t\,dt$ for
$y\in C_c(G,A)$, and $(\pi,u)\mapsto\pi\times u$ is a bijection onto the
nondegenerate representations of $L^1(G,A)$ (Proposition 7.6.4 of {cite}`Pedersen2018`).
Moreover $[(\pi\times u)(A\rtimes_\alpha G)]''=[\pi(A)\cup u(G)]''$
(II.10.3.8 of {cite}`Blackadar2006`). The crossed product is unital if and only if
$A$ is unital and $G$ is discrete, and $A$ embeds in the multiplier algebra of
$A\rtimes_\alpha G$, and in $A\rtimes_\alpha G$ itself if $G$ is discrete
(II.10.3.9 of {cite}`Blackadar2006`).
:::

:::{prf:definition} Reduced crossed product
:label: def-reduced-crossed-product

Let $\pi$ be a faithful representation of $A$ on $H$. The representations
$\tilde\pi$ of $A$ and $\lambda$ of $G$ on $L^2(G,H)$ given by
$(\tilde\pi(a)\xi)(t)=\pi(\alpha_{t^{-1}}(a))\xi(t)$ and
$(\lambda_s\xi)(t)=\xi(s^{-1}t)$ form a covariant representation, the
*regular representation*, and the *reduced crossed product*
$A\rtimes_{\alpha,r}G$ is the closure of the image of $L^1(G,A)$ under
$\tilde\pi\times\lambda$; it does not depend on the faithful representation
$\pi$ (7.7.1 and Theorem 7.7.5 of {cite}`Pedersen2018`; II.10.3.13 and II.10.3.14 of {cite}`Blackadar2006`). There is a natural surjection of
$A\rtimes_\alpha G$ onto $A\rtimes_{\alpha,r}G$
(II.10.3.14 of {cite}`Blackadar2006`).
:::

:::{prf:theorem}
:label: thm-amenable-crossed-product

If $G$ is amenable, the full and the reduced crossed products of a
C*-dynamical system $(A,G,\alpha)$ coincide (Theorem 7.7.7 of {cite}`Pedersen2018`; II.10.3.14 of {cite}`Blackadar2006`). Pedersen credits the reduced crossed product
and this theorem to Zeller-Meier for discrete groups and to Takai in general,
and the definition of general crossed products to Doplicher, Kastler and
Robinson (7.6.11 and 7.7.13 of {cite}`Pedersen2018`).
:::

:::{prf:example}
:label: ex-crossed-products

1. For the trivial action $\iota$ of $G$ on $A$,
   $A\rtimes_\iota G\cong A\otimes_{\max}C^*(G)$ and
   $A\rtimes_{\iota,r}G\cong A\otimes_{\min}C^*_r(G)$, where $C^*(G)$ and
   $C^*_r(G)$ are the full and reduced group C*-algebras, the crossed products
   of $\mathbb{C}$ by $G$ (II.10.3.15 of {cite}`Blackadar2006`).
1. For the action of $G$ on itself by left translation,
   $C_0(G)\rtimes G\cong\mathcal{K}(L^2(G))$ for every locally compact group
   $G$; for $G=\mathbb{R}$ this is the Stone–von Neumann theorem
  (II.10.4.3 and II.10.4.5 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Takai duality
:label: thm-takai-duality

Let $(A,G,\alpha)$ be a C*-dynamical system with $G$ abelian, and $\hat\alpha$
the *dual action* of the dual group $\hat G$ on $A\rtimes_\alpha G$, given
on functions by $(\hat\alpha_\gamma y)(t)=\langle t,\gamma\rangle y(t)$. Then
$$
(A\rtimes_\alpha G)\rtimes_{\hat\alpha}\hat G\cong A\otimes\mathcal{K}(L^2(G)),
$$
and under this isomorphism the second dual action of $G$ becomes
$\alpha\otimes\operatorname{Ad}\lambda$ (II.10.5.1 and II.10.5.2 of {cite}`Blackadar2006`; Theorem 7.9.3 of {cite}`Pedersen2018`). Blackadar attributes the theorem to Takai,
following a corresponding theorem of Takesaki for von Neumann algebras
(II.10.5.1 of {cite}`Blackadar2006`). Passing from an ideal $I$ to
$I\rtimes_\alpha G$ is a bijection between the $\alpha$-invariant closed ideals
of $A$ and the $\hat\alpha$-invariant closed ideals of $A\rtimes_\alpha G$
(II.10.5.4 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Green
:label: thm-green-simplicity

Let $(A,G,\alpha)$ be a separable C*-dynamical system with $G$ amenable. Then
every primitive ideal of $A\rtimes_\alpha G$ is induced from a primitive ideal
of $A$; if $G$ acts freely on $\operatorname{Prim}(A)$, inducing gives a
bijection between $\operatorname{Prim}(A\rtimes_\alpha G)$ and the quasi-orbits
of the action on $\operatorname{Prim}(A)$; in particular, if $G$ acts freely
and every orbit is dense, $A\rtimes_\alpha G$ is simple
(II.10.6.1 and II.10.6.2 of {cite}`Blackadar2006`). Blackadar attributes the
theorem to Green (II.10.6.2 of {cite}`Blackadar2006`). Green proved, for separable
systems in which $G$ acts freely on $\operatorname{Prim}(A)$ and is discrete
and amenable, that inducing is a homeomorphism from the space of quasi-orbits
onto $\operatorname{Prim}(A\rtimes_\alpha G)$, and proved the same under other
hypotheses, for twisted crossed products (Theorem 24 of {cite}`Green1978`).
:::
