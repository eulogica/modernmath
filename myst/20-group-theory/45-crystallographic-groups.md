(sec-crystallographic-groups)=
# Crystallographic groups

A crystallographic group is a discrete group of isometries of a Euclidean space such that the images of some bounded set under the elements
of the group cover the whole space. An example is the group of all isometries of the plane that map the set of the points with integral
coordinates onto itself. It contains the translations by integral vectors and the rotation by a right angle about the origin.

By Bieberbach's first theorem the translations in a crystallographic group of a space of dimension $n$ form a normal subgroup $L$ that is
isomorphic to $\mathbb{Z}^n$, and it contains the translations by $n$ linearly independent vectors. The quotient $G$ by this subgroup is
called the point group. It is finite, and it acts faithfully on $L$ by orthogonal maps. Conversely, every extension of a finite group by
$\mathbb{Z}^n$ with a faithful action is isomorphic to a crystallographic group. So crystallographic groups are finitely generated virtually
abelian groups that are described in geometric terms, and an isomorphism between two of them is always the conjugation by an affine map. A
crystallographic group acts freely on the Euclidean space if and only if it is torsion-free. Its orbit space is then a compact manifold.

This page contains, as its main results, the three theorems of Bieberbach: the existence of a lattice of translations
({prf:ref}`thm-bieberbach-first`), the theorem that isomorphisms are conjugations by affine maps ({prf:ref}`thm-bieberbach-second`), and the
finiteness of the number of isomorphism classes in each dimension ({prf:ref}`thm-bieberbach-third`). The other main results are the
characterisation of crystallographic groups among all groups ({prf:ref}`prop-abstract-crystallographic-groups`) and a construction of
torsion-free crystallographic groups. For every action of a finite group $Q$ on a free abelian group $A$ of finite rank it gives a
torsion-free extension of $Q$ by a free abelian group that contains $A$ as a direct summand ({prf:ref}`thm-torsion-free-crystallographic`).

It also contains the definitions of crystallographic groups, of their translation lattices, and of their point groups
({prf:ref}`def-crystallographic-group`); criteria for discreteness and compactness ({prf:ref}`lem-groups-of-euclidean-isometries`) and for
lattices ({prf:ref}`lem-lattice-criteria`); invariant inner products for finite groups ({prf:ref}`prop-finite-orthogonal-lattice`); the
properties of a group of isometries whose translations form a lattice ({prf:ref}`prop-translation-lattice-criterion`); an estimate for the
linear parts of isometries ({prf:ref}`lem-small-linear-parts`); the crystallographic group of an extension with a faithful action
({prf:ref}`prop-faithful-extension-crystallographic`); the description of the crystallographic groups with a given lattice and a given point
group ({prf:ref}`prop-crystallographic-crossed-homomorphisms`); examples in the dimensions $1$ and $2$
({prf:ref}`ex-crystallographic-low-dimension`); criteria for torsion-free extensions ({prf:ref}`prop-torsion-in-extension`) and for free
actions ({prf:ref}`prop-crystallographic-fixed-points`); a torsion-free group in dimension $3$ with a finite abelianisation
({prf:ref}`ex-torsion-free-dimension-three`); the theorem that every finite group is the point group of a torsion-free crystallographic
group ({prf:ref}`cor-finite-point-groups`); and an example of this construction ({prf:ref}`ex-klein-bottle-construction`).

**Conventions.** A *Euclidean vector space* is a real inner product space $E$ of finite dimension $n\ge0$. We write $\langle x,y\rangle$ for
the inner product and $|x|$ for the norm. As an affine space over itself, $E$ is a Euclidean affine space. The identity of a group is $1$,
and $C_m$ is a cyclic group of order $m$. For a group $Q$ and a $\mathbb{Z}Q$-module $A$ we use the notation of [](#sec-group-extensions).
In particular $A\rtimes Q$ is the set $A\times Q$ with the multiplication $(x,q)(y,t)=(x+qy,qt)$, and $x\in A$ is identified with $(x,1)$.
The action of $Q$ on $A$ is *faithful* if $1$ is the only element $q\in Q$ with $qx=x$ for all $x\in A$. If $A$ is a free abelian group with
a finite basis, $A_{\mathbb{R}}=\mathbb{R}\otimes_{\mathbb{Z}}A$ denotes the real vector space with the same basis. We regard $A$ as a
subgroup of $A_{\mathbb{R}}$. Every homomorphism $A\to A'$ of free abelian groups of finite rank extends to exactly one linear map
$A_{\mathbb{R}}\to A'_{\mathbb{R}}$. A group is *torsion-free* if $1$ is its only element of finite order.

(sec-groups-of-euclidean-isometries)=
## Groups of isometries of a Euclidean space

:::{prf:definition} Crystallographic groups
:label: def-crystallographic-group

Let $E$ be a Euclidean vector space of dimension $n\ge0$, that is, a real inner product space of dimension $n$. Let $\operatorname{O}(E)$ be
the group of the linear maps $g\colon E\to E$ with $|gx|=|x|$ for all $x\in E$. For $v\in E$ and $g\in\operatorname{O}(E)$ let $(v,g)$
denote the isometry

$$
(v,g)\colon E\to E,\qquad x\mapsto gx+v.
$$

By {prf:ref}`thm-isometric-maps-affine` every isometry of $E$ has this form for exactly one pair $(v,g)$. The element $g$ is its *linear
part*. The composition is $(v,g)(w,h)=(v+gw,gh)$. So the group of the isometries of $E$ is
$\operatorname{Isom}(E)=E\rtimes\operatorname{O}(E)$, and the translation by $v$ is $(v,1)$.

Let $\Gamma$ be a subgroup of $\operatorname{Isom}(E)$. The *translation subgroup* and the *point group* of $\Gamma$ are

$$
\begin{aligned}
L(\Gamma)&=\{l\in E:(l,1)\in\Gamma\},\\
G(\Gamma)&=\{g\in\operatorname{O}(E):(v,g)\in\Gamma\text{ for some }v\in E\}.
\end{aligned}
$$

The group $\Gamma$ is an *$n$-dimensional crystallographic group*, or *space group*, if its action on $E$ is properly discontinuous and the
orbit space $\Gamma\backslash E$ with the quotient topology is compact. In this case $L(\Gamma)$ is also called the *translation lattice* of
$\Gamma$.
:::

The last name is justified by {prf:ref}`thm-bieberbach-first` below, which shows that $L(\Gamma)$ is a lattice in $E$. An orthonormal basis
identifies $E$ with $\mathbb{R}^n$ and $\operatorname{O}(E)$ with the group of the orthogonal matrices. For $n=0$ the trivial group is a
crystallographic group, and it is the only one.

:::{prf:lemma} Translation parts
:label: lem-groups-of-euclidean-isometries

Let $\Gamma$ be a subgroup of $\operatorname{Isom}(E)$ for a Euclidean vector space $E$, and let $L=L(\Gamma)$ and $G=G(\Gamma)$.

1. We have $(v,g)(l,1)(v,g)^{-1}=(gl,1)$ for $(v,g)\in\operatorname{Isom}(E)$ and $l\in E$. So $gL=L$ for all $g\in G$, and with the maps
   $l\mapsto(l,1)$ and $(v,g)\mapsto g$ the group $\Gamma$ is an extension of $G$ by the $\mathbb{Z}G$-module $L$.
1. The following conditions are equivalent: the action of $\Gamma$ on $E$ is properly discontinuous; for every real number $R\ge0$ there are
   only finitely many elements $(v,g)\in\Gamma$ with $|v|\le R$; the group $\Gamma$ is a discrete subspace of $E\times\operatorname{O}(E)$,
   where $\operatorname{O}(E)$ has the topology of the operator norm.
1. The orbit space $\Gamma\backslash E$ is compact if and only if there is a real number $R\ge0$ such that for every $x\in E$ there is an
   element $(v,g)\in\Gamma$ with $|x-v|\le R$.
1. Let $\Delta$ be a subgroup of finite index in $\Gamma$. Then $\Delta$ is a crystallographic group if and only if $\Gamma$ is one.
:::

:::{prf:proof}
By {prf:ref}`prop-finite-orthonormal-bases`(1) and {prf:ref}`thm-heine-borel`(3) a subset of $E$ is compact if and only if it is closed and
bounded. This also holds for $n=0$. Note that $(v,g)$ maps $0$ to $v$.

(1) The first formula is the computation $(v,g)(l,1)=(v+gl,g)=(gl,1)(v,g)$. For $(v,g)\in\Gamma$ and $l\in L$ it gives $gl\in L$, and the
same holds for $(v,g)^{-1}$, whose linear part is $g^{-1}$. So $gL=L$. The map $(v,g)\mapsto g$ is a homomorphism from $\Gamma$ onto $G$
with the kernel $\{(l,1):l\in L\}$.

(2) Let the action be properly discontinuous, and let $B$ be the closed ball with the centre $0$ and the radius $R$. If $(v,g)\in\Gamma$ and
$|v|\le R$, then $v$ belongs to $(v,g)B\cap B$. So there are only finitely many such elements. Conversely, suppose that the second condition
holds, and let $K$ be a compact subset of $E$. It is contained in a ball with the centre $0$ and a radius $R$. If $(v,g)\in\Gamma$ and
$gx+v\in K$ for some $x\in K$, then $|v|\le|gx+v|+|gx|\le2R$. So there are only finitely many such elements, and the action is properly
discontinuous.

The space $\operatorname{End}(E)$ of the linear maps from $E$ to $E$ is a normed space of finite dimension, and $\operatorname{O}(E)$ is the
set of all $g$ with $g^*g=1$, where $g^*$ is the adjoint map. This set is closed and bounded, so it is compact by
{prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`thm-heine-borel`. The multiplication $(v,g)(w,h)=(v+gw,gh)$ and the inversion
$(v,g)^{-1}=(-g^*v,g^*)$ are continuous on $E\times\operatorname{O}(E)$. So $\operatorname{Isom}(E)$ is a Hausdorff topological group. If
$\Gamma$ is discrete, then the intersection of $\Gamma$ with the compact set $\{(v,g):|v|\le R\}$ is finite by
{prf:ref}`prop-discrete-subgroup-translations`. Conversely, suppose that the second condition holds. The open neighbourhood
$\{(v,g):|v|<1\}$ of the identity contains only finitely many elements of $\Gamma$. So $1$ has a neighbourhood that contains no other
element of $\Gamma$. Hence $\{1\}$ is open in $\Gamma$, and $\Gamma$ is discrete, since left multiplications are homeomorphisms.

(3) Let $p\colon E\to\Gamma\backslash E$ be the projection. It is continuous and open by {prf:ref}`prop-properly-discontinuous-quotient`(1).
If $\Gamma\backslash E$ is compact, it is covered by finitely many of the open sets $p(\{x:|x|<k\})$ with $k\ge1$, and these sets increase
with $k$. So there is a $k$ such that every $x\in E$ is equal to $gy+v$ with $(v,g)\in\Gamma$ and $|y|<k$. Then $|x-v|<k$. Conversely, let
$R$ be as in the condition, and let $x\in E$. Let $(v,g)\in\Gamma$ with $|x-v|\le R$, and let $y=g^{-1}(x-v)$. Then $|y|\le R$, and $x$ is
the image of $y$ under $(v,g)$. So $\Gamma\backslash E$ is the image under $p$ of a compact ball.

(4) By {prf:ref}`prop-properly-discontinuous-subgroups`(2) the action of $\Delta$ is properly discontinuous if and only if the action of
$\Gamma$ is. If $\Delta$ satisfies the condition in (3), then so does $\Gamma$. Conversely, let $\Gamma$ satisfy it with the number $R$, and
let $\Gamma$ be the union of the cosets $\Delta\gamma_1,\dots,\Delta\gamma_k$ with $\gamma_i=(v_i,g_i)$. Let $x\in E$. There are
$\delta=(w,h)\in\Delta$ and an index $i$ such that the point $\delta\gamma_i(0)=\delta(v_i)=w+hv_i$ has distance at most $R$ from $x$. Then
$|x-w|\le R+|v_i|$. So $\Delta$ satisfies the condition with $R+\max_i|v_i|$.
:::

A *lattice* in $E$ is a subgroup of the additive group $E$ that is generated by a basis of the real vector space $E$, as in
{prf:ref}`def-dual-lattice` for the ring $\mathbb{Z}$.

:::{prf:lemma} Lattices
:label: lem-lattice-criteria

Let $E$ be a Euclidean vector space of dimension $n\ge0$, and let $L$ be a subgroup of the additive group $E$. The following conditions are
equivalent:

- (a) $L$ is a lattice in $E$;
- (b) for every real number $R\ge0$ there are only finitely many $l\in L$ with $|l|\le R$, and $L$ spans the vector space $E$;
- (c) for every real number $R\ge0$ there are only finitely many $l\in L$ with $|l|\le R$, and there is a real number $R_0\ge0$ such that
  every point of $E$ has distance at most $R_0$ from an element of $L$.

In this case $L$ is a free abelian group of rank $n$, every basis of the abelian group $L$ is a basis of the vector space $E$, and every
subgroup of finite index in $L$ is a lattice in $E$.
:::

:::{prf:proof}
*(a) implies (c).* Let $L$ be generated by the basis $b_1,\dots,b_n$ of $E$. By {prf:ref}`thm-finite-dimensional-norms` the norm
$\max_i|x_i|$ of $x=\sum_ix_ib_i$ is equivalent to $|x|$. So every ball contains only finitely many vectors with integral coordinates $x_i$.
If $k_i$ is the largest integer with $k_i\le x_i$, then $\bigl|x-\sum_ik_ib_i\bigr|\le\sum_i|b_i|$.

*(c) implies (b).* Let $W$ be the subspace of $E$ that is spanned by $L$. If $W\ne E$, there is a vector $u$ with $|u|=1$ that is orthogonal
to $W$, by {prf:ref}`prop-finite-orthonormal-bases`(3). For $t>0$ and $l\in L$ we have $|tu-l|^2=t^2+|l|^2\ge t^2$. For $t>R_0$ this
contradicts (c).

*(b) implies (a).* The group $L$ contains a basis $b_1,\dots,b_n$ of $E$. Let $M$ be the subgroup generated by it. Every coset of $M$ in $L$
contains an element $\sum_it_ib_i$ with $0\le t_i<1$ for all $i$. These elements belong to a ball, so there are only finitely many of them
in $L$. So $M$ has a finite index $m$ in $L$, and $mL\subseteq M$. Since $E$ is a vector space, $l\mapsto ml$ is an isomorphism from $L$
onto a subgroup of the free abelian group $M$. By {prf:ref}`thm-submodules-of-free-modules-over-pid`(1) the group $L$ has a basis with $k\le
n$ elements. They span $E$. So $k=n$, and they form a basis of $E$.

This also proves that $L$ is free abelian of rank $n$. Every other basis of $L$ has $n$ elements by
{prf:ref}`prop-bases-of-free-modules`(1), and it spans $E$. So it is a basis of $E$. Let $M$ be a subgroup of finite index $m$ in $L$. Then
$mL\subseteq M$. So $M$ spans $E$, and $M$ satisfies (b).
:::

:::{prf:proposition} Finite groups and lattices
:label: prop-finite-orthogonal-lattice

1. Let a finite group $Q$ act by linear maps on a real vector space $V$ of finite dimension. There is an inner product on $V$ with $\langle
   qx,qy\rangle=\langle x,y\rangle$ for all $q\in Q$ and $x,y\in V$. In particular, let $A$ be a $\mathbb{Z}Q$-module that is a free abelian
   group of finite rank. There is an inner product on $A_{\mathbb{R}}=\mathbb{R}\otimes_{\mathbb{Z}}A$ for which $Q$ acts by orthogonal
   maps, and $A$ is a lattice in this Euclidean vector space.
1. Let $L$ be a lattice in a Euclidean vector space $E$. The group $\operatorname{O}(L)=\{g\in\operatorname{O}(E):gL=L\}$ is finite, and it
   acts faithfully on $L$.
:::

:::{prf:proof}
(1) Let $(\ ,\,)$ be an inner product on $V$, for instance the standard one for a basis of $V$. Then $\langle x,y\rangle=\sum_{t\in
Q}(tx,ty)$ is an inner product, and $\langle qx,qy\rangle=\sum_{t\in Q}(tqx,tqy)=\langle x,y\rangle$, because $tq$ runs through $Q$ if $t$
does. For the second claim let $V=A_{\mathbb{R}}$. A basis of the abelian group $A$ is a basis of the vector space $A_{\mathbb{R}}$, so $A$
is a lattice.

(2) Let $b_1,\dots,b_n$ be a basis of $E$ that generates $L$, and let $R=\max_i|b_i|$, with $R=0$ if $n=0$. An element
$g\in\operatorname{O}(L)$ is determined by the vectors $gb_1,\dots,gb_n$, which belong to the set $\{l\in L:|l|\le R\}$. This set is finite
by {prf:ref}`lem-lattice-criteria`. So $\operatorname{O}(L)$ is finite. If $gl=l$ for all $l\in L$, then $g=1$, because $L$ spans $E$.
:::

:::{prf:proposition} Groups whose translations form a lattice
:label: prop-translation-lattice-criterion

Let $E$ be a Euclidean vector space, and let $\Gamma$ be a subgroup of $\operatorname{Isom}(E)$ whose translation subgroup $L=L(\Gamma)$ is
a lattice in $E$. Let $T=\{(l,1):l\in L\}$.

1. The group $\Gamma$ is crystallographic. Its point group is finite and acts faithfully on $L$.
1. The group $T$ is equal to its centraliser $\{\gamma\in\Gamma:\gamma\tau=\tau\gamma\text{ for all }\tau\in T\}$. It contains every abelian
   normal subgroup and every abelian subgroup of finite index in $\Gamma$.
1. The only finite normal subgroup of $\Gamma$ is $\{1\}$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-groups-of-euclidean-isometries`(1) the point group $G$ is contained in the group $\operatorname{O}(L)$ of
{prf:ref}`prop-finite-orthogonal-lattice`(2). So it is finite and acts faithfully on $L$, and $T$ has finite index in $\Gamma$. By
{prf:ref}`lem-lattice-criteria` the lattice $L$ satisfies the condition (c) there. So $T$ is crystallographic by
{prf:ref}`lem-groups-of-euclidean-isometries`(2) and (3), and $\Gamma$ is crystallographic by
{prf:ref}`lem-groups-of-euclidean-isometries`(4).

(2) By {prf:ref}`lem-groups-of-euclidean-isometries`(1) an element $(v,g)\in\Gamma$ commutes with $(l,1)$ if and only if $gl=l$. If this
holds for all $l$ in a set that spans $E$, then $g=1$ and $(v,g)\in T$. So $T$ is its own centraliser. Let $N$ be an abelian subgroup of
finite index in $\Gamma$. Then $\{l\in L:(l,1)\in N\}$ has finite index in $L$, and it spans $E$ by {prf:ref}`lem-lattice-criteria`. All
elements of $N$ commute with the elements $(l,1)$ of $N$. So $N\subseteq T$.

Now let $N$ be an abelian normal subgroup of $\Gamma$, let $(v,g)\in N$, and let $l\in L$. Then

$$
(l,1)(v,g)(l,1)^{-1}(v,g)^{-1}=(l+v-gl,g)(v,g)^{-1}=(l-gl,1)
$$

belongs to $N$. So it commutes with $(v,g)$, and $g(l-gl)=l-gl$. This means that $(1-g)^2l=0$. Since $g$ is orthogonal, the adjoint of $1-g$
is $1-g^{-1}=-g^{-1}(1-g)$. Hence

$$
|(1-g)l|^2=\langle(1-g^{-1})(1-g)l,l\rangle=-\langle g^{-1}(1-g)^2l,l\rangle=0.
$$

So $gl=l$ for all $l\in L$. Hence $g=1$, and $(v,g)\in T$.

(3) Let $N$ be a finite normal subgroup of $\Gamma$. For $x\in N$ and $\tau\in T$ the commutator $x\tau x^{-1}\tau^{-1}$ belongs to $N$ and
to the normal subgroup $T$. The group $N\cap T$ is finite, and $T$ is torsion-free. So $N\cap T=\{1\}$, and $x$ commutes with $\tau$. By (2)
we get $N\subseteq T$, and thus $N=N\cap T=\{1\}$.
:::

(sec-lattice-of-translations)=
## The lattice of translations

The first theorem of Bieberbach says that the translations in a crystallographic group form a lattice. It rests on the fact that the linear
part of an element of such a group is not close to the identity of $E$, unless it is equal to it.

:::{prf:lemma} Isometries that are close to translations
:label: lem-small-linear-parts

Let $E$ be a Euclidean vector space, and let $\Gamma\subseteq\operatorname{Isom}(E)$ be a crystallographic group. For
$g\in\operatorname{O}(E)$ let $m(g)$ be the operator norm of $g-1$. So $m(g)=\max\{|gx-x|:x\in E,\ |x|=1\}$ if $E\neq0$, and $m(g)=0$ if
$E=0$.

1. For every $u\in E$ with $|u|=1$ and every $\varepsilon>0$ there is an element $(b,h)\in\Gamma$ with

   $$
   b\ne0,\qquad\Bigl|\frac{b}{|b|}-u\Bigr|\le\varepsilon,\qquad m(h)\le\varepsilon.
   $$
1. If $(a,g)\in\Gamma$ and $m(g)\le\frac12$, then $g=1$.
:::

:::{prf:proof}
As in the proof of {prf:ref}`lem-groups-of-euclidean-isometries`, bounded closed subsets of $E$ and the group $\operatorname{O}(E)$ are
compact. We write $\|\cdot\|$ for the operator norm. For $g,h\in\operatorname{O}(E)$ we have $m(gh^{-1})=\|(g-h)h^{-1}\|=\|g-h\|$, and
$m(g)=0$ only for $g=1$.

(1) Let $R$ be the number of {prf:ref}`lem-groups-of-euclidean-isometries`(3). For every integer $k\ge1$ there is an element
$\gamma_k=(b_k,h_k)\in\Gamma$ with $|b_k-ku|\le R$. The sequence $(h_k)$ has a convergent subsequence. So there are an integer $i$ and an
infinite set $J$ of integers with $m(h_jh_i^{-1})=\|h_j-h_i\|\le\varepsilon$ for all $j\in J$. For $j\in J$ let
$(b,h)=\gamma_j\gamma_i^{-1}$. Then $h=h_jh_i^{-1}$ and $b=b_j-hb_i$. So

$$
|b-ju|\le R+|b_i|.
$$

The right side does not depend on $j$. So for $j\to\infty$ we have $b\neq0$ from some point on, and $b/|b|$ converges to $u$.

(2) Suppose that the claim is false. By {prf:ref}`lem-groups-of-euclidean-isometries`(2) every ball contains the translation parts of only
finitely many elements of $\Gamma$. So we can choose $(a,g)\in\Gamma$ with $0<m(g)\le\frac12$ such that $|a|$ is as small as possible. Let
$\mu=m(g)$.

*A decomposition of $E$.* The map $S=(g-1)^*(g-1)=2-g-g^{-1}$ is symmetric, it commutes with $g$, and
$\langle(\mu^2-S)x,x\rangle=\mu^2|x|^2-|gx-x|^2\ge0$ for all $x\in E$. So $\langle(\mu^2-S)x,y\rangle$ is a semi-inner product on $E$. By
{prf:ref}`prop-inner-product-norm`(3) the set

$$
W=\{x\in E:|gx-x|=\mu|x|\}
$$

is equal to the kernel of $\mu^2-S$. So $W$ is a subspace with $gW=W$, and it is not $0$ by the definition of $\mu$. Its orthogonal
complement $W^\perp$ also satisfies $gW^\perp=W^\perp$. Let $\nu$ be the maximum of $|gx-x|$ for $x\in W^\perp$ with $|x|=1$, or $\nu=0$ if
$W^\perp=0$. Then $\nu<\mu$, because a vector where the maximum is attained does not belong to $W$. For $x\in E$ we write $x=x'+x''$ with
$x'\in W$ and $x''\in W^\perp$. Then

$$
|(gx-x)'|=\mu|x'|\quad\text{and}\quad|(gx-x)''|\le\nu|x''|.
$$

*A second element.* Consider the elements $(b,h)\in\Gamma$ with the property

$$
|b''|<|b'|\quad\text{and}\quad m(h)\le\tfrac18(\mu-\nu).
$$ (eq-small-linear-part-property)

There are such elements. To see this, apply (1) to a vector $u\in W$ with $|u|=1$ and a number $\varepsilon<\frac12$ with
$\varepsilon\le\frac18(\mu-\nu)$. If $|b/|b|-u|\le\varepsilon$, then $|b''|\le\varepsilon|b|$ and $|b'|\ge(1-\varepsilon)|b|$. We choose
$(b,h)$ with {eq}`eq-small-linear-part-property` such that $|b|$ is as small as possible. Then $b\ne0$, since $b'\neq0$.

*The commutator.* Let $(b_1,h_1)=(a,g)(b,h)(a,g)^{-1}(b,h)^{-1}$. The multiplication gives $h_1=ghg^{-1}h^{-1}$ and

$$
b_1=(g-1)b+r\quad\text{with}\quad r=(1-h_1)b+g(1-h)g^{-1}a.
$$

Indeed, $(a,g)(b,h)(a,g)^{-1}=(a+gb-ghg^{-1}a,\,ghg^{-1})$, and the product of this element with $(b,h)^{-1}=(-h^{-1}b,h^{-1})$ has the
translation part $a+gb-ghg^{-1}a-h_1b$. Since

$$
h_1-1=(gh-hg)g^{-1}h^{-1}=\bigl((g-1)(h-1)-(h-1)(g-1)\bigr)g^{-1}h^{-1},
$$

we have $m(h_1)\le2m(g)m(h)\le m(h)$.

We claim that $|r|\le\frac14(\mu-\nu)|b|$. If $h=1$, then $h_1=1$ and $r=0$. If $h\ne1$, then $0<m(h)\le\frac12$, and the choice of $(a,g)$
gives $|a|\le|b|$. So $|r|\le m(h_1)|b|+m(h)|a|\le2m(h)|b|\le\frac14(\mu-\nu)|b|$. Since $|b|^2=|b'|^2+|b''|^2<2|b'|^2$, we have
$|b|<2|b'|$, and therefore $|r|<\frac12(\mu-\nu)|b'|$. It follows that

$$
\begin{aligned}
|b_1'|&\ge\mu|b'|-|r|>\tfrac12(\mu+\nu)|b'|,\\
|b_1''|&\le\nu|b''|+|r|<\nu|b'|+\tfrac12(\mu-\nu)|b'|=\tfrac12(\mu+\nu)|b'|.
\end{aligned}
$$

So $|b_1''|<|b_1'|$, and $m(h_1)\le m(h)\le\frac18(\mu-\nu)$. Hence $(b_1,h_1)$ has the property {eq}`eq-small-linear-part-property`. But
$|b_1|\le\mu|b|+\frac14(\mu-\nu)|b|\le\bigl(\frac12+\frac18\bigr)|b|<|b|$. This contradicts the choice of $(b,h)$.
:::

:::{prf:theorem} Bieberbach's first theorem
:label: thm-bieberbach-first

Let $E$ be a Euclidean vector space of dimension $n\ge0$. A subgroup $\Gamma$ of $\operatorname{Isom}(E)$ is crystallographic if and only if
its translation subgroup $L(\Gamma)$ is a lattice in $E$. In this case $L(\Gamma)$ is a free abelian group of rank $n$, and the point group
$G(\Gamma)$ is finite.
:::

:::{prf:proof}
If $L(\Gamma)$ is a lattice, then $\Gamma$ is crystallographic by {prf:ref}`prop-translation-lattice-criterion`(1).

Conversely, let $\Gamma$ be crystallographic. Let $(v,g)$ and $(v',g')$ be elements of $\Gamma$ such that $\|g'-g\|\le\frac12$ for the
operator norm. The linear part of $(v',g')(v,g)^{-1}$ is $g'g^{-1}$, and the operator norm of $g'g^{-1}-1=(g'-g)g^{-1}$ is
$\|g'-g\|\le\frac12$. So $g'=g$ by {prf:ref}`lem-small-linear-parts`(2). Hence any two different elements of $G(\Gamma)$ have distance
greater than $\frac12$ in the compact space $\operatorname{O}(E)$. So $G(\Gamma)$ is finite, since an infinite subset would contain a
convergent sequence of different elements. The group $T$ of the translations in $\Gamma$ is the kernel of the homomorphism from $\Gamma$
onto $G(\Gamma)$. So it has finite index in $\Gamma$, and by {prf:ref}`lem-groups-of-euclidean-isometries`(4) it is a crystallographic
group. By {prf:ref}`lem-groups-of-euclidean-isometries`(2) and (3) for the group $T$, its translation subgroup $L(\Gamma)$ satisfies the
condition (c) of {prf:ref}`lem-lattice-criteria`. So it is a lattice and a free abelian group of rank $n$.
:::

By this theorem and {prf:ref}`prop-translation-lattice-criterion` the translations in a crystallographic group $\Gamma$ form its largest
abelian normal subgroup. They also form its largest abelian subgroup of finite index. Moreover $\Gamma$ is a finitely generated virtually
abelian group, and its dimension is the Hirsch rank $h(\Gamma)$ ({prf:ref}`def-hirsch-rank`). So all statements of
[](#sec-virtually-abelian-groups) apply to $\Gamma$. For example, $\Gamma$ is finitely presented and residually finite by
{prf:ref}`cor-virtually-abelian-permanence`.

(sec-abstract-crystallographic-groups)=
## Crystallographic groups as abstract groups

:::{prf:proposition} Extensions with a faithful action
:label: prop-faithful-extension-crystallographic

Let $A$ be a free abelian group of finite rank $n\ge0$, and let a finite group $Q$ of order $m$ act faithfully on $A$ by automorphisms. Let
$\beta$ be a normalised $2$-cocycle of $Q$ with values in $A$, and let $H=A\times_\beta Q$. Let $E=\mathbb{R}\otimes_{\mathbb{Z}}A$ with an
inner product that is invariant under $Q$. For $q\in Q$ let $b(q)=\sum_{u\in Q}\beta(q,u)$. For $(x,q)\in H$ let $\rho(x,q)$ be the isometry

$$
\rho(x,q)\colon E\to E,\qquad y\mapsto qy+x+\tfrac1mb(q).
$$

Then $\rho\colon H\to\operatorname{Isom}(E)$ is an injective homomorphism, and $\rho(H)$ is an $n$-dimensional crystallographic group. We
have $\rho(x,1)=(x,1)$ for $x\in A$. The translation lattice of $\rho(H)$ is $A$, and its point group is the image of $Q$ in
$\operatorname{O}(E)$, which is isomorphic to $Q$.
:::

:::{prf:proof}
Since $Q$ acts by orthogonal maps on $E$, there is a homomorphism $E\rtimes Q\to\operatorname{Isom}(E)$ that maps $(w,q)$ to the isometry
$y\mapsto qy+w$. It is injective, because the action of $Q$ on $A$ is faithful. Since the action of $Q$ on $E$ is linear,
$(w,q)\mapsto(\frac1mw,q)$ is an automorphism of $E\rtimes Q$. By {prf:ref}`prop-extensions-of-finite-groups`(2) the map
$(x,q)\mapsto(mx+b(q),q)$ is an injective homomorphism from $H$ to $A\rtimes Q\subseteq E\rtimes Q$. The map $\rho$ is the composition of
these three maps. So it is an injective homomorphism. The linear part of $\rho(x,q)$ is the action of $q$. It is the identity only for
$q=1$, and $b(1)=0$ by {prf:ref}`prop-extensions-of-finite-groups`(1). So the translations in $\rho(H)$ are the elements $\rho(x,1)=(x,1)$
with $x\in A$. By {prf:ref}`prop-finite-orthogonal-lattice`(1) $A$ is a lattice in $E$, and by
{prf:ref}`prop-translation-lattice-criterion`(1) $\rho(H)$ is crystallographic.
:::

By {prf:ref}`thm-extensions-second-cohomology`(1) every extension of $Q$ by the module $A$ is equivalent to a group $A\times_\beta Q$. So
{prf:ref}`prop-faithful-extension-crystallographic` applies to all extensions of finite groups by free abelian groups of finite rank with a
faithful action. The next proposition describes the abstract groups that arise.

:::{prf:proposition} Characterisation of crystallographic groups
:label: prop-abstract-crystallographic-groups

1. Let $H$ be a group and $n\ge0$ an integer. The following conditions are equivalent:

   - (a) $H$ is isomorphic to an $n$-dimensional crystallographic group;
   - (b) $H$ has a normal subgroup $A$ of finite index that is a free abelian group of rank $n$ and is equal to its centraliser $\{h\in
     H:ha=ah\text{ for all }a\in A\}$;
   - (c) $H$ is a finitely generated virtually abelian group with $h(H)=n$, and $\{1\}$ is its only finite normal subgroup.

   In this case the subgroup $A$ in (b) is unique. It is the largest abelian normal subgroup of $H$, and every isomorphism from $H$ to a
   crystallographic group maps $A$ onto the subgroup of the translations.
1. Let $H$ be a finitely generated virtually abelian group. Then $H$ has a finite normal subgroup $F$ that contains all finite normal
   subgroups of $H$, and $H/F$ is isomorphic to a crystallographic group of dimension $h(H)$.
1. A torsion-free group is isomorphic to a crystallographic group if and only if it is finitely generated and virtually abelian.
:::

:::{prf:proof}
*(a) implies (b) and (c).* Let $\Gamma$ be an $n$-dimensional crystallographic group, and let $T$ be the subgroup of the translations. By
{prf:ref}`thm-bieberbach-first` it is a normal free abelian subgroup of rank $n$ and of finite index. By
{prf:ref}`prop-translation-lattice-criterion` it is its own centraliser, and $\Gamma$ has no finite normal subgroup other than $\{1\}$. By
{prf:ref}`prop-normal-lattice`(1) the group $\Gamma$ is finitely generated and virtually abelian, and $h(\Gamma)=n$ by the definition of the
Hirsch rank.

*Uniqueness.* Let $A$ be any subgroup of $\Gamma$ as in (b). Then $A\subseteq T$ by {prf:ref}`prop-translation-lattice-criterion`(2). Since
$T$ is abelian, it is contained in the centraliser of $A$, which is $A$. So $A=T$. This proves the last claims of (1).

*(b) implies (a).* The finite group $Q=H/A$ acts on $A$ by conjugation. This action is faithful, because $A$ is its own centraliser. By
{prf:ref}`thm-extensions-second-cohomology`(1) the group $H$ is isomorphic to $A\times_\beta Q$ for a normalised $2$-cocycle $\beta$. By
{prf:ref}`prop-finite-orthogonal-lattice`(1) there is an invariant inner product on $A_{\mathbb{R}}$, and
{prf:ref}`prop-faithful-extension-crystallographic` gives (a).

(2) By {prf:ref}`prop-normal-lattice`(1) $H$ has a normal subgroup $A$ of finite index that is a free abelian group of finite rank. Let $C$
be the centraliser of $A$ in $H$. It is a normal subgroup that contains $A$. So it has finite index in $H$, and it is finitely generated by
{prf:ref}`prop-hirsch-rank`(1). Since $A$ is contained in the centre of $C$, this centre has finite index in $C$. By
{prf:ref}`prop-finite-index-centre-embedding` the commutator subgroup $C'$ is finite. The elements of finite order in the finitely generated
abelian group $C/C'$ form a finite subgroup. Let $F$ be its preimage in $C$. Then $F$ is a finite group, and it is the set of all elements
of finite order in $C$. So it is invariant under conjugation by the elements of $H$, and $F$ is a normal subgroup of $H$. Let $N$ be any
finite normal subgroup of $H$. For $x\in N$ and $a\in A$ the commutator $xax^{-1}a^{-1}$ belongs to $N\cap A$, which is trivial because $A$
is torsion-free. So $N\subseteq C$, and hence $N\subseteq F$.

The group $C/F$ is the quotient of $C/C'$ by its torsion subgroup. By {prf:ref}`cor-torsion-free-and-projective-modules-over-pid` it is a
free abelian group of finite rank. It is a normal subgroup of finite index in $H/F$. So its rank is $h(H/F)$, which is equal to $h(H)$ by
{prf:ref}`prop-hirsch-rank`(3) and (4). Suppose that the coset of $h\in H$ belongs to the centraliser of $C/F$ in $H/F$. For $a\in A$ we
have $hah^{-1}a^{-1}\in F\cap A=\{1\}$. So $h\in C$. Hence $C/F$ is its own centraliser, and $H/F$ satisfies (b) with $n=h(H)$. So it
satisfies (a).

*(c) implies (a).* This is (2) with $F=\{1\}$.

(3) A torsion-free group has no finite subgroup other than $\{1\}$. So the claim follows from the equivalence of (a) and (c).
:::

:::{prf:theorem} Bieberbach's second theorem
:label: thm-bieberbach-second

Let $E$ and $E'$ be Euclidean vector spaces, let $\Gamma\subseteq\operatorname{Isom}(E)$ and $\Gamma'\subseteq\operatorname{Isom}(E')$ be
crystallographic groups, and let $\varphi\colon\Gamma\to\Gamma'$ be an isomorphism of groups. Then there is an affine isomorphism
$\alpha\colon E\to E'$ with

$$
\varphi(\gamma)=\alpha\circ\gamma\circ\alpha^{-1}\qquad\text{for all }\gamma\in\Gamma.
$$

The linear part of $\alpha$ maps the translation lattice of $\Gamma$ onto the translation lattice of $\Gamma'$. In particular $\dim E=\dim
E'$, and the map $\Gamma\backslash E\to\Gamma'\backslash E'$ that is induced by $\alpha$ is a homeomorphism.
:::

:::{prf:proof}
Let $L$ and $L'$ be the translation lattices, and let $G$ be the point group of $\Gamma$. By {prf:ref}`thm-bieberbach-first` and
{prf:ref}`prop-translation-lattice-criterion`(2) the translations form the largest abelian normal subgroup in $\Gamma$ and in $\Gamma'$. So
$\varphi$ maps them onto each other, and there is an isomorphism $f\colon L\to L'$ with $\varphi(l,1)=(f(l),1)$ for $l\in L$. By
{prf:ref}`lem-lattice-criteria` a basis of $L$ is a basis of $E$, and its image under $f$ is a basis of $E'$. So $f$ extends to a linear
isomorphism $t\colon E\to E'$.

Let $\gamma=(v,g)\in\Gamma$ and $\varphi(\gamma)=(v',g')$. By {prf:ref}`lem-groups-of-euclidean-isometries`(1)

$$
(f(gl),1)=\varphi\bigl(\gamma(l,1)\gamma^{-1}\bigr)=(v',g')(f(l),1)(v',g')^{-1}=(g'f(l),1)\qquad(l\in L).
$$

So $t\circ g=g'\circ t$, since both sides agree on $L$. In particular $g'=tgt^{-1}$ depends only on $g$. Let $c(\gamma)=v'-tv\in E'$. For a
second element $\delta=(w,h)$ of $\Gamma$ with $\varphi(\delta)=(w',h')$ we have $\gamma\delta=(v+gw,gh)$ and
$\varphi(\gamma\delta)=(v'+g'w',g'h')$, and hence

$$
c(\gamma\delta)=v'+g'w'-tv-tgw=c(\gamma)+g'c(\delta).
$$

For $l\in L$ we have $c(l,1)=f(l)-tl=0$, so $c((l,1)\gamma)=c(\gamma)$. So $c(\gamma)$ depends only on $g$, and we write $c(\gamma)=d(g)$.
This gives a map $d\colon G\to E'$ with $d(gh)=d(g)+g'd(h)$ for $g,h\in G$. The group $G$ is finite. Let $w_0=\frac1{|G|}\sum_{h\in G}d(h)$.
The sum of the last equation over all $h\in G$, divided by $|G|$, is $w_0=d(g)+g'w_0$. Let $\alpha(x)=tx+w_0$. This is an affine isomorphism
from $E$ to $E'$ with the linear part $t$, and $t(L)=L'$. For $x\in E$

$$
\begin{aligned}
\alpha(\gamma(x))&=tgx+tv+w_0,\\
\varphi(\gamma)(\alpha(x))&=g'tx+g'w_0+v'=tgx+g'w_0+tv+d(g)=tgx+tv+w_0.
\end{aligned}
$$

So $\varphi(\gamma)\circ\alpha=\alpha\circ\gamma$. The map $\alpha$ is a homeomorphism, and it maps the orbits of $\Gamma$ onto the orbits
of $\Gamma'$. So it induces a homeomorphism of the orbit spaces.
:::

In general $\alpha$ cannot be chosen as an isometry or as a similarity. For example, the lattices $\mathbb{Z}^2$ and
$\mathbb{Z}\times2\mathbb{Z}$ in $\mathbb{R}^2$ are isomorphic groups. The linear part of a similarity that conjugates the two groups of
translations would map the shortest vectors different from $0$ in one lattice onto those in the other one. But $\mathbb{Z}^2$ has four such
vectors, and $\mathbb{Z}\times2\mathbb{Z}$ has two.

:::{prf:theorem} Bieberbach's third theorem
:label: thm-bieberbach-third

Let $n\ge0$ be an integer.

1. There are only finitely many isomorphism classes of $n$-dimensional crystallographic groups.
1. Let $E$ be a Euclidean vector space of dimension $n$. The crystallographic groups in $\operatorname{Isom}(E)$ form only finitely many
   classes under conjugation by affine automorphisms of $E$.
:::

:::{prf:proof}
(1) For $n=0$ every crystallographic group is trivial. Let $n\ge1$. Let $\Gamma$ be an $n$-dimensional crystallographic group with the
translation lattice $L$ and the point group $G$. By {prf:ref}`lem-groups-of-euclidean-isometries`(1), {prf:ref}`thm-bieberbach-first`, and
{prf:ref}`prop-translation-lattice-criterion`(1) it is an extension of the finite group $G$ by the $\mathbb{Z}G$-module $L$, which is a free
abelian group of rank $n$ with a faithful action of $G$. A basis of $L$ gives an injective homomorphism
$G\to\operatorname{GL}_n(\mathbb{Z})$. By {prf:ref}`thm-congruence-subgroups-torsion-free`(3) the order of $G$ divides
$|\operatorname{GL}_n(\mathbb{Z}/3\mathbb{Z})|$. So there is a finite list of finite groups such that $G$ is isomorphic to one of them.

Let $Q$ be a group from the list. By {prf:ref}`thm-jordan-zassenhaus` there are only finitely many isomorphism classes of
$\mathbb{Z}Q$-modules that are free abelian groups of rank $n$. For every such module $A$ there are only finitely many extensions of $Q$ by
$A$ up to equivalence, by {prf:ref}`prop-extensions-of-finite-groups`(3). Let $\theta\colon G\to Q$ be an isomorphism. Then $L$ becomes a
$\mathbb{Z}Q$-module, and there is an isomorphism $f\colon A\to L$ of $\mathbb{Z}Q$-modules for one of the finitely many modules $A$. With
the maps $a\mapsto(f(a),1)$ and $(v,g)\mapsto\theta(g)$ the group $\Gamma$ is an extension of $Q$ by the $\mathbb{Z}Q$-module $A$. So it is
isomorphic to one of the finitely many extensions of $Q$ by $A$.

(2) By {prf:ref}`thm-bieberbach-second` two crystallographic groups in $\operatorname{Isom}(E)$ that are isomorphic are conjugate by an
affine automorphism of $E$. So the claim follows from (1).
:::

(sec-given-lattice-and-point-group)=
## Crystallographic groups with a given lattice and a given point group

Let $L$ be a lattice in $E$. If $G$ is a subgroup of $\operatorname{O}(E)$ with $gL=L$ for all $g\in G$, then $G$ is finite by
{prf:ref}`prop-finite-orthogonal-lattice`(2), and $E/L$ is a $\mathbb{Z}G$-module.

:::{prf:proposition} Crossed homomorphisms and crystallographic groups
:label: prop-crystallographic-crossed-homomorphisms

Let $L$ be a lattice in a Euclidean vector space $E$, and let $G$ be a subgroup of $\operatorname{O}(E)$ with $gL=L$ for all $g\in G$. For a
crossed homomorphism $r\colon G\to E/L$ let

$$
\Gamma_r=\{(v,g)\in\operatorname{Isom}(E):g\in G\text{ and }v+L=r(g)\}.
$$

1. The map $r\mapsto\Gamma_r$ is a bijection from $\mathrm{Der}(G,E/L)$ to the set of the crystallographic groups in
   $\operatorname{Isom}(E)$ with the translation lattice $L$ and the point group $G$.
1. For $w\in E$ and $r\in\mathrm{Der}(G,E/L)$ we have $(w,1)\Gamma_r(w,1)^{-1}=\Gamma_{r'}$ with $r'(g)=r(g)+(w-gw)+L$. So
   $r\mapsto\Gamma_r$ induces a bijection from $H^1(G;E/L)$ to the set of the classes of these groups under conjugation by translations.
1. Let $r\in\mathrm{Der}(G,E/L)$, and choose $\tilde r(g)\in r(g)$ for all $g\in G$, with $\tilde r(1)=0$. Then $\beta(g,h)=\tilde
   r(g)+g\tilde r(h)-\tilde r(gh)$ is a normalised $2$-cocycle of $G$ with values in $L$, and $(l,g)\mapsto(l+\tilde r(g),g)$ is an
   isomorphism from $L\times_\beta G$ to $\Gamma_r$.
:::

:::{prf:proof}
(1) Let $r$ be a crossed homomorphism. Then $r(1)=0$, since $r(1)=r(1)+r(1)$. For $(v,g)$ and $(w,h)$ in $\Gamma_r$ we have
$v+gw+L=r(g)+gr(h)=r(gh)$. So $(v,g)(w,h)\in\Gamma_r$. From $0=r(g^{-1}g)=r(g^{-1})+g^{-1}r(g)$ it follows that
$(v,g)^{-1}=(-g^{-1}v,g^{-1})\in\Gamma_r$. So $\Gamma_r$ is a group. Its point group is $G$, and its translation subgroup is $L$, since
$r(1)=0$. By {prf:ref}`thm-bieberbach-first` it is crystallographic. The map $r$ is determined by $\Gamma_r$.

Conversely, let $\Gamma$ be a crystallographic group with the translation lattice $L$ and the point group $G$. For $g\in G$ let $r(g)$ be
the set of all $v\in E$ with $(v,g)\in\Gamma$. If $v,v'\in r(g)$, then $(v',g)(v,g)^{-1}=(v'-v,1)$, so $v'-v\in L$. If $v\in r(g)$ and $l\in
L$, then $(l,1)(v,g)=(l+v,g)$, so $l+v\in r(g)$. So $r(g)$ is an element of $E/L$. The product of two elements of $\Gamma$ shows that
$r(gh)=r(g)+gr(h)$. So $r$ is a crossed homomorphism, and $\Gamma=\Gamma_r$.

(2) We have $(w,1)(v,g)(w,1)^{-1}=(v+w-gw,g)$. The map $g\mapsto(w-gw)+L$ is the principal crossed homomorphism that belongs to the class of
$-w$ in $E/L$, and every principal crossed homomorphism has this form. So the second claim follows from
{prf:ref}`thm-group-homology-degree-one`(1).

(3) The map $s(g)=(\tilde r(g),g)$ is a normalised section of the extension $\Gamma_r$ of $G$ by $L$, and $s(g)s(h)=(\beta(g,h),1)s(gh)$. So
the claim follows from {prf:ref}`thm-extensions-second-cohomology`(1).
:::

The group $\Gamma_0$ is $L\rtimes G$. It contains $G$, and its elements $(0,g)$ fix the origin.

:::{prf:example} The dimensions $1$ and $2$
:label: ex-crystallographic-low-dimension

1. Let $E=\mathbb{R}$. The lattices are the groups $c\mathbb{Z}$ with $c>0$, and $\operatorname{O}(\mathbb{R})=\{1,-1\}$. Let $\Gamma$ be a
   crystallographic group in $\operatorname{Isom}(\mathbb{R})$ with the translation lattice $c\mathbb{Z}$. If its point group is trivial,
   then $\Gamma\cong\mathbb{Z}$. Otherwise $\Gamma=\Gamma_r$ for a crossed homomorphism $r\colon\{1,-1\}\to\mathbb{R}/c\mathbb{Z}$. For
   every $x\in\mathbb{R}$ there is one with $r(-1)=x+c\mathbb{Z}$, because $x+(-1)x=0$. By
   {prf:ref}`prop-crystallographic-crossed-homomorphisms`(2) with $w=-\frac12x$ all these groups are conjugate by translations to
   $\Gamma_0$, which consists of the maps $y\mapsto cn+y$ and $y\mapsto cn-y$ with $n\in\mathbb{Z}$. This is the infinite dihedral group. So
   there are exactly two isomorphism classes of $1$-dimensional crystallographic groups.
1. Let $E=\mathbb{R}^2$ and $L=\mathbb{Z}^2$, and let $G=\{1,g\}$ with $g(x,y)=(x,-y)$. Let $r(g)$ be the class of $(\frac12,0)$. Then
   $r(g)+gr(g)$ is the class of $(1,0)$, which is $0$. So $r$ is a crossed homomorphism. The group $\Gamma_r$ consists of the maps

   $$
   (x,y)\mapsto\bigl(x+\tfrac l2,\,(-1)^ly+k\bigr)\qquad(k,l\in\mathbb{Z}).
   $$

   The composition of the maps for $(k,l)$ and $(k',l')$ is the map for $(k+(-1)^lk',l+l')$. So $\Gamma_r$ is isomorphic to the Klein bottle
   group of {prf:ref}`ex-virtually-abelian-groups`(2). It acts freely: a map with a fixed point has $l=0$ and then $k=0$. Every orbit meets
   the rectangle $[0,\frac12]\times[0,1]$, and the orbit space arises from the rectangle by the identifications of $(x,0)$ with $(x,1)$ and
   of $(0,y)$ with $(\frac12,1-y)$. So it is a Klein bottle.
1. Let $E=\mathbb{R}^2$ and $L=\mathbb{Z}^2$, and let $G$ be the group of order $4$ that is generated by the rotation $g(x,y)=(-y,x)$. A
   crossed homomorphism $r\colon G\to E/L$ is determined by $r(g)$. By {prf:ref}`prop-crystallographic-crossed-homomorphisms`(2) we can
   change the class $r(g)$ by $w-gw$ for every $w\in E$. Since $1-g$ is invertible, all groups with this lattice and this point group are
   conjugate by translations to $\Gamma_0=\mathbb{Z}^2\rtimes C_4$. This group is not torsion-free.
:::

(sec-torsion-and-fixed-points)=
## Torsion and fixed points

:::{prf:proposition} Torsion in an extension
:label: prop-torsion-in-extension

Let $1\to A\xrightarrow{\iota}H\xrightarrow{\pi}Q\to1$ be an extension of a group $Q$ by a $\mathbb{Z}Q$-module $A$, and let the abelian
group $A$ be torsion-free.

1. The following conditions are equivalent:

   - (a) $H$ is torsion-free;
   - (b) for every subgroup $C$ of $Q$ of prime order the extension $\pi^{-1}(C)$ of $C$ by $A$ does not split;
   - (c) for every subgroup $C$ of $Q$ of prime order the restriction of $[H]\in H^2(Q;A)$ to $H^2(C;A)$ is not $0$.
1. Let $H=A\times_\beta Q$ for a normalised $2$-cocycle $\beta$, and let $t\in Q$ be an element of prime order $p$. For $x\in A$ let
   $N_tx=x+tx+\dots+t^{p-1}x$, and let $d_t=\sum_{i=0}^{p-1}\beta(t^i,t)$. Then

   $$
   (x,t)^p=(N_tx+d_t,\,1)\qquad(x\in A).
   $$

   The extension $\pi^{-1}(\langle t\rangle)$ of $\langle t\rangle$ by $A$ splits if and only if $d_t\in N_tA$. So $H$ is torsion-free if
   and only if $d_t\notin N_tA$ for every $t\in Q$ of prime order.
:::

:::{prf:proof}
(1) *(a) implies (b).* If $\pi^{-1}(C)$ splits for a subgroup $C$ of prime order, then $H$ has a subgroup that is isomorphic to $C$.

*(b) implies (a).* Let $h\ne1$ be an element of finite order in $H$. A suitable power $h_1$ of $h$ has a prime order $p$. The group $\langle
h_1\rangle\cap\iota(A)$ is trivial, because $A$ is torsion-free. So $\pi$ maps $\langle h_1\rangle$ isomorphically onto a subgroup $C$ of
order $p$, and $\langle h_1\rangle$ is a complement of $\iota(A)$ in $\pi^{-1}(C)$. By {prf:ref}`prop-split-extensions`(3) the extension
$\pi^{-1}(C)$ splits.

*(b) is equivalent to (c).* By {prf:ref}`prop-change-of-kernel-and-quotient`(1) the class of the extension $\pi^{-1}(C)$ is the restriction
of $[H]$, and by {prf:ref}`thm-extensions-second-cohomology`(4) it is $0$ if and only if the extension splits.

(2) By induction on $k\ge1$ we have

$$
(x,t)^k=\Bigl(\sum_{i=0}^{k-1}\bigl(t^ix+\beta(t^i,t)\bigr),\,t^k\Bigr).
$$

This holds for $k=1$, since $\beta(1,t)=0$, and the step from $k$ to $k+1$ is the formula $(y,t^k)(x,t)=(y+t^kx+\beta(t^k,t),t^{k+1})$. The
case $k=p$ is the first claim. By {prf:ref}`prop-extensions-cyclic-quotient`(3) the extension $\pi^{-1}(\langle t\rangle)$ splits if and
only if there is an $x\in A$ with $(x,t)^p=1$. This means that $d_t=N_t(-x)$. The last claim follows from (1).
:::

In particular $H$ is torsion-free if $Q$ is torsion-free. If $C$ is generated by the element $t$ of prime order, then by
{prf:ref}`prop-extensions-cyclic-quotient`(2) the elements of $H^2(C;A)$ correspond to the elements of $A^C/N_tA$, and the class of
$\pi^{-1}(C)$ corresponds to $d_t+N_tA$.

:::{prf:proposition} Fixed points and free actions
:label: prop-crystallographic-fixed-points

Let $E$ be a Euclidean vector space, and let $\Gamma\subseteq\operatorname{Isom}(E)$ be a crystallographic group.

1. Every finite subgroup of $\Gamma$ has a fixed point in $E$. An element of $\Gamma$ has finite order if and only if it has a fixed point
   in $E$.
1. The group $\Gamma$ is torsion-free if and only if it acts freely on $E$. In this case the projection $E\to\Gamma\backslash E$ is a
   covering map, and $\Gamma\backslash E$ is a compact Hausdorff space in which every point has an open neighbourhood that is homeomorphic
   to an open subset of $E$.
:::

:::{prf:proof}
(1) Let $F$ be a finite subgroup of $\Gamma$, and let $x=\frac1{|F|}\sum_{f\in F}f(0)$. By {prf:ref}`thm-isometric-maps-affine` every
$f_0\in F$ satisfies $f_0(x)=\frac1{|F|}\sum_{f\in F}f_0f(0)=x$. So $x$ is a fixed point of $F$. In particular every element of finite order
has a fixed point. Conversely, if $\gamma\in\Gamma$ fixes $x\in E$, then $\gamma$ belongs to the stabiliser of $x$, which is finite by
{prf:ref}`prop-properly-discontinuous-stabilisers`.

(2) The first claim follows from (1). The space $E$ is locally compact by {prf:ref}`thm-heine-borel`. So if $\Gamma$ acts freely, the
projection is a covering map by {prf:ref}`thm-properly-discontinuous-covering`. By the definition of a covering map every point of
$\Gamma\backslash E$ has an open neighbourhood that is homeomorphic to an open subset of $E$. The space $\Gamma\backslash E$ is Hausdorff by
{prf:ref}`prop-properly-discontinuous-quotient`(2), and it is compact by the definition of a crystallographic group.
:::

The torsion-free crystallographic groups are often called *Bieberbach groups*, and the spaces $\Gamma\backslash E$ for these groups are
called *compact flat manifolds*, or compact Euclidean space forms. Elsewhere the first name is given to all groups with the equivalent
properties of {prf:ref}`prop-abstract-crystallographic-groups`(1), whether they are torsion-free or not.

:::{prf:example} A torsion-free group in dimension $3$
:label: ex-torsion-free-dimension-three

Let $E=\mathbb{R}^3$ and $L=\mathbb{Z}^3$. Let $G=\{1,g_1,g_2,g_3\}$, where $g_1$, $g_2$, and $g_3$ are the diagonal matrices with the
diagonals $(1,-1,-1)$, $(-1,1,-1)$, and $(-1,-1,1)$. Then $g_i^2=1$, and $g_ig_j=g_k$ if $i$, $j$, and $k$ are different. Let $r(1)=0$, and
let

$$
r(g_1)=(\tfrac12,\tfrac12,0)+L,\qquad r(g_2)=(0,\tfrac12,\tfrac12)+L,\qquad r(g_3)=(\tfrac12,0,\tfrac12)+L.
$$

The values of $r$ belong to the subgroup $M=\frac12L/L$ of $E/L$. The group $G$ acts trivially on $M$, because $-\frac12$ and $\frac12$ are
congruent modulo $1$, and $2M=0$. The sum of $r(g_1)$, $r(g_2)$, and $r(g_3)$ is $0$. So $r\colon G\to M$ is a homomorphism, and hence a
crossed homomorphism from $G$ to $E/L$. Let $\Gamma=\Gamma_r$.

*The group $\Gamma$ is torsion-free.* Suppose that $\gamma\neq1$ is an element of finite order. A power of $\gamma$ has prime order, and we
may assume that $\gamma$ has this property. Since $L$ is torsion-free, the linear part of $\gamma$ is not $1$. So it is $g_i$ for some $i$,
and $\gamma=(v,g_i)$ with $\gamma^2=(v+g_iv,1)$. Only the coordinate with the number $i$ of $v+g_iv$ can be different from $0$. It is
$2v_i$, where $v_i$ is the coordinate of $v$ with the number $i$. By the choice of $r$ we have $v_i\in\frac12+\mathbb{Z}$. So
$\gamma^2\ne1$, and $\gamma^2$ is a translation. Hence $\gamma$ has infinite order, a contradiction.

*The abelianisation of $\Gamma$ is finite.* The only vector in $L$ that is fixed by $g_1$, $g_2$, and $g_3$ is $0$. By
{prf:ref}`prop-centre-and-abelianisation` the Hirsch rank of $\Gamma/\Gamma'$ is $0$. So $\Gamma/\Gamma'$ is finite by
{prf:ref}`prop-hirsch-rank`(4).
:::

(sec-torsion-free-given-point-group)=
## Torsion-free groups with a given point group

Let $Q$ be a finite group. By {prf:ref}`prop-torsion-in-extension` an extension of $Q$ by a free abelian group is torsion-free if it does
not split over any subgroup of prime order. The next theorem adds to a given module one permutation module for every subgroup of prime
order, and constructs such an extension by the sum of these modules.

For a finite set $X$ on which $Q$ acts let $\mathbb{Z}[X]$ be the free abelian group with the basis $X$, and let $\mathbb{Q}[X]$ be the
rational vector space with the same basis. The group $Q$ permutes the basis. So $\mathbb{Z}[X]$, $\mathbb{Q}[X]$, and
$\mathbb{Q}[X]/\mathbb{Z}[X]$ are $\mathbb{Z}Q$-modules. An element of $\mathbb{Q}[X]$ has a coordinate in $\mathbb{Q}$ for every $x\in X$,
and an element of $\mathbb{Q}[X]/\mathbb{Z}[X]$ has a coordinate in $\mathbb{Q}/\mathbb{Z}$ for every $x\in X$. The coordinate of $qb$ at
$qx$ is the coordinate of $b$ at $x$.

:::{prf:theorem} Torsion-free extensions with a given action
:label: thm-torsion-free-crystallographic

Let $Q$ be a finite group, and let $A$ be a $\mathbb{Z}Q$-module that is a free abelian group of finite rank. Let $\mathcal{C}$ be the set
of the subgroups of $Q$ of prime order, and let $X$ be the disjoint union of the sets $Q/C$ of the left cosets of $C$, where $C$ runs
through $\mathcal{C}$. For $C\in\mathcal{C}$ let $x_C\in X$ be the coset $C\in Q/C$. Let $L=A\oplus\mathbb{Z}[X]$. This is a free abelian
group of rank

$$
\operatorname{rank}L=\operatorname{rank}A+\sum_{C\in\mathcal{C}}\frac{|Q|}{|C|}.
$$

1. There is a crossed homomorphism $r\colon Q\to\mathbb{Q}[X]/\mathbb{Z}[X]$ such that for all $C\in\mathcal{C}$ and all $q\in C$ with
   $q\ne1$ the coordinate of $r(q)$ at $x_C$ is not $0$.
1. Let $r$ be as in (1). The set

   $$
   H=\{(a,b,q):a\in A,\ b\in\mathbb{Q}[X],\ q\in Q,\ b+\mathbb{Z}[X]=r(q)\}
   $$

   is a subgroup of $(A\oplus\mathbb{Q}[X])\rtimes Q$. It is torsion-free, and with the maps $(a,b)\mapsto(a,b,1)$ and $(a,b,q)\mapsto q$ it
   is an extension of $Q$ by the $\mathbb{Z}Q$-module $L$. For every $q\in Q$ choose $\tilde r(q)\in\mathbb{Q}[X]$ in the class $r(q)$, with
   $\tilde r(1)=0$. Then

   $$
   \beta(q,t)=\bigl(0,\,\tilde r(q)+q\,\tilde r(t)-\tilde r(qt)\bigr)\qquad(q,t\in Q)
   $$

   is a normalised $2$-cocycle with values in $L$, and the map $L\times_\beta Q\to H$, $((a,b),q)\mapsto(a,b+\tilde r(q),q)$, is an
   equivalence of extensions.
1. Suppose that $Q$ acts faithfully on $A$. Let $E=\mathbb{R}\otimes_{\mathbb{Z}}L$ with an inner product that is invariant under $Q$, and
   let $(a,b,q)\in H$ act on $E$ by $y\mapsto qy+(a,b)$. This is an injective homomorphism from $H$ to $\operatorname{Isom}(E)$. Its image
   is a torsion-free crystallographic group of dimension $\operatorname{rank}L$ with the translation lattice $L$, and its point group is
   isomorphic to $Q$ and acts on $L$ by the given action.
:::

:::{prf:proof}
(1) Let $C\in\mathcal{C}$. Since $C$ is cyclic of prime order $p$, there is an injective homomorphism $\chi\colon
C\to\mathbb{Q}/\mathbb{Z}$, which maps a generator to $\frac1p+\mathbb{Z}$. For every coset $i\in Q/C$ choose an element $s_i\in i$, with
$s_C=1$. For $q\in Q$ and $i\in Q/C$ let $c(q,i)=s_{qi}^{-1}qs_i$. This element belongs to $C$, since $qs_i$ and $s_{qi}$ belong to the
coset $qi$. For $q,t\in Q$

$$
c(qt,i)=s_{qti}^{-1}q\,s_{ti}\cdot s_{ti}^{-1}t\,s_i=c(q,ti)\,c(t,i).
$$

Let $r_C(q)$ be the element of $\mathbb{Q}[Q/C]/\mathbb{Z}[Q/C]$ whose coordinate at $qi$ is $\chi(c(q,i))$, for all $i\in Q/C$. The
coordinate of $r_C(qt)$ at $qti$ is $\chi(c(q,ti))+\chi(c(t,i))$. The first summand is the coordinate of $r_C(q)$ at $q(ti)$. The second one
is the coordinate of $r_C(t)$ at $ti$, and hence the coordinate of $q\,r_C(t)$ at $qti$. So $r_C(qt)=r_C(q)+q\,r_C(t)$, and $r_C$ is a
crossed homomorphism. For $q\in C$ and $i=C$ we have $qi=C$ and $c(q,C)=q$. So the coordinate of $r_C(q)$ at $x_C$ is $\chi(q)$, which is
not $0$ if $q\ne1$. The module $\mathbb{Q}[X]/\mathbb{Z}[X]$ is the direct sum of the modules $\mathbb{Q}[Q/C]/\mathbb{Z}[Q/C]$, and
$r=(r_C)_{C\in\mathcal{C}}$ has the required property.

(2) Let $(a,b,q)$ and $(a',b',t)$ be elements of $H$. Their product is $(a+qa',b+qb',qt)$, and the class of $b+qb'$ is $r(q)+q\,r(t)=r(qt)$.
We have $r(1)=r(1)+r(1)$, so $r(1)=0$ and $r(q^{-1})=-q^{-1}r(q)$. So $(a,b,q)^{-1}=(-q^{-1}a,-q^{-1}b,q^{-1})$ belongs to $H$. Hence $H$ is
a subgroup. The map $(a,b,q)\mapsto q$ from $H$ to $Q$ is surjective, and since $r(1)=0$, its kernel consists of the elements $(a,b,1)$ with
$(a,b)\in L$. For $(a,b,q)\in H$ and $l\in L$ we have $(a,b,q)(l,1)(a,b,q)^{-1}=(ql,1)$. So $H$ is an extension of $Q$ by the module $L$.
The map $s(q)=(0,\tilde r(q),q)$ is a normalised section with $s(q)s(t)=(0,\tilde r(q)+q\,\tilde r(t),qt)=(\beta(q,t),1)\,s(qt)$. So the
claims on $\beta$ follow from {prf:ref}`thm-extensions-second-cohomology`(1).

Suppose that $H$ is not torsion-free. Then it has an element $h=(a,b,q)$ of prime order $p$. Since $L$ is torsion-free, $q\ne1$, and thus
$q$ has order $p$. Let $C=\langle q\rangle\in\mathcal{C}$. Let $\lambda\in\mathbb{Q}$ be the coordinate of $b$ at $x_C$. Its class in
$\mathbb{Q}/\mathbb{Z}$ is the coordinate of $r(q)$ at $x_C$. So $\lambda\notin\mathbb{Z}$, and in particular $\lambda\ne0$. Since
$qx_C=x_C$, the coordinates of $b,qb,\dots,q^{p-1}b$ at $x_C$ are all equal to $\lambda$. So the coordinate of

$$
b+qb+\dots+q^{p-1}b
$$

at $x_C$ is $p\lambda\ne0$. But this sum is the second component of $h^p=1$, which is $0$. This is a contradiction.

(3) The inclusion $L\subseteq A\oplus\mathbb{Q}[X]\subseteq E$ is compatible with the actions of $Q$, and $Q$ acts on $E$ by orthogonal
maps. So $(a,b,q)\mapsto((a,b),q)$ defines a homomorphism from $H$ to $\operatorname{Isom}(E)$. The action of $Q$ on $E$ is faithful, since
it is faithful on $A$. So the homomorphism is injective, and $(a,b,q)$ acts as a translation if and only if $q=1$. Hence the translation
subgroup of the image is $L$. This is a lattice in $E$ by {prf:ref}`prop-finite-orthogonal-lattice`(1), and by
{prf:ref}`prop-translation-lattice-criterion`(1) the image is crystallographic. Its point group is the image of $Q$ in
$\operatorname{O}(E)$.
:::

For example, let $L_{\mathbb{R}}=A_{\mathbb{R}}\oplus\mathbb{R}[X]$ have the orthogonal sum of an invariant inner product on
$A_{\mathbb{R}}$ and of the inner product on $\mathbb{R}[X]$ for which $X$ is an orthonormal basis. This is an invariant inner product as in
(3). For every $q\in Q$ the element $(0,\tilde r(q),q)$ of $H$ is a lift of $q$. By the formula for conjugation in the proof, it commutes
with $(l,1)$ for $l\in L$ if and only if $ql=l$.

:::{prf:corollary} Finite groups as point groups
:label: cor-finite-point-groups

1. Every finite group $Q$ is isomorphic to the point group of a torsion-free crystallographic group. There is such a group of dimension
   $|Q|+\sum_C|Q|/|C|$, where $C$ runs through the subgroups of $Q$ of prime order.
1. Let $\Gamma$ be an $n$-dimensional crystallographic group with the point group $G$, and let $s=\sum_C|G|/|C|$, where $C$ runs through the
   subgroups of $G$ of prime order. There is a surjective homomorphism $H\to\Gamma$ where $H$ is a torsion-free crystallographic group of
   dimension $n+s$ whose point group is isomorphic to $G$, and the kernel is a free abelian group of rank $s$.
:::

:::{prf:proof}
(1) The group $Q$ acts faithfully on the group ring $A=\mathbb{Z}[Q]$ by left multiplication. So the claim follows from
{prf:ref}`thm-torsion-free-crystallographic`(3).

(2) Let $T$ be the subgroup of the translations in $\Gamma$, and let $H_0$ be the group of {prf:ref}`thm-torsion-free-crystallographic`(2)
for the group $G$ and the module $0$. It is a torsion-free extension of $G$ by a free abelian group $B$ of rank $s$. Let

$$
H=\{(\gamma,h)\in\Gamma\times H_0:\gamma\text{ and }h\text{ have the same image in }G\}.
$$

The projections of $H$ to $\Gamma$ and to $G$ are surjective. The kernel of $H\to\Gamma$ is $\{1\}\times B$, and the kernel $N$ of $H\to G$
is $T\times B$. So $N$ is a normal free abelian subgroup of rank $n+s$ with $H/N\cong G$. If $(\gamma,h)\in H$ commutes with all elements of
$N$, then $\gamma$ commutes with all elements of $T$. So $\gamma\in T$ by {prf:ref}`prop-translation-lattice-criterion`(2), and
$(\gamma,h)\in N$. By {prf:ref}`prop-abstract-crystallographic-groups`(1) $H$ is isomorphic to an $(n+s)$-dimensional crystallographic
group, and $N$ corresponds to the subgroup of the translations. So the point group is isomorphic to $G$. Let $(\gamma,h)$ be an element of
finite order in $H$. Then $h=1$, since $H_0$ is torsion-free. So the image of $\gamma$ in $G$ is trivial, and $\gamma$ is an element of
finite order in $T$. Hence $\gamma=1$.
:::

:::{prf:example} The smallest case
:label: ex-klein-bottle-construction

Let $Q=C_2=\{1,t\}$ act on $A=\mathbb{Z}$ by $ta=-a$. The only subgroup of prime order is $C=Q$. So $X=\{x_C\}$ has one element, and
$\mathbb{Z}[X]=\mathbb{Z}$ with the trivial action. The crossed homomorphism in {prf:ref}`thm-torsion-free-crystallographic`(1) is given by
$r(t)=\frac12+\mathbb{Z}$. So $H$ consists of the elements $(a,b,q)$ with $a\in\mathbb{Z}$ and $b\in\frac12\mathbb{Z}$, where $q=1$ if
$b\in\mathbb{Z}$, and $q=t$ otherwise. The map $(a,b,q)\mapsto(a,2b)$ is an isomorphism from $H$ to the Klein bottle group of
{prf:ref}`ex-virtually-abelian-groups`(2). The split extension $\mathbb{Z}\rtimes C_2$, which is the infinite dihedral group, is not
torsion-free.

The dimension in {prf:ref}`cor-finite-point-groups`(1) is in general not the smallest possible one. For $Q=C_2\times C_2$, which has three
subgroups of order $2$, it is $4+3\cdot2=10$. But by {prf:ref}`ex-torsion-free-dimension-three` this group is isomorphic to the point group
of a torsion-free crystallographic group of dimension $3$.
:::

% history

The two-dimensional and three-dimensional crystallographic groups were classified in the 1890s by Fedorov and by Schoenflies (p. 27 of
{cite}`Vince1997`). Discrete groups of motions of Euclidean space had been studied before by Jordan in 1869 (p. 185 of
{cite}`Ratcliffe2006`). In the eighteenth problem of his list of 1900 Hilbert asked whether there are only finitely many essentially
different crystallographic groups in every dimension {cite:p}`Hilbert1900`, (p. 310 of {cite}`Ratcliffe2006`). Bieberbach gave the answer in
two papers of 1911 and 1912 {cite:p}`Bieberbach1911`, {cite:p}`Bieberbach1912`. The first one contains the existence of $n$ linearly
independent translations and the finiteness theorem, and the second one contains the theorem on affine conjugacy (p. 333 of
{cite}`Ratcliffe2006`). The number of isomorphism classes is $2$, $17$, $219$, and $4783$ in the dimensions $1$, $2$, $3$, and $4$ (p. 316
of {cite}`Ratcliffe2006`).

Shortly after Bieberbach, Frobenius found another proof of the theorem on translations, on which the later books of Wolf and Charlap are
based (p. 27 of {cite}`Vince1997`). Buser gave a short geometric proof in 1985 {cite:p}`Buser1985`. It came from his study of the work of
Gromov on almost flat manifolds, and Vince published an elementary variant in 1997 (pp. 27–34 of {cite}`Vince1997`). The proof on this page
follows the same plan. It shows first that a crystallographic group contains elements whose linear parts are close to the identity and whose
translation parts have a given approximate direction. Vince attributes this lemma and the estimate for the linear part of a commutator to
Buser (Lemma 2, p. 29, and Lemma 3, p. 32 of {cite}`Vince1997`). The proof then shows that an element whose linear part has distance at most
$\frac12$ from the identity is a translation. This result is also contained in the paper of Buser, as Vince says (p. 28 and Theorem 4, p. 33
of {cite}`Vince1997`). The argument on this page compares two elements with translation parts of minimal length.

The fact that every extension of a finite group by $\mathbb{Z}^n$ with a faithful action is a crystallographic group appeared in a paper of
Zassenhaus of 1948 on an algorithm that determines the crystallographic groups {cite:p}`Zassenhaus1948`, (p. 333 of {cite}`Ratcliffe2006`).
Bridson and Haefliger state a version for groups that need not act faithfully: a finitely generated group acts properly and cocompactly by
isometries on Euclidean $n$-space if and only if it has a subgroup of finite index that is isomorphic to $\mathbb{Z}^n$ (p. 246 of
{cite}`BridsonHaefliger1999`).

Auslander and Kuranishi characterised in 1957 the fundamental groups of the compact flat manifolds, that is, the torsion-free
crystallographic groups (Theorem 1, p. 412 of {cite}`AuslanderKuranishi1957`). They also proved that every finite group $Q$ is the holonomy
group of such a manifold, which is isomorphic to the point group of its fundamental group (p. 411 and Theorem 3, p. 414 of
{cite}`AuslanderKuranishi1957`). Their proof uses a presentation of $Q$ as a quotient $F/R$ of a finitely generated free group $F$ by a
normal subgroup $R$, where $F$ and $R$ are not abelian. The group $F/[R,R]$ is then torsion-free, and it is an extension of $Q$ by the free
abelian group $R/[R,R]$. Its centre is not trivial. They remark that not all torsion-free crystallographic groups are of this kind, and
refer for this to three-dimensional examples in a paper of Hantzsche and Wendt {cite:p}`HantzscheWendt1935`, (p. 415 of
{cite}`AuslanderKuranishi1957`). In the book of Brown it is an exercise that every finitely generated torsion-free group with an abelian
subgroup of finite index is isomorphic to a discrete group of isometries of a Euclidean space with a compact orbit space (Exercise IV.3.6,
p. 96 of {cite}`Brown1982`).

The construction in {prf:ref}`thm-torsion-free-crystallographic`, in which the given module $A$ is kept as a direct summand of the lattice
and the other summand is a sum of permutation modules, is taken from a preprint of Lupini on epimorphisms onto virtually abelian groups.
There it is carried out for the group of the signed permutations of a basis, and it serves to prove that a problem on equations is
undecidable for a fixed torsion-free crystallographic group (Theorem 10.2 of {cite}`LupiniEpimorphism2026`). The dimensions in
{prf:ref}`cor-finite-point-groups` are consequences of this construction. The preprint has not been refereed.

% formalisation-note

Mathlib defines lattices in a real vector space of finite dimension as discrete subgroups that span the space. The file
`Mathlib/Algebra/Module/ZLattice/Basic.lean` by Xavier Roblot proves that such a group is free of the expected rank, and that its bases are
bases of the vector space. Tau Ceti contains invariant inner products for representations of finite groups, in the file
`Compact/Finite.lean` in the directory `TauCeti/RepresentationTheory`. The linked declarations do not cover groups of isometries of a
Euclidean space, crystallographic groups, the theorems of Bieberbach, torsion in extensions, and the construction of torsion-free
crystallographic groups.
