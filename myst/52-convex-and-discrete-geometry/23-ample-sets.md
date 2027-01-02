(sec-ample-sets)=
# Ample sets

A subset of a real topological vector space is ample if the convex hull of each of its connected components is the whole space. So every component has to reach around every point of the space. For example, the complement of a line in $\mathbb{R}^3$ is ample. The complement of a plane is not, because its two components are open half-spaces, which are convex.

Ample sets are used in the method of convex integration, which constructs maps whose derivatives satisfy given conditions. There every point of the space has to be the average of a loop that stays in one component of an open set, and this is possible if the set is ample. The complement of a subspace of codimension at least $2$ is the case that is needed for immersions
of a manifold into a manifold of larger dimension.

This page contains the following statements.

* {prf:ref}`def-ample-set` and {prf:ref}`prop-operations-on-ample-sets`: ample sets and the operations that preserve them.
* {prf:ref}`thm-complements-of-affine-subspaces`: the affine subspaces whose complements are ample.
* {prf:ref}`ex-ample-sets`: the line, complements of countable sets and of balls, and linearly independent vectors.
* {prf:ref}`prop-points-surrounded-by-an-open-set`: points in the convex hull of an open set.
* {prf:ref}`thm-averages-of-loops`: averages of loops in an open connected set.

Throughout, $F$ and $G$ are real topological vector spaces ({prf:ref}`def-topological-vector-space`), and $\operatorname{conv}S$ is the convex hull of a set $S$ ({prf:ref}`def-convex-hull`). The connected components of a subset of $F$ are those of the subspace ({prf:ref}`def-connected-component`).

(sec-ample-sets-and-complements-of-subspaces)=
## Ample sets and complements of subspaces

:::{prf:definition} Ample sets
:label: def-ample-set

A subset $S$ of $F$ is *ample* if $\operatorname{conv}C=F$ for every connected component $C$ of $S$.
:::

The empty set has no connected components, so it is ample. For a nonempty set the condition does not only say that $\operatorname{conv}S=F$.

:::{prf:proposition} Operations on ample sets
:label: prop-operations-on-ample-sets

1. The sets $\emptyset$ and $F$ are ample in $F$.
1. The union of every family of ample subsets of $F$ is ample.
1. Let $T\colon F\to G$ be a bijective affine map such that $T$ and $T^{-1}$ are continuous. A set $S\subseteq F$ is ample if and only if $T(S)$ is ample in $G$. In particular $S$ is ample if and only if $x+aS$ is ample, for all $x\in F$ and all real $a\ne0$.
1. Let $q\colon F\to G$ be a continuous, open, and surjective linear map. A set $S\subseteq G$ is ample in $G$ if and only if $q^{-1}(S)$ is ample in $F$.
:::

:::{prf:proof}
(1) The space $F$ is path-connected, because $t\mapsto(1-t)x+ty$ is a path from $x$ to $y$. So it is connected ({prf:ref}`prop-path-connected-spaces`(1)), and its only component is $F$.

(2) Let $S$ be the union of the ample sets $S_i$, and let $C$ be a component of $S$. We choose $x\in C$ and $i$ with $x\in S_i$. By {prf:ref}`prop-connected-components`(5) the component of $x$ in $S_i$ is contained in $C$. So $\operatorname{conv}C=F$.

(3) The map $T$ is a homeomorphism, so it maps the components of $S$ onto the components of $T(S)$. Affine maps take convex combinations to convex combinations, and so $T(\operatorname{conv}C)=\operatorname{conv}T(C)$ for every $C\subseteq F$ by {prf:ref}`thm-convex-hull-combinations`.

(4) Let $N$ be the kernel of $q$, and let $C$ be a component of $S$. We show that $q^{-1}(C)$ is a component of $q^{-1}(S)$. Suppose that $q^{-1}(C)$ is the union of two disjoint nonempty relatively open subsets $U_1$ and $U_2$. The sets $x+N$ are connected, so each of them that lies in $q^{-1}(C)$ is contained in $U_1$ or in $U_2$. Hence
$q(U_1)$ and $q(U_2)$ are disjoint. They cover $C$. Let $U_i=q^{-1}(C)\cap W_i$ with $W_i$ open. If $q(w)\in C$ for some $w\in W_i$, then $w\in U_i$, and so $q(U_i)=C\cap q(W_i)$. Since $q$ is open, this is a relatively open subset of $C$, which contradicts the connectedness of $C$ ({prf:ref}`prop-connected-criteria`). So
$q^{-1}(C)$ is connected. If $D\subseteq q^{-1}(S)$ is connected and contains $q^{-1}(C)$, then $q(D)$ is a connected subset of $S$ that contains $C$ ({prf:ref}`thm-connected-image`). So $q(D)=C$ and $D=q^{-1}(C)$.

The sets $q^{-1}(C)$ cover $q^{-1}(S)$, and so these are all its components. The set $H=\operatorname{conv}q^{-1}(C)$ satisfies $H+N=H$, because $q^{-1}(C)+N=q^{-1}(C)$. So $H=q^{-1}(q(H))=q^{-1}(\operatorname{conv}C)$, and $H=F$ if and only if $\operatorname{conv}C=G$.
:::

A *hyperplane* is an affine subspace $x+E$ of $F$ whose direction $E$ has codimension $1$, that is, $\dim F/E=1$.

:::{prf:theorem} Complements of affine subspaces
:label: thm-complements-of-affine-subspaces

Let $A$ be a nonempty affine subspace of $F$ with the direction $E$.

1. If $\dim F/E\ge2$, then $F\setminus A$ is path-connected and ample.
1. If $A$ is a closed hyperplane, then $F\setminus A$ has two connected components. They are open half-spaces, and $F\setminus A$ is not ample.
1. If $A$ is a hyperplane that is not closed, then $F\setminus A$ is connected and ample.

So $F\setminus A$ is ample if and only if $A$ is not a closed hyperplane.
:::

:::{prf:proof}
By {prf:ref}`prop-operations-on-ample-sets`(3) we may suppose that $A=E$ is a linear subspace. Let $E\ne F$. For $y\in E$ and $x\in F\setminus E$ the points $y+x$ and $y-x$ do not belong to $E$, and $y=\frac12(y+x)+\frac12(y-x)$. So $\operatorname{conv}(F\setminus E)=F$, and $F\setminus E$ is ample if it is connected.

(1) Let $x,y\in F\setminus E$. Suppose first that the classes of $x$ and $y$ in $F/E$ are linearly independent. Then $(1-t)x+ty\in E$ would imply $1-t=0$ and $t=0$, so the segment from $x$ to $y$ does not meet $E$, and it is a path in $F\setminus E$. If the classes are linearly dependent, we choose $z\in F$ whose class is not a multiple of the class of
$x$. This is possible, because $\dim F/E\ge2$. The class of $y$ is a nonzero multiple of the class of $x$. So the segments from $x$ to $z$ and from $z$ to $y$ do not meet $E$. Hence $F\setminus E$ is path-connected, and it is connected by {prf:ref}`prop-path-connected-spaces`(1).

Let now $\dim F/E=1$. We choose $x_0\in F\setminus E$. There is a unique linear form $f$ on $F$ with the kernel $E$ and $f(x_0)=1$. The sets $U_+=\{x:f(x)>0\}$ and $U_-=\{x:f(x)<0\}$ are convex, and so they are connected. Their union is $F\setminus E$.

(2) Let $E$ be closed. By {prf:ref}`prop-balanced-neighbourhoods` there is a balanced neighbourhood $V$ of $0$ such that $x_0+V$ does not meet $E$. If $v\in V$ and $|f(v)|\ge1$, then $-f(v)^{-1}v\in V$, and $x_0-f(v)^{-1}v\in E$, which is impossible. So $|f|<1$ on $V$. Hence $|f|<\varepsilon$ on $\varepsilon V$ for every $\varepsilon>0$, and $f$ is
continuous. So $U_+$ and $U_-$ are open half-spaces. They are the components of $F\setminus E$ by {prf:ref}`prop-connected-components`(6), because they are connected and relatively clopen in $F\setminus E$. Since $\operatorname{conv}U_+=U_+\ne F$, the set $F\setminus E$ is not ample.

(3) The closure of $E$ is a linear subspace, because the vector operations are continuous. If $E$ is not closed, then its closure is $F$, since $\dim F/E=1$. So $x_0+E$ is dense in $F$, and it is contained in $U_+$. Hence $U_+\subseteq F\setminus E\subseteq\overline{U_+}$, and $F\setminus E$ is connected by
{prf:ref}`prop-connected-closure`.

If $A=F$, then $F\setminus A$ is empty, and so it is ample. This gives the last assertion.
:::

In a Hausdorff space of finite dimension every subspace is closed. There the complement of a nonempty affine subspace is ample if and only if the codimension of the subspace is not $1$.

:::{prf:example} Ample sets
:label: ex-ample-sets

1. A subset of $\mathbb{R}$ is ample if and only if it is $\emptyset$ or $\mathbb{R}$.
1. If $\dim F\ge2$ and $S\subseteq F$ is countable, then $F\setminus S$ is path-connected and ample.
1. For $n\ge2$ the set $\{x\in\mathbb{R}^n:|x|>1\}$ is ample. No nonempty bounded subset of $\mathbb{R}^n$ is ample if $n\ge1$.
1. Let $1\le k\le n$, and let $v_1,\dots,v_{k-1}\in\mathbb{R}^n$ be linearly independent. The set of all $v\in\mathbb{R}^n$ such that $v_1,\dots,v_{k-1},v$ are linearly independent is ample if and only if $k<n$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-connected-subsets-line` the components of a subset of $\mathbb{R}$ are intervals, and so they are convex.

(2) Let $x,y\in F\setminus S$ with $x\ne y$, and let $z\in F$ be such that $x-y$ and $z$ are linearly independent. For $t\in\mathbb{R}$ let $P_t$ be the union of the segments from $x$ to $\frac12(x+y)+tz$ and from there to $y$. For $t\ne t'$ the sets $P_t$ and $P_{t'}$ have only the points $x$ and $y$ in common. So only countably many of the sets $P_t$ contain a
point of $S$, and there is a path from $x$ to $y$ in $F\setminus S$. Let $s\in S$ and $v\ne0$. Since $S$ is countable, there is a real $t$ such that $s+tv$ and $s-tv$ do not belong to $S$. So $s$ belongs to $\operatorname{conv}(F\setminus S)$.

(3) The map $x\mapsto(1+|x|^{-1})x$ from $\mathbb{R}^n\setminus\{0\}$ to $\{x:|x|>1\}$ is continuous and surjective. So the second set is path-connected by {prf:ref}`thm-complements-of-affine-subspaces`(1) and {prf:ref}`prop-path-connected-spaces`(2). If $|y|\le1$, we choose $v$ with $|v|=3$. Then $|y+v|>1$ and $|y-v|>1$, and $y$ is the midpoint of $y+v$ and
$y-v$. The convex hull of a bounded set is bounded.

(4) The set is the complement of the linear subspace generated by $v_1,\dots,v_{k-1}$. This subspace is closed ({prf:ref}`thm-finite-dimensional-norms`), and its codimension is $n-k+1$. This number is $1$ if and only if $k=n$.
:::

Item (4) is the reason why ample sets occur for immersions. The derivative of an immersion of $\mathbb{R}^k$ into $\mathbb{R}^n$ is injective at every point. If all but one of its columns are kept, the remaining column may be any element of a set as in (4), and this set is ample if $n>k$.

(sec-averages-of-loops)=
## Averages of loops

:::{prf:proposition} Points in the convex hull of an open set
:label: prop-points-surrounded-by-an-open-set

Let $U$ be an open subset of $\mathbb{R}^n$, and let $x\in\operatorname{conv}U$. There are affinely independent points $p_0,\dots,p_n\in U$ and numbers $w_0,\dots,w_n>0$ with $\sum_iw_i=1$ and $x=\sum_iw_ip_i$. The point $x$ is an interior point of $\operatorname{conv}\{p_0,\dots,p_n\}$.
:::

:::{prf:proof}
By {prf:ref}`thm-caratheodory` there are affinely independent points $q_0,\dots,q_m\in U$ with $m\le n$ and $x=\sum_iw_iq_i$, where $w_i>0$ and $\sum_iw_i=1$. Let $r=n-m$. We choose $v_1,\dots,v_r\in\mathbb{R}^n$ such that these vectors and the vectors $q_i-q_0$ for $1\le i\le m$ form a basis of $\mathbb{R}^n$. Since $U$ is open, there is $\delta>0$ such that
the points

$$
q_0'=q_0-\delta(v_1+\dots+v_r),\qquad q_j'=q_0+\delta v_j\quad(1\le j\le r)
$$

belong to $U$. Their sum is $(r+1)q_0$. So $x=\sum_{i=1}^mw_iq_i+\sum_{j=0}^r\frac{w_0}{r+1}q_j'$ is a combination with positive weights of the $n+1$ points $q_1,\dots,q_m,q_0',\dots,q_r'$. The least affine subspace that contains these points also contains $q_0$. So its direction contains all vectors $q_i-q_0$ and $v_j$, and it is $\mathbb{R}^n$. As
$n+1$ points that are not contained in a proper affine subspace of $\mathbb{R}^n$, they are affinely independent.

Every $y\in\mathbb{R}^n$ can be written in exactly one way as $y=\sum_i\lambda_i(y)p_i$ with $\sum_i\lambda_i(y)=1$, and the functions $\lambda_i$ are affine. So they are continuous, and the set of all $y$ with $\lambda_i(y)>0$ for all $i$ is open. It contains $x$, and it is contained in $\operatorname{conv}\{p_0,\dots,p_n\}$.
:::

It is important that $U$ is open. The centre of a square is an interior point of the convex hull of the four vertices, but it is not a combination with positive weights of three of them.

:::{prf:theorem} Averages of loops
:label: thm-averages-of-loops

Let $U$ be an open and connected subset of $\mathbb{R}^n$, let $c\in U$, and let $x\in\operatorname{conv}U$. There is a continuous map $\gamma\colon[0,1]\to U$ with $\gamma(0)=\gamma(1)=c$ and

$$
\int_0^1\gamma(t)\,dt=x.
$$

In particular, if $S$ is an open and ample subset of $\mathbb{R}^n$, then for every $c\in S$ and every $x\in\mathbb{R}^n$ there is a loop in $S$ with the base point $c$ and the average $x$.
:::

:::{prf:proof}
Let $p_0,\dots,p_n\in U$ and $w_0,\dots,w_n>0$ be as in {prf:ref}`prop-points-surrounded-by-an-open-set`, and let $\lambda_i$ be the affine functions with $y=\sum_i\lambda_i(y)p_i$ and $\sum_i\lambda_i(y)=1$ for $y\in\mathbb{R}^n$. Then $\lambda_i(x)=w_i>0$. The set $U$ is path-connected by
{prf:ref}`thm-locally-path-connected-components`(3). So there is a continuous map $\sigma\colon[0,1]\to U$ with $\sigma(0)=\sigma(1)=c$ and $\sigma(t_i)=p_i$ for some numbers $0<t_0<\dots<t_n<1$. Let $m=\int_0^1\sigma(t)\,dt$.

For $0<\varepsilon<1$ let $x_\varepsilon=(1-\varepsilon)^{-1}(x-\varepsilon m)$. Since $x_\varepsilon\to x$ for $\varepsilon\to0$, there is $\varepsilon$ with $\lambda_i(x_\varepsilon)>0$ for all $i$. We fix such an $\varepsilon$. Let $\gamma$ be the loop that runs through $\sigma$ with the constant speed $\varepsilon^{-1}$ and stops at each point $p_i$, at the time when
$\sigma$ has the parameter $t_i$, for a time of length $(1-\varepsilon)\lambda_i(x_\varepsilon)$. The total time is $\varepsilon+(1-\varepsilon)\sum_i\lambda_i(x_\varepsilon)=1$, and

$$
\int_0^1\gamma(t)\,dt=\varepsilon m+(1-\varepsilon)\sum_i\lambda_i(x_\varepsilon)p_i=\varepsilon m+(1-\varepsilon)x_\varepsilon=x.
$$

The components of an open subset $S$ of $\mathbb{R}^n$ are open, by {prf:ref}`prop-locally-path-connected-permanence`(1) and {prf:ref}`thm-locally-path-connected-components`(2). If $S$ is ample and $c\in S$, the first assertion applies to the component of $c$ in $S$, whose convex hull is $\mathbb{R}^n$.
:::

Conversely, the average of a loop in a set $C$ belongs to the closure of $\operatorname{conv}C$. So the condition on the convex hull is natural.

% history

Ample sets come from the work of Gromov on differential relations, which are conditions on the derivatives of a map. McDuff defines ample subsets of an affine space in 1987 in the form used here. She says that this is the terminology of a paper of Gromov on convex integration and that the definitions in his book on partial differential relations are more general. She also
mentions that the complement of an affine subspace is ample unless its codimension is $1$, and that the empty set is regarded as ample (p. 110 of {cite}`McDuff1987`). In the book of Forstnerič the condition is part of the definition of a relation that is ample in the coordinate directions, and Gromov's theorem says that the solutions of an open relation of this kind satisfy a
homotopy principle (Definition 1.10.4 and Theorem 1.10.5, p. 42 of {cite}`Forstneric2011`).

Van Doorn, Massot, and Nash formalised a case of Gromov's theorem in Lean and deduced from it that the sphere in $\mathbb{R}^3$ can be turned inside out. They use the ampleness of the complement of a subspace of codimension at least $2$, and they write that they found no source that explains this fact (pp. 5 and 26 of {cite}`vanDoornMassotNash2022`). They also describe how one
surrounds a point by a loop in an open connected set, and how one changes the speed of the loop so that its average is the given point (pp. 15–16 of {cite}`vanDoornMassotNash2022`). {prf:ref}`thm-averages-of-loops` is the case of a single point.

% formalisation-note

Ample sets are formalised in Mathlib, in `Mathlib/Analysis/Convex/AmpleSet.lean` (by Anatole Dedecker and Floris van Doorn), with the invariance under affine homeomorphisms and the case of codimension at least $2$. That complements of countable sets and of subspaces of codimension at least $2$ are path-connected is in `Mathlib/Analysis/Normed/Module/Connected.lean` (by Sébastien Gouëzel).
