(sec-brouwer-fixed-point-theorem)=
# Brouwer's fixed-point theorem

Brouwer's fixed-point theorem says that every continuous map from a nonempty compact convex subset of a finite-dimensional real vector space
to itself has a fixed point, that is, a point that the map does not move.

For example, let $A$ be a square matrix with nonnegative real entries and with all column sums equal to $1$. The map $x\mapsto Ax$ sends
vectors with nonnegative entries of sum $1$ to vectors of the same kind, and these vectors form a compact convex set. So there is such a
vector $x$ with $Ax=x$. The theorem gives no formula for the fixed point, and there may be many of them, as the identity matrix shows.

This page contains, as its main results, Brouwer's fixed-point theorem ({prf:ref}`thm-brouwer-fixed-point`), the theorem that a ball has no
retraction onto its boundary sphere ({prf:ref}`thm-no-retraction-ball`), from which it is derived, the Poincaré–Miranda theorem on the zeros
of continuous maps on a box ({prf:ref}`thm-poincare-miranda`), and the Knaster–Kuratowski–Mazurkiewicz theorem on coverings of a simplex by
closed sets ({prf:ref}`thm-knaster-kuratowski-mazurkiewicz`).

It also contains the definitions of a retraction ({prf:ref}`def-retraction`) and of the fixed-point property
({prf:ref}`def-fixed-point-property`) with the behaviour of this property under homeomorphisms and retractions
({prf:ref}`prop-fixed-point-property`); a version of the fixed-point theorem in which only the boundary has to be mapped into the set
({prf:ref}`cor-fixed-point-boundary-condition`); examples that show what the hypotheses are for ({prf:ref}`ex-brouwer-hypotheses`); the
consequences for zeros of continuous maps on balls ({prf:ref}`cor-zeros-of-maps-on-balls`) and for eigenvectors of nonnegative matrices
({prf:ref}`cor-nonnegative-matrix-eigenvector`); and Sperner's lemma on the labellings of a triangulated simplex
({prf:ref}`def-sperner-labelling` and {prf:ref}`lem-faces-in-a-triangulation`, {prf:ref}`lem-sperner-labelling`, and
{prf:ref}`lem-fine-triangulations`), which leads to a second proof of the fixed-point theorem, without homology
({prf:ref}`rem-brouwer-by-sperner`).

**Conventions.** The space $\mathbb{R}^n$ has the inner product $\langle x,y\rangle=\sum_ix_iy_i$ and the norm $|x|=\langle
x,x\rangle^{1/2}$. The closed unit ball is $B^n=\{x\in\mathbb{R}^n:|x|\le1\}$, and for $n\ge1$ the unit sphere is
$S^{n-1}=\{x\in\mathbb{R}^n:|x|=1\}$. The space $\mathbb{R}^0$ consists of the point $0$. Subsets carry the subspace topology. All norms on
a finite-dimensional real vector space are equivalent ({prf:ref}`thm-finite-dimensional-norms`), so the closed sets, the compact sets, and
the continuous maps do not depend on the norm. The convex hull of a set $s$ is $\operatorname{conv}(s)$. On
[](#sec-fundamental-group-circle) the two theorems on the ball are proved for $n=2$ in another way, with winding numbers
({prf:ref}`thm-brouwer-disc` and {prf:ref}`cor-no-retraction-disc`).

(sec-brouwer-retractions)=
## Retractions and the fixed-point property

:::{prf:definition} Retraction
:label: def-retraction

Let $X$ be a topological space and $A\subseteq X$ a subset with the subspace topology. A *retraction* of $X$ onto $A$ is a continuous map
$r\colon X\to A$ with $r(a)=a$ for all $a\in A$. If there is one, $A$ is a *retract* of $X$.
:::

:::{prf:definition} Fixed-point property
:label: def-fixed-point-property

Let $f\colon X\to X$ be a map of a set $X$ to itself. A *fixed point* of $f$ is an $x\in X$ with $f(x)=x$. A topological space $X$ has the
*fixed-point property* if every continuous map $f\colon X\to X$ has a fixed point.
:::

The empty space does not have the fixed-point property, because its only map to itself has no fixed point. A space with one point has it.

:::{prf:proposition} Homeomorphisms and retracts
:label: prop-fixed-point-property

Let $X$ be a topological space with the fixed-point property.

1. Every space that is homeomorphic to $X$ has the fixed-point property.
1. Every retract of $X$ has the fixed-point property.
:::

:::{prf:proof}
(1) Let $h\colon X\to Y$ be a homeomorphism and $g\colon Y\to Y$ a continuous map. The map $h^{-1}\circ g\circ h\colon X\to X$ is
continuous, so there is an $x\in X$ with $h^{-1}(g(h(x)))=x$. Then $g(h(x))=h(x)$.

(2) Let $r\colon X\to A$ be a retraction, $i\colon A\to X$ the inclusion, and $g\colon A\to A$ a continuous map. The map $i\circ g\circ
r\colon X\to X$ is continuous, so there is an $x\in X$ with $g(r(x))=x$. Since the values of $g$ belong to $A$, we have $x\in A$. Hence
$r(x)=x$ and $g(x)=x$.
:::

:::{prf:theorem} No-retraction theorem
:label: thm-no-retraction-ball

Let $n\ge1$, and let $B^n=\{x\in\mathbb{R}^n:|x|\le1\}$ and $S^{n-1}=\{x\in\mathbb{R}^n:|x|=1\}$ be the closed unit ball and the unit sphere
for the Euclidean norm $|\cdot|$. There is no retraction of $B^n$ onto $S^{n-1}$.
:::

:::{prf:proof}
Let $r\colon B^n\to S^{n-1}$ be a retraction. The map

$$
h\colon S^{n-1}\times[0,1]\to S^{n-1},\qquad h(x,t)=r(tx)
$$

is continuous, $h(x,0)=r(0)$ does not depend on $x$, and $h(x,1)=r(x)=x$. So the identity map of $S^{n-1}$ is homotopic to a constant map
({prf:ref}`def-homotopy`). As $S^{n-1}$ is not empty, it is contractible ({prf:ref}`def-contractible-space`). This contradicts
{prf:ref}`prop-homology-spheres`(2) for $d=n-1$.
:::

(sec-brouwer-compact-convex-sets)=
## The fixed-point theorem

:::{prf:theorem} Brouwer's fixed-point theorem
:label: thm-brouwer-fixed-point

Let $E$ be a finite-dimensional real normed space, and let $C\subseteq E$ be a nonempty compact convex set. Every continuous map $f\colon
C\to C$ has a fixed point.
:::

:::{prf:proof}
*The ball.* We show that $B^n$ has the fixed-point property. This is clear for $n=0$, because $B^0$ has one point. Let $n\ge1$, and suppose
that $f\colon B^n\to B^n$ is continuous and has no fixed point. For $x\in B^n$ put $u(x)=x-f(x)$. This vector is not $0$. The points
$x+tu(x)$ with $t\ge0$ are the points of the ray from $f(x)$ through $x$ that do not lie before $x$, and we take the one that is on the
sphere. For $t\in\mathbb{R}$ we have

$$
|x+tu(x)|^2=|u(x)|^2t^2+2\langle x,u(x)\rangle t+|x|^2 .
$$

Since $|x|\le1$, the number under the root in

$$
t(x)=\frac{-\langle x,u(x)\rangle+\sqrt{\langle x,u(x)\rangle^2+|u(x)|^2(1-|x|^2)}}{|u(x)|^2}
$$

is not negative, and $t(x)$ is a solution of the equation $|x+tu(x)|^2=1$. The function $t\colon B^n\to\mathbb{R}$ is continuous. So

$$
r\colon B^n\to S^{n-1},\qquad r(x)=x+t(x)u(x)
$$

is a continuous map. Let $|x|=1$. By the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`) and $|f(x)|\le1$ we have $\langle
x,u(x)\rangle=1-\langle x,f(x)\rangle\ge0$. The root in the formula for $t(x)$ is therefore equal to $\langle x,u(x)\rangle$, so $t(x)=0$
and $r(x)=x$. Hence $r$ is a retraction of $B^n$ onto $S^{n-1}$, in contradiction to {prf:ref}`thm-no-retraction-ball`.

*The general case.* Let $n=\dim E$, and let $T\colon E\to\mathbb{R}^n$ be a linear bijection. The function $x\mapsto|T(x)|$ is a norm on
$E$. It is equivalent to the given norm by {prf:ref}`thm-finite-dimensional-norms`, so $T$ is a homeomorphism. The set $T(C)$ is compact
({prf:ref}`prop-compact-sets`(3)), and hence bounded ({prf:ref}`thm-heine-borel`(3) for $n\ge1$). If we multiply $T$ by a small positive
number, we have $D=T(C)\subseteq B^n$. The set $D$ is nonempty, convex, and compact, so it is closed in $\mathbb{R}^n$
({prf:ref}`thm-compact-sets-hausdorff`). The space $\mathbb{R}^n$ is a Hilbert space ({prf:ref}`ex-hilbert-spaces`(1)). By
{prf:ref}`thm-closed-convex-projection`(1) and (3) every $x\in\mathbb{R}^n$ has a unique nearest point $P(x)$ in $D$, and the map
$P\colon\mathbb{R}^n\to D$ is continuous. If $x\in D$, then $P(x)=x$. So the restriction of $P$ to $B^n$ is a retraction of $B^n$ onto $D$.
By {prf:ref}`prop-fixed-point-property`(2) the set $D$ has the fixed-point property, and by {prf:ref}`prop-fixed-point-property`(1) so does
$C$, which is homeomorphic to $D$.
:::

If $C$ is an interval $[a,b]$, the theorem follows from the intermediate value theorem for the function $x\mapsto x-f(x)$ (compare
{prf:ref}`cor-fixed-points-intervals`).

The no-retraction theorem follows from the fixed-point theorem in turn. If $r$ were a retraction of $B^n$ onto $S^{n-1}$ with $n\ge1$, then
a fixed point $x$ of the continuous map $x\mapsto-r(x)$ of $B^n$ to itself would satisfy $|x|=1$, so $x=-r(x)=-x$, which is impossible.

The values of the map need not all lie in the set. It is enough that the boundary is mapped into it. Recall that the frontier of a set is
its closure without its interior ({prf:ref}`def-interior-closure`).

:::{prf:corollary} The boundary condition
:label: cor-fixed-point-boundary-condition

Let $E$ be a finite-dimensional real normed space, let $C\subseteq E$ be a nonempty compact convex set, and let $\partial C$ be the frontier
of $C$ in $E$. Let $f\colon C\to E$ be a continuous map with $f(x)\in C$ for all $x\in\partial C$. Then there is an $x\in C$ with $f(x)=x$.
:::

:::{prf:proof}
A linear bijection from $E$ to $\mathbb{R}^n$ gives an inner product on $E$. Its norm $|\cdot|$ defines the topology of $E$ by
{prf:ref}`thm-finite-dimensional-norms`, and $E$ is complete for it. The set $C$ is compact, so it is closed
({prf:ref}`thm-compact-sets-hausdorff`). Let $P\colon E\to C$ be the map that sends a point to its nearest point in $C$ for the norm
$|\cdot|$. It is continuous by {prf:ref}`thm-closed-convex-projection`(3). By {prf:ref}`thm-brouwer-fixed-point` the continuous map $P\circ
f\colon C\to C$ has a fixed point $x$, so $x=P(f(x))$.

Suppose that $f(x)\notin C$. Then $x$ is not in $\partial C$. As $C$ is closed, $x$ is in the interior of $C$, so there is a $t\in(0,1]$
with $x'=x+t(f(x)-x)\in C$. Moreover $f(x)\ne x$, and $|f(x)-x'|=(1-t)|f(x)-x|<|f(x)-x|$. This contradicts the choice of $x$ as the point of
$C$ nearest to $f(x)$. Hence $f(x)\in C$, and $x=P(f(x))=f(x)$.
:::

:::{prf:example} The hypotheses of the theorem
:label: ex-brouwer-hypotheses

The following sets do not have the fixed-point property. In (1), (2), and (4) the set is not compact, and in (3) it is not convex, so
{prf:ref}`thm-brouwer-fixed-point` does not apply. In (1), (2), and (3) let $|\cdot|$ be the Euclidean norm of $\mathbb{R}^n$.

1. The space $\mathbb{R}^n$ with $n\ge1$ is closed and convex, but not bounded. For $u\ne0$ the translation $x\mapsto x+u$ has no fixed
   point.
1. The open unit ball $U$ of $\mathbb{R}^n$ with $n\ge1$ is bounded and convex, but not closed. Let $e\in\mathbb{R}^n$ with $|e|=1$. The map
   $x\mapsto\frac12(x+e)$ sends $U$ to $U$, and its only fixed point in $\mathbb{R}^n$ is $e\notin U$.
1. The unit sphere $S^{n-1}$ of $\mathbb{R}^n$ with $n\ge1$ is compact, but not convex. The map $x\mapsto-x$ has no fixed point in
   $S^{n-1}$. So $S^{n-1}$ is not a retract of the closed unit ball $B^n$ of $\mathbb{R}^n$, by {prf:ref}`prop-fixed-point-property`(2).
1. The closed unit ball $B$ of the real Hilbert space $\ell^2$ is bounded, closed, and convex, but $\ell^2$ has infinite dimension, and $B$
   is not compact. The map

   $$
   f\colon B\to B,\qquad f(x)=(1-\|x\|,x_1,x_2,x_3,\dots)
   $$

   is continuous and has no fixed point.
:::

:::{prf:proof}
The set in (1) is not bounded and the set in (2) is not closed, so they are not compact, and the sphere in (3) is compact
({prf:ref}`thm-heine-borel`(3)). The sphere is not convex, because it contains $x$ and $-x$ for every unit vector $x$, but not $0$. The rest
of (1) is clear. In (2) we have $\frac12|x+e|\le\frac12(|x|+1)<1$ for $x\in U$, and $x=\frac12(x+e)$ means that $x=e$. In (3) the equation
$x=-x$ gives $x=0\notin S^{n-1}$, and $B^n$ has the fixed-point property by {prf:ref}`thm-brouwer-fixed-point`, so
{prf:ref}`prop-fixed-point-property`(2) applies.

(4) Let $x\in B$ and $s=\|x\|\in[0,1]$. Then $\|f(x)\|^2=(1-s)^2+s^2\le(1-s)+s=1$, so $f(x)\in B$. For $x,y\in B$ we have

$$
\|f(x)-f(y)\|^2=(\|x\|-\|y\|)^2+\|x-y\|^2\le2\|x-y\|^2,
$$

so $f$ is continuous. Suppose that $f(x)=x$. Then $x_1=1-\|x\|$ and $x_{k+1}=x_k$ for all $k\ge1$, so all coordinates of $x$ are equal to
$1-\|x\|$. Since $\sum_kx_k^2<\infty$, this number is $0$. Hence $x=0$ and $\|x\|=1$, which is impossible. The set $B$ is not compact,
because the unit vectors $e_1,e_2,\dots$ in $B$ have the mutual distances $\sqrt2$, so no subsequence of $(e_k)$ converges, and $B$ is not
sequentially compact ({prf:ref}`thm-compact-metric-spaces`).
:::

A fixed point need not be unique, since every point is fixed by the identity map. This is a difference from contractions of a nonempty
complete metric space, which have exactly one fixed point, the limit of the iterates of any point (compare
{prf:ref}`thm-banach-fixed-point`).

(sec-brouwer-zeros)=
## Zeros of continuous maps and eigenvectors

A point $x$ is a fixed point of $f$ if and only if it is a zero of $x\mapsto x-f(x)$. In this form the fixed-point theorem for a box is a
version of the intermediate value theorem in several variables.

:::{prf:theorem} Poincaré–Miranda theorem
:label: thm-poincare-miranda

Let $n\ge1$, let $a_i<b_i$ be real numbers for $1\le i\le n$, and let $Q=[a_1,b_1]\times\dots\times[a_n,b_n]$. Let $f=(f_1,\dots,f_n)\colon
Q\to\mathbb{R}^n$ be a continuous map such that for every $i$ and every $x\in Q$

$$
f_i(x)\le0\ \text{ if }\ x_i=a_i\qquad\text{and}\qquad f_i(x)\ge0\ \text{ if }\ x_i=b_i .
$$

Then there is an $x\in Q$ with $f(x)=0$.
:::

:::{prf:proof}
For $x\in Q$ let $g(x)\in Q$ be the point with the coordinates

$$
g_i(x)=\min\bigl(b_i,\max(a_i,x_i-f_i(x))\bigr)\qquad(1\le i\le n).
$$

The map $g\colon Q\to Q$ is continuous, and $Q$ is nonempty, convex, closed, and bounded, so it is compact ({prf:ref}`thm-heine-borel`). By
{prf:ref}`thm-brouwer-fixed-point` there is an $x\in Q$ with $g(x)=x$. Let $1\le i\le n$. Suppose that $f_i(x)>0$. Then $x_i-f_i(x)<x_i\le
b_i$, so $x_i=g_i(x)=\max(a_i,x_i-f_i(x))$. This maximum is not $x_i-f_i(x)$, so $x_i=a_i$, and $f_i(x)\le0$ by hypothesis, a contradiction.
Suppose that $f_i(x)<0$. Then $x_i-f_i(x)>x_i\ge a_i$, so $x_i=g_i(x)=\min(b_i,x_i-f_i(x))$. This minimum is not $x_i-f_i(x)$, so $x_i=b_i$,
and $f_i(x)\ge0$, a contradiction. Hence $f_i(x)=0$ for all $i$.
:::

For $n=1$ this is the intermediate value theorem for a continuous function $f$ on $[a,b]$ with $f(a)\le0\le f(b)$. The theorem contains the
fixed-point theorem for $Q$: if $g\colon Q\to Q$ is continuous, the map $f(x)=x-g(x)$ satisfies the hypotheses, because $g_i(x)\ge a_i$ and
$g_i(x)\le b_i$ for all $x\in Q$, and its zeros are the fixed points of $g$.

:::{prf:corollary} Zeros of maps on a ball
:label: cor-zeros-of-maps-on-balls

Let $n\ge1$, and let $\langle\cdot,\cdot\rangle$ and $|\cdot|$ be the standard inner product and the Euclidean norm of $\mathbb{R}^n$.

1. Let $R>0$ and $B=\{x\in\mathbb{R}^n:|x|\le R\}$, and let $v\colon B\to\mathbb{R}^n$ be a continuous map. Suppose that there are no
   $x\in\mathbb{R}^n$ with $|x|=R$ and $\lambda>0$ with $v(x)=-\lambda x$. Then there is an $x\in B$ with $v(x)=0$. The hypothesis is
   satisfied if $\langle v(x),x\rangle\ge0$ for all $x$ with $|x|=R$.
1. Let $v\colon\mathbb{R}^n\to\mathbb{R}^n$ be a continuous map such that $\langle v(x),x\rangle/|x|\to\infty$ as $|x|\to\infty$. Then $v$
   is surjective.
:::

:::{prf:proof}
(1) Suppose that $v$ has no zero in $B$. Then $f(x)=-Rv(x)/|v(x)|$ defines a continuous map $f\colon B\to B$. The set $B$ is nonempty and
convex, and it is compact by {prf:ref}`thm-heine-borel`. So $f$ has a fixed point $x$ by {prf:ref}`thm-brouwer-fixed-point`. We have
$|x|=|f(x)|=R$ and $v(x)=-\lambda x$ with $\lambda=|v(x)|/R>0$, which is excluded. If $v(x)=-\lambda x$ with $|x|=R$ and $\lambda>0$, then
$\langle v(x),x\rangle=-\lambda R^2<0$. This proves the last assertion.

(2) Let $y\in\mathbb{R}^n$. There is an $R>0$ with $\langle v(x),x\rangle\ge|y|\,|x|$ for all $x$ with $|x|=R$. For these $x$ we have
$\langle v(x)-y,x\rangle\ge|y|\,|x|-\langle y,x\rangle\ge0$ by the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`). So (1) for
the map $x\mapsto v(x)-y$ gives an $x$ with $v(x)=y$.
:::

:::{prf:corollary} Eigenvectors of nonnegative matrices
:label: cor-nonnegative-matrix-eigenvector

Let $n\ge1$, and let $A=(a_{ij})$ be a real $n\times n$ matrix with $a_{ij}\ge0$ for all $i$ and $j$. There are a real number $\lambda\ge0$
and an $x\in\mathbb{R}^n$ with $x_i\ge0$ for all $i$, $\sum_ix_i=1$, and $Ax=\lambda x$. If $A$ is column stochastic, then $\lambda=1$ for
every such pair.
:::

:::{prf:proof}
Let $\Delta=\{x\in\mathbb{R}^n:x_i\ge0\text{ for all }i,\ \sum_ix_i=1\}$. This set is nonempty, convex, closed, and bounded, so it is
compact ({prf:ref}`thm-heine-borel`). For $x\in\Delta$ all entries of $Ax$ are nonnegative. Let $s(x)=\sum_i(Ax)_i\ge0$. If $s(x)=0$ for
some $x\in\Delta$, then $Ax=0$, and $\lambda=0$ has the property. Otherwise $x\mapsto s(x)^{-1}Ax$ is a continuous map from $\Delta$ to
$\Delta$. By {prf:ref}`thm-brouwer-fixed-point` it has a fixed point $x$, and $Ax=s(x)x$.

If $A$ is column stochastic, that is, $\sum_ia_{ij}=1$ for all $j$, and if $Ax=\lambda x$ with $x\in\Delta$, then

$$
\lambda=\sum_i\lambda x_i=\sum_i\sum_ja_{ij}x_j=\sum_jx_j\sum_ia_{ij}=\sum_jx_j=1 .
$$
:::

(sec-sperner-lemma)=
## Sperner's lemma and coverings of a simplex

This subsection gives a second proof of the fixed-point theorem. It counts simplices in a triangulation and uses no homology. Sperner's
lemma on labellings must not be confused with Sperner's theorem on antichains of sets (compare {prf:ref}`thm-sperner`).

:::{prf:definition} Triangulations and Sperner labellings
:label: def-sperner-labelling

Let $m\ge n\ge0$, let $p_0,\dots,p_n$ be affinely independent points of $\mathbb{R}^m$, and let
$\Delta=\operatorname{conv}\{p_0,\dots,p_n\}$. Let $A$ be the affine span of $p_0,\dots,p_n$. These points form an affine basis of $A$. Let
$\lambda_0,\dots,\lambda_n\colon A\to\mathbb{R}$ be its coordinate functions ({prf:ref}`def-affine-basis`). So $x=\sum_i\lambda_i(x)p_i$ and
$\sum_i\lambda_i(x)=1$ for $x\in A$, and $x\in\Delta$ if and only if $\lambda_i(x)\ge0$ for all $i$. For $0\le i\le n$ put

$$
\Delta_i=\{x\in\Delta:\lambda_i(x)=0\}.
$$

If $n\ge1$, this is the convex hull of the points $p_j$ with $j\ne i$ ({prf:ref}`prop-closed-and-open-simplices`). It is the face *opposite*
$p_i$.

1. A *triangulation* of $\Delta$ is a finite geometric simplicial complex $K$ in $\mathbb{R}^m$
   ({prf:ref}`def-geometric-simplicial-complex`) whose underlying space is $\Delta$. Its simplices are finite sets $\sigma$ of points of
   $\Delta$, and $\sigma$ is an $r$-simplex if it has $r+1$ elements. The *mesh* of $K$ is the largest of the diameters of the sets
   $\operatorname{conv}(\sigma)$ with $\sigma\in K$, for the metric $|x-y|$.
1. A *Sperner labelling* of a triangulation $K$ of $\Delta$ is a map $\ell\colon V(K)\to\{0,\dots,n\}$ on the set $V(K)$ of the vertices of
   $K$ such that $\lambda_{\ell(v)}(v)>0$ for all $v\in V(K)$. An $n$-simplex $\sigma\in K$ is *fully labelled* if
   $\ell(\sigma)=\{0,\dots,n\}$.
:::

The condition on $\ell$ says that the label of $v$ is the index of a vertex of the smallest face of $\Delta$ that contains $v$. The point
$p_i$ is a vertex of $K$: it belongs to $\operatorname{conv}(\sigma)$ for some $\sigma\in K$, and as $\lambda_i(p_i)=1$ and $\lambda_i<1$ on
$\Delta\setminus\{p_i\}$, it is a convex combination of points of $\sigma$ only if $p_i\in\sigma$. Its label is $\ell(p_i)=i$, and a vertex
of $K$ in the segment from $p_i$ to $p_j$ has one of the labels $i$ and $j$. For $n=1$ a triangulation is a subdivision of a segment into
finitely many segments. One end has the label $0$ and the other end the label $1$, so the number of the segments whose ends have different
labels is odd. Sperner's lemma is the same assertion for all $n$. Its proof goes by induction on $n$ and uses the following description of
the simplices with $n$ vertices.

:::{prf:lemma} Simplices of codimension one
:label: lem-faces-in-a-triangulation

Let $m\ge n\ge1$, let $\Delta$ be the convex hull of affinely independent points $p_0,\dots,p_n$ of $\mathbb{R}^m$, with the opposite faces
$\Delta_0,\dots,\Delta_n$, and let $K$ be a triangulation of $\Delta$.

1. For $0\le i\le n$ the set $K_i=\{\sigma\in K:\sigma\subseteq\Delta_i\}$ is a triangulation of $\Delta_i$.
1. Every simplex of $K$ has at most $n+1$ elements. Let $\sigma\in K$ be an $(n-1)$-simplex. If $\sigma\subseteq\Delta_i$ for some $i$, then
   $\sigma$ is contained in exactly one $n$-simplex of $K$. Otherwise $\sigma$ is contained in exactly two $n$-simplices of $K$.
:::

:::{prf:proof}
Let $A$ and $\lambda_0,\dots,\lambda_n$ be as in {prf:ref}`def-sperner-labelling`. The functions $\lambda_i$ respect affine combinations
({prf:ref}`thm-barycentric-coordinates`(2)).

(1) The set $K_i$ is a finite geometric simplicial complex, since the conditions pass from $K$ to $K_i$. If $\sigma\in K_i$, then
$\operatorname{conv}(\sigma)\subseteq\Delta_i$, because $\Delta_i$ is convex. Conversely let $x\in\Delta_i$. There is a $\tau\in K$ with
$x\in\operatorname{conv}(\tau)$, so $x=\sum_{v\in\tau}w_vv$ with $w_v\ge0$ and $\sum_vw_v=1$. From

$$
0=\lambda_i(x)=\sum_{v\in\tau}w_v\lambda_i(v)
$$

and $\lambda_i(v)\ge0$ we get $\lambda_i(v)=0$ for all $v$ in the set $\sigma=\{v\in\tau:w_v>0\}$. This set is not empty, so $\sigma\in K_i$
and $x\in\operatorname{conv}(\sigma)$.

(2) The affine space $A$ has the dimension $n$, and the simplices of $K$ are affinely independent subsets of $A$. So they have at most $n+1$
elements, and an affinely independent subset of $A$ with $n+1$ elements is an affine basis of $A$
({prf:ref}`prop-affine-independence-and-dimension`(1) and (3)). Let $\sigma\in K$ have $n$ elements, let $L$ be its affine span, which has
the dimension $n-1$, and let

$$
p=\frac1n\sum_{v\in\sigma}v .
$$

*Step 1. The simplices that contain points near $p$.* Let $\tau\in K$ with $p\in\operatorname{conv}(\tau)$. Then
$p\in\operatorname{conv}(\sigma)\cap\operatorname{conv}(\tau)\subseteq\operatorname{conv}(\sigma\cap\tau)$. So $p$ is an affine combination
of the points of $\sigma\cap\tau$. As $\sigma$ is affinely independent, $p$ is an affine combination of points of $\sigma$ in only one way,
and there all coefficients are $\frac1n\ne0$. Hence $\sigma\cap\tau=\sigma$ and $\sigma\subseteq\tau$. For every $\tau\in K$ the set
$\operatorname{conv}(\tau)$ is the image of the closed and bounded set of the families $(w_v)_{v\in\tau}$ with $w_v\ge0$ and $\sum_vw_v=1$
under the continuous map $(w_v)_v\mapsto\sum_vw_vv$ ({prf:ref}`thm-convex-hull-combinations`), so it is compact
({prf:ref}`thm-heine-borel`(3) and {prf:ref}`prop-compact-sets`(3)) and closed ({prf:ref}`thm-compact-sets-hausdorff`). By what has been
shown, $p$ is not in the closed set $\bigcup\operatorname{conv}(\tau)$, where $\tau$ runs through the simplices of $K$ with
$\sigma\not\subseteq\tau$. So there is a $\delta>0$ such that every $x\in\Delta$ with $|x-p|<\delta$ is contained in
$\operatorname{conv}(\tau)$ for some $\tau\in K$ with $\sigma\subseteq\tau$.

*Step 2. The two sides of $\sigma$.* Let $h\colon A\to\mathbb{R}$ be an affine function whose zeros are the points of $L$. Such functions
exist: the set $\sigma$ is contained in an affine basis $\sigma\cup\{w\}$ of $A$ ({prf:ref}`prop-affine-independence-and-dimension`(2) and
(3)), and the coordinate function of $w$ is one. An $n$-simplex of $K$ that contains $\sigma$ is of the form $\tau=\sigma\cup\{v\}$ with
$v\notin L$, so $h(v)\ne0$. We claim the following for each sign $\varepsilon\in\{1,-1\}$.

- (a) There is at most one $n$-simplex $\sigma\cup\{v\}\in K$ with $\varepsilon h(v)>0$.
- (b) There is such an $n$-simplex if and only if there is a $q\in\Delta$ with $\varepsilon h(q)>0$.

Let $\tau=\sigma\cup\{v\}\in K$ with $\varepsilon h(v)>0$, and let $\mu_u$ for $u\in\tau$ be the coordinate functions of the affine basis
$\tau$ of $A$. The affine functions $\mu_v$ and $h/h(v)$ have the value $1$ at $v$ and the value $0$ at the points of $\sigma$, so they are
equal ({prf:ref}`thm-barycentric-coordinates`(3)). Let $q\in A$ with $\varepsilon h(q)>0$. For $0<t<1$ we have

$$
\mu_v\bigl((1-t)p+tq\bigr)=t\,\frac{h(q)}{h(v)}>0,\qquad \mu_u\bigl((1-t)p+tq\bigr)=\frac{1-t}n+t\mu_u(q)\quad(u\in\sigma).
$$

The numbers on the right are positive if $t$ is small. Hence

$$
(1-t)p+tq\in\operatorname{conv}(\tau)\qquad\text{for all sufficiently small }t>0 .
$$ (eq-sperner-cone)

(a) Let $\sigma\cup\{v\}$ and $\sigma\cup\{v'\}$ be two different simplices in $K$ with $\varepsilon h(v)>0$ and $\varepsilon h(v')>0$. By
{eq}`eq-sperner-cone` for both of them and $q=v$, the point $x=(1-t)p+tv$ belongs to

$$
\operatorname{conv}(\sigma\cup\{v\})\cap\operatorname{conv}(\sigma\cup\{v'\})\subseteq\operatorname{conv}(\sigma)\subseteq L
$$

if $t>0$ is small. So $h(x)=0$. But $h(x)=th(v)\ne0$, a contradiction.

(b) If $\sigma\cup\{v\}\in K$ with $\varepsilon h(v)>0$, we can take $q=v$. Conversely let $q\in\Delta$ with $\varepsilon h(q)>0$. For small
$t\in(0,1)$ the point $x=(1-t)p+tq\in\Delta$ satisfies $|x-p|<\delta$. By Step 1 there is a $\tau\in K$ with $\sigma\subseteq\tau$ and
$x\in\operatorname{conv}(\tau)$. Since $h(x)=th(q)\ne0$, the point $x$ is not in $L$, so $\tau\ne\sigma$ and $\tau=\sigma\cup\{v\}$ for some
$v$. The number $h(x)$ is the product of $h(v)$ and the coefficient of $v$ in a convex combination, so $h(v)$ has the same sign as $h(x)$
and $h(q)$. Hence $\varepsilon h(v)>0$.

*Step 3. The number of the $n$-simplices.* By Step 2 the number of the $n$-simplices of $K$ that contain $\sigma$ is the number of the signs
that $h$ takes on $\Delta$.

Let $\sigma\subseteq\Delta_i$. The zeros of $\lambda_i$ on $A$ form the affine span of the $n$ points $p_j$ with $j\ne i$, which has the
dimension $n-1$ and contains $L$. So it is equal to $L$, and we can take $h=\lambda_i$ in Step 2. Then $h\ge0$ on $\Delta$ and $h(p_i)=1$.
So there is exactly one $n$-simplex that contains $\sigma$.

Suppose that $\sigma\not\subseteq\Delta_i$ for all $i$. For every $i$ there is a $v\in\sigma$ with $\lambda_i(v)>0$, so
$\lambda_i(p)=\frac1n\sum_{v\in\sigma}\lambda_i(v)>0$. Let $w\in A$ with $h(w)=1$. For small $t>0$ the points $x_\pm=p\pm t(w-p)$ of $A$
satisfy $\lambda_i(x_\pm)=\lambda_i(p)\pm t(\lambda_i(w)-\lambda_i(p))>0$ for all $i$. So they belong to $\Delta$, and $h(x_\pm)=\pm t$.
Hence $h$ takes both signs on $\Delta$, and there are exactly two $n$-simplices that contain $\sigma$.
:::

:::{prf:lemma} Sperner's lemma
:label: lem-sperner-labelling

Let $m\ge n\ge0$, let $\Delta$ be the convex hull of affinely independent points $p_0,\dots,p_n$ of $\mathbb{R}^m$, let $K$ be a
triangulation of $\Delta$, and let $\ell$ be a Sperner labelling of $K$. The number of the fully labelled $n$-simplices of $K$ is odd. In
particular there is at least one.
:::

:::{prf:proof}
We use induction on $n$. For $n=0$ we have $\Delta=\{p_0\}$ and $K=\{\{p_0\}\}$. The only simplex has the label $0$, and it is fully
labelled.

Let $n\ge1$. Let $N$ be the number of the fully labelled $n$-simplices, and let $M$ be the number of the pairs $(\sigma,\tau)$ of an
$(n-1)$-simplex $\sigma\in K$ with $\ell(\sigma)=\{0,\dots,n-1\}$ and an $n$-simplex $\tau\in K$ with $\sigma\subseteq\tau$. We compute $M$
modulo $2$ in two ways.

Let $\tau\in K$ be an $n$-simplex. If $\tau$ is fully labelled, then $\ell$ is injective on $\tau$, and $\tau$ occurs in exactly one pair,
in which $\sigma$ is $\tau$ without the vertex that has the label $n$. If $\ell(\tau)=\{0,\dots,n-1\}$, then exactly one label occurs at two
vertices $v$ and $v'$ of $\tau$ and the other labels occur once. So $\tau$ occurs in exactly two pairs, with $\sigma=\tau\setminus\{v\}$ and
with $\sigma=\tau\setminus\{v'\}$. In all other cases $\{0,\dots,n-1\}\not\subseteq\ell(\tau)$, and $\tau$ occurs in no pair. Hence $M\equiv
N\pmod2$.

Let $\sigma\in K$ be an $(n-1)$-simplex with $\ell(\sigma)=\{0,\dots,n-1\}$. By {prf:ref}`lem-faces-in-a-triangulation`(2) it occurs in one
pair if it is contained in one of the faces $\Delta_i$, and in two pairs otherwise. If $\sigma\subseteq\Delta_i$, then $i=n$, because for
$i<n$ the vertex $v\in\sigma$ with $\ell(v)=i$ satisfies $\lambda_i(v)>0$. So $M$ has the same parity as the number $N'$ of the
$(n-1)$-simplices $\sigma\in K$ with $\sigma\subseteq\Delta_n$ and $\ell(\sigma)=\{0,\dots,n-1\}$.

By {prf:ref}`lem-faces-in-a-triangulation`(1) the set $K_n=\{\sigma\in K:\sigma\subseteq\Delta_n\}$ is a triangulation of
$\Delta_n=\operatorname{conv}\{p_0,\dots,p_{n-1}\}$. The barycentric coordinates of a point $x\in\Delta_n$ with respect to
$p_0,\dots,p_{n-1}$ are $\lambda_0(x),\dots,\lambda_{n-1}(x)$. A vertex $v$ of $K_n$ satisfies $\lambda_n(v)=0$, so $\ell(v)\ne n$, and
$\lambda_{\ell(v)}(v)>0$. Hence the restriction of $\ell$ to $V(K_n)$ is a Sperner labelling of $K_n$, and $N'$ is the number of its fully
labelled $(n-1)$-simplices. By induction $N'$ is odd, and $N\equiv M\equiv N'\pmod2$.
:::

:::{prf:lemma} Fine triangulations
:label: lem-fine-triangulations

Let $m\ge n\ge0$, let $\Delta$ be the convex hull of affinely independent points $p_0,\dots,p_n$ of $\mathbb{R}^m$, and let $\varepsilon>0$.
There is a triangulation of $\Delta$ with a mesh less than $\varepsilon$.
:::

:::{prf:proof}
The set of all nonempty subsets of $\{p_0,\dots,p_n\}$ is a geometric simplicial complex by
{prf:ref}`prop-geometric-simplicial-complexes`(3), and it is a triangulation of $\Delta$. Let $D$ be its mesh. We show that for every
triangulation $K$ of $\Delta$ with the mesh $d$ there is a triangulation $K_1$ of $\Delta$ with a mesh of at most $\frac n{n+1}d$. If we
apply this $k$ times, we get a triangulation with a mesh of at most $\bigl(\frac n{n+1}\bigr)^kD$, which is less than $\varepsilon$ if $k$
is large.

For $\sigma\in K$ let $n_\sigma$ be the number of the elements of $\sigma$, and let

$$
\beta(\sigma)=\frac1{n_\sigma}\sum_{v\in\sigma}v\in\operatorname{conv}(\sigma).
$$

Let $K_1$ be the set of the sets $\{\beta(\sigma_0),\dots,\beta(\sigma_k)\}$ with $k\ge0$, $\sigma_0,\dots,\sigma_k\in K$, and
$\sigma_0\subsetneq\dots\subsetneq\sigma_k$. So $K_1$ is the image of the barycentric subdivision $K'$
({prf:ref}`def-barycentric-subdivision`) under the map $\beta$.

*$K_1$ is a triangulation of $\Delta$.* Consider the map

$$
g\colon|K'|\to\mathbb{R}^m,\qquad g(t)=\sum_{\sigma\in K}t(\sigma)\beta(\sigma).
$$

It is the composite of the bijection $h\colon|K'|\to|K|$, $h(t)=\sum_\sigma t(\sigma)b_\sigma$, of {prf:ref}`thm-barycentric-subdivision`
and the map $|K|\to\mathbb{R}^m$, $s\mapsto\sum_vs(v)v$, because the latter map sends the convex combination $\sum_\sigma t(\sigma)b_\sigma$
of functions to the convex combination $\sum_\sigma t(\sigma)\beta(\sigma)$ of points. By {prf:ref}`prop-geometric-simplicial-complexes`(2)
the second map is injective with the image $\Delta$. So $g$ is injective, and its image is $\Delta$. We draw four conclusions.

First, $\beta$ is injective, because $\beta(\sigma)$ is the value of $g$ at the point of $|K'|$ with the support $\{\sigma\}$. So $K_1$ is
an abstract simplicial complex, and it is finite.

Second, let $c=\{\sigma_0,\dots,\sigma_k\}\in K'$. The set $\beta(c)$ is affinely independent. Otherwise there are real numbers
$u_0,\dots,u_k$, not all $0$, with $\sum_ju_j=0$ and $\sum_ju_j\beta(\sigma_j)=0$. For small $s>0$ the numbers $\frac1{k+1}+su_j$ are
positive, and their sum is $1$. The two points of $|K'|$ with the coordinates $\frac1{k+1}$ and $\frac1{k+1}+su_j$ at the vertices
$\sigma_j$ are different and have the same image under $g$, a contradiction.

Third, let $c,c'\in K'$ and $x\in\operatorname{conv}(\beta(c))\cap\operatorname{conv}(\beta(c'))$. Then $x=g(t)=g(t')$ for points
$t,t'\in|K'|$ with supports contained in $c$ and in $c'$. Since $g$ is injective, $t=t'$ has a support in $c\cap c'$, so
$x\in\operatorname{conv}(\beta(c\cap c'))=\operatorname{conv}(\beta(c)\cap\beta(c'))$, where the last step uses that $\beta$ is injective.

Fourth, the union of the sets $\operatorname{conv}(\beta(c))$ with $c\in K'$ is the image of $g$, that is, $\Delta$. So $K_1$ is a
triangulation of $\Delta$.

*The mesh of $K_1$.* Let $s\subseteq\mathbb{R}^m$ be a finite nonempty set and $x=\sum_{a\in s}w_aa$ a convex combination. For every
$y\in\mathbb{R}^m$ we have

$$
|x-y|=\Bigl|\sum_{a\in s}w_a(a-y)\Bigr|\le\sum_{a\in s}w_a|a-y|\le\max_{a\in s}|a-y| .
$$ (eq-sperner-diameter)

If we apply this twice, we see that the diameter of $\operatorname{conv}(s)$ is the largest distance between two points of $s$. So it is
enough to show that $|\beta(\sigma)-\beta(\tau)|\le\frac n{n+1}d$ if $\sigma\subsetneq\tau$ are simplices of $K$. Let $q$ be the number of
the elements of $\tau$. Then $q\le n+1$ by {prf:ref}`prop-affine-independence-and-dimension`(1), since $\tau$ is an affinely independent
subset of the affine span of $\Delta$, which has the dimension $n$. For $v\in\tau$ we have

$$
|v-\beta(\tau)|=\Bigl|\frac1q\sum_{w\in\tau}(v-w)\Bigr|\le\frac{q-1}q\,d\le\frac n{n+1}\,d,
$$

because the term with $w=v$ vanishes and the others have at most the norm $d$. The point $\beta(\sigma)$ is a convex combination of points
$v\in\sigma\subseteq\tau$. So {eq}`eq-sperner-diameter` gives $|\beta(\sigma)-\beta(\tau)|\le\frac n{n+1}d$.
:::

:::{prf:theorem} Knaster–Kuratowski–Mazurkiewicz theorem
:label: thm-knaster-kuratowski-mazurkiewicz

Let $E$ be a real normed space, let $n\ge0$, let $p_0,\dots,p_n$ be points of $E$, and let $F_0,\dots,F_n$ be closed subsets of $E$. Suppose
that

$$
\operatorname{conv}\{p_i:i\in I\}\subseteq\bigcup_{i\in I}F_i\qquad\text{for every nonempty set }I\subseteq\{0,\dots,n\}.
$$

Then there is a point in $\operatorname{conv}\{p_0,\dots,p_n\}$ that belongs to all the sets $F_0,\dots,F_n$.
:::

:::{prf:proof}
Let $e_0,\dots,e_n$ be the standard basis of $\mathbb{R}^{n+1}$. These vectors are affinely independent. Let
$\Delta^n=\operatorname{conv}\{e_0,\dots,e_n\}$, which is the set of the $w=(w_0,\dots,w_n)$ with $w_i\ge0$ and $\sum_iw_i=1$. The
barycentric coordinates of $w\in\Delta^n$ are $w_0,\dots,w_n$. The map

$$
\varphi\colon\Delta^n\to E,\qquad\varphi(w)=\sum_{i=0}^nw_ip_i
$$

is continuous. Let $G_i=\varphi^{-1}(F_i)$. This is a closed subset of $\Delta^n$. If $w\in\Delta^n$ and $I(w)=\{i:w_i>0\}$, then $I(w)$ is
not empty and $\varphi(w)\in\operatorname{conv}\{p_i:i\in I(w)\}$, so by hypothesis

$$
w\in G_i\quad\text{for some }i\in I(w).
$$ (eq-kkm-label)

Let $r\ge1$ be an integer. By {prf:ref}`lem-fine-triangulations` there is a triangulation $K_r$ of $\Delta^n$ with a mesh less than $1/r$.
By {eq}`eq-kkm-label` we can choose for every vertex $v$ of $K_r$ an index $\ell(v)$ with $v_{\ell(v)}>0$ and $v\in G_{\ell(v)}$. The map
$\ell$ is a Sperner labelling of $K_r$. By {prf:ref}`lem-sperner-labelling` there is a fully labelled $n$-simplex in $K_r$. Let $v_{r,i}$ be
its vertex with the label $i$. Then $v_{r,i}\in G_i$ and $|v_{r,i}-v_{r,0}|<1/r$ for $0\le i\le n$.

The set $\Delta^n$ is closed and bounded in $\mathbb{R}^{n+1}$, so it is compact, and it is sequentially compact ({prf:ref}`thm-heine-borel`
and {prf:ref}`thm-compact-metric-spaces`). So there are integers $r_1<r_2<\dotsb$ such that the sequence $(v_{r_k,0})_k$ converges to a
point $w\in\Delta^n$. Then $(v_{r_k,i})_k$ converges to $w$ too, for every $i$, and $w\in G_i$, because $G_i$ is closed. So $\varphi(w)$ is
a point of $\operatorname{conv}\{p_0,\dots,p_n\}$ that belongs to $F_i$ for all $i$.
:::

:::{prf:remark} A proof of the fixed-point theorem without homology
:label: rem-brouwer-by-sperner

{prf:ref}`thm-brouwer-fixed-point` follows from {prf:ref}`thm-knaster-kuratowski-mazurkiewicz`, whose proof does not use homology or the
no-retraction theorem. Let first $f\colon\Delta^n\to\Delta^n$ be a continuous map of the simplex
$\Delta^n=\operatorname{conv}\{e_0,\dots,e_n\}$ in $\mathbb{R}^{n+1}$, where $e_0,\dots,e_n$ is the standard basis. For $0\le i\le n$ let

$$
F_i=\{x\in\Delta^n:f(x)_i\le x_i\}.
$$

These sets are closed in $\mathbb{R}^{n+1}$. Let $I\subseteq\{0,\dots,n\}$ be a nonempty set and $x\in\operatorname{conv}\{e_i:i\in I\}$. If
$x$ were in none of the sets $F_i$ with $i\in I$, we would have $1\ge\sum_{i\in I}f(x)_i>\sum_{i\in I}x_i=1$, which is impossible. So
{prf:ref}`thm-knaster-kuratowski-mazurkiewicz` gives a point $x\in\Delta^n$ with $f(x)_i\le x_i$ for all $i$. Since the coordinates of
$f(x)$ and those of $x$ have the same sum $1$, we have $f(x)=x$. Hence $\Delta^n$ has the fixed-point property.

Let now $C$ be a nonempty compact convex set in a finite-dimensional real normed space $E$. If $\dim E=0$, then $C$ is a point. Let $n=\dim
E\ge1$. A linear bijection $E\to\mathbb{R}^n$ is a homeomorphism by {prf:ref}`thm-finite-dimensional-norms`, so by
{prf:ref}`prop-fixed-point-property`(1) we may assume that $E=\mathbb{R}^n$. Let $R>0$ with $|x_i|\le R$ for all $x\in C$ and all $i$. Then
$C$ is contained in

$$
D=\Bigl\{x\in\mathbb{R}^n:x_i\ge-R\text{ for all }i,\ \sum_{i=1}^nx_i\le nR\Bigr\}.
$$

Let $q_0=(-R,\dots,-R)$, and let $q_i$ be the sum of $q_0$ and $2nR$ times the $i$th unit vector of $\mathbb{R}^n$. For $w\in\Delta^n$ the
point $\sum_iw_iq_i$ has the coordinates $-R+2nRw_i$ with $1\le i\le n$. So $w\mapsto\sum_iw_iq_i$ is a continuous bijection from $\Delta^n$
to $D$, with the inverse map given by $w_i=(x_i+R)/(2nR)$ for $i\ge1$ and $w_0=1-w_1-\dots-w_n$. It is a homeomorphism
({prf:ref}`thm-compact-to-hausdorff`(2)), so $D$ has the fixed-point property. The map that sends a point of $D$ to its nearest point in $C$
is a retraction of $D$ onto $C$ ({prf:ref}`thm-closed-convex-projection`). So $C$ has the fixed-point property by
{prf:ref}`prop-fixed-point-property`(2).
:::

% history

In a note of 1883 Poincaré states {prf:ref}`thm-poincare-miranda`, for a box with the centre $0$ and with strict inequalities, as an easy
consequence of a theorem in a memoir of Kronecker of 1869 on functions of several variables. He applies it to the three-body problem with
two very small masses, and he obtains infinitely many solutions in which the relative position of the bodies is periodic (p. 251 of
{cite}`Poincare1883ThreeBody`). Mawhin reports that the statement was forgotten for a while, that it was found again by Cinquini in 1940
with an inconclusive proof, and that Miranda then showed that it is equivalent to Brouwer's theorem. He also reports that Bohl proved the
first part of {prf:ref}`cor-zeros-of-maps-on-balls`(1) for continuously differentiable maps in 1904, and that Hadamard extended it to
continuous maps in 1910 (Section 5, pp. 7–9 of {cite}`Mawhin2020`).

Brouwer proves {prf:ref}`thm-brouwer-fixed-point` for homeomorphic images of a simplex at the end of a paper that is dated July 1910. He
derives it from a theorem on maps of spheres, by means of the degree of a map, which he introduces in the same paper (Satz 4, p. 115 of
{cite}`Brouwer1911`). According to Mawhin, Hadamard had learned the statement from a letter of Brouwer, and he published a proof with
Kronecker's index in 1910, before Brouwer's paper was printed (Section 5, pp. 7–8 of {cite}`Mawhin2020`). Brouwer mentions Hadamard's work
in a footnote (p. 97 of {cite}`Brouwer1911`). The earlier result of Bohl on retractions of a cube is described in the History of
[](#sec-fundamental-group-circle).

Sperner gave a combinatorial proof of the invariance of dimension in 1928 {cite:p}`Sperner1928Dimension`. Knaster, Kuratowski, and
Mazurkiewicz isolated {prf:ref}`lem-sperner-labelling` as the combinatorial core of this proof, and they say that the idea of their proof of
the lemma is almost the same as Sperner's. They deduced from it {prf:ref}`thm-knaster-kuratowski-mazurkiewicz` and the fixed-point theorem
for simplices, as in {prf:ref}`rem-brouwer-by-sperner`, and also {prf:ref}`cor-fixed-point-boundary-condition` for simplices, with the
remark that Wavre and Bruttin had proved the latter for $n=2$ in 1926 (pp. 132–136 of {cite}`KnasterKuratowskiMazurkiewicz1929`). For balls
{prf:ref}`cor-fixed-point-boundary-condition` was first proved by Birkhoff and Kellogg in 1922, according to Mawhin (Section 1, p. 1 of
{cite}`Mawhin2020`). Voorneveld reports that Yoseloff derived Sperner's lemma from the fixed-point theorem in 1974, so that the lemma, the
covering theorem, and the fixed-point theorem are equivalent, and he gives a direct proof of the lemma from the covering theorem (Section 1,
p. 2 of {cite}`Voorneveld2017`).

Borsuk introduced retracts in his thesis of 1929, with a name that is due to Mazurkiewicz, and studied them in a paper of 1931. There he
shows that the fixed-point property passes to retracts, and he deduces from Brouwer's theorem a lemma that contains
{prf:ref}`thm-no-retraction-ball` (pp. 152–156 and 161–162 of {cite}`Borsuk1931`). The reduction of compact convex sets to the ball by the
nearest-point map, and the use of retractions for the results on zeros, follow Mawhin's survey (Sections 4 and 5 of {cite}`Mawhin2020`). The
proof of {prf:ref}`thm-no-retraction-ball` by the homology of spheres is a variant of the one in Hatcher's book (Corollary 2.15, p. 114 of
{cite}`Hatcher2002`), from which the estimate in {prf:ref}`lem-fine-triangulations` is taken as well (p. 120 of {cite}`Hatcher2002`).

{prf:ref}`cor-nonnegative-matrix-eigenvector` belongs to the Perron–Frobenius theory of nonnegative matrices. Borobia and Trías report that
Perron treated matrices with positive entries in 1907, that Frobenius extended the results to matrices with nonnegative entries, and that
Alexandroff and Hopf in 1935 and Debreu and Herstein in 1953 proved parts of the theory by means of Brouwer's theorem (Section 4, p. 62 of
{cite}`BorobiaTrias1992`). In their own geometric proof the corollary, for irreducible matrices, is one of the first steps (Section 2, p. 58
of {cite}`BorobiaTrias1992`).

In infinite dimensions compactness is essential. By a theorem of Schauder and Tychonoff every continuous map of a nonempty compact convex
subset of a locally convex Hausdorff space to itself has a fixed point, whereas every closed convex subset of a Banach space that is not
compact has a continuous map to itself without a fixed point (Theorems 3.1 and 3.3, pp. 61–62 of {cite}`BenyaminiLindenstrauss2000`).

% formalisation-note

Tau Ceti proves {prf:ref}`thm-no-retraction-ball` and {prf:ref}`thm-brouwer-fixed-point` in the file
`TauCeti/AlgebraicTopology/Singular/BrouwerFixedPoint.lean`, also by the homology of spheres, but with a homeomorphism from a compact convex
set to a ball in place of the nearest-point map. {prf:ref}`prop-fixed-point-property`(1) is in
`TauCeti/Topology/Homeomorph/FixedPoint.lean`. {prf:ref}`cor-fixed-point-boundary-condition` for a closed ball with the centre $0$ is a case
of the Leray–Schauder fixed-point theorem in `TauCeti/Analysis/Convex/SchauderFixedPoint.lean`.
{prf:ref}`thm-knaster-kuratowski-mazurkiewicz` is in `TauCeti/Analysis/Convex/KnasterKuratowskiMazurkiewicz.lean`, where it is derived from
Schauder's fixed-point theorem and not from Sperner's lemma. A version of the Poincaré–Miranda theorem for a product of two balls, which
contains the last assertion of {prf:ref}`cor-zeros-of-maps-on-balls`(1), is in `TauCeti/Analysis/InnerProductSpace/PoincareMiranda.lean`.
{prf:ref}`thm-poincare-miranda` for a box with more than two factors, Sperner's lemma, and the corollary on nonnegative matrices were found
neither in Mathlib nor in Tau Ceti.
