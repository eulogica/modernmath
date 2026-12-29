(sec-euler-characteristic)=
# The Euler characteristic

The Euler characteristic of a space is the alternating sum of the ranks of its homology groups. For a finite CW complex it is the number of the cells of even dimension minus the number of the cells of odd dimension, and this number depends only on the homotopy type of the space.

For example, the surface of a cube has $8$ vertices, $12$ edges, and $6$ faces, and $8-12+6=2$. The surface of a tetrahedron gives $4-6+4=2$. Both surfaces are homeomorphic to the sphere $S^2$, whose Euler characteristic is $2$. The torus has the Euler characteristic $0$, so no decomposition of it into cells gives the number $2$.

This page contains the following statements.

* {prf:ref}`def-euler-characteristic` introduces the Euler characteristic of a space and of a pair of spaces. {prf:ref}`prop-euler-characteristic-properties` contains its homotopy invariance, its computation with coefficients in a field, and its behaviour for pairs and unions.
* {prf:ref}`thm-euler-characteristic-cw-complexes` computes it for finite CW complexes by counting cells.
* {prf:ref}`lem-bundles-over-cubes` shows that fibre bundles over discs are trivial, and {prf:ref}`lem-bundles-over-punctured-cells` describes a fibre bundle over a CW complex near a cell. They are used in {prf:ref}`thm-euler-characteristic-fibre-bundles`, which says that the Euler characteristic of a fibre bundle is the product of those of the base and the fibre. {prf:ref}`cor-euler-characteristic-products-coverings` treats products and finite coverings.
* {prf:ref}`ex-euler-characteristics` contains the values for spheres, projective spaces, tori, graphs, lens spaces, and surfaces, and {prf:ref}`cor-euler-polyhedron-formula` is Euler's formula for convex polyhedra.
* {prf:ref}`thm-simplicial-approximation` approximates continuous maps between simplicial complexes by simplicial maps. It is the main step in the proof of the Lefschetz fixed point theorem ({prf:ref}`thm-lefschetz-fixed-point-theorem`), which has consequences for free actions of finite groups ({prf:ref}`cor-free-actions-euler-characteristic`).
* {prf:ref}`thm-euler-characteristic-order-complex` interprets the values of the Möbius function of a partially ordered set as Euler characteristics.

The rank of an abelian group $H$ is the dimension of the vector space $H\otimes_{\mathbb Z}\mathbb Q$. The unit ball and the unit sphere in $\mathbb R^n$ are $D^n$ and $S^{n-1}$, where $S^{-1}=\varnothing$, and $\mathring D^n=D^n\setminus S^{n-1}$. The number of the elements of a finite set $S$ is $|S|$, and $|K|$ is the realisation of a simplicial complex $K$. In a simplicial complex the empty set is not a simplex.

## Definition and cells

:::{prf:definition} Euler characteristic
:label: def-euler-characteristic

A pair of spaces $(X,A)$ is *of finite homological type* if the groups $H_n(X,A;\mathbb Z)$ are finitely generated for all $n$ and zero for all but finitely many $n$. In this case its *Euler characteristic* is the integer

$$
\chi(X,A)=\sum_{n\geq0}(-1)^n\operatorname{rank}H_n(X,A;\mathbb Z).
$$

For $A=\varnothing$ this is the Euler characteristic $\chi(X)$ of the space $X$.
:::

:::{prf:proposition} Properties of the Euler characteristic
:label: prop-euler-characteristic-properties

1. If $X$ and $Y$ are homotopy equivalent and $X$ is of finite homological type, then $Y$ is of finite homological type and $\chi(X)=\chi(Y)$.
1. Let $(X,A)$ be of finite homological type, and let $F$ be a field. The vector spaces $H_n(X,A;F)$ and $H^n(X,A;F)$ have finite dimension, and

   $$
   \chi(X,A)=\sum_{n\geq0}(-1)^n\dim_FH_n(X,A;F)=\sum_{n\geq0}(-1)^n\dim_FH^n(X,A;F).
   $$

1. If two of $A$, $X$, and $(X,A)$ are of finite homological type, then so is the third, and $\chi(X)=\chi(A)+\chi(X,A)$.
1. Let $X=A\cup B$, where $A$ and $B$ are open subsets of $X$ or subcomplexes of a CW complex $X$. If $A$, $B$, and $A\cap B$ are of finite homological type, then so is $X$, and

   $$
   \chi(X)=\chi(A)+\chi(B)-\chi(A\cap B).
   $$
:::

:::{prf:proof}
(1) This holds because $H_n(X;\mathbb Z)\cong H_n(Y;\mathbb Z)$ for all $n$.

(2) We apply the Künneth formula ({prf:ref}`thm-kunneth-formula`(1)) over $\mathbb Z$ to the complex of the singular chains of $(X,A)$ with integral coefficients, which consists of free groups, and to the complex $F$ in degree $0$. This gives exact sequences of vector spaces

$$
0\to H_n(X,A;\mathbb Z)\otimes_{\mathbb Z}F\to H_n(X,A;F)\to\mathrm{Tor}^{\mathbb Z}_1(H_{n-1}(X,A;\mathbb Z),F)\to0.
$$

Let $H_n(X,A;\mathbb Z)$ be the direct sum of $\mathbb Z^{r_n}$ and of cyclic groups of prime power order, and let $t_n$ be the number of the summands whose order is divisible by the characteristic of $F$, where $t_n=0$ if the characteristic is $0$. A cyclic group of order $d$ has the tensor product $F/dF$ with $F$, and its torsion product with $F$ is the group of the $a\in F$ with $da=0$. Both are $F$ if $d$ is divisible by the characteristic of $F$, and both are zero otherwise. Hence $\dim_FH_n(X,A;F)=r_n+t_n+t_{n-1}$. In the alternating sum the numbers $t_n$ cancel. The vector space $H^n(X,A;F)$ is the dual space of $H_n(X,A;F)$ by {prf:ref}`prop-singular-universal-coefficients`(1).

(3) The exact sequence of the pair shows that the third pair is of finite homological type, since subgroups and quotients of finitely generated abelian groups are finitely generated. We regard this sequence as a complex of finitely generated abelian groups with vanishing cohomology. The rank is additive on short exact sequences. So the alternating sum of the ranks is zero by the Euler–Poincaré formula ({prf:ref}`thm-euler-poincare-formula`). The groups $H_n(A;\mathbb Z)$, $H_n(X;\mathbb Z)$, and $H_n(X,A;\mathbb Z)$ follow each other in the sequence, so this sum is $\pm(\chi(A)-\chi(X)+\chi(X,A))$.

(4) There is a Mayer–Vietoris sequence for $A$ and $B$ by {prf:ref}`thm-homology-theory-mayer-vietoris`. For subcomplexes its hypothesis holds by {prf:ref}`lem-homology-theory-cw-excision`. The argument is the same as in (3).
:::

The empty space has the Euler characteristic $0$, and a nonempty contractible space has the Euler characteristic $1$. By (4) the Euler characteristic of a disjoint union of finitely many open subspaces of finite homological type is the sum of their Euler characteristics.

:::{prf:theorem} Euler characteristic of finite CW complexes
:label: thm-euler-characteristic-cw-complexes

Let $X$ be a finite CW complex and $A$ a subcomplex, and let $k_n$ be the number of the $n$-dimensional cells of $X$ that do not belong to $A$. The pair $(X,A)$ is of finite homological type, and

$$
\chi(X,A)=\sum_{n\geq0}(-1)^nk_n.
$$

In particular $\chi(|K|)=\sum_{x\in K}(-1)^{\dim x}$ for every finite abstract simplicial complex $K$.
:::

:::{prf:proof}
By {prf:ref}`thm-homology-theory-cellular`, applied to singular homology with integral coefficients, $H_n(X,A;\mathbb Z)$ is the homology of a chain complex $D$ in which $D_n$ is a free abelian group of rank $k_n$. So these groups are finitely generated, and they are zero if $n$ is larger than the dimension of $X$. By {prf:ref}`thm-euler-poincare-formula` the alternating sums of the ranks of the groups $D_n$ and of their homology groups agree. The realisation of $K$ is a CW complex with one cell of dimension $\dim x$ for every simplex $x$ ({prf:ref}`thm-realisation-simplicial-complex`(3)).
:::

So the alternating sum of the numbers of cells is the same for all decompositions of a space into finitely many cells, and for all homotopy equivalent finite CW complexes. In the notation of {prf:ref}`thm-homology-of-joins`(4) we have $\widetilde\chi(K)=\chi(|K|)-1$ for a finite simplicial complex $K$.

## Fibre bundles, products, and coverings

:::{prf:lemma} Fibre bundles over cubes
:label: lem-bundles-over-cubes

Let $B$ be a space that is homeomorphic to $[0,1]^n$ or $D^n$ for some $n\geq0$. Every fibre bundle $p\colon E\to B$ with fibre $F$ is trivial with fibre $F$.
:::

:::{prf:proof}
We can suppose that $B=[0,1]^n$, since $D^n$ is homeomorphic to $[0,1]^n$. First let $A$ and $A'$ be closed subsets of a space $B'$ with $A\cup A'=B'$, and let $p\colon E\to B'$ be a map that is trivial with fibre $F$ over $A$ and over $A'$. Suppose that there is a continuous map $r\colon A'\to A\cap A'$ with $r(b)=b$ for all $b\in A\cap A'$. We show that $p$ is trivial. Let $h\colon p^{-1}(A)\to A\times F$ and $h'\colon p^{-1}(A')\to A'\times F$ be homeomorphisms over $A$ and $A'$. For $b\in A\cap A'$ let $\theta_b\colon F\to F$ be the homeomorphism with $h(h'^{-1}(b,v))=(b,\theta_b(v))$. The maps $(b,v)\mapsto\theta_b(v)$ and $(b,v)\mapsto\theta_b^{-1}(v)$ are continuous on $(A\cap A')\times F$. So $(b,v)\mapsto(b,\theta_{r(b)}(v))$ is a homeomorphism of $A'\times F$ onto itself. Its composite with $h'$ agrees with $h$ over $A\cap A'$, and both maps together form a homeomorphism $E\to B'\times F$ over $B'$, since $A$ and $A'$ are closed.

Every point of $B$ has an open neighbourhood over which $p$ is trivial. By {prf:ref}`thm-lebesgue-number` there is an integer $N\geq1$ such that $p$ is trivial over each of the cubes

$$
Q_a=\Bigl\{x\in[0,1]^n:\tfrac{a_i}N\leq x_i\leq\tfrac{a_i+1}N\text{ for }i=1,\dots,n\Bigr\},\qquad a\in\{0,\dots,N-1\}^n.
$$

We order the vectors $a$ lexicographically and show by induction that $p$ is trivial over the union of the cubes $Q_{a'}$ with $a'\leq a$. For $a=0$ this is clear. Let $a\neq0$, let $A$ be the union of the cubes $Q_{a'}$ with $a'<a$, and let $I$ be the set of the indices $i$ with $a_i>0$. If $a'<a$ and $i$ is the first index with $a'_i\neq a_i$, then $a'_i<a_i$, so $i\in I$ and $x_i=a_i/N$ for all $x\in Q_{a'}\cap Q_a$. Conversely, let $i\in I$, and let $a'$ arise from $a$ if $a_i$ is replaced by $a_i-1$. Then $a'<a$, and $Q_{a'}$ contains all points $x\in Q_a$ with $x_i=a_i/N$. Hence

$$
A\cap Q_a=\{x\in Q_a:x_i=a_i/N\text{ for some }i\in I\}.
$$

Let $m(x)=\min_{i\in I}(x_i-a_i/N)$ for $x\in Q_a$. The map $r\colon Q_a\to A\cap Q_a$ that subtracts $m(x)$ from the coordinates $x_i$ with $i\in I$ and does not change the other coordinates is continuous, and it is the identity on $A\cap Q_a$. So the first part of the proof applies to $A$ and $A'=Q_a$.
:::

:::{prf:lemma} Fibre bundles over punctured cells
:label: lem-bundles-over-punctured-cells

Let $B$ be a CW complex, $A$ a subcomplex, and $e_1,\dots,e_r$ the cells of $B$ outside $A$, with the characteristic maps $\Phi_i\colon D^{n_i}\to B$. Suppose that the sets $e_1,\dots,e_r$ are open in $B$. Let $U=B\setminus\{\Phi_1(0),\dots,\Phi_r(0)\}$, and let $p\colon E\to B$ be a fibre bundle with fibre $F$.

1. There are continuous maps $\Psi_i\colon D^{n_i}\times F\to E$ that map $\{x\}\times F$ homeomorphically onto the fibre over $\Phi_i(x)$ for every $x\in D^{n_i}$. The map $\Psi_i$ restricts to a homeomorphism of $\mathring D^{n_i}\times F$ onto $p^{-1}(e_i)$.
1. The inclusion $p^{-1}(A)\to p^{-1}(U)$ is a homotopy equivalence.

:::

:::{prf:proof}
(1) By {prf:ref}`lem-bundles-over-cubes` the pullback $\Phi_i^*E\to D^{n_i}$ is trivial. The composite of a homeomorphism $D^{n_i}\times F\to\Phi_i^*E$ over $D^{n_i}$ with the canonical map $\Phi_i^*E\to E$ has the first property. The second property follows because $\Phi_i$ maps $\mathring D^{n_i}$ homeomorphically onto $e_i$.

(2) Let $Y$ be the topological sum of $A$ and of the discs $D^{n_1},\dots,D^{n_r}$, and let $q\colon Y\to B$ be given by the inclusion of $A$ and by the maps $\Phi_i$. The inclusion of the closed set $A$ and the maps $\Phi_i$ are proper by {prf:ref}`prop-proper-map-examples`(1) and (3), since $B$ is a Hausdorff space. A finite union of closed sets is closed, so $q$ is proper as well. Let $\widetilde Y$ be the topological sum of $p^{-1}(A)$ and of the spaces $D^{n_i}\times F$, and let $\widetilde q\colon\widetilde Y\to E$ be given by the inclusion and by the maps $\Psi_i$. This is the canonical map of the pullback of $E$ along $q$. Let $W\subseteq B$ be an open set over which $p$ is trivial. By {prf:ref}`prop-pullback-bundles`(3) the part of $\widetilde q$ over $W$ can be identified with the map

$$
q^{-1}(W)\times F\to W\times F,\qquad(y,v)\mapsto(q(y),v).
$$

For every space $Z$ its product with $\mathrm{id}_Z$ is closed, because $q$ is proper. Since the sets $p^{-1}(W)$ form an open covering of $E$, the map $\widetilde q\times\mathrm{id}_Z$ is closed. In particular $\widetilde q\times\mathrm{id}_{[0,1]}$ is a closed continuous surjection onto $E\times[0,1]$, and so is its restriction to the inverse image of $p^{-1}(U)\times[0,1]$ as a map to this set. Hence this restriction is a quotient map.

For $x\in D^{n_i}\setminus\{0\}$ and $s\in[0,1]$ let $\rho_s(x)=(1-s+s/|x|)x$. The part of $\widetilde Y$ over $U$ consists of $p^{-1}(A)$ and of the sets $(D^{n_i}\setminus\{0\})\times F$. It has the homotopy that is constant on $p^{-1}(A)$ and maps $((x,v),s)$ to $(\rho_s(x),v)$. This homotopy is compatible with $\widetilde q$. To see this, we first show that $\Phi_i(S^{n_i-1})\subseteq A$. Otherwise some $x$ with $|x|=1$ is mapped into a cell $e_j$. The set $\Phi_i^{-1}(e_j)$ is open and contains $x$, so it contains points of the open disc, and $e_i=e_j$. But $\Phi_i$ maps $S^{n_i-1}$ into the complement of $e_i$. Now $\widetilde q$ is injective on the union of the sets $(\mathring D^{n_i}\setminus\{0\})\times F$, the image of this union is disjoint from $p^{-1}(A)$, and the points $(x,v)$ with $|x|=1$ do not move. So we obtain a continuous homotopy $p^{-1}(U)\times[0,1]\to p^{-1}(U)$ that starts with the identity, is constant on $p^{-1}(A)$, and ends with a map to $p^{-1}(A)$.
:::

:::{prf:theorem} Euler characteristic of fibre bundles
:label: thm-euler-characteristic-fibre-bundles

Let $B$ be a finite CW complex, let $F$ be a space of finite homological type, and let $p\colon E\to B$ be a fibre bundle with fibre $F$. Then $E$ is of finite homological type, and

$$
\chi(E)=\chi(B)\,\chi(F).
$$
:::

:::{prf:proof}
*Products with spheres.* We show first that $\chi(S^m\times F)=(1+(-1)^m)\chi(F)$ for $m\geq-1$. For $m=-1$ the space is empty. For $m\geq0$ let $u=(0,\dots,0,1)\in S^m$. The open sets $(S^m\setminus\{u\})\times F$ and $(S^m\setminus\{-u\})\times F$ are homotopy equivalent to $F$, and their intersection is homotopy equivalent to $S^{m-1}\times F$. So {prf:ref}`prop-euler-characteristic-properties`(4) gives $\chi(S^m\times F)=2\chi(F)-\chi(S^{m-1}\times F)$, and the assertion follows by induction.

*Induction on the number of cells.* For a set $T\subseteq B$ let $E_T=p^{-1}(T)$. If $B$ is empty, then $E$ is empty and the assertion holds. Otherwise let $e$ be a cell of $B$ of the largest dimension $n$ that occurs, with the characteristic map $\Phi\colon D^n\to B$. The union $A$ of the other cells is a subcomplex. By induction $E_A$ is of finite homological type and $\chi(E_A)=\chi(A)\chi(F)$. The set $e=\Phi(\mathring D^n)$ is open in $B$. Let $U=B\setminus\{\Phi(0)\}$. Then $E$ is the union of the open sets $E_e$ and $E_U$. By {prf:ref}`lem-bundles-over-punctured-cells` the space $E_U$ is homotopy equivalent to $E_A$, and there are homeomorphisms

$$
\mathring D^n\times F\to E_e\qquad\text{and}\qquad(\mathring D^n\setminus\{0\})\times F\to E_e\cap E_U.
$$

So $E_e$ is homotopy equivalent to $F$, and $E_e\cap E_U$ is homotopy equivalent to $S^{n-1}\times F$. By {prf:ref}`prop-euler-characteristic-properties`(4) the space $E$ is of finite homological type, and

$$
\chi(E)=\chi(E_U)+\chi(E_e)-\chi(E_e\cap E_U)=\chi(A)\chi(F)+\chi(F)-(1+(-1)^{n-1})\chi(F).
$$

This is $(\chi(A)+(-1)^n)\chi(F)$, and $\chi(A)+(-1)^n=\chi(B)$ by {prf:ref}`thm-euler-characteristic-cw-complexes`.
:::

The fibre bundle in this theorem need not be orientable in any sense. For example, the Klein bottle is the total space of a fibre bundle over the circle with the circle as its fibre, and its Euler characteristic is $0$.

:::{prf:corollary} Products and finite coverings
:label: cor-euler-characteristic-products-coverings

Let $X$ be a finite CW complex.

1. If $Y$ is a space of finite homological type, then so is $X\times Y$, and $\chi(X\times Y)=\chi(X)\chi(Y)$.
1. If $E\to X$ is a covering map with $d$ sheets over every point, where $d$ is finite, then $\chi(E)=d\,\chi(X)$.

:::

:::{prf:proof}
The projection $X\times Y\to X$ is a fibre bundle with fibre $Y$. A covering map with $d$ sheets over every point is a fibre bundle whose fibre is a discrete space with $d$ points, and the Euler characteristic of this space is $d$.
:::

If $Y$ is a finite CW complex, both assertions can also be proved by counting. The cells of $X\times Y$ are the products of the cells, and a covering space with $d$ sheets has $d$ cells over every cell of $X$ ({prf:ref}`thm-coverings-of-cw-complexes`(2)).

:::{prf:example} Euler characteristics of some spaces
:label: ex-euler-characteristics

1. The sphere $S^n$ has the Euler characteristic $1+(-1)^n$ by {prf:ref}`prop-homology-spheres`. A finite graph with $V$ vertices and $E$ edges has the Euler characteristic $V-E$.
1. We have $\chi(X\times S^1)=0$ for every finite CW complex $X$. So all tori $(S^1)^n$ with $n\geq1$ have the Euler characteristic $0$.
1. The *complex projective space* $\mathbb{CP}^n$ is the quotient space of $S^{2n+1}=\{z\in\mathbb C^{n+1}:|z|=1\}$ in which $z$ and $uz$ are identified for all $u\in\mathbb C$ with $|u|=1$. The class of $z$ is written $[z]$. The map $z\mapsto(z_i\overline{z_j})_{i,j}$ induces a continuous injective map from $\mathbb{CP}^n$ to the space of matrices. So $\mathbb{CP}^n$ is a compact Hausdorff space. For $0\leq k\leq n$ let

   $$
   \Phi_k\colon D^{2k}\to\mathbb{CP}^n,\qquad\Phi_k(z_1,\dots,z_k)=\bigl[z_1,\dots,z_k,\sqrt{1-|z|^2},0,\dots,0\bigr],
   $$

   where $D^{2k}$ is the unit ball of $\mathbb C^k$. The restriction of $\Phi_k$ to $\mathring D^{2k}$ is a homeomorphism onto the set of the classes whose last nonzero coordinate has the index $k+1$. The sphere $S^{2k-1}$ is mapped to classes whose last nonzero coordinate has a smaller index. By {prf:ref}`prop-finite-cw-complexes`(3) $\mathbb{CP}^n$ is a finite CW complex with one cell in each of the dimensions $0,2,\dots,2n$. So $\chi(\mathbb{CP}^n)=n+1$.
   
   With real numbers instead of complex numbers the same formulas show that $\mathbb{RP}^n$ is a finite CW complex with one cell in each of the dimensions $0,1,\dots,n$. So $\chi(\mathbb{RP}^n)=\frac12(1+(-1)^n)$. This agrees with the covering map $S^n\to\mathbb{RP}^n$ with two sheets.
1. Let $m,n\geq1$, and let the group $\mu_m$ of the $m$-th roots of unity act on $S^{2n-1}\subseteq\mathbb C^n$ by multiplication. The *lens space* $L=S^{2n-1}/\mu_m$ is the total space of a fibre bundle over $\mathbb{CP}^{n-1}$ with the fibre $S^1$. Over the set of the classes $[z]$ with $z_i\neq0$ a local trivialisation maps the class of $z$ in $L$ to $([z],(z_i/|z_i|)^m)$. So $\chi(L)=n\cdot0=0$.
1. The closed orientable surface $M_g$ of genus $g\geq1$ and the closed non-orientable surface $N_g$ of genus $g\geq1$ ({prf:ref}`ex-fundamental-groups-of-surfaces`) have one cell of dimension $0$, one cell of dimension $2$, and $2g$ and $g$ cells of dimension $1$, respectively. So

   $$
   \chi(M_g)=2-2g,\qquad\chi(N_g)=2-g.
   $$

   This is also true for $M_0=S^2$. If there is a covering map $M_h\to M_g$ with $d$ sheets, then $h-1=d(g-1)$.

:::

:::{prf:corollary} Euler's formula for polyhedra
:label: cor-euler-polyhedron-formula

Let $d\geq1$, and let $P\subseteq\mathbb R^d$ be a bounded set with nonempty interior that is the intersection of finitely many closed half-spaces $\{x:f_i(x)\leq c_i\}$, where $f_1,\dots,f_m$ are nonzero linear functions. For $x\in P$ let $I(x)=\{i:f_i(x)=c_i\}$. The *open faces* of $P$ are the nonempty sets $e_I=\{x\in P:I(x)=I\}$. The dimension of $e_I$ is the dimension of the affine subspace $A_I=\{x\in\mathbb R^d:f_i(x)=c_i\text{ for all }i\in I\}$. Let $k_n$ be the number of the open faces of dimension $n$.

1. The open faces are the cells of a CW complex with the underlying space $P$, and

   $$
   \sum_{n=0}^{d-1}(-1)^nk_n=1-(-1)^d.
   $$

1. If $d=3$, and $P$ has $V$ vertices, $E$ edges, and $F$ faces, that is, open faces of the dimensions $0$, $1$, and $2$, then $V-E+F=2$.
1. Suppose that $d=3$, that the closure of every face of $P$ is a polygon with $p$ edges, and that every vertex belongs to the closures of exactly $q$ edges. Then $(p,q)$ is one of the pairs $(3,3)$, $(4,3)$, $(3,4)$, $(5,3)$, and $(3,5)$. The number of the edges is $6$, $12$, $12$, $30$, and $30$, respectively.

:::

:::{prf:proof}
(1) The set $P$ is the disjoint union of the finitely many open faces. The open face $e_I$ consists of the points $x\in A_I$ with $f_j(x)<c_j$ for all $j\notin I$. So it is a bounded convex open subset of $A_I$. If $x\in e_I$ and $y\in A_I\cap P$, then all points of the segment from $x$ to $y$ except possibly $y$ belong to $e_I$. Hence the closure of $e_I$ is $A_I\cap P$, which is the union of $e_I$ and of the open faces $e_J$ with $I\subsetneq J$. For such a $J$ and $j\in J\setminus I$ the function $f_j$ has the value $c_j$ on $A_J$ but not on $A_I$. So $A_J$ has a smaller dimension than $A_I$. The closure of a nonempty bounded convex open subset of an affine space of dimension $n$ is homeomorphic to $D^n$, and the set corresponds to $\mathring D^n$. So the open faces are the cells of a finite CW complex with the space $P$ ({prf:ref}`prop-finite-cw-complexes`(3)). The interior of $P$ is $e_\varnothing$, and it is the only cell of dimension $d$, since $A_I\neq\mathbb R^d$ for $I\neq\varnothing$. The space $P$ is convex, hence contractible. So $\sum_{n=0}^dk_n(-1)^n=\chi(P)=1$ with $k_d=1$.

(2) This is (1) for $d=3$.

(3) The closure of an edge is a segment whose two end points are vertices. So $qV=2E$. We use that a polygon has at least three edges and at least three vertices. In particular $p\geq3$. We show that every edge $e$ belongs to the closures of exactly two faces, which gives $pF=2E$. Let $x\in e$ and $I=I(x)$, and let $H$ be the plane through $x$ that is orthogonal to $e$. Near $x$ the set $P$ is given by the inequalities $f_i\leq c_i$ with $i\in I$. These functions are constant in the direction of $e$, and $x$ is the only point of $H$ in which all of them have the value $c_i$. So near $x$ the set $P\cap H$ agrees with a closed convex cone in $H$ with the apex $x$ and with nonempty interior. This cone does not contain a line through $x$, since on such a line all functions $f_i$ with $i\in I$ would be constant. Hence its boundary consists of two rays that do not lie on a line. An open face different from $e$ whose closure contains $e$ is the interior of $P$ or a face, and it meets $H$ near $x$ in the interior of the cone or in one of the two rays without $x$. So there are exactly two such faces.

Let $v$ be a vertex and $I=I(v)$, and let $C$ be the set of the $u\in\mathbb R^3$ with $f_i(u)\leq0$ for all $i\in I$. Then $C$ has a nonempty interior, and near $v$ the set $P$ agrees with $v+C$. Let $f=\sum_{i\in I}f_i$. If $u\in C$ and $f(u)=0$, then $f_i(u)=0$ for all $i\in I$, and $u=0$. So $f$ is negative on $C\setminus\{0\}$, and $Q=\{u\in C:f(u)=-1\}$ is a compact convex set with nonempty interior in the plane $\{f=-1\}$. It is a polygon. The points $v+su$ with small $s>0$ belong to an edge of $P$ if and only if $u$ is a vertex of $Q$. So the number $q$ of the edges at $v$ is the number of the vertices of $Q$. So $q\geq3$. By (2) we have $\frac{2E}q-E+\frac{2E}p=2$, that is,

$$
\frac1p+\frac1q=\frac12+\frac1E.
$$

So $\frac1p+\frac1q>\frac12$, which is equivalent to $(p-2)(q-2)<4$. This leaves the pairs in the assertion, and the equation determines $E$.
:::

All five pairs occur. The regular tetrahedron belongs to $(3,3)$, the cube to $(4,3)$, the octahedron to $(3,4)$, the dodecahedron to $(5,3)$, and the icosahedron to $(3,5)$.

## Simplicial approximation and fixed points

Let $K$ be an abstract simplicial complex. We write $K^{(0)}=K$, and $K^{(m+1)}$ for the barycentric subdivision of $K^{(m)}$. The homeomorphisms of {prf:ref}`thm-barycentric-subdivision` have the composite

$$
h_m\colon|K^{(m)}|\to|K|.
$$

If $K$ is finite, we regard $|K|$ as a subset of the vector space $\mathbb R^{V(K)}$ with the Euclidean metric. Its topology is the subspace topology, since $|K|$ is compact.

:::{prf:theorem} Simplicial approximation
:label: thm-simplicial-approximation

Let $K$ be a finite abstract simplicial complex.

1. For every $\varepsilon>0$ there is an $m_0$ such that for all $m\geq m_0$ and all simplices $c$ of $K^{(m)}$ the set $h_m(|c|)$ has a diameter less than $\varepsilon$.
1. Let $L$ be an abstract simplicial complex and $f\colon|K|\to|L|$ a continuous map. For all sufficiently large $m$ there is a simplicial map $g\colon K^{(m)}\to L$ such that for every $t\in|K^{(m)}|$ the points $f(h_m(t))$ and $|g|(t)$ belong to a common set $|x|$ with $x\in L$. For every such $g$ the map $|g|$ is homotopic to $f\circ h_m$.

:::

:::{prf:proof}
(1) Let $N$ be the largest dimension of a simplex of $K$. The map $h_m$ is affine on $|c|$ for every simplex $c$ of $K^{(m)}$, by induction on $m$, because the homeomorphism of {prf:ref}`thm-barycentric-subdivision` is affine on the simplices and maps each of them into the realisation of one simplex. So $h_m(|c|)$ is the convex hull of the images of the vertices of $c$, and its diameter is the largest distance of two such images. Let $\delta_m$ be the maximum of these diameters. Let $x\subsetneq y$ be simplices of $K^{(m)}$ with $r$ and $s$ elements, and let $b_x$ and $b_y$ be the images of their barycentres under $h_m$. They are the mean values of the images $\bar u$ of the vertices $u$, so

$$
b_y-b_x=\frac1{rs}\sum_{v\in y}\sum_{u\in x}(\bar v-\bar u).
$$

The $r$ summands with $u=v$ are zero, and the others have a norm of at most $\delta_m$. So $|b_y-b_x|\leq\frac{rs-r}{rs}\delta_m\leq\frac N{N+1}\delta_m$, because $s\leq N+1$. The vertices of a simplex of $K^{(m+1)}$ are the barycentres of simplices of $K^{(m)}$ that form a chain. Hence $\delta_{m+1}\leq\frac N{N+1}\delta_m$, and $\delta_m\to0$.

(2) By {prf:ref}`prop-nerve-of-coverings`(1) the open stars $\operatorname{st}(w)$ of the vertices $w$ of $L$ form an open covering of $|L|$. By {prf:ref}`thm-lebesgue-number` there is an $\varepsilon>0$ such that every subset of $|K|$ with a diameter less than $\varepsilon$ is mapped by $f$ into one of the sets $\operatorname{st}(w)$. Choose $m$ such that all sets $h_m(|c|)$ have diameters less than $\varepsilon/2$. For a vertex $v$ of $K^{(m)}$ let $T_v$ be the union of the sets $|c|$ for the simplices $c$ that contain $v$. All points of $h_m(T_v)$ have a distance less than $\varepsilon/2$ from the image of $v$, and $T_v$ is compact, so $h_m(T_v)$ has a diameter less than $\varepsilon$. Hence we can choose a vertex $g(v)$ of $L$ with $f(h_m(T_v))\subseteq\operatorname{st}(g(v))$.

Let $t\in|K^{(m)}|$, let $c$ be the support of $t$, and let $x$ be the support of $f(h_m(t))$. For $v\in c$ we have $t\in T_v$, so $f(h_m(t))\in\operatorname{st}(g(v))$, that is, $g(v)\in x$. Hence $g(c)\subseteq x$ is a simplex of $L$. Since every simplex $c$ is the support of a point, $g$ is a simplicial map. Moreover $|g|(t)$ has the support $g(c)$, so it belongs to $|x|$.

Now let $g$ be any simplicial map with the property in (2), and let $H(t,r)=(1-r)f(h_m(t))+r|g|(t)$. This point belongs to $|x|$ if $x$ is a simplex such that $|x|$ contains $f(h_m(t))$ and $|g|(t)$. The images of $f\circ h_m$ and $|g|$ are compact. So there is a finite set $W$ of vertices of $L$ that contains the supports of all points of these images ({prf:ref}`thm-realisation-simplicial-complex`(3) and {prf:ref}`prop-cw-basic`(2)). Let $L_0$ be the finite subcomplex of the simplices of $L$ whose vertices belong to $W$. The support of $H(t,r)$ is a subset of $x$ and of $W$, so $H(t,r)\in|L_0|$. On $|L_0|$ the topology is the subspace topology of $\mathbb R^{V(L_0)}$, so $H$ is continuous.
:::

:::{prf:theorem} Lefschetz fixed point theorem
:label: thm-lefschetz-fixed-point-theorem

Let $X$ be a space of finite homological type and $f\colon X\to X$ a continuous map. Let

$$
L(f)=\sum_{n\geq0}(-1)^n\operatorname{tr}\bigl(f_*\mid H_n(X;\mathbb Q)\bigr).
$$

Suppose that $X$ is homeomorphic to $|K|$ for a finite abstract simplicial complex $K$.

1. If $f$ has no fixed point, then $L(f)=0$.
1. If $f$ is homotopic to the identity and has no fixed point, then $\chi(X)=0$.
1. If $X$ is not empty, $H_0(X;\mathbb Q)\cong\mathbb Q$, and $H_n(X;\mathbb Q)=0$ for $n\geq1$, then every continuous map $X\to X$ has a fixed point. In particular this holds if $X$ is contractible.

:::

:::{prf:proof}
(1) We may assume that $X=|K|$ and that $X$ is not empty. Let $d$ be the Euclidean metric, and let $\gamma$ be the minimum of the continuous function $t\mapsto d(t,f(t))$ on the compact space $|K|$, which is positive. By {prf:ref}`thm-simplicial-approximation`(1) there is an $m$ such that the sets $h_m(|x|)$ for the simplices $x$ of $J=K^{(m)}$ have diameters less than $\gamma/2$. Let $f'=h_m^{-1}\circ f\circ h_m$, which is a continuous map $|J|\to|J|$ with $L(f')=L(f)$. By part (2) of the same theorem there are an $l$ and a simplicial map $g\colon J^{(l)}\to J$ such that the map $\varphi=|g|\circ h_l^{-1}\colon|J|\to|J|$, where $h_l\colon|J^{(l)}|\to|J|$, is homotopic to $f'$ and has the property that for every $s\in|J|$ the points $f'(s)$ and $\varphi(s)$ belong to $|x|$ for some $x\in J$. Homotopic maps induce the same homomorphisms on homology, so $L(f)=L(\varphi)$.

We show that $\varphi(|x|)\cap|x|=\varnothing$ for every simplex $x$ of $J$. Otherwise there is an $s\in|x|$ with $\varphi(s)\in|x|$. Then $d(h_m(s),h_m(\varphi(s)))<\gamma/2$ and $d(h_m(\varphi(s)),h_m(f'(s)))<\gamma/2$. Since $h_m(f'(s))=f(h_m(s))$, the distance of $h_m(s)$ from its image under $f$ is less than $\gamma$, which is a contradiction.

Let $J_n$ be the subcomplex of $J$ of the simplices of dimension at most $n$. By {prf:ref}`thm-barycentric-subdivision` the map $h_l$ maps $|(J_n)^{(l)}|$ onto $|J_n|$. All simplices of $(J_n)^{(l)}$ have dimension at most $n$, since a chain of simplices of dimension at most $n$ has at most $n+1$ elements. So $g$ maps them to simplices of $J_n$, and $\varphi(|J_n|)\subseteq|J_n|$. Let

$$
D_n=H_n(|J_n|,|J_{n-1}|;\mathbb Q).
$$

By {prf:ref}`thm-homology-theory-cellular` these vector spaces form a chain complex whose homology is $H_n(|J|;\mathbb Q)$, and $\varphi$ induces a chain map $\varphi_*$ of this complex that corresponds to $\varphi_*$ on the homology. The finite-dimensional vector spaces over $\mathbb Q$ with an endomorphism form an abelian category, and the trace is additive on its short exact sequences. So {prf:ref}`thm-euler-poincare-formula` gives

$$
L(\varphi)=\sum_{n\geq0}(-1)^n\operatorname{tr}(\varphi_*\mid D_n).
$$

We show that all these traces are zero. For a simplex $x$ of dimension $n$ let $\partial|x|$ be the union of the sets $|y|$ with $y\subsetneq x$, and let $\epsilon_x\in D_n$ be the image of a generator of $H_n(|x|,\partial|x|;\mathbb Q)\cong\mathbb Q$. By {prf:ref}`prop-homology-theory-cells` the elements $\epsilon_x$ form a basis of $D_n$. Let $Y_x$ be the union of the sets $|y|$ for all simplices $y\neq x$ of $J_n$. By the same proposition the homomorphism

$$
\pi_x\colon D_n\to H_n(|J_n|,Y_x;\mathbb Q)\cong\mathbb Q
$$

maps $\epsilon_x$ to a generator. For $y\neq x$ we have $|y|\subseteq Y_x$, so $\pi_x(\epsilon_y)$ is the image of an element of $H_n(Y_x,Y_x;\mathbb Q)=0$. Hence the coefficient of $\epsilon_x$ in an element $a$ of $D_n$ is zero if and only if $\pi_x(a)=0$. Since $\varphi(|x|)$ is contained in $|J_n|$ and disjoint from $|x|$, it is contained in $Y_x$. So $\pi_x(\varphi_*(\epsilon_x))=0$ for the same reason, and all diagonal entries of the matrix of $\varphi_*$ on $D_n$ are zero.

(2) In this case $L(f)=L(\mathrm{id}_X)=\sum_n(-1)^n\dim H_n(X;\mathbb Q)=\chi(X)$ by {prf:ref}`prop-euler-characteristic-properties`(2). So the assertion follows from (1).

(3) The space $X$ is path-connected by {prf:ref}`prop-singular-homology-components`, so every continuous map $f\colon X\to X$ induces the identity on $H_0(X;\mathbb Q)$, and $L(f)=1$.
:::

If $X$ is a finite CW complex, then $L(f)$ is the Lefschetz number of {prf:ref}`def-lefschetz-number`, where the cellular chain complex is that of {prf:ref}`thm-homology-theory-cellular` for singular homology with integral coefficients. By (3) every continuous map $D^n\to D^n$ has a fixed point, which generalises {prf:ref}`thm-brouwer-disc` to all dimensions. The compactness of $X$ cannot be omitted. The translation $t\mapsto t+1$ of $\mathbb R$ has no fixed point.

:::{prf:corollary} Free actions of finite groups
:label: cor-free-actions-euler-characteristic

1. Let $X$ be homeomorphic to $|K|$ for a finite abstract simplicial complex $K$, and let a finite group $G$ act on $X$ by homeomorphisms such that no $g\neq1$ has a fixed point. Then $\chi(X)$ is divisible by the order of $G$.
1. If a finite group acts in this way on a sphere $S^n$ of even dimension, then its order is at most $2$.

:::

:::{prf:proof}
(1) Let $V_n=H_n(X;\mathbb Q)$. The group $G$ acts on $V_n$ by linear maps $g_*$. The map $P_n=\frac1{|G|}\sum_{g\in G}g_*$ is a projection of $V_n$ onto the subspace $V_n^G$ of the elements that are fixed by $G$, so its trace is $\dim V_n^G$. By {prf:ref}`thm-lefschetz-fixed-point-theorem`(1) we have $L(g)=0$ for $g\neq1$. Hence

$$
\chi(X)=L(\mathrm{id}_X)=\sum_{g\in G}L(g)=|G|\sum_{n\geq0}(-1)^n\dim V_n^G.
$$

(2) The sphere $S^n$ is homeomorphic to the realisation of the boundary of a simplex of dimension $n+1$, and $\chi(S^n)=2$ for even $n$.
:::

The antipodal map gives a free action of a group of order $2$ on every sphere. On $S^{2n-1}$ the group of the $m$-th roots of unity acts freely for every $m$ by {prf:ref}`ex-euler-characteristics`(4). For finite free $G$-CW complexes the statement (1) is the case of the identity map in {prf:ref}`thm-equivariant-lefschetz`.

## Order complexes and the Möbius function

:::{prf:theorem} Euler characteristic of an order complex
:label: thm-euler-characteristic-order-complex

1. Let $P$ be a locally finite partially ordered set, and let $a<b$ be elements of $P$. Let $\operatorname{Ch}(a,b)$ be the order complex of the set $\{c\in P:a<c<b\}$. Then

   $$
   \mu(a,b)=\chi(|\operatorname{Ch}(a,b)|)-1.
   $$

1. Let $K$ be a finite abstract simplicial complex, and let $P$ be the set of the simplices of $K$, ordered by inclusion, with an additional least element $\hat0$ and an additional greatest element $\hat1$. Then $\mu(\hat0,\hat1)=\chi(|K|)-1$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-hall-moebius-chains` we have $\mu(a,b)=\sum_{k\geq0}(-1)^kn_k$, where $n_k$ is the number of the sequences $a=c_0<c_1<\dots<c_k=b$. Here $n_0=0$ and $n_1=1$. For $k\geq2$ these sequences correspond to the sets $\{c_1,\dots,c_{k-1}\}$, which are the simplices of $\operatorname{Ch}(a,b)$ of dimension $k-2$. So the sum is $-1+\sum_x(-1)^{\dim x}$ over the simplices $x$ of $\operatorname{Ch}(a,b)$, and this is $\chi(|\operatorname{Ch}(a,b)|)-1$ by {prf:ref}`thm-euler-characteristic-cw-complexes`.

(2) The order complex of the set of the simplices of $K$ is the barycentric subdivision of $K$, and its realisation is homeomorphic to $|K|$ by {prf:ref}`thm-barycentric-subdivision`. So (2) is a case of (1).
:::

For example, let $P$ be the set of all subsets of a set with $n\geq1$ elements. The simplices of the boundary of a simplex of dimension $n-1$ are the subsets different from the empty set and the whole set. The realisation of this boundary is homeomorphic to $S^{n-2}$, whose Euler characteristic is $1+(-1)^n$. So the least and the greatest element of $P$ have the value $\mu=(-1)^n$. If the set $\{c:a<c<b\}$ has a least or a greatest element, then its order complex is a cone and $\mu(a,b)=0$.

% history

According to Wilson, Euler stated the formula $V-E+F=2$ for polyhedra in a letter to Goldbach in
1750. Two years later he produced a proof that had a gap, and Legendre gave a valid proof in 1794.
Cauchy proved the formula in 1813 by topological arguments. Lhuilier found polyhedra for which it
is false. He obtained the number $0$ for polyhedra in the form of a ring, and the number $2-2g$
for polyhedral surfaces with $g$ tunnels (pp. 515–516 of {cite}`Wilson1999`). For surfaces whose
edges and faces can be curved, Burde and Zieschang call the proof of von Staudt the first
satisfactory one. They also report that Descartes had already found a theorem on the angles of a
polyhedron from which Euler's formula can be derived, that Cayley and Listing in 1861 and Jordan
in 1866 recognised its topological nature, and that Schläfli extended it in 1852 to convex
polytopes of all dimensions, with gaps in the formulation (p. 104 of {cite}`BurdeZieschang1999`).
The connection with homology goes back to Poincaré, as tom Dieck notes (p. 310 of
{cite}`tomDieck2008`). The proof of Euler's formula in {prf:ref}`cor-euler-polyhedron-formula`
uses the solid polyhedron and not its surface, so that it works in all dimensions with the
contractibility of convex sets as the only topological input.

R. F. Brown describes how Lefschetz found his fixed point formula for manifolds in the years from
1923 on, and that Hopf proved the theorem for finite polyhedra in 1929 by a simplicial
approximation that moves every simplex away from itself {cite:p}`Brown1999FixedPoint`. The proof
of {prf:ref}`thm-lefschetz-fixed-point-theorem` is of this kind. It follows Hatcher's book
{cite:p}`Hatcher2002`, and so does the proof of {prf:ref}`thm-simplicial-approximation`. Similar
proofs are in the books of Spanier {cite:p}`Spanier1966` and of Munkres, Krantz, and Parks
{cite:p}`MunkresKrantzParks2025`. Spanier derives the multiplicativity of the Euler characteristic
for fibrations from a spectral sequence. The elementary proof of
{prf:ref}`thm-euler-characteristic-fibre-bundles` works cell by cell and needs no condition on the
action of the fundamental group of the base. The triviality of fibre bundles over discs is a
special case of a theorem on bundles over contractible spaces, which is proved in Husemoller's
book {cite:p}`Husemoller1994`.

The formula for the Möbius function by chains is due to P. Hall {cite:p}`HallP1936`. Björner
writes that the relation between Möbius functions and topology was pointed out by Rota in 1964
{cite:p}`Rota1964` and by Folkman in 1966 {cite:p}`Bjorner1995`.

% formalisation-note

In Mathlib, the Euler characteristics of a chain complex and of its homology are defined by Jesse Alama in the file `EulerCharacteristic.lean` of the folder `Algebra/Homology`. The Euler characteristic of spaces is treated in Tau Ceti, by the Tau Ceti contributors, for spaces that are homotopy equivalent to finite CW complexes. It is in the folder `Cellular/EulerCharacteristic` of `TauCeti/AlgebraicTopology`. Simplicial approximation is in the folder `SimplicialComplex`, in the files `Subdivision/Iterated/Basic.lean` and `Realization/SimplicialApproximation.lean`, and the Lefschetz fixed point theorem is in the folder `Singular/LefschetzNumber`. {prf:ref}`lem-bundles-over-cubes` was found only for intervals, in Mathlib, and for vector bundles, in Tau Ceti. The formula for fibre bundles, the polyhedron formula, the statement on free actions, and the formula for order complexes were not found in Mathlib or in Tau Ceti at the commits used here.
