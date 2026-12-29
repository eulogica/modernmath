(sec-affine-varieties)=
# Affine varieties

An affine variety over an algebraically closed field $k$ is the set of the common zeros in $k^n$ of polynomials in $n$ variables, together with
the functions on its open subsets that are locally quotients of polynomials. For example, the parabola $\{(x,y)\in k^2:y=x^2\}$ is an affine
variety, and $(x,y)\mapsto x$ is an isomorphism from it to the line $k$. Affine varieties are determined by their rings of functions: they
correspond to the finitely generated $k$-algebras without nilpotent elements different from $0$, and the morphisms between them correspond to the
homomorphisms of algebras in the opposite direction.

This page contains the Zariski topology and the coordinate ring ({prf:ref}`def-coordinate-ring`), and the correspondence between closed
subsets and ideals ({prf:ref}`prop-closed-subsets-and-ideals`); spaces with functions ({prf:ref}`def-space-with-functions`) and their
subspaces ({prf:ref}`prop-induced-functions`); regular functions and affine varieties ({prf:ref}`def-affine-variety`) and the regular
functions on principal open subsets ({prf:ref}`thm-regular-functions-on-principal-open-subsets`); morphisms to affine varieties
({prf:ref}`thm-morphisms-to-affine-varieties`) and the equivalence with algebras ({prf:ref}`thm-affine-varieties-and-reduced-algebras`);
affine subvarieties ({prf:ref}`prop-subvarieties-of-affine-varieties`), dominant morphisms, and closed embeddings
({prf:ref}`prop-dominant-morphisms-and-closed-embeddings`); local rings and function fields ({prf:ref}`def-local-ring-at-a-point` and
{prf:ref}`prop-local-rings-of-affine-varieties`); products ({prf:ref}`thm-products-of-affine-varieties`); finite morphisms
({prf:ref}`def-finite-morphism-of-affine-varieties` and {prf:ref}`prop-finite-morphisms-of-affine-varieties`); and examples
({prf:ref}`ex-affine-varieties`).

**Conventions.** On this page $k$ is an algebraically closed field. An *algebra* is a commutative $k$-algebra with $1$, the zero ring
is allowed, and homomorphisms of algebras preserve $1$. For a set $F\subseteq k[T_1,\dots,T_n]$ the algebraic set $\mathcal{V}(F)\subseteq k^n$ and
for a set $V\subseteq k^n$ the ideal $\mathcal{I}(V)\subseteq k[T_1,\dots,T_n]$ are those of {prf:ref}`def-algebraic-set`, for $K=k$. An affine
variety is not assumed to be irreducible, although this is often a part of the definition, and the empty set is an affine variety.
Irreducible spaces are not empty ({prf:ref}`def-irreducible-space`).

(sec-closed-subsets-of-affine-space)=
## Closed subsets of affine space

:::{prf:definition} Zariski topology and coordinate ring
:label: def-coordinate-ring

Let $n\geq0$. *Affine space* $\mathbb{A}^n$ is the set $k^n$ with the *Zariski topology*, whose closed sets are the algebraic sets
$\mathcal{V}(F)$ with $F\subseteq k[T_1,\dots,T_n]$. Let $X$ be a closed subset of $\mathbb{A}^n$, with the subspace topology. The *coordinate
ring* of $X$ is the algebra
$$
k[X]=k[T_1,\dots,T_n]/\mathcal{I}(X).
$$
The class of a polynomial $p$ in $k[X]$ is regarded as the function $X\to k$, $x\mapsto p(x)$. For $E\subseteq k[X]$, $f\in k[X]$, and
$S\subseteq X$ let
$$
\begin{aligned}
\mathcal{V}_X(E)&=\{x\in X:f(x)=0\text{ for all }f\in E\},\\
D_X(f)&=\{x\in X:f(x)\neq0\},\\
\mathcal{I}_X(S)&=\{f\in k[X]:f(x)=0\text{ for all }x\in S\}.
\end{aligned}
$$
The sets $D_X(f)$ are the *principal open subsets* of $X$. We write $D(f)$ for $D_X(f)$ if $X$ is clear from the context.
:::

These sets are the closed sets of a topology, since $\varnothing=\mathcal{V}(\{1\})$, $k^n=\mathcal{V}(\varnothing)$,
$\bigcap_i\mathcal{V}(F_i)=\mathcal{V}(\bigcup_iF_i)$, and $\mathcal{V}(F)\cup\mathcal{V}(G)=\mathcal{V}(\{fg:f\in F,\ g\in G\})$. Two polynomials
have the same class in $k[X]$ if and only if they have the same values on $X$. So $k[X]$ is the algebra of the functions $X\to k$ that are given by
polynomials.

:::{prf:proposition} Closed subsets and ideals
:label: prop-closed-subsets-and-ideals

Let $X$ be a closed subset of $\mathbb{A}^n$.

1. The algebra $k[X]$ is finitely generated and reduced. It is zero if and only if $X=\varnothing$.
1. The maps $I\mapsto\mathcal{V}_X(I)$ and $Z\mapsto\mathcal{I}_X(Z)$ are mutually inverse bijections, which reverse inclusions, between the
   ideals $I$ of $k[X]$ with $\sqrt I=I$ and the closed subsets $Z$ of $X$. For every ideal $I$ of $k[X]$ we have
   $\mathcal{I}_X(\mathcal{V}_X(I))=\sqrt I$. The closure of a subset $S$ of $X$ is $\mathcal{V}_X(\mathcal{I}_X(S))$.
1. Under these bijections the prime ideals correspond to the irreducible closed subsets, and the maximal ideals correspond to the points. The
   point $x$ corresponds to the ideal $\mathfrak{m}_x=\{f\in k[X]:f(x)=0\}$, and $f\mapsto f(x)$ induces an isomorphism $k[X]/\mathfrak{m}_x\cong k$. In
   particular $X$ is irreducible if and only if $k[X]$ is an integral domain.
1. $X$ is a Noetherian space. It has only finitely many irreducible components, and they correspond to the minimal prime ideals of $k[X]$.
1. We have $D(f)\cap D(g)=D(fg)$ for $f,g\in k[X]$, and the principal open subsets form a base of the topology of $X$. For
   $f,g_1,\dots,g_r\in k[X]$ we have $D(f)\subseteq D(g_1)\cup\dots\cup D(g_r)$ if and only if $f^m\in(g_1,\dots,g_r)$ for some $m\geq1$.

:::

:::{prf:proof}
(1) If a power of a polynomial vanishes on $X$, then so does the polynomial. So $k[X]$ is reduced. It is zero if and only if the polynomial $1$
vanishes at all points of $X$, that is, if $X$ is empty.

(2) The closed subsets of $X$ are the algebraic sets that are contained in $X$. By {prf:ref}`cor-nullstellensatz-correspondence` they correspond
to the ideals $J\supseteq\mathcal{I}(X)$ of $k[T_1,\dots,T_n]$ with $\sqrt J=J$, by $J\mapsto\mathcal{V}(J)$ and $Z\mapsto\mathcal{I}(Z)$. The ideals
$J\supseteq\mathcal{I}(X)$ correspond to the ideals $I=J/\mathcal{I}(X)$ of $k[X]$ ({prf:ref}`prop-prime-ideal-quotients`(4)), and we have
$\sqrt I=\sqrt J/\mathcal{I}(X)$, $\mathcal{V}_X(I)=\mathcal{V}(J)$, and $\mathcal{I}_X(Z)=\mathcal{I}(Z)/\mathcal{I}(X)$. This gives the bijections,
and $\mathcal{I}_X(\mathcal{V}_X(I))=\sqrt I$ follows from {prf:ref}`thm-nullstellensatz`(2). If a closed set $\mathcal{V}_X(I)$ contains $S$, then
$I\subseteq\mathcal{I}_X(S)$, and hence $\mathcal{V}_X(\mathcal{I}_X(S))\subseteq\mathcal{V}_X(I)$. So $\mathcal{V}_X(\mathcal{I}_X(S))$ is the smallest
closed set that contains $S$.

(3) The correspondence of ideals takes prime ideals to prime ideals and maximal ideals to maximal ideals, in both directions
({prf:ref}`prop-prime-ideal-quotients`(4)). So the first statement follows from {prf:ref}`cor-nullstellensatz-correspondence`; a closed set
is irreducible in the sense of {prf:ref}`def-algebraic-set` if and only if it is an irreducible space, by
{prf:ref}`prop-irreducible-criteria`. Clearly $\mathcal{I}_X(\{x\})=\mathfrak{m}_x$, and $f\mapsto f(x)$ is a surjective homomorphism $k[X]\to k$
with the kernel $\mathfrak{m}_x$. The set $X$ corresponds to the zero ideal, which is prime if and only if $k[X]$ is an integral domain.

(4) A descending sequence of closed subsets $Z_i$ of $X$ gives an ascending sequence of ideals $\mathcal{I}_X(Z_i)$. It is stationary, because
$k[X]$ is Noetherian by {prf:ref}`thm-hilbert-basis`. Since $Z_i=\mathcal{V}_X(\mathcal{I}_X(Z_i))$, the sequence of the $Z_i$ is stationary, too. By
{prf:ref}`thm-noetherian-decomposition`(3) $X$ has only finitely many irreducible components. They are the maximal irreducible closed subsets
({prf:ref}`thm-irreducible-components`(2)), so they correspond to the minimal prime ideals.

(5) The first statement is clear. An open subset of $X$ has the form $X\setminus\mathcal{V}_X(E)=\bigcup_{f\in E}D(f)$ with $E\subseteq k[X]$. Finally
$D(f)\subseteq\bigcup_iD(g_i)$ means that $f$ vanishes on $\mathcal{V}_X(I)$ for $I=(g_1,\dots,g_r)$. By (2) this holds if and only if $f\in\sqrt I$.
:::

(sec-spaces-with-functions)=
## Spaces with functions

An affine variety can be described by many different systems of equations. The following notion makes it possible to speak of a variety without a
choice of equations, and it is used in the same way for projective varieties and for abstract varieties.

:::{prf:definition} Space with functions
:label: def-space-with-functions

A *space with functions* over $k$ is a topological space $X$ together with an algebra $\mathcal{O}_X(U)$ of functions $U\to k$ for every open set
$U\subseteq X$, with the pointwise operations and containing the constant functions, such that the following conditions hold for all open sets
$U\subseteq X$.

- (i) If $f\in\mathcal{O}_X(U)$ and $V\subseteq U$ is open, then $f|_V\in\mathcal{O}_X(V)$.
- (ii) If $f\colon U\to k$ is a function and every point of $U$ has an open neighbourhood $V\subseteq U$ with $f|_V\in\mathcal{O}_X(V)$, then
  $f\in\mathcal{O}_X(U)$.
- (iii) If $f\in\mathcal{O}_X(U)$, then the set $D(f)=\{x\in U:f(x)\neq0\}$ is open, and $1/f\in\mathcal{O}_X(D(f))$.

The elements of $\mathcal{O}_X(U)$ are called the *regular functions* on $U$. By (i) and (ii) they form a sheaf on $X$.

A *morphism* $\varphi\colon X\to Y$ of spaces with functions is a continuous map such that $g\circ\varphi\in\mathcal{O}_X(\varphi^{-1}(V))$ for all
open sets $V\subseteq Y$ and all $g\in\mathcal{O}_Y(V)$. We write $\varphi^*(g)=g\circ\varphi$. An *isomorphism* is a bijective morphism whose
inverse map is a morphism.

Let $Z$ be a subset of a space with functions $X$, with the subspace topology. The *induced* functions on $Z$ are defined as follows. For an open
subset $W$ of $Z$ let $\mathcal{O}_Z(W)$ be the set of the functions $f\colon W\to k$ such that every $z\in W$ has an open neighbourhood $V$ in $X$
with a function $g\in\mathcal{O}_X(V)$ that agrees with $f$ on $V\cap W$.
:::

For example, for $k=\mathbb{C}$ the open subsets of $\mathbb{C}^n$ with the usual topology and the holomorphic functions form a space with functions.
Composites of morphisms are morphisms, and $\varphi^*\colon\mathcal{O}_Y(V)\to\mathcal{O}_X(\varphi^{-1}(V))$ is a homomorphism of algebras with
$(\varphi\psi)^*=\psi^*\varphi^*$.

:::{prf:proposition} Induced functions and local properties of morphisms
:label: prop-induced-functions

Let $X$ and $Y$ be spaces with functions and $Z\subseteq X$.

1. With the induced functions $Z$ is a space with functions. If $Z$ is open in $X$, then $\mathcal{O}_Z(W)=\mathcal{O}_X(W)$ for all open sets
   $W\subseteq Z$. If $Z'\subseteq Z$, then $X$ and $Z$ induce the same functions on $Z'$.
1. The inclusion $Z\to X$ is a morphism. A map $\varphi\colon Y\to Z$ is a morphism if and only if it is a morphism as a map to $X$.
1. Let $\varphi\colon Y\to X$ be a map and let $(U_i)_{i\in I}$ be a family of open subsets of $Y$ with union $Y$. If all restrictions
   $\varphi|_{U_i}\colon U_i\to X$ are morphisms, then $\varphi$ is a morphism.
1. Let $\varphi\colon Y\to X$ be a map and let $(V_i)_{i\in I}$ be a family of open subsets of $X$ with union $X$. If the sets $\varphi^{-1}(V_i)$ are
   open and all maps $\varphi^{-1}(V_i)\to V_i$ given by $\varphi$ are isomorphisms, then $\varphi$ is an isomorphism.

:::

:::{prf:proof}
(1) Let $W$ be open in $Z$. If $f$ and $f'$ agree near $z$ with $g$ on $V\cap W$ and with $g'$ on $V'\cap W$, then $f+f'$ and $ff'$ agree with $g+g'$
and $gg'$ on $V\cap V'\cap W$. So $\mathcal{O}_Z(W)$ is an algebra. The conditions (i) and (ii) hold, since the definition is local. If
$f\in\mathcal{O}_Z(W)$ agrees with $g\in\mathcal{O}_X(V)$ on $V\cap W$, then $D(f)\cap V=D(g)\cap W$ is open in $Z$, and on this set $1/f$ agrees with
$1/g\in\mathcal{O}_X(D(g))$. This gives (iii).

Let $Z$ be open in $X$ and $W\subseteq Z$ open. Clearly $\mathcal{O}_X(W)\subseteq\mathcal{O}_Z(W)$. If $f\in\mathcal{O}_Z(W)$, then every $z\in W$ has
an open neighbourhood $V\cap W$ in $X$ on which $f$ is a restriction of an element of $\mathcal{O}_X(V)$, so $f\in\mathcal{O}_X(W)$ by (i) and (ii).
Finally let $Z'\subseteq Z$. A function on an open subset of $Z'$ that is locally a restriction of regular functions on open subsets of $Z$ is
locally a restriction of regular functions on open subsets of $X$, by the definition of the functions on $Z$. Conversely, restrictions of regular
functions from $X$ to $Z'$ are restrictions of their restrictions to $Z$.

(2) If $V\subseteq X$ is open and $g\in\mathcal{O}_X(V)$, then $g|_{V\cap Z}\in\mathcal{O}_Z(V\cap Z)$. So the inclusion is a morphism, and if
$\varphi\colon Y\to Z$ is a morphism, then so is its composite with the inclusion. Conversely let $\varphi$ be a morphism as a map to $X$. Then
$\varphi\colon Y\to Z$ is continuous. Let $f\in\mathcal{O}_Z(W)$ and $y\in\varphi^{-1}(W)$, and let $f$ agree with $g\in\mathcal{O}_X(V)$ on $V\cap W$,
where $\varphi(y)\in V$. On the open neighbourhood $\varphi^{-1}(V\cap W)$ of $y$ the function $f\circ\varphi$ agrees with the regular function
$g\circ\varphi\in\mathcal{O}_Y(\varphi^{-1}(V))$. By (i) and (ii) $f\circ\varphi\in\mathcal{O}_Y(\varphi^{-1}(W))$.

(3) The map $\varphi$ is continuous, because its restrictions to the sets of an open cover are. If $V\subseteq X$ is open and
$g\in\mathcal{O}_X(V)$, then the restrictions of $g\circ\varphi$ to the open sets $\varphi^{-1}(V)\cap U_i$ are regular, and so is $g\circ\varphi$ by (ii).

(4) The map $\varphi$ is bijective, and it is a morphism by (3) and (2). The restrictions of $\varphi^{-1}$ to the sets $V_i$ are morphisms
$V_i\to\varphi^{-1}(V_i)\to Y$. So $\varphi^{-1}$ is a morphism by (3).
:::

(sec-regular-functions-and-morphisms)=
## Regular functions and morphisms

:::{prf:definition} Regular functions and affine varieties
:label: def-affine-variety

Let $X$ be a closed subset of $\mathbb{A}^n$. A function $f\colon U\to k$ on an open subset $U$ of $X$ is *regular* if every $x\in U$ has an open
neighbourhood $V\subseteq U$ for which there are $g,h\in k[X]$ with
$$
h(y)\neq0\quad\text{and}\quad f(y)=\frac{g(y)}{h(y)}\qquad\text{for all }y\in V.
$$
Let $\mathcal{O}_X(U)$ be the set of the regular functions on $U$. With them $X$ is a space with functions, and they are the functions that are
induced on $X$ by $\mathbb{A}^n$.

An *affine variety* over $k$ is a space with functions that is isomorphic to a closed subset of $\mathbb{A}^n$ for some $n\geq0$. An open subset
$U$ of a space with functions is *affine* if $U$ is an affine variety with the induced functions.
:::

The conditions of {prf:ref}`def-space-with-functions` are easily checked: sums and products of two quotients $g/h$ and $g'/h'$ are quotients
where $hh'$ has no zeros; (i) and (ii) hold since the definition is local; and if $f=g/h$ on $V$, then $D(f)\cap V=D(g)\cap V$ is open, and
$1/f=h/g$ there. Let $f=g/h$ on $V=V'\cap X$ with $V'$ open in $\mathbb{A}^n$, and let $g$ and $h$ be the classes of the polynomials $p$ and $q$. Then
$f$ is on $V$ the restriction of the regular function $p/q$ on the open subset $V'\cap D(q)$ of $\mathbb{A}^n$, so it is an induced function, and
conversely induced functions are regular.

:::{prf:theorem} Regular functions on principal open subsets
:label: thm-regular-functions-on-principal-open-subsets

Let $X$ be a closed subset of $\mathbb{A}^n$ and $f\in k[X]$. The map that takes $g/f^m$ with $g\in k[X]$ and $m\geq0$ to the function
$x\mapsto g(x)/f(x)^m$ on $D(f)$ is an isomorphism of algebras
$$
k[X]_f\cong\mathcal{O}_X(D(f)).
$$
In particular $\mathcal{O}_X(X)=k[X]$: the regular functions on $X$ are the functions that are given by polynomials.
:::

:::{prf:proof}
The restriction $k[X]\to\mathcal{O}_X(D(f))$ takes $f$ to an invertible element, so it extends to a homomorphism on $k[X]_f$ with the stated values
({prf:ref}`thm-localisation-universal-property`(3)). If the image of $g/f^m$ is $0$, then $g$ vanishes on $D(f)$, so $fg=0$ in $k[X]$, and
$g/f^m=0$ in $k[X]_f$.

Let $u\in\mathcal{O}_X(D(f))$. We show first that every $x\in D(f)$ has a neighbourhood $D(h)\subseteq D(f)$ with $h\in k[X]$ for which there is
$g\in k[X]$ with
$$
h(y)u(y)=g(y)\qquad\text{for all }y\in D(f).
$$
There are an open neighbourhood $V\subseteq D(f)$ of $x$ and $g_0,h_0\in k[X]$ such that $h_0$ has no zeros on $V$ and $u=g_0/h_0$ on $V$. By
{prf:ref}`prop-closed-subsets-and-ideals`(5) there is $e\in k[X]$ with $x\in D(e)\subseteq V$. Put $g=eg_0$ and $h=eh_0$. Then $D(h)=D(e)$. For
$y\in D(e)$ we have $h(y)u(y)=e(y)h_0(y)u(y)=g(y)$, and for $y\in D(f)\setminus D(e)$ both sides are $0$.

Since $X$ is Noetherian, its subset $D(f)$ is compact ({prf:ref}`thm-noetherian-criteria`). So there are $h_1,\dots,h_r$ and $g_1,\dots,g_r$ as
above with $D(f)=D(h_1)\cup\dots\cup D(h_r)$. By {prf:ref}`prop-closed-subsets-and-ideals`(5) there are $m\geq1$ and $a_1,\dots,a_r\in k[X]$ with
$f^m=\sum_ia_ih_i$. On $D(f)$ we get
$$
f^mu=\sum_{i=1}^ra_ih_iu=\sum_{i=1}^ra_ig_i.
$$
So $u$ is the image of $g/f^m$ for $g=\sum_ia_ig_i$. For $f=1$ we have $D(f)=X$ and $k[X]_f=k[X]$.
:::

For irreducible $X$ a regular function on an open subset $U$ need not be of the form $g/h$ with a single pair $g,h$ for all points of $U$. The
theorem says that this is the case if $U$ is a principal open subset.

:::{prf:theorem} Morphisms to affine varieties
:label: thm-morphisms-to-affine-varieties

Let $X$ be a space with functions, let $Y$ be a closed subset of $\mathbb{A}^n$, and let $t_i\in k[Y]$ be the class of $T_i$ for $i=1,\dots,n$, that is,
the $i$-th coordinate function.

1. A map $\varphi=(\varphi_1,\dots,\varphi_n)\colon X\to Y$ is a morphism if and only if the functions $\varphi_1,\dots,\varphi_n$ are regular
   on $X$.
1. The map $\varphi\mapsto\varphi^*$ is a bijection from the set of the morphisms $X\to Y$ to the set of the homomorphisms of algebras
   $k[Y]\to\mathcal{O}_X(X)$. The homomorphism $\alpha$ is $\varphi^*$ for the morphism with $\varphi(x)=(\alpha(t_1)(x),\dots,\alpha(t_n)(x))$.
1. If $X$ is a closed subset of $\mathbb{A}^m$, then the morphisms $X\to Y$ are the maps $x\mapsto(p_1(x),\dots,p_n(x))$ with polynomials
   $p_1,\dots,p_n\in k[T_1,\dots,T_m]$ for which all these points are in $Y$.

:::

:::{prf:proof}
(1) If $\varphi$ is a morphism, then $\varphi_i=t_i\circ\varphi$ is regular. Conversely let $\varphi_1,\dots,\varphi_n$ be regular on $X$. If
$g\in k[Y]$ is the class of the polynomial $p$, then $g\circ\varphi=p(\varphi_1,\dots,\varphi_n)$ is regular, because $\mathcal{O}_X(X)$ is an
algebra. So $\varphi^{-1}(D(g))=D(g\circ\varphi)$ is open by condition (iii) of {prf:ref}`def-space-with-functions`. The sets $D(g)$ form a base
of the topology of $Y$ ({prf:ref}`prop-closed-subsets-and-ideals`(5)), hence $\varphi$ is continuous. Let $u\in\mathcal{O}_Y(V)$ and
$x\in\varphi^{-1}(V)$. Then $u=g/h$ on an open neighbourhood $V'\subseteq V$ of $\varphi(x)$, with $g,h\in k[Y]$ and $h$ without zeros on $V'$. So
$h\circ\varphi$ is a regular function without zeros on $\varphi^{-1}(V')$, and there $u\circ\varphi$ is the product of $g\circ\varphi$ and
$1/(h\circ\varphi)$, which is regular by (iii). Hence $u\circ\varphi$ is regular on $\varphi^{-1}(V)$.

(2) The map $\varphi^*\colon k[Y]\to\mathcal{O}_X(X)$ is a homomorphism of algebras, and $\varphi$ is determined by the functions
$\varphi^*(t_i)=\varphi_i$. Let $\alpha\colon k[Y]\to\mathcal{O}_X(X)$ be a homomorphism of algebras, and let
$\varphi(x)=(\alpha(t_1)(x),\dots,\alpha(t_n)(x))\in k^n$ for $x\in X$. For $p\in\mathcal{I}(Y)$ we have $p(t_1,\dots,t_n)=0$ in $k[Y]$, so
$$
p(\varphi(x))=p(\alpha(t_1),\dots,\alpha(t_n))(x)=\alpha(p(t_1,\dots,t_n))(x)=0.
$$
Hence $\varphi(x)\in\mathcal{V}(\mathcal{I}(Y))=Y$ by {prf:ref}`cor-nullstellensatz-correspondence`. By (1) $\varphi$ is a morphism $X\to Y$. The
homomorphisms $\varphi^*$ and $\alpha$ agree on the elements $t_i$, which generate the algebra $k[Y]$. So $\varphi^*=\alpha$.

(3) By (1) and {prf:ref}`thm-regular-functions-on-principal-open-subsets` a map $X\to Y$ is a morphism if and only if its components are in
$\mathcal{O}_X(X)=k[X]$, that is, if they are given by polynomials.
:::

For an affine variety $X$ we write $k[X]=\mathcal{O}_X(X)$ and call this algebra the *coordinate ring* of $X$. By
{prf:ref}`thm-regular-functions-on-principal-open-subsets` this agrees with {prf:ref}`def-coordinate-ring` for closed subsets of
$\mathbb{A}^n$. The sets $\mathcal{V}_X(E)$, $D_X(f)$, $\mathcal{I}_X(S)$ and the ideals $\mathfrak{m}_x$ are defined by the same formulas. An isomorphism
from $X$ to a closed subset of $\mathbb{A}^n$ preserves them, so {prf:ref}`prop-closed-subsets-and-ideals` and
{prf:ref}`thm-regular-functions-on-principal-open-subsets` and {prf:ref}`thm-morphisms-to-affine-varieties`(2) hold for all affine varieties.

:::{prf:theorem} Affine varieties and reduced algebras
:label: thm-affine-varieties-and-reduced-algebras

1. The functor $X\mapsto k[X]$, $\varphi\mapsto\varphi^*$ is an equivalence from the category of the affine varieties over $k$ to the opposite of
   the category of the finitely generated reduced $k$-algebras. Under it the irreducible affine varieties correspond to the finitely generated
   algebras that are integral domains.
1. A morphism $\varphi\colon X\to Y$ of affine varieties is an isomorphism if and only if $\varphi^*\colon k[Y]\to k[X]$ is an isomorphism of
   algebras. Two affine varieties $X$ and $Y$ are isomorphic if and only if the algebras $k[X]$ and $k[Y]$ are.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-closed-subsets-and-ideals`(1) the algebras $k[X]$ are finitely generated and reduced. For affine varieties $X$ and $Y$ the
map $\varphi\mapsto\varphi^*$ from the morphisms $X\to Y$ to the homomorphisms $k[Y]\to k[X]$ is bijective, by
{prf:ref}`thm-morphisms-to-affine-varieties`(2). Let $A$ be a reduced algebra that is generated by $a_1,\dots,a_n$. Then
$A\cong k[T_1,\dots,T_n]/I$ for the kernel $I$ of the homomorphism with $T_i\mapsto a_i$, and $\sqrt I=I$ since $A$ is reduced. For
$X=\mathcal{V}(I)$ we have $\mathcal{I}(X)=I$ by {prf:ref}`thm-nullstellensatz`(2), so $k[X]\cong A$. Hence the functor is fully faithful and
essentially surjective, and it is an equivalence by {prf:ref}`thm-equivalence-criterion`. The last statement is
{prf:ref}`prop-closed-subsets-and-ideals`(3).

(2) follows from (1), since a fully faithful functor preserves and reflects isomorphisms and isomorphic objects.
:::

:::{prf:proposition} Affine subvarieties
:label: prop-subvarieties-of-affine-varieties

Let $X$ be an affine variety.

1. Every closed subset $Z$ of $X$, with the induced functions, is an affine variety. The restriction $k[X]\to k[Z]$ is surjective, and its kernel is
   $\mathcal{I}_X(Z)$.
1. For $f\in k[X]$ the open subset $D(f)$ is affine, and $k[D(f)]=k[X]_f$. If $X$ is a closed subset of $\mathbb{A}^n$, then
   $x\mapsto(x,1/f(x))$ is an isomorphism from $D(f)$ to the closed subset $\{(x,t)\in X\times k:f(x)t=1\}$ of $\mathbb{A}^{n+1}$.
1. The affine open subsets of $X$ form a base of the topology of $X$.

:::

:::{prf:proof}
We may assume that $X$ is a closed subset of $\mathbb{A}^n$.

(1) The set $Z$ is closed in $\mathbb{A}^n$. By {prf:ref}`prop-induced-functions`(1) the functions that $X$ induces on $Z$ are those that
$\mathbb{A}^n$ induces, that is, the regular functions on the closed subset $Z$ of $\mathbb{A}^n$. The elements of $k[X]$ and of $k[Z]$ are the
functions that are given by polynomials, so the restriction is surjective.

(2) Let $f$ be the class of the polynomial $p$. The set $Y=\{(x,t)\in X\times k:f(x)t=1\}$ is closed, since it is defined by the equations of $X$ and
$p(T_1,\dots,T_n)T_{n+1}=1$. The components of the map $\varphi\colon D(f)\to Y$, $\varphi(x)=(x,1/f(x))$, are regular on $D(f)$, so $\varphi$ is a
morphism by {prf:ref}`thm-morphisms-to-affine-varieties`(1). The map $Y\to\mathbb{A}^n$, $(x,t)\mapsto x$, is a morphism with values in $D(f)$,
hence a morphism $Y\to D(f)$ by {prf:ref}`prop-induced-functions`(2). It is the inverse map of $\varphi$. So $D(f)$ is affine, and
$k[D(f)]=\mathcal{O}_X(D(f))=k[X]_f$ by {prf:ref}`thm-regular-functions-on-principal-open-subsets`.

(3) follows from (2) and {prf:ref}`prop-closed-subsets-and-ideals`(5).
:::

:::{prf:proposition} Dominant morphisms and closed embeddings
:label: prop-dominant-morphisms-and-closed-embeddings

Let $\varphi\colon X\to Y$ be a morphism of affine varieties.

1. We have $(\varphi^*)^{-1}(\mathfrak{m}_x)=\mathfrak{m}_{\varphi(x)}$ for $x\in X$, and $\varphi^{-1}(\mathcal{V}_Y(E))=\mathcal{V}_X(\varphi^*(E))$ for
   $E\subseteq k[Y]$. The closure of $\varphi(X)$ in $Y$ is $\mathcal{V}_Y(\ker\varphi^*)$.
1. The image $\varphi(X)$ is dense in $Y$ if and only if $\varphi^*$ is injective. In this case $\varphi$ is called *dominant*.
1. The homomorphism $\varphi^*$ is surjective if and only if $\varphi$ is a *closed embedding*, that is, if $\varphi(X)$ is closed in $Y$ and
   $\varphi$ is an isomorphism from $X$ to $\varphi(X)$ with the functions that are induced by $Y$.

:::

:::{prf:proof}
(1) The first two statements hold because $\varphi^*(g)(x)=g(\varphi(x))$. A function $g\in k[Y]$ vanishes on $\varphi(X)$ if and only if
$\varphi^*(g)=0$. So $\mathcal{I}_Y(\varphi(X))=\ker\varphi^*$, and {prf:ref}`prop-closed-subsets-and-ideals`(2) gives the closure.

(2) Since $k[X]$ is reduced, $\ker\varphi^*$ is equal to its radical. So $\mathcal{V}_Y(\ker\varphi^*)=Y=\mathcal{V}_Y(0)$ if and only if
$\ker\varphi^*=0$, by {prf:ref}`prop-closed-subsets-and-ideals`(2).

(3) Let $\varphi$ be a closed embedding and $Z=\varphi(X)$. Then $\varphi^*$ is the composite of the restriction $k[Y]\to k[Z]$, which is surjective by
{prf:ref}`prop-subvarieties-of-affine-varieties`(1), and an isomorphism $k[Z]\to k[X]$. Conversely let $\varphi^*$ be surjective, and let
$Z=\mathcal{V}_Y(\ker\varphi^*)$. Then $\varphi$ is a morphism $\psi\colon X\to Z$ by {prf:ref}`prop-induced-functions`(2). The kernel of the
restriction $k[Y]\to k[Z]$ is $\mathcal{I}_Y(Z)=\ker\varphi^*$. So $\psi^*\colon k[Z]\to k[X]$ is bijective, and $\psi$ is an isomorphism by
{prf:ref}`thm-affine-varieties-and-reduced-algebras`(2).
:::

(sec-local-rings-and-function-fields)=
## Local rings and function fields

:::{prf:definition} Local rings and function fields
:label: def-local-ring-at-a-point

Let $X$ be a space with functions and $x\in X$. The *local ring* $\mathcal{O}_{X,x}$ of $X$ at $x$ is the stalk at $x$ of the sheaf of the regular
functions. Its elements are the classes of pairs $(U,f)$ of an open neighbourhood $U$ of $x$ and a function $f\in\mathcal{O}_X(U)$, where $(U,f)$ and
$(V,g)$ are in the same class if $f$ and $g$ agree on an open neighbourhood of $x$ in $U\cap V$. The class of $(U,f)$ is the *germ* of $f$ at $x$.

Let $X$ be irreducible. The *function field* $k(X)$ is the set of the classes of pairs $(U,f)$ of a nonempty open subset $U$ of $X$ and a function
$f\in\mathcal{O}_X(U)$, where $(U,f)$ and $(V,g)$ are in the same class if $f$ and $g$ agree on $U\cap V$. Its elements are called *rational
functions* on $X$.
:::

The ring $\mathcal{O}_{X,x}$ is local with residue field $k$: the germs $f$ with $f(x)=0$ form an ideal, which is the kernel of the surjective
homomorphism $f\mapsto f(x)$ to $k$, and the other germs are invertible by condition (iii) of {prf:ref}`def-space-with-functions`.

Let $X$ be irreducible, $f\in\mathcal{O}_X(U)$, and $g\in\mathcal{O}_X(V)$. The set of the points of $U\cap V$ where $f$ and $g$ have different values is
open by condition (iii). If $f$ and $g$ agree on some nonempty open subset of $U\cap V$, then this set is empty, because two nonempty open subsets of $X$
have a common point, and so $f$ and $g$ agree on $U\cap V$. Hence the relation in the definition of $k(X)$ is an equivalence relation, and it is
compatible with sums and products. If the class of $(U,f)$ is not $0$, then $D(f)$ is not empty, and the class of $(D(f),1/f)$ is its inverse. So $k(X)$
is a field, and the maps $\mathcal{O}_X(U)\to k(X)$ and $\mathcal{O}_{X,x}\to k(X)$ that take functions and germs to their classes are injective
homomorphisms of algebras, for every nonempty open subset $U$ and every $x\in X$. If $U$ is a nonempty open subset of $X$, then $k(U)=k(X)$.

:::{prf:proposition} Local rings and function fields of affine varieties
:label: prop-local-rings-of-affine-varieties

Let $X$ be an affine variety.

1. For $x\in X$ there is an isomorphism of algebras $k[X]_{\mathfrak{m}_x}\cong\mathcal{O}_{X,x}$ that takes $g/h$ with $h(x)\neq0$ to the germ of the
   function $g/h$ on $D(h)$.
1. Let $X$ be irreducible. There is an isomorphism from the field of fractions of the integral domain $k[X]$ to $k(X)$ that takes $g/h$ with $h\neq0$
   to the class of the function $g/h$ on $D(h)$. If the rings $k[X]_{\mathfrak{m}_x}$ and $\mathcal{O}_X(U)$ are regarded as subrings of $k(X)$, then
   $$
   \mathcal{O}_X(U)=\bigcap_{x\in U}\mathcal{O}_{X,x}=\bigcap_{x\in U}k[X]_{\mathfrak{m}_x}
   $$
   for every nonempty open subset $U$ of $X$.
1. If $\varphi\colon X\to Y$ is a dominant morphism of irreducible affine varieties, then $\varphi^*$ extends to a homomorphism of fields
   $k(Y)\to k(X)$.

:::

:::{prf:proof}
We may assume that $X$ is a closed subset of $\mathbb{A}^n$.

(1) An element $h\in k[X]\setminus\mathfrak{m}_x$ has no zeros on the neighbourhood $D(h)$ of $x$, so its germ is invertible, and there is a homomorphism
$k[X]_{\mathfrak{m}_x}\to\mathcal{O}_{X,x}$ with the stated values. It is surjective by the definition of regular functions. If the germ of $g/h$ is $0$,
then $g$ vanishes on a neighbourhood $D(e)$ of $x$. So $eg=0$ in $k[X]$ with $e\notin\mathfrak{m}_x$, and $g/h=0$ in $k[X]_{\mathfrak{m}_x}$.

(2) If $h\neq0$ in $k[X]$, then $D(h)$ is not empty, and the class of $h$ in $k(X)$ is invertible. So there is a homomorphism of fields with the stated
values. It is surjective by the definition of regular functions. The first equation holds for every irreducible space with functions $X$: a function
$f\in\mathcal{O}_X(U)$ has a germ at every point $x\in U$. Conversely let $r\in k(X)$ be in $\mathcal{O}_{X,x}$ for all $x\in U$. For $x\in U$ let $r$ be the
class of $(V_x,f_x)$ with $x\in V_x\subseteq U$. The functions $f_x$ and $f_y$ agree on $V_x\cap V_y$, so together they give a function $f$ on $U$. It is
regular by condition (ii) of {prf:ref}`def-space-with-functions`, and its class is $r$. The second equation follows from (1).

(3) By {prf:ref}`prop-dominant-morphisms-and-closed-embeddings`(2) $\varphi^*\colon k[Y]\to k[X]$ is an injective homomorphism of integral domains.
:::

(sec-products-of-affine-varieties)=
## Products

:::{prf:theorem} Products of affine varieties
:label: thm-products-of-affine-varieties

Let $X\subseteq\mathbb{A}^m$ and $Y\subseteq\mathbb{A}^n$ be closed subsets.

1. The set $X\times Y$ is closed in $\mathbb{A}^{m+n}$, and the projections $p\colon X\times Y\to X$ and $q\colon X\times Y\to Y$ are morphisms. If $W$ is
   a space with functions and $\varphi\colon W\to X$ and $\psi\colon W\to Y$ are morphisms, then $w\mapsto(\varphi(w),\psi(w))$ is a morphism
   $W\to X\times Y$. So $X\times Y$ is the product of $X$ and $Y$ in the category of spaces with functions over $k$.
1. There is an isomorphism of algebras $k[X]\otimes_kk[Y]\cong k[X\times Y]$ that takes $f\otimes g$ to the function $(x,y)\mapsto f(x)g(y)$.
1. The projections $p$ and $q$ are open maps. If $X$ and $Y$ are irreducible, then so is $X\times Y$.
1. Let $A$ and $B$ be finitely generated $k$-algebras. If $A$ and $B$ are reduced, then so is $A\otimes_kB$. If $A$ and $B$ are integral domains, then
   so is $A\otimes_kB$.

:::

:::{prf:proof}
(1) The set $X\times Y$ is defined by the equations of $X$ in the variables $T_1,\dots,T_m$ and the equations of $Y$ in $T_{m+1},\dots,T_{m+n}$. The
projections and the map $w\mapsto(\varphi(w),\psi(w))$ have regular components, so they are morphisms by
{prf:ref}`thm-morphisms-to-affine-varieties`(1).

(2) By {prf:ref}`thm-tensor-product-of-algebras-universal-property`(2), applied to $p^*$ and $q^*$, there is a homomorphism with the stated values.
It is surjective, because its image contains the $m+n$ coordinate functions of $X\times Y$. An element $u\neq0$ of $k[X]\otimes_kk[Y]$ can be written
as $u=\sum_{i=1}^rf_i\otimes g_i$ with $r\geq1$, linearly independent $g_1,\dots,g_r\in k[Y]$, and $f_1\neq0$. If its image were $0$, then for every
$x\in X$ we would have $\sum_if_i(x)g_i=0$ in $k[Y]$, so $f_i(x)=0$ for all $i$. Then $f_1=0$, a contradiction.

(3) Let $W\subseteq X\times Y$ be open. For $y\in Y$ the map $s_y\colon X\to X\times Y$, $s_y(x)=(x,y)$, is a morphism by (1), and
$p(W)=\bigcup_{y\in Y}s_y^{-1}(W)$. So $p(W)$ is open, and in the same way $q$ is open. The fibre $q^{-1}(\{y\})=X\times\{y\}$ is homeomorphic to $X$
by $s_y$ and $p$. If $X$ and $Y$ are irreducible, then so is $X\times Y$, by {prf:ref}`prop-irreducible-images`(3) for the map $q$.

(4) By {prf:ref}`thm-affine-varieties-and-reduced-algebras`(1) there are closed subsets $X$ and $Y$ of affine spaces with $A\cong k[X]$ and
$B\cong k[Y]$. By (2) $A\otimes_kB\cong k[X\times Y]$, which is reduced. If $A$ and $B$ are integral domains, then $X$ and $Y$ are irreducible, and
so is $X\times Y$ by (3). Hence $k[X\times Y]$ is an integral domain.
:::

By (1) any two affine varieties $X$ and $Y$ have a product $X\times Y$, which is unique up to a unique isomorphism. Its set of points is the product of
the sets of points. Its topology is finer than the product topology, in general strictly ({prf:ref}`ex-affine-varieties`(5)). In the
second statement of (4) the field must be algebraically closed: $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\times\mathbb{C}$ is not an integral domain
({prf:ref}`ex-tensor-products-of-fields`(1)).

(sec-finite-morphisms-of-affine-varieties)=
## Finite morphisms

:::{prf:definition} Finite morphism
:label: def-finite-morphism-of-affine-varieties

A morphism $\varphi\colon X\to Y$ of affine varieties is *finite* if $k[X]$ is a finitely generated module over $k[Y]$, where $g\in k[Y]$ acts on
$k[X]$ as multiplication by $\varphi^*(g)$.
:::

Since $k[X]$ is a finitely generated algebra, this holds if and only if $k[X]$ is integral over its subring $\varphi^*(k[Y])$
({prf:ref}`cor-integral-closure-is-a-ring`(1)).

:::{prf:proposition} Properties of finite morphisms
:label: prop-finite-morphisms-of-affine-varieties

Let $\varphi\colon X\to Y$ be a finite morphism of affine varieties.

1. The map $\varphi$ is closed, and $\varphi(X)=\mathcal{V}_Y(\ker\varphi^*)$. So $\varphi$ is surjective if and only if $\varphi^*$ is injective.
1. If the $k[Y]$-module $k[X]$ is generated by $r$ elements, then $\varphi^{-1}(\{y\})$ has at most $r$ points for every $y\in Y$.
1. Closed embeddings and composites of finite morphisms are finite. In particular $\varphi|_Z\colon Z\to Y$ is finite for every closed subset $Z$ of
   $X$.
1. For every nonempty affine variety $X$ there are $d\geq0$ and a finite surjective morphism $X\to\mathbb{A}^d$.

:::

:::{prf:proof}
(3) If $\varphi^*$ is surjective, then $k[X]$ is generated by $1$ as a $k[Y]$-module. If $k[X]$ is generated by finitely many elements $b_i$ over
$k[Y]$, and $k[Y]$ by finitely many elements $c_j$ over $k[Y']$ for a finite morphism $\psi\colon Y\to Y'$, then the products
$b_i\varphi^*(c_j)$ generate $k[X]$ over $k[Y']$. The restriction $\varphi|_Z$ is the composite of $\varphi$ with the closed embedding $Z\to X$
({prf:ref}`prop-subvarieties-of-affine-varieties`(1)).

(1) By {prf:ref}`prop-dominant-morphisms-and-closed-embeddings`(1) $\varphi(X)\subseteq\mathcal{V}_Y(\ker\varphi^*)$. Let
$y\in\mathcal{V}_Y(\ker\varphi^*)$, so that $\ker\varphi^*\subseteq\mathfrak{m}_y$. The ring $B=k[X]$ is integral over its subring $A=\varphi^*(k[Y])$
({prf:ref}`cor-integral-closure-is-a-ring`(1)), and $\varphi^*(\mathfrak{m}_y)$ is a maximal ideal of $A\cong k[Y]/\ker\varphi^*$. By
{prf:ref}`thm-lying-over`, (3) and (1), there is a maximal ideal $\mathfrak{n}$ of $B$ with $\mathfrak{n}\cap A=\varphi^*(\mathfrak{m}_y)$. We have
$\mathfrak{n}=\mathfrak{m}_x$ for a point $x\in X$ ({prf:ref}`prop-closed-subsets-and-ideals`(3)). So
$\mathfrak{m}_{\varphi(x)}=(\varphi^*)^{-1}(\mathfrak{m}_x)=\mathfrak{m}_y$, and $\varphi(x)=y$. This proves the formula for $\varphi(X)$. If $Z\subseteq X$
is closed, then $\varphi|_Z$ is finite by (3), so $\varphi(Z)$ is closed, too. The last statement follows from
{prf:ref}`prop-dominant-morphisms-and-closed-embeddings`(2), since $\varphi(X)$ is closed.

(2) Let $b_1,\dots,b_r$ generate the $k[Y]$-module $k[X]$. The fibre $F=\varphi^{-1}(\{y\})$ is closed in $X$, and on $F$ every function $\varphi^*(g)$ is
constant with the value $g(y)$. So the restrictions of $b_1,\dots,b_r$ to $F$ generate the vector space $k[F]$ over $k$. If $x_1,\dots,x_s$ are
different points of $F$, then the maximal ideals $\mathfrak{m}_{x_j}$ of $k[F]$ are pairwise coprime, and the homomorphism $k[F]\to k^s$,
$f\mapsto(f(x_1),\dots,f(x_s))$, is surjective by {prf:ref}`thm-chinese-remainder`. Hence $s\leq\dim_kk[F]\leq r$.

(4) By {prf:ref}`thm-noether-normalisation` there are algebraically independent elements $y_1,\dots,y_d\in k[X]$ such that $k[X]$ is a finitely
generated module over $k[y_1,\dots,y_d]$. The morphism $\varphi=(y_1,\dots,y_d)\colon X\to\mathbb{A}^d$ has the injective homomorphism
$\varphi^*\colon k[T_1,\dots,T_d]\to k[X]$ with $T_i\mapsto y_i$. So it is finite, and it is surjective by (1).
:::

(sec-examples-of-affine-varieties)=
## Examples

:::{prf:example} Cuspidal cubic, hyperbola, and punctured plane
:label: ex-affine-varieties

1. Let $C=\{(x,y)\in\mathbb{A}^2:y^2=x^3\}$. The morphism $\varphi\colon\mathbb{A}^1\to C$, $\varphi(t)=(t^2,t^3)$, is bijective: its inverse map takes
   $(0,0)$ to $0$ and every other point $(x,y)$ to $y/x$. The image of $\varphi^*\colon k[C]\to k[T]$ is $k[T^2,T^3]$, and $k[T]$ is generated by $1$ and
   $T$ over this subring. So $\varphi$ is finite. It is a closed bijective continuous map, hence a homeomorphism. It is not an isomorphism, since the
   polynomials in $T^2$ and $T^3$ have no term of degree $1$, so $\varphi^*$ is not surjective.

   If $k$ has characteristic $p>0$, the morphism $\mathbb{A}^1\to\mathbb{A}^1$, $t\mapsto t^p$, has the same properties. It is surjective because $k$ is algebraically
   closed, and injective because $s^p=t^p$ implies $(s-t)^p=0$. It is finite, since $1,T,\dots,T^{p-1}$ generate $k[T]$ over $k[T^p]$, and its homomorphism
   $T\mapsto T^p$ is not surjective.
1. By {prf:ref}`prop-subvarieties-of-affine-varieties`(2) $t\mapsto(t,1/t)$ is an isomorphism from the open subset
   $\mathbb{A}^1\setminus\{0\}=D(T)$ of $\mathbb{A}^1$ to the hyperbola $H=\{(x,y)\in\mathbb{A}^2:xy=1\}$, and $k[H]\cong k[T,T^{-1}]$. So $H$ is not
   isomorphic to $\mathbb{A}^1$, because the invertible elements of $k[T]$ are constant. The morphism $H\to\mathbb{A}^1$, $(x,y)\mapsto x$, has fibres with
   at most one point, but its image $\mathbb{A}^1\setminus\{0\}$ is not closed. So it is not finite.
1. Let $n\geq2$ and $U=\mathbb{A}^n\setminus\{0\}$. The restriction $k[T_1,\dots,T_n]\to\mathcal{O}(U)$ is an isomorphism. Indeed, by
   {prf:ref}`prop-local-rings-of-affine-varieties`(2) both rings are subrings of $k(T_1,\dots,T_n)$, and an element of $\mathcal{O}(U)$ has the
   form $f/T_1^a=g/T_2^b$ with polynomials $f$ and $g$, because its restrictions to $D(T_1)$ and $D(T_2)$ are of this form. As $T_2^bf=T_1^ag$ and
   $k[T_1,\dots,T_n]$ is a unique factorisation domain, $T_1^a$ divides $f$. Hence the open set $U$ is not affine: otherwise the inclusion
   $U\to\mathbb{A}^n$ would be an isomorphism by {prf:ref}`thm-affine-varieties-and-reduced-algebras`(2), but it is not surjective.
1. The image of the morphism $\mathbb{A}^2\to\mathbb{A}^2$, $(x,y)\mapsto(x,xy)$, is $\{(a,b):a\neq0\}\cup\{(0,0)\}$. It is dense and different from
   $\mathbb{A}^2$, so it is not closed. It is not open, since its complement $\{(0,b):b\neq0\}$ is not closed.
1. The diagonal $\Delta=\{(x,y)\in\mathbb{A}^2:x=y\}$ is closed in $\mathbb{A}^2$. It is not closed for the product topology of
   $\mathbb{A}^1\times\mathbb{A}^1$, because two nonempty open subsets $U$ and $V$ of the irreducible space $\mathbb{A}^1$ have a common point, so that
   $U\times V$ meets $\Delta$.

:::

% history

The description of varieties by sheaves of functions on this page is that of Serre's paper on
coherent algebraic sheaves of 1955. There an algebraic variety is a set with a topology and a
sheaf of germs of functions with values in the field, which has a finite cover by open subsets
that are isomorphic to locally closed subsets of affine spaces, and which satisfies an axiom of
separation (no. 34, pp. 226–227 of {cite}`Serre1955`). A variety is called affine there if it is
isomorphic to a closed subvariety of an affine space, and the paper contains proofs that the
principal open subsets are affine and that every regular function on a closed subvariety of an
affine space is given by a polynomial (nos. 42 and 44, pp. 233–237 of {cite}`Serre1955`). The
second proof uses the cohomology of coherent sheaves; the proof of
{prf:ref}`thm-regular-functions-on-principal-open-subsets` is an elementary one, similar to that
in the book of Shafarevich (Chapter 1, Section 4.2, p. 47 of {cite}`Shafarevich2013One`). The
topology was already called the Zariski topology by Serre (no. 31, p. 224 of {cite}`Serre1955`).
The Nullstellensatz, on which all this rests, is on another page ({prf:ref}`thm-nullstellensatz`).

Spaces with functions are taken from the book of Görtz and Wedhorn (Sections 1.12 to 1.18, pp.
19–26 of {cite}`GortzWedhorn2020`); condition (iii) of {prf:ref}`def-space-with-functions` was
added on this page, in order to state {prf:ref}`thm-morphisms-to-affine-varieties` for all spaces
with functions. The books of Hartshorne (Sections I.1 and I.3, pp. 1–23 of
{cite}`Hartshorne1977`), Mumford (Chapter I, Sections 2 to 7 of {cite}`Mumford1999`), and Görtz
and Wedhorn (Definition 1.46, p. 23 of {cite}`GortzWedhorn2020`) define affine varieties to be
irreducible. The books of Shafarevich {cite:p}`Shafarevich2013One` and Borel (Chapter AG, Sections
5 and 6 of {cite}`Borel1991`) do not, and this page follows them.

The examples are among the examples and exercises of the books of Hartshorne (Exercises I.1.4,
I.3.2, and I.3.6 of {cite}`Hartshorne1977`) and Shafarevich (Chapter 1, Section 2, pp. 30–33 of
{cite}`Shafarevich2013One`). The proof on finite morphisms uses the lying over theorem as in the
book of Mumford (Chapter I, Section 7, Proposition 2 of {cite}`Mumford1999`), and the argument for
the kernel in {prf:ref}`thm-products-of-affine-varieties`(2) is that of Shafarevich (Chapter 1,
Example 1.10, p. 26 of {cite}`Shafarevich2013One`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Neither library was found to contain varieties as sets of points with their regular
functions, so many of the links are to the corresponding statements on prime spectra and schemes. In Mathlib the maps $\mathcal{V}$ and $\mathcal{I}$ and
the Nullstellensatz are in `Mathlib/RingTheory/Nullstellensatz.lean` (by Devon Tuma), the topology of the prime spectrum is in
`Mathlib/RingTheory/Spectrum/Prime/Topology.lean` (by Johan Commelin), the structure sheaf is in
`Mathlib/AlgebraicGeometry/StructureSheaf.lean` (by Johan Commelin, Kim Morrison, and Andrew Yang), and Noether normalisation is in
`Mathlib/RingTheory/NoetherNormalization.lean` (by Riccardo Brasca, Sihan Su, Wan Lin, and Xiaoyang Su).

In Tau Ceti the Zariski topology of $K^n$ is in `TauCeti/Topology/Algebra/MvPolynomial/Zariski/Basic.lean`, the closure in it and the
equations of $D(f)$ are in the files `ZariskiClosure.lean` and `BasicOpenIdeal.lean` of the directory
`TauCeti/RingTheory/MvPolynomial`, tensor products of reduced algebras and of integral domains over an algebraically closed field are in
`TauCeti/RingTheory/FiniteType/Tensor/Product.lean` and `TauCeti/RingTheory/TensorProduct/IsDomain.lean`, and the punctured plane is in
`TauCeti/AlgebraicGeometry/Cohomology/PuncturedPlane.lean`. The extension of functions from the complement of a point, as in
{prf:ref}`ex-affine-varieties`(3), is treated for modules in `TauCeti/AlgebraicGeometry/Modules/Tilde/Hartogs.lean`, the cuspidal cubic is in
`TauCeti/Examples/AlgebraicGeometry/Morphisms/UniversalHomeomorphism.lean`, and the Frobenius morphism of affine spaces is in
`TauCeti/AlgebraicGeometry/Frobenius/AffineSpace.lean`. These files are by the Tau Ceti contributors.
