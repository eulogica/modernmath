---
description: "Operator theory: invertible operators and the spectrum, Fredholm operators and their index, compact operators and the Fredholm alternative, operators on Hilbert spaces and their adjoints, and partially defined operators."
---

(sec-about-operator-theory)=
# Operator theory

This area of [ModernMath](#sec-modernmath) is the area 47-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat bounded linear operators between
Banach spaces: invertibility and one-sided inverses, Fredholm operators and their index,
and compact operators with the Fredholm alternative; and operators on Hilbert spaces: the
adjoint, self-adjoint, normal, unitary and positive operators, projections, the spectral
theorem in finite dimension and the mean ergodic theorem, and partially defined operators
with their adjoints and closures. Permanent tags assigned in this area
begin with K.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/47-XX/) shows the area
with its sub-areas and subjects. *47Axx General theory of linear operators* treats
[invertible operators, left and right inverses and the spectrum of an operator](#sec-invertible-operators),
and [Fredholm operators](#sec-fredholm-operators), with Atkinson's
theorem, the openness of the set of Fredholm operators and the stability and additivity
of the index. *47Bxx Special classes of linear
operators* treats [compact operators](#sec-compact-operator-theory): the Riesz theory of
$\lambda I-K$, the Fredholm alternative and the spectrum of a compact operator;
[bounded operators on Hilbert spaces, from the adjoint to the spectral theorem in finite
dimension and the mean ergodic theorem](#sec-hilbert-space-operators); and
[partially defined operators on Hilbert spaces, their adjoints and closures](#sec-unbounded-operators).

The area rests on the basic theory of Banach spaces in the area
[Functional analysis](#sec-about-functional-analysis):
[bounded operators and compact operators](#sec-normed-spaces),
[finite-dimensional spaces and Riesz's lemma](#sec-finite-dimension), and
[the open mapping theorem and complemented subspaces](#sec-baire-principles). The
[spectrum of an element of a Banach algebra](#sec-banach-algebras) is, for the algebra of
operators on a complex Banach space, the spectrum of an operator treated here, and the
[compact operators on a Hilbert space as a C\*-algebra](#sec-compact-operators) are treated
in their own entry. The entries on operators on Hilbert spaces rest on
[](#sec-hilbert-spaces); the algebra $B(H)$ of bounded operators on a complex Hilbert space
is the first example of a [C\*-algebra](#sec-cstar-algebras), and the spectral theory of
normal operators is continued there by the
[continuous functional calculus](#sec-commutative) and the
[spectral theorem](#sec-spectral-theorem). The statements of the area are linked to their formalisations in
Mathlib and, where Mathlib does not state them, in Tau Ceti.

**Conventions.** The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$,
and every statement of the area is asserted for both fields, also when its only source
treats one of them: Brezis ({cite}`Brezis2011`) works over $\mathbb{R}$ and Davidson
({cite}`Davidson2025`) over $\mathbb{F}$, with complex scalars for the spectrum, and the proofs
given here do not depend on the field. An *operator* is a bounded linear map,
$B(X,Y)$ is the space of operators from $X$ to $Y$ with the operator norm and
$B(X)=B(X,X)$ ({prf:ref}`def-operator-norm`), $B_X$ is the closed unit ball of $X$,
$I_X$ or $I$ is the identity of $X$, and $\ker T$ and $TX$ are the kernel and the range of
$T$. A *complement* of a closed subspace is as in
{prf:ref}`def-complemented-subspace`, and $X=V\oplus W$ means that $W$ is a
complement of $V$ in $X$. The inner product $\langle\cdot,\cdot\rangle$ of an inner
product space is linear in the first variable and conjugate linear in the second
({prf:ref}`def-hilbert-space`); Mathlib's inner product is linear in the second
variable, so that its $\langle x,y\rangle$ is the $\langle y,x\rangle$ of these entries.
A *partially defined* operator from $H$ to $K$ is a linear map from a subspace of $H$,
its domain, to $K$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
