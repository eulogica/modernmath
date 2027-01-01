(sec-two-colourings-integer-relations)=
# Two-colourings without integer relations of small norm

Two-colourings without short integer relations divide a family of elements of an abelian group into two parts such that, within each part,
every nontrivial vanishing sum with integer coefficients has large coefficients or many terms. Such a sum is called an integer relation, and
its length is measured by the squared norm, which is the sum of the squares of the coefficients. For example, the numbers $1$, $2$, and $3$
satisfy $1+2-3=0$, a relation with the squared norm $3$. If $1$ is red and $2$ and $3$ are blue, then the shortest nonzero relation between
numbers of one colour is $3\cdot2-2\cdot3=0$, with the squared norm $13$.

This page contains, as its main results, the theorem that such a colouring exists, for all relations whose squared norm is at most a
constant times $r^2$, if every weighted finite subfamily has a subfamily that carries almost all of the weight and satisfies no nonzero
relation with coefficients of absolute value at most $2r$ ({prf:ref}`thm-two-colouring-relations`); the criterion with explicit constants
from which it follows ({prf:ref}`thm-two-colouring-criterion`); and the lemma that a two-colouring in which no vector of a given finite set
is supported on one colour exists if all covariance matrices that are formed from these vectors have a suitable principal submatrix with few
large eigenvalues and a small sum of the other eigenvalues ({prf:ref}`lem-covariance-two-colouring`). These results rest on the
Marcus–Spielman–Srivastava theorem on partitions of finite sets of vectors ({prf:ref}`thm-marcus-spielman-srivastava-partition`), which is
stated here without proof.

It also contains the definition of integer relations and of monochromatic relations ({prf:ref}`def-monochromatic-integer-relation`), with
examples ({prf:ref}`ex-monochromatic-relations`); the partition theorem for matrices with a small diagonal
({prf:ref}`cor-partition-of-matrix-with-small-diagonal`); a bound for sums over the powers of $2$ of the function that bounds the entropy of
an integer-valued random variable ({prf:ref}`lem-dyadic-sums-of-entropy-bounds`); and families in which one colour is not enough
({prf:ref}`ex-blocks-with-one-relation`).

**Conventions.** Logarithms are natural, and $H(X)$ is the entropy of a discrete random variable $X$ ({prf:ref}`def-shannon-entropy`). Let
$\mathbb{F}$ be $\mathbb{R}$ or $\mathbb{C}$. For a finite set $I$ the elements of $\mathbb{F}^I$ are columns, $\langle
x,y\rangle=y^*x=\sum_{i\in I}x_i\overline{y_i}$ is the inner product, $|x|=\langle x,x\rangle^{1/2}$ is the norm, and $M_I(\mathbb{F})$ is
the set of the matrices $A=(A_{ij})_{i,j\in I}$ with entries in $\mathbb{F}$. The unit matrix is $1_I$, or $1_d$ for $I=\{1,\dots,d\}$, and
$\operatorname{tr}A=\sum_{i\in I}A_{ii}$ is the trace. For $B\subseteq I$ the matrix $A[B]=(A_{ij})_{i,j\in B}$ is a principal submatrix of
$A$. Positive semidefinite matrices are defined in {prf:ref}`def-positive-definite-matrix`. If the eigenvalues of a real symmetric or
Hermitian matrix are listed as $\lambda_1,\dots,\lambda_n$, then each of them is repeated according to the dimension of its eigenspace.

(sec-integer-relations-and-two-colourings)=
## Integer relations and two-colourings

:::{prf:definition} Integer relations and monochromatic relations
:label: def-monochromatic-integer-relation

Let $\Gamma$ be an abelian group, and let $(s_i)_{i\in I}$ be a family of elements of $\Gamma$.

1. An *integer relation* of the family is a family $y=(y_i)_{i\in I}$ of integers such that the set $\operatorname{supp}(y)=\{i\in
   I:y_i\neq0\}$, the *support* of $y$, is finite and $\sum_{i\in\operatorname{supp}(y)}y_is_i=0$. The *squared norm* of $y$ is the integer
   $|y|^2=\sum_{i\in I}y_i^2$. The relation is *signed* if $y_i\in\{-1,0,1\}$ for all $i\in I$.
1. A *two-colouring* of the family is a map $c\colon I\to\{1,2\}$. An integer relation $y\neq0$ is *monochromatic* for $c$ if $c$ is
   constant on $\operatorname{supp}(y)$.
:::

The squared norm of a signed relation is the number of the elements of its support. The integer relations of a family form a subgroup of the
group of all families of integers with index set $I$. A subset of $\Gamma$ is treated as the family of its elements. For an integer $r\geq1$
the family is $r$-independent in the sense of {prf:ref}`def-proportional-independence`(2) if and only if it has no integer relation $y\neq0$
with $|y_i|\leq r$ for all $i$. Let $R$ be a set of nonzero integer relations. A two-colouring has no monochromatic relation in $R$ if and
only if it is a colouring of the vertices of the hypergraph ({prf:ref}`def-hypergraph`) with the vertex set $I$ and the edges
$\operatorname{supp}(y)$, for $y\in R$, in which no edge has only one colour. If some member $s_i$ has a finite order $m$, then the relation
$ms_i=0$ is monochromatic for every two-colouring.

:::{prf:example} Short relations and two colours
:label: ex-monochromatic-relations

1. We consider the integers $s_1=1$, $s_2=2$, and $s_3=3$. The integer relations are the $y\in\mathbb{Z}^3$ with $y_1+2y_2+3y_3=0$. A
   nonzero relation has at least two nonzero coefficients. If it has the squared norm $2$, then two of the numbers $1$, $2$, and $3$ are
   equal up to the sign, which is false. So the smallest squared norm of a nonzero relation is $3$, for $(1,1,-1)$. A two-colouring that
   uses both colours gives one colour to exactly two of the numbers. The monochromatic relations are the nonzero multiples of $(2,-1,0)$ if
   these are $1$ and $2$, of $(3,0,-1)$ if they are $1$ and $3$, and of $(0,3,-2)$ if they are $2$ and $3$. The smallest squared norms are
   $5$, $10$, and $13$.
1. Let $(s_i)_{i\in I}$ be a family in an abelian group, let $r\geq1$ be an integer, and let $c$ be a two-colouring such that for both
   colours $k$ the family of the $s_i$ with $c(i)=k$ is $2r$-independent. Then every monochromatic relation $y$ has a coefficient with
   $|y_i|\geq2r+1$, and so $|y|^2>4r^2$. The main theorem of this page gives colourings with a lower bound of the same order $r^2$, up to a
   small constant, under a hypothesis that mentions no colouring.
:::

(sec-partitions-of-vectors-and-matrices)=
## Partitions of vectors and of matrices

Let $u_1,\dots,u_m$ be vectors in $\mathbb{C}^d$ with $\sum_iu_iu_i^*=1_d$. This means that $\sum_i|\langle z,u_i\rangle|^2=|z|^2$ for every
$z\in\mathbb{C}^d$. If the vectors are distributed over $k$ classes, then for every $z$ some class contributes at least $\frac1k|z|^2$ to
this sum. The following theorem says that, for short vectors, there is a distribution for which no class contributes much more than this,
for all $z$ at the same time. It is given here without proof.

:::{prf:theorem} Marcus–Spielman–Srivastava theorem
:label: thm-marcus-spielman-srivastava-partition

Let $d$, $m$, and $k$ be positive integers, let $\delta>0$, and let $u_1,\dots,u_m\in\mathbb{C}^d$ be columns such that

$$
\sum_{i=1}^mu_iu_i^*=1_d\qquad\text{and}\qquad|u_i|^2\leq\delta\quad(1\leq i\leq m) .
$$

Then $\{1,\dots,m\}$ is the union of pairwise disjoint sets $S_1,\dots,S_k$, some of which may be empty, such that

$$
\sum_{i\in S_l}|\langle z,u_i\rangle|^2\leq\Big(\frac1{\sqrt k}+\sqrt\delta\Big)^2|z|^2
\qquad\text{for all }z\in\mathbb{C}^d\text{ and }1\leq l\leq k .
$$
:::

The left side is $z^*\big(\sum_{i\in S_l}u_iu_i^*\big)z$. So the conclusion says that the largest eigenvalue of the positive semidefinite
matrix $\sum_{i\in S_l}u_iu_i^*$, which is its operator norm, is at most $(\frac1{\sqrt k}+\sqrt\delta)^2$. The following corollary is a
form of the theorem for matrices. In its proof the matrix is the Gram matrix of vectors to which the theorem is applied.

:::{prf:corollary} Partition of a matrix with a small diagonal
:label: cor-partition-of-matrix-with-small-diagonal

Let $\mathbb{F}$ be $\mathbb{R}$ or $\mathbb{C}$, let $J$ be a finite set, and let $P\in M_J(\mathbb{F})$ be a matrix such that $P$ and
$1_J-P$ are positive semidefinite. Let $\delta>0$ be a real number with $P_{ii}\leq\delta$ for all $i\in J$, and let $k\geq1$ be an integer.
Then $J$ is the union of pairwise disjoint sets $J_1,\dots,J_k$, some of which may be empty, such that for all $1\leq l\leq k$ and all
$z\in\mathbb{F}^J$ with $z_i=0$ for $i\in J\setminus J_l$

$$
z^*Pz\leq\Big(\frac1{\sqrt k}+\sqrt\delta\Big)^2|z|^2 .
$$
:::

:::{prf:proof}
We may assume that $J=\{1,\dots,d\}$ with $d\geq1$, since there is nothing to prove for $J=\emptyset$. A real matrix that is positive
semidefinite over $\mathbb{R}$ is so over $\mathbb{C}$ ({prf:ref}`prop-rules-for-positive-semidefinite-matrices`(7)), and so we may assume
that $\mathbb{F}=\mathbb{C}$. Let $\beta=(\frac1{\sqrt k}+\sqrt\delta)^2$, let $R$ be the positive semidefinite square root of $P$
({prf:ref}`thm-square-root-of-a-positive-semidefinite-matrix`), and let $w_i\in\mathbb{C}^d$, for $i\in J$, be the column $i$ of $R$. Since
$R^*=R$ and $R^2=P$, we have

$$
|w_i|^2=(R^*R)_{ii}=P_{ii}\leq\delta\qquad\text{and}\qquad\sum_{i\in J}w_iw_i^*=RR^*=P .
$$

By {prf:ref}`prop-rules-for-hermitian-matrices`(6) and {prf:ref}`thm-characterisations-of-positive-semidefinite-matrices` we have
$1_d-P=\sum_{j=1}^d\lambda_ju_ju_j^*$ with an orthonormal basis $u_1,\dots,u_d$ of $\mathbb{C}^d$ and real numbers $\lambda_j\geq0$. For
every $j$ with $\lambda_j>0$ we choose an integer $N_j\geq\lambda_j/\delta$, and we take $N_j$ copies of the vector
$\sqrt{\lambda_j/N_j}\,u_j$. The square of the norm of this vector is $\lambda_j/N_j\leq\delta$, and the copies contribute
$\lambda_ju_ju_j^*$ to the sum of the matrices $uu^*$. So the vectors $w_i$, for $i\in J$, together with all these copies satisfy the
hypothesis of {prf:ref}`thm-marcus-spielman-srivastava-partition`. The theorem distributes them over $k$ classes. Let $J_l$ be the set of
the $i\in J$ for which $w_i$ is in the class $l$. If we leave out the terms of the copies, the sums in the theorem do not increase. Hence

$$
\sum_{i\in J_l}|\langle w,w_i\rangle|^2\leq\beta|w|^2\qquad\text{for all }w\in\mathbb{C}^d\text{ and }1\leq l\leq k .
$$

Let $z\in\mathbb{C}^J$ with $z_i=0$ for $i\notin J_l$, and let $w=Rz=\sum_{i\in J_l}z_iw_i$. Then $|w|^2=z^*R^*Rz=z^*Pz$. By the
Cauchy–Schwarz inequality

$$
|w|^2=\sum_{i\in J_l}z_i\langle w_i,w\rangle\leq|z|\Big(\sum_{i\in J_l}|\langle w,w_i\rangle|^2\Big)^{1/2}\leq|z|\,\sqrt\beta\,|w| .
$$

So $|w|\leq\sqrt\beta\,|z|$, and $z^*Pz=|w|^2\leq\beta|z|^2$.
:::

(sec-covariance-condition-two-colourings)=
## A condition on covariance matrices

Let $\mathcal{X}$ be a finite set of nonzero vectors in $\mathbb{R}^I$. We look for a map $c\colon I\to\{1,2\}$ that is not constant on the
support $\{i\in I:x_i\neq0\}$ of any $x\in\mathcal{X}$. The next lemma gives a sufficient condition. For every probability distribution $t$
on $\mathcal{X}$ it needs a set of coordinates that have about the same second moment and on which a random vector with the distribution $t$
lies in the mean close to a subspace of small dimension. The set of coordinates can depend on $t$. The matrix $C_t$ in the lemma is the
matrix of the second moments of a random vector with the distribution $t$. It is the covariance matrix of the vector that arises if this
random vector is multiplied by an independent random sign.

:::{prf:lemma} Two-colourings from covariance matrices
:label: lem-covariance-two-colouring

Let $I$ be a finite set, and let $\mathcal{X}$ be a finite nonempty set of nonzero vectors in $\mathbb{R}^I$. For a function
$t\colon\mathcal{X}\to[0,\infty)$ with $\sum_{x\in\mathcal{X}}t(x)=1$ let

$$
C_t=\sum_{x\in\mathcal{X}}t(x)\,xx^{\mathsf T}\in M_I(\mathbb{R}),\qquad d_i(t)=(C_t)_{ii}=\sum_{x\in\mathcal{X}}t(x)\,x_i^2\quad(i\in I) .
$$

Suppose that for every such $t$ there is a real number $a>0$ such that the set $B=\{i\in I:a\leq d_i(t)<2a\}$ is not empty and the
eigenvalues $\lambda_1,\dots,\lambda_n$ of the matrix $\frac1aC_t[B]$, where $n=|B|$ and each eigenvalue is repeated according to the
dimension of its eigenspace, satisfy

$$
\sum_{j=1}^n\min(\lambda_j,1)\leq10^{-4}\,n .
$$

Then there is a map $c\colon I\to\{1,2\}$ such that for every $x\in\mathcal{X}$ the map $c$ is not constant on the set $\{i\in
I:x_i\neq0\}$.
:::

:::{prf:proof}
Let $\eta=10^{-4}$ and $\delta=10^{-2}$. The set $I$ is not empty, because $\mathcal{X}$ contains a nonzero vector. Let $\Delta$ be the set
of the functions $t\colon\mathcal{X}\to[0,\infty)$ with the sum $1$. Let $K$ be the set of the pairs $(Q,s)$, where $s\in\mathbb{R}^I$
satisfies $s_i\geq0$ for all $i$ and $\sum_is_i=1$, and where $Q\in M_I(\mathbb{R})$ is a symmetric matrix with

$$
0\leq z^{\mathsf T}Qz\leq\sum_{i\in I}s_iz_i^2\quad(z\in\mathbb{R}^I)\qquad\text{and}\qquad Q_{ii}\leq\delta s_i\quad(i\in I) .
$$ (eq-conditions-on-weighted-contractions)

For $(Q,s)\in K$ and $t\in\Delta$ let

$$
f\big((Q,s),t\big)=\sum_{x\in\mathcal{X}}t(x)\Big(x^{\mathsf T}Qx-\frac7{10}\sum_{i\in I}s_ix_i^2\Big)
=\operatorname{tr}(QC_t)-\frac7{10}\sum_{i\in I}s_i\,d_i(t) .
$$

The second equality holds because $x^{\mathsf T}Qx=\operatorname{tr}(Qxx^{\mathsf T})$.

*Step 1. For every $t\in\Delta$ there is a pair $(Q,s)\in K$ with $f((Q,s),t)>0$.* Let $a$, $B$, and $n\geq1$ be as in the hypothesis, and
let $M=\frac1aC_t[B]$. For $z\in\mathbb{R}^B$ we have $z^{\mathsf T}C_t[B]z=\sum_xt(x)\big(\sum_{i\in B}z_ix_i\big)^2\geq0$. So $M$ is
positive semidefinite, and there is an orthonormal basis $u_1,\dots,u_n$ of $\mathbb{R}^B$ with $Mu_j=\lambda_ju_j$, where $\lambda_j\geq0$
({prf:ref}`prop-rules-for-hermitian-matrices`(6) and {prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`). The diagonal
entries of $M$ are in $[1,2)$, and so $n\leq\operatorname{tr}M<2n$. Let

$$
P=\sum_{j:\,\lambda_j>1}u_ju_j^{\mathsf T}
$$

be the orthogonal projection onto the span of the $u_j$ with $\lambda_j>1$. As $\operatorname{tr}(u_ju_j^{\mathsf T})=|u_j|^2=1$, the
hypothesis gives

$$
\operatorname{tr}P=|\{j:\lambda_j>1\}|\leq\eta n\qquad\text{and}\qquad
\operatorname{tr}\big((1_B-P)M\big)=\sum_{j:\,\lambda_j\leq1}\lambda_j\leq\eta n .
$$

Let $S=\{i\in B:P_{ii}\leq\delta\}$. The numbers $P_{ii}$ are $\geq0$, since $P$ is positive semidefinite, and so $\delta|B\setminus
S|\leq\operatorname{tr}P\leq\eta n$. Let $D\in M_B(\mathbb{R})$ be the diagonal matrix with $D_{ii}=1$ for $i\in S$ and $D_{ii}=0$ for $i\in
B\setminus S$.

For $X\in M_B(\mathbb{R})$ let $\|X\|_2=(\sum_{i,j}X_{ij}^2)^{1/2}=(\operatorname{tr}(X^{\mathsf T}X))^{1/2}$. This is the Euclidean norm on
$M_B(\mathbb{R})$. We have $\|PX\|_2\leq\|X\|_2$, because $|Pz|\leq|z|$ for every column $z$ of $X$. Let $Y$ be the positive semidefinite
square root of $M$. By {prf:ref}`prop-trace-of-a-product`

$$
\begin{aligned}
\|PY\|_2^2&=\operatorname{tr}(YPY)=\operatorname{tr}(PM)=\operatorname{tr}M-\operatorname{tr}\big((1_B-P)M\big)\\
&\geq\operatorname{tr}M-\eta n\geq(1-\eta)\operatorname{tr}M,\\
\|(1_B-D)Y\|_2^2&=\operatorname{tr}\big((1_B-D)M\big)=\sum_{i\in B\setminus S}M_{ii}\\
&\leq2\,|B\setminus S|\leq\frac{2\eta}\delta\,n\leq\frac{2\eta}\delta\operatorname{tr}M .
\end{aligned}
$$

Here $\sqrt{1-\eta}\geq0.9999$ and $\sqrt{2\eta/\delta}=\sqrt{0.02}<0.1415$. So

$$
\begin{aligned}
\|PDY\|_2&\geq\|PY\|_2-\|P(1_B-D)Y\|_2\\
&\geq\|PY\|_2-\|(1_B-D)Y\|_2\geq0.858\,(\operatorname{tr}M)^{1/2},
\end{aligned}
$$

and, since $0.858^2>0.73$ and $\operatorname{tr}M>0$,

$$
\operatorname{tr}(DPDM)=\|PDY\|_2^2>\frac7{10}\operatorname{tr}M .
$$ (eq-trace-carried-by-small-diagonal)

Now let $s_i=\frac1n$ for $i\in B$ and $s_i=0$ for $i\in I\setminus B$, and let $Q\in M_I(\mathbb{R})$ be the matrix with
$Q_{ij}=\frac1n(DPD)_{ij}$ for $i,j\in B$ and with all other entries $0$. For $z\in\mathbb{R}^I$ let $z'\in\mathbb{R}^B$ be its restriction
to $B$. Then

$$
0\leq z^{\mathsf T}Qz=\frac1n\,|PDz'|^2\leq\frac1n\,|z'|^2=\sum_{i\in I}s_iz_i^2 .
$$

For $i\in S$ we have $Q_{ii}=\frac1nP_{ii}\leq\delta s_i$, and for $i\in I\setminus S$ we have $Q_{ii}=0$. So $(Q,s)\in K$. Finally,
{eq}`eq-trace-carried-by-small-diagonal` gives

$$
\begin{aligned}
\operatorname{tr}(QC_t)&=\frac1n\operatorname{tr}\big(DPD\,C_t[B]\big)=\frac an\operatorname{tr}(DPDM)\\
&>\frac7{10}\cdot\frac an\operatorname{tr}M=\frac7{10}\sum_{i\in I}s_i\,d_i(t) ,
\end{aligned}
$$

and this is the claim.

*Step 2. There is a pair $(Q,s)\in K$ with*

$$
x^{\mathsf T}Qx>\frac7{10}\sum_{i\in I}s_ix_i^2\qquad\text{for all }x\in\mathcal{X} .
$$ (eq-one-weighted-contraction-for-all-vectors)

The set $K$ is a subset of the finite-dimensional real vector space of all pairs of a symmetric matrix and a vector. It is defined by linear
equations and by inequalities $\leq$ between linear functions of $(Q,s)$, namely {eq}`eq-conditions-on-weighted-contractions`, where there
is one pair of inequalities for each $z$, and the conditions on $s$. So $K$ is closed and convex. It is bounded, because $0\leq s_i\leq1$,
$0\leq Q_{ii}\leq s_i\leq1$, and $|Q_{ij}|\leq\sqrt{Q_{ii}Q_{jj}}\leq1$ by {prf:ref}`prop-rules-for-positive-semidefinite-matrices`(4). So
$K$ is compact, and it is not empty by Step 1. The set $\Delta$ is a nonempty compact convex subset of $\mathbb{R}^{\mathcal{X}}$. The
function $f$ is the restriction of a map that is linear in $(Q,s)$ and linear in $t$. By the minimax theorem ({prf:ref}`thm-minimax`)

$$
\max_{(Q,s)\in K}\min_{t\in\Delta}f\big((Q,s),t\big)=\min_{t\in\Delta}\max_{(Q,s)\in K}f\big((Q,s),t\big) .
$$

The right side is positive by Step 1, because the minimum is attained. So there is a pair $(Q,s)\in K$ with $f((Q,s),t)>0$ for all
$t\in\Delta$. For $x\in\mathcal{X}$ we apply this to the function $t$ with $t(x)=1$ and obtain
{eq}`eq-one-weighted-contraction-for-all-vectors`.

*Step 3. The colouring.* Let $(Q,s)$ be as in Step 2, and let $J=\{i\in I:s_i>0\}$. If $i\in I\setminus J$, then $0\leq Q_{ii}\leq s_i=0$,
and so all entries of $Q$ in the row $i$ and in the column $i$ are $0$ ({prf:ref}`prop-rules-for-positive-semidefinite-matrices`(4)). Let
$P'\in M_J(\mathbb{R})$ be the matrix with the entries $P'_{ij}=Q_{ij}/\sqrt{s_is_j}$. For $z\in\mathbb{R}^J$ let $\bar z\in\mathbb{R}^I$ be
the vector with $\bar z_i=z_i/\sqrt{s_i}$ for $i\in J$ and $\bar z_i=0$ for $i\notin J$. Then

$$
0\leq\bar z^{\mathsf T}Q\bar z=z^{\mathsf T}P'z\leq\sum_{i\in J}s_i\bar z_i^2=|z|^2 .
$$

So $P'$ and $1_J-P'$ are positive semidefinite, and $P'_{ii}=Q_{ii}/s_i\leq\delta$ for $i\in J$. By
{prf:ref}`cor-partition-of-matrix-with-small-diagonal` with $k=2$ the set $J$ is the union of disjoint sets $J_1$ and $J_2$ such that

$$
z^{\mathsf T}P'z\leq\Big(\frac1{\sqrt2}+\frac1{10}\Big)^2|z|^2=\Big(\frac12+\frac{\sqrt2}{10}+\frac1{100}\Big)|z|^2\leq\frac7{10}\,|z|^2
$$

for every $z\in\mathbb{R}^J$ that vanishes outside $J_1$ or outside $J_2$. Let $c(i)=1$ for $i\in J_1$, let $c(i)=2$ for $i\in J_2$, and let
$c(i)=1$ for $i\in I\setminus J$. Suppose that there is $x\in\mathcal{X}$ such that $c$ is constant on $\{i\in I:x_i\neq0\}$. Then the
vector $z\in\mathbb{R}^J$ with $z_i=\sqrt{s_i}\,x_i$ vanishes outside $J_1$ or outside $J_2$. Since the rows and columns of $Q$ outside $J$
are $0$,

$$
x^{\mathsf T}Qx=\sum_{i,j\in J}Q_{ij}x_ix_j=z^{\mathsf T}P'z\leq\frac7{10}\,|z|^2=\frac7{10}\sum_{i\in I}s_ix_i^2 .
$$

This contradicts {eq}`eq-one-weighted-contraction-for-all-vectors`.
:::

The hypothesis of the lemma is a condition on every single $t$. The minimax theorem turns the pairs $(Q,s)$ that belong to the single
functions $t$ into one pair for all vectors in $\mathcal{X}$.

(sec-entropy-at-all-scales)=
## Entropy at all scales

To verify the hypothesis of {prf:ref}`lem-covariance-two-colouring` for integer relations we take random sums of relations at the scales
$a=2^k$, for all integers $k$, and compare their entropies. The entropy of an integer-valued random variable with the second moment at most
$u$ is at most $\frac52F(u)$, where $F$ is the function in the next lemma ({prf:ref}`prop-entropy-of-an-integer-variable`(2)). The function
$F$ is small for small $u$ and grows only like $\log u$ for large $u$. So for every exponent $0<\theta\leq\frac12$ the sums of $a^\theta
F(\varrho/a)$ over all scales $a$ converge.

:::{prf:lemma} Sums over the powers of two
:label: lem-dyadic-sums-of-entropy-bounds

Let $F\colon[0,\infty)\to[0,\infty)$ be the function with $F(0)=0$, with $F(u)=u(1+|\log u|)$ for $0<u\leq1$, and with $F(u)=1+\log u$ for
$u>1$. Let $0<\theta\leq\frac12$ and $\varrho\geq0$ be real numbers. Then

$$
\sum_{k\in\mathbb{Z}}2^{k\theta}\,F\Big(\frac{\varrho}{2^k}\Big)\leq\frac{10}{\theta^2}\,\varrho^\theta .
$$
:::

:::{prf:proof}
If $\varrho=0$, then both sides are $0$. Let $\varrho>0$, and let $\varrho=2^{q+v}$ with an integer $q$ and $0\leq v<1$.

*The terms with $k\leq q$.* Let $k=q-l$ with $l\geq0$. Then $\varrho/2^k=2^{l+v}\geq1$. So $F(\varrho/2^k)=1+(l+v)\log2\leq(1+\log2)(l+1)$,
and $2^{k\theta}=\varrho^\theta2^{-\theta(l+v)}\leq\varrho^\theta2^{-\theta l}$.

*The terms with $k>q$.* Let $k=q+l$ with $l\geq1$, and let $h=l-v$, so that $l-1<h\leq l$ and $h>0$. Then $\varrho/2^k=2^{-h}<1$. So
$F(\varrho/2^k)=2^{-h}(1+h\log2)$, and $2^{k\theta}=\varrho^\theta2^{\theta h}$. Since $1-\theta\geq\frac12$, the product is at most
$\varrho^\theta2^{-h/2}(1+h\log2)\leq\varrho^\theta(1+\log2)\,l\,2^{-(l-1)/2}$.

*Conclusion.* For $0<p<1$ we have $\sum_{l\geq0}(l+1)p^l=(1-p)^{-2}$, since the left side is the sum of the numbers $p^{i+j}$ over all
$i,j\geq0$ ({prf:ref}`thm-geometric-series`). With $p=2^{-\theta}$ and with $p=2^{-1/2}$ we obtain

$$
\sum_{k\in\mathbb{Z}}2^{k\theta}\,F\Big(\frac{\varrho}{2^k}\Big)
\leq(1+\log2)\,\varrho^\theta\Big(\frac1{(1-2^{-\theta})^2}+\frac1{(1-2^{-1/2})^2}\Big) .
$$

The function $\theta\mapsto1-2^{-\theta}$ is concave and vanishes at $0$. So $1-2^{-\theta}\geq2\theta(1-2^{-1/2})$ for
$0\leq\theta\leq\frac12$, and also $1-2^{-1/2}\geq2\theta(1-2^{-1/2})$. We have $2^{-1/2}<0.7072$, and so $2(1-2^{-1/2})>0.5856$. As
$1+\log2<1.694$, the right side is at most

$$
\frac{2\cdot1.694}{0.5856^2}\cdot\frac{\varrho^\theta}{\theta^2}\leq\frac{10}{\theta^2}\,\varrho^\theta .
$$
:::

(sec-two-colouring-theorem)=
## The two-colouring theorem

The hypothesis on the family is the property $\mathrm{PP}_{2r}(1-\varepsilon)$ of {prf:ref}`def-proportional-independence`(2): for every
finite set $J$ of indices and all weights $w(i)\geq0$, $i\in J$, there is a set $J'\subseteq J$ that carries at least the part
$1-\varepsilon$ of the total weight of $J$ and for which the family $(s_i)_{i\in J'}$ is $2r$-independent. If the family has $N$ members and
$\varepsilon N<1$, then the weights $w(i)=1$ show that the whole family is $2r$-independent. So for $\varepsilon>0$ the condition is of
interest for families with at least $\frac1\varepsilon$ members. The property implies that no positive multiple $bs_i$ with $1\leq b\leq2r$
is $0$, if $\varepsilon<1$, because the set $J=\{i\}$ with the weight $1$ is allowed.

:::{prf:theorem} A criterion for two-colourings without short relations
:label: thm-two-colouring-criterion

Let $r\geq1$ be an integer, and let $0\leq\varepsilon\leq1$, $T>0$, and $0<\theta\leq\frac12$ be real numbers with

$$
\varepsilon\,T^\theta+\Big(\frac T{r^2}\Big)^\theta\leq4\cdot10^{-8}\,\theta^2 .
$$ (eq-condition-on-extraction-loss)

Let $\Gamma$ be an abelian group, and let $(s_i)_{i\in I}$ be a finite or infinite family of elements of $\Gamma$ that has the property
$\mathrm{PP}_{2r}(1-\varepsilon)$ of {prf:ref}`def-proportional-independence`(2). Then there is a two-colouring $c\colon I\to\{1,2\}$ of the
family such that every integer relation $y\neq0$ that is monochromatic for $c$ satisfies $|y|^2>T$.
:::

:::{prf:proof}
The proof rests, through {prf:ref}`lem-covariance-two-colouring`, on {prf:ref}`thm-marcus-spielman-srivastava-partition`, which is stated
here without proof.

*Reduction to finite families.* Suppose that the theorem holds for finite families. By the definition of the property
$\mathrm{PP}_{2r}(1-\varepsilon)$, every subfamily has it too. So for every finite set $G\subseteq I$ there is a map $c_G\colon G\to\{1,2\}$
that is not constant on the support of any integer relation $y\neq0$ with $\operatorname{supp}(y)\subseteq G$ and $|y|^2\leq T$. By Rado's
selection principle ({prf:ref}`thm-rado-selection`) there is a map $c\colon I\to\{1,2\}$ such that for every finite set $E\subseteq I$ there
is a finite set $G$ with $E\subseteq G\subseteq I$ and $c(i)=c_G(i)$ for all $i\in E$. If $y\neq0$ is an integer relation with $|y|^2\leq
T$, then we apply this to $E=\operatorname{supp}(y)$. As $c_G$ is not constant on $E$, neither is $c$.

So let $I$ be finite, and let $\mathcal{X}\subseteq\mathbb{Z}^I$ be the set of all integer relations $x\neq0$ with $|x|^2\leq T$. It is
finite. If it is empty, then every two-colouring has the required property. Let $\mathcal{X}\neq\emptyset$. We show that $\mathcal{X}$
satisfies the hypothesis of {prf:ref}`lem-covariance-two-colouring`. The map $c$ that the lemma gives is then the required two-colouring.
Let $t\colon\mathcal{X}\to[0,\infty)$ be a function with the sum $1$, and let $C=C_t$ and $d_i=d_i(t)$ be as in the lemma. The letter $a$
stands for numbers of the form $2^k$ with $k\in\mathbb{Z}$.

*Random relations.* For every $a$ let $Y^{(a)}$ be a signed Poisson sum of the vectors $x\in\mathcal{X}$ with the rates $\frac Tat(x)$
({prf:ref}`def-signed-poisson-sum`). The integer relations of the family form a subgroup of $\mathbb{Z}^I$ that contains $\mathcal{X}$. So
by {prf:ref}`prop-signed-poisson-sums`(5) we may assume, after a change on an event of probability $0$, that $Y^{(a)}$ has values in
$\mathbb{Z}^I$ and that all its values are integer relations. By {prf:ref}`prop-signed-poisson-sums`(4)

$$
\mathbb{E}\big((Y^{(a)}_i)^2\big)=\frac Ta\,d_i\quad(i\in I),\qquad\text{and }\frac Ta\,C\text{ is the covariance matrix of }Y^{(a)} .
$$ (eq-second-moments-at-scale-a)

*A bound for the entropy of $Y^{(a)}$.* Let $F$ be the function of {prf:ref}`lem-dyadic-sums-of-entropy-bounds`. By the hypothesis, for the
set $I$ and the weights $w(i)=F(\frac{Td_i}a)$, there is a set $J\subseteq I$, which depends on $a$, such that the family $(s_i)_{i\in J}$
is $2r$-independent and

$$
\sum_{i\in I\setminus J}F\Big(\frac{Td_i}a\Big)\leq\varepsilon\sum_{i\in I}F\Big(\frac{Td_i}a\Big) .
$$

For $m\in\mathbb{Z}$ let $g(m)$ be the integer $j$ with $|m-(2r+1)j|\leq r$. It exists and is unique. If $g(m)=g(m')$, then $|m-m'|\leq2r$.
Moreover $|g(m)|\leq\frac{|m|}r$: this is clear if $g(m)=0$, and if $j=g(m)\neq0$, then $|m|\geq(2r+1)|j|-r\geq(r+1)|j|$. So by
{eq}`eq-second-moments-at-scale-a` the second moment of $g(Y^{(a)}_i)$ is at most $\frac{Td_i}{r^2a}$.
{prf:ref}`lem-entropy-of-random-relations`, with $g_i=g$ for all $i\in J$, and {prf:ref}`prop-entropy-of-an-integer-variable`(2) give

$$
\begin{aligned}
H(Y^{(a)})&\leq\sum_{i\in I\setminus J}H(Y^{(a)}_i)+\sum_{i\in J}H\big(g(Y^{(a)}_i)\big)\\
&\leq\frac52\sum_{i\in I}\Big(\varepsilon\,F\Big(\frac{Td_i}a\Big)+F\Big(\frac{Td_i}{r^2a}\Big)\Big) .
\end{aligned}
$$

We multiply by $a^\theta$ and sum over all $a=2^k$. By {prf:ref}`lem-dyadic-sums-of-entropy-bounds`, for $\varrho=Td_i$ and for
$\varrho=Td_i/r^2$, and by {eq}`eq-condition-on-extraction-loss`,

$$
\sum_aa^\theta H(Y^{(a)})\leq\frac{25}{\theta^2}\Big(\varepsilon\,T^\theta+\Big(\frac T{r^2}\Big)^\theta\Big)\sum_{i\in I}d_i^\theta
\leq10^{-6}\sum_{i\in I}d_i^\theta .
$$ (eq-weighted-sum-of-entropies)

*The choice of the scale.* For every $a$ let $B_a=\{i\in I:a\leq d_i<2a\}$. Every $i\in I$ with $d_i>0$ belongs to exactly one of these
sets, and for $i\in B_a$ we have $a^\theta>(d_i/2)^\theta\geq2^{-1/2}d_i^\theta$. There is an $i$ with $d_i>0$, because $t(x)>0$ for some
$x\in\mathcal{X}$ and $x\neq0$. Hence

$$
\sum_aa^\theta\,|B_a|\geq\frac1{\sqrt2}\sum_{i\in I}d_i^\theta>0 .
$$

Suppose that $H(Y^{(a)})>\sqrt2\cdot10^{-6}\,|B_a|$ for all $a$ with $B_a\neq\emptyset$. Then we multiply by $a^\theta$, sum over these
finitely many $a$, and get $\sum_aa^\theta H(Y^{(a)})>10^{-6}\sum_id_i^\theta$, a contradiction to {eq}`eq-weighted-sum-of-entropies`. So
there is a number $a=2^k$ with

$$
B_a\neq\emptyset\qquad\text{and}\qquad H(Y^{(a)})\leq\sqrt2\cdot10^{-6}\,|B_a| .
$$

*The eigenvalues.* Let $B=B_a$ and $n=|B|$ for this number $a$, let $M=\frac1aC[B]$, and let $\lambda_1,\dots,\lambda_n$ be the eigenvalues
of $M$, each of them repeated according to the dimension of its eigenspace. For $x\in\mathbb{R}^I$ let $x|_B\in\mathbb{R}^B$ be its
restriction to $B$. By {prf:ref}`prop-signed-poisson-sums`(2) the random vector $Y'=Y^{(a)}|_B$ is a signed Poisson sum of the vectors
$x|_B$, for $x\in\mathcal{X}$, with the rates $\frac Tat(x)$. Its covariance matrix is $\frac TaC[B]=TM$, which has the eigenvalues
$T\lambda_j$, and $\big|x|_B\big|^2\leq|x|^2\leq T$ for all $x\in\mathcal{X}$. So {prf:ref}`cor-truncated-covariance-entropy`, with $T$ for
both numbers $T$ and $b$ there, and {prf:ref}`prop-shannon-entropy`(3) give

$$
\begin{aligned}
\sum_{j=1}^n\min(\lambda_j,1)&\leq16(1+e)\,H(Y')\leq16(1+e)\,H(Y^{(a)})\\
&\leq60\cdot\sqrt2\cdot10^{-6}\,n<10^{-4}\,n .
\end{aligned}
$$

This is the hypothesis of {prf:ref}`lem-covariance-two-colouring` for $t$.
:::

The number $\theta$ balances the two terms in {eq}`eq-condition-on-extraction-loss`. The second term is small only if $T$ is smaller than
$r^2$, and then a small $\theta$ makes it larger. The factor $T^\theta$ in the first term is the price for the sum over all scales, and it
is smaller for small $\theta$ if $T>1$. The next theorem contains two choices.

:::{prf:theorem} Two-colourings without short relations
:label: thm-two-colouring-relations

Let $\Gamma$ be an abelian group, let $(s_i)_{i\in I}$ be a finite or infinite family of elements of $\Gamma$, and let $r\geq1$ be an
integer. The properties $\mathrm{PP}_{2r}(\alpha)$ are those of {prf:ref}`def-proportional-independence`(2).

1. Let $\gamma>0$, let $\theta=\min(\frac12,\frac\gamma2)$, and let

   $$
     b_\gamma=\big(2\cdot10^{-8}\,\theta^2\big)^{1/\theta} .
   $$

   Suppose that the family has the property $\mathrm{PP}_{2r}(1-r^{-\gamma})$. Then it has a two-colouring for which no integer relation
   $y\neq0$ with $|y|^2\leq b_\gamma r^2$ is monochromatic.
1. Let $0<\delta<2$, and let $c_\delta=e^{-40/\delta}$. Suppose that $\log r\geq e$ and $\delta\log r\geq4(10+\log\log r)$, and that the
   family has the property

   $$
     \mathrm{PP}_{2r}\Big(1-c_\delta\Big(\frac{\log\log r}{\log r}\Big)^{4/\delta}\Big) .
   $$

   Then it has a two-colouring for which no integer relation $y\neq0$ with $|y|^2\leq r^{2-\delta}$ is monochromatic.

In particular, no signed relation $y\neq0$ whose support has at most $b_\gamma r^2$ elements, or at most $r^{2-\delta}$ elements,
respectively, is monochromatic for the two-colouring.
:::

:::{prf:proof}
The proof rests, through {prf:ref}`thm-two-colouring-criterion`, on {prf:ref}`thm-marcus-spielman-srivastava-partition`, which is stated
here without proof. We verify the condition {eq}`eq-condition-on-extraction-loss`. The last sentence holds because the squared norm of a
signed relation is the number of the elements of its support.

(1) Let $\varepsilon=r^{-\gamma}\leq1$ and $T=b_\gamma r^2$. Then $(T/r^2)^\theta=b_\gamma^\theta=2\cdot10^{-8}\,\theta^2$. Since
$2\theta\leq\gamma$ and $r\geq1$, we have $\varepsilon T^\theta=b_\gamma^\theta\,r^{2\theta-\gamma}\leq b_\gamma^\theta
=2\cdot10^{-8}\,\theta^2$. So the left side of {eq}`eq-condition-on-extraction-loss` is at most $4\cdot10^{-8}\,\theta^2$.

(2) Let $L=\log r$ and $R=\log L$. Then $R\geq1$. Since $\log u\leq u-1$ for $u>0$ ({prf:ref}`prop-convex-elementary-functions`(1)), for
$u=\frac Re$, we have $\log R\leq\frac Re$. So the number

$$
U=R-\log R+10\qquad\text{satisfies}\qquad U\geq\Big(1-\frac1e\Big)R>\frac35R ,
$$

and $U\leq R+10$, because $\log R\geq0$. Let

$$
\theta=\frac{2U}{\delta L},\qquad T=r^{2-\delta}=e^{(2-\delta)L},\qquad\varepsilon=c_\delta\Big(\frac RL\Big)^{4/\delta} .
$$

Then $0<\theta\leq\frac12$ by the hypothesis $4(10+R)\leq\delta L$, and $0\leq\varepsilon\leq1$ because $0<R\leq L$. Since $\delta<2$ and
$R<\frac53U$,

$$
\Big(\frac RL\Big)^2<\frac{25}9\cdot\frac{U^2}{L^2}=\frac{25}{36}\,\delta^2\theta^2<3\,\theta^2 .
$$

We have $e^U=\frac LRe^{10}$ and $\delta L\theta=2U$. Hence

$$
\Big(\frac T{r^2}\Big)^\theta=e^{-\delta L\theta}=e^{-2U}=e^{-20}\Big(\frac RL\Big)^2<3e^{-20}\,\theta^2 .
$$

Moreover $(2-\delta)L\theta=\big(\frac4\delta-2\big)U$, and so

$$
\varepsilon\,T^\theta=c_\delta\Big(\frac RL\Big)^{4/\delta}\Big(\frac LR\,e^{10}\Big)^{4/\delta-2}
=c_\delta\,e^{40/\delta}\,e^{-20}\Big(\frac RL\Big)^2<3e^{-20}\,\theta^2 .
$$

Since $e^{10}>2.7^{10}>2\cdot10^4$, the sum of the two terms is less than
$6e^{-20}\,\theta^2<\frac6{4\cdot10^8}\,\theta^2<4\cdot10^{-8}\,\theta^2$.
:::

For $\gamma\geq1$ the first part has $\theta=\frac12$, and $b_\gamma=(5\cdot10^{-9})^2=2.5\cdot10^{-17}$. Since $|y|^2\geq1$ for $y\neq0$,
this part says something only if $b_\gamma r^2\geq1$, that is, for large $r$. The conditions on $r$ in the second part hold for all
sufficiently large $r$. In both parts one two-colouring serves all relations in the given range, and it may depend on $r$. Nothing is said
about the longer relations between members of one colour.

The property $\mathrm{PP}_{2r}(\alpha)$ with a small $\alpha>0$ holds for many families. For example, if $S$ is a Fourier Sidon set of
nonzero integers, then for every $r$ it has this property with some $\alpha>0$ that depends only on $r$ and on the Sidon constant of $S$
({prf:ref}`thm-weighted-independent-extraction`). {prf:ref}`thm-two-colouring-relations` needs numbers $\alpha$ close to $1$. The question
whether every such set $S$ is a finite union of quasi-independent sets, that is, whether it has a colouring with finitely many colours
without monochromatic signed relations of any length, is the subject of [](#sec-quasi-independent-partitions). The quasi-independent sets
are the dissociated sets of {prf:ref}`def-dissociated-set`.

The first part of the theorem assumes a loss $\varepsilon=r^{-\gamma}$, and the second part, with a larger loss, gives a smaller range than
$|y|^2\leq br^2$. If the loss $\varepsilon=\varepsilon(r)$ tends to $0$ more slowly than every power of $\frac1r$, then for every constant
$b>0$ and all large $r$ {prf:ref}`thm-two-colouring-criterion` does not apply to $T=br^2$. Indeed, for this $T$ the condition
{eq}`eq-condition-on-extraction-loss` implies that $b^\theta\leq4\cdot10^{-8}\,\theta^2$. For $\theta\to0$ the left side tends to $1$ and
the right side to $0$. So $\theta\geq\theta_0$ for a number $\theta_0>0$ that depends only on $b$. If $T\geq1$, then
$\varepsilon\leq4\cdot10^{-8}\,\theta^2T^{-\theta}\leq T^{-\theta_0}=b^{-\theta_0}r^{-2\theta_0}$, and this is a constant times a power of
$\frac1r$.

:::{prf:example} Families with one relation in each block
:label: ex-blocks-with-one-relation

Let $n\geq3$ be an integer, let $A$ be a nonempty set, and let $\Gamma$ be the free abelian group with a basis of elements $e_{\alpha,j}$
for $\alpha\in A$ and $1\leq j\leq n-1$. We consider the family of the elements $s_{\alpha,j}$, for $\alpha\in A$ and $1\leq j\leq n$, with

$$
s_{\alpha,j}=e_{\alpha,j}\quad(1\leq j\leq n-1)\qquad\text{and}\qquad s_{\alpha,n}=e_{\alpha,1}+\dots+e_{\alpha,n-1} .
$$

The elements $s_{\alpha,1},\dots,s_{\alpha,n}$ form the block of $\alpha$.

1. The coefficient of $e_{\alpha,j}$ in $\sum_{\beta,l}y_{\beta,l}s_{\beta,l}$ is $y_{\alpha,j}+y_{\alpha,n}$. So the integer relations are
   the families $y$ of integers with finite support such that $y_{\alpha,j}=-y_{\alpha,n}$ for all $\alpha\in A$ and $1\leq j\leq n-1$. The
   support of a relation is a union of blocks, and the smallest squared norm of a nonzero relation is $n$.
1. The family has the property $\mathrm{PP}_h(1-\frac1n)$ for every integer $h\geq1$. Let $J$ be a finite set of indices with weights
   $w(i)\geq0$. From every block that is contained in $J$ we remove a member with the smallest weight in the block, which is at most
   $\frac1n$ times the weight of the block. The set $J'$ of the remaining indices carries at least the part $1-\frac1n$ of the weight. It
   contains no block, and so $(s_i)_{i\in J'}$ has no relation except $0$. The number $1-\frac1n$ cannot be replaced by a larger one,
   because an $h$-independent subfamily of one block has at most $n-1$ members.
1. Let $0<\gamma<2$, and let $r$ be the largest integer with $r\leq n^{1/\gamma}$. Then $r^{-\gamma}\geq\frac1n$, and so the family has the
   property $\mathrm{PP}_{2r}(1-r^{-\gamma})$ by (2). If $n$ is large, then $b_\gamma r^2\geq n$, because $r>n^{1/\gamma}-1$ and
   $\frac2\gamma>1$. So {prf:ref}`thm-two-colouring-relations`(1) gives a two-colouring in which no block has only one colour. With one
   colour this is not possible. In this family such a two-colouring is easy to find: the elements $s_{\alpha,n}$ get one colour and all
   others the other one. Then there is no monochromatic relation at all.
:::

% history

{prf:ref}`thm-marcus-spielman-srivastava-partition` comes from the theory of operator algebras. In 1959 Kadison and Singer studied the
extensions of pure states from maximal abelian self-adjoint algebras of operators to the algebra of all bounded operators on a Hilbert space
(p. 383 of {cite}`KadisonSinger1959`). The question whether these extensions are unique for the algebra of the bounded diagonal operators on
$\ell^2$ is called the Kadison–Singer problem (Question 1.1, p. 327 of {cite}`MarcusSpielmanSrivastava2015`). Akemann and Anderson
considered the conjecture that there are numbers $\delta>0$ and $\varepsilon>0$ such that, for every orthogonal projection matrix with
diagonal entries at most $\delta$, the set of the indices has a partition into two sets for which the two principal submatrices have a norm
at most $1-\varepsilon$. They showed that this conjecture implies a positive answer, as Weaver reports (p. 1 of the arXiv version of
{cite}`Weaver2004`). In 2004 Weaver stated conjectures on partitions of finite sets of short vectors and proved that the problem has a
positive answer if and only if one of them is true for some number of parts (Theorem 1 of the arXiv version of {cite}`Weaver2004`).

Marcus, Spielman, and Srivastava proved Weaver's conjecture for two parts in an article of 2015, and so settled the problem (pp. 327–329 of
{cite}`MarcusSpielmanSrivastava2015`). {prf:ref}`thm-marcus-spielman-srivastava-partition` is the general form that they give, for an
arbitrary number of parts (Corollary 1.5, p. 329 of {cite}`MarcusSpielmanSrivastava2015`). They deduce it from a theorem on the random
matrices $\sum_iv_iv_i^*$, where the $v_i$ are independent random vectors with finitely many values (Theorem 1.4, pp. 328–329 of
{cite}`MarcusSpielmanSrivastava2015`). The proof of that theorem bounds the largest root of the expected characteristic polynomial of such a
matrix (Section 2, pp. 330–331 of {cite}`MarcusSpielmanSrivastava2015`). The passage from vectors to their Gram matrix, which gives
{prf:ref}`cor-partition-of-matrix-with-small-diagonal`, is also a step in their proof of Anderson's paving conjecture, where the matrix is a
projection with the diagonal entries $\frac12$ (proof of Theorem 6.1 of the arXiv version of {cite}`MarcusSpielmanSrivastava2015`).

{prf:ref}`lem-covariance-two-colouring` and {prf:ref}`thm-two-colouring-relations` are results of a preprint by Lupini on Sidon sets, which
has not been refereed (Lemma 7.8 and Theorem 7.7 of {cite}`LupiniSidon2026`). The preprint studies there the question whether the Sidon sets
of integers are finite unions of quasi-independent sets, and the theorem is a version of this question for relations of bounded norm
(Section 7 of {cite}`LupiniSidon2026`). The property $\mathrm{PP}_H(\alpha)$ is defined in an earlier section of the preprint (Section 3.2
of {cite}`LupiniSidon2026`), and [](#sec-sidon-sets-harmonic-analysis) tells its history. The preprint states the theorem for families of
nonzero integers and for families in abelian groups, for all sufficiently large $r$ and with constants that are not specified. The proof on
this page follows the preprint. {prf:ref}`thm-two-colouring-criterion` and {prf:ref}`lem-dyadic-sums-of-entropy-bounds` are steps of this
proof, stated separately and with explicit constants, and the constant $10^{-4}$ in {prf:ref}`lem-covariance-two-colouring` replaces the
constant $10^{-6}$ of the preprint. The bound for the entropy of signed Poisson sums, on which the theorem depends, is from the same
preprint ([](#sec-entropy-signed-poisson-sums)).

% formalisation-note

Mathlib and Tau Ceti have none of the results of this page. Tau Ceti proves in `TauCeti/Analysis/Polynomial/Interlacing/Family.lean` that an
interlacing family of real polynomials with positive leading coefficients has a member all of whose roots are at most the largest root of
the sum of the family. This is one of the steps in the proof of {prf:ref}`thm-marcus-spielman-srivastava-partition`. The file
`TauCeti/Analysis/MvPolynomial/RealStable.lean` defines real stable polynomials, which this proof also uses. The mixed characteristic
polynomials and the bound for their roots are not in the code. Rado's selection principle, which gives the passage to infinite families, is
in `Mathlib/Combinatorics/Compactness.lean`.
