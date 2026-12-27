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
dual action.

:::{prf:definition} C*-dynamical systems and covariant representations
:label: def-cstar-dynamical-system

A *C\*-dynamical system*, or *covariant system*, $(A,G,\alpha)$
consists of a C*-algebra $A$, a locally compact group $G$, and a homomorphism
$\alpha\colon G\to\operatorname{Aut}(A)$, $t\mapsto\alpha_t$, continuous for
the point-norm topology; it is *separable* if $A$ is separable and $G$ is
second countable. A *covariant
representation* of $(A,G,\alpha)$ is a pair $(\pi,u)$ of a nondegenerate
representation $\pi$ of $A$ and a strongly continuous unitary representation
$u$ of $G$ on the same Hilbert space such that
$u_t\pi(a)u_t^*=\pi(\alpha_t(a))$ for all $a\in A$ and $t\in G$.
:::

:::{prf:definition} Crossed products
:label: def-crossed-product

Let $(A,G,\alpha)$ be a C*-dynamical system. We write $ds$ for a left Haar measure
on $G$, and $\Delta$ for the modular function of $G$
({prf:ref}`thm-modular-function`). The space $C_c(G,A)$ of continuous
functions with compact support is a $*$-algebra under
$$
(y\times z)(t)=\int_Gy(s)\,\alpha_s\bigl(z(s^{-1}t)\bigr)\,ds,\qquad
y^*(t)=\Delta(t)^{-1}\alpha_t\bigl(y(t^{-1})^*\bigr),
$$
and its completion $L^1(G,A)$ in the norm $\|y\|_1=\int_G\|y(t)\|\,dt$ is a
Banach $*$-algebra. The *(full) crossed
product* $A\rtimes_\alpha G$ is the enveloping C*-algebra of $L^1(G,A)$, the
completion in the largest C*-seminorm. When
$A=C_0(X)$ is commutative it is called a *transformation group
C\*-algebra*.
:::

:::{prf:theorem} Representations of the crossed product
:label: thm-covariant-representations

For every covariant representation $(\pi,u)$ of $(A,G,\alpha)$ on $H$ there is a
nondegenerate representation $\pi\times u$ of $L^1(G,A)$, hence of
$A\rtimes_\alpha G$, with $(\pi\times u)(y)=\int_G\pi(y(t))u_t\,dt$ for
$y\in C_c(G,A)$, and $(\pi,u)\mapsto\pi\times u$ is a bijection onto the
nondegenerate representations of $L^1(G,A)$.
Moreover $[(\pi\times u)(A\rtimes_\alpha G)]''=[\pi(A)\cup u(G)]''$. The crossed product is unital if and only if
$A$ is unital and $G$ is discrete, and $A$ embeds in the multiplier algebra of
$A\rtimes_\alpha G$, and in $A\rtimes_\alpha G$ itself if $G$ is discrete.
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
$\pi$. There is a natural surjection of
$A\rtimes_\alpha G$ onto $A\rtimes_{\alpha,r}G$.
:::

:::{prf:theorem} Crossed products by amenable groups
:label: thm-amenable-crossed-product

If $G$ is amenable, the full and the reduced crossed products of a
C*-dynamical system $(A,G,\alpha)$ coincide.
:::

:::{prf:example}
:label: ex-crossed-products

1. For the trivial action $\iota$ of $G$ on $A$,
   $A\rtimes_\iota G\cong A\otimes_{\max}C^*(G)$ and
   $A\rtimes_{\iota,r}G\cong A\otimes_{\min}C^*_r(G)$, where $C^*(G)$ and
   $C^*_r(G)$ are the full and reduced group C*-algebras, the crossed products
   of $\mathbb{C}$ by $G$.
1. For the action of $G$ on itself by left translation,
   $C_0(G)\rtimes G\cong\mathcal{K}(L^2(G))$ for every locally compact group
   $G$; for $G=\mathbb{R}$ this is the Stone–von Neumann theorem.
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
$\alpha\otimes\operatorname{Ad}\lambda$. Passing from an ideal $I$ to
$I\rtimes_\alpha G$ is a bijection between the $\alpha$-invariant closed ideals
of $A$ and the $\hat\alpha$-invariant closed ideals of $A\rtimes_\alpha G$.
:::

:::{prf:theorem} Primitive ideals and simplicity of crossed products
:label: thm-green-simplicity

Let $(A,G,\alpha)$ be a separable C*-dynamical system with $G$ amenable. Then
every primitive ideal of $A\rtimes_\alpha G$ is induced from a primitive ideal
of $A\rtimes_\alpha G_P$ for some $P\in\operatorname{Prim}(A)$, where $G_P$ is the
stability group of $P$; if $G$ acts freely on $\operatorname{Prim}(A)$, it is
induced from a primitive ideal of $A$, and inducing gives a
bijection between $\operatorname{Prim}(A\rtimes_\alpha G)$ and the quasi-orbits
of the action on $\operatorname{Prim}(A)$; in particular, if $G$ acts freely
and every orbit is dense, $A\rtimes_\alpha G$ is simple. If $G$ acts freely on $\operatorname{Prim}(A)$ and is
moreover discrete, inducing is a homeomorphism from the space of quasi-orbits
onto $\operatorname{Prim}(A\rtimes_\alpha G)$.
:::

% history

Crossed products of C*-algebras by discrete groups were introduced by Turumaru in 1958
{cite:p}`Turumaru1958`. Glimm considered the C*-algebras of transformation groups in 1962
{cite:p}`Glimm1962Induced`, and Effros and Hahn studied them in detail in a memoir of 1967
{cite:p}`EffrosHahn1967`. The crossed product by a general locally compact group is due to
Doplicher, Kastler, and Robinson, whose motives came from quantum field theory and statistical
mechanics; the correspondence of {prf:ref}`thm-covariant-representations` is in the same article
{cite:p}`DoplicherKastlerRobinson1966`. Zeller-Meier defined the reduced crossed product for
discrete groups in 1968, and proved that it is the full one when the group is amenable
({cite}`ZellerMeier1968`; p. 225 of {cite}`Williams2007`). Takai extended both to locally compact
groups in 1975 (p. 26 and Proposition 2.2 of {cite}`Takai1975`).

The duality theorem comes from the theory of von Neumann algebras. Takesaki proved such a
theorem there in 1973, as a means to the structure of the factors of type III
{cite:p}`Takesaki1973`, and conjectured the version for C*-algebras, which Takai proved
{cite:p}`Takai1975`.

The study of the primitive ideals started from a conjecture that Effros and Hahn made in their
memoir: when an amenable group acts on a space, and both are second countable, every primitive
ideal of the crossed product should be induced from a stability group. Green treated
noncommutative algebras and twisted crossed products in 1978, and proved the description by
quasi-orbits for free actions of discrete amenable groups and under several other hypotheses
(Theorem 24 of {cite}`Green1978`). The conjecture itself, extended to actions on separable
C*-algebras, was proved by Gootman and Rosenberg in 1979 {cite:p}`GootmanRosenberg1979`, who
built on results of Sauvageot {cite:p}`Sauvageot1979`. The formulations on this page are close
to those of the books of Pedersen {cite:p}`Pedersen2018` and Blackadar {cite:p}`Blackadar2006`.

% formalisation-note

Dynamical systems, their covariant representations, and the full and the reduced crossed product are
formalised in Tau Ceti by the Tau Ceti contributors, in the folder
`TauCeti/Analysis/CStarAlgebra/Action`. {prf:ref}`thm-amenable-crossed-product`,
{prf:ref}`thm-takai-duality`, and {prf:ref}`thm-green-simplicity` were not found in Mathlib or in
Tau Ceti.
