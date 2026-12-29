---
description: "Operator theory: invertible operators and the spectrum, Fredholm operators and their index, compact operators and the Fredholm alternative, operators on Hilbert spaces and their adjoints, partially defined operators, operator monotone functions, singular values and operator ideals, and semigroups of operators."
---

(sec-about-operator-theory)=
# Operator theory

This area of [ModernMath](#sec-modernmath) is the area 47-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/47-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with K.

* [47Axx General theory of linear operators](https://modernmath.com/msc/47Axx/):
  invertible operators and one-sided inverses, Fredholm operators and their index,
  tensor products of operators on Hilbert spaces, operator monotone functions, the
  parts of the spectrum, and the holomorphic functional calculus.
* [47Bxx Special classes of linear operators](https://modernmath.com/msc/47Bxx/):
  operators on Hilbert spaces, compact operators with the Fredholm alternative,
  approximation numbers, Hilbert–Schmidt operators, trace-class operators, Schatten
  classes, operator ideals on Banach spaces, unbounded operators, the spectral theorem
  for unbounded self-adjoint operators, and self-adjoint extensions.
* [47Cxx Individual linear operators as elements of algebraic systems](https://modernmath.com/msc/47Cxx/):
  linear operators as elements of algebras, of algebras with involution, and of
  C\*-algebras and von Neumann algebras.
* [47Dxx Groups and semigroups of linear operators, their generalizations and applications](https://modernmath.com/msc/47Dxx/):
  strongly continuous semigroups, their generators, generation theorems, the abstract
  Cauchy problem, and one-parameter groups of operators.
* [47Exx Ordinary differential operators](https://modernmath.com/msc/47Exx/): ordinary
  differential operators and functional-differential operators.
* [47Fxx Partial differential operators](https://modernmath.com/msc/47Fxx/): partial
  differential operators, elliptic operators, and their generalizations.
* [47Gxx Integral, integro-differential, and pseudodifferential operators](https://modernmath.com/msc/47Gxx/):
  integral, integro-differential, pseudodifferential, and potential operators.
* [47Hxx Nonlinear operators and their properties](https://modernmath.com/msc/47Hxx/):
  superposition operators between Lebesgue and Sobolev spaces with their integral
  functionals. The sub-area is also for set-valued, monotone, and accretive operators,
  nonexpansive mappings, fixed-point theorems, degree theory, semigroups of nonlinear
  operators, and nonlinear ergodic theorems.
* [47Jxx Equations and inequalities involving nonlinear operators](https://modernmath.com/msc/47Jxx/):
  inverse and implicit function theorems, nonlinear spectral theory, bifurcation,
  variational inequalities, iterative methods, and evolution equations.
* [47Lxx Linear spaces and algebras of operators](https://modernmath.com/msc/47Lxx/):
  operator ideals, operator spaces, abstract and nonselfadjoint operator algebras, nest
  algebras, dual algebras, and crossed products.
* [47Nxx Miscellaneous applications of operator theory](https://modernmath.com/msc/47Nxx/):
  applications of operator theory in optimization, differential equations, probability
  theory, numerical analysis, the physical and life sciences, and systems theory.
* [47Sxx Other (nonclassical) types of operator theory](https://modernmath.com/msc/47Sxx/):
  quaternionic, non-Archimedean, nonstandard, constructive, and fuzzy operator theory.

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
