(sec-trudinger-inequality)=
# Trudinger's inequality

Let $n\ge2$. A function in $W^{1,p}(\mathbb{R}^n)$ is continuous if $p>n$ ({prf:ref}`thm-morrey-inequality`), and it belongs to $L^{np/(n-p)}(\mathbb{R}^n)$ if $p<n$ ({prf:ref}`thm-gagliardo-nirenberg-sobolev`). In the borderline case $p=n$ it belongs to $L^q(\mathbb{R}^n)$ for all finite $q\ge n$ ({prf:ref}`cor-sobolev-embeddings`), but it
need not be bounded. This page shows how large such a function can be. If $u$ has boundary values zero on an open set of finite measure, not only the powers of $|u|$ are integrable there, but also $\exp(c|u|^{n/(n-1)})$ for all $c>0$, and the exponent $n/(n-1)$ is the best possible one. Also, the deviations of $u$ from its means over balls are bounded in the mean.

This page contains:

* unbounded functions in $W^{1,n}$ ({prf:ref}`ex-log-log-sobolev`), which are radial functions as in {prf:ref}`lem-radial-weak-derivative`;
* the Sobolev inequality on sets of finite measure with a constant whose growth in $q$ is known ({prf:ref}`thm-sobolev-finite-measure`);
* Trudinger's inequality ({prf:ref}`thm-trudinger-inequality`), its extension to all multiples of $|u|^{n/(n-1)}$ ({prf:ref}`cor-trudinger-all-multiples`), and examples for larger exponents ({prf:ref}`prop-trudinger-exponent`);
* functions of bounded mean oscillation ({prf:ref}`def-bounded-mean-oscillation`), with the embedding of $W^{1,n}(\mathbb{R}^n)$ ({prf:ref}`thm-sobolev-bmo`) and the example of the logarithm ({prf:ref}`ex-log-bmo`).

**Conventions.** The conventions are those of [](#sec-sobolev-spaces). As on [](#sec-morrey-inequality), $|E|$ is the Lebesgue measure of a measurable set $E\subseteq\mathbb{R}^n$, $\omega_n$ is the measure of the unit ball, $B(x,r)$ is the open ball of centre $x$ and radius $r$, and $u_S$ is the mean of $u$ over $S$. For $n\ge2$ we
write $n'=n/(n-1)$ for the conjugate exponent of $n$.

## Unbounded functions

:::{prf:lemma} Radial functions
:label: lem-radial-weak-derivative

Let $n\ge2$ and $0<R\le\infty$, and let $g\colon(0,R)\to\mathbb{R}$ be continuously differentiable with $\int_0^\varrho|g'(r)|\,r^{n-1}\,dr<\infty$ for all $\varrho<R$. Then $u(x)=g(|x|)$ is weakly differentiable on $B(0,R)$ with $\nabla u(x)=g'(|x|)\,x/|x|$, where $B(0,\infty)=\mathbb{R}^n$. So
$$
\int_{B(0,\varrho)}|\nabla u|^p\,dx=n\omega_n\int_0^\varrho|g'(r)|^p\,r^{n-1}\,dr\qquad\text{for }0<\varrho<R\text{ and }1\le p<\infty.
$$
:::

:::{prf:proof}
The function $u$ is continuously differentiable on $B(0,R)\setminus\{0\}$ with the stated gradient $U$, and $|U|$ is integrable on $B(0,\varrho)$ for $\varrho<R$. First we show that $r^{n-1}g(r)\to0$ as $r\to0$. Fix $\varrho<R$. For $r<\varrho$ we have
$$
r^{n-1}|g(r)|\le r^{n-1}|g(\varrho)|+\int_r^\varrho\Bigl(\frac rt\Bigr)^{n-1}|g'(t)|\,t^{n-1}\,dt,
$$
and the integral tends to $0$ by dominated convergence. In particular $u$ is locally integrable on $B(0,R)$.

Let $\eta\colon\mathbb{R}\to[0,1]$ be an infinitely differentiable function with $\eta(t)=0$ for $t\le1$ and $\eta(t)=1$ for $t\ge2$. For $\varepsilon>0$ the function $u_\varepsilon(x)=\eta(|x|/\varepsilon)u(x)$, with $u_\varepsilon(0)=0$, is continuously differentiable on $B(0,R)$, and
$\nabla u_\varepsilon(x)=\eta(|x|/\varepsilon)U(x)+\varepsilon^{-1}\eta'(|x|/\varepsilon)u(x)\,x/|x|$ for $x\ne0$. For $\varepsilon\to0$ dominated convergence shows that $u_\varepsilon\to u$ and $\eta(|x|/\varepsilon)U\to U$ in $L^1(B(0,\varrho))$ for all $\varrho<R$. With $c=\sup|\eta'|$ the integral of the absolute value of the last term is at most
$$
\frac c\varepsilon\int_{\varepsilon<|x|<2\varepsilon}|u|\,dx=\frac{c\,n\omega_n}\varepsilon\int_\varepsilon^{2\varepsilon}|g(r)|\,r^{n-1}\,dr\le c\,n\omega_n\sup_{\varepsilon<r<2\varepsilon}r^{n-1}|g(r)|,
$$
which tends to $0$. So {prf:ref}`prop-weak-derivative-properties`(2) and (4) give $\nabla u=U$. The formula for the integral follows with polar coordinates.
:::

:::{prf:example} Unbounded functions in $W^{1,n}$
:label: ex-log-log-sobolev

Let $n\ge2$.

1. On $B=B(0,1)$ let $u(x)=\log\log(4/|x|)$. This is $g(|x|)$ for $g(r)=\log\log(4/r)$ with $g'(r)=-1/(r\log(4/r))$, and $|g'(r)|\,r^{n-1}\le r^{n-2}/\log4$ is bounded. So {prf:ref}`lem-radial-weak-derivative` applies, and with $\varrho\to1$ and the substitution $s=\log(4/r)$ it gives
   $$
   \int_B|\nabla u|^n\,dx=n\omega_n\int_0^1\frac{dr}{r\,(\log(4/r))^n}=n\omega_n\int_{\log4}^\infty\frac{ds}{s^n}<\infty.
   $$
   As $0\le u\le\log(4/|x|)$ and all powers of the logarithm are integrable on $B$, we have $u\in W^{1,n}(B)$. But $u(x)\to\infty$ as $x\to0$.
1. On $B(0,\frac12)$ let $u_a(x)=(\log(1/|x|))^a$ with $0<a<1-\frac1n$. The lemma applies as in (1), because $a(\log(1/r))^{a-1}r^{n-2}$ is bounded for $r<\frac12$, and the substitution $s=\log(1/r)$ gives
   $$
   \begin{aligned}
   \int_{B(0,1/2)}|\nabla u_a|^n\,dx&=n\omega_n\int_0^{1/2}\frac{a^n}{r}\Bigl(\log\frac1r\Bigr)^{-n(1-a)}dr\\
   &=n\omega_na^n\int_{\log2}^\infty s^{-n(1-a)}\,ds<\infty,
   \end{aligned}
   $$
   because $n(1-a)>1$. The powers of $u_a$ are integrable as in (1), so $u_a\in W^{1,n}(B(0,\frac12))$, and $u_a(x)\to\infty$ as $x\to0$.

If $\zeta$ is a test function on the ball that is equal to $1$ near $0$, then $\zeta u$ and $\zeta u_a$ belong to $W^{1,n}_0$ of the ball, and their extensions by zero belong to $W^{1,n}(\mathbb{R}^n)$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`). They are not bounded, and no continuous
function is equal to one of them almost everywhere.
:::

## Exponential integrability

The Sobolev inequality of {prf:ref}`thm-gagliardo-nirenberg-sobolev` was proved by integration along lines parallel to the axes. Integration along all lines through a point leads to a bound by the potential of $|\nabla u|$ that was studied in {prf:ref}`lem-riesz-potential-bounds`, and it gives better control of the constants as $q\to\infty$.

:::{prf:lemma} Bound by the potential of the gradient
:label: lem-potential-representation

Let $\Omega$ have finite measure, and let $u\in W^{1,1}_0(\Omega)$. For almost all $x\in\Omega$ we have
$$
|u(x)|\le\frac1{n\omega_n}\int_\Omega|x-y|^{1-n}\,|\nabla u(y)|\,dy.
$$
:::

:::{prf:proof}
First let $u$ be a test function on $\Omega$ and $x\in\mathbb{R}^n$. For a unit vector $\omega$ we have $u(x)=-\int_0^\infty\omega\cdot\nabla u(x+r\omega)\,dr$, so $|u(x)|\le\int_0^\infty|\nabla u(x+r\omega)|\,dr$. We integrate over the unit sphere, whose area is $n\omega_n$, and use polar coordinates $y=x+r\omega$. For the general case let $(u_k)$ be a
sequence of test functions that converges to $u$ in $W^{1,1}(\Omega)$. By {prf:ref}`lem-riesz-potential-bounds`(2) with $p=q=1$ the integrals $\int_\Omega|x-y|^{1-n}|\nabla u_k(y)|\,dy$ converge in $L^1(\Omega)$ to those with $u$ in place of $u_k$. So the inequality for $u_k$ gives the one for $u$ along a subsequence that converges almost everywhere.
:::

:::{prf:theorem} Sobolev inequality on sets of finite measure
:label: thm-sobolev-finite-measure

Let $\Omega$ have finite measure, and let $1\le p<\infty$ and $p\le q\le\infty$ be such that $\delta=\frac1p-\frac1q$ satisfies $\delta<\frac1n$. For all $u\in W^{1,p}_0(\Omega)$ we have
$$
\|u\|_q\le\frac1{n\,\omega_n^{1/n}}\Bigl(\frac{1-\delta}{\frac1n-\delta}\Bigr)^{1-\delta}|\Omega|^{1/n-\delta}\,\|\nabla u\|_p.
$$
In particular $\|u\|_p\le(|\Omega|/\omega_n)^{1/n}\|\nabla u\|_p$. If $n\ge2$ and $p=n$, then for $n\le q<\infty$
$$
\|u\|_q\le\frac1{n\,\omega_n^{1/n}}\Bigl(1+\frac q{n'}\Bigr)^{1/n'+1/q}|\Omega|^{1/q}\,\|\nabla u\|_n.
$$
:::

:::{prf:proof}
As $|\Omega|<\infty$, we have $W^{1,p}_0(\Omega)\subseteq W^{1,1}_0(\Omega)$ by Hölder's inequality. So {prf:ref}`lem-potential-representation` bounds $|u|$ by the potential of $|\nabla u|$ divided by $n\omega_n$, and {prf:ref}`lem-riesz-potential-bounds`(2) with $E=\Omega$ bounds the norm of this potential. This is the first inequality. The second one is the case
$q=p$, and the third one is the case $p=n$, in which $1-\delta=\frac1{n'}+\frac1q$ and $\frac1n-\delta=\frac1q$.
:::

The first inequality includes the boundedness of $u$ for $p>n$, with $q=\infty$. For $p<n$ and $p\le q<p^*$ it gives another constant in the inequality of {prf:ref}`cor-sobolev-embeddings`(2), and this one tends to $\infty$ as $q\to p^*$. For $p=n$ the constant grows like $q^{1/n'}$, and this is what is needed to sum the exponential series:

:::{prf:theorem} Trudinger's inequality
:label: thm-trudinger-inequality

Let $n\ge2$. There are constants $c_1,c_2>0$ that depend only on $n$ such that for every open set $\Omega$ of finite measure and every $u\in W^{1,n}_0(\Omega)$ with $\|\nabla u\|_n\le1$
$$
\int_\Omega\exp\Bigl(\Bigl(\frac{|u|}{c_1}\Bigr)^{n/(n-1)}\Bigr)\,dx\le c_2\,|\Omega|.
$$
:::

:::{prf:proof}
Let $a=1/(n\,\omega_n^{1/n})$ and $c_1=a(2e)^{1/n'}$. For an integer $k\ge n-1$ we have $kn'\ge n$, and {prf:ref}`thm-sobolev-finite-measure` with $q=kn'$ gives
$$
\int_\Omega|u|^{kn'}\,dx\le a^{kn'}(k+1)^{k+1}\,|\Omega|,
$$
because $q\bigl(\frac1{n'}+\frac1q\bigr)=k+1$. For $k=n-1$ this says that $\int_\Omega|u|^n\,dx\le(an)^n|\Omega|$. For $0\le k<n-1$ Hölder's inequality gives
$$
\int_\Omega|u|^{kn'}\,dx\le|\Omega|^{1-k/(n-1)}\Bigl(\int_\Omega|u|^n\,dx\Bigr)^{k/(n-1)}\le(an)^{kn'}\,|\Omega|.
$$
We expand the exponential function in its power series and integrate term by term, which is allowed for nonnegative functions. As $(a/c_1)^{n'}=1/(2e)$, this gives
$$
\int_\Omega\exp\Bigl(\Bigl(\frac{|u|}{c_1}\Bigr)^{n'}\Bigr)\,dx\le|\Omega|\Bigl(\sum_{k=0}^{n-2}\frac{n^{kn'}}{k!\,(2e)^k}+\sum_{k=n-1}^\infty\frac{(k+1)^{k+1}}{k!\,(2e)^k}\Bigr).
$$
The first sum is at most $\exp(n^{n'})$. As $m^m\le e^m\,m!$ for all integers $m\ge1$, the terms of the second sum are at most $e(k+1)2^{-k}$, and the sum is at most $4e$. So the theorem holds with $c_2=4e+\exp(n^{n'})$.
:::

By homogeneity the theorem applies to every $u\in W^{1,n}_0(\Omega)$ with $\nabla u\ne0$ after division by $\|\nabla u\|_n$. The constant $c_1$ matters only for bounds that are uniform in $u$. For a single function there is no restriction:

:::{prf:corollary} Exponentials of all multiples
:label: cor-trudinger-all-multiples

Let $n\ge2$ and $\lambda>0$.

1. If $\Omega$ has finite measure and $u\in W^{1,n}_0(\Omega)$, then $\exp(\lambda|u|^{n/(n-1)})$ is integrable on $\Omega$.
1. If $u\in W^{1,n}(\Omega)$ and $K\subseteq\Omega$ is compact, then $\exp(\lambda|u|^{n/(n-1)})$ is integrable on $K$. So $\exp(\lambda|u|)$ is integrable on $K$ too.

:::

:::{prf:proof}
(1) Let $c_1$ be as in {prf:ref}`thm-trudinger-inequality`, and let $v$ be a test function on $\Omega$ such that $w=u-v$ satisfies $2\lambda(c_1\|\nabla w\|_n)^{n'}\le1$. If $\nabla w\ne0$, then $2\lambda|w|^{n'}\le\bigl(|w|/(c_1\|\nabla w\|_n)\bigr)^{n'}$, so $\exp(2\lambda|w|^{n'})$ is integrable by {prf:ref}`thm-trudinger-inequality`. If
$\nabla w=0$, then $w=0$ by {prf:ref}`thm-sobolev-finite-measure`, and the same holds because $|\Omega|<\infty$. As $1<n'\le2$, we have $|u|^{n'}\le2^{n'-1}(|v|^{n'}+|w|^{n'})\le2|v|^{n'}+2|w|^{n'}$. So $\exp(\lambda|u|^{n'})$ is at most the product of the bounded function $\exp(2\lambda|v|^{n'})$ and the integrable function
$\exp(2\lambda|w|^{n'})$.

(2) Let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on $K$, and let $\Omega'$ be a bounded open subset of $\Omega$ that contains the support of $\zeta$. The restriction of $\zeta u$ to $\Omega'$ belongs to $W^{1,n}_0(\Omega')$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)), and it is equal to
$u$ on $K$. So the first claim follows from (1). The second one follows from $|u|\le1+|u|^{n'}$.
:::

:::{prf:proposition} The exponent cannot be raised
:label: prop-trudinger-exponent

Let $n\ge2$, $s>n/(n-1)$, and $B=B(0,\frac12)$. There is a function $u\in W^{1,n}_0(B)$ such that $\int_B\exp(\lambda|u|^s)\,dx=\infty$ for all $\lambda>0$.
:::

:::{prf:proof}
As $\frac1s<\frac1{n'}=1-\frac1n$, there is a number $a$ with $\frac1s<a<1-\frac1n$. Let $u=\zeta u_a$ as in {prf:ref}`ex-log-log-sobolev`, and let $0<\varrho<\frac12$ be such that $\zeta=1$ on $B(0,\varrho)$. With $t=\log(1/r)$ we get
$$
\begin{aligned}
\int_B\exp(\lambda|u|^s)\,dx&\ge n\omega_n\int_0^\varrho\exp\Bigl(\lambda\Bigl(\log\frac1r\Bigr)^{as}\Bigr)r^{n-1}\,dr\\
&=n\omega_n\int_{\log(1/\varrho)}^\infty\exp(\lambda t^{as}-nt)\,dt=\infty,
\end{aligned}
$$
because $as>1$.
:::

## Bounded mean oscillation

:::{prf:definition} Bounded mean oscillation
:label: def-bounded-mean-oscillation

Let $f$ be a locally integrable function on $\mathbb{R}^n$. The *mean oscillation* of $f$ on an open ball $B$ is the mean of $|f-f_B|$ over $B$. Let
$$
\|f\|_{\mathrm{BMO}}=\sup_B\frac1{|B|}\int_B|f-f_B|\,dx,
$$
where $B$ ranges over all open balls of $\mathbb{R}^n$. If this number is finite, $f$ is a function of *bounded mean oscillation*. The set of these functions is denoted by $\mathrm{BMO}(\mathbb{R}^n)$.
:::

:::{prf:proposition} Properties of the mean oscillation
:label: prop-bmo-properties

Let $f$ and $g$ be locally integrable functions on $\mathbb{R}^n$.

1. For every open ball $B$ and every $c\in\mathbb{R}$ the mean oscillation of $f$ on $B$ is at most $\frac2{|B|}\int_B|f-c|\,dx$.
1. We have $\|f+g\|_{\mathrm{BMO}}\le\|f\|_{\mathrm{BMO}}+\|g\|_{\mathrm{BMO}}$ and $\|af\|_{\mathrm{BMO}}=|a|\,\|f\|_{\mathrm{BMO}}$ for $a\in\mathbb{R}\setminus\{0\}$, and $\|f\|_{\mathrm{BMO}}=0$ if and only if $f$ is equal to a constant almost everywhere. So $\mathrm{BMO}(\mathbb{R}^n)$ is a vector space, and $\|\cdot\|_{\mathrm{BMO}}$ is a seminorm on it.
1. If $f$ is essentially bounded, then $\|f\|_{\mathrm{BMO}}\le2\|f\|_\infty$.
1. For $b\in\mathbb{R}^n$ and $t\in\mathbb{R}\setminus\{0\}$ the function $x\mapsto f(b+tx)$ has the same number $\|\cdot\|_{\mathrm{BMO}}$ as $f$.

:::

:::{prf:proof}
(1) We have $|f-f_B|\le|f-c|+|c-f_B|$, and $|c-f_B|$ is at most the mean of $|f-c|$ over $B$.

(2) The first two claims hold on each ball. If $\|f\|_{\mathrm{BMO}}=0$, then $f=f_B$ almost everywhere on each ball $B$. For the balls $B(0,k)$ with $k\ge1$ the constants $f_B$ agree, because the balls are nested. So $f$ is equal to a constant almost everywhere. The converse is clear.

(3) This follows from (1) with $c=0$.

(4) The map $x\mapsto b+tx$ maps balls to balls, every ball is the image of a ball, and means are preserved.
:::

:::{prf:theorem} Mean oscillation of Sobolev functions
:label: thm-sobolev-bmo

Let $u$ be a weakly differentiable function on $\mathbb{R}^n$ whose gradient belongs to $L^n(\mathbb{R}^n;\mathbb{R}^n)$. For every open ball $B$ of $\mathbb{R}^n$ we have
$$
\frac1{|B|}\int_B|u-u_B|\,dx\le\frac{2^{n+1}}{\omega_n^{1/n}}\Bigl(\int_B|\nabla u|^n\,dx\Bigr)^{1/n}.
$$
So $u\in\mathrm{BMO}(\mathbb{R}^n)$ with $\|u\|_{\mathrm{BMO}}\le2^{n+1}\omega_n^{-1/n}\|\nabla u\|_n$, and the supremum of the mean oscillations of $u$ on the balls of radius at most $r$ tends to $0$ as $r\to0$. In particular this holds for all $u\in W^{1,n}(\mathbb{R}^n)$.
:::

:::{prf:proof}
Let $R$ be the radius of $B$. The function $u$ is integrable on $B$, and so is $|\nabla u|$. {prf:ref}`thm-poincare-wirtinger-inequality` with $p=1$ and Hölder's inequality give
$$
\int_B|u-u_B|\,dx\le2^{n+1}R\int_B|\nabla u|\,dx\le2^{n+1}R\,|B|^{1-1/n}\Bigl(\int_B|\nabla u|^n\,dx\Bigr)^{1/n}.
$$
We divide by $|B|=\omega_nR^n$. As $|\nabla u|^n$ is integrable on $\mathbb{R}^n$, its integrals over sets of measure at most $\omega_nr^n$ tend to $0$ uniformly as $r\to0$. This gives the last claim.
:::

:::{prf:example} The logarithm
:label: ex-log-bmo

The function $f(x)=\log|x|$ on $\mathbb{R}^n$ is not essentially bounded, but $f\in\mathrm{BMO}(\mathbb{R}^n)$ with $\|f\|_{\mathrm{BMO}}\le2\cdot3^n$. We use {prf:ref}`prop-bmo-properties`(1) for a ball $B=B(z,R)$. If $|z|\ge2R$, then $\frac12|z|\le|x|\le\frac32|z|$ for $x\in B$, so
$\bigl|\log|x|-\log|z|\bigr|\le\log2$ on $B$, and the mean oscillation is at most $2\log2$. If $|z|<2R$, then $B\subseteq B(0,3R)$, and with $c=\log(3R)$ we get
$$
\begin{aligned}
\frac2{|B|}\int_B\bigl|\log|x|-c\bigr|\,dx&\le\frac2{\omega_nR^n}\int_{B(0,3R)}\log\frac{3R}{|x|}\,dx\\
&=2\cdot3^n\,n\int_0^1r^{n-1}\log\frac1r\,dr=\frac{2\cdot3^n}n.
\end{aligned}
$$
The mean oscillation of $f$ on $B(0,r)$ does not depend on $r$, because $\log|rx|=\log r+\log|x|$, and it is positive, because $f$ is not constant on $B(0,1)$. So it does not tend to $0$ as $r\to0$, in contrast to the functions in {prf:ref}`thm-sobolev-bmo`. In fact $|\nabla f|=1/|x|$ is not in $L^n$ near $0$.
:::

% history

Sobolev noted at the end of his paper of 1938 that in the borderline case, for derivatives of
order $l$ in $L^p$ with $lp=n$ and $p>1$, his method gives integrability to every finite power
{cite:p}`Sobolev1938`. In 1961 Yudovich announced that the potentials that occur in the borderline
case have norms in $L^q$ that grow at most like a power of $q$, and that
$\exp(\gamma|u|^{n/(n-1)})$ is integrable for all $\gamma>0$ when the potential is the one of
first order; he added that the applications to embedding theorems are obvious
{cite:p}`Yudovich1961`. Peetre obtained in 1966 the borderline case of Sobolev's theorem in an
equivalent form by interpolation of spaces, and expressed it by Orlicz spaces
{cite:p}`Peetre1966`. {prf:ref}`thm-trudinger-inequality` is from a paper of Trudinger of 1967, which treats derivatives of order
$k$ in $L^p$ with $kp=n$, states the result as an embedding into an Orlicz space, and shows that the exponent $n/(n-1)$ cannot be
raised (Theorem 2, p. 478, and pp. 479–480 of {cite}`Trudinger1967`). The proof on this page follows the book that he wrote with
Gilbarg {cite:p}`GilbargTrudinger2001`.

In 1961 John and Nirenberg defined the mean oscillation of a function on the subcubes of a cube, proved that functions of bounded
mean oscillation are exponentially integrable, and gave the logarithm as an example (§1, pp. 415–417 of
{cite}`JohnNirenberg1961`). Gilbarg and Trudinger prove a form of their theorem for functions whose gradients
satisfy a growth condition {cite:p}`GilbargTrudinger2001`. Fefferman and Stein identified the
space of these functions, modulo the constant functions, with the dual of the Hardy space $H^1$,
as Bourdaud recalls in his study of its subspaces, whose definition of $\mathrm{BMO}$ is used here
{cite:p}`Bourdaud2002`. The unbounded functions in {prf:ref}`ex-log-log-sobolev` are taken, with
small changes, from the lecture notes of Hunter {cite:p}`Hunter2014` and the book of Brezis {cite:p}`Brezis2011`. De Figueiredo,
Moreira dos Santos, and Miyagaki describe the radial functions in Sobolev spaces on a ball by functions of one variable, as in
{prf:ref}`lem-radial-weak-derivative` (Section 2 of {cite}`deFigueiredoDosSantosMiyagaki2011`).

% formalisation-note

The results of this page are formalised in Tau Ceti for the most part. In the folder `TauCeti/Analysis/Sobolev` the function $\log\log(4/|x|)$ is in `Local/LogLogExample.lean`, the bound by the potential of the gradient in `Poincare/Potential.lean`, the inequality on sets of finite measure in `FiniteMeasure.lean`, Trudinger's inequality in `Trudinger.lean`, and the
mean oscillation of Sobolev functions in `W1p/BoundedMeanOscillation.lean`. The functions of bounded mean oscillation are defined in `TauCeti/MeasureTheory/Function/BoundedMeanOscillation.lean`, and the logarithm is in the file `Log.lean` of the folder of the same name. These files are by the Tau Ceti contributors. Radial functions as in
{prf:ref}`lem-radial-weak-derivative` and {prf:ref}`prop-trudinger-exponent` are not formalised there in the form given here, and of {prf:ref}`cor-trudinger-all-multiples` only the integrability of $\exp(\lambda|u|)$ on compact sets is formalised.
