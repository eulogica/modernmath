(sec-complete-varieties)=
# Complete varieties

A variety $X$ is complete if for every variety $Y$ the projection from $X\times Y$ to $Y$ takes closed sets to closed sets. Among the varieties the complete ones play the part that the compact spaces play among
the topological spaces, and over the complex numbers they are the varieties that are compact in the classical topology. All projective varieties are complete. The affine line is not complete, because
the projection of the hyperbola $xy=1$ to the $y$-axis is not closed.

This page contains the definition ({prf:ref}`def-complete-variety`), the main theorem of elimination theory ({prf:ref}`thm-main-theorem-of-elimination-theory`), subvarieties, products, and
images ({prf:ref}`prop-permanence-of-complete-varieties`), the completeness of projective varieties ({prf:ref}`cor-projective-varieties-are-complete`), and systems of
forms with a common zero ({prf:ref}`ex-common-zeros-of-forms`); regular functions on complete varieties ({prf:ref}`prop-regular-functions-on-complete-varieties`), the intersection with hypersurfaces
({prf:ref}`cor-infinite-closed-sets-meet-hypersurfaces`), and reducible forms ({prf:ref}`ex-reducible-forms`); the rigidity lemma ({prf:ref}`thm-rigidity-lemma`) and complete algebraic groups
({prf:ref}`def-abelian-variety` and {prf:ref}`thm-complete-algebraic-groups`); Chow's lemma ({prf:ref}`thm-chow-lemma`); and the classical topology of complex varieties
({prf:ref}`def-classical-topology`, {prf:ref}`prop-classical-topology`, {prf:ref}`thm-density-in-the-classical-topology`, and {prf:ref}`thm-complete-complex-varieties`).

**Conventions.** On this page $k$ is an algebraically closed field, and varieties are varieties over $k$ in the sense of {prf:ref}`def-algebraic-variety`. They can be reducible, and the empty set is a variety. The
notation for projective spaces is that of [](#sec-projective-varieties). The projections from $X\times Y$ to $X$ and $Y$ are written $\operatorname{pr}_X$ and $\operatorname{pr}_Y$.

(sec-completeness-and-elimination)=
## Completeness and elimination

:::{prf:definition} Complete variety
:label: def-complete-variety

A variety $X$ is *complete* if for every variety $Y$ the projection $\operatorname{pr}_Y\colon X\times Y\to Y$ is a closed map.
:::

:::{prf:theorem} Main theorem of elimination theory
:label: thm-main-theorem-of-elimination-theory

Let $m\geq0$.

1. Let $Y$ be an affine variety, and let $f_1,\dots,f_r\in k[Y][T_0,\dots,T_m]$ be homogeneous polynomials. The set of the points $y\in Y$ for which the polynomials
   $f_1(y,T),\dots,f_r(y,T)\in k[T_0,\dots,T_m]$ have a common zero in $\mathbb{P}^m$ is closed in $Y$.
1. The projective space $\mathbb{P}^m$ is complete.

:::

:::{prf:proof}
(1) Let $S_e$ be the space of the homogeneous polynomials of degree $e$ in $k[T_0,\dots,T_m]$, with $S_e=0$ for $e<0$, and let $d_i$ be the degree of $f_i$ (with any choice of $d_i$ if $f_i=0$). By {prf:ref}`thm-homogeneous-nullstellensatz`(1) the polynomials
$f_i(y,T)$ have no common zero if and only if there is $d\geq0$ such that the ideal that they generate contains $S_d$. This means that the linear map
$$
\lambda_{d,y}\colon S_{d-d_1}\oplus\dots\oplus S_{d-d_r}\to S_d,\qquad(g_1,\dots,g_r)\mapsto\sum_{i=1}^rg_i(T)f_i(y,T),
$$
is surjective. With respect to the bases of monomials the entries of the matrix of $\lambda_{d,y}$ are the values at $y$ of coefficients of the polynomials $f_i$, or $0$. By {prf:ref}`prop-rank-and-minors` the map $\lambda_{d,y}$ is
surjective if and only if one of the subdeterminants of size $\dim S_d$ of this matrix is not $0$. The subdeterminants are the values at $y$ of elements of $k[Y]$. So the set $U_d$ of the points $y$ for which $\lambda_{d,y}$ is surjective is
open in $Y$, and the set in the theorem is the complement of $\bigcup_{d\geq0}U_d$.

(2) Let $Y$ be a variety and let $Z\subseteq\mathbb{P}^m\times Y$ be closed. A subset of $Y$ is closed if its intersections with the members of an open cover of $Y$ are closed in these members. If $V$ is an affine open subset of $Y$, then
$\operatorname{pr}_Y(Z)\cap V$ is the image of the closed subset $Z\cap(\mathbb{P}^m\times V)$ of $\mathbb{P}^m\times V$. So we can assume that $Y$ is affine. By {prf:ref}`prop-closed-subsets-of-products-with-projective-spaces`(2) $Z$ is the set of the common zeros of
finitely many homogeneous polynomials $f_1,\dots,f_r\in k[Y][T_0,\dots,T_m]$. Then $\operatorname{pr}_Y(Z)$ is the set in (1).
:::

:::{prf:proposition} Subvarieties, products, and images
:label: prop-permanence-of-complete-varieties

Let $X$ be a complete variety.

1. Every closed subvariety of $X$ is complete. Conversely a variety is complete if all its irreducible components are complete.
1. If $X'$ is a complete variety, then $X\times X'$ is complete.
1. Let $\varphi\colon X\to Y$ be a morphism to a variety $Y$. Then $\varphi$ is a closed map, and the closed subvariety $\varphi(X)$ of $Y$ is complete.
1. If $X$ is a subvariety of a variety $Y$ and dense in $Y$, then $X=Y$.

:::

:::{prf:proof}
Let $Z$ be a variety.

(1) If $X'\subseteq X$ is closed, then $X'\times Z$ is a closed subvariety of $X\times Z$ by {prf:ref}`thm-products-of-prevarieties`(2). So the closed subsets of $X'\times Z$ are closed in $X\times Z$, and their images in $Z$ are closed. Now let $V$ be a variety with the
irreducible components $V_1,\dots,V_r$, all of them complete. If $C\subseteq V\times Z$ is closed, then its image in $Z$ is the union of the images of the sets $C\cap(V_i\times Z)$, which are closed.

(2) The projection from $X\times X'\times Z$ to $Z$ is the composite of the projections $X\times(X'\times Z)\to X'\times Z$ and $X'\times Z\to Z$, which are closed maps.

(3) Let $C\subseteq X$ be closed. The graph of $\varphi|_C\colon C\to Y$ is closed in $C\times Y$ by {prf:ref}`prop-permanence-of-varieties`(3), and $\varphi(C)$ is its image under the projection to $Y$. As $C$ is complete by (1), $\varphi(C)$ is closed. Let $W=\varphi(X)$. The
map $\varphi\times\operatorname{id}\colon X\times Z\to W\times Z$ is a surjective morphism. If $D\subseteq W\times Z$ is closed, then the image of $D$ in $Z$ is equal to the image of the closed set $(\varphi\times\operatorname{id})^{-1}(D)$, and so it is closed.

(4) By (3), applied to the inclusion, $X$ is closed in $Y$.
:::

:::{prf:corollary} Projective varieties are complete
:label: cor-projective-varieties-are-complete

1. All projective varieties are complete. In particular every morphism from a projective variety to a variety is a closed map.
1. A quasi-projective variety is complete if and only if it is projective. If a locally closed subset of $\mathbb{P}^n$ is a complete variety, then it is closed.

:::

:::{prf:proof}
(1) A projective variety is isomorphic to a closed subvariety of some $\mathbb{P}^m$. So the statement follows from {prf:ref}`thm-main-theorem-of-elimination-theory`(2) and {prf:ref}`prop-permanence-of-complete-varieties`. (2) The second statement is
{prf:ref}`prop-permanence-of-complete-varieties`(3) for the inclusion in $\mathbb{P}^n$, and the first one follows from it and from (1).
:::

:::{prf:example} Forms with a common zero
:label: ex-common-zeros-of-forms

1. The affine line $\mathbb{A}^1$ is not complete. The set $\{(x,y):xy=1\}$ is closed in $\mathbb{A}^1\times\mathbb{A}^1$, and its image under the second projection is $\mathbb{A}^1\setminus\{0\}$, which is not closed.
1. Let $d_1,\dots,d_r\geq1$, and let $S_d$ be the space of the homogeneous polynomials of degree $d$ in $k[T_0,\dots,T_m]$. We regard the vector space $S_{d_1}\times\dots\times S_{d_r}$ as an affine space, with the coefficients as
   coordinates. The set of the families $(F_1,\dots,F_r)$ in it that have a common zero in $\mathbb{P}^m$ is closed.
1. Let $m=1$ and $r=2$, and write $d$ and $e$ for the two degrees. Then the closed set in (2) is the set of the zeros of one polynomial in the coefficients of $F\in S_d$ and $G\in S_e$, the *resultant*. It is the
   determinant, with respect to the bases of monomials, of the linear map
   $$
   \rho_{F,G}\colon S_{e-1}\times S_{d-1}\to S_{d+e-1},\qquad(A,B)\mapsto AF+BG.
   $$

:::

:::{prf:proof}
(1) The image does not contain $0$, and it is infinite, but a closed subset of $\mathbb{A}^1$ that is not $\mathbb{A}^1$ is finite.

(2) This is {prf:ref}`thm-main-theorem-of-elimination-theory`(1) for the affine space $Y$ of all families and for the polynomials whose coefficients are the coordinate functions.

(3) Both spaces have dimension $d+e$. If $F$ and $G$ have a common zero $p$, then all elements in the image of $\rho_{F,G}$ vanish at $p$. As $T_0^{d+e-1}$ and $T_1^{d+e-1}$ do not both vanish at $p$, the map is not surjective. Now suppose that $F$ and $G$ have no
common zero. Then both are different from $0$, because homogeneous polynomials of positive degree in two variables have zeros in $\mathbb{P}^1$. For the same reason they have no common factor of positive degree, since the factors of a homogeneous polynomial are homogeneous. Let
$AF+BG=0$. In the unique factorisation domain $k[T_0,T_1]$ ({prf:ref}`thm-polynomial-rings-over-ufds`) it follows that $F$ divides $B$. As the degree $d-1$ of the elements of $S_{d-1}$ is less than $d$, we have $B=0$, and then $A=0$. So $\rho_{F,G}$ is injective, and its determinant is not $0$.
:::

(sec-consequences-of-completeness)=
## Consequences

:::{prf:proposition} Regular functions on complete varieties
:label: prop-regular-functions-on-complete-varieties

1. All regular functions on a connected complete variety are constant.
1. Every morphism from a connected complete variety to an affine variety is constant.
1. A variety is complete and affine if and only if it is a finite set.

:::

:::{prf:proof}
(1) Let $f$ be a regular function on the connected complete variety $X$. We regard $f$ as a morphism to $\mathbb{A}^1$ and compose it with the open embedding $\mathbb{A}^1\to\mathbb{P}^1$, $t\mapsto[1,t]$. By
{prf:ref}`prop-permanence-of-complete-varieties`(3) the image is closed in $\mathbb{P}^1$. It does not contain $[0,1]$. A closed subset of $\mathbb{P}^1$ that is not $\mathbb{P}^1$ is contained in the set of the zeros of a homogeneous polynomial that is not $0$, and so it is
finite. Hence $f(X)$ is a finite subset of $\mathbb{A}^1$. Its points are closed, so it is a discrete space. By {prf:ref}`thm-connected-image` it is connected, and it consists of one point.

(2) A morphism to a closed subset of $\mathbb{A}^n$ is given by $n$ regular functions, which are constant by (1).

(3) Let $X$ be complete and affine. As $X$ is a Noetherian space, it is the union of finitely many irreducible components. They are connected, closed in $X$, and hence complete and affine. By (2) the identity map of each of them is constant. So $X$ is finite. Conversely let $X$ be a variety with finitely many
points. The points are closed, since they are closed in affine open subsets. So $X$ is a discrete space, and all functions on $X$ are regular, because constant functions are regular and regularity is a local property. The same is true for a set of the same number of points in $\mathbb{A}^1$ or in
$\mathbb{P}^1$. Hence $X$ is affine and projective, and it is complete by {prf:ref}`cor-projective-varieties-are-complete`.
:::

:::{prf:corollary} Intersections with hypersurfaces
:label: cor-infinite-closed-sets-meet-hypersurfaces

1. Let $X\subseteq\mathbb{P}^n$ be an infinite closed set and $F\in k[T_0,\dots,T_n]$ a homogeneous polynomial of positive degree. Then $X\cap\mathcal{V}_+(F)\neq\varnothing$.
1. A closed subset $X$ of $\mathbb{P}^n$ is finite if and only if there is a hypersurface, or equivalently a hyperplane, that has no common point with $X$.
1. Let $n\geq2$, and let $F,G\in k[T_0,\dots,T_n]$ be homogeneous polynomials of positive degree. Then $F$ and $G$ have a common zero in $\mathbb{P}^n$. In particular any two curves $\mathcal{V}_+(F)$ and $\mathcal{V}_+(G)$ in $\mathbb{P}^2$ meet.

:::

:::{prf:proof}
(1) If the intersection is empty, then $F\neq0$, and $X=X\setminus\mathcal{V}_+(F)$ is an affine variety by {prf:ref}`thm-principal-open-subsets-of-projective-varieties`. It is also complete. So it is finite by {prf:ref}`prop-regular-functions-on-complete-varieties`(3), a
contradiction.

(2) By (1) it remains to find a hyperplane that does not contain any of finitely many points $[x^{(1)}],\dots,[x^{(r)}]$. The product of the linear forms $\sum_jx^{(l)}_jU_j$ for $l=1,\dots,r$ is a polynomial in $U_0,\dots,U_n$ that is not $0$. As $k$ is infinite, it has a value different from $0$ at some
$u\in k^{n+1}$. The hyperplane $\sum_ju_jT_j=0$ has the required property.

(3) If $F=0$, then every zero of $G$ is a common zero, and $G$ has zeros by (1) with $X=\mathbb{P}^n$. Let $F\neq0$. By (1) it is enough to show that $\mathcal{V}_+(F)$ is infinite. There is a point $p$ with $F(p)\neq0$. As $n\geq2$, there are infinitely many lines through $p$, and any two of them have only the
point $p$ in common. By (1) each of these lines contains a point of $\mathcal{V}_+(F)$, and this point is different from $p$.
:::

:::{prf:example} Reducible forms
:label: ex-reducible-forms

Let $n\geq1$ and $d\geq2$, and let $S_d$ be the space of the homogeneous polynomials of degree $d$ in $k[T_0,\dots,T_n]$. The points of the projective space $\mathbb{P}(S_d)$ are the classes $[F]$ of the polynomials $F\neq0$ in $S_d$.

1. The set of the points $[F]$ with a reducible polynomial $F$ is closed in $\mathbb{P}(S_d)$. It is different from $\mathbb{P}(S_d)$ if and only if $n\geq2$. So for $n\geq2$ the irreducible homogeneous polynomials of degree $d$ form a dense open subset.
1. The set of the points $[F]$ for which $F$ is divisible by the square of a polynomial of positive degree is closed.
1. The set of the points $[L^d]$ with a linear form $L\neq0$ is closed.

:::

:::{prf:proof}
The factors of a homogeneous polynomial are homogeneous. So the three sets are finite unions of the images of the maps
$$
\begin{aligned}
\mathbb{P}(S_a)\times\mathbb{P}(S_{d-a})&\to\mathbb{P}(S_d),\quad([G],[H])\mapsto[GH],&&1\leq a\leq d-1,\\
\mathbb{P}(S_a)\times\mathbb{P}(S_{d-2a})&\to\mathbb{P}(S_d),\quad([G],[H])\mapsto[G^2H],&&1\leq a\leq d/2,\\
\mathbb{P}(S_1)&\to\mathbb{P}(S_d),\quad[L]\mapsto[L^d].
\end{aligned}
$$
The coefficients of the products are polynomials in the coefficients of the factors, homogeneous in the coefficients of each factor. So these maps are morphisms by {prf:ref}`prop-morphisms-to-projective-spaces`(1). The varieties on the left side are projective by
{prf:ref}`cor-products-of-projective-varieties`, and the images are closed by {prf:ref}`cor-projective-varieties-are-complete`.

For $n=1$ every homogeneous polynomial of degree $d\geq2$ is a product of linear forms. For $n\geq2$ the polynomial $T_0^{d-1}T_1+T_2^d$ is irreducible, because it has degree $1$ in $T_1$ and its coefficients $T_0^{d-1}$ and $T_2^d$ have no common factor of positive degree. A nonempty open subset of the irreducible space
$\mathbb{P}(S_d)$ is dense.
:::

:::{prf:theorem} Rigidity lemma
:label: thm-rigidity-lemma

Let $X$ be a connected complete variety, let $Y$ be a connected variety, and let $\alpha\colon X\times Y\to Z$ be a morphism to a variety $Z$. Suppose that there is a point $y_0\in Y$ such that $\alpha$ is constant on $X\times\{y_0\}$. Then there is
exactly one morphism $\beta\colon Y\to Z$ with
$$
\alpha(x,y)=\beta(y)\qquad\text{for all }x\in X,\ y\in Y.
$$
If moreover $\alpha$ is constant on $\{x_0\}\times Y$ for some $x_0\in X$, then $\alpha$ is constant.
:::

:::{prf:proof}
We choose $x_0\in X$. If $\beta$ exists, then $\beta(y)=\alpha(x_0,y)$. We define $\beta$ by this formula. It is a morphism by {prf:ref}`thm-products-of-prevarieties`(4). Let $E$ be the set of the points $y\in Y$ with $\alpha(x,y)=\beta(y)$ for all $x\in X$. It contains $y_0$. For a
fixed $x\in X$ the maps $y\mapsto\alpha(x,y)$ and $\beta$ are morphisms from $Y$ to $Z$, and the set on which they agree is closed by {prf:ref}`thm-criteria-for-varieties`. So $E$ is closed, as an intersection of closed sets.

We show that $E$ is open. Let $y_1\in E$, and let $V$ be an affine open neighbourhood of $\beta(y_1)$ in $Z$. The set $C=(X\times Y)\setminus\alpha^{-1}(V)$ is closed. As $X$ is complete, $\operatorname{pr}_Y(C)$ is closed in $Y$. It does not contain $y_1$, because $\alpha(x,y_1)=\beta(y_1)\in V$ for all $x\in X$. Let
$y\in Y\setminus\operatorname{pr}_Y(C)$. Then $\alpha$ maps $X\times\{y\}$ to $V$. So $x\mapsto\alpha(x,y)$ is a morphism from the connected complete variety $X$ to the affine variety $V$, and it is constant by {prf:ref}`prop-regular-functions-on-complete-varieties`(2). Hence $y\in E$.

As $Y$ is connected, $E=Y$. If $\alpha$ is constant on $\{x_0\}\times Y$, then $\beta$ is constant.
:::

:::{prf:definition} Abelian variety
:label: def-abelian-variety

An *abelian variety* over $k$ is a connected algebraic group whose variety is complete.
:::

An abelian variety is irreducible by {prf:ref}`thm-identity-component-of-an-algebraic-group`. A common variant of the definition requires the variety to be projective. The two definitions are equivalent, but this is a theorem that is not proved
here.

:::{prf:theorem} Morphisms from abelian varieties to algebraic groups
:label: thm-complete-algebraic-groups

Let $A$ be an abelian variety with the neutral element $e$, let $G$ be an algebraic group, and let $\varphi\colon A\to G$ be a morphism of varieties.

1. The map $a\mapsto\varphi(e)^{-1}\varphi(a)$ is a homomorphism of algebraic groups. In particular $\varphi$ is a homomorphism if it takes $e$ to the neutral element of $G$.
1. The group $A$ is commutative.
1. If the variety $A$ has a second structure of an algebraic group with the same neutral element, then the two structures are equal.
1. If the variety $G$ is affine, for example if $G=\operatorname{GL}_n(k)$, then $\varphi$ is constant.

:::

:::{prf:proof}
(1) The left multiplication with $\varphi(e)^{-1}$ is a morphism from $G$ to $G$. So we can assume that $\varphi(e)$ is the neutral element $1$ of $G$. We consider the morphism
$$
\alpha\colon A\times A\to G,\qquad\alpha(a,b)=\varphi(ab)\varphi(b)^{-1}\varphi(a)^{-1}.
$$
We have $\alpha(a,e)=1$ and $\alpha(e,b)=1$ for all $a,b\in A$. By {prf:ref}`thm-rigidity-lemma` $\alpha$ is constant with the value $1$. So $\varphi(ab)=\varphi(a)\varphi(b)$.

(2) By (1) the inversion $a\mapsto a^{-1}$ is a homomorphism. So $(ab)^{-1}=a^{-1}b^{-1}=(ba)^{-1}$ for all $a,b\in A$, and $ab=ba$.

(3) By (1) the identity map is a homomorphism from the first structure to the second one.

(4) This is {prf:ref}`prop-regular-functions-on-complete-varieties`(2). The variety $\operatorname{GL}_n(k)$ is affine by {prf:ref}`ex-algebraic-groups`.
:::

(sec-chow-lemma)=
## Chow's lemma

:::{prf:theorem} Chow's lemma
:label: thm-chow-lemma

Let $X$ be an irreducible variety. There are $N\geq0$, an irreducible closed subset $\widetilde X$ of $X\times\mathbb{P}^N$, and a nonempty open subset $U$ of $X$ such that the projections $f\colon\widetilde X\to X$ and $g\colon\widetilde X\to\mathbb{P}^N$ have
the following properties:

1. $f$ is surjective, and it restricts to an isomorphism from $f^{-1}(U)$ to $U$;
1. $g(\widetilde X)$ is locally closed in $\mathbb{P}^N$, and $g$ is an isomorphism from $\widetilde X$ to $g(\widetilde X)$;
1. if $X$ is complete, then $g(\widetilde X)$ is closed in $\mathbb{P}^N$, and so $\widetilde X$ is a projective variety.

:::

:::{prf:proof}
Let $X=U_1\cup\dots\cup U_r$ be a cover by nonempty affine open subsets, and let $U=U_1\cap\dots\cap U_r$. As $X$ is irreducible, $U$ is not empty, and it is irreducible and dense in $X$. For every $i$ there is an isomorphism $\psi_i$ from $U_i$ to a closed subset of some affine space
$\mathbb{A}^{n_i}$, which we regard as an open subset of $\mathbb{P}^{n_i}$. Let $Y_i$ be the closure of $\psi_i(U_i)$ in $\mathbb{P}^{n_i}$. By {prf:ref}`prop-projective-closure`(1) $\psi_i(U_i)=Y_i\cap\mathbb{A}^{n_i}$ is open in $Y_i$. By
{prf:ref}`cor-products-of-projective-varieties` the product $Y=Y_1\times\dots\times Y_r$ is a projective variety, and we regard it as a closed subset of some $\mathbb{P}^N$. Let $p_i\colon Y\to Y_i$ be the projections.

Let $\psi\colon U\to Y$ be the morphism with the components $\psi_i|_U$, let $\Gamma=\{(u,\psi(u)):u\in U\}\subseteq X\times Y$, and let $\widetilde X$ be the closure of $\Gamma$ in $X\times Y$. As $\Gamma$ is the image of the irreducible space $U$, the sets $\Gamma$ and $\widetilde X$ are irreducible. Let
$f\colon\widetilde X\to X$ and $g\colon\widetilde X\to Y$ be the projections.

(1) By {prf:ref}`prop-permanence-of-varieties`(3) $\Gamma$ is closed in $U\times Y$, and $u\mapsto(u,\psi(u))$ is an isomorphism from $U$ to $\Gamma$. So $f^{-1}(U)=\widetilde X\cap(U\times Y)=\Gamma$, and $f$ gives an isomorphism from $\Gamma$ to $U$. As $Y$ is complete, $f(\widetilde X)$ is closed in $X$. It contains the
dense set $U$, and so $f$ is surjective.

(2) Let $W_i=p_i^{-1}(\psi_i(U_i))$, an open subset of $Y$. First we show that the sets $g^{-1}(W_i)$ cover $\widetilde X$. On the open subset $f^{-1}(U_i)$ of $\widetilde X$ we have two morphisms to $Y_i$, the maps $\psi_i\circ f$ and $p_i\circ g$. They agree on $\Gamma$, which is dense in $f^{-1}(U_i)$. By
{prf:ref}`prop-permanence-of-varieties`(4) they are equal. So $p_i(g(z))=\psi_i(f(z))\in\psi_i(U_i)$ for all $z\in f^{-1}(U_i)$, that is, $f^{-1}(U_i)\subseteq g^{-1}(W_i)$. The sets $f^{-1}(U_i)$ cover $\widetilde X$.

Now we show that $g$ restricts to an isomorphism from $g^{-1}(W_i)$ to a closed subset of $W_i$. Let $h_i\colon W_i\to X$ be the morphism $w\mapsto\psi_i^{-1}(p_i(w))$ to $U_i\subseteq X$. By {prf:ref}`prop-permanence-of-varieties`(3) the set $Z_i=\{(h_i(w),w):w\in W_i\}$ is closed in $X\times W_i$, and the projection to
$W_i$ is an isomorphism from $Z_i$ to $W_i$. For $u\in U$ we have $\psi(u)\in W_i$ and $h_i(\psi(u))=\psi_i^{-1}(\psi_i(u))=u$. So $\Gamma\subseteq Z_i$. The set $g^{-1}(W_i)=\widetilde X\cap(X\times W_i)$ is the closure of $\Gamma$ in $X\times W_i$. Hence it is a closed subset of $Z_i$, and the projection to $W_i$ maps it isomorphically to a
closed subset of $W_i$.

Let $W=W_1\cup\dots\cup W_r$. This is an open subset of $Y$ that contains $g(\widetilde X)$, and $g(\widetilde X)\cap W_i=g(g^{-1}(W_i))$ is closed in $W_i$ for every $i$. So $g(\widetilde X)$ is closed in $W$, and it is locally closed in $Y$ and in $\mathbb{P}^N$. By {prf:ref}`prop-induced-functions`(4) $g$ is an isomorphism from
$\widetilde X$ to $g(\widetilde X)$.

(3) If $X$ is complete, then the closed subvariety $\widetilde X$ of $X\times Y$ is complete by {prf:ref}`prop-permanence-of-complete-varieties`, and its image $g(\widetilde X)$ is closed.
:::

(sec-complex-varieties)=
## Complex varieties

In this subsection $k=\mathbb{C}$. Open and closed sets of the topology of a variety as a space with functions are called *Zariski-open* and *Zariski-closed*.

:::{prf:definition} Classical topology
:label: def-classical-topology

Let $X$ be a prevariety over $\mathbb{C}$. The *classical topology* on $X$ is the topology that has the sets
$$
B(U;f_1,\dots,f_r)=\{x\in U:|f_i(x)|<1\text{ for }1\leq i\leq r\}
$$
as a base, for all Zariski-open sets $U\subseteq X$, all $r\geq0$, and all regular functions $f_1,\dots,f_r$ on $U$.
:::

These sets form a base of a topology, because the intersection of $B(U;f_1,\dots,f_r)$ and $B(V;g_1,\dots,g_s)$ is the set $B(U\cap V;f_1,\dots,f_r,g_1,\dots,g_s)$, with the restricted functions. The classical topology is finer than the Zariski topology. It is the coarsest topology for which all
Zariski-open sets are open and all regular functions on them are continuous, since $|f(x)-c|<\varepsilon$ means that $|\varepsilon^{-1}(f(x)-c)|<1$.

:::{prf:proposition} Properties of the classical topology
:label: prop-classical-topology

Let $X$ and $Y$ be prevarieties over $\mathbb{C}$.

1. Morphisms are continuous for the classical topologies.
1. The classical topology of a subvariety $Z$ of $X$ is the topology that is induced by the classical topology of $X$. The classical topology of $\mathbb{A}^n=\mathbb{C}^n$ is the usual topology. So a Zariski-closed subset of $\mathbb{C}^n$ has the topology that is induced by the usual
   topology.
1. The classical topology of $X\times Y$ is the product of the classical topologies of $X$ and $Y$.
1. If $X$ is a variety, then it is a Hausdorff space for the classical topology.
1. Projective varieties over $\mathbb{C}$ are compact for the classical topology.

:::

:::{prf:proof}
(1) If $\varphi\colon X\to Y$ is a morphism, then the preimage of $B(V;f_1,\dots,f_r)$ is the set $B(\varphi^{-1}(V);f_1\circ\varphi,\dots,f_r\circ\varphi)$.

(2) By (1) the inclusion $Z\to X$ is continuous. So the classical topology of $Z$ is finer than the induced one, or equal to it. Let $W\subseteq Z$ be Zariski-open, let $f_1,\dots,f_r$ be regular functions on $W$, and let $z\in B(W;f_1,\dots,f_r)$. By the definition of the induced functions there are a
Zariski-open neighbourhood $U$ of $z$ in $X$ with $U\cap Z\subseteq W$ and regular functions $g_i$ on $U$ with $g_i=f_i$ on $U\cap Z$. Then $B(U;g_1,\dots,g_r)\cap Z$ is a neighbourhood of $z$ for the induced topology that is contained in $B(W;f_1,\dots,f_r)$. So the two topologies are equal. In
$\mathbb{C}^n$ the coordinates are regular functions. So the classical topology is finer than the usual one, or equal to it. Polynomials are continuous for the usual topology. So Zariski-open sets are open for the usual topology, and regular functions are continuous on them, because locally they are quotients of
polynomials. Hence the two topologies are equal.

(3) By (1) the projections are continuous, so the classical topology of $X\times Y$ is finer than the product topology, or equal to it. The sets $X'\times Y'$ with affine Zariski-open sets $X'\subseteq X$ and $Y'\subseteq Y$ cover $X\times Y$, and they are open for both topologies. By (2) it is enough to compare the topologies on such a
set, and we can assume that $X'\subseteq\mathbb{C}^m$ and $Y'\subseteq\mathbb{C}^n$ are Zariski-closed. Then both topologies are induced by the usual topology of $\mathbb{C}^{m+n}$.

(4) The diagonal is Zariski-closed in $X\times X$. So it is closed for the classical topology, which is the product topology by (3). By {prf:ref}`thm-hausdorff-criteria` $X$ is a Hausdorff space.

(5) The set of the points $x\in\mathbb{C}^{n+1}$ with $|x_0|^2+\dots+|x_n|^2=1$ is closed and bounded, so it is compact by {prf:ref}`thm-heine-borel`. The morphism $x\mapsto[x]$ from $\mathbb{C}^{n+1}\setminus\{0\}$ to $\mathbb{P}^n$ is continuous and maps it onto $\mathbb{P}^n$. So $\mathbb{P}^n$ is compact, and its
Zariski-closed subsets are closed for the classical topology, and hence compact, by {prf:ref}`prop-compact-sets`.
:::

:::{prf:theorem} Density in the classical topology
:label: thm-density-in-the-classical-topology

Let $X$ be a prevariety over $\mathbb{C}$.

1. If $X$ is irreducible, then every nonempty Zariski-open subset of $X$ is dense in $X$ for the classical topology.
1. Let $Z\subseteq X$ be a finite union of subsets that are locally closed in the Zariski topology. Then $Z$ has the same closure for the Zariski topology and for the classical topology. In particular $Z$ is Zariski-closed if and only if it is closed for the
   classical topology.

:::

:::{prf:proof}
(1) Let $U$ be a nonempty Zariski-open subset of $X$ and $x\in X$. We have to find a sequence in $U$ that converges to $x$ for the classical topology. We can replace $X$ by an affine open neighbourhood $X'$ of $x$, and $U$ by $U\cap X'$, which is not empty as $X$ is irreducible. So let $X$ be a
Zariski-closed subset of $\mathbb{C}^n$, with the coordinate functions $y_1,\dots,y_n\in B=\mathbb{C}[X]$. The ring $B$ is an integral domain.

By {prf:ref}`prop-finite-morphisms-of-affine-varieties`(4) there is a finite surjective morphism $\varphi\colon X\to\mathbb{C}^d$. We regard $A=\mathbb{C}[t_1,\dots,t_d]$ as a subring of $B$. Then $B$ is integral over $A$.

*Step 1.* There is a polynomial $a\neq0$ in $A$ such that all points $x'\in X$ with $a(\varphi(x'))\neq0$ are in $U$. To see this, we choose $h\in B$ with $h\neq0$ that vanishes on $X\setminus U$, and an equation $h^m+a_1h^{m-1}+\dots+a_m=0$ with $a_i\in A$ and the least possible $m\geq1$. Then $a_m\neq0$, because otherwise we
could divide by $h$ and get an equation of smaller degree, or $h=0$. If $x'\in X\setminus U$, then $h(x')=0$, and so $a_m(\varphi(x'))=0$. We take $a=a_m$.

*Step 2.* Let $p=\varphi(x)$. There is a sequence $(p_\nu)$ in $\mathbb{C}^d$ that converges to $p$ with $a(p_\nu)\neq0$ for all $\nu$. Indeed, let $q$ be a point with $a(q)\neq0$. The polynomial $a(p+s(q-p))$ in the variable $s$ is not $0$, so it has only finitely many zeros. We take $p_\nu=p+s_\nu(q-p)$ for a suitable sequence
$s_\nu\to0$.

*Step 3.* We construct points $x_\nu\in X$ with $\varphi(x_\nu)=p_\nu$ that converge to $x$ after passing to a subsequence. They are in $U$ by Step 1. The fibre $\varphi^{-1}(p)$ is a finite set $\{x,x_2',\dots,x_r'\}$. There is a function $w\in B$, for example a suitable linear combination of the functions $y_j-y_j(x)$, with $w(x)=0$ and
$w(x_i')\neq0$ for all $i$. Let $F\in K[T]$ be the minimal polynomial of $w$ over the field of fractions $K$ of $A$. We have $FG=H$ with a monic polynomial $H\in A[T]$ and a monic polynomial $G\in K[T]$. Let $c,c'\in K^\times$ such that $cF$ and $c'G$
are primitive polynomials in $A[T]$. Their leading coefficients are $c$ and $c'$, so $c,c'\in A$. By Gauss's lemma ({prf:ref}`lem-gauss-lemma-polynomials`(2)) $cc'H$ is primitive. So $cc'$ is a unit of $A$, and $F\in A[T]$. If $P\in A[T]$ and $P(w)=0$, then the remainder of $P$ on division by
the monic polynomial $F$ is $0$. So the kernel of the homomorphism $A[T]\to B$ with $T\mapsto w$ is generated by $F$. Hence
$$
X'=\{(q,\zeta)\in\mathbb{C}^d\times\mathbb{C}:F(q,\zeta)=0\}
$$
is an affine variety with the coordinate ring $A[T]/(F)$, and the morphism $(\varphi,w)\colon X\to X'$ belongs to an injective homomorphism $A[T]/(F)\to B$. This morphism is finite, because $B$ is a finitely generated module over $A$. By {prf:ref}`prop-finite-morphisms-of-affine-varieties`(1) it is surjective.

Let $F=T^e+b_1T^{e-1}+\dots+b_e$. As $w(x)=0$, we have $b_e(p)=F(p,0)=0$. The product of the zeros of the polynomial $F(p_\nu,T)$ is $\pm b_e(p_\nu)$. So it has a zero $\zeta_\nu$ with $|\zeta_\nu|\leq|b_e(p_\nu)|^{1/e}$, and $\zeta_\nu\to0$ because $b_e(p_\nu)\to b_e(p)=0$. As $(\varphi,w)$ is surjective, there is a point
$x_\nu\in X$ with $\varphi(x_\nu)=p_\nu$ and $w(x_\nu)=\zeta_\nu$.

The sequence $(x_\nu)$ is bounded in $\mathbb{C}^n$. In fact, every $y_j$ satisfies an equation $y_j^l+c_1y_j^{l-1}+\dots+c_l=0$ with $c_i\in A$. The numbers $c_i(p_\nu)$ are bounded, and a zero $\zeta$ of a monic polynomial with the lower coefficients $\gamma_1,\dots,\gamma_l$ satisfies $|\zeta|\leq1+\max_i|\gamma_i|$. So the
numbers $y_j(x_\nu)$ are bounded. By {prf:ref}`prop-bounded-sequences` a subsequence converges to a point $x'$ of $\mathbb{C}^n$. As $X$ is closed, $x'\in X$. By continuity $\varphi(x')=p$ and $w(x')=0$. So $x'=x$.

(2) A set that is closed for the Zariski topology is closed for the classical topology. So the classical closure of $Z$ is contained in the Zariski closure. For the other inclusion we can assume that $Z$ is locally closed, because the closure of a finite union is the union of the closures. As $Z$ is the union of its finitely many
irreducible components, which are also locally closed, we can assume that $Z$ is irreducible. Then the Zariski closure $\overline Z$ is irreducible, and $Z$ is Zariski-open in $\overline Z$. By (1) $Z$ is dense in $\overline Z$ for the classical topology.
:::

:::{prf:theorem} Completeness and compactness
:label: thm-complete-complex-varieties

A variety over $\mathbb{C}$ is complete if and only if it is compact for the classical topology.
:::

:::{prf:proof}
Let $X$ be a variety over $\mathbb{C}$ with the irreducible components $X_1,\dots,X_s$. They are closed in $X$ for both topologies. By {prf:ref}`prop-permanence-of-complete-varieties`(1) $X$ is complete if and only if all $X_i$ are complete, and by {prf:ref}`prop-compact-sets` $X$ is compact if and only if all $X_i$ are compact. So
we can assume that $X$ is irreducible. Let $f\colon\widetilde X\to X$ and $g\colon\widetilde X\to\mathbb{P}^N$ be as in {prf:ref}`thm-chow-lemma`.

If $X$ is complete, then $\widetilde X$ is a projective variety, and it is compact by {prf:ref}`prop-classical-topology`(5). As $f$ is continuous and surjective, $X$ is compact.

Conversely let $X$ be compact. By {prf:ref}`prop-classical-topology`(3) and {prf:ref}`thm-tychonoff` the space $X\times\mathbb{P}^N$ is compact for the classical topology, and so is its closed subset $\widetilde X$. Then $g(\widetilde X)$ is a compact subset of the Hausdorff space $\mathbb{P}^N$. By {prf:ref}`thm-compact-sets-hausdorff` it is closed for the classical
topology. As $g(\widetilde X)$ is locally closed in the Zariski topology, it is Zariski-closed by {prf:ref}`thm-density-in-the-classical-topology`(2). So $\widetilde X\cong g(\widetilde X)$ is a projective variety, and it is complete. Hence $X=f(\widetilde X)$ is complete by
{prf:ref}`prop-permanence-of-complete-varieties`(3).
:::

% history

Weil defined complete abstract varieties in 1946 (Chapter VII, §1, p. 168 of {cite}`Weil1946`).
The definition by closed projections is that of Mumford's lectures (Chapter I, Section 9, p. 54 of
{cite}`Mumford1999`), which derive it from the main theorem of elimination theory: the condition
that a system of homogeneous equations has a solution different from $0$ is expressed by
polynomial equations for the coefficients. In the language of schemes the corresponding notion is
that of a proper morphism, which is in Grothendieck and Dieudonné's work (§5.4 of {cite}`EGAII`),
and the theorem on projective spaces is a part of the statement that projective morphisms are
proper (Théorème 5.5.3 of {cite}`EGAII`).

The proof of the elimination theorem on this page, with the rank of a matrix, is close to that of
Shafarevich (Chapter 1, Section 5.2, pp. 57–59 of {cite}`Shafarevich2013One`). Mumford attributes
his proof, which uses Nakayama's lemma, to Grothendieck (pp. 55–56 of {cite}`Mumford1999`). The
theorem that the image of a projective variety is closed, its corollaries on regular functions and
on maps to affine varieties, and the example of reducible forms are in the same section of
Shafarevich's book. Subvarieties, products, and images are in Mumford's lectures (p. 55 of
{cite}`Mumford1999`) and in Borel's book (Section AG.7.4, pp. 18–19 of {cite}`Borel1991`). The
intersection of closed sets with hypersurfaces is a part of Theorem 2* in Section 7 of the first
chapter of Mumford's lectures (Chapter I, Section 7 of {cite}`Mumford1999`), which also gives the
dimension, and an exercise of Hartshorne (Exercise I.3.7 of {cite}`Hartshorne1977`). In
Shafarevich's book the dimension of a projective variety is described by the linear subspaces that
do not meet it, and it is proved there that any two curves in the projective plane meet (Chapter 1,
Section 6.2, p. 71 of {cite}`Shafarevich2013One`).

The rigidity lemma and its consequences for abelian varieties are given as here by Vakil (Section
11.4, pp. 246–248 of {cite}`Vakil2025`), for irreducible varieties. Examples of abelian varieties
are the elliptic curves, whose addition is a morphism (Proposition IV.4.8 of
{cite}`Hartshorne1977`). According to Hartshorne's survey (Remark II.4.10.2 of
{cite}`Hartshorne1977`), Weil showed that all abelian varieties are projective, all complete
curves and all nonsingular complete surfaces are projective, Nagata found a complete variety that
is not projective, and there are such examples that are nonsingular of dimension $3$. An example
of Hironaka is described by Shafarevich (Chapter 6, Section 2.3 of {cite}`Shafarevich2013Two`).

Chow's lemma has this name already in the work of Grothendieck and Dieudonné (§5.6 of
{cite}`EGAII`), where it is proved for schemes. The proof on this page follows Shafarevich
(Chapter 6, Section 2.1, pp. 68–70 of {cite}`Shafarevich2013Two`). The comparison of the Zariski
topology and the classical topology, with the proof of the density theorem, which Mumford bases on
suggestions of G. Stolzenberg, is in his lectures (Chapter I, Section 10, pp. 57–61 of
{cite}`Mumford1999`). There the compactness of a complete variety is deduced from Chow's lemma as
here, and the converse is proved with the theorem that images of constructible sets are
constructible.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Complete varieties correspond to schemes that are proper over a field. In Mathlib proper morphisms and the global functions on
them are in `Mathlib/AlgebraicGeometry/Morphisms/Proper.lean` (by Christian Merten and Andrew Yang), projective spectra are proved to be proper in
`Mathlib/AlgebraicGeometry/ProjectiveSpectrum/Proper.lean` (by Patience Ablett, Kevin Buzzard, Harald Carlens, Wayne Ng Kwing King, Michael Schlößer, Justus Springer, Andrew Yang, and Jujian Zhang), and the commutativity of
proper group schemes is in `Mathlib/AlgebraicGeometry/Group/Abelian.lean` (by Andrew Yang and Christian Merten). The resultant of two polynomials is in
`Mathlib/RingTheory/Polynomial/Resultant/Basic.lean` (by Kenny Lau, Anne Baanen, and Andrew Yang).

In Tau Ceti Chow's lemma is in `TauCeti/AlgebraicGeometry/Chow.lean` (by Axel Delaval, Jie Xu, and Shitan Xu). That projective schemes over a ring are proper is in
`TauCeti/AlgebraicGeometry/ProjectiveSpectrum/ProjectiveOver/Basic.lean` (by the Tau Ceti contributors, Axel Delaval, Jie Xu, and Shitan Xu). The rigidity lemma is in the directory `TauCeti/AlgebraicGeometry/Rigidity`, abelian varieties are in
`TauCeti/AlgebraicGeometry/AbelianVariety`, and the topology on the points of a scheme with values in a topological field is in `TauCeti/Topology/Algebra/PointTopology/Scheme` (all by the Tau Ceti contributors). That
fewer than $N$ polynomials in $N$ variables over an algebraically closed field, with the common zero $0$, have another common zero is in `TauCeti/RingTheory/MvPolynomial/CommonZero.lean`, and the compactness of the sets of zeros in complex projective spaces is in
`TauCeti/Topology/Algebra/Projectivization/ZeroLocus.lean` (both by the Tau Ceti contributors). The closedness of the set of the reducible forms, the density of Zariski-open sets in the classical topology, and the completeness of compact complex varieties were not found in either library.
