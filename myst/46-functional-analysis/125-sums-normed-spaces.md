(sec-sums-normed-spaces)=
# Sums of families of normed spaces

A family $(E_i)_{i\in I}$ of normed spaces has a sum for every exponent $p$ with $1\leq p\leq\infty$. Its elements are the families
$x=(x_i)$ with $x_i\in E_i$ for which the norms $\|x_i\|$ form an element of $\ell^p(I)$, and the norm of $x$ is the norm of this element.
This page treats the basic theory of these sums: the comparison of different exponents, completeness, the approximation by families with
finite support, and the dual spaces.

This page contains the following statements.

* {prf:ref}`def-lp-sum`: the $\ell^p$-sums and the $c_0$-sum of a family.
* {prf:ref}`prop-lp-sum-rules`: first properties.
* {prf:ref}`prop-lp-sum-norm`: the norm, the projections, and the embeddings of the spaces $E_i$.
* {prf:ref}`prop-lp-sum-inclusions`: comparison of exponents.
* {prf:ref}`prop-lp-sum-pointwise-limits`: pointwise limits.
* {prf:ref}`thm-lp-sum-complete`: completeness.
* {prf:ref}`prop-lp-sum-finite-support`: families with finite support.
* {prf:ref}`prop-lp-sum-rearrangement`: change of the index set.
* {prf:ref}`prop-lp-sum-separable`: separability.
* {prf:ref}`thm-lp-sum-dual`: dual spaces.
* {prf:ref}`cor-lp-sum-reflexive`: reflexivity.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$.

:::{prf:definition} Sums of a family of normed spaces
:label: def-lp-sum

Let $(E_i)_{i\in I}$ be a family of normed spaces over $\mathbb{F}$. For $x=(x_i)_{i\in I}\in\prod_{i\in I}E_i$ and $0<p<\infty$ let

$$
\|x\|_p=\Bigl(\sum_{i\in I}\|x_i\|^p\Bigr)^{1/p}\in[0,\infty]\qquad\text{and}\qquad\|x\|_\infty=\sup_{i\in I}\|x_i\|\in[0,\infty].
$$

Here the sum of a family of numbers in $[0,\infty]$ is the supremum of its finite partial sums, and $\sup\emptyset=0$.

1. For $0<p\leq\infty$ the *$\ell^p$-sum* $(\bigoplus_{i\in I}E_i)_{\ell^p}$ is the set of all $x\in\prod_{i\in I}E_i$ with
   $\|x\|_p<\infty$.
1. The *$c_0$-sum* $(\bigoplus_{i\in I}E_i)_{c_0}$ is the set of all $x\in\prod_{i\in I}E_i$ such that for every $\varepsilon>0$
   the set $\{i\in I:\|x_i\|\geq\varepsilon\}$ is finite.
1. A family $x\in\prod_{i\in I}E_i$ has *finite support* if $x_i=0$ for all but finitely many $i\in I$.

If $E_i=E$ for all $i\in I$, we write $\ell^p(I,E)$ and $c_0(I,E)$ for these sets. For $E=\mathbb{F}$ they are $\ell^p(I)$ and $c_0(I)$.
:::

The $\ell^p$-sum of two spaces $X$ and $Y$ is the space $X\oplus_pY$ of {prf:ref}`prop-direct-sums-banach`. The $\ell^2$-sum of a
family of inner product spaces is its Hilbert sum ({prf:ref}`def-hilbert-sum`). The sums of sequences of finite-dimensional spaces
are used in {prf:ref}`def-lp-sums-finite-dimensional`.

:::{prf:proposition} First properties
:label: prop-lp-sum-rules

Let $(E_i)_{i\in I}$ be a family of normed spaces, let $x,y\in\prod_{i\in I}E_i$, and let $0<p\leq\infty$.

1. If $(F_i)_{i\in I}$ is a family of normed spaces and $z\in\prod_{i\in I}F_i$ satisfies $\|x_i\|\leq\|z_i\|$ for all $i\in I$, then
   $\|x\|_p\leq\|z\|_p$. In particular $\|x\|_p$ is the value of $\|\cdot\|_p$ at the family $(\|x_i\|)_{i\in I}$ of real numbers.
1. $\|x_i\|\leq\|x\|_p$ for all $i\in I$, and $\|\lambda x\|_p=|\lambda|\,\|x\|_p$ for all $\lambda\in\mathbb{F}$ with $\lambda\neq0$.
1. Let $p<\infty$ and let $C\geq0$ be a real number. Then $\|x\|_p\leq C$ if and only if $\sum_{i\in F}\|x_i\|^p\leq C^p$ for every
   finite set $F\subseteq I$.
1. If $p\leq1$, then $\|x+y\|_p^p\leq\|x\|_p^p+\|y\|_p^p$.
1. The $\ell^p$-sum is a linear subspace of $\prod_{i\in I}E_i$, and the $c_0$-sum is a linear subspace of the $\ell^\infty$-sum.
:::

:::{prf:proof}
(1), (2), and (3) follow directly from the definition. (4) Let $s,t\geq0$ with $s+t>0$, and let $u=s/(s+t)$. Since $0\leq u\leq1$ and
$p\leq1$, we have $u^p+(1-u)^p\geq u+(1-u)=1$, that is, $(s+t)^p\leq s^p+t^p$. So
$\|x_i+y_i\|^p\leq(\|x_i\|+\|y_i\|)^p\leq\|x_i\|^p+\|y_i\|^p$, and we sum over $i$.

(5) By (2) only sums $x+y$ have to be considered. The case $p=\infty$ is clear. For $p<\infty$ we have
$\|x_i+y_i\|^p\leq(2\max\{\|x_i\|,\|y_i\|\})^p\leq2^p(\|x_i\|^p+\|y_i\|^p)$, and so $\|x+y\|_p<\infty$ if $\|x\|_p$ and $\|y\|_p$ are
finite. If $x$ belongs to the $c_0$-sum, then only finitely many of the numbers $\|x_i\|$ are at least $1$, so $\|x\|_\infty<\infty$. If
$y$ also belongs to it, then so does $x+y$, because $\{i:\|x_i+y_i\|\geq\varepsilon\}$ is contained in the union of the finite sets
$\{i:\|x_i\|\geq\varepsilon/2\}$ and $\{i:\|y_i\|\geq\varepsilon/2\}$.
:::

:::{prf:proposition} The norm
:label: prop-lp-sum-norm

Let $(E_i)_{i\in I}$ be a family of normed spaces and $1\leq p\leq\infty$. Then $\|\cdot\|_p$ is a norm on the $\ell^p$-sum, and
$\|\cdot\|_\infty$ is a norm on the $c_0$-sum. Let $X$ be one of these normed spaces and let $j\in I$.

1. The projection $\pi_j\colon X\to E_j$, $\pi_j(x)=x_j$, is a bounded operator with $\|\pi_j\|\leq1$.
1. For $v\in E_j$ let $\iota_j(v)$ be the family with the $j$-th coordinate $v$ and all other coordinates $0$. The map
   $\iota_j\colon E_j\to X$ is a linear isometry, and $\pi_j\iota_j$ is the identity of $E_j$.
:::

:::{prf:proof}
By {prf:ref}`prop-lp-sum-rules` we only have to prove the triangle inequality. It is clear for $p=\infty$. Let $p<\infty$.
Minkowski's inequality ({prf:ref}`thm-lp-spaces`) for the counting measure on $I$ says that $\|a+b\|_p\leq\|a\|_p+\|b\|_p$ for
$a,b\in\ell^p(I)$. We apply it to $a=(\|x_i\|)_i$ and $b=(\|y_i\|)_i$. Since $\|x_i+y_i\|\leq a_i+b_i$, we get
$\|x+y\|_p\leq\|a+b\|_p\leq\|x\|_p+\|y\|_p$. (1) is {prf:ref}`prop-lp-sum-rules`(2), and (2) is clear.
:::

From now on the $\ell^p$-sums with $1\leq p\leq\infty$ and the $c_0$-sum carry these norms.

:::{prf:proposition} Comparison of exponents
:label: prop-lp-sum-inclusions

Let $(E_i)_{i\in I}$ be a family of normed spaces and $0<p\leq q\leq\infty$. Then $\|x\|_q\leq\|x\|_p$ for all $x\in\prod_{i\in I}E_i$. So
the $\ell^p$-sum is contained in the $\ell^q$-sum. If $p<\infty$, the $\ell^p$-sum is contained in the $c_0$-sum. The families with finite
support belong to all these sums.
:::

:::{prf:proof}
We may assume $0<\|x\|_p<\infty$ and $p<q$. By {prf:ref}`prop-lp-sum-rules`(2) we may multiply $x$ by a scalar, so that
$\|x\|_p=1$. Then $\|x_i\|\leq1$ for all $i$, which is the claim for $q=\infty$. If $q<\infty$, then $\|x_i\|^q\leq\|x_i\|^p$, and
$\sum_i\|x_i\|^q\leq\sum_i\|x_i\|^p=1$. If $p<\infty$ and $\varepsilon>0$, a finite set of indices $i$ with $\|x_i\|\geq\varepsilon$ has
at most $\varepsilon^{-p}\|x\|_p^p$ elements. So there are only finitely many such indices. The last claim is clear.
:::

:::{prf:proposition} Pointwise limits
:label: prop-lp-sum-pointwise-limits

Let $(E_i)_{i\in I}$ be a family of normed spaces, $1\leq p\leq\infty$, and $x\in\prod_{i\in I}E_i$.

1. Let $\mathcal{F}$ be a proper filter on a set $\Lambda$, and let $x^\lambda\in\prod_{i\in I}E_i$ for $\lambda\in\Lambda$ be such
   that $x^\lambda_i$ tends to $x_i$ along $\mathcal{F}$ for every $i\in I$. If $C\geq0$ is a real number and
   $\{\lambda\in\Lambda:\|x^\lambda\|_p\leq C\}\in\mathcal{F}$, then $\|x\|_p\leq C$.
1. Let $(x^n)$ be a Cauchy sequence in the $\ell^p$-sum such that $x^n_i\to x_i$ for every $i\in I$. Then $x$ belongs to the
   $\ell^p$-sum, and $\|x^n-x\|_p\to0$.
:::

:::{prf:proof}
(1) If $p=\infty$, then $\|x^\lambda_i\|\leq C$ for all $\lambda$ in a set of $\mathcal{F}$, and so $\|x_i\|\leq C$. If $p<\infty$ and
$F\subseteq I$ is finite, then $\sum_{i\in F}\|x^\lambda_i\|^p\leq C^p$ for all these $\lambda$. In the limit we get
$\sum_{i\in F}\|x_i\|^p\leq C^p$, and {prf:ref}`prop-lp-sum-rules`(3) applies.

(2) Let $\varepsilon>0$, and let $N$ be such that $\|x^m-x^n\|_p\leq\varepsilon$ for all $m,n\geq N$. For a fixed $m\geq N$ the sequence
$(x^m-x^n)_n$ tends to $x^m-x$ in every coordinate. So $\|x^m-x\|_p\leq\varepsilon$ by (1). In particular $x^m-x$ and $x=x^m-(x^m-x)$
belong to the $\ell^p$-sum.
:::

:::{prf:theorem} Completeness
:label: thm-lp-sum-complete

Let $(E_i)_{i\in I}$ be a family of normed spaces and $1\leq p\leq\infty$.

1. The $\ell^p$-sum is a Banach space if and only if every $E_i$ is a Banach space.
1. The $c_0$-sum is a closed subspace of the $\ell^\infty$-sum, and it is a Banach space if and only if every $E_i$ is a Banach space.
:::

:::{prf:proof}
Let $X$ be the $\ell^p$-sum or the $c_0$-sum. If $X$ is complete, then so is $E_j$ for every $j\in I$, because $\iota_j$ is an isometry of
$E_j$ onto the intersection of the kernels of the operators $\pi_i$ with $i\neq j$, and this is a closed subspace of $X$
({prf:ref}`prop-lp-sum-norm` and {prf:ref}`prop-complete-subspaces`).

Let all $E_i$ be complete, and let $(x^n)$ be a Cauchy sequence in the $\ell^p$-sum. By {prf:ref}`prop-lp-sum-norm`(1) every
sequence $(x^n_i)_n$ is a Cauchy sequence, so it has a limit $x_i\in E_i$. By {prf:ref}`prop-lp-sum-pointwise-limits`(2) the
sequence $(x^n)$ converges to $x=(x_i)$. This proves (1).

Let $x$ be in the closure of the $c_0$-sum in the $\ell^\infty$-sum, and let $\varepsilon>0$. There is $y$ in the $c_0$-sum with
$\|x-y\|_\infty\leq\varepsilon/2$. Then $\|x_i\|\geq\varepsilon$ implies $\|y_i\|\geq\varepsilon/2$, which holds for only finitely many
$i$. So $x$ belongs to the $c_0$-sum. Hence the $c_0$-sum is closed, and if all $E_i$ are complete, it is complete by (1) and
{prf:ref}`prop-complete-subspaces`.
:::

:::{prf:proposition} Families with finite support
:label: prop-lp-sum-finite-support

Let $(E_i)_{i\in I}$ be a family of normed spaces. For $x\in\prod_{i\in I}E_i$ and a finite set $F\subseteq I$ let
$x_F=\sum_{i\in F}\iota_i(x_i)$, with $\iota_i$ as in {prf:ref}`prop-lp-sum-norm`.

1. If $0<p<\infty$, then $\|x_F\|_p^p=\sum_{i\in F}\|x_i\|^p$. If moreover $\|x\|_p<\infty$, then
   $\|x-x_F\|_p^p=\|x\|_p^p-\sum_{i\in F}\|x_i\|^p$.
1. Let $X$ be the $\ell^p$-sum for some $p$ with $1\leq p<\infty$, or the $c_0$-sum, and let $x\in X$. The sum
   $\sum_{i\in I}\iota_i(x_i)$ converges unconditionally to $x$: for every $\varepsilon>0$ there is a finite set $F_0\subseteq I$ such that
   $\|x-x_F\|\leq\varepsilon$ for all finite sets $F$ with $F_0\subseteq F\subseteq I$.
1. For $1\leq p<\infty$ the families with finite support are dense in the $\ell^p$-sum. In the $\ell^\infty$-sum their closure is the
   $c_0$-sum.
1. Let $X$ be as in (2), let $Y$ be a normed space, and let $S,T\colon X\to Y$ be bounded operators with $S\iota_i=T\iota_i$ for all
   $i\in I$. Then $S=T$.
:::

:::{prf:proof}
(1) follows from the definition. (2) In the $\ell^p$-sum choose $F_0$ with $\sum_{i\in F_0}\|x_i\|^p\geq\|x\|_p^p-\varepsilon^p$ and apply
(1). In the $c_0$-sum let $F_0=\{i:\|x_i\|\geq\varepsilon\}$. (3) By (2) the families with finite support are dense in the $\ell^p$-sum
and in the $c_0$-sum, which contain them by {prf:ref}`prop-lp-sum-inclusions`. The $c_0$-sum is closed in the $\ell^\infty$-sum by
{prf:ref}`thm-lp-sum-complete`. (4) The operators $S$ and $T$ agree at the families with finite support, and these are dense by (3).
:::

:::{prf:proposition} Change of the index set
:label: prop-lp-sum-rearrangement

Let $(E_i)_{i\in I}$ be a family of normed spaces and $1\leq p\leq\infty$. The following statements hold for the $\ell^p$-sums. They also
hold if every $\ell^p$-sum is replaced by the $c_0$-sum.

1. If $\sigma\colon J\to I$ is a bijection, then $(x_i)_{i\in I}\mapsto(x_{\sigma(j)})_{j\in J}$ is an isometric isomorphism of the
   $\ell^p$-sum of $(E_i)_{i\in I}$ onto the $\ell^p$-sum of $(E_{\sigma(j)})_{j\in J}$.
1. Let $I$ be the union of pairwise disjoint sets $I_k$, $k\in K$, and let $X_k$ be the $\ell^p$-sum of $(E_i)_{i\in I_k}$. Then
   $x\mapsto((x_i)_{i\in I_k})_{k\in K}$ is an isometric isomorphism of the $\ell^p$-sum of $(E_i)_{i\in I}$ onto the $\ell^p$-sum of
   $(X_k)_{k\in K}$.
1. Let $J\subseteq I$. The elements $x$ of the $\ell^p$-sum of $(E_i)_{i\in I}$ with $x_i=0$ for all $i\in I\setminus J$ form a closed
   subspace $M$, and $x\mapsto(x_i)_{i\in J}$ is an isometric isomorphism of $M$ onto the $\ell^p$-sum of $(E_i)_{i\in J}$. Replacing the
   coordinates $x_i$ with $i\in I\setminus J$ by $0$ is a projection $P$ onto $M$ with $\|P\|\leq1$. For every $x$ in the $\ell^p$-sum of
   $(E_i)_{i\in I}$ the distance from $x$ to $M$ is the norm of $(x_i)_{i\in I\setminus J}$.
:::

:::{prf:proof}
(1) Sums and suprema of families of numbers in $[0,\infty]$ do not depend on an order of the index set. (2) For $p<\infty$ we have
$\sum_{i\in I}\|x_i\|^p=\sum_{k\in K}\sum_{i\in I_k}\|x_i\|^p$ for all $x\in\prod_{i\in I}E_i$, and the same holds for suprema. For the
$c_0$-sums let $\varepsilon>0$. The set $\{i\in I:\|x_i\|\geq\varepsilon\}$ is finite if and only if its intersection with every $I_k$ is
finite and is empty for all but finitely many $k$. If $(x_i)_{i\in I_k}$ belongs to the $c_0$-sum of $(E_i)_{i\in I_k}$, this intersection
is empty if and only if $\sup_{i\in I_k}\|x_i\|<\varepsilon$, because the numbers $\|x_i\|$ with $i\in I_k$ have a maximum if they are not
all $0$. So $x$ belongs to the $c_0$-sum if and only if its image belongs to the $c_0$-sum of $(X_k)_{k\in K}$.

(3) $M$ is the intersection of the kernels of the operators $\pi_i$ with $i\in I\setminus J$, so it is closed. The claim on $P$ and the
inequality $\|x-m\|\geq\|(x_i)_{i\in I\setminus J}\|$ for $m\in M$ follow from {prf:ref}`prop-lp-sum-rules`(1). For $m=Px$ there is
equality.
:::

By (2), $(X\oplus_pY)\oplus_pZ$ and $X\oplus_p(Y\oplus_pZ)$ are isometrically isomorphic for all normed spaces $X$, $Y$, and $Z$. If all
$E_i$ are Banach spaces, (3) identifies the quotient of the $\ell^p$-sum by $M$ with the $\ell^p$-sum of $(E_i)_{i\in I\setminus J}$
({prf:ref}`prop-quotient-space`).

:::{prf:proposition} Separability
:label: prop-lp-sum-separable

Let $(E_i)_{i\in I}$ be a family of normed spaces $E_i\neq0$.

1. For $1\leq p<\infty$ the $\ell^p$-sum is separable if and only if $I$ is countable and every $E_i$ is separable. The same holds for
   the $c_0$-sum.
1. The $\ell^\infty$-sum is separable if and only if $I$ is finite and every $E_i$ is separable.
:::

:::{prf:proof}
If one of the sums is separable, then so is every $E_i$, as its image under the continuous map $\pi_i$. Let $u_i\in E_i$ with $\|u_i\|=1$
for $i\in I$. We use that a subset of a separable metric space is separable ({prf:ref}`thm-dual-separable`). So a separable metric
space has no uncountable subset whose points have pairwise distance at least $1$.

(1) For $i\neq j$ the distance between $\iota_i(u_i)$ and $\iota_j(u_j)$ is at least $1$ by {prf:ref}`prop-lp-sum-rules`(2). So $I$
is countable if the sum is separable. Conversely let $I$ be countable, and let $D_i$ be a countable dense subset of $E_i$ with $0\in D_i$.
The families with finite support and with coordinates $x_i\in D_i$ form a countable set. Its closure contains all families with finite
support, so it is the whole sum by {prf:ref}`prop-lp-sum-finite-support`(3).

(2) If $I$ is finite, the $\ell^\infty$-sum is the $c_0$-sum, and (1) applies. If $I$ is infinite, then for every $A\subseteq I$ let $x^A$
be the family with $x^A_i=u_i$ for $i\in A$ and $x^A_i=0$ for $i\in I\setminus A$. Different sets give points with distance $1$, and $I$
has uncountably many subsets. So the $\ell^\infty$-sum is not separable.
:::

:::{prf:theorem} Dual spaces
:label: thm-lp-sum-dual

Let $(E_i)_{i\in I}$ be a family of normed spaces, $1\leq p<\infty$, and $1/p+1/q=1$, with $q=\infty$ if $p=1$. Let $X$ be the
$\ell^p$-sum of $(E_i)_{i\in I}$, and let $Y$ be the $\ell^q$-sum of the dual spaces $(E_i^*)_{i\in I}$. For $f\in Y$ and $x\in X$ the sum

$$
\Phi(f)(x)=\sum_{i\in I}f_i(x_i)
$$

converges absolutely, and $\Phi$ is an isometric isomorphism of $Y$ onto $X^*$. The same formula defines an isometric isomorphism of the
$\ell^1$-sum of $(E_i^*)_{i\in I}$ onto the dual of the $c_0$-sum of $(E_i)_{i\in I}$.
:::

:::{prf:proof}
In the second case let $X$ be the $c_0$-sum and $q=1$. By Hölder's inequality ({prf:ref}`thm-lp-spaces`) for the counting measure on
$I$ we have

$$
\sum_{i\in I}|f_i(x_i)|\leq\sum_{i\in I}\|f_i\|\,\|x_i\|\leq\|f\|_q\|x\|.
$$

So the sum converges absolutely, and $\Phi$ is a linear map from $Y$ to $X^*$ with $\|\Phi(f)\|\leq\|f\|_q$.

Conversely let $\varphi\in X^*$, and let $f_i=\varphi\circ\iota_i\in E_i^*$. We show that $f=(f_i)$ belongs to $Y$ and that
$\|f\|_q\leq\|\varphi\|$. For $p=1$ this holds because $|f_i(v)|\leq\|\varphi\|\,\|\iota_i(v)\|=\|\varphi\|\,\|v\|$ for all $v\in E_i$. In
the other cases let $F\subseteq I$ be finite and $0<t<1$. For $i\in F$ choose $u_i\in E_i$ with $\|u_i\|\leq1$ such that $f_i(u_i)$ is
real and $f_i(u_i)\geq t\|f_i\|$. If $X$ is the $c_0$-sum, let $x=\sum_{i\in F}\iota_i(u_i)$. Then $\|x\|\leq1$ and
$t\sum_{i\in F}\|f_i\|\leq\varphi(x)\leq\|\varphi\|$. If $1<p<\infty$, let $s=\sum_{i\in F}\|f_i\|^q$ and
$x=\sum_{i\in F}\|f_i\|^{q-1}\iota_i(u_i)$. Since $(q-1)p=q$, we have $\|x\|^p\leq s$, and

$$
ts\leq\sum_{i\in F}\|f_i\|^{q-1}f_i(u_i)=\varphi(x)\leq\|\varphi\|\,s^{1/p}.
$$

So $ts^{1/q}\leq\|\varphi\|$. In both cases $t$ and $F$ are arbitrary, and the claim follows from {prf:ref}`prop-lp-sum-rules`(3).

The functionals $\Phi(f)$ and $\varphi$ agree at $\iota_i(v)$ for all $i\in I$ and $v\in E_i$. So they are equal by
{prf:ref}`prop-lp-sum-finite-support`(4). Hence $\Phi$ is surjective. For $f\in Y$ the family that belongs to $\varphi=\Phi(f)$ is
$f$, so $\|f\|_q\leq\|\Phi(f)\|$, and $\Phi$ is isometric.
:::

:::{prf:corollary} Reflexivity
:label: cor-lp-sum-reflexive

Let $(E_i)_{i\in I}$ be a family of Banach spaces and $1<p<\infty$. The $\ell^p$-sum is reflexive if and only if every $E_i$ is reflexive.
:::

:::{prf:proof}
Let $X$ be the $\ell^p$-sum. Every $E_i$ is isometrically isomorphic to a closed subspace of $X$ by {prf:ref}`prop-lp-sum-norm`, so
it is reflexive if $X$ is ({prf:ref}`prop-reflexive-permanence`).

Let all $E_i$ be reflexive, let $1/p+1/q=1$, and let $\Phi$ be the isomorphism of the $\ell^q$-sum $Y$ of $(E_i^*)$ onto $X^*$ in
{prf:ref}`thm-lp-sum-dual`. Let $\xi\in X^{**}$. The theorem for the family $(E_i^*)$ and the exponent $q$ describes the functional
$\xi\circ\Phi$ on $Y$: there are $z_i\in E_i^{**}$ with $\sum_i\|z_i\|^p<\infty$ and $\xi(\Phi(f))=\sum_iz_i(f_i)$ for all $f\in Y$. Since
$E_i$ is reflexive, there is $x_i\in E_i$ with $z_i(g)=g(x_i)$ for all $g\in E_i^*$, and $\|x_i\|=\|z_i\|$ ({prf:ref}`def-bidual`).
So $x=(x_i)$ belongs to $X$, and $\xi(\Phi(f))=\sum_if_i(x_i)=\Phi(f)(x)$ for all $f\in Y$. As $\Phi$ is surjective, $\xi$ is the image of
$x$ in $X^{**}$.
:::

The dual of the $\ell^\infty$-sum is in general larger than the $\ell^1$-sum of the dual spaces. This is already the case for
$\ell^\infty$. By the Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`) the functional $(x_n)\mapsto\lim_nx_n$ on the space of convergent
sequences has a continuous extension $f$ to $\ell^\infty$. It is not zero, but it is zero on every sequence with only one coordinate
different from $0$. So no $y\in\ell^1$ satisfies $f(x)=\sum_ny_nx_n$ for all $x\in\ell^\infty$.

% history

In the book of 1932 Banach studied the product of two Banach spaces, with the norms $(\|x\|^p+\|y\|^p)^{1/p}$ and $\max\{\|x\|,\|y\|\}$ as
examples, and in the same way products of finitely many spaces (Chapter XI, §7, pp. 181–182 of {cite}`Banach1932`). For these norms the book
describes the dual of a finite product, up to isometry, as the product of the dual spaces with the norm of the conjugate exponent
(p. 192 of {cite}`Banach1932`). The remarks at the end of the book define products of a sequence of spaces: those with $\|x_n\|\to0$ and the
maximum of the norms, and in an analogous way those that belong to $\ell^\infty$ and $\ell^p$, $p\geq1$ (p. 243 of {cite}`Banach1932`).

Day proved in 1941 that there are reflexive spaces that are not isomorphic to uniformly convex spaces {cite:p}`Day1941`. Köthe gives as an
example the $\ell^p$-sum, for $p>1$, of the spaces $\mathbb{F}^n$, $n\geq1$, with the maximum norm (§26, no. 9, (1) of {cite}`Koethe1969`).

The definitions follow Conway (Section III.4 of {cite}`Conway1990`), where the $\ell^p$-sums over an arbitrary index set and the $c_0$-sum of a sequence are defined and the proofs of
{prf:ref}`thm-lp-sum-complete` and {prf:ref}`prop-lp-sum-separable` are exercises. Köthe treats sequences of Banach spaces
(§26, no. 8 of {cite}`Koethe1969`). The proof of {prf:ref}`thm-lp-sum-dual` is a variant of the proof given there.

% formalisation-note

The sums are formalised in `Mathlib/Analysis/Normed/Lp/lpSpace.lean` by Heather Macbeth and Jireh Loreaux. There the $\ell^p$-sum
of a family $E$ is `lp E p`, and the exponent may be any element of $[0,\infty]$. For $p=0$ the space consists of the families with
finite support, and the norm is replaced by the number of non-zero coordinates. In Mathlib a family of real numbers that is not summable
has the sum $0$, so the condition $\|x\|_p<\infty$ is stated there separately. The norms of
the inclusions, the $c_0$-sum, separability, and the dual space of $\ell^p(I)$ are linked to
Tau Ceti, to the files `Basic.lean`, `VanishingAtInfinity.lean`, `Reindex.lean`, and
`Dual.lean` of the directory `TauCeti/Analysis/Normed/Lp`.
