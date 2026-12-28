(sec-gronwall)=
# Grönwall's inequality

Grönwall's inequality bounds a continuous curve by an explicit function of time, the Grönwall bound, when the norm of a right derivative grows at most linearly with the norm of the curve.

For example, if at every time from $a$ on the norm of the right derivative is at most the norm of the curve, then at every time $t\ge a$ the norm of the curve is at most $\exp(t-a)$ times its norm at the time $a$. The function $t\mapsto\exp(t-a)$ attains this bound.

This page contains the following statements.

* {prf:ref}`def-gronwall-bound`: the Grönwall bound.
* {prf:ref}`lem-gronwall-scalar`: the inequality for a real function controlled by the lower limit of its right difference quotients.
* {prf:ref}`thm-gronwall`: the inequality for the norm of a curve in a normed space.

:::{prf:definition} Grönwall bound
:label: def-gronwall-bound

Let $\delta$, $K$, $\varepsilon$, and $x$ be real numbers. The *Grönwall bound* is
$$
G(\delta,K,\varepsilon,x)=
\begin{cases}
\delta+\varepsilon x& \text{if }K=0,\\
\delta\exp(Kx)+\dfrac{\varepsilon}{K}\bigl(\exp(Kx)-1\bigr)& \text{if }K\neq0.
\end{cases}
$$
In particular $G(\delta,K,\varepsilon,0)=\delta$, and $G(\delta,K,0,x)=\delta\exp(Kx)$.
:::

:::{prf:lemma} A scalar Grönwall inequality
:label: lem-gronwall-scalar

Let $a\le b$, and let $f\colon[a,b]\to\mathbb{R}$ be continuous. Let $\delta$, $K$, and $\varepsilon$ be real numbers with $f(a)\le\delta$. Suppose that for every $t\in[a,b)$,
$$
\liminf_{h\downarrow0}\frac{f(t+h)-f(t)}{h}\le Kf(t)+\varepsilon.
$$
Then $f(t)\le G(\delta,K,\varepsilon,t-a)$ for every $t\in[a,b]$.
:::

:::{prf:proof}
The derivative of $\exp$ at $0$ is $1$ ({prf:ref}`prop-real-exponential`), so $(\exp(u)-1)/u$ tends to $1$ as $u\to0$. For every real $K$ the derivative of $x\mapsto\exp(Kx)$ is therefore $K\exp(Kx)$. If $K=0$ the function is the constant $1$. If $K\neq0$, the difference quotient is $\exp(Kx)\,(\exp(Kh)-1)/h$, and $(\exp(Kh)-1)/h=K\,(\exp(Kh)-1)/(Kh)$ tends to $K$. Differentiating the two formulas of {prf:ref}`def-gronwall-bound` shows that $x\mapsto G(\delta,K,\eta,x)$ has derivative $K\,G(\delta,K,\eta,x)+\eta$. If $K=0$ the formula is $\delta+\eta x$. If $K\neq0$ the derivative is $\delta K\exp(Kx)+\eta\exp(Kx)$, which equals $K\,G(\delta,K,\eta,x)+\eta$.

Fix $\eta>\varepsilon$ and write $\Gamma(t)=G(\delta,K,\eta,t-a)$. The difference quotient of $\Gamma$ at $t$ is the difference quotient of $x\mapsto G(\delta,K,\eta,x)$ at $t-a$, so $\Gamma'(t)=K\Gamma(t)+\eta$. Also $\Gamma(a)=\delta\ge f(a)$. Suppose there is a point of $[a,b]$ at which $f>\Gamma$. Let $t_1$ be such a point, and let $t_0$ be the supremum of the set of $t\in[a,t_1]$ with $f(t)\le\Gamma(t)$. This set contains $a$. It is closed by continuity, so $f(t_0)\le\Gamma(t_0)$. It cannot be that $f(t_0)<\Gamma(t_0)$, for then $f<\Gamma$ on a right neighbourhood of $t_0$, contradicting the definition of the supremum unless $t_0=t_1$, which is impossible because $f(t_1)>\Gamma(t_1)$. Thus $f(t_0)=\Gamma(t_0)$ and $t_0<t_1$, and $f>\Gamma$ on $(t_0,t_1]$. The right difference quotients of $f-\Gamma$ at $t_0$ are therefore positive, and their lower limit is at least $0$.

The difference quotients of $\Gamma$ at $t_0$ tend to $\Gamma'(t_0)=Kf(t_0)+\eta$. The lower limit of the difference quotients of $f-\Gamma$ is the lower limit of those of $f$, minus $\Gamma'(t_0)$. By the hypothesis the lower limit for $f$ is at most $Kf(t_0)+\varepsilon$, so the lower limit for $f-\Gamma$ is at most $\varepsilon-\eta<0$. This contradicts the lower limit being at least $0$. Thus $f\le\Gamma$ on $[a,b]$.

As $\eta$ decreases to $\varepsilon$, the value $G(\delta,K,\eta,t-a)$ tends to $G(\delta,K,\varepsilon,t-a)$, because, by {prf:ref}`def-gronwall-bound`, $G(\delta,K,\eta,x)$ is an affine function of $\eta$ for fixed $\delta$, $K$, and $x$. Therefore $f(t)\le G(\delta,K,\varepsilon,t-a)$.
:::

:::{prf:theorem} Grönwall's inequality
:label: thm-gronwall

Let $E$ be a normed space over $\mathbb{R}$, let $a\le b$, and let $f\colon[a,b]\to E$ be continuous. Let $\delta$, $K$, and $\varepsilon$ be real numbers with $\|f(a)\|\le\delta$. Suppose that for every $t\in[a,b)$ there is a vector $f'(t)\in E$ with $\|f'(t)\|\le K\|f(t)\|+\varepsilon$ and
$$
\lim_{h\downarrow0}\frac{f(t+h)-f(t)}{h}=f'(t).
$$
Then $\|f(t)\|\le G(\delta,K,\varepsilon,t-a)$ for every $t\in[a,b]$.
:::

:::{prf:proof}
Let $u(t)=\|f(t)\|$. The function $u$ is continuous, and $u(a)\le\delta$. For $t\in[a,b)$ and $h>0$ small enough that $t+h\le b$,
$$
\frac{u(t+h)-u(t)}{h}\le\left\|\frac{f(t+h)-f(t)}{h}\right\|.
$$
The right-hand side tends to $\|f'(t)\|$. Every limit point of the difference quotients of $u$ is therefore at most $\|f'(t)\|$, and so is their lower limit. Since $\|f'(t)\|\le K\|f(t)\|+\varepsilon$, the lower limit is at most $Ku(t)+\varepsilon$. {prf:ref}`lem-gronwall-scalar`, applied to $u$, gives $u(t)\le G(\delta,K,\varepsilon,t-a)$.
:::

An estimate for a field with a Lipschitz constant that depends on the time is {prf:ref}`prop-comparison-with-integral-curves`. An estimate
for log-Lipschitz fields is {prf:ref}`lem-log-lipschitz-comparison`.

% history

In 1919 Gronwall proved a lemma on a continuous function $z$ on an interval of length $h$ that begins at $x_0$. If
$0\leq z(x)\leq\int_{x_0}^x(Mz(s)+A)\,ds$ for every $x$ in the interval, where $M$ and $A$ are nonnegative constants, then
$0\leq z(x)\leq Ahe^{Mh}$ (p. 293 of {cite}`Gronwall1919`). He used it to prove that the solutions of a system of differential
equations are differentiable with respect to a parameter and to the initial values (pp. 292–296 of {cite}`Gronwall1919`).

{prf:ref}`thm-gronwall` has a hypothesis on a derivative in place of Gronwall's hypothesis on an integral, and it allows
a value different from $0$ at the initial time. For the difference of two solutions of differential equations in a Banach
space, an inequality of this form is Theorem 2.1 of a note of Howard, who makes no claim of originality
(Theorem 2.1 of {cite}`Howard2025`); the note is a preprint that has not been refereed.

The Grönwall bound, the scalar inequality with a lower limit of difference quotients, and the inequality for a curve
with a right derivative are stated as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the file `Gronwall.lean` of the folder `Analysis/ODE`, by Yury Kudryashov.
