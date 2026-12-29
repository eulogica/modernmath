(sec-polyhedra-and-polytopes)=
# Polyhedra and polytopes

A polyhedron is the set of solutions of finitely many linear inequalities, and a polytope is the convex hull of finitely many points. The
polytopes are exactly the bounded polyhedra. For example, the cube $[-1,1]^n$ is described by the $2n$ inequalities $-1\le x_i\le1$, and it is the
convex hull of the $2^n$ points with the coordinates $\pm1$.

Both descriptions are needed. Intersections and preimages are easy to see from the inequalities, images and sums from the points. The faces of a
polyhedron are obtained by turning some of the inequalities into equations, so there are only finitely many of them.

This page contains the following statements.

* {prf:ref}`def-polyhedron`: polyhedra, polytopes, and their dimension.
* {prf:ref}`prop-operations-on-polyhedra`: preimages, images, intersections, and sums.
* {prf:ref}`def-face-of-a-polyhedron`: faces, vertices, edges, and facets.
* {prf:ref}`prop-faces-of-a-polyhedron`: the faces in terms of the inequalities.
* {prf:ref}`thm-vertices-of-a-polyhedron`: characterisations of the vertices.
* {prf:ref}`thm-existence-of-vertices`: a polyhedron has a vertex if and only if it contains no line.
* {prf:ref}`thm-minkowski-weyl`: polyhedra are the sums of polytopes and finitely generated cones.
* {prf:ref}`cor-polytope-convex-hull-of-vertices`: polytopes are bounded polyhedra and the convex hulls of their vertices.
* {prf:ref}`prop-recession-cone-of-a-polyhedron`: the recession cone and the lineality space.
* {prf:ref}`thm-facets-and-irredundant-systems`: facets correspond to the inequalities of an irredundant system.
* {prf:ref}`ex-cube-simplex-cross-polytope`: cubes, simplices, and cross-polytopes.
* {prf:ref}`ex-birkhoff-polytope`: the polytope of doubly stochastic matrices.

We use the notation for systems of linear inequalities of [](#sec-linear-inequalities-and-farkas-lemma). For $A\in\mathbb{R}^{m\times n}$ and
$b\in\mathbb{R}^m$ the rows of $A$ are $a_1,\dots,a_m$, and for $I\subseteq\{1,\dots,m\}$ the matrix $A_I$ consists of the rows $a_i$ with $i\in I$. The rank of a
matrix without rows is $0$. The convex hull of a set $S$ is $\operatorname{conv}(S)$, with $\operatorname{conv}(\emptyset)=\emptyset$, and
$S+T=\{s+t:s\in S,\ t\in T\}$.

:::{prf:definition} Polyhedra and polytopes
:label: def-polyhedron

A *polyhedron* in $\mathbb{R}^n$ is a set of the form

$$
P(A,b)=\{x\in\mathbb{R}^n:Ax\le b\}
$$

with $A\in\mathbb{R}^{m\times n}$, $b\in\mathbb{R}^m$, and $m\ge0$. A *polytope* in $\mathbb{R}^n$ is the convex hull of a finite subset of $\mathbb{R}^n$. The *dimension* $\dim P$ of a
nonempty polyhedron, or of any nonempty convex set, is the dimension of its affine span $\operatorname{aff}P$ ({prf:ref}`prop-affine-span`).
:::

A polyhedron is a closed convex set. The empty set is a polyhedron, since the inequality $0\cdot x\le-1$ has no solution, and it is a polytope. The space
$\mathbb{R}^n$ is a polyhedron, with $m=0$, and so is every affine subspace.

:::{prf:proposition} Operations on polyhedra
:label: prop-operations-on-polyhedra

Let $P,P'\subseteq\mathbb{R}^n$ and $Q\subseteq\mathbb{R}^k$ be polyhedra, and let $f\colon\mathbb{R}^n\to\mathbb{R}^k$ be an affine map.

1. The preimage $f^{-1}(Q)$ and the sets $P\cap P'$ and $P\times Q$ are polyhedra.
1. The image $f(P)$ and the sum $P+P'$ are polyhedra. In particular they are closed.
1. If $P$ and $P'$ are polytopes, then so are $f(P)$ and $P+P'$.
:::

:::{prf:proof}
Let $f(x)=Tx+d$, $P=P(A,b)$, and $Q=P(B,c)$.

(1) We have $f(x)\in Q$ if and only if $BTx\le c-Bd$. The other two sets are described by the inequalities for both polyhedra.

(2) A point $y\in\mathbb{R}^k$ belongs to $f(P)$ if and only if there is $x\in\mathbb{R}^n$ with $Ax\le b$, $y-Tx\le d$, and $-y+Tx\le-d$. By
{prf:ref}`thm-fourier-motzkin-elimination`(2) this is a system of linear inequalities for $y$. The sum $P+P'$ is the image of $P\times P'$ under the linear map
$(x,x')\mapsto x+x'$.

(3) If $P=\operatorname{conv}(S)$ and $P'=\operatorname{conv}(S')$, then $f(P)=\operatorname{conv}(f(S))$, since $f$ is affine. The product $P\times P'$ is the convex
hull of $S\times S'$, because
$\bigl(\sum_s\lambda_ss,\sum_{s'}\mu_{s'}s'\bigr)=\sum_{s,s'}\lambda_s\mu_{s'}(s,s')$ if the $\lambda_s$ and the $\mu_{s'}$ have the sum $1$. So $P+P'$ is an image of a polytope.
:::

:::{prf:definition} Faces
:label: def-face-of-a-polyhedron

Let $P\subseteq\mathbb{R}^n$ be a polyhedron. An inequality $c\cdot x\le\delta$ with $c\in\mathbb{R}^n$ and $\delta\in\mathbb{R}$ is *valid* for $P$ if it holds for all $x\in P$. A *face* of $P$ is a set
of the form $P\cap\{x:c\cdot x=\delta\}$, where $c\cdot x\le\delta$ is valid for $P$. A point $v$ is a *vertex* of $P$ if $\{v\}$ is a face of $P$. An *edge* is a
face of dimension $1$. If $P$ is nonempty, a *facet* is a nonempty face of dimension $\dim P-1$.
:::

For $c=0$ and $\delta\in\{0,1\}$ we see that $P$ and $\emptyset$ are faces of $P$. A nonempty face with $c\ne0$ is the set of the points at which the linear function $x\mapsto c\cdot x$
takes its maximum on $P$.

:::{prf:proposition} Faces and inequalities
:label: prop-faces-of-a-polyhedron

Let $P=P(A,b)$ be a nonempty polyhedron in $\mathbb{R}^n$, where $A$ has $m$ rows. For $I\subseteq\{1,\dots,m\}$ let $P_I$ be the set of the $x\in P$ with $a_i\cdot x=b_i$ for all $i\in I$. For a
nonempty set $F\subseteq P$ let $I(F)$ be the set of the $i$ with $a_i\cdot x=b_i$ for all $x\in F$.

1. The nonempty faces of $P$ are the nonempty sets among the $P_I$. If $F$ is a nonempty face, then $F=P_{I(F)}$. In particular $P$ has at most
   $2^m+1$ faces, and every face is a polyhedron.
1. The intersection of two faces of $P$ is a face of $P$, and every face of a face of $P$ is a face of $P$.
1. Let $F$ be a nonempty face and $I=I(F)$. There is $\bar x\in F$ with $a_i\cdot\bar x<b_i$ for all $i\notin I$. Moreover
   $\operatorname{aff}F=\{x\in\mathbb{R}^n:a_i\cdot x=b_i\text{ for all }i\in I\}$, and $\dim F=n-\operatorname{rank}A_I$.
1. If $F$ and $G$ are nonempty faces with $F\subsetneq G$, then $\dim F<\dim G$.
1. A nonempty convex set $F\subseteq P$ is a face of $P$ if and only if it has the following property: if $x,y\in P$, $0<t<1$, and
   $(1-t)x+ty\in F$, then $x\in F$ and $y\in F$.
:::

:::{prf:proof}
(1) Let $P_I$ be nonempty. The inequality $\sum_{i\in I}a_i\cdot x\le\sum_{i\in I}b_i$ is valid for $P$, and a point $x\in P$ satisfies it with equality if and only if $x\in P_I$. So
$P_I$ is a face. Conversely, let $F$ be a nonempty face, given by the valid inequality $c\cdot x\le\delta$. By
{prf:ref}`cor-affine-farkas-lemma` there is $y\ge0$ with $A^{\mathsf T}y=c$ and $b\cdot y\le\delta$. For $x\in F$ we have $\delta=c\cdot x=y\cdot Ax\le y\cdot b\le\delta$, and so
$b\cdot y=\delta$. For $x\in P$ it follows that

$$
\delta-c\cdot x=\sum_{i=1}^my_i(b_i-a_i\cdot x),
$$

and all summands are $\ge0$. So $x\in F$ if and only if $x\in P_J$ for $J=\{i:y_i>0\}$. Hence $F=P_J$ and $J\subseteq I(F)$, and therefore
$F\subseteq P_{I(F)}\subseteq P_J=F$.

(2) The empty set is a face, and $P_I\cap P_J=P_{I\cup J}$. The polyhedron $F=P_I$ is given by the inequalities of $Ax\le b$ and the inequalities
$-a_i\cdot x\le-b_i$ with $i\in I$, which are equalities on $F$. By (1) every nonempty face of $F$ is of the form $F\cap P_J=P_{I\cup J}$.

(3) First let $F\subseteq P$ be any nonempty convex set. For every $i\notin I(F)$ there is a point of $F$ with $a_i\cdot x<b_i$. The arithmetic mean of these finitely
many points (or an arbitrary point of $F$, if there are none) is a point $\bar x\in F$ with $a_i\cdot\bar x<b_i$ for all $i\notin I(F)$. Now let $F$ be a face, and let $L$ be the affine
subspace of the $x$ with $a_i\cdot x=b_i$ for all $i\in I$. Then $F\subseteq L$. If $x\in L$, then $\bar x+t(x-\bar x)\in P_I=F$ for all small $t>0$, and so
$x\in\operatorname{aff}F$. So $L=\operatorname{aff}F$. This is a translate of the kernel of $A_I$, which has the dimension $n-\operatorname{rank}A_I$.

(4) By (1) and (3), $F=P\cap\operatorname{aff}F$ and $G=P\cap\operatorname{aff}G$. So $\operatorname{aff}F\subsetneq\operatorname{aff}G$, and these affine subspaces have different dimensions.

(5) Let $F$ be a face, given by $c\cdot x\le\delta$. If $(1-t)x+ty\in F$ with $x,y\in P$ and $0<t<1$, then $(1-t)(c\cdot x)+t(c\cdot y)=\delta$, and so $c\cdot x=c\cdot y=\delta$.
Conversely, let $F$ have the property, let $I=I(F)$, and let $\bar x\in F$ be as in the proof of (3). Then $F\subseteq P_I$. Let $x\in P_I$. For all small $s>0$ the point
$z=\bar x-s(x-\bar x)$ belongs to $P$, because $a_i\cdot z=b_i$ for $i\in I$. We have $\bar x=\frac1{1+s}z+\frac s{1+s}x$, and so $x\in F$. Hence $F=P_I$ is a face by (1).
:::

:::{prf:theorem} Vertices of a polyhedron
:label: thm-vertices-of-a-polyhedron

Let $P=P(A,b)\subseteq\mathbb{R}^n$ with $A\in\mathbb{R}^{m\times n}$, let $v\in P$, and let $I=\{i:a_i\cdot v=b_i\}$. The following are equivalent.

- (a) The point $v$ is a vertex of $P$.
- (b) The point $v$ is an extreme point of the convex set $P$.
- (c) The matrix $A_I$ has rank $n$.
- (d) There is $c\in\mathbb{R}^n$ with $c\cdot x<c\cdot v$ for all $x\in P$ with $x\ne v$.

In particular $P$ has at most $\binom mn$ vertices.
:::

:::{prf:proof}
A face $\{v\}$ is given by a valid inequality $c\cdot x\le\delta$ that is an equality only for $x=v$. This is (d) with $\delta=c\cdot v$. So (a) and (d) are equivalent. The
equivalence of (a) and (b) is {prf:ref}`prop-faces-of-a-polyhedron`(5) for $F=\{v\}$. If $v$ is a vertex, then
$n-\operatorname{rank}A_I=\dim\{v\}=0$ by part (3) of the same proposition. Conversely, if $A_I$ has rank $n$, then $v$ is the only solution of
$a_i\cdot x=b_i$ for $i\in I$. So the face $P_I$ is $\{v\}$.

If $v$ is a vertex, then $A_I$ has $n$ linearly independent rows, and $v$ is determined by these rows. So the number of vertices is at most the number of
subsets of $\{1,\dots,m\}$ with $n$ elements.
:::

:::{prf:theorem} Existence of vertices
:label: thm-existence-of-vertices

Let $P=P(A,b)\subseteq\mathbb{R}^n$ be nonempty. The following are equivalent.

- (a) The polyhedron $P$ has a vertex.
- (b) The polyhedron $P$ contains no line, that is, there are no $x\in P$ and $u\ne0$ in $\mathbb{R}^n$ with $x+tu\in P$ for all $t\in\mathbb{R}$.
- (c) The matrix $A$ has rank $n$.

In this case every nonempty face of $P$ contains a vertex of $P$.
:::

:::{prf:proof}
By {prf:ref}`thm-vertices-of-a-polyhedron`, (a) implies (c). Suppose that $x+tu\in P$ for all $t\in\mathbb{R}$. Then $a_i\cdot x+t(a_i\cdot u)\le b_i$ for all $t$, and so
$a_i\cdot u=0$ for all $i$. Conversely, if $Au=0$ and $x\in P$, then $x+tu\in P$ for all $t$. So (b) holds if and only if $A$ has the kernel $\{0\}$, which is (c).

Suppose that $A$ has rank $n$, and let $G$ be a nonempty face of $P$. We show that $G$ contains a vertex; for $G=P$ this gives (a). Among the nonempty faces of
$P$ that are contained in $G$ let $F$ be one of least dimension. Let $I=I(F)$, and let $\bar x$ be as in {prf:ref}`prop-faces-of-a-polyhedron`(3). Suppose that
$\dim F>0$. Then there is $u\ne0$ with $a_i\cdot u=0$ for all $i\in I$. Since $A$ has rank $n$, there is an index $j$ with $a_j\cdot u\ne0$, and we may assume that $a_j\cdot u>0$. Let
$t$ be the least of the numbers $(b_i-a_i\cdot\bar x)/(a_i\cdot u)$ with $a_i\cdot u>0$. Then $t>0$, the point $\bar x+tu$ belongs to $P_I=F$, and
$a_i\cdot(\bar x+tu)=b_i$ for some $i\notin I$. So $P_{I\cup\{i\}}$ is a nonempty face that is contained in $F$ and does not contain $\bar x$. By
{prf:ref}`prop-faces-of-a-polyhedron`(4) it has a smaller dimension than $F$, a contradiction. Hence $\dim F=0$, and the point of $F$ is a vertex.
:::

:::{prf:theorem} Minkowski–Weyl theorem
:label: thm-minkowski-weyl

A set $P\subseteq\mathbb{R}^n$ is a polyhedron if and only if there are finite sets $S,T\subseteq\mathbb{R}^n$ with

$$
P=\operatorname{conv}(S)+\operatorname{cone}(T).
$$
:::

:::{prf:proof}
Let $S=\{s_1,\dots,s_k\}$ and $T=\{t_1,\dots,t_l\}$. The set $\operatorname{conv}(S)+\operatorname{cone}(T)$ is the image of the polyhedron of all $(\lambda,\mu)\in\mathbb{R}^k\times\mathbb{R}^l$ with $\lambda\ge0$,
$\mu\ge0$, and $\sum_i\lambda_i=1$ under the linear map $(\lambda,\mu)\mapsto\sum_i\lambda_is_i+\sum_j\mu_jt_j$. So it is a polyhedron by
{prf:ref}`prop-operations-on-polyhedra`(2).

Conversely, let $P=P(A,b)$. The set

$$
C=\{(x,t)\in\mathbb{R}^n\times\mathbb{R}:Ax-tb\le0,\ t\ge0\}
$$

is a polyhedral cone, and $x\in P$ if and only if $(x,1)\in C$. By {prf:ref}`thm-finitely-generated-cones-are-polyhedral`(2) the cone $C$ is generated by a
finite set. We may multiply its elements by positive numbers, and so we may assume that their last coordinates are $0$ or $1$. Let $S$ be the set of the
$s\in\mathbb{R}^n$ for which $(s,1)$ is one of these generators, and let $T$ be the set of the $t\in\mathbb{R}^n$ for which $(t,0)$ is one of them. Then $(x,1)\in C$ if and only if
$x=\sum_{s\in S}\lambda_ss+\sum_{t\in T}\mu_tt$ with coefficients $\ge0$ and $\sum_s\lambda_s=1$, that is, if and only if $x\in\operatorname{conv}(S)+\operatorname{cone}(T)$.
:::

:::{prf:corollary} Polytopes and their vertices
:label: cor-polytope-convex-hull-of-vertices

1. A subset of $\mathbb{R}^n$ is a polytope if and only if it is a bounded polyhedron.
1. A polytope is the convex hull of its vertices. If $P=\operatorname{conv}(S)$ for a finite set $S$, then every vertex of $P$ belongs to $S$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-minkowski-weyl` with $T=\emptyset$, a polytope is a polyhedron, and it is bounded, since $\|x\|\le\max_{s\in S}\|s\|$ for
$x\in\operatorname{conv}(S)$. Conversely, let $P$ be a nonempty bounded polyhedron, and let $P=\operatorname{conv}(S)+\operatorname{cone}(T)$ as in the theorem. If $T$ contained some
$t\ne0$, then $P$ would contain the unbounded set of the points $s+\lambda t$ with $\lambda\ge0$, where $s\in S$. So $\operatorname{cone}(T)=\{0\}$ and
$P=\operatorname{conv}(S)$.

(2) Let $S$ be finite and $P=\operatorname{conv}(S)$. Let $v$ be a vertex of $P$, and let $c$ be as in {prf:ref}`thm-vertices-of-a-polyhedron`(d). If $v$ did not belong to $S$, then
$c\cdot s<c\cdot v$ for all $s\in S$, and so $c\cdot x<c\cdot v$ for all $x\in P$, which is false for $x=v$. So $v\in S$.

Now let $S$ moreover have the least possible number of elements. We show that every $s\in S$ is a vertex. Let $s=(1-t)x+ty$ with $x,y\in P$ and $0<t<1$. We write
$x=\sum_{r\in S}\alpha_rr$ and $y=\sum_{r\in S}\beta_rr$ as convex combinations, and $\gamma_r=(1-t)\alpha_r+t\beta_r$. Then $s=\sum_{r\in S}\gamma_rr$. If $\gamma_s<1$, then

$$
s=\sum_{r\in S,\,r\ne s}\frac{\gamma_r}{1-\gamma_s}\,r,
$$

and $P$ would be the convex hull of $S\setminus\{s\}$, a contradiction. So $\gamma_s=1$, which implies that $\alpha_s=\beta_s=1$ and $x=y=s$. Hence $s$ is an extreme
point of $P$, and a vertex by {prf:ref}`thm-vertices-of-a-polyhedron`.
:::

The second part is the elementary case of the Krein–Milman theorem ({prf:ref}`thm-krein-milman`).

:::{prf:proposition} Recession cone and lineality space
:label: prop-recession-cone-of-a-polyhedron

Let $P=P(A,b)\subseteq\mathbb{R}^n$ be nonempty. The *recession cone* $\operatorname{rec}P$ is the set of the $u\in\mathbb{R}^n$ with $x+tu\in P$ for all $x\in P$ and all $t\ge0$. The
*lineality space* of $P$ is $\operatorname{rec}P\cap(-\operatorname{rec}P)$.

1. We have $\operatorname{rec}P=\{u:Au\le0\}$, and the lineality space is the kernel of $A$. If there is a point $x\in P$ with $x+tu\in P$ for all $t\ge0$, then
   $u\in\operatorname{rec}P$.
1. If $P=\operatorname{conv}(S)+\operatorname{cone}(T)$ with finite sets $S$ and $T$, then $\operatorname{rec}P=\operatorname{cone}(T)$. In particular $P$ is bounded if and only if
   $\operatorname{rec}P=\{0\}$.
1. Let $c\in\mathbb{R}^n$. The function $x\mapsto c\cdot x$ is bounded above on $P$ if and only if $c\cdot u\le0$ for all $u\in\operatorname{rec}P$. In this case it has a maximum on $P$.
1. If $P$ has a vertex and $V$ is the set of its vertices, then $P=\operatorname{conv}(V)+\operatorname{rec}P$.
:::

:::{prf:proof}
(1) If $Au\le0$, then $A(x+tu)\le b$ for all $x\in P$ and $t\ge0$. Let $x\in P$ with $x+tu\in P$ for all $t\ge0$. Then $a_i\cdot u\le(b_i-a_i\cdot x)/t$ for all $t>0$, and so
$a_i\cdot u\le0$. This proves the first and the last claim. The lineality space consists of the $u$ with $Au\le0$ and $-Au\le0$.

(2) Clearly $\operatorname{cone}(T)\subseteq\operatorname{rec}P$. Let $u\in\operatorname{rec}P$ and $s\in S$. For every integer $k\ge1$ we have $s+ku=p_k+q_k$ with
$p_k\in\operatorname{conv}(S)$ and $q_k\in\operatorname{cone}(T)$. So $u$ is the sum of $k^{-1}(p_k-s)$, which tends to $0$, and of $k^{-1}q_k\in\operatorname{cone}(T)$. Since
$\operatorname{cone}(T)$ is closed by {prf:ref}`thm-finitely-generated-cones-are-polyhedral`(1), $u\in\operatorname{cone}(T)$. If $\operatorname{rec}P=\{0\}$, then
$P=\operatorname{conv}(S)$ is bounded. If $u\in\operatorname{rec}P$ and $u\ne0$, then $P$ contains the unbounded set of the points $s+tu$ with $t\ge0$.

(3) Let $P=\operatorname{conv}(S)+\operatorname{cone}(T)$. If $c\cdot u>0$ for some $u\in\operatorname{rec}P$, then $c\cdot(x+tu)$ is unbounded for $t\to\infty$. If $c\cdot u\le0$ for all
$u\in\operatorname{rec}P=\operatorname{cone}(T)$, then $c\cdot x\le\max_{s\in S}c\cdot s$ for all $x\in P$, and this value is attained at a point of $S\subseteq P$.

(4) The set $V$ is finite by {prf:ref}`thm-vertices-of-a-polyhedron`, and $\operatorname{rec}P=\operatorname{cone}(T)$ is finitely generated. By {prf:ref}`thm-minkowski-weyl` the set
$Q=\operatorname{conv}(V)+\operatorname{rec}P$ is a polyhedron, and $Q\subseteq P$. Suppose that there is $x\in P$ with $x\notin Q$. Then there are $c$ and $\delta$ with
$c\cdot x>\delta$ and $c\cdot q\le\delta$ for all $q\in Q$. Since $\operatorname{rec}Q\supseteq\operatorname{rec}P$, we have $c\cdot u\le0$ for all $u\in\operatorname{rec}P$. By (3) the function
$c$ has a maximum on $P$, and the points where it is attained form a nonempty face of $P$. By {prf:ref}`thm-existence-of-vertices` this face contains a vertex $v$. Then
$c\cdot v\ge c\cdot x>\delta$, although $v\in Q$, a contradiction.
:::

:::{prf:theorem} Facets and irredundant systems
:label: thm-facets-and-irredundant-systems

Let $P=P(A,b)\subseteq\mathbb{R}^n$ be a polyhedron of dimension $n$, and suppose that the system $Ax\le b$ is *irredundant*, that is, that the set of solutions becomes larger if
any one of the inequalities is omitted.

1. The map $i\mapsto F_i=\{x\in P:a_i\cdot x=b_i\}$ is a bijection from $\{1,\dots,m\}$ onto the set of facets of $P$.
1. Every face $F$ of $P$ with $\emptyset\ne F\ne P$ is the intersection of the facets that contain it.
1. If $P=P(A',b')$ for another irredundant system $A'x\le b'$, then the two systems consist of the same inequalities up to the order and up to positive
   factors.
:::

:::{prf:proof}
No row $a_i$ is $0$, since the inequality $0\cdot x\le b_i$, which holds on the nonempty set $P$, could be omitted. By {prf:ref}`prop-faces-of-a-polyhedron`(3) for $F=P$,
$\operatorname{rank}A_{I(P)}=0$. So $I(P)=\emptyset$, and there is $\bar x\in P$ with $a_i\cdot\bar x<b_i$ for all $i$.

(1) Fix $i$. Since the system is irredundant, there is $y\in\mathbb{R}^n$ with $a_i\cdot y>b_i$ and $a_j\cdot y\le b_j$ for all $j\ne i$. On the segment from $\bar x$ to $y$ there is a point $z=(1-t)\bar x+ty$ with
$0<t<1$ and $a_i\cdot z=b_i$. It satisfies $a_j\cdot z<b_j$ for $j\ne i$. So $z\in F_i$ and $I(F_i)=\{i\}$. By {prf:ref}`prop-faces-of-a-polyhedron`(3), $\dim F_i=n-1$, so $F_i$ is a facet. The map is injective, because $I(F_i)=\{i\}$.

Let $F$ be a facet. Then $\operatorname{rank}A_{I(F)}=1$, so there is an index $i\in I(F)$, and $F\subseteq F_i$. Both faces have the dimension $n-1$, and so
$F=F_i$ by {prf:ref}`prop-faces-of-a-polyhedron`(4).

(2) By {prf:ref}`prop-faces-of-a-polyhedron`(1), $F=\bigcap_{i\in I(F)}F_i$, and $I(F)\ne\emptyset$ since $F\ne P$. By definition $F\subseteq F_i$ if and only if $i\in I(F)$.

(3) By (1) the inequalities of both systems correspond to the facets of $P$. If $a_i\cdot x\le b_i$ and $a'_j\cdot x\le b'_j$ correspond to the same facet $F$, then
$\operatorname{aff}F$ is the hyperplane $\{a_i\cdot x=b_i\}$ and also the hyperplane $\{a'_j\cdot x=b'_j\}$. So $(a'_j,b'_j)=\lambda(a_i,b_i)$ for some
$\lambda\ne0$, and $\lambda>0$ because $\bar x$ satisfies both inequalities and is not on the hyperplane.
:::

Every polyhedron is given by an irredundant system, since superfluous inequalities can be omitted one after the other. A polyhedron $P$ of smaller dimension
is a polyhedron of full dimension in the affine subspace $\operatorname{aff}P$, to which the theorem can be applied after a choice of affine coordinates.

:::{prf:example} Cubes, simplices, and cross-polytopes
:label: ex-cube-simplex-cross-polytope

The following polytopes exist in every dimension.

1. The cube $[-1,1]^n$ is given by the inequalities $x_i\le1$ and $-x_i\le1$. A nonempty face is obtained if each coordinate is either
   free, or fixed to be $1$, or fixed to be $-1$. So there are $3^n$ nonempty faces, and $2^{n-k}\binom nk$ of them have the dimension $k$. In particular there
   are $2n$ facets for $n\ge1$, and the vertices are the $2^n$ points of $\{-1,1\}^n$.
1. Let $v_0,\dots,v_d$ be affinely independent points of $\mathbb{R}^n$. Their convex hull $S$ is called a *simplex*. Its nonempty faces are the convex hulls
   of the nonempty subsets of $\{v_0,\dots,v_d\}$, and $\binom{d+1}{k+1}$ of them have the dimension $k$. In fact, the affine map $\lambda\mapsto\sum_i\lambda_iv_i$ is a bijection from the
   polyhedron $\Delta$ of the $\lambda\in\mathbb{R}^{d+1}$ with $\lambda\ge0$ and $\sum_i\lambda_i=1$ onto $S$. By {prf:ref}`prop-faces-of-a-polyhedron`(5) it maps the
   faces of $\Delta$ onto the faces of $S$, and the nonempty faces of $\Delta$ are given by equations $\lambda_i=0$ for all $i$ in a proper subset of $\{0,\dots,d\}$.
1. Let $n\ge1$. The *cross-polytope* is the set $C$ of the $x\in\mathbb{R}^n$ with $\sum_i|x_i|\le1$. It is the convex hull of the $2n$ points $\pm e_i$, because
   $x=\sum_i|x_i|(\pm e_i)+(1-\sum_i|x_i|)\cdot0$ for $x\in C$ and suitable signs, and $0=\frac12e_1+\frac12(-e_1)$. These points are the vertices, since $\pm x_i$ has its maximum on
   $C$ only at $\pm e_i$. The set $C$ is given by the $2^n$ inequalities $\sigma\cdot x\le1$ with $\sigma\in\{-1,1\}^n$. It contains a neighbourhood of $0$, so it has the dimension $n$. The system is irredundant. In fact, choose $s>\frac1n$ with
   $(n-2)s\le1$. The point $s\sigma$ satisfies $\sigma\cdot(s\sigma)=ns>1$ and $\sigma'\cdot(s\sigma)\le(n-2)s\le1$ for all $\sigma'\ne\sigma$. So $C$ has $2^n$ facets.

So a polytope with few facets can have many vertices, and a polytope with few vertices can have many facets.
:::

:::{prf:example} The polytope of doubly stochastic matrices
:label: ex-birkhoff-polytope

Let $\Omega_n\subseteq\mathbb{R}^{n\times n}$ be the set of the doubly stochastic matrices, that is, of the matrices $X\ge0$ whose rows and columns all have the sum $1$. This is a
bounded polyhedron.

1. By {prf:ref}`thm-birkhoff-von-neumann` the extreme points of $\Omega_n$, that is, its vertices, are the $n!$ permutation matrices, and $\Omega_n$ is their
   convex hull.
1. The dimension of $\Omega_n$ is $(n-1)^2$. In fact, the matrix with all entries $\frac1n$ belongs to $\Omega_n$. By {prf:ref}`prop-faces-of-a-polyhedron`(3) the affine
   hull of $\Omega_n$ is given by the $2n$ equations for the sums. The sum of the equations for the rows is the sum of the equations for the columns. A linear relation
   $\sum_ir_i\sum_jx_{ij}+\sum_js_j\sum_ix_{ij}=0$ for all $X$ means that $r_i+s_j=0$ for all $i,j$. So this is the only relation up to factors, the rank of the
   equations is $2n-1$, and $n^2-(2n-1)=(n-1)^2$.
1. For $n\ge3$ the polytope $\Omega_n$ has exactly $n^2$ facets, the sets $F_{ij}$ of the $X\in\Omega_n$ with $x_{ij}=0$. First, let $F$ be a facet. By
   {prf:ref}`prop-faces-of-a-polyhedron`(1) there are $i,j$ with $F\subseteq F_{ij}$. Since $F_{ij}\ne\Omega_n$, part (4) of the same proposition shows that $F=F_{ij}$. Conversely, for
   $(k,l)\ne(i,j)$ there is a permutation $\sigma$ with $\sigma(k)=l$ and $\sigma(i)\ne j$, because $n\ge3$. So the mean of all permutation matrices with $\sigma(i)\ne j$ belongs to
   $F_{ij}$, and only its entry $x_{ij}$ is $0$. By {prf:ref}`prop-faces-of-a-polyhedron`(3) the affine hull of $F_{ij}$ is given in $\operatorname{aff}\Omega_n$ by
   the equation $x_{ij}=0$. So $F_{ij}$ is a facet, and these $n^2$ facets are different.

The polytope $\Omega_2$ is a segment. It has only two facets, since $F_{11}=F_{22}$ and $F_{12}=F_{21}$.
:::

% history

Minkowski proved in 1896 that the solutions of a system of homogeneous linear inequalities are the
combinations with nonnegative coefficients of finitely many extreme solutions, and he
characterised the extreme solutions by the rank of the inequalities that they satisfy with
equality (§19, pp. 39–45 of {cite}`Minkowski1896`). He reduced the inhomogeneous case to the
homogeneous one by an additional variable (p. 43 of {cite}`Minkowski1896`), as in the proof of
{prf:ref}`thm-minkowski-weyl`. Kaibel states the theorem in the form given here, names it after
Weyl and Minkowski, and sees the origins of the underlying results on cones in the work of Farkas,
Minkowski, and Weyl (Theorem 8 and Section 3 of {cite}`Kaibel2011`). The description of the faces,
of the recession cone, and of the facets follows his survey (Sections 1.4 and 1.5 of
{cite}`Kaibel2011`). He defines a polytope as a bounded polyhedron (p. 1 of {cite}`Kaibel2011`),
which is the same by {prf:ref}`cor-polytope-convex-hull-of-vertices`(1).

Aliprantis and Border consider finitely many linear inequalities on a vector space of any
dimension. If the set of the solutions is nonempty and compact in a weak topology, then it is a
polytope, and the space has finite dimension (Theorem 7.79 of {cite}`AliprantisBorder2006`). The
proof of {prf:ref}`cor-polytope-convex-hull-of-vertices` in the lecture notes of Schrijver begins
with the vertices and not with cones (Section 2.2 of {cite}`Schrijver2017`).

% formalisation-note

A definition of a polyhedron was not found in Mathlib at this commit. In the directory `Mathlib/Analysis/Convex` there are exposed and extreme subsets, in `Exposed.lean` and `Extreme.lean` (by Yaël Dillies and Bhavik Mehta), the
Krein–Milman theorem, in `KreinMilman.lean` (by Yaël Dillies), and the extreme points of the set of doubly stochastic matrices, in `Birkhoff.lean` (by Bhavik Mehta). The faces of this page are the
exposed subsets there.

The theory of polyhedra is in the directory `TauCeti/Analysis/Convex/Polyhedron` of the library Tau Ceti, for real topological vector spaces, and in part for vector spaces over an
ordered field: the definition in `Basic.lean`, faces in `Face.lean` and `Direction.lean`, vertices in `Extreme.lean`, the Minkowski–Weyl theorem in
`MinkowskiWeyl.lean`, facets in `Facet.lean`, and the uniqueness of irredundant systems in `Irredundant.lean`. The recession cone is in
`TauCeti/Analysis/Convex/Recession/Basic.lean`. The images of polyhedra under arbitrary linear maps, the criterion of {prf:ref}`thm-existence-of-vertices` for unbounded polyhedra, and
the decomposition in {prf:ref}`prop-recession-cone-of-a-polyhedron`(4) were not found there.
