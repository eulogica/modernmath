(sec-markov-categories)=
# Copy-discard categories and Markov categories

A copy-discard category is a symmetric monoidal category in which every object can be copied and discarded, and a Markov category is one in which discarding the output of a morphism is the same as discarding its input. The morphisms of a Markov category are regarded as maps with random values. The main example has measurable spaces as objects and probability kernels as morphisms.

The morphisms that are compatible with copying are called deterministic. They form a Cartesian monoidal category, and a Markov category is Cartesian exactly when all its morphisms are deterministic. In a positive Markov category, such as that of probability kernels, every isomorphism is deterministic.

This page contains the following statements.

* {prf:ref}`def-markov-category` introduces copy-discard categories and Markov categories, and {prf:ref}`prop-markov-categories-basic` contains the characterisation by a terminal unit object and the marginals.
* {prf:ref}`def-deterministic-morphism` introduces deterministic morphisms, and {prf:ref}`thm-deterministic-morphisms` shows that they form a Cartesian monoidal category.
* {prf:ref}`cor-cartesian-markov-categories` characterises Cartesian monoidal categories among Markov categories.
* {prf:ref}`def-positive-markov-category` introduces positive Markov categories, and {prf:ref}`thm-positive-markov-categories` contains their properties.
* {prf:ref}`ex-markov-categories` contains stochastic matrices, probability kernels, and partial functions.

In what follows, $\mathcal C$ is a symmetric monoidal category with the symmetry $c$ and the unit object $I$. We omit the associators and unitors from most formulas, as is allowed by {prf:ref}`cor-omission-of-associators`.

## Copying and discarding

:::{prf:definition} Copy-discard category, Markov category
:label: def-markov-category

A *copy-discard category* is a symmetric monoidal category $\mathcal C$ with a structure of a cocommutative comonoid on every object $X$, with the comultiplication $\mathrm{copy}_X\colon X\to X\otimes X$ and the counit $\mathrm{del}_X\colon X\to I$, such that

$$
\begin{gathered}
\mathrm{copy}_{X\otimes Y}=(1_X\otimes c_{X,Y}\otimes1_Y)(\mathrm{copy}_X\otimes\mathrm{copy}_Y),\qquad\mathrm{del}_{X\otimes Y}=\mathrm{del}_X\otimes\mathrm{del}_Y,\\
\mathrm{copy}_I=\lambda_I^{-1},\qquad\mathrm{del}_I=1_I
\end{gathered}
$$

for all objects $X$ and $Y$. It is a *Markov category* if moreover $\mathrm{del}_Y\,f=\mathrm{del}_X$ for every morphism $f\colon X\to Y$.
:::

The equations say that the comonoids on $X\otimes Y$ and on $I$ are the tensor product of comonoids of {prf:ref}`thm-tensor-product-of-monoid-objects` and the trivial comonoid.

:::{prf:proposition} Unit object and marginals
:label: prop-markov-categories-basic

1. A copy-discard category is a Markov category if and only if $I$ is a terminal object, that is, if and only if the monoidal category is semicartesian.
1. Let $\mathcal C$ be a Markov category, and let $f\colon X\to Y$ and $g\colon X\to Z$ be morphisms. The morphism $h=(f\otimes g)\,\mathrm{copy}_X\colon X\to Y\otimes Z$ satisfies $p\,h=f$ and $q\,h=g$, where $p=1_Y\otimes\mathrm{del}_Z$ and $q=\mathrm{del}_Y\otimes1_Z$ are the projections of the semicartesian category.

:::

:::{prf:proof}
(1) If $I$ is terminal, then $\mathrm{del}_Yf$ and $\mathrm{del}_X$ are equal, since both are morphisms to $I$. Conversely, let $\mathcal C$ be a Markov category. Every morphism $f\colon X\to I$ satisfies $f=1_If=\mathrm{del}_If=\mathrm{del}_X$.

(2) We have $ph=(f\otimes\mathrm{del}_Zg)\,\mathrm{copy}_X=(f\otimes\mathrm{del}_X)\,\mathrm{copy}_X=f(1_X\otimes\mathrm{del}_X)\,\mathrm{copy}_X=f$, and similarly $qh=g$.
:::

The composites $ph$ and $qh$ are called the *marginals* of a morphism $h\colon X\to Y\otimes Z$. In general a morphism is not determined by its marginals.

:::{prf:definition} Deterministic morphism
:label: def-deterministic-morphism

A morphism $f\colon X\to Y$ of a copy-discard category is *deterministic* if it is a homomorphism of comonoids, that is, if

$$
\mathrm{copy}_Y\,f=(f\otimes f)\,\mathrm{copy}_X,\qquad\mathrm{del}_Y\,f=\mathrm{del}_X.
$$

In a Markov category the second equation always holds.
:::

:::{prf:theorem} The category of deterministic morphisms
:label: thm-deterministic-morphisms

Let $\mathcal C$ be a copy-discard category.

1. The deterministic morphisms contain the identities, the structural isomorphisms $\alpha$, $\lambda$, and $\rho$, the symmetry, and the morphisms $\mathrm{copy}_X$ and $\mathrm{del}_X$. They are closed under composition, tensor products, and inverses.
1. The objects of $\mathcal C$ and the deterministic morphisms form a Cartesian monoidal category $\mathcal C_{\mathrm{det}}$ with the tensor product of $\mathcal C$.
1. Let $f\colon X\to Y$ be deterministic and an epimorphism, and let $g\colon Y\to Z$ be a morphism such that $gf$ is deterministic. Then $g$ is deterministic.
1. Let $\mathcal D$ be a subcategory of $\mathcal C$ that contains all objects, the structural isomorphisms and their inverses, the symmetry, and all morphisms $\mathrm{copy}_X$ and $\mathrm{del}_X$, and that is closed under tensor products. Then $\mathcal D$ is a copy-discard category, and it is a Markov category if $\mathcal C$ is one.

:::

:::{prf:proof}
(1) Composites and inverses of homomorphisms of comonoids are homomorphisms. By {prf:ref}`thm-tensor-product-of-monoid-objects` for comonoids the tensor product makes the category of comonoids in $\mathcal C$ a symmetric monoidal category with the structural isomorphisms and the symmetry of $\mathcal C$. The comonoids on $X\otimes Y$ and on $I$ are those of this monoidal category. So tensor products of deterministic morphisms, the structural isomorphisms, and the symmetry are deterministic. The morphism $\mathrm{del}_X$ is a homomorphism by {prf:ref}`prop-monoid-objects-basic`(3) for $\mathcal C^{\mathrm{op}}$. The morphism $\mathrm{copy}_X$ is a homomorphism by {prf:ref}`thm-eckmann-hilton-for-monoids` for $\mathcal C^{\mathrm{op}}$, since the comonoid $X$ is cocommutative.

(2) By (1) $\mathcal C_{\mathrm{det}}$ is a symmetric monoidal category in which every object is a comonoid and every morphism is a homomorphism of comonoids. So it is Cartesian by {prf:ref}`thm-cartesian-categories-and-comonoids`.

(3) We have $\mathrm{copy}_Z\,gf=(gf\otimes gf)\,\mathrm{copy}_X=(g\otimes g)(f\otimes f)\,\mathrm{copy}_X=(g\otimes g)\,\mathrm{copy}_Y\,f$ and $\mathrm{del}_Z\,gf=\mathrm{del}_X=\mathrm{del}_Y\,f$. Since $f$ is an epimorphism, $g$ is deterministic.

(4) All equations of {prf:ref}`def-markov-category` hold in $\mathcal D$, because they hold in $\mathcal C$.
:::

:::{prf:corollary} Cartesian monoidal categories as Markov categories
:label: cor-cartesian-markov-categories

A Cartesian monoidal category has exactly one structure of a copy-discard category. It is a Markov category in which every morphism is deterministic. Conversely, if every morphism of a copy-discard category is deterministic, then the monoidal category is Cartesian.
:::

:::{prf:proof}
By {prf:ref}`prop-cartesian-monoidal-categories-basic`(3) a Cartesian monoidal category has exactly one symmetry. By {prf:ref}`thm-comonoids-in-cartesian-categories` every object has exactly one structure of a comonoid, this comonoid is cocommutative, and every morphism is a homomorphism. The equations of {prf:ref}`def-markov-category` hold, because both sides are structures of a comonoid on the same object. The converse is {prf:ref}`thm-deterministic-morphisms`(2).
:::

## Positive Markov categories

:::{prf:definition} Positive Markov category
:label: def-positive-markov-category

A Markov category $\mathcal C$ is *positive* if for all morphisms $f\colon X\to Y$ and $g\colon Y\to Z$ for which $gf$ is deterministic we have

$$
(g\otimes1_Y)\,\mathrm{copy}_Y\,f=(gf\otimes f)\,\mathrm{copy}_X.
$$

:::

The left side describes the joint distribution of the final result and of the intermediate result $y$ of a process in two steps. The condition says that if the final result does not depend on chance, then it is independent of the intermediate result.

:::{prf:theorem} Properties of positive Markov categories
:label: thm-positive-markov-categories

Let $\mathcal C$ be a positive Markov category.

1. Every isomorphism of $\mathcal C$ is deterministic.
1. The comonoid $(\mathrm{copy}_X,\mathrm{del}_X)$ is the only structure of a comonoid on the object $X$.
1. Let $f\colon X\to Y$ be an epimorphism, and let $g\colon Y\to Z$ be a morphism such that $gf$ is deterministic. Then $g$ is deterministic.

:::

:::{prf:proof}
(1) Let $f\colon X\to Y$ be an isomorphism with the inverse $g$. Since $gf=1_X$ is deterministic, $(g\otimes1_Y)\,\mathrm{copy}_Y\,f=(1_X\otimes f)\,\mathrm{copy}_X$. Composition with $f\otimes1_Y$ gives $\mathrm{copy}_Y\,f=(f\otimes f)\,\mathrm{copy}_X$.

(2) Let $(\Delta,\epsilon)$ be a structure of a comonoid on $X$. Since $I$ is terminal, $\epsilon=\mathrm{del}_X$. Let $f=\Delta\colon X\to X\otimes X$ and $g=1_X\otimes\mathrm{del}_X\colon X\otimes X\to X$. Then $gf=1_X$, and the condition of positivity says that

$$
(g\otimes1_{X\otimes X})\,\mathrm{copy}_{X\otimes X}\,\Delta=(1_X\otimes\Delta)\,\mathrm{copy}_X.
$$

By the formula for $\mathrm{copy}_{X\otimes X}$ the left side is $(\mathrm{copy}_X\otimes1_X)\,\Delta$. We compose both sides with $1_X\otimes\mathrm{del}_X\otimes1_X$. The left side becomes $\Delta$, because $(1_X\otimes\mathrm{del}_X)\,\mathrm{copy}_X=1_X$. The right side becomes $\mathrm{copy}_X$, because $(\mathrm{del}_X\otimes1_X)\,\Delta=1_X$.

(3) By positivity

$$
\begin{aligned}
(g\otimes g)\,\mathrm{copy}_Y\,f&=(1_Z\otimes g)(g\otimes1_Y)\,\mathrm{copy}_Y\,f\\
&=(1_Z\otimes g)(gf\otimes f)\,\mathrm{copy}_X\\
&=(gf\otimes gf)\,\mathrm{copy}_X=\mathrm{copy}_Z\,gf.
\end{aligned}
$$

Since $f$ is an epimorphism, $(g\otimes g)\,\mathrm{copy}_Y=\mathrm{copy}_Z\,g$.
:::

:::{prf:example} Stochastic matrices, kernels, partial functions
:label: ex-markov-categories

1. The category $\mathrm{FinStoch}$ has the finite sets as objects. A morphism $f\colon X\to Y$ is a matrix $(f(y|x))_{x\in X,\,y\in Y}$ with entries in $[0,1]$ and with $\sum_yf(y|x)=1$ for all $x$, and the composite is $(gf)(z|x)=\sum_yg(z|y)f(y|x)$. With the tensor product $X\otimes Y=X\times Y$ and $(f\otimes g)(y,y'|x,x')=f(y|x)g(y'|x')$ and with the matrices of the maps $x\mapsto(x,x)$ and $X\to\{*\}$ it is a Markov category. A morphism is deterministic if and only if $f(y|x)f(y'|x)=0$ for $y\neq y'$ and $f(y|x)^2=f(y|x)$, that is, if it is the matrix of a map.
1. The category $\mathrm{Stoch}$ has the measurable spaces as objects and the probability kernels of {prf:ref}`def-transition-kernel` as morphisms, with the composites of {prf:ref}`def-composition-of-kernels`. It is a category by {prf:ref}`prop-composition-of-kernels`. The tensor product of $\kappa\colon X\to Y$ and $\lambda\colon X'\to Y'$ is the kernel with $(x,x')\mapsto\kappa(x)\otimes\lambda(x')$ from $X\times X'$ to $Y\times Y'$. The structural isomorphisms, $\mathrm{copy}_X$, and $\mathrm{del}_X$ are the deterministic kernels of the corresponding measurable maps. The equations of a Markov category hold for the measures of the products $B\times B'$ of measurable sets, and these values determine a finite measure on the product. A kernel $\kappa$ is deterministic in the sense of {prf:ref}`def-deterministic-morphism` if and only if $\kappa(x)(B)\kappa(x)(B')=\kappa(x)(B\cap B')$ for all $x$, $B$, and $B'$, that is, by {prf:ref}`thm-deterministic-kernels`(1), if all measures $\kappa(x)$ have only the values $0$ and $1$.
1. The categories $\mathrm{Stoch}$ and $\mathrm{FinStoch}$ are positive. Let $\kappa\colon X\to Y$ and $\lambda\colon Y\to Z$ be probability kernels such that $\lambda\bullet\kappa$ is deterministic. The condition is that

   $$
   \int_B\lambda(y)(C)\,d\kappa(x)(y)=\kappa(x)(B)\int_Y\lambda(y)(C)\,d\kappa(x)(y)
   $$

   for all $x$ and all measurable sets $B\subseteq Y$ and $C\subseteq Z$. This is {prf:ref}`thm-deterministic-kernels`(3). The statement on $\mathrm{FinStoch}$ is the case of finite sets in which all subsets are measurable.
1. Let $\mathrm{FinStoch}_\pm$ be defined as $\mathrm{FinStoch}$, but with arbitrary real numbers as entries. This is a Markov category, and it is not positive. For example, the matrix with the rows $(2,-1)$ and $(-1,2)$ is invertible, and its inverse has the rows $(2/3,1/3)$ and $(1/3,2/3)$. So it is an isomorphism, but it is not deterministic.
1. The category of sets and partial functions with the tensor product $X\times Y$, with the diagonal maps, and with the maps to a set with one element is a copy-discard category. Here $f\otimes g$ is defined at $(x,y)$ if $f$ is defined at $x$ and $g$ at $y$. The equation $\mathrm{copy}_Y\,f=(f\otimes f)\,\mathrm{copy}_X$ holds for all partial functions $f$, and $\mathrm{del}_Y\,f=\mathrm{del}_X$ holds if and only if $f$ is defined everywhere. So it is not a Markov category.

:::

% history

Cho and Jacobs introduce copy-discard categories with the name CD-categories and use those with a terminal unit object, which they call affine, for a treatment of disintegration and Bayesian inversion of probability kernels by diagrams (Sections 2 and 3 of {cite}`ChoJacobs2019`). Fritz introduces the name Markov category, develops the theory with a view to conditional independence and sufficient statistics, and discusses earlier work, in which such categories had been studied by Golubtsov (Section 2 and Definition 10.1 of {cite}`Fritz2020`). The stochastic matrices and the kernels are the main examples there, and the matrices with negative entries are the example of a Markov category that is not positive (Example 11.27 of {cite}`Fritz2020`). The characterisation of functions among relations by the compatibility with copies is attributed there to Carboni and Walters (Definition 10.1 of {cite}`Fritz2020`).

% formalisation-note

In Mathlib, copy-discard categories and deterministic morphisms are in the folder `Mathlib/CategoryTheory/CopyDiscardCategory`, and Markov categories are in the folder `Mathlib/CategoryTheory/MarkovCategory`, by Jacob Reinhold and Gaëtan Serré. The categories of s-finite kernels and of Markov kernels are by Gaëtan Serré in the folder `Mathlib/Probability/Kernel/Category`. Of {prf:ref}`prop-markov-categories-basic` the links cover only the statement that the unit object of a Markov category is terminal, of {prf:ref}`thm-deterministic-morphisms` only the copy-discard categories in (4), and of {prf:ref}`cor-cartesian-markov-categories` neither the uniqueness nor the converse. They do not cover the parts (2) and (3) of {prf:ref}`thm-positive-markov-categories`, and of {prf:ref}`ex-markov-categories` they cover only the parts (2) and (3).
