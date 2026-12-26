(sec-generation-of-semigroups)=
# Generation of semigroups

A generation theorem says which partially defined operators on a Banach space are the generators of strongly continuous semigroups. The Hille–Yosida theorem characterises these generators by estimates of the powers of the resolvent, and the Lumer–Phillips theorem describes the generators of contraction semigroups as the densely defined dissipative operators $A$ for which $\lambda-A$ is surjective for some $\lambda>0$. For example, the Laplace operator on a bounded open set with boundary values $0$ generates a contraction semigroup on $L^2$. The orbits of this semigroup are the solutions of the heat equation with boundary values $0$.

This page contains the following.

- The Yosida approximations of an operator by bounded operators ({prf:ref}`def-yosida-approximation` and {prf:ref}`lem-yosida-approximation`).
- The Hille–Yosida theorem ({prf:ref}`thm-hille-yosida`), its form for contraction semigroups ({prf:ref}`cor-hille-yosida-contractions`), and an example that shows that the domain must be assumed to be dense ({prf:ref}`ex-hille-yosida-dense-domain`).
- Dissipative operators ({prf:ref}`def-dissipative-operator`), their description by functionals ({prf:ref}`prop-dissipative-functionals`), and their resolvents ({prf:ref}`prop-m-dissipative-resolvent`).
- The Lumer–Phillips theorem ({prf:ref}`thm-lumer-phillips`) and a criterion with the adjoint on Hilbert spaces ({prf:ref}`cor-dissipative-adjoint`).
- Perturbations of a generator by bounded operators ({prf:ref}`thm-bounded-perturbation`).
- Semigroups that come from coercive bilinear forms ({prf:ref}`thm-coercive-form-semigroup`), with the Laplace operator as an example ({prf:ref}`ex-dirichlet-heat-semigroup`).

On this page the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $X$ is a Banach space over $\mathbb{F}$. Semigroups, growth bounds, generators, and resolvents are as in {prf:ref}`def-strongly-continuous-semigroup`, {prf:ref}`def-semigroup-growth-bound`, {prf:ref}`def-semigroup-generator`, and {prf:ref}`def-partially-defined-resolvent`. In the conditions on resolvents the number $\lambda$ is real even when $\mathbb{F}=\mathbb{C}$. For $x\in X$ and $x^*\in X^*$ we write $\langle x^*,x\rangle$ for the value of $x^*$ at $x$. In a Hilbert space $\langle\cdot,\cdot\rangle$ is also the inner product, which is linear in the first variable.

(sec-hille-yosida)=
## The Hille–Yosida theorem

:::{prf:definition} Yosida approximation
:label: def-yosida-approximation

Let $A$ be a partially defined operator on $X$, and let $\lambda\in\rho(A)$. The *Yosida approximation* of $A$ at $\lambda$ is the bounded operator
$$
A_\lambda=\lambda AR(\lambda,A)=\lambda^2R(\lambda,A)-\lambda I.
$$
:::

The two expressions agree by {prf:ref}`prop-partially-defined-resolvent`(2), which also gives $A_\lambda x=\lambda R(\lambda,A)Ax$ for $x\in D(A)$. The Yosida approximations of $A$ commute with each other, because the resolvents do.

:::{prf:lemma} Convergence of the Yosida approximations
:label: lem-yosida-approximation

Let $A$ be a densely defined partially defined operator on $X$. Suppose that there are $\lambda_0>0$ and $C$ such that $\lambda\in\rho(A)$ and $\|\lambda R(\lambda,A)\|\le C$ for all real $\lambda>\lambda_0$. Then for $\lambda\to\infty$
$$
\lambda R(\lambda,A)x\to x\quad\text{for all }x\in X,\qquad\text{and}\qquad A_\lambda x\to Ax\quad\text{for all }x\in D(A).
$$
:::

:::{prf:proof}
For $x\in D(A)$ we have $\lambda R(\lambda,A)x-x=R(\lambda,A)Ax$ by {prf:ref}`prop-partially-defined-resolvent`(2), and the norm of this vector is at most $\frac C\lambda\,\|Ax\|$. So the first claim holds for $x\in D(A)$. As $D(A)$ is dense and the operators $\lambda R(\lambda,A)$ are bounded by $C$, it holds for all $x\in X$. For $x\in D(A)$ we apply it to $Ax$ and get $A_\lambda x=\lambda R(\lambda,A)Ax\to Ax$.
:::

:::{prf:theorem} Hille–Yosida theorem
:label: thm-hille-yosida

Let $M\ge1$ and $\omega\in\mathbb{R}$, and let $A$ be a partially defined operator on $X$. The following are equivalent:

- (a) $A$ is the generator of a strongly continuous semigroup $S$ on $X$ with the growth bound $(M,\omega)$;
- (b) $A$ is densely defined, every real $\lambda>\omega$ belongs to $\rho(A)$, and
  $$
  \|R(\lambda,A)^n\|\le\frac M{(\lambda-\omega)^n}\qquad\text{for all real }\lambda>\omega\text{ and all }n\ge1.
  $$

In this case, with the Yosida approximations $A_\lambda$ of $A$,
$$
S(t)x=\lim_{\lambda\to\infty}\exp(tA_\lambda)x\qquad\text{for all }x\in X\text{ and }t\ge0,
$$
and the convergence is uniform for $t$ in bounded intervals.
:::

:::{prf:proof}
(a)$\Rightarrow$(b) is contained in {prf:ref}`thm-generator-closed-densely-defined` and {prf:ref}`thm-semigroup-resolvent`.

(b)$\Rightarrow$(a). For $X=\{0\}$ this is trivial, so let $X\ne\{0\}$. For $\lambda>\max(\omega,0)$ we have $\exp(tA_\lambda)=e^{-\lambda t}\exp(t\lambda^2R(\lambda,A))$ by {prf:ref}`thm-exponential-sum`. The exponential series and (b) give for $t\ge0$
$$
\|\exp(tA_\lambda)\|\le e^{-\lambda t}\sum_{n=0}^\infty\frac{(t\lambda^2)^n}{n!}\,\frac M{(\lambda-\omega)^n}=M\exp\Bigl(\frac{t\lambda\omega}{\lambda-\omega}\Bigr).
$$
Let $\lambda>2|\omega|$. Then $0<\lambda/(\lambda-\omega)\le2$, hence $\|\exp(tA_\lambda)\|\le Me^{2|\omega|t}$, and $\|\lambda R(\lambda,A)\|\le2M$. So {prf:ref}`lem-yosida-approximation` applies.

*Convergence.* Let $\lambda,\mu>2|\omega|$, $t\ge0$, and $x\in D(A)$. The operators $A_\lambda$ and $A_\mu$ commute, so the function $s\mapsto\exp(sA_\lambda)\exp((t-s)A_\mu)x$ on $[0,t]$ has the derivative $\exp(sA_\lambda)\exp((t-s)A_\mu)(A_\lambda x-A_\mu x)$ ({prf:ref}`thm-exponential-derivative`). By {prf:ref}`lem-integrals-continuous-functions`(2)
$$
\begin{aligned}
\|\exp(tA_\lambda)x-\exp(tA_\mu)x\|&\le\int_0^tM^2e^{2|\omega|s}\,e^{2|\omega|(t-s)}\,\|A_\lambda x-A_\mu x\|\,ds\\
&=t\,M^2e^{2|\omega|t}\,\|A_\lambda x-A_\mu x\|.
\end{aligned}
$$
Since $A_\lambda x\to Ax$ as $\lambda\to\infty$, the functions $t\mapsto\exp(tA_\lambda)x$ converge uniformly on bounded intervals. This holds for all $x\in X$, because $D(A)$ is dense and the norms $\|\exp(tA_\lambda)\|$ are bounded for $\lambda>2|\omega|$ and $t$ in a bounded interval.

*The semigroup.* Let $S(t)x$ be the limit. The map $S(t)$ is linear, and $\|S(t)x\|\le\lim_\lambda M\exp(t\lambda\omega/(\lambda-\omega))\,\|x\|=Me^{\omega t}\,\|x\|$. The orbits $t\mapsto S(t)x$ are continuous as uniform limits of continuous functions, and $S(0)=I$. We have
$$
\begin{aligned}
&\|\exp(sA_\lambda)\exp(tA_\lambda)x-S(s)S(t)x\|\\
&\qquad\le Me^{2|\omega|s}\,\|\exp(tA_\lambda)x-S(t)x\|+\|\exp(sA_\lambda)S(t)x-S(s)S(t)x\|\to0,
\end{aligned}
$$
and the left-hand side contains $\exp((s+t)A_\lambda)x\to S(s+t)x$. So $S(s+t)=S(s)S(t)$, and $S$ is a strongly continuous semigroup with the growth bound $(M,\omega)$.

*The generator.* Let $B$ be the generator of $S$, and let $x\in D(A)$. By {prf:ref}`lem-integrals-continuous-functions`(2) we have
$$
\exp(tA_\lambda)x-x=\int_0^t\exp(sA_\lambda)A_\lambda x\,ds.
$$
For $\lambda\to\infty$ the integrand converges to $S(s)Ax$ uniformly for $0\le s\le t$, because $\|\exp(sA_\lambda)(A_\lambda x-Ax)\|\le Me^{2|\omega|t}\,\|A_\lambda x-Ax\|$. So $S(t)x-x=\int_0^tS(s)Ax\,ds$ for all $t\ge0$, and {prf:ref}`prop-generator-orbits`(3) gives $x\in D(B)$ and $Bx=Ax$. Hence $A\subseteq B$. A number $\lambda>\omega$ belongs to $\rho(A)$ by (b) and to $\rho(B)$ by {prf:ref}`thm-semigroup-resolvent`. So $A=B$ by {prf:ref}`prop-partially-defined-resolvent`(5).

If (a) holds, then the semigroup that we have constructed from (b) has the same generator as $S$. So it is $S$ ({prf:ref}`thm-semigroup-determined-by-generator`), and the formula for $S(t)x$ holds.
:::

An operator that satisfies (b) is closed, because its resolvent set is not empty ({prf:ref}`prop-partially-defined-resolvent`(1)). For $M=1$ the estimate for $n=1$ implies the estimates for all $n$, because $\|R(\lambda,A)^n\|\le\|R(\lambda,A)\|^n$. This gives the following result.

:::{prf:corollary} Hille–Yosida theorem for contraction semigroups
:label: cor-hille-yosida-contractions

Let $\omega\in\mathbb{R}$, and let $A$ be a partially defined operator on $X$. Then $A$ is the generator of a strongly continuous semigroup $S$ with $\|S(t)\|\le e^{\omega t}$ for all $t\ge0$ if and only if $A$ is densely defined, every real $\lambda>\omega$ belongs to $\rho(A)$, and
$$
\|R(\lambda,A)\|\le\frac1{\lambda-\omega}\qquad\text{for all real }\lambda>\omega.
$$
In particular $A$ generates a contraction semigroup if and only if $A$ is densely defined, $(0,\infty)\subseteq\rho(A)$, and $\|\lambda R(\lambda,A)\|\le1$ for all $\lambda>0$.
:::

:::{prf:proof}
This is {prf:ref}`thm-hille-yosida` for $M=1$.
:::

:::{prf:example} The domain must be dense
:label: ex-hille-yosida-dense-domain

Let $X=C([0,1])$ with the maximum norm, let $D(A)$ be the space of the continuously differentiable functions $f$ with $f(1)=0$, and let $Af=f'$. For $\lambda>0$ and $g\in X$ the equation $\lambda f-f'=g$ has exactly one solution $f\in D(A)$, namely
$$
f(x)=\int_x^1e^{-\lambda(s-x)}\,g(s)\,ds,\qquad\text{and}\qquad\|f\|\le\|g\|\int_0^\infty e^{-\lambda r}\,dr=\frac{\|g\|}\lambda.
$$
So $(0,\infty)\subseteq\rho(A)$ and $\|\lambda R(\lambda,A)\|\le1$ for all $\lambda>0$. But every $f$ in the closure of $D(A)$ satisfies $f(1)=0$. So $A$ is not densely defined, and it is not the generator of a strongly continuous semigroup ({prf:ref}`thm-generator-closed-densely-defined`).
:::

(sec-dissipative-operators)=
## Dissipative operators

:::{prf:definition} Dissipative operator
:label: def-dissipative-operator

A partially defined operator $A$ on $X$ is *dissipative* if
$$
\|\lambda x-Ax\|\ge\lambda\,\|x\|\qquad\text{for all }\lambda>0\text{ and }x\in D(A).
$$
It is *m-dissipative* if in addition there is a $\lambda>0$ such that $\lambda-A$ maps $D(A)$ onto $X$.
:::

If $-A$ is dissipative or m-dissipative, then $A$ is often called accretive or m-accretive. On Hilbert spaces the word “monotone” is used too.

:::{prf:proposition} Dissipativity by functionals
:label: prop-dissipative-functionals

For $x\in X$ let $J(x)=\{x^*\in X^*:\|x^*\|=\|x\|\text{ and }\langle x^*,x\rangle=\|x\|^2\}$. Let $A$ be a partially defined operator on $X$.

1. $A$ is dissipative if and only if for every $x\in D(A)$ there is an $x^*\in J(x)$ with $\operatorname{Re}\langle x^*,Ax\rangle\le0$.
1. If $A$ is the generator of a contraction semigroup, then $\operatorname{Re}\langle x^*,Ax\rangle\le0$ for all $x\in D(A)$ and all $x^*\in J(x)$.
1. If $X$ is a Hilbert space, then $A$ is dissipative if and only if $\operatorname{Re}\langle Ax,x\rangle\le0$ for all $x\in D(A)$.
:::

:::{prf:proof}
(1) Let $x\in D(A)$, and let $x^*\in J(x)$ with $\operatorname{Re}\langle x^*,Ax\rangle\le0$. For $\lambda>0$ we have
$$
\lambda\,\|x\|^2\le\operatorname{Re}\langle x^*,\lambda x-Ax\rangle\le\|x\|\,\|\lambda x-Ax\|.
$$
So $\|\lambda x-Ax\|\ge\lambda\|x\|$, which is clear for $x=0$.

Conversely, let $A$ be dissipative and $x\in D(A)$. For $x=0$ we take $x^*=0$. Let $x\ne0$. For $n\ge1$ there is a $y_n\in X^*$ with $\|y_n\|\le1$ and $\langle y_n,nx-Ax\rangle=\|nx-Ax\|\ge n\|x\|$ ({prf:ref}`cor-norming-functionals`). So
$$
n\,\|x\|\le n\operatorname{Re}\langle y_n,x\rangle-\operatorname{Re}\langle y_n,Ax\rangle.
$$
Since $\operatorname{Re}\langle y_n,x\rangle\le\|x\|$, it follows that $\operatorname{Re}\langle y_n,Ax\rangle\le0$, and since $-\operatorname{Re}\langle y_n,Ax\rangle\le\|Ax\|$, it follows that $\operatorname{Re}\langle y_n,x\rangle\ge\|x\|-\frac1n\|Ax\|$. By the Banach–Alaoglu theorem ({prf:ref}`thm-banach-alaoglu`) the sequence $(y_n)$ has a weak* cluster point $y$ with $\|y\|\le1$. It satisfies $\operatorname{Re}\langle y,Ax\rangle\le0$ and $\operatorname{Re}\langle y,x\rangle\ge\|x\|$. As $|\langle y,x\rangle|\le\|x\|$, we get $\langle y,x\rangle=\|x\|$ and $\|y\|=1$. So $x^*=\|x\|\,y$ has the required properties.

(2) For $t>0$ we have $\operatorname{Re}\langle x^*,S(t)x-x\rangle\le\|x^*\|\,\|S(t)x\|-\|x\|^2\le0$. We divide by $t$ and let $t\to0$.

(3) We have $\|\lambda x-Ax\|^2-\lambda^2\,\|x\|^2=\|Ax\|^2-2\lambda\operatorname{Re}\langle Ax,x\rangle$. For fixed $x$ this is nonnegative for all $\lambda>0$ if and only if $\operatorname{Re}\langle Ax,x\rangle\le0$.
:::

:::{prf:proposition} Resolvents of dissipative operators
:label: prop-m-dissipative-resolvent

Let $A$ be a dissipative partially defined operator on $X$.

1. For every $\lambda>0$ the operator $\lambda-A$ is injective. If $A$ is closed, then the range of $\lambda-A$ is closed.
1. If $A$ is m-dissipative, then $A$ is closed, $(0,\infty)\subseteq\rho(A)$, and $\|\lambda R(\lambda,A)\|\le1$ for all $\lambda>0$. Conversely, every partially defined operator with $(0,\infty)\subseteq\rho(A)$ and $\|\lambda R(\lambda,A)\|\le1$ for all $\lambda>0$ is m-dissipative.
1. If $A$ is m-dissipative and $X$ is reflexive, for instance a Hilbert space, then $A$ is densely defined.
:::

:::{prf:proof}
(1) The operator $\lambda-A$ is injective because $\|(\lambda-A)x\|\ge\lambda\|x\|$. Let $A$ be closed, and let $x_n\in D(A)$ with $(\lambda-A)x_n\to y$. Then $\|x_n-x_m\|\le\frac1\lambda\|(\lambda-A)(x_n-x_m)\|$, so $(x_n)$ converges to some $x\in X$, and $Ax_n\to\lambda x-y$. As $A$ is closed, $x\in D(A)$ and $(\lambda-A)x=y$.

(2) Let $\lambda_0-A$ be surjective for some $\lambda_0>0$. If $\lambda-A$ is surjective for some $\lambda>0$, then it is bijective, and the inverse satisfies $\|(\lambda-A)^{-1}y\|\le\frac1\lambda\|y\|$. So $\lambda\in\rho(A)$ and $\|\lambda R(\lambda,A)\|\le1$. By {prf:ref}`prop-partially-defined-resolvent`(4) all $\mu$ with $|\mu-\lambda|<\lambda$ belong to $\rho(A)$, that is, $(0,2\lambda)\subseteq\rho(A)$. We start with $\lambda=\lambda_0$ and repeat this argument, and we get $(0,\infty)\subseteq\rho(A)$. By {prf:ref}`prop-partially-defined-resolvent`(1) the operator $A$ is closed. For the converse let $x\in D(A)$ and $y=\lambda x-Ax$. Then $\lambda\|x\|=\|\lambda R(\lambda,A)y\|\le\|y\|$.

(3) Let $R(\lambda)=R(\lambda,A)$, let $x\in X$, and let $x_n=nR(n)x\in D(A)$ for $n\ge2$. By (2) we have $\|x_n\|\le\|x\|$. As $X$ is reflexive, its closed balls are weakly compact ({prf:ref}`thm-banach-alaoglu`), so the sequence $(x_n)$ has a weak cluster point $z$. The closure of $D(A)$ is weakly closed ({prf:ref}`cor-distance-functional`), so $z$ belongs to it. The resolvent identity gives
$$
R(1)x_n=nR(1)R(n)x=\frac n{n-1}\,\bigl(R(1)x-R(n)x\bigr)\to R(1)x,
$$
because $\|R(n)x\|\le\frac1n\|x\|$. On the other hand $R(1)$ is weakly continuous, so $R(1)z$ is a weak cluster point of $(R(1)x_n)$. Hence $R(1)z=R(1)x$ and $z=x$. So $x$ belongs to the closure of $D(A)$.
:::

The operator in {prf:ref}`ex-hille-yosida-dense-domain` is m-dissipative but not densely defined. So the reflexivity in {prf:ref}`prop-m-dissipative-resolvent`(3) cannot be omitted.

:::{prf:theorem} Lumer–Phillips theorem
:label: thm-lumer-phillips

Let $A$ be a densely defined partially defined operator on $X$.

1. $A$ is the generator of a contraction semigroup if and only if $A$ is m-dissipative.
1. Suppose that $A$ is dissipative and that the range of $\lambda-A$ is dense in $X$ for some $\lambda>0$. Then $A$ is closable, and its closure is the generator of a contraction semigroup.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-m-dissipative-resolvent`(2) the operator $A$ is m-dissipative if and only if $(0,\infty)\subseteq\rho(A)$ and $\|\lambda R(\lambda,A)\|\le1$ for all $\lambda>0$. So the claim is {prf:ref}`cor-hille-yosida-contractions`.

(2) To show that $A$ is closable, let $x_n\in D(A)$ with $x_n\to0$ and $Ax_n\to y$. We have to show that $y=0$ ({prf:ref}`prop-operator-closure`(1)). For $z\in D(A)$ and $\mu>0$ we have
$$
\|(\mu-A)(\mu x_n+z)\|\ge\mu\,\|\mu x_n+z\|.
$$
For $n\to\infty$ this gives $\|-\mu y+\mu z-Az\|\ge\mu\,\|z\|$. We divide by $\mu$ and let $\mu\to\infty$, and get $\|z-y\|\ge\|z\|$ for all $z\in D(A)$. Since $D(A)$ is dense, we can choose $z$ arbitrarily close to $y$, and it follows that $\|y\|\le0$.

The closure $\overline A$ is densely defined, and it is dissipative, because the inequality in {prf:ref}`def-dissipative-operator` is preserved under limits in the graph. The range of $\lambda-\overline A$ is closed ({prf:ref}`prop-m-dissipative-resolvent`(1)), and it contains the dense range of $\lambda-A$. So $\overline A$ is m-dissipative, and (1) applies.
:::

:::{prf:corollary} Dissipative operators with a dissipative adjoint
:label: cor-dissipative-adjoint

Let $A$ be a closed and densely defined partially defined operator on a Hilbert space $H$ over $\mathbb{F}$. If $A$ and its adjoint $A^*$ are dissipative, then $A$ is the generator of a contraction semigroup on $H$.
:::

:::{prf:proof}
The range of $I-A$ is closed by {prf:ref}`prop-m-dissipative-resolvent`(1). Let $y$ be orthogonal to it. Then $\langle Ax,y\rangle=\langle x,y\rangle$ for all $x\in D(A)$, that is, $y\in D(A^*)$ and $A^*y=y$. As $A^*$ is dissipative, $0=\|y-A^*y\|\ge\|y\|$. So $y=0$, and the range of $I-A$ is $H$ ({prf:ref}`prop-orthogonal-complement`). Hence $A$ is m-dissipative, and {prf:ref}`thm-lumer-phillips`(1) applies.
:::

(sec-bounded-perturbations)=
## Bounded perturbations

:::{prf:theorem} Bounded perturbation theorem
:label: thm-bounded-perturbation

Let $A$ be the generator of a strongly continuous semigroup $S$ on $X$ with the growth bound $(M,\omega)$, and let $B\in B(X)$. Then $A+B$ with the domain $D(A)$ is the generator of a strongly continuous semigroup $T$ on $X$ with the growth bound $(M,\omega+M\|B\|)$, and
$$
T(t)x=S(t)x+\int_0^tS(t-s)\,B\,T(s)x\,ds\qquad\text{for all }x\in X\text{ and }t\ge0.
$$
:::

:::{prf:proof}
Let $|\cdot|$ be the norm $|\cdot|_S$ of {prf:ref}`prop-semigroup-renorming`. It is equivalent to the given norm, so $S$ is a strongly continuous semigroup also on $(X,|\cdot|)$, with the same generator $A$ and with the growth bound $(1,\omega)$. We write $|\cdot|$ also for the operator norm that belongs to it. For $x\in X$ we have $|Bx|\le M\|Bx\|\le M\|B\|\,|x|$. So $|B|\le\beta$ with $\beta=M\|B\|$.

Let $\lambda>\omega+\beta$. By {prf:ref}`thm-semigroup-resolvent` we have $\lambda\in\rho(A)$ and $|R(\lambda,A)|\le1/(\lambda-\omega)$. Hence $|BR(\lambda,A)|\le\beta/(\lambda-\omega)<1$, and $I-BR(\lambda,A)$ is invertible with an inverse of norm at most $(\lambda-\omega)/(\lambda-\omega-\beta)$ ({prf:ref}`prop-neumann-series`). On $D(A)$ we have
$$
\lambda-(A+B)=\bigl(I-BR(\lambda,A)\bigr)(\lambda-A).
$$
So $\lambda\in\rho(A+B)$ and $|R(\lambda,A+B)|\le1/(\lambda-\omega-\beta)$. The domain $D(A)$ is dense. By {prf:ref}`cor-hille-yosida-contractions` the operator $A+B$ is the generator of a semigroup $T$ with $|T(t)|\le e^{(\omega+\beta)t}$, and
$$
\|T(t)x\|\le|T(t)x|\le e^{(\omega+\beta)t}\,|x|\le Me^{(\omega+\beta)t}\,\|x\|.
$$

For the formula let $x\in D(A)$ and $t>0$. As in the proof of {prf:ref}`thm-semigroup-determined-by-generator`, the function $s\mapsto S(t-s)T(s)x$ on $[0,t]$ has the derivative
$$
S(t-s)(A+B)T(s)x-S(t-s)AT(s)x=S(t-s)BT(s)x,
$$
which is continuous in $s$ by {prf:ref}`prop-semigroup-orbits-continuous`(2). We integrate over $[0,t]$ ({prf:ref}`lem-integrals-continuous-functions`(2)) and get the formula for $x\in D(A)$. For fixed $t$ both sides are bounded linear functions of $x$, so it holds for all $x\in X$.
:::

For $M=1$ the growth bound of $T$ is $(1,\omega+\|B\|)$. For $A=0$ and $B=I$ we have $T(t)=e^tI$, so the bound cannot be improved in general.

(sec-semigroups-coercive-forms)=
## Semigroups from coercive forms

:::{prf:theorem} Semigroup of a coercive form
:label: thm-coercive-form-semigroup

Let $V$ and $H$ be real Hilbert spaces, and let $j\in B(V,H)$ be an operator with dense range. Let $a\colon V\times V\to\mathbb{R}$ be bilinear, bounded, and coercive: there are $C$ and $\alpha>0$ with $|a(u,v)|\le C\|u\|\,\|v\|$ and $a(u,u)\ge\alpha\|u\|^2$ for all $u,v\in V$. There is a partially defined operator $A$ on $H$ such that for $x,h\in H$ we have $x\in D(A)$ and $Ax=h$ if and only if
$$
\text{there is a }u\in V\text{ with }j(u)=x\text{ and }a(u,v)=-\langle h,j(v)\rangle\text{ for all }v\in V.
$$
This operator is the generator of a contraction semigroup on $H$. If $\|j\|\le c$ with $c>0$, then the semigroup has the growth bound $(1,-\alpha/c^2)$.
:::

:::{prf:proof}
Let $c>0$ with $\|j\|\le c$. Let $G\subseteq H\times H$ be the set of the pairs $(x,h)$ that satisfy the condition. It is a subspace. Let $(x,h)\in G$ with the vector $u$. For $v=u$ we get

$$
\langle h,x\rangle=-a(u,u)\le-\alpha\,\|u\|^2\le-\frac\alpha{c^2}\,\|x\|^2.
$$ (eq-form-dissipative)

If $x=0$, then $u=0$, hence $\langle h,j(v)\rangle=0$ for all $v\in V$, and $h=0$ because $j(V)$ is dense. So $G$ is the graph of a partially defined operator $A$ ({prf:ref}`prop-partially-defined-graph`). By {eq}`eq-form-dissipative` and {prf:ref}`prop-dissipative-functionals`(3) the operator $A_0=A+\alpha/c^2$ is dissipative.

Let $\lambda>0$ and $f\in H$. The bilinear map $(u,v)\mapsto a(u,v)+\lambda\langle j(u),j(v)\rangle$ on $V$ is bounded and coercive. By the Lax–Milgram theorem ({prf:ref}`thm-lax-milgram`) there is a $u\in V$ with
$$
a(u,v)+\lambda\langle j(u),j(v)\rangle=\langle f,j(v)\rangle\qquad\text{for all }v\in V.
$$
So $x=j(u)$ belongs to $D(A)$ and $Ax=\lambda x-f$, that is, $(\lambda-A)x=f$. Hence $\lambda-A$ is surjective for every $\lambda>0$. So for $\mu>\alpha/c^2$ the operator $\mu-A_0=(\mu-\alpha/c^2)-A$ is surjective, and $A_0$ is m-dissipative. By {prf:ref}`prop-m-dissipative-resolvent`(3) it is densely defined, and it generates a contraction semigroup ({prf:ref}`thm-lumer-phillips`). By {prf:ref}`prop-generator-constructions`(1) the operator $A=A_0-\alpha/c^2$ generates a semigroup with the growth bound $(1,-\alpha/c^2)$, which is a contraction semigroup.
:::

:::{prf:example} The heat equation with boundary values zero
:label: ex-dirichlet-heat-semigroup

Let $\Omega\subseteq\mathbb{R}^n$ be a nonempty bounded open set with the diameter $d$, let $V=W^{1,2}_0(\Omega)$ with the inner product $\langle u,v\rangle_V=\int_\Omega\nabla u\cdot\nabla v\,dx$, and let $H=L^2(\Omega)$, both with real functions. By the Poincaré inequality $\|u\|_2\le d\,\|\nabla u\|_2$ ({prf:ref}`thm-poincare-inequality`) the norm of $V$ is equivalent to the norm of $W^{1,2}(\Omega)$. So $V$ is a Hilbert space, and the inclusion $j\colon V\to H$ is bounded with $\|j\|\le d$. Its range is dense, because it contains the test functions. {prf:ref}`thm-coercive-form-semigroup` for $a(u,v)=\langle u,v\rangle_V$ gives an operator $A$. The test functions are dense in $V$, so for $u\in V$ and $h\in L^2(\Omega)$ we have $u\in D(A)$ and $Au=h$ if and only if
$$
\int_\Omega\nabla u\cdot\nabla\varphi\,dx=-\int_\Omega h\,\varphi\,dx\qquad\text{for all test functions }\varphi\text{ on }\Omega,
$$
that is, if and only if $h$ is the weak Laplacian of $u$. So the Laplace operator with the domain $\{u\in W^{1,2}_0(\Omega):\Delta u\in L^2(\Omega)\}$ is the generator of a semigroup $S$ on $L^2(\Omega)$ with $\|S(t)\|\le e^{-t/d^2}$. For $f\in D(A)$ the function $u(t)=S(t)f$ solves the heat equation $u'=\Delta u$ with the initial value $f$ and the boundary values $0$, and it tends to $0$ exponentially fast.
:::

% history

The characterisation of the generators of contraction semigroups
({prf:ref}`cor-hille-yosida-contractions`) was found independently by Hille and by Yosida in 1948
(Notes to Chapter A-II, p. 58 of {cite}`ArendtEtAl1986`). In Yosida's paper (Theorems 1 and 2 of
{cite}`Yosida1948`) the semigroup is obtained as the limit of the exponentials of the bounded
operators of {prf:ref}`def-yosida-approximation`, and the proof on this page has the same plan.
Hille's proof uses the powers $(I-\frac tnA)^{-n}$, as Schmüdgen reports (Section 6.3, Remark
after Theorem 6.11 of {cite}`Schmudgen2012`); they occur in
{prf:ref}`cor-semigroup-exponential-formula`. The notes in the lecture notes edited by Nagel
ascribe the extension to arbitrary strongly continuous semigroups, independently, to Feller
(1953), Miyadera (1952), and Phillips (1953) (Notes to Chapter A-II, p. 58 of
{cite}`ArendtEtAl1986`). Miyadera's paper contains {prf:ref}`thm-hille-yosida` in both directions
(Theorems 1 and 2 of {cite}`Miyadera1952`). The lecture notes ascribe the theorem on bounded
perturbations ({prf:ref}`thm-bounded-perturbation`) to Phillips (1953) (Notes to Chapter A-II, p.
59 of {cite}`ArendtEtAl1986`). The theorem for contraction semigroups is also proved by Riesz and
Nagy (Section 143 of {cite}`RieszNagy1990`), and it is stated in the comments of Brezis (Theorem
7.8 of {cite}`Brezis2011`).

Dissipative operators in a Banach space were introduced by Lumer and Phillips in 1961, by means of
a semi-inner product, that is, of a choice of one functional for each vector (Definitions 1.1 and
1.2 of {cite}`LumerPhillips1961`). Their paper contains {prf:ref}`thm-lumer-phillips`(1) (Theorem
3.1 of {cite}`LumerPhillips1961`) and the criterion with the adjoint, for Banach spaces (p. 687 of
{cite}`LumerPhillips1961`). The inequality of {prf:ref}`def-dissipative-operator` occurs there as
a consequence (Lemma 3.1 of {cite}`LumerPhillips1961`); its equivalence with the condition on
functionals is shown in the lecture notes (Section A-II.2 of {cite}`ArendtEtAl1986`). Kato showed
in 1959 that in a reflexive space the domain of the operator in the Hille–Yosida theorem is
automatically dense (Corollary 2 of {cite}`Kato1959`); for Hilbert spaces he credits this to Foias
(footnote 2, p. 467 of {cite}`Kato1959`).

The theorem on coercive forms is given here in the version of Arendt and ter Elst, in which the
map $j$ need not be injective; for complex Hilbert spaces they prove the stronger statement that
the semigroup is holomorphic (Theorem 2.1 of {cite}`ArendtTerElst2012`). For the other results the
page follows the lecture notes (Chapter A-II of {cite}`ArendtEtAl1986`) and the books of Rudin
(Theorem 13.37 of {cite}`Rudin1991`) and Schmüdgen (Sections 6.3 and 6.4 of
{cite}`Schmudgen2012`).

% formalisation-note

The Hille–Yosida theorem, the Yosida approximations, dissipative operators, the Lumer–Phillips theorem, bounded perturbations, and the semigroups of coercive forms are formalised in Tau Ceti, in the directories `Generation` and `Dissipative` of `TauCeti/Analysis/Semigroups` and in the file `Yosida.lean` of `TauCeti/Analysis/Normed/Operator/LinearPMap` (by the Tau Ceti contributors; parts are ported and adapted from the library `hille-yosida` of `mrdouglasny`). The Banach spaces are real there. The conditions on this page involve only real $\lambda$, so for a complex Banach space they can be applied to the underlying real space; the semigroup of a complex-linear operator consists of complex-linear operators. The heat semigroup of a bounded open set with boundary values zero is in `PDE/Parabolic/Semigroup.lean` in `TauCeti/Analysis`. The second part of the Lumer–Phillips theorem, on closures, and {prf:ref}`cor-dissipative-adjoint` were not found in Mathlib or in Tau Ceti.
