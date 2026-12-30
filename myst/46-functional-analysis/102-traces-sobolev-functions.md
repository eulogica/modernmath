(sec-traces-sobolev-functions)=
# Traces of Sobolev functions

A function in $W^{1,p}(\Omega)$ is defined up to equality almost everywhere, and the boundary of a Lipschitz domain is a null set. So the values of such a function on the boundary are not given by a restriction. But for $1\le p<\infty$ and a bounded Lipschitz domain $\Omega$ the $L^p$ norm of the boundary values of a smooth function is
at most a constant times its norm in $W^{1,p}(\Omega)$. Hence the restriction of smooth functions to $\partial\Omega$ extends to a bounded linear operator on $W^{1,p}(\Omega)$, whose values are the traces. The functions with trace zero are those in $W^{1,p}_0(\Omega)$. So the boundary condition of the Dirichlet problem ([](#sec-dirichlet-problem))
is a condition on traces.

This page contains:

* the trace on the boundary of a half-space ({prf:ref}`thm-half-space-trace`) and its kernel ({prf:ref}`prop-half-space-trace-kernel`);
* the surface measure and the outward unit normal of a Lipschitz domain, defined by the divergence formula ({prf:ref}`prop-surface-measure` and {prf:ref}`def-surface-measure`);
* the trace theorem ({prf:ref}`thm-trace-theorem`), properties of traces ({prf:ref}`prop-trace-properties`), and Green's formula ({prf:ref}`thm-green-formula-traces`);
* the functions with trace zero ({prf:ref}`thm-trace-kernel`) and the functions with equal boundary values ({prf:ref}`cor-equal-traces`), with a criterion that holds on every bounded open set ({prf:ref}`prop-continuous-zero-boundary`);
* the functions that vanish on a part of the boundary ({prf:ref}`def-sobolev-partial-boundary`) and the Poincaré–Friedrichs inequality ({prf:ref}`thm-poincare-friedrichs-inequality`).

**Conventions.** The conventions of [](#sec-sobolev-lipschitz-domains) are in force, and $n\ge2$. For $n=1$ the functions in $W^{1,p}(I)$ on an interval $I$ have continuous representatives on $\overline I$ ({prf:ref}`thm-sobolev-one-variable`), and their boundary values are the values of these. A test function on $\mathbb{R}^n$ need not vanish near
$\partial\Omega$, and we use the same letter for its restrictions to $\Omega$ and to $\partial\Omega$. We identify the hyperplane $\partial H=\{x_n=0\}$ with $\mathbb{R}^{n-1}$, with Lebesgue measure.

## Traces on the boundary of a half-space

:::{prf:lemma} Trace inequality on a half-space
:label: lem-half-space-trace-inequality

Let $1\le p<\infty$, and let $\varphi$ be a continuously differentiable function on $\mathbb{R}^n$ with compact support. Then
$$
\int_{\mathbb{R}^{n-1}}|\varphi(x',0)|^p\,dx'\le(p-1)\int_H|\varphi|^p\,dx+\int_H|\partial_n\varphi|^p\,dx.
$$
:::

:::{prf:proof}
Let $p>1$. The function $|\varphi|^p$ is continuously differentiable with $|\partial_n|\varphi|^p|=p\,|\varphi|^{p-1}\,|\partial_n\varphi|$. As $\varphi$ has compact support, it follows for all $x'$ that
$$
|\varphi(x',0)|^p=-\int_0^\infty\partial_n\bigl(|\varphi|^p\bigr)(x',t)\,dt\le\int_0^\infty p\,|\varphi(x',t)|^{p-1}\,|\partial_n\varphi(x',t)|\,dt.
$$
By Young's inequality $p\,a^{p-1}b\le(p-1)\,a^p+b^p$ for $a,b\ge0$. Now we integrate over $x'$. For $p=1$ we integrate the inequality $|\varphi(x',0)|\le\int_0^\infty|\partial_n\varphi(x',t)|\,dt$.
:::

:::{prf:theorem} Trace on the boundary of a half-space
:label: thm-half-space-trace

Let $1\le p<\infty$. There is exactly one bounded linear operator $T_H\colon W^{1,p}(H)\to L^p(\mathbb{R}^{n-1})$ such that $T_H\varphi=\varphi(\cdot,0)$ for the restrictions to $H$ of the test functions $\varphi$ on $\mathbb{R}^n$. Its norm is at most $p^{1/p}$. For $u\in W^{1,p}(H)$ and all test functions $\varphi$ on $\mathbb{R}^n$ we have
$$
\begin{aligned}
\int_H(u\,\partial_i\varphi+\varphi\,\partial_iu)\,dx&=0\quad\text{for }i<n,\\
\int_H(u\,\partial_n\varphi+\varphi\,\partial_nu)\,dx&=-\int_{\mathbb{R}^{n-1}}(T_Hu)(x')\,\varphi(x',0)\,dx'.
\end{aligned}
$$
If $1<p<\infty$, these formulas hold also with a function $v\in W^{1,p'}(H)$ in the place of $\varphi$ and with $T_Hv$ in the place of $\varphi(\cdot,0)$.
:::

:::{prf:proof}
The restrictions to $H$ of the test functions on $\mathbb{R}^n$ are dense in $W^{1,p}(H)$. For if $u\in W^{1,p}(H)$, the reflection $Ru\in W^{1,p}(\mathbb{R}^n)$ of {prf:ref}`lem-reflection-extension` is a limit in $W^{1,p}(\mathbb{R}^n)$ of test functions ({prf:ref}`prop-sobolev-zero-boundary`(3)), and $Ru=u$ on $H$. The right-hand side of the inequality
in {prf:ref}`lem-half-space-trace-inequality` is at most $(p-1)\|\varphi\|_{1,p}^p+\|\varphi\|_{1,p}^p=p\,\|\varphi\|_{1,p}^p$, with the norm of $W^{1,p}(H)$. So $\varphi\mapsto\varphi(\cdot,0)$ is well defined on the restrictions and extends to $W^{1,p}(H)$ in exactly one way as a bounded operator, because $L^p(\mathbb{R}^{n-1})$ is complete ({prf:ref}`thm-lp-spaces`), and this has norm at most $p^{1/p}$.

For two test functions $\varphi$ and $\psi$ on $\mathbb{R}^n$ the fundamental theorem of calculus on the lines parallel to the $i$-th axis gives
$$
\int_H\partial_i(\psi\varphi)\,dx=0\quad(i<n),\qquad\int_H\partial_n(\psi\varphi)\,dx=-\int_{\mathbb{R}^{n-1}}\psi(x',0)\,\varphi(x',0)\,dx'.
$$
These are the formulas for $u=\psi$. Both sides are continuous in $\psi$ for the norm of $W^{1,p}(H)$, by Hölder's inequality and the first part. So the formulas hold for all $u\in W^{1,p}(H)$. If $1<p<\infty$, then $p'<\infty$, and both sides are continuous in $\varphi$ for the norm of $W^{1,p'}(H)$. So we can approximate $v$ by test functions in the same way.
:::

:::{prf:proposition} Functions with trace zero on a half-space
:label: prop-half-space-trace-kernel

Let $1\le p<\infty$ and $u\in W^{1,p}(H)$. The following conditions are equivalent:

1. $u\in W^{1,p}_0(H)$;
1. $T_Hu=0$;
1. the extension $\overline u$ of $u$ by zero belongs to $W^{1,p}(\mathbb{R}^n)$.

:::

:::{prf:proof}
(1) implies (2), because $T_H$ is continuous and vanishes on the test functions on $H$.

(2) implies (3). If $T_Hu=0$, {prf:ref}`thm-half-space-trace` gives $\int_Hu\,\partial_i\varphi\,dx=-\int_H\varphi\,\partial_iu\,dx$ for all $i$ and all test functions $\varphi$ on $\mathbb{R}^n$. So the extensions of the functions $\partial_iu$ by zero are the weak derivatives of $\overline u$.

(3) implies (1). For $t>0$ let $u_t(x)=\overline u(x-te_n)$. Translations are continuous in $L^p(\mathbb{R}^n)$ for $p<\infty$, because this is clear for test functions and these are dense ({prf:ref}`lem-mollification`(4)). So $u_t\to\overline u$ in $W^{1,p}(\mathbb{R}^n)$ for $t\to0$. Let $\zeta$ be a test function on $\mathbb{R}^n$ with $\zeta=1$ on $B(0,1)$ ({prf:ref}`lem-smooth-partition-of-unity`). For fixed $t$ the
functions $\zeta(x/k)\,u_t(x)$ converge to $u_t$ in $W^{1,p}(\mathbb{R}^n)$ for $k\to\infty$, by {prf:ref}`prop-weak-derivative-properties`(3) and dominated convergence. They vanish almost everywhere outside compact subsets of $\{x_n\ge t\}\subseteq H$, so their restrictions to $H$ belong to $W^{1,p}_0(H)$ by {prf:ref}`prop-sobolev-zero-boundary`(2). As this
space is closed, it contains the restrictions of $u_t$ and the function $u$.
:::

## The surface measure of a Lipschitz domain

For a continuously differentiable map $F=(F_1,\dots,F_n)\colon\mathbb{R}^n\to\mathbb{R}^n$ let $\operatorname{div}F=\partial_1F_1+\dots+\partial_nF_n$.

:::{prf:proposition} Divergence formula
:label: prop-surface-measure

Let $\Omega$ be a Lipschitz domain in $\mathbb{R}^n$. There are a Borel measure $\sigma$ on $\partial\Omega$ that is finite on compact sets and a Borel map $\nu\colon\partial\Omega\to\mathbb{R}^n$ with $|\nu|=1$ such that
$$
\int_\Omega\operatorname{div}F\,dx=\int_{\partial\Omega}F\cdot\nu\,d\sigma
$$
for all continuously differentiable maps $F\colon\mathbb{R}^n\to\mathbb{R}^n$ with compact support. The measure $\sigma$ is unique, and $\nu$ is unique up to equality $\sigma$-almost everywhere. Moreover the following hold.

1. Let $T$, $\gamma$, $r$, and $h$ form a Lipschitz chart of $\Omega$, with $T(x)=Ax+b$, and let $\tau(x')=T(x',\gamma(x'))$ for $x'\in\mathbb{R}^{n-1}$ with $|x'|<r$. For every Borel function $f\ge0$ on $\partial\Omega$ that vanishes outside the cylinder of the chart we have
   $$
   \begin{aligned}
   \int_{\partial\Omega}f\,d\sigma&=\int_{\{|x'|<r\}}f(\tau(x'))\,\sqrt{1+|\nabla\gamma(x')|^2}\,dx',\\
   \nu(\tau(x'))&=\frac{A(\nabla\gamma(x'),-1)}{\sqrt{1+|\nabla\gamma(x')|^2}}\quad\text{for almost all }x',
   \end{aligned}
   $$
   where $\nabla\gamma$ is the weak gradient of $\gamma$.
1. If $V\subseteq\mathbb{R}^n$ is open and meets $\partial\Omega$, then $\sigma(V\cap\partial\Omega)>0$.

:::

:::{prf:proof}
*Local formula.* Let $T$, $\gamma$, $r$, and $h$ form a Lipschitz chart, let $N=T(Z)$ be its cylinder, and let $K$ be a Lipschitz constant of $\gamma$ with $Kr<h$. By {prf:ref}`thm-sobolev-lipschitz`(2) we may choose $\nabla\gamma$ as a Borel map with $|\nabla\gamma|\le K$. By {prf:ref}`prop-lipschitz-domain-properties`(1) the
map $\tau$ is a homeomorphism of $\{|x'|<r\}$ onto $\partial\Omega\cap N$. So the formulas in (1) define a Borel measure $\sigma_N$ on $\partial\Omega\cap N$ and a Borel map $\nu_N\colon\partial\Omega\cap N\to\mathbb{R}^n$ with $|\nu_N|=1$. The measure $\sigma_N$ is finite. We claim that

$$
\int_\Omega\operatorname{div}F\,dx=\int_{\partial\Omega\cap N}F\cdot\nu_N\,d\sigma_N
$$ (eq-divergence-formula-chart)

if $F$ is continuously differentiable with compact support contained in $N$. Let $G=A^{\mathsf T}(F\circ T)$. This map has compact support contained in $Z$, and $\operatorname{div}G=(\operatorname{div}F)\circ T$. Let $\Phi(x)=(x',x_n+\gamma(x'))$ and $g_i=G_i\circ\Phi$. By {prf:ref}`lem-graph-flattening` the functions $g_i$ belong to $W^{1,1}(\mathbb{R}^n)$,
the map $\Phi$ preserves Lebesgue measure and maps $H$ onto $\{x_n>\gamma(x')\}$, and
$$
\int_\Omega\operatorname{div}F\,dx=\int_{\{x_n>\gamma(x')\}}\operatorname{div}G\,dx=\int_H\Bigl(\sum_{i<n}\bigl(\partial_ig_i-\partial_i\gamma(x')\,\partial_ng_i\bigr)+\partial_ng_n\Bigr)dx.
$$
For all $i$ and $x'$ we have $\int_0^\infty\partial_ng_i(x',t)\,dt=-g_i(x',0)=-G_i(x',\gamma(x'))$ by the fundamental theorem of calculus. Moreover $\int_H\partial_ig_i\,dx=0$ for $i<n$. To see this, let $\zeta$ be a test function on $\mathbb{R}^n$ that is equal to $1$ on a neighbourhood of the support of $g_i$, and let $\eta_k(x)=\eta(kx_n)$ with an infinitely differentiable
function $\eta$ on $\mathbb{R}$ with values in $[0,1]$ such that $\eta(t)=0$ for $t\le1$ and $\eta(t)=1$ for $t\ge2$. Then $\int\eta_k\,\partial_ig_i\,dx=-\int g_i\,\partial_i(\zeta\eta_k)\,dx=0$, and we let $k\to\infty$. Hence
$$
\int_\Omega\operatorname{div}F\,dx=\int_{\{|x'|<r\}}G(x',\gamma(x'))\cdot(\nabla\gamma(x'),-1)\,dx',
$$
and this is {eq}`eq-divergence-formula-chart`, because $A$ is orthogonal.

*Uniqueness.* Let $N$ be any open set, and let $(\sigma,\nu)$ and $(\sigma',\nu')$ be pairs of a Borel measure on $\partial\Omega\cap N$ that is finite on compact sets and a Borel map to the unit sphere such that the divergence formula holds for all $F$ with compact support contained in $N$. Then $\int F\cdot\nu\,d\sigma=\int F\cdot\nu'\,d\sigma'$ for these $F$. By
approximation ({prf:ref}`lem-mollification`) this holds for all continuous $F$ with compact support contained in $N$. Let $\lambda=\sigma+\sigma'$, and let $\varrho$ and $\varrho'$ be the densities of $\sigma$ and $\sigma'$ with respect to $\lambda$, which exist by the Radon–Nikodym theorem ({prf:ref}`thm-radon-nikodym`). Then $\varrho\nu=\varrho'\nu'$ holds $\lambda$-almost everywhere. Taking norms we get $\varrho=\varrho'$ $\lambda$-almost
everywhere, so $\sigma=\sigma'$, and $\nu=\nu'$ $\sigma$-almost everywhere.

*Existence.* There are countably many Lipschitz charts whose cylinders $N_1,N_2,\dots$ cover $\partial\Omega$ ({prf:ref}`thm-second-countable-lindelof`). By uniqueness the pairs $(\sigma_{N_j},\nu_{N_j})$ and $(\sigma_{N_k},\nu_{N_k})$ agree on $\partial\Omega\cap N_j\cap N_k$. So there is exactly one Borel measure $\sigma$ on $\partial\Omega$ whose restriction to every $\partial\Omega\cap N_j$ is $\sigma_{N_j}$, and there is a
Borel map $\nu$ that is equal to $\nu_{N_j}$ $\sigma$-almost everywhere on $\partial\Omega\cap N_j$ for every $j$. A compact subset of $\partial\Omega$ is covered by finitely many of the sets $N_j$, so $\sigma$ is finite on it. Let $F$ be continuously differentiable with compact support $M$. The compact set $M\cap\overline\Omega$ is covered by $\Omega$ and
finitely many of the sets $N_j$, say $N_1,\dots,N_m$. Let $\zeta_0,\dots,\zeta_m$ be test functions as in {prf:ref}`lem-smooth-partition-of-unity` for this compact set and the open sets $\Omega,N_1,\dots,N_m$. On $\overline\Omega$ we have $F=\sum_j\zeta_jF$, and $\zeta_0F$ has compact support contained in $\Omega$, so $\int_\Omega\operatorname{div}(\zeta_0F)\,dx=0$. For $j\ge1$
we apply {eq}`eq-divergence-formula-chart` to $\zeta_jF$. The sum of these equations is the divergence formula.

Finally, (1) follows from {eq}`eq-divergence-formula-chart` and the uniqueness on the cylinder of the chart, and (2) follows from (1), because $\sqrt{1+|\nabla\gamma|^2}\ge1$ and because the cylinders of the charts at a point of $V\cap\partial\Omega$ can be taken in $V$.
:::

:::{prf:definition} Surface measure, outward unit normal
:label: def-surface-measure

Let $\Omega$ be a Lipschitz domain. The measure $\sigma$ of {prf:ref}`prop-surface-measure` is the *surface measure* of $\partial\Omega$, and the map $\nu$, which is determined $\sigma$-almost everywhere, is the *outward unit normal* of $\Omega$. We write $L^p(\partial\Omega)$ for the space $L^p$ of the measure $\sigma$.
:::

If $\Omega$ is bounded, then $\sigma(\partial\Omega)<\infty$. For $\Omega=H$ the surface measure is Lebesgue measure on $\mathbb{R}^{n-1}$, and $\nu=-e_n$. The surface measure is equal to the $(n-1)$-dimensional Hausdorff measure on $\partial\Omega$, if this is normalised so that it agrees with Lebesgue measure on $\mathbb{R}^{n-1}$; this follows from the area formula
({prf:ref}`cor-surface-measure-is-hausdorff-measure`), and it is not used here.

## The trace theorem

:::{prf:theorem} Trace theorem
:label: thm-trace-theorem

Let $\Omega$ be a bounded Lipschitz domain and $1\le p<\infty$. There is exactly one bounded linear operator
$$
T\colon W^{1,p}(\Omega)\to L^p(\partial\Omega)
$$
such that $T\varphi$ is the restriction of $\varphi$ to $\partial\Omega$ for all test functions $\varphi$ on $\mathbb{R}^n$. It is called the *trace operator*, and $Tu$ is the *trace* of $u\in W^{1,p}(\Omega)$.
:::

:::{prf:proof}
*A transversal vector field.* Let the cylinders $N_j$, $1\le j\le m$, of finitely many Lipschitz charts $(T_j,\gamma_j,r_j,h_j)$ with $T_j(x)=A_jx+b_j$ cover $\partial\Omega$ ({prf:ref}`prop-lipschitz-domain-properties`(4)). Let $\zeta_1,\dots,\zeta_m$ be test functions as in {prf:ref}`lem-smooth-partition-of-unity` for the compact set $\partial\Omega$ and these open sets, and let
$F=-\sum_j\zeta_j\,A_je_n$. By {prf:ref}`prop-surface-measure`(1) we have
$$
-A_je_n\cdot\nu=(1+|\nabla\gamma_j|^2)^{-1/2}\ge(1+K_j^2)^{-1/2}
$$
$\sigma$-almost everywhere on $\partial\Omega\cap N_j$, where $K_j$ is a Lipschitz constant of $\gamma_j$. So there is $c>0$ with $F\cdot\nu\ge c$ $\sigma$-almost everywhere on $\partial\Omega$.

*The trace inequality.* Let $\varphi$ be a test function on $\mathbb{R}^n$, let $\delta>0$, and let $g=(\varphi^2+\delta^2)^{p/2}$. This function is infinitely differentiable, and $|\nabla g|\le p\,(\varphi^2+\delta^2)^{(p-1)/2}\,|\nabla\varphi|$. Let $M$ be a bound of $|F|$ and $|\operatorname{div}F|$. The divergence formula for $gF$ gives
$$
\begin{aligned}
c\int_{\partial\Omega}g\,d\sigma&\le\int_{\partial\Omega}gF\cdot\nu\,d\sigma=\int_\Omega(g\operatorname{div}F+\nabla g\cdot F)\,dx\\
&\le M\int_\Omega\bigl((\varphi^2+\delta^2)^{p/2}+p\,(\varphi^2+\delta^2)^{(p-1)/2}\,|\nabla\varphi|\bigr)\,dx.
\end{aligned}
$$
As $\Omega$ is bounded, we may let $\delta\to0$. With Hölder's inequality ({prf:ref}`thm-lp-spaces`) we get
$$
\begin{aligned}
c\int_{\partial\Omega}|\varphi|^p\,d\sigma&\le M\int_\Omega\bigl(|\varphi|^p+p\,|\varphi|^{p-1}\,|\nabla\varphi|\bigr)\,dx\\
&\le M\bigl(\|\varphi\|_p^p+p\,\|\varphi\|_p^{p-1}\,\|\nabla\varphi\|_p\bigr)\le(1+p)M\,\|\varphi\|_{1,p}^p,
\end{aligned}
$$
where the norms on the right are those of $\Omega$.

*Conclusion.* By this inequality the restriction of $\varphi$ to $\partial\Omega$ depends only on the restriction of $\varphi$ to $\Omega$, and $\varphi\mapsto\varphi|_{\partial\Omega}$ is a bounded linear operator on a subspace of $W^{1,p}(\Omega)$, which is dense by {prf:ref}`cor-density-smooth-functions-lipschitz`. As $L^p(\partial\Omega)$ is complete, it extends in exactly one way to a bounded
linear operator on $W^{1,p}(\Omega)$.
:::

:::{prf:proposition} Properties of traces
:label: prop-trace-properties

Let $\Omega$ be a bounded Lipschitz domain, $1\le p<\infty$, and $u\in W^{1,p}(\Omega)$.

1. If $u$ is equal almost everywhere to a continuous function $f$ on $\overline\Omega$, then $Tu=f$ $\sigma$-almost everywhere on $\partial\Omega$. In particular, if $p>n$, the trace of $u$ is given by the values on $\partial\Omega$ of the continuous representative of $u$.
1. If $p\le q<\infty$ and $u\in W^{1,q}(\Omega)$, the traces of $u$ for the exponents $p$ and $q$ are equal.
1. If $\zeta$ is an infinitely differentiable function on $\mathbb{R}^n$, then $T(\zeta u)=\zeta\,Tu$.

:::

:::{prf:proof}
(1) Let $E$ be the extension operator of {prf:ref}`thm-sobolev-extension`. The function $Eu\in W^{1,p}(\mathbb{R}^n)$ has a continuous representative $w$ with compact support. So the test functions $\varrho_{1/k}*w$ converge to $w$ uniformly and, by {prf:ref}`lem-mollification`(3) and {prf:ref}`prop-weak-derivative-properties`(5), in $W^{1,p}(\mathbb{R}^n)$. Their traces converge to $Tu$ in $L^p(\partial\Omega)$ and uniformly to $w$ on $\partial\Omega$. As
$w$ and $f$ are continuous on $\overline\Omega$ and equal almost everywhere on $\Omega$, they are equal on $\overline\Omega$. For $p>n$ see {prf:ref}`thm-sobolev-embeddings-lipschitz`(2).

(2) By {prf:ref}`cor-density-smooth-functions-lipschitz` there are test functions on $\mathbb{R}^n$ whose restrictions converge to $u$ in $W^{1,q}(\Omega)$. As $\Omega$ is bounded, they converge to $u$ in $W^{1,p}(\Omega)$ too, and the restrictions to $\partial\Omega$ converge in $L^p(\partial\Omega)$ to both traces.

(3) This holds for the restrictions of test functions, and both sides are continuous in $u$.
:::

So we may speak of the trace of $u$ without mentioning the exponent. We write $u|_{\partial\Omega}$ for it when no confusion is possible.

:::{prf:theorem} Green's formula for Sobolev functions
:label: thm-green-formula-traces

Let $\Omega$ be a bounded Lipschitz domain, $1\le p<\infty$, $u\in W^{1,p}(\Omega)$, and $1\le i\le n$. For all test functions $\varphi$ on $\mathbb{R}^n$ we have
$$
\int_\Omega u\,\partial_i\varphi\,dx=-\int_\Omega\varphi\,\partial_iu\,dx+\int_{\partial\Omega}(Tu)\,\varphi\,\nu_i\,d\sigma.
$$
If $1<p<\infty$ and $v\in W^{1,p'}(\Omega)$, then
$$
\int_\Omega u\,\partial_iv\,dx=-\int_\Omega v\,\partial_iu\,dx+\int_{\partial\Omega}(Tu)(Tv)\,\nu_i\,d\sigma.
$$
:::

:::{prf:proof}
If $u$ is the restriction of a test function $\psi$ on $\mathbb{R}^n$, the first formula is the divergence formula ({prf:ref}`prop-surface-measure`) for $F=\psi\varphi e_i$. By Hölder's inequality ({prf:ref}`thm-lp-spaces`) and {prf:ref}`thm-trace-theorem` both sides are continuous in $u$ for the norm of $W^{1,p}(\Omega)$, so the first formula follows from {prf:ref}`cor-density-smooth-functions-lipschitz`. If $1<p<\infty$,
then $p'<\infty$, and we approximate $v$ in $W^{1,p'}(\Omega)$ by restrictions of test functions.
:::

:::{prf:example} Limits of the trace theorem
:label: ex-trace-limits

1. Functions in $L^p(\Omega)$ have no trace. Let $\Omega$ be a nonempty bounded Lipschitz domain, let $1\le p<\infty$, and let $u_k(x)=\max(0,1-k\operatorname{dist}(x,\partial\Omega))$ for $k\ge1$. This is a Lipschitz function with values in $[0,1]$ that is equal to $1$ on $\partial\Omega$. The measure of $\{x\in\Omega:\operatorname{dist}(x,\partial\Omega)<1/k\}$ tends to $0$,
   so $\|u_k\|_p\to0$. But the norm of $Tu_k=1$ in $L^p(\partial\Omega)$ is $\sigma(\partial\Omega)^{1/p}>0$ ({prf:ref}`prop-surface-measure`(2)). So the trace operator does not extend to a continuous operator on $L^p(\Omega)$.
1. Traces need not be continuous or bounded. Let $n=2$, let $\Omega=B(0,1)$ be the unit disc, let $a\in\partial\Omega$, and let $u(x)=\log\log(4/|x-a|)$ for $x\in\Omega$. By {prf:ref}`ex-log-log-sobolev`(1) this function belongs to $W^{1,2}(B(a,1)\cap\Omega)$. Outside $B(a,\frac12)$ it is bounded with bounded derivatives, so $u\in W^{1,2}(\Omega)$. Let $\zeta$ be infinitely
   differentiable on $\mathbb{R}^2$ and equal to $0$ near $a$. The function $\zeta u$ is continuous on $\overline\Omega$, so $\zeta\,Tu=T(\zeta u)=\zeta u$ on $\partial\Omega$ by {prf:ref}`prop-trace-properties`. Hence $(Tu)(x)=\log\log(4/|x-a|)$ for almost all $x\in\partial\Omega$. This function is not bounded, and $u$ is not equal almost everywhere to a function on $\overline\Omega$
   that is continuous at $a$.

:::

## Functions with trace zero

:::{prf:proposition} Extension by zero from Lipschitz domains
:label: prop-zero-extension-lipschitz

Let $\Omega$ be a bounded Lipschitz domain, $1\le p<\infty$, and $u\in W^{1,p}(\Omega)$. Then $u\in W^{1,p}_0(\Omega)$ if and only if the extension $\overline u$ of $u$ by zero belongs to $W^{1,p}(\mathbb{R}^n)$.
:::

:::{prf:proof}
If $u\in W^{1,p}_0(\Omega)$, then $\overline u\in W^{1,p}(\mathbb{R}^n)$ by {prf:ref}`prop-sobolev-zero-boundary`(1). Conversely let $\overline u\in W^{1,p}(\mathbb{R}^n)$. Let the cylinders $N_j=T_j(Z_j)$, $1\le j\le m$, of Lipschitz charts $(T_j,\gamma_j,r_j,h_j)$ cover $\partial\Omega$ ({prf:ref}`prop-lipschitz-domain-properties`(4)), and let $\zeta_0,\dots,\zeta_m$ be test functions as in
{prf:ref}`lem-smooth-partition-of-unity` for the compact set $\overline\Omega$ and the open sets $\Omega,N_1,\dots,N_m$. Then $u=\sum_j\zeta_ju$. The function $\zeta_0u$ belongs to $W^{1,p}_0(\Omega)$ by {prf:ref}`prop-sobolev-zero-boundary`(2).

Let $1\le j\le m$ and $w=(\zeta_j\overline u)\circ T_j$. By {prf:ref}`prop-weak-derivative-properties`(3) this function belongs to $W^{1,p}(\mathbb{R}^n)$. It vanishes almost everywhere outside the compact subset $L=\{x\in T_j^{-1}(\operatorname{supp}\zeta_j):x_n\ge\gamma_j(x')\}$ of $Z_j$. For $t>0$ let $w_t(x)=w(x-te_n)$. It vanishes almost everywhere outside $L+te_n$, and for small $t$ this is a compact subset of
$\{x\in Z_j:x_n>\gamma_j(x')\}=T_j^{-1}(\Omega)\cap Z_j$. So the restriction of $w_t\circ T_j^{-1}$ to $\Omega$ belongs to $W^{1,p}_0(\Omega)$ by {prf:ref}`prop-sobolev-zero-boundary`(2). Translations are continuous in $L^p(\mathbb{R}^n)$, because the test functions are dense ({prf:ref}`lem-mollification`(4)). So $w_t\to w$ in $W^{1,p}(\mathbb{R}^n)$ for $t\to0$, and
$\zeta_ju\in W^{1,p}_0(\Omega)$, because this space is closed. Hence $u\in W^{1,p}_0(\Omega)$.
:::

:::{prf:theorem} Functions with trace zero
:label: thm-trace-kernel

Let $\Omega$ be a bounded Lipschitz domain and $1\le p<\infty$. A function $u\in W^{1,p}(\Omega)$ belongs to $W^{1,p}_0(\Omega)$ if and only if $Tu=0$.
:::

:::{prf:proof}
The operator $T$ is continuous, and it vanishes on the test functions on $\Omega$, so it vanishes on $W^{1,p}_0(\Omega)$. Conversely let $Tu=0$. By {prf:ref}`thm-green-formula-traces` we have $\int_\Omega u\,\partial_i\varphi\,dx=-\int_\Omega\varphi\,\partial_iu\,dx$ for all $i$ and all test functions $\varphi$ on $\mathbb{R}^n$. So the extension of $u$ by zero belongs
to $W^{1,p}(\mathbb{R}^n)$, and its weak gradient is the extension of $\nabla u$ by zero. By {prf:ref}`prop-zero-extension-lipschitz` $u\in W^{1,p}_0(\Omega)$.
:::

:::{prf:corollary} Equal boundary values
:label: cor-equal-traces

Let $\Omega$ be a bounded Lipschitz domain, $1\le p<\infty$, and $u,g\in W^{1,p}(\Omega)$. Then $u\in g+W^{1,p}_0(\Omega)$ if and only if $Tu=Tg$. If $u$ and $g$ are equal almost everywhere to continuous functions on $\overline\Omega$, this holds if and only if these are equal at every point of $\partial\Omega$.
:::

:::{prf:proof}
The first claim is {prf:ref}`thm-trace-kernel` for $u-g$. In the second case the traces are the restrictions of the continuous functions by {prf:ref}`prop-trace-properties`(1). If two continuous functions on $\partial\Omega$ are equal $\sigma$-almost everywhere, they are equal, because $\sigma(V\cap\partial\Omega)>0$ for every open set $V$ that meets $\partial\Omega$
({prf:ref}`prop-surface-measure`(2)).
:::

So for a bounded Lipschitz domain the functions in $W^{1,p}(\Omega)$ with the boundary values of $g$ ({prf:ref}`def-sobolev-zero-boundary`) are those with the same trace as $g$. One half of the second claim holds for all bounded open sets.

:::{prf:lemma} Chain rule
:label: lem-weak-chain-rule

Let $\Omega\subseteq\mathbb{R}^n$ be open, let $u$ be a weakly differentiable function on $\Omega$, and let $G\colon\mathbb{R}\to\mathbb{R}$ be continuously differentiable with bounded derivative. Then $G\circ u$ is weakly differentiable on $\Omega$, and $\nabla(G\circ u)=G'(u)\,\nabla u$.
:::

:::{prf:proof}
Let $\varphi$ be a test function on $\Omega$, and let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on a neighbourhood $V$ of the support of $\varphi$ ({prf:ref}`lem-smooth-partition-of-unity`). The extension $w$ of $\zeta u$ by zero belongs to $W^{1,1}(\mathbb{R}^n)$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`lem-local-extension-by-zero`). By {prf:ref}`lem-mollification`(3) the test functions $w_k=\varrho_{1/k}*w$ converge to $w$ in
$W^{1,1}(\mathbb{R}^n)$, and after passing to a subsequence also almost everywhere. Let $M$ be a bound of $|G'|$. Then $|G(w_k)-G(w)|\le M|w_k-w|$ and
$$
|G'(w_k)\nabla w_k-G'(w)\nabla w|\le M\,|\nabla w_k-\nabla w|+|G'(w_k)-G'(w)|\,|\nabla w|.
$$
So $G(w_k)\to G(w)$ and $\nabla(G(w_k))\to G'(w)\nabla w$ in $L^1$ on bounded sets, by dominated convergence for the last term. By {prf:ref}`prop-weak-derivative-properties`(4) $G(w)$ is weakly differentiable with gradient $G'(w)\nabla w$. As $w=u$ on $V$, this gives $\int_\Omega G(u)\,\partial_i\varphi\,dx=-\int_\Omega G'(u)\,\partial_iu\,\varphi\,dx$.
:::

:::{prf:proposition} Continuous functions with boundary values zero
:label: prop-continuous-zero-boundary

Let $\Omega$ be a bounded open set and $1\le p<\infty$. Let $u\in W^{1,p}(\Omega)$ be equal almost everywhere to a continuous function on $\overline\Omega$ that vanishes on $\partial\Omega$. Then $u\in W^{1,p}_0(\Omega)$.
:::

:::{prf:proof}
We may take $u$ to be continuous on $\overline\Omega$ with $u=0$ on $\partial\Omega$. Let $G\colon\mathbb{R}\to\mathbb{R}$ be a continuously differentiable function with $|G(s)|\le|s|$ for all $s$, $G(s)=0$ for $|s|\le1$, and $G(s)=s$ for $|s|\ge2$, and let $u_k=\frac1kG(ku)$ for $k\ge1$. By {prf:ref}`lem-weak-chain-rule` $u_k\in W^{1,p}(\Omega)$ with $\nabla u_k=G'(ku)\,\nabla u$.
This function vanishes outside $\{x\in\overline\Omega:|u(x)|\ge\frac1k\}$, which is a compact subset of $\Omega$. So $u_k\in W^{1,p}_0(\Omega)$ by {prf:ref}`prop-sobolev-zero-boundary`(2). Where $u\ne0$, we have $u_k=u$ and $\nabla u_k=\nabla u$ for all large $k$, and where $u=0$, we have $u_k=0$ and $\nabla u_k=0$. By dominated convergence
$u_k\to u$ in $L^p(\Omega)$ and $\nabla u_k\to1_{\{u\ne0\}}\nabla u$ in $L^p(\Omega;\mathbb{R}^n)$. The latter limit is equal to $\nabla u$ by {prf:ref}`prop-weak-derivative-properties`(4). So $u_k\to u$ in $W^{1,p}(\Omega)$, and $u\in W^{1,p}_0(\Omega)$.
:::

## Functions that vanish on a part of the boundary

:::{prf:definition} Functions that vanish on a part of the boundary
:label: def-sobolev-partial-boundary

Let $\Omega$ be a bounded open set, $\Gamma\subseteq\partial\Omega$, and $1\le p<\infty$. The space $W^{1,p}_\Gamma(\Omega)$ is the closure in $W^{1,p}(\Omega)$ of the set of the restrictions to $\Omega$ of the test functions on $\mathbb{R}^n$ that vanish on a neighbourhood of $\overline\Gamma$.
:::

This is the space for boundary value problems in which the values of the solution are prescribed on $\Gamma$ only.

:::{prf:proposition} Properties of $W^{1,p}_\Gamma(\Omega)$
:label: prop-sobolev-partial-boundary

Let $\Omega$ be a bounded open set, $\Gamma\subseteq\partial\Omega$, and $1\le p<\infty$.

1. $W^{1,p}_\Gamma(\Omega)$ is a closed linear subspace of $W^{1,p}(\Omega)$ that contains $W^{1,p}_0(\Omega)$. If $\Gamma'\subseteq\Gamma$, then $W^{1,p}_\Gamma(\Omega)\subseteq W^{1,p}_{\Gamma'}(\Omega)$. If $\Gamma=\partial\Omega$, then $W^{1,p}_\Gamma(\Omega)=W^{1,p}_0(\Omega)$.
1. If $\Omega$ is a Lipschitz domain, then $W^{1,p}_\emptyset(\Omega)=W^{1,p}(\Omega)$, and $Tu=0$ $\sigma$-almost everywhere on $\Gamma$ for all $u\in W^{1,p}_\Gamma(\Omega)$.
1. If $\Omega$ is a Lipschitz domain and $\Gamma$ and $\partial\Omega\setminus\Gamma$ have disjoint closures, then $W^{1,p}_\Gamma(\Omega)$ consists of all $u\in W^{1,p}(\Omega)$ with $Tu=0$ $\sigma$-almost everywhere on $\Gamma$.

:::

:::{prf:proof}
(1) A test function on $\Omega$, extended by zero, vanishes on a neighbourhood of $\partial\Omega$, which contains $\overline\Gamma$. This gives the first claim, and the second is clear. If a test function $\varphi$ on $\mathbb{R}^n$ vanishes on a neighbourhood of $\partial\Omega$, its restriction to $\Omega$ is a test function on $\Omega$, because $\Omega$ is bounded.

(2) The first claim is {prf:ref}`cor-density-smooth-functions-lipschitz`. The trace of a test function that vanishes near $\overline\Gamma$ is $0$ on $\Gamma$, the trace operator is continuous, and a limit in $L^p(\partial\Omega)$ of functions that vanish on $\Gamma$ vanishes $\sigma$-almost everywhere on $\Gamma$.

(3) By (2) it remains to show that $u\in W^{1,p}_\Gamma(\Omega)$ if $u\in W^{1,p}(\Omega)$ and $Tu=0$ $\sigma$-almost everywhere on $\Gamma$. By {prf:ref}`lem-smooth-partition-of-unity` there is a test function $\zeta$ on $\mathbb{R}^n$ that is equal to $1$ on a neighbourhood of $\overline\Gamma$ and vanishes on $\partial\Omega\setminus\Gamma$.
Then $T(\zeta u)=\zeta\,Tu=0$ by {prf:ref}`prop-trace-properties`(3), so $\zeta u\in W^{1,p}_0(\Omega)\subseteq W^{1,p}_\Gamma(\Omega)$ by {prf:ref}`thm-trace-kernel`. Let $(\varphi_k)$ be a sequence of test functions on $\mathbb{R}^n$ whose restrictions converge to $u$ in $W^{1,p}(\Omega)$
({prf:ref}`cor-density-smooth-functions-lipschitz`). The test functions $(1-\zeta)\varphi_k$ vanish on a neighbourhood of $\overline\Gamma$, and their restrictions converge to $(1-\zeta)u$. So $(1-\zeta)u\in W^{1,p}_\Gamma(\Omega)$, and $u\in W^{1,p}_\Gamma(\Omega)$.
:::

:::{prf:theorem} Poincaré–Friedrichs inequality
:label: thm-poincare-friedrichs-inequality

Let $\Omega$ be a bounded connected Lipschitz domain, let $1\le p<\infty$, and let $\Gamma\subseteq\partial\Omega$ be a Borel set with $\sigma(\Gamma)>0$. There is a constant $C$ such that
$$
\|u\|_p\le C\,\|\nabla u\|_p\qquad\text{for all }u\in W^{1,p}_\Gamma(\Omega).
$$
:::

:::{prf:proof}
Suppose that there is no such constant. Then there are $v_k\in W^{1,p}_\Gamma(\Omega)$ with $\|v_k\|_p=1$ and $\|\nabla v_k\|_p\le\frac1k$ for $k\ge1$. By {prf:ref}`thm-rellich-kondrachov-lipschitz` we may pass to a subsequence that converges in $L^p(\Omega)$ to a function $v$ with $\|v\|_p=1$. By {prf:ref}`prop-weak-derivative-properties`(4) we have $\nabla v=0$, so
$v$ is equal to a constant $c$ ({prf:ref}`cor-zero-weak-gradient`), and $c\ne0$. As $\nabla v_k\to0=\nabla v$ in $L^p(\Omega;\mathbb{R}^n)$, the sequence converges to $v$ in $W^{1,p}(\Omega)$. Hence $Tv_k\to Tv=c$ in $L^p(\partial\Omega)$ ({prf:ref}`thm-trace-theorem`). But $Tv_k=0$ $\sigma$-almost everywhere on $\Gamma$ by {prf:ref}`prop-sobolev-partial-boundary`(2), and so
$c=0$ because $\sigma(\Gamma)>0$. This is a contradiction.
:::

The proof uses only that $Tu=0$ $\sigma$-almost everywhere on $\Gamma$. So the inequality holds, with one constant, for all $u\in W^{1,p}(\Omega)$ with this property. It shows that $\|\nabla u\|_p$ is a norm on $W^{1,p}_\Gamma(\Omega)$ that is equivalent to $\|u\|_{1,p}$. For $\Gamma=\partial\Omega$ this follows from the Poincaré inequality
({prf:ref}`thm-poincare-inequality`), which holds on all bounded open sets.

% history

Hadamard showed in 1906 for the disc that a continuous function on the boundary need not be the
boundary value of a function with a finite Dirichlet integral {cite:p}`Hadamard1906`. In 1954 Deny
and Lions proved, for $p=2$, $n\ge3$, and boundaries of class $C^1$, that the restriction of
continuous functions to the boundary extends to a continuous linear operator, whose values are
locally integrable on the boundary with the exponent $2(n-1)/(n-2)$, and they stated that the
functions with trace zero are the limits of test functions {cite:p}`DenyLions1954`.

Gagliardo described in 1957 what was then known about the converse problem, to characterise the
functions on the boundary that are traces of functions in $W^{1,p}(\Omega)$. For $p=2$ it had been
solved by Aronszajn, by Slobodetskij and Babich, and by Prodi. For $p>1$ there were sufficient
conditions and necessary conditions, by Miranda and by Nikol'skij, and Stampacchia had shown that
the traces are integrable on the boundary. Gagliardo took it as known that the trace can be
defined as a limit along suitable lines through the points of the boundary, or as the value of the
continuous linear operator that restricts continuous functions to the boundary, and he referred
for this to Morrey, Stampacchia, and Prodi and to the paper of Deny and Lions. He characterised
the traces for $p>1$ by the summability of difference quotients, and he proved that for $p=1$
every integrable function on the boundary is a trace. His open sets are the bounded Lipschitz
domains of this page {cite:p}`Gagliardo1957`.

Showalter proves the trace theorem and the description of its kernel for $p=2$ and boundaries of
class $C^1$, by flattening the boundary {cite:p}`Showalter1994`. In the survey of Lamberti and
Provenzano both are stated for bounded domains with Lipschitz boundary and derivatives of all
orders, with a reference to the book of Nečas for the proof of the first {cite:p}`LambertiProvenzano2020`. This book appeared in
French in 1967. It proves for bounded domains with Lipschitz boundary that the trace is a bounded operator into a space $L^q$ of
the boundary, where $1/q=1/p-(p-1)/((n-1)p)$ if $p<n$, and that the functions with trace zero form the closure of the test
functions (Section 2.4, Theorems 4.2, 4.6, and 4.10, pp. 79–82 of {cite}`Necas2012`).
Brezis proves the trace inequality for the half-space, the
criterion for continuous functions that vanish on the boundary, and the criterion by extension by
zero, and he states the trace theorem and Green's formula without complete proofs
{cite:p}`Brezis2011`. The chain rule is also in the book of Gilbarg and Trudinger
{cite:p}`GilbargTrudinger2001`. Bauer, Pauly, and Schomburg state the Poincaré–Friedrichs
inequality for $p=2$ and bounded domains in $\mathbb{R}^3$, as a consequence of the compact
embedding {cite:p}`BauerPaulySchomburg2016`. In the proofs on this page the surface measure is
defined by the divergence formula, and the trace inequality follows from this formula for a vector
field that points out of the domain along the whole boundary.

% formalisation-note

The results on traces are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev`, by the Tau Ceti contributors, except where the next sentences say otherwise: the half-space in `Trace/Hyperplane.lean`, `Trace/Extension.lean`, `Trace/IntegrationByParts.lean`, `Trace/Green.lean`, and `Trace/Kernel.lean`; the trace operator of a bounded
Lipschitz domain and its kernel in `LipschitzDomain/Trace/Intrinsic.lean` and `LipschitzDomain/Trace/Exponent.lean`; the chain rule in `W1p/ChainRule.lean`; the criterion for continuous functions in `W1p/VanishingBoundary.lean`; the unbounded trace in `W1p/LogLogTraceExample.lean`; and the functions that vanish on a part of the boundary, with the
Poincaré–Friedrichs inequality, in `W1p/BoundaryPart.lean` and `LipschitzDomain/BoundaryPart.lean`. The surface measure is there the normalised Hausdorff measure of dimension $n-1$, and its values in Lipschitz charts are computed in `LipschitzDomain/SurfaceMeasure.lean`. The divergence formula and Green's formula are formalised for the half-space, but not for
Lipschitz domains, and {prf:ref}`prop-zero-extension-lipschitz` is formalised for the half-space only.
