(sec-enriched-categories)=
# Enriched categories

In an enriched category the morphisms between two objects form an object of a given monoidal category instead of a set. For example, the linear maps between two vector spaces form a vector space, and their composition is a linear map on a tensor product.

Many familiar structures are of this kind: $2$-categories are the categories enriched in categories, and simplicial categories are those enriched in simplicial sets. Even a metric space is an enriched category, in which the distance between two points plays the role of the set of morphisms. The page treats the basic notions: enriched functors and natural transformations, the underlying ordinary category, and the change of the monoidal category. It also treats the opposite category, which requires a braiding of the monoidal category.

This page contains the following statements.

* {prf:ref}`def-enriched-category` introduces enriched categories and {prf:ref}`def-enriched-functor` enriched functors.
* {prf:ref}`prop-enriched-categories-classical` identifies the categories enriched in sets, categories, and simplicial sets.
* {prf:ref}`def-enriched-underlying-category` and {prf:ref}`prop-enriched-underlying-category` describe the underlying category.
* {prf:ref}`prop-enriched-hom-functor` describes the functor of the objects of morphisms.
* {prf:ref}`prop-enriched-change-of-base` transports enriched categories along lax monoidal functors.
* {prf:ref}`def-enriched-natural-transformation` introduces enriched natural transformations, and {prf:ref}`thm-enriched-2-category` shows that they are the $2$-morphisms of a $2$-category.
* {prf:ref}`prop-enriched-opposite` constructs the opposite of an enriched category.
* {prf:ref}`def-enrichment-of-a-category` describes enrichments of an ordinary category.
* {prf:ref}`ex-enriched-categories` contains rings, ordered sets, and metric spaces.

In what follows, $\mathcal V$ is a monoidal category with the tensor product $\otimes$, the unit object $I$, the associator $\alpha$, and the unitors $\lambda$ and $\rho$, as in {prf:ref}`def-monoidal-category`. By {prf:ref}`thm-monoidal-coherence` all composites of these isomorphisms with the same formal source and target agree. In particular $\lambda_I=\rho_I$.

## Enriched categories and functors

:::{prf:definition} Enriched category
:label: def-enriched-category

A *$\mathcal V$-category* $\mathcal A$, or *category enriched in $\mathcal V$*, consists of a class of objects, of an object $\mathcal A(x,y)$ of $\mathcal V$ for any two objects $x$ and $y$, called the *hom-object*, and of morphisms of $\mathcal V$

$$
M_{x,y,z}\colon\mathcal A(y,z)\otimes\mathcal A(x,y)\to\mathcal A(x,z),\qquad j_x\colon I\to\mathcal A(x,x)
$$

for all objects $x$, $y$, and $z$, called the *composition* and the *identities*. It is required that

$$
\begin{aligned}
M_{w,x,z}\,(M_{x,y,z}\otimes1)&=M_{w,y,z}\,(1\otimes M_{w,x,y})\,\alpha,\\
M_{x,y,y}\,(j_y\otimes1)&=\lambda,\qquad M_{x,x,y}\,(1\otimes j_x)=\rho.
\end{aligned}
$$

These are equations of morphisms from $(\mathcal A(y,z)\otimes\mathcal A(x,y))\otimes\mathcal A(w,x)$ to $\mathcal A(w,z)$, from $I\otimes\mathcal A(x,y)$ to $\mathcal A(x,y)$, and from $\mathcal A(x,y)\otimes I$ to $\mathcal A(x,y)$. A $\mathcal V$-category is *small* if its objects form a set.
:::

:::{prf:definition} Enriched functor
:label: def-enriched-functor

Let $\mathcal A$ and $\mathcal B$ be $\mathcal V$-categories. A *$\mathcal V$-functor* $T\colon\mathcal A\to\mathcal B$ consists of an object $Tx$ of $\mathcal B$ for every object $x$ of $\mathcal A$ and of morphisms $T_{x,y}\colon\mathcal A(x,y)\to\mathcal B(Tx,Ty)$ of $\mathcal V$ with

$$
T_{x,z}\,M_{x,y,z}=M_{Tx,Ty,Tz}\,(T_{y,z}\otimes T_{x,y}),\qquad T_{x,x}\,j_x=j_{Tx}.
$$

The *composite* of $T$ with a $\mathcal V$-functor $S\colon\mathcal B\to\mathcal C$ is the $\mathcal V$-functor $ST$ with $(ST)x=S(Tx)$ and $(ST)_{x,y}=S_{Tx,Ty}T_{x,y}$. The *identity* $1_{\mathcal A}$ is given by the identities of the objects $\mathcal A(x,y)$.
:::

The composition of $\mathcal V$-functors is associative, and the identities are units for it.

:::{prf:proposition} Categories enriched in sets, categories, and simplicial sets
:label: prop-enriched-categories-classical

Let the tensor product be the product and the unit object a terminal object, as in {prf:ref}`prop-cartesian-tensor-products`.

1. A $\mathbf{Set}$-category is the same thing as a locally small category, and a $\mathbf{Set}$-functor is the same thing as a functor.
1. A $\mathbf{Cat}$-category is the same thing as a $2$-category in which all categories of $1$-morphisms are small, and a $\mathbf{Cat}$-functor is the same thing as a $2$-functor.
1. An $\mathbf{sSet}$-category is the same thing as a simplicial category, and an $\mathbf{sSet}$-functor is the same thing as a simplicial functor.

:::

:::{prf:proof}
A morphism from the terminal object to $\mathcal A(x,x)$ is an element of the set $\mathcal A(x,x)$, an object of the category $\mathcal A(x,x)$, or a vertex of the simplicial set $\mathcal A(x,x)$. In the first case the equations in {prf:ref}`def-enriched-category` are $h(gf)=(hg)f$, $1_yf=f$, and $f1_x=f$. In the second case $M$ consists of the composition functors, and the equations for functors are the equations
for $1$-morphisms and for $2$-morphisms in {prf:ref}`def-strict-2-category`. In the third case they are equations of simplicial maps, which hold if they hold for the simplices of every dimension. These are the equations in {prf:ref}`def-simplicial-category`. The statements about functors are obtained in the same way.
:::

## The underlying category

:::{prf:definition} Underlying category
:label: def-enriched-underlying-category

Let $\mathcal V$ be locally small and let $\mathcal A$ be a $\mathcal V$-category. The *underlying category* $\mathcal A_0$ has the same objects as $\mathcal A$. A morphism $f\colon x\to y$ of $\mathcal A_0$ is a morphism $f\colon I\to\mathcal A(x,y)$ of $\mathcal V$. The identity of $x$ is $j_x$, and the composite of $f\colon x\to y$ and $g\colon y\to z$ is

$$
gf=\Bigl(I\xrightarrow{\lambda_I^{-1}}I\otimes I\xrightarrow{g\otimes f}\mathcal A(y,z)\otimes\mathcal A(x,y)\xrightarrow{M}\mathcal A(x,z)\Bigr).
$$

The *underlying functor* $T_0\colon\mathcal A_0\to\mathcal B_0$ of a $\mathcal V$-functor $T\colon\mathcal A\to\mathcal B$ is given by $T_0x=Tx$ and $T_0f=T_{x,y}f$.

For $f\colon x'\to x$ and $g\colon y\to y'$ in $\mathcal A_0$ define morphisms of $\mathcal V$ by

$$
\begin{aligned}
\mathcal A(x,g)&=M\,(g\otimes1)\,\lambda^{-1}\colon\mathcal A(x,y)\to\mathcal A(x,y'),\\
\mathcal A(f,y)&=M\,(1\otimes f)\,\rho^{-1}\colon\mathcal A(x,y)\to\mathcal A(x',y).
\end{aligned}
$$

:::

:::{prf:proposition} The functor of hom-objects
:label: prop-enriched-hom-functor

Let $\mathcal V$ be locally small and let $\mathcal A$ be a $\mathcal V$-category.

1. We have $\mathcal A(x,j_y)=1$ and $\mathcal A(j_x,y)=1$, and for morphisms $f'$, $f$, $g$, and $g'$ of $\mathcal A_0$ that can be composed

   $$
   \begin{aligned}
   \mathcal A(x,g'g)&=\mathcal A(x,g')\,\mathcal A(x,g),&\mathcal A(ff',y)&=\mathcal A(f',y)\,\mathcal A(f,y),\\
   \mathcal A(x',g)\,\mathcal A(f,y)&=\mathcal A(f,y')\,\mathcal A(x,g).
   \end{aligned}
   $$
1. The composition satisfies $M\,(\mathcal A(y,h)\otimes1)=\mathcal A(x,h)\,M$ and $M\,(1\otimes\mathcal A(f,y))=\mathcal A(f,z)\,M$ for $h\colon z\to z'$ and $f\colon x'\to x$, and $M\,(\mathcal A(g,z)\otimes1)=M\,(1\otimes\mathcal A(x,g))$ for $g\colon y\to y'$.
1. If $f$ and $g$ are isomorphisms of $\mathcal A_0$, then $\mathcal A(x,g)$ and $\mathcal A(f,y)$ are isomorphisms of $\mathcal V$.
1. For a $\mathcal V$-functor $T$ we have

   $$
   T_{x,y'}\,\mathcal A(x,g)=\mathcal B(Tx,T_0g)\,T_{x,y},\qquad T_{x',y}\,\mathcal A(f,y)=\mathcal B(T_0f,Ty)\,T_{x,y}.
   $$

:::

:::{prf:proof}
(1) The unit equations in {prf:ref}`def-enriched-category` give $\mathcal A(x,j_y)=\lambda\lambda^{-1}=1$ and $\mathcal A(j_x,y)=1$. By the associativity of $M$, the naturality of $\alpha$, and the equation $\alpha(\lambda_I^{-1}\otimes1)\lambda^{-1}=(1\otimes\lambda^{-1})\lambda^{-1}$, which holds by {prf:ref}`thm-monoidal-coherence`,

$$
\begin{aligned}
\mathcal A(x,g'g)&=M\bigl(M(g'\otimes g)\lambda_I^{-1}\otimes1\bigr)\lambda^{-1}\\
&=M\bigl(g'\otimes M(g\otimes1)\bigr)\,\alpha\,(\lambda_I^{-1}\otimes1)\,\lambda^{-1}\\
&=M(g'\otimes1)\bigl(1\otimes\mathcal A(x,g)\bigr)\lambda^{-1}=\mathcal A(x,g')\,\mathcal A(x,g).
\end{aligned}
$$

The last step uses that $\lambda$ is natural. The proof for the first variable is the same with $\rho$ in place of $\lambda$. Both sides of the last equation are the composite of the isomorphism $\mathcal A(x,y)\to(I\otimes\mathcal A(x,y))\otimes I$ with $(g\otimes1)\otimes f$ and with $M(M\otimes1)=M(1\otimes M)\alpha$.

(2) The three equations follow from the associativity of $M$, where one of the three factors is $I$ and is mapped by $h$, by $f$, or by $g$.

(3) By (1) the morphisms $\mathcal A(x,g^{-1})$ and $\mathcal A(f^{-1},y)$ are inverse to $\mathcal A(x,g)$ and to $\mathcal A(f,y)$.

(4) This follows from the compatibility of $T$ with the composition.
:::

:::{prf:proposition} The underlying category is a category
:label: prop-enriched-underlying-category

Let $\mathcal V$ be locally small.

1. For every $\mathcal V$-category $\mathcal A$ the category axioms hold in $\mathcal A_0$. The functor $\mathcal A(-,-)\colon\mathcal A_0^{\mathrm{op}}\times\mathcal A_0\to\mathcal V$ given by {prf:ref}`prop-enriched-hom-functor` satisfies $\mathcal V(I,\mathcal A(-,-))=\mathcal A_0(-,-)$.
1. The underlying functor of a $\mathcal V$-functor is a functor, and $(ST)_0=S_0T_0$ and $(1_{\mathcal A})_0=1_{\mathcal A_0}$.
1. The underlying category of a locally small category, regarded as a $\mathbf{Set}$-category, is the category itself. The underlying category of a $2$-category, regarded as a $\mathbf{Cat}$-category, is its underlying category in the sense of {prf:ref}`def-strict-2-category`.

:::

:::{prf:proof}
(1) For $f\colon x\to y$ and $g\colon y\to z$ the naturality of $\lambda$ gives $gf=M(g\otimes1)(1\otimes f)\lambda_I^{-1}=\mathcal A(x,g)\circ f$, and in the same way $gf=\mathcal A(f,z)\circ g$, since $\lambda_I=\rho_I$. Hence $j_yf=f$ and $gj_y=g$ by {prf:ref}`prop-enriched-hom-functor`(1), and

$$
(hg)f=\mathcal A(x,hg)\circ f=\mathcal A(x,h)\circ\mathcal A(x,g)\circ f=h(gf).
$$

So $\mathcal A_0$ is a category, and the two formulas for $gf$ say that $\mathcal V(I,-)$ sends $\mathcal A(x,g)$ and $\mathcal A(f,z)$ to the composition with $g$ and with $f$.

(2) We have $T_0(gf)=TM(g\otimes f)\lambda_I^{-1}=M(Tg\otimes Tf)\lambda_I^{-1}=T_0g\,T_0f$ and $T_0j_x=j_{Tx}$. The other statements are clear.

(3) A map from a one-element set to $\mathcal A(x,y)$ is an element of $\mathcal A(x,y)$, and a functor from the category with one object and one morphism to $\mathcal A(x,y)$ is an object of $\mathcal A(x,y)$.
:::

In particular, isomorphic objects have isomorphic hom-objects, by {prf:ref}`prop-enriched-hom-functor`(3).

:::{prf:proposition} Change of the monoidal category
:label: prop-enriched-change-of-base

Let $F\colon\mathcal V\to\mathcal W$ be a lax monoidal functor with the comparison morphisms $e\colon I\to FI$ and $\mu_{X,Y}\colon FX\otimes FY\to F(X\otimes Y)$.

1. For a $\mathcal V$-category $\mathcal A$ there is a $\mathcal W$-category $F_*\mathcal A$ with the same objects, with the hom-objects $F(\mathcal A(x,y))$, with the composition $F(M)\mu$, and with the identities $F(j_x)e$. A $\mathcal V$-functor $T\colon\mathcal A\to\mathcal B$ gives a $\mathcal W$-functor $F_*T\colon F_*\mathcal A\to F_*\mathcal B$ with the morphisms $F(T_{x,y})$, and $F_*(ST)=F_*S\,F_*T$ and $F_*1_{\mathcal A}=1_{F_*\mathcal A}$.
1. For a lax monoidal functor $G\colon\mathcal W\to\mathcal U$ we have $G_*(F_*\mathcal A)=(GF)_*\mathcal A$.
1. Let $\mathcal V$ and $\mathcal W$ be locally small. The rule $f\mapsto F(f)e$ is a functor $\mathcal A_0\to(F_*\mathcal A)_0$ that is the identity on objects. It is an isomorphism of categories if the map $\mathcal V(I,X)\to\mathcal W(I,FX)$, $v\mapsto F(v)e$, is bijective for every object $X$ of $\mathcal V$.

:::

:::{prf:proof}
(1) By the naturality of $\mu$ and the associativity axiom of $F$,

$$
\begin{aligned}
F(M)\mu\,(F(M)\mu\otimes1)&=F\bigl(M(M\otimes1)\bigr)\,\mu\,(\mu\otimes1)\\
&=F\bigl(M(1\otimes M)\bigr)\,F(\alpha)\,\mu\,(\mu\otimes1)\\
&=F\bigl(M(1\otimes M)\bigr)\,\mu\,(1\otimes\mu)\,\alpha\\
&=F(M)\mu\,(1\otimes F(M)\mu)\,\alpha .
\end{aligned}
$$

Also $F(M)\mu(F(j_y)e\otimes1)=F(M(j_y\otimes1))\mu(e\otimes1)=F(\lambda)\mu(e\otimes1)=\lambda$, and the other unit equation is obtained in the same way. The equations for $F_*T$ follow from those for $T$ and from the naturality of $\mu$, and the last two statements are clear.

(2) The two $\mathcal U$-categories have the same hom-objects. By {prf:ref}`prop-composition-monoidal-functors` the comparison morphisms of $GF$ are $G(e^F)e^G$ and $G(\mu^F)\mu^G$, so the compositions and the identities agree.

(3) The identity $j_x$ is sent to $F(j_x)e$, which is the identity of $x$ in $F_*\mathcal A$. The composite of $F(g)e$ and $F(f)e$ is

$$
F(M)\,\mu\,(F(g)e\otimes F(f)e)\,\lambda_I^{-1}=F\bigl(M(g\otimes f)\bigr)\,\mu\,(e\otimes e)\,\lambda_I^{-1}.
$$

By the unit axiom of $F$ and the naturality of $\lambda$ we have $F(\lambda_I)\mu(e\otimes e)=\lambda_{FI}(1\otimes e)=e\lambda_I$, so that $\mu(e\otimes e)\lambda_I^{-1}=F(\lambda_I^{-1})e$. The composite is therefore $F(gf)e$. The last statement is clear.
:::

For a locally small category $\mathcal V$ the functor $\mathcal V(I,-)\colon\mathcal V\to\mathbf{Set}$ is lax monoidal. Its comparison morphisms send the element of a one-element set to $1_I$ and a pair $(v,w)$ to $(v\otimes w)\lambda_I^{-1}$. The change of the monoidal category along this functor gives the underlying category.

## Enriched natural transformations

:::{prf:definition} Enriched natural transformation
:label: def-enriched-natural-transformation

Let $\mathcal V$ be locally small and let $T,S\colon\mathcal A\to\mathcal B$ be $\mathcal V$-functors. A *$\mathcal V$-natural transformation* $\sigma\colon T\Rightarrow S$ is a family of morphisms $\sigma_x\colon Tx\to Sx$ of $\mathcal B_0$, one for every object $x$ of $\mathcal A$, such that for all objects $x$ and $y$

$$
\mathcal B(Tx,\sigma_y)\,T_{x,y}=\mathcal B(\sigma_x,Sy)\,S_{x,y}\colon\mathcal A(x,y)\to\mathcal B(Tx,Sy).
$$

:::

:::{prf:theorem} The 2-category of enriched categories
:label: thm-enriched-2-category

Let $\mathcal V$ be locally small.

1. The small $\mathcal V$-categories, the $\mathcal V$-functors, and the $\mathcal V$-natural transformations form a $2$-category $\mathcal V\text{-}\mathbf{Cat}$. The composite of $\sigma\colon T\Rightarrow S$ and $\tau\colon S\Rightarrow R$ has the components $\tau_x\sigma_x$. For $\sigma\colon T\Rightarrow S$ and $\tau\colon Q\Rightarrow P$ with $T,S\colon\mathcal A\to\mathcal B$ and $Q,P\colon\mathcal B\to\mathcal C$, the component of $\tau*\sigma$ at $x$ is $\tau_{Sx}\,Q_0(\sigma_x)=P_0(\sigma_x)\,\tau_{Tx}$.
1. The rules $\mathcal A\mapsto\mathcal A_0$, $T\mapsto T_0$, and $\sigma\mapsto\sigma$ form a $2$-functor $\mathcal V\text{-}\mathbf{Cat}\to\mathbf{Cat}$.
1. If the functor $\mathcal V(I,-)\colon\mathcal V\to\mathbf{Set}$ is faithful, then every natural transformation $T_0\Rightarrow S_0$ is a $\mathcal V$-natural transformation $T\Rightarrow S$.

:::

:::{prf:proof}
Let $\sigma_x\colon Tx\to Sx$ be morphisms of $\mathcal B_0$. We compose the two sides of the equation in {prf:ref}`def-enriched-natural-transformation` with a morphism $f\colon I\to\mathcal A(x,y)$. By {prf:ref}`prop-enriched-underlying-category`(1) the results are $\sigma_y\,T_0f$ and $S_0f\,\sigma_x$. So a $\mathcal V$-natural transformation $T\Rightarrow S$ is a natural transformation $T_0\Rightarrow S_0$, and the converse holds if $\mathcal V(I,-)$ is faithful. This proves (3).

For the composite of $\sigma$ and $\tau$ {prf:ref}`prop-enriched-hom-functor`(1) gives

$$
\begin{aligned}
\mathcal B(Tx,\tau_y\sigma_y)\,T_{x,y}&=\mathcal B(Tx,\tau_y)\,\mathcal B(\sigma_x,Sy)\,S_{x,y}\\
&=\mathcal B(\sigma_x,Ry)\,\mathcal B(Sx,\tau_y)\,S_{x,y}\\
&=\mathcal B(\sigma_x,Ry)\,\mathcal B(\tau_x,Ry)\,R_{x,y}=\mathcal B(\tau_x\sigma_x,Ry)\,R_{x,y}.
\end{aligned}
$$

The identities are $\mathcal V$-natural. The morphisms $\tau_{Tx}$ are $\mathcal V$-natural from $QT$ to $PT$, by the equation for $\tau$ at $Tx$ and $Ty$, composed with $T_{x,y}$. The morphisms $Q_0(\sigma_x)$ are $\mathcal V$-natural from $QT$ to $QS$, because {prf:ref}`prop-enriched-hom-functor`(4) gives

$$
\mathcal C(QTx,Q_0\sigma_y)\,Q\,T_{x,y}=Q\,\mathcal B(Tx,\sigma_y)\,T_{x,y},
$$

and similarly for $S$. So $\tau*\sigma$ is $\mathcal V$-natural.

The $\mathcal V$-natural transformations are natural transformations of the underlying functors, and all compositions are those of the $2$-category $\mathbf{Cat}$ in {prf:ref}`prop-2-category-whiskering`(2). So the equations in {prf:ref}`def-strict-2-category` hold, and (1) and (2) are proved.
:::

In general a natural transformation of the underlying functors need not be $\mathcal V$-natural. For $\mathcal V=\mathbf{Cat}$ the condition in the definition also concerns the $2$-morphisms of $\mathcal A$, which are not visible in the underlying category.

## Opposite categories and enrichments

:::{prf:proposition} Opposite of an enriched category
:label: prop-enriched-opposite

Let $\mathcal V$ have a *braiding*, that is, a natural isomorphism with components $c_{X,Y}\colon X\otimes Y\to Y\otimes X$ such that

$$
\begin{aligned}
\lambda_X\,c_{X,I}&=\rho_X,\qquad\rho_X\,c_{I,X}=\lambda_X,\\
\alpha\,c_{X,Y\otimes Z}\,\alpha&=(1\otimes c_{X,Z})\,\alpha\,(c_{X,Y}\otimes1),\\
\alpha^{-1}\,c_{X\otimes Y,Z}\,\alpha^{-1}&=(c_{X,Z}\otimes1)\,\alpha^{-1}\,(1\otimes c_{Y,Z}).
\end{aligned}
$$

For a $\mathcal V$-category $\mathcal A$ there is a $\mathcal V$-category $\mathcal A^{\mathrm{op}}$ with the same objects, the hom-objects $\mathcal A^{\mathrm{op}}(x,y)=\mathcal A(y,x)$, the identities $j_x$, and the composition

$$
\mathcal A(z,y)\otimes\mathcal A(y,x)\xrightarrow{c}\mathcal A(y,x)\otimes\mathcal A(z,y)\xrightarrow{M}\mathcal A(z,x).
$$

If $\mathcal V$ is locally small, then $(\mathcal A^{\mathrm{op}})_0=(\mathcal A_0)^{\mathrm{op}}$.
:::

:::{prf:proof}
The unit equations hold because $Mc(j\otimes1)=M(1\otimes j)c_{I,X}=\rho_Xc_{I,X}=\lambda_X$ for $X=\mathcal A(y,x)$, and similarly $Mc(1\otimes j)=\lambda_Xc_{X,I}=\rho_X$. For the associativity let $A=\mathcal A(w,z)$, $B=\mathcal A(z,y)$, and $C=\mathcal A(y,x)$. By the naturality of $c$ and the associativity of $M$,

$$
\begin{aligned}
Mc\,(Mc\otimes1)&=M(1\otimes M)(1\otimes c_{A,B})\,c_{A\otimes B,C},\\
Mc\,(1\otimes Mc)\,\alpha&=M(M\otimes1)(c_{B,C}\otimes1)\,c_{A,B\otimes C}\,\alpha\\
&=M(1\otimes M)\,\alpha\,c_{A,C\otimes B}\,(1\otimes c_{B,C})\,\alpha .
\end{aligned}
$$

The third equation for $c$, applied to $A$, $C$, and $B$, and the fourth, applied to $A$, $B$, and $C$, show that

$$
\begin{aligned}
\alpha\,c_{A,C\otimes B}&=(1\otimes c_{A,B})\,\alpha\,(c_{A,C}\otimes1)\,\alpha^{-1},\\
c_{A\otimes B,C}&=\alpha\,(c_{A,C}\otimes1)\,\alpha^{-1}\,(1\otimes c_{B,C})\,\alpha .
\end{aligned}
$$

So both composites are equal to $M(1\otimes M)(1\otimes c_{A,B})\alpha(c_{A,C}\otimes1)\alpha^{-1}(1\otimes c_{B,C})\alpha$.

The composite of $f\colon I\to\mathcal A(y,x)$ and $g\colon I\to\mathcal A(z,y)$ in $(\mathcal A^{\mathrm{op}})_0$ is $Mc(g\otimes f)\lambda_I^{-1}=M(f\otimes g)c_{I,I}\lambda_I^{-1}$. Since $\rho_Ic_{I,I}=\lambda_I=\rho_I$, the morphism $c_{I,I}$ is the identity. So the composite is that of $\mathcal A_0$ in the opposite order.
:::

:::{prf:definition} Enrichment of a category
:label: def-enrichment-of-a-category

Let $\mathcal V$ be locally small. An *enrichment* of a locally small category $\mathcal C$ in $\mathcal V$ is a $\mathcal V$-category $\mathcal A$ with the same objects as $\mathcal C$, together with an isomorphism of categories $\mathcal C\cong\mathcal A_0$ that is the identity on objects. We then say that $\mathcal C$ is an *enriched ordinary category*, and we write $\mathcal V_{\mathcal C}(x,y)$ for the hom-object $\mathcal A(x,y)$. So for all objects
$x$ and $y$ there is a bijection between the morphisms $x\to y$ of $\mathcal C$ and the morphisms $I\to\mathcal V_{\mathcal C}(x,y)$ of $\mathcal V$, and these bijections are compatible with the identities and the composition.
:::

Every $\mathcal V$-category is an enrichment of its underlying category. If $\mathcal A$ is an enrichment of $\mathcal C$ in $\mathcal V$ and the maps in {prf:ref}`prop-enriched-change-of-base`(3) are bijective, then $F_*\mathcal A$ is an enrichment of $\mathcal C$ in $\mathcal W$.

:::{prf:example} Rings, ordered sets, and metric spaces
:label: ex-enriched-categories

1. Let $\mathcal V$ be the category of abelian groups with the tensor product over $\mathbb Z$ and the unit $\mathbb Z$. In a $\mathcal V$-category the morphisms between two objects form an abelian group, and the composition is bilinear. A $\mathcal V$-category with one object is a ring, and $\mathcal V$-functors between such categories are ring homomorphisms. The category of modules over a ring has an enrichment in $\mathcal V$, in which the hom-objects are the groups of homomorphisms.
1. Let $\mathcal V$ be the ordered set $\{0<1\}$, regarded as a category, with the product as tensor product and the unit $1$. A $\mathcal V$-category with a set of objects is a preordered set, in which $x\le y$ means that $\mathcal A(x,y)=1$. The $\mathcal V$-functors are the monotone maps.
1. Let $\mathcal V$ be the set $[0,\infty]$ with one morphism from $a$ to $b$ if $a\ge b$, with the tensor product $a+b$ and the unit $0$. A $\mathcal V$-category with a set of objects is a set with a function $d$ to $[0,\infty]$ such that $d(y,z)+d(x,y)\ge d(x,z)$ and $0\ge d(x,x)$. So a metric space is a $\mathcal V$-category that satisfies further conditions, and the $\mathcal V$-functors between metric spaces are the maps that do not increase distances. In the underlying category there is a morphism from $x$ to
   $y$ if and only if $d(x,y)=0$.

:::

% history

Kelly's book names Mac Lane as perhaps the first to advocate the study of enriched categories in print, in 1965, and mentions early attempts by Linton and by Kelly, further steps by Bénabou, and the long article of Eilenberg and Kelly, which covers the elementary notions and the change of the monoidal category (Introduction, p. 4 of {cite}`Kelly2005`). The article of Eilenberg and Kelly appeared in 1966 {cite:p}`EilenbergKelly1966Closed`. The first chapter of the
book, which this page follows, draws mainly on that article and on an earlier article of Kelly (Introduction, p. 4 of {cite}`Kelly2005`). Kelly describes the enriched categories, the $2$-category that they form, the underlying category, and the duality for symmetric monoidal categories, and deliberately leaves out the change of the monoidal category (Sections 1.2–1.4 and Introduction, p. 3 of {cite}`Kelly2005`).
Johnson and Yau give the same definitions, and identify the $2$-categories with the categories enriched in $\mathbf{Cat}$ (Section 1.3 and Proposition 2.3.9 of {cite}`JohnsonYau2020`). Guillou and May credit the change of the monoidal category to Eilenberg and Kelly, and use it for the comparison of topological and simplicial enrichments (Proposition 3.2 and Example 3.4 of {cite}`GuillouMay2011`).

That metric spaces are enriched categories is the subject of a paper by Lawvere of 1973. The commentary to the reprint of 2002 argues that the two conditions in {prf:ref}`ex-enriched-categories`(3) are the natural ones, without symmetry and without the requirement that distances be finite (Author commentary, pp. 1–3 of {cite}`Lawvere2002`).

% formalisation-note

In Mathlib, enriched categories are defined by Kim Morrison in `Mathlib/CategoryTheory/Enriched/Basic.lean`, with the change of the monoidal category, the underlying category, and enriched functors. The composition there is a morphism from the tensor product of the objects of morphisms $x\to y$ and $y\to z$, in this order, to that of the morphisms $x\to z$. So the categories enriched in $\mathcal V$ in Mathlib are the categories of this page over the monoidal category with the reversed tensor product. Morrison and
Penneys use the same order (Section 1, p. 2, and Section 2 of {cite}`MorrisonPenneys2019`). The file `EnrichedCat.lean` by Jakob von Raumer constructs a bicategory of enriched categories, whose $2$-morphisms are all natural transformations of the underlying functors. The files `Opposite.lean` by Daniel Carranza and `Ordinary/Basic.lean` by Joël Riou in the same directory treat opposite categories and enriched ordinary categories, and
`Mathlib/CategoryTheory/Bicategory/CatEnriched.lean` by Mario Carneiro and Emily Riehl constructs the $2$-category that belongs to a category enriched in categories.
