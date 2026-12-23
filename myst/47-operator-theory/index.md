---
description: "Operator theory: invertible operators, left and right inverses, the spectrum of an operator, Fredholm operators and their index, compact operators, and the Fredholm alternative."
---

(sec-about-operator-theory)=
# Operator theory

This area of [ModernMath](#sec-modernmath) is the area 47-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat bounded linear operators between
Banach spaces: invertibility and one-sided inverses, Fredholm operators and their index,
and compact operators with the Fredholm alternative. Permanent tags assigned in this area
begin with K.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/47-XX/) shows the area
with its sub-areas and subjects. *47Axx General theory of linear operators* treats
[invertible operators, left and right inverses, and the spectrum of an operator](#sec-invertible-operators),
and [Fredholm operators](#sec-fredholm-operators), with Atkinson's
theorem, the openness of the set of Fredholm operators, and the stability and additivity
of the index. *47Bxx Special classes of linear
operators* treats [compact operators](#sec-compact-operator-theory): the Riesz theory of
$\lambda I-K$, the Fredholm alternative, and the spectrum of a compact operator.

The area rests on the basic theory of Banach spaces in the area
[Functional analysis](#sec-about-functional-analysis):
[bounded operators and compact operators](#sec-normed-spaces),
[finite-dimensional spaces and Riesz's lemma](#sec-finite-dimension), and
[the open mapping theorem and complemented subspaces](#sec-baire-principles). The
[spectrum of an element of a Banach algebra](#sec-banach-algebras) is, for the algebra of
operators on a complex Banach space, the spectrum of an operator treated here, and the
[compact operators on a Hilbert space as a C\*-algebra](#sec-compact-operators) are treated
in their own entry.

**Conventions.** The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$,
and every statement of the area is asserted for both fields; the proofs
given here do not depend on the field. An *operator* is a bounded linear map,
$B(X,Y)$ is the space of operators from $X$ to $Y$ with the operator norm and
$B(X)=B(X,X)$ ({prf:ref}`def-operator-norm`), $B_X$ is the closed unit ball of $X$,
$I_X$ or $I$ is the identity of $X$, and $\ker T$ and $TX$ are the kernel and the range of
$T$. A *complement* of a closed subspace is as in
{prf:ref}`def-complemented-subspace`, and $X=V\oplus W$ means that $W$ is a
complement of $V$ in $X$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The theory of operators grew out of integral equations. Fredholm proved in 1903 for the integral
equation of the second kind an alternative like the one for finitely many linear equations
{cite:p}`Fredholm1903`, and Hilbert treated the equation in 1906 by means of quadratic forms in
infinitely many variables {cite:p}`Hilbert1906`. F. Riesz made the operators themselves the
object of study, on the space of square-summable sequences in 1913 {cite:p}`Riesz1913` and, for
the compact operators on the space of continuous functions, in 1916 {cite:p}`Riesz1916`.
Banach's work of 1922 to 1932 gave the theory its general setting of complete normed spaces
{cite:p}`Banach1922, Banach1932`.

The index comes from the singular integral equations that Fritz Noether treated in 1920
{cite:p}`NoetherF1920`. The general theory of Fredholm operators was formed around 1950, and
Atkinson's paper of 1951 is one of its sources {cite:p}`Atkinson1951`. The historical note in
Bourbaki's volume on spectral theory describes this development (Historical note, pp.
V.517–V.525 of {cite}`Bourbaki2023Spectral`), and the histories of the three entries give the
details.

The entries follow the books of Brezis {cite:p}`Brezis2011` and Davidson {cite:p}`Davidson2025`.
Brezis works with real scalars. Davidson allows both fields, and takes complex scalars for the
spectrum.

% formalisation-note

The statements of the area are linked to their formalisations in Mathlib and, where Mathlib does
not state them, in Tau Ceti.
