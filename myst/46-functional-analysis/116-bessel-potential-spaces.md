(sec-bessel-potential-spaces)=
# Bessel potential spaces

The Bessel potential space $H^{s,p}$ consists of the tempered distributions $u$ on $\mathbb{R}^n$ for which $(1-\Delta)^{s/2}u$ is a function in $L^p$. Here the order $s$ can be any real number, and $(1-\Delta)^{s/2}$ is the operator that multiplies the Fourier transform with $(1+|\xi|^2)^{s/2}$. For $s=k\in\mathbb{N}$ and $1<p<\infty$ these are the Sobolev spaces
$W^{k,p}(\mathbb{R}^n)$, and for $p=2$ and $0<s<1$ they are the fractional Sobolev spaces $W^{s,2}(\mathbb{R}^n)$. For negative $s$ the elements of $H^{s,p}$ are in general not functions. For $1<p\le\infty$ the space $H^{-s,p}$ is the dual of $H^{s,p'}$, where $p'$ is the conjugate exponent.

This page contains:

* the spaces $H^{s,p}$ ({prf:ref}`def-bessel-potential-space`) and their structure ({prf:ref}`prop-bessel-potential-structure`);
* the Bessel kernels ({prf:ref}`thm-bessel-kernel`), the inclusions for decreasing order ({prf:ref}`cor-bessel-potential-inclusions`), and the Sobolev embeddings ({prf:ref}`thm-bessel-potential-embedding`);
* the description of $H^{s,2}$ by the Fourier transform and the comparison with $W^{k,2}(\mathbb{R}^n)$ and $W^{s,2}(\mathbb{R}^n)$ ({prf:ref}`thm-bessel-potential-fourier`), and the comparison with $W^{k,p}(\mathbb{R}^n)$ ({prf:ref}`thm-bessel-potential-integer-order`);
* products ({prf:ref}`prop-bessel-potential-operations` and {prf:ref}`thm-bessel-potential-algebra`), compactness ({prf:ref}`thm-bessel-potential-rellich`), and duality ({prf:ref}`thm-bessel-potential-duality`).

**Conventions.** The conventions of [](#sec-fourier-tempered-distributions) are in force. So functions are complex-valued and defined on $\mathbb{R}^n$, and the Fourier transform is $\widehat f(\xi)=(2\pi)^{-n/2}\int f(x)\,e^{-ix\cdot\xi}\,dx$. We write $\langle\xi\rangle=(1+|\xi|^2)^{1/2}$. For every $s\in\mathbb{R}$ the function $\langle\xi\rangle^s$ has temperate growth. We have
$\langle\xi+\eta\rangle\le\langle\xi\rangle+\langle\eta\rangle$, by the triangle inequality in $\mathbb{R}^{n+1}$ for $(1,\xi)$ and $(0,\eta)$.

## Definition and structure

:::{prf:definition} Bessel potential space
:label: def-bessel-potential-space

Let $s\in\mathbb{R}$. The operator $\Lambda^s$ on $\mathcal{S}'$ is the Fourier multiplier with symbol $\langle\xi\rangle^s$, that is, $\mathcal{F}(\Lambda^su)=(1+|\xi|^2)^{s/2}\,\widehat u$. For $1\le p\le\infty$ the *Bessel potential space* of *order* $s$ is
$$
H^{s,p}=\{u\in\mathcal{S}':\Lambda^su\in L^p\},\qquad\text{with the norm }\|u\|_{H^{s,p}}=\|\Lambda^su\|_p.
$$
:::

By {prf:ref}`prop-fourier-multipliers`(2) we have $\Lambda^2u=u-\Delta u$ with the Laplace operator $\Delta=\partial_1^2+\dots+\partial_n^2$. So $\Lambda^s$ is a power of the operator $1-\Delta$, and it is also written $(1-\Delta)^{s/2}$.

:::{prf:proposition} Structure of the Bessel potential spaces
:label: prop-bessel-potential-structure

Let $s,t\in\mathbb{R}$ and $1\le p\le\infty$.

1. We have $\Lambda^s\Lambda^t=\Lambda^{s+t}$ and $H^{0,p}=L^p$. The operator $\Lambda^t$ is an isometry of $H^{s,p}$ onto $H^{s-t,p}$. In particular $\Lambda^s$ is an isometry of $H^{s,p}$ onto $L^p$.
1. The space $H^{s,p}$ is a Banach space. It is separable for $p<\infty$, and it is reflexive for $1<p<\infty$. If $u_j\to u$ in $H^{s,p}$, then $u_j\to u$ in $\mathcal{S}'$.
1. We have $\mathcal{S}\subseteq H^{s,p}$. If $p<\infty$, then $C_c^\infty$ is dense in $H^{s,p}$.

:::

:::{prf:proof}
(1) The first equation holds by {prf:ref}`prop-fourier-multipliers`(2), and $\Lambda^0$ is the identity. So $\Lambda^t$ is bijective on $\mathcal{S}'$ with inverse $\Lambda^{-t}$, and $\|\Lambda^tu\|_{H^{s-t,p}}=\|\Lambda^su\|_p$.

(2) The space $L^p$ is a Banach space ({prf:ref}`thm-lp-spaces`), and it is reflexive for $1<p<\infty$ ({prf:ref}`ex-reflexive-spaces`). For $p<\infty$ it is separable, by {prf:ref}`thm-sobolev-higher-order-banach` for $W^{0,p}(\mathbb{R}^n)$, applied to real and imaginary parts. By (1) these properties carry over to $H^{s,p}$. If $u_j\to u$ in $H^{s,p}$, then $\Lambda^su_j\to\Lambda^su$ in $L^p$, hence in $\mathcal{S}'$ ({prf:ref}`prop-functions-tempered-distributions`), and $\Lambda^{-s}$ is continuous on $\mathcal{S}'$.

(3) The operator $\Lambda^s$ maps $\mathcal{S}$ onto $\mathcal{S}$ by {prf:ref}`prop-fourier-multipliers`, and $\mathcal{S}\subseteq L^p$ is dense for $p<\infty$. So $\mathcal{S}$ is dense in $H^{s,p}$ by (1). The inclusion of $\mathcal{S}$ in $H^{s,p}$ is continuous, because $\Lambda^s$ is continuous on $\mathcal{S}$, and $C_c^\infty$ is dense in $\mathcal{S}$ ({prf:ref}`prop-schwartz-space`).
:::

## Bessel kernels and embeddings

:::{prf:theorem} Bessel kernels
:label: thm-bessel-kernel

For $a>0$ and $x\in\mathbb{R}^n$ let
$$
G_a(x)=\frac1{\Gamma(a/2)}\int_0^\infty t^{a/2-1}\,e^{-t}\,h_t(x)\,dt,\qquad\text{where }h_t(x)=(4\pi t)^{-n/2}\,e^{-|x|^2/(4t)}.
$$

1. The function $G_a$ is positive and integrable with $\int G_a\,dx=1$, and $\widehat{G_a}(\xi)=(2\pi)^{-n/2}\,(1+|\xi|^2)^{-a/2}$.
1. For $1\le p\le\infty$ and $f\in L^p$ we have $\Lambda^{-a}f=G_a*f$.
1. For $a,b>0$ we have $G_a*G_b=G_{a+b}$ almost everywhere.
1. If $1\le q\le\infty$ and $\frac1q>1-\frac an$, then $G_a\in L^q$.
1. The function $G_a$ is infinitely differentiable on $\mathbb{R}^n\setminus\{0\}$. For $|\alpha|<a$ the derivative $\partial^\alpha G_a$ is integrable, it is the $\alpha$-th weak derivative of $G_a$ on $\mathbb{R}^n$, and $|\partial^\alpha G_a(x)|\le C\,G_{a-|\alpha|}(x/\sqrt2)$ for $x\ne0$ with a constant $C$ that does not depend on $x$.

For $a\le n$ we have $G_a(0)=\infty$, and all other values of $G_a$ are finite.
:::

:::{prf:proof}
We use that $\int_0^\infty t^{a/2-1}\,e^{-\lambda t}\,dt=\Gamma(a/2)\,\lambda^{-a/2}$ for $\lambda>0$.

(1) By {prf:ref}`lem-fourier-gaussian`, with $\frac1{4t}$ in the place of $t$, we have $\widehat{h_t}(\xi)=(2\pi)^{-n/2}\,e^{-t|\xi|^2}$. In particular $\int h_t\,dx=(2\pi)^{n/2}\,\widehat{h_t}(0)=1$. By an exchange of the integrals $\int G_a\,dx=1$ and
$$
\widehat{G_a}(\xi)=\frac{(2\pi)^{-n/2}}{\Gamma(a/2)}\int_0^\infty t^{a/2-1}\,e^{-t(1+|\xi|^2)}\,dt=(2\pi)^{-n/2}\,(1+|\xi|^2)^{-a/2}.
$$

(2) This is {prf:ref}`prop-fourier-multipliers`(4) for $k=G_a$ and $m=(2\pi)^{n/2}\,\widehat{G_a}=\langle\xi\rangle^{-a}$.

(3) Both sides are integrable ({prf:ref}`prop-young-convolution`), and they have the same Fourier transform by (1) and {prf:ref}`prop-fourier-rules`(3). So they agree almost everywhere ({prf:ref}`thm-fourier-inversion`(2)).

(4) For $a>n$ the function $G_a$ is bounded by $G_a(0)<\infty$ and integrable, so it belongs to all $L^q$. Let $a\le n$, so that $q<\infty$. For $|x|\ge1$ we have $t+\frac{|x|^2}{4t}\ge|x|$, hence $e^{-t-|x|^2/(4t)}\le e^{-|x|/2}\,e^{-t/2-1/(8t)}$, and so $G_a(x)\le C\,e^{-|x|/2}$. Let $0<|x|<1$, and choose $b$ with $0<b\le a$, $b<n$, and
$\frac1q>1-\frac bn$. The part of the integral over $t>1$ is bounded. For $t\le1$ we have $t^{a/2-1}\le t^{b/2-1}$, and with the substitution $\tau=|x|^2/(4t)$ this part of the integral is at most
$$
\int_0^\infty t^{b/2-1}\,h_t(x)\,dt=\pi^{-n/2}\,2^{-b}\,\Gamma\bigl(\tfrac{n-b}2\bigr)\,|x|^{b-n}.
$$
So $G_a(x)\le C\,|x|^{b-n}$ for $|x|<1$, and the $q$-th power of this bound is integrable because $(n-b)q<n$.

(5) For every multi-index $\alpha$ the derivative $\partial^\alpha h_t(x)$ is of the form $t^{-|\alpha|/2}\,P(x/\sqrt t)\,h_t(x)$ with a polynomial $P$ that depends only on $\alpha$. As $|P(z)|\,e^{-|z|^2/8}$ is bounded, $|\partial^\alpha h_t(x)|\le C\,t^{-|\alpha|/2}\,h_t(x/\sqrt2)$. For $x$ in a compact subset of $\mathbb{R}^n\setminus\{0\}$ the functions
$t^{a/2-1-|\alpha|/2}\,e^{-t}\,h_t(x/\sqrt2)$ of $t$ are bounded by one integrable function. So we can differentiate under the integral, and for $|\alpha|<a$ we get the estimate. By (1) the right-hand side of the estimate is integrable on $\mathbb{R}^n$. For a test function $\varphi$ and $|\alpha|<a$ we can therefore exchange the integrals over $x$ and $t$ in
$$
\begin{aligned}
\int G_a\,\partial^\alpha\varphi\,dx&=\frac1{\Gamma(a/2)}\int_0^\infty t^{a/2-1}\,e^{-t}\int h_t\,\partial^\alpha\varphi\,dx\,dt\\
&=\frac{(-1)^{|\alpha|}}{\Gamma(a/2)}\int_0^\infty t^{a/2-1}\,e^{-t}\int\partial^\alpha h_t\,\varphi\,dx\,dt,
\end{aligned}
$$
and the right-hand side is $(-1)^{|\alpha|}\int\partial^\alpha G_a\,\varphi\,dx$.
:::

:::{prf:corollary} Inclusions for decreasing order
:label: cor-bessel-potential-inclusions

Let $r\le s$ and $1\le p\le\infty$. Then $H^{s,p}\subseteq H^{r,p}$, and $\|u\|_{H^{r,p}}\le\|u\|_{H^{s,p}}$ for all $u\in H^{s,p}$. In particular $H^{s,p}\subseteq L^p$ for $s\ge0$.
:::

:::{prf:proof}
Let $r<s$ and $a=s-r$. For $u\in H^{s,p}$ we have $\Lambda^ru=\Lambda^{-a}\Lambda^su=G_a*\Lambda^su$ by {prf:ref}`prop-bessel-potential-structure`(1) and {prf:ref}`thm-bessel-kernel`(2), and $\|G_a*\Lambda^su\|_p\le\|G_a\|_1\,\|\Lambda^su\|_p=\|u\|_{H^{s,p}}$ by {prf:ref}`prop-young-convolution`.
:::

:::{prf:theorem} Embeddings of Bessel potential spaces
:label: thm-bessel-potential-embedding

Let $s>0$ and $1\le p\le\infty$.

1. If $p\le q\le\infty$ and $\frac1q>\frac1p-\frac sn$, then $H^{s,p}\subseteq L^q$, and there is a constant $C$ with $\|u\|_q\le C\,\|u\|_{H^{s,p}}$ for all $u\in H^{s,p}$.
1. The same holds for $1<p<q<\infty$ and $\frac1q=\frac1p-\frac sn$.
1. Let $p<\infty$, and let $k\ge0$ be an integer with $s>k+\frac np$. Every $u\in H^{s,p}$ is equal almost everywhere to a $k$ times continuously differentiable function, which we denote by $u$ too, and there is a constant $C$ with
   $$
   \sup_{x\in\mathbb{R}^n}|\partial^\alpha u(x)|\le C\,\|u\|_{H^{s,p}}\qquad\text{and}\qquad\partial^\alpha u(x)\to0\text{ for }|x|\to\infty
   $$
   for all $|\alpha|\le k$ and all $u\in H^{s,p}$.

:::

Item (2) is given here without proof. It is the only case with $1<p\le q<\infty$ and $\frac1q\ge\frac1p-\frac sn$ that (1) leaves out.

:::{prf:proof}
(1) Let $\frac1r=1+\frac1q-\frac1p$. Then $1\le r\le\infty$ and $\frac1r>1-\frac sn$, so $G_s\in L^r$ by {prf:ref}`thm-bessel-kernel`(4). By {prf:ref}`prop-young-convolution` and {prf:ref}`thm-bessel-kernel`(2) we get $\|u\|_q=\|G_s*\Lambda^su\|_q\le\|G_s\|_r\,\|\Lambda^su\|_p$.

(3) First let $u\in\mathcal{S}$. Then $v=\Lambda^su\in\mathcal{S}$ by {prf:ref}`prop-fourier-multipliers`(1), and $u=G_s*v$. Let $|\alpha|\le k$. Then $\partial^\alpha u=G_s*\partial^\alpha v=(\partial^\alpha G_s)*v$, where the second equation follows from the definition of the weak derivative in {prf:ref}`thm-bessel-kernel`(5) for $v\in C_c^\infty$, and for $v\in\mathcal{S}$ by density ({prf:ref}`prop-schwartz-space`). By items (4) and (5) of
that theorem $\partial^\alpha G_s\in L^{p'}$, because $\frac1{p'}=1-\frac1p>1-\frac{s-k}n$. So $|\partial^\alpha u|\le\|\partial^\alpha G_s\|_{p'}\,\|v\|_p$ by Hölder's inequality. This is the estimate, with $C=\max_{|\alpha|\le k}\|\partial^\alpha G_s\|_{p'}$.

Now let $u\in H^{s,p}$. There are $u_j\in\mathcal{S}$ with $u_j\to u$ in $H^{s,p}$ ({prf:ref}`prop-bessel-potential-structure`(3)). By the estimate for $u_i-u_j$ the functions $\partial^\alpha u_j$ with $|\alpha|\le k$ converge uniformly. So their limits are the derivatives $\partial^\alpha w$ of a $k$ times continuously differentiable function $w$, and they tend to $0$ at
infinity. As $u_j\to u$ in $L^p$ ({prf:ref}`cor-bessel-potential-inclusions`), we have $u=w$ almost everywhere, and the estimate holds for $u$.
:::

## Square integrable functions

:::{prf:theorem} Bessel potential spaces for the exponent two
:label: thm-bessel-potential-fourier

Let $s\in\mathbb{R}$.

1. A tempered distribution $u$ belongs to $H^{s,2}$ if and only if $\widehat u$ is a measurable function with $\int(1+|\xi|^2)^s\,|\widehat u(\xi)|^2\,d\xi<\infty$. This integral is $\|u\|_{H^{s,2}}^2$, and $H^{s,2}$ is a Hilbert space.
1. Let $k\ge0$ be an integer. A function $u=v+iw$ with real-valued $v$ and $w$ belongs to $H^{k,2}$ if and only if $v,w\in W^{k,2}(\mathbb{R}^n)$. The norm of $H^{k,2}$ is equivalent to $(\|v\|_{k,2}^2+\|w\|_{k,2}^2)^{1/2}$, and it is equal to it for $k\le1$.
1. Let $0<s<1$. A function $u=v+iw$ with real-valued $v$ and $w$ belongs to $H^{s,2}$ if and only if $v,w\in W^{s,2}(\mathbb{R}^n)$. For $u\in L^2$ we have
   $$
   \int\!\!\int\frac{|u(x)-u(y)|^2}{|x-y|^{n+2s}}\,dx\,dy=c\int|\xi|^{2s}\,|\widehat u(\xi)|^2\,d\xi\quad\text{with }c=\int_{\mathbb{R}^n}\frac{|e^{iz_1}-1|^2}{|z|^{n+2s}}\,dz.
   $$

:::

:::{prf:proof}
(1) By the Plancherel theorem ({prf:ref}`thm-fourier-plancherel`) $\Lambda^su\in L^2$ if and only if $\mathcal{F}(\Lambda^su)=\langle\xi\rangle^s\,\widehat u\in L^2$, and then the norms are equal. The space $H^{s,2}$ is isometric to $L^2$ ({prf:ref}`prop-bessel-potential-structure`(1)).

(2) By {prf:ref}`thm-fourier-tempered` a function $u\in L^2$ has the weak derivative $\partial^\alpha u\in L^2$ if and only if $\xi^\alpha\,\widehat u\in L^2$, and then $\|\partial^\alpha u\|_2=\|\xi^\alpha\,\widehat u\|_2$. So
$$
\|v\|_{k,2}^2+\|w\|_{k,2}^2=\sum_{|\alpha|\le k}\|\partial^\alpha u\|_2^2=\int\sum_{|\alpha|\le k}\xi^{2\alpha}\;|\widehat u(\xi)|^2\,d\xi,
$$
where one side is finite if the other one is. We have $(1+|\xi|^2)^k=\sum_{|\alpha|\le k}c_\alpha\,\xi^{2\alpha}$ with integers $c_\alpha\ge1$, and $c_\alpha=1$ for all $\alpha$ if $k\le1$. This proves the claims.

(3) For $h\in\mathbb{R}^n$ the function $u(\cdot+h)-u$ has the Fourier transform $(e^{ih\cdot\xi}-1)\,\widehat u(\xi)$. This is {prf:ref}`prop-fourier-rules`(2) for $u\in\mathcal{S}$, and it follows for $u\in L^2$ by density ({prf:ref}`prop-schwartz-space`(3)). By {prf:ref}`prop-fractional-sobolev-comparison`(1), which holds for complex-valued functions with the same proof, and by the Plancherel theorem the left-hand side of the formula is
$$
\int\frac{\|u(\cdot+h)-u\|_2^2}{|h|^{n+2s}}\,dh=\int|\widehat u(\xi)|^2\int\frac{|e^{ih\cdot\xi}-1|^2}{|h|^{n+2s}}\,dh\,d\xi.
$$
For $\xi\ne0$ let $T$ be an orthogonal map with $T(\xi)=|\xi|\,e_1$. The substitution $z=|\xi|\,T(h)$ shows that the inner integral is $c\,|\xi|^{2s}$. The number $c$ is finite because $|e^{iz_1}-1|\le\min(2,|z|)$, and it is positive. The left-hand side of the formula is the sum of the corresponding integrals for $v$ and $w$. As
$(1+|\xi|^2)^s\le1+|\xi|^{2s}\le2\,(1+|\xi|^2)^s$ for $0<s<1$, the remaining claim follows from (1).
:::

So for real-valued functions $H^{s,2}$ is the space $H^s(\mathbb{R}^n)$ of {prf:ref}`def-fractional-sobolev-space` for $0<s<1$, and it is the space $H^k(\mathbb{R}^n)$ of {prf:ref}`def-sobolev-space-higher-order` for $s=k$, with an equivalent norm. The second statement holds also for other exponents.

:::{prf:theorem} Bessel potential spaces of integer order
:label: thm-bessel-potential-integer-order

Let $k\ge0$ be an integer and $1<p<\infty$. A function $u=v+iw$ with real-valued $v$ and $w$ belongs to $H^{k,p}$ if and only if $v,w\in W^{k,p}(\mathbb{R}^n)$. The norms $\|u\|_{H^{k,p}}$ and $\|v\|_{k,p}+\|w\|_{k,p}$ are equivalent on $H^{k,p}$.
:::

This theorem is given here without proof. For $p=2$ it is {prf:ref}`thm-bessel-potential-fourier`(2).

:::{prf:remark} The exponents one and infinity
:label: rem-bessel-potential-exponents

The condition $1<p<\infty$ in {prf:ref}`thm-bessel-potential-integer-order` cannot be omitted. For $n=1$ there are real-valued functions $u\in H^{1,1}$ with $u\notin W^{1,1}(\mathbb{R})$ and $w\in H^{1,\infty}$ with $w\notin W^{1,\infty}(\mathbb{R})$. This is given here without proof.
:::

:::{prf:proposition} Derivatives and products
:label: prop-bessel-potential-operations

Let $s\in\mathbb{R}$.

1. For every multi-index $\alpha$ the derivative $\partial^\alpha$ maps $H^{s,2}$ to $H^{s-|\alpha|,2}$, with $\|\partial^\alpha u\|_{H^{s-|\alpha|,2}}\le\|u\|_{H^{s,2}}$.
1. For $\varphi\in\mathcal{S}$ and $u\in H^{s,2}$ we have $\varphi u\in H^{s,2}$ and $\|\varphi u\|_{H^{s,2}}\le C\,\|u\|_{H^{s,2}}$ with a constant $C$ that depends only on $n$, $s$, and $\varphi$.

:::

:::{prf:proof}
(1) The Fourier transform of $\partial^\alpha u$ is $(i\xi)^\alpha\,\widehat u$ ({prf:ref}`thm-fourier-tempered`(2)). We have $|\xi^\alpha\,\widehat u|\le\langle\xi\rangle^{|\alpha|}\,|\widehat u|$, and the claim follows from {prf:ref}`thm-bessel-potential-fourier`(1).

(2) First let $u\in\mathcal{S}$. By {prf:ref}`prop-fourier-rules`(3) for $\widehat\varphi$ and $\widehat u$ and by the inversion theorem ({prf:ref}`thm-fourier-inversion`) we have $\mathcal{F}(\varphi u)=(2\pi)^{-n/2}\,\widehat\varphi*\widehat u$. For all $\xi$ and $\eta$
$$
\langle\xi\rangle^s\le2^{|s|}\,\langle\xi-\eta\rangle^{|s|}\,\langle\eta\rangle^s.
$$
For $s\ge0$ this follows from $\langle\xi\rangle\le\langle\xi-\eta\rangle+\langle\eta\rangle\le2\,\langle\xi-\eta\rangle\,\langle\eta\rangle$. For $s<0$ it is the inequality for $-s$ with $\xi$ and $\eta$ exchanged. So $\langle\xi\rangle^s\,|\mathcal{F}(\varphi u)|$ is at most $2^{|s|}$ times the convolution of the integrable function $\langle\xi\rangle^{|s|}\,|\widehat\varphi|$ and the square
integrable function $\langle\xi\rangle^s\,|\widehat u|$, and {prf:ref}`prop-young-convolution` gives the estimate. For general $u$ let $u_j\in\mathcal{S}$ with $u_j\to u$ in $H^{s,2}$. Then $(\varphi u_j)$ is a Cauchy sequence in $H^{s,2}$, and it converges to $\varphi u$ in $\mathcal{S}'$. So $\varphi u$ is its limit in $H^{s,2}$, by
{prf:ref}`prop-bessel-potential-structure`(2).
:::

:::{prf:theorem} Products in orders above half the dimension
:label: thm-bessel-potential-algebra

Let $s>\frac n2$. For $u,v\in H^{s,2}$ the product $uv$ belongs to $H^{s,2}$, and $\|uv\|_{H^{s,2}}\le C\,\|u\|_{H^{s,2}}\,\|v\|_{H^{s,2}}$ with a constant $C$ that depends only on $n$ and $s$.
:::

:::{prf:proof}
First let $u,v\in\mathcal{S}$. By {prf:ref}`prop-fourier-rules`(3) for $\widehat u$ and $\widehat v$ and by {prf:ref}`thm-fourier-inversion` we have $\mathcal{F}(uv)=(2\pi)^{-n/2}\,\widehat u*\widehat v$. From $\langle\xi\rangle\le\langle\xi-\eta\rangle+\langle\eta\rangle$ we get $\langle\xi\rangle^s\le2^s\,(\langle\xi-\eta\rangle^s+\langle\eta\rangle^s)$, and so
$$
\langle\xi\rangle^s\,|\mathcal{F}(uv)|\le2^s\,\bigl((\langle\cdot\rangle^s|\widehat u|)*|\widehat v|+|\widehat u|*(\langle\cdot\rangle^s|\widehat v|)\bigr)(\xi).
$$
By {prf:ref}`prop-young-convolution` the norm of the right-hand side in $L^2$ is at most $2^s\,(\|u\|_{H^{s,2}}\,\|\widehat v\|_1+\|\widehat u\|_1\,\|v\|_{H^{s,2}})$. As $2s>n$, Hölder's inequality gives $\|\widehat v\|_1\le\|\langle\xi\rangle^{-s}\|_2\,\|v\|_{H^{s,2}}$, and the same for $u$. By {prf:ref}`thm-bessel-potential-fourier`(1) this proves the estimate.

For general $u$ and $v$ let $u_j,v_j\in\mathcal{S}$ converge to $u$ and $v$ in $H^{s,2}$. By the estimate $(u_jv_j)$ is a Cauchy sequence in $H^{s,2}$. By {prf:ref}`thm-bessel-potential-embedding`(3) we have $u_j\to u$ and $v_j\to v$ uniformly, so $u_jv_j\to uv$ uniformly, and hence in $\mathcal{S}'$ ({prf:ref}`prop-functions-tempered-distributions`). So $uv$ is the limit of $(u_jv_j)$ in $H^{s,2}$ ({prf:ref}`prop-bessel-potential-structure`(2)).
:::

:::{prf:theorem} Rellich theorem for Bessel potential spaces
:label: thm-bessel-potential-rellich

Let $r<s$ and $\varphi\in\mathcal{S}$. The map $u\mapsto\varphi u$ is a compact operator from $H^{s,2}$ to $H^{r,2}$.
:::

:::{prf:proof}
Let $(u_j)$ be a sequence in $H^{s,2}$ with $\|u_j\|_{H^{s,2}}\le1$, and let $w_j=\varphi u_j$. By {prf:ref}`prop-bessel-potential-operations`(2) there is $M$ with $\|w_j\|_{H^{s,2}}\le M$ for all $j$. For almost every $\xi$ we have
$$
\widehat{w_j}(\xi)=(2\pi)^{-n/2}\int\widehat\varphi(\xi-\eta)\,\widehat{u_j}(\eta)\,d\eta.
$$
This was shown for $u_j\in\mathcal{S}$ in the proof of that proposition, and it carries over to $H^{s,2}$ by density, because the integral is at most $\|\widehat\varphi(\xi-\cdot)\,\langle\cdot\rangle^{-s}\|_2\,\|u_j\|_{H^{s,2}}$. As $\langle\eta\rangle^{-s}\le2^{|s|}\,\langle\xi-\eta\rangle^{|s|}\,\langle\xi\rangle^{-s}$, the first norm is bounded for $\xi$ in a ball. We take the right-hand side as the definition of $\widehat{w_j}$ for all $\xi$. The same bound for $\widehat\varphi$ and its first derivatives
shows that the functions $\widehat{w_j}$ are differentiable, and that they and their gradients are bounded on every ball by a constant that does not depend on $j$. By the Arzelà–Ascoli theorem ({prf:ref}`cor-arzela-ascoli-sequences`) for the closed balls of radius $1,2,3,\dots$ around $0$ and a diagonal argument, a subsequence converges uniformly on every ball. We denote it by
$(w_j)$ again. For $R>0$ we have, by {prf:ref}`thm-bessel-potential-fourier`(1),
$$
\|w_i-w_j\|_{H^{r,2}}^2\le\int_{|\xi|\le R}\langle\xi\rangle^{2r}\,|\widehat{w_i}-\widehat{w_j}|^2\,d\xi+(1+R^2)^{r-s}\,\|w_i-w_j\|_{H^{s,2}}^2,
$$
because $\langle\xi\rangle^{2r}\le(1+R^2)^{r-s}\,\langle\xi\rangle^{2s}$ for $|\xi|\ge R$. The second term is at most $4M^2\,(1+R^2)^{r-s}$, which is small for large $R$, and for fixed $R$ the first term tends to $0$ for $i,j\to\infty$. So $(w_j)$ is a Cauchy sequence in $H^{r,2}$, and it converges because $H^{r,2}$ is a Banach space ({prf:ref}`prop-bessel-potential-structure`(2)).
:::

For example, let $L\subseteq\mathbb{R}^n$ be compact, and let $(u_j)$ be a bounded sequence in $H^{s,2}$ with $u_j(\psi)=0$ for all test functions $\psi$ that vanish on a neighbourhood of $L$. With a test function $\varphi$ that is equal to $1$ on a neighbourhood of $L$ we have $\varphi u_j=u_j$, so a subsequence converges in $H^{r,2}$ for every $r<s$. The inclusion of $H^{s,2}$ in
$H^{r,2}$ itself is not compact: the translates $u(\cdot-je_1)$ of a function $u\in\mathcal{S}$ with $u\ne0$ have the same norm in $H^{s,2}$ and the same norm in $H^{r,2}$, and they converge to $0$ in $\mathcal{S}'$, so no subsequence converges in $H^{r,2}$.

## Duality

:::{prf:theorem} Duals of Bessel potential spaces
:label: thm-bessel-potential-duality

Let $s\in\mathbb{R}$ and $1\le p<\infty$. For $u\in H^{s,p}$ and $v\in H^{-s,p'}$ let
$$
\langle u,v\rangle=\int_{\mathbb{R}^n}\Lambda^su\;\Lambda^{-s}v\,dx.
$$
Then $\langle\varphi,v\rangle=v(\varphi)$ for all $\varphi\in\mathcal{S}$, and $v\mapsto\langle\cdot,v\rangle$ is an isometry of $H^{-s,p'}$ onto the dual space of $H^{s,p}$. In particular a tempered distribution $v$ belongs to $H^{-s,p'}$ if and only if there is a constant $C$ with $|v(\varphi)|\le C\,\|\varphi\|_{H^{s,p}}$ for all $\varphi\in\mathcal{S}$, and
the smallest such $C$ is $\|v\|_{H^{-s,p'}}$.
:::

:::{prf:proof}
The symbol $\langle\xi\rangle^s$ is an even function. So for $\varphi\in\mathcal{S}$ we have $v(\varphi)=(\Lambda^s\Lambda^{-s}v)(\varphi)=(\Lambda^{-s}v)(\Lambda^s\varphi)=\langle\varphi,v\rangle$ by {prf:ref}`prop-fourier-multipliers`(1). By {prf:ref}`thm-lp-duals` the map that sends $g\in L^{p'}$ to the functional $f\mapsto\int fg\,dx$ is an isometry of $L^{p'}$ onto the
dual space of $L^p$. The operators $\Lambda^s\colon H^{s,p}\to L^p$ and $\Lambda^{-s}\colon H^{-s,p'}\to L^{p'}$ are surjective isometries ({prf:ref}`prop-bessel-potential-structure`(1)). This proves the second claim.

If $v\in H^{-s,p'}$, then $|v(\varphi)|\le\|v\|_{H^{-s,p'}}\,\|\varphi\|_{H^{s,p}}$. Conversely, let $v\in\mathcal{S}'$ satisfy $|v(\varphi)|\le C\,\|\varphi\|_{H^{s,p}}$ for all $\varphi\in\mathcal{S}$. As $\mathcal{S}$ is dense in $H^{s,p}$, there is a continuous linear functional of norm at most $C$ on $H^{s,p}$ that agrees with $v$ on $\mathcal{S}$. It is of the form
$\langle\cdot,w\rangle$ with $w\in H^{-s,p'}$ and $\|w\|_{H^{-s,p'}}\le C$, and $w(\varphi)=\langle\varphi,w\rangle=v(\varphi)$ for all $\varphi\in\mathcal{S}$. So $v=w$.
:::

% history

Aronszajn and Smith studied the kernels $G_a$ for all $a>0$ in 1961. They remark that Schwartz had
introduced functions from which $G_a$ arises by a dilation and a constant factor. They call the
functions $G_a*f$ Bessel potentials of order $a$, because $G_a$ is given by a modified Bessel
function. Their aim was to replace the Riesz kernels, multiples of $|x|^{a-n}$, which are
restricted to $a<n$, by kernels that behave in the same way near $0$ and decrease exponentially at
infinity. They study the potentials of functions in $L^2$, whose spaces are Hilbert spaces, for
applications to differential problems, and in one section the potentials of functions in $L^p$.
There they prove {prf:ref}`thm-bessel-potential-embedding`(1) with Young's inequality for
convolutions, and they derive (2) from a theorem of Sobolev on Riesz potentials
{cite:p}`AronszajnSmith1961`.

For orders that are not integers there are several ways to extend the definition of the Sobolev
spaces that are not equivalent. Behzadan and Holst compare the spaces of Slobodeckij, which for
$0<s<1$ are those of [](#sec-fractional-sobolev-spaces), with the Bessel potential spaces. The two
definitions agree for all orders if $p=2$, and for integers if $1<p<\infty$. The rules for
products are simpler for the Bessel potential spaces (Sections 2 and 5 of
{cite}`BehzadanHolst2021`). The formula of {prf:ref}`thm-bessel-potential-fourier`(3) is proved in
the guide of Di Nezza, Palatucci, and Valdinoci to the fractional Sobolev spaces
{cite:p}`DiNezzaPalatucciValdinoci2012`. Rudin uses the spaces $H^{s,2}$ to prove that the
solutions of elliptic equations are regular (Theorem 8.12 of {cite}`Rudin1991`).

% formalisation-note

The definitions of this page are formalised in Mathlib by Moritz Doll, in the files `Distribution/Sobolev.lean` and `FunctionalSpaces/BesselPotentialSpace.lean` of the folder `Mathlib/Analysis`. Most results are formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Analysis/Sobolev/BesselPotential`, among them {prf:ref}`thm-bessel-potential-integer-order`, {prf:ref}`rem-bessel-potential-exponents`, and {prf:ref}`thm-bessel-potential-embedding`(2), which are given here without proof. Items (3) and (5) of {prf:ref}`thm-bessel-kernel` and item (3) of {prf:ref}`thm-bessel-potential-fourier` are not formalised there. In both libraries the Fourier transform has the kernel $e^{-2\pi i\,x\cdot\xi}$, and the symbol is again $(1+|\xi|^2)^{s/2}$. So the operator there is $(1-(2\pi)^{-2}\Delta)^{s/2}$, and the spaces are the same with equivalent norms.
