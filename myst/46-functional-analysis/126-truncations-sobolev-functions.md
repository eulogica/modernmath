(sec-truncations-sobolev-functions)=
# Truncations of Sobolev functions

The positive part of a Sobolev function is again a Sobolev function, and so are its absolute value and its truncations at a given level. This is special to derivatives of first order.
The truncation $(u-k)^+$ of $u$ at the level $k$ is the function that is $u-k$ where $u>k$ and $0$ elsewhere, and its weak gradient is $\nabla u$ where $u>k$ and $0$ elsewhere. For example the weak derivative of $|x|$ on $\mathbb{R}$ is the sign of $x$. In the theory of elliptic equations truncations of a solution are used as test
functions, and this gives bounds for the solution ([](#sec-maximum-principle-weak-solutions)). With truncations one can also say what it means that a function in a Sobolev space is at most another one on the boundary, although such functions have no values there.

This page contains:

* the weak gradients of positive parts and absolute values ({prf:ref}`prop-positive-part-gradient`), of maxima and minima ({prf:ref}`prop-maximum-gradient`), and of the compositions with piecewise continuously differentiable functions ({prf:ref}`thm-piecewise-chain-rule`);
* the gradient on the level sets of a function ({prf:ref}`cor-gradient-level-sets`);
* the continuity of truncations in $W^{1,p}(\Omega)$ ({prf:ref}`thm-truncation-continuous`), which is not uniform ({prf:ref}`ex-positive-part-not-uniform`);
* the truncations of the functions with boundary values zero ({prf:ref}`prop-truncation-zero-boundary`);
* inequalities on the boundary ({prf:ref}`def-boundary-inequality` and {prf:ref}`prop-boundary-inequality`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) are in force: the set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, functions are real-valued, and functions that are equal almost everywhere are identified. For a real number $t$ let $t^+=\max(t,0)$ and $t^-=\max(-t,0)$, so $t=t^+-t^-$ and $|t|=t^++t^-$. For a function $u$ let
$u^+(x)=u(x)^+$ and $u^-(x)=u(x)^-$. We write $\{u>k\}$ for the set $\{x\in\Omega:u(x)>k\}$, and similarly for other conditions, and $1_E$ for the function that is $1$ on $E$ and $0$ elsewhere. The measure of a set $E$ is $|E|$.

## Gradients of truncations

:::{prf:proposition} Positive part and absolute value
:label: prop-positive-part-gradient

Let $u$ be a weakly differentiable function on $\Omega$. Then $u^+$, $u^-$, and $|u|$ are weakly differentiable on $\Omega$, and almost everywhere
$$
\nabla u^+=1_{\{u>0\}}\nabla u,\qquad\nabla u^-=-1_{\{u<0\}}\nabla u,\qquad\nabla|u|=1_{\{u>0\}}\nabla u-1_{\{u<0\}}\nabla u.
$$
:::

:::{prf:proof}
For $\varepsilon>0$ let $G_\varepsilon(t)=\sqrt{t^2+\varepsilon^2}-\varepsilon$ for $t>0$ and $G_\varepsilon(t)=0$ for $t\le0$. This function is continuously differentiable, and $G_\varepsilon'(t)=t/\sqrt{t^2+\varepsilon^2}$ for $t>0$, so $0\le G_\varepsilon'\le1$. By {prf:ref}`lem-weak-chain-rule` the function $G_\varepsilon\circ u$ is
weakly differentiable with gradient $G_\varepsilon'(u)\nabla u$. For $\varepsilon\to0$ we have $G_\varepsilon(t)\to t^+$ and $G_\varepsilon'(t)\to1$ for $t>0$, while $G_\varepsilon'(t)=0$ for $t\le0$. As $0\le G_\varepsilon(u)\le|u|$ and $|G_\varepsilon'(u)\nabla u|\le|\nabla u|$, dominated convergence shows that $G_\varepsilon(u)\to u^+$ and
$G_\varepsilon'(u)\nabla u\to1_{\{u>0\}}\nabla u$ in $L^1(K)$ for every compact set $K\subseteq\Omega$. So the first formula follows from {prf:ref}`prop-weak-derivative-properties`(4). The other two follow from it, because $u^-=(-u)^+$ and $|u|=u^++u^-$.
:::

:::{prf:corollary} Gradient on level sets
:label: cor-gradient-level-sets

Let $u$ and $v$ be weakly differentiable functions on $\Omega$.

1. For every $k\in\mathbb{R}$ we have $\nabla u=0$ almost everywhere on $\{u=k\}$.
1. We have $\nabla u=\nabla v$ almost everywhere on $\{u=v\}$.
1. Let $|\Omega|<\infty$, and let $M\in(-\infty,\infty]$ be the essential supremum of $u$. Then the measure of $\{u>l\}\cap\{\nabla u\ne0\}$ tends to $0$ for $l\to M$, $l<M$.

:::

:::{prf:proof}
(1) The function $w=u-k$ is weakly differentiable with $\nabla w=\nabla u$. As $w=w^+-w^-$, {prf:ref}`prop-positive-part-gradient` gives $\nabla w=1_{\{w>0\}}\nabla w+1_{\{w<0\}}\nabla w=1_{\{w\ne0\}}\nabla w$ almost everywhere, so $\nabla w=0$ almost everywhere on $\{w=0\}$.

(2) We apply (1) to $u-v$ and $k=0$.

(3) The sets $\{u>l\}\cap\{\nabla u\ne0\}$ have finite measure and decrease when $l$ increases. Their intersection over all $l<M$ is $\{u\ge M\}\cap\{\nabla u\ne0\}$. For $M=\infty$ this set is empty, and for $M<\infty$ it is contained in the union of the null set $\{u>M\}$ and of $\{u=M\}\cap\{\nabla u\ne0\}$, which is a null set by (1). So the measures tend to $0$.
:::

:::{prf:proposition} Maxima and minima
:label: prop-maximum-gradient

Let $u$ and $v$ be weakly differentiable functions on $\Omega$. Then $\max(u,v)$ and $\min(u,v)$ are weakly differentiable on $\Omega$, and almost everywhere
$$
\nabla\max(u,v)=1_{\{u>v\}}\nabla u+1_{\{u\le v\}}\nabla v,\qquad\nabla\min(u,v)=1_{\{u\le v\}}\nabla u+1_{\{u>v\}}\nabla v.
$$
If $u,v\in W^{1,p}(\Omega)$ for some $1\le p\le\infty$, then $\max(u,v)$ and $\min(u,v)$ belong to $W^{1,p}(\Omega)$.
:::

:::{prf:proof}
We have $\max(u,v)=v+(u-v)^+$ and $\min(u,v)=u-(u-v)^+$. By {prf:ref}`prop-positive-part-gradient` the gradient of $(u-v)^+$ is $1_{\{u>v\}}(\nabla u-\nabla v)$, and by {prf:ref}`prop-weak-derivative-properties` this gives both formulas. In absolute value the two functions are at most $|u|+|v|$, and their gradients are at most $|\nabla u|+|\nabla v|$.
:::

A continuous function $G\colon\mathbb{R}\to\mathbb{R}$ is called *piecewise continuously differentiable* if there is a finite set $D\subseteq\mathbb{R}$ such that $G$ is continuously differentiable on $\mathbb{R}\setminus D$ and $G'$ has finite one-sided limits at every point of $D$.

:::{prf:theorem} Chain rule for piecewise continuously differentiable functions
:label: thm-piecewise-chain-rule

Let $u$ be a weakly differentiable function on $\Omega$, and let $G\colon\mathbb{R}\to\mathbb{R}$ be continuous and continuously differentiable outside a finite set $D$, with $|G'|\le K$ on $\mathbb{R}\setminus D$ and with one-sided limits of $G'$ at the points of $D$. Then $G\circ u$ is weakly differentiable, and almost everywhere
$$
\nabla(G\circ u)=\begin{cases}G'(u)\,\nabla u&\text{where }u\notin D,\\0&\text{where }u\in D.\end{cases}
$$
If moreover $u\in W^{1,p}(\Omega)$ with $1\le p\le\infty$, and if $G(0)=0$ or $|\Omega|<\infty$, then $G\circ u\in W^{1,p}(\Omega)$.
:::

:::{prf:proof}
For $d\in D$ let $s_d=\lim_{t\downarrow d}G'(t)-\lim_{t\uparrow d}G'(t)$, and let
$$
G_0(t)=G(t)-\sum_{d\in D}s_d\,(t-d)^+.
$$
The function $G_0$ is continuous, it is continuously differentiable outside $D$, and at each point of $D$ the two one-sided limits of $G_0'$ are equal. By the mean value theorem $G_0$ is then differentiable at the points of $D$ too, and $G_0'$ is continuous. It is also bounded. So $G_0\circ u$ is weakly differentiable with gradient $G_0'(u)\nabla u$
({prf:ref}`lem-weak-chain-rule`), and $(u-d)^+$ is weakly differentiable with gradient $1_{\{u>d\}}\nabla u$ ({prf:ref}`prop-positive-part-gradient`). Hence, by {prf:ref}`prop-weak-derivative-properties`, $G\circ u$ is weakly differentiable with gradient
$$
\Bigl(G_0'(u)+\sum_{d\in D}s_d\,1_{\{u>d\}}\Bigr)\nabla u.
$$
Where $u\notin D$, the factor in front of $\nabla u$ is $G'(u)$. Where $u\in D$, we have $\nabla u=0$ almost everywhere by {prf:ref}`cor-gradient-level-sets`(1), as $D$ is finite.

The function $G$ is $K$-Lipschitz by the mean value theorem, so $|G(u)|\le|G(0)|+K|u|$, and $|\nabla(G\circ u)|\le K|\nabla u|$. This gives the last claim.
:::

:::{prf:example} No positive part for derivatives of second order
:label: ex-positive-part-second-order

The function $u(x)=x$ on $(-1,1)$ is infinitely differentiable, and the weak derivative of $u^+$ is the function that is $1$ for $x>0$ and $0$ for $x<0$. This function is not weakly differentiable ({prf:ref}`ex-weak-derivatives`(2)). So $u$ belongs to $W^{2,p}(-1,1)$ for all $p$, but $u^+$ does not.
:::

## Truncations in Sobolev spaces

:::{prf:theorem} Continuity of truncations
:label: thm-truncation-continuous

Let $1\le p<\infty$ and $k\ge0$. If $u\in W^{1,p}(\Omega)$, then $(u-k)^+\in W^{1,p}(\Omega)$ with $\nabla(u-k)^+=1_{\{u>k\}}\nabla u$ and
$$
\|(u-k)^+\|_{1,p}\le\|u\|_{1,p}.
$$
The map $u\mapsto(u-k)^+$ is continuous from $W^{1,p}(\Omega)$ to $W^{1,p}(\Omega)$. Hence the maps $u\mapsto u^+$, $u\mapsto u^-$, and $u\mapsto|u|$ on $W^{1,p}(\Omega)$ and the maps $(u,v)\mapsto\max(u,v)$ and $(u,v)\mapsto\min(u,v)$ on $W^{1,p}(\Omega)\times W^{1,p}(\Omega)$ are continuous.
:::

:::{prf:proof}
The formula for the gradient is {prf:ref}`prop-positive-part-gradient` for the function $u-k$. As $k\ge0$, we have $0\le(u-k)^+\le|u|$, and the inequality for the norms follows.

Let $u_j\to u$ in $W^{1,p}(\Omega)$. It suffices to show that a subsequence of $(u_j-k)^+$ converges to $(u-k)^+$, because we can apply this to every subsequence of $(u_j)$. So we may assume that $u_j\to u$ almost everywhere. As $|s^+-t^+|\le|s-t|$ for all real numbers $s$ and $t$, we have $\|(u_j-k)^+-(u-k)^+\|_p\le\|u_j-u\|_p\to0$. For the gradients
$$
\bigl|1_{\{u_j>k\}}\nabla u_j-1_{\{u>k\}}\nabla u\bigr|\le|\nabla u_j-\nabla u|+\bigl|1_{\{u_j>k\}}-1_{\{u>k\}}\bigr|\,|\nabla u|.
$$
The first term tends to $0$ in $L^p(\Omega)$. The second one is at most $|\nabla u|$. It tends to $0$ almost everywhere on $\{u\ne k\}$, because there $u_j(x)\to u(x)\ne k$, and it is $0$ almost everywhere on $\{u=k\}$, because $\nabla u=0$ there ({prf:ref}`cor-gradient-level-sets`). By dominated convergence it tends to $0$ in $L^p(\Omega)$.

The other maps are sums and compositions of continuous linear maps with the map $u\mapsto u^+$, since $u^-=(-u)^+$, $|u|=u^++u^-$, $\max(u,v)=v+(u-v)^+$, and $\min(u,v)=u-(u-v)^+$.
:::

:::{prf:example} The positive part is not uniformly continuous
:label: ex-positive-part-not-uniform

Let $1\le p<\infty$, and let $\psi(x)$ be the distance of $x\in\mathbb{R}$ from the nearest integer. This function is continuous and has slope $1$ or $-1$ between two consecutive multiples of $\frac12$. For $j\ge1$ let $u_j(x)=\frac1j\,\psi(jx)$ and $v_j=u_j-\frac1{2j}$ on the interval $(0,1)$. These functions belong to $W^{1,p}(0,1)$
({prf:ref}`thm-sobolev-one-variable`(1)), and $u_j-v_j$ is the constant $\frac1{2j}$, so $\|u_j-v_j\|_{1,p}\to0$. But $0\le u_j\le\frac1{2j}$, so $u_j^+=u_j$ and $v_j^+=0$, and $\|\nabla u_j^+-\nabla v_j^+\|_p=1$ for all $j$. So the map $u\mapsto u^+$ on $W^{1,p}(0,1)$ is continuous, but not uniformly continuous.
:::

:::{prf:proposition} Truncations and boundary values zero
:label: prop-truncation-zero-boundary

Let $1\le p<\infty$.

1. If $u\in W^{1,p}_0(\Omega)$ and $k\ge0$, then $(u-k)^+$, $u^+$, $u^-$, and $|u|$ belong to $W^{1,p}_0(\Omega)$.
1. If $u\in W^{1,p}_0(\Omega)$, $v\in W^{1,p}(\Omega)$, and $|v|\le u$ almost everywhere, then $v\in W^{1,p}_0(\Omega)$.
1. If $u\in W^{1,p}_0(\Omega)$ and $u\ge0$ almost everywhere, there are test functions $\varphi_j\ge0$ on $\Omega$ with $\varphi_j\to u$ in $W^{1,p}(\Omega)$.

:::

:::{prf:proof}
Let $(\varphi_j)$ be a sequence of test functions on $\Omega$ with $\varphi_j\to u$ in $W^{1,p}(\Omega)$.

(1) The functions $(\varphi_j-k)^+$ belong to $W^{1,p}(\Omega)$ and vanish outside compact subsets of $\Omega$, so they belong to $W^{1,p}_0(\Omega)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)). They converge to $(u-k)^+$ by {prf:ref}`thm-truncation-continuous`, and $W^{1,p}_0(\Omega)$ is closed. For the other functions we use $u^-=(-u)^+$ and $|u|=u^++u^-$.

(2) First let $0\le v\le u$. The functions $v_j=\min(v,\varphi_j^+)$ belong to $W^{1,p}(\Omega)$ and vanish outside compact subsets of $\Omega$, so they belong to $W^{1,p}_0(\Omega)$. By {prf:ref}`thm-truncation-continuous` they converge to $\min(v,u^+)=v$ in $W^{1,p}(\Omega)$. In general $0\le v^+\le u$ and $0\le v^-\le u$, so $v=v^+-v^-$ belongs to $W^{1,p}_0(\Omega)$.

(3) By {prf:ref}`thm-truncation-continuous` the functions $w_j=\varphi_j^+$ converge to $u^+=u$. Each $w_j$ vanishes outside a compact subset of $\Omega$, and its extension by zero belongs to $W^{1,p}(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-boundary`(1)). For small $\varepsilon>0$ the function $\varrho_\varepsilon*w_j$ is a test function on $\Omega$, and it is not
negative. For $\varepsilon\to0$ it converges to $w_j$ in $W^{1,p}(\Omega)$ by {prf:ref}`lem-mollification`(3) and {prf:ref}`prop-weak-derivative-properties`(5). So we can choose $\varepsilon_j$ such that $\varrho_{\varepsilon_j}*w_j\to u$.
:::

## Inequalities on the boundary

A function in $W^{1,p}(\Omega)$ has no values on the boundary, but by {prf:ref}`prop-truncation-zero-boundary` the following definition is consistent with {prf:ref}`def-sobolev-zero-boundary`.

:::{prf:definition} Inequality on the boundary
:label: def-boundary-inequality

Let $1\le p<\infty$, let $u\in W^{1,p}(\Omega)$, and let $v$ be a function in $W^{1,p}(\Omega)$ or a constant. We say that $u\le v$ *on* $\partial\Omega$ if $(u-v)^+\in W^{1,p}_0(\Omega)$, and that $u\ge v$ on $\partial\Omega$ if $-u\le-v$ on $\partial\Omega$.
:::

:::{prf:proposition} Properties of the inequality on the boundary
:label: prop-boundary-inequality

Let $1\le p<\infty$, let $u,v,w\in W^{1,p}(\Omega)$, and let $k\in\mathbb{R}$.

1. If $u\le v$ almost everywhere on $\Omega$, then $u\le v$ on $\partial\Omega$.
1. If $u\le v$ and $v\le w$ on $\partial\Omega$, then $u\le w$ on $\partial\Omega$. If $u\le v$ on $\partial\Omega$ and $v\le k$ almost everywhere on $\Omega$, then $u\le k$ on $\partial\Omega$.
1. If $u\le v$ and $u_1\le v_1$ on $\partial\Omega$ for functions $u_1,v_1\in W^{1,p}(\Omega)$, then $u+u_1\le v+v_1$ on $\partial\Omega$.
1. We have $u\le v$ and $v\le u$ on $\partial\Omega$ if and only if $u-v\in W^{1,p}_0(\Omega)$.
1. Let $\Omega$ be bounded, and let $u$ and $v$ be equal almost everywhere to continuous functions $f$ and $g$ on $\overline\Omega$. If $f\le g$ on $\partial\Omega$, then $u\le v$ on $\partial\Omega$.
1. Let $\Omega$ be a bounded Lipschitz domain with trace operator $T$. Then $u\le v$ on $\partial\Omega$ if and only if $Tu\le Tv$ almost everywhere on $\partial\Omega$ for the surface measure.

:::

:::{prf:proof}
(1) In this case $(u-v)^+=0$.

(2) As $(s+t)^+\le s^++t^+$ for real numbers $s$ and $t$, we have $0\le(u-w)^+\le(u-v)^++(v-w)^+$, and the right-hand side belongs to $W^{1,p}_0(\Omega)$. So does $(u-w)^+$, by {prf:ref}`prop-truncation-zero-boundary`(2). If $v\le k$, then $0\le(u-k)^+\le(u-v)^+$, so $(u-k)^+\in L^p(\Omega)$. Its gradient $1_{\{u>k\}}\nabla u$
({prf:ref}`prop-positive-part-gradient`) also belongs to $L^p$, so $(u-k)^+\in W^{1,p}(\Omega)$, and we can argue in the same way.

(3) We have $0\le(u+u_1-v-v_1)^+\le(u-v)^++(u_1-v_1)^+$, and {prf:ref}`prop-truncation-zero-boundary`(2) applies.

(4) If both inequalities hold, then $u-v=(u-v)^+-(v-u)^+$ belongs to $W^{1,p}_0(\Omega)$. The converse is {prf:ref}`prop-truncation-zero-boundary`(1).

(5) The function $(u-v)^+$ is equal almost everywhere to the continuous function $(f-g)^+$, which vanishes on $\partial\Omega$. So it belongs to $W^{1,p}_0(\Omega)$ by {prf:ref}`prop-continuous-zero-boundary`.

(6) We show that $T(w^+)=(Tw)^+$ for all $w\in W^{1,p}(\Omega)$. If $w$ is the restriction of a test function $\varphi$ on $\mathbb{R}^n$, both sides are equal to $\varphi^+$ on $\partial\Omega$ by {prf:ref}`prop-trace-properties`(1). These restrictions are dense in $W^{1,p}(\Omega)$ ({prf:ref}`cor-density-smooth-functions-lipschitz`), and both sides are continuous in $w$, by
{prf:ref}`thm-truncation-continuous` and because $T$ is bounded ({prf:ref}`thm-trace-theorem`). For $w=u-v$ we see that $T((u-v)^+)=0$ if and only if $Tu\le Tv$ almost everywhere, and $T((u-v)^+)=0$ if and only if $(u-v)^+\in W^{1,p}_0(\Omega)$ ({prf:ref}`thm-trace-kernel`).
:::

% history

Stampacchia used truncations $\min(u,k)$ and $\max(u,k)$ of the solution as test functions in his
paper of 1965 on elliptic equations with discontinuous coefficients {cite:p}`Stampacchia1965`. He
based them on a chain rule for Lipschitz functions, which he quoted from lecture notes. In the
same paper he said when a function of $H^1(\Omega)$ is at most a constant on a subset of the
closure of $\Omega$, by means of approximations with smooth functions. In a paper of 1973 on
elliptic operators with measurable coefficients Trudinger defined the condition $u\le0$ on
$\partial\Omega$ by the requirement that $u^+$ belong to the closure of the test functions
{cite:p}`Trudinger1973`. This is the definition used here, and it is also the one in the book of Gilbarg and Trudinger
{cite:p}`GilbargTrudinger2001`. Marcus and Mizel proved in 1979 that the map $u\mapsto f\circ u$ is continuous on
$W^{1,p}(\Omega)$ for $1\le p<\infty$ and every Lipschitz function $f$, where $f(0)=0$ if $\Omega$ is unbounded. For the maps
$u\mapsto|u|$ and $u\mapsto\max(u,\psi)$ they refer to earlier proofs (pp. 218–219 of {cite}`MarcusMizel1979`).
{prf:ref}`thm-truncation-continuous` is a special case.

The formulas for the gradients, the proof of {prf:ref}`prop-positive-part-gradient`, and
{prf:ref}`thm-piecewise-chain-rule` are from that book, where the chain rule is proved by
induction on the number of the corners.

% formalisation-note

The results on positive parts, truncations, level sets, and functions with boundary values zero are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev/W1p`: in the files `ChainRule.lean`, `LevelSet.lean`, and `Truncation.lean` (by the Tau Ceti contributors). There the exponent is finite throughout. {prf:ref}`thm-piecewise-chain-rule` is formalised only for continuously
differentiable functions and for truncations.
