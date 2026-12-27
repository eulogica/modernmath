(sec-tensor-products-of-forms)=
# Quadratic maps over commutative rings and tensor products of forms

A quadratic map from a module to another one is a function such as $x^2+3xy-y^2$: if the modules have finite bases, it is given by
homogeneous polynomials of degree $2$. With it comes a bilinear map, its polar map. If $2$ can be inverted, the quadratic maps correspond to
the symmetric bilinear maps; over $\mathbb{Z}$ or over a field with two elements the two have to be kept apart. Quadratic forms can be
added: the orthogonal sum of $Q$ and $Q'$ is $Q(x)+Q'(y)$. If $2$ can be inverted, they can also be multiplied, and the tensor product has
the value $Q(x)Q'(y)$ at $x\otimes y$. For example, the product of $x_1^2+2x_2^2$ and $y_1^2-3y_2^2$ is the form

$$
z_{11}^2-3z_{12}^2+2z_{21}^2-6z_{22}^2 .
$$

The product of $x_1x_2$ and $y_1y_2$ is $\frac12(z_{11}z_{22}+z_{12}z_{21})$. This makes no sense over $\mathbb{Z}$. What exists over
every ring is the tensor product of a symmetric bilinear form with a quadratic form, and also the extension of a quadratic form to a
commutative algebra over the ring.

This page contains quadratic maps and orthogonal sums ({prf:ref}`def-quadratic-map`), the relation of quadratic maps to bilinear maps
({prf:ref}`prop-quadratic-and-bilinear-maps`), and the rules for orthogonal sums
({prf:ref}`prop-orthogonal-sums-of-forms`); the tensor product and the base change of bilinear maps
({prf:ref}`def-tensor-product-of-bilinear-maps`) with their rules ({prf:ref}`prop-rules-for-tensor-products-of-forms`); the
theorem on nondegenerate and perfect forms ({prf:ref}`thm-nondegenerate-tensor-products-of-forms`); the tensor product of a symmetric
bilinear map with a quadratic map, the base change of a quadratic map, and the product of two quadratic maps
({prf:ref}`thm-tensor-product-of-bilinear-and-quadratic-maps`); the form $f(w)$ on the pairs $(w,f)$ of an element and a linear form, and
its relation to $Q\perp(-Q)$ ({prf:ref}`thm-form-on-a-module-and-its-dual`); and examples, which show where the hypotheses are needed
({prf:ref}`ex-tensor-products-of-forms`).

**Conventions.** On this page $R$ is a commutative ring with unit element, $M$, $M'$, $N$, and $N'$ are modules over $R$, and
$\otimes$ without a subscript is the tensor product over $R$. If no other assumption is stated, a result holds for all such rings and
modules; so $2$ may be $0$ in $R$. Quadratic forms and their polar forms are as on the page Quadratic forms and Sylvester's law of inertia
([](#sec-quadratic-forms)); left and right separating, nondegenerate, and perfect bilinear forms are as on the page Sesquilinear and
reflexive forms, adjoints, and isometries ([](#sec-sesquilinear-forms)), with $\sigma=\mathrm{id}$. The modules $R\otimes N$ and $N$
are identified by $a\otimes y\mapsto ay$, and in the same way $N\otimes R=N$, and $S\otimes R=S$ for an $R$-algebra $S$. In particular
$R\otimes R=R$, with $a\otimes b=ab$. Projective modules and dual modules are as on
the pages The Grothendieck group of a ring ([](#sec-grothendieck-group-of-a-ring)) and Algebraic dual spaces
([](#sec-algebraic-dual-spaces)).

(sec-quadratic-maps)=
## Quadratic maps and orthogonal sums

:::{prf:definition} Quadratic maps and orthogonal sums
:label: def-quadratic-map

1. A *quadratic map* from $M$ to $N$ is a map $Q\colon M\to N$ such that $Q(ax)=a^2Q(x)$ for all $a\in R$ and $x\in M$, and such
   that

   $$
   P_Q(x,y)=Q(x+y)-Q(x)-Q(y)
   $$

   is a bilinear map $P_Q\colon M\times M\to N$, the *polar map* of $Q$. For $N=R$ these are the quadratic forms on $M$ and their polar
   forms.
1. A bilinear map $B\colon M\times M\to N$ is *symmetric* if $B(y,x)=B(x,y)$, *skew-symmetric* if $B(y,x)=-B(x,y)$ for all
   $x,y\in M$, and *alternating* if $B(x,x)=0$ for all $x\in M$. The map $Q_B\colon M\to N$ is given by $Q_B(x)=B(x,x)$.
1. A linear map $f\colon M\to M'$ *preserves* quadratic maps $Q\colon M\to N$ and $Q'\colon M'\to N$ if $Q'(f(x))=Q(x)$ for all
   $x\in M$, and it preserves bilinear maps $B\colon M\times M\to N$ and $B'\colon M'\times M'\to N$ if $B'(f(x),f(y))=B(x,y)$ for all
   $x,y\in M$. If there is a bijective linear map that preserves the two maps, they are *isometric*. A bijective linear map that
   preserves quadratic maps is an *isometry*.
1. Let $(M_i)_{i\in I}$ be a family of modules, let $Q_i\colon M_i\to N$ be quadratic maps, and let $B_i\colon M_i\times M_i\to N$ be
   bilinear maps. The *orthogonal sums* $\perp_iQ_i\colon\bigoplus_iM_i\to N$ and
   $\perp_iB_i\colon\bigoplus_iM_i\times\bigoplus_iM_i\to N$ are the maps

   $$
   (\perp_iQ_i)(x)=\sum_{i\in I}Q_i(x_i),\qquad(\perp_iB_i)(x,y)=\sum_{i\in I}B_i(x_i,y_i),
   $$

   where $x=(x_i)_i$ and $y=(y_i)_i$; only finitely many summands are not $0$. For two maps one writes $Q\perp Q'$ and $B\perp B'$.
1. For $a_1,\dots,a_n\in R$ let $\langle a_1,\dots,a_n\rangle$ be the symmetric bilinear form $a_1x_1y_1+\dots+a_nx_ny_n$ on $R^n$.
:::

So $\langle a_1,\dots,a_n\rangle=\langle a_1\rangle\perp\dots\perp\langle a_n\rangle$, and the quadratic form of this bilinear form is
$a_1x_1^2+\dots+a_nx_n^2$. For quadratic forms the isometries are those of {prf:ref}`def-quadratic-form`. In
{prf:ref}`def-isometry-of-forms` an isometry of bilinear forms is any linear map that preserves them, but isometric means the same as
here.

:::{prf:proposition} Quadratic maps and bilinear maps
:label: prop-quadratic-and-bilinear-maps

1. Let $Q\colon M\to N$ be a quadratic map. For $x_1,\dots,x_n\in M$ and $a_1,\dots,a_n\in R$ we have

   $$
   Q\Bigl(\sum_ia_ix_i\Bigr)=\sum_ia_i^2Q(x_i)+\sum_{i<j}a_ia_jP_Q(x_i,x_j).
   $$

   So two quadratic maps are equal if they have the same polar map and agree on a set that generates $M$.
1. For every bilinear map $B\colon M\times M\to N$ the map $Q_B$ is quadratic with the polar map $(x,y)\mapsto B(x,y)+B(y,x)$. If $B$ and
   $B'$ are bilinear maps, then $Q_B=Q_{B'}$ if and only if $B-B'$ is alternating.
1. Let $M$ be free with a basis $(b_i)_{i\in I}$, where $I$ is a totally ordered set, finite or infinite. For all $q_i\in N$, for
   $i\in I$, and $p_{ij}\in N$, for $i<j$ in $I$, there is exactly one quadratic map $Q\colon M\to N$ with $Q(b_i)=q_i$ for all $i$ and
   $P_Q(b_i,b_j)=p_{ij}$ for all $i<j$.
1. If $M$ is projective, for example free, then every quadratic map $Q\colon M\to N$ is of the form $Q=Q_B$ with a bilinear map
   $B\colon M\times M\to N$.
1. Suppose that $y\mapsto2y$ is bijective on $N$; this holds if $2$ is invertible in $R$. Let $\frac12y$ be the element $z$ with $2z=y$.
   Then $B\mapsto Q_B$ is a bijection from the symmetric bilinear maps $M\times M\to N$ to the quadratic maps $M\to N$, and the inverse
   takes $Q$ to $\frac12P_Q$.
:::

:::{prf:proof}
(1) For $n=0$ and $n=1$ this is $Q(0)=0$ and $Q(a_1x_1)=a_1^2Q(x_1)$. The step from $n-1$ to $n$ is the equation
$Q(x+a_nx_n)=Q(x)+a_n^2Q(x_n)+P_Q(x,a_nx_n)$ for $x=\sum_{i<n}a_ix_i$, since $P_Q$ is bilinear.

(2) We have $B(ax,ax)=a^2B(x,x)$ and $B(x+y,x+y)-B(x,x)-B(y,y)=B(x,y)+B(y,x)$. The second statement holds since
$Q_B(x)-Q_{B'}(x)=(B-B')(x,x)$.

(3) By (1) there is at most one such map. By {prf:ref}`thm-tensor-product-free-modules`(2) the elements $b_i\otimes b_j$ form a basis of
$M\otimes M$. So by {prf:ref}`thm-tensor-product-universal-property`(2) there is a bilinear map $B\colon M\times M\to N$ with
$B(b_i,b_i)=q_i$, $B(b_i,b_j)=p_{ij}$ for $i<j$, and $B(b_i,b_j)=0$ for $i>j$. By (2) the map $Q_B$ has the required values.

(4) By {prf:ref}`prop-projective-modules-are-direct-summands`(2) there is a module $L$ such that $F=M\oplus L$ is free. The map
$Q'(x,l)=Q(x)$ is a quadratic map on $F$. The index set of a basis of $F$ has a total order by {prf:ref}`thm-well-ordering`, and the
proof of (3) gives a bilinear map $B'$ on $F$ such that $Q_{B'}$ and $Q'$ have the same values at the basis elements and their polar maps
have the same values at pairs of different basis elements. So $Q'=Q_{B'}$ by the uniqueness in (3). Let $B$ be the restriction of $B'$ to
$M\times M$.

(5) The map $\frac12P_Q$ is bilinear, since $y\mapsto\frac12y$ is linear, and it is symmetric. If $B$ is symmetric, then $P_{Q_B}=2B$ by
(2), so $B=\frac12P_{Q_B}$. If $Q$ is a quadratic map, then $P_Q(x,x)=Q(2x)-2Q(x)=2Q(x)$, so the bilinear map $\frac12P_Q$ has the
quadratic map $Q$.
:::

For quadratic forms the first statement in (2) and (5) are {prf:ref}`prop-quadratic-and-bilinear-forms`(1) and (3), and for a module
with a finite basis (3) and (4) are part (2) of that proposition. For quadratic forms on a module with any basis (4) is also
{prf:ref}`prop-clifford-exterior-isomorphism`(1). The hypothesis in (4) cannot be omitted: by
{prf:ref}`ex-tensor-products-of-forms`(3) there are a module over $\mathbb{Z}/4$ and a quadratic form on it that is not $Q_B$ for any
bilinear form $B$. Without the hypothesis in (5) the map $B\mapsto Q_B$ on the symmetric bilinear maps need be neither injective nor
surjective, by {prf:ref}`ex-tensor-products-of-forms`(5).

:::{prf:proposition} Rules for orthogonal sums
:label: prop-orthogonal-sums-of-forms

Let $(M_i)_{i\in I}$ be a family of modules, let $Q_i\colon M_i\to N$ be quadratic maps, and let $B_i\colon M_i\times M_i\to N$ be bilinear
maps.

1. The map $\perp_iB_i$ is bilinear, and it is symmetric, skew-symmetric, or alternating if and only if all $B_i$ are. The map
   $\perp_iQ_i$ is quadratic with the polar map $\perp_iP_{Q_i}$, and $\perp_iQ_{B_i}=Q_{\perp_iB_i}$. If $f_i\colon M_i\to M_i'$ are linear
   maps that preserve quadratic or bilinear maps, then $\bigoplus_if_i$ preserves their orthogonal sums.
1. Let a module $M$ be the direct sum of submodules $(L_i)_{i\in I}$, and let $Q\colon M\to N$ be a quadratic map. The map
   $\bigoplus_iL_i\to M$, $(x_i)_i\mapsto\sum_ix_i$, is an isometry from $\perp_iQ|_{L_i}$ to $Q$ if and only if $P_Q(x,y)=0$ for all
   $x\in L_i$ and $y\in L_j$ with $i\neq j$.
1. Let $N=R$. The form $\perp_iB_i$ is left separating if and only if all $B_i$ are. The same holds for right separating and for
   nondegenerate.
1. Let $N=R$. The form $\perp_iB_i$ is perfect if and only if all $B_i$ are perfect and $M_i=\{0\}$ for all but finitely many $i$.
:::

:::{prf:proof}
We write $M=\bigoplus_iM_i$, $B=\perp_iB_i$, and $Q=\perp_iQ_i$, and we regard each $M_i$ as a submodule of $M$.

(1) The map $B$ is bilinear, and $B(x,y)=B_i(x,y)$ for $x,y\in M_i$, while $B(x,y)=0$ for $x\in M_i$ and $y\in M_j$ with $i\neq j$. If $B$
has one of the three properties, then so have its restrictions $B_i$, and the converse follows from the formula for $B(x,y)$ and $B(x,x)$.
The equations $Q(ax)=a^2Q(x)$ and $Q(x+y)-Q(x)-Q(y)=\sum_iP_{Q_i}(x_i,y_i)$ hold summand by summand, and so do the last two statements.

(2) If the map is an isometry, then the polar map of $Q$ corresponds to $\perp_iP_{Q|_{L_i}}$ by (1), and this map is $0$ at elements of two
different summands. Conversely, if the condition holds, then $Q(\sum_ix_i)=\sum_iQ(x_i)$ by
{prf:ref}`prop-quadratic-and-bilinear-maps`(1).

(3) Let $x=(x_i)_i\in M$. We have $B(x,y)=B_j(x_j,y)$ for $y\in M_j$, and the submodules $M_j$ generate $M$. So $B(x,\,\cdot\,)=0$ if and
only if $B_j(x_j,\,\cdot\,)=0$ for every $j$. This is the statement for left separating forms, and the proof for right separating forms is
the same with the variables exchanged.

(4) A linear form $\lambda$ on $M$ is the same as the family of its restrictions $\lambda_i\in M_i^*$, and every family in $\prod_iM_i^*$
occurs. The linear form $B(\,\cdot\,,y)$ belongs to the family $(B_i(\,\cdot\,,y_i))_i$. So the map $y\mapsto B(\,\cdot\,,y)$ from $M$ to
$M^*$ is the map

$$
\bigoplus_iM_i\to\prod_iM_i^*,\qquad(y_i)_i\mapsto(\beta_i(y_i))_i,
$$

where $\beta_i\colon M_i\to M_i^*$ is the map of $B_i$. If it is bijective, then every $\beta_i$ is bijective: it is injective, and if
$\varphi\in M_i^*$, then the family with $\varphi$ at the place $i$ and $0$ at the other places is the image of some $y$, and
$\beta_i(y_i)=\varphi$. Suppose that in addition $M_i\neq\{0\}$ for infinitely many $i$. Then $M_i^*\neq\{0\}$ for these $i$, and a family
that has a nonzero member at all of them is not in the image. Conversely, if all $\beta_i$ are bijective and almost all $M_i$ are $\{0\}$,
then the direct sum is the product, and the map is bijective. The same holds for the maps $x\mapsto B(x,\,\cdot\,)$.
:::

(sec-tensor-products-of-bilinear-maps)=
## Tensor products and base change of bilinear maps

:::{prf:definition} Tensor product and base change of bilinear maps
:label: def-tensor-product-of-bilinear-maps

Let $B\colon M\times M\to N$ and $B'\colon M'\times M'\to N'$ be bilinear maps.

1. Let $b\colon M\otimes M\to N$ and $b'\colon M'\otimes M'\to N'$ be the linear maps with $b(x\otimes y)=B(x,y)$ and
   $b'(x'\otimes y')=B'(x',y')$. The *tensor product* $B\otimes B'$ is the bilinear map on $M\otimes M'$ with values in $N\otimes N'$
   that belongs to the composition

   $$
   (M\otimes M')\otimes(M\otimes M')\to(M\otimes M)\otimes(M'\otimes M')\xrightarrow{b\otimes b'}N\otimes N',
   $$

   where the first map is the isomorphism $(x\otimes x')\otimes(y\otimes y')\mapsto(x\otimes y)\otimes(x'\otimes y')$.
1. Let $S$ be a commutative $R$-algebra, and let $\mu\colon S\times S\to S$ be its multiplication, a symmetric $R$-bilinear map. The
   *base change* of $B$ to $S$ is the map $B_S=\mu\otimes B\colon(S\otimes M)\times(S\otimes M)\to S\otimes N$.
:::

So $B\otimes B'$ is the only bilinear map on $M\otimes M'$ with the values

$$
(B\otimes B')(x\otimes x',y\otimes y')=B(x,y)\otimes B'(x',y')\qquad(x,y\in M,\ x',y'\in M'),
$$

since the pure tensors generate $M\otimes M'$. For bilinear forms this is the bilinear form with the values $B(x,y)B'(x',y')$. The map $B_S$
has the values $B_S(s\otimes x,t\otimes y)=st\otimes B(x,y)$, so it is bilinear over $S$, and it is the only $S$-bilinear map with
$B_S(1\otimes x,1\otimes y)=1\otimes B(x,y)$. If $B$ is a bilinear form on $M$, then $B_S$ is a bilinear form on the $S$-module $S\otimes M$
with the values $st\,B(x,y)$, where $B(x,y)$ stands for its image in $S$.

:::{prf:proposition} Rules for tensor products and base change of forms
:label: prop-rules-for-tensor-products-of-forms

Let $B$, $B'$, and $B''$ be bilinear forms on $M$, $M'$, and $M''$, and let $S$ be a commutative $R$-algebra.

1. Let $M$ and $M'$ have the finite bases $(b_i)_i$ and $(b'_k)_k$, and let $G=(B(b_i,b_j))$ and $G'=(B'(b'_k,b'_l))$. Then $B\otimes B'$
   has the matrix $G\otimes G'$ with respect to the basis $(b_i\otimes b'_k)_{(i,k)}$, and $B_S$ has the matrix with the images of the
   entries of $G$ in $S$ with respect to the basis $(1\otimes b_i)_i$.
1. If $B$ and $B'$ are both symmetric or both skew-symmetric, then $B\otimes B'$ is symmetric. If one of them is symmetric and the other
   one is skew-symmetric, then $B\otimes B'$ is skew-symmetric. If one of them is symmetric and the other one is alternating, then
   $B\otimes B'$ is alternating. If $B$ is symmetric, skew-symmetric, or alternating, then so is $B_S$.
1. If linear maps $f$ and $f'$ preserve bilinear forms, then $f\otimes f'$ preserves the tensor products of these forms, and
   $\mathrm{id}_S\otimes f$ preserves their base changes. So tensor products and base changes of isometric forms are isometric.
1. The isomorphisms of $M\otimes M'$ with $M'\otimes M$, of $(M\otimes M')\otimes M''$ with $M\otimes(M'\otimes M'')$, and of
   $R\otimes M$ with $M$ take $B\otimes B'$ to $B'\otimes B$, $(B\otimes B')\otimes B''$ to $B\otimes(B'\otimes B'')$, and
   $\langle a\rangle\otimes B$ to $aB$ for $a\in R$. If $B$ is the orthogonal sum of forms $B_i$ on modules $M_i$, then the isomorphism of
   $(\bigoplus_iM_i)\otimes M'$ with $\bigoplus_i(M_i\otimes M')$ takes $B\otimes B'$ to $\perp_i(B_i\otimes B')$.
1. The isomorphism of $S\otimes(M\otimes M')$ with $(S\otimes M)\otimes_S(S\otimes M')$ takes $(B\otimes B')_S$ to $B_S\otimes B'_S$. If
   $T$ is a commutative $S$-algebra, then the isomorphism of $T\otimes_S(S\otimes M)$ with $T\otimes M$ takes $(B_S)_T$ to $B_T$. If $B$ is
   the orthogonal sum of forms $B_i$, then $B_S$ is isometric to $\perp_i(B_i)_S$.
:::

:::{prf:proof}
Two bilinear maps on a module are equal if they agree on all pairs of elements of a set that generates the module.

(1) The elements $b_i\otimes b'_k$ form a basis by {prf:ref}`thm-tensor-product-free-modules`(2), and
$(B\otimes B')(b_i\otimes b'_k,b_j\otimes b'_l)=B(b_i,b_j)B'(b'_k,b'_l)$ is the entry of $G\otimes G'$ in the row $(i,k)$ and the column
$(j,l)$. The elements $1\otimes b_i$ form a basis of $S\otimes M$ by {prf:ref}`prop-extension-of-scalars`(1), and
$B_S(1\otimes b_i,1\otimes b_j)$ is the image of $B(b_i,b_j)$.

(2) If $B(y,x)=\varepsilon B(x,y)$ and $B'(y',x')=\varepsilon'B'(x',y')$ with $\varepsilon,\varepsilon'\in\{1,-1\}$, then the forms
$(z,w)\mapsto(B\otimes B')(w,z)$ and $\varepsilon\varepsilon'(B\otimes B')$ agree on the pure tensors, so they are equal. Now let $B$ be
alternating and $B'$ symmetric, and let $z=\sum_ix_i\otimes x'_i$ be a finite sum of pure tensors. We have $B(x_j,x_i)=-B(x_i,x_j)$, since
$B(x_i+x_j,x_i+x_j)=0$. So

$$
(B\otimes B')(z,z)=\sum_iB(x_i,x_i)B'(x'_i,x'_i)+\sum_{i<j}\bigl(B(x_i,x_j)B'(x'_i,x'_j)+B(x_j,x_i)B'(x'_j,x'_i)\bigr)=0 .
$$

The case where $B$ is symmetric and $B'$ is alternating is the same with the factors exchanged. The computations hold for bilinear maps with
values in any modules, with $\otimes$ instead of the product of $R$. For $B_S=\mu\otimes B$, where $\mu$ is symmetric, they give the last
statement.

(3) Both sides of $C(z,w)=D((f\otimes f')(z),(f\otimes f')(w))$, where $C$ and $D$ are the two tensor products, agree for pure tensors $z$
and $w$. The same argument applies to $\mathrm{id}_S\otimes f$. If $f$ and $f'$ are bijective, then so are $f\otimes f'$ and
$\mathrm{id}_S\otimes f$ by {prf:ref}`prop-tensor-product-of-maps`(3).

(4) The isomorphisms are those of {prf:ref}`prop-tensor-product-isomorphisms`(1) and {prf:ref}`prop-tensor-product-direct-sums`. In each
case the two forms agree on the pure tensors. For the first two isomorphisms this holds since the multiplication of $R$ is commutative and
associative, for the third one $a\,cd\,B(x,y)=aB(cx,dy)$, and for the last one the common value at $(x_i)_i\otimes x'$ and
$(y_i)_i\otimes y'$ is $\sum_iB_i(x_i,y_i)B'(x',y')$.

(5) The isomorphisms are those of {prf:ref}`prop-extension-of-scalars`(2) and (3), and that of
{prf:ref}`prop-tensor-product-direct-sums`, which is linear over $S$. By {prf:ref}`prop-extension-of-scalars`(1) it is
enough to compare the forms on the elements $1\otimes(x\otimes x')$, $1\otimes(1\otimes x)$, and $1\otimes(x_i)_i$. The common values are
the images of $B(x,y)B'(x',y')$, of $B(x,y)$, and of $\sum_iB_i(x_i,y_i)$ in $S$ or in $T$.
:::

An alternating form is skew-symmetric, so by (2) the tensor product of two alternating forms is symmetric. If $2=0$ in $R$, then the factors
are symmetric too, so the product is alternating by (2). If $2\neq0$ in $R$, it need not be: the tensor product $C$ of the form
$x_1y_2-x_2y_1$ on $R^2$ with itself has the value $C(z,z)=2$ for $z=e_1\otimes e_1+e_2\otimes e_2$.

(sec-nondegenerate-tensor-products-of-forms)=
## Nondegenerate and perfect forms

Over a field the tensor product of two nondegenerate forms is nondegenerate, on spaces of any dimension. Over a ring this can fail if
neither of the two modules is projective, by {prf:ref}`ex-tensor-products-of-forms`(3).

:::{prf:theorem} Nondegenerate and perfect tensor products
:label: thm-nondegenerate-tensor-products-of-forms

Let $B$ and $B'$ be bilinear forms on $M$ and $M'$, and let $S$ be a commutative $R$-algebra.

1. Let $M$ or $M'$ be projective. If $B$ and $B'$ are left separating, then $B\otimes B'$ is left separating.
1. Let $M'$ be free and $M'\neq\{0\}$. If $B\otimes B'$ is left separating, then $B$ is left separating.
1. Let $M$ or $M'$ be finitely generated and projective. If $B$ and $B'$ are perfect, then $B\otimes B'$ is perfect.
1. Let $M$ and $M'$ have bases with $m\geq1$ and $n\geq1$ elements, and let $G$ and $G'$ be the matrices of $B$ and $B'$. Then
   $B\otimes B'$ has a matrix with the determinant $\det(G)^n\det(G')^m$, and it is perfect if and only if $B$ and $B'$ are perfect.
1. Let $B$ be left separating. If $S$ is a projective $R$-module, or if $S$ is a flat $R$-module and $M$ is finitely generated, then
   $B_S$ is left separating.
1. If $M$ is finitely generated and projective and $B$ is perfect, then $B_S$ is perfect.

The statements (1), (2), and (5) also hold for right separating and for nondegenerate forms. In particular let $R$ be a field. If $M$ and
$M'$ are not $\{0\}$, then $B\otimes B'$ is nondegenerate if and only if $B$ and $B'$ are. If $S\neq\{0\}$, then $B_S$ is nondegenerate if
and only if $B$ is.
:::

:::{prf:proof}
We use the following fact on a projective module $P$. There are a family $(e_i)_{i\in I}$ in $P$ and linear forms $f_i\in P^*$ such that for
every $y\in P$ we have $f_i(y)=0$ for all but finitely many $i$ and $y=\sum_if_i(y)e_i$. If $P$ is finitely generated, then $I$ can be
chosen finite. Indeed, by {prf:ref}`prop-projective-modules-are-direct-summands` there is a module $L$ such that $P\oplus L$ has a
basis, which can be chosen finite if $P$ is finitely generated; we take for $e_i$ the components of the basis elements in $P$, and for $f_i$
the restrictions of the coordinates to $P$. For a module $L$ and $z\in L\otimes P$ let $z_i=(\mathrm{id}_L\otimes f_i)(z)\in L\otimes R=L$.
Then

$$
z=\sum_iz_i\otimes e_i ,\qquad\text{so }z=0\text{ if }z_i=0\text{ for all }i,
$$

since this holds for pure tensors: $x\otimes y=\sum_ix\otimes f_i(y)e_i=\sum_if_i(y)x\otimes e_i$.

The opposite form of a bilinear form $C$ is $(x,y)\mapsto C(y,x)$. Tensor products and base changes of opposite forms are the opposite forms
of the tensor products and base changes. So the statements on right separating forms follow from those on left separating forms, and by
{prf:ref}`prop-rules-for-tensor-products-of-forms`(4) it is enough to prove (1) and (3) under the hypothesis on $M'$.

(1) Let $(e_i,f_i)_i$ be as above for $P=M'$. Let $z\in M\otimes M'$ with $(B\otimes B')(z,w)=0$ for all $w$. For $x\in M$ let
$\beta_x=B(\,\cdot\,,x)\in M^*$ and $u_x=(\beta_x\otimes\mathrm{id})(z)\in R\otimes M'=M'$. For all $y\in M'$ we have

$$
0=(B\otimes B')(z,x\otimes y)=B'(u_x,y),
$$

where the second equation holds since it holds for pure tensors $z$. As $B'$ is left separating, $u_x=0$. Hence
$0=f_i(u_x)=\beta_x(z_i)=B(z_i,x)$ for all $i$ and all $x\in M$, where the second equation again holds since it holds for pure tensors. As
$B$ is left separating, $z_i=0$ for all $i$, and so $z=0$.

(2) Let $x\in M$ with $B(x,\,\cdot\,)=0$, and let $b'$ be an element of a basis of $M'$. Then $(B\otimes B')(x\otimes b',\,\cdot\,)=0$, so
$x\otimes b'=0$. By {prf:ref}`thm-tensor-product-free-modules`(1), with the factors exchanged, $x=0$.

(3) By (1), $B\otimes B'$ is left and right separating. So the two maps from $M\otimes M'$ to its dual module are injective. Let
$\lambda\in(M\otimes M')^*$, and let $(e_i,f_i)_i$ be as above for $P=M'$, with a finite set $I$. Since $B$ and $B'$ are perfect, there are
$u_i\in M$ and $w_i\in M'$ with $\lambda(x\otimes e_i)=B(x,u_i)$ for all $x\in M$, and $f_i(y)=B'(y,w_i)$ for all $y\in M'$. Hence

$$
\lambda(x\otimes y)=\sum_if_i(y)\lambda(x\otimes e_i)=\sum_iB(x,u_i)B'(y,w_i)=(B\otimes B')\Bigl(x\otimes y,\sum_iu_i\otimes w_i\Bigr).
$$

So the map $z\mapsto(B\otimes B')(\,\cdot\,,z)$ is surjective. For the other map we apply this to the opposite forms.

(4) By {prf:ref}`prop-rules-for-tensor-products-of-forms`(1) the form $B\otimes B'$ has the matrix $G\otimes G'$, and
$\det(G\otimes G')=\det(G)^n\det(G')^m$ by {prf:ref}`thm-determinant-and-rank-of-kronecker-products`(1). A product of elements of $R$
is a unit if and only if all factors are units. So the last statement follows from
{prf:ref}`prop-matrices-of-sesquilinear-forms`(3).

(5) Let $z\in S\otimes M$ with $B_S(z,1\otimes y)=0$ for all $y\in M$. Suppose first that $S$ is projective, and let $(e_i,f_i)_i$ be as
above for $P=S$. The element $z_i=(f_i\otimes\mathrm{id})(z)\in M$ satisfies $B(z_i,y)=f_i(B_S(z,1\otimes y))=0$ for all $y\in M$, since
the first equation holds for pure tensors $z=s\otimes x$: both sides are $f_i(s)B(x,y)$. So $z_i=0$ for all $i$, and $z=0$ by the fact
above, with the factors exchanged.

Now let $S$ be flat, and let $y_1,\dots,y_n$ generate $M$. The linear map $j\colon M\to R^n$ with $j(x)=(B(x,y_k))_k$ is injective, since
$B$ is left separating. So $\mathrm{id}_S\otimes j\colon S\otimes M\to S\otimes R^n=S^n$ is injective, and it takes $z$ to
$(B_S(z,1\otimes y_k))_k=0$. Hence $z=0$.

(6) Let $(e_i,f_i)_i$ be as above for $P=M$, with a finite set $I$, and let $w_i,w'_i\in M$ with $f_i(y)=B(y,w_i)=B(w'_i,y)$ for all
$y\in M$. If $\lambda$ is an $S$-linear form on $S\otimes M$, then

$$
\lambda(s\otimes x)=\sum_is\,f_i(x)\,\lambda(1\otimes e_i)=B_S\Bigl(s\otimes x,\sum_i\lambda(1\otimes e_i)\otimes w_i\Bigr).
$$

So the map $z\mapsto B_S(\,\cdot\,,z)$ is surjective. If $B_S(\,\cdot\,,z)=0$, then $(\mathrm{id}_S\otimes f_i)(z)=B_S(1\otimes w'_i,z)=0$
for all $i$, and $z=0$ by the fact above. For the other map we apply this to the opposite form.

For the last statement let $R$ be a field. Then all modules are free. So (1) and (2), with
{prf:ref}`prop-rules-for-tensor-products-of-forms`(4) for the factor $B'$, give the statement on $B\otimes B'$. Let $S\neq\{0\}$.
If $B$ is nondegenerate, then so is $B_S$ by (5). Conversely, let $B(x,\,\cdot\,)=0$ for some $x\neq0$. Then
$B_S(1\otimes x,\,\cdot\,)=0$, and $1\otimes x\neq0$, since $x$ is an element of a basis of $M$ by {prf:ref}`thm-existence-of-bases`
and $1\neq0$ in $S$. In the same way $B(\,\cdot\,,x)=0$ implies that $B_S$ is degenerate.
:::

If $M$ is finitely generated and projective, then $M'$ and $M\otimes M'$ in (3) need not be finitely generated. For example, let
$M=R=\prod_{n\geq1}k$ with a field $k$ and $B=\langle1\rangle$, and let $B'$ be the form on $M'=\prod_{n\geq1}k^n$ that is $\sum_ix_iy_i$ on
every factor $k^n$. It is perfect, since a linear form on $M'$ is a family of linear forms on the factors. But $M'=M\otimes M'$ is
not finitely generated, since the factor $k^n$ needs $n$ generators. By {prf:ref}`prop-perfect-pairings`(2) all three modules in (3)
are reflexive. Without a hypothesis on the modules (1), (3),
and (6) can fail, and (5) can fail if $S$ is flat and $M$ is free with an infinite basis: see
{prf:ref}`ex-tensor-products-of-forms`(3) and (4).

(sec-tensor-products-of-quadratic-maps)=
## Tensor products and base change of quadratic maps

A bilinear map $B'$ with $Q=Q_{B'}$ need not exist, and if it exists, it need not be unique. Nevertheless the product of $Q$ with a
symmetric bilinear map is always defined.

:::{prf:theorem} Tensor products and base change of quadratic maps
:label: thm-tensor-product-of-bilinear-and-quadratic-maps

Let $B\colon M\times M\to N$ be a symmetric bilinear map, let $Q\colon M'\to N'$ be a quadratic map, and let $S$ be a commutative
$R$-algebra.

1. There is exactly one quadratic map $B\otimes Q\colon M\otimes M'\to N\otimes N'$ with the polar map $B\otimes P_Q$ and with

   $$
   (B\otimes Q)(x\otimes y)=B(x,x)\otimes Q(y)\qquad(x\in M,\ y\in M').
   $$

   If $Q=Q_A$ for a bilinear map $A\colon M'\times M'\to N'$, then $B\otimes Q=Q_{B\otimes A}$.
1. There is exactly one quadratic map $Q_S\colon S\otimes M'\to S\otimes N'$ of modules over $S$ with $Q_S(1\otimes y)=1\otimes Q(y)$
   for all $y\in M'$, the *base change* of $Q$ to $S$. It has the values $Q_S(s\otimes y)=s^2\otimes Q(y)$ and the polar map
   $(P_Q)_S$, and as a map of $R$-modules it is $\mu\otimes Q$, where $\mu$ is the multiplication of $S$. If $Q=Q_A$ for a bilinear map
   $A$, then $Q_S=Q_{A_S}$.
1. If linear maps $f$ and $g$ preserve symmetric bilinear maps $B_1$ and $B$ and quadratic maps $Q_1$ and $Q$, then $f\otimes g$
   preserves $B_1\otimes Q_1$ and $B\otimes Q$, and $\mathrm{id}_S\otimes g$ preserves $(Q_1)_S$ and $Q_S$. With the identifications of
   $R\otimes M'$ with $M'$ and of $M\otimes R$ with $M$ we have $\langle a\rangle\otimes Q=aQ$ for $a\in R$ and
   $B\otimes Q_{\langle1\rangle}=Q_B$. If $B=\perp_iB_i$ or $Q=\perp_jQ_j$, then $B\otimes Q$ is isometric to $\perp_i(B_i\otimes Q)$ or to
   $\perp_j(B\otimes Q_j)$. If $C$ is a symmetric bilinear map on a module $L$, then $C\otimes(B\otimes Q)$ is $(C\otimes B)\otimes Q$ on
   $L\otimes M\otimes M'$.
1. Let $Q_0\colon M\to N$ be a quadratic map. The quadratic map $P_{Q_0}\otimes Q$ on $M\otimes M'$ has the polar map
   $P_{Q_0}\otimes P_Q$ and the value $2Q_0(x)\otimes Q(y)$ at $x\otimes y$. If $2$ is invertible in $R$, the *tensor product* of $Q_0$
   and $Q$ is $Q_0\otimes Q=\frac12(P_{Q_0}\otimes Q)$. It is the only quadratic map whose symmetric bilinear map is
   $\frac12P_{Q_0}\otimes\frac12P_Q$, and

   $$
   (Q_0\otimes Q)(x\otimes y)=Q_0(x)\otimes Q(y)\qquad(x\in M,\ y\in M').
   $$
:::

:::{prf:proof}
(1) Two such maps have the same polar map and agree on the pure tensors, which generate $M\otimes M'$. So they are equal by
{prf:ref}`prop-quadratic-and-bilinear-maps`(1).

If $Q=Q_A$, let $q=Q_{B\otimes A}$. By {prf:ref}`prop-quadratic-and-bilinear-maps`(2) this is a quadratic map, and
$q(x\otimes y)=B(x,x)\otimes A(y,y)=B(x,x)\otimes Q(y)$. At $x\otimes y$ and $x'\otimes y'$ its polar map has the value

$$
B(x,x')\otimes A(y,y')+B(x',x)\otimes A(y',y)=B(x,x')\otimes P_Q(y,y'),
$$

because $B$ is symmetric. So the polar map is $B\otimes P_Q$. This proves the last statement, and by
{prf:ref}`prop-quadratic-and-bilinear-maps`(4) it proves the existence if $M'$ is free.

In general let $\pi\colon F\to M'$ be a surjective linear map from a free module $F$, and let $q$ be the map $B\otimes(Q\circ\pi)$ on
$M\otimes F$, which exists by the first case. Let $p=\mathrm{id}_M\otimes\pi\colon M\otimes F\to M\otimes M'$. The polar map of
$Q\circ\pi$ is $(u,v)\mapsto P_Q(\pi(u),\pi(v))$, so the polar map of $q$ is

$$
P_q(z,w)=(B\otimes P_Q)(p(z),p(w)),
$$

since both sides are bilinear and agree on the pure tensors. By {prf:ref}`thm-tensor-product-right-exact`(2) the map $p$ is surjective,
and its kernel is generated by the elements $x\otimes l$ with $x\in M$ and $\pi(l)=0$. There $q(x\otimes l)=B(x,x)\otimes Q(0)=0$. If
$p(z)=0$, then $P_q(z,w)=0$ for all $w$. So $q$ is $0$ on the kernel of $p$ by {prf:ref}`prop-quadratic-and-bilinear-maps`(1), and
$q(z+w)=q(z)$ if $p(w)=0$. Hence there is a map $\bar q\colon M\otimes M'\to N\otimes N'$ with $\bar q(p(z))=q(z)$ for all $z$. Since $p$
is surjective, $\bar q$ is a quadratic map with the polar map $B\otimes P_Q$, and
$\bar q(x\otimes\pi(u))=q(x\otimes u)=B(x,x)\otimes Q(\pi(u))$ for $u\in F$.

(2) The map $\mu\otimes Q$ of (1) is a quadratic map of $R$-modules with the values $s^2\otimes Q(y)$ at $s\otimes y$ and with the polar map
$\mu\otimes P_Q=(P_Q)_S$, which is bilinear over $S$. For $z=\sum_is_i\otimes y_i$ and $a\in S$
{prf:ref}`prop-quadratic-and-bilinear-maps`(1) gives

$$
(\mu\otimes Q)(az)=\sum_ia^2s_i^2\otimes Q(y_i)+\sum_{i<j}a^2s_is_j\otimes P_Q(y_i,y_j)=a^2(\mu\otimes Q)(z).
$$

So $\mu\otimes Q$ is a quadratic map of $S$-modules. Let $q$ be another one with $q(1\otimes y)=1\otimes Q(y)$ for all $y$. Then
$P_q(1\otimes y,1\otimes y')=1\otimes P_Q(y,y')$, and since the elements $1\otimes y$ generate the $S$-module $S\otimes M'$, the two maps
have the same polar map and are equal by {prf:ref}`prop-quadratic-and-bilinear-maps`(1). The last statement follows from (1), since
$A_S=\mu\otimes A$.

(3) In each case both sides are quadratic maps, and it is enough to compare their polar maps and their values on the pure tensors. For the
polar maps we compare the values at pairs of pure tensors, as in the proof of {prf:ref}`prop-rules-for-tensor-products-of-forms`.
The values are $B(f(x),f(x))\otimes Q(g(y))=B_1(x,x)\otimes Q_1(y)$ in the first case, with $\mu$ for both $B_1$ and $B$ in the second
case, then $ac^2Q(y)=aQ(cy)$ at $c\otimes y$ and $c^2B(x,x)=B(cx,cx)$ at $x\otimes c$. For the orthogonal sums, which are quadratic by
{prf:ref}`prop-orthogonal-sums-of-forms`(1), they are $\sum_iB_i(x_i,x_i)\otimes Q(y)$ and $\sum_jB(x,x)\otimes Q_j(y_j)$. For
$C\otimes(B\otimes Q)$ and $(C\otimes B)\otimes Q$ they are $C(l,l)\otimes B(x,x)\otimes Q(y)$ at $l\otimes x\otimes y$, and these
elements generate $L\otimes M\otimes M'$. Here $C\otimes B$ is symmetric, since $C(l',l)\otimes B(x',x)=C(l,l')\otimes B(x,x')$, so
$(C\otimes B)\otimes Q$ is defined.

(4) By (1) the polar map is $P_{Q_0}\otimes P_Q$, and the value is $P_{Q_0}(x,x)\otimes Q(y)$, where
$P_{Q_0}(x,x)=Q_0(2x)-2Q_0(x)=2Q_0(x)$. If $2$ is invertible, then the symmetric bilinear map of $\frac12(P_{Q_0}\otimes Q)$, which is
half of its polar map, is $\frac14(P_{Q_0}\otimes P_Q)=\frac12P_{Q_0}\otimes\frac12P_Q$. By
{prf:ref}`prop-quadratic-and-bilinear-maps`(5) no other quadratic map has this symmetric bilinear map.
:::

Let $2$ be invertible. By (4) and {prf:ref}`prop-rules-for-tensor-products-of-forms`(4) the tensor product of quadratic forms is
commutative and associative up to isometry, and $x^2$ on $R$ is a unit for it. The polar form of $Q_0\otimes Q$ is
$\frac12(P_{Q_0}\otimes P_Q)$. So by {prf:ref}`thm-nondegenerate-tensor-products-of-forms` it is nondegenerate or perfect, under the
hypotheses on the modules stated there, if $P_{Q_0}$ and $P_Q$ are. Over every ring that theorem applies in the same way to the polar form
$B\otimes P_Q$ of $B\otimes Q$ and to the polar form $(P_Q)_S$ of $Q_S$.

In general the values on the pure tensors do not determine a quadratic form on $M\otimes M'$. If $2$ is not invertible, there is still the
form $P_{Q_0}\otimes Q$, but there need not be a form with the values $Q_0(x)Q(y)$ that is preserved by the isometries of the factors. Both
statements follow from {prf:ref}`ex-tensor-products-of-forms`(2).

The pairs $(M,Q)$ of a module and a quadratic form on it are the objects of a category, the category of quadratic modules, whose morphisms
are the linear maps that preserve the forms. Its isomorphisms are the isometries. If $2$ is invertible in $R$, then
$(M,Q)\otimes(M',Q')=(M\otimes M',Q\otimes Q')$ makes it a monoidal category ({prf:ref}`def-monoidal-category`) with the unit
$(R,x^2)$: by (3) and (4) the tensor product of two morphisms is a morphism, and the isomorphisms of
{prf:ref}`prop-tensor-product-isomorphisms`(1) are isometries, so the identities for them follow from those for modules.

(sec-form-on-a-module-and-its-dual)=
## The form on a module and its dual

The form in the next theorem is called *hyperbolic*. For a free module of finite rank its Clifford algebra is a matrix algebra, by
{prf:ref}`cor-clifford-algebra-hyperbolic-ring`. Let $Q$ be a quadratic form with a perfect polar form on a projective module $M$.
Then $Q=Q_B$ for a bilinear form $B$ ({prf:ref}`prop-quadratic-and-bilinear-maps`(4)), so by
{prf:ref}`thm-form-on-a-module-and-its-dual`(3) the form $Q\perp(-Q)$ is isometric to $h_M$, which depends only on $M$. For finitely
generated projective modules this is the reason why $-Q$ gives the additive inverse of $Q$ in the Witt group, where the forms $h_M$ count as
$0$.

:::{prf:theorem} The form on a module and its dual
:label: thm-form-on-a-module-and-its-dual

For a module $M$ let $h_M$ be the map $M\oplus M^*\to R$ with $h_M(w,f)=f(w)$.

1. The map $h_M$ is a quadratic form with the polar form $((w,f),(w',f'))\mapsto f(w')+f'(w)$. The polar form is nondegenerate if and
   only if $\operatorname{ev}_M\colon M\to M^{**}$ is injective, and it is perfect if and only if $M$ is reflexive.
1. Let $B$ be a bilinear form on $M$ and let $Q=Q_B$. The linear map

   $$
   \varphi\colon M\oplus M\to M\oplus M^*,\qquad\varphi(x,y)=\bigl(x-y,\ B(\,\cdot\,,x-y)+P_Q(\,\cdot\,,y)\bigr)
   $$

   preserves the forms $Q\perp(-Q)$ and $h_M$. It is injective if and only if $P_Q$ is nondegenerate, and bijective if and only if $P_Q$ is
   perfect. If $2$ is invertible in $R$ and $B=\frac12P_Q$, then $\varphi(x,y)=(x-y,\ \frac12P_Q(\,\cdot\,,x+y))$.
1. Let $Q=Q_B$ for a bilinear form $B$ on $M$. The polar form $P_Q$ is perfect if and only if $M$ is reflexive and $Q\perp(-Q)$ is
   isometric to $h_M$. In particular, let $V$ be a finite-dimensional vector space over a field of any characteristic. The polar form of a
   quadratic form $Q$ on $V$ is nondegenerate if and only if $Q\perp(-Q)$ is isometric to $h_V$.
1. The form $h_{M\oplus M'}$ is isometric to $h_M\perp h_{M'}$. If $M$ is finitely generated and projective and $B$ is a perfect
   symmetric bilinear form on $M$, then $B\otimes h_{M'}$ is isometric to $h_{M\otimes M'}$.
:::

:::{prf:proof}
(1) The bilinear form $H((w,f),(w',f'))=f(w')$ on $M\oplus M^*$ has the quadratic form $h_M$, so the first statement is
{prf:ref}`prop-quadratic-and-bilinear-maps`(2). A linear form on $M\oplus M^*$ is a pair in $M^*\oplus M^{**}$, and the polar form,
which is symmetric, takes $(w,f)$ to the pair $(f,\operatorname{ev}_M(w))$. This map is injective if and only if $\operatorname{ev}_M$ is
injective, and bijective if and only if $\operatorname{ev}_M$ is bijective.

(2) We have $B(x-y,x-y)+P_Q(x-y,y)=Q(x-y)+Q(x)-Q(x-y)-Q(y)=Q(x)-Q(y)$, so $\varphi$ preserves the forms. The map $\varphi$ is the
composition of the three linear maps

$$
(x,y)\mapsto(x-y,y),\qquad(w,y)\mapsto(w,P_Q(\,\cdot\,,y)),\qquad(w,f)\mapsto(w,B(\,\cdot\,,w)+f).
$$

The first and the third one are bijective. The second one is injective or bijective if and only if $y\mapsto P_Q(\,\cdot\,,y)$ is. Since
$P_Q$ is symmetric, this means that $P_Q$ is nondegenerate or perfect. If $B=\frac12P_Q$, then
$B(\,\cdot\,,x-y)+P_Q(\,\cdot\,,y)=\frac12P_Q(\,\cdot\,,x+y)$.

(3) If $P_Q$ is perfect, then $M$ is reflexive by {prf:ref}`prop-perfect-pairings`(2), and $\varphi$ is an isometry by (2).
Conversely let $M$ be reflexive and $Q\perp(-Q)$ isometric to $h_M$. By (1) the polar form of $h_M$ is perfect. An isometry takes the
polar forms to each other, so the polar form $P_Q\perp(-P_Q)$ of $Q\perp(-Q)$ is perfect, and so is $P_Q$ by
{prf:ref}`prop-orthogonal-sums-of-forms`(4). The space $V$ is reflexive by {prf:ref}`prop-dual-basis`(3), every quadratic
form on it is $Q_B$ for a bilinear form $B$ by {prf:ref}`prop-quadratic-and-bilinear-maps`(4), and a nondegenerate bilinear form on
$V$ is perfect by {prf:ref}`prop-perfect-pairings`(3).

(4) The restrictions to $M$ and $M'$ give an isomorphism from $(M\oplus M')^*$ to $M^*\oplus M'^*$, and
$f(w)+f'(w')$ is the value of the linear form with the restrictions $f$ and $f'$ at $(w,w')$. This proves the first statement.

For the second statement let $k\colon M\otimes M'^*\to(M\otimes M')^*$ be the linear map with $k(x\otimes f)(x'\otimes w)=B(x',x)f(w)$. It
is bijective. To see this, let $e_1,\dots,e_n\in M$ and $f_1,\dots,f_n\in M^*$ with $x=\sum_if_i(x)e_i$ for all $x\in M$, as in the proof
of {prf:ref}`thm-nondegenerate-tensor-products-of-forms`, and let $f_i=B(\,\cdot\,,w_i)$ with $w_i\in M$. If
$\lambda\in(M\otimes M')^*$, then $\lambda(x'\otimes w)=\sum_if_i(x')\lambda(e_i\otimes w)$, so
$\lambda=k\bigl(\sum_iw_i\otimes\lambda(e_i\otimes\,\cdot\,)\bigr)$. If $k(t)=0$ for $t=\sum_jx_j\otimes g_j$, then
$\sum_jB(x_j,x')g_j=\sum_jB(x',x_j)g_j=0$ in $M'^*$ for all $x'\in M$. For $x'=w_i$ this is $\sum_jf_i(x_j)g_j=0$, and
$t=\sum_ie_i\otimes\sum_jf_i(x_j)g_j=0$.

So there is an isomorphism

$$
\psi\colon M\otimes(M'\oplus M'^*)\to(M\otimes M')\oplus(M\otimes M')^*,\qquad\psi(x\otimes(w,f))=\bigl(x\otimes w,\ k(x\otimes f)\bigr),
$$

and $q=h_{M\otimes M'}\circ\psi$ is a quadratic form. Its value at $x\otimes(w,f)$ is $B(x,x)f(w)=B(x,x)h_{M'}(w,f)$. At $x\otimes(w,f)$ and
$x'\otimes(w',f')$ its polar form has the value $B(x',x)f(w')+B(x,x')f'(w)$, and this is the product of $B(x,x')$ and the value of the polar
form of $h_{M'}$ at $(w,f)$ and $(w',f')$, because $B$ is symmetric. So $q=B\otimes h_{M'}$ by the uniqueness in
{prf:ref}`thm-tensor-product-of-bilinear-and-quadratic-maps`(1), and $\psi$ is an isometry.
:::

In (3) the hypothesis $Q=Q_B$ holds if $M$ is projective or if $2$ is invertible in $R$, by
{prf:ref}`prop-quadratic-and-bilinear-maps`(4) and (5). It cannot be omitted, by {prf:ref}`ex-tensor-products-of-forms`(3).
Without it $Q\perp(-Q)$ can even depend on $Q$: the forms $2x_1x_2$ and $x_1^2+x_2^2$ on $(\mathbb{Z}/2)^2$ with values in $\mathbb{Z}/4$
have perfect polar forms, but $Q\perp(-Q)$ has only the values $0$ and $2$ for the first form, and it has the value $1$ for the second
one. For symmetric bilinear forms the statement that corresponds to (3) is false if $2$ is not invertible: the form $\langle1\rangle$ on
$R$ is perfect, but $\langle1\rangle\perp\langle-1\rangle$ has the value $1$ at the pair $(e_1,e_1)$, while the polar form of $h_R$ has
the value $2f(w)$ at every pair of equal elements $(w,f)$.

(sec-examples-of-tensor-products-of-forms)=
## Examples

:::{prf:example} Tensor products and base change of forms
:label: ex-tensor-products-of-forms

1. For $a_1,\dots,a_m,b_1,\dots,b_n\in R$ the form $\langle a_1,\dots,a_m\rangle\otimes\langle b_1,\dots,b_n\rangle$ is the diagonal form
   with the coefficients $a_ib_j$. If $2$ is invertible, then

   $$
   \Bigl(\sum_ia_ix_i^2\Bigr)\otimes\Bigl(\sum_jb_jy_j^2\Bigr)=\sum_{i,j}a_ib_jz_{ij}^2 .
   $$

   If $Q$ and $Q'$ are quadratic forms with the signatures $(p,q)$ and $(p',q')$ on finite-dimensional vector spaces over an ordered field,
   then $Q\otimes Q'$ has the signature $(pp'+qq',\,pq'+qp')$.
1. Let $Q$ be the form $x_1x_2$ on $R^2$, and let $z_{ij}$ be the coordinates on $R^2\otimes R^2$ for the basis $(e_i\otimes e_j)$. The
   quadratic forms $q$ on $R^2\otimes R^2$ with $q(x\otimes y)=Q(x)Q(y)$ for all $x,y\in R^2$ are the forms

   $$
   q_t=z_{11}z_{22}+t(z_{11}z_{22}-z_{12}z_{21})\qquad(t\in R),
   $$

   and they are different for different $t$. The exchange of $x_1$ and $x_2$ is an isometry $s$ of $Q$, and $s\otimes\mathrm{id}$ preserves
   $q_t$ if and only if $2t=-1$. If $2$ is invertible, then $Q\otimes Q$ is this form $\frac12(z_{11}z_{22}+z_{12}z_{21})$. For the
   bilinear forms $A(x,y)=x_1y_2$ and $A'(x,y)=x_2y_1$ we have $Q=Q_A=Q_{A'}$, but $Q_{A\otimes A}=z_{11}z_{22}$ and
   $Q_{A\otimes A'}=z_{12}z_{21}$. The form $P_Q\otimes Q$ is $z_{11}z_{22}+z_{12}z_{21}$. If
   $R\neq\{0\}$, then no $q_t$ has the polar form $P_Q\otimes P_Q$.
1. Let $R=\mathbb{Z}/4$ and $M=\mathbb{Z}/2$. Then $Q(\bar x)=x^2$ is a quadratic form on $M$, and $B(\bar x,\bar y)=2xy$ is a perfect
   bilinear form on $M$. The only bilinear forms on $M$ are $0$ and $B$, so $Q$ is not $Q_A$ for any bilinear form $A$. The polar form of $Q$
   is $B$, but $Q\perp(-Q)$ is not isometric to $h_M$. The forms $B\otimes B$ on $M\otimes M\cong\mathbb{Z}/2$ and $B_S$ on
   $S\otimes M\cong\mathbb{Z}/2$, for $S=\mathbb{Z}/2$, are $0$. The form $Q_S$ is $x^2$ on $S$.
1. The form $2xy$ on $\mathbb{Z}$ is nondegenerate, and its base change to $\mathbb{Z}/2$ is $0$. Let $k$ be a field, let
   $R$ be the quotient of the polynomial ring $k[u,a_1,a_2,\dots]$ by the ideal generated by $u^na_n$ for $n\geq1$, and let $S=R[u^{-1}]$, a
   flat $R$-algebra. Let $M$ be free with the basis $e,e_1,e_2,\dots$, and let $B$ be the bilinear form with $B(e,e_n)=a_n$ and
   $B(e_n,e_n)=1$ for $n\geq1$, and with the value $0$ at all other pairs of basis elements. Then $B$ is left separating, and $B_S$ is not.
1. Let $R=\mathbb{Z}/2$. The bilinear forms $\langle1\rangle\perp\langle-1\rangle$ and $x_1y_2+x_2y_1$ on $R^2$ are symmetric and
   perfect, but they are not isometric; if $2$ is invertible in a ring, the two forms are isometric. The symmetric bilinear forms
   $x_1y_2+x_2y_1$ and $0$ on $R^2$ have the same quadratic form $0$, and $x_1x_2$ is not $Q_A$ for any symmetric bilinear form $A$. For
   $Q=x_1^2+x_1x_2+x_2^2$ on $R^2$, the form $Q\perp(-Q)$ is isometric to $h_{R^2}$.
:::

:::{prf:proof}
(1) The first statement is {prf:ref}`prop-rules-for-tensor-products-of-forms`(1): the Kronecker product of two diagonal matrices is
diagonal with the entries $a_ib_j$. The second one follows by {prf:ref}`thm-tensor-product-of-bilinear-and-quadratic-maps`(4). For the
signature we take orthogonal bases $(b_i)$ for $Q$ and $(b'_j)$ for $Q'$, which exist by
{prf:ref}`thm-diagonalisation-of-quadratic-forms`. By the second statement the elements $b_i\otimes b'_j$ form an orthogonal basis for
$Q\otimes Q'$, and $(Q\otimes Q')(b_i\otimes b'_j)=Q(b_i)Q'(b'_j)$. This is positive for $pp'+qq'$ pairs and negative for $pq'+qp'$ pairs,
by {prf:ref}`thm-sylvester-law-of-inertia` for $Q$ and $Q'$. The same theorem for $Q\otimes Q'$ gives the claim.

(2) The element $x\otimes y$ has the coordinates $z_{ij}=x_iy_j$, so $z_{11}z_{22}$ and $z_{12}z_{21}$ both have the value $x_1x_2y_1y_2$
there. Hence every $q_t$ has the required values, and different $t$ give different values at $z_{12}=z_{21}=1$, $z_{11}=z_{22}=0$.
Conversely let $q$ have these values. By {prf:ref}`prop-quadratic-and-bilinear-maps`(3) it is a linear combination of the products
$z_{ij}z_{kl}$. We have $q(e_i\otimes e_j)=0$, so no squares occur. The value at $e_i\otimes(e_1+e_2)$ is $0$, so the coefficients of
$z_{11}z_{12}$ and $z_{21}z_{22}$ are $0$, and in the same way those of $z_{11}z_{21}$ and $z_{12}z_{22}$. So
$q=cz_{11}z_{22}+dz_{12}z_{21}$, and the value at $(e_1+e_2)\otimes(e_1+e_2)$ gives $c+d=1$. This is $q_t$ for $t=-d$.

The map $s\otimes\mathrm{id}$ exchanges $z_{11}$ with $z_{21}$ and $z_{12}$ with $z_{22}$. So it takes
$q_t=(1+t)z_{11}z_{22}-tz_{12}z_{21}$ to $(1+t)z_{12}z_{21}-tz_{11}z_{22}$, and the two are equal if and only if $1+t=-t$. If $2$ is
invertible, then $Q\otimes Q$ is one of the forms $q_t$, and $s\otimes\mathrm{id}$ preserves it by
{prf:ref}`thm-tensor-product-of-bilinear-and-quadratic-maps`(3), so $t=-\frac12$. The value of $A\otimes A$ at $z$ and $z'$ is
$z_{11}z'_{22}$, and that of $A\otimes A'$ is $z_{12}z'_{21}$. The form $P_Q\otimes P_Q$ has the value $1$ at the pairs
$(e_1\otimes e_1,e_2\otimes e_2)$ and $(e_1\otimes e_2,e_2\otimes e_1)$, while the polar form of $q_t$ has the values $1+t$ and $-t$
there. From $1+t=1$ and $-t=1$ it follows that $1=0$ in $R$. The polar form of $z_{11}z_{22}+z_{12}z_{21}$ has the value $1$ at these two
pairs and $0$ at the other pairs of different elements $e_i\otimes e_j$, and so has $P_Q\otimes P_Q$. Both $z_{11}z_{22}+z_{12}z_{21}$ and
$P_Q\otimes Q$ are $0$ at the elements $e_i\otimes e_j$, so they are equal by {prf:ref}`prop-quadratic-and-bilinear-maps`(3).

(3) If $x$ is replaced by $x+2m$, then $x^2$ changes by $4(xm+m^2)$, so $Q$ is well defined with values in $\mathbb{Z}/4$. We have
$Q(a\bar x)=a^2Q(\bar x)$ and $P_Q(\bar x,\bar y)=2xy$. For a bilinear form $A$ on $M$ we have $2A(\bar1,\bar1)=0$, so $A(\bar1,\bar1)$ is
$0$ or $2$, and $A$ is $0$ or $B$. Since $Q(\bar1)=1$, we have $Q\neq Q_A$. In the same way the linear forms on $M$ are $0$ and
$\bar x\mapsto2x$, so $B$ is perfect. The form $h_M$ has only the values $0$ and $2$, but $Q\perp(-Q)$ has the value $1$. By
{prf:ref}`thm-tensor-product-universal-property` the module $M\otimes M$ is generated by $\bar1\otimes\bar1$, and the bilinear map
$(\bar x,\bar y)\mapsto\overline{xy}$ gives an isomorphism to $\mathbb{Z}/2$. We have
$(B\otimes B)(\bar1\otimes\bar1,\bar1\otimes\bar1)=2\cdot2=0$. The case of $S\otimes M$ is the same, with
$B_S(1\otimes\bar1,1\otimes\bar1)=2=0$ in $S$ and $Q_S(1\otimes\bar1)=1$.

(4) The first statement follows from $2xy=0$ in $\mathbb{Z}/2$. The ring $S$ is a flat $R$-module by
{prf:ref}`prop-localisation-flat`. The ideal is generated by monomials, so the residue classes of the monomials that are not
divisible by any $u^na_n$ form a basis of the vector space $R$ over $k$. Let $r\in R$ with $ra_n=0$ for all large $n$. We claim that
$r=0$. Otherwise let $u^jg$ be a monomial of $r$, where $g$ is a monomial in the variables $a_i$, and let $n$ be large and $n>j$.
Multiplication by $a_n$ takes different monomials to different monomials. So $u^jga_n$ is divisible by $u^ia_i$ for some $i\geq1$, and
since $u^jg$ is not, $i=n$. Hence $j\geq n$, a contradiction.

Let $x=re+\sum_nr_ne_n$ with $B(x,\,\cdot\,)=0$. Then $0=B(x,e_n)=ra_n+r_n$ for all $n$. Since $r_n=0$ for all large $n$, we get $r=0$ by
the claim, and then $r_n=0$ for all $n$. So $B$ is left separating. In $S$ we have $a_n=u^{-n}u^na_n=0$. So $B_S(1\otimes e,\,\cdot\,)=0$.
The homomorphism from $R$ to $k[u,u^{-1}]$ with $u\mapsto u$ and $a_n\mapsto0$ extends to $S$, so $S\neq\{0\}$. By
{prf:ref}`prop-extension-of-scalars`(1) the element $1\otimes e$ belongs to a basis of $S\otimes M$, so it is not $0$.

(5) Both matrices have the determinant $1$ in $\mathbb{Z}/2$, so the forms are perfect by
{prf:ref}`prop-matrices-of-sesquilinear-forms`(3). The second form is alternating and the first one is not, so they are not
isometric. If $2$ is invertible in a ring, then the quadratic form $x_1^2-x_2^2$ is $2w_1w_2$ with $w_1=x_1+x_2$ and
$w_2=\frac12(x_1-x_2)$. The matrix with the rows $(1,1)$ and $(\frac12,-\frac12)$ has the determinant $-1$, so $w_1$ and $w_2$ are
coordinates. The form $2w_1w_2$ is the quadratic form of the symmetric bilinear form $w_1w_2'+w_2w_1'$. So the two bilinear forms are
isometric by {prf:ref}`prop-quadratic-and-bilinear-maps`(5). Over $\mathbb{Z}/2$ the form $x_1y_2+x_2y_1$ is alternating. If $A$ is
a symmetric bilinear form on $R^2$, then $Q_A(e_1+e_2)=A(e_1,e_1)+A(e_2,e_2)=Q_A(e_1)+Q_A(e_2)$, while $x_1x_2$ is $1$ at $e_1+e_2$ and
$0$ at $e_1$ and $e_2$. The polar form of $x_1^2+x_1x_2+x_2^2$ is $x_1y_2+x_2y_1$, which is perfect, so the last statement is
{prf:ref}`thm-form-on-a-module-and-its-dual`(3).
:::

% history

Stephanos defines in 1900 the conjunction of two bilinear forms, whose matrix consists of all products of a coefficient of the first form
and a coefficient of the second one, and he derives the formula for its determinant, which he attributes to Kronecker (Nos. 7 and 9, pp. 82–85 of {cite}`Stephanos1900`). This is the tensor product of {prf:ref}`prop-rules-for-tensor-products-of-forms`(1). For quadratic
forms over a field in which $2\neq0$, Witt defines in 1937 the sum of two forms in independent variables and the product of two diagonal
forms. He shows that the sum of a form and its negative is a sum of forms $x^2-y^2$, and that the classes of forms modulo such sums form a
ring (Section I, pp. 34–35 of {cite}`Witt1937Quadratische`).

Roby considers quadratic maps between modules over any commutative ring. He shows that they are the same as homogeneous polynomial laws of
degree $2$, and such a law contains the extensions of the map to all commutative algebras
(Chapitre II, Proposition II.1, pp. 236–238 of {cite}`Roby1963`). In lectures of 1965 and 1966 Bass treats bilinear and quadratic forms on
modules over any commutative ring, where a quadratic form is by definition of the form $Q_B$. He introduces the form $h_M$, proves
{prf:ref}`thm-form-on-a-module-and-its-dual`(3) for reflexive modules, and defines the tensor product of a symmetric bilinear form and a
quadratic form. His reason for this product is that the form $x^2$ on $R$ has the polar form $2xy$, which is perfect only if $2$ is
invertible; the bilinear form $\langle1\rangle$ is perfect over every ring, and it is a unit for the new product
(Chapter 5, Sections 1 and 2, pp. 107–115 of {cite}`Bass1967Lectures`).

The memoir of Micali and Revoy of 1979 treats quadratic maps from a module to another one. It contains the base change and the two tensor
products of {prf:ref}`thm-tensor-product-of-bilinear-and-quadratic-maps` for arbitrary modules. As on this page, the map is first
constructed for free modules and then shown to be defined on the quotients
(Théorèmes 1.3.3, 1.5.1, and 1.5.7, pp. 15–21 of {cite}`MicaliRevoy1979`). It also treats forms on $M\oplus\operatorname{Hom}(M,N)$ with values
in $N$ (Sections 1.7 and 1.9, pp. 26–27 and 32–34 of {cite}`MicaliRevoy1979`), and Proposition 1.9.3 there is
{prf:ref}`thm-form-on-a-module-and-its-dual`(3) for such maps, if the multiplication by $2$ is bijective on $N$ or $M$ is projective.

The book of Elman, Karpenko, and Merkurjev treats symmetric bilinear and quadratic forms over fields of any characteristic, with the
action of the bilinear forms on the quadratic forms (Section 1, p. 13, Section 2, p. 19, and Section 8, p. 51 of {cite}`ElmanKarpenkoMerkurjev2008`). Voight defines quadratic maps over rings with values in modules, for the use with quaternion algebras
(Definition 9.7.1, pp. 144–145 of {cite}`Voight2021`). Several statements in {prf:ref}`ex-tensor-products-of-forms` are exercises in the
notes of Conrad (Exercises 8.3, 8.6, and 8.8, pp. 61–62 of {cite}`ConradBilinearForms`). For items (1), (2), and (5) of
{prf:ref}`thm-nondegenerate-tensor-products-of-forms`, where the modules need not be finitely generated, and for the examples over
$\mathbb{Z}/4$ and with a flat extension no source was found; the proofs were written for this page. The volume of Bass consists of
published lecture notes, and the notes of Conrad have not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. Quadratic maps, their polar
maps, and the relation to bilinear maps are in `QuadraticForm/Basic.lean` (by Anne Baanen, Kexing Ying, and Eric Wieser) and in
`QuadraticForm/Basis.lean` (by Eric Wieser). The following files are also by Eric Wieser: orthogonal sums are in
`QuadraticForm/Prod.lean`, the form on a module and its dual is in `QuadraticForm/Dual.lean`, and tensor products are
in `BilinearForm/TensorProduct.lean`, `QuadraticForm/TensorProduct.lean`, and
`QuadraticForm/TensorProduct/Isometries.lean`. The tensor product and the base change of quadratic maps are defined there only
if $2$ is invertible in $R$. The category of quadratic modules, with its monoidal structure if $2$ is invertible, is in the directory
`QuadraticForm/QuadraticModuleCat` (by Eric Wieser). Tau Ceti (by the Tau Ceti contributors) has further results in the
directory `TauCeti/LinearAlgebra`: nondegenerate tensor products for free modules, and nondegenerate base changes for free
algebras and for localisations, in the folder `BilinearForm`, and the base change of a quadratic form on a free module, without
a hypothesis on $2$, in `QuadraticForm/FreeBaseChange.lean`. The file
`TauCeti/Algebra/Algebra/Frobenius/Coalgebra/Transport.lean` treats perfect forms $\varepsilon(xy)$ on algebras that are
finitely generated and projective as modules, with their tensor products and base changes. The tensor product of a symmetric bilinear map
with a quadratic map without a hypothesis on $2$ was not found in either library.
