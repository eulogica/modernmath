(sec-monoids-in-monoidal-categories)=
# Monoids in monoidal categories

A monoid in a monoidal category is an object with a multiplication and a unit that satisfy the associative law and the unit laws. Monoids, rings, algebras over a commutative ring, and monads are monoids in suitable monoidal categories. The dual notion of a comonoid contains coalgebras and comonads.

The definition uses only the tensor product, so it is preserved by monoidal functors, and even by lax monoidal functors. This explains many constructions with algebraic structures. For example, the forgetful functor from abelian groups to sets sends the tensor product to a different one, but it is lax monoidal, and therefore it sends a ring to its multiplicative monoid.

This page contains the following statements.

* {prf:ref}`def-monoid-object` introduces monoids, and {prf:ref}`prop-monoid-objects-basic` contains the first properties of their category.
* {prf:ref}`def-comonoid-object` introduces comonoids.
* {prf:ref}`thm-monoidal-functors-preserve-monoids` shows that lax monoidal functors preserve monoids, and {prf:ref}`prop-monoids-as-monoidal-functors` describes monoids as lax monoidal functors.
* {prf:ref}`thm-limits-of-monoid-objects` constructs limits of monoids, and {prf:ref}`prop-monoids-in-functor-categories` describes monoids in functor categories.
* {prf:ref}`ex-monoid-objects` contains monoids of sets, algebras, monads, and strict monoidal categories.

In what follows, $\mathcal C$ and $\mathcal D$ are monoidal categories with the structural isomorphisms $\alpha$, $\lambda$, and $\rho$ and with the unit object $I$.

## Monoids and comonoids

:::{prf:definition} Monoid in a monoidal category
:label: def-monoid-object

A *monoid* in $\mathcal C$ is an object $A$ with morphisms $\mu\colon A\otimes A\to A$, the *multiplication*, and $\eta\colon I\to A$, the *unit*, such that

$$
\mu\,(\mu\otimes1_A)=\mu\,(1_A\otimes\mu)\,\alpha_{A,A,A},\qquad\mu\,(\eta\otimes1_A)=\lambda_A,\qquad\mu\,(1_A\otimes\eta)=\rho_A.
$$

A *homomorphism* from $(A,\mu_A,\eta_A)$ to $(B,\mu_B,\eta_B)$ is a morphism $f\colon A\to B$ with $f\mu_A=\mu_B(f\otimes f)$ and $f\eta_A=\eta_B$. The monoids in $\mathcal C$ form a category $\mathrm{Mon}(\mathcal C)$ with a forgetful functor $U\colon\mathrm{Mon}(\mathcal C)\to\mathcal C$.
:::

:::{prf:proposition} Basic properties of monoids
:label: prop-monoid-objects-basic

1. The forgetful functor $U\colon\mathrm{Mon}(\mathcal C)\to\mathcal C$ is faithful and conservative.
1. If $(A,\mu,\eta)$ is a monoid and $f\colon A\to B$ is an isomorphism of $\mathcal C$, then $B$ is a monoid with the multiplication $f\mu(f^{-1}\otimes f^{-1})$ and the unit $f\eta$, and $f$ is an isomorphism of monoids.
1. The unit object with the multiplication $\lambda_I=\rho_I\colon I\otimes I\to I$ and the unit $1_I$ is a monoid. It is an initial object of $\mathrm{Mon}(\mathcal C)$, and the unique homomorphism from it to $A$ is $\eta_A$.
1. A monoid in the reversed monoidal category $\mathcal C^{\mathrm{rev}}$ is the same thing as a monoid in $\mathcal C$, with the same multiplication and unit, and $\mathrm{Mon}(\mathcal C^{\mathrm{rev}})=\mathrm{Mon}(\mathcal C)$.

:::

:::{prf:proof}
(1) A homomorphism is a morphism of $\mathcal C$, so $U$ is faithful. If $f$ is a homomorphism with an inverse $g$ in $\mathcal C$, then $g\mu_B=g\mu_B(f\otimes f)(g\otimes g)=gf\mu_A(g\otimes g)=\mu_A(g\otimes g)$ and $g\eta_B=gf\eta_A=\eta_A$.

(2) The equations for $A$ imply those for $B$ by the naturality of $\alpha$, $\lambda$, and $\rho$. By definition $f$ is a homomorphism, so it is an isomorphism of monoids by (1). A homomorphism satisfies $\mu_B(f\otimes f)=f\mu$ and $\eta_B=f\eta$, so this is the only structure of a monoid on $B$ for which $f$ is a homomorphism.

(3) We have $\lambda_I=\rho_I$ by {prf:ref}`thm-bicategory-unit-coherence`, applied to the bicategory with one object of {prf:ref}`prop-bicategories-and-monoidal-categories`. The unit laws for $I$ are therefore clear. The associative law is the triangle identity for $I$ and $I$, because $\rho_I\otimes1_I=\lambda_I\otimes1_I$ and $1_I\otimes\lambda_I$ are the morphisms in it. Let $(A,\mu,\eta)$ be a monoid. A homomorphism $f\colon I\to A$ satisfies $f=f1_I=\eta$. Conversely, $\mu(\eta\otimes\eta)=\mu(\eta\otimes1_A)(1_I\otimes\eta)=\lambda_A(1_I\otimes\eta)=\eta\lambda_I$, so $\eta$ is a homomorphism.

(4) We have $A\otimes^{\mathrm{rev}}A=A\otimes A$. The associative law in $\mathcal C^{\mathrm{rev}}$ is $\mu(1\otimes\mu)=\mu(\mu\otimes1)\alpha^{-1}$, and the two unit laws are exchanged.
:::

:::{prf:definition} Comonoid
:label: def-comonoid-object

A *comonoid* in $\mathcal C$ is a monoid in the opposite monoidal category $\mathcal C^{\mathrm{op}}$. So it is an object $C$ with morphisms $\Delta\colon C\to C\otimes C$, the *comultiplication*, and $\epsilon\colon C\to I$, the *counit*, such that

$$
\alpha_{C,C,C}\,(\Delta\otimes1_C)\,\Delta=(1_C\otimes\Delta)\,\Delta,\qquad\lambda_C\,(\epsilon\otimes1_C)\,\Delta=1_C=\rho_C\,(1_C\otimes\epsilon)\,\Delta.
$$

A *homomorphism* of comonoids $C\to D$ is a morphism $f\colon C\to D$ with $\Delta_Df=(f\otimes f)\Delta_C$ and $\epsilon_Df=\epsilon_C$. The category of comonoids is $\mathrm{Comon}(\mathcal C)=\mathrm{Mon}(\mathcal C^{\mathrm{op}})^{\mathrm{op}}$.
:::

All statements on this page have dual statements for comonoids. For example, the unit object is a terminal comonoid, and an oplax monoidal functor sends comonoids to comonoids.

## Monoidal functors

:::{prf:theorem} Lax monoidal functors preserve monoids
:label: thm-monoidal-functors-preserve-monoids

Let $F\colon\mathcal C\to\mathcal D$ be a lax monoidal functor.

1. If $(A,\mu,\eta)$ is a monoid in $\mathcal C$, then $FA$ is a monoid in $\mathcal D$ with the multiplication $F(\mu)\,\mu^F_{A,A}\colon FA\otimes FA\to F(A\otimes A)\to FA$ and the unit $F(\eta)\,e^F\colon I\to F(I)\to FA$. If $f$ is a homomorphism of monoids, then so is $F(f)$. This defines a functor $\mathrm{Mon}(F)\colon\mathrm{Mon}(\mathcal C)\to\mathrm{Mon}(\mathcal D)$.
1. If $\theta\colon F\Rightarrow G$ is a monoidal natural transformation, then $\theta_A\colon FA\to GA$ is a homomorphism for every monoid $A$ in $\mathcal C$. The assignments $F\mapsto\mathrm{Mon}(F)$ and $\theta\mapsto\mathrm{Mon}(\theta)$ are compatible with identities and with all compositions.
1. If $F$ is faithful, then so is $\mathrm{Mon}(F)$. If $F$ is strong monoidal and fully faithful, then $\mathrm{Mon}(F)$ is fully faithful, and a monoid in $\mathcal D$ is isomorphic to one in the image of $\mathrm{Mon}(F)$ if and only if its underlying object is isomorphic to an object in the image of $F$.
1. If $F$ is strong monoidal and has a right adjoint $G$, then $\mathrm{Mon}(G)$ is a right adjoint of $\mathrm{Mon}(F)$, where $G$ has the structure of {prf:ref}`thm-monoidal-adjunctions`(2). If $F$ is an equivalence of categories, then so is $\mathrm{Mon}(F)$.

:::

:::{prf:proof}
(1) By the naturality of $\mu^F$ we have

$$
\begin{aligned}
F(\mu)\,\mu^F\,(F(\mu)\,\mu^F\otimes1)&=F(\mu(\mu\otimes1))\,\mu^F\,(\mu^F\otimes1)\\
&=F(\mu(1\otimes\mu))\,F(\alpha)\,\mu^F\,(\mu^F\otimes1)\\
&=F(\mu(1\otimes\mu))\,\mu^F\,(1\otimes\mu^F)\,\alpha\\
&=F(\mu)\,\mu^F\,(1\otimes F(\mu)\,\mu^F)\,\alpha,
\end{aligned}
$$

and

$$
\begin{aligned}
F(\mu)\,\mu^F_{A,A}\,(F(\eta)e^F\otimes1)&=F(\mu(\eta\otimes1))\,\mu^F_{I,A}\,(e^F\otimes1)\\
&=F(\lambda_A)\,\mu^F_{I,A}\,(e^F\otimes1)=\lambda_{FA}.
\end{aligned}
$$

The other unit law is similar. For a homomorphism $f\colon A\to B$ we have $F(\mu_B)\mu^F(F(f)\otimes F(f))=F(\mu_B(f\otimes f))\mu^F=F(f)F(\mu_A)\mu^F$ and $F(f)F(\eta_A)e^F=F(\eta_B)e^F$.

(2) We have $\theta_AF(\mu)\mu^F=G(\mu)\theta_{A\otimes A}\mu^F=G(\mu)\mu^G(\theta_A\otimes\theta_A)$ and $\theta_AF(\eta)e^F=G(\eta)\theta_Ie^F=G(\eta)e^G$. For a composite $GF$ the multiplication of the monoid $GFA$ is $GF(\mu)\,G(\mu^F)\,\mu^G$ in both ways, and the unit is $GF(\eta)\,G(e^F)\,e^G$. The other statements are clear.

(3) The first statement is clear. Let $F$ be strong monoidal and fully faithful, let $A$ and $B$ be monoids in $\mathcal C$, and let $F(f)\colon FA\to FB$ be a homomorphism. Then $F(f\mu_A)\mu^F=F(\mu_B(f\otimes f))\mu^F$ and $F(f\eta_A)e^F=F(\eta_B)e^F$. The morphisms $\mu^F$ and $e^F$ are isomorphisms and $F$ is faithful, so $f$ is a homomorphism. Let $M$ be a monoid in $\mathcal D$ with $M\cong FA$ in $\mathcal D$. By {prf:ref}`prop-monoid-objects-basic`(2) we may assume $M=FA$. There are unique morphisms $\mu$ and $\eta$ in $\mathcal C$ with $F(\mu)\mu^F=\mu_M$ and $F(\eta)e^F=\eta_M$. The computation in (1) shows that the images of the two sides of every law for $(A,\mu,\eta)$ agree after composition with isomorphisms, so the laws hold.

(4) The unit and the counit are monoidal by {prf:ref}`thm-monoidal-adjunctions`. So by (2) they give natural transformations $1\Rightarrow\mathrm{Mon}(G)\mathrm{Mon}(F)$ and $\mathrm{Mon}(F)\mathrm{Mon}(G)\Rightarrow1$ with the same components. They satisfy the triangle identities, because $U$ is faithful. If $F$ is an equivalence, then these components are isomorphisms.
:::

:::{prf:proposition} Monoids as monoidal functors
:label: prop-monoids-as-monoidal-functors

Let $\mathbf1$ be the monoidal category with one object $*$ and one morphism. The functor that sends a lax monoidal functor $F\colon\mathbf1\to\mathcal C$ to the monoid $F(*)$ with the multiplication $\mu^F_{*,*}$ and the unit $e^F$ is an isomorphism from the category of lax monoidal functors $\mathbf1\to\mathcal C$ and monoidal natural transformations to $\mathrm{Mon}(\mathcal C)$.
:::

:::{prf:proof}
A functor $\mathbf1\to\mathcal C$ is an object of $\mathcal C$. All structural isomorphisms of $\mathbf1$ are identities, so the axioms of a lax monoidal functor for $\mu^F_{*,*}$ and $e^F$ are the laws of a monoid, and the equations for a monoidal natural transformation are those for a homomorphism.
:::

## Limits and functor categories

:::{prf:theorem} Limits of monoids
:label: thm-limits-of-monoid-objects

The forgetful functor $U\colon\mathrm{Mon}(\mathcal C)\to\mathcal C$ creates all limits. In detail, let $K\colon\mathcal J\to\mathrm{Mon}(\mathcal C)$ be a functor and let $(\pi_j\colon L\to UK(j))_j$ be a limit cone. Then $L$ has a structure of a monoid for which all $\pi_j$ are homomorphisms, and with this structure $(\pi_j)_j$ is a limit cone over $K$.
:::

:::{prf:proof}
Let $A_j=K(j)$. The morphisms $\mu_{A_j}(\pi_j\otimes\pi_j)\colon L\otimes L\to A_j$ and $\eta_{A_j}\colon I\to A_j$ form cones over $UK$, because the morphisms $K(u)$ are homomorphisms. So there are unique morphisms $\mu\colon L\otimes L\to L$ and $\eta\colon I\to L$ with $\pi_j\mu=\mu_{A_j}(\pi_j\otimes\pi_j)$ and $\pi_j\eta=\eta_{A_j}$ for all $j$. The laws of a monoid hold for $L$ after composition with every $\pi_j$, by the laws for $A_j$ and the naturality of $\alpha$, $\lambda$, and $\rho$, and hence they hold.

Let $(f_j\colon B\to A_j)_j$ be a cone over $K$, and let $f\colon B\to L$ be the unique morphism of $\mathcal C$ with $\pi_jf=f_j$. Then $\pi_jf\mu_B=\mu_{A_j}(f_j\otimes f_j)=\pi_j\mu(f\otimes f)$ and $\pi_jf\eta_B=\eta_{A_j}=\pi_j\eta$ for all $j$, so $f$ is a homomorphism.

Finally, let a cone over $K$ be given whose image under $U$ is a limit cone. By the uniqueness of $\mu$ and $\eta$ it is the cone constructed above, and so it is a limit cone.
:::

:::{prf:proposition} Monoids in functor categories
:label: prop-monoids-in-functor-categories

Let $\mathcal J$ be a category. A monoid in the monoidal category $\mathcal C^{\mathcal J}$ of {prf:ref}`prop-constructions-of-monoidal-categories` is the same thing as a functor $\mathcal J\to\mathrm{Mon}(\mathcal C)$. This gives isomorphisms of categories

$$
\mathrm{Mon}(\mathcal C^{\mathcal J})\cong\mathrm{Mon}(\mathcal C)^{\mathcal J},\qquad\mathrm{Comon}(\mathcal C^{\mathcal J})\cong\mathrm{Comon}(\mathcal C)^{\mathcal J}.
$$

:::

:::{prf:proof}
Let $A\colon\mathcal J\to\mathcal C$ be a functor. Natural transformations $\mu\colon A\otimes A\Rightarrow A$ and $\eta\colon\Delta I\Rightarrow A$ satisfy the laws of a monoid if and only if $\mu_j$ and $\eta_j$ satisfy them for every $j$. Families $(\mu_j)_j$ and $(\eta_j)_j$ are natural if and only if $A(u)\mu_j=\mu_k(A(u)\otimes A(u))$ and $A(u)\eta_j=\eta_k$ for all $u\colon j\to k$, that is, if every $A(u)$ is a homomorphism. A natural transformation is a homomorphism of monoids if and only if all its components are. The statement for comonoids follows by passing to the opposite categories.
:::

:::{prf:example} Examples of monoids and comonoids
:label: ex-monoid-objects

1. The monoids in $\mathbf{Set}$ with the Cartesian product are the monoids of algebra, and the homomorphisms are the usual ones.
1. Let $R$ be a commutative ring. The monoids in the category of $R$-modules with the tensor product are the associative unital $R$-algebras: a linear map $\mu\colon A\otimes_RA\to A$ is a bilinear multiplication, and a linear map $\eta\colon R\to A$ is the element $\eta(1)$. For $R=\mathbb Z$ they are the rings. The comonoids are the coalgebras over $R$.
1. Consider the category of endofunctors of a category $\mathcal A$ with the composition as tensor product. Its monoids are the monads on $\mathcal A$, and its comonoids are the comonads.
1. A monoid in the category of small categories with the Cartesian product is a small strict monoidal category.
1. The forgetful functor from $R$-modules to sets is lax monoidal, by {prf:ref}`ex-monoidal-adjunctions`(3). By {prf:ref}`thm-monoidal-functors-preserve-monoids` it sends an $R$-algebra to its multiplicative monoid, and the resulting functor from $R$-algebras to monoids is a right adjoint of the functor that sends a monoid $M$ to the monoid algebra $R[M]$.

:::

% history

Johnson and Yau define monoids in a monoidal category and explain the two categories that a monoid of sets gives, one with a single object and one with only identity morphisms (Definition 1.2.11 and Example 1.2.12 of {cite}`JohnsonYau2020`). Janelidze and Kelly describe $\mathrm{Mon}$ as the $2$-functor represented by the monoidal category with one morphism, and they derive from this that it preserves adjunctions (Section 1 of {cite}`JanelidzeKelly2001`). The proof of {prf:ref}`thm-monoidal-functors-preserve-monoids`(4) is a direct form of this argument. López Franco and Vasilakopoulou study enrichments of the category of monoids in the category of comonoids, and they name Sweedler as the origin of the construction for algebras and coalgebras (Section 2.5 of {cite}`LopezFrancoVasilakopoulou2020`).

% formalisation-note

In Mathlib, monoids and comonoids in monoidal categories are by Kim Morrison in the files `Mon.lean` and `Comon_.lean` of the folder `Mathlib/CategoryTheory/Monoidal` and in its subfolder `Internal`, with contributions by Bhavik Mehta and others. The links do not cover the statement on comonads in the part (3) of {prf:ref}`ex-monoid-objects` and its parts (4) and (5). The statements that the forgetful functor reflects isomorphisms, in {prf:ref}`prop-monoid-objects-basic`, and that it creates limits, in {prf:ref}`thm-limits-of-monoid-objects`, are instances without names in Mathlib.
