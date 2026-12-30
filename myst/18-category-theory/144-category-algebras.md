(sec-category-algebras)=
# Category algebras and EI categories


The category algebra of a category with finitely many objects has the morphisms of the category as a basis; the product of two morphisms is
their composite if they can be composed, and it is zero otherwise.

For example, a group is a category with one object, and its category algebra is the group algebra. If a category has two objects $X$ and $Y$
and only one morphism $f\colon X\to Y$ besides the two identities, then its category algebra over a field $k$ has the basis $1_X$, $1_Y$,
$f$ with $1_Yf=f=f1_X$, and it is isomorphic to the algebra of the lower triangular $2\times2$ matrices over $k$. A left module over this
algebra is the same as a linear map $M(X)\to M(Y)$, that is, a functor from the category to vector spaces, and a right module is the same as
a linear map $M(Y)\to M(X)$, that is, a contravariant functor.

A category is an EI category if every endomorphism in it is an isomorphism. Groups and partially ordered sets are examples, and so is the
category of the transitive actions of a finite group. In the algebra of such a category with finitely many objects the morphisms that are
not isomorphisms span a nilpotent ideal, and homological invariants of the algebra can be computed from the strings of such morphisms.

This page contains, as its main results, the theorem that the modules over the algebra of a category with finitely many objects are the
functors from the category to modules, also for linear categories ({prf:ref}`thm-modules-over-category-algebras`); the computation of the
groups $\mathrm{Tor}_n(S,S)$ for the algebra of an EI category, where $S$ is the subalgebra spanned by the isomorphisms, and of the global
dimension, by complexes that belong to the single morphisms ({prf:ref}`thm-homology-of-an-ei-category-algebra`); the theorem that the global
dimension is finite if and only if the orders of the automorphism groups are invertible, for finite automorphism groups and over a field
({prf:ref}`cor-finite-global-dimension-of-ei-category-algebras`); and the theorem that these complexes compute the reduced homology of the
partially ordered sets of proper factorisations if all morphisms are epimorphisms or all morphisms are monomorphisms
({prf:ref}`thm-factorisations-and-reduced-homology` and {prf:ref}`cor-global-dimension-and-factorisations`).

It also contains the definition of the category algebra ({prf:ref}`def-category-algebra`), with the comparison of equivalent categories
({prf:ref}`cor-algebras-of-equivalent-categories`) and the examples of groups and partially ordered sets ({prf:ref}`ex-category-algebras`);
the algebras of groupoids ({prf:ref}`prop-algebra-of-a-finite-groupoid`), permutation modules and balanced products
({prf:ref}`def-balanced-product-over-a-groupoid`), and the tensor products of permutation modules ({prf:ref}`lem-balanced-products`); the
definition of EI categories ({prf:ref}`def-ei-category`), their isomorphisms ({prf:ref}`lem-isomorphisms-in-an-ei-category`), and examples
({prf:ref}`ex-ei-categories`); strings of noninvertible morphisms ({prf:ref}`def-strings-in-an-ei-category`), the radical of the algebra
({prf:ref}`prop-radical-of-an-ei-category-algebra`), and its tensor powers ({prf:ref}`prop-strings-and-tensor-powers`); the complex of the
strings with a given composite ({prf:ref}`def-complex-of-factorisations`) and the partially ordered set of the proper factorisations of a
morphism ({prf:ref}`def-partially-ordered-set-of-factorisations`); the global dimensions that belong to partially ordered sets, to injective
maps of finite sets, and to the transitive actions of a finite group ({prf:ref}`ex-factorisations-in-ei-categories`); and a category for
which the complex of a morphism does not compute the reduced homology of its factorisations ({prf:ref}`ex-strings-that-are-not-chains`).

**Conventions.** Throughout, $k$ is a commutative ring. It is a field only where this is said. Rings are associative with a unit element,
and the zero ring is allowed. A *$k$-algebra* is a ring $A$ with a homomorphism of rings from $k$ to the centre of $A$, as on
[](#sec-morita-equivalence). Modules are *right* modules unless they are called left modules, and an ideal is two-sided. The category of
$k$-modules is $\mathbf{Mod}_k$, and the free $k$-module with the basis $X$ is written $k[X]$. An integer $m$ is *invertible in $k$* if
$m\cdot1$ is a unit of $k$. If $k$ is a field, this means that the characteristic of $k$ does not divide $m$.

The composite of $f\colon X\to Y$ and $g\colon Y\to Z$ is $gf$. A category with finitely many objects may have infinitely many morphisms,
and it may be empty. It is small if and only if the morphisms from $X$ to $Y$ form a set for all objects $X$ and $Y$. The group of the
automorphisms of an object $X$ is $\mathrm{Aut}(X)$, and a morphism is *noninvertible* if it is not an isomorphism.

Dimensions are elements of the ordered set $\{-\infty\}\cup\mathbb{N}\cup\{\infty\}$, where $\mathbb{N}$ contains $0$. The global dimension
$\operatorname{gldim}B$ of a ring $B$ is the right global dimension of {prf:ref}`def-global-dimension-of-a-ring`. The zero ring has the
global dimension $-\infty$.

(sec-algebra-of-a-category)=
## The algebra of a category with finitely many objects

:::{prf:definition} Category algebra
:label: def-category-algebra

Let $k$ be a commutative ring.

1. Let $\mathcal L$ be a small $k$-linear category with finitely many objects. The *algebra* of $\mathcal L$ is the $k$-algebra $A_{\mathcal
   L}=\bigoplus_{X,Y}\mathcal L(X,Y)$ of {prf:ref}`ex-linear-categories`(3). The product of $g\in\mathcal L(Y',Z)$ and $f\in\mathcal L(X,Y)$
   is $gf$ if $Y=Y'$, and it is $0$ otherwise. The unit element is $\sum_X1_X$.
1. Let $\mathcal C$ be a small category with finitely many objects. The *category algebra* $k\mathcal C$ of $\mathcal C$ over $k$ is the
   algebra of the free $k$-linear category $k[\mathcal C]$ ({prf:ref}`thm-free-linear-category`). So $k\mathcal C$ is the free $k$-module
   whose basis is the set of all morphisms of $\mathcal C$, and the product of two morphisms $g$ and $f$ is $gf$ if the domain of $g$ is the
   codomain of $f$, and it is $0$ otherwise.
:::

The identities $1_X$ are orthogonal idempotents of $A=A_{\mathcal L}$ with the sum $1$, and $1_YA1_X=\mathcal L(X,Y)$. In particular
$1_XA1_X$ is the ring of the endomorphisms of $X$ in $\mathcal L$. If $\mathcal L$ is empty, then $A$ is the zero ring. The map
$f^{\mathrm{op}}\mapsto f$ is an isomorphism

$$
A_{\mathcal L^{\mathrm{op}}}\cong(A_{\mathcal L})^{\mathrm{op}},
$$ (eq-algebra-of-the-opposite-category)

because $g^{\mathrm{op}}f^{\mathrm{op}}=(fg)^{\mathrm{op}}$ in $\mathcal L^{\mathrm{op}}$. In the same way $k(\mathcal
C^{\mathrm{op}})\cong(k\mathcal C)^{\mathrm{op}}$. If composites are written in the order of the diagram, so that the product of $f\colon
X\to Y$ and $g\colon Y\to Z$ is $fg$, then the opposite algebra arises, and left and right modules change their roles.

:::{prf:theorem} Modules and functors
:label: thm-modules-over-category-algebras

Let $k$ be a commutative ring, let $\mathcal L$ be a small $k$-linear category with finitely many objects, and let $A=A_{\mathcal L}$ be its
algebra.

1. For a right $\mathcal L$-module $M$, that is, a $k$-linear functor $M\colon\mathcal L^{\mathrm{op}}\to\mathbf{Mod}_k$, let
   $\Gamma(M)=\bigoplus_XM(X)$. For $f\in\mathcal L(X,Y)$ and an element $x$ of the summand $M(Y')$ let $xf=M(f)(x)\in M(X)$ if $Y'=Y$, and
   let $xf=0$ otherwise. This makes $\Gamma(M)$ a right $A$-module, and $\Gamma$ is a $k$-linear equivalence from the category
   $\mathbf{Mod}\text{-}\mathcal L$ of right $\mathcal L$-modules to the category of right $A$-modules. A quasi-inverse maps a right
   $A$-module $N$ to the functor with the values $N1_X$, in which $f\in\mathcal L(X,Y)$ acts as the map $N1_Y\to N1_X$, $x\mapsto xf$.
1. In the same way, the functor $M\mapsto\bigoplus_XM(X)$ is a $k$-linear equivalence from the category of left $\mathcal L$-modules, that
   is, of $k$-linear functors $M\colon\mathcal L\to\mathbf{Mod}_k$, to the category of left $A$-modules. Here $fx=M(f)(x)\in M(Y)$ for
   $f\in\mathcal L(X,Y)$ and $x\in M(X)$, and $fx=0$ for elements $x$ of the other summands. A quasi-inverse maps a left $A$-module $N$ to
   the functor with the values $1_XN$.
1. A sequence $M'\to M\to M''$ of right $\mathcal L$-modules is exact if and only if the sequence $\Gamma(M')\to\Gamma(M)\to\Gamma(M'')$ is
   exact. For every object $X$ the module $h_X=\mathcal L(-,X)$ is mapped to the right ideal $\Gamma(h_X)=1_XA$. This is a projective
   $A$-module, and $A=\bigoplus_X1_XA$.
1. We have $\operatorname{pd}(M)=\operatorname{pd}_A(\Gamma(M))$ for every right $\mathcal L$-module $M$. The global dimension of the
   abelian category $\mathbf{Mod}\text{-}\mathcal L$ is $\operatorname{gldim}A$.
1. Let $\mathcal C$ be a small category with finitely many objects. The formulas in (1) and (2), for morphisms $f$ of $\mathcal C$, define a
   $k$-linear equivalence from the category of all functors $\mathcal C^{\mathrm{op}}\to\mathbf{Mod}_k$ to the category of right $k\mathcal
   C$-modules, and a $k$-linear equivalence from the category of all functors $\mathcal C\to\mathbf{Mod}_k$ to the category of left
   $k\mathcal C$-modules. So $\operatorname{gldim}k\mathcal C$ is the global dimension of the abelian category of the functors $\mathcal
   C^{\mathrm{op}}\to\mathbf{Mod}_k$.
:::

:::{prf:proof}
(1) The product $xf$ is $k$-linear in $f$ and in $x$, since $M$ is a $k$-linear functor. Let $f\in\mathcal L(X,Y)$, $g\in\mathcal L(W,X')$,
and $x\in M(Y')$. If $X'=X$ and $Y'=Y$, then

$$
(xf)g=M(g)(M(f)(x))=M(fg)(x)=x(fg).
$$

If $X'\neq X$, then $fg=0$ in $A$, and $(xf)g=0$, because $xf$ is in $M(X)$. If $X'=X$ and $Y'\neq Y$, then $xf=0$, and $x(fg)=0$, because
$fg\in\mathcal L(W,Y)$. So $(xf)g=x(fg)$ in all cases. Moreover $x\sum_X1_X=x1_{Y'}=x$. Hence $\Gamma(M)$ is a right $A$-module. For a
morphism $\varphi\colon M\to M'$ of right $\mathcal L$-modules the map $\Gamma(\varphi)=\bigoplus_X\varphi_X$ is a homomorphism of
$A$-modules, since $\varphi$ is natural. So $\Gamma$ is a functor, and it is $k$-linear.

Let $N$ be a right $A$-module. Since the elements $1_X$ are orthogonal idempotents with the sum $1$, we have $N=\bigoplus_XN1_X$. Let
$f\in\mathcal L(X,Y)$. As $f=1_Yf1_X$, the multiplication by $f$ maps $N1_Y$ to $N1_X$, and it is zero on $N1_{Y'}$ for $Y'\neq Y$. We put
$\Lambda(N)(X)=N1_X$ and $\Lambda(N)(f)(x)=xf$ for $x\in N1_Y$. The equation $x(fg)=(xf)g$ shows that $\Lambda(N)$ is a $k$-linear functor
$\mathcal L^{\mathrm{op}}\to\mathbf{Mod}_k$. A homomorphism $N\to N'$ of $A$-modules maps $N1_X$ to $N'1_X$, so $\Lambda$ is a functor. We
have $\Gamma(M)1_X=M(X)$, and so $\Lambda(\Gamma(M))=M$. The map $\Gamma(\Lambda(N))=\bigoplus_XN1_X\to N$ that adds the components is
bijective, and it is a homomorphism of $A$-modules by the description of the multiplication by $f$ on $N$. It is natural in $N$. So $\Gamma$
is an equivalence with the quasi-inverse $\Lambda$.

(2) A left $\mathcal L$-module is a right $\mathcal L^{\mathrm{op}}$-module, and by {eq}`eq-algebra-of-the-opposite-category` a left
$A$-module is a right module over $A_{\mathcal L^{\mathrm{op}}}$. So the assertion is (1) for $\mathcal L^{\mathrm{op}}$.

(3) By {prf:ref}`thm-category-of-modules-over-a-linear-category`(1) a sequence of $\mathcal L$-modules is exact if and only if it is exact
at each object, and a direct sum of sequences of $k$-modules is exact if and only if each of them is exact. We have
$\Gamma(h_X)=\bigoplus_W\mathcal L(W,X)=1_XA$, and $f\in\mathcal L(W,Y)$ acts on $x\in\mathcal L(Y,X)$ by $h_X(f)(x)=xf$, which is the
product in $A$. Since $A=\bigoplus_X1_XA$, these right ideals are projective by {prf:ref}`prop-projective-modules-are-direct-summands`.

(4) An object $P$ of an abelian category is projective if and only if every morphism from $P$ to the target of an epimorphism can be lifted,
and an equivalence of categories preserves and reflects this property. The category of right $A$-modules has enough projective objects
({prf:ref}`prop-free-resolutions`), and so has $\mathbf{Mod}\text{-}\mathcal L$. By (3) the functor $\Gamma$ preserves and reflects exact
sequences. So for $n\in\mathbb{N}$ the module $M$ has a projective resolution $P$ with $P_i=0$ for all $i>n$ if and only if $\Gamma(M)$ has
one. An object has the projective dimension $-\infty$ if and only if it is zero, since $\mathrm{Hom}(M,M)\neq0$ for $M\neq0$, and $M=0$ if
and only if $\Gamma(M)=0$. So the two projective dimensions are equal by {prf:ref}`thm-projective-dimension-and-resolutions`(2). Every
$A$-module is isomorphic to some $\Gamma(M)$. So the suprema of the projective dimensions of the objects of the two categories are equal,
and these are the global dimensions by {prf:ref}`prop-global-dimension`.

(5) We have $k[\mathcal C^{\mathrm{op}}]=k[\mathcal C]^{\mathrm{op}}$. By {prf:ref}`thm-free-linear-category`(2), for $\mathcal
C^{\mathrm{op}}$ and for $\mathcal C$, the functors $\mathcal C^{\mathrm{op}}\to\mathbf{Mod}_k$ are the restrictions of unique $k$-linear
functors $k[\mathcal C]^{\mathrm{op}}\to\mathbf{Mod}_k$, the functors $\mathcal C\to\mathbf{Mod}_k$ are the restrictions of unique
$k$-linear functors $k[\mathcal C]\to\mathbf{Mod}_k$, and the natural transformations are the same. So the assertions are (1), (2), and (4)
for $\mathcal L=k[\mathcal C]$.
:::

We identify right $k\mathcal C$-modules with functors $\mathcal C^{\mathrm{op}}\to\mathbf{Mod}_k$ in this way, and we write $M(X)$ for
$M1_X$. The right module $h_X=1_Xk\mathcal C$ has the values $h_X(W)=k[\mathcal C(W,X)]$.

:::{prf:corollary} Equivalent categories
:label: cor-algebras-of-equivalent-categories

Let $k$ be a commutative ring, and let $\mathcal C$ and $\mathcal D$ be small categories with finitely many objects that are equivalent.
Then the algebras $k\mathcal C$ and $k\mathcal D$ are Morita equivalent over $k$, and $\operatorname{gldim}k\mathcal
C=\operatorname{gldim}k\mathcal D$.
:::

:::{prf:proof}
Let $F\colon\mathcal C\to\mathcal D$ be an equivalence with the quasi-inverse $G$. The functor $M\mapsto M\circ F^{\mathrm{op}}$ from the
category of functors $\mathcal D^{\mathrm{op}}\to\mathbf{Mod}_k$ to the category of functors $\mathcal C^{\mathrm{op}}\to\mathbf{Mod}_k$ is
$k$-linear. The natural isomorphisms $1_{\mathcal C}\cong GF$ and $FG\cong1_{\mathcal D}$ show that it is an equivalence with the
quasi-inverse $M\mapsto M\circ G^{\mathrm{op}}$. We compose it with the equivalences of {prf:ref}`thm-modules-over-category-algebras`(5) and
their quasi-inverses, which are $k$-linear by {prf:ref}`prop-linear-functors`(3). This gives a $k$-linear equivalence between the categories
of right modules over $k\mathcal D$ and over $k\mathcal C$. The global dimensions are equal by
{prf:ref}`prop-morita-invariant-properties`(3).
:::

For instance, let $\mathcal D$ be a full subcategory of $\mathcal C$ that contains at least one object from every isomorphism class. Then
the inclusion of $\mathcal D$ is an equivalence. In this case $k\mathcal D$ is the corner ring $e(k\mathcal C)e$ for the idempotent
$e=\sum_{X\in\mathcal D}1_X$; see also {prf:ref}`prop-full-idempotents-and-linear-categories`.

:::{prf:example} Groups and partially ordered sets
:label: ex-category-algebras

Let $k$ be a commutative ring.

1. Let $G$ be a group, and let $BG$ be the category with one object whose morphisms are the elements of $G$, with the multiplication of $G$
   as composition. The category algebra of $BG$ is the group ring $kG$. So the functors $BG\to\mathbf{Mod}_k$ are the left $kG$-modules, and
   the functors $BG^{\mathrm{op}}\to\mathbf{Mod}_k$ are the right $kG$-modules.
1. Let $P$ be a finite partially ordered set, regarded as a category with exactly one morphism $(a,b)\colon a\to b$ for each pair $a\leq b$.
   In $kP$ we have $(b,c)(a,b)=(a,c)$. Let $E_{ab}$ be the element of the incidence algebra $I(P,k)$ with the value $1$ at $(a,b)$ and the
   value $0$ at all other pairs. For $a\leq b$ and $b'\leq c$ the product $E_{ab}E_{b'c}$ is $E_{ac}$ if $b=b'$, and it is $0$ otherwise. So
   the $k$-linear map with $(a,b)\mapsto E_{ab}$ reverses the products, and

   $$
     kP\cong I(P,k)^{\mathrm{op}},\qquad I(P,k)\cong k(P^{\mathrm{op}}),
   $$

   where $P^{\mathrm{op}}$ is the set $P$ with the opposite order. Hence left $I(P,k)$-modules are right $kP$-modules, that is,
   contravariant functors on $P$, and right $I(P,k)$-modules are the functors $P\to\mathbf{Mod}_k$.
:::

(sec-groupoid-algebras)=
## Groupoids and balanced products

:::{prf:proposition} The algebra of a groupoid
:label: prop-algebra-of-a-finite-groupoid

Let $k$ be a commutative ring, and let $\mathcal G$ be a groupoid with finitely many objects. Let $x_1,\dots,x_r$ represent the isomorphism
classes of its objects, where $r\geq0$, and let $n_i$ be the number of the objects that are isomorphic to $x_i$.

1. There is an isomorphism of $k$-algebras

   $$
     k\mathcal G\cong M_{n_1}(k\mathcal G_{x_1})\times\dots\times M_{n_r}(k\mathcal G_{x_r}),
   $$

   where $\mathcal G_{x_i}=\mathcal G(x_i,x_i)$ is the vertex group at $x_i$.
1. Suppose that $k$ is a field and that all vertex groups of $\mathcal G$ are finite. The ring $k\mathcal G$ is semisimple if and only if
   the orders of all vertex groups are invertible in $k$.
:::

:::{prf:proof}
(1) For every object $y$ that is isomorphic to $x_i$ we choose an isomorphism $g_y\colon x_i\to y$. The rows and the columns of the matrices
in $M_{n_i}(k\mathcal G_{x_i})$ are indexed by the objects that are isomorphic to $x_i$, and $E_{zy}$ is the matrix unit in the row $z$ and
the column $y$. A morphism $f\colon y\to z$ exists only if $y$ and $z$ are isomorphic to the same $x_i$, and we put

$$
\theta(f)=(g_z^{-1}fg_y)E_{zy}\in M_{n_i}(k\mathcal G_{x_i}).
$$

For fixed $y$ and $z$ the map $f\mapsto g_z^{-1}fg_y$ is a bijection from $\mathcal G(y,z)$ to $\mathcal G_{x_i}$ with the inverse
$\gamma\mapsto g_z\gamma g_y^{-1}$. So $\theta$ is a bijection from the basis of $k\mathcal G$ to the set of the elements $\gamma E_{zy}$,
which is a basis of the product on the right. Let $h\colon z'\to w$ be a second morphism. If $z'=z$, then

$$
\theta(h)\theta(f)=(g_w^{-1}hg_z)(g_z^{-1}fg_y)E_{wz}E_{zy}=\theta(hf).
$$

If $z'\neq z$, then $hf=0$ in $k\mathcal G$. In this case $\theta(h)\theta(f)=0$ as well, because $E_{wz'}E_{zy}=0$ if $z'$ and $z$ are
isomorphic, and because the two elements are in different factors of the product if they are not isomorphic. Finally
$\theta(\sum_y1_y)=\sum_yE_{yy}=1$. So the $k$-linear extension of $\theta$ is an isomorphism of $k$-algebras.

(2) Let $A=A_1\times\dots\times A_r$ be a product of rings. The left $A$-module $A$ is the direct sum of the left ideals $A_i$, and the
$A$-submodules of $A_i$ are its $A_i$-submodules. So $A$ is semisimple if and only if every $A_i$ is semisimple, by
{prf:ref}`prop-semisimple-module`. For a ring $B$ and $n\geq1$ the rings $B$ and $M_n(B)$ are Morita equivalent
({prf:ref}`ex-full-idempotents`(1)), so one of them is semisimple if and only if the other one is
({prf:ref}`prop-morita-invariant-properties`(2)). By (1) the ring $k\mathcal G$ is semisimple if and only if the group algebras $k\mathcal
G_{x_i}$ are semisimple. By Maschke's theorem ({prf:ref}`thm-maschke`) this means that the order of every $\mathcal G_{x_i}$ is invertible
in the field $k$. Isomorphic objects have isomorphic vertex groups ({prf:ref}`prop-vertex-groups`(1)).
:::

:::{prf:definition} Permutation modules and balanced products
:label: def-balanced-product-over-a-groupoid

Let $k$ be a commutative ring, and let $\mathcal G$ be a groupoid with finitely many objects.

1. A *right $\mathcal G$-set* is a functor $U\colon\mathcal G^{\mathrm{op}}\to\mathbf{Set}$, and a *left $\mathcal G$-set* is a functor
   $V\colon\mathcal G\to\mathbf{Set}$. For a morphism $g\colon w\to z$ of $\mathcal G$ we write $ug\in U(w)$ for the image of $u\in U(z)$,
   and $gv\in V(z)$ for the image of $v\in V(w)$.
1. The *permutation module* of $U$ is the right $k\mathcal G$-module $k[U]=\bigoplus_zk[U(z)]$ that belongs to the functor $z\mapsto
   k[U(z)]$ by {prf:ref}`thm-modules-over-category-algebras`(5). In the same way $V$ has the permutation module $k[V]=\bigoplus_zk[V(z)]$,
   which is a left $k\mathcal G$-module.
1. The *balanced product* $U\times_{\mathcal G}V$ is the quotient of the disjoint union of the sets $U(z)\times V(z)$, for the objects $z$
   of $\mathcal G$, by the relation

   $$
     (u,v)\sim(ug,g^{-1}v)\qquad\text{for }u\in U(z),\ v\in V(z),\ g\colon w\to z .
   $$

   The class of $(u,v)$ is written $[u,v]$.
:::

The relation in (3) is an equivalence relation, since the morphisms $g$ can be composed and inverted. By the definition $[ug,v']=[u,gv']$
for $u\in U(z)$, $g\colon w\to z$, and $v'\in V(w)$.

:::{prf:lemma} Tensor products of permutation modules
:label: lem-balanced-products

Let $k$ be a commutative ring, let $\mathcal G$ be a groupoid with finitely many objects, let $U$ be a right $\mathcal G$-set, and let $V$
be a left $\mathcal G$-set. There is an isomorphism of $k$-modules

$$
k[U\times_{\mathcal G}V]\to k[U]\otimes_{k\mathcal G}k[V],\qquad[u,v]\mapsto u\otimes v .
$$

If $u\in U(z)$ and $v\in V(z')$ with $z\neq z'$, then $u\otimes v=0$.
:::

:::{prf:proof}
If $z\neq z'$, then $u\otimes v=u1_z\otimes v=u\otimes1_zv=0$. For $u\in U(z)$, $g\colon w\to z$, and $v'\in V(w)$ we have $ug\otimes
v'=u\otimes gv'$. So there is a $k$-linear map $\alpha$ with $\alpha([u,v])=u\otimes v$.

Let $\beta\colon k[U]\times k[V]\to k[U\times_{\mathcal G}V]$ be the $k$-bilinear map with $\beta(u,v)=[u,v]$ if $u\in U(z)$ and $v\in V(z)$
for the same object $z$, and $\beta(u,v)=0$ for the other pairs of elements of the two bases. We show that $\beta(ug,v)=\beta(u,gv)$ for
$g\colon w\to z$, $u\in U(z')$, and $v\in V(w')$. If $z'=z$ and $w'=w$, then both sides are $[ug,v]=[u,gv]$. If $z'=z$ and $w'\neq w$, then
$ug\in U(w)$, so that $\beta(ug,v)=0$, and $gv=0$. If $z'\neq z$ and $w'=w$, then $ug=0$, and $gv\in V(z)$, so that $\beta(u,gv)=0$. If
$z'\neq z$ and $w'\neq w$, then $ug=0$ and $gv=0$. Both sides of the equation are $k$-linear in $u$, in $g$, and in $v$. So $\beta$ is
balanced over $k\mathcal G$, and by {prf:ref}`prop-tensor-product-over-an-associative-ring`(1) it defines a homomorphism $\beta'\colon
k[U]\otimes_{k\mathcal G}k[V]\to k[U\times_{\mathcal G}V]$ with $\beta'(u\otimes v)=\beta(u,v)$. We have $\beta'\alpha([u,v])=[u,v]$. The
elements $u\otimes v$ with $u\in U(z)$ and $v\in V(z)$ for some $z$ generate the $k$-module $k[U]\otimes_{k\mathcal G}k[V]$ by the first
remark, and $\alpha\beta'(u\otimes v)=u\otimes v$ for them. So $\alpha$ and $\beta'$ are inverse to each other.
:::

The vertex groups need not act freely on $U$ or on $V$ in the lemma. For a group $G$ and two sets $U$ and $V$ with one element the balanced
product has one element, and the lemma says that $k\otimes_{kG}k\cong k$.

(sec-ei-categories)=
## EI categories

:::{prf:definition} EI category
:label: def-ei-category

An *EI category* is a category in which every endomorphism is an isomorphism.
:::

So for every object $X$ of a small EI category the monoid of the endomorphisms of $X$ is the group $\mathrm{Aut}(X)$. The opposite category
of an EI category is an EI category.

:::{prf:lemma} Isomorphisms in an EI category
:label: lem-isomorphisms-in-an-ei-category

Let $\mathcal C$ be an EI category.

1. Let $f\colon X\to Y$ be a morphism. If there is a morphism from $Y$ to $X$, then $f$ is an isomorphism.
1. A composite $gf$ is an isomorphism if and only if $f$ and $g$ are isomorphisms.
1. Suppose that $\mathcal C$ is small. For the isomorphism classes $[X]$ and $[Y]$ of two objects let $[X]\leq[Y]$ if there is a morphism
   from $X$ to $Y$. This is a partial order on the set of the isomorphism classes of objects. Let $f\colon X\to Y$ be a morphism. If $f$ is
   an isomorphism, then $[X]=[Y]$, and if $f$ is noninvertible, then $[X]<[Y]$.
:::

:::{prf:proof}
(1) Let $h\colon Y\to X$ be a morphism. The endomorphisms $hf$ of $X$ and $fh$ of $Y$ are isomorphisms. So $f$ has the left inverse
$(hf)^{-1}h$ and the right inverse $h(fh)^{-1}$. A morphism with a left inverse $a$ and a right inverse $b$ is an isomorphism, since
$a=afb=b$.

(2) Composites of isomorphisms are isomorphisms. Conversely, let $f\colon X\to Y$ and $g\colon Y\to Z$ be morphisms such that $gf$ is an
isomorphism. Then $(gf)^{-1}g$ is a morphism from $Y$ to $X$, and $f$ is an isomorphism by (1). So $g=(gf)f^{-1}$ is one as well.

(3) The relation does not depend on the representatives, because morphisms can be composed with isomorphisms. It is reflexive and
transitive, because there are identities and composites. If $[X]\leq[Y]$ and $[Y]\leq[X]$, then $X$ and $Y$ are isomorphic by (1). So it is
a partial order. Let $f\colon X\to Y$. If $[X]=[Y]$, then there is a morphism from $Y$ to $X$, and $f$ is an isomorphism by (1). So
$[X]\neq[Y]$ if $f$ is noninvertible, and $[X]\leq[Y]$ by the definition.
:::

:::{prf:example} Some EI categories
:label: ex-ei-categories

1. Groupoids and partially ordered sets are EI categories. A category with one object is an EI category if and only if its morphisms form a
   group.
1. The category of finite sets and injective maps is an EI category, because an injective map from a finite set to itself is bijective. The
   automorphism group of a set with $n$ elements has the order $n!$. Every morphism of this category is a monomorphism.
1. Let $G$ be a finite group. Let $\mathcal O_G$ be the category whose objects are the $G$-sets $G/H$ for the subgroups $H$ of $G$, and
   whose morphisms are the maps $\varphi$ with $\varphi(gx)=g\varphi(x)$ for all $g\in G$. It is called the *orbit category* of $G$. The
   image of a morphism is nonempty and invariant under $G$, so every morphism is surjective, and hence an epimorphism. An endomorphism of
   the finite set $G/H$ is therefore bijective, and its inverse is again a morphism. So $\mathcal O_G$ is an EI category. If
   $\varphi\in\mathrm{Aut}(G/H)$ has a fixed point $x$, then $\varphi(gx)=g\varphi(x)=gx$ for all $g\in G$, and $\varphi$ is the identity.
   So all orbits of $\mathrm{Aut}(G/H)$ in $G/H$ have as many elements as this group, and its order divides $|G/H|$ and $|G|$.
1. Let $\mathcal C$ be a category, and let $\mathcal D$ be a subcategory such that $\mathcal C(X,X)$ is a finite group for every object $X$
   of $\mathcal D$. Then $\mathcal D$ is an EI category. Indeed, $\mathcal D(X,X)$ contains $1_X$ and is closed under products, and the
   inverse of an element of a finite group is a power of this element. So $\mathcal D(X,X)$ is a subgroup of $\mathcal C(X,X)$, and its
   order divides the order of $\mathcal C(X,X)$.
:::

:::{prf:definition} Strings of noninvertible morphisms
:label: def-strings-in-an-ei-category

Let $\mathcal C$ be a small EI category.

1. Let $n\geq1$. A *string* of length $n$ is a sequence $(f_1,\dots,f_n)$ of $n$ noninvertible morphisms

   $$
     X_0\xrightarrow{f_1}X_1\xrightarrow{f_2}\cdots\xrightarrow{f_n}X_n
   $$

   of $\mathcal C$. The morphism $f_n\cdots f_1\colon X_0\to X_n$ is its *composite*.
1. Let $(f_1,\dots,f_n)$ and $(f_1',\dots,f_n')$ be two strings of the same length with the objects $X_0,\dots,X_n$ and $X_0',\dots,X_n'$.
   They are *equivalent* if $X_0=X_0'$ and $X_n=X_n'$, and if there are isomorphisms $\theta_i\colon X_i\to X_i'$ for $0\leq i\leq n$ with
   $\theta_0=1$, $\theta_n=1$, and

   $$
     f_i'\theta_{i-1}=\theta_if_i\qquad\text{for }1\leq i\leq n .
   $$

   The class of $(f_1,\dots,f_n)$ is written $[f_1,\dots,f_n]$, and $\Sigma_n(\mathcal C)$ is the set of these classes.
1. The *length* $\ell(\mathcal C)$ of $\mathcal C$ is the supremum of the lengths of its strings, and it is $0$ if there are no strings.
:::

The relation in (2) is an equivalence relation, because the isomorphisms $\theta_i$ can be composed and inverted. Equivalent strings have
the same composite, since $f_i'=\theta_if_i\theta_{i-1}^{-1}$ for all $i$, and so $f_n'\cdots f_1'=\theta_nf_n\cdots
f_1\theta_0^{-1}=f_n\cdots f_1$. By {prf:ref}`lem-isomorphisms-in-an-ei-category`(2) the composite of a string is noninvertible. The
endpoints of a string and its composite are fixed, and only the inner objects $X_1,\dots,X_{n-1}$ may be replaced by isomorphic ones. In
particular two strings of length $1$ are equivalent only if they are equal.

:::{prf:proposition} The radical of the algebra of an EI category
:label: prop-radical-of-an-ei-category-algebra

Let $k$ be a commutative ring, let $\mathcal C$ be a small EI category with finitely many objects, let $S\subseteq k\mathcal C$ be the
$k$-submodule spanned by the isomorphisms, and let $R\subseteq k\mathcal C$ be the $k$-submodule spanned by the noninvertible morphisms.

1. If $\mathcal C$ is not empty and its objects form $c$ isomorphism classes, then $\ell(\mathcal C)\leq c-1$.
1. The submodule $S$ is a subalgebra, and it is the algebra of the groupoid $\mathrm{core}(\mathcal C)$. The submodule $R$ is an ideal,
   $k\mathcal C=S\oplus R$, and $R^{\ell+1}=0$ for $\ell=\ell(\mathcal C)$, which is finite.
1. Suppose that $k$ is a field and that $\mathrm{Aut}(X)$ is finite and its order is invertible in $k$ for every object $X$. Then $S$ is
   semisimple, $R$ is the Jacobson radical of $k\mathcal C$, and $k\mathcal C$ is a semiprimary ring.
:::

:::{prf:proof}
(1) For a string with the objects $X_0,\dots,X_n$ we have $[X_0]<[X_1]<\dots<[X_n]$ by {prf:ref}`lem-isomorphisms-in-an-ei-category`(3). So
$n+1\leq c$. In particular $\ell(\mathcal C)$ is finite, also if $\mathcal C$ is empty.

(2) The composite of two isomorphisms is an isomorphism, and $1=\sum_X1_X\in S$. So $S$ is a subalgebra, and it is the category algebra of
the core, which has the same objects as $\mathcal C$ and the isomorphisms as morphisms. By {prf:ref}`lem-isomorphisms-in-an-ei-category`(2)
the product in $k\mathcal C$ of a noninvertible morphism and any other morphism, in either order, is zero or noninvertible. So $R$ is an
ideal. The morphisms form a basis of $k\mathcal C$, and hence $k\mathcal C=S\oplus R$. The module $R^{\ell+1}$ is spanned by the products
$f_{\ell+1}\cdots f_1$ of $\ell+1$ noninvertible morphisms. Such a product is zero, because otherwise $(f_1,\dots,f_{\ell+1})$ would be a
string.

(3) The vertex groups of $\mathrm{core}(\mathcal C)$ are the groups $\mathrm{Aut}(X)$. So $S$ is semisimple by
{prf:ref}`prop-algebra-of-a-finite-groupoid`(2). By (2) the ideal $R$ is nilpotent, and so it is contained in the Jacobson radical
({prf:ref}`lem-nil-radical`). Conversely, let $s+r$ be in the Jacobson radical, with $s\in S$ and $r\in R$. Every simple left $S$-module is
a simple left $k\mathcal C$-module by means of the projection $k\mathcal C\to S$ with the kernel $R$. By {prf:ref}`lem-jacobson-radical` the
element $s+r$ annihilates it, and so does $s$. Therefore $s$ is in the Jacobson radical of $S$, which is zero by
{prf:ref}`thm-semisimple-j-semisimple`. So $s+r=r\in R$. Since $k\mathcal C/R\cong S$ is semisimple and $R$ is nilpotent, $k\mathcal C$ is
semiprimary.
:::

In the situation of (2) the projection $k\mathcal C\to S$ with the kernel $R$ is a homomorphism of $k$-algebras. We regard $S$ as a right
and as a left $k\mathcal C$-module by means of it, as in {prf:ref}`def-relative-bar-resolution`.

(sec-strings-and-homology)=
## Strings and homology

:::{prf:proposition} Strings and tensor powers
:label: prop-strings-and-tensor-powers

Let $k$ be a commutative ring, let $\mathcal C$ be a small EI category with finitely many objects, let $S$ and $R$ be the submodules of
$k\mathcal C$ that are spanned by the isomorphisms and by the noninvertible morphisms, let $n\geq1$, and let $R^{\otimes
n}=R\otimes_S\cdots\otimes_SR$ with $n$ factors.

1. There is an isomorphism of $k$-modules

   $$
     k[\Sigma_n(\mathcal C)]\to R^{\otimes n},\qquad[f_1,\dots,f_n]\mapsto f_n\otimes\cdots\otimes f_1 .
   $$
1. If $f_1,\dots,f_n$ are noninvertible morphisms such that the domain of $f_{i+1}$ is different from the codomain of $f_i$ for some $i$
   with $1\leq i<n$, then $f_n\otimes\cdots\otimes f_1=0$ in $R^{\otimes n}$.
:::

:::{prf:proof}
(2) If $X$ is the domain of $f_{i+1}$, then $f_{i+1}\otimes f_i=f_{i+1}1_X\otimes f_i=f_{i+1}\otimes1_Xf_i=0$, since $1_X\in S$ and
$1_Xf_i=0$.

(1) Let $\mathcal G=\mathrm{core}(\mathcal C)$, so that $S=k\mathcal G$ by {prf:ref}`prop-radical-of-an-ei-category-algebra`(2). Let $U(Y)$
be the set of the noninvertible morphisms with the domain $Y$. By {prf:ref}`lem-isomorphisms-in-an-ei-category`(2) the composition with
isomorphisms $g\colon Y\to Z$ defines maps $U(Z)\to U(Y)$, $f\mapsto fg$. So $U$ is a right $\mathcal G$-set, and $R=k[U]$ as a right
$S$-module. Let $V_n(Y)$ be the set of the classes $[f_1,\dots,f_n]\in\Sigma_n(\mathcal C)$ of strings with $X_n=Y$. For an isomorphism
$g\colon Y\to Z$ let

$$
g[f_1,\dots,f_n]=[f_1,\dots,f_{n-1},gf_n].
$$

The sequence on the right is a string, by the same lemma. If two strings are equivalent by means of $\theta_0,\dots,\theta_n$ with
$\theta_n=1_Y$, then the new strings are equivalent by means of $\theta_0,\dots,\theta_{n-1},1_Z$. So $V_n$ is a left $\mathcal G$-set, and
$k[V_n]=k[\Sigma_n(\mathcal C)]$ is a left $S$-module.

We show by induction on $n$ that the map in (1) is a well-defined isomorphism, and that it is a homomorphism of left $S$-modules, where $S$
acts on $R^{\otimes n}$ by multiplication from the left on the first factor. For $n=1$ the equivalence of strings is equality, and the map
is the identity of $R$. Suppose that the assertion holds for $n$. There is an isomorphism $R^{\otimes(n+1)}\cong R\otimes_SR^{\otimes n}$ of
left $S$-modules ({prf:ref}`prop-tensor-product-over-an-associative-ring`(4)), and by {prf:ref}`lem-balanced-products` the $k$-module

$$
R^{\otimes(n+1)}\cong k[U]\otimes_{k\mathcal G}k[V_n]
$$

is free. Its basis is the set $U\times_{\mathcal G}V_n$, where the class of a pair $(f_{n+1},[f_1,\dots,f_n])$ corresponds to
$f_{n+1}\otimes f_n\otimes\cdots\otimes f_1$. Therefore it suffices to show that the map

$$
\kappa\colon U\times_{\mathcal G}V_n\to\Sigma_{n+1}(\mathcal C),\qquad[f_{n+1},[f_1,\dots,f_n]]\mapsto[f_1,\dots,f_n,f_{n+1}]
$$

is well defined and bijective, because its inverse then gives the map in (1) for $n+1$, and this map is compatible with the left
multiplication by isomorphisms, which changes only $f_{n+1}$ on both sides.

First, $\kappa$ is well defined. If $(f_1,\dots,f_n)$ and $(f_1',\dots,f_n')$ are equivalent by means of $\theta_0,\dots,\theta_n$ with
$\theta_n=1$, then $(f_1,\dots,f_n,f_{n+1})$ and $(f_1',\dots,f_n',f_{n+1})$ are equivalent by means of $\theta_0,\dots,\theta_n$ and
$\theta_{n+1}=1$. If $g\colon X_n\to Z$ is an isomorphism and $f\in U(Z)$, then the pairs $(fg,[f_1,\dots,f_n])$ and $(f,[f_1,\dots,gf_n])$
represent the same element of the balanced product. The strings $(f_1,\dots,f_n,fg)$ and $(f_1,\dots,gf_n,f)$ are equivalent by means of
$\theta_n=g$ and $\theta_i=1$ for all $i\neq n$, since $(gf_n)1=gf_n$ and $fg=1(fg)$.

The map $\kappa$ is surjective, because $[f_1,\dots,f_{n+1}]$ is the image of $[f_{n+1},[f_1,\dots,f_n]]$. Let $(f_1,\dots,f_{n+1})$ and
$(f_1',\dots,f_{n+1}')$ be equivalent by means of $\theta_0,\dots,\theta_{n+1}$, and let $g=\theta_n\colon X_n\to X_n'$. Then
$f_{n+1}'g=\theta_{n+1}f_{n+1}=f_{n+1}$. The strings $(f_1,\dots,f_{n-1},gf_n)$ and $(f_1',\dots,f_n')$ are equivalent by means of
$\theta_0,\dots,\theta_{n-1},1$, because $f_n'\theta_{n-1}=\theta_nf_n=gf_n$; for $n=1$ this says that $f_1'=gf_1$. So in the balanced
product

$$
\begin{aligned}
{}[f_{n+1},[f_1,\dots,f_n]]&=[f_{n+1}'g,[f_1,\dots,f_n]]\\
&=[f_{n+1}',[f_1,\dots,gf_n]]=[f_{n+1}',[f_1',\dots,f_n']].
\end{aligned}
$$

Hence $\kappa$ is injective.
:::

:::{prf:definition} Complex of the strings with a given composite
:label: def-complex-of-factorisations

Let $k$ be a commutative ring, let $\mathcal C$ be a small EI category, and let $f$ be a noninvertible morphism of $\mathcal C$. For
$n\geq1$ let $\Sigma_n(f)$ be the set of the classes $[f_1,\dots,f_n]\in\Sigma_n(\mathcal C)$ with $f_n\cdots f_1=f$. The complex $C(f;k)$
has the modules $C_n(f;k)=k[\Sigma_n(f)]$ for $n\geq1$ and $C_n(f;k)=0$ for $n\leq0$, and the differentials with

$$
\partial[f_1,\dots,f_n]=\sum_{j=1}^{n-1}(-1)^{n-j-1}[f_1,\dots,f_{j-1},f_{j+1}f_j,f_{j+2},\dots,f_n]\qquad\text{for }n\geq2 .
$$ (eq-differential-of-the-complex-of-factorisations)
:::

For example $\partial[f_1,f_2]=[f_2f_1]$ and $\partial[f_1,f_2,f_3]=[f_1,f_3f_2]-[f_2f_1,f_3]$. We check that this is a complex. For $1\leq
j\leq n-1$ let $d_j$ be the operation that replaces the two morphisms $f_j$ and $f_{j+1}$ of a string of length $n$ by their composite, so
that the object $X_j$ is omitted. By {prf:ref}`lem-isomorphisms-in-an-ei-category`(2) the result is a string, and it has the same composite.
If two strings are equivalent by means of $\theta_0,\dots,\theta_n$, then $f_{j+1}'f_j'\theta_{j-1}=\theta_{j+1}f_{j+1}f_j$, and the new
strings are equivalent by means of the same isomorphisms without $\theta_j$. So $d_j$ is defined on classes, and
$\partial=(-1)^{n-1}\sum_{j=1}^{n-1}(-1)^jd_j$ on $C_n(f;k)$. For $1\leq i<j\leq n-1$ we have $d_id_j=d_{j-1}d_i$, since both sides omit
$X_i$ and $X_j$. Hence on $C_n(f;k)$ with $n\geq3$

$$
\partial\partial=-\sum_{j=1}^{n-1}\sum_{i=1}^{n-2}(-1)^{i+j}d_id_j=0 .
$$

Indeed, $(i,j)\mapsto(j-1,i)$ is a bijection from the set of the pairs with $i<j$ to the set of the pairs with $i\geq j$, and the terms for
$(i,j)$ and for $(j-1,i)$ have opposite signs and the same operator.

The set $\Sigma_1(f)$ has the single element $[f]$. So $H_1(C(f;k))=k$ if $f$ is not a composite of two noninvertible morphisms, and
otherwise $H_1(C(f;k))=0$.

:::{prf:theorem} Homology of the algebra of an EI category
:label: thm-homology-of-an-ei-category-algebra

Let $k$ be a commutative ring, let $\mathcal C$ be a small EI category with finitely many objects, let $S$ and $R$ be the submodules of
$k\mathcal C$ that are spanned by the isomorphisms and by the noninvertible morphisms, and let $C$ be the relative bar complex of $k\mathcal
C=S\oplus R$, with $C_0=S$ and $C_n=R^{\otimes n}$ for $n\geq1$.

1. The complex $C$ is isomorphic to the direct sum of the module $S$ in degree $0$ and the complexes $C(f;k)$, for all noninvertible
   morphisms $f$ of $\mathcal C$, by means of the maps $[f_1,\dots,f_n]\mapsto f_n\otimes\cdots\otimes f_1$. So $H_0(C)=S$, and
   $H_n(C)\cong\bigoplus_fH_n(C(f;k))$ for $n\geq1$.
1. Suppose that $k$ is a field and that $\mathrm{Aut}(X)$ is finite and its order is invertible in $k$ for every object $X$. Then

   $$
     \mathrm{Tor}^{k\mathcal C}_0(S,S)\cong S,\qquad\mathrm{Tor}_n^{k\mathcal C}(S,S)\cong\bigoplus_fH_n(C(f;k))\quad\text{for }n\geq1,
   $$

   where $f$ runs through the noninvertible morphisms of $\mathcal C$.
1. Suppose, in addition to the hypotheses of (2), that $\mathcal C$ is not empty. Then $\operatorname{gldim}k\mathcal C$ is the largest
   element of the set

   $$
     \{0\}\cup\{n\geq1:H_n(C(f;k))\neq0\text{ for some noninvertible }f\},
   $$

   and $\operatorname{gldim}k\mathcal C\leq\ell(\mathcal C)$. The left global dimension of $k\mathcal C$ has the same value.
:::

:::{prf:proof}
(1) Every class in $\Sigma_n(\mathcal C)$ has one noninvertible composite, so $\Sigma_n(\mathcal C)$ is the disjoint union of the sets
$\Sigma_n(f)$. By {prf:ref}`prop-strings-and-tensor-powers` the maps are isomorphisms from $\bigoplus_fC_n(f;k)$ onto $R^{\otimes n}$ for
all $n\geq1$. Let $n\geq2$, and let $(f_1,\dots,f_n)$ be a string. We put $x_i=f_{n+1-i}$, so that $x_1\otimes\cdots\otimes
x_n=f_n\otimes\cdots\otimes f_1$. The differential of $C$ maps this element to

$$
\sum_{i=1}^{n-1}(-1)^{i-1}x_1\otimes\cdots\otimes x_ix_{i+1}\otimes\cdots\otimes x_n .
$$

For $j=n-i$ we have $x_ix_{i+1}=f_{j+1}f_j$ and $(-1)^{i-1}=(-1)^{n-j-1}$. So this is the image of
{eq}`eq-differential-of-the-complex-of-factorisations`. The differential $C_1\to C_0$ is zero by definition, and so is $C_1(f;k)\to0$.

(2) The ring $S$ is semisimple by {prf:ref}`prop-radical-of-an-ei-category-algebra`(3). So $\mathrm{Tor}_n^{k\mathcal C}(S,S)\cong H_n(C)$
for all $n$ by {prf:ref}`prop-relative-bar-resolution`(3), and the assertion follows from (1).

(3) The ideal $R$ is nilpotent by {prf:ref}`prop-radical-of-an-ei-category-algebra`(2). So $\operatorname{gldim}k\mathcal C$ is the supremum
of the numbers $n\in\mathbb{N}$ with $H_n(C)\neq0$, by {prf:ref}`prop-relative-bar-resolution`(4). Since $\mathcal C$ is not empty and
$k\neq0$, we have $H_0(C)=S\neq0$. With (1) it follows that $\operatorname{gldim}k\mathcal C$ is the supremum of the given set. The length
$\ell=\ell(\mathcal C)$ is finite by {prf:ref}`prop-radical-of-an-ei-category-algebra`(1), and there are no strings of length $\ell+1$. So
$R^{\otimes(\ell+1)}=0$ by {prf:ref}`prop-strings-and-tensor-powers`, and $\operatorname{gldim}k\mathcal C<\ell+1$ by
{prf:ref}`prop-relative-bar-resolution`(4). In particular the supremum is an element of the set. The ring $k\mathcal C$ is semiprimary by
{prf:ref}`prop-radical-of-an-ei-category-algebra`(3), so its left and right global dimensions are equal
({prf:ref}`cor-left-and-right-global-dimension`).
:::

In (2) and (3) the sets $\mathcal C(X,Y)$ may be infinite for different objects $X$ and $Y$.

:::{prf:corollary} Finite global dimension
:label: cor-finite-global-dimension-of-ei-category-algebras

Let $k$ be a field, and let $\mathcal C$ be a nonempty small EI category with finitely many objects such that $\mathrm{Aut}(X)$ is finite
for every object $X$.

1. The global dimension of $k\mathcal C$ is finite if and only if the order of $\mathrm{Aut}(X)$ is invertible in $k$ for every object $X$.
   In this case $\operatorname{gldim}k\mathcal C\leq\ell(\mathcal C)$.
1. We have $\operatorname{gldim}k\mathcal C=0$ if and only if $\mathcal C$ is a groupoid and the order of $\mathrm{Aut}(X)$ is invertible in
   $k$ for every object $X$.
1. The left global dimension of $k\mathcal C$ is equal to $\operatorname{gldim}k\mathcal C$. If $k'$ is a field with the same characteristic
   as $k$, then $\operatorname{gldim}k'\mathcal C=\operatorname{gldim}k\mathcal C$.
:::

:::{prf:proof}
(1) If the orders are invertible, then $\operatorname{gldim}k\mathcal C\leq\ell(\mathcal C)<\infty$ by
{prf:ref}`thm-homology-of-an-ei-category-algebra`(3) and {prf:ref}`prop-radical-of-an-ei-category-algebra`(1).

Conversely, suppose that $\operatorname{gldim}k\mathcal C\leq n$ with $n\in\mathbb{N}$. Let $x$ be an object, and let $G=\mathrm{Aut}(x)$.
We consider right $k\mathcal C$-modules as functors on $\mathcal C^{\mathrm{op}}$. For such a functor $M$ the vector space $M(x)$ is a right
module over $kG$, which is the category algebra of the full subcategory with the object $x$. Let $E(w)=k$ for the objects $w$ that are
isomorphic to $x$, and $E(w)=0$ for the other ones. For a morphism $f\colon v\to w$ let $E(f)\colon E(w)\to E(v)$ be the identity of $k$ if
$v$ and $w$ are isomorphic to $x$, and zero otherwise. This is a functor. Indeed, let $g\colon u\to v$ and $f\colon v\to w$. If $u$ and $w$
are isomorphic to $x$, then $[x]\leq[v]\leq[x]$ by {prf:ref}`lem-isomorphisms-in-an-ei-category`(3), so $v$ is isomorphic to $x$, and
$E(fg)$ and $E(g)E(f)$ are both the identity. Otherwise one of the spaces $E(u)$ and $E(w)$ is zero, and both maps are zero. The $kG$-module
$E(x)$ is the trivial module $k$.

Let $\mathcal P$ be the class of all functors $M\colon\mathcal C^{\mathrm{op}}\to\mathbf{Mod}_k$ such that $M(w)\neq0$ only if $[w]\leq[x]$.
It contains $E$, and it contains the submodules and the direct sums of its members. Let $z$ be an object with $[z]\leq[x]$. If
$h_z(w)=k[\mathcal C(w,z)]$ is not zero, then $[w]\leq[z]\leq[x]$. So $h_z$ is in $\mathcal P$. Let $M$ be in $\mathcal P$. By the Yoneda
lemma ({prf:ref}`thm-linear-yoneda`) every element $m\in M(z)$ is the image of $1_z$ under a homomorphism $h_z\to M$. If $m\neq0$, then
$[z]\leq[x]$. So there is a surjective homomorphism onto $M$ from a direct sum of modules $h_z$ with $[z]\leq[x]$. These modules are
projective by {prf:ref}`thm-modules-over-category-algebras`(3). It follows by induction that there is an exact sequence

$$
0\to K\to P_{n-1}\to\cdots\to P_0\to E\to0
$$

in which all $P_i$ are direct sums of modules $h_z$ with $[z]\leq[x]$, and in which $K$ is in $\mathcal P$, where $K=E$ if $n=0$. As
$\operatorname{pd}(E)\leq n$ by {prf:ref}`prop-global-dimension`, the module $K$ is projective
({prf:ref}`thm-projective-dimension-and-resolutions`(1)). So it is a direct summand of a direct sum of modules $h_z$ with $[z]\leq[x]$, by
{prf:ref}`prop-projective-modules-are-direct-summands`(2).

We evaluate at $x$. If $h_z(x)=k[\mathcal C(x,z)]$ is not zero for an object $z$ with $[z]\leq[x]$, then $[x]\leq[z]$, and there is an
isomorphism $\theta\colon x\to z$. Then $\gamma\mapsto\theta\gamma$ is a bijection from $G$ to $\mathcal C(x,z)$, and it induces an
isomorphism $kG\cong h_z(x)$ of right $kG$-modules. So the $kG$-modules $P_i(x)$ are free, and $K(x)$ is a direct summand of a free module.
The sequence

$$
0\to K(x)\to P_{n-1}(x)\to\cdots\to P_0(x)\to k\to0
$$

is exact. Therefore the projective dimension of the trivial right $kG$-module $k$ is at most $n$. By
{prf:ref}`prop-cohomological-dimension-and-cohomology` the group $G$ has a finite cohomological dimension over $k$, and by
{prf:ref}`prop-cohomological-dimension-of-finite-groups`(2) the order of the finite group $G$ is invertible in $k$.

(2) Since $k\mathcal C\neq0$, we have $\operatorname{gldim}k\mathcal C=0$ if and only if $k\mathcal C$ is semisimple
({prf:ref}`prop-global-dimension-zero`). If $\mathcal C$ is a groupoid, then this holds if and only if the orders are invertible, by
{prf:ref}`prop-algebra-of-a-finite-groupoid`(2). If $k\mathcal C$ is semisimple, then the orders are invertible by (1), and the span $R$ of
the noninvertible morphisms is the Jacobson radical ({prf:ref}`prop-radical-of-an-ei-category-algebra`(3)), which is zero by
{prf:ref}`thm-semisimple-j-semisimple`. So $\mathcal C$ is a groupoid.

(3) If all the orders are invertible in $k$, then the left and the right global dimension are equal by
{prf:ref}`thm-homology-of-an-ei-category-algebra`(3). Otherwise (1), for $\mathcal C$ and for the EI category $\mathcal C^{\mathrm{op}}$,
shows that $k\mathcal C$ and $k(\mathcal C^{\mathrm{op}})\cong(k\mathcal C)^{\mathrm{op}}$ have infinite global dimension. An integer is
invertible in $k$ if and only if it is invertible in $k'$. So by (1) we may assume that the orders are invertible in $k$ and in $k'$. Let
$F$ be the prime field of $k$ and of $k'$. Then $C(f;k)=k\otimes_FC(f;F)$ for every noninvertible morphism $f$, and $H_n(C(f;k))\cong
k\otimes_FH_n(C(f;F))$, because the functor $k\otimes_F-$ is exact. So $H_n(C(f;k))\neq0$ if and only if $H_n(C(f;F))\neq0$, and the same
holds for $k'$. The assertion follows from {prf:ref}`thm-homology-of-an-ei-category-algebra`(3).
:::

(sec-factorisations-and-partially-ordered-sets)=
## Factorisations and partially ordered sets

:::{prf:definition} Proper factorisations
:label: def-partially-ordered-set-of-factorisations

Let $\mathcal C$ be a small EI category, and let $f\colon X\to Y$ be a noninvertible morphism of $\mathcal C$. A *proper factorisation* of
$f$ is a triple $(Z,u,v)$ of an object $Z$ and noninvertible morphisms $u\colon X\to Z$ and $v\colon Z\to Y$ with $vu=f$. We write
$(Z,u,v)\leq(Z',u',v')$ if there is a morphism $h\colon Z\to Z'$ with

$$
hu=u'\qquad\text{and}\qquad v'h=v .
$$

This relation is reflexive and transitive. Two proper factorisations $z$ and $z'$ are *equivalent* if $z\leq z'$ and $z'\leq z$. The
*partially ordered set of proper factorisations* $F(f)$ is the set of the equivalence classes $[Z,u,v]$ with the induced order.
:::

If $z=(Z,u,v)$ and $z'=(Z',u',v')$ are equivalent, then there are morphisms in both directions between $Z$ and $Z'$. So by
{prf:ref}`lem-isomorphisms-in-an-ei-category`(1) every morphism $h\colon Z\to Z'$ with $hu=u'$ and $v'h=v$ is an isomorphism. Conversely, if
there is an isomorphism $h$ with these properties, then $h^{-1}u'=u$ and $vh^{-1}=v'$, and the two factorisations are equivalent. Hence
$[Z,u,v]\mapsto[u,v]$ is a bijection from $F(f)$ to the set $\Sigma_2(f)$ of the classes of the strings of length $2$ with the composite
$f$.

:::{prf:theorem} Factorisations and reduced homology
:label: thm-factorisations-and-reduced-homology

Let $\mathcal C$ be a small EI category, and let $f\colon X\to Y$ be a noninvertible morphism of $\mathcal C$. Suppose that for any two
proper factorisations $(Z,u,v)$ and $(Z',u',v')$ of $f$ there is at most one morphism $h\colon Z\to Z'$ with $hu=u'$ and $v'h=v$. This holds
if every morphism of $\mathcal C$ is an epimorphism, and also if every morphism of $\mathcal C$ is a monomorphism.

1. Let $n\geq1$. For a string $(f_1,\dots,f_n)$ with the objects $X=X_0,\dots,X_n=Y$ and the composite $f$ let

   $$
     z_i=[X_i,\,f_i\cdots f_1,\,f_n\cdots f_{i+1}]\in F(f)\qquad(1\leq i\leq n-1).
   $$

   Then $z_1<\dots<z_{n-1}$, and $[f_1,\dots,f_n]\mapsto(z_1<\dots<z_{n-1})$ is a bijection from $\Sigma_n(f)$ to the set of the chains of
   $F(f)$ with $n-1$ elements.
1. For every commutative ring $k$ and all $n\geq1$ there is an isomorphism

   $$
     H_n(C(f;k))\cong\widetilde H_{n-2}(F(f);k).
   $$
:::

:::{prf:proof}
Let $h,h'\colon Z\to Z'$ be morphisms with $hu=u'=h'u$ and $v'h=v=v'h'$. If $u$ is an epimorphism or $v'$ is a monomorphism, then $h=h'$. So
the hypothesis holds in the two cases that are mentioned.

(1) Let $u_i=f_i\cdots f_1$ and $v_i=f_n\cdots f_{i+1}$ for $1\leq i\leq n-1$. These morphisms are noninvertible by
{prf:ref}`lem-isomorphisms-in-an-ei-category`(2), and $v_iu_i=f$. For $1\leq i\leq n-2$ we have $f_{i+1}u_i=u_{i+1}$ and
$v_{i+1}f_{i+1}=v_i$. So $z_i\leq z_{i+1}$. If they were equal, then there would be a morphism from $X_{i+1}$ to $X_i$, and $f_{i+1}$ would
be an isomorphism by {prf:ref}`lem-isomorphisms-in-an-ei-category`(1). So $z_i<z_{i+1}$.

Suppose that $(f_1',\dots,f_n')$ is equivalent to $(f_1,\dots,f_n)$ by means of $\theta_0,\dots,\theta_n$, and let $u_i'$ and $v_i'$ be the
corresponding morphisms. From $f_i'\theta_{i-1}=\theta_if_i$ for all $i$ we get $u_i'=u_i'\theta_0=\theta_iu_i$ and
$v_i'\theta_i=\theta_nv_i=v_i$. So the two strings define the same elements $z_i$, and the map in (1) is well defined.

It is injective. Let $(f_1,\dots,f_n)$ and $(f_1',\dots,f_n')$ be strings with the composite $f$ that define the same elements of $F(f)$.
Then there are isomorphisms $\theta_i\colon X_i\to X_i'$ with $\theta_iu_i=u_i'$ and $v_i'\theta_i=v_i$ for $1\leq i\leq n-1$. Let
$\theta_0=1_X$ and $\theta_n=1_Y$. We show that $f_i'\theta_{i-1}=\theta_if_i$ for $1\leq i\leq n$. For $n=1$ both sides are $f$. Let
$n\geq2$. For $i=1$ the equation is $u_1'=\theta_1u_1$, and for $i=n$ it is $v_{n-1}'\theta_{n-1}=v_{n-1}$. For $1<i<n$ let
$h=f_i'\theta_{i-1}$ and $h'=\theta_if_i$, two morphisms from $X_{i-1}$ to $X_i'$. Then

$$
\begin{aligned}
hu_{i-1}&=f_i'u_{i-1}'=u_i',&\qquad v_i'h&=v_{i-1}'\theta_{i-1}=v_{i-1},\\
h'u_{i-1}&=\theta_iu_i=u_i',&\qquad v_i'h'&=v_if_i=v_{i-1}.
\end{aligned}
$$

So $h=h'$ by the hypothesis on $f$, applied to the proper factorisations $(X_{i-1},u_{i-1},v_{i-1})$ and $(X_i',u_i',v_i')$.

It is surjective. For $n=1$ the empty chain is the image of $[f]$. Let $n\geq2$, let $z_1<\dots<z_{n-1}$ be a chain of $F(f)$, and let
$(X_i,u_i,v_i)$ represent $z_i$. For $2\leq i\leq n-1$ we choose a morphism $f_i\colon X_{i-1}\to X_i$ with $f_iu_{i-1}=u_i$ and
$v_if_i=v_{i-1}$. It is noninvertible, because otherwise $z_{i-1}=z_i$. Let $f_1=u_1$ and $f_n=v_{n-1}$. Then $f_i\cdots f_1=u_i$ and
$f_n\cdots f_{i+1}=v_i$ for $1\leq i\leq n-1$, by induction on $i$ and by descending induction on $i$. So $(f_1,\dots,f_n)$ is a string with
the composite $v_1u_1=f$, and its image is the given chain.

(2) By (1) there are isomorphisms of $k$-modules $\beta_n\colon C_n(f;k)\to\widetilde C_{n-2}(F(f);k)$ for $n\geq1$, where $\widetilde
C(F(f);k)$ is the augmented chain complex, and both complexes are zero in all other degrees. Let $n\geq2$, and let $z_1<\dots<z_{n-1}$ be
the chain of the string $(f_1,\dots,f_n)$. If $f_j$ and $f_{j+1}$ are replaced by $f_{j+1}f_j$, then the object $X_j$ is omitted, and the
morphisms $u_i$ and $v_i$ for $i\neq j$ do not change. So the chain of the new string arises from the given one by omitting $z_j$. The
element $z_j$ has the position $j-1$ if the positions are counted from $0$, as in
{prf:ref}`def-reduced-homology-of-a-partially-ordered-set`. So the simplicial differential $\partial'$ satisfies

$$
\partial'\beta_n[f_1,\dots,f_n]=\sum_{j=1}^{n-1}(-1)^{j-1}\beta_{n-1}[f_1,\dots,f_{j+1}f_j,\dots,f_n].
$$

In {eq}`eq-differential-of-the-complex-of-factorisations` the sign is $(-1)^{n-j-1}=(-1)^n(-1)^{j-1}$. Hence
$\partial'\beta_n=(-1)^n\beta_{n-1}\partial$ for $n\geq2$. Let $\varepsilon_1=1$ and $\varepsilon_n=(-1)^n\varepsilon_{n-1}$ for $n\geq2$.
Then $\partial'(\varepsilon_n\beta_n)=\varepsilon_{n-1}\beta_{n-1}\partial$. So the maps $\varepsilon_n\beta_n$ form an isomorphism from
$C(f;k)$ to the complex $\widetilde C(F(f);k)$ shifted by two degrees, and the assertion follows.
:::

:::{prf:corollary} Global dimension and factorisations
:label: cor-global-dimension-and-factorisations

Let $k$ be a field, and let $\mathcal C$ be a nonempty small EI category with finitely many objects. Suppose that all morphisms of $\mathcal
C$ are epimorphisms, or that all morphisms of $\mathcal C$ are monomorphisms. Suppose also that $\mathrm{Aut}(X)$ is finite and its order is
invertible in $k$ for every object $X$. Then $\operatorname{gldim}k\mathcal C$ is the largest element of the set

$$
\{0\}\cup\{n\geq1:\widetilde H_{n-2}(F(f);k)\neq0\text{ for some noninvertible }f\}.
$$
:::

:::{prf:proof}
This is {prf:ref}`thm-homology-of-an-ei-category-algebra`(3) with the isomorphisms of {prf:ref}`thm-factorisations-and-reduced-homology`(2).
:::

The number $n=1$ belongs to the set in the corollary if and only if $F(f)$ is empty for some noninvertible $f$, because the reduced homology
in degree $-1$ is not zero only for the empty set ({prf:ref}`prop-reduced-homology-in-low-degrees`(1)).

:::{prf:example} Ordered sets, injective maps, and transitive actions
:label: ex-factorisations-in-ei-categories

Let $k$ be a field.

1. Let $P$ be a nonempty finite partially ordered set, regarded as a category. For the morphism $f\colon a\to b$ with $a<b$ the partially
   ordered set $F(f)$ is isomorphic to the open interval $(a,b)=\{c\in P:a<c<b\}$. So $\operatorname{gldim}kP$ is the largest element of the
   set

   $$
     \{0\}\cup\{n\geq1:\widetilde H_{n-2}((a,b);k)\neq0\text{ for some }a<b\text{ in }P\}.
   $$
1. Let $m\in\mathbb{N}$, and let $\mathcal C$ be the category with the objects $[a]=\{1,\dots,a\}$ for $0\leq a\leq m$ and the injective
   maps as morphisms. If the characteristic of $k$ does not divide $m!$, then $\operatorname{gldim}k\mathcal C=m$, and otherwise
   $\operatorname{gldim}k\mathcal C=\infty$.
1. Let $G$ be a finite group, and let $\mathcal O_G$ be its orbit category. For a morphism $f\colon G/J\to G/K$ with $f(J)=gK$ the group $J$
   is contained in $H=gKg^{-1}$, and $f$ is noninvertible if and only if $J\neq H$. In this case $F(f)$ is isomorphic to the set $(J,H)$ of
   the subgroups $W$ of $G$ with $J\subsetneq W\subsetneq H$, ordered by inclusion. If the order of $G$ is invertible in $k$, then
   $\operatorname{gldim}k\mathcal O_G$ is the largest element of the set

   $$
     \{0\}\cup\{n\geq1:\widetilde H_{n-2}((J,H);k)\neq0\text{ for some subgroups }J\subsetneq H\text{ of }G\}.
   $$

   For example, if $G$ has prime order $p$, then $\operatorname{gldim}k\mathcal O_G=1$ if the characteristic of $k$ is different from $p$,
   and $\operatorname{gldim}k\mathcal O_G=\infty$ otherwise.
:::

:::{prf:proof}
(1) There is at most one morphism between two elements of $P$. So every morphism is an epimorphism and a monomorphism, and all automorphism
groups are trivial. The noninvertible morphisms are those with $a<b$. A proper factorisation of $f\colon a\to b$ is given by an element $c$
with $a<c<b$, and $c\leq c'$ as elements of $P$ if and only if the corresponding factorisations satisfy the relation in
{prf:ref}`def-partially-ordered-set-of-factorisations`. The assertion on the global dimension is
{prf:ref}`cor-global-dimension-and-factorisations`.

(2) By {prf:ref}`ex-ei-categories`(2) $\mathcal C$ is an EI category in which every morphism is a monomorphism, and the orders of the
automorphism groups are the numbers $a!$ with $0\leq a\leq m$. They are all invertible in $k$ if and only if $m!$ is. If this is not the
case, then the global dimension is infinite by {prf:ref}`cor-finite-global-dimension-of-ei-category-algebras`(1).

Let $f\colon[a]\to[b]$ be noninvertible. Then $a<b$, and $X=[b]\setminus f([a])$ has $b-a\geq1$ elements. To a proper factorisation
$(Z,u,v)$ of $f$ we assign the image $W=v(Z)$. We have $f([a])\subseteq W\subseteq[b]$, and both inclusions are strict, because $u$ and $v$
are not bijective. Every set $W$ with $f([a])\subsetneq W\subsetneq[b]$ occurs: if $W$ has $c$ elements, choose a bijection from $[c]$ to
$W$, let $v$ be the composite with the inclusion of $W$ in $[b]$, and let $u$ be the map with $vu=f$. If $(Z,u,v)\leq(Z',u',v')$ by means of
$h$, then $v=v'h$ and $v(Z)\subseteq v'(Z')$. Conversely, if $v(Z)\subseteq v'(Z')$, then there is an injective map $h$ with $v'h=v$, and
$v'hu=vu=f=v'u'$ implies $hu=u'$. So $F(f)$ is isomorphic to the set of these sets $W$, ordered by inclusion, and $W\mapsto W\setminus
f([a])$ is an isomorphism onto the set $B(X)$ of the nonempty subsets of $X$ that are different from $X$. By
{prf:ref}`ex-reduced-homology-of-partially-ordered-sets`(2) the vector space $\widetilde H_{n-2}(F(f);k)$ is not zero for $n=b-a$, and it is
zero for all other $n$. The numbers $b-a$ for $0\leq a<b\leq m$ are the numbers $1,\dots,m$. So $\operatorname{gldim}k\mathcal C=m$ by
{prf:ref}`cor-global-dimension-and-factorisations`, if $m!$ is invertible in $k$.

(3) The point $J\in G/J$ is fixed by the elements of $J$, and so is its image $gK$, whose stabiliser is $H=gKg^{-1}$. So $J\subseteq H$.
Since $f$ is surjective, it is bijective if and only if $|G/J|=|G/K|$, that is, if and only if $|J|=|H|$, or $J=H$.

Let $J\neq H$. To a proper factorisation $(Z,u,v)$ of $f$ we assign the stabiliser $W$ of the point $u(J)\in Z$. In the same way as before
$J\subseteq W\subseteq H$, since $v(u(J))=gK$, and both inclusions are strict, because $u$ and $v$ are not bijective. Every subgroup $W$
with $J\subsetneq W\subsetneq H$ occurs for $Z=G/W$, $u(aJ)=aW$, and $v(aW)=agK$. Let $(Z',u',v')$ be a second proper factorisation, with
the stabiliser $W'$ of $u'(J)$. If there is a morphism $h$ with $hu=u'$, then $h$ maps $u(J)$ to $u'(J)$, and $W\subseteq W'$. Conversely,
if $W\subseteq W'$, then $a\,u(J)\mapsto a\,u'(J)$ for $a\in G$ is a well-defined map $h\colon Z\to Z'$, because $G$ acts transitively on
$Z$. It is a morphism with $hu=u'$, and $v'hu=v'u'=f=vu$ implies $v'h=v$, because $u$ is surjective. So $F(f)\cong(J,H)$.

By {prf:ref}`ex-ei-categories`(3) every morphism of $\mathcal O_G$ is an epimorphism, and the orders of the automorphism groups divide
$|G|$. If $|G|$ is invertible in $k$, then the assertion on the global dimension follows from
{prf:ref}`cor-global-dimension-and-factorisations`, because every pair $J\subsetneq H$ occurs for the morphism $G/J\to G/H$ with $aJ\mapsto
aH$. If $G$ has prime order $p$, then the only pair is $\{1\}\subsetneq G$, with the empty set $(\{1\},G)$, and the reduced homology of the
empty set is $k$ in degree $-1$ and zero in all other degrees. So the global dimension is $1$ if $p$ is invertible in $k$. The object
$G/\{1\}$ has the automorphisms $x\mapsto xg$ for $g\in G$, and its automorphism group has the order $p$. So the global dimension is
infinite if $p$ is the characteristic of $k$, by {prf:ref}`cor-finite-global-dimension-of-ei-category-algebras`(1).
:::

By {prf:ref}`ex-category-algebras`(2) and {prf:ref}`cor-finite-global-dimension-of-ei-category-algebras`(3) the assertion in (1) also holds
for the incidence algebra $I(P,k)$, which is isomorphic to the opposite algebra of $kP$. The global dimension of incidence algebras is the
subject of [](#sec-global-dimension-of-incidence-algebras).

:::{prf:example} Strings that are not chains
:label: ex-strings-that-are-not-chains

Let $\mathcal C$ be the category with the four objects $X$, $Z$, $Z'$, $Y$ and, besides the identities, the seven morphisms

$$
\begin{gathered}
u\colon X\to Z,\qquad a,b\colon Z\to Z',\qquad v\colon Z'\to Y,\\
w\colon X\to Z',\qquad t\colon Z\to Y,\qquad f\colon X\to Y,
\end{gathered}
$$

with the composites $au=bu=w$, $va=vb=t$, and $vw=tu=f$. The composition is associative, since $v(au)=vw=f=tu=(va)u$, and in the same way
for $b$. This is an EI category, its only automorphisms are the identities, and $\ell(\mathcal C)=3$. The morphism $u$ is not an
epimorphism, and $v$ is not a monomorphism. Let $k$ be a field.

Since only identities are invertible, equivalent strings are equal. So $C(f;k)$ has the bases $[f]$ in degree $1$, $[u,t]$ and $[w,v]$ in
degree $2$, and $[u,a,v]$ and $[u,b,v]$ in degree $3$, and the differentials are

$$
\partial[u,t]=\partial[w,v]=[f],\qquad\partial[u,a,v]=\partial[u,b,v]=[u,t]-[w,v].
$$

Hence $H_1(C(f;k))=H_2(C(f;k))=0$, and $H_3(C(f;k))$ is spanned by $[u,a,v]-[u,b,v]$. By
{prf:ref}`thm-homology-of-an-ei-category-algebra`(3) $\operatorname{gldim}k\mathcal C=3$. On the other hand $F(f)$ has the two elements
$[Z,u,t]<[Z',w,v]$, and its reduced homology is zero by {prf:ref}`cor-reduced-homology-of-a-cone`(1). The set $F(w)$ consists of the two
incomparable elements $[Z,u,a]$ and $[Z,u,b]$, the set $F(t)$ consists of the two incomparable elements $[Z',a,v]$ and $[Z',b,v]$, and
$F(u)$, $F(a)$, $F(b)$, and $F(v)$ are empty. The reduced homology of a set of two incomparable elements is $k$ in degree $0$ and zero in
all other degrees ({prf:ref}`ex-reduced-homology-of-partially-ordered-sets`(1)), and that of the empty set is $k$ in degree $-1$ and zero in
all other degrees. So the largest element of the set in {prf:ref}`cor-global-dimension-and-factorisations` is $2$, and not $3$. Here every
single morphism is an epimorphism or a monomorphism, since only $u$ is not an epimorphism, and $u$ is a monomorphism. So the hypothesis of
the corollary that one of the two properties holds for all morphisms cannot be weakened to this, and the hypothesis on $f$ cannot be omitted
in {prf:ref}`thm-factorisations-and-reduced-homology`. The reason is that the two strings $(u,a,v)$ and $(u,b,v)$ define the same chain in
$F(f)$.
:::

% history

Mitchell's paper of 1972 on rings with several objects assigns to a small preadditive category the ring of its matrices of morphisms, and it
shows that the additive functors from the category to abelian groups are the modules over this ring if there are only finitely many objects
(Theorem 7.1, p. 33 of {cite}`Mitchell1972`). Composites are written there in the order of the diagram, so covariant functors correspond to
right modules. The incidence algebra of a finite partially ordered set is an example in the same section (Section 7, Example 1, p. 33 of
{cite}`Mitchell1972`). Mitchell remarks that the ring that belongs in this way to a small category and a ring of coefficients is the
convolution ring of a small category, which Lawvere had defined in an unpublished manuscript of 1962, together with the theorem on modules
for functors with values in abelian groups (Remark, p. 37 of {cite}`Mitchell1972`).

EI categories are treated in the book of tom Dieck of 1987 on transformation groups, with the partial order on the isomorphism classes of
the objects and with contravariant functors as right modules; the orbit category of a group is one of the examples (Section I.11, pp. 77–83
of {cite}`tomDieck1987`). According to Xu, much of the general theory in this section of the book is due to Lück (p. 161 of {cite}`Xu2007`),
whose own account appeared in 1989 {cite:p}`Luck1989`. For the groupoid of a finite inverse semigroup, Steinberg used the decomposition of
the algebra into matrix algebras over group algebras in order to describe the semigroup algebra {cite:p}`Steinberg2006`, (Introduction and
Section 4.2 of {cite}`Steinberg2008`).

For a finite partially ordered set, Igusa and Zacharia showed in 1990 that the Ext groups between the simple modules of two comparable
elements are the reduced cohomology groups of the open interval between them, with the degrees shifted by two, by means of a complex of
tensor powers over the subalgebra that is spanned by the idempotents of the elements. They note that this determines the global dimension,
and that it depends only on the characteristic of the field; an example of Mitchell shows that it does depend on the characteristic (Theorem
1.2, Corollary 2.1, and Proposition 2.3, pp. 875–876 of {cite}`IgusaZacharia1990`).

Xu studied the algebras of finite EI categories and their modules in a paper of 2007. It contains the theorem that such an algebra over a
field has finite global dimension if and only if the orders of the automorphism groups are invertible, and that the length of the category
is then an upper bound (Theorem 4.2.4, p. 180 of {cite}`Xu2007`). Webb applied these algebras to Alperin's weight conjecture, with the orbit
category of a finite group, in which every morphism is an epimorphism (p. 4073 and Corollary 2.6, p. 4078 of {cite}`Webb2008`). Li and Zhang
determined the global dimensions of the algebras of several finite categories of injective maps, such as the one in
{prf:ref}`ex-factorisations-in-ei-categories`(2), by the restriction of projective resolutions from larger infinite categories (Theorem 1.1
of {cite}`LiZhang2019`).

Two preprints, which have not been refereed, connect the homological algebra of these algebras with strings of morphisms that have a fixed
composite. Favero and Layeghi express the Ext groups between simple modules, for graded categories in which the morphisms of degree zero
form a groupoid with at most one morphism between any two objects, by the reduced cohomology of spaces that are made of such strings
(Definitions 2.20 and 2.31 and Proposition 2.40 of {cite}`FaveroLayeghi2025`). Lupini considers categories of transitive actions of a finite
group, and decomposes the relative bar complex over the algebra of the isomorphisms, which may include nontrivial automorphism groups,
according to the composite; the summands are identified there with the reduced chain complexes of partially ordered sets of subgroups
(Sections 4.1 and 4.2, and Theorem 4.1 of {cite}`LupiniMackeyFunctors2026`). {prf:ref}`prop-strings-and-tensor-powers`,
{prf:ref}`thm-homology-of-an-ei-category-algebra`, and {prf:ref}`thm-factorisations-and-reduced-homology` give this argument for EI
categories with finitely many objects; the third one has a condition, which holds if all morphisms are epimorphisms or all morphisms are
monomorphisms.

% formalisation-note

In Tau Ceti the algebra of a preadditive category is defined in the file `CategoryAlgebra.lean` of the directory
`TauCeti/CategoryTheory/Preadditive`, with the product in the order of the diagram, which is the opposite of the product on this page. It
has a unit element if the category has finitely many objects. The theorem that its modules are the additive functors is in the file
`ModCat/CategoryAlgebra.lean` of the same directory, and a comparison of the Tor groups over the category and over its algebra is in
`TauCeti/Algebra/Homology/BalancedTor/CategoryAlgebra.lean`. No declarations were found for the algebra of a category that is not
preadditive, for the algebra of a groupoid, and for EI categories, their strings, and the results on their homology and global dimension.
