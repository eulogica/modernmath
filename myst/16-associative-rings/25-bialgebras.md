(sec-bialgebras)=
# Bialgebras

A bialgebra is an algebra with a coalgebra structure whose comultiplication and counit preserve
products and the identity. For example, in the group ring $R[G]$ ({prf:ref}`def-group-ring`),
write $[g]$ for the basis element indexed by $g\in G$. The formulas

$$
\Delta([g])=[g]\otimes[g],\qquad \varepsilon([g])=1
$$

give the coalgebra of the free module on $G$ ([](#sec-coalgebras)).
Both maps preserve products because $[g][h]=[gh]$. This calculation uses no inverses,
so the same construction works for any monoid.

This page contains the following statements.

* {prf:ref}`def-bialgebra`, {prf:ref}`def-bialgebra-homomorphism`, and {prf:ref}`def-bialgebra-isomorphism`
give the axioms for bialgebras, their homomorphisms, and their isomorphisms.
* {prf:ref}`prop-bialgebra-coalgebra-compatibility` shows that the unit and the
multiplication are coalgebra homomorphisms.
* {prf:ref}`prop-tensor-product-bialgebra` constructs tensor products of bialgebras
and of their homomorphisms.
* {prf:ref}`prop-quotient-bialgebra` gives a bialgebra structure on the quotient
by a two-sided ideal that is also a coideal.
* {prf:ref}`prop-monoid-algebra-bialgebra` and {prf:ref}`prop-symmetric-algebra-bialgebra`
give two different formulas for the comultiplication on generators of a monoid algebra
and of a symmetric algebra.

**Conventions.** The base ring $R$ is commutative with identity, possibly the zero ring.
Algebras are associative and unital, with the image of $R$ in the centre. Algebra homomorphisms are
$R$-linear and preserve the identity ([](#sec-tensor-products-of-algebras)). As on
[](#sec-coalgebras), we write maps on the left and take tensor products over $R$.
We use the ordinary interchange of factors, with no signs even for graded algebras.

:::{prf:definition} Bialgebra
:label: def-bialgebra

An *$R$-bialgebra* is an $R$-algebra $A$ with an $R$-coalgebra structure on its underlying module
such that $\Delta\colon A\to A\otimes A$ and $\varepsilon\colon A\to R$ are unital $R$-algebra
homomorphisms. The multiplication on $A\otimes A$ is that of {prf:ref}`def-tensor-product-of-algebras`.
Thus for $a,b\in A$ the compatibility conditions are

$$
\begin{aligned}
\Delta(1)&=1\otimes1,& \Delta(ab)&=\Delta(a)\Delta(b),\\
\varepsilon(1)&=1,& \varepsilon(ab)&=\varepsilon(a)\varepsilon(b).
\end{aligned}
$$

:::

:::{prf:definition} Bialgebra homomorphism
:label: def-bialgebra-homomorphism

A *bialgebra homomorphism* between $R$-bialgebras $A$ and $B$ is an $R$-linear map $f\colon A\to B$
that is both a unital algebra homomorphism and a coalgebra homomorphism.
:::

:::{prf:definition} Bialgebra isomorphism
:label: def-bialgebra-isomorphism

A *bialgebra isomorphism* is a bialgebra homomorphism with a two-sided inverse that is a bialgebra
homomorphism. Every bijective bialgebra homomorphism $f\colon A\to B$ is an isomorphism. Its inverse
is a coalgebra homomorphism by {prf:ref}`def-coalgebra-isomorphism`. It preserves the identity
since $f(1_A)=1_B$, and it preserves products since $f(a)f(b)=f(ab)$ and every element of $B$ has a
preimage.
:::

:::{prf:proposition} The unit and multiplication as coalgebra homomorphisms
:label: prop-bialgebra-coalgebra-compatibility

Let $A$ be an $R$-bialgebra. With the coalgebras of {prf:ref}`prop-base-ring-coalgebra`
and {prf:ref}`prop-tensor-product-coalgebra`, the unit $\eta\colon R\to A$, $r\mapsto r1_A$, and the
multiplication $m\colon A\otimes A\to A$, $a\otimes b\mapsto ab$, are coalgebra homomorphisms.
:::

:::{prf:proof}
Write $\Delta=\Delta_A$ and $\varepsilon=\varepsilon_A$. We have
$\Delta\eta(r)=r(1_A\otimes1_A)=(\eta\otimes\eta)\Delta_R(r)$ and $\varepsilon\eta(r)=r$.
For $m$, the linear map induced by the bilinear multiplication, we have

$$
\begin{aligned}
\Delta m(a\otimes b)&=\Delta(a)\Delta(b)=\sum a_1b_1\otimes a_2b_2\\
&=(m\otimes m)\Delta_{A\otimes A}(a\otimes b),\\
\varepsilon m(a\otimes b)&=\varepsilon(a)\varepsilon(b)=\varepsilon_{A\otimes A}(a\otimes b).
\end{aligned}
$$

This proves both identities since pure tensors generate $A\otimes A$.
:::

:::{prf:proposition} Tensor products of bialgebras and their homomorphisms
:label: prop-tensor-product-bialgebra

Let $A$ and $B$ be $R$-bialgebras. The algebra of {prf:ref}`def-tensor-product-of-algebras`
and the coalgebra of {prf:ref}`prop-tensor-product-coalgebra` on $A\otimes B$ together give it
the structure of an $R$-bialgebra. If $f\colon A\to A'$ and $g\colon B\to B'$ are homomorphisms of
$R$-bialgebras, then $f\otimes g\colon A\otimes B\to A'\otimes B'$ is a bialgebra homomorphism.
:::

:::{prf:proof}
For any two algebra homomorphisms $u$ and $v$, the linear map $u\otimes v$ preserves $1\otimes1$
and products of pure tensors by the componentwise multiplication formula. Bilinearity and generation
by pure tensors give preservation of all products.

In particular, $\Delta_A\otimes\Delta_B$ and $\varepsilon_A\otimes\varepsilon_B$ are algebra
homomorphisms. The interchange of the middle factors in the first target and the identification
$R\otimes R\cong R$ in the second are algebra isomorphisms by
{prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(1). Composing gives the comultiplication
and counit of {prf:ref}`prop-tensor-product-coalgebra`, so $A\otimes B$ is a bialgebra.
Finally, $f\otimes g$ is an algebra homomorphism by the same product calculation and a coalgebra
homomorphism by {prf:ref}`prop-tensor-product-of-coalgebra-maps`.
:::

:::{prf:proposition} Quotient bialgebra
:label: prop-quotient-bialgebra

Let $A$ be an $R$-bialgebra, and let $I$ be both a two-sided ideal and a coideal of $A$. The quotient algebra
$A/I$ with the coalgebra of {prf:ref}`prop-quotient-coalgebra` is an $R$-bialgebra,
and the quotient map $q\colon A\to A/I$ is a bialgebra homomorphism.
:::

:::{prf:proof}
The multiplication $q(a)q(b)=q(ab)$ is well defined since $I$ is a two-sided ideal, and $q(1)$ is the
unit. Both $q$ and $q\otimes q$ are algebra homomorphisms, the latter because it preserves the unit
and products of pure tensors, which generate the tensor product as a module.
By {prf:ref}`prop-quotient-coalgebra`,

$$
\Delta_{A/I}q=(q\otimes q)\Delta_A,\qquad \varepsilon_{A/I}q=\varepsilon_A.
$$

The right sides are algebra homomorphisms. Since $q$ is surjective, $\Delta_{A/I}$ and
$\varepsilon_{A/I}$ preserve products and the unit. The displayed identities give the coalgebra
homomorphism conditions for $q$.
:::

:::{prf:proposition} Monoid algebra
:label: prop-monoid-algebra-bialgebra

Let $M$ be a monoid, that is, a set with an associative multiplication and an identity $1_M$,
and let $R$ be a commutative ring. The monoid algebra $R[M]$ is the free $R$-module
with basis $([m])_{m\in M}$ and bilinear multiplication $[m][n]=[mn]$, as for a group ring
({prf:ref}`def-group-ring`). It is an $R$-bialgebra with

$$
\Delta([m])=[m]\otimes[m],\qquad \varepsilon([m])=1\qquad(m\in M).
$$

:::

:::{prf:proof}
Associativity holds on triples of basis elements by associativity in $M$, hence everywhere by
trilinearity. The unit is $[1_M]$. Extend the two displayed maps linearly. The two iterates of
$\Delta$ send $[m]$ to $[m]\otimes[m]\otimes[m]$, and the two counit composites fix $[m]$.
Thus we have a coalgebra. The maps preserve the unit, and

$$
\begin{aligned}
\Delta([mn])&=[mn]\otimes[mn]=([m]\otimes[m])([n]\otimes[n]),\\
\varepsilon([mn])&=1=\varepsilon([m])\varepsilon([n]).
\end{aligned}
$$

Bilinearity gives the product identities on the whole algebra.
:::

:::{prf:proposition} Symmetric algebra
:label: prop-symmetric-algebra-bialgebra

Let $M$ be an $R$-module, and let $\iota\colon M\to S(M)$ be the inclusion in degree one in the
symmetric algebra ({prf:ref}`def-symmetric-algebra`). Then $S(M)$ is a commutative and
cocommutative $R$-bialgebra with

$$
\Delta(\iota(x))=\iota(x)\otimes1+1\otimes\iota(x),\qquad
\varepsilon(\iota(x))=0\qquad(x\in M).
$$

:::

:::{prf:proof}
By {prf:ref}`thm-symmetric-algebra-universal-property`(1), $S=S(M)$ is commutative.
So is $S\otimes S$ by {prf:ref}`thm-tensor-product-of-algebras-universal-property`(3).
The formulas give linear maps on $M$. By the universal property of $S$ they extend uniquely to
algebra homomorphisms $\Delta\colon S\to S\otimes S$ and $\varepsilon\colon S\to R$.

Tensoring either map with an identity gives an algebra homomorphism, since the resulting map
preserves the unit and products of pure tensors. The unit, symmetry, and associativity
isomorphisms are algebra isomorphisms by {prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(1).
Thus each required identity compares algebra homomorphisms out of $S$ into a commutative algebra,
so it suffices to check it on $y=\iota(x)$ for $x\in M$. Both iterates of $\Delta$ give

$$
y\otimes1\otimes1+1\otimes y\otimes1+1\otimes1\otimes y.
$$

The two counit composites give $0\cdot1+1\cdot y=y$ and $y\cdot1+1\cdot0=y$.
Interchanging the two factors of $\Delta(y)$ exchanges the summands and leaves their sum unchanged.
:::

% history

Cartier illustrates the compatibility of multiplication and comultiplication with the
algebra of a finite group over a field. In the dual algebra of functions on the group,
the diagonal comultiplication becomes pointwise multiplication, and the group law gives
the comultiplication $f\mapsto((g,h)\mapsto f(gh))$
(Section 3.5(A)–(B), pp. 31–32 of {cite}`Cartier2006Primer`). He records that Bourbaki,
Dieudonné, and Serre used the term *bigebra* for a bialgebra
(p. 32, footnote 38 of {cite}`Cartier2006Primer`).

Over a commutative ring, Grinberg and Reiner show that requiring the comultiplication and
counit to be algebra homomorphisms is equivalent to requiring the multiplication and unit
to be coalgebra homomorphisms (Proposition 1.3.5 of {cite}`GrinbergReiner2020`).
This page follows their treatment of tensor products and quotients
(Proposition 1.3.25 and p. 13, after Definition 1.3.12 of {cite}`GrinbergReiner2020`).
They obtain the symmetric bialgebra as a quotient of the tensor algebra
(Examples 1.3.11 and 1.3.14 of {cite}`GrinbergReiner2020`).
{prf:ref}`prop-symmetric-algebra-bialgebra` constructs its comultiplication
directly by the universal property.

Grinberg and Reiner give the diagonal comultiplication for arbitrary groups
(Example 1.3.8 of {cite}`GrinbergReiner2020`). Duchamp, Grinberg, and Hoang Ngoc Minh
use it for arbitrary monoids in their study of group-like elements
(Example 2.6 of {cite}`DuchampGrinbergMinh2026`). The versions of both works cited here
are unrefereed preprints.

% formalisation-note

Mathlib formalises bialgebras in `Mathlib/RingTheory/Bialgebra`. Ali Ramsey and Kevin Buzzard
give the axioms in `Basic.lean`. Kenny Lau, Yury Kudryashov, and Amelia Livingston treat
homomorphisms in `Hom.lean`, and Amelia Livingston treats isomorphisms in `Equiv.lean`.
The unit is a bialgebra homomorphism in `Hom.lean`. Amelia Livingston and Andrew Yang
construct tensor products and show that multiplication is a coalgebra homomorphism
in `TensorProduct.lean`. Robert Hawkins constructs the quotient in `Quotient.lean`
and the symmetric bialgebra in `SymmetricAlgebra.lean`.

Amelia Livingston gives the coalgebra of a monoid algebra in
`Mathlib/RingTheory/Coalgebra/MonoidAlgebra.lean`. In the bialgebra directory,
`MonoidAlgebra.lean` by Amelia Livingston, Yaël Dillies, and Michał Mrugała gives
the bialgebra structure with coefficients in any bialgebra. Apart from the quotient,
the results linked on this page allow a commutative base semiring.
