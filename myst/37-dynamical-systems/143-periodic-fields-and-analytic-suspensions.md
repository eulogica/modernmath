(sec-periodic-fields-and-analytic-suspensions)=
# Periodic vector fields and analytic suspensions on tori

The suspension of a diffeomorphism is a flow on a manifold of one dimension more, which returns to a copy of the given manifold and moves
the points of this copy by the diffeomorphism. If the given manifold is a torus and the diffeomorphism can be deformed to the identity, then
the larger manifold is again a torus, and the flow comes from a differential equation whose coefficients are periodic in the time. For
example, let $T$ be the diffeomorphism of the two-dimensional torus that takes the class of $(x_1,x_2)$ to the class of
$\bigl(x_1+\frac12,\,x_2+\frac18(1-\cos4\pi x_1)\bigr)$. The solution of the equations

$$
y_1'(r)=\tfrac12,\qquad y_2'(r)=\tfrac18\bigl(1-\cos(4\pi y_1(r)-2\pi r)\bigr)
$$

that starts at the time $0$ at $(x_1,x_2)$ is $\bigl(x_1+\frac r2,\,x_2+\frac r8(1-\cos4\pi x_1)\bigr)$. At the time $1$ it arrives at a
point of the class that $T$ assigns to the class of $(x_1,x_2)$. The right-hand sides have the period $1$ in $y_1$, in $y_2$, and in the
time $r$. So the equations describe a flow on the three-dimensional torus, and this flow preserves the Haar measure, as $T$ does. No flow on
the two-dimensional torus itself takes every point in the time $1$ to its image under $T$.

This page contains, as its main results, the bijection between the vector fields on a torus that depend periodically on the time and have a
given return map $T$, and the smooth paths of diffeomorphisms that start at the identity and satisfy $I(r+1)=I(r)\circ T$
({prf:ref}`prop-periodic-field-of-a-path-of-diffeomorphisms`); the formula for the suspension of $T$ as a flow on the standard torus of one
dimension more, in terms of such a path ({prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`); the lemma that every real-analytic
diffeomorphism of a torus that is isotopic to the identity has a real-analytic path of this kind, which preserves the Haar measure if the
diffeomorphism does ({prf:ref}`lem-analytic-trivialisation-of-a-mapping-torus`); and the theorem that a real-analytic periodic field with a
given return map can be chosen as a Borel function of the return map ({prf:ref}`thm-borel-choice-of-periodic-fields`).

It also contains lifts of maps from a Euclidean space to a torus ({prf:ref}`lem-lifts-of-maps-from-a-euclidean-space-to-a-torus`); the
definition of suspension paths ({prf:ref}`def-suspension-path-of-a-diffeomorphism`), their lifts ({prf:ref}`lem-lift-of-a-suspension-path`),
and the paths that are given by flows ({prf:ref}`ex-suspension-paths-of-time-maps`); the definition of periodic fields
({prf:ref}`def-periodic-field-on-a-torus`); the result that periodic fields converge if and only if the lifts of their paths converge with
all derivatives ({prf:ref}`prop-convergence-of-suspension-paths`); the real-analytic structure of the mapping torus of a real-analytic
diffeomorphism ({prf:ref}`lem-real-analytic-structure-of-a-mapping-torus`); the suspension on the torus as a special flow
({prf:ref}`prop-suspension-on-a-torus-as-a-special-flow`); the reversal of the time ({prf:ref}`prop-reversal-of-a-suspension-path`); paths
whose lifts are entire functions ({prf:ref}`prop-entire-suspension-paths`); a Borel right inverse of a continuous map on a compact space
({prf:ref}`lem-borel-right-inverse-on-a-compact-space`); an example which shows that the choice in the theorem cannot be continuous
({prf:ref}`ex-no-continuous-choice-of-periodic-fields`); and the comparison of return maps with time maps of flows
({prf:ref}`ex-return-map-that-is-not-a-time-map` and {prf:ref}`rem-inclusion-of-maps-in-analytic-flows`).

**Conventions.** Here $d\geq1$ is an integer, $\mathbb{N}=\{0,1,2,\dots\}$, and $\pi$ denotes the projection $\mathbb{R}^k\to\mathbb{T}^k$
for every $k\geq1$. Smooth means of class $C^\infty$. The torus $\mathbb{T}^k$ carries the smooth structure for which $\pi$ is a local
diffeomorphism, and the real-analytic structure whose atlas contains the inverses of the restrictions of $\pi$ to the open cubes with sides
of length $1$. The points of $\mathbb{T}^{d+1}=\mathbb{T}^d\times\mathbb{T}$ are written as $(u,w)$, or as $(u,\pi(r))$ with
$r\in\mathbb{R}$, and the last coordinate is the time. The Haar measures of $\mathbb{T}^d$ and of $\mathbb{T}^{d+1}$ with total mass $1$ are
$\lambda$ and $\lambda_{d+1}$. The groups $\operatorname{Diff}^\infty(\mathbb{T}^d)$, $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$,
$\operatorname{Diff}^\omega(\mathbb{T}^d)$, and $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ of the smooth and of the real-analytic
diffeomorphisms, and of those that preserve $\lambda$, are those of [](#sec-groups-of-diffeomorphisms-of-compact-manifolds). They and the
spaces of smooth maps carry the $C^\infty$ topology. Two diffeomorphisms of $\mathbb{T}^d$ are isotopic if they are isotopic in
$\operatorname{Diff}^\infty(\mathbb{T}^d)$ ({prf:ref}`def-isotopy-of-diffeomorphisms`(1)). For $V\in
C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$ let $(V,1)$ be the vector field on $\mathbb{T}^{d+1}$ with the last component $1$, let $e^{t(V,1)}$
be its flow, and let $p_t^V$ and $P_V=p_1^V$ be the diffeomorphisms of $\mathbb{T}^d$ with

$$
e^{t(V,1)}(u,0)=\bigl(p_t^V(u),\pi(t)\bigr)\qquad(t\in\mathbb{R},\ u\in\mathbb{T}^d),
$$

as in {prf:ref}`cor-return-maps-of-periodic-fields`. For a smooth map $(r,x)\mapsto\Phi(r,x)$ on $\mathbb{R}\times\mathbb{R}^d$ the partial
derivative in $r$ is $\partial_r\Phi$, and $D_x\Phi(r,x)$ is the derivative of the map $\Phi(r,\cdot)$ at $x$; the notation is the same for
other letters. We write $|x|=\max_j|x_j|$ for $x\in\mathbb{R}^k$.

(sec-suspension-paths-of-diffeomorphisms)=
## Paths of diffeomorphisms

:::{prf:lemma} Lifts of maps from a Euclidean space to a torus
:label: lem-lifts-of-maps-from-a-euclidean-space-to-a-torus

Let $k\geq1$, and let $h\colon\mathbb{R}^k\to\mathbb{T}^d$ be continuous.

1. For $a\in\mathbb{R}^k$ and $b\in\mathbb{R}^d$ with $\pi(b)=h(a)$ there is exactly one continuous map $H\colon\mathbb{R}^k\to\mathbb{R}^d$
   with $\pi\circ H=h$ and $H(a)=b$. If $H$ and $H'$ are continuous maps with $\pi\circ H=h=\pi\circ H'$, then $H'-H$ is constant with a
   value in $\mathbb{Z}^d$.
1. Let $H$ be a continuous map with $\pi\circ H=h$. Then $h$ is smooth if and only if $H$ is smooth, and $h$ is real-analytic if and only if
   $H$ is real-analytic.
:::

:::{prf:proof}
(1) The space $\mathbb{R}^k$ is contractible, by the homotopy $(x,s)\mapsto sx$. So it is simply connected
({prf:ref}`prop-simply-connected-permanence`(2)), and it is path-connected and locally path-connected. The projection
$\mathbb{R}\to\mathbb{T}$ is a covering map ({prf:ref}`ex-covering-maps`(1)). So every coordinate of $h$ has exactly one lift with a
prescribed value over its value at $a$ ({prf:ref}`thm-lifting-criterion`(2)), and these lifts are the coordinates of $H$. The difference of
two maps with $\pi\circ H=h=\pi\circ H'$ is continuous and has values in the kernel $\mathbb{Z}^d$ of $\pi$. It is constant, because
$\mathbb{R}^k$ is connected.

(2) The map $\pi$ is a local diffeomorphism. So $H$ is smooth if and only if $\pi\circ H$ is ({prf:ref}`prop-local-diffeomorphisms`(3)). Let
$Q\subseteq\mathbb{R}^d$ be an open cube with sides of length $1$, and let $\sigma$ be the inverse of $\pi|_Q$. On the open set
$h^{-1}(\pi(Q))$ the coordinate expression $\sigma\circ h$ of $h$ satisfies $\pi\circ\sigma\circ h=\pi\circ H$. So $\sigma\circ h-H$ is
continuous on this set with values in $\mathbb{Z}^d$, and hence it is locally constant. So $\sigma\circ h$ is real-analytic if and only if
the restriction of $H$ to $h^{-1}(\pi(Q))$ is. These open sets, for all $Q$, cover $\mathbb{R}^k$.
:::

:::{prf:definition} Suspension path
:label: def-suspension-path-of-a-diffeomorphism

Let $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$. A *suspension path* of $T$ is a smooth map
$I\colon\mathbb{R}\times\mathbb{T}^d\to\mathbb{T}^d$, written $(r,u)\mapsto I(r)(u)$, with the following properties:

- (a) $I(r)\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ for every $r\in\mathbb{R}$;
- (b) $I(0)=\mathrm{id}$;
- (c) $I(r+1)=I(r)\circ T$ for every $r\in\mathbb{R}$.

It *preserves $\lambda$* if $I(r)$ preserves $\lambda$ for every $r\in\mathbb{R}$. It is *real-analytic* if there is a real-analytic map
$\Phi_0\colon\mathbb{R}\times\mathbb{R}^d\to\mathbb{R}^d$ with $\pi(\Phi_0(r,x))=I(r)(\pi(x))$ for all $r\in\mathbb{R}$ and
$x\in\mathbb{R}^d$.
:::

By (b) and (c) we have $I(1)=T$. If we apply (c) to $r-1$, we get $I(r-1)=I(r)\circ T^{-1}$. So by induction in both directions

$$
I(r+n)=I(r)\circ T^n\qquad(r\in\mathbb{R},\ n\in\mathbb{Z}) ,
$$ (eq-suspension-path-and-iterates)

and in particular $I(n)=T^n$. A suspension path is in general not a one-parameter group. The condition is only that the path continues after
each unit of time from $T^n$ in the same way as it starts from the identity. The maps $I(r)$ with $0\leq r\leq1$ form a smooth isotopy from
the identity to $T$ ({prf:ref}`prop-isotopies-and-isotopy-classes`(1)). So a diffeomorphism with a suspension path is isotopic to the
identity.

:::{prf:lemma} Lift of a suspension path
:label: lem-lift-of-a-suspension-path

Let $I$ be a suspension path of $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$.

1. There is exactly one continuous map $\Phi\colon\mathbb{R}\times\mathbb{R}^d\to\mathbb{R}^d$ with $\Phi(0,0)=0$ and
   $\pi(\Phi(r,x))=I(r)(\pi(x))$ for all $r\in\mathbb{R}$ and $x\in\mathbb{R}^d$. It is called the *lift* of $I$. It is smooth, and

   $$
     \Phi(0,x)=x,\qquad\Phi(r,x+m)=\Phi(r,x)+m,\qquad\Phi(r+1,x)=\Phi(r,\Phi(1,x))
   $$ (eq-rules-for-the-lift-of-a-suspension-path)

   for all $r\in\mathbb{R}$, $x\in\mathbb{R}^d$, and $m\in\mathbb{Z}^d$.
1. For every $r\in\mathbb{R}$ the map $\Phi(r,\cdot)$ is a diffeomorphism of $\mathbb{R}^d$. Let $\Psi(r,\cdot)$ be its inverse. The map
   $\Psi\colon\mathbb{R}\times\mathbb{R}^d\to\mathbb{R}^d$ is called the *inverse lift* of $I$. It is smooth,
   $\pi(\Psi(r,y))=I(r)^{-1}(\pi(y))$, and

   $$
     \Psi(0,y)=y,\qquad\Psi(r,y+m)=\Psi(r,y)+m,\qquad\Psi(r+1,y)=\Psi(1,\Psi(r,y))
   $$ (eq-rules-for-the-inverse-lift-of-a-suspension-path)

   for all $r\in\mathbb{R}$, $y\in\mathbb{R}^d$, and $m\in\mathbb{Z}^d$.
1. The path $I$ is real-analytic if and only if $\Phi$ is real-analytic. In this case $\Psi$ is real-analytic, and $T$ and all $I(r)$ belong
   to $\operatorname{Diff}^\omega(\mathbb{T}^d)$.
1. The path $I$ preserves $\lambda$ if and only if $\det D_x\Phi(r,x)=1$ for all $r\in\mathbb{R}$ and $x\in\mathbb{R}^d$.
:::

:::{prf:proof}
(1) The map $h(r,x)=I(r)(\pi(x))$ from $\mathbb{R}\times\mathbb{R}^d$ to $\mathbb{T}^d$ is smooth, and $h(0,0)=\pi(0)$. So $\Phi$ exists, is
unique, and is smooth by {prf:ref}`lem-lifts-of-maps-from-a-euclidean-space-to-a-torus`. We prove
{eq}`eq-rules-for-the-lift-of-a-suspension-path` with item (1) of this lemma. Since $I(0)=\mathrm{id}$, the maps $x\mapsto\Phi(0,x)$ and
$x\mapsto x$ are two lifts of the projection $\pi\colon\mathbb{R}^d\to\mathbb{T}^d$ with the value $0$ at $0$. So they are equal. The maps
$(r,x)\mapsto\Phi(r,x+m)$ and $\Phi$ are two lifts of $h$. So their difference is constant, and it is $m$ for $r=0$. Finally
$\pi(\Phi(1,x))=I(1)(\pi(x))=T(\pi(x))$, and hence $\pi(\Phi(r,\Phi(1,x)))=I(r)(T(\pi(x)))=I(r+1)(\pi(x))=\pi(\Phi(r+1,x))$. So the maps
$(r,x)\mapsto\Phi(r+1,x)$ and $(r,x)\mapsto\Phi(r,\Phi(1,x))$ differ by a constant. They agree for $r=0$, and so they are equal.

(2) The map $\Phi(r,\cdot)$ is a lift of $I(r)$. By {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(2) it is a diffeomorphism of
$\mathbb{R}^d$, its derivative is invertible at every point, and its inverse $\Psi(r,\cdot)$ is a lift of $I(r)^{-1}$. The map
$(r,x)\mapsto(r,\Phi(r,x))$ is a smooth bijection of $\mathbb{R}^{d+1}$ onto itself with the inverse $(r,y)\mapsto(r,\Psi(r,y))$. The
determinant of its derivative at $(r,x)$ is $\det D_x\Phi(r,x)\neq0$. So the inverse is smooth ({prf:ref}`cor-diffeomorphisms`(2)). The
equations {eq}`eq-rules-for-the-inverse-lift-of-a-suspension-path` follow from {eq}`eq-rules-for-the-lift-of-a-suspension-path`. For the
last one we take the inverses of both sides of $\Phi(r+1,\cdot)=\Phi(r,\cdot)\circ\Phi(1,\cdot)$.

(3) If $\Phi$ is real-analytic, then so is $I$ by definition. Let $I$ be real-analytic, and let $\Phi_0$ be as in
{prf:ref}`def-suspension-path-of-a-diffeomorphism`. Then $\Phi-\Phi_0$ is constant, so $\Phi$ is real-analytic. The map
$(r,x)\mapsto(r,\Phi(r,x))$ is then real-analytic with an invertible derivative at every point, and its inverse is real-analytic by
{prf:ref}`thm-real-analytic-inverse-function`(1). Every $\Phi(r,\cdot)$ is a real-analytic lift of $I(r)$, and so
$I(r)\in\operatorname{Diff}^\omega(\mathbb{T}^d)$ ({prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4)). This contains the case $T=I(1)$.

(4) By {prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3) the diffeomorphism $I(r)$ preserves $\lambda$ if and only
if the function $\det D_x\Phi(r,\cdot)$ is constant with the value $1$ or $-1$. The function $\det D_x\Phi$ is continuous on
$\mathbb{R}\times\mathbb{R}^d$, it has no zeros, and it is $1$ for $r=0$. So it is positive, and the value $-1$ does not occur.
:::

:::{prf:example} Time maps of flows
:label: ex-suspension-paths-of-time-maps

1. Let $X\in C^\infty(\mathbb{T}^d;\mathbb{R}^d)$, and let $T=e^X$ be the time map of its flow for the time $1$. Then $I(r)=e^{rX}$ is a
   suspension path of $T$. It preserves $\lambda$ if and only if $X$ is divergence-free, and it is real-analytic if $X$ is.
1. Let $a\in\mathbb{R}^d$. The translation $T(u)=u+\pi(a)$ has the suspension path $I(r)(u)=u+\pi(ra)$, with the lift $\Phi(r,x)=x+ra$ and
   the inverse lift $\Psi(r,y)=y-ra$. For $m\in\mathbb{Z}^d$ the vector $a+m$ gives the same translation, but for $m\neq0$ it gives another
   path. So a diffeomorphism that has a suspension path can have many of them.
:::

:::{prf:proof}
(1) We have $e^{0X}=\mathrm{id}$ and $e^{(r+1)X}=e^{rX}\circ e^X$, and the map $(r,u)\mapsto e^{rX}(u)$ is smooth. The other claims are
items (3) and (4) of {prf:ref}`prop-flows-of-divergence-free-fields`.

(2) This is (1) for the constant field $X=a$. For $m\neq0$ the lifts $x+ra$ and $x+r(a+m)$ are different, and so the paths are different
({prf:ref}`lem-lift-of-a-suspension-path`(1)).
:::

(sec-periodic-fields-of-suspension-paths)=
## Vector fields that are periodic in the time

:::{prf:definition} Periodic field
:label: def-periodic-field-on-a-torus

A *periodic field* on $\mathbb{T}^d$ is an element $V=(V_1,\dots,V_d)$ of $C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$. We regard it as a
vector field on $\mathbb{T}^d$ that depends on the time $w\in\mathbb{T}$, that is, as the family of the fields $V(\cdot,w)$. The field is
*spatially divergence-free* if

$$
\sum_{j=1}^d\partial_jV_j=0 .
$$

The set of the spatially divergence-free periodic fields on $\mathbb{T}^d$ is denoted by $\mathcal{W}(\mathbb{T}^d)$. The map $P_V$ is the
*return map* of $V$.
:::

The sum is the divergence of the vector field $(V,1)$ on $\mathbb{T}^{d+1}$. So $V$ is spatially divergence-free if and only if $(V,1)$ is
divergence-free. A curve $t\mapsto(\pi(y(t)),\pi(r+t))$ with a differentiable curve $y$ in $\mathbb{R}^d$ is an integral curve of $(V,1)$ if
and only if $y'(t)=V(\pi(y(t)),\pi(r+t))$ for all $t$.

:::{prf:proposition} Periodic fields and suspension paths
:label: prop-periodic-field-of-a-path-of-diffeomorphisms

Let $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$.

1. Let $I$ be a suspension path of $T$ with the lift $\Phi$ and the inverse lift $\Psi$. There is exactly one periodic field $V$ on
   $\mathbb{T}^d$ with

   $$
     \partial_r\Phi(r,x)=V\bigl(\pi(\Phi(r,x)),\pi(r)\bigr)\qquad(r\in\mathbb{R},\ x\in\mathbb{R}^d).
   $$ (eq-differential-equation-of-a-suspension-path)

   It is called the *field of* $I$, and it is given by

   $$
     V(\pi(y),\pi(r))=(\partial_r\Phi)(r,\Psi(r,y))\qquad(r\in\mathbb{R},\ y\in\mathbb{R}^d).
   $$ (eq-field-of-a-suspension-path)

   We have $I(r)=p_r^V$ for all $r\in\mathbb{R}$, and in particular $T=P_V$.
1. Conversely, if $V$ is a periodic field on $\mathbb{T}^d$, then $r\mapsto p_r^V$ is a suspension path of $P_V$, and $V$ is its field. So
   the map that takes $I$ to its field is a bijection from the set of the suspension paths of $T$ onto the set of the periodic fields $V$
   with $P_V=T$.
1. The path $I$ is real-analytic if and only if its field $V$ is real-analytic.
1. The path $I$ preserves $\lambda$ if and only if its field $V$ is spatially divergence-free.
:::

:::{prf:proof}
(1) For fixed $r$ the map $\Phi(r,\cdot)$ is a bijection of $\mathbb{R}^d$ with the inverse $\Psi(r,\cdot)$. So
{eq}`eq-differential-equation-of-a-suspension-path` and {eq}`eq-field-of-a-suspension-path` are equivalent for a map
$V\colon\mathbb{T}^{d+1}\to\mathbb{R}^d$, and there is at most one such $V$. The map

$$
W(y,r)=(\partial_r\Phi)(r,\Psi(r,y))
$$

is smooth on $\mathbb{R}^d\times\mathbb{R}$. We have to show that it is $\mathbb{Z}^{d+1}$-periodic. We differentiate the last two equations
of {eq}`eq-rules-for-the-lift-of-a-suspension-path` in $r$ and obtain $(\partial_r\Phi)(r,x+m)=(\partial_r\Phi)(r,x)$ and
$(\partial_r\Phi)(r+1,x)=(\partial_r\Phi)(r,\Phi(1,x))$. With {eq}`eq-rules-for-the-inverse-lift-of-a-suspension-path` we get

$$
\begin{aligned}
W(y+m,r)&=(\partial_r\Phi)(r,\Psi(r,y)+m)=W(y,r),\\
W(y,r+1)&=(\partial_r\Phi)\bigl(r,\Phi(1,\Psi(1,\Psi(r,y)))\bigr)=(\partial_r\Phi)(r,\Psi(r,y))=W(y,r).
\end{aligned}
$$

So there is a map $V$ on $\mathbb{T}^{d+1}$ with $V(\pi(y),\pi(r))=W(y,r)$, and it is smooth ({prf:ref}`prop-local-diffeomorphisms`(4)). By
{eq}`eq-differential-equation-of-a-suspension-path` the curve $t\mapsto(\pi(\Phi(t,x)),\pi(t))$ is an integral curve of $(V,1)$. It starts
at $(\pi(x),0)$, because $\Phi(0,x)=x$. So it is $t\mapsto e^{t(V,1)}(\pi(x),0)=(p_t^V(\pi(x)),\pi(t))$
({prf:ref}`thm-maximal-integral-curves`(2)). Hence $p_t^V(\pi(x))=\pi(\Phi(t,x))=I(t)(\pi(x))$.

(2) By {prf:ref}`cor-return-maps-of-periodic-fields`(1) we have $p_r^V\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ for all $r$. The map
$(r,u)\mapsto p_r^V(u)$ is smooth, because it is the first component of the smooth map $(r,u)\mapsto e^{r(V,1)}(u,0)$. We have
$p_0^V=\mathrm{id}$. Since $e^{(V,1)}(u,0)=(P_V(u),0)$,

$$
\begin{aligned}
\bigl(p_{r+1}^V(u),\pi(r+1)\bigr)&=e^{r(V,1)}\bigl(e^{(V,1)}(u,0)\bigr)\\
&=e^{r(V,1)}(P_V(u),0)=\bigl(p_r^V(P_V(u)),\pi(r)\bigr).
\end{aligned}
$$

So $p_{r+1}^V=p_r^V\circ P_V$, and $r\mapsto p_r^V$ is a suspension path of $P_V$. Let $\Phi$ be its lift. The curve
$t\mapsto(\pi(\Phi(t,x)),\pi(t))$ is $t\mapsto e^{t(V,1)}(\pi(x),0)$, which is an integral curve of $(V,1)$. This is
{eq}`eq-differential-equation-of-a-suspension-path`. So $V$ is the field of this path. By (1) the path is determined by its field. This
proves the last claim.

(3) If $I$ is real-analytic, then so are $\Phi$ and $\Psi$ ({prf:ref}`lem-lift-of-a-suspension-path`(3)). So $\partial_r\Phi$ and $W$ are
real-analytic ({prf:ref}`prop-rules-for-real-analytic-functions`(2) and (3)), and this means that $V$ is real-analytic. Conversely, let $V$
be real-analytic. Then so is $(V,1)$. Let $X_t$, for $t\in\mathbb{R}$, be the lift of $e^{t(V,1)}$ to $\mathbb{R}^{d+1}$ of
{prf:ref}`prop-flows-of-divergence-free-fields`(1). The map $(t,z)\mapsto X_t(z)$ is real-analytic by item (4) of that proposition. The
curves $t\mapsto X_t(x,0)$ and $t\mapsto(\Phi(t,x),t)$ start at $(x,0)$, and both are integral curves of the vector field $(V,1)\circ\pi$ on
$\mathbb{R}^{d+1}$. So they are equal, and $\Phi$ is real-analytic. By {prf:ref}`lem-lift-of-a-suspension-path`(3) the path $I$ is
real-analytic.

(4) If $V$ is spatially divergence-free, then all $I(r)=p_r^V$ preserve $\lambda$ by {prf:ref}`cor-return-maps-of-periodic-fields`(2).
Conversely, let $I$ preserve $\lambda$. For $t\in\mathbb{R}$ let

$$
X_t(y,r)=\bigl(\Phi(r+t,\Psi(r,y)),\,r+t\bigr)\qquad(y\in\mathbb{R}^d,\ r\in\mathbb{R}).
$$

We have $X_0(y,r)=(y,r)$, and by {eq}`eq-differential-equation-of-a-suspension-path` the derivative of $t\mapsto X_t(y,r)$ is
$(V,1)(\pi(X_t(y,r)))$. So $X_t$ is the lift of $e^{t(V,1)}$ of {prf:ref}`prop-flows-of-divergence-free-fields`(1). The last component of
$X_t(y,r)$ is $r+t$. So the last row of the matrix of $DX_t(y,r)$ is $(0,\dots,0,1)$, and

$$
\det DX_t(y,r)=\det D_x\Phi(r+t,\Psi(r,y))\cdot\det D_y\Psi(r,y)=1
$$

by {prf:ref}`lem-lift-of-a-suspension-path`(4), because $\Psi(r,\cdot)$ is the inverse of $\Phi(r,\cdot)$. So $e^{t(V,1)}$ preserves
$\lambda_{d+1}$ for every $t$ ({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3)). By
{prf:ref}`prop-flows-of-divergence-free-fields`(3) the field $(V,1)$ is divergence-free.
:::

For instance, the path $I(r)=e^{rX}$ of {prf:ref}`ex-suspension-paths-of-time-maps`(1) has the field $V(u,w)=X(u)$, which does not depend on
the time. The path of translations in item (2) of the example has a constant field with the value $a$. If $d=1$ and $I$ preserves $\lambda$,
then $\partial_1V=0$. So $V(u,w)=v(w)$ depends only on the time, and $I(r)(u)=u+\pi\bigl(\int_0^rv(\pi(s))\,ds\bigr)$ is a translation for
every $r$.

The map $(r,y)\mapsto V(\pi(y),\pi(r))$ is a time-dependent vector field on $\mathbb{R}^d$ with the period $1$. The solution of
$y'(t)=V(\pi(y(t)),\pi(t))$ with $y(s)=x$ is $y(t)=\Phi(t,\Psi(s,x))$. So the maps $X(t,s)=\Phi(t,\Psi(s,\cdot))$ form its evolution family,
and $\Phi(1,\cdot)$ is its return map for the time $0$ (compare {prf:ref}`def-evolution-family` and
{prf:ref}`thm-return-map-of-a-periodic-field`).

The next proposition says that the correspondence between fields and paths is a homeomorphism, if a sequence of paths is said to converge
when all partial derivatives of the lifts converge uniformly on $[-R,R]\times\mathbb{R}^d$ for every $R>0$.

:::{prf:proposition} Convergence of periodic fields and of suspension paths
:label: prop-convergence-of-suspension-paths

Let $V,V_1,V_2,\dots$ be periodic fields on $\mathbb{T}^d$. Let $\Phi$ and $\Phi_n$ be the lifts and $\Psi$ and $\Psi_n$ the inverse lifts
of the suspension paths with the fields $V$ and $V_n$. The following are equivalent:

- (a) $V_n\to V$ in $C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$;
- (b) for every $R>0$ and every $\beta\in\mathbb{N}^{d+1}$

  $$
    \sup_{|r|\leq R,\ x\in\mathbb{R}^d}\bigl|\partial^\beta\Phi_n(r,x)-\partial^\beta\Phi(r,x)\bigr|\to0\qquad(n\to\infty).
  $$

If these conditions hold, then (b) is also true for $\Psi_n$ and $\Psi$ in the place of $\Phi_n$ and $\Phi$. Moreover, $P_{V_n}\to P_V$ in
$\operatorname{Diff}^\infty(\mathbb{T}^d)$, and $e^{t(V_n,1)}\to e^{t(V,1)}$ in $\operatorname{Diff}^\infty(\mathbb{T}^{d+1})$ for every
$t\in\mathbb{R}$.
:::

:::{prf:proof}
Let $W=V\circ\pi$ and $W_n=V_n\circ\pi$ on $\mathbb{R}^d\times\mathbb{R}$. The differences $\Phi_n-\Phi$ and $\Psi_n-\Psi$ are
$\mathbb{Z}^d$-periodic in the second variable. So for their derivatives it is enough to consider suprema over $[-R,R]\times[0,1]^d$. We say
that maps on $\mathbb{R}\times\mathbb{R}^d$ *converge up to the order* $k$ if all partial derivatives of order at most $k$ converge
uniformly on $[-R,R]\times\mathbb{R}^d$ for every $R>0$.

*(a) implies (b).* We first show that $\Phi_n\to\Phi$ uniformly on $[-R,R]\times\mathbb{R}^d$. The derivatives of $W$ are periodic and hence
bounded. So there is a number $\ell$ with $|W(y,r)-W(y',r)|\leq\ell|y-y'|$ for all $y,y'\in\mathbb{R}^d$ and $r\in\mathbb{R}$. Let
$c_n=\|V_n-V\|_{C^0}$. For fixed $x$ let $f(t)=\Phi_n(t,x)-\Phi(t,x)$. We have $f(0)=0$, and by
{eq}`eq-differential-equation-of-a-suspension-path`

$$
\begin{aligned}
|f'(t)|&\leq|W_n(\Phi_n(t,x),t)-W(\Phi_n(t,x),t)|+|W(\Phi_n(t,x),t)-W(\Phi(t,x),t)|\\
&\leq c_n+\ell|f(t)| .
\end{aligned}
$$

The same estimate holds for the function $t\mapsto f(-t)$. By {prf:ref}`thm-gronwall` we have $|f(t)|\leq G(0,\ell,c_n,R)$ for $|t|\leq R$,
with the bound of {prf:ref}`def-gronwall-bound`. It does not depend on $x$ and tends to $0$.

Next let $\alpha\in\mathbb{N}^d$ with $|\alpha|\geq1$. We show that $\partial_x^\alpha\Phi_n\to\partial_x^\alpha\Phi$ uniformly on
$[-R,R]\times\mathbb{R}^d$. If this is false, then after passing to a subsequence there are $\varepsilon>0$ and $r_n\in[-R,R]$ with $r_n\to
r$ and

$$
\sup_{x\in\mathbb{R}^d}|\partial_x^\alpha\Phi_n(r_n,x)-\partial_x^\alpha\Phi(r_n,x)|\geq\varepsilon\qquad\text{for all }n .
$$ (eq-no-convergence-of-derivatives)

By {prf:ref}`prop-flows-of-divergence-free-fields`(2) we have $e^{r_n(V_n,1)}\to e^{r(V,1)}$ in
$\operatorname{Diff}^\infty(\mathbb{T}^{d+1})$. We obtain $p_{r_n}^{V_n}$ from $e^{r_n(V_n,1)}$ by composition with the smooth maps
$u\mapsto(u,0)$ and $(u,w)\mapsto u$. So $p_{r_n}^{V_n}\to p_r^V$ in $C^\infty(\mathbb{T}^d,\mathbb{T}^d)$
({prf:ref}`thm-diffeomorphisms-form-an-open-set`(1)). The map $\Phi(r,\cdot)$ is a lift of $p_r^V$. By
{prf:ref}`prop-smooth-topology-on-maps-of-tori`(2) there are, for all large $n$, lifts $F_n$ of $p_{r_n}^{V_n}$ such that $\partial^\alpha
F_n\to\partial_x^\alpha\Phi(r,\cdot)$ uniformly on $\mathbb{R}^d$. The map $\Phi_n(r_n,\cdot)$ is also a lift of $p_{r_n}^{V_n}$, and it
differs from $F_n$ by a constant ({prf:ref}`prop-lifts-of-maps-of-tori`(1)). Since $|\alpha|\geq1$, we get
$\partial_x^\alpha\Phi_n(r_n,\cdot)\to\partial_x^\alpha\Phi(r,\cdot)$ uniformly. The function $(s,x)\mapsto\partial_x^\alpha\Phi(s,x)$ is
continuous and $\mathbb{Z}^d$-periodic in $x$, so it is uniformly continuous on $[-R,R]\times\mathbb{R}^d$, and
$\partial_x^\alpha\Phi(r_n,\cdot)\to\partial_x^\alpha\Phi(r,\cdot)$ uniformly. This contradicts {eq}`eq-no-convergence-of-derivatives`.

Now we show by induction on $k$ that $\Phi_n\to\Phi$ up to the order $k$. For $k=0$ this has been shown. Suppose that it holds for $k$. A
partial derivative of order $k+1$ either contains no derivative in $r$, and then we have already dealt with it, or it is
$\partial^\gamma\partial_r$ with $|\gamma|=k$. Let $E_n(r,x)=(\Phi_n(r,x),r)$ and $E(r,x)=(\Phi(r,x),r)$. By
{eq}`eq-differential-equation-of-a-suspension-path`

$$
\partial^\gamma\partial_r\Phi_n=\partial^\gamma(W_n\circ E_n),\qquad\partial^\gamma\partial_r\Phi=\partial^\gamma(W\circ E).
$$

All partial derivatives of $W_n$ converge uniformly to those of $W$, and $E_n\to E$ up to the order $k$. So
{prf:ref}`lem-partial-derivatives-of-composites`(2), for the compact set $[-R,R]\times[0,1]^d$ and a closed cube in $\mathbb{R}^{d+1}$ whose
interior contains its image under $E$, shows that $\partial^\gamma\partial_r\Phi_n\to\partial^\gamma\partial_r\Phi$ uniformly on
$[-R,R]\times[0,1]^d$, and hence on $[-R,R]\times\mathbb{R}^d$. This proves (b).

*(b) implies (a).* We first show the claim on the inverse lifts. Let $R>0$. The function $(r,y)\mapsto\Psi(r,y)-y$ is continuous and
$\mathbb{Z}^d$-periodic in $y$. So $\Psi$ is uniformly continuous on $[-R,R]\times\mathbb{R}^d$. For $|r|\leq R$ and $y\in\mathbb{R}^d$ let
$x=\Psi_n(r,y)$. Then $y=\Phi_n(r,x)$ and

$$
\Psi_n(r,y)-\Psi(r,y)=\Psi(r,\Phi(r,x))-\Psi(r,\Phi_n(r,x)) .
$$

So $\Psi_n\to\Psi$ uniformly on $[-R,R]\times\mathbb{R}^d$. Consider the diffeomorphisms $\widehat\Phi_n(r,x)=(r,\Phi_n(r,x))$ and
$\widehat\Phi(r,x)=(r,\Phi(r,x))$ of $\mathbb{R}^{d+1}$ with the inverses $\widehat\Psi_n(r,y)=(r,\Psi_n(r,y))$ and
$\widehat\Psi(r,y)=(r,\Psi(r,y))$. Let $J_n(z)=(D\widehat\Phi_n(z))^{-1}$ and $J(z)=(D\widehat\Phi(z))^{-1}$. The inversion of matrices is a
smooth map on the open set of the invertible matrices. So by (b) and {prf:ref}`lem-partial-derivatives-of-composites`(2), with
$D\widehat\Phi_n$ and $D\widehat\Phi$ as the inner maps, the inversion as the outer map in all composites, and a compact set of invertible
matrices whose interior contains the values of $D\widehat\Phi$ on the given compact set, the partial derivatives of all orders of $J_n$
converge to those of $J$ uniformly on every compact subset of $\mathbb{R}^{d+1}$. The chain rule gives

$$
D\widehat\Psi_n=J_n\circ\widehat\Psi_n,\qquad D\widehat\Psi=J\circ\widehat\Psi .
$$ (eq-derivative-of-the-inverse-lift)

If $\Psi_n\to\Psi$ up to the order $k$, then by the same lemma the partial derivatives of order at most $k$ of the right-hand sides of
{eq}`eq-derivative-of-the-inverse-lift` converge uniformly on $[-R,R]\times[0,1]^d$ for every $R$, and so $\Psi_n\to\Psi$ up to the order
$k+1$. By induction this holds for all orders. So (b) is true for the inverse lifts. By {eq}`eq-field-of-a-suspension-path`

$$
W_n(y,r)=(\partial_r\Phi_n)(\widehat\Psi_n(r,y)),\qquad W(y,r)=(\partial_r\Phi)(\widehat\Psi(r,y)) .
$$

A last application of the lemma shows that all partial derivatives of $W_n$ converge to those of $W$ uniformly on $[0,1]^{d+1}$. This is
(a).

The convergence of the return maps is {prf:ref}`cor-return-maps-of-periodic-fields`(1), and the convergence of $e^{t(V_n,1)}$ is
{prf:ref}`prop-flows-of-divergence-free-fields`(2).
:::

(sec-suspension-flow-on-the-standard-torus)=
## The suspension as a flow on the standard torus

Let $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$. The mapping torus $N_T$ of $T$ is the space of the orbits of the group of the
diffeomorphisms $(u,r)\mapsto(T^n(u),r-n)$ of $\mathbb{T}^d\times\mathbb{R}$, with $n\in\mathbb{Z}$. In this section
$q\colon\mathbb{T}^d\times\mathbb{R}\to N_T$ is the projection, so that

$$
q(T(u),r)=q(u,r+1)\qquad(u\in\mathbb{T}^d,\ r\in\mathbb{R}),
$$ (eq-relation-of-the-mapping-torus)

and

$$
P\colon\mathbb{R}^d\times\mathbb{R}\to N_T,\qquad P(x,r)=q(\pi(x),r) .
$$

The space $N_T$ is a compact smooth manifold of dimension $d+1$, and $q$ is a surjective local diffeomorphism
({prf:ref}`prop-mapping-torus-of-a-diffeomorphism`). The map $P$ is one too, because $\pi$ is. The suspension of $T$ is the flow $\varphi$
on $N_T$ with $\varphi_t(q(u,r))=q(u,r+t)$ ({prf:ref}`prop-suspension-of-a-diffeomorphism`).

:::{prf:lemma} The mapping torus of a real-analytic diffeomorphism
:label: lem-real-analytic-structure-of-a-mapping-torus

Let $T\in\operatorname{Diff}^\omega(\mathbb{T}^d)$, let $q\colon\mathbb{T}^d\times\mathbb{R}\to N_T$ be the projection onto the mapping
torus of $T$, and let $P\colon\mathbb{R}^d\times\mathbb{R}\to N_T$, $P(x,r)=q(\pi(x),r)$.

1. The inverses of the restrictions of $P$ to the open sets $O\subseteq\mathbb{R}^{d+1}$ on which $P$ is injective are charts of $N_T$ and
   form a real-analytic atlas. With the largest real-analytic atlas that contains it, $N_T$ is a compact real-analytic manifold.
1. A map $g$ from $N_T$ to a real-analytic manifold is real-analytic if and only if $g\circ P$ is real-analytic.
:::

:::{prf:proof}
(1) Since $P$ is a surjective local diffeomorphism, the sets $P(O)$ are open and cover $N_T$, and $P|_O\colon O\to P(O)$ is a diffeomorphism
({prf:ref}`prop-local-diffeomorphisms`(2)). So $(P|_O)^{-1}$ is a chart. Let $O'$ be a second set of this kind, and let
$\chi=(P|_{O'})^{-1}\circ P|_O$ be the change of coordinates, on the open set $O\cap P^{-1}(P(O'))$. Let $F$ be a real-analytic lift of $T$.
By {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori` it is a bijection of $\mathbb{R}^d$ whose inverse is a real-analytic lift of $T^{-1}$. So
for $n\in\mathbb{Z}$ the map $F^n$ is a real-analytic lift of $T^n$. If $(x',r')=\chi(x,r)$, then $q(\pi(x'),r')=q(\pi(x),r)$. So there are
$n\in\mathbb{Z}$ and $m\in\mathbb{Z}^d$ with

$$
r'=r-n,\qquad x'=F^n(x)+m .
$$

The number $n=r-r'$ is a continuous function of $(x,r)$ with integer values, so it is locally constant. Then $m=x'-F^n(x)$ is locally
constant for the same reason. So $\chi$ is real-analytic. The manifold $N_T$ is compact by
{prf:ref}`prop-mapping-torus-of-a-diffeomorphism`(2).

(2) The coordinate expressions of $P$ in the charts of (1) are the changes of coordinates $\chi$. So $P$ is real-analytic, and with $g$ also
$g\circ P$ is real-analytic ({prf:ref}`prop-rules-for-real-analytic-functions`(2)). Conversely, let $g\circ P$ be real-analytic. Then $g$ is
continuous, because $P$ is open and surjective. The coordinate expression of $g$ in the charts $(P|_O)^{-1}$ and $\psi$ is $\psi\circ g\circ
P$ on an open subset of $O$, and so it is real-analytic.
:::

:::{prf:proposition} The suspension flow on the torus
:label: prop-suspension-by-a-path-of-diffeomorphisms

Let $I$ be a suspension path of $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ with the lift $\Phi$, the inverse lift $\Psi$, and the field
$V$.

1. For $t\in\mathbb{R}$ there is exactly one map $L_t\colon\mathbb{T}^{d+1}\to\mathbb{T}^{d+1}$ with

   $$
     L_t(u,\pi(r))=\bigl(I(r+t)(I(r)^{-1}(u)),\,\pi(r+t)\bigr)\qquad(u\in\mathbb{T}^d,\ r\in\mathbb{R}).
   $$ (eq-suspension-flow-on-the-torus)

   We have $L_t=e^{t(V,1)}$. In particular $(t,z)\mapsto L_t(z)$ is a smooth action of $\mathbb{R}$ on $\mathbb{T}^{d+1}$. It is called the
   *suspension flow of $T$ along $I$*. The lift of $L_t$ in {prf:ref}`prop-flows-of-divergence-free-fields`(1) is
   $X_t(y,r)=\bigl(\Phi(r+t,\Psi(r,y)),\,r+t\bigr)$.
1. We have $L_1(u,\pi(r))=\bigl(I(r)(T(I(r)^{-1}(u))),\,\pi(r)\bigr)$ for $u\in\mathbb{T}^d$ and $r\in\mathbb{R}$. The point $L_t(u,0)$
   belongs to $\mathbb{T}^d\times\{0\}$ if and only if $t\in\mathbb{Z}$, and $L_n(u,0)=(T^n(u),0)$ for $n\in\mathbb{Z}$.
1. The diffeomorphisms $L_t$ preserve $\lambda_{d+1}$ for all $t\in\mathbb{R}$ if and only if $I$ preserves $\lambda$. If $I$ is
   real-analytic, then the map $(t,y,r)\mapsto X_t(y,r)$ is real-analytic on $\mathbb{R}\times\mathbb{R}^{d+1}$, and
   $L_t\in\operatorname{Diff}^\omega(\mathbb{T}^{d+1})$ for all $t$.
1. Let $\varphi$ be the suspension of $T$ on the mapping torus $N_T$. The equation $\Theta(q(u,r))=(I(r)(u),\pi(r))$ defines a
   diffeomorphism $\Theta\colon N_T\to\mathbb{T}^{d+1}$ with $\Theta\circ\varphi_t=L_t\circ\Theta$ for all $t\in\mathbb{R}$. If $I$ is
   real-analytic, then $\Theta$ is a real-analytic diffeomorphism for the real-analytic structure of $N_T$ in
   {prf:ref}`lem-real-analytic-structure-of-a-mapping-torus`.
:::

:::{prf:proof}
(1) By {eq}`eq-suspension-path-and-iterates` we have $I(r+n+t)\circ I(r+n)^{-1}=I(r+t)\circ T^n\circ T^{-n}\circ I(r)^{-1}=I(r+t)\circ
I(r)^{-1}$ for $n\in\mathbb{Z}$. So the right-hand side of {eq}`eq-suspension-flow-on-the-torus` depends only on $t$, $u$, and $\pi(r)$, and
it defines a map $L_t$. For $y\in\mathbb{R}^d$ with $\pi(y)=u$ we have $L_t(u,\pi(r))=\pi(X_t(y,r))$ with $X_t(y,r)$ as in the statement.
The map $(t,y,r)\mapsto X_t(y,r)$ is smooth, $X_0(y,r)=(y,r)$, and by {eq}`eq-differential-equation-of-a-suspension-path` the derivative of
$t\mapsto X_t(y,r)$ is the value of $(V,1)$ at $\pi(X_t(y,r))$. So $X_t$ is the lift of $e^{t(V,1)}$ in
{prf:ref}`prop-flows-of-divergence-free-fields`(1), and $L_t=e^{t(V,1)}$.

(2) The first formula is {eq}`eq-suspension-flow-on-the-torus` for $t=1$, since $I(r+1)=I(r)\circ T$. The last component of $L_t(u,0)$ is
$\pi(t)$, which is $0$ if and only if $t\in\mathbb{Z}$. For $n\in\mathbb{Z}$ we have $I(n)=T^n$ and $I(0)=\mathrm{id}$.

(3) By (1) and {prf:ref}`prop-flows-of-divergence-free-fields`(3) all $L_t$ preserve $\lambda_{d+1}$ if and only if $(V,1)$ is
divergence-free, that is, if and only if $V$ is spatially divergence-free. This holds if and only if $I$ preserves $\lambda$
({prf:ref}`prop-periodic-field-of-a-path-of-diffeomorphisms`(4)). If $I$ is real-analytic, then so are $\Phi$ and $\Psi$ by
{prf:ref}`lem-lift-of-a-suspension-path`(3), and hence $(t,y,r)\mapsto X_t(y,r)$ is real-analytic. So $L_t$ has a real-analytic lift, and
$L_t\in\operatorname{Diff}^\omega(\mathbb{T}^{d+1})$ by {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4).

(4) By {eq}`eq-suspension-path-and-iterates` we have $I(r-n)(T^n(u))=I(r)(u)$. So $\Theta$ is well defined. It is surjective, because
$(v,\pi(r))=\Theta(q(I(r)^{-1}(v),r))$. Let $\Theta(q(u,r))=\Theta(q(u',r'))$. Then $r'=r-n$ with $n\in\mathbb{Z}$, and
$I(r)(u)=I(r-n)(u')=I(r)(T^{-n}(u'))$. So $u'=T^n(u)$, and $q(u',r')=q(u,r)$. Hence $\Theta$ is bijective. Let
$\widehat\Phi(x,r)=(\Phi(r,x),r)$. This is a diffeomorphism of $\mathbb{R}^{d+1}$ with the inverse $(y,r)\mapsto(\Psi(r,y),r)$, and

$$
\Theta\circ P=\pi\circ\widehat\Phi,\qquad\Theta^{-1}\circ\pi=P\circ\widehat\Phi^{-1} .
$$

The maps $P$ and $\pi$ are surjective local diffeomorphisms. So $\Theta$ and $\Theta^{-1}$ are smooth by
{prf:ref}`prop-local-diffeomorphisms`(4). Moreover

$$
\begin{aligned}
\Theta(\varphi_t(q(u,r)))&=\Theta(q(u,r+t))=(I(r+t)(u),\pi(r+t))\\
&=L_t(I(r)(u),\pi(r))=L_t(\Theta(q(u,r))) .
\end{aligned}
$$

If $I$ is real-analytic, then $T$ is real-analytic, and $\widehat\Phi$ and $\widehat\Phi^{-1}$ are real-analytic
({prf:ref}`lem-lift-of-a-suspension-path`(3)). So $\pi\circ\widehat\Phi$ is real-analytic, and $\Theta$ is real-analytic by
{prf:ref}`lem-real-analytic-structure-of-a-mapping-torus`(2). The map $P$ is real-analytic by the same item, applied to the identity of
$N_T$. So $P\circ\widehat\Phi^{-1}$ is real-analytic. The coordinate expressions of $\Theta^{-1}$ in the charts of $\mathbb{T}^{d+1}$ that
are inverse to restrictions of $\pi$ are restrictions of those of $P\circ\widehat\Phi^{-1}$. So $\Theta^{-1}$ is real-analytic.
:::

For the path of translations in {prf:ref}`ex-suspension-paths-of-time-maps`(2) the suspension flow is the linear flow on $\mathbb{T}^{d+1}$
with the velocity $(a,1)$ (compare {prf:ref}`def-linear-flow`). For the path $I(r)=e^{rX}$ in item (1) of the example it is the product of
the flow of $X$ with the flow $w\mapsto w+\pi(t)$ on $\mathbb{T}$.

The next proposition describes the same flow without its differentiable structure. The special flow over $T$ under the constant function $1$
is the flow $\sigma$ on $\mathbb{T}^d\times[0,1)$ with

$$
\sigma_t(u,s)=\bigl(T^n(u),\,s+t-n\bigr),\qquad n=\lfloor s+t\rfloor
$$ (eq-special-flow-under-the-constant-one)

({prf:ref}`def-special-flow` and {prf:ref}`ex-special-flows-over-simple-maps`(2)). If $T$ preserves $\lambda$, then $\sigma$ preserves the
product $\lambda\otimes\mu$, where $\mu$ is Lebesgue measure on $[0,1)$ ({prf:ref}`prop-special-flows-are-measurable-flows`).

:::{prf:proposition} The suspension flow as a special flow
:label: prop-suspension-on-a-torus-as-a-special-flow

Let $I$ be a suspension path of $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$, let $L$ be the suspension flow of $T$ along $I$, and let
$\sigma$ be the special flow over $T$ under the constant function $1$. Let $\mu$ be Lebesgue measure on $[0,1)$.

1. The map $\kappa\colon\mathbb{T}^d\times[0,1)\to\mathbb{T}^{d+1}$, $\kappa(u,s)=(I(s)(u),\pi(s))$, is a Borel isomorphism, and
   $\kappa\circ\sigma_t=L_t\circ\kappa$ for all $t\in\mathbb{R}$.
1. Let $I$ preserve $\lambda$. Then $\kappa$ takes $\lambda\otimes\mu$ to $\lambda_{d+1}$, and it is a strict isomorphism from the flow
   $\sigma$ on $(\mathbb{T}^d\times[0,1),\lambda\otimes\mu)$ to the flow $L$ on $(\mathbb{T}^{d+1},\lambda_{d+1})$. The flow $L$ is ergodic
   for $\lambda_{d+1}$ if and only if $T$ is ergodic for $\lambda$. In this case $T$, as an automorphism of $(\mathbb{T}^d,\lambda)$, is a
   cross-section of $L$.
:::

:::{prf:proof}
(1) All spaces that occur here have countable bases. So the product of the $\sigma$-algebras of the Borel sets of $\mathbb{T}^d$ and of
$[0,1)$, which belongs to the special flow, is the $\sigma$-algebra of the Borel sets of $\mathbb{T}^d\times[0,1)$
({prf:ref}`prop-borel-sets-of-products`(2)). Let $\tau\colon\mathbb{T}\to[0,1)$ be the inverse of the restriction of $\pi$ to $[0,1)$. It is
continuous on $\mathbb{T}\setminus\{0\}$, and so it is a Borel map. The map $\kappa$ is continuous. It has the inverse
$(v,w)\mapsto(I(\tau(w))^{-1}(v),\tau(w))$, and this is a Borel map, because $(r,v)\mapsto I(r)^{-1}(v)$ is continuous on
$\mathbb{R}\times\mathbb{T}^d$. Indeed, its composite with $(r,y)\mapsto(r,\pi(y))$ is $(r,y)\mapsto\pi(\Psi(r,y))$ with the inverse lift
$\Psi$ of $I$, and $\pi$ is open and surjective ({prf:ref}`prop-properties-of-the-torus`(1)). For $n=\lfloor s+t\rfloor$ we have by
{eq}`eq-special-flow-under-the-constant-one` and {eq}`eq-suspension-path-and-iterates`

$$
\begin{aligned}
\kappa(\sigma_t(u,s))&=\bigl(I(s+t-n)(T^n(u)),\,\pi(s+t)\bigr)=\bigl(I(s+t)(u),\,\pi(s+t)\bigr)\\
&=L_t(I(s)(u),\pi(s))=L_t(\kappa(u,s)) .
\end{aligned}
$$

(2) By {prf:ref}`prop-properties-of-the-torus`(3) the map $\pi$ takes Lebesgue measure on $[0,1)$ to the Haar measure of $\mathbb{T}$, and
$\lambda_{d+1}$ is the product of $\lambda$ and this measure. Every $I(s)$ preserves $\lambda$. So {prf:ref}`prop-skew-products`, applied to
the map $(s,u)\mapsto(\pi(s),I(s)(u))$ on $[0,1)\times\mathbb{T}^d$, shows that $\kappa$ takes $\lambda\otimes\mu$ to $\lambda_{d+1}$. The
flow $L$ is continuous, so it is a measurable flow ({prf:ref}`prop-continuous-flows-are-measurable`), and it preserves $\lambda_{d+1}$ by
{prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(3). The special flow $\sigma$ is a measurable flow that preserves
$\lambda\otimes\mu$ ({prf:ref}`prop-special-flows-are-measurable-flows`(1) and (3)). With (1) we see that $\kappa$ is a strict isomorphism.
The flow $\sigma$ is ergodic for $\lambda\otimes\mu$ if and only if $T$ is ergodic for $\lambda$
({prf:ref}`thm-ergodicity-of-special-flows`(2)), and the same holds for $L$ by {prf:ref}`prop-strict-isomorphisms-of-flows`(1). The integral
of the constant function $1$ is $1$. So the last claim is {prf:ref}`def-cross-section-of-a-measurable-flow`.
:::

:::{prf:proposition} Reversal of the time
:label: prop-reversal-of-a-suspension-path

Let $I$ be a suspension path of $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ with the lift $\Phi$ and the field $V$, and let $L$ be the
suspension flow of $T$ along $I$. For $r\in\mathbb{R}$ let $I^-(r)=I(-r)$.

1. The map $I^-$ is a suspension path of $T^{-1}$ with the lift $(r,x)\mapsto\Phi(-r,x)$ and the field $V^-(u,w)=-V(u,-w)$. It is
   real-analytic if and only if $I$ is, and it preserves $\lambda$ if and only if $I$ does.
1. Let $L^-$ be the suspension flow of $T^{-1}$ along $I^-$, and let $\varrho(u,w)=(u,-w)$ on $\mathbb{T}^{d+1}$. Then

   $$
     L^-_t=\varrho\circ L_{-t}\circ\varrho\qquad(t\in\mathbb{R}) .
   $$

   So $\varrho$ takes the flow of $-(V,1)$, whose time maps are the $L_{-t}$, to the suspension flow of $T^{-1}$ along $I^-$. It is an
   involution that preserves $\lambda_{d+1}$.
:::

:::{prf:proof}
(1) We have $I^-(0)=\mathrm{id}$, and $I^-(r+1)=I(-r-1)=I(-r)\circ T^{-1}=I^-(r)\circ T^{-1}$ by {eq}`eq-suspension-path-and-iterates`. The
map $\Phi^-(r,x)=\Phi(-r,x)$ satisfies $\pi(\Phi^-(r,x))=I^-(r)(\pi(x))$ and $\Phi^-(0,0)=0$. So it is the lift of $I^-$, and

$$
\partial_r\Phi^-(r,x)=-(\partial_r\Phi)(-r,x)=-V\bigl(\pi(\Phi^-(r,x)),\pi(-r)\bigr)
$$

by {eq}`eq-differential-equation-of-a-suspension-path`. So $V^-$ is the field of $I^-$. If $\Phi$ is real-analytic, then so is $\Phi^-$, and
if $I$ preserves $\lambda$, then so does $I^-$. The converse implications follow, because $(I^-)^-=I$.

(2) By {eq}`eq-suspension-flow-on-the-torus` we have

$$
\begin{aligned}
\varrho\bigl(L_{-t}(\varrho(u,\pi(r)))\bigr)&=\varrho\bigl(I(-r-t)(I(-r)^{-1}(u)),\,\pi(-r-t)\bigr)\\
&=\bigl(I^-(r+t)(I^-(r)^{-1}(u)),\,\pi(r+t)\bigr),
\end{aligned}
$$

and this is $L^-_t(u,\pi(r))$. The map $\varrho$ has a linear lift with the determinant $-1$, so it preserves $\lambda_{d+1}$
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3)).
:::

In particular, if $I$ preserves $\lambda$ and $T$ is ergodic, then $T$ is a cross-section of the flow of $(V,1)$, and $T^{-1}$ is a
cross-section of the flow of $-(V,1)$, by {prf:ref}`prop-suspension-on-a-torus-as-a-special-flow`(2).

The paths of real-analytic diffeomorphisms that are constructed by successive approximation have lifts that are entire functions. For them
the formulas above hold in the complex domain. Entire families of lifts are pairs $(F,G)$ as in {prf:ref}`def-entire-family-of-lifts`: the
maps $F(r,\cdot)$ and $G(r,\cdot)$ of $\mathbb{C}^d$ are inverse to each other for every parameter $r$, and for real $r$ the map
$F(r,\cdot)$ is a lift of a real-analytic diffeomorphism $f_r$ of $\mathbb{T}^d$.

:::{prf:proposition} Suspension paths with entire lifts
:label: prop-entire-suspension-paths

Let $(F,G)$ be an entire family of lifts on $\mathbb{T}^d$ with one parameter and the matrix $1$, and let $f_r$, for $r\in\mathbb{R}$, be
its diffeomorphisms. Suppose that $F(0,z)=z$ for all $z\in\mathbb{C}^d$, and that $f_{r+1}=f_r\circ f_1$ for all $r\in\mathbb{R}$.

1. The map $I(r)=f_r$ is a real-analytic suspension path of $f_1$. Its lift and its inverse lift are the restrictions of $F$ and $G$ to
   $\mathbb{R}\times\mathbb{R}^d$. For all $r\in\mathbb{C}$ and $z\in\mathbb{C}^d$

   $$
     F(r+1,z)=F(r,F(1,z)),\qquad G(r+1,z)=G(1,G(r,z)) .
   $$ (eq-entire-suspension-paths)
1. Let $V$ be the field of $I$. The holomorphic map $H(z,r)=(\partial_rF)(r,G(r,z))$ on $\mathbb{C}^d\times\mathbb{C}$ is
   $\mathbb{Z}^{d+1}$-periodic, and $H(y,r)=V(\pi(y),\pi(r))$ for $y\in\mathbb{R}^d$ and $r\in\mathbb{R}$.
1. For $a\in\mathbb{C}$, $z\in\mathbb{C}^d$, and $r\in\mathbb{C}$ let

   $$
     \Lambda(a,(z,r))=\bigl(F(r+a,G(r,z)),\,r+a\bigr) .
   $$

   Then $\Lambda(0,\cdot)=\mathrm{id}$ and $\Lambda(a,\Lambda(b,\cdot))=\Lambda(a+b,\cdot)$ for all $a,b\in\mathbb{C}$. The maps $\Lambda$
   and $(a,\zeta)\mapsto\Lambda(-a,\zeta)$ form an entire family of lifts on $\mathbb{T}^{d+1}$ with one parameter and the matrix $1$, and
   for $a\in\mathbb{R}$ its diffeomorphism is the map $L_a$ of the suspension flow of $f_1$ along $I$.
:::

:::{prf:proof}
(1) The restriction $\Phi$ of $F$ to $\mathbb{R}\times\mathbb{R}^d$ has values in $\mathbb{R}^d$ and is real-analytic
({prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`(1)), and $\pi(\Phi(r,x))=f_r(\pi(x))$. So $(r,u)\mapsto f_r(u)$ is smooth
({prf:ref}`prop-local-diffeomorphisms`(4)). We have $f_0=\mathrm{id}$, and $f_{r+1}=f_r\circ f_1$ is assumed. So $I$ is a real-analytic
suspension path of $f_1$. Since $\Phi(0,0)=0$, the map $\Phi$ is its lift, and the restriction of $G$ is the inverse lift. By
{eq}`eq-rules-for-the-lift-of-a-suspension-path` the first equation in {eq}`eq-entire-suspension-paths` holds for real $r$ and $z$. The
difference of its two sides is holomorphic on $\mathbb{C}\times\mathbb{C}^d$ and vanishes at all real points. So it is $0$
({prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(1)). We obtain the second equation from the first one by taking the inverses
of both sides of $F(r+1,\cdot)=F(r,\cdot)\circ F(1,\cdot)$.

(2) The map $H$ is holomorphic ({prf:ref}`prop-holomorphic-several-variables-rules` and {prf:ref}`thm-cauchy-inequalities-polydisc`(1)), and
at real points it is the map in {eq}`eq-field-of-a-suspension-path`. For $m\in\mathbb{Z}^d$ and $n\in\mathbb{Z}$ the function
$H(z+m,r+n)-H(z,r)$ is holomorphic and vanishes at all real points. So it is $0$.

(3) The map $\Lambda$ is holomorphic on $\mathbb{C}\times\mathbb{C}^{d+1}$. Since $F(r,G(r,z))=z$, we have $\Lambda(0,\cdot)=\mathrm{id}$,
and since $G(r+b,F(r+b,\cdot))=\mathrm{id}$,

$$
\begin{aligned}
\Lambda(a,\Lambda(b,(z,r)))&=\bigl(F(r+b+a,\,G(r+b,F(r+b,G(r,z)))),\,r+b+a\bigr)\\
&=\bigl(F(r+a+b,G(r,z)),\,r+a+b\bigr)=\Lambda(a+b,(z,r)) .
\end{aligned}
$$

So $\Lambda(a,\cdot)$ and $\Lambda(-a,\cdot)$ are inverse to each other. For real $a$, $z$, and $r$ the value $\Lambda(a,(z,r))$ is
$X_a(z,r)$ with the lift $X_a$ of $L_a$ in {prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(1). It is real, and
$X_a(\zeta+m)=X_a(\zeta)+m$ for $\zeta\in\mathbb{R}^{d+1}$ and $m\in\mathbb{Z}^{d+1}$, because $X_a$ is a lift with the matrix $1$. The
function $\Lambda(a,\zeta+m)-\Lambda(a,\zeta)-m$ is holomorphic in $(a,\zeta)$ and vanishes at all real points, so it is $0$. These are the
properties (a), (b), and (c) of {prf:ref}`def-entire-family-of-lifts` for the two maps with one parameter in dimension $d+1$.
:::

(sec-real-analytic-suspension-paths)=
## Real-analytic paths for a given diffeomorphism

A smooth isotopy from the identity to $T$ gives a smooth suspension path, if the time is changed so that the isotopy is constant near its
ends. If $T$ is real-analytic, a real-analytic isotopy does not help directly, because it cannot be constant near its ends. The next lemma
approximates the smooth trivialisation of the mapping torus instead. It rests on the theorem that the real-analytic maps between compact
real-analytic manifolds are dense among the smooth maps ({prf:ref}`thm-density-of-real-analytic-maps`), which is cited in this encyclopaedia
without a proof.

:::{prf:lemma} Real-analytic trivialisation of the mapping torus
:label: lem-analytic-trivialisation-of-a-mapping-torus

Let $T\in\operatorname{Diff}^\omega(\mathbb{T}^d)$ be isotopic to the identity.

1. There is a real-analytic suspension path of $T$. If $T$ preserves $\lambda$, then there is a real-analytic suspension path of $T$ that
   preserves $\lambda$.
1. There are a real-analytic periodic field $V$ with $P_V=T$ and a real-analytic diffeomorphism $\Theta\colon N_T\to\mathbb{T}^{d+1}$ that
   takes the suspension of $T$ on the mapping torus $N_T$ to the flow of $(V,1)$. If $T$ preserves $\lambda$, then $V$ can be chosen
   spatially divergence-free, and then the flow of $(V,1)$ preserves $\lambda_{d+1}$.
:::

:::{prf:proof}
(1) *A smooth path.* By {prf:ref}`thm-isotopy-classes-of-real-analytic-diffeomorphisms`(3), for the group
$\operatorname{Diff}^\infty(\mathbb{T}^d)$, there is a smooth map $\varphi\colon\mathbb{R}\times\mathbb{T}^d\to\mathbb{T}^d$ such that
$\varphi(t,\cdot)\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ for all $t$, $\varphi(t,\cdot)=\mathrm{id}$ for $t\leq\frac13$, and
$\varphi(t,\cdot)=T$ for $t\geq\frac23$. For $n\in\mathbb{Z}$ and $n\leq r<n+1$ let

$$
J(r)=\varphi(r-n,\cdot)\circ T^n .
$$

For $n\leq r\leq n+\frac13$ we have $J(r)=T^n$, and for $n-\frac13\leq r<n$ we have $J(r)=\varphi(r-n+1,\cdot)\circ T^{n-1}=T\circ
T^{n-1}=T^n$. So $(r,u)\mapsto J(r)(u)$ is smooth near the integer times, and it is smooth elsewhere because $\varphi$ is. It is a
suspension path of $T$.

*Approximation.* Let $q$ and $P$ be the maps onto the mapping torus $N_T$ as in {prf:ref}`lem-real-analytic-structure-of-a-mapping-torus`.
By {prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(4) for the path $J$ there is a smooth map $j\colon N_T\to\mathbb{T}^d$ with
$j(q(u,r))=J(r)(u)$. For $r\in\mathbb{R}$ let $i_r\colon\mathbb{T}^d\to N_T$ be the map $i_r(u)=q(u,r)$. The map $r\mapsto i_r$ from
$\mathbb{R}$ to $C^\infty(\mathbb{T}^d,N_T)$ is continuous, because $q$ is smooth ({prf:ref}`prop-isotopies-and-isotopy-classes`(1)). By
{prf:ref}`thm-diffeomorphisms-form-an-open-set` the composition of smooth maps is continuous, and $\operatorname{Diff}^\infty(\mathbb{T}^d)$
is open in $C^\infty(\mathbb{T}^d,\mathbb{T}^d)$. So the set

$$
\mathcal{O}=\{(a,r)\in C^\infty(N_T,\mathbb{T}^d)\times\mathbb{R}:a\circ i_r\in\operatorname{Diff}^\infty(\mathbb{T}^d)\}
$$

is open. We have $j\circ i_r=J(r)$, and hence $\{j\}\times[0,1]\subseteq\mathcal{O}$. The interval $[0,1]$ is compact. By the tube lemma
({prf:ref}`thm-tube-lemma`) there is a neighbourhood $\mathcal{U}$ of $j$ in $C^\infty(N_T,\mathbb{T}^d)$ with
$\mathcal{U}\times[0,1]\subseteq\mathcal{O}$. By {prf:ref}`lem-real-analytic-structure-of-a-mapping-torus`(1) and
{prf:ref}`thm-density-of-real-analytic-maps` the set $\mathcal{U}$ contains a real-analytic map $a\colon N_T\to\mathbb{T}^d$. Let

$$
A(r)=a\circ i_r\qquad(r\in\mathbb{R}).
$$

By {eq}`eq-relation-of-the-mapping-torus` we have $i_{r+1}=i_r\circ T$, and so $A(r+1)=A(r)\circ T$ for all $r$. Since $A(r)$ is a
diffeomorphism for $0\leq r\leq1$, it is one for every $r\in\mathbb{R}$. The map $(r,x)\mapsto A(r)(\pi(x))=a(P(x,r))$ is real-analytic
({prf:ref}`lem-real-analytic-structure-of-a-mapping-torus`(2)). By {prf:ref}`lem-lifts-of-maps-from-a-euclidean-space-to-a-torus` there is a
real-analytic map $\Phi_0\colon\mathbb{R}\times\mathbb{R}^d\to\mathbb{R}^d$ with $\pi(\Phi_0(r,x))=A(r)(\pi(x))$ for all $r$ and $x$.

*The path without the condition on the measure.* The map $\Phi_0(0,\cdot)$ is a real-analytic lift of $A(0)$. So $A(0)^{-1}$ has a
real-analytic lift $G$ ({prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4)). Let $I(r)=A(0)^{-1}\circ A(r)$. Then $I(0)=\mathrm{id}$ and
$I(r+1)=A(0)^{-1}\circ A(r)\circ T=I(r)\circ T$. The map $\Phi_1(r,x)=G(\Phi_0(r,x))$ is real-analytic, and $\pi(\Phi_1(r,x))=I(r)(\pi(x))$.
So $(r,u)\mapsto I(r)(u)$ is smooth ({prf:ref}`prop-local-diffeomorphisms`(4)), and $I$ is a real-analytic suspension path of $T$.

*The path that preserves the measure.* Let $T$ preserve $\lambda$, and let $r_1$ be the retraction of
$\operatorname{Diff}^\infty(\mathbb{T}^d)$ onto $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ in
{prf:ref}`thm-retraction-onto-volume-preserving-diffeomorphisms`. It has the form $r_1(f)=\theta_{\rho_f}\circ f$, where $\rho_f$ is the
density of $f_*\lambda$ and the diffeomorphism $\theta_{\rho_f}$ depends only on $\rho_f$. Let $B(r)=r_1(A(r))$. Since $(A(r)\circ
T)_*\lambda=A(r)_*(T_*\lambda)=A(r)_*\lambda$, the diffeomorphisms $A(r+1)=A(r)\circ T$ and $A(r)$ have the same density $\rho$, and

$$
B(r+1)=\theta_\rho\circ A(r)\circ T=B(r)\circ T .
$$

By item (3) of the theorem, applied to $\Phi_0$ and $W=\mathbb{R}$, there is a real-analytic map
$\Phi_2\colon\mathbb{R}\times\mathbb{R}^d\to\mathbb{R}^d$ such that $\Phi_2(r,\cdot)$ is a lift of $B(r)$ for every $r$. As before,
$B(0)^{-1}$ has a real-analytic lift, and $I(r)=B(0)^{-1}\circ B(r)$ is a real-analytic suspension path of $T$. It preserves $\lambda$,
because all $B(r)$ do.

(2) Let $I$ be the path of (1), and let $V$ be its field. Then $P_V=T$, and $V$ is real-analytic, and spatially divergence-free if $I$
preserves $\lambda$ ({prf:ref}`prop-periodic-field-of-a-path-of-diffeomorphisms`). The remaining claims are items (1), (3), and (4) of
{prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`.
:::

(sec-borel-choice-of-periodic-fields)=
## A Borel choice of the field

:::{prf:lemma} A Borel right inverse of a continuous map
:label: lem-borel-right-inverse-on-a-compact-space

Let $K$ be a compact metrizable space, let $Y$ be a Hausdorff space, and let $p\colon K\to Y$ be continuous. Then $p(K)$ is compact, and
there is a Borel map $s\colon p(K)\to K$ with $p(s(y))=y$ for all $y\in p(K)$.
:::

:::{prf:proof}
The set $p(K)$ is compact as a continuous image of a compact space ({prf:ref}`prop-compact-sets`(3)). If $K$ is empty, there is nothing to
prove. Otherwise there is a continuous surjective map $c\colon2^{\mathbb{N}}\to K$ on the Cantor space
({prf:ref}`thm-hausdorff-alexandroff`). Let $h=p\circ c$. For a finite sequence $\sigma$ of zeros and ones let
$N_\sigma\subseteq2^{\mathbb{N}}$ be the set of the sequences that begin with $\sigma$. It is closed in the compact space $2^{\mathbb{N}}$.
So $h(N_\sigma)$ is compact, and it is closed in $p(K)$, because $Y$ is a Hausdorff space ({prf:ref}`thm-compact-sets-hausdorff`). For $y\in
p(K)$ we define a sequence $z(y)=(z_0(y),z_1(y),\dots)$ recursively. If $\sigma=(z_0(y),\dots,z_{n-1}(y))$ has been defined, let $z_n(y)=0$
if $y\in h(N_{\sigma0})$, and $z_n(y)=1$ otherwise. Here $\sigma0$ and $\sigma1$ are the two sequences that continue $\sigma$ by one term.

We have $y\in h(N_\sigma)$ for every finite initial segment $\sigma$ of $z(y)$. This holds for the empty sequence, because $c$ is
surjective. Since $h(N_\sigma)=h(N_{\sigma0})\cup h(N_{\sigma1})$, it holds for the next segment as well. So for every $n$ there is a
sequence $x_n\in2^{\mathbb{N}}$ whose first $n$ terms are those of $z(y)$ and with $h(x_n)=y$. We have $x_n\to z(y)$, and hence $h(z(y))=y$,
because $h$ is continuous and $Y$ is a Hausdorff space.

Let $B_\sigma$ be the set of the $y\in p(K)$ for which $z(y)$ begins with $\sigma$. For the empty sequence this set is $p(K)$, and

$$
B_{\sigma0}=B_\sigma\cap h(N_{\sigma0}),\qquad B_{\sigma1}=B_\sigma\setminus h(N_{\sigma0}) .
$$

So all $B_\sigma$ are Borel sets in $p(K)$. The sets $N_\sigma$ form a countable base of $2^{\mathbb{N}}$. So $z\colon
p(K)\to2^{\mathbb{N}}$ is a Borel map ({prf:ref}`prop-measurable-maps`). The map $s=c\circ z$ is Borel, and $p(s(y))=h(z(y))=y$.
:::

:::{prf:theorem} Borel choice of a real-analytic periodic field
:label: thm-borel-choice-of-periodic-fields

Let $\mathcal{G}$ be the set of the elements of $\operatorname{Diff}^\omega(\mathbb{T}^d)$ that are isotopic to the identity, and let
$\mathcal{G}_\lambda=\mathcal{G}\cap\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$. All spaces of diffeomorphisms and of fields carry the
$C^\infty$ topology.

1. A diffeomorphism $T\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ belongs to $\mathcal{G}$ if and only if $T=P_V$ for a real-analytic
   periodic field $V$, and it belongs to $\mathcal{G}_\lambda$ if and only if $T=P_V$ for a real-analytic field
   $V\in\mathcal{W}(\mathbb{T}^d)$.
1. The sets $\mathcal{G}$ and $\mathcal{G}_\lambda$ are $\sigma$-compact subsets of $\operatorname{Diff}^\infty(\mathbb{T}^d)$. In
   particular they are Borel sets.
1. There is a Borel map $\mathcal{G}\to C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$, $T\mapsto V_T$, such that for every $T\in\mathcal{G}$ the
   periodic field $V_T$ is real-analytic with the return map $P_{V_T}=T$, and such that $V_T$ is spatially divergence-free if
   $T\in\mathcal{G}_\lambda$.
1. Let $T\mapsto V_T$ be a map as in (3), and let $\Phi_T$ be the lift of the suspension path of $T$ with the field $V_T$. This path is
   real-analytic, and it preserves $\lambda$ if $T\in\mathcal{G}_\lambda$. The maps

   $$
   \begin{aligned}
     \mathcal{G}\times\mathbb{R}\times\mathbb{R}^d&\to\mathbb{R}^d,&(T,r,x)&\mapsto\Phi_T(r,x),\\
     \mathcal{G}\times\mathbb{R}&\to\operatorname{Diff}^\infty(\mathbb{T}^{d+1}),&(T,t)&\mapsto e^{t(V_T,1)},
   \end{aligned}
   $$

   are Borel, and $t\mapsto e^{t(V_T,1)}$ is continuous for every $T$. For $T\in\mathcal{G}_\lambda$ the diffeomorphisms $e^{t(V_T,1)}$
   preserve $\lambda_{d+1}$.
:::

:::{prf:proof}
(1) If $V$ is a real-analytic periodic field, then $P_V$ is a real-analytic diffeomorphism that is isotopic to the identity
({prf:ref}`cor-return-maps-of-periodic-fields`(1) and (3)), and it preserves $\lambda$ if $V\in\mathcal{W}(\mathbb{T}^d)$ (item (2) of the
corollary). The converse is {prf:ref}`lem-analytic-trivialisation-of-a-mapping-torus`(2).

(2) For $m\geq1$ let $K_m$ be the compact subset of $C^\infty(\mathbb{T}^{d+1};\mathbb{C}^d)$ in
{prf:ref}`prop-compact-sets-of-real-analytic-functions`. The space $\mathcal{E}=C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$ of the periodic
fields and its subset $\mathcal{W}(\mathbb{T}^d)$ are closed in $C^\infty(\mathbb{T}^{d+1};\mathbb{C}^d)$, because they are given by the
equations $\operatorname{Im}V=0$ and $\sum_j\partial_jV_j=0$ and because the convergence in the $C^\infty$ topology implies the uniform
convergence of $V$ and of its derivatives of the first order. By items (1) and (4) of the proposition the sets

$$
C_m=K_m\cap\mathcal{E},\qquad C_m'=K_m\cap\mathcal{W}(\mathbb{T}^d)
$$

are compact, they increase with $m$, $\bigcup_mC_m$ is the set of all real-analytic periodic fields, and $\bigcup_mC_m'$ is the set of the
spatially divergence-free ones among them. The map $V\mapsto P_V$ is continuous on $\mathcal{E}$
({prf:ref}`cor-return-maps-of-periodic-fields`(1)). With (1) we get

$$
\mathcal{G}=\bigcup_{m\geq1}\{P_V:V\in C_m\},\qquad\mathcal{G}_\lambda=\bigcup_{m\geq1}\{P_V:V\in C_m'\},
$$ (eq-return-maps-of-compact-sets-of-fields)

and these are countable unions of compact sets. Compact subsets of the metrizable space $\operatorname{Diff}^\infty(\mathbb{T}^d)$ are
closed ({prf:ref}`thm-compact-sets-hausdorff`), so the unions are Borel sets.

(3) Let $Q_m$ and $Q_m'$ be the compact sets in {eq}`eq-return-maps-of-compact-sets-of-fields`, and let $Q_0=Q_0'=\emptyset$. By
{prf:ref}`lem-borel-right-inverse-on-a-compact-space` there are Borel maps $s_m\colon Q_m\to C_m$ and $s_m'\colon Q_m'\to C_m'$ with
$P_{s_m(T)}=T$ and $P_{s_m'(T)}=T$ for all $T$ in their domains. Let $V_T=s_m'(T)$ if $T\in\mathcal{G}_\lambda$ and $m$ is the least number
with $T\in Q_m'$, and let $V_T=s_m(T)$ if $T\in\mathcal{G}\setminus\mathcal{G}_\lambda$ and $m$ is the least number with $T\in Q_m$. The
sets $Q_m'\setminus Q_{m-1}'$ and $(Q_m\setminus Q_{m-1})\setminus\mathcal{G}_\lambda$, for $m\geq1$, form a partition of $\mathcal{G}$ into
countably many Borel sets, and on each of them $T\mapsto V_T$ is a Borel map. So it is a Borel map on $\mathcal{G}$
({prf:ref}`prop-measurable-in-pieces`(1)), and it has the required properties.

(4) The properties of the path are items (3) and (4) of {prf:ref}`prop-periodic-field-of-a-path-of-diffeomorphisms`. For $V\in\mathcal{E}$
let $\Phi^V$ be the lift of the suspension path with the field $V$. If $V_n\to V$ in $\mathcal{E}$, $r_n\to r$, and $x_n\to x$, then

$$
\begin{aligned}
|\Phi^{V_n}(r_n,x_n)-\Phi^V(r,x)|\leq{}&|\Phi^{V_n}(r_n,x_n)-\Phi^V(r_n,x_n)|\\
&+|\Phi^V(r_n,x_n)-\Phi^V(r,x)|\to0
\end{aligned}
$$

by {prf:ref}`prop-convergence-of-suspension-paths`. So $(V,r,x)\mapsto\Phi^V(r,x)$ is continuous on
$\mathcal{E}\times\mathbb{R}\times\mathbb{R}^d$. The map $(V,t)\mapsto e^{t(V,1)}$ is continuous on $\mathcal{E}\times\mathbb{R}$
({prf:ref}`prop-flows-of-divergence-free-fields`(2)). The space $\mathcal{E}$ has a countable base
({prf:ref}`prop-space-of-smooth-functions-is-polish`(2)). So the Borel sets of the products are generated by the products of Borel sets
({prf:ref}`prop-borel-sets-of-products`(2)), and the maps $(T,r,x)\mapsto(V_T,r,x)$ and $(T,t)\mapsto(V_T,t)$ are Borel. The two maps in (4)
are composites of these maps with continuous maps. For $T\in\mathcal{G}_\lambda$ the field $(V_T,1)$ is divergence-free, and the last claim
is {prf:ref}`prop-flows-of-divergence-free-fields`(3).
:::

Item (2) is also contained in the theorem on the isotopy classes in the groups of real-analytic diffeomorphisms (compare
{prf:ref}`thm-isotopy-classes-of-real-analytic-diffeomorphisms`(4) and (5)).

In particular every ergodic $T\in\mathcal{G}_\lambda$ is a cross-section of an ergodic flow on $(\mathbb{T}^{d+1},\lambda_{d+1})$ that is
given by a real-analytic vector field without zeros, and this field can be chosen as a Borel function of $T$
({prf:ref}`prop-suspension-on-a-torus-as-a-special-flow`(2)). The map in the theorem cannot be replaced by a continuous one, even on the
compact group of the translations.

:::{prf:example} There is no continuous choice
:label: ex-no-continuous-choice-of-periodic-fields

For $w\in\mathbb{T}^d$ let $R_w(u)=u+w$. There is no continuous map $w\mapsto V_w$ from $\mathbb{T}^d$ to
$C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$ with $P_{V_w}=R_w$ for all $w\in\mathbb{T}^d$. A Borel map with this property takes $w$ to the
constant field with the value $a\in[0,1)^d$ for which $\pi(a)=w$. The map $w\mapsto R_w$ is continuous, so the map $T\mapsto V_T$ in
{prf:ref}`thm-borel-choice-of-periodic-fields`(3) is not continuous on the set of the translations.
:::

:::{prf:proof}
Suppose that $w\mapsto V_w$ is such a map, and let $\Phi_w$ be the lift of the suspension path of $R_w$ with the field $V_w$. By
{prf:ref}`prop-convergence-of-suspension-paths` the map $\sigma(w)=\Phi_w(1,0)$ from $\mathbb{T}^d$ to $\mathbb{R}^d$ is continuous. We have
$\pi(\sigma(w))=R_w(\pi(0))=w$. So the continuous map $x\mapsto\sigma(\pi(x))-x$ on $\mathbb{R}^d$ has values in the kernel $\mathbb{Z}^d$
of $\pi$, and it is constant with a value $k$. Then $\sigma(\pi(x))=x+k$ for all $x\in\mathbb{R}^d$. The left-hand side does not change if
$x$ is replaced by $x+m$ with $m\in\mathbb{Z}^d\setminus\{0\}$, but the right-hand side does. This is a contradiction.

The constant fields with the value $a$ have the return map $R_{\pi(a)}$ by {prf:ref}`ex-suspension-paths-of-time-maps`(2), and the inverse
of the restriction of $\pi$ to $[0,1)^d$ is a Borel map. The map $(w,u)\mapsto u+w$ is smooth, so $w\mapsto R_w$ is continuous
({prf:ref}`prop-isotopies-and-isotopy-classes`(1)).
:::

(sec-return-maps-and-time-maps-on-tori)=
## Return maps and time maps

The diffeomorphisms in the theorem are the return maps of real-analytic flows on a torus of one dimension more. This is a weaker property
than being a time map of a flow on $\mathbb{T}^d$ itself.

:::{prf:example} A return map that is not a time map
:label: ex-return-map-that-is-not-a-time-map

Let $d\geq2$, and let $g(s)=\frac18(1-\cos4\pi s)$ for $s\in\mathbb{R}$. Let $T$ be the map of $\mathbb{T}^d$ with

$$
T(\pi(x))=\pi\bigl(x_1+\tfrac12,\ x_2+g(x_1),\ x_3,\dots,x_d\bigr)\qquad(x\in\mathbb{R}^d).
$$

1. We have $T\in\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$. The maps $I(r)$, $r\in\mathbb{R}$, with $I(r)(\pi(x))=\pi\bigl(x_1+\frac
   r2,\,x_2+r\,g(x_1),\,x_3,\dots,x_d\bigr)$ form a real-analytic suspension path of $T$ that preserves $\lambda$. Its field is

   $$
     V(\pi(y),\pi(r))=\bigl(\tfrac12,\ g(y_1-\tfrac r2),\ 0,\dots,0\bigr)\qquad(y\in\mathbb{R}^d,\ r\in\mathbb{R}).
   $$
1. There is no flow $\varphi$ of $\mathbb{R}$ on the topological space $\mathbb{T}^d$ with $\varphi_1=T$.
:::

:::{prf:proof}
(1) The function $g$ has the period $\frac12$. Let $\Phi(r,x)=\bigl(x_1+\frac r2,\,x_2+r\,g(x_1),\,x_3,\dots,x_d\bigr)$. This map is
real-analytic, and $\Phi(r,x+m)=\Phi(r,x)+m$ for $m\in\mathbb{Z}^d$. For every $r$ the map $\Phi(r,\cdot)$ is bijective with $\det
D_x\Phi(r,x)=1$. So it is a lift of an element $I(r)$ of $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$
({prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(3) and (4) and
{prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3)). The map $(r,u)\mapsto I(r)(u)$ is smooth
({prf:ref}`prop-local-diffeomorphisms`(4)), $I(0)=\mathrm{id}$, and $I(1)=T$. The second component of $\Phi(r,\Phi(1,x))$ is
$x_2+g(x_1)+r\,g(x_1+\frac12)=x_2+(r+1)g(x_1)$, and the first one is $x_1+\frac12+\frac r2$. So $\Phi(r,\Phi(1,x))=\Phi(r+1,x)$, and hence
$I(r)\circ T=I(r+1)$. If $y=\Phi(r,x)$, then $x_1=y_1-\frac r2$ and $\partial_r\Phi(r,x)=(\frac12,g(x_1),0,\dots,0)$. This gives the field.

(2) We have $T^2(\pi(x))=\pi(x_1+1,\,x_2+2g(x_1),\,x_3,\dots,x_d)$, and $0\leq2g(x_1)\leq\frac12$. So $T^2(\pi(x))=\pi(x)$ if and only if
$g(x_1)=0$, that is, if and only if $2x_1\in\mathbb{Z}$. Suppose that $\varphi$ is a flow with $\varphi_1=T$. We have $T^2(0)=0$. So

$$
T^2(\varphi_t(0))=\varphi_{2+t}(0)=\varphi_t(T^2(0))=\varphi_t(0)\qquad(t\in\mathbb{R}).
$$

Hence the first coordinate of $\varphi_t(0)$ belongs to the set $\{\pi(0),\pi(\frac12)\}$ for every $t$. It is a continuous function of $t$
on a connected space, so it is constant with the value $\pi(0)$. But the first coordinate of $\varphi_1(0)=T(0)$ is $\pi(\frac12)$.
:::

:::{prf:remark} Two ways to include a map in a flow
:label: rem-inclusion-of-maps-in-analytic-flows

A diffeomorphism $T$ of $\mathbb{T}^d$ can be included in a flow in two ways.

1. In the first one, $T=e^X$ is a time map of the flow of a vector field $X$ on $\mathbb{T}^d$. Then $T$ commutes with all diffeomorphisms
   $e^{tX}$. If $d\geq2$, there is a real-analytic diffeomorphism that is isotopic to the identity and preserves $\lambda$, but that is not
   a time map of any flow, not even of a continuous one ({prf:ref}`ex-return-map-that-is-not-a-time-map`).
1. In the second one, $T=P_V$ is the return map of a periodic field $V$, that is, of the flow of $(V,1)$ on $\mathbb{T}^{d+1}$ to the torus
   $\mathbb{T}^d\times\{0\}$, and the time of the return is $1$ at every point. A return map is isotopic to the identity
   ({prf:ref}`cor-return-maps-of-periodic-fields`(1)). If $T$ is real-analytic, this necessary condition is also sufficient, the field can
   be chosen real-analytic, and it can be chosen spatially divergence-free if $T$ preserves $\lambda$
   ({prf:ref}`thm-borel-choice-of-periodic-fields`(1)).

The first way is a special case of the second, with a field that does not depend on the time
({prf:ref}`ex-suspension-paths-of-time-maps`(1)). If $T$ is not isotopic to the identity, then it is still the return map of its suspension,
which is a flow on the mapping torus ({prf:ref}`prop-suspension-of-a-diffeomorphism`).
:::

% history

The question of when a map is the return map of a flow comes from the study of Hamiltonian systems whose energy depends periodically on the
time. Pronin and Treschev give an account of its history. They note that a map which is not isotopic to the identity cannot be included in a
flow in this way, and that Douady treated smooth symplectic maps with a generating function (p. 14 of {cite}`ProninTreschev1997`). Conley
and Zehnder treated smooth symplectic diffeomorphisms of a torus that leave the centre of mass fixed, in their work on fixed points, and for
smooth maps without a further structure Pronin and Treschev call the problem almost trivial (pp. 14–15 of {cite}`ProninTreschev1997`). For
real-analytic maps the seam between the end and the beginning of a period is the difficulty. The same account names Douady, Kuksin, and
Kuksin and Pöschel for maps close to integrable ones, and Trifonov for general maps (p. 15 of {cite}`ProninTreschev1997`). The article of
Kuksin and Pöschel of 1994 includes a small real-analytic and exact symplectic perturbation of an integrable map in the flow of a
real-analytic Hamiltonian field that has the period $1$ in the time (Theorem 1, p. 4 of version 1.1 of {cite}`KuksinPoeschel1994`). Its
proof embeds the quotient of a manifold by a return map in a Euclidean space by Grauert's theorem (p. 15 of version 1.1 of
{cite}`KuksinPoeschel1994`). The authors write that it mostly follows a scheme proposed by Douady (p. 8 of version 1.1 of
{cite}`KuksinPoeschel1994`). The locators for this article refer to its version 1.1 of November 1992, which is on the website of Kuksin.

According to Pronin and Treschev, all these proofs in the real-analytic case use the theorem of Grauert on the embedding of real-analytic
manifolds in Euclidean spaces, or modified versions of it (p. 15 of {cite}`ProninTreschev1997`). The theorem was published in 1958
{cite:p}`Grauert1958`. The density of the real-analytic maps between compact real-analytic manifolds, which is used on this page, rests on
the same theorem and is in the book of Kriegl and Michor (Lemma 42.7, pp. 442–443 of {cite}`KrieglMichor1997`). Pronin and Treschev found
another method, an averaging procedure that does not use Grauert's theorem. They proved in 1997 that a diffeomorphism of a compact
real-analytic manifold is the return map of a real-analytic field that is periodic in the time, if it is the end of the path given by
real-analytic fields whose dependence on the time is of class $C^2$. The field can be taken from the same Lie algebra as these fields, for
example from that of the volume-preserving or of the Hamiltonian fields (Theorem 1, p. 16 of {cite}`ProninTreschev1997`). In a footnote they
report a remark of Herman that the result can also be obtained from Grauert's theorem (p. 16 of {cite}`ProninTreschev1997`). The proof of
{prf:ref}`lem-analytic-trivialisation-of-a-mapping-torus` is of this second kind.

Treschev published in 2020 a note on smooth diffeomorphisms of a compact manifold that preserve a volume {cite:p}`Treschev2020`. It contains
the formula for the flow in {prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms` for general families of diffeomorphisms, as a flow on
the product with the real line, and the theorem that the diffeomorphisms that are isotopic to a given return map, within the group of those
that preserve the volume, are again return maps of volume-preserving flows on the product with a circle (pp. 187–188 of
{cite}`Treschev2020`).

A preprint of Lupini, which has not been refereed, uses paths of diffeomorphisms with $I(r+1)=I(r)\circ T$ to write the suspensions of $T$
and $T^{-1}$ as real-analytic flows on the standard three-dimensional torus (Section 5.4, p. 23 of {cite}`LupiniFiveTorus2026`), and proves
the theorem on the Borel choice of the field (Section 5.5, Lemma 5.2, pp. 23–24 of {cite}`LupiniFiveTorus2026`). There $d=2$, and the paths
of the first of these sections come from a construction of diffeomorphisms by successive approximation, whose lifts are entire functions
(Theorem 5.1, p. 20 of {cite}`LupiniFiveTorus2026`). The preprint applies the suspension to flows on the three-dimensional torus and their
reversed flows (Section 8, p. 32 of {cite}`LupiniFiveTorus2026`). Its proof of the existence of the real-analytic field approximates a
smooth trivialisation of the mapping torus by a real-analytic map, shows by a degree argument that the result is a diffeomorphism, and
corrects the volume by a triangular map. The preprint takes this scheme from Kuksin and Pöschel and from Douady (Section 5.5, p. 23 of
{cite}`LupiniFiveTorus2026`). The proof on this page is written for all dimensions. It uses that the diffeomorphisms form an open set in the
place of the degree, and the retraction onto the diffeomorphisms that preserve the Haar measure in the place of the correction on the
mapping torus. The selection of the field goes back, as there, to the compact sets of real-analytic fields with prescribed bounds for the
Fourier coefficients. That a continuous surjective map between compact metrizable spaces has a right inverse of the first Baire class is an
exercise in the book of Kechris, who attributes it to Saint Raymond (Exercise 24.20, p. 195 of {cite}`Kechris1995`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). It contains the vector field of a smooth family of
diffeomorphisms of a manifold, with the theorem that the family is recovered from the flow of the field
(`TauCeti/Geometry/Manifold/Flow/Eulerian.lean`); the relation of the flow of a periodic field after one more period with the return map
(`Periodic.lean` in the same directory); the mapping torus as a manifold of the same class as the diffeomorphism, which may be the
real-analytic one (`TauCeti/Geometry/Manifold/Instances/MappingTorus.lean`); and diffeomorphisms between mapping tori that are induced by
families of diffeomorphisms (`TauCeti/Geometry/Manifold/Instances/MappingTorus/Map.lean`) with a condition that for the mapping torus of the
identity is (c) of {prf:ref}`def-suspension-path-of-a-diffeomorphism`, for example by isotopies (`Isotopy.lean` in the same directory). The
code does not cover the lifts of families on tori, the equivalence of the convergence of fields and of paths, the real-analytic suspension
paths of a given diffeomorphism, the condition on the Haar measure, suspension flows as special flows on a torus, or the Borel choice of the
field.
