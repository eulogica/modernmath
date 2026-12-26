(sec-finite-group-representations)=
# Representations of finite groups

A representation of a finite group is an action of the group on a vector space by invertible linear maps.
A subspace preserved by the action gives two more representations, one on the subspace and one on the quotient.

For example, over a field $k$ let a generator of the cyclic group of order three send the basis vectors $e_1$, $e_2$, and $e_3$ of $k^3$ to
$e_2$, $e_3$, and $e_1$, respectively. The vector $e_1+e_2+e_3$ is fixed. In the quotient by its span, the images of $e_1$ and $e_2$
form a basis, and the generator sends them to the images of $e_2$ and $-e_1-e_2$.

This page contains the following statements.

* {prf:ref}`def-subquotient-group-representations` describes the actions on a stable subspace and on the quotient.
* {prf:ref}`prop-subrepresentations-group-algebra` identifies stable subspaces with submodules over the group algebra.
* {prf:ref}`prop-intertwiner-kernel-image` gives two sources of stable subspaces, the kernel and the image of an intertwiner.
* {prf:ref}`def-permutation-and-regular-representations` constructs the permutation and regular representations.
* {prf:ref}`prop-regular-representation-evaluation` identifies intertwiners out of the regular representation by their value on one vector.
* {prf:ref}`def-dual-group-representation` gives the action on the dual space.
* {prf:ref}`prop-representation-dual-tensor-hom` identifies a tensor product with the space of linear maps, with its group action.
* {prf:ref}`prop-finite-group-invariant-projection` projects onto the invariant vectors by averaging.

We write $gv=\rho_V(g)v$ for the action of $g$ on a vector $v$ in a representation $V$ of a finite group $G$ over a field $k$.
Thus $V$ is a left $kG$-module ({prf:ref}`def-g-module` and {prf:ref}`rem-representations-modules`).
We call the $G$-equivariant linear maps $V\to W$ *intertwiners* and write $\operatorname{Hom}_G(V,W)$ for their space.
We allow arbitrary dimensions unless otherwise stated.

:::{prf:definition} Subrepresentations and quotient representations
:label: def-subquotient-group-representations

Let $V$ be a representation of a finite group $G$ over a field $k$. A *subrepresentation* of $V$ is a subspace
$U\subseteq V$ stable under every $g\in G$, with the restricted action. The *quotient representation* on $V/U$ has action

$$
g(v+U)=gv+U.
$$
Indeed, if $v-v'\in U$, then $gv-gv'=g(v-v')\in U$. The action laws and linearity on both spaces follow from those on $V$.
:::

For unitary representations one takes closed invariant subspaces ({prf:ref}`def-unitary-representation`).

:::{prf:proposition} Subrepresentations and group-algebra submodules
:label: prop-subrepresentations-group-algebra

Let $G$ be a finite group, $k$ a field, and $V$ a representation of $G$ over $k$. The subrepresentations of $V$ and the
$kG$-submodules of $V$ correspond by keeping the same underlying subsets. This correspondence preserves inclusion in both directions.
:::

:::{prf:proof}

If $U$ is a subrepresentation, $u\in U$, and $\sum_{g\in G}a_g g\in kG$, then $\sum_{g\in G}a_g(gu)$ belongs to $U$.
Conversely, a $kG$-submodule is stable under the scalars $a1_G$ and the basis elements $g$ of $kG$, so it is a stable
$k$-subspace. The correspondence is the identity on the underlying subsets, so it preserves and reflects inclusion.
:::

:::{prf:proposition} Kernels and images of intertwiners
:label: prop-intertwiner-kernel-image

Let $V$ and $W$ be representations of a finite group $G$ over a field $k$. If $T\colon V\to W$ is an intertwiner, then
$\ker T$ is a subrepresentation of $V$ and $T(V)$ is a subrepresentation of $W$.
:::

:::{prf:proof}

For $g\in G$ and $v\in\ker T$ we have $T(gv)=gT(v)=0$. For $v\in V$ we have $gT(v)=T(gv)\in T(V)$.
:::

:::{prf:definition} Permutation and regular representations
:label: def-permutation-and-regular-representations

Let a finite group $G$ act on a finite set $X$, and let $k$ be a field. Write $k[X]$ for the vector space over $k$ with
basis $(e_x)_{x\in X}$. The *permutation representation* on $k[X]$ is given by

$$
ge_x=e_{gx}.
$$
These formulas extend linearly and give an action since $1e_x=e_x$ and $g(he_x)=(gh)e_x$ for every $x$.
For $X=\varnothing$ this is the representation on the zero space.
For $X=G$ with left multiplication it is the *left regular representation*. Identifying $e_g$ with $g$ in the group
algebra $kG$ gives the action by left multiplication on $kG$.
:::

:::{prf:proposition} Intertwiners out of the regular representation
:label: prop-regular-representation-evaluation

Let $V$ be a representation of a finite group $G$ over a field $k$. Evaluation at $e_1$ gives a linear isomorphism

$$
\operatorname{Hom}_G(kG,V)\longrightarrow V,\qquad T\longmapsto T(e_1).
$$
Its inverse sends $v\in V$ to the linear map $T_v$ with $T_v(e_g)=gv$ for every $g\in G$.
:::

:::{prf:proof}

Evaluation is linear. The values on the basis determine $T_v$ by {prf:ref}`prop-linear-maps-on-a-basis`.
Since $T_v(he_g)=(hg)v=hT_v(e_g)$, it is an intertwiner, and $T_v(e_1)=v$. Conversely, an intertwiner $T$
satisfies $T(e_g)=T(ge_1)=gT(e_1)$ for all $g$, so $T=T_{T(e_1)}$.
:::

:::{prf:definition} Dual representation
:label: def-dual-group-representation

Let $V$ be a representation of a finite group $G$ over a field $k$. Its *dual representation* is the action on
the algebraic dual $V^*=\operatorname{Hom}_k(V,k)$ given by

$$
(gf)(v)=f(g^{-1}v).
$$
This is the action on the space of linear maps of {prf:ref}`def-g-module` with the trivial action on $k$.
:::

The same formula on continuous linear functionals gives the dual action in {prf:ref}`prop-invariant-functionals-projection`.

:::{prf:proposition} The equivariant tensor–Hom isomorphism
:label: prop-representation-dual-tensor-hom

Let $V$ and $W$ be finite-dimensional representations of a finite group $G$ over a field $k$. The isomorphism

$$
\theta\colon V^*\otimes_k W\longrightarrow\operatorname{Hom}_k(V,W),\qquad
\theta(f\otimes w)(v)=f(v)w,
$$
is equivariant for the diagonal action on the tensor product and the action $(gT)(v)=gT(g^{-1}v)$ on the space of linear maps.
:::

:::{prf:proof}

{prf:ref}`prop-linear-maps-as-tensors`(1) gives the linear isomorphism. On a pure tensor we have

$$
\theta(gf\otimes gw)(v)=f(g^{-1}v)gw=g\bigl(\theta(f\otimes w)(g^{-1}v)\bigr).
$$
The equality extends to the tensor product since the pure tensors span it.
:::

:::{prf:proposition} Averaging onto the invariant vectors
:label: prop-finite-group-invariant-projection

Let $G$ be a finite group and $k$ a field in which $|G|$ is invertible. For any representation $V$ of $G$ over $k$, the map

$$
P_V\colon V\longrightarrow V,\qquad P_V(v)=\frac{1}{|G|}\sum_{g\in G}gv
$$
is a projection onto $V^G$. That is, $P_V^2=P_V$ and $P_V(V)=V^G$.
:::

:::{prf:proof}

The map $P_V$ is linear as a sum of linear maps multiplied by a scalar. For $h\in G$, left multiplication by $h$ permutes $G$, so

$$
hP_V(v)=\frac{1}{|G|}\sum_{g\in G}(hg)v=P_V(v).
$$
Thus $P_V(v)\in V^G$. For $v\in V^G$ every summand is $v$, so $P_V(v)=v$. This proves both assertions.
:::

% history

In 1905 Schur proved that every irreducible complex representation of a finite group is equivalent to a constituent of the
regular representation, and that the multiplicity of each constituent equals its degree. He worked with the matrix of
the regular representation, which he called the *regular group matrix*
(Section 4, pp. 421–423 of {cite}`Schur1905`).

The description by modules over the group algebra follows Etingof, Golberg, Hensel, Liu, Schwendner, Vaintrob,
and Yudovina (Section 2.3, pp. 10–14, Section 2.5, p. 16, and Chapter 4, p. 61 of {cite}`EtingofEtAl2011`).
They use the dual and the tensor product to calculate the dimension of a space of intertwiners by taking the
trace of a projection onto invariant vectors (Section 4.4 and proof of Theorem 4.5.1, pp. 67–68 of {cite}`EtingofEtAl2011`).
In that calculation the representations are complex. For the projection in {prf:ref}`prop-finite-group-invariant-projection`
it suffices that the order of the group be invertible in the field.

% formalisation-note

The statements are formalised in Mathlib in the directory `Mathlib/RepresentationTheory`.
In `Subrepresentation.lean` the FLT Project gives the subrepresentation and quotient constructions and the
correspondence with submodules. The permutation and regular actions, evaluation at the identity, and the dual action
are in `Action.lean` by Yunzhou Xie, `Basic.lean` by Antoine Labelle, and `Equiv.lean` by Edison Xie.

Stepan Nesterov and Edison Xie give the kernel and image constructions and the tensor–Hom isomorphism in
`Intertwining.lean`. Kim Morrison gives the isomorphism in the category of finite-dimensional representations
in `FDRep.lean`. Antoine Labelle proves the projection formula in `Invariants.lean` over a commutative
ring in which the group order is invertible. The links omit the opening example.
