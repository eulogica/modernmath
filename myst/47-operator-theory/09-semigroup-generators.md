(sec-semigroup-generators)=
# Generators of semigroups

The generator of a strongly continuous semigroup $S$ on a Banach space $X$ is the partially defined operator $Ax=\lim_{t\to0}\frac1t(S(t)x-x)$, whose domain $D(A)$ consists of the vectors $x$ for which the limit exists. For $S(t)=\exp(tA)$ with a bounded operator $A$ it is $A$. For the translations $(S(t)f)(x)=f(x+t)$ on $L^p(\mathbb{R})$ it is the derivative $f\mapsto f'$ on the Sobolev space $W^{1,p}(\mathbb{R})$.

This page contains the following.

- The definition ({prf:ref}`def-semigroup-generator`), and the derivative and the integral of an orbit ({prf:ref}`prop-generator-orbits`, with {prf:ref}`lem-integrals-continuous-functions` on integrals).
- A generator is closed and densely defined ({prf:ref}`thm-generator-closed-densely-defined`), and it determines its semigroup ({prf:ref}`thm-semigroup-determined-by-generator`). It is bounded if and only if the semigroup is uniformly continuous ({prf:ref}`prop-bounded-generator`).
- The generators of rescaled, similar, and restricted semigroups ({prf:ref}`prop-generator-constructions`), and the eigenvectors of a generator ({prf:ref}`prop-generator-eigenvectors`).
- The resolvent of a partially defined operator ({prf:ref}`def-partially-defined-resolvent` and {prf:ref}`prop-partially-defined-resolvent`). The resolvent of a generator is the Laplace transform of the semigroup ({prf:ref}`thm-semigroup-resolvent`).
- Dense subspaces of the domain: a criterion for cores ({prf:ref}`prop-invariant-core`), and the vectors whose orbits are infinitely differentiable ({prf:ref}`prop-smooth-orbits`).
- The generators of the semigroups of multiplications and translations ({prf:ref}`prop-multiplication-translation-generators`) and of the heat semigroup ({prf:ref}`prop-heat-semigroup-generator`).

On this page the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $X$ is a Banach space over $\mathbb{F}$. Partially defined operators on $X$, their graphs, and extensions $T\subseteq T'$ are as in {prf:ref}`def-partially-defined-operator`. For a partially defined operator $T$ on $X$ and $B\in B(X)$, the operators $T+B$ and $\lambda T$ with $\lambda\in\mathbb{F}$ have the domain $D(T)$. In particular $\lambda-T=\lambda I-T$ has the domain $D(T)$. Semigroups and growth bounds are as in {prf:ref}`def-strongly-continuous-semigroup` and {prf:ref}`def-semigroup-growth-bound`.

(sec-the-generator)=
## The generator

:::{prf:definition} Generator
:label: def-semigroup-generator

Let $S$ be a strongly continuous semigroup on $X$. The *generator* of $S$ is the partially defined operator $A$ on $X$ with
$$
D(A)=\Bigl\{x\in X:\lim_{t\to0,\,t>0}\frac{S(t)x-x}t\text{ exists in }X\Bigr\},\qquad Ax=\lim_{t\to0,\,t>0}\frac{S(t)x-x}t.
$$
:::

The domain is a subspace, and $A$ is linear on it, because limits are linear. The word “infinitesimal generator” is also used, and in some texts the generator is $-A$, so that $S(t)$ corresponds to $e^{-tA}$. Here the sign is always that of {prf:ref}`def-semigroup-generator`. This is the generator of {prf:ref}`def-c0-semigroup`.

The integrals on this page are Bochner integrals ({prf:ref}`def-bochner-integral`) with respect to Lebesgue measure on intervals.

:::{prf:lemma} Integrals of continuous functions
:label: lem-integrals-continuous-functions

Let $a<b$, and let $u\colon[a,b]\to X$ be continuous.

1. The function $u$ is Bochner integrable, and the function $U(t)=\int_a^tu(s)\,ds$ is continuously differentiable on $[a,b]$ with $U'=u$.
1. If $u$ is continuously differentiable on $[a,b]$, then $u(b)-u(a)=\int_a^bu'(s)\,ds$.
:::

:::{prf:proof}
(1) The function $u$ is weakly measurable, and its range is separable, because the values at the rational points of $[a,b]$ are dense in it. So $u$ is strongly measurable ({prf:ref}`thm-pettis-measurability`). It is bounded, hence integrable ({prf:ref}`thm-bochner-integrability`). For $s,t\in[a,b]$ with $s\ne t$ the vector $\frac1{t-s}(U(t)-U(s))-u(t)$ is the mean of $u-u(t)$ over the interval between $s$ and $t$. So its norm is at most the supremum of $\|u(r)-u(t)\|$ for $r$ in this interval, which converges to $0$ as $s\to t$.

(2) By (1) the function $t\mapsto u(t)-\int_a^tu'(s)\,ds$ is continuous on $[a,b]$, and its derivative is $0$. So it is constant by {prf:ref}`thm-mean-value-inequality`(2).
:::

:::{prf:proposition} Orbits and the generator
:label: prop-generator-orbits

Let $S$ be a strongly continuous semigroup on $X$ with the generator $A$.

1. If $x\in D(A)$ and $t\ge0$, then $S(t)x\in D(A)$ and $AS(t)x=S(t)Ax$. The orbit of $x$ is continuously differentiable on $[0,\infty)$, and
   $$
   \frac d{dt}S(t)x=AS(t)x=S(t)Ax\qquad\text{for all }t\ge0.
   $$
1. For all $x\in X$ and $t\ge0$ we have
   $$
   \int_0^tS(s)x\,ds\in D(A)\qquad\text{and}\qquad A\int_0^tS(s)x\,ds=S(t)x-x.
   $$
1. For $x,y\in X$ we have $x\in D(A)$ and $Ax=y$ if and only if
   $$
   S(t)x-x=\int_0^tS(s)y\,ds\qquad\text{for all }t\ge0.
   $$
:::

:::{prf:proof}
The orbits are continuous ({prf:ref}`prop-semigroup-orbits-continuous`), so the integrals exist.

(1) For $h>0$ the operator $S(t)$ commutes with $S(h)$, hence
$$
\frac{S(h)S(t)x-S(t)x}h=S(t)\,\frac{S(h)x-x}h\to S(t)Ax\qquad(h\to0).
$$
So $S(t)x\in D(A)$ and $AS(t)x=S(t)Ax$, and since the left-hand side is $\frac1h(S(t+h)x-S(t)x)$, the orbit has at $t$ the derivative $S(t)Ax$ from the right. For $0<h\le t$ we have
$$
\frac{S(t)x-S(t-h)x}h=S(t-h)\,\frac{S(h)x-x}h\to S(t)Ax\qquad(h\to0)
$$
by {prf:ref}`prop-semigroup-orbits-continuous`(2). So $S(t)Ax$ is also the derivative from the left, and it depends continuously on $t$.

(2) Let $h>0$. Bounded operators commute with the integral ({prf:ref}`prop-bochner-integral-properties`(1)), so
$$
\frac{S(h)-I}h\int_0^tS(s)x\,ds=\frac1h\int_h^{t+h}S(s)x\,ds-\frac1h\int_0^tS(s)x\,ds=\frac1h\int_t^{t+h}S(s)x\,ds-\frac1h\int_0^hS(s)x\,ds.
$$
For $h\to0$ the right-hand side converges to $S(t)x-x$ by {prf:ref}`lem-integrals-continuous-functions`(1).

(3) If $x\in D(A)$ and $Ax=y$, the formula follows from (1) and {prf:ref}`lem-integrals-continuous-functions`(2). Conversely, the formula implies that $\frac1t(S(t)x-x)=\frac1t\int_0^tS(s)y\,ds$, and this converges to $y$ as $t\to0$.
:::

:::{prf:theorem} Generators are closed and densely defined
:label: thm-generator-closed-densely-defined

The generator of a strongly continuous semigroup on $X$ is closed, and its domain is dense in $X$.
:::

:::{prf:proof}
Let $A$ be the generator of $S$. For $x\in X$ the vectors $\frac1t\int_0^tS(s)x\,ds$ with $t>0$ belong to $D(A)$ by {prf:ref}`prop-generator-orbits`(2), and they converge to $x$ as $t\to0$. So $D(A)$ is dense.

Let $x_n\in D(A)$ with $x_n\to x$ and $Ax_n\to y$. By {prf:ref}`prop-generator-orbits`(3) we have $S(t)x_n-x_n=\int_0^tS(s)Ax_n\,ds$ for $t\ge0$. The norms $\|S(s)\|$ are bounded for $0\le s\le t$ ({prf:ref}`prop-semigroup-growth-bound`), so $S(s)Ax_n\to S(s)y$ uniformly for these $s$, and for $n\to\infty$ we get $S(t)x-x=\int_0^tS(s)y\,ds$. By the same proposition $x\in D(A)$ and $Ax=y$. So $A$ is closed.
:::

:::{prf:theorem} The generator determines the semigroup
:label: thm-semigroup-determined-by-generator

Let $S$ and $T$ be strongly continuous semigroups on $X$ with the generators $A$ and $B$. If $A\subseteq B$, then $S(t)=T(t)$ for all $t\ge0$, and $A=B$.
:::

:::{prf:proof}
Let $x\in D(A)$ and $t>0$. For $0\le s\le t$ let $f(s)=T(t-s)S(s)x$. Let $s$ and $s+h$ be two different points of $[0,t]$. Then
$$
\frac{f(s+h)-f(s)}h=T(t-s-h)\,\frac{S(s+h)x-S(s)x}h+\frac{T(t-s-h)-T(t-s)}h\,S(s)x.
$$
For $h\to0$ the first term converges to $T(t-s)AS(s)x$ by {prf:ref}`prop-generator-orbits`(1) and {prf:ref}`prop-semigroup-orbits-continuous`(2). The vector $S(s)x$ belongs to $D(A)\subseteq D(B)$. By {prf:ref}`prop-generator-orbits`(1) for $T$, the second term converges to $-T(t-s)BS(s)x=-T(t-s)AS(s)x$. So $f'=0$ on $[0,t]$, and $f$ is constant ({prf:ref}`thm-mean-value-inequality`(2)). Hence $T(t)x=f(0)=f(t)=S(t)x$. Since $D(A)$ is dense ({prf:ref}`thm-generator-closed-densely-defined`), it follows that $S(t)=T(t)$. So $S=T$ and $A=B$.
:::

:::{prf:proposition} Bounded generators
:label: prop-bounded-generator

Let $S$ be a strongly continuous semigroup on $X$ with the generator $A$. The following are equivalent:

- (a) $S$ is uniformly continuous;
- (b) $D(A)=X$;
- (c) there is a constant $C$ with $\|Ax\|\le C\|x\|$ for all $x\in D(A)$.

In this case $A\in B(X)$, and $S(t)=\exp(tA)$ for all $t\ge0$. Conversely, for $A\in B(X)$ the operator $A$ is the generator of the semigroup $(\exp(tA))_{t\ge0}$.
:::

:::{prf:proof}
The last sentence follows from {prf:ref}`thm-uniformly-continuous-semigroup`(1).

(a)$\Rightarrow$(b). By {prf:ref}`thm-uniformly-continuous-semigroup`(2) we have $S(t)=\exp(tB)$ with some $B\in B(X)$, and by the last sentence of the proposition the generator of $S$ is $B$. So $A=B$ and $D(A)=X$.

(b)$\Rightarrow$(c). The operator $A$ is closed ({prf:ref}`thm-generator-closed-densely-defined`). If it is defined on $X$, it is bounded by the closed graph theorem ({prf:ref}`thm-closed-graph`).

(c)$\Rightarrow$(a). Let $x\in X$. There are $x_n\in D(A)$ with $x_n\to x$, because $D(A)$ is dense. By (c) the sequence $(Ax_n)$ is a Cauchy sequence, so it converges. As $A$ is closed, $x\in D(A)$. So $D(A)=X$ and $A\in B(X)$. The semigroups $S$ and $(\exp(tA))_{t\ge0}$ have the same generator, so they are equal ({prf:ref}`thm-semigroup-determined-by-generator`), and $S$ is uniformly continuous by {prf:ref}`thm-uniformly-continuous-semigroup`(1).
:::

:::{prf:proposition} Rescaled, similar, and restricted semigroups
:label: prop-generator-constructions

Let $S$ be a strongly continuous semigroup on $X$ with the generator $A$ and the growth bound $(M,\omega)$.

1. For $c>0$ and $\lambda\in\mathbb{F}$ the operators $e^{\lambda t}S(ct)$, $t\ge0$, form a strongly continuous semigroup with the growth bound $(M,c\,\omega+\operatorname{Re}\lambda)$, and its generator is $cA+\lambda$ with the domain $D(A)$.
1. Let $V$ be a linear homeomorphism of $X$ onto a Banach space $Y$. The operators $VS(t)V^{-1}$, $t\ge0$, form a strongly continuous semigroup on $Y$. Its generator is $VAV^{-1}$ with the domain $VD(A)$.
1. Let $Y$ be a closed subspace of $X$ with $S(t)Y\subseteq Y$ for all $t\ge0$. The restrictions of the operators $S(t)$ to $Y$ form a strongly continuous semigroup on $Y$. Its generator is the restriction of $A$ to $D(A)\cap Y$, and $Ay\in Y$ for all $y\in D(A)\cap Y$.
:::

:::{prf:proof}
The semigroup properties follow from the definition, and the growth bound in (1) from $|e^{\lambda t}|=e^{t\operatorname{Re}\lambda}$.

(1) For $x\in X$ and $t>0$ we have
$$
\frac{e^{\lambda t}S(ct)x-x}t=e^{\lambda t}\,c\,\frac{S(ct)x-x}{ct}+\frac{e^{\lambda t}-1}t\,x.
$$
The last term converges to $\lambda x$ as $t\to0$. So the left-hand side converges if and only if $x\in D(A)$, and then its limit is $cAx+\lambda x$.

(2) For $y\in Y$ we have $\frac1t(VS(t)V^{-1}y-y)=V\,\frac1t(S(t)V^{-1}y-V^{-1}y)$, which converges as $t\to0$ if and only if $V^{-1}y\in D(A)$.

(3) For $y\in Y$ the quotients $\frac1t(S(t)y-y)$ belong to $Y$. Since $Y$ is closed, they converge in $Y$ if and only if they converge in $X$.
:::

:::{prf:proposition} Eigenvectors of the generator
:label: prop-generator-eigenvectors

Let $S$ be a strongly continuous semigroup on $X$ with the generator $A$, let $x\in X$, and let $\lambda\in\mathbb{F}$. Then $x\in D(A)$ and $Ax=\lambda x$ if and only if $S(t)x=e^{\lambda t}x$ for all $t\ge0$. In particular $\ker A=\{x\in X:S(t)x=x\text{ for all }t\ge0\}$.
:::

:::{prf:proof}
By {prf:ref}`prop-generator-constructions`(1) the operators $e^{-\lambda t}S(t)$ form a strongly continuous semigroup with the generator $A-\lambda$. So we may assume that $\lambda=0$. In this case the claim is {prf:ref}`prop-generator-orbits`(3) for $y=0$.
:::

(sec-generator-resolvent)=
## The resolvent

:::{prf:definition} Resolvent of a partially defined operator
:label: def-partially-defined-resolvent

Let $T$ be a partially defined operator on $X$. The *resolvent set* $\rho(T)$ is the set of the $\lambda\in\mathbb{F}$ for which $\lambda-T$ is a bijective map of $D(T)$ onto $X$ whose inverse is a bounded operator on $X$. For $\lambda\in\rho(T)$ the operator
$$
R(\lambda,T)=(\lambda-T)^{-1}\in B(X)
$$
is the *resolvent* of $T$ at $\lambda$. The *spectrum* of $T$ is $\sigma(T)=\mathbb{F}\setminus\rho(T)$.
:::

For $T\in B(X)$ this is the spectrum of {prf:ref}`def-operator-spectrum`.

:::{prf:proposition} Properties of resolvents
:label: prop-partially-defined-resolvent

Let $T$ be a partially defined operator on $X$.

1. If $\rho(T)\ne\emptyset$, then $T$ is closed. If $T$ is closed and $\lambda-T$ is a bijective map of $D(T)$ onto $X$, then $\lambda\in\rho(T)$.
1. Let $\lambda\in\rho(T)$. Then $TR(\lambda,T)=\lambda R(\lambda,T)-I$, and $R(\lambda,T)Tx=TR(\lambda,T)x$ for all $x\in D(T)$.
1. For $\lambda,\mu\in\rho(T)$ the *resolvent identity* holds:
   $$
   R(\lambda,T)-R(\mu,T)=(\mu-\lambda)\,R(\lambda,T)\,R(\mu,T).
   $$
      In particular $R(\lambda,T)$ and $R(\mu,T)$ commute.
1. Let $\lambda\in\rho(T)$ and $\mu\in\mathbb{F}$ with $|\mu-\lambda|\,\|R(\lambda,T)\|<1$. Then $\mu\in\rho(T)$, and
   $$
   R(\mu,T)=\sum_{n=0}^\infty(\lambda-\mu)^n\,R(\lambda,T)^{n+1}.
   $$
      So $\rho(T)$ is open, and the map $\lambda\mapsto R(\lambda,T)$ from $\rho(T)$ to $B(X)$ is locally the sum of a power series.
1. Let $T'$ be a partially defined operator with $T\subseteq T'$. If $\lambda\in\rho(T)$ and $\lambda-T'$ is injective, then $T=T'$.
:::

:::{prf:proof}
(1) The graph of $T$ is the image of the graph of $\lambda-T$ under the homeomorphism $(x,y)\mapsto(x,\lambda x-y)$ of $X\times X$, so $T$ is closed if and only if $\lambda-T$ is. If $\lambda-T$ is injective, it is closed if and only if its inverse is ({prf:ref}`prop-inverse-closed`). A bounded operator on $X$ is closed, and a closed operator that is defined on $X$ is bounded ({prf:ref}`thm-closed-graph`).

(2) Let $R=R(\lambda,T)$. From $(\lambda-T)R=I$ we get the first formula. For $x\in D(T)$ we have $R(\lambda-T)x=x$, so $RTx=\lambda Rx-x=TRx$.

(3) For $x\in X$ the vector $y=R(\mu,T)x$ belongs to $D(T)$, and $(\lambda-T)y=(\mu-T)y+(\lambda-\mu)y=x+(\lambda-\mu)y$. We apply $R(\lambda,T)$ and get $R(\mu,T)x=R(\lambda,T)x+(\lambda-\mu)R(\lambda,T)R(\mu,T)x$. This is the identity. If we exchange $\lambda$ and $\mu$, we see that the resolvents commute for $\lambda\ne\mu$.

(4) Let $R=R(\lambda,T)$. On $D(T)$ we have $\mu-T=(I-(\lambda-\mu)R)(\lambda-T)$. The first factor is invertible in $B(X)$ with the inverse $\sum_n(\lambda-\mu)^nR^n$ ({prf:ref}`prop-neumann-series`). So $\mu-T$ is a bijective map of $D(T)$ onto $X$ with the inverse $R\sum_n(\lambda-\mu)^nR^n$.

(5) Let $x\in D(T')$. There is a $y\in D(T)$ with $(\lambda-T)y=(\lambda-T')x$. Then $(\lambda-T')(y-x)=0$, so $x=y\in D(T)$.
:::

:::{prf:theorem} The resolvent of a generator
:label: thm-semigroup-resolvent

Let $S$ be a strongly continuous semigroup on $X$ with the generator $A$ and the growth bound $(M,\omega)$, and let $\lambda\in\mathbb{F}$ with $\operatorname{Re}\lambda>\omega$. Then $\lambda\in\rho(A)$, and for all $x\in X$ and $n\ge1$
$$
R(\lambda,A)^nx=\frac1{(n-1)!}\int_0^\infty t^{n-1}\,e^{-\lambda t}\,S(t)x\,dt\qquad\text{and}\qquad\|R(\lambda,A)^n\|\le\frac M{(\operatorname{Re}\lambda-\omega)^n}.
$$
In particular $R(\lambda,A)x=\int_0^\infty e^{-\lambda t}S(t)x\,dt$ is the Laplace transform of the orbit of $x$.
:::

:::{prf:proof}
Let $\alpha=\operatorname{Re}\lambda-\omega>0$. For $n\ge1$ the function $t\mapsto t^{n-1}e^{-\lambda t}S(t)x$ is continuous on $[0,\infty)$, and its norm is at most $M\,t^{n-1}e^{-\alpha t}\,\|x\|$. Hence it is Bochner integrable, and
$$
R_nx=\frac1{(n-1)!}\int_0^\infty t^{n-1}\,e^{-\lambda t}\,S(t)x\,dt\qquad\text{satisfies}\qquad\|R_nx\|\le\frac{M\|x\|}{(n-1)!}\int_0^\infty t^{n-1}e^{-\alpha t}\,dt=\frac{M\,\|x\|}{\alpha^n}.
$$

First let $n=1$. By {prf:ref}`prop-generator-constructions`(1) the operators $T(t)=e^{-\lambda t}S(t)$ form a strongly continuous semigroup with the generator $A-\lambda$, and $\|T(t)\|\le Me^{-\alpha t}$. Let $x\in X$. By {prf:ref}`prop-generator-orbits`(2) we have $\int_0^tT(s)x\,ds\in D(A)$ and
$$
(A-\lambda)\int_0^tT(s)x\,ds=T(t)x-x.
$$
For $t\to\infty$ the integral converges to $R_1x$, and the right-hand side converges to $-x$. As $A-\lambda$ is closed ({prf:ref}`thm-generator-closed-densely-defined`), $R_1x\in D(A)$ and $(\lambda-A)R_1x=x$. For $x\in D(A)$ {prf:ref}`prop-generator-orbits`(3) gives $T(t)x-x=\int_0^tT(s)(A-\lambda)x\,ds$, and for $t\to\infty$ we get $R_1(\lambda-A)x=x$. So $\lambda-A$ is a bijective map of $D(A)$ onto $X$ with the bounded inverse $R_1$, that is, $\lambda\in\rho(A)$ and $R(\lambda,A)=R_1$.

It remains to show that $R_1R_n=R_{n+1}$ for $n\ge1$, because then $R_n=R(\lambda,A)^n$ by induction. Let $x\in X$ and $x^*\in X^*$, and let $\varphi(t)=\langle x^*,S(t)x\rangle$. Bounded operators commute with the integral ({prf:ref}`prop-bochner-integral-properties`(1)), so
$$
\langle x^*,R_1R_nx\rangle=\int_0^\infty\!\int_0^\infty e^{-\lambda s}\,\frac{t^{n-1}}{(n-1)!}\,e^{-\lambda t}\,\varphi(s+t)\,dt\,ds=\int_0^\infty e^{-\lambda r}\,\varphi(r)\int_0^r\frac{t^{n-1}}{(n-1)!}\,dt\,dr.
$$
Here we have substituted $r=s+t$ and exchanged the integrals, which is allowed by {prf:ref}`thm-fubini`, because $|\varphi(r)|\le M\,e^{\omega r}\,\|x\|\,\|x^*\|$. The inner integral is $r^n/n!$, so the right-hand side is $\langle x^*,R_{n+1}x\rangle$. Since the functionals separate the points of $X$ ({prf:ref}`cor-norming-functionals`), this proves the claim.
:::

So the spectrum of the generator of a semigroup with the growth bound $(M,\omega)$ lies in the set of the $\lambda$ with $\operatorname{Re}\lambda\le\omega$. The estimates of the powers of the resolvent are the point from which [](#sec-generation-of-semigroups) recovers the semigroup.

(sec-generator-cores)=
## Cores and smooth orbits

:::{prf:proposition} Invariant dense subspaces are cores
:label: prop-invariant-core

Let $S$ be a strongly continuous semigroup on $X$ with the generator $A$, and let $D$ be a subspace of $D(A)$ that is dense in $X$ and satisfies $S(t)D\subseteq D$ for all $t\ge0$. Then $D$ is a core of $A$.
:::

:::{prf:proof}
Since $A$ is closed, its graph $G(A)$ is a closed subspace of $X\times X$. Let $G$ be the closure of $\{(z,Az):z\in D\}$. We have to show that $(x,Ax)\in G$ for every $x\in D(A)$.

First let $z\in D$ and $t>0$. By {prf:ref}`prop-generator-orbits`(1) the function $s\mapsto(S(s)z,AS(s)z)=(S(s)z,S(s)Az)$ from $[0,t]$ to $X\times X$ is continuous, and its values belong to $G$. So its mean over $[0,t]$ belongs to $G$ ({prf:ref}`prop-bochner-integral-properties`(3)). By {prf:ref}`prop-generator-orbits`(3) this mean is
$$
\Bigl(\frac1t\int_0^tS(s)z\,ds,\ \frac{S(t)z-z}t\Bigr).
$$
Now let $x\in D(A)$ and $t>0$. We choose $z_n\in D$ with $z_n\to x$. The norms $\|S(s)\|$ are bounded for $0\le s\le t$, so the pairs for $z_n$ converge to the pair that is formed with $x$ in the place of $z$, and this pair belongs to $G$. For $t\to0$ it converges to $(x,Ax)$. So $(x,Ax)\in G$.
:::

For $n\ge1$ the domain $D(A^n)$ of the $n$-th power of a partially defined operator $A$ on $X$ is defined by $D(A^1)=D(A)$ and $D(A^{n+1})=\{x\in D(A^n):A^nx\in D(A)\}$, with $A^{n+1}x=A(A^nx)$.

:::{prf:proposition} Smooth orbits
:label: prop-smooth-orbits

Let $S$ be a strongly continuous semigroup on $X$ with the generator $A$.

1. Let $n\ge1$. The orbit of $x\in X$ is $n$ times continuously differentiable on $[0,\infty)$ if and only if $x\in D(A^n)$. In this case its $n$-th derivative is $t\mapsto S(t)A^nx$.
1. The orbit of $x$ is infinitely differentiable if and only if $x\in\bigcap_{n\ge1}D(A^n)$, and these vectors form a dense subspace of $X$. In particular each $D(A^n)$ is dense in $X$.
:::

:::{prf:proof}
(1) If the orbit of $x$ is differentiable at $0$, then $x\in D(A)$ by definition. For $x\in D(A)$ the orbit is continuously differentiable, and its derivative is the orbit of $Ax$ ({prf:ref}`prop-generator-orbits`(1)). So the claim holds for $n=1$. Let it hold for some $n$. The orbit of $x$ is $n+1$ times continuously differentiable if and only if $x\in D(A^n)$ and the orbit of $A^nx$ is continuously differentiable, that is, if and only if $x\in D(A^n)$ and $A^nx\in D(A)$. The formula for the derivative follows too.

(2) The first claim follows from (1). For an infinitely differentiable function $\varphi\colon\mathbb{R}\to\mathbb{R}$ with compact support in $(0,\infty)$ and $x\in X$ let $x_\varphi=\int_0^\infty\varphi(s)S(s)x\,ds$. For $h>0$ we have $S(h)x_\varphi=\int_0^\infty\varphi(s-h)S(s)x\,ds$, because $\varphi$ vanishes on $(-\infty,0]$. So
$$
\frac{S(h)x_\varphi-x_\varphi}h=\int_0^\infty\frac{\varphi(s-h)-\varphi(s)}h\,S(s)x\,ds\to-\int_0^\infty\varphi'(s)\,S(s)x\,ds\qquad(h\to0),
$$
because the quotients converge uniformly to $-\varphi'$ and vanish outside a fixed bounded interval for $h\le1$. Hence $x_\varphi\in D(A)$ and $Ax_\varphi=-x_{\varphi'}$. By induction $x_\varphi\in D(A^n)$ for all $n$. If $\varphi\ge0$ vanishes outside $(0,\varepsilon)$ and $\int\varphi\,ds=1$, then $\|x_\varphi-x\|\le\sup_{0\le s\le\varepsilon}\|S(s)x-x\|$, and this converges to $0$ as $\varepsilon\to0$. So the vectors $x_\varphi$ are dense.
:::

(sec-generator-examples)=
## Examples

:::{prf:proposition} Generators of multiplications and translations
:label: prop-multiplication-translation-generators

Let $1\le p<\infty$.

1. Let $(\Omega,\mu)$ be a measure space, and let $m\colon\Omega\to\mathbb{F}$ be measurable with $\operatorname{Re}m\le\omega$ for some $\omega\in\mathbb{R}$. The generator $A$ of the semigroup $S(t)f=e^{tm}f$ on $L^p(\mu)$ is the multiplication by $m$:
   $$
   D(A)=\{f\in L^p(\mu):mf\in L^p(\mu)\},\qquad Af=mf.
   $$
1. The generator $A$ of the translation semigroup $(S(t)f)(x)=f(x+t)$ on $L^p(\mathbb{R})$ is the weak derivative:
   $$
   D(A)=W^{1,p}(\mathbb{R}),\qquad Af=f'.
   $$
      For $\mathbb{F}=\mathbb{C}$ this means that the real and the imaginary part of $f$ belong to $W^{1,p}(\mathbb{R})$.
:::

:::{prf:proof}
(1) Let $f\in D(A)$ and $g=Af$. For $N\ge1$ let $E_N=\{|m|\le N\}$. On $E_N$ the functions $\frac1t(e^{tm}-1)$ converge uniformly to $m$ as $t\to0$. So in $L^p(E_N,\mu)$ the functions $\frac1t(S(t)f-f)$ converge to $mf$, and they also converge to $g$. Hence $g=mf$ almost everywhere on $E_N$ for every $N$, that is, $mf=g\in L^p(\mu)$. Conversely, let $f\in L^p(\mu)$ with $mf\in L^p(\mu)$. For $z\in\mathbb{F}$ we have $|e^z-1|=\bigl|\int_0^1ze^{sz}\,ds\bigr|\le|z|\,e^{\max(\operatorname{Re}z,0)}$. So for $0<t\le1$ the function $\frac1t|(e^{tm}-1)f-tmf|$ is at most $(e^{|\omega|}+1)\,|mf|$. It converges pointwise to $0$ as $t\to0$, and dominated convergence shows that $\frac1t(S(t)f-f)\to mf$ in $L^p(\mu)$.

(2) It suffices to consider real functions, because $S(t)$ commutes with the formation of real and imaginary parts. Let $f\in D(A)$ and $g=Af$, and let $\varphi$ be a test function on $\mathbb{R}$. For $t>0$ we have
$$
\int_{\mathbb{R}}\frac{f(x+t)-f(x)}t\,\varphi(x)\,dx=\int_{\mathbb{R}}f(x)\,\frac{\varphi(x-t)-\varphi(x)}t\,dx.
$$
For $t\to0$ the left-hand side converges to $\int g\varphi\,dx$ by Hölder's inequality, and the right-hand side converges to $-\int f\varphi'\,dx$, because the difference quotients of $\varphi$ converge uniformly to $-\varphi'$ and vanish outside a fixed bounded interval for $t\le1$. So $g$ is the weak derivative of $f$, and $f\in W^{1,p}(\mathbb{R})$.

Conversely, let $f\in W^{1,p}(\mathbb{R})$ and $g=f'$. By {prf:ref}`thm-sobolev-one-variable`(2) we have $f(x+t)-f(x)=\int_0^tg(x+s)\,ds$ for $t\ge0$ and almost every $x$. Let $F=\int_0^tS(s)g\,ds$, an integral in $L^p(\mathbb{R})$. For every test function $\varphi$ we have, by {prf:ref}`prop-bochner-integral-properties`(1) for the functional $h\mapsto\int h\varphi\,dx$ and by {prf:ref}`thm-fubini`,
$$
\int_{\mathbb{R}}F\varphi\,dx=\int_0^t\int_{\mathbb{R}}g(x+s)\,\varphi(x)\,dx\,ds=\int_{\mathbb{R}}\bigl(f(x+t)-f(x)\bigr)\,\varphi(x)\,dx.
$$
So $F=S(t)f-f$ ({prf:ref}`lem-fundamental-lemma-calculus-variations`), and {prf:ref}`prop-generator-orbits`(3) shows that $f\in D(A)$ and $Af=g$.
:::

Since $W^{1,p}(\mathbb{R})\ne L^p(\mathbb{R})$, {prf:ref}`prop-bounded-generator` shows again that the translation semigroup is not uniformly continuous. For the semigroup in (1) and $\operatorname{Re}\lambda>\omega$ the resolvent $R(\lambda,A)$ is the multiplication by $1/(\lambda-m)$.

:::{prf:proposition} Generator of the heat semigroup
:label: prop-heat-semigroup-generator

Let $1\le p<\infty$, and let $A$ be the generator of the heat semigroup on $L^p(\mathbb{R}^n)$. For $f,g\in L^p(\mathbb{R}^n)$ we have $f\in D(A)$ and $Af=g$ if and only if
$$
\int_{\mathbb{R}^n}f\,\Delta\varphi\,dx=\int_{\mathbb{R}^n}g\,\varphi\,dx\qquad\text{for all test functions }\varphi\text{ on }\mathbb{R}^n,
$$
that is, if and only if $g$ is the Laplacian of $f$ in the sense of distributions. In particular $Af=\Delta f$ for all $f\in\mathcal{S}$.
:::

:::{prf:proof}
Let $p'$ be the conjugate exponent of $p$, and write $S(t)\varphi=h_t*\varphi$ also for $\varphi\in\mathcal{S}$. By {prf:ref}`lem-fourier-gaussian` and {prf:ref}`prop-fourier-rules`(3) the function $S(t)\varphi$ has the Fourier transform $e^{-t|\xi|^2}\,\widehat\varphi(\xi)$. So it belongs to $\mathcal{S}$, and $\Delta S(t)\varphi=S(t)\Delta\varphi$, because both have the Fourier transform $-|\xi|^2e^{-t|\xi|^2}\,\widehat\varphi$ ({prf:ref}`prop-fourier-schwartz` and {prf:ref}`thm-fourier-inversion`). If we differentiate the inversion formula for $S(s)\varphi$ with respect to $s$ under the integral, we get

$$
S(t)\varphi-\varphi=\int_0^tS(s)\Delta\varphi\,ds\qquad\text{pointwise, for }\varphi\in\mathcal{S}\text{ and }t\ge0.
$$ (eq-heat-schwartz)

For $t>0$ the norm in $L^{p'}$ of a mean $\frac1t\int_0^t\psi_s\,ds$ is at most the supremum of the norms $\|\psi_s\|_{p'}$. For $p'=\infty$ this is clear, and for $p'<\infty$ it follows from Hölder's inequality in $s$ and Tonelli's theorem. So {eq}`eq-heat-schwartz` and {prf:ref}`prop-young-convolution` give $\|S(t)\varphi-\varphi\|_{p'}\le t\,\|\Delta\varphi\|_{p'}$. As $h_t$ is even, we have $\int(S(t)f)\,\varphi\,dx=\int f\,S(t)\varphi\,dx$ for $f\in L^p(\mathbb{R}^n)$ and $\varphi\in\mathcal{S}$, by {prf:ref}`thm-fubini`.

Let $f\in D(A)$ and $Af=g$, and let $\varphi$ be a test function. Then
$$
\int_{\mathbb{R}^n}\frac{S(t)f-f}t\,\varphi\,dx=\int_{\mathbb{R}^n}f\,\frac{S(t)\varphi-\varphi}t\,dx.
$$
By {eq}`eq-heat-schwartz` the function $\frac1t(S(t)\varphi-\varphi)-\Delta\varphi$ is the mean of $S(s)\Delta\varphi-\Delta\varphi$ over $0\le s\le t$, and by the last estimate, applied to $\Delta\varphi\in\mathcal{S}$, its norm in $L^{p'}$ is at most $t\,\|\Delta^2\varphi\|_{p'}$. So for $t\to0$ we get $\int g\varphi\,dx=\int f\Delta\varphi\,dx$.

Conversely, suppose that this identity holds for all test functions $\varphi$. Both sides are continuous in $\varphi\in\mathcal{S}$, and the test functions are dense in $\mathcal{S}$ ({prf:ref}`prop-schwartz-space`), so it holds for all $\varphi\in\mathcal{S}$. Let $t\ge0$, and let $\varphi$ be a test function. By {eq}`eq-heat-schwartz` and the identity for $S(s)\varphi\in\mathcal{S}$ we have
$$
\int_{\mathbb{R}^n}(S(t)f-f)\,\varphi\,dx=\int_0^t\int_{\mathbb{R}^n}f\,\Delta S(s)\varphi\,dx\,ds=\int_0^t\int_{\mathbb{R}^n}g\,S(s)\varphi\,dx\,ds=\int_0^t\int_{\mathbb{R}^n}(S(s)g)\,\varphi\,dx\,ds.
$$
The exchange of the integrals is allowed by Hölder's inequality and {prf:ref}`thm-fubini`. The last term is $\int F\varphi\,dx$ with the integral $F=\int_0^tS(s)g\,ds$ in $L^p(\mathbb{R}^n)$ ({prf:ref}`prop-bochner-integral-properties`(1)). So $S(t)f-f=F$ ({prf:ref}`lem-fundamental-lemma-calculus-variations`), and {prf:ref}`prop-generator-orbits`(3) gives $f\in D(A)$ and $Af=g$. For $f\in\mathcal{S}$ and $g=\Delta f$ the identity holds by integration by parts.
:::

% history

Yosida's paper of 1948 proves for strongly continuous semigroups of contractions on a complex
Banach space that the generator is closed and densely defined and that the orbits of the vectors
in its domain are differentiable, and it represents the semigroup by means of the resolvent of the
generator (Theorem 1 of {cite}`Yosida1948`). Riesz and Nagy present the same facts in their
chapter on one-parameter groups and semigroups (Section 142 of {cite}`RieszNagy1990`), and they
ascribe the name “infinitesimal generator” to Hille. For groups of unitary operators the generator
occurs earlier, in Stone's theorem ({prf:ref}`thm-stone`). Miyadera's paper of 1952 contains the
estimates of the powers of the resolvent (Theorem 1 of {cite}`Miyadera1952`).

The page follows the books of Rudin (Theorems 13.35 and 13.36 of {cite}`Rudin1991`) and
Schmüdgen (Sections 2.2 and 6.3 of {cite}`Schmudgen2012`) and the lecture notes edited by Nagel
(Chapter A-I of {cite}`ArendtEtAl1986`). In the lecture notes the uniqueness of the semigroup with
a given generator is contained in a theorem on the Cauchy problem (Theorem A-II.1.1 of
{cite}`ArendtEtAl1986`), and the domain of the generator of the translation semigroup is described
by absolutely continuous functions with a derivative in $L^p$ (Section A-I.2.4 of
{cite}`ArendtEtAl1986`). The generator of the heat semigroup is introduced there as the closure of
the Laplace operator on the Schwartz space (Section A-I.2.8 of {cite}`ArendtEtAl1986`).
Schmüdgen, who works with $(T-\lambda)^{-1}$ instead of $(\lambda-T)^{-1}$, remarks that in the
second volume of the book of Reed and Simon and in Kato's book on perturbation theory the
generator has the opposite sign (Section 6.3, Remarks after Definition 6.3 and Theorem 6.11 of
{cite}`Schmudgen2012`).

% formalisation-note

The generator of a strongly continuous semigroup, its closedness and density, the derivative and the integral of orbits, the uniqueness, the resolvent as a Laplace integral with its powers, the powers of the generator, and the generators of the multiplication semigroups are formalised in Tau Ceti, in the directories `Generator`, `Resolvent`, `BoundedGenerator`, and `Multiplication` of `TauCeti/Analysis/Semigroups`. The resolvent of a partially defined operator is in `TauCeti/Topology/Algebra/Module/LinearPMap/Resolvent` and `TauCeti/Analysis/Normed/Operator/Resolvent`, and the generator of the heat semigroup in `TauCeti/Analysis/PDE/HeatKernel/Generator.lean` (all by the Tau Ceti contributors; parts are ported and adapted from the library `hille-yosida` of `mrdouglasny`). The generator is there a partially defined linear map (`LinearPMap`) over the real numbers, with the sign of {prf:ref}`def-semigroup-generator`, and complex-linear semigroups have also a complex generator. The integrals of continuous functions are in Mathlib. The criterion of {prf:ref}`prop-invariant-core` and the generator of the translation semigroup were not found in Mathlib or in Tau Ceti.
