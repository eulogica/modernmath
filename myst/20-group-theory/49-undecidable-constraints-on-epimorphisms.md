(sec-undecidable-constraints)=
# Undecidable constraints on epimorphisms

For some simple conditions no algorithm decides whether there is a surjective homomorphism between two groups that satisfies them, even if
both groups are the same free abelian group of finite rank.

An algorithm decides whether a finitely presented group has a surjective homomorphism onto a given finitely presented virtually abelian
group. This remains true if values of finitely many words are prescribed, or if they have to belong to given cosets of subgroups of finite
index. The page on epimorphisms onto virtually abelian groups ([](#sec-epimorphisms-virtually-abelian)) contains these theorems. On the
present page the values have to belong to given subgroups of infinite index. A homomorphism $\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$ is given
by an integral matrix, and the conditions that are used below are homogeneous linear equations for its entries. They are easy to solve. But
$\psi$ is surjective if and only if the determinant of the matrix is $1$ or $-1$, and a determinant can encode products of integers.

For example, let $a$ be an integer. For every integer $x$ the matrix

$$
\begin{pmatrix}3x&3a-1\\1&x\end{pmatrix}
$$

has the determinant $3(x^2-a)+1$. This number is congruent to $1$ modulo $3$, so it is $1$ or $-1$ only if it is $1$, that is, if $x^2=a$.
So some matrix of this family has an integral inverse if and only if $a$ is the square of an integer. In the same way every polynomial
equation with integral coefficients can be translated into a question on a family of integral matrices whose entries depend on parameters by
affine functions, and there is a polynomial equation with one parameter such that no algorithm decides for which values of the parameter it
has a solution in integers.

This page contains, as its main results, the theorem that for some number $d$ no algorithm decides whether there is a surjective
homomorphism $\mathbb{Z}^d\to\mathbb{Z}^d$ that maps given elements into given subgroups ({prf:ref}`thm-primitive-constraints-undecidable`),
and the theorem that no algorithm decides whether a system of equations over a certain torsion-free crystallographic group has a solution
whose entries generate a subgroup of at most a given index ({prf:ref}`thm-bounded-index-undecidable`).

It also contains the determinant that encodes a product ({prf:ref}`lem-determinant-multiplication`); the translation of polynomial equations
into questions on families of matrices ({prf:ref}`prop-polynomial-invertible-matrices`), and a family for which the question is undecidable
({prf:ref}`cor-undecidable-invertible-matrices`); an example with squares of integers ({prf:ref}`ex-squares-and-epimorphisms`); the
definition of rational subsets of a group ({prf:ref}`def-rational-subset`) and the consequence for equations with rational constraints
({prf:ref}`cor-rational-constraints-undecidable`); and the theorem that the least index of an image cannot be computed under these
conditions ({prf:ref}`cor-least-index-undecidable`).

**Conventions.** The group $\mathbb{Z}^d$ with $d\geq1$ has the standard basis $e_0,\dots,e_{d-1}$, and
$y_0,\dots,y_{d-1}\colon\mathbb{Z}^d\to\mathbb{Z}$ are the coordinate functions, so that every $w\in\mathbb{Z}^d$ is the sum of the elements
$y_j(w)e_j$.

An algorithm is a partial recursive function ({prf:ref}`def-partial-recursive`) between encoded sets. Integers, matrices, words, extension
data, and finite lists of such objects are coded by natural numbers as in {prf:ref}`def-standard-codings`. A set is computable if an
algorithm that halts on all inputs decides membership in it, and it is enumerable if there is an algorithm that halts exactly on its
elements ({prf:ref}`def-computable-set` and {prf:ref}`def-enumerable-set`). The statement that *no algorithm decides* whether an input has a
certain property means that the set of the inputs with this property is not computable. Mixed words over a group, their values, and
equations are those of {prf:ref}`def-equations-over-group`. For a mixed word $v=u_1\cdots u_n$ let $v^{-1}$ be the mixed word
$u_n^{-1}\cdots u_1^{-1}$, where $(z_j^{-1})^{-1}=z_j$, and for an integer $c$ let $v^c$ be the mixed word that consists of $|c|$ copies of
$v$ if $c\geq0$, and of $|c|$ copies of $v^{-1}$ if $c<0$. The value of $v^c$ is the $c$-th power of the value of $v$.

(sec-polynomial-equations-invertible-matrices)=
## Polynomial equations and invertible matrices

:::{prf:lemma} A determinant that encodes a product
:label: lem-determinant-multiplication

Let $u,x,y,z$ be elements of a commutative ring $R$.

1. The following formula holds:

   $$
   \det\begin{pmatrix}3x&3z-u\\u&y\end{pmatrix}=u^2+3(xy-zu).
   $$
1. Let $R=\mathbb{Z}$, let $u\in\{1,-1\}$, and let $k\in\mathbb{Z}$. Then $u+3k$ is $1$ or $-1$ if and only if $k=0$.
1. Let $R=\mathbb{Z}$, and let $u\in\{1,-1\}$. The matrix in (1) belongs to $\operatorname{GL}_2(\mathbb{Z})$ if and only if $xy=zu$.
:::

:::{prf:proof}
(1) The determinant is $3xy-(3z-u)u$.

(2) If $k\neq0$, then $|u+3k|\geq3|k|-1\geq2$.

(3) An integral matrix belongs to $\operatorname{GL}_2(\mathbb{Z})$ if and only if its determinant is $1$ or $-1$. By (1) the determinant is
$1+3(xy-zu)$, since $u^2=1$. So the claim follows from (2), with $1$ in the place of $u$.
:::

The factors $3$ in the matrix have a second effect. If $u$, $x$, $y$, and $z$ are integers and $u$ is not divisible by $3$, then the
determinant is not divisible by $3$ either, so it is not $0$.

:::{prf:proposition} Polynomial equations and invertible matrices
:label: prop-polynomial-invertible-matrices

Let $s\geq0$, and let $P\in\mathbb{Z}[T,W_1,\dots,W_s]$. There are integers $n,N\geq1$ and integers $c_{ij}$ and $c_{ijv}$, for $1\leq
i,j\leq n$ and $1\leq v\leq N$, with the following properties. For $a,u\in\mathbb{Z}$ and $x\in\mathbb{Z}^N$ let $Y_a(u,x)\in
M_n(\mathbb{Z})$ be the matrix with the entries

$$
c_{ij}u+\sum_{v=1}^Nc_{ijv}x_v-3\varepsilon_{ij}au\qquad(1\leq i,j\leq n),
$$

where $\varepsilon_{11}=1$ and $\varepsilon_{ij}=0$ for $(i,j)\neq(1,1)$.

1. If $u$ is not divisible by $3$, then $\det Y_a(u,x)\neq0$ for all $a\in\mathbb{Z}$ and $x\in\mathbb{Z}^N$.
1. For every $a\in\mathbb{Z}$ the following conditions are equivalent:

   - (a) there is $w\in\mathbb{Z}^s$ with $P(a,w)=0$;
   - (b) there is $x\in\mathbb{Z}^N$ with $Y_a(1,x)\in\operatorname{GL}_n(\mathbb{Z})$;
   - (c) there are $u\in\mathbb{Z}$ and $x\in\mathbb{Z}^N$ such that $u$ and $\det Y_a(u,x)$ belong to $\{1,-1\}$.
:::

:::{prf:proof}
*The construction.* Let $D\geq1$ be an integer that is at least the total degree of $P$, and let $\mathcal{M}$ be the finite set of the
monomials of degree at most $D$ in the variables $T,W_1,\dots,W_s$. It contains the monomials $1$, $T$, and $W_1,\dots,W_s$. Let
$P=\sum_{\mu\in\mathcal{M}}p_\mu\mu$ with $p_\mu\in\mathbb{Z}$. For every $\mu\in\mathcal{M}$ of degree at least $2$ we choose a variable
$V_\mu$ that divides $\mu$, and we put $\mu'=\mu/V_\mu$, so that $\mu'\in\mathcal{M}$. Let $N$ be the number of the elements of
$\mathcal{M}\setminus\{1\}$. We use these elements instead of the numbers $1,\dots,N$ as indices of the coordinates of $x\in\mathbb{Z}^N$.
If an integer $u$ is given too, let $x_1=u$ for the monomial $1$. Let $Y_a(u,x)$ be the block diagonal matrix with the following blocks:

- the block $\bigl(u+3(x_T-au)\bigr)$ with one row, which is the first block;
- the block $\bigl(u+3\sum_{\mu\in\mathcal{M}}p_\mu x_\mu\bigr)$ with one row;
- for every $\mu\in\mathcal{M}$ of degree at least $2$ the block

  $$
  \begin{pmatrix}3x_{V_\mu}&3x_\mu-u\\u&x_{\mu'}\end{pmatrix}.
  $$

The entry in the first row and the first column is $u+3x_T-3au$. All other entries are linear combinations of $u$ and of the coordinates of
$x$ with integral coefficients that do not depend on $a$. So $Y_a(u,x)$ has the required form, where $n=2+2m$ for the number $m$ of the
elements of $\mathcal{M}$ of degree at least $2$. By {prf:ref}`prop-determinant-rules`(3) the determinant of $Y_a(u,x)$ is the product of
the determinants of the blocks.

(1) By {prf:ref}`lem-determinant-multiplication`(1) the determinants of the blocks are congruent to $u$, $u$, and $u^2$ modulo $3$. If $u$
is not divisible by $3$, none of them is divisible by $3$. So their product is not $0$.

(2) *(a) implies (b).* Let $P(a,w)=0$, let $u=1$, and for $\mu\in\mathcal{M}\setminus\{1\}$ let $x_\mu=\mu(a,w)$ be the value of the
monomial $\mu$ at $(a,w)$. Then $x_\mu=\mu(a,w)$ also holds for $\mu=1$. The first block is $(1)$, because $x_T=a$, and the second one is
$(1)$, because its entry is $1+3P(a,w)$. Since $x_{V_\mu}x_{\mu'}=x_\mu$, the determinants of the other blocks are $1$ by
{prf:ref}`lem-determinant-multiplication`(1). So $\det Y_a(1,x)=1$.

*(b) implies (c).* The determinant of a matrix in $\operatorname{GL}_n(\mathbb{Z})$ is $1$ or $-1$.

*(c) implies (a).* The determinants of the blocks are integers, and their product is $1$ or $-1$. So each of them is $1$ or $-1$. By
{prf:ref}`lem-determinant-multiplication`(2) and (3) we get

$$
x_T=au,\qquad\sum_{\mu\in\mathcal{M}}p_\mu x_\mu=0,\qquad x_{V_\mu}x_{\mu'}=x_\mu u
$$

for all $\mu\in\mathcal{M}$ of degree at least $2$. Let $\bar x_\mu=ux_\mu$ for $\mu\in\mathcal{M}$. Since $u^2=1$, we have $\bar x_1=1$,
$\bar x_T=a$, and

$$
\bar x_{V_\mu}\bar x_{\mu'}=x_{V_\mu}x_{\mu'}=x_\mu u=\bar x_\mu.
$$

Let $w=(\bar x_{W_1},\dots,\bar x_{W_s})$. Then $\bar x_\mu=\mu(a,w)$ for the monomials $\mu$ of degree at most $1$, which are $1$, $T$, and
$W_1,\dots,W_s$. By induction on the degree the same holds for all $\mu\in\mathcal{M}$, because $\bar x_\mu=\bar x_{V_\mu}\bar
x_{\mu'}=V_\mu(a,w)\,\mu'(a,w)=\mu(a,w)$ if the degree of $\mu$ is at least $2$. Hence $P(a,w)=\sum_\mu p_\mu\bar x_\mu=u\sum_\mu p_\mu
x_\mu=0$.
:::

:::{prf:corollary} A family of matrices
:label: cor-undecidable-invertible-matrices

There are integers $n,N\geq1$ and matrices $M_0,\dots,M_N\in M_n(\mathbb{Z})$ with the following properties. Let $E\in M_n(\mathbb{Z})$ be
the matrix whose entry in the first row and the first column is $1$ and whose other entries are $0$.

1. For all $a\in\mathbb{Z}$ and $x\in\mathbb{Z}^N$ the determinant of $M_0-3aE+x_1M_1+\dots+x_NM_N$ is not $0$.
1. The set of all $a\in\mathbb{N}$ for which there is $x\in\mathbb{Z}^N$ with

   $$
   M_0-3aE+x_1M_1+\dots+x_NM_N\in\operatorname{GL}_n(\mathbb{Z})
   $$

   is enumerable and not computable.

In particular, no algorithm decides for integers $n,N\geq1$ and for integral matrices $M_0,\dots,M_N$ with $n$ rows and $n$ columns whether
there is $x\in\mathbb{Z}^N$ with

$$
M_0+x_1M_1+\dots+x_NM_N\in\operatorname{GL}_n(\mathbb{Z}).
$$
:::

:::{prf:proof}
By {prf:ref}`cor-one-parameter-equation`(2) there is a polynomial $P$ in variables $T,W_1,\dots,W_s$ with integral coefficients, for some
$s\in\mathbb{N}$, such that the set $S$ of all $a\in\mathbb{N}$ for which $P(a,w)=0$ for some $w\in\mathbb{Z}^s$ is enumerable and not
computable. Let the numbers $n$, $N$, $c_{ij}$, and $c_{ijv}$ be those of {prf:ref}`prop-polynomial-invertible-matrices` for $P$. Let
$M_0=(c_{ij})$ and $M_v=(c_{ijv})$ for $1\leq v\leq N$. Then $M_0-3aE+x_1M_1+\dots+x_NM_N=Y_a(1,x)$. So (1) is
{prf:ref}`prop-polynomial-invertible-matrices`(1), and by {prf:ref}`prop-polynomial-invertible-matrices`(2) the set in (2) is $S$.

If the algorithm in the last statement existed, one could apply it to $n$, $N$, and the matrices $M_0-3aE,M_1,\dots,M_N$, which are computed
from $a$. So $S$ would be computable by {prf:ref}`prop-computable-set-closure`(3), and this is not the case.
:::

By (1) all matrices of the family are invertible over the field of the rational numbers. So the question that is undecidable concerns only
the existence of an integral inverse.

(sec-conditions-subgroups-infinite-index)=
## Conditions given by subgroups of infinite index

Let $\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$ be a homomorphism, and let $w\in\mathbb{Z}^d$. If $B$ is the kernel of a coordinate function
$y_j$, the condition $\psi(w)\in B$ says that a certain linear combination of the entries of the matrix of $\psi$ is $0$. All coefficients
are coordinates of $w$, and the entries belong to the same coordinate $y_j$. The kernel of $y_0+y_j$ makes it possible to compare entries
that belong to the two coordinates $y_0$ and $y_j$. The next example shows how this is used.

:::{prf:example} Squares and surjective homomorphisms
:label: ex-squares-and-epimorphisms

Let $e_0,\dots,e_3$ be the standard basis of $\mathbb{Z}^4$, let $y_0,\dots,y_3\colon\mathbb{Z}^4\to\mathbb{Z}$ be the coordinate functions,
and let $a$ be an integer. We consider the following conditions on a homomorphism $\psi\colon\mathbb{Z}^4\to\mathbb{Z}^4$:

1. $\psi(e_0)$ belongs to $\ker y_1$, $\ker y_2$, and $\ker y_3$; $\psi(e_1)$ and $\psi(e_2)$ belong to $\ker y_0$ and $\ker y_3$; and
   $\psi(e_3)$ belongs to $\ker y_1$ and $\ker y_2$;
1. $\psi(e_1-3e_3)$ and $\psi(e_2-e_0)$ belong to $\ker(y_0+y_1)$, and $\psi(e_1-(3a-1)e_0)$ and $\psi(e_2-e_3)$ belong to $\ker(y_0+y_2)$.

The first condition says that $\psi(e_0)=(u,0,0,0)$, $\psi(e_1)=(0,p,q,0)$, $\psi(e_2)=(0,r,s,0)$, and $\psi(e_3)=(x,0,0,t)$ with integers
$u$, $p$, $q$, $r$, $s$, $x$, and $t$. Then the values of $y_0+y_1$ at the first two elements in (2) are $p-3x$ and $r-u$, and the values of
$y_0+y_2$ at the last two elements are $q-(3a-1)u$ and $s-x$. So the homomorphisms $\psi$ with the properties (1) and (2) are those for
which the coordinates of $\psi(e_0),\dots,\psi(e_3)$ are the rows of a matrix

$$
\begin{pmatrix}u&0&0&0\\0&3x&(3a-1)u&0\\0&u&x&0\\x&0&0&t\end{pmatrix}
$$

with $u,x,t\in\mathbb{Z}$. By {prf:ref}`prop-determinant-rules`(3) and {prf:ref}`lem-determinant-multiplication`(1), with $y=x$ and $z=au$,
its determinant is $ut\,\bigl(u^2+3(x^2-au^2)\bigr)$. This is also the determinant of $\psi$ ({prf:ref}`prop-determinant-transpose`). By
{prf:ref}`prop-determinant-endomorphism`(3) the homomorphism $\psi$ is surjective if and only if the determinant is $1$ or $-1$. This means
that $u$ and $t$ are $1$ or $-1$ and that $x^2=a$, by {prf:ref}`lem-determinant-multiplication`(3). So there is a surjective homomorphism
with the properties (1) and (2) if and only if $a$ is the square of an integer.

For $a=2$ there is no such homomorphism. For $u=x=t=1$ the determinant is $-2$, and $\psi(\mathbb{Z}^4)$ has the index $2$ in $\mathbb{Z}^4$
by {prf:ref}`thm-quotients-by-submodules-of-full-rank`(2) and (4).
:::

:::{prf:theorem} Epimorphisms that map given elements into given subgroups
:label: thm-primitive-constraints-undecidable

There are integers $d,k\geq1$, elements $w_1,\dots,w_k\in\mathbb{Z}^d$, and subgroups $B_1,\dots,B_k$ of $\mathbb{Z}^d$ with the following
properties. For $a\in\mathbb{N}$ let $w_1(a)=w_1+3ae_0$, where $e_0$ is the first vector of the standard basis, and let $w_i(a)=w_i$ for
$2\leq i\leq k$.

1. Every group $B_i$ is the kernel of a coordinate function $\mathbb{Z}^d\to\mathbb{Z}$ or of the sum of two different coordinate functions.
   So $\mathbb{Z}^d$ is the direct sum of $B_i$ and an infinite cyclic group.
1. For all $a\in\mathbb{N}$ and $1\leq i\leq k$ the element $w_i(a)$ belongs to a basis of $\mathbb{Z}^d$.
1. For every $a\in\mathbb{N}$ there is an injective homomorphism $\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$ with $\psi(w_i(a))\in B_i$ for
   $1\leq i\leq k$. Its image has a finite index in $\mathbb{Z}^d$.
1. The set of all $a\in\mathbb{N}$ for which there is a surjective homomorphism $\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$ with
   $\psi(w_i(a))\in B_i$ for $1\leq i\leq k$ is enumerable and not computable.

In particular, for this number $d$ no algorithm decides, for a finite list of pairs $(w,B)$ in which $w$ is an element of a basis of
$\mathbb{Z}^d$ and $B$ is a subgroup of $\mathbb{Z}^d$ that is given by finitely many generators, whether there is a surjective homomorphism
$\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$ with $\psi(w)\in B$ for all pairs $(w,B)$ of the list.
:::

:::{prf:proof}
Let $P$ be a polynomial as in {prf:ref}`cor-one-parameter-equation`(2). So the set $S$ of all $a\in\mathbb{N}$ for which $P(a,w)=0$ for some
$w\in\mathbb{Z}^s$ is enumerable and not computable. Let $n$, $N$, $c_{ij}$, $c_{ijv}$, and the matrices $Y_a(u,x)$ be those of
{prf:ref}`prop-polynomial-invertible-matrices` for $P$. Let $d=1+n+N$. In this proof the indices $i$ and $j$ run from $1$ to $n$, and $v$
and $v'$ run from $1$ to $N$.

*The conditions.* Let $a\in\mathbb{N}$. We consider the following conditions on a homomorphism $\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$:

- (i) $\psi(e_0)\in\ker y_l$ for $1\leq l\leq n+N$; $\psi(e_i)\in\ker y_0$ and $\psi(e_i)\in\ker y_{n+v}$ for all $i$ and $v$; and
  $\psi(e_{n+v})\in\ker y_i$ for all $v$ and $i$;
- (ii) $\psi(w_{ij}(a))\in\ker(y_0+y_j)$ for all $i$ and $j$, where

  $$
  w_{ij}(a)=e_i-c_{ij}e_0-\sum_vc_{ijv}e_{n+v}+3\varepsilon_{ij}ae_0
  $$

  with $\varepsilon_{11}=1$ and $\varepsilon_{ij}=0$ for $(i,j)\neq(1,1)$.

These are finitely many conditions $\psi(w)\in B$. Their number does not depend on $a$. Only $w_{11}(a)$ depends on $a$, and it is the sum
of $w_{11}(0)$ and $3ae_0$. We number the conditions such that the one for $w_{11}(a)$ is the first. This defines $k$, the elements
$w_1,\dots,w_k$, and the subgroups $B_1,\dots,B_k$.

(1) The subgroups are kernels of functions $y_l$ with $0\leq l\leq n+N$ and of functions $y_0+y_j$ with $1\leq j\leq n$. Let $l=j$ in the
second case. The function has the value $1$ at $e_l$, so $\mathbb{Z}^d$ is the direct sum of the kernel and $\mathbb{Z}e_l$.

(2) The elements in (i) belong to the standard basis. The coordinate of $w_{ij}(a)$ at $e_i$ is $1$. So $w_{ij}(a)$ and the vectors $e_l$
with $l\neq i$ form a basis.

*The homomorphisms with these properties.* The condition (i) says that there are integers $u$, $m_{ij}$, $x_v$, and $\delta_{vv'}$ with

$$
\psi(e_0)=ue_0,\qquad\psi(e_i)=\sum_jm_{ij}e_j,\qquad\psi(e_{n+v})=x_ve_0+\sum_{v'}\delta_{vv'}e_{n+v'}.
$$ (eq-shape-of-constrained-homomorphism)

In this case the values of $y_0+y_j$ at $\psi(e_i)$, $\psi(e_0)$, and $\psi(e_{n+v})$ are $m_{ij}$, $u$, and $x_v$. So the condition (ii)
for the pair $(i,j)$ says that

$$
m_{ij}=c_{ij}u+\sum_vc_{ijv}x_v-3\varepsilon_{ij}au.
$$

Hence $\psi$ satisfies (i) and (ii) if and only if it has the form {eq}`eq-shape-of-constrained-homomorphism` with $(m_{ij})=Y_a(u,x)$. The
integers $u$, $x_v$, and $\delta_{vv'}$ can be chosen arbitrarily. The rows of the matrix

$$
\begin{pmatrix}u&0&0\\0&Y_a(u,x)&0\\x&0&\Delta\end{pmatrix},
$$

where $x$ stands for the column with the entries $x_1,\dots,x_N$ and $\Delta=(\delta_{vv'})$, are the coordinates of
$\psi(e_0),\dots,\psi(e_{d-1})$. By {prf:ref}`prop-determinant-rules`(3) and {prf:ref}`prop-determinant-transpose` we have

$$
\det\psi=u\cdot\det Y_a(u,x)\cdot\det\Delta.
$$ (eq-determinant-of-constrained-homomorphism)

(3) Let $u=1$ and $x=0$, and let $\Delta$ be the identity matrix. Then $\det\psi=\det Y_a(1,0)\neq0$ by
{prf:ref}`prop-polynomial-invertible-matrices`(1). So $\psi$ is injective by {prf:ref}`prop-determinant-endomorphism`(3). The image is
generated by the $d$ elements $\psi(e_0),\dots,\psi(e_{d-1})$, and its index is $|\det\psi|$ by
{prf:ref}`thm-quotients-by-submodules-of-full-rank`(2) and (4).

(4) By {prf:ref}`prop-determinant-endomorphism`(3) the homomorphism $\psi$ is surjective if and only if $\det\psi$ is $1$ or $-1$. Suppose
that there is a surjective $\psi$ with the properties (i) and (ii). By {eq}`eq-determinant-of-constrained-homomorphism` the integers $u$ and
$\det Y_a(u,x)$ are $1$ or $-1$, and $a\in S$ by {prf:ref}`prop-polynomial-invertible-matrices`(2). Conversely, let $a\in S$. By
{prf:ref}`prop-polynomial-invertible-matrices`(2) there is $x\in\mathbb{Z}^N$ with $Y_a(1,x)\in\operatorname{GL}_n(\mathbb{Z})$. The
homomorphism {eq}`eq-shape-of-constrained-homomorphism` for $u=1$, this $x$, and the identity matrix $\Delta$ satisfies (i) and (ii), and it
is surjective. So the set in (4) is $S$.

*The last statement.* The groups $B_i$ are finitely generated, and the list of the pairs $(w_i(a),B_i)$ is computed from $a$. If the
algorithm existed, $S$ would be computable by {prf:ref}`prop-computable-set-closure`(3).
:::

The algorithm of {prf:ref}`thm-epimorphism-inequations` decides whether there is a surjective homomorphism from a finitely presented group
onto $\mathbb{Z}^d$ with prescribed values at finitely many elements, and by {prf:ref}`rem-finite-index-conditions` it also treats
conditions $\psi(w)\in B$ for subgroups $B$ of finite index. By {prf:ref}`thm-primitive-constraints-undecidable` this cannot be extended to
subgroups of infinite index, not even for a fixed target, a fixed source, and a fixed number of conditions, and not even if the quotients
$\mathbb{Z}^d/B$ are infinite cyclic. The difficulty lies in the requirement that $\psi$ is surjective. Without it the conditions of the
theorem form a system of homogeneous linear equations for the entries of a matrix, which has the solution $\psi=0$. By item (3) there are
also injective solutions.

The subgroups $B_i$ belong to a larger class of subsets of a group, which are used as constraints for the variables of equations.

:::{prf:definition} Rational subsets of a group
:label: def-rational-subset

Let $G$ be a group, and let $\Sigma$ be a finite subset of $G$ such that every element of $G$ is a product of elements of $\Sigma$, where
the empty product is $1$. Let $\pi\colon\Sigma^*\to G$ be the map that assigns to a word the product of its letters in $G$. A subset $R$ of
$G$ is *rational* with respect to $\Sigma$ if there is a regular language $L$ over $\Sigma$ with $R=\pi[L]$.
:::

:::{prf:corollary} Equations with rational constraints
:label: cor-rational-constraints-undecidable

There are integers $d,k\geq1$ and subgroups $R_1,\dots,R_k$ of $\mathbb{Z}^d$ that are rational subsets with respect to every finite set
$\Sigma$ as in {prf:ref}`def-rational-subset`, and for every $a\in\mathbb{N}$ there are $k$ equations over $\mathbb{Z}^d$ in the variables
$z_1,\dots,z_{d+k}$ of the form

$$
z_1^{\omega_{i1}}\cdots z_d^{\omega_{id}}\,z_{d+i}^{-1}=1\qquad(1\leq i\leq k)
$$

with integers $\omega_{ij}$, such that the following holds. The number $\omega_{11}$ is $3a+\omega$ for an integer $\omega$ that does not
depend on $a$, and the other exponents do not depend on $a$. The set of all $a\in\mathbb{N}$ for which these equations have a solution
$(h_1,\dots,h_{d+k})\in(\mathbb{Z}^d)^{d+k}$ with the properties

1. $h_{d+i}\in R_i$ for $1\leq i\leq k$;
1. $h_1,\dots,h_d$ generate $\mathbb{Z}^d$

is enumerable and not computable.
:::

:::{prf:proof}
Let $d$, $k$, $w_i(a)$, and $B_i$ be those of {prf:ref}`thm-primitive-constraints-undecidable`, let $R_i=B_i$, and let $\omega_{ij}$ be the
coordinate of $w_i(a)$ at $e_{j-1}$. The number $\omega_{11}$ is the coordinate of $w_1(a)=w_1+3ae_0$ at $e_0$. So the exponents depend on
$a$ in the way that is stated. The tuples $(h_1,\dots,h_d)\in(\mathbb{Z}^d)^d$ correspond to the homomorphisms
$\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$ with $\psi(e_{j-1})=h_j$ for $1\leq j\leq d$. In the additive notation of $\mathbb{Z}^d$ the value
of $z_1^{\omega_{i1}}\cdots z_d^{\omega_{id}}$ is $\sum_j\omega_{ij}h_j=\psi(w_i(a))$. So a tuple $(h_1,\dots,h_{d+k})$ is a solution of the
equations if and only if $h_{d+i}=\psi(w_i(a))$ for $1\leq i\leq k$. It has the properties (1) and (2) if and only if, in addition,
$\psi(w_i(a))\in B_i$ for all $i$ and $\psi$ is surjective. Hence the set in question is the one of
{prf:ref}`thm-primitive-constraints-undecidable`(4).

It remains to show that every subgroup $B$ of $\mathbb{Z}^d$ is rational with respect to $\Sigma$. By
{prf:ref}`thm-submodules-of-free-modules-over-pid`(1) the group $B$ is generated by finitely many elements $b_1,\dots,b_l$. Let
$F\subseteq\Sigma^*$ be a finite set of words that contains, for $1\leq i\leq l$, a word $\beta_i$ with $\pi(\beta_i)=b_i$ and a word
$\beta'_i$ with $\pi(\beta'_i)=-b_i$, and no other words. By {prf:ref}`prop-regular-concatenation-star`(2) and (1) the languages $F$ and
$F^*$ are regular. The set $\pi[F^*]$ consists of the finite sums of elements $b_i$ and $-b_i$. So it is $B$.
:::

Without the property (2) every one of these systems has the solution $h_1=\dots=h_{d+k}=0$. So the undecidability comes from the requirement
that the values of given variables generate the group. If the constraints are given by a homomorphism to a finite group, an algorithm
decides whether there is a solution with this property ({prf:ref}`thm-equations-generating-solution`).

(sec-images-of-bounded-index)=
## Images of bounded index

Let $H$ be a finitely presented virtually abelian group. We now replace the condition that $\psi\colon\mathbb{Z}^n\to H$ is surjective by
the weaker one that the image has at most a given index in $H$. If only values $\psi(w)$ of finitely many elements $w\in\mathbb{Z}^n$ are
prescribed, the existence of $\psi$ is still decidable, because $H$ has only finitely many subgroups of at most this index, and
{prf:ref}`thm-epimorphism-word-values` can be applied to each of those that contain the prescribed values. The equations of the next theorem
are different: they also contain elements of $H$ that do not belong to the image. Conjugation by such an element can act on the image as a
reflection, and an equation can say that $\psi(w)$ is fixed by it. In this way the subgroups $B_i$ of
{prf:ref}`thm-primitive-constraints-undecidable` are expressed by equations.

:::{prf:theorem} Solutions that generate a subgroup of bounded index
:label: thm-bounded-index-undecidable

There are a group $H$, extension data for $H$, integers $\nu,n,m\geq1$, and mixed words $v_0,v_1,\dots,v_m$ over $H$ in the variables
$z_1,\dots,z_n$ with the following properties. For $a\in\mathbb{N}$ let $\mathcal{E}_a$ be the list of the equations

$$
v_0^{3a}v_1=1,\qquad v_2=1,\quad\dots,\quad v_m=1.
$$

1. The group $H$ is torsion-free, and it is isomorphic to a crystallographic group.
1. Let $a\in\mathbb{N}$, let $(h_1,\dots,h_n)\in H^n$ be a solution of $\mathcal{E}_a$, and let $J$ be the subgroup of $H$ that is generated
   by $h_1,\dots,h_n$. The elements $h_1,\dots,h_n$ commute with each other, and the index of $J$ in $H$ is infinite or a multiple of $\nu$.
   If it is $\nu$, then $J$ is a free abelian group with the basis $h_1,\dots,h_n$.
1. For every $a\in\mathbb{N}$ there is a solution of $\mathcal{E}_a$ whose entries generate a subgroup of finite index in $H$.
1. The set of all $a\in\mathbb{N}$ for which there is a solution of $\mathcal{E}_a$ whose entries generate a subgroup of index at most $\nu$
   in $H$ is enumerable and not computable.

In particular, for these $H$, $\nu$, and $n$, no algorithm decides for a finite list of equations over $H$ in $n$ variables whether there is
a homomorphism $\psi\colon\mathbb{Z}^n\to H$ with $[H:\psi(\mathbb{Z}^n)]\leq\nu$ such that the images of the vectors of the standard basis
form a solution of these equations. Neither does an algorithm decide whether there is an injective homomorphism with these properties.
:::

:::{prf:proof}
Let $d$, $k$, $w_i$, $w_i(a)$, and $B_i$ be those of {prf:ref}`thm-primitive-constraints-undecidable`, and let $A=\mathbb{Z}^d$.

*The group.* Let $Q$ be the group of all automorphisms of $A$ that permute the elements of the set $\{e_0,-e_0,\dots,e_{d-1},-e_{d-1}\}$.
These are the *signed permutations* of the basis. An element of $Q$ is determined by the images of $e_0,\dots,e_{d-1}$, so $Q$ is finite,
and it acts faithfully on $A$.

For every $i$ there is an element $q_i\in Q$ with

$$
B_i=\{l\in A:q_il=l\}.
$$ (eq-fixed-lattice-of-signed-permutation)

If $B_i=\ker y_j$, let $q_i$ be the automorphism that maps $e_j$ to $-e_j$ and fixes the other vectors of the basis. Then
$q_il-l=-2y_j(l)e_j$ for $l\in A$. If $B_i=\ker(y_j+y_{j'})$ with $j\neq j'$, let $q_i$ be the automorphism that maps $e_j$ to $-e_{j'}$ and
$e_{j'}$ to $-e_j$ and fixes the other vectors of the basis. Then $q_il-l=-(y_j(l)+y_{j'}(l))(e_j+e_{j'})$ for $l\in A$. In both cases
{eq}`eq-fixed-lattice-of-signed-permutation` follows.

Let $X$, $L=A\oplus\mathbb{Z}[X]$, $H$, $\tilde r$, and $\beta$ be as in {prf:ref}`thm-torsion-free-crystallographic` for the group $Q$ and
the module $A$. So $X$ is a finite set on which $Q$ acts, and $\mathbb{Z}[X]\subseteq\mathbb{Q}[X]$ are the free abelian group and the
vector space over $\mathbb{Q}$ with the basis $X$. The elements of $H$ are triples $(l,b,q)$ with $l\in A$, $b\in\mathbb{Q}[X]$, and $q\in
Q$. The elements $(l,b,1)$ of $H$ form a normal subgroup that we identify with $L$, and $H/L$ is isomorphic to $Q$. The group $Q$ acts on
$L$ in the basis that consists of $e_0,\dots,e_{d-1}$ and the elements of $X$ by integral matrices. Together with $\beta$ they form
extension data, whose group $L\times_\beta Q$ is isomorphic to $H$ by {prf:ref}`thm-torsion-free-crystallographic`(2). Let $\nu=|Q|=[H:L]$,
and let $n=d+|X|$ be the rank of $L$. By {prf:ref}`thm-torsion-free-crystallographic`(2) and (3) the group $H$ is torsion-free and
isomorphic to a crystallographic group. This is (1). For $g=(l,b,q)\in H$ and $l'\in L$ the multiplication in the semidirect product
$(A\oplus\mathbb{Q}[X])\rtimes Q$ gives

$$
gl'g^{-1}=ql'.
$$ (eq-conjugation-by-lifts)

Let $s_i=(0,\tilde r(q_i),q_i)\in H$ for $1\leq i\leq k$.

*The equations.* Let $\xi_1,\dots,\xi_{n-d}$ be the elements of $X$. For $w\in A$ let $w[z]$ be the mixed word

$$
w[z]=z_1^{y_0(w)}z_2^{y_1(w)}\cdots z_d^{y_{d-1}(w)}.
$$

We consider the following equations, in which the elements $e_j$ and $\xi_j$ of $L$ are regarded as elements of $H$:

- (i) $(s_1z_1s_1^{-1}z_1^{-1})^{3a}\,s_1\,w_1[z]\,s_1^{-1}\,w_1[z]^{-1}=1$;
- (ii) $s_i\,w_i[z]\,s_i^{-1}\,w_i[z]^{-1}=1$ for $2\leq i\leq k$;
- (iii) $z_i\,e_j\,z_i^{-1}\,e_j^{-1}=1$ for $1\leq i\leq d$ and $0\leq j\leq d-1$;
- (iv) $z_{d+i}\,\xi_i^{-1}=1$ for $1\leq i\leq n-d$.

The first one has the form $v_0^{3a}v_1=1$, and the others do not depend on $a$. We number them as $v_2=1,\dots,v_m=1$. This defines the
lists $\mathcal{E}_a$.

*The solutions.* Let $h=(h_1,\dots,h_n)\in H^n$. If $h_i=(l,b,q)$ with $i\leq d$, then the equations (iii) for $i$ say that $qe_j=e_j$ for
all $j$, by {eq}`eq-conjugation-by-lifts`. This means that $q=1$, because $Q$ acts faithfully on $A$. So $h$ is a solution of (iii) and (iv)
if and only if $h_1,\dots,h_d\in L$ and $h_{d+i}=\xi_i$ for $1\leq i\leq n-d$.

Let $h$ be of this kind. Then all entries of $h$ belong to the abelian group $L$. We write $L$ additively. There are homomorphisms
$\psi\colon A\to A$ and $\psi'\colon A\to\mathbb{Z}[X]$ with $h_{j+1}=\psi(e_j)+\psi'(e_j)$ for $0\leq j\leq d-1$. For $w\in A$ the value of
the word $w[z]$ at $h$ is $\psi(w)+\psi'(w)$. By {eq}`eq-conjugation-by-lifts` the value of $s_iw_i[z]s_i^{-1}w_i[z]^{-1}$ at $h$ is
$q_il-l$ for $l=\psi(w_i)+\psi'(w_i)$. In the same way the value of the left side of (i) is

$$
3a(q_1h_1-h_1)+(q_1l-l)=q_1(3ah_1+l)-(3ah_1+l)\qquad\text{with }l=\psi(w_1)+\psi'(w_1).
$$

Since $h_1=\psi(e_0)+\psi'(e_0)$, we have $3ah_1+l=\psi(w_1(a))+\psi'(w_1(a))$. So $h$ satisfies (i) and (ii) if and only if $q_i$ fixes
$\psi(w_i(a))+\psi'(w_i(a))$ for $1\leq i\leq k$. The group $Q$ maps $A$ to $A$ and $\mathbb{Z}[X]$ to $\mathbb{Z}[X]$. Hence, by
{eq}`eq-fixed-lattice-of-signed-permutation`, $h$ is a solution of $\mathcal{E}_a$ if and only if

$$
\psi(w_i(a))\in B_i\quad\text{and}\quad q_i\psi'(w_i(a))=\psi'(w_i(a))\qquad(1\leq i\leq k).
$$ (eq-solutions-of-reflection-equations)

(2) Let $h$ be a solution. We have seen that its entries commute with each other. The subgroup $J$ is contained in $L$, and it contains
$\mathbb{Z}[X]$ because of (iv). So $J=\psi(A)\oplus\mathbb{Z}[X]$, and by {prf:ref}`thm-lagrange`(2)

$$
[H:J]=[H:L]\cdot[L:J]=\nu\cdot[A:\psi(A)].
$$ (eq-index-of-solution)

So the index is infinite or a multiple of $\nu$. If it is $\nu$, then $J=L$ is a free abelian group of rank $n$ that is generated by the $n$
elements $h_1,\dots,h_n$. So these elements form a basis of $J$ by {prf:ref}`prop-bases-of-free-modules`(2).

(3) By {prf:ref}`thm-primitive-constraints-undecidable`(3) there is a homomorphism $\psi\colon A\to A$ with $\psi(w_i(a))\in B_i$ for all
$i$ such that $\psi(A)$ has a finite index in $A$. Let $\psi'=0$. The corresponding tuple $h$ with the entries $h_{j+1}=\psi(e_j)$ for
$0\leq j\leq d-1$ and $h_{d+i}=\xi_i$ for $1\leq i\leq n-d$ satisfies {eq}`eq-solutions-of-reflection-equations`, and by
{eq}`eq-index-of-solution` its entries generate a subgroup of finite index.

(4) If the entries of a solution generate a subgroup of index at most $\nu$, then $[A:\psi(A)]=1$ by {eq}`eq-index-of-solution`. So $\psi$
is surjective, and it satisfies $\psi(w_i(a))\in B_i$ for all $i$ by {eq}`eq-solutions-of-reflection-equations`. Conversely, if there is a
surjective homomorphism $\psi$ with this property, then the solution $h$ that belongs to $\psi$ and $\psi'=0$ generates a subgroup of index
$\nu$. So the set in (4) is the set of {prf:ref}`thm-primitive-constraints-undecidable`(4).

*The last statements.* Let $\psi_0\colon\mathbb{Z}^n\to H$ be a homomorphism for which the images $h_1,\dots,h_n$ of the vectors of the
standard basis form a solution of $\mathcal{E}_a$. Its image is $J$. If $[H:J]\leq\nu$, then $\psi_0$ is injective by (2). Conversely, every
solution $(h_1,\dots,h_n)$ of $\mathcal{E}_a$ arises from such a homomorphism, since the entries commute. So each of the two properties in
the last statements holds for the list $\mathcal{E}_a$ if and only if $a$ belongs to the set in (4). The list $\mathcal{E}_a$ is computed
from $a$. So if one of the two algorithms existed, the set in (4) would be computable by {prf:ref}`prop-computable-set-closure`(3).
:::

By item (2) the entries of a solution always commute. So the theorem also holds for homomorphisms from the free group of rank $n$ to $H$ in
the place of those from $\mathbb{Z}^n$, except for the statement on injective homomorphisms. For the bound $1$ in the place of $\nu$ the
problem is decidable for all finitely presented virtually abelian groups $H$, by {prf:ref}`thm-equations-generating-solution`. If $H$ is
allowed to have elements of finite order, the group $A\rtimes Q$ with the elements $s_i=(0,q_i)$ and $n=d$ can be used in the proof. The
equations (iv) are then left out, and the rest of the argument does not change.

:::{prf:corollary} The least index of an image
:label: cor-least-index-undecidable

1. Let $d$, $k$, $w_i(a)$, and $B_i$ be as in {prf:ref}`thm-primitive-constraints-undecidable`. For $a\in\mathbb{N}$ let $\iota(a)$ be the
   least index $[\mathbb{Z}^d:\psi(\mathbb{Z}^d)]$ for the injective homomorphisms $\psi\colon\mathbb{Z}^d\to\mathbb{Z}^d$ with
   $\psi(w_i(a))\in B_i$ for $1\leq i\leq k$. Then $\iota\colon\mathbb{N}\to\mathbb{N}$ is not computable.
1. Let $H$, $\nu$, and $\mathcal{E}_a$ be as in {prf:ref}`thm-bounded-index-undecidable`. For $a\in\mathbb{N}$ let $\iota'(a)$ be the least
   finite index in $H$ of a subgroup that is generated by the entries of a solution of $\mathcal{E}_a$. Then
   $\iota'\colon\mathbb{N}\to\mathbb{N}$ is not computable.

In particular, there is no algorithm that computes, for extension data for a group $H$ and a finite list of equations over $H$, the least
finite index of a subgroup that is generated by the entries of a solution, not even under the assumption that there is a solution whose
entries generate a subgroup of finite index.
:::

:::{prf:proof}
(1) The image of an injective homomorphism $\mathbb{Z}^d\to\mathbb{Z}^d$ has a finite index by {prf:ref}`prop-determinant-endomorphism`(3)
and {prf:ref}`thm-quotients-by-submodules-of-full-rank`(2) and (4). So $\iota(a)$ is defined by
{prf:ref}`thm-primitive-constraints-undecidable`(3). We have $\iota(a)=1$ if and only if there is an injective and surjective homomorphism
with the given property. By {prf:ref}`prop-determinant-endomorphism`(3) every surjective homomorphism $\mathbb{Z}^d\to\mathbb{Z}^d$ is
injective. So $\{a\in\mathbb{N}:\iota(a)=1\}$ is the set of {prf:ref}`thm-primitive-constraints-undecidable`(4), which is not computable. If
$\iota$ were computable, this set would be computable by {prf:ref}`prop-computable-set-closure`(1) and (3).

(2) By {prf:ref}`thm-bounded-index-undecidable`(3) the number $\iota'(a)$ is defined, and $\{a\in\mathbb{N}:\iota'(a)\leq\nu\}$ is the set
of {prf:ref}`thm-bounded-index-undecidable`(4). It would be computable if $\iota'$ were computable.

The last statement follows from (2), because $\mathcal{E}_a$ is computed from $a$, and because the assumption holds for all lists
$\mathcal{E}_a$.
:::

For the group $H$ and the equations that are constructed in the proof of {prf:ref}`thm-bounded-index-undecidable` the two functions are
related by $\iota'(a)=\nu\,\iota(a)$, because of {eq}`eq-index-of-solution`. Without equations the least finite index of the image of a
homomorphism from a finitely presented group to a finitely presented virtually abelian group can be computed if there is an image of finite
index (compare {prf:ref}`thm-largest-image`).

% history

Remeslennikov proved in 1979 that no algorithm decides whether a system of linear equations with integral coefficients in $n^2$ unknowns has
an integral solution $(x_{ij})$ with $\det(x_{ij})=\pm1$ (Lemma 1, p. 762 of {cite}`Remeslennikov1979`). He called this the problem of
finding invertible solutions. He reduced Hilbert's tenth problem to it, and he expressed a product $xy=z$ by the determinant of the matrix
in {prf:ref}`lem-determinant-multiplication` with $u=1$. In his proof the size of the matrix grows with the number of the polynomial
equations. He used the lemma to show that no algorithm decides for two finite presentations of nilpotent commutative rings of a class
$c\geq2$ whether the second ring is a homomorphic image of the first, and he stated that the same holds for nilpotent groups and for
nilpotent Lie rings (Theorem, p. 762 of {cite}`Remeslennikov1979`). That Hilbert's tenth problem has no algorithmic solution, and that there
is even a single polynomial equation with parameters for which no algorithm decides at which values of the parameters it can be solved,
follows from results of Davis, Putnam, Robinson, and Matiyasevich (pp. 2–4 of {cite}`Matijasevic1971`). Their history is told on the page on
Diophantine sets ([](#sec-diophantine-sets)).

Friedl and Löh met a problem of the same kind in 2021. They ask for an algorithm that decides for integral matrices of the size $d\times N$
whether some matrix in the set of all sums of one of them with integral linear combinations of the others has columns that generate
$\mathbb{Z}^d$. They note that there is no such algorithm in general, with reference to Remeslennikov, and they give one for $d=1$ (Question
4.1 and Proposition 4.2, p. 69 of {cite}`FriedlLoeh2021`). They reduced the epimorphism problem for virtually abelian targets to problems of
this kind, and because of the similarity with the problem of Remeslennikov they conjectured that it is undecidable (Conjecture 1.5, p. 62 of
{cite}`FriedlLoeh2021`). The conjecture is false by {prf:ref}`thm-epimorphism-virtually-abelian`, whose history is told on the page on
epimorphisms ([](#sec-epimorphisms-virtually-abelian)).

Equations with rational constraints on the variables have been studied for several classes of groups, among them free groups, virtually free
groups, and hyperbolic groups (Section 1 of {cite}`Levine2023`). For virtually abelian groups Levine showed in 2023 that the solutions of a
system of equations with rational constraints, written as words in a suitable normal form, form an EDT0L language, and that a system that
generates this language can be constructed in nondeterministic quadratic space (Theorem B of {cite}`Levine2023`).
{prf:ref}`def-rational-subset` is taken from this paper (Definition 2.1 of {cite}`Levine2023`).

{prf:ref}`thm-primitive-constraints-undecidable`, its consequence for rational constraints
({prf:ref}`cor-rational-constraints-undecidable`), {prf:ref}`thm-bounded-index-undecidable`, and the impossibility of computing the least
index ({prf:ref}`cor-least-index-undecidable`) are due to Lupini. They come from a preprint of 2026 on epimorphisms onto virtually abelian
groups, which has not been refereed (Theorems 10.1 and 10.2, pp. 35–39 of {cite}`LupiniEpimorphism2026`). The preprint also contains the
version of the determinant with the additional variable $u$, which makes all conditions homogeneous. The torsion-free group in the second
theorem is that of {prf:ref}`thm-torsion-free-crystallographic`.

The proofs on this page follow the preprint, with two main changes. The preprint computes the value of the polynomial by a sequence of
additions and multiplications, and stores the intermediate results. Here the values of all monomials up to a certain degree are stored. The
preprint states the linear equations between the stored numbers as conditions on $\psi$, while here they are encoded in diagonal entries of
the matrix. For this reason there are always solutions whose image has a finite index, as is stated in item (3) of the two theorems, and the
least index is a function with finite values. {prf:ref}`cor-undecidable-invertible-matrices` states a step of the proof separately.
{prf:ref}`ex-squares-and-epimorphisms` is not in the preprint.

% formalisation-note

The undecidability theorems of this page are not covered by Mathlib or by Tau Ceti. Mathlib contains some of the facts on which they rest:
the formula for the determinant of a matrix with two rows, in `Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean`, and the theorem that
the index of a subgroup of full rank in a free abelian group is the absolute value of a determinant, in
`Mathlib/LinearAlgebra/FreeModule/Finite/CardQuotient.lean`. The file `Mathlib/Computability/DFA.lean` contains the definition of regular
languages.
