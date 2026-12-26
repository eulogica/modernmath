(sec-hilbert-cstar-modules)=
# Hilbert C*-modules

A Hilbert C*-module is a module over a C*-algebra $B$ with an inner product that has its values in $B$. For $B=\mathbb{C}$ these are the
Hilbert spaces. The Cauchy–Schwarz inequality holds as an inequality between positive elements of $B$, and it gives a norm. But a closed
submodule need not have an orthogonal complement, and a bounded module map need not have an adjoint. The operators that have an adjoint
form a C*-algebra.

This page contains the following statements.

* {prf:ref}`def-hilbert-module`: inner product modules and Hilbert modules.
* {prf:ref}`thm-module-cauchy-schwarz`: the Cauchy–Schwarz inequality.
* {prf:ref}`prop-hilbert-module-norm`: the norm and its properties.
* {prf:ref}`ex-hilbert-modules`: Hilbert spaces, ideals, and functions.
* {prf:ref}`prop-hilbert-module-sums`: direct sums.
* {prf:ref}`ex-hilbert-module-complement`: a submodule without a complement.
* {prf:ref}`def-adjointable-operator`: adjointable operators.
* {prf:ref}`thm-adjointable-operators`: adjointable operators form a C*-algebra.
* {prf:ref}`prop-adjointable-positive`: positive operators, and an inequality in $B$.
* {prf:ref}`prop-module-functionals`: operators into the algebra.
* {prf:ref}`prop-module-compact-operators`: the compact operators of a Hilbert module.

Throughout, $B$ is a C*-algebra ({prf:ref}`def-cstar-algebra`), which need not have a unit. A right $B$-module is a complex vector
space $E$ with a bilinear map $(\xi,b)\mapsto\xi b$ from $E\times B$ to $E$ such that $(\xi b)c=\xi(bc)$. Inner products are linear in the
second variable, also those of Hilbert spaces on this page.

:::{prf:definition} Hilbert modules
:label: def-hilbert-module

An *inner product $B$-module* is a right $B$-module $E$ with a map $\langle\cdot,\cdot\rangle\colon E\times E\to B$ that is linear in
the second variable and satisfies $\langle\xi,\eta b\rangle=\langle\xi,\eta\rangle b$, $\langle\xi,\eta\rangle^*=\langle\eta,\xi\rangle$,
$\langle\xi,\xi\rangle\geq0$, and $\langle\xi,\xi\rangle=0$ only for $\xi=0$. Put $\|\xi\|=\|\langle\xi,\xi\rangle\|^{1/2}$. If $E$ is
complete with respect to $\|\cdot\|$, it is a *Hilbert $B$-module*. It is *full* if the inner products span a dense subspace of
$B$.
:::

It follows that the inner product is conjugate-linear in the first variable, and that
$\langle\xi b,\eta\rangle=b^*\langle\xi,\eta\rangle$. The function $\|\cdot\|$ is a norm on $E$, by
{prf:ref}`prop-hilbert-module-norm`.

:::{prf:theorem} Cauchy–Schwarz inequality
:label: thm-module-cauchy-schwarz

Let $E$ be an inner product $B$-module, and let $\xi,\eta\in E$. Then

$$
\langle\eta,\xi\rangle\langle\xi,\eta\rangle\leq\|\xi\|^2\,\langle\eta,\eta\rangle
$$

in $B$. Consequently $\|\langle\xi,\eta\rangle\|\leq\|\xi\|\,\|\eta\|$.
:::

:::{prf:proof}
We may assume $\xi\neq0$, and, after dividing $\xi$ by $\|\xi\|$, that $\|\xi\|=1$. For $b\in B$ we have
$b^*\langle\xi,\xi\rangle b\leq b^*b$ by {prf:ref}`cor-order-conjugation` in $\widetilde{B}$, because $\langle\xi,\xi\rangle\leq1$.
So

$$
0\leq\langle\xi b-\eta,\xi b-\eta\rangle\leq b^*b-\langle\eta,\xi\rangle b-b^*\langle\xi,\eta\rangle+\langle\eta,\eta\rangle.
$$

For $b=\langle\xi,\eta\rangle$ the right side is $\langle\eta,\eta\rangle-b^*b$, which is the first claim. If $0\leq c\leq d$ in $B$, then
$c\leq\|d\|1$, so $\|c\|\leq\|d\|$ by {prf:ref}`cor-functional-calculus`. So the second claim follows from the first and from
$\|b^*b\|=\|b\|^2$.
:::

:::{prf:proposition} The norm of an inner product module
:label: prop-hilbert-module-norm

Let $E$ be an inner product $B$-module.

1. The function $\|\cdot\|$ is a norm on $E$, and $\|\xi b\|\leq\|\xi\|\,\|b\|$ for $\xi\in E$ and $b\in B$.
1. We have $\|\xi\|=\sup\{\|\langle\xi,\eta\rangle\|:\eta\in E,\|\eta\|\leq1\}$ for $\xi\in E$.
1. The inner product is continuous on $E\times E$.
1. The operations and the inner product of $E$ extend by continuity to the completion of $E$, which is a Hilbert $B$-module.
1. If $(e_\lambda)$ is an approximate unit of $B$, then $\xi e_\lambda\to\xi$ for every $\xi\in E$. If $B$ has a unit $1$, then
   $\xi1=\xi$ for every $\xi\in E$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-module-cauchy-schwarz`,

$$
\|\xi+\eta\|^2\leq\|\xi\|^2+2\|\langle\xi,\eta\rangle\|+\|\eta\|^2\leq(\|\xi\|+\|\eta\|)^2.
$$

The other properties of a norm are clear. Finally $\|\xi b\|^2=\|b^*\langle\xi,\xi\rangle b\|\leq\|b\|^2\|\xi\|^2$.

(2) By {prf:ref}`thm-module-cauchy-schwarz` the supremum is at most $\|\xi\|$. If $\xi\neq0$, the value for $\eta=\|\xi\|^{-1}\xi$ is
$\|\xi\|$.

(3) By {prf:ref}`thm-module-cauchy-schwarz`,

$$
\|\langle\xi,\eta\rangle-\langle\xi',\eta'\rangle\|\leq\|\xi-\xi'\|\,\|\eta\|+\|\xi'\|\,\|\eta-\eta'\|.
$$

(4) By (1) and (3), the operations and the inner product are uniformly continuous on bounded sets, so they extend to the completion. The
identities of {prf:ref}`def-hilbert-module` hold for the extensions. We have $\langle\xi,\xi\rangle\geq0$ on the completion, because
the set of the positive elements of $B$ is closed. The extended norm is $\|\langle\xi,\xi\rangle\|^{1/2}$, so $\langle\xi,\xi\rangle=0$
only for $\xi=0$.

(5) Let $c=\langle\xi,\xi\rangle$. Then

$$
\|\xi-\xi e_\lambda\|^2=\|c-ce_\lambda-e_\lambda c+e_\lambda ce_\lambda\|\leq\|c-ce_\lambda\|+\|e_\lambda\|\,\|c-ce_\lambda\|,
$$

and this tends to $0$. If $B$ has a unit, the same computation with $1$ in the place of $e_\lambda$ gives $\xi1=\xi$.
:::

:::{prf:example} Hilbert modules
:label: ex-hilbert-modules

1. The Hilbert $\mathbb{C}$-modules are the Hilbert spaces, with inner products that are linear in the second variable.
1. The C*-algebra $B$ is a Hilbert $B$-module, with the product of $B$ and $\langle a,b\rangle=a^*b$. Its norm as a module is the norm
   of $B$, because $\|a^*a\|=\|a\|^2$. In the same way every closed right ideal of $B$ is a Hilbert $B$-module.
1. Let $X$ be a compact Hausdorff space, and $H$ a Hilbert space. The space $C(X,H)$ of the continuous functions $X\to H$ is a Hilbert
   $C(X)$-module, with $(\xi f)(x)=f(x)\xi(x)$ and $\langle\xi,\eta\rangle(x)=\langle\xi(x),\eta(x)\rangle$. Its norm is the supremum norm.
:::

:::{prf:proposition} Direct sums
:label: prop-hilbert-module-sums

1. Let $E_1,\dots,E_n$ be Hilbert $B$-modules. Their direct sum $E$ is a Hilbert $B$-module with the inner product
   $\langle\xi,\eta\rangle=\langle\xi_1,\eta_1\rangle+\dots+\langle\xi_n,\eta_n\rangle$. For $\xi\in E$ we have

   $$
   \max_j\|\xi_j\|\leq\|\xi\|\leq\Bigl(\sum_{j=1}^n\|\xi_j\|^2\Bigr)^{1/2}.
   $$

1. Let $E_1,E_2,\dots$ be Hilbert $B$-modules, and let $E$ be the set of the sequences $\xi=(\xi_j)$ with $\xi_j\in E_j$ for which the
   series $\sum_j\langle\xi_j,\xi_j\rangle$ converges in $B$. Then $E$ is a Hilbert $B$-module with the inner product
   $\langle\xi,\eta\rangle=\sum_j\langle\xi_j,\eta_j\rangle$.
:::

:::{prf:proof}
We use that $0\leq c\leq d$ in $B$ implies $\|c\|\leq\|d\|$.

(1) The conditions of {prf:ref}`def-hilbert-module` are clear, by {prf:ref}`cor-positive-cone`. Since
$0\leq\langle\xi_j,\xi_j\rangle\leq\langle\xi,\xi\rangle$, the first inequality holds, and the second one is the triangle inequality in
$B$. So the convergence in $E$ is the convergence of all components, and $E$ is complete.

(2) Let $\xi,\eta\in E$. By (1) and {prf:ref}`thm-module-cauchy-schwarz`, for $m\leq n$,

$$
\Bigl\|\sum_{j=m}^n\langle\xi_j,\eta_j\rangle\Bigr\|\leq
\Bigl\|\sum_{j=m}^n\langle\xi_j,\xi_j\rangle\Bigr\|^{1/2}\Bigl\|\sum_{j=m}^n\langle\eta_j,\eta_j\rangle\Bigr\|^{1/2}.
$$

So the series $\sum_j\langle\xi_j,\eta_j\rangle$ converges. It follows that $E$ is a vector space, and an inner product $B$-module. Let
$(\xi^{(k)})$ be a Cauchy sequence in $E$. For every $j$ the sequence $(\xi_j^{(k)})$ converges to some $\xi_j\in E_j$. Let
$\varepsilon>0$, and let $k_0$ be such that $\|\xi^{(k)}-\xi^{(l)}\|\leq\varepsilon$ for $k,l\geq k_0$. For a finite set $F$ of indices
and $\zeta\in\prod_jE_j$ let $\|\zeta\|_F=\|\sum_{j\in F}\langle\zeta_j,\zeta_j\rangle\|^{1/2}$. For $l\to\infty$ we get
$\|\xi^{(k)}-\xi\|_F\leq\varepsilon$ for all $F$ and all $k\geq k_0$. There is $m$ with $\|\xi^{(k_0)}\|_F\leq\varepsilon$ for all $F$
with $\min F\geq m$, so $\|\xi\|_F\leq2\varepsilon$ for these $F$. So the series $\sum_j\langle\xi_j,\xi_j\rangle$ converges, $\xi\in E$,
and $\|\xi^{(k)}-\xi\|\leq\varepsilon$ for $k\geq k_0$.
:::

For a Hilbert $B$-module $E$ we write $E^n$ for the direct sum of $n$ copies of $E$. In (2) the series of the norms
$\|\langle\xi_j,\xi_j\rangle\|$ need not converge. For example, let $B=c_0$ and $E_j=B$, and let $\xi_j$ be the sequence whose only
non-zero entry is $j^{-1/2}$ at the place $j$. Then $\sum_j\langle\xi_j,\xi_j\rangle$ converges to the sequence $(1/j)$, but the norms are
$1/j$.

:::{prf:example} A submodule without a complement
:label: ex-hilbert-module-complement

For a subset $F$ of an inner product module $E$ let $F^\perp$ be the set of all $\eta\in E$ with $\langle\xi,\eta\rangle=0$ for all
$\xi\in F$. Let $B=E=C([0,1])$ and $F=\{f\in E:f(0)=0\}$. Then $F$ is a closed submodule of $E$. If $g\in F^\perp$, then $\bar fg=0$ for
all $f\in F$, so $g(t)=0$ for $0<t\leq1$, and $g=0$. So $F^\perp=0$, and $E\neq F+F^\perp$.
:::

:::{prf:definition} Adjointable operator
:label: def-adjointable-operator

Let $E$ and $F$ be Hilbert $B$-modules. A map $t\colon E\to F$ is *adjointable* if there is a map $t^*\colon F\to E$ with

$$
\langle t\xi,\eta\rangle=\langle\xi,t^*\eta\rangle\quad\text{for all }\xi\in E,\ \eta\in F.
$$

The set of these maps is denoted by $\mathcal{L}(E,F)$, and $\mathcal{L}(E)=\mathcal{L}(E,E)$. The map $t^*$ is the *adjoint* of $t$.
It is unique, because $\langle\xi,\zeta\rangle=0$ for all $\xi\in E$ implies $\zeta=0$.
:::

:::{prf:theorem} The C*-algebra of the adjointable operators
:label: thm-adjointable-operators

Let $E$ and $F$ be Hilbert $B$-modules.

1. If $t\in\mathcal{L}(E,F)$, then $t$ is a bounded linear operator, $t(\xi b)=(t\xi)b$ for $\xi\in E$ and $b\in B$,
   $t^*\in\mathcal{L}(F,E)$ with $t^{**}=t$, and $\|t^*t\|=\|t\|^2=\|t^*\|^2$.
1. The space $\mathcal{L}(E)$ is a C*-algebra, with the composition of operators, the adjoint, and the operator norm. If $E\neq0$, its
   unit is the identity.
:::

:::{prf:proof}
(1) For $\xi,\xi'\in E$, $b\in B$, and $\eta\in F$ we have

$$
\langle\eta,t(\xi b+\xi')\rangle=\langle t^*\eta,\xi\rangle b+\langle t^*\eta,\xi'\rangle=\langle\eta,(t\xi)b+t\xi'\rangle.
$$

So $t(\xi b+\xi')=(t\xi)b+t\xi'$, and in the same way $t$ is linear. Let $\xi_n\to0$ in $E$ and $t\xi_n\to\zeta$ in $F$. Then
$\langle\zeta,\eta\rangle=\lim_n\langle t\xi_n,\eta\rangle=\lim_n\langle\xi_n,t^*\eta\rangle=0$ for all $\eta\in F$, so $\zeta=0$. So $t$
is bounded by {prf:ref}`thm-closed-graph`. By taking adjoints in {prf:ref}`def-adjointable-operator` we see that $t$ is an
adjoint of $t^*$. For $\|\xi\|\leq1$ we have

$$
\|t\xi\|^2=\|\langle\xi,t^*t\xi\rangle\|\leq\|t^*t\|\leq\|t^*\|\,\|t\|.
$$

So $\|t\|^2\leq\|t^*t\|\leq\|t^*\|\,\|t\|$. This gives $\|t\|\leq\|t^*\|$, and by symmetry $\|t\|=\|t^*\|$. So all these numbers are
equal.

(2) If $s,t\in\mathcal{L}(E)$, then $st$ has the adjoint $t^*s^*$, and $\lambda s+t$ has the adjoint $\bar\lambda s^*+t^*$. Let $(t_n)$ be
a sequence in $\mathcal{L}(E)$ that converges in norm to a bounded operator $t$. By (1), $(t_n^*)$ is a Cauchy sequence, so it converges
in norm to a bounded operator $s$, and $\langle t\xi,\eta\rangle=\langle\xi,s\eta\rangle$. So $t\in\mathcal{L}(E)$. This shows that
$\mathcal{L}(E)$ is a closed subalgebra of the Banach algebra of the bounded operators on $E$. The condition $\|t^*t\|=\|t\|^2$ is in (1).
:::

A bounded linear map $t$ with $t(\xi b)=(t\xi)b$ need not be adjointable. In {prf:ref}`ex-hilbert-module-complement` let
$i\colon F\to E$ be the inclusion. If $i$ had an adjoint, then $f=i^*(1)$ would be an element of $F$ with
$\bar gf=\langle g,f\rangle=\langle i(g),1\rangle=\bar g$ for all $g\in F$. So $f(t)=1$ for $0<t\leq1$ and $f(0)=0$, which is impossible.

:::{prf:proposition} Positive operators
:label: prop-adjointable-positive

Let $E$ and $F$ be Hilbert $B$-modules.

1. An operator $t\in\mathcal{L}(E)$ is a positive element of $\mathcal{L}(E)$ if and only if $\langle\xi,t\xi\rangle\geq0$ for all
   $\xi\in E$.
1. If $t\in\mathcal{L}(E,F)$, then $\langle t\xi,t\xi\rangle\leq\|t\|^2\langle\xi,\xi\rangle$ for all $\xi\in E$.
:::

:::{prf:proof}
(1) Let $t$ be positive, and let $s=t^{1/2}$. Then $\langle\xi,t\xi\rangle=\langle s\xi,s\xi\rangle\geq0$. Conversely let
$\langle\xi,t\xi\rangle\geq0$ for all $\xi$. We use that an operator $s\in\mathcal{L}(E)$ with $\langle\xi,s\xi\rangle=0$ for all
$\xi\in E$ is zero. This follows from the identity

$$
4\langle\eta,s\xi\rangle=\sum_{k=0}^3i^{-k}\langle\eta+i^k\xi,s(\eta+i^k\xi)\rangle.
$$

Since $\langle\xi,t\xi\rangle$ is self-adjoint, it is equal to $\langle t\xi,\xi\rangle=\langle\xi,t^*\xi\rangle$, and so $t=t^*$. Let
$t=t_+-t_-$ as in {prf:ref}`cor-positive-decomposition`. Then

$$
0\leq\langle t_-\xi,tt_-\xi\rangle=-\langle\xi,t_-^3\xi\rangle\leq0,
$$

because $t_-^3$ is positive. So $\langle\xi,t_-^3\xi\rangle=0$ for all $\xi$, hence $t_-^3=0$ and $t_-=0$.

(2) The element $\|t\|^21-t^*t$ of $\mathcal{L}(E)$ is positive, because $\|t^*t\|=\|t\|^2$. So the claim follows from (1).
:::

:::{prf:proposition} Operators into the algebra
:label: prop-module-functionals

Let $E$ be a Hilbert $B$-module. For $\xi\in E$ the map $\ell_\xi\colon E\to B$, $\ell_\xi(\eta)=\langle\xi,\eta\rangle$, is adjointable,
with $\ell_\xi^*(b)=\xi b$, and $\|\ell_\xi\|=\|\xi\|$. If $B$ has a unit, then every element of $\mathcal{L}(E,B)$ is $\ell_\xi$ for
exactly one $\xi\in E$.
:::

:::{prf:proof}
In $B$ we have $\langle\ell_\xi(\eta),b\rangle=\langle\xi,\eta\rangle^*b=\langle\eta,\xi b\rangle$, which gives the adjoint. The norm is
given by {prf:ref}`prop-hilbert-module-norm`(2). If $B$ has a unit and $t\in\mathcal{L}(E,B)$, let $\xi=t^*(1)$. Then
$\langle\xi,\eta\rangle=\langle1,t\eta\rangle=t\eta$ for all $\eta\in E$.
:::

:::{prf:proposition} Compact operators of a Hilbert module
:label: prop-module-compact-operators

Let $E$ be a Hilbert $B$-module. For $\xi,\eta\in E$ let $\theta_{\xi,\eta}(\zeta)=\xi\langle\eta,\zeta\rangle$ for $\zeta\in E$.

1. We have $\theta_{\xi,\eta}\in\mathcal{L}(E)$ and $\theta_{\xi,\eta}^*=\theta_{\eta,\xi}$. For $t\in\mathcal{L}(E)$ we have
   $t\theta_{\xi,\eta}=\theta_{t\xi,\eta}$ and $\theta_{\xi,\eta}t=\theta_{\xi,t^*\eta}$. So the closed linear span $\mathcal{K}(E)$ of the
   operators $\theta_{\xi,\eta}$ is an ideal of the C*-algebra $\mathcal{L}(E)$. Its elements are the *compact operators* of $E$.
1. For $E=B$, the map that sends $b\in B$ to the operator $L_b(c)=bc$ is a $*$-isomorphism of $B$ onto $\mathcal{K}(B)$. If $B$ has a
   unit, then $\mathcal{K}(B)=\mathcal{L}(B)$.
:::

:::{prf:proof}
(1) We have
$\langle\theta_{\xi,\eta}\zeta,\zeta'\rangle=\langle\eta,\zeta\rangle^*\langle\xi,\zeta'\rangle=\langle\zeta,\eta\langle\xi,\zeta'\rangle\rangle$,
which gives the adjoint. The next formulas follow from $t(\xi b)=(t\xi)b$ and $\langle\eta,t\zeta\rangle=\langle t^*\eta,\zeta\rangle$.
The last claim follows from them.

(2) The operator $L_b$ has the adjoint $L_{b^*}$, so $b\mapsto L_b$ is a $*$-homomorphism $B\to\mathcal{L}(B)$. It is injective, because
$L_b(b^*)=bb^*$. So it is isometric, and its image is closed ({prf:ref}`thm-homomorphisms`). Since $\theta_{a,c}=L_{ac^*}$, the image
contains $\mathcal{K}(B)$. The products $ac^*$ span a dense subspace of $B$, by {prf:ref}`thm-approximate-unit`, so the image is
$\mathcal{K}(B)$. If $B$ has a unit and $t\in\mathcal{L}(B)$, then $t(c)=t(1c)=t(1)c$, so $t=L_{t(1)}$.
:::

The elements of $\mathcal{K}(E)$ need not be compact as operators on the Banach space $E$. If $B$ has a unit, the identity of the Hilbert
module $B$ belongs to $\mathcal{K}(B)$, but it is a compact operator on the Banach space $B$ only if $B$ is finite-dimensional.

% history

Modules with an inner product in a C*-algebra were introduced by Kaplansky in 1953, for commutative algebras with unit
({cite}`Kaplansky1953Modules`, Chapter 1 of {cite}`Lance1995`). Paschke developed the theory for arbitrary C*-algebras in 1973
{cite:p}`Paschke1973`. The inequality of {prf:ref}`thm-module-cauchy-schwarz` is in that paper (Proposition 2.3 of {cite}`Paschke1973`).
According to Lance, much of this theory was found independently by Rieffel at about the same time (Chapter 1 of {cite}`Lance1995`). Rieffel
used the modules for the induced representations of C*-algebras {cite:p}`Rieffel1974Induced`, and Kasparov used them as the framework of the
bivariant K-theory (Chapter 1 of {cite}`Lance1995`). The text follows the first chapter of that book {cite:p}`Lance1995`. The basic theory is also
in the books of Raeburn and Williams (Chapter 2 of {cite}`RaeburnWilliams1998`) and of Blackadar (II.7.1 of {cite}`Blackadar2006`). Hilbert modules
are used for the study of the ideals of C*-algebras on [](#sec-homogeneous-algebras).

% formalisation-note

In Mathlib, Hilbert C*-modules are defined in `Mathlib/Analysis/CStarAlgebra/Module/Defs.lean` by Frédéric Dupuis, which contains
the Cauchy–Schwarz inequality and the properties of the norm. There the action of the algebra is written on the left, and
$\langle\xi,b\eta\rangle=b\langle\xi,\eta\rangle$. The module $B$, finite direct sums, and Hilbert spaces are in
`Mathlib/Analysis/CStarAlgebra/Module/Constructions.lean` by Jireh Loreaux. Most of the other results are formalised in Tau Ceti
by the Tau Ceti contributors, in the folder `TauCeti/Analysis/CStarAlgebra/Module`: adjointable operators are in
`Adjointable.lean`, the compact ones are in `Adjointable/Compact.lean` and `Adjointable/Self.lean`, completions are in
`Completion.lean`, full modules are in `Full.lean`, and {prf:ref}`ex-hilbert-module-complement` is in
`Complemented/Counterexample.lean`. {prf:ref}`prop-module-functionals` and infinite direct sums were not found in Mathlib or in
Tau Ceti.
