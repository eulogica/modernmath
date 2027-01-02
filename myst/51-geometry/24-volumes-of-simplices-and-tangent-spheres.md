(sec-volumes-of-simplices-and-tangent-spheres)=
# Volumes of simplices and spheres tangent to their facets

The area of a triangle is half the product of a side and the height on it, and the volume of a tetrahedron is a third of the product of the area of a face and the height on it. In dimension $n$ the factor is $\frac1n$. For example, the simplex with the vertices $0,e_1,\dots,e_n$ in $\mathbb{R}^n$ has the volume $\frac1{n!}$. The volume can also be computed from the inner products of the edges at a vertex. For triangles this gives Heron's formula for the area in terms of the three sides.

A triangle has an inscribed circle and three circles that touch one side from the outside and the extensions of the two other sides. In higher dimensions every simplex has an inscribed sphere, and, for each facet, a sphere beyond this facet that touches the hyperplanes of all facets. There can be more such spheres. Their centres and radii are determined by the heights, or by the volumes of the facets together with the volume of the simplex.

This page contains the following statements.

* {prf:ref}`def-volume-of-a-simplex` and {prf:ref}`thm-volume-of-a-simplex`: the volume and the heights of a simplex, with the formulas for the volume.
* {prf:ref}`thm-area-of-a-triangle`: the area of a triangle, with Heron's formula.
* {prf:ref}`prop-distances-from-the-facets`: the distances from the facets, and an inequality for the volumes of the facets.
* {prf:ref}`thm-spheres-tangent-to-the-facets` and {prf:ref}`cor-volume-and-inradius`: the spheres tangent to the facets, their number, and their radii.
* {prf:ref}`ex-spheres-tangent-to-the-faces-of-a-tetrahedron`: the spheres tangent to the faces of a tetrahedron.

Throughout, $E$ is a Euclidean affine space ({prf:ref}`def-euclidean-space`), and $(p_0,\dots,p_n)$ is an $n$-simplex in $E$ ({prf:ref}`def-simplices-in-affine-spaces`) with the affine span $A$. The space of vectors of $A$ is denoted by $W$. It is an inner product space of dimension $n$. If $n\ge1$, then $F_i$ is the facet opposite $p_i$, that is, the $(n-1)$-simplex with all vertices except $p_i$, and $A_i$ is its affine span.

(sec-volume-of-a-simplex)=
## The volume

:::{prf:definition} Volume and heights of a simplex
:label: def-volume-of-a-simplex

If $n\ge1$, the *volume* of the simplex $\Delta=(p_0,\dots,p_n)$ is the number

$$
\operatorname{vol}(\Delta)=\lambda_W\bigl(\{x-p_0:x\in[p_0,\dots,p_n]\}\bigr),
$$

where $\lambda_W$ is the Lebesgue measure of the inner product space $W$ and $[p_0,\dots,p_n]$ is the closed simplex. If $n=0$, we put $\operatorname{vol}(\Delta)=1$. For $n=1$ the volume is called the *length*, and for $n=2$ the *area*. For $n\ge1$ the *height* $h_i$ of $\Delta$ on the facet $F_i$ is the distance of $p_i$ from $A_i$.
:::

The set in the definition is compact. Since $\lambda_W$ is invariant under translations, every other vertex can be used in place of $p_0$. So the volume does not depend on the order of the vertices. The heights are positive, because $p_i\notin A_i$.

:::{prf:theorem} Volume of a simplex
:label: thm-volume-of-a-simplex

Let $n\ge1$, let $\Delta=(p_0,\dots,p_n)$, and let $v_i=p_i-p_0$ for $1\le i\le n$.

1. We have $\operatorname{vol}(\Delta)=\frac1{n!}\sqrt{\det(\langle v_i,v_j\rangle)_{i,j}}>0$. If $E=\mathbb{R}^n$, then $\operatorname{vol}(\Delta)=\frac1{n!}|\det(v_1,\dots,v_n)|$.
1. We have $\operatorname{vol}(\Delta)=\frac1n\,h_i\operatorname{vol}(F_i)$ for $0\le i\le n$.
1. We have $\operatorname{vol}(\Delta)=\sigma_n([p_0,\dots,p_n])$, where $\sigma_n$ is the normalised Hausdorff measure of dimension $n$.
1. Let $q_0,\dots,q_n$ be points of a Euclidean affine space with $d(q_i,q_j)=d(p_i,p_j)$ for all $i$ and $j$. Then they are the vertices of a simplex with the same volume as $\Delta$.
:::

:::{prf:proof}
(1) Let $D_n=\{t\in\mathbb{R}^n:t_i\ge0\text{ for all }i,\ \sum_it_i\le1\}$. First we show by induction that $\lambda_n(D_n)=\frac1{n!}$. This is clear for $n=1$. Let $n\ge2$. For $0\le s<1$ the set of the $t\in\mathbb{R}^{n-1}$ with $(t,s)\in D_n$ is $(1-s)D_{n-1}$, and its measure is $(1-s)^{n-1}\frac1{(n-1)!}$. By {prf:ref}`thm-tonelli` we get $\lambda_n(D_n)=\frac1{(n-1)!}\int_0^1(1-s)^{n-1}\,ds=\frac1{n!}$.

Now let $U\colon W\to\mathbb{R}^n$ be a linear isometry, and let $T\colon\mathbb{R}^n\to\mathbb{R}^n$ be the linear map with $Te_i=Uv_i$. The set $\{x-p_0:x\in[p_0,\dots,p_n]\}$ consists of the vectors $\sum_it_iv_i$ with $t\in D_n$. So $U$ maps it to $T(D_n)$, and $\operatorname{vol}(\Delta)=\lambda_n(T(D_n))=|\det T|\frac1{n!}$ by {prf:ref}`prop-volume-in-euclidean-vector-spaces`(2) and {prf:ref}`thm-linear-images-of-lebesgue-measure`. The matrix of $T$ has the columns $Uv_i$, so $T^{\mathsf T}T$ is the matrix with the entries $\langle v_i,v_j\rangle$, and $(\det T)^2$ is its determinant. Since $v_1,\dots,v_n$ are linearly independent, $T$ is invertible, and the volume is positive. If $E=\mathbb{R}^n$, we can take the identity for $U$.

(2) The volume does not depend on the order of the vertices. So we may assume that $i=n$. Let $q$ be the foot of the perpendicular from $p_n$ to $A_n$, and let $w=p_n-q$. Then $\|w\|=h_n$, and $w$ is orthogonal to $v_1,\dots,v_{n-1}$. The vector $v_n-w=q-p_0$ is a linear combination of $v_1,\dots,v_{n-1}$. So there is a triangular matrix $P$ with the diagonal entries $1$ such that the matrix of the inner products of $v_1,\dots,v_{n-1},w$ is $P^{\mathsf T}GP$, where $G=(\langle v_i,v_j\rangle)$. Hence $\det G$ is the determinant of the matrix of the inner products of $v_1,\dots,v_{n-1},w$, and this is $h_n^2\det G'$ for the matrix $G'=(\langle v_i,v_j\rangle)_{i,j<n}$. If $n\ge2$, item (1) for $\Delta$ and for $F_n$ gives

$$
\operatorname{vol}(\Delta)=\frac1{n!}\,h_n\sqrt{\det G'}=\frac1n\,h_n\operatorname{vol}(F_n).
$$

If $n=1$, then $\operatorname{vol}(\Delta)=\|v_1\|=h_1$ and $\operatorname{vol}(F_1)=1$.

(3) The map $x\mapsto x-p_0$ from $A$ to $W$ preserves distances, and so it preserves the normalised Hausdorff measure, which is defined by the metric. On the Borel sets of $W$ this measure is $\lambda_W$ by {prf:ref}`thm-normalised-hausdorff-measure-and-lebesgue-measure`.

(4) We have $2\langle v_i,v_j\rangle=d(p_i,p_0)^2+d(p_j,p_0)^2-d(p_i,p_j)^2$. So the vectors $q_i-q_0$ have the same inner products as the vectors $v_i$. The determinant of these inner products is not $0$. So the vectors $q_i-q_0$ are linearly independent, and the volumes agree by (1).
:::

By (1) and the formula in the proof of (4) the volume can be computed from the distances of the vertices. For triangles the result is as follows.

:::{prf:theorem} Area of a triangle, Heron's formula
:label: thm-area-of-a-triangle

Let $ABC$ be a triangle with the sides $a,b,c$ and the angles $\alpha,\beta,\gamma$. Let $h_a$ be its height on the side $BC$, let $s=\frac12(a+b+c)$, and let $S$ be its area.

1. We have $S=\frac12ah_a=\frac12ab\sin\gamma$.
1. We have $S=\sqrt{s(s-a)(s-b)(s-c)}$.
:::

:::{prf:proof}
The first equation in (1) is {prf:ref}`thm-volume-of-a-simplex`(2) for $n=2$, since the length of the segment from $B$ to $C$ is $a$. For the vectors $u=A-C$ and $v=B-C$ we have $\|u\|=b$, $\|v\|=a$, and $\langle u,v\rangle=ab\cos\gamma$. So {prf:ref}`thm-volume-of-a-simplex`(1) gives

$$
4S^2=\|u\|^2\|v\|^2-\langle u,v\rangle^2=a^2b^2(1-\cos^2\gamma)=a^2b^2\sin^2\gamma .
$$

This proves (1), because $\sin\gamma\ge0$. By the law of cosines $2ab\cos\gamma=a^2+b^2-c^2$. Hence

$$
\begin{aligned}
16S^2&=4a^2b^2-(a^2+b^2-c^2)^2=\bigl((a+b)^2-c^2\bigr)\bigl(c^2-(a-b)^2\bigr)\\
&=(a+b+c)(a+b-c)(c+a-b)(c-a+b)=16\,s(s-c)(s-b)(s-a),
\end{aligned}
$$

and this is (2).
:::

(sec-spheres-tangent-to-the-facets)=
## The spheres tangent to the facets

In this part let $n\ge1$. For $x\in A$ let $\lambda_0(x),\dots,\lambda_n(x)$ be the barycentric coordinates of $x$, so that $x=\sum_i\lambda_i(x)p_i$ and $\sum_i\lambda_i(x)=1$. The space $A_i$ consists of the points $x\in A$ with $\lambda_i(x)=0$.

:::{prf:proposition} Distances from the facets
:label: prop-distances-from-the-facets

For $0\le i\le n$ let $u_i\in W$ be the unit vector that is orthogonal to all differences of points of $A_i$ and satisfies $\langle p_i-q,u_i\rangle>0$ for $q\in A_i$.

1. For $x\in A$ and $q\in A_i$ we have $\langle x-q,u_i\rangle=h_i\lambda_i(x)$. So the distance of $x$ from $A_i$ is $h_i|\lambda_i(x)|$.
1. We have $\sum_{i=0}^n\frac1{h_i}u_i=0$ and $\sum_{i=0}^n\operatorname{vol}(F_i)u_i=0$.
1. If $n\ge2$, then

   $$
   \frac1{h_i}<\sum_{j\ne i}\frac1{h_j}\qquad\text{and}\qquad\operatorname{vol}(F_i)<\sum_{j\ne i}\operatorname{vol}(F_j)
   $$

   for $0\le i\le n$.
:::

:::{prf:proof}
(1) Let $q_i$ be the foot of the perpendicular from $p_i$ to $A_i$. Then $p_i-q_i=h_iu_i$. The differences of points of $A_i$ form a subspace of dimension $n-1$ of $W$, so $u_i$ exists and is unique. Since $x-q=\sum_j\lambda_j(x)(p_j-q)$, and $\langle p_j-q,u_i\rangle=0$ for $j\ne i$, we get $\langle x-q,u_i\rangle=\lambda_i(x)\langle p_i-q,u_i\rangle=\lambda_i(x)h_i$. If $q$ is the foot of the perpendicular from $x$ to $A_i$, then $x-q$ is a multiple of $u_i$, and its norm is $h_i|\lambda_i(x)|$.

(2) Let $x,y\in A$. By (1) we have $\langle x-y,\frac1{h_i}u_i\rangle=\lambda_i(x)-\lambda_i(y)$. The sum of these numbers over $i$ is $1-1=0$. Every vector of $W$ has the form $x-y$, so the first sum is $0$. By {prf:ref}`thm-volume-of-a-simplex`(2) we have $\operatorname{vol}(F_i)=\frac{n\operatorname{vol}(\Delta)}{h_i}$, and this gives the second equation.

(3) By (2) we have $\frac1{h_i}=\bigl\|\sum_{j\ne i}\frac1{h_j}u_j\bigr\|\le\sum_{j\ne i}\frac1{h_j}$. Suppose that this is an equality. Taking the inner product of $\frac1{h_i}u_i=-\sum_{j\ne i}\frac1{h_j}u_j$ with $u_i$ we get $\frac1{h_i}=\sum_{j\ne i}\frac1{h_j}\langle-u_i,u_j\rangle$, and $\langle-u_i,u_j\rangle\le1$. So $\langle-u_i,u_j\rangle=1$, and $u_j=-u_i$, for all $j\ne i$. Since $n\ge2$, there are two different indices $j$ and $k$ other than $i$, and $u_j=u_k$. Then $\langle p_j-p_i,u_j\rangle=h_j>0$ by (1), because $p_i\in A_j$, while $\langle p_j-p_i,u_k\rangle=0$, because $p_i$ and $p_j$ are in $A_k$. This is a contradiction. The second inequality follows as in (2).
:::

For $n=1$ both sides of each inequality in (3) are equal. For a triangle the second inequality is the strict triangle inequality for the sides.

:::{prf:theorem} Spheres tangent to the facets
:label: thm-spheres-tangent-to-the-facets

For a family $\varepsilon=(\varepsilon_0,\dots,\varepsilon_n)$ of signs $\varepsilon_i\in\{1,-1\}$ let $s_\varepsilon=\sum_{i=0}^n\frac{\varepsilon_i}{h_i}$.

1. A point $x\in A$ has the same distance from $A_0,\dots,A_n$ if and only if there is a family $\varepsilon$ with $s_\varepsilon>0$ and

   $$
   \lambda_i(x)=\frac{\varepsilon_i}{h_is_\varepsilon}\qquad(0\le i\le n).
   $$

   In this case $\varepsilon$ is determined by $x$, and the distance is $r_\varepsilon=\frac1{s_\varepsilon}>0$. Every family with $s_\varepsilon>0$ gives one such point $x_\varepsilon$.
1. The sphere in $A$ with the centre $x_\varepsilon$ and the radius $r_\varepsilon$ has exactly one point in common with each $A_i$. This is the foot of the perpendicular from $x_\varepsilon$ to $A_i$.
1. Exactly one point of the closed simplex $[p_0,\dots,p_n]$ has the same distance from $A_0,\dots,A_n$. It belongs to the open simplex, and the distance is $\bigl(\sum_i\frac1{h_i}\bigr)^{-1}$.
1. If $n\ge2$, then for each $k$ there is exactly one point $x\in A$ that has the same distance from $A_0,\dots,A_n$ and satisfies $\lambda_k(x)<0$ and $\lambda_i(x)>0$ for all $i\ne k$.
1. The number of the points $x\in A$ that have the same distance from $A_0,\dots,A_n$ is half the number of the families $\varepsilon$ with $s_\varepsilon\ne0$. So it is at most $2^n$. For $n=2$ it is $4$.
:::

:::{prf:proof}
(1) Let $x$ have the distance $r$ from each $A_i$. Then $|\lambda_i(x)|=\frac r{h_i}$ by {prf:ref}`prop-distances-from-the-facets`(1). Since the sum of the $\lambda_i(x)$ is $1$, we have $r>0$. So there is exactly one family $\varepsilon$ with $\lambda_i(x)=\varepsilon_i\frac r{h_i}$ for all $i$, and the sum over $i$ gives $1=rs_\varepsilon$. Hence $s_\varepsilon>0$ and $r=\frac1{s_\varepsilon}$. Conversely, if $s_\varepsilon>0$, then the numbers $\frac{\varepsilon_i}{h_is_\varepsilon}$ have the sum $1$. So they are the barycentric coordinates of a point, and its distance from $A_i$ is $\frac1{s_\varepsilon}$.

(2) Let $q$ be the foot of the perpendicular from $x_\varepsilon$ to $A_i$. For $y\in A_i$ we have $d(x_\varepsilon,y)^2=r_\varepsilon^2+d(q,y)^2$ by {prf:ref}`prop-foot-of-perpendicular`(2). This is $r_\varepsilon^2$ only for $y=q$.

(3) A point of the closed simplex has nonnegative coordinates. So by (1) the only possible family is the one with $\varepsilon_i=1$ for all $i$. For this family $s_\varepsilon=\sum_i\frac1{h_i}>0$, and the coordinates of $x_\varepsilon$ are positive.

(4) By (1) the only possible family is the one with $\varepsilon_k=-1$ and $\varepsilon_i=1$ for $i\ne k$. It satisfies $s_\varepsilon>0$ by {prf:ref}`prop-distances-from-the-facets`(3).

(5) By (1) the points correspond to the families with $s_\varepsilon>0$. Since $s_{-\varepsilon}=-s_\varepsilon$, these are half of the families with $s_\varepsilon\ne0$. There are $2^{n+1}$ families. If $n=2$, then for every family $\varepsilon$ one of $\varepsilon$ and $-\varepsilon$ has at most one entry $-1$. So $s_\varepsilon\ne0$ by (3) and (4), and the number is $4$.
:::

The sphere with the centre in (3) is the *inscribed sphere* of the simplex. Its centre is the *incentre* and its radius is the *inradius*. The spheres with the centres in (4) are its *exscribed spheres*.

:::{prf:corollary} Volume and radii
:label: cor-volume-and-inradius

1. If $s_\varepsilon>0$, then $\sum_i\varepsilon_i\operatorname{vol}(F_i)>0$, and

   $$
   \operatorname{vol}(\Delta)=\frac1n\,r_\varepsilon\sum_{i=0}^n\varepsilon_i\operatorname{vol}(F_i),\qquad
   \lambda_i(x_\varepsilon)=\frac{\varepsilon_i\operatorname{vol}(F_i)}{\sum_j\varepsilon_j\operatorname{vol}(F_j)}\quad(0\le i\le n).
   $$

1. Let $ABC$ be a triangle with the sides $a,b,c$ and the area $S$, and let $s=\frac12(a+b+c)$. Its inradius is $\frac Ss$, its incentre is $\frac{aA+bB+cC}{a+b+c}$, and the exscribed circle whose centre is separated from $A$ by the line through $B$ and $C$ has the radius $\frac S{s-a}$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-volume-of-a-simplex`(2) we have

$$
\frac1{h_i}=\frac{\operatorname{vol}(F_i)}{n\operatorname{vol}(\Delta)}\qquad\text{and so}\qquad s_\varepsilon=\frac1{n\operatorname{vol}(\Delta)}\sum_i\varepsilon_i\operatorname{vol}(F_i).
$$

Both formulas follow from {prf:ref}`thm-spheres-tangent-to-the-facets`(1).

(2) The volumes of the facets opposite $A$, $B$, and $C$ are $a$, $b$, and $c$. For the inscribed circle all signs are $1$, and (1) gives $S=\frac12r(a+b+c)=rs$ and the formula for the incentre. The centre of an exscribed circle has one negative coordinate. By {prf:ref}`prop-distances-from-the-facets`(1) it is the one at $A$ if the centre and $A$ are on opposite sides of the line through $B$ and $C$. So $S=\frac12r_\varepsilon(-a+b+c)=r_\varepsilon(s-a)$.
:::

:::{prf:example} Spheres tangent to the faces of a tetrahedron
:label: ex-spheres-tangent-to-the-faces-of-a-tetrahedron

Let $n=3$, and let $a_0,a_1,a_2,a_3$ be the areas of the faces. By {prf:ref}`thm-volume-of-a-simplex`(2) the heights are inversely proportional to the areas, so $s_\varepsilon$ is a positive multiple of $\sum_i\varepsilon_ia_i$ for every $\varepsilon$. Up to the sign there are eight families. One has the signs $1$ only, four have one sign $-1$, and the other three belong to the numbers

$$
a_0+a_1-a_2-a_3,\qquad a_0+a_2-a_1-a_3,\qquad a_0+a_3-a_1-a_2 .
$$

So the number of the spheres that touch the planes of all faces is $5$ plus the number of these three numbers that are not $0$.

If the faces have the same area, for example for a regular tetrahedron, there are exactly five such spheres. The tetrahedron with the vertices $0,e_1,e_2,e_3$ in $\mathbb{R}^3$ has three faces with the area $\frac12$ and one with the area $\frac{\sqrt3}2$. So there are eight such spheres. The inradius is $\frac{3\cdot\frac16}{\frac32+\frac{\sqrt3}2}=\frac1{3+\sqrt3}$, and the incentre has the three coordinates $\frac1{3+\sqrt3}$.
:::

% history

The formula for the area of a triangle in terms of its sides is proved in the *Metrica* of Heron, Book I, Proposition 8, by means of the inscribed circle. Heath reports that, according to Arabic sources, it was already known to Archimedes (pp. 103 and 321–323 of {cite}`Heath1921`).

Berger computes the volume of a simplex by integration over the sections parallel to a facet and counts the spheres that touch the faces of a tetrahedron, with the help of barycentric coordinates (pp. 259–260 and 295–296 of {cite}`Berger1987`).

% formalisation-note

The volume of a simplex is formalised in Mathlib, in the files of the folder `Mathlib/Geometry/Euclidean/Volume` (by Weiyi Wang, and by Matt Kempster for triangles). It is defined there by the formula with the height on the facet opposite the first vertex. The heights are in `Mathlib/Geometry/Euclidean/Altitude.lean`, and the spheres tangent to the facets are in `Mathlib/Geometry/Euclidean/Incenter/Basic.lean` (both by Joseph Myers).
