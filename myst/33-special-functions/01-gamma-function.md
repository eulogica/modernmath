(sec-gamma-function)=
# The gamma function

The gamma function extends the factorial from the natural numbers to the complex plane, except at the non-positive integers, where it has simple poles. For positive real part it is Euler's integral of the exponential decay against a power, and the functional equation determines it everywhere else.

This page contains the following statements.
* Lemma {prf:ref}`lem-exponential-logarithm`: the exponential, the sine, and the Riemann integral.
* Proposition {prf:ref}`prop-gamma-integral-converges`: convergence of Euler's integral.
* Definition {prf:ref}`def-gamma-integral`: the gamma function.
* Theorem {prf:ref}`thm-gamma-functional-equation`: the functional equation.
* Proposition {prf:ref}`prop-gamma-factorial`: the values at the non-negative integers.
* Theorem {prf:ref}`thm-gamma-poles`: the simple poles.
* Theorem {prf:ref}`thm-gamma-limit`: Euler's limit formula.
* Theorem {prf:ref}`thm-gamma-reflection`: the reflection formula.
* Theorem {prf:ref}`thm-bohr-mollerup`: the Bohr–Mollerup theorem.
* Theorem {prf:ref}`thm-legendre-duplication`: the Legendre duplication formula.

Throughout, $\mathbb{N}=\{0,1,2,\dots\}$, the exponential, the logarithm, the power $x^s=\exp(s\ln x)$ for $x>0$, the sine, the cosine, and $\pi$ are those of Lemma {prf:ref}`lem-exponential-logarithm`, and $0!=1$.

:::{prf:lemma} The exponential, the sine, and the Riemann integral
:label: lem-exponential-logarithm

Every nonempty set of real numbers that is bounded above has a least upper bound: the real line is a linear continuum ({prf:ref}`ex-complete-linear-orders` and {prf:ref}`def-complete-linear-order`). Write $\exp z=\sum_{n=0}^{\infty}z^n/n!$ for $z\in\mathbb{C}$.
1. The series converges absolutely. For all complex $z$ and $w$, $\exp(z+w)=\exp z\exp w$, and $\exp 0=1$. For every complex $c$ and every real $t$, the derivative of $t\mapsto\exp(ct)$ is $c\exp(ct)$. On $\mathbb{R}$ the derivative of $\exp$ is $\exp$ itself, $\exp x>0$, and $\exp\colon\mathbb{R}\to(0,\infty)$ is a bijection. Its inverse $\ln\colon(0,\infty)\to\mathbb{R}$ is strictly increasing and differentiable, with derivative $1/x$, and $\ln(xy)=\ln x+\ln y$. If $u$ and $v$ are differentiable real functions, then $(uv)'=u'v+uv'$, and the same rule holds for complex-valued functions of a real variable by separating real and imaginary parts. For $x>0$ and $s\in\mathbb{C}$ the map $x\mapsto x^s$ is continuous on $(0,\infty)$ and differentiable, with derivative $s x^{s-1}$, and $|x^s|=x^{\operatorname{Re}s}$.
1. $\sin z=(\exp(iz)-\exp(-iz))/(2i)$ and $\cos z=(\exp(iz)+\exp(-iz))/2$. For real $x$, $\sin'(x)=\cos x$, $\cos'(x)=-\sin x$, $\sin^2 x+\cos^2 x=1$, and the addition formulae hold. There is a least positive real number $\pi$ with $\sin\pi=0$. One has $\cos(\pi/2)=0$, $\sin(\pi/2)=1$, $\cos\pi=-1$, $\sin(x+2\pi)=\sin x$, $\cos(x+2\pi)=\cos x$, and $\sin x>0$ for $x\in(0,\pi)$. The restriction of $\sin$ to $[-\pi/2,\pi/2]$ is a bijection onto $[-1,1]$, and the derivative of its inverse is $1/\sqrt{1-u^2}$ on $(-1,1)$.
1. Let $f\colon[a,b]\to\mathbb{R}$ be continuous. The Riemann integral $\int_a^b f$ exists. The integral is linear and additive over adjacent intervals, it respects inequalities, and $\bigl|\int_a^b f\bigr|\leq\int_a^b|f|$. If $F$ is continuous on $[a,b]$, differentiable on $(a,b)$, and $F'=f$ is continuous, then $\int_a^b f=F(b)-F(a)$. If $u$ and $v$ are continuously differentiable, then $\int_a^b u'v=u(b)v(b)-u(a)v(a)-\int_a^b uv'$. If $\varphi\colon[c,d]\to\mathbb{R}$ is continuously differentiable and $f$ is continuous on the interval between $\varphi(c)$ and $\varphi(d)$, then $\int_{\varphi(c)}^{\varphi(d)}f=\int_c^d f(\varphi(t))\varphi'(t)\,dt$, where $\int_p^q=-\int_q^p$ if $q<p$. These four rules apply to a continuous complex-valued integrand by separating the real and imaginary parts.
1. Let $g\colon(0,\infty)\to\mathbb{C}$ be continuous. The improper integral $\int_0^{\infty}g$ is the limit of $\int_{\varepsilon}^{R}g$ as $\varepsilon\downarrow 0$ and $R\to\infty$, when the limit exists. If $|g(x)|\leq h(x)$ and the improper integral of the continuous function $h\geq 0$ exists, then $\int_0^{\infty}g$ converges absolutely. The same comparison applies to a continuous integrand on $(0,1)$. 
:::

:::{prf:proof}
(1) The terms satisfy $|z^{n+1}/(n+1)!|\leq |z|/(n+1)\,|z^n/n!|$, so from some index the ratio of successive absolute values is at most $1/2$, and the tail is smaller than a geometric series. The series therefore converges absolutely. Let $a_n=z^n/n!$ and $b_k=w^k/k!$, and let $p_N=\sum_{m=0}^{N}\sum_{j=0}^{m}a_j b_{m-j}$. The binomial theorem, proved by induction on the exponent, gives $\sum_{j=0}^{m}a_j b_{m-j}=(z+w)^m/m!$, so $p_N$ is the partial sum of order $N$ of the series for $\exp(z+w)$. For nonnegative terms $A_n$ and $B_k$, the rectangular sums $R_N=\bigl(\sum_{n\leq N}A_n\bigr)\bigl(\sum_{k\leq N}B_k\bigr)$ increase to the product of the two sums. For $N\geq 2M$ the diagonal sum $\sum_{n+k\leq N}A_n B_k$ contains every pair with $n\leq M$ and $k\leq M$, so the limit inferior of the diagonal sums is at least every $R_M$, hence at least the product; each diagonal sum is at most $R_N$, so the diagonal sums converge to the product. Applied to $|a_n|$ and $|b_k|$, this shows that $\sum_m\sum_{j=0}^{m}|a_j b_{m-j}|$ converges, with sum $\exp|z|\exp|w|$. The difference between $\bigl(\sum_{n\leq N}a_n\bigr)\bigl(\sum_{k\leq N}b_k\bigr)$ and $p_N$ is a sum of products $a_j b_k$ with $j\leq N$, $k\leq N$, and $j+k>N$. Its absolute value is at most the tail, past index $N$, of the convergent diagonal series of absolute values, so the difference tends to $0$. Therefore $p_N$ tends to $\exp z\exp w$, which is $\exp(z+w)$. In particular $\exp z\exp(-z)=\exp 0=1$, so $\exp z\neq 0$.

For real $h\neq 0$, $(\exp h-1-h)/h=\sum_{n\geq 2}h^{n-1}/n!$, so its absolute value is at most $|h|\exp|h|$. The same estimate for complex $w\neq 0$ gives $|(\exp w-1)/w-1|\leq|w|\exp|w|$, so $(\exp w-1)/w\to 1$ as $w\to 0$. For complex $c$ and real $t$,

$$
\frac{\exp(c(t+h))-\exp(ct)}{h}=\exp(ct)\cdot\frac{\exp(ch)-1}{h}\to c\exp(ct).
$$

In particular the derivative of $\exp$ on $\mathbb{R}$ is $\exp$. If $u$ and $v$ are differentiable, the product rule is the expansion of $(u(t+h)v(t+h)-u(t)v(t))/h$. If $\varphi$ is differentiable at $t$ and $F$ is differentiable at $\varphi(t)$, the chain rule holds. Differentiability gives $\varphi(t+h)-\varphi(t)=h\bigl(\varphi'(t)+\varepsilon_1(h)\bigr)$ with $\varepsilon_1(h)\to 0$ as $h\to 0$, and $F(\varphi(t)+k)-F(\varphi(t))=k\bigl(F'(\varphi(t))+\varepsilon_2(k)\bigr)$ with $\varepsilon_2(k)\to 0$ as $k\to 0$ and with $\varepsilon_2(0)=0$. The difference quotient of $F\circ\varphi$ is then $\bigl(\varphi'(t)+\varepsilon_1(h)\bigr)\bigl(F'(\varphi(t))+\varepsilon_2(k)\bigr)$. The increment $k$ tends to $0$ with $h$, because it is $h$ times a bounded quantity, so the quotient tends to $\varphi'(t)F'(\varphi(t))$. For real $x\geq 0$ every term of the series is nonnegative, so $\exp x\geq 1$. For $x<0$, $\exp x=1/\exp(-x)>0$. The series for a positive real number is larger than $1$ plus that number, and $\exp(-x)=1/\exp x$, so $\exp x\to\infty$ as $x\to\infty$ and $\exp x\to 0$ as $x\to-\infty$. If $x<y$, then $\exp y-\exp x=\exp x(\exp(y-x)-1)$ and $\exp(y-x)-1>0$, so $\exp$ is strictly increasing. A continuous strictly increasing function that tends to $0$ at $-\infty$ and to $\infty$ at $\infty$ is a bijection onto $(0,\infty)$: for $c>0$ the set $\{x:\exp x\leq c\}$ is nonempty and bounded above, and its least upper bound $y$ satisfies $\exp y=c$ by continuity.

The inverse $\ln$ is strictly increasing. It is continuous. Let $y=\ln x$ and let $\varepsilon>0$. Then $\exp(y-\varepsilon)<x<\exp(y+\varepsilon)$. If $|h|$ is small enough that $x+h$ lies between these two values, $|\ln(x+h)-y|<\varepsilon$. If $y=\ln x$ and $k=\ln(x+h)-\ln x$, then $h=\exp(y+k)-\exp y$ and

$$
\frac{\ln(x+h)-\ln x}{h}=\Bigl(\frac{\exp(y+k)-\exp y}{k}\Bigr)^{-1}\to\frac{1}{\exp y}=\frac{1}{x}.
$$

The identity $\ln(xy)=\ln x+\ln y$ is the inverse of $\exp(a+b)=\exp a\exp b$. For $x>0$, $x^s=\exp(s\ln x)$, so $|x^s|=\exp(\operatorname{Re}(s)\ln x)=x^{\operatorname{Re}s}$. The chain rule for this composition gives the derivative $x^s\cdot s/x=s x^{s-1}$: if $k=\ln(x+h)-\ln x$, the difference quotient of $\exp(s\ln x)$ is the difference quotient of $\exp$ at $s\ln x$, along the increment $sk$, multiplied by $s$ times the difference quotient of $\ln$.

(2) The formulae for the derivatives, the addition formulae, and $\sin^2+\cos^2=1$ follow from (1) and $\exp(i(x+y))=\exp(ix)\exp(iy)$, by separating real and imaginary parts. The series for the cosine gives

$$
\cos 2=1-2+\frac{2}{3}-\frac{4}{45}+r,\qquad |r|\leq\frac{2^{8}}{8!}\cdot\frac{1}{1-2/9}<0.01,
$$

because the remainder after the term of degree $6$ is smaller than a geometric series of ratio $2/9$. The partial sum is less than $-0.4$, so $\cos 2<0$. Let $T=\{x\in[0,2]:\cos x\leq 0\}$. This set contains $2$. The set of its lower bounds is nonempty and bounded above, so it has a least upper bound $c$, which is the greatest lower bound of $T$. The cosine equals $1$ at $0$ and is continuous, so $c>0$. If $\cos c<0$, continuity would give a point of $T$ strictly below $c$. If $\cos c>0$, then $c<2$, because $\cos 2<0$. Continuity gives a neighbourhood of $c$, taken inside $[0,2]$, on which the cosine is positive, so the greatest lower bound of $T$ is strictly greater than $c$. Thus $\cos c=0$. No point of $[0,c)$ lies in $T$, so the cosine is positive on $[0,c)$. Let $\pi/2$ be this least positive zero. If $x<y$ lie in $[0,\pi/2]$, the mean value theorem of (3) gives $\sin y-\sin x=\cos(\xi)(y-x)$ for some $\xi$ strictly between them, and $\cos\xi>0$, so $\sin$ is strictly increasing on $[0,\pi/2]$. In particular $\sin$ is nonnegative there, and $\sin(\pi/2)=\sqrt{1-\cos^2(\pi/2)}=1$. Define $\pi$ to be twice this zero. The addition formulae give $\sin\pi=0$, $\cos\pi=-1$, $\sin(x+\pi)=-\sin x$, and $\cos(x+\pi)=-\cos x$, and therefore $\sin(x+2\pi)=\sin x$ and $\cos(x+2\pi)=\cos x$. If $x$ lies in $(\pi/2,\pi)$, then $\pi-x$ lies in $(0,\pi/2)$ and $\sin(\pi-x)=\sin\pi\cos x-\cos\pi\sin x=\sin x$, so $\sin x>0$. Thus $\sin$ is positive on $(0,\pi)$. The formula for the cosine gives $\cos(-x)=\cos x$, so the cosine is positive on $(-\pi/2,\pi/2)$. The same mean value argument, at a point where the cosine is positive, shows that $\sin$ is strictly increasing on $[-\pi/2,\pi/2]$, and $\sin(-\pi/2)=-\sin(\pi/2)=-1$. For $\gamma\in[-1,1]$ the set $\{\theta\in[-\pi/2,\pi/2]:\sin\theta\leq\gamma\}$ is nonempty and bounded above, and its least upper bound $y$ satisfies $\sin y=\gamma$ by continuity. Thus $\sin$ is a bijection from $[-\pi/2,\pi/2]$ onto $[-1,1]$. The inverse is continuous at $1$ from the left: if $0<\varepsilon<\pi/2$, then $\sin(\pi/2-\varepsilon)<1$, and a value above that sine has inverse above $\pi/2-\varepsilon$. The derivative of the inverse is the reciprocal of $\cos(\arcsin u)=\sqrt{1-u^2}$.

(3) A bounded sequence has a convergent subsequence. Indeed, a closed bounded interval containing the sequence may be bisected repeatedly so that each chosen half contains infinitely many terms; the intersection of the nested intervals is a single point, by the least-upper-bound property, and a subsequence converges to it. If the sequence lies in a closed bounded interval, the nested intervals may be taken inside it, so the limit lies in that interval. A continuous real function on $[a,b]$ is bounded and attains its bounds. If it were not bounded above, there would be points $x_n$ in $[a,b]$ with $f(x_n)>n$. A subsequence would converge to a point of $[a,b]$, and continuity would force the image, which exceeds every integer, to converge to a real value. The same argument applied to $-f$ shows that $f$ is bounded below. The least upper bound $M$ of the values therefore exists. Choose points $y_n$ with $f(y_n)>M-1/n$, so $f(y_n)$ tends to $M$. A convergent subsequence has image tending to the value at its limit. The image still tends to $M$, so that value equals $M$. The greatest lower bound is attained by the same argument applied to $-f$. The same function is uniformly continuous. If it were not, there would exist $\varepsilon>0$ and points $x_n,y_n$ with $|x_n-y_n|<1/n$ and $|f(x_n)-f(y_n)|\geq\varepsilon$, and a convergent subsequence would contradict continuity.

For a partition $a=t_0<\cdots<t_n=b$ let $U$ and $L$ be the upper and lower sums formed with the supremum and the infimum of $f$ on each subinterval. Uniform continuity provides, for every $\varepsilon>0$, a mesh small enough that $U-L<\varepsilon(b-a)$. The upper and lower integrals therefore agree, and the common value is the Riemann integral. Linearity, monotonicity, the bound by $\int|f|$, and additivity over adjacent intervals follow from the corresponding facts for upper and lower sums. Suppose $F'=f$. If $G(a)=G(b)$ and $G$ is continuous on $[a,b]$ and differentiable on $(a,b)$, then $G'(c)=0$ for some $c\in(a,b)$. If $G$ is constant, the derivative is $0$ at every interior point. If $G$ takes a value greater than $G(a)$, the maximum on $[a,b]$ is greater than the common endpoint value and is attained at an interior point. At an interior maximum the difference quotients from the right are at most $0$ and those from the left are at least $0$, so the derivative is $0$. Otherwise $G$ takes a value smaller than $G(a)$, the minimum is attained at an interior point, the right-hand quotients are at least $0$ and the left-hand quotients are at most $0$, and the derivative is $0$. Apply this to $G(x)=F(x)-F(a)-s(x-a)$ with $s=(F(b)-F(a))/(b-a)$. On each subinterval, $F(t_i)-F(t_{i-1})=f(c_i)(t_i-t_{i-1})$, so $F(b)-F(a)$ lies between the lower and upper sums and equals the integral. Integration by parts is the fundamental theorem applied to $uv$. For the substitution, the chain rule of (1) gives $(F\circ\varphi)'=(f\circ\varphi)\varphi'$, so the fundamental theorem gives the oriented identity. If the integrand is complex-valued and continuous, its real and imaginary parts fall under the real case, and the integral, the fundamental theorem, integration by parts, and substitution are obtained by adding the two parts. The product rule for a complex-valued function of a real variable is the same separation.

(4) A sequence of real numbers is a Cauchy sequence when, for every $\varepsilon>0$, all but finitely many of its terms lie within $\varepsilon$ of one another. Such a sequence is bounded, so the bisection argument of (3) supplies a convergent subsequence. The whole sequence then converges: once the terms are within $\varepsilon$ of one another and one of them is within $\varepsilon$ of the subsequence's limit, every later term is within $2\varepsilon$ of that limit. A sequence in $\mathbb{C}$ is a Cauchy sequence when its real and imaginary parts are, and it converges when both parts do. If $h\geq 0$ is continuous and $\int_1^{\infty}h$ is finite in the sense that $\int_1^R h$ is bounded as $R\to\infty$, the values increase with $R$ and the limit exists; the same holds as the lower endpoint tends to $0$. If $|g|\leq h$ and the improper integral of $h$ exists, then for $0<\varepsilon<\varepsilon'<R<R'$ one has $\bigl|\int_{\varepsilon}^{\varepsilon'}g\bigr|\leq\int_{\varepsilon}^{\varepsilon'}h$ and $\bigl|\int_R^{R'}g\bigr|\leq\int_R^{R'}h$, so the Cauchy criterion in $\mathbb{C}$ gives the improper integral of $g$. The argument on $(0,1)$ is the same.
:::

:::{prf:proposition} Convergence of Euler's integral
:label: prop-gamma-integral-converges

Let $s\in\mathbb{C}$ satisfy $\operatorname{Re}s>0$. The improper Riemann integral $\int_0^{\infty}e^{-x}x^{s-1}\,dx$, of the continuous function $x\mapsto e^{-x}x^{s-1}$ on $(0,\infty)$, converges absolutely. If $s$ is real and positive, the integrand is positive and the integral is a positive real number. 
:::

:::{prf:proof}
Let $\sigma=\operatorname{Re}s>0$. For $x>0$, $|e^{-x}x^{s-1}|=e^{-x}x^{\sigma-1}$. On $(0,1]$ one has $e^{-x}\leq 1$, and $\int_{\varepsilon}^{1}x^{\sigma-1}\,dx=(1-\varepsilon^{\sigma})/\sigma$ by Lemma {prf:ref}`lem-exponential-logarithm`(1) and (3). The integrals remain bounded as $\varepsilon\downarrow 0$, so $\int_0^{1}x^{\sigma-1}\,dx$ converges, and the comparison of Lemma {prf:ref}`lem-exponential-logarithm`(4) gives the absolute convergence of the original integrand on $(0,1]$.

On $[1,\infty)$, the inequality $e^{x/2}\geq (x/2)^N/N!$ for an integer $N>\sigma$ gives $e^{-x/2}x^{\sigma}\leq N!\,2^N x^{\sigma-N}\to 0$. Thus $x^{\sigma-1}e^{-x/2}$ is bounded on $[1,\infty)$, say by $M$, and $e^{-x}x^{\sigma-1}\leq M e^{-x/2}$. The antiderivative of $e^{-x/2}$ is $-2e^{-x/2}$, so $\int_1^{\infty}e^{-x/2}\,dx$ converges. Absolute convergence on $[1,\infty)$ follows, and the two pieces give the improper integral on $(0,\infty)$.

If $s>0$ is real, the integrand is continuous and positive on $(0,\infty)$. Its integral over $[1,2]$ is at least $e^{-2}>0$, so the improper integral is positive.
:::

:::{prf:definition} Euler's integral for the gamma function
:label: def-gamma-integral

Let $s\in\mathbb{C}$ satisfy $s\neq -n$ for every $n\in\mathbb{N}$. Let $m$ be the least integer $m\geq 0$ such that $\operatorname{Re}s+m>0$, and write $P_m(s)=s(s+1)\cdots(s+m-1)$ for $m\geq 1$, with $P_0(s)=1$. The *gamma function* at $s$ is

$$
\Gamma(s)=\frac{1}{P_m(s)}\int_0^{\infty}e^{-x}x^{s+m-1}\,dx,
$$

where the integral is the improper Riemann integral of Proposition {prf:ref}`prop-gamma-integral-converges`, of $x\mapsto e^{-x}x^{s+m-1}$ on $(0,\infty)$. The denominator is not zero: $s+j=0$ for some integer $j$ with $0\leq j<m$ would mean that $s$ is a non-positive integer. For real $s>0$ one has $m=0$, and $\Gamma(s)$ is the real integral $\int_0^{\infty}e^{-x}x^{s-1}\,dx$. 
:::

:::{prf:theorem} Functional equation of the gamma function
:label: thm-gamma-functional-equation

If $s\in\mathbb{C}$ is not a non-positive integer, then $\Gamma(s+1)=s\Gamma(s)$. In particular $\Gamma(1)=1$. If $s$ is real and not a non-positive integer, then $\Gamma(s)$ is real, and if $s>0$ then $\Gamma(s)>0$. 
:::

:::{prf:proof}
First let $\operatorname{Re}s>0$, and write $I(b)=\int_0^{\infty}e^{-x}x^{b-1}\,dx$ for $\operatorname{Re}b>0$. For $0<\varepsilon<X$, Lemma {prf:ref}`lem-exponential-logarithm`(1) and (3) give

$$
\frac{d}{dx}\bigl(e^{-x}x^{s}\bigr)=-e^{-x}x^{s}+s e^{-x}x^{s-1}.
$$

Integrating from $\varepsilon$ to $X$ and rearranging,

$$
\int_{\varepsilon}^{X}e^{-x}x^{s}\,dx=s\int_{\varepsilon}^{X}e^{-x}x^{s-1}\,dx-e^{-X}X^{s}+e^{-\varepsilon}\varepsilon^{s}.
$$

As $\varepsilon\downarrow 0$, $|\varepsilon^{s}|=\varepsilon^{\operatorname{Re}s}\to 0$. As $X\to\infty$, $e^{-X}X^{\operatorname{Re}s}\to 0$, by the bound used in Proposition {prf:ref}`prop-gamma-integral-converges`. Therefore $I(s+1)=s I(s)$. Here $m=0$ in Definition {prf:ref}`def-gamma-integral`, so $\Gamma(s+1)=s\Gamma(s)$. Taking $s$ with real part $1$ is unnecessary for the value at $1$: $I(1)=\int_0^{\infty}e^{-x}\,dx=1$, because the antiderivative of $e^{-x}$ is $-e^{-x}$.

Now let $s$ be any non-pole, and let $m\geq 1$ be the integer of Definition {prf:ref}`def-gamma-integral`. Then $\operatorname{Re}(s+m)>0$ and $\operatorname{Re}(s+m-1)\leq 0$, so the corresponding integer for $s+1$ is $m-1$. Hence

$$
\Gamma(s)=\frac{I(s+m)}{P_m(s)},\qquad \Gamma(s+1)=\frac{I(s+m)}{P_{m-1}(s+1)}.
$$

The product $P_m(s)=s\,P_{m-1}(s+1)$, so $\Gamma(s+1)=s\Gamma(s)$.

If $s>0$, then $\Gamma(s)=I(s)>0$ by Proposition {prf:ref}`prop-gamma-integral-converges`. If $s$ is real and not a non-positive integer, the integer $m$ and the value $I(s+m)$ are real, and so is the denominator, hence $\Gamma(s)$ is real.
:::

:::{prf:proposition} Values at the non-negative integers
:label: prop-gamma-factorial

For every integer $n\geq 0$, $\Gamma(n+1)=n!$. 
:::

:::{prf:proof}
The case $n=0$ is $\Gamma(1)=1$. If $\Gamma(n+1)=n!$, Theorem {prf:ref}`thm-gamma-functional-equation` at the positive integer $n+1$ gives $\Gamma(n+2)=(n+1)\Gamma(n+1)=(n+1)!$.
:::

:::{prf:theorem} Poles of the gamma function
:label: thm-gamma-poles

For every integer $n\geq 0$,

$$
\lim_{s\to -n}(s+n)\Gamma(s)=\frac{(-1)^n}{n!},
$$

where $s$ tends to $-n$ through complex values that are not non-positive integers. In particular $|\Gamma(s)|\to\infty$ as $s\to -n$, so $\Gamma$ admits no continuous extension to $-n$. 
:::

:::{prf:proof}
Let $s$ be close to $-n$ and not a non-positive integer. Applying Theorem {prf:ref}`thm-gamma-functional-equation` repeatedly gives

$$
\Gamma(s+n+1)=(s+n)(s+n-1)\cdots s\,\Gamma(s),
$$

because none of $s,s+1,\dots,s+n$ is a non-positive integer when $s$ is sufficiently close to $-n$ but is not itself one. Thus

$$
(s+n)\Gamma(s)=\frac{\Gamma(s+n+1)}{s(s+1)\cdots(s+n-1)},
$$

with the denominator equal to $1$ when $n=0$. As $s\to -n$, one has $s+n+1\to 1$. The integral formula is continuous at $1$. Indeed, if $\operatorname{Re}s\geq 1/2$ and $s\to 1$, then for every $\varepsilon\in(0,1)$

$$
\bigl|\Gamma(s)-\Gamma(1)\bigr|\leq\int_0^{\varepsilon}\bigl(x^{\operatorname{Re}s-1}+1\bigr)\,dx+\int_{\varepsilon}^{A}\bigl|x^{s-1}-1\bigr|\,dx+\int_A^{\infty}e^{-x}\bigl(x^{\operatorname{Re}s-1}+1\bigr)\,dx.
$$

The first integral is at most $2\varepsilon^{1/2}+\varepsilon$. The third is small for large $A$, uniformly for $\operatorname{Re}s\in[1/2,3/2]$: on $[1,\infty)$ one has $x^{\operatorname{Re}s-1}\leq x^{1/2}$, so the integrand is at most $e^{-x}(x^{1/2}+1)$. On $[\varepsilon,A]$ the powers $x^{s-1}=\exp((s-1)\ln x)$ tend to $1$ uniformly. Thus $\Gamma(s)\to\Gamma(1)$. The denominator $s(s+1)\cdots(s+n-1)$ tends to $(-n)(-n+1)\cdots(-1)=(-1)^n n!$ when $n\geq 1$, and it is absent when $n=0$. The claimed limit follows, and $|\Gamma(s)|$ is unbounded near $-n$.
:::

:::{prf:theorem} Euler's limit formula
:label: thm-gamma-limit

Let $s\in\mathbb{C}$ be not a non-positive integer. Then

$$
\Gamma(s)=\lim_{n\to\infty}\frac{n^{s}\,n!}{s(s+1)\cdots(s+n)},
$$

where $n$ runs through the positive integers, $n^{s}=\exp(s\ln n)$, and $n!$ is the factorial of Proposition {prf:ref}`prop-gamma-factorial`. 
:::

:::{prf:proof}
Write $a_n(s)=n^{s}n!/\prod_{j=0}^{n}(s+j)$ for integers $n\geq 1$. The denominator is not zero.

Let $\operatorname{Re}s>0$. For $n\geq 1$ the substitution $x=nu$ of Lemma {prf:ref}`lem-exponential-logarithm`(3) gives

$$
\int_0^{n}(1-x/n)^n x^{s-1}\,dx=n^{s}\int_0^{1}u^{s-1}(1-u)^n\,du.
$$

The integral $J_n(s)=\int_0^{1}u^{s-1}(1-u)^n\,du$ converges for the same reason as the integral near $0$ in Proposition {prf:ref}`prop-gamma-integral-converges`, since $(1-u)^n$ is bounded. For $n=0$, $J_0(s)=\int_0^{1}u^{s-1}\,du=1/s$. For $n\geq 1$ and $0<\varepsilon<1/2$, the derivative of $u^{s}(1-u)^n$ is $s u^{s-1}(1-u)^n-n u^{s}(1-u)^{n-1}$. Its integral from $\varepsilon$ to $1-\varepsilon$ equals the difference of the boundary values, which tends to $0$ as $\varepsilon\downarrow 0$: the boundary value at $1-\varepsilon$ is $(1-\varepsilon)^{s}\varepsilon^{n}$, and $\varepsilon^{n}\to 0$, while the boundary value at $\varepsilon$ is $\varepsilon^{s}(1-\varepsilon)^{n}$, and $\varepsilon^{\operatorname{Re}s}\to 0$ because $\operatorname{Re}s>0$. Both improper integrals converge, so $s J_n(s)=n J_{n-1}(s+1)$. By induction $J_n(s)=n!/\prod_{j=0}^{n}(s+j)$, and

$$
a_n(s)=\int_0^{n}(1-x/n)^n x^{s-1}\,dx.
$$

For $0\leq y<1$, the derivative of $-\ln(1-y)-y$ is $y/(1-y)\geq 0$. The fundamental theorem gives $\ln(1-y)\leq -y$. Hence, for $0\leq x\leq n$, $0\leq(1-x/n)^n\leq e^{-x}$.

Let $\sigma=\operatorname{Re}s$ and fix $A>0$. For $n>2A$ and $0\leq x\leq A$, set $y=x/n\leq 1/2$. The derivative of $-\ln(1-y)-y$ is $y/(1-y)$, so the fundamental theorem gives $-\ln(1-y)-y=\int_0^{y}t/(1-t)\,dt$. For $0\leq t\leq y$ one has $1/(1-t)\leq 1/(1-y)$, hence $t/(1-t)\leq t/(1-y)$. Integrating yields $0\leq -\ln(1-y)-y\leq y^{2}/(2(1-y))$. Multiplying by $n$ gives

$$
\bigl|n\ln(1-x/n)+x\bigr|=n\bigl(-\ln(1-y)-y\bigr)\leq\frac{x^{2}}{n}\cdot\frac{1}{2(1-x/n)}.
$$

Thus $(1-x/n)^n=e^{-x}e^{\delta_n(x)}$ with $|\delta_n(x)|\leq A^{2}/n$, because $y\leq 1/2$ forces $2(1-y)\geq 1$ and therefore $x^{2}/(n\cdot 2(1-x/n))\leq x^{2}/n\leq A^{2}/n$. For $n$ large enough that $A^{2}/n\leq 1$, one has $|e^{\delta}-1|\leq e|\delta|$, because $e^{\delta}-1=\delta\int_0^{1}e^{t\delta}\,dt$ and $|e^{t\delta}|\leq e$. Hence

$$
\int_0^{A}\bigl|(1-x/n)^n-e^{-x}\bigr|\,x^{\sigma-1}\,dx\leq\frac{e A^{2}}{n}\int_0^{A}x^{\sigma-1}\,dx,
$$

which tends to $0$. The tails satisfy

$$
\Bigl|\int_A^{n}(1-x/n)^n x^{s-1}\,dx\Bigr|\leq\int_A^{\infty}e^{-x}x^{\sigma-1}\,dx,
$$

and the same bound holds for the tail of Euler's integral. Proposition {prf:ref}`prop-gamma-integral-converges` makes that tail arbitrarily small, independently of $n$. Therefore $a_n(s)\to\Gamma(s)$ whenever $\operatorname{Re}s>0$.

For a general non-pole $s$, let $m$ be the integer of Definition {prf:ref}`def-gamma-integral`, so $\operatorname{Re}(s+m)>0$ and $\Gamma(s)=\Gamma(s+m)/P_m(s)$. For $n\geq 1$,

$$
a_n(s+1)=\frac{n\cdot s}{s+n+1}\,a_n(s),
$$

because $\prod_{j=0}^{n}(s+1+j)=\prod_{j=0}^{n}(s+j)\cdot(s+n+1)/s$. Thus $a_n(s)=a_n(s+1)\cdot(n+s+1)/(ns)$. Repeating this $m$ times expresses $a_n(s)$ as $a_n(s+m)$ multiplied by a rational function of $n$ which tends to $1/P_m(s)$. Since $a_n(s+m)\to\Gamma(s+m)$, one obtains $a_n(s)\to\Gamma(s)$.
:::

:::{prf:theorem} Euler's reflection formula
:label: thm-gamma-reflection

If $z\in\mathbb{C}$ is not an integer, then $\Gamma(z)\Gamma(1-z)=\pi/\sin(\pi z)$. 
:::

:::{prf:proof}
For $z\in\mathbb{C}$ and $n\geq 0$ define $C_n(z)=\int_0^{\pi/2}\cos(2zx)\cos^{n}x\,dx$, a proper Riemann integral of a continuous function. The real and imaginary parts are integrated separately. Write $I_n=C_n(0)=\int_0^{\pi/2}\cos^{n}x\,dx$. In particular $I_0=\pi/2$. For $z\neq 0$, the antiderivative of $\cos(2zx)$ is $\sin(2zx)/(2z)$, so $C_0(z)=\sin(\pi z)/(2z)$.

Let $n\geq 2$ and $z\neq 0$. Integration by parts with $u=\sin(2zx)/(2z)$ and $v=\cos^{n}x$, whose boundary terms vanish, gives

$$
C_n(z)=\frac{n}{2z}\int_0^{\pi/2}\sin(2zx)\sin x\cos^{n-1}x\,dx.
$$

A second integration by parts, with the antiderivative $-\cos(2zx)/(2z)$ of $\sin(2zx)$, has vanishing boundary terms because $n\geq 2$. The derivative of $\sin x\cos^{n-1}x$ is $n\cos^{n}x-(n-1)\cos^{n-2}x$, by the product rule and $\sin^{2}x=1-\cos^{2}x$. Therefore

$$
\int_0^{\pi/2}\sin(2zx)\sin x\cos^{n-1}x\,dx=\frac{n}{2z}C_n(z)-\frac{n-1}{2z}C_{n-2}(z).
$$

Combining the two identities and clearing the nonzero factor $4z^{2}$ yields

$$
\Bigl(1-\frac{4z^{2}}{n^{2}}\Bigr)C_n(z)=\frac{n-1}{n}C_{n-2}(z).
$$

For $m\geq 0$ the case $n=2m+2$ reads

$$
\Bigl(1-\frac{z^{2}}{(m+1)^{2}}\Bigr)C_{2m+2}(z)=\frac{2m+1}{2m+2}C_{2m}(z).
$$

Chaining these equalities from $m=0$ to $m=n-1$ gives, without any division,

$$
C_0(z)\prod_{m=0}^{n-1}\frac{2m+1}{2m+2}=C_{2n}(z)\prod_{k=1}^{n}\Bigl(1-\frac{z^{2}}{k^{2}}\Bigr).
$$

The same relation at $z=0$ is $I_{2n}=I_0\prod_{m=0}^{n-1}(2m+1)/(2m+2)$. Substituting $C_0(z)=\sin(\pi z)/(2z)$ and $I_0=\pi/2$ produces, for every $z\neq 0$ and every integer $n\geq 1$,

$$
\sin(\pi z)=\pi z\Biggl(\prod_{k=1}^{n}\Bigl(1-\frac{z^{2}}{k^{2}}\Bigr)\Biggr)\frac{C_{2n}(z)}{I_{2n}}.
$$

The weights $\cos^{2n}x$ concentrate at $0$. Let $f(x)=\cos(2zx)$, which is continuous on $[0,\pi/2]$, and let $f(0)=1$. For $\delta\in(0,\pi/2)$,

$$
\Biggl|\frac{C_{2n}(z)}{I_{2n}}-1\Biggr|\leq\sup_{0\leq x\leq\delta}|f(x)-1|+2\sup|f|\cdot\frac{\int_{\delta}^{\pi/2}\cos^{2n}x\,dx}{I_{2n}}.
$$

On $[\delta,\pi/2]$ one has $0\leq\cos x\leq\cos\delta<1$, so the numerator is at most $(\pi/2)(\cos\delta)^{2n}$. On $[0,\delta/2]$ one has $\cos x\geq\cos(\delta/2)$, so $I_{2n}\geq(\delta/2)\cos^{2n}(\delta/2)$. The ratio of the two tends to $0$ because $\cos\delta<\cos(\delta/2)$. The supremum of $|f-1|$ on $[0,\delta]$ is arbitrarily small with $\delta$, by uniform continuity. Thus $C_{2n}(z)/I_{2n}\to 1$.

If $z$ is not an integer, $\sin(\pi z)\neq 0$. The partial product identity and the limit just proved give

$$
\lim_{n\to\infty}\frac{1}{z\prod_{k=1}^{n}(1-z^{2}/k^{2})}=\frac{\pi}{\sin(\pi z)}.
$$

For the gamma quotient, the finite identity

$$
a_n(z)a_n(1-z)=\frac{n}{n+1-z}\cdot\frac{1}{z\prod_{k=1}^{n}(1-z^{2}/k^{2})}
$$

holds for $n\geq 1$: the numerator $n^{z}n^{1-z}(n!)^{2}$ equals $n(n!)^{2}$, and

$$
\prod_{j=0}^{n}(z+j)\prod_{j=0}^{n}(1-z+j)=z(n+1-z)(n!)^{2}\prod_{k=1}^{n}\Bigl(1-\frac{z^{2}}{k^{2}}\Bigr).
$$

As $n\to\infty$, one has $n/(n+1-z)\to 1$. Theorem {prf:ref}`thm-gamma-limit` applies to both $z$ and $1-z$, because neither is a non-positive integer when $z$ is not an integer. The product of the two limits is $\Gamma(z)\Gamma(1-z)$, and it equals $\pi/\sin(\pi z)$.
:::

:::{prf:theorem} Bohr–Mollerup theorem
:label: thm-bohr-mollerup

The function $\ln\Gamma$ is convex on $(0,\infty)$: for all $x,y>0$ and all $t\in[0,1]$,

$$
\ln\Gamma\bigl(tx+(1-t)y\bigr)\leq t\ln\Gamma(x)+(1-t)\ln\Gamma(y).
$$

Let $f\colon(0,\infty)\to\mathbb{R}$ satisfy $f(x)>0$, $f(1)=1$, and $f(x+1)=xf(x)$ for every $x>0$, and suppose that $\ln f$ is convex on $(0,\infty)$. Then $f(x)=\Gamma(x)$ for every $x>0$. 
:::

:::{prf:proof}
Let $a,b>0$ with $a+b=1$, and let $s,t>0$. The cases in which the convex-combination parameter is $0$ or $1$ are equalities, so it is enough to treat $a,b\in(0,1)$. Set $p=1/a$ and $q=1/b$, so $1/p+1/q=1$ and $(q-1)p=q$. For $X,Y\geq 0$ the function $h(X)=X^{p}/p+Y^{q}/q-XY$ has derivative $X^{p-1}-Y$ and second derivative positive for $X>0$. Its minimum on $[0,\infty)$ is $0$, attained at $X=Y^{q-1}$, where the value is $Y^{q}(1/p+1/q-1)=0$. Thus $XY\leq X^{p}/p+Y^{q}/q$.

On an interval $[\varepsilon,R]\subset(0,\infty)$ let $F(x)=e^{-ax}x^{a(s-1)}$ and $G(x)=e^{-bx}x^{b(t-1)}$, and write $A=\bigl(\int_{\varepsilon}^{R}F^{p}\bigr)^{1/p}$ and $B=\bigl(\int_{\varepsilon}^{R}G^{q}\bigr)^{1/q}$ when the integrals are positive. Young's inequality at $F(x)/A$ and $G(x)/B$ integrates to $\int_{\varepsilon}^{R}FG\leq AB$. The same bound holds if $A=0$ or $B=0$, because then $F$ or $G$ vanishes identically. Now $F^{p}(x)=e^{-x}x^{s-1}$ and $G^{q}(x)=e^{-x}x^{t-1}$, while $FG(x)=e^{-x}x^{as+bt-1}$. Letting $\varepsilon\downarrow 0$ and $R\to\infty$ and using Proposition {prf:ref}`prop-gamma-integral-converges` gives

$$
\Gamma(as+bt)\leq\Gamma(s)^{a}\Gamma(t)^{b}.
$$

Since $\Gamma$ is positive on $(0,\infty)$ by Theorem {prf:ref}`thm-gamma-functional-equation`, the logarithm is convex.

Let $f$ be as in the second statement, and write $g=\ln f$. Then $g(x+1)=g(x)+\ln x$ and $g(1)=0$. For every integer $n\geq 1$, $g(n)=\ln((n-1)!)$: this holds for $n=1$, and $g(n+1)=g(n)+\ln n$ advances the factorial. Convexity implies that slopes increase. If $u<v<w$ lie in $(0,\infty)$, the point $v$ is the convex combination $(w-v)/(w-u)\cdot u+(v-u)/(w-u)\cdot w$, and the inequality for $g$ rearranges to

$$
\frac{g(v)-g(u)}{v-u}\leq\frac{g(w)-g(v)}{w-v}.
$$

For $0<x\leq 1$ and an integer $n\geq 2$, the points $n<n+x\leq n+1$ give $(g(n+x)-g(n))/x\leq\ln n$, so $g(n+x)\leq g(n)+x\ln n$. The functional equation expands $g(n+x)=g(x)+\sum_{k=0}^{n-1}\ln(x+k)$. Therefore

$$
g(x)\leq\ln((n-1)!)+x\ln n-\sum_{k=0}^{n-1}\ln(x+k).
$$

The logarithm of the quotient in Theorem {prf:ref}`thm-gamma-limit` is

$$
\lambda_n(x)=x\ln n+\ln(n!)-\sum_{m=0}^{n}\ln(x+m).
$$

The right-hand side above equals $\lambda_n(x)+\ln(1+x/n)$. The points $n-1<n<n+x$ give the matching lower bound $g(x)\geq\lambda_{n-1}(x)$. Thus

$$
\lambda_{n-1}(x)\leq g(x)\leq\lambda_n(x)+\ln\bigl(1+x/n\bigr).
$$

Theorem {prf:ref}`thm-gamma-limit` and the continuity of $\ln$ give $\lambda_n(x)\to\ln\Gamma(x)$. The inequality forces $g(x)=\ln\Gamma(x)$, so $f(x)=\Gamma(x)$ for $0<x\leq 1$.

If $x>1$, write $x=n+y$ with an integer $n\geq 1$ and $y\in(0,1]$. The functional equation gives $f(x)=f(y)\,y(y+1)\cdots(y+n-1)$ when $y<1$, and $f(n)=(n-1)!$ when $y=0$. Theorem {prf:ref}`thm-gamma-functional-equation` gives the same formulae for $\Gamma$. Since $f(y)=\Gamma(y)$, one has $f(x)=\Gamma(x)$.
:::

:::{prf:theorem} Legendre duplication formula
:label: thm-legendre-duplication

For every real number $s>0$,

$$
\Gamma(s)\Gamma\bigl(s+\tfrac12\bigr)=2^{1-2s}\sqrt{\pi}\,\Gamma(2s).
$$
 
:::

:::{prf:proof}
The substitution $x=u^{2}$ in Definition {prf:ref}`def-gamma-integral` gives

$$
\Gamma\bigl(\tfrac12\bigr)=\int_0^{\infty}e^{-x}x^{-1/2}\,dx=2\int_0^{\infty}e^{-u^{2}}\,du.
$$

Write $S(R)=\int_{-R}^{R}e^{-t^{2}}\,dt$ and let $h(R)$ be the integral of $e^{-(x^{2}+y^{2})}$ over the disc $x^{2}+y^{2}\leq R^{2}$, expressed as the iterated integral

$$
h(R)=\int_{-R}^{R}e^{-x^{2}}\Biggl(\int_{-\sqrt{R^{2}-x^{2}}}^{\sqrt{R^{2}-x^{2}}}e^{-y^{2}}\,dy\Biggr)dx.
$$

The integrand is positive. For $|x|\leq R$ one has $\sqrt{R^{2}-x^{2}}\leq R$, so $h(R)\leq S(R)^{2}$. For $|x|\leq R$ and $|y|\leq R$ one has $x^{2}+y^{2}\leq 2R^{2}$, and $\sqrt{2R^{2}-x^{2}}\geq R$, so $S(R)^{2}\leq h(R\sqrt{2})$.

The right-hand derivative of $h$ is $h'_+(R)=2\pi R e^{-R^{2}}$ for every $R>0$. To see this, set $\rho(x,R)=\sqrt{R^{2}-x^{2}}$ and $F(x,R)=e^{-x^{2}}\int_{-\rho}^{\rho}e^{-y^{2}}\,dy$ for $|x|<R$, and $F(\pm R,R)=0$. For $0<k<R/2$ the difference $h(R+k)-h(R)$ splits into the integral over $|x|\leq R$ of $F(x,R+k)-F(x,R)$ and the integral over the two side intervals $R<|x|\leq R+k$. On those side intervals, $\rho(x,R+k)\leq\sqrt{2Rk+k^{2}}$, so each value of $F$ is at most $2\sqrt{2Rk+k^{2}}$ and the side contribution, divided by $k$, is at most $4\sqrt{k(2R+k)}$, which tends to $0$ as $k\downarrow 0$. For $|x|<R$ the mean value theorem, applied to the upper limit and to $\rho$ as a function of the radius, gives

$$
\frac{F(x,R+k)-F(x,R)}{k}=e^{-x^{2}}e^{-\eta^{2}}\cdot\frac{2\xi}{\rho(x,\xi)}
$$

for an intermediate radius $\xi$ between $R$ and $R+k$ and an intermediate ordinate $\eta$ between $\rho(x,R)$ and $\rho(x,R+k)$. As $k\downarrow 0$ this tends to $e^{-R^{2}}\cdot 2R/\rho(x,R)$. Since $\xi>R$, one has $\rho(x,\xi)\geq\sqrt{R^{2}-x^{2}}$. Fix $\delta\in(0,R)$. On $|x|\leq R-\delta$ one has $\rho(x,R)\geq\sqrt{2R\delta-\delta^{2}}>0$, and the convergence is uniform, because the intermediate radius and ordinate stay in a region where the expressions are continuous and the denominator is bounded away from $0$. On $R-\delta\leq|x|\leq R$, and for $0<k<R/2$, the absolute value of the difference quotient is at most $2(R+k)(R^{2}-x^{2})^{-1/2}$. Its integral over the two end intervals is at most a constant multiple, depending only on $R$, of $\int_0^{\delta}t^{-1/2}\,dt=2\delta^{1/2}$, and the integral of the pointwise limit over those end intervals admits the same bound. The difference quotient of the integral over $|x|\leq R$ therefore differs from $\int_{-R}^{R}e^{-R^{2}}\,2R/\rho(x,R)\,dx$ by a quantity whose limit superior as $k\downarrow 0$ is at most a constant multiple of $\delta^{1/2}$. Letting $\delta\downarrow 0$ shows

$$
h'_+(R)=e^{-R^{2}}2R\int_{-R}^{R}\frac{dx}{\sqrt{R^{2}-x^{2}}}.
$$

For $|x|<R$ the derivative of $\arcsin(x/R)$ is $(R^{2}-x^{2})^{-1/2}$, by {prf:ref}`lem-exponential-logarithm`(2). Fix $0<\delta<R$. On $[-R+\delta,R-\delta]$ the integrand is continuous, so the fundamental theorem of (3) gives $\int_{-R+\delta}^{R-\delta}(R^{2}-x^{2})^{-1/2}\,dx=\arcsin(1-\delta/R)-\arcsin(-1+\delta/R)=2\arcsin(1-\delta/R)$. As $\delta\downarrow 0$ this tends to $\pi$, by the continuity of the inverse at $1$ from the left. The integral over $[-R,R]$ is this limit, hence equals $\pi$. Thus $h'_+(R)=2\pi R e^{-R^{2}}$. Also $h(R)\leq S(R)^{2}\leq 4R^{2}$, so $h(R)/R\to 0$ as $R\downarrow 0$. Defining $h(0)=0$ gives $h'_+(0)=0$.

Let $G(R)=\int_0^{R}2\pi r e^{-r^{2}}\,dr$. The integrand is continuous, so the fundamental theorem of (3), applied to an antiderivative, or directly the estimate of a difference quotient by the oscillation of the integrand, gives $G'(R)=2\pi R e^{-R^{2}}$ for $R>0$ and $G'_+(0)=0$. The substitution $v=r^{2}$ gives $G(R)=\pi\bigl(1-e^{-R^{2}}\bigr)$. This formula shows that $G$ is continuous. The function $h$ is continuous on $[0,\infty)$. Indeed $h(0)=0$ and $h(R)\leq 4R^{2}$, so $h(R)\to 0$ as $R\downarrow 0$. For $R>0$ and a real increment $k$ with $|k|<R/2$, the difference $h(R+k)-h(R)$ splits into two side intervals, of total length $2|k|$, and a middle integral over $|x|\leq\min(R,R+k)$. On a side interval the inner radius is at most $\sqrt{|k|(2R+|k|)}$, so the inner integral is at most twice that quantity and the side contribution is at most $4|k|\sqrt{|k|(2R+|k|)}$. On the middle, the squared inner radii differ by $|2Rk+k^{2}|=|k|\,|2R+k|\leq|k|(2R+|k|)$. If $\alpha\geq\beta\geq 0$, then $(\sqrt{\alpha}-\sqrt{\beta})^{2}=\alpha+\beta-2\sqrt{\alpha\beta}\leq\alpha-\beta$, because $\sqrt{\alpha\beta}\geq\beta$, so the inner radii differ by at most $\sqrt{|k|(2R+|k|)}$. The integrand $e^{-y^{2}}$ is at most $1$, so the inner integrals differ by at most twice that square root. Integrating over an interval of length at most $2R$ bounds the middle contribution by $4R\sqrt{|k|(2R+|k|)}$. Both contributions tend to $0$ with $k$, so $h$ is continuous at $R$. Thus $h-G$ is continuous on $[0,\infty)$. The derivatives already computed agree, so $h-G$ has right-hand derivative $0$ at every point. It is constant. Indeed, fix $\varepsilon>0$ and let $E$ be the set of $R\geq 0$ such that $|h(t)-G(t)|\leq\varepsilon t$ for every $t\in[0,R]$. Continuity of $h-G$ makes $E$ closed, and $E$ contains $0$. Let $c=\sup E$, allowing the value $\infty$. If $c$ were finite, then $c\in E$, and the right-hand derivative $0$ at $c$ would give $\delta>0$ such that $|(h-G)(c+k)-(h-G)(c)|\leq\varepsilon k$ for every $k\in(0,\delta)$. Every point $t=c+k$ with $k\in(0,\delta)$ would then satisfy $|h(t)-G(t)|\leq\varepsilon t$, as would every point of $[0,c]$, so every such $c+k$ would lie in $E$. This contradicts the choice of $c$. Thus $E=[0,\infty)$. Since $\varepsilon$ is arbitrary, $h=G$. Therefore

$$
h(R)=\pi\bigl(1-e^{-R^{2}}\bigr).
$$

The comparison of $h(R)$, $S(R)^{2}$, and $h(R\sqrt{2})$ forces $S(R)^{2}\to\pi$. Therefore $\int_{-\infty}^{\infty}e^{-t^{2}}\,dt=\sqrt{\pi}$ and $\Gamma(1/2)=\sqrt{\pi}$.

For $s>0$ define $\varphi(s)=2^{s-1}\Gamma(s/2)\Gamma(s/2+1/2)/\sqrt{\pi}$. The value $\varphi(1)=\Gamma(1/2)/\sqrt{\pi}=1$. For $s>0$ the identity $\Gamma(s/2+1)=(s/2)\Gamma(s/2)$ of Theorem {prf:ref}`thm-gamma-functional-equation` gives $\varphi(s+1)=s\varphi(s)$, and $\varphi(s)>0$. Theorem {prf:ref}`thm-bohr-mollerup` provides the convexity of $\ln\Gamma$ on $(0,\infty)$. The maps $s\mapsto s/2$ and $s\mapsto s/2+1/2$ send $(0,\infty)$ into $(0,\infty)$ and preserve convex combinations up to the positive factor $1/2$, so $\ln\Gamma(s/2)$ and $\ln\Gamma(s/2+1/2)$ are convex functions of $s>0$. The linear function $s\ln 2$ is convex, and so is $\ln\varphi$. Theorem {prf:ref}`thm-bohr-mollerup` yields $\varphi(s)=\Gamma(s)$ for every $s>0$. Replacing $s$ by $2s$ and rearranging gives the duplication formula.
:::

% history

The gamma function is introduced by the integral for positive real part and extended by dividing by
the rising product. The non-positive integers are poles, described by the limit
$(s+n)\Gamma(s)\to(-1)^n/n!$, rather than by assigning a value there. No source for these
statements was opened for this page, so the page does not attribute them.

% formalisation-note

The formalisation note is written in a later pass.
