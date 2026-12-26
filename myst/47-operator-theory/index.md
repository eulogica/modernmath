---
description: "Operator theory: invertible operators and the spectrum, Fredholm operators and their index, compact operators and the Fredholm alternative, operators on Hilbert spaces and their adjoints, partially defined operators, operator monotone functions, singular values and operator ideals, and semigroups of operators."
---

(sec-about-operator-theory)=
# Operator theory

This area of [ModernMath](#sec-modernmath) is the area 47-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat bounded linear operators between
Banach spaces: invertibility and one-sided inverses, Fredholm operators and their index,
and compact operators with the Fredholm alternative; and operators on Hilbert spaces: the
adjoint, self-adjoint, normal, unitary, and positive operators, projections, the spectral
theorem in finite dimension and the mean ergodic theorem, and partially defined operators
with their adjoints and closures. One page treats the functions that preserve the order
of self-adjoint operators. Five pages treat singular values and ideals of operators, among them
the Hilbert–Schmidt operators and the trace class. The pages on one-parameter semigroups and groups of operators treat
their generators and the differential equations that they solve. Permanent tags assigned in this area
begin with K.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the [tree of ModernMath](https://modernmath.com/msc/47-XX/) shows the area with
its sub-areas and subjects. *47Axx General theory of linear operators* treats
[invertible operators, left and right inverses, and the spectrum of an operator](#sec-invertible-operators),
and [Fredholm operators](#sec-fredholm-operators), with Atkinson's
theorem, the openness of the set of Fredholm operators, and the stability and additivity
of the index. It also treats [tensor products of operators](#sec-tensor-products-operators) and
[operator monotone and operator convex functions](#sec-operator-monotone-functions), among them the
powers and the logarithm. *47Bxx Special classes of linear
operators* treats [compact operators](#sec-compact-operator-theory): the Riesz theory of
$\lambda I-K$, the Fredholm alternative, and the spectrum of a compact operator;
[bounded operators on Hilbert spaces, from the adjoint to the spectral theorem in finite
dimension and the mean ergodic theorem](#sec-hilbert-space-operators); and
[partially defined operators on Hilbert spaces, their adjoints and closures](#sec-unbounded-operators).
It also treats singular values and ideals of operators:
[approximation numbers, the Schmidt decomposition, and Ky Fan norms](#sec-approximation-numbers);
[Hilbert–Schmidt operators and integral operators with square-integrable kernels](#sec-hilbert-schmidt-operators);
[trace-class operators and the trace](#sec-trace-class-operators);
[Schatten classes, symmetric gauge functions, and the Dixmier trace](#sec-schatten-classes); and
[nuclear operators, absolutely summing operators, and $s$-numbers for Banach spaces](#sec-operator-ideals-banach-spaces).
*47Dxx Groups and semigroups of linear operators, their generalizations and applications* treats
[strongly continuous semigroups of bounded operators on a Banach space](#sec-strongly-continuous-semigroups),
[their generators and resolvents](#sec-semigroup-generators),
[the Hille–Yosida and Lumer–Phillips theorems on the generation of semigroups](#sec-generation-of-semigroups),
[the differential equation $u'=Au$ and its approximation](#sec-abstract-cauchy-problem), and
[one-parameter groups with Stone's theorem](#sec-one-parameter-operator-groups).

The area rests on the basic theory of Banach spaces in the area
[Functional analysis](#sec-about-functional-analysis):
[bounded operators and compact operators](#sec-normed-spaces),
[finite-dimensional spaces and Riesz's lemma](#sec-finite-dimension), and
[the open mapping theorem and complemented subspaces](#sec-baire-principles). The
[spectrum of an element of a Banach algebra](#sec-banach-algebras) is, for the algebra of
operators on a complex Banach space, the spectrum of an operator treated here, and the
[compact operators on a Hilbert space as a C\*-algebra](#sec-compact-operators) are treated
on their own page. The pages on operators on Hilbert spaces rest on
[](#sec-hilbert-spaces); the algebra $B(H)$ of bounded operators on a complex Hilbert space
is the first example of a [C\*-algebra](#sec-cstar-algebras), and the spectral theory of
normal operators is continued there by the
[continuous functional calculus](#sec-commutative) and the
[spectral theorem](#sec-spectral-theorem).

**Conventions.** The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$,
and every statement of the area is asserted for both fields unless it says otherwise; the proofs
given here do not depend on the field. Only the page on
[operator monotone functions](#sec-operator-monotone-functions), which is written for elements of
C\*-algebras, uses complex scalars throughout. An *operator* is a bounded linear map,
$B(X,Y)$ is the space of operators from $X$ to $Y$ with the operator norm and
$B(X)=B(X,X)$ ({prf:ref}`def-operator-norm`), $B_X$ is the closed unit ball of $X$,
$I_X$ or $I$ is the identity of $X$, and $\ker T$ and $TX$ are the kernel and the range of
$T$. A *complement* of a closed subspace is as in
{prf:ref}`def-complemented-subspace`, and $X=V\oplus W$ means that $W$ is a
complement of $V$ in $X$. The inner product $\langle\cdot,\cdot\rangle$ of an inner
product space is linear in the first variable and conjugate linear in the second
({prf:ref}`def-hilbert-space`).
A *partially defined* operator from $H$ to $K$ is a linear map from a subspace of $H$,
its domain, to $K$.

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
V.517–V.525 of {cite}`Bourbaki2023Spectral`).

Von Neumann's paper of 1929 on operators on an abstract Hilbert space treats bounded and
unbounded operators, their adjoints, projections, and the spectral theory of self-adjoint
operators {cite:p}`vonNeumann1929Operators`. Two papers of von Neumann of 1932 study adjoints by
means of graphs {cite:p}`vonNeumann1932Adjungierte` and prove a mean ergodic theorem for
one-parameter groups of unitary operators {cite:p}`vonNeumann1932Ergodic`, and Stone's book of
the same year gives a systematic exposition of the theory {cite:p}`Stone1932`. Yosida's
paper of 1948 characterises the generators of the strongly continuous semigroups of contractions on a
Banach space {cite:p}`Yosida1948`. The histories of the pages give the details.

The pages follow the books of Brezis {cite:p}`Brezis2011` and Davidson {cite:p}`Davidson2025`.
Brezis works with real scalars. Davidson allows both fields, and takes complex scalars for the
spectrum. The pages on operators on Hilbert spaces also follow the books of Rudin
{cite:p}`Rudin1991`, Weidmann {cite:p}`Weidmann1980`, Schmüdgen {cite:p}`Schmudgen2012`, and, in
finite dimension, Axler {cite:p}`Axler2015`.

% formalisation-note

The statements of the area are linked to their formalisations in Mathlib and, where Mathlib does
not state them, in Tau Ceti.
