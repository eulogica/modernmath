(sec-bohr-separation-sidon-sets)=
# Bohr separation and Bohr closures of Sidon sets

A set of integers is separated from zero in the Bohr topology if there are finitely many rotations of the circle and a positive distance
such that, for every number $n$ in the set, $n$ steps of at least one of the rotations move the points by at least that distance. For
example, one rotation is enough for the powers of $2$, the rotation by a third of a full turn: the number $2^j/3$ has the distance $\frac13$
from the nearest integer for every $j\geq0$. The set of all positive integers is not separated from zero, because for any finite list of
rotations there is a positive number $n$ such that $n$ steps of each of them move the points as little as desired.

The subject of this page is that the Sidon sets of harmonic analysis have this property: if a Sidon set of integers does not contain $0$,
then it is separated from zero, and the number of the rotations is bounded in terms of the Sidon constant. It follows that a Sidon set of
integers is closed and discrete in the Bohr topology, and that its closure in the Bohr compactification of $\mathbb{Z}$ is small.

This page contains, as its main results, the theorem on the separation of Sidon sets from zero with a uniform number of rotations
({prf:ref}`thm-bohr-separation-sidon`), and the theorem that the closure of a Sidon set in the Bohr compactification is a Helson set of Haar
measure zero whose Helson constant is bounded in terms of the Sidon constant ({prf:ref}`thm-bohr-closure-sidon`). Both theorems rest on a
covering theorem for lattices, {prf:ref}`thm-lattice-covering-energy`, which is stated on [](#sec-characters-of-a-lattice-small-vectors)
without proof.

It also contains the definition of the separation radius ({prf:ref}`def-bohr-separation-radius`) and its elementary properties
({prf:ref}`prop-bohr-separation-radius`); return blocks, the finite sets on which the separation fails ({prf:ref}`def-return-block`); an
array of integers whose relations of bounded height are the common relations of its rows and columns ({prf:ref}`lem-array-of-relations`) and
the product of return blocks ({prf:ref}`prop-return-block-product`); the volume of a sum of segments and of the projections of a cube, with
small vectors in subgroups of $\mathbb{Z}^s$ as a consequence ({prf:ref}`lem-cube-projection-volume`); a bound for the determinants of the
relations of a finite set ({prf:ref}`prop-relation-determinant-proportional-independence`); examples which show that the number of rotations
must grow with the Sidon constant and that the rotations depend on the set ({prf:ref}`ex-bohr-separation-dimension`); the simultaneous
separation of several sets ({prf:ref}`lem-simultaneous-bohr-separation`); and the characterisation of the Sidon sets of integers by their
closures ({prf:ref}`cor-sidon-closure-characterisation`).

**Conventions.** We write $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and $\|t\|$ is the distance from $t\in\mathbb{T}$ to $0$, that is, the
distance from a real number in the class $t$ to the nearest integer ({prf:ref}`prop-circle-metric` with $p=1$). So $0\le\|t\|\le\frac12$ and
$\|s+t\|\le\|s\|+\|t\|$. For $x\in\mathbb{T}^d$ let $\|x\|_\infty=\max_{1\le i\le d}\|x_i\|$, and for $n\in\mathbb{Z}$ let
$nx=(nx_1,\dots,nx_d)$. We write $e(t)=e^{2\pi iu}$ for $t=u+\mathbb{Z}$. As on [](#sec-sidon-sets-harmonic-analysis), the integer $n$ is
identified with the character $t\mapsto e(nt)$ of $\mathbb{T}$, and Sidon sets of integers and their constants are those of
{prf:ref}`def-sidon-set-harmonic-analysis` for $G=\mathbb{T}$. In particular $C(\varnothing)=1$. A set of integers is *quasi-independent* if
it is $1$-independent ({prf:ref}`def-height-independent-set`), that is, if it is dissociated in the sense of {prf:ref}`def-dissociated-set`
({prf:ref}`prop-height-independent-sets`(1)). The property $\mathrm{PP}_H(\alpha)$ is that of {prf:ref}`def-proportional-independence`(1).
The number of elements of a finite set $A$ is $|A|$, and $\lambda_m$ is the Lebesgue measure on $\mathbb{R}^m$.

The Bohr compactification $b\mathbb{Z}$ is the compact group of all homomorphisms $x\colon\mathbb{T}\to\mathbb{T}$, continuous or not, with
the pointwise addition and the topology of pointwise convergence, together with the homomorphism $b\colon\mathbb{Z}\to b\mathbb{Z}$ with
$b(n)(t)=nt$. This is {prf:ref}`thm-bohr-locally-compact-abelian` for $G=\mathbb{Z}$. There the circle is the group of the complex numbers
of absolute value $1$. The map $e$ is an isomorphism of $\mathbb{T}$ onto this group, and the homomorphism $x$ corresponds to $e\circ x\circ
e^{-1}$. The homomorphism $b$ is injective and has a dense image. The Bohr topology of $\mathbb{Z}$ is the inverse image of the topology of
$b\mathbb{Z}$ under $b$ ({prf:ref}`def-bohr-topology`).

(sec-bohr-separation-radius)=
## The separation radius

:::{prf:definition} Separation radius
:label: def-bohr-separation-radius

Let $d\geq1$ be an integer, and let $E\subseteq\mathbb{Z}$. For $E\neq\varnothing$ the *separation radius* of $E$ in the dimension $d$ is
the number

$$
\rho_d(E)=\sup_{t\in\mathbb{T}^d}\ \inf_{n\in E}\|nt\|_\infty=\sup_{t_1,\dots,t_d\in\mathbb{T}}\ \inf_{n\in E}\ \max_{1\le i\le d}\|nt_i\| .
$$

Moreover $\rho_d(\varnothing)=\frac12$.
:::

After $n$ steps the rotation by $t_i$ has moved every point of the circle by the distance $\|nt_i\|$. By item (2) of the next proposition
the supremum is attained, so $\rho_d(E)\geq\delta$ says that there are $d$ rotations such that for every $n\in E$ at least one of them has
moved the points by at least $\delta$ after $n$ steps.

:::{prf:proposition} Properties of the separation radius
:label: prop-bohr-separation-radius

Let $d\geq1$ be an integer, and let $E\subseteq\mathbb{Z}$.

1. We have $0\le\rho_d(E)\le\frac12$ and $\rho_d(E)\le\rho_{d+1}(E)$, and $\rho_d(E)\le\rho_d(E')$ for every $E'\subseteq E$. If $0\in E$,
   then $\rho_d(E)=0$. If $E$ is finite and $0\notin E$, then $\rho_d(E)>0$.
1. There is $t\in\mathbb{T}^d$ with $\|nt\|_\infty\geq\rho_d(E)$ for every $n\in E$. If $E\neq\varnothing$, then $\rho_d(E)$ is the infimum
   of the numbers $\rho_d(F)$ for the nonempty finite sets $F\subseteq E$.
1. Let $l\geq0$ be an integer. If $\rho_d(E)\geq\frac13\cdot2^{-l}$, then $\rho_{(l+1)d}(E)\geq\frac13$. In particular
   $\rho_d(E)\geq\frac18$ implies $\rho_{3d}(E)\geq\frac13$.
1. An integer $z$ is an accumulation point of $E$ in the Bohr topology of $\mathbb{Z}$ if and only if $\rho_k(\{n-z:n\in E,\ n\neq z\})=0$
   for every integer $k\geq1$.
:::

:::{prf:proof}
(1) The bounds and the monotonicity are clear, where for $\rho_d\le\rho_{d+1}$ one repeats a coordinate. If $0\in E$, then the infimum is
$0$ for every $t$. Let $E$ be finite and nonempty with $0\notin E$, and let $\theta$ be the class of an irrational number. Then
$n\theta\neq0$ for $n\in E$, so that $\rho_d(E)\geq\min_{n\in E}\|n\theta\|>0$.

(2) For $E=\varnothing$ every $t$ has the property. Let $E\neq\varnothing$, and let $\rho$ be the infimum of the numbers $\rho_d(F)$ for the
nonempty finite sets $F\subseteq E$. By (1) $\rho_d(E)\le\rho$. For $n\in E$ the set $A_n=\{t\in\mathbb{T}^d:\|nt\|_\infty\geq\rho\}$ is
closed. Let $F\subseteq E$ be finite and nonempty. The function $t\mapsto\min_{n\in F}\|nt\|_\infty$ is continuous on the compact space
$\mathbb{T}^d$, so its supremum $\rho_d(F)\geq\rho$ is attained, and $\bigcap_{n\in F}A_n\neq\varnothing$. By
{prf:ref}`prop-compact-intersections`(1), applied to these finite intersections, there is a point $t\in\bigcap_{n\in E}A_n$. It satisfies
$\|nt\|_\infty\geq\rho\geq\rho_d(E)$ for all $n\in E$. Hence $\rho_d(E)\geq\rho$ as well.

(3) Let $y\in\mathbb{T}$ with $\|y\|<\frac13$ and $\|2y\|<\frac13$. We claim that $\|2y\|=2\|y\|$. The class $y$ contains a real number $u$
with $|u|=\|y\|$. If $\frac14<|u|<\frac13$, then $\|2y\|=1-2|u|>\frac13$, which is excluded. So $|2u|\le\frac12$ and $\|2y\|=2|u|$.

By (2) there is $t\in\mathbb{T}^d$ with $\|nt\|_\infty\geq\frac13\cdot2^{-l}$ for every $n\in E$. Consider the $(l+1)d$ points $2^jt_i$ with
$0\le j\le l$ and $1\le i\le d$. Let $n\in E$, and let $i$ be an index with $\|nt_i\|\geq\frac13\cdot2^{-l}$. If $\|2^jnt_i\|<\frac13$ for
all $0\le j\le l$, then the claim gives $\|2^lnt_i\|=2^l\|nt_i\|\geq\frac13$, a contradiction. So one of the points $2^jt_i$ is moved as
required, that is, $\|n2^jt_i\|\geq\frac13$ for some $j$. The last claim is the case $l=2$, since $\frac18>\frac1{12}$.

(4) Let $E'=\{n-z:n\in E,\ n\neq z\}$. Suppose that $\rho=\rho_k(E')>0$ for some $k$, and let $t\in\mathbb{T}^k$ be as in (2) for the set
$E'$. The set $U=\{m\in\mathbb{Z}:\|(m-z)t\|_\infty<\rho\}$ is a Bohr neighbourhood of $z$, by {prf:ref}`ex-bohr-integers` and because the
Bohr topology is a group topology ({prf:ref}`prop-bohr-topology`). It contains no $n\in E$ with $n\neq z$. So $z$ is not an accumulation
point. Conversely, let $z$ not be an accumulation point of $E$. By the same facts there are $k\geq1$, $t\in\mathbb{T}^k$, and
$\varepsilon>0$ such that no $n\in E$ with $n\neq z$ satisfies $\|(n-z)t\|_\infty<\varepsilon$. So
$\rho_k(E')\geq\min(\varepsilon,\frac12)>0$.
:::

By (1) every single finite set of nonzero integers has a positive separation radius already in the dimension $1$. The question is whether,
for some $d$ and some $\delta>0$, the bound $\rho_d(F)\geq\delta$ holds for all finite subsets $F$ of an infinite set, or for all sets $F$
of a class. For a set $E$ of positive integers the condition $\rho_k(E)=0$ for all $k$ says that $E$ is Bohr recurrent, as defined on
[](#sec-bohr-recurrence); compare {prf:ref}`prop-bohr-recurrence`. For example, the set of all positive integers has this property.

(sec-return-blocks)=
## Return blocks and their products

If the separation fails, then it fails on finite sets, which we now name. Two such sets have a product that is again such a set, and in
which the independent subsets are larger in proportion. By iteration one passes from sets with independent subsets of a small proportion to
sets that are almost entirely independent.

:::{prf:definition} Return block
:label: def-return-block

Let $d\geq1$ be an integer, and let $\varepsilon>0$. A nonempty finite set $F$ of nonzero integers is a *return block* for $(d,\varepsilon)$
if for every $t\in\mathbb{T}^d$ there is $n\in F$ with $\|nt\|_\infty<\varepsilon$.
:::

Since the minimum over $F$ is attained, and also the supremum over $t$ by {prf:ref}`prop-bohr-separation-radius`(2), a nonempty finite set
$F$ of nonzero integers is a return block for $(d,\varepsilon)$ if and only if $\rho_d(F)<\varepsilon$. For instance $\{1,2,\dots,m^d\}$ is
a return block for $(d,\frac1m)$, see {prf:ref}`ex-bohr-separation-dimension`(1) for $m=8$.

:::{prf:lemma} An array with separate row and column relations
:label: lem-array-of-relations

Let $K$ and $F=\{n_1,\dots,n_N\}$ be nonempty finite sets of nonzero integers with $|F|=N$, and let $H\geq1$ be an integer. There are
positive integers $B$ and $q_k$ for $k\in K$ such that the integers

$$
W_{k,j}=kB^j+q_kn_j\qquad(k\in K,\ 1\le j\le N)
$$

have the following properties.

1. If $(c_{k,j})$ is a family of integers with

   $$
     \sum_{j=1}^Nc_{k,j}n_j=0\quad(k\in K)\qquad\text{and}\qquad\sum_{k\in K}c_{k,j}k=0\quad(1\le j\le N),
   $$ (eq-array-row-column-system)

   then $\sum_{k,j}c_{k,j}W_{k,j}=0$.
1. If $(c_{k,j})$ is a family of integers with $|c_{k,j}|\le H$ for all $k$ and $j$ and with $\sum_{k,j}c_{k,j}W_{k,j}=0$, then
   {eq}`eq-array-row-column-system` holds.
1. The integers $W_{k,j}$ are different from $0$, and they are distinct for distinct pairs $(k,j)$.

If all elements of $K$ and $F$ are positive, then all $W_{k,j}$ are positive. The numbers $B$ and $q_k$ can be chosen as follows: $B$ is any
integer with $B>H\sum_{k\in K}|k|$, and for a list $k_1,\dots,k_M$ of the elements of $K$ the integers $q_{k_1},q_{k_2},\dots$ are chosen
one after the other with

$$
q_{k_i}>H\sum_{k\in K}\sum_{j=1}^N|k|B^j+H\sum_{a<i}\sum_{j=1}^Nq_{k_a}|n_j| .
$$ (eq-array-choice-of-multipliers)
:::

:::{prf:proof}
For a family $(c_{k,j})$ of integers let $r_k=\sum_jc_{k,j}n_j$ and $s_j=\sum_kc_{k,j}k$. Then

$$
\sum_{k,j}c_{k,j}W_{k,j}=\sum_{j=1}^NB^js_j+\sum_{k\in K}q_kr_k .
$$ (eq-array-sum)

This proves (1). For (2) let $|c_{k,j}|\le H$, and let the sum be $0$. Suppose that some $r_k$ is not $0$, and let $i$ be the largest index
with $r_{k_i}\neq0$. Then $|r_{k_i}|\geq1$, and {eq}`eq-array-sum` gives

$$
q_{k_i}\le|q_{k_i}r_{k_i}|\le\sum_{j=1}^NB^j|s_j|+\sum_{a<i}q_{k_a}|r_{k_a}|
\le H\sum_{k\in K}\sum_{j=1}^N|k|B^j+H\sum_{a<i}\sum_{j=1}^Nq_{k_a}|n_j| ,
$$

against {eq}`eq-array-choice-of-multipliers`. So $r_k=0$ for all $k$, and $\sum_jB^js_j=0$. If some $s_j$ is not $0$, let $j$ be the
smallest such index. We divide by $B^j$ and see that $B$ divides $s_j$. But $0<|s_j|\le H\sum_k|k|<B$, a contradiction. So $s_j=0$ for all
$j$.

(3) If $W_{k,j}=0$, then (2) applies to the family that is $1$ at $(k,j)$ and $0$ elsewhere, because $H\geq1$. It gives $n_j=0$, which is
false. Let $W_{k,j}=W_{k',j'}$ for two different pairs. Then (2) applies to the family that is $1$ at $(k,j)$, $-1$ at $(k',j')$, and $0$
elsewhere. If $k\neq k'$, then the row $k$ gives $n_j=0$. If $k=k'$, then $j\neq j'$, and the row $k$ gives $n_j-n_{j'}=0$. Both are false.
The claim on positive elements is clear.
:::

:::{prf:proposition} Products of return blocks
:label: prop-return-block-product

Let $H\geq1$ and $d\geq1$ be integers, let $\varepsilon>0$, and let $\alpha,\gamma\in[0,1]$. Let $F$ be a return block for
$(d,\frac\varepsilon2)$ with the property $\mathrm{PP}_H(\alpha)$, and let $N=|F|$. Let $K$ be a return block for $(Nd,\frac\varepsilon2)$
with the property $\mathrm{PP}_H(\gamma)$. Let $W_{k,j}$ be the integers of {prf:ref}`lem-array-of-relations` for these $K$, $F$, and $H$,
and for numbers $B$ and $q_k$ chosen as there. Then the set $W=\{W_{k,j}:k\in K,\ 1\le j\le N\}$ is a return block for $(d,\varepsilon)$
with $N|K|$ elements and with the property $\mathrm{PP}_H(\alpha+(1-\alpha)\gamma)$.
:::

:::{prf:proof}
By {prf:ref}`lem-array-of-relations`(3) $W$ is a set of $N|K|$ nonzero integers. Let $t\in\mathbb{T}^d$. We apply the property of $K$ to the
$Nd$ points $B^jt_i$ with $1\le j\le N$ and $1\le i\le d$, and obtain $k\in K$ with $\|kB^jt_i\|<\frac\varepsilon2$ for all $i$ and $j$.
Then we apply the property of $F$ to the point $q_kt$, and obtain $j$ with $\|n_jq_kt\|_\infty<\frac\varepsilon2$. So

$$
\|W_{k,j}t\|_\infty\le\|kB^jt\|_\infty+\|q_kn_jt\|_\infty<\varepsilon .
$$

For the second property let $A\subseteq W$, and let $w\colon A\to[0,\infty)$ be a function. We extend $w$ to $W$ by $0$, write
$w_{k,j}=w(W_{k,j})$ and $w_k=\sum_jw_{k,j}$, and let $\omega=\sum_kw_k$ be the total weight. By the property of $K$ there is an
$H$-independent set $K'\subseteq K$ with $\sum_{k\in K'}w_k\geq\gamma\omega$. For every $k\in K\setminus K'$ the property of $F$, with the
weights $n_j\mapsto w_{k,j}$, gives a set $J_k\subseteq\{1,\dots,N\}$ such that $\{n_j:j\in J_k\}$ is $H$-independent and $\sum_{j\in
J_k}w_{k,j}\geq\alpha w_k$. Let

$$
W'=\{W_{k,j}:k\in K',\ 1\le j\le N\}\cup\{W_{k,j}:k\in K\setminus K',\ j\in J_k\} .
$$

The weight of $W'$ is at least

$$
\sum_{k\in K'}w_k+\alpha\sum_{k\in K\setminus K'}w_k=\alpha\omega+(1-\alpha)\sum_{k\in K'}w_k\geq\bigl(\alpha+(1-\alpha)\gamma\bigr)\omega .
$$

We show that $W'$ is $H$-independent. Let $(c_{k,j})$ be integers with $|c_{k,j}|\le H$, with $c_{k,j}=0$ if $W_{k,j}\notin W'$, and with
$\sum_{k,j}c_{k,j}W_{k,j}=0$. By {prf:ref}`lem-array-of-relations`(2) the equations {eq}`eq-array-row-column-system` hold. For $k\in
K\setminus K'$ the row $k$ is a relation between the elements $n_j$ with $j\in J_k$, so $c_{k,j}=0$ for all $j$. Therefore every column is a
relation between the elements of $K'$, and $c_{k,j}=0$ for all $k\in K'$ and all $j$.

The set $W'\cap A$ is $H$-independent ({prf:ref}`prop-height-independent-sets`(2)). It has the same weight as $W'$, because $w$ is $0$ on
$W\setminus A$.
:::

(sec-relation-determinants-proportional-independence)=
## Determinants of relations

For a finite set $F$ of integers let $L(F)$ be the lattice of its relations, and let $R(L(F))$ be the least normalised determinant of its
subgroups ({prf:ref}`def-least-normalised-determinant`). If $R(L(F))$ is large, then arbitrary points of the circle can be approximated on
$F$ by one rotation ({prf:ref}`cor-rotations-from-relation-determinants`). We show that $R(L(F))$ is large if almost all of $F$, for all
weights, is independent of a large height. For this we need vectors with small coordinates in subgroups of $\mathbb{Z}^s$ of small
determinant. They come from the volumes of the slices of a cube.

:::{prf:lemma} Projections and slices of a cube
:label: lem-cube-projection-volume

1. Let $m\geq1$ and $s\geq0$, and let $a_1,\dots,a_s\in\mathbb{R}^m$. The set $Z(a_1,\dots,a_s)=\{\sum_{i=1}^st_ia_i:0\le t_i\le1\}$ has the
   volume

   $$
     \lambda_m(Z(a_1,\dots,a_s))=\sum_J|\det(a_j)_{j\in J}| ,
   $$

   where $J$ runs through the subsets of $\{1,\dots,s\}$ with $m$ elements, and $(a_j)_{j\in J}$ is the matrix with these columns.
1. Let $0\le r<s$, let $V\subseteq\mathbb{R}^s$ be a linear subspace of dimension $r$, and let $P$ be the orthogonal projection of
   $\mathbb{R}^s$ onto $V^\perp$. For the volume $\lambda_{V^\perp}$ of the Euclidean space $V^\perp$

   $$
     \lambda_{V^\perp}(P([0,1]^s))\le\binom sr^{1/2} .
   $$
1. Let $1\le r\le s$, let $V\subseteq\mathbb{R}^s$ be a linear subspace of dimension $r$, and let $H>0$ be a real number. There is $w\in
   V^\perp$ with

   $$
     \lambda_V(\{v\in V:w+v\in[0,H]^s\})\geq H^r\binom sr^{-1/2} .
   $$
1. Let $1\le r\le s$, let $H>0$ be a real number, and let $M\le\mathbb{Z}^s$ be a subgroup of rank $r$ with $\det M<H^r\binom sr^{-1/2}$.
   There is $g\in M$ with $g\neq0$ and $|g_i|\le H$ for $1\le i\le s$.
:::

:::{prf:proof}
(1) We use induction on $m$, and for fixed $m$ induction on $s$. For $m=1$ the set is the interval from $\sum_i\min(a_i,0)$ to
$\sum_i\max(a_i,0)$, and its length is $\sum_i|a_i|$. Let $m\geq2$. For $s=0$ the set is $\{0\}$ and both sides are $0$. Let $s\geq1$, let
$a=a_s$, and let $Z'=Z(a_1,\dots,a_{s-1})$. If $a=0$, then the set does not change if $a_s$ is omitted, and the determinants with the column
$a_s$ are $0$. Let $a\neq0$ and $h=|a|$. If $U$ is an orthogonal matrix, then both sides of the formula stay the same if every $a_i$ is
replaced by $Ua_i$, because $Z(Ua_1,\dots,Ua_s)=U(Z(a_1,\dots,a_s))$ and $|\det U|=1$ ({prf:ref}`thm-linear-images-of-lebesgue-measure`).
Since $a/h$ belongs to an orthonormal basis of $\mathbb{R}^m$ ({prf:ref}`prop-finite-orthonormal-bases`(3)), there is an orthogonal matrix
$U$ for which $Ua=he_m$, where $e_m$ is the last vector of the standard basis. So we may assume that $a=he_m$.

Let $\pi\colon\mathbb{R}^m\to\mathbb{R}^{m-1}$ be the map that omits the last coordinate. For $x\in\pi(Z')$ the set of the real numbers $y$
with $(x,y)\in Z'$ is a compact interval $[\alpha,\beta]$, since $Z'$ is compact and convex. Since $a_s=he_m$, the set $Z(a_1,\dots,a_s)$
consists of the points $z+the_m$ with $z\in Z'$ and $0\le t\le1$. So the set of the $y$ with $(x,y)\in Z(a_1,\dots,a_s)$ is
$[\alpha,\beta+h]$. For $x\notin\pi(Z')$ both sets are empty. By Tonelli's theorem ({prf:ref}`thm-tonelli`)

$$
\lambda_m(Z(a_1,\dots,a_s))=\lambda_m(Z')+h\,\lambda_{m-1}(\pi(Z')) .
$$

By the induction hypothesis for $m$ and $s-1$ the first term is the sum of the numbers $|\det(a_j)_{j\in J}|$ over the sets $J$ with
$s\notin J$. We have $\pi(Z')=Z(\pi(a_1),\dots,\pi(a_{s-1}))$. By the induction hypothesis for $m-1$ the second term is the sum of the
numbers $h|\det(\pi(a_j))_{j\in J'}|$ over the subsets $J'$ of $\{1,\dots,s-1\}$ with $m-1$ elements. Expansion of the determinant along the
column $a_s=he_m$ shows that this number is $|\det(a_j)_{j\in J}|$ with $J=J'\cup\{s\}$.

(2) Let $m=s-r$, let $u_1,\dots,u_m$ be an orthonormal basis of $V^\perp$, and let $A$ be the matrix with the rows $u_1,\dots,u_m$. Then
$AA^{\mathsf T}$ is the unit matrix. The linear isometry $y\mapsto(\langle u_i,y\rangle)_i$ of $V^\perp$ onto $\mathbb{R}^m$ maps $Px$ to
$Ax$ for $x\in\mathbb{R}^s$, because $\langle u_i,Px\rangle=\langle u_i,x\rangle$. By {prf:ref}`prop-volume-in-euclidean-vector-spaces`(2)
the volume in question is $\lambda_m(A([0,1]^s))$. The set $A([0,1]^s)$ is the set $Z(a_1,\dots,a_s)$ for the columns $a_j$ of $A$. By (1),
the Cauchy–Schwarz inequality, and the Cauchy–Binet formula ({prf:ref}`prop-minors-exterior-power`(2)) its volume is

$$
\begin{aligned}
\sum_J|\det(a_j)_{j\in J}|&\le\binom sm^{1/2}\Bigl(\sum_J\bigl(\det(a_j)_{j\in J}\bigr)^2\Bigr)^{1/2}\\
&=\binom sm^{1/2}\det(AA^{\mathsf T})^{1/2}=\binom sr^{1/2} .
\end{aligned}
$$

(3) If $r=s$, then $V=\mathbb{R}^s$, and we take $w=0$. Let $r<s$ and $m=s-r$. Let $v_1,\dots,v_r$ and $u_1,\dots,u_m$ be orthonormal bases
of $V$ and of $V^\perp$. The map

$$
\Phi\colon\mathbb{R}^r\times\mathbb{R}^m\to\mathbb{R}^s,\qquad\Phi(y,z)=\sum_iy_iv_i+\sum_jz_ju_j
$$

is a linear isometry, so it preserves the volume. For $z\in\mathbb{R}^m$ let $f(z)=\lambda_r(\{y\in\mathbb{R}^r:\Phi(y,z)\in[0,H]^s\})$. By
Tonelli's theorem

$$
H^s=\int_{\mathbb{R}^m}f(z)\,dz .
$$

If $f(z)\neq0$, then $\Phi(0,z)=P\Phi(y,z)$ for some $y$ with $\Phi(y,z)\in[0,H]^s$, so $\Phi(0,z)$ belongs to $P([0,H]^s)=H\cdot
P([0,1]^s)$. The set $D$ of these $z$ has by (2) a measure of at most $H^m\binom sr^{1/2}$, and $\lambda_m(D)>0$ because the integral is not
$0$. If $f(z)<H^r\binom sr^{-1/2}$ held for all $z$, then the integral would be smaller than $H^{r+m}=H^s$. So there is $z$ with $f(z)\geq
H^r\binom sr^{-1/2}$. By {prf:ref}`prop-volume-in-euclidean-vector-spaces`(2) the point $w=\Phi(0,z)$ has the required property.

(4) Let $V$ be the span of $M$, a space of dimension $r$. Let $w$ be as in (3), and let $S=\{v\in V:w+v\in[0,H]^s\}$, which is a compact
set. An orthonormal basis of $V$ gives a linear isometry $\Psi$ of $V$ onto $\mathbb{R}^r$. The group $\Psi(M)$ is a lattice in
$\mathbb{R}^r$ whose covolume is $\det M$, by {eq}`eq-determinant-in-orthonormal-coordinates` in {prf:ref}`def-determinant-of-a-subgroup`.
Since $\lambda_r(\Psi(S))=\lambda_V(S)>\det M$, Blichfeldt's theorem ({prf:ref}`thm-blichfeldt`) gives two different points $v,v'\in S$ with
$g=v-v'\in M$. Both $w+v$ and $w+v'$ belong to $[0,H]^s$. So the coordinates of their difference $g$ have absolute value at most $H$.
:::

:::{prf:proposition} Relations of sets with large independent subsets
:label: prop-relation-determinant-proportional-independence

Let $u\geq1$ be a real number, let $H$ be an integer with $H\geq\sqrt{2e}\,u^3$, where $e=\exp(1)$, and let $F$ be a nonempty finite set of
integers with the property $\mathrm{PP}_H\bigl(1-\frac1{2u^2}\bigr)$.

1. The lattice $L(F)$ of the relations of $F$ satisfies $R(L(F))\geq u$.
1. For every $y\in\mathbb{T}^F$ there is $t\in\mathbb{T}$ with $\|y_n-nt\|\le\pi/u$ for every $n\in F$.
1. There is $t\in\mathbb{T}$ with $\|nt\|\geq\frac12-\frac\pi u$ for every $n\in F$.

Items (2) and (3) rest on {prf:ref}`thm-lattice-covering-energy`, which is stated on [](#sec-characters-of-a-lattice-small-vectors) without
proof.
:::

:::{prf:proof}
(1) Suppose that $R(L(F))<u$. By {prf:ref}`lem-minimal-normalised-determinant`(1) and (5) there is a subgroup $G\neq\{0\}$ of $L(F)$ such
that, with $k=\operatorname{rank}G$ and $J=\operatorname{supp}G$,

$$
\det G<u^k\qquad\text{and}\qquad|J|\le u^2k .
$$

We apply the property $\mathrm{PP}_H\bigl(1-\frac1{2u^2}\bigr)$ to the set $J\subseteq F$ with the weight $1$ for every element. There is an
$H$-independent set $J'\subseteq J$ with

$$
|J\setminus J'|\le\frac{|J|}{2u^2}\le\frac k2 .
$$

Let $G'=\{g\in G:g_n=0\text{ for all }n\in J\setminus J'\}$, and let $r$ be its rank. By {prf:ref}`cor-determinant-kernel-functional`(2) we
have $r\geq k-|J\setminus J'|\geq\frac k2>0$, so that $r\geq1$, and since $u\geq1$

$$
\det G'\le\det G<u^k\le u^{2r} .
$$

The elements of $G'$ vanish outside $J'$. So $G'$ is a subgroup of $\mathbb{Z}^{J'}$ with the same determinant, and for $s=|J'|$ we have
$r\le s\le u^2k\le2u^2r$. Since $r!\geq(r/e)^r$, which follows from $e^r\geq r^r/r!$,

$$
\binom sr^{1/2}\le\Bigl(\frac{s^r}{r!}\Bigr)^{1/2}\le\Bigl(\frac{es}r\Bigr)^{r/2}\le\bigl(\sqrt{2e}\,u\bigr)^r .
$$

Hence

$$
H^r\binom sr^{-1/2}\geq\Bigl(\frac H{\sqrt{2e}\,u}\Bigr)^r\geq u^{2r}>\det G' .
$$

By {prf:ref}`lem-cube-projection-volume`(4) there is $g\in G'$ with $g\neq0$ and $|g_n|\le H$ for all $n\in J'$. Since $g\in L(F)$, we have
$\sum_{n\in J'}g_nn=0$, against the $H$-independence of $J'$.

(2) and (3) follow from (1) and {prf:ref}`cor-rotations-from-relation-determinants`(1) and (3). If $R(L(F))=\infty$, that is, if
$L(F)=\{0\}$, then $\pi/R(L(F))=0$.
:::

(sec-uniform-bohr-separation)=
## Uniform separation

:::{prf:theorem} Uniform Bohr separation of Sidon sets
:label: thm-bohr-separation-sidon

1. For every real number $C\geq1$ there is an integer $d(C)\geq1$ with the following property: if $E$ is a set of nonzero integers with the
   Sidon constant $C(E)\le C$, then $\rho_{d(C)}(E)\geq\frac18$. In other words, there are points $t_1,\dots,t_{d(C)}$ of $\mathbb{T}$,
   which depend on $E$, such that

   $$
     \max_{1\le i\le d(C)}\|nt_i\|\geq\frac18\qquad\text{for every }n\in E .
   $$
1. For every real number $\gamma\in(0,1]$ there is an integer $d'(\gamma)\geq1$ such that $\rho_{d'(\gamma)}(E)\geq\frac18$ for every set
   $E$ of integers that has the property $\mathrm{PP}_H(\gamma)$ for some integer $H\geq1$.
1. There is an integer $d_0\geq1$ such that $\rho_{d_0}(E)\geq\frac18$ for every quasi-independent set $E$ of integers.

This theorem rests on {prf:ref}`thm-lattice-covering-energy`, which is stated on [](#sec-characters-of-a-lattice-small-vectors) without
proof.
:::

:::{prf:proof}
Let $H_0=10000$. Sets with the property $\mathrm{PP}_{H_0}(\gamma)$ and $\gamma>0$ do not contain $0$
({prf:ref}`prop-proportional-independence-properties`(2)).

*The case of the height $H_0$.* Let $0<\gamma\le1$. We show that there is an integer $d\geq1$ such that $\rho_d(E)\geq\frac18$ for every set
$E$ of integers with the property $\mathrm{PP}_{H_0}(\gamma)$. Suppose that there is no such $d$. Then for every $d'\geq1$ there is a set
$E$ with this property and with $\rho_{d'}(E)<\frac18$, and here $E\neq\varnothing$ because $\rho_{d'}(\varnothing)=\frac12$. By
{prf:ref}`prop-bohr-separation-radius`(2) it has a nonempty finite subset $F$ with $\rho_{d'}(F)<\frac18$, and $F$ has the property
$\mathrm{PP}_{H_0}(\gamma)$ as well ({prf:ref}`prop-proportional-independence-properties`(1)).

*Step 1: for every $d\geq1$ and $\varepsilon>0$ there is a return block for $(d,\varepsilon)$ with the property
$\mathrm{PP}_{H_0}(\gamma)$.* Let $l\geq0$ be an integer with $2^{-l}/8\le\varepsilon$, and let $F$ be a nonempty finite set with the
property $\mathrm{PP}_{H_0}(\gamma)$ and $\rho_{(l+1)d}(F)<\frac18$. Let $t\in\mathbb{T}^d$. For the $(l+1)d$ points $2^jt_i$ with $0\le
j\le l$ and $1\le i\le d$ there is $n\in F$ with $\|2^jnt_i\|<\frac18$ for all $i$ and $j$. If $\|y\|<\frac18$, then $\|2y\|=2\|y\|$. So
$2^l\|nt_i\|=\|2^lnt_i\|<\frac18$, and $\|nt\|_\infty<2^{-l}/8\le\varepsilon$. Hence $F$ is a return block for $(d,\varepsilon)$.

*Step 2: for every $l\geq1$, $d\geq1$, and $\varepsilon>0$ there is a return block for $(d,\varepsilon)$ with the property
$\mathrm{PP}_{H_0}(1-(1-\gamma)^l)$.* For $l=1$ this is Step 1. Suppose that it holds for $l$. Let $d$ and $\varepsilon$ be given. We choose
first a return block $F$ for $(d,\frac\varepsilon2)$ with the property $\mathrm{PP}_{H_0}(\gamma)$, and then, with $N=|F|$, a return block
$K$ for $(Nd,\frac\varepsilon2)$ with the property $\mathrm{PP}_{H_0}(1-(1-\gamma)^l)$. {prf:ref}`prop-return-block-product` gives a return
block for $(d,\varepsilon)$ with the property $\mathrm{PP}_{H_0}(\alpha)$, where

$$
\alpha=\gamma+(1-\gamma)\bigl(1-(1-\gamma)^l\bigr)=1-(1-\gamma)^{l+1} .
$$

*Step 3: the contradiction.* Let $u=16$, and let $l\geq1$ be so large that $(1-\gamma)^l\le\frac1{512}=\frac1{2u^2}$. By Step 2 there is a
return block $F$ for $(1,\frac18)$ with the property $\mathrm{PP}_{H_0}\bigl(1-\frac1{2u^2}\bigr)$. We have $2e<5.44<2.34^2$, and so
$\sqrt{2e}\,u^3<2.34\cdot4096<9600<H_0$. By {prf:ref}`prop-relation-determinant-proportional-independence`(3) there is $t\in\mathbb{T}$ with

$$
\|nt\|\geq\frac12-\frac\pi{16}>\frac12-\frac15>\frac18\qquad(n\in F) .
$$

This contradicts the definition of a return block for $(1,\frac18)$.

(1) Let $C\geq1$, and let $E$ be a set of nonzero integers with $C(E)\le C$. By {prf:ref}`thm-weighted-independent-extraction`(2) $E$ has
the property $\mathrm{PP}_{H_0}(\gamma)$ with $\gamma=10^{-11}C^{-2}H_0^{-3}=10^{-23}C^{-2}$. So we can take for $d(C)$ the number $d$ of
the first part of the proof for this $\gamma$.

(2) Let $E$ have the property $\mathrm{PP}_H(\gamma)$. Then it has the property $\mathrm{PP}_1(\gamma)$, by
{prf:ref}`prop-proportional-independence-properties`(1), and $0\notin E$. By {prf:ref}`prop-weighted-quasi-independence-sidon` we have
$C(E)\le C$ with $C=3\sqrt{6-3\gamma}\,\gamma^{-3/2}\geq1$. So $d'(\gamma)=d(C)$ has the required property.

(3) A quasi-independent set $E$ of integers does not contain $0$, and $C(E)\le3\sqrt3$ by {prf:ref}`prop-dissociated-sets-are-sidon`(1). So
$d_0=d(3\sqrt3)$ has the required property.
:::

The proof of {prf:ref}`thm-bohr-separation-sidon` is indirect, and it gives no upper bound for the numbers $d(C)$, $d'(\gamma)$, and $d_0$.
In Step 2 the dimension $Nd$ for the second return block depends on the number $N$ of elements of the first one, over which there is no
control. The value $\frac18$ has no special meaning. By {prf:ref}`prop-bohr-separation-radius`(3) it can be replaced by $\frac13$ if $d(C)$
is replaced by $3d(C)$. The assumption that $E$ does not contain $0$ cannot be omitted, by {prf:ref}`prop-bohr-separation-radius`(1). The
next example shows that the number of the rotations must grow with $C$, and that the rotations cannot be chosen in advance.

:::{prf:example} Dependence on the constant and on the set
:label: ex-bohr-separation-dimension

1. Let $d\geq1$. The set $F=\{1,2,\dots,8^d\}$ satisfies $C(F)\le8^{d/2}$ and $\rho_d(F)<\frac18$. So all numbers $d(C)$ with the property
   of {prf:ref}`thm-bohr-separation-sidon`(1) satisfy

   $$
     d(C)>\frac{2\log C}{\log8} .
   $$
1. Let $d\geq1$ and $t\in\mathbb{T}^d$. There is a set $E=\{n_1<n_2<\cdots\}$ of positive integers with $C(E)\le2$ and
   $\lim_{j\to\infty}\|n_jt\|_\infty=0$. So for no $d$ is there a point $t\in\mathbb{T}^d$ with $\inf_{n\in E}\|nt\|_\infty>0$ for all sets
   $E$ of nonzero integers with $C(E)\le2$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-sidon-constant-elementary`(1) $C(F)\le\sqrt{|F|}=8^{d/2}$. Let $t\in\mathbb{T}^d$. We divide $\mathbb{T}^d$ into the
$8^d$ cubes that are products of classes of intervals $[\frac a8,\frac{a+1}8)$ with $0\le a<8$. Two of the $8^d+1$ points $jt$ with $0\le
j\le8^d$ belong to the same cube, say $jt$ and $j't$ with $j<j'$. For $n=j'-j\in F$ we have $\|nt\|_\infty<\frac18$. So $\min_{n\in
F}\|nt\|_\infty<\frac18$ for every $t$. By {prf:ref}`prop-bohr-separation-radius`(2) the supremum $\rho_d(F)$ is attained, so it is also
less than $\frac18$. Now let $C\geq1$ and $d=d(C)$. If $8^{d/2}\le C$, then $C(F)\le C$ and $\rho_d(F)<\frac18$, against the property of
$d(C)$. So $8^{d(C)/2}>C$, which is the claim.

(2) As in (1), with $m^d$ cubes of side $\frac1m$, for every $s\in\mathbb{T}^d$ and every $m\geq1$ there is an integer $q\geq1$ with
$\|qs\|_\infty<\frac1m$. Let $n_1=1$. If $n_j$ is chosen, we take $q\geq1$ with $\|q(3n_jt)\|_\infty<\frac1j$ and let $n_{j+1}=3n_jq$. Then
$\|n_jt\|_\infty\to0$ and $n_{j+1}\geq3n_j$ for all $j$. The set $E$ is $2$-independent: let $\sum_jb_jn_j=0$ with integers $|b_j|\le2$,
only finitely many of which are not $0$, and suppose that $J$ is the largest index with $b_J\neq0$. Then

$$
n_J\le\sum_{j<J}2n_j\le2n_J\sum_{i=1}^{J-1}3^{-i}<n_J ,
$$

a contradiction. By {prf:ref}`lem-proportional-independence-sidon-constant` with $H=2$ we have $C(E)\le2$.
:::

(sec-bohr-closures-sidon)=
## Closures in the Bohr compactification

For $E\subseteq\mathbb{Z}$ let $K_E$ be the closure of $b(E)$ in $b\mathbb{Z}$. To study the measures on $K_E$ we separate the differences
of several points at the same time.

:::{prf:lemma} Simultaneous separation
:label: lem-simultaneous-bohr-separation

Let $0<\gamma\le1$, let $d=d'(\gamma)$ be a number as in {prf:ref}`thm-bohr-separation-sidon`(2), and let $r\geq1$ be an integer. Let
$E_0,\dots,E_{r-1}$ be pairwise disjoint sets of integers whose union $E$ has the property $\mathrm{PP}_1(\gamma)$. There are points
$t_0,\dots,t_r\in\mathbb{T}^d$ such that

$$
\|n(t_i-t_k)\|_\infty\geq\frac18\qquad\text{for all }0\le k<i\le r\text{ and }n\in E_k .
$$

This lemma rests on {prf:ref}`thm-lattice-covering-energy`, which is stated on [](#sec-characters-of-a-lattice-small-vectors) without proof.
:::

:::{prf:proof}
If $E=\varnothing$, there is nothing to prove. Let $E\neq\varnothing$. By {prf:ref}`prop-proportional-independence-properties`(2) $0\notin
E$. Let $I$ be the set of the triples $(i,k,n)$ with $0\le k<i\le r$ and $n\in E_k$. For $(i,k,n)\in I$ the set of the points
$(t_0,\dots,t_r)\in(\mathbb{T}^d)^{r+1}$ with $\|n(t_i-t_k)\|_\infty\geq\frac18$ is closed. By {prf:ref}`prop-compact-intersections`(1),
applied to the finite intersections of these sets, it suffices to find for every nonempty finite set $I_0\subseteq I$ a point that belongs
to the sets of all triples in $I_0$.

Let $T=\sum_{(i,k,n)\in I_0}|n|$, let $B>T$ be an integer, and let

$$
\varphi(i,k,n)=n(B^i-B^k)\qquad((i,k,n)\in I_0) .
$$

Let $(c_v)_{v\in I_0}$ be integers with $|c_v|\le1$. For $0\le j\le r$ let $s_j$ be the sum of the numbers $c_vn$ over the triples
$v=(j,k,n)\in I_0$ minus the sum of the numbers $c_vn$ over the triples $v=(i,j,n)\in I_0$. Then

$$
\sum_{v\in I_0}c_v\varphi(v)=\sum_{j=0}^rs_jB^j\qquad\text{and}\qquad|s_j|\le T<B .
$$

If the sum is $0$, then all $s_j$ are $0$: otherwise let $j$ be the smallest index with $s_j\neq0$. Then $B$ divides $s_j$, which is
impossible for $0<|s_j|<B$.

We use this first for families $c$ with one or two entries different from $0$. For one entry $c_v=1$ with $v=(i,k,n)$ we have $s_i=n\neq0$,
so $\varphi(v)\neq0$. Let $v=(i,k,n)$ and $v'=(i',k',n')$ be different triples in $I_0$, let $c_v=1$ and $c_{v'}=-1$, and let the other
entries be $0$. If $i>i'$, then $s_i=n\neq0$. If $i<i'$, then $s_{i'}=-n'\neq0$. If $i=i'$, then $s_i=n-n'$, and this is not $0$, because
$n=n'$ would give $k=k'$ by the disjointness of the sets $E_0,\dots,E_{r-1}$. So $\varphi$ is injective, and $W=\varphi(I_0)$ is a finite
set of nonzero integers.

We show that $W$ has the property $\mathrm{PP}_1(\gamma)$. Let $A\subseteq I_0$, and let $w\colon A\to[0,\infty)$. For $1\le i\le r$ let
$A_i$ be the set of the triples in $A$ with the first entry $i$. The map $(i,k,n)\mapsto n$ is injective on $A_i$, because $n$ determines
$k$, and its values belong to $E$. So there is a set $A_i'\subseteq A_i$ that carries at least the fraction $\gamma$ of the weight of $A_i$
and whose third entries form a quasi-independent set. The union $A'$ of the sets $A_i'$ carries at least the fraction $\gamma$ of the weight
of $A$. Suppose that $\sum_{v\in A'}c_v\varphi(v)=0$ with integers $|c_v|\le1$ that are not all $0$, let $c_v=0$ for $v\in I_0\setminus A'$,
and let $i$ be the largest first entry of a triple $v$ with $c_v\neq0$. By the claim above $s_i=0$. No triple $v=(i',i,n)$ has $c_v\neq0$,
since $i'>i$. So $s_i$ is the sum of the numbers $c_vn$ over the triples $v=(i,k,n)\in A_i'$, and $c_v=0$ for all these $v$, a
contradiction. So $\varphi(A')$ is quasi-independent.

By {prf:ref}`thm-bohr-separation-sidon`(2) and {prf:ref}`prop-bohr-separation-radius`(2) there is $t\in\mathbb{T}^d$ with
$\|n(B^i-B^k)t\|_\infty\geq\frac18$ for all $(i,k,n)\in I_0$. The points $t_j=B^jt$ for $0\le j\le r$ have the required property.
:::

:::{prf:theorem} Closures of Sidon sets
:label: thm-bohr-closure-sidon

Let $C\geq1$, let $E\subseteq\mathbb{Z}$ be a Sidon set with $C(E)\le C$, and let $K_E$ be the closure of $b(E)$ in $b\mathbb{Z}$.

1. Let $d(C)$ be a number as in {prf:ref}`thm-bohr-separation-sidon`(1). For every integer $z$ there is $t\in\mathbb{T}^{d(C)}$ with

   $$
     \max_{1\le i\le d(C)}\|(n-z)t_i\|\geq\frac18\qquad\text{for every }n\in E\text{ with }n\neq z .
   $$

   So no integer is an accumulation point of $E$ in the Bohr topology of $\mathbb{Z}$, and $E$ is closed and discrete in this topology.
1. The set $K_E$ is a Helson set in $b\mathbb{Z}$, and its Helson constant satisfies $\alpha(K_E)\le A(C)$ with a real number $A(C)$ that
   depends only on $C$.
1. The Haar measure of $K_E$ in $b\mathbb{Z}$ is $0$, and $K_E$ contains no nonempty open subset of $b\mathbb{Z}$. In particular $E$ is not
   dense in $\mathbb{Z}$ for the Bohr topology, and $b(E)$ is not dense in $b\mathbb{Z}$.

This theorem rests on {prf:ref}`thm-lattice-covering-energy`, which is stated on [](#sec-characters-of-a-lattice-small-vectors) without
proof.
:::

:::{prf:proof}
(1) The set $E'=\{n-z:n\in E,\ n\neq z\}$ consists of nonzero integers, and $C(E')\le C$ by {prf:ref}`prop-sidon-constant-elementary`(2) and
(3). So $\rho_{d(C)}(E')\geq\frac18$ by {prf:ref}`thm-bohr-separation-sidon`(1), and {prf:ref}`prop-bohr-separation-radius`(2) gives the
point $t$. By {prf:ref}`prop-bohr-separation-radius`(4) $z$ is not an accumulation point of $E$. This holds for every $z\in\mathbb{Z}$. For
$z\notin E$ it says that a neighbourhood of $z$ is disjoint from $E$, so $E$ is closed. For $z\in E$ it says that $z$ is isolated in $E$.

(2) The set $\mathbb{Z}$ is not a Sidon set ({prf:ref}`ex-sidon-constants-of-integers`(2)), so there is an integer $z\notin E$. For
$E'=\{n-z:n\in E\}$ we have $C(E')=C(E)$, and $K_{E'}=K_E-b(z)$ has the same Helson constant as $K_E$
({prf:ref}`prop-helson-sets-elementary`(3)). So we may assume that $0\notin E$. If $E=\varnothing$, then $\alpha(K_E)=0$. Let
$E\neq\varnothing$. Let

$$
\gamma=10^{-11}C^{-2},\qquad d=d'(\gamma),\qquad r=8^d,\qquad\varepsilon=\frac1{2r^2} ,
$$

where $d'(\gamma)$ is a fixed number as in {prf:ref}`thm-bohr-separation-sidon`(2). These numbers depend only on $C$, and $r\geq8$. By
{prf:ref}`thm-weighted-independent-extraction`(2) with $H=1$ the set $E$ has the property $\mathrm{PP}_1(\gamma)$. We show that there are no
pairwise disjoint compact sets $Q_0,\dots,Q_{r-1}\subseteq K_E$ and regular Borel probability measures $P_0,\dots,P_{r-1}$ on $b\mathbb{Z}$
such that $P_k$ is carried by $Q_k$ for every $k$ and $\Delta(P_i,P_k)\le\varepsilon$ for all $i$ and $k$. Then
{prf:ref}`thm-helson-many-measures`(2) shows that $K_E$ is a Helson set with $\alpha(K_E)\le A(C)$, where $A(C)=1/\delta(r,\varepsilon)$ and
$\delta(r,\varepsilon)$ is the number of that theorem.

Suppose that there are such sets and measures. Since $b\mathbb{Z}$ is normal ({prf:ref}`thm-compact-normal`), any two of the sets $Q_k$ have
disjoint open neighbourhoods, and by taking intersections we obtain pairwise disjoint open sets $U_0,\dots,U_{r-1}$ in $b\mathbb{Z}$ with
$Q_k\subseteq U_k$. Let $E_k=\{n\in E:b(n)\in U_k\}$. These sets are pairwise disjoint, and their union has the property
$\mathrm{PP}_1(\gamma)$ as a subset of $E$ ({prf:ref}`prop-proportional-independence-properties`(1)). Moreover $Q_k$ is contained in the
closure of $b(E_k)$: if $x\in Q_k$ and $U$ is an open neighbourhood of $x$, then $U\cap U_k$ is a neighbourhood of a point of $K_E$, so it
contains $b(n)$ for some $n\in E$, and $n\in E_k$. Let $t_0,\dots,t_r\in\mathbb{T}^d$ be points as in
{prf:ref}`lem-simultaneous-bohr-separation` for the sets $E_0,\dots,E_{r-1}$.

For $x\in b\mathbb{Z}$ and $s\in\mathbb{T}^d$ let $x(s)=(x(s_1),\dots,x(s_d))\in\mathbb{T}^d$. Let $\tau(y)=\max(0,1-8\|y\|)$ for
$y\in\mathbb{T}$, and let $h(y)=\prod_{l=1}^d\tau(y_l)$ for $y\in\mathbb{T}^d$. For $0\le i,k\le r$ let

$$
h_{i,k}(x)=h(x(t_i)-x(t_k))=h(x(t_i-t_k))\qquad(x\in b\mathbb{Z}) .
$$

The maps $x\mapsto x(s)$ are continuous homomorphisms, so {prf:ref}`lem-positive-definite-bumps`(4) with $\delta=\frac18$ applies to $h$ and
to $h_{i,k}$. We use the following facts.

- The function $h_{i,k}$ belongs to $A(b\mathbb{Z})$, it has values in $[0,1]$, and $\|h_{i,k}\|_A=1$. Moreover $h_{i,i}=1$ and
  $h_{i,k}=h_{k,i}$, since $\tau$ is an even function.
- Let $k<i$. For $n\in E_k$ we have $b(n)(t_i-t_k)=n(t_i-t_k)$, and a coordinate of this point has the norm at least $\frac18$. So
  $h_{i,k}(b(n))=0$. By continuity $h_{i,k}$ is $0$ on the closure of $b(E_k)$, hence on $Q_k$, and $\int h_{i,k}\,dP_k=0$. With
  {prf:ref}`prop-absolutely-convergent-fourier-series`(6) we obtain

  $$
    \int h_{i,k}\,dP_0\le\int h_{i,k}\,dP_k+\|h_{i,k}\|_A\,\Delta(P_0,P_k)\le\varepsilon .
  $$

  Since $h_{i,k}=h_{k,i}$, the integral is at most $\varepsilon$ for all $i\neq k$.
- We have $h(y)=\sum_{m\in\mathbb{Z}^d}\widehat h(m)e(m\cdot y)$ with absolute convergence, where $m\cdot y=\sum_lm_ly_l$, with $\widehat
  h(m)\geq0$ for all $m$ and with $\widehat h(0)=8^{-d}=\frac1r$. So for $x\in b\mathbb{Z}$

  $$
    \sum_{i,k=0}^rh_{i,k}(x)=\sum_{m\in\mathbb{Z}^d}\widehat h(m)\Bigl|\sum_{i=0}^re(m\cdot x(t_i))\Bigr|^2\geq\widehat
    h(0)(r+1)^2=\frac{(r+1)^2}r .
  $$

We integrate the last inequality with respect to $P_0$. The $r+1$ terms with $i=k$ contribute $r+1$, and the other $r(r+1)$ terms contribute
at most $\varepsilon$ each. So

$$
\frac{(r+1)^2}r\le(r+1)+r(r+1)\varepsilon=(r+1)\Bigl(1+\frac1{2r}\Bigr) ,
$$

that is, $1+\frac1r\le1+\frac1{2r}$, a contradiction.

(3) The group $b\mathbb{Z}$ is infinite, since $b$ is injective. So the first claim follows from (2) and
{prf:ref}`prop-helson-sets-haar-null`. In particular $K_E\neq b\mathbb{Z}$. If $E$ were dense in $\mathbb{Z}$ for the Bohr topology, then
$b(\mathbb{Z})$ would be contained in $K_E$, and $K_E=b\mathbb{Z}$, because $b(\mathbb{Z})$ is dense.
:::

{prf:ref}`thm-bohr-closure-sidon`(1) also says that $K_E\cap b(\mathbb{Z})=b(E)$, and that no element of $b(\mathbb{Z})$ is an accumulation
point of $b(E)$. The continuous homomorphisms $\mathbb{T}\to\mathbb{T}$ are the elements of $b(\mathbb{Z})$, by
{prf:ref}`ex-characters-of-tori`. So the accumulation points of $b(E)$ in $b\mathbb{Z}$ are homomorphisms that are not continuous. The next
corollary contains the converse of item (2), which is elementary, and a consequence for almost periodic functions.

:::{prf:corollary} Sidon sets and their closures
:label: cor-sidon-closure-characterisation

Let $E\subseteq\mathbb{Z}$ be nonempty, and let $K_E$ be the closure of $b(E)$ in $b\mathbb{Z}$.

1. We have $C(E)\le\alpha(K_E)$. The set $E$ is a Sidon set if and only if $K_E$ is a Helson set.
1. Let $E$ be a Sidon set, let $c>\alpha(K_E)$ be a real number, for instance $c>A(C(E))$ with the number of
   {prf:ref}`thm-bohr-closure-sidon`(2), and let $f\colon\mathbb{Z}\to\mathbb{C}$ be a uniform limit of functions of the form
   $n\mapsto\sum_{t\in S}a_te(nt)$ with finite sets $S\subseteq\mathbb{T}$ and $a_t\in\mathbb{C}$. There is a family
   $(c_t)_{t\in\mathbb{T}}$ of complex numbers with

   $$
     f(n)=\sum_{t\in\mathbb{T}}c_te(nt)\quad(n\in E)\qquad\text{and}\qquad\sum_{t\in\mathbb{T}}|c_t|\le c\,\sup_{n\in E}|f(n)| .
   $$

The existence of the number $A(C(E))$ and the claim that $K_E$ is a Helson set if $E$ is a Sidon set rest on
{prf:ref}`thm-lattice-covering-energy`, which is stated on [](#sec-characters-of-a-lattice-small-vectors) without proof.
:::

:::{prf:proof}
The group $b\mathbb{Z}$ is the dual of the discrete group $\mathbb{T}$. By duality ({prf:ref}`thm-pontryagin-van-kampen`) its characters are
the functions $x\mapsto e(x(t))$ with $t\in\mathbb{T}$, and different $t$ give different characters. So by
{prf:ref}`prop-absolutely-convergent-fourier-series`(1) the functions in $A(b\mathbb{Z})$ are the functions

$$
g(x)=\sum_{t\in\mathbb{T}}c_te(x(t))\qquad\text{with}\qquad\|g\|_A=\sum_{t\in\mathbb{T}}|c_t|<\infty ,
$$ (eq-absolutely-convergent-on-bohr)

and $g(b(n))=\sum_tc_te(nt)$ for $n\in\mathbb{Z}$.

(1) We may assume that $\alpha(K_E)<\infty$. Let $c>\alpha(K_E)$ be a real number, let $F\subseteq E$ be finite and nonempty, and let
$(a_n)_{n\in F}$ be complex numbers with $\sum_n|a_n|=1$. The set $b(F)$ is a finite subset of $K_E$, so $\alpha(b(F))\le\alpha(K_E)$
({prf:ref}`prop-helson-sets-elementary`(2)). Since $b$ is injective, there is a function $g$ as in {eq}`eq-absolutely-convergent-on-bohr`
with $\|g\|_A\le c$, with $a_ng(b(n))=|a_n|$ for all $n\in F$, and with $|g(b(n))|=1$. Then

$$
1=\sum_{n\in F}a_ng(b(n))=\sum_{t\in\mathbb{T}}c_t\sum_{n\in F}a_ne(nt)\le c\max_{t\in\mathbb{T}}\Bigl|\sum_{n\in F}a_ne(nt)\Bigr| .
$$

So $C(F)\le c$, and therefore $C(E)\le\alpha(K_E)$. If $K_E$ is a Helson set, then $\alpha(K_E)<\infty$ by
{prf:ref}`prop-helson-set-dual-criterion`, and $E$ is a Sidon set. The converse is {prf:ref}`thm-bohr-closure-sidon`(2).

(2) A function $n\mapsto\sum_{t\in S}a_te(nt)$ is $p\circ b$ with the continuous function $p(x)=\sum_{t\in S}a_te(x(t))$ on $b\mathbb{Z}$,
and $\sup_{x}|p(x)|=\sup_n|p(b(n))|$, since $b(\mathbb{Z})$ is dense. So if functions $p_j\circ b$ of this form converge uniformly to $f$,
then the functions $p_j$ converge uniformly on $b\mathbb{Z}$ to a continuous function $p$ with $p\circ b=f$. Since $E$ is nonempty and
$b(E)$ is dense in $K_E$, $\sup_{x\in K_E}|p(x)|=\sup_{n\in E}|f(n)|$. By the definition of the Helson constant there is $g\in
A(b\mathbb{Z})$ with $g=p$ on $K_E$ and $\|g\|_A\le c\sup_{n\in E}|f(n)|$. The coefficients $c_t$ of $g$ in
{eq}`eq-absolutely-convergent-on-bohr` have the required properties.
:::

% history

Blei wrote in 1972 that it was an open question whether the closure of every Sidon set of integers in the Bohr compactification is a Helson
set, and showed that for every irrational rotation there is a Sidon set whose orbit is dense in the circle (pp. 498–499 of
{cite}`Blei1972`). So no single irrational rotation separates all Sidon sets from zero; compare {prf:ref}`ex-bohr-separation-dimension`(2).
Ramsey called it a long-standing open problem in 1995 whether a Sidon set of integers can be dense in the Bohr compactification, and
referred to the book of López and Ross of 1975 for it {cite:p}`LopezRoss1975`, (p. 285 of {cite}`Ramsey1995`). He proved that such a set
exists if some Sidon set of integers has an accumulation point $q\in\mathbb{Z}$ for the Bohr topology. His dense set is a union of sets
$x+k(F-q)$ with integers $x$, finite sets $F$, and factors $k$ that grow so fast that relations between the elements of the union come from
relations within the single sets (Lemma 4, p. 287, and Proposition 5, pp. 288–289 of {cite}`Ramsey1995`).

Kunen and Rudin proved in 1999 that every Sidon subset of a set of differences $A-A$ is discrete in the Bohr topology, if $A$ is a sequence
of positive integers in which the quotients of consecutive terms are at least a constant greater than $1$, and they noted that it was
unknown whether there is a Sidon set that is not discrete in the Bohr topology (pp. 117 and 119 of {cite}`KunenRudin1999`). Kahane and
Katznelson considered random sets that contain each $n\geq1$ with a probability of at most a constant times $\frac1n$, independently. They
proved in 2007 that such a set is almost surely a Sidon set and not dense in the Bohr compactification, and asked whether the closure of a
Sidon set must be a Helson set, and whether it must have Haar measure $0$ (Théorème 1, p. 22, and p. 24 of {cite}`KahaneKatznelson2007`). In
a paper of 2008 they proved that such a set is almost surely discrete in the Bohr topology, and that its closure almost surely has Haar
measure $0$ (Théorème 1, p. 364 of {cite}`KahaneKatznelson2008`).

Graham and Hare made the question of density the second of the open problems of their book of 2013, and noted that the answer is negative
for the direct sums of cyclic groups of a fixed prime order (pp. xii and 135 of {cite}`GrahamHare2013`). Wells published in 2013 an argument
that no integer is an accumulation point of a Sidon set for the Bohr topology (Theorem 2.1, p. 176 of {cite}`Wells2013`), but his erratum
states that the proof has a gap and that the question whether a Sidon set of integers can be dense remained open (p. 147 of
{cite}`Wells2014`). Hare and Yang mentioned it as open in 2019 (p. 800 of {cite}`HareYang2019`).

The main results of this page are from Lupini's preprint of 2026, which has not been refereed. It contains the uniform separation (Theorem
3.3 of {cite}`LupiniSidon2026`) and the theorem on closures (Theorem 4.4 of {cite}`LupiniSidon2026`), and so answers the questions above for
the group of the integers. The preprint does not treat other groups. Its method starts from independent subsets that carry a fixed
proportion of arbitrary weights, which go back to Bourgain (pp. 138–139 and the Remark on p. 144 of {cite}`Bourgain1985`), and increases the
proportion by products of return blocks. The last step is a bound for the approximation by one rotation. It follows from a covering theorem
in a preprint of Letwin, Reis, and Rothvoss of 2026, which has not been refereed either (Theorem 4.1, p. 12 of
{cite}`LetwinReisRothvoss2026`), and for which Lupini's preprint contains another proof. The bound for the Helson constant uses the
criterion of {prf:ref}`thm-helson-many-measures`, whose proof in the preprint adapts a method of Herz (Proposition 1, p. 208 of
{cite}`Herz1972`).

% formalisation-note

A search of Mathlib and Tau Ceti found no Bohr compactification, no Sidon sets in the sense of harmonic analysis, and no Helson sets. For
slices of a cube Tau Ceti has a stronger bound than {prf:ref}`lem-cube-projection-volume`(3) if the cube is symmetric: the file
`TauCeti/MeasureTheory/Measure/Lebesgue/CubeSlice.lean` proves that every linear subspace of dimension $r$ meets the cube $[-1,1]^s$ in a
set of volume at least $2^r$. Together with Minkowski's theorem on convex bodies this gives {prf:ref}`lem-cube-projection-volume`(4) without
the binomial coefficient. The set of {prf:ref}`lem-cube-projection-volume`(1) is the `parallelepiped` of a finite family in
`Mathlib/MeasureTheory/Measure/Haar/OfBasis.lean`, but the search found no formula for its volume if the family has more vectors than the
dimension. A pigeonhole form of Siegel's lemma, on small integral solutions of a system of linear equations, is in
`Mathlib/NumberTheory/SiegelsLemma.lean`.
