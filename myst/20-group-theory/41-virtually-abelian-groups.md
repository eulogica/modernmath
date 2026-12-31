(sec-virtually-abelian-groups)=
# Finitely generated virtually abelian groups

A group is virtually abelian if it has an abelian subgroup of finite index. An example is the group of the maps $x\mapsto x+n$ and $x\mapsto
n-x$ from the set of integers to itself, where $n$ is an integer. The translations $x\mapsto x+n$ form an abelian subgroup of index two, and
the whole group is not abelian.

A finitely generated virtually abelian group $H$ has a normal subgroup $A$ of finite index that is isomorphic to $\mathbb{Z}^r$ for some
$r\ge0$. The finite group $Q=H/A$ acts on $A$ by conjugation, that is, by integer matrices with $r$ rows. Up to isomorphism the group $H$ is
determined by the group $Q$, these matrices, and a function from $Q\times Q$ to $\mathbb{Z}^r$, which is a cocycle. So an element of $H$ is
given by a vector of $r$ integers and an element of a finite group, and questions on $H$ become questions on matrices of integers. The
number $r$ does not depend on the choice of $A$. It is called the Hirsch rank of $H$, and it has properties of a dimension: it is additive
in extensions, and a subgroup has finite index if and only if it has the same Hirsch rank as the whole group.

This page contains, as its main results, the existence of normal free abelian subgroups of finite index ({prf:ref}`prop-normal-lattice`);
the properties of the Hirsch rank ({prf:ref}`prop-hirsch-rank`); a formula for the index of the image of a homomorphism
({prf:ref}`prop-index-of-image`); the description of the subgroups of an extension with abelian kernel by coordinates
({prf:ref}`prop-subgroup-coordinates`); and a characterisation of the finitely generated groups whose centre has finite index, which are the
finitely generated subgroups of products of an abelian group and a finite group ({prf:ref}`prop-finite-index-centre-embedding`).

It also contains the definitions of virtually abelian groups ({prf:ref}`def-virtually-abelian-group`), of the Hirsch rank
({prf:ref}`def-hirsch-rank`), and of extension data ({prf:ref}`def-extension-data`); examples of virtually abelian groups and of a group
that is not virtually abelian ({prf:ref}`ex-virtually-abelian-groups`); finite presentability, residual finiteness, the Hopfian property,
and the growth of these groups ({prf:ref}`cor-virtually-abelian-permanence`); the groups that belong to extension data, and the isomorphisms
between them that preserve the kernels ({prf:ref}`prop-groups-of-extension-data`); embeddings in groups of integer matrices
({prf:ref}`cor-virtually-abelian-linear`); the subgroups of the infinite dihedral group ({prf:ref}`ex-subgroups-infinite-dihedral`); the
finite subgroups up to conjugacy ({prf:ref}`prop-finite-subgroups-virtually-abelian`); the Hirsch ranks of the centre and of the
abelianisation ({prf:ref}`prop-centre-and-abelianisation`); and examples on centres of finite index ({prf:ref}`ex-centre-of-finite-index`).

**Conventions.** Groups are written multiplicatively with identity $1$. The index of a subgroup $J$ of $H$ is $[H:J]$. It is a cardinal
number and may be infinite. For elements $g$ and $h$ of a group we write $[g,h]=ghg^{-1}h^{-1}$. The commutator subgroup of $H$ is $H'$, and
the centre is $Z(H)$. We write $C_m$ for a cyclic group of order $m$. A free abelian group of rank $r\ge0$ is a group that is isomorphic to
$\mathbb{Z}^r$. So the trivial group is a free abelian group of rank $0$. The rank of an abelian group is its rank as a $\mathbb{Z}$-module
({prf:ref}`def-rank-of-a-module`). Abelian groups that are kernels of extensions are written additively. If $A$ is an abelian normal
subgroup of $H$, the group $Q=H/A$ acts on $A$ by conjugation, and $A$ is a $\mathbb{Z}Q$-module ({prf:ref}`def-group-extension`(4)). A
$\mathbb{Z}Q$-module that is a free abelian group of finite rank is also called a $Q$-lattice ([](#sec-lattices-over-finite-groups)). For a
normalised $2$-cocycle $\beta$ of $Q$ with values in $A$ the group $A\times_\beta Q$ is the set $A\times Q$ with the multiplication

$$
(x,q)(y,t)=(x+qy+\beta(q,t),\,qt)
$$

of {prf:ref}`def-two-cocycle`, and $A$ is identified with the subgroup $A\times\{1\}$.

(sec-virtually-abelian-definition)=
## Normal free abelian subgroups of finite index

:::{prf:definition} Virtually abelian group
:label: def-virtually-abelian-group

A group is *virtually abelian* if it has an abelian subgroup of finite index. It is *virtually cyclic* if it has a cyclic subgroup of finite
index.
:::

Abelian groups and finite groups are virtually abelian. Let $B$ and $J$ be subgroups of a group $H$. If two elements of $J$ lie in the same
left coset of $B$, then they lie in the same left coset of $J\cap B$. Therefore

$$
[J:J\cap B]\le[H:B].
$$ (eq-index-of-intersection)

In particular every subgroup of a virtually abelian group is virtually abelian. Every quotient is virtually abelian too, because the image
of an abelian subgroup of finite index is an abelian subgroup of finite index.

:::{prf:proposition} Normal free abelian subgroups of finite index
:label: prop-normal-lattice

1. For a group $H$ the following conditions are equivalent: (a) $H$ is finitely generated and virtually abelian; (b) $H$ has a subgroup of
   finite index that is a free abelian group of finite rank; (c) $H$ has a normal subgroup of finite index that is a free abelian group of
   finite rank.
1. If $H$ satisfies these conditions, there is a subgroup $A$ as in (c) such that $\alpha(A)=A$ for all automorphisms $\alpha$ of $H$.
1. Let $A$ and $B$ be two subgroups of finite index in a group $H$ that are free abelian groups of finite rank. Then $A\cap B$ has finite
   index in $H$, and $A$, $B$, and $A\cap B$ have the same rank.
:::

:::{prf:proof}
(1) It is clear that (c) implies (b). If (b) holds, then $H$ is finitely generated by {prf:ref}`cor-finite-index-generators`, and it is
virtually abelian. So (a) holds.

Let (a) hold, and let $B_0$ be an abelian subgroup of finite index. The core $B$ of $B_0$ in $H$ is a normal subgroup of $H$. It has finite
index by {prf:ref}`prop-subgroup-core`, it is abelian because it is contained in $B_0$, and it is finitely generated by
{prf:ref}`cor-finite-index-generators`. We write $B$ additively. By {prf:ref}`cor-torsion-free-and-projective-modules-over-pid`(4) we have
$B=T\oplus L$, where $T$ is the torsion subgroup of $B$ and $L$ is a free abelian group of finite rank. The group $T$ is a quotient of $B$.
So it is finitely generated, and it is finite because it is a torsion group. Let $e=|T|$. Then $A=eB$ is equal to $eL$, and it is isomorphic
to $L$. The quotient $B/eB$ is a finitely generated abelian group in which every element is annihilated by $e$. So it is finite, and
$[H:A]=[H:B]\cdot[B:A]$ is finite by {prf:ref}`thm-lagrange`(2). Conjugation by an element of $H$ is an automorphism of $B$ and maps $eB$ to
itself. So $A$ is normal in $H$, and (c) holds.

(2) Let $A_0$ be a subgroup as in (c), and let $A$ be the intersection of the kernels of all homomorphisms from $H$ to the finite group
$H/A_0$. By {prf:ref}`lem-homomorphisms-to-a-finite-group`(2) it is a normal subgroup of finite index, and $\alpha(A)=A$ for all
automorphisms $\alpha$ of $H$. The projection from $H$ to $H/A_0$ is one of these homomorphisms, and so $A\subseteq A_0$. By
{prf:ref}`thm-submodules-of-free-modules-over-pid`(1), $A$ is a free abelian group of finite rank.

(3) By {eq}`eq-index-of-intersection` the index of $A\cap B$ in $A$ is finite. So $[H:A\cap B]=[H:A]\cdot[A:A\cap B]$ is finite. Since
$A/(A\cap B)$ is finite, it is a torsion group, and $A\cap B$ and $A$ have the same rank by
{prf:ref}`thm-quotients-by-submodules-of-full-rank`(1). By symmetry the same holds for $B$.
:::

The hypothesis that $H$ is finitely generated cannot be omitted in condition (a). The additive group $\mathbb{Q}$ is abelian. It has no
subgroup of finite index $n>1$, because every element of $\mathbb{Q}$ is $n$ times an element of $\mathbb{Q}$ and so belongs to such a
subgroup. A nontrivial free abelian group has a subgroup of index $2$. So $\mathbb{Q}$ is not a free abelian group, and it does not satisfy
(b).

:::{prf:example} Some virtually abelian groups
:label: ex-virtually-abelian-groups

1. Let the generator $t$ of $C_2$ act on $\mathbb{Z}$ by $tx=-x$. The semidirect product $\mathbb{Z}\rtimes C_2$ is the *infinite dihedral
   group*. The element $(n,1)$ corresponds to the map $x\mapsto x+n$, and $(n,t)$ corresponds to $x\mapsto n-x$. The group is virtually
   cyclic. The subgroup $\mathbb{Z}\times\{1\}$ has index $2$.
1. Let $H=\mathbb{Z}\rtimes\mathbb{Z}$ with the multiplication $(k,l)(k',l')=(k+(-1)^lk',\,l+l')$. This is the *Klein bottle group*. The
   elements $(k,l)$ with even $l$ form a normal subgroup $A$ of index $2$, which is a free abelian group with the basis $a=(1,0)$,
   $c=(0,2)$. The element $s=(0,1)$ satisfies $sas^{-1}=-a$ and $scs^{-1}=c$ in additive notation, and $s^2=c$. So by
   {prf:ref}`thm-extensions-second-cohomology`(1) $H$ is isomorphic to $\mathbb{Z}^2\times_\beta C_2$, where the generator $t$ of $C_2$ acts
   by the diagonal matrix with the entries $-1$ and $1$, and $\beta(t,t)$ is the second basis vector. The group is not abelian. It is
   torsion-free: if $(k,l)^n=(0,0)$ with $n\ge1$, then $nl=0$. So $l=0$, and then $nk=0$ and $k=0$.
1. Let $H=\mathbb{Z}\times C_2$, where $t$ is the generator of $C_2$. The elements $(1,1)$ and $(1,t)$ generate two infinite cyclic
   subgroups of index $2$. They are different, and together they generate $H$, which is not free abelian. So there is no largest subgroup as
   in {prf:ref}`prop-normal-lattice`(1)(c). The automorphism that maps $(1,1)$ to $(1,t)$ and fixes $(0,t)$ exchanges the two subgroups.
1. The group of the integer matrices $[a,b,c]$ of {prf:ref}`ex-growth-of-groups`(3) has the central subgroup of the elements $[0,0,c]$, and
   the quotient by this subgroup is $\mathbb{Z}^2$. It is not virtually abelian. Let $B$ be a subgroup of finite index $n$, and let
   $x=[1,0,0]$ and $y=[0,1,0]$. Two of the cosets $x^iB$ with $0\le i\le n$ are equal. So there is a $k\ge1$ with $x^k\in B$, and in the
   same way there is an $l\ge1$ with $y^l\in B$. We have $x^ky^lx^{-k}y^{-l}=[0,0,kl]\ne1$. So $B$ is not abelian. This shows that an
   extension of a finitely generated abelian group by another one is not always virtually abelian.
:::

(sec-hirsch-rank)=
## The Hirsch rank

:::{prf:definition} Hirsch rank
:label: def-hirsch-rank

Let $H$ be a finitely generated virtually abelian group. The *Hirsch rank* $h(H)$ is the rank of a free abelian subgroup of finite rank and
finite index in $H$. Such a subgroup exists by {prf:ref}`prop-normal-lattice`(1), and its rank does not depend on the choice by
{prf:ref}`prop-normal-lattice`(3).
:::

Isomorphic groups have the same Hirsch rank. Let $B$ be a finitely generated abelian group. By
{prf:ref}`cor-torsion-free-and-projective-modules-over-pid`(4) it is a direct sum of a finite group and a free abelian group whose rank is
the rank of $B$. So $h(B)$ is the rank of the $\mathbb{Z}$-module $B$.

The number $h(H)$ is also called the Hirsch number or the Hirsch length of $H$. These names are used more generally for groups $G$ that have
a finite series $1=G_0\subseteq G_1\subseteq\dots\subseteq G_k=G$ in which every $G_{i-1}$ is normal in $G_i$ and every quotient
$G_i/G_{i-1}$ is cyclic or finite. They stand for the number of indices $i$ with an infinite cyclic quotient, which is the same for all such
series of $G$. A group $H$ as in the definition has such a series with exactly $h(H)$ infinite cyclic quotients, because a free abelian
group of rank $r$ has a series with $r$ infinite cyclic quotients. The general notion is not used on this page.

:::{prf:proposition} Properties of the Hirsch rank
:label: prop-hirsch-rank

Let $H$ be a finitely generated virtually abelian group, and let $A$ be a subgroup of finite index in $H$ that is a free abelian group of
finite rank.

1. Every subgroup $J$ of $H$ is finitely generated and virtually abelian. The group $J\cap A$ is a free abelian group of finite rank and of
   finite index in $J$, and $h(J)=\operatorname{rank}(J\cap A)\le h(H)$.
1. A subgroup $J$ of $H$ has finite index in $H$ if and only if $h(J)=h(H)$.
1. Let $N$ be a normal subgroup of $H$. Then $H/N$ is a finitely generated virtually abelian group, and $h(H)=h(N)+h(H/N)$.
1. We have $h(H)=0$ if and only if $H$ is finite. Every free abelian subgroup of $H$ has a finite rank, and $h(H)$ is the largest one of
   these ranks.
1. If $H_1$ is another finitely generated virtually abelian group, then so is $H\times H_1$, and $h(H\times H_1)=h(H)+h(H_1)$.
1. Let $\varphi\colon H\to H_1$ be a homomorphism to a finitely generated virtually abelian group. The kernel of $\varphi$ is finite if and
   only if $h(\varphi(H))=h(H)$, and $\varphi(H)$ has finite index in $H_1$ if and only if $h(\varphi(H))=h(H_1)$. In particular, if
   $h(H)=h(H_1)$, then $\ker\varphi$ is finite if and only if $\varphi(H)$ has finite index.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-submodules-of-free-modules-over-pid`(1) the group $J\cap A$ is a free abelian group, and its rank is at most the rank
of $A$, which is $h(H)$. By {eq}`eq-index-of-intersection` it has finite index in $J$. So $J$ is finitely generated and virtually abelian by
{prf:ref}`prop-normal-lattice`(1), and $h(J)$ is the rank of $J\cap A$.

(2) Let $J$ have finite index in $H$. Then $J\cap A$ has finite index in $H$ by {eq}`eq-index-of-intersection` and
{prf:ref}`thm-lagrange`(2). So $h(H)$ is the rank of $J\cap A$, which is $h(J)$ by (1). Conversely, let $h(J)=h(H)$. Then the subgroup
$J\cap A$ of $A$ has the same rank as $A$, and it has finite index in $A$ by {prf:ref}`thm-quotients-by-submodules-of-full-rank`(4). So it
has finite index in $H$, and the same is true for $J$.

(3) The group $H/N$ is finitely generated by {prf:ref}`prop-finitely-generated-extensions`(1). The image $AN/N$ of $A$ is an abelian
subgroup of finite index in $H/N$. So $H/N$ is virtually abelian, and $h(H/N)=h(AN/N)$ by (2). The group $AN/N$ is isomorphic to $A/(A\cap
N)$. As we saw after {prf:ref}`def-hirsch-rank`, the Hirsch rank of a finitely generated abelian group is its rank as a $\mathbb{Z}$-module,
by {prf:ref}`cor-torsion-free-and-projective-modules-over-pid`(4). With {prf:ref}`thm-additivity-of-rank`(1) and with (1) for $J=N$ we get

$$
h(H)=\operatorname{rank}A=\operatorname{rank}(A\cap N)+\operatorname{rank}\bigl(A/(A\cap N)\bigr)=h(N)+h(H/N).
$$

(4) If $H$ is finite, the trivial subgroup has finite index, and $h(H)=0$. If $h(H)=0$, then $A$ is trivial, and $H$ is finite. Let $D$ be a
free abelian subgroup of $H$. It is finitely generated by (1). So it has a finite rank, and this rank is $h(D)\le h(H)$. For $D=A$ we have
equality.

(5) Let $A_1$ be a free abelian subgroup of finite rank and finite index in $H_1$. Then $A\times A_1$ is a free abelian subgroup of $H\times
H_1$, its index is $[H:A]\cdot[H_1:A_1]$, and its rank is the sum of the ranks of $A$ and $A_1$.

(6) The group $\varphi(H)$ is isomorphic to $H/\ker\varphi$. So $h(H)=h(\ker\varphi)+h(\varphi(H))$ by (3), and the first assertion follows
from (4). The second one is (2) for the subgroup $\varphi(H)$ of $H_1$. The last assertion is a consequence of the first two.
:::

:::{prf:corollary} Finite presentations, finite quotients, and growth
:label: cor-virtually-abelian-permanence

Let $H$ be a finitely generated virtually abelian group.

1. The group $H$ and all its subgroups and quotients are finitely presented, residually finite, and Hopfian.
1. If $G$ is a group and there are surjective homomorphisms $G\to H$ and $H\to G$, then both are isomorphisms.
1. If $J_1\subseteq J_2\subseteq\cdots$ is a sequence of subgroups of $H$, there is an $n$ with $J_i=J_n$ for all $i\ge n$.
1. The group $H$ does not contain a free subgroup of rank $2$.
1. The growth functions of $H$ with respect to finite generating sets are equivalent to the function $n\mapsto n^{h(H)}$. In particular, two
   finitely generated virtually abelian groups that are quasi-isometric have the same Hirsch rank.
:::

:::{prf:proof}
Let $A$ be a normal subgroup of finite index in $H$ that is a free abelian group of finite rank ({prf:ref}`prop-normal-lattice`(1)).

(1) By {prf:ref}`prop-hirsch-rank`(1) and (3) the subgroups and quotients of $H$ are finitely generated and virtually abelian. So it is
enough to prove the assertion for $H$. The group $\mathbb{Z}$ is a free group with one generator. By
{prf:ref}`prop-finitely-presented-permanence`(1) and (3) and by induction on the rank, $A$ is finitely presented, and then $H$ is finitely
presented as well, because $H/A$ is finite. The group $A$ is residually finite by {prf:ref}`prop-abelian-residually-finite`, and so $H$ is
residually finite by {prf:ref}`prop-residually-finite-permanence`(3). Finitely generated residually finite groups are Hopfian by
{prf:ref}`thm-residually-finite-hopfian`(2).

(2) This is {prf:ref}`cor-mutual-epimorphisms` for the Hopfian group $H$.

(3) The union $J$ of the groups $J_i$ is a subgroup of $H$. It is generated by a finite set $X$ by {prf:ref}`prop-hirsch-rank`(1). There is
an $n$ with $X\subseteq J_n$, and then $J_i=J_n$ for all $i\ge n$.

(4) Let $m=[H:A]$, and let $x$ and $y$ be elements of $H$. The elements $x^m$ and $y^m$ belong to $A$, since $H/A$ has order $m$. So they
commute. But if $x$ and $y$ formed a basis of a free subgroup, then $x^my^m$ and $y^mx^m$ would be different, because these words are
reduced.

(5) By {prf:ref}`prop-growth-permanence`(1) the growth functions of $H$ are equivalent to those of $A$. Let $r=h(H)$. If $r=0$, then $A$ is
trivial, and its growth function is constant with the value $1$. If $r\ge1$, one of the growth functions of $A\cong\mathbb{Z}^r$ is a
polynomial of degree $r$ in $n$ with positive values for $n\ge1$ ({prf:ref}`ex-growth-of-groups`(1)). It is equivalent to $n^r$. If $H$ and
$H_1$ are quasi-isometric, their growth functions are equivalent by {prf:ref}`thm-growth-quasi-isometry`(2). For real numbers $a,b\ge0$ the
function $n^b$ dominates $n^a$ only if $a\le b$. So $h(H)=h(H_1)$.
:::

Without finite generation the group need not be residually finite. The group $\mathbb{Q}$ is abelian, and it has no nontrivial homomorphism
to a finite group.

(sec-extension-data)=
## Extension data

The choice of a normal subgroup $A$ as in {prf:ref}`prop-normal-lattice`, of a basis of $A$, and of representatives of the cosets of $A$
leads to a description of the group by a finite list of integers and of elements of a finite group.

:::{prf:definition} Extension data
:label: def-extension-data

Let $r\ge0$. The elements of $\mathbb{Z}^r$ are written as columns. *Extension data* of rank $r$ are triples $(Q,\rho,\beta)$, where $Q$ is
a finite group, $\rho\colon Q\to\operatorname{GL}_r(\mathbb{Z})$ is a homomorphism, and $\beta\colon Q\times Q\to\mathbb{Z}^r$ is a
normalised $2$-cocycle for the action $qx=\rho(q)x$. This means that

$$
\begin{aligned}
\beta(q,1)=\beta(1,q)&=0&&(q\in Q),\\
\rho(q)\beta(t,u)-\beta(qt,u)+\beta(q,tu)-\beta(q,t)&=0&&(q,t,u\in Q).
\end{aligned}
$$

The *group of the extension data* is $\mathbb{Z}^r\times_\beta Q$. Its elements are the pairs $(x,q)$ with $x\in\mathbb{Z}^r$ and $q\in Q$,
and

$$
(x,q)(y,t)=\bigl(x+\rho(q)y+\beta(q,t),\,qt\bigr).
$$

*Extension data for a group* $H$ are extension data together with an isomorphism from their group to $H$.
:::

If $Q$ is given by its multiplication table, extension data consist of finitely many integers and elements of finite sets, and the
conditions of the definition are finitely many equations between integers. Products of pairs $(x,q)$ are computed with integer arithmetic,
and by {prf:ref}`lem-group-of-a-cocycle`(1) the same holds for the inverse
$(x,q)^{-1}=\bigl(-\rho(q)^{-1}(x+\beta(q,q^{-1})),\,q^{-1}\bigr)$. The group $\operatorname{GL}_0(\mathbb{Z})$ is trivial. So extension
data of rank $0$ are just finite groups.

:::{prf:proposition} The groups of extension data
:label: prop-groups-of-extension-data

1. Let $(Q,\rho,\beta)$ be extension data of rank $r$. Their group $H$ is a finitely generated virtually abelian group with $h(H)=r$. The
   subgroup $\mathbb{Z}^r$ is normal in $H$, and $H/\mathbb{Z}^r$ is isomorphic to $Q$. The group $H$ has a presentation with $r+|Q|$
   generators and at most $\tfrac12r(r-1)+r|Q|+|Q|^2$ relators.
1. Let $H$ be a finitely generated virtually abelian group, and let $A$ be a normal subgroup of finite index that is a free abelian group
   with the basis $a_1,\dots,a_r$. For $x\in\mathbb{Z}^r$ let $a^x=a_1^{x_1}\cdots a_r^{x_r}$. Let $Q=H/A$, and for every $q\in Q$ choose an
   element $s(q)$ of the coset $q$, with $s(1)=1$. For $q,t\in Q$ let $\rho(q)$ be the matrix and $\beta(q,t)$ the vector with

   $$
   s(q)\,a^x\,s(q)^{-1}=a^{\rho(q)x}\quad(x\in\mathbb{Z}^r),\qquad s(q)\,s(t)=a^{\beta(q,t)}\,s(qt).
   $$

   Then $(Q,\rho,\beta)$ are extension data, and $(x,q)\mapsto a^xs(q)$ is an isomorphism from their group to $H$.
1. Let $(Q,\rho,\beta)$ and $(Q_1,\rho_1,\beta_1)$ be extension data of the ranks $r$ and $r_1$ with the groups $H$ and $H_1$. There is an
   isomorphism $F\colon H\to H_1$ with $F(\mathbb{Z}^r)=\mathbb{Z}^{r_1}$ if and only if $r=r_1$ and there are an isomorphism $\theta\colon
   Q\to Q_1$, a matrix $T\in\operatorname{GL}_r(\mathbb{Z})$, and a function $b\colon Q\to\mathbb{Z}^r$ with

   $$
   \begin{aligned}
   T\rho(q)&=\rho_1(\theta(q))\,T&&(q\in Q),\\
   T\beta(q,t)-\beta_1(\theta(q),\theta(t))&=b(q)+\rho_1(\theta(q))\,b(t)-b(qt)&&(q,t\in Q).
   \end{aligned}
   $$

   In this case $F(x,q)=(Tx+b(q),\theta(q))$ is such an isomorphism, and all of them have this form.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-group-of-a-cocycle`(2) the group $H$ is an extension of $Q$ by $\mathbb{Z}^r$. So $\mathbb{Z}^r$ is a normal subgroup
of the finite index $|Q|$, and $H$ is finitely generated and virtually abelian by {prf:ref}`prop-normal-lattice`(1). Its Hirsch rank is $r$
by the definition. The presentation is that of {prf:ref}`cor-presentation-from-cocycle`. It has the generators $a_1,\dots,a_r$ and $t_q$ for
$q\in Q$, and its relations are $\tfrac12r(r-1)$ commutation relations, $r|Q|$ relations for the conjugation of the $a_i$ by the $t_q$, and
$|Q|^2$ relations for the products $t_qt_{q'}$. Different relations can give the same relator. For example, every relation
$t_1t_{q'}=t_{q'}$ gives the relator $t_1$.

(2) The map $s$ is a normalised section of the extension of $Q$ by $A$, and in the coordinates of the basis the action of $q$ on $A$ is
multiplication by $\rho(q)$. So the assertion is {prf:ref}`thm-extensions-second-cohomology`(1).

(3) Let $F$ be an isomorphism with $F(\mathbb{Z}^r)=\mathbb{Z}^{r_1}$. It restricts to an isomorphism $\mathbb{Z}^r\to\mathbb{Z}^{r_1}$. So
$r=r_1$, and the restriction is multiplication by a matrix $T\in\operatorname{GL}_r(\mathbb{Z})$. Moreover $F$ induces an isomorphism
$\theta\colon Q\to Q_1$. By {prf:ref}`prop-homomorphisms-of-extensions`(1) and (2) there is a function $b$ with
$F(x,q)=(Tx+b(q),\theta(q))$, and the two equations hold. Conversely, if $\theta$, $T$, and $b$ satisfy the equations, then
$F(x,q)=(Tx+b(q),\theta(q))$ defines a homomorphism by {prf:ref}`prop-homomorphisms-of-extensions`(2), and it is bijective by
{prf:ref}`prop-homomorphisms-of-extensions`(4). The second equation for $q=t=1$ gives $b(1)=0$. So $F(x,1)=(Tx,1)$ for $x\in\mathbb{Z}^r$,
and $F(\mathbb{Z}^r)=\mathbb{Z}^{r_1}$.
:::

A group can have extension data that are very different. For example, let $C_2$ act trivially on $\mathbb{Z}$, let $t$ be its generator, and
let $\beta(t,t)=1$. Then $(x,t^i)\mapsto2x+i$ for $i\in\{0,1\}$ is an isomorphism from $\mathbb{Z}\times_\beta C_2$ to $\mathbb{Z}$. The
group $\mathbb{Z}$ is also the group of the extension data of rank $1$ with the trivial group $Q$. So the condition
$F(\mathbb{Z}^r)=\mathbb{Z}^{r_1}$ in item (3) cannot be omitted.

:::{prf:corollary} Embeddings in semidirect products and in groups of matrices
:label: cor-virtually-abelian-linear

Let $H$ be a finitely generated virtually abelian group, and let $A$ be a normal subgroup of finite index $m$ that is a free abelian group
of rank $r$. Let $Q=H/A$. Then $H$ is isomorphic to a subgroup of index $m^r$ in $A\rtimes Q$, and to a subgroup of
$\operatorname{GL}_{r+m+1}(\mathbb{Z})$.
:::

:::{prf:proof}
By {prf:ref}`prop-groups-of-extension-data`(2) we can assume that $H=\mathbb{Z}^r\times_\beta Q$ is the group of extension data
$(Q,\rho,\beta)$. The first assertion is {prf:ref}`prop-extensions-of-finite-groups`(2). For $q\in Q$ let $R(q)$ be the permutation matrix
of size $m$ that describes the map $u\mapsto qu$ from $Q$ to $Q$. Then

$$
(x,q)\mapsto\begin{pmatrix}\rho(q)&x&0\\0&1&0\\0&0&R(q)\end{pmatrix}
$$

is a homomorphism from $\mathbb{Z}^r\rtimes Q$ to $\operatorname{GL}_{r+1+m}(\mathbb{Z})$, since

$$
\begin{pmatrix}\rho(q)&x\\0&1\end{pmatrix}\begin{pmatrix}\rho(t)&y\\0&1\end{pmatrix}=\begin{pmatrix}\rho(qt)&x+\rho(q)y\\0&1\end{pmatrix}.
$$

It is injective, because $R(q)$ is the unit matrix only for $q=1$.
:::

(sec-images-and-subgroups-virtually-abelian)=
## Images and subgroups

Let $\pi\colon H\to Q$ be the projection of a group to the quotient by an abelian normal subgroup $A$. The next two results describe a
subgroup $S$ of $H$ by the subgroup $\pi(S)$ of $Q$, the subgroup $S\cap A$ of $A$, and representatives of cosets.

:::{prf:proposition} The index of an image
:label: prop-index-of-image

Let $\pi\colon H\to Q$ be a surjective homomorphism of groups, and let $A=\ker\pi$.

1. For every subgroup $J$ of $H$ we have

   $$
   [H:J]=[Q:\pi(J)]\cdot[A:J\cap A].
   $$
1. Let $\psi\colon G\to H$ be a homomorphism, $\varphi=\pi\circ\psi$, and $K=\ker\varphi$. Then $\ker\psi\subseteq K$, $\psi(G)\cap
   A=\psi(K)$, and

   $$
   [H:\psi(G)]=[Q:\varphi(G)]\cdot[A:\psi(K)].
   $$ (eq-index-of-image)
1. Let $Q$ be finite and $A$ a free abelian group of finite rank, and let $\psi$, $\varphi$, and $K$ be as in (2). Let $M$ be the quotient
   of the abelian group $K/K'$ by its torsion subgroup. The group $P=\varphi(G)$, which is isomorphic to $G/K$, acts on $M$ by conjugation.
   There is exactly one homomorphism $f\colon M\to A$ such that $\psi(k)=f(\bar k)$ for all $k\in K$, where $\bar k$ is the class of $k$ in
   $M$. It is a homomorphism of $\mathbb{Z}P$-modules, and

   $$
   h(\psi(G))=\operatorname{rank}f(M).
   $$

   So $\psi(G)$ has finite index in $H$ if and only if $\operatorname{rank}f(M)=\operatorname{rank}A$, and then
   $[H:\psi(G)]=[Q:P]\cdot[A:f(M)]$. If $G$ is finitely generated, then $M$ is a free abelian group of finite rank.
:::

:::{prf:proof}
(1) The group $AJ$ is equal to $\pi^{-1}(\pi(J))$, and $[H:AJ]=[Q:\pi(J)]$, because $\pi$ induces a bijection from the left cosets of $AJ$
to the left cosets of $\pi(J)$. The map $a(J\cap A)\mapsto aJ$ from the left cosets of $J\cap A$ in $A$ to the left cosets of $J$ in $AJ$ is
well defined and injective. It is surjective, since $ajJ=aJ$ for $a\in A$ and $j\in J$. So $[AJ:J]=[A:J\cap A]$, and the equation follows
from {prf:ref}`thm-lagrange`(2).

(2) If $\psi(g)=1$, then $\varphi(g)=1$. An element $\psi(g)$ belongs to $A$ if and only if $\varphi(g)=1$, that is, if and only if $g\in
K$. So $\psi(G)\cap A=\psi(K)$. Since $\pi(\psi(G))=\varphi(G)$, the equation {eq}`eq-index-of-image` is (1) for $J=\psi(G)$.

(3) The group $A$ is abelian and torsion-free. So the restriction of $\psi$ to $K$ is trivial on $K'$, and the induced homomorphism $K/K'\to
A$ is zero on the torsion subgroup. This gives the existence of $f$. The uniqueness is clear, because $K\to M$ is surjective. The group $G$
acts on $K$ by conjugation, and so it acts on $K/K'$ and on $M$. Elements of $K$ act trivially on $K/K'$. So $P\cong G/K$ acts on $M$. For
$g\in G$ and $k\in K$ we have $\psi(gkg^{-1})=\psi(g)\psi(k)\psi(g)^{-1}$, which is the image of $f(\bar k)$ under the action of
$\varphi(g)$. So $f$ is a homomorphism of $\mathbb{Z}P$-modules.

By {prf:ref}`prop-normal-lattice`(1) the group $H$ is finitely generated and virtually abelian. By (2) we have $\psi(G)\cap A=\psi(K)=f(M)$,
and so $h(\psi(G))=\operatorname{rank}f(M)$ by {prf:ref}`prop-hirsch-rank`(1). By {prf:ref}`prop-hirsch-rank`(2) the index of $\psi(G)$ is
finite if and only if this rank is equal to $h(H)=\operatorname{rank}A$. The formula for the index is {eq}`eq-index-of-image`. If $G$ is
finitely generated, then $K$ is finitely generated by {prf:ref}`cor-finite-index-generators`, because $G/K$ is finite. So $M$ is a finitely
generated torsion-free abelian group, and it is free by {prf:ref}`cor-torsion-free-and-projective-modules-over-pid`(2).
:::

In item (3) let $N$ be the kernel of the homomorphism $K\to M$. It is a normal subgroup of $G$, and $\psi$ factors through $G/N$, which is
an extension of $P$ by $M$. So after a choice of sections $\psi$ is given by a homomorphism $(x,p)\mapsto(f(x)+b(p),p)$ from $M\times_\alpha
P$ to $A\times_\beta Q$ as in {prf:ref}`prop-homomorphisms-of-extensions`. If $\operatorname{rank}f(M)=\operatorname{rank}A$, the index
$[A:f(M)]$ is the absolute value of the determinant of the matrix that expresses a basis of $f(M)$ by a basis of $A$
({prf:ref}`thm-quotients-by-submodules-of-full-rank`(4)).

If $J$ is given by generators, the group $J\cap A$ in item (1) is in general not generated by the first coordinates of these generators. For
example, in the group $\mathbb{Z}\times_\beta C_2$ with the trivial action and $\beta(t,t)=1$ the element $(0,t)$ has the square $(1,1)$. So
it generates the whole group $J=\mathbb{Z}\times_\beta C_2$, and $J\cap\mathbb{Z}=\mathbb{Z}$, although the first coordinate of $(0,t)$ is
$0$. A set of generators of $J\cap A$ is given in {prf:ref}`prop-subgroup-coordinates`(5).

:::{prf:proposition} Coordinates of subgroups
:label: prop-subgroup-coordinates

Let $Q$ be a group, $A$ a $\mathbb{Z}Q$-module, and $\beta$ a normalised $2$-cocycle of $Q$ with values in $A$. Let $H=A\times_\beta Q$, and
let $\pi\colon H\to Q$ be the projection. For a subgroup $P$ of $Q$ and a function $x\colon P\to A$ with $x(1)=0$ let

$$
\beta_x(p,t)=x(p)+p\,x(t)+\beta(p,t)-x(pt)\qquad(p,t\in P).
$$

1. Let $S$ be a subgroup of $H$, let $P=\pi(S)$ and $L=S\cap A$, and for every $p\in P$ choose an element $x(p)$ of $A$ with $(x(p),p)\in
   S$, where $x(1)=0$. Then $L$ is a $\mathbb{Z}P$-submodule of $A$, the values of $\beta_x$ belong to $L$, and

   $$
   S=\{(a,q)\in H:q\in P\text{ and }a-x(q)\in L\}.
   $$ (eq-subgroup-coordinates)
1. Conversely, let $P$ be a subgroup of $Q$, let $L$ be a $\mathbb{Z}P$-submodule of $A$, and let $x\colon P\to A$ be a function with
   $x(1)=0$ such that the values of $\beta_x$ belong to $L$. Then {eq}`eq-subgroup-coordinates` defines a subgroup $S(P,L,x)$ of $H$ with
   $\pi(S(P,L,x))=P$ and $S(P,L,x)\cap A=L$. Two such subgroups $S(P,L,x)$ and $S(P_1,L_1,x_1)$ are equal if and only if $P=P_1$, $L=L_1$,
   and $x(p)-x_1(p)\in L$ for all $p\in P$.
1. Let $S=S(P,L,x)$. Then $\beta_x$ is a normalised $2$-cocycle of $P$ with values in $L$, and $(v,p)\mapsto(v+x(p),p)$ is an isomorphism
   from $L\times_{\beta_x}P$ to $S$. The index is $[H:S]=[Q:P]\cdot[A:L]$.
1. Let $P$ be a subgroup of $Q$, and let $L$ be a $\mathbb{Z}P$-submodule of $A$. Let $\bar\beta$ be the $2$-cocycle of $P$ with values in
   $A/L$ that is induced by $\beta$. There is a subgroup $S$ of $H$ with $\pi(S)=P$ and $S\cap A=L$ if and only if the class of $\bar\beta$
   in $H^2(P;A/L)$ is zero. If $S(P,L,x_0)$ is one of them, then the subgroups $S$ of $H$ with these two properties correspond bijectively
   to the crossed homomorphisms $D\in\mathrm{Der}(P,A/L)$. The subgroup that belongs to $D$ is $S(P,L,x)$ for every function $x$ with
   $x(1)=0$ and $x(p)-x_0(p)\in D(p)$ for all $p\in P$.
1. Let $S$, $P$, $L$, and $x$ be as in (1), and let $S$ be generated by the elements $(y_i,\sigma_i)$ with $i\in I$. Then $P$ is generated
   by the elements $\sigma_i$, and the abelian group $L$ is generated by the elements

   $$
   x(p)+p\,y_i+\beta(p,\sigma_i)-x(p\sigma_i)\qquad(p\in P,\ i\in I).
   $$
:::

:::{prf:proof}
We use the following equations in $H$. For $u,v,a\in A$ and $p,t\in Q$ and for a function $x$ on a subgroup that contains $p$ and $t$,

$$
\begin{aligned}
(u,p)(v,p)^{-1}&=(u-v,1),
\end{aligned}
$$ (eq-difference-in-a-coset)

$$
\begin{aligned}
(x(p),p)(a,1)(x(p),p)^{-1}&=(pa,1),
\end{aligned}
$$ (eq-action-in-coordinates)

$$
\begin{aligned}
(x(p),p)(x(t),t)(x(pt),pt)^{-1}&=(\beta_x(p,t),1).
\end{aligned}
$$ (eq-product-in-coordinates)

The first one follows from $(u-v,1)(v,p)=(u,p)$, and the second one from $(x(p),p)(a,1)=(x(p)+pa,p)$ and the first. The third one is a
consequence of the first, since $(x(p),p)(x(t),t)=(x(p)+p\,x(t)+\beta(p,t),pt)$.

(1) Let $p,t\in P$. If $a\in L$, then $pa\in L$ by {eq}`eq-action-in-coordinates`. So $L$ is a $\mathbb{Z}P$-submodule. By
{eq}`eq-product-in-coordinates` we have $\beta_x(p,t)\in S\cap A=L$. Let $(a,q)\in H$. If $q\notin P$, then $(a,q)\notin S$. If $q\in P$,
then $(a,q)(x(q),q)^{-1}=(a-x(q),1)$ by {eq}`eq-difference-in-a-coset`. Since $(x(q),q)\in S$, the element $(a,q)$ belongs to $S$ if and
only if $a-x(q)\in L$.

(2) Let $S=S(P,L,x)$ be the set {eq}`eq-subgroup-coordinates`. It contains $(0,1)$ and all elements $(x(p),p)$ with $p\in P$. Let
$(x(p)+u,p)$ and $(x(t)+v,t)$ be elements of $S$ with $u,v\in L$. Their product is

$$
\bigl(x(p)+u+p\,x(t)+pv+\beta(p,t),\,pt\bigr)=\bigl(x(pt)+u+pv+\beta_x(p,t),\,pt\bigr).
$$

It belongs to $S$, because $pv\in L$ and $\beta_x(p,t)\in L$. For given $p$ and $u$ put $t=p^{-1}$ and
$v=-p^{-1}\bigl(u+\beta_x(p,p^{-1})\bigr)$. Then $v\in L$, and the product is $(x(1),1)=(0,1)$. So the inverse of $(x(p)+u,p)$ belongs to
$S$, and $S$ is a subgroup. We have $\pi(S)=P$, and $(a,1)\in S$ if and only if $a\in L$. So $P$ and $L$ are determined by $S$. If
$S(P,L,x)=S(P,L,x_1)$, then $(x(p),p)\in S(P,L,x_1)$, and so $x(p)-x_1(p)\in L$ for all $p\in P$. Conversely, under this condition the two
sets are equal.

(3) By (2) the group $S$ is an extension of $P$ by $L$, and $s(p)=(x(p),p)$ is a normalised section of it. The action of $P$ on $L$ is the
given one by {eq}`eq-action-in-coordinates`, and by {eq}`eq-product-in-coordinates` we have $s(p)s(t)=(\beta_x(p,t),1)\,s(pt)$. So by
{prf:ref}`thm-extensions-second-cohomology`(1), $\beta_x$ is a normalised $2$-cocycle, and $(v,p)\mapsto(v,1)(x(p),p)=(v+x(p),p)$ is an
isomorphism from $L\times_{\beta_x}P$ to $S$. The index is given by {prf:ref}`prop-index-of-image`(1).

(4) For a function $x\colon P\to A$ let $\bar x\colon P\to A/L$ be the induced function. By (1) and (2) the subgroups in question are the
groups $S(P,L,x)$ for the functions $x$ with $x(1)=0$ and

$$
\bar x(p)+p\,\bar x(t)-\bar x(pt)=-\bar\beta(p,t)\qquad(p,t\in P).
$$ (eq-cochain-for-subgroup)

This equation says that $\bar\beta=\delta^1(-\bar x)$. So the class of $\bar\beta$ is zero if there is such a subgroup. Conversely, if the
class is zero, there is a function $y\colon P\to A/L$ with $\bar\beta=\delta^1(-y)$. For $p=t=1$ this gives $y(1)=0$. So there is a function
$x$ with $\bar x=y$ and $x(1)=0$, and it defines a subgroup. The difference of two solutions $\bar x$ and $\bar x_0$ of
{eq}`eq-cochain-for-subgroup` is a function $D$ with $D(pt)=D(p)+pD(t)$, and $\bar x_0+D$ is a solution for every $D\in\mathrm{Der}(P,A/L)$.
By (2) the subgroup $S(P,L,x)$ depends only on $\bar x$ and determines $\bar x$.

(5) The group $P=\pi(S)$ is generated by the elements $\pi(y_i,\sigma_i)=\sigma_i$. The set $R=\{(x(p),p):p\in P\}$ contains the identity
element $(0,1)$ and exactly one element of every coset of $L$ in $S$. So by {prf:ref}`thm-schreier-lemma` the group $L$ is generated by the
elements

$$
(x(p),p)(y_i,\sigma_i)\,(x(p\sigma_i),p\sigma_i)^{-1}=\bigl(x(p)+p\,y_i+\beta(p,\sigma_i)-x(p\sigma_i),\,1\bigr),
$$

where the equation follows from {eq}`eq-difference-in-a-coset`.
:::

Let $H=\mathbb{Z}^r\times_\beta Q$ be the group of extension data, and let $S$ be the subgroup generated by finitely many given elements
$(y_i,\sigma_i)$. Since $Q$ is finite, every element $p$ of $P=\pi(S)$ is a product of elements $\sigma_i$. The corresponding product of the
elements $(y_i,\sigma_i)$ is an element $(x(p),p)$ of $S$. So one can compute $P$, the vectors $x(p)$, and, by item (5), a finite set of
generators of $L=S\cap\mathbb{Z}^r$. By {eq}`eq-subgroup-coordinates` an element $(a,q)$ of $H$ belongs to $S$ if and only if $q\in P$ and
the vector $a-x(q)$ is a linear combination of these generators with integer coefficients. This is a question on the solvability of a system
of linear equations in integers, which can be decided with the Hermite normal form ([](#sec-hermite-normal-form)). An element $g$ belongs to
the coset $cS$ if and only if $c^{-1}g\in S$. So the same method decides membership in cosets.

:::{prf:example} Subgroups with given projection
:label: ex-subgroups-infinite-dihedral

Let $C_2=\{1,t\}$.

1. Let $H=\mathbb{Z}\rtimes C_2$ be the infinite dihedral group with $tx=-x$. The subgroups $L$ of $\mathbb{Z}$ are the groups $k\mathbb{Z}$
   with $k\ge0$, and all of them are invariant under $C_2$. The subgroups of $H$ with $P=\{1\}$ are the groups $k\mathbb{Z}\times\{1\}$.
   Their index is $2k$ for $k\ge1$, and it is infinite for $k=0$. Now let $P=C_2$, and let $x\colon C_2\to\mathbb{Z}$ be a function with
   $x(1)=0$. Then $\beta_x(t,t)=x(t)-x(t)=0$, and the other values of $\beta_x$ are also zero. So every integer $j=x(t)$ gives a subgroup

   $$
   S_{k,j}=\{(kn,1):n\in\mathbb{Z}\}\cup\{(j+kn,t):n\in\mathbb{Z}\},
   $$

   which depends only on $k$ and on the residue class of $j$ modulo $k$. For $k\ge1$ it is isomorphic to $k\mathbb{Z}\rtimes C_2$ and thus
   to $H$, and it has the index $k$. For $k=0$ it is a group of order $2$. So $H$ has $n$ subgroups of index $n$ if $n\ge1$ is odd, and
   $n+1$ if $n$ is even.
1. Let $C_2$ act trivially on $\mathbb{Z}$, let $\beta(t,t)=1$, and let $H=\mathbb{Z}\times_\beta C_2$. Then $\beta_x(t,t)=2x(t)+1$. Let
   $k\ge0$ be an integer. There is a subgroup $S$ with $\pi(S)=C_2$ and $S\cap\mathbb{Z}=k\mathbb{Z}$ if and only if the congruence
   $2j+1\equiv0$ modulo $k$ has a solution $j\in\mathbb{Z}$, that is, if and only if $k$ is odd. The isomorphism $(x,t^i)\mapsto2x+i$ from
   $H$ to $\mathbb{Z}$, where $i\in\{0,1\}$, maps this subgroup to $k\mathbb{Z}$.
:::

:::{prf:proposition} Finite subgroups
:label: prop-finite-subgroups-virtually-abelian

Let $H$ be a finitely generated virtually abelian group, let $A$ be a normal subgroup of finite index that is a free abelian group of finite
rank, and let $\pi\colon H\to Q=H/A$ be the projection.

1. Every finite subgroup $F$ of $H$ is mapped isomorphically to $\pi(F)$ by $\pi$. In particular its order divides $[H:A]$.
1. There are only finitely many conjugacy classes of finite subgroups of $H$. More precisely, let $P$ be a subgroup of $Q$. If there is a
   finite subgroup $F$ with $\pi(F)=P$, then the number of classes of such subgroups under conjugation by elements of $A$ is the order of
   the finite group $H^1(P;A)$.
:::

:::{prf:proof}
(1) The kernel of the restriction of $\pi$ to $F$ is $F\cap A$. It is a finite subgroup of a torsion-free group, and so it is trivial. The
order of the subgroup $\pi(F)$ of $Q$ divides $|Q|$ by {prf:ref}`thm-lagrange`(1).

(2) Let $E=\pi^{-1}(P)$. It is an extension of $P$ by $A$. If $F$ is a finite subgroup with $\pi(F)=P$, then $F\cap A=\{1\}$ by (1), and
$AF=E$. So $F$ is a complement of $A$ in $E$. Conversely, a complement of $A$ in $E$ is isomorphic to $P$ and mapped onto $P$ by $\pi$.
Suppose that there is such a subgroup. By {prf:ref}`prop-split-extensions`(3) the complements of $A$ in $E$ are the images of the splittings
of $E$. In particular there is a splitting, and we can assume that $E=A\rtimes P$ by {prf:ref}`prop-split-extensions`(2). Conjugation by an
element $a\in A$ induces the identity map of $P$. So it maps the image of a splitting $s$ to the image of the splitting $p\mapsto
a\,s(p)\,a^{-1}$. By {prf:ref}`prop-splittings-first-cohomology`(2) the classes under conjugation by $A$ correspond bijectively to the
elements of $H^1(P;A)$. This group is finite by {prf:ref}`thm-homology-finite-groups`(3), because $P$ is finite and $A$ is finitely
generated. Since $Q$ has only finitely many subgroups $P$, the first assertion follows.
:::

For $H=\mathbb{Z}\rtimes C_2$ the subgroups of order $2$ are the groups $S_{0,j}$ of {prf:ref}`ex-subgroups-infinite-dihedral`(1). We have
$(a,1)(j,t)(a,1)^{-1}=(j+2a,t)$. So they form two classes, one for even $j$ and one for odd $j$, although there are infinitely many of them.
Compare {prf:ref}`ex-semidirect-dihedral`(4).

(sec-centre-virtually-abelian)=
## The centre and the abelianisation

:::{prf:proposition} Ranks of the centre and of the abelianisation
:label: prop-centre-and-abelianisation

Let $H$ be a finitely generated virtually abelian group, let $A$ be a normal subgroup of finite index that is a free abelian group of finite
rank, and let $Q=H/A$. Then $Z(H)\cap A=A^Q$ is the group of the invariant elements of $A$, and

$$
h(Z(H))=h(H/H')=\operatorname{rank}A^Q.
$$

In particular $Z(H)$ is infinite if and only if $H/H'$ is infinite, and if and only if there is an element $a\ne0$ in $A$ with $qa=a$ for
all $q\in Q$.
:::

:::{prf:proof}
An element $a\in A$ commutes with $g\in H$ if and only if the class of $g$ in $Q$ fixes $a$. So $Z(H)\cap A=A^Q$, and
$h(Z(H))=\operatorname{rank}A^Q$ by {prf:ref}`prop-hirsch-rank`(1).

Let $I$ be the subgroup of $A$ that is generated by the elements $qa-a$ with $q\in Q$ and $a\in A$. If $g\in H$ has the class $q$, then
$qa-a$ is the commutator $[g,a]$. So $I\subseteq H'$. For $t\in Q$ we have $t(qa-a)=(tqt^{-1})(ta)-ta$. So $I$ is invariant under $Q$, and
it is a normal subgroup of $H$. The image of $A$ in $H/I$ is a central subgroup of finite index. By {prf:ref}`thm-schur-centre`(2) the
commutator subgroup of $H/I$ is finite. It is $H'/I$. So $I$ has finite index in $H'$, and $h(H')=h(I)=\operatorname{rank}I$ by
{prf:ref}`prop-hirsch-rank`(2). From {prf:ref}`prop-hirsch-rank`(3) we get $h(H/H')=\operatorname{rank}A-\operatorname{rank}I$.

Let $m=|Q|$, and let $N\colon A\to A$ be the homomorphism with $N(a)=\sum_{q\in Q}qa$. We have $N(qa)=N(a)$ for $q\in Q$, and so
$I\subseteq\ker N$. If $N(a)=0$, then $ma=\sum_{q\in Q}(a-qa)\in I$. So $(\ker N)/I$ is a torsion group. Moreover $N(A)\subseteq A^Q$, and
$N(a)=ma$ for $a\in A^Q$. So $A^Q/N(A)$ is a torsion group as well. By {prf:ref}`prop-rank-zero-and-torsion`(2) and
{prf:ref}`thm-additivity-of-rank`(2)

$$
\operatorname{rank}A-\operatorname{rank}I=\operatorname{rank}A-\operatorname{rank}(\ker N)=\operatorname{rank}N(A)=\operatorname{rank}A^Q.
$$

The last assertion follows, because a finitely generated virtually abelian group is infinite if and only if its Hirsch rank is positive
({prf:ref}`prop-hirsch-rank`(4)), and because $A^Q$ is torsion-free.
:::

The next result treats the case $A^Q=A$, in which the centre has finite index. Schur's theorem ({prf:ref}`thm-schur-centre`) says that then
the commutator subgroup is finite.

:::{prf:proposition} Finitely generated groups whose centre has finite index
:label: prop-finite-index-centre-embedding

For a finitely generated group $H$ the following conditions are equivalent:

- (a) the centre $Z(H)$ has finite index in $H$;
- (b) the commutator subgroup $H'$ is finite;
- (c) every conjugacy class of $H$ is finite;
- (d) $H$ is isomorphic to a subgroup of $B\times F$ for an abelian group $B$ and a finite group $F$;
- (e) $H$ is virtually abelian, and every normal subgroup of finite index in $H$ that is a free abelian group of finite rank is contained in
  $Z(H)$;
- (f) $H$ has a subgroup $A$ of finite index that is a free abelian group of finite rank and is contained in $Z(H)$.

In this case let $A$ be as in (f), and let $r=h(H)$ be its rank. Let $Q=H/A$ and $m=|Q|$. For every $q\in Q$ let $s(q)$ be an element of the
coset $q$, with $s(1)=1$. Let $\beta(q,t)=s(q)s(t)s(qt)^{-1}\in A$ and $b(q)=\sum_{u\in Q}\beta(q,u)$. Then

$$
H\to A\times Q,\qquad a\,s(q)\mapsto(ma+b(q),\,q)\qquad(a\in A,\ q\in Q),
$$

is an injective homomorphism, and the index of its image is $m^r$. So in (d) one can take $B=\mathbb{Z}^{h(H)}$.
:::

:::{prf:proof}
*(a) implies (b).* This is {prf:ref}`thm-schur-centre`(2).

*(b) implies (c).* The conjugates of $g\in H$ are the elements $xgx^{-1}=[x,g]g$ with $x\in H$. Their number is at most $|H'|$.

*(c) implies (a).* Let $H$ be generated by $g_1,\dots,g_n$. The number of conjugates of $g_i$ is the index of its centraliser by
{prf:ref}`thm-orbit-stabiliser`(1). So the centralisers of $g_1,\dots,g_n$ have finite index in $H$. By {eq}`eq-index-of-intersection` and
{prf:ref}`thm-lagrange`(2) their intersection has finite index too. It is the centre of $H$.

*(a) implies (e).* The abelian subgroup $Z(H)$ has finite index $n$. So $H$ is virtually abelian. Let $A$ be a normal subgroup of finite
index in $H$ that is a free abelian group of finite rank, and let $a\in A$ and $g\in H$. Then $a^n\in Z(H)$, because $H/Z(H)$ has order $n$.
The element $a_1=gag^{-1}$ belongs to $A$, and $a_1^n=ga^ng^{-1}=a^n$. So $(a_1a^{-1})^n=1$ in the abelian group $A$. Since $A$ is
torsion-free, $a_1=a$. So $a\in Z(H)$.

*(e) implies (f).* There is a normal subgroup of finite index that is a free abelian group of finite rank by
{prf:ref}`prop-normal-lattice`(1).

*(f) implies (d), and the embedding.* Let $A$ be as in (f), and let $Q$, $m$, $s$, $\beta$, and $b$ be as in the last part of the
proposition. A subgroup of the centre is normal, and $Q$ acts trivially on $A$. By {prf:ref}`thm-extensions-second-cohomology`(1), $\beta$
is a normalised $2$-cocycle, and $(a,q)\mapsto a\,s(q)$ is an isomorphism from $A\times_\beta Q$ to $H$. By
{prf:ref}`prop-extensions-of-finite-groups`(2) the map $(a,q)\mapsto(ma+b(q),q)$ is an injective homomorphism from $A\times_\beta Q$ to
$A\rtimes Q$, and the index of its image is $m^r$. Since the action is trivial, $A\rtimes Q$ is the direct product. The rank of $A$ is
$h(H)$ by the definition of the Hirsch rank.

*(d) implies (a).* Let $H$ be a subgroup of $B\times F$, and let $C=H\cap(B\times\{1\})$. The group $B\times\{1\}$ is contained in the
centre of $B\times F$. So $C\subseteq Z(H)$. The group $H/C$ is isomorphic to a subgroup of $F$. So $C$ has finite index in $H$, and so has
$Z(H)$.
:::

The proofs that (d) implies (a), that (a) implies (b), and that (b) implies (c) do not use that $H$ is finitely generated. So these
implications hold for all groups. The next example shows that none of the three converse implications holds for all groups.

:::{prf:example} Centres of finite and of infinite index
:label: ex-centre-of-finite-index

1. A torsion-free group whose centre has finite index is abelian. By {prf:ref}`thm-schur-centre`(1) every element of its commutator subgroup
   has finite order. So the Klein bottle group of {prf:ref}`ex-virtually-abelian-groups`(2) is not isomorphic to a subgroup of a product of
   an abelian group and a finite group, although it has an abelian subgroup of index $2$.
1. Let $G$ be the direct sum of infinitely many copies of the symmetric group $S_3$. An element of $G$ has only finitely many nontrivial
   components. So its conjugacy class is finite. The commutator subgroup of $G$ is the direct sum of the alternating groups $A_3$, and it is
   infinite. The centre is trivial. So (c) holds, and (a), (b), and (d) do not hold.
1. Let $p$ be a prime number, let $V$ be a vector space over $\mathbb{F}_p$ with the infinite basis $v_1,v_2,\dots$, and for
   $v=\sum_ia_iv_i$ and $w=\sum_ib_iv_i$ in $V$ let $v\cdot w=\sum_ia_ib_i\in\mathbb{F}_p$. The set $G=V\times V\times\mathbb{F}_p$ with the
   multiplication $(v,w,c)(v',w',c')=(v+v',\,w+w',\,c+c'+v\cdot w')$ is a group. The commutator of $(v,w,c)$ and $(v',w',c')$ is
   $(0,0,\,v\cdot w'-v'\cdot w)$. So $G'=\{0\}\times\{0\}\times\mathbb{F}_p$ is finite. The centre is equal to $G'$, and it has infinite
   index. So (b) and (c) hold, and (a) and (d) do not hold.
1. Let $Q_8=\{\pm1,\pm i,\pm j,\pm k\}$ be the quaternion group, let $C$ be the additive group $\mathbb{Z}[\tfrac12]/\mathbb{Z}$, and let
   $z\in C$ be the class of $\tfrac12$. Let $H$ be the quotient of $C\times Q_8$ by the central subgroup $\{(0,1),(z,-1)\}$. The image of
   $C\times\{\pm1\}$ in $H$ is central and has index $4$. So the centre of $H$ has finite index. Suppose that $f\colon H\to B\times F$ is a
   homomorphism, where $B$ is an abelian group and $F$ is a finite group. Let $c$ be the image of $(0,-1)$ in $H$. Then $c\ne1$, and $c$ is
   also the image of $(z,1)$. Since $-1=iji^{-1}j^{-1}$ in $Q_8$, the element $c$ is a commutator, and the component of $f(c)$ in $B$ is
   trivial. For every $n\ge1$, every element of $C$ is $n$ times an element of $C$. This is clear if $n$ is a power of $2$. If $n$ is odd,
   it holds because the order of every element of $C$ is a power of $2$, and the general case follows from these two. So every homomorphism
   from $C$ to a finite group of order $n$ is trivial, and the component of $f(c)$ in $F$ is trivial. So $f(c)=1$, and $f$ is not injective.
   Hence (a), (b), and (c) hold for $H$, and (d) does not hold.
:::

% history

The invariant that is called Hirsch rank on this page belongs to the theory of polycyclic groups. These are the groups with a finite series
in which every group is normal in the next one with a cyclic quotient. Hirsch began their study in 1938 in the first of a series of papers
on infinite soluble groups {cite:p}`Hirsch1938`, (p. 152 of {cite}`Robinson1996`). The number of infinite cyclic quotients is called the
Hirsch length by Robinson (5.4.13, p. 152 of {cite}`Robinson1996`) and the Hirsch number by Druţu and Kapovich (p. 488 of
{cite}`DrutuKapovich2018`). Its behaviour for quotients and for subgroups of finite index is the subject of two exercises in the book of
Robinson (Exercises 5.4.9 and 5.4.10, p. 157 of {cite}`Robinson1996`). Hirsch also proved that polycyclic groups are residually finite.
Gruenberg quotes this theorem in 1957 from the third paper of the series, which appeared in 1946, and gives a shorter proof that he
attributes to P. Hall {cite:p}`Hirsch1946`, (pp. 37–38 of {cite}`Gruenberg1957`). Druţu and Kapovich refer to the second paper of the series
for it (Theorem 13.76, p. 486 of {cite}`DrutuKapovich2018`).

Groups in which all conjugacy classes are finite are called FC-groups. By a theorem of B. H. Neumann the commutator subgroup of a group is
finite if and only if the sizes of the conjugacy classes are bounded (14.5.11, p. 444 of {cite}`Robinson1996`), and Robinson also attributes
to him the result that the finitely generated FC-groups are the finitely generated groups whose centre has finite index (Exercise 14.5.2, p.
448 of {cite}`Robinson1996`). An analogue of condition (d) in {prf:ref}`prop-finite-index-centre-embedding` for arbitrary groups is in the
book of Robinson: the FC-groups are, up to isomorphism, the subgroups of the products of a torsion-free abelian group and a torsion group
that is the union of its finite normal subgroups (14.5.8 and 14.5.10, pp. 443–444 of {cite}`Robinson1996`).

Finite quotients do not determine a finitely generated virtually abelian group up to isomorphism. Baumslag gave in 1974 pairs of groups that
are not isomorphic, have the same finite quotients, and are extensions of an infinite cyclic group by a finite cyclic group (Theorem, p. 249
of {cite}`Baumslag1974`), (pp. 62–63 of {cite}`FriedlLoeh2021`). Friedl and Löh studied in 2021 the question whether a finitely presented
group has a surjective homomorphism onto a given virtually abelian group. Their paper contains a proof of the existence of normal free
abelian subgroups of finite index (Proposition 2.2, pp. 63–64 of {cite}`FriedlLoeh2021`) and an algorithm that computes extension data from
a finite presentation of a virtually abelian group (Proposition 5.4, pp. 74–76 of {cite}`FriedlLoeh2021`). They asked whether the question
can be decided uniformly for the subgroups of the products of a finitely generated abelian group and a finite group (Question 1.6, p. 62 of
{cite}`FriedlLoeh2021`). By {prf:ref}`prop-finite-index-centre-embedding` these are the finitely generated groups whose centre has finite
index.

This characterisation, with the embedding, is taken from a preprint of Lupini on epimorphisms onto virtually abelian groups (Section 6 of
{cite}`LupiniEpimorphism2026`). The definition of the Hirsch rank in the form of {prf:ref}`def-hirsch-rank`, the formula for the index of an
image in {prf:ref}`prop-index-of-image`, and the coordinates of subgroups in {prf:ref}`prop-subgroup-coordinates`, except item (4), are
taken from the same preprint (Theorems 7.1 and 11.14 and Proposition 11.19 of {cite}`LupiniEpimorphism2026`). The preprint has not been
refereed. The statements are proved here in full.

% formalisation-note

In Lean, Mathlib defines virtually nilpotent groups in `Mathlib/GroupTheory/Nilpotent.lean`. The file `SpecificGroups/VirtuallyCyclic.lean`
by Octavian Halmaghi, in the same directory, defines virtually cyclic groups. It proves that such a group has a normal cyclic subgroup of
finite index and that subgroups and quotients of virtually cyclic groups are virtually cyclic. The index of the image of a subgroup under a
homomorphism is computed in `Mathlib/GroupTheory/Index.lean` by Thomas Browning. In the file `Commutator/Finite.lean` by Jordan Brown,
Thomas Browning, and Patrick Lutz, in the same directory, there is a proof that the centre of a finitely generated group with finitely many
commutators has finite index. That a group whose centre has finite index has a finite commutator subgroup is proved in the
PaperFormalizerToolkit, in the file `CompactDerivedFiniteExtension.lean` in a subdirectory of `Toolkit/Staging`. The linked declarations do
not cover virtually abelian groups in general, the Hirsch rank, extension data, the coordinates of subgroups, and the embeddings of
{prf:ref}`cor-virtually-abelian-linear` and {prf:ref}`prop-finite-index-centre-embedding`.
