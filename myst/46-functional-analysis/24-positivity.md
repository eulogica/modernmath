(sec-positivity)=
# Positive elements and approximate units

The positive elements of a C*-algebra form a closed convex cone, which orders
the self-adjoint elements. That every element of the form $a^*a$ is positive
is the deepest of the elementary facts; it links the order with the
C*-identity. The order provides approximate units, which take the place of a
unit in algebras without one.

Throughout, $a\leq b$ means that $b-a$ is positive, for self-adjoint $a$ and
$b$.

:::{prf:corollary} Square roots
:label: cor-square-root

Every positive element $a$ of a C*-algebra has a unique positive square root
$a^{1/2}$.
:::

:::{prf:proof}
Let $f(t)=\sqrt t$ on $[0,\|a\|]\supseteq\sigma(a)$. Then $b=f(a)$ is
self-adjoint, $\sigma(b)=f(\sigma(a))\subseteq[0,\infty)$, and $b^2=a$ by
{prf:ref}`cor-functional-calculus`. If $c$ is another positive square
root of $a$, then $c=f(c^2)=f(a)=b$ by the same corollary.
:::

:::{prf:corollary}
:label: cor-positive-decomposition

Every self-adjoint element $a$ of a C*-algebra can be written as
$a=a_+-a_-$ with $a_+$ and $a_-$ positive and $a_+a_-=0$.
:::

:::{prf:proof}
Take $a_+=f(a)$ and $a_-=f(-a)$, where $f(t)=(t+|t|)/2$; then
$a_+-a_-=a$ and $a_+a_-=0$ by {prf:ref}`cor-functional-calculus`.
:::

:::{prf:lemma}
:label: lem-positivity-criteria

For a self-adjoint element $a$ of a unital C*-algebra the following are
equivalent.

1. $a\geq0$.
1. $a=b^2$ for some self-adjoint $b$.
1. $\|c1-a\|\leq c$ for all $c\geq\|a\|$.
1. $\|c1-a\|\leq c$ for some $c\geq\|a\|$.
:::

:::{prf:corollary}
:label: cor-positive-cone

If $a$ and $b$ are positive elements of a C*-algebra, then so is $a+b$. Hence $A_+$ is a convex cone.
:::

:::{prf:proof}
With $c=\|a\|$ and $d=\|b\|$, {prf:ref}`lem-positivity-criteria` gives
$\|(c+d)1-(a+b)\|\leq\|c1-a\|+\|d1-b\|\leq c+d$, and $c+d\geq\|a+b\|$.
:::

:::{prf:theorem}
:label: thm-astar-a-positive

For every element $a$ of a C*-algebra, $a^*a$ is positive.
:::

:::{prf:proof}
Write $a^*a=b_+-b_-$ as in {prf:ref}`cor-positive-decomposition`, let
$c=b_-^{1/2}$ and $t=ac$. Then $cb_+=0$, so $-t^*t=-c(b_+-b_-)c=b_-^2$ is
positive. If $t=x+iy$ with $x$, $y$ self-adjoint, then
$t^*t+tt^*=2(x^2+y^2)$ is positive by {prf:ref}`cor-positive-cone`, and
so is $tt^*=2(x^2+y^2)+(-t^*t)$. Since $\sigma(tt^*)\cup\{0\}=\sigma(t^*t)\cup\{0\}$,
both $t^*t$ and $-t^*t$ are positive, so $\sigma(t^*t)=\{0\}$ and
$b_-^2=-t^*t=0$ by {prf:ref}`prop-normal-norm`. Hence $b_-=0$.
:::

:::{prf:corollary}
:label: cor-order-conjugation

If $a\leq b$ are self-adjoint elements of a C*-algebra $A$ and $x\in A$, then
$x^*ax\leq x^*bx$.
:::

:::{prf:lemma}
:label: lem-inverse-order

If $0\leq a\leq b$ are invertible elements of a unital C*-algebra, then
$b^{-1}\leq a^{-1}$.
:::

:::{prf:remark}
:label: rem-squares-not-monotone

The map $t\mapsto t^2$ is not monotone: there are positive $2\times2$ matrices
$a\leq b$ with $a^2\not\leq b^2$, whereas $0\leq a\leq b$ implies
$a^{1/2}\leq b^{1/2}$.
:::

:::{prf:definition} Approximate unit
:label: def-approximate-unit

An *approximate unit* of a C*-algebra $A$ is an increasing net
$(e_\lambda)_{\lambda\in\Lambda}$ of positive elements of norm at most $1$
such that $\lim_\lambda\|e_\lambda a-a\|=\lim_\lambda\|ae_\lambda-a\|=0$ for
every $a\in A$.
:::

:::{prf:theorem}
:label: thm-approximate-unit

Every C*-algebra $A$ has an approximate unit; one may take the net of all
positive elements of norm less than $1$, ordered by the order of $A$. If $A$ is separable, there is an
approximate unit that is an increasing sequence.
:::

% history

The order of the self-adjoint operators is older than the abstract theory. The functions that
preserve the order of symmetric matrices, as the square root does and the square does not
({prf:ref}`rem-squares-not-monotone`), were characterised by Löwner in 1934, both for matrices
of a given size and for all sizes at once ({cite}`Loewner1934`; 1.3.12 of {cite}`Pedersen2018`).

In the paper of 1943 in which Gelfand and Neumark introduced the abstract algebras
{cite:p}`GelfandNeumark1943`, that $1+a^*a$ is invertible for every $a$ is an axiom. This is
another form of {prf:ref}`thm-astar-a-positive`. With its help they showed that sums of positive
elements are positive. They suspected that the axiom follows from the others, but left this
open, and in 1949 Kaplansky still listed it as a separate condition and called the algebras
without it B*-algebras, after Rickart {cite:p}`Kaplansky1949Normed`. The question was settled in
two steps. That a sum of positive elements is positive ({prf:ref}`cor-positive-cone`) was proved
without the axiom by Fukamiya in 1952 {cite:p}`Fukamiya1952` and independently by Kelley and
Vaught {cite:p}`KelleyVaught1953`. That $a^*a$ is then positive was observed by Kaplansky, whose
argument was not published by its author (II.3.1.4 of {cite}`Blackadar2006`). Davidson credits
the theorem to Fukamiya and to Kaplansky (Chapter I, Notes and Remarks of {cite}`Davidson1996`),
and Pedersen credits it to Kelley and Vaught (1.3.12 of {cite}`Pedersen2018`). The development
of the axioms is traced in the book of Doran and Belfi {cite:p}`DoranBelfi1986`.

Segal proved in 1947 that every C*-algebra of operators has an approximate unit, in order to
treat representations of algebras without a unit (Lemma 1.1 of {cite}`Segal1947`). Segal did not
require the net to be increasing, and neither does Blackadar (II.4.1.1 of
{cite}`Blackadar2006`). The approximate unit of {prf:ref}`thm-approximate-unit`, formed by all
positive elements of norm less than $1$, was found by Dixmier around 1968 (1.4.11 of
{cite}`Pedersen2018`). The text follows Section I.4 of Davidson's book.

% formalisation-note

In Mathlib, the results on positive elements are in the folder
`Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus`, in the files `Basic.lean` by Jireh
Loreaux and `Order.lean` by Frédéric Dupuis. The square root is in `Rpow/Basic.lean` by Dupuis, and
the positive and the negative part are in `PosPart/Basic.lean` by Loreaux, both in the folder
`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus`. Approximate units are in
`Mathlib/Analysis/CStarAlgebra/ApproximateUnit.lean` by Loreaux, with a filter in place of the net.
The increasing sequence for separable algebras is in Tau Ceti by the Tau Ceti contributors, in
`TauCeti/Analysis/CStarAlgebra/ApproximateUnit/StrictlyPositive.lean`.
