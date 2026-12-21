---
description: "A finite von Neumann algebra carries a unique centre-valued trace, and Dixmier's approximation theorem gives one construction of it. Semifinite algebras carry faithful normal semifinite traces."
---

(sec-traces-von-neumann)=
# Traces on von Neumann algebras

A finite von Neumann algebra carries a unique centre-valued trace, a normal
conditional expectation onto the centre that is tracial; on a factor of
type II$_1$ it is a unique normal tracial state, which realises the dimension
function of {prf:ref}`thm-dimension-function`. Dixmier's approximation
theorem, that the norm-closed convex hull of the unitary orbit of an element
meets the centre, gives one construction of it. Semifinite algebras carry
faithful normal semifinite traces.

:::{prf:definition} Traces
:label: def-vn-trace

A *trace* on a C*-algebra $A$ is a function
$\tau\colon A_+\to[0,\infty]$ that is additive, positively homogeneous, and
satisfies $\tau(x^*x)=\tau(xx^*)$ for all $x\in A$; a *tracial state* is a
state that is a trace (II.6.7.1 and II.6.8.1 of {cite}`Blackadar2006`). A trace
$\tau$ on a von Neumann algebra $M$ is *faithful* if $\tau(x)=0$ implies
$x=0$, *normal* if $\tau(\sup_ix_i)=\sup_i\tau(x_i)$ for bounded increasing
nets in $M_+$, and *semifinite* if, for every $x\in M_+$, $\tau(x)$ is the
supremum of $\tau(y)$ over the $y\in M_+$ with $y\leq x$ and $\tau(y)<\infty$
(I.6.1, Definition 1 of {cite}`Dixmier1981`). Dixmier asks instead of the trace
property that $\tau(uxu^*)=\tau(x)$ for every unitary $u$ of $M$
(I.6.1, Definition 1 of {cite}`Dixmier1981`). A
*centre-valued trace* on a von Neumann algebra $M$ with centre $Z$ is a
conditional expectation $\theta$ of $M$ onto $Z$ such that
$\theta(xy)=\theta(yx)$ for all $x,y\in M$ (III.2.5.1 of {cite}`Blackadar2006`).
:::

:::{prf:proposition}
:label: prop-centre-valued-trace-finite

A von Neumann algebra with a centre-valued trace is finite, and the
centre-valued trace is faithful (III.2.5.6 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} The centre-valued trace
:label: thm-centre-valued-trace

Let $M$ be a finite von Neumann algebra with centre $Z$. Then $M$ has a unique
centre-valued trace $\theta$, and (III.2.5.7 of {cite}`Blackadar2006`; III.4.4, Theorem 3 of {cite}`Dixmier1981`):

1. $\theta$ is normal, hence $\sigma$-weakly continuous, and faithful;
1. for every $x\in M$, $\theta(x)$ is the unique element of $Z$ in the
   norm-closed convex hull of $\{uxu^*:u\text{ unitary in }M\}$;
1. every tracial state on $M$ has the form $f\circ\theta$ for a state $f$ on
   $Z$, that is, every state on $Z$ extends uniquely to a tracial state on $M$.

In particular a factor of type II$_1$ has a unique tracial state, which is
normal and faithful; Dixmier calls it the canonical trace of the finite
factor (III.4.4, Definition 2 of {cite}`Dixmier1981`). Blackadar credits the first
existence proof, for factors, to Murray and von Neumann, and the first proof in
the general case, which also gives the second property, to Dixmier
(III.2.5.11 and III.2.5.12 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Dixmier's approximation theorem
:label: thm-dixmier-approximation

Let $M$ be a von Neumann algebra with centre $Z$. For every $x\in M$, the
norm-closed convex hull $K_x$ of $\{uxu^*:u\text{ unitary in }M\}$ meets $Z$
(III.5.1, Theorem 1 of {cite}`Dixmier1981`; III.2.5.18 of {cite}`Blackadar2006`; Theorem 2.1.16 of {cite}`Sakai1971`). If $M$ is finite, $K_x\cap Z$ consists of
the single point $\theta(x)$, and every norm-continuous linear map
$\psi\colon M\to Z$ with $\psi(xy)=\psi(yx)$ and $\psi(z)=z$ for $z\in Z$ is
the centre-valued trace (III.5.1, Corollary of Theorem 1 of {cite}`Dixmier1981`; III.2.5.19 of {cite}`Blackadar2006`).
:::

:::{prf:proof}

The main step: if $x=x^*$ and $\|x\|=1$, let $p$ be the support projection of
$x_+$ and, by {prf:ref}`thm-comparison-theorem`, $z$ a central projection
with $pz\precsim(1-p)z$ and $(1-p)(1-z)\precsim p(1-z)$. With partial
isometries $v$, $w$ such that $v^*v=pz$, $vv^*\leq(1-p)z$,
$w^*w=(1-p)(1-z)$ and $ww^*\leq p(1-z)$, the element
$u=v+v^*+w+w^*+((1-p)z-vv^*)+(p(1-z)-ww^*)$ is unitary, and with
$y=(1-2z)/4\in Z$ one has $\|\tfrac12(x+uxu^*)-y\|\leq\tfrac34\|x\|$.
Iterating the construction gives elements of $K_x$ converging in norm to an
element of $Z$ (proof of III.2.5.18 of {cite}`Blackadar2006`; III.5.1, Lemmas 1–3 of {cite}`Dixmier1981`).
:::

:::{prf:corollary}
:label: cor-semifinite-traces

Every semifinite von Neumann algebra has a faithful normal semifinite trace;
every finite von Neumann algebra has a separating family of normal tracial
states; and every countably decomposable finite von Neumann algebra, in
particular every factor of type II$_1$, has a faithful normal tracial state
(III.2.5.8 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Types of tensor products
:label: thm-tensor-types

Let $M$ and $N$ be von Neumann algebras of pure type. Then
$M\mathbin{\bar\otimes}N$ is finite, semifinite or of type I if and only if
both $M$ and $N$ are; it is of type II$_1$ if and only if both are finite and
one is of type II$_1$; it is of type II$_\infty$ if and only if both are
semifinite, one is of type II and not both are finite; and it is of type III
if and only if $M$ or $N$ is of type III (III.2.5.27 of {cite}`Blackadar2006`).
:::
