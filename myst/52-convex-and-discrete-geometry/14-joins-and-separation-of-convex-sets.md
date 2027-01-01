(sec-joins-and-separation-of-convex-sets)=
# Joins and separation of convex sets

Two disjoint nonempty convex sets in a vector space lie in two complementary convex sets, and in a real space of finite dimension they lie on different sides of a hyperplane that does not contain both of them. The first statement is Stone's theorem. It holds over every ordered field, and its proof rests on the join of two sets, the union of the segments from a point of one set to a point of the other. The second statement belongs to the theory of supporting and separating hyperplanes. In finite dimension the relative interiors decide which convex sets can be separated in this way.

For example, the segments from $(-1,0)$ to $(1,0)$ and from $(0,0)$ to $(0,1)$ in the plane have the common point $(0,0)$, but their relative interiors are disjoint. The horizontal axis separates them: the first segment lies on it, and the second one lies above it and is not contained in it. If the second segment starts at $(0,-1)$ instead, the relative interiors have the common point $(0,0)$, and no line separates the two segments, since it would have to contain both of them.

This page contains

* the convex join ({prf:ref}`def-convex-join`) with its properties ({prf:ref}`prop-properties-of-the-convex-join`), and the convex hull of a union ({prf:ref}`thm-convex-hull-of-a-union`);
* the lemma on two segments in a triangle ({prf:ref}`lem-segments-between-opposite-edges`), and Stone's theorem on complementary convex sets ({prf:ref}`thm-stone-separation-of-convex-sets`);
* separation, proper separation, and strict separation by linear functionals ({prf:ref}`def-proper-and-strict-separation`);
* in spaces of finite dimension, proper separation of a convex set from a point outside its relative interior ({prf:ref}`thm-proper-support`), supporting hyperplanes ({prf:ref}`cor-supporting-hyperplanes`), and the theorem that two nonempty convex sets are properly separated if and only if their relative interiors are disjoint ({prf:ref}`thm-proper-separation-of-convex-sets`);
* criteria for separation in topological vector spaces (Propositions {prf:ref}`prop-separation-from-a-set-with-interior-points` and {prf:ref}`prop-strict-separation-of-convex-sets`);
* disjoint convex sets that cannot be separated, or not strictly ({prf:ref}`ex-limits-of-separation`).

Convex sets and convex hulls are defined on [](#sec-convex-sets), and relative interiors on [](#sec-relative-interior). The separation theorems for an open convex set, and for a compact and a closed convex set, are Theorems {prf:ref}`thm-separation` and {prf:ref}`thm-locally-convex-separation`. For points $x$ and $y$ of a vector space over an ordered field $K$, $[x,y]=\{(1-t)x+ty:t\in K,\ 0\leq t\leq1\}$ is the segment between them.

(sec-convex-join)=
## The convex join

:::{prf:definition} Convex join
:label: def-convex-join

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $A$ and $B$ be subsets of $E$. The *convex join* of $A$ and $B$ is the set
$$
\operatorname{join}(A,B)=\bigcup_{a\in A,\,b\in B}[a,b].
$$
:::

:::{prf:proposition} Properties of the convex join
:label: prop-properties-of-the-convex-join

Let $E$ be a vector space over an ordered field $K$, and let $A$, $B$, and $C$ be subsets of $E$.

1. We have $\operatorname{join}(A,B)=\operatorname{join}(B,A)\subseteq\operatorname{conv}_K(A\cup B)$ and $\operatorname{join}(A,\emptyset)=\emptyset$. If $B$ is not empty, then $A\subseteq\operatorname{join}(A,B)$.
2. If $A$ and $B$ are convex, then $\operatorname{join}(A,B)$ is convex.
3. We have $\operatorname{join}(\operatorname{join}(A,B),C)=\operatorname{join}(A,\operatorname{join}(B,C))$.
:::

:::{prf:proof}
(1) This is clear, because $[a,b]=[b,a]$ contains $a$ and $b$ and is contained in every convex set that contains $a$ and $b$.

(2) Let $z_i=(1-t_i)a_i+t_ib_i$ with $a_i\in A$, $b_i\in B$, and $0\leq t_i\leq1$ for $i=1,2$. Let $p,q\geq0$ with $p+q=1$. Let $\lambda=p(1-t_1)+q(1-t_2)$ and $\mu=pt_1+qt_2$. Then $\lambda,\mu\geq0$ and $\lambda+\mu=1$. If $\lambda>0$, the point
$$
a=\lambda^{-1}(p(1-t_1)a_1+q(1-t_2)a_2)
$$
belongs to $A$, because $A$ is convex. If $\lambda=0$, then $p(1-t_1)=q(1-t_2)=0$, and we put $a=a_1$. In both cases $\lambda a=p(1-t_1)a_1+q(1-t_2)a_2$. In the same way there is $b\in B$ with $\mu b=pt_1b_1+qt_2b_2$. So $pz_1+qz_2=\lambda a+\mu b$ belongs to $[a,b]$.

(3) Let $z$ be a point of the left-hand side. Then $z=(1-s)((1-t)a+tb)+sc$ with $a\in A$, $b\in B$, $c\in C$, and $0\leq s,t\leq1$. Let $\mu=(1-s)t+s$. Then $\mu\geq0$ and $1-\mu=(1-s)(1-t)\geq0$. If $\mu=0$, then $z=a$, and $z\in[a,b]$, where $b\in\operatorname{join}(B,C)$ by (1). If $\mu>0$, then $y=\mu^{-1}((1-s)tb+sc)$ belongs to $[b,c]$, and $z=(1-\mu)a+\mu y$ belongs to $[a,y]$. So the left-hand side is contained in the right-hand side. By (1) and this inclusion for the sets $C$, $B$, and $A$,
$$
\operatorname{join}(A,\operatorname{join}(B,C))=\operatorname{join}(\operatorname{join}(C,B),A)\subseteq\operatorname{join}(C,\operatorname{join}(B,A))=\operatorname{join}(\operatorname{join}(A,B),C).
$$
:::

:::{prf:theorem} Convex hull of a union
:label: thm-convex-hull-of-a-union

Let $E$ be a vector space over an ordered field $K$.

1. If $A$ and $B$ are nonempty subsets of $E$, then $\operatorname{conv}_K(A\cup B)=\operatorname{join}(\operatorname{conv}_K(A),\operatorname{conv}_K(B))$. In particular the convex hull of the union of two nonempty convex sets is their convex join.
2. If $A$ is a nonempty subset of $E$ and $x\in E$, then $\operatorname{conv}_K(A\cup\{x\})$ is the union of the segments $[x,a]$ with $a\in\operatorname{conv}_K(A)$.
3. If $n\geq1$ and $A_1,\dots,A_n$ are nonempty convex subsets of $E$, then $\operatorname{conv}_K(A_1\cup\dots\cup A_n)$ is the set of the sums $\sum_{i=1}^nw_ia_i$ with $a_i\in A_i$, $w_i\in K$, $w_i\geq0$, and $\sum_{i=1}^nw_i=1$.
:::

:::{prf:proof}
(1) The convex sets $\operatorname{conv}_K(A)$ and $\operatorname{conv}_K(B)$ are not empty. So their convex join is convex and contains $A\cup B$ by {prf:ref}`prop-properties-of-the-convex-join`, and it contains $\operatorname{conv}_K(A\cup B)$. Conversely $\operatorname{conv}_K(A\cup B)$ is a convex set that contains $\operatorname{conv}_K(A)$ and $\operatorname{conv}_K(B)$, and so it contains the segments between their points.

(2) This is (1) for $B=\{x\}$, which is convex.

(3) Let $S$ be the set of these sums. It is contained in the convex hull by {prf:ref}`thm-convex-hull-combinations`. It contains every $A_i$, because the other sets are not empty and their points can have the weight $0$. It remains to show that $S$ is convex. Let $z=\sum_iw_ia_i$ and $z'=\sum_iw_i'a_i'$ be two sums as in the theorem, and let $p,q\geq0$ with $p+q=1$. Let $v_i=pw_i+qw_i'$. Then $v_i\geq0$ and $\sum_iv_i=1$. If $v_i>0$, let $b_i=v_i^{-1}(pw_ia_i+qw_i'a_i')$, which belongs to $A_i$. If $v_i=0$, then $pw_i=qw_i'=0$, and we put $b_i=a_i$. So $pz+qz'=\sum_iv_ib_i$ belongs to $S$.
:::

:::{prf:example} Convex joins
:label: ex-convex-joins

1. Let $a$, $b$, and $c$ be the vertices of a triangle in the plane. By {prf:ref}`thm-convex-hull-of-a-union` (2) the triangle is the convex join of $[a,b]$ and $\{c\}$. The convex join of the set $\{a,b\}$ and $\{c\}$ is the union of the two sides $[a,c]$ and $[b,c]$. It is not convex. So the convex hulls on the right-hand side of {prf:ref}`thm-convex-hull-of-a-union` (1) cannot be left out.
2. Neither set may be empty in {prf:ref}`thm-convex-hull-of-a-union` (1). If $A$ is not empty, $\operatorname{join}(A,\emptyset)=\emptyset$ is not the convex hull of $A\cup\emptyset$.
3. The convex join of two closed convex sets need not be closed. In $\mathbb{R}^2$ let $A$ be the line of the points $(0,y)$ with $y\in\mathbb{R}$, and let $p=(1,0)$. The points of $\operatorname{join}(A,\{p\})$ are the points $(t,(1-t)y)$ with $0\leq t\leq1$ and $y\in\mathbb{R}$. So $\operatorname{join}(A,\{p\})$ consists of $p$ and of all points $(x,y)$ with $0\leq x<1$. It is not closed, because $(1,1)$ belongs to its closure.
:::

(sec-complementary-convex-sets)=
## Complementary convex sets

:::{prf:lemma} Two segments in a triangle
:label: lem-segments-between-opposite-edges

Let $E$ be a vector space over an ordered field $K$, let $x,y,p,q\in E$, and let $z\in[x,y]$, $u\in[x,p]$, and $v\in[y,q]$.

1. The segment $[u,v]$ has a common point with $\operatorname{conv}_K(\{p,q,z\})$.
2. If $p=q$, then the segments $[u,v]$ and $[p,z]$ have a common point.
:::

:::{prf:proof}
(1) Let $z=ax+by$, $u=cx+(1-c)p$, and $v=dy+(1-d)q$ with $a,b\geq0$, $a+b=1$, and $0\leq c,d\leq1$. If $c=0$, then $u=p$ is a common point. If $d=0$, then $v=q$ is one. Let $c>0$ and $d>0$, and let $\delta=ad+bc$. Then $\delta>0$, because $a$ and $b$ are not both $0$. The point $w=\delta^{-1}(ad\,u+bc\,v)$ belongs to $[u,v]$, and
$$
\delta w=acd\,x+ad(1-c)p+bcd\,y+bc(1-d)q=cd\,z+ad(1-c)p+bc(1-d)q.
$$
The last three coefficients are nonnegative, and their sum is $cd+ad+bc-(a+b)cd=\delta$. So $w$ is a convex combination of $z$, $p$, and $q$, and it belongs to $\operatorname{conv}_K(\{p,q,z\})$ by {prf:ref}`thm-convex-hull-combinations`.

(2) If $p=q$, the convex hull in (1) is $[p,z]$.
:::

In item (2) let $x$, $y$, and $p$ be the vertices of a triangle. The segment between a point of the side $[x,p]$ and a point of the side $[y,p]$ meets the segment from $p$ to any point of the third side. In item (1) the four points can be the vertices of a tetrahedron. Then a segment between points of two opposite edges meets every triangle that is spanned by the other endpoints $p$ and $q$ of these edges and a point of $[x,y]$.

:::{prf:definition} Hemispace
:label: def-hemispace

Let $E$ be a vector space over an ordered field. A *hemispace* of $E$ is a convex subset $H$ of $E$ whose complement $E\setminus H$ is convex.
:::

The complement of a hemispace is a hemispace, and $\emptyset$ and $E$ are hemispaces.

:::{prf:theorem} Stone's theorem on complementary convex sets
:label: thm-stone-separation-of-convex-sets

Let $E$ be a vector space over an ordered field $K$.

1. Let $A$ and $B$ be disjoint convex subsets of $E$. There is a hemispace $H$ of $E$ with $A\subseteq H$ and $B\subseteq E\setminus H$.
2. Every convex subset of $E$ is the intersection of the hemispaces that contain it.
:::

:::{prf:proof}
(1) Let $\mathcal{F}$ be the set of all convex subsets of $E$ that are disjoint from $B$. If $\mathcal{C}$ is a nonempty chain in $\mathcal{F}$, two points of $\bigcup\mathcal{C}$ belong to one member of $\mathcal{C}$, and so does the segment between them. So $\bigcup\mathcal{C}$ is convex, and it is disjoint from $B$. By {prf:ref}`thm-zorn-lemma` (2) the set $A$ is contained in a maximal element $H$ of $\mathcal{F}$.

Suppose that $E\setminus H$ is not convex. Then there are $x,y\in E\setminus H$ and a point $z\in[x,y]$ with $z\in H$. In particular $H$ is not empty. The convex set $\operatorname{conv}_K(H\cup\{x\})$ is larger than $H$. Since $H$ is maximal, it contains a point $u$ of $B$. By {prf:ref}`thm-convex-hull-of-a-union` (2) there is $p\in H$ with $u\in[x,p]$. In the same way there are $v\in B$ and $q\in H$ with $v\in[y,q]$. By {prf:ref}`lem-segments-between-opposite-edges` (1) the segment $[u,v]$ has a common point with $\operatorname{conv}_K(\{p,q,z\})$. But $[u,v]\subseteq B$ and $\operatorname{conv}_K(\{p,q,z\})\subseteq H$, because $B$ and $H$ are convex. This contradicts $H\cap B=\emptyset$. So $H$ is a hemispace.

(2) Let $A$ be a convex subset of $E$, and let $x\in E\setminus A$. By (1) for $B=\{x\}$ there is a hemispace that contains $A$ and does not contain $x$.
:::

:::{prf:example} Hemispaces
:label: ex-hemispaces

1. Let $E$ be a vector space over an ordered field $K$, let $f\colon E\to K$ be a linear functional, and let $\alpha\in K$. The sets $\{x\in E:f(x)<\alpha\}$ and $\{x\in E:f(x)\leq\alpha\}$ and their complements are convex. So they are hemispaces.
2. The set $H$ of the points $(x,y)$ of $\mathbb{R}^2$ with $x>0$, or with $x=0$ and $y>0$, is a hemispace. For, let $a,b\in H$, and let $c$ be a point of $[a,b]$ different from $a$ and $b$. The first coordinates of $a$ and $b$ are nonnegative. If one of them is positive, the first coordinate of $c$ is positive. Otherwise the second coordinates of $a$ and $b$ are positive, and so is that of $c$. So $c\in H$. The same argument with opposite signs, and with second coordinates that are at most $0$, shows that the complement of $H$ is convex. The set $H$ is not open, since it contains $(0,1)$ but not the points $(-\varepsilon,1)$ with $\varepsilon>0$. It is not closed, since $(0,0)$ belongs to its closure. So neither $H$ nor its complement is open or closed, and neither is one of the sets $\{f<\alpha\}$ and $\{f\leq\alpha\}$ for a linear functional $f$.
3. Over other ordered fields there are such examples in dimension $1$. In the vector space $\mathbb{Q}$ over $\mathbb{Q}$ let $H$ be the set of all $x$ with $x<\sqrt2$. It is a hemispace. The linear functionals on $\mathbb{Q}$ are the maps $x\mapsto rx$ with $r\in\mathbb{Q}$. So each of the sets in (1) is empty, equal to $\mathbb{Q}$, or a half-line with a rational end point, and $H$ is none of them.
:::

(sec-proper-separation)=
## Proper separation in finite dimension

:::{prf:definition} Separation, proper separation, and strict separation
:label: def-proper-and-strict-separation

Let $E$ be a real vector space, let $C$ and $D$ be nonempty subsets of $E$, and let $f\colon E\to\mathbb{R}$ be a linear functional.

1. The functional $f$ *separates* $C$ from $D$ if $f(c)\leq f(d)$ for all $c\in C$ and $d\in D$.
2. It *properly separates* $C$ from $D$ if moreover $f(c)<f(d)$ for at least one $c\in C$ and one $d\in D$.
3. It *strictly separates* $C$ from $D$ if there are real numbers $\alpha<\beta$ with $f(c)\leq\alpha$ and $f(d)\geq\beta$ for all $c\in C$ and $d\in D$.

The functional $f$ separates $C$ and $D$, in either order, if it separates $C$ from $D$ or $D$ from $C$, and in the same way for proper and for strict separation. If $E$ is a real topological vector space, the sets $C$ and $D$ are *separated* if there is a continuous linear functional $f\neq0$ on $E$ that separates them, and they are *properly separated*, or *strictly separated*, if there is a continuous linear functional on $E$ that separates them in this sense.
:::

If $f$ separates $C$ from $D$, then $-f$ separates $D$ from $C$, and the same holds for proper and for strict separation. A functional $f$ separates $C$ from $D$ if and only if there is $\alpha\in\mathbb{R}$ with $f\leq\alpha$ on $C$ and $f\geq\alpha$ on $D$: since $C$ and $D$ are not empty, the supremum of $f$ on $C$ is such a number. The separation is not proper if and only if $f$ is constant on $C\cup D$. So, for $f\neq0$, proper separation means that the two sets lie on different sides of a hyperplane $\{f=\alpha\}$ that does not contain both of them. The zero functional separates all sets, but it separates no sets properly. Strict separation is also called strong separation. The word strict is then used for the weaker condition that $f<\alpha$ on $C$ and $f>\alpha$ on $D$ for some $\alpha$.

On a real normed space of finite dimension every linear functional $f$ is continuous, because the norm $\|x\|+|f(x)|$ is equivalent to $\|x\|$ by {prf:ref}`thm-finite-dimensional-norms`.

:::{prf:theorem} Proper separation from a point
:label: thm-proper-support

Let $E$ be a real normed space of finite dimension, let $C\subseteq E$ be a nonempty convex set, and let $x\in E$. Then $x\notin\operatorname{ri}(C)$ if and only if there is a linear functional $f$ on $E$ with $f(c)\leq f(x)$ for all $c\in C$ and $f(c)<f(x)$ for at least one $c\in C$. In other words, $x\notin\operatorname{ri}(C)$ if and only if $C$ and $\{x\}$ are properly separated.
:::

:::{prf:proof}
Suppose that such a functional $f$ exists and that $x\in\operatorname{ri}(C)$. The affine map $g(y)=f(x)-f(y)$ is nonnegative on $C$, and $g(x)=0$. By {prf:ref}`prop-extension-beyond-relative-interior-points` (2) we have $g(c)=0$ for all $c\in C$, a contradiction.

Conversely let $x\notin\operatorname{ri}(C)$. Let $V$ be the direction of $\operatorname{aff}(C)$, and let $c_0\in C$, so that $\operatorname{aff}(C)=c_0+V$ by {prf:ref}`prop-affine-subspaces-and-directions` (1).

Suppose first that $x\notin\operatorname{aff}(C)$. Then $x-c_0\notin V$. By {prf:ref}`prop-extension-of-linear-functionals` (2) there is a linear functional $f$ on $E$ with $f(x-c_0)=1$ and $f(v)=0$ for all $v\in V$. For every $c\in C$ we have $c-c_0\in V$, and so $f(c)=f(c_0)=f(x)-1$.

Now let $x\in\operatorname{aff}(C)$. Then $\operatorname{aff}(C)=x+V$. The set $U=\{v\in V:x+v\in\operatorname{ri}(C)\}$ is open in $V$, because $\operatorname{ri}(C)$ is open in $\operatorname{aff}(C)$. It is convex by {prf:ref}`thm-segments-into-the-relative-interior`, it is not empty by {prf:ref}`thm-existence-of-relative-interior-points`, and $0\notin U$. By {prf:ref}`thm-locally-convex-separation` (1), for the space $V$ and the sets $U$ and $\{0\}$, there is a linear functional $g$ on $V$ with $g(v)<g(0)=0$ for all $v\in U$. By {prf:ref}`prop-extension-of-linear-functionals` (1) it is the restriction of a linear functional $f$ on $E$. So $f(c)<f(x)$ for all $c\in\operatorname{ri}(C)$. The functional $f$ is continuous by {prf:ref}`thm-finite-dimensional-norms`, and $C\subseteq\overline{\operatorname{ri}(C)}$ by {prf:ref}`cor-relative-interior-and-closure` (1). So $f(c)\leq f(x)$ for all $c\in C$. The inequality is strict for the points of the nonempty subset $\operatorname{ri}(C)$ of $C$.
:::

:::{prf:corollary} Supporting hyperplanes
:label: cor-supporting-hyperplanes

Let $E$ be a real normed space of finite dimension, let $C\subseteq E$ be a nonempty convex set, and let $x\in\overline{C}$. A *supporting hyperplane* of $C$ at $x$ is a set $\{y\in E:f(y)=f(x)\}$, where $f\neq0$ is a linear functional on $E$ with $f(c)\leq f(x)$ for all $c\in C$.

1. There is a supporting hyperplane of $C$ at $x$ that does not contain $C$ if and only if $x\in\operatorname{rbd}(C)$.
2. There is a supporting hyperplane of $C$ at $x$ if and only if $x\notin\operatorname{int}(C)$.
:::

:::{prf:proof}
(1) A supporting hyperplane $\{y\in E:f(y)=f(x)\}$ does not contain $C$ if and only if $f(c)<f(x)$ for some $c\in C$, and this condition implies $f\neq0$. So by {prf:ref}`thm-proper-support` there is such a hyperplane if and only if $x\notin\operatorname{ri}(C)$. Since $x\in\overline{C}$, this means that $x\in\operatorname{rbd}(C)$, by {prf:ref}`prop-properties-of-the-relative-interior` (6).

(2) Suppose that $x\in\operatorname{int}(C)$ and that $f$ is a linear functional with $f(c)\leq f(x)$ for all $c\in C$. For every $v\in E$ there is $t>0$ with $x+tv\in C$ and $x-tv\in C$. So $tf(v)\leq0$ and $-tf(v)\leq0$, and $f(v)=0$. Therefore $f=0$, and $C$ has no supporting hyperplane at $x$.

Let $x\notin\operatorname{int}(C)$. If $x\notin\operatorname{ri}(C)$, there is a supporting hyperplane by (1). Let $x\in\operatorname{ri}(C)$. Then $\operatorname{aff}(C)\neq E$, because otherwise $\operatorname{ri}(C)=\operatorname{int}(C)$. So the direction $V$ of $\operatorname{aff}(C)$ is not $E$. By {prf:ref}`prop-extension-of-linear-functionals` (2) there is a linear functional $f\neq0$ on $E$ that vanishes on $V$. It is constant on $\operatorname{aff}(C)$, and $f(c)=f(x)$ for all $c\in C$.
:::

A supporting hyperplane of $C$ at $x$ contains the point $x$ of $\overline{C}$. On [](#sec-support-functions) a supporting hyperplane is given by its normal vector, and then it need not contain a point of $\overline{C}$.

:::{prf:theorem} Proper separation and relative interiors
:label: thm-proper-separation-of-convex-sets

Let $E$ be a real normed space of finite dimension, and let $C$ and $D$ be nonempty convex subsets of $E$. Then $C$ and $D$ are properly separated if and only if $\operatorname{ri}(C)\cap\operatorname{ri}(D)=\emptyset$. In particular two disjoint nonempty convex subsets of $E$ are properly separated.
:::

:::{prf:proof}
Let $W=C-D=\{c-d:c\in C,\ d\in D\}$. This is the sum of $C$ and $-D$, so it is convex by {prf:ref}`prop-sum-convex`, and it is not empty. By {prf:ref}`thm-relative-interior-of-an-affine-image` (2) we have
$$
\operatorname{ri}(W)=\operatorname{ri}(C)-\operatorname{ri}(D).
$$
So $\operatorname{ri}(C)$ and $\operatorname{ri}(D)$ are disjoint if and only if $0\notin\operatorname{ri}(W)$. By {prf:ref}`thm-proper-support` this holds if and only if there is a linear functional $f$ on $E$ with $f(w)\leq0$ for all $w\in W$ and $f(w)<0$ for at least one $w\in W$. These conditions say that $f(c)\leq f(d)$ for all $c\in C$ and $d\in D$, with a strict inequality for at least one pair. So they say that $f$ properly separates $C$ from $D$. Linear functionals on $E$ are continuous by {prf:ref}`thm-finite-dimensional-norms`. So such a functional exists if and only if $C$ and $D$ are properly separated, since we can replace $f$ by $-f$.

If $C$ and $D$ are disjoint, their relative interiors are disjoint by {prf:ref}`prop-properties-of-the-relative-interior` (2).
:::

(sec-separation-in-topological-vector-spaces)=
## Separation in topological vector spaces

In a space of infinite dimension the relative interior of a nonempty convex set can be empty, and two disjoint convex sets need not be separated ({prf:ref}`ex-limits-of-separation`). There is a criterion of the same form if one of the sets has interior points.

:::{prf:proposition} Separation from a set with interior points
:label: prop-separation-from-a-set-with-interior-points

Let $E$ be a real topological vector space, and let $C$ and $D$ be nonempty convex subsets of $E$ such that $\operatorname{int}(C)$ is not empty. Then $C$ and $D$ are properly separated if and only if $\operatorname{int}(C)\cap D=\emptyset$.
:::

:::{prf:proof}
Let $\operatorname{int}(C)\cap D=\emptyset$. The open set $\operatorname{int}(C)$ is convex by {prf:ref}`prop-interior-and-closure-of-convex-sets` (1). By {prf:ref}`thm-locally-convex-separation` (1) there are a continuous linear functional $f$ and $\alpha\in\mathbb{R}$ with $f<\alpha$ on $\operatorname{int}(C)$ and $f\geq\alpha$ on $D$. The set $C$ is contained in the closure of $\operatorname{int}(C)$ by {prf:ref}`prop-interior-and-closure-of-convex-sets` (2). So $f\leq\alpha$ on $C$, and $f$ properly separates $C$ from $D$.

Conversely let $f$ be a continuous linear functional that properly separates $C$ from $D$. This is no restriction, since we can replace $f$ by $-f$. Suppose that there is $z\in\operatorname{int}(C)\cap D$. Then $f(c)\leq f(z)$ for all $c\in C$. For every $v\in E$ there is $t>0$ such that $z+tv$ and $z-tv$ belong to $C$, because scalar multiplication and addition are continuous. So $tf(v)\leq0$ and $-tf(v)\leq0$, and $f(v)=0$. Hence $f=0$, but the zero functional separates no sets properly.
:::

:::{prf:proposition} Criterion for strict separation
:label: prop-strict-separation-of-convex-sets

Let $E$ be a real locally convex space, and let $C$ and $D$ be nonempty convex subsets of $E$. Then $C$ and $D$ are strictly separated if and only if $0$ does not belong to the closure of $C-D=\{c-d:c\in C,\ d\in D\}$. If $E$ is a normed space, this means that $\|c-d\|\geq\varepsilon$ for some $\varepsilon>0$ and all $c\in C$ and $d\in D$.
:::

:::{prf:proof}
Let $f$ be a continuous linear functional, and let $\alpha<\beta$ with $f\leq\alpha$ on $C$ and $f\geq\beta$ on $D$. This is no restriction, since we can replace $f$ by $-f$. Then $f\leq\alpha-\beta<0$ on $C-D$, and by continuity on the closure of $C-D$. So $0$ does not belong to it.

Conversely suppose that $0$ does not belong to the closure $W$ of $C-D$. The set $C-D$ is the sum of the convex sets $C$ and $-D$, so it is convex by {prf:ref}`prop-sum-convex`, and $W$ is convex by {prf:ref}`prop-interior-and-closure-of-convex-sets` (1). By {prf:ref}`thm-locally-convex-separation` (2), for the compact set $\{0\}$ and the closed set $W$, there are a continuous linear functional $f$ and $\gamma>0$ with $f(w)>\gamma$ for all $w\in W$. So $f(d)+\gamma\leq f(c)$ for all $c\in C$ and $d\in D$. Since $C$ and $D$ are not empty, $\alpha=\sup_{d\in D}f(d)$ is a real number, and $f\geq\alpha+\gamma$ on $C$. So $f$ strictly separates $D$ from $C$.
:::

The criterion is satisfied if $C$ and $D$ are disjoint, $C$ is compact, and $D$ is closed. This case is {prf:ref}`thm-locally-convex-separation` (2). It is not enough that $C$ and $D$ are disjoint and closed.

:::{prf:example} Disjoint convex sets that are not separated
:label: ex-limits-of-separation

1. In $\mathbb{R}^2$ let $C$ be the set of all $(x,y)$ with $x>0$ and $xy\geq1$, and let $D$ be the set of all $(x,y)$ with $y\leq0$. The two sets are disjoint, and $D$ is closed and convex. The set $C$ is closed, because it is given by the inequalities $x\geq0$ and $xy\geq1$. It is convex. For, let $(x_1,y_1),(x_2,y_2)\in C$, and let $p,q\geq0$ with $p+q=1$. The product of the two positive numbers $x_1y_2$ and $x_2y_1$ is at least $1$, so their sum is at least $2$. Therefore
   $$
   (px_1+qx_2)(py_1+qy_2)=p^2x_1y_1+q^2x_2y_2+pq(x_1y_2+x_2y_1)\geq p^2+q^2+2pq=1.
   $$
   The functional $(x,y)\mapsto y$ properly separates $D$ from $C$. But $C$ and $D$ are not strictly separated by {prf:ref}`prop-strict-separation-of-convex-sets`, because the points $(n,\frac1n)\in C$ and $(n,0)\in D$ have the distance $\frac1n$ for every integer $n\geq1$. There is not even a linear functional $f$ with $f<\alpha$ on $D$ and $f>\alpha$ on $C$ for some $\alpha\in\mathbb{R}$. For, such a functional is bounded above on $D$, so $f(x,y)=by$ with $b\geq0$. Then $f(0,0)=0<\alpha$, but $f(n,\frac1n)=\frac bn$ is not greater than $\alpha$ if $n$ is large.
2. Let $E=\mathbb{R}[t]$ be the real vector space of the polynomials in $t$, and let $P$ be the set of the nonzero polynomials whose leading coefficient is positive. The sets $P$ and $\{0\}$ are disjoint. The set $P$ is convex, and so is its complement, which consists of $0$ and of the nonzero polynomials with a negative leading coefficient. So $P$ is a hemispace. We show that no linear functional $f\neq0$ on $E$ separates $P$ and $\{0\}$ in either order. No topology is needed for this statement. Let $f$ be a linear functional that separates them. We may replace $f$ by $-f$, and so we assume that $f(p)\geq0$ for all $p\in P$. Let $g\in E$, and let $n$ be greater than the degree of $g$. For every real number $s$ the polynomial $t^n+sg$ belongs to $P$, so $f(t^n)+sf(g)\geq0$. This holds for all $s$, and so $f(g)=0$. Hence $f=0$. So $P$ does not even lie on one side of a hyperplane. For, if a linear functional $f$ is bounded below on $P$, then $f\geq0$ on $P$, because $sp\in P$ for all $p\in P$ and all real numbers $s>0$. We have seen that then $f=0$.
3. Let $E$ be a real normed space with a dense linear subspace $L\neq E$, and let $x\in E\setminus L$. For example, $E$ is the space $\ell^2$ of the square-summable real sequences, $L$ is the set of the sequences with finitely many nonzero terms, and $x=(1,\frac12,\frac14,\dots)$. The sets $L$ and $x+L$ are convex and disjoint. Let $f$ be a continuous linear functional that separates $L$ and $x+L$. We may replace $f$ by $-f$, and so we assume that $f(y)\leq f(x)$ for all $y\in L$. For $y\in L$ and $s\in\mathbb{R}$ we get $sf(y)\leq f(x)$, and so $f(y)=0$. Since $L$ is dense, $f=0$. So no continuous linear functional except $0$ separates $L$ and $x+L$. A linear functional that is not continuous can separate them strictly: by {prf:ref}`prop-extension-of-linear-functionals` (2) there is one with the value $0$ on $L$ and the value $1$ on $x+L$.
:::

By {prf:ref}`thm-proper-separation-of-convex-sets` there are no examples such as (2) and (3) in spaces of finite dimension.

% history

Fenchel's lectures of 1951, of which notes appeared in 1953, contain several results of this page for subsets of $\mathbb{R}^n$. They describe the convex hull of the union of two convex sets by the segments between their points (Chapter II, Section 2, property 7 of {cite}`Fenchel1953`). They derive the supporting hyperplanes at the points of the relative boundary from the normal cone (Chapter II, Section 5, remark after property 25 of {cite}`Fenchel1953`), and they contain a separation theorem for two convex sets without a common relatively interior point (Chapter II, Section 6, property 28 of {cite}`Fenchel1953`). The proof there moves one of the sets towards one of its relatively interior points, separates the smaller sets, and takes a limit of the hyperplanes.

Chepoi reports that Kakutani and Tukey proved that two disjoint convex sets of a linear space lie in complementary convex sets, and that Stone proved a similar result for ideals in distributive lattices. Chepoi also reports that Ellis was the first to consider this separation property in abstract convexity spaces, and calls a property of the same kind as the lemma on two segments in a triangle the Pasch axiom: the segments from two vertices of a triangle to points of the opposite sides meet (Sections 1 and 2 of {cite}`Chepoi2024`). Díaz Millán and Roshchina state the theorem for real vector spaces as a lemma of Stone (Lemma 4.8 of {cite}`DiazMillanRoshchina2023`). We have not seen the original papers.

{prf:ref}`thm-convex-hull-of-a-union` (3) is, for real vector spaces, a lemma in the notes of Border on convex hulls (Lemma 2.1.6(1) of {cite}`Border2019Hulls`). The notes of Border on separation contain {prf:ref}`thm-proper-separation-of-convex-sets` and, for points of the set, {prf:ref}`thm-proper-support`, both in $\mathbb{R}^n$ (Theorems 10 and 11 of {cite}`Border2016`). The separation of two sets is reduced there, as on this page, to the separation of $0$ from the difference of the sets. The formula for the relative interior of a difference is quoted there from Rockafellar's book of 1970 {cite:p}`Rockafellar1970` (Proposition 18 of {cite}`Border2016`).

{prf:ref}`ex-limits-of-separation` (2) is a special case of an example in the paper of Díaz Millán and Roshchina. They take a basis of a space of infinite dimension, with a total order without a greatest element, and the set of the vectors whose last nonzero coordinate is positive (Example 4.3 of {cite}`DiazMillanRoshchina2023`). They write that the example was published by Klee {cite:p}`Klee1951` and that, according to their referee, it can be attributed to Day.

% formalisation-note

In Mathlib the convex join is in `Mathlib/Analysis/Convex/Join.lean`, and Stone's theorem with the lemma on two segments is in `Mathlib/Analysis/Convex/StoneSeparation.lean`, both by Yaël Dillies. The proofs of these results on this page are close to the formal ones. The separation theorems of Mathlib for sets with interior points are in `Mathlib/Analysis/LocallyConvex/Separation.lean`. The library Tau Ceti contains the proper separation of a point from a convex set in finite dimension, in `TauCeti/Analysis/Convex/Separation.lean`. The theorem on two convex sets with disjoint relative interiors, the criterion for strict separation, and the examples of this page were not found in the two libraries.
