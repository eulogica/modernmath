(sec-harnack-inequality-weak-solutions)=
# Harnack's inequality for weak solutions

Harnack's inequality says that the values of a nonnegative solution of an elliptic equation at two points of a ball are comparable, if the solution is nonnegative on a larger ball. For harmonic functions this follows from the mean value property ({prf:ref}`thm-harnack-inequality`). This page treats weak solutions of equations in divergence form with bounded measurable coefficients. There is no mean value property, and the
constant depends on the coefficients only through their bounds. In one variable one can see this directly. If $u\ge0$ is a solution of $-(au')'=0$ on the interval $(-4R,4R)$, where $\lambda\le a\le\Lambda$, then $au'$ is a constant $k$. For $k\ge0$ the function $u$ increases, at least with the slope $k/\Lambda$ and at most with the slope $k/\lambda$. So $u(-R)\ge3Rk/\Lambda$ and
$$
u(R)\le u(-R)+\frac{2Rk}\lambda\le\Bigl(1+\frac{2\Lambda}{3\lambda}\Bigr)\,u(-R).
$$

For supersolutions one half of the inequality remains true. The mean of a power of a nonnegative supersolution, with a small enough exponent, is bounded by its infimum on a smaller ball. This weak Harnack inequality implies the strong maximum principle for weak subsolutions.

This page contains:

* an inequality of Caccioppoli type for the powers and the logarithm of a supersolution ({prf:ref}`lem-caccioppoli-powers`) and a lemma on exponential integrability ({prf:ref}`lem-exponential-integrability`);
* three estimates for positive supersolutions ({prf:ref}`prop-harnack-crossover`, {prf:ref}`prop-reciprocal-supersolution`, and {prf:ref}`prop-positive-powers-supersolution`);
* the weak Harnack inequality ({prf:ref}`thm-weak-harnack-inequality`) and Harnack's inequality on balls ({prf:ref}`thm-harnack-divergence-form`) and on compact sets ({prf:ref}`cor-harnack-compact-sets`);
* the strong maximum principle for weak subsolutions ({prf:ref}`thm-strong-maximum-principle-weak`);
* examples on the hypotheses ({prf:ref}`ex-harnack-constant`, {prf:ref}`ex-weak-harnack-exponent`, and {prf:ref}`ex-strong-maximum-principle-hypotheses`).

**Conventions.** The conventions of [](#sec-maximum-principle-weak-solutions) and [](#sec-holder-continuity-weak-solutions) are in force. So $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and $L$ is a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A$, $b$, and $c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$. No sign of $c$ is assumed. Balls denoted by $B_r$ and
$B_R$ in the same statement have the same centre, and $\omega_n$ is the volume of the unit ball. We write $\operatorname{ess\,inf}$ for the essential infimum. For $p>0$ and a measurable function $u\ge0$ on a ball $B$ let
$$
M_p(u,B)=\Bigl(\frac1{|B|}\int_Bu^p\,dx\Bigr)^{1/p}\qquad\text{and}\qquad M_{-p}(u,B)=\Bigl(\frac1{|B|}\int_Bu^{-p}\,dx\Bigr)^{-1/p},
$$
where the second number is defined if $u$ is bounded below by a positive number. By Hölder's inequality $M_p(u,B)\le M_{p'}(u,B)$ for $0<p\le p'$. In proofs $C$ denotes a constant that depends only on the quantities named in the statement, and that may change from one inequality to the next.

## Powers and logarithms of supersolutions

:::{prf:lemma} Caccioppoli's inequality for powers
:label: lem-caccioppoli-powers

Let $u\in H^1(\Omega)$ satisfy $Lu\ge0$ and $u\ge\varepsilon$ for a number $\varepsilon>0$. Let $\tau<1$ and $\kappa=1-\tau$. For all test functions $\zeta$ on $\Omega$
$$
\int_\Omega\zeta^2\,u^{\tau-2}\,|\nabla u|^2\,dx\le\frac{8\Lambda^2}{\kappa^2\lambda^2}\int_\Omega|\nabla\zeta|^2\,u^\tau\,dx+\Bigl(\frac{2\beta^2}{\kappa^2\lambda^2}+\frac{2\gamma}{\kappa\lambda}\Bigr)\int_\Omega\zeta^2u^\tau\,dx.
$$
For $\tau=0$ the left-hand side is $\int_\Omega\zeta^2\,|\nabla\log u|^2\,dx$.
:::

:::{prf:proof}
As $\tau<1$, the function $t\mapsto\max(t,\varepsilon)^{\tau-1}$ is bounded, and its derivative is bounded for $t\ne\varepsilon$. So by {prf:ref}`thm-piecewise-chain-rule` the function $u^{\tau-1}$ is bounded and has the weak gradient $(\tau-1)u^{\tau-2}\nabla u$, which is square integrable. The function $v=\zeta^2u^{\tau-1}$ is nonnegative and vanishes outside a compact subset of
$\Omega$, so $v\in H^1_0(\Omega)$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)). From $a_L(u,v)\ge0$ we get
$$
\begin{aligned}
\kappa\lambda\int_\Omega\zeta^2u^{\tau-2}|\nabla u|^2\,dx&\le\int_\Omega\bigl(2\zeta u^{\tau-1}A\nabla u\cdot\nabla\zeta+\zeta^2u^{\tau-1}\,b\cdot\nabla u+c\,\zeta^2u^\tau\bigr)\,dx\\
&\le\int_\Omega\bigl(2\Lambda\,|\zeta|\,|\nabla\zeta|\,u^{\tau-1}|\nabla u|+\beta\,\zeta^2u^{\tau-1}|\nabla u|+\gamma\,\zeta^2u^\tau\bigr)\,dx\\
&\le\frac{\kappa\lambda}2\int_\Omega\zeta^2u^{\tau-2}|\nabla u|^2\,dx+\frac{4\Lambda^2}{\kappa\lambda}\int_\Omega|\nabla\zeta|^2u^\tau\,dx\\
&\qquad+\Bigl(\frac{\beta^2}{\kappa\lambda}+\gamma\Bigr)\int_\Omega\zeta^2u^\tau\,dx.
\end{aligned}
$$
All these integrals are finite, because $u^\tau\le\varepsilon^\tau$ for $\tau\le0$ and $u^\tau\le1+u$ for $\tau>0$. We subtract the first term of the last bound and divide by $\frac{\kappa\lambda}2$.
:::

:::{prf:lemma} Exponential integrability
:label: lem-exponential-integrability

Let $B\subseteq\mathbb{R}^n$ be an open ball of radius $R$, let $w\in W^{1,1}(B)$, and let $M>0$ be such that
$$
\int_{B\cap B_\varrho(x)}|\nabla w|\,dy\le M\varrho^{n-1}\qquad\text{for all }x\in B\text{ and }\varrho>0.
$$
Let $w_B$ be the mean of $w$ over $B$, and let $\sigma=2^{-2n-2}\omega_n/e$. Then
$$
\frac1{|B|}\int_B\exp\Bigl(\frac\sigma M\,|w-w_B|\Bigr)\,dx\le2.
$$
:::

:::{prf:proof}
Let $h=|\nabla w|$ and $I(x)=\int_B|x-y|^{1-n}h(y)\,dy$. By {prf:ref}`lem-potential-mean-value` with $\Omega=S=B$ we have $|w-w_B|\le\frac{2^n}{n\omega_n}I$ almost everywhere on $B$. Let $m\ge1$ be an integer. We show that

$$
\frac1{|B|}\int_BI^m\,dx\le\bigl(n\,2^{n+1}\,m\,M\bigr)^m.
$$ (eq-potential-power-means)

Since $1-n=\frac1m\bigl(\frac1m-n\bigr)+\bigl(1-\frac1m\bigr)\bigl(1+\frac1m-n\bigr)$, Hölder's inequality gives $I^m\le J\,S^{m-1}$ with
$$
J(x)=\int_B|x-y|^{\frac1m-n}\,h(y)\,dy\qquad\text{and}\qquad S(x)=\int_B|x-y|^{1+\frac1m-n}\,h(y)\,dy.
$$
Let $x\in B$ and $i\ge0$. On the set of the points $y\in B$ with $2^{-i}R\le|x-y|<2^{1-i}R$ the integral of $h$ is at most $M(2^{1-i}R)^{n-1}$, and $|x-y|^{1+\frac1m-n}$ is at most $(2^{-i}R)^{1+\frac1m-n}$ if $n\ge2$, and at most $2\,(2^{-i}R)^{1/m}$ if $n=1$. So the part of $S(x)$ that comes from this set is at most $2^nM(2^{-i}R)^{1/m}$. These sets cover $B$ up to the point $x$, and $1-2^{-t}\ge\frac t2$ for $0\le t\le1$. Hence
$$
S(x)\le2^nMR^{1/m}\sum_{i=0}^\infty2^{-i/m}\le2^{n+1}\,m\,M\,R^{1/m}.
$$
By {prf:ref}`lem-riesz-potential-bounds`(1) with $b=n-\frac1m$ we have $\int_B|x-y|^{\frac1m-n}\,dx\le nm\,\omega_nR^{1/m}$ for all $y$, and $\int_Bh\,dy\le M(2R)^{n-1}$. So
$$
\begin{aligned}
\int_BI^m\,dx&\le nm\,\omega_nR^{1/m}\,M(2R)^{n-1}\,\bigl(2^{n+1}mMR^{1/m}\bigr)^{m-1}\\
&=n\,2^{n-1}\,2^{(n+1)(m-1)}\,(mM)^m\,|B|,
\end{aligned}
$$
which gives {eq}`eq-potential-power-means`. By {eq}`eq-potential-power-means` the mean of $|w-w_B|^m$ over $B$ is at most $(2^{2n+1}mM/\omega_n)^m$. As $m^m\le e^mm!$, it follows that
$$
\begin{aligned}
\frac1{|B|}\int_B\exp\Bigl(\frac\sigma M\,|w-w_B|\Bigr)\,dx&\le1+\sum_{m=1}^\infty\frac1{m!}\Bigl(\frac{2^{2n+1}\sigma m}{\omega_n}\Bigr)^m\\
&\le\sum_{m=0}^\infty\Bigl(\frac{2^{2n+1}e\,\sigma}{\omega_n}\Bigr)^m=\sum_{m=0}^\infty2^{-m}=2.
\end{aligned}
$$
:::

## Positive supersolutions

In the next three propositions $u$ is a supersolution on a ball that is bounded below by a positive number $\varepsilon$. The constants do not depend on $\varepsilon$.

:::{prf:proposition} Passage from negative to positive powers
:label: prop-harnack-crossover

There is a number $p_0\in(0,1]$ that depends only on $n$ and $\Lambda/\lambda$ such that the following holds. Let $B_{4R}\subseteq\Omega$ be a ball with $\beta R\le\lambda$ and $\gamma R^2\le\lambda$, and let $u\in H^1(B_{4R})$ satisfy $Lu\ge0$ in $B_{4R}$ and $u\ge\varepsilon$ for a number $\varepsilon>0$. Then
$$
M_{p_0}(u,B_{3R})\le4^{1/p_0}\,M_{-p_0}(u,B_{3R}).
$$
:::

:::{prf:proof}
The function $w=\log u$ belongs to $H^1(B_{4R})$ by {prf:ref}`thm-piecewise-chain-rule`. Let $x\in B_{3R}$ and $0<\varrho\le\frac R2$. There is a test function $\zeta$ on $B_{4R}$ with $0\le\zeta\le1$ that is $1$ on $B_\varrho(x)$ and vanishes outside $B_{2\varrho}(x)$, with $|\nabla\zeta|\le\frac2\varrho$. By {prf:ref}`lem-caccioppoli-powers` for $\tau=0$
$$
\int_{B_\varrho(x)}|\nabla w|^2\,dy\le\Bigl(\frac{32\Lambda^2}{\lambda^2\varrho^2}+\frac{2\beta^2}{\lambda^2}+\frac{2\gamma}\lambda\Bigr)\,|B_{2\varrho}|\le C\varrho^{n-2},
$$
and so $\int_{B_\varrho(x)}|\nabla w|\,dy\le C\varrho^{n-1}$ by the Cauchy–Schwarz inequality. In the same way, with a test function that is $1$ on $B_{3R}$, we get $\int_{B_{3R}}|\nabla w|\,dy\le CR^{n-1}$, and this is at most $C\varrho^{n-1}$ for $\varrho>\frac R2$. So $w$ satisfies the hypothesis of {prf:ref}`lem-exponential-integrability` on the ball $B=B_{3R}$ with a number $M\ge\sigma$ that depends only on $n$ and $\Lambda/\lambda$. Let $p_0=\sigma/M$. Then
$$
\frac1{|B|}\int_Bu^{p_0}\,dx\cdot\frac1{|B|}\int_Bu^{-p_0}\,dx=\frac1{|B|}\int_Be^{p_0(w-w_B)}\,dx\cdot\frac1{|B|}\int_Be^{p_0(w_B-w)}\,dx\le4,
$$
and the claim is the power with the exponent $1/p_0$ of this inequality.
:::

:::{prf:proposition} The reciprocal of a supersolution
:label: prop-reciprocal-supersolution

Let $|\Omega|<\infty$, and let $u\in H^1(\Omega)$ satisfy $Lu\ge0$ and $u\ge\varepsilon$ for a number $\varepsilon>0$. Then $v=1/u$ belongs to $H^1(\Omega)$, and
$$
-\operatorname{div}(A\nabla v)+b\cdot\nabla v-cv\le0.
$$
For every $p>0$ there is a constant $C$ that depends only on $n$, $p$, and $\Lambda/\lambda$ such that for all balls $B_R\subseteq\Omega$ with $\beta R\le\lambda$ and $\gamma R^2\le\lambda$
$$
M_{-p}(u,B_R)\le C\operatorname*{ess\,inf}_{B_{R/2}}u.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-piecewise-chain-rule` $v\in H^1(\Omega)$ with $\nabla v=-u^{-2}\nabla u$, and $u^{-2}\in H^1(\Omega)$. Let $\varphi\ge0$ be a test function on $\Omega$. Then $\varphi u^{-2}\in H^1_0(\Omega)$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)), and
$$
\begin{aligned}
0&\le a_L(u,\varphi u^{-2})\\
&=\int_\Omega\bigl(u^{-2}A\nabla u\cdot\nabla\varphi-2\varphi u^{-3}A\nabla u\cdot\nabla u+\varphi u^{-2}\,b\cdot\nabla u+c\,\varphi u^{-1}\bigr)\,dx\\
&\le-\int_\Omega\bigl(A\nabla v\cdot\nabla\varphi+(b\cdot\nabla v)\,\varphi-cv\varphi\bigr)\,dx.
\end{aligned}
$$
By {prf:ref}`prop-weak-subsolutions`(1) this gives the first claim. The operator in it has the same constants as $L$. So the second claim is {prf:ref}`thm-weak-subsolution-local-bound`(1) for the function $v$ and the exponent $p$, with $f=0$ and $F=0$.
:::

:::{prf:proposition} Positive powers
:label: prop-positive-powers-supersolution

Let $p>0$, and let $s>0$ satisfy $(n-2)\,s<n$. There is a constant $C$ that depends only on $n$, $p$, $s$, and $\Lambda/\lambda$ such that for all balls $B_{4R}\subseteq\Omega$ with $\beta R\le\lambda$ and $\gamma R^2\le\lambda$ and all $u\in H^1(B_{4R})$ that satisfy $Lu\ge0$ in $B_{4R}$ and $u\ge\varepsilon$ for a number $\varepsilon>0$
$$
M_s(u,B_{2R})\le C\,M_p(u,B_{3R}).
$$
:::

:::{prf:proof}
We choose $\chi>1$ with $\chi>s$ and $(n-2)\chi<n$, and an integer $J\ge1$ with $s\chi^{-J}\le p$. Let $0<\tau\le s/\chi<1$, let $2R\le r<r'\le3R$ with $r'-r=R/J$, and let $\zeta$ be a test function on $B_{r'}$ with $0\le\zeta\le1$ that is $1$ on $B_r$, with $|\nabla\zeta|\le2J/R$. The function $v=\zeta u^{\tau/2}$ belongs to $H^1_0(B_{r'})$ ({prf:ref}`thm-piecewise-chain-rule` and {prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)), and by {prf:ref}`lem-caccioppoli-powers`
$$
\int_{B_{r'}}|\nabla v|^2\,dx\le2\int_{B_{r'}}|\nabla\zeta|^2u^\tau\,dx+\frac{\tau^2}2\int_{B_{r'}}\zeta^2u^{\tau-2}|\nabla u|^2\,dx\le\frac C{R^2}\int_{B_{r'}}u^\tau\,dx,
$$
because $1-\tau\ge1-s/\chi$. The number $\delta=\frac12-\frac1{2\chi}$ satisfies $\delta<\frac1n$. So {prf:ref}`thm-sobolev-finite-measure` gives
$$
\Bigl(\int_{B_r}u^{\chi\tau}\,dx\Bigr)^{1/\chi}\le\|v\|_{2\chi}^2\le C\,|B_{r'}|^{2/n-2\delta}\,\|\nabla v\|_2^2\le C\,R^{-n(1-1/\chi)}\int_{B_{r'}}u^\tau\,dx.
$$
We divide by $R^{n/\chi}$, take the power with the exponent $1/\tau$, and get $M_{\chi\tau}(u,B_r)\le C^{1/\tau}M_\tau(u,B_{r'})$. We apply this for $j=0,\dots,J-1$ with $\tau=s\chi^{-j-1}$, $r=2R+\frac jJR$, and $r'=r+\frac1JR$. Together the $J$ inequalities give
$$
M_s(u,B_{2R})\le C\,M_{s\chi^{-J}}(u,B_{3R})\le C\,M_p(u,B_{3R}).
$$
:::

## The inequalities of Harnack type

:::{prf:theorem} Weak Harnack inequality
:label: thm-weak-harnack-inequality

Let $q>\max(n,2)$, and let $s>0$ satisfy $(n-2)\,s<n$. There is a constant $C$ that depends only on $n$, $q$, $s$, and $\Lambda/\lambda$ such that the following holds. Let $B_{4R}\subseteq\Omega$ be a ball with $\beta R\le\lambda$ and $\gamma R^2\le\lambda$, let $f\in L^{q/2}(B_{4R})$ and $F\in L^q(B_{4R};\mathbb{R}^n)$, and let
$$
K=\frac1\lambda\Bigl(R^{2-2n/q}\,\|f\|_{L^{q/2}(B_{4R})}+R^{1-n/q}\,\|F\|_{L^q(B_{4R})}\Bigr).
$$
If $u\in H^1(B_{4R})$ satisfies $u\ge0$ and $Lu\ge f+\operatorname{div}F$ in $B_{4R}$, then
$$
M_s(u,B_{2R})\le C\,\bigl(\operatorname*{ess\,inf}_{B_R}u+K\bigr).
$$
:::

:::{prf:proof}
Let $w\in H^1_0(B_{4R})$ be the weak solution of $-\operatorname{div}(A\nabla w)+b\cdot\nabla w=f+\operatorname{div}F$ in $B_{4R}$ ({prf:ref}`thm-dirichlet-problem-nonnegative`). By {prf:ref}`thm-weak-supremum-bound`(2) $|w|\le m$ with $m=CK$. Let $\varepsilon>0$ and
$$
V=u-w+3m+\varepsilon,\qquad\text{so that}\qquad u+2m+\varepsilon\le V\le u+4m+\varepsilon.
$$
In particular $V\ge\varepsilon$ and $V\ge u$. The function $c'=cu/V$ satisfies $|c'|\le\gamma$. Let $L'$ be the operator with the coefficients $A$, $b$, and $c'$. For $v\in H^1_0(B_{4R})$ with $v\ge0$ we have
$$
\begin{aligned}
a_{L'}(V,v)&=\int_{B_{4R}}\bigl(A\nabla(u-w)\cdot\nabla v+b\cdot\nabla(u-w)\,v+cuv\bigr)\,dx\\
&=a_L(u,v)-\int_{B_{4R}}(fv-F\cdot\nabla v)\,dx\ge0.
\end{aligned}
$$
So $L'V\ge0$ in $B_{4R}$, and $L'$ has the same constants as $L$. Let $p_0$ be the number of {prf:ref}`prop-harnack-crossover`. By {prf:ref}`prop-positive-powers-supersolution` and {prf:ref}`prop-harnack-crossover`
$$
M_s(u,B_{2R})\le M_s(V,B_{2R})\le C\,M_{p_0}(V,B_{3R})\le C\,M_{-p_0}(V,B_{3R}).
$$
For $x\in B_R$ we have $B_R(x)\subseteq B_{3R}$, and so $M_{-p_0}(V,B_{3R})\le C\,M_{-p_0}(V,B_R(x))$. By {prf:ref}`prop-reciprocal-supersolution` for the ball $B_R(x)$ this is at most $C$ times the essential infimum of $V$ on $B_{R/2}(x)$. Finitely many of these balls cover $B_R$. So
$$
M_s(u,B_{2R})\le C\operatorname*{ess\,inf}_{B_R}V\le C\,\bigl(\operatorname*{ess\,inf}_{B_R}u+4m+\varepsilon\bigr),
$$
and the claim follows for $\varepsilon\to0$.
:::

:::{prf:theorem} Harnack's inequality for weak solutions
:label: thm-harnack-divergence-form

Let $q>\max(n,2)$. There is a constant $C$ that depends only on $n$, $q$, and $\Lambda/\lambda$ such that the following holds. Let $B_{4R}$, $f$, $F$, and $K$ be as in {prf:ref}`thm-weak-harnack-inequality`. If $u\in H^1(B_{4R})$ is a weak solution of $Lu=f+\operatorname{div}F$ in $B_{4R}$ with $u\ge0$, then
$$
\operatorname*{ess\,sup}_{B_R}u\le C\,\bigl(\operatorname*{ess\,inf}_{B_R}u+K\bigr).
$$
:::

:::{prf:proof}
Let $x\in B_R$. Then $B_R(x)\subseteq B_{2R}$, and {prf:ref}`thm-weak-subsolution-local-bound`(1) with $p=1$ for the ball $B_R(x)$ gives $u\le C\,(M_1(u,B_{2R})+K)$ almost everywhere on $B_{R/2}(x)$. So this holds almost everywhere on $B_R$. Now we apply {prf:ref}`thm-weak-harnack-inequality` with $s=1$.
:::

By {prf:ref}`thm-holder-right-hand-side` a weak solution $u\in H^1(\Omega)$ of $Lu=0$ in $\Omega$ is equal almost everywhere to a continuous function, which we denote by $u$ too.

:::{prf:corollary} Compact sets
:label: cor-harnack-compact-sets

Let $\Omega$ be connected, and let $K\subseteq\Omega$ be compact and not empty. There is a constant $C$ that depends only on $n$, $\Omega$, $K$, $\Lambda/\lambda$, $\beta/\lambda$, and $\gamma/\lambda$ such that
$$
\max_Ku\le C\min_Ku
$$
for all weak solutions $u\in H^1(\Omega)$ of $Lu=0$ in $\Omega$ with $u\ge0$. In particular, if such a function has a zero, it is $0$ everywhere on $\Omega$.
:::

:::{prf:proof}
The set $K$ is contained in a compact connected set $K'\subseteq\Omega$, because it is covered by finitely many closed balls contained in $\Omega$, whose centres can be joined by paths in $\Omega$. Let $R>0$ be such that $\beta R\le\lambda$, $\gamma R^2\le\lambda$, and $B_{4R}(x)\subseteq\Omega$ for all $x\in K'$. We cover $K'$ by balls $B_R(x_1),\dots,B_R(x_N)$ with $x_i\in K'$. Since $K'$ is connected, any two of
these balls are the ends of a chain of at most $N$ of them in which successive balls intersect. By {prf:ref}`thm-harnack-divergence-form` with $f=0$ and $F=0$ we have $u(x)\le C_0u(y)$ if $x$ and $y$ lie in the same ball, with a constant $C_0\ge1$ that depends only on $n$ and $\Lambda/\lambda$. So $u(x)\le C_0^Nu(y)$ for all $x,y\in K'$. If $u(y)=0$ for some $y\in\Omega$, we apply this to the sets $K=\{x,y\}$ with $x\in\Omega$.
:::

## The strong maximum principle

:::{prf:theorem} Strong maximum principle for weak subsolutions
:label: thm-strong-maximum-principle-weak

Let $\Omega$ be connected and $c\ge0$, let $u\in H^1(\Omega)$ satisfy $Lu\le0$, and let the essential supremum $M$ of $u$ on $\Omega$ be finite. Suppose that $M\ge0$ or that $c=0$. If $M$ is also the essential supremum of $u$ on a ball whose closure is contained in $\Omega$, then $u=M$ almost everywhere on $\Omega$.
:::

:::{prf:proof}
On every ball $B\subseteq\Omega$ the function $v=M-u\ge0$ belongs to $H^1(B)$, and for $\varphi\in H^1_0(B)$ with $\varphi\ge0$
$$
a_L(v,\varphi)=M\int_Bc\,\varphi\,dx-a_L(u,\varphi)\ge0.
$$
So $Lv\ge0$ in $B$. Let $x\in\Omega$, and let $R>0$ satisfy $\beta R\le\lambda$, $\gamma R^2\le\lambda$, and $B_{4R}(x)\subseteq\Omega$. By {prf:ref}`thm-weak-harnack-inequality` with $s=1$, $f=0$, and $F=0$, either $v=0$ almost everywhere on $B_{2R}(x)$, or the essential infimum of $v$ on $B_R(x)$ is positive. Let $G_0$ be the set of the points of $\Omega$ that have a neighbourhood on which $v=0$ almost everywhere,
and $G_1$ the set of the points that have a neighbourhood on which the essential infimum of $v$ is positive. Both sets are open, they are disjoint, and their union is $\Omega$. As $\Omega$ is connected, one of them is empty. If $G_0$ is empty, then every compact subset of $\Omega$ is covered by finitely many open sets on which the essential infimum of $v$ is positive, and so $M$ is not the essential supremum of $u$ on a ball whose
closure is contained in $\Omega$. So $G_1$ is empty, and $v=0$ almost everywhere on $\Omega$.
:::

For operators in non-divergence form and functions with continuous second derivatives compare {prf:ref}`thm-strong-maximum-principle`. Its proof uses Hopf's lemma, which does not hold for equations in divergence form with bounded coefficients ({prf:ref}`ex-hopf-lemma-divergence-form`).

## The hypotheses

:::{prf:example} The constant in Harnack's inequality
:label: ex-harnack-constant

The constant $C$ in {prf:ref}`thm-harnack-divergence-form` must depend on $\Lambda/\lambda$, and the conditions on $\beta R$ and $\gamma R^2$ cannot be omitted.

1. Let $n=1$, and let $a=\Lambda$ on $(-4R,-R)$ and $a=\lambda$ on $[-R,4R)$. The function $u$ with $u(-4R)=0$ and $u'=1/a$ is a nonnegative weak solution of $-(au')'=0$, and $u(R)=\bigl(1+\frac{2\Lambda}{3\lambda}\bigr)\,u(-R)$.
1. Let $\beta>0$. The function $u(x)=e^{\beta x_1}$ satisfies $-\Delta u+\beta\,\partial_1u=0$, and the quotient of its supremum and its infimum on $B_R(0)$ is $e^{2\beta R}$.
1. Let $\gamma>0$. The function $u(x)=e^{\sqrt\gamma\,x_1}$ satisfies $-\Delta u+\gamma u=0$, and the quotient is $e^{2\sqrt\gamma\,R}$.

:::

:::{prf:example} The exponent in the weak Harnack inequality
:label: ex-weak-harnack-exponent

Let $n\ge3$. The condition $s<\frac n{n-2}$ in {prf:ref}`thm-weak-harnack-inequality` cannot be weakened to $s\le\frac n{n-2}$, even for $L=-\Delta$. For $0<\varrho<1$ let $u_\varrho(x)=\min(|x|^{2-n},\varrho^{2-n})$. This function is bounded and Lipschitz continuous. For a test function $\varphi\ge0$ on $\mathbb{R}^n$
integration by parts outside $B_\varrho(0)$ gives
$$
\int\nabla u_\varrho\cdot\nabla\varphi\,dx=(n-2)\,\varrho^{1-n}\int_{|x|=\varrho}\varphi\,dS\ge0,
$$
since $|x|^{2-n}$ is harmonic for $x\ne0$. So $-\Delta u_\varrho\ge0$ on $B_4(0)$. On $B_1(0)$ the infimum of $u_\varrho$ is $1$. But for $s=\frac n{n-2}$
$$
\int_{B_2(0)}u_\varrho^s\,dx\ge\int_{\varrho<|x|<2}|x|^{-n}\,dx=n\,\omega_n\log\frac2\varrho,
$$
which tends to $\infty$ for $\varrho\to0$. Hence there is no constant $C$ for this exponent. For the same reason the essential supremum of a nonnegative supersolution on $B_R$ is not bounded by a multiple of its essential infimum.
:::

:::{prf:example} The hypotheses of the strong maximum principle
:label: ex-strong-maximum-principle-hypotheses

On the interval $(0,\pi)$ the function $u(x)=\sin x$ satisfies $-u''-u=0$ and takes its maximum $1$ at $\frac\pi2$. So the condition $c\ge0$ in {prf:ref}`thm-strong-maximum-principle-weak` cannot be omitted. On $(-1,1)$ the function $u(x)=-\cosh x$ satisfies $-u''+u=0$ and takes its maximum $-1$ at $0$. So for $c\ge0$ the condition $M\ge0$ cannot be omitted either.
:::

% history

In 1887 Harnack proved an inequality of this kind for nonnegative harmonic functions of two
variables {cite:p}`Harnack1887`. For equations in divergence form with bounded measurable
coefficients the inequality is a theorem of Moser of 1961 (Theorem 1, p. 578 of {cite}`Moser1961`). Moser also shows that the
Hölder continuity of the solutions follows from it (§5, p. 587 of {cite}`Moser1961`), and both facts are quoted in a paper of 1963
{cite:p}`LittmanStampacchiaWeinberger1963`. Nash had stated a Harnack inequality for nonnegative
solutions in 1958, in the appendix of the paper on the continuity of solutions, without a detailed
proof {cite:p}`Nash1958`.

Stampacchia proved the inequality for equations with terms of lower order and with a right-hand
side {cite:p}`Stampacchia1965`. Moser's paper contains a weak Harnack inequality for positive supersolutions, for equations
without terms of lower order (Theorem 3, p. 582 of {cite}`Moser1961`). The historical notes of Gilbarg and Trudinger credit the
weak Harnack inequality for supersolutions to Trudinger. Their proof is followed here in its main lines
{cite:p}`GilbargTrudinger2001`. Trudinger extended it to equations that are
not uniformly elliptic {cite:p}`Trudinger1973`. The passage from negative to positive powers rests
on the exponential integrability of the logarithm of the solution. The lemma behind it is a theorem of John and Nirenberg (Lemma
1', p. 417 of {cite}`JohnNirenberg1961`), and the proof given here is that of the book of Gilbarg and Trudinger.

Chicco proved the strong maximum principle for weak subsolutions with a positive maximum in 1967,
by comparison with solutions on small balls {cite:p}`Chicco1967`. In Trudinger's paper it is a
corollary of the weak Harnack inequality, as on this page.

% formalisation-note

The results are formalised in Tau Ceti (by the Tau Ceti contributors). In the folder `TauCeti/Analysis/PDE/Regularity` are the estimate for the logarithm (`Logarithm.lean`), the passage from negative to positive powers (`Crossover.lean`), the estimate for reciprocals (`Supersolution`), the estimate for positive powers (`ReverseHolder.lean`), and Harnack's inequalities (`Harnack.lean`, and `Harnack/Inhomogeneous.lean` for equations with a right-hand side). The strong maximum principle is in the file `Strong.lean` of the folder `TauCeti/Analysis/PDE/MaximumPrinciple`.
