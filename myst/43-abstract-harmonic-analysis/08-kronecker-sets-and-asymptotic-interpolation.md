(sec-kronecker-sets-asymptotic-interpolation)=
# Kronecker sets and asymptotic interpolation

A Kronecker set is a compact subset of the circle group, or of another compact abelian group, on which every continuous function with values
of modulus one is a uniform limit of characters. This page connects such subsets of the circle with sequences $n_1,n_2,\dots$ of distinct
nonzero integers for which one rotation solves infinitely many approximation problems at once: for arbitrary points $y_1,y_2,\dots$ of the
circle $\mathbb{R}/\mathbb{Z}$ there is a point $t$ such that the distance from $n_it$ to $y_i$ tends to zero. For example, the sequence
$n_i=i!$ has this property. Indeed, one can choose successively points $t_1,t_2,\dots$ with $i!\,t_i=y_i$ such that the distance from $t_i$
to $t_{i+1}$ is at most $\frac1{2(i+1)!}$, and take their limit $t$. The sequence $n_i=3^i$ does not have the property, because
$n_{i+1}=3n_i$ for all $i$, and so $y_{i+1}-3y_i$ would have to tend to zero ({prf:ref}`ex-asymptotic-interpolation`).

The property holds if and only if the Sidon constants ({prf:ref}`def-sidon-set-harmonic-analysis`) of the tails $\{n_i:i\geq k\}$ tend to
one for $k\to\infty$. In this case the points $t$ for all sequences $(y_i)$ can be found in a single Kronecker set $K$, which lies in a
prescribed arc: there is a continuous map $D$ from $K$ onto the space of all sequences $(y_i)$ such that the distance from $n_it$ to the
$i$-th entry of $D(t)$ tends to zero uniformly for $t\in K$. The fibres of $D$ carry probability measures that depend continuously on the
sequence $(y_i)$, and one can arrange that the errors have, on longer and longer intervals of indices and up to orders that tend to
infinity, the same joint moments as independent random variables with uniform distributions.

This page contains, as its main results, the characterisation of the sequences of integers whose tails have Sidon constants that tend to one
({prf:ref}`thm-sidon-tails-interpolation`); the construction of a Kronecker set that contains solutions of all approximation problems
({prf:ref}`prop-kronecker-set-parametrised`); and the theorem on probability measures on the fibres for which the errors in growing windows
of indices have the same moments as independent variables ({prf:ref}`thm-kronecker-set-window-moments`).

It also contains the definition of a Kronecker set ({prf:ref}`def-kronecker-set`) and its elementary properties
({prf:ref}`prop-kronecker-sets-elementary`); the groups of relations of a sequence of integers ({prf:ref}`def-relations-of-a-sequence`), the
growth of their least normalised determinants on the tails ({prf:ref}`lem-tail-relation-lattices`), and a change of scale by weights that
tend to zero ({prf:ref}`lem-scaling-tail-lattices`); the asymptotic interpolation property with the evaluation map and the group of null
evaluations ({prf:ref}`def-asymptotic-interpolation`), with two examples ({prf:ref}`ex-asymptotic-interpolation`); the openness of the
evaluation map ({prf:ref}`lem-open-evaluation-map`); the size of the group of null evaluations ({prf:ref}`lem-null-evaluation-group`); the
lifting of continuous maps from zero-dimensional spaces through open maps ({prf:ref}`lem-lifting-through-open-maps`); continuous families of
measures on the codes of sums modulo one ({prf:ref}`lem-sum-code-laws`); a bound for polynomials and exponentials on an interval
({prf:ref}`lem-polynomials-exponentials-interval`); and measures on sequences of coin tosses with prescribed means
({prf:ref}`lem-measures-with-prescribed-means`).

**Conventions.** Let $\mathbb{N}=\{1,2,3,\dots\}$, let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and let $\mathbb{S}$ be the group of the complex
numbers of modulus one. For $t=x+\mathbb{Z}$ in $\mathbb{T}$ let $e(t)=\cos(2\pi x)+\sqrt{-1}\,\sin(2\pi x)$, and let
$\|t\|=\min_{k\in\mathbb{Z}}|x-k|\in[0,\frac12]$ be the distance from $t$ to $0$. The metric $(s,t)\mapsto\|s-t\|$ induces the topology of
$\mathbb{T}$ and is invariant under translations, and $\|nt\|\le|n|\,\|t\|$ for $n\in\mathbb{Z}$. For a real number $x$ we also write $x$
for the class $x+\mathbb{Z}$ if it is added to an element of $\mathbb{T}$, and $e(x)$ for $e(x+\mathbb{Z})$. The space
$\mathbb{T}^{\mathbb{N}}$ of all sequences in $\mathbb{T}$ carries the product topology; it is a compact metrizable group. The absolute
value $|x|$ of a vector $x\in\mathbb{R}^m$ is its Euclidean norm, and $|x|_\infty=\max_i|x_i|$. The *Cantor space* is
$\mathcal{C}=\{0,1\}^{\mathbb{N}}$ with the product topology, and for $c\in\mathcal{C}$ let

$$
\operatorname{bin}(c)=\sum_{m=1}^\infty c_m2^{-m}\in[0,1].
$$

The map $\operatorname{bin}\colon\mathcal{C}\to[0,1]$ is continuous and surjective ({prf:ref}`lem-binary-expansions`). For a compact
metrizable space $X$, a family $(\mu_\beta)$ of Borel probability measures on $X$ that is indexed by the points $\beta$ of a topological
space is *weakly continuous* if $\beta\mapsto\mu_\beta$ is continuous for the weak topology of {prf:ref}`def-weak-topology-on-measures`. By
{prf:ref}`prop-weak-topology-on-measures`(2) this means that $\beta\mapsto\int f\,d\mu_\beta$ is continuous for every continuous function
$f\colon X\to\mathbb{R}$. The Sidon constant $C$ and the real-part constant $c$ are those of {prf:ref}`def-sidon-set-harmonic-analysis`, for
sets of integers that are considered as characters $t\mapsto e(nt)$ of $\mathbb{T}$. A sequence is *null* if it converges to zero.

One implication of {prf:ref}`thm-sidon-tails-interpolation` rests on a covering theorem that is stated in ModernMath without proof
({prf:ref}`thm-lattice-covering-energy`). This is said there. All other results of the page are proved completely and do not depend on it.

(sec-kronecker-sets)=
## Kronecker sets

:::{prf:definition} Kronecker set
:label: def-kronecker-set

Let $G$ be a compact Hausdorff abelian group with the group $\widehat G$ of its characters $\chi\colon G\to\mathbb{S}$. A compact set
$K\subseteq G$ is a *Kronecker set* if for every continuous function $g\colon K\to\mathbb{S}$ and every $\varepsilon>0$ there is a character
$\chi\in\widehat G$ with $|g(x)-\chi(x)|\le\varepsilon$ for all $x\in K$.

Let $G=\mathbb{T}$. The characters are the functions $t\mapsto e(Nt)$ with $N\in\mathbb{Z}$ ({prf:ref}`ex-characters-of-tori`). The map
$e\colon\mathbb{T}\to\mathbb{S}$ is a homeomorphism, and

$$
4\|u-v\|\le|e(u)-e(v)|=2\sin(\pi\|u-v\|)\le2\pi\|u-v\|\qquad(u,v\in\mathbb{T}).
$$ (eq-chord-and-arc)

So a compact set $K\subseteq\mathbb{T}$ is a Kronecker set if and only if for every continuous map $g\colon K\to\mathbb{T}$ and every
$\varepsilon>0$ there is an integer $N$ with $\|g(t)-Nt\|\le\varepsilon$ for all $t\in K$.
:::

:::{prf:proposition} Elementary properties of Kronecker sets
:label: prop-kronecker-sets-elementary

Let $G$ be a compact Hausdorff abelian group, and let $K\subseteq G$ be a Kronecker set.

1. The points of $K$ satisfy no integral relation: if $x_1,\dots,x_d$ are distinct points of $K$ and $b_1,\dots,b_d$ are integers with
   $b_1x_1+\dots+b_dx_d=0$, then $b_1=\dots=b_d=0$. In particular, no point of $K$ has finite order.
1. If $K\neq\varnothing$, then $K$ is a Helson set with the Helson constant $\alpha(K)=1$.
1. If $G$ is infinite, then $K$ has Haar measure zero and contains no nonempty open subset of $G$. So a Kronecker set in $\mathbb{T}$
   contains no arc of positive length.
1. A finite set $\{x_1,\dots,x_d\}\subseteq\mathbb{T}$ of $d\geq1$ points is a Kronecker set if and only if the only integers
   $b_1,\dots,b_d$ with $b_1x_1+\dots+b_dx_d=0$ are $b_1=\dots=b_d=0$.
:::

:::{prf:proof}
(1) Let $u_1,\dots,u_d\in\mathbb{S}$, and let $\theta_l$ be real numbers with $e(\theta_l)=u_l$. The compact Hausdorff space $K$ is normal
({prf:ref}`thm-compact-normal`), and by Urysohn's lemma ({prf:ref}`thm-urysohn-lemma`) there are continuous functions $f_l\colon K\to[0,1]$
with $f_l(x_l)=1$ and $f_l(x_m)=0$ for $m\neq l$. The function $g(x)=e(\sum_l\theta_lf_l(x))$ is continuous with values in $\mathbb{S}$, and
$g(x_l)=u_l$. So there are characters $\chi_1,\chi_2,\dots$ with $\chi_j(x_l)\to u_l$ for $j\to\infty$ and all $l$. From
$\prod_l\chi_j(x_l)^{b_l}=\chi_j(\sum_lb_lx_l)=1$ we obtain $\prod_lu_l^{b_l}=1$. This holds for all $u_1,\dots,u_d\in\mathbb{S}$, and so
every $b_l$ is $0$.

(2) Let $\mu$ be a regular complex Borel measure on $G$ that is carried by $K$, let $\nu$ be its restriction to $K$
({prf:ref}`lem-operations-on-close-transforms`(2)), and let $s(\mu)=\sup_{\chi\in\widehat G}|\widehat\mu(\chi)|$. Since
$\widehat\mu(\overline\chi)=\int\chi\,d\mu$, we have $|\int_K\chi\,d\nu|\le s(\mu)$ for every $\chi\in\widehat G$. A continuous function
$g\colon K\to\mathbb{S}$ is a uniform limit of characters on $K$, and so $|\int_Kg\,d\nu|\le s(\mu)$. The functions $g$ of this kind are the
unitary elements of the C*-algebra $C(K)$ ({prf:ref}`ex-cstar-algebras`(3)), and by the Russo–Dye theorem ({prf:ref}`thm-russo-dye`) their
closed convex hull is the unit ball of $C(K)$. So $|\int_Kf\,d\nu|\le s(\mu)$ for every $f\in C(K)$ with $\|f\|_K\le1$, and
$\|\mu\|=\|\nu\|\le s(\mu)$ by the Riesz representation theorem ({prf:ref}`thm-riesz-representation`). By
{prf:ref}`prop-helson-set-dual-criterion`(2) the set $K$ is a Helson set with $\alpha(K)\le1$. Finally $\alpha(K)\geq1$ by
{prf:ref}`prop-helson-sets-elementary`(1).

(3) We may assume that $K$ is not empty. By (2) it is a Helson set, and {prf:ref}`prop-helson-sets-haar-null` applies. An arc of positive
length in $\mathbb{T}$ contains a nonempty open set.

(4) One direction is (1). For the other direction let $g\colon\{x_1,\dots,x_d\}\to\mathbb{T}$ be a map and $\varepsilon>0$. By
{prf:ref}`prop-kronecker-approximation-tuples` there is an integer $N$ with $\|Nx_l-g(x_l)\|<\varepsilon$ for $l=1,\dots,d$.
:::

(sec-relations-on-tails)=
## Relations on the tails of a sequence

:::{prf:definition} Groups of finitely supported relations
:label: def-relations-of-a-sequence

Let $\mathbb{Z}^{(\mathbb{N})}$ be the group of the sequences $b=(b_i)_{i\geq1}$ of integers with $b_i\neq0$ for only finitely many $i$. The
*support* of $b$ is $\{i:b_i\neq0\}$, and $|b|=(\sum_ib_i^2)^{1/2}$. For $m\geq1$ we identify the sequences with a support in
$\{1,\dots,m\}$ with the elements of $\mathbb{Z}^m$. A finitely generated subgroup $N$ of $\mathbb{Z}^{(\mathbb{N})}$ is contained in
$\mathbb{Z}^m$ for all large $m$. So it is a lattice, and its rank and its determinant $\det N$ do not depend on $m$. For a subgroup $M$ of
$\mathbb{Z}^{(\mathbb{N})}$ let

$$
R(M)=\inf_N\,(\det N)^{1/\operatorname{rank}N},
$$

where $N$ ranges over the finitely generated subgroups of $M$ with $N\neq\{0\}$, and $R(\{0\})=\infty$. If $M$ is finitely generated, then
all its subgroups are, and $R(M)$ is the number of {prf:ref}`def-least-normalised-determinant`. Since $\det N\geq1$
({prf:ref}`prop-determinant-of-a-subgroup`(4)), we have $R(M)\geq1$, and $M'\le M$ implies $R(M')\geq R(M)$. For $k\geq1$ let

$$
M_k=\{b\in M:b_i=0\text{ for all }i<k\} .
$$

The *group of relations* of a sequence $(n_i)_{i\geq1}$ of integers is $M=\{b\in\mathbb{Z}^{(\mathbb{N})}:\sum_ib_in_i=0\}$, and the group
of its *balanced relations* is $M^+=\{b\in M:\sum_ib_i=0\}$.

Let the integers $n_i$ be distinct. A sequence $b\in\mathbb{Z}^{(\mathbb{N})}$ with a support in $\{k,\dots,m\}$ belongs to $M$ or to $M^+$
if and only if the element of $\mathbb{Z}^F$ with $F=\{n_k,\dots,n_m\}$ that has the coordinate $b_i$ at $n_i$ belongs to $L(F)$ or to
$L^+(F)$. Since every nonempty finite subset of $\{n_i:i\geq k\}$ is contained in such a set $F$, the number $R(M_k)$ is the infimum of the
numbers $R(L(F))$, and $R(M^+_k)$ is the infimum of the numbers $R(L^+(F))$, for the nonempty finite sets $F\subseteq\{n_i:i\geq k\}$.
:::

:::{prf:lemma} Relations on the tails
:label: lem-tail-relation-lattices

Let $(n_i)_{i\geq1}$ be a sequence of distinct integers with the group of relations $M$ and the group of balanced relations $M^+$, and let
$E_k=\{n_i:i\geq k\}$. If $C(E_k)\to1$ for $k\to\infty$, then $R(M^+_k)\to\infty$ and $R(M_k)\to\infty$ for $k\to\infty$.
:::

:::{prf:proof}
Let $\eta_k=\eta(E_k)=1-1/C(E_k)$. For a nonempty finite set $F\subseteq E_k$ we have $\eta(F)\le\eta_k$ ({prf:ref}`def-sidon-deficits`). If
$\eta(F)=0$, then $L^+(F)=\{0\}$ and $R(L^+(F))=\infty$ by {prf:ref}`prop-sidon-relation-determinant`(1). If $\eta(F)>0$, then
{prf:ref}`prop-sidon-relation-determinant`(2) with $\delta=\sqrt{\eta(F)/8}$ and $a=(2\pi\mathrm{e})^{-1/2}$ gives

$$
R(L^+(F))\geq\Big(\frac{8a^2}{\eta(F)}\Big)^{1/4}\geq\Big(\frac{8a^2}{\eta_k}\Big)^{1/4} .
$$

Since $\eta_k\to0$, the infimum $R(M^+_k)$ of these numbers tends to infinity.

Let $B\geq1$, and choose $k$ with $R(M^+_k)>\sqrt2\,B^3$. We show first that for every nonempty finite set $F\subseteq E_k$ with $R(L(F))<B$
there is $b\in L(F)$ with $b\neq0$ and $|b|<B$. By {prf:ref}`lem-minimal-normalised-determinant`(1) and (5) there is a subgroup $G\neq\{0\}$
of $L(F)$, of rank $r\geq1$ and with $s$ active coordinates, such that

$$
\det G<B^r\qquad\text{and}\qquad s\le B^2r .
$$

By {prf:ref}`lem-balanced-subgroups-of-relations` there is a subgroup $H$ of $G\cap L^+(F)$ of rank $r-1$ with $\det H\le\sqrt s\,\det
G<\sqrt r\,B^{r+1}$. If $r\geq2$, then

$$
R(L^+(F))\le(\det H)^{1/(r-1)}\le r^{1/(2(r-1))}B^{(r+1)/(r-1)}\le\sqrt2\,B^3,
$$

because $r\le2^{r-1}$ and $\frac{r+1}{r-1}\le3$. This contradicts the choice of $k$. So $r=1$, and $G$ is generated by an element $b\neq0$
with $|b|=\det G<B$.

Suppose that there are two disjoint nonempty finite sets $F,F'\subseteq E_k$ with $R(L(F))<B$ and $R(L(F'))<B$. Let $b\in L(F)$ and $b'\in
L(F')$ be nonzero with $|b|<B$ and $|b'|<B$. Regarded as elements of $L(F\cup F')$ they are orthogonal, and so they generate a group $G$ of
rank $2$ with $\det G=|b|\,|b'|<B^2$. An integral vector $b$ has at most $|b|^2$ nonzero coordinates, so that $G$ has fewer than $2B^2$
active coordinates. By {prf:ref}`lem-balanced-subgroups-of-relations` there is a subgroup $H$ of $L^+(F\cup F')$ of rank one with $\det
H<\sqrt2\,B\cdot B^2=\sqrt2\,B^3$, which contradicts the choice of $k$ again.

If $R(L(F))\geq B$ for every nonempty finite set $F\subseteq E_k$, then $R(M_k)\geq B$. Otherwise there is such a set $F_0$ with
$R(L(F_0))<B$, and we choose $k'\geq k$ such that $E_{k'}\cap F_0=\varnothing$. Every nonempty finite set $F\subseteq E_{k'}$ is disjoint
from $F_0$, and so $R(L(F))\geq B$. Hence $R(M_{k'})\geq B$. As $R(M_k)$ increases with $k$ and $B\geq1$ was arbitrary, $R(M_k)\to\infty$.
:::

:::{prf:lemma} Weights that tend to zero
:label: lem-scaling-tail-lattices

Let $B\geq1$ be a real number, and let $M$ be a subgroup of $\mathbb{Z}^{(\mathbb{N})}$ with $R(M)\geq B$ and $R(M_k)\to\infty$ for
$k\to\infty$. There are real numbers $w_i$ with $0<w_i\le1$ and $w_i\to0$ such that the linear map $W\colon(x_i)_i\mapsto(w_ix_i)_i$
satisfies

$$
\det(WN)\geq B^{\operatorname{rank}N}
$$

for every finitely generated subgroup $N$ of $M$.
:::

:::{prf:proof}
All groups $N$ in this proof are finitely generated subgroups of $M$. We regard $N$ and $WN$ as lattices in $\mathbb{R}^m$ for a large $m$.
The map $W$ is injective, and so $WN$ has the same rank as $N$.

*Step 1.* Let $0<s\le1$, and let $W$ be the map for weights $w_i\in[s,1]$ such that $\det(WN)\geq B^{\operatorname{rank}N}$ for all $N$. We
claim that there is an integer $h'$ such that every $N$ with $\det(WN)\le(2B)^{\operatorname{rank}N}$ consists of sequences with a support
in $\{1,\dots,h'\}$.

Choose $h\geq0$ with $R(M_{h+1})\geq4B/s$. Let $N\neq\{0\}$ have the rank $r$, and let $\det(WN)\le(2B)^r$. Let $P$ be the projection of
$\mathbb{R}^m$ onto the first $h$ coordinates, which replaces the other coordinates by zero, let $K=N\cap\ker P=N\cap M_{h+1}$, and let
$j\le h$ be the rank of $PN$. Then $K$ has the rank $r-j$ by {prf:ref}`lem-determinant-kernel-image`(2). The maps $P$ and $W$ commute. So
$WN\cap\ker P=WK$ and $P(WN)=W(PN)$, and {prf:ref}`lem-determinant-kernel-image`(3) with the constant $1$, together with
{prf:ref}`prop-determinant-of-a-subgroup`(3) and (4), gives

$$
\begin{aligned}
(2B)^r&\geq\det(WN)\geq\det(WK)\det(W(PN))\geq s^{r-j}\det K\cdot s^j\det(PN)\\
&\geq s^{r-j}\Big(\frac{4B}s\Big)^{r-j}s^j=(4B)^{r-j}s^j .
\end{aligned}
$$

Hence $2^r\le(4B/s)^j\le(4B/s)^h$, and so $r\le r_0$ with $r_0=\max(1,h\log_2(4B/s))$. Also $\det N\le s^{-r}\det(WN)\le(2B/s)^{r_0}$. The
successive minima $\lambda_1\le\dots\le\lambda_r$ of $N$ are at least $1$, because $N$ consists of integral vectors. So Minkowski's second
theorem ({prf:ref}`thm-minkowski-second-theorem-euclidean`) shows that $N$ contains $r$ linearly independent elements whose norms are at
most

$$
\lambda_r\le\lambda_1\cdots\lambda_r\le r^{r/2}\det N\le r_0^{r_0/2}\Big(\frac{2B}s\Big)^{r_0}=:U .
$$

The number $U$ does not depend on $N$. The set $S=\{b\in M:|b|\le U\}$ is finite. To see this, choose $p$ with $R(M_{p+1})>2U$. If two
elements $b\neq b'$ of $S$ have the same first $p$ coordinates, then $b-b'$ is a nonzero element of $M_{p+1}$, and
$R(M_{p+1})\le|b-b'|\le2U$, a contradiction. So the elements of $S$ are determined by their first $p$ coordinates, which are integers of
absolute value at most $U$. Let $h'$ be an integer such that the supports of all elements of $S$ are contained in $\{1,\dots,h'\}$. Every
element of $N$ is a real linear combination of elements of $N\cap S$, and so its support is contained in $\{1,\dots,h'\}$.

*Step 2.* We define weights $w^{(l)}=(w^{(l)}_i)_i$ with values in $[2^{-l},1]$, with the maps $W^{(l)}$, for $l\geq0$, and integers
$0=h_0<h_1<h_2<\cdots$ with $h_l\geq l$, such that $\det(W^{(l)}N)\geq B^{\operatorname{rank}N}$ for all $N$. Let $w^{(0)}_i=1$ for all $i$;
the condition holds because $R(M)\geq B$. If $w^{(l)}$ is defined, let $h_{l+1}$ be an integer with the property of $h'$ in Step 1 for
$w^{(l)}$ and $s=2^{-l}$, which we choose so large that $h_{l+1}>h_l$ and $h_{l+1}\geq l+1$. Let $w^{(l+1)}_i=w^{(l)}_i$ for $i\le h_{l+1}$
and $w^{(l+1)}_i=\frac12w^{(l)}_i$ for $i>h_{l+1}$. Let $N\neq\{0\}$ have the rank $r$. If $\det(W^{(l)}N)\le(2B)^r$, then the supports of
the elements of $N$ lie in $\{1,\dots,h_{l+1}\}$, so that $W^{(l+1)}N=W^{(l)}N$, and the condition for $W^{(l+1)}N$ holds. Otherwise we use
that $|W^{(l+1)}x|\geq\frac12|W^{(l)}x|$ for all $x$, and obtain $\det(W^{(l+1)}N)\geq2^{-r}\det(W^{(l)}N)>B^r$ from
{prf:ref}`prop-determinant-of-a-subgroup`(3).

*Step 3.* If $l\geq i$, then $i\le h_{l+1}$ and $w^{(l+1)}_i=w^{(l)}_i$. So the sequence $(w^{(l)}_i)_l$ is constant for $l\geq i$. Let
$w_i$ be its last value. Then $0<w_i\le1$. If $i>h_l$, then the weight at $i$ was halved in the first $l$ steps, and so $w_i\le2^{-l}$.
Hence $w_i\to0$. Let $N$ be given, and let $m$ be so large that $N\subseteq\mathbb{Z}^m$. Then $WN=W^{(m)}N$, and $\det(WN)\geq
B^{\operatorname{rank}N}$.
:::

(sec-null-evaluations)=
## The evaluation map and null evaluations

:::{prf:definition} Asymptotic interpolation property
:label: def-asymptotic-interpolation

Let $(n_i)_{i\geq1}$ be a sequence of distinct nonzero integers.

1. The sequence has the *asymptotic interpolation property* if for every sequence $y=(y_i)_{i\geq1}$ in $\mathbb{T}$ there is a point
   $t\in\mathbb{T}$ with $\|n_it-y_i\|\to0$ for $i\to\infty$.
1. Let $c_0(\mathbb{T})$ be the group of all null sequences $x=(x_i)_{i\geq1}$ in $\mathbb{T}$, with the metric
   $(x,x')\mapsto\sup_i\|x_i-x'_i\|$. The *evaluation map* of the sequence $(n_i)$ is

   $$
     \Phi\colon\mathbb{T}\times c_0(\mathbb{T})\to\mathbb{T}^{\mathbb{N}},\qquad\Phi(t,x)=(n_it-x_i)_{i\geq1} .
   $$
1. The *group of null evaluations* of the sequence is

   $$
     H=\{h\in\mathbb{T}:\|n_ih\|\to0\text{ for }i\to\infty\},
   $$

   and for $h,h'\in H$ let

   $$
     d(h,h')=\max\Big(\|h-h'\|,\ \sup_{i\geq1}\|n_i(h-h')\|\Big).
   $$

The function $d$ is a metric on $H$, and $d(h+g,h'+g)=d(h,h')$ for all $g,h,h'\in H$. If a sequence has the asymptotic interpolation
property, then so has every sequence that is obtained from it by a permutation of the indices.
:::

:::{prf:example} Fast growth and powers
:label: ex-asymptotic-interpolation

1. Let $(n_i)$ be a sequence of distinct nonzero integers with $|n_{i+1}/n_i|\to\infty$, for instance $n_i=i!$. Then $(n_i)$ has the
   asymptotic interpolation property.
1. Let $A$ be an integer with $|A|\geq2$. The sequence $n_i=A^i$ does not have the asymptotic interpolation property. All its tails have the
   same Sidon constant, and this constant is larger than $1$.

For (1) let $q_i=\inf_{k\geq i}|n_{k+1}/n_k|$. Then $q_i\to\infty$, and we choose $i_0$ with $q_{i_0}\geq2$. Let
$y_1,y_2,\ldots\in\mathbb{T}$, and let $t_{i_0}$ be a point with $n_{i_0}t_{i_0}=y_{i_0}$. The solutions $t$ of $n_{i+1}t=y_{i+1}$ are
$|n_{i+1}|$ points of $\mathbb{T}$ with equal distances between neighbours. So we can choose successively $t_{i+1}$ for $i\geq i_0$ with
$n_{i+1}t_{i+1}=y_{i+1}$ and $\|t_{i+1}-t_i\|\le\frac1{2|n_{i+1}|}$. The points $t_i$ form a Cauchy sequence, because
$|n_k|\geq2^{k-i_0}|n_{i_0}|$ for $k\geq i_0$. Let $t$ be their limit. For $i\geq i_0$ we have

$$
\|n_it-y_i\|=\|n_i(t-t_i)\|\le\sum_{k>i}\frac{|n_i|}{2|n_k|}\le\frac12\sum_{m\geq1}q_i^{-m}=\frac1{2(q_i-1)}\to0 .
$$

For (2) let $y_i=0$ for odd $i$ and $y_i=\frac12$ for even $i$. If there were $t$ with $\|A^it-y_i\|\to0$, then

$$
\|y_{i+1}-Ay_i\|\le\|y_{i+1}-A^{i+1}t\|+|A|\,\|A^it-y_i\|\to0 .
$$

But for odd $i$ the left side is $\frac12$. The tail $\{A^i:i\geq k\}$ is the set of the products $A^{k-1}n$ with $n$ in $\{A^i:i\geq1\}$,
and so both sets have the same Sidon constant ({prf:ref}`prop-sidon-constant-elementary`(4)). It is larger than $1$ by
{prf:ref}`cor-sets-with-constant-one`(1) and {prf:ref}`prop-sidon-constant-elementary`(2), because the set has more than two elements.
:::

:::{prf:lemma} The evaluation map
:label: lem-open-evaluation-map

Let $(n_i)_{i\geq1}$ be a sequence of distinct nonzero integers.

1. The groups $c_0(\mathbb{T})$, $\mathbb{T}\times c_0(\mathbb{T})$, and $\mathbb{T}^{\mathbb{N}}$ are Polish groups, and the metric of
   $c_0(\mathbb{T})$ is complete. The evaluation map $\Phi$ is a continuous homomorphism.
1. The map $\Phi$ is surjective if and only if $(n_i)$ has the asymptotic interpolation property. In this case $\Phi$ is an open map.
1. If $C\subseteq c_0(\mathbb{T})$ is compact and not empty, then $\sup_{x\in C}\|x_i\|\to0$ for $i\to\infty$.
:::

:::{prf:proof}
(1) The metric of $c_0(\mathbb{T})$ is invariant under translations and under $x\mapsto-x$, and so the group operations are continuous. Let
$(x^{(j)})_j$ be a Cauchy sequence. It converges in every coordinate, uniformly in the coordinates, to a sequence
$x\in\mathbb{T}^{\mathbb{N}}$. For $\varepsilon>0$ there is $j$ with $\|x_i-x^{(j)}_i\|\le\varepsilon$ for all $i$, and so
$\|x_i\|\le2\varepsilon$ for all large $i$. Hence $x\in c_0(\mathbb{T})$, and the metric is complete. The sequences with finitely many
nonzero entries, all of which are classes of rational numbers, form a countable dense set. So $c_0(\mathbb{T})$ is a Polish group. The
circle group is Polish ({prf:ref}`ex-polish-groups`), and products of sequences of Polish groups are Polish
({prf:ref}`prop-polish-operations`(3)). Every component $(t,x)\mapsto n_it-x_i$ of $\Phi$ is a continuous homomorphism, and so is $\Phi$.

(2) For $y\in\mathbb{T}^{\mathbb{N}}$ and $t\in\mathbb{T}$ the only sequence $x$ with $(n_it-x_i)_i=y$ is $x=(n_it-y_i)_i$, and it belongs
to $c_0(\mathbb{T})$ if and only if $\|n_it-y_i\|\to0$. This proves the first claim. A continuous surjective homomorphism of Polish groups
is open ({prf:ref}`cor-open-mapping`).

(3) Let $\varepsilon>0$. There are $x^{(1)},\dots,x^{(p)}\in C$ such that every $x\in C$ has a distance of less than $\varepsilon$ from one
of them. For all large $i$ we have $\|x^{(l)}_i\|\le\varepsilon$ for $l=1,\dots,p$, and so $\sup_{x\in C}\|x_i\|\le2\varepsilon$.
:::

:::{prf:lemma} The group of null evaluations
:label: lem-null-evaluation-group

Let $(n_i)_{i\geq1}$ be a sequence of distinct nonzero integers with the evaluation map $\Phi$ and the group of null evaluations $H$. For
the items (2), (3), and (4) suppose in addition that $(n_i)$ has the asymptotic interpolation property.

1. With the metric $d$ the group $H$ is a Polish group, and $d$ is complete. If $C\subseteq H$ is not empty and compact for $d$, then
   $\sup_{h\in C}\|n_ih\|\to0$ for $i\to\infty$.
1. Every neighbourhood of $0$ in $H$ for the metric $d$ is uncountable, and $H$ is dense in $\mathbb{T}$.
1. If $J\subseteq\mathbb{T}$ is open and not empty, then $\Phi(J\times c_0(\mathbb{T}))=\mathbb{T}^{\mathbb{N}}$.
1. For every neighbourhood $V$ of $0$ in $H$ for $d$ and every $\varepsilon>0$ there are a finite set $Q\subseteq V$ and an integer $N\geq1$
   such that for every $u\in\mathbb{T}$ there is $h\in Q$ with $\|Nh-u\|<\varepsilon$.
:::

:::{prf:proof}
Let $X=\mathbb{T}\times c_0(\mathbb{T})$ with the maximum of the two metrics. By {prf:ref}`lem-open-evaluation-map`(1) this is a separable
metric space that is complete.

(1) The map $\gamma\colon h\mapsto(h,(n_ih)_i)$ is an isometry of $H$ onto the closed subgroup $\ker\Phi$ of $X$. So $H$ is a complete
separable metric space ({prf:ref}`prop-polish-operations`(2)), and its group operations are continuous because $d$ is invariant under
translations and under $h\mapsto-h$. If $C$ is compact, then so is its image under $h\mapsto(n_ih)_i$ in $c_0(\mathbb{T})$, and
{prf:ref}`lem-open-evaluation-map`(3) applies.

(2) We show first that $\{0\}$ is not open in $H$. Suppose that there is $\rho>0$ such that $h=0$ is the only element of $H$ with
$d(h,0)<\rho$. Let $U$ be the set of the points of $X$ whose distance from $0$ is less than $\frac\rho2$. The map $\Phi$ is injective on
$U$: if $v,v'\in U$ and $\Phi(v)=\Phi(v')$, then $v-v'=\gamma(h)$ with $h\in H$, and $d(h,0)$ is the distance from $v-v'$ to $0$, which is
less than $\rho$, so that $h=0$. By {prf:ref}`lem-open-evaluation-map`(2) the map $\Phi$ is continuous and open. Hence it maps $U$
homeomorphically onto an open subset of the compact metrizable space $\mathbb{T}^{\mathbb{N}}$. In this space $\Phi(0)$ has a compact
neighbourhood that is contained in $\Phi(U)$, and its preimage in $U$ is a compact neighbourhood of $0$ in $X$. So for some
$\varepsilon\in(0,\frac12)$ it contains all points $(0,\varepsilon e_j)$ with $j\geq1$, where $\varepsilon e_j$ is the sequence with the
entry $\varepsilon$ at the index $j$ and zeros elsewhere. The distance between two different points of this kind is $\varepsilon$, and so
they have no convergent subsequence. This contradicts the compactness.

So $H$ is not discrete, and no point of $H$ is open. The Polish group $H$ is a Baire space ({prf:ref}`prop-baire-groups`), and so it is not
the union of countably many closed sets without interior points, such as the sets with one element. So $H$ is uncountable. Let $V$ be a
neighbourhood of $0$, and let $\rho>0$ be such that $V$ contains the ball $V'=\{h\in H:d(h,0)<\rho\}$. By
{prf:ref}`thm-separable-metric-spaces` there is a countable set $S\subseteq H$ such that the translates $h+V'$ with $h\in S$ cover $H$. So
$V'$ is uncountable, and so is $V$. As an infinite subgroup of $\mathbb{T}$ the group $H$ is dense in $\mathbb{T}$
({prf:ref}`thm-circle-dense-subgroups`(1)).

(3) Let $y\in\mathbb{T}^{\mathbb{N}}$. By {prf:ref}`lem-open-evaluation-map`(2) there is $(t,x)\in X$ with $\Phi(t,x)=y$. Since $H$ is
dense, there is $h\in H$ with $t+h\in J$. Then $x'=(x_i+n_ih)_i$ belongs to $c_0(\mathbb{T})$, and $\Phi(t+h,x')=y$.

(4) Let $p\geq1$ be an integer with $\frac1p<\varepsilon$. We choose successively $h_1,\dots,h_p\in V$ such that for $l=1,\dots,p$ no
equation $bh_l=b_1h_1+\dots+b_{l-1}h_{l-1}$ with integers $b\neq0$ and $b_1,\dots,b_{l-1}$ holds. This is possible: there are countably many
equations of this kind, each has at most $|b|$ solutions $h_l\in\mathbb{T}$ ({prf:ref}`prop-circle-torsion`(2)), and $V$ is uncountable by
(2). If $b_1h_1+\dots+b_ph_p=0$ with integers that are not all zero, then the last index $l$ with $b_l\neq0$ gives an equation that was
excluded. So the points $h_1,\dots,h_p$ satisfy no integral relation, and by {prf:ref}`prop-kronecker-approximation-tuples` there is an
integer $N\geq1$ with $\|Nh_l-\frac lp\|<\frac1{2p}$ for $l=1,\dots,p$. Let $Q=\{h_1,\dots,h_p\}$. For $u\in\mathbb{T}$ there is $l$ with
$\|u-\frac lp\|\le\frac1{2p}$, and then $\|Nh_l-u\|<\frac1p<\varepsilon$.
:::

(sec-kronecker-set-construction)=
## A Kronecker set that contains solutions of all problems

:::{prf:lemma} Lifting through open maps
:label: lem-lifting-through-open-maps

Let $X$ be a complete metric space, let $Y$ be a Hausdorff space, let $\Phi\colon X\to Y$ be a continuous open map, and let $V\subseteq X$
be an open set. Let $Z$ be a compact zero-dimensional space, and let $y\colon Z\to Y$ be a continuous map with $y(Z)\subseteq\Phi(V)$. Then
there is a continuous map $\ell\colon Z\to V$ with $\Phi\circ\ell=y$.
:::

:::{prf:proof}
We construct for $m=1,2,\dots$ a partition $\mathcal{Z}_m$ of $Z$ into finitely many nonempty clopen sets, and for every $C\in\mathcal{Z}_m$
an open set $U_C\subseteq X$ of diameter at most $2^{-m}$ with

$$
y(C)\subseteq\Phi(U_C) .
$$

Each $\mathcal{Z}_{m+1}$ refines $\mathcal{Z}_m$. For $C\in\mathcal{Z}_1$ the closure of $U_C$ is contained in $V$, and if
$C'\in\mathcal{Z}_{m+1}$ is contained in $C\in\mathcal{Z}_m$, then the closure of $U_{C'}$ is contained in $U_C$.

For every $v\in V$ let $U_v$ be an open ball with the centre $v$ and a diameter of at most $\frac12$ whose closure is contained in $V$. The
sets $\Phi(U_v)$ are open and cover $\Phi(V)$. So the sets $y^{-1}(\Phi(U_v))$ form an open cover of $Z$, and by
{prf:ref}`thm-clopen-partitions`(3) there is a finite partition $\mathcal{Z}_1$ into nonempty clopen sets such that each $C\in\mathcal{Z}_1$
is contained in one of the sets $y^{-1}(\Phi(U_v))$; we put $U_C=U_v$. If $\mathcal{Z}_m$ is defined, we apply the same argument to every
$C\in\mathcal{Z}_m$, which is a compact zero-dimensional space, with the restriction of $y$ to $C$, the open set $U_C$ in the place of $V$,
and the diameter $2^{-m-1}$.

For $z\in Z$ let $C_m(z)$ be the element of $\mathcal{Z}_m$ that contains $z$. The closures of the sets $U_{C_m(z)}$ decrease with $m$, are
nonempty, and have diameters that tend to zero. Since $X$ is complete, their intersection consists of one point $\ell(z)$, and $\ell(z)\in
V$. If $z'\in C_m(z)$, then $\ell(z)$ and $\ell(z')$ belong to the closure of $U_{C_m(z)}$, and their distance is at most $2^{-m}$. So
$\ell$ is continuous. For every $m$ there is a point $x_m\in U_{C_m(z)}$ with $\Phi(x_m)=y(z)$. The sequence $(x_m)$ converges to $\ell(z)$,
and so $\Phi(\ell(z))=\lim_m\Phi(x_m)=y(z)$.
:::

:::{prf:proposition} Kronecker sets with prescribed evaluations
:label: prop-kronecker-set-parametrised

Let $(n_i)_{i\geq1}$ be a sequence of distinct nonzero integers with the asymptotic interpolation property, and let $J\subseteq\mathbb{T}$
be a nonempty open set. Let $Z$ be a nonempty compact metrizable zero-dimensional space, and let $y=(y_i)_i\colon
Z\to\mathbb{T}^{\mathbb{N}}$ be a continuous map. Then there are an injective continuous map $t\colon Z\to J$ and a null sequence of real
numbers $\rho_i>0$ such that $t(Z)$ is a Kronecker set and

$$
\|n_it(z)-y_i(z)\|\le\rho_i\qquad\text{for all }z\in Z\text{ and }i\geq1 .
$$

The map $t$ is a homeomorphism of $Z$ onto $t(Z)$. If $Z$ has no isolated points, then $t(Z)$ is a perfect set.
:::

:::{prf:proof}
*Step 1: a first approximation.* Let $\delta>0$ and $t_*\in J$ be such that $J$ contains all points whose distance from $t_*$ is less than
$2\delta$, and let $J'$ be the set of the points whose distance from $t_*$ is less than $\delta$. Then $s+s'\in J$ for all $s\in J'$ and
$s'\in\mathbb{T}$ with $\|s'\|\le\delta$. By {prf:ref}`lem-null-evaluation-group`(3) we have $\Phi(J'\times
c_0(\mathbb{T}))=\mathbb{T}^{\mathbb{N}}$. The space $\mathbb{T}\times c_0(\mathbb{T})$ is complete and $\Phi$ is a continuous open map
({prf:ref}`lem-open-evaluation-map`). So {prf:ref}`lem-lifting-through-open-maps` gives a continuous map $z\mapsto(t_0(z),x(z))$ from $Z$ to
$J'\times c_0(\mathbb{T})$ with $n_it_0(z)-x_i(z)=y_i(z)$ for all $i$ and $z$. The image $x(Z)$ is compact, and therefore
$\rho'_i=\sup_{z\in Z}\|x_i(z)\|$ tends to zero ({prf:ref}`lem-open-evaluation-map`(3)). Thus

$$
\|n_it_0(z)-y_i(z)\|\le\rho'_i\qquad(z\in Z,\ i\geq1).
$$ (eq-first-approximation)

*Step 2: a list of functions.* The space $Z$ has a countable base, and every clopen subset of $Z$ is compact and therefore a finite union of
sets of this base. So $Z$ has only countably many clopen subsets. Let $\mathcal{D}$ be the set of the locally constant functions $f\colon
Z\to\mathbb{T}$ whose values are classes of rational numbers. Such a function has finitely many values, and so $\mathcal{D}$ is countable.
For every continuous map $g\colon Z\to\mathbb{T}$ and every $\varepsilon>0$ there is $f\in\mathcal{D}$ with $\|f(z)-g(z)\|<\varepsilon$ for
all $z$. Indeed, the open sets $\{z:\|g(z)-r\|<\varepsilon\}$ with rational $r$ cover $Z$, and by {prf:ref}`thm-clopen-partitions`(3) there
is a finite partition of $Z$ into clopen sets that are contained in sets of this cover. Let $f_1,f_2,\dots$ be a sequence of elements of
$\mathcal{D}$ in which every element of $\mathcal{D}$ occurs infinitely often.

*Step 3: corrections.* We define for $j=1,2,\dots$ a locally constant map $h_j\colon Z\to H$ into the group of null evaluations, an integer
$N_j\geq1$, and the function $t_j=t_{j-1}+h_j$. Suppose that this is done for all indices smaller than $j$. Let

$$
r_j=2^{-j}\min\Big(\delta,\,1,\,\frac1{N_1},\dots,\frac1{N_{j-1}}\Big) .
$$

By {prf:ref}`lem-null-evaluation-group`(4) there are a finite set $Q_j$ of elements $h\in H$ with $d(h,0)<r_j$ and an integer $N_j\geq1$
such that for every $u\in\mathbb{T}$ there is $h\in Q_j$ with $\|N_jh-u\|<2^{-j}$. We apply this to the points $u=f_j(z)-N_jt_{j-1}(z)$ and
find that the open sets

$$
\{z\in Z:\|N_j(t_{j-1}(z)+h)-f_j(z)\|<2^{-j}\}\qquad(h\in Q_j)
$$

cover $Z$. By {prf:ref}`thm-clopen-partitions`(3) there is a finite partition of $Z$ into clopen sets, each of which is contained in one of
these sets. We let $h_j$ be constant on each member of the partition, with a corresponding value in $Q_j$. Then

$$
\|N_jt_j(z)-f_j(z)\|<2^{-j}\quad\text{and}\quad d(h_j(z),0)<r_j\qquad(z\in Z).
$$ (eq-correction-step)

*Step 4: the limit.* The maps $h_1+\dots+h_j\colon Z\to H$ are continuous for the metric $d$, and they form a uniform Cauchy sequence,
because $r_j\le2^{-j}$ and $d$ is invariant under translations. The metric $d$ is complete, and so they converge uniformly to a map $h\colon
Z\to H$ that is continuous for $d$. We have $d(h(z),0)\le\sum_jr_j\le\delta$. Let $t=t_0+h$. This is a continuous map from $Z$ to
$\mathbb{T}$, and its values lie in $J$ by the choice of $J'$. For $m>j$ we have $N_j\|h_m(z)\|\le N_jr_m\le2^{-m}$. With
{eq}`eq-correction-step` this gives

$$
\|N_jt(z)-f_j(z)\|\le2^{-j}+\sum_{m>j}2^{-m}=2^{1-j}\qquad(z\in Z,\ j\geq1).
$$ (eq-multiples-of-the-limit)

Let $g\colon Z\to\mathbb{T}$ be continuous and $\varepsilon>0$. By Step 2 there is $f\in\mathcal{D}$ whose distance from $g$ is less than
$\frac\varepsilon2$ at every point, and $f=f_j$ for infinitely many $j$. So {eq}`eq-multiples-of-the-limit` gives an integer $N\geq1$ with

$$
\|Nt(z)-g(z)\|\le\varepsilon\qquad\text{for all }z\in Z .
$$ (eq-density-of-multiples)

*Step 5: the Kronecker set.* The map $t$ is injective. Indeed, let $z\neq z'$. There is a clopen set that contains $z$ and not $z'$, and the
function $g$ with the value $\frac12$ on this set and $0$ outside it is continuous. We choose $N$ as in {eq}`eq-density-of-multiples` for
$g$ and $\varepsilon=\frac18$. If $t(z)=t(z')$, then $\|g(z)-g(z')\|\le\frac14$, but this number is $\frac12$. Hence $t$ is a homeomorphism
of the compact space $Z$ onto the compact set $t(Z)$ ({prf:ref}`thm-compact-to-hausdorff`(2)). Every continuous map from $t(Z)$ to
$\mathbb{T}$ has the form $g\circ t^{-1}$ with a continuous map $g$ on $Z$, and so $t(Z)$ is a Kronecker set by
{eq}`eq-density-of-multiples`. If $Z$ has no isolated points, then neither has $t(Z)$, and a closed set without isolated points is perfect.

Finally, $h(Z)$ is compact for $d$, and so $\rho''_i=\sup_{z\in Z}\|n_ih(z)\|$ tends to zero ({prf:ref}`lem-null-evaluation-group`(1)). By
{eq}`eq-first-approximation` we have $\|n_it(z)-y_i(z)\|\le\rho'_i+\rho''_i$, and the numbers $\rho_i=\rho'_i+\rho''_i+\frac1i$ have the
required properties.
:::

:::{prf:lemma} Measures on the codes of sums
:label: lem-sum-code-laws

Let $\mathcal{C}=\{0,1\}^{\mathbb{N}}$ and $\operatorname{bin}(c)=\sum_{m\geq1}c_m2^{-m}$ for $c\in\mathcal{C}$. Let
$A=(\mathcal{C}\times\mathcal{C})^{\mathbb{N}}$, and for $a=(a'_i,a''_i)_{i\geq1}\in A$ let

$$
y(a)=(y_i(a))_{i\geq1}\in\mathbb{T}^{\mathbb{N}},\qquad y_i(a)=\operatorname{bin}(a'_i)+\operatorname{bin}(a''_i)+\mathbb{Z} .
$$

1. The space $A$ is compact, metrizable, and zero-dimensional, and it has no isolated points. The map $y\colon A\to\mathbb{T}^{\mathbb{N}}$
   is continuous and surjective.
1. There is a weakly continuous family $(\nu_\beta)_{\beta\in\mathbb{T}^{\mathbb{N}}}$ of Borel probability measures on $A$ such that
   $\nu_\beta(y^{-1}(\beta))=1$ and $\nu_\beta(\{a\})=0$ for all $\beta\in\mathbb{T}^{\mathbb{N}}$ and $a\in A$.
1. Let $B$ be a compact metrizable space, let $f\colon A\times B\to\mathbb{R}$ be a continuous function, and let $(\nu_\beta)$ be a family
   as in (2). Then the function $(\beta,b)\mapsto\int_Af(a,b)\,d\nu_\beta(a)$ is continuous on $\mathbb{T}^{\mathbb{N}}\times B$.
:::

:::{prf:proof}
(1) As a topological space $A$ is the product of a sequence of copies of the discrete space $\{0,1\}$, and this product has the stated
properties ({prf:ref}`thm-tychonoff`, {prf:ref}`prop-zero-dimensional-spaces`(3)). The map $y$ is continuous by
{prf:ref}`lem-binary-expansions`. For $\beta\in\mathbb{T}^{\mathbb{N}}$ choose $a'_i$ with $\operatorname{bin}(a'_i)+\mathbb{Z}=\beta_i$,
and let $a''_i$ be the zero sequence. Then $y(a)=\beta$.

(2) For $u\in\mathbb{T}$ let $\kappa(u)\in\mathcal{C}$ be the sequence of the binary digits of the representative $x\in[0,1)$ of $u$: the
$m$-th digit is the remainder of the integer part of $2^mx$ after division by $2$ ({prf:ref}`ex-binary-digits`). Then
$\operatorname{bin}(\kappa(u))+\mathbb{Z}=u$. The $m$-th digit is constant on each of the intervals $[l2^{-m},(l+1)2^{-m})$ with $0\le
l<2^m$. So $\kappa$ is a Borel map, and it is continuous at every point outside the countable set $\Delta$ of the classes of the numbers
$l2^{-m}$. Let $\lambda$ be the product of a sequence of copies of the normalised Haar measure of $\mathbb{T}$, a Borel probability measure
on $\mathbb{T}^{\mathbb{N}}$ ({prf:ref}`thm-infinite-product-measures`, {prf:ref}`prop-borel-sets-of-products`). For
$\beta\in\mathbb{T}^{\mathbb{N}}$ let

$$
T_\beta\colon\mathbb{T}^{\mathbb{N}}\to A,\qquad T_\beta(u)=\big(\kappa(u_i),\,\kappa(\beta_i-u_i)\big)_{i\geq1},
$$

and let $\nu_\beta$ be the image of $\lambda$ under the Borel map $T_\beta$. We have $y(T_\beta(u))=\beta$ for all $u$, and so
$\nu_\beta(y^{-1}(\beta))=1$. If $T_\beta(u)=a$, then $u_1=\operatorname{bin}(a'_1)+\mathbb{Z}$, and so $\nu_\beta(\{a\})$ is at most the
Haar measure of one point, which is zero.

Let $\beta^{(l)}\to\beta$ in $\mathbb{T}^{\mathbb{N}}$. The set of the $u$ for which $\beta_i-u_i\in\Delta$ for some $i$ has measure zero.
For all other $u$ we have $\kappa(\beta^{(l)}_i-u_i)\to\kappa(\beta_i-u_i)$ for every $i$, and hence $T_{\beta^{(l)}}(u)\to T_\beta(u)$. For
a continuous function $f\colon A\to\mathbb{R}$ the dominated convergence theorem ({prf:ref}`thm-dominated-convergence`) gives

$$
\int f\,d\nu_{\beta^{(l)}}=\int f(T_{\beta^{(l)}}(u))\,d\lambda(u)\to\int f(T_\beta(u))\,d\lambda(u)=\int f\,d\nu_\beta .
$$

Since $\mathbb{T}^{\mathbb{N}}$ is metrizable, this proves that the family is weakly continuous.

(3) Let $(\beta^{(l)},b_l)\to(\beta,b)$. Since $f$ is uniformly continuous ({prf:ref}`thm-heine-cantor`), the functions $f(\cdot,b_l)$
converge uniformly to $f(\cdot,b)$. So

$$
\begin{aligned}
&\Big|\int f(a,b_l)\,d\nu_{\beta^{(l)}}(a)-\int f(a,b)\,d\nu_\beta(a)\Big|\\
&\qquad\le\sup_{a\in A}|f(a,b_l)-f(a,b)|+\Big|\int f(a,b)\,d\nu_{\beta^{(l)}}(a)-\int f(a,b)\,d\nu_\beta(a)\Big|,
\end{aligned}
$$

and the right side tends to zero.
:::

(sec-sidon-tails-interpolation)=
## Sidon constants that tend to one on the tails

:::{prf:theorem} Asymptotic interpolation and Sidon constants of tails
:label: thm-sidon-tails-interpolation

Let $(n_i)_{i\geq1}$ be a sequence of distinct nonzero integers, let $E_k=\{n_i:i\geq k\}$, and let $M$ be the group of relations of the
sequence. The following statements are equivalent.

1. The Sidon constants of the tails tend to one: $C(E_k)\to1$ for $k\to\infty$.
1. The real-part constants of the tails tend to one: $c(E_k)\to1$ for $k\to\infty$.
1. The least normalised determinants of the relations on the tails tend to infinity: $R(M_k)\to\infty$ for $k\to\infty$.
1. The numbers $\kappa_k=\sup_{y\in\mathbb{T}^{\mathbb{N}}}\inf_{t\in\mathbb{T}}\sup_{i\geq k}\|n_it-y_i\|$ tend to zero for $k\to\infty$.
1. The sequence has the asymptotic interpolation property: for every $y\in\mathbb{T}^{\mathbb{N}}$ there is $t\in\mathbb{T}$ with
   $\|n_it-y_i\|\to0$ for $i\to\infty$.
1. For every nonempty open set $J\subseteq\mathbb{T}$ there are a nonempty perfect Kronecker set $K\subseteq J$, a continuous surjective map
   $D=(D_i)_i\colon K\to\mathbb{T}^{\mathbb{N}}$, a null sequence of real numbers $v_i\geq0$ with

   $$
     \|n_it-D_i(t)\|\le v_i\qquad\text{for all }t\in K\text{ and }i\geq1,
   $$

   and a weakly continuous family $(\mu_\beta)_{\beta\in\mathbb{T}^{\mathbb{N}}}$ of Borel probability measures on $K$ with
   $\mu_\beta(D^{-1}(\beta))=1$ and $\mu_\beta(\{t\})=0$ for all $\beta\in\mathbb{T}^{\mathbb{N}}$ and $t\in K$.

In (6) every fibre $D^{-1}(\beta)$ contains a subset that is homeomorphic to the Cantor space. The implication from (3) to (5) rests on
{prf:ref}`thm-lattice-covering-energy`, which is stated there without proof. The implications
$(5)\Rightarrow(6)\Rightarrow(4)\Rightarrow(2)\Rightarrow(1)\Rightarrow(3)$ do not depend on it.
:::

:::{prf:proof}
$(1)\Rightarrow(3)$ is {prf:ref}`lem-tail-relation-lattices`.

$(3)\Rightarrow(5)$. We have $R(M)\geq1$ ({prf:ref}`def-relations-of-a-sequence`). By {prf:ref}`lem-scaling-tail-lattices` with $B=1$ there
are numbers $w_i\in(0,1]$ with $w_i\to0$ such that the map $W\colon(x_i)\mapsto(w_ix_i)$ satisfies $\det(WN)\geq1$ for every finitely
generated subgroup $N$ of $M$. Let $y\in\mathbb{T}^{\mathbb{N}}$. For $m\geq1$ let $L_m=M\cap\mathbb{Z}^m$. If we index the coordinates by
the elements of $F_m=\{n_1,\dots,n_m\}$, this is the relation lattice $L(F_m)$. Every nonzero subgroup of the lattice $WL_m$ in
$\mathbb{R}^m$ is $WN$ with a subgroup $N\neq\{0\}$ of $L_m$, and so $R(WL_m)\geq1$. The map $Wb\mapsto\sum_ib_iy_i$ is a character of the
lattice $WL_m$. By {prf:ref}`thm-character-radius-determinant` it is represented by a vector $z\in\mathbb{R}^m$ with $|z|_\infty\le\pi$.
This means that for all $b\in L_m$

$$
\sum_{i=1}^mb_iy_i=\langle Wb,z\rangle+\mathbb{Z}=\sum_{i=1}^mb_iw_iz_i+\mathbb{Z} .
$$

So the element $(y_i-w_iz_i)_{i\le m}$ of $\mathbb{T}^m$ is annihilated by all relations in $L_m$, and by
{prf:ref}`prop-character-radius-relations`(2) there is $t\in\mathbb{T}$ with $y_i-w_iz_i=n_it$ for $i\le m$. Hence the set

$$
T_m=\{t\in\mathbb{T}:\|n_it-y_i\|\le\pi w_i\text{ for }i=1,\dots,m\}
$$

is not empty. These sets are closed and decrease with $m$. Since $\mathbb{T}$ is compact, there is a point $t$ in all of them
({prf:ref}`thm-compact-criteria`), and $\|n_it-y_i\|\le\pi w_i\to0$.

$(5)\Rightarrow(6)$. Let $A$, $y\colon A\to\mathbb{T}^{\mathbb{N}}$, and $(\nu_\beta)$ be as in {prf:ref}`lem-sum-code-laws`. We apply
{prf:ref}`prop-kronecker-set-parametrised` to $Z=A$ and $y$, and obtain a homeomorphism $t\colon A\to K$ onto a perfect Kronecker set
$K\subseteq J$ and a null sequence $(\rho_i)$. Let $D=y\circ t^{-1}$, let $v_i=\rho_i$, and let $\mu_\beta$ be the image of $\nu_\beta$
under $t$. The map $D$ is continuous and surjective, and $\|n_it(a)-D_i(t(a))\|=\|n_it(a)-y_i(a)\|\le v_i$ for $a\in A$. We have
$\mu_\beta(D^{-1}(\beta))=\nu_\beta(y^{-1}(\beta))=1$, and $\mu_\beta(\{t(a)\})=\nu_\beta(\{a\})=0$. The family $(\mu_\beta)$ is weakly
continuous by {prf:ref}`prop-images-weak-topology`(1).

$(6)\Rightarrow(4)$. Let $K$, $D$, and $(v_i)$ be as in (6) for $J=\mathbb{T}$. For $y\in\mathbb{T}^{\mathbb{N}}$ there is $t\in K$ with
$D(t)=y$, and $\|n_it-y_i\|\le v_i$ for all $i$. So $\kappa_k\le\sup_{i\geq k}v_i$, which tends to zero.

$(4)\Rightarrow(2)$. Let $F\subseteq E_k$ be finite and not empty, and let $(a_n)_{n\in F}$ be complex numbers with $\sum_{n\in F}|a_n|=1$.
For the indices $i$ with $n_i\in F$ and $a_{n_i}\neq0$ choose $y_i\in\mathbb{T}$ with $a_{n_i}e(y_i)=|a_{n_i}|$, and let $y_i=0$ for all
other indices. Let $\varepsilon>\kappa_k$. There is $t\in\mathbb{T}$ with $\|n_it-y_i\|<\varepsilon$ for all $i\geq k$. Since
$\operatorname{Re}e(u)=\cos(2\pi\|u\|)\geq1-2\pi\|u\|$ for $u\in\mathbb{T}$, we get

$$
\operatorname{Re}\sum_{n\in F}a_ne(nt)=\sum_{i:\,n_i\in F}|a_{n_i}|\cos(2\pi\|n_it-y_i\|)\geq1-2\pi\varepsilon .
$$

So $c(F)\geq1-2\pi\varepsilon$ for every such $F$ and $\varepsilon$, and hence $1-2\pi\kappa_k\le c(E_k)\le1$ by
{prf:ref}`prop-sidon-constant-elementary`(1). This proves (2).

$(2)\Rightarrow(1)$ follows from $c(E_k)\le1/C(E_k)\le1$ ({prf:ref}`prop-sidon-constant-elementary`(1)).

Finally, let $\beta\in\mathbb{T}^{\mathbb{N}}$ in (6). The fibre $D^{-1}(\beta)$ is a closed subset of the compact metrizable space $K$ with
$\mu_\beta(D^{-1}(\beta))=1$. Since every point has measure zero, the fibre is uncountable. By {prf:ref}`cor-uncountable-polish` it contains
a subset that is homeomorphic to the Cantor space.
:::

The statement (6) contains a uniform version of the asymptotic interpolation property: for every nonempty open set $J$ there is one null
sequence $(v_i)$ such that for every $y\in\mathbb{T}^{\mathbb{N}}$ there is a point $t\in J$ with $\|n_it-y_i\|\le v_i$ for all $i$. The
example of the powers of an integer ({prf:ref}`ex-asymptotic-interpolation`(2)) shows that Sidon constants of the tails that are only close
to one do not suffice for the interpolation property. For $A\geq3$ the set $\{A^i:i\geq1\}$ has a Sidon constant of at most
$\frac{A-1}{A-2}$, which is close to one for large $A$ ({prf:ref}`ex-powers-sidon-constant`).

(sec-window-moments)=
## Moments of the errors on growing windows

:::{prf:lemma} Polynomials and exponentials on an interval
:label: lem-polynomials-exponentials-interval

Let $q\geq1$ be an integer, let $0<w\le1$, and let $T_{q,w}$ be the real vector space of functions on $\mathbb{R}$ that is spanned by the
functions

$$
z^p\quad(0\le p\le q),\qquad\cos(2\pi kwz),\quad\sin(2\pi kwz)\quad(1\le k\le q) .
$$

On $T_{q,w}$ let $\langle f,g\rangle=\frac12\int_{-1}^1f(z)g(z)\,dz$. There is a number $C_q\geq1$, which depends only on $q$, such that for
every $w\in(0,1]$ the space $T_{q,w}$ has an orthonormal basis $\varphi_0,\varphi_1,\dots,\varphi_m$ with $\varphi_0=1$, $m\le3q$, and

$$
|\varphi_l(z)|\le C_q\quad\text{and}\quad|\varphi_l'(z)|\le C_q\qquad(0\le l\le m,\ -2\le z\le2) .
$$
:::

:::{prf:proof}
Let $n=3q+1$. The space $T_{q,w}$ is spanned by $n$ functions. For $0\le w\le1$ let

$$
p_w(X)=X^{q+1}\prod_{k=1}^q\big(X^2+(2\pi kw)^2\big)=X^n+\sum_{j=0}^{n-1}\alpha_j(w)X^j .
$$

The coefficients $\alpha_j$ are polynomials in $w$. If $0<w\le1$ and $u\in T_{q,w}$, then $p_w(\frac d{dz})u=0$, because $(\frac
d{dz})^{q+1}$ annihilates the polynomials of degree at most $q$, the operator $(\frac d{dz})^2+(2\pi kw)^2$ annihilates $\cos(2\pi kwz)$ and
$\sin(2\pi kwz)$, and these operators commute. Let $Q_w$ be the real $n\times n$ matrix for which $v'=Q_wv$ is the system

$$
v_1'=v_2,\quad\dots,\quad v_{n-1}'=v_n,\qquad v_n'=-\sum_{j=0}^{n-1}\alpha_j(w)v_{j+1} .
$$

For $u\in T_{q,w}$ the vector $v=(u,u',\dots,u^{(n-1)})$ satisfies $v'=Q_wv$. By {prf:ref}`thm-exponential-derivative`(1) the derivative of
$\exp(-zQ_w)v(z)$ is $\exp(-zQ_w)(-Q_wv(z)+v'(z))=0$, and so $v(z)=\exp(zQ_w)v(0)$ ({prf:ref}`thm-exponential-sum`(3)). For $0\le w\le1$ and
$c\in\mathbb{R}^n$ let $u_{w,c}(z)$ be the first coordinate of $\exp(zQ_w)c$. Thus every $u\in T_{q,w}$ with $w>0$ is $u_{w,c}$ with
$c=(u(0),\dots,u^{(n-1)}(0))$, and the second coordinate of $\exp(zQ_w)c$ is $u_{w,c}'(z)$.

The exponential is continuous ({prf:ref}`prop-exponential-continuous`), and so the functions $u_{w,c}(z)$ and $u_{w,c}'(z)$ are continuous
in $(z,w,c)$ on the compact set $[-2,2]\times[0,1]\times\{c\in\mathbb{R}^n:|c|=1\}$. Let $m_0$ be an upper bound for their absolute values
there. The function $\frac12\int_{-1}^1u_{w,c}(z)^2\,dz$ is continuous in $(w,c)$, and it is positive for $|c|=1$: if it is zero, then
$u_{w,c}$ vanishes on $[-1,1]$, and so do its derivatives of the orders $0,\dots,n-1$, which are the coordinates of $\exp(zQ_w)c$; for $z=0$
this gives $c=0$. Let $m_1>0$ be its minimum for $w\in[0,1]$ and $|c|=1$, and let $C_q=\max(1,m_0/\sqrt{m_1})$.

Let $0<w\le1$. If $u\in T_{q,w}$ satisfies $\langle u,u\rangle=0$, then $u=u_{w,c}$ with $c=0$ by the preceding argument, and so $u=0$.
Hence $\langle\cdot,\cdot\rangle$ is an inner product on $T_{q,w}$. The function $1$ has the norm one, and by
{prf:ref}`prop-finite-orthonormal-bases`(3) it can be extended to an orthonormal basis. Every member $u=u_{w,c}$ of the basis satisfies
$1=\langle u,u\rangle\geq m_1|c|^2$, so that $|c|\le m_1^{-1/2}$, and therefore $|u|$ and $|u'|$ are at most $m_0|c|\le C_q$ on $[-2,2]$.
:::

:::{prf:lemma} Measures with prescribed means
:label: lem-measures-with-prescribed-means

Let $\mathcal{C}=\{0,1\}^{\mathbb{N}}$, let $\mathcal{B}=\mathcal{C}^{\mathbb{N}}$, and let $\sigma$ be the product measure on $\mathcal{B}$
for which all coordinates in $\{0,1\}$ take both values with the probability $\frac12$. For $b=(b_i)_{i\geq1}\in\mathcal{B}$ let
$s_i(b)=2\operatorname{bin}(b_i)-1\in[-1,1]$. For the measure $\sigma$ the continuous functions $s_i$ are independent, and each of them is
uniformly distributed on $[-1,1]$ ({prf:ref}`ex-infinite-coin-tossing`(2) and {prf:ref}`prop-rules-for-infinite-products`(3) and (4)), so
that

$$
\int_{\mathcal{B}}\prod_{i\in S}f_i(s_i(b))\,d\sigma(b)=\prod_{i\in S}\frac12\int_{-1}^1f_i(s)\,ds
$$ (eq-independent-uniform)

for every finite set $S\subseteq\mathbb{N}$ and all continuous functions $f_i\colon[-1,1]\to\mathbb{R}$.

Let $Q_1,Q_2,\dots$ be pairwise disjoint nonempty finite subsets of $\mathbb{N}$, and let $S_j=Q_j\cup Q_{j+1}$. For every $j\geq1$ let
$\mathcal{P}_j$ be a finite set of functions $P\colon\mathbb{R}^{S_j}\to\mathbb{R}$ of the form $P(z)=\prod_{i\in S_j}P_i(z_i)$ with
continuous functions $P_i\colon\mathbb{R}\to\mathbb{R}$ such that the following conditions hold.

- (a) For $P,P'\in\mathcal{P}_j$ the number $\int_{\mathcal{B}}P((s_i)_{i\in S_j})P'((s_i)_{i\in S_j})\,d\sigma$ is $1$ if $P=P'$, and $0$
  if $P\neq P'$.
- (b) For every $P\in\mathcal{P}_j$ there is $i\in Q_j$ with $\int_{-1}^1P_i(s)\,ds=0$.

For $P\in\mathcal{P}_j$ let $\|P\|$ be a number with $|P|\le\|P\|$ on $[-1,1]^{S_j}$. Let $c=(c_P)$ be a family of real numbers, indexed by
the pairs of an index $j$ and an element $P$ of $\mathcal{P}_j$, with

$$
\sum_{P\in\mathcal{P}_j}\|P\|\,|c_P|\le\frac16\qquad\text{for every }j\geq1 .
$$ (eq-norm-of-a-block)

Then there is a Borel probability measure $\sigma_c$ on $\mathcal{B}$ with

$$
\int_{\mathcal{B}}P((s_i(b))_{i\in S_j})\,d\sigma_c(b)=c_P\qquad\text{for all }j\geq1\text{ and }P\in\mathcal{P}_j .
$$

The measures can be chosen such that the following holds: if $c_P$ depends continuously on a point $\beta$ of a topological space for every
$P$, and {eq}`eq-norm-of-a-block` holds at every point, then the family $\beta\mapsto\sigma_{c(\beta)}$ is weakly continuous.
:::

:::{prf:proof}
We write $P(s)$ for the function $b\mapsto P((s_i(b))_{i\in S_j})$ on $\mathcal{B}$. By (b) and {eq}`eq-independent-uniform` we have $\int
P(s)\,d\sigma=0$. For $j\geq1$ let

$$
g_j=1+3\sum_{P\in\mathcal{P}_j}c_PP(s) .
$$

This function depends only on the coordinates $b_i$ with $i\in S_j$, its values lie in $[\frac12,\frac32]$, and $\int g_j\,d\sigma=1$. For
$\rho\in\{0,1,2\}$ let $I_\rho$ be the set of the $j\geq1$ that are congruent to $\rho$ modulo $3$. The sets $S_j$ with $j\in I_\rho$ are
pairwise disjoint. Let $\sigma^\rho$ be the product of the following probability measures: for each $j\in I_\rho$ the measure on
$\mathcal{C}^{S_j}$ that has the density $g_j$ with respect to the product of fair coins, and for each index $i$ outside $\bigcup_{j\in
I_\rho}S_j$ the product of fair coins on the factor $\mathcal{C}$ with the index $i$. Let

$$
\sigma_c=\tfrac13(\sigma^0+\sigma^1+\sigma^2) .
$$

We compute the means. Let $P\in\mathcal{P}_j$, and let $j\in I_\rho$. By (a),

$$
\int P(s)\,d\sigma^\rho=\int P(s)g_j\,d\sigma=3c_P .
$$

We show that the other two measures give the mean zero. Let $P^{(1)}$ and $P^{(2)}$ be the products of the functions $P_i(s_i)$ over $i\in
Q_j$ and over $i\in Q_{j+1}$. Then $\int P^{(1)}\,d\sigma=0$ by (b).

First let $\rho'\in\{0,1,2\}$ be congruent to $j-1$ modulo $3$. The set $Q_{j+1}$ is disjoint from all $S_{j'}$ with $j'\in I_{\rho'}$,
because it is contained only in $S_j$ and $S_{j+1}$. So for $\sigma^{\rho'}$ the coordinates with an index in $Q_{j+1}$ are independent of
the others. If $j=1$, then also $Q_j$ is disjoint from all these sets, and $\int P^{(1)}\,d\sigma^{\rho'}=\int P^{(1)}\,d\sigma=0$. If
$j\geq2$, then $Q_j\subseteq S_{j-1}$, and

$$
\int P^{(1)}\,d\sigma^{\rho'}=\int P^{(1)}g_{j-1}\,d\sigma=\int P^{(1)}\,d\sigma+3\sum_{P'\in\mathcal{P}_{j-1}}c_{P'}\int P^{(1)}P'(s)\,d\sigma=0,
$$

because $P^{(1)}$ does not depend on the coordinates with an index in $Q_{j-1}$, and so the product {eq}`eq-independent-uniform` for $\int
P^{(1)}P'(s)\,d\sigma$ has a factor that is zero by (b) for $P'$. In both cases $\int P(s)\,d\sigma^{\rho'}=\int
P^{(1)}\,d\sigma^{\rho'}\int P^{(2)}\,d\sigma^{\rho'}=0$.

Now let $\rho''\in\{0,1,2\}$ be congruent to $j+1$ modulo $3$. The set $Q_j$ is contained only in $S_j$ and, for $j\geq2$, in $S_{j-1}$, and
so it is disjoint from all $S_{j'}$ with $j'\in I_{\rho''}$. For $\sigma^{\rho''}$ the coordinates with an index in $Q_j$ are independent of
the others and are distributed as for $\sigma$. Hence $\int P(s)\,d\sigma^{\rho''}=\int P^{(1)}\,d\sigma\int P^{(2)}\,d\sigma^{\rho''}=0$.
Since $j-1$, $j$, and $j+1$ represent the three classes modulo $3$, we obtain $\int P(s)\,d\sigma_c=\frac13\cdot3c_P=c_P$.

Let $c$ depend continuously on $\beta$. For a continuous function $f\colon\mathcal{B}\to\mathbb{R}$ and $\varepsilon>0$ there are a finite
set $S\subseteq\mathbb{N}$ and a continuous function $f'$ with $|f-f'|\le\varepsilon$ that depends only on the coordinates $b_i$ with $i\in
S$; one replaces the other coordinates by zeros and uses the uniform continuity of $f$ ({prf:ref}`thm-heine-cantor`). Let $I'$ be the finite
set of the $j\in I_\rho$ with $S_j\cap S\neq\varnothing$. Then $\int f'\,d\sigma^\rho=\int f'\prod_{j\in I'}g_j\,d\sigma$, and this is a
polynomial in the finitely many numbers $c_P$ with $P\in\mathcal{P}_j$ and $j\in I'$. So $\int f'\,d\sigma_{c(\beta)}$ is a continuous
function of $\beta$. Since $\varepsilon$ was arbitrary, $\int f\,d\sigma_{c(\beta)}$ is a uniform limit of continuous functions of $\beta$
and hence continuous.
:::

:::{prf:theorem} Kronecker sets with moments on growing windows
:label: thm-kronecker-set-window-moments

Let $(n_i)_{i\geq1}$ be a sequence of distinct nonzero integers with the asymptotic interpolation property, and let $J\subseteq\mathbb{T}$
be a nonempty open set. There are

- a nonempty perfect Kronecker set $K\subseteq J$, a continuous surjective map $D=(D_i)_i\colon K\to\mathbb{T}^{\mathbb{N}}$, and a null
  sequence of real numbers $v_i\geq0$ with $\|n_it-D_i(t)\|\le v_i$ for all $t\in K$ and $i\geq1$;
- a weakly continuous family $(\mu_\beta)_{\beta\in\mathbb{T}^{\mathbb{N}}}$ of Borel probability measures on $K$ with
  $\mu_\beta(D^{-1}(\beta))=1$ and $\mu_\beta(\{t\})=0$ for all $\beta\in\mathbb{T}^{\mathbb{N}}$ and $t\in K$;
- an index $i_0$, real numbers $w_i\in(0,\frac12)$ for $i\geq i_0$ with $w_i\to0$, and integers $h(i)\geq1$ for $i\geq i_0$ with $h(i)\le
  h(i+1)$ and $h(i)\to\infty$

such that the following holds. For $t\in K$ and $i\geq i_0$ we have $\|n_it-D_i(t)\|<\frac12$; let $x_i(t)\in(-\frac12,\frac12)$ be the real
number with the class $n_it-D_i(t)$.

1. $|x_i(t)|\le(1+w_i)w_i$ for all $t\in K$ and $i\geq i_0$.
1. Let $i\geq i_0$, let $I$ be a nonempty subset of $\{i,i+1,\dots,i+h(i)-1\}$, and for $k\in I$ let $f_k$ be a complex linear combination
   of the functions $s\mapsto s^p$ with $0\le p\le h(i)$ and $s\mapsto e(ms)$ with $m\in\mathbb{Z}$ and $|m|\le h(i)$. Then for every
   $\beta\in\mathbb{T}^{\mathbb{N}}$

   $$
     \int_K\prod_{k\in I}f_k(x_k(t))\,d\mu_\beta(t)=\prod_{k\in I}\frac1{2w_k}\int_{-w_k}^{w_k}f_k(s)\,ds .
   $$
1. Let $i\geq i_0$, let $I$ be as in (2), and let $\beta\in\mathbb{T}^{\mathbb{N}}$. Then $\int x_k\,d\mu_\beta=0$ for $k\in I$, and $\int
   x_kx_l\,d\mu_\beta=0$ for $k,l\in I$ with $k\neq l$. If $h(i)\geq2$, then $\int x_k^2\,d\mu_\beta=\frac13w_k^2$ for $k\in I$. For
   integers $m_k$ with $|m_k|\le h(i)$ and for $n=\sum_{k\in I}m_kn_k$

   $$
     \int_Ke(nt)\,d\mu_\beta(t)=e\Big(\sum_{k\in I}m_k\beta_k\Big)\prod_{k\in I,\ m_k\neq0}\frac{\sin(2\pi m_kw_k)}{2\pi m_kw_k} .
   $$
:::

:::{prf:proof}
*Step 1: the set and the maps.* Let $A$, $y\colon A\to\mathbb{T}^{\mathbb{N}}$, and $(\nu_\beta)$ be as in {prf:ref}`lem-sum-code-laws`, and
let $\mathcal{B}$, $\sigma$, and $s_i\colon\mathcal{B}\to[-1,1]$ be as in {prf:ref}`lem-measures-with-prescribed-means`. The space
$Z=A\times\mathcal{B}$ is compact, metrizable, and zero-dimensional, and it has no isolated points. We apply
{prf:ref}`prop-kronecker-set-parametrised` to $Z$ and the map $(a,b)\mapsto y(a)$. This gives a homeomorphism $t\colon Z\to K$ onto a
perfect Kronecker set $K\subseteq J$ and a null sequence of numbers $\rho_i>0$ with

$$
\|n_it(a,b)-y_i(a)\|\le\rho_i\qquad(a\in A,\ b\in\mathcal{B},\ i\geq1).
$$

Let $C_q$ be the numbers of {prf:ref}`lem-polynomials-exponentials-interval`, and for $q\geq1$ let

$$
\Lambda_q=12\,(3q+1)^{2q+1}(2q+1)\,C_q^{4q+2} .
$$

Choose $i_0$ such that $\sqrt{\rho_i}\le1/\Lambda_1$ for all $i\geq i_0$. Let $w_i=\sqrt{\rho_i}$ for $i\geq i_0$ and $w_i=0$ for $i<i_0$.
For $i\geq i_0$ we have $0<w_i\le\frac1{12}$ and $\rho_i=w_i^2$. For $b\in\mathcal{B}$ let
$ws(b)=(w_is_i(b)+\mathbb{Z})_i\in\mathbb{T}^{\mathbb{N}}$, and define

$$
D\colon K\to\mathbb{T}^{\mathbb{N}},\qquad D(t(a,b))=y(a)-ws(b) .
$$

The map $D$ is continuous. It is surjective: for $\beta\in\mathbb{T}^{\mathbb{N}}$ and $b\in\mathcal{B}$ there is $a\in A$ with
$y(a)=\beta+ws(b)$. We have

$$
n_it(a,b)-D_i(t(a,b))=\big(n_it(a,b)-y_i(a)\big)+w_is_i(b) .
$$

So the norm of the left side is at most $v_i=\rho_i+w_i$, and $v_i\to0$. For $i\geq i_0$ this bound is $(1+w_i)w_i<\frac12$. This proves
(1), and the functions $x_i\colon K\to(-\frac12,\frac12)$ are continuous. Moreover $x_i(t(a,b))=r+w_is_i(b)$, where $r$ is a real number
with the class $n_it(a,b)-y_i(a)$ and $|r|\le\rho_i$, because $r+w_is_i(b)$ has an absolute value less than $\frac12$. For the functions
$z_i=x_i/w_i$ on $K$ we obtain

$$
|z_i(t(a,b))-s_i(b)|\le\frac{\rho_i}{w_i}=w_i\qquad\text{and}\qquad|z_i|\le2\qquad(i\geq i_0).
$$ (eq-normalised-errors)

*Step 2: measures on the fibres.* Let $\tau$ be a Borel probability measure on $\mathcal{B}$, and let $\beta\in\mathbb{T}^{\mathbb{N}}$. For
a continuous function $f\colon Z\to\mathbb{R}$ the function

$$
G_f(\beta,b)=\int_Af(a,b)\,d\nu_{\beta+ws(b)}(a)
$$

is continuous on $\mathbb{T}^{\mathbb{N}}\times\mathcal{B}$ by {prf:ref}`lem-sum-code-laws`(3), since $(\beta,b)\mapsto\beta+ws(b)$ is
continuous. The functional $f\mapsto\int_{\mathcal{B}}G_f(\beta,b)\,d\tau(b)$ is linear and positive and has the value $1$ at $f=1$. By the
Riesz–Markov–Kakutani theorem ({prf:ref}`thm-riesz-markov-kakutani`) there is a Borel probability measure $\tau_\beta$ on $Z$ with

$$
\int_Zf\,d\tau_\beta=\int_{\mathcal{B}}\int_Af(a,b)\,d\nu_{\beta+ws(b)}(a)\,d\tau(b)
$$ (eq-measure-from-kernel)

for all continuous functions $f$ on $Z$. It has the following properties.

(i) If $f$ depends only on $b$, then $\int f\,d\tau_\beta=\int f\,d\tau$.

(ii) $\tau_\beta$ is carried by the closed set $Z_\beta=\{(a,b):y(a)-ws(b)=\beta\}$. Indeed, let $f\colon Z\to[0,1]$ be a continuous
function that vanishes exactly on $Z_\beta$, for example the minimum of $1$ and the distance from $Z_\beta$ for a metric of $Z$. For every
$b$ the function $f(\cdot,b)$ vanishes on $y^{-1}(\beta+ws(b))$, a set of measure one for $\nu_{\beta+ws(b)}$. So $\int f\,d\tau_\beta=0$
and $\tau_\beta(Z\setminus Z_\beta)=0$.

(iii) Points have measure zero. Let $a_0\in A$. There are continuous functions $f_m\colon A\to[0,1]$ that decrease to the indicator function
of $\{a_0\}$. By dominated convergence $\int f_m\,d\nu_\gamma\to\nu_\gamma(\{a_0\})=0$ for every $\gamma\in\mathbb{T}^{\mathbb{N}}$, and, by
dominated convergence again, $\tau_\beta(\{a_0\}\times\mathcal{B})=\lim_m\int_{\mathcal{B}}\int_Af_m\,d\nu_{\beta+ws(b)}\,d\tau(b)=0$.

(iv) If $(\tau^{(\beta)})_\beta$ is a weakly continuous family of Borel probability measures on $\mathcal{B}$, then the family of the
measures that belong to $\tau^{(\beta)}$ and $\beta$ is weakly continuous. Indeed, let $\beta'\to\beta$. The function $G_f$ is uniformly
continuous ({prf:ref}`thm-heine-cantor`). So the functions $G'(b)=G_f(\beta',b)$ converge uniformly to the continuous function
$G(b)=G_f(\beta,b)$, and

$$
\Big|\int G'\,d\tau^{(\beta')}-\int G\,d\tau^{(\beta)}\Big|\le\sup_{b\in\mathcal{B}}|G'(b)-G(b)|
+\Big|\int G\,d\tau^{(\beta')}-\int G\,d\tau^{(\beta)}\Big|\to0 .
$$

We call the image $\mu$ of $\tau_\beta$ under $t$ the measure on $K$ that belongs to $\tau$ and $\beta$. It is carried by
$t(Z_\beta)=D^{-1}(\beta)$, points have measure zero, and in the situation of (iv) it is weakly continuous in $\beta$
({prf:ref}`prop-images-weak-topology`(1)). It remains to choose $\tau$ such that the moments of the functions $z_i$ are the right ones.

*Step 3: blocks and test functions.* For $q\geq1$ let $m_q\geq i_0$ be an integer with $w_i\le1/\Lambda_q$ for all $i\geq m_q$, where
$m_1=i_0$. We divide $\{i:i\geq i_0\}$ into consecutive intervals $Q_1,Q_2,\dots$. The interval $Q_j$ has $q_j$ elements. Let $q_1=1$ and
$Q_1=\{i_0\}$. If $Q_1,\dots,Q_j$ are defined, and $i'$ is the smallest index after $Q_j$, let $q_{j+1}=q_j+1$ if $i'\geq m_{q_j+1}$, and
$q_{j+1}=q_j$ otherwise, and let $Q_{j+1}$ consist of the $q_{j+1}$ integers from $i'$ on. Then $q_j\to\infty$, and by induction
$w_i\le1/\Lambda_{q_j}$ for all $i\geq\min Q_j$. Let $S_j=Q_j\cup Q_{j+1}$, a set with at most $2q_j+1$ elements.

Let $j\geq1$ and $q=q_j$. For $i\in S_j$ let $\varphi^{(j)}_{i,0}=1,\varphi^{(j)}_{i,1},\dots$ be the orthonormal basis of $T_{q,w_i}$ of
{prf:ref}`lem-polynomials-exponentials-interval`. Let $\mathcal{P}_j$ be the set of the functions

$$
P(z)=\prod_{i\in S_j}\varphi^{(j)}_{i,l_i}(z_i)\qquad(z\in\mathbb{R}^{S_j})
$$

such that $l_i\neq0$ for at least one $i\in Q_j$. By {eq}`eq-independent-uniform` these functions satisfy the conditions (a) and (b) of
{prf:ref}`lem-measures-with-prescribed-means`, because $\varphi^{(j)}_{i,l}$ with $l\neq0$ is orthogonal to the constant function $1$. The
set $\mathcal{P}_j$ has at most $(3q+1)^{2q+1}$ elements. For $P\in\mathcal{P}_j$ let $\|P\|$ be the maximum of $|P|$ on $[-2,2]^{S_j}$.
Then $1\le\|P\|\le C_q^{2q+1}$; the lower bound holds because the integral of $P(s)^2$ is $1$. If $z\in[-2,2]^{S_j}$ and $s\in[-1,1]^{S_j}$
satisfy $|z_i-s_i|\le w_i$ for $i\in S_j$, then we replace the coordinates of $s$ one after the other by those of $z$ and obtain

$$
|P(z)-P(s)|\le(2q+1)\,C_q^{2q+1}\max_{i\in S_j}w_i\le\frac{(2q+1)C_q^{2q+1}}{\Lambda_q},
$$

because the factors of $P$ and their derivatives are bounded by $C_q$ on $[-2,2]$. By the choice of $\Lambda_q$ this gives

$$
\sum_{P\in\mathcal{P}_j}\|P\|\,|P(z)-P(s)|\le\frac{(3q+1)^{2q+1}(2q+1)C_q^{4q+2}}{\Lambda_q}=\frac1{12} .
$$ (eq-sum-of-differences)

*Step 4: correction of the means.* Let $c=(c_P)$ be a family of real numbers that satisfies {eq}`eq-norm-of-a-block`, let $\sigma_c$ be the
measure of {prf:ref}`lem-measures-with-prescribed-means`, and let $\mu_{c,\beta}$ be the measure on $K$ that belongs to $\sigma_c$ and
$\beta$. For $P\in\mathcal{P}_j$ let

$$
m_P(c,\beta)=\int_KP\big((z_i(t))_{i\in S_j}\big)\,d\mu_{c,\beta}(t) .
$$

By (i) the function $P((s_i(b))_{i\in S_j})$ on $Z$ has the mean $\int P(s)\,d\sigma_c=c_P$ for the measure that belongs to $\sigma_c$ and
$\beta$ on $Z$. So {eq}`eq-normalised-errors` and {eq}`eq-sum-of-differences` give

$$
\sum_{P\in\mathcal{P}_j}\|P\|\,|m_P(c,\beta)-c_P|\le\frac1{12}\qquad(j\geq1).
$$ (eq-error-of-the-means)

We define families $c^{(l)}(\beta)$ for $l=0,1,2,\dots$ and $\beta\in\mathbb{T}^{\mathbb{N}}$ by $c^{(0)}(\beta)=0$ and

$$
c^{(l+1)}_P(\beta)=2\big(c^{(l)}_P(\beta)-m_P(c^{(l)}(\beta),\beta)\big) .
$$

By {eq}`eq-error-of-the-means` all these families satisfy {eq}`eq-norm-of-a-block`. By induction every $c^{(l)}_P$ is a continuous function
of $\beta$: if this holds for $l$, then the measures $\sigma_{c^{(l)}(\beta)}$ depend weakly continuously on $\beta$ by
{prf:ref}`lem-measures-with-prescribed-means`, and so do the measures $\mu^{(l)}_\beta=\mu_{c^{(l)}(\beta),\beta}$ by Step 2, and the
function $P((z_i)_{i\in S_j})$ on $K$ is continuous. Let

$$
\mu_\beta=\sum_{l=0}^\infty2^{-l-1}\mu^{(l)}_\beta .
$$

This is a Borel probability measure on $K$ that is carried by $D^{-1}(\beta)$, and points have measure zero. For a continuous function $f$
on $K$ the series $\sum_l2^{-l-1}\int f\,d\mu^{(l)}_\beta$ converges uniformly in $\beta$, and so $(\mu_\beta)$ is weakly continuous. For
$P\in\mathcal{P}_j$ we have $m_P(c^{(l)}(\beta),\beta)=c^{(l)}_P(\beta)-\frac12c^{(l+1)}_P(\beta)$ and $|c^{(l)}_P(\beta)|\le\frac16$, and
hence

$$
\int_KP\big((z_i)_{i\in S_j}\big)\,d\mu_\beta
=\sum_{l=0}^\infty\big(2^{-l-1}c^{(l)}_P(\beta)-2^{-l-2}c^{(l+1)}_P(\beta)\big)=\tfrac12c^{(0)}_P(\beta)=0 .
$$ (eq-vanishing-means)

*Step 5: the moments.* Let $j\geq1$ and $q=q_j$. We claim that

$$
\int_K\prod_{i\in S_j}g_i(z_i(t))\,d\mu_\beta(t)=\prod_{i\in S_j}\frac12\int_{-1}^1g_i(s)\,ds
$$ (eq-moments-on-a-block)

for all functions $g_i$ in the complex linear span of $T_{q,w_i}$. Both sides are linear in each $g_i$, and so we may assume that
$g_i=\varphi^{(j)}_{i,l_i}$ for all $i\in S_j$. If all $l_i$ are $0$, then both sides are $1$. Otherwise the right side is $0$. If
$l_i\neq0$ for some $i\in Q_j$, then the left side is $0$ by {eq}`eq-vanishing-means`. Let now $l_i=0$ for all $i\in Q_j$. For $i\in
Q_{j+1}$ the space $T_{q,w_i}$ is contained in $T_{q_{j+1},w_i}$, because $q\le q_{j+1}$. So for $l_i\neq0$ the function
$\varphi^{(j)}_{i,l_i}$ is a linear combination of the functions $\varphi^{(j+1)}_{i,l}$ with $l\neq0$, since it is orthogonal to $1$. There
is $i\in Q_{j+1}$ with $l_i\neq0$. Hence the product is a linear combination of functions in $\mathcal{P}_{j+1}$, whose factors for the
indices in $Q_{j+2}$ are $1$, and by {eq}`eq-vanishing-means` for $j+1$ the left side is $0$.

For $i\in Q_j$ let $h(i)=q_j$. These numbers do not decrease with $i$, and they tend to infinity. Let $I$ and $(f_k)_{k\in I}$ be as in (2).
The largest element of $I$ is at most $i+q_j-1\le\max Q_j+q_{j+1}-1<\max Q_{j+1}$, and so $I\subseteq S_j$. For $k\in I$ let
$g_k(z)=f_k(w_kz)$, and for $k\in S_j\setminus I$ let $g_k=1$. The functions $z\mapsto(w_kz)^p$ with $p\le q_j$ and $z\mapsto
e(mw_kz)=\cos(2\pi mw_kz)+\sqrt{-1}\,\sin(2\pi mw_kz)$ with $|m|\le q_j$ belong to the complex linear span of $T_{q_j,w_k}$. Since
$f_k(x_k)=g_k(z_k)$ and $\frac12\int_{-1}^1f_k(w_ks)\,ds=\frac1{2w_k}\int_{-w_k}^{w_k}f_k(s)\,ds$, item (2) follows from
{eq}`eq-moments-on-a-block`.

The first claims of (3) are the cases of (2) in which the functions are $s$, or $s^2$, and $1$. For the last claim we note that
$n_kt=D_k(t)+x_k(t)+\mathbb{Z}$ and that $D(t)=\beta$ for $\mu_\beta$-almost every $t$. So for almost every $t$

$$
e(nt)=\prod_{k\in I}e(m_kn_kt)=e\Big(\sum_{k\in I}m_k\beta_k\Big)\prod_{k\in I}e(m_kx_k(t)) .
$$

We apply (2) to the functions $f_k(s)=e(m_ks)$ and use that $\frac1{2w}\int_{-w}^we(ms)\,ds=\frac{\sin(2\pi mw)}{2\pi mw}$ for $w>0$ and
every integer $m\neq0$.
:::

The theorem concerns one window at a time, and it gives no lower bound for the growth of the numbers $h(i)$. Its hypothesis can be replaced
by each of the equivalent conditions of {prf:ref}`thm-sidon-tails-interpolation`, for instance by the condition that the Sidon constants of
the tails tend to one. In that form the conclusion rests on {prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.

% history

The multiples of a point of a torus are dense if its coordinates satisfy no integral relation. This theorem of Kronecker of 1884
{cite:p}`Kronecker1884`, which Weyl quoted in 1916 as famous (p. 319 of {cite}`Weyl1916`) ({prf:ref}`prop-kronecker-approximation-tuples`),
says that finite sets of integrally independent points are Kronecker sets. Wik considered in 1964 the corresponding property for infinite
closed sets of real numbers. He called them uniform Kronecker sets. He used the name Kronecker set for the property that $\sup_n|\int
e^{\sqrt{-1}\,nx}\,d\mu(x)|$ is the total variation of $\mu$ for every complex measure $\mu$ on the set (p. 207 of {cite}`Wik1964`), and he
showed that this property does not imply the other one (p. 208 of {cite}`Wik1964`). He constructed perfect uniform Kronecker sets that have
positive Hausdorff measure for a prescribed gauge function $h$ with $h(r)/r\to\infty$ for $r\to0$ (Theorem 1, p. 209 of {cite}`Wik1964`).

Kaufman found in 1967 a proof of such results with Baire's theorem: outside a set of the first category, the $p$ times continuously
differentiable functions on an interval map a certain symmetric perfect set homeomorphically onto a Kronecker set (pp. 185–187 of
{cite}`Kaufman1967`). In 1970 Varopoulos deduced from a theorem of Kaufman of this kind that the circle is the sum of two Kronecker sets
(Lemma 7.2, p. 140 of {cite}`Varopoulos1970`), and Körner constructed many examples of sets on the circle by repeated applications of
Kronecker's theorem. He quotes as well known that the points of a Kronecker set are independent, and that
$\|\mu\|=\limsup_{|n|\to\infty}|\widehat\mu(n)|$ for every complex measure $\mu$ on such a set (Lemma 1.2, p. 220, and Lemma 1.8, pp.
225–226 of {cite}`Korner1970`). The proof of {prf:ref}`prop-kronecker-set-parametrised` is a construction by successive corrections, for
which the corrections are taken from the group of null evaluations.

Neuwirth studied in 1998 the sets of integers whose Sidon constant is asymptotically one, which means that the constants of the tails tend
to one. They are the sets whose characters form a complex metric unconditional basic sequence in the space of continuous functions on the
circle (p. 17 of the arXiv version of {cite}`Neuwirth1998`). He proved that a sequence whose quotients $n_{k+1}/n_k$ tend to infinity has
this property, and that the converse holds if the quotients are integers (Theorem 10.3.1, p. 45 of the arXiv version of
{cite}`Neuwirth1998`). He showed that the property also follows if the characters are uniformly asymptotic to a sequence of independent and
identically distributed random variables (Proposition 12.2.3, p. 49 of the arXiv version of {cite}`Neuwirth1998`), and he asked whether
there is a sequence with this property whose quotients $n_{k+1}/n_k$ are bounded (p. 52 of the arXiv version of {cite}`Neuwirth1998`).

For sets of characters, or of integers, one can also ask for the approximation of all functions of modulus one by the values of the
characters at one point, up to an error $\varepsilon$. Hare and Ramsey attribute this notion to Kahane and the name $\varepsilon$-Kronecker
set to Varopoulos (p. 521 of {cite}`HareRamsey2016`). Graham and Hare note in their book of 2013 the bound $\pi/(q-1)$ for the angle of the
error if the quotients of successive elements of the set are at least $q$ (Proposition 2.2.6, p. 21 of {cite}`GrahamHare2013`). The least
error is called the Kronecker constant of the set, and Hare and Ramsey proved in 2016 a criterion with this constant for Sidon sets
(Definition 2.1 and Theorem 2.2, p. 522 of {cite}`HareRamsey2016`). The numbers $\kappa_k$ in {prf:ref}`thm-sidon-tails-interpolation`(4)
are such least errors for the tails of a sequence, with angles measured as fractions of a full turn.

The results on sequences of this page come from a preprint of Lupini of December 2026, which has not been refereed. It contains the
equivalence of the statements (1), (5), and (6) of {prf:ref}`thm-sidon-tails-interpolation` (Theorem 6.1 of {cite}`LupiniSidon2026`) and
{prf:ref}`thm-kronecker-set-window-moments` (Theorem 6.2 of {cite}`LupiniSidon2026`), with the lemmas on which they rest as parts of the
proofs. The bound for characters of lattices that is used in one implication rests on a covering theorem of Letwin, Reis, and Rothvoss, also
in a preprint of December 2026 that has not been refereed (Theorem 4.1, p. 12 of {cite}`LetwinReisRothvoss2026`). Some proofs differ from
those of the preprint. The finiteness of the subgroups of small determinant in {prf:ref}`lem-scaling-tail-lattices` is derived here from
Minkowski's second theorem in place of an identity for minors. In {prf:ref}`thm-sidon-tails-interpolation` the restriction of the solutions
to a prescribed arc follows from the density of the group of null evaluations, which the preprint uses for
{prf:ref}`thm-kronecker-set-window-moments`, so that no additional frequency has to be adjoined to the sequence. The statements (2), (3),
and (4) of {prf:ref}`thm-sidon-tails-interpolation` are intermediate steps of the proofs, which have been added to the list.

% formalisation-note

A search of Mathlib and Tau Ceti found no Kronecker sets and no asymptotic interpolation property. For one point of the circle, the density
of the multiples is in `Mathlib/Topology/Instances/AddCircle/DenseSubgroup.lean`. The open mapping theorem for topological groups in
`Mathlib/Topology/Algebra/Group/OpenMapping.lean` is stated for groups that are countable unions of compact sets, and so it does not apply
to the evaluation map of {prf:ref}`lem-open-evaluation-map`, whose domain is not such a union.
