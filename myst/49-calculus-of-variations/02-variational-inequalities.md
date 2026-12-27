(sec-variational-inequalities)=
# Variational inequalities

A variational inequality is the condition that a minimiser of a functional on a convex set satisfies: the derivative of the functional at the minimiser is not negative in any direction that leads into the set. If the set is an
affine subspace, the inequality is an equation, the weak form of the Euler–Lagrange equation. For example, the point $u$ of a closed convex subset $K$ of a Hilbert space that is nearest to a given point $f$ is characterised by the
inequalities $\langle u-f,v-u\rangle\ge0$ for all $v\in K$. For the quadratic functional of a coercive bilinear form on a Hilbert space the inequality has a unique solution on every nonempty closed convex set.
By Stampacchia's theorem this holds even for coercive forms that are not symmetric, where no functional is minimised.

This page contains:

* the first variation of a functional at a minimum ({prf:ref}`thm-first-variation`), and the proof that the variational inequality characterises the minima of convex functionals ({prf:ref}`prop-convex-variational-inequality`);
* quadratic functionals ({prf:ref}`def-quadratic-functional`), with the existence, uniqueness, and stability of their minima on closed convex sets ({prf:ref}`thm-quadratic-minimum`);
* Stampacchia's theorem on variational inequalities for bilinear forms ({prf:ref}`thm-stampacchia`), and weak equations on affine subspaces ({prf:ref}`cor-weak-equation-affine`);
* the projection onto a convex set and the obstacle problem as examples ({prf:ref}`ex-projection-variational` and {prf:ref}`ex-obstacle-problem`).

**Conventions.** Vector spaces are real. Minimisers, minimising sequences, and convex and coercive functionals are those of [](#sec-direct-method). A *local minimiser* of a function $J$ on a subset $S$ of a normed space is a point $u\in S$ such that $J(u)\le J(v)$ for all $v\in S$ in a
neighbourhood of $u$.

## The first variation

:::{prf:theorem} First variation at a minimum
:label: thm-first-variation

Let $X$ be a Banach space, $W\subseteq X$ an open set, $J\colon W\to\mathbb{R}$ a function, $S\subseteq W$, and $u$ a local minimiser of $J$ on $S$.

1. Let $v\in X$ be such that $u+tv\in S$ for all sufficiently small $t>0$. If the one-sided directional derivative $J'_+(u;v)$ exists, then $J'_+(u;v)\ge0$.
1. If $S$ is convex and $J$ is Gâteaux differentiable at $u$, then $DJ(u)(v-u)\ge0$ for all $v\in S$.
1. If $S=W\cap(u+V)$ for a linear subspace $V$ of $X$ and $J$ is Gâteaux differentiable at $u$, then $DJ(u)v=0$ for all $v\in V$. In particular $DJ(u)=0$ if $S=W$.

:::

:::{prf:proof}
(1) For small $t>0$ we have $J(u+tv)\ge J(u)$, so the quotients $\frac1t(J(u+tv)-J(u))$ and their limit are not negative.

(2) As $S$ is convex, $u+t(v-u)\in S$ for $0\le t\le1$, and (1) applies to the direction $v-u$.

(3) As $W$ is open, $u\pm tv\in S$ for all small $t>0$. So $DJ(u)v\ge0$ and $DJ(u)(-v)\ge0$ by (1).
:::

:::{prf:proposition} Minima of convex functionals
:label: prop-convex-variational-inequality

Let $X$ be a Banach space, $W\subseteq X$ an open set, $S\subseteq W$ a convex set, $u\in S$, and $J\colon W\to\mathbb{R}$ a function that is convex on $S$ and Gâteaux differentiable at $u$. Then $J(v)\ge J(u)+DJ(u)(v-u)$ for all $v\in S$, and the following are equivalent:

- (a) $u$ is a minimiser of $J$ on $S$;
- (b) $u$ is a local minimiser of $J$ on $S$;
- (c) $DJ(u)(v-u)\ge0$ for all $v\in S$.

:::

:::{prf:proof}
For $v\in S$ and $0<t<1$ we have $J(u+t(v-u))\le(1-t)J(u)+tJ(v)$, that is, $\frac1t\bigl(J(u+t(v-u))-J(u)\bigr)\le J(v)-J(u)$. For $t\to0$ this gives $DJ(u)(v-u)\le J(v)-J(u)$, which is the first claim, and it shows that (c) implies (a). Clearly (a) implies (b), and (b) implies (c) by
{prf:ref}`thm-first-variation`(2).
:::

## Quadratic functionals

:::{prf:definition} Quadratic functional
:label: def-quadratic-functional

Let $X$ be a normed space. A bilinear form $a\colon X\times X\to\mathbb{R}$ is *bounded* if there is a constant $C$ with $|a(u,v)|\le C\|u\|\,\|v\|$ for all $u,v\in X$. The least such constant is denoted by $\|a\|$. The form $a$ is *symmetric* if $a(u,v)=a(v,u)$ for all $u,v\in X$. It is
*coercive* on a linear subspace $V$ of $X$, with constant $\alpha>0$, if $a(v,v)\ge\alpha\|v\|^2$ for all $v\in V$. For a bounded bilinear form $a$ and $\ell\in X^*$ the functional
$$
J(u)=\tfrac12\,a(u,u)-\ell(u)
$$
on $X$ is the *quadratic functional* of $a$ and $\ell$.
:::

:::{prf:proposition} Properties of quadratic functionals
:label: prop-quadratic-functional

Let $X$ be a Banach space, $a$ a bounded bilinear form on $X$, $\ell\in X^*$, and $J$ the quadratic functional of $a$ and $\ell$.

1. The functional $J$ is continuous, and it is Gâteaux differentiable at every $u\in X$ with $DJ(u)v=\frac12(a(u,v)+a(v,u))-\ell(v)$. If $a$ is symmetric, then $DJ(u)v=a(u,v)-\ell(v)$ and
   $$
   J(u+v)=J(u)+a(u,v)-\ell(v)+\tfrac12\,a(v,v)\qquad\text{for all }u,v\in X.
   $$
1. For all $u,v\in X$ and $t\in\mathbb{R}$ we have
   $$
   J((1-t)u+tv)=(1-t)J(u)+tJ(v)-\tfrac12\,t(1-t)\,a(u-v,u-v).
   $$
   So if $S\subseteq X$ is convex and $a(u-v,u-v)\ge0$ for all $u,v\in S$, then $J$ is convex on $S$, and it is weakly lower semicontinuous on $S$. If $a(u-v,u-v)>0$ for all $u\ne v$ in $S$, then $J$ is strictly convex on $S$.
1. Let $S\subseteq X$, let $\alpha>0$, and let $a(u-v,u-v)\ge\alpha\|u-v\|^2$ for all $u,v\in S$. Then $J$ is coercive on $S$. In particular, if $a$ is coercive on a linear subspace $V$ of $X$, then $J$ is coercive on $g+V$ for every $g\in X$.

:::

:::{prf:proof}
(1) By bilinearity $J(u+v)=J(u)+\frac12(a(u,v)+a(v,u))-\ell(v)+\frac12a(v,v)$. If we replace $v$ by $tv$, divide by $t$, and let $t\to0$, we obtain the derivative. As $|a(v,v)|\le\|a\|\,\|v\|^2$, the formula also shows that $J$ is continuous.

(2) Let $w=(1-t)u+tv$. Then $(1-t)a(u,u)+ta(v,v)-a(w,w)=t(1-t)\bigl(a(u,u)-a(u,v)-a(v,u)+a(v,v)\bigr)=t(1-t)\,a(u-v,u-v)$, and $\ell(w)=(1-t)\ell(u)+t\ell(v)$. The claims on convexity follow, and $J$ is weakly lower semicontinuous on $S$ by {prf:ref}`thm-convex-weakly-lsc`.

(3) Let $u\in S$ be fixed. By the first formula in the proof of (1), for $v\in S$ and $w=v-u$ we have $J(v)\ge J(u)-(\|a\|\,\|u\|+\|\ell\|)\|w\|+\frac\alpha2\|w\|^2$. The right-hand side tends to $\infty$ with $\|v\|$, so $J$ is coercive on $S$ ({prf:ref}`prop-coercive-criteria`).
:::

:::{prf:theorem} Minima of quadratic functionals on convex sets
:label: thm-quadratic-minimum

Let $H$ be a Hilbert space, $a$ a symmetric bounded bilinear form on $H$, $\ell\in H^*$, and $J$ their quadratic functional. Let $K\subseteq H$ be a nonempty closed convex set and $\alpha>0$ such that $a(v-w,v-w)\ge\alpha\|v-w\|^2$ for all $v,w\in K$.

1. The functional $J$ has exactly one minimiser $u$ on $K$. It is the only element $u$ of $K$ with
   $$
   a(u,v-u)\ge\ell(v-u)\qquad\text{for all }v\in K.
   $$
1. For all $v\in K$ we have $\frac\alpha2\|v-u\|^2\le J(v)-J(u)$. So every minimising sequence for $J$ on $K$ converges to $u$ in norm.

:::

:::{prf:proof}
By {prf:ref}`prop-quadratic-functional` the functional $J$ is continuous, strictly convex, and coercive on $K$. Hilbert spaces are reflexive ({prf:ref}`ex-reflexive-spaces`), so $J$ has exactly one minimiser on $K$ ({prf:ref}`cor-convex-minimum`). As $DJ(u)(v-u)=a(u,v-u)-\ell(v-u)$, the minimisers are the solutions
of the inequality in (1) by {prf:ref}`prop-convex-variational-inequality`. For $v\in K$ the expansion of {prf:ref}`prop-quadratic-functional`(1) and the inequality give
$J(v)-J(u)=a(u,v-u)-\ell(v-u)+\frac12a(v-u,v-u)\ge\frac\alpha2\|v-u\|^2$.
:::

:::{prf:example} Projection onto a convex set
:label: ex-projection-variational

Let $H$ be a Hilbert space, $f\in H$, $a(u,v)=\langle u,v\rangle$, and $\ell(v)=\langle f,v\rangle$. Then $J(v)=\frac12\|v-f\|^2-\frac12\|f\|^2$. So the minimiser of $J$ on a nonempty closed convex set $K$ is the point $P_Kf$ of $K$ that is nearest to $f$, and the variational inequality is the characterisation
$\langle f-u,v-u\rangle\le0$ of $u=P_Kf$ in {prf:ref}`thm-closed-convex-projection`. A sequence $(v_k)$ in $K$ with $\|v_k-f\|\to\operatorname{dist}(f,K)$ converges to $P_Kf$ in norm.
:::

## Forms that are not symmetric

If the form $a$ is not symmetric, the variational inequality for $a$ is not the condition for a minimum of the quadratic functional of $a$, because the derivative of this functional contains only the symmetric part of $a$. The inequality has a unique solution nevertheless.

:::{prf:theorem} Stampacchia's theorem
:label: thm-stampacchia

Let $H$ be a Hilbert space, $a$ a bounded bilinear form on $H$ that is coercive on $H$ with constant $\alpha>0$, and $K\subseteq H$ a nonempty closed convex set. For every $\ell\in H^*$ there is exactly one $u\in K$ with
$$
a(u,v-u)\ge\ell(v-u)\qquad\text{for all }v\in K.
$$
If $u_1$ and $u_2$ are the solutions for $\ell_1$ and $\ell_2$, then $\|u_1-u_2\|\le\frac1\alpha\|\ell_1-\ell_2\|$.
:::

:::{prf:proof}
If $u_1$ and $u_2$ are solutions for $\ell_1$ and $\ell_2$, then $a(u_1,u_2-u_1)\ge\ell_1(u_2-u_1)$ and $a(u_2,u_1-u_2)\ge\ell_2(u_1-u_2)$. We add these inequalities and obtain $a(u_1-u_2,u_1-u_2)\le(\ell_1-\ell_2)(u_1-u_2)$. So $\alpha\|u_1-u_2\|^2\le\|\ell_1-\ell_2\|\,\|u_1-u_2\|$. This proves
the estimate, and for $\ell_1=\ell_2$ it proves uniqueness.

For the existence let $A\in B(H)$ and $f\in H$ be such that $a(u,v)=\langle Au,v\rangle$ and $\ell(v)=\langle f,v\rangle$ for all $u,v\in H$ ({prf:ref}`thm-lax-milgram`(1) and {prf:ref}`thm-riesz-frechet`). Let $\varrho>0$. An element $u$ of $K$ is a solution if and only if
$\langle(u-\varrho Au+\varrho f)-u,v-u\rangle\le0$ for all $v\in K$, that is, if and only if $u=P_K(u-\varrho Au+\varrho f)$ ({prf:ref}`thm-closed-convex-projection`(2)). So we look for a fixed point of the map $T\colon K\to K$, $Tw=P_K(w-\varrho Aw+\varrho f)$. As $P_K$ does not increase distances
({prf:ref}`thm-closed-convex-projection`(3)), for $w,w'\in K$ and $z=w-w'$ we have
$$
\|Tw-Tw'\|^2\le\|z-\varrho Az\|^2=\|z\|^2-2\varrho\,a(z,z)+\varrho^2\|Az\|^2\le(1-2\varrho\alpha+\varrho^2C^2)\|z\|^2
$$
with $C=\max(\|A\|,\alpha)$. For $\varrho=\alpha/C^2$ the factor is $1-\alpha^2/C^2$, which lies in $[0,1)$. The closed set $K$ is a complete metric space, so $T$ has a fixed point by Banach's theorem ({prf:ref}`thm-banach-fixed-point`).
:::

:::{prf:corollary} Weak equations on affine subspaces
:label: cor-weak-equation-affine

Let $H$ be a Hilbert space, $a$ a bounded bilinear form on $H$, and $V\subseteq H$ a closed linear subspace on which $a$ is coercive with constant $\alpha>0$. Let $g\in H$ and $\ell\in V^*$.

1. There is exactly one $u\in g+V$ with $a(u,v)=\ell(v)$ for all $v\in V$, and
   $$
   \|u-g\|\le\frac{\|\ell\|+\|a\|\,\|g\|}\alpha.
   $$
1. If $a$ is symmetric, then $u$ is the only minimiser of the functional $J(w)=\frac12a(w,w)-\ell(w-g)$ on $g+V$. We have $J(w)-J(u)=\frac12a(w-u,w-u)\ge\frac\alpha2\|w-u\|^2$ for all $w\in g+V$, so every minimising sequence for $J$ on $g+V$ converges to $u$ in norm.

:::

:::{prf:proof}
(1) We look for $w=u-g\in V$ with $a(w,v)=\ell(v)-a(g,v)$ for all $v\in V$. The right-hand side is a bounded functional of $v\in V$ with norm at most $\|\ell\|+\|a\|\,\|g\|$. The restriction of $a$ to the Hilbert space $V$ is bounded and coercive, so there is exactly one such $w$ by the Lax–Milgram theorem ({prf:ref}`thm-lax-milgram`). For
$v=w$ we obtain $\alpha\|w\|^2\le a(w,w)\le(\|\ell\|+\|a\|\,\|g\|)\|w\|$.

(2) For $w=u+v$ with $v\in V$ we have $J(u+v)=J(u)+a(u,v)-\ell(v)+\frac12a(v,v)=J(u)+\frac12a(v,v)$.
:::

:::{prf:example} Obstacle problem
:label: ex-obstacle-problem

Let $\Omega\subseteq\mathbb{R}^n$ be a nonempty bounded open set, and let $\psi$ be a measurable function on $\Omega$ such that the set
$$
K=\{v\in H^1_0(\Omega):v\ge\psi\text{ almost everywhere}\}
$$
is not empty. The space $H^1_0(\Omega)$ is a closed subspace of the Hilbert space $H^1(\Omega)$ ({prf:ref}`thm-sobolev-space-banach`).
The set $K$ is convex, and it is closed in $H^1_0(\Omega)$, because a sequence that converges in $L^2(\Omega)$ has a subsequence that converges almost everywhere. The form $a(u,v)=\int_\Omega\nabla u\cdot\nabla v\,dx$ is symmetric and bounded on $H^1_0(\Omega)$, and it is coercive by {prf:ref}`cor-poincare-boundary-values`(1). So among the functions in $K$ there is
exactly one whose Dirichlet integral $\frac12\int_\Omega|\nabla u|^2\,dx$ is least. It is the only $u\in K$ with $\int_\Omega\nabla u\cdot\nabla(v-u)\,dx\ge0$ for all $v\in K$. For $n=2$ it describes a membrane that is fixed at the boundary of $\Omega$ and stretched over the obstacle given by $\psi$.
:::

% history

Stampacchia proved the existence and uniqueness of the solution of a variational inequality for a
coercive bilinear form that need not be symmetric. In 1965 he applied the theorem to elliptic
equations with discontinuous coefficients and to the capacities and capacitary potentials of sets,
and he referred to a note of 1964 for its proof. He stated it for the cone of the directions that
lead from the solution into the convex set, and he deduced a version for convex sets of functions
with prescribed boundary values {cite:p}`Stampacchia1965`. Lions and Stampacchia gave a proof by contractions in 1967, and noted
that the first proof had been different (Theorem 2.1, pp. 494–496, and Remark 2.2, p. 499 of {cite}`LionsStampacchia1967`). In a
lecture at the International Congress of Mathematicians of 1970 Stampacchia called this the first existence theorem for variational
inequalities, and he presented its extension to monotone operators on reflexive Banach spaces,
which he credited to Hartman and himself and to Browder {cite:p}`Stampacchia1971`. According to
Brezis, his theorem is the starting point of the theory of variational inequalities, which has
applications in mechanics, in free boundary problems, and in optimal control. The proof by
contractions on this page is the one in the book of Brezis {cite:p}`Brezis2011`, who also deduces
the Lax–Milgram theorem from it.

Showalter characterises the minimum points of convex functionals on convex subsets of Hilbert spaces
by the inequality of {prf:ref}`thm-first-variation`(2) {cite:p}`Showalter1994`. The weak form of the
Euler–Lagrange equation for integral functionals is derived from the first variation in the lecture notes of Cristoferi and Sonner {cite:p}`CristoferiSonner2023`.

% formalisation-note

The first variation and the quadratic functionals are formalised in Tau Ceti, in `FirstVariation.lean` and `QuadraticEnergy.lean` in the folder `TauCeti/Analysis/Variational` (by the Tau Ceti contributors), for real and complex spaces. The quadratic energy there is $a(u,u)-2\ell(u)$, that is, $2J(u)$ in the notation of this page. The Lax–Milgram theorem is in Mathlib, in
`Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, by Daniel Roca González. Stampacchia's theorem for forms that are not symmetric is not formalised in these libraries.
