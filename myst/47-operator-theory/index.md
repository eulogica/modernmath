---
description: "Operators on Hilbert spaces: adjoints, self-adjoint, normal, positive and unitary operators, and partially defined operators with their adjoints and closures."
---

(sec-about-operator-theory)=
# Operator theory

This area of [ModernMath](#sec-modernmath) is the area 47-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat operators on Hilbert spaces:
the adjoint of a bounded operator; self-adjoint, normal, unitary and positive
operators, projections and the absolute value of an operator; eigenvalues, the
spectral theorem and singular values in finite dimension; the weak operator
topology and the mean ergodic theorem; and partially defined operators with their
adjoints and closures. Permanent tags assigned
in this area begin with K; items that already had a tag keep it.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/47-XX/) shows the area
with its sub-areas and subjects. *47Bxx Special classes of linear operators*
treats [bounded operators on Hilbert spaces, from the adjoint to the spectral
theorem in finite dimension and the mean ergodic theorem](#sec-hilbert-space-operators),
and [partially defined operators on Hilbert spaces, their adjoints and closures](#sec-unbounded-operators).

The entries of this area rest on the entries on Banach spaces and Hilbert spaces in
the area [Functional analysis](#sec-about-functional-analysis), above all
on [](#sec-hilbert-spaces). The algebra $B(H)$ of bounded operators on a
Hilbert space is the first example of a [C\*-algebra](#sec-cstar-algebras),
and the spectral theory of normal operators is continued there by the
[continuous functional calculus](#sec-commutative) and the
[spectral theorem](#sec-spectral-theorem).

**Conventions.** The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$,
and the conventions of the area [Functional analysis](#sec-about-functional-analysis) hold:
an *operator* is a bounded linear
map, $B(X,Y)$ is the space of operators from $X$ to $Y$ and $B(X)=B(X,X)$. The inner
product $\langle\cdot,\cdot\rangle$ of an inner product space is linear in the first
variable and conjugate linear in the second ({prf:ref}`def-hilbert-space`); Mathlib's
inner product is linear in the second variable, so that its $\langle x,y\rangle$ is the
$\langle y,x\rangle$ of these entries. A *partially defined* operator from $H$ to
$K$ is a linear map from a subspace of $H$, its domain, to $K$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
