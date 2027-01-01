(sec-borel-complexity-of-exactness-for-operator-spaces)=
# Borel complexity of exactness for operator spaces

Whether an operator space of a given finite dimension, which is at least two, can be approximated arbitrarily well by spaces of matrices is
a property of the third level of the Borel hierarchy, and of no lower level.

The spaces with this property are called $1$-exact. The complexity is measured in the weak topology on the set of all operator spaces of a
given dimension, where a sequence converges if the norms of the matrices of each fixed size over suitable bases converge. The exactness
constant $\operatorname{ex}(E)\geq1$ measures how far a space $E$ is from the spaces of matrices, and $E$ is $1$-exact if and only if
$\operatorname{ex}(E)=1$.

For example, there are pairs $u_1,u_2,\dots$ of unitary matrices that converge, in the norms of all noncommutative polynomials, to the two
canonical unitary elements of the reduced C*-algebra of the free group with two generators. A set $M$ of positive integers gives an operator
space of dimension two, the plane that encodes the pairs $u_m$ with $m\in M$ together with the limit pair. This plane is $1$-exact if and
only if the set $M$ is finite ({prf:ref}`prop-planes-finite-sets`).

This page contains, as its main results, the exact Borel class of the set of the $1$-exact spaces: it is $\boldsymbol{\Pi}^0_3$-complete for
operator spaces of every dimension $n\geq2$, for homogeneous Hilbertian operator spaces of every dimension $n\geq2$, and for operator
systems of every dimension $n\geq3$ ({prf:ref}`thm-one-exact-complexity`). The same holds inside every nonempty weakly open set, where
moreover the exactness constants of a weakly continuous family of spaces are given by the formula $1+\delta\limsup_na_n$
({prf:ref}`thm-local-exactness`). The third main result is that the points at which weak convergence implies strong convergence form a
weakly nowhere dense set, that every strongly separable set is weakly meagre, and that the set of the $1$-exact spaces is weakly dense and
weakly meagre ({prf:ref}`thm-weak-strong-continuity`).

It also contains the upper bound for the Borel class ({prf:ref}`prop-one-exact-upper-bound`), bases that are adapted to the constructions
({prf:ref}`def-distinguished-basis` and {prf:ref}`lem-distinguished-bases`), the joins of a given space with the matrices of a pair of
unitary elements, which are the building blocks of all constructions ({prf:ref}`def-local-join`, {prf:ref}`def-join-of-a-pair`, and
{prf:ref}`lem-local-joins`), the recovery of the pair from the join ({prf:ref}`lem-local-join-recovery`), a uniform gap for a pair that is
left out ({prf:ref}`lem-uniform-gap-blocks`), blocks whose contribution can be tuned continuously ({prf:ref}`def-interpolated-blocks` and
{prf:ref}`lem-tuned-blocks`), a $\boldsymbol{\Pi}^0_3$-complete set of sequences ({prf:ref}`lem-null-sequences-pi03`), a domination property
of operator systems of finite dimension ({prf:ref}`lem-system-domination`), joins that are not weak limits of points of continuity
({prf:ref}`prop-join-not-limit`), and the weak density of the $1$-exact spaces whose dual is not $1$-exact
({prf:ref}`cor-exact-dual-not-exact`).

**Conventions.** Linear spaces are complex, and inner products are linear in the first variable. Operator spaces, their matrix norms,
completely bounded maps, and operator systems are those of [](#sec-operator-spaces-and-operator-systems). For a linear map $L\colon E\to F$
let $L_k\colon M_k(E)\to M_k(F)$ be the map that applies $L$ to every entry. For $a\in M_k$ and $z\in E$ the matrix $a\otimes z\in M_k(E)$
has the entries $a_{pq}z$. If $f_1,\dots,f_d$ is a basis of $E$, then $f_1^*,\dots,f_d^*$ are its coordinate functionals. Since
$(f_j^*)_k(\sum_ia_i\otimes f_i)=a_j$, {prf:ref}`prop-cb-functional`(1) gives

$$
\|a_j\|\leq\|f_j^*\|\,\Bigl\|\sum_{i=1}^da_i\otimes f_i\Bigr\|\qquad\text{for }k\geq1,\ a_1,\dots,a_d\in M_k,\text{ and }j\leq d.
$$ (eq-join-coefficients)

The sets $OS_n$, $OSy_n$, and $HH_n$ of the operator spaces, of the operator systems, and of the homogeneous Hilbertian operator spaces of
dimension $n$, with their strong and weak topologies, their admissible bases, and the convergence of bases at every level, are those of
[](#sec-completely-bounded-banach-mazur-distance). The exactness constant and the $1$-exact spaces are those of
{prf:ref}`def-exactness-constant`. A point of continuity of one of these sets is a point at which the identity map from the weak to the
strong topology is continuous. The matrices in $M_9(\mathcal{A})$ have the rows and the columns $0,1,\dots,8$, and $e_{ij}\otimes h$ has the
entry $h$ at the place $(i,j)$ and $0$ elsewhere. For an element $h$ of a C*-algebra let $\operatorname{Re}h=(h+h^*)/2$ and
$\operatorname{Im}h=(h-h^*)/(2i)$. Sequences $a\in[0,1]^{\mathbb{N}}$ are written $a=(a_n)_{n\geq1}$, and $[0,1]^{\mathbb{N}}$ has the
product topology.

(sec-one-exact-upper-bound)=
## The upper bound, and a family of planes

:::{prf:proposition} Upper bound for the Borel class
:label: prop-one-exact-upper-bound

Let $n\geq1$, and let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$ with the weak topology.

1. For every $s>1$ the set $\{E\in\mathcal{X}:\operatorname{ex}(E)<s\}$ is a countable union of closed sets.
1. For every $t\geq1$ the sets $\{E\in\mathcal{X}:\operatorname{ex}(E)\leq t\}$ and $\{E\in\mathcal{X}:\operatorname{ex}(E)=t\}$ are
   $\boldsymbol{\Pi}^0_3$ sets. In particular the set of the $1$-exact points of $\mathcal{X}$ is a $\boldsymbol{\Pi}^0_3$ set.
:::

:::{prf:proof}
(1) Let $\mathcal{X}$ be $OS_n$ or $OSy_n$. By {prf:ref}`def-exactness-constant` and {prf:ref}`prop-exactness-constant-systems`,
$\operatorname{ex}(E)$ is the infimum of the distances $d_{\mathrm{cb}}(E,F)$ of $E$ to the matricial points $F$ of $\mathcal{X}$. The set
of the matricial points is separable for the strong topology ({prf:ref}`prop-strongly-separable-subspaces`(3)). Since this topology is
metrizable ({prf:ref}`prop-level-distances`(5)), there is a sequence $F_1,F_2,\dots$ of matricial points that is dense in the set. Since
$d_{\mathrm{cb}}(E,F_j)\leq d_{\mathrm{cb}}(E,F)\,d_{\mathrm{cb}}(F,F_j)$, we have $\operatorname{ex}(E)=\inf_jd_{\mathrm{cb}}(E,F_j)$, and
so

$$
\{E\in\mathcal{X}:\operatorname{ex}(E)<s\}=\bigcup_{j\geq1}\bigcup_{m>1/(s-1)}\Bigl\{E\in\mathcal{X}:d_{\mathrm{cb}}(E,F_j)\leq s-\frac1m\Bigr\}.
$$

The sets on the right side are weakly closed by {prf:ref}`prop-weak-operator-spaces`(2). The weak topology of $HH_n$ is the subspace
topology of $OS_n$, and so the claim for $HH_n$ follows from the one for $OS_n$.

(2) By (1) the set $\{\operatorname{ex}\leq t\}=\bigcap_{j\geq1}\{\operatorname{ex}<t+\frac1j\}$ is a countable intersection of countable
unions of closed sets, that is, a $\boldsymbol{\Pi}^0_3$ set. For $t>1$ the set $\{\operatorname{ex}<t\}$ belongs to
$\boldsymbol{\Sigma}^0_2$ by (1), and it is empty for $t=1$ ({prf:ref}`prop-exactness-constant-distance`(1)). So its complement belongs to
$\boldsymbol{\Pi}^0_2\subseteq\boldsymbol{\Pi}^0_3$, and $\{\operatorname{ex}=t\}$ is the intersection of two $\boldsymbol{\Pi}^0_3$ sets
({prf:ref}`prop-hierarchy-inclusions` and {prf:ref}`prop-hierarchy-closure`).
:::

The following planes show in a simple way how a space that is not $1$-exact arises as a weak limit of $1$-exact spaces.

:::{prf:proposition} Planes of sets of separated pairs
:label: prop-planes-finite-sets

Let $A_\infty=C^*_r(\mathbb{F}_2)$ and $u_\infty$ be the C*-algebra and the pair of its canonical unitary elements, and let $A_n=M_{d_n}$
and $u_n$, $n\geq1$, be the algebras and the pairs of {prf:ref}`lem-free-pairs`. For a set $M$ of positive integers let
$M^+=M\cup\{\infty\}$, and let $H_M$ be the plane of the pair of the unitary elements $(u_{m,1})_{m\in M^+}$ and $(u_{m,2})_{m\in M^+}$ of
the C*-algebra $\prod_{m\in M^+}A_m$ ({prf:ref}`def-unitary-plane`).

1. If $M$ is finite, then $H_M$ is $1$-exact.
1. There is $\delta>0$ such that $\operatorname{ex}(H_M)\geq1+\delta$ for every infinite set $M$.
:::

:::{prf:proof}
Let $u_M$ be the pair that defines $H_M$. Its elements are unitary ({prf:ref}`prop-product-functional-calculus`(1)).

(1) By {prf:ref}`prop-unitary-plane-matrix-norms`(2) the space $H_M$ is completely isometric to a linear subspace of the finite product of
the spaces $C(U(2),M_5(A_m))$ with $m\in M^+$. The C*-algebra $A_\infty$ is exact by {prf:ref}`thm-free-group-exact`, and the algebras
$M_{d_n}$ are nuclear and hence exact. So these spaces are $1$-exact by {prf:ref}`cor-exact-algebras-permanence`(2) and (3), and $H_M$ is
$1$-exact by {prf:ref}`prop-exactness-constant-operations`(1) and (2).

(2) Let $\alpha=(2+\sqrt3)/2<2$ be the number of {prf:ref}`lem-free-pairs`, and let $\delta$ be the number of
{prf:ref}`lem-unitary-plane-uniform` for $r=2$ and $\varepsilon=(2-\alpha)/4$. Let $M$ be infinite, let $m_1<m_2<\dotsb$ be its elements,
and let $M_k=\{m_1,\dots,m_k\}$. By {prf:ref}`prop-unitary-plane-matrix-norms`(2) the level norms of the orthonormal basis $x_{u_M},y_{u_M}$
of $H_M$ are the suprema over $m\in M^+$ of the level norms of the bases of the planes $H(u_m)$. So for $k\to\infty$ the orthonormal bases
of the spaces $H_{M_k}$ converge at every level to that of $H_M$ ({prf:ref}`def-marked-bases`). The inverse of the marked map $H_M\to
H_{M_k}$ is the matching map $J_k\colon H_{M_k}\to H_M$. By {prf:ref}`thm-continuity-points-exactness`(1), for the space $H_M\in HH_2$,

$$
\limsup_{k\to\infty}\|J_k\|_{\mathrm{cb}}\leq\operatorname{ex}(H_M).
$$

Let $k\geq1$ and $n=m_{k+1}$. By {prf:ref}`prop-unitary-plane-matrix-norms`(2) and {prf:ref}`prop-unitary-plane-homogeneous`(4) the norm
$\|J_k\|_{\mathrm{cb}}$ is at least the completely bounded norm of the map $F\colon H_{M_k}\to M_5(M_{d_n})$ that belongs to the pairs
$u_{M_k}$ and $u_n$. If we had $\|F\|_{\mathrm{cb}}\leq1+\delta$, then {prf:ref}`lem-unitary-plane-uniform`(1) would give a unital
completely positive map $\psi\colon\prod_{m\in M_k^+}A_m\to M_{d_n}$ that maps the elements of $u_{M_k}$ to elements at a distance of less
than $(2-\alpha)/4$ from those of $u_n$. Since $n\notin M_k^+$, this contradicts {prf:ref}`lem-omitted-pair`. So
$\|J_k\|_{\mathrm{cb}}>1+\delta$ for all $k$, and $\operatorname{ex}(H_M)\geq1+\delta$.
:::

(sec-local-joins)=
## Joins with a pair of unitary elements

In this subsection a space $F$ is modified by a second summand on the same coordinates. The second summand contains the matrices of a pair
of unitary elements. If the parameters are small, the result is close to $F$, and nevertheless the pair can be recovered from it.

:::{prf:definition} Distinguished bases
:label: def-distinguished-basis

Let $\mathcal{X}$ be one of the sets $OS_d$ with $d\geq2$, $OSy_d$ with $d\geq3$, and $HH_d$ with $d\geq2$, and let $F\in\mathcal{X}$. A
*distinguished basis* of $F$ is an admissible basis $f=(f_1,\dots,f_d)$ of $F$ with the following property.

1. If $\mathcal{X}$ is $OS_d$ or $HH_d$, then $\|f_1\|=\|f_1^*\|=1$. We put $x=f_1$ and $y=f_2$.
1. If $\mathcal{X}=OSy_d$, then $\|f_2\|=1$, and the functionals $\varphi_+=f_1^*+f_2^*$ and $\varphi_-=f_1^*-f_2^*$ satisfy
   $\|\varphi_+\|=\|\varphi_-\|=1$. We put $x=f_2$ and $y=f_3$. By {prf:ref}`def-marked-bases`, $f_1=1$ in this case.
:::

In case (2) we have $\varphi_\pm(1)=1$, $\varphi_\pm(x)=\pm1$, and $\varphi_\pm(f_j)=0$ for $j\geq3$. If $\mathcal{X}=HH_d$, then every
orthonormal basis is distinguished.

:::{prf:lemma} Existence of distinguished bases
:label: lem-distinguished-bases

Let $\mathcal{X}$ be one of the sets $OS_d$ with $d\geq2$, $OSy_d$ with $d\geq3$, and $HH_d$ with $d\geq2$. Every $F\in\mathcal{X}$ has a
distinguished basis.
:::

:::{prf:proof}
For $HH_d$ every orthonormal basis has the property. Let $\mathcal{X}=OS_d$, and let $f_1\in F$ with $\|f_1\|=1$. By
{prf:ref}`thm-hahn-banach` there is a functional $\varphi$ on $F$ with $\|\varphi\|=1=\varphi(f_1)$. If $f_2,\dots,f_d$ is a basis of the
kernel of $\varphi$, then $f_1^*=\varphi$ for the basis $f_1,\dots,f_d$.

Let $\mathcal{X}=OSy_d$, and let $F$ be an operator system in the C*-algebra $A$. Since $F$ is spanned by its self-adjoint elements and has
dimension at least $2$, there is a self-adjoint element $z\in F$ that is not a multiple of $1$. Let $s$ be the smallest and $t$ the largest
number in the spectrum of $z$. Then $s<t$, and $x=(2z-(s+t)1)/(t-s)\in F$ is self-adjoint, its spectrum is contained in $[-1,1]$, and it
contains $-1$ and $1$. So $\|x\|=1$, and

$$
|\alpha\pm\beta|\leq\|\alpha1+\beta x\|\qquad\text{for all }\alpha,\beta\in\mathbb{C}
$$

by {prf:ref}`cor-functional-calculus`. By {prf:ref}`thm-hahn-banach` there are functionals $\varphi_\pm$ on $F$ with $\|\varphi_\pm\|=1$ and
$\varphi_\pm(\alpha1+\beta x)=\alpha\pm\beta$. They are unital, and they are complete contractions ({prf:ref}`prop-cb-functional`(1)). So
they are completely positive by {prf:ref}`prop-unital-complete-contraction`(2), and they have real values at self-adjoint elements
({prf:ref}`prop-operator-system-order`(1)). We extend $1,x$ by self-adjoint elements $z_3,\dots,z_d$ to a basis of $F$, and we put $f_1=1$,
$f_2=x$, and

$$
f_j=z_j-\tfrac12\bigl(\varphi_+(z_j)+\varphi_-(z_j)\bigr)1-\tfrac12\bigl(\varphi_+(z_j)-\varphi_-(z_j)\bigr)x\qquad\text{for }3\leq j\leq d.
$$

This is a basis of self-adjoint elements, and $\varphi_\pm(f_j)=0$ for $j\geq3$. So $\varphi_+$ and $\varphi_-$ have the same values at the
basis as $f_1^*+f_2^*$ and $f_1^*-f_2^*$.
:::

:::{prf:definition} Joins
:label: def-local-join

Let $\mathcal{X}$ be one of the sets of {prf:ref}`def-distinguished-basis`, let $F\in\mathcal{X}$, let $f=(f_1,\dots,f_d)$ be a
distinguished basis of $F$, and let $0<\theta<1$.

If $\mathcal{X}$ is $OS_d$ or $OSy_d$, let $G$ be the group with one element, which acts trivially on $F$. If $\mathcal{X}=HH_d$, let
$G=U(d)$ be the compact group of the unitary $d\times d$ matrices, which acts on $F$ by the linear maps with

$$
gf_j=\sum_{i=1}^dg_{ij}f_i\qquad\text{for }g=[g_{ij}]\in U(d)\text{ and }j\leq d.
$$

In all cases $G$ acts on $F$ by completely isometric maps, for $HH_d$ by {prf:ref}`lem-homogeneous-unitaries`(2). For a C*-algebra $C$ let
$C(G,C)\subseteq\prod_{g\in G}C$ be the C*-algebra of the continuous functions on $G$ with values in $C$. For a linear map $L\colon F\to C$
let

$$
L^G\colon F\to C(G,C),\qquad L^G(z)(g)=L(gz).
$$

If $G$ has one element, then $C(G,C)=C$ and $L^G=L$. Let $\kappa\colon F\to F$ be the linear map with $\kappa(f_j)=(1-\theta)f_j$ for all
$j\leq d$, except that $\kappa(f_1)=f_1=1$ if $\mathcal{X}=OSy_d$.

Let $I$ be a nonempty set, and for $i\in I$ let $L_i\colon F\to C_i$ be a linear map into a C*-algebra $C_i\neq0$, with
$\sup_i\|L_i\|_{\mathrm{cb}}<\infty$. If $\mathcal{X}=OSy_d$, we require moreover that $C_i$ has a unit $1$, that $L_i(1)=1$, and that
$L_i(z^*)=L_i(z)^*$ for all $z\in F$. The *join* of $F$ with the family $(L_i)_{i\in I}$ is the linear space $F$ with the matrix norms

$$
\|z\|=\max\Bigl\{\|\kappa_k(z)\|_{M_k(F)},\ \sup_{i\in I}\|(L_i^G)_k(z)\|\Bigr\}\qquad\text{for }k\geq1\text{ and }z\in M_k(F).
$$ (eq-join-norm)

It is denoted by $F[L_i:i\in I]$. It is an operator space: if $D_0$ is a C*-algebra with $F\subseteq D_0$, then {eq}`eq-join-norm` is the
norm of the image of $z$ under the injective linear map

$$
F\to D_0\oplus\prod_{i\in I}C(G,C_i),\qquad z\mapsto\bigl(\kappa(z),(L_i^G(z))_{i\in I}\bigr),
$$ (eq-join-embedding)

by {prf:ref}`prop-operator-space-sums`(1). We regard $f$ as a basis of the join.
:::

Since $G$ acts by complete isometries, $\|L^G_k\|=\|L_k\|$ for all $k\geq1$. Indeed $\|L^G_k(z)\|=\sup_g\|L_k(gz)\|\leq\|L_k\|\,\|z\|$ for
$z\in M_k(F)$, where $g$ acts on every entry of $z$, and the value of $L^G(z)$ at the unit element of $G$ is $L(z)$. The number $\theta$
does not occur in the notation for the join. Smaller families give smaller norms: for nonempty $I'\subseteq I$ the identity map $F[L_i:i\in
I]\to F[L_i:i\in I']$ is a complete contraction.

:::{prf:definition} The join of a pair of unitary elements
:label: def-join-of-a-pair

Let $\mathcal{X}$, $F$, $f$, $x$, $y$, and $\theta$ be as in {prf:ref}`def-local-join`, and let $0<\lambda\leq\frac18$. Let $u=(u_1,u_2)$ be
a pair of unitary elements of a C*-algebra $\mathcal{A}\neq0$ with unit. Let

$$
h(u)=(h_1(u),h_2(u),h_3(u),h_4(u))=(\operatorname{Re}u_1,\operatorname{Im}u_1,\operatorname{Re}u_2,\operatorname{Im}u_2),
$$

and let $A(u)$ and $B$ be the self-adjoint matrices

$$
A(u)=e_{00}\otimes1+\lambda\sum_{j=1}^4e_{2j,2j}\otimes h_j(u),\qquad B=\lambda\sum_{i=0}^7(e_{i,i+1}+e_{i+1,i})\otimes1
$$

in $M_9(\mathcal{A})$. Let $L_u\colon F\to M_9(\mathcal{A})$ be the linear map with $L_u(x)=A(u)$ and $L_u(y)=B$ that maps every other
element of the basis $f$ to $0$, except that $L_u(1)=1$ if $\mathcal{X}=OSy_d$. The *join of the pair* $u$ is the operator space
$J(u)=F[L_u]$. It is defined, because $L_u$ is completely bounded ({prf:ref}`prop-finite-dimensional-cb`), and because, if
$\mathcal{X}=OSy_d$, the basis $f$ and its images under $L_u$ are self-adjoint.
:::

So $A(u)$ is a diagonal matrix, and $B$ is, up to the factor $\lambda$, the matrix of the path through the places $0,1,\dots,8$. The real
and the imaginary parts occur because the elements of the basis of an operator system are self-adjoint.

:::{prf:lemma} Rules for joins
:label: lem-local-joins

Let $\mathcal{X}$, $F$, $f$, $\theta$, and $\lambda$ be as in {prf:ref}`def-local-join` and {prf:ref}`def-join-of-a-pair`.

1. Let $u$ be a pair of unitary elements of a C*-algebra $\mathcal{A}\neq0$ with unit, and let $\alpha,\beta\in\mathbb{C}$ with
   $|\alpha|^2+|\beta|^2\leq1$. Then

   $$
     \|\alpha A(u)+\beta B\|\leq1-\tfrac14(1-|\alpha|^2).
   $$

   In particular $\|A(u)\|=1$.
1. If $\mathcal{X}$ is $OS_d$ or $OSy_d$, then every join $F[L_i:i\in I]$ is a point of $\mathcal{X}$ with the admissible basis $f$. If
   $\mathcal{X}=HH_d$, then this holds if $L_i=L_u$ for some $i\in I$ and some pair $u$, and if $\|L_i(z)\|\leq\|z\|$ for all $i\in I$ and
   all $z\in F$. In all cases $G$ acts on these joins by completely isometric maps.
1. Let $\Omega\subseteq\mathcal{X}$ be weakly open with $F\in\Omega$. There is $\varepsilon\in(0,1)$, which depends only on $\Omega$, $F$,
   and $f$, with the following property. Let $0<\theta\leq\varepsilon$, let $F[L_i:i\in I]$ be a join that is a point of $\mathcal{X}$ with
   the admissible basis $f$, and suppose that for every $i\in I$ there is a complete contraction $L_i'\colon F\to C_i$ with
   $\|L_i-L_i'\|_{\mathrm{cb}}\leq\varepsilon$. Then $F[L_i:i\in I]\in\Omega$.
1. For every $\varepsilon>0$ there is $\lambda_0\in(0,\frac18]$, which depends only on $\varepsilon$, $F$, and $f$, such that for
   $0<\lambda\leq\lambda_0$ and for every pair $u$ as in (1) there is a complete contraction $L_u'\colon F\to M_9(\mathcal{A})$ with
   $\|L_u-L_u'\|_{\mathrm{cb}}\leq\varepsilon$. So, if $\Omega$ and $\varepsilon$ are as in (3), if $\theta\leq\varepsilon$, and if
   $\lambda\leq\lambda_0$, then $J(u)\in\Omega$ for every such pair $u$.
1. If $F$ is $1$-exact, if $I$ is finite, and if the C*-algebras $C_i$ are exact, then $F[L_i:i\in I]$ is $1$-exact.
1. For $n\geq1$ let $u_n$ be a pair of unitary elements of a C*-algebra $\mathcal{A}_n\neq0$ with unit, and let $(u_n)$ converge strongly to
   the pair $u$. Then for every $k\geq1$ and every $\varepsilon>0$ there is $N$ such that

   $$
     \Bigl|\,\bigl\|(L_{u_n}^G)_k(z)\bigr\|-\bigl\|(L_u^G)_k(z)\bigr\|\,\Bigr|\leq\varepsilon\max_{j\leq d}\|a_j\|
   $$

   for all $n\geq N$ and all $z=\sum_ja_j\otimes f_j$ with $a_1,\dots,a_d\in M_k$. In particular the bases $f$ of the joins $J(u_n)$
   converge at every level to the basis $f$ of $J(u)$.
:::

:::{prf:proof}
(1) Let first $|\alpha|^2+|\beta|^2=1$, let $s=|\alpha|$ and $h=|\beta|$, and let $\mathcal{A}\subseteq B(K)$ for a Hilbert space $K$
({prf:ref}`thm-gelfand-naimark`). We write $\alpha A(u)+\beta B$ as a matrix with four blocks for the decomposition $K^9=K\oplus K^8$, where
the first summand belongs to the place $0$. The blocks on the diagonal have norms of at most $s$ and $\lambda s+2\lambda h$, because
$\|h_j(u)\|\leq1$, and because the part of $B$ in the second block is $\lambda(R+R^*)$ for a partial isometry $R$. The other blocks have
norms of at most $\lambda h$. So $\|\alpha A(u)+\beta B\|\leq\|N\|$ for the matrix

$$
N=\begin{pmatrix}s&\lambda h\\\lambda h&\lambda s+2\lambda h\end{pmatrix}.
$$

This matrix is real and symmetric with a nonnegative trace, so $\|N\|$ is its larger eigenvalue. Let $t=\frac14h^2$. Since
$1-s=h^2/(1+s)\geq\frac12h^2$, we have $(1-t)-s\geq\frac14h^2$. By the Cauchy–Schwarz inequality $\lambda s+2\lambda
h\leq\frac18\sqrt5<\frac38$, and so $(1-t)-(\lambda s+2\lambda h)\geq\frac38$. The determinant of $(1-t)1-N$ is therefore at least
$\frac3{32}h^2-\frac1{64}h^2\geq0$, and the matrix $(1-t)1-N$ is positive. Hence $\|\alpha A(u)+\beta B\|\leq1-\frac14|\beta|^2$.

Now let $0<\varrho\leq1$ with $\varrho^2=|\alpha|^2+|\beta|^2$. By the first case for $\alpha/\varrho$ and $\beta/\varrho$ the norm is at
most $\varrho-|\beta|^2/(4\varrho)\leq\varrho-\frac14|\beta|^2$, and

$$
1-\varrho+\tfrac14|\beta|^2\geq\tfrac12(1-\varrho^2)+\tfrac14|\beta|^2\geq\tfrac14(1-\varrho^2+|\beta|^2)=\tfrac14(1-|\alpha|^2).
$$

For $\alpha=\beta=0$ the claim is clear. For $\alpha=1$ and $\beta=0$ we get $\|A(u)\|\leq1$, and the entry of $A(u)$ at the place $(0,0)$
is $1$.

(2) For $OS_d$ there is nothing to prove. For $OSy_d$ the map {eq}`eq-join-embedding`, where $D_0$ is a C*-algebra whose unit is the unit of
$F$, is unital and compatible with the involutions. So its image is an operator system, and $f$ is mapped to a basis of self-adjoint
elements that begins with the unit. Let $\mathcal{X}=HH_d$, let $h\in G$, and let $z\in M_k(F)$. Then $\kappa_k(hz)=(1-\theta)hz$ has the
same norm as $\kappa_k(z)$, and $L_i^G(hz)(g)=L_i(ghz)=L_i^G(z)(gh)$ for all $g\in G$. So $\|hz\|=\|z\|$ in the join by {eq}`eq-join-norm`.
Let $z\in F$, and let $\|z\|_F$ be its norm in $F$. We have $\|\kappa(z)\|\leq\|z\|_F$ and $\|L_i^G(z)\|=\sup_g\|L_i(gz)\|\leq\|z\|_F$.
There is $g\in G$ with $gz=\|z\|_Ff_1$, and if $L_i=L_u$, then $\|L_i(gz)\|=\|z\|_F\|A(u)\|=\|z\|_F$ by (1). So the norm of $z$ in the join
is $\|z\|_F$. Hence the join is Hilbertian with the orthonormal basis $f$. Its unitary maps are the maps $z\mapsto hz$ with $h\in G$, and so
it is homogeneous by {prf:ref}`lem-homogeneous-unitaries`(2).

(3) Let $c_0>1$ be such that $\Omega$ contains all $E\in\mathcal{X}$ with $d_{\mathrm{cb}}(F,E)<c_0$. It exists because weakly open sets are
strongly open ({prf:ref}`prop-level-distances`(5)). Let $c=\sum_j\|f_j^*\|\,\|f_j\|$, and let $\varepsilon\in(0,1)$ be so small that
$\varepsilon c<1$ and

$$
\frac{1+\varepsilon(1+c)}{1-\varepsilon c}<c_0.
$$

Let $J=F[L_i:i\in I]$ be as in the claim. The identity map $R\colon F\to J$ is an admissible bijection. The map $\kappa-\mathrm{id}$ is the
sum of maps $z\mapsto-\theta f_j^*(z)f_j$, and so $\|\kappa-\mathrm{id}\|_{\mathrm{cb}}\leq\theta c\leq\varepsilon c$
({prf:ref}`prop-cb-functional`(3)). Moreover $\|L_i^G\|_{\mathrm{cb}}=\|L_i\|_{\mathrm{cb}}\leq1+\varepsilon$. By {eq}`eq-join-norm` we get
$\|R\|_{\mathrm{cb}}\leq1+\varepsilon(1+c)$. For $z\in M_k(F)$ we have

$$
\|z\|_{M_k(F)}\leq\|\kappa_k(z)\|_{M_k(F)}+\varepsilon c\|z\|_{M_k(F)}\leq\|R_k(z)\|+\varepsilon c\|z\|_{M_k(F)},
$$

and so $\|R^{-1}\|_{\mathrm{cb}}\leq(1-\varepsilon c)^{-1}$. Hence $d_{\mathrm{cb}}(F,J)<c_0$ and $J\in\Omega$.

(4) If $\mathcal{X}$ is $OS_d$ or $HH_d$, let $L_u'(z)=f_1^*(z)e_{00}\otimes1$. This is a complete contraction by
{prf:ref}`prop-cb-functional`(3), because $\|f_1^*\|=1$. If $\mathcal{X}=OSy_d$, let

$$
L_u'(z)=\varphi_+(z)\,e_{00}\otimes1+\tfrac12\bigl(\varphi_+(z)+\varphi_-(z)\bigr)(1-e_{00}\otimes1).
$$

The functionals $\varphi_+$ and $\varphi_-$ are unital complete contractions ({prf:ref}`prop-cb-functional`(1)), and so they are completely
positive ({prf:ref}`prop-unital-complete-contraction`(2)). If $\varphi$ is a completely positive functional and $p$ is a projection, then
the map $z\mapsto\varphi(z)p$ is completely positive. So $L_u'$ is completely positive with $L_u'(1)=1$, and it is a complete contraction by
{prf:ref}`prop-unital-complete-contraction`(2). In all cases $L_u'(x)=e_{00}\otimes1$ and $L_u'(y)=0$, and $L_u'$ has the same values as
$L_u$ at the other elements of the basis. Since $\|A(u)-e_{00}\otimes1\|\leq\lambda$ and $\|B\|\leq2\lambda$,
{prf:ref}`prop-finite-dimensional-cb` gives $\|L_u-L_u'\|_{\mathrm{cb}}\leq\lambda(\|x^*\|+2\|y^*\|)$, where $x^*$ and $y^*$ are the
coordinate functionals of $f$ that belong to $x$ and $y$. So we can take $\lambda_0=\min\{\frac18,\varepsilon/(\|x^*\|+2\|y^*\|)\}$. The
last claim follows from (2) and (3), because $\|L_u(z)\|\leq\|z\|$ for $z\in F$ in the case of $HH_d$: if $z=\sum_jz_jf_j$, then
$L_u(z)=z_1A(u)+z_2B$, and (1) applies.

(5) By {eq}`eq-join-norm` the join is completely isometric to a linear subspace of the finite product of $F$ and the spaces $C(G,C_i)$.
These spaces are $1$-exact ({prf:ref}`cor-exact-algebras-permanence`(3)), and so the claim follows from
{prf:ref}`prop-exactness-constant-operations`(1) and (2).

(6) Let $\Phi=\{e,x_1,x_1^{-1},x_2,x_2^{-1}\}$ be the set of the elements of length at most $1$ in the free group with the basis $x_1,x_2$.
The entries of $A(u)$, $B$, and $1$ are linear combinations of the elements $u(h)$, $h\in\Phi$, of
{prf:ref}`def-strong-convergence-unitaries` with coefficients that do not depend on $u$. So there are matrices $m_{j,h}\in M_9$ with
$L_{u}(f_j)=\sum_{h\in\Phi}m_{j,h}\otimes u(h)$ for all $j\leq d$, and in the same way for $u_n$ with the same matrices. Let
$z=\sum_ja_j\otimes f_j$ and $g\in G$. Then $gz=\sum_jb_j\otimes f_j$ with $\|b_j\|\leq d\max_i\|a_i\|$, and

$$
(L_{u}^G)_k(z)(g)=(L_{u})_k(gz)=\sum_{h\in\Phi}\Bigl(\sum_{j=1}^db_j\otimes m_{j,h}\Bigr)\otimes u(h).
$$

The matrices in the brackets are elements of $M_{9k}$ whose norms are at most $c_1\max_i\|a_i\|$ with a constant $c_1>0$ that does not
depend on $z$, $g$, $k$, or $u$. By {prf:ref}`lem-strong-convergence-coefficients`(3), for matrices of size $9k$ and the finite set $\Phi$,
there is $N$ such that for $n\geq N$ the norms of $(L_{u_n})_k(gz)$ and of $(L_{u})_k(gz)$ differ by at most $\varepsilon\max_i\|a_i\|$, for
all $z$ and all $g\in G$. The claim follows by taking suprema over $g$. By {eq}`eq-join-norm` the level norms of $f$ in $J(u_n)$ and in
$J(u)$ differ by at most the same number.
:::

:::{prf:lemma} Recovery of the pair from a join
:label: lem-local-join-recovery

Let $\mathcal{X}$, $F$, $f$, $x$, $y$, $\theta$, and $\lambda$ be as in {prf:ref}`def-local-join` and {prf:ref}`def-join-of-a-pair`, and let
$u$ be a pair of unitary elements of a C*-algebra $\mathcal{A}\neq0$ with unit. Let $D_0\neq0$ be a C*-algebra with unit that contains $F$,
and let

$$
D=D_0\oplus C(G,M_9(\mathcal{A})),\qquad x_u=(\kappa(x),L_u^G(x)),\qquad y_u=(\kappa(y),L_u^G(y)).
$$

Let $H\neq0$ and $K$ be Hilbert spaces, let $\rho\colon D\to B(K)$ be a unital $*$-homomorphism, let $v=(v_1,v_2)$ be a pair of unitary
operators on $H$, and let $V,W\colon H^9\to K$ be contractions with

$$
V^*\rho(x_u)W=A(v),\qquad V^*\rho(y_u)W=B.
$$

1. The operators $V$ and $W$ are isometries, and

   $$
   \begin{aligned}
     \rho(x_u)W&=VA(v),&\rho(x_u)^*V&=WA(v),\\
     \rho(y_u)W&=VB,&\rho(y_u)^*V&=WB.
   \end{aligned}
   $$
1. For $h\in\mathcal{A}$ let $\eta(h)\in D$ be the element with the component $0$ in $D_0$ whose second component is the function $g\mapsto
   g_{11}\,e_{00}\otimes h$, where $g_{11}=1$ if $G$ has one element. Then the entry

   $$
     h\mapsto\bigl(V^*\rho(\eta(h))W\bigr)_{00}
   $$

   is a unital completely positive map $\mathcal{A}\to B(H)$ that maps $u_1$ to $v_1$ and $u_2$ to $v_2$.
:::

:::{prf:proof}
If $V'\colon K_1\to K_2$ is a contraction of Hilbert spaces and $\zeta\in K_2$ satisfies $\|V'^*\zeta\|\geq\|\zeta\|$, then

$$
\zeta=V'V'^*\zeta,
$$ (eq-join-contraction)

because $\|\zeta-V'V'^*\zeta\|^2=\|\zeta\|^2-2\|V'^*\zeta\|^2+\|V'V'^*\zeta\|^2\leq\|\zeta\|^2-\|V'^*\zeta\|^2\leq0$.

For $0\leq i\leq8$ let $\iota_i\colon H\to H^9$ be the inclusion of the summand with the number $i$. For $T\in M_9(\mathcal{A})$ let
$\sigma(T)=\rho(0,T)$, where $T$ is regarded as a constant function on $G$, let $E_{ij}=\sigma(e_{ij}\otimes1)$, and let
$E=\rho(0,1)=\sum_iE_{ii}$. If $G=U(d)$, let $c_{ij}=\rho(0,g_{ij}1)$, where $g_{ij}$ is the coordinate function on $G$. If $G$ has one
element, let $c_{11}=c_{22}=E$ and $c_{12}=c_{21}=0$. The operators $c_{ij}$ are normal, and they commute with one another and with all
operators in $\rho(0\oplus C(G,M_9(\mathcal{A})))$. The definitions of $L_u$ and of the action of $G$ give

$$
L_u^G(x)=g_{11}A(u)+g_{21}B,\qquad L_u^G(y)=g_{12}A(u)+g_{22}B.
$$

*Step 1, the place zero.* Let $\xi\in H$ and $\zeta=W\iota_0\xi$. We have $\|x\|=1$ in $F$, so that $\|\kappa(x)\|=1-\theta$, and by
{prf:ref}`lem-local-joins`(1) the value of $L_u^G(x)$ at $g$ has a norm of at most $1-t(g)$ with $t(g)=\frac14(1-|g_{11}|^2)$. So
$\|x_u\|\leq1$. Since $V^*\rho(x_u)\zeta=A(v)\iota_0\xi=\iota_0\xi$, we get

$$
\|\xi\|=\|V^*\rho(x_u)\zeta\|\leq\|\rho(x_u)\zeta\|\leq\|\zeta\|\leq\|\xi\|.
$$

All these numbers are equal, and {eq}`eq-join-contraction` gives $\rho(x_u)W\iota_0=V\iota_0$. Moreover $1-(1-\theta)^2\geq\theta$ and
$1-(1-t(g))^2\geq t(g)$, and so

$$
1-x_u^*x_u\geq\bigl(\theta1,\tfrac14(1-|g_{11}|^2)1\bigr)
$$

in $D$ ({prf:ref}`prop-product-functional-calculus`(2)). Hence

$$
0=\|\zeta\|^2-\|\rho(x_u)\zeta\|^2\geq\theta\,\|(1-E)\zeta\|^2+\tfrac14\bigl(\|E\zeta\|^2-\|c_{11}\zeta\|^2\bigr),
$$

where both terms on the right side are nonnegative. So $\zeta$ belongs to the closed subspace

$$
N=\{\zeta'\in EK:\|c_{11}\zeta'\|=\|\zeta'\|\}=\{\zeta'\in EK:(E-c_{11}^*c_{11})\zeta'=0\}.
$$

This subspace is invariant under $\rho(D)$, because $\rho(D_0\oplus0)$ vanishes on $EK$ and $E-c_{11}^*c_{11}$ commutes with $\rho(0\oplus
C(G,M_9(\mathcal{A})))$. On $N$ the operators $c_{12}$ and $c_{21}$ vanish, since $|g_{12}|^2\leq1-|g_{11}|^2$ and
$|g_{21}|^2\leq1-|g_{11}|^2$ for $g\in U(d)$. The restriction $p$ of $c_{11}$ to $N$ is normal and isometric, and so it is unitary. Let $q$
be the restriction of $c_{22}$ to $N$. It is a normal contraction. With $A=A(u)$, for $\zeta'\in N$,

$$
\begin{aligned}
\rho(x_u)\zeta'&=p\,\sigma(A)\zeta',&\rho(x_u)^*\zeta'&=p^*\sigma(A)\zeta',\\
\rho(y_u)\zeta'&=q\,\sigma(B)\zeta',&\rho(y_u)^*\zeta'&=q^*\sigma(B)\zeta'.
\end{aligned}
$$ (eq-join-reduced)

Since $A^2=e_{00}\otimes1+\lambda^2\sum_je_{2j,2j}\otimes h_j(u)^2\leq e_{00}\otimes1+\lambda^2(1-e_{00}\otimes1)$, we have

$$
\|\zeta\|^2=\|\rho(x_u)\zeta\|^2=\|\sigma(A)\zeta\|^2\leq\|E_{00}\zeta\|^2+\lambda^2\bigl(\|\zeta\|^2-\|E_{00}\zeta\|^2\bigr),
$$

and so $\zeta=E_{00}\zeta$. Let $S\colon H\to N$ be the isometry with $S\xi=W\iota_0\xi$. We have shown that $E_{00}S=S$. Since
$A(e_{00}\otimes1)=e_{00}\otimes1$, we get $\sigma(A)S=S$ and $V\iota_0=\rho(x_u)W\iota_0=pS$.

*Step 2, the first edge.* We put $\iota_{-1}=\iota_9=0$ and $E_{-1,0}=E_{9,0}=0$. By the definition of $B$,

$$
B\iota_i=\lambda(\iota_{i-1}+\iota_{i+1}),\qquad\sigma(B)E_{i0}=\lambda(E_{i-1,0}+E_{i+1,0})\qquad\text{for }0\leq i\leq8.
$$ (eq-join-neighbours)

For $\xi\in H$ we have $V^*\rho(y_u)W\iota_0\xi=B\iota_0\xi=\lambda\iota_1\xi$ and $\rho(y_u)W\iota_0\xi=q\,\sigma(B)E_{00}S\xi=\lambda
E_{10}qS\xi$. So

$$
\lambda\|\xi\|\leq\lambda\|E_{10}qS\xi\|\leq\lambda\|qS\xi\|\leq\lambda\|\xi\|,
$$

and $\|qS\xi\|=\|S\xi\|$. Let $N_1=\{\zeta'\in N:q^*q\zeta'=\zeta'\}$. It is a closed subspace that contains the range of $S$ and is
invariant under $\rho(D)$, $p$, $p^*$, $q$, and $q^*$. The restriction of $q$ to $N_1$ is normal and isometric, and so it is unitary. In the
following $p$ and $q$ are regarded as unitary operators of $N_1$. They commute with one another and with $\sigma(T)$ for $T\in
M_9(\mathcal{A})$.

*Step 3, propagation along the path.* We show that for $0\leq i\leq8$

$$
\begin{aligned}
W\iota_i&=E_{i0}S,&V\iota_i&=E_{i0}pS&&\text{if $i$ is even},\\
W\iota_i&=E_{i0}q^*pS,&V\iota_i&=E_{i0}qS&&\text{if $i$ is odd}.
\end{aligned}
$$ (eq-join-sites)

For $i=0$ this was shown in Step 1. Let {eq}`eq-join-sites` hold for a number $i\leq8$. Each of the operators $S$, $pS$, $qS$, and $q^*pS$
is an isometry $X\colon H\to N_1$ with $E_{00}X=X$. So $E_{j0}X$ is an isometry for $0\leq j\leq8$, and the ranges are orthogonal for
different $j$. By {eq}`eq-join-reduced` and {eq}`eq-join-neighbours`, and because $q$ is unitary on $N_1$, the vectors
$\rho(y_u)W\iota_i\xi$ and $\rho(y_u)^*V\iota_i\xi$ have the norm $\lambda\sqrt m\,\|\xi\|$, where $m\in\{1,2\}$ is the number of those of
the numbers $i-1$ and $i+1$ that belong to $\{0,\dots,8\}$. The vector $B\iota_i\xi$ has the same norm, and

$$
V^*\rho(y_u)W\iota_i\xi=B\iota_i\xi,\qquad W^*\rho(y_u)^*V\iota_i\xi=B^*\iota_i\xi=B\iota_i\xi.
$$

By {eq}`eq-join-contraction` we get

$$
\rho(y_u)W\iota_i=VB\iota_i,\qquad\rho(y_u)^*V\iota_i=WB\iota_i.
$$ (eq-join-edges)

Let moreover $i\leq7$, and let {eq}`eq-join-sites` hold for all numbers up to $i$. If $i$ is even, then {eq}`eq-join-edges`,
{eq}`eq-join-reduced`, and {eq}`eq-join-neighbours` give

$$
\begin{aligned}
V\iota_{i-1}+V\iota_{i+1}&=\lambda^{-1}q\,\sigma(B)E_{i0}S=(E_{i-1,0}+E_{i+1,0})qS,\\
W\iota_{i-1}+W\iota_{i+1}&=\lambda^{-1}q^*\sigma(B)E_{i0}pS=(E_{i-1,0}+E_{i+1,0})q^*pS.
\end{aligned}
$$

The terms with the number $i-1$ on both sides are equal, since {eq}`eq-join-sites` holds for the odd number $i-1$, or since $i=0$ and these
terms are $0$. So {eq}`eq-join-sites` holds for $i+1$. If $i$ is odd, the right sides are $(E_{i-1,0}+E_{i+1,0})pS$ and
$(E_{i-1,0}+E_{i+1,0})S$, and the claim follows in the same way. So {eq}`eq-join-sites` and {eq}`eq-join-edges` hold for all $i\leq8$.

By {eq}`eq-join-sites` the operators $W\iota_i$ are isometries with pairwise orthogonal ranges, and so are the operators $V\iota_i$. So $V$
and $W$ are isometries. By {eq}`eq-join-edges` we have $\rho(y_u)W=VB$ and $\rho(y_u)^*V=WB$.

*Step 4, the unitary elements.* Let $\sigma_0(h)=\sigma(e_{00}\otimes h)$ for $h\in\mathcal{A}$. Let $1\leq j\leq4$. Since
$A(e_{2j,0}\otimes1)=\lambda(e_{2j,0}\otimes1)(e_{00}\otimes h_j(u))$, the formulas {eq}`eq-join-reduced` and {eq}`eq-join-sites` give

$$
\rho(x_u)W\iota_{2j}=\lambda pE_{2j,0}\sigma_0(h_j(u))S,\qquad\rho(x_u)^*V\iota_{2j}=\lambda E_{2j,0}\sigma_0(h_j(u))S.
$$ (eq-join-even)

The entry of $A(v)=V^*\rho(x_u)W$ at the place $(2j,2j)$ is $\lambda h_j(v)$. By the first formula and $V\iota_{2j}=E_{2j,0}pS$ it is also
$\lambda S^*\sigma_0(h_j(u))S$. So $S^*\sigma_0(h_j(u))S=h_j(v)$ for all $j\leq4$, and hence

$$
S^*\sigma_0(u_i)S=v_i,\qquad S^*\sigma_0(u_i)^*S=v_i^*\qquad\text{for }i\in\{1,2\}.
$$

Since $v_i$ is unitary and $\sigma_0(u_i)$ is a contraction, $\|S^*\sigma_0(u_i)S\xi\|=\|\xi\|\geq\|\sigma_0(u_i)S\xi\|$. By
{eq}`eq-join-contraction` we get $\sigma_0(u_i)S=Sv_i$, and in the same way $\sigma_0(u_i)^*S=Sv_i^*$. So $\sigma_0(h_j(u))S=Sh_j(v)$ for
all $j\leq4$. Now {eq}`eq-join-even` and {eq}`eq-join-sites` give

$$
\begin{aligned}
\rho(x_u)W\iota_{2j}&=V\iota_{2j}\,\lambda h_j(v)=VA(v)\iota_{2j},\\
\rho(x_u)^*V\iota_{2j}&=W\iota_{2j}\,\lambda h_j(v)=WA(v)\iota_{2j}.
\end{aligned}
$$

For the place $0$ we have $\rho(x_u)W\iota_0=V\iota_0=VA(v)\iota_0$ and $\rho(x_u)^*V\iota_0=p^*\sigma(A)pS=S=WA(v)\iota_0$. For odd $i$ we
have $A(e_{i0}\otimes1)=0$ and $A(v)\iota_i=0$, and all operators are $0$. This proves (1).

(2) We have $\rho(\eta(h))=c_{11}\sigma_0(h)$. So the entry at the place $(0,0)$ is

$$
\iota_0^*V^*\rho(\eta(h))W\iota_0=(pS)^*p\,\sigma_0(h)S=S^*\sigma_0(h)S.
$$

This map is completely positive ({prf:ref}`ex-completely-positive`(1)), it maps $1$ to $S^*E_{00}S=1$, and it maps $u_i$ to $v_i$, as was
shown in Step 4.
:::

(sec-tuned-blocks)=
## Separated blocks and their tuning

:::{prf:lemma} A uniform gap for an omitted pair
:label: lem-uniform-gap-blocks

Let $\mathcal{X}$, $F$, $f$, $\theta$, and $\lambda$ be as in {prf:ref}`def-local-join` and {prf:ref}`def-join-of-a-pair`. Let
$A_\infty=C^*_r(\mathbb{F}_2)$, $u_\infty$, $A_n=M_{d_n}$, and $u_n$ for $n\geq1$ be the C*-algebras and the pairs of
{prf:ref}`lem-free-pairs`. For a nonempty set $M\subseteq\{1,2,\dots,\infty\}$ let $u_M$ be the pair of the unitary elements
$(u_{m,1})_{m\in M}$ and $(u_{m,2})_{m\in M}$ of $\prod_{m\in M}A_m$. There is $c>0$ such that for every integer $n\geq1$ and every nonempty
set $M\subseteq\{1,2,\dots,\infty\}$ with $n\notin M$ the linear map

$$
L_{u_n}\colon J(u_M)\to M_9(M_{d_n})
$$

has a completely bounded norm of at least $1+c$.
:::

:::{prf:proof}
Suppose that there is no such number $c$. Then for every $l\geq1$ there are $n(l)$ and $M(l)$ with $n(l)\notin M(l)$ such that the map
$L_{u_{n(l)}}$ on $J(u_{M(l)})$ has a completely bounded norm of at most $1+\frac1l$. Let $\mathcal{A}_l=\prod_{m\in M(l)}A_m$, let
$w_l=u_{M(l)}$, let $D_0\neq0$ be a C*-algebra with unit that contains $F$, and let $D_l=D_0\oplus C(G,M_9(\mathcal{A}_l))$. By
{eq}`eq-join-embedding` and {prf:ref}`thm-cb-extension` there is a linear map $\Phi_l\colon D_l\to M_9(M_{d_{n(l)}})$ with
$\|\Phi_l\|_{\mathrm{cb}}\leq1+\frac1l$ and

$$
\Phi_l\bigl(\kappa(z),L_{w_l}^G(z)\bigr)=L_{u_{n(l)}}(z)\qquad\text{for all }z\in F.
$$

*Recovery in the quotient.* Let $\mathcal{A}=\prod_l\mathcal{A}_l$, let
$q\colon\prod_lM_{d_{n(l)}}\to\mathcal{B}=\prod_lM_{d_{n(l)}}/\bigoplus_lM_{d_{n(l)}}$ be the quotient map, and for $j\in\{1,2\}$ let

$$
u_j=(w_{l,j})_l\in\mathcal{A},\qquad v_j=q\bigl((u_{n(l),j})_l\bigr)\in\mathcal{B}.
$$

These elements are unitary ({prf:ref}`prop-product-functional-calculus`(1)). Let $D=D_0\oplus C(G,M_9(\mathcal{A}))$, and for $z\in D$ let
$z^{(l)}\in D_l$ be the element with the same component in $D_0$ in which every element of $\mathcal{A}$ is replaced by its coordinate with
the number $l$. We define

$$
\Phi\colon D\to M_9(\mathcal{B}),\qquad\Phi(z)_{ij}=q\bigl((\Phi_l(z^{(l)})_{ij})_l\bigr).
$$

The maps $z\mapsto z^{(l)}$ are $*$-homomorphisms. So {prf:ref}`prop-operator-space-sums`(3) gives, for $k\geq1$ and $z\in M_k(D)$,

$$
\|\Phi_k(z)\|=\limsup_{l\to\infty}\|(\Phi_l)_k(z^{(l)})\|\leq\limsup_{l\to\infty}\bigl(1+\tfrac1l\bigr)\|z\|=\|z\|.
$$

So $\Phi$ is a complete contraction. In the notation of {prf:ref}`lem-local-join-recovery`, for the pair $u=(u_1,u_2)$, we have
$\Phi(x_u)=A(v)$ and $\Phi(y_u)=B$. We may assume that $\mathcal{B}$ is a C*-subalgebra of $B(H)$ for a Hilbert space $H\neq0$ and contains
the unit of $B(H)$ ({prf:ref}`thm-gelfand-naimark`). By {prf:ref}`thm-cb-factorisation`(2) there are a unital $*$-homomorphism $\rho\colon
D\to B(K)$ and contractions $V,W\colon H^9\to K$ with $\Phi(z)=V^*\rho(z)W$ for all $z\in D$. For $h\in\mathcal{A}_l$ let $\eta_l(h)\in D_l$
be the element $(0,g\mapsto g_{11}e_{00}\otimes h)$, and let

$$
T_l\colon\mathcal{A}_l\to M_{d_{n(l)}},\qquad T_l(h)=\Phi_l(\eta_l(h))_{00}.
$$

By {prf:ref}`lem-local-join-recovery`(2) the map $(h_l)_l\mapsto q((T_l(h_l))_l)$ is a unital completely positive map $\mathcal{A}\to B(H)$
that maps $u_j$ to $v_j$, and it maps $u_j^*$ to $v_j^*$ ({prf:ref}`prop-positive-map-bounded`). By {prf:ref}`thm-product-modulo-sum`(2)
this means that for $l\to\infty$

$$
\|T_l(1)-1\|\to0,\qquad\|T_l(w_{l,j})-u_{n(l),j}\|\to0,\qquad\|T_l(w_{l,j}^*)-u_{n(l),j}^*\|\to0.
$$ (eq-gap-corner)

*Correction.* The map $\eta_l$ is a $*$-homomorphism followed by the multiplication with a central element of norm at most $1$, and
$X\mapsto X_{00}$ is a complete contraction on $M_9(M_{d_{n(l)}})$ ({prf:ref}`prop-operator-space-matrix-norms`(2) and (4)). So
$\|T_l\|_{\mathrm{cb}}\leq1+\frac1l$. Let $S_l(h)=\frac12(T_l(h)+T_l(h^*)^*)$. Then $\|S_l\|_{\mathrm{cb}}\leq1+\frac1l$ and
$S_l(h^*)=S_l(h)^*$, and by {eq}`eq-gap-corner`, $\|S_l(1)-1\|\to0$ and $\|S_l(w_{l,j})-u_{n(l),j}\|\to0$. Let $\tau_l$ be a state of
$\mathcal{A}_l$ ({prf:ref}`lem-norming-pure-state`), so that $\tau_l(1)=1$ ({prf:ref}`lem-positive-continuous`), and let
$R_l(h)=S_l(h)+\tau_l(h)(1-S_l(1))$. Then $R_l(1)=1$, $R_l(h^*)=R_l(h)^*$, and

$$
\|R_l\|_{\mathrm{cb}}\leq1+\delta_l\qquad\text{with }\delta_l=\tfrac1l+\|1-S_l(1)\|\to0
$$

by {prf:ref}`prop-cb-functional`(3). By {prf:ref}`lem-perturbation-ucp`(1) there is a unital completely positive map
$\psi_l\colon\mathcal{A}_l\to M_{d_{n(l)}}$ with $\|\psi_l-R_l\|_{\mathrm{cb}}\leq\delta_l$. So

$$
\|\psi_l(w_{l,j})-u_{n(l),j}\|\leq\delta_l+\|S_l(w_{l,j})-u_{n(l),j}\|+\|1-S_l(1)\|\to0
$$

for $j\in\{1,2\}$. Since $n(l)\notin M(l)$, this contradicts {prf:ref}`lem-omitted-pair`, which gives the lower bound
$2-\alpha=(2-\sqrt3)/2$ for the sum of the two norms.
:::

:::{prf:definition} Interpolated blocks
:label: def-interpolated-blocks

Let $\mathcal{X}$, $F$, $f$, $\theta$, and $\lambda$ be as in {prf:ref}`def-local-join` and {prf:ref}`def-join-of-a-pair`, and let
$A_\infty=C^*_r(\mathbb{F}_2)$, $u_\infty$, $A_n=M_{d_n}$, and $u_n$ for $n\geq1$ be the C*-algebras and the pairs of
{prf:ref}`lem-free-pairs`. Let $L_\infty=L_{u_\infty}\colon F\to M_9(A_\infty)$ and $L_n=L_{u_n}\colon F\to M_9(M_{d_n})$. For $n\geq1$ let
$L_n^0\colon F\to M_9(M_{d_n})$ be the linear map with

$$
L_n^0(z)=\begin{cases}0&\text{if $\mathcal{X}$ is $OS_d$ or $HH_d$},\\\varphi_+(z)1&\text{if $\mathcal{X}=OSy_d$},\end{cases}
$$

where $\varphi_+$ is the functional of {prf:ref}`def-distinguished-basis`, and let $L_{n,t}=tL_n+(1-t)L_n^0$ for $t\in[0,1]$.

For a set $I$ of positive integers and a family $s=(s_i)_{i\in I}$ in $[0,1]$ let $F(I,s)$ be the join of $F$ with the family that consists
of $L_\infty$ and the maps $L_{i,s_i}$ with $i\in I$. For $I=\emptyset$ we write $F(\emptyset)$, so that $F(\emptyset)=J(u_\infty)$. For an
integer $n\geq1$ with $n\notin I$ and for $t\in[0,1]$ let $\gamma_n(I,s,t)$ be the completely bounded norm of the map

$$
L_{n,t}\colon F(I,s)\to M_9(M_{d_n}).
$$
:::

The values of the maps $L_{n,t}$ at the elements of the basis $f$ have norms of at most $1$, and so
$\|L_{n,t}\|_{\mathrm{cb}}\leq\sum_j\|f_j^*\|$ on $F$ by {prf:ref}`prop-finite-dimensional-cb`. So the joins $F(I,s)$ are defined.

:::{prf:lemma} Rules for interpolated blocks
:label: lem-tuned-blocks

In the situation of {prf:ref}`def-interpolated-blocks` let $c$ be the number of {prf:ref}`lem-uniform-gap-blocks`. In the following, $I$ is
a set of positive integers, $s$ and $s'$ are elements of $[0,1]^I$, $n\geq1$ is an integer with $n\notin I$, and $t,t'\in[0,1]$.

1. The join $F(I,s)$ is a point of $\mathcal{X}$ with the admissible basis $f$. For every $k\geq1$ the maps $(L_{n,t})_k$ and
   $(L_{n,t}^G)_k$ on $M_k(F(I,s))$ have the same norm, and for $k=9d_n$ this norm is $\gamma_n(I,s,t)$. If $I'\subseteq I$, then
   $\gamma_n(I',s|_{I'},t)\geq\gamma_n(I,s,t)$.
1. The function $t\mapsto\gamma_n(I,s,t)$ is convex on $[0,1]$ with $\gamma_n(I,s,0)\leq1$ and $\gamma_n(I,s,1)\geq1+c$.
1. There is $K\geq1$, which depends only on $F$, $f$, $\theta$, and $\lambda$, such that with $r=\sup_{i\in I}|s_i-s_i'|$, and with $r=0$ if
   $I$ is empty,

   $$
     \|z\|_{F(I,s)}\leq(1+2Kr)\|z\|_{F(I,s')}\qquad\text{for }k\geq1\text{ and }z\in M_k(F),
   $$

   and $|\gamma_n(I,s,t)-\gamma_n(I,s',t')|\leq2K^2(r+|t-t'|)$.
1. For every $k\geq1$ and every $\varepsilon>0$ there is $N$ such that $\|(L_{n,t}^G)_k(z)\|\leq(1+\varepsilon)\|z\|_{F(\emptyset)}$ for all
   $n\geq N$, all $t\in[0,1]$, and all $z\in M_k(F)$.
1. Let $0<\delta<c$. If the pairs $u_1,u_2,\dots$ are replaced by a suitable subsequence, then (1)–(4) hold with the same number $c$, and
   moreover the following hold for all $n\geq1$ and $t\in[0,1]$:

   - (a) for every finite set $I$ of positive integers there is a continuous function $\gamma_I\colon[0,1]^I\times[0,1]\to[0,\infty)$ such
     that $|\gamma_n(I,s,t)-\gamma_I(s,t)|\leq2^{-n}$ for all $s\in[0,1]^I$ if $n$ is larger than all elements of $I$;
   - (b) $\|(L_{m,t}^G)_{9d_n}(z)\|\leq\bigl(1+\frac{\delta}{2(n+1)}\bigr)\|z\|_{F(\emptyset)}$ for all $m>n$ and all $z\in M_{9d_n}(F)$.
:::

:::{prf:proof}
(1) In the case of $HH_d$ let $z=\sum_jz_jf_j\in F$. Then $L_\infty(z)=z_1A(u_\infty)+z_2B$ and $L_{i,s_i}(z)=s_i(z_1A(u_i)+z_2B)$. By
{prf:ref}`lem-local-joins`(1) these elements have norms of at most $\|z\|$. So the first claim is {prf:ref}`lem-local-joins`(2), and by the
same lemma $G$ acts on $F(I,s)$ by complete isometries. So $\|(L_{n,t}^G)_k(z)\|=\sup_g\|(L_{n,t})_k(gz)\|$ is at most
$\|(L_{n,t})_k\|\,\|z\|_{F(I,s)}$, and the value of $L_{n,t}^G(z)$ at the unit element of $G$ is $L_{n,t}(z)$. This gives the equality of
the norms. The algebra $M_9(M_{d_n})$ is $M_{9d_n}$, and so the norm for $k=9d_n$ is the completely bounded norm by
{prf:ref}`thm-smith-operator-spaces`. The last claim holds because the norms of $F(I',s|_{I'})$ are at most those of $F(I,s)$.

(2) The map $t\mapsto L_{n,t}$ is affine, and so the norm is a convex function of $t$. If $\mathcal{X}$ is $OS_d$ or $HH_d$, then
$\gamma_n(I,s,0)=0$. Let $\mathcal{X}=OSy_d$. The entry of $L_\infty(z)$ at the place $(0,0)$ is $\varphi_+(z)1$, because this holds for all
elements $1,x,y,f_4,\dots,f_d$ of the basis. So for $k\geq1$ and $z\in M_k(F)$ the matrix $(\varphi_+)_k(z)\otimes1$ is a compression of
$(L_\infty)_k(z)$, and $\|(L_n^0)_k(z)\|=\|(\varphi_+)_k(z)\|\leq\|(L_\infty)_k(z)\|\leq\|z\|_{F(I,s)}$
({prf:ref}`prop-operator-space-matrix-norms`(2) and (4)). Hence $\gamma_n(I,s,0)\leq1$. In both cases we have also shown that

$$
\|(L_i^0)_k(z)\|\leq\|(L_\infty)_k(z)\|\qquad\text{for }i,k\geq1\text{ and }z\in M_k(F).
$$ (eq-block-zero)

Let $t=1$. For $M=I\cup\{\infty\}$ the norms of $J(u_M)$ are, by {eq}`eq-join-norm` and {prf:ref}`prop-operator-space-sums`(1),

$$
\|z\|_{J(u_M)}=\max\Bigl\{\|\kappa_k(z)\|,\ \sup_{m\in M}\|(L_m^G)_k(z)\|\Bigr\}.
$$

Since $L_{i,s_i}$ is a convex combination of $L_i$ and $L_i^0$, we get
$\|(L_{i,s_i}^G)_k(z)\|\leq\max\{\|(L_i^G)_k(z)\|,\|(L_\infty^G)_k(z)\|\}$ by {eq}`eq-block-zero`, and so
$\|z\|_{F(I,s)}\leq\|z\|_{J(u_M)}$. Hence $\gamma_n(I,s,1)$ is at least the completely bounded norm of $L_n$ on $J(u_M)$, which is at least
$1+c$ by {prf:ref}`lem-uniform-gap-blocks`.

(3) Let $K=\sum_j\|f_j^*\|$, where the norms are those of functionals on $F(\emptyset)$. Since $x^*(x)=1$ for the coordinate functional
$x^*$ of $x$, and since $\|x\|\leq1$ in $F(\emptyset)$, we have $K\geq1$. The elements $L_i(f_j)$ and $L_i^0(f_j)$ have norms of at most
$1$. So {prf:ref}`prop-finite-dimensional-cb` shows that on $F(\emptyset)$, and hence on all joins $F(I,s)$, whose norms are larger, the
maps $L_{i,t}$ have completely bounded norms of at most $K$, and that $\|L_{i,t}-L_{i,t'}\|_{\mathrm{cb}}\leq2K|t-t'|$. Since $G$ acts on
$F(\emptyset)$ by complete isometries, the same estimates hold for the maps $L_{i,t}^G$. By {eq}`eq-join-norm`

$$
\|z\|_{F(I,s)}\leq\|z\|_{F(I,s')}+2Kr\|z\|_{F(\emptyset)}\leq(1+2Kr)\|z\|_{F(I,s')}.
$$

So $\gamma_n(I,s',t)\leq(1+2Kr)\gamma_n(I,s,t)\leq\gamma_n(I,s,t)+2K^2r$. The roles of $s$ and $s'$ can be exchanged, and
$|\gamma_n(I,s',t)-\gamma_n(I,s',t')|\leq2K|t-t'|$. This gives the second estimate.

(4) By {prf:ref}`lem-free-pairs`(1) the sequence $(u_n)$ converges strongly to $u_\infty$. By {prf:ref}`lem-local-joins`(6) there is $N$
such that $\|(L_n^G)_k(z)\|\leq\|(L_\infty^G)_k(z)\|+\frac\varepsilon K\max_j\|a_j\|$ for all $n\geq N$ and all $z=\sum_ja_j\otimes f_j$. By
{eq}`eq-join-coefficients` for $F(\emptyset)$ this is at most $(1+\varepsilon)\|z\|_{F(\emptyset)}$. With {eq}`eq-block-zero` the claim
follows for all $t$, because $L_{n,t}^G=tL_n^G+(1-t)(L_n^0)^G$.

(5) By {prf:ref}`lem-free-pairs` a subsequence of the pairs, with the corresponding numbers $d_n$, has the properties of that lemma again,
and the number $c$ of {prf:ref}`lem-uniform-gap-blocks` is a bound for all sets $M$ and all $n\notin M$ of the original indices. So (1)–(4)
hold for every subsequence with the same $c$. We choose recursively integers $n_1<n_2<\dotsb$ and infinite sets $N_1\supseteq
N_2\supseteq\dotsb$ of positive integers with $n_i=\min N_i$. Let $i\geq1$, let $n_j$ and $N_j$ be chosen for $j<i$, and let
$N_0=\{1,2,\dots\}$. For a subset $I$ of $\{n_1,\dots,n_{i-1}\}$ the functions $\gamma_n(I,\cdot,\cdot)$ on $[0,1]^I\times[0,1]$ with $n\in
N_{i-1}\setminus I$ are bounded by $K$ and have a common Lipschitz constant by (3). So by {prf:ref}`thm-arzela-ascoli` there is an infinite
subset $N_i'$ of $N_{i-1}$ such that for each of the finitely many sets $I$ these functions converge uniformly for $n\to\infty$ in $N_i'$.
Let $\gamma_I$ be the limit. If $I\subseteq\{n_1,\dots,n_{i-2}\}$, then it is the limit that was found before. We remove finitely many
elements from $N_i'$ and obtain an infinite set $N_i$ of integers larger than $n_{i-1}$ such that
$|\gamma_n(I,s,t)-\gamma_I(s,t)|\leq2^{-i}$ for all $n\in N_i$, all $I$, $s$, and $t$, and such that, if $i\geq2$, the inequality of (4)
holds for $k=9d_{n_{i-1}}$ and $\varepsilon=\delta/(2i)$ for all $n\in N_i$. Let $n_i=\min N_i$.

Now let $i\geq1$. If $I\subseteq\{n_1,\dots,n_{i-1}\}$, then $|\gamma_{n_i}(I,s,t)-\gamma_I(s,t)|\leq2^{-i}$. If $m>i$, then $n_m\in
N_{i+1}$, and the inequality of (4) holds for the block with the number $n_m$, for $k=9d_{n_i}$, and for $\varepsilon=\delta/(2(i+1))$. If
we write $i$ instead of $n_i$ for the numbers of the blocks, these are the statements (a) and (b).
:::

(sec-one-exact-complexity)=
## The Borel class of exactness

:::{prf:lemma} Null sequences
:label: lem-null-sequences-pi03

Let $Z=\{a\in[0,1]^{\mathbb{N}}:a_n\to0\text{ for }n\to\infty\}$.

1. The set $Z$ is a $\boldsymbol{\Pi}^0_3$ set. For every metrizable space $X$ and every $\boldsymbol{\Pi}^0_3$ set $P\subseteq X$ there is
   a continuous map $q\colon X\to[0,1]^{\mathbb{N}}$ with $q^{-1}(Z)=P$. In particular $Z$ is $\boldsymbol{\Pi}^0_3$-complete.
1. Let $Y$ be a Polish space, let $Q\subseteq Y$ be a $\boldsymbol{\Pi}^0_3$ set, and let $p\colon[0,1]^{\mathbb{N}}\to Y$ be a continuous
   map with $p^{-1}(Q)=Z$. Then $Q$ is $\boldsymbol{\Pi}^0_3$-complete.
:::

:::{prf:proof}
(1) We have $Z=\bigcap_{i\geq1}\bigcup_{m\geq1}\{a:a_n\leq2^{-i}\text{ for all }n\geq m\}$, and the sets in the brackets are closed. So $Z$
is a $\boldsymbol{\Pi}^0_3$ set.

Let $d$ be a metric for the topology of $X$ with $d\leq1$. Since $\boldsymbol{\Sigma}^0_1$ sets are $\boldsymbol{\Sigma}^0_2$ sets
({prf:ref}`prop-hierarchy-inclusions`), the set $P$ is a countable intersection of countable unions of closed sets. So there are closed sets
$C_{i,j}\subseteq X$, $i,j\geq1$, with

$$
P=\bigcap_{i\geq1}\bigcup_{j\geq1}C_{i,j}\qquad\text{and}\qquad C_{i,j}\subseteq C_{i,j+1}.
$$

Let $d(x,C)$ be the distance of $x$ to $C$, and let $d(x,\emptyset)=1$. For $k\geq0$ let $h_k\colon[0,1]\to[0,1]$ be a continuous function
that is $1$ on $[2^{-k-1},2^{-k}]$ and $0$ outside the open interval from $2^{-k-2}$ to $2^{-k+1}$. We enumerate the triples $(i,j,k)$ and
define the coordinates of $q(x)$ by

$$
q(x)_{(i,j,k)}=2^{-i}h_k\bigl(d(x,C_{i,j})\bigr).
$$

The map $q$ is continuous. We have $q(x)\in Z$ if and only if for every $\varepsilon>0$ only finitely many coordinates of $q(x)$ are larger
than $\varepsilon$. Let $x\in P$. The coordinates with $2^{-i}\leq\varepsilon$ are at most $\varepsilon$. For each of the finitely many
other numbers $i$ there is $j_0$ with $x\in C_{i,j}$ for all $j\geq j_0$. For these $j$ all coordinates are $2^{-i}h_k(0)=0$, and for each
$j<j_0$ with $x\notin C_{i,j}$ the number $d(x,C_{i,j})$ is positive, and so at most three of the numbers $h_k(d(x,C_{i,j}))$ are not $0$.
So $q(x)\in Z$. Let $x\notin P$. Then there is $i$ with $x\notin C_{i,j}$ for all $j\geq1$. For every $j$ there is $k$ with $2^{-k-1}\leq
d(x,C_{i,j})\leq2^{-k}$, and then $q(x)_{(i,j,k)}=2^{-i}$. So infinitely many coordinates are equal to $2^{-i}$, and $q(x)\notin Z$. Since
$[0,1]^{\mathbb{N}}$ is a Polish space ({prf:ref}`ex-polish-spaces`(2)), $Z$ is $\boldsymbol{\Pi}^0_3$-complete in the sense of
{prf:ref}`def-complete-set`.

(2) If $q$ is the map of (1) for a $\boldsymbol{\Pi}^0_3$ set $P\subseteq X$, then $pq\colon X\to Y$ is continuous with $(pq)^{-1}(Q)=P$.
:::

:::{prf:theorem} Exactness constants in weakly open sets
:label: thm-local-exactness

Let $\mathcal{X}$ be one of the sets $OS_d$ with $d\geq2$, $OSy_d$ with $d\geq3$, and $HH_d$ with $d\geq2$, with the weak topology, and let
$\Omega\subseteq\mathcal{X}$ be nonempty and weakly open. There is $c>0$ with the following properties.

1. For every $\delta$ with $0<\delta<c$ there is a continuous map $a\mapsto F(a)$ of $[0,1]^{\mathbb{N}}$ into $\Omega$ with

   $$
     \operatorname{ex}(F(a))=1+\delta\limsup_{n\to\infty}a_n\qquad\text{for all }a\in[0,1]^{\mathbb{N}}.
   $$

   If $\mathcal{X}=HH_d$, then the map can be chosen as a homeomorphism of $[0,1]^{\mathbb{N}}$ onto a subspace of $\Omega$.
1. For every $t$ with $1\leq t<1+c$ the sets $\{E\in\Omega:\operatorname{ex}(E)=t\}$ and $\{E\in\Omega:\operatorname{ex}(E)\leq t\}$ are
   $\boldsymbol{\Pi}^0_3$-complete subsets of the Polish space $\Omega$.
:::

:::{prf:proof}
*The choices.* By {prf:ref}`cor-one-exact-locus`(1) there is a $1$-exact point $F\in\Omega$. Let $f$ be a distinguished basis of $F$
({prf:ref}`lem-distinguished-bases`), let $\varepsilon$ be the number of {prf:ref}`lem-local-joins`(3) for $\Omega$, $F$, and $f$, let
$\theta=\varepsilon$, and let $\lambda$ be the number $\lambda_0$ of {prf:ref}`lem-local-joins`(4) for this $\varepsilon$. We use the blocks
of {prf:ref}`def-interpolated-blocks` for these data. Let $c$ be the number of {prf:ref}`lem-uniform-gap-blocks`, let $0<\delta<c$, and let
the pairs $u_n$ be a subsequence as in {prf:ref}`lem-tuned-blocks`(5).

All joins $F(I,s)$ belong to $\Omega$. Indeed, for $i\in I$ and for $\infty$ let $L_i'$ and $L_\infty'$ be the complete contractions of
{prf:ref}`lem-local-joins`(4) for $u_i$ and $u_\infty$. The map $L_i^0$ is a complete contraction on $F$ as well, because $\|\varphi_+\|=1$
on $F$ ({prf:ref}`prop-cb-functional`(3)). So $s_iL_i'+(1-s_i)L_i^0$ is a complete contraction at a distance of at most $\varepsilon$ from
$L_{i,s_i}$, and {prf:ref}`lem-local-joins`(3) applies by {prf:ref}`lem-tuned-blocks`(1).

*The tuning.* Let $I_n=\{1,\dots,n\}$, let $b_n=\frac1{n+1}$, and for $a\in[0,1]^{\mathbb{N}}$ let $\sigma_n(a)=b_n+(1-b_n)a_n\in[b_n,1]$.
We define recursively numbers $t_n(a)\in[0,1]$ that depend continuously on $a_1,\dots,a_n$, such that, with
$t^{(n)}(a)=(t_1(a),\dots,t_n(a))$,

$$
\gamma_n\bigl(I_{n-1},t^{(n-1)}(a),t_n(a)\bigr)=1+\delta\sigma_n(a)\qquad\text{for }n\geq1.
$$ (eq-tuned-parameters)

Let $t_1,\dots,t_{n-1}$ be defined. The function $\gamma(t)=\gamma_n(I_{n-1},t^{(n-1)}(a),t)$ is continuous and convex on $[0,1]$ with
$\gamma(0)\leq1$ and $\gamma(1)\geq1+c>1+\delta$ ({prf:ref}`lem-tuned-blocks`(2) and (3)). So there is $t$ with
$\gamma(t)=1+\delta\sigma_n(a)$. There is only one: if $t<t'$ were two such numbers, then $t=\mu t'$ with $0\leq\mu<1$, and
$\gamma(t)\leq(1-\mu)\gamma(0)+\mu\gamma(t')<\gamma(t')$ by convexity, because $\gamma(0)\leq1<\gamma(t')$. Let $t_n(a)$ be this number. Let
$a^{(r)}\to a$ in $[0,1]^{\mathbb{N}}$. By the continuity of $\gamma_n(I_{n-1},\cdot,\cdot)$ ({prf:ref}`lem-tuned-blocks`(3)) every limit of
a subsequence of $(t_n(a^{(r)}))_r$ satisfies {eq}`eq-tuned-parameters` for $a$, and so it is $t_n(a)$. Since $[0,1]$ is compact,
$t_n(a^{(r)})\to t_n(a)$.

Let $F_n(a)=F(I_n,t^{(n)}(a))$ for $n\geq0$, so that $F_0(a)=F(\emptyset)$, and let $F(a)=F(\{1,2,\dots\},(t_n(a))_{n\geq1})$. All these
spaces belong to $\Omega$. The space $F_n(a)$ is $1$-exact by {prf:ref}`lem-local-joins`(5), because the C*-algebras $M_9(A_\infty)$ and
$M_9(M_{d_i})$ are exact ({prf:ref}`thm-free-group-exact` and {prf:ref}`cor-exact-algebras-permanence`). By {eq}`eq-join-norm`, for $z\in
M_k(F)$,

$$
\|z\|_{F(a)}=\max\Bigl\{\|z\|_{F_n(a)},\ \sup_{m>n}\|(L_{m,t_m(a)}^G)_k(z)\|\Bigr\}.
$$ (eq-tuned-limit)

*Continuity.* Let $k\geq1$ and $\varepsilon'>0$, and let $N$ be the number of {prf:ref}`lem-tuned-blocks`(4) for $k$ and $\varepsilon'$. For
$n\geq N$, for all $a\in[0,1]^{\mathbb{N}}$, and for all $z\in M_k(F)$, {eq}`eq-tuned-limit` gives

$$
\|z\|_{F_n(a)}\leq\|z\|_{F(a)}\leq(1+\varepsilon')\|z\|_{F_n(a)},
$$ (eq-tuned-truncation)

because $\|z\|_{F(\emptyset)}\leq\|z\|_{F_n(a)}$. For fixed $n$ and $z$ the function $a\mapsto\|z\|_{F_n(a)}$ is continuous by
{prf:ref}`lem-tuned-blocks`(3) and the continuity of $t_1,\dots,t_n$. So $a\mapsto\|z\|_{F(a)}$ is continuous for every $z$. Hence, if
$a^{(r)}\to a$, then the admissible bases $f$ of the spaces $F(a^{(r)})$ converge at every level to the basis $f$ of $F(a)$, and
$F(a^{(r)})\to F(a)$ weakly by {prf:ref}`prop-marked-bases`(1).

*The exactness constant.* We fix $a$ and omit it from the notation. Let $\Delta_k$ be the completely bounded norm of the identity map
$F_k\to F(a)$. The identity map $F(a)\to F_k$ is a complete contraction, and $F_k$ is $1$-exact. So $\operatorname{ex}(F(a))\leq\Delta_k$
for all $k$ by {prf:ref}`prop-exactness-constant-distance`(1). By {eq}`eq-tuned-truncation` the bases $f$ of the spaces $F_k$ converge for
$k\to\infty$ at every level to the basis $f$ of $F(a)$. So $\limsup_k\Delta_k\leq\operatorname{ex}(F(a))$ by
{prf:ref}`thm-continuity-points-exactness`(1). Hence

$$
\operatorname{ex}(F(a))=\lim_{k\to\infty}\Delta_k.
$$

By {eq}`eq-tuned-limit`, {prf:ref}`prop-operator-space-sums`(2), and {prf:ref}`lem-tuned-blocks`(1) we have

$$
\Delta_k=\max\Bigl\{1,\ \sup_{n>k}\gamma_n(I_k,t^{(k)},t_n)\Bigr\}.
$$

For $n>k$ the last claim of {prf:ref}`lem-tuned-blocks`(1) and {eq}`eq-tuned-parameters` give
$\gamma_n(I_k,t^{(k)},t_n)\geq1+\delta\sigma_n$. For an upper bound let $\Gamma_k(t)=\gamma_{I_k}(t^{(k)},t)$ with the function
$\gamma_{I_k}$ of {prf:ref}`lem-tuned-blocks`(5). By {prf:ref}`lem-tuned-blocks`(1) and (3) the functions $\Gamma_0,\Gamma_1,\dots$ on
$[0,1]$ are nonnegative, they have a common Lipschitz constant, and $\Gamma_k\geq\Gamma_{k+1}$. So they converge pointwise to a continuous
function $\Gamma$, and the numbers $r_k=\sup_t(\Gamma_k(t)-\Gamma(t))$ tend to $0$ by {prf:ref}`thm-dini`. For $n>k$ we get, by (a) of
{prf:ref}`lem-tuned-blocks`(5),

$$
\begin{aligned}
\gamma_n(I_k,t^{(k)},t_n)&\leq\Gamma_k(t_n)+2^{-n}\leq\Gamma_{n-1}(t_n)+r_k+2^{-n}\\
&\leq\gamma_n(I_{n-1},t^{(n-1)},t_n)+r_k+2^{1-n}\leq1+\delta\sigma_n+r_k+2^{-k}.
\end{aligned}
$$

So $\sup_{n>k}(1+\delta\sigma_n)\leq\Delta_k\leq\sup_{n>k}(1+\delta\sigma_n)+r_k+2^{-k}$. For $k\to\infty$ this gives
$\operatorname{ex}(F(a))=1+\delta\limsup_n\sigma_n(a)=1+\delta\limsup_na_n$, because $b_n\to0$.

*The embedding.* Let $\mathcal{X}=HH_d$, and suppose that $F(a)$ and $F(a')$ are the same point of $HH_d$. Then there is a completely
isometric isomorphism $R\colon F(a)\to F(a')$. The basis $f$ is orthonormal in both spaces, and so the identity map $\iota\colon F(a)\to
F(a')$ and $R$ are unitary maps. The map $R^{-1}\iota$ is a unitary map of $F(a)$, which is completely isometric by
{prf:ref}`lem-homogeneous-unitaries`(2). So $\iota$ is completely isometric, that is, $\|z\|_{F(a)}=\|z\|_{F(a')}$ for all $k\geq1$ and
$z\in M_k(F)$. Suppose that $a\neq a'$, and let $n$ be the smallest number with $a_n\neq a_n'$. Then $t^{(n-1)}(a)=t^{(n-1)}(a')$, and so
$F_{n-1}(a)=F_{n-1}(a')$ with the same matrix norms. Let $\iota_a\colon F_{n-1}(a)\to F(a)$ be the identity map, and let $k=9d_n$. By
{eq}`eq-tuned-limit`, {prf:ref}`lem-tuned-blocks`(1), {eq}`eq-tuned-parameters`, and (b) of {prf:ref}`lem-tuned-blocks`(5), the norm of
$(\iota_a)_k$ is the maximum of $1$, of $1+\delta\sigma_n(a)$, and of a number that is at most $1+\frac12\delta b_n$. Since $\sigma_n(a)\geq
b_n$, it is $1+\delta\sigma_n(a)$. The same holds for $a'$, and the two norms are equal. So $\sigma_n(a)=\sigma_n(a')$ and $a_n=a_n'$, a
contradiction. So the map $a\mapsto F(a)$ is injective. It is a homeomorphism onto its image by {prf:ref}`thm-compact-to-hausdorff`(2). This
proves (1).

(2) The space $\mathcal{X}$ is compact and metrizable ({prf:ref}`prop-weak-operator-spaces`(1)). So it is a Polish space
({prf:ref}`thm-compact-metric-spaces`), and so is its open subset $\Omega$ ({prf:ref}`thm-gdelta-polish`). By
{prf:ref}`prop-one-exact-upper-bound`(2) and {prf:ref}`prop-hierarchy-closure` the two sets are $\boldsymbol{\Pi}^0_3$ subsets of $\Omega$.
Let $\delta$ be a number with $t-1<\delta<c$ and $\delta>0$, let $a\mapsto F(a)$ be the map of (1) for $\delta$, and let
$\beta=(t-1)/\delta\in[0,1)$. For $a\in[0,1]^{\mathbb{N}}$ let $p(a)=F(a')$ with $a_n'=\beta+(1-\beta)a_n$. Then $p$ is continuous, and

$$
\operatorname{ex}(p(a))=1+\delta\beta+\delta(1-\beta)\limsup_{n\to\infty}a_n=t+\delta(1-\beta)\limsup_{n\to\infty}a_n.
$$

So $\operatorname{ex}(p(a))\leq t$ if and only if $\operatorname{ex}(p(a))=t$, and this holds if and only if $a_n\to0$. The claim follows
from {prf:ref}`lem-null-sequences-pi03`(2).
:::

:::{prf:theorem} The Borel class of the set of the $1$-exact spaces
:label: thm-one-exact-complexity

For $n\geq1$ let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$ with the weak topology, and let
$\mathcal{X}_1=\{E\in\mathcal{X}:\operatorname{ex}(E)=1\}$ be the set of its $1$-exact points.

1. If $\mathcal{X}$ is $OS_n$ or $HH_n$ with $n\geq2$, or $OSy_n$ with $n\geq3$, then $\mathcal{X}_1$ is $\boldsymbol{\Pi}^0_3$-complete. So
   it is not a $\boldsymbol{\Sigma}^0_3$ set, and in particular neither a $G_\delta$ set nor a countable union of closed sets.
1. In the other cases, that is, for $OS_1$, $HH_1$, $OSy_1$, and $OSy_2$, the set $\mathcal{X}$ has only one point, and this point is
   $1$-exact.
1. There are $\delta>0$ and continuous maps $E\colon[0,1]^{\mathbb{N}}\to HH_2$ and $S\colon[0,1]^{\mathbb{N}}\to OSy_3$ with

   $$
     \operatorname{ex}(E(a))=\operatorname{ex}(S(a))=1+\delta\limsup_{n\to\infty}a_n\qquad\text{for all }a\in[0,1]^{\mathbb{N}},
   $$

   such that $E$ is a homeomorphism onto a subspace of $HH_2$.
:::

:::{prf:proof}
(1) The first claim is {prf:ref}`thm-local-exactness`(2) for $\Omega=\mathcal{X}$ and $t=1$. By {prf:ref}`thm-hierarchy-proper` there is a
$\boldsymbol{\Pi}^0_3$ set $P\subseteq2^{\mathbb{N}}$ that is not a $\boldsymbol{\Sigma}^0_3$ set. By {prf:ref}`def-complete-set` it is the
preimage of $\mathcal{X}_1$ under a continuous map $2^{\mathbb{N}}\to\mathcal{X}$. So $\mathcal{X}_1$ is not a $\boldsymbol{\Sigma}^0_3$ set
({prf:ref}`prop-hierarchy-closure`). The $G_\delta$ sets and the countable unions of closed sets are the $\boldsymbol{\Pi}^0_2$ sets and the
$\boldsymbol{\Sigma}^0_2$ sets, and they are $\boldsymbol{\Sigma}^0_3$ sets ({prf:ref}`prop-hierarchy-inclusions`).

(2) This is {prf:ref}`cor-one-exact-locus`(3).

(3) We apply {prf:ref}`thm-local-exactness`(1) to $\Omega=HH_2$ and to $\Omega=OSy_3$, and we choose for $\delta$ a number that is smaller
than both constants $c$.
:::

By the proof, the set $\mathcal{X}_1$ in (1) is hard in a stronger sense than the definition requires: every $\boldsymbol{\Pi}^0_3$ subset
of every metrizable space is the preimage of $\mathcal{X}_1$ under a continuous map ({prf:ref}`lem-null-sequences-pi03`(1)).

(sec-weak-strong-category)=
## Points of continuity and category

:::{prf:lemma} Domination in operator systems of finite dimension
:label: lem-system-domination

Let $E$ be an operator system of finite dimension with a basis $e_1,\dots,e_d$ of self-adjoint elements, and let
$C=\sum_{j=1}^d\|e_j\|\,\|e_j^*\|$. There is a unital completely positive functional $\tau\colon E\to\mathbb{C}$ with the following
properties.

1. For every $k\geq1$ and every positive $z\in M_k(E)$ we have $z\leq C\,\tau_k(z)\otimes1$.
1. Let $T$ be an operator system, let $\varepsilon\geq0$, and let $R\colon E\to T$ be a linear map with $R(1)=1$, $R(z^*)=R(z)^*$ for all
   $z\in E$, and $\|R\|_{\mathrm{cb}}\leq1+\varepsilon$. Then the map

   $$
     z\mapsto\frac{R(z)+\frac12C\varepsilon\,\tau(z)1}{1+\frac12C\varepsilon}
   $$

   is unital and completely positive. In particular it is a complete contraction.
:::

:::{prf:proof}
Let $E$ be an operator system in the C*-algebra $A$. Since the basis is self-adjoint, $e_j^*(z^*)=\overline{e_j^*(z)}$ for $z\in E$. By
{prf:ref}`thm-cb-decomposition`(2) for $H=\mathbb{C}$ and {prf:ref}`prop-cb-functional`(1) there are positive functionals $p_j$ and $q_j$ on
$A$ with $e_j^*=p_j-q_j$ on $E$ and $p_j(1)+q_j(1)=\|e_j^*\|$. Let $\tau=C^{-1}\sum_j\|e_j\|(p_j+q_j)$ on $E$. Then $\tau(1)=1$, and $\tau$
is completely positive, because positive functionals on $A$ are completely positive ({prf:ref}`ex-completely-positive`(2)).

(1) Let $z\in M_k(E)$ be positive, let $a_j=(e_j^*)_k(z)$, so that $z=\sum_ja_j\otimes e_j$, and let $P_j=(p_j+q_j)_k(z)$. Since
$(p_j)_k(z)$ and $(q_j)_k(z)$ are positive, $-P_j\leq a_j\leq P_j$. Let $n_j=\|e_j\|$ and $e_j'=e_j/n_j$. Then

$$
P_j\otimes1-a_j\otimes e_j'=\tfrac12\bigl((P_j-a_j)\otimes(1+e_j')+(P_j+a_j)\otimes(1-e_j')\bigr)\geq0,
$$

because $a\otimes b=(a^{1/2}\otimes b^{1/2})^2$ is positive for positive $a\in M_k$ and $b\in A$. So $z=\sum_ja_j\otimes
e_j\leq\sum_jn_jP_j\otimes1=C\,\tau_k(z)\otimes1$.

(2) Let $z\in M_k(E)$ be positive, and let $Q=C\,\tau_k(z)\in M_k$. We show that $R_k(z)\geq-\frac12\varepsilon\,Q\otimes1$. Suppose first
that $Q$ is invertible. Then $z'=(Q^{-1/2}\otimes1)z(Q^{-1/2}\otimes1)$ satisfies $0\leq z'\leq1$ by (1). So $\|z'-\frac12\|\leq\frac12$,
and hence $\|R_k(z')-\frac12\|\leq\frac12(1+\varepsilon)$. The element $R_k(z')$ is self-adjoint, and so
$R_k(z')\geq\frac12-\frac12(1+\varepsilon)=-\frac12\varepsilon$. Since $R_k(z)=(Q^{1/2}\otimes1)R_k(z')(Q^{1/2}\otimes1)$, the inequality
follows. In general we apply this to $z+\gamma1$ with $\gamma>0$, for which $Q$ is replaced by the invertible matrix $Q+C\gamma1$, and let
$\gamma\to0$. So $R+\frac12C\varepsilon\,\tau(\cdot)1$ is completely positive, and its value at $1$ is $(1+\frac12C\varepsilon)1$. The last
claim is {prf:ref}`prop-unital-complete-contraction`(2).
:::

:::{prf:proposition} Joins far from the points of continuity
:label: prop-join-not-limit

Let $\mathcal{X}$, $F$, $f$, $\theta$, and $\lambda$ be as in {prf:ref}`def-local-join` and {prf:ref}`def-join-of-a-pair`, let $F$ be
$1$-exact, and let $u_\infty$ be the pair of the canonical unitary elements of $C^*_r(\mathbb{F}_2)$. Then the join $J(u_\infty)$ is
$1$-exact, and it does not belong to the closure, for the weak topology, of the set of the points $E\in\mathcal{X}$ at which the identity
map from the weak to the strong topology of $\mathcal{X}$ is continuous.
:::

:::{prf:proof}
Let $A_\infty=C^*_r(\mathbb{F}_2)$, and let $A_n=M_{d_n}$ and $u_n$, $n\geq1$, be the algebras and the pairs of {prf:ref}`lem-free-pairs`.
Let $S=J(u_\infty)$ and $S_n=J(u_n)$. By {prf:ref}`lem-local-joins`(2) these joins are points of $\mathcal{X}$ with the admissible basis
$f$; for $HH_d$ the hypothesis holds by part (1) of the same lemma. The space $S$ is $1$-exact by {prf:ref}`lem-local-joins`(5) and
{prf:ref}`thm-free-group-exact`.

The weak topology is metrizable ({prf:ref}`prop-weak-operator-spaces`(1)). So we suppose that points of continuity $E_k$, $k\geq1$, converge
to $S$ in the weak topology, and we derive a contradiction. By {prf:ref}`prop-marked-bases`(2) there are admissible bases
$e^k=(e_1^k,\dots,e_d^k)$ of $E_k$ that converge to $f$ at every level. Let $\Lambda_k\colon E_k\to S$ be the linear map with
$\Lambda_k(e_j^k)=f_j$. By {prf:ref}`thm-continuity-points-exactness`(1), and since $\operatorname{ex}(S)=1$,

$$
\varepsilon_k=\max\{0,\|\Lambda_k\|_{\mathrm{cb}}-1\}\to0\qquad\text{for }k\to\infty.
$$

*Step 1, complete contractions.* There are complete contractions $R_k\colon E_k\to S$ and matrices $[r_{ij}^k]\in M_d$ with

$$
R_k(e_j^k)=\sum_{i=1}^dr_{ij}^kf_i,\qquad\lim_{k\to\infty}r_{ij}^k=\begin{cases}1&\text{if }i=j,\\0&\text{if }i\neq j.\end{cases}
$$ (eq-corrected-maps)

If $\mathcal{X}$ is $OS_d$ or $HH_d$, we take $R_k=(1+\varepsilon_k)^{-1}\Lambda_k$. Let $\mathcal{X}=OSy_d$. The maps $\Lambda_k$ are
unital, and they satisfy $\Lambda_k(z^*)=\Lambda_k(z)^*$, because the bases are self-adjoint. The numbers $\|e_j^k\|$ converge, and the
coordinate functionals of $e^k$ are the compositions of $\Lambda_k$ with those of $f$ on $S$. So the numbers
$C_k=\sum_j\|e_j^k\|\,\|(e_j^k)^*\|$ are bounded. Let $\tau_k$ be the functional of {prf:ref}`lem-system-domination` for $E_k$ and $e^k$,
and let

$$
R_k(z)=\bigl(1+\tfrac12C_k\varepsilon_k\bigr)^{-1}\bigl(\Lambda_k(z)+\tfrac12C_k\varepsilon_k\,\tau_k(z)1\bigr).
$$

This is a unital complete contraction with $R_k(z^*)=R_k(z)^*$. Since $|\tau_k(e_j^k)|\leq\|e_j^k\|$ and $1=f_1$, {eq}`eq-corrected-maps`
holds.

*Step 2, maps into the joins of matrices.* For $k,n\geq1$ let $D_{k,n}\colon E_k\to S_n$ be the linear map with
$D_{k,n}(e_j^k)=\sum_ir_{ij}^kf_i$. We show that $\limsup_n\|D_{k,n}\|_{\mathrm{cb}}\leq1$ for every $k$. Let
$\Gamma_n=\{(z,D_{k,n}(z)):z\in E_k\}\subseteq E_k\oplus S_n$, with the basis $e^{k,n}$ of the elements $(e_j^k,D_{k,n}(e_j^k))$. This is a
point of $\mathcal{X}$ with an admissible basis. For $OS_d$ this is clear, and for $OSy_d$ it holds because $D_{k,n}$ is unital and
compatible with the involutions. For $HH_d$ the map $D_{k,n}$ maps the orthonormal basis $e^k$ to $\varrho f$ with
$\varrho=(1+\varepsilon_k)^{-1}\leq1$. So the norm of $(z,D_{k,n}(z))$ is $\|z\|$, and a unitary matrix acts, by its action on the
coordinates for the bases $e^k$ and $f$, completely isometrically on $E_k$ and on $S_n$ ({prf:ref}`lem-homogeneous-unitaries`(2)), and hence
on $\Gamma_n$. So $\Gamma_n$ is homogeneous by the same lemma. For $l\geq1$ and $a_1,\dots,a_d\in M_l$ the level norm of $e^{k,n}$ at
$(a_1,\dots,a_d)$ is

$$
\max\Bigl\{\Bigl\|\sum_ja_j\otimes e_j^k\Bigr\|,\ \Bigl\|\sum_i\Bigl(\sum_jr_{ij}^ka_j\Bigr)\otimes f_i\Bigr\|_{M_l(S_n)}\Bigr\}.
$$

By {prf:ref}`lem-local-joins`(6) and {prf:ref}`lem-free-pairs`(1) the second norm converges for $n\to\infty$ to the norm of the same element
of $M_l(S)$. This is the norm of $(R_k)_l(\sum_ja_j\otimes e_j^k)$, which is at most $\|\sum_ja_j\otimes e_j^k\|$. So the bases $e^{k,n}$
converge for $n\to\infty$ at every level to $e^k$. Since $E_k$ is a point of continuity, the completely bounded norms of the marked maps
$E_k\to\Gamma_n$ converge to $1$ by {prf:ref}`lem-marked-maps`. Their compositions with the projection to $S_n$ are the maps $D_{k,n}$.

*Step 3, a test for unitary matrices.* For $m,n\geq1$ let $\beta(m,n)$ be the supremum of the numbers

$$
\Bigl\|\sum_{j=1}^2\bigl(W_j\otimes\overline{u_{n,j}}+W_j'\otimes\overline{u_{n,j}}^{\,*}\bigr)\Bigr\|
$$

over all contractions $W_1,W_2,W_1',W_2'\in M_m$. We show that $\limsup_n\beta(m,n)\leq2\sqrt3$ for every $m$. The matrices $\widehat
W_j=\begin{pmatrix}0&W_j\\W_j'^*&0\end{pmatrix}\in M_{2m}$ are contractions, and the sum above is the block in the first row and the second
column of $\sum_j(\widehat W_j\otimes\overline{u_{n,j}}+\widehat W_j^*\otimes\overline{u_{n,j}}^{\,*})$. Let $w_j$ be the matrix with the
entries that are the complex conjugates of those of $\widehat W_j$. Complex conjugation of all entries does not change the norm of a matrix.
So $\beta(m,n)$ is at most the supremum over all contractions $w_1,w_2\in M_{2m}$ of the numbers $\|\sum_j(w_j\otimes u_{n,j}+w_j^*\otimes
u_{n,j}^*)\|$. By {prf:ref}`lem-strong-convergence-coefficients`(3) these suprema converge for $n\to\infty$ to the supremum of the norms

$$
\Bigl\|\sum_{j=1}^2\bigl(w_j\otimes u_{\infty,j}+w_j^*\otimes u_{\infty,j}^*\bigr)\Bigr\|.
$$ (eq-free-test)

If $w_1$ and $w_2$ are unitary, this norm is $2\sqrt3$ by {prf:ref}`cor-free-group-tensor-unitaries`. The expression in {eq}`eq-free-test`
is real linear in $(w_1,w_2)$, and so its norm is a continuous function that is convex in $w_1$ and in $w_2$. Every contraction in $M_{2m}$
is a limit of convex combinations of unitary matrices ({prf:ref}`thm-russo-dye`). So the norm is at most $2\sqrt3$ for all contractions
$w_1$ and $w_2$: first for a unitary $w_2$, and then in general.

*Step 4, the choice of the sizes.* The points $E_k$ are $1$-exact by {prf:ref}`prop-matricial-objects-dense`(3). So there are $m_k\geq1$ and
injective linear maps $w_k\colon E_k\to M_{m_k}$ with $\|w_k\|_{\mathrm{cb}}\leq1$ and $\|w_k^{-1}\|_{\mathrm{cb}}\leq1+\frac1k$. After
$m_k$ is chosen, Steps 2 and 3 give numbers $n_1<n_2<\dotsb$ with

$$
\|D_{k,n_k}\|_{\mathrm{cb}}\leq1+\tfrac1k,\qquad\beta(m_k,n_k)\leq2\sqrt3+\tfrac1k.
$$

The linear map $L_{u_{n_k}}\colon S_{n_k}\to M_9(M_{d_{n_k}})$ is a complete contraction by {eq}`eq-join-norm`. So by
{prf:ref}`thm-cb-extension` there is a linear map $\Theta_k\colon M_{m_k}\to M_9(M_{d_{n_k}})$ with

$$
\|\Theta_k\|_{\mathrm{cb}}\leq\bigl(1+\tfrac1k\bigr)^2\qquad\text{and}\qquad\Theta_k(w_k(z))=L_{u_{n_k}}(D_{k,n_k}(z))\quad\text{for }z\in E_k.
$$

*Step 5, the limit.* Let $\mathcal{M}=\prod_kM_{m_k}/\bigoplus_kM_{m_k}$ and $\mathcal{N}=\prod_kM_{d_{n_k}}/\bigoplus_kM_{d_{n_k}}$, and
let $[z_k]$ denote the class of a bounded sequence $(z_k)$. The maps $\Theta_k$ give a linear map $\Theta\colon\mathcal{M}\to
M_9(\mathcal{N})$ whose entries are $\Theta([z_k])_{ij}=[\Theta_k(z_k)_{ij}]$, and {prf:ref}`prop-operator-space-sums`(3) shows, as
$\limsup_k\|\Theta_k\|_{\mathrm{cb}}\leq1$, that $\Theta$ is a complete contraction. Let

$$
j\colon S\to\mathcal{M},\qquad j(f_i)=[w_k(e_i^k)]\quad(i\leq d).
$$

For $a_1,\dots,a_d\in M_l$ the norm of $j_l(\sum_ia_i\otimes f_i)$ is $\limsup_k\|(w_k)_l(\sum_ia_i\otimes e_i^k)\|$ by
{prf:ref}`prop-operator-space-sums`(3). The numbers $\|\sum_ia_i\otimes e_i^k\|$ converge to $\|\sum_ia_i\otimes f_i\|$, and $w_k$ changes
them by a factor between $(1+\frac1k)^{-1}$ and $1$. So $j$ is a complete isometry. Let $x^k$ and $y^k$ be the elements of the basis $e^k$
with the same numbers as $x$ and $y$, let $X=j(x)=[w_k(x^k)]$ and $Y=j(y)=[w_k(y^k)]$, and let $v=(v_1,v_2)$ be the pair of the unitary
elements $v_i=[u_{n_k,i}]$ of $\mathcal{N}$. By {eq}`eq-corrected-maps`, and because the elements $L_{u_{n_k}}(f_i)$ have norms of at most
$1$, the norms of $\Theta_k(w_k(x^k))-A(u_{n_k})$ and $\Theta_k(w_k(y^k))-B$ tend to $0$. Hence

$$
\Theta(X)=A(v),\qquad\Theta(Y)=B.
$$

We may assume that $\mathcal{N}\subseteq B(H)$ for a Hilbert space $H\neq0$ with the same unit ({prf:ref}`thm-gelfand-naimark`). By
{prf:ref}`thm-cb-factorisation`(2) there are a unital $*$-homomorphism $\pi\colon\mathcal{M}\to B(K_1)$ and contractions $V_1,W_1\colon
H^9\to K_1$ with

$$
\Theta(z)=V_1^*\pi(z)W_1\qquad\text{for all }z\in\mathcal{M}.
$$

Let $D_0\neq0$ be a C*-algebra with unit that contains $F$, and let $D=D_0\oplus C(G,M_9(A_\infty))$, so that $S\subseteq D$ by
{eq}`eq-join-embedding`. By {prf:ref}`thm-cb-factorisation`(2) for the complete contraction $\pi j\colon S\to B(K_1)$ there are a unital
$*$-homomorphism $\rho\colon D\to B(K)$ and contractions $P,Q\colon K_1\to K$ with $\pi(j(z))=P^*\rho(z)Q$ for $z\in S$. Then $PV_1$ and
$QW_1$ are contractions with

$$
(PV_1)^*\rho(x_{u_\infty})QW_1=V_1^*\pi(X)W_1=A(v),\qquad(PV_1)^*\rho(y_{u_\infty})QW_1=B.
$$

By {prf:ref}`lem-local-join-recovery`(1) the operators $PV_1$ and $QW_1$ are isometries, and $\rho(x_{u_\infty})QW_1=PV_1A(v)$. Since $P$
and $V_1$ are contractions, $V_1$ is an isometry, and $\|PV_1\xi\|=\|V_1\xi\|$ for all $\xi\in H^9$, so that $P^*PV_1=V_1$. In the same way
$W_1$ is an isometry and $Q^*QW_1=W_1$. Hence

$$
\pi(X)W_1=P^*\rho(x_{u_\infty})QW_1=P^*PV_1A(v)=V_1\Theta(X).
$$

The other three formulas of {prf:ref}`lem-local-join-recovery`(1) give in the same way

$$
\pi(X)^*V_1=W_1\Theta(X)^*,\qquad\pi(Y)W_1=V_1\Theta(Y),\qquad\pi(Y)^*V_1=W_1\Theta(Y)^*.
$$

*Step 6, triple products.* Let $\mathcal{T}$ be the set of the $z\in\mathcal{M}$ with $\pi(z)W_1=V_1\Theta(z)$ and
$\pi(z)^*V_1=W_1\Theta(z)^*$. It is a closed linear subspace that contains $X$ and $Y$. For $z_1,z_2,z_3\in\mathcal{T}$ we have

$$
\begin{aligned}
\pi(z_1z_2^*z_3)W_1&=\pi(z_1)\pi(z_2)^*V_1\Theta(z_3)=\pi(z_1)W_1\Theta(z_2)^*\Theta(z_3)\\
&=V_1\Theta(z_1)\Theta(z_2)^*\Theta(z_3),\\
\pi(z_1z_2^*z_3)^*V_1&=\pi(z_3)^*\pi(z_2)W_1\Theta(z_1)^*=\pi(z_3)^*V_1\Theta(z_2)\Theta(z_1)^*\\
&=W_1\Theta(z_3)^*\Theta(z_2)\Theta(z_1)^*.
\end{aligned}
$$

We multiply the first formula by $V_1^*$ from the left and obtain

$$
z_1z_2^*z_3\in\mathcal{T}\qquad\text{and}\qquad\Theta(z_1z_2^*z_3)=\Theta(z_1)\Theta(z_2)^*\Theta(z_3).
$$ (eq-triple-product)

Let $z\in\mathcal{T}$, and let $g\colon[0,\|z\|^2]\to\mathbb{C}$ be continuous. If $g$ is a polynomial, then {eq}`eq-triple-product` shows
that $z\,g(z^*z)$ belongs to $\mathcal{T}$ and that its image is $\Theta(z)\,g(\Theta(z)^*\Theta(z))$. By uniform approximation with
polynomials ({prf:ref}`cor-functional-calculus`) the same holds for all $g$.

The linear space $\mathcal{R}=\Theta(\mathcal{T})\subseteq M_9(\mathcal{N})$ contains $A=A(v)$ and $B$, and with $r_1,r_2,r_3$ it contains
$r_1r_2^*r_3$. We write $e_{ij}$ for $e_{ij}\otimes1$. We have $\|X\|\leq1$. Let $g$ be a continuous function on $[0,1]$ that is $0$ on
$[0,\lambda^2]$ with $g(1)=1$. Then $Xg(X^*X)\in\mathcal{T}$, and its image $Ag(A^2)$ is $e_{00}$, because $A$ is diagonal with the entries
$1$, $0$, and $\lambda h_j(v)$, and $\|\lambda h_j(v)\|\leq\lambda$. So $e_{00}\in\mathcal{R}$. By {eq}`eq-join-neighbours` for the matrices
$e_{i0}$ we have $B^2e_{00}=\lambda^2(e_{00}+e_{20})$ and

$$
B^2e_{2j,0}=\lambda^2(e_{2j-2,0}+2e_{2j,0}+e_{2j+2,0})\qquad\text{for }1\leq j\leq3.
$$

So $e_{2j,0}\in\mathcal{R}$ for $0\leq j\leq4$ by induction, and the adjoint formulas for $e_{0,2j}B^2$ give $e_{0,2j}\in\mathcal{R}$. Hence
$e_{0,2j}A^*e_{2j,0}=\lambda e_{00}\otimes h_j(v)$ belongs to $\mathcal{R}$ for $1\leq j\leq4$, and so do

$$
e_{00}\otimes v_1=e_{00}\otimes\bigl(h_1(v)+\sqrt{-1}\,h_2(v)\bigr),\qquad e_{00}\otimes v_2=e_{00}\otimes\bigl(h_3(v)+\sqrt{-1}\,h_4(v)\bigr),
$$

and in the same way $e_{00}\otimes v_1^*$ and $e_{00}\otimes v_2^*$.

*Step 7, the contradiction.* Let $r$ be one of the four elements $e_{00}\otimes v_i$ and $e_{00}\otimes v_i^*$, and let $z\in\mathcal{T}$
with $\Theta(z)=r$. Let $g_1(t)=\min\{1,t^{-1/2}\}$ for $t>0$ and $g_1(0)=1$. The element $z\,g_1(z^*z)$ of $\mathcal{T}$ is a contraction,
because $t\,g_1(t)^2\leq1$ for $t\geq0$, and its image is $r\,g_1(r^*r)=r$, because $r^*r=e_{00}$ and $g_1(1)=1$. So there are contractions
$Z_i,Z_i'\in\mathcal{M}$ with $\Theta(Z_i)=e_{00}\otimes v_i$ and $\Theta(Z_i')=e_{00}\otimes v_i^*$. If a sequence $(z_k)$ represents a
contraction in $\mathcal{M}$, then $\limsup_k\|z_k\|\leq1$, and the sequence of the elements $z_k/\max\{1,\|z_k\|\}$ represents the same
element. So there are contractions $W_{k,i},W_{k,i}'\in M_{m_k}$ with $Z_i=[W_{k,i}]$ and $Z_i'=[W_{k,i}']$, and for $k\to\infty$

$$
\|\Theta_k(W_{k,i})-e_{00}\otimes u_{n_k,i}\|\to0,\qquad\|\Theta_k(W_{k,i}')-e_{00}\otimes u_{n_k,i}^*\|\to0\qquad\text{for }i\in\{1,2\}.
$$ (eq-lifted-unitaries)

By the choice of $n_k$ the matrix

$$
\Xi_k=\sum_{i=1}^2\bigl(W_{k,i}\otimes\overline{u_{n_k,i}}+W_{k,i}'\otimes\overline{u_{n_k,i}}^{\,*}\bigr)\in M_{m_k}\otimes M_{d_{n_k}}
$$

has a norm of at most $2\sqrt3+\frac1k$. So the norm of its image under $\Theta_k\otimes\mathrm{id}$ is at most
$(1+\frac1k)^2(2\sqrt3+\frac1k)$. By {eq}`eq-lifted-unitaries` the distance of this image to $e_{00}\otimes Y_k$ with

$$
Y_k=\sum_{i=1}^2\bigl(u_{n_k,i}\otimes\overline{u_{n_k,i}}+u_{n_k,i}^*\otimes\overline{u_{n_k,i}}^{\,*}\bigr)
$$

tends to $0$. If $w$ is a unitary matrix of size $m$, then $w\otimes\overline w$ fixes the vector $\sum_pe_p\otimes e_p$, where
$e_1,\dots,e_m$ is the standard basis of $\mathbb{C}^m$, because the coordinate of the image at $e_q\otimes e_r$ is
$\sum_pw_{qp}\overline{w_{rp}}=(ww^*)_{qr}$. We apply this to $w=u_{n_k,i}$ and to $w=u_{n_k,i}^*$ and get $\|Y_k\|\geq4$. For $k\to\infty$
we obtain $4\leq2\sqrt3$, which is false.
:::

:::{prf:theorem} Weak and strong convergence
:label: thm-weak-strong-continuity

Let $\mathcal{X}$ be one of the sets $OS_d$ with $d\geq2$, $OSy_d$ with $d\geq3$, and $HH_d$ with $d\geq2$. Let $\mathcal{C}$ be the set of
the points of $\mathcal{X}$ at which the identity map from the weak to the strong topology is continuous. The words open, closed, dense,
nowhere dense, meagre, and comeagre refer to the weak topology of $\mathcal{X}$.

1. The set $\mathcal{C}$ is nowhere dense.
1. Every subset of $\mathcal{X}$ that is separable for the strong topology is meagre. So no nonempty open subset of $\mathcal{X}$ is
   separable for the strong topology.
1. The set of the $1$-exact points of $\mathcal{X}$ is dense and meagre.
1. For every nonempty open set $\Omega\subseteq\mathcal{X}$ there are a nonempty open set $V\subseteq\Omega$ and a number $r>0$ such that
   the set $\{E\in V:\operatorname{ex}(E)\geq e^r\}$ is comeagre in $V$.
:::

:::{prf:proof}
The space $\mathcal{X}$ is compact and metrizable ({prf:ref}`prop-weak-operator-spaces`(1)). So $\mathcal{X}$ and all its open subsets are
Baire spaces ({prf:ref}`thm-baire-locally-compact` and {prf:ref}`prop-baire-subspaces`(1)): countable intersections of dense open subsets
are dense, and nonempty open subsets are not meagre ({prf:ref}`prop-baire-space-equivalences`).

(1) Let $\Omega\subseteq\mathcal{X}$ be nonempty and open. By {prf:ref}`cor-one-exact-locus`(1) there is a $1$-exact point $F\in\Omega$, and
it has a distinguished basis ({prf:ref}`lem-distinguished-bases`). By {prf:ref}`lem-local-joins`(3) and (4) there are $\theta$ and $\lambda$
such that the join $J(u_\infty)$ belongs to $\Omega$. By {prf:ref}`prop-join-not-limit` it does not belong to the closure of $\mathcal{C}$.
So the closure of $\mathcal{C}$ contains no nonempty open set.

(2) Let $\mathcal{S}\subseteq\mathcal{X}$ be separable for the strong topology, and let $S_1,S_2,\dots$ be a sequence in $\mathcal{X}$ whose
closure for the strong topology contains $\mathcal{S}$. For $i,j\geq1$ the set

$$
B_{i,j}=\Bigl\{E\in\mathcal{X}:d_{\mathrm{cb}}(E,S_i)\leq1+\frac1j\Bigr\}
$$

is closed ({prf:ref}`prop-weak-operator-spaces`(2)), and $\mathcal{S}\subseteq\bigcup_iB_{i,j}$ for every $j$. Let $B_{i,j}^\circ$ be the
interior of $B_{i,j}$. The set $N=\bigcup_{i,j}(B_{i,j}\setminus B_{i,j}^\circ)$ is a countable union of closed sets with empty interior,
and so it is meagre. Let $E\in\mathcal{S}\setminus N$. For every $j$ there is $i$ with $E\in B_{i,j}$, and then $E\in B_{i,j}^\circ$. All
points $E'$ of the open set $B_{i,j}^\circ$ satisfy $d_{\mathrm{cb}}(E,E')\leq(1+\frac1j)^2$ by {prf:ref}`prop-level-distances`(1). So the
identity map is continuous at $E$, that is, $E\in\mathcal{C}$. Hence $\mathcal{S}\subseteq N\cup\mathcal{C}$, and this set is meagre by (1).
The last claim follows, because nonempty open sets are not meagre.

(3) The set of the $1$-exact points is dense, and it is separable for the strong topology ({prf:ref}`cor-one-exact-locus`(1)). So it is
meagre by (2).

(4) For $j\geq1$ let $U_j$ be the union of all open sets $O\subseteq\Omega$ with $\log d_{\mathrm{cb}}(E,E')<\frac1j$ for all $E,E'\in O$. A
point of $\bigcap_jU_j$ has for every $j$ such a neighbourhood, and so it belongs to $\mathcal{C}$. If all sets $U_j$ were dense in
$\Omega$, then $\bigcap_jU_j$ would be dense in the Baire space $\Omega$, and $\Omega$ would be contained in the closure of $\mathcal{C}$,
against (1). So there is $j$ such that $U_j$ is not dense in $\Omega$. Let $V\neq\emptyset$ be the set of the points of $\Omega$ that do not
belong to the closure of $U_j$. It is open, and no nonempty open subset $O$ of $V$ satisfies $\log d_{\mathrm{cb}}(E,E')<\frac1j$ for all
$E,E'\in O$. Let $0<r<\frac1{2j}$.

Let $\mathcal{Y}=OSy_d$ if $\mathcal{X}=OSy_d$, and $\mathcal{Y}=OS_d$ otherwise. By {prf:ref}`prop-strongly-separable-subspaces`(3) and
{prf:ref}`prop-level-distances`(5) there is a sequence $F_1,F_2,\dots$ of matricial points of $\mathcal{Y}$ that is dense, for the strong
topology, in the set of all these points. The sets $B_i=\{E\in V:d_{\mathrm{cb}}(E,F_i)\leq e^r\}$ are closed in $V$
({prf:ref}`prop-weak-operator-spaces`(2)), and $\log d_{\mathrm{cb}}(E,E')\leq2r<\frac1j$ for $E,E'\in B_i$. So $B_i$ has empty interior,
and $V\setminus\bigcup_iB_i$ is comeagre in $V$. For a point $E$ of this set we have $d_{\mathrm{cb}}(E,F_i)>e^r$ for all $i$, and hence
$d_{\mathrm{cb}}(E,F)\geq e^r$ for all matricial points $F$ of $\mathcal{Y}$. So $\operatorname{ex}(E)\geq e^r$ by
{prf:ref}`def-exactness-constant` and {prf:ref}`prop-exactness-constant-systems`.
:::

By (2) for the whole space, none of the sets $\mathcal{X}$ of the theorem is separable for the strong topology; compare
{prf:ref}`thm-operator-planes-nonseparable` for the dimension two. The number $r$ in (4) depends on $\Omega$, and the theorem does not say
that one number serves for all sets $\Omega$.

:::{prf:corollary} Exact spaces whose dual is not exact
:label: cor-exact-dual-not-exact

Let $\mathcal{X}$ be $OS_d$ or $HH_d$ with $d\geq2$. The set of the $1$-exact points $E$ of $\mathcal{X}$ whose dual operator space $E^*$ is
not $1$-exact is dense in $\mathcal{X}$ for the weak topology.
:::

:::{prf:proof}
Let $\Omega\subseteq\mathcal{X}$ be nonempty and weakly open. {prf:ref}`cor-one-exact-locus`(1), {prf:ref}`lem-distinguished-bases`, and
{prf:ref}`lem-local-joins`(3) and (4) give a $1$-exact point $F$ and numbers $\theta$ and $\lambda$ such that $J(u_\infty)\in\Omega$. By
{prf:ref}`prop-join-not-limit` the space $E=J(u_\infty)$ is $1$-exact, and the identity map from the weak to the strong topology is not
continuous at $E$. So $\operatorname{ex}(E^*)\neq1$ by {prf:ref}`thm-continuity-points-exactness`(2).
:::

% history

The questions of this page grew out of the study of exact operator spaces. In 1995 Pisier introduced the exactness constant, and he studied
the weak topology on $OS_n$ and its relation to the distance $d_{\mathrm{cb}}$ (pp. 162–163 and pp. 180–181 of {cite}`Pisier1995Exact`). He
proved that weak convergence to a space $E$ implies strong convergence if and only if $E$ and its dual are $1$-exact (Corollary 17, pp.
179–181 of {cite}`Pisier1995Exact`), and he recorded the question of Kirchberg whether $OS_n$ is separable for the strong topology (p. 161
and pp. 178–179 of {cite}`Pisier1995Exact`). Junge and Pisier answered the question for $n\geq3$ in the same year (Theorem 2.3, p. 345 of
{cite}`JungePisier1995`). Their argument is one of category: if $OS_n$ were separable, the points of continuity would be weakly dense. They
also gave a version of the theorem of Baire for maps under which the preimages of closed balls are closed (Lemma 2.7, pp. 347–348 of
{cite}`JungePisier1995`). The proof of part (2) of {prf:ref}`thm-weak-strong-continuity` follows this idea.

Goldbring and Sinclair asked for the place of the $1$-exact spaces in the Borel hierarchy. Their paper, circulated in 2015 and printed in
2017, was motivated by a question of Farah in continuous model theory, whether the exact C*-algebras are uniformly definable by a sequence
of types. They proved that the set of the $1$-exact points of $OS_n$ is a $\boldsymbol{\Pi}^0_3$ set for all $n$ (Lemma 2.5 of
{cite}`GoldbringSinclair2017`), and they deduced from the argument of Junge and Pisier that it is not weakly comeagre, and hence, as a dense
set, not a $G_\delta$ set, for $n\geq3$ (Theorem 2.1 and Corollary 2.2 of {cite}`GoldbringSinclair2017`). They noted the same for operator
systems, with $n\geq5$ for the lower bound (Remark 2.7 of {cite}`GoldbringSinclair2017`), and they asked whether the set is
$\boldsymbol{\Pi}^0_3$-complete (Question 2.6 of {cite}`GoldbringSinclair2017`).

The matrices of all constructions on this page come from the pairs of unitary matrices of {prf:ref}`lem-free-pairs`, whose existence rests
on a theorem of Haagerup and Thorbjørnsen on random matrices (Theorem B, p. 713 of {cite}`HaagerupThorbjornsen2005`). For operator systems
of dimension three, two preprints of July 2026 contain examples that are not exact: one of Scherer (Corollary 4.3 of {cite}`Scherer2026`),
and one of Harris (Theorems 3.7 and 4.2 of {cite}`Harris2026`). Exactness is meant there in the category of operator systems, and it is
equivalent to exactness as an operator space by a result of Kavruk, Paulsen, Todorov, and Tomforde (Proposition 5.5 of the arXiv version of
{cite}`KavrukPaulsenTodorovTomforde2013`).

The answer to the question of Goldbring and Sinclair, for $OS_n$ with $n\geq2$, for $HH_2$, and for $OSy_n$ with $n\geq3$, is taken from a
preprint of Lupini of 2026, which has not been refereed (Theorem 5.1 of {cite}`LupiniOperatorPlanes2026`). The same preprint contains the
results on weakly open sets, which include $HH_n$ for all $n\geq2$ (Theorem 6.2 of {cite}`LupiniOperatorPlanes2026`), and on the points of
continuity (Theorem 6.1 of {cite}`LupiniOperatorPlanes2026`), the joins with their recovery (Section 6.2, Lemmas 6.6 and 6.7 of
{cite}`LupiniOperatorPlanes2026`), and the tuning of separated blocks (Section 5.3 of {cite}`LupiniOperatorPlanes2026`).

The proofs here differ from the preprint in several places. The preprint proves its Theorem 5.1 first with planes and with operator systems
of $5\times5$ matrices, and it repeats the construction for weakly open sets. Here one construction with joins serves for both. In the proof
of {prf:ref}`prop-join-not-limit` the preprint works with doubled completely positive maps (Section 6.3 of
{cite}`LupiniOperatorPlanes2026`), and the page with triple products and with {prf:ref}`lem-system-domination`.
{prf:ref}`prop-planes-finite-sets` and {prf:ref}`cor-exact-dual-not-exact` are not stated in the preprint. They follow from its methods.

% formalisation-note

No declarations for exactness constants, for the weak and the strong topology on operator spaces, for the classes $\boldsymbol{\Pi}^0_3$ of
the Borel hierarchy, or for complete sets were found in Mathlib or in the library Tau Ceti. Some of the tools exist. Mathlib has the theorem
of Baire and meagre sets, in the files `Lemmas.lean` and `BaireMeasurable.lean` of the folder `Mathlib/Topology/Baire`, and Tau Ceti has
completely bounded maps between C*-algebras, in the file `Basic.lean` of the folder `TauCeti/Analysis/CStarAlgebra/CompletelyBounded`. The
code does not cover completely bounded maps on subspaces of C*-algebras, the joins, and the pairs of matrices that converge strongly.
