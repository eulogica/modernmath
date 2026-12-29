(sec-parabolic-maximum-principle)=
# Maximum principles for parabolic equations

A solution of the heat equation on a cylinder $\Omega\times(0,T]$ takes its maximum at the initial time or on the lateral boundary $\partial\Omega\times(0,T]$. Similar statements hold for all parabolic equations of second order. If $\Omega$ is connected and the maximum is also taken at a point inside, then the solution is constant at all earlier times. These principles give comparison and uniqueness theorems for initial and boundary value problems, bounds for solutions, and the positivity of solutions with non-negative data. They extend to semilinear equations, and to the whole space for solutions that grow at most like $e^{A|x|^2}$. For positive solutions of the heat equation on $\mathbb{R}^n$ there is a sharp pointwise inequality for the derivatives of the logarithm. It gives Harnack's inequality, which bounds the value at a point by the value at any other point at a later time.

This page contains:

* parabolic operators and the parabolic boundary ({prf:ref}`def-parabolic-boundary`), the weak maximum principle ({prf:ref}`thm-parabolic-weak-maximum-principle`), and comparison, uniqueness, and bounds ({prf:ref}`cor-parabolic-comparison`);
* the strong maximum principle ({prf:ref}`thm-parabolic-strong-maximum-principle`), positivity ({prf:ref}`cor-parabolic-positivity`), and the behaviour at a boundary point ({prf:ref}`lem-parabolic-boundary-point`);
* comparison for semilinear equations ({prf:ref}`thm-semilinear-parabolic-comparison`);
* uniqueness on the whole space for solutions of Gaussian growth ({prf:ref}`thm-heat-equation-growth-uniqueness`) and for non-negative solutions ({prf:ref}`thm-nonnegative-heat-solutions`);
* a bound for the gradient ({prf:ref}`prop-heat-gradient-estimate`), the differential Harnack inequality ({prf:ref}`thm-differential-harnack`), and Harnack's inequality ({prf:ref}`cor-parabolic-harnack`);
* examples for the hypotheses ({prf:ref}`ex-parabolic-maximum-principle-hypotheses`).

**Conventions.** Throughout, $n\ge1$, $\Omega\subseteq\mathbb{R}^n$ is an open set that is not empty, and functions are real-valued. The gradient $\nabla$ and the Laplacian $\Delta$ refer to the variable $x\in\mathbb{R}^n$. For $u\in\mathbb{R}$ we write $u^+=\max(u,0)$ and $u^-=\max(-u,0)$. Classical solutions of the heat equation, the sets $C^{2,1}(D)$, and the heat kernel $h_t$ are those of {prf:ref}`def-heat-equation-solution` and {prf:ref}`def-heat-kernel`. The corresponding theory for elliptic equations is on [](#sec-classical-maximum-principles).

## The weak maximum principle

:::{prf:definition} Parabolic operator, parabolic boundary
:label: def-parabolic-boundary

Let $0<T<\infty$. The *parabolic cylinder* over $\Omega$ is the set $\Omega_T=\Omega\times(0,T]$. Its *parabolic boundary* is
$$
\partial_p\Omega_T=\bigl(\overline\Omega\times\{0\}\bigr)\cup\bigl(\partial\Omega\times(0,T]\bigr).
$$
The set $C^{2,1}(\Omega_T)$ consists of the continuous functions $u$ on $\Omega_T$ whose derivatives $\partial_iu$, $\partial_i\partial_ju$, and $\partial_tu$ exist and are continuous on $\Omega_T$, where $\partial_tu$ at the time $T$ is the derivative from the left.

Let $a_{ij}=a_{ji}$, $b_i$, and $c$ be functions on $\Omega_T$ for $1\le i,j\le n$. The operator
$$
Pu=\partial_tu-\sum_{i,j=1}^na_{ij}\,\partial_i\partial_ju+\sum_{i=1}^nb_i\,\partial_iu+cu
$$
is *parabolic* if the matrix $A(x,t)=(a_{ij}(x,t))$ is positive semidefinite for every $(x,t)\in\Omega_T$. It is *locally uniformly parabolic* if every point of $\Omega_T$ has a neighbourhood $N$ such that the coefficients are bounded on $N\cap\Omega_T$, and such that $A(x,t)\xi\cdot\xi\ge\lambda|\xi|^2$ for all $(x,t)\in N\cap\Omega_T$ and $\xi\in\mathbb{R}^n$, with a constant $\lambda>0$.
:::

The coefficients need not be continuous. The heat operator $\partial_t-\Delta$ is the case $A=I$, $b=0$, $c=0$. The points of $\Omega\times\{T\}$ do not belong to the parabolic boundary.

:::{prf:theorem} Weak maximum principle
:label: thm-parabolic-weak-maximum-principle

Let $\Omega$ be bounded, let $P$ be a parabolic operator on $\Omega_T$, and let $u\in C^{2,1}(\Omega_T)$ be continuous on $\overline\Omega\times[0,T]$ with $Pu\le0$ in $\Omega_T$.

1. If $c=0$, then $\displaystyle\max_{\overline\Omega\times[0,T]}u=\max_{\partial_p\Omega_T}u$.
1. If $c\ge0$, then $\displaystyle\max_{\overline\Omega\times[0,T]}u\le\max_{\partial_p\Omega_T}u^+$.
1. If $c\ge-c_0$ with a constant $c_0\ge0$, then $u(x,t)\le e^{c_0t}\,\max_{\partial_p\Omega_T}u^+$ for all $(x,t)\in\Omega_T$. In particular $u\le0$ if $u\le0$ on $\partial_p\Omega_T$.

:::

:::{prf:proof}
(1), (2) Let $m$ be the maximum of $u$ over $\partial_p\Omega_T$ in (1), and the maximum of $u^+$ in (2). Suppose that $u(x_1,t_1)>m$ for some $(x_1,t_1)\in\Omega_T$. Let $\varepsilon>0$ be so small that the function $v(x,t)=u(x,t)-m-\varepsilon t$ is positive at $(x_1,t_1)$. As $v\le0$ on $\partial_p\Omega_T$, the function $v$ attains its maximum over $\overline\Omega\times[0,T]$ at a point $(x_2,t_2)\in\Omega_T$. At this point $\nabla v=0$, $\sum_{i,j}a_{ij}\,\partial_i\partial_jv\le0$ ({prf:ref}`lem-second-derivatives-maximum`), and $\partial_tv\ge0$, because $v(x_2,t)\le v(x_2,t_2)$ for $t<t_2$. So $\partial_tu\ge\varepsilon$. In (2) we have $u>m\ge0$ at the point, and so $cu\ge0$. Hence $Pu\ge\varepsilon>0$ at $(x_2,t_2)$, a contradiction.

(3) Let $w=e^{-c_0t}u$. Then $\partial_tw-\sum a_{ij}\,\partial_i\partial_jw+\sum b_i\,\partial_iw+(c+c_0)w=e^{-c_0t}\,Pu\le0$. By (2) we get $w\le\max_{\partial_p\Omega_T}w^+\le\max_{\partial_p\Omega_T}u^+$.
:::

:::{prf:corollary} Comparison, uniqueness, and bounds
:label: cor-parabolic-comparison

Let $\Omega$ be bounded, and let $P$ be a parabolic operator on $\Omega_T$ with $c\ge-c_0$ for a constant $c_0\ge0$. Let $u,v\in C^{2,1}(\Omega_T)$ be continuous on $\overline\Omega\times[0,T]$.

1. If $Pu\le Pv$ in $\Omega_T$ and $u\le v$ on $\partial_p\Omega_T$, then $u\le v$.
1. If $Pu=Pv$ in $\Omega_T$ and $u=v$ on $\partial_p\Omega_T$, then $u=v$.
1. If $|Pu|\le F$ in $\Omega_T$ and $|u|\le G$ on $\partial_p\Omega_T$ with constants $F$ and $G$, then
   $$
   |u(x,t)|\le e^{c_0t}\,(G+tF)\qquad\text{for all }(x,t)\in\Omega_T.
   $$

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-parabolic-weak-maximum-principle`(3) for $u-v$. It implies (2).

(3) Let $v(x,t)=e^{c_0t}\,(G+tF)$. Then $Pv=(c_0+c)v+e^{c_0t}F\ge F\ge\pm Pu$ and $v\ge G\ge\pm u$ on $\partial_p\Omega_T$. So $\pm u\le v$ by (1).
:::

## The strong maximum principle

:::{prf:theorem} Strong maximum principle
:label: thm-parabolic-strong-maximum-principle

Let $\Omega$ be connected, and let $P$ be locally uniformly parabolic on $\Omega_T$. Let $u\in C^{2,1}(\Omega_T)$ satisfy $Pu\le0$ and $u\le m$ in $\Omega_T$, and let $u(x_0,t_0)=m$ for some $(x_0,t_0)\in\Omega_T$. Suppose that $c=0$, or that $c\ge0$ and $m\ge0$, or that $m=0$. Then $u=m$ on $\Omega\times(0,t_0]$.
:::

:::{prf:proof}
Let $v=m-u\ge0$, and let $P'$ be the operator with $c^+$ in the place of $c$. We have $P'v\ge0$: if $c=0$, then $P'v=-Pu$; if $c\ge0$ and $m\ge0$, then $P'v=cm-Pu$; if $m=0$, then $P'v=-Pu+c^-v$.

*Claim.* Let $v(x_1,t_1)>0$ and $0<t_1<t_2\le T$, and let the segment from $x_1$ to $x_2$ be contained in $\Omega$. Then $v(x_2,t_2)>0$.

For the proof let $\xi(t)=x_1+\frac{t-t_1}{t_2-t_1}(x_2-x_1)$. We choose $r>0$ such that all points at a distance at most $r$ from the segment belong to $\Omega$, and such that $v(x,t_1)\ge\kappa r^4$ for $|x-x_1|\le r$, where $\kappa=v(x_1,t_1)/(2r^4)$. The set $K$ of the points $(x,t)$ with $t_1\le t\le t_2$ and $|x-\xi(t)|\le r$ is a compact subset of $\Omega_T$. So there is a constant $\lambda>0$ with $A\eta\cdot\eta\ge\lambda|\eta|^2$ on $K$ for all $\eta\in\mathbb{R}^n$, and the coefficients are bounded on $K$. For $\alpha>0$ let
$$
w(x,t)=\kappa\,e^{-\alpha(t-t_1)}\,q^2,\qquad q=r^2-|y|^2,\qquad y=x-\xi(t).
$$
On $K$ we have $0\le q\le r^2$ and, with $\xi'=(x_2-x_1)/(t_2-t_1)$,
$$
P'w=\kappa\,e^{-\alpha(t-t_1)}\Bigl(-\alpha q^2+4q\,y\cdot\xi'-8\,Ay\cdot y+4q\operatorname{tr}A-4q\,b\cdot y+c^+q^2\Bigr).
$$
Since $Ay\cdot y\ge\lambda|y|^2=\lambda(r^2-q)$, the expression in brackets is at most $-\alpha q^2+C_1q-8\lambda r^2$ with a constant $C_1$ that does not depend on $\alpha$. For $\alpha\ge C_1^2/(32\lambda r^2)$ this is at most $0$ for all $q$. We fix such an $\alpha$. In the coordinates $(y,t)$ the set $K$ is the closure of a cylinder over the ball $B(0,r)$, with the initial time $t_1$, and $P'$ becomes a parabolic operator with $b-\xi'$ in the place of $b$ and the same coefficient $c^+\ge0$ of order zero. We have $P'(w-v)\le0$. For $t=t_1$ we have $w\le\kappa r^4\le v$, and for $|y|=r$ we have $w=0\le v$. So $w\le v$ on $K$ by {prf:ref}`thm-parabolic-weak-maximum-principle`(2), and $v(x_2,t_2)\ge\kappa\,e^{-\alpha(t_2-t_1)}r^4>0$. This proves the claim.

Now let $x\in\Omega$ and $0<t<t_0$. The connected open set $\Omega$ contains a path from $x$ to $x_0$ that consists of finitely many segments. If $v(x,t)>0$, we apply the claim to the segments one after the other, with an increasing sequence of times between $t$ and $t_0$, and get $v(x_0,t_0)>0$. This is a contradiction. So $v=0$ on $\Omega\times(0,t_0)$, and on $\Omega\times(0,t_0]$ by continuity.
:::

:::{prf:corollary} Positivity
:label: cor-parabolic-positivity

Let $\Omega$ be bounded and connected, and let $P$ be locally uniformly parabolic on $\Omega_T$ with $c\ge-c_0$ for a constant $c_0$. Let $u\in C^{2,1}(\Omega_T)$ be continuous on $\overline\Omega\times[0,T]$ with $Pu\ge0$ in $\Omega_T$ and $u\ge0$ on $\partial_p\Omega_T$. Then $u\ge0$, and there is $t_0\in[0,T]$ with $u=0$ on $\Omega\times[0,t_0]$ and $u>0$ on $\Omega\times(t_0,T]$, or $u>0$ on $\Omega_T$. In particular $u>0$ on $\Omega_T$ if $u(x,0)>0$ for some $x\in\Omega$.
:::

:::{prf:proof}
We have $u\ge0$ by {prf:ref}`cor-parabolic-comparison`(1). Let $u$ have a zero in $\Omega_T$, and let $t_0$ be the supremum of the numbers $t$ for which there is $x\in\Omega$ with $u(x,t)=0$. If $u(x,t)=0$, then {prf:ref}`thm-parabolic-strong-maximum-principle` for $-u$ and $m=0$ shows that $u=0$ on $\Omega\times(0,t]$. So $u=0$ on $\Omega\times(0,t_0)$, and by continuity on $\Omega\times[0,t_0]$. By the choice of $t_0$ we have $u>0$ on $\Omega\times(t_0,T]$. If $u(x,0)>0$ for some $x\in\Omega$, this case is impossible.
:::

:::{prf:lemma} Behaviour at a boundary point
:label: lem-parabolic-boundary-point

Let $B$ be an open ball in $\mathbb{R}^n$ with the centre $y_0$, let $z\in\partial B$ and $0<t_0\le T$, and let $P$ be an operator on $B_T$ with bounded coefficients and $A(x,t)\xi\cdot\xi\ge\lambda|\xi|^2$ for all $\xi\in\mathbb{R}^n$, where $\lambda>0$. Let $u\in C^{2,1}(B\times(0,t_0])$ satisfy $Pu\le0$ and $u<m$, and let $u$ become continuous at $(z,t_0)$ if one sets $u(z,t_0)=m$. Suppose that $c=0$, or that $c\ge0$ and $m\ge0$, or that $m=0$. Then
$$
\liminf_{s\to0+}\frac{m-u(z+se,t_0)}s>0\qquad\text{for every }e\in\mathbb{R}^n\text{ with }e\cdot(y_0-z)>0.
$$
In particular, if $u$ has a derivative at $(z,t_0)$ in the direction of the outward normal of $B$, then this derivative is positive.
:::

:::{prf:proof}
We replace $B$ by a smaller ball that touches $\partial B$ from inside at $z$, and which we denote by $B$ again. So we may assume that $u$ is defined and less than $m$ at the points of $(\overline B\setminus\{z\})\times(0,t_0]$. Let $r$ be the radius of $B$, and write $y=x-y_0$. As in the proof of {prf:ref}`thm-parabolic-strong-maximum-principle`, the function $v=m-u$ is positive and satisfies $P'v\ge0$, where $P'$ has the coefficient $c^+$ in the place of $c$. We choose $\beta>0$ with $r^2/\beta<t_0$, and let $N$ be the set of the points $(x,t)$ with
$$
t\le t_0,\qquad|y|>\frac r2,\qquad|y|^2+\beta(t_0-t)<r^2.
$$
For $\alpha>0$ let $g(x,t)=e^{-\alpha(|y|^2+\beta(t_0-t))}-e^{-\alpha r^2}$. On $N$ we have $0<g\le1$ and
$$
P'g\le e^{-\alpha(|y|^2+\beta(t_0-t))}\,\bigl(\alpha\beta-4\alpha^2Ay\cdot y+2\alpha\operatorname{tr}A-2\alpha\,b\cdot y+c^+\bigr).
$$
Since $4Ay\cdot y\ge\lambda r^2$ and the coefficients are bounded, we can fix $\alpha$ so large that $P'g<0$ on $N$. The closure of $N$ is compact and contained in $\overline B\times(0,t_0]$. The part of it with $|y|=\frac r2$ is a compact subset of $B\times(0,t_0]$, so $v\ge\kappa$ on it for some $\kappa>0$, and $v-\kappa g\ge0$ there. On the part with $|y|^2+\beta(t_0-t)=r^2$ we have $g=0$ and $v-\kappa g=v\ge0$, where $v(z,t_0)=0$.

We claim that $v\ge\kappa g$ on $N$. Otherwise the continuous function $v-\kappa g$ on the closure of $N$ has a negative minimum, and it is attained at a point of $N$. At this point $\nabla(v-\kappa g)=0$, $\sum a_{ij}\,\partial_i\partial_j(v-\kappa g)\ge0$, $\partial_t(v-\kappa g)\le0$, and $c^+(v-\kappa g)\le0$. So $P'(v-\kappa g)\le0$. But $P'(v-\kappa g)\ge-\kappa P'g>0$, a contradiction.

For small $s>0$ the point $x=z+se$ satisfies $|x-y_0|^2=r^2-2s\,e\cdot(y_0-z)+s^2|e|^2$, so $(x,t_0)\in N$. Hence $m-u(x,t_0)\ge\kappa g(x,t_0)=\kappa e^{-\alpha r^2}\bigl(e^{\alpha(2s\,e\cdot(y_0-z)-s^2|e|^2)}-1\bigr)$, and the quotient of this and $s$ has the limit $2\kappa\alpha e^{-\alpha r^2}\,e\cdot(y_0-z)>0$.
:::

:::{prf:theorem} Comparison for semilinear equations
:label: thm-semilinear-parabolic-comparison

Let $\Omega$ be bounded, and let $P$ be a parabolic operator on $\Omega_T$ with $c=0$. Let $F\colon\Omega_T\times\mathbb{R}\to\mathbb{R}$ be a function such that for every $K>0$ there is a constant $\Lambda$ with
$$
|F(x,t,s)-F(x,t,s')|\le\Lambda\,|s-s'|\qquad\text{for }(x,t)\in\Omega_T\text{ and }|s|,|s'|\le K.
$$
Let $u,v\in C^{2,1}(\Omega_T)$ be continuous on $\overline\Omega\times[0,T]$ with
$$
Pu-F(x,t,u)\le Pv-F(x,t,v)\ \text{ in }\Omega_T,\qquad u\le v\ \text{ on }\partial_p\Omega_T.
$$
Then $u\le v$. If moreover $\Omega$ is connected, $P$ is locally uniformly parabolic, and $u(x,0)<v(x,0)$ for some $x\in\Omega$, then $u<v$ on $\Omega_T$.
:::

:::{prf:proof}
Let $w=v-u$, and let $c(x,t)=-\frac{F(x,t,v)-F(x,t,u)}{v-u}$ where $u\ne v$, and $c(x,t)=0$ where $u=v$. The functions $u$ and $v$ are bounded, so $|c|\le\Lambda$ for a constant $\Lambda$. We have $Pw+cw\ge0$ in $\Omega_T$ and $w\ge0$ on $\partial_p\Omega_T$. So the claims follow from {prf:ref}`cor-parabolic-comparison`(1) and {prf:ref}`cor-parabolic-positivity`.
:::

For example, let $u$ be a solution of $\partial_tu=\Delta u+u(1-u)$ in $\Omega_T$ with $0\le u\le1$ on $\partial_p\Omega_T$. As the constant functions $0$ and $1$ are solutions, $0\le u\le1$ on $\Omega_T$.

## The heat equation on the whole space

:::{prf:theorem} Uniqueness for solutions of Gaussian growth
:label: thm-heat-equation-growth-uniqueness

Let $0<T\le\infty$ and $M,A\ge0$, and let $u$ be a continuous function on $\mathbb{R}^n\times[0,T)$ that belongs to $C^{2,1}(\mathbb{R}^n\times(0,T))$.

1. Let $\partial_tu-\Delta u\le0$ and $u(x,t)\le M\,e^{A|x|^2}$ for all $x$ and $t$, and let $u(x,0)\le K$ for all $x$ with a constant $K$. Then $u\le K$.
1. Let $\partial_tu=\Delta u$, $u(\cdot,0)=0$, and $|u(x,t)|\le M\,e^{A|x|^2}$ for all $x$ and $t$. Then $u=0$. Hence for given $u_0$ and $f$ the problem $\partial_tu=\Delta u+f$, $u(\cdot,0)=u_0$ has at most one solution with such a bound for some $M$ and $A$.
1. Let $\partial_tu=\Delta u$ and $|u(x,t)|\le M\,e^{A|x|^2}$ for all $x$ and $t$. Then
   $$
   u(x,t)=\int_{\mathbb{R}^n}h_t(x-y)\,u(y,0)\,dy\qquad\text{for }x\in\mathbb{R}^n,\ 0<t<\min\Bigl(T,\frac1{4A}\Bigr).
   $$

:::

:::{prf:proof}
We may assume that $A>0$.

(1) Let $0<T'<\min(T,\frac1{4A})$. We show that $u\le K$ for $0\le t\le T'$. The same argument can then be applied from the time $T'$ on, and after finitely many steps it reaches every time less than $T$. We choose $T''$ with $T'<T''<\frac1{4A}$. The function
$$
k(x,t)=(T''-t)^{-n/2}\,\exp\Bigl(\frac{|x|^2}{4(T''-t)}\Bigr)\qquad(x\in\mathbb{R}^n,\ 0\le t\le T')
$$
satisfies $\partial_tk=\bigl(\frac n{2(T''-t)}+\frac{|x|^2}{4(T''-t)^2}\bigr)k=\Delta k$. Let $\mu>0$. For $|x|=R$ we have $K+\mu k\ge K+\mu\,(T'')^{-n/2}\,e^{R^2/(4T'')}$. As $\frac1{4T''}>A$, this is greater than $M\,e^{AR^2}$, and so greater than $u$, for all large $R$. For $t=0$ we have $u\le K\le K+\mu k$. So {prf:ref}`thm-parabolic-weak-maximum-principle`(1) on the cylinder over $B(0,R)$ with the final time $T'$ shows that $u\le K+\mu k$ there. We let $R\to\infty$, and then $\mu\to0$.

(2) We apply (1) to $u$ and $-u$ with $K=0$. The difference of two solutions with bounds $M_i\,e^{A_i|x|^2}$ has the bound $(M_1+M_2)\,e^{\max(A_1,A_2)|x|^2}$.

(3) Let $0<T'<\min(T,\frac1{4A})$, and let $v(x,t)$ be the integral for $0<t<T'$. By {prf:ref}`thm-heat-equation-continuous-data` it is a classical solution with the continuous initial values $u(\cdot,0)$, and $|v(x,t)|\le M\,(1-4AT')^{-n/2}\,e^{A|x|^2/(1-4AT')}$. So $u=v$ for $t<T'$ by (2).
:::

By {prf:ref}`ex-tychonoff-heat-equation` the bound $e^{A|x|^2}$ cannot be replaced by $e^{A|x|^{2+\varepsilon}}$ with any $\varepsilon>0$. For non-negative solutions no bound is needed.

:::{prf:theorem} Non-negative solutions
:label: thm-nonnegative-heat-solutions

Let $0<T\le\infty$, and let $u\ge0$ be a continuous function on $\mathbb{R}^n\times[0,T)$ that is a classical solution of the heat equation on $\mathbb{R}^n\times(0,T)$. Then
$$
u(x,t)=\int_{\mathbb{R}^n}h_t(x-y)\,u(y,0)\,dy\qquad\text{for }x\in\mathbb{R}^n,\ 0<t<T,
$$
and all derivatives of $u$ can be computed under the integral sign. In particular $u$ is determined by $u(\cdot,0)$.
:::

:::{prf:proof}
Let $u_0=u(\cdot,0)$, and let $v(x,t)\in[0,\infty]$ be the integral.

*Step 1: $v\le u$.* For $j\ge1$ let $\chi_j\colon\mathbb{R}^n\to[0,1]$ be a continuous function with compact support that is equal to $1$ on $B(0,j)$, where $\chi_j\le\chi_{j+1}$. Let $v_j=h_t*(\chi_ju_0)$. By {prf:ref}`thm-heat-equation-continuous-data` this is a classical solution with the continuous initial values $\chi_ju_0$. If $\chi_j=0$ outside $B(0,\varrho)$ and $|x|\ge2\varrho$, then $v_j(x,t)\le C\,t^{-n/2}\,e^{-|x|^2/(16t)}\le C'|x|^{-n}$ with constants that depend on $j$. Let $0<T'<T$ and $\varepsilon>0$. For large $R$ we have $v_j\le\varepsilon\le u+\varepsilon$ for $|x|=R$, and $v_j\le u_0$ for $t=0$. So $v_j\le u+\varepsilon$ on $B(0,R)\times(0,T']$ by {prf:ref}`thm-parabolic-weak-maximum-principle`(1). Hence $v_j\le u$, and $v\le u$ follows for $j\to\infty$ by monotone convergence.

*Step 2: $v$ is a classical solution with the initial values $u_0$.* Let $0<t_1<T$. By Step 1 the integral of $e^{-|y|^2/(4t_1)}u_0(y)$ is finite, since it is a multiple of $v(0,t_1)$. Let $r>0$ and $0<a<b<t_1$. By {prf:ref}`prop-heat-kernel`(4) the derivatives of $h_t(x-y)$ with respect to $x$ and $t$ are bounded by multiples of $e^{-c|x-y|^2}$ for $a\le t\le b$, with a number $c$ between $\frac1{4t_1}$ and $\frac1{4b}$, and so by multiples of $e^{-|y|^2/(4t_1)}$ for $|x|\le r$. So $v$ is infinitely differentiable for $0<t<t_1$, the derivatives can be computed under the integral sign, and $\partial_tv=\Delta v$ ({prf:ref}`thm-integrals-with-parameter`). For the initial values let $x_0\in\mathbb{R}^n$, and let $\chi$ be one of the functions $\chi_j$ with $\chi=1$ on $B(x_0,2)$. By {prf:ref}`thm-heat-equation-continuous-data` the function $h_t*(\chi u_0)$ tends to $u_0(x_0)$ as $(x,t)\to(x_0,0)$. For $|x-x_0|<1$, $|y-x_0|\ge2$, and $t\le\frac{t_1}4$ we have $\frac{|x-y|^2}{4t}\ge\frac1{8t}+\frac{|x-y|^2}{2t_1}$ and $|x-y|^2\ge\frac12|y|^2-|x|^2$. So
$$
\int_{\mathbb{R}^n}h_t(x-y)\,(1-\chi(y))\,u_0(y)\,dy\le C\,t^{-n/2}\,e^{-1/(8t)}\int_{\mathbb{R}^n}e^{-|y|^2/(4t_1)}\,u_0(y)\,dy
$$
with a constant $C$ that does not depend on $x$ and $t$. The right-hand side tends to $0$ as $t\to0$.

*Step 3: $u=v$.* The function $w=u-v\ge0$, extended by $0$ to the times $t\le0$, is continuous on $\mathbb{R}^n\times(-\infty,T)$, and a classical solution for $t\ne0$. By {prf:ref}`thm-heat-equation-interior-estimates` it is a classical solution everywhere. Let $\tau\in[0,T]$ be the greatest number such that $w=0$ for all $t<\tau$. Suppose that $\tau<T$. Then $w(\cdot,\tau)=0$ by continuity. We choose $t^*$ with $\tau<t^*<T$, and let $\ell=t^*-\tau$. For $\tau<s<\tau+\frac\ell2$ Step 1 for the solution $(x,t)\mapsto w(x,s+t)$ gives $\int h_{t^*-s}(y)\,w(y,s)\,dy\le w(0,t^*)$. Since $\frac\ell2<t^*-s<\ell$, there is a constant $C$ with
$$
\int_{\mathbb{R}^n}e^{-|y|^2/(2\ell)}\,w(y,s)\,dy\le C\qquad\text{for }s<\tau+\frac\ell2.
$$
Let $x\in\mathbb{R}^n$, $t<\tau+\frac\ell4$, $R^2=\frac\ell4$, and $t_0=t+\frac{R^2}{32}$. We apply the estimate of {prf:ref}`thm-heat-equation-interior-estimates` for $k=0$ and $\alpha=0$ to the cylinder $B(x,R)\times(t_0-R^2,t_0)$, whose times are less than $\tau+\frac\ell2$, and get
$$
w(x,t)\le C'\,e^{(|x|+R)^2/(2\ell)}\le C''\,e^{|x|^2/\ell}
$$
with constants that do not depend on $x$ and $t$. So {prf:ref}`thm-heat-equation-growth-uniqueness`(2), applied from the time $\tau$ on, shows that $w=0$ for $t<\tau+\frac\ell4$. This contradicts the choice of $\tau$. Hence $\tau=T$ and $u=v$.
:::

## Gradient estimate and Harnack's inequality

:::{prf:proposition} Gradient estimate by the maximum principle
:label: prop-heat-gradient-estimate

1. Let $\Omega$ be bounded, and let $u$ be a classical solution of the heat equation on $\Omega\times(0,T)$ whose derivatives $\partial_iu$ extend to continuous functions on $\overline\Omega\times[0,T]$. Then the maximum of $|\nabla u|$ over $\overline\Omega\times[0,T]$ is attained on $\partial_p\Omega_T$.
1. Let $u$ be a classical solution of the heat equation on $\mathbb{R}^n\times(0,T)$ with $|u|\le K$. Then
   $$
   t\,|\nabla u(x,t)|^2+\tfrac12u(x,t)^2\le\tfrac12K^2\qquad\text{for all }x\in\mathbb{R}^n\text{ and }0<t<T.
   $$
   So $|\nabla u(x,t)|\le K/\sqrt{2t}$, and if $a\le u\le b$ with constants $a$ and $b$, then $|\nabla u(x,t)|\le(b-a)/\sqrt{8t}$.

:::

:::{prf:proof}
By {prf:ref}`thm-heat-equation-interior-estimates` the function $u$ is infinitely differentiable, and its derivatives are solutions. So
$$
(\partial_t-\Delta)\,|\nabla u|^2=-2\sum_{i,j=1}^n(\partial_i\partial_ju)^2\le0,\qquad(\partial_t-\Delta)\,u^2=-2|\nabla u|^2.
$$

(1) By {prf:ref}`thm-parabolic-weak-maximum-principle`(1) for $T'<T$ the maximum of $|\nabla u|^2$ over $\overline\Omega\times[0,T']$ is attained on $\partial_p\Omega_{T'}\subseteq\partial_p\Omega_T$. The claim follows for $T'\to T$ by continuity.

(2) Let $0<s<T'<T$, and let $\varphi(x,t)=(t-s)\,|\nabla u|^2+\frac12u^2$ for $s\le t<T'$. Then $(\partial_t-\Delta)\varphi=-2(t-s)\sum_{i,j}(\partial_i\partial_ju)^2\le0$, and $\varphi(\cdot,s)\le\frac12K^2$. The function $\varphi$ is bounded, because $|\nabla u|$ is bounded for $s\le t<T'$ by {prf:ref}`thm-heat-equation-interior-estimates` for cylinders of a fixed radius. So $\varphi\le\frac12K^2$ by {prf:ref}`thm-heat-equation-growth-uniqueness`(1), applied from the time $s$ on. The inequality follows for $s\to0$. The last claim is the inequality for $u-\frac{a+b}2$ and $K=\frac{b-a}2$.
:::

The kernel gives the best constant in (2): we have $|\nabla u(x,t)|\le K/\sqrt{\pi t}$, as in the proof of {prf:ref}`thm-inhomogeneous-heat-equation`(2). The argument with $\varphi$ does not use the kernel, and it is a model for other equations.

:::{prf:theorem} Differential Harnack inequality
:label: thm-differential-harnack

Let $u>0$ be a classical solution of the heat equation on $\mathbb{R}^n\times(0,T)$, where $0<T\le\infty$. Then
$$
\frac{|\nabla u|^2}{u^2}-\frac{\partial_tu}u\le\frac n{2t}\qquad\text{on }\mathbb{R}^n\times(0,T).
$$
In other words, $|\nabla\log u|^2-\partial_t\log u=-\Delta\log u\le\frac n{2t}$. For $u(x,t)=h_t(x)$ there is equality.
:::

:::{prf:proof}
Let $0<s<T$ and $0<t<T-s$, and let $x\in\mathbb{R}^n$. By {prf:ref}`thm-nonnegative-heat-solutions` for the solution $(x,t)\mapsto u(x,s+t)$ we have $u(x,s+t)=\int dm(y)$ for the measure $dm(y)=h_t(x-y)\,u(y,s)\,dy$, and, with all functions of $u$ taken at $(x,s+t)$,
$$
\nabla u=-\int_{\mathbb{R}^n}\frac{x-y}{2t}\,dm(y),\qquad\partial_tu=\Delta u=\int_{\mathbb{R}^n}\Bigl(\frac{|x-y|^2}{4t^2}-\frac n{2t}\Bigr)\,dm(y).
$$
By the Cauchy–Schwarz inequality
$$
|\nabla u|^2\le\int_{\mathbb{R}^n}dm(y)\int_{\mathbb{R}^n}\frac{|x-y|^2}{4t^2}\,dm(y)=u\,\Bigl(\partial_tu+\frac n{2t}\,u\Bigr).
$$
So the inequality holds at the point $(x,s+t)$ with $\frac n{2t}$ on the right-hand side. For a fixed time $s+t$ we let $s\to0$. The second form follows from $\Delta\log u=\frac{\Delta u}u-\frac{|\nabla u|^2}{u^2}$. For $u=h_t$ we have $\log u=-\frac n2\log(4\pi t)-\frac{|x|^2}{4t}$ and $\Delta\log u=-\frac n{2t}$.
:::

:::{prf:corollary} Harnack's inequality for the heat equation
:label: cor-parabolic-harnack

Let $u\ge0$ be a classical solution of the heat equation on $\mathbb{R}^n\times(0,T)$, where $0<T\le\infty$. For all $x,y\in\mathbb{R}^n$ and $0<s<t<T$ we have
$$
u(x,s)\le u(y,t)\,\Bigl(\frac ts\Bigr)^{n/2}\,\exp\Bigl(\frac{|x-y|^2}{4(t-s)}\Bigr).
$$
For $u(x,t)=h_t(x)$ and $x=\frac st\,y$ there is equality.
:::

:::{prf:proof}
It is enough to prove the inequality for $u+\varepsilon$ with $\varepsilon>0$. So let $u>0$, and let $v=\log u$. For $s\le r\le t$ let $\gamma(r)=x+\frac{r-s}{t-s}(y-x)$. By {prf:ref}`thm-differential-harnack`
$$
\frac d{dr}\,v(\gamma(r),r)=\partial_tv+\nabla v\cdot\gamma'\ge|\nabla v|^2-\frac n{2r}-|\nabla v|\,|\gamma'|\ge-\frac n{2r}-\frac14\,\Bigl|\frac{y-x}{t-s}\Bigr|^2.
$$
We integrate over $r\in[s,t]$ and get $v(y,t)-v(x,s)\ge-\frac n2\log\frac ts-\frac{|x-y|^2}{4(t-s)}$. For the heat kernel and $x=\frac st\,y$ we have
$$
\frac{h_s(x)}{h_t(y)}=\Bigl(\frac ts\Bigr)^{n/2}\exp\Bigl(\frac{|y|^2}{4t}-\frac{s|y|^2}{4t^2}\Bigr)=\Bigl(\frac ts\Bigr)^{n/2}\exp\Bigl(\frac{(t-s)|y|^2}{4t^2}\Bigr),
$$
and $|x-y|=\frac{t-s}t\,|y|$.
:::

The inequality compares values at different times, and it has to: see item (5) of the next example.

:::{prf:example} The hypotheses
:label: ex-parabolic-maximum-principle-hypotheses

1. The coefficient $c$ has to be bounded below in {prf:ref}`thm-parabolic-weak-maximum-principle`(3). On $\Omega=(0,\pi)$ the function $u(x,t)=t\sin x$ vanishes on $\partial_p\Omega_T$, it is positive in $\Omega_T$, and it satisfies $\partial_tu-\partial_x^2u+cu=0$ with $c(x,t)=-1-\frac1t$.
1. In {prf:ref}`thm-parabolic-strong-maximum-principle` the matrix $A$ cannot be only positive semidefinite. For $A=0$, $b=0$, and $c=0$ the function $u(x,t)=-|x|^2$ satisfies $Pu=\partial_tu=0$, and it attains its maximum $0$ only at the points $(0,t)$.
1. The strong maximum principle says nothing about later times. Let $n=1$ and $\Omega=(1,2)$. The function $u$ with $u(x,t)=h_t(x)$ for $t>0$ and $u(x,t)=0$ for $t\le0$ is a classical solution of the heat equation on $\Omega\times\mathbb{R}$, because all derivatives of $h_t(x)$ tend to $0$ as $t\to0$, uniformly for $x\ge1$ ({prf:ref}`prop-heat-kernel`(4)). It attains its minimum $0$ for all $t\le0$, and it is positive for $t>0$. So both cases in {prf:ref}`cor-parabolic-positivity` occur.
1. On unbounded sets a bound for the growth is needed in the weak maximum principle. The solution $u$ of {prf:ref}`ex-tychonoff-heat-equation` vanishes for $t=0$, and it is not $0$.
1. There is no Harnack inequality between two points at the same time. For $n=1$, $a>0$, and $u(x,t)=h_t(x+a)$ we have $u(0,t)/u(1,t)=e^{(2a+1)/(4t)}$, which is not bounded for $a\to\infty$.

:::

% history

According to Rivière, the weak maximum principle for parabolic equations was known at the
beginning of the 1950s, and Nirenberg proved the strong one in 1953 {cite:p}`Riviere2022`.
Friedman extended to parabolic equations a theorem of Hopf and of Oleinik on the derivative of a
solution at a boundary point where it has a maximum, for balls in space and time. With Nirenberg's
principle he applied it to uniqueness for the Neumann problem {cite:p}`Friedman1958`. He notes that
Výborný had also proved such a theorem. The corresponding results for elliptic equations are
described on [](#sec-classical-maximum-principles).

The uniqueness theorem for solutions that grow at most like $e^{A|x|^2}$ is due to Tychonoff, in a
paper of 1935, as Lin reports {cite:p}`Lin2011`. For non-negative solutions Widder proved in 1944,
in one space variable, that a solution with the initial values zero vanishes, and that every
solution is the convolution of the heat kernel with a measure. Eldredge and Saloff-Coste describe
his results and extend the representation to heat equations on Dirichlet spaces
{cite:p}`EldredgeSaloffCoste2014`. Aronson extended both theorems to weak solutions of equations
with measurable coefficients in several space variables, and proved that the measure is unique. He
notes that Krzyżański had derived the representation for classical solutions of equations with
smooth coefficients {cite:p}`Aronson1968`.

Harnack's inequality for non-negative solutions of the heat equation, between points at different
times, was found by Pini and by Hadamard, independently of each other, in 1954, as Kassmann writes
in a survey {cite:p}`Kassmann2007`. The paper of Pini contains, for domains in one space variable
between two curves, a theorem on monotone sequences of solutions that corresponds to Harnack's
second theorem on harmonic functions {cite:p}`Pini1954`. Kassmann also reports that Li and Yau proved
differential versions of the inequality on manifolds in 1986. The book of Han contains the maximum
principles for $\partial_t-\Delta+c$, the gradient estimate, and the differential Harnack
inequality, with a proof by cut-off functions and the maximum principle {cite:p}`Han2011`. The
proof given here uses the representation of non-negative solutions by the heat kernel instead. The
comparison theorem for semilinear equations is a basic tool in the study of such equations, for
example in the book of Quittner and Souplet {cite:p}`QuittnerSouplet2019`.

% formalisation-note

The weak maximum principle with the comparison principle and the bounds, and the uniqueness of solutions of Gaussian growth in one space variable, are formalised in Tau Ceti (by the Tau Ceti contributors), in the files `NonDivergence.lean`, `Tychonoff.lean`, and `WholeSpace.lean` of the folder `Parabolic` in `TauCeti/Analysis/PDE/MaximumPrinciple`. The strong maximum principle for the heat equation and the comparison for semilinear equations are formalised there on Riemannian manifolds, in the folder `TauCeti/Geometry/Manifold/Riemannian/MaximumPrinciple`. The strong maximum principle for other operators, the representation of non-negative solutions, and Harnack's inequality for parabolic equations were not found in Tau Ceti or Mathlib at the commits linked here.
