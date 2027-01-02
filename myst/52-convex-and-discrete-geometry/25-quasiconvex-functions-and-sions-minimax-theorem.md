(sec-quasiconvex-functions)=
# Quasiconvex functions and Sion's minimax theorem

A function on a convex set is quasiconvex if, at every point of a segment, its value is at most the larger one of its values at the two end points. Equivalently, for every $c$ the set of the points at which the function is at most $c$ is convex. Convex functions have this property, and so do all monotone functions of one real variable. For example, the function $x\mapsto\sqrt{|x|}$ on $\mathbb{R}$ is quasiconvex, but it is not convex.

Quasiconvexity only refers to the order of the values, so it is not lost if an increasing function is applied to them. It is also a condition of convexity that is sufficient for the minimax theorem. Sion's theorem says that the minimum and the supremum of a function of two variables can be exchanged if the function is quasiconvex in one variable and quasiconcave in the other one, if it is semicontinuous in each variable, and if one of the two variables runs through a compact set.

This page contains the following statements.

* {prf:ref}`def-quasiconvex-function` and {prf:ref}`prop-descriptions-of-quasiconvex-functions`: quasiconvex, quasiconcave, and quasilinear functions, and equivalent conditions.
* {prf:ref}`prop-operations-on-quasiconvex-functions`: operations that preserve quasiconvexity.
* {prf:ref}`thm-quasiconvex-functions-on-an-interval`: quasilinear and quasiconvex functions of one variable.
* {prf:ref}`lem-sion-finitely-many-points` and {prf:ref}`thm-sion-minimax`: Sion's minimax theorem.
* {prf:ref}`ex-sion-minimax`: ratios of bilinear functions, and functions for which the conclusion fails.

Throughout, $K$ is an ordered field, $C$ is a convex subset of a vector space over $K$ ({prf:ref}`def-convex-set`), and $L$ is a linearly ordered set. For $x$ and $y$ in a vector space over $K$ the segment $[x,y]$ is the set of all points $(1-t)x+ty$ with $t\in K$ and $0\le t\le1$. For a function $f\colon C\to L$ and $c\in L$ we write $\{f\le c\}$ for the set of all $x\in C$ with $f(x)\le c$, and similarly for the other inequalities. A function $f$ between ordered sets is increasing if $x\le y$ implies $f(x)\le f(y)$, it is decreasing if $x\le y$ implies $f(x)\ge f(y)$, and it is monotone if it is increasing or decreasing.

(sec-quasiconvex-functions-definition)=
## Quasiconvex functions

:::{prf:definition} Quasiconvex functions
:label: def-quasiconvex-function

A function $f\colon C\to L$ is *quasiconvex* if the set $\{f\le c\}$ is convex for every $c\in L$. It is *quasiconcave* if $\{f\ge c\}$ is convex for every $c\in L$, and it is *quasilinear* if it is both quasiconvex and quasiconcave.
:::

If $K=L=\mathbb{R}$, these are the quasiconvex functionals of {prf:ref}`def-convex-functional`. A function is quasiconcave if and only if it is quasiconvex for the opposite order on $L$. So every statement on quasiconvex functions gives one on quasiconcave functions.

:::{prf:proposition} Descriptions of quasiconvex functions
:label: prop-descriptions-of-quasiconvex-functions

Let $f\colon C\to L$ be a function.

1. The function $f$ is quasiconvex if and only if $f(z)\le\max(f(x),f(y))$ for all $x,y\in C$ and all $z\in[x,y]$.
1. The function $f$ is quasiconvex if and only if the set $\{f<c\}$ is convex for every $c\in L$.
1. The function $f$ is quasiconcave if and only if $f(z)\ge\min(f(x),f(y))$ for all $x,y\in C$ and all $z\in[x,y]$. It is quasilinear if and only if, for all these $x$, $y$, and $z$, the value $f(z)$ lies between $f(x)$ and $f(y)$, that is, $\min(f(x),f(y))\le f(z)\le\max(f(x),f(y))$.
1. If $f$ is quasiconvex and $x$ is a convex combination of points $x_1,\dots,x_n\in C$ with $n\ge1$, then $f(x)\le\max(f(x_1),\dots,f(x_n))$.
1. Let $K=\mathbb{R}$, and let $C$ be a subset of a real topological vector space. If $f$ is quasiconvex, then each of the sets $\{f\le c\}$ and $\{f<c\}$ is empty or connected.
:::

:::{prf:proof}
(1) and (2) Suppose that $f$ is quasiconvex, let $z\in[x,y]$, and let $c=\max(f(x),f(y))$. The points $x$ and $y$ belong to the convex set $\{f\le c\}$, and so $f(z)\le c$. Suppose now that the inequality in (1) holds, and let $c\in L$. If $f(x)<c$ and $f(y)<c$, then $f(z)\le\max(f(x),f(y))<c$ for $z\in[x,y]$. So $\{f<c\}$ is convex. Finally suppose that all sets $\{f<c\}$ are convex, and let $f(x)\le c$, $f(y)\le c$, and $z\in[x,y]$. If $f(z)>c$, then $x$ and $y$ belong to the convex set $\{f<f(z)\}$ but $z$ does not, which is impossible. So $f(z)\le c$, and $f$ is quasiconvex.

(3) The first assertion is (1) for the opposite order on $L$. The second one follows from it and from (1).

(4) The points $x_1,\dots,x_n$ belong to the convex set $\{f\le c\}$ with $c=\max(f(x_1),\dots,f(x_n))$. By {prf:ref}`thm-convex-hull-combinations` it contains all their convex combinations.

(5) A nonempty convex subset of a real topological vector space is path-connected, because $t\mapsto(1-t)x+ty$ is a path from $x$ to $y$. So it is connected ({prf:ref}`prop-path-connected-spaces`(1)).
:::

:::{prf:proposition} Operations on quasiconvex functions
:label: prop-operations-on-quasiconvex-functions

Let $f\colon C\to L$ be a quasiconvex function.

1. Let $(f_i)_{i\in I}$ be a nonempty family of quasiconvex functions $C\to L$ such that $g(x)=\sup_{i\in I}f_i(x)$ exists in $L$ for every $x\in C$. Then $g$ is quasiconvex. In particular the maximum of two quasiconvex functions is quasiconvex.
1. Let $M$ be a linearly ordered set, and let $\varphi\colon L\to M$ be a function. If $\varphi$ is increasing, then $\varphi\circ f$ is quasiconvex. If $\varphi$ is decreasing, then $\varphi\circ f$ is quasiconcave.
1. Let $D$ be a convex subset of a vector space $V$ over $K$, and let $T$ be an affine map from $V$ to the vector space that contains $C$ with $T(D)\subseteq C$. Then $f\circ T$ is quasiconvex on $D$. In particular the restriction of $f$ to a convex subset of $C$ is quasiconvex.
1. Convex functions $C\to K$ are quasiconvex, and concave functions $C\to K$ are quasiconcave.
1. Let $C$ be a convex subset of $K$. Every monotone function $C\to L$ is quasilinear.
1. Let $L$ be complete, let $D$ be a nonempty convex subset of a vector space over $K$, and let $h\colon C\times D\to L$ be quasiconvex. Then $x\mapsto\inf_{y\in D}h(x,y)$ is quasiconvex on $C$.
:::

:::{prf:proof}
(1) For $c\in L$ the set $\{g\le c\}$ is the intersection of the sets $\{f_i\le c\}$, and so it is convex ({prf:ref}`prop-intersection-convex`).

(2) Let $x,y\in C$ and $z\in[x,y]$. By {prf:ref}`prop-descriptions-of-quasiconvex-functions`(1) we have $f(z)\le f(x)$ or $f(z)\le f(y)$. If $\varphi$ is increasing, then $\varphi(f(z))\le\varphi(f(x))$ or $\varphi(f(z))\le\varphi(f(y))$. If $\varphi$ is decreasing, the opposite inequalities hold. The assertions follow from items (1) and (3) of the same proposition.

(3) If $z\in[x,y]$ for $x,y\in D$, then $T(z)\in[T(x),T(y)]$. So {prf:ref}`prop-descriptions-of-quasiconvex-functions`(1) for $f$ gives the same inequality for $f\circ T$. For the last assertion let $T$ be the identity.

(4) Let $f\colon C\to K$ be convex, $0\le t\le1$, and $m=\max(f(x),f(y))$. Then $f((1-t)x+ty)\le(1-t)f(x)+tf(y)\le(1-t)m+tm=m$. For concave functions we use the opposite inequalities.

(5) If $x\le y$ and $z\in[x,y]$, then $x\le z\le y$. So $f(z)$ lies between $f(x)$ and $f(y)$ if $f$ is monotone, and $f$ is quasilinear by {prf:ref}`prop-descriptions-of-quasiconvex-functions`(3).

(6) Let $g(x)=\inf_{y\in D}h(x,y)$ and $c\in L$. Then $g(x)<c$ if and only if $h(x,y)<c$ for some $y\in D$. So $\{g<c\}$ is the image of the convex set $\{h<c\}$ under the linear map $(x,y)\mapsto x$. Hence it is convex, and $g$ is quasiconvex by {prf:ref}`prop-descriptions-of-quasiconvex-functions`(2).
:::

Sums behave differently. The functions $x^3$ and $-3x$ on $\mathbb{R}$ are monotone, and so they are quasilinear. Their sum $f(x)=x^3-3x$ is not quasiconvex, because $f(-2)=-2$, $f(-1)=2$, and $f(0)=0$.

:::{prf:theorem} Quasiconvex functions on an interval
:label: thm-quasiconvex-functions-on-an-interval

Let $C$ be a convex subset of $K$, and let $f\colon C\to L$ be a function.

1. The function $f$ is quasilinear if and only if it is monotone.
1. The function $f$ is quasiconvex if and only if $C$ is the union of two sets $A$ and $B$ such that $a<b$ for all $a\in A$ and $b\in B$, the restriction of $f$ to $A$ is decreasing, and the restriction of $f$ to $B$ is increasing. Here $A$ or $B$ may be empty.
:::

:::{prf:proof}
(1) Monotone functions are quasilinear by {prf:ref}`prop-operations-on-quasiconvex-functions`(5). Let $f$ be quasilinear, and let $p_1<\dots<p_n$ be points of $C$. We show that $f$ is monotone on the set of these points. By passing to the opposite order on $L$, if necessary, we may suppose that $f(p_1)\le f(p_n)$. Let $i<j$. The value $f(p_j)$ lies between $f(p_1)$ and $f(p_n)$, and so $f(p_1)\le f(p_j)$. The value $f(p_i)$ lies between $f(p_1)$ and $f(p_j)$, and so $f(p_i)\le f(p_j)$. Hence $f$ is increasing on the set of the points $p_i$.

If $f$ were not monotone on $C$, there would be points $a<b$ with $f(a)>f(b)$ and points $a'<b'$ with $f(a')<f(b')$. So $f$ would not be monotone on the finite set $\{a,b,a',b'\}$, which is a contradiction.

(2) Let $A$ and $B$ be as in the statement, and let $x<z<y$ in $C$. If $z\in A$, then $x$ does not belong to $B$, so $x\in A$ and $f(z)\le f(x)$. If $z\in B$, then $y\in B$ and $f(z)\le f(y)$. So $f$ is quasiconvex by {prf:ref}`prop-descriptions-of-quasiconvex-functions`(1).

Conversely, let $f$ be quasiconvex. Let $A$ be the set of all $x\in C$ for which there is $y\in C$ with $x<y$ and $f(y)<f(x)$, and let $B=C\setminus A$. If $x\in B$, $y\in C$, and $x<y$, then $f(x)\le f(y)$. So $f$ is increasing on $B$. Let $x\in A$, let $y$ be as in the definition of $A$, and let $x'\in C$ with $x'<x$. Then $f(x)\le\max(f(x'),f(y))$ and $f(y)<f(x)$, so that $f(x)\le f(x')$. This gives $f(y)<f(x')$, and hence $x'\in A$. So $f$ is decreasing on $A$, and every element of $C$ that is less than an element of $A$ belongs to $A$. The last property says that $a<b$ for all $a\in A$ and $b\in B$.
:::

By {prf:ref}`prop-descriptions-of-quasiconvex-functions`(3) and {prf:ref}`thm-quasiconvex-functions-on-an-interval`(1), a function on a convex set in a vector space is quasilinear if and only if it is monotone along every segment. For example, a quotient $\ell/k$ of two affine functions is quasilinear on every convex set on which $k$ is positive, because $\ell/k\le c$ means that $\ell-ck\le0$.

(sec-sion-minimax-theorem)=
## Sion's minimax theorem

Let $f$ be a function of two variables $x\in X$ and $y\in Y$ with values in a linearly ordered set, and suppose that the following minima, maxima, infima, and suprema exist. Then always

$$
\sup_{y\in Y}\min_{x\in X}f(x,y)\le\min_{x\in X}\sup_{y\in Y}f(x,y),
$$

because $\min_{x'\in X}f(x',y)\le f(x,y)\le\sup_{y'\in Y}f(x,y')$ for all $x$ and $y$. For equality one has to find a point $y$ that is good against all $x$ at the same time, if for each $x$ a good point $y$ is given that may depend on $x$. The following lemma does this for finitely many points $y$. Its proof uses only that segments are connected. The linearly ordered set $L$ is *densely ordered* if for all $a<b$ in $L$ there is $c\in L$ with $a<c<b$.

:::{prf:lemma} Finitely many points
:label: lem-sion-finitely-many-points

Let $X$ be a compact convex subset of a real topological vector space, let $Y$ be a convex subset of a real topological vector space, let $L$ be densely ordered, and let $f\colon X\times Y\to L$ be a function such that

- (a) for every $y\in Y$ the function $x\mapsto f(x,y)$ is quasiconvex and lower semicontinuous on $X$;
- (b) for every $x\in X$ the function $y\mapsto f(x,y)$ is quasiconcave and upper semicontinuous on $Y$.

Let $c\in L$, and let $y_1,\dots,y_n\in Y$ with $n\ge1$ be such that for every $x\in X$ there is an $i$ with $f(x,y_i)>c$. Then there is a convex combination $y_0$ of $y_1,\dots,y_n$ such that $f(x,y_0)>c$ for every $x\in X$.
:::

:::{prf:proof}
If $X$ is empty, let $y_0=y_1$. From now on let $X\ne\emptyset$.

Let first $n=2$. The function $x\mapsto\max(f(x,y_1),f(x,y_2))$ is lower semicontinuous ({prf:ref}`prop-semicontinuous-operations`(1)), so it has a least value $m$ on the compact set $X$ ({prf:ref}`thm-semicontinuous-minimum`(1)), and $m>c$. We choose $d\in L$ with $c<d<m$. Suppose that the lemma is false. Then for every $z$ in the segment $S=[y_1,y_2]$ the set

$$
P_z=\{x\in X:f(x,z)\le c\}
$$

is not empty. The set $Q_z=\{x\in X:f(x,z)\le d\}$ contains $P_z$. It is closed in $X$ by (a) and {prf:ref}`prop-semicontinuity-criteria`(1), and it is connected by {prf:ref}`prop-descriptions-of-quasiconvex-functions`(5). The sets $Q_{y_1}$ and $Q_{y_2}$ are disjoint, because $d<m$. Since $f(x,z)\ge\min(f(x,y_1),f(x,y_2))$ by (b), we have $Q_z\subseteq Q_{y_1}\cup Q_{y_2}$. So the nonempty connected set $Q_z$ is contained in exactly one of the two disjoint closed sets $Q_{y_1}$ and $Q_{y_2}$.

For $i=1,2$ let $S_i$ be the set of all $z\in S$ with $Q_z\subseteq Q_{y_i}$. The sets $S_1$ and $S_2$ are disjoint, their union is $S$, and $y_i\in S_i$. We show that $S_1$ is closed in $S$. Let $z\in S$ be a point of the closure of $S_1$, and let $x\in P_z$. Then $f(x,z)\le c<d$, and by (b) the set of all $z'\in S$ with $f(x,z')<d$ is a neighbourhood of $z$ in $S$. So it contains a point $z'\in S_1$, and $x\in Q_{z'}\subseteq Q_{y_1}$. Since also $x\in P_z\subseteq Q_z$, the sets $Q_z$ and $Q_{y_1}$ have a common point. So $Q_z$ is not contained in $Q_{y_2}$, and $z\in S_1$. In the same way $S_2$ is closed in $S$. So $S$ is the union of two disjoint nonempty closed subsets. But $S$ is connected, because it is the image of the interval $[0,1]$ under the continuous map $t\mapsto(1-t)y_1+ty_2$ ({prf:ref}`thm-connected-subsets-line` and {prf:ref}`thm-connected-image`). This is a contradiction ({prf:ref}`prop-connected-criteria`).

The general case follows by induction on $n$. For $n=1$ let $y_0=y_1$. Let $n\ge2$, and let $X'$ be the set of all $x\in X$ with $f(x,y_n)\le c$. It is compact by (a) and {prf:ref}`thm-semicontinuous-minimum`(2), and it is convex. For $x\in X'$ we have $\max(f(x,y_1),\dots,f(x,y_{n-1}))>c$. The restriction of $f$ to $X'\times Y$ satisfies (a) and (b), by {prf:ref}`prop-operations-on-quasiconvex-functions`(3). So by the induction hypothesis there is a convex combination $y'$ of $y_1,\dots,y_{n-1}$ with $f(x,y')>c$ for every $x\in X'$. Hence $\max(f(x,y'),f(x,y_n))>c$ for every $x\in X$. By the case of two points there is $y_0\in[y',y_n]$ with $f(x,y_0)>c$ for every $x\in X$. The set of the convex combinations of $y_1,\dots,y_n$ is convex ({prf:ref}`thm-convex-hull-combinations`), and so it contains $y_0$.
:::

:::{prf:theorem} Sion's minimax theorem
:label: thm-sion-minimax

Let $X$ be a nonempty compact convex subset of a real topological vector space, and let $Y$ be a nonempty convex subset of a real topological vector space. Let $L$ be complete and densely ordered, for example $L=[-\infty,\infty]$, and let $f\colon X\times Y\to L$ be a function such that

- (a) for every $y\in Y$ the function $x\mapsto f(x,y)$ is quasiconvex and lower semicontinuous on $X$;
- (b) for every $x\in X$ the function $y\mapsto f(x,y)$ is quasiconcave and upper semicontinuous on $Y$.

Then

$$
\min_{x\in X}\sup_{y\in Y}f(x,y)=\sup_{y\in Y}\min_{x\in X}f(x,y),
$$

where the minima are attained. If $Y$ is compact, then the supremum on the right is attained too, and there are $x_0\in X$ and $y_0\in Y$ with

$$
f(x_0,y)\le f(x_0,y_0)\le f(x,y_0)\qquad\text{for all }x\in X\text{ and }y\in Y.
$$

For every such pair $(x_0,y_0)$ the value $f(x_0,y_0)$ is the common value of the two sides of the first equation.
:::

:::{prf:proof}
The function $g(x)=\sup_{y\in Y}f(x,y)$ on $X$ is lower semicontinuous ({prf:ref}`thm-semicontinuous-suprema`(1)). So $g$ and the functions $x\mapsto f(x,y)$ attain their least values on the compact set $X$ ({prf:ref}`thm-semicontinuous-minimum`(1)). Let $v=\min_{x\in X}g(x)$, and let $h(y)=\min_{x\in X}f(x,y)$. We have seen above that $\sup_{y\in Y}h(y)\le v$.

Let $c\in L$ with $c<v$. For every $x\in X$ there is $y\in Y$ with $f(x,y)>c$, because $g(x)>c$. So the sets $\{x\in X:f(x,y)>c\}$ with $y\in Y$ cover $X$. They are open in $X$ by (a), and since $X$ is compact, finitely many of them cover $X$. Let these belong to $y_1,\dots,y_n$. Then $n\ge1$, and $\max(f(x,y_1),\dots,f(x,y_n))>c$ for every $x\in X$. By {prf:ref}`lem-sion-finitely-many-points` there is $y_0\in Y$ with $f(x,y_0)>c$ for every $x\in X$. So $h(y_0)>c$. Hence $\sup_{y\in Y}h(y)>c$ for every $c<v$, and so $\sup_{y\in Y}h(y)\ge v$.

Let $Y$ be compact. By {prf:ref}`thm-semicontinuous-suprema`(1) for the opposite order on $L$, the function $h$ is upper semicontinuous, and it attains its greatest value $v$ at a point $y_0\in Y$. Let $x_0\in X$ be a point with $g(x_0)=v$. For $x\in X$ and $y\in Y$ we have

$$
f(x_0,y)\le g(x_0)=v=h(y_0)\le f(x,y_0).
$$

For $x=x_0$ and $y=y_0$ this gives $f(x_0,y_0)=v$. If $(x_0,y_0)$ is any pair with the property in the theorem, then $v\le g(x_0)=f(x_0,y_0)=h(y_0)\le v$.
:::

The pair $(x_0,y_0)$ is called a saddle point of $f$. In the proof, the topology of the space that contains $Y$ is used only on the segments in $Y$, as long as $Y$ is not assumed to be compact. For real functions that are convex in $x$ and concave in $y$, [](#sec-minimax) gives the same equality without any condition of semicontinuity in $y$ ({prf:ref}`thm-minimax-one-compact-set`, where the roles of $x$ and $y$ are exchanged). The example in item (3) below shows that for quasiconvex and quasiconcave functions this condition cannot be omitted.

:::{prf:example} On Sion's minimax theorem
:label: ex-sion-minimax

1. Let $X\subseteq\mathbb{R}^m$ and $Y\subseteq\mathbb{R}^n$ be nonempty compact convex sets, and let $A$ and $B$ be real matrices with $m$ rows and $n$ columns such that $x^{\mathsf T}By>0$ for all $x\in X$ and $y\in Y$. Then the function

   $$
   f(x,y)=\frac{x^{\mathsf T}Ay}{x^{\mathsf T}By}
   $$

   on $X\times Y$ has a saddle point. In general it is neither convex in $x$ nor concave in $y$. For example, let $m=n=2$, let $x=(1-s,s)$ and $y=(1-t,t)$ with $0\le s,t\le1$, and let $x^{\mathsf T}Ay=s+t-2st$ and $x^{\mathsf T}By=1+s+t$. For $t=0$ the function is $\frac s{1+s}$, which is strictly concave in $s$, and for $s=1$ it is $\frac{1-t}{2+t}$, which is strictly convex in $t$.
1. Let $X=Y=[0,\infty)$ and $f(x,y)=\max(0,\min(1,y-x))$. This function is continuous and quasilinear in each variable, but $\min_x\sup_yf(x,y)=1$ and $\sup_y\inf_xf(x,y)=0$. So it is needed that one of the two sets is compact.
1. Let $X=Y=[0,1]$, and let $f(x,y)=x$ for $y<\frac12$ and $f(x,y)=1-x$ for $y\ge\frac12$. This function is affine and continuous in $x$, and it is monotone in $y$. But $\min_x\sup_yf(x,y)=\frac12$ and $\sup_y\min_xf(x,y)=0$. For $x>\frac12$ it is not upper semicontinuous in $y$.
:::

:::{prf:proof}
(1) The matrices of the example are $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $B=\begin{pmatrix}1&2\\2&3\end{pmatrix}$. In general the function $f$ is continuous. For $c\in\mathbb{R}$ and a fixed $y\in Y$ the inequality $f(x,y)\le c$ means that $x^{\mathsf T}(A-cB)y\le0$. So the set of these $x$ is the intersection of $X$ with a closed half-space or with $\mathbb{R}^m$, and $f$ is quasiconvex in $x$. In the same way it is quasiconcave in $y$. {prf:ref}`thm-sion-minimax` gives the saddle point.

(2) The function $s\mapsto\max(0,\min(1,s))$ is increasing and continuous. So $f$ is continuous, and it is monotone in each variable. For every $x$ we have $f(x,x+1)=1$, and for every $y$ we have $f(y,y)=0$.

(3) For a fixed $x$ the function takes one value for $y<\frac12$ and one for $y\ge\frac12$, and so it is monotone in $y$. We have $\sup_yf(x,y)=\max(x,1-x)$, and the least value of this function is $\frac12$. For every $y$ one of the values $f(0,y)$ and $f(1,y)$ is $0$. If $x>\frac12$, then the set of all $y$ with $f(x,y)\ge x$ is $[0,\frac12)$, and it is not closed.
:::

If $B$ is the matrix with all entries $1$, and if $X$ and $Y$ are the sets of the vectors with nonnegative entries and sum $1$, then item (1) is the minimax theorem for matrix games ({prf:ref}`cor-minimax-matrix-games`). The function $(x-y)^2$ on $[0,1]\times[0,1]$ is continuous and convex in $x$, but it is not quasiconcave in $y$, and the conclusion of the theorem does not hold for it ({prf:ref}`ex-minimax-hypotheses`(2)).

% history

In 1928 von Neumann proved the equality of the maximum of the minima and the minimum of the maxima for bilinear functions on a product of two simplices, which is the main theorem on games of two players. The proof is carried out for all continuous functions with a property (K), which says in the words used here that the function is quasiconcave in the first variable and quasiconvex in the second one (Section III, p. 307 of {cite}`vonNeumann1928`).

De Finetti asked in 1949 when a nested family of convex sets consists of the sets $\{f\le c\}$ of a convex function $f$, and wrote that this seemed to be generally assumed, for example in mathematical economics. The paper has families of nested discs for which there is no such function. It gives a condition on the widths of the regions between the sets that is necessary in the interior of the family, and that is sufficient if it also holds at the boundary (pp. 173–176 and 181 of {cite}`deFinetti1949`). What is called convex there is called concave here.

Sion's paper of 1958 defines quasiconcave and quasiconvex functions by their level sets and describes two lines of earlier work. Kneser, Fan, and Berge had minimax theorems for functions that are concave in one variable, convex in the other one, and semicontinuous in one of them, which they proved by separating convex sets. Nikaidô had proved the existence of saddle points for functions that are quasiconcave in one variable, quasiconvex in the other one, and continuous in each of them, with Brouwer's fixed point theorem. Sion's theorem unifies the two lines: it contains the second type of results, and the theorem of Kneser and Fan, which is not a special case of it, is derived from it by way of a further theorem (Theorems 4.1 and 4.2, p. 175 of {cite}`Sion1958`). The proof uses a theorem of Knaster, Kuratowski, and Mazurkiewicz on coverings of a simplex (pp. 171–174 of {cite}`Sion1958`). Komiya found in 1988 the elementary proof that is given here, which needs only the connectedness of segments {cite:p}`Komiya1988`.

% formalisation-note

Quasiconvex functions are formalised in Mathlib, in `Mathlib/Analysis/Convex/Quasiconvex.lean` (by Yaël Dillies, Antoine Chambert-Loir, and Anatole Dedecker). Sion's theorem is in `Mathlib/Topology/Sion.lean` (by Anatole Dedecker and Antoine Chambert-Loir), which follows Komiya's proof.
