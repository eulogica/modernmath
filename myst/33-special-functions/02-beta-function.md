(sec-beta-function)=
# The beta function

The beta function is the integral over the unit interval of a product of two powers. For parameters of positive real part, that integral equals a ratio of values of the gamma function.

This page contains the following statements.
* Proposition {prf:ref}`prop-beta-integral-converges`: convergence of the beta integral.
* Definition {prf:ref}`def-beta-integral`: the beta function.
* Theorem {prf:ref}`thm-beta-gamma`: the expression by gamma values.
* Proposition {prf:ref}`prop-beta-positive-integer`: the values at positive integers.

Throughout, the exponential, the powers $x^{s}=\exp(s\ln x)$ for $x>0$, and the improper Riemann integral are those of Lemma {prf:ref}`lem-exponential-logarithm`, and $\Gamma$ is the gamma function of Definition {prf:ref}`def-gamma-integral`. A complex-valued integrand is integrated by separating the real and imaginary parts.

:::{prf:proposition} Convergence of the beta integral
:label: prop-beta-integral-converges

Let $u,v\in\mathbb{C}$ satisfy $\operatorname{Re}u>0$ and $\operatorname{Re}v>0$. The improper Riemann integral $\int_0^{1}x^{u-1}(1-x)^{v-1}\,dx$, of the continuous function $x\mapsto x^{u-1}(1-x)^{v-1}$ on $(0,1)$, converges absolutely. 
:::

:::{prf:proof}
Let $\sigma=\operatorname{Re}u$ and $\tau=\operatorname{Re}v$. For $x\in(0,1)$, $|x^{u-1}(1-x)^{v-1}|=x^{\sigma-1}(1-x)^{\tau-1}$. On $(0,1/2]$ the factor $(1-x)^{\tau-1}$ is the value of the continuous function $w\mapsto w^{\tau-1}$ on $[1/2,1]$, hence is bounded, say by $M$. Lemma {prf:ref}`lem-exponential-logarithm`(1) and (3) give $\int_{\varepsilon}^{1/2}x^{\sigma-1}\,dx=\bigl((1/2)^{\sigma}-\varepsilon^{\sigma}\bigr)/\sigma$, which stays bounded as $\varepsilon\downarrow 0$. The comparison of Lemma {prf:ref}`lem-exponential-logarithm`(4) yields absolute convergence on $(0,1/2]$.

On $[1/2,1)$ the factor $x^{\sigma-1}$ is bounded, say by $M'$. The substitution $w=1-x$ gives $\int_{1/2}^{1-\varepsilon}(1-x)^{\tau-1}\,dx=\int_{\varepsilon}^{1/2}w^{\tau-1}\,dw$, which stays bounded as $\varepsilon\downarrow 0$. Absolute convergence on $[1/2,1)$ follows, and the two pieces give the improper integral on $(0,1)$.
:::

:::{prf:definition} The beta integral
:label: def-beta-integral

Let $u,v\in\mathbb{C}$ satisfy $\operatorname{Re}u>0$ and $\operatorname{Re}v>0$. The *beta function* at the pair $(u,v)$ is

$$
B(u,v)=\int_0^{1}x^{u-1}(1-x)^{v-1}\,dx,
$$

the improper Riemann integral of Proposition {prf:ref}`prop-beta-integral-converges`, of $x\mapsto x^{u-1}(1-x)^{v-1}$ on $(0,1)$. 
:::

:::{prf:theorem} The beta function by gamma values
:label: thm-beta-gamma

Let $s,t\in\mathbb{C}$ satisfy $\operatorname{Re}s>0$ and $\operatorname{Re}t>0$. Then $\Gamma(s)\Gamma(t)=\Gamma(s+t)\,B(s,t)$. 
:::

:::{prf:proof}
Write $\sigma=\operatorname{Re}s$, $\tau=\operatorname{Re}t$, and $\rho=\sigma+\tau=\operatorname{Re}(s+t)>0$. For $b\in\mathbb{C}$ with $\operatorname{Re}b>0$ and for $x>0$, write $f_b(x)=e^{-x}x^{b-1}$. Thus $\Gamma(b)=\int_0^{\infty}f_b$ by Definition {prf:ref}`def-gamma-integral`.

Let $F$ be continuous and complex-valued on a compact rectangle $[a,b]\times[c,d]$. The two iterated integrals $\int_c^d\int_a^b F(x,u)\,dx\,du$ and $\int_a^b\int_c^d F(x,u)\,du\,dx$ exist: for each fixed outer variable the inner integrand is continuous, and the inner integral depends continuously on the outer variable by uniform continuity of $F$. They are equal. Indeed, uniform continuity supplies, for every $\eta>0$, a grid of subrectangles on each of which the oscillation of $F$ is less than $\eta$. The function that takes the value of $F$ at the lower-left corner of each subrectangle is a finite sum of products $\varphi(x)\psi(u)$, and for each such product the two iterated integrals both equal $\bigl(\int_a^b\varphi\bigr)\bigl(\int_c^d\psi\bigr)$. Each iterated integral of $F$ differs from the corresponding iterated integral of this grid function by at most $(b-a)(d-c)\eta$. Therefore the two iterated integrals of $F$ differ by at most $2(b-a)(d-c)\eta$. Since $\eta$ is arbitrary, they agree.

For $u>0$ the substitution $w=(1+u)x$ of Lemma {prf:ref}`lem-exponential-logarithm`(3), first on a compact subinterval of $(0,\infty)$ and then by the improper limit, gives

$$
\int_0^{\infty}e^{-(1+u)x}x^{s+t-1}\,dx=(1+u)^{-(s+t)}\Gamma(s+t),
$$

because $x=w/(1+u)$ contributes the factor $(1+u)^{-(s+t)}$. The same identity with the positive exponents $\sigma$ and $\tau$ gives $\int_0^{\infty}e^{-(1+u)x}x^{\rho-1}\,dx=(1+u)^{-\rho}\Gamma(\rho)$.

Let $0<\varepsilon<R$ and $0<\alpha<\beta$. The integrand $(x,u)\mapsto u^{s-1}e^{-(1+u)x}x^{s+t-1}$ is continuous on $[\varepsilon,R]\times[\alpha,\beta]$. The equality of iterated integrals yields

$$
\int_{\alpha}^{\beta}u^{s-1}\Biggl(\int_{\varepsilon}^{R}e^{-(1+u)x}x^{s+t-1}\,dx\Biggr)du=\int_{\varepsilon}^{R}e^{-x}x^{s+t-1}\Biggl(\int_{\alpha}^{\beta}e^{-ux}u^{s-1}\,du\Biggr)dx.
$$

The substitution $w=ux$ gives $\int_{\alpha}^{\beta}e^{-ux}u^{s-1}\,du=x^{-s}\int_{\alpha x}^{\beta x}e^{-w}w^{s-1}\,dw$. As $\alpha\downarrow 0$ and $\beta\to\infty$, the integral on the right tends to $x^{-s}\Gamma(s)$. The convergence is uniform for $x\in[\varepsilon,R]$: the missing tails satisfy

$$
\Bigl|\int_0^{\alpha x}e^{-w}w^{s-1}\,dw\Bigr|\leq\int_0^{\alpha R}w^{\sigma-1}\,dw=\frac{(\alpha R)^{\sigma}}{\sigma},
$$

and $\int_{\beta x}^{\infty}e^{-w}w^{\sigma-1}\,dw\leq\int_{\beta\varepsilon}^{\infty}e^{-w}w^{\sigma-1}\,dw$, which tends to $0$ as $\beta\to\infty$ by Proposition {prf:ref}`prop-gamma-integral-converges`, while $x^{-\sigma}$ is bounded on $[\varepsilon,R]$. Passing to the limit in the proper integral over $[\varepsilon,R]$ gives

$$
\int_0^{\infty}u^{s-1}\Biggl(\int_{\varepsilon}^{R}e^{-(1+u)x}x^{s+t-1}\,dx\Biggr)du=\Gamma(s)\int_{\varepsilon}^{R}e^{-x}x^{t-1}\,dx.
$$

The improper integral in $u$ on the left converges absolutely for these fixed $\varepsilon$ and $R$: one has $e^{-(1+u)x}\leq e^{-\varepsilon u}e^{-x}$ for $x\geq\varepsilon$, so the inner integral is at most $e^{-\varepsilon u}$ times $\int_{\varepsilon}^{R}e^{-x}x^{\rho-1}\,dx$, and $u^{\sigma-1}e^{-\varepsilon u}$ is integrable on $(0,\infty)$ by the comparison of Lemma {prf:ref}`lem-exponential-logarithm`(4) on $(0,1]$ and on $[1,\infty)$.

Now let $\varepsilon\downarrow 0$ and $R\to\infty$. The right-hand side tends to $\Gamma(s)\Gamma(t)$. For the left-hand side, the inner integral tends to $(1+u)^{-(s+t)}\Gamma(s+t)$ for each $u>0$, and

$$
\Bigl|\int_{\varepsilon}^{R}e^{-(1+u)x}x^{s+t-1}\,dx\Bigr|\leq(1+u)^{-\rho}\Gamma(\rho).
$$

The comparison function $u^{\sigma-1}(1+u)^{-\rho}$ is integrable on $(0,\infty)$: near $0$ it is bounded by a multiple of $u^{\sigma-1}$, and on $[1,\infty)$ it is bounded by $u^{\sigma-1-\rho}=u^{-\tau-1}$. Split the difference of the $u$-integrals into $u\in(0,A]$ and $u>A$. The integral over $u>A$ of the comparison function is arbitrarily small with $A$, uniformly in $\varepsilon$ and $R$. On $(0,A]$, the inner tails $\int_0^{\varepsilon}e^{-x}x^{\rho-1}\,dx$ and $\int_R^{\infty}e^{-x}x^{\rho-1}\,dx$ are independent of $u$, because $e^{-(1+u)x}\leq e^{-x}$, and both tend to $0$. Thus

$$
\Gamma(s)\Gamma(t)=\Gamma(s+t)\int_0^{\infty}\frac{u^{s-1}}{(1+u)^{s+t}}\,du.
$$

It remains to identify the integral. For $0<\alpha<\beta<1$ the substitution $u=v/(1-v)$ is continuously differentiable on $[\alpha,\beta]$, with $1+u=1/(1-v)$ and $du=dv/(1-v)^{2}$. It gives

$$
\int_{u(\alpha)}^{u(\beta)}\frac{u^{s-1}}{(1+u)^{s+t}}\,du=\int_{\alpha}^{\beta}v^{s-1}(1-v)^{t-1}\,dv,
$$

because the powers of $1-v$ are $(1-v)^{1-s}$ from $u^{s-1}$, $(1-v)^{s+t}$ from $(1+u)^{-(s+t)}$, and $(1-v)^{-2}$ from $du$, and $1-s+s+t-2=t-1$. As $\alpha\downarrow 0$ and $\beta\uparrow 1$, the right-hand side tends to $B(s,t)$ by Proposition {prf:ref}`prop-beta-integral-converges` and Definition {prf:ref}`def-beta-integral`, and the left-hand side tends to the improper integral just obtained. Therefore $\Gamma(s)\Gamma(t)=\Gamma(s+t)\,B(s,t)$.
:::

:::{prf:proposition} Beta values at positive integers
:label: prop-beta-positive-integer

Let $u\in\mathbb{C}$ satisfy $\operatorname{Re}u>0$, and let $n\geq 0$ be an integer. Then

$$
B(u,n+1)=\frac{n!}{\prod_{j=0}^{n}(u+j)},
$$

where $0!=1$ and the denominator is not zero, because $\operatorname{Re}(u+j)>0$. 
:::

:::{prf:proof}
For $\operatorname{Re}u>0$, the derivative of $x^{u}$ is $u x^{u-1}$. Integrating from $\varepsilon$ to $1-\varepsilon$ and using $(1-\varepsilon)^{u}\to 1$ and $\varepsilon^{u}\to 0$ gives $B(u,1)=\int_0^{1}x^{u-1}\,dx=1/u$, which is the case $n=0$.

Let $\operatorname{Re}u>0$ and $\operatorname{Re}v>0$, and set $F(x)=x^{u}(1-x)^{v}$ for $x\in(0,1)$. The product rule and the chain rule give

$$
F'(x)=u x^{u-1}(1-x)^{v}-v x^{u}(1-x)^{v-1}.
$$

Integrate from $\varepsilon$ to $1-\varepsilon$. The boundary terms are $F(1-\varepsilon)-F(\varepsilon)$. Their absolute values are $(1-\varepsilon)^{\operatorname{Re}u}\varepsilon^{\operatorname{Re}v}$ and $\varepsilon^{\operatorname{Re}u}(1-\varepsilon)^{\operatorname{Re}v}$, both of which tend to $0$ as $\varepsilon\downarrow 0$. The two integrals that remain are beta integrals, absolutely convergent because $\operatorname{Re}(v+1)>0$ and $\operatorname{Re}(u+1)>0$. Therefore $u B(u,v+1)=v B(u+1,v)$.

The identity is proved for every $u$ of positive real part by induction on $n$. The case $n=0$ is the evaluation $B(u,1)=1/u$. Assume the identity for $n$ and for every complex number of positive real part. The recurrence with this $u$ and with $v=n+1$ gives

$$
u B(u,n+2)=(n+1)B(u+1,n+1)=(n+1)\frac{n!}{\prod_{j=0}^{n}(u+1+j)},
$$

where the second equality is the inductive hypothesis at $u+1$. Since $u\neq 0$, dividing by $u$ produces $B(u,n+2)=(n+1)!/\prod_{j=0}^{n+1}(u+j)$.
:::

% history

The beta integral is stated only for positive real parts. No source for these statements was opened
for this page, so the page does not attribute them.

% formalisation-note

The formalisation note is written in a later pass.
