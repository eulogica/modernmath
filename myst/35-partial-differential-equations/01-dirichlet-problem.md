(sec-dirichlet-problem)=
# The Dirichlet problem for elliptic equations

The Dirichlet problem asks for a solution of an elliptic partial differential equation in an open set that has given values on the boundary. In its weak form the equation is tested against functions that vanish on the boundary, and the solution is sought in the Sobolev space of the functions that are square
integrable together with their first derivatives. If the bilinear form of the equation is coercive, the Lax–Milgram theorem gives existence and uniqueness. If the form is moreover symmetric, the solution is the function that minimises an energy: this is Dirichlet's principle. For example, for a bounded open set $\Omega\subseteq\mathbb{R}^n$ and $f\in L^2(\Omega)$ the Poisson equation
$-\Delta u=f$ in $\Omega$ with $u=0$ on the boundary has exactly one weak solution, and this is the minimiser of $\frac12\int_\Omega|\nabla u|^2\,dx-\int_\Omega fu\,dx$.

This page contains:

* uniformly elliptic operators in divergence form with their bilinear forms ({prf:ref}`def-uniformly-elliptic` and {prf:ref}`def-elliptic-form`), and conditions under which the forms are coercive ({prf:ref}`prop-elliptic-form-estimates`);
* weak solutions of the Dirichlet problem ({prf:ref}`def-weak-solution-dirichlet`) and their relation to classical solutions ({prf:ref}`prop-weak-classical-solutions` and {prf:ref}`prop-classical-solutions-zero`);
* the existence and uniqueness of weak solutions ({prf:ref}`thm-dirichlet-problem`), Dirichlet's principle ({prf:ref}`thm-dirichlet-principle`), and the Poisson equation ({prf:ref}`cor-poisson-equation`);
* Hadamard's example of continuous boundary values for which no continuously differentiable function has a finite Dirichlet integral ({prf:ref}`ex-hadamard`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) are in force: the set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, functions are real-valued, and integrals refer to Lebesgue measure. We say that $\Omega$ *has width at most* $d>0$ if it lies between two parallel hyperplanes at distance $d$. A bounded set has
width at most its diameter. The norm of $H^1(\Omega)$ is $\|u\|_{1,2}=(\|u\|_2^2+\|\nabla u\|_2^2)^{1/2}$. The coefficients of the operators are measurable functions, and conditions on them are required almost everywhere. Existence for $c\ge0$ without smallness conditions on the terms of first order is {prf:ref}`thm-dirichlet-problem-nonnegative`. The regularity of weak solutions is the subject of [](#sec-interior-regularity) and [](#sec-boundary-regularity).

## Elliptic operators and their bilinear forms

:::{prf:definition} Uniformly elliptic operator
:label: def-uniformly-elliptic

Let $A=(a_{ij})$ be a measurable map from $\Omega$ to the real $n\times n$ matrices, and let $0<\lambda\le\Lambda$. Then $A$ is *uniformly elliptic* on $\Omega$ with constants $\lambda$ and $\Lambda$ if for almost every $x\in\Omega$
$$
A(x)\xi\cdot\xi\ge\lambda|\xi|^2\quad\text{and}\quad|A(x)\xi|\le\Lambda|\xi|\qquad\text{for all }\xi\in\mathbb{R}^n.
$$
Let moreover $b\colon\Omega\to\mathbb{R}^n$ and $c\colon\Omega\to\mathbb{R}$ be measurable and bounded, with $|b|\le\beta$ and $|c|\le\gamma$. The *uniformly elliptic operator in divergence form* with coefficients $A$, $b$, and $c$ is
$$
Lu=-\operatorname{div}(A\nabla u)+b\cdot\nabla u+cu=-\sum_{i,j=1}^n\partial_i(a_{ij}\,\partial_ju)+\sum_{i=1}^nb_i\,\partial_iu+cu.
$$
:::

For $A$ the identity matrix, $b=0$, and $c=0$ this is $-\Delta$, where $\Delta=\sum_i\partial_i^2$ is the Laplace operator. As the coefficients need not be differentiable, the expression has a meaning only through the following bilinear form, which arises from it by integration by parts.

:::{prf:definition} Bilinear form of an elliptic operator
:label: def-elliptic-form

Let $L$ be a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A$, $b$, and $c$. Its bilinear form is
$$
a_L(u,v)=\int_\Omega\bigl(A\nabla u\cdot\nabla v+(b\cdot\nabla u)\,v+cuv\bigr)\,dx\qquad\text{for }u,v\in H^1(\Omega).
$$
:::

:::{prf:proposition} Boundedness and coercivity
:label: prop-elliptic-form-estimates

Let $L$ be as in {prf:ref}`def-elliptic-form`, with constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$.

1. The form $a_L$ is bounded: $|a_L(u,v)|\le(\Lambda+\beta+\gamma)\,\|u\|_{1,2}\|v\|_{1,2}$ for all $u,v\in H^1(\Omega)$.
1. (Gårding's inequality) For all $u\in H^1(\Omega)$ we have $a_L(u,u)\ge\frac\lambda2\|\nabla u\|_2^2-\bigl(\frac{\beta^2}{2\lambda}+\gamma\bigr)\|u\|_2^2$.
1. If $\Omega$ has width at most $d$, if $c\ge0$, and if $\beta d<\lambda$, then $a_L$ is coercive on $H^1_0(\Omega)$:
   $$
   a_L(u,u)\ge\frac{\lambda-\beta d}{1+d^2}\,\|u\|_{1,2}^2\qquad\text{for all }u\in H^1_0(\Omega).
   $$
1. If there is $\delta>0$ with $c\ge\delta$ and $\beta^2<4\lambda\delta$, then $a_L$ is coercive on $H^1(\Omega)$.

:::

:::{prf:proof}
(1) By the Cauchy–Schwarz inequality the three terms are at most $\Lambda\|\nabla u\|_2\|\nabla v\|_2$, $\beta\|\nabla u\|_2\|v\|_2$, and $\gamma\|u\|_2\|v\|_2$.

(2) Ellipticity gives $a_L(u,u)\ge\lambda\|\nabla u\|_2^2-\beta\|\nabla u\|_2\|u\|_2-\gamma\|u\|_2^2$, and $\beta st\le\frac\lambda2s^2+\frac{\beta^2}{2\lambda}t^2$ for $s,t\ge0$.

(3) As $c\ge0$, we have $a_L(u,u)\ge\lambda\|\nabla u\|_2^2-\beta\|\nabla u\|_2\|u\|_2$. The Poincaré inequality $\|u\|_2\le d\|\nabla u\|_2$ ({prf:ref}`thm-poincare-inequality`) shows that this is at least $(\lambda-\beta d)\|\nabla u\|_2^2$, and $\|u\|_{1,2}^2\le(1+d^2)\|\nabla u\|_2^2$ by
{prf:ref}`cor-poincare-boundary-values`(1).

(4) We have $a_L(u,u)\ge q(\|\nabla u\|_2,\|u\|_2)$ with $q(s,t)=\lambda s^2-\beta st+\delta t^2$. This quadratic form in $(s,t)$ is positive definite, because $\beta^2<4\lambda\delta$, so there is $\alpha>0$ with $q(s,t)\ge\alpha(s^2+t^2)$ for all $s,t\in\mathbb{R}$.
:::

:::{prf:example} The Dirichlet integral on the whole space
:label: ex-dirichlet-form-whole-space

For $\Omega=\mathbb{R}^n$ we have $H^1_0(\mathbb{R}^n)=H^1(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-boundary`(3)). The form $\int\nabla u\cdot\nabla v\,dx$ of $-\Delta$ is not coercive on this space, because there is no constant $C$ with $\|u\|_2\le C\|\nabla u\|_2$ for all $u$ ({prf:ref}`ex-poincare-whole-space`). The form
$\int(\nabla u\cdot\nabla v+\delta uv)\,dx$ of $-\Delta+\delta$ is coercive for every $\delta>0$.
:::

## Weak solutions

:::{prf:definition} Weak solution of the Dirichlet problem
:label: def-weak-solution-dirichlet

Let $L$ be a uniformly elliptic operator in divergence form on $\Omega$, let $g\in H^1(\Omega)$ and $\ell\in H^{-1}(\Omega)$. A *weak solution* of the Dirichlet problem
$$
Lu=\ell\ \text{ in }\Omega,\qquad u=g\ \text{ on }\partial\Omega,
$$
is a function $u\in g+H^1_0(\Omega)$ with $a_L(u,v)=\ell(v)$ for all $v\in H^1_0(\Omega)$.
:::

A function $f\in L^2(\Omega)$ defines the functional $\ell(v)=\int_\Omega fv\,dx$, and we then write $Lu=f$. More generally $f\in L^2(\Omega)$ and $F\in L^2(\Omega;\mathbb{R}^n)$ define $\ell(v)=\int_\Omega(fv-F\cdot\nabla v)\,dx$, which stands for the right-hand side $f+\operatorname{div}F$.

:::{prf:proposition} Test functions and classical solutions
:label: prop-weak-classical-solutions

Let $L$, $g$, and $\ell$ be as in {prf:ref}`def-weak-solution-dirichlet`, and let $u\in g+H^1_0(\Omega)$.

1. If $a_L(u,\varphi)=\ell(\varphi)$ for all test functions $\varphi$ on $\Omega$, then $u$ is a weak solution.
1. Let the functions $a_{ij}$ be continuously differentiable, let $b$ and $c$ be continuous, let $f\in L^2(\Omega)$ be continuous, and let $u$ be twice continuously differentiable on $\Omega$. Then $u$ is a weak solution of $Lu=f$ in $\Omega$, $u=g$ on $\partial\Omega$, if and only if $Lu(x)=f(x)$ for all $x\in\Omega$.

:::

:::{prf:proof}
(1) Both sides of the equation are continuous in $\varphi$ for the norm of $H^1(\Omega)$ ({prf:ref}`prop-elliptic-form-estimates`(1)), and the test functions are dense in $H^1_0(\Omega)$ by definition.

(2) The map $A\nabla u$ is continuously differentiable, so its components have their classical derivatives as weak derivatives ({prf:ref}`prop-weak-derivative-properties`(2)). So $\int_\Omega A\nabla u\cdot\nabla\varphi\,dx=-\int_\Omega\operatorname{div}(A\nabla u)\,\varphi\,dx$, that is,
$a_L(u,\varphi)-\int_\Omega f\varphi\,dx=\int_\Omega(Lu-f)\,\varphi\,dx$ for all test functions $\varphi$. By (1) $u$ is a weak solution if and only if this is $0$ for all $\varphi$. By {prf:ref}`lem-fundamental-lemma-calculus-variations` this means that $Lu=f$ almost everywhere, and both functions are continuous.
:::

:::{prf:proposition} Classical solutions with boundary values zero
:label: prop-classical-solutions-zero

Let $\Omega$ be bounded, and let $w$ be a continuous function on $\overline{\Omega}$ that is twice continuously differentiable on $\Omega$ and equal to $0$ on $\partial\Omega$, with $\Delta w\in L^2(\Omega)$. Then $w\in H^1_0(\Omega)$, and $w$ is a weak solution of $-\Delta u=f$ in $\Omega$, $u=0$ on $\partial\Omega$, for $f=-\Delta w$.
:::

:::{prf:proof}
Let $\chi$ be an infinitely differentiable function on $\mathbb{R}$ with $0\le\chi\le1$, $\chi(s)=0$ for $|s|\le1$, and $\chi(s)=1$ for $|s|\ge2$, and let $G(s)=\int_0^s\chi(t)\,dt$. Then $|G(s)|\le|s|$ and $|G(s)-s|\le2$ for all $s$. For $\varepsilon>0$ let $w_\varepsilon=\varepsilon\,G(w/\varepsilon)$ on $\Omega$. This function is twice
continuously differentiable, it vanishes outside the compact subset $\{|w|\ge\varepsilon\}$ of $\Omega$, and $\nabla w_\varepsilon=\chi(w/\varepsilon)\nabla w$ is also its weak gradient ({prf:ref}`prop-weak-derivative-properties`(2)). So $w_\varepsilon\in H^1_0(\Omega)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)), and integration by parts gives
$$
\int_\Omega|\nabla w_\varepsilon|^2\,dx\le\int_\Omega\chi(w/\varepsilon)\,|\nabla w|^2\,dx=\int_\Omega\nabla w\cdot\nabla w_\varepsilon\,dx=-\int_\Omega w_\varepsilon\,\Delta w\,dx\le\sup|w|\int_\Omega|\Delta w|\,dx.
$$
The right-hand side is finite and does not depend on $\varepsilon$. As $|w_\varepsilon-w|\le2\varepsilon$ and $\Omega$ is bounded, $w_\varepsilon\to w$ in $L^2(\Omega)$ for $\varepsilon\to0$. So $w\in H^1(\Omega)$, and $w_{1/k}\rightharpoonup w$ in $H^1(\Omega)$ for $k\to\infty$ ({prf:ref}`prop-sobolev-weak-limits`(2)). As $H^1_0(\Omega)$ is weakly closed
({prf:ref}`prop-sobolev-zero-boundary`(4)), $w\in H^1_0(\Omega)$. The last claim is {prf:ref}`prop-weak-classical-solutions`(2).
:::

:::{prf:theorem} Existence and uniqueness of weak solutions
:label: thm-dirichlet-problem

Let $L$ be a uniformly elliptic operator in divergence form on $\Omega$ whose bilinear form $a_L$ is coercive on $H^1_0(\Omega)$ with constant $\alpha>0$. This holds for example if $\Omega$ has width at most $d$, $c\ge0$, and $\beta d<\lambda$. Then for all $g\in H^1(\Omega)$ and $\ell\in H^{-1}(\Omega)$ the Dirichlet problem $Lu=\ell$ in $\Omega$,
$u=g$ on $\partial\Omega$, has exactly one weak solution $u$, and
$$
\|u-g\|_{1,2}\le\frac1\alpha\bigl(\|\ell\|+(\Lambda+\beta+\gamma)\,\|g\|_{1,2}\bigr).
$$
:::

:::{prf:proof}
The space $H^1(\Omega)$ is a Hilbert space ({prf:ref}`thm-sobolev-space-banach`), and $a_L$ is bounded on it with $\|a_L\|\le\Lambda+\beta+\gamma$. So the claim is {prf:ref}`cor-weak-equation-affine`(1) for the closed subspace $V=H^1_0(\Omega)$. The example is {prf:ref}`prop-elliptic-form-estimates`(3).
:::

## Dirichlet's principle

:::{prf:theorem} Dirichlet's principle
:label: thm-dirichlet-principle

Let $\Omega$ have width at most $d$, let $A$ be uniformly elliptic on $\Omega$ with symmetric matrices $A(x)$, and let $c\ge0$ be measurable and bounded. Let $g\in H^1(\Omega)$ and $\ell\in H^{-1}(\Omega)$. The functional
$$
E(w)=\frac12\int_\Omega\bigl(A\nabla w\cdot\nabla w+cw^2\bigr)\,dx-\ell(w-g)
$$
has exactly one minimiser $u$ on $g+H^1_0(\Omega)$. It is the weak solution of
$$
-\operatorname{div}(A\nabla u)+cu=\ell\ \text{ in }\Omega,\qquad u=g\ \text{ on }\partial\Omega,
$$
and every minimising sequence for $E$ on $g+H^1_0(\Omega)$ converges to $u$ in the norm of $H^1(\Omega)$.
:::

:::{prf:proof}
The form $a_L$ with $b=0$ is symmetric and bounded, and it is coercive on $H^1_0(\Omega)$ by {prf:ref}`prop-elliptic-form-estimates`(3) with $\beta=0$. So this is {prf:ref}`cor-weak-equation-affine`(2).
:::

For $A$ the identity matrix, $c=0$, and $\ell=0$ the functional is the Dirichlet integral $\frac12\int_\Omega|\nabla w|^2\,dx$. So on a bounded open set the function with given boundary values $g\in H^1(\Omega)$ and least Dirichlet integral is the weak solution of the Laplace equation $\Delta u=0$ with these boundary values.

:::{prf:corollary} Poisson equation
:label: cor-poisson-equation

Let $\Omega$ have width at most $d$. For every $f\in L^2(\Omega)$ there is exactly one $u\in H^1_0(\Omega)$ with
$$
\int_\Omega\nabla u\cdot\nabla v\,dx=\int_\Omega fv\,dx\qquad\text{for all }v\in H^1_0(\Omega),
$$
the weak solution of $-\Delta u=f$ in $\Omega$, $u=0$ on $\partial\Omega$. We have $\|\nabla u\|_2\le d\|f\|_2$ and $\|u\|_2\le d^2\|f\|_2$. If $\Omega$ is bounded, the map $f\mapsto u$ is a compact operator from $L^2(\Omega)$ to $L^2(\Omega)$.
:::

:::{prf:proof}
{prf:ref}`thm-dirichlet-problem` with $g=0$ gives existence and uniqueness, so the map $f\mapsto u$ is linear. For $v=u$ we have $\|\nabla u\|_2^2=\int_\Omega fu\,dx\le\|f\|_2\|u\|_2\le d\,\|f\|_2\|\nabla u\|_2$ by {prf:ref}`thm-poincare-inequality`. This gives the first estimate, and with the
Poincaré inequality it gives the second one. So $f\mapsto u$ is a bounded operator from $L^2(\Omega)$ to $H^1_0(\Omega)$ ({prf:ref}`cor-poincare-boundary-values`(1)). If $\Omega$ is bounded, the inclusion of $H^1_0(\Omega)$ in $L^2(\Omega)$ is compact ({prf:ref}`thm-rellich-kondrachov`), and so is the composition.
:::

Dirichlet's principle needs one admissible function with a finite Dirichlet integral. If the boundary values are not zero but only continuous, there may be none, although the boundary value problem has a classical solution.

:::{prf:example} Hadamard's example
:label: ex-hadamard

Let $D$ be the open unit disc in the plane, with polar coordinates $(r,\theta)$. The series $h(\theta)=\sum_{k\ge1}2^{-k}\cos(4^k\theta)$ converges uniformly, so $h$ is a continuous function on the unit circle. The function $u=\sum_{k\ge1}2^{-k}r^{4^k}\cos(4^k\theta)$ is continuous on the closed disc and satisfies
$\Delta u=0$ in $D$ and $u=h$ on the circle. But every continuous function $v$ on the closed disc that is continuously differentiable in $D$ and equal to $h$ on the circle satisfies
$$
\int_D|\nabla v|^2\,dx=\infty.
$$
To prove this let $m=4^k$ with $k\ge1$, and for $0<r\le1$ let $\alpha_m(r)=\frac1\pi\int_0^{2\pi}v(r,\theta)\cos(m\theta)\,d\theta$. This function is continuous on $(0,1]$ with $\alpha_m(1)=2^{-k}$. For $r<1$ we have
$$
\alpha_m'(r)=\frac1\pi\int_0^{2\pi}\partial_rv\,\cos(m\theta)\,d\theta,\qquad m\,\alpha_m(r)=-\frac1\pi\int_0^{2\pi}\partial_\theta v\,\sin(m\theta)\,d\theta.
$$
By Bessel's inequality ({prf:ref}`thm-orthonormal-sets`(1)) for the orthonormal functions $\pi^{-1/2}\cos(m\theta)$ and $\pi^{-1/2}\sin(m\theta)$ in $L^2(0,2\pi)$ we have $\sum_m\alpha_m'(r)^2\le\frac1\pi\int_0^{2\pi}(\partial_rv)^2\,d\theta$ and $\sum_mm^2\alpha_m(r)^2\le\frac1\pi\int_0^{2\pi}(\partial_\theta v)^2\,d\theta$. As $|\nabla v|^2=(\partial_rv)^2+r^{-2}(\partial_\theta v)^2$, we obtain
$$
\int_D|\nabla v|^2\,dx\ge\pi\sum_m\int_0^1\Bigl(r\,\alpha_m'(r)^2+\frac{m^2}r\,\alpha_m(r)^2\Bigr)\,dr,
$$
and the integrand is at least $2m\,|\alpha_m(r)\,\alpha_m'(r)|\ge m\,(\alpha_m^2)'(r)$. Assume that the left-hand side is finite. Then $\int_0^1\frac1r\alpha_m(r)^2\,dr<\infty$, so there are $r_j\to0$ with $\alpha_m(r_j)\to0$. Integration from $r_j$ to $1$ shows that the $m$-th term of the sum is at least
$m\,\alpha_m(1)^2=4^k\cdot4^{-k}=1$. So the sum is infinite, a contradiction.
:::

% history

Hilbert called Dirichlet's principle the inference to the existence of a minimising function that
Gauss in 1839, Thomson in 1847, and Dirichlet in 1856 had applied to boundary value problems, and
he said that Weierstrass was the first to see that it is inadmissible. In the same paper, which is
a reprint of 1904 of a memoir of 1901, he turned the principle into a rigorous proof of the
existence of potential functions on Riemann surfaces {cite:p}`Hilbert1904`; Riemann had used the
principle for this purpose. Hadamard remarked in 1906 that Hilbert's method needs a function with
the given boundary values and a finite Dirichlet integral, and he showed for the disc that such a
function need not exist if the boundary values are only continuous {cite:p}`Hadamard1906`. His
example is the one on this page.

In the weak form of the problem the boundary values are given by a function in $H^1(\Omega)$.
Stampacchia treated in this way elliptic equations with discontinuous coefficients in 1965
{cite:p}`Stampacchia1965`. Gilbarg and Trudinger prove that the Dirichlet problem for a uniformly
elliptic operator with bounded coefficients on a bounded open set has a unique weak solution under
a condition on the signs of the coefficients, which for the operators of this page is $c\ge0$,
without the smallness condition of {prf:ref}`thm-dirichlet-problem` on $b$
{cite:p}`GilbargTrudinger2001`. This is {prf:ref}`thm-dirichlet-problem-nonnegative`. Showalter adds a multiple of the identity to an elliptic form to make
it coercive, by an estimate like the inequality of Gårding here {cite:p}`Showalter1994`. The estimates
for the bilinear forms and the existence theorem on this page follow the lecture notes of Hunter {cite:p}`Hunter2014`, and Dirichlet's principle is
stated as in the book of Brezis {cite:p}`Brezis2011` and in the lecture notes of Cristoferi and
Sonner {cite:p}`CristoferiSonner2023`.

% formalisation-note

The results on weak solutions are formalised in Tau Ceti, in the folder `TauCeti/Analysis/PDE`: ellipticity in `Ellipticity/Basic.lean`, the bilinear forms and their coercivity in `EnergyForm`, the Dirichlet problem in `DirichletProblem.lean` and `DirichletProblem/Poincare.lean`, classical solutions in
`ClassicalSolution.lean`, and the compactness of the solution operator in `Spectrum/Basic.lean` (by the Tau Ceti contributors). They rest on the Lax–Milgram theorem in Mathlib, by Daniel Roca González. {prf:ref}`ex-hadamard` is not formalised. Tau Ceti also proves the existence of weak solutions of the quasilinear equations
$-\operatorname{div}(A(x,u)\nabla u)=\ell$, in `Quasilinear/Existence.lean`, by means of Schauder's fixed-point theorem.
