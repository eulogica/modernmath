(sec-bases-of-root-systems)=
# Bases of root systems and positive roots

A base of a root system is a set of roots that is a basis of the vector space and for which the
coordinates of every root are integers, either all non-negative or all non-positive. It divides
the roots into two halves, the positive roots and their negatives, and the reflections of its
elements generate the Weyl group. For example, let $e_1,\dots,e_{n+1}$ be the standard basis of
$\mathbb{R}^{n+1}$, and consider the root system of all vectors $e_i-e_j$ with $i\neq j$ in the
hyperplane $x_1+\dots+x_{n+1}=0$. The vectors $e_i-e_{i+1}$ form a base, because
$$
e_i-e_j=(e_i-e_{i+1})+(e_{i+1}-e_{i+2})+\dots+(e_{j-1}-e_j)\quad\text{for }i<j.
$$

Every root system has a base, and any two bases are related by exactly one element of the Weyl
group. Every element $w$ of the Weyl group is a product of reflections of elements of the base,
and the least number of factors is the length of $w$. In a reduced root system, that is, one in
which $\pm\alpha$ are the only multiples of a root $\alpha$ that are roots, the length of $w$ is
the number of positive roots that $w$ takes to negative roots. This relation between lengths and
roots leads to a presentation of the Weyl group by generators and relations. In the example the
Weyl group is a symmetric group, the generators are the transpositions of neighbours, and the
length of a permutation is the number of its inversions.

This page contains the following statements.

* {prf:ref}`def-root-system-base` and {prf:ref}`prop-indivisible-roots`: bases, positive roots, and simple reflections.
* {prf:ref}`lem-obtuse-vectors` and {prf:ref}`thm-root-system-bases-exist`: the existence of bases.
* {prf:ref}`prop-simple-roots` and {prf:ref}`prop-simple-reflection-positive-roots`: sums of simple roots, and simple reflections.
* {prf:ref}`thm-weyl-group-simple-reflections`: the simple reflections generate the Weyl group, which acts transitively on the bases.
* {prf:ref}`thm-weyl-group-length` and {prf:ref}`cor-weyl-group-simply-transitive`: lengths and positive roots, simple transitivity, and the longest element.
* {prf:ref}`thm-weyl-group-coxeter`: the presentation of the Weyl group as a Coxeter group.
* {prf:ref}`thm-dominant-vectors`: every orbit of the Weyl group contains exactly one dominant vector.
* {prf:ref}`prop-dual-base`: the base of the dual root system.
* {prf:ref}`ex-classical-bases`: bases of the classical root systems, and inversions of permutations.

**Conventions.** $K$ is a field of characteristic $0$, and $\Phi$ is a root system in a vector space $V$ over $K$ ({prf:ref}`def-root-system`). Its Weyl group is $W=W(\Phi)$, the
reflection of a root $\alpha$ is $s_\alpha$, and the coroot is $\alpha^\vee$. As in {prf:ref}`thm-root-system-canonical-form`, $V_{\mathbb{Q}}$ is the set of linear
combinations of roots with rational coefficients, and $B_\Phi$ is the canonical bilinear form. By that theorem $B_\Phi(x,x)>0$ for $x\in V_{\mathbb{Q}}$ with $x\neq0$, the number
$\langle x,\alpha^\vee\rangle$ is $2B_\Phi(x,\alpha)/B_\Phi(\alpha,\alpha)$, and a basis of $V_{\mathbb{Q}}$ over $\mathbb{Q}$ is a basis of $V$ over $K$. A root $\alpha$ is
indivisible if $\frac12\alpha$ is not a root.

## Existence of bases

:::{prf:definition} Bases, positive roots, and simple reflections
:label: def-root-system-base

A *base* of a root system $\Phi$ in $V$ is a subset $\Delta$ of $\Phi$ that is a basis of $V$ and has the following property: every root is a linear combination
$\sum_{\alpha\in\Delta}m_\alpha\alpha$ with integers $m_\alpha$ that are all $\geq0$ or all $\leq0$. The elements of $\Delta$ are the *simple roots*, and their reflections are the
*simple reflections*. A root is *positive* if its coefficients are $\geq0$, and *negative* if they are $\leq0$. The set of positive roots is denoted by $\Phi^+$. The *height* of the root
$\beta=\sum_{\alpha\in\Delta}m_\alpha\alpha$ is the integer $\operatorname{ht}(\beta)=\sum_{\alpha\in\Delta}m_\alpha$.
:::

Since $0$ is not a root, $\Phi$ is the disjoint union of $\Phi^+$ and $-\Phi^+$. If $\Delta$ is a base and $g$ is an automorphism of $\Phi$, then $g(\Delta)$ is a base, and its positive
roots are the elements of $g(\Phi^+)$. The set $-\Delta$ is a base as well. The simple roots are indivisible, because the coefficients of roots are integers.

:::{prf:proposition} Indivisible roots
:label: prop-indivisible-roots

Let $\Phi$ be a root system in $V$. The set $\Phi_0$ of the indivisible roots is a reduced root system in $V$. The coroot of $\alpha\in\Phi_0$ for $\Phi_0$ is its coroot for $\Phi$. The root systems $\Phi$ and
$\Phi_0$ have the same Weyl group and the same bases.
:::

:::{prf:proof}
By {prf:ref}`prop-root-system-coroots`(4) a root that is not indivisible is $2\alpha$ with an indivisible root $\alpha$, and $s_{2\alpha}=s_\alpha$. So $\Phi_0$ spans $V$. The reflections are automorphisms of $\Phi$,
so they take $\Phi_0$ to itself. Hence $\Phi_0$ is a root system with the same coroots, and it has the same Weyl group. It is reduced by the same proposition. The simple roots of a base of $\Phi$ are indivisible,
so it is a base of $\Phi_0$. Conversely, a base of $\Phi_0$ is a base of $\Phi$, because the coefficients of $2\alpha$ are twice those of $\alpha$.
:::

:::{prf:lemma} Vectors with obtuse angles in a half-space
:label: lem-obtuse-vectors

Let $U$ be a vector space over an ordered field $F$, and let $(\ ,\,)$ be a symmetric bilinear form on $U$ with $(x,x)>0$ for all $x\neq0$. Let $t\colon U\to F$ be a linear form, and let $A$ be a finite subset of
$U$ such that $t(a)>0$ for all $a\in A$ and $(a,b)\leq0$ for all $a,b\in A$ with $a\neq b$. Then $A$ is linearly independent.
:::

:::{prf:proof}
Let $\sum_{a\in A}c_aa=0$. Let $A_1$ be the set of all $a$ with $c_a>0$, and let $A_2$ be the set of all $a$ with $c_a<0$. The vector
$x=\sum_{a\in A_1}c_aa=\sum_{b\in A_2}(-c_b)b$ satisfies
$$
(x,x)=\sum_{a\in A_1}\sum_{b\in A_2}c_a(-c_b)(a,b)\leq0.
$$
So $x=0$, and $0=t(x)=\sum_{a\in A_1}c_at(a)=\sum_{b\in A_2}(-c_b)t(b)$. All terms of these two sums are positive. So $A_1$ and $A_2$ are empty.
:::

:::{prf:theorem} Existence of bases
:label: thm-root-system-bases-exist

Let $\Phi$ be a root system in $V$.

1. Let $t\colon V_{\mathbb{Q}}\to\mathbb{Q}$ be a linear form with $t(\alpha)\neq0$ for all $\alpha\in\Phi$. Let $\Phi_t$ be the set of all roots $\alpha$ with $t(\alpha)>0$, and let
   $\Delta_t$ be the set of all elements of $\Phi_t$ that are not the sum of two elements of $\Phi_t$. Then $\Delta_t$ is a base of $\Phi$, and $\Phi_t$ is the set of its positive roots.
1. Let $\Delta$ be a base of $\Phi$. If $t$ is a linear form on $V_{\mathbb{Q}}$ with $t(\alpha)>0$ for all $\alpha\in\Delta$, then $\Phi_t=\Phi^+$ and $\Delta_t=\Delta$. In particular $\Delta$ is the set of
   all positive roots that are not the sum of two positive roots.
1. There is a linear form as in (1). So every root system has a base.

:::

:::{prf:proof}
(1) First we show that every element of $\Phi_t$ is a sum of elements of $\Delta_t$, where repetitions are allowed. Otherwise choose a counterexample $\beta$ for which $t(\beta)$ is as small as possible. Then $\beta\notin\Delta_t$, so
$\beta=\gamma+\delta$ with $\gamma,\delta\in\Phi_t$. Since $t(\gamma)$ and $t(\delta)$ are smaller than $t(\beta)$, both $\gamma$ and $\delta$ are sums of elements of $\Delta_t$, a contradiction.

Let $\alpha,\beta\in\Delta_t$ with $\alpha\neq\beta$. If $B_\Phi(\alpha,\beta)>0$, then $\langle\alpha,\beta^\vee\rangle>0$, and $\alpha-\beta$ is a root by {prf:ref}`cor-root-sums`. If $\alpha-\beta\in\Phi_t$, then
$\alpha=\beta+(\alpha-\beta)$ is the sum of two elements of $\Phi_t$. Otherwise $\beta-\alpha\in\Phi_t$, and $\beta=\alpha+(\beta-\alpha)$ is such a sum. Both are impossible, so $B_\Phi(\alpha,\beta)\leq0$. By
{prf:ref}`lem-obtuse-vectors` the set $\Delta_t$ is linearly independent over $\mathbb{Q}$. It spans $V_{\mathbb{Q}}$ by the first step, because $\Phi=\Phi_t\cup-\Phi_t$. So it is a basis of $V$, and it is a base with the positive roots $\Phi_t$.

(2) We have $\Phi^+\subseteq\Phi_t$ and $-\Phi^+\subseteq-\Phi_t$, so $\Phi^+=\Phi_t$. Let $\alpha\in\Delta$, and suppose that $\alpha=\gamma+\delta$ with $\gamma,\delta\in\Phi^+$. The coefficients of $\gamma$ and $\delta$ at the
simple roots other than $\alpha$ are $\geq0$ and have the sum $0$, so they are $0$. So $\gamma=m\alpha$ and $\delta=n\alpha$ with positive integers $m$ and $n$ and $m+n=1$, a contradiction. Hence $\Delta\subseteq\Delta_t$. Both sets are bases of $V$ by (1), so
they are equal.

(3) Let $e_1,\dots,e_n$ be a basis of $V_{\mathbb{Q}}$. For $c\in\mathbb{Q}$ let $t_c$ be the linear form with $t_c(e_i)=c^i$. If $\alpha=\sum_ix_ie_i$ is a root, then $t_c(\alpha)=\sum_ix_ic^i$ is the value at $c$ of a polynomial that is
not $0$. So $t_c(\alpha)=0$ holds for only finitely many $c$. Since $\Phi$ is finite and $\mathbb{Q}$ is infinite, there is $c$ with $t_c(\alpha)\neq0$ for all roots $\alpha$.
:::

## Simple roots and simple reflections

:::{prf:proposition} Simple roots
:label: prop-simple-roots

Let $\Delta$ be a base of a root system $\Phi$.

1. If $\alpha$ and $\beta$ are different simple roots, then $\alpha-\beta$ is not a root, and $\langle\alpha,\beta^\vee\rangle\leq0$.
1. Let $\beta$ be a positive root that is not simple. There is a simple root $\alpha$ such that $\langle\beta,\alpha^\vee\rangle>0$ and $\beta-\alpha$ is a positive root.
1. Let $\beta$ be a positive root, and let $k=\operatorname{ht}(\beta)$. There are simple roots $\alpha_1,\dots,\alpha_k$ such that $\beta=\alpha_1+\dots+\alpha_k$ and $\alpha_1+\dots+\alpha_i$ is a root for $i=1,\dots,k$.

:::

:::{prf:proof}
(1) The coefficients of $\alpha-\beta$ have different signs, so $\alpha-\beta$ is not a root. Now {prf:ref}`cor-root-sums`(1) shows that $\langle\alpha,\beta^\vee\rangle\leq0$.

(2) Let $\beta=\sum_{\alpha\in\Delta}m_\alpha\alpha$. Since $\sum_\alpha m_\alpha B_\Phi(\beta,\alpha)=B_\Phi(\beta,\beta)>0$, there is a simple root $\alpha$ with $m_\alpha>0$ and $B_\Phi(\beta,\alpha)>0$. Then
$\langle\beta,\alpha^\vee\rangle>0$ and $\beta\neq\alpha$, so $\beta-\alpha$ is a root by {prf:ref}`cor-root-sums`(1). Its coefficients are $\geq0$, because $m_\alpha-1\geq0$.

(3) This follows from (2) by induction on $k$. A root of height $1$ is simple, because its coefficients are $\geq0$ and have the sum $1$.
:::

:::{prf:proposition} Simple reflections and positive roots
:label: prop-simple-reflection-positive-roots

Let $\Delta$ be a base of a root system $\Phi$, and let $\alpha\in\Delta$. The reflection $s_\alpha$ permutes the positive roots that are not multiples of $\alpha$. So if $\Phi$ is reduced, it permutes the set
$\Phi^+\setminus\{\alpha\}$.
:::

:::{prf:proof}
Let $\beta=\sum_{\gamma\in\Delta}m_\gamma\gamma$ be a positive root that is not a multiple of $\alpha$. There is $\gamma\neq\alpha$ with $m_\gamma>0$. The root $s_\alpha(\beta)=\beta-\langle\beta,\alpha^\vee\rangle\alpha$ has the
same coefficient at $\gamma$. So it is positive, and it is not a multiple of $\alpha$. Since $s_\alpha\circ s_\alpha=1$, the claim follows.
:::

:::{prf:theorem} Generation by simple reflections, and transitivity
:label: thm-weyl-group-simple-reflections

Let $\Delta$ be a base of a root system $\Phi$ with the Weyl group $W$.

1. The group $W$ is generated by the simple reflections $s_\alpha$ with $\alpha\in\Delta$.
1. For every indivisible root $\beta$ there are $w\in W$ and $\alpha\in\Delta$ with $\beta=w(\alpha)$.
1. For every base $\Delta'$ of $\Phi$ there is $w\in W$ with $w(\Delta)=\Delta'$.

:::

:::{prf:proof}
Let $W'$ be the subgroup of $W$ that is generated by the simple reflections.

(2) We find $w$ in $W'$. Let $\beta$ be a positive indivisible root. Among the positive roots of the form $w(\beta)$ with $w\in W'$ choose a root $\gamma$ of the smallest height. Suppose that $\gamma$ is not simple. By
{prf:ref}`prop-simple-roots`(2) there is $\alpha\in\Delta$ with $\langle\gamma,\alpha^\vee\rangle>0$. The root $\gamma$ is indivisible, so it is not a multiple of $\alpha$. Hence
$s_\alpha(\gamma)=\gamma-\langle\gamma,\alpha^\vee\rangle\alpha$ is a positive root by {prf:ref}`prop-simple-reflection-positive-roots`. Its height is smaller than that of $\gamma$, a contradiction. So $\gamma=w(\beta)$ is simple, and
$\beta=w^{-1}(\gamma)$. If $\beta$ is a negative indivisible root, then $-\beta=w(\alpha)$ with $w\in W'$ and $\alpha\in\Delta$, and $\beta=ws_\alpha(\alpha)$.

(1) Let $\beta$ be an indivisible root, and let $\beta=w(\alpha)$ with $w\in W'$ and $\alpha\in\Delta$. Then $s_\beta=ws_\alpha w^{-1}\in W'$ by {prf:ref}`prop-root-system-coroots`(1). By {prf:ref}`prop-indivisible-roots` the group $W$ is
generated by the reflections of the indivisible roots. So $W=W'$.

(3) Let $\Phi^+$ and $\Phi'^+$ be the sets of positive roots for $\Delta$ and $\Delta'$. We use induction on the number of elements of $\Phi^+\cap-\Phi'^+$. If this set is empty, then $\Phi^+\subseteq\Phi'^+$, so $\Phi^+=\Phi'^+$, and
$\Delta=\Delta'$ by {prf:ref}`thm-root-system-bases-exist`(2). Otherwise $\Delta$ is not contained in $\Phi'^+$, and there is $\alpha\in\Delta$ with $\alpha\in-\Phi'^+$. The base $s_\alpha(\Delta)$ has the positive roots $s_\alpha(\Phi^+)$. By
{prf:ref}`prop-simple-reflection-positive-roots` they arise from $\Phi^+$ if the positive multiples of $\alpha$ are replaced by their negatives, which lie in $\Phi'^+$. So $s_\alpha(\Phi^+)\cap-\Phi'^+$ has fewer elements than $\Phi^+\cap-\Phi'^+$. By
the induction hypothesis there is $w\in W$ with $ws_\alpha(\Delta)=\Delta'$.
:::

## Lengths

:::{prf:theorem} Lengths and positive roots
:label: thm-weyl-group-length

Let $\Delta$ be a base of a reduced root system $\Phi$. For $w\in W$ let $\ell(w)$ be the word length of $w$ with respect to the generating set $S=\{s_\alpha:\alpha\in\Delta\}$, and let
$N(w)=\{\beta\in\Phi^+:w(\beta)\in-\Phi^+\}$.

1. Let $w\in W$ and $\alpha\in\Delta$. If $w(\alpha)$ is positive, then $N(ws_\alpha)$ is the disjoint union of $s_\alpha(N(w))$ and $\{\alpha\}$. If $w(\alpha)$ is negative, then
   $N(w)$ is the disjoint union of $s_\alpha(N(ws_\alpha))$ and $\{\alpha\}$.
1. Let $w=s_1\cdots s_q$ with simple reflections $s_1,\dots,s_q$, and let $\alpha\in\Delta$ such that $w(\alpha)$ is negative. There is $i\in\{1,\dots,q\}$ such that
   $ws_\alpha=s_1\cdots s_{i-1}s_{i+1}\cdots s_q$.
1. The length $\ell(w)$ is the number of elements of $N(w)$. For $\alpha\in\Delta$ we have $\ell(ws_\alpha)=\ell(w)+1$ if $w(\alpha)$ is positive, and $\ell(ws_\alpha)=\ell(w)-1$ if $w(\alpha)$ is negative.
1. If $w=s_1\cdots s_q$ with $q=\ell(w)$ and $s_i=s_{\alpha_i}$ for $\alpha_i\in\Delta$, then the $q$ elements of $N(w)$ are the roots $s_qs_{q-1}\cdots s_{i+1}(\alpha_i)$ with $i=1,\dots,q$.

:::

:::{prf:proof}
(1) Let $w(\alpha)$ be positive. Then $\alpha\notin N(w)$, and $ws_\alpha(\alpha)=-w(\alpha)$ is negative, so $\alpha\in N(ws_\alpha)$. By {prf:ref}`prop-simple-reflection-positive-roots` the map $s_\alpha$ permutes
$\Phi^+\setminus\{\alpha\}$. For an element $\beta$ of this set, $\beta\in N(ws_\alpha)$ if and only if $s_\alpha(\beta)\in N(w)$. This proves the first claim. If $w(\alpha)$ is negative, then we apply the first claim to
$ws_\alpha$.

(2) Let $s_i=s_{\alpha_i}$ and $w_i=s_{i+1}\cdots s_q$ for $0\leq i\leq q$. Then $w_q(\alpha)=\alpha$ is positive, and $w_0(\alpha)=w(\alpha)$ is negative. So there is $i\geq1$ such that $w_i(\alpha)$ is positive and
$s_i(w_i(\alpha))$ is negative. By {prf:ref}`prop-simple-reflection-positive-roots` this is only possible if $w_i(\alpha)=\alpha_i$. Hence $s_i=w_is_\alpha w_i^{-1}$ by {prf:ref}`prop-root-system-coroots`(1), so $s_iw_is_\alpha=w_i$, and
$ws_\alpha=s_1\cdots s_{i-1}s_iw_is_\alpha=s_1\cdots s_{i-1}w_i$.

(3) and (4) We use induction on $q=\ell(w)$. The case $q=0$ is clear. Let $q\geq1$, let $w=s_1\cdots s_q$ with $s_i=s_{\alpha_i}$, and let $w'=s_1\cdots s_{q-1}=ws_q$. Then $\ell(w')=q-1$. If $w'(\alpha_q)$ were negative, then by (2) the element
$w=w's_q$ would be a product of $q-2$ simple reflections. So $w'(\alpha_q)$ is positive, and $N(w)$ is the disjoint union of $s_q(N(w'))$ and $\{\alpha_q\}$ by (1). Now (4) and the first claim of (3) for $w'$ give the same claims for $w$. The second claim of (3)
follows from the first one and (1).
:::

:::{prf:corollary} Simple transitivity and the longest element
:label: cor-weyl-group-simply-transitive

Let $\Delta$ be a base of a root system $\Phi$.

1. If $w\in W$ and $w(\Delta)=\Delta$, then $w=1$. So for any two bases there is exactly one element of $W$ that takes the first to the second, and the number of bases is the order of $W$.
1. Let $\Phi$ be reduced. There is exactly one $w_0\in W$ with $w_0(\Delta)=-\Delta$. It satisfies $w_0^2=1$ and $\ell(w_0)=|\Phi^+|$. For $w\in W$ we have $\ell(ww_0)=\ell(w_0)-\ell(w)$. So $w_0$ is the only element of $W$ of the largest length.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-indivisible-roots` we may assume that $\Phi$ is reduced. If $w(\Delta)=\Delta$, then $w(\Phi^+)=\Phi^+$, so $\ell(w)=0$ by {prf:ref}`thm-weyl-group-length`(3). The rest follows from {prf:ref}`thm-weyl-group-simple-reflections`(3).

(2) The set $-\Delta$ is a base, so $w_0$ exists and is unique by (1). Since $w_0^2(\Delta)=\Delta$, we have $w_0^2=1$. The map $\beta\mapsto-w_0(\beta)$ permutes $\Phi^+$. For $\beta\in\Phi^+$ the root $ww_0(\beta)=-w(-w_0(\beta))$ is negative if and only if
$-w_0(\beta)\notin N(w)$. So $N(ww_0)$ has $|\Phi^+|-|N(w)|$ elements, and {prf:ref}`thm-weyl-group-length`(3) gives $\ell(ww_0)=|\Phi^+|-\ell(w)$. The case $w=1$ shows that $\ell(w_0)=|\Phi^+|$. If $\ell(w)=\ell(w_0)$, then
$\ell(ww_0)=0$, so $w=w_0^{-1}=w_0$.
:::

:::{prf:theorem} Weyl groups are Coxeter groups
:label: thm-weyl-group-coxeter

Let $\Delta$ be a base of a root system $\Phi$ with the Weyl group $W$. For different simple roots $\alpha$ and $\beta$ let $m_{\alpha\beta}$ be $2$, $3$, $4$, or $6$ if
$\langle\alpha,\beta^\vee\rangle\langle\beta,\alpha^\vee\rangle$ is $0$, $1$, $2$, or $3$, respectively. Then $W$ has the presentation with the generators $s_\alpha$ for $\alpha\in\Delta$ and the relations
$$
s_\alpha^2=1\quad(\alpha\in\Delta),\qquad(s_\alpha s_\beta)^{m_{\alpha\beta}}=1\quad(\alpha,\beta\in\Delta,\ \alpha\neq\beta).
$$
So $W$ with the set of the simple reflections is a Coxeter system.
:::

:::{prf:proof}
By {prf:ref}`prop-indivisible-roots` we may assume that $\Phi$ is reduced. The set $S$ of the simple reflections generates $W$, and its elements have order $2$. Different simple roots have different reflections, because the vectors that are taken to
their negatives by $s_\alpha$ are the multiples of $\alpha$. By {prf:ref}`thm-two-roots`(2) the order of $s_\alpha s_\beta$ is $m_{\alpha\beta}$. We verify the exchange condition of {prf:ref}`def-exchange-condition`. Let $w=s_1\cdots s_q$ with $q=\ell(w)$, and
let $\alpha\in\Delta$ with $\ell(ws_\alpha)\leq\ell(w)$. Then $w(\alpha)$ is negative by {prf:ref}`thm-weyl-group-length`(3), and $ws_\alpha=s_1\cdots s_{i-1}s_{i+1}\cdots s_q$ for some $i$ by {prf:ref}`thm-weyl-group-length`(2). So
$(W,S)$ is a Coxeter system by {prf:ref}`thm-exchange-characterisation`, and its matrix consists of the orders of the products of two elements of $S$.
:::

## Dominant vectors

:::{prf:theorem} Dominant vectors
:label: thm-dominant-vectors

Let $\Delta$ be a base of a root system $\Phi$ in a real vector space $V$. A vector $x\in V$ is *dominant* if $\langle x,\alpha^\vee\rangle\geq0$ for all $\alpha\in\Delta$.

1. Every orbit of $W$ in $V$ contains exactly one dominant vector.
1. If $x$ is dominant and $w\in W$, then $x-w(x)$ is a linear combination of simple roots with coefficients $\geq0$.
1. If $x$ is dominant, then the group of all $w\in W$ with $w(x)=x$ is generated by the reflections $s_\alpha$ with $\alpha\in\Delta$ and $\langle x,\alpha^\vee\rangle=0$.

:::

:::{prf:proof}
By {prf:ref}`prop-indivisible-roots` we may assume that $\Phi$ is reduced. If $x$ is dominant, then $B_\Phi(x,\alpha)\geq0$ for all $\alpha\in\Delta$, by the formula in {prf:ref}`thm-root-system-canonical-form`(2). So $B_\Phi(x,\beta)\geq0$ and
$\langle x,\beta^\vee\rangle\geq0$ for all $\beta\in\Phi^+$.

Let $t$ be the linear form on $V$ with $t(\alpha)=1$ for all $\alpha\in\Delta$. In a given orbit, which is finite, choose $y$ such that $t(y)$ is as large as possible. For $\alpha\in\Delta$ we have $t(y)\geq t(s_\alpha(y))=t(y)-\langle y,\alpha^\vee\rangle$, so
$\langle y,\alpha^\vee\rangle\geq0$. Hence $y$ is dominant.

Now let $x$ and $w(x)$ be dominant with $w\in W$. We show by induction on $\ell(w)$ that $w$ is a product of reflections $s_\alpha$ with $\alpha\in\Delta$ and $s_\alpha(x)=x$. Then $w(x)=x$, and this proves (1) and (3). Let
$\ell(w)\geq1$. By {prf:ref}`thm-weyl-group-length`(3) there is a positive root that $w$ takes to a negative root. So there is $\alpha\in\Delta$ for which $w(\alpha)$ is negative. By {prf:ref}`prop-root-system-coroots`(1),
$$
0\leq\langle x,\alpha^\vee\rangle=\langle w(x),w(\alpha)^\vee\rangle\leq0.
$$
So $s_\alpha(x)=x$, and $ws_\alpha(x)=w(x)$ is dominant. Since $\ell(ws_\alpha)<\ell(w)$, the induction hypothesis applies to $ws_\alpha$.

For (2) we use induction on $\ell(w)$ again. Let $w=w's_\alpha$ with $\alpha\in\Delta$ and $\ell(w')=\ell(w)-1$. Then $w'(\alpha)$ is positive by {prf:ref}`thm-weyl-group-length`(3), and
$$
x-w(x)=(x-w'(x))+w'(x-s_\alpha(x))=(x-w'(x))+\langle x,\alpha^\vee\rangle w'(\alpha).
$$
By the induction hypothesis both terms are linear combinations of simple roots with coefficients $\geq0$.
:::

The set of the dominant vectors is a closed cone. Its images under the elements of $W$ cover $V$, and they are the closed Weyl chambers. For the root system of the hexagon in the plane there are six of them, and each is a sector with the angle $\frac{\pi}{3}$.

## Dual bases and examples

:::{prf:proposition} The base of the dual root system
:label: prop-dual-base

Let $\Delta$ be a base of a reduced root system $\Phi$. Then $\Delta^\vee=\{\alpha^\vee:\alpha\in\Delta\}$ is a base of the dual root system $\Phi^\vee$, and its positive roots are the coroots of the positive roots of $\Phi$.
:::

:::{prf:proof}
By {prf:ref}`thm-root-system-canonical-form`(3) and (4) the form $B_\Phi$ gives an isomorphism from $V$ to $V^*$. It takes $\beta'=2\beta/B_\Phi(\beta,\beta)$ to $\beta^\vee$ for every root $\beta$. So the vectors $\beta'$ form a root system $\Phi'$ in $V$, the map
$\beta\mapsto\beta'$ from $\Phi$ to $\Phi'$ is bijective, and we have to show that $\Delta'=\{\alpha':\alpha\in\Delta\}$ is a base of $\Phi'$. The rational linear combinations of the elements of $\Phi'$ are those of the elements of $\Phi$. Let $t$ be the linear form on
$V_{\mathbb{Q}}$ with $t(\alpha)=1$ for all $\alpha\in\Delta$. Then $t(\beta')>0$ if and only if $\beta\in\Phi^+$. By {prf:ref}`thm-root-system-bases-exist`(1) the root system $\Phi'$ has a base $\Delta'_t$ whose positive roots are the vectors $\beta'$ with
$\beta\in\Phi^+$. Let $\alpha\in\Delta$. Then $\alpha'$ is a sum of elements $\beta_1',\dots,\beta_k'$ of $\Delta'_t$ with $\beta_1,\dots,\beta_k\in\Phi^+$. So $\alpha=\sum_jc_j\beta_j$ with rational numbers $c_j>0$. The coefficients of the roots $\beta_j$ at the simple
roots other than $\alpha$ are $\geq0$, so they are $0$. Since $\Phi$ is reduced, $\beta_j=\alpha$ for all $j$, and $\alpha'\in\Delta'_t$. Hence $\Delta'\subseteq\Delta'_t$. Both sets have $\dim V$ elements, so they are equal.
:::

If $\Phi$ is not reduced, then the proposition can fail. In $BC_1=\{\pm\alpha,\pm2\alpha\}$ with the base $\{\alpha\}$ the coroot of $2\alpha$ is $\frac12\alpha^\vee$. So $\{\alpha^\vee\}$ is not a base of the dual root system.

:::{prf:example} Bases of the classical root systems
:label: ex-classical-bases

We use the notation of {prf:ref}`ex-classical-root-systems`.

1. The following sets are bases, and in each case the positive roots are those of the vectors $e_i-e_j$ and $e_i+e_j$ with $i<j$, $e_i$, and $2e_i$ that are roots.
   $$
   \begin{aligned}
   A_n:&\quad\{e_i-e_{i+1}:1\leq i\leq n\},\\
   B_n\text{ and }BC_n:&\quad\{e_i-e_{i+1}:1\leq i<n\}\cup\{e_n\},\\
   C_n:&\quad\{e_i-e_{i+1}:1\leq i<n\}\cup\{2e_n\},\\
   D_n\ (n\geq2):&\quad\{e_i-e_{i+1}:1\leq i<n\}\cup\{e_{n-1}+e_n\}.
   \end{aligned}
   $$
   These sets are linearly independent, and the number of their elements is the dimension of the space. For $i<j$ the vector $e_i-e_j$ is a sum of vectors $e_k-e_{k+1}$. For $B_n$ and $BC_n$ we have $e_i=(e_i-e_n)+e_n$ and
   $e_i+e_j=(e_i-e_j)+2e_j$. For $C_n$ we have $2e_i=2(e_i-e_n)+2e_n$ and the same formula for $e_i+e_j$. For $D_n$ we have $e_i+e_j=(e_i-e_{n-1})+(e_j-e_n)+(e_{n-1}+e_n)$.
1. The Weyl group of $A_n$ is the symmetric group $S_{n+1}$ with $w(e_i)=e_{w(i)}$. The simple reflection of $e_i-e_{i+1}$ is the transposition $s_i=(i\ \,i+1)$. The root $e_i-e_j$ with $i<j$ lies in $N(w)$ if and only if $w(i)>w(j)$. So by
   {prf:ref}`thm-weyl-group-length`(3) the length of $w$ is the number of its *inversions*, that is, of the pairs $i<j$ with $w(i)>w(j)$. The longest element is the permutation $i\mapsto n+2-i$, and its length is $\frac12n(n+1)$. By {prf:ref}`thm-weyl-group-coxeter` the
   group $S_{n+1}$ has the presentation with the generators $s_1,\dots,s_n$ and the relations
   $$
   s_i^2=1,\qquad(s_is_{i+1})^3=1,\qquad(s_is_j)^2=1\ \text{ for }|i-j|\geq2.
   $$

:::

% history

According to Bourbaki, Cartan proved that every irreducible finite group generated by reflections
in a Euclidean space has a fundamental domain whose intersection with the sphere is a spherical
simplex, and Coxeter showed that the finite groups generated by reflections are, up to
isomorphism, the finite groups with a presentation as in {prf:ref}`thm-weyl-group-coxeter`, with
arbitrary integers $m_{\alpha\beta}$ (Historical Note to Chapters IV to VI, pp. 251–252 of
{cite}`BourbakiLie2002`).

The proof of the existence of bases by indecomposable elements is that of Serre (Chapter V,
Section 8 of {cite}`Serre1987Lie`), with small changes. The proofs that the simple reflections
generate the Weyl group and that this group permutes the bases transitively follow Humphreys
(Sections 1.4 and 1.5 of {cite}`Humphreys1990`). Bourbaki deduces these results from the theory of
hyperplanes and chambers: a base belongs to a chamber, and the Weyl group acts simply transitively
on the chambers (Chapter VI, § 1, nos. 5 and 6 of {cite}`BourbakiLie2002`). The proof of the
formula for the length follows Humphreys, who treats finite groups generated by reflections
without the condition of integrality (Sections 1.3 to 1.12 of {cite}`Humphreys1990`). Milne gives
a short account of bases and chambers (C.8 to C.25 of {cite}`Milne2017`).

% formalisation-note

In Mathlib bases are treated in the files `Base.lean` and `BaseExists.lean` of the folder `Mathlib/LinearAlgebra/RootSystem`, both by Oliver Nash.
A base is there a set of indices such that the roots and also the coroots of the set have the
property in {prf:ref}`def-root-system-base`, and {prf:ref}`prop-dual-base` is part of the proof that bases exist. So in Mathlib a root system has a base only
if it is reduced.

The following results were not found in Mathlib, but they are in Tau Ceti, by the Tau Ceti contributors, in the folder
`TauCeti/LinearAlgebra/RootSystem`: the indivisible roots in `Indivisible.lean`, the formula for the length in the folder `Inversions`, the simple
transitivity on the bases in `Weyl/Bases.lean`, the longest element in `LongestElement.lean`, the Coxeter presentation in
`Coxeter/Presentation.lean`, and dominant vectors in `FundamentalDomain.lean`. Part (2) of {prf:ref}`thm-dominant-vectors` is stated there for root systems
only if the numbers $\langle x,\alpha^\vee\rangle$ are integers. Without this condition it is proved for realizations of Cartan matrices, in `TauCeti/LinearAlgebra/Matrix/Cartan/Realization/Weyl/TitsCone.lean`. The symmetric group as a Coxeter group is in `TauCeti/GroupTheory/Perm/Coxeter.lean`.
