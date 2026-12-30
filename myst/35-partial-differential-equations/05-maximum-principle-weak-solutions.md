(sec-maximum-principle-weak-solutions)=
# The maximum principle for weak solutions

A weak solution of an elliptic equation need not have second derivatives, and it need not be continuous. So the maximum principle for weak solutions cannot be proved by looking at a point where the maximum is attained. One tests the equation with a truncation of the solution instead, that is, with the part of the solution above a given level. If
the coefficient of the function itself is not negative, one finds that a solution with right-hand side zero is not greater than its positive boundary values. Hence the Dirichlet problem has at most one weak solution, and by the Fredholm alternative it has one, however large the terms of first order are. For a right-hand side in a suitable Lebesgue space
the same method gives a bound for the supremum of the solution.

This page contains:

* weak subsolutions and supersolutions ({prf:ref}`def-weak-subsolution` and {prf:ref}`prop-weak-subsolutions`);
* the weak maximum principle ({prf:ref}`thm-weak-maximum-principle-divergence`) and the comparison of weak solutions ({prf:ref}`cor-weak-comparison`);
* the existence and uniqueness of weak solutions of the Dirichlet problem for operators with $c\ge0$ ({prf:ref}`thm-dirichlet-problem-nonnegative`);
* Stampacchia's lemma on functions that decrease fast ({prf:ref}`lem-stampacchia-iteration`) and bounds for the supremum of weak solutions ({prf:ref}`prop-truncation-supremum-bound` and {prf:ref}`thm-weak-supremum-bound`);
* examples which show that the hypotheses are needed ({prf:ref}`ex-weak-supremum-hypotheses`) and that Hopf's lemma does not hold for equations in divergence form ({prf:ref}`ex-hopf-lemma-divergence-form`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) and [](#sec-dirichlet-problem) are in force: the set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, functions are real-valued, and the coefficients of operators are measurable. Throughout, $L$ is a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A$, $b$, and
$c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$ ({prf:ref}`def-uniformly-elliptic`), so
$$
Lu=-\operatorname{div}(A\nabla u)+b\cdot\nabla u+cu,
$$
and $a_L$ is its bilinear form ({prf:ref}`def-elliptic-form`). We write $t^+=\max(t,0)$, $\{u>l\}=\{x\in\Omega:u(x)>l\}$, and $|E|$ for the measure of a set $E$. The essential supremum of $u$ is $\operatorname{ess\,sup}u$. Inequalities on $\partial\Omega$ are those of {prf:ref}`def-boundary-inequality` for $p=2$, and inequalities
on $\Omega$ hold almost everywhere. The strong maximum principle for weak solutions is {prf:ref}`thm-strong-maximum-principle-weak`.

## Weak subsolutions

:::{prf:definition} Weak subsolution
:label: def-weak-subsolution

Let $\ell\in H^{-1}(\Omega)$. A function $u\in H^1(\Omega)$ is a *weak subsolution* of the equation $Lu=\ell$, written $Lu\le\ell$, if
$$
a_L(u,v)\le\ell(v)\qquad\text{for all }v\in H^1_0(\Omega)\text{ with }v\ge0.
$$
It is a *weak supersolution*, written $Lu\ge\ell$, if $a_L(u,v)\ge\ell(v)$ for all these $v$.
:::

If $f$ is a function on $\Omega$ and $F\colon\Omega\to\mathbb{R}^n$ is a map such that $\ell(v)=\int_\Omega(fv-F\cdot\nabla v)\,dx$ is defined for all $v\in H^1_0(\Omega)$ and gives an element of $H^{-1}(\Omega)$, we write $f+\operatorname{div}F$ for $\ell$. This is the case for $f\in L^2(\Omega)$ and $F\in L^2(\Omega;\mathbb{R}^n)$.

:::{prf:proposition} Properties of weak subsolutions
:label: prop-weak-subsolutions

Let $\ell\in H^{-1}(\Omega)$ and $u\in H^1(\Omega)$.

1. If $a_L(u,\varphi)\le\ell(\varphi)$ for all test functions $\varphi\ge0$ on $\Omega$, then $Lu\le\ell$.
1. We have $Lu\le\ell$ if and only if $L(-u)\ge-\ell$. If $Lu\le\ell$ and $Lv\ge m$ with $v\in H^1(\Omega)$ and $m\in H^{-1}(\Omega)$, then $L(u-v)\le\ell-m$.
1. Let $g\in H^1(\Omega)$. The function $u$ is a weak solution of $Lu=\ell$ in $\Omega$, $u=g$ on $\partial\Omega$, if and only if $Lu\le\ell$, $Lu\ge\ell$, $u\le g$ on $\partial\Omega$, and $u\ge g$ on $\partial\Omega$.
1. Let the functions $a_{ij}$ be continuously differentiable, let $b$ and $c$ be continuous, let $f\in L^2(\Omega)$ be continuous, and let $u$ be twice continuously differentiable. Then $Lu\le f$ in the sense of {prf:ref}`def-weak-subsolution` if and only if $Lu(x)\le f(x)$ for all $x\in\Omega$.
1. Let $|\Omega|<\infty$, $c\ge0$, and $k\ge0$. If $Lu\le\ell$, then $L(u-k)\le\ell$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-truncation-zero-boundary`(3) every $v\ge0$ in $H^1_0(\Omega)$ is a limit in $H^1(\Omega)$ of test functions $\varphi_j\ge0$, and both sides of the inequality are continuous in $v$ ({prf:ref}`prop-elliptic-form-estimates`(1)).

(2) This is clear, because $a_L(u,v)$ is linear in $u$.

(3) The two inequalities on $\partial\Omega$ hold if and only if $u-g\in H^1_0(\Omega)$ ({prf:ref}`prop-boundary-inequality`(4)). If $Lu\le\ell$ and $Lu\ge\ell$, then $a_L(u,v)=\ell(v)$ for all $v\ge0$ in $H^1_0(\Omega)$, and so for all $v\in H^1_0(\Omega)$, because $v=v^+-v^-$ with $v^+,v^-\in H^1_0(\Omega)$ ({prf:ref}`prop-truncation-zero-boundary`(1)). The
converse is clear.

(4) For a test function $\varphi$ integration by parts gives $a_L(u,\varphi)-\int_\Omega f\varphi\,dx=\int_\Omega(Lu-f)\varphi\,dx$, where $Lu$ is computed pointwise. So the pointwise inequality implies the weak one by (1). If $Lu(x)>f(x)$ for some $x$, then this holds in a neighbourhood of $x$, and a test function $\varphi\ge0$ with $\varphi(x)>0$ that vanishes
outside this neighbourhood gives $a_L(u,\varphi)>\int_\Omega f\varphi\,dx$.

(5) The constant function $k$ belongs to $H^1(\Omega)$, and $a_L(k,v)=\int_\Omega ckv\,dx\ge0$ for $v\ge0$.
:::

## The weak maximum principle

We use the Sobolev inequality in the following form. Let $|\Omega|<\infty$, and let $2\le s<\infty$ be such that $\delta=\frac12-\frac1s<\frac1n$. By {prf:ref}`thm-sobolev-finite-measure` there is a constant $S$ that depends only on $n$ and $s$ such that

$$
\|v\|_s\le S\,|\Omega|^{1/n-\delta}\,\|\nabla v\|_2\qquad\text{for all }v\in H^1_0(\Omega).
$$ (eq-sobolev-finite-measure-exponent)

If $v$ vanishes almost everywhere outside a measurable set $E$, then $\|v\|_2\le|E|^\delta\|v\|_s$ by Hölder's inequality.

:::{prf:theorem} Weak maximum principle for weak solutions
:label: thm-weak-maximum-principle-divergence

Let $|\Omega|<\infty$ and $c\ge0$. Let $u\in H^1(\Omega)$ satisfy $Lu\le0$, and let $k\ge0$ be a number with $u\le k$ on $\partial\Omega$. Then $u\le k$ almost everywhere on $\Omega$.
:::

:::{prf:proof}
Let $M\in(-\infty,\infty]$ be the essential supremum of $u$, and suppose that $M>k$. For $k\le l<M$ let $w=(u-l)^+$. As $0\le w\le(u-k)^+\in H^1_0(\Omega)$, we have $w\in H^1_0(\Omega)$ by {prf:ref}`prop-truncation-zero-boundary`(2), and $\nabla w=1_{\{u>l\}}\nabla u$ by {prf:ref}`prop-positive-part-gradient`. We test $Lu\le0$ with $w$. As $cuw\ge0$, because $u>l\ge0$
where $w>0$, this gives
$$
\lambda\|\nabla w\|_2^2\le\int_\Omega A\nabla u\cdot\nabla w\,dx\le-\int_\Omega(b\cdot\nabla u)\,w\,dx\le\beta\int_{E}|\nabla w|\,w\,dx
$$
with $E=\{u>l\}\cap\{\nabla u\ne0\}$.
Let $s>2$ and $\delta$ be as in {eq}`eq-sobolev-finite-measure-exponent`. The right-hand side is at most
$$
\beta\,\|\nabla w\|_2\,|E|^\delta\,\|w\|_s\le\beta S\,|\Omega|^{1/n-\delta}\,|E|^\delta\,\|\nabla w\|_2^2.
$$
We have $w\ne0$, since $l<M$, and hence $\nabla w\ne0$ by {eq}`eq-sobolev-finite-measure-exponent`. So $\lambda\le\beta S|\Omega|^{1/n-\delta}|E|^\delta$. But by {prf:ref}`cor-gradient-level-sets`(3) the measure of $E$ tends to $0$ for $l\to M$. This is a contradiction, so $M\le k$.
:::

:::{prf:corollary} Comparison of weak solutions
:label: cor-weak-comparison

Let $|\Omega|<\infty$ and $c\ge0$.

1. Let $u,v\in H^1(\Omega)$ and $\ell\in H^{-1}(\Omega)$ satisfy $Lu\le\ell\le Lv$, and let $u\le v$ on $\partial\Omega$. Then $u\le v$ almost everywhere on $\Omega$.
1. For all $g\in H^1(\Omega)$ and $\ell\in H^{-1}(\Omega)$ the Dirichlet problem $Lu=\ell$ in $\Omega$, $u=g$ on $\partial\Omega$, has at most one weak solution.
1. Let $c=0$. If $u\in H^1(\Omega)$ satisfies $Lu\le0$, and if $u\le k$ on $\partial\Omega$ for a number $k\in\mathbb{R}$, then $u\le k$ almost everywhere on $\Omega$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-weak-subsolutions`(2) we have $L(u-v)\le0$, and $u-v\le0$ on $\partial\Omega$. So {prf:ref}`thm-weak-maximum-principle-divergence` with $k=0$ gives $u-v\le0$.

(2) If $u$ and $v$ are weak solutions, then $u\le v$ and $v\le u$ by (1) and {prf:ref}`prop-weak-subsolutions`(3).

(3) As $|\Omega|<\infty$, the constant $k$ belongs to $H^1(\Omega)$. It satisfies $a_L(k,w)=0$ for all $w\in H^1_0(\Omega)$, because $c=0$. So we can apply (1) with $v=k$ and $\ell=0$.
:::

If $c\ge0$, the form $a_L$ need not be coercive on $H^1_0(\Omega)$ when $b$ is large, so the Lax–Milgram theorem does not apply to it. But uniqueness implies existence.

:::{prf:theorem} The Dirichlet problem for operators with $c\ge0$
:label: thm-dirichlet-problem-nonnegative

Let $\Omega$ be bounded and $c\ge0$. For all $g\in H^1(\Omega)$ and $\ell\in H^{-1}(\Omega)$ the Dirichlet problem
$$
Lu=\ell\ \text{ in }\Omega,\qquad u=g\ \text{ on }\partial\Omega,
$$
has exactly one weak solution $u$. There is a constant $C$ that depends only on $\Omega$ and $L$ such that $\|u\|_{1,2}\le C(\|\ell\|+\|g\|_{1,2})$ for all $g$ and $\ell$.
:::

:::{prf:proof}
Let $\sigma=\frac{\beta^2}{2\lambda}+\gamma+\frac\lambda2$, and let $L_\sigma$ be the operator with coefficients $A$, $b$, and $c+\sigma$. By {prf:ref}`prop-elliptic-form-estimates`(2) its form $a_\sigma(u,v)=a_L(u,v)+\sigma\int_\Omega uv\,dx$ is coercive: $a_\sigma(v,v)\ge\frac\lambda2\|v\|_{1,2}^2$ for all $v\in H^1_0(\Omega)$. By {prf:ref}`thm-dirichlet-problem`
there is for every $m\in H^{-1}(\Omega)$ exactly one $Rm\in H^1_0(\Omega)$ with $a_\sigma(Rm,v)=m(v)$ for all $v\in H^1_0(\Omega)$, and $\|Rm\|_{1,2}\le\frac2\lambda\|m\|$. The map $R$ is linear. For $h\in L^2(\Omega)$ let $Th=Rm$ for $m(v)=\int_\Omega hv\,dx$. As an operator from $L^2(\Omega)$ to $L^2(\Omega)$ the map $T$ is compact, because it is the composition of a
bounded operator into $H^1_0(\Omega)$ with the compact inclusion of this space in $L^2(\Omega)$ ({prf:ref}`thm-rellich-kondrachov`).

A function $u=g+w$ with $w\in H^1_0(\Omega)$ is a weak solution if and only if $a_L(w,v)=m(v)$ for all $v\in H^1_0(\Omega)$, where $m(v)=\ell(v)-a_L(g,v)$. This means that $a_\sigma(w,v)=m(v)+\sigma\int_\Omega wv\,dx$ for all $v$, that is,

$$
w-\sigma Tw=Rm.
$$ (eq-resolvent-equation-lower-order)

Every $w\in L^2(\Omega)$ that satisfies {eq}`eq-resolvent-equation-lower-order` belongs to $H^1_0(\Omega)$. For $m=0$ such a function is a weak solution of the problem with $\ell=0$ and $g=0$, so $w=0$ by {prf:ref}`cor-weak-comparison`(2). Hence $I-\sigma T$ is injective on $L^2(\Omega)$, and by the Fredholm alternative ({prf:ref}`thm-fredholm-alternative`) it is invertible. So
{eq}`eq-resolvent-equation-lower-order` has exactly one solution $w$, and $\|w\|_2\le C_1\|Rm\|_2$, where $C_1$ is the norm of $(I-\sigma T)^{-1}$. By {eq}`eq-resolvent-equation-lower-order`
$$
\|w\|_{1,2}\le\|Rm\|_{1,2}+\sigma\|Tw\|_{1,2}\le\frac2\lambda\bigl(\|m\|+\sigma\|w\|_2\bigr)\le\frac2\lambda\Bigl(1+\frac{2\sigma C_1}\lambda\Bigr)\|m\|,
$$
and $\|m\|\le\|\ell\|+(\Lambda+\beta+\gamma)\|g\|_{1,2}$ by {prf:ref}`prop-elliptic-form-estimates`(1).
:::

## Bounds for the supremum

The measure of the set where a function is greater than $l$ is a decreasing function of $l$. The following lemma gives a condition under which such a function vanishes from some point on.

:::{prf:lemma} Stampacchia's lemma
:label: lem-stampacchia-iteration

Let $k_0\in\mathbb{R}$, and let $\varphi\colon[k_0,\infty)\to[0,\infty)$ be a decreasing function. Let $C>0$, $\alpha>0$, and $\sigma>1$ be such that
$$
\varphi(h)\le\frac C{(h-k)^\alpha}\,\varphi(k)^\sigma\qquad\text{for all }h>k\ge k_0.
$$
Then $\varphi(k_0+d)=0$ for the number $d\ge0$ with $d^\alpha=C\,2^{\alpha\sigma/(\sigma-1)}\,\varphi(k_0)^{\sigma-1}$.
:::

:::{prf:proof}
If $\varphi(k_0)=0$, then $d=0$ and the claim holds. Let $\varphi(k_0)>0$, so $d>0$. For $j\ge0$ let $k_j=k_0+d\,(1-2^{-j})$. We show by induction that $\varphi(k_j)\le2^{-j\alpha/(\sigma-1)}\varphi(k_0)$. This holds for $j=0$. If it holds for $j$, then $k_{j+1}-k_j=2^{-j-1}d$ gives
$$
\begin{aligned}
\varphi(k_{j+1})&\le C\,d^{-\alpha}\,2^{(j+1)\alpha}\,2^{-j\alpha\sigma/(\sigma-1)}\,\varphi(k_0)^\sigma\\
&=2^{(j+1)\alpha-(j+1)\alpha\sigma/(\sigma-1)}\,\varphi(k_0)=2^{-(j+1)\alpha/(\sigma-1)}\,\varphi(k_0).
\end{aligned}
$$
As $\varphi$ is decreasing, $\varphi(k_0+d)\le\varphi(k_j)$ for all $j$, and the right-hand side tends to $0$.
:::

:::{prf:proposition} Bound from an inequality for the truncations
:label: prop-truncation-supremum-bound

Let $|\Omega|<\infty$, and let $q>\max(n,2)$. Let $\mu>0$ and $k_0\in\mathbb{R}$, let $G_1\in L^{q/2}(\Omega)$ and $G_2\in L^q(\Omega)$ be nonnegative functions, and let $u\in H^1(\Omega)$ satisfy $u\le k_0$ on $\partial\Omega$. Suppose that the functions $w_l=(u-l)^+$ satisfy
$$
\mu\int_\Omega|\nabla w_l|^2\,dx\le\int_\Omega\bigl(G_1\,w_l+G_2\,|\nabla w_l|\bigr)\,dx\qquad\text{for all }l\ge k_0.
$$
Then almost everywhere on $\Omega$
$$
u\le k_0+\frac{C_0}\mu\Bigl(|\Omega|^{2/n-2/q}\,\|G_1\|_{q/2}+|\Omega|^{1/n-1/q}\,\|G_2\|_q\Bigr),
$$
where $C_0$ depends only on $n$ and $q$.
:::

:::{prf:proof}
Let $N=\max(n,2)$, $\delta=\frac12(\frac1q+\frac1N)$, and $\frac1s=\frac12-\delta$. Then $\frac1q<\delta<\frac1N$, so $2<s<\infty$ and {eq}`eq-sobolev-finite-measure-exponent` holds with a constant $S\ge1$ that depends only on $n$ and $q$. Let $E_l=\{u>l\}$. By {prf:ref}`prop-truncation-zero-boundary`(2) we have $w_l\in H^1_0(\Omega)$ for $l\ge k_0$, and $w_l$ and $\nabla w_l$ vanish outside $E_l$. The
exponent $1-\frac2q-\frac1s=(\frac12-\frac1q)+(\delta-\frac1q)$ is positive. Hölder's inequality and {eq}`eq-sobolev-finite-measure-exponent` give
$$
\begin{aligned}
\int_\Omega G_1w_l\,dx&\le\|G_1\|_{q/2}\,\|w_l\|_s\,|E_l|^{1-2/q-1/s}\\
&\le S\,|\Omega|^{1/n-1/q}\,\|G_1\|_{q/2}\,\|\nabla w_l\|_2\,|E_l|^{1/2-1/q},\\
\int_\Omega G_2|\nabla w_l|\,dx&\le\|G_2\|_q\,\|\nabla w_l\|_2\,|E_l|^{1/2-1/q},
\end{aligned}
$$
where we used $|E_l|^{\delta-1/q}\le|\Omega|^{\delta-1/q}$. Let $H=S|\Omega|^{1/n-1/q}\|G_1\|_{q/2}+\|G_2\|_q$. Then $\mu\|\nabla w_l\|_2\le H\,|E_l|^{1/2-1/q}$. For $h>l\ge k_0$ we have $w_l\ge h-l$ on $E_h$, so
$$
(h-l)\,|E_h|^{1/s}\le\|w_l\|_s\le S\,|\Omega|^{1/n-\delta}\,\frac H\mu\,|E_l|^{1/2-1/q}.
$$
If $H=0$, then $\nabla w_{k_0}=0$, so $w_{k_0}=0$ by {eq}`eq-sobolev-finite-measure-exponent`, and the claim holds. Otherwise {prf:ref}`lem-stampacchia-iteration` applies to $\varphi(l)=|E_l|$ with $\alpha=s$, $\sigma=s(\frac12-\frac1q)$, and $C=(S|\Omega|^{1/n-\delta}H/\mu)^s$, because $\frac1s=\frac12-\delta<\frac12-\frac1q$ and hence $\sigma>1$. As $\frac{\sigma-1}s=\delta-\frac1q$, we obtain
$|E_{k_0+d}|=0$ for
$$
d\le S\,|\Omega|^{1/n-\delta}\,\frac H\mu\,2^{\sigma/(\sigma-1)}\,|\Omega|^{\delta-1/q}=2^{\sigma/(\sigma-1)}\,S\,|\Omega|^{1/n-1/q}\,\frac H\mu.
$$
This is the claim, with $C_0=2^{\sigma/(\sigma-1)}S^2$.
:::

Let $|\Omega|<\infty$ and $q>\max(n,2)$, and let $f\in L^{q/2}(\Omega)$ and $F\in L^q(\Omega;\mathbb{R}^n)$. Then $f+\operatorname{div}F$ is an element of $H^{-1}(\Omega)$. To see this, let $N$, $\delta$, and $s$ be as in the proof of {prf:ref}`prop-truncation-supremum-bound`. As $\frac2q+\frac1s=\frac12+\frac2q-\delta<1$ and $\frac1q+\frac12<1$, Hölder's inequality and {eq}`eq-sobolev-finite-measure-exponent` show
that $v\mapsto\int_\Omega(fv-F\cdot\nabla v)\,dx$ is bounded on $H^1_0(\Omega)$.

:::{prf:theorem} Bound for the supremum of weak solutions
:label: thm-weak-supremum-bound

Let $|\Omega|<\infty$, let $c\ge0$, and let $q>\max(n,2)$. Let $f\in L^{q/2}(\Omega)$ and $F\in L^q(\Omega;\mathbb{R}^n)$, and let
$$
K=\frac1\lambda\Bigl(|\Omega|^{2/n-2/q}\,\|f\|_{q/2}+|\Omega|^{1/n-1/q}\,\|F\|_q\Bigr).
$$
There is a constant $C$ that depends only on $n$, $q$, and $\beta|\Omega|^{1/n}/\lambda$ such that the following hold.

1. If $u\in H^1(\Omega)$ satisfies $Lu\le f+\operatorname{div}F$, and if $u\le k$ on $\partial\Omega$ for a number $k\ge0$, then $u\le k+CK$ almost everywhere on $\Omega$.
1. If $g\in H^1(\Omega)$ satisfies $|g|\le k$, and if $u$ is a weak solution of $Lu=f+\operatorname{div}F$ in $\Omega$, $u=g$ on $\partial\Omega$, then $|u|\le k+CK$ almost everywhere on $\Omega$.

:::

:::{prf:proof}
Let $\delta$ and $s$ be as in the proof of {prf:ref}`prop-truncation-supremum-bound`.

(1) Let $w=(u-k)^+\in H^1_0(\Omega)$. Let $v\in H^1_0(\Omega)$ satisfy $v\ge0$, and let $v=0$ almost everywhere on $\{w=0\}$. Then $\nabla v=0$ almost everywhere on this set ({prf:ref}`cor-gradient-level-sets`), while $\nabla u=\nabla w$ and $cuv\ge0$ on $\{w>0\}=\{u>k\}$. So $Lu\le f+\operatorname{div}F$ gives

$$
\int_\Omega A\nabla w\cdot\nabla v\,dx\le\int_\Omega\bigl(|f|\,v+|F|\,|\nabla v|+\beta\,|\nabla w|\,v\bigr)\,dx.
$$ (eq-supremum-bound-tested)

*Step 1: $w$ is bounded.* For $l\ge0$ we take $v=w_l=(w-l)^+$ in {eq}`eq-supremum-bound-tested`. With $E_l=\{w>l\}$ we have, as in the proof of {prf:ref}`thm-weak-maximum-principle-divergence`,
$$
\beta\int_\Omega|\nabla w|\,w_l\,dx\le\beta S\,|\Omega|^{1/n-\delta}\,|E_l|^\delta\,\|\nabla w_l\|_2^2.
$$
As $|\Omega|<\infty$, the measure of $E_l$ tends to $0$ for $l\to\infty$. So there is $l_0\ge0$ such that the right-hand side is at most $\frac\lambda2\|\nabla w_l\|_2^2$ for $l\ge l_0$. For these $l$ we get
$$
\frac\lambda2\|\nabla w_l\|_2^2\le\int_\Omega\bigl(|f|\,w_l+|F|\,|\nabla w_l|\bigr)\,dx.
$$
By {prf:ref}`prop-truncation-supremum-bound`, applied to $w$ with $k_0=l_0$ and $\mu=\frac\lambda2$, the function $w$ is bounded above.

*Step 2: a bound that does not depend on $u$.* Let $M=\operatorname{ess\,sup}w<\infty$. We may assume that $M>0$. Let $\kappa>0$ be a number with $\kappa\ge K$. For $0\le t\le M$ let
$$
Z(t)=\log\frac{M+\kappa}{M+\kappa-t},\qquad Z'(t)=\frac1{M+\kappa-t}\le\frac1\kappa.
$$
Extended by $0$ to $t<0$ and by $Z(M)$ to $t>M$ this is a function as in {prf:ref}`thm-piecewise-chain-rule`. So $z=Z(w)$ belongs to $H^1(\Omega)$, with $\nabla z=Z'(w)\nabla w$. As $0\le z\le\frac1\kappa w$, we have $z\in H^1_0(\Omega)$ ({prf:ref}`prop-truncation-zero-boundary`(2)). Let $l\ge0$ and $z_l=(z-l)^+$. We test with
$$
v=Z'(w)\,z_l=\frac{e^z}{M+\kappa}\,(z-l)^+.
$$
This is a piecewise continuously differentiable function of $z$ on the range $[0,Z(M)]$ of $z$, and $0\le v\le\frac1\kappa z$. So $v\in H^1_0(\Omega)$ for the same reasons, and
$$
\nabla v=Z'(w)\,\nabla z_l+Z'(w)\,z_l\,\nabla z=Z'(w)\,\nabla z_l+Z'(w)^2z_l\,\nabla w.
$$
Where $z_l>0$, we have $\nabla z_l=\nabla z=Z'(w)\nabla w$. Hence the left-hand side of {eq}`eq-supremum-bound-tested` is
$$
\int_\Omega\bigl(A\nabla z_l\cdot\nabla z_l+z_l\,A\nabla z\cdot\nabla z\bigr)\,dx\ge\lambda\int_\Omega\bigl(|\nabla z_l|^2+z_l\,|\nabla z|^2\bigr)\,dx,
$$
and the right-hand side is, as $Z'\le\frac1\kappa$, at most
$$
\int_\Omega\Bigl(\frac{|f|}\kappa\,z_l+\frac{|F|}\kappa\,|\nabla z_l|+\frac{|F|}\kappa\,z_l\,|\nabla z|+\beta\,z_l\,|\nabla z|\Bigr)\,dx.
$$
By the inequality $xy\le\frac\lambda2x^2+\frac1{2\lambda}y^2$ the last two terms are at most $\lambda z_l|\nabla z|^2+\frac1{2\lambda}\bigl(\frac{|F|^2}{\kappa^2}+\beta^2\bigr)z_l$. So
$$
\lambda\int_\Omega|\nabla z_l|^2\,dx\le\int_\Omega\bigl(G_1\,z_l+G_2\,|\nabla z_l|\bigr)\,dx,\qquad G_1=\frac{|f|}\kappa+\frac{|F|^2}{2\lambda\kappa^2}+\frac{\beta^2}{2\lambda},\quad G_2=\frac{|F|}\kappa.
$$
This holds for all $l\ge0$, and we apply {prf:ref}`prop-truncation-supremum-bound` to $z$ with $k_0=0$ and $\mu=\lambda$. Let $B=\beta|\Omega|^{1/n}/\lambda$. As $\||F|^2\|_{q/2}=\|F\|_q^2$ and $\kappa\ge K$, we have
$$
\frac1\lambda|\Omega|^{2/n-2/q}\|G_1\|_{q/2}\le1+\frac12+\frac{B^2}2,\qquad\frac1\lambda|\Omega|^{1/n-1/q}\|G_2\|_q\le1.
$$
Hence $z\le C_1=\frac{C_0}2(5+B^2)$ almost everywhere. As $Z$ is increasing and continuous, $Z(M)\le C_1$, that is, $\frac{M+\kappa}\kappa\le e^{C_1}$. So $M\le(e^{C_1}-1)\kappa$. For $\kappa\to K$ we obtain $u\le k+M\le k+CK$ with $C=e^{C_1}-1$.

(2) By {prf:ref}`prop-boundary-inequality`(2) we have $u\le k$ and $-u\le k$ on $\partial\Omega$. So we can apply (1) to $u$ and to $-u$, because $L(-u)=-f-\operatorname{div}F$ ({prf:ref}`prop-weak-subsolutions`).
:::

:::{prf:example} The hypotheses on $c$ and $q$
:label: ex-weak-supremum-hypotheses

1. The function $\sin x$ on $(0,\pi)$ belongs to $H^1_0(0,\pi)$ and satisfies $-u''-u=0$. So {prf:ref}`thm-weak-maximum-principle-divergence` and the uniqueness in {prf:ref}`cor-weak-comparison` fail for $c=-1$.
1. Let $n\ge2$. In {prf:ref}`thm-weak-supremum-bound` the condition $q>n$ cannot be replaced by $q=n$. By {prf:ref}`ex-log-log-sobolev`(1) the function $u(x)=\log\log(4/|x|)$ on the unit ball $B$ belongs to $W^{1,n}(B)\subseteq H^1(B)$. It is a weak solution of $-\Delta u=\operatorname{div}F$ for $F=-\nabla u\in L^n(B;\mathbb{R}^n)$, because both sides
   are given by the functional $v\mapsto\int_B\nabla u\cdot\nabla v\,dx$. We have $u\le\log\log4$ on $\partial B$. For if $\varphi$ is a test function on $B$ that is $1$ near $0$, then $\varphi(u-\log\log4)$ belongs to $H^1_0(B)$ because it vanishes outside a compact subset of $B$ ({prf:ref}`prop-sobolev-zero-boundary`(2)), and so does $(1-\varphi)(u-\log\log4)$, because it is continuous on $\overline B$ and vanishes on $\partial B$
   ({prf:ref}`prop-continuous-zero-boundary`). But $u$ is not bounded.

:::

:::{prf:example} Hopf's lemma fails in divergence form
:label: ex-hopf-lemma-divergence-form

Let $s>1$. In the plane let $r=|x|$, and for $x\ne0$ let $e=x/r$ and let $e^\perp$ be a unit vector orthogonal to $e$. Let $A(x)$ be the symmetric matrix with $A(x)e=e$ and $A(x)e^\perp=s^2e^\perp$. It has the eigenvalues $1$ and $s^2$, so it is uniformly elliptic with constants $1$ and $s^2$, and it is infinitely differentiable for $x\ne0$. In polar coordinates
$$
\operatorname{div}(A\nabla u)=\frac1r\,\partial_r(r\,\partial_ru)+\frac{s^2}{r^2}\,\partial_\theta^2u,
$$
so the function $u=r^s\cos\theta=|x|^{s-1}x_1$ satisfies $\operatorname{div}(A\nabla u)=(s^2-s^2)r^{s-2}\cos\theta=0$ for $x\ne0$. Let $\Omega$ be the half-disc $\{|x|<1,\ x_1>0\}$. Then $u$ and its gradient are bounded on $\Omega$, so $u\in H^1(\Omega)$ is a weak solution of $-\operatorname{div}(A\nabla u)=0$ in $\Omega$
({prf:ref}`prop-weak-classical-solutions`(2)). It is positive in $\Omega$, and at the boundary point $0$ it attains its minimum $0$. But
$$
\lim_{t\downarrow0}\frac{u(t,0)-u(0,0)}t=\lim_{t\downarrow0}t^{s-1}=0,
$$
although $\Omega$ satisfies the interior ball condition at $0$. So Hopf's lemma ({prf:ref}`thm-hopf-lemma`) does not hold for $-u$. Here $A$ has no limit at $0$. Continuity of $A$ up to the boundary would not suffice for Hopf's lemma either, but Hölder continuity of $A$ up to the boundary near the point does; these two facts are given here without proof. If the equation is written in non-divergence form, the coefficients of the terms of first order are derivatives of $A$, which are not bounded near $0$.
:::

% history

Stampacchia proved in 1958 that the weak solutions of boundary value problems for elliptic
equations with bounded measurable coefficients are bounded if the right-hand side satisfies a
condition of integrability {cite:p}`Stampacchia1958`. He adapted an idea by which De Giorgi had
proved the regularity of the extremals of multiple integrals, the comparison of the measures of
the sets where the solution is greater than different levels. In his paper of 1965 this argument
rests on the lemma on decreasing functions that is given here {cite:p}`Stampacchia1965`. In that paper he proved the maximum principle if $c\ge0$ and the bilinear form is coercive, or if $c$ is at least a positive constant in the case of the operators of this page, and he called it an open question
whether the principle holds if $c\ge0$.

The answer is positive. According to Trudinger {cite:p}`Trudinger1973`, the principle for $c\ge0$
follows from an inequality of Harnack type that he had proved before. In 1967 Chicco compared
subsolutions with solutions on small balls, where the bilinear form is coercive. He obtained a
strong maximum principle for subsolutions with a positive supremum, and so he removed the
additional hypotheses of Stampacchia {cite:p}`Chicco1967`. Rose-Marie and Michel Hervé gave a proof with methods of potential theory under the additional hypothesis $c-\operatorname{div}b\ge0$ in the sense of distributions, and they deduced the existence and uniqueness of the solutions of the Dirichlet problem
{cite:p}`HerveHerve1969`. In 1973 Trudinger gave a proof with
truncations, for coefficients that may be unbounded, and he proved the existence theorem and the
bound for the supremum without conditions of smallness or coercivity {cite:p}`Trudinger1973`. The
proof of {prf:ref}`thm-weak-maximum-principle-divergence` on this page is the one in the book of
Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001`. The logarithm in the proof of
{prf:ref}`thm-weak-supremum-bound` is taken from this book, which then uses an iteration of $L^p$
norms, whereas here the bound follows from Stampacchia's lemma.

The matrices and the solutions of {prf:ref}`ex-hopf-lemma-divergence-form` are due to Meyers, who
took $s<1$. In this way he showed in 1963 that the gradients of weak solutions need not be
integrable to high powers {cite:p}`Meyers1963`. Gilbarg and Trudinger mention that Hopf's lemma
can fail in divergence form even for coefficients that are continuous
up to the boundary, and that it holds if they are Hölder continuous near the boundary point, for which they refer to Finn and Gilbarg (p. 46 of {cite}`GilbargTrudinger2001`).

% formalisation-note

The results are formalised in Tau Ceti, in the folder `TauCeti/Analysis/PDE/MaximumPrinciple`: the weak maximum principle, the comparison principle, and the existence theorem for bounded $\Omega$ and right-hand sides in $L^2(\Omega)$ in `Drift.lean`, the bounds for the supremum in `GlobalBoundedness`, and the example of the half-disc in `HalfDisk.lean` (by the
Tau Ceti contributors). Stampacchia's lemma is in `TauCeti/Analysis/SpecificLimits/Stampacchia.lean`. The file `LpDrift.lean` extends the maximum principle to coefficients $b$ that are the sum of a bounded map and of one in $L^p(\Omega;\mathbb{R}^n)$ with $p>\max(n,2)$.
