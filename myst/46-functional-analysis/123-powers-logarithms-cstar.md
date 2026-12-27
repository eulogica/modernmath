(sec-powers-logarithms-cstar)=
# Absolute values, powers, and logarithms in C*-algebras

Several functions of elements of a C*-algebra are used so often that they have their own names. Every element $x$ has an absolute value
$|x|$, every self-adjoint element has a positive and a negative part, a positive element $a$ has powers $a^t$ with real exponents, and a
positive invertible element has a logarithm. All of them are defined by the continuous functional calculus, and they satisfy the usual
rules as long as the elements commute.

This page contains the following statements.

* {prf:ref}`def-absolute-value-cstar`: the absolute value.
* {prf:ref}`prop-absolute-value-cstar-rules`: its rules.
* {prf:ref}`prop-absolute-value-normal`: absolute values of normal elements.
* {prf:ref}`thm-positive-negative-parts`: the positive and the negative part.
* {prf:ref}`def-powers-positive`: powers with real exponents.
* {prf:ref}`thm-powers-rules`: their rules.
* {prf:ref}`prop-powers-commuting`: products of commuting elements.
* {prf:ref}`def-logarithm-positive`: the logarithm.
* {prf:ref}`thm-logarithm-exponential`: the logarithm and the exponential are inverse to each other.
* {prf:ref}`prop-logarithm-rules`: the rules of the logarithm.
* {prf:ref}`prop-logarithm-limit`: the logarithm as a limit of powers.

Throughout, $A$ is a C*-algebra ({prf:ref}`def-cstar-algebra`). It has a unit where this is said. If $a\in A$ is positive and $f$ is
a continuous function on $[0,\infty)$ with $f(0)=0$, then $f(a)\in A$ is defined by {prf:ref}`thm-functional-calculus-without-unit`. If
$A$ has a unit, the condition $f(0)=0$ is not needed ({prf:ref}`cor-functional-calculus`).

:::{prf:definition} Absolute value
:label: def-absolute-value-cstar

The *absolute value* of an element $x$ of $A$ is the positive element $|x|=(x^*x)^{1/2}$ of $A$.
:::

For operators on a Hilbert space this is the absolute value of {prf:ref}`def-operator-absolute-value`.

:::{prf:proposition} Rules for the absolute value
:label: prop-absolute-value-cstar-rules

Let $x\in A$.

1. $|x|$ is the only positive element $b\in A$ with $b^2=x^*x$. If $x$ is positive, then $|x|=x$.
1. $\|\,|x|\,\|=\|x\|$ and $|\lambda x|=|\lambda|\,|x|$ for $\lambda\in\mathbb{C}$.
1. If $\pi$ is a $*$-homomorphism of $A$ into a C*-algebra, then $\pi(|x|)=|\pi(x)|$.
1. If $A$ has a unit and $x$ is invertible, then $|x|$ is invertible, and $x|x|^{-1}$ is unitary.
1. The map $x\mapsto|x|$ is continuous.
:::

:::{prf:proof}
(1) This is {prf:ref}`cor-square-root` for $x^*x$. (2) We have $\|\,|x|\,\|^2=\|\,|x|^2\|=\|x^*x\|=\|x\|^2$. The element
$|\lambda|\,|x|$ is positive, and its square is $(\lambda x)^*(\lambda x)$. So the second claim follows from (1). (3) The element
$\pi(|x|)$ is positive by {prf:ref}`prop-functional-calculus-homomorphisms`, since it is the square of $\pi(|x|^{1/2})$ and this
element is self-adjoint. Its square is $\pi(x)^*\pi(x)$. (4) If $x$ is invertible, then so are $x^*x=|x|^2$ and $|x|$. The element
$u=x|x|^{-1}$ is invertible, and $u^*u=|x|^{-1}x^*x|x|^{-1}=1$, so $u$ is unitary. (5) The map $x\mapsto x^*x$ is continuous, and the
square root is continuous on the positive elements by {prf:ref}`cor-functional-calculus-continuous-sets`, applied in $\widetilde{A}$
({prf:ref}`prop-unitisation`) if $A$ has no unit.
:::

:::{prf:proposition} Normal elements
:label: prop-absolute-value-normal

1. Let $x\in A$ be normal. Then $|x|=f(x)$ for the function $f(\lambda)=|\lambda|$, and
   $\sigma'(|x|)=\{|\lambda|:\lambda\in\sigma'(x)\}$. The elements $x$ and $|x|$ commute.
1. An element $x\in A$ is normal if and only if $|x|=|x^*|$.
1. Let $x,y\in A$ with $xy=yx$ and $xy^*=y^*x$. Then $|x|$ and $|y|$ commute, and $|xy|=|x|\,|y|$.
:::

:::{prf:proof}
(1) Let $h=f^{1/2}$. Then $f(x)=h(x)^*h(x)$ is positive, and its square is $x^*x$, because $f(\lambda)^2=\bar\lambda\lambda$. So
$f(x)=|x|$ by {prf:ref}`prop-absolute-value-cstar-rules`. The other claims follow from
{prf:ref}`thm-functional-calculus-without-unit`. (2) The equation $|x|=|x^*|$ holds if and only if the squares $x^*x$ and $xx^*$ of
these elements are equal, again by {prf:ref}`prop-absolute-value-cstar-rules`.

(3) By taking adjoints we get $x^*y^*=y^*x^*$ and $yx^*=x^*y$. So $x$ and $x^*$ commute with $y$ and $y^*$, and $x^*x$ commutes with
$y^*y$. By {prf:ref}`prop-functional-calculus-commutation`, $|x|$, $|x|^{1/2}$, and $|y|$ commute with each other. So
$|x|\,|y|=|x|^{1/2}|y|\,|x|^{1/2}$ is positive by {prf:ref}`cor-order-conjugation`. The square of this element is
$x^*x\,y^*y=y^*x^*xy=(xy)^*(xy)$. Hence it is $|xy|$ by {prf:ref}`prop-absolute-value-cstar-rules`.
:::

:::{prf:theorem} Positive and negative part
:label: thm-positive-negative-parts

Let $a\in A$ be self-adjoint, and let $a_+=f(a)$ and $a_-=g(a)$ for $f(t)=\max\{t,0\}$ and $g(t)=\max\{-t,0\}$.

1. $a_+$ and $a_-$ are positive, $a=a_+-a_-$, $a_+a_-=0$, and $|a|=a_++a_-$.
1. If $b,c\in A$ are positive with $a=b-c$ and $bc=0$, then $b=a_+$ and $c=a_-$.
1. $\|a\|=\max\{\|a_+\|,\|a_-\|\}$.
:::

:::{prf:proof}
We have $f\geq0$, $g\geq0$, $f(t)-g(t)=t$, $f(t)g(t)=0$, and $f(t)+g(t)=|t|$. So (1) follows from
{prf:ref}`thm-functional-calculus-without-unit` and {prf:ref}`prop-absolute-value-normal`. The norms of $a$, $a_+$, and $a_-$
are the maxima of $|t|$, $f(t)$, and $g(t)$ on $\sigma'(a)$. This proves (3).

(2) By taking adjoints we get $cb=0$. So $(b+c)^2=b^2+c^2=(b-c)^2=a^2$. The element $b+c$ is positive ({prf:ref}`cor-positive-cone`),
and $a^2=a^*a$. By {prf:ref}`prop-absolute-value-cstar-rules`, $b+c=|a|=a_++a_-$. Together with $b-c=a=a_+-a_-$ this gives $b=a_+$
and $c=a_-$.
:::

:::{prf:definition} Powers of positive elements
:label: def-powers-positive

Let $a\in A$ be positive and $t>0$. The *power* $a^t$ is the element $f(a)$ for the function $f(\lambda)=\lambda^t$ on $[0,\infty)$.
If $A$ has a unit, we set $a^0=1$. If $A$ has a unit and $a$ is positive and invertible, then $a^t$ is defined for all $t\in\mathbb{R}$ as
the element $f(a)$ for the function $f(\lambda)=\lambda^t$ on $\sigma(a)\subseteq(0,\infty)$.
:::

If $a$ is positive and invertible and $t>0$, both definitions give the same element, since the two functions agree on $\sigma(a)$. For
natural numbers $t$ the element $a^t$ is the usual power, and for $t=\frac12$ it is the square root of {prf:ref}`cor-square-root`.

:::{prf:theorem} Rules for powers
:label: thm-powers-rules

Let $a\in A$ be positive and let $s,t>0$.

1. $a^t$ is positive, $\sigma'(a^t)=\{\lambda^t:\lambda\in\sigma'(a)\}$, and $\|a^t\|=\|a\|^t$.
1. $a^sa^t=a^{s+t}$ and $(a^s)^t=a^{st}$.
1. $a^{1/t}$ is the only positive element $b\in A$ with $b^t=a$.
1. The map $(t,a)\mapsto a^t$ is continuous on $(0,\infty)\times A_+$.
1. Let $A$ have a unit and let $a$ be invertible. Then (2) holds for all $s,t\in\mathbb{R}$. For all $t\in\mathbb{R}$ the element $a^t$
   is positive and invertible, $\sigma(a^t)=\{\lambda^t:\lambda\in\sigma(a)\}$, and $(a^t)^{-1}=a^{-t}=(a^{-1})^t$. The map
   $(t,a)\mapsto a^t$ is continuous on the product of $\mathbb{R}$ and the set of the positive invertible elements.
:::

:::{prf:proof}
For positive numbers $\lambda$ the rules
$\lambda^s\lambda^t=\lambda^{s+t}$ and $(\lambda^s)^t=\lambda^{st}$ hold. So (1) and (2) follow from
{prf:ref}`thm-functional-calculus-without-unit`, where the norm is the maximum of $\lambda^t$ on $\sigma'(a)$. By (2), $(a^{1/t})^t=a$.
If $b$ is positive and $b^t=a$, then $b=(b^t)^{1/t}=a^{1/t}$. This proves (3).

(4) If $A$ has no unit, we replace it by $\widetilde{A}$ ({prf:ref}`prop-unitisation`). Let $r>0$, let $K=[0,r]$, and let $X$ be
the set of the pairs $(t,a)$ with $t>0$, $a\in A_+$, and $\|a\|<r$. The function $F((t,a),\lambda)=\lambda^t$ is continuous on
$X\times K$. By {prf:ref}`cor-functional-calculus-parameters` the map $(t,a)\mapsto a^t$ is continuous on $X$. The sets $X$ are open
in $(0,\infty)\times A_+$ and cover it.

(5) The algebraic claims follow in the same way from {prf:ref}`prop-functional-calculus-rules`,
{prf:ref}`cor-functional-calculus`, and {prf:ref}`thm-special-spectrum`. For $r>1$ let $P_r$ be the set of the positive elements
$a$ with $\sigma(a)\subseteq(1/r,r)$. By {prf:ref}`cor-functional-calculus-continuous-sets`, applied to the open set
$\{\lambda\in\mathbb{C}:1/r<|\lambda|<r\}$, $P_r$ is open in $A_+$. Every positive invertible element belongs to $P_r$ for some $r$. The
function $\lambda^t$ is continuous on $\mathbb{R}\times[1/r,r]$, and {prf:ref}`cor-functional-calculus-parameters` shows that
$(t,a)\mapsto a^t$ is continuous on $\mathbb{R}\times P_r$.
:::

:::{prf:proposition} Powers of commuting elements
:label: prop-powers-commuting

Let $a,b\in A$ be positive with $ab=ba$. Then $ab$ is positive, and $(ab)^t=a^tb^t$ for all $t>0$. If $A$ has a unit and $a$ and $b$ are
invertible, this holds for all $t\in\mathbb{R}$.
:::

:::{prf:proof}
If $A$ has no unit, we replace it by $\widetilde{A}$ ({prf:ref}`prop-unitisation`). Let $B$ be the C*-subalgebra generated by $1$,
$a$, and $b$. It is commutative, and the spectra of its elements in $A$ and in $B$ are the same ({prf:ref}`cor-spectral-permanence`).
By {prf:ref}`thm-commutative-gelfand-naimark` we may assume that $B=C(X)$ for a compact Hausdorff space $X$. Then $a$ and $b$ are
functions with values in $[0,\infty)$, and so is $ab$. So $ab$ is positive. For $x\in X$ the map $h\mapsto h(x)$ is a $*$-homomorphism
$B\to\mathbb{C}$. By {prf:ref}`prop-functional-calculus-homomorphisms`, $h^t(x)=h(x)^t$ for every positive $h\in B$, and for all
$t\in\mathbb{R}$ if $h$ is invertible. So the claim follows from the rule $(\lambda\mu)^t=\lambda^t\mu^t$ for numbers.
:::

:::{prf:definition} Logarithm of a positive invertible element
:label: def-logarithm-positive

Let $A$ have a unit, and let $a\in A$ be positive and invertible. The *logarithm* $\log(a)$ is the element $f(a)$ for the natural
logarithm $f(\lambda)=\log\lambda$ on $\sigma(a)\subseteq(0,\infty)$.
:::

:::{prf:theorem} Logarithm and exponential
:label: thm-logarithm-exponential

Let $A$ have a unit. Then $h\mapsto\exp(h)$ is a homeomorphism of $A_{\mathrm{sa}}$ onto the set of the positive invertible elements of
$A$, and the inverse map is $a\mapsto\log(a)$.
:::

:::{prf:proof}
Let $h\in A$ be self-adjoint. By {prf:ref}`prop-functional-calculus-power-series`, $\exp(h)=f(h)$ for $f(\lambda)=e^\lambda$, and
this element is positive and invertible. Since $\log e^\lambda=\lambda$, {prf:ref}`cor-functional-calculus` gives $\log(\exp(h))=h$.
If $a$ is positive and invertible, then $\log(a)$ is self-adjoint ({prf:ref}`thm-special-spectrum`), and $\exp(\log(a))=a$ because
$e^{\log\lambda}=\lambda$. The exponential is continuous on $A_{\mathrm{sa}}$ by {prf:ref}`cor-functional-calculus-continuous-sets`.
The same corollary for the function $\lambda\mapsto\log|\lambda|$ on the open set $\mathbb{C}\setminus\{0\}$ shows that the logarithm is
continuous.
:::

:::{prf:proposition} Rules for the logarithm
:label: prop-logarithm-rules

Let $A\neq0$ have a unit, and let $a\in A$ be positive and invertible.

1. $\log(a)$ is self-adjoint, $\sigma(\log(a))=\{\log\lambda:\lambda\in\sigma(a)\}$, and
   $\|\log(a)\|=\max\{\log\|a\|,\log\|a^{-1}\|\}$.
1. $\log(a^t)=t\log(a)$ and $a^t=\exp(t\log(a))$ for all $t\in\mathbb{R}$. In particular $\log(a^{-1})=-\log(a)$.
1. If $b\in A$ is positive and invertible and $ab=ba$, then $\log(ab)=\log(a)+\log(b)$. In particular $\log(ra)=(\log r)1+\log(a)$ for
   every real number $r>0$.
1. If $\|a-1\|<1$, then $\log(a)$ is the sum of the series of {prf:ref}`thm-banach-logarithm`.
:::

:::{prf:proof}
(1) The
first two claims follow from {prf:ref}`cor-functional-calculus` and {prf:ref}`thm-special-spectrum`. Let $m$ and $M$ be the
smallest and the largest element of $\sigma(a)$. Then $\|a\|=M$ and $\|a^{-1}\|=1/m$ ({prf:ref}`prop-normal-norm`), and
$\|\log(a)\|$ is the maximum of $|\log\lambda|=\max\{\log\lambda,-\log\lambda\}$ on $\sigma(a)$, that is, $\max\{\log M,-\log m\}$.

(2) This follows from the rules $\log\lambda^t=t\log\lambda$ and $\lambda^t=e^{t\log\lambda}$ for numbers, with
{prf:ref}`cor-functional-calculus` and {prf:ref}`prop-functional-calculus-power-series`.

(3) The elements $h=\log(a)$ and $k=\log(b)$ commute by {prf:ref}`prop-functional-calculus-commutation`. So
$\exp(h+k)=\exp(h)\exp(k)=ab$ by {prf:ref}`thm-exponential-sum` and {prf:ref}`thm-logarithm-exponential`. The element $ab$ is positive
({prf:ref}`prop-powers-commuting`) and invertible, and {prf:ref}`thm-logarithm-exponential` gives $\log(ab)=h+k$. The last claim
is the case $b=r1$.

(4) Let $q=\|a-1\|<1$. Then $|\lambda-1|\leq q$ for all $\lambda\in\sigma(a)$. On this set the series of $\log\lambda$ in powers of
$\lambda-1$ converges uniformly. Its partial sums are polynomials, and {prf:ref}`prop-functional-calculus-rules` shows that the
corresponding polynomials in $a$ converge to $\log(a)$.
:::

If $a$ and $b$ do not commute, then $ab$ is in general not positive, and $\exp(\log(a)+\log(b))$ is in general different from $ab$.

:::{prf:proposition} The logarithm as a limit of powers
:label: prop-logarithm-limit

Let $A$ have a unit, and let $a\in A$ be positive and invertible. Then

$$
\log(a)=\lim_{t\to0}\frac{a^t-1}{t}
$$

in the norm of $A$, where $t$ runs through the real numbers different from $0$.
:::

:::{prf:proof}
By the exponential series, $|e^x-1-x|\leq\frac12x^2e^{|x|}$ for real $x$. For $\lambda\in\sigma(a)$ let $u=\log\lambda$. With $x=tu$ we
get

$$
\Bigl|\frac{\lambda^t-1}{t}-\log\lambda\Bigr|\leq\tfrac12|t|\,u^2e^{|t|\,|u|}.
$$

Since $u$ is bounded on $\sigma(a)$, the functions $(\lambda^t-1)/t$ converge to $\log\lambda$ uniformly on $\sigma(a)$. The claim follows
from {prf:ref}`prop-functional-calculus-rules`.
:::

% history

The absolute value, the decomposition of a self-adjoint element, and the powers of a positive element are standard notions, and they are
introduced in this way in the book of Blackadar (II.3.1.2 and II.3.1.7 of {cite}`Blackadar2006`). The square root, on which the absolute value
rests, is treated on [](#sec-positivity). The limit in {prf:ref}`prop-logarithm-limit` is used in the course of Carlen on
trace inequalities to deduce properties of the logarithm from those of the powers (Section 2.1 of {cite}`Carlen2010`). The powers and the
logarithm as functions of operators, and their relation with the order, are the subject of [](#sec-operator-monotone-functions).

% formalisation-note

In Mathlib, the absolute value is in `Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Abs.lean` by Jon Bannon and
Jireh Loreaux, the positive and the negative part are in the folder `PosPart` next to this file, by Jireh Loreaux, and the powers
and the logarithm are in the folder `Rpow` and the file `ExpLog/Basic.lean`, by Frédéric Dupuis. The functions are defined there
for all elements, with the value $0$ where the functional calculus does not apply. So some rules need the assumption that the
elements are positive or invertible. Some rules are in Tau Ceti by the Tau Ceti contributors, in the folder
`TauCeti/Analysis/SpecialFunctions/ContinuousFunctionalCalculus`: the file `ExpLog.lean` contains the equation
$a^t=\exp(t\log(a))$, the logarithm of a product of commuting elements, and the continuity of $a^t$ in both variables for positive
invertible $a$, and the file `Polar/Basic.lean` contains {prf:ref}`prop-absolute-value-cstar-rules`(4).
