(sec-homotopy-category-of-complexes)=
# The homotopy category of complexes

The homotopy category of an additive category has the complexes in that category as objects, and its
morphisms are the homotopy classes of morphisms of complexes. For example, the complex of abelian
groups with the group $\mathbb Z$ in the degrees $0$ and $1$ and with the identity as its
differential is not zero, but it is isomorphic to zero in the homotopy category, because its
identity is homotopic to zero.

This page contains the following statements.

- {prf:ref}`def-shift-of-complexes` and {prf:ref}`prop-shift-of-complexes` introduce the shift of
  complexes in an additive category.
- {prf:ref}`def-homotopy-of-complexes` and {prf:ref}`prop-homotopies-of-complexes` treat homotopies,
  and {prf:ref}`def-homotopy-category-of-complexes` and {prf:ref}`thm-homotopy-category-of-complexes`
  the homotopy category and its universal property.
- {prf:ref}`def-cylinder-of-a-complex` and {prf:ref}`thm-localisation-at-homotopy-equivalences` show
  with the cylinder that the homotopy category is the localisation at the homotopy equivalences.
- {prf:ref}`def-cone-of-a-morphism-of-complexes`, {prf:ref}`prop-universal-property-of-the-cone`, and
  {prf:ref}`prop-morphisms-of-cones` treat the cone of a morphism of complexes.
- {prf:ref}`thm-homotopy-category-is-triangulated` shows that the homotopy category is triangulated,
  and {prf:ref}`cor-contractible-cones` characterises homotopy equivalences by their cones.
- {prf:ref}`def-degreewise-split-sequence` and {prf:ref}`thm-triangles-of-degreewise-split-sequences`
  obtain the distinguished triangles from sequences of complexes that are split in each degree.
- {prf:ref}`thm-cohomology-of-cones` and {prf:ref}`thm-acyclic-complexes-in-the-homotopy-category`
  relate cones to cohomology and to quasi-isomorphisms, for complexes in an abelian category.
- {prf:ref}`ex-homotopy-category-of-complexes` contains an acyclic complex that is not contractible,
  and a morphism that is zero on the cohomology but not in the homotopy category.

Throughout, $\mathcal A$ is an additive category ({prf:ref}`def-additive-category`). We use the
cohomological notation of [](#sec-complexes-in-abelian-categories). [](#sec-chain-complexes) treats
homotopies and cones for chain complexes of modules. We describe a morphism between biproducts by a
formula such as $(x,y)\mapsto(-dx,fx+dy)$. In such a formula the letters stand for morphisms from an
arbitrary object of $\mathcal A$ to the summands. By the Yoneda lemma, the formula determines the
morphism.

## Complexes in an additive category

:::{prf:definition} Complexes in an additive category and their shifts
:label: def-shift-of-complexes

Complexes in $\mathcal A$ and their morphisms are defined as in
{prf:ref}`def-complex-in-an-abelian-category`, since this part of the definition uses only
composites and zero morphisms. They form a category $\mathrm C(\mathcal A)$. It is additive, with
the biproducts $(X\oplus Y)^n=X^n\oplus Y^n$.

Let $k$ be an integer. The *shift* $X[k]$ of a complex $X$ is the complex with

$$
X[k]^n=X^{n+k}\qquad\text{and}\qquad d_{X[k]}^n=(-1)^kd_X^{n+k}.
$$

The shift $f[k]\colon X[k]\to Y[k]$ of a morphism $f\colon X\to Y$ has the components
$f[k]^n=f^{n+k}$.
:::

For an object $A$ of $\mathcal A$, the complex with $A$ in degree $n$ and zero objects in the other
degrees is the shift $A[-n]$ of the complex $A[0]$. This agrees with the notation of
{prf:ref}`def-complex-in-one-degree`.

:::{prf:proposition} Properties of the shift
:label: prop-shift-of-complexes

The shift has the following properties.

1. The functors $X\mapsto X[k]$ are additive automorphisms of $\mathrm C(\mathcal A)$ with $X[0]=X$ and
   $X[k][l]=X[k+l]$. So they form an integer shift on $\mathrm C(\mathcal A)$ whose natural
   isomorphisms are identities.
2. Let $\mathcal A$ be abelian. Then $H^n(X[k])=H^{n+k}(X)$ for every complex $X$ in $\mathcal A$ and
   all $n$. A morphism $f$ of complexes is a quasi-isomorphism if and only if $f[k]$ is a
   quasi-isomorphism.
:::

:::{prf:proof}
(1) The signs $(-1)^k(-1)^l=(-1)^{k+l}$ give $X[k][l]=X[k+l]$. In particular $X\mapsto X[-k]$ is the
inverse of $X\mapsto X[k]$. The axioms of {prf:ref}`def-integer-shift-of-category` hold because all
the natural isomorphisms are identities.

(2) The multiplication of the differentials by $-1$ changes neither their kernels nor their images.
So the cohomology of $X[k]$ in degree $n$ is that of $X$ in degree $n+k$, and
$H^n(f[k])=H^{n+k}(f)$.
:::

## Homotopies

:::{prf:definition} Homotopies of morphisms of complexes
:label: def-homotopy-of-complexes

Let $f,g\colon X\to Y$ be morphisms of complexes in $\mathcal A$. A *homotopy* from $f$ to $g$ is a
family $h$ of morphisms $h^n\colon X^n\to Y^{n-1}$ with

$$
f^n-g^n=d_Y^{n-1}h^n+h^{n+1}d_X^n\qquad\text{for all }n.
$$

The morphisms $f$ and $g$ are *homotopic*, written $f\simeq g$, if such a homotopy exists, and $f$
is *null-homotopic* if $f\simeq0$. A morphism $f\colon X\to Y$ is a *homotopy equivalence* if there
is a morphism $g\colon Y\to X$ with $gf\simeq1_X$ and $fg\simeq1_Y$. A complex $X$ is *contractible*
if $1_X\simeq0$.
:::

We usually omit the degrees and write $f-g=dh+hd$. No condition relates $h$ to the differentials, so
$h$ is in general not a morphism of complexes.

:::{prf:proposition} Calculus of homotopies
:label: prop-homotopies-of-complexes

Homotopies are compatible with the operations on complexes in the following sense.

1. The null-homotopic morphisms $X\to Y$ form a subgroup of the group of all morphisms $X\to Y$. If
   $f\colon X\to Y$ is null-homotopic, then so are $vf$ and $fu$ for all morphisms of complexes
   $v\colon Y\to Y'$ and $u\colon X'\to X$, and so are the shifts $f[k]$.
2. Let $F\colon\mathcal A\to\mathcal B$ be an additive functor between additive categories. If $f$ is
   null-homotopic, then so is the morphism $F(f)$ with the components $F(f^n)$.
3. Let $\mathcal A$ be abelian. Homotopic morphisms $f$ and $g$ satisfy $H^n(f)=H^n(g)$ for all $n$. So
   every homotopy equivalence is a quasi-isomorphism, and every contractible complex is acyclic.
:::

:::{prf:proof}
(1) If $f=dh+hd$ and $f'=dh'+h'd$, then $f-f'=d(h-h')+(h-h')d$. Moreover $vf=vdh+vhd=d(vh)+(vh)d$
and $fu=dhu+hdu=d(hu)+(hu)d$. For the shift by $k$ the homotopy is $(-1)^kh$, since the
differentials of $X[k]$ and $Y[k]$ are $(-1)^kd$.

(2) We apply $F$ to the equation $f=dh+hd$.

(3) Let $f-g=dh+hd$. A generalised element $x$ of $X^n$ with $dx=0$ satisfies $fx-gx=d(hx)$, which
has the class $0$. So $H^n(f)=H^n(g)$. A homotopy equivalence $f$ with $gf\simeq1$ and $fg\simeq1$
therefore gives isomorphisms $H^n(f)$ with the inverses $H^n(g)$. If $1_X\simeq0$, the identity of
$H^n(X)$ is zero.
:::

:::{prf:definition} Homotopy category
:label: def-homotopy-category-of-complexes

The *homotopy category* $\mathrm K(\mathcal A)$ has the complexes in $\mathcal A$ as objects. Its
morphisms $X\to Y$ are the homotopy classes of morphisms of complexes, so that

$$
\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,Y)=\mathrm{Hom}_{\mathrm C(\mathcal A)}(X,Y)/\{f:f\simeq0\}.
$$

The composition is induced by that of $\mathrm C(\mathcal A)$, which is possible by
{prf:ref}`prop-homotopies-of-complexes`(1). The *quotient functor*
$\mathrm C(\mathcal A)\to\mathrm K(\mathcal A)$ is the identity on objects, and it maps a morphism
to its homotopy class.
:::

:::{prf:theorem} Properties of the homotopy category
:label: thm-homotopy-category-of-complexes

The homotopy category has the following properties.

1. The category $\mathrm K(\mathcal A)$ is additive, and the quotient functor is additive. It maps the
   biproducts of $\mathrm C(\mathcal A)$ to biproducts. A morphism of complexes is an isomorphism in
   $\mathrm K(\mathcal A)$ if and only if it is a homotopy equivalence, and a complex is zero in
   $\mathrm K(\mathcal A)$ if and only if it is contractible.
2. Let $G\colon\mathrm C(\mathcal A)\to\mathcal D$ be a functor with $G(f)=G(g)$ for all homotopic
   morphisms $f$ and $g$. There is a unique functor
   $\overline G\colon\mathrm K(\mathcal A)\to\mathcal D$ whose composite with the quotient functor is
   $G$.
3. The shifts of complexes induce an integer shift on $\mathrm K(\mathcal A)$, by additive functors
   $X\mapsto X[k]$. An additive functor $F\colon\mathcal A\to\mathcal B$ between additive categories
   induces an additive functor $\mathrm K(F)\colon\mathrm K(\mathcal A)\to\mathrm K(\mathcal B)$ that
   commutes with the shifts. If $\mathcal A$ is abelian, the cohomology gives additive functors
   $H^n\colon\mathrm K(\mathcal A)\to\mathcal A$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-homotopies-of-complexes`(1) the sets of morphisms are quotient groups and the
composition is bilinear. The equations for the projections and injections of a biproduct are
preserved by the quotient functor. The assertion on isomorphisms is the definition of a homotopy
equivalence. An object of an additive category is zero if and only if its identity is zero.

(2) The functor $\overline G$ has to be $G$ on objects and to map the class of $f$ to $G(f)$. This
is well defined by the assumption, and it is a functor since $G$ is one.

(3) The functors $X\mapsto X[k]$ and $F$ on complexes have values in complexes, and we compose them
with the quotient functors. By {prf:ref}`prop-homotopies-of-complexes` the composites and the
functors $H^n$ map homotopic morphisms to the same morphism. So they factor through
$\mathrm K(\mathcal A)$ by (2). The equations $X[k][l]=X[k+l]$ and $F(X[k])=F(X)[k]$ hold in
$\mathrm C(\mathcal A)$ and in $\mathrm C(\mathcal B)$.
:::

## The cylinder

:::{prf:definition} Cylinder of a complex
:label: def-cylinder-of-a-complex

The *cylinder* of a complex $X$ in $\mathcal A$ is the complex $\mathrm{Cyl}(X)$ with

$$
\mathrm{Cyl}(X)^n=X^n\oplus X^{n+1}\oplus X^n,\qquad d(a,x,b)=(da+x,\,-dx,\,db-x).
$$

It has the morphisms of complexes $i_0,i_1\colon X\to\mathrm{Cyl}(X)$ with $i_0a=(a,0,0)$ and
$i_1b=(0,0,b)$, and the morphism $\pi\colon\mathrm{Cyl}(X)\to X$ with $\pi(a,x,b)=a+b$.
:::

The equation $d^2=0$ follows from $d(da+x)-dx=0$ and $d(db-x)+dx=0$. Moreover
$\pi d(a,x,b)=da+db=d\pi(a,x,b)$, so $\pi$ is a morphism of complexes, and $\pi i_0=\pi i_1=1_X$.

:::{prf:theorem} The homotopy category as a localisation
:label: thm-localisation-at-homotopy-equivalences

The cylinder of a complex $X$ in $\mathcal A$ describes homotopies and makes them trivial for
functors that invert homotopy equivalences.

1. For every complex $Y$ in $\mathcal A$ the map $\varphi\mapsto(\varphi i_0,\varphi i_1,h)$, where
   $h^{n+1}x=\varphi^n(0,x,0)$, is a bijection from the morphisms of complexes
   $\varphi\colon\mathrm{Cyl}(X)\to Y$ onto the triples $(f,g,h)$ of two morphisms $f,g\colon X\to Y$
   and a homotopy $h$ from $f$ to $g$.
2. The morphisms $i_0$, $i_1$, and $\pi$ are homotopy equivalences.
3. A functor $G$ from $\mathrm C(\mathcal A)$ to a category inverts all homotopy equivalences if and
   only if $G(f)=G(g)$ for all homotopic morphisms $f$ and $g$. So the quotient functor
   $\mathrm C(\mathcal A)\to\mathrm K(\mathcal A)$ is a localisation of $\mathrm C(\mathcal A)$ at the
   class of homotopy equivalences.
:::

:::{prf:proof}
(1) A family of morphisms $\varphi^n\colon\mathrm{Cyl}(X)^n\to Y^n$ has the form
$\varphi(a,x,b)=fa+hx+gb$. We have

$$
d\varphi(a,x,b)=dfa+dhx+dgb,\qquad\varphi d(a,x,b)=fda+fx-hdx+gdb-gx.
$$

These are equal for all $a$, $x$, and $b$ if and only if $df=fd$, $dg=gd$, and $f-g=dh+hd$.

(2) Let $k(a,x,b)=(0,-b,0)$. Then

$$
(dk+kd)(a,x,b)=(-b,db,b)+(0,x-db,0)=(-b,x,b)=(a,x,b)-i_0\pi(a,x,b).
$$

So $i_0\pi\simeq1$, and $\pi i_0=1$. Hence $\pi$ and $i_0$ are inverse to each other in
$\mathrm K(\mathcal A)$. Since $\pi i_1=1$, the morphism $i_1$ is an isomorphism there as well.

(3) Suppose that $G$ inverts the homotopy equivalences. Since $G(\pi)G(i_0)=1=G(\pi)G(i_1)$ and
$G(\pi)$ is an isomorphism, $G(i_0)=G(i_1)$. For a homotopy from $f$ to $g$ let $\varphi$ be the
morphism of (1). Then $G(f)=G(\varphi)G(i_0)=G(\varphi)G(i_1)=G(g)$. Conversely, if $G$ maps
homotopic morphisms to the same morphism, then it factors through $\mathrm K(\mathcal A)$ by
{prf:ref}`thm-homotopy-category-of-complexes`(2), and homotopy equivalences are isomorphisms there.

Let $W$ be the class of homotopy equivalences. By the first assertion and
{prf:ref}`thm-homotopy-category-of-complexes`(2), every functor on $\mathrm C(\mathcal A)$ that
inverts $W$ factors uniquely through $\mathrm K(\mathcal A)$. The canonical functor
$\mathrm C(\mathcal A)\to\mathrm C(\mathcal A)[W^{-1}]$ has the same property by
{prf:ref}`thm-existence-of-categorical-localisation`. Hence the functor
$\mathrm C(\mathcal A)[W^{-1}]\to\mathrm K(\mathcal A)$ induced by the quotient functor is an
isomorphism of categories.
:::

## The cone of a morphism

:::{prf:definition} Cone of a morphism of complexes
:label: def-cone-of-a-morphism-of-complexes

The *cone* of a morphism $f\colon X\to Y$ of complexes in $\mathcal A$ is the complex
$\mathrm{Cone}(f)$ with

$$
\mathrm{Cone}(f)^n=X^{n+1}\oplus Y^n,\qquad d(x,y)=(-dx,\,fx+dy).
$$

It has the morphisms of complexes $i_f\colon Y\to\mathrm{Cone}(f)$ and
$p_f\colon\mathrm{Cone}(f)\to X[1]$ with $i_fy=(0,y)$ and $p_f(x,y)=x$. The triangle

$$
T(f)=\bigl(X\xrightarrow{\;f\;}Y\xrightarrow{\;i_f\;}\mathrm{Cone}(f)\xrightarrow{\;-p_f\;}X[1]\bigr)
$$

is called the *triangle of the cone* of $f$.
:::

We have $d^2(x,y)=(ddx,-fdx+dfx+ddy)=0$. The projection $p_f$ is a morphism of complexes since
$p_fd(x,y)=-dx$, which is the differential of $X[1]$ applied to $x$. The sign in $T(f)$ is chosen so
that {prf:ref}`thm-cohomology-of-cones`(2) holds without a sign. If $f$ is replaced by a homotopic
morphism, the cone changes only by an isomorphism that commutes with $i_f$ and $p_f$
({prf:ref}`prop-morphisms-of-cones`(2)).

:::{prf:proposition} Universal property of the cone
:label: prop-universal-property-of-the-cone

Let $f\colon X\to Y$ be a morphism of complexes in $\mathcal A$, and let $W$ be a complex in
$\mathcal A$.

1. The formula $\varphi(x,y)=hx+gy$ defines a bijection from the pairs $(g,h)$ of a morphism
   $g\colon Y\to W$ and a homotopy $h$ from $gf$ to $0$ onto the morphisms of complexes
   $\varphi\colon\mathrm{Cone}(f)\to W$.
2. The formula $\psi w=(aw,bw)$ defines a bijection from the pairs $(a,b)$ of a morphism
   $a\colon W\to X[1]$ and a homotopy $b$ from $f[1]a$ to $0$ onto the morphisms of complexes
   $\psi\colon W\to\mathrm{Cone}(f)$.
3. The complex $\mathrm{Cone}(1_X)$ is contractible. The morphism $f$ is null-homotopic if and only if
   it factors through $i_{1_X}\colon X\to\mathrm{Cone}(1_X)$.
:::

:::{prf:proof}
(1) Let $\varphi^n\colon X^{n+1}\oplus Y^n\to W^n$ be morphisms, with the components
$h^{n+1}\colon X^{n+1}\to W^n$ and $g^n\colon Y^n\to W^n$. Then

$$
d\varphi(x,y)=dhx+dgy,\qquad\varphi d(x,y)=-hdx+gfx+gdy.
$$

These are equal for all $x$ and $y$ if and only if $dg=gd$ and $gf=dh+hd$.

(2) Let $a^n\colon W^n\to X^{n+1}$ and $b^n\colon W^n\to Y^n$ be morphisms. Then
$d\psi w=(-daw,faw+dbw)$ and $\psi dw=(adw,bdw)$. These are equal if and only if $ad=-da$ and
$fa=-db+bd$. The first equation says that $a$ is a morphism to $X[1]$, and the second one says that
$b$ is a homotopy from $f[1]a$ to $0$, since the differential of $Y[1]$ is $-d$.

(3) Let $s(x,y)=(y,0)$ on $\mathrm{Cone}(1_X)$. Then $(ds+sd)(x,y)=(-dy,y)+(x+dy,0)=(x,y)$, so $s$
is a homotopy from the identity to $0$. By (1) for the morphism $1_X$, the homotopies from $f$ to
$0$ correspond to the morphisms $\varphi\colon\mathrm{Cone}(1_X)\to Y$ with $\varphi i_{1_X}=f$.
:::

:::{prf:proposition} Morphisms of cones
:label: prop-morphisms-of-cones

Let $f\colon X\to Y$, $f'\colon X'\to Y'$, $u\colon X\to X'$, and $v\colon Y\to Y'$ be morphisms of
complexes in $\mathcal A$, and let $s$ be a homotopy from $vf$ to $f'u$.

1. The formula $c(x,y)=(ux,vy+sx)$ defines a morphism of complexes
   $c\colon\mathrm{Cone}(f)\to\mathrm{Cone}(f')$ with $ci_f=i_{f'}v$ and $p_{f'}c=u[1]p_f$.
2. If $u$ and $v$ are isomorphisms of complexes, then $c$ is an isomorphism.
3. There is an isomorphism $\theta\colon\mathrm{Cone}(f)[k]\to\mathrm{Cone}(f[k])$ of complexes with
   $\theta(x,y)=((-1)^kx,y)$, and it satisfies $\theta i_f[k]=i_{f[k]}$ and
   $p_{f[k]}\theta=(-1)^kp_f[k]$. An additive functor $F\colon\mathcal A\to\mathcal B$ between additive
   categories satisfies $F(\mathrm{Cone}(f))=\mathrm{Cone}(F(f))$, and it maps $i_f$ and $p_f$ to
   $i_{F(f)}$ and $p_{F(f)}$.
:::

:::{prf:proof}
(1) We have

$$
cd(x,y)=(-udx,\,vfx+vdy-sdx),\qquad dc(x,y)=(-dux,\,f'ux+dvy+dsx).
$$

These are equal since $vf-f'u=ds+sd$. The other equations are clear.

(2) The inverse of $c$ is $(x',y')\mapsto(u^{-1}x',v^{-1}y'-v^{-1}su^{-1}x')$.

(3) The differential of $\mathrm{Cone}(f)[k]$ is $(x,y)\mapsto(-1)^k(-dx,fx+dy)$, and that of
$\mathrm{Cone}(f[k])$ is $(x,y)\mapsto(-(-1)^kdx,fx+(-1)^kdy)$. Both composites with $\theta$ are
$(x,y)\mapsto(-dx,(-1)^k(fx+dy))$. The assertion on $F$ holds because $F$ preserves biproducts.
:::

## The triangulated structure

:::{prf:theorem} The homotopy category is triangulated
:label: thm-homotopy-category-is-triangulated

A triangle in $\mathrm K(\mathcal A)$ is called *distinguished* if it is isomorphic in
$\mathrm K(\mathcal A)$ to the triangle $T(f)$ of the cone of a morphism $f$ of complexes. With
these triangles $\mathrm K(\mathcal A)$ is a triangulated category. For an additive functor
$F\colon\mathcal A\to\mathcal B$ between additive categories, $\mathrm K(F)$ maps distinguished
triangles to distinguished triangles.
:::

:::{prf:proof}
We check the axioms of {prf:ref}`def-pretriangulated-category` and
{prf:ref}`def-triangulated-category`.

*Existence.* The class is closed under isomorphisms by definition, and every morphism of
$\mathrm K(\mathcal A)$ is the class of some $f$ and begins the triangle $T(f)$. The complex
$\mathrm{Cone}(1_X)$ is contractible by {prf:ref}`prop-universal-property-of-the-cone`(3), so
$T(1_X)$ is isomorphic to $X\xrightarrow{1}X\to0\to X[1]$.

*Rotation.* We show that the rotation
$Y\xrightarrow{i_f}\mathrm{Cone}(f)\xrightarrow{-p_f}X[1]\xrightarrow{-f[1]}Y[1]$ of $T(f)$ is
isomorphic to $T(i_f)$. The complex $\mathrm{Cone}(i_f)$ has the objects
$Y^{n+1}\oplus X^{n+1}\oplus Y^n$ and the differential $d(y',x,y)=(-dy',-dx,y'+fx+dy)$. We define

$$
\begin{gathered}
\alpha\colon\mathrm{Cone}(i_f)\to X[1],\qquad\alpha(y',x,y)=-x,\\
\beta\colon X[1]\to\mathrm{Cone}(i_f),\qquad\beta x=(fx,-x,0).
\end{gathered}
$$

Both are morphisms of complexes, since $\alpha d(y',x,y)=dx=-d\alpha(y',x,y)$ and
$d\beta x=(-dfx,dx,0)=\beta(-dx)$. We have $\alpha\beta=1$. For $s(y',x,y)=(y,0,0)$ we find

$$
\begin{aligned}
(ds+sd)(y',x,y)&=(-dy,0,y)+(y'+fx+dy,0,0)=(y'+fx,0,y)\\
&=(y',x,y)-\beta\alpha(y',x,y).
\end{aligned}
$$

So $\alpha$ and $\beta$ are inverse to each other in $\mathrm K(\mathcal A)$. Moreover
$\alpha i_{i_f}=-p_f$ and $-p_{i_f}\beta=-f[1]$. So $\alpha$ with the identities of $Y$,
$\mathrm{Cone}(f)$, and $Y[1]$ gives the desired isomorphism. Hence rotations of distinguished
triangles are distinguished.

Conversely, let the rotation of a triangle
$T=(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1])$ be distinguished. After two more
rotations, $(-f[1],-g[1],-h[1])$ is distinguished. By {prf:ref}`prop-morphisms-of-cones`(3), for
every distinguished triangle $(f',g',h')$ and every $k$ the triangle $(f'[k],g'[k],(-1)^kh'[k])$ is
distinguished. For $k=-1$ we find that $(-f,-g,h)$ is distinguished. It is isomorphic to $T$ by
$1_X$, $-1_Y$, and $1_Z$.

*Morphisms.* It suffices to consider two triangles $T(f)$ and $T(f')$. A commutative first square in
$\mathrm K(\mathcal A)$ is given by morphisms $u$ and $v$ with $vf\simeq f'u$. A homotopy $s$ from
$vf$ to $f'u$ defines $c$ as in {prf:ref}`prop-morphisms-of-cones`(1), and $(u,v,c)$ is a morphism
of triangles.

*Octahedron.* Let $f\colon X\to Y$ and $g\colon Y\to Z$ be morphisms of complexes. It suffices to
consider the triangles $T(f)$, $T(gf)$, and $T(g)$, since a morphism of $\mathrm K(\mathcal A)$
begins only one distinguished triangle up to isomorphism, which follows from the axioms that are
already proved ({prf:ref}`prop-comparison-of-distinguished-completions`). We define

$$
\begin{gathered}
a\colon\mathrm{Cone}(f)\to\mathrm{Cone}(gf),\qquad a(x,y)=(x,gy),\\
b\colon\mathrm{Cone}(gf)\to\mathrm{Cone}(g),\qquad b(x,z)=(fx,z).
\end{gathered}
$$

They are morphisms as in {prf:ref}`prop-morphisms-of-cones`(1) with $s=0$. So $(1_X,g,a)$ and
$(f,1_Z,b)$ are morphisms of triangles. It remains to show that

$$
\mathrm{Cone}(f)\xrightarrow{\;a\;}\mathrm{Cone}(gf)\xrightarrow{\;b\;}\mathrm{Cone}(g)\xrightarrow{\;w\;}\mathrm{Cone}(f)[1],\qquad w(y,z)=(0,-y),
$$

is distinguished, since $w=i_f[1](-p_g)$. We compare it with $T(a)$. The complex $\mathrm{Cone}(a)$
has the objects $X^{n+2}\oplus Y^{n+1}\oplus X^{n+1}\oplus Z^n$ and the differential

$$
d(x',y',x,z)=(dx',\,-fx'-dy',\,x'-dx,\,gy'+gfx+dz).
$$

We define

$$
\begin{gathered}
\alpha\colon\mathrm{Cone}(a)\to\mathrm{Cone}(g),\qquad\alpha(x',y',x,z)=(y'+fx,z),\\
\beta\colon\mathrm{Cone}(g)\to\mathrm{Cone}(a),\qquad\beta(y,z)=(0,y,0,z).
\end{gathered}
$$

The equations

$$
\begin{gathered}
\alpha d(x',y',x,z)=(-dy'-fdx,\,gy'+gfx+dz)=d\alpha(x',y',x,z),\\
d\beta(y,z)=(0,-dy,0,gy+dz)=\beta d(y,z)
\end{gathered}
$$

show that they are morphisms of complexes. We have $\alpha\beta=1$. Let $s(x',y',x,z)=(x,0,0,0)$.
Then

$$
\begin{aligned}
(ds+sd)(x',y',x,z)&=(dx,-fx,x,0)+(x'-dx,0,0,0)=(x',-fx,x,0)\\
&=(x',y',x,z)-\beta\alpha(x',y',x,z).
\end{aligned}
$$

So $\alpha$ is an isomorphism in $\mathrm K(\mathcal A)$ with the inverse $\beta$. Moreover
$\alpha i_a=b$ and $-p_a\beta=w$. Hence the triangle is isomorphic to $T(a)$.

The last assertion follows from {prf:ref}`prop-morphisms-of-cones`(3), since $\mathrm K(F)$ maps
$T(f)$ to $T(F(f))$.
:::

:::{prf:corollary} Homotopy equivalences and contractible cones
:label: cor-contractible-cones

A morphism $f\colon X\to Y$ of complexes in $\mathcal A$ is a homotopy equivalence if and only if
$\mathrm{Cone}(f)$ is contractible. In the situation of {prf:ref}`prop-morphisms-of-cones`, if two
of the morphisms $u$, $v$, and $c$ are homotopy equivalences, then so is the third.
:::

:::{prf:proof}
The morphisms $(u,v,c)$ form a morphism of the distinguished triangles $T(f)$ and $T(f')$, so the
second assertion is {prf:ref}`thm-isomorphisms-of-distinguished-triangles`. For the first one
consider the morphism of triangles

$$
(f,1_Y,0)\colon T(f)\to\bigl(Y\xrightarrow{1}Y\to0\to Y[1]\bigr).
$$

Its last square commutes, because $f[1]p_f$ is zero in $\mathrm K(\mathcal A)$, by
{prf:ref}`lem-successive-arrows-in-distinguished-triangles` for $T(f)$. By
{prf:ref}`thm-isomorphisms-of-distinguished-triangles` the morphism $f$ is an isomorphism in
$\mathrm K(\mathcal A)$ if and only if $\mathrm{Cone}(f)\to0$ is one.
:::

## Sequences that are split in each degree

:::{prf:definition} Degreewise split sequences of complexes
:label: def-degreewise-split-sequence

A *degreewise split sequence* of complexes in $\mathcal A$ consists of morphisms of complexes
$X\xrightarrow{i}Y\xrightarrow{q}Z$ and of morphisms $s^n\colon Z^n\to Y^n$ and
$r^n\colon Y^n\to X^n$ of $\mathcal A$ for all $n$ with

$$
qi=0,\qquad ri=1,\qquad qs=1,\qquad ir+sq=1
$$

in each degree. The morphisms $s^n$ and $r^n$ need not commute with the differentials. The
*connecting morphism* of the sequence is the family $\partial$ of the morphisms

$$
\partial^n=r^{n+1}d_Y^ns^n\colon Z^n\to X^{n+1}.
$$
:::

:::{prf:theorem} Triangles of degreewise split sequences
:label: thm-triangles-of-degreewise-split-sequences

Let $X\xrightarrow{i}Y\xrightarrow{q}Z$ with $s$ and $r$ be a degreewise split sequence of complexes
in $\mathcal A$.

1. The connecting morphism is a morphism of complexes $\partial\colon Z\to X[1]$ with $ds-sd=i\partial$
   in each degree.
2. The triangle $X\xrightarrow{i}Y\xrightarrow{q}Z\xrightarrow{\partial}X[1]$ is distinguished in
   $\mathrm K(\mathcal A)$. The morphism $\mathrm{Cone}(i)\to Z$ given by $(x,y)\mapsto qy$ is a
   homotopy equivalence.
3. Every distinguished triangle in $\mathrm K(\mathcal A)$ is isomorphic to the triangle of a
   degreewise split sequence.
4. The morphism $i$ is a homotopy equivalence if and only if $Z$ is contractible, and $q$ is a homotopy
   equivalence if and only if $X$ is contractible.
:::

:::{prf:proof}
(1) Since $qds=dqs=d$, we have $ds=(ir+sq)ds=i\partial+sd$. Therefore

$$
0=dds=di\partial+dsd=id\partial+(i\partial+sd)d=i(d\partial+\partial d).
$$

We compose with $r$ and find $\partial d=-d\partial$, which says that $\partial$ is a morphism to
$X[1]$.

(2) By {prf:ref}`prop-universal-property-of-the-cone`(1) the formula $\varphi(x,y)=qy$ defines a
morphism of complexes $\varphi\colon\mathrm{Cone}(i)\to Z$, since $qi=0$. Let
$\psi z=(-\partial z,sz)$. By (1)

$$
d\psi z=(d\partial z,\,-i\partial z+dsz)=(-\partial dz,\,sdz)=\psi dz.
$$

So $\psi\colon Z\to\mathrm{Cone}(i)$ is a morphism of complexes, and $\varphi\psi=qs=1$. For
$k(x,y)=(ry,0)$ we find

$$
(dk+kd)(x,y)=(-dry,iry)+(x+rdy,0)=(x+rdy-dry,\,iry).
$$

Since $rdy=rd(ir+sq)y=dry+\partial qy$, the right-hand side is
$(x+\partial qy,iry)=(x,y)-\psi\varphi(x,y)$. So $\varphi$ and $\psi$ are inverse to each other in
$\mathrm K(\mathcal A)$. Moreover $\varphi i_i=q$ and $-p_i\psi=\partial$. Hence $T(i)$ is
isomorphic to the triangle in the statement.

(3) It suffices to consider the triangle $T(f)$ of a morphism $f\colon X\to Y$. Let
$Y'=Y\oplus\mathrm{Cone}(1_X)$, and let $j\colon X\to Y'$ be the morphism with $jx=(fx,(0,x))$. The
projection $\pi\colon Y'\to Y$ is a homotopy equivalence, since $\mathrm{Cone}(1_X)$ is
contractible, and $\pi j=f$. The morphisms $r(y,(x',x))=x$ satisfy $rj=1$ in each degree. Let
$Z^n=Y^n\oplus X^{n+1}$, and let

$$
\begin{gathered}
q(y,(x',x))=(y-fx,x'),\qquad s(y,x')=(y,(x',0)),\\
d(y,x')=(dy-fx',-dx').
\end{gathered}
$$

Then $d^2=0$ on $Z$, $qj=0$, $qs=1$, and $jr+sq=1$. Moreover

$$
qd(y,(x',x))=q(dy,(-dx',x'+dx))=(dy-fx'-fdx,-dx')=dq(y,(x',x)).
$$

So $X\xrightarrow{j}Y'\xrightarrow{q}Z$ is a degreewise split sequence. By (2) its triangle is
distinguished. Its first morphism $j$ is isomorphic to $f$ in $\mathrm K(\mathcal A)$ by $1_X$ and
$\pi$, so the triangle is isomorphic to $T(f)$ by
{prf:ref}`prop-comparison-of-distinguished-completions`.

(4) By (2) the complex $Z$ is isomorphic to $\mathrm{Cone}(i)$ in $\mathrm K(\mathcal A)$, so the
first assertion is {prf:ref}`cor-contractible-cones`. By rotation
$Y\xrightarrow{q}Z\xrightarrow{\partial}X[1]\to Y[1]$ is distinguished, so $\mathrm{Cone}(q)$ is
isomorphic to $X[1]$ in $\mathrm K(\mathcal A)$, by
{prf:ref}`prop-comparison-of-distinguished-completions`. The shift $X[1]$ is contractible if and
only if $X$ is.
:::

For example, $Y\xrightarrow{i_f}\mathrm{Cone}(f)\xrightarrow{p_f}X[1]$ with $sx=(x,0)$ and
$r(x,y)=y$ is a degreewise split sequence for every morphism $f\colon X\to Y$. Its connecting
morphism is $f[1]$, because $rdsx=fx$.

## Cones, cohomology, and quasi-isomorphisms

:::{prf:theorem} Cohomology of cones
:label: thm-cohomology-of-cones

Let $\mathcal A$ be abelian.

1. For every distinguished triangle $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1]$ in
   $\mathrm K(\mathcal A)$ the sequence of the morphisms $H^n(f)$, $H^n(g)$, and $H^n(h)$,

   $$
   \cdots\to H^n(X)\to H^n(Y)\to H^n(Z)\to H^{n+1}(X)\to H^{n+1}(Y)\to\cdots,
   $$

   is exact.
2. Let $0\to X\xrightarrow{f}Y\xrightarrow{g}Z\to0$ be an exact sequence of complexes in $\mathcal A$.
   The morphism $\varphi\colon\mathrm{Cone}(f)\to Z$ with $\varphi(x,y)=gy$ is a quasi-isomorphism, and

   $$
   \delta^nH^n(\varphi)=H^n(-p_f)\colon H^n(\mathrm{Cone}(f))\to H^{n+1}(X),
   $$

   where $\delta^n$ is the connecting morphism of {prf:ref}`thm-long-exact-cohomology-sequence`. So the
   long exact sequence of (1) for $T(f)$ is isomorphic to the long exact cohomology sequence.
:::

:::{prf:proof}
(1) It suffices to consider $T(f)$. The sequence
$0\to Y\xrightarrow{i_f}\mathrm{Cone}(f)\xrightarrow{p_f}X[1]\to0$ is exact in each degree. Its
connecting morphism $H^{n-1}(X[1])=H^n(X)\to H^n(Y)$ is $H^n(f)$: for a generalised element $x$ of
$X^n$ with $dx=0$ we can take the lift $(x,0)$, and $d(x,0)=(0,fx)$. So the assertion follows from
{prf:ref}`thm-long-exact-cohomology-sequence`(2). The sign of $-p_f$ does not change the exactness.

(2) By {prf:ref}`prop-universal-property-of-the-cone`(1), $\varphi$ is a morphism of complexes, and
it is an epimorphism since $g$ is one. Since $f$ is a kernel of $g$, the kernel of $\varphi$
consists in degree $n$ of the pairs $(x,fx')$ with generalised elements $x$ of $X^{n+1}$ and $x'$ of
$X^n$, and $(x,x')\mapsto(x,fx')$ is an isomorphism from $\mathrm{Cone}(1_X)$ onto this kernel. It
is acyclic by {prf:ref}`prop-universal-property-of-the-cone`(3) and
{prf:ref}`prop-homotopies-of-complexes`(3), so $\varphi$ is a quasi-isomorphism by
{prf:ref}`thm-two-out-of-three-for-complexes`(2). Let $(x,y)$ be a generalised element of
$\mathrm{Cone}(f)^n$ with $d(x,y)=0$. Then $dy=-fx=f(-x)$. So $y$ is a lift of $z=gy$, and
{prf:ref}`thm-long-exact-cohomology-sequence`(1) gives $\delta^n[gy]=[-x]$, which is
$H^n(-p_f)[(x,y)]$.
:::

:::{prf:theorem} Acyclic complexes and quasi-isomorphisms
:label: thm-acyclic-complexes-in-the-homotopy-category

Let $\mathcal A$ be abelian. A morphism $f$ of $\mathrm K(\mathcal A)$ is called a
*quasi-isomorphism* if $H^n(f)$ is an isomorphism for all $n$.

1. A morphism $f$ of complexes in $\mathcal A$ is a quasi-isomorphism if and only if $\mathrm{Cone}(f)$
   is acyclic.
2. Being acyclic is invariant under isomorphisms in $\mathrm K(\mathcal A)$ and under shifts. If two of
   the complexes $X$, $Y$, and $Z$ in a distinguished triangle $X\to Y\to Z\to X[1]$ are acyclic, then
   so is the third. A biproduct $X\oplus Y$ is acyclic if and only if $X$ and $Y$ are acyclic.
3. Let $(u,v,w)$ be a morphism of distinguished triangles in $\mathrm K(\mathcal A)$. If two of the
   morphisms $u$, $v$, and $w$ are quasi-isomorphisms, then so is the third.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-cohomology-of-cones`(1) for $T(f)$, the objects $H^n(\mathrm{Cone}(f))$ are all
zero if and only if every $H^n(f)$ is a monomorphism and an epimorphism.

(2) The functors $H^n$ are defined on $\mathrm K(\mathcal A)$, are additive, and satisfy
$H^n(X[1])=H^{n+1}(X)$. The assertion on triangles follows from the exact sequence of
{prf:ref}`thm-cohomology-of-cones`(1), in which each object is between two objects of the other two
complexes.

(3) The morphism of triangles induces a morphism between the two long exact sequences, so the
assertion follows from {prf:ref}`thm-five-lemma`(3).
:::

So the acyclic complexes form a full subcategory of $\mathrm K(\mathcal A)$ that is closed under
shifts and direct summands and contains the third object of a distinguished triangle if it contains
the other two. The quasi-isomorphisms are the morphisms whose cones belong to it.

:::{prf:example} Acyclic complexes and morphisms that are zero on the cohomology
:label: ex-homotopy-category-of-complexes

The following examples show that homotopies contain more information than the cohomology.

1. The exact sequence $0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$ is an acyclic complex
   of abelian groups. It is not contractible: a homotopy from the identity to $0$ would contain a
   homomorphism $h\colon\mathbb Z/2\to\mathbb Z$ whose composite with $\mathbb Z\to\mathbb Z/2$ is the
   identity of $\mathbb Z/2$, but every homomorphism $\mathbb Z/2\to\mathbb Z$ is zero. So an acyclic
   complex need not be zero in $\mathrm K(\mathcal A)$.
2. Let $P$ be the complex of abelian groups with $P^{-1}=P^0=\mathbb Z$, with $d^{-1}=2$, and with zero
   in the other degrees. The complex $P[1]$ has the group $\mathbb Z$ in the degrees $-2$ and $-1$. Let
   $f\colon P\to P[1]$ be the morphism that is the identity of $\mathbb Z$ in degree $-1$. Then
   $H^n(f)=0$ for all $n$, since the cohomology of $P$ is concentrated in degree $0$ and that of $P[1]$
   in degree $-1$. But $f$ is not null-homotopic. A homotopy would consist of two integers $a$ and $b$
   with $1=-2a+2b$, where $-2$ is the differential of $P[1]$, but the right-hand side is even.
3. Suppose that every short exact sequence in the abelian category $\mathcal A$ splits, as for vector
   spaces over a field. Let $B^n$ be the image of $d^{n-1}$. The splittings of
   $0\to B^n\to Z^n(X)\to H^n(X)\to0$ and of $0\to Z^n(X)\to X^n\to B^{n+1}\to0$ show that $X$ is
   isomorphic to the direct sum of the complex of the objects $H^n(X)$, with zero differentials, and of
   the complex with the objects $B^n\oplus B^{n+1}$ and the differentials $(b,b')\mapsto(b',0)$. The
   second complex is contractible by $(b,b')\mapsto(0,b)$. So $X$ is isomorphic to the complex of its
   cohomology objects in $\mathrm K(\mathcal A)$, and it is contractible if and only if it is acyclic.
:::

% history

Cartan and Eilenberg define homotopies of maps of complexes of modules and note that homotopic maps
induce the same homomorphisms of the homology (Chapter IV, Section 3, p. 59 of
{cite}`CartanEilenberg1956`). The cone and the cylinder have their names from topology. For a
cellular map between cell complexes, the cone of the induced map of cellular chain complexes is a
quotient of the cellular chain complex of the topological mapping cone, and the cylinder has a
similar description (Section 1.5 of {cite}`Weibel1994`).

Verdier introduced triangulated categories in his thesis on derived categories, and the homotopy
category of an additive category is his first example (Chapter I, Section 3.3, and Chapter II, 1.3.1
and 1.3.2 of {cite}`Verdier1996`). A summary of its results was distributed in 1963, he defended the
thesis in 1967, and its text appeared in print in 1996 (Preface of {cite}`Verdier1996`). According
to Weibel, Puppe had already defined stable categories in 1962, which satisfy the axioms of a
triangulated category except for the octahedron axiom, and he discussed the category
$\mathrm K(\mathcal A)$ (Section 4.4 of {cite}`Weibel1999`). Verdier also describes the cone by the
universal property of {prf:ref}`prop-universal-property-of-the-cone` (Chapter I, Proposition 3.1.3
of {cite}`Verdier1996`). The proof of {prf:ref}`thm-homotopy-category-is-triangulated` on this page
uses explicit homotopies, as the one of Kashiwara and Schapira (Theorem 11.2.6 of
{cite}`KashiwaraSchapira2006`) does. The Stacks Project obtains the distinguished triangles from
sequences that are split in each degree (Tags 014I, 014L, 014Q, and 014S of {cite}`StacksProject`),
as in {prf:ref}`thm-triangles-of-degreewise-split-sequences`. The description of
$\mathrm K(\mathcal A)$ by the property of {prf:ref}`thm-localisation-at-homotopy-equivalences`(3),
with a proof by the cylinder, is in the book of Weibel (Proposition 10.1.2 of {cite}`Weibel1994`).

The literature uses two conventions for the last morphism in the triangle of a cone. Verdier, and
also Kashiwara and Schapira, take $p_f$ (Chapter I, 3.2.2 of {cite}`Verdier1996`; (11.1.1) of
{cite}`KashiwaraSchapira2006`). The morphisms $H^n(Z)\to H^{n+1}(X)$ that this triangle gives for a
short exact sequence of complexes are then the negatives of the connecting morphisms (Proposition
12.3.6 of {cite}`KashiwaraSchapira2006`). This page takes $-p_f$, as the Stacks Project does (Tag
014L of {cite}`StacksProject`), and there is no sign in {prf:ref}`thm-cohomology-of-cones`(2). The
two classes of distinguished triangles correspond to each other by the change of the sign of the
third morphism.

% formalisation-note

In Mathlib homotopies are defined in `Mathlib/Algebra/Homology/Homotopy.lean` and the homotopy
category in `Mathlib/Algebra/Homology/HomotopyCategory.lean`, both by Kim Morrison, for complexes of
any shape. The file `Mathlib/Algebra/Homology/HomotopyCofiber.lean`, by Joël Riou, contains the
cylinder and the cone, under the name of homotopy cofiber, and the localisation is in
`Mathlib/Algebra/Homology/Localization.lean`, also by Joël Riou. The other results are for complexes
that are indexed by the integers. They are in the directory
`Mathlib/Algebra/Homology/HomotopyCategory`, by Joël Riou: the shift in `Shift.lean` and
`ShiftSequence.lean`, the cone in `MappingCone.lean`, the axioms of a triangulated category in
`Pretriangulated.lean` and `Triangulated.lean`, the degreewise split sequences in
`DegreewiseSplit.lean`, and the relation to the cohomology in `HomologicalFunctor.lean`,
`ShortExact.lean`, and `Acyclic.lean`. The third morphism in the triangle of a cone is $-p_f$ there,
as on this page.
