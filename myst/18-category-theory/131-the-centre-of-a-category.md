(sec-centre-of-a-category)=
# The centre of a category

The centre of a category consists of the natural transformations from the identity functor to itself. It generalises the centre of a monoid, a group, or a ring. For example, the centre of the category of modules over a ring $R$ is the centre of $R$. An element of the centre acts on all arrows of the category, and a localisation functor transports this action to the localised category. So a localisation of a linear category is linear again.

This page contains the following statements.

* {prf:ref}`def-centre-of-a-category` introduces the centre, and {prf:ref}`prop-properties-of-the-centre` describes its action on arrows.
* {prf:ref}`prop-centre-and-fully-faithful-functors` is about fully faithful functors and separating families.
* {prf:ref}`thm-centre-of-a-module-category` computes the centre of a category of modules.
* {prf:ref}`thm-centre-and-localisation` is about the centre of a localisation.
* {prf:ref}`thm-linear-structures-on-localisations` is about linear structures on localised categories.
* {prf:ref}`ex-centres-of-categories` contains examples.

We enlarge the universe where necessary, so that the centre of a category is a set ({prf:ref}`rem-foundations`).

:::{prf:definition} Centre of a category
:label: def-centre-of-a-category

Let $\mathcal C$ be a category. The *centre* $Z(\mathcal C)$ of $\mathcal C$ is the monoid of the natural transformations from the identity functor $1_{\mathcal C}$ to itself, with the composition as multiplication. An element of $Z(\mathcal C)$ is a family $z=(z_X)$ of endomorphisms $z_X\colon X\to X$, one for each object $X$ of $\mathcal C$, with $fz_X=z_Yf$ for all arrows $f\colon X\to Y$.
:::

For a preadditive category this is the definition in {prf:ref}`prop-linear-structures-and-the-centre`, and the centre is then a commutative ring.

:::{prf:proposition} Action of the centre
:label: prop-properties-of-the-centre

Let $\mathcal C$ be a category. For $z\in Z(\mathcal C)$ and an arrow $f\colon X\to Y$ of $\mathcal C$ let $zf=fz_X=z_Yf$.

1. The monoid $Z(\mathcal C)$ is commutative.
1. The assignment $(z,f)\mapsto zf$ is an action of $Z(\mathcal C)$ on the set $\mathcal C(X,Y)$, and $z(gf)=(zg)f=g(zf)$ for all composable arrows $f$ and $g$.
1. If $z$ is invertible in $Z(\mathcal C)$ and $f$ is an isomorphism, then $zf$ is an isomorphism with the inverse $z^{-1}f^{-1}$. An element $z$ of $Z(\mathcal C)$ is invertible if and only if all $z_X$ are isomorphisms.
1. If $\mathcal C$ is preadditive, then the sets $\mathcal C(X,Y)$ are modules over the ring $Z(\mathcal C)$. For every integer $n$ the element $(-1)^n\in Z(\mathcal C)$ is invertible, and it acts on arrows by $f\mapsto(-1)^nf$.

:::

:::{prf:proof}
(1) For $z,z'\in Z(\mathcal C)$ the naturality of $z$ for the arrow $f=z'_X$ gives $z'_Xz_X=z_Xz'_X$.

(2) We have $1f=f$ and $(zz')f=fz_Xz'_X=fz'_Xz_X=z(z'f)$. Moreover $z(gf)=gfz_X=g(zf)$ and $z(gf)=gz_Yf=(zg)f$ for $f\colon X\to Y$.

(3) By (2) we have $(z^{-1}f^{-1})(zf)=z^{-1}z(f^{-1}f)=1$, and in the same way $(zf)(z^{-1}f^{-1})=1$. If all $z_X$ are isomorphisms, then the family $(z_X^{-1})$ is natural.

(4) The first assertion is {prf:ref}`prop-linear-structures-and-the-centre`(2) for the identity of $Z(\mathcal C)$. The unit of the ring $Z(\mathcal C)$ is the family $(1_X)$, and hence $(-1)_X=-1_X$.
:::

:::{prf:proposition} Fully faithful functors
:label: prop-centre-and-fully-faithful-functors

1. Let $F\colon\mathcal C\to\mathcal D$ be a fully faithful functor. There is a unique homomorphism $F^*\colon Z(\mathcal D)\to Z(\mathcal C)$ of monoids with $F((F^*z)_X)=z_{FX}$ for all $z\in Z(\mathcal D)$ and all objects $X$ of $\mathcal C$. If $F$ is an equivalence of categories, then $F^*$ is an isomorphism. If $F$ is an additive functor between preadditive categories, then $F^*$ is a homomorphism of rings.
1. Let $\mathcal G$ be a set of objects of $\mathcal C$ such that two arrows $f,g\colon X\to Y$ of $\mathcal C$ are equal if $fh=gh$ for all $G\in\mathcal G$ and all $h\colon G\to X$. An element $z$ of $Z(\mathcal C)$ is determined by the endomorphisms $z_G$ with $G\in\mathcal G$.

:::

:::{prf:proof}
(1) Since $F$ is fully faithful, there is a unique family $(F^*z)_X$ with the stated property. It is natural, because its image under $F$ is natural and $F$ is faithful. The uniqueness shows that $F^*$ is a homomorphism. Let $F$ be an equivalence. If $F^*z=F^*z'$, then $z$ and $z'$ agree on all objects $FX$. Every object $Y$ of $\mathcal D$ is isomorphic to an object $FX$ by {prf:ref}`thm-equivalence-criterion`, and the naturality for an isomorphism $FX\to Y$ gives $z_Y=z'_Y$. Conversely, let $w\in Z(\mathcal C)$. We choose isomorphisms $u_Y\colon FX_Y\to Y$ and put $z_Y=u_YF(w_{X_Y})u_Y^{-1}$. For $g\colon Y\to Y'$ the arrow $u_{Y'}^{-1}gu_Y$ is the image of an arrow $X_Y\to X_{Y'}$, so the naturality of $w$ gives $gz_Y=z_{Y'}g$. For $Y=FX$ the arrow $u_Y$ is the image of an arrow $X_Y\to X$, and the naturality of $w$ gives $z_{FX}=F(w_X)$. So $F^*z=w$.

(2) For $h\colon G\to X$ we have $z_Xh=hz_G$. So the endomorphisms $z_G$ determine $z_X$.
:::

:::{prf:theorem} Centre of a module category
:label: thm-centre-of-a-module-category

Let $R$ be a ring. For an element $c$ of the centre of $R$ let $\ell(c)$ be the family of the maps $M\to M$, $m\mapsto cm$, for the left $R$-modules $M$. Then $\ell$ is an isomorphism from the centre of the ring $R$ to the centre of the category of left $R$-modules. The same holds for every full subcategory of the category of left $R$-modules that contains the module $R$.
:::

:::{prf:proof}
Let $\mathcal M$ be such a full subcategory. If $c$ is central, then $m\mapsto cm$ is $R$-linear, and all homomorphisms of modules commute with these maps. So $\ell(c)\in Z(\mathcal M)$, and $\ell$ is a homomorphism of rings. It is injective, because $\ell(c)_R(1)=c$. Let $z\in Z(\mathcal M)$, and let $c=z_R(1)$. For $M\in\mathcal M$ and $m\in M$ the naturality of $z$ for the homomorphism $R\to M$, $r\mapsto rm$, gives $z_M(m)=cm$. In particular $z_R(r)=cr$ for $r\in R$. Since $z_R$ is $R$-linear, also $z_R(r)=rz_R(1)=rc$. So $c$ is central, and $z=\ell(c)$.
:::

:::{prf:theorem} Centre of a localisation
:label: thm-centre-and-localisation

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows.

1. An element $w$ of $Z(\mathcal D)$ is determined by the endomorphisms $w_{LX}$ for the objects $X$ of $\mathcal C$.
1. There is a unique homomorphism $L_*\colon Z(\mathcal C)\to Z(\mathcal D)$ of monoids with $(L_*z)_{LX}=L(z_X)$ for all $z\in Z(\mathcal C)$ and all objects $X$ of $\mathcal C$.
1. If $\mathcal C$ and $\mathcal D$ are preadditive categories and $L$ is additive, then $L_*$ is a homomorphism of rings.

:::

:::{prf:proof}
By {prf:ref}`thm-categorical-localisation-universal-property` the map $w\mapsto wL$ is a bijection from the set of natural transformations $1_{\mathcal D}\to1_{\mathcal D}$ to the set of natural transformations $L\to L$. This is (1). For $z\in Z(\mathcal C)$ the family $L(z_X)$ is a natural transformation $L\to L$, and so it is induced by a unique element $L_*z$ of $Z(\mathcal D)$. The equations $L_*(zz')=L_*(z)L_*(z')$, $L_*(1)=1$, and in the case of (3) also $L_*(z+z')=L_*(z)+L_*(z')$, hold on the objects $LX$, and hence they hold by (1).
:::

:::{prf:theorem} Linear structures on localisations
:label: thm-linear-structures-on-localisations

Let $k$ be a commutative ring, let $\mathcal C$ be a $k$-linear category, and let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows.

1. Suppose that $\mathcal D$ is preadditive and that $L$ is additive. There is a unique structure of a $k$-linear category on $\mathcal D$ with the given addition for which $L$ is $k$-linear. Let $\mathcal E$ be a $k$-linear category. An additive functor $F\colon\mathcal D\to\mathcal E$ is $k$-linear if and only if $FL$ is $k$-linear.
1. Suppose that $\mathcal C$ is an additive category, that $W$ contains all identities, and that $s\oplus s'\in W$ for all $s,s'\in W$. Then $\mathcal D$ is an additive category with a unique structure of a $k$-linear category for which $L$ is $k$-linear.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-linear-structures-and-the-centre` the $k$-linear structure of $\mathcal C$ corresponds to a homomorphism $\varphi\colon k\to Z(\mathcal C)$, and the $k$-linear structures on $\mathcal D$ correspond to the homomorphisms $\psi\colon k\to Z(\mathcal D)$. By {prf:ref}`prop-linear-functors`(1) the functor $L$ is $k$-linear if and only if $\psi(r)_{LX}=L(\varphi(r)_X)$ for all $r\in k$ and all objects $X$. By {prf:ref}`thm-centre-and-localisation` this means that $\psi=L_*\varphi$. If $FL$ is $k$-linear, then $F(r1_{LX})=FL(r1_X)=r1_{FLX}$ for all $r$ and $X$. Every object $Y$ of $\mathcal D$ is isomorphic to an object $LX$, and so $F(r1_Y)=r1_{FY}$. Hence $F$ is $k$-linear by {prf:ref}`prop-linear-functors`(1). The converse is clear.

(2) By {prf:ref}`cor-localisation-of-additive-categories` the category $\mathcal D$ is additive and $L$ is additive. By {prf:ref}`prop-additive-structure-unique` the addition on $\mathcal D$ is determined by the category. So (1) applies.
:::

:::{prf:example} Centres
:label: ex-centres-of-categories

1. Let $M$ be a monoid, regarded as a category with one object. The centre of this category is the centre $\{z\in M:zm=mz\text{ for all }m\in M\}$ of $M$.
1. The centre of the category of sets has only one element. For the set with one element satisfies the condition of {prf:ref}`prop-centre-and-fully-faithful-functors`(2), and it has only one endomorphism.
1. Let $\mathcal C$ be the category of finitely generated abelian groups, and let $W$ be the class of the homomorphisms with a finite kernel and a finite cokernel. The localisation of $\mathcal C$ at $W$ is equivalent to the category of finite-dimensional vector spaces over $\mathbb Q$ by the functor $X\mapsto X\otimes\mathbb Q$. So {prf:ref}`thm-centre-and-localisation` gives the inclusion $\mathbb Z\to\mathbb Q$, which is not surjective. If instead $W$ is the class of the homomorphisms whose kernels and cokernels are of finite order prime to $2$, then it gives the inclusion of $\mathbb Z$ in the ring of rational numbers with denominators that are odd.
1. Let $\mathcal A$ be a $k$-linear abelian category. The category of complexes in $\mathcal A$ is $k$-linear. By {prf:ref}`thm-linear-structures-on-localisations`(2) its homotopy category and its derived category are $k$-linear, because homotopy equivalences and quasi-isomorphisms are closed under direct sums.

:::

% history

The centre of a category appears in work on Hochschild cohomology and on the representation theory of finite groups in a graded form. Krause and Ye report that Buchweitz and Flenner made the first systematic use of the graded centre of a triangulated category, and that Linckelmann studied it for stable and derived categories of blocks of finite groups. The elements of degree $n$ of the graded centre are natural transformations from the identity functor to the $n$-th power of the shift. Krause and Ye study the homomorphisms from the graded centre of a triangulated category to the graded centres of its subcategories and quotients, and they show that the centre of a ring $R$ acts on the category of finitely generated $R$-modules and on its bounded derived category (Sections 1 to 3 of {cite}`KrauseYe2011`).

% formalisation-note

In Mathlib, Joël Riou formalises the centre of a category in the directory `Mathlib/CategoryTheory/Center`, and the linear structure on a localised category in the file `Mathlib/CategoryTheory/Localization/Linear.lean`. The links do not cover {prf:ref}`prop-centre-and-fully-faithful-functors`, {prf:ref}`thm-centre-of-a-module-category`, and the examples.
