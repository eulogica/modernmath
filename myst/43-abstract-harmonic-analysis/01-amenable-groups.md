(sec-amenable-groups)=
# Invariant means and amenable groups

A mean on a group assigns to every bounded real function on the group an average value. A group is amenable if it has a mean whose value does not change when a function is translated. For example, all finite groups and all abelian groups are amenable, but a free group with two generators is not.

This page contains

- means on a set and their description as finitely additive probability measures ({prf:ref}`prop-means`);
- amenable groups, and the existence of means that are invariant on both sides ({prf:ref}`prop-two-sided-mean`);
- the characterisations by almost invariant finite sets and by almost invariant functions ({prf:ref}`thm-amenable-folner`);
- Følner sequences for the action of a group on a space with an invariant measure ({prf:ref}`def-folner-sequence-invariant-measure`), and the finitely additive measures that they give ({prf:ref}`prop-folner-sequences-invariant-means`);
- the constructions that preserve amenability ({prf:ref}`thm-amenable-permanence`) and the examples that follow from them;
- the averages of functions with values in a dual space and the projection onto the invariant functionals ({prf:ref}`prop-invariant-functionals-projection`).

Groups are discrete on this page: no topology is considered. For a non-empty set $X$ we write $\ell^\infty(X)$ for the Banach space of all bounded functions $f\colon X\to\mathbb{R}$ with the norm $\|f\|_\infty=\sup_{x\in X}|f(x)|$, and $1_A$ for the characteristic function of a subset $A\subseteq X$. If a group $G$ acts on $X$, it acts on functions by $(gf)(x)=f(g^{-1}x)$. We have $g1_A=1_{gA}$. The group $G$ acts on itself by multiplication from the left.

## Means

:::{prf:definition} Mean
:label: def-mean

Let $X$ be a non-empty set. A *mean* on $X$ is a linear map $m\colon\ell^\infty(X)\to\mathbb{R}$ with $m(1_X)=1$ and $m(f)\ge0$ for every $f\ge0$.
:::

For example, a point $x\in X$ gives the mean $f\mapsto f(x)$, and a finite non-empty set $F\subseteq X$ gives the mean

$$
m_F(f)=\frac1{|F|}\sum_{x\in F}f(x).
$$

:::{prf:proposition} Properties of means
:label: prop-means

Let $X$ be a non-empty set.

1. A linear map $m\colon\ell^\infty(X)\to\mathbb{R}$ is a mean if and only if $\inf f\le m(f)\le\sup f$ for all $f\in\ell^\infty(X)$. Every mean is a bounded functional with $\|m\|=1$.
1. For a mean $m$ let $\mu_m(A)=m(1_A)$ for $A\subseteq X$. The map $m\mapsto\mu_m$ is a bijection from the set of the means on $X$ onto the set of the finitely additive probability measures on $X$ ({prf:ref}`def-amenable-group`).
1. The set of the means on $X$ is a convex and weak* compact subset of $\ell^\infty(X)^*$.

:::

:::{prf:proof}
(1) Let $m$ be a mean. Since $f-(\inf f)1_X\ge0$ and $(\sup f)1_X-f\ge0$, the inequalities hold. They imply $|m(f)|\le\|f\|_\infty$, and $m(1_X)=1$. Conversely, the inequalities give $m(1_X)=1$ and $m(f)\ge0$ for $f\ge0$.

(2) Clearly $\mu_m$ is a finitely additive probability measure. Let $\mu$ be such a measure. On the space $E$ of the functions with finitely many values we define $m_0(f)=\sum_{t\in f(X)}t\,\mu(f^{-1}(t))$. If $X$ is the disjoint union of finitely many sets $A_i$ and $f=\sum_it_i1_{A_i}$, then $m_0(f)=\sum_it_i\mu(A_i)$ because $\mu$ is additive. For two functions in $E$ there is one partition of $X$ on whose members both are constant, so $m_0$ is linear. We have $|m_0(f)|\le\|f\|_\infty$, and $m_0(f)\ge0$ for $f\ge0$. The space $E$ is dense in $\ell^\infty(X)$, since every bounded function can be approximated uniformly by rounding its values. So $m_0$ extends uniquely to a bounded functional $m$. A function $f\ge0$ is a limit of functions $f_n\ge0$ in $E$, and hence $m(f)\ge0$. So there is exactly one mean $m$ with $\mu_m=\mu$.

(3) The conditions $m(1_X)=1$ and $m(f)\ge0$ for $f\ge0$ define a convex and weak* closed subset of the unit ball, which is weak* compact by {prf:ref}`thm-banach-alaoglu`.
:::

## Invariant means

:::{prf:definition} Invariant means and amenable groups
:label: def-amenable-discrete-group

Let $G$ be a group that acts on a non-empty set $X$. A mean $m$ on $X$ is *invariant* if $m(gf)=m(f)$ for all $g\in G$ and $f\in\ell^\infty(X)$. The group $G$ is *amenable* if there is an invariant mean on $G$ for the action by multiplication from the left.
:::

By {prf:ref}`prop-means`(2) a mean $m$ is invariant if and only if $\mu_m(gA)=\mu_m(A)$ for all $g\in G$ and $A\subseteq X$. In fact $\mu_m(gA)=m(g1_A)$, and a mean is determined by its values on characteristic functions. So a group is amenable if and only if there is a finitely additive probability measure on $G$ that is invariant under multiplication from the left. For countable groups this is {prf:ref}`def-amenable-group`.

:::{prf:proposition} Means that are invariant on both sides
:label: prop-two-sided-mean

Let $G$ be an amenable group.

1. There is a mean $m$ on $G$ with $m(f)=m(x\mapsto f(gxh))$ for all $g,h\in G$ and $f\in\ell^\infty(G)$.
1. If $G$ acts on a non-empty set $X$, there is an invariant mean on $X$.

:::

:::{prf:proof}
Let $m_1$ be an invariant mean on $G$.

(1) The formula $m_2(f)=m_1(x\mapsto f(x^{-1}))$ defines a mean on $G$. Since $f(x^{-1}h)=f((h^{-1}x)^{-1})$, we have $m_2(x\mapsto f(xh))=m_2(f)$ for all $h\in G$. For $f\in\ell^\infty(G)$ let $F_f(x)=m_2(y\mapsto f(xy))$. The function $F_f$ is bounded, and $m(f)=m_1(F_f)$ defines a mean. If $f'(x)=f(gx)$, then $F_{f'}(x)=F_f(gx)$, and hence $m(f')=m(f)$. If $f'(x)=f(xh)$, then $F_{f'}(x)=m_2(y\mapsto f(xyh))=F_f(x)$, and again $m(f')=m(f)$.

(2) Let $x_0\in X$, and let $m(f)=m_1(y\mapsto f(yx_0))$ for $f\in\ell^\infty(X)$. This is a mean on $X$, and it is invariant, because $(gf)(yx_0)=f(g^{-1}yx_0)$.
:::

:::{prf:proposition} Invariant functionals
:label: prop-invariant-functional-amenable

A group $G$ is amenable if and only if there is a bounded linear functional $\varphi\ne0$ on $\ell^\infty(G)$ with $\varphi(gf)=\varphi(f)$ for all $g\in G$ and $f\in\ell^\infty(G)$.
:::

:::{prf:proof}
An invariant mean is such a functional. Conversely let $\varphi$ be given. For $A\subseteq G$ let $\mu(A)$ be the supremum of the sums $\sum_{i=1}^n|\varphi(1_{A_i})|$ over all partitions of $A$ into finitely many sets $A_1,\dots,A_n$. If $\epsilon_i=\pm1$ is the sign of $\varphi(1_{A_i})$, this sum is $\varphi(\sum_i\epsilon_i1_{A_i})\le\|\varphi\|$. So $\mu(A)$ is finite. A refinement of a partition does not decrease the sum. Let $A$ and $B$ be disjoint sets. In the definition of $\mu(A\cup B)$ it is therefore enough to consider partitions whose members are contained in $A$ or in $B$. So $\mu(A\cup B)=\mu(A)+\mu(B)$. Since $\varphi(1_{gA})=\varphi(1_A)$, we have $\mu(gA)=\mu(A)$ for all $g\in G$. The functions with finitely many values are dense in $\ell^\infty(G)$, so there is a set $A$ with $\varphi(1_A)\ne0$, and $\mu(G)\ge\mu(A)>0$. Hence $\mu/\mu(G)$ is an invariant finitely additive probability measure, and $G$ is amenable by {prf:ref}`prop-means`(2).
:::

## Almost invariant sets and functions

For a finitely supported function $p\colon G\to\mathbb{R}$ let $\|p\|_1=\sum_{x\in G}|p(x)|$. For finite sets $E$ and $F$ we write $E\mathbin{\triangle}F$ for the symmetric difference.

:::{prf:theorem} Almost invariant sets and functions
:label: thm-amenable-folner

For a group $G$ the following conditions are equivalent.

- (a) The group $G$ is amenable.
- (b) For every finite set $S\subseteq G$ and every $\varepsilon>0$ there is a function $p\colon G\to[0,\infty)$ with finite support, $\|p\|_1=1$, and $\|sp-p\|_1<\varepsilon$ for all $s\in S$.
- (c) For every finite set $S\subseteq G$ and every $\varepsilon>0$ there is a finite non-empty set $F\subseteq G$ with $|sF\mathbin{\triangle}F|<\varepsilon|F|$ for all $s\in S$.

:::

:::{prf:proof}
(a)$\Rightarrow$(b) Let $m$ be an invariant mean on $G$. Suppose that (b) fails for $S$ and $\varepsilon$. Let $E$ be the direct sum of copies of $\ell^1(G)$ indexed by $S$, with the norm $\max_s\|u_s\|_1$, and let $P$ be the convex set of the functions $p\ge0$ on $G$ with finite support and $\|p\|_1=1$. The set $\{(sp-p)_{s\in S}:p\in P\}$ is convex, and all its elements have norm at least $\varepsilon$. By {prf:ref}`thm-separation`(2), applied to its closure and $\{0\}$, there are a bounded functional $\Phi$ on $E$ and $\delta>0$ with $\Phi((sp-p)_s)\ge\delta$ for all $p\in P$. For $x\in G$ let $\delta_x=1_{\{x\}}$, and let $\varphi_s(x)$ be the value of $\Phi$ at the element of $E$ with $\delta_x$ in the summand of $s$ and $0$ in the others. The functions $\varphi_s$ are bounded. Since $s\delta_x=\delta_{sx}$, taking $p=\delta_x$ gives

$$
\sum_{s\in S}\bigl(\varphi_s(sx)-\varphi_s(x)\bigr)\ge\delta\qquad\text{for all }x\in G.
$$

We apply $m$ to the function of $x$ on the left. Since $m$ is invariant, we obtain $0\ge\delta$, a contradiction.

(b)$\Rightarrow$(c) Let $S$ and $\varepsilon$ be given, where we can assume that $S$ is not empty. Choose $p$ as in (b) for $\varepsilon/|S|$. For $t\ge0$ let $F_t=\{x\in G:p(x)>t\}$. These sets are finite, $F_t=\varnothing$ for large $t$, and $sF_t=\{x:(sp)(x)>t\}$. We have $a=\int_0^\infty1_{\{a>t\}}\,dt$ and $|a-b|=\int_0^\infty|1_{\{a>t\}}-1_{\{b>t\}}|\,dt$ for all $a,b\ge0$. Taking the sum over $x\in G$ we get

$$
\int_0^\infty\sum_{s\in S}|sF_t\mathbin{\triangle}F_t|\,dt=\sum_{s\in S}\|sp-p\|_1<\varepsilon\|p\|_1=\int_0^\infty\varepsilon|F_t|\,dt.
$$

So there is a $t$ with $\sum_s|sF_t\mathbin{\triangle}F_t|<\varepsilon|F_t|$. Then $F_t$ is not empty, and it has the property in (c).

(c)$\Rightarrow$(a) For a finite set $S\subseteq G$ and $\varepsilon>0$ let $K_{S,\varepsilon}$ be the set of the means $m$ on $G$ with $|m(sf)-m(f)|\le\varepsilon\|f\|_\infty$ for all $s\in S$ and $f\in\ell^\infty(G)$. This is a weak* closed subset of the set of all means. If $F$ is as in (c), then

$$
\begin{aligned}
|m_F(sf)-m_F(f)|&=\frac1{|F|}\Bigl|\sum_{x\in s^{-1}F}f(x)-\sum_{x\in F}f(x)\Bigr|\\
&\le\frac{|s^{-1}F\mathbin{\triangle}F|}{|F|}\|f\|_\infty=\frac{|sF\mathbin{\triangle}F|}{|F|}\|f\|_\infty,
\end{aligned}
$$

so $m_F\in K_{S,\varepsilon}$. Finitely many sets $K_{S_i,\varepsilon_i}$ contain $K_{S,\varepsilon}$ for $S=\bigcup_iS_i$ and $\varepsilon=\min_i\varepsilon_i$, so their intersection is not empty. Since the set of the means is weak* compact by {prf:ref}`prop-means`(3), there is a mean in the intersection of all sets $K_{S,\varepsilon}$. It is invariant.
:::

The condition (c) is the *Følner condition*, and (b) is the *Reiter condition*. For countable groups they are equivalent to the conditions of {prf:ref}`def-folner`, because all these conditions are equivalent to amenability ({prf:ref}`thm-reiter-folner-amenable`).

(sec-am-folner-sequences)=
## Følner sequences for invariant measures

The Følner condition also makes sense for the action of a group on a space with an invariant measure. It again gives finitely additive
measures that are invariant.

:::{prf:definition} Følner sequences for invariant measures
:label: def-folner-sequence-invariant-measure

Let $G$ be a group that acts on a measurable space $(X,\mathcal{A})$ by measurable maps, and let $\mu$ be a measure on $\mathcal{A}$ that is
invariant under $G$. A sequence $F_1,F_2,\dots$ of sets in $\mathcal{A}$ with $0<\mu(F_n)<\infty$ is a *Følner sequence* for this
action if

$$
\frac{\mu(gF_n\mathbin{\triangle}F_n)}{\mu(F_n)}\to0\qquad\text{for every }g\in G.
$$
:::

:::{prf:proposition} Invariant means from Følner sequences
:label: prop-folner-sequences-invariant-means

Let $G$, $(X,\mathcal{A})$, and $\mu$ be as in {prf:ref}`def-folner-sequence-invariant-measure`.

1. Let $F_1,F_2,\dots$ be a Følner sequence, and let $\mathcal{U}$ be a nonprincipal ultrafilter on the set of the integers $n\ge1$. For
   $A\in\mathcal{A}$ let $m(A)$ be the limit of the numbers $\mu(A\cap F_n)/\mu(F_n)$ along $\mathcal{U}$. Then $m$ is a finitely additive
   measure on $\mathcal{A}$ with $m(X)=1$, with $m(gA)=m(A)$ for all $g\in G$ and $A\in\mathcal{A}$, and with $m(A)=0$ if $\mu(A)=0$.
1. If $0<\mu(X)<\infty$, then the constant sequence $F_n=X$ is a Følner sequence.
1. Let $G$ be countable. Then $G$ is amenable if and only if there is a Følner sequence for the action of $G$ on itself by multiplication
   from the left and the counting measure.
:::

:::{prf:proof}
(1) The numbers $\mu(A\cap F_n)/\mu(F_n)$ belong to the compact interval $[0,1]$. So they have exactly one limit along $\mathcal{U}$ by
{prf:ref}`thm-ultrafilter-extension`. It is clear that $m(X)=1$, that $m$ is finitely additive, and that $m(A)=0$ if $\mu(A)=0$. Let
$g\in G$. Since $\mu$ is invariant, $\mu(gA\cap F_n)=\mu(A\cap g^{-1}F_n)$, and so

$$
\bigl|\mu(gA\cap F_n)-\mu(A\cap F_n)\bigr|\le\mu(g^{-1}F_n\mathbin{\triangle}F_n).
$$

After division by $\mu(F_n)$ the right-hand side converges to $0$. Hence $m(gA)=m(A)$.

(2) This is clear, since $gX=X$.

(3) Let $G$ be amenable, and let $S_1\subseteq S_2\subseteq\dots$ be finite sets with union $G$. By {prf:ref}`thm-amenable-folner`(c)
there is a finite non-empty set $F_n$ with $|sF_n\mathbin{\triangle}F_n|<\frac1n|F_n|$ for all $s\in S_n$. These sets form a Følner
sequence. Conversely, let $F_1,F_2,\dots$ be a Følner sequence for the counting measure. The sets $F_n$ are finite and not empty. For a
finite set $S$ and $\varepsilon>0$ the set $F_n$ satisfies the condition in {prf:ref}`thm-amenable-folner`(c) if $n$ is large.
:::

:::{prf:example} Cubes in Euclidean space
:label: ex-cubes-folner-sequence

The cubes $F_n=[0,n]^d$ form a Følner sequence for the action of $\mathbb{R}^d$ on itself by translations and Lebesgue measure. For
$x\in\mathbb{R}^d$ and $n\ge\max_i|x_i|$ the set $(x+F_n)\cap F_n$ is a box with the volume $\prod_i(n-|x_i|)$, and so

$$
\frac{\lambda((x+F_n)\mathbin{\triangle}F_n)}{\lambda(F_n)}=2-2\prod_{i=1}^d\Bigl(1-\frac{|x_i|}n\Bigr)\to0.
$$

A finitely additive measure $m$ as in {prf:ref}`prop-folner-sequences-invariant-means`(1) for this sequence is $0$ on every bounded
set, and $m(\mathbb{R}^d)=1$. So it is not countably additive.
:::

## Constructions and examples

:::{prf:theorem} Permanence properties
:label: thm-amenable-permanence

1. Finite groups and abelian groups are amenable.
1. Subgroups and quotient groups of amenable groups are amenable.
1. If $N$ is a normal subgroup of a group $G$, and $N$ and $G/N$ are amenable, then $G$ is amenable.
1. If a group $G$ is the union of a family of amenable subgroups such that any two of them are contained in a third one, then $G$ is amenable. In particular a group is amenable if and only if all its finitely generated subgroups are amenable.

:::

:::{prf:proof}
(1) If $G$ is finite, $m_G$ is an invariant mean. Let $G$ be abelian, let $S=\{s_1,\dots,s_r\}\subseteq G$, and let $n\ge1$. For $x\in G$ let $p(x)$ be $n^{-r}$ times the number of the tuples $(j_1,\dots,j_r)$ of integers in $\{0,\dots,n-1\}$ with $s_1^{j_1}\cdots s_r^{j_r}=x$. Then $p\ge0$ and $\|p\|_1=1$. In $s_ip-p$ the contributions of all tuples cancel except for those of the tuples with $j_i=n-1$ in $s_ip$ and with $j_i=0$ in $p$. So $\|s_ip-p\|_1\le2/n$, and $G$ satisfies the condition (b) of {prf:ref}`thm-amenable-folner`.

(2) Let $m$ be an invariant mean on $G$, let $H$ be a subgroup, and let $T\subseteq G$ be a set with $G=\bigsqcup_{t\in T}Ht$. For $f\in\ell^\infty(H)$ let $\tilde f(ht)=f(h)$ for $h\in H$ and $t\in T$. Then $f\mapsto m(\tilde f)$ is a mean on $H$. It is invariant, since $h'\tilde f$ is the function that belongs to $h'f$ for $h'\in H$. If $\pi\colon G\to Q$ is a surjective homomorphism, then $f\mapsto m(f\circ\pi)$ is an invariant mean on $Q$.

(3) Let $n$ be an invariant mean on $N$ and $q$ an invariant mean on $G/N$. For $f\in\ell^\infty(G)$ let $F_f(x)=n(y\mapsto f(xy))$ for $x\in G$. If $z\in N$, then $F_f(xz)=n(y\mapsto f(xzy))=F_f(x)$, because $n$ is invariant. So $F_f$ is a bounded function on $G/N$, and $m(f)=q(F_f)$ defines a mean on $G$. For $g\in G$ we have $F_{gf}(x)=F_f(g^{-1}x)$, and hence $m(gf)=m(f)$.

(4) Every finite subset $S$ of $G$ is contained in one of the subgroups. The condition (c) of {prf:ref}`thm-amenable-folner` for this subgroup gives the set $F$ that is needed for $S$ in $G$. For the last assertion use (2) and the family of all finitely generated subgroups.
:::

:::{prf:corollary} Solvable groups and free subgroups
:label: cor-amenable-solvable-free

Let $G$ be a group.

1. If $G$ is solvable, or if $G$ has a solvable subgroup of finite index, then $G$ is amenable.
1. If $G$ has a free subgroup of rank $2$, then $G$ is not amenable.

:::

:::{prf:proof}
(1) A solvable group has a finite series of normal subgroups with abelian quotients. So it is amenable by {prf:ref}`thm-amenable-permanence`(1) and (3). If $H$ is a solvable subgroup of finite index, the intersection $N$ of the conjugates of $H$ is a solvable normal subgroup of finite index. Then $N$ and the finite group $G/N$ are amenable, and so is $G$.

(2) follows from {prf:ref}`prop-f2-not-amenable` and {prf:ref}`thm-amenable-permanence`(2).
:::

:::{prf:proposition} Groups of subexponential growth
:label: prop-subexponential-growth-amenable

Every finitely generated group of subexponential growth is amenable.
:::

:::{prf:proof}
Let $X$ be a finite generating set of the group $G$, let $B_n$ be the set of the elements of $G$ that are products of at most $n$ elements of $X\cup X^{-1}$, and let $\gamma(n)=|B_n|$. Let $S\subseteq G$ be finite and $\varepsilon>0$. There is an $r\ge1$ with $S\subseteq B_r$. If we had $\gamma(n+r)\ge(1+\varepsilon)\gamma(n)$ for all $n$, then $\gamma(jr)\ge(1+\varepsilon)^j$ for all $j$, and the growth rate would be at least $(1+\varepsilon)^{1/r}>1$. So there is an $n$ with $\gamma(n+r)<(1+\varepsilon)\gamma(n)$. For $s\in S$ we have $sB_n\subseteq B_{n+r}$, and therefore

$$
|sB_n\mathbin{\triangle}B_n|=2|sB_n\setminus B_n|\le2\bigl(\gamma(n+r)-\gamma(n)\bigr)<2\varepsilon|B_n|.
$$

So $G$ satisfies the condition (c) of {prf:ref}`thm-amenable-folner`.
:::

## Averages in dual spaces

Let $V$ be a real normed space with the dual space $V^*$, and let $\varphi\colon X\to V^*$ be a bounded function on a non-empty set $X$. If $m$ is a mean on $X$, the formula

$$
m(\varphi)(v)=m\bigl(x\mapsto\varphi(x)(v)\bigr)\qquad(v\in V)
$$

defines a functional $m(\varphi)\in V^*$ with $\|m(\varphi)\|\le\sup_{x\in X}\|\varphi(x)\|$. In this way the values of functions into dual spaces can be averaged.

:::{prf:proposition} Projection onto the invariant functionals
:label: prop-invariant-functionals-projection

Let $G$ be an amenable group that acts on a real normed space $V$ by linear isometries. Let $G$ act on $V^*$ by $(g\varphi)(v)=\varphi(g^{-1}v)$, and let $(V^*)^G$ be the subspace of the invariant functionals. There is a linear map $P\colon V^*\to(V^*)^G$ with $\|P\|\le1$, $P(\varphi)=\varphi$ for all $\varphi\in(V^*)^G$, and $P(g\varphi)=P(\varphi)$ for all $g\in G$ and $\varphi\in V^*$.
:::

:::{prf:proof}
Let $m$ be a mean on $G$ as in {prf:ref}`prop-two-sided-mean`(1), and let $P(\varphi)=m(x\mapsto x\varphi)$, that is, $P(\varphi)(v)=m(x\mapsto\varphi(x^{-1}v))$. Then $P$ is linear, $\|P(\varphi)\|\le\|\varphi\|$, and $P(\varphi)=\varphi$ if $\varphi$ is invariant. For $g\in G$ we have

$$
\begin{aligned}
P(\varphi)(g^{-1}v)&=m\bigl(x\mapsto\varphi((gx)^{-1}v)\bigr)=P(\varphi)(v)\quad\text{and}\\
P(g\varphi)(v)&=m\bigl(x\mapsto\varphi((xg)^{-1}v)\bigr)=P(\varphi)(v),
\end{aligned}
$$

because $m$ is invariant on both sides. So $P(\varphi)$ is invariant, and $P(g\varphi)=P(\varphi)$.
:::

If $G$ is finite, $P(\varphi)$ is the average $|G|^{-1}\sum_{g\in G}g\varphi$. A similar average is used in the proof that the homology of a finite group with real coefficients vanishes in positive degrees ({prf:ref}`thm-homology-finite-groups`). For infinite amenable groups the construction applies to bounded functions with values in dual spaces.

% history

Von Neumann introduced and studied the groups with an invariant finitely additive measure in 1929, in connection with the paradox of Banach and Tarski {cite:p}`vonNeumann1929`. He determined the algebraic constructions that preserve this property (Chapter 0, before Proposition 0.16 of {cite}`Paterson1988`), and he proved that solvable groups have it (Section 4 of {cite}`Day1957`). The treatment by means on spaces of bounded functions is due to Day, who introduced the word “amenable” as a pun (Chapter 0, pp. 1–2 of {cite}`Paterson1988`), in an announcement of 1949 (Introduction, item 1 of {cite}`BuhlerKaimanovich2021`). Day's paper of 1950 speaks of semigroups and groups with an invariant mean (p. 276 of {cite}`Day1950`). It shows that a group has one as soon as there is a nonzero bounded functional that is invariant on one side, and that an extension has one if the normal subgroup and the quotient do (Corollary 5 and Theorem 6, p. 286 of {cite}`Day1950`). It also shows that every bounded representation of such a group on a Hilbert space is equivalent to a unitary one (Theorem 8, p. 290 of {cite}`Day1950`). Day's paper of 1957 collects the permanence properties for semigroups and groups {cite:p}`Day1957`.

Følner proved in 1955 that a group is amenable if and only if it has almost invariant finite sets {cite:p}`Folner1955`. The condition on functions is named after Reiter, who proved in 1965, for every locally compact group, that it is equivalent to the existence of an invariant mean (pp. 697–701 of {cite}`Reiter1965`). Day proved for discrete groups that an invariant mean gives almost invariant functions, and Namioka found a short proof by convexity (Section 2.4 of {cite}`Greenleaf1969`). In the proof given here the convexity argument is applied directly to the translates of points.

Day asked whether every amenable group arises from finite and abelian groups by the constructions of {prf:ref}`thm-amenable-permanence`, and whether every group without free subgroups of rank $2$ is amenable. Grigorchuk answered the first question in the negative with groups of intermediate growth, and the second was answered in the negative by Ol'shanskiĭ (Introduction of {cite}`Grigorchuk1984`). The page follows the books of Greenleaf {cite:p}`Greenleaf1969`, Paterson {cite:p}`Paterson1988`, and Frigerio {cite:p}`Frigerio2017`. In the last of these amenable groups appear as the groups whose bounded cohomology with coefficients in dual spaces vanishes.

For a group that preserves a probability measure, Paterson's book defines Følner sequences of measurable sets, and it shows that the cluster points of their averages are invariant means. They are used there in the proof of a theorem of del Junco and Rosenblatt on the actions with only one invariant mean ((4.27), pp. 155–156 of {cite}`Paterson1988`).

% formalisation-note

Amenable groups are formalised in Tau Ceti, in the folder `TauCeti/GroupTheory/Amenable`, for topological groups by means on bounded uniformly continuous functions. For discrete groups these are all bounded functions. The files contain the correspondence with finitely additive measures, the conditions of Reiter and Følner, the permanence properties, and the theorem that free groups of rank $2$ are not amenable. Two-sided invariant means, groups of subexponential growth, and the projection onto the invariant functionals are not formalised there. Mathlib has Følner filters for the action of a group on a measure space, and the invariant finitely additive measures that they give, in the file `MeasureTheory/Group/FoelnerFilter.lean` (by Yaël Dillies and Stefano Rocca).
