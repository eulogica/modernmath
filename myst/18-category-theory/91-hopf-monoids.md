(sec-hopf-monoids)=
# Bimonoids and Hopf monoids

A bimonoid in a braided monoidal category is an object that is a monoid and a comonoid in a compatible way, and a Hopf monoid is a bimonoid with an antipode, which generalises the inverse in a group. In the category of modules over a commutative ring these are the bialgebras and the Hopf algebras.

The morphisms from a comonoid to a monoid form a monoid under convolution, and the antipode is the inverse of the identity morphism for this operation. So a bimonoid has at most one antipode, and the antipode reverses products and coproducts. The modules over a bimonoid form a monoidal category.

This page contains the following statements.

* {prf:ref}`prop-convolution-of-morphisms` introduces the convolution of morphisms from a comonoid to a monoid.
* {prf:ref}`def-bimonoid-object` introduces bimonoids, and {prf:ref}`thm-bimonoids-as-comonoids` describes them as comonoids in the category of monoids.
* {prf:ref}`thm-modules-over-a-bimonoid` constructs the tensor product of modules over a bimonoid.
* {prf:ref}`def-hopf-monoid` introduces Hopf monoids, and {prf:ref}`thm-antipode-of-a-hopf-monoid` contains the properties of the antipode.
* {prf:ref}`ex-hopf-monoids` contains Hopf algebras, exterior algebras, and tensor algebras.

In what follows, $\mathcal C$ is a braided monoidal category with the braiding $c$ and the unit object $I$. We omit the associators and unitors from the formulas, as is allowed by {prf:ref}`cor-omission-of-associators`. The multiplication, the unit, the comultiplication, and the counit of monoids and comonoids are denoted by $\mu$, $\eta$, $\Delta$, and $\epsilon$. Tensor products of monoids and of comonoids are those of {prf:ref}`thm-tensor-product-of-monoid-objects`.

## Convolution and bimonoids

:::{prf:proposition} Convolution
:label: prop-convolution-of-morphisms

Let $C$ be a comonoid and $A$ a monoid in $\mathcal C$. The set $\mathcal C(C,A)$ is a monoid with the *convolution* and the unit

$$
f*g=\mu_A\,(f\otimes g)\,\Delta_C,\qquad\eta_A\,\epsilon_C.
$$

If $u\colon D\to C$ is a homomorphism of comonoids and $v\colon A\to B$ is a homomorphism of monoids, then the map $\mathcal C(C,A)\to\mathcal C(D,B)$ with $f\mapsto vfu$ is a homomorphism of monoids. If $C$ is cocommutative and $A$ is commutative, then $\mathcal C(C,A)$ is commutative.
:::

:::{prf:proof}
We have $(f*g)*h=\mu(\mu\otimes1)(f\otimes g\otimes h)(\Delta\otimes1)\Delta$ and $f*(g*h)=\mu(1\otimes\mu)(f\otimes g\otimes h)(1\otimes\Delta)\Delta$. These are equal by the associative laws for $\mu$ and $\Delta$. The unit laws give $(\eta\epsilon)*f=\mu(\eta\otimes1)f(\epsilon\otimes1)\Delta=f$, and similarly $f*(\eta\epsilon)=f$. Moreover

$$
v(f*g)u=v\mu(f\otimes g)\Delta u=\mu(vfu\otimes vgu)\Delta=(vfu)*(vgu),\qquad v\eta\epsilon u=\eta\epsilon.
$$

In the commutative case the naturality of the braiding gives $f*g=\mu c(f\otimes g)\Delta=\mu(g\otimes f)c\Delta=g*f$.
:::

:::{prf:definition} Bimonoid
:label: def-bimonoid-object

A *bimonoid* in $\mathcal C$ is an object $B$ with the structure $(\mu,\eta)$ of a monoid and the structure $(\Delta,\epsilon)$ of a comonoid such that

$$
\begin{aligned}
\Delta\,\mu&=(\mu\otimes\mu)(1\otimes c_{B,B}\otimes1)(\Delta\otimes\Delta),&\qquad\Delta\,\eta&=\eta\otimes\eta,\\
\epsilon\,\mu&=\epsilon\otimes\epsilon,&\epsilon\,\eta&=1_I.
\end{aligned}
$$

A *homomorphism* of bimonoids is a morphism that is a homomorphism of monoids and of comonoids. The category of bimonoids is denoted by $\mathrm{Bimon}(\mathcal C)$.
:::

:::{prf:theorem} Bimonoids as comonoids of monoids
:label: thm-bimonoids-as-comonoids

1. Let $B$ be an object with a structure of a monoid and a structure of a comonoid. The following conditions are equivalent: $B$ is a bimonoid; $\Delta\colon B\to B\otimes B$ and $\epsilon\colon B\to I$ are homomorphisms of monoids; $\mu\colon B\otimes B\to B$ and $\eta\colon I\to B$ are homomorphisms of comonoids.
1. There are isomorphisms of categories

   $$
   \mathrm{Comon}(\mathrm{Mon}(\mathcal C))\cong\mathrm{Bimon}(\mathcal C)\cong\mathrm{Mon}(\mathrm{Comon}(\mathcal C)).
   $$
1. A bimonoid in $\mathcal C$ is the same thing as a bimonoid in the opposite category $\mathcal C^{\mathrm{op}}$, with the roles of $(\mu,\eta)$ and $(\Delta,\epsilon)$ exchanged and with the braiding of $\mathcal C^{\mathrm{op}}$ of {prf:ref}`prop-reversed-braidings`(2).
1. A braided strong monoidal functor $F\colon\mathcal C\to\mathcal D$ sends a bimonoid $B$ to a bimonoid $F(B)$, with the structures of a monoid and of a comonoid of {prf:ref}`thm-monoidal-functors-preserve-monoids`.

:::

:::{prf:proof}
(1) The multiplication of $B\otimes B$ is $(\mu\otimes\mu)(1\otimes c\otimes1)$, and its unit is $\eta\otimes\eta$. So the equations in the first line of the definition say that $\Delta$ is a homomorphism of monoids, and those in the second line say the same for $\epsilon$. The comultiplication of $B\otimes B$ is $(1\otimes c\otimes1)(\Delta\otimes\Delta)$, and its counit is $\epsilon\otimes\epsilon$. So the equations in the first column say that $\mu$ is a homomorphism of comonoids, and those in the second column say the same for $\eta$.

(2) A comonoid in $\mathrm{Mon}(\mathcal C)$ is a monoid $B$ with homomorphisms $\Delta\colon B\to B\otimes B$ and $\epsilon\colon B\to I$ that satisfy the equations of a comonoid. By (1) this is a bimonoid. The homomorphisms agree, too. The second isomorphism is similar.

(3) The definition of a bimonoid is symmetric under the exchange, by (1).

(4) By {prf:ref}`prop-braided-functors-and-monoids` the functor $F$ gives a strong monoidal functor $\mathrm{Mon}(\mathcal C)\to\mathrm{Mon}(\mathcal D)$. It sends comonoids to comonoids by {prf:ref}`thm-monoidal-functors-preserve-monoids` for the opposite categories. So the assertion follows from (2).
:::

:::{prf:theorem} Tensor products of modules over a bimonoid
:label: thm-modules-over-a-bimonoid

Let $B$ be a bimonoid in $\mathcal C$, and let $\mathrm{Mod}_B(\mathcal C)$ be the category of left $B$-modules in $\mathcal C$. For $B$-modules $(V,a)$ and $(W,b)$ the object $V\otimes W$ is a $B$-module with the action

$$
(a\otimes b)(1_B\otimes c_{B,V}\otimes1_W)(\Delta\otimes1_V\otimes1_W)\colon B\otimes V\otimes W\to V\otimes W,
$$

and $I$ is a $B$-module with the action $\epsilon\colon B\to I$. With this tensor product and this unit object $\mathrm{Mod}_B(\mathcal C)$ is a monoidal category, and the forgetful functor $\mathrm{Mod}_B(\mathcal C)\to\mathcal C$ is strong monoidal with identities as comparison maps.
:::

:::{prf:proof}
Let $F$ be a lax monoidal functor, let $M$ be a monoid, and let $(V,a)$ be an $M$-module. As for monoids in {prf:ref}`thm-monoidal-functors-preserve-monoids`, the object $F(V)$ is a module over the monoid $F(M)$ with the action $F(a)\,\mu^F_{M,V}$, and a monoidal natural transformation $\theta\colon F\Rightarrow G$ satisfies $\theta_V\,F(a)\,\mu^F_{M,V}=G(a)\,\mu^G_{M,V}\,(\theta_M\otimes\theta_V)$. We apply this to the strong monoidal functor $\otimes\colon\mathcal C\times\mathcal C\to\mathcal C$ of {prf:ref}`thm-tensor-product-is-monoidal`. So $V\otimes W$ is a module over the monoid $B\otimes B$ with the action $(a\otimes b)(1\otimes c_{B,V}\otimes1)$. The restriction along the homomorphism of monoids $\Delta$ is the stated action, by {prf:ref}`prop-restriction-of-scalars-monoid-objects`. The action on $I$ is the restriction of the action of $I$ on itself along $\epsilon$. The tensor product of two homomorphisms of modules is a homomorphism.

It remains to show that the structural isomorphisms of $\mathcal C$ are homomorphisms of $B$-modules. Since the associator is a monoidal natural transformation by {prf:ref}`thm-tensor-product-is-monoidal`, it is compatible with the actions of $(B\otimes B)\otimes B$ and $B\otimes(B\otimes B)$ and with the associator between these monoids. The actions of $B$ on $(U\otimes V)\otimes W$ and on $U\otimes(V\otimes W)$ are the restrictions along $(\Delta\otimes1)\Delta$ and $(1\otimes\Delta)\Delta$, which correspond to each other under the associator. So the associator is a homomorphism. In the same way the unitors are homomorphisms, because $(\epsilon\otimes1)\Delta=1=(1\otimes\epsilon)\Delta$.
:::

## Antipodes

:::{prf:definition} Hopf monoid
:label: def-hopf-monoid

A *Hopf monoid* in $\mathcal C$ is a bimonoid $H$ with a morphism $S\colon H\to H$, the *antipode*, such that

$$
\mu\,(S\otimes1_H)\,\Delta=\eta\,\epsilon=\mu\,(1_H\otimes S)\,\Delta.
$$

This means that $S$ is an inverse of $1_H$ in the monoid $\mathcal C(H,H)$ with the convolution. A *homomorphism* of Hopf monoids is a homomorphism of bimonoids.
:::

:::{prf:theorem} Properties of the antipode
:label: thm-antipode-of-a-hopf-monoid

Let $H$ be a Hopf monoid in $\mathcal C$ with the antipode $S$.

1. The antipode is the only morphism $S$ with the property in the definition, and it is determined by either one of the two equations. If $f\colon H\to K$ is a homomorphism of bimonoids and $K$ is a Hopf monoid with the antipode $S_K$, then $S_Kf=fS$.
1. We have $S\eta=\eta$ and $\epsilon S=\epsilon$.
1. We have $S\mu=\mu\,c_{H,H}\,(S\otimes S)$ and $\Delta S=(S\otimes S)\,c_{H,H}\,\Delta$.
1. If $H$ is commutative or cocommutative, then $S^2=1_H$.
1. A braided strong monoidal functor $F$ sends $H$ to a Hopf monoid $F(H)$ with the antipode $F(S)$.

:::

:::{prf:proof}
We use that a left inverse and a right inverse of an element of a monoid are equal.

(1) The first statement is a case of this fact. By {prf:ref}`prop-convolution-of-morphisms` composition with $f$ on either side is a homomorphism of monoids to $\mathcal C(H,K)$. So $(S_Kf)*f=(S_K*1)f=\eta\epsilon f=\eta\epsilon$ and $f*(fS)=f(1*S)=f\eta\epsilon=\eta\epsilon$. Hence $S_Kf$ is a left inverse and $fS$ a right inverse of $f$.

(2) The morphism $\eta\colon I\to H$ is a homomorphism of comonoids, and $\eta$ is the unit of the monoid $\mathcal C(I,H)$. So $S\eta=(S\eta)*\eta=(S*1)\eta=\eta\epsilon\eta=\eta$. The other equation is the first one for $H$ as a Hopf monoid in $\mathcal C^{\mathrm{op}}$.

(3) We show that $S\mu$ is a left inverse and that $\nu=\mu\,c_{H,H}(S\otimes S)$ is a right inverse of $\mu$ in the monoid $\mathcal C(H\otimes H,H)$. Since $\mu$ is a homomorphism of comonoids, $(S\mu)*\mu=(S*1)\mu=\eta\epsilon\mu$, and this is the unit of the monoid. For the other product, let $m\colon H\otimes H\otimes H\to H$ be the product of three factors. The comultiplication of $H\otimes H$ is $(1\otimes c_{H,H}\otimes1)(\Delta\otimes\Delta)$. By the naturality of the braiding and by $c_{H,H\otimes H}=(1\otimes c_{H,H})(c_{H,H}\otimes1)$ we get

$$
\begin{aligned}
\mu*\nu&=m\,\bigl(1_H\otimes(\mu\otimes1_H)\,c_{H,H\otimes H}\bigr)\,\bigl(1_H\otimes S\otimes(1_H\otimes S)\Delta\bigr)\,(\Delta\otimes1_H)\\
&=m\,(1_H\otimes c_{H,H})\,\bigl(1_H\otimes S\otimes\mu(1_H\otimes S)\Delta\bigr)\,(\Delta\otimes1_H).
\end{aligned}
$$

Here $\mu(1\otimes S)\Delta=\eta\epsilon$, and $c_{H,H}(S\otimes\eta\epsilon)=(\eta\otimes S)(1_H\otimes\epsilon)$ by the naturality of the braiding and by $c_{H,I}=1_H$. So the right side is $\mu(1\otimes S)\Delta\otimes\epsilon=\eta\epsilon\otimes\epsilon$, which is the unit $\eta\,\epsilon\mu$. This proves the first equation, and the second one is the first one for $\mathcal C^{\mathrm{op}}$.

(4) Let $H$ be commutative. Then $S\mu=\mu\,c_{H,H}(S\otimes S)=\mu(S\otimes S)$ by (3). Therefore

$$
S*S^2=\mu(S\otimes S)(1\otimes S)\Delta=S\mu(1\otimes S)\Delta=S\eta\epsilon=\eta\epsilon.
$$

So $S^2$ and $1_H$ are right inverses of $S$. Since $S$ has the left inverse $1_H$, they are equal. The cocommutative case is the commutative case for $\mathcal C^{\mathrm{op}}$.

(5) By {prf:ref}`thm-bimonoids-as-comonoids`(4) $F(H)$ is a bimonoid. Its multiplication is $F(\mu)\mu^F$, and its comultiplication is $(\mu^F)^{-1}F(\Delta)$. So the equations for $F(S)$ are the images of the equations for $S$ under $F$.
:::

:::{prf:example} Hopf algebras
:label: ex-hopf-monoids

Let $k$ be a commutative ring.

1. In the category of $k$-modules with the usual symmetry the bimonoids and the Hopf monoids are the $k$-bialgebras and the Hopf algebras over $k$ of {prf:ref}`def-bialgebra` and {prf:ref}`def-hopf-algebra`. The convolution is that of {prf:ref}`def-coalgebra-convolution`.
1. Let $V$ be a $k$-module, and let $\mathcal C$ be the category of $\mathbb N$-graded $k$-modules with the braiding of {prf:ref}`prop-braiding-of-graded-objects` for the sign rule $\chi(a,b)=(-1)^{ab}$. The exterior algebra of $V$, with $V$ in degree $1$, is a Hopf monoid in $\mathcal C$ with $\Delta(v)=v\otimes1+1\otimes v$, $\epsilon(v)=0$, and $S(v)=-v$ for $v\in V$. The homomorphism $\Delta$ exists, because with the sign rule

   $$
   (v\otimes1+1\otimes v)^2=v^2\otimes1+v\otimes v-v\otimes v+1\otimes v^2=0 .
   $$

   Without the sign the square is $2\,v\otimes v$, and the same formulas do not define a bialgebra if $2v\otimes v\neq0$.
1. The tensor algebra of $V$ is a Hopf monoid with the same formulas for the values on $V$, both for the braiding with the sign rule and for the usual symmetry.

:::

% history

Majid's introduction develops the theory of Hopf algebras in braided categories by diagrams and attributes to work of the same author the tensor product of algebras in a braided category, the definition of Hopf algebras in it, and the monoidal category of modules (Section 2 of {cite}`Majid1994`). The introduction describes these Hopf algebras as a generalisation of graded Hopf algebras with signs, and it mentions that a proof by diagrams gives a dual proof when the diagrams are turned upside down (Introduction of {cite}`Majid1994`). The convolution of morphisms from a comonoid to a monoid is used by López Franco and Vasilakopoulou to enrich the category of monoids in the category of comonoids (Section 2.5 of {cite}`LopezFrancoVasilakopoulou2020`).

% formalisation-note

In Mathlib, bimonoids and Hopf monoids are in `Mathlib/CategoryTheory/Monoidal/Bimon_.lean` and `Mathlib/CategoryTheory/Monoidal/Hopf_.lean`, and the convolution is in `Mathlib/CategoryTheory/Monoidal/Conv.lean`, all by Kim Morrison. Of {prf:ref}`prop-convolution-of-morphisms` the links cover only the monoid with the convolution, and of {prf:ref}`thm-bimonoids-as-comonoids` they cover the relation between comonoids in monoids and monoids in comonoids. They do not cover {prf:ref}`thm-modules-over-a-bimonoid`, {prf:ref}`ex-hopf-monoids`, and, in {prf:ref}`thm-antipode-of-a-hopf-monoid`, the uniqueness in (1), the cocommutative case of (4), and the part (5).
