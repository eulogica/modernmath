(sec-bicategories)=
# Bicategories

A bicategory is a $2$-category in which the composition is associative only up to coherent isomorphism. For example, rings, bimodules, and homomorphisms of bimodules form a bicategory, whose composition is the tensor product of bimodules.

Many compositions are defined by a universal property, and then the associativity cannot be an equation. The tensor product of bimodules, the composition of spans by a fibre product, and the composition of profunctors are of this kind. A bicategory with one object is the same thing as a monoidal category, so the subject also generalises the theory of tensor products. The associativity and unit isomorphisms are part of the structure, and they satisfy two axioms, from which all other
compatibilities follow.

This page contains the following statements.

* {prf:ref}`def-bicategory` introduces bicategories.
* {prf:ref}`prop-bicategory-composition-functors` describes the functors given by composition, and {prf:ref}`thm-bicategory-unit-coherence` contains the further compatibilities of the unit isomorphisms.
* {prf:ref}`prop-strict-and-locally-discrete-bicategories` identifies $2$-categories and categories with special bicategories.
* {prf:ref}`prop-bicategories-and-monoidal-categories` treats bicategories with one object.
* {prf:ref}`def-opposite-bicategory` introduces the two kinds of opposites, products, and full sub-bicategories, and {prf:ref}`prop-bicategory-constructions` shows that they are bicategories.
* {prf:ref}`ex-bicategories` contains the bicategory of bimodules.

In what follows, the composition in all diagrams of $1$-morphisms is written from right to left, and $\beta\alpha$ is the composite of $2$-morphisms $\alpha\colon f\Rightarrow f'$ and $\beta\colon f'\Rightarrow f''$.

## The definition and first consequences

:::{prf:definition} Bicategory
:label: def-bicategory

A *bicategory* $\mathcal B$ consists of a class of objects, of a category $\mathcal B(x,y)$ for any two objects $x$ and $y$, of an object $1_x$ of $\mathcal B(x,x)$ for every object $x$, of functors

$$
\mathcal B(y,z)\times\mathcal B(x,y)\to\mathcal B(x,z),\qquad(g,f)\mapsto gf,\quad(\beta,\alpha)\mapsto\beta*\alpha,
$$

for any three objects, and of natural isomorphisms

$$
a_{h,g,f}\colon(hg)f\Rightarrow h(gf),\qquad l_f\colon1_yf\Rightarrow f,\qquad r_f\colon f1_x\Rightarrow f
$$

for $f\colon x\to y$, $g\colon y\to z$, and $h\colon z\to w$. As in a $2$-category, the objects $f$ of $\mathcal B(x,y)$ are the *$1$-morphisms* $x\to y$, and the morphisms of $\mathcal B(x,y)$ are the *$2$-morphisms*. We write $g\alpha=1_g*\alpha$ and $\beta f=\beta*1_f$. The isomorphisms $a$ are called the *associators*, and $l$ and $r$ the *left and right unitors*. It is required that

$$
\begin{aligned}
(k\,a_{h,g,f})\,a_{k,hg,f}\,(a_{k,h,g}\,f)&=a_{k,h,gf}\,a_{kh,g,f},\\
(g\,l_f)\,a_{g,1_y,f}&=r_g\,f
\end{aligned}
$$

for all $1$-morphisms $f\colon x\to y$, $g\colon y\to z$, $h\colon z\to w$, and $k\colon w\to v$. The two axioms are called the *pentagon* and the *triangle* identity.
:::

The naturality of $a$, $l$, and $r$ means that

$$
a\,\bigl((\gamma*\beta)*\alpha\bigr)=\bigl(\gamma*(\beta*\alpha)\bigr)\,a,\qquad l\,(1_y\alpha)=\alpha\,l,\qquad r\,(\alpha1_x)=\alpha\,r
$$

for $2$-morphisms $\alpha$, $\beta$, and $\gamma$, where the indices are omitted.

:::{prf:proposition} Composition with 1-morphisms
:label: prop-bicategory-composition-functors

Let $\mathcal B$ be a bicategory.

1. For $2$-morphisms $\alpha\colon f\Rightarrow f'$ and $\alpha'\colon f'\Rightarrow f''$ of $\mathcal B(x,y)$ and $\beta\colon g\Rightarrow g'$ and $\beta'\colon g'\Rightarrow g''$ of $\mathcal B(y,z)$ we have

   $$
   (\beta'\beta)*(\alpha'\alpha)=(\beta'*\alpha')(\beta*\alpha),\qquad\beta*\alpha=(\beta f')(g\alpha)=(g'\alpha)(\beta f).
   $$

   If $\alpha$ and $\beta$ are isomorphisms, then so is $\beta*\alpha$.
1. Let $w$ be an object. A $1$-morphism $f\colon x\to y$ gives functors $f_*\colon\mathcal B(w,x)\to\mathcal B(w,y)$, $u\mapsto fu$, and $f^*\colon\mathcal B(y,w)\to\mathcal B(x,w)$, $u\mapsto uf$. For $1$-morphisms $g\colon y\to z$ and $h\colon w\to w'$ there are natural isomorphisms

   $$
   (gf)_*\cong g_*f_*,\quad(gf)^*\cong f^*g^*,\quad h_*f^*\cong f^*h_*,\quad(1_x)_*\cong1,\quad(1_x)^*\cong1
   $$

   given by the associators and the unitors.
1. The functors $(1_x)_*$ and $(1_x)^*$ are fully faithful. In particular $1_y\alpha=1_y\alpha'$ implies $\alpha=\alpha'$, and $\alpha1_x=\alpha'1_x$ implies $\alpha=\alpha'$, for $\alpha,\alpha'\colon f\Rightarrow f'$ in $\mathcal B(x,y)$.

:::

:::{prf:proof}
(1) The equations say that the composition is a functor on $\mathcal B(y,z)\times\mathcal B(x,y)$, applied to the composites of $(\beta,\alpha)$ and $(\beta',\alpha')$ and to $(\beta,\alpha)=(\beta,1)(1,\alpha)=(1,\alpha)(\beta,1)$. Functors preserve isomorphisms.

(2) These are the restrictions of the composition functors to one variable. The naturality of $a$ in its last, first, and middle variable gives the first three isomorphisms, and the naturality of $l$ and $r$ the last two.

(3) A functor that is isomorphic to an identity functor is an equivalence, and hence fully faithful by {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:theorem} Coherence of the unitors
:label: thm-bicategory-unit-coherence

Let $f\colon x\to y$ and $g\colon y\to z$ be $1$-morphisms of a bicategory. Then

$$
l_g\,f=l_{gf}\,a_{1_z,g,f},\qquad g\,r_f=r_{gf}\,a_{g,f,1_x}^{-1},\qquad l_{1_x}=r_{1_x}.
$$

:::

:::{prf:proof}
We write $1$ for $1_z$. The triangle identity for $1,g$ and for $1,gf$, the pentagon identity for $1,1,g,f$, and the naturality of $a$ give

$$
\begin{aligned}
(1\,l_{gf})(1\,a_{1,g,f})\,a_{1,1g,f}\,(a_{1,1,g}f)&=(1\,l_{gf})\,a_{1,1,gf}\,a_{11,g,f}=\bigl(r_1(gf)\bigr)\,a_{11,g,f}\\
&=a_{1,g,f}\,\bigl((r_1g)f\bigr)=a_{1,g,f}\,\bigl((1\,l_g)f\bigr)(a_{1,1,g}f)\\
&=\bigl(1(l_gf)\bigr)\,a_{1,1g,f}\,(a_{1,1,g}f).
\end{aligned}
$$

The last two factors are isomorphisms, so $1(l_{gf}\,a_{1,g,f})=1(l_gf)$. The first equation follows from {prf:ref}`prop-bicategory-composition-functors`(3).

For the second equation we write $1$ for $1_x$ and use the pentagon identity for $g,f,1,1$ in the form $a_{gf,1,1}=a_{g,f,11}^{-1}\,(g\,a_{f,1,1})\,a_{g,f1,1}\,(a_{g,f,1}1)$. We compose with $(gf)l_1$ and obtain

$$
\begin{aligned}
r_{gf}1&=\bigl((gf)l_1\bigr)\,a_{gf,1,1}=a_{g,f,1}^{-1}\,\bigl(g(f\,l_1)\bigr)(g\,a_{f,1,1})\,a_{g,f1,1}\,(a_{g,f,1}1)\\
&=a_{g,f,1}^{-1}\,\bigl(g(r_f1)\bigr)\,a_{g,f1,1}\,(a_{g,f,1}1)=\bigl((g\,r_f)1\bigr)(a_{g,f,1}1).
\end{aligned}
$$

So $r_{gf}=(g\,r_f)\,a_{g,f,1}$ by {prf:ref}`prop-bicategory-composition-functors`(3).

For the last equation let $1=1_x$. The naturality of $l$ for the $2$-morphism $l_1\colon11\Rightarrow1$ gives $l_1(1\,l_1)=l_1l_{11}$, so that $1\,l_1=l_{11}$. By the first equation and the triangle identity,

$$
l_1\,1=l_{11}\,a_{1,1,1}=(1\,l_1)\,a_{1,1,1}=r_1\,1,
$$

and hence $l_1=r_1$.
:::

## Special bicategories

:::{prf:proposition} 2-categories and categories as bicategories
:label: prop-strict-and-locally-discrete-bicategories

1. A $2$-category is the same thing as a bicategory in which $(hg)f=h(gf)$, $1_yf=f$, and $f1_x=f$ for all $1$-morphisms, and in which all associators and unitors are identities.
1. Let $\mathcal C$ be a category. The objects of $\mathcal C$ and the sets $\mathcal C(x,y)$, regarded as categories with only identity morphisms, form a $2$-category. Every bicategory in which all $2$-morphisms are identities is of this form for a unique category $\mathcal C$. It is called a *locally discrete* bicategory.

:::

:::{prf:proof}
(1) In such a bicategory the pentagon and the triangle identity are equations between identities. The naturality of $a$, $l$, and $r$ consists of the equations for $2$-morphisms in {prf:ref}`def-strict-2-category`.

(2) If all $2$-morphisms are identities, then the associators and unitors are identities. So the bicategory is a $2$-category, whose $1$-morphisms form a category, and its $2$-morphisms contain no further data.
:::

A category is regarded as a locally discrete bicategory without a change of notation. The next proposition uses monoidal functors in the sense of {prf:ref}`def-strong-monoidal-functor`.

:::{prf:proposition} Bicategories with one object
:label: prop-bicategories-and-monoidal-categories

1. For an object $x$ of a bicategory $\mathcal B$ the category $\mathcal B(x,x)$ is a monoidal category with the tensor product $g\otimes f=gf$, the unit $1_x$, and the isomorphisms $a$, $l$, and $r$ as associator and unitors.
1. Let $\mathcal C$ be a monoidal category. There is a bicategory $\Sigma\mathcal C$ with one object $*$ in which $\Sigma\mathcal C(*,*)$ is $\mathcal C$, the composite of $X$ and $Y$ is $Y\otimes X$, the identity is $I$, and the associator and the unitors are those of $\mathcal C$. Every bicategory with one object is of this form for a unique monoidal category, and the monoidal category in (1) for the object $*$ of $\Sigma\mathcal C$ is $\mathcal C$.

:::

:::{prf:proof}
The data and the axioms in {prf:ref}`def-bicategory` for the $1$-morphisms $x\to x$ and the $2$-morphisms between them are the data and the axioms in {prf:ref}`def-monoidal-category`.
:::

In particular {prf:ref}`thm-bicategory-unit-coherence` holds for monoidal categories. For the $2$-category $\mathbf{Cat}$ and a small category $\mathcal C$, the monoidal category in (1) is the category of endofunctors of $\mathcal C$ with the composition as tensor product.

## Constructions

:::{prf:definition} Opposites, products, and full sub-bicategories
:label: def-opposite-bicategory

Let $\mathcal B$ and $\mathcal C$ be bicategories.

1. The *opposite bicategory* $\mathcal B^{\mathrm{op}}$ has the objects of $\mathcal B$ and the categories $\mathcal B^{\mathrm{op}}(x,y)=\mathcal B(y,x)$. The composite of $f$ in $\mathcal B(y,x)$ and $g$ in $\mathcal B(z,y)$ is $fg$. The associators are the inverses of those of $\mathcal B$, and the left and right unitors are $r$ and $l$.
1. The *co-opposite bicategory* $\mathcal B^{\mathrm{co}}$ has the objects and the $1$-morphisms of $\mathcal B$ and the categories $\mathcal B^{\mathrm{co}}(x,y)=\mathcal B(x,y)^{\mathrm{op}}$. The associators and unitors are the inverses of those of $\mathcal B$.
1. The *product* $\mathcal B\times\mathcal C$ has the pairs of objects as objects and the categories $\mathcal B(x,x')\times\mathcal C(y,y')$, with composition, associators, and unitors formed in each component.
1. Let $i$ be a map from a class $X$ to the class of objects of $\mathcal B$. The bicategory *induced* by $i$ has the elements of $X$ as objects and the categories $\mathcal B(ix,iy)$, with the composition, the identities, the associators, and the unitors of $\mathcal B$. If $i$ is the inclusion of a class of objects, then it is called a *full sub-bicategory* of $\mathcal B$.

:::

:::{prf:proposition} Opposites, products, and full sub-bicategories
:label: prop-bicategory-constructions

The data in {prf:ref}`def-opposite-bicategory` are bicategories. They are $2$-categories if $\mathcal B$ and $\mathcal C$ are $2$-categories. We have $(\mathcal B^{\mathrm{op}})^{\mathrm{op}}=\mathcal B$, $(\mathcal B^{\mathrm{co}})^{\mathrm{co}}=\mathcal B$, and $(\mathcal B^{\mathrm{op}})^{\mathrm{co}}=(\mathcal B^{\mathrm{co}})^{\mathrm{op}}$. For a category, regarded as a locally discrete bicategory, $\mathcal B^{\mathrm{op}}$ is the opposite category and $\mathcal B^{\mathrm{co}}=\mathcal B$.
:::

:::{prf:proof}
For $\mathcal B^{\mathrm{op}}$ the pentagon identity is the equation of the inverses of both sides of the pentagon identity of $\mathcal B$ for the $1$-morphisms in the reverse order. The triangle identity for $f$ in $\mathcal B(y,x)$ and $g$ in $\mathcal B(z,y)$ is $(r_fg)\,a_{f,1,g}^{-1}=f\,l_g$, which is the triangle identity of $\mathcal B$. For $\mathcal B^{\mathrm{co}}$ both axioms are the equations of the inverses of the two sides of the axioms of $\mathcal B$. For products and induced bicategories the axioms are those of $\mathcal B$ and $\mathcal C$. The other statements are clear.
:::

:::{prf:example} Bimodules
:label: ex-bicategories

Rings are the objects of a bicategory in which the $1$-morphisms $R\to S$ are the $(S,R)$-bimodules and the $2$-morphisms are the homomorphisms of bimodules. The composite of an $(S,R)$-bimodule $M$ and a $(T,S)$-bimodule $N$ is the $(T,R)$-bimodule $N\otimes_SM$, and the identity of $R$ is the bimodule $R$. The associators are the isomorphisms $(P\otimes_TN)\otimes_SM\cong P\otimes_T(N\otimes_SM)$, and the unitors are $S\otimes_SM\cong M$ and $M\otimes_RR\cong M$. The axioms hold because both sides agree on the elements $p\otimes n\otimes m$. For a commutative ring $R$, the $1$-morphisms $R\to R$ on which the two
actions of $R$ agree form the monoidal category of $R$-modules. This bicategory is not a $2$-category, since the tensor products $(P\otimes_TN)\otimes_SM$ and $P\otimes_T(N\otimes_SM)$ are isomorphic and not equal.
:::

% history

Bicategories were introduced by Bénabou in 1967 {cite:p}`Benabou1967`, as Leinster's notes and Johnson and Yau report (Section 0 of {cite}`Leinster1998`) (Notes 2.7 of {cite}`JohnsonYau2020`). Kelly proved the analogues of the formulas in {prf:ref}`thm-bicategory-unit-coherence` for monoidal categories, and the proofs of Johnson and Yau are adapted from these proofs (Notes 2.7 of {cite}`JohnsonYau2020`). The definitions here agree with those of Johnson and Yau and of Leinster, who writes the associator in the same direction (Section 1.0 of {cite}`Leinster1998`).

% formalisation-note

In Mathlib, bicategories are defined by Yuma Mizuno in `Mathlib/CategoryTheory/Bicategory/Basic.lean`. The composite of $f\colon x\to y$ and $g\colon y\to z$ is written in the order of the diagram there, so the associator of Mathlib is the inverse of the one on this page. Other files in the same directory contain the special
bicategories and constructions of this page, except for $\mathcal B^{\mathrm{co}}$. The bicategory of bimodules is by Kim Morrison and Oleksandr Manzyuk in `Mathlib/CategoryTheory/Monoidal/Bimod.lean`.
