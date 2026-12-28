(sec-contracting-maps)=
# Contractions and Banach's fixed-point theorem

A contraction of a metric space is a map from the space to itself that is Lipschitz with a constant smaller than $1$ ({prf:ref}`def-contracting-map`). Banach's theorem says that a contraction of a nonempty complete metric space has exactly one fixed point, and that
its iterates converge to this point from every starting point, with explicit estimates of the error ({prf:ref}`thm-banach-fixed-point`). The fixed point depends continuously on the contraction ({prf:ref}`prop-fixed-point-dependence`).

Fixed points and periodic points of maps of sets are treated in [](#sec-periodic-points). Fixed points of continuous maps on compact convex sets are not treated here.

:::{prf:definition} Contraction
:label: def-contracting-map

Let $X$ be a metric space and $0\le K<1$. A map $f\colon X\to X$ is a *contraction* with constant $K$ if it is $K$-Lipschitz, that is, if $d(f(x),f(y))\le K\,d(x,y)$ for all $x,y\in X$. A point $x\in X$ with $f(x)=x$ is a fixed point of $f$ ({prf:ref}`def-periodic-point`).
:::

:::{prf:proposition} Inequalities for contractions
:label: prop-contraction-inequalities

Let $X$ be a metric space and $f\colon X\to X$ a contraction with constant $K$.

1. For all $x,y\in X$ we have
   $$
   d(x,y)\le\frac{d(x,f(x))+d(y,f(y))}{1-K}.
   $$
1. If $y$ is a fixed point of $f$, then $d(x,y)\le\frac{d(x,f(x))}{1-K}$ for all $x\in X$. The map $f$ has at most one fixed point.
1. Let $g\colon X\to X$ be a map and $C$ a real number with $d(f(z),g(z))\le C$ for all $z\in X$. If $x$ is a fixed point of $f$ and $y$ is a fixed point of $g$, then $d(x,y)\le\frac{C}{1-K}$.

:::

:::{prf:proof}
(1) The triangle inequality gives $d(x,y)\le d(x,f(x))+d(f(x),f(y))+d(f(y),y)$, and the second term is at most $K\,d(x,y)$. So $(1-K)\,d(x,y)\le d(x,f(x))+d(y,f(y))$, and $1-K>0$.

(2) The first claim is (1) with $d(y,f(y))=0$. If $x$ is also a fixed point, then $d(x,y)\le0$.

(3) By (2) we have $d(y,x)\le\frac{d(y,f(y))}{1-K}=\frac{d(g(y),f(y))}{1-K}\le\frac{C}{1-K}$.
:::

:::{prf:theorem} Banach's fixed-point theorem
:label: thm-banach-fixed-point

Let $X$ be a nonempty complete metric space and $f\colon X\to X$ a contraction with constant $K$. Then $f$ has exactly one fixed point $p$. For every $x\in X$ the sequence $(f^n(x))$
converges to $p$, and for every $n\in\mathbb{N}$
$$
d(f^n(x),p)\le\frac{K^n}{1-K}\,d(x,f(x))\quad\text{and}\quad d(f^n(x),p)\le\frac{1}{1-K}\,d(f^n(x),f^{n+1}(x)).
$$
:::

:::{prf:proof}
Let $x\in X$ and $x_n=f^n(x)$. By {prf:ref}`prop-lipschitz-maps`(2) the map $f^n$ is $K^n$-Lipschitz, so $d(x_n,x_{n+1})=d(f^n(x),f^n(f(x)))\le K^n\,d(x,f(x))$. The sum of these numbers is finite, so $(x_n)$ is a Cauchy sequence
({prf:ref}`prop-cauchy-sequences`(4)). It converges to a point $p\in X$, because $X$ is complete. As $f$ is continuous ({prf:ref}`prop-lipschitz-maps`(1)) and metric spaces are Hausdorff ({prf:ref}`thm-metric-perfectly-normal`), the limit $p$ of the sequence
$(f^n(x))$ is a fixed point of $f$ ({prf:ref}`prop-fixed-points`(5)). By {prf:ref}`prop-contraction-inequalities`(2) there is no other fixed point, so $p$ does not depend on $x$, and $d(x_n,p)\le\frac{1}{1-K}\,d(x_n,x_{n+1})$. This is the second
estimate, and it implies the first one.
:::

:::{prf:corollary} Maps with a contracting iterate
:label: cor-contracting-iterate

Let $X$ be a nonempty complete metric space, $f\colon X\to X$ a map, and $m\ge1$ a number such that $f^m$ is a contraction. The fixed point of $f^m$ is the only fixed point of $f$.
:::

:::{prf:proof}
Let $p$ be the fixed point of $f^m$ ({prf:ref}`thm-banach-fixed-point`). Then $f^m(f(p))=f(f^m(p))=f(p)$, so $f(p)$ is a fixed point of $f^m$, and $f(p)=p$. Every fixed point of $f$ is a fixed point of $f^m$, and so it is equal to $p$.
:::

:::{prf:proposition} Dependence of the fixed point on the map
:label: prop-fixed-point-dependence

Let $X$ be a nonempty complete metric space and $0\le K<1$. For a contraction $f\colon X\to X$ let $p_f$ be its fixed point.

1. If $f,g\colon X\to X$ are contractions with constant $K$ and $d(f(z),g(z))\le C$ for all $z\in X$, then $d(p_f,p_g)\le\frac{C}{1-K}$.
1. If $f\colon X\to X$ is a contraction with constant $K$ and $g\colon X\to X$ is a contraction, then $d(p_f,p_g)\le\frac{1}{1-K}\,d(f(p_g),g(p_g))$.

:::

:::{prf:proof}
(1) is {prf:ref}`prop-contraction-inequalities`(3). For (2) apply {prf:ref}`prop-contraction-inequalities`(2) to $f$, its fixed point $p_f$ and the point $p_g=g(p_g)$.
:::

:::{prf:proposition} Invariant complete sets and extended metrics
:label: prop-extended-fixed-point

Let $d$ be an extended metric on a set $X$, let $A\subseteq X$ be a set, and $f\colon X\to X$ a map with $f(A)\subseteq A$ and $d(f(x),f(y))\le K\,d(x,y)$ for all $x,y\in A$, where $0\le K<1$. Suppose that every Cauchy sequence in $A$ converges to a point of $A$. Let
$x\in A$ be a point with $d(x,f(x))<\infty$. Then there is exactly one fixed point $p\in A$ of $f$ with $d(x,p)<\infty$. The sequence $(f^n(x))$ converges to $p$, and $d(f^n(x),p)\le\frac{K^n}{1-K}\,d(x,f(x))$ for every $n\in\mathbb{N}$.

In particular, if $X$ is a metric space, $A\subseteq X$ is a nonempty complete set with $f(A)\subseteq A$, and $f|_A$ is a contraction, then $f$ has exactly one fixed point in $A$.
:::

:::{prf:proof}
Let $A_x=\{y\in A:d(x,y)<\infty\}$. By {prf:ref}`prop-extended-pseudometrics`(2) the restriction of $d$ to $A_x$ is a metric, and $A_x$ is the intersection of $A$ with a closed set of $X$, so $A_x$ is complete. For $y\in A_x$ we have
$d(x,f(y))\le d(x,f(x))+K\,d(x,y)<\infty$. So $f(A_x)\subseteq A_x$, and we can apply {prf:ref}`thm-banach-fixed-point` to the restriction of $f$ to $A_x$. For a metric space $X$ we have $A_x=A$ for every $x\in A$.
:::

:::{prf:example}
:label: ex-contractions

1. Let $X=[1,2]$ and $f(x)=\frac x2+\frac1x$. Then $f(x)-f(y)=(x-y)\bigl(\frac12-\frac{1}{xy}\bigr)$, and $-\frac12\le\frac12-\frac{1}{xy}\le\frac14$ because $1\le xy\le4$. So $f$ is $\frac12$-Lipschitz. As $f(x)^2-2=\bigl(\frac x2-\frac1x\bigr)^2$ and
   $\bigl|\frac x2-\frac1x\bigr|\le\frac12$ for $x\in[1,2]$, we have $2\le f(x)^2\le\frac94$, and $f$ maps $X$ to itself. The fixed point of $f$ is $\sqrt2$, because $\frac x2=\frac1x$ holds only for $x=\sqrt2$. The iterates of $f$ that start at $1$ are rational numbers which
   converge to $\sqrt2$.
1. The space $X$ must be complete. The map $x\mapsto\frac x2$ from $(0,1]$ to itself is a contraction, and it has no fixed point.
1. It is not enough that $d(f(x),f(y))<d(x,y)$ for all $x\ne y$. The map $f(x)=x+\frac1x$ from $[1,\infty)$ to itself satisfies $f(x)-f(y)=(x-y)\bigl(1-\frac{1}{xy}\bigr)$, and it has no fixed point.
1. Let $X$ be a nonempty complete metric space, $T$ a topological space, and $(f_t)_{t\in T}$ a family of contractions of $X$ with a common constant $K<1$ such that the map $t\mapsto f_t(x)$ is continuous for every $x\in X$. Then the fixed point $p_t$ of $f_t$ depends
   continuously on $t$. For {prf:ref}`prop-fixed-point-dependence`(2) gives $d(p_t,p_s)\le\frac{1}{1-K}\,d(f_t(p_s),f_s(p_s))$, and the right-hand side tends to $0$ for $t\to s$.

:::

The map in (1) is Newton's map of the polynomial $X^2-2$ ({prf:ref}`def-newton-map`).

% history

Banach proved in the thesis of 1920, published in 1922, that a contraction of a complete normed
space has a fixed point (Chapter II, §2, Théorème 6, p. 160 of {cite}`Banach1922`). The proof is
the one given here: the iterates converge to a fixed point from every starting point. That the
fixed point is unique, and the estimates of {prf:ref}`thm-banach-fixed-point`, are not stated
there. The method is older. For
square roots the iteration of {prf:ref}`ex-contractions`(1) was described by Heron of Alexandria
in the first century (Section 5 of {cite}`BufetovZavolokin2025`), and in 1890 Picard developed
the method of successive approximations for partial differential equations {cite:p}`Picard1890`, and in the same memoir he applied it to ordinary ones (Chapter V, pp. 197–200 of {cite}`Picard1890`). Caccioppoli stated the theorem in 1930 for complete
metric spaces of functions, as the principle that underlies the proofs by successive
approximation {cite:p}`Caccioppoli1930`; the theorem is therefore also called after Banach and
Caccioppoli.

Engelking gives the theorem for metric spaces as an exercise, with a reference to Banach
(Exercise 4.3.J of {cite}`Engelking1989`), and Benyamini and Lindenstrauss prove it as Theorem
3.2 of {cite}`BenyaminiLindenstrauss2000`. The estimates, the version for extended metrics in
{prf:ref}`prop-extended-fixed-point`, and the statement on iterates are arranged as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the file `Contracting.lean` of the folder `Topology/MetricSpace`, by Rohan Mitta, Kevin Buzzard, Alistair Tucker, Johannes Hölzl, and Yury Kudryashov. Mathlib states them for extended metrics, as in {prf:ref}`prop-extended-fixed-point`, and then for metric spaces.
