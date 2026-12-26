(sec-dirichlet-unit-theorem)=
# Dirichlet's unit theorem

Dirichlet's unit theorem says that the group of units of the ring of integers of a number field
$K$ is finitely generated, and it gives the rank of this group. If $K$ has $r_1$ real places and
$r_2$ complex places, then the group is the direct product of the finite cyclic group of the roots
of unity in $K$ and a free abelian group of rank $r_1+r_2-1$. For example, the units of
$\mathbb{Z}[\sqrt2]$ are the numbers $\pm(1+\sqrt2)^k$ with $k\in\mathbb{Z}$. For real quadratic
fields the theorem leads to a description of all integral solutions of Pell's equation
$x^2-my^2=1$, where $m$ is a positive integer that is not a square. In the proof the units are
mapped into a real vector space by the logarithms of their absolute values.

This page contains

- units and the norm ({prf:ref}`prop-units-norm`);
- the logarithmic embedding of the units ({prf:ref}`def-logarithmic-embedding`, {prf:ref}`prop-logarithmic-embedding`), and units that are large at one place only ({prf:ref}`lem-unit-large-at-one-place`);
- the unit theorem ({prf:ref}`thm-dirichlet-unit-theorem`), and the number fields with units of rank $0$ and $1$ ({prf:ref}`cor-unit-rank`);
- the regulator ({prf:ref}`def-regulator`) and its relation to the index of a group of units ({prf:ref}`prop-regulator-index`);
- the units of quadratic fields ({prf:ref}`thm-units-quadratic-fields`), Pell's equation ({prf:ref}`cor-pell-equation`), and examples ({prf:ref}`ex-fundamental-units`).

**Conventions.** On this page $K$ is a number field of degree $n$ with the signature $(r_1,r_2)$, and $\mathcal{O}_K$, $\mathcal{O}_K^\times$, $d_K$, and $\mu_K$ are its ring of integers, the group of units of this ring, its discriminant, and the group of the roots of unity in $K$, which is finite and cyclic by
{prf:ref}`thm-integers-bounded-conjugates`(3). The set of the infinite places of $K$ is denoted by $S$. It has $r_1+r_2$ elements. The notation $|x|_v$, $n_v$, $K_{\mathbb{R}}$, and $j$ is that of {prf:ref}`def-infinite-places` and {prf:ref}`def-canonical-embedding`, and $\operatorname{N}(x)=\operatorname{N}_{K/\mathbb{Q}}(x)$.

:::{prf:proposition} Units and the norm
:label: prop-units-norm

1. An element $x\in\mathcal{O}_K$ is a unit of $\mathcal{O}_K$ if and only if $\operatorname{N}(x)$ is $1$ or $-1$.
1. For every real number $B$ there are finitely many elements $a_1,\dots,a_m\in\mathcal{O}_K$ such that every nonzero $x\in\mathcal{O}_K$ with $|\operatorname{N}(x)|\leq B$ has the form $x=ua_i$ with a unit $u\in\mathcal{O}_K^\times$.

:::

:::{prf:proof}
(1) This is a case of {prf:ref}`prop-trace-norm-integral`(3).

(2) The ideal $x\mathcal{O}_K$ has the norm $|\operatorname{N}(x)|\leq B$ by {prf:ref}`prop-ideal-norm-rules`(1). So there are only finitely many such ideals, by {prf:ref}`prop-prime-ideal-norms`(3). If $x\mathcal{O}_K=a\mathcal{O}_K$ with $a\neq0$, then $x=ua$ with a unit $u$.
:::

:::{prf:definition} Logarithmic embedding
:label: def-logarithmic-embedding

The *logarithmic embedding* is the homomorphism of groups
$$
\ell\colon K^\times\to\mathbb{R}^S,\qquad\ell(x)=(n_v\log|x|_v)_{v\in S}.
$$
Let $H$ be the subspace of the vectors $y\in\mathbb{R}^S$ with $\sum_vy_v=0$. Its dimension is $r_1+r_2-1$. The group $\ell(\mathcal{O}_K^\times)$ is called the *unit lattice* of $K$.
:::

:::{prf:proposition} Kernel and image of the logarithmic embedding
:label: prop-logarithmic-embedding

1. We have $\ell(\mathcal{O}_K^\times)\subseteq H$, and the units $u$ with $\ell(u)=0$ are the elements of $\mu_K$.
1. For every bounded subset $Y$ of $\mathbb{R}^S$ there are only finitely many units $u\in\mathcal{O}_K^\times$ with $\ell(u)\in Y$.

:::

:::{prf:proof}
(1) The sum of the coordinates of $\ell(u)$ is $\log\prod_v|u|_v^{n_v}=\log|\operatorname{N}(u)|=0$, by {prf:ref}`prop-infinite-places-norm`(1) and {prf:ref}`prop-units-norm`(1). We have $\ell(u)=0$ if and only if $|u|_v=1$ for all $v$, and by {prf:ref}`thm-integers-bounded-conjugates`(3) this means that $u$ is a root of unity. Roots of unity are
units of $\mathcal{O}_K$.

(2) If all coordinates of $\ell(u)$ are at most $C$, where $C\geq0$, then $|u|_v\leq e^C$ for all $v$. So the claim follows from {prf:ref}`thm-integers-bounded-conjugates`(1).
:::

:::{prf:lemma} Units that are large at one place
:label: lem-unit-large-at-one-place

For every infinite place $v$ of $K$ there is a unit $u\in\mathcal{O}_K^\times$ with $|u|_w<1$ for all infinite places $w\neq v$.
:::

:::{prf:proof}
Let $C=(2/\pi)^{r_2}\sqrt{|d_K|}$. We first show that for every nonzero $x\in\mathcal{O}_K$ there is a nonzero $y\in\mathcal{O}_K$ with $|y|_w<|x|_w$ for all $w\neq v$ and $|\operatorname{N}(y)|\leq C$. Let $c_w=\frac12|x|_w$ for $w\neq v$, and let $c_v$ be the positive number with $\prod_wc_w^{n_w}=C$. The set $X$ of the points
$z\in K_{\mathbb{R}}$ with $|z_w|\leq c_w$ for all $w$ is a product of intervals of the lengths $2c_w$ and of discs of the areas $\pi c_w^2$. It is compact, convex, and symmetric about the origin, and its volume is
$$
2^{r_1}\pi^{r_2}\prod_wc_w^{n_w}=2^{r_1+r_2}\sqrt{|d_K|}=2^n\cdot2^{-r_2}\sqrt{|d_K|}.
$$
By {prf:ref}`thm-canonical-embedding-covolume`(2) this is $2^n\operatorname{covol}(j(\mathcal{O}_K))$. Minkowski's theorem on convex bodies ({prf:ref}`thm-minkowski-convex-body`) says that a compact convex set in $\mathbb{R}^n$ that is symmetric about the origin contains a nonzero element of a lattice $\Lambda$ if its volume is at least $2^n\operatorname{covol}(\Lambda)$. So there is a nonzero
$y\in\mathcal{O}_K$ with $j(y)\in X$. It satisfies $|y|_w\leq c_w<|x|_w$ for $w\neq v$, and $|\operatorname{N}(y)|=\prod_w|y|_w^{n_w}\leq C$.

We start with $x_1=1$ and get a sequence $x_1,x_2,x_3,\dots$ of nonzero elements of $\mathcal{O}_K$ with $|x_{k+1}|_w<|x_k|_w$ for all $w\neq v$ and $|\operatorname{N}(x_k)|\leq\max(1,C)$. By {prf:ref}`prop-units-norm`(2) there are $k<l$ and a unit $u$ with $x_l=ux_k$. Then $|u|_w=|x_l|_w/|x_k|_w<1$ for all $w\neq v$.
:::

:::{prf:theorem} Dirichlet's unit theorem
:label: thm-dirichlet-unit-theorem

Let $r=r_1+r_2-1$.

1. The unit lattice $\ell(\mathcal{O}_K^\times)$ is generated by a basis of the real vector space $H$.
1. The group $\mathcal{O}_K^\times$ is isomorphic to $\mu_K\times\mathbb{Z}^r$. More precisely, there are units $\varepsilon_1,\dots,\varepsilon_r$ such that every unit can be written in exactly one way as
   $$
   \zeta\varepsilon_1^{a_1}\cdots\varepsilon_r^{a_r}\qquad\text{with }\zeta\in\mu_K\text{ and }a_1,\dots,a_r\in\mathbb{Z}.
   $$
   Such units are called *fundamental units* of $K$.

:::

:::{prf:proof}
(1) Let $v_0,\dots,v_r$ be the infinite places of $K$, and let $\Lambda=\ell(\mathcal{O}_K^\times)$. By {prf:ref}`lem-unit-large-at-one-place` there are units $u_1,\dots,u_r$ such that $|u_i|_w<1$ for all $w\neq v_i$. Let $a_{ij}$ be the coordinate of $\ell(u_i)$ at $v_j$, for $1\leq i\leq r$ and $0\leq j\leq r$. Then $a_{ij}<0$ for $j\neq i$, and
$\sum_{j=0}^ra_{ij}=0$. So $\sum_{j=1}^ra_{ij}=-a_{i0}>0$.

We claim that the matrix $(a_{ij})_{1\leq i,j\leq r}$ is invertible. Otherwise there are real numbers $t_1,\dots,t_r$, not all of them zero, with $\sum_ja_{ij}t_j=0$ for all $i$. Let $|t_k|$ be the largest of the numbers $|t_j|$. We may assume that $t_k>0$. For $j\neq k$ we have $a_{kj}<0$ and $t_j\leq t_k$, so $a_{kj}t_j\geq a_{kj}t_k$. Hence
$$
0=\sum_{j=1}^ra_{kj}t_j\geq t_k\sum_{j=1}^ra_{kj}>0,
$$
which is a contradiction. So the vectors $\ell(u_1),\dots,\ell(u_r)$ are linearly independent, and they form a basis of $H$.

Let $\Lambda_0$ be the subgroup of $\Lambda$ that they generate. Every element of $\Lambda$ is the sum of an element of $\Lambda_0$ and an element of $\Lambda$ of the form $\sum_it_i\ell(u_i)$ with $0\leq t_i<1$. By {prf:ref}`prop-logarithmic-embedding`(2) there are only finitely many elements of $\Lambda$ of this form. So $\Lambda/\Lambda_0$ is finite. Let
$m$ be its order. Then $m\Lambda\subseteq\Lambda_0$, and by {prf:ref}`lem-subgroups-free-abelian-group`(1) the group $m\Lambda$, and hence also $\Lambda$, has a basis with at most $r$ elements. This basis generates the vector space $H$ of dimension $r$, because $\Lambda$ contains a basis of $H$. So it is a basis of $H$.

(2) Let $\varepsilon_1,\dots,\varepsilon_r$ be units such that $\ell(\varepsilon_1),\dots,\ell(\varepsilon_r)$ is a $\mathbb{Z}$-basis of $\Lambda$ as in (1). For every unit $u$ there are unique integers $a_1,\dots,a_r$ with $\ell(u)=\sum_ia_i\ell(\varepsilon_i)$. By {prf:ref}`prop-logarithmic-embedding`(1) this equation holds if and only if
$u\varepsilon_1^{-a_1}\cdots\varepsilon_r^{-a_r}\in\mu_K$. This proves (2).
:::

:::{prf:corollary} Number fields with few units
:label: cor-unit-rank

1. The group $\mathcal{O}_K^\times$ is finite if and only if $K=\mathbb{Q}$ or $K$ is an imaginary quadratic field.
1. The group $\mathcal{O}_K^\times/\mu_K$ is infinite and cyclic if and only if $K$ is a real quadratic field, a cubic field with one real place, or a totally complex field of degree $4$.

:::

:::{prf:proof}
By {prf:ref}`thm-dirichlet-unit-theorem`(2) the first case occurs if and only if $r_1+r_2=1$, that is, for the signatures $(1,0)$ and $(0,1)$. The second case occurs if and only if $r_1+r_2=2$, that is, for the signatures $(2,0)$, $(1,1)$, and $(0,2)$. The degree is $r_1+2r_2$.
:::

:::{prf:definition} Regulator
:label: def-regulator

Let $r=r_1+r_2-1$, let $u_1,\dots,u_r\in\mathcal{O}_K^\times$, and let $w$ be an infinite place of $K$. The *regulator* of $u_1,\dots,u_r$ is the number
$$
R(u_1,\dots,u_r)=\bigl|\det\bigl(n_v\log|u_i|_v\bigr)_{i,v}\bigr|,
$$
where $1\leq i\leq r$ and $v$ runs through the infinite places other than $w$. For $r=0$ it is $1$. It does not depend on $w$: the sum of all columns of the matrix $(n_v\log|u_i|_v)$ with $v\in S$ is zero by {prf:ref}`prop-logarithmic-embedding`(1), so the determinant changes at most its sign if a column is replaced by the missing one. The *regulator*
$R_K$ of $K$ is the regulator of a system of fundamental units. It does not depend on this system, because the vectors $\ell(\varepsilon_i)$ for two systems are related by an integral matrix with the determinant $\pm1$ ({prf:ref}`prop-bases-of-free-modules`(2)).
:::

:::{prf:proposition} Regulator and index
:label: prop-regulator-index

Let $r=r_1+r_2-1$, let $u_1,\dots,u_r\in\mathcal{O}_K^\times$, and let $U$ be the subgroup of $\mathcal{O}_K^\times$ that is generated by $\mu_K$ and $u_1,\dots,u_r$. Then $R_K>0$, and the index $(\mathcal{O}_K^\times:U)$ is finite if and only if $R(u_1,\dots,u_r)\neq0$. In this case
$$
(\mathcal{O}_K^\times:U)=\frac{R(u_1,\dots,u_r)}{R_K}.
$$
So $u_1,\dots,u_r$ are fundamental units if and only if $R(u_1,\dots,u_r)=R_K$.
:::

:::{prf:proof}
Let $\varepsilon_1,\dots,\varepsilon_r$ be fundamental units, and let $w$ be an infinite place. The projection $\mathbb{R}^S\to\mathbb{R}^{S\setminus\{w\}}$ is an isomorphism on $H$. By {prf:ref}`thm-dirichlet-unit-theorem`(1) the vectors $\ell(\varepsilon_i)$ form a basis of $H$, so $R_K>0$. Let $\ell(u_i)=\sum_ka_{ik}\ell(\varepsilon_k)$ with
$A=(a_{ik})\in M_r(\mathbb{Z})$. Then $R(u_1,\dots,u_r)=|\det A|\,R_K$. The kernel $\mu_K$ of $\ell$ on $\mathcal{O}_K^\times$ is contained in $U$. So $(\mathcal{O}_K^\times:U)$ is the index of the group generated by $\ell(u_1),\dots,\ell(u_r)$ in $\ell(\mathcal{O}_K^\times)$. By
{prf:ref}`lem-subgroups-free-abelian-group`(3) it is $|\det A|$ if $\det A\neq0$, and it is infinite otherwise. The units $u_1,\dots,u_r$ are fundamental units if and only if $\ell(u_1),\dots,\ell(u_r)$ is a $\mathbb{Z}$-basis of $\ell(\mathcal{O}_K^\times)$, that is, if and only if $|\det A|=1$.
:::

:::{prf:theorem} Units of quadratic fields
:label: thm-units-quadratic-fields

Let $K$ be a quadratic field with the discriminant $d$. The units of $\mathcal{O}_K$ are the numbers $\frac12(a+b\sqrt d)$ with $a,b\in\mathbb{Z}$ and $a^2-db^2=\pm4$.

1. If $d<0$, then $\mathcal{O}_K^\times=\mu_K$. This group has $6$ elements for $d=-3$, $4$ elements for $d=-4$, and $2$ elements in all other cases.
1. Let $d>0$, and let $K\subset\mathbb{R}$ and $\sqrt d>0$. There is exactly one unit $\varepsilon>1$ such that $\mathcal{O}_K^\times$ consists of the numbers $\pm\varepsilon^k$ with $k\in\mathbb{Z}$. It is the smallest unit that is greater than $1$, and $R_K=\log\varepsilon$.
1. In (2) we have $\varepsilon=\frac12(a+b\sqrt d)$, where $(a,b)$ is the following pair of positive integers with $a^2-db^2=\pm4$: the number $b$ is as small as possible, and if there are two such pairs with this $b$, then $a$ is the smaller one of the two numbers.

:::

:::{prf:proof}
By {prf:ref}`thm-quadratic-fields`(3) the elements of $\mathcal{O}_K$ are the numbers $x+\frac y2(d+\sqrt d)=\frac12(a+b\sqrt d)$ with $x,y\in\mathbb{Z}$, $a=2x+dy$, and $b=y$. So they are the numbers $\frac12(a+b\sqrt d)$ with $a,b\in\mathbb{Z}$ and $a\equiv db$ modulo $2$. The norm of this element is $\frac14(a^2-db^2)$. If
$a^2-db^2=\pm4$, then $a\equiv a^2\equiv db^2\equiv db$ modulo $2$. So the first statement follows from {prf:ref}`prop-units-norm`(1).

(1) By {prf:ref}`cor-unit-rank`(1) all units are roots of unity. The equation is $a^2+|d|b^2=4$. It has the solutions $(\pm2,0)$, and for $b\neq0$ it implies $|d|\leq4$. For $d=-3$ there are also the solutions $(\pm1,\pm1)$, and for $d=-4$ the solutions $(0,\pm1)$.

(2) We have $\mu_K=\{1,-1\}$ by {prf:ref}`thm-integers-bounded-conjugates`(3). By {prf:ref}`cor-unit-rank`(2) there is a unit $\eta$ such that the units are the numbers $\pm\eta^k$, and $\eta\neq\pm1$. Exactly one of the numbers $\eta,-\eta,\eta^{-1},-\eta^{-1}$ is greater than $1$. We call it $\varepsilon$. The units that are greater than $1$ are $\varepsilon,\varepsilon^2,\dots$, so
$\varepsilon$ is the smallest one, and it is the only unit with the required property. The regulator is the absolute value of $\log|\varepsilon|$.

(3) Let $u=\frac12(a+b\sqrt d)$ be a unit, and let $u'=\frac12(a-b\sqrt d)$. Then $uu'=\pm1$. If $u>1$, then $|u'|<1$, so $a=u+u'>0$ and $b\sqrt d=u-u'>0$. Conversely, if $a$ and $b$ are positive, then $u\geq\frac12(1+\sqrt5)>1$, since $d\geq5$. So the units that are greater than $1$ correspond to the pairs of positive integers $(a,b)$ with $a^2-db^2=\pm4$.

Let $\varepsilon=\frac12(a+b\sqrt d)$, and let $u=\frac12(a_1+b_1\sqrt d)$ be another unit with $u>1$. By (2) we have $u>\varepsilon$. Suppose that $b_1<b$. Then $b\geq2$ and $a_1>a$. So
$$
db^2-4\leq a^2<a_1^2\leq db_1^2+4\leq d(b-1)^2+4,
$$
and hence $d(2b-1)<8$. This is impossible, because $d\geq5$ and $2b-1\geq3$. So $b\leq b_1$, and if $b=b_1$, then $a<a_1$. This proves (3).
:::

:::{prf:corollary} Pell's equation
:label: cor-pell-equation

Let $m$ be a positive integer that is not a square. Then the equation $x^2-my^2=1$ has infinitely many solutions in integers $x,y$. Let $(x_1,y_1)$ be the solution in positive integers for which $y_1$ is as small as possible. Then the solutions are the pairs $(x,y)$ with
$$
x+y\sqrt m=\pm(x_1+y_1\sqrt m)^k\qquad\text{for some }k\in\mathbb{Z}.
$$
:::

:::{prf:proof}
Let $K=\mathbb{Q}(\sqrt m)\subset\mathbb{R}$ with $\sqrt m>0$. This is a quadratic field. The solutions $(x,y)$ correspond to the elements $x+y\sqrt m$ of the group $G$ of the units $u\in\mathcal{O}_K^\times$ with $u\in\mathbb{Z}[\sqrt m]$ and $\operatorname{N}(u)=1$. This is a group, because $u^{-1}=x-y\sqrt m$.

Let $\varepsilon>1$ be the unit in {prf:ref}`thm-units-quadratic-fields`(2). The index $c$ of $\mathbb{Z}[\sqrt m]$ in $\mathcal{O}_K$ is finite by {prf:ref}`prop-discriminant-index`(1), so $c\mathcal{O}_K\subseteq\mathbb{Z}[\sqrt m]$. The class of $\varepsilon$ is a unit of the finite ring $\mathcal{O}_K/c\mathcal{O}_K$. So there is a $k\geq1$ such that $\varepsilon^k-1$
is in $c\mathcal{O}_K$. Then $\varepsilon^k\in\mathbb{Z}[\sqrt m]$, and $\varepsilon^{2k}$ has the norm $1$. So $\varepsilon^{2k}\in G$, and $G$ is infinite.

The positive elements of $G$ form a subgroup of the infinite cyclic group generated by $\varepsilon$, and this subgroup is not trivial. So it is generated by an element $u_1=x_1+y_1\sqrt m>1$, and $G$ consists of the numbers $\pm u_1^k$. If $u=x+y\sqrt m\in G$ and $u>1$, then $2x=u+u^{-1}>0$ and $2y\sqrt m=u-u^{-1}>0$. The function
$t-t^{-1}$ is increasing for $t>0$. So $u_1$, the smallest element of $G$ that is greater than $1$, belongs to the smallest positive value of $y$. Conversely $x+y\sqrt m>1$ if $x$ and $y$ are positive.
:::

:::{prf:example} Fundamental units
:label: ex-fundamental-units

(1) To find the unit $\varepsilon$ of {prf:ref}`thm-units-quadratic-fields`(3) we look for the first $b=1,2,3,\dots$ for which $db^2-4$ or $db^2+4$ is the square of a positive integer $a$. This gives:

- for $\mathbb{Q}(\sqrt5)$, with $d=5$ and $5-4=1^2$, the unit $\frac12(1+\sqrt5)$ of norm $-1$;
- for $\mathbb{Q}(\sqrt2)$, with $d=8$ and $8-4=2^2$, the unit $1+\sqrt2$ of norm $-1$;
- for $\mathbb{Q}(\sqrt3)$, with $d=12$ and $12+4=4^2$, the unit $2+\sqrt3$ of norm $1$;
- for $\mathbb{Q}(\sqrt{13})$, with $d=13$ and $13-4=3^2$, the unit $\frac12(3+\sqrt{13})$ of norm $-1$;
- for $\mathbb{Q}(\sqrt7)$, with $d=28$, the unit $8+3\sqrt7$ of norm $1$, because $28\pm4$ and $112\pm4$ are not squares and $252+4=16^2$.

(2) The smallest positive solution of $x^2-7y^2=1$ is $(8,3)$. For $x^2-2y^2=1$ it is $(3,2)$, since $(1+\sqrt2)^2=3+2\sqrt2$. For $x^2-5y^2=1$ it is $(9,4)$: if $\varepsilon=\frac12(1+\sqrt5)$, then $\varepsilon^2=\frac12(3+\sqrt5)$ is not in $\mathbb{Z}[\sqrt5]$, $\varepsilon^3=2+\sqrt5$ has the norm $-1$, neither $\varepsilon^4=\frac12(7+3\sqrt5)$ nor
$\varepsilon^5=\frac12(11+5\sqrt5)$ is in $\mathbb{Z}[\sqrt5]$, and $\varepsilon^6=9+4\sqrt5$.

(3) Let $K=\mathbb{Q}(\theta)$ with $\theta^3=\theta+1$. By {prf:ref}`ex-infinite-places`(3) this field has one real and one complex place. So the group $\mathcal{O}_K^\times/\{1,-1\}$ is infinite and cyclic. The number $\theta$ is a unit, because $\theta(\theta^2-1)=1$. The polynomial $t^3-t-1$ has only one real root. It is negative at $1$ and positive for large $t$, so this root is greater than $1$. Hence $\theta>1$ at the real place. So $\theta$ has infinite order, and the units $\pm\theta^k$ form a
subgroup of finite index in $\mathcal{O}_K^\times$.
:::

% history

Dirichlet stated the theorem in 1846, with the main steps of a proof, in a note on the integral
solutions of the equation $\operatorname{N}(x)=1$ in the ring $\mathbb{Z}[\theta]$, where $\theta$
is a root of an irreducible monic polynomial with integral coefficients (p. 641 of the reprint of
{cite}`Dirichlet1846`). He writes $h$ for the number of the real roots and of the pairs of
imaginary roots of this polynomial, and he states that there are $h-1$ fundamental solutions, so
that every solution is obtained exactly once from their powers and products and from solutions all
of whose conjugates are roots of unity (p. 642 of the reprint of {cite}`Dirichlet1846`). For the
existence of the solutions he uses theorems that generalise properties of continued fractions,
which he had communicated to the academy four years before. They give solutions that are large at
some places and small at the others, as one likes (p. 643 of the reprint of
{cite}`Dirichlet1846`). So the idea of {prf:ref}`lem-unit-large-at-one-place` is already in this
note. A determinant of logarithms then shows that $h-1$ of the solutions are independent (pp.
643–644 of the reprint of {cite}`Dirichlet1846`).

In his eleventh supplement to the fourth edition of Dirichlet's lectures on number theory, which
appeared in 1894, Dedekind proves the theorem for all number fields (Supplement XI, Section 183,
pp. 590–603 of {cite}`Dirichlet1894`). By his notice of 1871 the second edition already contains
the theory of units in a somewhat generalised form (p. 407 of the reprint of
{cite}`Dedekind1871`). In the fourth edition he uses the name regulator (Supplement XI, Section
183, p. 597 of {cite}`Dirichlet1894`), and he states, with a hint at the proof, that the regulator
of a system of $r_1+r_2-1$ independent units, divided by the number of the classes of units modulo
the group that the system generates, does not depend on the system (Supplement XI, Section 183, p.
602 of {cite}`Dirichlet1894`). The formula of {prf:ref}`prop-regulator-index` follows from this.

In the *Geometrie der Zahlen* of 1896 Minkowski proves the theorem for every order of a number
field, with his theorem on convex bodies (Section 44, pp. 137–147 of {cite}`Minkowski1896`). He
credits Dirichlet with the discovery that there are infinitely many units and with the description
of their relations, and he mentions simplifications by Kronecker (Section 44, pp. 137 and 144 of
{cite}`Minkowski1896`).

The proof of {prf:ref}`thm-dirichlet-unit-theorem`, with units that are large at one place only,
is close to those of Marcus and Lang (Chapter 5, pp. 99–103 of {cite}`Marcus2018`; Chapter V,
Section 1, pp. 104–108 of {cite}`Lang1994`). Neukirch shows instead that the translates of a
bounded set by the elements of the unit lattice cover $H$ (Chapter I, Theorem 7.3, pp. 40–42 of
{cite}`Neukirch1999`). He notes that $x^2-dy^2=\pm4$ is called Pell's equation (Chapter I, Section
7, Exercise 1, p. 43 of {cite}`Neukirch1999`).

{prf:ref}`cor-pell-equation` is older than the unit theorem. Dedekind writes that Lagrange was the
first to prove that the equation $t^2-Du^2=4$, where $D$ is the discriminant of a real quadratic
field, has solutions with $u\neq0$ (Supplement XI, Section 183, p. 590 of {cite}`Dirichlet1894`).
Dirichlet recalls the description of all solutions as the known case of degree $2$ (p. 642 of the
reprint of {cite}`Dirichlet1846`), and Minkowski writes that Lagrange's method for Pell's equation
gives the units of the real quadratic fields (Section 44, pp. 146–147 of {cite}`Minkowski1896`).
The solutions of $x^2-my^2=1$ for $m=a^2-1$ are also in {prf:ref}`thm-pell-solutions`, where they
serve for the construction of Diophantine sets.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the units of rings of integers are in `Mathlib/NumberTheory/NumberField/Units/Basic.lean`, the unit theorem is in `Mathlib/NumberTheory/NumberField/Units/DirichletTheorem.lean`, and the regulator is in
`Mathlib/NumberTheory/NumberField/Units/Regulator.lean` (all by Xavier Roblot). There the logarithmic embedding leaves out the coordinate of one infinite place. Pell's equation is in `Mathlib/NumberTheory/Pell.lean` (by Michael Geißer and Michael Stoll). The rank of the units of $\mathbb{Q}$ and of quadratic fields, the roots of unity in these fields, and some of the units in
{prf:ref}`ex-fundamental-units` are in Tau Ceti (by the Tau Ceti contributors), in the folder `TauCeti/NumberTheory/NumberField`.
