(sec-root-systems-weyl-groups)=
# Root systems and Weyl groups

A root system is a finite set of non-zero vectors that spans a vector space and has a strong
symmetry: for each vector $\alpha$ of the set there is a reflection that takes $\alpha$ to
$-\alpha$, maps the set to itself, and changes every vector of the set by an integral multiple of
$\alpha$. The roots of a finite-dimensional complex semisimple Lie algebra form such a set, and
the classification of these algebras reduces to that of root systems. For example, let $\Phi$
consist of the six vertices of a regular hexagon with its centre at the origin of the plane. The
reflection in the line perpendicular to a vertex $\alpha$ permutes the vertices, and it adds
$\pm\alpha$ or $\pm2\alpha$ to each of them.

The reflections of a root system generate a finite group, its Weyl group. In the example this
group has six elements, although the hexagon has twelve symmetries. The definition of a root
system uses neither lengths nor angles: a reflection is described by a vector and a linear form,
so that root systems make sense over every field of characteristic $0$. On a real vector space one
can then construct a scalar product for which the Weyl group consists of orthogonal maps, and with
its help one sees that two roots can form only a few angles.

This page contains the following statements.

* {prf:ref}`def-linear-reflection`, {prf:ref}`prop-linear-reflections`, and {prf:ref}`lem-unique-reflection`: reflections of modules and
  vector spaces.
* {prf:ref}`def-root-system` and {prf:ref}`prop-root-system-coroots`: root systems, their coroots, and proportional roots.
* {prf:ref}`def-root-system-weyl-group` and {prf:ref}`prop-root-system-weyl-group`: the Weyl group.
* {prf:ref}`thm-root-system-canonical-form`: the canonical bilinear form of a root system and its rational structure.
* {prf:ref}`prop-dual-root-system`: the dual root system.
* {prf:ref}`thm-euclidean-root-systems`: root systems in spaces with a scalar product, and extension of scalars.
* {prf:ref}`ex-classical-root-systems`: the classical root systems, and the root systems of rank $1$.
* {prf:ref}`def-root-pairing` and {prf:ref}`prop-root-pairings-root-systems`: root pairings over a commutative ring and root data.
* {prf:ref}`thm-two-roots`, {prf:ref}`cor-root-sums`, and {prf:ref}`prop-root-strings`: two roots, their angle, their sum and
  difference, and root strings.

**Conventions.** $R$ is a commutative ring with $1$. For an $R$-module $M$ let $M^*$ be the module of all linear maps $M\to R$. We write
$\langle x,f\rangle=f(x)$ for $x\in M$ and $f\in M^*$. From {prf:ref}`lem-unique-reflection` on, $K$ is a field of characteristic $0$, and $\mathbb{Q}$ is
regarded as a subfield of $K$. A *scalar product* on a real vector space is a symmetric bilinear form $(\ ,\,)$ with $(x,x)>0$ for all $x\neq0$.

## Reflections

:::{prf:definition} Reflections
:label: def-linear-reflection

Let $M$ be an $R$-module, and let $x\in M$ and $f\in M^*$ with $\langle x,f\rangle=2$. The *reflection* of $M$ with the vector $x$ and the form
$f$ is the linear map
$$
s_{x,f}\colon M\to M,\qquad s_{x,f}(y)=y-\langle y,f\rangle x.
$$
:::

:::{prf:proposition} Properties of reflections
:label: prop-linear-reflections

Let $M$ be an $R$-module, let $x\in M$ and $f\in M^*$ with $\langle x,f\rangle=2$, and let $s=s_{x,f}$.

1. We have $s(x)=-x$ and $s\circ s=1$, and $s(y)=y$ for all $y\in M$ with $\langle y,f\rangle=0$.
1. Let $g\colon M\to M'$ be an isomorphism of $R$-modules. Then $g\circ s_{x,f}\circ g^{-1}=s_{g(x),f\circ g^{-1}}$.
1. For $h\in M^*$ let $s^*(h)=h-\langle x,h\rangle f$. The map $s^*$ is the reflection of $M^*$ with the vector $f$ and the form
   $h\mapsto\langle x,h\rangle$. We have $\langle s(y),h\rangle=\langle y,s^*(h)\rangle$ for all $y\in M$ and $h\in M^*$.
1. Let $B$ be a symmetric bilinear form on $M$. If $B(s(y),s(z))=B(y,z)$ for all $y,z\in M$, then
   $$
   2B(y,x)=\langle y,f\rangle B(x,x)\quad\text{for all }y\in M.
   $$
   The converse holds if $2r=0$ implies $r=0$ for $r\in R$.
1. Let $R$ be a field whose characteristic is not $2$. Then $M$ is the direct sum of the line $Rx$ and of $\ker f$. The linear maps $t\colon M\to M$ with
   $t\circ t=1$ for which $\{y:t(y)=-y\}$ is a line are exactly the reflections of $M$. We have $s_{x,f}=s_{x',f'}$ if and only if there is
   $c\in R$ with $c\neq0$, $x'=cx$, and $f'=c^{-1}f$.

:::

:::{prf:proof}
(1) We have $s(x)=x-2x=-x$. So $s(s(y))=s(y)-\langle y,f\rangle s(x)=y$. The last claim is clear.

(2) For $z\in M'$ we have $g(s_{x,f}(g^{-1}(z)))=z-\langle g^{-1}(z),f\rangle g(x)$, and $\langle g(x),f\circ g^{-1}\rangle=\langle x,f\rangle=2$.

(3) The form $h\mapsto\langle x,h\rangle$ has the value $2$ at $f$. Both sides of the last equation are $\langle y,h\rangle-\langle y,f\rangle\langle x,h\rangle$.

(4) If $s$ preserves $B$, then $-B(y,x)+\langle y,f\rangle B(x,x)=B(s(y),s(x))=B(y,x)$. Conversely, suppose that the equation holds. Then
$$
\begin{aligned}
2\bigl(B(s(y),s(z))-B(y,z)\bigr)&=-2\langle z,f\rangle B(y,x)-2\langle y,f\rangle B(x,z)\\
&\qquad+2\langle y,f\rangle\langle z,f\rangle B(x,x)=0,
\end{aligned}
$$
because the first two terms on the right are both $-\langle y,f\rangle\langle z,f\rangle B(x,x)$.

(5) Since $\langle x,f\rangle=2\neq0$, every $y\in M$ is the sum of $\frac12\langle y,f\rangle x$ and an element of $\ker f$, and $Rx\cap\ker f=0$. The equation
$s(y)=-y$ means that $2y=\langle y,f\rangle x$. So it holds exactly for $y\in Rx$, and $s$ has the two properties. Conversely, let $t\circ t=1$, and let
$\{y:t(y)=-y\}=Rx$ with $x\neq0$. For every $y\in M$ the vector $y-t(y)$ is taken to its negative by $t$. So $y-t(y)=\langle y,f\rangle x$ for a unique
scalar $\langle y,f\rangle$, and $f$ is linear. For $y=x$ we get $\langle x,f\rangle=2$. Hence $t=s_{x,f}$. If $s_{x,f}=s_{x',f'}$, then
$Rx=Rx'$, so $x'=cx$ with $c\neq0$, and $\langle y,f\rangle x=\langle y,f'\rangle cx$ for all $y$. So $f'=c^{-1}f$. The converse is clear.
:::

:::{prf:lemma} Uniqueness of the reflection
:label: lem-unique-reflection

Let $V$ be a vector space over a field $K$ of characteristic $0$, let $\Phi$ be a finite set that spans $V$, and let $x\in V$ with $x\neq0$. There is at most
one form $f\in V^*$ with $\langle x,f\rangle=2$ and $s_{x,f}(\Phi)\subseteq\Phi$.
:::

:::{prf:proof}
Let $f$ and $g$ be two such forms, and let $h=f-g$ and $u=s_{x,g}\circ s_{x,f}$. For $y\in V$ we get
$$
u(y)=y-\langle y,f\rangle x-\langle y,g\rangle x+2\langle y,f\rangle x=y+\langle y,h\rangle x.
$$
Since $\langle x,h\rangle=0$, it follows that $u^n(y)=y+n\langle y,h\rangle x$ for all $n\geq1$. The map $u$ is injective and takes the finite set
$\Phi$ into itself. So it permutes $\Phi$, and there is $n\geq1$ such that $u^n$ is the identity on $\Phi$, and hence on $V$. Then $n\langle y,h\rangle x=0$ for all $y\in V$.
Since $x\neq0$ and $K$ has characteristic $0$, we get $h=0$.
:::

The lemma is false in positive characteristic. For example, let $V=\mathbb{F}_3^2$ and $\Phi=V\setminus\{0\}$. Every reflection of $V$ maps $\Phi$ to itself,
and there are three forms $f$ with $\langle(1,0),f\rangle=2$.

## Root systems

:::{prf:definition} Root systems
:label: def-root-system

Let $V$ be a vector space over a field $K$ of characteristic $0$. A *root system* in $V$ is a finite subset $\Phi$ of $V$ with the following properties.

1. $\Phi$ spans $V$, and $0\notin\Phi$.
1. For every $\alpha\in\Phi$ there is $\alpha^\vee\in V^*$ with $\langle\alpha,\alpha^\vee\rangle=2$ and $s_{\alpha,\alpha^\vee}(\Phi)\subseteq\Phi$.
1. $\langle\beta,\alpha^\vee\rangle$ is an integer for all $\alpha,\beta\in\Phi$.

By {prf:ref}`lem-unique-reflection` the form $\alpha^\vee$ in (2) is determined by $\Phi$ and $\alpha$, so that (3) makes sense. The elements of $\Phi$ are the *roots*. The form
$\alpha^\vee$ is the *coroot* of $\alpha$, and $s_\alpha=s_{\alpha,\alpha^\vee}$ is the *reflection* of $\alpha$. The integers
$\langle\beta,\alpha^\vee\rangle$ are the *Cartan integers*. The dimension of $V$, which is finite, is the *rank* of $\Phi$. The root system is *reduced* if
$K\alpha\cap\Phi=\{\alpha,-\alpha\}$ for all $\alpha\in\Phi$.

An *isomorphism* from $\Phi$ to a root system $\Phi'$ in a vector space $V'$ over $K$ is an isomorphism $g\colon V\to V'$ of vector spaces with
$g(\Phi)=\Phi'$. The isomorphisms from $\Phi$ to $\Phi$ are the *automorphisms* of $\Phi$, and they form a group $\operatorname{Aut}(\Phi)$.
:::

The empty set is a root system of rank $0$ in $V=0$. For roots $\alpha$ and $\beta$ the definition of $s_\alpha$ says that
$$
s_\alpha(\beta)=\beta-\langle\beta,\alpha^\vee\rangle\alpha.
$$
Since $s_\alpha$ is injective and $\Phi$ is finite, $s_\alpha(\Phi)=\Phi$. So $s_\alpha$ is an automorphism of $\Phi$.

:::{prf:proposition} Coroots and proportional roots
:label: prop-root-system-coroots

Let $\Phi$ be a root system in $V$, and let $\alpha,\beta\in\Phi$.

1. If $g$ is an isomorphism from $\Phi$ to a root system $\Phi'$, then $g(\alpha)^\vee=\alpha^\vee\circ g^{-1}$, $g\circ s_\alpha\circ g^{-1}=s_{g(\alpha)}$,
   and $\langle g(\beta),g(\alpha)^\vee\rangle=\langle\beta,\alpha^\vee\rangle$.
1. $s_\alpha(\beta)^\vee=\beta^\vee-\langle\alpha,\beta^\vee\rangle\alpha^\vee$.
1. $-\alpha\in\Phi$, $(-\alpha)^\vee=-\alpha^\vee$, and $s_{-\alpha}=s_\alpha$.
1. If $\beta=c\alpha$ with $c\in K$, then $c\in\{\pm\frac12,\pm1,\pm2\}$, $\beta^\vee=c^{-1}\alpha^\vee$, and $s_\beta=s_\alpha$. The vectors $\frac12\alpha$ and $2\alpha$ are not both
   roots.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-linear-reflections`(2) the map $g\circ s_\alpha\circ g^{-1}$ is the reflection with the vector $g(\alpha)$ and the form $\alpha^\vee\circ g^{-1}$. It
takes $\Phi'=g(\Phi)$ to itself. So {prf:ref}`lem-unique-reflection` shows that $\alpha^\vee\circ g^{-1}=g(\alpha)^\vee$. The other claims follow.

(2) Apply (1) to the automorphism $s_\alpha$ and the root $\beta$. Since $s_\alpha^{-1}=s_\alpha$, we get $s_\alpha(\beta)^\vee=\beta^\vee\circ s_\alpha$, and this is
$\beta^\vee-\langle\alpha,\beta^\vee\rangle\alpha^\vee$ by {prf:ref}`prop-linear-reflections`(3).

(4) The reflection with the vector $c\alpha$ and the form $c^{-1}\alpha^\vee$ is $s_\alpha$, so it takes $\Phi$ to itself, and {prf:ref}`lem-unique-reflection` gives
$\beta^\vee=c^{-1}\alpha^\vee$. Now $2c=\langle\beta,\alpha^\vee\rangle$ and $2c^{-1}=\langle\alpha,\beta^\vee\rangle$ are integers with the product $4$. So $2c$ is one of $\pm1$, $\pm2$,
and $\pm4$. If $\frac12\alpha$ and $2\alpha$ were both roots, then the factor $4$ would contradict this.

(3) We have $-\alpha=s_\alpha(\alpha)\in\Phi$, and the rest is the case $c=-1$ of (4).
:::

So for every root $\alpha$ the set $K\alpha\cap\Phi$ is $\{\pm\alpha\}$, $\{\pm\alpha,\pm2\alpha\}$, or $\{\pm\frac12\alpha,\pm\alpha\}$. A root $\alpha$ is
*indivisible* if $\frac12\alpha$ is not a root. In a reduced root system all roots are indivisible.

## The Weyl group and the canonical form

:::{prf:definition} Weyl group
:label: def-root-system-weyl-group

The *Weyl group* $W(\Phi)$ of a root system $\Phi$ in $V$ is the subgroup of $\operatorname{Aut}(\Phi)$ that is generated by the reflections $s_\alpha$ with
$\alpha\in\Phi$.
:::

:::{prf:proposition} The Weyl group is finite
:label: prop-root-system-weyl-group

Let $\Phi$ be a root system. An automorphism of $\Phi$ that fixes every root is the identity. So $\operatorname{Aut}(\Phi)$ and $W(\Phi)$ are isomorphic to groups of
permutations of the finite set $\Phi$, and they are finite. The group $W(\Phi)$ is a normal subgroup of $\operatorname{Aut}(\Phi)$.
:::

:::{prf:proof}
The first claim holds because $\Phi$ spans $V$. For $g\in\operatorname{Aut}(\Phi)$ and $\alpha\in\Phi$ we have $gs_\alpha g^{-1}=s_{g(\alpha)}$ by
{prf:ref}`prop-root-system-coroots`(1). So conjugation by $g$ permutes the generators of $W(\Phi)$.
:::

:::{prf:theorem} The canonical bilinear form and the rational structure
:label: thm-root-system-canonical-form

Let $\Phi$ be a root system in $V$, and let $V_{\mathbb{Q}}$ be the set of all linear combinations of roots with rational coefficients. For $x,y\in V$ let
$$
B_\Phi(x,y)=\sum_{\alpha\in\Phi}\langle x,\alpha^\vee\rangle\langle y,\alpha^\vee\rangle.
$$

1. $B_\Phi$ is a symmetric bilinear form on $V$, and $B_\Phi(g(x),g(y))=B_\Phi(x,y)$ for all $g\in\operatorname{Aut}(\Phi)$.
1. $B_\Phi(x,y)$ is rational for $x,y\in V_{\mathbb{Q}}$, and $B_\Phi(x,x)>0$ for all $x\in V_{\mathbb{Q}}$ with $x\neq0$. For a root $\alpha$ and all
   $x\in V$ we have
   $$
   \langle x,\alpha^\vee\rangle=\frac{2B_\Phi(x,\alpha)}{B_\Phi(\alpha,\alpha)}.
   $$
1. Every basis of the vector space $V_{\mathbb{Q}}$ over $\mathbb{Q}$ is a basis of $V$ over $K$. The set $\Phi$ is a root system in $V_{\mathbb{Q}}$, with the
   same Cartan integers.
1. $B_\Phi$ is nondegenerate, and the coroots span $V^*$. The only vector of $V$ that is fixed by $W(\Phi)$ is $0$.

:::

:::{prf:proof}
(1) For $g\in\operatorname{Aut}(\Phi)$ we have $\alpha^\vee\circ g=g^{-1}(\alpha)^\vee$ by {prf:ref}`prop-root-system-coroots`(1). So the sum for $B_\Phi(g(x),g(y))$ is the sum
for $B_\Phi(x,y)$ in another order.

(2) The numbers $\langle\beta,\alpha^\vee\rangle$ with $\alpha,\beta\in\Phi$ are integers. So $\langle x,\alpha^\vee\rangle$ is rational for $x\in V_{\mathbb{Q}}$. Hence $B_\Phi$ has
rational values on $V_{\mathbb{Q}}$, and $B_\Phi(x,x)$ is a sum of squares of rational numbers. Suppose that $B_\Phi(x,x)=0$. Then $\langle x,\alpha^\vee\rangle=0$ for all
$\alpha\in\Phi$. The vector space $V_{\mathbb{Q}}$ over $\mathbb{Q}$ has finite dimension. So there is a symmetric bilinear form $C_0$ on it with $C_0(y,y)>0$ for all $y\neq0$, for example the
form for which some basis is orthonormal. The finite group $W=W(\Phi)$ maps $V_{\mathbb{Q}}$ to itself. The form $C(y,z)=\sum_{w\in W}C_0(w(y),w(z))$ is symmetric and invariant under $W$, and
$C(y,y)>0$ for $y\neq0$. {prf:ref}`prop-linear-reflections`(4), for the $\mathbb{Q}$-module $V_{\mathbb{Q}}$ and the reflection $s_\alpha$, gives
$2C(x,\alpha)=\langle x,\alpha^\vee\rangle C(\alpha,\alpha)=0$ for every root $\alpha$. Since the roots span $V_{\mathbb{Q}}$, we get $C(x,x)=0$ and $x=0$. This proves the second claim. The
formula for $\langle x,\alpha^\vee\rangle$ follows from (1) and {prf:ref}`prop-linear-reflections`(4), because $B_\Phi(\alpha,\alpha)\neq0$.

(3) Let $e_1,\dots,e_n$ be a basis of $V_{\mathbb{Q}}$ over $\mathbb{Q}$. These vectors span $V$ over $K$, because their span contains $\Phi$. The matrix $G=(B_\Phi(e_i,e_j))$ has rational
entries, and $\det G\neq0$ by (2) and {prf:ref}`thm-nondegenerate-bilinear-forms`. If $\sum_ic_ie_i=0$ with $c_i\in K$, then $\sum_ic_iB_\Phi(e_i,e_j)=0$ for all $j$, so
$c_i=0$ for all $i$. Hence $e_1,\dots,e_n$ is a basis of $V$. The forms $\alpha^\vee$ take rational values on $V_{\mathbb{Q}}$, and their restrictions to $V_{\mathbb{Q}}$ have the
properties in {prf:ref}`def-root-system`.

(4) The matrix $G$ is the matrix of $B_\Phi$ with respect to a basis of $V$, so $B_\Phi$ is nondegenerate by {prf:ref}`thm-nondegenerate-bilinear-forms`. If $\langle x,\alpha^\vee\rangle=0$ for all
$\alpha\in\Phi$, then $B_\Phi(x,y)=0$ for all $y\in V$, so $x=0$. Since $V$ has finite dimension, it follows that the coroots span $V^*$. If $x$ is fixed by $W(\Phi)$, then
$\langle x,\alpha^\vee\rangle\alpha=x-s_\alpha(x)=0$ for all $\alpha$, so $x=0$.
:::

In particular, $B_\Phi(\alpha,\alpha)$ is a positive integer for every root $\alpha$. Roots are linearly independent over $K$ if and only if they are linearly independent over $\mathbb{Q}$.

:::{prf:proposition} The dual root system
:label: prop-dual-root-system

Let $\Phi$ be a root system in $V$. We identify $V$ with $V^{**}$: a vector $x$ is the form $h\mapsto\langle x,h\rangle$ on $V^*$. The set
$\Phi^\vee=\{\alpha^\vee:\alpha\in\Phi\}$ is a root system in $V^*$, the *dual root system* of $\Phi$. The coroot of $\alpha^\vee$ is $\alpha$. So
$\alpha\mapsto\alpha^\vee$ is a bijection from $\Phi$ to $\Phi^\vee$, and $(\Phi^\vee)^\vee=\Phi$. The root system $\Phi^\vee$ is reduced if and only if $\Phi$ is
reduced. The map $w\mapsto(h\mapsto h\circ w^{-1})$ is an isomorphism from $W(\Phi)$ to $W(\Phi^\vee)$ that takes $s_\alpha$ to $s_{\alpha^\vee}$.
:::

:::{prf:proof}
The finite set $\Phi^\vee$ spans $V^*$ by {prf:ref}`thm-root-system-canonical-form`(4), and it does not contain $0$. The form $h\mapsto\langle\alpha,h\rangle$ has the value $2$ at
$\alpha^\vee$. By {prf:ref}`prop-root-system-coroots`(2) the reflection $h\mapsto h-\langle\alpha,h\rangle\alpha^\vee$ takes $\beta^\vee$ to $s_\alpha(\beta)^\vee\in\Phi^\vee$.
The numbers $\langle\alpha,\beta^\vee\rangle$ are integers. So $\Phi^\vee$ is a root system, and $\alpha$ is the coroot of $\alpha^\vee$. In particular $\alpha$ is determined by
$\alpha^\vee$. By {prf:ref}`prop-root-system-coroots`(4), for $\Phi$ and for $\Phi^\vee$, two roots are proportional if and only if their coroots are. This gives the claim on reduced root
systems. The map $w\mapsto(h\mapsto h\circ w^{-1})$ is an injective homomorphism from the group of automorphisms of the vector space $V$ to that of $V^*$. It takes $s_\alpha$
to $h\mapsto h\circ s_\alpha=s_{\alpha^\vee}(h)$ by {prf:ref}`prop-linear-reflections`(3), so it takes the generators of $W(\Phi)$ to those of $W(\Phi^\vee)$.
:::

:::{prf:theorem} Root systems and scalar products
:label: thm-euclidean-root-systems

1. Let $V$ be a vector space over $K$ with a symmetric bilinear form $(\ ,\,)$, and let $\Phi$ be a finite set that spans $V$. Suppose that for all
   $\alpha,\beta\in\Phi$
   $$
   (\alpha,\alpha)\neq0,\qquad\frac{2(\beta,\alpha)}{(\alpha,\alpha)}\in\mathbb{Z},\qquad\beta-\frac{2(\beta,\alpha)}{(\alpha,\alpha)}\alpha\in\Phi.
   $$
   Then $\Phi$ is a root system in $V$, and $\langle x,\alpha^\vee\rangle=\frac{2(x,\alpha)}{(\alpha,\alpha)}$ for $x\in V$ and $\alpha\in\Phi$. The Weyl group preserves the form.
1. Let $\Phi$ be a root system in a real vector space $V$. Then $B_\Phi$ is a scalar product on $V$ that is invariant under $W(\Phi)$. For every scalar product with this property,
   $\Phi$ satisfies the three conditions in (1), and $s_\alpha$ is the orthogonal reflection in the hyperplane of all vectors that are orthogonal to $\alpha$.
1. Let $\Phi$ be a root system in a vector space over $K$, and let $K'$ be a field of characteristic $0$. Then $\Phi$ is a root system in the vector space
   $K'\otimes_{\mathbb{Q}}V_{\mathbb{Q}}$ over $K'$. It has the same Cartan integers, and the reflections $s_\alpha$ permute $\Phi$ in the same way.

:::

:::{prf:proof}
(1) The form $\alpha^\vee=2(\cdot,\alpha)/(\alpha,\alpha)$ has the value $2$ at $\alpha$. So the hypotheses give the three properties in {prf:ref}`def-root-system`, and $0\notin\Phi$. The reflections
preserve the form by {prf:ref}`prop-linear-reflections`(4).

(2) By {prf:ref}`thm-root-system-canonical-form`(1) the form $B_\Phi$ is invariant. For $x\in V$ the number $B_\Phi(x,x)$ is the sum of the squares of the real numbers
$\langle x,\alpha^\vee\rangle$. If it is $0$, then $x=0$, because the coroots span $V^*$. Let $(\ ,\,)$ be an invariant scalar product.
{prf:ref}`prop-linear-reflections`(4) gives $\langle x,\alpha^\vee\rangle=2(x,\alpha)/(\alpha,\alpha)$. This implies the conditions in (1). The map $s_\alpha$ fixes the vectors orthogonal to
$\alpha$, and it takes $\alpha$ to $-\alpha$.

(3) By {prf:ref}`thm-root-system-canonical-form`(3) the set $\Phi$ is a root system in $V_{\mathbb{Q}}$. We regard $V_{\mathbb{Q}}$ as a subset of $V'=K'\otimes_{\mathbb{Q}}V_{\mathbb{Q}}$. A basis of
$V_{\mathbb{Q}}$ is a basis of $V'$ over $K'$, so each form $\alpha^\vee$ on $V_{\mathbb{Q}}$ extends to a unique form on $V'$. With these forms $\Phi$ has the properties
in {prf:ref}`def-root-system`, and the reflections have the same values on $\Phi$ as before.
:::

A *Euclidean space* is a real vector space of finite dimension with a scalar product. By parts (1) and (2), root systems in real vector spaces are the same as finite spanning sets in Euclidean spaces with
the three conditions, except that the scalar product is not part of the structure. By part (3), a question about the roots of a root system over $K$ can be studied in the real vector space
$V_{\mathbb{R}}=\mathbb{R}\otimes_{\mathbb{Q}}V_{\mathbb{Q}}$.

:::{prf:example} The classical root systems
:label: ex-classical-root-systems

Let $n\geq1$, let $e_1,\dots,e_n$ be the standard basis of $K^n$, and let $(x,y)=\sum_ix_iy_i$. We define
$$
\begin{aligned}
B_n&=\{\pm e_i:1\leq i\leq n\}\cup\{\pm e_i\pm e_j:1\leq i<j\leq n\},\\
C_n&=\{\pm2e_i:1\leq i\leq n\}\cup\{\pm e_i\pm e_j:1\leq i<j\leq n\},\\
D_n&=\{\pm e_i\pm e_j:1\leq i<j\leq n\}\quad(n\geq2),
\end{aligned}
$$
and $BC_n=B_n\cup C_n$. In all four cases the signs are chosen independently. Let $A_n$ be the set of all $e_i-e_j$ with $i\neq j$ in the hyperplane $V$ of
$K^{n+1}$ that consists of the vectors with $\sum_ix_i=0$.

1. These sets are root systems in $K^n$, and $A_n$ is a root system in $V$. For the proof we use {prf:ref}`thm-euclidean-root-systems`(1). The sets span the
   vector spaces. For $\alpha=\pm e_i$ and $\alpha=\pm2e_i$ the number $2(\beta,\alpha)/(\alpha,\alpha)$ is $\pm2\beta_i$ and $\pm\beta_i$, respectively, and for $\alpha=\pm e_i\pm e_j$ it is
   $(\beta,\alpha)$. So it is an integer for every vector $\beta$ with integral coordinates. The reflection of $\pm e_i$ or $\pm2e_i$ changes the sign of the $i$-th
   coordinate. The reflection of $\pm(e_i-e_j)$ interchanges the $i$-th and the $j$-th coordinate, and the reflection of $\pm(e_i+e_j)$ does this and changes the signs of both. Each of these maps
   takes the sets above that contain its vector to themselves.
1. The numbers of roots are $n(n+1)$ for $A_n$, $2n^2$ for $B_n$ and $C_n$, $2n(n+1)$ for $BC_n$, and $2n(n-1)$ for $D_n$. The root systems $A_n$, $B_n$, $C_n$, and $D_n$ are
   reduced, and $BC_n$ is not.
1. The Weyl group of $A_n$ is the symmetric group $S_{n+1}$, which permutes the coordinates. The Weyl groups of $B_n$, $C_n$, and $BC_n$ are equal. They consist of all permutations of the coordinates
   combined with all changes of signs, and they have $2^nn!$ elements. The Weyl group of $D_n$ consists of the permutations of the coordinates combined with the changes of an even number of signs, and it has
   $2^{n-1}n!$ elements.
1. If the form is used to identify $V$ with $V^*$ and $K^n$ with its dual space, then the coroot of $\alpha$ is the vector $2\alpha/(\alpha,\alpha)$. So $A_n$, $D_n$, and $BC_n$ are equal to
   their dual root systems, and $B_n$ and $C_n$ are dual to each other.
1. By {prf:ref}`prop-root-system-coroots`(4), a root system of rank $1$ is $\{\pm\alpha\}$ or $\{\pm\alpha,\pm2\alpha\}$ for some $\alpha$. So it is isomorphic to $A_1$ or to $BC_1$.

:::

## Root pairings and root data

In the definition of a root system the coroots are determined by the roots. If the roots do not span the space, or if one works over a ring, then the coroots have to be given together with the roots.

:::{prf:definition} Root pairings and root data
:label: def-root-pairing

Let $R$ be a commutative ring, and let $I$ be a set. A *root pairing* over $R$ with the index set $I$ consists of $R$-modules $M$ and $N$, a bilinear map
$\langle\ ,\,\rangle\colon M\times N\to R$, and injective maps $i\mapsto\alpha_i$ from $I$ to $M$ and $i\mapsto\alpha_i^\vee$ from $I$ to $N$, such that the following holds.

1. The pairing is *perfect*: the maps $M\to N^*$ and $N\to M^*$ that it defines are bijective.
1. $\langle\alpha_i,\alpha_i^\vee\rangle=2$ for all $i\in I$.
1. For every $i\in I$ there is a permutation $\sigma_i$ of $I$ such that for all $j\in I$
   $$
   \alpha_j-\langle\alpha_j,\alpha_i^\vee\rangle\alpha_i=\alpha_{\sigma_i(j)}\quad\text{and}\quad
   \alpha_j^\vee-\langle\alpha_i,\alpha_j^\vee\rangle\alpha_i^\vee=\alpha_{\sigma_i(j)}^\vee.
   $$

The root pairing is *finite* if $I$ is finite, and *crystallographic* if every $\langle\alpha_j,\alpha_i^\vee\rangle$ is a multiple of $1\in R$ by an integer. A *root datum*
is a finite root pairing over $\mathbb{Z}$ for which $M$ is a free module of finite rank.
:::

The definition is symmetric. If $M$ and $N$, and the vectors $\alpha_i$ and $\alpha_i^\vee$, change places, then one gets another root pairing, the *dual* root pairing.

:::{prf:proposition} Root pairings over a field, and root data
:label: prop-root-pairings-root-systems

Let $K$ be a field of characteristic $0$.

1. Let $\Phi$ be a root system in a vector space $V$ over $K$. Then $V$ and $V^*$, with the pairing $\langle x,f\rangle=f(x)$ and the vectors $\alpha$ and $\alpha^\vee$ for $\alpha\in\Phi$, form a finite crystallographic
   root pairing with the index set $\Phi$.
1. Conversely, let a finite crystallographic root pairing over $K$ be given such that the vectors $\alpha_i$ span $M$. Then $\{\alpha_i:i\in I\}$ is a root system in $M$, and the isomorphism
   $N\to M^*$ takes $\alpha_i^\vee$ to the coroot of $\alpha_i$. In particular the vectors $\alpha_i^\vee$ are determined by $M$, $N$, the pairing, and the vectors $\alpha_i$.
1. Let a root datum be given, and let $V$ be the subspace of $\mathbb{Q}\otimes_{\mathbb{Z}}M$ that is spanned by the vectors $\alpha_i$. Then $\{\alpha_i:i\in I\}$ is a root system in $V$, and the coroot of
   $\alpha_i$ is the restriction of the form $\langle\cdot,\alpha_i^\vee\rangle$ to $V$.

:::

:::{prf:proof}
(1) The vector space $V$ has finite dimension, so the pairing is perfect. The map $\alpha\mapsto\alpha^\vee$ is injective by {prf:ref}`prop-dual-root-system`. For $\sigma_\alpha$ we take the permutation
$\beta\mapsto s_\alpha(\beta)$. The second equation in (3) of {prf:ref}`def-root-pairing` is {prf:ref}`prop-root-system-coroots`(2).

(2) The set $\Phi=\{\alpha_i:i\in I\}$ is finite and spans $M$, and $\alpha_i\neq0$ because $\langle\alpha_i,\alpha_i^\vee\rangle=2\neq0$. The reflection with the vector $\alpha_i$ and the form
$\langle\cdot,\alpha_i^\vee\rangle$ takes $\Phi$ to itself, and the numbers $\langle\alpha_j,\alpha_i^\vee\rangle$ are integers. So $\Phi$ is a root system, and $\langle\cdot,\alpha_i^\vee\rangle$ is the
coroot of $\alpha_i$ by {prf:ref}`lem-unique-reflection`. It determines $\alpha_i^\vee$ because the pairing is perfect.

(3) Since $M$ is free, we may regard it as a subgroup of $\mathbb{Q}\otimes_{\mathbb{Z}}M$, and the forms $\langle\cdot,\alpha_i^\vee\rangle$ extend to linear forms on this vector space. The rest of the proof of (2)
applies to their restrictions to $V$.
:::

## Two roots

:::{prf:theorem} Two roots
:label: thm-two-roots

Let $\Phi$ be a root system in $V$, and let $\alpha$ and $\beta$ be two roots that are not proportional. Let $a=\langle\alpha,\beta^\vee\rangle$ and $b=\langle\beta,\alpha^\vee\rangle$.

1. We have $ab\in\{0,1,2,3\}$. If one of the numbers $a$ and $b$ is $0$, then both are $0$. Otherwise they have the same sign. So $(a,b)$ or $(b,a)$ is one of the pairs
   $$
   (0,0),\quad(1,1),\quad(-1,-1),\quad(1,2),\quad(-1,-2),\quad(1,3),\quad(-1,-3).
   $$
1. The order of $s_\alpha s_\beta$ is $2$, $3$, $4$, or $6$ if $ab$ is $0$, $1$, $2$, or $3$, respectively.
1. Let $V$ be a real vector space with a scalar product $(\ ,\,)$ that is invariant under $W(\Phi)$, and let $\theta\in(0,\pi)$ be the angle between $\alpha$ and $\beta$. Then $4\cos^2\theta=ab$, and $\cos\theta$ has the sign
   of $a$. So $\theta=\frac{\pi}{2}$ if $a=0$. If $a>0$, then $\theta$ is $\frac{\pi}{3}$, $\frac{\pi}{4}$, or $\frac{\pi}{6}$ for $ab=1$, $2$, or $3$. If $a<0$, then it is $\frac{2\pi}{3}$,
   $\frac{3\pi}{4}$, or $\frac{5\pi}{6}$. If $a\neq0$, then $(\beta,\beta)/(\alpha,\alpha)=b/a$.

:::

:::{prf:proof}
(1) Let $B=B_\Phi$, $p=B(\alpha,\alpha)$, $q=B(\beta,\beta)$, and $r=B(\alpha,\beta)$. By {prf:ref}`thm-root-system-canonical-form`(2) we have $p,q>0$, $a=2r/q$, and $b=2r/p$. So $a$ and $b$ are both $0$, or they
have the same sign. The vector $q\alpha-r\beta$ lies in $V_{\mathbb{Q}}$, and it is not $0$. Hence $0<B(q\alpha-r\beta,q\alpha-r\beta)=q(pq-r^2)$, and $0\leq ab=4r^2/(pq)<4$. Since $a$ and $b$ are integers, (1) follows.

(2) Let $P=K\alpha+K\beta$ and $u=s_\alpha s_\beta$. We compute
$$
u(\alpha)=s_\alpha(\alpha-a\beta)=(ab-1)\alpha-a\beta,\qquad u(\beta)=s_\alpha(-\beta)=b\alpha-\beta.
$$
So $u$ maps $P$ to itself, and its restriction to $P$ has the trace $ab-2$ and the determinant $-(ab-1)+ab=1$. By {prf:ref}`thm-cayley-hamilton` the restriction is a zero of the polynomial
$T^2-(ab-2)T+1$. If $ab=0$, then $a=b=0$, and $u$ is $-1$ on $P$. If $ab$ is $1$, $2$, or $3$, then the polynomial is $T^2+T+1$, $T^2+1$, or $T^2-T+1$. It divides $T^m-1$ with $m=3$, $4$, or $6$, so
$u^m=1$ on $P$. The roots of the polynomial in an algebraic closure of $K$ are eigenvalues of $u$ and have the multiplicative order $m$. So the restriction of $u$ to $P$ has the order $m$.
Now let $Q$ be the space of all $x\in V$ with $\langle x,\alpha^\vee\rangle=\langle x,\beta^\vee\rangle=0$. Then $u$ is the identity on $Q$, and $\dim Q\geq\dim V-2$. If $c\alpha+d\beta\in Q$, then $2c+bd=0$ and
$ac+2d=0$. Since $4-ab\neq0$, this implies $c=d=0$. So $V=P\oplus Q$, and $u$ has the same order on $V$ as on $P$.

(3) We have $a=2(\alpha,\beta)/(\beta,\beta)$ and $b=2(\alpha,\beta)/(\alpha,\alpha)$ by {prf:ref}`thm-euclidean-root-systems`(2). So $ab=4\cos^2\theta$, and $b/a=(\beta,\beta)/(\alpha,\alpha)$ if $a\neq0$.
:::

If $\beta=c\alpha$, then $\langle\alpha,\beta^\vee\rangle\langle\beta,\alpha^\vee\rangle=4$ by {prf:ref}`prop-root-system-coroots`(4).

:::{prf:corollary} Sums and differences of roots
:label: cor-root-sums

Let $\alpha$ and $\beta$ be roots of a root system $\Phi$.

1. If $\langle\alpha,\beta^\vee\rangle>0$ and $\alpha\neq\beta$, then $\alpha-\beta$ is a root.
1. If $\langle\alpha,\beta^\vee\rangle<0$ and $\alpha\neq-\beta$, then $\alpha+\beta$ is a root.
1. If $\alpha\neq\pm\beta$ and neither $\alpha-\beta$ nor $\alpha+\beta$ is a root, then $\langle\alpha,\beta^\vee\rangle=0$.

:::

:::{prf:proof}
(1) Suppose that the roots are not proportional. By {prf:ref}`thm-two-roots`(1) one of the positive integers $\langle\alpha,\beta^\vee\rangle$ and $\langle\beta,\alpha^\vee\rangle$ is $1$. In the first case
$\alpha-\beta=s_\beta(\alpha)$, and in the second case $\alpha-\beta=-s_\alpha(\beta)$. If the roots are proportional, then $\alpha=2\beta$ or $\beta=2\alpha$ by
{prf:ref}`prop-root-system-coroots`(4), because $\langle\alpha,\beta^\vee\rangle>0$. So $\alpha-\beta$ is $\beta$ or $-\alpha$. Part (2) is part (1) for $\alpha$ and $-\beta$, and (3) follows from both.
:::

:::{prf:proposition} Root strings
:label: prop-root-strings

Let $\alpha$ and $\beta$ be two roots of a root system $\Phi$ that are not proportional.

1. There are integers $p,q\geq0$ such that $\beta+k\alpha$ is a root exactly for the integers $k$ with $-q\leq k\leq p$.
1. The reflection $s_\alpha$ reverses the sequence $\beta-q\alpha,\dots,\beta+p\alpha$. We have $q-p=\langle\beta,\alpha^\vee\rangle$.
1. $p+q\leq3$.

The sequence $\beta-q\alpha,\dots,\beta+p\alpha$ is the *root string* through $\beta$ in the direction of $\alpha$.
:::

:::{prf:proof}
(1) Let $I$ be the set of all integers $k$ for which $\beta+k\alpha$ is a root. It is finite, and it contains $0$. Suppose that there are $r,t\in I$ with $t\geq r+2$ such that no integer between them lies in $I$. The roots
$\beta+r\alpha$ and $\beta+t\alpha$ are not proportional to $\alpha$. Since $\beta+(r+1)\alpha$ and $\beta+(t-1)\alpha$ are not roots, {prf:ref}`cor-root-sums` gives
$\langle\beta+r\alpha,\alpha^\vee\rangle\geq0$ and $\langle\beta+t\alpha,\alpha^\vee\rangle\leq0$. But the second number is the first one plus $2(t-r)$, a contradiction.

(2) We have $s_\alpha(\beta+k\alpha)=\beta-(\langle\beta,\alpha^\vee\rangle+k)\alpha$. So $k\mapsto-\langle\beta,\alpha^\vee\rangle-k$ is a decreasing bijection from $I$ to $I$, and it takes $p$ to $-q$.

(3) Let $\gamma=\beta-q\alpha$. For this root (2) says that $\langle\gamma,\alpha^\vee\rangle=-(p+q)$. The absolute value of this number is at most $3$ by {prf:ref}`thm-two-roots`(1).
:::

% history

This account follows Bourbaki's historical note (Historical Note to Chapters IV to VI, pp. 250–251
of {cite}`BourbakiLie2002`). The roots appeared in the work of Killing and Cartan on complex
semisimple Lie algebras. In this work they are linear forms on a Cartan subalgebra, and the name
comes from the fact that their values are the roots of a characteristic equation. In the
introduction to the first part of his memoir Killing considers this equation for an arbitrary
element $X$ of a Lie algebra. If the roots $\omega_i$ different from $0$ are distinct, he chooses
elements $X_i$ with $[X,X_i]=\omega_iX_i$ (pp. 254–255 of {cite}`Killing1888`). In the
introduction to the second part he calls the equation characteristic, and by its coefficients he
defines a number $l$, the rank of the Lie algebra. He supposes that no element except $0$ commutes
with all others and that the roots of a general element that are different from $0$ are distinct.
He states that all roots are then linear combinations with rational coefficients of $l$ of them.
To any two of these $l$ roots, $\omega_\iota$ and $\omega_\kappa$, he assigns an integer
$a_{\iota\kappa}$ such that $\omega_\iota+a\omega_\kappa$ is a root for every integer $a$ between
$0$ and $a_{\iota\kappa}$ (pp. 2–3 of {cite}`Killing1888b`). For a semisimple Lie algebra this is
the integer $-\langle\omega_\iota,\omega_\kappa^\vee\rangle$ in the notation of this page. The
theorem in the text has the further hypothesis that the brackets span the Lie algebra (§ 12, pp.
13–17 of {cite}`Killing1888b`).

In modern terms, the properties that Killing and Cartan established say that the roots form a
reduced root system. They also attached to each root an involutive permutation of the roots, but
at first they did not consider the group that these permutations generate. Weyl assigns to every
root $\alpha$ the reflection in the hyperplane $\alpha=0$, and he shows that these reflections
generate a finite group that maps the set of roots to itself (§ 4, pp. 367–368 of
{cite}`Weyl1926`). The group is now named after him. Van der Waerden studies finite sets of
vectors of a Euclidean space with conditions that are equivalent to those of a reduced root system
in the span of the vectors, and he determines the angles between two of these vectors and the
quotients of their lengths (pp. 448–449 of {cite}`VanDerWaerden1933`). According to Bourbaki's
note, root systems that are not reduced appeared first in Cartan's work on symmetric spaces.

The definition with a vector and a linear form, in which the vector space and its dual play
separate roles, is that of Bourbaki (Chapter VI, § 1, no. 1 of {cite}`BourbakiLie2002`). Serre
compares it with the older definition by a scalar product (Chapter V, Section 5 of
{cite}`Serre1987Lie`). Humphreys uses the name in a different sense: his root systems are the
finite sets of non-zero vectors in a Euclidean space that satisfy the conditions of a reduced root
system, except that integrality and the condition that they span the space are not required. He
calls them crystallographic if they satisfy integrality (Sections 1.2 and 2.9 of
{cite}`Humphreys1990`). In the seminar SGA 3, Demazure defines root data over $\mathbb{Z}$ by
conditions in which roots and coroots play the same part (Definition 1.1.1 of
{cite}`Demazure1970Root`). Milne defines them by the roots and compares the two definitions
(Definitions C.28 and C.37 of {cite}`Milne2017`). The books treat reflections of vector spaces and
of free modules over $\mathbb{Z}$. The root pairings of {prf:ref}`def-root-pairing` over any
commutative ring are those of Mathlib.

% formalisation-note

The file `Mathlib/LinearAlgebra/Reflection.lean` of Mathlib treats reflections of modules. It is by Oliver Nash, Deepro Choudhury, Mitchell Lee, and Johan Commelin.
{prf:ref}`lem-unique-reflection` is proved there for torsion-free modules over an integral domain of characteristic $0$. Root systems are in the folder
`Mathlib/LinearAlgebra/RootSystem`, by Oliver Nash, Scott Carnahan, and Deepro Choudhury. The basic notion there is the root pairing of
{prf:ref}`def-root-pairing`. A root system is a root pairing over a commutative ring for which the vectors $\alpha_i$ span $M$ and the vectors $\alpha_i^\vee$ span $N$, and
integrality is a separate condition. The Weyl group is a group of automorphisms of the root pairing, and the canonical bilinear form is called the root form. The root system of
a Lie algebra with a nondegenerate Killing form is in `Mathlib/Algebra/Lie/Weights/RootSystem.lean`, by Andrew Yang.

{prf:ref}`prop-root-system-weyl-group` and part (2) of {prf:ref}`thm-two-roots` were not found in Mathlib, but they are in Tau Ceti, by the Tau Ceti
contributors. In `TauCeti/LinearAlgebra` they are in the folder `RootSystem` and in the file `Reflection.lean`. Root data of the types $A_n$, $B_n$,
$C_n$, and $D_n$ were not found in Mathlib either. They are in the folder `SimplyConnectedRootDatum` of Tau Ceti. Part (3) of {prf:ref}`prop-root-pairings-root-systems` is in
the file `RootSystem/BaseChange/Rational.lean` there. The equations between $a$, $b$, and an invariant form that prove part (3) of
{prf:ref}`thm-two-roots` are in Mathlib, in the files `RootPositive.lean` and `Finite/CanonicalBilinear.lean` of the folder on root systems, by Scott Carnahan.
The values of the angle $\theta$ and the root systems $BC_n$ were found in neither of the two libraries.
