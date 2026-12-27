(sec-comma-categories)=
# Comma categories and slice categories

A comma category is built from two functors into the same category. Its objects are the morphisms from a value of the first
functor to a value of the second, and its morphisms are commutative squares between them.
For example, the objects of the slice category $\mathbf{Set}/I$ over a set $I$ are the maps $f\colon X\to I$.
Such a map is the same thing as a family of sets indexed by $I$, namely the family of the fibres $f^{-1}(i)$, and a morphism
is a family of maps between the fibres.

This page contains the following statements.

* {prf:ref}`def-comma-category` describes comma categories and arrow categories.
* {prf:ref}`prop-comma-universal-property` describes the functors into a comma category.
* {prf:ref}`def-slice-category` describes slice and coslice categories.
* {prf:ref}`prop-slice-basic` describes terminal objects of slices, and slices of slices.
* {prf:ref}`prop-slice-morphisms` compares monomorphisms, epimorphisms, and isomorphisms in a slice and in the category.
* {prf:ref}`prop-comma-limits` constructs limits and colimits in comma categories.
* {prf:ref}`thm-slice-limits` describes limits and colimits in slice categories.
* {prf:ref}`prop-base-change` shows that base change is right adjoint to composition.
* {prf:ref}`ex-comma-categories` describes some slices and coslices.

:::{prf:definition} Comma category
:label: def-comma-category

Let $S\colon\mathcal A\to\mathcal C$ and $T\colon\mathcal B\to\mathcal C$ be functors. The objects of the
*comma category* $S\downarrow T$ are the triples $(a,b,h)$ of an object $a$ of $\mathcal A$, an object
$b$ of $\mathcal B$, and a morphism $h\colon Sa\to Tb$ of $\mathcal C$. A morphism
$(a,b,h)\to(a',b',h')$ is a pair of morphisms $u\colon a\to a'$ and $v\colon b\to b'$ with

$$
Tv\circ h=h'\circ Su .
$$

Composition is that of $\mathcal A$ and $\mathcal B$. The *projections* are the functors
$P\colon S\downarrow T\to\mathcal A$ and $Q\colon S\downarrow T\to\mathcal B$ that send $(a,b,h)$ to
$a$ and to $b$. The morphisms $h$ form a natural transformation $\kappa\colon SP\Rightarrow TQ$.

An object $c$ of $\mathcal C$ is regarded as the functor with value $c$ from the category $\mathbf 1$, which has one object and one morphism.
If $S$ is this functor, the comma category is written $c\downarrow T$. Its
objects are the pairs $(b,h)$ with $h\colon c\to Tb$. Similarly, the objects of $S\downarrow c$ are the pairs $(a,h)$ with
$h\colon Sa\to c$. The *arrow category* of $\mathcal C$ is
$1_{\mathcal C}\downarrow1_{\mathcal C}$. Its objects are the morphisms of $\mathcal C$, and
its morphisms are the commutative squares.
:::

:::{prf:proposition} Functors into a comma category
:label: prop-comma-universal-property

Let $S\colon\mathcal A\to\mathcal C$ and $T\colon\mathcal B\to\mathcal C$ be functors, with
projections $P$ and $Q$ and natural transformation $\kappa\colon SP\Rightarrow TQ$ as in
{prf:ref}`def-comma-category`. For all functors $U\colon\mathcal E\to\mathcal A$ and
$V\colon\mathcal E\to\mathcal B$ and every natural transformation $\lambda\colon SU\Rightarrow TV$ there is a unique
functor $W\colon\mathcal E\to S\downarrow T$ with $PW=U$, $QW=V$, and $\kappa_{We}=\lambda_e$ for every object $e$ of $\mathcal E$.
:::

:::{prf:proof}
The conditions force $We=(Ue,Ve,\lambda_e)$ on objects and $Wf=(Uf,Vf)$ on morphisms, so $W$ is
unique. For $f\colon e\to e'$ the pair $(Uf,Vf)$ is a morphism of $S\downarrow T$, because
$TVf\circ\lambda_e=\lambda_{e'}\circ SUf$ by the naturality of $\lambda$. These formulas define a functor, since $U$ and
$V$ are functors.
:::

:::{prf:definition} Slice and coslice categories
:label: def-slice-category

Let $c$ be an object of a category $\mathcal C$. The *slice category* of $\mathcal C$ over $c$, or category of objects over
$c$, is $\mathcal C/c=1_{\mathcal C}\downarrow c$. Its objects are the pairs $(x,f)$ with
$f\colon x\to c$, and a morphism $(x,f)\to(x',f')$ is a morphism $g\colon x\to x'$ with $f'g=f$.
The *coslice category* $c/\mathcal C=c\downarrow1_{\mathcal C}$ of objects under $c$ has as objects the pairs $(x,f)$
with $f\colon c\to x$, and a morphism $(x,f)\to(x',f')$ is a morphism $g\colon x\to x'$ with $gf=f'$.
It is the opposite of the slice of $\mathcal C^{\mathrm{op}}$ over $c$.

The *forgetful functors* $\mathcal C/c\to\mathcal C$ and $c/\mathcal C\to\mathcal C$ send
$(x,f)$ to $x$. A morphism $f\colon c\to d$ gives the *composition functor* $\Sigma_f\colon\mathcal C/c\to\mathcal C/d$, which
sends $(x,h)$ to $(x,fh)$ and is the identity on underlying morphisms.
:::

:::{prf:proposition} Terminal objects and iterated slices
:label: prop-slice-basic

Let $c$ be an object of a category $\mathcal C$.

1. The object $(c,1_c)$ is terminal in $\mathcal C/c$.
1. If $c$ is terminal in $\mathcal C$, then the forgetful functor $\mathcal C/c\to\mathcal C$ is an
   isomorphism of categories.
1. For every object $(x,f)$ of $\mathcal C/c$ there is an isomorphism of categories
   $\mathcal C/x\to(\mathcal C/c)/(x,f)$. It sends $(y,u)$ to the object
   $(y,fu)$ of $\mathcal C/c$ with the morphism $u\colon(y,fu)\to(x,f)$.
:::

:::{prf:proof}
A morphism $(x,f)\to(c,1_c)$ is a morphism $g\colon x\to c$ with $1_cg=f$, so $g=f$ is the only
one. If $c$ is terminal, every object $x$ has exactly one morphism to $c$, and every morphism
$g\colon x\to x'$ commutes with the morphisms to $c$. So the forgetful functor is bijective on objects and
on morphisms.

An object of $(\mathcal C/c)/(x,f)$ is an object $(y,k)$ of $\mathcal C/c$ with a morphism
$u\colon y\to x$ such that $fu=k$. Thus it is determined by $(y,u)$, which is arbitrary. A morphism from $(y,u)$ to
$(y',u')$ in either category is a morphism $g\colon y\to y'$ with $u'g=u$. The
further condition $fu'g=fu$ follows from this one.
:::

:::{prf:proposition} Special morphisms of a slice category
:label: prop-slice-morphisms

Let $g\colon(x,f)\to(x',f')$ be a morphism of a slice category $\mathcal C/c$.

1. The morphism $g$ is an isomorphism in $\mathcal C/c$ if and only if it is an isomorphism in $\mathcal C$.
1. It is a monomorphism in $\mathcal C/c$ if and only if it is a monomorphism in $\mathcal C$.
1. If $g$ is an epimorphism in $\mathcal C$, then it is an epimorphism in $\mathcal C/c$. The converse
   holds if $g$ has a pushout along itself in $\mathcal C$.
:::

:::{prf:proof}
If $g$ has an inverse $k$ in $\mathcal C$, then $fk=f'gk=f'$, so $k$ is a morphism of
$\mathcal C/c$. The converse is clear.

The forgetful functor is faithful. So two morphisms of $\mathcal C/c$ that become equal after composition with $g$ in $\mathcal C/c$
also become equal in $\mathcal C$, and $g$ is a monomorphism or an epimorphism in $\mathcal C/c$
if it is one in $\mathcal C$.

Let $g$ be a monomorphism in $\mathcal C/c$, and let $h,k\colon w\to x$ satisfy $gh=gk$. Then
$fh=f'gh=f'gk=fk$. Hence $h$ and $k$ are morphisms $(w,fh)\to(x,f)$ of $\mathcal C/c$, and they are equal.

Let $g$ be an epimorphism in $\mathcal C/c$, and let $i,j\colon x'\to w$ be a pushout of $g$ along
itself, so that $ig=jg$. As $f'g=f'g$, there is $l\colon w\to c$ with $li=lj=f'$. Thus $i$ and $j$
are morphisms $(x',f')\to(w,l)$ of $\mathcal C/c$ with $ig=jg$, so $i=j$. If $hg=kg$ for
$h,k\colon x'\to z$, there is $t\colon w\to z$ with $h=ti$ and $k=tj$, hence $h=k$.
:::

:::{prf:proposition} Limits and colimits in comma categories
:label: prop-comma-limits

Let $S\colon\mathcal A\to\mathcal C$ and $T\colon\mathcal B\to\mathcal C$ be functors, with projections
$P$ and $Q$, and let $K\colon\mathcal J\to S\downarrow T$ be a diagram.

1. If $PK$ and $QK$ have limits and $T$ preserves the limit of $QK$, then $K$ has a limit, and $P$ and
   $Q$ preserve it.
1. If $PK$ and $QK$ have colimits and $S$ preserves the colimit of $PK$, then $K$ has a colimit, and $P$
   and $Q$ preserve it.

In particular, if $\mathcal A$ and $\mathcal B$ are complete and $T$ is continuous, then
$S\downarrow T$ is complete.
:::

:::{prf:proof}
Write $Kj=(a_j,b_j,h_j)$. Let $\alpha_j\colon a\to a_j$ and $\beta_j\colon b\to b_j$ be limit cones over
$PK$ and $QK$. For a morphism $j\to k$ of $\mathcal J$ with image $(u,v)$ in $S\downarrow T$,

$$
Tv\circ h_j\circ S\alpha_j=h_k\circ Su\circ S\alpha_j=h_k\circ S\alpha_k .
$$

So the morphisms $h_j\circ S\alpha_j$ form a cone over $TQK$. As the $T\beta_j$ form a limit cone, there is a unique
$h\colon Sa\to Tb$ with $T\beta_j\circ h=h_j\circ S\alpha_j$ for all $j$. This says that the pairs
$(\alpha_j,\beta_j)$ are morphisms $(a,b,h)\to Kj$, and they form a cone over $K$.

Let $(\alpha_j',\beta_j')\colon(a',b',h')\to Kj$ be any cone over $K$. There are unique $u\colon a'\to a$ and
$v\colon b'\to b$ with $\alpha_ju=\alpha_j'$ and $\beta_jv=\beta_j'$. For every $j$,

$$
T\beta_j\circ Tv\circ h'=T\beta_j'\circ h'=h_j\circ S\alpha_j'=h_j\circ S\alpha_j\circ Su=T\beta_j\circ h\circ Su ,
$$

and therefore $Tv\circ h'=h\circ Su$. So $(u,v)$ is a morphism of $S\downarrow T$, and it is the
only one compatible with the cones. This proves the first part, because $P$ and $Q$ send the limit cone constructed to
the given ones. The second part is dual, because $(S\downarrow T)^{\mathrm{op}}$ is $T^{\mathrm{op}}\downarrow S^{\mathrm{op}}$. The last sentence is a special case of the first part.
:::

:::{prf:theorem} Limits and colimits in slice categories
:label: thm-slice-limits

Let $c$ be an object of a category $\mathcal C$, let $U\colon\mathcal C/c\to\mathcal C$ be the
forgetful functor, and let $K\colon\mathcal J\to\mathcal C/c$ be a diagram with values $Kj=(x_j,f_j)$.

1. The functor $U$ creates colimits.
1. Let $\mathcal J^+$ be the category obtained from $\mathcal J$ by adding an object $\infty$ and exactly one morphism to $\infty$
   from every object, and let $K^+\colon\mathcal J^+\to\mathcal C$ be the diagram that extends $UK$, sends $\infty$ to $c$, and sends the
   morphism $j\to\infty$ to $f_j$. Then $K$ has a limit if and only if $K^+$ has a limit. If $\lambda$ is a
   limit cone over $K^+$ with summit $x$, then $(x,\lambda_\infty)$ with the morphisms $\lambda_j$ is a limit of $K$.
1. The product of $(x,f)$ and $(y,g)$ in $\mathcal C/c$ is the pullback $x\times_cy$ with its morphism to
   $c$: each exists if the other one does.
1. The category $\mathcal C$ has pullbacks if and only if $\mathcal C/d$ has finite limits for every object $d$ of $\mathcal C$.
1. If $\mathcal C$ is complete then so is $\mathcal C/c$, and if $\mathcal C$ is cocomplete then so is $\mathcal C/c$.
:::

:::{prf:proof}
Let $\mu_j\colon x_j\to x$ be a colimit cone under $UK$. The morphisms $f_j$ form a cone under $UK$,
so there is a unique $f\colon x\to c$ with $f\mu_j=f_j$. Thus $\mu$ lifts in only one way to a cone under $K$, whose nadir is
$(x,f)$. A cone under $K$ with nadir $(y,g)$ consists of morphisms $\nu_j\colon x_j\to y$ with $g\nu_j=f_j$.
It factors as $\nu_j=t\mu_j$ for a unique $t\colon x\to y$. Since $gt\mu_j=f_j=f\mu_j$ for all $j$, we
get $gt=f$, so $t$ is a morphism of $\mathcal C/c$. Hence every cone under $K$ whose image in $\mathcal C$ is a
colimit cone is a colimit cone, and $U$ creates colimits.

A cone over $K$ with summit $(x,f)$ consists of morphisms $\lambda_j\colon x\to x_j$, compatible with
the morphisms of $\mathcal J$, with $f_j\lambda_j=f$ for all $j$. This is the same thing as a cone over $K^+$
with summit $x$ and $\lambda_\infty=f$. A morphism between the summits of two such cones is a morphism of cones over $K$
if and only if it is a morphism of cones over $K^+$. So the two categories of cones are isomorphic, and
their terminal objects, the limit cones, correspond. This proves the second part. If $\mathcal J$ is discrete with two
objects, the limit of $K^+$ is a pullback, which is the third part.

If every category $\mathcal C/d$ has finite limits, then $\mathcal C$ has pullbacks by the third part. Conversely, let
$\mathcal C$ have pullbacks. By {prf:ref}`prop-slice-basic` the category $\mathcal C/d$ has a terminal
object. A pair of morphisms $x\to z\leftarrow y$ of $\mathcal C/d$ has a pullback $x\times_zy$ in $\mathcal C$. In a cone over
the diagram $K^+$ of such a pair, the component at $\infty$ is the composite of the component at $z$ with $z\to d$. So $x\times_zy$ is
a limit of $K^+$, and $\mathcal C/d$ has pullbacks. By
{prf:ref}`thm-limits-products-equalisers` it has finite limits.

The last part follows from the first two, by {prf:ref}`prop-creation` for colimits.
:::

:::{prf:proposition} Base change
:label: prop-base-change

Let $f\colon c\to d$ be a morphism of a category $\mathcal C$.

1. If the pullback of every morphism to $d$ along $f$ exists, then $\Sigma_f\colon\mathcal C/c\to\mathcal C/d$
   has a right adjoint $f^*$, the *base change* along $f$. It sends $(y,k)$ to the pullback $c\times_dy$ with its
   projection to $c$.
1. If moreover the pullback of every morphism to $e$ along $g\colon d\to e$ exists, then
   $(gf)^*\cong f^*g^*$. Also $1_c^*$ is isomorphic to the identity of $\mathcal C/c$.
1. If the product of $c$ with every object of $\mathcal C$ exists, then the forgetful functor
   $\mathcal C/c\to\mathcal C$ has a right adjoint, which sends $y$ to $c\times y$ with its projection to $c$.
:::

:::{prf:proof}
Let $p\colon c\times_dy\to c$ and $q\colon c\times_dy\to y$ be the projections. A morphism
$(x,fh)\to(y,k)$ of $\mathcal C/d$ is a morphism $u\colon x\to y$ with $ku=fh$. By the property of a pullback
square, such $u$ correspond bijectively to the morphisms $t\colon x\to c\times_dy$ with $pt=h$, where $u=qt$. These are
the morphisms $(x,h)\to(c\times_dy,p)$ of $\mathcal C/c$. So $q$ is a universal morphism from
the functor $\Sigma_f$ to $(y,k)$, and $\Sigma_f$ has the stated right adjoint by the dual of {prf:ref}`prop-adjoint-universal-arrows`.

By {prf:ref}`thm-pullback-pasting`, the pullbacks along $gf$ exist and are obtained by pulling back along $g$ and then along $f$.
The pullback of a morphism $k\colon y\to c$ along $1_c$ is $y$ itself, so it always exists.
Since $\Sigma_{gf}=\Sigma_g\Sigma_f$ and $\Sigma_{1_c}$ is the identity, the second part follows from the
uniqueness of adjoints in {prf:ref}`prop-adjoints-unique`.

For the third part, the morphisms $x\to y$ correspond bijectively to the morphisms $x\to c\times y$ whose first component is a given
$h\colon x\to c$, that is, to the morphisms from $(x,h)$ to $c\times y$ in $\mathcal C/c$. Again
{prf:ref}`prop-adjoint-universal-arrows` applies.
:::

:::{prf:example} Slices and coslices
:label: ex-comma-categories

1. The coslice of the category of sets under a set with one element is the category of sets with a chosen
   element and maps that preserve it. The coslice of the category of commutative rings under a commutative ring $k$ is the category of commutative $k$-algebras.
1. Let $X$ be an ordered set, regarded as a category. The slice over $x\in X$ is the ordered set of the
   elements $y\leq x$. A product of two elements of the slice is a greatest lower bound of them in $X$, and the empty product is $x$. So the slices can have finite products
   when $X$ is not a lattice.
1. Identify a map of sets $X\to I$ with the family $(X_i)_{i\in I}$ of its fibres. For a map $f\colon I\to J$ of sets, the functor $\Sigma_f$ sends the family $(X_i)_{i\in I}$ to the family of the
   disjoint unions $\coprod_{f(i)=j}X_i$, and $f^*$ sends $(Y_j)_{j\in J}$ to $(Y_{f(i)})_{i\in I}$.
1. The forgetful functor from a slice need not preserve products. In $\mathbf{Set}/I$ the product of $X\to I$
   and $Y\to I$ is $X\times_IY$, and the terminal object is $I$ itself.
:::

% history

Lawvere introduced the construction in his thesis of 1963, for two arbitrary functors with the same codomain. In his later
comments on the thesis he lists it among its main ideas, because it treats adjoint functors in an elementary way and serves to compute
Kan extensions (Author's comments, Section 1, p. 8 of {cite}`Lawvere2004`).
He wrote it with a comma between the two functors and gave it no name, and he regretted that it came to be known by the name “comma category”,
which is only a reading of this notation (Author's comments, Section 3.1, p. 13 of {cite}`Lawvere2004`). Mac Lane states that special cases had often been used before
(Notes to Chapter II, p. 52 of {cite}`MacLane1998`).

The definitions follow Mac Lane (Section II.6 of {cite}`MacLane1998`), Borceux (Section 1.6 of {cite}`Borceux1994Vol1`), and Riehl
(Exercises 1.1.iii, 1.3.vi, and 1.3.vii of {cite}`Riehl2016`). {prf:ref}`prop-comma-universal-property` is due in a special case to Huq,
according to Mac Lane (Section II.6, Exercise 4 of {cite}`MacLane1998`), and Borceux proves it in this form
(Proposition 1.6.3 of {cite}`Borceux1994Vol1`). For {prf:ref}`prop-comma-limits`, Borceux assumes that both functors
preserve limits and that both categories are complete (Proposition 2.16.1 of {cite}`Borceux1994Vol1`). The proof shows that a condition on one of the
functors is enough. Of {prf:ref}`thm-slice-limits`, Riehl proves the first part for coslices
(Proposition 3.3.8 of {cite}`Riehl2016`), and that the slices and coslices of a complete and cocomplete category are complete and cocomplete
(Proposition 3.5.5 of {cite}`Riehl2016`). The last part is also proved by Borceux for slices of complete and of cocomplete categories
(Proposition 2.16.3 of {cite}`Borceux1994Vol1`). Kashiwara and Schapira give the statements on fibre products and on colimits as exercises
(Exercises 2.11 and 2.12 of {cite}`KashiwaraSchapira2006`), and they prove that faithful functors reflect
monomorphisms and epimorphisms (Proposition 1.2.12 of {cite}`KashiwaraSchapira2006`).

% formalisation-note

In Mathlib, comma categories are defined by Kim Morrison, Johan Commelin, and Bhavik Mehta in
`Mathlib/CategoryTheory/Comma/Basic.lean`, and slices and coslices by Johan Commelin and Bhavik Mehta in
`Mathlib/CategoryTheory/Comma/Over/Basic.lean`. Limits in comma categories are treated in
`Mathlib/CategoryTheory/Limits/Comma.lean`, those in slices in
`Mathlib/CategoryTheory/Limits/Over.lean` and in the directory
`Mathlib/CategoryTheory/Limits/Constructions/Over`, whose authors are Johan Commelin, Reid Barton, and Bhavik Mehta. Base change is in
`Mathlib/CategoryTheory/Comma/Over/Pullback.lean`, by Bhavik Mehta and Andrew Yang. The links do not cover
{prf:ref}`prop-comma-universal-property` and {prf:ref}`ex-comma-categories`.
