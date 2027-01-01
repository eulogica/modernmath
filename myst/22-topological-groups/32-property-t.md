(sec-kazhdans-property-t)=
# Kazhdan's property (T)

A topological group has Kazhdan's property (T) if each of its unitary representations that has unit vectors moved arbitrarily little by the
elements of any given compact set also has a nonzero vector that is not moved at all. The group $\mathbb{Z}$ of the integers does not have
this property. In its representation by translations of square summable functions, the normalised indicator function of the set
$\{1,\dots,n\}$ is moved by the translation by one step only by the distance $\sqrt{2/n}$, but the only function that is not moved is the
zero function. The group $\operatorname{SL}_3(\mathbb{Z})$ of the integral matrices of size three and determinant one has the property.

For a discrete group the property has a quantitative form. If $g_1,\dots,g_r$ generate a group with property (T), then there is a number
$\kappa>0$ such that in every unitary representation each unit vector orthogonal to the invariant vectors is moved by some $g_j$ by at least
$\kappa/\sqrt r$. One constant serves for all representations. This has strong consequences for the irreducible representations of finite
dimension: two of them that have the same dimension and are not equivalent can be told apart, with a fixed margin, by the generators alone.

This page contains, as its main results, the characterisation of property (T) by Kazhdan pairs ({prf:ref}`prop-kazhdan-pair`); the theorem
that locally compact groups with property (T) are compactly generated, so that discrete groups with property (T) are finitely generated
({prf:ref}`thm-property-t-compact-generation`); the theorem that a discrete amenable group with property (T) is finite
({prf:ref}`thm-amenable-property-t`); and, for an infinite residually finite group with property (T), an infinite sequence of inequivalent
irreducible representations of finite dimension with one spectral gap for the tensor products of each member with the conjugates of the
others ({prf:ref}`prop-property-t-irreducibles`). The theorem that $\operatorname{SL}_n(\mathbb{Z})$ has property (T) for $n\geq3$ is stated
without proof ({prf:ref}`thm-sl3-property-t`).

It also contains the definitions of almost invariant vectors ({prf:ref}`def-almost-invariant-vectors`) and of property (T)
({prf:ref}`def-property-t`); sums, tensor products, and representations on cosets ({prf:ref}`prop-unitary-representation-constructions`);
compact groups ({prf:ref}`prop-compact-groups-property-t`); a constant for a finite generating family ({prf:ref}`cor-kazhdan-squares`);
quotients ({prf:ref}`prop-property-t-quotients`), abelian quotients and examples of groups without the property
({prf:ref}`cor-property-t-abelianisation`), and subgroups of finite index ({prf:ref}`prop-property-t-finite-index`); the group
$\operatorname{SL}_2(\mathbb{Z})$, which does not have the property ({prf:ref}`ex-sl2-no-property-t`); the conjugate of a representation
({prf:ref}`def-conjugate-representation`), its tensor products as representations on Hilbert–Schmidt operators
({prf:ref}`lem-conjugate-tensor-hilbert-schmidt`), and their invariant vectors ({prf:ref}`prop-invariant-vectors-tensor`); a lemma on sums
of unitary operators ({prf:ref}`lem-kazhdan-sum-of-unitaries`); the irreducible representations of residually finite groups
({prf:ref}`prop-residually-finite-irreducibles`); and the finite number of irreducible representations of each finite dimension for a
discrete group with property (T) ({prf:ref}`prop-property-t-finite-dimensional`).

**Conventions.** Hilbert spaces are complex, and inner products are linear in the first variable. Unitary representations are those of
{prf:ref}`def-unitary-representation`; the zero space is allowed. The identity of a group $G$ is $e$. A compact subset of a topological
group need not be closed. A *discrete group* is a group with the discrete topology; its compact subsets are the finite subsets, and each
homomorphism from it to the unitary group of a Hilbert space is a unitary representation. The supremum of an empty set of numbers in
$[0,\infty)$ is $0$. For a closed subspace $M$ of a Hilbert space, $P_M$ is the orthogonal projection onto $M$. For a self-adjoint operator
$A$ on a Hilbert space $H$ and a real number $c$, $A\leq c\,1$ means that $\langle A\xi,\xi\rangle\leq c\|\xi\|^2$ for all $\xi\in H$. We
write $\mathbb{N}=\{0,1,2,\dots\}$.

(sec-almost-invariant-vectors)=
## Almost invariant vectors and Kazhdan pairs

:::{prf:definition} Invariant and almost invariant vectors
:label: def-almost-invariant-vectors

Let $(\pi,H)$ be a unitary representation of a topological group $G$.

1. A vector $\xi\in H$ is *invariant* if $\pi(g)\xi=\xi$ for all $g\in G$. The invariant vectors form a closed subspace $H^G$ of $H$.
1. Let $Q\subseteq G$ and $\varepsilon>0$. A unit vector $\xi\in H$ is *$(Q,\varepsilon)$-invariant* if $\sup_{g\in
   Q}\|\pi(g)\xi-\xi\|<\varepsilon$.
1. The representation $\pi$ has *almost invariant vectors* if for every compact set $Q\subseteq G$ and every $\varepsilon>0$ there is a
   $(Q,\varepsilon)$-invariant unit vector in $H$.
:::

A representation with a nonzero invariant vector has almost invariant vectors. The zero representation has none, because it has no unit
vector. The following constructions of representations are used throughout the page.

:::{prf:proposition} Sums, tensor products, and cosets
:label: prop-unitary-representation-constructions

Let $G$ be a topological group.

1. Let $H$ be a Hilbert space, let $\pi$ be a homomorphism from $G$ to the unitary group $U(H)$, and let $D$ be a subset of $H$ with dense
   linear span. If the map $g\mapsto\pi(g)\xi$ from $G$ to $H$ is continuous for every $\xi\in D$, then $\pi$ is a unitary representation of
   $G$.
1. Let $(\pi_i,H_i)_{i\in I}$ be a family of unitary representations of $G$. The formula $\pi(g)(\xi_i)_{i\in I}=(\pi_i(g)\xi_i)_{i\in I}$
   defines a unitary representation $\pi=\bigoplus_{i\in I}\pi_i$ of $G$ on the Hilbert sum $\bigoplus_{i\in I}H_i$. A vector $(\xi_i)_{i\in
   I}$ is invariant for $\pi$ if and only if $\xi_i$ is invariant for $\pi_i$ for every $i\in I$.
1. Let $(\pi,H)$ and $(\sigma,K)$ be unitary representations of $G$. The formula $(\pi\otimes\sigma)(g)=\pi(g)\otimes\sigma(g)$ defines a
   unitary representation $\pi\otimes\sigma$ of $G$ on $H\otimes K$.
1. Let $\Lambda$ be an open subgroup of $G$, and let $G/\Lambda$ be the set of the cosets $x\Lambda$. The formula
   $(\lambda(g)f)(x)=f(g^{-1}x)$ for $g\in G$, $f\in\ell^2(G/\Lambda)$, and $x\in G/\Lambda$ defines a unitary representation $\lambda$ of
   $G$ on $\ell^2(G/\Lambda)$. It takes the indicator function $\delta_x$ of a point $x\in G/\Lambda$ to $\lambda(g)\delta_x=\delta_{gx}$.
:::

:::{prf:proof}
(1) Let $L$ be the set of the vectors $\xi\in H$ for which $g\mapsto\pi(g)\xi$ is continuous. It is a linear subspace that contains $D$. If
$\xi$ is a limit of vectors $\xi_n\in L$, then $\|\pi(g)\xi-\pi(g)\xi_n\|=\|\xi-\xi_n\|$ for all $g\in G$. So $g\mapsto\pi(g)\xi$ is a
uniform limit of continuous maps, and $\xi\in L$. Hence $L$ is closed, and $L=H$.

(2) The operators $\pi(g)$ preserve the norm, and $\pi(gh)=\pi(g)\pi(h)$ and $\pi(e)=1$. So $\pi$ is a homomorphism to the unitary group of
the Hilbert sum, which is a Hilbert space by {prf:ref}`prop-hilbert-sum`. Let $D$ be the set of the families with at most one component
other than $0$. Its linear span is dense, and $g\mapsto\pi(g)\xi$ is continuous for $\xi\in D$. So (1) applies. The last statement holds
because $\pi(g)(\xi_i)=(\xi_i)$ means that $\pi_i(g)\xi_i=\xi_i$ for every $i$.

(3) The operators $\pi(g)\otimes\sigma(g)$ are unitary by {prf:ref}`prop-tensor-operator-classes`(1), and they depend multiplicatively on
$g$ by {prf:ref}`prop-tensor-operator-rules`(2). Let $D$ be the set of the vectors $x\otimes y$ with $x\in H$ and $y\in K$. Its linear span
is dense, and $g\mapsto\pi(g)x\otimes\sigma(g)y$ is continuous by {prf:ref}`prop-elementary-tensors`(1). So (1) applies.

(4) The map $x\mapsto gx$ is a permutation of $G/\Lambda$. So $\lambda(g)$ is a unitary operator, $\lambda$ is a homomorphism, and
$\lambda(g)\delta_x=\delta_{gx}$. Let $x=h\Lambda$. For $g\in G$ and $k$ in the open subgroup $h\Lambda h^{-1}$ we have $gkx=gx$. So the map
$g\mapsto\lambda(g)\delta_x$ is constant on the open set $gh\Lambda h^{-1}$ for each $g\in G$, and it is continuous. The vectors $\delta_x$
have a dense linear span, and (1) applies.
:::

If $\Lambda=\{e\}$ is open, so that $G$ is discrete, then the representation in (4) is the left regular representation of $G$ on
$\ell^2(G)$.

:::{prf:definition} Property (T) and Kazhdan pairs
:label: def-property-t

Let $G$ be a topological group.

1. The group $G$ has *Kazhdan's property (T)*, or *property (T)*, if every unitary representation of $G$ that has almost invariant vectors
   has a nonzero invariant vector.
1. Let $Q\subseteq G$ and $\varepsilon>0$. The pair $(Q,\varepsilon)$ is a *Kazhdan pair* for $G$ if every unitary representation of $G$
   that has a $(Q,\varepsilon)$-invariant unit vector has a nonzero invariant vector.
:::

If $(Q,\varepsilon)$ is a Kazhdan pair, $Q\subseteq Q'\subseteq G$, and $0<\varepsilon'\leq\varepsilon$, then $(Q',\varepsilon')$ is a
Kazhdan pair. The set $Q$ in a Kazhdan pair need not be compact.

:::{prf:proposition} Property (T) and Kazhdan pairs
:label: prop-kazhdan-pair

Let $G$ be a topological group.

1. The group $G$ has property (T) if and only if there are a compact set $Q\subseteq G$ and an $\varepsilon>0$ such that $(Q,\varepsilon)$
   is a Kazhdan pair for $G$.
1. Let $Q\subseteq G$ and $\varepsilon>0$ be such that $(Q,\varepsilon)$ is a Kazhdan pair for $G$. Let $(\pi,H)$ be a unitary
   representation of $G$, and let $P$ be the orthogonal projection of $H$ onto $H^G$. Then

   $$
     \varepsilon\,\|\xi-P\xi\|\leq\sup_{g\in Q}\|\pi(g)\xi-\xi\|\qquad\text{for all }\xi\in H.
   $$ (eq-kazhdan-displacement)
:::

:::{prf:proof}
(1) If $(Q,\varepsilon)$ is a Kazhdan pair with $Q$ compact, then a representation with almost invariant vectors has a
$(Q,\varepsilon)$-invariant unit vector, and so it has a nonzero invariant vector. Now suppose that there is no such pair. Let $I$ be the
set of the pairs $(Q,n)$ of a compact set $Q\subseteq G$ and an integer $n\geq1$. For $i=(Q,n)\in I$ choose a unitary representation
$(\pi_i,H_i)$ of $G$ that has a $(Q,1/n)$-invariant unit vector and no nonzero invariant vector. Let $\pi=\bigoplus_{i\in I}\pi_i$
({prf:ref}`prop-unitary-representation-constructions`(2)). For a compact set $Q\subseteq G$ and $\varepsilon>0$ choose $n\geq1/\varepsilon$.
A $(Q,1/n)$-invariant unit vector in the summand of the index $(Q,n)$ is $(Q,\varepsilon)$-invariant for $\pi$. So $\pi$ has almost
invariant vectors. The components of an invariant vector of $\pi$ are invariant, so they are $0$. Hence $\pi$ has no nonzero invariant
vector, and $G$ does not have property (T).

(2) Let $K$ be the orthogonal complement of $H^G$ in $H$. For $\eta\in K$, $\zeta\in H^G$, and $g\in G$ we have
$\langle\pi(g)\eta,\zeta\rangle=\langle\eta,\pi(g^{-1})\zeta\rangle=\langle\eta,\zeta\rangle=0$. So $K$ is a closed invariant subspace, and
$K\cap H^G=0$. The representation of $G$ on $K$ has no nonzero invariant vector, and therefore no unit vector of $K$ is
$(Q,\varepsilon)$-invariant. It follows that $\sup_{g\in Q}\|\pi(g)\eta-\eta\|\geq\varepsilon\|\eta\|$ for all $\eta\in K$. For $\xi\in H$
the vector $\eta=\xi-P\xi$ is in $K$ ({prf:ref}`prop-orthogonal-complement`(1)), and $\pi(g)\eta-\eta=\pi(g)\xi-\xi$ because $P\xi$ is
invariant. This proves {eq}`eq-kazhdan-displacement`.
:::

By (2), a vector that is moved only a little by the elements of $Q$ is close to an invariant vector. In particular a vector that is fixed by
all elements of $Q$ is invariant.

:::{prf:proposition} Compact groups
:label: prop-compact-groups-property-t

For every topological group $G$ the pair $(G,\sqrt2)$ is a Kazhdan pair. So every compact group, and in particular every finite group with
the discrete topology, has property (T).
:::

:::{prf:proof}
Let $(\pi,H)$ be a unitary representation of $G$ with a unit vector $\xi$ such that $\delta=\sup_{g\in G}\|\pi(g)\xi-\xi\|<\sqrt2$. For
$g\in G$ we have $\|\pi(g)\xi-\xi\|^2=2-2\operatorname{Re}\langle\pi(g)\xi,\xi\rangle$. So $\operatorname{Re}\langle\pi(g)\xi,\xi\rangle\geq
c$ with $c=1-\delta^2/2>0$. Let $C$ be the closed convex hull of $\{\pi(g)\xi:g\in G\}$. Then $\operatorname{Re}\langle\eta,\xi\rangle\geq
c$ for all $\eta\in C$, and $\pi(g)C\subseteq C$ for all $g\in G$. By {prf:ref}`thm-closed-convex-projection`(1) there is a unique vector
$\eta\in C$ of smallest norm. For $g\in G$ the vector $\pi(g)\eta$ is in $C$ and has the same norm. So $\pi(g)\eta=\eta$. Since
$\operatorname{Re}\langle\eta,\xi\rangle\geq c>0$, the vector $\eta$ is not $0$. The second statement follows from
{prf:ref}`prop-kazhdan-pair`(1) with $Q=G$.
:::

(sec-property-t-generation)=
## Generating sets

:::{prf:theorem} Compact generation
:label: thm-property-t-compact-generation

Let $G$ be a topological group.

1. If $(Q,\varepsilon)$ is a Kazhdan pair for $G$ and $\Lambda$ is an open subgroup of $G$ with $Q\subseteq\Lambda$, then $\Lambda=G$. In
   particular, if $G$ is discrete, then the set $Q$ of every Kazhdan pair $(Q,\varepsilon)$ generates $G$.
1. If $G$ is locally compact and has property (T), then $G$ has a compact generating set. In particular a discrete group with property (T)
   is finitely generated.
1. If $G$ is locally compact and has property (T), and $S$ is a compact generating set of $G$, then there is an $\varepsilon>0$ such that
   $(S,\varepsilon)$ is a Kazhdan pair for $G$.
:::

:::{prf:proof}
(1) Let $\lambda$ be the representation of $G$ on $\ell^2(G/\Lambda)$ in {prf:ref}`prop-unitary-representation-constructions`(4), and let
$x=e\Lambda$. For $g\in Q$ we have $g\in\Lambda$, so $\lambda(g)\delta_x=\delta_{gx}=\delta_x$. By {prf:ref}`prop-kazhdan-pair`(2) the
vector $\delta_x$ is invariant. So $gx=x$ for all $g\in G$, and $\Lambda=G$. If $G$ is discrete, then the subgroup generated by $Q$ is open,
and it is equal to $G$.

(2) By {prf:ref}`prop-kazhdan-pair`(1) there is a Kazhdan pair $(Q,\varepsilon)$ with $Q$ compact. Let $V$ be a compact neighbourhood of
$e$, and let $\Lambda$ be the subgroup generated by the compact set $Q\cup V$. It has an interior point, so it is open by
{prf:ref}`prop-open-subgroups`(1). By (1), $\Lambda=G$.

(3) Let $(Q,\varepsilon_0)$ be a Kazhdan pair with $Q$ compact, and let $S'=S\cup S^{-1}\cup\{e\}$. For $n\geq1$ let $S'^n$ be the set of
the products of $n$ elements of $S'$. The sets $S'^n$ are compact by {prf:ref}`prop-compact-sets-in-groups`(1), so they are closed in the
Hausdorff space $G$. They increase with $n$, and their union is $G$, because $S$ generates $G$. By {prf:ref}`thm-baire-locally-compact` and
{prf:ref}`thm-baire-closed-cover` there is an $m\geq1$ such that $S'^m$ has an interior point $h$. Let $g\in G$. There is a $k\geq1$ with
$gh^{-1}\in S'^k$. The set $gh^{-1}S'^m\subseteq S'^{k+m}$ has the interior point $g$. So the interiors of the sets $S'^n$ form an
increasing open cover of $G$, and there is an $n\geq1$ with $Q\subseteq S'^n$.

Let $(\pi,H)$ be a unitary representation of $G$ and $\xi\in H$. For $s_1,\dots,s_n\in S'$ and $g=s_1\cdots s_n$,

$$
\begin{aligned}
\|\pi(g)\xi-\xi\|&\leq\sum_{i=1}^n\|\pi(s_1\cdots s_{i-1})(\pi(s_i)\xi-\xi)\|\\
&=\sum_{i=1}^n\|\pi(s_i)\xi-\xi\|\leq n\sup_{s\in S}\|\pi(s)\xi-\xi\|.
\end{aligned}
$$

The last inequality holds because $\|\pi(s^{-1})\xi-\xi\|=\|\xi-\pi(s)\xi\|$ and $\pi(e)\xi=\xi$. Put $\varepsilon=\varepsilon_0/n$. An
$(S,\varepsilon)$-invariant unit vector is $(Q,\varepsilon_0)$-invariant. So $(S,\varepsilon)$ is a Kazhdan pair.
:::

For a discrete group with property (T), (1) and (3) say that the finite sets $Q$ for which there is a Kazhdan pair $(Q,\varepsilon)$ are the
finite generating sets.

:::{prf:corollary} A constant for a finite generating family
:label: cor-kazhdan-squares

Let $\Gamma$ be a discrete group, and let $g_1,\dots,g_r\in\Gamma$ with $r\geq0$. The following conditions are equivalent.

- (a) The group $\Gamma$ has property (T), and the elements $g_1,\dots,g_r$ generate $\Gamma$.
- (b) There is a number $\kappa>0$ such that for every unitary representation $(\pi,H)$ of $\Gamma$ and every vector $\xi\in H$ that is
  orthogonal to $H^\Gamma$

  $$
    \sum_{j=1}^r\|\pi(g_j)\xi-\xi\|^2\geq\kappa^2\|\xi\|^2 .
  $$ (eq-kazhdan-squares)

If $(\{g_1,\dots,g_r\},\varepsilon)$ is a Kazhdan pair for $\Gamma$, then (b) holds with $\kappa=\varepsilon$.
:::

:::{prf:proof}
Let $Q=\{g_1,\dots,g_r\}$. We begin with the last statement. Let $(Q,\varepsilon)$ be a Kazhdan pair, and let $\xi$ be orthogonal to
$H^\Gamma$. By {prf:ref}`prop-kazhdan-pair`(2), $\varepsilon\|\xi\|\leq\sup_{g\in Q}\|\pi(g)\xi-\xi\|$. The square of the right-hand side is
at most the sum in {eq}`eq-kazhdan-squares`. So (b) holds with $\kappa=\varepsilon$.

If (a) holds, then by {prf:ref}`thm-property-t-compact-generation`(3) there is an $\varepsilon>0$ such that $(Q,\varepsilon)$ is a Kazhdan
pair. So (b) holds. Conversely, let $\kappa$ be as in (b), and put $\varepsilon=\kappa/\sqrt{r+1}$. If $\xi$ is a
$(Q,\varepsilon)$-invariant unit vector of a unitary representation $(\pi,H)$ of $\Gamma$, then $\sum_j\|\pi(g_j)\xi-\xi\|^2\leq
r\varepsilon^2<\kappa^2$. By (b), $\xi$ is not orthogonal to $H^\Gamma$, and so $H^\Gamma\neq0$. Hence $(Q,\varepsilon)$ is a Kazhdan pair.
Now $\Gamma$ has property (T) by {prf:ref}`prop-kazhdan-pair`(1), and $Q$ generates $\Gamma$ by
{prf:ref}`thm-property-t-compact-generation`(1).
:::

(sec-property-t-quotients-amenable)=
## Quotients, amenable groups, and subgroups of finite index

:::{prf:proposition} Quotients
:label: prop-property-t-quotients

Let $\varphi\colon G_1\to G_2$ be a continuous homomorphism of topological groups whose image is dense in $G_2$. If $(Q,\varepsilon)$ is a
Kazhdan pair for $G_1$, then $(\varphi(Q),\varepsilon)$ is a Kazhdan pair for $G_2$. So, if $G_1$ has property (T), then $G_2$ has property
(T). In particular every quotient group of a topological group with property (T) by a normal subgroup has property (T) for the quotient
topology.
:::

:::{prf:proof}
Let $(\pi,H)$ be a unitary representation of $G_2$ with a $(\varphi(Q),\varepsilon)$-invariant unit vector $\xi$. Then $\pi\circ\varphi$ is
a unitary representation of $G_1$, and $\xi$ is $(Q,\varepsilon)$-invariant for it. So there is a nonzero vector $\eta\in H$ with
$\pi(\varphi(g))\eta=\eta$ for all $g\in G_1$. The set of the $h\in G_2$ with $\pi(h)\eta=\eta$ is closed, because $h\mapsto\pi(h)\eta$ is
continuous, and it contains the dense set $\varphi(G_1)$. So $\eta$ is invariant for $\pi$. If $Q$ is compact, then so is $\varphi(Q)$, and
the second statement follows from {prf:ref}`prop-kazhdan-pair`(1). The projection onto a quotient group is a continuous surjective
homomorphism of topological groups by {prf:ref}`prop-quotient-groups`.
:::

:::{prf:theorem} Amenable groups with property (T)
:label: thm-amenable-property-t

A discrete group is finite if and only if it is amenable and has property (T).
:::

:::{prf:proof}
A finite group is amenable by {prf:ref}`thm-amenable-permanence`(1), and it has property (T) by {prf:ref}`prop-compact-groups-property-t`.
Conversely, let $\Gamma$ be a discrete amenable group with property (T). By {prf:ref}`prop-kazhdan-pair`(1) there is a Kazhdan pair
$(Q,\varepsilon)$ for $\Gamma$ with $Q$ finite. By {prf:ref}`thm-amenable-folner` there is a finite nonempty set $F\subseteq\Gamma$ with
$|gF\mathbin{\triangle}F|<\varepsilon^2|F|$ for all $g\in Q$. Let $\lambda$ be the left regular representation of $\Gamma$ on
$\ell^2(\Gamma)$ ({prf:ref}`prop-unitary-representation-constructions`(4)), and let $\xi=|F|^{-1/2}1_F$, where $1_F$ is the indicator
function of $F$. This is a unit vector, and $\lambda(g)1_F=1_{gF}$ for $g\in\Gamma$. So

$$
\|\lambda(g)\xi-\xi\|^2=\frac{|gF\mathbin{\triangle}F|}{|F|}<\varepsilon^2\qquad\text{for all }g\in Q.
$$

Since $Q$ is finite, $\xi$ is $(Q,\varepsilon)$-invariant. Hence there is a nonzero $f\in\ell^2(\Gamma)$ with $f(g^{-1}x)=f(x)$ for all
$g,x\in\Gamma$. This function is constant. A constant function other than $0$ is square summable only if $\Gamma$ is finite.
:::

:::{prf:corollary} Abelian quotients, and groups without property (T)
:label: cor-property-t-abelianisation

All groups in this statement have the discrete topology.

1. Let $\Gamma$ be a group with property (T). Every amenable quotient group of $\Gamma$ is finite. In particular the quotient of $\Gamma$ by
   its commutator subgroup is finite, and every homomorphism from $\Gamma$ to a torsion-free abelian group is trivial.
1. Infinite amenable groups, in particular infinite abelian groups, and free groups with a nonempty basis do not have property (T).
:::

:::{prf:proof}
(1) A quotient group of $\Gamma$ has property (T) by {prf:ref}`prop-property-t-quotients`. If it is amenable, then it is finite by
{prf:ref}`thm-amenable-property-t`. Abelian groups are amenable by {prf:ref}`thm-amenable-permanence`(1). So the quotient by the commutator
subgroup is finite. The image of a homomorphism from $\Gamma$ to a torsion-free abelian group is isomorphic to an abelian quotient group of
$\Gamma$. So it is a finite subgroup of a torsion-free group, and it is trivial.

(2) The first statement is {prf:ref}`thm-amenable-property-t`. A free group with a nonempty basis has a surjective homomorphism onto
$\mathbb{Z}$, and $\mathbb{Z}$ is torsion-free. So the second statement follows from (1).
:::

:::{prf:proposition} Subgroups of finite index
:label: prop-property-t-finite-index

Let $\Gamma$ be a discrete group, and let $\Lambda$ be a subgroup of finite index in $\Gamma$. Then $\Gamma$ has property (T) if and only if
$\Lambda$ has property (T).
:::

:::{prf:proof}
Let $T\subseteq\Gamma$ be a set with exactly one element in each coset $x\Lambda$ with $x\in\Gamma$, and let $n=|T|$ be the index of
$\Lambda$. For $g\in\Gamma$ and $t\in T$ there are a unique $t'\in T$ and a unique $h\in\Lambda$ with $gt=t'h$. For fixed $g$ the map
$t\mapsto t'$ is a permutation of $T$.

Suppose that $\Lambda$ has property (T). By {prf:ref}`prop-kazhdan-pair`(1) there is a Kazhdan pair $(Q,\varepsilon)$ for $\Lambda$ with $Q$
finite. Put $\delta=\varepsilon/(2+2\varepsilon)$. Then $\delta/\varepsilon+\delta=1/2$. We show that $(Q\cup T,\delta)$ is a Kazhdan pair
for $\Gamma$. Let $\xi$ be a $(Q\cup T,\delta)$-invariant unit vector of a unitary representation $(\pi,H)$ of $\Gamma$, and let $\xi'$ be
its orthogonal projection onto the space of the vectors that are fixed by $\Lambda$. By {prf:ref}`prop-kazhdan-pair`(2) for the restriction
of $\pi$ to $\Lambda$, $\|\xi-\xi'\|\leq\delta/\varepsilon$. Let

$$
\eta=\frac1n\sum_{t\in T}\pi(t)\xi'.
$$

For $g\in\Gamma$ and $t\in T$ with $gt=t'h$ as above, $\pi(g)\pi(t)\xi'=\pi(t')\pi(h)\xi'=\pi(t')\xi'$. So $\pi(g)$ permutes the summands,
and $\eta$ is invariant. For $t\in T$ we have
$\|\pi(t)\xi'-\xi\|\leq\|\pi(t)(\xi'-\xi)\|+\|\pi(t)\xi-\xi\|\leq\delta/\varepsilon+\delta=1/2$. So $\|\eta-\xi\|\leq1/2$, and $\eta\neq0$.
By {prf:ref}`prop-kazhdan-pair`(1), $\Gamma$ has property (T).

Conversely, suppose that $\Gamma$ has property (T). Let $(Q,\varepsilon)$ be a Kazhdan pair for $\Gamma$ with $Q$ finite, and let
$(\sigma,K)$ be a unitary representation of $\Lambda$ with almost invariant vectors. Let $E$ be the space of the functions $f\colon\Gamma\to
K$ with $f(xh)=\sigma(h)^{-1}f(x)$ for all $x\in\Gamma$ and $h\in\Lambda$. Such a function is determined by its values on $T$, and these can
be prescribed. So $E$ is a Hilbert space with the inner product $\langle f_1,f_2\rangle=\sum_{t\in T}\langle f_1(t),f_2(t)\rangle$. This
inner product does not depend on the choice of $T$, because $\langle f_1(th),f_2(th)\rangle=\langle f_1(t),f_2(t)\rangle$ for $h\in\Lambda$.
For $g\in\Gamma$ let $(\pi(g)f)(x)=f(g^{-1}x)$. Since $g^{-1}T$ also has exactly one element in each coset, $\pi$ is a unitary
representation of $\Gamma$ on $E$.

For $g\in\Gamma$ and $t\in T$ let $h(g,t)\in\Lambda$ be the element for which $g^{-1}t\in T\,h(g,t)$. Let $S$ be the finite set of the
elements $h(g,t)$ with $g\in Q$ and $t\in T$. Since $\sigma$ has almost invariant vectors, there is a unit vector $\eta\in K$ with
$\|\sigma(h)\eta-\eta\|\leq\varepsilon/2$ for all $h\in S$. Let $f\in E$ be the function with $f(t)=n^{-1/2}\eta$ for all $t\in T$. It is a
unit vector. For $g\in Q$ and $t\in T$ we have $(\pi(g)f)(t)=f(g^{-1}t)=n^{-1/2}\sigma(h(g,t))^{-1}\eta$. So

$$
\|\pi(g)f-f\|^2=\frac1n\sum_{t\in T}\|\sigma(h(g,t))^{-1}\eta-\eta\|^2=\frac1n\sum_{t\in T}\|\eta-\sigma(h(g,t))\eta\|^2\leq\frac{\varepsilon^2}4 .
$$

Hence $f$ is $(Q,\varepsilon)$-invariant, and there is a nonzero $f_0\in E$ with $f_0(g^{-1}x)=f_0(x)$ for all $g,x\in\Gamma$. This function
is constant. Its value $v$ is not $0$, and $v=f_0(h)=\sigma(h)^{-1}f_0(e)=\sigma(h)^{-1}v$ for all $h\in\Lambda$. So $v$ is a nonzero
invariant vector for $\sigma$.
:::

(sec-property-t-integral-matrices)=
## Groups of integral matrices

The following theorem gives examples of infinite discrete groups with property (T). One proof uses that $\operatorname{SL}_n(\mathbb{Z})$ is
a lattice in the group $\operatorname{SL}_n(\mathbb{R})$. Another proof, which also gives the constant, uses that every element of
$\operatorname{SL}_n(\mathbb{Z})$ is a product of a bounded number of matrices that differ from the unit matrix in one entry outside the
diagonal. The proof is left out here.

:::{prf:theorem} Integral matrices of determinant one
:label: thm-sl3-property-t

Let $n\geq3$. The discrete group $\operatorname{SL}_n(\mathbb{Z})$ has property (T). More precisely, for $1\leq i,j\leq n$ with $i\neq j$
let $E_{ij}$ be the matrix with the entries $1$ on the diagonal, the entry $1$ in row $i$ and column $j$, and $0$ elsewhere. Then

$$
\Bigl(\{E_{ij}:1\leq i,j\leq n,\ i\neq j\},\ \frac1{30n^2-10n+720}\Bigr)
$$

is a Kazhdan pair for $\operatorname{SL}_n(\mathbb{Z})$.
:::

For $n=3$ these are six matrices and the constant $1/960$. By {prf:ref}`thm-property-t-compact-generation`(1) the matrices $E_{ij}$ generate
$\operatorname{SL}_n(\mathbb{Z})$. By {prf:ref}`prop-property-t-finite-index` the group $\operatorname{GL}_n(\mathbb{Z})$, in which
$\operatorname{SL}_n(\mathbb{Z})$ has index $2$, and all subgroups of finite index of $\operatorname{SL}_n(\mathbb{Z})$ have property (T)
for $n\geq3$. The condition $n\geq3$ cannot be left out.

:::{prf:example} The group of integral matrices of size two
:label: ex-sl2-no-property-t

The discrete group $\operatorname{SL}_2(\mathbb{Z})$ and its subgroups of finite index do not have property (T). By
{prf:ref}`prop-property-t-finite-index` it is enough to consider $\operatorname{SL}_2(\mathbb{Z})$, and by
{prf:ref}`cor-property-t-abelianisation`(1) it is enough to find an infinite amenable quotient group. By
{prf:ref}`ex-modular-group-presentation` the quotient group $\operatorname{PSL}_2(\mathbb{Z})$ is generated by two elements $S$ and $U$ with
the defining relations $S^2=1$ and $U^3=1$. Let $\omega=e^{2\pi i/3}$, and consider the maps $s(z)=-z$ and $u(z)=\omega z+1$ of $\mathbb{C}$
to itself. We have $s^2=1$, and $u^3(z)=\omega^3z+\omega^2+\omega+1=z$. So there is a surjective homomorphism from
$\operatorname{PSL}_2(\mathbb{Z})$ onto the group $A$ generated by $s$ and $u$. Every element of $A$ has the form $z\mapsto az+b$ with
$a^6=1$ and $b\in\mathbb{C}$. The map that takes it to $a$ is a homomorphism to an abelian group, and its kernel consists of translations
and is abelian. So $A$ is solvable, and it is amenable by {prf:ref}`cor-amenable-solvable-free`(1). It is infinite, because it contains the
translation

$$
(sus^{-1}u^{-1})(z)=-\bigl(\omega(-\omega^{-1}(z-1))+1\bigr)=z-2 .
$$
:::

(sec-conjugate-representations)=
## Conjugate representations and Hilbert–Schmidt operators

The question whether two representations have equivalent subrepresentations of nonzero finite dimension is a question on the invariant
vectors of a third one. For this one needs the conjugate of a representation.

:::{prf:definition} Conjugate Hilbert space and conjugate representation
:label: def-conjugate-representation

Let $K$ be a Hilbert space.

1. The *conjugate Hilbert space* $\overline K$ has an element $\overline y$ for each $y\in K$, with the operations and the inner product

   $$
     \overline x+\overline y=\overline{x+y},\qquad\lambda\,\overline y=\overline{\overline\lambda\,y},\qquad
     \langle\overline x,\overline y\rangle=\langle y,x\rangle\qquad(x,y\in K,\ \lambda\in\mathbb{C}).
   $$
1. For a bounded linear operator $T$ on $K$ let $\overline T$ be the operator on $\overline K$ with $\overline T\,\overline y=\overline{Ty}$
   for $y\in K$.
1. Let $\sigma$ be a unitary representation of a topological group $G$ on $K$. The *conjugate representation* $\overline\sigma$ is the
   unitary representation of $G$ on $\overline K$ with $\overline\sigma(g)=\overline{\sigma(g)}$ for $g\in G$.
:::

The inner product of $\overline K$ is linear in the first variable, since $\langle\lambda\overline x,\overline y\rangle=\langle
y,\overline\lambda x\rangle=\lambda\langle\overline x,\overline y\rangle$, and $\|\overline y\|=\|y\|$. So $\overline K$ is a Hilbert space.
The operator $\overline T$ is linear, because $\overline T(\lambda\overline y)=\overline{T(\overline\lambda y)}=\lambda\,\overline
T\,\overline y$, and it is bounded with $\|\overline T\|=\|T\|$. We have $\overline{ST}=\overline S\,\overline T$, and $\overline T$ is
unitary if $T$ is. Since $\|\overline{\sigma(g)}\,\overline y-\overline{\sigma(h)}\,\overline y\|=\|\sigma(g)y-\sigma(h)y\|$,
$\overline\sigma$ is a unitary representation. If $(e_i)_{i\in I}$ is an orthonormal basis of $K$, then $(\overline{e_i})_{i\in I}$ is an
orthonormal basis of $\overline K$, and $\langle\overline T\,\overline{e_j},\overline{e_i}\rangle=\langle e_i,Te_j\rangle$ is the complex
conjugate of $\langle Te_j,e_i\rangle$. So the matrix of $\overline T$ in the second basis is the complex conjugate of the matrix of $T$ in
the first one.

:::{prf:lemma} Tensor products with a conjugate space
:label: lem-conjugate-tensor-hilbert-schmidt

Let $H$ and $K$ be Hilbert spaces, and let $S_2(K,H)$ be the Hilbert space of the Hilbert–Schmidt operators from $K$ to $H$.

1. There is a unique unitary operator $V$ from $H\otimes\overline K$ onto $S_2(K,H)$ with $V(x\otimes\overline y)=\theta_{x,y}$ for all
   $x\in H$ and $y\in K$, where $\theta_{x,y}z=\langle z,y\rangle x$ for $z\in K$. For bounded linear operators $S$ on $H$ and $T$ on $K$
   and for $X\in S_2(K,H)$,

   $$
     V(S\otimes\overline T)V^{-1}X=SXT^*.
   $$
1. Suppose that $H=K$ has finite dimension $d\geq1$. For an orthonormal basis $(e_1,\dots,e_d)$ of $K$ let
   $\zeta=d^{-1/2}\sum_{i=1}^de_i\otimes\overline{e_i}$. This is a unit vector of $K\otimes\overline K$ with $V\zeta=d^{-1/2}1_K$, so it
   does not depend on the basis. For linear operators $S$ and $T$ on $K$,

   $$
     \langle(S\otimes\overline T)\zeta,\zeta\rangle=\frac1d\operatorname{tr}(ST^*).
   $$
:::

:::{prf:proof}
(1) The map $(x,\overline y)\mapsto\theta_{x,y}$ from $H\times\overline K$ to $S_2(K,H)$ is well defined by
{prf:ref}`prop-hilbert-schmidt-norm`(4). It is bilinear: for $\lambda\in\mathbb{C}$ the vector $\lambda\overline y$ is the conjugate of
$\overline\lambda y$, and $\theta_{x,\overline\lambda y}z=\langle z,\overline\lambda y\rangle x=\lambda\theta_{x,y}z$. Let $(e_i)_{i\in I}$
be an orthonormal basis of $K$. For $x,x'\in H$ and $y,y'\in K$,

$$
\begin{aligned}
\langle\theta_{x,y},\theta_{x',y'}\rangle&=\sum_{i\in I}\langle\langle e_i,y\rangle x,\langle e_i,y'\rangle x'\rangle
=\langle x,x'\rangle\sum_{i\in I}\langle y',e_i\rangle\langle e_i,y\rangle\\
&=\langle x,x'\rangle\langle y',y\rangle=\langle x,x'\rangle\langle\overline y,\overline{y'}\rangle .
\end{aligned}
$$

The operators $\theta_{x,y}$ have a dense linear span in $S_2(K,H)$ by {prf:ref}`thm-hilbert-schmidt-hilbert-space`(3). So
{prf:ref}`prop-elementary-tensors`(4) gives the unitary operator $V$ and its uniqueness. For $z\in K$ we have $S\theta_{x,y}T^*z=\langle
T^*z,y\rangle Sx=\langle z,Ty\rangle Sx=\theta_{Sx,Ty}z$. Hence

$$
V(S\otimes\overline T)(x\otimes\overline y)=V(Sx\otimes\overline{Ty})=\theta_{Sx,Ty}=S\,V(x\otimes\overline y)\,T^* .
$$

The map $X\mapsto SXT^*$ is bounded on $S_2(K,H)$ by {prf:ref}`prop-hilbert-schmidt-norm`(3). So the two bounded operators
$V(S\otimes\overline T)$ and $u\mapsto S(Vu)T^*$ agree on the elementary tensors, and they are equal by
{prf:ref}`prop-elementary-tensors`(3).

(2) We have $V\zeta=d^{-1/2}\sum_i\theta_{e_i,e_i}=d^{-1/2}1_K$. The norm of $1_K$ in $S_2(K)$ is $d^{1/2}$. So $\zeta$ is a unit vector. By
(1),

$$
\langle(S\otimes\overline T)\zeta,\zeta\rangle=\frac1d\langle ST^*,1_K\rangle=\frac1d\sum_{i=1}^d\langle ST^*e_i,e_i\rangle=\frac1d\operatorname{tr}(ST^*).
$$
:::

:::{prf:proposition} Invariant vectors in tensor products
:label: prop-invariant-vectors-tensor

Let $(\pi,H)$ and $(\sigma,K)$ be unitary representations of a topological group $G$, and let $V$ be the unitary operator of
{prf:ref}`lem-conjugate-tensor-hilbert-schmidt`. We say that a unitary representation *contains* a second one if it has a subrepresentation
that is equivalent to the second one.

1. A vector $u\in H\otimes\overline K$ is invariant for $\pi\otimes\overline\sigma$ if and only if the Hilbert–Schmidt operator $X=Vu$
   satisfies $\pi(g)X=X\sigma(g)$ for all $g\in G$.
1. The representation $\pi\otimes\overline\sigma$ has a nonzero invariant vector if and only if there is a unitary representation of nonzero
   finite dimension that is contained in $\pi$ and in $\sigma$.
1. If $\sigma$ is irreducible, then $\pi\otimes\overline\sigma$ has a nonzero invariant vector if and only if $\sigma$ has finite dimension
   and is contained in $\pi$.
1. Suppose that $\sigma$ is irreducible of finite dimension and that $\pi=\bigoplus_{i\in I}\pi_i$ for a family $(\pi_i,H_i)_{i\in I}$ of
   unitary representations. Then $\pi$ contains $\sigma$ if and only if $\pi_i$ contains $\sigma$ for some $i\in I$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-conjugate-tensor-hilbert-schmidt`(1), $V(\pi(g)\otimes\overline{\sigma(g)})u=\pi(g)X\sigma(g)^*$. This is equal to $X$
if and only if $\pi(g)X=X\sigma(g)$.

(2) Suppose first that there is a nonzero invariant vector, and let $X\neq0$ be the corresponding operator from (1). Taking adjoints in
$\pi(g^{-1})X=X\sigma(g^{-1})$ we get $X^*\pi(g)=\sigma(g)X^*$ for all $g\in G$. So the operator $X^*X$ satisfies
$X^*X\sigma(g)=X^*\pi(g)X=\sigma(g)X^*X$. It is self-adjoint, and it is not $0$, because $\langle X^*Xz,z\rangle=\|Xz\|^2$ for $z\in K$. It
is a Hilbert–Schmidt operator by {prf:ref}`prop-hilbert-schmidt-norm`(3), and therefore compact by
{prf:ref}`thm-hilbert-schmidt-singular-values`. By {prf:ref}`thm-compact-self-adjoint-spectral-theorem` it has an eigenvalue $\lambda\neq0$,
and the eigenspace $E$ of $\lambda$ has nonzero finite dimension. For $z\in E$ we have $\lambda\|z\|^2=\|Xz\|^2$, so $\lambda>0$. Since
$\sigma(g)$ commutes with $X^*X$, the space $E$ is invariant for $\sigma$. For $z,z'\in E$ we have $\langle Xz,Xz'\rangle=\langle
X^*Xz,z'\rangle=\lambda\langle z,z'\rangle$. So $\lambda^{-1/2}X$ maps $E$ isometrically onto the subspace $X(E)$ of $H$. This subspace has
finite dimension, and it is invariant for $\pi$, because $\pi(g)Xz=X\sigma(g)z$. So $\lambda^{-1/2}X$ gives an equivalence of the
representations on $E$ and on $X(E)$.

Conversely, let $E\subseteq K$ and $F\subseteq H$ be invariant subspaces of nonzero finite dimension, and let $W$ be a unitary operator from
$E$ onto $F$ with $W\sigma(g)z=\pi(g)Wz$ for $z\in E$ and $g\in G$. Let $P$ be the orthogonal projection of $K$ onto $E$. The orthogonal
complement of $E$ is also invariant for $\sigma$, because $\langle\sigma(g)z,y\rangle=\langle z,\sigma(g^{-1})y\rangle=0$ for $z$ orthogonal
to $E$ and $y\in E$. So $P\sigma(g)=\sigma(g)P$. Let $X=WP$, as an operator from $K$ to $H$. For an orthonormal basis $(e_1,\dots,e_d)$ of
$E$ it is the sum of the operators $\theta_{We_i,e_i}$, so it is a Hilbert–Schmidt operator. It is not $0$, and
$X\sigma(g)=W\sigma(g)P=\pi(g)WP=\pi(g)X$. So $V^{-1}X$ is a nonzero invariant vector by (1).

(3) If $\sigma$ is irreducible, then its only subrepresentation of nonzero dimension is $\sigma$ itself. So (3) follows from (2).

(4) If $\pi_i$ contains $\sigma$, then so does $\pi$. Conversely, let $\pi$ contain $\sigma$. By (3) there is a nonzero invariant vector $u$
of $\pi\otimes\overline\sigma$. For $i\in I$ let $P_i\colon H\to H_i$ be the projection onto the component of the index $i$. It satisfies
$P_i\pi(g)=\pi_i(g)P_i$. So $u_i=(P_i\otimes1)u$ is an invariant vector of $\pi_i\otimes\overline\sigma$ by
{prf:ref}`prop-tensor-operator-rules`(2). If $u_i=0$ for all $i$, then for $x\in H_i$ and $y\in K$ we have $\langle u,P_i^*x\otimes\overline
y\rangle=\langle u,(P_i\otimes1)^*(x\otimes\overline y)\rangle=\langle u_i,x\otimes\overline y\rangle=0$ by
{prf:ref}`prop-tensor-operator-rules`(3). The vectors $P_i^*x$ with $i\in I$ and $x\in H_i$ are the vectors of $H$ with at most one
component other than $0$, and they have a dense linear span in $H$. So $u=0$ by {prf:ref}`prop-elementary-tensors`(3), a contradiction.
Hence $u_i\neq0$ for some $i$, and $\pi_i$ contains $\sigma$ by (3).
:::

(sec-property-t-finite-dimensional)=
## Irreducible representations of finite dimension

:::{prf:lemma} Sums of unitary operators
:label: lem-kazhdan-sum-of-unitaries

Let $U_1,\dots,U_r$ be unitary operators on a nonzero Hilbert space $H$, with $r\geq0$, and let $\kappa\geq0$ be such that

$$
\sum_{j=1}^r\|U_j\xi-\xi\|^2\geq\kappa^2\|\xi\|^2\qquad\text{for all }\xi\in H.
$$

1. $\displaystyle\frac12\sum_{j=1}^r(U_j+U_j^*)\leq\Bigl(r-\frac{\kappa^2}2\Bigr)1$.
1. $\displaystyle\Bigl\|1+\sum_{j=1}^rU_j\Bigr\|\leq\bigl((r+1)^2-\kappa^2\bigr)^{1/2}$.
:::

:::{prf:proof}
Let $\xi\in H$. We have $\|U_j\xi-\xi\|^2=2\|\xi\|^2-2\operatorname{Re}\langle U_j\xi,\xi\rangle$. Let $A$ be the operator on the left-hand
side of (1). Then $\langle A\xi,\xi\rangle=\sum_j\operatorname{Re}\langle U_j\xi,\xi\rangle$, and the assumption gives $2r\|\xi\|^2-2\langle
A\xi,\xi\rangle\geq\kappa^2\|\xi\|^2$. This is (1).

For vectors $\eta_0,\dots,\eta_r\in H$, expanding the inner products gives

$$
\Bigl\|\sum_{j=0}^r\eta_j\Bigr\|^2=(r+1)\sum_{j=0}^r\|\eta_j\|^2-\sum_{0\leq i<j\leq r}\|\eta_i-\eta_j\|^2 .
$$

Take $\eta_0=\xi$ and $\eta_j=U_j\xi$ for $j\geq1$. All these vectors have the norm $\|\xi\|$. If we keep only the terms with $i=0$ in the
last sum, we get

$$
\Bigl\|\xi+\sum_{j=1}^rU_j\xi\Bigr\|^2\leq(r+1)^2\|\xi\|^2-\sum_{j=1}^r\|\xi-U_j\xi\|^2\leq\bigl((r+1)^2-\kappa^2\bigr)\|\xi\|^2 .
$$

Since $H\neq0$, the number $(r+1)^2-\kappa^2$ is not negative, and (2) follows.
:::

:::{prf:proposition} Finitely many representations of each dimension
:label: prop-property-t-finite-dimensional

Let $\Gamma$ be a discrete group with property (T), let $g_1,\dots,g_r$ generate $\Gamma$, and let $\kappa>0$ satisfy condition (b) of
{prf:ref}`cor-kazhdan-squares`; such a number exists by this corollary.

1. Let $\pi$ and $\sigma$ be irreducible unitary representations of $\Gamma$ on the same Hilbert space of finite dimension that are not
   equivalent. Then

   $$
     \sum_{j=1}^r\|\pi(g_j)-\sigma(g_j)\|^2\geq\kappa^2 .
   $$
1. For every integer $d\geq1$ there are only finitely many equivalence classes of irreducible unitary representations of $\Gamma$ of
   dimension $d$.
1. If $(\pi_n)_{n\in\mathbb{N}}$ is a sequence of irreducible unitary representations of $\Gamma$ of finite dimension and no two of them are
   equivalent, then $\dim\pi_n\to\infty$.
:::

:::{prf:proof}
(1) Let $K$ be the space of the two representations, and let $d$ be its dimension. If $\pi$ contained $\sigma$, then it would be equivalent
to $\sigma$, because it is irreducible. So $\tau=\pi\otimes\overline\sigma$ has no nonzero invariant vector by
{prf:ref}`prop-invariant-vectors-tensor`(3). Let $V$ be the unitary operator of {prf:ref}`lem-conjugate-tensor-hilbert-schmidt` for $H=K$,
and let $\xi=V^{-1}1_K$. By that lemma

$$
V(\tau(g)\xi-\xi)=\pi(g)\sigma(g)^*-1_K=(\pi(g)-\sigma(g))\sigma(g)^* .
$$

By {prf:ref}`prop-hilbert-schmidt-norm` the norm of $1_K$ in $S_2(K)$ is $d^{1/2}$, and so is that of $\sigma(g)^*$. So $\|\xi\|^2=d$ and
$\|\tau(g)\xi-\xi\|^2\leq d\,\|\pi(g)-\sigma(g)\|^2$. Now {eq}`eq-kazhdan-squares` for $\tau$ and $\xi$ gives $\kappa^2d\leq
d\sum_j\|\pi(g_j)-\sigma(g_j)\|^2$.

(2) Every unitary representation of dimension $d$ is equivalent to one on $\mathbb{C}^d$. Suppose that there is a sequence $(\pi_n)$ of
irreducible unitary representations on $\mathbb{C}^d$ of which no two are equivalent. The unitary group $U(d)$ is a closed bounded subset of
a space of matrices of finite dimension, so it is compact. Hence the sequence of the points $(\pi_n(g_1),\dots,\pi_n(g_r))$ of the compact
space $U(d)^r$ has a convergent subsequence. So there are $m\neq n$ with $\sum_j\|\pi_m(g_j)-\pi_n(g_j)\|^2<\kappa^2$. This contradicts (1).

(3) By (2), for each $d$ there are only finitely many $n\in\mathbb{N}$ with $\dim\pi_n\leq d$.
:::

So the dimensions must grow if a discrete group with property (T) has infinitely many classes of irreducible representations of finite
dimension. The next proposition gives groups for which there are infinitely many classes.

:::{prf:proposition} Residually finite groups have many irreducible representations
:label: prop-residually-finite-irreducibles

Let $\Gamma$ be an infinite residually finite group with the discrete topology. There is a sequence $(\pi_n)_{n\in\mathbb{N}}$ of
irreducible unitary representations of $\Gamma$ of finite dimension such that no two of them are equivalent and the kernel of each $\pi_n$
has finite index in $\Gamma$.
:::

:::{prf:proof}
Let $\mathcal{R}$ be the set of the equivalence classes of the irreducible unitary representations of $\Gamma$ of finite dimension whose
kernel has finite index. It is enough to show that $\mathcal{R}$ is infinite. Suppose that $\mathcal{R}$ is finite, with the representatives
$\sigma_1,\dots,\sigma_m$. Let $N$ be the intersection of $\Gamma$ and the kernels of $\sigma_1,\dots,\sigma_m$. It has finite index in
$\Gamma$.

Let $M$ be a normal subgroup of finite index in $\Gamma$. Let $\lambda$ be the representation of $\Gamma$ on $\ell^2(\Gamma/M)$ in
{prf:ref}`prop-unitary-representation-constructions`(4). Its space has finite dimension. The orthogonal complement of an invariant subspace
is invariant. So, by induction on the dimension, $\ell^2(\Gamma/M)$ is an orthogonal sum of finitely many irreducible invariant subspaces.
The elements of $M$ act trivially on $\Gamma/M$, because $M$ is normal. So the class of the representation on each of these subspaces is in
$\mathcal{R}$, and $N$ acts trivially on it. Hence $\lambda(g)=1$ for $g\in N$. In particular
$\delta_{gM}=\lambda(g)\delta_{eM}=\delta_{eM}$, and $g\in M$. We have shown that $N\subseteq M$ for every normal subgroup $M$ of finite
index. By {prf:ref}`prop-residually-finite-characterisations` the intersection of all these subgroups is $\{e\}$. So $N=\{e\}$, and since
$N$ has finite index, $\Gamma$ is finite. This is a contradiction.
:::

If $\pi$ has finite dimension, then the unit vector $\zeta$ of {prf:ref}`lem-conjugate-tensor-hilbert-schmidt`(2) is invariant for
$\pi\otimes\overline\pi$. For a group with property (T), the next proposition compares this with the tensor products
$\rho\otimes\overline\pi$ of $\overline\pi$ with other representations $\rho$. The gap $\kappa^2/2$ in it does not depend on the
representations.

:::{prf:proposition} A uniform gap for inequivalent irreducible representations
:label: prop-property-t-irreducibles

Let $\Gamma$ be a discrete group with property (T), let $g_1,\dots,g_r$ generate $\Gamma$, and let $\kappa>0$ satisfy condition (b) of
{prf:ref}`cor-kazhdan-squares`; such a number exists by this corollary.

1. Let $\pi$ be an irreducible unitary representation of $\Gamma$ of finite dimension, and let $\rho$ be a unitary representation of
   $\Gamma$ that has no subrepresentation equivalent to $\pi$. Then on $H_\rho\otimes\overline{H_\pi}$

   $$
     \frac12\sum_{j=1}^r\Bigl(\rho(g_j)\otimes\overline{\pi(g_j)}+\bigl(\rho(g_j)\otimes\overline{\pi(g_j)}\bigr)^*\Bigr)\leq\Bigl(r-\frac{\kappa^2}2\Bigr)1 .
   $$ (eq-tensor-gap)

   If $\rho\neq0$, then moreover $\bigl\|1+\sum_{j=1}^r\rho(g_j)\otimes\overline{\pi(g_j)}\bigr\|\leq((r+1)^2-\kappa^2)^{1/2}$.
1. Let $\pi$ be a unitary representation of $\Gamma$ of finite dimension $d\geq1$, let $(e_1,\dots,e_d)$ be an orthonormal basis of $H_\pi$,
   and let $\zeta=d^{-1/2}\sum_{i=1}^de_i\otimes\overline{e_i}$. Then

   $$
     \sum_{j=1}^r\bigl(\pi(g_j)\otimes\overline{\pi(g_j)}\bigr)\zeta=r\,\zeta .
   $$
1. Suppose that $\Gamma$ is infinite and residually finite. There is a sequence $(\pi_n)_{n\in\mathbb{N}}$ of irreducible unitary
   representations of $\Gamma$ of finite dimension such that no two of them are equivalent and the kernel of each $\pi_n$ has finite index.
   For every such sequence $\dim\pi_n\to\infty$, and {eq}`eq-tensor-gap` holds for $\rho=\bigoplus_{s\in S}\pi_s$ and $\pi=\pi_n$ whenever
   $S\subseteq\mathbb{N}$ and $n\in\mathbb{N}\setminus S$.
:::

:::{prf:proof}
(1) If $\rho=0$, there is nothing to prove. Let $\rho\neq0$. By {prf:ref}`prop-invariant-vectors-tensor`(3) the representation
$\tau=\rho\otimes\overline\pi$ has no nonzero invariant vector. So {eq}`eq-kazhdan-squares` holds for $\tau$ and for all $\xi\in
H_\rho\otimes\overline{H_\pi}$. The two statements are {prf:ref}`lem-kazhdan-sum-of-unitaries` for the unitary operators $U_j=\tau(g_j)$.

(2) By {prf:ref}`lem-conjugate-tensor-hilbert-schmidt`,
$V\bigl(\pi(g)\otimes\overline{\pi(g)}\bigr)\zeta=d^{-1/2}\pi(g)\pi(g)^*=d^{-1/2}1=V\zeta$ for all $g\in\Gamma$. So $\zeta$ is invariant,
and the sum of the $r$ operators takes it to $r\,\zeta$.

(3) The sequence exists by {prf:ref}`prop-residually-finite-irreducibles`, and $\dim\pi_n\to\infty$ by
{prf:ref}`prop-property-t-finite-dimensional`(3). Let $S\subseteq\mathbb{N}$, $n\in\mathbb{N}\setminus S$, and $\rho=\bigoplus_{s\in
S}\pi_s$. For $s\in S$ the irreducible representation $\pi_s$ is not equivalent to $\pi_n$, so it does not contain $\pi_n$. By
{prf:ref}`prop-invariant-vectors-tensor`(4) $\rho$ does not contain $\pi_n$, and (1) applies.
:::

By {prf:ref}`prop-sln-residually-finite` and {prf:ref}`thm-sl3-property-t`, all this applies to the group $\operatorname{SL}_n(\mathbb{Z})$
for $n\geq3$, which is infinite and residually finite and has property (T). For $\operatorname{SL}_3(\mathbb{Z})$ and its six generators
$E_{ij}$ one can take $\kappa=1/960$, by the last statement of {prf:ref}`cor-kazhdan-squares`. Then the operator on the left-hand side of
{eq}`eq-tensor-gap` is at most $(6-1/1843200)1$ if $\rho$ does not contain $\pi$. For $\rho=\pi$ the same expression has the eigenvalue $6$:
the vector $\zeta$ in (2) is invariant, so it is also fixed by the adjoints of the operators $\pi(g_j)\otimes\overline{\pi(g_j)}$.

% history

Kazhdan introduced property (T) in 1967 in a paper of three pages {cite:p}`Kazhdan1967`. He defined it for locally compact groups by the
condition that the trivial representation of dimension one is isolated in a suitable space of unitary representations. He proved that a
locally compact group with this property is compactly generated and that its largest Hausdorff abelian quotient is compact, that the groups
$\operatorname{SL}_n(K)$ over a local field $K$ have the property for $n\geq3$, and that a lattice has it if and only if the group that
contains the lattice has it. So the fundamental groups of many locally symmetric spaces of finite volume are finitely generated (pp. 4–5 of
{cite}`BekkaHarpeValette2008`).

The first three subsections and the fifth subsection of this page follow the monograph {cite:p}`BekkaHarpeValette2008`. The definitions with
almost invariant vectors and Kazhdan pairs are taken from there. These definitions make sense for all topological groups, and this became
clear with the work of Shalom (p. 18 of {cite}`BekkaHarpeValette2008`). For locally compact groups they agree with the original condition
(Theorem 1.2.5 and Remark 1.2.6, pp. 35–36 of {cite}`BekkaHarpeValette2008`). {prf:ref}`thm-amenable-property-t` holds for locally compact
groups in the form that a group is compact if and only if it is amenable and has property (T) (Theorem 1.1.6, p. 31 of
{cite}`BekkaHarpeValette2008`).

In 1973 Margulis used the property for the first time outside group theory. He showed that the finite quotients of an infinite residually
finite group with property (T), with a fixed finite generating set, give explicit families of expanding graphs (p. 8 of
{cite}`BekkaHarpeValette2008`). Another description comes from results of Delorme and Guichardet in the 1970s: a locally compact group that
is a countable union of compact sets has property (T) if and only if each of its continuous actions by affine isometries on a Hilbert space
has a fixed point (p. 9 of {cite}`BekkaHarpeValette2008`). These subjects are not treated on this page.

The representations of finite dimension were studied by S. P. Wang in 1975 {cite:p}`Wang1975`. By a theorem in that paper a locally compact
group has property (T) if and only if all its irreducible unitary representations of finite dimension are isolated points of the space of
irreducible representations (Theorem 1.2.5 and Remark 1.2.6, pp. 35–36 of {cite}`BekkaHarpeValette2008`). Wassermann attributes to the same
paper the theorem that there are only finitely many of them in each dimension (p. 426 of {cite}`Wassermann1991`).
{prf:ref}`prop-property-t-finite-dimensional` gives this for discrete groups, with a short proof from the constant of
{prf:ref}`cor-kazhdan-squares`.

Property (T) of $\operatorname{SL}_n(\mathbb{Z})$ for $n\geq3$ follows from Kazhdan's results on $\operatorname{SL}_n(\mathbb{R})$ and on
lattices. In 1999 Shalom gave a proof that does not use that it is a lattice in the group of real matrices {cite:p}`Shalom1999`, (p. 184 of
{cite}`BekkaHarpeValette2008`). It uses that every element of $\operatorname{SL}_n(\mathbb{Z})$ is a product of at most $\frac12(3n^2-n)+36$
matrices that differ from the unit matrix in one entry outside the diagonal, by a theorem of Carter and Keller (Theorem 4.1.3, p. 185 of
{cite}`BekkaHarpeValette2008`). The version of Shalom's proof in the monograph gives the constant in {prf:ref}`thm-sl3-property-t` (Theorem
4.2.5, p. 199 of {cite}`BekkaHarpeValette2008`). Kassabov improved the constant to $1/(42\sqrt n+860)$, and the order $1/\sqrt n$ is the
best possible (Remark 4.2.6, p. 200 of {cite}`BekkaHarpeValette2008`).

In the theory of operator algebras, Wassermann extended in 1991 a result of Voiculescu {cite:p}`Voiculescu1990` and proved the following.
Let $g_1,\dots,g_r$ generate a discrete group with property (T), and let one of them be the identity. Then there is a constant $C<r$ such
that for irreducible representations $\pi$ and $\rho$ that are not equivalent the norm of $\sum_j\pi(g_j)\otimes\overline{\rho(g_j)}$ is at
most $C$, while for $\pi=\rho$ of finite dimension it is $r$ (Lemma 1, pp. 424–425 of {cite}`Wassermann1991`). He used this for groups that
have infinitely many inequivalent irreducible representations of finite dimension, with $\operatorname{SL}_3(\mathbb{Z})$ as the example.
Junge and Pisier used Voiculescu's method in 1995 in the theory of operator spaces, for the proof that certain spaces of finite-dimensional
operator spaces are not separable (Remark 2.10, pp. 348–350 of {cite}`JungePisier1995`). The inequality {eq}`eq-tensor-gap` for the real
part, with sums $\rho=\bigoplus_{s\in S}\pi_s$ as in {prf:ref}`prop-property-t-irreducibles`(3), is used in this form in a preprint of
Lupini on operator spaces of dimension two {cite:p}`LupiniOperatorPlanes2026`, which has not been refereed. The preprint also contains the
argument that proves {prf:ref}`prop-residually-finite-irreducibles`. No proof on this page depends on the preprint.

% formalisation-note

Tau Ceti has property (T) for discrete groups in the directory `TauCeti/GroupTheory/PropertyT` (by the Tau Ceti contributors). The
definition there is relative: it is made for a subgroup of the group, and property (T) is the case of the whole group. The file `Basic.lean`
has images under homomorphisms and finite groups, `KazhdanPair.lean` has Kazhdan pairs with a finite set and the estimate for the distance
to the invariant vectors, `Foelner.lean` and `Int.lean` show that infinite groups with Følner sets, in particular the group of the integers,
do not have property (T), and `FiniteIndex.lean` has the theorem on subgroups of finite index. The file `SpecialLinear.lean` shows the
relative property for the normal subgroup $\mathbb{Z}^2$ of the semidirect product of $\mathbb{Z}^2$ and $\operatorname{SL}_2(\mathbb{Z})$,
which is a step in proofs of {prf:ref}`thm-sl3-property-t`; the theorem itself is not proved there. Topological groups that are not
discrete, the generation of groups by Kazhdan sets, and the statements on representations of finite dimension are not covered by the linked
declarations.
