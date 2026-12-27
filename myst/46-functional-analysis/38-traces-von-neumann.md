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
state that is a trace. A trace
$\tau$ on a von Neumann algebra $M$ is *faithful* if $\tau(x)=0$ implies
$x=0$, *normal* if $\tau(\sup_ix_i)=\sup_i\tau(x_i)$ for bounded increasing
nets in $M_+$, and *semifinite* if, for every $x\in M_+$, $\tau(x)$ is the
supremum of $\tau(y)$ over the $y\in M_+$ with $y\leq x$ and $\tau(y)<\infty$. The trace
property is often replaced by the condition that $\tau(uxu^*)=\tau(x)$ for every unitary $u$ of $M$. A
*centre-valued trace* on a von Neumann algebra $M$ with centre $Z$ is a
conditional expectation $\theta$ of $M$ onto $Z$ such that
$\theta(xy)=\theta(yx)$ for all $x,y\in M$.
:::

:::{prf:proposition}
:label: prop-centre-valued-trace-finite

A von Neumann algebra with a centre-valued trace is finite, and the
centre-valued trace is faithful.
:::

:::{prf:theorem} The centre-valued trace
:label: thm-centre-valued-trace

Let $M$ be a finite von Neumann algebra with centre $Z$. Then $M$ has a unique
centre-valued trace $\theta$, and it has the following properties:

1. $\theta$ is normal, hence $\sigma$-weakly continuous, and faithful;
1. for every $x\in M$, $\theta(x)$ is the unique element of $Z$ in the
   norm-closed convex hull of $\{uxu^*:u\text{ unitary in }M\}$;
1. every tracial state on $M$ has the form $f\circ\theta$ for a state $f$ on
   $Z$, that is, every state on $Z$ extends uniquely to a tracial state on $M$.

In particular a factor of type II$_1$ has a unique tracial state, which is
normal and faithful; it is also called the canonical trace of the finite
factor.
:::

:::{prf:theorem} Dixmier's approximation theorem
:label: thm-dixmier-approximation

Let $M$ be a von Neumann algebra with centre $Z$. For every $x\in M$, the
norm-closed convex hull $K_x$ of $\{uxu^*:u\text{ unitary in }M\}$ meets $Z$. If $M$ is finite, $K_x\cap Z$ consists of
the single point $\theta(x)$, and every norm-continuous linear map
$\psi\colon M\to Z$ with $\psi(xy)=\psi(yx)$ and $\psi(z)=z$ for $z\in Z$ is
the centre-valued trace.
:::

:::{prf:proof}

The main step: if $x=x^*$ and $\|x\|=1$, let $p$ be the support projection of
$x_+$ and, by {prf:ref}`thm-comparison-theorem`, $z$ a central projection
with $pz\precsim(1-p)z$ and $(1-p)(1-z)\precsim p(1-z)$. With partial
isometries $v$, $w$ such that $v^*v=pz$, $vv^*\leq(1-p)z$,
$w^*w=(1-p)(1-z)$, and $ww^*\leq p(1-z)$, the element
$u=v+v^*+w+w^*+((1-p)z-vv^*)+(p(1-z)-ww^*)$ is unitary, and with
$y=(1-2z)/4\in Z$ one has $\|\tfrac12(x+uxu^*)-y\|\leq\tfrac34\|x\|$.
Iterating the construction gives elements of $K_x$ converging in norm to an
element of $Z$.
:::

:::{prf:corollary}
:label: cor-semifinite-traces

Every semifinite von Neumann algebra has a faithful normal semifinite trace;
every finite von Neumann algebra has a separating family of normal tracial
states; and every countably decomposable finite von Neumann algebra, in
particular every factor of type II$_1$, has a faithful normal tracial state.
:::

:::{prf:theorem} Types of tensor products
:label: thm-tensor-types

Let $M$ and $N$ be von Neumann algebras of pure type. Then
$M\mathbin{\bar\otimes}N$ is finite, semifinite, or of type I if and only if
both $M$ and $N$ are; it is of type II$_1$ if and only if both are finite and
one is of type II$_1$; it is of type II$_\infty$ if and only if both are
semifinite, one is of type II, and not both are finite; and it is of type III
if and only if $M$ or $N$ is of type III.
:::

% history

Murray and von Neumann defined the trace of a factor of type II$_1$ in 1936, starting from the
dimension of projections. They proved that a factor has such a function exactly when it is of
type II$_1$ or a matrix algebra (Theorem XIV of {cite}`MurrayvonNeumann1936`). That the trace is
additive on operators that do not commute was left open there. It is the first result of their
second paper, of 1937, which represents the trace as a finite sum of vector functionals
{cite:p}`MurrayvonNeumann1937`.

Dixmier extended the trace in 1949 to all finite von Neumann algebras, without separability
{cite:p}`Dixmier1949`. The model was the mean of a function on a compact group, which is a limit
of convex combinations of translates. In the same way the trace of $x$ is obtained directly from
the convex combinations of the operators $uxu^*$, and it is an element of the centre. The
approximation theorem, which holds in every von Neumann algebra, and the second property in
{prf:ref}`thm-centre-valued-trace` come from this paper; the approximation theorem was new even
for factors. Kadison gave simpler proofs of the existence of the trace in 1955 and 1961
({cite}`Kadison1955Trace, Kadison1961Trace`; III.2.5.13 of {cite}`Blackadar2006`).

Traces with infinite values also go back to Murray and von Neumann (5.2.9 of
{cite}`Pedersen2018`). Dixmier's book defines a trace by invariance under unitary operators, and
takes the trace, not the finite projections, as the basic notion of the theory (I.6.1 of
{cite}`Dixmier1981`; 5.4.14 of {cite}`Pedersen2018`). The last case in
{prf:ref}`thm-tensor-types`, that a tensor product with an algebra of type III is of type III,
was a question of Dixmier and was settled by Sakai in 1957 {cite:p}`Sakai1957`. The text follows
Blackadar's book, and for the approximation theorem also those of Dixmier and Sakai
{cite:p}`Blackadar2006, Dixmier1981, Sakai1971`.

% formalisation-note

Normal traces are defined in Tau Ceti by the Tau Ceti contributors, in
`TauCeti/Analysis/VonNeumannAlgebra/Trace.lean`, and tracial states are in
`TauCeti/Analysis/CStarAlgebra/State/Tracial.lean`. The file
`TauCeti/Analysis/VonNeumannAlgebra/Finite.lean` shows that an algebra with a faithful trace is
finite. The centre-valued trace of a finite von Neumann algebra and the theorem of Dixmier were not
found in Mathlib or in Tau Ceti.
