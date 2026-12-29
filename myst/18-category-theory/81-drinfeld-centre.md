(sec-drinfeld-centre)=
# The Drinfeld centre

The Drinfeld centre of a monoidal category is the braided monoidal category of its objects together with a rule for exchanging them with every other object. It is the analogue of the centre of a monoid, and for the monoidal category of modules over a finite-dimensional Hopf algebra it corresponds to Drinfeld's quantum double.

An element of a monoid either is or is not in the centre. In a monoidal category the exchange of factors is a family of isomorphisms, which has to be chosen, and one object can have several choices. A braiding on the monoidal category chooses them for all objects at once.

This page contains the following statements.

* {prf:ref}`def-half-braiding` introduces half-braidings and the centre.
* {prf:ref}`thm-drinfeld-centre` shows that the centre is a braided monoidal category.
* {prf:ref}`prop-braidings-and-the-centre` describes the braidings on a monoidal category as sections of its centre.
* {prf:ref}`ex-drinfeld-centre` contains the centres of a monoid, of the category of sets, and of the category of graded vector spaces.

In what follows, $\mathcal C$ is a monoidal category with the associator $\alpha$ and the unit object $I$. In proofs we omit the associators and unitors, as in {prf:ref}`cor-omission-of-associators`.

:::{prf:definition} Half-braidings and the centre
:label: def-half-braiding

A *half-braiding* on an object $X$ of $\mathcal C$ is a family of isomorphisms $\beta_U\colon X\otimes U\to U\otimes X$, natural in the object $U$ of $\mathcal C$, such that

$$
\alpha_{U,V,X}\,\beta_{U\otimes V}\,\alpha_{X,U,V}=(1_U\otimes\beta_V)\,\alpha_{U,X,V}\,(\beta_U\otimes1_V)
$$

for all objects $U$ and $V$. The *Drinfeld centre* $\mathcal Z(\mathcal C)$ is the category whose objects are the pairs $(X,\beta)$ of an object $X$ and a half-braiding $\beta$ on $X$. A morphism $(X,\beta)\to(Y,\gamma)$ is a morphism $f\colon X\to Y$ of $\mathcal C$ with

$$
(1_U\otimes f)\,\beta_U=\gamma_U\,(f\otimes1_U)
$$

for all objects $U$.
:::

As in {prf:ref}`prop-braiding-equations`(1), a half-braiding satisfies $\lambda_X\,\beta_I=\rho_X$, because $\beta_I$ is invertible.

:::{prf:theorem} The centre is braided
:label: thm-drinfeld-centre

The centre $\mathcal Z(\mathcal C)$ is a braided monoidal category with the following structure.

1. The tensor product of $(X,\beta)$ and $(Y,\gamma)$ is $X\otimes Y$ with the half-braiding

   $$
   \begin{gathered}
   (\beta\otimes\gamma)_U\colon(X\otimes Y)\otimes U\to U\otimes(X\otimes Y),\\
   (\beta\otimes\gamma)_U=\alpha_{U,X,Y}\,(\beta_U\otimes1_Y)\,\alpha^{-1}_{X,U,Y}\,(1_X\otimes\gamma_U)\,\alpha_{X,Y,U}.
   \end{gathered}
   $$

   The unit object is $I$ with the half-braiding $\rho_U^{-1}\lambda_U\colon I\otimes U\to U\otimes I$, and the structural isomorphisms are those of $\mathcal C$.
1. The braiding is $\beta_Y\colon(X,\beta)\otimes(Y,\gamma)\to(Y,\gamma)\otimes(X,\beta)$.

The forgetful functor $\mathcal Z(\mathcal C)\to\mathcal C$ is faithful, conservative, and strong monoidal with identities as comparison maps.
:::

:::{prf:proof}
We omit the associators and unitors. Let $f\colon(X,\beta)\to(Y,\gamma)$ be a morphism of the centre with an inverse $g$ in $\mathcal C$. By composing $(1\otimes f)\beta_U=\gamma_U(f\otimes1)$ with $1\otimes g$ and $g\otimes1$ we see that $g$ is a morphism of the centre. So the forgetful functor is conservative, and it is clearly faithful.

(1) The family $(\beta\otimes\gamma)_U=(\beta_U\otimes1_Y)(1_X\otimes\gamma_U)$ consists of natural isomorphisms, and

$$
\begin{aligned}
(\beta\otimes\gamma)_{U\otimes V}&=(1_U\otimes\beta_V\otimes1_Y)(\beta_U\otimes1_{V\otimes Y})(1_{X\otimes U}\otimes\gamma_V)(1_X\otimes\gamma_U\otimes1_V)\\
&=(1_U\otimes\beta_V\otimes1_Y)(1_{U\otimes X}\otimes\gamma_V)(\beta_U\otimes1_{Y\otimes V})(1_X\otimes\gamma_U\otimes1_V)\\
&=(1_U\otimes(\beta\otimes\gamma)_V)\,((\beta\otimes\gamma)_U\otimes1_V).
\end{aligned}
$$

So it is a half-braiding. If $f$ and $g$ are morphisms of the centre, then so is $f\otimes g$. The half-braidings of $(X\otimes Y)\otimes Z$ and $X\otimes(Y\otimes Z)$ are equal without the associators, and the half-braiding of $I$ is the identity without the unitors. So the structural isomorphisms are morphisms of the centre. The axioms hold because they hold in $\mathcal C$.

(2) We first show that $\beta_Y\colon X\otimes Y\to Y\otimes X$ is a morphism of the centre. By the naturality of $\beta$ with respect to $\gamma_U\colon Y\otimes U\to U\otimes Y$ we have

$$
\begin{aligned}
(1_U\otimes\beta_Y)\,(\beta\otimes\gamma)_U&=(1_U\otimes\beta_Y)(\beta_U\otimes1_Y)(1_X\otimes\gamma_U)\\
&=\beta_{U\otimes Y}\,(1_X\otimes\gamma_U)=(\gamma_U\otimes1_X)\,\beta_{Y\otimes U}\\
&=(\gamma_U\otimes1_X)(1_Y\otimes\beta_U)(\beta_Y\otimes1_U)\\
&=(\gamma\otimes\beta)_U\,(\beta_Y\otimes1_U).
\end{aligned}
$$

It is an isomorphism of $\mathcal C$, and hence one of the centre. It is natural in $(Y,\gamma)$ because $\beta$ is natural, and in $(X,\beta)$ by the definition of the morphisms of the centre. The first hexagon identity is the equation of {prf:ref}`def-half-braiding` for $\beta$, and the second one is the definition of $\beta\otimes\gamma$.
:::

:::{prf:proposition} Braidings and the centre
:label: prop-braidings-and-the-centre

Let $c$ be a braiding on $\mathcal C$. Then $X\mapsto(X,c_{X,-})$, with the identity on morphisms, is a fully faithful braided monoidal functor $\mathcal C\to\mathcal Z(\mathcal C)$ with identities as comparison maps. This gives a bijection between the braidings on $\mathcal C$ and the functors $S\colon\mathcal C\to\mathcal Z(\mathcal C)$ that are strong monoidal with identities as comparison maps and whose composite with the forgetful functor is the identity.
:::

:::{prf:proof}
By the naturality of $c$ and the first hexagon identity, $c_{X,-}$ is a half-braiding on $X$. Every morphism $f\colon X\to Y$ is a morphism $(X,c_{X,-})\to(Y,c_{Y,-})$ by the naturality of $c$ in the first variable, so the functor is well defined and fully faithful. By the second hexagon identity the half-braiding $c_{X\otimes Y,-}$ is the tensor product of $c_{X,-}$ and $c_{Y,-}$, and $c_{I,U}=\rho_U^{-1}\lambda_U$ by {prf:ref}`prop-braiding-equations`(1). So the identities are comparison maps, and the functor is braided because the braiding of the images of $X$ and $Y$ is $c_{X,Y}$.

Conversely, let $S(X)=(X,\beta^X)$ be a functor with the given properties, and let $c_{X,Y}=\beta^X_Y$. It is natural in $Y$, and it is natural in $X$ because $S$ is a functor. The first hexagon identity is the equation for $\beta^X$, and the second one says that $\beta^{X\otimes Y}$ is the tensor product of $\beta^X$ and $\beta^Y$. The two constructions are inverse to each other.
:::

:::{prf:example} Centres of monoids, sets, and graded vector spaces
:label: ex-drinfeld-centre

1. Let $M$ be a monoid, regarded as a monoidal category with only identity morphisms as in {prf:ref}`ex-monoidal-adjunctions`(1). A half-braiding on $x\in M$ exists if and only if $xy=yx$ for all $y$, and then it is unique. So $\mathcal Z(M)$ is the centre of $M$.
1. For the category $\mathbf{Set}$ with the Cartesian product the forgetful functor $\mathcal Z(\mathbf{Set})\to\mathbf{Set}$ is an isomorphism of categories. Let $\beta$ be a half-braiding on $X$ and let $u\in U$ be an element, regarded as a map $\{*\}\to U$. By naturality $\beta_U(x,u)=(u,\beta'(x))$, where $\beta'\colon X\to X$ is the map $\beta_{\{*\}}$ without the unitors, and $\beta'=1_X$. So the half-braiding is $(x,u)\mapsto(u,x)$.
1. Let $k$ be a field, let $G$ be a group, and let $\mathcal C$ be the category of $G$-graded vector spaces over $k$ with $(V\otimes W)_g=\bigoplus_{ab=g}V_a\otimes W_b$. For $h\in G$ let $k_h$ be the vector space $k$ in the degree $h$. Every graded vector space is a direct sum of objects of this form, so by naturality a half-braiding $\beta$ on $V$ is determined by the isomorphisms $\beta_{k_h}\colon V\otimes k_h\to k_h\otimes V$, and these can be chosen arbitrarily subject to the equations for $k_h\otimes k_{h'}\cong k_{hh'}$. We write $\beta_{k_h}(v\otimes1)=1\otimes h^{-1}v$. If $v$ has the degree $a$, then $h^{-1}v$ has the degree $h^{-1}ah$, and the equations say that $(h,v)\mapsto hv$ is an action of $G$ on $V$. Hence an object of $\mathcal Z(\mathcal C)$ is a graded vector space $V$ with a linear action of $G$ such that $hV_a=V_{hah^{-1}}$ for all $a,h\in G$. The braiding is $v\otimes w\mapsto w\otimes b^{-1}v$ for $w$ of degree $b$.

:::

% history

Majid introduces the centre as a dual of a monoidal category over another one, and the text attributes the braiding to Drinfeld and mentions that the construction also arose in the work of Joyal and Street on tortile categories (Proposition 1.2 of {cite}`Majid1994`). Müger calls the centre the quantum double and shows that the centre of a semisimple spherical category with simple unit object, with finitely many simple objects, and with nonzero dimension over an algebraically closed field is a modular category (Section 3 and Theorem 1.2 of {cite}`Mueger2003`). The relation with the quantum double of a finite-dimensional Hopf algebra is explained in the text of Majid (Proposition 1.4 of {cite}`Majid1994`). Drinfeld, Gelaki, Nikshych, and Ostrik use the embeddings of a braided fusion category in its centre that are given by the braiding and by the inverse braiding (Section 2.10 of {cite}`DrinfeldGelakiNikshychOstrik2010`).

% formalisation-note

In Mathlib, half-braidings and the Drinfeld centre are in `Mathlib/CategoryTheory/Monoidal/Center.lean` by Kim Morrison. Of {prf:ref}`prop-braidings-and-the-centre` the links cover only the monoidal functor from a braided category to its centre, and they do not cover {prf:ref}`ex-drinfeld-centre`.
