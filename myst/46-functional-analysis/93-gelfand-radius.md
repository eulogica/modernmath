(sec-gelfand-radius)=
# The Gelfand radius and the resolvent

The numbers $\|a^n\|^{1/n}$ converge for every element $a$ of a normed algebra. Their limit is called here the Gelfand radius of $a$. It
is defined by the norm alone, with real or complex scalars and without a unit, and it controls the growth of the powers of $a$. In a
Banach algebra it bounds the quasi-spectrum, and in a complex Banach algebra it is the spectral radius. This page develops the rules for
the Gelfand radius, and then treats the resolvent as a function of the spectral parameter and the way in which the spectrum depends on the
element.

This page contains the following statements.

* {prf:ref}`def-gelfand-radius`: the Gelfand radius.
* {prf:ref}`thm-gelfand-radius-limit`: it is a limit, and it gives the growth of the powers.
* {prf:ref}`prop-gelfand-radius-rules`: rules for the Gelfand radius.
* {prf:ref}`prop-gelfand-radius-commuting`: sums and products of commuting elements.
* {prf:ref}`thm-gelfand-radius-neumann`: the Neumann series and a bound for the quasi-spectrum.
* {prf:ref}`thm-spectral-radius-gelfand-radius`: the spectral radius formula without a unit.
* {prf:ref}`prop-resolvent-derivative`: the derivative of the resolvent and its behaviour at infinity.
* {prf:ref}`thm-spectrum-semicontinuous`: the spectrum is upper semicontinuous.
* {prf:ref}`ex-gelfand-radius`: a rotation, a weighted shift, and a discontinuity of the spectrum.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and normed algebras and Banach algebras are those of
{prf:ref}`def-normed-algebra`. The resolvent $R_a$ and the resolvent set $\rho(a)$ are those of
{prf:ref}`def-algebra-spectrum`, with $K=\mathbb{F}$.

:::{prf:definition} Gelfand radius
:label: def-gelfand-radius

Let $A$ be a normed algebra over $\mathbb{F}$. The *Gelfand radius* of $a\in A$ is the number

$$
\gamma(a)=\inf_{n\geq1}\|a^n\|^{1/n}.
$$
:::

An isometric homomorphism does not change the Gelfand radius. In particular, $\gamma(a)$ is the same in $A$ and in the unitisation $A^+$
with the norm of {prf:ref}`prop-l1-unitisation`. So the rules that are stated below for algebras with a unit hold for all normed
algebras.

:::{prf:theorem} The Gelfand radius as a limit
:label: thm-gelfand-radius-limit

Let $a$ be an element of a normed algebra over $\mathbb{F}$.

1. $\gamma(a)=\lim_{n\to\infty}\|a^n\|^{1/n}$.
1. If $r>\gamma(a)$, then there is a constant $C$ with $\|a^n\|\leq Cr^n$ for all $n\geq1$. Conversely, if $r\geq0$ and $C$ are numbers
   with $\|a^n\|\leq Cr^n$ for all $n\geq1$, then $\gamma(a)\leq r$.
:::

:::{prf:proof}
Let $r>\gamma(a)$. There is $m\geq1$ with $\|a^m\|<r^m$. Put $D=\max\{1,\|a\|,\dots,\|a\|^{m-1}\}$. For $n\geq m$ write $n=qm+s$ with
$q\geq1$ and $0\leq s<m$. Then $a^n$ is $(a^m)^q$ or $(a^m)^qa^s$, so $\|a^n\|\leq\|a^m\|^qD\leq Dr^{qm}=Dr^{-s}r^n$. Since $s$ takes
finitely many values, and only finitely many $n\geq1$ are smaller than $m$, there is $C$ with $\|a^n\|\leq Cr^n$ for all $n\geq1$.
Conversely, if $\|a^n\|\leq Cr^n$ for all $n\geq1$, where we may take $C>0$, then $\gamma(a)\leq\|a^n\|^{1/n}\leq C^{1/n}r$ for all $n$,
and $C^{1/n}\to1$. This proves (2), and it also shows that $\limsup_n\|a^n\|^{1/n}\leq r$ for every $r>\gamma(a)$. Since
$\|a^n\|^{1/n}\geq\gamma(a)$ for all $n$, this proves (1).
:::

:::{prf:proposition} Rules for the Gelfand radius
:label: prop-gelfand-radius-rules

Let $A$ and $B$ be normed algebras over $\mathbb{F}$ with units, and let $a\in A$.

1. $0\leq\gamma(a)\leq\|a\|$, and $\gamma(\mu a)=|\mu|\,\gamma(a)$ for $\mu\in\mathbb{F}$.
1. $\gamma(a^n)=\gamma(a)^n$ for $n\geq1$.
1. If $b\in B$ and there is a constant $C$ with $\|a^n\|\leq C\|b^n\|$ for all $n\geq1$, then $\gamma(a)\leq\gamma(b)$. In particular
   $\gamma(\varphi(a))=\gamma(a)$ for every isometric homomorphism $\varphi\colon A\to B$, and equivalent algebra norms on $A$ give the
   same Gelfand radius.
1. If $a=(a_1,\dots,a_k)$ belongs to a product $A_1\times\dots\times A_k$ of finitely many normed algebras with units, with the norm
   $\|a\|=\max_i\|a_i\|$, then $\gamma(a)=\max_i\gamma(a_i)$.
:::

:::{prf:proof}
(1) The case $n=1$ of the definition gives $\gamma(a)\leq\|a\|$, and $\|(\mu a)^n\|^{1/n}=|\mu|\,\|a^n\|^{1/n}$.

(2) By {prf:ref}`thm-gelfand-radius-limit`, the sequence $\|a^{nk}\|^{1/(nk)}$, $k\geq1$, converges to $\gamma(a)$, and its $n$-th
powers are $\|(a^n)^k\|^{1/k}$, which converge to $\gamma(a^n)$.

(3) We may take $C>0$. Then $\|a^n\|^{1/n}\leq C^{1/n}\|b^n\|^{1/n}$, and we let $n\to\infty$. The condition holds in both directions for
$b=\varphi(a)$ if $\varphi$ is isometric, and for the same element with two equivalent norms.

(4) We have $\|a^n\|^{1/n}=\max_i\|a_i^n\|^{1/n}$, and the maximum of finitely many convergent sequences converges to the maximum of the
limits.
:::

:::{prf:proposition} Commuting elements
:label: prop-gelfand-radius-commuting

Let $a$ and $b$ be elements of a normed algebra over $\mathbb{F}$ with $ab=ba$. Then

$$
\gamma(ab)\leq\gamma(a)\gamma(b),\qquad\gamma(a+b)\leq\gamma(a)+\gamma(b)
$$

and

$$
|\gamma(a)-\gamma(b)|\leq\gamma(a-b)\leq\|a-b\|.
$$

In particular $\gamma$ is a continuous seminorm on every commutative normed algebra.
:::

:::{prf:proof}
Let $r>\gamma(a)$ and $s>\gamma(b)$. By {prf:ref}`thm-gelfand-radius-limit` there is $C\geq1$ with $\|a^n\|\leq Cr^n$ and
$\|b^n\|\leq Cs^n$ for all $n\geq1$. Since $a$ and $b$ commute, $(ab)^n=a^nb^n$, so $\|(ab)^n\|\leq C^2(rs)^n$. The binomial theorem gives

$$
\|(a+b)^n\|\leq\|a^n\|+\|b^n\|+\sum_{k=1}^{n-1}\binom nk\|a^k\|\,\|b^{n-k}\|,
$$

and the right side is at most

$$
C^2\sum_{k=0}^{n}\binom nkr^ks^{n-k}=C^2(r+s)^n.
$$

By {prf:ref}`thm-gelfand-radius-limit`, $\gamma(ab)\leq rs$ and $\gamma(a+b)\leq r+s$. Let $r$ and $s$ decrease to $\gamma(a)$ and
$\gamma(b)$ to get the first two inequalities. The second one, for the commuting elements $a-b$ and $b$, gives
$\gamma(a)-\gamma(b)\leq\gamma(a-b)$, and $\gamma(b-a)=\gamma(a-b)\leq\|a-b\|$ by {prf:ref}`prop-gelfand-radius-rules`. The last
claim follows, with $\gamma(\mu a)=|\mu|\,\gamma(a)$.
:::

The hypothesis $ab=ba$ is needed. The matrices $a=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ and $b=\begin{pmatrix}0&0\\1&0\end{pmatrix}$ have
square $0$, so $\gamma(a)=\gamma(b)=0$, while $(a+b)^2=1$ and $(ab)^2=ab\neq0$, so that $\gamma(a+b)=\gamma(ab)=1$.

:::{prf:theorem} Neumann series
:label: thm-gelfand-radius-neumann

Let $A$ be a Banach algebra over $\mathbb{F}$, and let $a\in A$.

1. If $\gamma(a)<1$, then the series $\sum_{n\geq1}a^n$ converges absolutely in $A$, and $1+\sum_{n\geq1}a^n$ is the inverse of $1-a$
   in the unitisation $A^+$. If $A$ has a unit, the same formula gives the inverse of $1-a$ in $A$.
1. $|\lambda|\leq\gamma(a)$ for every $\lambda\in\sigma'(a)$.
:::

:::{prf:proof}
(1) Choose $r$ with $\gamma(a)<r<1$. By {prf:ref}`thm-gelfand-radius-limit`, $\|a^n\|\leq Cr^n$ for all $n\geq1$, so the series
converges absolutely. Let $s$ be its sum. Then $as=sa=s-a$, and hence $(1-a)(1+s)=1-a+s-as=1$ and $(1+s)(1-a)=1$. This computation holds
in $A^+$, and in $A$ if $A$ has a unit.

(2) If $|\lambda|>\gamma(a)$, then $\lambda\neq0$ and $\gamma(\lambda^{-1}a)<1$ by {prf:ref}`prop-gelfand-radius-rules`(1). By (1),
$\lambda-a=\lambda(1-\lambda^{-1}a)$ is invertible in $A^+$, so $\lambda\notin\sigma'(a)$ by
{prf:ref}`thm-quasi-spectrum-unitisation`(1).
:::

:::{prf:theorem} Spectral radius formula
:label: thm-spectral-radius-gelfand-radius

Let $A$ be a Banach algebra over $\mathbb{C}$, and let $a\in A$. Then

$$
\gamma(a)=\max\{|\lambda|:\lambda\in\sigma'(a)\}.
$$

If $A$ has a unit $1\neq0$, then $\gamma(a)=\max\{|\lambda|:\lambda\in\sigma(a)\}$.
:::

:::{prf:proof}
If $A$ has a unit $1\neq0$, the second formula is {prf:ref}`prop-spectral-radius`, together with
{prf:ref}`thm-gelfand-radius-limit`(1); the maximum exists because $\sigma(a)$ is compact and not empty
({prf:ref}`thm-spectrum-compact`). For the first formula, apply this to the Banach algebra $A^+$ of
{prf:ref}`prop-l1-unitisation`. The inclusion of $A$ in $A^+$ is isometric, so the Gelfand radius of $a$ is the same in both
algebras, and $\sigma'_A(a)=\sigma_{A^+}(a)$ by {prf:ref}`thm-quasi-spectrum-unitisation`(1).
:::

An element $a$ of a Banach algebra is called *quasi-nilpotent* if $\gamma(a)=0$. By the theorem, an element of a complex Banach
algebra is quasi-nilpotent if and only if $\sigma'(a)=\{0\}$.

:::{prf:proposition} The resolvent as a function
:label: prop-resolvent-derivative

Let $A$ be a Banach algebra over $\mathbb{F}$ with a unit, and let $a\in A$. The resolvent set $\rho(a)$ is an open subset of
$\mathbb{F}$, the resolvent $R_a\colon\rho(a)\to A$ is differentiable with

$$
R_a'(\lambda)=-R_a(\lambda)^2,
$$

and $R_a(\lambda)\to0$ as $|\lambda|\to\infty$.
:::

:::{prf:proof}
The set $\rho(a)$ is open by {prf:ref}`thm-quasi-spectrum-compact`(2). Inversion is continuous on the set of the invertible elements of
$A$ ({prf:ref}`prop-gelfand-ring-examples`), so $R_a$ is continuous. By {prf:ref}`lem-resolvent-identities`(2),

$$
\frac{R_a(\mu)-R_a(\lambda)}{\mu-\lambda}=-R_a(\mu)R_a(\lambda)
$$

for $\lambda\neq\mu$ in $\rho(a)$, and the right side converges to $-R_a(\lambda)^2$ as $\mu\to\lambda$. If $|\lambda|>\|a\|$, then
$R_a(\lambda)=\lambda^{-1}(1-\lambda^{-1}a)^{-1}$. As $|\lambda|\to\infty$, $1-\lambda^{-1}a\to1$, so $(1-\lambda^{-1}a)^{-1}\to1$ and
$R_a(\lambda)\to0$.
:::

:::{prf:theorem} Upper semicontinuity of the spectrum
:label: thm-spectrum-semicontinuous

Let $A$ be a Banach algebra over $\mathbb{F}$, let $a\in A$, and let $U$ be an open subset of $\mathbb{F}$.

1. If $\sigma'(a)\subseteq U$, then there is $\delta>0$ such that $\sigma'(b)\subseteq U$ for all $b\in A$ with $\|b-a\|<\delta$.
1. If $A$ has a unit and $\sigma(a)\subseteq U$, then there is $\delta>0$ such that $\sigma(b)\subseteq U$ for all $b\in A$ with
   $\|b-a\|<\delta$.
:::

:::{prf:proof}
(2) The resolvent $R_a$ is continuous on the closed set $\mathbb{F}\setminus U$ and tends to $0$ at infinity
({prf:ref}`prop-resolvent-derivative`), so there is $M>0$ with $\|R_a(\lambda)\|\leq M$ for all $\lambda\in\mathbb{F}\setminus U$.
Let $\delta=1/M$ and $\|b-a\|<\delta$. For $\lambda\in\mathbb{F}\setminus U$ we have

$$
\lambda1-b=(\lambda1-a)\bigl(1-R_a(\lambda)(b-a)\bigr),
$$

and $\|R_a(\lambda)(b-a)\|<1$. So $\lambda1-b$ is a product of two invertible elements, and $\lambda\notin\sigma(b)$.

(1) By {prf:ref}`thm-quasi-spectrum-unitisation`(1) and {prf:ref}`prop-l1-unitisation`, this is (2) for the Banach algebra
$A^+$, restricted to elements of $A$.
:::

:::{prf:example} A rotation and two kinds of shifts
:label: ex-gelfand-radius

1. In the algebra $M_2(\mathbb{R})$ with the operator norm of the Euclidean plane, let $J$ be the rotation by a right angle. Then
   $J^2=-1$, and $(\lambda-J)(\lambda+J)=\lambda^2+1\neq0$ for every $\lambda\in\mathbb{R}$. So $\sigma(J)=\emptyset$ and
   $\sigma'(J)=\{0\}$, while $\|J^n\|=1$ for all $n$ and $\gamma(J)=1$. {prf:ref}`thm-spectral-radius-gelfand-radius` fails for real
   scalars.
1. In the algebra $B(\ell^2)$, let $V$ be the operator with $Ve_n=2^{-n}e_{n+1}$ for $n\geq0$, where $e_0,e_1,\dots$ is the standard
   orthonormal basis. Then $V^n$ maps $e_k$ to $2^{-(k+(k+1)+\dots+(k+n-1))}e_{k+n}$, so $\|V^n\|=2^{-n(n-1)/2}$ and
   $\gamma(V)=\lim_n2^{-(n-1)/2}=0$. So $V$ is quasi-nilpotent, but no power of $V$ is $0$.
1. Let $(e_n)_{n\in\mathbb{Z}}$ be the standard orthonormal basis of $\ell^2(\mathbb{Z})$. In the algebra $B(\ell^2(\mathbb{Z}))$ and
   for $0\leq\varepsilon\leq1$, let $S_\varepsilon$ be the operator with $S_\varepsilon e_0=\varepsilon e_1$ and
   $S_\varepsilon e_n=e_{n+1}$ for $n\neq0$. Then $\|S_\varepsilon-S_0\|=\varepsilon$. The operator $S_0$ is not injective, so
   $0\in\sigma(S_0)$. For $\varepsilon>0$ let $D$ be the invertible operator with $De_n=\varepsilon e_n$ for $n\geq1$ and $De_n=e_n$ for
   $n\leq0$. Then $S_\varepsilon=DS_1D^{-1}$, so $\sigma(S_\varepsilon)=\sigma(S_1)$. The operator $S_1$ is invertible, and
   $\|S_1\|=\|S_1^{-1}\|=1$, so $\sigma(S_1)$ is contained in the unit circle. Thus the point $0$ of $\sigma(S_0)$ is not close to any
   point of $\sigma(S_\varepsilon)$, for any $\varepsilon>0$. The spectrum of an element can become much smaller under a small change of
   the element, and {prf:ref}`thm-spectrum-semicontinuous` has no counterpart in the other direction.
:::

% history

Gelfand proved the formula for the spectral radius in 1941, for commutative complex Banach algebras with a unit, in the form
$\lim\|x^n\|^{1/n}=\max|x(M)|$, where $M$ runs over the maximal ideals (Satz 8$'$ of {cite}`Gelfand1941`). A special case is contained in a
paper of Beurling of 1938, as Rudin and Dales point out (Appendix B, notes on Chapter 10 of {cite}`Rudin1991`, Notes 2.3.41 of {cite}`Dales2000`).

That the resolvent is an analytic function of its parameter was proved by Nagumo in 1936, for all $\lambda$ for which it exists
(Hilfssatz 14 of {cite}`Nagumo1936`). Newburgh proved the upper semicontinuity of the spectrum in 1951, and showed that the
spectrum is continuous at every element whose spectrum is totally disconnected (Theorem 1, p. 166, and Theorem 3, p. 168 of
{cite}`Newburgh1951`). Rudin refers to an example of Kakutani, given in Rickart's book, for the fact that the spectrum is not a
continuous function of the element (Appendix B, notes on Chapter 10 of {cite}`Rudin1991`). Dales gives further results and references on the
continuity of the spectrum (Section 2.4 and Notes 2.4.40 of {cite}`Dales2000`).

% formalisation-note

The Gelfand radius and its rules are formalised in Mathlib, in the file `Mathlib/Analysis/Normed/Algebra/GelfandRadius.lean` by
Thomas Browning, which gives it this name. The spectral radius formula and the derivative of the resolvent are in
`Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean`, and the bounds for the spectrum, the behaviour of the resolvent at infinity,
and the upper semicontinuity in `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, both by Jireh Loreaux. Mathlib states the spectral
radius formula for algebras with a unit. The case without a unit is linked to Tau Ceti, to
the file `TauCeti/Analysis/Normed/Algebra/GelfandRadius.lean`.
