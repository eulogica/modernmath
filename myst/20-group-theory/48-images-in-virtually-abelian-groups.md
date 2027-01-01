(sec-images-virtually-abelian)=
# Images, embeddings, and subgroups of virtually abelian groups

The subgroups of a finitely generated virtually abelian group fall into finitely many isomorphism types, and algorithms compute these types,
decide which of them are images of a given finitely presented group, and decide whether one such group embeds in another.

A group is virtually abelian if it has an abelian subgroup of finite index. A finitely generated group $H$ of this kind has a normal
subgroup $A$ of finite index that is a free abelian group of finite rank. The size of a subgroup $J$ of $H$ is measured by two numbers. The
first one is the Hirsch rank of $J$, which is the rank of the free abelian group $J\cap A$. It is equal to the rank of $A$ if and only if
$J$ has finite index in $H$, and in this case the second number is this index. The homomorphisms from a finitely presented group $G$ to $H$
that induce a given homomorphism from $G$ to the finite group $H/A$ correspond to the solutions of a system of linear equations over the
integers. So they form a family that depends on finitely many integral parameters, and the Hirsch rank of the image is the rank of a matrix
whose entries are polynomials of degree at most one in the parameters. This rank takes its largest value at all points at which a certain
nonzero polynomial does not vanish, and a point of this kind can be found in a finite grid. In this way an algorithm finds the largest
Hirsch rank of an image, and it decides whether there is an injective homomorphism. The least index of an image is more difficult. Here an
algorithm has to decide which of the finitely many subgroups of a bounded index are images of $G$, and this is the epimorphism problem.

For example, let $H$ be the infinite dihedral group, that is, the group of the maps $x\mapsto x+n$ and $x\mapsto n-x$ from $\mathbb{Z}$ to
itself with $n\in\mathbb{Z}$. A homomorphism from $\mathbb{Z}$ to $H$ is given by the image of the number $1$. If this image is the map
$x\mapsto x+n$ with $n\neq0$, then the homomorphism is injective, and its image has the index $2|n|$ in $H$. If it is a map $x\mapsto n-x$,
then the image is a group of order $2$. So the largest Hirsch rank of an image is $1$, and the least index is $2$. Every subgroup of $H$ is
trivial, a group of order $2$, infinite cyclic, or isomorphic to $H$. The first three types are images of $\mathbb{Z}$, and the last one is
not, because $H$ is not cyclic.

This page contains, as its main results, an algorithm that computes the largest Hirsch rank and the least index of the images of the
homomorphisms from a finitely presented group to a virtually abelian group, also for homomorphisms with prescribed values
({prf:ref}`thm-largest-image`); an algorithm that decides whether a virtually abelian group embeds in another one and computes the least
index of the image of an embedding ({prf:ref}`thm-embedding-virtually-abelian`); the finiteness of the number of isomorphism types of
subgroups, with an algorithm that computes the types ({prf:ref}`thm-subgroup-types`); and the determination of the types that are images of
a given group ({prf:ref}`cor-types-of-images`).

It also contains the definition of the conditions that are imposed on homomorphisms ({prf:ref}`def-word-conditions`) and their restriction
to subgroups ({prf:ref}`lem-restriction-of-word-conditions`); a description of the homomorphisms with a given projection to the finite
quotient ({prf:ref}`lem-homomorphisms-with-given-projection`), their parametrisation ({prf:ref}`lem-affine-families-of-homomorphisms`), and
the largest rank in such a family ({prf:ref}`lem-rank-in-affine-families`); a formula for this rank in terms of the multiplicities of simple
modules ({prf:ref}`prop-largest-rank-given-projection`); coordinates for the subgroups of finite index and a bound for their number
({prf:ref}`prop-subgroups-of-bounded-index`); a finite list of the extensions of a finite group by free abelian groups of a given rank
({prf:ref}`prop-list-of-virtually-abelian-groups`); remarks on equations with coefficients in $H$
({prf:ref}`rem-equations-with-coefficients`) and on the assumptions of the embedding theorem ({prf:ref}`rem-embedding-assumptions`); and
examples of images ({prf:ref}`ex-images-of-free-group`), of two groups that embed in each other without being isomorphic
({prf:ref}`ex-mutual-embeddings`), and of lists of subgroups ({prf:ref}`ex-types-of-subgroups`).

**Conventions.** Groups are written multiplicatively with the identity $1$, and modules are written additively. On this page $Q$ is a finite
group. $Q$-lattices and $Q$-maps are those of {prf:ref}`def-lattice-over-finite-group`. For a function $b\colon P\to A$ from a group $P$ to
a $\mathbb{Z}P$-module let $(\delta^1b)(p,t)=p\,b(t)-b(pt)+b(p)$. For a normalised $2$-cocycle $\beta$ of $Q$ with values in a $Q$-lattice
$A$ the group $A\times_\beta Q$ consists of the pairs $(a,q)$ with $a\in A$ and $q\in Q$, and $(a,q)(b,t)=(a+qb+\beta(q,t),qt)$
({prf:ref}`def-two-cocycle`). Its projection is the homomorphism $\pi(a,q)=q$. The kernel $A\times\{1\}$ of $\pi$ is identified with $A$,
and it has the finite index $|Q|$. If $P$ is a subgroup of $Q$, then $A$ is also a $P$-lattice, the restriction of $\beta$ to $P\times P$ is
a normalised $2$-cocycle, which is written $\beta$ too, and $A\times_\beta P$ is the subgroup $\pi^{-1}(P)$ of $A\times_\beta Q$. For
extension data $(Q,\rho,\beta)$ of rank $r$ ({prf:ref}`def-extension-data`) the group $\mathbb{Z}^r$ is regarded as the $Q$-lattice with the
action $qa=\rho(q)a$, so that the group of the extension data is $\mathbb{Z}^r\times_\beta Q$. Its Hirsch rank is $r$.

The rank of an integral matrix is its rank as a matrix over $\mathbb{Q}$, and the rank of a homomorphism between free abelian groups of
finite rank is the rank of its image, which is the rank of its matrix. The Hirsch rank of a group $J$ is written $h(J)$
({prf:ref}`def-hirsch-rank`). If $J$ is a subgroup of $H=A\times_\beta Q$, then $h(J)$ is the rank of $J\cap A$, and $J$ has finite index in
$H$ if and only if $h(J)=h(H)$ ({prf:ref}`prop-hirsch-rank`(1) and (2)). The subgroups of a finitely generated virtually abelian group are
finitely generated and virtually abelian, by the same proposition. Two groups have the same *isomorphism type* if they are isomorphic.

Finite presentations $\mathcal{P}$, the groups $G(\mathcal{P})$ that they define, words in the generators of $\mathcal{P}$, and
multiplication tables are those of {prf:ref}`def-problem-for-presentations`. The images of $x_1,\dots,x_k$ in $G(\mathcal{P})$ are written
$x_1,\dots,x_k$ too, and a word in the place of an element of $G(\mathcal{P})$ stands for the element that it represents. An algorithm is a
partial recursive function ({prf:ref}`def-partial-recursive`) between sets of finite objects. It computes something *under an assumption* if
it halts with the correct result on every input that satisfies the assumption. Finite groups are given by multiplication tables, and
extension data by the table of $Q$, the matrices $\rho(q)$, and the vectors $\beta(q,t)$. A homomorphism from $G(\mathcal{P})$ is given by
the images of the generators, which are words if the target is defined by a finite presentation. A homomorphism from
$\mathbb{Z}^r\times_\beta Q$ is given by the images of the elements $(e_i,1)$ and $(0,q)$ with $1\leq i\leq r$ and $q\in Q$, where
$e_1,\dots,e_r$ is the standard basis of $\mathbb{Z}^r$. These elements generate the group, because $(a,q)=(a,1)(0,q)$. Groups that are
given by extension data are included in all statements on finite presentations, because {prf:ref}`cor-presentation-from-cocycle` computes a
finite presentation of $\mathbb{Z}^r\times_\beta Q$.

(sec-homomorphisms-given-projection)=
## Homomorphisms with a given projection

The conditions that are imposed on homomorphisms on this page prescribe the values of some words, exclude values of other words, and
restrict the images of the generators in a finite quotient of the target.

:::{prf:definition} Word conditions
:label: def-word-conditions

Let $\mathcal{P}$ be a finite presentation with the generators $x_1,\dots,x_k$, and let $H$ be a group. *Word conditions* $\mathcal{C}$ for
homomorphisms from $G(\mathcal{P})$ to $H$ consist of

- words $w_1,\dots,w_c$ and $w'_1,\dots,w'_d$ in the generators of $\mathcal{P}$ and elements $g_1,\dots,g_c$ and $g'_1,\dots,g'_d$ of $H$,
  with $c,d\geq0$;
- a finite group $D$, a homomorphism $\theta\colon H\to D$, and a subset $\Theta\subseteq D^k$.

A homomorphism $\psi\colon G(\mathcal{P})\to H$ *satisfies* $\mathcal{C}$ if

1. $\psi(w_i)=g_i$ for $1\leq i\leq c$;
1. $\psi(w'_j)\neq g'_j$ for $1\leq j\leq d$;
1. $(\theta(\psi(x_1)),\dots,\theta(\psi(x_k)))\in\Theta$.

The pairs $(w_i,g_i)$ are the *equations* of $\mathcal{C}$, and the pairs $(w'_j,g'_j)$ are its *inequations*. If $c=d=0$, $D$ is trivial,
and $\Theta=D^k$, then every homomorphism satisfies $\mathcal{C}$. In this case the conditions are called *void*.
:::

Conditions that require the value of a word to lie in a given coset of a subgroup of finite index are of the form (3); compare
{prf:ref}`rem-finite-index-conditions`. The next lemma describes what the conditions mean for homomorphisms into a subgroup of $H$.

:::{prf:lemma} Restriction of word conditions
:label: lem-restriction-of-word-conditions

Let $\mathcal{C}$ be word conditions for homomorphisms from $G=G(\mathcal{P})$ to $H$, with the notation of {prf:ref}`def-word-conditions`,
and let $\iota\colon E\to H$ be an injective homomorphism of groups.

1. If $g_i\notin\iota(E)$ for some $i\leq c$, then no homomorphism $\psi\colon G\to H$ with $\psi(G)\subseteq\iota(E)$ satisfies
   $\mathcal{C}$.
1. Let $g_i\in\iota(E)$ for all $i\leq c$. Let $\iota^*\mathcal{C}$ be the word conditions for homomorphisms from $G$ to $E$ with the
   equations $(w_i,\iota^{-1}(g_i))$ for $1\leq i\leq c$, with the inequations $(w'_j,\iota^{-1}(g'_j))$ for those $j\leq d$ for which
   $g'_j\in\iota(E)$, and with the group $D$, the homomorphism $\theta\circ\iota$, and the set $\Theta$. Then
   $\psi_1\mapsto\iota\circ\psi_1$ is a bijection from the set of the homomorphisms $G\to E$ that satisfy $\iota^*\mathcal{C}$ to the set of
   the homomorphisms $\psi\colon G\to H$ that satisfy $\mathcal{C}$ and for which $\psi(G)\subseteq\iota(E)$.
:::

:::{prf:proof}
Item (1) holds because $\psi(w_i)\in\psi(G)$. The map $\psi_1\mapsto\iota\circ\psi_1$ is a bijection from the set of all homomorphisms $G\to
E$ to the set of the homomorphisms $\psi\colon G\to H$ with $\psi(G)\subseteq\iota(E)$, because $\iota$ is injective. Let
$\psi=\iota\circ\psi_1$. For $i\leq c$ we have $\psi(w_i)=g_i$ if and only if $\psi_1(w_i)=\iota^{-1}(g_i)$. If $g'_j\in\iota(E)$, then
$\psi(w'_j)\neq g'_j$ if and only if $\psi_1(w'_j)\neq\iota^{-1}(g'_j)$. If $g'_j\notin\iota(E)$, then $\psi(w'_j)\neq g'_j$ holds, because
$\psi(w'_j)\in\iota(E)$. Finally $\theta\circ\psi=(\theta\circ\iota)\circ\psi_1$. So $\psi$ satisfies $\mathcal{C}$ if and only if $\psi_1$
satisfies $\iota^*\mathcal{C}$.
:::

A homomorphism $\psi$ from a group $G$ to $A\times_\beta Q$ induces the homomorphism $\pi\circ\psi$ from $G$ to the finite group $Q$. The
next lemma describes all homomorphisms $\psi$ for which this projection is given. It follows from the description of the lifts of a
surjective homomorphism in {prf:ref}`prop-lifting-epimorphisms`, because $\psi$ takes its values in the group $A\times_\beta P$, where $P$
is the image of the projection.

:::{prf:lemma} Homomorphisms with a given projection
:label: lem-homomorphisms-with-given-projection

Let $G$ be a finitely generated group, let $Q$ be a finite group, let $A$ be a $Q$-lattice, and let $\beta$ be a normalised $2$-cocycle of
$Q$ with values in $A$. Let $H=A\times_\beta Q$ with the projection $\pi$. Let $\varphi\colon G\to Q$ be a homomorphism, $P=\varphi(G)$, and
$K=\ker\varphi$. Let $\kappa\colon K\to M$, the elements $s(p)\in G$, and the normalised $2$-cocycle $\alpha$ of $P$ with values in the
$P$-lattice $M$ be those that {prf:ref}`prop-kernel-lattice` assigns to the surjective homomorphism $\varphi\colon G\to P$.

1. The homomorphisms $\psi\colon G\to H$ with $\pi\circ\psi=\varphi$ correspond bijectively to the pairs $(f,b)$ of a $P$-map $f\colon M\to
   A$ and a function $b\colon P\to A$ with

   $$
   f(\alpha(p,t))-\beta(p,t)=b(p)+p\,b(t)-b(pt)\qquad(p,t\in P).
   $$ (eq-cochain-of-given-projection)

   The homomorphism that belongs to $(f,b)$ is given by

   $$
   \psi(g)=\bigl(f(\kappa(g\,s(\varphi(g))^{-1}))+b(\varphi(g)),\,\varphi(g)\bigr)\qquad(g\in G).
   $$ (eq-homomorphism-of-pair)
1. Let $\psi$ belong to the pair $(f,b)$. Then $\psi(G)\cap A=f(M)$ and $h(\psi(G))=\operatorname{rank}f(M)$. The image $\psi(G)$ has finite
   index in $H$ if and only if $\operatorname{rank}f(M)=\operatorname{rank}A$, and in this case $[H:\psi(G)]=[Q:P]\cdot[A:f(M)]$.
1. Let $\psi$ belong to the pair $(f,b)$. Then $\psi$ is injective if and only if the group $K$ is abelian and torsion-free and $f$ is
   injective.
:::

:::{prf:proof}
(1) and (2). A homomorphism $\psi\colon G\to H$ with $\pi\circ\psi=\varphi$ has its values in $\pi^{-1}(P)=A\times_\beta P$. So (1) and the
equation $\{a\in A:(a,1)\in\psi(G)\}=f(M)$ follow from {prf:ref}`prop-lifting-epimorphisms`(1) and (2), applied to $\varphi\colon G\to P$
and to the group $A\times_\beta P$. The group $H$ is finitely generated and virtually abelian, because $A$ has finite index in $H$. Since
$\psi(G)\cap A=f(M)$, {prf:ref}`prop-hirsch-rank`(1) and (2) shows that $h(\psi(G))=\operatorname{rank}f(M)$ and that $\psi(G)$ has finite
index if and only if this number is $h(H)=\operatorname{rank}A$. The formula for the index is {prf:ref}`prop-index-of-image`(1) for the
subgroup $\psi(G)$, whose image under $\pi$ is $P$.

(3) The kernel of $\psi$ is contained in $K=\ker(\pi\circ\psi)$. For $g\in K$ formula {eq}`eq-homomorphism-of-pair` gives
$\psi(g)=(f(\kappa(g)),1)$, because $s(1)=1$ and $b(1)=0$ by {eq}`eq-cochain-of-given-projection` for $p=t=1$. If $\psi$ is injective, then
$K$ is isomorphic to a subgroup of $A$, so it is abelian and torsion-free. Now let $K$ be abelian and torsion-free. Then $M$ is the quotient
of $K$ by the trivial torsion subgroup, so $\kappa$ is an isomorphism. Hence $\ker\psi=\{g\in K:f(\kappa(g))=0\}$ is trivial if and only if
$f$ is injective.
:::

If the group $G$ is given by a finite presentation, then the pairs $(f,b)$ of the lemma are the integral solutions of a finite system of
linear equations. The equations of word conditions can be added to this system, and the condition in the finite group $D$ depends only on
the residues of the solutions modulo $|D|$.

:::{prf:lemma} Affine families of homomorphisms
:label: lem-affine-families-of-homomorphisms

There is an algorithm for the following task. The input consists of a finite presentation $\mathcal{P}$ with the generators $x_1,\dots,x_k$,
of extension data $(Q,\rho,\beta)$ of a rank $r$ with the group $H=\mathbb{Z}^r\times_\beta Q$ and its projection $\pi\colon H\to Q$, and of
word conditions $\mathcal{C}$ for homomorphisms from $G=G(\mathcal{P})$ to $H$. The output is a finite list of *affine families*. An affine
family consists of a homomorphism $\varphi\colon G\to Q$, integers $l,n\geq0$, matrices $F_0,\dots,F_l\in M_{r,n}(\mathbb{Z})$, and vectors
$y_{i,0},\dots,y_{i,l}\in\mathbb{Z}^r$ for $1\leq i\leq k$. For $z=(z_1,\dots,z_l)\in\mathbb{Z}^l$ let

$$
F(z)=F_0+z_1F_1+\dots+z_lF_l,\qquad y_i(z)=y_{i,0}+z_1y_{i,1}+\dots+z_ly_{i,l}.
$$

The families in the list have the following properties.

1. For every family and every $z\in\mathbb{Z}^l$ there is a homomorphism $\psi_z\colon G\to H$ with $\psi_z(x_i)=(y_i(z),\varphi(x_i))$ for
   $1\leq i\leq k$, and it satisfies the conditions (1) and (3) of {prf:ref}`def-word-conditions`. Conversely, every homomorphism $G\to H$
   that satisfies these two conditions is $\psi_z$ for exactly one family of the list and exactly one element $z$ of the set $\mathbb{Z}^l$
   of this family.
1. Let $K=\ker\varphi$ and $P=\varphi(G)$. The number $n$ is the rank of the quotient of the abelian group $K_{\mathrm{ab}}$ by its torsion
   subgroup. For $z\in\mathbb{Z}^l$ we have $\pi(\psi_z(G))=P$, the group $\psi_z(G)\cap\mathbb{Z}^r$ is generated by the columns of $F(z)$,
   and $h(\psi_z(G))=\operatorname{rank}F(z)$. The image $\psi_z(G)$ has finite index in $H$ if and only if $\operatorname{rank}F(z)=r$, and
   in this case $[H:\psi_z(G)]=[Q:P]\cdot[\mathbb{Z}^r:F(z)\mathbb{Z}^n]$. The homomorphism $\psi_z$ is injective if and only if $K$ is
   abelian and torsion-free and $\operatorname{rank}F(z)=n$.
1. If a word $w$ in the generators of $\mathcal{P}$ is added to the input, the algorithm computes for every family the element $\varphi(w)$
   of $Q$ and a vector $v_w$ of $r$ polynomials of degree at most $1$ in $\mathbb{Z}[z_1,\dots,z_l]$ such that
   $\psi_z(w)=(v_w(z),\varphi(w))$ for all $z\in\mathbb{Z}^l$.
:::

:::{prf:proof}
{prf:ref}`prop-finite-quotients-enumerated` gives the finite list of the homomorphisms $\varphi\colon G\to Q$. Every homomorphism
$\psi\colon G\to H$ belongs to exactly one of them, namely to $\pi\circ\psi$. We fix $\varphi$ and compute the subgroup $P$ of $Q$ that is
generated by the elements $\varphi(x_i)$. {prf:ref}`prop-kernel-lattice`(3), applied to $\varphi\colon G\to P$, gives the rank $n$ of the
lattice $M$, a basis of $M$, by which we identify $M$ with $\mathbb{Z}^n$, the matrices $\rho_M(p)$ of the elements $p\in P$, and the
vectors $\alpha(p,t)\in\mathbb{Z}^n$. For a word $w$ it also gives $\varphi(w)$ and the vector
$u_w=\kappa(w\,s(\varphi(w))^{-1})\in\mathbb{Z}^n$.

By {prf:ref}`lem-homomorphisms-with-given-projection`(1) the homomorphisms $\psi$ with $\pi\circ\psi=\varphi$ correspond bijectively to the
pairs of a matrix $F\in M_{r,n}(\mathbb{Z})$ and a function $b\colon P\to\mathbb{Z}^r$ with

$$
F\rho_M(p)=\rho(p)F,\qquad F\alpha(p,t)-\beta(p,t)=b(p)+\rho(p)b(t)-b(pt)\qquad(p,t\in P),
$$ (eq-affine-family-system)

and for the homomorphism $\psi$ of the pair $(F,b)$ and every word $w$ we have

$$
\psi(w)=\bigl(Fu_w+b(\varphi(w)),\,\varphi(w)\bigr).
$$ (eq-value-of-word-in-family)

Let $(w_i,g_i)$ be an equation of $\mathcal{C}$. If $\pi(g_i)\neq\varphi(w_i)$, then no homomorphism with the projection $\varphi$ satisfies
this equation, and $\varphi$ does not contribute to the list. Otherwise $g_i=(a_i,\varphi(w_i))$ with $a_i\in\mathbb{Z}^r$, and the equation
holds for $\psi$ if and only if $Fu_{w_i}+b(\varphi(w_i))=a_i$. These equations for all $i\leq c$, together with
{eq}`eq-affine-family-system`, are a finite system of linear equations with integral coefficients for the $rn+r|P|$ entries of $F$ and of
the vectors $b(p)$. By {prf:ref}`lem-integral-linear-algebra`(1) we decide whether it has an integral solution. If it has none, $\varphi$
does not contribute to the list. If it has one, we compute a solution $(F_0,b_0)$ by the same item and a basis $(F_1,b_1),\dots,(F_l,b_l)$
of the group of the solutions of the homogeneous system by {prf:ref}`lem-integral-linear-algebra`(2). Then every solution is
$F(z)=F_0+\sum_jz_jF_j$, $b(z)=b_0+\sum_jz_jb_j$ for exactly one $z\in\mathbb{Z}^l$. For a word $w$ let

$$
v_w=F(z)\,u_w+b(z)(\varphi(w)),
$$

a vector of polynomials of degree at most $1$ in $z_1,\dots,z_l$. By {eq}`eq-value-of-word-in-family` the homomorphism of the solution with
the parameter $z$ maps $w$ to $(v_w(z),\varphi(w))$. With $y_i(z)=v_{x_i}(z)$ we get a family that satisfies (1) for the homomorphisms with
the projection $\varphi$, if the condition with $\Theta$ is disregarded.

Now let $u=|D|$. For $a,y\in\mathbb{Z}^r$ and $q\in Q$ we have $(y+ua,q)=(a,1)^u(y,q)$, and $\theta(a,1)^u=1$ by {prf:ref}`thm-lagrange`(3).
So $\theta(y+ua,q)=\theta(y,q)$. If two elements $z$ and $z^*$ of $\mathbb{Z}^l$ are congruent modulo $u$, then $y_i(z)-y_i(z^*)\in
u\mathbb{Z}^r$ for all $i$. So the condition with $\Theta$ holds for both homomorphisms or for none of them. We test it for the finitely
many elements $z^0\in\{0,\dots,u-1\}^l$. For each $z^0$ for which it holds we put the family with the homomorphism $\varphi$, the numbers
$l$ and $n$, and the functions $z\mapsto F(z^0+uz)$ and $z\mapsto y_i(z^0+uz)$ into the list. These functions are again of the required
form, and for a word $w$ the vector $v_w$ of the new family is $v_w(z^0+uz)$. Since every element of $\mathbb{Z}^l$ is $z^0+uz$ for exactly
one pair of $z^0\in\{0,\dots,u-1\}^l$ and $z\in\mathbb{Z}^l$, the new families satisfy (1) and (3).

The matrix $F(z)$ describes the $P$-map $M\to\mathbb{Z}^r$ of the homomorphism $\psi_z$, and $n$ is the rank of $M$, which is the quotient
of $K_{\mathrm{ab}}$ by its torsion subgroup. The map is injective if and only if the columns of $F(z)$ are linearly independent, that is,
if and only if $\operatorname{rank}F(z)=n$. So (2) is {prf:ref}`lem-homomorphisms-with-given-projection`(2) and (3), together with
$\pi(\psi_z(G))=\varphi(G)=P$.
:::

In an affine family the rank of $F(z)$ is as large as possible at all points at which a certain nonzero polynomial does not vanish. An
inequation excludes only common zeros of polynomials of degree at most $1$. So a finite number of inequations does not change the largest
rank, unless one of them excludes the whole family.

:::{prf:lemma} The largest rank in an affine family
:label: lem-rank-in-affine-families

Let $r,n,l,u\geq0$. Let $F$ be a matrix with $r$ rows and $n$ columns, and let $v_1,\dots,v_u$ be vectors with $r$ entries, where the
entries of $F$ and of the vectors are polynomials of degree at most $1$ in $\mathbb{Z}[z_1,\dots,z_l]$. Suppose that none of the vectors
$v_j$ is zero. Let $e$ be the largest integer for which $F$ has a square submatrix with $e$ rows whose determinant is not the zero
polynomial, where the determinant of the matrix without rows is $1$.

1. We have $\operatorname{rank}F(z)\leq e$ for all $z\in\mathbb{Z}^l$.
1. There is a point $z\in\{0,1,\dots,e+u\}^l$ with $\operatorname{rank}F(z)=e$ and $v_j(z)\neq0$ for $1\leq j\leq u$.
:::

:::{prf:proof}
(1) Let $z\in\mathbb{Z}^l$ and $s=\operatorname{rank}F(z)$. By {prf:ref}`prop-rank-and-minors` there is a square submatrix of $F(z)$ with
$s$ rows whose determinant is not $0$. The determinant of the corresponding submatrix of $F$ is a polynomial with a value different from $0$
at $z$. So $s\leq e$.

(2) Let $\Delta\neq0$ be the determinant of a square submatrix of $F$ with $e$ rows, and let $g_j\neq0$ be an entry of $v_j$ for $1\leq
j\leq u$. The polynomial $g=\Delta g_1\cdots g_u$ is not zero, because $\mathbb{Z}[z_1,\dots,z_l]$ is an integral domain. The polynomial
$\Delta$ is a sum of products of $e$ entries of $F$ with the signs $\pm1$, so its degree in each variable is at most $e$, and the degree of
$g$ in each variable is at most $e+u$. By {prf:ref}`lem-polynomial-vanishing-grid` there is a point $z\in\{0,\dots,e+u\}^l$ with
$g(z)\neq0$. Then $v_j(z)\neq0$ for all $j$. Since $\Delta(z)\neq0$, {prf:ref}`prop-rank-and-minors` gives $\operatorname{rank}F(z)\geq e$,
and equality holds by (1).
:::

For homomorphisms without further conditions the largest rank is determined by the vector spaces $M_{\mathbb{Q}}$ and $A_{\mathbb{Q}}$ on
which the group $P$ acts. The cocycles decide whether there is a homomorphism with the projection $\varphi$, but they have no influence on
the largest rank.

:::{prf:proposition} The largest rank for a given projection
:label: prop-largest-rank-given-projection

Let $G$, $A$, $\beta$, $H$, $\pi$, $\varphi$, $P$, and $M$ be as in {prf:ref}`lem-homomorphisms-with-given-projection`, and suppose that
there is a homomorphism $\psi_0\colon G\to H$ with $\pi\circ\psi_0=\varphi$. Let $S_1,\dots,S_t$ be simple $\mathbb{Q}P$-modules, no two of
which are isomorphic, and let $m_i,a_i\geq0$ be integers with

$$
M_{\mathbb{Q}}\cong S_1^{m_1}\oplus\dots\oplus S_t^{m_t},\qquad A_{\mathbb{Q}}\cong S_1^{a_1}\oplus\dots\oplus S_t^{a_t}
$$

as $\mathbb{Q}P$-modules. Then the largest Hirsch rank of the images of the homomorphisms $\psi\colon G\to H$ with $\pi\circ\psi=\varphi$ is

$$
R=\sum_{i=1}^t\min(m_i,a_i)\dim_{\mathbb{Q}}S_i.
$$

In particular, there is a homomorphism $\psi$ with $\pi\circ\psi=\varphi$ whose image has finite index in $H$ if and only if $a_i\leq m_i$
for $1\leq i\leq t$.
:::

:::{prf:proof}
Modules $S_i$ and numbers $m_i$ and $a_i$ as in the statement exist, because the ring $\mathbb{Q}P$ is semisimple by {prf:ref}`thm-maschke`.
Let $D_i$ be the vector space over $\mathbb{Q}$ of the $\mathbb{Q}P$-linear maps $S_i\to S_i$. It contains the identity, so $\dim D_i\geq1$.
A nonzero homomorphism between two simple modules is an isomorphism, because its kernel and its image are submodules. So for numbers
$c_1,\dots,c_t\geq0$ the space of the homomorphisms from $S_i$ to $S_1^{c_1}\oplus\dots\oplus S_t^{c_t}$ is isomorphic to $D_i^{c_i}$.

Let $\psi$ be a homomorphism with the projection $\varphi$, let $f\colon M\to A$ be its $P$-map, and let $f_{\mathbb{Q}}\colon
M_{\mathbb{Q}}\to A_{\mathbb{Q}}$ be the $\mathbb{Q}P$-linear extension of $f$, with the image $I$. By
{prf:ref}`lem-homomorphisms-with-given-projection`(2) we have $h(\psi(G))=\operatorname{rank}f(M)=\dim I$. The module $I$ is a submodule of
$A_{\mathbb{Q}}$. Since $M_{\mathbb{Q}}$ is semisimple, the kernel of $f_{\mathbb{Q}}$ has a complement, and this complement is a submodule
of $M_{\mathbb{Q}}$ that is isomorphic to $I$. By {prf:ref}`prop-semisimple-module` the module $I$ is a direct sum of simple modules, whose
number is finite because $I$ has finite dimension. Each of them is isomorphic to a submodule of $A_{\mathbb{Q}}$, so it has a nonzero
homomorphism to one of the modules $S_i$ and is isomorphic to it. Hence $I\cong S_1^{j_1}\oplus\dots\oplus S_t^{j_t}$ with integers
$j_i\geq0$. The dimension of the space of homomorphisms from $S_i$ to $I$ is $j_i\dim D_i$, and it is at most the dimension of the space of
homomorphisms from $S_i$ to $M_{\mathbb{Q}}$ and to $A_{\mathbb{Q}}$. So $j_i\leq\min(m_i,a_i)$, and $h(\psi(G))=\sum_ij_i\dim S_i\leq R$.

It remains to find a homomorphism with the value $R$. For every $i$ let $S_i^{m_i}\to S_i^{a_i}$ be the map that is the identity on the
first $\min(m_i,a_i)$ summands and zero on the others. These maps give a $\mathbb{Q}P$-linear map $g\colon M_{\mathbb{Q}}\to A_{\mathbb{Q}}$
of the rank $R$. Since $M$ is finitely generated, there is an integer $N\geq1$ with $Ng(M)\subseteq A$. Let $f'\colon M\to A$ be the
restriction of $Ng$, which is a $P$-map of the rank $R$. Let $(f_0,b_0)$ be the pair that belongs to $\psi_0$, let $m=|P|$, and let
$c(p)=\sum_{u\in P}\alpha(p,u)$ for $p\in P$. By {prf:ref}`prop-cohomology-lattice-computable`(1) we have $m\alpha=\delta^1c$. For
$x\in\mathbb{Z}$ let

$$
f_x=f_0+xm\,f',\qquad b_x=b_0+x\,(f'\circ c).
$$

Since $f'$ is a $P$-map, $f'\circ\delta^1c=\delta^1(f'\circ c)$. Therefore

$$
f_x\circ\alpha-\beta=(f_0\circ\alpha-\beta)+x\,f'\circ(m\alpha)=\delta^1b_0+x\,\delta^1(f'\circ c)=\delta^1b_x.
$$

So $(f_x,b_x)$ satisfies {eq}`eq-cochain-of-given-projection`, and it belongs to a homomorphism $\psi_x\colon G\to H$ with
$\pi\circ\psi_x=\varphi$. Let $F_0$ and $F'$ be the matrices of $f_0$ and $f'$ in bases of $M$ and $A$. By {prf:ref}`prop-rank-and-minors`
the matrix $F'$ has a square submatrix with $R$ rows and a determinant $\mu\neq0$. The determinant of the corresponding submatrix of
$F_0+xmF'$ is a polynomial in $x$ in which $x^R$ has the coefficient $m^R\mu\neq0$. So there is an integer $x$ at which it is not zero, and
then $h(\psi_x(G))=\operatorname{rank}f_x(M)\geq R$. By the first part equality holds.

The last claim follows from {prf:ref}`lem-homomorphisms-with-given-projection`(2), because $\operatorname{rank}A=\sum_ia_i\dim S_i$ is equal
to $R$ if and only if $\min(m_i,a_i)=a_i$ for all $i$.
:::

(sec-subgroups-of-bounded-index)=
## Subgroups of bounded index

A finitely generated group has only finitely many subgroups of a given finite index. For a virtually abelian group that is given by
extension data they can be listed in coordinates. A subgroup of finite index is described by its projection $P$ to $Q$, by the Hermite
normal form of its intersection with $\mathbb{Z}^r$, and by reduced representatives of the cosets that it contains.

:::{prf:proposition} Subgroups of finite index in coordinates
:label: prop-subgroups-of-bounded-index

Let $(Q,\rho,\beta)$ be extension data of rank $r$ with the group $H$, and let $m=|Q|$. For a matrix $T\in M_r(\mathbb{Z})$ in Hermite
normal form with $\det T\neq0$ let

$$
R_T=\{y\in\mathbb{Z}^r:0\leq y_i<T_{ii}\text{ for }1\leq i\leq r\}.
$$

Let $\mathcal{S}$ be the set of the triples $(P,T,x)$ of a subgroup $P$ of $Q$, a matrix $T\in M_r(\mathbb{Z})$ in Hermite normal form with
$\det T\neq0$, and a function $x\colon P\to R_T$ with $x(1)=0$ for which the matrices $T^{-1}\rho(p)T$ and the vectors $T^{-1}\beta_x(p,t)$
have integral entries for all $p,t\in P$, where

$$
\beta_x(p,t)=x(p)+\rho(p)x(t)+\beta(p,t)-x(pt).
$$

1. For $(P,T,x)\in\mathcal{S}$ the set

   $$
   J(P,T,x)=\{(a,q)\in H:q\in P\text{ and }T^{-1}(a-x(q))\in\mathbb{Z}^r\}
   $$

   is a subgroup of $H$ of the index $[Q:P]\cdot\det T$. The map $(P,T,x)\mapsto J(P,T,x)$ is a bijection from $\mathcal{S}$ to the set of
   the subgroups of finite index in $H$.
1. Let $(P,T,x)\in\mathcal{S}$, and let $\rho_T(p)=T^{-1}\rho(p)T$. Then $(P,\rho_T,T^{-1}\beta_x)$ is extension data of rank $r$, and

   $$
   \iota\colon\mathbb{Z}^r\times_{T^{-1}\beta_x}P\to H,\qquad\iota(v,p)=(Tv+x(p),\,p),
   $$

   is an injective homomorphism with the image $J(P,T,x)$. For $(a,q)\in J(P,T,x)$ we have $\iota^{-1}(a,q)=(T^{-1}(a-x(q)),\,q)$.
1. Let $B\geq1$ be an integer. The group $H$ has at most

   $$
   2^{m-1}\,B^{\,r(r+1)/2+m-1}
   $$

   subgroups whose index is at most $B$. There is an algorithm that computes from the extension data and $B$ the finite list of the triples
   $(P,T,x)\in\mathcal{S}$ with $[Q:P]\cdot\det T\leq B$.
:::

:::{prf:proof}
(1) Let $T\in M_r(\mathbb{Z})$ be in Hermite normal form with $\det T\neq0$, and let $L=T\mathbb{Z}^r$. By
{prf:ref}`prop-integral-linear-systems`(3) the matrix $T$ is upper triangular with positive diagonal entries, and $[\mathbb{Z}^r:L]=\det
T=T_{11}\cdots T_{rr}$, which is the number of elements of $R_T$. Two different elements of $R_T$ belong to different cosets of $L$. Indeed,
let $y,y'\in R_T$ with $y-y'=Tv$ and $v\in\mathbb{Z}^r\setminus\{0\}$, and let $j$ be the largest index with $v_j\neq0$. By
{prf:ref}`lem-hermite-normal-form-pivots`(1) we have $y_j-y'_j=T_{jj}v_j$, so $|y_j-y'_j|\geq T_{jj}$, a contradiction. Hence $R_T$ contains
exactly one element of every coset of $L$ in $\mathbb{Z}^r$.

For a subgroup $P$ of $Q$ the group $L$ is invariant under $P$ if and only if the matrices $T^{-1}\rho(p)T$ with $p\in P$ have integral
entries, and a vector $a\in\mathbb{Z}^r$ belongs to $L$ if and only if $T^{-1}a$ has integral entries. So for $(P,T,x)\in\mathcal{S}$ the
set $J(P,T,x)$ is the subgroup $S(P,L,x)$ of {prf:ref}`prop-subgroup-coordinates`(2). By item (3) of that proposition its index is
$[Q:P]\cdot[\mathbb{Z}^r:L]=[Q:P]\cdot\det T$. Let $J(P,T,x)=J(P_1,T_1,x_1)$ for two elements of $\mathcal{S}$. Then item (2) of that
proposition gives $P=P_1$, $T\mathbb{Z}^r=T_1\mathbb{Z}^r$, and $x(p)-x_1(p)\in T\mathbb{Z}^r$ for all $p\in P$. By the uniqueness of the
Hermite normal form ({prf:ref}`thm-hermite-normal-form`(1)) we have $T=T_1$, and then $x(p)=x_1(p)$, because both elements lie in $R_T$. So
the map is injective.

Let $J$ be a subgroup of finite index in $H$, let $P=\pi(J)$, and let $L=J\cap\mathbb{Z}^r$. By {prf:ref}`prop-index-of-image`(1) the index
$[\mathbb{Z}^r:L]$ is finite, so $L$ has the rank $r$, and its Hermite normal form is a matrix $T\in M_r(\mathbb{Z})$ with $\det T\neq0$.
For $p\in P$ the set $\{a\in\mathbb{Z}^r:(a,p)\in J\}$ is not empty, and it is a union of cosets of $L$, because $(v,1)(a,p)=(v+a,p)$. So
there is an element $x(p)\in R_T$ with $(x(p),p)\in J$. For $p=1$ this set is $L$, and $x(1)=0$. By {prf:ref}`prop-subgroup-coordinates`(1)
the group $L$ is invariant under $P$, the values of $\beta_x$ belong to $L$, and $J=S(P,L,x)$. So $(P,T,x)\in\mathcal{S}$ and $J=J(P,T,x)$.

(2) The matrices $\rho_T(p)$ with $p\in P$ are integral, and $\rho_T$ is a homomorphism from $P$ to $\operatorname{GL}_r(\mathbb{Z})$. The
map $v\mapsto Tv$ is an isomorphism from $\mathbb{Z}^r$ with the action by $\rho_T$ to the $P$-lattice $L=T\mathbb{Z}^r$, and it maps
$T^{-1}\beta_x(p,t)$ to $\beta_x(p,t)$. By {prf:ref}`prop-subgroup-coordinates`(3) the function $\beta_x$ is a normalised $2$-cocycle of $P$
with values in $L$, and $(v,p)\mapsto(v+x(p),p)$ is an isomorphism from $L\times_{\beta_x}P$ to $J(P,T,x)$. So $(P,\rho_T,T^{-1}\beta_x)$ is
extension data, and $\iota$ is the composite of the isomorphism $(v,p)\mapsto(Tv,p)$ and this isomorphism. The formula for $\iota^{-1}$
follows.

(3) By (1) we have to count triples $(P,T,x)$ with $\det T\leq B$. A subgroup $P$ of $Q$ is determined by the set of its elements different
from $1$, so there are at most $2^{m-1}$ subgroups. The matrix $T$ has $r(r+1)/2$ entries on and above the diagonal, and the others are $0$.
The diagonal entries lie in $\{1,\dots,B\}$, because their product is at most $B$, and an entry $T_{ij}$ with $i<j$ satisfies $0\leq
T_{ij}<T_{ii}\leq B$. So there are at most $B^{r(r+1)/2}$ matrices $T$. The set $R_T$ has $\det T\leq B$ elements, and so there are at most
$B^{m-1}$ functions $x$. This gives the bound. The algorithm runs through the finitely many triples with entries in these ranges and tests
the conditions in the definition of $\mathcal{S}$.
:::

For the infinite dihedral group we have $r=1$ and $m=2$, and the bound is $2B^2$. By {prf:ref}`ex-subgroups-infinite-dihedral`(1) this group
has at least $n$ subgroups of index $n$ for every $n\geq1$, so it has at least $B(B+1)/2$ subgroups whose index is at most $B$. In this case
the exponent of $B$ cannot be lowered.

(sec-largest-images)=
## Images of largest rank and of least index

:::{prf:theorem} Largest rank and least index of an image
:label: thm-largest-image

There is an algorithm for the following task. The input consists of finite presentations $\mathcal{P}_1$ and $\mathcal{P}_2$ and of word
conditions $\mathcal{C}$ for homomorphisms from $G=G(\mathcal{P}_1)$ to $H=G(\mathcal{P}_2)$. Under the assumption that $H$ is virtually
abelian, the algorithm does the following.

1. It decides whether there is a homomorphism $\psi\colon G\to H$ that satisfies $\mathcal{C}$. If there is one, it computes the largest
   Hirsch rank $h(\psi(G))$ for these homomorphisms and a homomorphism for which it is attained.
1. It decides whether there is a homomorphism $\psi\colon G\to H$ that satisfies $\mathcal{C}$ and whose image has finite index in $H$. If
   there is one, it computes the least index $[H:\psi(G)]$ for these homomorphisms and a homomorphism for which it is attained.

If $\mathcal{C}$ is void, then the trivial homomorphism satisfies $\mathcal{C}$. So in this case the largest rank in (1) always exists.
:::

:::{prf:proof}
We first replace $H$ by the group of extension data. {prf:ref}`prop-extension-from-presentation` gives extension data $(Q,\rho,\beta)$ of
rank $r=h(H)$ and an isomorphism $\iota$ from their group $E=\mathbb{Z}^r\times_\beta Q$ to $H$. It also gives words for the elements
$\iota(e_i,1)$ and $\iota(0,q)$, and it computes the pair $\iota^{-1}(g)$ for every element $g$ of $H$ that is given by a word. So the word
conditions $\iota^*\mathcal{C}$ of {prf:ref}`lem-restriction-of-word-conditions`(2) can be computed, where the values of $\theta\circ\iota$
at the elements $(e_i,1)$ and $(0,q)$ are found by evaluating words in $D$. By that lemma the homomorphisms $G\to E$ that satisfy
$\iota^*\mathcal{C}$ correspond to the homomorphisms $G\to H$ that satisfy $\mathcal{C}$, and $\iota$ maps their images onto each other. The
elements of $E$ are translated into words by means of the words for $\iota(e_i,1)$ and $\iota(0,q)$. So we can assume that
$H=\mathbb{Z}^r\times_\beta Q$ and that the elements $g_i$ and $g'_j$ of $H$ are given as pairs.

(1) We compute the affine families of {prf:ref}`lem-affine-families-of-homomorphisms` for $\mathcal{P}_1$, the extension data, and
$\mathcal{C}$. For one family let $\varphi$, $l$, $F(z)$, and $\psi_z$ be as in the lemma. Let $j\leq d$, and let $g'_j=(a'_j,q'_j)$. If
$\varphi(w'_j)\neq q'_j$, then $\psi_z(w'_j)\neq g'_j$ for all $z$. Otherwise $\psi_z(w'_j)\neq g'_j$ if and only if the vector
$v_j=v_{w'_j}-a'_j$ of polynomials of degree at most $1$ is different from $0$ at $z$. If one of these vectors is zero, then no homomorphism
of the family satisfies $\mathcal{C}$, and we delete the family. Otherwise we compute the number $e$ of
{prf:ref}`lem-rank-in-affine-families` for the matrix $F$ and the vectors $v_j$ with $\varphi(w'_j)=q'_j$, and we find a point $z$ as in
item (2) of that lemma by trying the finitely many points of the grid. By the two lemmas $e$ is the largest value of
$h(\psi_z(G))=\operatorname{rank}F(z)$ for the homomorphisms of the family that satisfy $\mathcal{C}$, and it is attained by the point that
has been found. Every homomorphism that satisfies $\mathcal{C}$ belongs to one of the families. So there is no such homomorphism if all
families have been deleted, and otherwise the largest one of the numbers $e$ is the largest rank.

(2) By {prf:ref}`prop-hirsch-rank`(2) the image of a homomorphism $\psi$ has finite index if and only if $h(\psi(G))=r$. So a homomorphism
as in (2) exists if and only if the largest rank in (1) exists and is equal to $r$. In this case let $\psi$ be the homomorphism that has
been computed in (1), with the matrix $F(z)$ and the subgroup $P$ of $Q$. By {prf:ref}`lem-affine-families-of-homomorphisms`(2) its image
has the index $B=[Q:P]\cdot[\mathbb{Z}^r:F(z)\mathbb{Z}^n]$, where the second factor is the determinant of the Hermite normal form of
$F(z)\mathbb{Z}^n$ ({prf:ref}`prop-integral-linear-systems`(3)). The least index is at most $B$.

By {prf:ref}`prop-subgroups-of-bounded-index` we compute the subgroups $J_1,\dots,J_s$ of $H$ whose index is at most $B$, in the order of
increasing index, together with extension data for groups $E_i$ and injective homomorphisms $\iota_i\colon E_i\to H$ with the images $J_i$.
Let $i\leq s$. We test whether the elements $g_1,\dots,g_c$ belong to $J_i$. If one of them does not, then no homomorphism with the image
$J_i$ satisfies $\mathcal{C}$. Otherwise the homomorphisms $\psi\colon G\to H$ with the image $J_i$ that satisfy $\mathcal{C}$ are the
homomorphisms $\iota_i\circ\psi_1$, where $\psi_1\colon G\to E_i$ is surjective and satisfies $\iota_i^*\mathcal{C}$
({prf:ref}`lem-restriction-of-word-conditions`(2)). The conditions $\iota_i^*\mathcal{C}$ are computed by the formula for $\iota_i^{-1}$ in
{prf:ref}`prop-subgroups-of-bounded-index`(2), and {prf:ref}`thm-epimorphism-inequations`, with the polynomials $R_\sigma=1$, decides
whether there is such a homomorphism $\psi_1$ and computes one. The least index is the index of the first group $J_i$ for which one exists.
There is such a group, because $\psi(G)$ is one of the groups $J_i$.
:::

When extension data for $H$ are known, item (1) uses only the finite list of the homomorphisms $G\to Q$, linear algebra over the integers,
and the enumeration of a finite grid. Item (2) rests on {prf:ref}`thm-epimorphism-inequations`, and so on the algorithms for orbits and
generators of arithmetic groups in {prf:ref}`thm-grunewald-segal-orbits` and {prf:ref}`thm-grunewald-segal-generators`, which are stated
without proof on the page on integral matrix groups. The inequations do not change the largest rank of an affine family unless they exclude
the whole family, but they can change the least index. For example, the least index of the image of a homomorphism
$\psi\colon\mathbb{Z}\to\mathbb{Z}$ is $1$, and with the inequations $\psi(1)\neq1$ and $\psi(1)\neq-1$ it is $2$.

:::{prf:example} Images of a free group of rank two
:label: ex-images-of-free-group

Let $P=\{1,z\}$ be a group of order $2$ that acts on $\mathbb{Z}^2$ by $z(y_1,y_2)=(-y_1,y_2)$, let $H=\mathbb{Z}^2\rtimes P$, and let $G$
be the free group with the basis $a,b$.

1. Let $\varphi(a)=z$ and $\varphi(b)=1$. By {prf:ref}`ex-class-condition`(3) with $\epsilon=0$ and formula {eq}`eq-homomorphism-of-pair`
   the homomorphisms $\psi\colon G\to H$ with the projection $\varphi$ are given by

   $$
   \psi(a)=((b_1,b_2),z),\qquad\psi(b)=((u,v),1)\qquad(b_1,b_2,u,v\in\mathbb{Z}),
   $$

   and the group $\psi(G)\cap\mathbb{Z}^2$ is generated by $(u,v)$, $(-u,v)$, and $(0,2b_2)$, that is, by $(u,v)$, $(0,2v)$, and $(0,2b_2)$.
   So the image has finite index if and only if $u\neq0$ and $(v,b_2)\neq(0,0)$, and in this case

   $$
   [H:\psi(G)]=2|u|\gcd(v,b_2).
   $$

   The least index is $2$. It is attained for $\psi(a)=((0,0),z)$ and $\psi(b)=((1,1),1)$, where the image consists of the elements $(y,q)$
   with $y_1\equiv y_2$ modulo $2$.
1. The vector space $M_{\mathbb{Q}}$ of the lattice $M$ of $\varphi$ has a basis of eigenvectors of $z$ with the eigenvalues $1$, $1$, and
   $-1$, and $z$ has the eigenvalues $1$ and $-1$ on $\mathbb{Q}^2$. So {prf:ref}`prop-largest-rank-given-projection` also gives the largest
   rank $1+1=2$.
1. The homomorphism $(y,q)\mapsto(y_1+2\mathbb{Z},\,y_2+2\mathbb{Z},\,q)$ from $H$ to
   $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/2\mathbb{Z}\times P$ is surjective, and its target is not generated by two elements. So $H$ is
   not an image of $G$, and $2$ is the least index of an image of $G$ in $H$ for all homomorphisms $G\to H$.
1. Consider the homomorphisms $\psi\colon G\to H$ with $\psi(b)=((3,0),1)$. If $\pi(\psi(a))=z$, then (1) with $u=3$ and $v=0$ gives the
   index $6|b_2|$ for $b_2\neq0$. If $\psi(a)=((y_1,y_2),1)$, then the image is generated by $(3,0)$ and $(y_1,y_2)$, and for $y_2\neq0$ it
   has the index $2\cdot3|y_2|$. So the least index is $6$. For the homomorphisms with $\psi(b)=1$ the image is cyclic, and its Hirsch rank
   is at most $1$. So an equation can increase the least index, and it can lower the largest rank.
:::

:::{prf:remark} Equations with coefficients in the target
:label: rem-equations-with-coefficients

Let $H=\mathbb{Z}^r\times_\beta Q$ be the group of extension data, and let $v$ be a mixed word over $H$ in $k$ variables, that is, a product
of elements of $H$, of variables, and of their inverses ({prf:ref}`def-equations-over-group`). Its value at the tuple
$(\psi(x_1),\dots,\psi(x_k))$ is an element of $H$. The algorithm of {prf:ref}`thm-largest-image`(1) also works if finitely many equations
and inequations of the form $v(\psi(x_1),\dots,\psi(x_k))=1$ and $v(\psi(x_1),\dots,\psi(x_k))\neq1$ are added to the conditions. Indeed,
let the second components $\sigma_i$ of $\psi(x_i)=(y_i,\sigma_i)$ be fixed. By {prf:ref}`lem-formal-coordinates-of-words`(1) the second
component of the value is fixed too, and its first component is $a+\sum_iN_iy_i$ with a vector $a\in\mathbb{Z}^r$ and integral matrices
$N_i$ that can be computed from $v$. If the second component is not $1$, then the equation does not hold, and the inequation holds. If it is
$1$, then the equation is a system of linear equations that can be added to the system in the proof of
{prf:ref}`lem-affine-families-of-homomorphisms`, and the inequation says that a vector of polynomials of degree at most $1$ is not zero. The
same holds for {prf:ref}`thm-embedding-virtually-abelian`(1). The proofs for the least index cannot be extended in this way, because the
coefficients of $v$ do not have to belong to the subgroup $J_i$ of $H$ that is tested. Problems of this kind are treated on the page on
undecidable constraints ([](#sec-undecidable-constraints)).
:::

(sec-embeddings-virtually-abelian)=
## Embeddings

Let $G$ be finitely generated and virtually abelian as well. An injective homomorphism from $G$ to $H$ has an image with the Hirsch rank
$h(G)$. So injectivity is again a condition on the rank of a matrix, together with a condition on the kernel of the projection to $Q$.

:::{prf:theorem} Embeddings of virtually abelian groups
:label: thm-embedding-virtually-abelian

There is an algorithm for the following task. The input consists of finite presentations $\mathcal{P}_1$ and $\mathcal{P}_2$ and of word
conditions $\mathcal{C}$ for homomorphisms from $G=G(\mathcal{P}_1)$ to $H=G(\mathcal{P}_2)$. Under the assumption that $G$ and $H$ are
virtually abelian, the algorithm does the following.

1. It decides whether there is an injective homomorphism $\psi\colon G\to H$ that satisfies $\mathcal{C}$, and it computes one if there is
   one.
1. It decides whether there is an injective homomorphism $\psi\colon G\to H$ that satisfies $\mathcal{C}$ and whose image has finite index
   in $H$. If there is one, it computes the least index $[H:\psi(G)]$ for these homomorphisms and a homomorphism for which it is attained.

The image of an injective homomorphism $G\to H$ has finite index in $H$ if and only if $h(G)=h(H)$. So a homomorphism as in (2) exists if
and only if $h(G)=h(H)$ and there is a homomorphism as in (1).
:::

:::{prf:proof}
Let $\psi\colon G\to H$ be injective. Then $\psi(G)$ is isomorphic to $G$, so $h(\psi(G))=h(G)$, and by {prf:ref}`prop-hirsch-rank`(2) the
image has finite index if and only if $h(G)=h(H)$. This proves the last two claims. The numbers $h(G)$ and $h(H)$ are the ranks of the
extension data that {prf:ref}`prop-extension-from-presentation` computes from $\mathcal{P}_1$ and $\mathcal{P}_2$. As in the proof of
{prf:ref}`thm-largest-image`, we use the isomorphism of that proposition and {prf:ref}`lem-restriction-of-word-conditions`(2) to replace $H$
by the group $\mathbb{Z}^r\times_\beta Q$ of extension data $(Q,\rho,\beta)$ with $r=h(H)$.

(1) We compute the affine families of {prf:ref}`lem-affine-families-of-homomorphisms`. For a family with the homomorphism $\varphi$ let
$K=\ker\varphi$ and $P=\varphi(G)$. {prf:ref}`thm-reidemeister-schreier`(4) and (5), applied to $\varphi\colon G\to P$, gives a finite
presentation of $K$ and words in the generators of $\mathcal{P}_1$ that represent the generators of this presentation. The group $K$ is
abelian if and only if these generators commute with each other, and this is decided by the algorithm for the word problem of $G$ in
{prf:ref}`prop-word-problem-residually-finite`. If $K$ is abelian, then {prf:ref}`lem-abelianisation-from-presentation` gives integers
$d_i\geq0$ such that $K$ is isomorphic to the direct sum of the groups $\mathbb{Z}/d_i\mathbb{Z}$, and $K$ is torsion-free if and only if
none of the numbers $d_i$ is greater than $1$. We delete all families for which $K$ is not abelian or not torsion-free. By
{prf:ref}`lem-affine-families-of-homomorphisms`(2) they contain no injective homomorphism, and in the other families $\psi_z$ is injective
if and only if $\operatorname{rank}F(z)=n$, where $n$ is the number of columns of $F$.

The inequations are treated as in the proof of {prf:ref}`thm-largest-image`(1). An inequation holds for all homomorphisms of a family, or it
says that a vector $v_j$ of polynomials of degree at most $1$ is different from $0$ at $z$. We delete the families in which one of these
vectors is zero. For every remaining family let $e$ be the number of {prf:ref}`lem-rank-in-affine-families`, which is at most $n$. By this
lemma the family contains an injective homomorphism that satisfies $\mathcal{C}$ if and only if $e=n$, and in this case one is found in a
finite grid. Every homomorphism that satisfies $\mathcal{C}$ belongs to one of the families in the original list.

(2) By the last claim of the theorem we can assume that $h(G)=h(H)$ and that the algorithm of (1) has found an injective homomorphism
$\psi$. Its image has a finite index $B$, which is computed as in the proof of {prf:ref}`thm-largest-image`(2). Let $J_1,\dots,J_s$ be the
subgroups of $H$ whose index is at most $B$, in the order of increasing index, with the groups $E_i$ of extension data and the injective
homomorphisms $\iota_i\colon E_i\to H$ of {prf:ref}`prop-subgroups-of-bounded-index`. {prf:ref}`cor-presentation-from-cocycle` gives a
finite presentation of $E_i$. For each $i$ we decide by {prf:ref}`thm-epimorphism-virtually-abelian`(2) whether there is a surjective
homomorphism $E_i\to G$. If there is none, then $G$ is not isomorphic to $J_i$, and no injective homomorphism from $G$ to $H$ has the image
$J_i$. If there is one, then every surjective homomorphism $G\to E_i$ is an isomorphism by {prf:ref}`cor-virtually-abelian-permanence`(2).
So in this case the injective homomorphisms $\psi\colon G\to H$ with the image $J_i$ that satisfy $\mathcal{C}$ are the homomorphisms
$\iota_i\circ\psi_1$ with a surjective homomorphism $\psi_1\colon G\to E_i$ that satisfies $\iota_i^*\mathcal{C}$. As in the proof of
{prf:ref}`thm-largest-image`(2), we decide by membership tests and by {prf:ref}`thm-epimorphism-inequations` whether such a homomorphism
exists, and we compute one. The first $i$ for which this is the case gives the least index. There is such an $i$, because the image of the
homomorphism that was found in (1) is one of the groups $J_i$.
:::

Item (1) again needs no theorem on arithmetic groups. Item (2) rests on {prf:ref}`thm-grunewald-segal-orbits` and
{prf:ref}`thm-grunewald-segal-generators`, like the least index in {prf:ref}`thm-largest-image`.

:::{prf:remark} The assumptions of the embedding theorem
:label: rem-embedding-assumptions

The equality $h(G)=h(H)$ does not imply that there is an injective homomorphism $G\to H$. For example,
$\mathbb{Z}\times(\mathbb{Z}/2\mathbb{Z})$ and $\mathbb{Z}$ have the Hirsch rank $1$, and $\mathbb{Z}$ has no element of order $2$. The
theorem includes the finite groups, whose Hirsch rank is $0$.

In {prf:ref}`thm-largest-image` the group $G$ is an arbitrary finitely presented group. In {prf:ref}`thm-embedding-virtually-abelian` the
assumption that $G$ is virtually abelian cannot be omitted. An algorithm that decides without this assumption whether $G(\mathcal{P}_1)$
embeds in a given virtually abelian group would decide for the trivial group $H$ whether $G(\mathcal{P}_1)$ is trivial, and by
{prf:ref}`cor-undecidable-epimorphism-problem`(1) this is impossible.
:::

If there are surjective homomorphisms $G\to H$ and $H\to G$ between finitely generated virtually abelian groups, then $G$ and $H$ are
isomorphic ({prf:ref}`cor-virtually-abelian-permanence`(2)). The next example shows that the corresponding statement for injective
homomorphisms is false. So the isomorphism problem cannot be solved by applying the embedding theorem in both directions.

:::{prf:example} Two groups that embed in each other
:label: ex-mutual-embeddings

Let $C_2=\{1,t\}$, let $H=\mathbb{Z}^2\rtimes C_2$ with $t(x,y)=(y,x)$, and let $H'=\mathbb{Z}^2\rtimes C_2$ with $t(x,y)=(-x,y)$. The maps

$$
f(x,y)=(x+y,\,-x+y),\qquad f'(x,y)=(x-y,\,x+y)
$$

from $\mathbb{Z}^2$ to $\mathbb{Z}^2$ have the determinant $2$. We have $f(-x,y)=(-x+y,\,x+y)$, which arises from $f(x,y)$ by exchanging the
coordinates, and $f'(y,x)=(-(x-y),\,x+y)$. So $f$ is a $C_2$-map from the lattice of $H'$ to the lattice of $H$, and $f'$ is a $C_2$-map in
the other direction. Hence $(v,p)\mapsto(f(v),p)$ is an injective homomorphism $H'\to H$, and $(v,p)\mapsto(f'(v),p)$ is an injective
homomorphism $H\to H'$. By {prf:ref}`prop-index-of-image`(1) both images have the index $2$.

The groups $H$ and $H'$ are not isomorphic, because their abelianisations are not isomorphic. The commutator subgroup of a semidirect
product $V\rtimes C_2$ with an abelian group $V$ is the set of the elements $(v-tv,1)$ with $v\in V$. Indeed, these elements form a normal
subgroup, they are commutators, since $(v,1)(0,t)(v,1)^{-1}(0,t)^{-1}=(v-tv,1)$, and the quotient by this subgroup is $V/(1-t)V\times C_2$
and therefore abelian. For $H$ we have $(1-t)(x,y)=(x-y)(1,-1)$, and the abelianisation is isomorphic to $\mathbb{Z}\times C_2$. For $H'$ we
have $(1-t)(x,y)=(2x,0)$, and the abelianisation is isomorphic to $\mathbb{Z}\times C_2\times C_2$.
:::

(sec-subgroup-types)=
## Isomorphism types of subgroups

A finitely generated virtually abelian group of positive Hirsch rank has infinitely many subgroups, but only finitely many isomorphism types
occur among them. Every subgroup is an extension of a subgroup of the finite group $Q$ by a free abelian group. For a given finite group and
a given rank there are only finitely many such extensions up to isomorphism, by the finiteness of the number of lattices and of the second
cohomology groups.

:::{prf:proposition} Extensions of a finite group by free abelian groups
:label: prop-list-of-virtually-abelian-groups

Let $Q$ be a finite group, let $m=|Q|$, and let $s\geq0$ be an integer.

1. There is an algorithm that computes from $Q$ and $s$ a finite list of extension data $(Q,\rho_1,\alpha_1),\dots,(Q,\rho_N,\alpha_N)$ of
   rank $s$ with the following property. If $E$ is a group and $\lambda\colon E\to Q$ is a surjective homomorphism whose kernel is a free
   abelian group of rank $s$, then there are an $i\leq N$ and an isomorphism $F\colon E\to\mathbb{Z}^s\times_{\alpha_i}Q$ with $\pi\circ
   F=\lambda$, where $\pi$ is the projection from $\mathbb{Z}^s\times_{\alpha_i}Q$ to $Q$.
1. The groups $E$ for which there is a homomorphism $\lambda$ as in (1) belong to only finitely many isomorphism types. For $s\geq1$ there
   are at most

   $$
   \bigl(2s^{s^2+2}+1\bigr)^{s^2(m-1)}\,m^{s(m-1)}
   $$

   of these types, and for $s=0$ there is one.
:::

:::{prf:proof}
Let $\lambda\colon E\to Q$ be as in (1), and let $C=\ker\lambda$. Then $Q$ acts on $C$ by conjugation with elements of $E$, and $C$ is a
$Q$-lattice of rank $s$. By {prf:ref}`thm-extensions-second-cohomology`(1) there are a normalised $2$-cocycle $\gamma$ of $Q$ with values in
$C$ and an isomorphism from $E$ to $C\times_\gamma Q$ that takes $\lambda$ to the projection. Let $L$ be a $Q$-lattice with an isomorphism
$g\colon C\to L$ of $Q$-lattices, and let $\alpha$ be a normalised $2$-cocycle with values in $L$ with $[\alpha]=g_*[\gamma]$ in $H^2(Q;L)$.
By {prf:ref}`prop-homomorphisms-of-extensions`, for the identity of $Q$ and the bijective map $g$, there is an isomorphism from
$C\times_\gamma Q$ to $L\times_\alpha Q$ that takes the projection to the projection.

(1) By {prf:ref}`thm-jordan-zassenhaus`(1) we compute a finite list of homomorphisms $\rho\colon Q\to\operatorname{GL}_s(\mathbb{Z})$ such
that every $Q$-lattice of rank $s$ is isomorphic to one of the lattices $\mathbb{Z}^s_\rho$. For every $\rho$ in the list,
{prf:ref}`prop-cohomology-lattice-computable`(4) gives a finite list of normalised $2$-cocycles that contains one cocycle of every class in
$H^2(Q;\mathbb{Z}^s_\rho)$. The triples of $Q$, a homomorphism $\rho$, and a cocycle in its list have the required property by the first
paragraph.

(2) By the first paragraph the isomorphism type of $E$ is determined by the isomorphism class of a $Q$-lattice $L$ of rank $s$, in which we
choose one lattice, and by a class in $H^2(Q;L)$. For $s\geq1$ the number of the classes of lattices is at most $(2s^{s^2+2}+1)^{s^2(m-1)}$
by {prf:ref}`thm-jordan-zassenhaus`(2), and $H^2(Q;L)$ has at most $m^{s(m-1)}$ elements by
{prf:ref}`prop-cohomology-lattice-computable`(2). For $s=0$ the homomorphism $\lambda$ is an isomorphism.
:::

:::{prf:theorem} Isomorphism types of subgroups
:label: thm-subgroup-types

1. The subgroups of a finitely generated virtually abelian group belong to only finitely many isomorphism types.
1. There is an algorithm that computes the following data from a finite presentation $\mathcal{P}$, under the assumption that the group
   $H=G(\mathcal{P})$ is virtually abelian: finite presentations $\mathcal{T}_1,\dots,\mathcal{T}_\ell$ such that every subgroup of $H$ is
   isomorphic to exactly one of the groups $G(\mathcal{T}_1),\dots,G(\mathcal{T}_\ell)$; for $1\leq i\leq\ell$ the Hirsch rank
   $h(G(\mathcal{T}_i))$ and an injective homomorphism $\varepsilon_i\colon G(\mathcal{T}_i)\to H$; and, for every $i$ with
   $h(G(\mathcal{T}_i))=h(H)$, the least index $N_i$ of a subgroup of $H$ that is isomorphic to $G(\mathcal{T}_i)$. For these $i$ the image
   of $\varepsilon_i$ has the index $N_i$ in $H$.
:::

:::{prf:proof}
Let $H$ be a finitely generated virtually abelian group. By {prf:ref}`prop-normal-lattice`(1) it has a normal subgroup $A$ of finite index
that is a free abelian group of a finite rank $r$. Let $Q=H/A$, and let $\pi\colon H\to Q$ be the projection. For a subgroup $J$ of $H$ let
$P=\pi(J)$. The kernel of the surjective homomorphism $J\to P$ that is induced by $\pi$ is $J\cap A$, a free abelian group of a rank $s\leq
r$ ({prf:ref}`prop-hirsch-rank`(1)). So $J$ is isomorphic to one of the groups in the list of
{prf:ref}`prop-list-of-virtually-abelian-groups`(1) for the finite group $P$ and the number $s$. Since $Q$ has only finitely many subgroups
$P$ and $0\leq s\leq r$, this proves (1).

For the algorithm we compute extension data $(Q,\rho,\beta)$ of rank $r$ for $H$ by {prf:ref}`prop-extension-from-presentation`, all
subgroups $P$ of $Q$, and for every $P$ and every $s\in\{0,\dots,r\}$ the list of {prf:ref}`prop-list-of-virtually-abelian-groups`(1).
{prf:ref}`cor-presentation-from-cocycle` gives a finite presentation for every group in these lists. In this way we get finite presentations
$\mathcal{Q}_1,\dots,\mathcal{Q}_N$ of virtually abelian groups such that every subgroup of $H$ is isomorphic to at least one of the groups
$G(\mathcal{Q}_i)$, and we know the Hirsch rank of each of these groups. By {prf:ref}`thm-embedding-virtually-abelian`(1) with void
conditions we decide which of them embed in $H$, and we delete the others. Then every group that is left is isomorphic to a subgroup of $H$.
By {prf:ref}`cor-isomorphism-virtually-abelian` with $l=0$ we decide which of the remaining groups are isomorphic, and we keep one
presentation of every isomorphism type. This gives the presentations $\mathcal{T}_1,\dots,\mathcal{T}_\ell$.
{prf:ref}`thm-embedding-virtually-abelian`(1) also gives injective homomorphisms $\varepsilon_i$. If $h(G(\mathcal{T}_i))=h(H)$, we compute
$N_i$ and a homomorphism $\varepsilon_i$ whose image has this index by {prf:ref}`thm-embedding-virtually-abelian`(2) with void conditions.
The images of the injective homomorphisms $G(\mathcal{T}_i)\to H$ are the subgroups of $H$ that are isomorphic to $G(\mathcal{T}_i)$.
:::

The proof of item (1) needs no theorem on arithmetic groups. The algorithm in item (2) uses {prf:ref}`cor-isomorphism-virtually-abelian` and
{prf:ref}`thm-embedding-virtually-abelian`(2), and so it rests on {prf:ref}`thm-grunewald-segal-orbits` and
{prf:ref}`thm-grunewald-segal-generators`.

The list of the types depends only on $H$. It answers all questions on the isomorphism types, the Hirsch ranks, and the least indices of the
images of a group $G$ as soon as it is known which groups in the list are quotients of $G$.

:::{prf:corollary} Isomorphism types of images
:label: cor-types-of-images

Let $H$ be a finitely generated virtually abelian group, and let $T_1,\dots,T_\ell$ be groups such that every $T_i$ is isomorphic to a
subgroup of $H$ and every subgroup of $H$ is isomorphic to exactly one of the groups $T_i$. For $h(T_i)=h(H)$ let $N_i$ be the least index
of a subgroup of $H$ that is isomorphic to $T_i$. Let $G$ be a group, and let $I$ be the set of the indices $i$ for which there is a
surjective homomorphism $G\to T_i$.

1. There is a homomorphism $G\to H$ whose image is isomorphic to $T_i$ if and only if $i\in I$. If $i\in I$, then every subgroup of $H$ that
   is isomorphic to $T_i$ is the image of a homomorphism $G\to H$.
1. The largest Hirsch rank of the image of a homomorphism $G\to H$ is the largest one of the numbers $h(T_i)$ with $i\in I$. There is a
   homomorphism $G\to H$ whose image has finite index if and only if there is an $i\in I$ with $h(T_i)=h(H)$. In this case the least index
   of an image is the least one of the numbers $N_i$ for these $i$.
1. There is an algorithm that computes from finite presentations $\mathcal{P}_1$ and $\mathcal{P}_2$, under the assumption that
   $H=G(\mathcal{P}_2)$ is virtually abelian, the data of {prf:ref}`thm-subgroup-types`(2) for $H$, the set $I$ for the groups
   $G=G(\mathcal{P}_1)$ and $T_i=G(\mathcal{T}_i)$, and for every $i\in I$ a homomorphism $G\to H$ whose image is isomorphic to $T_i$ and
   has the index $N_i$ if $h(T_i)=h(H)$.
:::

:::{prf:proof}
(1) If $\psi\colon G\to H$ has an image that is isomorphic to $T_i$, then the composite of $\psi\colon G\to\psi(G)$ and an isomorphism
$\psi(G)\to T_i$ is surjective. Conversely, let $G\to T_i$ be surjective, and let $J$ be a subgroup of $H$ that is isomorphic to $T_i$. The
composite of $G\to T_i$, an isomorphism $T_i\to J$, and the inclusion of $J$ is a homomorphism with the image $J$.

(2) The trivial group is isomorphic to one of the groups $T_i$, and its index belongs to $I$. So $I$ is not empty. By (1) the images of the
homomorphisms $G\to H$ are the subgroups of $H$ that are isomorphic to a group $T_i$ with $i\in I$. A subgroup of this kind has the Hirsch
rank $h(T_i)$, and it has finite index if and only if $h(T_i)=h(H)$, by {prf:ref}`prop-hirsch-rank`(2). This implies the claims.

(3) For every $i$ the algorithm of {prf:ref}`thm-epimorphism-virtually-abelian`(2) decides whether there is a surjective homomorphism
$G(\mathcal{P}_1)\to G(\mathcal{T}_i)$, and it computes one. The composite with the injective homomorphism $\varepsilon_i$ of
{prf:ref}`thm-subgroup-types`(2) has the required image.
:::

For void conditions the corollary gives another algorithm for the tasks of {prf:ref}`thm-largest-image`. The algorithm in the proof of that
theorem has to solve the epimorphism problem only for the least index, and not for the largest rank.

:::{prf:example} Lists of subgroups
:label: ex-types-of-subgroups

Let $C_2=\{1,t\}$ be a group of order $2$.

1. The infinite dihedral group $H=\mathbb{Z}\rtimes C_2$ has four isomorphism types of subgroups, namely the trivial group, $C_2$,
   $\mathbb{Z}$ with the least index $2$, and $H$. This follows from {prf:ref}`ex-subgroups-infinite-dihedral`(1). The images of
   $\mathbb{Z}$ are of the first three types. So the largest Hirsch rank of an image of $\mathbb{Z}$ is $1$, and the least index is $2$.
1. Let $H=\mathbb{Z}\times C_2$, and let $J$ be a subgroup of $H$. If $J$ contains $\{0\}\times C_2$, then $J=J_0\times C_2$ with a subgroup
   $J_0$ of $\mathbb{Z}$. Otherwise the projection from $J$ to $\mathbb{Z}$ is injective. So the types are the trivial group, $C_2$,
   $\mathbb{Z}$, and $H$. The least index of a subgroup that is isomorphic to $\mathbb{Z}$ is $2$, because $H$ is not cyclic and
   $\mathbb{Z}\times\{1\}$ has the index $2$. The groups $\mathbb{Z}$ and $H$ have images in $H$ of the same Hirsch ranks $0$ and $1$. But
   $H$ is an image of $H$ and not of $\mathbb{Z}$. So the Hirsch ranks of the images give less information than their isomorphism types.
1. Let $H$ be the Klein bottle group of {prf:ref}`ex-virtually-abelian-groups`(2), that is, the set $\mathbb{Z}\times\mathbb{Z}$ with the
   multiplication $(k,l)(k',l')=(k+(-1)^lk',\,l+l')$. The subgroup $A$ of the elements $(k,l)$ with even $l$ is isomorphic to $\mathbb{Z}^2$
   and has the index $2$. Let $J$ be a subgroup of $H$. If $J\subseteq A$, then $J$ is trivial or isomorphic to $\mathbb{Z}$ or to
   $\mathbb{Z}^2$. Otherwise the second components of the elements of $J$ form a group $e\mathbb{Z}$ with an odd integer $e\geq1$. Let
   $g=(k_0,e)\in J$, and let $d\geq0$ be the integer for which the elements $(k,0)$ in $J$ are those with $k\in d\mathbb{Z}$. For every
   element of $J$ there is an $n\in\mathbb{Z}$ such that the product of the element with $g^{-n}$ has the second component $0$. So $J$ is
   generated by $g$ and $(d,0)$. If $d=0$, then $J$ is infinite cyclic. If $d>0$, then $(k,l)\mapsto(d,0)^kg^l$ is an isomorphism from $H$
   to $J$. It is a homomorphism because $g(d,0)g^{-1}=(d,0)^{-1}$. It is surjective, and it is injective, because the second component of
   $(d,0)^kg^l$ is $le$. So $H$ has four isomorphism types of subgroups, namely the trivial group, $\mathbb{Z}$, $\mathbb{Z}^2$, and $H$.
   The Hirsch ranks are $0$, $1$, $2$, and $2$, and the least index of a subgroup that is isomorphic to $\mathbb{Z}^2$ is $2$, because $H$
   is not abelian.
1. The finiteness of the number of types fails for finitely generated nilpotent groups. Let $H$ be the group of the integer matrices
   $[a,b,c]$ with the multiplication $[a,b,c][a',b',c']=[a+a',\,b+b',\,c+c'+ab']$ ({prf:ref}`ex-growth-of-groups`(3)). It is finitely
   generated. All commutators have the form $[0,0,c]$, and these elements belong to the centre, so $H$ is nilpotent. For $n\geq1$ the
   elements $[na,b,c]$ with $a,b,c\in\mathbb{Z}$ form a subgroup $J_n$ of $H$, and $[na,b,c]\mapsto(a,\,b,\,c+n\mathbb{Z})$ is a surjective
   homomorphism from $J_n$ to $\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z}/n\mathbb{Z}$, because $na\,b'\in n\mathbb{Z}$. Its kernel consists
   of the elements $[0,0,nc]$. With $x=[n,0,0]$ and $y=[0,1,0]$ we have $[0,0,nc]=x^cyx^{-c}y^{-1}$, so the kernel is contained in the
   commutator subgroup of $J_n$. Hence the abelianisation of $J_n$ is isomorphic to
   $\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z}/n\mathbb{Z}$, and its torsion subgroup has $n$ elements. So no two of the groups
   $J_1,J_2,\dots$ are isomorphic. By {prf:ref}`thm-subgroup-types`(1) this also shows that $H$ is not virtually abelian.
:::

% history

Two finiteness theorems stand behind the finiteness of the number of isomorphism types of subgroups. The first one is the theorem of Jordan
and Zassenhaus on lattices over finite groups, which goes back to a memoir of Jordan of 1880, according to the account of Hofmann (p. 53 of
{cite}`Hofmann2016`). The second one is the finiteness of the second cohomology groups. For crystallographic groups a finiteness theorem of
this kind is due to Bieberbach, who proved in 1911 that in every dimension there are only finitely many isomorphism classes of them
{cite:p}`Bieberbach1911`, (p. 333 of {cite}`Ratcliffe2006`). Zassenhaus published an algorithm for the determination of these groups in 1948
{cite:p}`Zassenhaus1948`, (p. 333 of {cite}`Ratcliffe2006`).

Friedl and Löh considered in 2021 the quotients of a group that belong to a given class of groups, as a means of distinguishing groups that
have the same finite quotients. They remark that it is not difficult to list all isomorphism types of virtually infinite cyclic groups by an
algorithm. With their solution of the epimorphism problem for virtually cyclic targets they obtain an algorithm that recognises that two
finitely presented groups do not have the same virtually infinite cyclic quotients, if this is the case (pp. 62–63 of
{cite}`FriedlLoeh2021`).

The main results of this page are due to Lupini and come from a preprint that has not been refereed {cite:p}`LupiniEpimorphism2026`:
{prf:ref}`thm-largest-image` for homomorphisms without further conditions (Theorem 7.1, p. 29 of {cite}`LupiniEpimorphism2026`),
{prf:ref}`thm-embedding-virtually-abelian`(1) (Theorem 8.1, p. 31 of {cite}`LupiniEpimorphism2026`), and {prf:ref}`thm-subgroup-types` with
{prf:ref}`cor-types-of-images` (Theorem 9.1, p. 33 of {cite}`LupiniEpimorphism2026`). A later section of the preprint studies the complexity
of these problems for groups that are given by extension data. It contains the coordinates of the subgroups of bounded index and the
restriction of word conditions to them (Theorem 11.14 and its proof, pp. 61–62 of {cite}`LupiniEpimorphism2026`), the largest rank and the
least index under word conditions, also for embeddings (Proposition 11.16, p. 63, and Theorem 11.17, p. 65 of
{cite}`LupiniEpimorphism2026`), and the argument with multiplicities of simple modules in {prf:ref}`prop-largest-rank-given-projection`
(proof of Proposition 11.21, p. 70 of {cite}`LupiniEpimorphism2026`). For example, it is NP-complete to decide whether there is a
homomorphism whose image has at most a given index (Theorem 11.14, p. 61 of {cite}`LupiniEpimorphism2026`). If equations with coefficients
in the target are allowed, then this problem is undecidable (Theorem 10.2, p. 37 of {cite}`LupiniEpimorphism2026`).

The proofs on this page differ from those of the preprint in the following points. The preprint finds the least index by listing the
subgroups of a given index with permutation representations and the Reidemeister–Schreier method (p. 30 of {cite}`LupiniEpimorphism2026`),
and it mentions the search in coordinates as an alternative with at most $2^m(B+1)^{O(r^2+m)}$ candidates (p. 71 of
{cite}`LupiniEpimorphism2026`). Here the search in coordinates is used throughout, and {prf:ref}`prop-subgroups-of-bounded-index` gives an
explicit bound for the number of subgroups. The parametrisation of the homomorphisms and the search in a grid, which the preprint carries
out separately for ranks and for embeddings, are stated once in {prf:ref}`lem-affine-families-of-homomorphisms` and
{prf:ref}`lem-rank-in-affine-families`. In {prf:ref}`prop-largest-rank-given-projection` the largest rank is reached by adding one
homomorphism of modules to a given solution, where the preprint increases the rank step by step. The bound in
{prf:ref}`prop-list-of-virtually-abelian-groups`(2) follows from the bounds on the page on lattices over finite groups
([](#sec-lattices-over-finite-groups)). {prf:ref}`ex-images-of-free-group` and {prf:ref}`ex-mutual-embeddings` and items (3) and (4) of
{prf:ref}`ex-types-of-subgroups` have been added. The comparison of $\mathbb{Z}$ and $\mathbb{Z}\times C_2$ in item (2) of that example is
taken from the preprint (p. 35 of {cite}`LupiniEpimorphism2026`).

% formalisation-note

In Lean, Tau Ceti proves in `TauCeti/Algebra/MvPolynomial/Funext.lean` that a nonzero polynomial over an integral domain of characteristic
zero, whose degree in the $i$-th variable is at most $B_i$, does not vanish at some point with integral coordinates between $0$ and $B_i$.
This is the step of {prf:ref}`lem-rank-in-affine-families` in which a point of the grid is found. It is deduced there from the theorem on
polynomials that vanish on a product of finite sets in `Mathlib/Combinatorics/Nullstellensatz.lean`. The ranks of the matrices of an affine
family, the subgroups of virtually abelian groups, and the algorithms of this page are not covered by the linked declaration.
