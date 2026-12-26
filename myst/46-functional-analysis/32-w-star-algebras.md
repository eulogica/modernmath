(sec-w-star-algebras)=
# W*-algebras and the enveloping von Neumann algebra

Von Neumann algebras can be characterised without reference to a Hilbert
space: by Sakai's theorem they are exactly the C*-algebras that are dual
Banach spaces. Every C*-algebra $A$ sits as a weakly dense subalgebra in a
von Neumann algebra, its enveloping von Neumann algebra, which is the second
dual $A^{**}$ and through which every representation of $A$ factors.

:::{prf:definition} W*-algebra
:label: def-w-star-algebra

A *W\*-algebra* is a C*-algebra $M$ that is a dual space as a Banach
space, that is, for which there is a Banach space $M_*$, a *predual* of
$M$, whose dual is isometrically isomorphic to $M$. Every von Neumann algebra is a
W*-algebra, with predual the space of normal functionals
({prf:ref}`def-predual`).
:::

:::{prf:theorem} Sakai's theorem
:label: thm-sakai-w-star

Let $A$ be a C*-algebra and $V$ a Banach space such that $A$ is isomorphic, as
a Banach space, to the dual of $V$. Then $A$ has a faithful representation as
a von Neumann algebra, in which the elements of $V$ are the normal
functionals. Thus the W*-algebras are, up to
isomorphism, the von Neumann algebras.
:::

:::{prf:theorem} Uniqueness of the predual
:label: thm-predual-unique

A W*-algebra $M$ has a unique predual: if $X$ is a Banach space whose dual is
isometrically isomorphic to $M$, then, regarded as a subspace of
$X^{**}\cong M^*$, $X$ is the space $M_*$ of normal functionals. In
particular the $\sigma$-weak topology of a von Neumann algebra, which is the
weak* topology for this duality, depends only on its structure as a
C*-algebra.
:::

:::{prf:theorem}
:label: thm-w-star-monotone

A C*-algebra $A$ is *monotone complete* if every bounded increasing net in
$A_{\mathrm{sa}}$ has a least upper bound in $A_{\mathrm{sa}}$. A monotone
complete C*-algebra with a separating family of normal states has a normal
isomorphism onto a von Neumann algebra, and a C*-algebra is a W*-algebra if and only if
every maximal commutative C*-subalgebra of it is monotone complete and it has
a separating family of normal states.
The hypothesis on normal states cannot be omitted: the
algebra of bounded Borel functions on $\mathbb{R}$ modulo those vanishing
outside a set of first category is a commutative monotone complete C*-algebra
with no nonzero normal functionals.
:::

:::{prf:definition} Enveloping von Neumann algebra
:label: def-enveloping-von-neumann

Let $A$ be a C*-algebra and $\pi_u$ its universal representation
({prf:ref}`rem-universal-representation`), on the universal Hilbert space
$H_u$. The *enveloping von Neumann algebra* of $A$ is the strong closure
of $\pi_u(A)$, the von Neumann algebra $\pi_u(A)''$; since $\pi_u$ is
faithful, $A$ is regarded as a weakly dense C*-subalgebra of it.
:::

:::{prf:theorem} The second dual
:label: thm-second-dual

Let $A$ be a C*-algebra and $M$ its enveloping von Neumann algebra.
Restriction to $A$ is an isometric isomorphism of $M_*$ onto $A^*$, and its
transpose is an isometric isomorphism of $M$ onto $A^{**}$. Thus $A^{**}$ carries a product,
extending that of $A$, that makes it a W*-algebra; this product is
the Arens product.
:::

:::{prf:theorem}
:label: thm-normal-extension-representation

For every nondegenerate representation $\pi$ of a C*-algebra $A$ on a Hilbert
space $H$ there is a unique normal $*$-homomorphism $\pi''$ of the enveloping
von Neumann algebra of $A$ onto $\pi(A)''$ that extends $\pi$. Its
kernel is $A^{**}(1-c(\pi))$ for a unique central projection $c(\pi)$ of
$A^{**}$, the *central cover* of $\pi$, and $A^{**}c(\pi)\cong\pi(A)''$.
:::

:::{prf:theorem}
:label: thm-central-cover-representations

Two nondegenerate representations $\pi_1$ and $\pi_2$ of a C*-algebra $A$ are
*quasi-equivalent* if there is an isomorphism $\rho$ of $\pi_1(A)''$ onto
$\pi_2(A)''$ with $\rho\circ\pi_1=\pi_2$. They are
quasi-equivalent if and only if $c(\pi_1)=c(\pi_2)$, and $\pi\mapsto c(\pi)$
induces a bijection between the quasi-equivalence classes of nondegenerate
representations of $A$ and the nonzero central projections of $A^{**}$. Moreover, $c(\pi_1)c(\pi_2)=0$ if and only if
$\pi_1$ and $\pi_2$ have no nonzero unitarily equivalent subrepresentations, and $\pi$ is a *factor
representation*, that is, $\pi(A)''$ is a factor, if and only if $c(\pi)$ is a
minimal projection in the centre of $A^{**}$.
:::

:::{prf:proposition}
:label: prop-bidual-ideals

If $J$ is a closed ideal of a C*-algebra $A$, then $J^{**}$ is a weakly closed
ideal of $A^{**}$, of the form $pA^{**}$ for a central projection $p$, the
strong limit of an increasing approximate unit of $J$, and
$A^{**}\cong J^{**}\oplus(A/J)^{**}$.
:::

% history

The name W*-algebra was suggested by Segal for the weakly closed algebras of operators.
Kaplansky pointed out in 1951 that no axioms were known for the C*-algebras with a faithful
weakly closed representation. As a substitute Kaplansky introduced the AW*-algebras, defined by
algebraic conditions on projections, in continuation of a study begun by Rickart in 1946
{cite:p}`Kaplansky1951Projections, Rickart1946`. In the same year Dixmier showed that these
conditions are not enough. The example is the algebra in {prf:ref}`thm-w-star-monotone`, of
Borel functions modulo those that vanish outside a set of first category ({cite}`Dixmier1951`;
3.9.7 of {cite}`Pedersen2018`). What was missing was the existence of normal functionals.

Two characterisations appeared in 1956. Kadison proved that a monotone complete C*-algebra with
a separating family of normal states is isomorphic to a von Neumann algebra
{cite:p}`Kadison1956`. Sakai proved that the von Neumann algebras are the C*-algebras that are
dual Banach spaces {cite:p}`Sakai1956`. The version of {prf:ref}`thm-w-star-monotone` in terms
of maximal commutative subalgebras is due to Pedersen, in 1972 {cite:p}`Pedersen1972`. For the
uniqueness of the predual Sakai's book uses the theorem of Dixmier that a positive functional is
normal if and only if it is continuous for the $\sigma$-weak topology (Concluding remarks on
1.13 of {cite}`Sakai1971`).

Sherman stated in 1950, without proof, that for a unital C*-algebra $A$ the Banach space
$A^{**}$ is isomorphic to that of a von Neumann algebra (p. 470 of {cite}`Sherman1950`). The
first complete proofs are those of Takeda in 1954 and of Grothendieck in 1957
({cite}`Takeda1954, Grothendieck1957Dual`; Concluding remarks on 1.17 of {cite}`Sakai1971`). The
Arens product goes back to a paper of 1951 on extensions of bilinear operations
({cite}`Arens1951`; III.5.2.8 of {cite}`Blackadar2006`). The correspondence between classes of
representations and central projections goes back to Dixmier's note of 1954 on normal
homomorphisms ({cite}`Dixmier1954`; 3.8.14 of {cite}`Pedersen2018`).

The text follows the books of Sakai, Pedersen, and Blackadar
{cite:p}`Sakai1971, Pedersen2018, Blackadar2006`. Sakai takes the dual space condition as the
definition of a W*-algebra, as is done here.

% formalisation-note

In Mathlib, W*-algebras are defined in `Mathlib/Analysis/VonNeumannAlgebra/Basic.lean` by Kim
Morrison, as C*-algebras that are dual spaces of Banach spaces. The theorems on this page were not
found in Mathlib or in Tau Ceti.
