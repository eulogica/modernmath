(sec-completely-positive)=
# Completely positive maps

Positivity of a linear map between C*-algebras is not preserved by tensoring
with matrix algebras; complete positivity is the property that is. Completely
positive maps into $B(H)$ are exactly the compressions of representations, by
Stinespring's theorem, which contains the GNS construction as the case of
positive functionals, and they extend from operator systems by Arveson's
extension theorem.

:::{prf:definition} Completely positive map
:label: def-completely-positive

For a C*-algebra $A$, the algebra $M_n(A)$ of $n\times n$ matrices with
entries in $A$ is a C*-algebra ({prf:ref}`thm-matrices-cstar-algebra`). A linear map $u\colon A\to B$ between
C*-algebras is *positive* if $u(A_+)\subseteq B_+$, and
*completely positive* if for every $n$ the map
$u_n\colon M_n(A)\to M_n(B)$, $[a_{ij}]\mapsto[u(a_{ij})]$, is positive.
:::

:::{prf:example}
:label: ex-completely-positive

1. Every $*$-homomorphism is completely positive, and so is every map
   $a\mapsto V^*\pi(a)V$, where $\pi\colon A\to B(K)$ is a $*$-homomorphism and
   $V\colon H\to K$ is a bounded operator.
1. Every positive linear functional on a C*-algebra is completely positive.
1. Every positive linear map from a commutative C*-algebra into $B(H)$ is
   completely positive; more generally, a
   positive map between C*-algebras is completely positive if its domain is
   commutative, or if its range is a commutative unital C*-algebra.
:::

:::{prf:example}
:label: ex-transpose

Positive maps need not be completely positive: the transposition
$a\mapsto a^{\mathrm{t}}$ on $M_n$, $n>1$, is positive but not completely
positive.
:::

:::{prf:theorem} Stinespring's dilation theorem
:label: thm-stinespring

Let $A$ be a C*-algebra and $u\colon A\to B(H)$ a linear map. Then $u$ is
completely positive if and only if there are a Hilbert space $K$, a
$*$-homomorphism $\pi\colon A\to B(K)$ (unital if $A$ is unital), and a bounded
operator $V\colon H\to K$ such that
$$
u(a)=V^*\pi(a)V\quad\text{for all }a\in A.
$$
If $A$ is unital and $u(1)=1$, then $V$ is an isometry, and if $A$ is unital,
$\|u\|=\|u(1)\|$. Replacing $K$ by the closed span of
$\pi(A)VH$ gives a *minimal* dilation, which is unique up to unitary
equivalence.
:::

:::{prf:proof}
If $u$ is completely positive, $\langle\sum_ia_i\otimes x_i,
\sum_jb_j\otimes y_j\rangle=\sum_{i,j}\langle u(b_j^*a_i)x_i,y_j\rangle$
defines a positive semidefinite form on the algebraic tensor product
$A\otimes H$. Let $K$ be the Hilbert space obtained by dividing out the null
vectors and completing, and let $\pi(a)$ act by left multiplication on the
first factor. When $A$ is unital, $Vx=1\otimes x$ gives
$V^*\pi(a)V=u(a)$. When $A$ has no unit, one first extends $u$, with the
help of an approximate unit, to a completely positive map on
$\widetilde{A}$, and applies the unital case. The converse holds because the maps of the form
$V^*\pi(\cdot)V$ are completely positive
({prf:ref}`ex-completely-positive`).
:::

:::{prf:remark}
:label: rem-stinespring-gns

For a positive functional $u=f$, that is, $H=\mathbb{C}$, Stinespring's
theorem is the GNS construction ({prf:ref}`thm-gns`). The theorem is also a
noncommutative form of Naimark's dilation theorem for positive operator-valued
measures, which is the case of commutative $A$.
:::

:::{prf:theorem} Arveson's extension theorem
:label: thm-arveson-extension

Let $E$ be an operator system, that is, a self-adjoint subspace containing the
unit ({prf:ref}`def-operator-system`), in a unital C*-subalgebra $A$ of $B(K)$. Every completely positive map
$u\colon E\to B(H)$ satisfies $\|u\|=\|u(1)\|$ and extends to a completely
positive map $\hat u\colon A\to B(H)$ with $\|\hat u\|=\|u(1)\|$.
:::

% history

Naimark showed in 1943 that a measure whose values are positive operators on a Hilbert space is
the compression of a projection-valued measure on a larger space {cite:p}`Neumark1943`. In 1955
Stinespring rephrased this theorem for linear maps on a commutative C*-algebra, and asked
whether commutativity is needed (Section 1 of {cite}`Stinespring1955`). The answer led to the
completely positive maps of {prf:ref}`def-completely-positive`. Stinespring's short paper proves
{prf:ref}`thm-stinespring` for algebras with unit, observes that the positive functionals are
completely positive, which gives the construction of representations from states, and that the
positive maps on commutative C*-algebras are so too, which gives back Naimark's theorem
(Theorems 3 and 4 of {cite}`Stinespring1955`). It also has a positive map on $M_n$ that is not
completely positive, different from the transposition (Section 3 of {cite}`Stinespring1955`).

Arveson took up the subject in 1969, in a study of the subalgebras of C*-algebras that are not
self-adjoint. The extension theorem ({prf:ref}`thm-arveson-extension`) is the basic result of
the first chapter of that paper, where it is presented as a generalisation of Krein's extension
theorem for positive functionals, and proved for norm-closed self-adjoint subspaces that contain
the unit (Theorem 1.2.3 of {cite}`Arveson1969`). The paper also proves that every positive map
into a commutative C*-algebra is completely positive (Proposition 1.2.2 of {cite}`Arveson1969`).

The text follows Chapter 1 of Pisier's book {cite:p}`Pisier2020`, whose proof of Stinespring's
theorem includes the algebras without unit.

% formalisation-note

In Mathlib, completely positive maps are defined in
`Mathlib/Analysis/CStarAlgebra/CompletelyPositiveMap.lean` by Frédéric Dupuis.
{prf:ref}`thm-stinespring` is proved in Tau Ceti by the Tau Ceti contributors, in the folder
`TauCeti/Analysis/CStarAlgebra/Stinespring`, and the maps of {prf:ref}`ex-completely-positive` are
in the folder `CompletelyPositiveMap` next to it. {prf:ref}`thm-arveson-extension` was not found in
Mathlib or in Tau Ceti.
