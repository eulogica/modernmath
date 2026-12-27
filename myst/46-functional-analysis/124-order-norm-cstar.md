(sec-order-norm-cstar)=
# Order, norm, and spectrum in C*-algebras

The self-adjoint elements of a C*-algebra carry a norm and an order. By the continuous functional calculus, both can be read from the
spectrum. Hence the norm of a self-adjoint element is determined by the order and the unit, and inequalities between positive elements
give inequalities between their norms. This page collects these rules. It also describes the invertible elements among the positive ones.

This page contains the following statements.

* {prf:ref}`prop-functional-calculus-order`: inequalities between functions of one element.
* {prf:ref}`cor-spectral-bounds`: bounds for the spectrum and the norm.
* {prf:ref}`prop-order-norm`: inequalities for the norm.
* {prf:ref}`prop-positive-cone-closed`: the order is closed.
* {prf:ref}`prop-product-positive`: products of positive elements.
* {prf:ref}`thm-positive-invertible`: positive invertible elements.
* {prf:ref}`lem-conjugation-square-root`: comparison with an invertible element.
* {prf:ref}`prop-powers-contraction`: powers with different exponents.

Throughout, $A$ is a C*-algebra ({prf:ref}`def-cstar-algebra`), and $\widetilde{A}$ is its unitisation
({prf:ref}`prop-unitisation`), with $\widetilde{A}=A$ if $A$ has a unit. For self-adjoint $a,b\in A$ we write $a\leq b$ if $b-a$ is
positive. This holds in $A$ if and only if it holds in $\widetilde{A}$. For a real number $r$ we write $a\leq r$ instead of $a\leq r1$,
and in the same way $r\leq a$.

:::{prf:proposition} Functions of one element
:label: prop-functional-calculus-order

Let $A$ have a unit, let $a\in A$ be normal, and let $f$ and $g$ be continuous real-valued functions on $\sigma(a)$. Then $f(a)\leq g(a)$
if and only if $f(\lambda)\leq g(\lambda)$ for all $\lambda\in\sigma(a)$.
:::

:::{prf:proof}
We have $g(a)-f(a)=(g-f)(a)$ by {prf:ref}`prop-functional-calculus-rules`. By {prf:ref}`thm-special-spectrum` this element is
positive if and only if $g-f\geq0$ on $\sigma(a)$.
:::

:::{prf:corollary} Spectral bounds
:label: cor-spectral-bounds

Let $A\neq0$ have a unit, let $a\in A$ be self-adjoint, and let $r$ be a real number.

1. $a\leq r$ if and only if $\lambda\leq r$ for all $\lambda\in\sigma(a)$, and $r\leq a$ if and only if $r\leq\lambda$ for all
   $\lambda\in\sigma(a)$.
1. $\|a\|$ or $-\|a\|$ belongs to $\sigma(a)$. For $r\geq0$ we have $\|a\|\leq r$ if and only if $-r\leq a\leq r$. In particular
   $-\|a\|\leq a\leq\|a\|$.
1. If $a$ is positive, then $\|a\|\in\sigma(a)$, and $\|a\|\leq r$ if and only if $a\leq r$.
:::

:::{prf:proof}
(1) is {prf:ref}`prop-functional-calculus-order` for the identity function and the constant function $r$. The spectrum of $a$ is a
non-empty compact set of real numbers, and $\|a\|$ is the maximum of $|\lambda|$ on it, by {prf:ref}`thm-spectrum-compact`,
{prf:ref}`thm-special-spectrum`, and {prf:ref}`prop-normal-norm`. So $\|a\|$ or $-\|a\|$ belongs to $\sigma(a)$, and the other
claims follow from (1).
:::

:::{prf:proposition} Order and norm
:label: prop-order-norm

Let $a,b\in A$ be self-adjoint.

1. If $0\leq a\leq b$, then $\|a\|\leq\|b\|$.
1. If $x\in A$ is self-adjoint and $a\leq x\leq b$, then $\|x\|\leq\max\{\|a\|,\|b\|\}$.
1. If $a$ and $b$ are positive, then $\|a-b\|\leq\max\{\|a\|,\|b\|\}$.
1. If $a\leq b$, then $\|a_+\|\leq\|b_+\|$.
1. $-\|a\|\,c^*c\leq c^*ac\leq\|a\|\,c^*c$ for every $c\in A$.
:::

:::{prf:proof}
We may assume $A\neq0$, and we compute in $\widetilde{A}$. By {prf:ref}`cor-positive-cone` the relation $\leq$ is transitive. (2) Let
$r=\max\{\|a\|,\|b\|\}$. By {prf:ref}`cor-spectral-bounds`, $-r\leq-\|a\|\leq a\leq x\leq b\leq\|b\|\leq r$, so $\|x\|\leq r$. (1) is
(2) for $0\leq a\leq b$. (3) We have $-b\leq a-b\leq a$, and (2) applies. (4) We have $a\leq b\leq b_+\leq\|b_+\|$. So all
$\lambda\in\sigma(a)$ satisfy $\max\{\lambda,0\}\leq\|b_+\|$. The maximum of these numbers is $\|a_+\|$. (5) We apply
{prf:ref}`cor-order-conjugation` to $-\|a\|\leq a\leq\|a\|$.
:::

By (2), a set $S$ of self-adjoint elements of $A$ is bounded in norm if there are self-adjoint $a,b\in A$ with $a\leq x\leq b$ for all
$x\in S$. If $A$ has a unit, the converse holds by {prf:ref}`cor-spectral-bounds`.

:::{prf:proposition} The order is closed
:label: prop-positive-cone-closed

The set $A_+$ is closed in $A$, and $A_+\cap(-A_+)=\{0\}$. So $\leq$ is a partial order on $A_{\mathrm{sa}}$. If $(a_n)$ and $(b_n)$ are
sequences of self-adjoint elements that converge to $a$ and $b$, and $a_n\leq b_n$ for all $n$, then $a\leq b$. For self-adjoint
$a,b\in A$ the set $\{x\in A_{\mathrm{sa}}:a\leq x\leq b\}$ is closed, convex, and bounded.
:::

:::{prf:proof}
Let $(a_n)$ be a sequence in $A_+$ with the limit $a$, and let $r$ be an upper bound of the numbers $\|a_n\|$. Then
$\sigma(a_n)\subseteq[0,r]$ in $\widetilde{A}$, and {prf:ref}`thm-functional-calculus-jointly-continuous` gives
$\sigma(a)\subseteq[0,r]$. The limit $a$ is self-adjoint, so $a\in A_+$. If $a$ and $-a$ are positive, then $\sigma(a)\subseteq\{0\}$ and
$a=0$ by {prf:ref}`prop-normal-norm`. Together with {prf:ref}`cor-positive-cone` this shows that $\leq$ is a partial order. If
$a_n\leq b_n$, then $b-a$ is the limit of the elements $b_n-a_n$ of $A_+$. So the set in the last claim is closed. It is convex because
$A_+$ is a convex cone, and it is bounded by {prf:ref}`prop-order-norm`.
:::

:::{prf:proposition} Products of positive elements
:label: prop-product-positive

Let $a,b\in A$ be positive. Then $ab$ is positive if and only if $ab=ba$.
:::

:::{prf:proof}
If $ab$ is positive, then $ab=(ab)^*=ba$. The converse is in {prf:ref}`prop-powers-commuting`.
:::

:::{prf:theorem} Positive invertible elements
:label: thm-positive-invertible

Let $A\neq0$ have a unit, and let $a\in A$ be self-adjoint. The following conditions are equivalent.

1. $a$ is positive and invertible.
1. $\sigma(a)\subseteq(0,\infty)$.
1. $a\geq\varepsilon$ for some real number $\varepsilon>0$.
1. $a=c^*c$ for an invertible element $c$ of $A$.
1. $a$ is an interior point of the subset $A_+$ of $A_{\mathrm{sa}}$.

In particular, if $a$ is positive and invertible and $b\in A$ is self-adjoint with $a\leq b$, then $b$ is positive and invertible.
:::

:::{prf:proof}
The conditions (1) and (2) are equivalent by definition. The spectrum of $a$ is compact and not empty
({prf:ref}`thm-spectrum-compact`). So (2) holds if and only if $\sigma(a)\subseteq[\varepsilon,\infty)$ for some $\varepsilon>0$, and
this is (3) by {prf:ref}`cor-spectral-bounds`. If (1) holds, then $c=a^{1/2}$ is invertible ({prf:ref}`thm-powers-rules`) and
$a=c^*c$. If (4) holds, then $a$ is invertible, and it is positive by {prf:ref}`thm-astar-a-positive`. If (3) holds and
$b\in A_{\mathrm{sa}}$ with $\|b-a\|\leq\varepsilon$, then $b-a\geq-\varepsilon$ and $b\geq a-\varepsilon\geq0$. So (5) holds. If (5)
holds, then $a-\varepsilon1\in A_+$ for some $\varepsilon>0$, and this is (3). The last claim follows from (3).
:::

:::{prf:lemma} Comparison with an invertible element
:label: lem-conjugation-square-root

Let $A$ have a unit, and let $a,b\in A$ be positive with $b$ invertible. The following conditions are equivalent.

1. $a\leq b$.
1. $b^{-1/2}ab^{-1/2}\leq1$.
1. $\|a^{1/2}b^{-1/2}\|\leq1$.
:::

:::{prf:proof}
By {prf:ref}`cor-order-conjugation` with $x=b^{-1/2}$ and with $x=b^{1/2}$, the conditions (1) and (2) are equivalent. Let
$c=a^{1/2}b^{-1/2}$. Then $c^*c=b^{-1/2}ab^{-1/2}$ and $\|c\|^2=\|c^*c\|$. So (2) and (3) are equivalent by
{prf:ref}`cor-spectral-bounds`.
:::

:::{prf:proposition} Powers with different exponents
:label: prop-powers-contraction

Let $a\in A$ be positive and let $0<s\leq t$.

1. If $\|a\|\leq1$, then $a^t\leq a^s$. In particular $a^2\leq a$.
1. If $A$ has a unit and $a\geq1$, then $a^s\leq a^t$.
:::

:::{prf:proof}
In (1) the spectrum of $a$ in $\widetilde{A}$ is contained in $[0,1]$, and $\lambda^t\leq\lambda^s$ for $0\leq\lambda\leq1$. In (2) it is
contained in $[1,\infty)$ by {prf:ref}`cor-spectral-bounds`, and $\lambda^s\leq\lambda^t$ for $\lambda\geq1$. So
{prf:ref}`prop-functional-calculus-order` proves both claims.
:::

If $a\leq b$ are two different positive elements, the powers of $a$ and $b$ with the same exponent need not be comparable. This question
is treated on [](#sec-operator-monotone-functions).

% history

The order of a C*-algebra and the history of its axioms are treated on [](#sec-positivity). The rules on this page are in the books
of Pedersen (1.3.3–1.3.6 of {cite}`Pedersen2018`) and Blackadar (II.3.1 of {cite}`Blackadar2006`), though not always in the same form.

% formalisation-note

In Mathlib, most of these results are in `Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus/Order.lean` by Frédéric
Dupuis. The order is given there by a class of ordered $*$-rings, in which the positive elements are the sums of elements of the form
$x^*x$. In a C*-algebra this is the order used here. A positive invertible element is called strictly positive.
