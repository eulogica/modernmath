(sec-functors-that-commute-with-shifts)=
# Functors that commute with shifts

A functor between categories with shifts commutes with the shifts if it is equipped with natural isomorphisms between the two composites with every shift functor, and these isomorphisms are compatible with the addition of integers. For example, an additive functor between additive categories induces such a functor between the homotopy categories of complexes. In a category with a shift the arrows from one object to the shifts of another object are its morphisms of all degrees, and a functor that commutes with the shifts acts on them.

This page contains the following statements.

* {prf:ref}`def-functor-commuting-with-shifts` introduces commutation structures, and {prf:ref}`thm-commutation-with-a-single-shift` shows that they are determined by the shift by one.
* {prf:ref}`prop-operations-on-commutation-structures` is about composites and isomorphic functors, and {prf:ref}`thm-adjoint-functors-and-shifts` about adjoint functors.
* {prf:ref}`thm-induced-shifts` is about shifts on localisations and quotient categories.
* {prf:ref}`thm-derived-functors-and-shifts` is about derived functors.
* {prf:ref}`prop-shift-on-the-opposite-category` is about the opposite category.
* {prf:ref}`def-morphisms-of-degree-n` introduces morphisms of degree $n$. {prf:ref}`prop-composition-of-morphisms-of-degree-n` and {prf:ref}`prop-functors-and-morphisms-of-degree-n` contain their properties.
* {prf:ref}`def-functor-of-two-variables-commuting-with-shifts` is about functors of two variables, with a sign rule in {prf:ref}`prop-sign-rule-for-functors-of-two-variables`.
* {prf:ref}`ex-functors-that-commute-with-shifts` contains examples.

We use the notation for integer shifts of {prf:ref}`def-integer-shift-of-category`. The shift functors are $S_n$ with $S_nX=X[n]$ and $S_nf=f[n]$, and the natural isomorphisms are $e\colon S_0\to1$ and $d_{m,n}\colon S_{m+n}\to S_nS_m$. We use the same letters for all categories.

## Commutation structures

:::{prf:definition} Functor that commutes with shifts
:label: def-functor-commuting-with-shifts

Let $\mathcal C$ and $\mathcal D$ be categories with integer shifts, and let $F\colon\mathcal C\to\mathcal D$ be a functor. A *commutation structure* on $F$ is a family of natural isomorphisms $c_n\colon FS_n\to S_nF$ for $n\in\mathbb Z$ with

$$
(eF)\,c_0=Fe,\qquad(d_{m,n}F)\,c_{m+n}=(S_nc_m)(c_nS_m)(Fd_{m,n})
$$

for all integers $m$ and $n$. A *functor that commutes with shifts* is a functor with a commutation structure.

Let $F$ and $F'$ be functors that commute with shifts, with the commutation structures $c$ and $c'$. A natural transformation $\tau\colon F\to F'$ *commutes with shifts* if $(S_n\tau)\,c_n=c_n'\,(\tau S_n)$ for all $n\in\mathbb Z$.
:::

:::{prf:theorem} The shift by one
:label: thm-commutation-with-a-single-shift

Let $\mathcal C$ and $\mathcal D$ be categories with integer shifts, and let $F,F'\colon\mathcal C\to\mathcal D$ be functors.

1. For every natural isomorphism $c\colon FS_1\to S_1F$ there is exactly one commutation structure on $F$ with $c_1=c$.
1. Let $c$ and $c'$ be commutation structures on $F$ and $F'$. A natural transformation $\tau\colon F\to F'$ commutes with shifts if and only if $(S_1\tau)\,c_1=c_1'\,(\tau S_1)$.

:::

:::{prf:proof}
For a family of natural isomorphisms $c_n\colon FS_n\to S_nF$ with $(eF)c_0=Fe$ let $P(m,n)$ be the equation $(d_{m,n}F)c_{m+n}=(S_nc_m)(c_nS_m)(Fd_{m,n})$. The equations $P(m,0)$ and $P(0,n)$ hold, by the naturality of $e$ and the equations $(S_ne)d_{0,n}=1=(eS_n)d_{n,0}$. We compare the two ways to compute $c_{m+n+k}$ from $c_m$, $c_n$, and $c_k$, first with the decomposition $(m+n)+k$ and then with $m+(n+k)$. The equation $(S_kd_{m,n})d_{m+n,k}=(d_{n,k}S_m)d_{m,n+k}$ for the shifts of $\mathcal C$ and $\mathcal D$ shows that they agree. So if $P(m,n)$ and $P(n,k)$ hold, then $P(m+n,k)$ is equivalent to $P(m,n+k)$. We call this the comparison for $m$, $n$, and $k$.

(1) The equation $P(n,1)$ determines $c_{n+1}$ by $c_n$ and $c_1$. It also determines $S_1c_n$ by $c_{n+1}$ and $c_1$, and hence it determines $c_n$, because $S_1$ is fully faithful. So there is exactly one family with $c_1=c$ and $(eF)c_0=Fe$ that satisfies $P(n,1)$ for all integers $n$. It remains to show that it satisfies $P(m,n)$ for all $m$ and $n$. We know this for $n=0$. If $P(m,n)$ holds for all $m$, then the comparison for $m$, $n$, and $1$ shows that $P(m,n+1)$ holds for all $m$, because $P(n,1)$ and $P(m+n,1)$ hold. Suppose conversely that $P(m,n+1)$ holds for all $m$. The equations $P(m+n,1)$, $P(m,n+1)$, and $P(n,1)$ hold, and the comparison of the two decompositions of $m+n+1$ gives the equation $P(m,n)$ after the application of $S_1$. As $S_1$ is faithful, $P(m,n)$ holds. So $P(m,n)$ holds for all integers $m$ and $n$.

(2) Let $Q(n)$ be the equation $(S_n\tau)c_n=c_n'(\tau S_n)$. The equation $Q(0)$ holds by the naturality of $e$, and $Q(1)$ holds by hypothesis. The equations $P(n,1)$ for $c$ and $c'$ show that $Q(n)$ and $Q(1)$ imply $Q(n+1)$. They also show that $Q(n+1)$ and $Q(1)$ imply the equation $Q(n)$ after the application of $S_1$, and hence $Q(n)$. So $Q(n)$ holds for all $n$.
:::

:::{prf:proposition} Operations on commutation structures
:label: prop-operations-on-commutation-structures

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be categories with integer shifts.

1. The identity functor commutes with shifts, with the identities as commutation structure. Let $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal E$ commute with shifts, with the structures $b$ and $c$. The natural isomorphisms $(c_nF)(Gb_n)\colon GFS_n\to S_nGF$ form a commutation structure on $GF$. If $\tau\colon F\to F'$ and $\sigma\colon G\to G'$ commute with shifts, then so do $G\tau\colon GF\to GF'$ and $\sigma F\colon GF\to G'F$. Composites and inverses of natural transformations that commute with shifts commute with shifts.
1. Let $F$ commute with shifts, and let $\theta\colon F\to F'$ be a natural isomorphism. There is exactly one commutation structure on $F'$ for which $\theta$ commutes with shifts.
1. Let $G\colon\mathcal D\to\mathcal E$ be fully faithful, let $G$ and $H\colon\mathcal C\to\mathcal E$ commute with shifts, and let $\theta\colon GF\to H$ be a natural isomorphism for a functor $F\colon\mathcal C\to\mathcal D$. There is exactly one commutation structure on $F$ for which $\theta$ commutes with shifts.
1. Let $\mathcal C$ be a category, and let $G\colon\mathcal C\to\mathcal D$ be a fully faithful functor such that for every object $X$ of $\mathcal C$ and every integer $n$ the object $(GX)[n]$ is isomorphic to an object $GY$. There is an integer shift on $\mathcal C$ for which $G$ has a commutation structure.

:::

:::{prf:proof}
(1) The equations for the composite follow from the equations for $b$ and $c$ and from the naturality of $c$. The other assertions are immediate.

(2) The equation for $\theta$ gives $c_n'=(S_n\theta)\,c_n\,(\theta S_n)^{-1}$, and these isomorphisms satisfy the equations of {prf:ref}`def-functor-commuting-with-shifts`.

(3) Let $c$ and $h$ be the structures of $G$ and $H$. If $b$ is a structure on $F$, then $\theta$ commutes with shifts if and only if

$$
Gb_n=(c_nF)^{-1}(S_n\theta)^{-1}h_n(\theta S_n)
$$

for all $n$. Since $G$ is fully faithful, there are unique natural isomorphisms $b_n$ with this property. The equations for $b$ hold after the application of $G$, and hence they hold.

(4) Choose objects $X[n]$ of $\mathcal C$ and isomorphisms $c_{n,X}\colon G(X[n])\to(GX)[n]$. As $G$ is fully faithful, there are a unique functor $S_n\colon\mathcal C\to\mathcal C$ with $S_nX=X[n]$ for which $c_n$ is natural, and unique natural isomorphisms $e$ and $d_{m,n}$ for which the equations of {prf:ref}`def-functor-commuting-with-shifts` hold. The equations for an integer shift hold after the application of $G$, and hence they hold.
:::

For example, a full subcategory that contains with $X$ also all objects isomorphic to the objects $X[n]$ has an induced shift.

:::{prf:theorem} Adjoint functors and shifts
:label: thm-adjoint-functors-and-shifts

Let $\mathcal C$ and $\mathcal D$ be categories with integer shifts, and let $F\colon\mathcal C\to\mathcal D$ be left adjoint to $G\colon\mathcal D\to\mathcal C$ with unit $\eta$ and counit $\varepsilon$.

1. Let $c$ and $b$ be commutation structures on $F$ and $G$. The unit $\eta$ commutes with shifts if and only if $\varepsilon$ commutes with shifts.
1. For every commutation structure on $F$ there is exactly one on $G$ such that $\eta$ and $\varepsilon$ commute with shifts, and for every commutation structure on $G$ there is exactly one on $F$ with this property.

In particular, a quasi-inverse of an equivalence of categories that commutes with shifts commutes with shifts.
:::

:::{prf:proof}
Let $n$ be an integer, and let $c_n\colon FS_n\to S_nF$ be a natural isomorphism. We define $c_n^\flat\colon S_nG\to GS_n$ as the composite

$$
S_nG\xrightarrow{\;\eta S_nG\;}GFS_nG\xrightarrow{\;Gc_nG\;}GS_nFG\xrightarrow{\;GS_n\varepsilon\;}GS_n .
$$

For an object $X$ of $\mathcal C$ and an object $Y$ of $\mathcal D$ consider the bijections

$$
\begin{aligned}
\mathcal C(X,GY)&\cong\mathcal D(FX,Y)\cong\mathcal D(S_nFX,S_nY)\\
&\cong\mathcal D(FS_nX,S_nY)\cong\mathcal C(S_nX,GS_nY).
\end{aligned}
$$

They take $h\colon X\to GY$ to $G\bigl(S_n(\varepsilon_YFh)\,c_{n,X}\bigr)\eta_{S_nX}$, and this is $c_{n,Y}^\flat\,S_n(h)$ by the naturality of $c_n$ and $\eta$. Since $S_n$ is an equivalence, the composition with $c_{n,Y}^\flat$ is a bijection $\mathcal C(X',S_nGY)\to\mathcal C(X',GS_nY)$ for all objects $X'$ of $\mathcal C$. So $c_n^\flat$ is a natural isomorphism by {prf:ref}`cor-yoneda-embedding`.

Let $b_n\colon GS_n\to S_nG$ be a natural isomorphism. The condition on the unit is $S_n\eta=(b_nF)(Gc_n)(\eta S_n)$. If it holds, then

$$
\begin{aligned}
b_n^{-1}&=b_n^{-1}\,(S_nG\varepsilon)(S_n\eta G)=(GS_n\varepsilon)(b_n^{-1}FG)(S_n\eta G)\\
&=(GS_n\varepsilon)(Gc_nG)(\eta S_nG)=c_n^\flat .
\end{aligned}
$$

Conversely, $(c_n^\flat F)(S_n\eta)=(GS_n\varepsilon F)(GS_nF\eta)(Gc_n)(\eta S_n)=(Gc_n)(\eta S_n)$ by the naturality of $\eta$ and $c_n$. So the condition on the unit is equivalent to $b_n^{-1}=c_n^\flat$. The condition on the counit is $(S_n\varepsilon)(c_nG)=(\varepsilon S_n)(Fb_n^{-1})$. The two sides correspond under the adjunction to $c_n^\flat$ and $b_n^{-1}$. So it is also equivalent to $b_n^{-1}=c_n^\flat$, and this proves (1).

(2) Let $c$ be a commutation structure on $F$. By {prf:ref}`thm-commutation-with-a-single-shift`(1) there is a unique commutation structure $b$ on $G$ with $b_1^{-1}=c_1^\flat$. By part (2) of the same theorem the unit commutes with shifts for this structure, and for no other. The second assertion follows from the first for the adjunction of $G^{\mathrm{op}}$ and $F^{\mathrm{op}}$ and the shifts $S_n^{\mathrm{op}}$ on the opposite categories.

Every equivalence is left adjoint to a quasi-inverse by {prf:ref}`prop-adjoint-equivalence`. This gives the last assertion.
:::

## Induced shifts

:::{prf:theorem} Shifts on localisations and quotient categories
:label: thm-induced-shifts

Let $\mathcal C$ be a category with an integer shift. Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows such that $f[n]\in W$ for all $f\in W$ and $n\in\mathbb Z$, or let $L$ be the quotient functor for a congruence $\sim$ on $\mathcal C$ such that $f\sim g$ implies $f[n]\sim g[n]$ for all $n\in\mathbb Z$.

1. There are an integer shift on $\mathcal D$ and a commutation structure on $L$. If $\mathcal D$ has two integer shifts and $L$ has commutation structures for both, then there is exactly one commutation structure on the identity functor of $\mathcal D$, with these shifts on the source and the target, for which the identity of $L$ commutes with shifts.
1. Suppose that $\mathcal D$ has a shift and $L$ has a commutation structure. Let $F\colon\mathcal C\to\mathcal E$ be a functor that commutes with shifts, and let $\overline F\colon\mathcal D\to\mathcal E$ be a functor with a natural isomorphism $\theta\colon\overline FL\to F$. There is exactly one commutation structure on $\overline F$ for which $\theta$ commutes with shifts.
1. Let $G,G'\colon\mathcal D\to\mathcal E$ be functors that commute with shifts. A natural transformation $\sigma\colon G\to G'$ commutes with shifts if and only if $\sigma L$ does.
1. Let $k$ be a commutative ring. Suppose that $\mathcal C$ and $\mathcal D$ are $k$-linear categories, that $L$ is a $k$-linear functor, that the shift functors of $\mathcal C$ are $k$-linear, and that $\mathcal D$ is an additive category. Then the shift functors of $\mathcal D$ are $k$-linear.

:::

:::{prf:proof}
For every category $\mathcal E$ the functor $H\mapsto HL$ from the functors $\mathcal D\to\mathcal E$ to the functors $\mathcal C\to\mathcal E$ is fully faithful, by {prf:ref}`thm-categorical-localisation-universal-property` and {prf:ref}`thm-quotient-universal`. The functors $LS_n$ invert $W$ or identify congruent arrows. So there are functors $S_n\colon\mathcal D\to\mathcal D$ with natural isomorphisms $c_n\colon LS_n\to S_nL$.

(1) There are unique natural transformations $e\colon S_0\to1$ and $d_{m,n}\colon S_{m+n}\to S_nS_m$ of functors on $\mathcal D$ such that $eL$ and $d_{m,n}L$ satisfy the equations of {prf:ref}`def-functor-commuting-with-shifts` for $L$ and $c$. They are isomorphisms. The equations for an integer shift hold after the restriction along $L$, and hence they hold. The second assertion follows from (2) for $F=L$ and the identity functor of $\mathcal D$ as $\overline F$.

(2) Let $c$ and $c'$ be the structures of $L$ and $F$. If $b$ is a structure on $\overline F$, then $\theta$ commutes with shifts if and only if

$$
b_nL=(S_n\theta)^{-1}\,c_n'\,(\theta S_n)(\overline Fc_n)^{-1}
$$

for all $n$. There are unique natural isomorphisms $b_n$ with this property, and the equations for $b$ hold after the restriction along $L$.

(3) The equation for $\sigma$ holds if and only if it holds after the restriction along $L$.

(4) The shift functors of $\mathcal D$ are equivalences, and hence they are additive by {prf:ref}`prop-additive-adjoint-functors`. The functors $S_nL\cong LS_n$ are $k$-linear. For localisations the assertion follows from {prf:ref}`thm-linear-structures-on-localisations`(1). A quotient functor is full and bijective on objects, and so $S_n$ is $k$-linear if $S_nL$ is.
:::

:::{prf:theorem} Derived functors and shifts
:label: thm-derived-functors-and-shifts

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be categories with integer shifts, let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows that commutes with shifts, and let $F\colon\mathcal C\to\mathcal E$ be a functor that commutes with shifts.

1. If $(\mathrm RF,\xi)$ is a right derived functor of $F$, then there is exactly one commutation structure on $\mathrm RF$ for which $\xi\colon F\to\mathrm RF\,L$ commutes with shifts.
1. Let $G\colon\mathcal D\to\mathcal E$ be a functor that commutes with shifts. If $\zeta\colon F\to GL$ commutes with shifts, then so does the natural transformation $\sigma\colon\mathrm RF\to G$ with $\sigma L\circ\xi=\zeta$.

:::

:::{prf:proof}
Let $l$ and $c$ be the structures of $L$ and $F$. For every functor $G\colon\mathcal D\to\mathcal E$ and every $n$ there are bijections between the sets of natural transformations

$$
\mathrm RF\,S_n\to G,\quad\mathrm RF\to GS_{-n},\quad F\to GS_{-n}L,\quad F\to GLS_{-n},\quad FS_n\to GL,
$$

because $S_{-n}$ is a quasi-inverse of $S_n$. The composite takes $\rho$ to $(\rho L)(\mathrm RF\,l_n)(\xi S_n)$. So $\mathrm RF\,S_n$ with the transformation $(\mathrm RF\,l_n)(\xi S_n)\colon FS_n\to\mathrm RF\,S_nL$ is a left Kan extension of $FS_n$ along $L$. The functor $S_n\mathrm RF$ with $S_n\xi$ is a left Kan extension of $S_nF$, since $S_n$ is an equivalence on $\mathcal E$. Hence there is a unique natural transformation $r_n\colon\mathrm RF\,S_n\to S_n\mathrm RF$ with

$$
(r_nL)(\mathrm RF\,l_n)(\xi S_n)=(S_n\xi)\,c_n,
$$

and it is an isomorphism. This equation says that $\xi$ commutes with the shift by $n$. The equations for $r$ follow from the equations for $c$ and $l$, because natural transformations from $\mathrm RF\,S_{m+n}$ and $\mathrm RF\,S_0$ are determined by their composites with the transformations of the Kan extensions. This proves (1).

(2) Let $g$ be the structure of $G$. We have to show that $(S_n\sigma)r_n=g_n(\sigma S_n)$, and it suffices to compare the composites of the restrictions along $L$ with $(\mathrm RF\,l_n)(\xi S_n)$. The composite of the left-hand side is $(S_n\zeta)\,c_n$, and the composite of the right-hand side is $(g_nL)(Gl_n)(\zeta S_n)$. They agree, since $\zeta$ commutes with shifts.
:::

By the dual statement a left derived functor of a functor that commutes with shifts commutes with shifts.

:::{prf:proposition} Shift on the opposite category
:label: prop-shift-on-the-opposite-category

Let $\mathcal C$ be a category with an integer shift. The functors $S_n'=(S_{-n})^{\mathrm{op}}$ on $\mathcal C^{\mathrm{op}}$ form an integer shift with the natural isomorphisms $(e^{-1})^{\mathrm{op}}\colon S_0'\to1$ and

$$
(d_{-m,-n}^{-1})^{\mathrm{op}}\colon S_{m+n}'\longrightarrow S_n'S_m'.
$$

We always use this shift on $\mathcal C^{\mathrm{op}}$. If $c$ is a commutation structure on a functor $F\colon\mathcal C\to\mathcal D$, then the isomorphisms $(c_{-n}^{-1})^{\mathrm{op}}$ form a commutation structure on $F^{\mathrm{op}}$. If a natural transformation $\tau$ commutes with shifts, then so does $\tau^{\mathrm{op}}$.
:::

:::{prf:proof}
The equations for $\mathcal C^{\mathrm{op}}$ are the inverses of the equations for $e$ and $d$ with the integers $-m$, $-n$, and $-k$.
:::

The shift on $(\mathcal C^{\mathrm{op}})^{\mathrm{op}}$ is the shift of $\mathcal C$.

## Morphisms of degree $n$

:::{prf:definition} Morphisms of degree $n$
:label: def-morphisms-of-degree-n

Let $\mathcal C$ be a category with an integer shift, and let $n$ be an integer. A *morphism of degree $n$* from $X$ to $Y$ is an arrow $f\colon X\to Y[n]$ of $\mathcal C$. We write

$$
\mathcal C^n(X,Y)=\mathcal C(X,Y[n]).
$$

The composite of $f\in\mathcal C^m(X,Y)$ and $g\in\mathcal C^n(Y,Z)$ is the morphism $g\bullet f=d_{n,m,Z}^{-1}\,g[m]\,f$ of degree $m+n$, that is,

$$
X\xrightarrow{\;f\;}Y[m]\xrightarrow{\;g[m]\;}Z[n][m]\xrightarrow{\;d_{n,m,Z}^{-1}\;}Z[m+n].
$$

An arrow $f\colon X\to Y$ defines the morphism $e_Y^{-1}f$ of degree $0$, which we also denote by $f$.
:::

For the derived category of an abelian category these are the elements of the Ext groups ({prf:ref}`def-ext-groups`).

:::{prf:proposition} Composition of morphisms of degree $n$
:label: prop-composition-of-morphisms-of-degree-n

Let $\mathcal C$ be a category with an integer shift.

1. The composition of morphisms of all degrees is associative, and the identities are neutral elements. The map $\mathcal C(X,Y)\to\mathcal C^0(X,Y)$, $f\mapsto e_Y^{-1}f$, is bijective and compatible with composition. For arrows $f$ and $g$ of $\mathcal C$ and morphisms $a$ of degree $n$ we have $a\bullet f=af$ and $g\bullet a=g[n]\,a$.
1. If $\mathcal C$ is $k$-linear for a commutative ring $k$ and the shift functors are $k$-linear, then the composition is $k$-bilinear. So the $k$-modules $\bigoplus_n\mathcal C^n(X,X)$ are graded $k$-algebras.
1. The bijections

   $$
   \mathcal C^n(X,Y)\longrightarrow\mathcal C(X[-n],Y)=(\mathcal C^{\mathrm{op}})^n(Y,X),\qquad f\mapsto e_Y\,d_{n,-n,Y}^{-1}\,f[-n],
   $$

   are compatible with composition, that is, they take $g\bullet f$ to the composite of the images of $g$ and $f$ in $\mathcal C^{\mathrm{op}}$.

:::

:::{prf:proof}
(1) For $f\in\mathcal C^m(X,Y)$, $g\in\mathcal C^n(Y,Z)$, and $h\in\mathcal C^k(Z,T)$ we have

$$
\begin{aligned}
h\bullet(g\bullet f)&=d_{k,m+n}^{-1}\,h[m+n]\,d_{n,m}^{-1}\,g[m]\,f=d_{k,m+n}^{-1}\,d_{n,m}^{-1}\,h[n][m]\,g[m]\,f,\\
(h\bullet g)\bullet f&=d_{n+k,m}^{-1}\,(d_{k,n}^{-1})[m]\,h[n][m]\,g[m]\,f
\end{aligned}
$$

by the naturality of $d$. The two composites agree by the first equation for $d$ in {prf:ref}`def-integer-shift-of-category`. The formulas for arrows of $\mathcal C$ follow from $(eS_n)d_{n,0}=1=(S_ne)d_{0,n}$, and they contain the other assertions.

(2) This follows from the definition.

(3) The map is the composite of the bijection $\mathcal C(X,Y[n])\to\mathcal C(X[-n],Y[n][-n])$ given by $S_{-n}$ and the composition with the isomorphism $e_Yd_{n,-n,Y}^{-1}$. We denote the image of $f$ by $f'$. Let $f\in\mathcal C^m(X,Y)$ and $g\in\mathcal C^n(Y,Z)$. The composite of $g'$ and $f'$ in $\mathcal C^{\mathrm{op}}$ is the arrow $g'\,f'[-n]\,d_{-m,-n,X}$ of $\mathcal C$. The equation for the integers $m$, $-m$, and $-n$ in {prf:ref}`def-integer-shift-of-category` gives

$$
(e_Y\,d_{m,-m,Y}^{-1})[-n]\;d_{-m,-n,Y[m]}=d_{m,-m-n,Y}^{-1}.
$$

By the naturality of $d_{-m,-n}$ and $d_{m,-m-n}$ we obtain

$$
\begin{aligned}
g'\,f'[-n]\,d_{-m,-n,X}&=e_Z\,d_{n,-n,Z}^{-1}\,g[-n]\,d_{m,-m-n,Y}^{-1}\,f[-m-n]\\
&=e_Z\,d_{n,-n,Z}^{-1}\,d_{m,-m-n,Z[n]}^{-1}\,g[m][-m-n]\,f[-m-n]\\
&=e_Z\,d_{m+n,-m-n,Z}^{-1}\,(d_{n,m,Z}^{-1})[-m-n]\,g[m][-m-n]\,f[-m-n]\\
&=(g\bullet f)'
\end{aligned}
$$

with the equation for the integers $n$, $m$, and $-m-n$ in the third step.
:::

:::{prf:proposition} Functors and morphisms of degree $n$
:label: prop-functors-and-morphisms-of-degree-n

Let $F\colon\mathcal C\to\mathcal D$ be a functor with a commutation structure $c$. For $f\in\mathcal C^n(X,Y)$ let $F^n(f)=c_{n,Y}F(f)\in\mathcal D^n(FX,FY)$.

1. We have $F^{m+n}(g\bullet f)=F^n(g)\bullet F^m(f)$ for $f\in\mathcal C^m(X,Y)$ and $g\in\mathcal C^n(Y,Z)$, and $F^0(f)=F(f)$ for arrows $f$ of $\mathcal C$.
1. If $G\colon\mathcal D\to\mathcal E$ commutes with shifts, then $(GF)^n(f)=G^n(F^n(f))$.
1. If $\tau\colon F\to F'$ commutes with shifts, then $\tau_Y\bullet F^n(f)=F'^n(f)\bullet\tau_X$ for all $f\in\mathcal C^n(X,Y)$.

:::

:::{prf:proof}
(1) The equation for $c_{m+n}$ gives $c_{m+n,Z}\,F(d_{n,m,Z}^{-1})=d_{n,m,FZ}^{-1}\,c_{n,Z}[m]\,c_{m,Z[n]}$. So

$$
\begin{aligned}
F^{m+n}(g\bullet f)&=d_{n,m}^{-1}\,c_{n,Z}[m]\,c_{m,Z[n]}\,F(g[m])\,F(f)\\
&=d_{n,m}^{-1}\,c_{n,Z}[m]\,F(g)[m]\,c_{m,Y}\,F(f)=F^n(g)\bullet F^m(f).
\end{aligned}
$$

The second equation follows from $(eF)c_0=Fe$. Assertion (2) follows from the definition of the structure of $GF$, and (3) from $\tau_Y[n]\,c_{n,Y}=c_{n,Y}'\,\tau_{Y[n]}$ and the naturality of $\tau$.
:::

:::{prf:definition} Functors of two variables
:label: def-functor-of-two-variables-commuting-with-shifts

Let $\mathcal C_1$, $\mathcal C_2$, and $\mathcal D$ be categories with integer shifts, where $\mathcal D$ is preadditive and has additive shift functors. A functor $G\colon\mathcal C_1\times\mathcal C_2\to\mathcal D$ *commutes with shifts in both variables* if it is equipped with isomorphisms

$$
a_m\colon G(X_1[m],X_2)\to G(X_1,X_2)[m],\qquad b_n\colon G(X_1,X_2[n])\to G(X_1,X_2)[n]
$$

for all integers $m$ and $n$ that are natural in $X_1$ and $X_2$, such that the $a_m$ form a commutation structure on the functor $G(-,X_2)$ for every object $X_2$, the $b_n$ form a commutation structure on $G(X_1,-)$ for every object $X_1$, and the two isomorphisms from $G(X_1[m],X_2[n])$ to $G(X_1,X_2)[m+n]$ satisfy

$$
d_{m,n}^{-1}\,(a_m[n])\,b_n=(-1)^{mn}\,d_{n,m}^{-1}\,(b_n[m])\,a_m .
$$

:::

If $F_j\colon\mathcal C_j'\to\mathcal C_j$ for $j=1,2$ are functors that commute with shifts, then $G(F_1X_1,F_2X_2)$ also commutes with shifts in both variables.

:::{prf:proposition} Sign rule for functors of two variables
:label: prop-sign-rule-for-functors-of-two-variables

Let $G\colon\mathcal C_1\times\mathcal C_2\to\mathcal D$ commute with shifts in both variables. For $f\in\mathcal C_1^m(X_1,Y_1)$ and an object $X_2$ of $\mathcal C_2$ let $G(f,X_2)\in\mathcal D^m(G(X_1,X_2),G(Y_1,X_2))$ be the image of $f$ under the functor $G(-,X_2)$, and define $G(X_1,g)$ for $g\in\mathcal C_2^n(X_2,Y_2)$ in the same way. Then

$$
G(f,Y_2)\bullet G(X_1,g)=(-1)^{mn}\,G(Y_1,g)\bullet G(f,X_2).
$$

:::

:::{prf:proof}
The definition of the composition and the naturality of $b_n$ in the first variable give

$$
G(f,Y_2)\bullet G(X_1,g)=d_{m,n}^{-1}\,(a_m[n])\,b_n\,G(f,g),
$$

where $G(f,g)$ is the arrow $G(X_1,X_2)\to G(Y_1[m],Y_2[n])$. In the same way $G(Y_1,g)\bullet G(f,X_2)=d_{n,m}^{-1}\,(b_n[m])\,a_m\,G(f,g)$. So the assertion is the equation in {prf:ref}`def-functor-of-two-variables-commuting-with-shifts`.
:::

:::{prf:example} Functors that commute with shifts
:label: ex-functors-that-commute-with-shifts

1. The shifts of complexes in an additive category $\mathcal A$ form an integer shift on $\mathrm C(\mathcal A)$ with identities as natural isomorphisms. An additive functor $F\colon\mathcal A\to\mathcal B$ induces a functor $\mathrm C(F)$ with $\mathrm C(F)(X[n])=\mathrm C(F)(X)[n]$, and the identities form a commutation structure. By {prf:ref}`thm-induced-shifts` the homotopy categories have induced shifts, and $\mathrm K(F)$ commutes with them. The same holds for the derived category of an abelian category, because the shifts of quasi-isomorphisms are quasi-isomorphisms. By {prf:ref}`thm-derived-functors-and-shifts` the right derived functor $\mathrm RF$ commutes with shifts.
1. Let $\mathcal A$ be an additive category with countable direct sums, and let $\otimes$ be a functor $\mathcal A\times\mathcal A\to\mathcal A$ that is additive in each variable. For complexes $X$ and $Y$ in $\mathcal A$ let $X\otimes Y$ be the total complex of the double complex with the objects $X^p\otimes Y^q$. By {prf:ref}`prop-properties-of-total-complexes`(3) and (4) the isomorphisms

   $$
   \sigma_{m,0}\colon X[m]\otimes Y\to(X\otimes Y)[m],\qquad\sigma_{0,n}\colon X\otimes Y[n]\to(X\otimes Y)[n]
   $$

   make $\otimes$ a functor that commutes with shifts in both variables. The isomorphism $\sigma_{m,0}$ is the identity on every summand, and $\sigma_{0,n}$ is multiplication by $(-1)^{pn}$ on the summand of $X^p\otimes Y[n]^q$.

:::

% history

Verdier considers categories with an action of a group and functors that are compatible with the actions, and takes the case of the integers for triangulated categories (Chapter I, Section 1.2, and Chapter II, Definitions 1.1.1 and 1.1.3 of {cite}`Verdier1996`). Verdier also allows signs in the compatibility, for functors of several variables. In later texts a functor between categories with a translation functor is only equipped with an isomorphism for the translation by one, for example in the definitions of Yekutieli (Section 5.1 of {cite}`Yekutieli2020`) and of the Stacks Project (Tag 014V of {cite}`StacksProject`). Verdier proves that this is the same notion (Chapter I, Proposition 1.5.14 of {cite}`Verdier1996`). For exact functors between triangulated categories Krause states that an adjoint of an exact functor is exact, and refers to a book of Neeman for the proof (Lemma 4.2.1 of {cite}`Krause2010`). The proof in the Stacks Project begins with the compatibility with the translation (Tag 0A8D of {cite}`StacksProject`).

% formalisation-note

In Mathlib, Joël Riou formalises functors that commute with shifts in `Mathlib/CategoryTheory/Shift/CommShift.lean`, for the shifts by an arbitrary additive monoid. Riou and Sophie Morel treat adjoint functors in `Adjunction.lean` in the same directory. The files `Localization.lean`, `Quotient.lean`, `Induced.lean`, `ShiftedHom.lean`, and `CommShiftTwo.lean` contain the induced shifts, the morphisms of degree $n$, and functors of two variables. The links do not cover {prf:ref}`thm-commutation-with-a-single-shift`, {prf:ref}`prop-sign-rule-for-functors-of-two-variables`, and the examples.
