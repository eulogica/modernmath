(sec-cup-and-cap-products)=
# Cup and cap products

The cup product makes the singular cohomology of a space with coefficients in a commutative ring into a graded ring, and the cap product lets this ring act on the homology of the space. The ring can distinguish spaces whose homology groups are isomorphic.

For example, the torus $S^1\times S^1$ and the wedge $S^1\vee S^1\vee S^2$ have isomorphic homology groups. On the torus two classes of degree $1$ have a product that generates the cohomology of degree $2$. On the wedge all such products are zero. So the two spaces are not homotopy equivalent.

This page contains the following statements.

* {prf:ref}`def-cup-product` introduces the cup product. {prf:ref}`prop-cohomology-ring` and {prf:ref}`thm-cup-product-graded-commutative` say that cohomology is a graded ring that is commutative up to sign. {prf:ref}`prop-relative-cup-products` treats products of relative classes, and {prf:ref}`prop-cup-length` uses them to bound the number of factors of a nonzero product.
* {prf:ref}`def-cap-product` and {prf:ref}`prop-cap-product-rules` contain the cap product and its rules.
* {prf:ref}`def-cohomology-cross-product` introduces the cross product. The Leray–Hirsch theorem ({prf:ref}`thm-leray-hirsch`) computes the cohomology of certain fibre bundles, and the Künneth formula ({prf:ref}`thm-kunneth-formula-cohomology`) is the case of a product. {prf:ref}`ex-cohomology-rings-tori` contains tori and products of spheres.
* {prf:ref}`thm-simplicial-cup-product` computes cup products in simplicial complexes. {prf:ref}`ex-cohomology-rings-surfaces` contains the cohomology rings of the closed surfaces.
* {prf:ref}`thm-cohomology-projective-spaces` determines the cohomology rings of projective spaces, and {prf:ref}`thm-cohomology-projective-bundles` those of projective bundles.

Throughout, $R$ is a commutative ring with identity. Singular chains and cochains have coefficients in $R$ unless other coefficients are given, and we use the notation of [](#sec-singular-homology). The coboundary $\delta\varphi$ of a cochain $\varphi$ is $\varphi\circ d$, without a sign. For a singular $n$-simplex $\sigma$ and $0\leq p\leq n$ let

$$
\sigma_{\leq p}\colon\Delta^p\to X\qquad\text{and}\qquad\sigma_{\geq p}\colon\Delta^{n-p}\to X
$$

be the composites of $\sigma$ with the affine maps that send the vertices $e_0,\dots,e_p$ of $\Delta^p$ to $e_0,\dots,e_p$ and the vertices $e_0,\dots,e_{n-p}$ of $\Delta^{n-p}$ to $e_p,\dots,e_n$. They are the *front face* and the *back face* of $\sigma$ at the vertex $e_p$. The value of a cochain $\varphi$ of degree $n$ on a chain $c$ of degree $n$ is written $\langle\varphi,c\rangle$, and the same notation is used for cohomology and homology classes. We write $|S|$ for the number of the elements of a finite set $S$.

## Cup products

:::{prf:definition} Cup product
:label: def-cup-product

Let $X$ be a topological space, $\varphi\in C^p(X;R)$, and $\psi\in C^q(X;R)$. The *cup product* $\varphi\cup\psi\in C^{p+q}(X;R)$ is the cochain with

$$
(\varphi\cup\psi)(\sigma)=\varphi(\sigma_{\leq p})\,\psi(\sigma_{\geq p})
$$

for every singular $(p+q)$-simplex $\sigma$ in $X$. The cochain $1\in C^0(X;R)$ has the value $1$ on every singular $0$-simplex.
:::

:::{prf:proposition} Cohomology ring
:label: prop-cohomology-ring

Let $X$ be a topological space.

1. The cup product of cochains is bilinear and associative, and $1\cup\varphi=\varphi=\varphi\cup1$. If $\varphi$ has degree $p$, then

   $$
   \delta(\varphi\cup\psi)=\delta\varphi\cup\psi+(-1)^p\varphi\cup\delta\psi.
   $$

1. The rule $[\varphi]\cup[\psi]=[\varphi\cup\psi]$ makes $H^*(X;R)=\bigoplus_{n\geq0}H^n(X;R)$ into an $\mathbb N$-graded algebra over $R$, the *cohomology ring* of $X$. Its identity is the class of the cochain $1$.
1. For a continuous map $f\colon X\to Y$ the map $f^*\colon H^*(Y;R)\to H^*(X;R)$ is a homomorphism of graded algebras. In particular homotopy equivalent spaces have isomorphic cohomology rings.

:::

:::{prf:proof}
(1) The first assertions are clear, since both $(\varphi\cup\psi)\cup\chi$ and $\varphi\cup(\psi\cup\chi)$ have on $\sigma$ the product of the values of $\varphi$, $\psi$, and $\chi$ on the consecutive faces of $\sigma$ with the vertices $e_0,\dots,e_p$, with $e_p,\dots,e_{p+q}$, and with the remaining vertices from $e_{p+q}$ on. Let $\sigma$ be a singular simplex of dimension $p+q+1$. The simplex $\sigma\circ\delta_i$ arises if the vertex $e_i$ is omitted. If $i\leq p$, its front face at the vertex with the number $p$ is $\sigma_{\leq p+1}\circ\delta_i$, and its back face is $\sigma_{\geq p+1}$. If $i>p$, these faces are $\sigma_{\leq p}$ and $\sigma_{\geq p}\circ\delta_{i-p}$. Hence

$$
\begin{aligned}
(\delta(\varphi\cup\psi))(\sigma)={}&\sum_{i=0}^p(-1)^i\varphi(\sigma_{\leq p+1}\circ\delta_i)\psi(\sigma_{\geq p+1})\\
&+\sum_{i=p+1}^{p+q+1}(-1)^i\varphi(\sigma_{\leq p})\psi(\sigma_{\geq p}\circ\delta_{i-p}).
\end{aligned}
$$

If we add the summand $(-1)^{p+1}\varphi(\sigma_{\leq p})\psi(\sigma_{\geq p+1})$ to the first sum, it becomes $(\delta\varphi\cup\psi)(\sigma)$. If we add the summand $(-1)^p\varphi(\sigma_{\leq p})\psi(\sigma_{\geq p+1})$ to the second sum, it becomes $(-1)^p(\varphi\cup\delta\psi)(\sigma)$. The two additional summands cancel.

(2) By (1) the product of two cocycles is a cocycle. If $\varphi$ and $\psi$ are cocycles, then $(\varphi+\delta\alpha)\cup(\psi+\delta\beta)$ differs from $\varphi\cup\psi$ by the coboundary of $\alpha\cup(\psi+\delta\beta)+(-1)^p\varphi\cup\beta$. The cochain $1$ is a cocycle.

(3) For cochains $f^*(\varphi\cup\psi)=f^*\varphi\cup f^*\psi$ and $f^*1=1$, because $(f\circ\sigma)_{\leq p}=f\circ\sigma_{\leq p}$ and $(f\circ\sigma)_{\geq p}=f\circ\sigma_{\geq p}$. A homotopy equivalence induces isomorphisms by {prf:ref}`thm-homology-homotopy-invariance`(3).
:::

If $X$ is the disjoint union of open subspaces $X_i$, then the isomorphisms $H^n(X;R)\to\prod_iH^n(X_i;R)$ of the restrictions carry the cup product to the componentwise product by (3).

:::{prf:theorem} Graded commutativity
:label: thm-cup-product-graded-commutative

Let $X$ be a topological space, $a\in H^p(X;R)$, and $b\in H^q(X;R)$. Then $a\cup b=(-1)^{pq}b\cup a$. In particular $2(a\cup a)=0$ if $p$ is odd.
:::

:::{prf:proof}
For a singular $n$-simplex $\sigma$ let $\bar\sigma$ be the composite of $\sigma$ with the affine map $\Delta^n\to\Delta^n$ that maps $e_i$ to $e_{n-i}$. Let $\varepsilon_n=(-1)^{n(n+1)/2}$, and let $r\colon C_n(X;R)\to C_n(X;R)$ be the linear map with $r(\sigma)=\varepsilon_n\bar\sigma$. We have $\bar\sigma\circ\delta_i=\overline{\sigma\circ\delta_{n-i}}$ and $\varepsilon_{n-1}=(-1)^n\varepsilon_n$. So

$$
d(r(\sigma))=\varepsilon_n\sum_{i=0}^n(-1)^{n-i}\,\overline{\sigma\circ\delta_i}=\varepsilon_{n-1}\sum_{i=0}^n(-1)^i\,\overline{\sigma\circ\delta_i}=r(d(\sigma)),
$$

and $r$ is a chain map. It is natural in $X$.

We construct homomorphisms $P_n\colon C_n(X;R)\to C_{n+1}(X;R)$ for all spaces $X$ that are natural in $X$ and satisfy $dP_n+P_{n-1}d=r-\mathrm{id}$. Since $r$ is the identity in degree $0$, we can take $P_0=0$. Let $n\geq1$, and let $P_0,\dots,P_{n-1}$ be constructed. The identity map $\iota$ of $\Delta^n$ is a singular simplex in $\Delta^n$. The chain $z=r(\iota)-\iota-P_{n-1}(d\iota)$ is a cycle, because

$$
dz=r(d\iota)-d\iota-dP_{n-1}(d\iota)=P_{n-2}(dd\iota)=0,
$$

where $P_{-1}=0$. Since $\Delta^n$ is contractible, $H_n(\Delta^n;R)=0$, and there is a chain $w$ with $dw=z$. We define $P_n(\sigma)=\sigma_*(w)$ for every singular $n$-simplex $\sigma$ in a space. This is natural, and it has the required property for $\iota$ and hence for every $\sigma=\sigma_*(\iota)$.

So the cochain map $r^*$ induces the identity on cohomology. For $\varphi\in C^p(X;R)$, $\psi\in C^q(X;R)$, and a singular $(p+q)$-simplex $\sigma$ we have $\bar\sigma_{\leq q}=\overline{\sigma_{\geq p}}$ and $\bar\sigma_{\geq q}=\overline{\sigma_{\leq p}}$. Therefore

$$
\begin{aligned}
(r^*(\psi\cup\varphi))(\sigma)&=\varepsilon_{p+q}\,\psi(\overline{\sigma_{\geq p}})\,\varphi(\overline{\sigma_{\leq p}}),\\
(r^*\varphi\cup r^*\psi)(\sigma)&=\varepsilon_p\varepsilon_q\,\varphi(\overline{\sigma_{\leq p}})\,\psi(\overline{\sigma_{\geq p}}).
\end{aligned}
$$

Since $R$ is commutative and $\varepsilon_{p+q}=(-1)^{pq}\varepsilon_p\varepsilon_q$, this gives $r^*\varphi\cup r^*\psi=(-1)^{pq}r^*(\psi\cup\varphi)$. For cocycles $\varphi$ and $\psi$ of the classes $a$ and $b$ this is the assertion.
:::

We call a pair of subspaces $A$ and $B$ of a space $X$ *admissible* if $A$ and $B$ are open in $A\cup B$, or if $X$ is a CW complex and $A$ and $B$ are subcomplexes, or if one of the sets $A$ and $B$ contains the other. For example, $\varnothing$ and $B$ always form an admissible pair.

:::{prf:proposition} Relative cup products
:label: prop-relative-cup-products

Let $A$ and $B$ be an admissible pair of subspaces of a space $X$. Let $\varphi\in C^p(X;R)$ be a cocycle that vanishes on the singular simplices in $A$, and let $\psi\in C^q(X;R)$ be a cocycle that vanishes on the singular simplices in $B$.

1. There is a cochain $\eta\in C^{p+q-1}(X;R)$ that vanishes on the singular simplices in $A$ and on those in $B$ such that $\varphi\cup\psi+\delta\eta$ vanishes on all singular simplices in $A\cup B$. The class of $\varphi\cup\psi+\delta\eta$ in $H^{p+q}(X,A\cup B;R)$ depends only on the classes of $\varphi$ and $\psi$. This defines a bilinear *relative cup product*

   $$
   H^p(X,A;R)\times H^q(X,B;R)\to H^{p+q}(X,A\cup B;R),\qquad(a,b)\mapsto a\cup b.
   $$

1. If $f\colon X'\to X$ is a continuous map, and if $A'$ and $B'$ form an admissible pair of subspaces of $X'$ with $f(A')\subseteq A$ and $f(B')\subseteq B$, then $f^*(a\cup b)=f^*a\cup f^*b$. Let $A$, $B$, and $D$ be three open subsets of $X$, or three subcomplexes of a CW complex $X$. Then $(a\cup b)\cup c=a\cup(b\cup c)$ in $H^*(X,A\cup B\cup D;R)$ for all homogeneous classes $a\in H^*(X,A;R)$, $b\in H^*(X,B;R)$, and $c\in H^*(X,D;R)$.
1. Let $\delta\colon H^p(A;R)\to H^{p+1}(X,A;R)$ be the connecting homomorphism of the pair $(X,A)$. For $a\in H^p(A;R)$ and $b\in H^q(X;R)$ with the restriction $b|_A$ to $A$ we have

   $$
   \delta(a\cup b|_A)=\delta(a)\cup b.
   $$
:::

:::{prf:proof}
(1) Let $C(A)+C(B)$ be the subcomplex of $C(A\cup B)$ that is generated by the singular simplices in $A$ and those in $B$, and let $Q=C(A\cup B)/(C(A)+C(B))$. We show that $H_n(Q)=0$ for all $n$. If $A$ and $B$ are open in $A\cup B$, this follows from {prf:ref}`thm-small-chains`. If one of the sets contains the other, then $Q=0$. Let $A$ and $B$ be subcomplexes of a CW complex. By {prf:ref}`lem-homology-theory-cw-excision` the inclusion induces isomorphisms $H_n(B,A\cap B;R)\to H_n(A\cup B,A;R)$. The complex $C(B)/C(A\cap B)$ is isomorphic to $(C(A)+C(B))/C(A)$, so the inclusion of this complex into $C(A\cup B)/C(A)$ induces isomorphisms on homology, and its quotient complex $Q$ has the homology zero.

The complex $Q$ consists of free modules with the bases of the singular simplices in $A\cup B$ that are neither in $A$ nor in $B$. By {prf:ref}`cor-acyclic-projective-contractible` the identity of $Q$ is homotopic to zero, so the complex $\mathrm{Hom}_R(Q,R)$ has the cohomology zero. Let $C^\bullet_{A,B}$ be the complex of the cochains of $X$ that vanish on the singular simplices in $A$ and on those in $B$. The restriction to $C(A\cup B)$ gives an exact sequence of complexes

$$
0\to C^\bullet(X,A\cup B;R)\to C^\bullet_{A,B}\to\mathrm{Hom}_R(Q,R)\to0.
$$

So the inclusion of $C^\bullet(X,A\cup B;R)$ into $C^\bullet_{A,B}$ induces isomorphisms on cohomology. The cochain $\varphi\cup\psi$ belongs to $C^\bullet_{A,B}$, because the faces of a singular simplex in $A$ or in $B$ lie in the same set. By {prf:ref}`prop-cohomology-ring`(1) its class in the cohomology of this complex depends only on the classes of $\varphi$ and $\psi$ in $H^p(X,A;R)$ and $H^q(X,B;R)$. The relative cup product is the class in $H^{p+q}(X,A\cup B;R)$ that corresponds to it.

(2) The map $f^*$ on cochains commutes with $\delta$ and with the products of cochains, and it maps cochains that vanish on the simplices in $A$ or in $B$ to cochains that vanish on those in $A'$ or in $B'$, respectively. This gives the first assertion.

For the second assertion let $\varphi$, $\psi$, and $\chi$ be cocycles of the classes $a$, $b$, and $c$ that vanish on the simplices in $A$, in $B$, and in $D$, and let $p$ be the degree of $\varphi$. Let $C^\bullet_{A,B,D}$ be the complex of the cochains of $X$ that vanish on the simplices in $A$, on those in $B$, and on those in $D$. If $\varphi\cup\psi+\delta\eta$ represents $a\cup b$ and $\psi\cup\chi+\delta\theta$ represents $b\cup c$ as in (1), then

$$
\begin{aligned}
(\varphi\cup\psi+\delta\eta)\cup\chi&=\varphi\cup\psi\cup\chi+\delta(\eta\cup\chi),\\
\varphi\cup(\psi\cup\chi+\delta\theta)&=\varphi\cup\psi\cup\chi+(-1)^p\delta(\varphi\cup\theta),
\end{aligned}
$$

and $\eta\cup\chi$ and $\varphi\cup\theta$ belong to $C^\bullet_{A,B,D}$. So the images of $(a\cup b)\cup c$ and of $a\cup(b\cup c)$ in the cohomology of $C^\bullet_{A,B,D}$ are both the class of $\varphi\cup\psi\cup\chi$. It remains to show that the inclusion of $C^\bullet(X,A\cup B\cup D;R)$ into $C^\bullet_{A,B,D}$ induces injective maps on cohomology. As in (1) this follows if the complex

$$
Q'=C(A\cup B\cup D)/(C(A)+C(B)+C(D))
$$

has the homology zero, because it consists of free modules. Write $Q_{A,B}$ for the complex $Q$ of (1). The complex $Q'$ has the quotient $C(A\cup B\cup D)/(C(A\cup B)+C(D))=Q_{A\cup B,D}$. The kernel of $Q'\to Q_{A\cup B,D}$ has the basis of the simplices in $A\cup B$ that lie neither in $A$ nor in $B$ nor in $D$. So it is the quotient of $Q_{A,B}$ by the subcomplex $Q_{A\cap D,B\cap D}$. By the proof of (1) the complexes $Q_{A\cup B,D}$, $Q_{A,B}$, and $Q_{A\cap D,B\cap D}$ have the homology zero. By {prf:ref}`thm-long-exact-homology-sequence` the same is true for the kernel and then for $Q'$.

(3) Let $\varphi\in C^p(X;R)$ be a cochain whose restriction to $A$ is a cocycle of the class $a$, and let $\psi$ be a cocycle of the class $b$. Then $\delta(a)$ is the class of $\delta\varphi$. The restriction of $\varphi\cup\psi$ to $A$ is a cocycle of the class $a\cup b|_A$, and $\delta(\varphi\cup\psi)=\delta\varphi\cup\psi$.
:::

For $A=B=\varnothing$ this is the cup product of {prf:ref}`prop-cohomology-ring`. By (2) the relative cup products are compatible with the homomorphisms $H^n(X,A;R)\to H^n(X;R)$.

:::{prf:proposition} Nonzero products and coverings
:label: prop-cup-length

Let $X$ be a topological space, and let $a_1,\dots,a_n\in H^*(X;R)$ be homogeneous elements.

1. If $X$ is the union of open sets $A_1,\dots,A_n$ and the restriction of $a_i$ to $A_i$ is zero for every $i$, then $a_1\cup\dots\cup a_n=0$.
1. If $X$ is the union of $n$ contractible open sets, then the product of any $n$ classes of positive degree is zero.
1. Let $X$ be the suspension of a nonempty space $Y$, that is, the quotient space of $Y\times[0,1]$ in which $Y\times\{0\}$ and $Y\times\{1\}$ are identified to one point each. Then the product of any two classes of positive degree in $H^*(X;R)$ is zero.

:::

:::{prf:proof}
(1) By the exact sequence of the pair $(X,A_i)$ the class $a_i$ is the image of a relative class $\hat a_i$ in $H^*(X,A_i;R)$. By {prf:ref}`prop-relative-cup-products` the product $a_1\cup\dots\cup a_n$ is the image of $\hat a_1\cup\dots\cup\hat a_n$, which is an element of $H^*(X,A_1\cup\dots\cup A_n;R)=H^*(X,X;R)=0$.

(2) A contractible space has no cohomology in positive degrees, so (1) applies.

(3) The images of $Y\times[0,1)$ and $Y\times(0,1]$ are open sets that cover $X$. The first is contractible by the homotopy that maps the class of $(y,t)$ at the time $s$ to the class of $(y,(1-s)t)$. It is continuous by {prf:ref}`thm-quotient-map-product`. The second is contractible by symmetry.
:::

## Cap products

:::{prf:definition} Cap product
:label: def-cap-product

Let $X$ be a topological space. The *cap product* is the bilinear map

$$
C_n(X;R)\times C^p(X;R)\to C_{n-p}(X;R),\qquad(c,\varphi)\mapsto c\cap\varphi,
$$

with $\sigma\cap\varphi=\varphi(\sigma_{\leq p})\,\sigma_{\geq p}$ for every singular $n$-simplex $\sigma$ if $n\geq p$. For $n<p$ it is zero.
:::

:::{prf:proposition} Rules for the cap product
:label: prop-cap-product-rules

Let $X$ be a topological space, $c\in C_n(X;R)$, $\varphi\in C^p(X;R)$, and $\psi\in C^q(X;R)$.

1. We have $d(c\cap\varphi)=(-1)^p(dc\cap\varphi-c\cap\delta\varphi)$. So $[c]\cap[\varphi]=[c\cap\varphi]$ defines bilinear maps $H_n(X;R)\times H^p(X;R)\to H_{n-p}(X;R)$.
1. We have $c\cap1=c$ and $(c\cap\varphi)\cap\psi=c\cap(\varphi\cup\psi)$. So $H_*(X;R)=\bigoplus_nH_n(X;R)$ is a right module over the ring $H^*(X;R)$.
1. If $n=p+q$, then $\langle\psi,c\cap\varphi\rangle=\langle\varphi\cup\psi,c\rangle$.
1. If $f\colon X\to Y$ is a continuous map and $\chi\in C^p(Y;R)$, then $f_*(c\cap f^*\chi)=f_*c\cap\chi$.
1. Let $A$ and $B$ be an admissible pair of subspaces of $X$. The cap product induces bilinear maps

   $$
   H_n(X,A\cup B;R)\times H^p(X,A;R)\to H_{n-p}(X,B;R).
   $$

   If $x\in H_n(X,B;R)$ and $a\in H^p(X;R)$, then $\partial(x\cap a)=(-1)^p\,\partial x\cap a|_B$ for the connecting homomorphisms $\partial$ of the pair $(X,B)$.

:::

:::{prf:proof}
It is sufficient to consider $c=\sigma$ for a singular $n$-simplex $\sigma$.

(1) For $n\leq p$ both sides are zero; for $n=p$ this holds since $d\sigma\cap\varphi=0$, $\sigma\cap\delta\varphi=0$, and $C_{-1}(X;R)=0$. Let $n>p$. As in the proof of {prf:ref}`prop-cohomology-ring` we have

$$
\begin{aligned}
d\sigma\cap\varphi={}&\sum_{i=0}^p(-1)^i\varphi(\sigma_{\leq p+1}\circ\delta_i)\,\sigma_{\geq p+1}\\
&+\sum_{i=p+1}^n(-1)^i\varphi(\sigma_{\leq p})\,\sigma_{\geq p}\circ\delta_{i-p}.
\end{aligned}
$$

The first sum is $\sigma\cap\delta\varphi-(-1)^{p+1}\varphi(\sigma_{\leq p})\,\sigma_{\geq p+1}$. Since $\sigma_{\geq p+1}=\sigma_{\geq p}\circ\delta_0$, we obtain

$$
d\sigma\cap\varphi-\sigma\cap\delta\varphi=\varphi(\sigma_{\leq p})\sum_{i=p}^n(-1)^i\sigma_{\geq p}\circ\delta_{i-p}=(-1)^pd(\sigma\cap\varphi).
$$

So the cap product of a cycle and a cocycle is a cycle, and it is a boundary if the cycle is a boundary or the cocycle is a coboundary.

(2) Both sides of the second equation are the product of $\varphi(\sigma_{\leq p})$, of the value of $\psi$ on the face of $\sigma$ with the vertices $e_p,\dots,e_{p+q}$, and of $\sigma_{\geq p+q}$.

(3) and (4) follow directly from the definitions.

(5) If $\sigma$ is a singular simplex in $A$ and $\varphi$ vanishes on $A$, then $\sigma\cap\varphi=0$. If $\sigma$ is a simplex in $B$, so is $\sigma_{\geq p}$. Hence the cap product with a cocycle $\varphi$ that vanishes on $A$ is, up to the sign in (1), a chain map from $C(X)/(C(A)+C(B))$ to $C(X)/C(B)$. By the proof of {prf:ref}`prop-relative-cup-products` the homology of the first complex is $H_n(X,A\cup B;R)$. The induced map depends only on the class of $\varphi$ in $H^p(X,A;R)$. Indeed let $\varphi=\delta\alpha$ for a cochain $\alpha$ that vanishes on $A$, and let $c$ be a chain with $dc\in C(A)+C(B)$. By (1) the chain $c\cap\delta\alpha$ differs from $dc\cap\alpha$ by a boundary, and $dc\cap\alpha$ belongs to $C(B)$. The last assertion follows from (1).
:::

By (3) the cup product determines the cap product if the evaluation of cohomology classes on homology classes separates the points of $H_{n-p}(X;R)$. This is the case if $R$ is a field.

## Products of spaces and fibre bundles

:::{prf:definition} Cross product
:label: def-cohomology-cross-product

Let $X$ and $Y$ be topological spaces with the projections $p_1\colon X\times Y\to X$ and $p_2\colon X\times Y\to Y$. The *cross product* of $a\in H^p(X;R)$ and $b\in H^q(Y;R)$ is

$$
a\times b=p_1^*a\cup p_2^*b\in H^{p+q}(X\times Y;R).
$$
:::

If $X=Y$ and $\Delta\colon X\to X\times X$ is the diagonal map $x\mapsto(x,x)$, then $a\cup b=\Delta^*(a\times b)$. So the cup product and the cross product determine each other.

:::{prf:theorem} Leray–Hirsch theorem
:label: thm-leray-hirsch

Let $B$ be a CW complex and $p\colon E\to B$ a fibre bundle. Let $(c_j)_{j\in J}$ be a family of classes $c_j\in H^{k_j}(E;R)$ such that $k_j=n$ for only finitely many $j$ for every $n$. Suppose that for every $b\in B$ the restrictions of the classes $c_j$ to the fibre $E_b$ form a basis of the $R$-module $H^*(E_b;R)$. Then the maps

$$
\prod_{j\in J}H^{n-k_j}(B;R)\to H^n(E;R),\qquad(b_j)_{j\in J}\mapsto\sum_{j\in J}p^*b_j\cup c_j
$$

are bijective for all $n$. So $H^*(E;R)$ is a free module over the ring $H^*(B;R)$, which acts by $b\cdot x=p^*b\cup x$, and the family $(c_j)_{j\in J}$ is a basis of it.

If $B$ is path-connected, it is sufficient that the restrictions to one fibre form a basis.
:::

:::{prf:proof}
The products and sums over $J$ are finite in every degree, because $H^{n-k_j}$ is zero for $k_j>n$. For $T\subseteq B$ let $E_T=p^{-1}(T)$. For $T'\subseteq T\subseteq B$ let

$$
\Phi\colon\prod_{j\in J}H^{n-k_j}(T,T';R)\to H^n(E_T,E_{T'};R),\qquad(b_j)_{j\in J}\mapsto\sum_{j\in J}p^*b_j\cup c_j,
$$

where the restrictions of the classes $c_j$ to $E_T$ are also written $c_j$. By {prf:ref}`prop-relative-cup-products` these maps commute with the homomorphisms that are induced by inclusions and with the connecting homomorphisms of pairs. We call the pair $(T,T')$ *good* if $\Phi$ is bijective for all $n$, and we call $T$ good if $(T,\varnothing)$ is good. By the five lemma ({prf:ref}`thm-five-lemma`) all three of $T$, $T'$, and $(T,T')$ are good if two of them are good.

(i) *Let $T=T_1\cup T_2$, where $T_1$ and $T_2$ are open in $T$. If $T_1$, $T_2$, and $T_1\cap T_2$ are good, then $T$ is good.* The pair $(T_1,T_1\cap T_2)$ is good. By excision, for $T$ and for $E_T$, the pair $(T,T_2)$ is good. Hence $T$ is good.

(ii) *A disjoint union of good subspaces that are open in the union is good.* This holds because the cohomology of such a union is the product of the cohomology modules of its parts.

(iii) *If $T$ is contractible and $p$ is trivial over $T$, then $T$ is good.* Let $b\in T$. The inclusion $E_b\to E_T$ is a homotopy equivalence. So the classes $c_j$ with $k_j=n$ form a basis of $H^n(E_T;R)$. Moreover $H^0(T;R)=R$ and $H^m(T;R)=0$ for $m>0$.

(iv) *If $T$ is homeomorphic to $S^m\times\mathbb R^l$ with $m\geq-1$ and $l\geq0$, and if $p$ is trivial over $T$, then $T$ is good.* For $m=-1$ the space $T$ is empty. For $m\geq0$ we use induction on $m$. Let $u\in S^m$. The open sets of $T$ that correspond to $(S^m\setminus\{u\})\times\mathbb R^l$ and $(S^m\setminus\{-u\})\times\mathbb R^l$ are good by (iii), and their intersection is homeomorphic to $S^{m-1}\times\mathbb R^{l+1}$. So $T$ is good by (i).

(v) *The skeletons $B_n$ are good for all $n\geq-1$*, where $B_{-1}=\varnothing$. Let $n\geq0$, and suppose that $B_{n-1}$ is good. Let $e_i$ with $i\in I$ be the $n$-cells of $B$ with the characteristic maps $\Phi_i$. Let $V=\bigcup_{i\in I}e_i$ and $U=B_n\setminus\{\Phi_i(0):i\in I\}$. These sets are open in $B_n$ and cover $B_n$. By {prf:ref}`lem-bundles-over-punctured-cells`(1), applied to the CW complex $B_{n-1}\cup e_i$, the fibre bundle is trivial over each cell $e_i$. So $V$ is good by (ii) and (iii). The set $U\cap V$ is the disjoint union of the open sets $e_i\setminus\{\Phi_i(0)\}$, which are homeomorphic to $S^{n-1}\times\mathbb R$ if $n\geq1$ and empty if $n=0$. So $U\cap V$ is good by (ii) and (iv). We claim that

$$
H_m(E_U,E_{B_{n-1}};\mathbb Z)=0\qquad\text{for all }m.
$$

For a finite set $I_0\subseteq I$ let $U_0=B_{n-1}\cup\bigcup_{i\in I_0}(e_i\setminus\{\Phi_i(0)\})$. By {prf:ref}`lem-bundles-over-punctured-cells`(2), applied to the CW complex $B_{n-1}\cup\bigcup_{i\in I_0}e_i$, the inclusion $E_{B_{n-1}}\to E_{U_0}$ is a homotopy equivalence, and $H_m(E_{U_0},E_{B_{n-1}};\mathbb Z)=0$. A compact subset of $B_n$ meets only finitely many cells by {prf:ref}`prop-cw-basic`(2). So every singular chain in $E_U$ is a chain in $E_{U_0}$ for some finite set $I_0$, and the claim follows. By {prf:ref}`prop-singular-universal-coefficients`(2) for the ring $\mathbb Z$ and the coefficient group $R$ the cohomology of the pair $(E_U,E_{B_{n-1}})$ with coefficients in $R$ is zero as well. The same is true for the pair $(U,B_{n-1})$, as we see from the fibre bundle $\mathrm{id}_B$. So $(U,B_{n-1})$ is good, and therefore $U$ is good. By (i) the skeleton $B_n$ is good.

(vi) *We have $H_m(E,E_{B_n};\mathbb Z)=0$ for $m\leq n$.* By (v), the exact sequence of the triple, and excision

$$
H_m(E_{B_n},E_{B_{n-1}};\mathbb Z)\cong H_m(E_{B_n},E_U;\mathbb Z)\cong H_m(E_V,E_{U\cap V};\mathbb Z).
$$

This is a direct sum of modules $H_m(\mathring D^n\times F_i,(\mathring D^n\setminus\{0\})\times F_i;\mathbb Z)$, which are isomorphic to $H_m(D^n\times F_i,S^{n-1}\times F_i;\mathbb Z)$, where $F_i$ is the fibre over $\Phi_i(0)$. For a space $F$ the functors $(X,A)\mapsto H_m(X\times F,A\times F;\mathbb Z)$ form a homology theory, because the axioms carry over from singular homology. So $H_m(D^n\times F,S^{n-1}\times F;\mathbb Z)\cong H_{m-n}(F;\mathbb Z)$ by {prf:ref}`prop-homology-theory-spheres`, and this is zero for $m<n$. Hence $H_m(E_{B_{n'}},E_{B_n};\mathbb Z)=0$ for $m\leq n\leq n'$ by the exact sequences of triples. Every singular chain in $E$ is a chain in $E_{B_{n'}}$ for some $n'$, again by {prf:ref}`prop-cw-basic`(2). This proves (vi).

*Conclusion.* By (vi) and {prf:ref}`prop-singular-universal-coefficients`(2) we have $H^m(E,E_{B_n};R)=0$ for $m\leq n$. So the restriction $H^m(E;R)\to H^m(E_{B_n};R)$ is bijective for $m<n$. For the fibre bundle $\mathrm{id}_B$ this says that $H^m(B;R)\to H^m(B_n;R)$ is bijective for $m<n$. Since $B_n$ is good, the map $\Phi$ for $T=B$ is bijective in all degrees less than $n$, and $n$ is arbitrary.

For the last assertion let $\gamma\colon[0,1]\to B$ be a path from $b$ to $b'$. By {prf:ref}`lem-bundles-over-cubes` the pullback $\gamma^*E$ is trivial. So the inclusions of the fibres over $0$ and $1$ into $\gamma^*E$ induce isomorphisms on cohomology. These fibres are homeomorphic to $E_b$ and $E_{b'}$, and their maps to $E$ factor through $\gamma^*E$. Hence the restrictions of the classes $c_j$ to $E_b$ form a basis if and only if those to $E_{b'}$ form a basis.
:::

:::{prf:theorem} Künneth formula for cohomology
:label: thm-kunneth-formula-cohomology

Let $X$ and $Y$ be topological spaces.

1. The map $a\otimes b\mapsto a\times b$ is a homomorphism of graded algebras

   $$
   H^*(X;R)\mathbin{\widehat\otimes}H^*(Y;R)\to H^*(X\times Y;R).
   $$

1. If $X$ is a CW complex and $H^n(Y;R)$ is a finitely generated free $R$-module for every $n$, then this homomorphism is an isomorphism.

:::

:::{prf:proof}
(1) Let $b$ have degree $q$ and $a'$ degree $p'$. By graded commutativity

$$
p_1^*a\cup p_2^*b\cup p_1^*a'\cup p_2^*b'=(-1)^{qp'}p_1^*(a\cup a')\cup p_2^*(b\cup b').
$$

This is the multiplication rule of the graded tensor product.

(2) Let $(y_j)_{j\in J}$ be a basis of $H^*(Y;R)$ that consists of homogeneous elements. The projection $p_1$ is a fibre bundle with fibre $Y$, and the restrictions of the classes $p_2^*y_j$ to every fibre form a basis. By {prf:ref}`thm-leray-hirsch` the elements $a\times y_j=p_1^*a\cup p_2^*y_j$ give a bijection of $\bigoplus_jH^*(X;R)$ onto $H^*(X\times Y;R)$, and $H^*(X;R)\otimes_RH^*(Y;R)=\bigoplus_jH^*(X;R)\otimes y_j$.
:::

By symmetry (2) also holds if $Y$ is a CW complex and the modules $H^n(X;R)$ are free and finitely generated.

:::{prf:example} Products of spheres
:label: ex-cohomology-rings-tori

1. Let $n\geq1$. By {prf:ref}`prop-homology-spheres` and {prf:ref}`prop-singular-universal-coefficients` the module $H^m(S^n;R)$ is isomorphic to $R$ for $m\in\{0,n\}$ and zero for all other $m$. Let $s$ be a generator of $H^n(S^n;R)$. Then $s\cup s=0$, since $H^{2n}(S^n;R)=0$. So the ring $H^*(S^n;R)$ is isomorphic to $R[s]/(s^2)$.
1. Let $X=S^{n_1}\times\dots\times S^{n_r}$ with $n_1,\dots,n_r\geq1$, and let $s_i\in H^{n_i}(X;R)$ be the pullback of a generator of $H^{n_i}(S^{n_i};R)$. By {prf:ref}`thm-kunneth-formula-cohomology` the products $s_I=s_{i_1}\cup\dots\cup s_{i_k}$ for the subsets $I=\{i_1<\dots<i_k\}$ of $\{1,\dots,r\}$ form a basis of the $R$-module $H^*(X;R)$. We have $s_i\cup s_i=0$ and $s_i\cup s_j=(-1)^{n_in_j}s_j\cup s_i$. If all $n_i$ are odd, then the square of every linear combination of the $s_i$ is zero. So the homomorphism from the exterior algebra of the free module $R^r$ to $H^*(X;R)$ that maps the $i$-th vector of the basis to $s_i$ exists and is an isomorphism of algebras. In particular the cohomology ring of the torus $T^r=(S^1)^r$ is the exterior algebra of $H^1(T^r;R)\cong R^r$, and $H^k(T^r;R)$ is free of rank $\binom rk$.
1. The product $s_1\cup\dots\cup s_r$ is not zero if $R\neq0$. By {prf:ref}`prop-cup-length` the space $X$ in (2) is not the union of $r$ contractible open sets.
1. The spaces $X=S^2\times S^2$ and $Y=S^2\vee S^2\vee S^4$ are CW complexes with one cell of dimension $0$, two cells of dimension $2$, and one cell of dimension $4$. By {prf:ref}`thm-homology-theory-cellular` the groups $H_n(X;\mathbb Z)$ and $H_n(Y;\mathbb Z)$ are isomorphic for all $n$. But $X$ and $Y$ are not homotopy equivalent. In $H^*(X;\mathbb Z)$ we have $s_1\cup s_2\neq0$. Let $j\colon S^2\vee S^2\to Y$ be the inclusion, and let $r\colon Y\to S^2\vee S^2$ be the map that is the identity on $S^2\vee S^2$ and maps $S^4$ to the base point. The map $j^*$ is an isomorphism in degree $2$, since the only cell of $Y$ outside $S^2\vee S^2$ has dimension $4$, and $r^*$ is its inverse. So for $a,b\in H^2(Y;\mathbb Z)$ we have $a\cup b=r^*(j^*a\cup j^*b)=0$, because $H^4(S^2\vee S^2;\mathbb Z)=0$.

:::

## Simplicial complexes and surfaces

:::{prf:theorem} Cup products in simplicial complexes
:label: thm-simplicial-cup-product

Let $K$ be an abstract simplicial complex with a local ordering $\leq$. For simplicial cochains $\varphi\in C^p(K;R)$ and $\psi\in C^q(K;R)$ let $\varphi\cup\psi\in C^{p+q}(K;R)$ be the cochain with

$$
(\varphi\cup\psi)([v_0,\dots,v_{p+q}])=\varphi([v_0,\dots,v_p])\,\psi([v_p,\dots,v_{p+q}])
$$

for all simplices $\{v_0<\dots<v_{p+q}\}$ of $K$. This product is bilinear and associative, and it satisfies the rule for $\delta(\varphi\cup\psi)$ in {prf:ref}`prop-cohomology-ring`(1). The isomorphisms $H^n(|K|;R)\to H^n(K;R)$ of {prf:ref}`thm-simplicial-and-singular-homology`(2) form an isomorphism of graded algebras. In particular the product on $H^*(K;R)$ does not depend on the local ordering.
:::

:::{prf:proof}
The elements $[v_0,\dots,v_n]$ for the simplices $\{v_0<\dots<v_n\}$ form a basis of $C_n(K;R)$ by {prf:ref}`prop-oriented-chains`(2), so $\varphi\cup\psi$ is well defined. Let $\gamma\colon C_n(K;R)\to C_n(|K|;R)$ be the linear map with $\gamma([v_0,\dots,v_n])=\rho(v)$ for $v=(v_0,\dots,v_n)$ with $v_0<\dots<v_n$, where $\rho(v)$ is the singular simplex of {prf:ref}`thm-simplicial-and-singular-homology`. The simplex $\rho(v)\circ\delta_i$ belongs to the sequence $v$ without $v_i$, so $\gamma$ is a chain map. The front face and the back face of $\rho(v)$ at $e_p$ are $\rho(v_0,\dots,v_p)$ and $\rho(v_p,\dots,v_n)$. Hence $\gamma^*(\varphi\cup\psi)=\gamma^*\varphi\cup\gamma^*\psi$ for singular cochains $\varphi$ and $\psi$ of $|K|$. The homomorphism $\gamma$ maps a basis injectively to a part of a basis, so $\gamma^*$ is surjective on cochains. Therefore the rules for the product of singular cochains hold for the simplicial cochains as well.

It remains to show that $\gamma^*$ is the isomorphism of {prf:ref}`thm-simplicial-and-singular-homology`(2) on cohomology. This isomorphism is $(\alpha^*)^{-1}\circ\beta^*$, where $\alpha$ maps an ordered simplex $v$ of $K$ to $[v_0,\dots,v_n]$ and $\beta$ maps it to $\rho(v)$. Let $\iota$ be the chain map from $C(K;R)$ to the ordered chains that maps $[v_0,\dots,v_n]$ to $(v_0,\dots,v_n)$ if $v_0<\dots<v_n$. Then $\alpha\circ\iota=\mathrm{id}$ and $\beta\circ\iota=\gamma$. So $\iota^*$ is the inverse of the isomorphism $\alpha^*$ on cohomology, and $(\alpha^*)^{-1}\circ\beta^*=\iota^*\circ\beta^*=\gamma^*$.
:::

:::{prf:example} Closed surfaces
:label: ex-cohomology-rings-surfaces

Let $w=s_1^{\varepsilon_1}\cdots s_m^{\varepsilon_m}$ be a word as in {prf:ref}`ex-fundamental-groups-of-surfaces`, let $\pi\colon D^2\to X_w$ be the canonical map, and let $\lambda_k\colon[0,1]\to S^1$ be the parametrisation of the $k$-th side. For a letter $s$ let $\ell_s$ be the loop $\pi\circ\lambda_k$ for the indices $k$ with $s_k=s$. We regard paths as singular $1$-simplices. By {prf:ref}`prop-singular-universal-coefficients`(3) a class $a\in H^1(X_w;R)$ is determined by its values $a(s)=\langle a,\ell_s\rangle\in R$ on the letters, and a family of elements $a(s)\in R$ belongs to a class if and only if $\sum_k\varepsilon_ka(s_k)=0$.

We compute products of such classes. Let $\sigma_k\colon\Delta^2\to X_w$ be the singular simplex that maps $(t_0,t_1,t_2)$ to $\pi\bigl((t_1+t_2)\lambda_k(\tfrac{t_2}{t_1+t_2})\bigr)$ if $t_0\neq1$ and maps $e_0$ to $\pi(0)$. For $0\leq k\leq m$ let $r_k$ be the path $t\mapsto\pi(tv_k)$ from $\pi(0)$ to the vertex. If $\varepsilon_k=1$, then $\lambda_k$ is a path from $v_{k-1}$ to $v_k$, and otherwise it is a path from $v_k$ to $v_{k-1}$. In both cases

$$
\varepsilon_kd\sigma_k=\varepsilon_k\ell_{s_k}+r_{k-1}-r_k.
$$

Let $z=\sum_{k=1}^m\varepsilon_k\sigma_k\in C_2(X_w;R)$. Since $r_0=r_m$, we have $dz=\sum_k\varepsilon_k\ell_{s_k}$. Suppose that this chain is zero, that is, that the sum of the $\varepsilon_k$ with $s_k=s$ is zero in $R$ for every letter $s$. Then $z$ is a cycle, and its class is a basis of $H_2(X_w;R)$. To see this, let $X^1$ be the image of $S^1$. It is a graph, so $H_2(X^1;R)=0$. The group $H_2(X_w,X^1;R)$ is isomorphic to $H_2(D^2,S^1;R)\cong H_1(S^1;R)\cong R$, and it is generated by the class of $z$, because the chain $\sum_k\varepsilon_k\lambda_k$ is homologous to the loop that goes once around $S^1$. So $H_2(X_w;R)\to H_2(X_w,X^1;R)$ is injective and maps the class of $z$ to a generator.

Let $a,b\in H^1(X_w;R)$. A cocycle $\varphi$ of the class $a$ can be changed by the coboundary of a cochain of degree $0$ that is zero in the vertex of $X_w$, so we can assume that $\varphi(r_0)=0$. The equation for $d\sigma_k$ gives $\varphi(r_k)=\sum_{i\leq k}\varepsilon_ia(s_i)$. The front face of $\sigma_k$ at $e_1$ is $r_{k-1}$ if $\varepsilon_k=1$ and $r_k$ if $\varepsilon_k=-1$, and its back face is $\ell_{s_k}$. Hence

$$
\langle a\cup b,z\rangle=\sum_{k=1}^m\varepsilon_k\,\varphi(r_{k'})\,b(s_k),\qquad k'=\begin{cases}k-1&\text{if }\varepsilon_k=1,\\k&\text{if }\varepsilon_k=-1.\end{cases}
$$

1. Let $X_w=M_g$ with $g\geq1$ and the letters $a_1,b_1,\dots,a_g,b_g$. The sum of the exponents of every letter is zero. The part $a_ib_ia_i^{-1}b_i^{-1}$ of the word contributes to the sum the terms $0$, $a(a_i)b(b_i)$, $-a(b_i)b(a_i)$, and $0$, since $\varphi(r_k)$ is zero at its beginning and its end. So

   $$
   \langle a\cup b,z\rangle=\sum_{i=1}^g\bigl(a(a_i)b(b_i)-a(b_i)b(a_i)\bigr).
   $$

   For $R=\mathbb Z$ the group $H_1(M_g;\mathbb Z)\cong\mathbb Z^{2g}$ is free, and the evaluation on $z$ is an isomorphism $H^2(M_g;\mathbb Z)\cong\mathbb Z$. Let $\alpha_i$ and $\beta_i$ be the elements of the basis of $H^1(M_g;\mathbb Z)$ that is dual to the letters $a_i$ and $b_i$. Then $\alpha_i\cup\beta_i=-\beta_i\cup\alpha_i$ is the same generator of $H^2(M_g;\mathbb Z)$ for all $i$, and all other products of two elements of the basis are zero. So the cup product on $H^1(M_g;\mathbb Z)$ is the standard symplectic form.
1. Let $X_w=N_g$ with the letters $a_1,\dots,a_g$, and let $R=\mathbb F_2$. The sum of the exponents of every letter is $2=0$. The part $a_ia_i$ of the word contributes the terms $0$ and $a(a_i)b(a_i)$. So

   $$
   \langle a\cup b,z\rangle=\sum_{i=1}^ga(a_i)b(a_i),
   $$

   where $a$ and $b$ can be arbitrary functions on the set of letters. The evaluation on $z$ is an isomorphism $H^2(N_g;\mathbb F_2)\cong\mathbb F_2$. So $H^1(N_g;\mathbb F_2)$ has a basis $\alpha_1,\dots,\alpha_g$ such that $\alpha_i\cup\alpha_i$ is the nonzero element of $H^2(N_g;\mathbb F_2)$ for all $i$, and $\alpha_i\cup\alpha_j=0$ for $i\neq j$.

In both cases the bilinear form is nondegenerate. By (1) every element of $H^2(M_g;\mathbb Z)$ with $g\geq1$ is a sum of products of classes of degree $1$. Since $H^1(S^2;\mathbb Z)=0$, every continuous map $S^2\to M_g$ induces the zero map on $H^2$.
:::

## Projective spaces and projective bundles

We use the CW structures of $\mathbb{CP}^n$ and $\mathbb{RP}^n$ from {prf:ref}`ex-euler-characteristics`(3). For $m\leq n$ the space $\mathbb{CP}^m$ is the subcomplex of the points $[z]\in\mathbb{CP}^n$ whose coordinates after the first $m+1$ ones are zero, and the same is true for the real projective spaces. The CW complexes $\mathbb{CP}^\infty$ and $\mathbb{RP}^\infty$ are the unions of the CW complexes $\mathbb{CP}^n$ and $\mathbb{RP}^n$ for all $n$, in which a set is closed if and only if its intersections with all these subcomplexes are closed. For a vector $v\neq0$ we write $[v]$ for the class of $v/|v|$.

:::{prf:theorem} Cohomology rings of projective spaces
:label: thm-cohomology-projective-spaces

1. Let $n\geq1$. The module $H^2(\mathbb{CP}^n;R)$ is isomorphic to $R$. For every generator $x$ of it the elements $1,x,x^2,\dots,x^n$ form a basis of the $R$-module $H^*(\mathbb{CP}^n;R)$. So $H^*(\mathbb{CP}^n;R)\cong R[x]/(x^{n+1})$ with $x$ of degree $2$.
1. Let $n\geq1$. The group $H^1(\mathbb{RP}^n;\mathbb F_2)$ has exactly one nonzero element $x$, and $H^*(\mathbb{RP}^n;\mathbb F_2)\cong\mathbb F_2[x]/(x^{n+1})$ with $x$ of degree $1$.
1. With classes $x$ of degree $2$ and of degree $1$, respectively, we have

   $$
   H^*(\mathbb{CP}^\infty;R)\cong R[x]\qquad\text{and}\qquad H^*(\mathbb{RP}^\infty;\mathbb F_2)\cong\mathbb F_2[x].
   $$
:::

:::{prf:proof}
We treat both cases at the same time. Let $\mathbb K=\mathbb C$ and $d=2$, or let $\mathbb K=\mathbb R$, $d=1$, and $R=\mathbb F_2$. We assume that $R\neq0$. The space $\mathbb{KP}^n$ has one cell in each of the dimensions $0,d,\dots,nd$.

(i) *The modules.* Let $\mathbb K=\mathbb C$. The cellular chain complex has no two consecutive nonzero terms. So $H_i(\mathbb{CP}^n;\mathbb Z)$ is isomorphic to $\mathbb Z$ if $i$ is even and $0\leq i\leq2n$, and zero otherwise, and the inclusion of $\mathbb{CP}^m$ with $m\leq n$ induces isomorphisms in all degrees up to $2m$. By {prf:ref}`prop-singular-universal-coefficients`(2) the module $H^i(\mathbb{CP}^n;R)$ is isomorphic to $R$ if $i$ is even and $0\leq i\leq2n$, and zero otherwise, and the restriction to $\mathbb{CP}^m$ is an isomorphism in all degrees up to $2m$.

Let $\mathbb K=\mathbb R$. The cellular chain complex with coefficients in $\mathbb F_2$ has dimension $1$ in the degrees $0,\dots,n$. So $H^i(\mathbb{RP}^n;\mathbb F_2)$ has at most two elements for $0\leq i\leq n$ and is zero for $i>n$. By {prf:ref}`prop-singular-universal-coefficients`(3) the group $H^1(\mathbb{RP}^n;\mathbb F_2)$ is the group of the homomorphisms $\pi_1(\mathbb{RP}^n)\to\mathbb F_2$. It is not zero, since $\pi_1(\mathbb{RP}^n)$ has two elements for $n\geq2$ and $\mathbb{RP}^1$ is homeomorphic to $S^1$. So it has exactly one nonzero element $x$. The homomorphism $\pi_1(\mathbb{RP}^1)\to\pi_1(\mathbb{RP}^n)$ is surjective by {prf:ref}`cor-fundamental-group-skeletons`. Hence the restriction of $x$ to $\mathbb{RP}^1$ is not zero, and the same is true for its restriction to $\mathbb{RP}^m$ with $1\leq m\leq n$.

In both cases let $x$ be a basis of the $R$-module $H^d(\mathbb{KP}^n;R)$. Its restriction to $\mathbb{KP}^m$ with $1\leq m\leq n$ is a basis of $H^d(\mathbb{KP}^m;R)$. If $m\geq1$ and $g\colon\mathbb K^{m+1}\to\mathbb K^{n+1}$ is an injective linear map, then the pullback of $x$ along the map $[z]\mapsto[g(z)]$ is a basis of $H^d(\mathbb{KP}^m;R)$ as well. Indeed $g$ is the restriction of an invertible linear map of $\mathbb K^{n+1}$, which induces a homeomorphism of $\mathbb{KP}^n$ and hence an automorphism of $H^d(\mathbb{KP}^n;R)$.

(ii) *The power $x^n$ is a basis of $H^{dn}(\mathbb{KP}^n;R)$.* This is clear for $n=1$. Let $n\geq2$, and let the assertion be true for $n-1$. We write the elements of $\mathbb K^{n+1}$ as pairs $(u_0,u')$ with $u_0\in\mathbb K$ and $u'\in\mathbb K^n$. Let

$$
E=\{([z],[u_0,u'])\in\mathbb{KP}^{n-1}\times\mathbb{KP}^n:u'\in\mathbb Kz\},
$$

and let $\pi\colon E\to\mathbb{KP}^{n-1}$ and $q\colon E\to\mathbb{KP}^n$ be the projections. Over the open set of the points $[z]$ with $z_i\neq0$ the map $([z],[s,t])\mapsto([z],[s,tz/z_i])$ is a homeomorphism from the product with $\mathbb{KP}^1$, since its inverse is $([z],[u_0,u'])\mapsto([z],[u_0,u'_i])$. So $\pi$ is a fibre bundle with fibre $\mathbb{KP}^1$. On every fibre $q$ is given by an injective linear map $\mathbb K^2\to\mathbb K^{n+1}$. Let $c=q^*x$. By (i) the restrictions of $1$ and $c$ to every fibre form a basis of its cohomology. By {prf:ref}`thm-leray-hirsch` the elements $1$ and $c$ form a basis of $H^*(E;R)$ over $H^*(\mathbb{KP}^{n-1};R)$.

Let $j\colon\mathbb{KP}^{n-1}\to\mathbb{KP}^n$ be the map $[z]\mapsto[0,z]$, and let $y=j^*x$. By (i) this is a basis of $H^d(\mathbb{KP}^{n-1};R)$. The space $E$ is the union of the open sets $E'=\{u_0\neq0\}$ and $E''=\{u'\neq0\}$. The restriction of $q$ to $E'$ is homotopic to a constant map by $([z],[u_0,u'])\mapsto[u_0,\tau u']$ with $\tau\in[0,1]$, so $c$ has the restriction zero to $E'$. The restriction of $q$ to $E''$ is homotopic to that of $j\circ\pi$ by $([z],[u_0,u'])\mapsto[\tau u_0,u']$, so $c-\pi^*y$ has the restriction zero to $E''$. By {prf:ref}`prop-cup-length`(1) we have $(c-\pi^*y)\cup c=0$, that is, $c^2=\pi^*y\cup c$. It follows that

$$
q^*(x^n)=c^n=\pi^*(y^{n-1})\cup c.
$$

By the induction hypothesis $y^{n-1}$ is a basis of $H^{d(n-1)}(\mathbb{KP}^{n-1};R)$. Since $H^{dn}(\mathbb{KP}^{n-1};R)=0$, the element $c^n$ is a basis of the $R$-module $H^{dn}(E;R)$.

Let $\mathbb K=\mathbb R$. Then $x^n\neq0$, and $H^n(\mathbb{RP}^n;\mathbb F_2)$ has at most two elements, so $x^n$ is a basis. Let $\mathbb K=\mathbb C$, let $v$ be a basis of $H^{2n}(\mathbb{CP}^n;R)$, and let $x^n=\mu v$ and $q^*v=\mu'c^n$ with $\mu,\mu'\in R$. Then $c^n=q^*(x^n)=\mu\mu'c^n$, so $\mu\mu'=1$, and $x^n$ is a basis.

(iii) *Conclusion.* Let $1\leq k\leq n$. If $\mathbb K=\mathbb C$, the restriction to $\mathbb{CP}^k$ is an isomorphism in degree $2k$ and maps $x^k$ to a basis by (ii). So $x^k$ is a basis of $H^{2k}(\mathbb{CP}^n;R)$. If $\mathbb K=\mathbb R$, then $x^k\neq0$ because $x^n\neq0$, and $H^k(\mathbb{RP}^n;\mathbb F_2)$ has at most two elements. This proves (1) and (2). In (3) all cells of $\mathbb{KP}^\infty$ outside $\mathbb{KP}^n$ have dimensions larger than $dn$. So $H_i(\mathbb{KP}^\infty,\mathbb{KP}^n;\mathbb Z)=0$ for $i\leq dn$, and the restriction $H^i(\mathbb{KP}^\infty;R)\to H^i(\mathbb{KP}^n;R)$ is an isomorphism for $i<dn$ by {prf:ref}`prop-singular-universal-coefficients`(2). Hence (3) follows from (1) and (2).
:::

By (1) the spaces $\mathbb{CP}^2$ and $S^2\vee S^4$ are not homotopy equivalent, although their homology groups are isomorphic. If $n>m\geq1$ and $f\colon\mathbb{RP}^n\to\mathbb{RP}^m$ is a continuous map, then $f^*$ is zero on $H^1(\mathbb{RP}^m;\mathbb F_2)$, since otherwise $0=f^*(x^{m+1})=x^{m+1}\neq0$. By {prf:ref}`prop-cup-length` the spaces $\mathbb{CP}^n$ and $\mathbb{RP}^n$ are not unions of $n$ contractible open sets. They are unions of the $n+1$ contractible open sets on which one coordinate is not zero.

Let $p\colon V\to B$ be a complex vector bundle of rank $n\geq1$. Its *projective bundle* $P(V)$ is the quotient space of the set of all $v\in V$ with $v\neq0$ in the fibre of $v$, in which $v$ and $\lambda v$ are identified for all $\lambda\in\mathbb C\setminus\{0\}$. The class of $v$ is written $[v]$, and $\pi\colon P(V)\to B$ is the map $[v]\mapsto p(v)$.

:::{prf:theorem} Cohomology of projective bundles
:label: thm-cohomology-projective-bundles

Let $p\colon V\to B$ be a complex vector bundle of rank $n\geq1$ over a CW complex $B$.

1. The map $\pi\colon P(V)\to B$ is a fibre bundle with fibre $\mathbb{CP}^{n-1}$.
1. Let $N\geq2$, and let $g\colon V\to\mathbb C^N$ be a continuous map that is linear and injective on every fibre. Let $c\in H^2(P(V);R)$ be the pullback of a generator of $H^2(\mathbb{CP}^{N-1};R)$ along the map $[v]\mapsto[g(v)]$. The elements $1,c,\dots,c^{n-1}$ form a basis of $H^*(P(V);R)$ over $H^*(B;R)$. In particular $\pi^*\colon H^*(B;R)\to H^*(P(V);R)$ is injective. There are unique classes $a_i\in H^{2i}(B;R)$ with

   $$
   c^n+\pi^*a_1\cup c^{n-1}+\dots+\pi^*a_n=0,
   $$

   and $H^*(P(V);R)$ is isomorphic to the quotient of the polynomial ring $H^*(B;R)[t]$, in which $t$ commutes with all elements, by the ideal generated by $t^n+a_1t^{n-1}+\dots+a_n$.
1. A map $g$ as in (2) exists for some $N$ if $B$ is a finite CW complex.

:::

:::{prf:proof}
(1) The map $\mathbb C^n\setminus\{0\}\to\mathbb{CP}^{n-1}$, $v\mapsto[v]$, is continuous, surjective, and open, since $v\mapsto v/|v|$ is open and the projection of $S^{2n-1}$ onto the orbit space of a group of homeomorphisms is open. Let $U\subseteq B$ be an open set with a linear trivialisation $p^{-1}(U)\cong U\times\mathbb C^n$. The map

$$
U\times(\mathbb C^n\setminus\{0\})\to U\times\mathbb{CP}^{n-1}
$$

is an open continuous surjection, hence a quotient map. So the open set $\pi^{-1}(U)$ of $P(V)$ is homeomorphic to $U\times\mathbb{CP}^{n-1}$ over $U$.

(2) On the fibre over $b\in B$ the map $[v]\mapsto[g(v)]$ is given by an injective linear map $\mathbb C^n\to\mathbb C^N$. By part (i) of the proof of {prf:ref}`thm-cohomology-projective-spaces` and by the theorem itself the restrictions of $1,c,\dots,c^{n-1}$ to the fibre form a basis of its cohomology. For $n=1$ the fibre is a point. So {prf:ref}`thm-leray-hirsch` applies. Since $1$ is an element of the basis, $\pi^*$ is injective. The classes $-a_i$ are the coefficients of $c^n$. Since $c$ has even degree, it commutes with all elements of $H^*(P(V);R)$. So $t\mapsto c$ defines a surjective homomorphism of rings from $H^*(B;R)[t]$ to $H^*(P(V);R)$ whose kernel contains $f=t^n+a_1t^{n-1}+\dots+a_n$. The coefficients of $f$ have even degrees and commute with all elements of $H^*(B;R)$. By division by the monic polynomial $f$ every polynomial is congruent modulo the ideal $(f)$ to a polynomial of degree less than $n$ in $t$, and a polynomial of this kind in the kernel is zero.

(3) The space $B$ is compact by {prf:ref}`prop-cw-compact-subsets`. It is a Hausdorff space, and so it is normal ({prf:ref}`thm-compact-normal`). Let $U_1,\dots,U_r$ be open sets that cover $B$, with linear trivialisations $v\mapsto(p(v),h_i(v))$ of $p$ over $U_i$, and let $f_1,\dots,f_r$ be a partition of unity with $\operatorname{supp}(f_i)\subseteq U_i$. The map

$$
g\colon V\to(\mathbb C^n)^r,\qquad g(v)=\bigl(f_i(p(v))\,h_i(v)\bigr)_{i=1,\dots,r},
$$

where the $i$-th component is zero for $p(v)\notin U_i$, is continuous and linear on every fibre. It is injective on every fibre, since for every $b\in B$ there is an $i$ with $f_i(b)\neq0$. If $nr=1$, we add a component that is zero.
:::

The classes $a_i$ depend on the choice of the generator of $H^2(\mathbb{CP}^{N-1};R)$. For $R=\mathbb Z$ they are, up to signs that depend on conventions, the Chern classes of the vector bundle. The same proofs show the corresponding theorem for real vector bundles, with $\mathbb{RP}^{n-1}$, the coefficients $\mathbb F_2$, and a class $c$ of degree $1$.

% history

Massey describes the beginning of the theory in his history of cohomology {cite:p}`Massey1999`.
Alexander and Kolmogoroff presented cohomology with a product independently of each other at a
conference in Moscow in 1935. The first form of the product was not yet the present one. Čech and
Whitney soon found the definition with an ordering of the vertices of a simplicial complex. Čech
published it in 1936, with complete proofs for finite simplicial complexes, together with the cap
product and a proof of Poincaré duality. Whitney's paper of 1938 treats more general complexes and
the behaviour of the products under continuous maps, and it apparently introduced the words
cocycle, coboundary, cohomology, cup product, and cap product. In his book of 1942 Lefschetz
explained the cup product by means of the diagonal map $X\to X\times X$ {cite:p}`Lefschetz1942`
(p. 589 of {cite}`Massey1999`).

The definitions on this page and the proofs of the first rules follow Hatcher's book
{cite:p}`Hatcher2002`. The signs in the cup and cap products of tom Dieck {cite:p}`tomDieck2008`
are different. Hatcher proves graded commutativity with an explicit chain homotopy. Here it is
constructed by induction from the contractibility of the simplices. Munkres, Krantz, and Parks
treat the cup product of simplicial complexes in detail {cite:p}`MunkresKrantzParks2025`.

The Leray–Hirsch theorem is proved in the books of Spanier {cite:p}`Spanier1966`, Hatcher, and tom
Dieck in several forms. In the book of Hatcher the proof is by induction over the skeletons of the
base, as here. Hatcher computes the cohomology rings of projective spaces by means of relative cup
products in Euclidean spaces, and he deduces the Künneth formula from a comparison of cohomology
theories. On this page both follow from the Leray–Hirsch theorem. The proof for projective spaces
uses the space of pairs of a line in $\mathbb K^n$ and a line in the sum of $\mathbb K$ and the
first line, which is a projective bundle over $\mathbb{KP}^{n-1}$ and maps to $\mathbb{KP}^n$. The
formula for projective bundles is the starting point of a definition of Chern classes (Section
19.2 of {cite}`tomDieck2008`).

% formalisation-note

The cup product, the cap product, and the cross product are formalised in Tau Ceti, by the Tau Ceti contributors, in the folder `Cohomology` of `TauCeti/AlgebraicTopology`. The products of cohomology are in its folder `Cup`, and the sign rule is in `GradedCommutativity.lean`. The folder `Cap` contains the cap product, the folder `LerayHirsch` contains cases of the Leray–Hirsch theorem, and `Kunneth.lean` contains the Künneth theorem. The cohomology rings of the real projective spaces are in the folder `Cellular/RealProjective/Cohomology` of `TauCeti/AlgebraicTopology`, and those of the tori are in the folder `AddCircle` and in the file `Torus.lean` of the folder `Cohomology`. The cup product of simplicial cohomology, the cohomology rings of the closed surfaces other than the sphere, the torus, and the projective plane, and the ring structure for complex projective spaces were not found in Mathlib or in Tau Ceti at the commits used here.
