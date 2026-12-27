(sec-totally-unimodular-matrices)=
# Totally unimodular and totally nonnegative matrices

A matrix is totally unimodular if all its minors, the determinants of its square submatrices, are $0$, $1$, or $-1$, and totally
nonnegative if all its minors are $\geq0$. The two classes stand on one page because both are defined by a condition on all minors. Total
unimodularity explains why many systems of linear equations and inequalities with integral coefficients have integral solutions: Cramer's
rule divides by a determinant, which is $1$ or $-1$ here. The main example is the matrix that records where the arrows of a quiver begin
and end. For instance, the matrix with the columns $(1,-1,0)$, $(0,1,-1)$, and $(-1,0,1)$ is totally unimodular, but the matrix with the
columns $(1,1,0)$, $(0,1,1)$, and $(1,0,1)$ is not, since its determinant is $2$. Total nonnegativity depends on the order of the rows
and columns, and it is inherited by products. Pascal's triangle is an example. Sums of minors, without a condition on the single minors,
lead to an algorithm for determinants that needs no divisions ([](#sec-hessenberg-matrices-and-division-free-determinants)).

This page contains totally unimodular matrices ({prf:ref}`def-totally-unimodular-matrix`) and the operations that preserve them
({prf:ref}`prop-operations-on-totally-unimodular-matrices`), the incidence matrices of quivers and graphs and the interval matrices
({prf:ref}`thm-total-unimodularity-of-incidence-matrices`), and the integrality of solutions
({prf:ref}`thm-hoffman-kruskal-theorem`); and totally nonnegative matrices ({prf:ref}`def-totally-nonnegative-matrix`) with the
operations on them ({prf:ref}`prop-operations-on-totally-nonnegative-matrices`) and Vandermonde matrices and Pascal matrices as
examples ({prf:ref}`prop-vandermonde-and-pascal-matrices-totally-nonnegative`).

**Conventions.** On this page $R$ is a commutative ring with unit element, which may be the zero ring. Each statement says what
else it assumes. The notation for matrices is that of the page Determinants ([](#sec-determinants)). In particular the determinant
of the matrix with no rows and no columns is $1$. An integer also stands for the corresponding multiple of the unit element of $R$. For
arbitrary sets $I$ and $J$ an $I\times J$ matrix over $R$ is a family $A=(a_{ij})_{i\in I,\,j\in J}$ of elements of $R$. Its rows are
indexed by $I$ and its columns by $J$, and its transpose $A^{\mathsf T}$ is the $J\times I$ matrix with the entry $a_{ij}$ in row $j$ and
column $i$. For $I=\{1,\dots,m\}$ and $J=\{1,\dots,n\}$ these are the matrices in $M_{m,n}(R)$. The matrix $E_{ij}\in M_n(R)$ has the
entry $1$ in row $i$ and column $j$, and all its other entries are $0$. Inequalities between vectors in $\mathbb{R}^n$ hold for every
coordinate.

(sec-total-unimodularity)=
## Totally unimodular matrices

:::{prf:definition} Totally unimodular matrix
:label: def-totally-unimodular-matrix

Let $I$ and $J$ be sets, and let $A=(a_{ij})$ be an $I\times J$ matrix over $R$. For an integer $k\geq0$ and maps
$f\colon\{1,\dots,k\}\to I$ and $g\colon\{1,\dots,k\}\to J$ let

$$
A[f,g]=(a_{f(r)g(s)})_{1\leq r,s\leq k}\in M_k(R).
$$

The matrix $A$ is *totally unimodular* if $\det A[f,g]\in\{0,1,-1\}$ for all $k\geq0$ and all injective maps $f$ and $g$.
:::

The sets $I$ and $J$ may be infinite, but only finite submatrices matter. Another order of the chosen rows or columns changes the
determinant at most by the sign, so $I$ and $J$ need no order. A totally unimodular matrix that is square and finite has determinant $0$,
$1$, or $-1$. Over the zero ring and over the fields with two and with three elements every matrix is totally unimodular.

:::{prf:proposition} Operations on totally unimodular matrices
:label: prop-operations-on-totally-unimodular-matrices

Let $A=(a_{ij})$ be an $I\times J$ matrix over $R$, with arbitrary sets $I$ and $J$.

1. If $A$ is totally unimodular, then $\det A[f,g]\in\{0,1,-1\}$ for all $k\geq0$ and all maps $f\colon\{1,\dots,k\}\to I$ and
   $g\colon\{1,\dots,k\}\to J$, injective or not. In particular all entries of $A$ are $0$, $1$, or $-1$. Moreover, for all sets $I'$ and
   $J'$ and all maps $\varphi\colon I'\to I$ and $\psi\colon J'\to J$ the $I'\times J'$ matrix $(a_{\varphi(i)\psi(j)})$ is totally
   unimodular. So rows and columns of $A$ may be omitted, permuted, and repeated.
1. The matrix $A$ is totally unimodular if and only if $A^{\mathsf T}$ is totally unimodular.
1. If $A$ is totally unimodular and $(c_i)_{i\in I}$ and $(d_j)_{j\in J}$ are families with values in $\{0,1,-1\}$, then the matrix
   $(c_ia_{ij}d_j)$ is totally unimodular.
1. Let $L$ be a set that is disjoint from $I$, and let $B$ be an $L\times J$ matrix over $R$ in which every row has at most one entry
   different from $0$, and this entry is $1$ or $-1$. Let $C$ be the $(I\cup L)\times J$ matrix with the rows of $A$ and the rows of $B$.
   Then $C$ is totally unimodular if and only if $A$ is totally unimodular.
1. If $A$ is totally unimodular and $\varphi\colon R\to S$ is a homomorphism of commutative rings, then the matrix $(\varphi(a_{ij}))$
   over $S$ is totally unimodular. In particular a matrix with integral entries that is totally unimodular over $\mathbb{Z}$ is
   totally unimodular over every commutative ring.
:::

:::{prf:proof}
(1) If $f$ is not injective, then $A[f,g]$ has two equal rows, and its determinant is $0$ by
{prf:ref}`thm-determinant-alternating-form`(1). If $g$ is not injective, then there are two equal columns, and the determinant is $0$
as well. The remaining case is the definition. For $k=1$ we obtain the entries of $A$. If $A'=(a_{\varphi(i)\psi(j)})$, then
$A'[f',g']=A[\varphi\circ f',\psi\circ g']$ for all maps $f'\colon\{1,\dots,k\}\to I'$ and $g'\colon\{1,\dots,k\}\to J'$, and the
determinant of this matrix is $0$, $1$, or $-1$.

(2) The matrix $A^{\mathsf T}[g,f]$ is the transpose of $A[f,g]$, so the two have the same determinant by
{prf:ref}`prop-determinant-transpose`.

(3) By {prf:ref}`prop-determinant-rules`(1) the determinant for the new matrix and the maps $f$ and $g$ is the product of
$\det A[f,g]$ and of the elements $c_{f(r)}$ and $d_{g(s)}$ for $1\leq r,s\leq k$. All factors are $0$, $1$, or $-1$.

(4) If $C$ is totally unimodular, then $A$ is so by (1), since it consists of rows of $C$. Conversely, let $A$ be totally unimodular. We
show by induction on $k$ that $\det C[f,g]\in\{0,1,-1\}$ for all injective maps $f\colon\{1,\dots,k\}\to I\cup L$ and
$g\colon\{1,\dots,k\}\to J$. For $k=0$ the determinant is $1$. Let $k\geq1$. If all values of $f$ are in $I$, then $C[f,g]=A[f,g]$.
Otherwise there is $r$ with $f(r)\in L$. As $g$ is injective, the row $r$ of $C[f,g]$ has at most one entry different from $0$. If there
is none, the determinant is $0$. If there is one, it is $1$ or $-1$ and stands in a column $s$, and the Laplace expansion along the row
$r$ ({prf:ref}`thm-laplace-expansion`) shows that $\det C[f,g]$ is $1$ or $-1$ times the determinant of $C[f',g']$, where $f'$ and $g'$
are obtained from $f$ and $g$ by omission of the arguments $r$ and $s$. The maps $f'$ and $g'$ are injective, so the induction hypothesis
applies.

(5) By {prf:ref}`prop-determinant-rules`(2) the determinants for the new matrix are the images of the determinants for $A$. The
last statement is the case of the homomorphism $\mathbb{Z}\to S$.
:::

By (2) the statement (4) also holds for columns. So for $A\in M_{m,n}(R)$ the matrix $A$, the matrix $(A\ \ 1_m)$, and the matrix with the
rows of $A$ and the rows of $-1_n$ are all totally unimodular if one of them is. The converse of (5) fails: the matrix $(3)$ is not
totally unimodular over $\mathbb{Z}$, but its image in $\mathbb{Z}/2$ is.

:::{prf:theorem} Incidence matrices and interval matrices
:label: thm-total-unimodularity-of-incidence-matrices

1. Let $A=(a_{ij})$ be an $I\times J$ matrix over $\mathbb{Z}$ with entries in $\{0,1,-1\}$ in which every column has at most two
   entries different from $0$. Let $I$ be the union of two disjoint sets $I_1$ and $I_2$ with the following property: if $i\neq i'$ and
   $a_{ij}$ and $a_{i'j}$ are not $0$, then $i$ and $i'$ are in different sets $I_1$, $I_2$ if $a_{ij}=a_{i'j}$, and in the same set if
   $a_{ij}=-a_{i'j}$. Then $A$ is totally unimodular.
1. Let $Q$ be a quiver with the set of vertices $V(Q)$ and the set of arrows $A(Q)$. The *incidence matrix* of $Q$ is the
   $V(Q)\times A(Q)$ matrix over $\mathbb{Z}$ whose entry in row $v$ and column $a$ is $1$ if $v$ is the source of $a$ and not its target,
   $-1$ if $v$ is the target of $a$ and not its source, and $0$ otherwise. It is totally unimodular.
1. Let $G$ be a graph with the set of vertices $V(G)$ and the set of edges $E(G)$. The *incidence matrix* of $G$ is the
   $V(G)\times E(G)$ matrix over $\mathbb{Z}$ whose entry in row $v$ and column $e$ is $1$ if $v\in e$ and $0$ otherwise. It is totally
   unimodular if and only if $G$ is bipartite.
1. Let $I$ be a totally ordered set, and let $A=(a_{ij})$ be an $I\times J$ matrix over $\mathbb{Z}$ with entries in $\{0,1\}$ such
   that the entries $1$ of every column stand in consecutive rows: if $i<i'<i''$ and $a_{ij}=a_{i''j}=1$, then $a_{i'j}=1$. Then $A$ is
   totally unimodular.
:::

:::{prf:proof}
(1) We show by induction on $k$ that $\det A[f,g]\in\{0,1,-1\}$ for all injective maps $f\colon\{1,\dots,k\}\to I$ and
$g\colon\{1,\dots,k\}\to J$. For $k=0$ the determinant is $1$. Let $k\geq1$ and $B=A[f,g]$. If $B$ has a column with all entries $0$, then
$\det B=0$. If $B$ has a column with exactly one entry different from $0$, then this entry is $1$ or $-1$, and by the Laplace expansion
along this column ({prf:ref}`thm-laplace-expansion`) $\det B$ is $1$ or $-1$ times a determinant to which the induction hypothesis
applies.

In the remaining case every column of $B$ has exactly two entries different from $0$. Let $\eta_r=1$ if $f(r)\in I_1$ and $\eta_r=-1$ if
$f(r)\in I_2$. Let the two entries of the column $s$ be $b$ and $b'$, in the rows $r\neq r'$. Then $f(r)\neq f(r')$. If $b=b'$, then
$\eta_r=-\eta_{r'}$, and if $b=-b'$, then $\eta_r=\eta_{r'}$. In both cases $\eta_rb+\eta_{r'}b'=0$. So
$B^{\mathsf T}\eta=0$ for the vector $\eta=(\eta_1,\dots,\eta_k)$, which is not $0$ because $k\geq1$. By
{prf:ref}`cor-invertible-matrices`(2) and {prf:ref}`prop-determinant-transpose` $\det B=\det B^{\mathsf T}=0$.

(2) The column of a loop is $0$. The column of any other arrow has exactly two entries different from $0$, namely $1$ and $-1$. So (1)
applies with $I_1=V(Q)$ and $I_2=\varnothing$.

(3) Every column has exactly two entries different from $0$, and both are $1$. If $(V_1,V_2)$ is a bipartition of $G$, then (1) applies
with $I_1=V_1$ and $I_2=V_2$. Suppose that $G$ is not bipartite. By {prf:ref}`thm-bipartite-odd-cycles` there is a cycle
$(v_0,\dots,v_k)$ of odd length $k\geq3$ in $G$. Here $v_0=v_k$, and $v_1,\dots,v_k$ are pairwise different. Let $N$ be the incidence
matrix, and let $B=N[f,g]$ for the maps with $f(r)=v_r$ and $g(s)=v_{s-1}v_s$ for $1\leq r,s\leq k$. In the column $s$ of $B$ there is an
entry $1$ in the row $s$ and one in the row $s-1$, or in the row $k$ if $s=1$, and the other entries are $0$. We compute $\det B$ by the
Leibniz formula of {prf:ref}`def-determinant`. Let $\sigma\in S_k$ be a permutation such that the entry in row $\sigma(s)$ and
column $s$ is not $0$ for every $s$. Then $\sigma(s)$ is $s$ or the cyclic predecessor of $s$. If $\sigma(s)=s$ for some $s$, then for the
cyclic successor $s'$ of $s$ we have $\sigma(s')\neq s$, so $\sigma(s')=s'$. It follows that $\sigma$ is the identity. Otherwise $\sigma$
takes every $s$ to its cyclic predecessor. This is a cyclic permutation of $k$ elements, whose sign is $(-1)^{k-1}=1$ since $k$ is odd.
Hence $\det B=1+1=2$. By {prf:ref}`prop-operations-on-totally-unimodular-matrices`(1) $N$ is not totally unimodular.

(4) For $k=0$ the determinant is $1$. Let $k\geq1$, and let $f\colon\{1,\dots,k\}\to I$ and $g\colon\{1,\dots,k\}\to J$ be injective.
Another order of the rows changes the determinant of $A[f,g]$ at most by the sign, so we may assume that $f(1)<\dots<f(k)$. Then in every
column of $B=A[f,g]$ the entries $1$ stand in consecutive rows. For $r=1,\dots,k-1$, one after the other, we subtract the row $r+1$ of $B$
from the row $r$. This does not change the determinant ({prf:ref}`prop-determinant-rules`(1)). A column of $B$ with the entries $1$
in the rows $u,\dots,v$ becomes a column with the entry $1$ in row $v$, the entry $-1$ in row $u-1$ if $u\geq2$, and the entries $0$
elsewhere. A column $0$ does not change. So (1), with $I_1=\{1,\dots,k\}$ and $I_2=\varnothing$, shows that the new matrix is totally
unimodular, and $\det B\in\{0,1,-1\}$.
:::

By {prf:ref}`prop-operations-on-totally-unimodular-matrices`(5) the incidence matrix of a quiver is totally unimodular over every
commutative ring. The incidence matrix of a graph that is not bipartite is totally unimodular over $\mathbb{Z}/2$, but not over
$\mathbb{Z}$.

:::{prf:theorem} Integral solutions and the Hoffman–Kruskal theorem
:label: thm-hoffman-kruskal-theorem

Let $A\in M_{m,n}(\mathbb{Z})$. For $b\in\mathbb{Z}^m$ let $P(A,b)$ be the convex set $\{x\in\mathbb{R}^n:Ax\leq b\}$.

1. If $A$ is totally unimodular and $b\in\mathbb{Z}^m$, then every extreme point of $P(A,b)$ is in $\mathbb{Z}^n$.
1. Let $A$ be totally unimodular, and let $b\in\mathbb{Z}^m$. If $P(A,b)$ is not empty, then it contains a point of $\mathbb{Z}^n$.
   If $c_1,\dots,c_n$ are real numbers and the function $x\mapsto c_1x_1+\dots+c_nx_n$ attains a maximum on $P(A,b)$, then it attains this
   maximum at a point of $P(A,b)$ that is in $\mathbb{Z}^n$.
1. Let $A$ be totally unimodular, and let $b\in\mathbb{Z}^m$. If the equation $Ax=b$ has a solution $x\in\mathbb{R}^n$, then it has a
   solution $x\in\mathbb{Z}^n$. If it has a solution $x\in\mathbb{R}^n$ with $x\geq0$, then it has a solution $x\in\mathbb{Z}^n$ with
   $x\geq0$.
1. The matrix $A$ is totally unimodular if and only if for every $b\in\mathbb{Z}^m$ all extreme points of the convex set
   $\{x\in\mathbb{R}^n:x\geq0,\ Ax\leq b\}$ are in $\mathbb{Z}^n$.
:::

:::{prf:proof}
(1) Let $x$ be an extreme point of $P(A,b)$, and let $T$ be the set of the indices $i$ with $(Ax)_i=b_i$. Let $A_T$ be the matrix of the
rows of $A$ with the numbers in $T$. We claim that $A_Ty=0$ with $y\in\mathbb{R}^n$ implies $y=0$. For $i\notin T$ we have $(Ax)_i<b_i$. So
there is $\varepsilon>0$ such that $x+\varepsilon y$ and $x-\varepsilon y$ are in $P(A,b)$. Since $x$ is their midpoint and an extreme
point, $x+\varepsilon y=x-\varepsilon y$, and $y=0$. By the rank–nullity theorem ({prf:ref}`thm-rank-nullity`) the real matrix $A_T$
has rank $n$. By {prf:ref}`prop-rank-and-minors` there are $n$ rows of $A_T$ that form a matrix $B\in M_n(\mathbb{Z})$ with
$\det B\neq0$. As $A$ is totally unimodular, $\det B$ is $1$ or $-1$. The vector $Bx$ consists of coordinates of $b$, so it is in
$\mathbb{Z}^n$, and $x\in\mathbb{Z}^n$ by Cramer's rule ({prf:ref}`thm-cramers-rule`(3)).

(2) For $x\in\mathbb{R}^n$ let $h(x)=c_1x_1+\dots+c_nx_n$, and let $x_0\in P(A,b)$ be a point at which $h$ attains its maximum on
$P(A,b)$. For the first statement we take $c_1=\dots=c_n=0$ and any point $x_0$ of $P(A,b)$. We choose $u,v\in\mathbb{Z}^n$ with
$u\leq x_0\leq v$, and let $Q=\{x\in P(A,b):u\leq x\leq v\}$. Let $C$ be the matrix with the rows of $A$, of $-1_n$, and of $1_n$, and let
$d$ be the vector that consists of the coordinates of $b$, of $-u$, and of $v$. Then $Q=P(C,d)$, and $C$ is totally unimodular by
{prf:ref}`prop-operations-on-totally-unimodular-matrices`(4).

The set $F=\{x\in Q:h(x)=h(x_0)\}$ is convex and compact, and it contains $x_0$. By the Krein–Milman theorem
({prf:ref}`thm-krein-milman`) it has an extreme point $x$. This is an extreme point of $Q$. For if $x=ty+(1-t)z$ with $y,z\in Q$ and
$0<t<1$, then $h(y)\leq h(x_0)$, $h(z)\leq h(x_0)$, and $th(y)+(1-t)h(z)=h(x_0)$. So $h(y)=h(z)=h(x_0)$, the points $y$ and $z$ are in $F$,
and $y=z=x$. By (1) $x\in\mathbb{Z}^n$. Moreover $x\in P(A,b)$ and $h(x)=h(x_0)$.

(3) The matrix with the rows of $A$ and of $-A$ is totally unimodular by
{prf:ref}`prop-operations-on-totally-unimodular-matrices`(1) and (3), and it remains so by (4) of that proposition when the rows of
$-1_n$ are added. The real solutions of $Ax=b$ are the points with $Ax\leq b$ and $-Ax\leq-b$, and the condition $x\geq0$ means that
$-x\leq0$. So both statements follow from the first statement in (2).

(4) Let $A$ be totally unimodular. The matrix $C$ with the rows of $A$ and of $-1_n$ is totally unimodular by
{prf:ref}`prop-operations-on-totally-unimodular-matrices`(4). The set in (4) is $P(C,d)$, where the vector $d$ consists of the
coordinates of $b$ followed by $n$ zeros. So its extreme points are in $\mathbb{Z}^n$ by (1).

Conversely, let the condition on the extreme points be satisfied, let $k\geq1$, and let $f\colon\{1,\dots,k\}\to\{1,\dots,m\}$ and
$g\colon\{1,\dots,k\}\to\{1,\dots,n\}$ be injective maps such that the matrix $B=A[f,g]$ has $\det B\neq0$. We show that the inverse
$B^{-1}$ of the real matrix $B$ has integral entries. Then $\det B$ and $\det B^{-1}$ are integers with the product $1$ by
{prf:ref}`thm-determinant-product`, and $\det B$ is $1$ or $-1$.

Let $1\leq l\leq k$, and let $y=B^{-1}e_l$ be the column $l$ of $B^{-1}$. We choose $z\in\mathbb{Z}^k$ with $z+y\geq0$. Let
$x\in\mathbb{R}^n$ be the vector with $x_{g(s)}=z_s+y_s$ for $1\leq s\leq k$ and with all other coordinates $0$. Then $x\geq0$, and for
$1\leq r\leq k$ the coordinate $(Ax)_{f(r)}$ is the coordinate $r$ of $B(z+y)=Bz+e_l$, which is an integer. Let $b\in\mathbb{Z}^m$ be the
vector with $b_{f(r)}=(Ax)_{f(r)}$ for $1\leq r\leq k$, and with an integer $b_i\geq(Ax)_i$ for all other $i$. Then $x$ is in the set
$P=\{x\in\mathbb{R}^n:x\geq0,\ Ax\leq b\}$.

The point $x$ is an extreme point of $P$. For this let $x=tx'+(1-t)x''$ with $x',x''\in P$ and $0<t<1$. If $j$ is not a value of $g$,
then $x_j=0$, $x'_j\geq0$, and $x''_j\geq0$, so $x'_j=x''_j=0$. For $1\leq r\leq k$ we have $(Ax')_{f(r)}\leq b_{f(r)}$ and
$(Ax'')_{f(r)}\leq b_{f(r)}$, and a proper convex combination of the two left sides is equal to $b_{f(r)}$, so both are equal to
$b_{f(r)}$. Hence $B$ takes the same value at $(x'_{g(1)},\dots,x'_{g(k)})$ and at $(x''_{g(1)},\dots,x''_{g(k)})$. As $B$ is invertible
over $\mathbb{R}$ ({prf:ref}`cor-invertible-matrices`(1)), $x'=x''$. By the assumption $x\in\mathbb{Z}^n$. So $z+y\in\mathbb{Z}^k$ and
$y\in\mathbb{Z}^k$.
:::

Item (1) holds with the same proof for any ordered field in the place of $\mathbb{R}$. It does not say that there are extreme points: for
$A=0$ and $n\geq1$ there are none. For the incidence matrix $N$ of a graph with three vertices and three edges, which has determinant $2$ or
$-2$, the set $\{x\in\mathbb{R}^3:x\geq0,\ Nx\leq(1,1,1)\}$ has the extreme point $(\frac12,\frac12,\frac12)$, since this is the only
solution of $Nx=(1,1,1)$. For the incidence matrix of a finite quiver, item (3) is a statement about flows. Let an integer $b_v$ be given
for every vertex $v$. If the arrows can be given real numbers $x_a\geq0$ such that at every vertex $v$ the sum over the arrows that leave
$v$ minus the sum over the arrows that arrive at $v$ is $b_v$, then this is also possible with integers $x_a\geq0$.

(sec-total-nonnegativity)=
## Totally nonnegative matrices

:::{prf:definition} Totally nonnegative and totally positive matrices
:label: def-totally-nonnegative-matrix

Let $R$ be a commutative partially ordered ring with $0\leq1$, and let $A=(a_{ij})\in M_{m,n}(R)$. For sets $H\subseteq\{1,\dots,m\}$ and
$L\subseteq\{1,\dots,n\}$ with the same number $k$ of elements let $A_{H,L}\in M_k(R)$ be the matrix of the entries $a_{ij}$ with $i\in H$
and $j\in L$, in their order. The matrix $A$ is *totally nonnegative* if $\det A_{H,L}\geq0$ for all such sets $H$ and $L$. It is
*totally positive* if $\det A_{H,L}\geq0$ and $\det A_{H,L}\neq0$ for all such sets with $k\geq1$.
:::

For $k=0$ the determinant is $1$, and this is $\geq0$ by the assumption on $R$. Here the order of the rows and of the columns matters: the
matrix with the rows $(0,1)$ and $(1,0)$ over $\mathbb{Z}$ has the determinant $-1$ and is not totally nonnegative, although it arises from
the unit matrix by an interchange of the rows.

:::{prf:proposition} Operations on totally nonnegative matrices
:label: prop-operations-on-totally-nonnegative-matrices

Let $R$ be a commutative partially ordered ring with $0\leq1$, and let $A=(a_{ij})\in M_{m,n}(R)$ be totally nonnegative.

1. All entries of $A$ are $\geq0$, and $A^{\mathsf T}$ is totally nonnegative. If $\varphi\colon\{1,\dots,m'\}\to\{1,\dots,m\}$ and
   $\psi\colon\{1,\dots,n'\}\to\{1,\dots,n\}$ are nondecreasing maps, then the matrix $(a_{\varphi(i)\psi(j)})\in M_{m',n'}(R)$ is totally
   nonnegative. So rows and columns of $A$ may be omitted, and they may be repeated next to each other.
1. If $c_1,\dots,c_m$ and $d_1,\dots,d_n$ are elements $\geq0$ of $R$, then the matrix $(c_ia_{ij}d_j)$ is totally nonnegative. In
   particular a diagonal matrix with entries $\geq0$ is totally nonnegative.
1. The matrix $(a_{m+1-i,\,n+1-j})$, in which the rows and the columns of $A$ stand in the opposite order, is totally nonnegative.
1. If $B\in M_{n,p}(R)$ is totally nonnegative, then $AB$ is totally nonnegative.
1. If $c\in R$, $c\geq0$, and $1\leq l<n$, then the matrices $1_n+cE_{l+1,l}$ and $1_n+cE_{l,l+1}$ in $M_n(R)$ are totally nonnegative.
:::

:::{prf:proof}
Sums and products of elements $\geq0$ of $R$ are $\geq0$. We always write $k$ for the number of elements of $H$ and of $L$, and we may
assume that $k\geq1$.

(1) The entries are the minors with $k=1$. The minors of $A^{\mathsf T}$ are the minors of $A$ by
{prf:ref}`prop-determinant-transpose`. Let $A'=(a_{\varphi(i)\psi(j)})$. If $\varphi$ is injective on $H$ and $\psi$ is injective on
$L$, then the two maps are strictly increasing there, and $A'_{H,L}=A_{\varphi(H),\psi(L)}$. Otherwise $A'_{H,L}$ has two equal rows or two
equal columns, and its determinant is $0$ by {prf:ref}`thm-determinant-alternating-form`(1).

(2) By {prf:ref}`prop-determinant-rules`(1) the minor of the new matrix for $H$ and $L$ is
$\prod_{i\in H}c_i\cdot\prod_{j\in L}d_j\cdot\det A_{H,L}$. The unit matrix $1_n$ is totally nonnegative, because its minor for $H$ and $L$
is $1$ if $H=L$, and $0$ if $H\neq L$, since a row is $0$ then. This gives the statement on diagonal matrices.

(3) The matrix of the new minor for $H$ and $L$ arises from $A_{H',L'}$ with $H'=\{m+1-i:i\in H\}$ and $L'=\{n+1-j:j\in L\}$ when the order
of the $k$ rows and the order of the $k$ columns are reversed. By {prf:ref}`prop-determinant-rules`(1) each of the two steps
multiplies the determinant by the sign of the same permutation. So the determinant does not change.

(4) By the Cauchy–Binet formula ({prf:ref}`prop-minors-exterior-power`(2)) every $k$-minor of $AB$ is a sum of products of a
$k$-minor of $A$ and a $k$-minor of $B$.

(5) By (1) it suffices to consider $B=1_n+cE_{l+1,l}$. The row $l+1$ of $B$ is the sum of the row $l+1$ of $1_n$ and of $c$ times the row
$l$ of $1_n$, and the other rows are those of $1_n$. If $l+1\notin H$, then $\det B_{H,L}=\det(1_n)_{H,L}\geq0$. If $l+1\in H$, then the
determinant is linear in this row, and $\det B_{H,L}=\det(1_n)_{H,L}+c\det C$, where the rows of $C$ are the parts in the columns of $L$ of
the rows of $1_n$ with the numbers in $H$, but with $l$ in the place of $l+1$. If $l\in H$, then $C$ has two equal rows, and $\det C=0$. If
$l\notin H$, then the numbers of the rows are still in increasing order, and $C=(1_n)_{H',L}$ for $H'=(H\setminus\{l+1\})\cup\{l\}$. So
$\det C\geq0$ in both cases.
:::

By (2), (4), and (5) every product of matrices as in (5) and of diagonal matrices with positive entries is totally nonnegative. Conversely,
every invertible totally nonnegative real matrix is a product of this form. This is the Loewner–Whitney theorem, which is not proved here.

:::{prf:proposition} Vandermonde matrices and Pascal matrices
:label: prop-vandermonde-and-pascal-matrices-totally-nonnegative

1. Let $0<x_1<\dots<x_m$ and $\alpha_1<\dots<\alpha_n$ be real numbers. Then the matrix $(x_i^{\alpha_j})\in M_{m,n}(\mathbb{R})$ is
   totally positive.
1. Let $n\geq0$. We number the rows and the columns of a matrix in $M_n(\mathbb{Z})$ from $0$ to $n-1$. Let $L_n$ be the matrix with the
   entries $\binom ij$, which are $0$ for $j>i$, and let $P_n$ be the matrix with the entries $\binom{i+j}i$. Then $L_n$ and
   $P_n$ are totally nonnegative, $P_n=L_nL_n^{\mathsf T}$, and $\det P_n=1$.
:::

:::{prf:proof}
(1) First let $k\geq1$, let $\alpha_1<\dots<\alpha_k$ be real numbers, and let $c_1,\dots,c_k$ be real numbers that are not all $0$. We
show by induction on $k$ that the function $h(x)=\sum_{j=1}^kc_jx^{\alpha_j}$ has at most $k-1$ zeros in $(0,\infty)$. If
$c_2=\dots=c_k=0$, which includes the case $k=1$, then $h(x)=c_1x^{\alpha_1}$ has no zero. Otherwise $k\geq2$, and $h$ has the same zeros
as the function $x^{-\alpha_1}h(x)$. The derivative of this function is

$$
\sum_{j=2}^kc_j(\alpha_j-\alpha_1)x^{\alpha_j-\alpha_1-1},
$$

where the coefficients are not all $0$ and the exponents increase. By the induction hypothesis the derivative has at most $k-2$ zeros. If
$h$ had $k$ zeros $z_1<\dots<z_k$, then by Rolle's theorem ({prf:ref}`thm-rolle`) the derivative would have a zero in each of the $k-1$
intervals $(z_i,z_{i+1})$. So $h$ has at most $k-1$ zeros.

Every $k$-minor of the matrix in (1) is the determinant of a $k\times k$ matrix of the same form. So it suffices to show by induction on
$k\geq0$ that $\det(x_i^{\alpha_j})_{1\leq i,j\leq k}>0$ whenever $0<x_1<\dots<x_k$ and $\alpha_1<\dots<\alpha_k$. For $k=0$ the
determinant is $1$. Let $k\geq1$, and for $x>0$ let $D(x)$ be the determinant of the matrix in which $x_k$ is replaced by $x$. By the
Laplace expansion along the last row ({prf:ref}`thm-laplace-expansion`) $D(x)=\sum_{j=1}^kc_jx^{\alpha_j}$ with real numbers $c_j$, and
$c_k=\det(x_i^{\alpha_j})_{1\leq i,j\leq k-1}$ is positive by the induction hypothesis. The $k-1$ numbers $x_1,\dots,x_{k-1}$ are zeros of
$D$, since the matrix has two equal rows there ({prf:ref}`thm-determinant-alternating-form`(1)). By the first part $D$ has no other zeros
in $(0,\infty)$. In particular $D$ has no zero in $[x_k,\infty)$. Since $x^{-\alpha_k}D(x)$ converges to $c_k>0$ for $x\to\infty$, there is
$x>x_k$ with $D(x)>0$. As $D$ is continuous, the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`) gives $D(x_k)>0$.

(2) We show by induction on $n$ that $L_n$ is totally nonnegative. For $n\leq1$ all minors are $1$. Let $n\geq2$. Let $M=(m_{ij})$ be the
matrix with $m_{00}=1$, with $m_{0j}=m_{i0}=0$ and $m_{ij}=\binom{i-1}{j-1}$ for $i,j\geq1$. So $M$ is a block diagonal matrix with the
blocks $1$ and $L_{n-1}$. Let $B=1_n+\sum_{i=1}^{n-1}E_{i,i-1}$. The entry of $MB$ in row $i$ and column $j$ is $m_{ij}+m_{i,j+1}$, where
$m_{i,n}=0$. For $i=0$ this is $1$ if $j=0$ and $0$ if $j\geq1$. For $i\geq1$ and $j=0$ it is $\binom{i-1}0=1$. For $i,j\geq1$ it is
$\binom{i-1}{j-1}+\binom{i-1}j=\binom ij$; for $j=n-1$ the second summand is $0$ because $i-1<n-1$. Hence $L_n=MB$.

If exactly one of the sets $H$ and $L$ contains $0$, then $M_{H,L}$ has a row or a column with all entries $0$, and its determinant is $0$.
If both contain $0$, then $\det M_{H,L}$ is a minor of $L_{n-1}$ by the expansion along the first row, and if none does, it is one as well.
So $M$ is totally nonnegative by the induction hypothesis. Moreover

$$
B=(1_n+E_{1,0})(1_n+E_{2,1})\cdots(1_n+E_{n-1,n-2}),
$$

since $E_{i,i-1}E_{i',i'-1}=0$ for $i<i'$. By {prf:ref}`prop-operations-on-totally-nonnegative-matrices`(4) and (5) $B$ and
$L_n=MB$ are totally nonnegative.

The entry of $L_nL_n^{\mathsf T}$ in row $i$ and column $j$ is
$\sum_{l=0}^{n-1}\binom il\binom jl=\sum_{l=0}^i\binom i{i-l}\binom jl$. This is the coefficient of $t^i$ in
$(1+t)^i(1+t)^j=(1+t)^{i+j}$, so it is $\binom{i+j}i$. By {prf:ref}`prop-operations-on-totally-nonnegative-matrices`(1) and (4)
$P_n$ is totally nonnegative. The matrix $L_n$ is lower triangular with the diagonal entries $1$. So $\det L_n=1$ by
{prf:ref}`prop-determinant-rules`(4), and $\det P_n=1$ by {prf:ref}`thm-determinant-product` and
{prf:ref}`prop-determinant-transpose`.
:::

For $\alpha_j=j-1$ the matrix in (1) is a Vandermonde matrix, whose determinant for $m=n$ is given by
{prf:ref}`prop-vandermonde-determinant`. An example for (2) is

$$
P_3=\begin{pmatrix}1&1&1\\1&2&3\\1&3&6\end{pmatrix}
=\begin{pmatrix}1&0&0\\1&1&0\\1&2&1\end{pmatrix}\begin{pmatrix}1&1&1\\0&1&2\\0&0&1\end{pmatrix}.
$$

% history

In his second supplement to the Analysis Situs, Poincaré shows in 1900 that a determinant with entries $0$, $1$, and $-1$ has the value $0$,
$1$, or $-1$ if its closed chains of entries satisfy a condition on the signs. This condition holds for the matrix of the edges and vertices
of a polyhedron, in which every edge has one entry $1$ and one entry $-1$, and for a two-sided polyhedron also for the matrix of the cells
of the two highest dimensions (pp. 304–307 of {cite}`Poincare1900`). He uses this to show that certain torsion coefficients do not occur.

According to Heller, the criterion of {prf:ref}`thm-total-unimodularity-of-incidence-matrices`(1) is a result that he had found with
Tompkins, and the total unimodularity of interval matrices is a result of Hoffman and Kruskal. Heller states both for the coordinates of the
columns of a matrix with respect to a basis that consists of columns, and he calls the condition that all these coordinates are $0$, $1$, or
$-1$ the Dantzig property (pp. 1352–1355 of {cite}`Heller1957`). Fulkerson and Gross also refer to Hoffman and Kruskal for interval matrices,
and derive a theorem on interval graphs from the integrality of extreme points (pp. 853–854 of {cite}`FulkersonGross1965`). The criterion of
{prf:ref}`thm-hoffman-kruskal-theorem`(4) is a result of Hoffman and Kruskal of 1956 according to Schrijver
(pp. 135–137 of {cite}`Schrijver2017`) and to Ekbatani, Natura, and Végh (Theorem 3.5, p. 9 of {cite}`EkbataniNaturaVegh2022`). The proof given by
Schrijver follows a paper of Veinott and Dantzig of 1968. His lecture notes also contain the statements on directed graphs, bipartite
graphs, interval matrices, extreme points, and maxima (pp. 134–146 of {cite}`Schrijver2017`), and those on directed graphs, bipartite graphs,
and integral polyhedra are in a survey of Kaibel (pp. 9–11 of {cite}`Kaibel2011`).

Gantmacher and Krein defined totally nonnegative and totally positive real square matrices in a paper of 1937, whose main results they had
announced in 1935. They derived from the Cauchy–Binet formula that products of totally nonnegative matrices are totally nonnegative, and
they proved the total positivity of Vandermonde matrices with real exponents (pp. 446–447 and 456 of {cite}`GantmacherKrein1937`). According to
Fomin and Zelevinsky, theirs was the first systematic study of these matrices, and Schoenberg had found earlier that multiplication by a
totally nonnegative matrix does not increase the number of changes of sign in a vector (p. 1 of {cite}`FominZelevinsky2000`). Fomin and
Zelevinsky obtain the total nonnegativity of Pascal's triangle from paths in a planar network (p. 3 of {cite}`FominZelevinsky2000`), and they
prove the Loewner–Whitney theorem (Theorem 12, p. 6 of {cite}`FominZelevinsky2000`).

Among the works used here, the text of Schrijver consists of lecture notes.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti, a library that builds on Mathlib. In Mathlib, totally unimodular
matrices are in `Mathlib/LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean` (by Martin Dvorak, Vladimir Kolmogorov, Ivan
Sergeev, and Bhavik Mehta), for arbitrary sets of indices. Changes of sign, incidence matrices, interval matrices, and integral solutions
are not in this file, but in Tau Ceti (by the Tau Ceti contributors), in the files
`LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean`, `Combinatorics/SimpleGraph/IncMatrix/TotallyUnimodular.lean`,
`Analysis/Convex/Polyhedron/IntegralVertex.lean`, and `Analysis/Convex/Polyhedron/HoffmanKruskal.lean` of the directory
`TauCeti`. The incidence matrix of a graph has there a column for every unordered pair of vertices, and this column is $0$ if the
pair is not an edge. Totally nonnegative matrices are in `Mathlib/LinearAlgebra/Matrix/Determinant/TotallyNonneg.lean` (by Yaël
Dillies), only for square matrices, whose index set may be any partially ordered set. Their products and the total nonnegativity of
Vandermonde matrices and Pascal matrices were not found in either library.
