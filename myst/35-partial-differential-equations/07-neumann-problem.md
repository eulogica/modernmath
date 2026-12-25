(sec-neumann-problem)=
# The Neumann problem and mixed boundary conditions

The Neumann problem asks for a solution of an elliptic partial differential equation whose derivative in the direction of the normal is given on the boundary. In its weak form the equation is tested against all functions that are square integrable together with their first derivatives, and not only against those that vanish on the boundary. The boundary condition then follows from the equation, and it is called a natural boundary condition. If the equation has no term of order zero, the constant functions solve the homogeneous problem. So the solution is unique only up to a constant, and the data have to satisfy a condition of compatibility. For example, on a bounded connected Lipschitz domain $\Omega$ the equation $-\Delta u=f$ has a weak solution with normal derivative $h$ on the boundary if and only if $\int_\Omega f\,dx+\int_{\partial\Omega}h\,d\sigma=0$. In a mixed problem the values of the solution are given on one part of the boundary, and its normal derivative on the rest.

This page contains:

* weak solutions of the Neumann problem and of the mixed problem ({prf:ref}`def-neumann-problem` and {prf:ref}`def-mixed-problem`), and the natural boundary condition ({prf:ref}`prop-natural-boundary-condition`);
* the solvability of the Neumann problem and its compatibility condition ({prf:ref}`thm-neumann-problem`), the solutions of the homogeneous problem ({prf:ref}`prop-neumann-kernel`), and operators with a positive coefficient of order zero ({prf:ref}`prop-neumann-problem-positive`);
* the least positive Neumann eigenvalue as a minimum ({prf:ref}`thm-neumann-second-eigenvalue`);
* the solvability of the mixed problem ({prf:ref}`thm-mixed-problem`) and Dirichlet's principle for the mixed problem and the Neumann problem ({prf:ref}`thm-mixed-dirichlet-principle`);
* examples on intervals ({prf:ref}`ex-neumann-interval`, {prf:ref}`ex-neumann-eigenvalues-interval`, and {prf:ref}`ex-mixed-interval`), and an example of a mixed problem whose solution is not regular at a flat part of the boundary ({prf:ref}`ex-mixed-half-disc`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) and [](#sec-dirichlet-problem) are in force: the set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, functions are real-valued, and the coefficients of operators are measurable. Throughout, $L$ is a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A$, $b$, and $c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$ ({prf:ref}`def-uniformly-elliptic`), so
$$
Lu=-\operatorname{div}(A\nabla u)+b\cdot\nabla u+cu,
$$
and $a_L$ is its bilinear form ({prf:ref}`def-elliptic-form`). For a bounded open set $\Omega$ and $\Gamma\subseteq\partial\Omega$ we write $H^1_\Gamma(\Omega)=W^{1,2}_\Gamma(\Omega)$ for the space of the functions in $H^1(\Omega)$ that vanish on $\Gamma$ ({prf:ref}`def-sobolev-partial-boundary`). For a bounded Lipschitz domain in $\mathbb{R}^n$ with $n\ge2$ we write $T$ for the trace operator, $\sigma$ for the surface measure, and $\nu$ for the outward unit normal ({prf:ref}`thm-trace-theorem` and {prf:ref}`def-surface-measure`). A bounded interval $(a,b)$ is a Lipschitz domain in $\mathbb{R}$. The functions in $H^1(a,b)$ have continuous representatives on $[a,b]$ ({prf:ref}`thm-sobolev-one-variable`), whose values at $a$ and $b$ are their traces, $\sigma$ is the counting measure on $\{a,b\}$, $\nu(a)=-1$, and $\nu(b)=1$. The space of continuously differentiable functions of order $k$ on $\mathbb{R}^n$, restricted to $\Omega$, is written $C^k(\overline\Omega)$. The dual space of $H^1(\Omega)$ has the norm $\|\ell\|$ of functionals.

## Weak solutions

:::{prf:definition} Weak solution of the Neumann problem
:label: def-neumann-problem

Let $\ell$ be a bounded linear functional on $H^1(\Omega)$. A *weak solution* of the Neumann problem for $Lu=\ell$ is a function $u\in H^1(\Omega)$ with
$$
a_L(u,v)=\ell(v)\qquad\text{for all }v\in H^1(\Omega).
$$
Let $\Omega$ be a bounded Lipschitz domain, $f\in L^2(\Omega)$, and $h\in L^2(\partial\Omega)$. A weak solution of the Neumann problem
$$
Lu=f\ \text{ in }\Omega,\qquad A\nabla u\cdot\nu=h\ \text{ on }\partial\Omega,
$$
is a weak solution for the functional $\ell(v)=\int_\Omega fv\,dx+\int_{\partial\Omega}h\,Tv\,d\sigma$, which is bounded by {prf:ref}`thm-trace-theorem`, and for $n=1$ by {prf:ref}`thm-sobolev-one-variable`(3). The function $A\nabla u\cdot\nu$ is the *conormal derivative* of $u$. For $A=I$ it is the derivative of $u$ in the direction of $\nu$.
:::

:::{prf:definition} Weak solution of the mixed problem
:label: def-mixed-problem

Let $\Omega$ be bounded, let $\Gamma\subseteq\partial\Omega$ be a Borel set, let $g\in H^1(\Omega)$, and let $\ell$ be a bounded linear functional on $H^1_\Gamma(\Omega)$. A *weak solution* of the mixed problem for $Lu=\ell$ with $u=g$ on $\Gamma$ is a function $u\in g+H^1_\Gamma(\Omega)$ with
$$
a_L(u,v)=\ell(v)\qquad\text{for all }v\in H^1_\Gamma(\Omega).
$$
Let $\Omega$ be a bounded Lipschitz domain, $f\in L^2(\Omega)$, and $h\in L^2(\partial\Omega\setminus\Gamma)$. A weak solution of the mixed problem
$$
Lu=f\ \text{ in }\Omega,\qquad u=g\ \text{ on }\Gamma,\qquad A\nabla u\cdot\nu=h\ \text{ on }\partial\Omega\setminus\Gamma,
$$
is a weak solution for the functional $\ell(v)=\int_\Omega fv\,dx+\int_{\partial\Omega\setminus\Gamma}h\,Tv\,d\sigma$.
:::

For $\Gamma=\partial\Omega$ this is the Dirichlet problem of {prf:ref}`def-weak-solution-dirichlet`. If $n\ge2$, $\Omega$ is a bounded Lipschitz domain, and $\Gamma=\emptyset$, then $H^1_\Gamma(\Omega)=H^1(\Omega)$ by {prf:ref}`prop-sobolev-partial-boundary`(2), and the mixed problem is the Neumann problem. The next proposition shows that the condition on the conormal derivative follows from the weak form of the equation.

:::{prf:proposition} Natural boundary condition
:label: prop-natural-boundary-condition

Let $n\ge2$, let $\Omega$ be a bounded Lipschitz domain, let $\Gamma\subseteq\partial\Omega$ be closed, and let the coefficients $a_{ij}$ belong to $C^1(\overline\Omega)$. Let $f\in L^2(\Omega)$, $h\in L^2(\partial\Omega\setminus\Gamma)$, $g\in H^1(\Omega)$, and $u\in C^2(\overline\Omega)$ with $u\in g+H^1_\Gamma(\Omega)$. Then $u$ is a weak solution of the mixed problem
$$
Lu=f\ \text{ in }\Omega,\qquad u=g\ \text{ on }\Gamma,\qquad A\nabla u\cdot\nu=h\ \text{ on }\partial\Omega\setminus\Gamma
$$
if and only if $Lu=f$ almost everywhere in $\Omega$ and $A\nabla u\cdot\nu=h$ $\sigma$-almost everywhere on $\partial\Omega\setminus\Gamma$. For $\Gamma=\emptyset$ this is a statement on the Neumann problem.
:::

:::{prf:proof}
The components of $A\nabla u$ belong to $C^1(\overline\Omega)$, and their traces are their values on $\partial\Omega$ ({prf:ref}`prop-trace-properties`(1)). We apply Green's formula ({prf:ref}`thm-green-formula-traces`) to each component and to $v\in H^1_\Gamma(\Omega)$, and we add. As $Tv=0$ $\sigma$-almost everywhere on $\Gamma$ ({prf:ref}`prop-sobolev-partial-boundary`(2)), this gives
$$
\begin{aligned}
a_L(u,v)-\int_\Omega fv\,dx-\int_{\partial\Omega\setminus\Gamma}h\,Tv\,d\sigma&=\int_\Omega(Lu-f)\,v\,dx+\int_{\partial\Omega\setminus\Gamma}k\,Tv\,d\sigma,\\
k&=A\nabla u\cdot\nu-h.
\end{aligned}
$$
So the two conditions are sufficient. Conversely, let $u$ be a weak solution. The test functions on $\Omega$ belong to $H^1_\Gamma(\Omega)$ and have trace zero, so $Lu=f$ almost everywhere by {prf:ref}`lem-fundamental-lemma-calculus-variations`. Hence $\int_{\partial\Omega\setminus\Gamma}k\,\varphi\,d\sigma=0$ for all test functions $\varphi$ on $\mathbb{R}^n$ that vanish on a neighbourhood of $\Gamma$. Let $K\subseteq\partial\Omega\setminus\Gamma$ be compact. For large $j$ there are such functions $\varphi_j$ with $0\le\varphi_j\le1$ that are equal to $1$ on $K$ and vanish at all points whose distance to $K$ is at least $1/j$. They converge to $1_K$ on $\partial\Omega$, and $k$ is integrable, so $\int_Kk\,d\sigma=0$ by dominated convergence. The finite Borel measure $|k|\,\sigma$ on $\partial\Omega\setminus\Gamma$ is regular, so $\int_Ek\,d\sigma=0$ for every Borel set $E\subseteq\partial\Omega\setminus\Gamma$, and $k=0$ $\sigma$-almost everywhere.
:::

## Solvability of the Neumann problem

:::{prf:theorem} Solvability of the Neumann problem
:label: thm-neumann-problem

Let $\Omega$ be a bounded connected Lipschitz domain, let $Lu=-\operatorname{div}(A\nabla u)$, and let $\ell$ be a bounded linear functional on $H^1(\Omega)$.

1. The Neumann problem for $Lu=\ell$ has a weak solution if and only if $\ell(1)=0$. For the data $f\in L^2(\Omega)$ and $h\in L^2(\partial\Omega)$ this is the condition
   $$
   \int_\Omega f\,dx+\int_{\partial\Omega}h\,d\sigma=0.
   $$
1. If $\ell(1)=0$, there is exactly one weak solution $u$ with $\int_\Omega u\,dx=0$. It satisfies $\|u\|_{1,2}\le\frac{1+C^2}\lambda\,\|\ell\|$, where $C$ is the constant of {prf:ref}`thm-poincare-wirtinger-lipschitz` for $p=2$ and $S=\Omega$. The weak solutions are the functions $u+t$ with $t\in\mathbb{R}$.

:::

:::{prf:proof}
As $\nabla1=0$, we have $a_L(u,1)=0$ for all $u\in H^1(\Omega)$. So the condition $\ell(1)=0$ is necessary.

Let $\ell(1)=0$, and let $V$ be the closed subspace of the functions $v\in H^1(\Omega)$ with $\int_\Omega v\,dx=0$. By {prf:ref}`thm-poincare-wirtinger-lipschitz` we have $\|v\|_2\le C\|\nabla v\|_2$ for $v\in V$, so
$$
\|v\|_{1,2}^2\le(1+C^2)\,\|\nabla v\|_2^2\le\frac{1+C^2}\lambda\,a_L(v,v)\qquad\text{for all }v\in V.
$$
By {prf:ref}`thm-lax-milgram` there is exactly one $u\in V$ with $a_L(u,v)=\ell(v)$ for all $v\in V$. Let $v\in H^1(\Omega)$, and let $t$ be its mean over $\Omega$. Then $v-t\in V$, and $a_L(u,v)=a_L(u,v-t)=\ell(v-t)=\ell(v)$. So $u$ is a weak solution. The estimate follows from $\frac\lambda{1+C^2}\|u\|_{1,2}^2\le a_L(u,u)=\ell(u)\le\|\ell\|\,\|u\|_{1,2}$.

Let $w$ be the difference of two weak solutions. Then $\lambda\|\nabla w\|_2^2\le a_L(w,w)=0$, so $\nabla w=0$, and $w$ is equal to its mean by {prf:ref}`thm-poincare-wirtinger-lipschitz`. Conversely, $u+t$ is a weak solution for all $t\in\mathbb{R}$, because $a_L(t,v)=0$.
:::

:::{prf:proposition} Homogeneous Neumann problem
:label: prop-neumann-kernel

Let $Lu=-\operatorname{div}(A\nabla u)$.

1. A function $u\in H^1(\Omega)$ is a weak solution of the Neumann problem for $Lu=0$ if and only if it is equal almost everywhere to a locally constant function on $\Omega$.
1. Let $\Omega$ be a bounded Lipschitz domain. It has finitely many connected components $\Omega_1,\dots,\Omega_m$, and the solutions in (1) form a vector space of dimension $m$. For a bounded linear functional $\ell$ on $H^1(\Omega)$ the Neumann problem for $Lu=\ell$ has a weak solution if and only if $\ell(1_{\Omega_j})=0$ for $j=1,\dots,m$.

:::

:::{prf:proof}
(1) If $u$ is a weak solution, then $\lambda\|\nabla u\|_2^2\le a_L(u,u)=0$, so $\nabla u=0$. By {prf:ref}`thm-poincare-wirtinger-inequality` the function $u$ is equal almost everywhere to a constant on every ball in $\Omega$. The constants of two balls that meet are equal, so these constants define a locally constant function on $\Omega$ that is equal to $u$ almost everywhere. Conversely, a locally constant function has the weak gradient $0$.

(2) The set $\Omega$ has finitely many components by {prf:ref}`prop-lipschitz-domain-properties`(4). Let $T$, $\gamma$, $r$, and $h$ form a Lipschitz chart of $\Omega$ at $a\in\partial\Omega_j$. The set $T^{-1}(\Omega)\cap Z=\{x\in Z:x_n>\gamma(x')\}$ is connected, so its image under $T$ lies in one component of $\Omega$, and this is $\Omega_j$, because $a$ is in the closure of $\Omega_j$. So $\Omega_j$ is a Lipschitz domain, with the same chart at $a$. As the components are open and disjoint, a function $u$ belongs to $H^1(\Omega)$ if and only if its restriction to $\Omega_j$ belongs to $H^1(\Omega_j)$ for every $j$, and $a_L(u,v)$ is the sum of the corresponding forms on the sets $\Omega_j$. So $u$ is a weak solution for $\ell$ if and only if, for every $j$, its restriction to $\Omega_j$ is a weak solution for the functional $v\mapsto\ell(v)$ on $H^1(\Omega_j)$, where $v$ is extended by zero to the other components. The claims follow from {prf:ref}`thm-neumann-problem` for the sets $\Omega_j$.
:::

:::{prf:proposition} Positive coefficient of order zero
:label: prop-neumann-problem-positive

Let there be $\delta>0$ with $c\ge\delta$ and $\beta^2<4\lambda\delta$. For every open set $\Omega$ and every bounded linear functional $\ell$ on $H^1(\Omega)$, the Neumann problem for $Lu=\ell$ has exactly one weak solution.
:::

:::{prf:proof}
By {prf:ref}`prop-elliptic-form-estimates` the form $a_L$ is bounded, and it is coercive on $H^1(\Omega)$. The claim is {prf:ref}`thm-lax-milgram`.
:::

:::{prf:example} The Neumann problem on intervals
:label: ex-neumann-interval

1. Let $\Omega=(a,b)$ be a bounded interval, $f$ an integrable function on $(a,b)$, and $h_0,h_1\in\mathbb{R}$. A weak solution of
   $$
   -u''=f\ \text{ in }(a,b),\qquad-u'(a)=h_0,\qquad u'(b)=h_1
   $$
   is a function $u\in H^1(a,b)$ with $\int_a^bu'v'\,dx=\int_a^bfv\,dx+h_0v(a)+h_1v(b)$ for all $v\in H^1(a,b)$. For $v=1$ we find the necessary condition $\int_a^bf\,dx+h_0+h_1=0$. If it holds, let $F(x)=-h_0-\int_a^xf(s)\,ds$. Then $F(a)=-h_0$ and $F(b)=h_1$, and an integration by parts gives $\int_a^bFv'\,dx=h_1v(b)+h_0v(a)+\int_a^bfv\,dx$. So the functions
   $$
   u(x)=t+\int_a^xF(s)\,ds,\qquad t\in\mathbb{R},
   $$
   are weak solutions. There are no others, because the difference $w$ of two weak solutions satisfies $\int_a^b(w')^2\,dx=0$.
1. On $(0,1)$ the equation $-u''=1$ has no weak solution with $u'(0)=u'(1)=0$. With $u'(0)=0$ and $u'(1)=-1$ its weak solutions are the functions $t-\frac12x^2$. The normal derivatives are taken in the outward direction: for these data $\int_0^1f\,dx=1$ and $h_0+h_1=-1$.
1. Let $\Omega=(0,1)\cup(2,3)$, and let $f=1$ on $(0,1)$ and $f=-1$ on $(2,3)$. Then $\int_\Omega f\,dx=0$, but the equation $-u''=f$ has no weak solution with normal derivative zero on $\partial\Omega$, as one sees with $v=1_{(0,1)}$. So $\Omega$ has to be connected in {prf:ref}`thm-neumann-problem`.

:::

## The least positive eigenvalue

A number $\kappa\in\mathbb{R}$ is a *Neumann eigenvalue* of $-\Delta$ on $\Omega$ if there is a function $u\ne0$ in $H^1(\Omega)$ with
$$
\int_\Omega\nabla u\cdot\nabla v\,dx=\kappa\int_\Omega uv\,dx\qquad\text{for all }v\in H^1(\Omega).
$$
Such a function $u$ is an *eigenfunction* for $\kappa$. In other words, $u$ is a weak solution of the Neumann problem $-\Delta u=\kappa u$ with normal derivative zero. For $v=u$ we see that $\kappa\ge0$, and on a bounded connected Lipschitz domain the eigenfunctions for $\kappa=0$ are the constants other than $0$ ({prf:ref}`prop-neumann-kernel`).

:::{prf:theorem} Least positive Neumann eigenvalue
:label: thm-neumann-second-eigenvalue

Let $\Omega$ be a bounded connected Lipschitz domain, and let
$$
\mu=\inf\Bigl\{\frac{\|\nabla u\|_2^2}{\|u\|_2^2}:u\in H^1(\Omega),\ u\ne0,\ \int_\Omega u\,dx=0\Bigr\}.
$$

1. The infimum is attained, and $\mu>0$.
1. The number $\mu$ is the least positive Neumann eigenvalue of $-\Delta$ on $\Omega$. Its eigenfunctions are the functions at which the infimum is attained.
1. We have $\|u-u_\Omega\|_2\le\mu^{-1/2}\,\|\nabla u\|_2$ for all $u\in H^1(\Omega)$, where $u_\Omega$ is the mean of $u$ over $\Omega$, and $\mu^{-1/2}$ is the least constant with this property.

:::

:::{prf:proof}
Let $V$ be the closed subspace of the functions $v\in H^1(\Omega)$ with $\int_\Omega v\,dx=0$.

(1) Let $(u_k)$ be a sequence in $V$ with $\|u_k\|_2=1$ and $\|\nabla u_k\|_2^2\to\mu$. It is bounded in $H^1(\Omega)$. The Hilbert space $H^1(\Omega)$ is reflexive ({prf:ref}`ex-reflexive-spaces`), so by {prf:ref}`thm-eberlein-smulian` and {prf:ref}`thm-rellich-kondrachov-lipschitz` a subsequence converges weakly in $H^1(\Omega)$ and in the norm of $L^2(\Omega)$ to a function $u\in V$. So $\|u\|_2=1$ and $\|\nabla u\|_2^2\le\mu$, and the infimum is attained at $u$. If $\mu$ were $0$, then $\nabla u=0$, and $u$ would be equal to its mean $0$ by {prf:ref}`thm-poincare-wirtinger-lipschitz`.

(2) Let the infimum be attained at $u\in V$, and let $v\in V$. The polynomial $\|\nabla(u+tv)\|_2^2-\mu\|u+tv\|_2^2$ in $t$ is not negative and vanishes for $t=0$. So its derivative at $0$ vanishes, that is, $\int_\Omega\nabla u\cdot\nabla v\,dx=\mu\int_\Omega uv\,dx$. For constant functions $v$ both sides are $0$, so this equation holds for all $v\in H^1(\Omega)$, and $u$ is an eigenfunction for $\mu$. Conversely, let $\kappa>0$ be a Neumann eigenvalue with the eigenfunction $u$. For $v=1$ we find $\int_\Omega u\,dx=0$, and for $v=u$ we find $\|\nabla u\|_2^2=\kappa\|u\|_2^2$. So $\kappa\ge\mu$, and if $\kappa=\mu$, the infimum is attained at $u$.

(3) This is the definition of $\mu$ for the function $u-u_\Omega$, and there is equality for the eigenfunctions of $\mu$.
:::

If the eigenvalues are counted with their multiplicities, $\mu$ is the second Neumann eigenvalue, because the eigenvalue $0$ is simple.

:::{prf:example} Neumann eigenvalues of an interval
:label: ex-neumann-eigenvalues-interval

Let $\Omega=(a,b)$ be a bounded interval, and let $u$ be an eigenfunction for $\kappa>0$. {prf:ref}`ex-neumann-interval`(1) with $f=\kappa u$ and $h_0=h_1=0$ shows that $u$ is equal to a twice continuously differentiable function on $[a,b]$ with $-u''=\kappa u$ and $u'(a)=u'(b)=0$. The solutions of the equation with $u'(a)=0$ are the multiples of $\cos(\sqrt\kappa\,(x-a))$, and the condition at $b$ is $\sin(\sqrt\kappa\,(b-a))=0$. So the positive Neumann eigenvalues are the numbers $(k\pi/(b-a))^2$ with $k\ge1$, and their eigenfunctions are the multiples of $\cos(k\pi(x-a)/(b-a))$. The least one is $\mu=\pi^2/(b-a)^2$. By {prf:ref}`thm-neumann-second-eigenvalue`(3) and (2) we have
$$
\int_a^bu^2\,dx\le\Bigl(\frac{b-a}\pi\Bigr)^2\int_a^b(u')^2\,dx\qquad\text{for all }u\in H^1(a,b)\text{ with }\int_a^bu\,dx=0,
$$
with equality only for the multiples of $\cos(\pi(x-a)/(b-a))$.
:::

## Mixed boundary conditions

:::{prf:theorem} Solvability of the mixed problem
:label: thm-mixed-problem

Let $\Omega$ be bounded, let $\Gamma\subseteq\partial\Omega$ be a Borel set, let $g\in H^1(\Omega)$, and let $\ell$ be a bounded linear functional on $H^1_\Gamma(\Omega)$.

1. If $a_L$ is coercive on $H^1_\Gamma(\Omega)$ with constant $\alpha$, then the mixed problem for $Lu=\ell$ with $u=g$ on $\Gamma$ has exactly one weak solution $u$, and
   $$
   \|u-g\|_{1,2}\le\frac1\alpha\bigl(\|\ell\|+(\Lambda+\beta+\gamma)\,\|g\|_{1,2}\bigr).
   $$
1. Let $n\ge2$, let $\Omega$ be a connected Lipschitz domain, let $\sigma(\Gamma)>0$, and let $C$ be the constant of {prf:ref}`thm-poincare-friedrichs-inequality` for $p=2$. If $c\ge0$ and $\beta C<\lambda$, then $a_L$ is coercive on $H^1_\Gamma(\Omega)$ with constant $(\lambda-\beta C)/(1+C^2)$.
1. If $n\ge2$ and $\Omega$ is a Lipschitz domain, every weak solution $u$ satisfies $Tu=Tg$ $\sigma$-almost everywhere on $\Gamma$.

:::

:::{prf:proof}
(1) The space $H^1_\Gamma(\Omega)$ is a closed subspace of $H^1(\Omega)$ ({prf:ref}`prop-sobolev-partial-boundary`(1)). A function $u=g+w$ with $w\in H^1_\Gamma(\Omega)$ is a weak solution if and only if $a_L(w,v)=\ell(v)-a_L(g,v)$ for all $v\in H^1_\Gamma(\Omega)$. The right-hand side is a bounded linear functional of $v$ with norm at most $\|\ell\|+(\Lambda+\beta+\gamma)\|g\|_{1,2}$, by {prf:ref}`prop-elliptic-form-estimates`(1). So there is exactly one such $w$ by {prf:ref}`thm-lax-milgram`, and the estimate follows from $\alpha\|w\|_{1,2}^2\le a_L(w,w)$.

(2) For $w\in H^1_\Gamma(\Omega)$ we have $\|w\|_2\le C\|\nabla w\|_2$ by {prf:ref}`thm-poincare-friedrichs-inequality`, so
$$
a_L(w,w)\ge\lambda\|\nabla w\|_2^2-\beta\,\|\nabla w\|_2\|w\|_2\ge(\lambda-\beta C)\,\|\nabla w\|_2^2\ge\frac{\lambda-\beta C}{1+C^2}\,\|w\|_{1,2}^2.
$$

(3) As $u-g\in H^1_\Gamma(\Omega)$, this is {prf:ref}`prop-sobolev-partial-boundary`(2).
:::

:::{prf:theorem} Dirichlet's principle for the mixed problem and the Neumann problem
:label: thm-mixed-dirichlet-principle

Let $Lu=-\operatorname{div}(A\nabla u)+cu$ with symmetric matrices $A(x)$ and $c\ge0$, and let $\Omega$ be bounded.

1. Let $\Gamma$, $g$, and $\ell$ be as in {prf:ref}`thm-mixed-problem`, and let $a_L$ be coercive on $H^1_\Gamma(\Omega)$. The functional
   $$
   E(w)=\tfrac12\,a_L(w,w)-\ell(w-g)
   $$
   has exactly one minimiser on $g+H^1_\Gamma(\Omega)$. It is the weak solution $u$ of the mixed problem for $Lu=\ell$ with $u=g$ on $\Gamma$. Every minimising sequence for $E$ on $g+H^1_\Gamma(\Omega)$ converges to $u$ in the norm of $H^1(\Omega)$.
1. Let $\Omega$ be a connected Lipschitz domain, let $c=0$, and let $\ell$ be a bounded linear functional on $H^1(\Omega)$. If $\ell(1)=0$, the minimisers of $E(w)=\frac12\,a_L(w,w)-\ell(w)$ on $H^1(\Omega)$ are the weak solutions of the Neumann problem for $Lu=\ell$. If $\ell(1)\ne0$, then $E$ is not bounded below on $H^1(\Omega)$.

:::

:::{prf:proof}
The form $a_L$ is symmetric. If $u$ is a weak solution in (1) and $v\in H^1_\Gamma(\Omega)$, or if $u$ is a weak solution in (2) and $v\in H^1(\Omega)$, then
$$
E(u+v)-E(u)=a_L(u,v)-\ell(v)+\tfrac12\,a_L(v,v)=\tfrac12\,a_L(v,v).
$$

(1) Let $\alpha$ be a constant of coercivity. The weak solution $u$ exists by {prf:ref}`thm-mixed-problem`, and $E(u+v)-E(u)\ge\frac\alpha2\|v\|_{1,2}^2$. This gives all claims.

(2) Let $\ell(1)=0$. There is a weak solution $u$ by {prf:ref}`thm-neumann-problem`, and $E(u+v)-E(u)\ge\frac\lambda2\|\nabla v\|_2^2$ with equality to $0$ only if $a_L(v,v)=0$, that is, if $\nabla v=0$. So the minimisers are the functions $u+v$ with $\nabla v=0$, and these are the weak solutions. If $\ell(1)\ne0$, then $E(t)=-t\,\ell(1)$ for the constant functions $t$, and these values are not bounded below.
:::

:::{prf:example} The mixed problem on an interval
:label: ex-mixed-interval

Let $\Omega=(a,b)$ be a bounded interval and $\Gamma=\{a\}$, so that $H^1_\Gamma(a,b)$ consists of the functions $v\in H^1(a,b)$ with $v(a)=0$. For an integrable function $f$ on $(a,b)$ and $h\in\mathbb{R}$ the mixed problem
$$
-u''=f\ \text{ in }(a,b),\qquad u(a)=0,\qquad u'(b)=h
$$
has the only weak solution
$$
u(x)=\int_a^x\Bigl(h+\int_s^bf(r)\,dr\Bigr)\,ds.
$$
In fact, $u'(b)=h$ and $(u')'=-f$, so $\int_a^bu'v'\,dx=h\,v(b)+\int_a^bfv\,dx$ for all $v\in H^1(a,b)$ with $v(a)=0$, by an integration by parts. If $w$ is the difference of two weak solutions, then $\int_a^b(w')^2\,dx=0$ and $w(a)=0$, so $w=0$. For example, $-u''=1$ on $(0,1)$ with $u(0)=0$ and $u'(1)=0$ has the weak solution $x-\frac12x^2$. In contrast to the Neumann problem, there is no condition on $f$ and $h$.
:::

:::{prf:example} Loss of regularity where the condition changes
:label: ex-mixed-half-disc

Let $\Omega=\{(r\cos\theta,r\sin\theta):0<r<1,\ 0<\theta<\pi\}$ be the half-disc, and let
$$
u(r\cos\theta,r\sin\theta)=r^{1/2}\sin(\theta/2).
$$
This is the imaginary part of a holomorphic square root, so $u$ is harmonic in $\Omega$. Moreover $|\nabla u|=\frac12r^{-1/2}$, so $u\in H^1(\Omega)$. The function $u$ vanishes on the segment $\{0<x<1,\ y=0\}$, where $\theta=0$. On the segment $\{-1<x<0,\ y=0\}$ its normal derivative is zero, because $\partial_\theta u=\frac12r^{1/2}\cos(\theta/2)$ vanishes for $\theta=\pi$.

Let $\Gamma$ consist of the segment $[0,1]\times\{0\}$ and of the half-circle $r=1$. Then $u$ is the weak solution of the mixed problem for $-\Delta u=0$ in $\Omega$ with the given values of $u$ on $\Gamma$ and with normal derivative zero on $\partial\Omega\setminus\Gamma$. In fact, let $\varphi$ be a test function on $\mathbb{R}^2$ that vanishes on a neighbourhood of $\Gamma$. As $0\in\Gamma$, it vanishes near $0$, and $u$ is smooth up to the boundary on the rest of $\overline\Omega$. So the divergence formula gives $\int_\Omega\nabla u\cdot\nabla\varphi\,dx=0$, and the same follows for all $v\in H^1_\Gamma(\Omega)$ by continuity.

The second derivative of $z^{1/2}$ is $-\frac14z^{-3/2}$, so $(\partial_x^2u)^2+(\partial_x\partial_yu)^2=\frac1{16}r^{-3}$, and this is not integrable near $0$. So $u\notin H^2(\Omega)$, although the boundary is flat near $0$ and the data vanish there. For a Dirichlet condition on the whole flat boundary this does not happen (compare {prf:ref}`thm-flat-boundary-regularity`).
:::

% history

In 1890 Poincaré studied the cooling of a solid body that radiates heat through its surface. The
eigenvalues of the problem are obtained one after the other as minima of a quotient of two
integrals, under conditions of orthogonality to the functions found before {cite:p}`Poincare1890`.
If the surface lets no heat through, the first eigenvalue is $0$, and the next one is the minimum
of the quotient among the functions whose integral is zero. Poincaré gave a lower bound for it for
convex bodies, and deduced that the eigenvalues tend to infinity. That the minima exist was taken
for granted.

The mixed problem for the Laplace equation is often named after Zaremba, who solved it in 1910 for
smooth surfaces in space {cite:p}`Zaremba1910`, and who wrote that Wirtinger had drawn his
attention to it in a conversation. The uniqueness follows from a lemma on the sign of the normal
derivative at a boundary point where the function has an extremum (compare
{prf:ref}`thm-hopf-lemma`), and the existence from Fredholm's theorem on integral equations. In
1927 Zaremba gave the Neumann problem a weak form. For a given vector field $V$ one looks for a
harmonic function $v$ with a square integrable gradient such that $\int(V-\nabla v)\cdot\nabla
h\,dx=0$ for all harmonic functions $h$ of the same kind. This problem has a solution in every
domain, and the solution is unique up to a constant. Zaremba used it to solve the Neumann problem
also in regions whose boundary has edges and corners {cite:p}`Zaremba1927`.

The problem of finding a harmonic function with a given normal derivative on the boundary is named
after Carl Neumann. Kellogg calls it the second boundary value problem of potential theory
{cite:p}`Kellogg1929`. In the book of 1929 the problem is reduced to integral equations to which
Fredholm's theory applies. The result is that for a bounded region in space with a smooth boundary
the problem is solvable for continuous data if and only if their integral over the boundary
vanishes.

In 1953 Gårding solved the Dirichlet problem for elliptic equations of higher order in a Hilbert
space, and remarked that the method also applies to the Neumann problem if one replaces the
functions that vanish near the boundary by all smooth functions with square integrable derivatives
{cite:p}`Garding1953`. Gilbarg and Trudinger define weak solutions of the mixed problem, and state
that they are unique, or unique up to a constant, under conditions on the signs of the
coefficients {cite:p}`GilbargTrudinger2001`. Brezis treats the equation $-\Delta u+u=f$ with
normal derivative zero, and shows how the boundary condition follows from the weak form
{cite:p}`Brezis2011`. The statements on this page for Lipschitz domains rest on the inequalities
of [](#sec-sobolev-lipschitz-domains) and [](#sec-traces-sobolev-functions).

% formalisation-note

The results are formalised in Tau Ceti, in the folder `TauCeti/Analysis/PDE`: the Neumann problem in `Neumann/Solvability.lean`, `Neumann/Kernel.lean`, and `Neumann/Multiplicity.lean`, the least positive eigenvalue in `Neumann/SecondEigenvalue.lean`, the mixed problem and its variational form in `MixedProblem.lean` and the folder `MixedProblem`, and the examples on intervals in `Neumann/Interval.lean` and `MixedProblem/Interval.lean` (by the Tau Ceti contributors). {prf:ref}`prop-natural-boundary-condition` and {prf:ref}`ex-mixed-half-disc` are not formalised.
