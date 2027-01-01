(sec-burnside-rings)=
# Burnside rings and marks


The Burnside ring of a finite group consists of the formal differences of finite sets on which the group acts, with the disjoint union as
addition and the cartesian product as multiplication. An element of this ring is determined by its marks, which count the points that are
fixed by the subgroups. For example, let $G$ be a group of prime order $p$. Every finite set with an action of $G$ is a disjoint union of
points and of copies of $G$, so the elements of the Burnside ring are the combinations $a+bx$ with integers $a$ and $b$, where $x$ is the
class of $G$ and $x^2=px$. The marks of $a+bx$ are the number $a+pb$ for the trivial subgroup and the number $a$ for the whole group. If
only those transitive sets are allowed that a transfer system permits, then the same construction gives the incomplete Burnside rings.

This page contains, as its main results, the theorem that finite sets with an action of $G$ are classified by their marks, and that the
marks embed the Burnside ring in a product of copies of $\mathbb Z$ ({prf:ref}`thm-marks-of-the-burnside-ring`); the congruences that
describe the image ({prf:ref}`thm-congruences-for-the-burnside-ring`); the idempotents of the Burnside ring, with a characterisation of the
solvable groups ({prf:ref}`thm-idempotents-and-perfect-subgroups`); the marks of the incomplete Burnside rings
({prf:ref}`thm-marks-of-the-incomplete-burnside-ring`) and their dependence on the least admissible subgroups
({prf:ref}`prop-marks-and-least-admissible-subgroups`); and a formula for the idempotents after the order of the group has been inverted
({prf:ref}`thm-idempotents-of-the-incomplete-burnside-ring`), in particular for the top idempotent ({prf:ref}`prop-top-idempotent`).

It also contains the products of transitive sets ({prf:ref}`prop-products-of-transitive-g-sets`); the definition of the Burnside ring
({prf:ref}`def-burnside-ring`) and its standard basis ({prf:ref}`prop-basis-of-the-burnside-ring`); the fixed points of subgroups
({prf:ref}`prop-fixed-points-of-g-sets`), the definition of the marks ({prf:ref}`def-marks`), and the triangular shape of the table of marks
({prf:ref}`lem-triangularity-of-the-marks`) with two examples ({prf:ref}`ex-tables-of-marks`); restriction, conjugation, and induction
({prf:ref}`def-change-of-groups-for-burnside-rings` and {prf:ref}`prop-marks-and-change-of-groups`); sets over an orbit
({prf:ref}`prop-g-sets-over-an-orbit`); the definition of the incomplete Burnside rings ({prf:ref}`def-incomplete-burnside-ring`) and their
first properties ({prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`); the examples that come from normal subgroups
({prf:ref}`ex-incomplete-burnside-ring-of-a-normal-subgroup`) and two top idempotents ({prf:ref}`ex-top-idempotents`); and the relation
between marks and permutation representations ({prf:ref}`prop-permutation-representations-and-marks` and
{prf:ref}`ex-klein-four-group-and-permutation-representations`).

**Conventions.** Let $G$ be a finite group. A *$G$-set* is a set with an action of $G$ in the sense of {prf:ref}`def-g-space`, and an
*isomorphism* of $G$-sets is a bijective $G$-map. If $H$ is a subgroup of $G$, then $G/H$ is the set of the left cosets $gH$ with the action
$a\cdot gH=agH$. The coset $H$ is one of its points. For a subgroup $J$ of $G$ we write $X^J=\{x\in X:jx=x\text{ for all }j\in J\}$. We
write $(H)$ for the conjugacy class of a subgroup $H$ in a group that is clear from the context, and a product or a sum over $(H)$ has one
term for each class. A homomorphism of rings preserves the unit element. We write $1$ also for the trivial group. In formulas with
coefficients in a commutative ring $k$, an integer stands for its image in $k$, and we say that it is invertible in $k$ if this image is. If
$X$ and $Y$ are $G$-sets, then $G$ acts on the disjoint union $X\sqcup Y$ and, by $g(x,y)=(gx,gy)$, on the product $X\times Y$.

(sec-finite-g-sets)=
## Finite sets with a group action

:::{prf:proposition} Products and restrictions of transitive sets
:label: prop-products-of-transitive-g-sets

Let $G$ be a finite group, let $H$ and $K$ be subgroups of $G$, and let $R\subseteq G$ be a set that contains exactly one element of every
double coset $HgK=\{hgk:h\in H,\ k\in K\}$.

1. As a set with an action of $H$, the $G$-set $G/K$ is isomorphic to the disjoint union of the sets $H/(H\cap gKg^{-1})$ with $g\in R$.
1. The $G$-set $G/H\times G/K$ is isomorphic to the disjoint union of the $G$-sets $G/(H\cap gKg^{-1})$ with $g\in R$.
:::

:::{prf:proof}
By {prf:ref}`prop-transitive-actions-cosets`(1) the stabiliser of $gK$ in $G$ is $gKg^{-1}$, and by
{prf:ref}`prop-transitive-actions-cosets`(2) an orbit is isomorphic to the set of the cosets of the stabiliser of any of its points.

(1) The points $aK$ and $bK$ of $G/K$ lie in the same orbit of $H$ if and only if $haK=bK$ for some $h\in H$, and so if and only if
$HaK=HbK$. Hence the points $gK$ with $g\in R$ represent the orbits of $H$, each of them once. The stabiliser of $gK$ in $H$ is $H\cap
gKg^{-1}$.

(2) Every orbit of $G$ in $G/H\times G/K$ contains a point of the form $(H,aK)$. Two points $(H,aK)$ and $(H,bK)$ lie in the same orbit if
and only if there is $h\in G$ with $hH=H$ and $haK=bK$, and so if and only if $HaK=HbK$. The stabiliser of $(H,gK)$ is $H\cap gKg^{-1}$.
:::

:::{prf:definition} Burnside ring
:label: def-burnside-ring

Let $G$ be a finite group. The isomorphism classes of finite $G$-sets form a commutative monoid $A^+(G)$ with the addition that is given by
the disjoint union and with the class of the empty set as zero. Its group completion $B(G)$ is the *Burnside ring* of $G$. We write $[X]$
for the class of a finite $G$-set $X$ in $B(G)$. The multiplication of $B(G)$ is the biadditive map with

$$
[X]\,[Y]=[X\times Y]
$$

for all finite $G$-sets $X$ and $Y$. It exists and is unique. Indeed, $X\times(Y\sqcup Z)$ is isomorphic to $(X\times Y)\sqcup(X\times Z)$,
and $X\times Y$ to $Y\times X$. So by {prf:ref}`thm-universal-property-of-the-group-completion`(2) the map $[Y]\mapsto[X\times Y]$ extends
to a unique endomorphism of the group $B(G)$, which depends additively on $X$, and the same theorem extends it in the variable $X$. The
multiplication is associative and commutative because the product of sets is so up to isomorphism, and the class $[G/G]$ of a point is the
unit element. So $B(G)$ is a commutative ring.

For a commutative ring $k$ we put $B(G;k)=k\otimes_{\mathbb Z}B(G)$. This is a commutative $k$-algebra. We write $[X]$ also for the element
$1\otimes[X]$.
:::

:::{prf:proposition} Standard basis of the Burnside ring
:label: prop-basis-of-the-burnside-ring

Let $G$ be a finite group. For a finite $G$-set $X$ and a subgroup $H$ of $G$ let $n_H(X)$ be the number of the orbits of $X$ that are
isomorphic to $G/H$.

1. Two finite $G$-sets $X$ and $Y$ are isomorphic if and only if $n_H(X)=n_H(Y)$ for all subgroups $H$ of $G$. This holds also if and only
   if $[X]=[Y]$ in $B(G)$.
1. The classes $[G/H]$, where $H$ runs through a set of representatives of the conjugacy classes of subgroups of $G$, form a basis of the
   abelian group $B(G)$, and $[X]=\sum_{(H)}n_H(X)[G/H]$ for every finite $G$-set $X$.
1. Let $H$ and $K$ be subgroups of $G$, and let $R$ contain exactly one element of every double coset $HgK$. Then

   $$
   [G/H]\,[G/K]=\sum_{g\in R}[G/(H\cap gKg^{-1})].
   $$
:::

:::{prf:proof}
Every $G$-set is the disjoint union of its orbits. By {prf:ref}`prop-transitive-actions-cosets`, every orbit is isomorphic to $G/H$ for a
subgroup $H$, and $G/H$ and $G/K$ are isomorphic if and only if $H$ and $K$ are conjugate. So a finite $G$-set $X$ is isomorphic to the
disjoint union of $n_H(X)$ copies of $G/H$ for each class $(H)$. This gives the formula in (2). An isomorphism maps orbits onto orbits. So
isomorphic $G$-sets have the same numbers $n_H$, and the converse holds by the description of $X$.

Let $r$ be the number of the conjugacy classes of subgroups. The map $[X]\mapsto(n_H(X))_{(H)}$ is a homomorphism from the monoid $A^+(G)$
to $\mathbb Z^r$, and by {prf:ref}`thm-universal-property-of-the-group-completion`(2) it extends to a homomorphism $n\colon B(G)\to\mathbb
Z^r$. It maps the classes $[G/H]$ to the standard basis vectors. So it is surjective, and the classes $[G/H]$ are linearly independent. By
the formula in (2), and since every element of $B(G)$ is a difference $[X]-[Y]$ by
{prf:ref}`thm-universal-property-of-the-group-completion`(1), these classes generate $B(G)$. This proves (2), and $n$ is an isomorphism.
Hence $[X]=[Y]$ if and only if $n_H(X)=n_H(Y)$ for all $H$, which completes (1). The assertion (3) follows from
{prf:ref}`prop-products-of-transitive-g-sets`(2).
:::

(sec-marks)=
## The marks of a finite set

:::{prf:proposition} Fixed points of subgroups
:label: prop-fixed-points-of-g-sets

Let $G$ be a finite group, let $J$ and $L$ be subgroups of $G$, and let $X$ be a finite $G$-set. Let $X^J$ be the set of the points $x\in X$
with $jx=x$ for all $j\in J$.

1. The map $f\mapsto f(J)$ is a bijection from the set of the $G$-maps $f\colon G/J\to X$ onto $X^J$.
1. For $g\in G$ we have $gX^J=X^{gJg^{-1}}$. So $|X^J|=|X^{gJg^{-1}}|$.
1. Let $(L)$ be the set of the conjugates of $L$ in $G$. We have $(G/L)^J=\{gL:J\leq gLg^{-1}\}$ and

   $$
   \begin{aligned}
   |(G/L)^J|&=\frac{1}{|L|}\,\bigl|\{g\in G:g^{-1}Jg\leq L\}\bigr|\\
   &=[N_G(L):L]\cdot\bigl|\{L'\in(L):J\leq L'\}\bigr|.
   \end{aligned}
   $$
1. The set $(G/L)^J$ is not empty if and only if $J$ is contained in a conjugate of $L$, and $|(G/L)^L|=[N_G(L):L]$.
:::

:::{prf:proof}
(1) Let $f\colon G/J\to X$ be a $G$-map. For $j\in J$ we have $jf(J)=f(jJ)=f(J)$, so $f(J)\in X^J$. Since $f(gJ)=gf(J)$, the map $f$ is
determined by $f(J)$. Conversely, let $x\in X^J$. Then $J\leq G_x$, so $gJ\mapsto gx$ is well defined, and it is a $G$-map that maps $J$ to
$x$.

(2) If $x\in X^J$ and $j\in J$, then $gjg^{-1}\cdot gx=gx$. So $gX^J\subseteq X^{gJg^{-1}}$, and the opposite inclusion follows if we apply
this to $g^{-1}$ and $gJg^{-1}$.

(3) The stabiliser of $gL$ is $gLg^{-1}$ by {prf:ref}`prop-transitive-actions-cosets`(1), so $gL$ is fixed by $J$ if and only if $J\leq
gLg^{-1}$. The set $S=\{g\in G:J\leq gLg^{-1}\}$ is a union of cosets $gL$, each of which has $|L|$ elements. This gives the first equality.
The map $g\mapsto gLg^{-1}$ from $S$ to the set of the conjugates of $L$ that contain $J$ is surjective. For $g,g'\in S$ we have
$gLg^{-1}=g'Lg'^{-1}$ if and only if $g^{-1}g'\in N_G(L)$. So every fibre of this map has $|N_G(L)|$ elements, and $|S|$ is the product of
$|N_G(L)|$ and the number of the conjugates of $L$ that contain $J$.

(4) The first assertion follows from (3). A conjugate of $L$ that contains $L$ has the same order as $L$, so it is equal to $L$, and (3)
gives the second assertion.
:::

:::{prf:definition} Mark of a subgroup
:label: def-marks

Let $G$ be a finite group, and let $J$ be a subgroup of $G$. The *mark* of $J$ on a finite $G$-set $X$ is the number $|X^J|$ of the points
of $X$ that are fixed by all elements of $J$. We have $(X\sqcup Y)^J=X^J\sqcup Y^J$ and $(X\times Y)^J=X^J\times Y^J$, and $J$ fixes the
point of $G/G$. So there is a unique homomorphism of rings

$$
m_J\colon B(G)\longrightarrow\mathbb Z\qquad\text{with}\qquad m_J([X])=|X^J|
$$

for all finite $G$-sets $X$. It is called the *mark homomorphism* of $J$. By {prf:ref}`prop-fixed-points-of-g-sets`(2) it depends only on
the conjugacy class of $J$. For a commutative ring $k$ we denote the homomorphism $B(G;k)\to k$ of $k$-algebras that maps $c\otimes b$ to
$c\,m_J(b)$ by the same symbol $m_J$.

Let $K_1,\dots,K_r$ be representatives of the conjugacy classes of subgroups of $G$. The matrix with the entries $m_{K_i}([G/K_j])$ is the
*table of marks* of $G$.
:::

If $H$ is a subgroup of $G$, then the marks on finite $H$-sets are homomorphisms $m_J\colon B(H)\to\mathbb Z$ for the subgroups $J$ of $H$.
For a finite $G$-set $X$ and a subgroup $J$ of $H$ the number $|X^J|$ is the same if we regard $X$ as an $H$-set.

:::{prf:lemma} Triangular shape of the marks
:label: lem-triangularity-of-the-marks

Let $G$ be a finite group, and let $T$ be a set of subgroups of $G$ that contains, with a subgroup, all its conjugates. Let $K_1,\dots,K_r$
be representatives of the conjugacy classes of the subgroups in $T$, numbered so that $|K_1|\geq|K_2|\geq\dots\geq|K_r|$, and let
$a_{ij}=|(G/K_j)^{K_i}|$ for $1\leq i,j\leq r$.

1. We have $a_{ij}=0$ for $i<j$, and $a_{jj}=[N_G(K_j):K_j]$.
1. The homomorphism $\mathbb Z^r\to\mathbb Z^r$ with the matrix $(a_{ij})$ is injective, and its cokernel is finite of order
   $\prod_{j=1}^r[N_G(K_j):K_j]$.
1. Let $k$ be a commutative ring. The $k$-linear map $k^r\to k^r$ with the matrix $(a_{ij})$ is bijective if and only if all numbers
   $[N_G(K_j):K_j]$ are invertible in $k$.
:::

:::{prf:proof}
(1) Suppose that $i<j$ and $a_{ij}\neq0$. By {prf:ref}`prop-fixed-points-of-g-sets`(4) the group $K_i$ is contained in a conjugate of $K_j$.
Since $|K_i|\geq|K_j|$, it is equal to this conjugate. This contradicts the choice of the representatives. The entry $a_{jj}$ is given by
the same proposition.

(2) Let $d_j=a_{jj}\geq1$, let $v_1,\dots,v_r\in\mathbb Z^r$ be the columns of the matrix, and let $M$ be the subgroup that they generate.
We show that every $w\in\mathbb Z^r$ is congruent modulo $M$ to exactly one vector $u$ with $0\leq u_j<d_j$ for all $j$. By (1) the first
$j-1$ coordinates of $v_j$ vanish, and the $j$-th one is $d_j$. So we can subtract a multiple of $v_1$ from $w$ to bring the first
coordinate into the required range, then a multiple of $v_2$ for the second coordinate, without a change of the first one, and so on. This
gives a vector $u$. If $u$ and $u'$ are two such vectors, then $u-u'=\sum_jc_jv_j$ with integers $c_j$. If the $c_j$ are not all zero, and
if $i$ is the least index with $c_i\neq0$, then the $i$-th coordinate of $u-u'$ is $c_id_i$, and its absolute value is at least $d_i$. This
is impossible. So $u=u'$. Hence $\mathbb Z^r/M$ has $\prod_jd_j$ elements. The same argument shows that $\sum_jc_jv_j=0$ only if all $c_j$
are zero, so the homomorphism is injective.

(3) By (1) and {prf:ref}`prop-determinant-rules`(4) the determinant of the matrix is $\prod_ja_{jj}$. By
{prf:ref}`prop-determinant-endomorphism`(3) the map is bijective if and only if this product is a unit of $k$. A product of elements of a
commutative ring is a unit if and only if all factors are units.
:::

:::{prf:theorem} Classification of finite sets by their marks
:label: thm-marks-of-the-burnside-ring

Let $G$ be a finite group.

1. Two finite $G$-sets $X$ and $Y$ are isomorphic if and only if $|X^J|=|Y^J|$ for all subgroups $J$ of $G$.
1. The homomorphism of rings

   $$
   m\colon B(G)\longrightarrow\prod_{(J)}\mathbb Z,\qquad m(b)=(m_J(b))_{(J)},
   $$

   is injective, and its cokernel is a finite group of order $\prod_{(J)}[N_G(J):J]$. The products are over the conjugacy classes of
   subgroups of $G$.
1. Let $k$ be a commutative ring. The homomorphism $B(G;k)\to\prod_{(J)}k$ of $k$-algebras with the components $m_J$ is an isomorphism if
   and only if $|G|$ is invertible in $k$.
:::

:::{prf:proof}
We apply {prf:ref}`lem-triangularity-of-the-marks` to the set $T$ of all subgroups of $G$. By {prf:ref}`prop-basis-of-the-burnside-ring`(2)
the classes $[G/K_j]$ form a basis of $B(G)$. With respect to this basis and the standard basis of $\prod_{(J)}\mathbb Z$ the map $m$ has
the matrix $(a_{ij})$. So (2) is {prf:ref}`lem-triangularity-of-the-marks`(2). The elements $1\otimes[G/K_j]$ form a basis of the $k$-module
$B(G;k)$ by {prf:ref}`prop-extension-of-scalars`, and by {prf:ref}`lem-triangularity-of-the-marks`(3) the map in (3) is bijective if and
only if all numbers $[N_G(K_j):K_j]$ are invertible in $k$. They divide $|G|$ by {prf:ref}`thm-lagrange`, and $|G|$ is one of them, for the
trivial subgroup. This proves (3).

In (1) isomorphic $G$-sets have the same marks. If $|X^J|=|Y^J|$ for all $J$, then $m([X])=m([Y])$, so $[X]=[Y]$ by (2), and $X$ and $Y$ are
isomorphic by {prf:ref}`prop-basis-of-the-burnside-ring`(1).
:::

:::{prf:example} Two tables of marks
:label: ex-tables-of-marks

1. Let $G$ be a group of prime order $p$, and let $x=[G/1]$. Then $m_1(x)=p$ and $m_G(x)=0$. So $x^2=px$, and $B(G)$ is isomorphic to
   $\mathbb Z[t]/(t^2-pt)$. The image of $m$ consists of the pairs $(m_1,m_G)$ of integers with $m_1\equiv m_G$ modulo $p$.
1. Let $G$ be the symmetric group on three letters, let $C_2$ be a subgroup of order $2$, and let $C_3$ be the subgroup of order $3$. Every
   subgroup of $G$ is conjugate to exactly one of $1,C_2,C_3,G$, and the marks are

   $$
   \begin{array}{c|cccc}
   &[G/1]&[G/C_2]&[G/C_3]&[G/G]\\\hline
   m_1&6&3&2&1\\
   m_{C_2}&0&1&0&1\\
   m_{C_3}&0&0&2&1\\
   m_G&0&0&0&1
   \end{array}
   $$

   The cokernel of $m$ has order $6\cdot1\cdot2\cdot1=12$. The products of basis elements can be read off from the table. For instance
   $[G/C_2]^2=[G/C_2]+[G/1]$, $[G/C_2][G/C_3]=[G/1]$, and $[G/C_3]^2=2[G/C_3]$.
:::

:::{prf:proof}
(1) The subgroups of $G$ are $1$ and $G$, so $1=[G/G]$ and $x$ form a basis of $B(G)$ by {prf:ref}`prop-basis-of-the-burnside-ring`(2). The
marks of $x$ are $|G|=p$ and $0$. The elements $x^2$ and $px$ have the same marks $p^2$ and $0$, so they are equal by
{prf:ref}`thm-marks-of-the-burnside-ring`(2). Hence $t\mapsto x$ defines a homomorphism of rings from $\mathbb Z[t]/(t^2-pt)$ to $B(G)$, and
it maps the basis $1,t$ to the basis $1,x$. The marks of $a+bx$ are $m_1=a+pb$ and $m_G=a$, and this gives the image of $m$.

(2) The three subgroups of order $2$ are conjugate, and each of them is its own normaliser. The subgroups $1$, $C_3$, and $G$ are normal. By
{prf:ref}`prop-fixed-points-of-g-sets`(3) the mark $m_J([G/L])$ is the product of $[N_G(L):L]$ and the number of the conjugates of $L$ that
contain $J$. For $L=C_2$ this is the number of the subgroups of order $2$ that contain $J$. It is $3$ for $J=1$, it is $1$ for $J=C_2$, and
it is $0$ for $C_3$ and $G$. For a normal subgroup $L$ it is $[G:L]$ if $J\leq L$, and $0$ otherwise. The order of the cokernel is given by
{prf:ref}`thm-marks-of-the-burnside-ring`(2). In the order $m_1,m_{C_2},m_{C_3},m_G$ the marks of the three products are $(9,1,0,0)$,
$(6,0,0,0)$, and $(4,0,4,0)$, and these are the marks of $[G/C_2]+[G/1]$, of $[G/1]$, and of $2[G/C_3]$.
:::

(sec-congruences-and-idempotents-of-the-burnside-ring)=
## Congruences and idempotents

By {prf:ref}`thm-marks-of-the-burnside-ring` an element of the Burnside ring is the same as a family of integers that satisfies certain
conditions. For a subgroup $K$ of $G$ and an element $g$ of $N_G(K)$ let $\langle K,g\rangle$ be the subgroup that is generated by $K$ and
$g$. It depends only on the coset $gK$, the subgroup $K$ is normal in it, and its quotient by $K$ is the cyclic group that is generated by
$gK$.

:::{prf:theorem} Congruences between marks
:label: thm-congruences-for-the-burnside-ring

Let $G$ be a finite group, and let $f$ be a function from the set of the subgroups of $G$ to $\mathbb Z$ with $f(gHg^{-1})=f(H)$ for all
subgroups $H$ of $G$ and all $g\in G$. The following are equivalent.

1. There is an element $b\in B(G)$ with $m_H(b)=f(H)$ for all subgroups $H$ of $G$.
1. For every subgroup $K$ of $G$ we have

   $$
   \sum_{gK\in N_G(K)/K}f(\langle K,g\rangle)\equiv0\quad\text{modulo }[N_G(K):K],
   $$

   where $\langle K,g\rangle$ is the subgroup of $G$ that is generated by $K$ and $g$.
:::

:::{prf:proof}
(1)$\Rightarrow$(2). Both sides of the congruence are additive in $b$, and every element of $B(G)$ is a difference of classes of finite
$G$-sets by {prf:ref}`thm-universal-property-of-the-group-completion`(1). So we may assume that $b=[X]$ for a finite $G$-set $X$. Let $K$ be
a subgroup of $G$. By {prf:ref}`prop-fixed-points-of-g-sets`(2) the group $N_G(K)$ maps $X^K$ to itself. Since $K$ acts trivially on $X^K$,
the group $W=N_G(K)/K$ acts on $X^K$. The points of $X^K$ that are fixed by the element $gK$ of $W$ are the points of $X^{\langle
K,g\rangle}$. So {prf:ref}`thm-orbit-counting`(1) says that the sum of the numbers $|X^{\langle K,g\rangle}|$ over all $gK\in W$ is $|W|$
times the number of the orbits of $W$ in $X^K$.

(2)$\Rightarrow$(1). Let $K_1,\dots,K_r$ be representatives of the conjugacy classes of subgroups of $G$ with $|K_1|\geq\dots\geq|K_r|$. We
show by induction on $s$ that for $0\leq s\leq r$ there is an element $b_s\in B(G)$ with $m_{K_i}(b_s)=f(K_i)$ for $1\leq i\leq s$. Then
$b_r$ has the property in (1), because both $f$ and the marks are constant on conjugacy classes. For $s=0$ we take $b_0=0$. Let $0\leq s<r$,
let $b_s$ be given, and put $f'(H)=f(H)-m_H(b_s)$ for all subgroups $H$. By (2) for $f$ and by the first part of the proof, $f'$ satisfies
the congruences in (2). Moreover $f'(K_i)=0$ for $i\leq s$. Let $K=K_{s+1}$. If $g\in N_G(K)$ and $g\notin K$, then $\langle K,g\rangle$ has
a larger order than $K$, so it is conjugate to $K_i$ for some $i\leq s$, and $f'(\langle K,g\rangle)=0$. Hence the congruence for $K$ says
that $f'(K)$ is divisible by $[N_G(K):K]$. We put

$$
b_{s+1}=b_s+\frac{f'(K)}{[N_G(K):K]}\,[G/K].
$$

By {prf:ref}`prop-fixed-points-of-g-sets`(4) we have $m_K([G/K])=[N_G(K):K]$, so $m_K(b_{s+1})=m_K(b_s)+f'(K)=f(K)$. For $i\leq s$ the group
$K_i$ is not contained in a conjugate of $K$, because $|K_i|\geq|K|$ and $K_i$ is not conjugate to $K$. So $m_{K_i}([G/K])=0$ by the same
proposition, and $m_{K_i}(b_{s+1})=m_{K_i}(b_s)=f(K_i)$.
:::

If the order of $G$ is a prime number $p$, then the congruence for $K=1$ is $f(1)+(p-1)f(G)\equiv0$ modulo $p$, that is, $f(1)\equiv f(G)$,
and the congruence for $K=G$ holds for every $f$. This agrees with {prf:ref}`ex-tables-of-marks`(1).

For the next theorem let $H^{\mathrm s}$ be the intersection of the terms $H^{(n)}$ of the derived series of a finite group $H$
({prf:ref}`def-solvable-group`). Since $H$ is finite, $H^{\mathrm s}=H^{(n)}$ for all sufficiently large $n$. So $H^{\mathrm s}$ is a
perfect group, it is equal to $H$ if and only if $H$ is perfect, and it is trivial if and only if $H$ is solvable.

:::{prf:theorem} Idempotents of the Burnside ring
:label: thm-idempotents-and-perfect-subgroups

Let $G$ be a finite group. For a subgroup $H$ of $G$ let $H^{\mathrm s}=\bigcap_{n\geq0}H^{(n)}$ be the last term of its derived series.

1. If $e$ is an idempotent of $B(G)$, then $m_H(e)=m_{H^{\mathrm s}}(e)\in\{0,1\}$ for every subgroup $H$ of $G$.
1. Let $S$ be a set of perfect subgroups of $G$ that contains, with a subgroup, all its conjugates. There is exactly one element $e_S\in
   B(G)$ with $m_H(e_S)=1$ if $H^{\mathrm s}\in S$ and $m_H(e_S)=0$ otherwise, for all subgroups $H$ of $G$. The map $S\mapsto e_S$ is a
   bijection from the set of all such sets $S$ onto the set of the idempotents of $B(G)$.
1. The primitive idempotents of $B(G)$, that is, the idempotents that are neither $0$ nor the sum of two nonzero idempotents with product
   $0$, are the elements $e_{(P)}$, where $(P)$ is the conjugacy class of a perfect subgroup $P$ of $G$.
1. The group $G$ is solvable if and only if $0$ and $1$ are the only idempotents of $B(G)$.
:::

:::{prf:proof}
*Step 1.* We have $(gHg^{-1})^{\mathrm s}=gH^{\mathrm s}g^{-1}$ for all $g\in G$ by {prf:ref}`prop-derived-series`(1). We claim that
$K^{\mathrm s}=L^{\mathrm s}$ if $K$ is a normal subgroup of a finite group $L$ and $L/K$ is abelian. By {prf:ref}`prop-derived-series`(1)
we have $K^{(n)}\leq L^{(n)}$ for all $n$, so $K^{\mathrm s}\leq L^{\mathrm s}$. By {prf:ref}`prop-derived-series`(2) we have $L^{\mathrm
s}\leq L'\leq K$. Since $L^{\mathrm s}$ is perfect, it is equal to all terms of its derived series, so $L^{\mathrm s}=(L^{\mathrm
s})^{(n)}\leq K^{(n)}$ for all $n$. Hence $L^{\mathrm s}\leq K^{\mathrm s}$.

*Step 2.* Let $H$ be a subgroup of $G$, let $N$ be a normal subgroup of $H$ such that $[H:N]$ is a prime number $p$, and let $b\in B(G)$.
Then $m_H(b)\equiv m_N(b)$ modulo $p$. As in the proof of {prf:ref}`thm-congruences-for-the-burnside-ring` we may assume that $b=[X]$ for a
finite $G$-set $X$. By {prf:ref}`prop-fixed-points-of-g-sets`(2), applied to $H$ and its subgroup $N$, the group $H/N$ of order $p$ acts on
$X^N$, and the set of its fixed points is $X^H$. So the claim follows from {prf:ref}`lem-p-group-fixed-points`.

(1) Let $e^2=e$. Then $m_H(e)$ is an integer with $m_H(e)^2=m_H(e)$, so it is $0$ or $1$. We prove $m_H(e)=m_{H^{\mathrm s}}(e)$ by
induction on $|H|$. If $H$ is perfect, then $H^{\mathrm s}=H$. Suppose that $H$ is not perfect. Then $H/H'$ is a finite abelian group and
not trivial. By {prf:ref}`prop-composition-series-existence` it has a composition series, and the last factor of this series is a simple
abelian group, whose order is a prime number $p$. So there is a normal subgroup $N$ of $H$ with $[H:N]=p$. By Step 2 the numbers $m_H(e)$
and $m_N(e)$ are congruent modulo $p$. Since both are $0$ or $1$, they are equal. By Step 1 we have $N^{\mathrm s}=H^{\mathrm s}$, and by
induction $m_H(e)=m_N(e)=m_{N^{\mathrm s}}(e)=m_{H^{\mathrm s}}(e)$.

(2) Let $f(H)=1$ if $H^{\mathrm s}\in S$, and $f(H)=0$ otherwise. By Step 1 the function $f$ is constant on conjugacy classes. Let $K$ be a
subgroup of $G$ and let $g\in N_G(K)$. The quotient $\langle K,g\rangle/K$ is cyclic, so $\langle K,g\rangle^{\mathrm s}=K^{\mathrm s}$ by
Step 1, and $f(\langle K,g\rangle)=f(K)$. Hence the sum in {prf:ref}`thm-congruences-for-the-burnside-ring`(2) is $[N_G(K):K]f(K)$, and the
congruence holds. So there is an element $e_S\in B(G)$ with $m_H(e_S)=f(H)$ for all $H$, and it is unique by
{prf:ref}`thm-marks-of-the-burnside-ring`(2). The elements $e_S$ and $e_S^2$ have the same marks, so $e_S$ is idempotent. If $P$ is a
perfect subgroup of $G$, then $P^{\mathrm s}=P$, and $m_P(e_S)=1$ if and only if $P\in S$. So $S$ is determined by $e_S$. Conversely, let
$e$ be an idempotent, and let $S$ be the set of the perfect subgroups $P$ of $G$ with $m_P(e)=1$. By (1) we have $m_H(e)=m_{H^{\mathrm
s}}(e)=m_H(e_S)$ for all $H$, so $e=e_S$ by {prf:ref}`thm-marks-of-the-burnside-ring`(2).

(3) A comparison of the marks gives $e_\varnothing=0$ and $e_Se_{S'}=e_{S\cap S'}$, and $e_S+e_{S'}=e_{S\cup S'}$ if $S\cap S'=\varnothing$.
So by (2) an idempotent $e_S$ is a sum of two nonzero idempotents with product $0$ if and only if $S$ is the disjoint union of two nonempty
sets that are closed under conjugation. Hence $e_S$ is primitive if and only if $S$ is a single conjugacy class.

(4) By (2) the idempotents $0=e_\varnothing$ and $1$ are different, because the trivial subgroup is perfect, and they are the only ones if
and only if the trivial subgroup is the only perfect subgroup of $G$. By {prf:ref}`thm-solvable-extensions`(4) this holds if and only if $G$
is solvable.
:::

(sec-change-of-groups-for-burnside-rings)=
## Restriction, conjugation, and induction

:::{prf:definition} Restriction, conjugation, and induction
:label: def-change-of-groups-for-burnside-rings

Let $G$ be a finite group, and let $H$ be a subgroup of $G$.

1. Let $K\leq H$. The *restriction* $\operatorname{res}^H_KY$ of an $H$-set $Y$ is the set $Y$ with the action of $K$.
1. Let $g\in G$. For an $H$-set $Y$ let ${}^gY$ be the set $Y$ on which $x\in gHg^{-1}$ acts by $(x,y)\mapsto(g^{-1}xg)y$. This is a
   $gHg^{-1}$-set.
1. Let $K\leq H$. For a $K$-set $Z$ let $H\times_KZ$ be the set of the orbits of the action of $K$ on $H\times Z$ that is given by
   $x(h,z)=(hx^{-1},xz)$. We write $[h,z]$ for the orbit of $(h,z)$, so that $[hx,z]=[h,xz]$ for $x\in K$. The group $H$ acts on
   $H\times_KZ$ by $a[h,z]=[ah,z]$. The $H$-set $H\times_KZ$ is *induced* by $Z$.

If the given set is finite, then so are these sets, and the three constructions respect isomorphisms and disjoint unions. So by
{prf:ref}`thm-universal-property-of-the-group-completion` they give homomorphisms of groups

$$
\begin{aligned}
\operatorname{res}^H_K&\colon B(H)\to B(K),\\
c_g&\colon B(H)\to B(gHg^{-1}),\\
\operatorname{ind}_K^H&\colon B(K)\to B(H).
\end{aligned}
$$

Finally, let $H$ and $K$ be subgroups of $G$, let $f\colon G/K\to G/H$ be a $G$-map, and let $f(K)=gH$. Then $K\leq gHg^{-1}$ by
{prf:ref}`prop-fixed-points-of-g-sets`(1) and (3), and we put

$$
f^*=\operatorname{res}^{gHg^{-1}}_K\circ c_g\colon B(H)\longrightarrow B(K).
$$

The homomorphism $f^*$ does not depend on the choice of $g$ in its coset. Indeed, if $h\in H$, then $y\mapsto h^{-1}y$ is an isomorphism
from ${}^gY$ to ${}^{gh}Y$, because $x\in gHg^{-1}$ maps $h^{-1}y$ in ${}^{gh}Y$ to $(h^{-1}g^{-1}xgh)h^{-1}y=h^{-1}(g^{-1}xg)y$.

For a commutative ring $k$ we use the same symbols for the $k$-linear extensions of these homomorphisms to $B(H;k)$ and $B(K;k)$.
:::

If $K\leq H$ and $f\colon G/K\to G/H$ is the map $aK\mapsto aH$, then we can take $g=1$, and $f^*=\operatorname{res}^H_K$. If $K=gHg^{-1}$
and $f(aK)=agH$, then $f^*=c_g$.

:::{prf:proposition} Change of groups and marks
:label: prop-marks-and-change-of-groups

Let $G$ be a finite group, let $H$ be a subgroup of $G$, let $k$ be a commutative ring, and let $b\in B(H;k)$.

1. Let $Y$ be an $H$-set, let $y\in Y$, and let $g\in G$. The stabiliser of $y$ is $K\cap H_y$ in $\operatorname{res}^H_KY$ for $K\leq H$,
   and it is $gH_yg^{-1}$ in ${}^gY$. Let $K\leq H$, and let $Z$ be a $K$-set. The stabiliser of $[h,z]$ in $H\times_KZ$ is $hK_zh^{-1}$. In
   particular $c_g([H/L])=[gHg^{-1}/gLg^{-1}]$ for $L\leq H$, and $\operatorname{ind}_K^H([K/L])=[H/L]$ for $L\leq K$.
1. We have

   $$
   \begin{aligned}
   m_J(\operatorname{res}^H_Kb)&=m_J(b)&&\text{for }J\leq K\leq H,\\
   m_J(c_gb)&=m_{g^{-1}Jg}(b)&&\text{for }g\in G\text{ and }J\leq gHg^{-1}.
   \end{aligned}
   $$

   If $f\colon G/K\to G/H$ is a $G$-map and $f(K)=gH$, then $m_J(f^*b)=m_{g^{-1}Jg}(b)$ for all $J\leq K$.
1. Let $K\leq H$, let $a\in B(K;k)$, and let $J\leq H$. Then

   $$
   m_J(\operatorname{ind}_K^Ha)=\sum_{hK}m_{h^{-1}Jh}(a),
   $$

   where the sum is over the cosets $hK\in H/K$ with $h^{-1}Jh\leq K$.
1. The maps $\operatorname{res}^H_K$, $c_g$, and $f^*$ are homomorphisms of $k$-algebras. If $f'\colon G/K'\to G/K$ and $f\colon G/K\to G/H$
   are $G$-maps, then $(f\circ f')^*=f'^*\circ f^*$. For the identity of $G/H$ the map $f^*$ is the identity.
1. (Frobenius reciprocity) If $K\leq H$ and $a\in B(K;k)$, then
   $b\cdot\operatorname{ind}_K^H(a)=\operatorname{ind}_K^H(\operatorname{res}^H_K(b)\,a)$.
:::

:::{prf:proof}
All maps in (2), (3), and (4) are $k$-linear, and the two sides of (5) are bilinear in $b$ and $a$. The $k$-modules $B(H;k)$ and $B(K;k)$
are generated by the classes of finite sets, by {prf:ref}`thm-universal-property-of-the-group-completion`(1). So we may assume that $b=[Y]$
and $a=[Z]$ for a finite $H$-set $Y$ and a finite $K$-set $Z$.

(1) The first assertion is clear. An element $x\in gHg^{-1}$ fixes $y$ in ${}^gY$ if and only if $g^{-1}xg\in H_y$. An element $x\in H$
fixes $[h,z]$ if and only if $(xh,z)=(hu^{-1},uz)$ for some $u\in K$, that is, if and only if $x=hu^{-1}h^{-1}$ with $u\in K_z$. This is the
stabiliser $hK_zh^{-1}$. The set ${}^g(H/L)$ is transitive, and the stabiliser of the point $L$ in it is $gLg^{-1}$. If $z\in K/L$, then
every point of $H\times_K(K/L)$ has the form $[h,uL]=[hu,L]$. So this $H$-set is transitive, and the stabiliser of $[1,L]$ is $L$. Now
{prf:ref}`prop-transitive-actions-cosets`(2) gives the two formulas.

(2) By (1) a point $y$ is fixed by $J$ in $\operatorname{res}^H_KY$ if and only if it is so in $Y$, and it is fixed by $J$ in ${}^gY$ if and
only if $J\leq gH_yg^{-1}$, that is, if and only if $y\in Y^{g^{-1}Jg}$. The formula for $f^*$ follows from the other two.

(3) The map $q\colon H\times_KZ\to H/K$, $q([h,z])=hK$, is a well-defined $H$-map. So it maps points that are fixed by $J$ to cosets $hK$
that are fixed by $J$, which means that $h^{-1}Jh\leq K$. Let $h\in H$ be such that $h^{-1}Jh\leq K$. Every point of $q^{-1}(hK)$ has the
form $[h,z]$ with a unique $z\in Z$, because $[hx,z]=[h,xz]$ for $x\in K$, and because $(h,z')=(hx^{-1},xz)$ implies $x=1$. By (1) the point
$[h,z]$ is fixed by $J$ if and only if $J\leq hK_zh^{-1}$, that is, if and only if $z\in Z^{h^{-1}Jh}$. So the fibre over $hK$ contains
$|Z^{h^{-1}Jh}|$ points that are fixed by $J$. The sum over $hK$ is the formula.

(4) Restriction and conjugation respect products of sets and sets with one point, so they give homomorphisms of rings, and so does their
composite $f^*$. For the identity we can take $g=1$. Let $f'(K')=g'K$ and $f(K)=gH$. Then $f(f'(K'))=g'gH$. By the definition, $f'^*f^*[Y]$
is the class of ${}^{g'}({}^gY)$, restricted to $K'$, and an element $x\in K'$ acts on it by $y\mapsto(g^{-1}g'^{-1}xg'g)y$. This is the
restriction of ${}^{g'g}Y$ to $K'$, whose class is $(f\circ f')^*[Y]$.

(5) We define $\varphi\colon H\times_K(\operatorname{res}^H_KY\times Z)\to Y\times(H\times_KZ)$ by $\varphi([h,(y,z)])=(hy,[h,z])$. This is
well defined, since for $x\in K$ the element $[hx^{-1},(xy,xz)]$ is mapped to $(hy,[hx^{-1},xz])=(hy,[h,z])$, and it is an $H$-map. The map
$(y,[h,z])\mapsto[h,(h^{-1}y,z)]$ is well defined, since $(y,[hx^{-1},xz])$ is mapped to $[hx^{-1},(xh^{-1}y,xz)]=[h,(h^{-1}y,z)]$, and it
is inverse to $\varphi$.
:::

The next proposition describes the same operations in terms of the group $G$ alone. A *$G$-set over $G/H$* is a $G$-set $U$ with a $G$-map
$p\colon U\to G/H$. These pairs are the objects of the slice category over $G/H$ of the category of finite $G$-sets
({prf:ref}`def-slice-category`) if $U$ is finite. The *fibre* of $p$ is the $H$-set $p^{-1}(H)$, the preimage of the point $H$ of $G/H$.

:::{prf:proposition} Sets over an orbit
:label: prop-g-sets-over-an-orbit

Let $G$ be a finite group, and let $H$ and $K$ be subgroups of $G$.

1. The functor $(U,p)\mapsto p^{-1}(H)$ from the category of finite $G$-sets over $G/H$ to the category of finite $H$-sets is an
   equivalence. The functor that maps an $H$-set $Y$ to $G\times_HY$ with the map $[g,y]\mapsto gH$ is a quasi-inverse.
1. Under this equivalence disjoint unions correspond to disjoint unions, and the fibre product $U\times_{G/H}U'=\{(u,u')\in U\times U':
   p(u)=p'(u')\}$ of $(U,p)$ and $(U',p')$ corresponds to the product of the $H$-sets $p^{-1}(H)$ and $p'^{-1}(H)$.
1. Let $f\colon G/K\to G/H$ be a $G$-map, let $f(K)=gH$, let $(U,p)$ be a finite $G$-set over $G/H$, and let $Y=p^{-1}(H)$. Let
   $P=\{(aK,u)\in G/K\times U:f(aK)=p(u)\}$, with the projection to $G/K$. The fibre of $P$ over $K$ is isomorphic to the $K$-set
   $\operatorname{res}^{gHg^{-1}}_K({}^gY)$, whose class in $B(K)$ is $f^*[Y]$.
1. Let $K\leq H$, let $q\colon G/K\to G/H$ be the $G$-map with $q(K)=H$, let $(U,p)$ be a finite $G$-set over $G/K$, and let $Z=p^{-1}(K)$.
   The fibre of $(U,q\circ p)$ is isomorphic to $H\times_KZ$, whose class in $B(H)$ is $\operatorname{ind}_K^H[Z]$.
:::

:::{prf:proof}
(1) Since $p$ is a $G$-map and $H$ fixes the point $H$ of $G/H$, the set $p^{-1}(H)$ is an $H$-set, and a $G$-map over $G/H$ restricts to an
$H$-map of the fibres. The map $[g,y]\mapsto gH$ is a well-defined $G$-map on $G\times_HY$, and an $H$-map $\psi\colon Y\to Y'$ gives the
$G$-map $[g,y]\mapsto[g,\psi(y)]$ over $G/H$. So we have two functors. The fibre of $G\times_HY$ consists of the points $[h,y]=[1,hy]$ with
$h\in H$, and $y\mapsto[1,y]$ is an isomorphism from $Y$ onto it: it is injective because $(1,y')=(h^{-1},hy)$ implies $h=1$, and
$h[1,y]=[h,y]=[1,hy]$. For a $G$-set $(U,p)$ over $G/H$ with the fibre $Y$ we consider the map $G\times_HY\to U$, $[g,u]\mapsto gu$. It is
well defined, and it is a $G$-map over $G/H$, since $p(gu)=gp(u)=gH$. It is surjective, since $p(v)=gH$ implies $g^{-1}v\in Y$ and
$v=g(g^{-1}v)$. It is injective: if $gu=g'u'$ with $u,u'\in Y$, then $gH=g'H$ by an application of $p$, so $h=g'^{-1}g$ lies in $H$, and
$u'=hu$ and $g'=gh^{-1}$, so $[g',u']=[gh^{-1},hu]=[g,u]$. Both isomorphisms are natural.

(2) The fibre of a disjoint union is the disjoint union of the fibres, and the fibre of $U\times_{G/H}U'$, which consists of the pairs with
$p(u)=p'(u')=H$, is the product of the fibres.

(3) The fibre of $P$ over $K$ consists of the pairs $(K,u)$ with $p(u)=gH$. Since $p(gy)=gp(y)$, the map $y\mapsto(K,gy)$ is a bijection
from $Y$ onto this fibre. An element $x\in K$ acts on ${}^gY$ by $y\mapsto(g^{-1}xg)y$, and $(K,g(g^{-1}xg)y)=(K,xgy)=x(K,gy)$. So the
bijection is a $K$-map.

(4) By (1) we may assume that $U=G\times_KZ$. The fibre of $q\circ p$ over $H$ consists of the points $[h,z]$ with $h\in H$. Two such points
$[h,z]$ and $[h',z']$ are equal in $G\times_KZ$ if and only if they are equal in $H\times_KZ$, because in both cases the condition is that
$(h',z')=(hx^{-1},xz)$ for some $x\in K$.
:::

(sec-incomplete-burnside-rings)=
## Incomplete Burnside rings

:::{prf:definition} Incomplete Burnside ring
:label: def-incomplete-burnside-ring

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $H$ be a subgroup of $G$. We put

$$
T_H=\{L\leq H:L\leq_{\mathcal O}H\}.
$$

An $H$-set $Y$ is *admissible* for $\mathcal O$ if $H_y\in T_H$ for all $y\in Y$. The *incomplete Burnside ring* $B_{\mathcal O}(H)$ is the
subgroup of $B(H)$ that is generated by the classes of the admissible finite $H$-sets. For a commutative ring $k$ we put $B_{\mathcal
O}(H;k)=k\otimes_{\mathbb Z}B_{\mathcal O}(H)$.
:::

If $L\in T_H$ and $h\in H$, then $hLh^{-1}\in T_H$, because $hHh^{-1}=H$. So $T_H$ is a union of conjugacy classes of subgroups of $H$. It
contains $H$.

:::{prf:proposition} Admissible sets
:label: prop-admissible-sets-and-the-incomplete-burnside-ring

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, let $H$ be a subgroup of $G$, and let $k$ be a commutative ring.

1. Disjoint unions, products, and $H$-invariant subsets of admissible $H$-sets are admissible. For $L\leq H$ the $H$-set $H/L$ is admissible
   if and only if $L\in T_H$.
1. The group $B_{\mathcal O}(H)$ is a subring of $B(H)$. The classes $[H/L]$, where $L$ runs through representatives of the conjugacy
   classes of $H$ in $T_H$, form a basis of it. The canonical map $B_{\mathcal O}(H;k)\to B(H;k)$ is an injective homomorphism of
   $k$-algebras. We regard $B_{\mathcal O}(H;k)$ as a subalgebra of $B(H;k)$.
1. If $f\colon G/K\to G/H$ is a $G$-map, then $f^*$ maps $B_{\mathcal O}(H;k)$ into $B_{\mathcal O}(K;k)$. In particular this holds for
   $\operatorname{res}^H_K$ with $K\leq H$, and $c_g$ maps $B_{\mathcal O}(H;k)$ onto $B_{\mathcal O}(gHg^{-1};k)$ for $g\in G$.
1. If $K\leq_{\mathcal O}H$, then $\operatorname{ind}_K^H$ maps $B_{\mathcal O}(K;k)$ into $B_{\mathcal O}(H;k)$.
1. Let $p\colon U\to G/H$ be a $G$-map. The $H$-set $p^{-1}(H)$ is admissible if and only if $G_u\leq_{\mathcal O}G_{p(u)}$ for all $u\in
   U$.
1. If $\mathcal O$ is the complete transfer system, then $B_{\mathcal O}(H)=B(H)$. If $\mathcal O$ is the trivial one, then $B_{\mathcal
   O}(H)=\mathbb Z\cdot[H/H]$ is isomorphic to $\mathbb Z$.
:::

:::{prf:proof}
(1) For disjoint unions and invariant subsets this is clear. Let $Y$ and $Y'$ be admissible, and let $(y,y')\in Y\times Y'$. The stabiliser
of this point is $H_y\cap H_{y'}$. From $H_y\leq_{\mathcal O}H$ we get $H_y\cap H_{y'}\leq_{\mathcal O}H_{y'}$ by restriction to $H_{y'}$
({prf:ref}`def-transfer-system-on-a-lattice`(2)), and with $H_{y'}\leq_{\mathcal O}H$ and the transitivity we get $H_y\cap
H_{y'}\leq_{\mathcal O}H$. The stabilisers of the points of $H/L$ are the groups $hLh^{-1}$ by {prf:ref}`prop-transitive-actions-cosets`(1),
and one of them lies in $T_H$ if and only if all of them do.

(2) By (1) the set of the classes of admissible finite $H$-sets is closed under products, and it contains the unit $[H/H]$. So $B_{\mathcal
O}(H)$ is a subring. An admissible finite $H$-set is a disjoint union of orbits $H/L$ with $L\in T_H$. So the classes $[H/L]$ with $L\in
T_H$ generate $B_{\mathcal O}(H)$, and those for representatives of the conjugacy classes are part of the basis of $B(H)$ in
{prf:ref}`prop-basis-of-the-burnside-ring`(2). By {prf:ref}`prop-extension-of-scalars` the canonical map in (2) maps a basis of the
$k$-module $B_{\mathcal O}(H;k)$ to a part of a basis of $B(H;k)$. So it is injective, and it respects products.

(3) Let $f(K)=gH$, so that $K\leq gHg^{-1}$, and let $Y$ be an admissible $H$-set. By {prf:ref}`prop-marks-and-change-of-groups`(1) the
stabiliser of a point $y$ in the $K$-set $\operatorname{res}^{gHg^{-1}}_K({}^gY)$ is $K\cap gH_yg^{-1}$. From $H_y\leq_{\mathcal O}H$ we get
$gH_yg^{-1}\leq_{\mathcal O}gHg^{-1}$, and the restriction to $K$ gives $K\cap gH_yg^{-1}\leq_{\mathcal O}K$. So this $K$-set is admissible.
The assertion on $c_g$ follows, with the inverse map $c_{g^{-1}}$.

(4) Let $Z$ be an admissible $K$-set. The stabiliser of $[h,z]$ in $H\times_KZ$ is $hK_zh^{-1}$ by
{prf:ref}`prop-marks-and-change-of-groups`(1). From $K_z\leq_{\mathcal O}K\leq_{\mathcal O}H$ we get $K_z\leq_{\mathcal O}H$, and a
conjugation with $h$ gives $hK_zh^{-1}\leq_{\mathcal O}H$.

(5) If $u\in p^{-1}(H)$, then $G_u\leq G_{p(u)}=H$, so $G_u=H_u$. So the condition for $u\in p^{-1}(H)$ says that $H_u\leq_{\mathcal O}H$.
Every element of $U$ has the form $gu$ with $g\in G$ and $u\in p^{-1}(H)$, and $G_{gu}=gG_ug^{-1}$ and $G_{p(gu)}=gG_{p(u)}g^{-1}$. Since
$\mathcal O$ is invariant under conjugation, the condition for $gu$ is equivalent to that for $u$.

(6) For the complete transfer system $T_H$ consists of all subgroups of $H$, and for the trivial one $T_H=\{H\}$. So the assertion follows
from (2) and {prf:ref}`prop-basis-of-the-burnside-ring`(2).
:::

By {prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(5) and {prf:ref}`prop-g-sets-over-an-orbit`(1) the admissible finite
$H$-sets correspond to the finite $G$-sets $(U,p)$ over $G/H$ for which the stabiliser of every point $u$ is admissible in the stabiliser of
$p(u)$.

:::{prf:theorem} Embedding of the incomplete Burnside ring by marks
:label: thm-marks-of-the-incomplete-burnside-ring

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $H$ be a subgroup of $G$. Let $T_H=\{L\leq H:L\leq_{\mathcal
O}H\}$, and let $T_H/H$ be the set of the conjugacy classes of $H$ in $T_H$.

1. The homomorphism of rings

   $$
   B_{\mathcal O}(H)\longrightarrow\prod_{(L)\in T_H/H}\mathbb Z,\qquad b\mapsto(m_L(b))_{(L)},
   $$

   is injective, and its cokernel is a finite group of order $\prod_{(L)\in T_H/H}[N_H(L):L]$.
1. Let $k$ be a commutative ring. The homomorphism of $k$-algebras

   $$
   B_{\mathcal O}(H;k)\longrightarrow\prod_{(L)\in T_H/H}k,\qquad b\mapsto(m_L(b))_{(L)},
   $$

   is an isomorphism if and only if the numbers $[N_H(L):L]$ with $L\in T_H$ are invertible in $k$. This holds if $|H|$ is invertible in
   $k$.
:::

:::{prf:proof}
The set $T_H$ contains, with a subgroup of $H$, all its conjugates in $H$. So we can apply {prf:ref}`lem-triangularity-of-the-marks` to the
group $H$ and the set $T_H$. Let $K_1,\dots,K_r$ be the representatives in this lemma. By
{prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(2) the classes $[H/K_j]$ form a basis of $B_{\mathcal O}(H)$, and their
images in $B_{\mathcal O}(H;k)$ form a basis of this $k$-module by {prf:ref}`prop-extension-of-scalars`. With respect to these bases and the
standard bases of the products the two maps have the matrix $(a_{ij})$ of the lemma, because $m_{K_i}([H/K_j])=|(H/K_j)^{K_i}|$. So (1) and
the first assertion of (2) follow from {prf:ref}`lem-triangularity-of-the-marks`(2) and (3). The numbers $[N_H(L):L]$ divide $|H|$ by
{prf:ref}`thm-lagrange`, and a divisor of an integer that is invertible in $k$ is invertible in $k$.
:::

For the subgroups $J$ of $H$ that are not admissible in $H$, the marks on $B_{\mathcal O}(H;k)$ give nothing more. They are determined by
the least admissible subgroup $c_H(J)$ of $H$ that contains $J$ ({prf:ref}`def-least-admissible-element`).

:::{prf:proposition} Least admissible subgroups and marks
:label: prop-marks-and-least-admissible-subgroups

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $J$ and $J'$ be subgroups of a subgroup $H$ of $G$.

1. If $Y$ is an admissible $H$-set, then $Y^J=Y^{c_H(J)}$.
1. For every commutative ring $k$ and every $b\in B_{\mathcal O}(H;k)$ we have $m_J(b)=m_{c_H(J)}(b)$.
1. We have $m_J(b)=m_{J'}(b)$ for all $b\in B_{\mathcal O}(H)$ if and only if $c_H(J)$ and $c_H(J')$ are conjugate in $H$.
:::

:::{prf:proof}
(1) Let $y\in Y$. The stabiliser $H_y$ is admissible in $H$. By {prf:ref}`prop-least-admissible-element`(2) the group $c_H(J)$ is the least
admissible subgroup of $H$ that contains $J$. So $J\leq H_y$ if and only if $c_H(J)\leq H_y$.

(2) By (1) this holds for the classes of admissible finite $H$-sets, and these generate the $k$-module $B_{\mathcal O}(H;k)$.

(3) Let $C=c_H(J)$ and $C'=c_H(J')$. These groups lie in $T_H$. By (2) the condition is that $m_C$ and $m_{C'}$ agree on $B_{\mathcal
O}(H)$. This holds if $C$ and $C'$ are conjugate in $H$. If they are not conjugate, then they give two different factors of the product in
{prf:ref}`thm-marks-of-the-incomplete-burnside-ring`(1). Since the cokernel there is finite, there are an integer $n\geq1$ and an element
$b\in B_{\mathcal O}(H)$ with $m_C(b)=n$ and $m_{C'}(b)=0$.
:::

:::{prf:example} The transfer system of a normal subgroup
:label: ex-incomplete-burnside-ring-of-a-normal-subgroup

Let $N$ be a normal subgroup of a finite group $G$, and let $\mathcal O$ be the transfer system in
{prf:ref}`ex-transfer-system-of-a-normal-subgroup`, for which $J\leq_{\mathcal O}H$ if and only if $H\cap N\leq J\leq H$. Let $H$ be a
subgroup of $G$, and let $M=H\cap N$. An $H$-set is admissible if and only if $M$ acts trivially on it. So the admissible finite $H$-sets
are the finite $H/M$-sets, and there is an isomorphism of rings

$$
B(H/M)\longrightarrow B_{\mathcal O}(H),\qquad[(H/M)/(L/M)]\mapsto[H/L]\qquad(M\leq L\leq H).
$$

For a subgroup $J$ of $H$ we have $c_H(J)=JM$, and $m_J=m_{JM}$ on $B_{\mathcal O}(H)$.
:::

:::{prf:proof}
An $H$-set $Y$ is admissible if and only if $M\leq H_y$ for all $y\in Y$, which means that $M$ acts trivially. Since $M$ is normal in $H$,
such an $H$-set is the same as an $H/M$-set, and this identification respects isomorphisms, disjoint unions, and products. The $H/M$-set
$(H/M)/(L/M)$ corresponds to the $H$-set $H/L$. So we get a homomorphism of rings, and it maps the basis of $B(H/M)$ in
{prf:ref}`prop-basis-of-the-burnside-ring`(2) bijectively onto the basis of $B_{\mathcal O}(H)$ in
{prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(2), since two subgroups $L$ and $L'$ of $H$ that contain $M$ are conjugate
in $H$ if and only if $L/M$ and $L'/M$ are conjugate in $H/M$. The formula for $c_H(J)$ is part of
{prf:ref}`ex-transfer-system-of-a-normal-subgroup`, and the last assertion is {prf:ref}`prop-marks-and-least-admissible-subgroups`(2).
:::

(sec-formulas-for-burnside-idempotents)=
## Formulas for the idempotents

Let $T_H$ be ordered by inclusion. If $L$ and $K$ are elements of $T_H$ with $L\leq K$, then $L\leq_{\mathcal O}K$ by restriction of
$L\leq_{\mathcal O}H$ to $K$. So on $T_H$ the inclusion is the same as the relation $\leq_{\mathcal O}$. For $K\in T_H$ it follows, with the
transitivity, that

$$
T_K=\{L\in T_H:L\leq K\}.
$$ (eq-admissible-subgroups-below)

:::{prf:theorem} Idempotents of the incomplete Burnside ring
:label: thm-idempotents-of-the-incomplete-burnside-ring

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, let $H$ be a subgroup of $G$, and let $k$ be a commutative ring in
which $|H|$ is invertible. Let $\mu$ be the Möbius function of the set $T_H=\{L\leq H:L\leq_{\mathcal O}H\}$, ordered by inclusion, and let
$T_H/H$ be the set of the conjugacy classes of $H$ in $T_H$. For $K\in T_H$ let

$$
e_K^H=\frac{1}{|N_H(K)|}\sum_{\substack{L\in T_H\\L\leq K}}|L|\,\mu(L,K)\,[H/L]\ \in\ B_{\mathcal O}(H;k).
$$

1. For $J\leq H$ we have $m_J(e_K^H)=1$ if $c_H(J)$ is conjugate to $K$ in $H$, and $m_J(e_K^H)=0$ otherwise. The element $e_K^H$ depends
   only on the conjugacy class of $K$ in $H$.
1. Let $K$ run through representatives of the conjugacy classes of $H$ in $T_H$. The elements $e_K^H$ are idempotents, the product of two
   different ones is $0$, and their sum is $1$. They form a basis of the $k$-module $B_{\mathcal O}(H;k)$, and for every $b\in B_{\mathcal
   O}(H;k)$ we have

   $$
     b\,e_K^H=m_K(b)\,e_K^H\qquad\text{and}\qquad b=\sum_{(K)\in T_H/H}m_K(b)\,e_K^H.
   $$
1. If $k$ is a field, then the elements $e_K^H$ in (2) are exactly the primitive idempotents of $B_{\mathcal O}(H;k)$, that is, the
   idempotents that are neither $0$ nor the sum of two nonzero idempotents with product $0$.
1. For $K\in T_H$ we have $e_K^H=[N_H(K):K]^{-1}\operatorname{ind}_K^H(e_K^K)$.
:::

:::{prf:proof}
The numbers $|K|$, $|N_H(K)|$, and $[N_H(K):K]$ divide $|H|$ by {prf:ref}`thm-lagrange`, so they are invertible in $k$.

(1) Let $L\in T_H$. By {prf:ref}`prop-fixed-points-of-g-sets`(3) for the group $H$, the integer $|L|\,m_J([H/L])$ is the number of the
elements $h\in H$ with $h^{-1}Jh\leq L$. By {prf:ref}`prop-least-admissible-element`(2) and {prf:ref}`lem-least-admissible-element`(5) this
condition is equivalent to $h^{-1}c_H(J)h=c_H(h^{-1}Jh)\leq L$. Hence

$$
|N_H(K)|\,m_J(e_K^H)=\sum_{h\in H}\ \sum_{\substack{L\in T_H\\h^{-1}c_H(J)h\leq L\leq K}}\mu(L,K).
$$

The group $h^{-1}c_H(J)h$ is an element of $T_H$. By {prf:ref}`thm-order-moebius-function` the inner sum is $1$ if $h^{-1}c_H(J)h=K$. It is
$0$ if $h^{-1}c_H(J)h$ is a proper subgroup of $K$, and it is empty if $h^{-1}c_H(J)h\not\leq K$. So the right side is the number of the
elements $h\in H$ with $h^{-1}c_H(J)h=K$. If there is such an element $h_0$, then these elements form the coset $h_0N_H(K)$, and their
number is $|N_H(K)|$. This proves the formula for the marks. By {prf:ref}`thm-marks-of-the-incomplete-burnside-ring`(2) an element of
$B_{\mathcal O}(H;k)$ is determined by its marks. So $e_K^H$ depends only on the conjugacy class of $K$.

(2) For $J\in T_H$ we have $c_H(J)=J$ by {prf:ref}`prop-least-admissible-element`(2). So by (1) the isomorphism in
{prf:ref}`thm-marks-of-the-incomplete-burnside-ring`(2) maps $e_K^H$ to the element of the product whose component at $(K)$ is $1$ and whose
other components are $0$. In the product these elements have all the stated properties.

(3) An idempotent of a product of copies of the field $k$ has the components $0$ and $1$. So by (2) every idempotent of $B_{\mathcal
O}(H;k)$ is the sum of the elements $e_K^H$ with $(K)$ in a subset of $T_H/H$. Products of idempotents correspond to intersections of these
subsets. So the primitive idempotents correspond to the subsets with one element.

(4) By {eq}`eq-admissible-subgroups-below` the set $T_K$ consists of the elements $L$ of $T_H$ with $L\leq K$. The Möbius function of $T_K$
is the restriction of $\mu$, because by {prf:ref}`def-order-moebius-function` the number $\mu(L,L')$ depends only on the interval from $L$
to $L'$. So $e_K^K=|K|^{-1}\sum_{L\in T_K}|L|\,\mu(L,K)[K/L]$. Since $\operatorname{ind}_K^H[K/L]=[H/L]$ by
{prf:ref}`prop-marks-and-change-of-groups`(1), the assertion follows from $[N_H(K):K]\,|K|=|N_H(K)|$.
:::

If $\mathcal O$ is the complete transfer system, then $T_H$ is the set of all subgroups of $H$, and $c_H(J)=J$. Then the theorem gives the
idempotents of the ordinary Burnside ring $B(H;k)$. The denominators cannot be avoided in general. If $H\neq1$, then $H$ has at least two
conjugacy classes of subgroups, so these idempotents of $B(H;\mathbb Q)$ are different from $0$ and $1$. If $H$ is also solvable, then none
of them lies in $B(H)$ by {prf:ref}`thm-idempotents-and-perfect-subgroups`(4).

The idempotent for $K=H$ is the most important one for the study of Mackey functors. We write $e_H=e_H^H$, and we call $e_H$ the *top
idempotent* of $B_{\mathcal O}(H;k)$.

:::{prf:proposition} The top idempotent
:label: prop-top-idempotent

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, let $H$ be a subgroup of $G$, and let $k$ be a commutative ring in
which $|H|$ is invertible. Let $\mu$ be the Möbius function of the set $T_H=\{L\leq H:L\leq_{\mathcal O}H\}$, ordered by inclusion, and let
$e_H=e_H^H\in B_{\mathcal O}(H;k)$ be the top idempotent, that is, the element of {prf:ref}`thm-idempotents-of-the-incomplete-burnside-ring`
for $K=H$.

1. The element $e_H$ is idempotent, and it is the only element of $B_{\mathcal O}(H;k)$ such that, for all $J\leq H$,

   $$
   m_J(e_H)=\begin{cases}1&\text{if }c_H(J)=H,\\0&\text{if }c_H(J)\neq H.\end{cases}
   $$

   The condition $c_H(J)=H$ says that $J\preceq_{\mathcal O}H$ in the left class of $\mathcal O$.
1. We have

   $$
   e_H=\sum_{L\in T_H}\frac{|L|}{|H|}\,\mu(L,H)\,[H/L].
   $$

   In the basis of $B_{\mathcal O}(H;k)$ that consists of the classes $[H/L]$ for representatives $L$ of the conjugacy classes of $H$ in
   $T_H$ the coefficient of $[H/H]$ in $e_H$ is $1$. So $1-e_H$ is a linear combination of classes $[H/L]$ with $L\in T_H$ and $L\neq H$.
1. We have $b\,e_H=m_H(b)\,e_H$ for all $b\in B_{\mathcal O}(H;k)$.
1. Let $f\colon G/K\to G/H$ be a $G$-map, let $f(K)=gH$, and let $H'=gHg^{-1}$. Then $K\leq H'$, and

   $$
   f^*(e_H)\,e_K=\begin{cases}e_K&\text{if }c_{H'}(K)=H',\\0&\text{if }c_{H'}(K)\neq H'.\end{cases}
   $$

   If $f$ is bijective, then $f^*(e_H)=e_K$. If $K\leq_{\mathcal O}H'$ and $f$ is not bijective, then $f^*(e_H)=0$.
1. If $K\leq_{\mathcal O}H$ and $K\neq H$, then $e_H\cdot\operatorname{ind}_K^H(a)=0$ for all $a\in B_{\mathcal O}(K;k)$.
:::

:::{prf:proof}
(1) The subgroup $H$ is conjugate in $H$ only to itself. So the formula and the idempotence are the case $K=H$ of
{prf:ref}`thm-idempotents-of-the-incomplete-burnside-ring`(1) and (2), and the uniqueness follows from
{prf:ref}`thm-marks-of-the-incomplete-burnside-ring`(2). The last assertion is the definition of the left class in
{prf:ref}`prop-left-class-of-a-transfer-system`.

(2) Since $N_H(H)=H$, the formula is the definition of $e_H^H$. The class $[H/L]$ is equal to $[H/H]$ only for $L=H$, and the term for $L=H$
is $\mu(H,H)[H/H]=[H/H]$. Since $1=[H/H]$, the last assertion follows.

(3) This is the case $K=H$ of {prf:ref}`thm-idempotents-of-the-incomplete-burnside-ring`(2).

(4) By {prf:ref}`def-change-of-groups-for-burnside-rings` we have $K\leq H'$, so $|K|$ divides $|H|$ by {prf:ref}`thm-lagrange`, and $e_K$
is defined. For $J\leq K$ we have $m_J(f^*(e_H))=m_{g^{-1}Jg}(e_H)$ by {prf:ref}`prop-marks-and-change-of-groups`(2). By (1) this is $1$ if
$c_H(g^{-1}Jg)=H$, and $0$ otherwise. By {prf:ref}`lem-least-admissible-element`(5) we have $g\,c_H(g^{-1}Jg)\,g^{-1}=c_{H'}(J)$. So

$$
m_J(f^*(e_H))=\begin{cases}1&\text{if }c_{H'}(J)=H',\\0&\text{if }c_{H'}(J)\neq H',\end{cases}\qquad(J\leq K).
$$ (eq-marks-of-the-pulled-back-idempotent)

The element $f^*(e_H)$ lies in $B_{\mathcal O}(K;k)$ by {prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(3). So
$f^*(e_H)e_K=m_K(f^*(e_H))e_K$ by (3) for the group $K$, and {eq}`eq-marks-of-the-pulled-back-idempotent` for $J=K$ gives the first
assertion.

A $G$-map $G/K\to G/H$ is surjective. So $f$ is bijective if and only if $|K|=|H|$, that is, if and only if $K=H'$. In this case the marks
in {eq}`eq-marks-of-the-pulled-back-idempotent` are those of $e_K$, and $f^*(e_H)=e_K$ by (1). Suppose that $K\leq_{\mathcal O}H'$ and
$K\neq H'$. For $J\leq K$ the group $K$ is an admissible subgroup of $H'$ that contains $J$, so $c_{H'}(J)\leq K$ by
{prf:ref}`prop-least-admissible-element`(2), and $c_{H'}(J)\neq H'$. So all marks of $f^*(e_H)$ are $0$, and $f^*(e_H)=0$ by
{prf:ref}`thm-marks-of-the-incomplete-burnside-ring`(2) for the group $K$.

(5) The element $\operatorname{ind}_K^H(a)$ lies in $B_{\mathcal O}(H;k)$ by
{prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(4). No conjugate of $H$ in $H$ is contained in $K$. So the sum in
{prf:ref}`prop-marks-and-change-of-groups`(3) is empty for $J=H$, and $m_H(\operatorname{ind}_K^H(a))=0$. Now (3) gives the assertion.
:::

:::{prf:example} Two top idempotents of the symmetric group on three letters
:label: ex-top-idempotents

Let $G$ be the symmetric group on three letters, let $C_2$ and $C_3$ be subgroups of order $2$ and $3$, and let $k$ be a commutative ring in
which $6$ is invertible.

1. For the complete transfer system

   $$
   e_G=[G/G]-[G/C_2]-\tfrac12[G/C_3]+\tfrac12[G/1].
   $$
1. For the transfer system in {prf:ref}`ex-incomplete-burnside-ring-of-a-normal-subgroup` with $N=C_3$ we have

   $$
   e_G=[G/G]-\tfrac12[G/C_3].
   $$

   Here $m_J(e_G)=1$ if $J=G$ or $J$ has order $2$, and $m_J(e_G)=0$ for $J=1$ and $J=C_3$.
:::

:::{prf:proof}
(1) Here $T_G$ is the set of all subgroups of $G$. These are $1$, three conjugate subgroups of order $2$, the subgroup $C_3$, and $G$. We
have $\mu(G,G)=1$, and $\mu(L,G)=-1$ for the four subgroups $L$ of order $2$ and $3$, which are maximal. By
{prf:ref}`thm-order-moebius-function` the sum of the numbers $\mu(L,G)$ over all $L\leq G$ is $0$, so $\mu(1,G)=3$.
{prf:ref}`prop-top-idempotent`(2) gives the coefficient $3\cdot\frac26\cdot(-1)=-1$ for $[G/C_2]$, the coefficient
$\frac36\cdot(-1)=-\frac12$ for $[G/C_3]$, and the coefficient $\frac16\cdot3=\frac12$ for $[G/1]$.

(2) Here $T_G=\{C_3,G\}$ and $\mu(C_3,G)=-1$, and the formula follows in the same way. By
{prf:ref}`ex-incomplete-burnside-ring-of-a-normal-subgroup` we have $c_G(J)=JC_3$, and this is $G$ if and only if $J$ is not contained in
$C_3$. So the marks are given by {prf:ref}`prop-top-idempotent`(1).
:::

(sec-permutation-representations-and-marks)=
## Permutation representations

A finite $G$-set $X$ gives the permutation representation $\mathbb C[X]$ of $G$ ({prf:ref}`def-permutation-and-regular-representations`). It
remembers only the marks of the cyclic subgroups.

:::{prf:proposition} Permutation representations and marks
:label: prop-permutation-representations-and-marks

Let $G$ be a finite group, and let $X$ and $Y$ be finite $G$-sets.

1. The character of $\mathbb C[X]$ is $\chi_{\mathbb C[X]}(g)=|X^g|=m_{\langle g\rangle}([X])$ for $g\in G$, where $X^g=\{x\in X:gx=x\}$,
   and $\langle g\rangle$ is the subgroup that is generated by $g$.
1. The representations $\mathbb C[X]$ and $\mathbb C[Y]$ are isomorphic if and only if $|X^C|=|Y^C|$ for all cyclic subgroups $C$ of $G$.
1. The group $G$ is cyclic if and only if finite $G$-sets with isomorphic permutation representations over $\mathbb C$ are always
   isomorphic.
:::

:::{prf:proof}
(1) In the basis $(e_x)_{x\in X}$ the element $g$ acts by a permutation matrix, and its trace is the number of the elements $x\in X$ with
$gx=x$. These are the points that are fixed by $\langle g\rangle$.

(2) By (1) the condition on the cyclic subgroups says that $\mathbb C[X]$ and $\mathbb C[Y]$ have the same character. Isomorphic
representations have the same character by {prf:ref}`prop-representation-character-basic-properties`. Conversely, let $V$ and $W$ be
finite-dimensional complex representations of $G$ with $\chi_V=\chi_W$. By {prf:ref}`thm-maschke` they are direct sums of irreducible
representations. Let $S_1,\dots,S_n$ be representatives of the isomorphism classes of the irreducible representations that occur, and let
$a_i$ and $b_i$ be the multiplicities of $S_i$ in these decompositions of $V$ and $W$. A nonzero homomorphism between irreducible
representations is an isomorphism, because its kernel and its image are subrepresentations. So $\dim\operatorname{Hom}_G(S_i,V)=a_id_i$ and
$\dim\operatorname{Hom}_G(S_i,W)=b_id_i$ with $d_i=\dim\operatorname{Hom}_G(S_i,S_i)\geq1$. By
{prf:ref}`prop-character-inner-product-intertwiner-dimension` these two dimensions depend only on the characters. So $a_i=b_i$ for all $i$,
and $V$ and $W$ are isomorphic.

(3) If $G$ is cyclic, then all its subgroups are cyclic. So if $\mathbb C[X]$ and $\mathbb C[Y]$ are isomorphic, then $X$ and $Y$ are
isomorphic by (2) and {prf:ref}`thm-marks-of-the-burnside-ring`(1). Suppose that $G$ is not cyclic. Let $r$ be the number of the conjugacy
classes of subgroups of $G$, and let $c$ be the number of those that consist of cyclic subgroups. Then $c<r$, because $G$ itself is not
cyclic. The group $B(G)$ is free of rank $r$ by {prf:ref}`prop-basis-of-the-burnside-ring`(2). So the homomorphism $B(G)\to\mathbb Z^c$ that
is given by the marks of the cyclic subgroups is not injective. By {prf:ref}`thm-universal-property-of-the-group-completion`(1) there are
finite $G$-sets $X$ and $Y$ with $[X]\neq[Y]$ such that $[X]-[Y]$ is in its kernel. By (2) the representations $\mathbb C[X]$ and $\mathbb
C[Y]$ are isomorphic, and $X$ and $Y$ are not isomorphic.
:::

:::{prf:example} The Klein four group
:label: ex-klein-four-group-and-permutation-representations

Let $V$ be a group of order $4$ that is not cyclic, and let $A_1,A_2,A_3$ be its three subgroups of order $2$. The $V$-sets

$$
X=V/1\sqcup V/V\sqcup V/V\qquad\text{and}\qquad Y=V/A_1\sqcup V/A_2\sqcup V/A_3
$$

with six elements are not isomorphic, but the representations $\mathbb C[X]$ and $\mathbb C[Y]$ are isomorphic.
:::

:::{prf:proof}
The group $V$ is abelian, so by {prf:ref}`prop-fixed-points-of-g-sets`(3) the mark $|(V/L)^J|$ is $[V:L]$ if $J\leq L$, and $0$ otherwise.
Hence the marks of $1$, of $A_i$, and of $V$ are $6$, $2$, and $2$ on $X$, and $6$, $2$, and $0$ on $Y$. The cyclic subgroups of $V$ are $1$
and the $A_i$, so {prf:ref}`prop-permutation-representations-and-marks`(2) applies. The marks of $V$ are different, so $X$ and $Y$ are not
isomorphic.
:::

% history

In the second edition of his book on finite groups, from 1911, Burnside defined the mark of a subgroup in a representation of a group by
permutations as the number of the symbols that the subgroup leaves unchanged (§180, p. 236 of {cite}`Burnside1911`). He arranged the marks
for the transitive representations in a triangular table, and he concluded that a representation by permutations is determined by its marks
(§§180–181, pp. 236–238 of {cite}`Burnside1911`). He also showed how the table gives the decomposition of a product of two transitive
representations, with the alternating group of degree $4$ as an example (§§184–185, pp. 240–241 of {cite}`Burnside1911`). The criterion in
{prf:ref}`prop-permutation-representations-and-marks` for the equivalence of two representations by permutations under linear substitutions
is in the same book (§217, pp. 288–289 of {cite}`Burnside1911`).

Dress studied the ring that is formed from the finite $G$-sets in 1969. He determined its prime ideals and the connected components of its
spectrum. These components correspond to the conjugacy classes of perfect subgroups, and he deduced that the group is solvable if and only
if $0$ and $1$ are the only idempotents of the ring (Propositions 1 and 2, pp. 215–216 of {cite}`Dress1969`). According to tom Dieck it was
also Dress who first observed that congruences between the marks characterise the elements of the Burnside ring (p. 257 of
{cite}`tomDieck1987`). The book of tom Dieck treats the Burnside rings of compact Lie groups, where Euler characteristics take the place of
the numbers of fixed points, and proves the congruences and the description of the idempotents in this generality (Chapter IV, Sections 2,
5, and 7 of {cite}`tomDieck1987`).

Explicit formulas for the idempotents in terms of the classes $[G/L]$ were given by Gluck in 1981 and by Yoshida in 1983
{cite:p}`Gluck1981`, {cite:p}`Yoshida1983`, as tom Dieck and Webb report (Chapter IV, p. 269 of {cite}`tomDieck1987`), (Section 6 of
{cite}`Webb2000`). The survey of Webb describes how the Burnside ring acts on Mackey functors, and how its idempotents decompose them
(Section 6 of {cite}`Webb2000`).

Incomplete Burnside rings come from equivariant homotopy theory, where a transfer system restricts the available transfers (p. 513 of
{cite}`BarnesHillKedziorek2026`). Blumberg and Hill defined the Burnside Mackey functor of an indexing category, whose value at $G/H$ is the
group completion of the monoid of the admissible $H$-sets (Definition 2.24 in the version arXiv:2104.10521 of {cite}`BlumbergHill2022`). In
terms of transfer systems this is the ring $B_{\mathcal O}(H)$ (Example 2.9, pp. 517–518 of {cite}`BarnesHillKedziorek2026`). Barnes, Hill,
and Kędziorek proved that the marks of the admissible subgroups embed this ring, for $H=G$, in a product of copies of $\mathbb Z$ and give
an isomorphism over the rational numbers (Proposition 3.6, p. 519 of {cite}`BarnesHillKedziorek2026`). They adapted the approach of Gluck to
obtain the formula for the idempotents (Lemma 3.12, p. 520 of {cite}`BarnesHillKedziorek2026`), and they showed that two subgroups have the
same marks if and only if the least admissible subgroups above them are conjugate (Theorem 3.25, p. 522 of {cite}`BarnesHillKedziorek2026`).

The marks and the top idempotents of the rings $B_{\mathcal O}(H;k)$ for all subgroups $H$ of $G$, with coefficients in a field in which the
order of $G$ is invertible, and their behaviour under the maps $f^*$ are used in a preprint of Lupini, which has not been refereed (Section
3.1 of {cite}`LupiniMackeyFunctors2026`). There the top idempotents serve to replace the algebra of incomplete Mackey functors by a Morita
equivalent one.

% formalisation-note

Neither Mathlib nor Tau Ceti defines Burnside rings or marks. Mathlib has the fixed points of a subgroup $L$ on $G/L$, in
`Mathlib/GroupTheory/Sylow.lean` (by Chris Hughes and Thomas Browning), as a bijection with the quotient of the normaliser of $L$ by $L$.
This is the second assertion of {prf:ref}`prop-fixed-points-of-g-sets`(4), without the marks of the other subgroups. Three files of Tau Ceti
(by the Tau Ceti contributors) contain parts of this page. The bijections between double cosets and orbits that underlie
{prf:ref}`prop-products-of-transitive-g-sets` are in `TauCeti/GroupTheory/DoubleCoset/Orbits.lean`, without the stabilisers. The character
of a permutation representation, as in {prf:ref}`prop-permutation-representations-and-marks`(1), is computed in
`TauCeti/RepresentationTheory/Induction/Permutation.lean`, and the criterion for isomorphism in
{prf:ref}`prop-permutation-representations-and-marks`(2) is proved, in terms of the elements of the group and over every field of
characteristic zero, in `TauCeti/RepresentationTheory/CharacterTable/FixedPointCount.lean`. The incomplete Burnside rings and the results on
congruences and idempotents are not covered.
