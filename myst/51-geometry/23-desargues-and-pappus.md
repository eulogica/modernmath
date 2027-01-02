(sec-desargues-and-pappus)=
# The theorems of Desargues and Pappus

The theorem of Desargues says that two triangles whose vertices lie in pairs on three lines through one point have sides that meet in pairs
in three points of one line. The theorem of Pappus is a similar statement about three points on each of two lines.

For example, let $O=[1,1,1]$ in the projective plane $\mathbb{P}^2(\mathbb{Q})$, and take the triangle with the vertices $A=[1,0,0]$,
$B=[0,1,0]$, and $C=[0,0,1]$. The points $A'=[2,1,1]$, $B'=[1,3,1]$, and $C'=[1,1,4]$ lie on the lines $OA$, $OB$, and $OC$, because
$(2,1,1)=(1,1,1)+(1,0,0)$, $(1,3,1)=(1,1,1)+2(0,1,0)$, and $(1,1,4)=(1,1,1)+3(0,0,1)$. The line $BC$ has the equation $x_0=0$. The vector
$(1,3,1)-(1,1,4)=(0,2,-3)$ satisfies it, so $BC$ and $B'C'$ meet in $P=[0,2,-3]$. In the same way $CA$ and $C'A'$ meet in $Q=[-1,0,3]$,
because $(1,1,4)-(2,1,1)=(-1,0,3)$, and $AB$ and $A'B'$ meet in $R=[1,-2,0]$, because $(2,1,1)-(1,3,1)=(1,-2,0)$. The sum of the vectors
$(0,2,-3)$, $(-1,0,3)$, and $(1,-2,0)$ is $0$. So $P$, $Q$, and $R$ lie on one line, which has the equation $6x_0+3x_1+2x_2=0$. This
calculation with differences is the proof of the theorem in every projective space over a field or a skew field.

If only points and lines are given, by axioms, then the two theorems are conditions. They decide whether a projective plane has coordinates
in a skew field or in a field.

This page contains:

* {prf:ref}`def-triangles-in-perspective`: triangles in perspective from a point or from a line;
* {prf:ref}`thm-desargues`: the theorem of Desargues in projective spaces over a skew field;
* {prf:ref}`thm-desargues-converse`: its converse;
* {prf:ref}`thm-pappus`: the theorem of Pappus in projective spaces over a field;
* {prf:ref}`thm-pappus-and-commutativity`: it holds over a skew field only if the multiplication is commutative;
* {prf:ref}`cor-affine-desargues-and-pappus`: the two theorems for parallel lines of an affine space;
* {prf:ref}`def-projective-geometry`: projective geometries, given by axioms on points and lines;
* {prf:ref}`prop-planes-of-a-projective-geometry`: the planes of a projective geometry;
* {prf:ref}`thm-desargues-in-space`: the theorem of Desargues holds if not all points lie in one plane;
* {prf:ref}`ex-moulton-plane`: a projective plane in which it fails;
* {prf:ref}`def-desarguesian-and-pappian-planes`: Desarguesian and Pappian projective planes;
* {prf:ref}`prop-dual-of-a-pappian-plane`: the dual of a Pappian plane;
* {prf:ref}`thm-hessenberg`: Hessenberg's theorem, that Pappian planes are Desarguesian;
* {prf:ref}`thm-coordinates-of-projective-planes`: the planes that have coordinates in a skew field or in a field.

**Conventions.** The letter $K$ denotes a field, and $D$ denotes a skew field, whose multiplication can be commutative. For a left
vector space $V$ over $D$, the projective space $\mathbb{P}(V)$, its points $[v]$, lines, planes, and subspaces are defined as in
{prf:ref}`def-projective-space` and {prf:ref}`def-projective-subspace`. The results of [](#sec-projective-spaces) that are used here
for left vector spaces over $D$ are those that are true for them according to the conventions of that page. The dimension of $V$ can be
infinite. If $v\neq0$ is in $V$, then the point $[v]$ is the linear subspace $Dv$, so that $v\in[v]$.

If exactly one line passes through any two different points, we write $pq$ for the line through the points $p\neq q$. The points and lines
of a projective plane ({prf:ref}`def-projective-plane`) have this property. There we identify a line with the set of the points that
lie on it. This is possible because every line has at least three points, by {prf:ref}`prop-projective-plane-conditions`. Points are
*collinear* if there is a line that contains them. Two different lines have at most one common point, and if they have one, we say
that they *meet* in it.

(sec-triangles-in-perspective)=
## Triangles in perspective

:::{prf:definition} Triangles in perspective
:label: def-triangles-in-perspective

Let $\mathcal{P}$ be a set of points with a set of subsets, called lines, such that exactly one line passes through any two different
points. For example, $\mathcal{P}$ can be a projective space $\mathbb{P}(V)$ or a projective plane. A *triangle* $ABC$ in
$\mathcal{P}$ consists of three different points $A$, $B$, and $C$ that are not collinear. They are its *vertices*, and the lines
$BC$, $CA$, and $AB$ are its *sides*.

Let $ABC$ and $A'B'C'$ be triangles such that

$$
A\neq A',\quad B\neq B',\quad C\neq C',\quad BC\neq B'C',\quad CA\neq C'A',\quad AB\neq A'B'.
$$

1. The triangles are *in perspective from the point* $O$ if $O$ lies on the three lines $AA'$, $BB'$, and $CC'$.
1. The triangles are *in perspective from the line* $\ell$ if $\ell$ contains a common point $P$ of $BC$ and $B'C'$, a common point
   $Q$ of $CA$ and $C'A'$, and a common point $R$ of $AB$ and $A'B'$.
:::

In (1) the lines $AA'$, $BB'$, and $CC'$ are different from each other. Indeed, if $AA'=BB'$, then this line contains $A$, $B$, $A'$, and
$B'$, so that $AB=A'B'$, against the hypothesis. So the point $O$ is determined by the triangles. In (2) the points $P$, $Q$, and $R$ are
different from each other. Indeed, if $P=Q$, then this point lies on $BC$ and $CA$, so it is $C$, and it lies on $B'C'$ and $C'A'$, so it is
$C'$, against the hypothesis. So the line $\ell$ is determined as well. In both cases it is allowed that $O$ is a vertex, that $\ell$ is a
side, and that a vertex of one triangle lies on a side of the other. The two triangles can lie in different planes.

:::{prf:theorem} Theorem of Desargues
:label: thm-desargues

Let $V$ be a left vector space over the skew field $D$. If two triangles in $\mathbb{P}(V)$ with the properties in
{prf:ref}`def-triangles-in-perspective` are in perspective from a point, then they are in perspective from a line.
:::

:::{prf:proof}

Let $ABC$ and $A'B'C'$ be the triangles and $O$ the point, and let $o\neq0$ be a vector in $O$. Since $O$ lies on $AA'$, we have $O\subseteq
A+A'$. So there are vectors $a\in A$ and $a'\in A'$ with $o=a-a'$, where one of them can be $0$. In the same way there are $b\in B$, $b'\in
B'$, $c\in C$, and $c'\in C'$ with

$$
o=a-a'=b-b'=c-c'.
$$

Let $p=b-c$, $q=c-a$, and $r=a-b$. Then $p=b'-c'$, $q=c'-a'$, and $r=a'-b'$.

The vector $r$ is not $0$. Otherwise $a=b$ is in $A\cap B=\{0\}$ and $a'=b'$ is in $A'\cap B'=\{0\}$, so that $o=a-a'=0$. So $R=[r]$ is a
point. Since $r\in A+B$ and $r\in A'+B'$, it is a common point of $AB$ and $A'B'$. For the same reasons $P=[p]$ is a common point of $BC$
and $B'C'$, and $Q=[q]$ is a common point of $CA$ and $C'A'$. We have

$$
p+q+r=(b-c)+(c-a)+(a-b)=0.
$$

So the linear subspace spanned by $p$, $q$, and $r$ has dimension at most $2$, and $P$, $Q$, and $R$ lie on a line.
:::

:::{prf:theorem} Converse of the theorem of Desargues
:label: thm-desargues-converse

Let $V$ be a left vector space over $D$. If two triangles in $\mathbb{P}(V)$ with the properties in {prf:ref}`def-triangles-in-perspective`
are in perspective from a line, then they are in perspective from a point.
:::

:::{prf:proof}

Let $ABC$ and $A'B'C'$ be the triangles, and let $P$, $Q$, and $R$ be the common points of the sides. They are different and lie on a line.
So $R\subseteq P+Q$, and a vector $r\neq0$ in $R$ is $-p-q$ with $p\in P$ and $q\in Q$. Here $p\neq0$ because $R\neq Q$, and $q\neq0$
because $R\neq P$. Since $P\subseteq B+C$, $Q\subseteq C+A$, and $R\subseteq A+B$, there are vectors $a_1,a_2\in A$, $b_1,b_2\in B$, and
$c_1,c_2\in C$ with

$$
p=b_1-c_1,\qquad q=c_2-a_1,\qquad r=a_2-b_2.
$$

Then $(a_2-a_1)+(b_1-b_2)+(c_2-c_1)=p+q+r=0$. By {prf:ref}`prop-independent-points`(4) the points $A$, $B$, and $C$ are independent,
so the three differences are $0$. Hence there are $a\in A$, $b\in B$, and $c\in C$ with $p=b-c$, $q=c-a$, and $r=a-b$. In the same way
there are $a'\in A'$, $b'\in B'$, and $c'\in C'$ with $p=b'-c'$, $q=c'-a'$, and $r=a'-b'$. By comparing the two expressions for $r$ and for
$p$ we get

$$
a-a'=b-b'=c-c'.
$$

Let $o$ be this vector. If $o=0$, then $a=a'$ is in $A\cap A'=\{0\}$ and $b=b'$ is in $B\cap B'=\{0\}$, so that $r=a-b=0$, which is false.
So $O=[o]$ is a point. Since $o$ is in $A+A'$, in $B+B'$, and in $C+C'$, the point $O$ lies on $AA'$, $BB'$, and $CC'$.
:::

(sec-theorem-of-pappus)=
## The theorem of Pappus

:::{prf:theorem} Theorem of Pappus
:label: thm-pappus

Let $V$ be a vector space over the field $K$, and let $\ell$ and $m$ be different lines of $\mathbb{P}(V)$ with a common point $O$. Let $A$,
$B$, and $C$ be three different points of $\ell$, and let $A'$, $B'$, and $C'$ be three different points of $m$, all six different from $O$.
Then the following lines meet in the following points:

$$
BC'\text{ and }B'C\text{ in }P,\qquad CA'\text{ and }C'A\text{ in }Q,\qquad AB'\text{ and }A'B\text{ in }R,
$$

and the points $P$, $Q$, and $R$ are collinear.
:::

:::{prf:proof}

Let $O=[o]$. We choose a point $[u]\neq O$ on $\ell$ and a point $[v]\neq O$ on $m$. Since $\ell\neq m$, the vectors $o$, $u$, and $v$ are
linearly independent. By {prf:ref}`thm-veblen-young-axiom`(1) there are $\alpha,\beta,\gamma\in K$, different from each other, and
$\alpha',\beta',\gamma'\in K$, different from each other, with

$$
\begin{array}{lll}
A=[u+\alpha o],&B=[u+\beta o],&C=[u+\gamma o],\\
A'=[v+\alpha'o],&B'=[v+\beta'o],&C'=[v+\gamma'o].
\end{array}
$$

Let

$$
\begin{aligned}
p&=(\beta'-\gamma')u+(\beta-\gamma)v+(\beta\beta'-\gamma\gamma')o,\\
q&=(\gamma'-\alpha')u+(\gamma-\alpha)v+(\gamma\gamma'-\alpha\alpha')o,\\
r&=(\alpha'-\beta')u+(\alpha-\beta)v+(\alpha\alpha'-\beta\beta')o.
\end{aligned}
$$

These vectors are not $0$. We have

$$
\begin{aligned}
(\alpha'-\beta')(u+\alpha o)+(\alpha-\beta)(v+\beta'o)&=r,\\
(\alpha'-\beta')(u+\beta o)+(\alpha-\beta)(v+\alpha'o)&=r,
\end{aligned}
$$

because the multiplication of $K$ is commutative and

$$
\begin{aligned}
(\alpha'-\beta')\alpha+(\alpha-\beta)\beta'&=\alpha\alpha'-\alpha\beta'+\alpha\beta'-\beta\beta'=\alpha\alpha'-\beta\beta',\\
(\alpha'-\beta')\beta+(\alpha-\beta)\alpha'&=\beta\alpha'-\beta\beta'+\alpha\alpha'-\beta\alpha'=\alpha\alpha'-\beta\beta'.
\end{aligned}
$$

So $R=[r]$ lies on $AB'$ and on $A'B$. These lines are different, because otherwise $AB'$ contains $A$ and $B$, so that it is $\ell$, which
does not contain $B'$. So they meet in $R$. The six points and the formulas for $p$, $q$, and $r$ keep their form if $(A,B,C)$ and
$(A',B',C')$ are permuted cyclically. So $BC'$ and $B'C$ meet in $P=[p]$, and $CA'$ and $C'A$ meet in $Q=[q]$. Since $p+q+r=0$, the three
points are collinear.
:::

If one of the six points is equal to $O$, or if two of the points on one line are equal, then the two lines of a pair can be equal or not
defined, and where the two lines of every pair are defined and different, the statement is trivial. Therefore these positions are excluded.

:::{prf:theorem} The theorem of Pappus and the commutative law
:label: thm-pappus-and-commutativity

Let $V$ be a left vector space over the skew field $D$ with $\dim V\geq3$. The statement of {prf:ref}`thm-pappus` is true for all such
points of $\mathbb{P}(V)$ if and only if the multiplication of $D$ is commutative.
:::

:::{prf:proof}

If $D$ is commutative, this is {prf:ref}`thm-pappus`. Suppose that there are $a,c\in D$ with $ac\neq ca$. Then $a$ and $c$ are different
from each other and from $0$ and $1$. Let $e_1$, $e_2$, and $e_3$ be linearly independent vectors in $V$. On the line through $[e_1]$ and
$[e_3]$ and on the line through $[e_2]$ and $[e_3]$ we take the points

$$
\begin{array}{lll}
A=[ae_1+e_3],&B=[e_1+e_3],&C=[ce_1+e_3],\\
A'=[a^{-1}e_2+e_3],&B'=[e_2+e_3],&C'=[c^{-1}e_2+e_3].
\end{array}
$$

They satisfy the hypotheses with $O=[e_3]$. The differences

$$
(ae_1+e_3)-(e_2+e_3)=ae_1-e_2,\qquad(e_1+e_3)-(a^{-1}e_2+e_3)=a^{-1}(ae_1-e_2)
$$

show that the lines $AB'$ and $A'B$ meet in $R=[ae_1-e_2]$. With $c$ instead of $a$ we see that $B'C$ and $BC'$ meet in $P=[ce_1-e_2]$.
Since $a\neq c$, these points are different, and the line $PR$ is the line $n$ through $[e_1]$ and $[e_2]$. The line $CA'$ is different
from $n$, because $C$ is not on $n$. It meets $n$ in

$$
[(ce_1+e_3)-(a^{-1}e_2+e_3)]=[ce_1-a^{-1}e_2]=[ac\,e_1-e_2],
$$

and in the same way $C'A$ meets $n$ in $[ae_1-c^{-1}e_2]=[ca\,e_1-e_2]$. These two points are different because $ac\neq ca$. So $CA'$ and
$C'A$ have no common point on $n$, and the statement of {prf:ref}`thm-pappus` is false for the six points.
:::

:::{prf:corollary} The two theorems for parallel lines
:label: cor-affine-desargues-and-pappus

Let $E$ be an affine space over the field $K$.

1. Let $A$, $B$, and $C$ be points of $E$ that are not collinear, and let $A'$, $B'$, and $C'$ be three different points with $A'\neq A$,
   $B'\neq B$, and $C'\neq C$. Let the lines $AA'$, $BB'$, and $CC'$ be different from each other, and let them be parallel or have a common
   point. If $AB$ is parallel to $A'B'$ and $BC$ is parallel to $B'C'$, then $CA$ is parallel to $C'A'$.
1. Let $\ell$ and $m$ be different lines of $E$ that are parallel or have a common point. Let $A$, $B$, and $C$ be three different
   points of $\ell$ that are not on $m$, and let $A'$, $B'$, and $C'$ be three different points of $m$ that are not on $\ell$. If $AB'$ is
   parallel to $A'B$ and $BC'$ is parallel to $B'C$, then $CA'$ is parallel to $C'A$.
:::

:::{prf:proof}

By {prf:ref}`thm-projective-completion-of-an-affine-space` we can regard $E$ as the complement of the hyperplane $E_\infty$ of its
projective completion. Every line of $E$ is the part outside $E_\infty$ of exactly one line of the completion, and this line has exactly one
point in $E_\infty$. Two lines of $E$ are parallel if and only if these points at infinity are equal. We use the same letters for the lines
of the completion.

(1) The lines $AB$ and $BC$ are not parallel, and so $A'B'$ and $B'C'$ are not parallel. Hence $A'$, $B'$, and $C'$ are not collinear. If
$AB$ were equal to $A'B'$, this line would contain $A$, $A'$, $B$, and $B'$, and $AA'$ and $BB'$ would be equal. For the same reason the
other sides are different. The lines $AA'$, $BB'$, and $CC'$ have a common point in the completion, which is in $E_\infty$ if they are
parallel. So by {prf:ref}`thm-desargues` the common points $P$, $Q$, and $R$ of the sides are collinear. The points $R$ and $P$ are in
$E_\infty$ by hypothesis, and they are different. So the line through them is contained in $E_\infty$, and $Q\in E_\infty$. Thus $CA$ and
$C'A'$ are parallel.

(2) The lines $\ell$ and $m$ have a common point in the completion, and the six points are different from it. So by
{prf:ref}`thm-pappus` the points $P$, $Q$, and $R$ are collinear. By hypothesis $R$ and $P$ are in $E_\infty$. If $R=P$, then the lines
$A'B$ and $BC'$ have the two common points $B$ and $R$, so they are equal and contain $A'$ and $C'$. Then they are equal to $m$, which does
not contain $B$. So $R\neq P$, and $Q$ is in $E_\infty$ as in (1).
:::

(sec-projective-geometries-given-by-axioms)=
## Projective geometries given by axioms

:::{prf:definition} Projective geometry
:label: def-projective-geometry

A *projective geometry* is a set $\mathcal{P}$, whose elements are called *points*, together with a set of subsets of
$\mathcal{P}$, called *lines*, such that the following conditions hold.

1. For any two different points there is exactly one line that contains them.
1. Let $a$, $b$, and $c$ be points that are not collinear. Let $d$ be a point of the line $bc$, and let $e$ be a point of the line $ca$,
   with $d\neq e$. Then the lines $de$ and $ab$ have a common point.
1. Every line has at least three points.

If $m$ is a line and $a$ is a point that is not on $m$, then the union of the lines $ax$ for $x\in m$ is called the *plane* through $a$
and $m$.
:::

The points and lines of $\mathbb{P}(V)$ form a projective geometry for every left vector space $V$ over $D$, by
{prf:ref}`thm-veblen-young-axiom`. Here the plane through $a$ and $m=\mathbb{P}(M)$ is $\mathbb{P}(a+M)$, as in
{prf:ref}`def-projective-subspace`. Indeed, a point $[v+w]$ with $v\in a$ and $w\in M$ is $a$ if $w=0$, and otherwise it lies on the line
through $a$ and $[w]$. Every projective plane is a projective geometry, since any two of its lines have a common point and every line has
at least three points ({prf:ref}`prop-projective-plane-conditions`).

:::{prf:proposition} Planes of a projective geometry
:label: prop-planes-of-a-projective-geometry

Let $\mathcal{P}$ be a projective geometry.

1. Let $\pi$ be the plane through the point $a$ and the line $m$. If two different points are in $\pi$, then the line through them is
   contained in $\pi$. Any two different lines that are contained in $\pi$ have exactly one common point. The points of $\pi$ and the lines
   contained in $\pi$ form a projective plane.
1. For three points that are not collinear there is exactly one plane that contains them. In particular all common points of two
   different planes lie on one line, if there are at least two of them.
:::

:::{prf:proof}

We write (i), (ii), and (iii) for the three conditions in {prf:ref}`def-projective-geometry`. By (i) two different lines have at most
one common point.

(1) *Step 1. Let $y\neq z$ be points of $\pi$. Then the line $yz$ has a common point with $m$.* There are $x,x'\in m$ with $y\in ax$
and $z\in ax'$. Suppose that $a$ is on $yz$. One of the two points, say $y$, is different from $a$, and then $yz=ay=ax$ contains $x$. Now
suppose that $a$ is not on $yz$. Then $y\neq a$, $z\neq a$, and $x\neq x'$, since otherwise $yz=ax$. The points $x$, $x'$, and $a$ are not
collinear, $z$ is on $x'a$, and $y$ is on $ax$. By (ii) the lines $zy$ and $xx'=m$ have a common point.

*Step 2. Let $g$ be the line through two different points of $\pi$, and let $a$ not be on $g$. Then for every $x\in m$ the line $ax$
has a common point with $g$, and $g\subseteq\pi$.* This is clear if $g=m$. Otherwise $g$ has exactly one common point $n$ with $m$, by
Step 1, and there is a point $y\neq n$ in $g\cap\pi$. This point is not on $m$. There is $x'\in m$ with $y\in ax'$, and $x'\neq y$. We have
$x'\neq n$, since otherwise $ax'$ contains $n$ and $y$, so that it is $g$ and contains $a$. So $x'$ is not on $g=ny$, and $n$, $y$, and
$x'$ are not collinear. Let $x\in m$. If $x=x'$, then $y$ is a common point of $ax$ and $g$. Otherwise $a$ is on $yx'$, $x$ is on $x'n=m$,
and $a\neq x$. By (ii) the lines $ax$ and $ny=g$ have a common point. Finally let $w\in g$. The points $n$, $x'$, and $y$ are not
collinear, $a$ is on $x'y$, $w$ is on $yn=g$, and $a\neq w$. By (ii) the lines $aw$ and $nx'=m$ have a common point $x''$. So $w$ is on
$ax''\subseteq\pi$.

Now let $g$ be the line through two different points of $\pi$. If $a$ is on $g$, then $g=ax$ for some $x\in m$, as in Step 1, and
$g\subseteq\pi$. Otherwise $g\subseteq\pi$ by Step 2. This is the first statement.

*Step 3. Two different lines $g$ and $h$ in $\pi$ have a common point.* If $a$ is on both lines, this is clear. If $a$ is on $h$ and
not on $g$, then $h=ax$ with $x\in m$, and the statement follows from Step 2. Suppose that $a$ is on neither of them. If one of them is
$m$, we use Step 1. Otherwise the line $h$ has at least three points, at most one of them is on $g$, and at most one of them is on $m$. So
there is a point $a'\in h$ that is not on $g$ and not on $m$. Let $\pi'$ be the plane through $a'$ and $m$. By the first statement
$\pi'\subseteq\pi$. There is $x_0\in m$ with $a'\in ax_0$. Since $a'\neq x_0$, the line $a'x_0$ contains $a$, and so $a\in\pi'$. By the
first statement for $\pi'$ we have $\pi\subseteq\pi'$. So $\pi'=\pi$, and $g$ and $h$ are lines in $\pi'$ of which $h$ contains $a'$ and
$g$ does not. This case has been treated already.

So any two different points of $\pi$ lie on exactly one line in $\pi$, and any two different lines in $\pi$ have exactly one common point.
There are at least two lines in $\pi$, for example $m$ and $ax$ with $x\in m$, and every line has at least three points. By
{prf:ref}`prop-projective-plane-conditions` the points and lines of $\pi$ form a projective plane.

(2) Let $p$, $q$, and $r$ be points that are not collinear. The plane $\pi_0$ through $p$ and $qr$ contains them. Let $\pi$ be a plane that
contains them. By (1) the line $qr$ and the lines $px$ for $x\in qr$ are contained in $\pi$, so $\pi_0\subseteq\pi$. Let $y\in\pi$ with
$y\neq p$. The lines $py$ and $qr$ are contained in $\pi$, and they are different since $p$ is not on $qr$. By (1) they have a common point
$x$, and $y\in px\subseteq\pi_0$. So $\pi=\pi_0$. If two different planes have at least two common points, then they have no three common
points that are not collinear, and so all common points are on the line through two of them.
:::

:::{prf:theorem} Theorem of Desargues in space
:label: thm-desargues-in-space

Let $\mathcal{P}$ be a projective geometry whose points do not all lie in one plane. If two triangles in $\mathcal{P}$ with the properties
in {prf:ref}`def-triangles-in-perspective` are in perspective from a point, then they are in perspective from a line.
:::

:::{prf:proof}

Let $ABC$ and $A'B'C'$ be the triangles and $O$ the point. We use {prf:ref}`prop-planes-of-a-projective-geometry` without further
mention. In particular two different lines in a plane meet, and a line that contains two points of a plane is contained in it. The lines
$AA'$, $BB'$, and $CC'$ are different from each other, as was shown after {prf:ref}`def-triangles-in-perspective`.

*The point $O$ is a vertex.* By symmetry let $O=A$. Then $A$ and $B$ are on $BB'$, so $AB=BB'$, and this line meets $A'B'$ in $R=B'$.
In the same way $CA=CC'$ meets $C'A'$ in $Q=C'$. The points $B'$ and $C'$ are in the plane that contains $A$, $B$, and $C$. So $BC$ and
$B'C'$ meet in a point $P$. The line $B'C'$ contains $P$, $Q$, and $R$.

*The point $O$ is not a vertex.* The plane that contains $O$, $A$, and $B$ also contains $A'$ and $B'$. So the lines $AB$ and $A'B'$
meet in a point $R$. In the same way $BC$ and $B'C'$ meet in a point $P$, and $CA$ and $C'A'$ meet in a point $Q$. Let $\pi$ be the plane
that contains $A$, $B$, and $C$, and let $\pi'$ be the plane that contains $A'$, $B'$, and $C'$. If $\pi\neq\pi'$, then $P$, $Q$, and $R$
are common points of two different planes, and they are collinear.

Let $\pi=\pi'$. Then $O\in AA'\subseteq\pi$. There is a point $S$ that is not in $\pi$. The line $OS$ has a point $S'$ that is different
from $O$ and $S$. The point $S'$ is not in $\pi$, since otherwise $\pi$ contains the line $OS'=OS$. The lines $OA=AA'$ and $OS$ are
different. The plane that contains $O$, $A$, and $S$ also contains $A'$ and $S'$. The lines $SA$ and $S'A'$ in this plane are different,
since otherwise they are equal to $SS'=OS$, which does not contain $A$. So they meet in a point $A''$. This point is not in $\pi$, because
$A$ is the only point of $SA$ in $\pi$, and $A'$ is the only point of $S'A'$ in $\pi$, and $A\neq A'$. In the same way $SB$ and $S'B'$ meet
in a point $B''$, and $SC$ and $S'C'$ meet in a point $C''$, and these points are not in $\pi$.

We have $A''\neq B''$. Indeed, $SA\neq SB$ since $S$ is not on $AB$. So $S$ is the only common point of $SA$ and $SB$. In the same way $S'$
is the only common point of $S'A'$ and $S'B'$, and $S\neq S'$. The line $A''B''$ is in the plane that contains $S$, $A$, and $B$. It is
different from $AB$, and so it meets $AB$, in a point of $\pi$. It is also in the plane that contains $S'$, $A'$, and $B'$, and it meets
$A'B'$ in a point of $\pi$. As $A''$ is not in $\pi$, the line $A''B''$ has at most one point in $\pi$. So this point is on $AB$ and on
$A'B'$, and it is $R$. Thus $R$ is on $A''B''$. In the same way $B''\neq C''$, $C''\neq A''$, $P$ is on $B''C''$, and $Q$ is on $C''A''$.

The points $A''$, $B''$, and $C''$ are not collinear, since otherwise a line that is not contained in $\pi$ contains the points $P$, $Q$,
and $R$ of $\pi$, which are different from each other. So there is a plane $\pi''$ that contains $A''$, $B''$, and $C''$. It contains $P$,
$Q$, and $R$, and it is different from $\pi$. So $P$, $Q$, and $R$ are common points of two different planes, and they are collinear.
:::

So a projective plane in which the theorem of Desargues fails is not a plane of a projective geometry with further points. The following
plane is of this kind.

:::{prf:example} Moulton plane
:label: ex-moulton-plane

For a real number $s$ let $s^*=2s$ if $s>0$, and $s^*=s$ if $s\leq0$. So $s\mapsto s^*$ is a strictly increasing bijection of $\mathbb{R}$.
For $x\in\mathbb{R}$ let

$$
\varphi_s(x)=\begin{cases}sx&\text{if }x\leq0,\\s^*x&\text{if }x>0.\end{cases}
$$

The *Moulton plane* is $\mathbb{R}^2$ with the following lines: for every $c\in\mathbb{R}$ the line $x=c$ of slope $\infty$, and for
all $s,b\in\mathbb{R}$ the line $y=\varphi_s(x)+b$ of slope $s$. So the lines of positive slope are broken at the line $x=0$, and the other
lines are the usual ones.

*It is an affine plane.* Two different points on a line $x=c$ are on no other line. Let $(x_1,y_1)$ and $(x_2,y_2)$ be points with
$x_1<x_2$. The number $\varphi_s(x_2)-\varphi_s(x_1)$ is $s(x_2-x_1)$ if $x_2\leq0$, it is $s^*(x_2-x_1)$ if $x_1\geq0$, and it is
$s^*x_2+s(-x_1)$ if $x_1<0<x_2$. In all cases it is a strictly increasing bijection of $\mathbb{R}$ as a function of $s$. So there is
exactly one $s$ for which it is $y_2-y_1$, and then there is exactly one $b$ such that the line $y=\varphi_s(x)+b$ contains both points.
Hence any two points are on exactly one line. Two different lines of the same slope have no common point. Two lines of different slopes
have exactly one common point. This is clear if one of the slopes is $\infty$. If $s<s'$, then

$$
\varphi_{s'}(x)-\varphi_s(x)=\begin{cases}(s'-s)x&\text{if }x\leq0,\\(s'^*-s^*)x&\text{if }x>0,\end{cases}
$$

with $s'-s>0$ and $s'^*-s^*>0$. So this function is a strictly increasing bijection of $\mathbb{R}$, and it takes the value $b-b'$ exactly
once. This means that the lines $y=\varphi_s(x)+b$ and $y=\varphi_{s'}(x)+b'$ have exactly one common point.

*Its completion is a projective plane.* We add one point $\omega_s$ to all lines of slope $s$, for every $s\in\mathbb{R}\cup\{\infty\}$,
and one line that consists of the new points. Then any two different points are on exactly one line, any two different lines have exactly
one common point, and no three of the points $(0,0)$, $(-1,0)$, $(0,-1)$, and $(-1,-1)$ are on one line. So we have a projective plane.

*The theorem of Desargues fails.* The triangles with the vertices

$$
\begin{array}{lll}
A=(-1,2),&B=(-3,4),&C=(-2,1),\\
A'=(-1,-2),&B'=(-3,-4),&C'=(-2,-1)
\end{array}
$$

are in perspective from $\omega_\infty$, because $A$ and $A'$, $B$ and $B'$, and $C$ and $C'$ have the same first coordinate. The sides are
the following lines.

$$
\begin{array}{ll}
AB\colon&y=-x+1,\\
A'B'\colon&y=x-1\text{ for }x\leq0,\quad y=2x-1\text{ for }x>0,\\
BC\colon&y=-3x-5,\\
B'C'\colon&y=3x+5\text{ for }x\leq0,\quad y=6x+5\text{ for }x>0,\\
CA\colon&y=x+3\text{ for }x\leq0,\quad y=2x+3\text{ for }x>0,\\
C'A'\colon&y=-x-3.
\end{array}
$$

The lines $AB$ and $A'B'$ meet in $R=(\tfrac23,\tfrac13)$, $BC$ and $B'C'$ meet in $P=(-\tfrac53,0)$, and $CA$ and $C'A'$ meet in
$Q=(-3,0)$. The line through $P$ and $Q$ is $y=0$, and it does not contain $R$. In the real plane the lines $y=-x+1$ and $y=x-1$ meet in
$(1,0)$, and the three points are collinear. By {prf:ref}`thm-desargues` this projective plane is not isomorphic to $\mathbb{P}(V)$ for
a left vector space $V$ over a skew field.
:::

(sec-desarguesian-and-pappian-planes)=
## Projective planes

:::{prf:definition} Desarguesian and Pappian planes
:label: def-desarguesian-and-pappian-planes

A projective plane is *Desarguesian* if two triangles with the properties in {prf:ref}`def-triangles-in-perspective` that are in
perspective from a point are always in perspective from a line.

A projective plane is *Pappian* if the following holds. Let $\ell$ and $m$ be different lines with the common point $O$. Let $A$, $B$,
and $C$ be three different points of $\ell$, and let $A'$, $B'$, and $C'$ be three different points of $m$, all six different from $O$.
Then the common point of $BC'$ and $B'C$, the common point of $CA'$ and $C'A$, and the common point of $AB'$ and $A'B$ are collinear.
:::

In the second part the lines $BC'$ and $B'C$ are different, since $BC'$ contains only the point $B$ of $\ell$. So they have exactly one
common point, and the same is true for the other pairs. By {prf:ref}`thm-desargues` the projective plane $\mathbb{P}(V)$ is Desarguesian
for every left vector space $V$ of dimension $3$ over a skew field $D$. By {prf:ref}`thm-pappus-and-commutativity` it is Pappian if and
only if $D$ is a field. The plane of {prf:ref}`ex-moulton-plane` is not Desarguesian.

:::{prf:proposition} Dual of a Pappian plane
:label: prop-dual-of-a-pappian-plane

The dual of a Pappian projective plane is Pappian.
:::

:::{prf:proof}

The dual is a projective plane by {prf:ref}`cor-projective-plane-dual`. In a Pappian plane let $X\neq Y$ be points, let $g_0$, $g_1$,
and $g_2$ be three different lines through $X$, and let $h_0$, $h_1$, and $h_2$ be three different lines through $Y$, all six different
from the line $XY$. Let $Z_{ij}$ be the common point of $g_i$ and $h_j$. We have to show that the lines $Z_{12}Z_{21}$, $Z_{20}Z_{02}$, and
$Z_{01}Z_{10}$ have a common point.

The lines $g_2$ and $h_2$ are different, and their common point is $Z_{22}$. The points $X$, $Z_{20}$, and $Z_{21}$ are on $g_2$, and the
points $Y$, $Z_{12}$, and $Z_{02}$ are on $h_2$. The point $X$ is not on $h_j$, and $Y$ is not on $g_i$, because these lines are different
from $XY$. So $Z_{20}\neq X$ and $Z_{21}\neq X$. If $Z_{20}=Z_{21}$, this is a common point of $h_0$ and $h_1$, so it is $Y$, and $Y$ is on
$g_2$, which is false. So the three points on $g_2$ are different. None of them is on $h_2$, since a common point of $h_2$ and $h_0$ or
$h_1$ is $Y$. In the same way the three points on $h_2$ are different and not on $g_2$. We apply the property in
{prf:ref}`def-desarguesian-and-pappian-planes` to

$$
(A,B,C)=(X,Z_{20},Z_{21}),\qquad(A',B',C')=(Y,Z_{12},Z_{02}).
$$

The lines $BC'=Z_{20}Z_{02}$ and $B'C=Z_{12}Z_{21}$ have a common point $Z$. The lines $CA'=Z_{21}Y=h_1$ and $C'A=Z_{02}X=g_0$ meet in
$Z_{01}$. The lines $AB'=XZ_{12}=g_1$ and $A'B=YZ_{20}=h_0$ meet in $Z_{10}$. So $Z$, $Z_{01}$, and $Z_{10}$ are collinear. As $Z_{01}\neq
Z_{10}$, the point $Z$ is on the line $Z_{01}Z_{10}$, and it is a common point of the three lines.
:::

:::{prf:theorem} Hessenberg's theorem
:label: thm-hessenberg

Every Pappian projective plane is Desarguesian. In such a plane it is also true that two triangles with the properties in
{prf:ref}`def-triangles-in-perspective` that are in perspective from a line are in perspective from a point.
:::

:::{prf:proof}

Let $a_1b_1c_1$ and $a_2b_2c_2$ be triangles with the properties in {prf:ref}`def-triangles-in-perspective`, where $a_1$ corresponds
to $a_2$, and so on. Let $p$, $q$, and $r$ be the common points of $b_1c_1$ and $b_2c_2$, of $c_1a_1$ and $c_2a_2$, and of $a_1b_1$ and
$a_2b_2$. If $\{x,y,z\}=\{a,b,c\}$ and $\{i,j\}=\{1,2\}$, we write $E(x,i)$ for the statement that $x_i$ is on the side $y_jz_j$ of the
other triangle.

*Step 1. Preparations.* Let the triangles be in perspective from the point $o$. If $o$ is a vertex, we can suppose that $o=a_1$. Then
the line $a_1b_1=b_1b_2$ meets $a_2b_2$ in $r=b_2$, and $c_1a_1=c_1c_2$ meets $c_2a_2$ in $q=c_2$. So $p$, $q$, and $r$ are on $b_2c_2$.
Now let $o$ not be a vertex. The lines $L_x=x_1x_2$ for $x\in\{a,b,c\}$ are different from each other, and $o$ is their only common point.
If $o$ were on a side $x_iy_i$, then $x_iy_i=L_x=L_y$, which is false. So $o$ is on no side, and the following property (S) holds: a side
of one of the triangles that contains $x_i$ has only the point $x_i$ in common with $L_x$.

*Step 2. Let $o$ not be a vertex. If neither $E(b,1)$ nor $E(c,2)$ holds, then $p$, $q$, and $r$ are collinear.* So we suppose that
$b_1$ is not on $a_2c_2$ and that $c_2$ is not on $a_1b_1$. Let $s$ be the common point of $a_1b_1$ and $a_2c_2$. It is none of the points
$a_1$, $b_1$, $a_2$, $c_2$, by (S) and by hypothesis. So by (S) it is not on $L_a$, $L_b$, or $L_c$. Let $M$ be the line $os$. It contains
no vertex, and it is not a side. Let $N$ be the line $b_1c_2$. It is different from $L_b$ and $L_c$, and so it does not contain $o$. By
hypothesis and by (S) the line $N$ has only the point $b_1$ in common with $a_1b_1$ and with $b_1c_1$, and it has only the point $c_2$ in
common with $a_2c_2$ and with $b_2c_2$. In particular $s$ is not on $N$. Let $t$ be the common point of $M$ and $b_1c_1$, let $u$ be the
common point of $N$ and $L_a$, and let $v$ be the common point of $M$ and $b_2c_2$. Then $t$ and $v$ are not on $N$, and $u$ is not on $M$,
because $M\cap L_a=\{o\}$. So $t\neq u$ and $v\neq u$. Also $u\neq b_1$ and $u\neq c_2$, because $b_1$ and $c_2$ are not on $L_a$. Finally
$t\neq s$ and $v\neq s$, because $a_1b_1$ meets $b_1c_1$ only in $b_1$ and $a_2c_2$ meets $b_2c_2$ only in $c_2$.

First we use the points $o,c_1,c_2$ of $L_c$ and the points $b_1,s,a_1$ of $a_1b_1$. They are different, and none of them is on both lines.
The lines $c_1a_1$ and $c_2s=c_2a_2$ meet in $q$, the lines $c_2b_1$ and $oa_1$ meet in $u$, and the lines $os$ and $b_1c_1$ meet in $t$.
So $q$, $u$, and $t$ are collinear.

Then we use the points $o,b_1,b_2$ of $L_b$ and the points $c_2,a_2,s$ of $a_2c_2$. They are different, and none of them is on both lines.
The lines $b_1s=a_1b_1$ and $a_2b_2$ meet in $r$, the lines $b_2c_2$ and $os$ meet in $v$, and the lines $oa_2$ and $b_1c_2$ meet in $u$.
So $r$, $v$, and $u$ are collinear.

If $t=v$, then this point is on $b_1c_1$ and $b_2c_2$, so it is $p$, and $q$ and $r$ are on the line $pu$. If $t\neq v$, we use the points
$b_1,c_2,u$ of $N$ and the points $v,t,s$ of $M$. They are different, and none of them is on both lines. The lines $c_2s=a_2c_2$ and $tu$
meet in $q$, the lines $uv$ and $sb_1=a_1b_1$ meet in $r$, and the lines $b_1t=b_1c_1$ and $vc_2=b_2c_2$ meet in $p$. So $p$, $q$, and $r$
are collinear.

*Step 3. Let $o$ not be a vertex. If $p$, $q$, and $r$ are not collinear, then either $E(x,1)$ holds for all $x\in\{a,b,c\}$ and
$E(x,2)$ holds for no $x$, or the same is true with $1$ and $2$ exchanged.* The letters in Step 2 can be permuted. So for $y\neq z$ at
least one of $E(y,1)$ and $E(z,2)$ holds. They do not hold together. Otherwise, if $x$ is the third letter, the lines $x_2z_2$ and $x_1y_1$
both contain $y_1$ and $z_2$, which are different points since $L_y\cap L_z=\{o\}$. So they are equal, and the side $x_1y_1$ contains $x_1$
and $x_2$, against (S). So for $y\neq z$ exactly one of $E(y,1)$ and $E(z,2)$ holds. If $E(a,1)$ holds, then $E(b,2)$ and $E(c,2)$ do not
hold, so $E(c,1)$ and $E(b,1)$ hold, and so $E(a,2)$ does not hold. If $E(a,1)$ does not hold, then $E(b,2)$ and $E(c,2)$ hold, so $E(c,1)$
and $E(b,1)$ do not hold, and so $E(a,2)$ holds.

*Step 4. The dual of Steps 2 and 3.* By {prf:ref}`prop-dual-of-a-pappian-plane` what has been proved also holds in the dual plane. The
sides of a triangle are the vertices of a triangle of the dual plane, and the conditions in {prf:ref}`def-triangles-in-perspective` remain
the same, with the two kinds of perspective exchanged. The statement $E(x,i)$ for the dual triangles says that the side $y_iz_i$ contains
the common point $x_j$ of $x_jy_j$ and $x_jz_j$, and this is $E(x,j)$ for the given triangles. So we have the following result. If two
triangles are in perspective from a line that is not a side of either of them, and if neither $E(x,1)$ holds for all $x$ nor $E(x,2)$ holds
for all $x$, then they are in perspective from a point.

*Step 5. The remaining case.* Let $o$ not be a vertex, and suppose by Step 3 and by symmetry that $E(x,1)$ holds for all $x$ and that
$E(x,2)$ holds for no $x$. So $a_1$ is on $b_2c_2$, $b_1$ is on $c_2a_2$, and $c_1$ is on $a_2b_2$. We show that $p$, $q$, and $r$ are
collinear. By (S) a vertex $x_i$ is not on the sides of the other triangle that contain $x_j$. We use this several times. We have $q\neq
r$, since otherwise this point is on $c_1a_1$ and $a_1b_1$, so that it is $a_1$, and it is on $c_2a_2$ and $a_2b_2$, so that it is $a_2$.
Let $L$ be the line $qr$. The point $q$ is on $c_1a_1$ and on $c_2a_2$, and $r$ is on $a_1b_1$ and on $a_2b_2$. We have $q\neq a_1$ and
$r\neq a_1$, because $a_1$ is not on $c_2a_2$ and not on $a_2b_2$, and in the same way $q\neq a_2$ and $r\neq a_2$. So $q$ is not on
$a_1b_1$ or $a_2b_2$, and $r$ is not on $c_1a_1$ or $c_2a_2$. Hence $L$ is none of these four sides, and it contains neither $a_1$ nor
$a_2$, because the line $a_1q=c_1a_1$ does not contain $r$ and the line $a_2q=c_2a_2$ does not contain $r$. If $L=b_2c_2$, then $r$ is the
common point $b_2$ of $b_2c_2$ and $a_2b_2$, and $b_2$ is on $a_1b_1$, against (S). So $L\neq b_2c_2$.

Let $p'$ be the common point of $L$ and $b_2c_2$. Since $b_1$ is not on $b_2c_2$, we have $p'\neq b_1$, and the line $b_1p'$ is different
from $b_2c_2$. It is also different from $c_1a_1$, which does not contain $b_1$. Let $c'$ be the common point of $b_1p'$ and $c_1a_1$. If
$c'=c_1$, then $b_1p'=b_1c_1$, so $p'$ is on $b_1c_1$ and $b_2c_2$. Then $p=p'$ is on $L$, as we want to show.

Suppose that $c'\neq c_1$. We have $c'\neq b_1$, as $b_1$ is not on $c_1a_1$. We have $c'\neq a_1$, since otherwise the line $b_1p'=a_1b_1$
meets $b_2c_2$ in $a_1$, so that $p'=a_1$, which is not on $L$. So $c'$ is not on $a_1b_1$, and $a_1b_1c'$ is a triangle. We compare it
with $a_2b_2c_2$. We have $c'\neq c_2$, because $c_2$ is not on $c_1a_1$. The sides $a_1b_1$, $c'a_1=c_1a_1$, and $b_1c'=b_1p'$ are
different from $a_2b_2$, $c_2a_2$, and $b_2c_2$ and meet them in $r$, $q$, and $p'$. So the triangles $a_1b_1c'$ and $a_2b_2c_2$ are in
perspective from the line $L$. This line is not $b_1p'$, since otherwise it contains $b_1$ and $r$. These points are different, because
$b_1$ is not on $a_2b_2$, and so $L$ would be $a_1b_1$. So $L$ is not a side of either of the two triangles. The point $c'$ is not on
$a_2b_2$, since the line $c_1a_1$ meets $a_2b_2$ in $c_1\neq c'$. The point $c_2$ is not on $a_1b_1$, since $E(c,2)$ does not hold for the
given triangles. So Step 4 shows that the lines $a_1a_2$, $b_1b_2$, and $c'c_2$ have a common point, which is $o$. Hence $c'$ is on the
line $oc_2=L_c$. As $c'$ is also on $c_1a_1$, it is equal to $c_1$, by (S). This contradicts the supposition.

So every Pappian plane is Desarguesian. By {prf:ref}`prop-dual-of-a-pappian-plane` its dual is Pappian and therefore Desarguesian.
This is the second statement.
:::

:::{prf:theorem} Coordinates of projective planes
:label: thm-coordinates-of-projective-planes

Two projective planes are isomorphic if there is a bijection between their points that takes lines to lines in both directions. Let
$\mathcal{P}$ be a projective plane.

1. The plane $\mathcal{P}$ is Desarguesian if and only if it is isomorphic to $\mathbb{P}(V)$ for a left vector space $V$ of dimension
   $3$ over a skew field.
1. The plane $\mathcal{P}$ is Pappian if and only if it is isomorphic to $\mathbb{P}^2(K)$ for a field $K$.
1. If $\mathcal{P}$ is Desarguesian and has only finitely many points, then it is Pappian.
:::

:::{prf:proof}

(1) If $\mathcal{P}$ is isomorphic to $\mathbb{P}(V)$, then it is Desarguesian by {prf:ref}`thm-desargues`. For the converse one removes
a line from $\mathcal{P}$, and constructs the skew field from the translations and the dilatations of the affine plane that remains. This
construction is not given on this page.

(2) If $\mathcal{P}$ is isomorphic to $\mathbb{P}^2(K)$, then it is Pappian by {prf:ref}`thm-pappus-and-commutativity`. Conversely let
$\mathcal{P}$ be Pappian. By {prf:ref}`thm-hessenberg` it is Desarguesian, and by (1) it is isomorphic to $\mathbb{P}(V)$, where $V$ has
dimension $3$ over a skew field $D$. By {prf:ref}`thm-pappus-and-commutativity` the multiplication of $D$ is commutative. As $V$ has a
basis with three elements, $\mathbb{P}(V)$ is isomorphic to $\mathbb{P}^2(D)$.

(3) By (1) we can suppose that $\mathcal{P}=\mathbb{P}(V)$ for a skew field $D$. By {prf:ref}`thm-veblen-young-axiom`(1) every line has
$|D|+1$ points. So $D$ is finite, and it is a field by {prf:ref}`thm-wedderburn-little`. So $\mathcal{P}$ is Pappian by
{prf:ref}`thm-pappus-and-commutativity`.
:::

% history

Von Staudt proved the theorem of Desargues and its converse in 1847 for two triangles in one plane. He projected one of the triangles into
another plane, so that the theorem became a statement about planes in space (No. 90, p. 41 of {cite}`Staudt1847`). The textbook of Veblen
and Young derives both statements in this way from axioms on points and lines (Sections 6 to 8 and 16, pp. 16–20 and 41 of
{cite}`VeblenYoung1910`). Their axioms are those of {prf:ref}`def-projective-geometry`, with the supposition that not all points lie in one
plane. They had published a system of axioms of this kind in 1908 (pp. 348–350 of {cite}`VeblenYoung1908`). The writings of Desargues and
of Pappus, after whom the theorems are named, were not consulted for this page.

Hilbert asked in 1899 which axioms the theorem of Desargues needs in the plane. He stated it for triangles with parallel sides, as in
{prf:ref}`cor-affine-desargues-and-pappus`(1), and deduced it from his axioms of space, or from those on congruence in the plane. He showed
by an example that it does not follow from the axioms of the plane on incidence, order, and parallels (Sections 22 and 23, pp. 49–54 of
{cite}`Hilbert1899`). From the theorem he constructed a calculus of segments, in which all rules for fields hold except the commutative law
of multiplication, and a space that contains the given plane (Sections 24 to 30, pp. 55–70 of {cite}`Hilbert1899`). He also explained that
the commutative law is the theorem of Pappus, which he called the theorem of Pascal (Section 34, pp. 75–76 of {cite}`Hilbert1899`). This is
the affine form of {prf:ref}`thm-pappus-and-commutativity`. Moulton described the plane of {prf:ref}`ex-moulton-plane` in 1902, as a simpler
example than that of Hilbert. There the lines of positive slope are broken at the other axis, with an arbitrary factor different from $1$,
and he showed that the theorems of Desargues and of Pappus fail (pp. 192–195 of {cite}`Moulton1902`). The form on this page is in the
lecture notes of Moorhouse (p. 11 of {cite}`Moorhouse2007`). Cameron describes it with the same factor and sketches why the theorem of
Desargues fails. He also reports that Veblen and Wedderburn constructed finite projective planes in which this theorem fails (p. 18 of
{cite}`Cameron2015`).

The coordinates of a Desarguesian plane are constructed in Artin's book from the translations and dilatations of the affine plane. There the
theorem of Pappus is shown to be equivalent to the commutative law, and it is deduced that finite Desarguesian planes are Pappian. Artin
remarked in 1957 that no purely geometric proof of this was known (Chapter II, pp. 51–75 of {cite}`Artin1957`). There are later works on
this question, which were not consulted for this page. According to its review in zbMATH, a paper of Tecklenburg gives a proof for finite
affine planes that is synthetic except for the last step, where facts on cyclotomic polynomials are used ({cite}`Tecklenburg1987`; Zbl
0636.51001). According to its summary in zbMATH, a paper of Bamberg and Penttila gives a geometric proof for finite projective spaces
({cite}`BambergPenttila2015`; Zbl 1316.12001).

Hessenberg deduced the theorem of Desargues from that of Pappus in 1905. He gave a proof for the affine plane that uses the theorem of
Pappus three times (Section 4, pp. 165–166 of {cite}`Hessenberg1905`). Pshyk reports that a case is missing in it, and gives a complete
proof for three lines through one point of an affine plane. If the corresponding vertices on these lines are $a$ and $a'$, $b$ and $b'$, and
$c$ and $c'$, then the missing case is that the parallel to $bb'$ through $a$ contains $c'$ (pp. 92 and 94–97 of {cite}`Pshyk2025`). For the
projective plane Hessenberg shows that the composition of two perspectivities between three lines through one point is a perspectivity. He
makes an exception for a plane in which every line has three points, if the centres of the two perspectivities and the common point of the
three lines are collinear (Sections 5 to 7, pp. 166–172 of {cite}`Hessenberg1905`). This does not occur, because in such a plane one centre
is on the third line and the other one is on the first line. Pedoe, as quoted by Bruen, writes that Pickert lists eight defective versions
of the theorem, and that two of these proofs are by Hessenberg himself (p. 3 of {cite}`Bruen2023`). The quotation does not say which proofs
are meant.

De Vogelaere divides the proof into two cases, and leaves the reduction to them as an exercise. In the first case there are, after a
permutation of the letters, a vertex of one triangle and a vertex of the other one, with different letters, such that neither of them is on
the corresponding side of the other triangle. He attributes this case to Hessenberg. In the second case all vertices of one triangle are on
the sides of the other one. He attributes this case and the reduction to a paper of Cronheim of 1953 (p. 179 of {cite}`DeVogelaere2019`),
which was not consulted for this page ({cite}`Cronheim1953`). According to Pshyk, that paper contains a complete proof for projective planes
(p. 92 of {cite}`Pshyk2025`). Kusak and Leończuk published a proof for projective planes and spaces that was checked by the program Mizar
(pp. 217–219 of {cite}`KusakLeonczuk1991`). Banakh gives a proof for affine spaces that follows the one of Hessenberg and fills in the
details (p. 344 of {cite}`Banakh2026`). Step 2 of the proof of {prf:ref}`thm-hessenberg` is the argument in the book of Cameron, with three
applications of the theorem of Pappus, which he gives for the general position (Theorem 2.3, p. 22 of {cite}`Cameron2015`). The special
positions in Steps 1 and 3 to 5 were worked out for this page.

The calculations with vectors for {prf:ref}`thm-desargues`, {prf:ref}`thm-desargues-converse`, and {prf:ref}`thm-pappus` follow the book of
Gruenberg and Weir (Sections 2.4 and 2.7, pp. 22–26 and 38–41 of {cite}`GruenbergWeir1977`). The theorem of Pappus is also in the textbook
of Sernesi (Theorem 25.2, pp. 303–304 of {cite}`Sernesi1989`).

% formalisation-note

The theorem of Desargues is in the library Tau Ceti, in the file `TauCeti/LinearAlgebra/Projectivization/Desargues.lean` (by the Tau Ceti
contributors), for the projective space of every vector space over a skew field. There the common points of the sides are given, and the
conclusion is that they are collinear. The axioms of projective planes are in the file `Mathlib/Combinatorics/Configuration.lean` (by Thomas
Browning). The converse of the theorem of Desargues, the theorem of Pappus and its relation to the commutative law, projective geometries
given by axioms, the Moulton plane, and Hessenberg's theorem were not found in Mathlib or in Tau Ceti.
