(sec-gelfand-mazur)=
# Normed division algebras and topological divisors of zero

The Gelfand–Mazur theorem says that $\mathbb{C}$ is the only complex Banach algebra in which every non-zero element is invertible. Over
the real numbers there are three such algebras: $\mathbb{R}$, $\mathbb{C}$, and the quaternions $\mathbb{H}$. The algebra need not be
complete, and it is enough to assume that it has no topological divisors of zero except $0$. These are the elements $x$ for which there
are elements $y$ of norm $1$ with $xy$ or $yx$ arbitrarily small. This page proves the theorem in this form, and deduces the theorems on
normed division algebras and on multiplicative norms.

This page contains the following statements.

* {prf:ref}`def-topological-zero-divisor`: topological divisors of zero.
* {prf:ref}`prop-limits-of-units`: limits of invertible elements.
* {prf:ref}`lem-limits-quasi-regular`: limits of quasi-regular elements.
* {prf:ref}`ex-topological-zero-divisors`: continuous functions, polynomials, and the disc algebra.
* {prf:ref}`lem-quasi-nilpotent-divisor`: quasi-nilpotent elements are topological divisors of zero.
* {prf:ref}`prop-banach-complexification`: the complexification of a real Banach algebra.
* {prf:ref}`thm-no-topological-zero-divisors`: normed algebras without topological divisors of zero.
* {prf:ref}`cor-normed-division-algebras`: normed division algebras.
* {prf:ref}`thm-multiplicative-norms`: algebras with a multiplicative norm.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and normed algebras and Banach algebras are those of
{prf:ref}`def-normed-algebra`; they need not have a unit. The completion of a normed algebra is a Banach algebra, since the product
extends to it by continuity.

:::{prf:definition} Topological divisor of zero
:label: def-topological-zero-divisor

Let $A$ be a normed algebra over $\mathbb{F}$. An element $x\in A$ is a *topological divisor of zero* in $A$ if there is a sequence
$(y_n)$ in $A$ with $\|y_n\|=1$ for all $n$ such that $xy_n\to0$ or $y_nx\to0$.
:::

So $x$ is not a topological divisor of zero if and only if there is $\delta>0$ with $\|xy\|\geq\delta\|y\|$ and $\|yx\|\geq\delta\|y\|$
for all $y\in A$. These inequalities extend by continuity to the completion of $A$. Hence an element of $A$ that is a topological divisor
of zero in the completion of $A$ is one in $A$. An invertible element $x$ of an algebra with unit is not a topological divisor of zero,
since $\|y\|\leq\|x^{-1}\|\,\|xy\|$ and $\|y\|\leq\|yx\|\,\|x^{-1}\|$. If $xy=0$ or $yx=0$ for some $y\neq0$, then $x$ is a topological
divisor of zero.

:::{prf:proposition} Limits of invertible elements
:label: prop-limits-of-units

Let $A$ be a Banach algebra over $\mathbb{F}$ with a unit $1\neq0$.

1. Let $(x_n)$ be a sequence of invertible elements of $A$ that converges to an element $x$ that is not invertible. Then
   $\|x_n^{-1}\|\to\infty$, and the elements $y_n=\|x_n^{-1}\|^{-1}x_n^{-1}$ satisfy $\|y_n\|=1$, $xy_n\to0$, and $y_nx\to0$. In particular
   $x$ is a topological divisor of zero.
1. If $a\in A$ and $\lambda$ is a boundary point of $\sigma(a)$ in $\mathbb{F}$, then $\lambda1-a$ is a topological divisor of zero in
   every normed algebra over $\mathbb{F}$ that contains $A$ with its norm.
:::

:::{prf:proof}
(1) If $\|x_n^{-1}\|$ did not tend to $\infty$, there would be a bounded subsequence, and then an $n$ with $\|x_n^{-1}(x_n-x)\|<1$. Then
$1-x_n^{-1}(x_n-x)=x_n^{-1}x$ would be invertible by {prf:ref}`thm-quasi-spectrum-compact`(2), and so would $x$. Since
$xx_n^{-1}=1+(x-x_n)x_n^{-1}$, we have $\|xy_n\|\leq\|x_n^{-1}\|^{-1}\|1\|+\|x-x_n\|$, which tends to $0$. The same argument applies to
$y_nx$.

(2) The spectrum is closed by {prf:ref}`thm-quasi-spectrum-compact`(2), so $\lambda1-a$ is not invertible, and it is the limit of
invertible elements $\lambda_n1-a$. The sequence $(y_n)$ given by (1) lies in every algebra that contains $A$.
:::

By (2), such an element $\lambda1-a$ cannot become invertible in any larger normed algebra with the same unit. This is the reason for the
inclusion $\partial\sigma_B(x)\subseteq\sigma_A(x)$ in {prf:ref}`thm-spectrum-closed-subalgebra`. For algebras without unit the
following form is used.

:::{prf:lemma} Limits of quasi-regular elements
:label: lem-limits-quasi-regular

Let $A$ be a Banach algebra over $\mathbb{F}$, and let $(x_n)$ be a sequence of quasi-regular elements of $A$ that converges to an element
$x$ that is not quasi-regular. Then there are $y_n\in A$ with $\|y_n\|=1$, $y_n+xy_n\to0$, and $y_n+y_nx\to0$.
:::

:::{prf:proof}
In the Banach algebra $A^+$ of {prf:ref}`prop-l1-unitisation` the elements $1+x_n$ are invertible and converge to $1+x$, which is
not invertible ({prf:ref}`prop-quasi-regular-units`(1)). The inverse of $1+x_n$ is $1+z_n$, where $z_n\in A$ is the quasi-inverse
of $x_n$. By {prf:ref}`prop-limits-of-units`(1), $\|1+z_n\|_1\to\infty$, so $\|z_n\|\to\infty$, and
$\|1+z_n\|_1^{-1}(1+x)(1+z_n)\to0$. Since $\|1+z_n\|_1=1+\|z_n\|$, it follows that $\|z_n\|^{-1}(1+x)z_n\to0$, and in the same way
$\|z_n\|^{-1}z_n(1+x)\to0$. For the finitely many $n$ with $z_n=0$ replace $z_n$ by any non-zero element of $A$, and put
$y_n=\|z_n\|^{-1}z_n$.
:::

:::{prf:example} Functions
:label: ex-topological-zero-divisors

1. In the Banach algebra $C([0,1],\mathbb{F})$ with the supremum norm, a function $f$ is a topological divisor of zero if and only if
   it has a zero. If $f$ has no zero, it is invertible. If $f(s)=0$, let $g_n(t)=\max\{0,1-n|t-s|\}$. Then $\|g_n\|=1$, and
   $\|fg_n\|\leq\sup\{|f(t)|:|t-s|\leq1/n\}\to0$.
1. The subalgebra $\mathbb{F}[t]$ of $C([0,1],\mathbb{F})$ is a normed algebra in which the product of non-zero elements is not zero.
   But $t$ is a topological divisor of zero: the polynomials $y_n=(1-t)^n$ have norm $1$, and $\|ty_n\|\leq1/(n+1)$, since
   $(n+1)s(1-s)^n\leq(s+(1-s))^{n+1}=1$ for $0\leq s\leq1$.
1. The element $z$ of the disc algebra $A(\mathbb{D})$ ({prf:ref}`ex-disc-algebra-spectrum`) is not invertible in $A(\mathbb{D})$,
   and it is not a topological divisor of zero, because $\|zf\|=\|f\|$ for every $f$. So $z$ is not a limit of invertible elements of
   $A(\mathbb{D})$, by {prf:ref}`prop-limits-of-units`.
:::

:::{prf:lemma} Quasi-nilpotent elements
:label: lem-quasi-nilpotent-divisor

Let $A\neq0$ be a normed algebra over $\mathbb{F}$, and let $x\in A$ with $\gamma(x)=0$. Then $x$ is a topological divisor of zero.
:::

:::{prf:proof}
This is clear if $x=0$. If $x\neq0$ and $x^m=0$ for some $m$, take the least such $m$. Then $m\geq2$, $x^{m-1}\neq0$, and
$x\cdot x^{m-1}=0$. Suppose now that $x^n\neq0$ for all $n$. If there were $\delta>0$ with $\|x^{n+1}\|\geq\delta\|x^n\|$ for all
$n\geq1$, then $\|x^n\|\geq\delta^{n-1}\|x\|$ for all $n$, and $\gamma(x)\geq\delta$ by {prf:ref}`thm-gelfand-radius-limit`. So there
are $n_1<n_2<\cdots$ with $\|x^{n_k+1}\|/\|x^{n_k}\|\to0$, and the elements $y_k=\|x^{n_k}\|^{-1}x^{n_k}$ have norm $1$ and satisfy
$xy_k\to0$.
:::

By {prf:ref}`thm-spectral-radius-gelfand-radius`, an element $x$ of a complex Banach algebra satisfies $\gamma(x)=0$ if and only if its
quasi-spectrum is $\{0\}$.

:::{prf:proposition} Complexification
:label: prop-banach-complexification

Let $A$ be a Banach algebra over $\mathbb{R}$. Let $A_{\mathbb{C}}=A\oplus iA$ be its complexification, with the product
$(a+ib)(c+id)=(ac-bd)+i(ad+bc)$. Put $p(a+ib)=\|a\|+\|b\|$ and

$$
\|w\|_{\mathbb{C}}=\sup\{p(e^{i\theta}w):\theta\in\mathbb{R}\}\qquad(w\in A_{\mathbb{C}}).
$$

Then $A_{\mathbb{C}}$ with the norm $\|\cdot\|_{\mathbb{C}}$ is a Banach algebra over $\mathbb{C}$. We have
$p(w)\leq\|w\|_{\mathbb{C}}\leq\sqrt2\,p(w)$ for $w\in A_{\mathbb{C}}$, and $\|a\|_{\mathbb{C}}=\sqrt2\,\|a\|$ for $a\in A$.
:::

:::{prf:proof}
The function $p$ is a norm on the real vector space $A_{\mathbb{C}}$, it is complete, and

$$
p\bigl((a+ib)(c+id)\bigr)\leq\|a\|\|c\|+\|b\|\|d\|+\|a\|\|d\|+\|b\|\|c\|.
$$

The right side is $p(a+ib)\,p(c+id)$. Since $e^{i\theta}(a+ib)=(a\cos\theta-b\sin\theta)+i(a\sin\theta+b\cos\theta)$, we have
$p(e^{i\theta}w)\leq(|\cos\theta|+|\sin\theta|)\,p(w)\leq\sqrt2\,p(w)$, and there is equality in the first place if $w\in A$. This gives
the last two claims; the maximum of $|\cos\theta|+|\sin\theta|$ is $\sqrt2$. So $\|\cdot\|_{\mathbb{C}}$ is finite, and it is a complete
norm on the real vector space $A_{\mathbb{C}}$. For $\lambda=|\lambda|e^{i\alpha}$ we have
$p(e^{i\theta}\lambda w)=|\lambda|\,p(e^{i(\theta+\alpha)}w)$, so $\|\lambda w\|_{\mathbb{C}}=|\lambda|\,\|w\|_{\mathbb{C}}$. Finally
$p(e^{i\theta}ww')\leq p(e^{i\theta}w)\,p(w')\leq\|w\|_{\mathbb{C}}\|w'\|_{\mathbb{C}}$.
:::

:::{prf:theorem} Normed algebras without topological divisors of zero
:label: thm-no-topological-zero-divisors

Let $A\neq0$ be a normed algebra over $\mathbb{R}$ in which $0$ is the only topological divisor of zero. Then $A$ is isomorphic, as an
algebra over $\mathbb{R}$, to $\mathbb{R}$, $\mathbb{C}$, or $\mathbb{H}$. If $A$ is a normed algebra over $\mathbb{C}$ with this
property, then it has a unit $1$, and $A=\mathbb{C}1$.
:::

:::{prf:proof}
Let $B$ be the completion of $A$, and let $C$ be the complexification of the Banach algebra $B^+$. Let $x\in A$ with $x\neq0$. By
hypothesis and {prf:ref}`lem-quasi-nilpotent-divisor`, $\gamma(x)>0$. The norms of the powers of $x$ in $C$ are $\sqrt2$ times those in
$A$, by {prf:ref}`prop-banach-complexification`, so the Gelfand radius of $x$ in $C$ is also $\gamma(x)$. By
{prf:ref}`thm-spectral-radius-gelfand-radius` there is $\lambda\in\sigma_C(x)$ with $|\lambda|=\gamma(x)$, and no element of
$\sigma_C(x)$ has a larger modulus. For $\mu\in\mathbb{C}$ with $\mu\neq0$ and real part $s$ put $w_\mu=|\mu|^{-2}(x^2-2sx)$. This is an
element of $A$, and in $C$ we have

$$
|\mu|^2(1+w_\mu)=(x-\mu)(x-\bar\mu).
$$

An element of $B^+$ is invertible in $B^+$ if and only if it is invertible in $C$, since $b(c+id)=1$ with $b,c,d\in B^+$ implies $bc=1$,
and $(c+id)b=1$ implies $cb=1$. So $w_\mu$ is quasi-regular in $B$ if and only if $(x-\mu)(x-\bar\mu)$ is invertible in $C$
({prf:ref}`prop-quasi-regular-units`(1)), and since the two factors commute, this holds if and only if neither $\mu$ nor $\bar\mu$
belongs to $\sigma_C(x)$. Hence $w_\lambda$ is not quasi-regular, while $w_{\mu_n}$ is quasi-regular for $\mu_n=(1+1/n)\lambda$, and
$w_{\mu_n}\to w_\lambda$.

Write $w=w_\lambda$. By {prf:ref}`lem-limits-quasi-regular` there are $y_n\in B$ with $\|y_n\|=1$, $y_n+wy_n\to0$, and $y_n+y_nw\to0$.
Let $a\in A$. Then $(a+aw)y_n\to0$ and $y_n(a+wa)\to0$, so $a+aw$ and $a+wa$ are topological divisors of zero in $B$. As these elements
belong to $A$, they are topological divisors of zero in $A$, so they are $0$ by hypothesis. This holds for all $a\in A$, so $-w$ is a unit
of $A$. We write $1$ for this unit. Then $x^2-2sx+|\lambda|^21=0$, where $s$ is the real part of $\lambda$. So
$x(2s1-x)=(2s1-x)x=|\lambda|^21$, and $x$ is invertible in $A$.

As $x$ was any non-zero element, $A$ is a division algebra over $\mathbb{R}$, and every element of it is a zero of a non-zero polynomial
with real coefficients. By {prf:ref}`thm-frobenius`, $A$ is isomorphic to $\mathbb{R}$, $\mathbb{C}$, or $\mathbb{H}$. Now let $A$ be
an algebra over $\mathbb{C}$. Then $\mathbb{C}1$ is contained in the centre of $A$, and it has dimension $2$ over $\mathbb{R}$. The
centres of $\mathbb{R}$ and of $\mathbb{H}$ have dimension $1$, so $A$ is isomorphic to $\mathbb{C}$ over $\mathbb{R}$, it has dimension
$2$ over $\mathbb{R}$, and $A=\mathbb{C}1$.
:::

:::{prf:corollary} Normed division algebras
:label: cor-normed-division-algebras

Let $A$ be a normed algebra over $\mathbb{F}$ with a unit $1\neq0$ in which every non-zero element is invertible. If
$\mathbb{F}=\mathbb{C}$, then $A=\mathbb{C}1$. If $\mathbb{F}=\mathbb{R}$, then $A$ is isomorphic to $\mathbb{R}$, $\mathbb{C}$, or
$\mathbb{H}$ as an algebra over $\mathbb{R}$; in particular $A$ is isomorphic to $\mathbb{R}$ or $\mathbb{C}$ if it is commutative.
:::

:::{prf:proof}
An invertible element is not a topological divisor of zero, as noted after {prf:ref}`def-topological-zero-divisor`. So
{prf:ref}`thm-no-topological-zero-divisors` applies.
:::

In particular, a simple commutative Banach algebra over $\mathbb{C}$ with unit is $\mathbb{C}$ ({prf:ref}`thm-simple-abelian`). For
valued fields there is a theorem of the same kind, {prf:ref}`thm-archimedean-complete-fields`.

:::{prf:theorem} Multiplicative norms
:label: thm-multiplicative-norms

Let $A\neq0$ be a normed algebra over $\mathbb{F}$ with $\|ab\|=\|a\|\,\|b\|$ for all $a,b\in A$.

1. If $\mathbb{F}=\mathbb{C}$, then $A$ has a unit $1$, $A=\mathbb{C}1$, and $\|\lambda1\|=|\lambda|$ for $\lambda\in\mathbb{C}$.
1. If $\mathbb{F}=\mathbb{R}$, then there is an isomorphism of $A$ onto $\mathbb{R}$, $\mathbb{C}$, or $\mathbb{H}$, and every such
   isomorphism $\varphi$ satisfies $|\varphi(a)|=\|a\|$ for all $a\in A$. In particular, if $A$ is a field, it is isomorphic to
   $\mathbb{R}$ or $\mathbb{C}$.
:::

:::{prf:proof}
If $x\neq0$, then $\|xy\|=\|yx\|=\|x\|\,\|y\|$ for all $y$, so $x$ is not a topological divisor of zero, and
{prf:ref}`thm-no-topological-zero-divisors` applies. In (1), $\|1\|=\|1\|^2$ gives $\|1\|=1$. For (2), let $\varphi$ be an isomorphism
of $A$ onto $D\in\{\mathbb{R},\mathbb{C},\mathbb{H}\}$. Since $D$ has finite dimension over $\mathbb{R}$, the norms $\|a\|$ and
$|\varphi(a)|$ on $A$ are equivalent. By {prf:ref}`prop-gelfand-radius-rules`(3), $a$ has the same Gelfand radius for both norms.
Both norms are multiplicative, so $\|a^n\|^{1/n}=\|a\|$ and $|\varphi(a^n)|^{1/n}=|\varphi(a)|$ for all $n$. Therefore
$\|a\|=|\varphi(a)|$.
:::

% history

In 1916 Ostrowski determined the fields that are complete for an archimedean absolute value {cite:p}`Ostrowski1916`. Mazur announced the
theorem on normed division algebras over the real numbers in 1938 {cite:p}`Mazur1938`. According to Dales, the first published proof, for
complex algebras, is Gelfand's of 1941 (Notes 2.2.51 of {cite}`Dales2000`): Gelfand showed that a complete normed field over the complex
numbers is the field of the complex numbers (Satz 3 of {cite}`Gelfand1941`), and applied this to a class of real algebras by means of a norm on
the complexification that is similar to the one of {prf:ref}`prop-banach-complexification`, and whose choice Gelfand credits to
Krein (Section 8 of {cite}`Gelfand1941`). In 1949 Kaplansky took the notion of a topological divisor of zero from Shilov and proved
{prf:ref}`thm-no-topological-zero-divisors`, with real scalars and without assuming that the algebra is complete or has a unit
(Section 3 of {cite}`Kaplansky1949Normed`). The argument given here is close to Kaplansky's. For complex Banach algebras with a unit, Rudin
deduces the conclusion of {prf:ref}`thm-multiplicative-norms` from the weaker hypothesis that there is a constant $M$ with
$\|a\|\,\|b\|\leq M\|ab\|$ for all $a$ and $b$ (Theorem 10.19 of {cite}`Rudin1991`).

% formalisation-note

Mathlib contains two versions of the Gelfand–Mazur theorem. The one for complex Banach algebras in which every non-zero element is
invertible is in `Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean` by Jireh Loreaux. The ones for multiplicative norms, on
complex algebras and on real fields, are in `Mathlib/Analysis/Normed/Algebra/GelfandMazur.lean` by Michael Stoll. Their proofs are
different from the one given here and do not use the spectrum; the proof for complex algebras is, according to the file, a variant of an
argument of Ostrowski. Mathlib has no statement on topological divisors of zero. That
isomorphisms onto $\mathbb{R}$ and $\mathbb{C}$ preserve a multiplicative norm is linked to
Tau Ceti, to the file `TauCeti/Analysis/Normed/Algebra/RealField.lean`.
