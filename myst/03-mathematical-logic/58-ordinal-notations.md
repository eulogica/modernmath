---
description: "Ordinal notations below ε₀ in Cantor normal form, their comparison and arithmetic, fundamental sequences for limit ordinals, and the fast-growing hierarchy."
---
(sec-ordinal-notations)=
# Ordinal notations and fundamental sequences

Every ordinal below $\varepsilon_0$, the least solution of
$\omega^\varepsilon=\varepsilon$, is a finite sum of powers of $\omega$ whose exponents
are smaller ordinals. Writing the exponents in the same way, one obtains a finite
expression for the ordinal, and the comparison and the arithmetic of ordinals become
computations with expressions. The same expressions supply for every limit ordinal
$\lambda<\varepsilon_0$ a definite increasing sequence with the supremum $\lambda$, and
with these sequences functions $\mathbb{N}\to\mathbb{N}$ of faster and faster growth are
defined by recursion along $\varepsilon_0$. This page sets out the notations and their
values ({prf:ref}`def-ordinal-notation` and
{prf:ref}`thm-ordinal-notation-values`); their comparison
({prf:ref}`prop-ordinal-notation-comparison`); their arithmetic
({prf:ref}`prop-cantor-normal-form-arithmetic`,
{prf:ref}`def-ordinal-notation-arithmetic`,
{prf:ref}`thm-ordinal-notation-arithmetic`, and
{prf:ref}`ex-ordinal-notation`); fundamental sequences of arbitrary ordinals
({prf:ref}`def-fundamental-sequence` and {prf:ref}`thm-fundamental-sequences`)
and the standard ones below $\varepsilon_0$
({prf:ref}`def-fundamental-sequence-cantor`,
{prf:ref}`thm-fundamental-sequence-cantor`, and
{prf:ref}`prop-fundamental-sequence-notation`); and the fast-growing hierarchy
({prf:ref}`def-fast-growing-hierarchy`,
{prf:ref}`prop-fast-growing-values`,
{prf:ref}`thm-fast-growing-domination`, and
{prf:ref}`rem-fast-growing-conventions`).

Greek letters denote ordinals, and their sums, products, and powers are those of ordinal
arithmetic ({prf:ref}`def-ordinal-arithmetic`). Every ordinal $\alpha\geq1$ has
exactly one representation $\alpha=\omega^\gamma n+\rho$ with $1\leq n<\omega$ and
$\rho<\omega^\gamma$, where $\gamma=\log_\omega\alpha$
({prf:ref}`thm-ordinal-division`(3)); repeated for $\rho$, this gives the Cantor normal
form of $\alpha$ to the base $\omega$ ({prf:ref}`thm-cantor-normal-form`), which is
meant when no base is mentioned. For a function $f\colon\mathbb{N}\to\mathbb{N}$ the
$n$-th iterate is $f^n$, so that $f^0(x)=x$ and $f^{n+1}(x)=f(f^n(x))$.

(sec-ordinal-notation-values)=
## Notations and their values

:::{prf:definition} Ordinal notation, value, normal form
:label: def-ordinal-notation

The *ordinal notations* are the finite expressions that are built by the following
rules: the symbol $0$ is a notation, and if $e$ and $a$ are notations and $n\geq1$ is a
natural number, then the triple $\langle e,n,a\rangle$ is a notation. Every notation
different from $0$ is $\langle e,n,a\rangle$ for exactly one triple, so functions of
notations are defined by recursion on the construction of the notation. The *value*
$\operatorname{val}(a)$ of a notation $a$ is the ordinal defined by
$$
\operatorname{val}(0)=0,\qquad
\operatorname{val}(\langle e,n,a\rangle)=
\omega^{\operatorname{val}(e)}n+\operatorname{val}(a).
$$
The notation $0$ is in *normal form*, and $\langle e,n,a\rangle$ is in normal form if
$e$ and $a$ are in normal form and
$\operatorname{val}(a)<\omega^{\operatorname{val}(e)}$.

For $n\geq1$ let $\underline{n}=\langle0,n,0\rangle$, and let $\underline{0}=0$ and
$\underline{\omega}=\langle\underline{1},1,0\rangle$. These notations are in normal form,
with the values $n$ and $\omega$.
:::

:::{prf:theorem} Notations for the ordinals below $\varepsilon_0$
:label: thm-ordinal-notation-values

1. Let $a=\langle e_1,n_1,\langle e_2,n_2,\dots\langle e_k,n_k,0\rangle\dots\rangle
  \rangle$ with $k\geq1$. The notation $a$ is in normal form if and only if
   $e_1,\dots,e_k$ are in normal form and
   $\operatorname{val}(e_1)>\dots>\operatorname{val}(e_k)$, and in this case
   $$
   \operatorname{val}(a)=\omega^{\operatorname{val}(e_1)}n_1+\dots+
   \omega^{\operatorname{val}(e_k)}n_k
   $$
   is the Cantor normal form of $\operatorname{val}(a)$.
1. The value of every notation is smaller than $\varepsilon_0$, and for every ordinal
   $\alpha<\varepsilon_0$ there is exactly one notation in normal form with the value
   $\alpha$.
1. The notations in normal form, ordered by
   $\operatorname{val}(a)<\operatorname{val}(b)$, are a well-ordered set of order type
   $\varepsilon_0$.

:::

:::{prf:proof}
(1) This is shown by induction on $k$. For $k=1$ the condition
$\operatorname{val}(0)<\omega^{\operatorname{val}(e_1)}$ is satisfied. Let $k\geq2$ and
$a=\langle e_1,n_1,a'\rangle$. If $a'$ is in normal form, then its value has the Cantor
normal form with the first exponent $\operatorname{val}(e_2)$, so
$\operatorname{val}(a')<\omega^{\operatorname{val}(e_1)}$ if and only if
$\operatorname{val}(e_2)<\operatorname{val}(e_1)$ by
{prf:ref}`thm-cantor-normal-form`(2).

(2) The ordinal $\varepsilon_0=\omega^{\varepsilon_0}$ is additively principal by
{prf:ref}`thm-additively-principal`. If $\operatorname{val}(e)$ and
$\operatorname{val}(a)$ are smaller than $\varepsilon_0$, then so are
$\omega^{\operatorname{val}(e)}<\omega^{\varepsilon_0}=\varepsilon_0$, its multiple
$\omega^{\operatorname{val}(e)}n$ by {prf:ref}`prop-additively-principal-rules`(2)
and the value of $\langle e,n,a\rangle$. By induction on the construction every value is
smaller than $\varepsilon_0$.

Existence is shown by induction on $\alpha$. The ordinal $0$ is the value of $0$. Let
$1\leq\alpha<\varepsilon_0$ and write $\alpha=\omega^\gamma n+\rho$ with $1\leq n<\omega$
and $\rho<\omega^\gamma\leq\alpha$. Then $\gamma\leq\omega^\gamma\leq\alpha$. If $\gamma$
were equal to $\alpha$, then $\omega^\alpha\leq\alpha$, and $\varepsilon_0\leq\alpha$ by
{prf:ref}`prop-epsilon-numbers`(3). So $\gamma,\rho<\alpha$, and by the induction
hypothesis there are notations $e$ and $a$ in normal form with the values $\gamma$ and
$\rho$. The notation $\langle e,n,a\rangle$ is in normal form and has the value $\alpha$.

Uniqueness is shown by induction on the construction of one of the two notations. A
notation $\langle e,n,a\rangle$ has a value $\geq\omega^{\operatorname{val}(e)}\geq1$, so
$0$ is the only notation with the value $0$. Let $\langle e,n,a\rangle$ and
$\langle f,m,b\rangle$ be in normal form with the same value. By the uniqueness in
{prf:ref}`thm-ordinal-division`(3),
$\operatorname{val}(e)=\operatorname{val}(f)$, $n=m$, and
$\operatorname{val}(a)=\operatorname{val}(b)$. By the induction hypothesis $e=f$ and
$a=b$.

(3) By (2) the function $\operatorname{val}$ is an isomorphism from this ordered set onto
the ordinal $\varepsilon_0$.
:::

:::{prf:proposition} Comparison of notations
:label: prop-ordinal-notation-comparison

Let $a$ and $b$ be notations in normal form.

1. If $a=0$, then $\operatorname{val}(a)<\operatorname{val}(b)$ if and only if
   $b\neq0$. If $a=\langle e,n,a'\rangle$ and $b=\langle f,m,b'\rangle$, then
   $\operatorname{val}(a)<\operatorname{val}(b)$ if and only if
   $\operatorname{val}(e)<\operatorname{val}(f)$, or $e=f$ and $n<m$, or $e=f$, $n=m$, and
   $\operatorname{val}(a')<\operatorname{val}(b')$.
1. Exactly one of the three relations
   $\operatorname{val}(a)<\operatorname{val}(b)$, $a=b$, and
   $\operatorname{val}(b)<\operatorname{val}(a)$ holds. By (1) it is found by a recursion on
   the two expressions, without computing ordinals.
1. Let $c$ and $d$ be notations and $k\geq1$. The notation $\langle c,k,d\rangle$ is in
   normal form if and only if $c$ and $d$ are in normal form and either $d=0$ or
   $d=\langle f,m,d'\rangle$ with $\operatorname{val}(f)<\operatorname{val}(c)$. So it can be
   decided by a recursion on the expression whether a notation is in normal form.
:::

:::{prf:proof}
(1) The value of $b$ is $0$ only for $b=0$. Let $a=\langle e,n,a'\rangle$ and
$b=\langle f,m,b'\rangle$. If $\operatorname{val}(e)<\operatorname{val}(f)$, then
$\operatorname{val}(a)<\omega^{\operatorname{val}(e)+1}\leq
\omega^{\operatorname{val}(f)}\leq\operatorname{val}(b)$ by
{prf:ref}`prop-ordinal-division-rules`(5). If $e=f$ and $n<m$, then
$\operatorname{val}(a)<\omega^{\operatorname{val}(e)}(n+1)\leq
\omega^{\operatorname{val}(e)}m\leq\operatorname{val}(b)$. If $e=f$ and $n=m$, then
$\operatorname{val}(a)<\operatorname{val}(b)$ if and only if
$\operatorname{val}(a')<\operatorname{val}(b')$. By
{prf:ref}`thm-ordinal-notation-values`(2),
$\operatorname{val}(e)=\operatorname{val}(f)$ only for $e=f$. So in the remaining cases
$\operatorname{val}(f)<\operatorname{val}(e)$, or $e=f$ and $m<n$, and
$\operatorname{val}(b)<\operatorname{val}(a)$ by what was shown.

(2) If the values of $a$ and $b$ are equal, then $a=b$ by
{prf:ref}`thm-ordinal-notation-values`(2). In (1) the comparison of $a$ and $b$ is
reduced to the comparison of the parts $e$, $f$ and $a'$, $b'$ of the expressions and to
that of $n$ and $m$.

(3) This follows from {prf:ref}`thm-ordinal-notation-values`(1), and the relation
$\operatorname{val}(f)<\operatorname{val}(c)$ is decided by (2).
:::

(sec-ordinal-notation-arithmetic)=
## Arithmetic of notations

:::{prf:proposition} Arithmetic with Cantor normal forms
:label: prop-cantor-normal-form-arithmetic

Let $\alpha=\omega^\varepsilon n+\rho$ and $\beta=\omega^\varphi m+\sigma$ with ordinals
$\varepsilon$ and $\varphi$, natural numbers $n,m\geq1$, $\rho<\omega^\varepsilon$, and
$\sigma<\omega^\varphi$.

1. If $\varepsilon<\varphi$, then $\alpha+\beta=\beta$. If $\varepsilon=\varphi$, then
   $\alpha+\beta=\omega^\varepsilon(n+m)+\sigma$.
1. Let $\beta\leq\alpha$. If $\varphi<\varepsilon$, then $\alpha-\beta=\alpha$. If
   $\varphi=\varepsilon$ and $m<n$, then $\alpha-\beta=\omega^\varepsilon(n-m)+\rho$. If
   $\varphi=\varepsilon$ and $m=n$, then $\sigma\leq\rho$ and $\alpha-\beta=\rho-\sigma$.
1. $\alpha k=\omega^\varepsilon(nk)+\rho$ for every natural number $k\geq1$, and
   $\alpha\omega^\gamma=\omega^{\varepsilon+\gamma}$ for every ordinal $\gamma\geq1$.
1. If $\varepsilon\geq1$ and $\lambda$ is a limit ordinal, then
   $\alpha^\lambda=\omega^{\varepsilon\lambda}$. If $k\geq2$ is a natural number and
   $\gamma$ is an ordinal, then $k^{\omega\gamma}=\omega^\gamma$.
1. Let $\gamma$ be an ordinal. The power $\omega^\gamma$ divides $\alpha$ if and only if
   $\gamma\leq\varepsilon$ and $\omega^\gamma$ divides $\rho$.
:::

:::{prf:proof}
By {prf:ref}`prop-additively-principal-rules`(1), $\xi+\eta=\eta$ whenever
$\xi<\omega^\gamma\leq\eta$. This rule is called absorption here.

(1) If $\varepsilon<\varphi$, then
$\alpha<\omega^{\varepsilon+1}\leq\omega^\varphi\leq\beta$ by
{prf:ref}`prop-ordinal-division-rules`(5). If $\varepsilon=\varphi$, then
$\rho<\omega^\varepsilon\leq\beta$, so
$\alpha+\beta=\omega^\varepsilon n+\beta=\omega^\varepsilon(n+m)+\sigma$. Both cases use
absorption.

(2) If $\varphi<\varepsilon$, then $\beta+\alpha=\alpha$ by (1). Let
$\varphi=\varepsilon$. If $m<n$, then $\sigma<\omega^\varepsilon\leq
\omega^\varepsilon(n-m)$, so by absorption
$\beta+\omega^\varepsilon(n-m)+\rho=\omega^\varepsilon m+\omega^\varepsilon(n-m)+\rho=
\alpha$. If $m=n$, then $\beta\leq\alpha$ gives $\sigma\leq\rho$, and
$\beta+(\rho-\sigma)=\omega^\varepsilon n+\rho=\alpha$.

(3) By absorption $\rho+\omega^\varepsilon n=\omega^\varepsilon n$, so the first equality
is {prf:ref}`prop-limit-ordinal-arithmetic`(4) for the ordinals
$\omega^\varepsilon n$, $\rho$, and $k-1$. For the second let $\gamma=1+\gamma'$. Since
$(n+1)\omega=\omega$ by {prf:ref}`prop-omega-arithmetic`(2),
$(n+1)\omega^\gamma=\omega^\gamma$. As
$\omega^\varepsilon\leq\alpha\leq\omega^\varepsilon(n+1)$,
$$
\omega^{\varepsilon+\gamma}=\omega^\varepsilon\omega^\gamma\leq\alpha\omega^\gamma\leq
\omega^\varepsilon(n+1)\omega^\gamma=\omega^{\varepsilon+\gamma}.
$$

(4) One has $\omega^\varepsilon\leq\alpha<\omega^{\varepsilon+1}$. As $\varepsilon\geq1$,
$\varepsilon+1\leq\varepsilon2$, hence
$\alpha^j\leq\omega^{(\varepsilon+1)j}\leq\omega^{\varepsilon(2j)}\leq
\omega^{\varepsilon\omega}$ for every natural number $j$. So
$\alpha^\omega\leq\omega^{\varepsilon\omega}=
(\omega^\varepsilon)^\omega\leq\alpha^\omega$. By
{prf:ref}`prop-omega-arithmetic`(4) there is $\gamma$ with $\lambda=\omega\gamma$,
and $\alpha^\lambda=(\alpha^\omega)^\gamma=(\omega^{\varepsilon\omega})^\gamma=
\omega^{\varepsilon\lambda}$. If $k\geq2$, then $k^\omega=\omega$ by
{prf:ref}`prop-omega-arithmetic`(2), so
$k^{\omega\gamma}=(k^\omega)^\gamma=\omega^\gamma$.

(5) If $\gamma\leq\varepsilon$, then $\omega^\gamma$ divides
$\omega^\varepsilon=\omega^\gamma\omega^{\varepsilon-\gamma}$ and its multiple
$\omega^\varepsilon n$, and it divides $\alpha$ if and only if it divides $\rho$, by
{prf:ref}`prop-ordinal-division-rules`(3). If $\omega^\gamma$ divides $\alpha$,
then $\omega^\gamma\leq\alpha$, hence $\gamma\leq\log_\omega\alpha=\varepsilon$ by
{prf:ref}`prop-ordinal-division-rules`(3) and (4).
:::

:::{prf:definition} Arithmetic of notations
:label: def-ordinal-notation-arithmetic

For notations $a$ and $b$ the notations $a+b$, $a-b$, and $a\cdot b$ are defined by recursion
on the construction, and so is $a^b$ if $a$ and $b$ are in normal form. If $a$ and $b$ are
in normal form, then so are all notations that occur, see also
{prf:ref}`thm-ordinal-notation-arithmetic`, and their values are compared by means of
{prf:ref}`prop-ordinal-notation-comparison`, without computing ordinals.

*Sum.* $0+b=b$. If $a=\langle e,n,a'\rangle$, let $c=a'+b$. If $c=0$, then
$a+b=\langle e,n,0\rangle$. If $c=\langle f,m,d\rangle$, then
$$
a+b=
\begin{cases}
c & \text{if }\operatorname{val}(e)<\operatorname{val}(f),\\
\langle e,n+m,d\rangle & \text{if }\operatorname{val}(e)=\operatorname{val}(f),\\
\langle e,n,c\rangle & \text{if }\operatorname{val}(f)<\operatorname{val}(e).
\end{cases}
$$

*Difference.* $0-b=0$ and $a-0=a$. If $a=\langle e,n,a'\rangle$ and
$b=\langle f,m,b'\rangle$, then
$$
a-b=
\begin{cases}
0 & \text{if }\operatorname{val}(e)<\operatorname{val}(f),\\
0 & \text{if }\operatorname{val}(e)=\operatorname{val}(f)\text{ and }n<m,\\
a'-b' & \text{if }\operatorname{val}(e)=\operatorname{val}(f)\text{ and }n=m,\\
\langle e,n-m,a'\rangle &
\text{if }\operatorname{val}(e)=\operatorname{val}(f)\text{ and }m<n,\\
a & \text{if }\operatorname{val}(f)<\operatorname{val}(e).
\end{cases}
$$

*Product.* $0\cdot b=0$ and $a\cdot0=0$. If $a=\langle e,n,a'\rangle$ and
$b=\langle f,m,b'\rangle$, then
$$
a\cdot b=
\begin{cases}
\langle e,nm,a'\rangle & \text{if }f=0,\\
\langle e+f,m,a\cdot b'\rangle & \text{if }f\neq0.
\end{cases}
$$

*Power.* Let $a$ and $b$ be in normal form. By
{prf:ref}`thm-ordinal-notation-values`(1) the exponents of the terms of $b$ are
decreasing, so only the last term can have the exponent $0$. Let
$k\in\mathbb{N}$ be the coefficient of this term, or $0$ if there is none; let $b_0$ be $b$
without this term, and let $q$ be the notation that is obtained from $b_0$ by replacing
every exponent $f$ of $b_0$ by $f-\underline{1}$. Then
$$
a^b=
\begin{cases}
\underline{1} & \text{if }b=0\text{ or }a=\underline{1},\\
0 & \text{if }a=0\text{ and }b\neq0,\\
\langle q,n^k,0\rangle & \text{if }a=\underline{n}\text{ with }n\geq2,\\
\langle e\cdot b_0,1,0\rangle\cdot a\cdots a\ \ (k\text{ factors }a) &
\text{if }a=\langle e,n,a'\rangle\text{ with }e\neq0.
\end{cases}
$$
The factors in the last line are multiplied one after the other, from the left.
:::

:::{prf:theorem} Correctness of the arithmetic of notations
:label: thm-ordinal-notation-arithmetic

Let $a$ and $b$ be notations in normal form. The notations $a+b$, $a-b$, $a\cdot b$, and
$a^b$ are in normal form. One has
$$
\operatorname{val}(a+b)=\operatorname{val}(a)+\operatorname{val}(b),\qquad
\operatorname{val}(a\cdot b)=\operatorname{val}(a)\operatorname{val}(b),\qquad
\operatorname{val}(a^b)=\operatorname{val}(a)^{\operatorname{val}(b)}.
$$
If $\operatorname{val}(b)\leq\operatorname{val}(a)$, then
$\operatorname{val}(a-b)=\operatorname{val}(a)-\operatorname{val}(b)$, and if
$\operatorname{val}(a)\leq\operatorname{val}(b)$, then $a-b=0$.
:::

:::{prf:proof}
All inductions are on the construction of the notations. Let
$a=\langle e,n,a'\rangle$ if $a\neq0$ and $b=\langle f,m,b'\rangle$ if $b\neq0$, and write
$\alpha=\operatorname{val}(a)$ and $\beta=\operatorname{val}(b)$.

*Sum.* The case $a=0$ holds. For $a\neq0$ the induction hypothesis says that
$c=a'+b$ is in normal form and has the value $\operatorname{val}(a')+\beta$, so that
$\alpha+\beta=\omega^{\operatorname{val}(e)}n+\operatorname{val}(c)$. If $c=0$, the
statement holds. If $c=\langle f,m,d\rangle$, the value of $a+b$ is correct by
{prf:ref}`prop-cantor-normal-form-arithmetic`(1) in the first two cases and by
definition in the third. In the first case $a+b=c$ is in normal form. In the second
$\operatorname{val}(d)<\omega^{\operatorname{val}(f)}=\omega^{\operatorname{val}(e)}$. In
the third $\operatorname{val}(c)<\omega^{\operatorname{val}(f)+1}\leq
\omega^{\operatorname{val}(e)}$ by {prf:ref}`prop-ordinal-division-rules`(5).

*Difference.* The cases $a=0$ and $b=0$ hold. Let $a,b\neq0$. If
$\operatorname{val}(e)<\operatorname{val}(f)$, or $e=f$ and $n<m$, then $\alpha<\beta$ by
{prf:ref}`prop-ordinal-notation-comparison`(1). In the last two cases of the
definition $\beta<\alpha$ by the same proposition, the value of $a-b$ is correct by
{prf:ref}`prop-cantor-normal-form-arithmetic`(2), and $a-b$ is in normal form. Let
$e=f$ and $n=m$. Then $\beta\leq\alpha$ if and only if
$\operatorname{val}(b')\leq\operatorname{val}(a')$, and in this case
$\alpha-\beta=\operatorname{val}(a')-\operatorname{val}(b')$ by
{prf:ref}`prop-cantor-normal-form-arithmetic`(2). So
the statement for $a$ and $b$ follows from the statement for $a'$ and $b'$.

*Product.* The cases $a=0$ and $b=0$ hold. Let $a,b\neq0$, and let $a$ be fixed. If
$f=0$, then $\operatorname{val}(b')<\omega^0=1$, so $b'=0$ and $\beta=m$. The value of
$\langle e,nm,a'\rangle$ is $\alpha m$ by
{prf:ref}`prop-cantor-normal-form-arithmetic`(3). Let $f\neq0$ and
$\varphi=\operatorname{val}(f)$, so that $\varphi\geq1$. By the induction hypothesis
$a\cdot b'$ is in normal form and has the value $\alpha\operatorname{val}(b')$. By
{prf:ref}`prop-cantor-normal-form-arithmetic`(3),
$\alpha\omega^\varphi=\omega^{\operatorname{val}(e)+\varphi}$. Since
$e+f$ has the value $\operatorname{val}(e)+\varphi$, the value of
$\langle e+f,m,a\cdot b'\rangle$ is
$\alpha\omega^\varphi m+\alpha\operatorname{val}(b')=\alpha\beta$. The notation is in normal
form because
$\alpha\operatorname{val}(b')<\alpha\omega^\varphi=\omega^{\operatorname{val}(e)+\varphi}$.

*Power.* By {prf:ref}`thm-ordinal-notation-values`(1), $b_0$ is in normal form and
$\beta=\operatorname{val}(b_0)+k$. Every exponent $f$ of $b_0$ is different from $0$, so
$\operatorname{val}(f)=1+\operatorname{val}(f-\underline{1})$, and
$\omega^{\operatorname{val}(f)}=\omega\,\omega^{\operatorname{val}(f-\underline{1})}$. As
$1+\xi<1+\eta$ implies $\xi<\eta$, the exponents of $q$ are decreasing, so $q$ is in normal
form by the same theorem, and
$\operatorname{val}(b_0)=\omega\operatorname{val}(q)$. If $b=0$, then $\alpha^\beta=1$. If
$\alpha=0$ and $\beta\geq1$, then $\alpha^\beta=0$, and if $\alpha=1$, then
$\alpha^\beta=1$. If $\alpha=n$ is a natural number $n\geq2$, then
$\alpha^\beta=n^{\omega\operatorname{val}(q)}n^k=\omega^{\operatorname{val}(q)}n^k$ by
{prf:ref}`prop-cantor-normal-form-arithmetic`(4), which is the value of
$\langle q,n^k,0\rangle$. In the last case $\varepsilon=\operatorname{val}(e)\geq1$, and
$\lambda=\operatorname{val}(b_0)$ is $0$ or a limit ordinal by
{prf:ref}`prop-omega-arithmetic`(4). So
$\alpha^\beta=\alpha^\lambda\alpha^k=\omega^{\varepsilon\lambda}\alpha^k$, by
{prf:ref}`prop-cantor-normal-form-arithmetic`(4) if $\lambda$ is a limit ordinal. By
the statement for products, $e\cdot b_0$ has the value $\varepsilon\lambda$, and $a^b$ is
in normal form with the value $\omega^{\varepsilon\lambda}\alpha^k$.
:::

:::{prf:example}
:label: ex-ordinal-notation

Let $a=\langle\underline{1},2,\underline{3}\rangle$, with the value $\omega2+3$, and let
$b=\langle\underline{1},1,\underline{2}\rangle$, with the value $\omega+2$. Then
$a+b=\langle\underline{1},3,\underline{2}\rangle$ and
$b+a=\langle\underline{1},3,\underline{3}\rangle$, with the values $\omega3+2$ and
$\omega3+3$. The product $a\cdot b$ is
$\langle\underline{2},1,a\cdot\underline{2}\rangle$ with
$a\cdot\underline{2}=\langle\underline{1},4,\underline{3}\rangle$, so
$(\omega2+3)(\omega+2)=\omega^2+\omega4+3$. For the power $a^b$ one has
$b_0=\underline{\omega}$ and $k=2$, so
$(\omega2+3)^{\omega+2}=\omega^\omega(\omega2+3)(\omega2+3)=
\omega^\omega(\omega^22+\omega6+3)=\omega^{\omega+2}2+\omega^{\omega+1}6+\omega^\omega3$.
:::

(sec-fundamental-sequences)=
## Fundamental sequences

:::{prf:definition} Fundamental sequence
:label: def-fundamental-sequence

Let $\delta$ be an ordinal and let $\operatorname{cf}(\delta)$ be its cofinality. A
*fundamental sequence* for $\delta$ is a strictly increasing function
$s\colon\operatorname{cf}(\delta)\to\delta$ whose set of values is cofinal in $\delta$,
that is, for every $\xi<\delta$ there is $\eta<\operatorname{cf}(\delta)$ with
$\xi\leq s(\eta)$.
:::

:::{prf:theorem} Fundamental sequences
:label: thm-fundamental-sequences

Let $\delta$ be an ordinal.

1. There is a fundamental sequence for $\delta$. The empty function is one for $0$,
   and the function $1\to\delta+1$ with the value $\delta$ is one for $\delta+1$. If
   $\operatorname{cf}(\delta)=\delta$, for example if $\delta$ is a regular cardinal, then
   the identity is one for $\delta$.
1. If $\gamma\leq\operatorname{cf}(\delta)$ is an ordinal and
   $s\colon\gamma\to\delta$ is strictly increasing with a set of values that is cofinal in
   $\delta$, then $\gamma=\operatorname{cf}(\delta)$ and
   $\sup_{\xi<\gamma}(s(\xi)+1)=\delta$. If $\delta$ is a limit ordinal, then also
   $\sup_{\xi<\gamma}s(\xi)=\delta$.
1. If $s$ is a fundamental sequence for $\delta$ and $t$ is a fundamental sequence for
   $\operatorname{cf}(\delta)$, then $s\circ t$ is a fundamental sequence for $\delta$.
1. If $\delta$ is a limit ordinal, $s$ is a fundamental sequence for $\delta$, and $F$ is
   a normal function, then $F\circ s$ is a fundamental sequence for $F(\delta)$.
:::

:::{prf:proof}
(1) Let $\kappa=\operatorname{cf}(\delta)$, and let $\xi\mapsto\alpha_\xi$ be a bijection
from $\kappa$ onto a cofinal subset of $\delta$. Let $B$ be the set of the $\alpha_\xi$
such that $\alpha_\eta<\alpha_\xi$ for every $\eta<\xi$. The
set $B$ is cofinal in $\delta$: if $\zeta<\delta$, let $\xi$ be the least index with
$\zeta\leq\alpha_\xi$; then $\alpha_\eta<\zeta\leq\alpha_\xi$ for $\eta<\xi$, so
$\alpha_\xi\in B$. If $\alpha_\xi,\alpha_\eta\in B$ and $\eta<\xi$, then
$\alpha_\eta<\alpha_\xi$; so $\alpha_\xi\mapsto\xi$ is a strictly increasing map from $B$
to $\kappa$, and $\operatorname{otp}(B)\leq\kappa$ by
{prf:ref}`prop-order-type-comparison`(3). As $B$ is cofinal,
$\kappa\leq|B|\leq\operatorname{otp}(B)$. Hence $\operatorname{otp}(B)=\kappa$, and the
isomorphism $\kappa\to B$ is a fundamental sequence for $\delta$. The other statements hold
because the functions are strictly increasing with cofinal sets of values, with
$\operatorname{cf}(0)=0$ and $\operatorname{cf}(\delta+1)=1$.

(2) The set of values of $s$ is cofinal in $\delta$ and has the cardinality $|\gamma|$. So
$\operatorname{cf}(\delta)\leq|\gamma|\leq\gamma\leq\operatorname{cf}(\delta)$. One has
$s(\xi)+1\leq\delta$ for $\xi<\gamma$, and if $\zeta<\delta$, there is $\xi<\gamma$ with
$\zeta\leq s(\xi)<s(\xi)+1$; so the supremum of the ordinals $s(\xi)+1$ is $\delta$. If
$\delta$ is a limit ordinal and $\zeta<\delta$, then $\zeta+1<\delta$, so there is
$\xi<\gamma$ with $\zeta<\zeta+1\leq s(\xi)$, and $\sup_{\xi<\gamma}s(\xi)=\delta$.

(3) Let $\kappa=\operatorname{cf}(\delta)$. The function
$s\circ t\colon\operatorname{cf}(\kappa)\to\delta$ is strictly increasing, and its set of
values is cofinal: if $\zeta<\delta$, there are $\xi<\kappa$ with $\zeta\leq s(\xi)$ and
$\eta<\operatorname{cf}(\kappa)$ with $\xi\leq t(\eta)$, so
$\zeta\leq s(\xi)\leq s(t(\eta))$. As $\kappa$ is cofinal in itself,
$\operatorname{cf}(\kappa)\leq|\kappa|=\kappa$. So (2) applies.

(4) The function $F\circ s\colon\operatorname{cf}(\delta)\to F(\delta)$ is strictly
increasing. Let $\zeta<F(\delta)=\sup_{\xi<\delta}F(\xi)$. There is $\xi<\delta$ with
$\zeta<F(\xi)$, and there is $\eta$ with $\xi\leq s(\eta)$, so $\zeta<F(s(\eta))$. So the
set of values is cofinal. By (2) it is enough to show that
$\operatorname{cf}(\delta)\leq\operatorname{cf}(F(\delta))$. Let $C$ be a cofinal subset
of $F(\delta)$ with $|C|=\operatorname{cf}(F(\delta))$. For $\zeta\in C$ let $g(\zeta)$ be
the least $\xi<\delta$ with $\zeta\leq F(\xi)$. The set $g(C)$ is cofinal in $\delta$: if
$\xi<\delta$, then $F(\xi)<F(\delta)$, so there is $\zeta\in C$ with
$F(\xi)\leq\zeta\leq F(g(\zeta))$, and $\xi\leq g(\zeta)$. Hence
$\operatorname{cf}(\delta)\leq|g(C)|\leq|C|$.
:::

:::{prf:definition} Standard fundamental sequences
:label: def-fundamental-sequence-cantor

For every limit ordinal $\lambda<\varepsilon_0$ and every $i\in\mathbb{N}$ an ordinal
$\lambda[i]$ is defined by recursion on $\lambda$. Let $\omega^\gamma n$ be the last term of
the Cantor normal form of $\lambda$ and let $\sigma$ be the ordinal that is obtained from
this normal form when the last coefficient $n$ is replaced by $n-1$, so that
$\lambda=\sigma+\omega^\gamma$. Since $\lambda$ is a limit ordinal, $\gamma\geq1$. Put
$$
\lambda[i]=
\begin{cases}
\sigma+\omega^{\gamma'}(i+1) & \text{if }\gamma=\gamma'+1,\\
\sigma+\omega^{\gamma[i]} & \text{if }\gamma\text{ is a limit ordinal}.
\end{cases}
$$
In the second case $\gamma<\lambda$: one has
$\gamma\leq\omega^\gamma\leq\lambda<\varepsilon_0$, and $\gamma=\omega^\gamma$ is
impossible by {prf:ref}`prop-epsilon-numbers`(3). For example
$\omega[i]=i+1$, $\omega^2[i]=\omega(i+1)$, and $\omega^\omega[i]=\omega^{i+1}$.
:::

:::{prf:theorem} Standard sequences are fundamental
:label: thm-fundamental-sequence-cantor

Let $\lambda<\varepsilon_0$ be a limit ordinal. One has
$\lambda[i]<\lambda[i+1]<\lambda$ for every $i\in\mathbb{N}$, and
$\sup_{i\in\mathbb{N}}\lambda[i]=\lambda$. So $\operatorname{cf}(\lambda)=\omega$, and
$i\mapsto\lambda[i]$ is a fundamental sequence for $\lambda$.
:::

:::{prf:proof}
This is shown by induction on $\lambda$. Write $\lambda=\sigma+\omega^\gamma$ as in
{prf:ref}`def-fundamental-sequence-cantor`. Let $\gamma=\gamma'+1$. The function
$\xi\mapsto\sigma+\omega^{\gamma'}\xi$ is normal by
{prf:ref}`prop-normal-function-basic`(5) and (7), so its values at
$i+1$, for $i\in\mathbb{N}$, are strictly increasing with the supremum
$\sigma+\omega^{\gamma'}\omega=\lambda$. Let $\gamma$ be a limit ordinal. By the induction
hypothesis the ordinals $\gamma[i]$ are strictly increasing with the supremum $\gamma$.
The function $\xi\mapsto\sigma+\omega^\xi$ is normal, so the ordinals
$\lambda[i]=\sigma+\omega^{\gamma[i]}$ are strictly increasing with the supremum
$\sigma+\omega^\gamma=\lambda$, by {prf:ref}`prop-normal-function-basic`(4). In both
cases $\lambda[i]<\lambda[i+1]\leq\lambda$ for every $i$.

The set $\{\lambda[i]:i\in\mathbb{N}\}$ is cofinal in $\lambda$, so
$\operatorname{cf}(\lambda)\leq\aleph_0$. A finite set of ordinals smaller than $\lambda$
is empty or has a greatest element $\mu$, and $\mu+1<\lambda$, so it is not cofinal. Hence
$\operatorname{cf}(\lambda)=\aleph_0=\omega$.
:::

:::{prf:proposition} Computation with notations
:label: prop-fundamental-sequence-notation

Let $a=\langle e,n,a'\rangle$ be a notation in normal form, and let $\alpha$ be its value.
Let $a^-$ be $\langle e,n-1,0\rangle$ if $n\geq2$, and $0$ if $n=1$.

1. Let $a'\neq0$. The ordinal $\alpha$ is a successor ordinal if and only if
   $\operatorname{val}(a')$ is. If $\operatorname{val}(a')=\operatorname{val}(c)+1$ with $c$
   in normal form, then $\alpha=\operatorname{val}(\langle e,n,c\rangle)+1$. If
   $\operatorname{val}(a')$ is a limit ordinal and $c$ is the notation in normal form of
   $\operatorname{val}(a')[i]$, then
   $\alpha[i]=\operatorname{val}(\langle e,n,c\rangle)$.
1. Let $a'=0$. If $e=0$, then $\alpha=\operatorname{val}(a^-)+1$. If
   $\operatorname{val}(e)=\operatorname{val}(g)+1$ with $g$ in normal form, then $\alpha$ is
   a limit ordinal and $\alpha[i]=\operatorname{val}(a^-+\langle g,i+1,0\rangle)$. If
   $\operatorname{val}(e)$ is a limit ordinal and $g$ is the notation in normal form of
   $\operatorname{val}(e)[i]$, then $\alpha$ is a limit ordinal and
   $\alpha[i]=\operatorname{val}(a^-+\langle g,1,0\rangle)$.

The notations $\langle e,n,c\rangle$ in (1) are in normal form. So there is a recursive
computation that decides for every notation $a$ in normal form whether its value is $0$, a
successor ordinal, or a limit ordinal, and that yields the notation of the predecessor, or,
given $i\in\mathbb{N}$, the notation of $\operatorname{val}(a)[i]$.
:::

:::{prf:proof}
(1) Since $\alpha=\omega^{\operatorname{val}(e)}n+\operatorname{val}(a')$ and
$\operatorname{val}(a')\geq1$, $\alpha$ is a limit ordinal if and only if
$\operatorname{val}(a')$ is, by {prf:ref}`prop-limit-ordinal-arithmetic`(1). In both
cases $\operatorname{val}(c)<\operatorname{val}(a')<\omega^{\operatorname{val}(e)}$, by
{prf:ref}`thm-fundamental-sequence-cantor` in the second, so
$\langle e,n,c\rangle$ is in normal form. For a successor ordinal the statement follows
from the associativity of the sum. Let $\operatorname{val}(a')=\sigma+\omega^\gamma$ be a
limit ordinal, with $\sigma$ and $\gamma$ as in
{prf:ref}`def-fundamental-sequence-cantor`. By
{prf:ref}`thm-ordinal-notation-values`(1) the last term of the normal form of $\alpha$ is
that of $\operatorname{val}(a')$, so
$\alpha=(\omega^{\operatorname{val}(e)}n+\sigma)+\omega^\gamma$ is the corresponding
representation of $\alpha$, and
$\alpha[i]=\omega^{\operatorname{val}(e)}n+\operatorname{val}(a')[i]$.

(2) Here $\alpha=\operatorname{val}(a^-)+\omega^{\operatorname{val}(e)}$, and this is the
representation in {prf:ref}`def-fundamental-sequence-cantor` if
$\operatorname{val}(e)\geq1$; in this case $\omega^{\operatorname{val}(e)}$ and $\alpha$ are
limit ordinals by {prf:ref}`prop-limit-ordinal-arithmetic`(1) and (3). The
statements follow from the definition and from
{prf:ref}`thm-ordinal-notation-arithmetic`.

The computation is a recursion on the construction of $a$. For $a=0$ the value is zero.
By (1) and (2) the result for
$a=\langle e,n,a'\rangle$ is obtained from the results for $a'$ and $e$.
:::

(sec-fast-growing-hierarchy)=
## The fast-growing hierarchy

:::{prf:definition} Fast-growing hierarchy
:label: def-fast-growing-hierarchy

For every ordinal $\alpha<\varepsilon_0$ a function $f_\alpha\colon\mathbb{N}\to\mathbb{N}$
is defined by recursion on $\alpha$:
$$
f_0(n)=n+1,\qquad f_{\alpha+1}(n)=f_\alpha^n(n),\qquad
f_\lambda(n)=f_{\lambda[n]}(n)\ \text{ for a limit ordinal }\lambda,
$$
where $f_\alpha^n$ is the $n$-th iterate of $f_\alpha$. The family
$(f_\alpha)_{\alpha<\varepsilon_0}$ is the *fast-growing hierarchy*. It is extended by
one function: $f_{\varepsilon_0}(n)=f_{\tau_n}(n)$, where $\tau_0=0$ and
$\tau_{n+1}=\omega^{\tau_n}$. By {prf:ref}`prop-epsilon-numbers`(2) the supremum
of the ordinals $\tau_n$ is $\varepsilon_0$. Other conventions are in use, see also
{prf:ref}`rem-fast-growing-conventions`.
:::

:::{prf:proposition} First functions of the hierarchy
:label: prop-fast-growing-values

For every $n\in\mathbb{N}$, $f_1(n)=2n$, $f_2(n)=2^nn$, and $f_\omega(n)=f_{n+1}(n)$. The
first values of $f_{\varepsilon_0}$ are $f_{\varepsilon_0}(0)=1$, $f_{\varepsilon_0}(1)=2$,
and $f_{\varepsilon_0}(2)=2048$.
:::

:::{prf:proof}
One has $f_1(n)=f_0^n(n)=n+n$. Hence $f_1^k(n)=2^kn$ for every $k$, and
$f_2(n)=f_1^n(n)=2^nn$. As $\omega[n]=n+1$, $f_\omega(n)=f_{n+1}(n)$. With
$\tau_0=0$, $\tau_1=1$, and $\tau_2=\omega$ it follows that
$f_{\varepsilon_0}(0)=f_0(0)=1$, $f_{\varepsilon_0}(1)=f_1(1)=2$, and
$f_{\varepsilon_0}(2)=f_\omega(2)=f_3(2)=f_2(f_2(2))=f_2(8)=2^8\cdot8=2048$.
:::

:::{prf:theorem} Growth along the hierarchy
:label: thm-fast-growing-domination

For $\alpha<\varepsilon_0$, define natural numbers $c(\alpha)$ and $h(\alpha)$ by
recursion on its Cantor normal form: $c(0)=h(0)=0$, and if
$\alpha=\omega^{\alpha_1}m_1+\dots+\omega^{\alpha_k}m_k>0$ is in Cantor normal form,
then
$$
c(\alpha)=\max_{1\leq i\leq k}\{m_i,c(\alpha_i)\},\qquad
h(\alpha)=1+\max_{1\leq i\leq k}h(\alpha_i).
$$
Let $\alpha<\beta\leq\varepsilon_0$. Then $f_\alpha(n)<f_\beta(n)$ for every
$n\geq n_0$, where one may take
$$
n_0=\begin{cases}
\max\{2,c(\alpha)\},&\beta<\varepsilon_0,\\
\max\{2,c(\alpha),h(\alpha)+1\},&\beta=\varepsilon_0.
\end{cases}
$$
For each fixed $\alpha$, the first bound is the least $n_0$ that works for all
$\beta$ with $\alpha<\beta<\varepsilon_0$ simultaneously, and the second is the least
that works for all $\beta$ with $\alpha<\beta\leq\varepsilon_0$; for a particular pair
$(\alpha,\beta)$, neither need be the least.
:::

:::{prf:proof}
First, $f_\alpha(x)\geq x+1$ for every $\alpha<\varepsilon_0$ and every $x\geq1$. This holds
for $\alpha=0$, and it passes to limit ordinals. If it holds for $\alpha$, then
$f_\alpha^k(x)\geq x+k$ for every $k$, so $f_{\alpha+1}(x)=f_\alpha^x(x)\geq2x\geq x+1$ for
$x\geq1$.

For a fixed $n\in\mathbb{N}$ an *$n$-step* leads from $\xi+1$ to $\xi$ and from a limit
ordinal $\lambda<\varepsilon_0$ to $\lambda[n]$. Write $\beta\to_n\alpha$ if $\alpha$ is
reached from $\beta$ by finitely many $n$-steps, possibly by none. Every nonzero ordinal
below $\varepsilon_0$ admits a step to a smaller ordinal, so $\beta\to_n0$ for every
$\beta<\varepsilon_0$. For $n\geq1$ and $\beta\to_n\alpha$,
$f_\beta(n)\geq f_\alpha(n)$: the values agree at a limit step, and at a successor step
$f_{\xi+1}(n)=f_\xi^n(n)\geq f_\xi(n)$ by the preceding inequality.

The $n$-steps have two properties. First, if $\sigma=0$ or the last exponent in
the Cantor normal form of $\sigma$ is at least $\gamma$, an $n$-step from
$0<\xi\leq\omega^\gamma$ to $\xi'$ gives the $n$-step from $\sigma+\xi$ to
$\sigma+\xi'$. Indeed, the normal form of the sum is obtained by appending that
of $\xi$ to that of $\sigma$, joining their boundary terms if the exponents agree.
Thus $\sigma+\omega^\gamma\to_n\sigma$, and more generally such a final summand
$\xi$ can be reduced to zero with $\sigma$ held fixed.
Second, $\gamma\to_n\delta$ implies $\sigma+\omega^\gamma\to_n\sigma+\omega^\delta$
under the same hypothesis on $\sigma$. For one step from a successor
$\gamma=\delta+1$, the fundamental sequence gives the step to
$\sigma+\omega^\delta(n+1)$, from which $n$ copies of $\omega^\delta$ can be removed
by the first property. For one step from a limit $\gamma$ the fundamental sequence gives
the step to $\sigma+\omega^{\gamma[n]}$ directly. Since the exponents only decrease
along the steps, the hypothesis on $\sigma$ is preserved, and these two cases prove the
assertion for any finite sequence of steps.

We now prove the *interval property*: whenever $\lambda<\varepsilon_0$ is a limit
ordinal,
$$
\lambda[n]\leq\xi<\lambda
\quad\Longrightarrow\quad c(\xi)\geq n+1\text{ and }\xi\to_n\lambda[n].
$$
Use induction on $\lambda$, writing $\lambda=\sigma+\omega^\gamma$ as in
{prf:ref}`def-fundamental-sequence-cantor`. The hypothesis gives
$\sigma<\xi<\sigma+\omega^\gamma$, so $\xi=\sigma+\rho$ with $0<\rho<\omega^\gamma$,
by comparison of normal forms. Write $\rho=\omega^\eta k+u$ with
$k\geq1$ and $u<\omega^\eta$. If $\gamma=\delta+1$, comparison with
$\lambda[n]=\sigma+\omega^\delta(n+1)$ gives $\eta=\delta$ and $k\geq n+1$. Thus
$c(\xi)\geq n+1$, and $\xi\to_n\lambda[n]$ by removing $u$ and then
$k-(n+1)$ copies of $\omega^\delta$. If $\gamma$ is a limit ordinal, comparison
with $\lambda[n]=\sigma+\omega^{\gamma[n]}$ gives $\gamma[n]\leq\eta<\gamma$.
Since $\gamma<\lambda$, induction gives $c(\eta)\geq n+1$ and
$\eta\to_n\gamma[n]$. Thus $c(\xi)\geq n+1$. Remove $u$ and $k-1$ copies of
$\omega^\eta$ to reach $\sigma+\omega^\eta$, and use the second property of the
steps to reach $\sigma+\omega^{\gamma[n]}=\lambda[n]$. This proves both conclusions.

If $n\geq c(\alpha)$ and $\alpha<\lambda<\varepsilon_0$ for a limit $\lambda$,
the interval property gives $\alpha<\lambda[n]$. Fix
$n\geq\max\{2,c(\alpha)\}$ and $\alpha<\beta<\varepsilon_0$. Starting at $\beta$,
as long as the current ordinal is greater than $\alpha+1$, neither a successor
step nor a limit step can go below $\alpha+1$. Well-foundedness therefore gives
$\beta\to_n\alpha+1$. By the inequality for the function values along the steps,
$$
f_\beta(n)\geq f_{\alpha+1}(n)=f_\alpha^n(n)
\geq f_\alpha(f_\alpha(n))>f_\alpha(n).
$$
The last two inequalities hold because $n\geq2$ and $f_\alpha(x)>x$ for $x\geq1$. This
proves the bound for $\beta<\varepsilon_0$.

For its optimality, we show that if $c(\alpha)>n$, there is a limit ordinal
$\lambda<\varepsilon_0$ with $\lambda[n]\leq\alpha<\lambda$. Use induction
on $\alpha$. If a term of its Cantor normal form has a coefficient $k\geq n+1$,
write $\alpha=\sigma+\omega^\eta k+u$ using that term, with $u<\omega^\eta$.
Put $\lambda=\sigma+\omega^{\eta+1}$. All exponents of $\sigma$ are at least
$\eta+1$, so $\lambda[n]=\sigma+\omega^\eta(n+1)\leq\alpha<\lambda$.
Otherwise some exponent $\gamma$ of $\alpha$ has $c(\gamma)>n$, and
$\gamma<\omega^\gamma\leq\alpha$ by {prf:ref}`prop-epsilon-numbers`(3). By induction
there is a limit ordinal $\delta<\varepsilon_0$ with
$\delta[n]\leq\gamma<\delta$. Let $\sigma$ consist of all the initial terms
of $\alpha$ with exponents at least $\delta$; the remaining summand is nonzero
and its leading exponent is at least $\gamma$ and smaller than $\delta$.
Put $\lambda=\sigma+\omega^\delta$. Then
$\lambda[n]=\sigma+\omega^{\delta[n]}\leq\alpha<\lambda$, as required.
In both cases $\lambda<\varepsilon_0$ since $\varepsilon_0$ is closed under
addition and powers of $\omega$.

For $c(\alpha)\geq3$, take $n=c(\alpha)-1$ and choose such a $\lambda$.
The interval property gives $\alpha\to_n\lambda[n]$, so that
$f_\alpha(n)\geq f_{\lambda[n]}(n)=f_\lambda(n)$. Also $f_\xi(1)=2$ for every
$\xi<\varepsilon_0$, by induction on $\xi$: at a successor the iterate is of
length one, and $f_\lambda(1)=f_{\lambda[1]}(1)$ at a limit $\lambda$.
Thus no smaller threshold works for every $\beta$ strictly between $\alpha$
and $\varepsilon_0$.

To include $\beta=\varepsilon_0$, we show by induction on the normal form that
$\tau_{h(\alpha)}\leq\alpha<\tau_{h(\alpha)+1}$. This holds for $0$. If
$\alpha>0$, all its exponents are smaller than $\tau_{h(\alpha)}$ by induction,
and at least one exponent is at least $\tau_{h(\alpha)-1}$, by the definition
of $h(\alpha)$. Comparison of normal forms yields the two inequalities.
For $n\geq\max\{2,c(\alpha),h(\alpha)+1\}$ we have
$\alpha<\tau_n<\varepsilon_0$ and hence
$f_{\varepsilon_0}(n)=f_{\tau_n}(n)>f_\alpha(n)$ by the bound already proved.
To see that the term $h(\alpha)+1$ is needed when $h(\alpha)=d\geq2$, take $n=d$.
One has $\tau_d\leq\alpha$ and $c(\tau_d)=1$. If $\tau_d<\alpha$ the bound
for ordinals below $\varepsilon_0$ gives $f_{\tau_d}(d)<f_\alpha(d)$; if
$\tau_d=\alpha$ these values agree. In either case,
$f_{\varepsilon_0}(d)=f_{\tau_d}(d)\leq f_\alpha(d)$. Together with the preceding
lower bounds, this shows that $\max\{2,c(\alpha),h(\alpha)+1\}$ is the least threshold
valid for all $\beta$ with $\alpha<\beta\leq\varepsilon_0$.

Even for $\beta=\varepsilon_0$ alone, the condition $n\geq c(\alpha)$
cannot be dropped in general. For any $n\geq2$, take $\alpha=\tau_n[n]$.
From $\tau_2[n]=n+1$ and $\tau_{j+1}[n]=\omega^{\tau_j[n]}$ for $j\geq2$,
we obtain $h(\alpha)=n-1$, $c(\alpha)=n+1$, and
$f_\alpha(n)=f_{\tau_n}(n)=f_{\varepsilon_0}(n)$.

:::

:::{prf:remark} Conventions
:label: rem-fast-growing-conventions

The definitions of this page can be varied in the
following points.

1.  A notation can be written as a finite sequence
   $\langle a_1,\dots,a_k\rangle$ with the value
   $\omega^{|a_1|}+\dots+\omega^{|a_k|}$, where $|a_1|\geq\dots\geq|a_k|$ are the values of
   the terms, so that a term with the coefficient $n$ is written $n$ times. The notations can be
   coded by natural numbers, and the set of the notations and the order of their values
   are then primitive recursive.
1.  The fundamental sequences can be chosen as
   $(\omega^{\gamma+1})_x=\omega^\gamma x$ in place of $\omega^\gamma(x+1)$, so that
   $\omega_x=x$, while the rules for the other limit ordinals are the same.
1. The functions $h_\alpha$ that are defined by the same rules as here, with $h_{\alpha+1}(n)$ the
   $n$-fold iterate at $n$, but with the sequences of (2), differ from the functions $f_\alpha$: the function with the index $\omega$ is
   $n\mapsto h_n(n)$ there and $n\mapsto f_{n+1}(n)$ here.
1.  One can take the same fundamental sequences
   as here, but as the function with the index $\alpha+1$ the function $n\mapsto F_\alpha^{n+1}(n)$, with
   one iteration more. So $F_1(n)=2n+1$, while $f_1(n)=2n$.
1. For $\varepsilon_0$ itself one can take the sequence
   $\omega,\omega^\omega,\dots$, which starts with $\tau_2$ in the notation of
   {prf:ref}`def-fast-growing-hierarchy`.
:::

% history

The normal form of {prf:ref}`thm-cantor-normal-form` for countable ordinals, and the numbers
$\varepsilon$ with $\omega^\varepsilon=\varepsilon$, are due to Cantor (§19, Theorem B, p. 237,
and §20, pp. 242–246 of {cite}`Cantor1897`). The same paper states, for the most part without
proofs, how countable ordinals in normal form are compared, added, subtracted, multiplied, and
raised to powers (§19, pp. 237–238 of {cite}`Cantor1897`). In 1906 Hessenberg proved the rules
for the comparison, the sum, and the product of ordinals of every cardinality (§74, pp. 103–105,
and §78, pp. 109–110 of {cite}`Hessenberg1906`).

Finite expressions for the ordinals below $\varepsilon_0$ were used in 1936 by Gentzen, whose
consistency proof for arithmetic attaches to every derivation a finite decimal fraction from a
set that is well-ordered in the order type $\varepsilon_0$ (§15 of {cite}`Gentzen1936`), as
Buchholz reports (pp. 64 and 84 of {cite}`Buchholz2015`). Church and Kleene treated effective
definitions of ordinals and their functions in 1937 (pp. 11–14 of {cite}`ChurchKleene1937`). A
year later Kleene gave a system of notations that reaches far beyond $\varepsilon_0$, in which
one can decide whether a number is zero, a successor, or a limit, and find its predecessor or a
sequence that converges to it (pp. 150–154 of {cite}`Kleene1938`). For $\varepsilon_0$ this is {prf:ref}`prop-fundamental-sequence-notation`.
In 2005 Manolios and Vroon gave algorithms for the comparison and the arithmetic of notations
for the ordinals below $\varepsilon_0$, with proofs that they are correct and with bounds for
their running times (Sections 4 to 7 of the author version of {cite}`ManoliosVroon2005`).

The hierarchy of functions grew out of the classification of recursive functions. Grzegorczyk
arranged the primitive recursive functions in an increasing sequence of classes in 1953 (pp. 3
and 29 of {cite}`Grzegorczyk1953`). Robbin continued the sequence through the ordinals below
$\omega^\omega$ in a thesis of 1965, and Löb and Wainer extended it in 1970 to all countable
ordinals for which fundamental sequences are given (pp. 39–41 of {cite}`LobWainer1970`). In the
same year Wainer proved that the classes below $\varepsilon_0$ exhaust the ordinal recursive
functions (Theorem 3.8, p. 147 of {cite}`Wainer1970`), and in 1971 Schwichtenberg compared three
constructions of the hierarchy, one of them with the rule $f_{\alpha+1}(n)=f_\alpha^n(n)$
(pp. 62 and 65 of {cite}`Schwichtenberg1971`). The functions concerned are those that Peano
arithmetic proves to be total, by a theorem of Kreisel (p. 61 of {cite}`Schwichtenberg1971`).
Ketonen and Solovay used a variant of the hierarchy in 1981 to find the growth of a function of
Ramsey theory whose totality is not provable there (pp. 268–269 of {cite}`KetonenSolovay1981`).

In slightly different notations, the second and third parts of
{prf:ref}`thm-ordinal-notation-values` are in Pohlers's book (Theorem 3.3.17 and Lemma 3.3.18 of
{cite}`Pohlers2009`), and the coding described in {prf:ref}`rem-fast-growing-conventions`(1) is
found there as well (Section 3.3.1 of {cite}`Pohlers2009`). The fundamental sequences are those
of Section 4.2.1 of {cite}`SchwichtenbergWainer2012` and of Definition 10.6.1 of
{cite}`Pohlers2009`. Odifreddi uses the sequences of {prf:ref}`rem-fast-growing-conventions`(2)
(Definition VIII.7.13, p. 281 of {cite}`Odifreddi1999`) and the functions $h_\alpha$ of its
third part, which are attributed there to Robbin, Constable, Löb and Wainer, and Schwichtenberg
(Definition VIII.9.13, pp. 326–327 of {cite}`Odifreddi1999`). The functions $F_\alpha$ are those
of Schwichtenberg and Wainer (Section 4.2.2 of {cite}`SchwichtenbergWainer2012`). Both books
take the sequence $\omega,\omega^\omega,\dots$ for $\varepsilon_0$ (Section 4.2.3 of
{cite}`SchwichtenbergWainer2012`).

For Odifreddi's functions, eventual domination without strictness is Proposition VIII.9.14, pp.
327–329 of {cite}`Odifreddi1999`. The descent in the proof of
{prf:ref}`thm-fast-growing-domination` is in the book of Schwichtenberg and Wainer, with the
same fundamental sequences: if $\alpha<\beta$ and $c(\alpha)\leq n$, then $\alpha$ lies in a
finite set $\beta[n]$, that is, $\beta\to_n\alpha+1$ (Section 4.2.1, p. 158 of
{cite}`SchwichtenbergWainer2012`); see also Section 3.2.4, equations (18)–(19) of the author
version of {cite}`Schmitz2014`. For their hierarchy they derive the strict inequality for
$n\geq1$ (Section 4.2.2, pp. 162–163 of {cite}`SchwichtenbergWainer2012`). In Wainer's original
hierarchy, whose sequences and functions are different, the function with a smaller index is
strictly below the function with a larger index at every argument larger than a code number of
the smaller index (Lemma 3.2, p. 143 of {cite}`Wainer1970`).

% formalisation-note

The definitions of this page are those of Mathlib. Most statements on this page are formalised
in Mathlib, in the files `Mathlib/SetTheory/Ordinal/Notation.lean` (by Mario Carneiro) and
`Mathlib/SetTheory/Ordinal/FundamentalSequence.lean` (by Violeta Hernández Palacios and Mario
Carneiro). These files do not contain the statement that the notations in normal form represent
all the ordinals below $\varepsilon_0$, in {prf:ref}`thm-ordinal-notation-values`, or the
comparison of the growth of the functions, {prf:ref}`thm-fast-growing-domination`, and only
special cases of {prf:ref}`prop-cantor-normal-form-arithmetic` are separate statements there.
