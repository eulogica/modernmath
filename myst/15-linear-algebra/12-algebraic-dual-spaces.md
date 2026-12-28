(sec-algebraic-dual-spaces)=
# Algebraic dual spaces

The dual space of a vector space consists of the linear maps from the space to its field of scalars. It turns questions about vectors into
questions about linear equations: a subspace is described by the equations that hold on it, and a linear map has a transpose, which acts
on equations in the opposite direction. For example, the plane $x+2y+3z=0$ in $K^3$ corresponds to the line of the dual space that is
spanned by the linear form $x+2y+3z$. If the space has finite dimension, its dual has the same dimension, and nothing is lost in passing
to the dual. If the dimension is infinite, the dual space is strictly larger.

This page contains the dual module and the transpose of a linear map ({prf:ref}`def-dual-module` and
{prf:ref}`prop-transpose-of-linear-maps`); dual bases ({prf:ref}`prop-dual-basis`); the extension of linear functionals
({prf:ref}`prop-extension-of-linear-functionals`); annihilators and their rules ({prf:ref}`def-dual-annihilator` and
{prf:ref}`prop-dual-annihilator-rules`); the duals of subspaces and quotients ({prf:ref}`thm-duality-subspaces-quotients`); the
kernel and the image of a transpose ({prf:ref}`thm-kernel-image-transpose`); the correspondence between subspaces of finite codimension
and subspaces of finite dimension of the dual space ({prf:ref}`thm-finite-codimension-duality`); the dimension of the dual of an
infinite-dimensional space ({prf:ref}`thm-erdos-kaplansky`), with its consequences ({prf:ref}`cor-infinite-dimensional-dual`); and
perfect pairings ({prf:ref}`def-perfect-pairing` and {prf:ref}`prop-perfect-pairings`).

**Conventions.** On this page $R$ is a commutative ring with unit element, $M$ and $N$ are modules over $R$, and $K$ is a field. A
basis of a module is a family of elements, as on the page Determinants ([](#sec-determinants)). The dual spaces of this page are
algebraic: no topology is used, and all linear maps to the field are admitted. The space of the continuous linear functionals on a normed
space is treated on the page Dual spaces and adjoint operators ([](#sec-duality)).

(sec-dual-module-transpose)=
## The dual module and the transpose

:::{prf:definition} Dual module, transpose, and evaluation
:label: def-dual-module

A *linear form* on $M$, also called a *linear functional*, is a linear map $M\to R$. The linear forms on $M$ form a module over
$R$ with the pointwise operations, the *dual module* $M^*=\operatorname{Hom}_R(M,R)$. If $V$ is a vector space over $K$, then $V^*$
is its *dual space*.

The *transpose* of a linear map $f\colon M\to N$ is the linear map $f^*\colon N^*\to M^*$ with $f^*(\psi)=\psi\circ f$. The
*evaluation map* of $M$ is the linear map

$$
\operatorname{ev}_M\colon M\to M^{**},\qquad\operatorname{ev}_M(x)(\varphi)=\varphi(x)\quad(x\in M,\ \varphi\in M^*).
$$

The module $M$ is *reflexive* if $\operatorname{ev}_M$ is bijective.
:::

:::{prf:proposition} Properties of the transpose
:label: prop-transpose-of-linear-maps

Let $f\colon M\to N$ and $g\colon N\to P$ be linear maps between modules over $R$.

1. The map $\operatorname{Hom}_R(M,N)\to\operatorname{Hom}_R(N^*,M^*)$, $f\mapsto f^*$, is linear.
1. We have $(\mathrm{id}_M)^*=\mathrm{id}_{M^*}$ and $(g\circ f)^*=f^*\circ g^*$. If $f$ is an isomorphism, then $f^*$ is an
   isomorphism with the inverse $(f^{-1})^*$.
1. If $f$ is surjective, then $f^*$ is injective.
1. We have $f^{**}\circ\operatorname{ev}_M=\operatorname{ev}_N\circ f$.
1. The map $M^*\times N^*\to(M\times N)^*$ that takes $(\varphi,\psi)$ to the linear form $(x,y)\mapsto\varphi(x)+\psi(y)$ is an
   isomorphism.
:::

:::{prf:proof}
(1) For $\psi\in N^*$, linear maps $f,f'\colon M\to N$, and $r\in R$ we have $\psi\circ(f+rf')=\psi\circ f+r(\psi\circ f')$.

(2) The two equations say that $\psi\circ\mathrm{id}_M=\psi$ and $\chi\circ(g\circ f)=(\chi\circ g)\circ f$. For an isomorphism $f$ they
give $f^*\circ(f^{-1})^*=(f^{-1}\circ f)^*=\mathrm{id}_{M^*}$ and, in the same way, $(f^{-1})^*\circ f^*=\mathrm{id}_{N^*}$.

(3) If $\psi\circ f=0$ and $f$ is surjective, then $\psi=0$.

(4) For $x\in M$ and $\psi\in N^*$ we have

$$
f^{**}(\operatorname{ev}_M(x))(\psi)=\operatorname{ev}_M(x)(f^*(\psi))=\psi(f(x))=\operatorname{ev}_N(f(x))(\psi).
$$

(5) The map is linear. The inverse takes $\chi\in(M\times N)^*$ to the pair of the linear forms $x\mapsto\chi(x,0)$ and
$y\mapsto\chi(0,y)$, since $\chi(x,y)=\chi(x,0)+\chi(0,y)$.
:::

:::{prf:proposition} Linear forms on a free module and the dual basis
:label: prop-dual-basis

Let $M$ have a basis $(e_i)_{i\in I}$, and let $e_i^*\in M^*$ be the $i$-th coordinate: the linear form with $e_i^*(e_i)=1$ and
$e_i^*(e_j)=0$ for $j\neq i$.

1. For every family $(a_i)_{i\in I}$ in $R$ there is exactly one $\varphi\in M^*$ with $\varphi(e_i)=a_i$ for every $i\in I$. So
   $\varphi\mapsto(\varphi(e_i))_{i\in I}$ is an isomorphism from $M^*$ to $R^I$.
1. The linear forms $e_i^*$ are linearly independent, and for every $x\in M$ we have $x=\sum_{i\in I}e_i^*(x)e_i$, where only finitely
   many summands are not $0$. In particular $\operatorname{ev}_M$ is injective.
1. If $I$ is finite, then $(e_i^*)_{i\in I}$ is a basis of $M^*$, the *dual basis* of $(e_i)_{i\in I}$, and
   $\varphi=\sum_{i\in I}\varphi(e_i)e_i^*$ for every $\varphi\in M^*$. The map $\operatorname{ev}_M$ takes $(e_i)_{i\in I}$ to the dual
   basis of $(e_i^*)_{i\in I}$, so $M$ is reflexive.
1. If $I$ is infinite and $R\neq0$, then the linear form with the value $1$ at every $e_i$ is not a linear combination of the linear
   forms $e_i^*$.

In particular, if $V$ is a finite-dimensional vector space over $K$, then $\dim V^*=\dim V$ and $V$ is reflexive.
:::

:::{prf:proof}
(1) Every $x\in M$ is in exactly one way a sum $\sum_ic_ie_i$ with $c_i=0$ for all but finitely many $i$. So $\varphi$ is given by
$\varphi(x)=\sum_ic_ia_i$, and this formula defines a linear form.

(2) If $x=\sum_ic_ie_i$, then $e_j^*(x)=c_j$. This is the formula for $x$. If $\operatorname{ev}_M(x)=0$, then $e_i^*(x)=0$ for every $i$,
so $x=0$. If a linear combination $\varphi=\sum_{i\in F}b_ie_i^*$ with $F\subseteq I$ finite is $0$, then $b_i=\varphi(e_i)=0$ for
$i\in F$.

(3) The linear forms $\varphi$ and $\sum_i\varphi(e_i)e_i^*$ have the same values at the elements $e_j$, so they are equal. So the $e_i^*$
span $M^*$, and they are linearly independent by (2). As $\operatorname{ev}_M(e_i)(e_j^*)=e_j^*(e_i)$, the elements
$\operatorname{ev}_M(e_i)$ are the dual basis of $(e_i^*)$. So $\operatorname{ev}_M$ takes a basis to a basis and is bijective.

(4) A linear combination of the $e_i^*$ is $0$ at all but finitely many $e_i$.
:::

(sec-annihilators-of-subspaces)=
## Subspaces and their annihilators

Over a field there are enough linear functionals, because every basis of a subspace can be extended to a basis of the space. Over a ring
this may fail. The dual module of $\mathbb{Z}/2$ as an abelian group is $0$, and the linear form $2n\mapsto n$ on the subgroup
$2\mathbb{Z}$ of $\mathbb{Z}$ does not extend to $\mathbb{Z}$.

:::{prf:proposition} Extension of linear functionals
:label: prop-extension-of-linear-functionals

Let $V$ be a vector space over $K$ and let $U$ be a subspace of $V$.

1. Every linear functional on $U$ is the restriction of a linear functional on $V$.
1. If $v\in V$ is not in $U$, then there is $\varphi\in V^*$ with $\varphi(v)=1$ and $\varphi(u)=0$ for every $u\in U$.
1. If $v\in V$ and $\varphi(v)=0$ for every $\varphi\in V^*$, then $v=0$. In other words, $\operatorname{ev}_V$ is injective.
:::

:::{prf:proof}
(1) By {prf:ref}`cor-linear-complements`(1) there is a subspace $U'$ with $U+U'=V$ and $U\cap U'=\{0\}$. Every $v\in V$ is in exactly
one way a sum $u+u'$ with $u\in U$ and $u'\in U'$, and $v\mapsto u$ is a linear map $p\colon V\to U$ that is the identity on $U$. So
$\psi\circ p$ extends $\psi\in U^*$.

(2) Let $A$ be a basis of $U$. By {prf:ref}`lem-adding-a-vector` the set $A\cup\{v\}$ is linearly independent, so it is contained in a
basis of $V$ by {prf:ref}`thm-existence-of-bases`. By {prf:ref}`prop-linear-maps-on-a-basis` there is a linear functional with
the value $1$ at $v$ and the value $0$ at the other elements of this basis.

(3) This is (2) for $U=\{0\}$.
:::

:::{prf:definition} Annihilators
:label: def-dual-annihilator

The *annihilator* of a submodule $L$ of $M$ is the submodule

$$
L^0=\{\varphi\in M^*:\varphi(x)=0\text{ for every }x\in L\}
$$

of $M^*$. The *annihilator in $M$* of a submodule $\Phi$ of $M^*$ is the submodule

$$
\Phi_0=\{x\in M:\varphi(x)=0\text{ for every }\varphi\in\Phi\}
$$

of $M$, the set of the common zeros of the linear forms in $\Phi$.
:::

:::{prf:proposition} Rules for annihilators
:label: prop-dual-annihilator-rules

1. If $L$ is a submodule of $M$ and $\Phi$ is a submodule of $M^*$, then $L\subseteq\Phi_0$ if and only if $\Phi\subseteq L^0$. So both
   maps $L\mapsto L^0$ and $\Phi\mapsto\Phi_0$ reverse inclusions.
1. We have $L\subseteq(L^0)_0$ and $\Phi\subseteq(\Phi_0)^0$, and moreover $((L^0)_0)^0=L^0$ and $((\Phi_0)^0)_0=\Phi_0$.
1. For submodules $L$ and $L'$ of $M$ and $\Phi$ and $\Phi'$ of $M^*$ we have $(L+L')^0=L^0\cap L'^0$ and
   $(\Phi+\Phi')_0=\Phi_0\cap\Phi'_0$.
1. For subspaces $U$ and $W$ of a vector space $V$ we have $(U^0)_0=U$ and $(U\cap W)^0=U^0+W^0$. In particular $U\subseteq W$ if and
   only if $W^0\subseteq U^0$.
:::

:::{prf:proof}
(1) Both statements say that $\varphi(x)=0$ for all $x\in L$ and $\varphi\in\Phi$. If $L\subseteq L'$, then
$L\subseteq L'\subseteq(L'^0)_0$, where the last inclusion is the equivalence for $\Phi=L'^0$; so $L'^0\subseteq L^0$. The argument for
$\Phi$ is the same.

(2) The first two inclusions are the equivalence in (1) for $\Phi=L^0$ and for $L=\Phi_0$. As $L\subseteq(L^0)_0$, we have
$((L^0)_0)^0\subseteq L^0$ by (1), and the other inclusion is $\Phi\subseteq(\Phi_0)^0$ for $\Phi=L^0$. The last equation is proved in the
same way.

(3) A linear form is $0$ on $L+L'$ if and only if it is $0$ on $L$ and on $L'$. An element of $M$ is a zero of all the forms in
$\Phi+\Phi'$ if and only if it is a zero of the forms in $\Phi$ and of those in $\Phi'$.

(4) If $v\notin U$, then some $\varphi\in U^0$ has $\varphi(v)=1$ by {prf:ref}`prop-extension-of-linear-functionals`(2), so
$v\notin(U^0)_0$. This gives the first equation, and with (1) the last statement.

By (1) both $U^0$ and $W^0$ are contained in $(U\cap W)^0$. Conversely, let $\varphi\in V^*$ be $0$ on $U\cap W$. If $u+w=u'+w'$ with
$u,u'\in U$ and $w,w'\in W$, then $u-u'=w'-w\in U\cap W$, so $\varphi(u)=\varphi(u')$. So $u+w\mapsto\varphi(u)$ is a well-defined linear
functional on $U+W$. By {prf:ref}`prop-extension-of-linear-functionals`(1) it extends to some $\psi\in V^*$. Then $\psi$ is $0$ on
$W$ and $\varphi-\psi$ is $0$ on $U$, so $\varphi=(\varphi-\psi)+\psi\in U^0+W^0$.
:::

:::{prf:theorem} Duals of subspaces and quotients
:label: thm-duality-subspaces-quotients

1. Let $L$ be a submodule of $M$ with the quotient map $q\colon M\to M/L$. The transpose of $q$ is an isomorphism from $(M/L)^*$ to
   $L^0$.
1. Let $U$ be a subspace of a vector space $V$. The restriction map $V^*\to U^*$ is surjective with the kernel $U^0$, so it gives an
   isomorphism from $V^*/U^0$ to $U^*$.
1. Let $U$ be a subspace of a vector space $V$. Then $U^0$ has finite dimension if and only if $V/U$ has finite dimension, and in this
   case $\dim U^0=\dim(V/U)$. If $V$ has finite dimension, then $\dim U+\dim U^0=\dim V$.
:::

:::{prf:proof}
(1) The map $q^*$ is injective by {prf:ref}`prop-transpose-of-linear-maps`(3), and $\psi\circ q$ is $0$ on $L$ for every $\psi$. If
$\varphi\in L^0$, then $\varphi=\psi\circ q$ for some $\psi\in(M/L)^*$ by {prf:ref}`prop-maps-out-of-quotient-modules`.

(2) The map is surjective by {prf:ref}`prop-extension-of-linear-functionals`(1), and its kernel is $U^0$ by definition. So it gives
an isomorphism from the quotient by $U^0$, again by {prf:ref}`prop-maps-out-of-quotient-modules`.

(3) By (1) the space $U^0$ is isomorphic to the dual space of $V/U$. If $V/U$ has finite dimension, the two dimensions are equal by
{prf:ref}`prop-dual-basis`. If $V/U$ has infinite dimension, then its dual space contains an infinite linearly independent family
by {prf:ref}`prop-dual-basis`(2), so its dimension is infinite by {prf:ref}`prop-dimension-of-subspaces`(1). The last
statement follows with {prf:ref}`cor-dimension-formulas`.
:::

:::{prf:theorem} Kernel and image of the transpose
:label: thm-kernel-image-transpose

Let $f\colon V\to W$ be a linear map between vector spaces over $K$.

1. The kernel of $f^*$ is $f(V)^0$, and the image of $f^*$ is $(\ker f)^0$.
1. The map $f^*$ is injective if and only if $f$ is surjective, and $f^*$ is surjective if and only if $f$ is injective.
1. The image of $f^*$ is isomorphic to the dual space of the image of $f$. In particular, if $f(V)$ has finite dimension, then
   $\dim f^*(W^*)=\dim f(V)$.
:::

:::{prf:proof}
(1) We have $f^*(\psi)=0$ if and only if $\psi(f(v))=0$ for every $v\in V$, that is, $\psi\in f(V)^0$. A functional $\psi\circ f$ is $0$
on $\ker f$. Conversely, let $\varphi\in V^*$ be $0$ on $\ker f$. If $f(v)=f(v')$, then $v-v'\in\ker f$ and $\varphi(v)=\varphi(v')$. So
$f(v)\mapsto\varphi(v)$ is a well-defined linear functional on $f(V)$. It extends to some $\psi\in W^*$ by
{prf:ref}`prop-extension-of-linear-functionals`(1), and $\psi\circ f=\varphi$.

(2) By (1), $f^*$ is injective if and only if $f(V)^0=\{0\}=W^0$. By {prf:ref}`prop-dual-annihilator-rules`(4) this means that
$f(V)=W$. By the same rule $(\ker f)^0=V^*=\{0\}^0$ if and only if $\ker f=\{0\}$.

(3) By (1) and {prf:ref}`thm-duality-subspaces-quotients`(2), applied to the subspace $f(V)$ of $W$, the image of $f^*$ is isomorphic
to $W^*/f(V)^0\cong f(V)^*$. The last statement follows from {prf:ref}`prop-dual-basis`.
:::

For matrices, item (3) says that the row rank is equal to the column rank; see {prf:ref}`thm-row-rank-column-rank`.

:::{prf:theorem} Subspaces of finite codimension and subspaces of finite dimension
:label: thm-finite-codimension-duality

Let $V$ be a vector space over $K$.

1. If $\Phi$ is a finite-dimensional subspace of $V^*$, then $\dim(V/\Phi_0)=\dim\Phi$ and $(\Phi_0)^0=\Phi$.
1. The maps $U\mapsto U^0$ and $\Phi\mapsto\Phi_0$ are mutually inverse bijections, which reverse inclusions, between the subspaces $U$
   of $V$ for which $V/U$ has finite dimension and the finite-dimensional subspaces $\Phi$ of $V^*$. If $V$ has finite dimension, these are
   all subspaces of $V$ and all subspaces of $V^*$.
:::

:::{prf:proof}
(1) Let $\varphi_1,\dots,\varphi_n$ be a basis of $\Phi$, and let $T\colon V\to K^n$ be the linear map
$T(v)=(\varphi_1(v),\dots,\varphi_n(v))$. Its kernel is $\Phi_0$. Suppose that $T$ is not surjective. By
{prf:ref}`prop-extension-of-linear-functionals`(2) there is a nonzero linear functional on $K^n$ that is $0$ on $T(V)$. By
{prf:ref}`prop-dual-basis` it has the form $x\mapsto c_1x_1+\dots+c_nx_n$ with $c_i\in K$, not all of them $0$. So
$c_1\varphi_1+\dots+c_n\varphi_n=0$, which contradicts the linear independence. So $T$ is surjective, and $\dim(V/\Phi_0)=n$, by
{prf:ref}`thm-rank-nullity` for the map $V/\Phi_0\to K^n$ that is given by $T$. By {prf:ref}`thm-duality-subspaces-quotients`(3) the
space $(\Phi_0)^0$ has dimension $n$ too. It contains $\Phi$, so it is equal to $\Phi$ by
{prf:ref}`prop-dimension-of-subspaces`(3).

(2) If $V/U$ has finite dimension, so has $U^0$ by {prf:ref}`thm-duality-subspaces-quotients`(3), and $(U^0)_0=U$ by
{prf:ref}`prop-dual-annihilator-rules`(4). The converse is (1), and the inclusions are
{prf:ref}`prop-dual-annihilator-rules`(1). If $V$ has finite dimension, so have all its quotients and all subspaces of $V^*$.
:::

By (2) the one-dimensional subspaces of $V^*$ correspond to the subspaces $H$ of $V$ with $\dim(V/H)=1$, which are the kernels of the
nonzero functionals. So the points of the projective space $\mathbb{P}(V^*)$ correspond to the hyperplanes of $\mathbb{P}(V)$
({prf:ref}`def-projective-subspace`).

The equation $(\Phi_0)^0=\Phi$ for the span $\Phi$ of finitely many functionals says that a functional which is $0$ at the common zeros of
$f_1,\dots,f_n$ is a linear combination of $f_1,\dots,f_n$. This is a part of {prf:ref}`lem-span-functionals`, where the field is that of
the real or of the complex numbers. The equation can fail for a subspace of infinite dimension. Let $V$ have an infinite basis
$(e_i)_{i\in I}$, and let $\Phi$ be the span of the coordinates $e_i^*$. Then $\Phi_0=\{0\}$, so $(\Phi_0)^0=V^*$, and this is not $\Phi$
by {prf:ref}`prop-dual-basis`(4).

(sec-infinite-dimensional-duals)=
## The dual of an infinite-dimensional space

:::{prf:lemma} Dimension of the space of sequences
:label: lem-dimension-of-sequence-space

The dimension of the space $K^{\mathbb{N}}$ of all sequences in $K$ is at least $\max(\aleph_0,|K|)$.
:::

:::{prf:proof}
The sequences with one entry $1$ and all other entries $0$ are linearly independent, so the dimension is at least $\aleph_0$
({prf:ref}`prop-dimension-of-subspaces`(1)). This is enough if $K$ is finite. Let $K$ be infinite, and for $a\in K$ let
$s_a=(1,a,a^2,\dots)$. For distinct $a_1,\dots,a_n\in K$ the first $n$ entries of $s_{a_1},\dots,s_{a_n}$ form a Vandermonde matrix. Its
determinant $\prod_{i<j}(a_j-a_i)$ is not $0$ ({prf:ref}`prop-vandermonde-determinant`), so its rows are linearly independent
({prf:ref}`cor-invertible-matrices`). So the family $(s_a)_{a\in K}$ is linearly independent, and the dimension is at least $|K|$.
:::

:::{prf:theorem} Erdős–Kaplansky theorem
:label: thm-erdos-kaplansky

Let $X$ be an infinite set. The space $K^X$ of all functions $X\to K$ has the dimension $|K|^{|X|}$, the number of its elements. So, if
$V$ is a vector space over $K$ of infinite dimension $\kappa$, then

$$
\dim V^*=|V^*|=|K|^{\kappa}.
$$
:::

:::{prf:proof}
Let $\delta=\dim K^X$. There is an injective map $\mathbb{N}\to X$ ({prf:ref}`prop-finite-cardinals`(2)). A sequence in $K$ becomes
a function on $X$ if it is transported by this map and extended by $0$. This gives an injective linear map $K^{\mathbb{N}}\to K^X$, so
$\delta\geq\max(\aleph_0,|K|)$ by {prf:ref}`lem-dimension-of-sequence-space` and {prf:ref}`prop-dimension-of-subspaces`. By
{prf:ref}`thm-classification-by-dimension` the space $K^X$ is isomorphic to the space $K^{(\delta)}$ of the functions $\delta\to K$
that are $0$ at all but finitely many places. This space has $\max(\delta,|K|)=\delta$ elements by
{prf:ref}`thm-finite-sequences-cardinality`(3). So $\delta=|K^X|=|K|^{|X|}$ ({prf:ref}`prop-cardinality-set-operations`(2)).

If $B$ is a basis of $V$, then $|B|=\kappa$, and $V^*$ is isomorphic to $K^B$ by {prf:ref}`prop-dual-basis`(1).
:::

:::{prf:corollary} Dual spaces and finite dimension
:label: cor-infinite-dimensional-dual

Let $V$ be a vector space over $K$. If $V$ has infinite dimension, then $\dim V<\dim V^*$. So the following are equivalent:

1. $V$ has finite dimension;
1. $V$ is isomorphic to $V^*$;
1. $V$ is reflexive.
:::

:::{prf:proof}
If $\kappa=\dim V$ is infinite, then $\kappa<2^\kappa\leq|K|^\kappa=\dim V^*$ by Cantor's theorem ({prf:ref}`thm-cantor-cardinality`)
and {prf:ref}`thm-erdos-kaplansky`. In particular $V^*$ has infinite dimension too, and $\dim V<\dim V^*<\dim V^{**}$. So $V$ is not
isomorphic to $V^*$ or to $V^{**}$, and (2) and (3) fail. If $V$ has finite dimension, then (2) and (3) hold by
{prf:ref}`prop-dual-basis` and {prf:ref}`thm-classification-by-dimension`.
:::

(sec-perfect-pairings)=
## Perfect pairings

:::{prf:definition} Perfect pairings
:label: def-perfect-pairing

A map $B\colon M\times N\to R$ that is linear in each of the two variables is a *perfect pairing* of $M$ and $N$ if both linear maps

$$
M\to N^*,\ x\mapsto B(x,\,\cdot\,)\qquad\text{and}\qquad N\to M^*,\ y\mapsto B(\,\cdot\,,y)
$$

are bijective.
:::

So each of the two modules is identified with the dual module of the other. For $M=N$ the map $B$ is a bilinear form
({prf:ref}`def-bilinear-form`). A bilinear form on a finite-dimensional vector space is nondegenerate if and only if it is a perfect
pairing; see {prf:ref}`prop-perfect-pairings`(3), and {prf:ref}`thm-nondegenerate-bilinear-forms`, which gives criteria in terms
of matrices.

:::{prf:proposition} Properties of perfect pairings
:label: prop-perfect-pairings

1. The map $(x,\varphi)\mapsto\varphi(x)$ is a perfect pairing of $M$ and $M^*$ if and only if $M$ is reflexive.
1. If there is a perfect pairing of $M$ and $N$, then $M$ and $N$ are reflexive. Conversely, if $N$ is reflexive and
   $B\colon M\times N\to R$ is linear in each variable, with $x\mapsto B(x,\,\cdot\,)$ bijective, then $B$ is a perfect pairing.
1. Let $V$ and $W$ be vector spaces over $K$, and let $B\colon V\times W\to K$ be linear in each variable. Suppose that for every
   nonzero $v\in V$ there is $w\in W$ with $B(v,w)\neq0$, and for every nonzero $w\in W$ there is $v\in V$ with $B(v,w)\neq0$. If one of
   the two spaces has finite dimension, then so has the other, $\dim V=\dim W$, and $B$ is a perfect pairing.
:::

:::{prf:proof}
(1) One of the two maps is $\operatorname{ev}_M\colon M\to M^{**}$ and the other is the identity of $M^*$.

(2) Let $a\colon M\to N^*$ and $b\colon N\to M^*$ be the two maps of $B$, so that $a(x)(y)=B(x,y)=b(y)(x)$. For $x\in M$ and $y\in N$ we
have

$$
b^*(\operatorname{ev}_M(x))(y)=\operatorname{ev}_M(x)(b(y))=b(y)(x)=a(x)(y),
$$

so $a=b^*\circ\operatorname{ev}_M$, and in the same way $b=a^*\circ\operatorname{ev}_N$. If $a$ and $b$ are bijective, so are $a^*$ and
$b^*$ by {prf:ref}`prop-transpose-of-linear-maps`(2), and hence $\operatorname{ev}_M$ and $\operatorname{ev}_N$. If $a$ and
$\operatorname{ev}_N$ are bijective, so is $b=a^*\circ\operatorname{ev}_N$.

(3) The hypothesis says that $a\colon V\to W^*$ and $b\colon W\to V^*$ are injective. If $V$ has finite dimension, then
$\dim W\leq\dim V^*=\dim V$ by {prf:ref}`prop-dimension-of-subspaces` and {prf:ref}`prop-dual-basis`, so $W$ has finite dimension and
$\dim V\leq\dim W^*=\dim W$. The dimensions are therefore equal, and the injective maps $a$ and $b$ are bijective by
{prf:ref}`prop-dimension-of-subspaces`(3). If $W$ has finite dimension, the roles of $V$ and $W$ are exchanged.
:::

% history

The theorem on the dimension of the dual space is known under the names of Erdős and Kaplansky. Kyriopoulos reports that the second volume
of Jacobson's *Lectures in abstract algebra*, of 1953, is the earliest reference for it; Jacobson proves it there over division
rings, ascribes the lemma on spaces of sequences to Mackey, and gives no author for the theorem (Remark 2.10, p. 8 of {cite}`Kyriopoulos2024`).
The proof of the lemma on this page is the one of Kuba, with the sequences $1,a,a^2,\dots$ and a Vandermonde determinant
(Proposition 1, p. 2 of {cite}`Kuba2020`). It needs that $K$ is commutative.

The sections on annihilators and pairings follow the first chapter of Artin's book *Geometric algebra* (Chapter I,
Section 4 of {cite}`Artin1957`). Artin considers pairings of a left and a right vector space over a skew field, of which the evaluation of
functionals on vectors is the main example. The correspondence between the subspaces of finite codimension and the finite-dimensional
subspaces of the dual space is there. For spaces of finite dimension, the books of Knapp (Chapter II, Section 4 of {cite}`Knapp2016a`) and
Axler (Section 3F of {cite}`Axler2024`) contain the same material with bases and with dimensions. Conrad's notes treat dual modules, transposed
maps, and perfect pairings over commutative rings, with the dual basis of a free module of finite rank (Theorems 2.4
and 4.2 of {cite}`ConradDualModules`), and with item (1) and the first statement of item (2) of {prf:ref}`prop-perfect-pairings`
(Section 6, p. 19 of {cite}`ConradDualModules`).

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. The dual module is in
`Dual/Defs.lean`, `Dual/Basis.lean`, and `Dual/Lemmas.lean` (by Johan Commelin, Fabian Glöckle, and Kyle
Miller). The theorem on the dimension of the dual space is in the file `Dimension/ErdosKaplansky.lean` (by Junyan Xu), and
perfect pairings are treated in the file `PerfectPairing/Basic.lean` (by Oliver Nash and Yaël Dillies). In Mathlib most of the
definitions are for semimodules over a commutative semiring, the dimension of an infinite-dimensional space is a cardinal in a universe,
and the theorem of Erdős and Kaplansky is also proved for vector spaces over a division ring.
