(sec-w-star-algebras)=
# W*-algebras and the enveloping von Neumann algebra

Von Neumann algebras can be characterised without reference to a Hilbert
space: by Sakai's theorem they are exactly the C*-algebras that are dual
Banach spaces. Every C*-algebra $A$ sits as a weakly dense subalgebra in a
von Neumann algebra, its enveloping von Neumann algebra, which is the second
dual $A^{**}$ and through which every representation of $A$ factors. This
section follows Sakai's book {cite}`Sakai1971`, Pedersen's book
{cite}`Pedersen2018` and Blackadar's book {cite}`Blackadar2006`.

:::{prf:definition} W*-algebra
:label: def-w-star-algebra

A *W\*-algebra* is a C*-algebra $M$ that is a dual space as a Banach
space, that is, for which there is a Banach space $M_*$, a *predual* of
$M$, whose dual is isometrically isomorphic to $M$
(Definition 1.1.2 of {cite}`Sakai1971`). Every von Neumann algebra is a
W*-algebra, with predual the space of normal functionals
({prf:ref}`def-predual`).
:::

:::{prf:theorem} Sakai
:label: thm-sakai-w-star

Let $A$ be a C*-algebra and $V$ a Banach space such that $A$ is isomorphic, as
a Banach space, to the dual of $V$. Then $A$ has a faithful representation as
a von Neumann algebra, in which the elements of $V$ are the normal
functionals (Theorem 3.9.8 of {cite}`Pedersen2018`; Theorem 1.16.7 of {cite}`Sakai1971`). Thus the W*-algebras are, up to
isomorphism, the von Neumann algebras. Pedersen and Blackadar attribute the
theorem to Sakai (3.9.9 of {cite}`Pedersen2018`; III.2.4 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Uniqueness of the predual
:label: thm-predual-unique

A W*-algebra $M$ has a unique predual: if $X$ is a Banach space whose dual is
isometrically isomorphic to $M$, then, regarded as a subspace of
$X^{**}\cong M^*$, $X$ is the space $M_*$ of normal functionals
(III.2.4.1 of {cite}`Blackadar2006`; Corollary 1.13.3 of {cite}`Sakai1971`). In
particular the $\sigma$-weak topology of a von Neumann algebra, which is the
weak* topology for this duality, depends only on its structure as a
C*-algebra; Sakai attributes the equivalence of normality and
$\sigma(M,M_*)$-continuity of positive functionals to Dixmier
(Theorem 1.13.2 and Concluding remarks on 1.13 of {cite}`Sakai1971`).
:::

:::{prf:theorem}
:label: thm-w-star-monotone

A C*-algebra $A$ is *monotone complete* if every bounded increasing net in
$A_{\mathrm{sa}}$ has a least upper bound in $A_{\mathrm{sa}}$. A monotone
complete C*-algebra with a separating family of normal states has a normal
isomorphism onto a von Neumann algebra (3.9.2 and Theorem 3.9.3 of {cite}`Pedersen2018`), and a C*-algebra is a W*-algebra if and only if
every maximal commutative C*-subalgebra of it is monotone complete and it has
a separating family of normal states (III.2.4.5 of {cite}`Blackadar2006`).
Pedersen attributes the first statement to Kadison (3.9.9 of {cite}`Pedersen2018`).
The hypothesis on normal states cannot be omitted: Dixmier showed that the
algebra of bounded Borel functions on $\mathbb{R}$ modulo those vanishing
outside a set of first category is a commutative monotone complete C*-algebra
with no nonzero normal functionals (3.9.7 of {cite}`Pedersen2018`).
:::

:::{prf:definition} Enveloping von Neumann algebra
:label: def-enveloping-von-neumann

Let $A$ be a C*-algebra and $\pi_u$ its universal representation
({prf:ref}`rem-universal-representation`), on the universal Hilbert space
$H_u$. The *enveloping von Neumann algebra* of $A$ is the strong closure
of $\pi_u(A)$, the von Neumann algebra $\pi_u(A)''$; since $\pi_u$ is
faithful, $A$ is regarded as a weakly dense C*-subalgebra of it
(3.7.6 of {cite}`Pedersen2018`; III.5.2.5 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} The second dual
:label: thm-second-dual

Let $A$ be a C*-algebra and $M$ its enveloping von Neumann algebra.
Restriction to $A$ is an isometric isomorphism of $M_*$ onto $A^*$, and its
transpose is an isometric isomorphism of $M$ onto $A^{**}$
(III.5.2.6 and III.5.2.7 of {cite}`Blackadar2006`; Proposition 3.7.8 of {cite}`Pedersen2018`). Thus $A^{**}$ carries a product,
extending that of $A$, that makes it a W*-algebra; Blackadar notes that it is
the Arens product (III.5.2.8 of {cite}`Blackadar2006`). Sakai attributes the theorem
that $A^{**}$ is a W*-algebra containing $A$ to Sherman, and its first
complete proofs to Takeda and to Grothendieck (Theorem 1.17.2 and Concluding remarks on 1.17 of {cite}`Sakai1971`). Sherman stated, without proof, that for
a unital C*-algebra $A$ the Banach space $A^{**}$ is isomorphic to that of a
von Neumann algebra (p. 470 of {cite}`Sherman1950`).
:::

:::{prf:theorem}
:label: thm-normal-extension-representation

For every nondegenerate representation $\pi$ of a C*-algebra $A$ on a Hilbert
space $H$ there is a unique normal $*$-homomorphism $\pi''$ of the enveloping
von Neumann algebra of $A$ onto $\pi(A)''$ that extends $\pi$
(Theorem 3.7.7 of {cite}`Pedersen2018`; III.5.2.9 of {cite}`Blackadar2006`). Its
kernel is $A^{**}(1-c(\pi))$ for a unique central projection $c(\pi)$ of
$A^{**}$, the *central cover* of $\pi$, and $A^{**}c(\pi)\cong\pi(A)''$
(3.8.1 and proof of Theorem 3.8.11 of {cite}`Pedersen2018`).
:::

:::{prf:theorem}
:label: thm-central-cover-representations

Two nondegenerate representations $\pi_1$ and $\pi_2$ of a C*-algebra $A$ are
*quasi-equivalent* if there is an isomorphism $\rho$ of $\pi_1(A)''$ onto
$\pi_2(A)''$ with $\rho\circ\pi_1=\pi_2$ (3.3.6 of {cite}`Pedersen2018`). They are
quasi-equivalent if and only if $c(\pi_1)=c(\pi_2)$, and $\pi\mapsto c(\pi)$
induces a bijection between the quasi-equivalence classes of nondegenerate
representations of $A$ and the nonzero central projections of $A^{**}$
(Theorem 3.8.2 of {cite}`Pedersen2018`). Moreover, $c(\pi_1)c(\pi_2)=0$ if and only if
$\pi_1$ and $\pi_2$ have no nonzero unitarily equivalent subrepresentations
(Theorem 3.8.11 of {cite}`Pedersen2018`), and $\pi$ is a *factor
representation*, that is, $\pi(A)''$ is a factor, if and only if $c(\pi)$ is a
minimal projection in the centre of $A^{**}$ (3.8.13 of {cite}`Pedersen2018`).
:::

:::{prf:proposition}
:label: prop-bidual-ideals

If $J$ is a closed ideal of a C*-algebra $A$, then $J^{**}$ is a weakly closed
ideal of $A^{**}$, of the form $pA^{**}$ for a central projection $p$, the
strong limit of an increasing approximate unit of $J$, and
$A^{**}\cong J^{**}\oplus(A/J)^{**}$ (III.5.2.11 of {cite}`Blackadar2006`).
:::
