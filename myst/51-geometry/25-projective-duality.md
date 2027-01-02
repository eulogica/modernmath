(sec-projective-duality)=
# Projective duality

Projective duality exchanges the points of a projective space with its hyperplanes. The hyperplanes are themselves the points of a
projective space of the same dimension, and so every theorem on points, subspaces, and inclusions gives a second theorem, its dual.

For example, in the plane $\mathbb{P}^2(\mathbb{Q})$ every line has an equation $a_0x_0+a_1x_1+a_2x_2=0$, and the numbers $a_0,a_1,a_2$ are
determined up to a common factor. So the line gives the point $[a_0,a_1,a_2]$ of another plane. The points $[1,0,2]$, $[0,1,1]$, and
$[1,1,3]$ lie on the line

$$
-2x_0-x_1+x_2=0,
$$

because $-2\cdot1-0+2=0$, $0-1+1=0$, and $-2-1+3=0$. If we exchange the roles of the two kinds of numbers, the same three equalities say
that the lines

$$
x_0+2x_2=0,\qquad x_1+x_2=0,\qquad x_0+x_1+3x_2=0
$$

pass through the point $[-2,-1,1]$. So one calculation proves that three points lie on a line and that three lines pass through a point.

In the plane duality exchanges points and lines. In a space of dimension $3$ it exchanges points and planes, and it takes lines to lines. A
space can also be identified with its dual. This is done by a bilinear form, and if the form is symmetric or alternating, one gets the
polarities.

This page contains:

* {prf:ref}`def-dual-projective-space`: the dual projective space;
* {prf:ref}`thm-projective-duality`: the correspondence of the subspaces of a projective space and of its dual;
* {prf:ref}`prop-pencils-of-hyperplanes`: pencils of hyperplanes, and the cross-ratio of four hyperplanes;
* {prf:ref}`prop-dual-projective-maps`: the action of projective maps on hyperplanes;
* {prf:ref}`thm-principle-of-duality`: the principle of duality;
* {prf:ref}`ex-dual-statements`: the duals of some statements, among them the theorems of Desargues and of Pappus;
* {prf:ref}`def-correlation`: correlations, polarities, and absolute points;
* {prf:ref}`thm-correlations-and-bilinear-forms`: correlations and bilinear forms;
* {prf:ref}`prop-conjugate-points-on-a-line`: the pairs of conjugate points on a line;
* {prf:ref}`thm-self-polar-simplices`: self-polar simplices;
* {prf:ref}`thm-null-polarities`: null polarities, and the lines that are equal to their polars;
* {prf:ref}`ex-polarities-over-small-fields`: polarities over fields with two and three elements, and a null polarity of a space of
  dimension $3$.

**Conventions.** The letter $K$ denotes a field, $n\geq0$ is an integer, and $V$ is a vector space of dimension $n+1$ over $K$. So
$\mathbb{P}(V)$ has the dimension $n$. The letter $V^*$ denotes the dual space of $V$ ({prf:ref}`def-dual-module`). It has the
dimension $n+1$ by {prf:ref}`prop-dual-basis`. For subspaces $U$ of $V$ and $\Phi$ of $V^*$ the annihilators are $U^0\subseteq V^*$
and $\Phi_0\subseteq V$ ({prf:ref}`def-dual-annihilator`). The set of the projective subspaces of $\mathbb{P}(V)$, with the empty set
and $\mathbb{P}(V)$, is $\mathcal{S}(V)$. It is ordered by inclusion.

(sec-dual-projective-space)=
## The dual projective space

:::{prf:definition} Dual projective space
:label: def-dual-projective-space

The *dual projective space* of $\mathbb{P}(V)$ is the projective space $\mathbb{P}(V^*)$. For a point $[\varphi]$ of $\mathbb{P}(V^*)$
let

$$
H_\varphi=\mathbb{P}(\ker\varphi)\subseteq\mathbb{P}(V).
$$

This depends only on the point $[\varphi]$. For a projective subspace $S=\mathbb{P}(U)$ of $\mathbb{P}(V)$ let

$$
S^0=\mathbb{P}(U^0)\subseteq\mathbb{P}(V^*).
$$

For a point $p$ we write $p^0$ in place of $\{p\}^0$.
:::

If $(b_0,\dots,b_n)$ is a basis of $V$ and $(b_0^*,\dots,b_n^*)$ is its dual basis, then the point $[x_0b_0+\dots+x_nb_n]$ is contained in
$H_\varphi$ for $\varphi=a_0b_0^*+\dots+a_nb_n^*$ if and only if

$$
a_0x_0+\dots+a_nx_n=0.
$$

So the homogeneous coordinates of the point $[\varphi]$ are the coefficients of an equation of the hyperplane $H_\varphi$.

:::{prf:theorem} Duality of projective subspaces
:label: thm-projective-duality

Let $\mathbb{P}(V)$ be a projective space of dimension $n\geq0$ over the field $K$.

1. The map $[\varphi]\mapsto H_\varphi$ is a bijection from $\mathbb{P}(V^*)$ to the set of the hyperplanes of $\mathbb{P}(V)$.
1. The map $S\mapsto S^0$ is a bijection from $\mathcal{S}(V)$ to $\mathcal{S}(V^*)$, and $S\subseteq T$ if and only if $T^0\subseteq
  S^0$. For all $S,T\in\mathcal{S}(V)$ we have

   $$
   \dim S+\dim S^0=n-1,\quad\langle S\cup T\rangle^0=S^0\cap T^0,\quad(S\cap T)^0=\langle S^0\cup T^0\rangle.
   $$

1. We have $S^0=\{[\varphi]\in\mathbb{P}(V^*):S\subseteq H_\varphi\}$, and $S$ is the intersection of the hyperplanes $H_\varphi$ with
   $[\varphi]\in S^0$.
1. The map $\mathbb{P}(\operatorname{ev}_V)\colon\mathbb{P}(V)\to\mathbb{P}(V^{**})$ is bijective, and it takes every
   $S\in\mathcal{S}(V)$ to $(S^0)^0$. In particular, for a point $p$ of $\mathbb{P}(V)$ the hyperplane $p^0$ of $\mathbb{P}(V^*)$ consists
   of the points $[\varphi]$ with $p\in H_\varphi$.
:::

:::{prf:proof}

(1) If $\varphi\neq0$, then $V/\ker\varphi$ has the dimension $1$, so $H_\varphi$ is a hyperplane. Let $\mathbb{P}(U)$ be a hyperplane. By
{prf:ref}`thm-duality-subspaces-quotients`(3) we have $\dim U^0=1$. Let $U^0=K\varphi$. Then $\ker\varphi=(U^0)_0=U$ by
{prf:ref}`prop-dual-annihilator-rules`(4), so the hyperplane is $H_\varphi$. If also $U=\ker\psi$ with $\psi\neq0$, then $\psi\in U^0$ and
$[\psi]=[\varphi]$.

(2) By {prf:ref}`thm-projective-subspaces-and-linear-subspaces`(1) the projective subspaces belong to the linear subspaces. So the first
statement is {prf:ref}`thm-finite-codimension-duality`(2), with {prf:ref}`prop-dual-annihilator-rules`(4) for the inclusions. If
$S=\mathbb{P}(U)$, then $\dim S=\dim U-1$ and $\dim S^0=\dim U^0-1=n-\dim U$. The other formulas follow from $(U+U')^0=U^0\cap U'^0$ and
$(U\cap U')^0=U^0+U'^0$ for linear subspaces $U$ and $U'$, which are in {prf:ref}`prop-dual-annihilator-rules`, and from
{prf:ref}`thm-projective-subspaces-and-linear-subspaces`(3).

(3) Let $S=\mathbb{P}(U)$. We have $\varphi\in U^0$ if and only if $U\subseteq\ker\varphi$. This is the first statement, and the second one
is $U=(U^0)_0$.

(4) By {prf:ref}`prop-dual-basis` the map $\operatorname{ev}_V$ is bijective. For $u\in U$ and $\varphi\in U^0$ we have
$\operatorname{ev}_V(u)(\varphi)=\varphi(u)=0$. So $\operatorname{ev}_V(U)\subseteq(U^0)^0$, and both spaces have the dimension
$(n+1)-\dim U^0=\dim U$. So they are equal. The last statement is (3) for $S=\{p\}$.
:::

By (4) the dual projective space of $\mathbb{P}(V^*)$ is again $\mathbb{P}(V)$, if we identify $V$ with $V^{**}$. A point $p$ of
$\mathbb{P}(V)$ is then the hyperplane $p^0$ of $\mathbb{P}(V^*)$.

:::{prf:proposition} Pencils of hyperplanes
:label: prop-pencils-of-hyperplanes

Let $n\geq1$, and let $B$ be a projective subspace of $\mathbb{P}(V)$ of dimension $n-2$. The set of the hyperplanes that contain $B$ is
called the *pencil* of hyperplanes with the *base* $B$. By {prf:ref}`thm-projective-duality` it corresponds to the line $B^0$
of $\mathbb{P}(V^*)$, and every line of $\mathbb{P}(V^*)$ comes from exactly one pencil in this way. So four hyperplanes of a pencil of
which the first three are different have a *cross-ratio*.

1. Through every point $p\notin B$ passes exactly one hyperplane of the pencil. It is $\langle B\cup\{p\}\rangle$.
1. Let $\ell$ be a line of $\mathbb{P}(V)$ with $\ell\cap B=\emptyset$. Every hyperplane of the pencil has exactly one point in common
   with $\ell$. The map that takes $p\in\ell$ to the hyperplane $\langle B\cup\{p\}\rangle$ is a projectivity from $\ell$ to $B^0$. So if
   hyperplanes $H_1,\dots,H_4$ of the pencil, of which the first three are different, meet $\ell$ in $p_1,\dots,p_4$, then

   $$
   (H_1,H_2;H_3,H_4)=(p_1,p_2;p_3,p_4).
   $$

1. If $[\varphi]$ and $[\psi]$ are different points of $B^0$, then the hyperplanes of the pencil are the hyperplanes
   $H_{x\varphi+y\psi}$ with $(x,y)\neq(0,0)$ in $K^2$, and

   $$
   (H_\varphi,H_\psi;H_{\varphi+\psi},H_{x\varphi+y\psi})=\frac xy\quad\text{if }y\neq0.
   $$

For $n=2$ the base is a point $O$, and the cross-ratio of four lines through $O$ is the one in {prf:ref}`prop-cross-ratio-of-four-lines`.
:::

:::{prf:proof}

By {prf:ref}`thm-projective-duality`(2) the map $B\mapsto B^0$ is a bijection from the set of the projective subspaces of dimension $n-2$
to the set of the lines of $\mathbb{P}(V^*)$, and by item (3) of this theorem $B^0$ consists of the points $[\varphi]$ with $B\subseteq
H_\varphi$.

(1) By {prf:ref}`thm-projective-dimension-formula`(1) the dimension of $\langle B\cup\{p\}\rangle$ is $n-1$. So this is a hyperplane,
and it is contained in every hyperplane that contains $B$ and $p$.

(2) Let $B=\mathbb{P}(U)$ and $\ell=\mathbb{P}(W)$. Then $\dim U=n-1$, $\dim W=2$, and $U\cap W=\{0\}$. So $V=U+W$. If a hyperplane of the
pencil contained $\ell$, it would contain $U+W=V$, which is false. So it has exactly one point in common with $\ell$ by
{prf:ref}`thm-projective-dimension-formula`(3). Let $r\colon U^0\to W^*$ be the restriction. If $r(\varphi)=0$, then $\varphi$ vanishes
on $U+W=V$. So $r$ is injective, and it is bijective, since both spaces have the dimension $2$. Let $(w_1,w_2)$ be a basis of $W$, and let
$j\colon W\to W^*$ be the linear map with

$$
j(x_1w_1+x_2w_2)(y_1w_1+y_2w_2)=x_1y_2-x_2y_1.
$$

It is injective, and so bijective, and $w$ is in the kernel of $j(w)$. So for $w\neq0$ the linear form $\varphi=r^{-1}(j(w))$ is not $0$
and vanishes on $U$ and at $w$, and hence $H_\varphi=\langle B\cup\{[w]\}\rangle$. This shows that the map in the proposition is
$\mathbb{P}(r^{-1}j)$. The equality of the cross-ratios follows from {prf:ref}`thm-cross-ratio-invariance`(1).

(3) The linear forms $\varphi$ and $\psi$ form a basis of the space $\Phi$ with $B^0=\mathbb{P}(\Phi)$. So the statement is
{prf:ref}`prop-cross-ratio-formulas`(2).

Let $n=2$, and let $\ell$ be a line that does not contain the point $O$. By (2) and by {prf:ref}`prop-cross-ratio-of-four-lines`(2)
both cross-ratios of four lines through $O$ are equal to the cross-ratio of their common points with $\ell$.
:::

:::{prf:proposition} Projective maps and hyperplanes
:label: prop-dual-projective-maps

Let $V$ and $W$ be vector spaces of dimension $n+1$ over $K$, and let $\gamma=\mathbb{P}(f)$ with a bijective linear map $f\colon V\to W$.
Let $\gamma^\vee=\mathbb{P}((f^*)^{-1})\colon\mathbb{P}(V^*)\to\mathbb{P}(W^*)$, where $f^*\colon W^*\to V^*$ is the transpose of $f$.

1. The map $\gamma^\vee$ depends only on $\gamma$. If $\gamma^\vee([\varphi])=[\psi]$, then $\gamma(H_\varphi)=H_\psi$. So $\gamma^\vee$
   is the action of $\gamma$ on the hyperplanes. We have $\gamma(S)^0=\gamma^\vee(S^0)$ for every $S\in\mathcal{S}(V)$.
1. If $f$ has the matrix $A$ with respect to a basis of $V$ and a basis of $W$, then $(f^*)^{-1}$ has the matrix $(A^{\mathsf T})^{-1}$
   with respect to the dual bases.
1. We have $(\delta\gamma)^\vee=\delta^\vee\gamma^\vee$ for a bijective projective map $\delta$ from $\mathbb{P}(W)$ to a third space.
   The map $\gamma\mapsto\gamma^\vee$ is an isomorphism from $\operatorname{PGL}(V)$ to $\operatorname{PGL}(V^*)$.
1. The map $\gamma$ takes pencils of hyperplanes to pencils of hyperplanes, and it preserves the cross-ratio of four hyperplanes of a
   pencil.
:::

:::{prf:proof}

By {prf:ref}`prop-transpose-of-linear-maps`(2) the map $f^*$ is bijective with the inverse $(f^{-1})^*$. So
$(f^*)^{-1}(\varphi)=\varphi\circ f^{-1}$.

(1) The kernel of $\varphi\circ f^{-1}$ is $f(\ker\varphi)$. So $\gamma(H_\varphi)=H_\psi$ for $\psi=\varphi\circ f^{-1}$. By
{prf:ref}`thm-projective-duality`(1) this determines $\gamma^\vee$ by $\gamma$. We have $S\subseteq H_\varphi$ if and only if
$\gamma(S)\subseteq\gamma(H_\varphi)$. So the last equality follows from {prf:ref}`thm-projective-duality`(3).

(2) Let $(b_j)$ and $(c_i)$ be the bases, and let $A=(a_{ij})$. Then $f(b_j)=\sum_ia_{ij}c_i$ and $f^*(c_i^*)(b_j)=c_i^*(f(b_j))=a_{ij}$. So
$f^*(c_i^*)=\sum_ja_{ij}b_j^*$ by {prf:ref}`prop-dual-basis`(3), and the matrix of $f^*$ is $A^{\mathsf T}$.

(3) The first statement follows from (1), since both sides describe the action of $\delta\gamma$ on the hyperplanes. So we have a
homomorphism of groups. If $\gamma^\vee$ is the identity, then $\gamma$ maps every hyperplane to itself. Every point is the intersection of
the hyperplanes that contain it. So $\gamma$ fixes every point. By (2) every bijective linear map from $V^*$ to $V^*$ is $(f^*)^{-1}$ for
some $f$. So the homomorphism is bijective.

(4) By (1) the pencil that belongs to the line $B^0$ is taken to the one that belongs to $\gamma(B)^0=\gamma^\vee(B^0)$. The map
$\gamma^\vee$ preserves cross-ratios by {prf:ref}`thm-cross-ratio-invariance`(4).
:::

For example, the map $\gamma$ of $\mathbb{P}^1(K)$ to itself with $\gamma([x_0,x_1])=[x_0+x_1,x_1]$ has the matrix
$A=\bigl(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\bigr)$. Here $(A^{\mathsf
T})^{-1}=\bigl(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\bigr)$, and so the hyperplane $a_0x_0+a_1x_1=0$ is taken to
$a_0x_0+(a_1-a_0)x_1=0$. Indeed the first one is the point $[a_1,-a_0]$, and its image is $[a_1-a_0,-a_0]$.

(sec-principle-of-duality)=
## The principle of duality

:::{prf:theorem} Principle of duality
:label: thm-principle-of-duality

Let $K$ be a field, and let $V$ be a vector space of finite dimension $n+1\geq1$ over $K$. Let $\mathcal{S}(V)^{\mathrm{op}}$ be the set
$\mathcal{S}(V)$ with the reversed order, in which $S$ is below $T$ if $T\subseteq S$.

1. The ordered sets $\mathcal{S}(V)$ and $\mathcal{S}(V)^{\mathrm{op}}$ are isomorphic. So a property of ordered sets that is preserved
   by isomorphisms holds for $\mathcal{S}(V)$ if and only if it holds for $\mathcal{S}(V)^{\mathrm{op}}$.
1. In the ordered set $\mathcal{S}(V)$ the greatest lower bound of $S$ and $T$ is $S\cap T$, and the least upper bound is $\langle S\cup
  T\rangle$. The number $\dim S$ is the largest integer $d$ for which there are $S_{-1}\subsetneq S_0\subsetneq\dots\subsetneq S_d=S$ in
   $\mathcal{S}(V)$. In $\mathcal{S}(V)^{\mathrm{op}}$ the greatest lower bound, the least upper bound, and this number are $\langle S\cup
  T\rangle$, $S\cap T$, and $n-1-\dim S$.
1. Let $p_1,\dots,p_4$ be points of a line $\ell$ of $\mathbb{P}(V)$ of which the first three are different. Then $p_1^0,\dots,p_4^0$ are
   hyperplanes of the pencil with the base $\ell^0$ in $\mathbb{P}(V^*)$, and $(p_1^0,p_2^0;p_3^0,p_4^0)=(p_1,p_2;p_3,p_4)$.
:::

:::{prf:proof}

(1) The spaces $V$ and $V^*$ have the same dimension, so there is a bijective linear map $f\colon V\to V^*$. By
{prf:ref}`thm-projective-subspaces-and-linear-subspaces` the map $S\mapsto\mathbb{P}(f)(S)$ is an isomorphism of ordered sets from
$\mathcal{S}(V)$ to $\mathcal{S}(V^*)$. By {prf:ref}`thm-projective-duality`(2) the map $S\mapsto S^0$ is an isomorphism from
$\mathcal{S}(V)^{\mathrm{op}}$ to $\mathcal{S}(V^*)$.

(2) The first statement follows from the definition of the span. A proper inclusion of projective subspaces increases the dimension by at
least $1$, and the dimension of a projective subspace is at least $-1$. So a chain as in (2) has $d\leq\dim S$. If $S=\mathbb{P}(U)$, a
basis $u_0,\dots,u_d$ of $U$ gives a chain with $d=\dim S$, where $S_i$ is the projective subspace that belongs to the span of
$u_0,\dots,u_i$. The statements on $\mathcal{S}(V)^{\mathrm{op}}$ follow if we apply this to $\mathcal{S}(V^*)$ and use the formulas in
{prf:ref}`thm-projective-duality`(2).

(3) By {prf:ref}`thm-projective-duality`(2) we have $\ell^0\subseteq p_i^0$ and $\dim\ell^0=n-2$. As a point of the dual projective
space $\mathbb{P}(V^{**})$ of $\mathbb{P}(V^*)$ the hyperplane $p_i^0$ is $\mathbb{P}(\operatorname{ev}_V)(p_i)$ by
{prf:ref}`thm-projective-duality`(4). So the equality follows from {prf:ref}`thm-cross-ratio-invariance`(4).
:::

The theorem is used in the following way. Let a statement speak only of projective subspaces of an $n$-dimensional projective space over
$K$, of their inclusions, intersections, spans, and dimensions, and of cross-ratios. Its *dual statement* arises if inclusions are
reversed, if intersections are exchanged with spans, if the dimension $d$ is replaced by $n-1-d$, and if cross-ratios of points of a line
are exchanged with cross-ratios of hyperplanes of a pencil. If the statement is true for all projective spaces of dimension $n$ over $K$,
then the dual statement is true for all of them. Indeed, for $\mathbb{P}(V)$ it is the original statement for $\mathbb{P}(V^*)$. The
dimension and the field must be the same.

:::{prf:example} Dual statements
:label: ex-dual-statements

1. Let $n=2$. Through two different points passes exactly one line. The dual statement is that two different lines have exactly one
   common point. The dual of a triangle, given by three points that are not collinear, is given by three lines without a common point. This
   is again a triangle, where vertices and sides are exchanged.
1. Let $n=3$. Exactly one plane contains a given line and a given point outside the line. The dual statement is that a line and a plane
   that does not contain the line have exactly one common point. Three points that are not collinear are contained in exactly one plane.
   Dually, three planes that do not contain a common line have exactly one common point.
1. Let $n=2$. Two triangles in perspective from a point have a dual: two triangles in perspective from a line. So the dual of the
   theorem of Desargues for a plane ({prf:ref}`thm-desargues`) is its converse for a plane ({prf:ref}`thm-desargues-converse`).
1. Let $n=2$. The dual of the theorem of Pappus ({prf:ref}`thm-pappus`) is the following statement. Let $p$ and $q$ be different
   points with the joining line $m$. Let $a$, $b$, and $c$ be three different lines through $p$, and let $a'$, $b'$, and $c'$ be three
   different lines through $q$, all six different from $m$. Then the three lines

   $$
   \langle(b\cap c')\cup(b'\cap c)\rangle,\qquad\langle(c\cap a')\cup(c'\cap a)\rangle,\qquad\langle(a\cap b')\cup(a'\cap b)\rangle
   $$

   pass through a common point.
1. Let $n=2$. The dual of a complete quadrangle is a *complete quadrilateral*: four lines $a$, $b$, $c$, and $d$ of which no three
   pass through a common point. Its *diagonals* are the line $x$ through $a\cap b$ and $c\cap d$, the line $y$ through $a\cap c$ and
   $b\cap d$, and the line $z$ through $a\cap d$ and $b\cap c$. By {prf:ref}`thm-complete-quadrangle` they pass through a common point if
   and only if $K$ has the characteristic $2$. If the characteristic is not $2$, and $s$ is the line through $a\cap b$ and $y\cap z$, then
   $(a,b;x,s)=-1$.
:::

(sec-correlations-and-polarities)=
## Correlations and polarities

:::{prf:definition} Correlations and polarities
:label: def-correlation

Let $n\geq1$. A *correlation* of $\mathbb{P}(V)$ is a map $\kappa\colon\mathbb{P}(V)\to\mathbb{P}(V^*)$ of the form $\mathbb{P}(f)$
with a bijective linear map $f\colon V\to V^*$. It is also called a *reciprocity*. For a point $p$ with $\kappa(p)=[\varphi]$ the
hyperplane $H_\varphi$ is denoted by $p^\kappa$. For $S=\mathbb{P}(U)$ in $\mathcal{S}(V)$ let

$$
S^\kappa=\mathbb{P}(f(U)_0)=\bigcap_{p\in S}p^\kappa.
$$

A point $p$ is *absolute* for $\kappa$ if $p\in p^\kappa$. The correlation is a *polarity* if for all points $p$ and $q$ with
$q\in p^\kappa$ we have $p\in q^\kappa$. In this case $S^\kappa$ is called the *polar* of $S$, and points $p$ and $q$ with $q\in
p^\kappa$ are called *conjugate*. A *null polarity* is a correlation for which every point is absolute.
:::

:::{prf:theorem} Correlations and bilinear forms
:label: thm-correlations-and-bilinear-forms

Let $n\geq1$. For a nondegenerate bilinear form $B$ on $V$ let $\kappa_B=\mathbb{P}(f)$, where $f(v)$ is the linear form $x\mapsto B(x,v)$.

1. The map $\kappa_B$ is a correlation, and $[v]^{\kappa_B}=\{[x]\in\mathbb{P}(V):B(x,v)=0\}$. Every correlation is equal to $\kappa_B$
   for some nondegenerate bilinear form $B$, and $\kappa_B=\kappa_{B'}$ if and only if $B'=cB$ with $c\in K^\times$.
1. Let $\kappa$ be a correlation. The map $S\mapsto S^\kappa$ is a bijection from $\mathcal{S}(V)$ to itself, we have $S\subseteq T$ if
   and only if $T^\kappa\subseteq S^\kappa$, and $\dim S^\kappa=n-1-\dim S$.
1. For $\kappa=\kappa_B$ the following are equivalent: $\kappa$ is a polarity; $(S^\kappa)^\kappa=S$ for every $S\in\mathcal{S}(V)$; the
   form $B$ is symmetric or alternating.
:::

:::{prf:proof}

(1) The maps $f\colon V\to V^*$ that are linear correspond to the bilinear forms by $B(x,v)=f(v)(x)$. The map $f$ is injective if and only
if $v=0$ is the only vector with $B(x,v)=0$ for all $x\in V$. By {prf:ref}`thm-nondegenerate-bilinear-forms` this means that $B$ is
nondegenerate. Since $\dim V=\dim V^*$, injective linear maps $V\to V^*$ are bijective. So the correlations are the maps $\kappa_B$. The
rest of (1) follows from the definition of $[v]^\kappa$ and from {prf:ref}`prop-projective-maps`(3).

(2) Let $\kappa=\mathbb{P}(f)$. By {prf:ref}`thm-projective-subspaces-and-linear-subspaces` the map $\mathbb{P}(U)\mapsto\mathbb{P}(f(U))$
is an isomorphism of ordered sets from $\mathcal{S}(V)$ to $\mathcal{S}(V^*)$, and it preserves dimensions. By
{prf:ref}`thm-finite-codimension-duality`(2) the map $\mathbb{P}(\Phi)\mapsto\mathbb{P}(\Phi_0)$ is the inverse of the map $S\mapsto S^0$
in {prf:ref}`thm-projective-duality`(2). So (2) follows from this theorem.

(3) Let $\kappa=\kappa_B$ be a polarity. Then $B(x,v)=0$ implies $B(v,x)=0$ for all $x,v\in V$. So $B$ is reflexive, and its radical is
$\{0\}$. By {prf:ref}`thm-classification-of-reflexive-forms`(3), for $\sigma=\mathrm{id}$ and $\dim V=n+1\geq2$, the form $B$ is
symmetric or alternating.

Let $B$ be symmetric or alternating. For $S=\mathbb{P}(U)$ the subspace $S^\kappa$ belongs to $\{x\in V:B(x,u)=0\text{ for all }u\in U\}$,
which is the orthogonal complement $U^\perp$. So $(S^\kappa)^\kappa=S$ by {prf:ref}`thm-bilinear-orthogonal-complement`(3).

Let $(S^\kappa)^\kappa=S$ for all $S$, and let $q\in p^\kappa$. By (2) the inclusion $\{q\}\subseteq p^\kappa$ gives
$\{p\}=(p^\kappa)^\kappa\subseteq q^\kappa$. So $\kappa$ is a polarity.
:::

If $B$ has the matrix $G$ with respect to a basis, and $v$ has the coordinate column $\eta$, then $[v]^\kappa$ has the equation
$\xi^{\mathsf T}G\eta=0$ in the coordinates $\xi$. So its coefficients are the entries of the column $G\eta$. The polarity of
$\mathbb{P}^n(K)$ that belongs to the unit matrix is the map $p\mapsto p^\perp$ of {prf:ref}`prop-orthogonality-and-vector-product`. Not
every correlation is a polarity. For $n=1$ and $B(x,y)=x_0y_0+x_0y_1+x_1y_1$ the point $p=[1,0]$ has $p^\kappa=\{[x]:x_0=0\}=\{[0,1]\}$,
and the point $q=[0,1]$ has $q^\kappa=\{[x]:x_0+x_1=0\}$, which does not contain $p$.

:::{prf:proposition} Conjugate points on a line
:label: prop-conjugate-points-on-a-line

Let $B$ be a symmetric or alternating bilinear form on $V$, which can be degenerate. We call points $[v]$ and $[w]$ of $\mathbb{P}(V)$
*conjugate* for $B$ if $B(v,w)=0$, and we call $[v]$ *absolute* if $B(v,v)=0$. Let $\ell=\mathbb{P}(W)$ be a line of
$\mathbb{P}(V)$.

1. Let the restriction of $B$ to $W$ be nondegenerate. Then every point $p$ of $\ell$ is conjugate to exactly one point $\gamma(p)$ of
   $\ell$. The map $\gamma$ is a projectivity from $\ell$ to $\ell$, and $\gamma^2$ is the identity. Its fixed points are the absolute
   points of $\ell$. It is the identity if $B$ is alternating on $W$, and otherwise it is an involution.
1. Let the restriction of $B$ to $W$ be nondegenerate, let $K$ have a characteristic different from $2$, and let $B$ be symmetric. Then
   $\ell$ contains either no absolute point or exactly two. Let it contain two absolute points $a$ and $b$. Then two points $p$ and $q$ of
   $\ell\setminus\{a,b\}$ are conjugate if and only if $a,b;p,q$ are harmonic.
1. Let the restriction of $B$ to $W$ be degenerate. Then either all pairs of points of $\ell$ are conjugate, or $\ell$ contains exactly
   one point $r$ that is conjugate to all points of $\ell$. In the second case $r$ is the only absolute point of $\ell$, and no two points
   of $\ell\setminus\{r\}$ are conjugate.
:::

:::{prf:proof}

(1) Let $f\colon W\to W^*$ be the linear map for which $f(v)$ is the map $x\mapsto B(x,v)$, and let $j\colon W\to W^*$ be a bijective
linear map for which $j(w)(w)=0$ for all $w\in W$, as in the proof of {prf:ref}`prop-pencils-of-hyperplanes`. Both maps are
bijective. For $v\neq0$ the kernel of $f(v)$ has the dimension $1$. Let $w=j^{-1}(f(v))$. Then $w\neq0$ and $f(v)(w)=j(w)(w)=0$. So $[w]$
is the only point of $\ell$ that is conjugate to $[v]$, and $\gamma=\mathbb{P}(j^{-1}f)$. The relation between conjugate points is
symmetric, so $\gamma^2$ is the identity. We have $\gamma([v])=[v]$ if and only if $B(v,v)=0$. So the rest of (1) follows.

(2) If $B$ were alternating on $W$, then $B(v,w)=B(w,v)=-B(v,w)$ and so $B(v,w)=0$ for $v,w\in W$, which is false. So $\gamma$ is an
involution, and the statements follow from {prf:ref}`thm-involutions-of-a-projective-line`(4).

(3) Let $R$ be the radical of the restriction. If $R=W$, all pairs are conjugate. Otherwise $R=Kr_0$ with $r_0\neq0$. Let $r=[r_0]$, and
let $(r_0,w)$ be a basis of $W$. Since $B$ is not $0$ on $W$, we have $B(w,w)\neq0$. Two points of $\ell$ that are different from $r$ are
$[xr_0+w]$ and $[yr_0+w]$ with $x,y\in K$, and $B(xr_0+w,yr_0+w)=B(w,w)\neq0$. This shows that they are not conjugate, and for $x=y$ it
shows that they are not absolute.
:::

:::{prf:theorem} Self-polar simplices
:label: thm-self-polar-simplices

Let $K$ have a characteristic different from $2$, let $n\geq1$, and let $\kappa=\kappa_B$ be a polarity with a symmetric form $B$. A
*self-polar simplex* for $\kappa$ is an independent family $(p_0,\dots,p_n)$ of points of $\mathbb{P}(V)$ such that $p_i$ and $p_j$
are conjugate for $i\neq j$. For $n=2$ it is called a *self-polar triangle*.

1. An independent family $(p_0,\dots,p_n)$ is a self-polar simplex if and only if $p_i^\kappa$ is the span of the points $p_j$ with
   $j\neq i$, for $0\leq i\leq n$. The points of a self-polar simplex are not absolute.
1. Let $0\leq k\leq n$, and let $p_0,\dots,p_k$ be points that are not absolute and of which any two are conjugate. Then
   $(p_0,\dots,p_k)$ is independent, and it can be extended to a self-polar simplex. In particular there are self-polar simplices, and every
   point that is not absolute belongs to one.
1. Let $(b_0,\dots,b_n)$ be a basis of $V$. The points $[b_0],\dots,[b_n]$ form a self-polar simplex if and only if there are
   $c_0,\dots,c_n\in K^\times$ with

   $$
   B\Bigl(\sum_ix_ib_i,\sum_iy_ib_i\Bigr)=\sum_{i=0}^nc_ix_iy_i.
   $$
:::

:::{prf:proof}

(3) Both conditions say that the matrix of $B$ with respect to the basis is a diagonal matrix. Its diagonal entries are then not $0$,
because $B$ is nondegenerate.

(1) Let $p_i=[b_i]$, where $(b_0,\dots,b_n)$ is a basis of $V$. Let the family be a self-polar simplex. Then $p_i^\kappa$ contains the
points $p_j$ with $j\neq i$, and so their span. Both are hyperplanes, so they are equal. Since $p_i$ is not in this span, it is not
absolute. The converse is clear.

(2) Let $p_i=[v_i]$, and let $W$ be the span of $v_0,\dots,v_k$. If $\sum_ia_iv_i=0$, then $0=B(\sum_ia_iv_i,v_j)=a_jB(v_j,v_j)$ and so
$a_j=0$ for all $j$. So the $v_i$ are linearly independent, and with respect to this basis the restriction of $B$ to $W$ has a diagonal
matrix without zeros on the diagonal. So it is nondegenerate. By {prf:ref}`thm-bilinear-orthogonal-complement`(2) and (3) every element
of $V$ is in exactly one way the sum of an element of $W$ and an element of $W^\perp$, and the restriction of $B$ to $W^\perp$ is
nondegenerate. By {prf:ref}`thm-orthogonal-bases` the space $W^\perp$ has a basis that is orthogonal for $B$. Together with
$v_0,\dots,v_k$ it is an orthogonal basis of $V$, and (3) applies. A point that is not absolute exists, since otherwise $B$ would be
symmetric and alternating, and hence $0$, because $2\neq0$.
:::

:::{prf:theorem} Null polarities
:label: thm-null-polarities

Let $K$ be a field of any characteristic, and let $n\geq1$.

1. A correlation $\kappa_B$ is a null polarity if and only if $B$ is alternating. Every null polarity is a polarity. There is a null
   polarity of $\mathbb{P}(V)$ if and only if $n$ is odd.
1. If $\kappa$ and $\lambda$ are null polarities of $\mathbb{P}(V)$, then there is $\gamma\in\operatorname{PGL}(V)$ with
   $\gamma(p^\kappa)=\gamma(p)^\lambda$ for all points $p$.
1. Let $n=3$, and let $\kappa$ be a null polarity. Then the polar of a line is a line. We call a line $\ell$ a *null line* if
   $\ell^\kappa=\ell$. A line that passes through the point $p$ is a null line if and only if it is contained in the plane $p^\kappa$. If
   $\ell$ is not a null line, then $\ell\cap\ell^\kappa=\emptyset$, and every line that meets $\ell$ and $\ell^\kappa$ is a null line.
:::

:::{prf:proof}

(1) The point $[v]$ is absolute for $\kappa_B$ if and only if $B(v,v)=0$. This gives the first statement, and the second one follows from
{prf:ref}`thm-correlations-and-bilinear-forms`(3). By {prf:ref}`thm-alternating-bilinear-forms` the dimension $n+1$ of a space with a
nondegenerate alternating form is even. Conversely let $n+1=2m$, and let $e_1,f_1,\dots,e_m,f_m$ be a basis of $V$. Then

$$
B\Bigl(\sum_i(x_ie_i+x_i'f_i),\sum_i(y_ie_i+y_i'f_i)\Bigr)=\sum_{i=1}^m(x_iy_i'-x_i'y_i)
$$

is an alternating form, and its matrix has the determinant $1$. So it is nondegenerate.

(2) Let $\kappa=\kappa_B$ and $\lambda=\kappa_C$. By {prf:ref}`thm-alternating-bilinear-forms` the space $V$ has a basis
$e_1,f_1,\dots,e_m,f_m$ for $B$, and it has another basis $e_1',f_1',\dots,e_m',f_m'$ for $C$, such that the forms have the same values at
the pairs of basis vectors. Let $g$ be the linear map with $g(e_i)=e_i'$ and $g(f_i)=f_i'$. Then $C(g(x),g(v))=B(x,v)$ for all $x,v\in V$.
So $\gamma=\mathbb{P}(g)$ has the required property.

(3) By {prf:ref}`thm-correlations-and-bilinear-forms`(2) the polar of a line has the dimension $3-1-1=1$. Let $\ell=\mathbb{P}(U)$ and
$\kappa=\kappa_B$. Then $\ell^\kappa=\mathbb{P}(U^\perp)$, and $\ell^\kappa=\ell$ if and only if $U\subseteq U^\perp$, that is, if $B$ is
$0$ on $U$. Let $p=[v]$ with $v\in U$, and let $(v,w)$ be a basis of $U$. Since $B(v,v)=B(w,w)=0$, the form $B$ is $0$ on $U$ if and only
if $B(w,v)=0$, and this means that $[w]\in p^\kappa$. As $p\in p^\kappa$, this is equivalent to $\ell\subseteq p^\kappa$.

Let $\ell$ not be a null line. Then $B(w,v)\neq0$, so $B$ is nondegenerate on $U$ and $U\cap U^\perp=\{0\}$. Let $p\in\ell$ and
$q\in\ell^\kappa$. Then $p\neq q$ and $q\in\ell^\kappa\subseteq p^\kappa$. So the line through $p$ and $q$ is contained in $p^\kappa$, and
it is a null line.
:::

:::{prf:example} Polarities over small fields
:label: ex-polarities-over-small-fields

1. Over $\mathbb{F}_3$ the symmetric form

   $$
   B(x,y)=x_0y_0+x_1y_1+x_2y_2
   $$

   gives a polarity of the plane $\mathbb{P}^2(\mathbb{F}_3)$. Since $x^2=1$ for $x\neq0$ in $\mathbb{F}_3$, the absolute points are the
   points with three coordinates different from $0$. So there are four absolute points, and they are $[1,\pm1,\pm1]$. No three of them are
   collinear. Indeed $(1,1,1)$, $(1,1,-1)$, and $(1,-1,1)$ have the determinant $-4\neq0$, and every three of the four points arise from
   these three if the signs of the coordinates $x_1$ and $x_2$ are changed.
1. The same form gives a polarity of the plane $\mathbb{P}^2(\mathbb{F}_2)$. Here $B(x,x)=x_0^2+x_1^2+x_2^2=(x_0+x_1+x_2)^2$. So
   the absolute points are the three points $[1,1,0]$, $[1,0,1]$, and $[0,1,1]$ of a line. This line is the polar of $[1,1,1]$. So $[1,1,1]$
   is not absolute, and every point that is conjugate to it is absolute. This shows that {prf:ref}`thm-self-polar-simplices`(2) is false
   in characteristic $2$: a self-polar triangle that contains $[1,1,1]$ would have two conjugate points on this line, but
   $B((1,1,0),(1,0,1))=1$, and the same holds for the other pairs.
1. The alternating form

   $$
   B(x,y)=x_0y_1-x_1y_0+x_2y_3-x_3y_2
   $$

   on $K^4$ gives a null polarity of $\mathbb{P}^3(K)$. The point $[a_0,a_1,a_2,a_3]$ has the polar plane with the equation

   $$
   a_1x_0-a_0x_1+a_3x_2-a_2x_3=0,
   $$

   which contains the point. The line $\ell$ with the equations $x_2=x_3=0$ is not a null line, and its polar is the line with the equations
   $x_0=x_1=0$. The line through $[1,0,0,0]$ and $[0,0,1,0]$ is a null line.
1. Let $K=\mathbb{F}_q$. By {prf:ref}`thm-null-polarities`(3) the null lines through a point $p$ are the $q+1$ lines through $p$ in the
   plane $p^\kappa$. By {prf:ref}`thm-number-of-projective-subspaces` there are $(q+1)(q^2+1)$ points in $\mathbb{P}^3(\mathbb{F}_q)$, and
   every line contains $q+1$ of them. So there are $(q+1)(q^2+1)$ null lines. For $q=2$ these are $15$ of the $35$ lines.
:::

% history

Veblen and Young prove the principle of duality for a space of dimension $3$ from their axioms. They show that the dual statements of the
axioms follow from the axioms, and so the dual of every theorem can be derived in the same way. From this they obtain the principle for the
plane, where points and lines are exchanged (Section 11, pp. 26–29 of {cite}`VeblenYoung1910`). In the books of Sernesi and of Gruenberg and
Weir the principle is a consequence of the theorem on annihilators of subspaces, as on this page (Section 26, pp. 315–319 of
{cite}`Sernesi1989`) (Theorems 6 and 7, pp. 81 and 84 of {cite}`GruenbergWeir1977`). The second of these books also gives as an exercise
that the dual of the theorem of Desargues in the plane is its converse (Section 4.7, Exercise 1, p. 86 of {cite}`GruenbergWeir1977`). Berger
treats the cross-ratio of four hyperplanes of a pencil (Section 6.5, pp. 130–132 of {cite}`BergerM1987`).

Von Staudt considered the polarities of a plane in his book of 1847. He defined conjugate points, and the triangles of which every vertex is
the pole of the opposite side (Nos. 235 to 239, pp. 131–134 of {cite}`Staudt1847`). Veblen and Young define a correlation of a plane by
means of projectivities, describe it by a matrix, and show that a correlation that exchanges the vertices of a triangle with the opposite
sides is a polarity (Sections 93 and 94, pp. 262–266 of {cite}`VeblenYoung1910`). In real space Möbius described in 1833 a duality in which
every point lies in the plane that belongs to it. He found the form of its equation, and he studied the lines that belong to themselves
(Sections 4, 5, and 16 to 18, pp. 320–322 and 334–336 of {cite}`Moebius1833`). In a space of dimension $3$ Veblen and Young obtain the null
systems from sets of lines, the linear complexes, and they state as a corollary that a bijection between the points and the planes in which
every point lies in its plane is a null system (Section 108, pp. 324–325 of {cite}`VeblenYoung1910`).

Brauer refers to their book for a proof of this statement with a second condition, that for every point $p$ the planes of the points in the
plane of $p$ contain $p$. He remarks that the first condition alone is not sufficient (p. 248 of {cite}`Brauer1936`). With both conditions
he proved the statement for projective spaces of arbitrary dimension over every field (Section 5, p. 252 of {cite}`Brauer1936`). He allowed
correlations that are given by a linear map together with an automorphism of the field, and he showed that the ones of period $2$ belong to
symmetric, to alternating, and to Hermitian forms (Section 6, pp. 253–254 of {cite}`Brauer1936`). In a paper of the same year Birkhoff and
von Neumann considered the bijections of period $2$ that reverse the inclusions of the subspaces and for which no point lies in its polar.
In a space of dimension at least $3$ over a skew field they obtained them from the Hermitian forms $h$ with $h(x,x)\neq0$ for every vector
$x\neq0$ (Section 14, pp. 834–836, and Appendix, pp. 837–843 of {cite}`BirkhoffNeumann1936`). Taylor proves a theorem for all polarities
over skew fields, and attributes it to them (Theorem 7.1, pp. 53–54 of {cite}`Taylor1992`). The connection of polarities with bilinear forms
is also in the book of Gruenberg and Weir (Section 5.5, p. 110 of {cite}`GruenbergWeir1977`).

% formalisation-note

Mathlib contains the bijection $U\mapsto U^0$ from the subspaces of a finite-dimensional vector space to the subspaces of its dual space, in
the file `Mathlib/LinearAlgebra/Dual/Lemmas.lean` (by Johan Commelin, Fabian Glöckle, and Kyle Miller). The library Tau Ceti has hyperplanes
of $K^n$ as points of a projective space, with the action of the invertible matrices, in the file
`TauCeti/LinearAlgebra/Projectivization/Hyperplane.lean` (by the Tau Ceti contributors). Other files contain statements on the forms behind
correlations and polarities. Mathlib has the isomorphism to the dual space that belongs to a nondegenerate bilinear form, and the orthogonal
subspaces, in the files `Properties.lean` and `Orthogonal.lean` of its folder `Mathlib/LinearAlgebra/BilinearForm` (by Andreas Swerdlow and
Kexing Ying). It has the orthogonal bases of symmetric forms in the file `Basic.lean` of its folder `Mathlib/LinearAlgebra/QuadraticForm`
(by Anne Baanen, Kexing Ying, and Eric Wieser). Tau Ceti has the symplectic bases of alternating forms in the file `SymplecticBasis.lean` of
its folder `TauCeti/LinearAlgebra/BilinearForm`. Pencils of hyperplanes, the principle of duality, correlations, polarities, self-polar
simplices, and null polarities of projective spaces were not found in Mathlib or in Tau Ceti.
