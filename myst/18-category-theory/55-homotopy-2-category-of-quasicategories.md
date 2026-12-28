(sec-homotopy-2-category-quasicategories)=
# The homotopy 2-category of quasicategories

The quasicategories, the simplicial maps between them, and the homotopy classes of homotopies between these maps form a $2$-category. It is a tool for the study of quasicategories by the methods of ordinary category theory, and it determines when two quasicategories are equivalent.

For example, a map between the nerves of two small categories is an equivalence in this $2$-category if and only if it comes from an equivalence of categories. A map between the singular simplicial sets of two topological spaces, or between any two Kan complexes, is an equivalence if and only if it is a homotopy equivalence.

This page contains the following statements.

* {prf:ref}`def-strict-2-category` introduces $2$-categories, and {prf:ref}`prop-2-category-whiskering` gives their elementary properties and the $2$-category of categories.
* {prf:ref}`def-2-category-equivalence` and {prf:ref}`thm-2-category-equivalences` treat the equivalences in a $2$-category.
* {prf:ref}`prop-simplicial-category-homotopy-2-category` constructs the homotopy $2$-category of a simplicial category.
* {prf:ref}`def-quasicategory-2-category` and {prf:ref}`thm-quasicategory-2-category` describe the $2$-category of quasicategories and its relation to the $2$-category of categories.
* {prf:ref}`thm-quasicategory-equivalences` treats the equivalences of quasicategories.
* {prf:ref}`prop-trivial-fibration-quasicategory-equivalence` shows that trivial fibrations are equivalences.

We use the notation of {prf:ref}`def-simplicial-set`. The function complex of two simplicial sets is denoted by $\mathbf{Hom}(X,Y)$, and $hX$ is the homotopy category of $X$ ({prf:ref}`def-homotopy-category-simplicial-set`). An edge of $\mathbf{Hom}(X,Y)$ is a simplicial map $X\times\Delta[1]\to Y$, that is, a homotopy.

## 2-categories

:::{prf:definition} 2-category
:label: def-strict-2-category

A *$2$-category* $\mathcal K$, also called a *strict bicategory*, consists of a class of objects, of a category $\mathcal K(x,y)$ for any two objects $x$ and $y$, of an object $1_x$ of $\mathcal K(x,x)$ for every object $x$, and of functors

$$
\mathcal K(y,z)\times\mathcal K(x,y)\longrightarrow\mathcal K(x,z)
$$

for any three objects. The objects $f$ of $\mathcal K(x,y)$ are called *$1$-morphisms* and written $f\colon x\to y$. The morphisms $\alpha$ of $\mathcal K(x,y)$ from $f$ to $f'$ are called *$2$-morphisms* and written $\alpha\colon f\Rightarrow f'$. The composition in the category $\mathcal K(x,y)$ is written $\alpha'\alpha$. The functors above are written $(g,f)\mapsto gf$ on $1$-morphisms and $(\beta,\alpha)\mapsto\beta*\alpha$ on $2$-morphisms. It is required that

$$
\begin{aligned}
h(gf)&=(hg)f,&f1_x&=f=1_yf,\\
\gamma*(\beta*\alpha)&=(\gamma*\beta)*\alpha,&\alpha*1_{1_x}&=\alpha=1_{1_y}*\alpha,
\end{aligned}
$$

where $1_{1_x}$ is the identity of the object $1_x$ of $\mathcal K(x,x)$. For $1$-morphisms $f$ and $g$ and $2$-morphisms $\alpha$ and $\beta$ we write $g\alpha=1_g*\alpha$ and $\beta f=\beta*1_f$.

The objects and the $1$-morphisms form the *underlying category* of $\mathcal K$. A *$2$-functor* $\Phi\colon\mathcal K\to\mathcal L$ consists of an object $\Phi x$ of $\mathcal L$ for every object $x$ of $\mathcal K$ and of functors $\mathcal K(x,y)\to\mathcal L(\Phi x,\Phi y)$ such that $\Phi1_x=1_{\Phi x}$, $\Phi(gf)=\Phi g\,\Phi f$, and $\Phi(\beta*\alpha)=\Phi\beta*\Phi\alpha$.
:::

:::{prf:proposition} Composition of 2-morphisms and the 2-category of categories
:label: prop-2-category-whiskering

1. In a $2$-category let $\alpha\colon f\Rightarrow f'$ and $\alpha'\colon f'\Rightarrow f''$ be $2$-morphisms between $1$-morphisms $x\to y$, and let $\beta\colon g\Rightarrow g'$ and $\beta'\colon g'\Rightarrow g''$ be $2$-morphisms between $1$-morphisms $y\to z$. Then

   $$
     \begin{aligned}
     (\beta'\beta)*(\alpha'\alpha)&=(\beta'*\alpha')(\beta*\alpha),\\
     \beta*\alpha&=(\beta f')(g\alpha)=(g'\alpha)(\beta f).
     \end{aligned}
   $$

   If $\alpha$ and $\beta$ are isomorphisms, then so is $\beta*\alpha$.
1. The small categories are the objects of a $2$-category $\mathbf{Cat}$ in which $\mathbf{Cat}(\mathcal C,\mathcal D)$ is the functor category $\mathcal D^{\mathcal C}$. The composition of $1$-morphisms is the composition of functors, and for natural transformations $\alpha\colon F\Rightarrow F'$ and $\beta\colon G\Rightarrow G'$ of functors $\mathcal C\to\mathcal D$ and $\mathcal D\to\mathcal E$ we have

   $$
     (\beta*\alpha)_c=\beta_{F'c}\circ G(\alpha_c)=G'(\alpha_c)\circ\beta_{Fc}\qquad(c\in\mathcal C).
   $$
1. Let $z$ be an object of a $2$-category $\mathcal K$. A $1$-morphism $f\colon x\to y$ gives the functors

   $$
     \begin{aligned}
     f_*&\colon\mathcal K(z,x)\to\mathcal K(z,y),&u&\mapsto fu,&\mu&\mapsto f\mu,\\
     f^*&\colon\mathcal K(y,z)\to\mathcal K(x,z),&u&\mapsto uf,&\mu&\mapsto\mu f.
     \end{aligned}
   $$

   We have $(gf)_*=g_*f_*$ and $(gf)^*=f^*g^*$, and $(1_x)_*$ and $(1_x)^*$ are identity functors. A $2$-morphism $\alpha\colon f\Rightarrow f'$ gives natural transformations $f_*\Rightarrow f'_*$ and $f^*\Rightarrow f'^*$ with the components $\alpha u$ and $u\alpha$. They are isomorphisms if $\alpha$ is an isomorphism.

:::

:::{prf:proof}
(1) The first equation says that the composition $\mathcal K(y,z)\times\mathcal K(x,y)\to\mathcal K(x,z)$ is compatible with the composition of morphisms. We apply it to $\beta*\alpha=(\beta1_g)*(1_{f'}\alpha)$ and to $\beta*\alpha=(1_{g'}\beta)*(\alpha1_f)$ and obtain the other two. A functor preserves isomorphisms by {prf:ref}`prop-functors-preserve-isomorphisms`.

(2) The two expressions for $(\beta*\alpha)_c$ agree because $\beta$ is natural with respect to $\alpha_c$. They show that $\beta*\alpha$ is a composite of natural transformations and hence natural. Identities are sent to identities. For $\alpha'\colon F'\Rightarrow F''$ and $\beta'\colon G'\Rightarrow G''$ we have

$$
\beta'_{F''c}\beta_{F''c}G(\alpha'_c)G(\alpha_c)=\beta'_{F''c}G'(\alpha'_c)\beta_{F'c}G(\alpha_c),
$$

since $\beta$ is natural with respect to $\alpha'_c$. This is the equation $(\beta'\beta)*(\alpha'\alpha)=(\beta'*\alpha')(\beta*\alpha)$. For a natural transformation $\gamma\colon H\Rightarrow H'$ of functors $\mathcal E\to\mathcal F$ both $(\gamma*(\beta*\alpha))_c$ and $((\gamma*\beta)*\alpha)_c$ are equal to $\gamma_{G'F'c}\circ H(\beta_{F'c})\circ HG(\alpha_c)$. The other requirements are clear.

(3) By the first equation in (1), with $\beta=\beta'=1_f$ or $\alpha=\alpha'=1_f$, the rules $f_*$ and $f^*$ are functors. The rules for $(gf)_*$, $(gf)^*$, and the identities follow from the associativity and the unit rules. Let $\mu\colon u\Rightarrow u'$ be a morphism of $\mathcal K(z,x)$. By (1) we have $(\alpha u')(f\mu)=\alpha*\mu=(f'\mu)(\alpha u)$. So the $2$-morphisms $\alpha u$ are the components of a natural transformation $f_*\Rightarrow f'_*$. The argument for $f^*$ is the same. The last statement follows from (1).
:::

:::{prf:definition} Equivalence in a 2-category
:label: def-2-category-equivalence

Let $\mathcal K$ be a $2$-category. Two $1$-morphisms $f,f'\colon x\to y$ are *isomorphic* if they are isomorphic objects of $\mathcal K(x,y)$. We write $f\cong f'$. A $1$-morphism $f\colon x\to y$ is an *equivalence* if there is a $1$-morphism $g\colon y\to x$ with $gf\cong1_x$ and $fg\cong1_y$. Then $g$ is called a *quasi-inverse* of $f$. The objects $x$ and $y$ are *equivalent* if there is an equivalence from $x$ to $y$.
:::

:::{prf:theorem} Equivalences in a 2-category
:label: thm-2-category-equivalences

Let $\mathcal K$ be a $2$-category.

1. The following properties of a $1$-morphism $f\colon x\to y$ are equivalent.
   1. The $1$-morphism $f$ is an equivalence.
   1. For every object $z$ the functor $f_*\colon\mathcal K(z,x)\to\mathcal K(z,y)$ is an equivalence of categories.
   1. For every object $z$ the functor $f^*\colon\mathcal K(y,z)\to\mathcal K(x,z)$ is an equivalence of categories.
1. The objects of $\mathcal K$ and the isomorphism classes of $1$-morphisms form a category, and $f$ is an equivalence if and only if its class is an isomorphism of this category. So a $1$-morphism that is isomorphic to an equivalence is an equivalence. If two of the $1$-morphisms $f\colon x\to y$, $g\colon y\to z$, and $gf$ are equivalences, then so is the third.
1. Every $2$-functor sends equivalences to equivalences.
1. The equivalences in the $2$-category $\mathbf{Cat}$ are the equivalences of categories.

:::

:::{prf:proof}
(1) Let $f$ be an equivalence with the quasi-inverse $g$. By {prf:ref}`prop-2-category-whiskering`(3) the functors $g_*f_*=(gf)_*$ and $f_*g_*=(fg)_*$ are isomorphic to identity functors, and so are $f^*g^*=(gf)^*$ and $g^*f^*=(fg)^*$. So $f_*$ and $f^*$ are equivalences of categories.

Let (b) hold. By {prf:ref}`thm-equivalence-criterion` the functors $f_*$ are fully faithful and essentially surjective. We apply this for $z=y$. There are a $1$-morphism $g\colon y\to x$ and an isomorphism $\varepsilon\colon fg\Rightarrow1_y$. The $2$-morphism $\varepsilon f\colon fgf\Rightarrow f$ is an isomorphism from $f_*(gf)$ to $f_*(1_x)$. Since $f_*\colon\mathcal K(x,x)\to\mathcal K(x,y)$ is fully faithful, there are $2$-morphisms $\eta\colon gf\Rightarrow1_x$ and $\eta'\colon1_x\Rightarrow gf$ with $f\eta=\varepsilon f$ and $f\eta'=(\varepsilon f)^{-1}$, and $f_*$ sends $\eta\eta'$ and $\eta'\eta$ to identities. So $\eta'$ is inverse to $\eta$, and $f$ is an equivalence. In the same way (c) implies (a).

(2) By {prf:ref}`prop-2-category-whiskering`(1) the relations $f\cong f'$ and $g\cong g'$ imply $gf\cong g'f'$. So the isomorphism classes form a category, and the statement about equivalences is their definition. In every category, if two of the morphisms $a$, $b$, and $ba$ are isomorphisms, then so is the third.

(3) Let $\Phi$ be a $2$-functor. The functors $\mathcal K(x,y)\to\mathcal L(\Phi x,\Phi y)$ preserve isomorphisms by {prf:ref}`prop-functors-preserve-isomorphisms`. So $gf\cong1_x$ and $fg\cong1_y$ imply $\Phi g\,\Phi f\cong1_{\Phi x}$ and $\Phi f\,\Phi g\cong1_{\Phi y}$.

(4) By {prf:ref}`def-functor-category` the isomorphisms of a functor category are the natural isomorphisms. So the definitions agree.
:::

## The homotopy 2-category of a simplicial category

:::{prf:proposition} Homotopy 2-category of a simplicial category
:label: prop-simplicial-category-homotopy-2-category

Let $\mathcal C$ be a simplicial category.

1. There is a $2$-category $h_2\mathcal C$ with the same objects as $\mathcal C$ and with

   $$
     (h_2\mathcal C)(x,y)=h(\operatorname{Map}_{\mathcal C}(x,y)),
   $$

   whose composition is given by $(g,f)\mapsto g\circ f$ on $1$-morphisms and by $[k]*[h]=[k\circ h]$ for edges $h$ of $\operatorname{Map}_{\mathcal C}(x,y)$ and $k$ of $\operatorname{Map}_{\mathcal C}(y,z)$. It is called the *homotopy $2$-category* of $\mathcal C$. Its underlying category is $\mathcal C_0$.
1. A simplicial functor $F\colon\mathcal C\to\mathcal D$ gives a $2$-functor $h_2\mathcal C\to h_2\mathcal D$ with $x\mapsto Fx$, $f\mapsto Ff$, and $[h]\mapsto[Fh]$.
1. Every equivalence of the $2$-category $h_2\mathcal C$ is a homotopy equivalence of $\mathcal C$. If $\mathcal C$ is locally Kan, then all $2$-morphisms of $h_2\mathcal C$ are isomorphisms, and the equivalences of $h_2\mathcal C$ are the homotopy equivalences of $\mathcal C$.

:::

:::{prf:proof}
(1) The composition of $\mathcal C$ is a simplicial map $\operatorname{Map}_{\mathcal C}(y,z)\times\operatorname{Map}_{\mathcal C}(x,y)\to\operatorname{Map}_{\mathcal C}(x,z)$. It induces a functor between the homotopy categories. By {prf:ref}`thm-homotopy-category-products` the homotopy category of the product is isomorphic to $h(\operatorname{Map}_{\mathcal C}(y,z))\times h(\operatorname{Map}_{\mathcal C}(x,y))$ by the two projections, so that $[(k,h)]$ corresponds to $([k],[h])$. This gives the composition functors with the stated values. Every morphism of a homotopy category is a composite of morphisms $[e]$ with edges $e$, and every morphism of a product of two such categories is a composite of morphisms $([k],[h])$, because the degenerate edges represent the identities. The same is true for products of three categories. So it is enough to check the equations in {prf:ref}`def-strict-2-category` for the classes of edges, and there they follow from the corresponding equations in $\mathcal C$.

(2) The simplicial maps $\operatorname{Map}_{\mathcal C}(x,y)\to\operatorname{Map}_{\mathcal D}(Fx,Fy)$ induce functors of the homotopy categories, and the equations in the definition of a $2$-functor hold for the classes of edges.

(3) Let $K$ be a simplicial set. If two vertices of $K$ are isomorphic objects of $hK$, then they are joined by a chain of edges, and they belong to the same component of $K$. So $gf\cong1_x$ and $fg\cong1_y$ in $h_2\mathcal C$ imply that $gf$ is homotopic to $1_x$ and that $fg$ is homotopic to $1_y$. If $\mathcal C$ is locally Kan, then the categories $h(\operatorname{Map}_{\mathcal C}(x,y))$ are groupoids by {prf:ref}`thm-kan-fundamental-groupoid`(1). In this case, if $f$ and $f'$ are homotopic, then there is an edge from $f$ to $f'$ by {prf:ref}`prop-simplicial-category-homotopy-category`(2), and $f\cong f'$ in $h_2\mathcal C$.
:::

## The 2-category of quasicategories

:::{prf:definition} Homotopy 2-category of quasicategories
:label: def-quasicategory-2-category

The *homotopy $2$-category of quasicategories* $\mathbf{QCat}_2$ is the homotopy $2$-category of the simplicial category whose objects are the quasicategories and whose simplicial sets of morphisms are the function complexes. So its objects are the quasicategories, and

$$
\mathbf{QCat}_2(X,Y)=h(\mathbf{Hom}(X,Y)).
$$

A simplicial map $f\colon X\to Y$ between quasicategories is an *equivalence of quasicategories* if it is an equivalence in the $2$-category $\mathbf{QCat}_2$.
:::

:::{prf:theorem} Quasicategories and categories as 2-categories
:label: thm-quasicategory-2-category

1. Let $f$, $g$, and $g'$ be simplicial maps from a quasicategory $X$ to a quasicategory $Y$. The $2$-morphisms from $f$ to $g$ in $\mathbf{QCat}_2$ are the classes $[h]$ of the homotopies $h$ from $f$ to $g$. Two homotopies from $f$ to $g$ have the same class if and only if they are homotopic relative to $X\times\partial\Delta[1]$. If $h$, $k$, and $l$ are homotopies from $f$ to $g$, from $g$ to $g'$, and from $f$ to $g'$, then $[k][h]=[l]$ if and only if there is a simplicial map $w\colon X\times\Delta[2]\to Y$ with

   $$
     w\circ(\mathrm{id}_X\times\delta_2)=h,\qquad w\circ(\mathrm{id}_X\times\delta_0)=k,\qquad w\circ(\mathrm{id}_X\times\delta_1)=l,
   $$

   where $\delta_j\colon\Delta[1]\to\Delta[2]$ is the inclusion of the face opposite to $j$.
1. Let $\mathcal C$ and $\mathcal D$ be small categories. There is an isomorphism from $N(\mathcal D^{\mathcal C})$ to $\mathbf{Hom}(N\mathcal C,N\mathcal D)$ that sends a functor $F$ to $NF$ and a natural transformation $\alpha$ to the homotopy $h_\alpha$ of {prf:ref}`prop-natural-transformation-homotopy`(1). The rules $\mathcal C\mapsto N\mathcal C$, $F\mapsto NF$, and $\alpha\mapsto[h_\alpha]$ define a $2$-functor $\mathbf{Cat}\to\mathbf{QCat}_2$, and the functors $\mathbf{Cat}(\mathcal C,\mathcal D)\to\mathbf{QCat}_2(N\mathcal C,N\mathcal D)$ are isomorphisms.
1. The rules $X\mapsto hX$ and $f\mapsto hf$ and the rule that sends the class of a homotopy $h$ from $f$ to $g$ to the natural transformation $hf\Rightarrow hg$ with the components $[h(s_0x,\mathrm{id}_{[1]})]$, for $x\in X_0$, define a $2$-functor $\mathbf{QCat}_2\to\mathbf{Cat}$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-inner-fibration-function-complexes`(3) the function complex $\mathbf{Hom}(X,Y)$ is a quasicategory. So by {prf:ref}`thm-homotopy-category-inner-horns` every morphism of its homotopy category is the class of an edge, and $[k][h]=[l]$ if and only if there is a $2$-simplex $w$ of $\mathbf{Hom}(X,Y)$ with $d_2w=h$, $d_0w=k$, and $d_1w=l$. These are the conditions in the theorem. Two edges have the same class if and only if they are homotopic as maps $\Delta[1]\to\mathbf{Hom}(X,Y)$ relative to $\partial\Delta[1]$, by {prf:ref}`prop-homotopic-edges`. By {prf:ref}`thm-simplicial-exponential-law` the simplicial maps $\Delta[1]\times\Delta[1]\to\mathbf{Hom}(X,Y)$ correspond to the simplicial maps $X\times\Delta[1]\times\Delta[1]\to Y$. This gives the statement about homotopies relative to $X\times\partial\Delta[1]$.

(2) The nerves of categories are quasicategories by {prf:ref}`thm-nerve-inner-horns`. An $n$-simplex of $\mathbf{Hom}(N\mathcal C,N\mathcal D)$ is a simplicial map $N\mathcal C\times\Delta[n]\to N\mathcal D$. We have $\Delta[n]=N[n]$, and $N\mathcal C\times N[n]=N(\mathcal C\times[n])$ by the definition of the nerve. By {prf:ref}`thm-nerve-fully-faithful` the $n$-simplices correspond to the functors $G\colon\mathcal C\times[n]\to\mathcal D$, and hence to the functors $[n]\to\mathcal D^{\mathcal C}$, $i\mapsto G(-,i)$. This is compatible with the operators $\theta^*$, so we have an isomorphism $N(\mathcal D^{\mathcal C})\cong\mathbf{Hom}(N\mathcal C,N\mathcal D)$. On vertices it sends $F$ to $NF$. A natural transformation $\alpha\colon F\Rightarrow F'$, as an edge of $N(\mathcal D^{\mathcal C})$, corresponds to the functor $\mathcal C\times[1]\to\mathcal D$ that is $F$ on $\mathcal C\times\{0\}$ and $F'$ on $\mathcal C\times\{1\}$ and sends $(\varphi,0\to1)$ to $\alpha_yF(\varphi)$ for $\varphi\colon x\to y$. By the uniqueness in {prf:ref}`prop-natural-transformation-homotopy`(1) it corresponds to the homotopy $h_\alpha$. By {prf:ref}`cor-categories-reflective-in-simplicial-sets`(1) the category $h(N(\mathcal D^{\mathcal C}))$ is isomorphic to $\mathcal D^{\mathcal C}$, so $F\mapsto NF$ and $\alpha\mapsto[h_\alpha]$ give an isomorphism $\mathbf{Cat}(\mathcal C,\mathcal D)\to\mathbf{QCat}_2(N\mathcal C,N\mathcal D)$.

It remains to show that this is compatible with the composition of $2$-morphisms. Let $\beta\colon G\Rightarrow G'$ be a natural transformation of functors $\mathcal D\to\mathcal E$. By {prf:ref}`prop-simplicial-category-homotopy-2-category`(1) and {prf:ref}`prop-simplicial-category-examples`(2) the $2$-morphism $[h_\beta]*[h_\alpha]$ is the class of the homotopy $(x,\varphi)\mapsto h_\beta(h_\alpha(x,\varphi),\varphi)$ from $N(GF)$ to $N(G'F')$. By the first part of the proof it is of the form $h_\gamma$ with a natural transformation $\gamma\colon GF\Rightarrow G'F'$. For an object $c$ of $\mathcal C$ the component $\gamma_c$ is the edge

$$
h_\beta(h_\alpha(1_c,\mathrm{id}_{[1]}),\mathrm{id}_{[1]})=h_\beta(\alpha_c,\mathrm{id}_{[1]})=\beta_{F'c}\circ G(\alpha_c)=(\beta*\alpha)_c.
$$

So $\gamma=\beta*\alpha$.

(3) The evaluation is a simplicial map $X\times\mathbf{Hom}(X,Y)\to Y$. By {prf:ref}`thm-homotopy-category-products` it induces a functor $E\colon hX\times h(\mathbf{Hom}(X,Y))\to hY$, and hence a functor $h(\mathbf{Hom}(X,Y))\to(hY)^{hX}$. On objects it sends $f$ to the functor with $x\mapsto f(x)$ and $[e]\mapsto[f(e)]$, which is $hf$. It sends the class of an edge $h$ to the natural transformation whose component at $x$ is $E(1_x,[h])=[h(s_0x,\mathrm{id}_{[1]})]$. This gives the functors in (3). They are compatible with the composition and the identities of $1$-morphisms. Let $h$ be a homotopy from $f$ to $f'$, where $f,f'\colon X\to Y$, and $k$ a homotopy from $g$ to $g'$, where $g,g'\colon Y\to Z$. By {prf:ref}`prop-simplicial-category-examples`(2) the $2$-morphism $[k]*[h]$ is the class of the homotopy $(x,\varphi)\mapsto k(h(x,\varphi),\varphi)$. So its image has at $x$ the component $[k(e,\mathrm{id}_{[1]})]$ with $e=h(s_0x,\mathrm{id}_{[1]})$, an edge from $f(x)$ to $f'(x)$. This is the value of the functor $hY\times h(\mathbf{Hom}(Y,Z))\to hZ$ at the morphism $([e],[k])=(1_{f'(x)},[k])\circ([e],1_g)$. Therefore it is equal to

$$
[k(s_0f'(x),\mathrm{id}_{[1]})]\circ[g(e)],
$$

which by {prf:ref}`prop-2-category-whiskering`(2) is the component at $x$ of the composite of the natural transformations that belong to $[k]$ and $[h]$.
:::

## Equivalences of quasicategories

:::{prf:theorem} Equivalences of quasicategories
:label: thm-quasicategory-equivalences

Let $f\colon X\to Y$ be a simplicial map between quasicategories.

1. The map $f$ is an equivalence of quasicategories if and only if there are a simplicial map $g\colon Y\to X$ and isomorphisms from $gf$ to $\mathrm{id}_X$ in the quasicategory $\mathbf{Hom}(X,X)$ and from $fg$ to $\mathrm{id}_Y$ in the quasicategory $\mathbf{Hom}(Y,Y)$. This is the case if there are simplicial maps $g\colon Y\to X$, $H\colon X\times J\to X$, and $K\colon Y\times J\to Y$ such that $H$ restricts to $gf$ and $\mathrm{id}_X$ and $K$ restricts to $fg$ and $\mathrm{id}_Y$ over the vertices $0$ and $1$ of the nerve $J$ of the walking isomorphism.
1. If $f'\colon X\to Y$ is isomorphic to $f$ in $\mathbf{Hom}(X,Y)$ and $f$ is an equivalence, then so is $f'$. Let $f'\colon Y\to Z$ be a simplicial map to a quasicategory $Z$. If two of the maps $f$, $f'$, and $f'f$ are equivalences, then so is the third.
1. Let $f$ be an equivalence of quasicategories. Then the functor $hf\colon hX\to hY$ is an equivalence of categories, and for every simplicial set $K$ the map $\mathbf{Hom}(K,X)\to\mathbf{Hom}(K,Y)$ that is given by the composition with $f$ is an equivalence of quasicategories.
1. If $X$ and $Y$ are Kan complexes, then $f$ is an equivalence of quasicategories if and only if it is a homotopy equivalence of simplicial sets.
1. Let $F\colon\mathcal C\to\mathcal D$ be a functor between small categories. Then $NF$ is an equivalence of quasicategories if and only if $F$ is an equivalence of categories.

:::

:::{prf:proof}
(1) The function complexes $\mathbf{Hom}(X,X)$ and $\mathbf{Hom}(Y,Y)$ are quasicategories by {prf:ref}`thm-inner-fibration-function-complexes`(3). Two vertices of a quasicategory $Q$ are isomorphic objects of $hQ$ if and only if there is an isomorphism from one to the other in $Q$, because by {prf:ref}`thm-homotopy-category-inner-horns`(1) every morphism of $hQ$ is the class of an edge. This proves the first statement. By {prf:ref}`thm-simplicial-exponential-law` the map $H$ corresponds to a simplicial map $J\to\mathbf{Hom}(X,X)$, and by {prf:ref}`prop-walking-isomorphism`(3) the image of the edge $(0,1)$ is an isomorphism from $gf$ to $\mathrm{id}_X$. The same argument applies to $K$.

(2) This is {prf:ref}`thm-2-category-equivalences`(2).

(3) The first statement follows from {prf:ref}`thm-quasicategory-2-category`(3) and parts (3) and (4) of {prf:ref}`thm-2-category-equivalences`. Let $K$ be a simplicial set. For quasicategories $X$ and $Y$ the composition $\mathbf{Hom}(X,Y)\times\mathbf{Hom}(K,X)\to\mathbf{Hom}(K,Y)$ corresponds by {prf:ref}`thm-simplicial-exponential-law` to a simplicial map

$$
\mathbf{Hom}(X,Y)\longrightarrow\mathbf{Hom}(\mathbf{Hom}(K,X),\mathbf{Hom}(K,Y)),
$$

which sends a vertex $f$ to the composition with $f$. By the associativity of the composition these maps form a simplicial functor $X\mapsto\mathbf{Hom}(K,X)$ from the simplicial category of quasicategories to itself. By {prf:ref}`prop-simplicial-category-homotopy-2-category`(2) it gives a $2$-functor from $\mathbf{QCat}_2$ to itself, and this preserves equivalences by {prf:ref}`thm-2-category-equivalences`(3).

(4) Kan complexes are quasicategories by {prf:ref}`prop-quasicategory-properties`(2), and they form a locally Kan simplicial category by {prf:ref}`prop-simplicial-category-examples`(2). Its homotopy $2$-category is the part of $\mathbf{QCat}_2$ that consists of the Kan complexes and of all $1$-morphisms and $2$-morphisms between them. So the statement follows from {prf:ref}`prop-simplicial-category-homotopy-2-category`(3) and {prf:ref}`prop-simplicial-category-homotopy-examples`(1).

(5) The simplicial sets $N\mathcal C$ and $N\mathcal D$ are quasicategories by {prf:ref}`thm-nerve-inner-horns`. By {prf:ref}`thm-quasicategory-2-category`(2) the $2$-functor $N\colon\mathbf{Cat}\to\mathbf{QCat}_2$ gives isomorphisms of the categories of $1$-morphisms. So every quasi-inverse of $NF$ is of the form $NG$, and $NG\,NF\cong\mathrm{id}$ holds if and only if $GF\cong1_{\mathcal C}$. The same is true for $FG$. The claim follows from {prf:ref}`thm-2-category-equivalences`(4).
:::

:::{prf:proposition} Trivial fibrations between quasicategories
:label: prop-trivial-fibration-quasicategory-equivalence

Let $p\colon X\to Y$ be a trivial fibration between quasicategories. Then $p$ is an equivalence of quasicategories. More precisely, there are a simplicial map $s\colon Y\to X$ with $ps=\mathrm{id}_Y$ and an isomorphism $e$ from $sp$ to $\mathrm{id}_X$ in $\mathbf{Hom}(X,X)$ whose image in $\mathbf{Hom}(X,Y)$ is the degenerate edge of $p$.
:::

:::{prf:proof}
By {prf:ref}`prop-simplicial-monomorphisms-saturated`(2) every monomorphism has the left lifting property with respect to $p$. The monomorphism $\varnothing\to Y$ and the map $\mathrm{id}_Y$ give $s$ with $ps=\mathrm{id}_Y$. The simplicial subset $P$ of $J$ that is generated by the vertices $0$ and $1$ is the coproduct of two copies of $\Delta[0]$. The simplicial map $X\times P\to X$ that is $sp$ on $X\times\{0\}$ and $\mathrm{id}_X$ on $X\times\{1\}$ and the composite $X\times J\to X\to Y$ of the projection and $p$ agree after composition with $p$, since $psp=p$. So there is a simplicial map $H\colon X\times J\to X$ that extends the first map such that $pH$ is the second map. By {prf:ref}`thm-simplicial-exponential-law` and {prf:ref}`prop-walking-isomorphism`(3) the restriction of $H$ to the edge $(0,1)$ of $J$ is an isomorphism $e$ in $\mathbf{Hom}(X,X)$ from $sp$ to $\mathrm{id}_X$. Its composite with $p$ is the map $(x,\varphi)\mapsto p(x)$, which is the degenerate edge of $p$. Since $ps=\mathrm{id}_Y$, the map $p$ is an equivalence by {prf:ref}`thm-quasicategory-equivalences`(1).
:::

By {prf:ref}`thm-inner-fibration-function-complexes`(3) this applies to the restriction $\mathbf{Hom}(B,X)\to\mathbf{Hom}(A,X)$ for every quasicategory $X$ and every inner anodyne extension $A\to B$.

% history

Joyal introduced a $2$-category of simplicial sets with the hom-categories $h(\mathbf{Hom}(X,Y))$
and used its equivalences and adjunctions to define those of quasicategories (Sections 1.3 and 1.5
of {cite}`Joyal2008`). Riehl and Verity developed the theory of quasicategories within this
$2$-category. They showed that its equivalences are the weak equivalences between quasicategories
in the model structure of Joyal (Proposition 3.2.9 of {cite}`RiehlVerity2015`), and later they
extended the method to other models of $\infty$-categories. In their account the introduction of
the homotopy $2$-category of quasicategories is credited to Joyal (Section 1.4 of
{cite}`RiehlVerity2022`). An introduction to this $2$-category is contained in Riehl's book
(Section 18.1 of {cite}`Riehl2014`). Cisinski defines the equivalences by natural transformations
that are invertible at every object, and shows that they are the homotopy equivalences with
respect to the nerve of the walking isomorphism (Definition 1.6.10 and Remark 3.6.5 of
{cite}`Cisinski2019`). Lurie treats the equivalences of quasicategories and their homotopy
$2$-category in Section 4.5.1 of {cite}`Kerodon`.

The second condition in {prf:ref}`thm-quasicategory-equivalences`(1) is also necessary, because
every isomorphism in a quasicategory extends to a map from $J$ (Corollary 1.1.16 of
{cite}`RiehlVerity2022`). Moreover a $2$-morphism of $\mathbf{QCat}_2$ is an isomorphism if and
only if its components at all objects are isomorphisms (Observation 3.2.3 of
{cite}`RiehlVerity2015`).

% formalisation-note

In Mathlib, the $2$-category of quasicategories is constructed by Emily Riehl in `Quasicategory/StrictBicategory.lean` of the folder `AlgebraicTopology`. The function complexes are turned into categories by the functor $h$, and the result is an instance of a strict bicategory. The equivalences of quasicategories and the comparison with the $2$-category of categories are not formalised there.
