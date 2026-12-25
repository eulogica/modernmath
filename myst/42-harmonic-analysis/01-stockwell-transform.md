---
description: "The Stockwell transform, or S-transform, represents a function of time as a function of time and frequency, by a window whose width is inversely proportional to the frequency. Definition, admissible windows, Plancherel and inversion formulas, range, and the transforms in several variables."
---

(sec-stockwell-transform)=
# Stockwell transform

The Stockwell transform, or S-transform, represents a function on the real line as a
function of time and frequency, by means of a window whose width is inversely proportional
to the frequency. For a window $\varphi\in L^2(\mathbb{R})$ it sends $f\in L^2(\mathbb{R})$
to the function
$$
(S_\varphi f)(b,\xi)=(2\pi)^{-1/2}|\xi|\int_{\mathbb{R}}e^{-ix\xi}f(x)\,
\overline{\varphi(\xi(x-b))}\,dx
$$
of the time $b\in\mathbb{R}$ and the frequency $\xi\in\mathbb{R}\setminus\{0\}$
({prf:ref}`def-stockwell-transform`); the Gaussian window
$\varphi(x)=e^{-x^2/2}$ is the standard example ({prf:ref}`ex-stockwell-gaussian`). Like
the short-time Fourier transform it modulates by $e^{-ix\xi}$, with a phase that does not
move with the window, and like the wavelet transform it dilates the window.

This page contains:

* the facts on the Fourier transform that the page uses
  ({prf:ref}`def-fourier-transform-l1`, {prf:ref}`thm-plancherel-euclidean`,
  {prf:ref}`lem-fourier-affine-rules`, and {prf:ref}`lem-plancherel-extended`);
* the definition of the transform, its expression through the Fourier transform of $f$, its
  continuity, and its behaviour under translations and dilations
  ({prf:ref}`def-stockwell-transform`,
  {prf:ref}`prop-stockwell-fourier`, {prf:ref}`prop-stockwell-continuity`,
  and {prf:ref}`prop-stockwell-covariance`);
* the inversion formula by integration over time, which gives back the Fourier transform
  ({prf:ref}`thm-stockwell-time-marginal`);
* the relation with the wavelet transform ({prf:ref}`prop-stockwell-wavelet`);
* the admissible windows, for which the transform is a multiple of an isometry
  ({prf:ref}`def-stockwell-admissible`, {prf:ref}`thm-stockwell-plancherel`, and
  {prf:ref}`cor-stockwell-injective`); the Gaussian window is not admissible
  ({prf:ref}`prop-stockwell-admissible-criterion` and
  {prf:ref}`ex-stockwell-admissible-window`);
* the reconstruction formula and the range of the transform, a reproducing kernel Hilbert
  space ({prf:ref}`thm-stockwell-reconstruction` and {prf:ref}`thm-stockwell-range`);
* the transforms in several variables ({prf:ref}`def-stockwell-multidimensional`,
  {prf:ref}`thm-stockwell-multidimensional`, and
  {prf:ref}`cor-stockwell-nonisotropic`).

Functions are complex-valued, $dx$ is Lebesgue measure on $\mathbb{R}^n$, $x\cdot y$ is the
standard inner product of $\mathbb{R}^n$, and
$\langle f,g\rangle=\int_{\mathbb{R}^n}f\overline{g}\,dx$ is the inner product of
$L^2(\mathbb{R}^n)$ ({prf:ref}`ex-hilbert-spaces`), with norm $\|\cdot\|$; $\|\cdot\|_1$ is
the norm of $L^1$. Integrals of nonnegative measurable functions take values in $[0,\infty]$, and
$0\cdot\infty=0$. Frequencies are angular: the frequency $\xi$ belongs to the oscillation
$x\mapsto e^{ix\xi}$. The set $\mathbb{R}\setminus\{0\}$ is written $\mathbb{R}^*$.

(sec-stockwell-fourier-facts)=
## The Fourier transform

:::{prf:definition} Fourier transform of an integrable function
:label: def-fourier-transform-l1

The *Fourier transform* of $f\in L^1(\mathbb{R}^n)$ is the function
$\hat f\colon\mathbb{R}^n\to\mathbb{C}$,
$$
\hat f(\eta)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}e^{-ix\cdot\eta}f(x)\,dx .
$$
It is bounded by $(2\pi)^{-n/2}\|f\|_1$, and it is continuous by dominated convergence.
:::

:::{prf:theorem} Plancherel theorem
:label: thm-plancherel-euclidean

There is a unique unitary operator $\mathcal{F}$ of $L^2(\mathbb{R}^n)$ onto itself with
$\mathcal{F}f=\hat f$ for every $f\in L^1(\mathbb{R}^n)\cap L^2(\mathbb{R}^n)$. In particular
$\langle\mathcal{F}f,\mathcal{F}g\rangle=\langle f,g\rangle$ for all
$f,g\in L^2(\mathbb{R}^n)$. For $f\in L^2(\mathbb{R}^n)$ one also writes $\hat f$ for
$\mathcal{F}f$. The inverse is given by $(\mathcal{F}^{-1}f)(x)=(\mathcal{F}f)(-x)$. The operator
$\mathcal{F}$ maps the space $\mathcal{S}(\mathbb{R}^n)$ of rapidly decreasing functions, the smooth functions
all of whose partial derivatives remain bounded after multiplication by any polynomial, onto itself, and for $\theta\in\mathcal{S}(\mathbb{R}^n)$ and every $x\in\mathbb{R}^n$,
$\theta(x)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}e^{ix\cdot\eta}\hat\theta(\eta)\,d\eta$.
:::

The theorem is given here without proof.

:::{prf:lemma} Affine changes of variable
:label: lem-fourier-affine-rules

Let $\varphi\in L^2(\mathbb{R}^n)$, $b,\xi\in\mathbb{R}^n$, and
$A\in\operatorname{GL}(n,\mathbb{R})$, and put
$\varphi_{b,\xi,A}(x)=(2\pi)^{-n/2}|\det A|\,e^{ix\cdot\xi}\varphi(A(x-b))$. Then
$\varphi_{b,\xi,A}\in L^2(\mathbb{R}^n)$,
$\|\varphi_{b,\xi,A}\|^2=(2\pi)^{-n}|\det A|\,\|\varphi\|^2$, and, for almost every
$\eta\in\mathbb{R}^n$,
$$
\widehat{\varphi_{b,\xi,A}}(\eta)=(2\pi)^{-n/2}e^{-ib\cdot(\eta-\xi)}\,
\hat\varphi\bigl((A^{-1})^{\mathsf{T}}(\eta-\xi)\bigr).
$$
:::

:::{prf:proof}
The substitution $y=A(x-b)$, $dy=|\det A|\,dx$, gives the norm. If moreover
$\varphi\in L^1(\mathbb{R}^n)$, the same substitution, with $x=b+A^{-1}y$, gives
$$
\begin{aligned}
\widehat{\varphi_{b,\xi,A}}(\eta)
&=(2\pi)^{-n}\int_{\mathbb{R}^n}e^{-i(b+A^{-1}y)\cdot(\eta-\xi)}\varphi(y)\,dy\\
&=(2\pi)^{-n/2}e^{-ib\cdot(\eta-\xi)}\hat\varphi\bigl((A^{-1})^{\mathsf{T}}(\eta-\xi)\bigr),
\end{aligned}
$$
since $(A^{-1}y)\cdot(\eta-\xi)=y\cdot(A^{-1})^{\mathsf{T}}(\eta-\xi)$. Both sides are
bounded linear functions of $\varphi\in L^2(\mathbb{R}^n)$ with values in $L^2(\mathbb{R}^n)$, by
the norm formula and {prf:ref}`thm-plancherel-euclidean`. The space
$L^1(\mathbb{R}^n)\cap L^2(\mathbb{R}^n)$ is dense in $L^2(\mathbb{R}^n)$, because the truncations
$\varphi1_{\{|x|\leq k\}}$ converge to $\varphi$ in $L^2(\mathbb{R}^n)$ by dominated convergence, and
they are integrable by Hölder's inequality ({prf:ref}`thm-lp-spaces`). So the formula holds for
every $\varphi\in L^2(\mathbb{R}^n)$.
:::

:::{prf:lemma} Square integrals of inverse Fourier integrals
:label: lem-plancherel-extended

Let $H\in L^1(\mathbb{R}^n)$ and
$h(b)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}e^{ib\cdot\eta}H(\eta)\,d\eta$ for $b\in\mathbb{R}^n$. Then
$$
\int_{\mathbb{R}^n}|h(b)|^2\,db=\int_{\mathbb{R}^n}|H(\eta)|^2\,d\eta
$$
in $[0,\infty]$. If both sides are finite, then $h=\mathcal{F}^{-1}H$ almost everywhere.
:::

:::{prf:proof}
If $H\in L^2(\mathbb{R}^n)$, then $h(b)=\hat H(-b)=(\mathcal{F}^{-1}H)(b)$ for almost every $b$
by {prf:ref}`thm-plancherel-euclidean`, and $\mathcal{F}^{-1}$ preserves the norm. It
remains to show that $H\in L^2(\mathbb{R}^n)$ whenever $h\in L^2(\mathbb{R}^n)$. In that case let
$u=\mathcal{F}h\in L^2(\mathbb{R}^n)$, and let $\theta\in\mathcal{S}(\mathbb{R}^n)$. By Fubini's
theorem and the inversion formula of {prf:ref}`thm-plancherel-euclidean`,
$$
\int_{\mathbb{R}^n}h(b)\hat\theta(b)\,db
=\int_{\mathbb{R}^n}H(\eta)\,(2\pi)^{-n/2}\int_{\mathbb{R}^n}e^{ib\cdot\eta}\hat\theta(b)\,db\,d\eta
=\int_{\mathbb{R}^n}H(\eta)\theta(\eta)\,d\eta .
$$
On the other hand, the Fourier transform of the conjugate of $\hat\theta$ is the conjugate of
$\mathcal{F}^{-1}\hat\theta=\theta$, so, since $\mathcal{F}$ preserves inner products,
$$
\int_{\mathbb{R}^n}h(b)\hat\theta(b)\,db=\bigl\langle h,\overline{\hat\theta}\,\bigr\rangle
=\bigl\langle u,\overline{\theta}\,\bigr\rangle=\int_{\mathbb{R}^n}u(\eta)\theta(\eta)\,d\eta .
$$
Hence $\int(H-u)\theta\,d\eta=0$ for every $\theta\in\mathcal{S}(\mathbb{R}^n)$, in particular for
every smooth function $\theta$ with compact support. As $H-u$ is integrable on bounded sets,
the fundamental lemma of the calculus of variations
({prf:ref}`lem-fundamental-lemma-calculus-variations`), applied to its real and imaginary parts,
gives $H=u$ almost everywhere, and $H\in L^2(\mathbb{R}^n)$.
:::

(sec-stockwell-definition)=
## The Stockwell transform

:::{prf:definition} Stockwell transform
:label: def-stockwell-transform

Let $\varphi\in L^2(\mathbb{R})$, called the *window*. For $b\in\mathbb{R}$ and
$\xi\in\mathbb{R}^*$, let $\varphi_{b,\xi}\in L^2(\mathbb{R})$ be the function
$$
\varphi_{b,\xi}(x)=(2\pi)^{-1/2}|\xi|\,e^{ix\xi}\varphi(\xi(x-b)).
$$
The *Stockwell transform*, or *S-transform*, of $f\in L^2(\mathbb{R})$ with window
$\varphi$ is the function $S_\varphi f\colon\mathbb{R}\times\mathbb{R}^*\to\mathbb{C}$,
$$
(S_\varphi f)(b,\xi)=\langle f,\varphi_{b,\xi}\rangle
=(2\pi)^{-1/2}|\xi|\int_{\mathbb{R}}e^{-ix\xi}f(x)\,\overline{\varphi(\xi(x-b))}\,dx .
$$
By {prf:ref}`lem-fourier-affine-rules`, with $n=1$ and $A=\xi$,
$\|\varphi_{b,\xi}\|^2=|\xi|\,\|\varphi\|^2/(2\pi)$, so the Cauchy–Schwarz inequality
({prf:ref}`prop-cauchy-schwarz`) gives
$|(S_\varphi f)(b,\xi)|\leq(|\xi|/2\pi)^{1/2}\|f\|\,\|\varphi\|$. The map $f\mapsto S_\varphi f$
is linear.
:::

:::{prf:example} Gaussian window
:label: ex-stockwell-gaussian

For the Gaussian window $\varphi(x)=e^{-x^2/2}$,
$$
(S_\varphi f)(b,\xi)=(2\pi)^{-1/2}|\xi|\int_{\mathbb{R}}e^{-ix\xi}f(x)\,e^{-\xi^2(x-b)^2/2}\,dx :
$$
the function $f$ is seen through a Gaussian centred at $b$, of standard deviation $1/|\xi|$, narrow
at high frequencies and wide at low ones. In terms of the frequency $\nu=\xi/2\pi$ in cycles, the
Gaussian window $\varphi(x)=(2\pi)^{-1}e^{-x^2/8\pi^2}$ gives
$$
(S_\varphi f)(b,2\pi\nu)=\frac{|\nu|}{\sqrt{2\pi}}\int_{\mathbb{R}}f(x)\,e^{-\nu^2(x-b)^2/2}\,
e^{-2\pi ix\nu}\,dx ,
$$
the form used in signal processing, in which the standard deviation is $1/|\nu|$, one period of the
oscillation.
:::

:::{prf:proposition} The transform on the Fourier side
:label: prop-stockwell-fourier

Let $\varphi,f\in L^2(\mathbb{R})$, $b\in\mathbb{R}$, and $\xi\in\mathbb{R}^*$. Then
$$
(S_\varphi f)(b,\xi)=(2\pi)^{-1/2}e^{-ib\xi}\int_{\mathbb{R}}e^{ib\eta}\,\hat f(\eta)\,
\overline{\hat\varphi\Bigl(\frac{\eta}{\xi}-1\Bigr)}\,d\eta .
$$
:::

:::{prf:proof}
By {prf:ref}`lem-fourier-affine-rules`, with $n=1$ and $A=\xi$,
$\widehat{\varphi_{b,\xi}}(\eta)=(2\pi)^{-1/2}e^{-ib(\eta-\xi)}\hat\varphi(\eta/\xi-1)$. By
{prf:ref}`thm-plancherel-euclidean`,
$(S_\varphi f)(b,\xi)=\langle f,\varphi_{b,\xi}\rangle=\langle\hat f,\widehat{\varphi_{b,\xi}}\rangle$,
which is the right side.
:::

:::{prf:proposition} Continuity
:label: prop-stockwell-continuity

Let $\varphi\in L^2(\mathbb{R})$. The map $\mathbb{R}\times\mathbb{R}^*\to L^2(\mathbb{R})$,
$(b,\xi)\mapsto\varphi_{b,\xi}$, is continuous. Consequently $S_\varphi f$ is a continuous function
on $\mathbb{R}\times\mathbb{R}^*$ for every $f\in L^2(\mathbb{R})$.
:::

:::{prf:proof}
Let $(b_k,\xi_k)\to(b,\xi)$ in $\mathbb{R}\times\mathbb{R}^*$. If $\theta$ is a continuous function
with compact support, the functions $\theta_{b_k,\xi_k}$ vanish outside a common compact set, since
the $\xi_k$ are bounded away from $0$ and the $b_k$ are bounded, and they converge to
$\theta_{b,\xi}$ uniformly, since $\theta$ is uniformly continuous; so they converge in
$L^2(\mathbb{R})$. In general let $\varepsilon>0$, and choose a continuous $\theta$ with compact
support and $\|\varphi-\theta\|\leq\varepsilon$, which exists by
{prf:ref}`lem-mollification`(4), applied to the real and imaginary parts of $\varphi$. By {prf:ref}`def-stockwell-transform`, applied to the window
$\varphi-\theta$, $\|\varphi_{c,\zeta}-\theta_{c,\zeta}\|\leq(|\zeta|/2\pi)^{1/2}\varepsilon$ for all
$(c,\zeta)$, so
$$
\limsup_{k\to\infty}\|\varphi_{b_k,\xi_k}-\varphi_{b,\xi}\|\leq2(|\xi|/2\pi)^{1/2}\varepsilon .
$$
As $\varepsilon$ is arbitrary, $\varphi_{b_k,\xi_k}\to\varphi_{b,\xi}$. The last assertion follows from
the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`).
:::

:::{prf:proposition} Translations and dilations
:label: prop-stockwell-covariance

Let $\varphi,f\in L^2(\mathbb{R})$, $s\in\mathbb{R}$, and $a\in\mathbb{R}^*$, and put
$(T_sf)(x)=f(x-s)$ and $(D_af)(x)=|a|^{1/2}f(ax)$. For all $b\in\mathbb{R}$ and
$\xi\in\mathbb{R}^*$:

1. $(S_\varphi T_sf)(b,\xi)=e^{-is\xi}(S_\varphi f)(b-s,\xi)$;
1. $(S_\varphi D_af)(b,\xi)=|a|^{1/2}(S_\varphi f)(ab,\xi/a)$.
:::

:::{prf:proof}
(1) Since $\varphi_{b,\xi}(x+s)=e^{is\xi}\varphi_{b-s,\xi}(x)$, the substitution $x\mapsto x+s$ gives
$\langle T_sf,\varphi_{b,\xi}\rangle=e^{-is\xi}\langle f,\varphi_{b-s,\xi}\rangle$.
(2) Since $\varphi_{b,\xi}(y/a)=|a|\,\varphi_{ab,\xi/a}(y)$, the substitution $y=ax$ gives
$\langle D_af,\varphi_{b,\xi}\rangle=|a|^{1/2}|a|^{-1}\int_{\mathbb{R}}f(y)\,
\overline{\varphi_{b,\xi}(y/a)}\,dy=|a|^{1/2}\langle f,\varphi_{ab,\xi/a}\rangle$.
:::

:::{prf:theorem} Integration over time
:label: thm-stockwell-time-marginal

Let $\varphi,f\in L^1(\mathbb{R})\cap L^2(\mathbb{R})$ and $\xi\in\mathbb{R}^*$. The function
$b\mapsto(S_\varphi f)(b,\xi)$ is integrable, and
$$
\int_{\mathbb{R}}(S_\varphi f)(b,\xi)\,db=\hat f(\xi)\,\overline{\int_{\mathbb{R}}\varphi(y)\,dy} .
$$
In particular, if $\int_{\mathbb{R}}\varphi(y)\,dy=1$, then
$f=\mathcal{F}^{-1}\bigl(\xi\mapsto\int_{\mathbb{R}}(S_\varphi f)(b,\xi)\,db\bigr)$.
:::

:::{prf:proof}
For fixed $x$, the substitution $y=\xi(x-b)$ gives
$\int_{\mathbb{R}}|\xi|\,|\varphi(\xi(x-b))|\,db=\|\varphi\|_1$, so
$$
(2\pi)^{-1/2}\int_{\mathbb{R}}\int_{\mathbb{R}}|\xi|\,|f(x)|\,|\varphi(\xi(x-b))|\,db\,dx
=(2\pi)^{-1/2}\|f\|_1\|\varphi\|_1<\infty .
$$
Fubini's theorem therefore applies: $(S_\varphi f)(\cdot,\xi)$ is integrable, and its integral is
$$
(2\pi)^{-1/2}\int_{\mathbb{R}}e^{-ix\xi}f(x)
\Bigl(\int_{\mathbb{R}}|\xi|\,\overline{\varphi(\xi(x-b))}\,db\Bigr)dx
=\hat f(\xi)\,\overline{\int_{\mathbb{R}}\varphi(y)\,dy} .
$$
The last assertion follows from {prf:ref}`thm-plancherel-euclidean`, since the one point $\xi=0$
does not matter.
:::

:::{prf:proposition} Relation with the wavelet transform
:label: prop-stockwell-wavelet

For $\psi,f\in L^2(\mathbb{R})$, $b\in\mathbb{R}$, and $a\in\mathbb{R}^*$ let
$\psi^{b,a}(x)=|a|^{-1/2}\psi((x-b)/a)$, and let
$(W_\psi f)(b,a)=\langle f,\psi^{b,a}\rangle$ be the wavelet transform of $f$ with respect to $\psi$.
Let $\varphi\in L^2(\mathbb{R})$ and $\psi(x)=e^{ix}\varphi(x)$. Then, for all
$f\in L^2(\mathbb{R})$, $b\in\mathbb{R}$, and $\xi\in\mathbb{R}^*$,
$$
(S_\varphi f)(b,\xi)=(2\pi)^{-1/2}\,e^{-ib\xi}\,|\xi|^{1/2}\,(W_\psi f)(b,1/\xi).
$$
:::

:::{prf:proof}
By the definition of $\psi$,
$\psi^{b,1/\xi}(x)=|\xi|^{1/2}\psi(\xi(x-b))=|\xi|^{1/2}e^{ix\xi}e^{-ib\xi}\varphi(\xi(x-b))$, so
$\varphi_{b,\xi}=(2\pi)^{-1/2}|\xi|^{1/2}e^{ib\xi}\psi^{b,1/\xi}$. Taking the inner product of $f$ with
both sides gives the formula.
:::

(sec-stockwell-inversion)=
## Admissible windows and inversion

:::{prf:definition} Admissible window
:label: def-stockwell-admissible

The *admissibility constant* of a window $\varphi\in L^2(\mathbb{R})$ is
$$
c_\varphi=\int_{\mathbb{R}}\frac{|\hat\varphi(\zeta)|^2}{|\zeta+1|}\,d\zeta
=\int_{\mathbb{R}}\frac{|\hat\varphi(\xi-1)|^2}{|\xi|}\,d\xi\in[0,\infty].
$$
The window is *admissible* if $\varphi\neq0$ and $c_\varphi<\infty$; then
$0<c_\varphi<\infty$. Let $\mu$ be the measure $d\mu(b,\xi)=db\,d\xi/|\xi|$ on
$\mathbb{R}\times\mathbb{R}^*$.
:::

:::{prf:theorem} Plancherel formula for the Stockwell transform
:label: thm-stockwell-plancherel

1. For all $\varphi,f\in L^2(\mathbb{R})$, in $[0,\infty]$,
   $$
   \int_{\mathbb{R}\times\mathbb{R}^*}|(S_\varphi f)(b,\xi)|^2\,d\mu(b,\xi)=c_\varphi\|f\|^2 .
   $$
1. Let $\varphi$ and $\psi$ be admissible windows. Then, for all $f,g\in L^2(\mathbb{R})$,
   $$
   \int_{\mathbb{R}\times\mathbb{R}^*}(S_\varphi f)(b,\xi)\,\overline{(S_\psi g)(b,\xi)}\,d\mu(b,\xi)
   =c_{\varphi,\psi}\,\langle f,g\rangle,\qquad
   c_{\varphi,\psi}=\int_{\mathbb{R}}\overline{\hat\varphi(\zeta)}\,\hat\psi(\zeta)\,
   \frac{d\zeta}{|\zeta+1|},
   $$
   where both integrals converge absolutely.

In particular, if $\varphi$ is admissible, $c_\varphi^{-1/2}S_\varphi$ is an isometry of
$L^2(\mathbb{R})$ into $L^2(\mu)$; if $\varphi\neq0$ is not admissible, $S_\varphi f\notin L^2(\mu)$
for every $f\neq0$.
:::

:::{prf:proof}
For $\xi\in\mathbb{R}^*$ put
$H_{\varphi,\xi}(\eta)=\hat f(\eta)\,\overline{\hat\varphi(\eta/\xi-1)}$, a product of two functions in
$L^2(\mathbb{R})$ and so an integrable function ({prf:ref}`thm-lp-spaces`). By
{prf:ref}`prop-stockwell-fourier`, $e^{ib\xi}(S_\varphi f)(b,\xi)=
(2\pi)^{-1/2}\int_{\mathbb{R}}e^{ib\eta}H_{\varphi,\xi}(\eta)\,d\eta$.

(1) By {prf:ref}`lem-plancherel-extended`,
$\int_{\mathbb{R}}|(S_\varphi f)(b,\xi)|^2\,db=
\int_{\mathbb{R}}|\hat f(\eta)|^2|\hat\varphi(\eta/\xi-1)|^2\,d\eta$ for every $\xi\in\mathbb{R}^*$.
The function $S_\varphi f$ is continuous ({prf:ref}`prop-stockwell-continuity`), hence
measurable, so Tonelli's theorem gives
$$
\int_{\mathbb{R}\times\mathbb{R}^*}|S_\varphi f|^2\,d\mu
=\int_{\mathbb{R}}|\hat f(\eta)|^2\Bigl(\int_{\mathbb{R}^*}\Bigl|\hat\varphi\Bigl(\frac{\eta}{\xi}-1
\Bigr)\Bigr|^2\,\frac{d\xi}{|\xi|}\Bigr)d\eta .
$$
For $\eta\neq0$, the substitution $\zeta=\eta/\xi-1$ is a bijection of $\mathbb{R}^*$ onto
$\mathbb{R}\setminus\{-1\}$ with $d\xi/|\xi|=d\zeta/|\zeta+1|$, so the inner integral is $c_\varphi$.
Since $\|\hat f\|=\|f\|$, this proves (1).

(2) By (1), $S_\varphi f$ and $S_\psi g$ lie in $L^2(\mu)$, so the first integral converges absolutely,
and so does the second, by Hölder's inequality for the measure $d\zeta/|\zeta+1|$. For almost every
$\xi$ the functions $H_{\varphi,\xi}$ and
$G_{\psi,\xi}(\eta)=\hat g(\eta)\,\overline{\hat\psi(\eta/\xi-1)}$ lie in $L^2(\mathbb{R})$, by the
proof of (1). For these $\xi$, {prf:ref}`lem-plancherel-extended` and
{prf:ref}`thm-plancherel-euclidean` give
$$
\int_{\mathbb{R}}(S_\varphi f)(b,\xi)\,\overline{(S_\psi g)(b,\xi)}\,db
=\langle H_{\varphi,\xi},G_{\psi,\xi}\rangle
=\int_{\mathbb{R}}\hat f(\eta)\overline{\hat g(\eta)}\;
\overline{\hat\varphi\Bigl(\frac{\eta}{\xi}-1\Bigr)}\,\hat\psi\Bigl(\frac{\eta}{\xi}-1\Bigr)d\eta .
$$
By Hölder's inequality and the proof of (1), the integral of the absolute value of the last integrand
against $d\eta\,d\xi/|\xi|$ is at most $(c_\varphi c_\psi)^{1/2}\|f\|\,\|g\|$. So Fubini's theorem and the
substitution of (1) give $c_{\varphi,\psi}\langle\hat f,\hat g\rangle=c_{\varphi,\psi}\langle f,g\rangle$.

The last assertions restate (1).
:::

:::{prf:corollary} Injectivity
:label: cor-stockwell-injective

For every window $\varphi\neq0$ in $L^2(\mathbb{R})$, admissible or not, the Stockwell transform
$f\mapsto S_\varphi f$ is injective on $L^2(\mathbb{R})$.
:::

:::{prf:proof}
If $S_\varphi f=0$, then $c_\varphi\|f\|^2=0$ by {prf:ref}`thm-stockwell-plancherel`(1), and
$c_\varphi>0$ since $\hat\varphi\neq0$. Hence $f=0$.
:::

:::{prf:proposition} Admissibility of integrable windows
:label: prop-stockwell-admissible-criterion

Let $\varphi\in L^1(\mathbb{R})\cap L^2(\mathbb{R})$ with $\varphi\neq0$.

1. If $\varphi$ is admissible, then $\hat\varphi(-1)=0$, that is,
   $\int_{\mathbb{R}}e^{ix}\varphi(x)\,dx=0$.
1. If $\hat\varphi(-1)=0$ and $\int_{\mathbb{R}}|x|\,|\varphi(x)|\,dx<\infty$, then $\varphi$ is
   admissible.

In particular, no Gaussian window $\varphi(x)=\beta e^{-\alpha x^2}$, with $\alpha>0$ and
$\beta\neq0$, is admissible.
:::

:::{prf:proof}
(1) The function $\hat\varphi$ is continuous ({prf:ref}`def-fourier-transform-l1`). If
$\hat\varphi(-1)\neq0$, there are $\delta,r>0$ with $|\hat\varphi(\zeta)|^2\geq\delta$ for
$|\zeta+1|<r$, and
$c_\varphi\geq\delta\int_{|\zeta+1|<r}|\zeta+1|^{-1}\,d\zeta=\infty$.
(2) Since $|e^{is}-e^{it}|\leq|s-t|$ for real $s$ and $t$,
$|\hat\varphi(\zeta)|=|\hat\varphi(\zeta)-\hat\varphi(-1)|\leq C|\zeta+1|$ with
$C=(2\pi)^{-1/2}\int_{\mathbb{R}}|x|\,|\varphi(x)|\,dx$. Hence
$$
c_\varphi\leq\int_{|\zeta+1|\leq1}C^2|\zeta+1|\,d\zeta+\int_{|\zeta+1|>1}|\hat\varphi(\zeta)|^2\,d\zeta
\leq C^2+\|\varphi\|^2<\infty .
$$
For the Gaussian window, $\hat\varphi(\zeta)=\beta(2\alpha)^{-1/2}e^{-\zeta^2/4\alpha}$, which has no
zero.
:::

:::{prf:example} An admissible window with nonzero integral
:label: ex-stockwell-admissible-window

Let $\varphi(x)=(1+ix)e^{-x^2/2}$. The function $e^{-x^2/2}$ is its own Fourier transform, and
$ixe^{-x^2/2}=-i\frac{d}{dx}e^{-x^2/2}$, whose Fourier transform is $\zeta e^{-\zeta^2/2}$ by an
integration by parts. So $\hat\varphi(\zeta)=(1+\zeta)e^{-\zeta^2/2}$, which vanishes at $-1$, and
$\varphi$ is admissible, with
$$
c_\varphi=\int_{\mathbb{R}}|1+\zeta|\,e^{-\zeta^2}\,d\zeta=e^{-1}+\int_{-1}^1e^{-\zeta^2}\,d\zeta .
$$
Moreover $\int_{\mathbb{R}}\varphi(x)\,dx=(2\pi)^{1/2}\neq0$. Hence both inversion formulas,
{prf:ref}`thm-stockwell-time-marginal` (for the window $(2\pi)^{-1/2}\varphi$) and
{prf:ref}`thm-stockwell-plancherel`, are available for this window. For a Gaussian window only the
first is.
:::

:::{prf:theorem} Reconstruction formula
:label: thm-stockwell-reconstruction

Let $\varphi\in L^2(\mathbb{R})$ be an admissible window and $f\in L^2(\mathbb{R})$. Then
$$
f=\frac{1}{c_\varphi}\int_{\mathbb{R}\times\mathbb{R}^*}(S_\varphi f)(b,\xi)\,\varphi_{b,\xi}\,
d\mu(b,\xi)
$$
in the following sense. For a compact set $K\subseteq\mathbb{R}\times\mathbb{R}^*$ there is a unique
$f_K\in L^2(\mathbb{R})$ with
$$
\langle f_K,g\rangle=\frac{1}{c_\varphi}\int_K(S_\varphi f)(b,\xi)\,
\langle\varphi_{b,\xi},g\rangle\,d\mu(b,\xi)\qquad\text{for all }g\in L^2(\mathbb{R}),
$$
and if $K_1\subseteq K_2\subseteq\cdots$ are compact sets with union $\mathbb{R}\times\mathbb{R}^*$,
then $\|f-f_{K_j}\|\to0$ as $j\to\infty$.
:::

:::{prf:proof}
Note that $\langle\varphi_{b,\xi},g\rangle=\overline{(S_\varphi g)(b,\xi)}$. By Hölder's inequality
and {prf:ref}`thm-stockwell-plancherel`(1),
$$
\frac{1}{c_\varphi}\int_K|S_\varphi f|\,|S_\varphi g|\,d\mu
\leq\frac{1}{c_\varphi}\,\|S_\varphi f\|_{L^2(\mu)}\|S_\varphi g\|_{L^2(\mu)}=\|f\|\,\|g\| .
$$
So the conjugate of the right side of the formula for $\langle f_K,g\rangle$ is a bounded linear
functional of $g$, and $f_K$ exists and is unique by the Riesz–Fréchet representation theorem
({prf:ref}`thm-riesz-frechet`). By {prf:ref}`thm-stockwell-plancherel`(2) with $\psi=\varphi$, for
$\|g\|\leq1$,
$$
|\langle f-f_K,g\rangle|=\frac{1}{c_\varphi}\Bigl|\int_{(\mathbb{R}\times\mathbb{R}^*)\setminus K}
S_\varphi f\;\overline{S_\varphi g}\,d\mu\Bigr|
\leq c_\varphi^{-1/2}\Bigl(\int_{(\mathbb{R}\times\mathbb{R}^*)\setminus K}
|S_\varphi f|^2\,d\mu\Bigr)^{1/2}.
$$
The supremum over $g$ of the left side is $\|f-f_K\|$. For $K=K_j$ the right side tends to $0$ by
dominated convergence, as $S_\varphi f\in L^2(\mu)$.
:::

:::{prf:theorem} Range of the Stockwell transform
:label: thm-stockwell-range

Let $\varphi\in L^2(\mathbb{R})$ be an admissible window. The space
$\mathcal{R}_\varphi=\{S_\varphi f:f\in L^2(\mathbb{R})\}$, with the inner product of $L^2(\mu)$, is a
reproducing kernel Hilbert space of continuous functions on $\mathbb{R}\times\mathbb{R}^*$, closed in
$L^2(\mu)$, with reproducing kernel
$$
K_\varphi\bigl((b,\xi),(b',\xi')\bigr)=\frac{1}{c_\varphi}\,
\langle\varphi_{b',\xi'},\varphi_{b,\xi}\rangle .
$$
A function $F\in L^2(\mu)$ is equal almost everywhere to an element of $\mathcal{R}_\varphi$ if and only
if, for almost every $(b,\xi)$,
$$
F(b,\xi)=\int_{\mathbb{R}\times\mathbb{R}^*}K_\varphi\bigl((b,\xi),(b',\xi')\bigr)\,F(b',\xi')\,
d\mu(b',\xi').
$$
:::

:::{prf:proof}
The elements of $\mathcal{R}_\varphi$ are continuous functions
({prf:ref}`prop-stockwell-continuity`), and two of them that agree almost everywhere are equal,
since $\mu$ is positive on nonempty open sets. By {prf:ref}`thm-stockwell-plancherel`,
$c_\varphi^{-1/2}S_\varphi$ is an isometry of $L^2(\mathbb{R})$ onto $\mathcal{R}_\varphi$, so
$\mathcal{R}_\varphi$ is complete, and it is closed in $L^2(\mu)$. For $x=(b,\xi)$ write
$\varphi_x=\varphi_{b,\xi}$ and $k_x=c_\varphi^{-1}S_\varphi\varphi_x\in\mathcal{R}_\varphi$. For
$F=S_\varphi f$, {prf:ref}`thm-stockwell-plancherel`(2) gives
$$
\langle F,k_x\rangle_{L^2(\mu)}=c_\varphi^{-1}\langle S_\varphi f,S_\varphi\varphi_x\rangle_{L^2(\mu)}
=\langle f,\varphi_x\rangle=F(x).
$$
So the evaluation at $x$ is continuous, with kernel function $k_x$, and the reproducing kernel is
$K_\varphi(x,y)=k_y(x)=c_\varphi^{-1}\langle\varphi_y,\varphi_x\rangle$
({prf:ref}`def-rkhs-kernel`).

Let $P$ be the orthogonal projection of $L^2(\mu)$ onto $\mathcal{R}_\varphi$
({prf:ref}`def-orthogonal-projection`). For $F\in L^2(\mu)$ and every $x$, since $P$ is
self-adjoint and $Pk_x=k_x$ ({prf:ref}`prop-orthogonal-projection`),
$$
(PF)(x)=\langle PF,k_x\rangle_{L^2(\mu)}=\langle F,k_x\rangle_{L^2(\mu)}
=\int_{\mathbb{R}\times\mathbb{R}^*}F(y)\,\overline{k_x(y)}\,d\mu(y)
=\int_{\mathbb{R}\times\mathbb{R}^*}K_\varphi(x,y)F(y)\,d\mu(y),
$$
because $\overline{k_x(y)}=c_\varphi^{-1}\langle\varphi_y,\varphi_x\rangle=K_\varphi(x,y)$. The class of
$F$ lies in $\mathcal{R}_\varphi$ if and only if $PF=F$ almost everywhere, which is the condition of the
theorem.
:::

(sec-stockwell-several-variables)=
## Several variables

In several variables the dilation by the frequency $\xi$ becomes a linear map that depends on $\xi$.

:::{prf:definition} Stockwell transforms in several variables
:label: def-stockwell-multidimensional

Let $\Omega\subseteq\mathbb{R}^n$ be an open set whose complement has measure zero, and let
$A\colon\Omega\to\operatorname{GL}(n,\mathbb{R})$, $\xi\mapsto A_\xi$, be continuous. The
*Stockwell transform* of $f\in L^2(\mathbb{R}^n)$ with window $\varphi\in L^2(\mathbb{R}^n)$ and
dilations $A$ is the function on $\mathbb{R}^n\times\Omega$ given by
$$
(S^A_\varphi f)(b,\xi)=\langle f,\varphi_{b,\xi,A_\xi}\rangle=(2\pi)^{-n/2}|\det A_\xi|
\int_{\mathbb{R}^n}e^{-ix\cdot\xi}f(x)\,\overline{\varphi(A_\xi(x-b))}\,dx ,
$$
with $\varphi_{b,\xi,A_\xi}$ as in {prf:ref}`lem-fourier-affine-rules`. For $n=1$,
$\Omega=\mathbb{R}^*$, and $A_\xi=\xi$ it is the transform of
{prf:ref}`def-stockwell-transform`. For $\Omega=\mathbb{R}^n$ and $A_\xi=I$ it is the
*short-time Fourier transform*, or *Gabor transform*, with window $\varphi$. For
$\Omega=\{\xi\in\mathbb{R}^n:\xi_j\neq0\text{ for }j=1,\ldots,n\}$ and
$A_\xi=\operatorname{diag}(\xi_1,\ldots,\xi_n)$ it is the *non-isotropic* Stockwell transform.
:::

:::{prf:theorem} Plancherel formula in several variables
:label: thm-stockwell-multidimensional

Let $\Omega$, $A$, and $\varphi$ be as in {prf:ref}`def-stockwell-multidimensional`, let
$w\colon\Omega\to(0,\infty)$ be measurable, fix a Borel representative of $\hat\varphi$, and for $\eta\in\mathbb{R}^n$ put
$$
m(\eta)=\int_\Omega\bigl|\hat\varphi\bigl((A_\xi^{-1})^{\mathsf{T}}(\eta-\xi)\bigr)\bigr|^2
w(\xi)\,d\xi\in[0,\infty].
$$
Another representative of $\hat\varphi$ changes $m$ only on a null set. Then, for every $f\in L^2(\mathbb{R}^n)$, in $[0,\infty]$,
$$
\int_\Omega\int_{\mathbb{R}^n}|(S^A_\varphi f)(b,\xi)|^2\,db\,w(\xi)\,d\xi
=\int_{\mathbb{R}^n}|\hat f(\eta)|^2\,m(\eta)\,d\eta .
$$
Consequently, for a constant $c\in(0,\infty)$, the identity
$$
\langle f,g\rangle=\frac{1}{c}\int_\Omega\int_{\mathbb{R}^n}(S^A_\varphi f)(b,\xi)\,
\overline{(S^A_\varphi g)(b,\xi)}\,db\,w(\xi)\,d\xi ,
$$
with an absolutely convergent integral, holds for all $f,g\in L^2(\mathbb{R}^n)$ if and only if
$m(\eta)=c$ for almost every $\eta$.
:::

:::{prf:proof}
By {prf:ref}`thm-plancherel-euclidean` and {prf:ref}`lem-fourier-affine-rules`,
$$
e^{ib\cdot\xi}(S^A_\varphi f)(b,\xi)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}e^{ib\cdot\eta}\,\hat f(\eta)\,
\overline{\hat\varphi\bigl((A_\xi^{-1})^{\mathsf{T}}(\eta-\xi)\bigr)}\,d\eta ,
$$
where the function multiplied by $e^{ib\cdot\eta}$ is integrable, as a product of two functions in
$L^2(\mathbb{R}^n)$ ({prf:ref}`thm-lp-spaces`). By {prf:ref}`lem-plancherel-extended`, for
every $\xi\in\Omega$,
$$
\int_{\mathbb{R}^n}|(S^A_\varphi f)(b,\xi)|^2\,db=\int_{\mathbb{R}^n}|\hat f(\eta)|^2\,
\bigl|\hat\varphi\bigl((A_\xi^{-1})^{\mathsf{T}}(\eta-\xi)\bigr)\bigr|^2\,d\eta .
$$
Multiplying by $w(\xi)$, integrating over $\Omega$, and exchanging the integrals by Tonelli's theorem
gives the first formula. The function $S^A_\varphi f$ is measurable on $\mathbb{R}^n\times\Omega$, since it
is the integral over $x$ of a measurable function of $(x,b,\xi)$.

If $m=c$ almost everywhere, the first formula says that $f\mapsto c^{-1/2}S^A_\varphi f$ is an isometry
into $L^2$ of the measure $db\,w(\xi)\,d\xi$, so it preserves inner products by polarization
({prf:ref}`prop-polarization`), and the integral converges absolutely by Hölder's inequality.
Conversely, the identity with $g=f$ and the first formula give
$\int|\hat f|^2m\,d\eta=c\int|\hat f|^2\,d\eta$ for every $f\in L^2(\mathbb{R}^n)$. As $\mathcal{F}$ is
onto, $\hat f$ can be the indicator function of any bounded measurable set, so $m=c$ almost everywhere.
:::

:::{prf:corollary} Non-isotropic and short-time Fourier transforms
:label: cor-stockwell-nonisotropic

Let $\varphi\in L^2(\mathbb{R}^n)$, $\varphi\neq0$, and $f,g\in L^2(\mathbb{R}^n)$.

1. Let $S_\varphi$ be the non-isotropic Stockwell transform, and suppose that
   $$
   c_\varphi=\int_{\mathbb{R}^n}\frac{|\hat\varphi(\zeta)|^2}{\prod_{j=1}^n|\zeta_j+1|}\,d\zeta<\infty .
   $$
   Then
   $$
   \langle f,g\rangle=\frac{1}{c_\varphi}\int_{\mathbb{R}^n}\int_{\mathbb{R}^n}(S_\varphi f)(b,\xi)\,
   \overline{(S_\varphi g)(b,\xi)}\,db\,\frac{d\xi}{\prod_{j=1}^n|\xi_j|} .
   $$
1. Let $A_\xi=B$ for all $\xi\in\mathbb{R}^n$, with $B\in\operatorname{GL}(n,\mathbb{R})$. Then
   $$
   \langle f,g\rangle=\frac{1}{\|\varphi\|^2}\int_{\mathbb{R}^n}\int_{\mathbb{R}^n}
   (S^A_\varphi f)(b,\xi)\,\overline{(S^A_\varphi g)(b,\xi)}\,db\,\frac{d\xi}{|\det B|} .
   $$
   For $B=I$ this is the inversion formula of the short-time Fourier transform; no condition on the
   window $\varphi\neq0$ is needed.
:::

:::{prf:proof}
Compute the function $m$ of {prf:ref}`thm-stockwell-multidimensional`.
(1) Take $w(\xi)=\prod_j|\xi_j|^{-1}$. Here $(A_\xi^{-1})^{\mathsf{T}}(\eta-\xi)$ has the coordinates
$\zeta_j=\eta_j/\xi_j-1$. If all $\eta_j$ are different from $0$, which holds for almost every $\eta$,
then $\xi\mapsto\zeta$ is a bijection of $\Omega$ onto $\{\zeta:\zeta_j\neq-1\text{ for all }j\}$ with
$\prod_jd\xi_j/|\xi_j|=\prod_jd\zeta_j/|\zeta_j+1|$, so $m(\eta)=c_\varphi$. It is positive since
$\hat\varphi\neq0$.
(2) Take $w=|\det B|^{-1}$. The substitution $\zeta=(B^{-1})^{\mathsf{T}}(\eta-\xi)$, with
$d\zeta=|\det B|^{-1}d\xi$, gives $m(\eta)=\|\hat\varphi\|^2=\|\varphi\|^2$ for every $\eta$.
:::

% history

Stockwell, Mansinha, and Lowe introduced the transform in 1996, under the name of S transform and with
a Gaussian window, for the analysis of signals {cite:p}`StockwellMansinhaLowe1996`. The formula that gives
back the Fourier transform by integration over time ({prf:ref}`thm-stockwell-time-marginal`) and the
relation with the wavelet transform ({prf:ref}`prop-stockwell-wavelet`) are already in their
paper, as Riba and Wong report (pp. 217–218 of {cite}`RibaWong2013`); the first is also in a paper of Wong
and Zhu of 2007 {cite:p}`WongZhu2007`. Gibson, Lamoureux, and Margrave stressed in 2006 that the
transform is, up to minor modifications, a special case of the continuous wavelet transform, so that the
theory of wavelets applies to it {cite:p}`GibsonLamoureuxMargrave2006`.

Du, Wong, and Zhu gave in 2007 a continuous inversion formula like those of the short-time Fourier
transform and of the wavelet transform {cite:p}`DuWongZhu2007`. Liu and Wong treated the transform in two
variables in the same year {cite:p}`LiuWong2007`, and Riba and Wong introduced in 2013 the transforms in
several variables of {prf:ref}`def-stockwell-multidimensional`, with inversion formulas for them
(Sections 2 to 5 of {cite}`RibaWong2013`). A discrete counterpart was studied by Battisti and Riba, who
decompose periodic signals in orthonormal bases adapted to the window {cite:p}`BattistiRiba2016`.

The definitions and the normalisation follow the paper of Riba and Wong {cite:p}`RibaWong2013`. There the
inversion formula by integration over time is stated for $f\in L^2(\mathbb{R})$, provided that the
integral exists; {prf:ref}`thm-stockwell-time-marginal` assumes that $f$ is also integrable, which
makes it converge absolutely. In several variables that paper gives conditions on the matrices $A_\xi$
under which the inversion formula holds (Theorem 2.3 of {cite}`RibaWong2013`);
{prf:ref}`thm-stockwell-multidimensional` states instead the condition on the function $m$, which is
necessary and sufficient. The facts on the Fourier transform are in the book of Rudin
(Chapter 7 of {cite}`Rudin1991`).
