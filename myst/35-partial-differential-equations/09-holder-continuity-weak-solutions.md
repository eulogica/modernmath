(sec-holder-continuity-weak-solutions)=
# Hölder continuity of weak solutions

The coefficients of an elliptic equation in divergence form need only be bounded and measurable for its weak solutions to be defined, and by definition a weak solution has only first derivatives, which are square integrable. De Giorgi's theorem says that a weak solution is nevertheless equal almost everywhere to a Hölder continuous function, and that the exponent and the constant depend on
the coefficients only through the constants of ellipticity. No modulus of continuity of the coefficients enters. So the theorem can be applied to nonlinear equations, whose coefficients depend on the unknown solution. A simple example is the function that is $x_1$ for $x_1>0$ and $\frac12x_1$ for $x_1\le0$. It is a weak solution of
$-\operatorname{div}(a\nabla u)=0$, where $a$ is $1$ for $x_1>0$ and $2$ for $x_1\le0$ ({prf:ref}`ex-transmission-no-second-derivatives`). It is Lipschitz continuous, but it is not differentiable where $a$ jumps.

The proof uses the equation only once, for Caccioppoli's inequality for the truncations $(u-l)^+$ of the solution. This inequality first gives a bound for $u$ on smaller balls. Then it shows that the oscillation of $u$ on a ball drops by a fixed factor when the radius is divided by four.

This page contains:

* De Giorgi classes ({prf:ref}`def-de-giorgi-class`), to which weak solutions belong ({prf:ref}`prop-weak-subsolutions-de-giorgi`);
* local bounds for the functions in these classes ({prf:ref}`thm-de-giorgi-local-boundedness`) and for weak subsolutions ({prf:ref}`thm-weak-subsolution-local-bound`);
* De Giorgi's isoperimetric inequality ({prf:ref}`lem-de-giorgi-isoperimetric`), the reduction of the supremum ({prf:ref}`prop-reduction-of-supremum`), and the decay of the oscillation ({prf:ref}`thm-oscillation-decay`);
* De Giorgi's theorem ({prf:ref}`thm-de-giorgi`), and the Hölder continuity of the weak solutions of equations with a right-hand side ({prf:ref}`thm-holder-right-hand-side`);
* examples and a bound for the exponent ({prf:ref}`ex-holder-scaling` and {prf:ref}`ex-holder-one-variable` and {prf:ref}`prop-holder-exponent-bound`).

**Conventions.** The conventions of [](#sec-maximum-principle-weak-solutions) are in force. So $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and $L$ is a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A$, $b$, and $c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$ ({prf:ref}`def-uniformly-elliptic`), that is,
$$
Lu=-\operatorname{div}(A\nabla u)+b\cdot\nabla u+cu.
$$
For $\ell\in H^{-1}(\Omega)$ a *weak solution* of $Lu=\ell$ in $\Omega$ is a function $u\in H^1(\Omega)$ with $a_L(u,v)=\ell(v)$ for all $v\in H^1_0(\Omega)$, that is, with $Lu\le\ell$ and $Lu\ge\ell$. We write $B_r(x)$ for the open ball with centre $x$ and radius $r$, and $B_r$ if the centre is clear. Balls denoted by $B_r$ and $B_R$ in the same statement have the same centre. The volume of the unit ball is $\omega_n$. The *oscillation* $\operatorname{osc}_Eu$ is the difference of the essential supremum and the essential infimum of $u$ on $E$. In proofs $C$ denotes a constant that depends only on the quantities named in the statement, and that may
change from one inequality to the next. The behaviour of solutions near the boundary of $\Omega$ is treated on [](#sec-holder-continuity-boundary).

## De Giorgi classes

:::{prf:definition} De Giorgi class
:label: def-de-giorgi-class

Let $\mu,\nu\ge0$ and $k\in\mathbb{R}$. A function $u\in H^1(\Omega)$ satisfies *Caccioppoli's inequality above the level* $k$ with the constants $\mu$ and $\nu$ if for all $l\ge k$ and all test functions $\zeta$ on $\Omega$

$$
\int_\Omega\zeta^2\,|\nabla(u-l)^+|^2\,dx\le\mu\int_\Omega|\nabla\zeta|^2\,\bigl((u-l)^+\bigr)^2\,dx+\nu\int_\Omega\zeta^2\,(u-l)^+(u-k)^+\,dx.
$$ (eq-caccioppoli-levels)

The *De Giorgi class* $\mathrm{DG}^+(\Omega;\mu,\nu)$ is the set of the functions $u\in H^1(\Omega)$ that satisfy this inequality above every level $k\in\mathbb{R}$, and $\mathrm{DG}(\Omega;\mu,\nu)$ is the set of the functions $u$ such that $u$ and $-u$ belong to $\mathrm{DG}^+(\Omega;\mu,\nu)$.
:::

For $l=k$ the last integral in {eq}`eq-caccioppoli-levels` is $\int_\Omega\zeta^2((u-k)^+)^2\,dx$. Since $(u-l)^+\le(u-k)^+$ for $l\ge k$, a function belongs to $\mathrm{DG}^+(\Omega;\mu,\nu)$ if and only if it satisfies {eq}`eq-caccioppoli-levels` for all $l=k\in\mathbb{R}$. If a function satisfies {eq}`eq-caccioppoli-levels` on $\Omega$, its restriction to a smaller open set satisfies {eq}`eq-caccioppoli-levels` there. For a ball $B_R\subseteq\Omega$ and
$0<r<R$ there is a test function $\zeta$ with $0\le\zeta\le1$ that is $1$ on $B_r$ and vanishes outside a compact subset of $B_R$, with $|\nabla\zeta|\le2/(R-r)$. So {eq}`eq-caccioppoli-levels` gives

$$
\int_{B_r}|\nabla(u-k)^+|^2\,dx\le\Bigl(\frac{4\mu}{(R-r)^2}+\nu\Bigr)\int_{B_R}\bigl((u-k)^+\bigr)^2\,dx
$$ (eq-caccioppoli-levels-balls)

if $u$ satisfies Caccioppoli's inequality above the level $k$. The left-hand side is the integral of $|\nabla u|^2$ over the part of $B_r$ where $u>k$.

:::{prf:proposition} Weak subsolutions
:label: prop-weak-subsolutions-de-giorgi

Let $\mu=8\Lambda^2/\lambda^2$ and $\nu=2\beta^2/\lambda^2$, and let $u\in H^1(\Omega)$.

1. Let $c=0$. If $Lu\le0$, then $u\in\mathrm{DG}^+(\Omega;\mu,\nu)$. If $u$ is a weak solution of $Lu=0$ in $\Omega$, then $u\in\mathrm{DG}(\Omega;\mu,\nu)$.
1. Let $c\ge0$. If $Lu\le0$, then $u$ satisfies Caccioppoli's inequality above every level $k\ge0$ with the constants $\mu$ and $\nu$.

:::

:::{prf:proof}
Let $k\in\mathbb{R}$, with $k\ge0$ if $c\ne0$, let $\zeta$ be a test function on $\Omega$, and let $w=(u-k)^+$. The function $\zeta^2w$ is nonnegative and vanishes outside a compact subset of $\Omega$, so it belongs to $H^1_0(\Omega)$ ({prf:ref}`prop-positive-part-gradient`, {prf:ref}`prop-weak-derivative-properties`(3),
and {prf:ref}`prop-sobolev-zero-boundary`(2)). Where $w>0$ we have $\nabla u=\nabla w$ and $cu\ge0$. So $a_L(u,\zeta^2w)\le0$ gives
$$
\begin{aligned}
\lambda\int_\Omega\zeta^2|\nabla w|^2\,dx&\le\int_\Omega\zeta^2A\nabla w\cdot\nabla w\,dx\le-\int_\Omega\bigl(2\zeta w\,A\nabla w\cdot\nabla\zeta+\zeta^2w\,b\cdot\nabla w\bigr)\,dx\\
&\le\int_\Omega\bigl(2\Lambda\,|\zeta|\,|\nabla w|\,|\nabla\zeta|\,w+\beta\,\zeta^2\,|\nabla w|\,w\bigr)\,dx\\
&\le\frac\lambda2\int_\Omega\zeta^2|\nabla w|^2\,dx+\frac{4\Lambda^2}\lambda\int_\Omega|\nabla\zeta|^2w^2\,dx+\frac{\beta^2}\lambda\int_\Omega\zeta^2w^2\,dx.
\end{aligned}
$$
All these integrals are finite, so we can subtract the first term of the last line. This gives {eq}`eq-caccioppoli-levels` with $l=k$, and so also with any $l\ge k$, where the same inequality holds for $(u-l)^+$ and $(u-l)^+\le(u-k)^+$. If $c=0$ and $u$ is a weak solution, then $Lu\le0$ and $L(-u)\le0$.
:::

## Local boundedness

:::{prf:theorem} Local boundedness
:label: thm-de-giorgi-local-boundedness

There is a constant $C$ that depends only on $n$ such that the following holds. Let $u\in H^1(\Omega)$ satisfy Caccioppoli's inequality above the level $k$ with the constants $\mu$ and $\nu$, and let $B_R\subseteq\Omega$. Then almost everywhere on $B_{R/2}$
$$
u\le k+C\,(1+\mu+\nu R^2)^{n/2}\Bigl(\frac1{|B_R|}\int_{B_R}\bigl((u-k)^+\bigr)^2\,dx\Bigr)^{1/2}.
$$
:::

:::{prf:proof}
Let $T=1+\mu+\nu R^2$, let $I$ be the mean of $((u-k)^+)^2$ over $B_R$, and let $d>0$. For $j\ge0$ let
$$
\begin{aligned}
r_j&=\tfrac12(1+2^{-j})R,&k_j&=k+(1-2^{-j})\,d,\\
w_j&=(u-k_j)^+,&Y_j&=\frac1{d^2\,|B_R|}\int_{B_{r_j}}w_j^2\,dx.
\end{aligned}
$$
Let $\zeta_j$ be a test function with $0\le\zeta_j\le1$ that is $1$ on $B_{r_{j+1}}$ and vanishes outside a compact subset of $B_{r_j}$, with $|\nabla\zeta_j|\le2/(r_j-r_{j+1})=2^{j+3}/R$, and let $v=\zeta_jw_{j+1}$. This function belongs to $H^1_0(B_R)$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)). Where $w_{j+1}>0$, we have $w_j\ge k_{j+1}-k_j=2^{-j-1}d$, and hence
$$
(u-k)^+\le w_j+d\le(1+2^{j+1})\,w_j\le2^{j+2}w_j.
$$
So {eq}`eq-caccioppoli-levels` with $l=k_{j+1}$ gives
$$
\begin{aligned}
\int_{B_R}|\nabla v|^2\,dx&\le2\int_\Omega\zeta_j^2\,|\nabla w_{j+1}|^2\,dx+2\int_\Omega|\nabla\zeta_j|^2\,w_{j+1}^2\,dx\\
&\le\Bigl(2(\mu+1)\,\frac{4^{j+3}}{R^2}+2\nu\,2^{j+2}\Bigr)\int_{B_{r_j}}w_j^2\,dx\le\frac{4^{j+4}\,T}{R^2}\int_{B_{r_j}}w_j^2\,dx.
\end{aligned}
$$
The function $v$ vanishes outside the set $E$ of the points of $B_{r_j}$ where $w_j\ge2^{-j-1}d$, and $|E|\le4^{j+1}d^{-2}\int_{B_{r_j}}w_j^2\,dx=4^{j+1}|B_R|\,Y_j$. Let $s\in(2,\infty]$ be given by $\frac12-\frac1s=\frac1{2n}$. By Hölder's inequality and {prf:ref}`thm-sobolev-finite-measure`,
applied on $B_R$ with $\delta=\frac1{2n}$,
$$
\int_{B_{r_{j+1}}}w_{j+1}^2\,dx\le\|v\|_2^2\le|E|^{1/n}\,\|v\|_s^2\le C\,|E|^{1/n}\,|B_R|^{1/n}\int_{B_R}|\nabla v|^2\,dx,
$$
and so, because $|B_R|^{2/n}=\omega_n^{2/n}R^2$,
$$
Y_{j+1}\le C_1\,T\,16^j\,Y_j^{1+1/n}\qquad\text{for all }j\ge0,
$$
where $C_1\ge1$ depends only on $n$. Suppose that

$$
Y_0\le(C_1T)^{-n}\,16^{-n^2}.
$$ (eq-de-giorgi-start)

Then $Y_j\le16^{-nj}\,Y_0$ for all $j$. This is clear for $j=0$, and if it holds for $j$, then
$$
Y_{j+1}\le C_1T\,16^j\,16^{-(n+1)j}\,Y_0^{1+1/n}=16^{-nj}\,Y_0\cdot C_1T\,Y_0^{1/n}\le16^{-n(j+1)}\,Y_0.
$$
So $Y_j\to0$. As $(u-k-d)^+\le w_j$ for all $j$, the integral of $((u-k-d)^+)^2$ over $B_{R/2}$ vanishes, and $u\le k+d$ almost everywhere on $B_{R/2}$. Since $Y_0=d^{-2}I$, condition {eq}`eq-de-giorgi-start` holds if $I=0$, for every $d>0$, and otherwise for $d=(C_1T)^{n/2}\,16^{n^2/2}\,I^{1/2}$. This proves the theorem.
:::

The constant does not depend on the radius of the ball if $\nu=0$. For $n\ge2$ the function $\log\log(4/|x|)$ on the unit ball belongs to $H^1$, but it is not bounded near $0$ ({prf:ref}`ex-log-log-sobolev`(1)). So it does not satisfy Caccioppoli's inequality above any level, whatever the constants are.

:::{prf:theorem} Local bounds for weak subsolutions
:label: thm-weak-subsolution-local-bound

Let $q>\max(n,2)$ and $0<p<\infty$. There is a constant $C$ that depends only on $n$, $p$, $q$, and $\Lambda/\lambda$ such that the following hold. Let $B_R\subseteq\Omega$ be a ball with $\beta R\le\lambda$ and $\gamma R^2\le\lambda$, let $f\in L^{q/2}(B_R)$ and $F\in L^q(B_R;\mathbb{R}^n)$, and let
$$
K_R=\frac1\lambda\Bigl(R^{2-2n/q}\,\|f\|_{L^{q/2}(B_R)}+R^{1-n/q}\,\|F\|_{L^q(B_R)}\Bigr).
$$

1. If $u\in H^1(B_R)$ satisfies $Lu\le f+\operatorname{div}F$ in $B_R$, then almost everywhere on $B_{R/2}$
   $$
   u^+\le C\,\Bigl(\Bigl(\frac1{|B_R|}\int_{B_R}(u^+)^p\,dx\Bigr)^{1/p}+K_R\Bigr).
   $$
1. If $u\in H^1(B_R)$ is a weak solution of $Lu=f+\operatorname{div}F$ in $B_R$, the same holds with $|u|$ in place of $u^+$.

:::

:::{prf:proof}
It is enough to prove (1), because (2) follows from (1) for $u$ and $-u$.

*The case $p=2$.* By {prf:ref}`thm-dirichlet-problem-nonnegative` there is a weak solution $w\in H^1_0(B_R)$ of $-\operatorname{div}(A\nabla w)+b\cdot\nabla w=f+\operatorname{div}F$ in $B_R$, and by {prf:ref}`thm-weak-supremum-bound`(2) it satisfies $|w|\le m$ with $m=CK_R$, because $\beta|B_R|^{1/n}/\lambda\le\omega_n^{1/n}$. Let
$$
V=u-w+m\qquad\text{and}\qquad U=\max(V,2m).
$$
The function $U$ belongs to $H^1(B_R)$ ({prf:ref}`prop-maximum-gradient`). We show that it satisfies Caccioppoli's inequality above the level $0$ with the constants $\mu=8\Lambda^2/\lambda^2$ and $\nu=2\beta^2/\lambda^2+4\gamma/\lambda$. Let $l\ge0$, let $\zeta$ be a test function on $B_R$, and let $W=(V-\max(l,2m))^+$. The function $\zeta^2W\in H^1_0(B_R)$ is nonnegative, and $u=V+w-m$. We subtract the equation for $w$ from the inequality for $u$ and get
$$
\begin{aligned}
\int_{B_R}\bigl(A\nabla V\cdot\nabla(\zeta^2W)+(b\cdot\nabla V)\,\zeta^2W\bigr)\,dx&\le-\int_{B_R}c\,(V+w-m)\,\zeta^2W\,dx\\
&\le2\gamma\int_{B_R}\zeta^2WU\,dx,
\end{aligned}
$$
because where $W>0$ we have $U=V>2m\ge|w-m|$. As in the proof of {prf:ref}`prop-weak-subsolutions-de-giorgi` it follows that
$$
\begin{aligned}
\int_{B_R}\zeta^2|\nabla W|^2\,dx&\le\frac{8\Lambda^2}{\lambda^2}\int_{B_R}|\nabla\zeta|^2W^2\,dx+\frac{2\beta^2}{\lambda^2}\int_{B_R}\zeta^2W^2\,dx+\frac{4\gamma}\lambda\int_{B_R}\zeta^2WU\,dx\\
&\le\mu\int_{B_R}|\nabla\zeta|^2W^2\,dx+\nu\int_{B_R}\zeta^2WU\,dx.
\end{aligned}
$$
If $l\ge2m$, then $(U-l)^+=W$. If $l<2m$, then $(U-l)^+=W+2m-l$, so this function has the same gradient as $W$ and is not less than $W$. So in both cases we can replace $W$ by $(U-l)^+$, and this is the claim, since $U=(U-0)^+$.

As $\nu R^2\le6$, {prf:ref}`thm-de-giorgi-local-boundedness` for $U$ and $k=0$ shows that $U^2$ is at most $C$ times the mean of $U^2$ over $B_R$, almost everywhere on $B_{R/2}$. Now $u\le V\le U\le u^++2m$, and (1) follows for $p=2$.

*The case $p\ne2$.* For $p>2$ the claim follows from the case $p=2$ by Hölder's inequality. Let $p<2$, and let $N(r)$ be the essential supremum of $u^+$ on $B_r$ for $0<r<R$. Let $\frac R2\le r<r'\le\frac34R$ and $s=r'-r$. For every $x\in B_r$ we can apply the case $p=2$ to the ball $B_s(x)\subseteq B_{r'}$, and the number $K$ of this ball is not greater than $K_R$. Countably many of the balls
$B_{s/2}(x)$ cover $B_r$. So
$$
\begin{aligned}
N(r)&\le C\,\Bigl(\Bigl(s^{-n}\int_{B_{r'}}(u^+)^2\,dx\Bigr)^{1/2}+K_R\Bigr)\\
&\le C\,N(r')^{1-p/2}\Bigl(s^{-n}\int_{B_R}(u^+)^p\,dx\Bigr)^{1/2}+C\,K_R\\
&\le\tfrac12N(r')+C\,s^{-n/p}J+C\,K_R\qquad\text{with}\qquad J=\Bigl(\int_{B_R}(u^+)^p\,dx\Bigr)^{1/p},
\end{aligned}
$$
by Young's inequality with the exponents $2/(2-p)$ and $2/p$. In the same way the case $p=2$ for balls of radius $R/4$ shows that $N(\frac34R)<\infty$. Let $\tau=(3/4)^{p/n}$, and let $r_0=\frac R2$ and $r_{j+1}=r_j+(1-\tau)\,\tau^j\,\frac R4$, so that $r_j<\frac34R$ for all $j$. Since $\frac12\tau^{-n/p}=\frac23$, we get by iteration
$$
\begin{aligned}
N(\tfrac R2)&\le2^{-j}N(r_j)+C\sum_{i=0}^{j-1}2^{-i}\bigl(\tau^{-in/p}\,R^{-n/p}J+K_R\bigr)\\
&\le2^{-j}N(\tfrac34R)+C\,\bigl(R^{-n/p}J+K_R\bigr),
\end{aligned}
$$
and $j\to\infty$ gives the claim.
:::

For $n\ge2$ the condition $q>n$ cannot be weakened to $q=n$, even for the Laplace operator ({prf:ref}`ex-weak-supremum-hypotheses`(2)).

## Decay of the oscillation

If a function in $H^1$ takes values above $l$ and values below $k<l$ on large parts of a ball, it has to pass from $k$ to $l$, and this costs some of the integral of the gradient. A jump is impossible.

:::{prf:lemma} De Giorgi's isoperimetric inequality
:label: lem-de-giorgi-isoperimetric

Let $B\subseteq\mathbb{R}^n$ be an open ball of radius $R$, let $v\in W^{1,1}(B)$, and let $k<l$ be real numbers. Then
$$
(l-k)\cdot|\{v\ge l\}|\cdot|\{v\le k\}|\le2^{n+1}R\,|B|\int_{\{k<v<l\}}|\nabla v|\,dx.
$$
:::

:::{prf:proof}
Let $w=\min((v-k)^+,l-k)$. By {prf:ref}`thm-piecewise-chain-rule` $w\in W^{1,1}(B)$, and $\nabla w$ is $\nabla v$ where $k<v<l$ and $0$ elsewhere. Let $w_B$ be the mean of $w$ over $B$. By {prf:ref}`thm-poincare-wirtinger-inequality`
$$
\int_B|w-w_B|\,dx\le2^{n+1}R\int_{\{k<v<l\}}|\nabla v|\,dx.
$$
As $w=0$ where $v\le k$, the left-hand side is at least $w_B\,|\{v\le k\}|$. As $w=l-k$ where $v\ge l$, we have $w_B\,|B|\ge(l-k)\,|\{v\ge l\}|$.
:::

:::{prf:proposition} Reduction of the supremum
:label: prop-reduction-of-supremum

Let $0<\theta\le1$ and $T\ge1$. There is a number $\delta\in(0,1)$ that depends only on $n$, $\theta$, and $T$ such that the following holds. Let $B_{2R}\subseteq\Omega$, let $k\le M$ be real numbers, and let $u\in H^1(\Omega)$ satisfy Caccioppoli's inequality above every level $l\ge k$ with constants $\mu$ and $\nu$ such that $1+\mu+\nu R^2\le T$. If
$$
u\le M\ \text{ almost everywhere on }B_{2R}\qquad\text{and}\qquad|\{x\in B_R:u(x)\le k\}|\ge\theta\,|B_R|,
$$
then $u\le M-\delta\,(M-k)$ almost everywhere on $B_{R/2}$.
:::

:::{prf:proof}
We can assume that $k<M$. For $j\ge0$ let $k_j=M-2^{-j}(M-k)$ and $w_j=(u-k_j)^+$, and let
$$
E_j=\{x\in B_R:u(x)\ge k_j\}\qquad\text{and}\qquad D_j=\{x\in B_R:k_j<u(x)<k_{j+1}\}.
$$
On $B_{2R}$ we have $w_j\le2^{-j}(M-k)$. So {eq}`eq-caccioppoli-levels-balls` for the radii $R$ and $2R$ gives
$$
\int_{B_R}|\nabla w_j|^2\,dx\le\Bigl(\frac{4\mu}{R^2}+\nu\Bigr)\int_{B_{2R}}w_j^2\,dx\le\frac{4T}{R^2}\,4^{-j}(M-k)^2\,|B_{2R}|.
$$
{prf:ref}`lem-de-giorgi-isoperimetric` for the levels $k_j<k_{j+1}$, whose difference is $2^{-j-1}(M-k)$, and the Cauchy–Schwarz inequality give
$$
\begin{aligned}
2^{-j-1}(M-k)\,|E_{j+1}|\,\theta\,|B_R|&\le2^{n+1}R\,|B_R|\int_{D_j}|\nabla w_j|\,dx\\
&\le2^{n+1}R\,|B_R|\,|D_j|^{1/2}\Bigl(\int_{B_R}|\nabla w_j|^2\,dx\Bigr)^{1/2},
\end{aligned}
$$
and hence $|E_{j+1}|^2\le C\theta^{-2}T\,|B_R|\,|D_j|$, where $C$ depends only on $n$. Let $N\ge1$. For $j<N$ we have $E_N\subseteq E_{j+1}$, and the sets $D_j$ are pairwise disjoint. We add the inequalities for $0\le j<N$ and get
$$
N\,|E_N|^2\le C\theta^{-2}T\,|B_R|^2,\qquad\text{so}\qquad\frac{|E_N|}{|B_R|}\le\frac{C\,T^{1/2}}{\theta\,N^{1/2}}.
$$
Now we apply {prf:ref}`thm-de-giorgi-local-boundedness` on $B_R$ at the level $k_N$. Almost everywhere on $B_{R/2}$
$$
u\le k_N+C\,T^{n/2}\,2^{-N}(M-k)\Bigl(\frac{|E_N|}{|B_R|}\Bigr)^{1/2}\le M-2^{-N}(M-k)\Bigl(1-\frac{C\,T^{n/2+1/4}}{\theta^{1/2}N^{1/4}}\Bigr).
$$
We choose $N$, depending only on $n$, $\theta$, and $T$, so large that the last bracket is at least $\frac12$. Then the claim holds with $\delta=2^{-N-1}$.
:::

:::{prf:theorem} Decay of the oscillation
:label: thm-oscillation-decay

Let $T\ge1$. There are numbers $\alpha\in(0,\frac12]$ and $C$ that depend only on $n$ and $T$ such that the following hold for all $u\in\mathrm{DG}(\Omega;\mu,\nu)$ and all balls $B_R\subseteq\Omega$ with $1+\mu+\nu R^2\le T$.

1. If $u$ is essentially bounded on $B_R$, then $\operatorname{osc}_{B_r}u\le2\,\bigl(\frac rR\bigr)^\alpha\operatorname{osc}_{B_R}u$ for $0<r\le R$.
1. For $0<r\le\frac R2$ we have
   $$
   \operatorname{osc}_{B_r}u\le C\,\Bigl(\frac rR\Bigr)^\alpha\Bigl(\frac1{|B_R|}\int_{B_R}u^2\,dx\Bigr)^{1/2}.
   $$

:::

:::{prf:proof}
(1) Let $\delta$ be the number of {prf:ref}`prop-reduction-of-supremum` for $\theta=\frac12$, and define $\alpha$ by $4^{-\alpha}=1-\frac\delta2$. Then $0<\alpha\le\frac12$. Let $0<\varrho\le\frac R2$, let $m$ and $M$ be the essential infimum and the essential supremum of $u$ on $B_{2\varrho}$, and let $k=\frac12(m+M)$. At least one of the
sets $\{u\le k\}$ and $\{u\ge k\}$ fills at least half of $B_\varrho$. In the first case the proposition gives $u\le M-\frac\delta2(M-m)$ on $B_{\varrho/2}$. In the second case the proposition for $-u$, with the numbers $-k\le-m$, gives $u\ge m+\frac\delta2(M-m)$ on $B_{\varrho/2}$. So in both cases
$$
\operatorname{osc}_{B_{\varrho/2}}u\le\bigl(1-\tfrac\delta2\bigr)\operatorname{osc}_{B_{2\varrho}}u=4^{-\alpha}\operatorname{osc}_{B_{2\varrho}}u.
$$
By induction $\operatorname{osc}_{B_{4^{-j}R}}u\le4^{-\alpha j}\operatorname{osc}_{B_R}u$ for all $j\ge0$. If $4^{-j-1}R<r\le4^{-j}R$, then $4^{-\alpha j}\le(4r/R)^\alpha\le2\,(r/R)^\alpha$.

(2) By {prf:ref}`thm-de-giorgi-local-boundedness` with $k=0$, for $u$ and $-u$, almost everywhere on $B_{R/2}$ the number $|u|$ is at most $C$ times the square root of the mean of $u^2$ over $B_R$. We apply (1) to the ball $B_{R/2}$.
:::

## De Giorgi's theorem

:::{prf:theorem} De Giorgi's theorem
:label: thm-de-giorgi

1. Every $u\in\mathrm{DG}(\Omega;\mu,\nu)$ is equal almost everywhere to a continuous function on $\Omega$, which we denote by $u$ too. There are numbers $\alpha\in(0,\frac12]$ and $C$ that depend only on $n$ and $\mu$ such that the following holds. Let $K\subseteq\Omega$ be a set and $R>0$ a number with $B_R(x)\subseteq\Omega$ for all $x\in K$ and with $\nu R^2\le1$. Then for all $x,y\in K$
   $$
   |u(x)|\le C\,R^{-n/2}\,\|u\|_2\qquad\text{and}\qquad|u(x)-u(y)|\le C\,R^{-\alpha-n/2}\,\|u\|_2\,|x-y|^\alpha.
   $$
   In particular $u$ is $\alpha$-Hölder on every compact subset of $\Omega$.
1. Let $c=0$. Then (1) holds for all weak solutions $u\in H^1(\Omega)$ of $Lu=0$ in $\Omega$ with numbers $\alpha$ and $C$ that depend only on $n$ and $\Lambda/\lambda$, and with the condition $\beta R\le\lambda$ in place of $\nu R^2\le1$.

:::

:::{prf:proof}
(1) Let $T=2+\mu$, and let $\alpha$ be the number of {prf:ref}`thm-oscillation-decay`. Let $x\in\Omega$ and $R>0$ be such that $B_R(x)\subseteq\Omega$ and $\nu R^2\le1$, and let $N=R^{-n/2}\|u\|_2$. By {prf:ref}`thm-oscillation-decay`(2) and {prf:ref}`thm-de-giorgi-local-boundedness`

$$
\begin{aligned}
\operatorname{osc}_{B_r(x)}u&\le C\,\Bigl(\frac rR\Bigr)^\alpha N&&\text{for }0<r\le\frac R2,\\
|u|&\le CN&&\text{almost everywhere on }B_{R/2}(x).
\end{aligned}
$$ (eq-interior-oscillation-power)

There are countably many balls with rational centres and radii whose closures lie in $\Omega$. So there is a null set $Z\subseteq\Omega$ such that for each such ball $B'$ the values of $u$ on $B'\setminus Z$ lie between the essential infimum and the essential supremum of $u$ on $B'$. Any two points $y,z\in B_r(x)$ lie in such a ball $B'\subseteq B_r(x)$, if $r<R$. So

$$
|u(y)-u(z)|\le\operatorname{osc}_{B_r(x)}u\qquad\text{for all }y,z\in B_r(x)\setminus Z.
$$ (eq-oscillation-off-null-set)

By {eq}`eq-interior-oscillation-power` the right-hand side tends to $0$ for $r\to0$. So the restriction of $u$ to the dense subset $\Omega\setminus Z$ of $\Omega$ has a limit at every point of $\Omega$. These limits define a continuous function on $\Omega$ that is equal to $u$ on $\Omega\setminus Z$, and {eq}`eq-oscillation-off-null-set` holds for this function and all $y,z\in B_r(x)$.

Let $x,y\in K$. The first inequality follows from {eq}`eq-interior-oscillation-power`. For the second let $\varrho=|x-y|>0$. If $\varrho<\frac R4$, then {eq}`eq-oscillation-off-null-set` and {eq}`eq-interior-oscillation-power` for $r=2\varrho$ give $|u(x)-u(y)|\le C(2\varrho/R)^\alpha N$. If $\varrho\ge\frac R4$, then $|u(x)-u(y)|\le2CN\le2C(4\varrho/R)^\alpha N$. A compact set $K\subseteq\Omega$ has a positive distance from the complement of $\Omega$, so there is a suitable $R$.

(2) By {prf:ref}`prop-weak-subsolutions-de-giorgi`(1) the function $u$ belongs to $\mathrm{DG}(\Omega;\mu,\nu)$ with $\mu=8\Lambda^2/\lambda^2$ and $\nu=2\beta^2/\lambda^2$. If $\beta R\le\lambda$, then $\nu R^2\le2$, and we use the proof of (1) with $T=3+\mu$.
:::

For equations with a right-hand side one compares the solution on a ball with a solution of the equation without right-hand side.

:::{prf:theorem} Equations with a right-hand side
:label: thm-holder-right-hand-side

Let $q>\max(n,2)$. There are numbers $\alpha\in(0,1)$ and $C$ that depend only on $n$, $q$, and $\Lambda/\lambda$ such that the following holds. Let $B_R\subseteq\Omega$ be a ball with $\beta R\le\lambda$ and $\gamma R^2\le\lambda$, let $f\in L^{q/2}(B_R)$ and $F\in L^q(B_R;\mathbb{R}^n)$, let $K_R$ be the number in {prf:ref}`thm-weak-subsolution-local-bound`, and let $u\in H^1(B_R)$ be a weak solution of $Lu=f+\operatorname{div}F$
in $B_R$. Then for $0<r\le\frac R2$
$$
\operatorname{osc}_{B_r}u\le C\,\Bigl(\frac rR\Bigr)^\alpha\Bigl(\Bigl(\frac1{|B_R|}\int_{B_R}u^2\,dx\Bigr)^{1/2}+K_R\Bigr).
$$
So if $|\Omega|<\infty$, $f\in L^{q/2}(\Omega)$, and $F\in L^q(\Omega;\mathbb{R}^n)$, then every weak solution $u\in H^1(\Omega)$ of $Lu=f+\operatorname{div}F$ in $\Omega$ is equal almost everywhere to a continuous function that is $\alpha$-Hölder on every compact subset of $\Omega$.
:::

:::{prf:proof}
*The case $c=0$.* Let $\alpha_0$ be the number of {prf:ref}`thm-oscillation-decay` for $T=3+8\Lambda^2/\lambda^2$, and let $\alpha=\frac12\min(\alpha_0,1-\frac nq)$. For $0<\varrho<R$ let $K_\varrho$ be the number that belongs to $B_\varrho$, and let $w\in H^1_0(B_\varrho)$ be the weak solution of $Lw=f+\operatorname{div}F$ in $B_\varrho$
({prf:ref}`thm-dirichlet-problem-nonnegative`). By {prf:ref}`thm-weak-supremum-bound`(2) $|w|\le CK_\varrho$. The function $u-w$ is a weak solution of $L(u-w)=0$ in $B_\varrho$, and it is bounded, because $u$ is bounded on $B_\varrho$ by {prf:ref}`thm-weak-subsolution-local-bound`(2) and a covering of $B_\varrho$ by finitely many
balls. So by {prf:ref}`prop-weak-subsolutions-de-giorgi`(1) and {prf:ref}`thm-oscillation-decay`(1), for $0<r\le\varrho$,
$$
\operatorname{osc}_{B_r}u\le2\,\Bigl(\frac r\varrho\Bigr)^{\alpha_0}\operatorname{osc}_{B_\varrho}(u-w)+2CK_\varrho\le2\,\Bigl(\frac r\varrho\Bigr)^{\alpha_0}\operatorname{osc}_{B_\varrho}u+CK_\varrho.
$$
We choose $\tau\in(0,1)$ with $2\tau^{\alpha_0}\le\tau^\alpha$. As $2-\frac{2n}q\ge1-\frac nq\ge2\alpha$, we have $K_{\tau^j\varrho}\le\tau^{2\alpha j}K_\varrho$ for $j\ge0$. So with $\varrho=\frac R2$ and $\Phi_j=\operatorname{osc}_{B_{\tau^jR/2}}u$ we get $\Phi_{j+1}\le\tau^\alpha\Phi_j+C\tau^{2\alpha j}K_R$, and by induction
$$
\Phi_j\le\tau^{\alpha j}\Phi_0+C\sum_{i=0}^{j-1}\tau^{\alpha(j-1-i)}\,\tau^{2\alpha i}K_R\le\tau^{\alpha j}\Bigl(\Phi_0+C\,\tau^{-\alpha}K_R\sum_{i=0}^\infty\tau^{\alpha i}\Bigr).
$$
The number $\Phi_0$ is at most twice the essential supremum of $|u|$ on $B_{R/2}$, which is bounded by {prf:ref}`thm-weak-subsolution-local-bound`(2). For $r\le\frac R2$ we choose $j$ with $\tau^{j+1}\frac R2<r\le\tau^j\frac R2$, and the inequality follows.

*The general case.* Let $S$ be the sum in the last bracket of the inequality that we want to prove. By {prf:ref}`thm-weak-subsolution-local-bound`(2) $|u|\le CS$ on $B_{R/2}$, and $u$ is a weak solution of the equation $-\operatorname{div}(A\nabla u)+b\cdot\nabla u=(f-cu)+\operatorname{div}F$ in $B_{R/2}$. The number that belongs to this equation and to $B_{R/2}$ is at most
$$
K_R+C\,\lambda^{-1}R^{2-2n/q}\,\gamma\,S\,|B_{R/2}|^{2/q}\le K_R+C\,\lambda^{-1}\gamma R^2S\le CS.
$$
So the case $c=0$ for the ball $B_{R/2}$ gives the inequality for $r\le\frac R4$, and for $\frac R4<r\le\frac R2$ it follows from $|u|\le CS$. The last sentence of the theorem follows from the inequality as in the proof of {prf:ref}`thm-de-giorgi`.
:::

## The constant and the exponent

:::{prf:example} The power of the distance
:label: ex-holder-scaling

In {prf:ref}`thm-de-giorgi` the power $R^{-\alpha-n/2}$ of the distance to the boundary cannot be replaced by another one. Let $\alpha\ge0$ and $\kappa\in\mathbb{R}$, and suppose that there is a constant $C$ such that for all $r>0$ every harmonic function $u\in H^1(B_r(0))$ satisfies
$$
|u(x)-u(y)|\le C\,r^{-\kappa}\,\|u\|_2\,|x-y|^\alpha\qquad\text{for all }x,y\in\overline B_{r/2}(0).
$$
For the function $u(x)=x_1$ we have $\|u\|_2=C'r^{1+n/2}$ with $C'>0$. With $x=\frac r2e_1$ and $y=-\frac r2e_1$ we get $r\le CC'\,r^{1+n/2+\alpha-\kappa}$ for all $r>0$, and so $\kappa=\alpha+\frac n2$. In particular, the constant in the estimate on a compact set $K$ depends on the distance of $K$ from the boundary of $\Omega$, and not only on $\|u\|_2$.
:::

:::{prf:proposition} Bound for the exponent
:label: prop-holder-exponent-bound

Let $n\ge2$ and $0<\lambda\le\Lambda$, and let $B$ be the open unit ball of $\mathbb{R}^n$. Let $\alpha>0$ be such that for every map $A$ from $B$ to the symmetric matrices that is uniformly elliptic with the constants $\lambda$ and $\Lambda$, every weak solution $u\in H^1(B)$ of $-\operatorname{div}(A\nabla u)=0$ in $B$ is equal almost everywhere to a function that is $\alpha$-Hölder on a neighbourhood of $0$. Then
$$
\alpha\,(\alpha+n-2)\le(n-1)\,\frac\lambda\Lambda.
$$
In particular $\alpha\le\sqrt{(n-1)\lambda/\Lambda}$. So the exponent in {prf:ref}`thm-de-giorgi` tends to $0$ when $\Lambda/\lambda$ tends to $\infty$.
:::

:::{prf:proof}
Let $s>0$ be the number with $s(s+n-2)=(n-1)\lambda/\Lambda$. Then $s\le1$. For $x\ne0$ let $A(x)$ be the symmetric matrix that has the eigenvalue $\Lambda$ for the vector $x$ and the eigenvalue $\lambda$ on the vectors orthogonal to $x$. It is uniformly elliptic with the constants $\lambda$ and $\Lambda$. Let $u(x)=|x|^{s-1}x_1$ and $u(0)=0$. For $x\ne0$ the function $u$ is homogeneous of
degree $s$, so $x\cdot\nabla u=su$, and
$$
A\nabla u=\lambda\nabla u+(\Lambda-\lambda)\,s\,|x|^{-2}u\,x.
$$
We have $\Delta u=(s-1)(s+n-1)\,|x|^{-2}u$ and $\operatorname{div}(|x|^{-2}u\,x)=(s+n-2)\,|x|^{-2}u$. As $(s-1)(s+n-1)=s(s+n-2)-(n-1)$, it follows that
$$
\operatorname{div}(A\nabla u)=\bigl(\Lambda\,s(s+n-2)-\lambda\,(n-1)\bigr)\,|x|^{-2}u=0\qquad\text{for }x\ne0.
$$
Here $|\nabla u|\le C|x|^{s-1}$, and this function is square integrable on $B$, because $2s-2+n>0$. Let $\varphi$ be a test function on $B$. If we integrate by parts outside the ball $B_\varepsilon(0)$, the integrals over its boundary are at most $C\varepsilon^{n-1+s}$ for $\int u\,\partial_i\varphi\,dx$ and $C\varepsilon^{n-1}\varepsilon^{s-1}$ for $\int A\nabla u\cdot\nabla\varphi\,dx$, and both numbers tend to
$0$ for $\varepsilon\to0$ (compare {prf:ref}`ex-weak-derivatives`(3)). So $u\in H^1(B)$ is a weak solution of $-\operatorname{div}(A\nabla u)=0$ in $B$. Now $u(te_1)-u(0)=t^s$ for $0<t<1$. If $u$ is $\alpha$-Hölder near $0$, then $t^s\le Ct^\alpha$ for small $t$, so $\alpha\le s$, and $\alpha(\alpha+n-2)\le s(s+n-2)$.
:::

:::{prf:example} One variable
:label: ex-holder-one-variable

Let $n=1$, let $I$ be a bounded open interval, let $a$ be a measurable function on $I$ with $\lambda\le a\le\Lambda$, and let $F\in L^q(I)$ with $2\le q\le\infty$. If $u\in H^1(I)$ is a weak solution of $-(au')'=F'$ in $I$, then $au'+F$ has the weak derivative $0$, so it is equal to a constant $k$ ({prf:ref}`cor-zero-weak-gradient`), and $u'=(k-F)/a$ belongs to $L^q(I)$. By {prf:ref}`thm-sobolev-one-variable`(2)
$u$ is Hölder continuous up to the ends of $I$ with the exponent $1-\frac1q$. For $F=0$ it is Lipschitz continuous, for all measurable coefficients $a$. For $a=1$ every function $u\in W^{1,q}(I)$ is a weak solution of $-u''=F'$ with $F=-u'$, and so the exponent $1-\frac1q$ cannot be raised.
:::

% history

Around 1955 one knew how to find minima of multiple integrals among functions with square
integrable first derivatives, and one knew that for an analytic integrand a minimum is analytic if
its first derivatives are continuous. In between there was a gap, except for functions of two
variables and some special cases. De Giorgi closed it in a paper of 1957, whose main theorem was
presented at a congress in Pavia in October 1955 {cite:p}`DeGiorgi1957`. The derivatives of a
minimum satisfy a linear equation in divergence form with bounded measurable coefficients, so
everything depends on the Hölder continuity of the weak solutions of such equations. De Giorgi
introduced the class of the functions that satisfy Caccioppoli's inequality for all truncations,
and proved that the functions in this class are Hölder continuous.

Nash found the same result independently in 1958, by another method {cite:p}`Nash1958`. The main
theorem of this paper is an estimate for parabolic equations, which rests on bounds for
fundamental solutions, and the estimate for elliptic equations follows from it. Nash recalled that
for equations in two variables the estimate had been proved by Morrey in 1938.

Stampacchia extended the theory to equations with terms of lower order and with a right-hand side,
with integrability conditions on the coefficients {cite:p}`Stampacchia1965`, and Trudinger to
equations that are not uniformly elliptic {cite:p}`Trudinger1973`. Gilbarg and Trudinger derive
the theorem from a weak Harnack inequality, whose proof uses Moser's method of iteration
{cite:p}`GilbargTrudinger2001` (compare {prf:ref}`thm-weak-harnack-inequality`).

In 1963 Meyers gave the example of {prf:ref}`prop-holder-exponent-bound` in the plane, to show
that the gradient of a weak solution need not be integrable to a high power {cite:p}`Meyers1963`.
In the plane its exponent is $\sqrt{\lambda/\Lambda}$. Piccinini and Spagnolo proved in 1972 that
for symmetric coefficients all weak solutions in the plane are Hölder continuous with this
exponent, and they extended the example to higher dimensions {cite:p}`PiccininiSpagnolo1972`.

% formalisation-note

The results are formalised in Tau Ceti, in the folder `TauCeti/Analysis/PDE` (by the Tau Ceti contributors). Its subfolder `Caccioppoli` has Caccioppoli's inequality for truncations. In the subfolder `Regularity` are local boundedness (`LocalBoundedness`), the decay of the level sets and of the oscillation (`LevelSetDecay.lean` and `Oscillation.lean`), De Giorgi's theorem (`HolderContinuity.lean`), equations with a right-hand side (`Inhomogeneous.lean` and `LowerOrder.lean`), and the examples (`HolderContinuity/Scaling.lean`, `DeGiorgiExponent.lean`, and `Interval.lean`). There the Hölder continuous function is the limit of the means of the solution over small balls.
