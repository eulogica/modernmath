---
description: "On a bounded Lipschitz domain every Sobolev function extends to the whole space, so that the Sobolev embeddings and the compact embeddings hold without conditions on the boundary values, and the Poincaré–Wirtinger inequality holds if the domain is connected."
---

(sec-sobolev-lipschitz-domains)=
# Sobolev spaces on Lipschitz domains

The Poincaré inequality, the Sobolev inequalities, and the compact embeddings of [](#sec-sobolev-spaces), [](#sec-sobolev-inequalities), and [](#sec-morrey-inequality) hold for the functions in $W^{1,p}_0(\Omega)$ on every bounded open set $\Omega$, because these
functions extend by zero to $\mathbb{R}^n$. For the functions in $W^{1,p}(\Omega)$, whose boundary values are arbitrary, the corresponding statements fail on some bounded open sets. They hold if $\Omega$ is bounded and, near each of its boundary points, is the region on one side of the graph of a Lipschitz function; for the Poincaré inequality, in which a mean value is subtracted, $\Omega$ must also be connected. The reason is
that every function in $W^{1,p}(\Omega)$ is then the restriction of a function in $W^{1,p}(\mathbb{R}^n)$, and the extension can be chosen by a bounded linear operator.

This page contains:

* Lipschitz domains ({prf:ref}`def-lipschitz-domain`) with their first properties ({prf:ref}`prop-lipschitz-domain-properties`), and examples of open sets that are Lipschitz domains and of open sets that are not ({prf:ref}`ex-lipschitz-domains` and {prf:ref}`ex-not-lipschitz-domains`);
* the tools for the extension: partitions of unity ({prf:ref}`lem-smooth-partition-of-unity`), the flattening of a graph ({prf:ref}`lem-graph-flattening`), and the reflection in a hyperplane ({prf:ref}`lem-reflection-extension`);
* the extension theorem ({prf:ref}`thm-sobolev-extension`) and the density of the functions that are smooth up to the boundary ({prf:ref}`cor-density-smooth-functions-lipschitz`);
* embeddings ({prf:ref}`thm-sobolev-embeddings-lipschitz`), compact embeddings ({prf:ref}`thm-rellich-kondrachov-lipschitz`), and the Poincaré–Wirtinger inequality ({prf:ref}`thm-poincare-wirtinger-lipschitz`), with a bounded connected open set on which this inequality fails ({prf:ref}`ex-rooms-and-passages`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) are in force. We write the points of $\mathbb{R}^n$ as $x=(x',x_n)$ with $x'\in\mathbb{R}^{n-1}$ and $x_n\in\mathbb{R}$, where $\mathbb{R}^0=\{0\}$, and we let $e_n=(0,1)$ and $H=\{x\in\mathbb{R}^n:x_n>0\}$. The open ball of centre $a$ and radius $s$ is
$B(a,s)$, and $\overline U$ and $\partial U$ are the closure and the boundary of a set $U$. A *rigid motion* of $\mathbb{R}^n$ is a map $T(x)=Ax+b$ with an orthogonal matrix $A$ and $b\in\mathbb{R}^n$. If $u$ is weakly differentiable on an open set $U$ and $T$ is a rigid motion, a change of variables in the
definition of weak derivatives shows that $u\circ T$ is weakly differentiable on $T^{-1}(U)$, with $\nabla(u\circ T)=A^{\mathsf T}(\nabla u)\circ T$. So $|\nabla(u\circ T)|=|\nabla u|\circ T$, and $u\mapsto u\circ T$ preserves the norms $\|u\|_p$, $\|\nabla u\|_p$, and $\|u\|_{1,p}$.

## Lipschitz domains

:::{prf:definition} Lipschitz domain
:label: def-lipschitz-domain

Let $U\subseteq\mathbb{R}^n$ be an open set and $a\in\partial U$. A *Lipschitz chart* of $U$ at $a$ consists of a rigid motion $T$ with $T(0)=a$, a $K$-Lipschitz function $\gamma\colon\mathbb{R}^{n-1}\to\mathbb{R}$ with $\gamma(0)=0$, and numbers $r,h>0$ with $Kr<h$, such that
$$
\begin{aligned}
T^{-1}(U)\cap Z&=\{x\in Z:x_n>\gamma(x')\}\qquad\text{for the cylinder}\\
Z&=\{x\in\mathbb{R}^n:|x'|<r,\ |x_n|<h\}.
\end{aligned}
$$
The open set $T(Z)$ is the *cylinder* of the chart. The set $U$ is a *Lipschitz domain* if it has a Lipschitz chart at every point of its boundary.
:::

So, near each of its boundary points, $U$ is the region above the graph of a Lipschitz function in suitable coordinates. If $0<r'\le r$, $0<h'\le h$, and $Kr'<h'$, then $T$, $\gamma$, $r'$, and $h'$ form a Lipschitz chart too. Hence the cylinders of the charts at $a$ can be taken in any given neighbourhood of $a$. A
Lipschitz domain need not be bounded or connected. The sets $\emptyset$ and $\mathbb{R}^n$ are Lipschitz domains, because their boundaries are empty.

:::{prf:proposition} Properties of Lipschitz domains
:label: prop-lipschitz-domain-properties

Let $U$ be a Lipschitz domain in $\mathbb{R}^n$.

1. If $T$, $\gamma$, $r$, and $h$ form a Lipschitz chart of $U$, then $T^{-1}(\partial U)\cap Z=\{x\in Z:x_n=\gamma(x')\}$.
1. The set $U$ is the interior of its closure, and $\mathbb{R}^n\setminus\overline U$ is a Lipschitz domain with the boundary $\partial U$.
1. For every $a\in\partial U$ there are $c>0$ and $s_0>0$ such that $|U\cap B(a,s)|\ge c\,s^n$ and $|B(a,s)\setminus\overline U|\ge c\,s^n$ for $0<s\le s_0$.
1. If $\partial U$ is compact, for example if $U$ is bounded, then the cylinders of finitely many Lipschitz charts of $U$ cover $\partial U$, and $U$ has only finitely many connected components.

:::

:::{prf:proof}
(1) As $\gamma$ is continuous, the points $x\in Z$ with $x_n>\gamma(x')$ and those with $x_n<\gamma(x')$ form two open sets. The first is contained in $T^{-1}(U)$, and the second is disjoint from it. A point $x\in Z$ with $x_n=\gamma(x')$ does not belong to $T^{-1}(U)$, and it is the limit of the points
$x+te_n$ of $T^{-1}(U)$ for $t\downarrow0$.

(2) Let $V=\mathbb{R}^n\setminus\overline U$. Let $a\in\partial U$, and choose a Lipschitz chart of $U$ at $a$. By (1) the points $T(-te_n)$ with $0<t<h$ belong to $V$, and they converge to $a$ for $t\to0$. So $a$ is not an interior point of $\overline U$, and $a\in\partial V$. This shows that $U$ is the interior of
$\overline U$ and that $\partial U\subseteq\partial V$. Conversely $\partial V=\partial\overline U\subseteq\partial U$. By (1) we have $T^{-1}(V)\cap Z=\{x\in Z:x_n<\gamma(x')\}$, so the composition of $T$ with the reflection $(x',x_n)\mapsto(x',-x_n)$ and the function $-\gamma$ give a Lipschitz chart of $V$ at $a$.

(3) Choose a Lipschitz chart at $a$. As $|\gamma(x')|\le K|x'|$, the set $T^{-1}(U)\cap Z$ contains the points $x\in Z$ with $x_n>K|x'|$, and $T^{-1}(\mathbb{R}^n\setminus\overline U)\cap Z$ contains those with $x_n<-K|x'|$, by (1). For $0<s\le s_0=\min(r,h)$ the ball $B(0,s)$ is contained in $Z$. So the claim holds
with $c=|\{x\in B(0,1):x_n>K|x'|\}|>0$.

(4) The cylinders of the charts are open, so finitely many of them cover the compact set $\partial U$. Let $N=T(Z)$ be the cylinder of a Lipschitz chart. We show that $U\cap N$ is connected. For $|x'|<r$ we have $|\gamma(x')|\le Kr<h$. Two points of $T^{-1}(U)\cap Z$ are joined by vertical segments in this
set to points of the same height $t$ with $Kr<t<h$, and these are joined by a horizontal segment in it. Now let $C$ be a connected component of $U$. We may assume that $U$ is not connected. The components of an open subset of $\mathbb{R}^n$ are open ({prf:ref}`prop-locally-connected-criteria`), and so $C$ is open, not empty, and different from $\mathbb{R}^n$. Hence $C$ has a
boundary point $a$. If $a$ belonged to $U$, the component of $U$ that contains $a$ would be open and would meet $C$, so it would be equal to $C$, but $a\notin C$ because $C$ is open. So $a\in\partial U$, and $a$ belongs to one of the finitely many cylinders $N$. This $N$ meets $C$, and $C$ contains the connected set
$U\cap N$. As different components are disjoint, there are at most as many components as cylinders.
:::

By Fubini's theorem the graph of a Lipschitz function is a null set. As countably many cylinders of Lipschitz charts cover $\partial U$, item (1) shows that the boundary of a Lipschitz domain is a null set.

:::{prf:example} Convex sets and smooth boundaries
:label: ex-lipschitz-domains

1. If $\gamma\colon\mathbb{R}^{n-1}\to\mathbb{R}$ is Lipschitz, the region $\{x\in\mathbb{R}^n:x_n>\gamma(x')\}$ is a Lipschitz domain. In particular the half-space $H$ is one.
1. Every bounded convex open set $U$ is a Lipschitz domain, for example a ball or a cube. Let $a\in\partial U$, let $B(c,\varrho)\subseteq U$, and let $d=|c-a|$. There is a rigid motion $T$ with $T(0)=a$ and $T(de_n)=c$. The convex open set $U'=T^{-1}(U)$ contains $B(de_n,\varrho)$, and $0$ is a boundary point of
   $U'$. For $|x'|<\varrho$ let $\gamma(x')$ be the infimum of the numbers $t$ with $(x',t)\in U'$. As $U'$ is convex and open, $(x',t)\in U'$ for $\gamma(x')<t\le d$ and $(x',t)\notin U'$ for $t\le\gamma(x')$, and the function $\gamma$ is convex. The points $te_n$ with $0<t\le d$ belong to $U'$, so $\gamma(0)=0$. A bounded
   convex function on a ball is Lipschitz on every smaller concentric ball. So $\gamma$ is $K$-Lipschitz on $\{|x'|<\varrho/2\}$ for some $K$, and it agrees there with a $K$-Lipschitz function on $\mathbb{R}^{n-1}$ ({prf:ref}`thm-lipschitz-extension`). With this function, $h=d$, and $r\le\varrho/2$ such that $Kr<h$ we get a
   Lipschitz chart of $U$ at $a$.
1. An open set $U$ has a *boundary of class* $C^1$ if at every $a\in\partial U$ there are $T$, $r$, $h$, and $\gamma$ as in {prf:ref}`def-lipschitz-domain`, except that $\gamma$ is only defined on $\{x'\in\mathbb{R}^{n-1}:|x'|<r\}$, where it is continuously differentiable with $\gamma(0)=0$, and that there is no condition on $r$ and $h$. Such a set $U$ is a
   Lipschitz domain. For the gradient of $\gamma$ is bounded on $\{|x'|<r/2\}$, so $\gamma$ is Lipschitz there, and we conclude as in (2).

:::

:::{prf:example} Open sets that are not Lipschitz domains
:label: ex-not-lipschitz-domains

Let $n=2$.

1. Let $D=B(0,1)\setminus([0,1)\times\{0\})$ be the *slit disc*. The interior of its closure is $B(0,1)$, so $D$ is not a Lipschitz domain by {prf:ref}`prop-lipschitz-domain-properties`(2). Let $\eta$ be an infinitely differentiable function on $\mathbb{R}$ with $\eta(t)=0$ for $t\le\frac14$ and $\eta(t)=1$ for
   $t\ge\frac12$. Let $u(x)=\eta(x_1)$ for $x\in D$ with $x_2>0$, and $u(x)=-\eta(x_1)$ for $x\in D$ with $x_2\le0$. The points of $D$ with $x_2=0$ satisfy $x_1<0$, so $u$ is infinitely differentiable on $D$. It is bounded with bounded gradient, and so it belongs to $W^{1,p}(D)$ for all $p$. But $u$ is not equal almost everywhere on $D$ to a
   function $v\in W^{1,1}(B(0,1))$. Suppose that it is, and let $\varphi\ge0$ be a test function on $B(0,1)\cap\{x_1>\frac12\}$ with $\varphi(\frac34,0)>0$. On $D\cap\{x_1>\frac12\}$ the function $u$ is the sign of $x_2$ up to the null set where $x_2=0$, and $\nabla u=0$. Hence
   $$
   0=-\int_{B(0,1)}\varphi\,\partial_2v\,dx=\int_{B(0,1)}v\,\partial_2\varphi\,dx=-2\int_{\mathbb{R}}\varphi(x_1,0)\,dx_1<0,
   $$
   a contradiction. So for no $p$ is $u$ the restriction to $D$ of a function in $W^{1,p}(\mathbb{R}^2)$. Moreover $u$ is not a limit in $W^{1,p}(D)$ of restrictions of test functions $\varphi_k$ on $\mathbb{R}^2$. For $B(0,1)\setminus D$ is a null set, so such a sequence $(\varphi_k)$ would converge in the Banach space $W^{1,p}(B(0,1))$ ({prf:ref}`thm-sobolev-space-banach`) to a function that is equal to $u$
   almost everywhere.
1. Let $U=\{x\in\mathbb{R}^2:x_2>\sqrt{|x_1|}\}$. The boundary of $U$ is the graph of a continuous function. But
   $$
   |U\cap B(0,s)|\le\int_0^s2t^2\,dt=\tfrac23s^3\qquad\text{for all }s>0,
   $$
   so $U$ is not a Lipschitz domain by {prf:ref}`prop-lipschitz-domain-properties`(3), applied at $a=0$.
1. Let $P=\{x\in\mathbb{R}^2:0<x_1<1,\ |x_2|<x_1^2\}$ and $u(x)=x_1^{-1/4}$. Then
   $$
   \begin{aligned}
   \int_P|\nabla u|^2\,dx&=\frac1{16}\int_0^12t^2\,t^{-5/2}\,dt<\infty\qquad\text{and}\\
   \int_P|u|^{12}\,dx&=\int_0^12t^2\,t^{-3}\,dt=\infty.
   \end{aligned}
   $$
   As $|u|\le4\,|\nabla u|$, it follows that $u\in W^{1,2}(P)$, but $u\notin L^{12}(P)$. As in (2) we have $|P\cap B(0,s)|\le\frac23s^3$ for all $s>0$, so $P$ is not a Lipschitz domain.

:::

On a bounded Lipschitz domain in the plane the functions in $W^{1,2}$ belong to $L^q$ for all $q<\infty$ ({prf:ref}`thm-sobolev-embeddings-lipschitz`). {prf:ref}`ex-not-lipschitz-domains`(3) shows that this can fail if the boundary has a cusp.

## Extension

:::{prf:lemma} Smooth partitions of unity
:label: lem-smooth-partition-of-unity

Let $L\subseteq\mathbb{R}^n$ be a compact set and $N_1,\dots,N_m\subseteq\mathbb{R}^n$ open sets with $L\subseteq N_1\cup\dots\cup N_m$. There are test functions $\zeta_1,\dots,\zeta_m$ on $\mathbb{R}^n$ with values in $[0,1]$ such that $\zeta_j$ is a test function on $N_j$ for every $j$, $\sum_j\zeta_j\le1$ on $\mathbb{R}^n$, and $\sum_j\zeta_j=1$ on a neighbourhood of $L$.
:::

:::{prf:proof}
Every $x\in L$ is the centre of a closed ball that is contained in one of the sets $N_j$. By compactness finitely many of these balls have interiors that cover $L$. Let $L_j$ be the union of those that are contained in $N_j$, where each ball is assigned to one $j$. Then $L_j$ is a compact subset of $N_j$, and $L_1\cup\dots\cup L_m$ is a
neighbourhood of $L$. Choose $\varepsilon>0$ such that all points at distance at most $2\varepsilon$ from $L_j$ belong to $N_j$, for all $j$, and let $\psi_j=\varrho_\varepsilon*1_{L_j'}$ for the set $L_j'$ of the points at distance at most $\varepsilon$ from $L_j$. By {prf:ref}`lem-mollification`(1) this is a test function on $N_j$.
It has values in $[0,1]$, and it is equal to $1$ on $L_j$, because $\varrho_\varepsilon$ vanishes outside the ball of radius $\varepsilon$ around $0$. Let
$$
\zeta_1=\psi_1,\qquad\zeta_j=\psi_j\,(1-\psi_1)\cdots(1-\psi_{j-1})\quad\text{for }2\le j\le m.
$$
Then $\sum_j\zeta_j=1-(1-\psi_1)\cdots(1-\psi_m)$, which is at most $1$ everywhere and equal to $1$ on $L_1\cup\dots\cup L_m$.
:::

In particular (for $m=1$) there is, for every compact subset $L$ of an open set $N$, a test function on $N$ with values in $[0,1]$ that is equal to $1$ on a neighbourhood of $L$.

:::{prf:lemma} Extension of a localised function by zero
:label: lem-local-extension-by-zero

Let $1\le p\le\infty$, let $U$ and $N$ be open subsets of $\mathbb{R}^n$, and let $L\subseteq N$ be compact. Let $v\in W^{1,p}(U\cap N)$ vanish almost everywhere outside $L$. Then the extension of $v$ by zero to $U$ belongs to $W^{1,p}(U)$, and its weak gradient is the extension of $\nabla v$ by zero.
:::

:::{prf:proof}
The function $v$ vanishes almost everywhere on the open set $(U\cap N)\setminus L$, and so does $\nabla v$ ({prf:ref}`prop-weak-derivative-properties`(1)). Let $\varphi$ be a test function on $U$, and let $\zeta$ be a test function on $N$ that is equal to $1$ on a neighbourhood of $L$ ({prf:ref}`lem-smooth-partition-of-unity`). Then $\zeta\varphi$ is a test function on $U\cap N$, and $\partial_i(\zeta\varphi)=\partial_i\varphi$ near $L$. Hence
$$
\int_{U\cap N}v\,\partial_i\varphi\,dx=\int_{U\cap N}v\,\partial_i(\zeta\varphi)\,dx=-\int_{U\cap N}\partial_iv\,\zeta\varphi\,dx=-\int_{U\cap N}\partial_iv\,\varphi\,dx,
$$
which is the claim, as the extended functions vanish on $U\setminus N$.
:::

:::{prf:lemma} Flattening of a graph
:label: lem-graph-flattening

Let $\gamma\colon\mathbb{R}^{n-1}\to\mathbb{R}$ be a $K$-Lipschitz function and $\Phi(x)=(x',x_n+\gamma(x'))$. Then $\Phi$ is a homeomorphism of $\mathbb{R}^n$ that preserves Lebesgue measure, and it maps $H$ onto $\{x\in\mathbb{R}^n:x_n>\gamma(x')\}$. Let $U\subseteq\mathbb{R}^n$ be open and $1\le p\le\infty$. The map $u\mapsto u\circ\Phi$ is a
linear bijection of $W^{1,p}(\Phi(U))$ onto $W^{1,p}(U)$, and for $u\in W^{1,p}(\Phi(U))$ we have
$$
\begin{aligned}
\partial_i(u\circ\Phi)(x)&=(\partial_iu)(\Phi(x))+\partial_i\gamma(x')\,(\partial_nu)(\Phi(x))\quad\text{for }i<n,\\
\partial_n(u\circ\Phi)(x)&=(\partial_nu)(\Phi(x)),
\end{aligned}
$$
where $\partial_i\gamma$ is the weak derivative of $\gamma$ on $\mathbb{R}^{n-1}$. In particular $\|u\circ\Phi\|_p=\|u\|_p$ and $\|u\circ\Phi\|_{1,p}\le(1+K)\,\|u\|_{1,p}$.
:::

:::{prf:proof}
The inverse of $\Phi$ is $x\mapsto(x',x_n-\gamma(x'))$, so $\Phi$ is a homeomorphism. It preserves Lebesgue measure by Fubini's theorem, because it is a translation on every line parallel to $e_n$. For $n=1$ the function $\gamma$ is a constant, and the other claims are clear. Let $n\ge2$. By
{prf:ref}`thm-sobolev-lipschitz`(2) the function $\gamma$ is weakly differentiable on $\mathbb{R}^{n-1}$ with $|\nabla\gamma|\le K$ almost everywhere. For a weakly differentiable function $u$ let $D_iu$ be the right-hand side of the formula for $\partial_i(u\circ\Phi)$. It is defined almost everywhere, because $\Phi$ preserves null sets.

First let $u$ be a test function on $\mathbb{R}^n$. Let $\gamma_\varepsilon=\varrho_\varepsilon*\gamma$ with the function $\varrho_\varepsilon$ of $\mathbb{R}^{n-1}$, and $\Phi_\varepsilon(x)=(x',x_n+\gamma_\varepsilon(x'))$. We have $|\gamma_\varepsilon-\gamma|\le K\varepsilon$, and $\partial_i\gamma_\varepsilon=\varrho_\varepsilon*\partial_i\gamma$ converges to
$\partial_i\gamma$ in $L^1$ on bounded sets for $\varepsilon\to0$, by {prf:ref}`prop-weak-derivative-properties`(5) and {prf:ref}`lem-mollification`(3), applied to the product of $\partial_i\gamma$ and the indicator function of a large ball. The classical chain rule holds for $u\circ\Phi_\varepsilon$. As $u$ and its derivatives are
uniformly continuous, $u\circ\Phi_\varepsilon\to u\circ\Phi$ uniformly and $\partial_i(u\circ\Phi_\varepsilon)\to D_iu$ in $L^1$ on bounded sets. So $u\circ\Phi$ is weakly differentiable on $\mathbb{R}^n$ with $\partial_i(u\circ\Phi)=D_iu$ by {prf:ref}`prop-weak-derivative-properties`(4).

Now let $u\in W^{1,p}(\Phi(U))$, and let $\varphi$ be a test function on $U$ that vanishes outside the compact set $M\subseteq U$. Let $\zeta$ be a test function on $\Phi(U)$ that is equal to $1$ on a neighbourhood of $\Phi(M)$ ({prf:ref}`lem-smooth-partition-of-unity`). By {prf:ref}`prop-weak-derivative-properties`(3) and
{prf:ref}`lem-local-extension-by-zero` the extension $w$ of $\zeta u$ by zero belongs to $W^{1,1}(\mathbb{R}^n)$. The test functions $w_k=\varrho_{1/k}*w$ converge to $w$ in $W^{1,1}(\mathbb{R}^n)$. As $\Phi$ preserves Lebesgue measure and $|\partial_i\gamma|\le K$, it follows that $w_k\circ\Phi\to w\circ\Phi$ and $D_iw_k\to D_iw$ in $L^1(\mathbb{R}^n)$. So
$w\circ\Phi$ is weakly differentiable with $\partial_i(w\circ\Phi)=D_iw$, again by {prf:ref}`prop-weak-derivative-properties`(4). On a neighbourhood of $M$ we have $w\circ\Phi=u\circ\Phi$ and $D_iw=D_iu$, and therefore
$$
\int_U(u\circ\Phi)\,\partial_i\varphi\,dx=-\int_UD_iu\;\varphi\,dx.
$$
This proves the formulas. They give $|\nabla(u\circ\Phi)|\le|\nabla u|\circ\Phi+|\nabla\gamma|\,|\partial_nu|\circ\Phi\le(1+K)\,|\nabla u|\circ\Phi$, and hence the estimates, because $\Phi$ preserves Lebesgue measure. The map $u\mapsto u\circ\Phi$ is bijective, because its inverse is the map that belongs to $-\gamma$ in the same way.
:::

:::{prf:lemma} Extension by reflection
:label: lem-reflection-extension

Let $1\le p\le\infty$. For a function $u$ on $H$ let $Ru$ be the function on $\mathbb{R}^n$ with $(Ru)(x)=u(x',|x_n|)$ for $x_n\ne0$. If $u\in W^{1,p}(H)$, then $Ru\in W^{1,p}(\mathbb{R}^n)$, with
$$
\partial_i(Ru)=R(\partial_iu)\quad(i<n),\qquad\partial_n(Ru)(x)=\operatorname{sgn}(x_n)\,R(\partial_nu)(x),
$$
and we have $\|Ru\|_p\le2\,\|u\|_p$ and $\|Ru\|_{1,p}\le2\,\|u\|_{1,p}$.
:::

:::{prf:proof}
It suffices to prove the formulas. Let $\varphi$ be a test function on $\mathbb{R}^n$, and for $x\in\mathbb{R}^n$ let
$$
\psi(x)=\varphi(x',x_n)+\varphi(x',-x_n),\qquad\chi(x)=\varphi(x',x_n)-\varphi(x',-x_n).
$$
Let $\eta$ be an infinitely differentiable function on $\mathbb{R}$ with values in $[0,1]$ such that $\eta(t)=0$ for $t\le1$ and $\eta(t)=1$ for $t\ge2$, and let $\eta_k(x)=\eta(kx_n)$ for $k\ge1$. The functions $\eta_k\psi$ and $\eta_k\chi$ are test functions on $H$. The functions $u$ and $\partial_iu$ are integrable on bounded subsets of $H$, so for $i<n$
dominated convergence gives
$$
\begin{aligned}
\int_{\mathbb{R}^n}(Ru)\,\partial_i\varphi\,dx&=\int_Hu\,\partial_i\psi\,dx=\lim_{k\to\infty}\int_Hu\,\partial_i(\eta_k\psi)\,dx\\
&=-\lim_{k\to\infty}\int_H\partial_iu\,\eta_k\psi\,dx=-\int_H\partial_iu\,\psi\,dx=-\int_{\mathbb{R}^n}R(\partial_iu)\,\varphi\,dx.
\end{aligned}
$$
Let $i=n$. We have $\chi(x',0)=0$, so there is a constant $M$ with $|\chi(x)|\le M|x_n|$ for all $x$. The function $\partial_n\eta_k(x)=k\,\eta'(kx_n)$ vanishes unless $\frac1k\le x_n\le\frac2k$, and so $|\chi\,\partial_n\eta_k|\le2M\sup|\eta'|$. Hence $\int_Hu\,\chi\,\partial_n\eta_k\,dx\to0$ by dominated convergence, and
$$
\begin{aligned}
\int_{\mathbb{R}^n}(Ru)\,\partial_n\varphi\,dx&=\int_Hu\,\partial_n\chi\,dx=\lim_{k\to\infty}\int_Hu\,\partial_n(\eta_k\chi)\,dx\\
&=-\int_H\partial_nu\,\chi\,dx=-\int_{\mathbb{R}^n}\operatorname{sgn}(x_n)\,R(\partial_nu)\,\varphi\,dx.
\end{aligned}
$$
:::

:::{prf:theorem} Extension of Sobolev functions
:label: thm-sobolev-extension

Let $\Omega$ be a bounded Lipschitz domain, and let $W$ be an open set that contains $\overline\Omega$. There are a linear map $E\colon W^{1,1}(\Omega)\to W^{1,1}(\mathbb{R}^n)$, a compact set $L\subseteq W$, and a constant $C$ such that the following hold for all $u\in W^{1,1}(\Omega)$.

1. We have $Eu=u$ almost everywhere on $\Omega$ and $Eu=0$ almost everywhere on $\mathbb{R}^n\setminus L$.
1. If $1\le p\le\infty$ and $u\in W^{1,p}(\Omega)$, then $Eu\in W^{1,p}(\mathbb{R}^n)$, with $\|Eu\|_p\le C\,\|u\|_p$ and $\|Eu\|_{1,p}\le C\,\|u\|_{1,p}$.
1. If $u\ge0$ almost everywhere, then $Eu\ge0$ almost everywhere. If $u$ is equal almost everywhere to a continuous function on $\overline\Omega$, then $Eu$ is equal almost everywhere to a continuous function on $\mathbb{R}^n$.

:::

As $\Omega$ is bounded, $W^{1,p}(\Omega)\subseteq W^{1,1}(\Omega)$ for all $p$. So $E$ is defined on $W^{1,p}(\Omega)$, and by (2) it is a bounded linear operator from $W^{1,p}(\Omega)$ to $W^{1,p}(\mathbb{R}^n)$.

:::{prf:proof}
By {prf:ref}`prop-lipschitz-domain-properties`(4) and the remark after {prf:ref}`def-lipschitz-domain` there are finitely many Lipschitz charts $(T_j,\gamma_j,r_j,h_j)$, $1\le j\le m$, whose cylinders $N_j=T_j(Z_j)$ are contained in $W$ and cover $\partial\Omega$. Let $N_0=\Omega$, and let $\zeta_0,\dots,\zeta_m$ be test functions as in
{prf:ref}`lem-smooth-partition-of-unity` for the compact set $\overline\Omega\subseteq N_0\cup\dots\cup N_m$. For $1\le j\le m$ let $\Phi_j(x)=(x',x_n+\gamma_j(x'))$ and $G_j=\Phi_j(H)=\{x:x_n>\gamma_j(x')\}$, let $L_j$ be the compact subset $T_j^{-1}(\operatorname{supp}\zeta_j)$ of $Z_j$, and let $\theta_j$ be a test function on $Z_j$ with values in $[0,1]$ that is equal to $1$ on $L_j$.

Let $u\in W^{1,1}(\Omega)$. Let $E_0u$ be the extension of $\zeta_0u$ by zero to $\mathbb{R}^n$. Let $1\le j\le m$. The function $(\zeta_ju)\circ T_j$ is defined on $T_j^{-1}(\Omega)\cap Z_j=G_j\cap Z_j$, and it vanishes outside $L_j$. Let $v_j$ be its extension by zero to $G_j$. We define
$$
w_j=R(v_j\circ\Phi_j)\circ\Phi_j^{-1},\qquad E_ju=(\theta_jw_j)\circ T_j^{-1},\qquad Eu=E_0u+E_1u+\dots+E_mu,
$$
where $R$ is the reflection of {prf:ref}`lem-reflection-extension`. The function $w_j$ is defined almost everywhere on $\mathbb{R}^n$, it is equal to $v_j$ on $G_j$, and $\theta_jw_j$ is extended by zero outside $Z_j$.

(1) On $\Omega\cap N_j$ we have $E_ju=(\theta_jv_j)\circ T_j^{-1}=\zeta_ju$, and on $\Omega\setminus N_j$ both $E_ju$ and $\zeta_ju$ are $0$. So $Eu=\sum_j\zeta_ju=u$ on $\Omega$. Moreover $Eu$ vanishes outside the union $L$ of $\operatorname{supp}\zeta_0$ and the sets $T_j(\operatorname{supp}\theta_j)$, which is a compact subset of $W$.

(2) If $\zeta$ is a test function on $\mathbb{R}^n$ and $v\in W^{1,p}(V)$ for an open set $V$, then {prf:ref}`prop-weak-derivative-properties`(3) gives
$$
\|\zeta v\|_p\le\sup|\zeta|\,\|v\|_p\qquad\text{and}\qquad\|\zeta v\|_{1,p}\le(\sup|\zeta|+\sup|\nabla\zeta|)\,\|v\|_{1,p}.
$$
So $\zeta_ju\in W^{1,p}(\Omega)$. The extensions by zero are in $W^{1,p}$ with the same norms by {prf:ref}`lem-local-extension-by-zero`, the maps $\Phi_j$ and $\Phi_j^{-1}$ multiply the norms at most by $1+K_j$ by {prf:ref}`lem-graph-flattening`, where $K_j$ is a Lipschitz constant of $\gamma_j$, the reflection multiplies them at
most by $2$ by {prf:ref}`lem-reflection-extension`, and the rigid motions preserve them. So $Eu\in W^{1,p}(\mathbb{R}^n)$, and the two estimates hold with a constant that depends only on the charts and the functions $\zeta_j$ and $\theta_j$, and not on $p$ or $u$. For $p=1$ this shows that $E$ maps $W^{1,1}(\Omega)$ to $W^{1,1}(\mathbb{R}^n)$, and $E$ is linear by its definition.

(3) All functions $\zeta_j$ and $\theta_j$ are nonnegative, so $E$ preserves nonnegative functions. Let $u$ be continuous on $\overline\Omega$. Then $E_0u$ is continuous. The function $v_j$ extends to a continuous function on $\overline{G_j}$, because $(\zeta_ju)\circ T_j$ is continuous on $\overline{G_j}\cap Z_j$ and vanishes outside the
compact subset $L_j$ of $Z_j$. So $v_j\circ\Phi_j$ extends to a continuous function on $\overline H$, its reflection is continuous on $\mathbb{R}^n$, and $E_ju$ is continuous.
:::

:::{prf:corollary} Density of functions smooth up to the boundary
:label: cor-density-smooth-functions-lipschitz

Let $\Omega$ be a bounded Lipschitz domain and $1\le p<\infty$. The restrictions to $\Omega$ of the test functions on $\mathbb{R}^n$ are dense in $W^{1,p}(\Omega)$.
:::

:::{prf:proof}
Let $u\in W^{1,p}(\Omega)$, and let $E$ be the extension operator of {prf:ref}`thm-sobolev-extension`. By {prf:ref}`prop-sobolev-zero-boundary`(3) there are test functions on $\mathbb{R}^n$ that converge to $Eu$ in $W^{1,p}(\mathbb{R}^n)$. Their restrictions converge to $u$ in $W^{1,p}(\Omega)$.
:::

By {prf:ref}`ex-not-lipschitz-domains`(1) the theorem and the corollary do not hold for the slit disc.

## Embeddings and inequalities

:::{prf:theorem} Embeddings on Lipschitz domains
:label: thm-sobolev-embeddings-lipschitz

Let $\Omega$ be a bounded Lipschitz domain and $1\le p\le\infty$. There is a constant $C$ such that the following hold for all $u\in W^{1,p}(\Omega)$.

1. If $p<n$ and $1\le q\le p^*$, or if $p=n$ and $1\le q<\infty$, then $u\in L^q(\Omega)$ and $\|u\|_q\le C\,\|u\|_{1,p}$, where $C$ depends also on $q$.
1. Let $p>n$, and let $\alpha=1-n/p$, with $\alpha=1$ for $p=\infty$. Then $u$ is equal almost everywhere to a continuous function on $\overline\Omega$, which we denote by $u$ too, and for all $x,y\in\overline\Omega$ we have
   $$
   |u(x)|\le C\,\|u\|_{1,p}\qquad\text{and}\qquad|u(x)-u(y)|\le C\,\|u\|_{1,p}\,|x-y|^\alpha.
   $$

In particular $W^{1,\infty}(\Omega)$ consists of the functions that are equal almost everywhere to a Lipschitz function on $\Omega$.
:::

:::{prf:proof}
Let $E$ be the extension operator of {prf:ref}`thm-sobolev-extension` with $W=\mathbb{R}^n$. (1) For $n=p=1$ {prf:ref}`thm-sobolev-one-variable`(3) with $I=\mathbb{R}$ and $\ell=1$ gives $|Eu|\le2\,\|Eu\|_{1,1}$ almost everywhere, and the claim follows because $|\Omega|<\infty$. Let $n\ge2$. For $q\ge p$ the claim follows from {prf:ref}`cor-sobolev-embeddings`(1), applied to $Eu$. For $q<p$ we use Hölder's inequality ({prf:ref}`thm-lp-spaces`) and $|\Omega|<\infty$. (2) Apply {prf:ref}`thm-morrey-inequality`(3) to $Eu$. The last claim follows from (2) for
$p=\infty$ and from {prf:ref}`thm-sobolev-lipschitz`(2), because a Lipschitz function on a bounded set is bounded.
:::

:::{prf:theorem} Compact embeddings on Lipschitz domains
:label: thm-rellich-kondrachov-lipschitz

Let $\Omega$ be a bounded Lipschitz domain and $1\le p\le\infty$.

1. If $p<n$ and $1\le q<p^*$, or if $p\ge n$ and $1\le q<\infty$, then the inclusion of $W^{1,p}(\Omega)$ in $L^q(\Omega)$ is a compact operator.
1. If $p>n$, every bounded sequence in $W^{1,p}(\Omega)$ has a subsequence whose continuous representatives converge uniformly on $\overline\Omega$. If $n<p<\infty$ and $0<\beta<1-n/p$, the limit $u$ of such a subsequence $(u_k)$ satisfies
   $$
   \sup_{x\ne y}\frac{|(u_k-u)(x)-(u_k-u)(y)|}{|x-y|^\beta}\to0\qquad\text{for }k\to\infty,\text{ with }x,y\in\overline\Omega.
   $$

In particular the inclusion of $W^{1,p}(\Omega)$ in $L^p(\Omega)$ is a compact operator for $1\le p\le\infty$.
:::

:::{prf:proof}
Let $W$ be an open ball that contains $\overline\Omega$, and let $E$ be the extension operator of {prf:ref}`thm-sobolev-extension` for $W$. Let $p<\infty$. By {prf:ref}`prop-sobolev-zero-boundary`(2) the restriction to $W$ of $Eu$ belongs to $W^{1,p}_0(W)$, so $E$ gives a bounded linear operator $W^{1,p}(\Omega)\to W^{1,p}_0(W)$.

For $p\le n$ and $n\ge2$ item (1) follows from {prf:ref}`thm-sobolev-compact-embeddings` for $W$, because the restriction to $\Omega$ is a bounded operator $L^q(W)\to L^q(\Omega)$. Let $n=p=1$, and let $(u_k)$ be a bounded sequence in $W^{1,1}(\Omega)$. By {prf:ref}`thm-rellich-kondrachov` for $W$ a subsequence of $(Eu_k)$ converges in $L^1(W)$ to a function $v$. By
{prf:ref}`thm-sobolev-one-variable`(3) the functions $|Eu_k|$ have a common bound $M$, so $|v|\le M$ almost everywhere, and $\|u_k-v\|_q^q\le(2M)^{q-1}\,\|u_k-v\|_1$ on $\Omega$. So the subsequence converges in $L^q(\Omega)$. Let $p>n$. If $p<\infty$, the first claim of (2) follows from {prf:ref}`cor-morrey-compact-embedding` for $W$. If $p=\infty$, it follows from the case $p=n+1$, as $\Omega$ is bounded.
Uniform convergence on $\Omega$ implies convergence in $L^q(\Omega)$ for all $q$, so (1) holds for $p>n$ too.

For the second claim of (2) let $\alpha=1-n/p$ and $w_k=u_k-u$, and let $M$ be a bound of the norms $\|u_k\|_{1,p}$. By {prf:ref}`thm-sobolev-embeddings-lipschitz`(2) we have $|u_k(x)-u_k(y)|\le CM|x-y|^\alpha$, and the same holds for the limit $u$. Therefore
$$
\begin{aligned}
\frac{|w_k(x)-w_k(y)|}{|x-y|^\beta}&=\biggl(\frac{|w_k(x)-w_k(y)|}{|x-y|^\alpha}\biggr)^{\beta/\alpha}|w_k(x)-w_k(y)|^{1-\beta/\alpha}\\
&\le(2CM)^{\beta/\alpha}\,(2\sup|w_k|)^{1-\beta/\alpha}\to0.
\end{aligned}
$$
The last claim is contained in (1) for $p<\infty$, because $p<p^*$ for $p<n$, and in (2) for $p=\infty$.
:::

:::{prf:theorem} Poincaré–Wirtinger inequality on Lipschitz domains
:label: thm-poincare-wirtinger-lipschitz

Let $\Omega$ be a bounded connected Lipschitz domain, let $S\subseteq\Omega$ be a measurable set with $|S|>0$, and let $1\le p\le\infty$. There is a constant $C$ such that
$$
\|u-u_S\|_p\le C\,\|\nabla u\|_p\qquad\text{for all }u\in W^{1,p}(\Omega),\text{ where }u_S=\frac1{|S|}\int_Su\,dx.
$$
:::

:::{prf:proof}
Suppose that there is no such constant. Then there are functions $v_k\in W^{1,p}(\Omega)$ for $k\ge1$ with $(v_k)_S=0$, $\|v_k\|_p=1$, and $\|\nabla v_k\|_p\le\frac1k$: we subtract from a function its mean over $S$ and divide by the norm. By {prf:ref}`thm-rellich-kondrachov-lipschitz` we may pass to a subsequence that converges in $L^p(\Omega)$ to a
function $v$. Then $\|v\|_p=1$. As $\Omega$ is bounded, the sequence converges in $L^1(\Omega)$ too, by Hölder's inequality ({prf:ref}`thm-lp-spaces`), so $v_S=0$. By {prf:ref}`prop-weak-derivative-properties`(4) the function $v$ is weakly differentiable with $\nabla v=0$, and so it is equal to a constant almost everywhere ({prf:ref}`cor-zero-weak-gradient`). As $v_S=0$, this constant is $0$, which
contradicts $\|v\|_p=1$.
:::

If $p<n$, {prf:ref}`thm-sobolev-embeddings-lipschitz`(1) for $u-u_S$ shows that $\|u-u_S\|_{p^*}\le C'\,\|\nabla u\|_p$ with another constant $C'$. For convex sets {prf:ref}`thm-poincare-wirtinger-inequality` gives an explicit constant. The set $\Omega$ has to be connected: if $\Omega$ is the union of two disjoint nonempty open sets, the function that is
equal to $1$ on one of them and to $0$ on the other has the gradient zero, and it is not constant. The next example shows that it does not suffice that $\Omega$ is bounded and connected.

:::{prf:example} Rooms and passages
:label: ex-rooms-and-passages

Let $n=2$. For $k\ge0$ let $a_k=4-4\cdot2^{-k}$ and $w_k=2^{-(k+1)^2}$, and let
$$
\begin{aligned}
R_k&=(a_k,\,a_k+2^{-k})\times(0,2^{-k}),\\
P_k&=(a_k,\,a_{k+1}+2^{-(k+1)})\times(0,w_k),\\
\Omega&=\bigcup_{k\ge0}(R_k\cup P_k).
\end{aligned}
$$
The *rooms* $R_k$ are squares of side $2^{-k}$. As $a_{k+1}=a_k+2\cdot2^{-k}$, there is a gap of length $2^{-k}$ between $R_k$ and $R_{k+1}$, and the *passage* $P_k$ joins these two rooms along their lower sides. The set $\Omega$ is open, bounded, and connected.

Let $1\le p<\infty$. There is no constant $C$ such that every $u\in W^{1,p}(\Omega)$ satisfies $\|u-c\|_p\le C\,\|\nabla u\|_p$ for some $c\in\mathbb{R}$. To see this, let $u_k(x)=0$ for $x_1\le a_k+2^{-k}$, let $u_k(x)=1$ for $x_1\ge a_{k+1}$, and let $u_k(x)=2^k(x_1-a_k-2^{-k})$ between. This is a $2^k$-Lipschitz function, so $u_k\in W^{1,p}(\Omega)$ and
$|\nabla u_k|\le2^k$ ({prf:ref}`thm-sobolev-lipschitz`(2)). The gradient vanishes outside the gap between $R_k$ and $R_{k+1}$, and this gap meets $\Omega$ in a set of measure $2^{-k}w_k$. Hence $\|\nabla u_k\|_p^p\le2^{kp}\,w_k$. On the other hand, $u_k=0$ on $R_0$, which has measure $1$, and $u_k=1$ on $R_{k+1}$, which has measure $4^{-(k+1)}$. For every
$c\in\mathbb{R}$ one of the numbers $|c|$ and $|1-c|$ is at least $\frac12$, so $\|u_k-c\|_p^p\ge2^{-p}\,4^{-(k+1)}$. The quotient
$$
\frac{\|u_k-c\|_p^p}{\|\nabla u_k\|_p^p}\ge2^{-p}\,4^{-(k+1)}\,2^{-kp}\,2^{(k+1)^2}
$$
tends to $\infty$ for $k\to\infty$.

So $\Omega$ is not a Lipschitz domain. The proof of {prf:ref}`thm-poincare-wirtinger-lipschitz` uses only that $\Omega$ is bounded and connected and that the inclusion of $W^{1,p}(\Omega)$ in $L^p(\Omega)$ is a compact operator. So for $1\le p<\infty$ this inclusion is not compact for the set $\Omega$ considered here.
:::

% history

Rellich proved his theorem on convergence in mean in 1930 for functions on plane domains bounded
by finitely many piecewise smooth curves without cusps {cite:p}`Rellich1930`. In 1954 Deny and
Lions asked, for $n\ge3$, for which open sets $\Omega$ every distribution whose first derivatives
belong to $L^2(\Omega)$ belongs to $L^q(\Omega)$, where $1/q=1/2-1/n$, if one may subtract a
constant when $\Omega$ has infinite measure. They remarked that the answer can be negative, and
they referred for this to the book of Courant and Hilbert and to a paper of Nikodym. The connected
open sets of finite measure for which these distributions belong to $L^2(\Omega)$ they called
Nikodym sets. They characterised them by the inequality of
{prf:ref}`thm-poincare-wirtinger-lipschitz` for $p=2$ and $S=\Omega$, which they named after
Poincaré, and they proved, by an argument that they adapted from Sobolev, that for bounded
connected open sets with a cone condition the answer to their question is positive. For connected
open sets with this property and with a boundary of class $C^1$ they constructed an extension
operator by reflection {cite:p}`DenyLions1954`.

In 1957 Gagliardo considered bounded open sets whose boundary is the graph of a Lipschitz function
near each of its points, and he used, as a known fact, that bi-Lipschitz maps carry Sobolev
functions to Sobolev functions {cite:p}`Gagliardo1957`. In the survey of Lamberti and Provenzano
the definition is given with finitely many cuboids in the place of the cylinders
{cite:p}`LambertiProvenzano2020`. Gilbarg and Trudinger define domains of class $C^{0,1}$ by the
condition that the boundary can be flattened locally by bi-Lipschitz maps, and they remark that
this holds if the boundary is locally the graph of a Lipschitz function. For these domains they
prove the extension theorem, and they deduce the embeddings from it; they prove the extension
theorem also for derivatives of higher order, on domains with a smoother boundary, and they get
the embeddings of higher order by iteration {cite:p}`GilbargTrudinger2001`. Brezis proves the
extension theorem, the density theorem, and the embeddings for boundaries of class $C^1$, and he
states the Poincaré–Wirtinger inequality for them {cite:p}`Brezis2011`.

The proof of the extension theorem on this page is that of these two books, with a partition of
unity, flattening, and reflection. As the boundary is a graph, it can be flattened by a map that
preserves Lebesgue measure, and this makes the change of variables elementary.

% formalisation-note

Lipschitz domains and the results of this page are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev`, by the Tau Ceti contributors: Lipschitz domains in the folder `LipschitzDomain`, with the slit disc and the cusp in `Examples/Planar.lean` and the domain of rooms and passages, with the dimensions given here, in
`Examples/RoomsAndPassages.lean`; the flattening of a graph in `W1p/Shear.lean`; the reflection in `Trace/Extension.lean`; the extension theorem in `LipschitzDomain/GlobalExtension.lean`; and the embeddings and the Poincaré–Wirtinger inequality in the files `SobolevEmbedding.lean`, `Morrey.lean`, and
`RellichKondrachov.lean` of the same folder. Smooth partitions of unity are in Mathlib, in `Mathlib/Geometry/Manifold/PartitionOfUnity.lean`, by Yury Kudryashov. In the formal statement of the extension theorem the operator is given for each exponent separately, and nothing is said about the support of the extension or about continuous functions.
