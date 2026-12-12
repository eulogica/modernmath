(sec-cohomological-length-groupoids)=
# Cohomological length of groupoids

The first cohomology of a groupoid ([](#sec-topological-groupoids)) is
the quotient of the cocycles by the coboundaries. When the coboundaries do not
form a closed subgroup of the Polish group of cocycles, this quotient forgets
how closely a cocycle can be approximated by coboundaries. LogicArtificialis
keeps this information by regarding the cohomology as a group with a Polish
cover and measuring it by its phantom length
({prf:ref}`def-la-phantom-length`), a countable, possibly fractional,
ordinal. The results of this section, from a preprint of LogicArtificialis
posted on Zenodo {cite}`LupiniGroupoidLength2026`, compare three versions of
this length for a locally compact Polish groupoid with compact unit space: with
real coefficients, with bounded real coefficients and with coefficients in the
circle. Passing from real to circle coefficients preserves the length exactly;
the bounded real length differs from it only in three low pairs of values, two
of which cannot occur when the source map is open, in particular for étale
groupoids and so for the Weyl groupoids of Cartan pairs. For these, once the
circle length is at least $1$, all the lengths agree with the derivation and
automorphism lengths of [](#sec-derivation-automorphism-length). When
the unit space is compact and scattered, the real lengths are $0$ or successor
ordinals ({prf:ref}`thm-gcl-scattered-real-rigidity`), by a result of a
second preprint of LogicArtificialis posted on Zenodo, on scattered C*-algebras
{cite}`LupiniScattered2026`. The preprints have not been refereed; their results
are proved below by their arguments.

:::{prf:definition} Cohomological length
:label: def-la-cohomological-length

Let $G$ be a locally compact Polish groupoid and $M$ a Polish abelian group.
With the topology of uniform convergence on compact sets, every group of
continuous cochains $C^n(G;M)$ is a Polish group and the differentials are
continuous, so the cocycles $Z^n(G;M)$ form a closed subgroup. The coboundaries
$B^n(G;M)$ need not be closed, but carry the Polish group topology that makes
$d^{n-1}\colon C^{n-1}(G;M)\to B^n(G;M)$ a quotient map, and the inclusion of
$B^n(G;M)$ in $Z^n(G;M)$ is continuous. Thus $H^n(G;M)=Z^n(G;M)/B^n(G;M)$ is a
group with a Polish cover. Its phantom length is the *cohomological length*
$\ell^n(G;M)\in\omega_1^{\mathrm{Ph}}$ of $G$ in degree $n$ with coefficients in
$M$ (Definition 3.1 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:definition} Bounded-real cohomological length
:label: def-la-bounded-cohomological-length

Let $G$ be a locally compact Polish groupoid with compact unit space. The bounded
continuous real $1$-cocycles $Z^1_{\mathrm b}(G;\mathbb{R})$ form a Banach space
for the supremum norm $\|c\|_\infty=\sup_{\gamma\in G}|c(\gamma)|$. Since the unit
space is compact, every real coboundary is bounded, and $B^1(G;\mathbb{R})$, with
the quotient Banach norm of $C(G^{(0)},\mathbb{R})$, is a subspace of
$Z^1_{\mathrm b}(G;\mathbb{R})$. Write $H^1_{\mathrm b}(G;\mathbb{R})
=Z^1_{\mathrm b}(G;\mathbb{R})/B^1(G;\mathbb{R})$, and let
$\operatorname{Ph}^0Z^1_{\mathrm b}(G;\mathbb{R})$ be the norm closure of
$B^1(G;\mathbb{R})$; the quotient
$\operatorname{Ph}^0H^1_{\mathrm b}(G;\mathbb{R})
=\operatorname{Ph}^0Z^1_{\mathrm b}(G;\mathbb{R})/B^1(G;\mathbb{R})$ is a phantom
Banach space with a Polish cover. The *bounded-real cohomological length* is
$\ell^1_{\mathrm b}(G;\mathbb{R})=0$ if $H^1_{\mathrm b}(G;\mathbb{R})=0$, and
otherwise

$$
\ell^1_{\mathrm b}(G;\mathbb{R})
=1+\ell_{\mathrm{Ph}}\bigl(\operatorname{Ph}^0H^1_{\mathrm b}(G;\mathbb{R})\bigr)
$$

Definition 3.2 of {cite}`LupiniGroupoidLength2026`. The shift by one places it on the
same scale as $\ell^1(G;\mathbb{R})$ (compare {prf:ref}`prop-la-gcl-first-solecki`).
:::

(sec-gcl-phantom-groups)=
## Background notions

(sec-gcl-groups-with-a-polish-cover)=
### Groups with a Polish cover

We use the phantom scale of
Sections 2.1–2.3, Definition 2.2 of {cite}`LupiniDerivationLength2026`
and Section 2 of {cite}`LupiniNormalizer2026`, based on
Amended Theorem 6.1 of {cite}`LupiniErratum2026`.
For a zero or limit ordinal $\lambda$ and a successor ordinal $\sigma$,
respectively, the order is

$$
 \lambda<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,
 \qquad
 \sigma<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12
          <\sigma+\tfrac12+\varepsilon<\sigma+1.
$$

We denote this ordered set by $\omega_1^{\mathrm{Ph}}$. The symbol
$\varepsilon$ is formal. Left addition is
$\beta+(\alpha+i)=(\beta+\alpha)+i$ whenever the symbols exist;
this convention is not a general exact shift theorem.
For $\lambda$ zero or limit and $n<\omega$, the pointclasses attached to
the individual indices are

$$
\begin{array}{c|c}
\text{index}&\text{associated pointclass}\\\hline
\lambda&\mathbf{\Pi}^0_{1+\lambda}\\
\lambda+\tfrac12&\mathbf{\Sigma}^0_{1+\lambda+1}\\
\lambda+\tfrac12+\varepsilon&D(\mathbf{\Pi}^0_{1+\lambda+1})\\
\lambda+n,\ n\geq1&\mathbf{\Pi}^0_{1+\lambda+n+1}\\
\lambda+n+\tfrac12-\varepsilon,\ n\geq1&
 \mathbf{\Pi}^0_{1+\lambda+n+1}\cup
 \mathbf{\Sigma}^0_{1+\lambda+n+1}\\
\lambda+n+i,\ n\geq1,\ i\in\{\tfrac12,\tfrac12+\varepsilon\}&
 D(\mathbf{\Pi}^0_{1+\lambda+n+1}).
\end{array}
$$

For each index $\alpha$, let $\Gamma_\alpha$ denote the pointclass associated
with $\alpha$ in the preceding table. Thus

$$
 \Gamma_{\lambda+n+\frac12-\varepsilon}
 =\mathbf{\Pi}^0_{1+\lambda+n+1}\cup
  \mathbf{\Sigma}^0_{1+\lambda+n+1}\qquad(n\geq1).
$$

The multiplicative component has already been assigned at the preceding
integer index, so the sets newly available at
$\lambda+n+\tfrac12-\varepsilon$ are the additive ones. With this
convention the family $(\Gamma_\alpha)_\alpha$ is increasing:
$\Gamma_\alpha\subseteq\Gamma_\beta$ whenever $\alpha\leq\beta$.
The values of the Borel length are unaffected, since at a successor
$\sigma$ a set lying in $\mathbf{\Pi}^0_{1+\sigma+1}$ already lies in
$\Gamma_\sigma$. The Borel
length $\ell_{\mathbf\Delta}(E/N)$ is the least index
$\alpha$ with $N\in\Gamma_\alpha(E)$.
Here and below, a Polish subgroup $N$ means a subgroup
carrying its own Polish group topology, continuously included in $E$; it need
not be Polish in the subspace topology inherited from $E$. For the canonical
Solecki stages $E_\alpha=s_\alpha^N(E)$, with
$E_0=\overline N^{\,E}$, the phantom thresholds are

$$
\begin{aligned}
 \ell_{\mathrm{Ph}}(E/N)\leq\alpha
 &\ \Longleftrightarrow\ E_\alpha=N,\\
 \ell_{\mathrm{Ph}}(E/N)\leq\alpha+\tfrac12
 &\ \Longleftrightarrow\ N\in\mathbf\Sigma^0_2(E_\alpha),\\
 \ell_{\mathrm{Ph}}(E/N)\leq\alpha+\tfrac12+\varepsilon
 &\ \Longleftrightarrow\ N\in D(\mathbf\Pi^0_2)(E_\alpha),\\
 \ell_{\mathrm{Ph}}(E/N)\leq\sigma+\tfrac12-\varepsilon
 &\ \Longleftrightarrow\ \ell_{\mathbf\Delta}(E/N)
                    \leq\sigma+\tfrac12-\varepsilon
                    \quad(\sigma\text{ a successor}).
\end{aligned}
$$

Here $D(\mathbf\Pi^0_\eta)$ consists of differences of two
$\mathbf\Pi^0_\eta$ sets. In particular, at a successor
$\sigma$ with rank $\sigma+1$ and terminal $\mathbf{\Sigma}^0_2$ denominator,
the exact value is $\sigma+\tfrac12-\varepsilon$ precisely when
$N\in\mathbf\Sigma^0_{1+\sigma+1}(E)$, the multiplicative half of
$\Gamma_{\sigma+\frac12-\varepsilon}$ being already excluded by the rank
hypothesis; otherwise it is
$\sigma+\tfrac12$. A terminal
$D(\mathbf\Pi^0_2)\setminus\mathbf\Sigma^0_2$ denominator
gives $\sigma+\tfrac12+\varepsilon$.
The groups with a Polish cover and their canonical phantom subgroups
are defined by $\operatorname{Ph}^\alpha(E/N)=E_\alpha/N$.
The same conventions apply to homogeneous spaces and to separable
Banach covers; nonseparable Banach covers are used only before passing
to the separable first residual specified below.

We write $\pi_{\mathrm c}$ for the monotone projection
$\sigma+\tfrac12-\varepsilon\mapsto\sigma+\tfrac12$, which fixes
all other values. The auxiliary notation
$\overline{\ell}_{\mathrm{Ph}}=\pi_{\mathrm c}\circ\ell_{\mathrm{Ph}}$ and
$\overline{\ell}_{\mathbf\Delta}=\pi_{\mathrm c}\circ\ell_{\mathbf\Delta}$
is reserved for explicitly projected results. Unbarred lengths always
mean the unprojected invariants.

We shall repeatedly use the following facts; they are Definition 2.1,
Lemma 2.3, Corollary 2.4, and Lemma 2.5 of {cite}`LupiniNormalizer2026`, building on the classification of the
Borel classes of Polish subgroups in Theorem 6.1 of {cite}`LupiniJEMS2026`, in the corrected form of Amended
Theorem 6.1 of {cite}`LupiniErratum2026`.

Define the monotone transfer map (denoted $\tau$ in Corollary 2.4 of {cite}`LupiniNormalizer2026`, a letter reserved here for the
circle-valued length)

$$
\theta(p)=
\begin{cases}
\alpha+\tfrac12, & p=\alpha+\tfrac12+\varepsilon \text{ with $\alpha$ a
successor ordinal}, \\
p, & \text{otherwise}.
\end{cases}
$$ (eq-gcl-delta-transfer)

:::{prf:lemma} Corollary 2.4 of {cite}`LupiniNormalizer2026`
:label: lem-gcl-phantom-vs-delta

For every homogeneous space with a Polish
cover, $\ell _{\mathbf{\Delta }}=\theta \circ \ell _{\mathrm{Ph}}$.
Equivalently, the Borel and phantom lengths agree except that, for a
countable successor ordinal $\alpha$, phantom length $\alpha +\tfrac{1}{2}
+\varepsilon$ has Borel length $\alpha +\tfrac{1}{2}$; at zero or a limit
base no collapse occurs.
:::

:::{prf:definition} Definition 2.2 of {cite}`LupiniGroupoidLength2026`
:label: def-gcl-airomorphism

Let $E/N$ and $F/M$ be homogeneous spaces
with Polish covers. A pointed map $f:E/N\rightarrow F/M$ is
*Borel-definable* if it admits a Borel lift $\varphi :E\rightarrow F$, that
is,

$$
f(xN)=\varphi (x)M\qquad (x\in E).
$$

When $N$ and $M$ are normal, a group homomorphism that is Borel-definable in
this sense is called a *Borel-definable homomorphism*. The inverse of a
Borel-definable bijective function is again Borel-definable (
Proposition 3.11 of {cite}`BergfalkLupiniPanagiotopoulos2024b`).

A pointed map between homogeneous spaces with Polish covers is an
*airomorphism* if it lifts to a continuous homomorphism of the covering
Polish groups. It is an *iso-airomorphism* if it and its inverse are
airomorphisms.
:::

Recall the following lemma. Its phantom-length content, in items (3) and
(4), is recorded in Subsection 2.5 of {cite}`LupiniDerivationLength2026`, and the
Borel-length assertions, in items (1) and (2), rest on Amended
Theorem 3.3 of {cite}`LupiniErratum2026`, which replaces the
potential-$\mathbf{\Sigma }_{2}^{0}$ criterion of Theorem 3.3(2) of {cite}`LupiniJEMS2026`; the statement below is Lemma 2.5 of {cite}`LupiniNormalizer2026`.

:::{prf:lemma} Lemma 2.5 of {cite}`LupiniNormalizer2026`
:label: lem-gcl-airo2

Let $\varphi :E/N\rightarrow F/M$ be an injective
Borel-definable map between homogeneous spaces with Polish covers. Then:

1. $\ell _{\mathbf{\Delta }}(E/N)\leq \ell _{\mathbf{\Delta }
   }(F/M)$;
2. if $\varphi$ is bijective, then $\ell _{\mathbf{\Delta }
   }(E/N)=\ell _{\mathbf{\Delta }}(F/M)$;
3. if $E/N$ and $F/M$ are groups with a Polish cover and $\varphi$ is a
   group homomorphism then $\ell _{\mathrm{Ph}}\left( E/N\right) \leq \ell _{
   \mathrm{Ph}}\left( F/M\right)$;
4. if $E/N$ and $F/M$ are groups with a Polish cover and $\varphi$ is a
   bijective group homomorphism then $\ell _{\mathrm{Ph}}\left( E/N\right)
   =\ell _{\mathrm{Ph}}\left( F/M\right)$.
:::

Canonical iteration gives the threshold rule

$$
 \ell_{\mathrm{Ph}}(E/N)\leq1+\xi+i
 \quad\Longleftrightarrow\quad
 \ell_{\mathrm{Ph}}(\operatorname{Ph}^1(E/N))\leq\xi+i,
 \qquad i\in\{0,\tfrac12,\tfrac12+\varepsilon\},
$$

provided $\ell_{\mathrm{Ph}}(E/N)\geq1$. Hence the projected lengths
satisfy the exact identity

$$
 \overline{\ell}_{\mathrm{Ph}}(E/N)
 =1+\overline{\ell}_{\mathrm{Ph}}(\operatorname{Ph}^1(E/N))
 \qquad\bigl(\ell_{\mathrm{Ph}}(E/N)\geq1\bigr).
$$ (eq-gcl-phantom-shift)

No unrestricted exact identity is asserted at a lower fractional
value of the scale; its definition involves the Borel class of the denominator
in the original covering Polish group. {prf:ref}`lem-gcl-uniform-shift` proves the
additional shift statement needed for cocycle covers.

(sec-gcl-topological-groupoids)=
### Topological groupoids

A *groupoid* is a small category in which every arrow is invertible. We
write $G^{(0)}$ for its space of units, $s,r:G\rightarrow G^{(0)}$ for the
source and range maps, and $G^{(2)}$ for the space of composable pairs. A
*topological groupoid* is a groupoid for which the arrow and unit
spaces are topological spaces and all the structure maps are continuous. Source and range are not assumed open in this definition. They are open
simultaneously, since inversion is a homeomorphism. It
is *étale* when $s$, or equivalently $r$, is a local homeomorphism;
in that case both maps are open.
See Chapter I, Sections 1 and 2 of {cite}`Renault1980`, Section 2.2 of {cite}`Paterson1999` and Chapter 8 of {cite}`Sims2020` for the general theory.

Groups, spaces, group actions, equivalence relations, and pseudogroups all
give basic examples. A group is a groupoid with one unit; a space is the
groupoid having only identity arrows; an action of a discrete group $H$
on a space $X$ gives the transformation groupoid $X\rtimes H$; and an
equivalence relation $R\subseteq X\times X$ becomes a principal groupoid
with unit space $X$. Thus a groupoid records symmetries that are defined
only between specified points, while retaining both the orbit space and the
isotropy at each point.

For a left action we use the convention that $(x,g)\in X\rtimes H$ is an
arrow from $x$ to $gx$, and

$$
(gx,h)(x,g)=(x,hg).
$$

For $n\geq 1$, let

$$
G^{(n)}:=\left\{(\gamma _1,\ldots,\gamma _n):s(\gamma _i)=r(\gamma _{i+1})
\text{ for }1\leq i<n\right\},
$$

and put $G^{(0)}$ in degree zero. The face and degeneracy maps obtained by
omitting arrows, multiplying adjacent arrows, and inserting units make $G_\bullet:=G^{(\bullet)}$ a simplicial set, the *nerve*
of $G$. With the degreewise topologies inherited from the products $G^n$,
all of its structure maps are continuous. The bar complex of a group is the special case in which $G^{(0)}$ is
a point. More generally, the nerve of an arbitrary category is defined in
the same fashion.

For a topological groupoid $G$, write

$$
\operatorname{Iso}(G)=\{\gamma\in G:s(\gamma)=r(\gamma)\},\qquad
G^{x}=r^{-1}(x),\qquad G_{x}=s^{-1}(x)\qquad (x\in G^{(0)}).
$$

The groupoid is *effective* if the interior of $\operatorname{Iso}(G)$ is $G^{(0)}$, *principal* if $\operatorname{Iso}(G)=G^{(0)}$, and
*topologically principal* if units with trivial isotropy are dense. It is
*minimal* if every orbit is dense, *proper* if $(r,s):G\to
G^{(0)}\times G^{(0)}$ is proper, and *ample* if it has a basis of
compact open bisections. For a locally compact Polish groupoid $G$, we give $\operatorname{Aut}(G)$ the Polish topology of compact-open convergence for
automorphisms and their inverses.

(sec-gcl-cohomology)=
## Cohomology

Throughout this section, write

$$
\mathbb{T}:=\{z\in\mathbb{C}:|z|=1\},\qquad \exp_i:\mathbb{R}\longrightarrow
\mathbb{T},\qquad \exp_i(t)=e^{it}.
$$

(sec-gcl-cohomological)=
### Continuous cohomology

Let $G$ be a topological groupoid and let $M$
be a topological abelian group, regarded for now as a trivial $G$-module,
and use additive notation. The continuous $n$-cochains are

$$
C_{\mathrm{cts}}^{n}(G,M):=C(G^{(n)},M).
$$

We henceforth abbreviate $C^n(G,M)=C^n(G;M):=C_{\mathrm{cts}}^n(G,M)$. For $b\in C_{\mathrm{cts}}^{0}(G,M)$ set

$$
(d^{0}b)(\gamma )=b(r(\gamma ))-b(s(\gamma )),
$$ (eq-gcl-groupoid-degree-zero-coboundary)

and, for $n\geq 1$ and $b\in C_{\mathrm{cts}}^{n}(G,M)$, set

$$
\begin{aligned}
(d^{n}b)(\gamma _{1},\ldots ,\gamma _{n+1})={}& b(\gamma _{2},\ldots ,\gamma
_{n+1})   \\
& +\sum_{i=1}^{n}(-1)^{i}b(\gamma _{1},\ldots ,\gamma _{i}\gamma
_{i+1},\ldots ,\gamma _{n+1})   \\
& +(-1)^{n+1}b(\gamma _{1},\ldots ,\gamma _{n}).
\end{aligned}
$$ (eq-gcl-continuous-groupoid-differential)

The simplicial identities give $d^{n+1}d^{n}=0$. We write

$$
Z^{n}(G;M):=\ker (d^{n}) ,\qquad B^{0}(G;M):=0,\qquad B^{n}(G;M):=\operatorname{im}
(d^{n-1}) \quad (n\geq 1),
$$

and

$$
H^{n}(G;M):=\frac{Z^{n}(G;M)}{B^{n}(G;M)}.
$$

For a nontrivial coefficient bundle, the first term of
{eq}`eq-gcl-continuous-groupoid-differential` is modified by the action; the
sheaf-theoretic versions discussed below allow such coefficients
systematically.

In degree zero, $H^{0}(G;M)$ consists of the continuous functions on $G^{(0)}$ that are constant along orbits; this space will also be denoted $C(G^{(0)},M)^G=\{b:b\circ r=b\circ s\}$. In degree one, the cocycle identity
is

$$
c(\gamma \delta )=c(\gamma )+c(\delta ),
$$

and the coboundaries are the functions $\partial b=b\circ r-b\circ s$ from
{eq}`eq-gcl-groupoid-degree-zero-coboundary`. For $M=\mathbb{T}$ we use
multiplicative notation, so that

$$
\sigma (\gamma \delta )=\sigma (\gamma )\sigma (\delta ),\qquad (\partial
^{\times }u)(\gamma )=u(r(\gamma ))\overline{u(s(\gamma ))}.
$$

The kernels of $\partial$ and $\partial ^{\times }$ are the groups of
invariant functions, for which we also write

$$
I_{\mathbb{R}}=H^{0}(G;\mathbb{R})=C(G^{(0)},\mathbb{R})^{G},\qquad I_{
\mathbb{T}}=H^{0}(G;\mathbb{T})=C(G^{(0)},\mathbb{T})^{G}.
$$

The present paper uses precisely this continuous-bar cohomology in degree
one. It should be distinguished from the derived or Čech cohomology of
equivariant sheaves: the latter is a richer construction designed to handle
coefficient sheaves and Morita invariance.

(sec-gcl-cohomological-length)=
### Cohomological length

Suppose that $G$ is a locally compact Polish groupoid and $M$ is a Polish
abelian group. Every $G^{(n)}$ is locally compact Polish, and $C_{\mathrm{cts
}}^{n}(G,M)$, with the topology of uniform convergence on compact sets, is a
Polish group. The differential is continuous, hence $Z^{n}(G;M)$ is closed
and Polish. Its subgroup $B^{n}(G;M)$ need not be closed. Nevertheless it
has a canonical Polish topology, which is the quotient topology induced by
the surjective homomorphism $C_{\mathrm{cts}}^{n-1}(G,M) \rightarrow
B^{n}(G;M)$. With this topology the inclusion $B^{n}(G;M)\rightarrow
Z^{n}(G;M)$ is continuous. Consequently

$$
H^{n}(G;M)=Z^{n}(G;M)/B^{n}(G;M)
$$ (eq-gcl-cohomology-polish-cover)

is canonically a group with a Polish cover in the sense of [](#sec-gcl-phantom-groups). More generally, the same argument applies to any
cochain complex of Polish groups with continuous homomorphisms as coboundary
maps. The phantom length of {eq}`eq-gcl-cohomology-polish-cover` is the cohomological
length $\ell^n(G;M)$ of {prf:ref}`def-la-cohomological-length`.

#### Related cohomology and homology theories.

The continuous-cochain theory used here sits alongside sheaf-cohomological
and homological theories. Tu gave a common sheaf- and
Čech-cohomological framework on
the nerve $G_\bullet$, endowed degreewise with its topology, encompassing
Haefliger's cohomology for étale groupoids and Moore's cohomology for locally compact groups (Propositions 6.2 and 7.1 of {cite}`Tu2006`). More precisely, if
$\mathcal{T}$ denotes the simplicial sheaf associated with the trivial
$G$-module $G^{(0)}\times\mathbb{T}$, Tu identifies
$\check{\mathrm{H}}^2(G_\bullet;\mathcal{T})$ with
$\operatorname{Ext}(G,G^{(0)}\times\mathbb{T})$, where the latter is his
Morita-stabilised extension group (Proposition 5.6 of {cite}`Tu2006`).
When $G$ is locally compact Hausdorff and has a Haar system, this group is
also identified with the Brauer group of $G$
(Corollary 5.9 of {cite}`Tu2006`).
This degree-two extension cohomology should be distinguished from the
ordinary degree-one groups used below, which depend only on the base
groupoid. On the homological side, Crainic and Moerdijk constructed a
Morita-invariant sheaf homology theory for étale groupoids and
established its relation by duality to Haefliger cohomology (Section 3, Corollary 4.6 and Section 5 of {cite}`CrainicMoerdijk2000`). Matui developed the constant-coefficient
homology theory of étale groupoids and studied it, for second-countable
ones with compact totally disconnected unit space, in Cantor-dynamical examples (Definition 3.1 and Subsection 4.2 of {cite}`Matui2012`). These homology groups are related to,
but should not be identified with, the continuous cohomology groups used
here.

(sec-gcl-real-closed-range)=
### Real coefficients and closed-range criteria

Let us consider the cohomology $H^{n}(G;\mathbb{R})$ for some locally
compact Polish groupoid $G$ with compact unit space $G^{(0)}$. Then the
space $C_{\mathrm{cts}}^{0}(G,\mathbb{R}) =C(G^{(0)},\mathbb{R})$ of
cochains contains all (necessarily bounded) continuous functions $G^{(0)}\rightarrow \mathbb{R}$.

For real coefficients there is also a bounded continuous complex. The space $C_{\mathrm{b}}^{n}(G,\mathbb{R})$ of bounded continuous cochains is Banach
for the supremum norm, $Z_{\mathrm{b}}^{n}(G;\mathbb{R})$ is a closed Banach
subspace, and the coboundaries carry the quotient Banach topology of their
domain. This makes

$$
H_{\mathrm{b}}^{n}(G;\mathbb{R})=\frac{Z_{\mathrm{b}}^{n}(G;\mathbb{R})}{B_{
\mathrm{b}}^{n}(G;\mathbb{R})}
$$

a space with a Banach cover. When $G^{(0)}$ is compact, every continuous
real-valued $1$-coboundary is bounded, and hence $B_{\mathrm{b}}^{1}(G;
\mathbb{R})=B^{1}(G;\mathbb{R})$, algebraically and with their intrinsic
Banach topologies. In general we write $\operatorname{Ph}^{\alpha }Z^{n}(G;M)$ for
the Solecki subgroup $s_{\alpha }^{B^{n}(G;M)}\bigl(Z^{n}(G;M)\bigr)$, a
Solecki subspace when $M=\mathbb{R}$, so that $\operatorname{Ph}^{\alpha }H^{n}(G;M)=
\operatorname{Ph}^{\alpha }Z^{n}(G;M)/B^{n}(G;M)$, and similarly in the bounded
complex. Furthermore, by definition, $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})$ is the norm closure of $B^{1}(G;\mathbb{R})$ in $Z_{\mathrm{b}}
^{1}(G;\mathbb{R})$, and we set

$$
\operatorname{Ph}^{0}H_{\mathrm{b}}^{1}(G;\mathbb{R}) :=\frac{\operatorname{Ph}^{0}Z_{
\mathrm{b}}^{1}(G;\mathbb{R}) }{B_{\mathrm{b}}^{1}(G;\mathbb{R})}.
$$

Notice that, since $C(G^{(0)},\mathbb{R})$ is separable, the same holds for
$\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$. Thus, $\operatorname{Ph}^{0}H_{
\mathrm{b}}^{1}(G;\mathbb{R})$ is a space with a separable Banach cover, which
{prf:ref}`def-la-bounded-cohomological-length` uses to define the bounded-real cohomological length.

The normalisation in {prf:ref}`def-la-bounded-cohomological-length`
is shifted by one with respect to the recipe of {prf:ref}`def-la-cohomological-length`: the bounded-real length is *not* the
phantom length of $H_{\mathrm{b}}^{1}(G;\mathbb{R})$, and it takes values in
$\{0\}\cup \{p\in \omega _{1}^{\mathrm{Ph}}:p\geq 1\}$. By the
order-isomorphism observation in the proof of {prf:ref}`lem-gcl-uniform-shift`,
the value $\tfrac32-\varepsilon$ is never attained.
The shift is what places it on the same
scale as $\ell ^{1}(G;\mathbb{R})$; see {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`
and {prf:ref}`cor-gcl-bounded`. One can relate the bounded-real
cohomological length to the unbounded-real cohomological length as follows:

:::{prf:proposition} First uniform Solecki subgroups, Proposition 3.3 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-first-uniform-solecki-subgroups

Let $G$ be a
locally compact Polish groupoid with
compact unit space $G^{(0)}$. Then

$$
s_{1}^{B^{1}(G;\mathbb{R})}\bigl(Z^{1}(G;\mathbb{R})\bigr) =\operatorname{Ph}^{0}Z_{
\mathrm{b}}^{1}(G;\mathbb{R}) \subseteq Z_{\mathrm{b}}^{1}(G;\mathbb{R}).
$$ (eq-gcl-bounded-first-solecki-subgroup)

On the circle side,

$$
\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})=
\overline{B^{1}(G;\mathbb{T})}^{\,\Vert\cdot\Vert _\infty}.
$$ (eq-gcl-circle-first-uniform-subgroup)

The canonical Polish topologies on both first Solecki subgroups are their
uniform topologies. Consequently,

$$
\operatorname{Ph}^{1}H^{1}(G;\mathbb{R})=\operatorname{Ph}^{0}H_{\mathrm{b}}^{1}(G;\mathbb{R}
).
$$ (eq-gcl-bounded-first-phantom-comparison)
:::

:::{prf:proof}
We first prove a bounded approximation claim. Let $c\in Z_{\mathrm{b}}^{1}(G;
\mathbb{R})$, put $R=\Vert c\Vert _{\infty }$, and, for $x\in G^{(0)}$,
define

$$
p(x)=\sup_{\gamma \in r^{-1}(x)}c(\gamma ),\qquad q(x)=\inf_{\gamma \in
r^{-1}(x)}c(\gamma ),\qquad h(x)=\frac{p(x)+q(x)}{2}.
$$

Every range fibre contains its unit, on which $c$ vanishes. Therefore

$$
0\leq p\leq R,\qquad -R\leq q\leq 0,\qquad \Vert h\Vert _{\infty }\leq R/2.
$$

For $\eta \in G$, left multiplication by $\eta$ is a bijection from $r^{-1}(s(\eta ))$ onto $r^{-1}(r(\eta ))$. The cocycle identity gives

$$
p(r(\eta ))=c(\eta )+p(s(\eta )),\qquad q(r(\eta ))=c(\eta )+q(s(\eta )),
$$

and hence

$$
c(\eta )=h(r(\eta ))-h(s(\eta )).
$$ (eq-gcl-universally-measurable-primitive)

The function $h$ need not be continuous, but it is universally measurable.
Indeed, for $a\in \mathbb{R}$,

$$
\{x:p(x)>a\}=r\bigl(\{\gamma :c(\gamma )>a\}\bigr),\qquad \{x:q(x)<a\}=r
\bigl(\{\gamma :c(\gamma )<a\}\bigr),
$$

and these sets are analytic; the corresponding remaining level sets are
universally measurable as well. Thus $p$ is upper semianalytic, $q$ is lower
semianalytic, and $p$, $q$, and $h$ are universally measurable.

Let $\Psi$ be a continuous real linear functional on $Z^{1}(G;\mathbb{R})$
. By Hahn–Banach it extends to the continuous cochains on $G$ with the
compact-open topology. The standard description of the dual of this
compact-open function space represents the extension by a compactly
supported finite signed Radon measure $\mu$ on $G$. Set

$$
\nu =r_{\ast }\mu -s_{\ast }\mu .
$$

Using {eq}`eq-gcl-universally-measurable-primitive`, with all measures
completed, we obtain

$$
\begin{aligned}
|\Psi (c)|& =\left\vert \int_{G^{(0)}}h\,d\nu \right\vert \leq \frac{R}{2}
\Vert \nu \Vert \\
& =\sup_{\Vert f\Vert _{\infty }\leq R/2}\left\vert \int_{G^{(0)}}f\,d\nu
\right\vert =\sup_{\Vert f\Vert _{\infty }\leq R/2}|\Psi (\partial f)|.
\end{aligned}
$$

Since

$$
\partial \bigl(\{f\in C(G^{(0)},\mathbb{R}):\Vert f\Vert _{\infty }\leq R/2\}
\bigr)
$$

is convex and balanced, the Hahn–Banach separation theorem now yields

$$
c\in \overline{\partial \bigl(\{f\in C(G^{(0)},\mathbb{R}):\Vert f\Vert
_{\infty }\leq R/2\}\bigr)}^{\,Z^{1}(G;\mathbb{R})},
$$ (eq-gcl-bounded-cocycle-compact-open-approximation)

where the closure is for the compact-open topology.

For $\delta >0$ put

$$
V_{\delta }:=\partial \bigl(\{f\in C(G^{(0)},\mathbb{R}):\Vert f\Vert
_{\infty }<\delta \}\bigr).
$$

These sets form a neighbourhood basis at zero for the intrinsic topology of $B^{1}(G;\mathbb{R})$. The first-Solecki formula gives

$$
s_{1}^{B^{1}(G;\mathbb{R})}\bigl(Z^{1}(G;\mathbb{R})\bigr)=\bigcap _{\delta
>0}(B^{1}(G;\mathbb{R})+\overline{V_{\delta }}^{\,Z^{1}(G;\mathbb{R})}) .
$$ (eq-gcl-first-solecki-bounded-cocycles)

Since $\Vert \partial f\Vert _{\infty }\leq 2\Vert f\Vert _{\infty }$ and
every supremum-norm closed ball is compact-open closed, we have

$$
\overline{V_{\delta }}^{\,Z^{1}(G;\mathbb{R})}\subseteq \{z\in Z_{\mathrm{b}
}^{1}(G;\mathbb{R}):\Vert z\Vert _{\infty }\leq 2\delta \}.
$$

It follows from {eq}`eq-gcl-first-solecki-bounded-cocycles` that every element
$c$ of $s_{1}^{B^{1}(G;\mathbb{R})}\bigl(Z^{1}(G;\mathbb{R})\bigr)$
satisfies

$$
\operatorname{dist}_{\infty }\bigl(c,B^{1}(G;\mathbb{R})\bigr)\leq 2\delta
$$

for every $\delta >0$, and is therefore a uniform limit of elements of $B^{1}(G;\mathbb{R})$; that is, it belongs to $\operatorname{Ph}^{0}Z_{\mathrm{b}
}^{1}(G;\mathbb{R})$.

Conversely, suppose that $c\in \operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$. Given $\delta >0$, choose $b\in B^{1}(G;\mathbb{R})$ such that $R:=\Vert
c-b\Vert _{\infty }<2\delta$. Applying
{eq}`eq-gcl-bounded-cocycle-compact-open-approximation` to the bounded cocycle
$c-b$ gives

$$
c-b\in \overline{\partial \bigl(\{f:\Vert f\Vert _{\infty }\leq R/2\}\bigr)}
^{\,Z^{1}(G;\mathbb{R})}\subseteq \overline{V_{\delta }}^{\,Z^{1}(G;\mathbb{R
})}.
$$

Thus $c\in B^{1}(G;\mathbb{R})+\overline{V_{\delta }}^{\,Z^{1}(G;\mathbb{R}
)}$ for every $\delta >0$, and {eq}`eq-gcl-first-solecki-bounded-cocycles`
proves {eq}`eq-gcl-bounded-first-solecki-subgroup`.

Finally, $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ is a separable
Banach space: it is closed in $Z_{\mathrm{b}}^{1}(G;\mathbb{R})$, and $B^{1}(G;\mathbb{R})$ is the continuous image of the separable Banach space $C(G^{(0)},\mathbb{R})$. Its inclusion into $Z^{1}(G;\mathbb{R})$ is
continuous and injective. By the Lusin–Souslin theorem, its norm-Borel
structure is the one inherited from $Z^1(G;\mathbb{R})$. Uniqueness of a
compatible Polish group topology therefore identifies its supremum-norm
topology with the canonical topology on the first Solecki subspace.
Quotienting {eq}`eq-gcl-bounded-first-solecki-subgroup` by $B^{1}(G;\mathbb{R}
)$ gives {eq}`eq-gcl-bounded-first-phantom-comparison`.

For the circle assertion, put

$$
\mathcal{U}_{\delta}=
\{u\in C(G^{(0)},\mathbb{T}):\Vert u-1\Vert _\infty<\delta\}.
$$

Since uniform closed balls are compact-open closed, the first-Solecki formula and
$\Vert\partial ^{\times}u-1\Vert _\infty\leq
2\Vert u-1\Vert _\infty$ show that
$\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})$ is contained in the uniform closure of
$B^{1}(G;\mathbb{T})$. Conversely, let $\sigma$ belong to that closure and
fix $\delta>0$. Choose $b\in B^{1}(G;\mathbb{T})$ so that
$\sigma _0=\sigma b^{-1}$ has a principal argument
$c=\operatorname{Arg}(\sigma _0)$ satisfying

$$
3\Vert c\Vert _\infty<2\pi,
\qquad \Vert c\Vert _\infty<2\delta.
$$

The first inequality and the multiplicative cocycle identity imply that
$c\in Z_{\mathrm b}^{1}(G;\mathbb R)$. The bounded approximation claim above
then gives

$$
c\in\overline{\partial\{f:\Vert f\Vert _\infty\leq
\Vert c\Vert _\infty/2\}}^{\,Z^{1}(G;\mathbb R)},
$$

so, after exponentiating, $\sigma _0$ belongs to the compact-open closure of
$\partial ^\times\mathcal U_\delta$. The first-Solecki formula now gives
$\sigma\in\operatorname{Ph}^{1}Z^{1}(G;\mathbb T)$, proving
{eq}`eq-gcl-circle-first-uniform-subgroup`. Finally, the uniform closure of
$B^{1}(G;\mathbb T)$ is a separable complete group whose inclusion into the
compact-open cocycle group is continuous. The same Lusin–Souslin and
uniqueness argument used above identifies its uniform topology with the
canonical topology. For a principal AF groupoid with compact countable unit
space, the same two identities are Lemma 5.1 of {cite}`LupiniScattered2026`, where
the bounded transfers are obtained on each compact open elementary subgroupoid
from a continuous selector of its finite orbits.
:::

:::{prf:remark} The compact-open and uniform topologies
:label: rem-gcl-the-compact-open-and-uniform-topologies

The norm-closure calculation used in the proof of {prf:ref}`prop-gcl-first-uniform-solecki-subgroups` is taken inside $Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ for
the norm

$$
\|c\|_\infty=\sup_{\gamma\in G}|c(\gamma)|;
$$

it is not the compact-open closure in $Z^1(G;\mathbb{R})$. This distinction
is essential even for a transformation groupoid $X\rtimes_T\mathbb{Z}$. If a
cocycle is represented by its generator $g\in C(X,\mathbb{R})$, the
compact-open topology is the uniform topology of $g$, whereas the bounded
cocycle norm is

$$
\sup_{n\in\mathbb{Z},\,x\in X}|S_ng(x)|,
$$

where $S_ng$ denotes the two-sided Birkhoff sum. Thus the proposition does
not identify the first Solecki subspace with the compact-open closure of the
coboundaries.
:::

:::{prf:proposition} LogicArtificialis, Proposition 3.3 of {cite}`LupiniGroupoidLength2026`
:label: prop-la-gcl-first-solecki

Let $G$ be a locally compact Polish groupoid with compact unit space. The first
Solecki subgroup of $B^1(G;\mathbb{R})$ in $Z^1(G;\mathbb{R})$ is the norm closure
$\operatorname{Ph}^0Z^1_{\mathrm b}(G;\mathbb{R})$ of $B^1(G;\mathbb{R})$ in the
bounded cocycles, and the first Solecki subgroup of $B^1(G;\mathbb{T})$ in
$Z^1(G;\mathbb{T})$ is the closure of $B^1(G;\mathbb{T})$ for the uniform metric;
in both cases the canonical Polish topology is the uniform one. Consequently
$\operatorname{Ph}^1H^1(G;\mathbb{R})=\operatorname{Ph}^0H^1_{\mathrm b}(G;\mathbb{R})$
(Proposition 3.3 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`.
:::

*Proof summary.* A bounded cocycle $c$ has the potential $h=(p+q)/2$, where
$p$ and $q$ are the supremum and the infimum of $c$ on the range fibres: $h$ is
universally measurable, $\|h\|_\infty\leq\|c\|_\infty/2$ and $c=h\circ r-h\circ s$.
Integrating $h$ against the measures that represent continuous functionals,
the Hahn–Banach theorem places $c$ in the compact-open closure of the
coboundaries of continuous functions of norm at most $\|c\|_\infty/2$. Solecki's
formula for the first Solecki subgroup then identifies it with the norm closure
of the coboundaries, and the Lusin–Souslin theorem and the uniqueness of Polish
group topologies identify the canonical topology with the uniform one. The circle
case reduces to the real one through the principal argument of cocycles close
to $1$.

#### Projected comparison as an intermediate step.

Until the end of this section, a bar on a length means that the
projection $\pi_{\mathrm c}$ has been applied. In particular,
$\overline{\ell}^1=\pi_{\mathrm c}\circ\ell^1$ and
$\overline{\ell}_{\mathrm b}^1=\pi_{\mathrm c}\circ\ell_{\mathrm b}^1$.

As a consequence of {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`, one has the
following comparison with unbounded-real cohomology.

:::{prf:corollary} Corollary 3.5 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-bounded

Let $G$ be a locally compact Polish groupoid with
compact unit space $G^{(0)}$. Then

$$
\overline{\ell} _{\mathrm{b}}^{1}(G;\mathbb{R})>1\quad \Longleftrightarrow \quad \overline{\ell}
^{1}(G;\mathbb{R})>1,
$$

and these conditions imply

$$
\overline{\ell} ^{1}(G;\mathbb{R})=\overline{\ell} _{\mathrm{b}}^{1}(G;\mathbb{R}).
$$
:::

:::{prf:proof}
Put $E=Z^{1}(G;\mathbb{R})$, $N=B^{1}(G;\mathbb{R})$, and
$Y=s_{1}^{N}(E)$. Since the unit space is compact, every real coboundary is
bounded, and {prf:ref}`prop-gcl-first-uniform-solecki-subgroups` identifies, as groups
with a Polish cover,

$$
 \operatorname{Ph}^{1}(E/N)=Y/N
 =\operatorname{Ph}^{0}H_{\mathrm b}^{1}(G;\mathbb{R}).
$$

The subgroup $N$ is dense in $Y$, so
$\ell_{\mathrm{Ph}}(Y/N)=0$ if and only if $Y=N$. By the definition of the
bounded-real length, this is equivalent to
$\overline{\ell}_{\mathrm b}^{1}(G;\mathbb{R})\leq1$; by the defining threshold for
the first Solecki subgroup, it is also equivalent to
$\overline{\ell}^{1}(G;\mathbb{R})\leq1$. (The projection $\pi_{\mathrm c}$ fixes
all values at most $1$.) This proves the displayed equivalence.

If the two lengths are greater than $1$, then $Y\neq N$ and the first-stage
shift identity {eq}`eq-gcl-phantom-shift`, together with the preceding
identification, gives

$$
\begin{aligned}
 \overline{\ell}^{1}(G;\mathbb{R})
 &=1+\overline{\ell}_{\mathrm{Ph}}(Y/N)\\
 &=\overline{\ell}_{\mathrm b}^{1}(G;\mathbb{R}),
\end{aligned}
$$

as required.
:::

At length zero, the unbounded-real and circle-valued problems are
equivalent. This is the additional input that determines the unbounded-real
coordinate in the zero-circle case; the corresponding statement at length $\tfrac{1}{2}$ is {prf:ref}`prop-gcl-value-zero-half-equivalence` below.

:::{prf:theorem} Theorem 3.6 of {cite}`LupiniGroupoidLength2026`
:label: thm-gcl-compact-open-real-closed-range

Let $G$ be a locally compact

Polish groupoid with compact unit space $X=G^{(0)}$. The following are
equivalent.

1. $\overline{\ell} ^{1}(G;\mathbb{R})=0$;
2. there are a compact subset $K\subseteq G$ and a constant $C>0$ such
   that

   $$
   \inf_{a\in I_{\mathbb{R}}}\Vert f-a\Vert _{\infty }\leq C\sup_{\gamma \in
   K}|f(r(\gamma ))-f(s(\gamma ))|\qquad (f\in C(X,\mathbb{R}));
   $$ (eq-gcl-compact-open-c0-poincare)
3. $\overline{\ell} ^{1}(G;\mathbb{T})=0$.
:::

:::{prf:proof}
By the zero-stage definition of the cohomological length, condition (1) says
that $B^{1}(G;\mathbb{R})$ is closed in $Z^{1}(G;\mathbb{R})$, equivalently
that $H^{1}(G;\mathbb{R})$ is Hausdorff, and condition (3) says that $B^{1}(G;\mathbb{T})$ is closed in $Z^{1}(G;\mathbb{T})$; in both cases the
topology is the compact-open one. We prove (1)$\Rightarrow$(2)$\Rightarrow$
(1) and (2)$\Rightarrow$(3)$\Rightarrow$(2).

(1)$\Rightarrow$(2) Recall that

$$
\partial :C(X,\mathbb{R})\longrightarrow Z^{1}(G;\mathbb{R}),\qquad \partial
f=f\circ r-f\circ s.
$$

Its kernel is $I_{\mathbb{R}}$, and by (1) its range is compact-open closed.
The induced map

$$
\overline{\partial }:C(X,\mathbb{R})/I_{\mathbb{R}}\longrightarrow B^{1}(G;
\mathbb{R})
$$

is a continuous linear bijection from a Banach space onto a Fréchet
space. The open mapping theorem makes its inverse continuous. A basic
zero-neighbourhood in the compact-open topology is determined by finitely
many compact subsets of $G$; replacing them by their union and rescaling
gives a compact $K$ and a constant $C$ satisfying
{eq}`eq-gcl-compact-open-c0-poincare`.

(2)$\Rightarrow$(1) Suppose that {eq}`eq-gcl-compact-open-c0-poincare` holds
and that $\partial f_{n}$ converges compact-open to a cocycle $c$. Applying
the estimate to $f_{n}-f_{m}$ shows that

$$
[f_{n}]\in C(X,\mathbb{R})/I_{\mathbb{R}}
$$

is Cauchy for the quotient norm. It converges to some class $[f]$. Choose $a_{n}\in I_{\mathbb{R}}$ so that

$$
\Vert f_{n}-a_{n}-f\Vert _{\infty }\longrightarrow 0.
$$

Then $\partial f_{n}$ converges uniformly to $\partial f$, and therefore $c=\partial f$. Thus $B^{1}(G;\mathbb{R})$ is compact-open closed, that is, $\overline{\ell} ^{1}(G;\mathbb{R})=0$.

(2)$\Rightarrow$(3) Recall that $\partial ^{\times }u=(u\circ r)\overline{
(u\circ s)}$. Enlarging $C$ by a factor of two if necessary, we may use
{eq}`eq-gcl-compact-open-c0-poincare` with actual choices of approximating
invariant functions. Suppose that $\partial ^{\times }u_{n}$ converges
compact-open to $\sigma \in Z^{1}(G;\mathbb{T})$. Passing to a subsequence
and relabeling, arrange that

$$
\delta _{n}:=\sup_{\gamma \in K}|\partial ^{\times }(u_{n+1}\overline{u_{n}}
)(\gamma )-1|
$$

is summable and $2\sqrt{2}C\delta _{n}<1$ for every $n$. Put $v_{n}=u_{n+1}
\overline{u_{n}}$. For $x_{n}=\operatorname{Re}(v_{n})$ and $y_{n}=\operatorname{Im}(v_{n})$
one has

$$
|x_{n}(r(\gamma ))-x_{n}(s(\gamma ))|,\ |y_{n}(r(\gamma ))-y_{n}(s(\gamma
))|\leq |\partial ^{\times }v_{n}(\gamma )-1|.
$$

By {eq}`eq-gcl-compact-open-c0-poincare`, choose $a_{n},b_{n}\in I_{\mathbb{R}
}$ such that

$$
\Vert v_{n}-(a_{n}+ib_{n})\Vert _{\infty }\leq \sqrt{2}C\delta _{n}.
$$

The function $z_{n}=a_{n}+ib_{n}$ is $G$-invariant and satisfies $|z_{n}|\geq \tfrac{1}{2}$. Hence

$$
h_{n}=\frac{z_{n}}{|z_{n}|}\in I_{\mathbb{T}},\qquad \Vert v_{n}-h_{n}\Vert
_{\infty }\leq 2\sqrt{2}C\delta _{n}.
$$

Define invariant functions $k_{1}=1$ and $k_{n+1}=k_{n}\overline{h_{n}}$.
The representatives $\widetilde{u}_{n}=u_{n}k_{n}$ have the same circle
coboundaries as $u_{n}$, and

$$
\Vert \widetilde{u}_{n+1}-\widetilde{u}_{n}\Vert _{\infty }=\Vert v_{n}
\overline{h_{n}}-1\Vert _{\infty }\leq 2\sqrt{2}C\delta _{n}.
$$

They therefore converge uniformly to some $u\in C(X,\mathbb{T})$. It follows
that $\partial ^{\times }\widetilde{u}_{n}$ converges uniformly to $\partial
^{\times }u$, while by construction it converges compact-open to $\sigma$.
Thus $\sigma =\partial ^{\times }u$. Hence $B^{1}(G;\mathbb{T})$ is
compact-open closed, that is, $\overline{\ell} ^{1}(G;\mathbb{T})=0$.

(3)$\Rightarrow$(2) By (3) the group $B^{1}(G;\mathbb{T})$ is compact-open
closed, hence Polish, so the continuous bijective homomorphism

$$
C(X,\mathbb{T})/I_{\mathbb{T}}\longrightarrow B^{1}(G;\mathbb{T}),\qquad
[u]\longmapsto \partial ^{\times }u,
$$

is a homeomorphism. Suppose, towards a contradiction, that (2) fails. Choose
an increasing compact exhaustion $(K_{n})$ of $G$. Failure of
{eq}`eq-gcl-compact-open-c0-poincare`, followed by rescaling and addition of
an invariant function, gives $f_{n}\in C(X,\mathbb{R})$ such that

$$
\inf_{a\in I_{\mathbb{R}}}\Vert f_{n}-a\Vert _{\infty }=1,\qquad \Vert
f_{n}\Vert _{\infty }\leq 2,\qquad \sup_{\gamma \in K_{n}}|\partial
f_{n}(\gamma )|<\frac{1}{n}.
$$ (eq-gcl-circle-closed-implies-real-test-functions)

Set $t=\pi /8$ and $u_{n}=\exp _{i}(tf_{n})$. Then $\partial ^{\times
}u_{n}\rightarrow 1$ compact-open. By continuity of the inverse of the
preceding quotient map, there are $h_{n}\in I_{\mathbb{T}}$ such that

$$
\Vert u_{n}\overline{h_{n}}-1\Vert _{\infty }\longrightarrow 0.
$$ (eq-gcl-circle-invariant-approximation)

The values of $u_{n}$ lie in the arc $\{e^{i\theta }:|\theta |\leq \pi /4\}$
. For all sufficiently large $n$, {eq}`eq-gcl-circle-invariant-approximation`
therefore places the range of $h_{n}$ in the domain of the principal
argument. The function

$$
g_{n}=\operatorname{Arg}(h_{n})\in C(X,\mathbb{R})
$$

is $G$-invariant, and uniform continuity of the argument on a fixed
neighbourhood of that arc gives

$$
\Vert tf_{n}-g_{n}\Vert _{\infty }\longrightarrow 0.
$$

This contradicts the first equality in
{eq}`eq-gcl-circle-closed-implies-real-test-functions`, which says that the
distance from $tf_{n}$ to $I_{\mathbb{R}}$ is the positive constant $t$.
Thus (3)$\Rightarrow$(2).
:::

:::{prf:theorem} LogicArtificialis, Theorem 3.6 of {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-closed-range

Let $G$ be a locally compact Polish groupoid with compact unit space $X$, and let
$I_{\mathbb{R}}$ be the continuous real functions on $X$ that are constant on
orbits. The following are equivalent
(Theorem 3.6 of {cite}`LupiniGroupoidLength2026`):

1. $\ell^1(G;\mathbb{R})=0$, that is, $B^1(G;\mathbb{R})$ is closed in
   $Z^1(G;\mathbb{R})$;
2. there are a compact set $K\subseteq G$ and a constant $C>0$ such that
   $\inf_{a\in I_{\mathbb{R}}}\|f-a\|_\infty\leq
   C\sup_{\gamma\in K}|f(r(\gamma))-f(s(\gamma))|$ for every $f\in C(X,\mathbb{R})$;
3. $\ell^1(G;\mathbb{T})=0$, that is, $B^1(G;\mathbb{T})$ is closed in
   $Z^1(G;\mathbb{T})$.
:::

:::{prf:proof}
This is {prf:ref}`thm-gcl-compact-open-real-closed-range`; the projection
$\pi_{\mathrm c}$ fixes every value at most $1$, so the projected and the
unprojected lengths vanish together.
:::

*Proof summary.* If the real coboundaries are closed, the open mapping theorem
applied to $f\mapsto f\circ r-f\circ s$ on $C(X,\mathbb{R})/I_{\mathbb{R}}$ gives
the inequality in (2), and conversely the inequality turns a compact-open
convergent sequence of coboundaries into a uniformly convergent sequence of
potentials. For the circle, the inequality lets one correct the potentials by
invariant functions so that they converge uniformly; conversely, if (2) failed,
exponentiating suitable small real functions would contradict the continuity of
the inverse of the quotient map onto the closed group $B^1(G;\mathbb{T})$.

:::{prf:theorem} Proper-groupoid averaging, Theorem 3.7 of {cite}`LupiniGroupoidLength2026`
:label: thm-gcl-proper-haar-averaging

Let $G$ be a locally compact Polish proper
groupoid with a continuous Haar system. Then

$$
H^{1}(G;\mathbb{R})=H_{\mathrm{b}}^{1}(G;\mathbb{R})=0.
$$ (eq-gcl-proper-haar-averaging-real-vanishing)

If, in addition, the unit space $X=G^{(0)}$ is compact, then

$$
\bigl(\overline{\ell} _{\mathrm{b}}^{1}(G;\mathbb{R}),\overline{\ell} ^{1}(G;\mathbb{R}),\overline{\ell}
^{1}(G;\mathbb{T})\bigr)=(0,0,0)
$$ (eq-gcl-proper-haar-averaging-lengths)

and $H^{1}(G;\mathbb{T})$ is countable.
:::

:::{prf:proof}
The Haar system makes the range map open, so the quotient map from
$G^{(0)}$ onto its orbit space $G\backslash G^{(0)}$ is open. Properness
makes the orbit space locally compact and Hausdorff; it is second countable
as an open continuous image of $G^{(0)}$, hence metrizable and paracompact.
By Lemma 2.5 of {cite}`Holkar2017`, there is a continuous invariant
family $(\mu^x)_{x\in G^{(0)}}$ of compactly supported probability measures
on the range fibres. In that construction the measures have a common
continuous density with respect to the Haar system, whose support is proper
over $G^{(0)}$ under the range map: the cutoff on the units has support
proper over the orbit space, and properness of $(r,s)$ gives this assertion.
Thus over a compact set of units all the supports lie in a common compact
subset of $G$. The resulting vanishing is also
Proposition 2.7 of {cite}`Holkar2017`.

For $c\in Z^1(G;\mathbb{R})$, define

$$
b(x)=\int_{G^x}c(\gamma)\,d\mu^x(\gamma).
$$

The support property just noted and continuity of integration against
the Haar system show that $b$ is continuous, even when $c$ is unbounded.
If $\eta\in G$, left invariance and the cocycle identity give

$$
\begin{aligned}
b(r(\eta)) &=\int_{G^{s(\eta)}}c(\eta\gamma)\,d\mu^{s(\eta)}(\gamma) \\
&=c(\eta)+b(s(\eta)).
\end{aligned}
$$

Thus $c=\partial b$ and $H^1(G;\mathbb{R})=0$. If $c$ is bounded, then $|b(x)|\leq\|c\|_\infty$ for every $x$, so $b$ is bounded as well. This
proves $H_{\mathrm{b}}^1(G;\mathbb{R})=0$ and
{eq}`eq-gcl-proper-haar-averaging-real-vanishing`.

Now assume that $X$ is compact. The two real lengths in
{eq}`eq-gcl-proper-haar-averaging-lengths` are zero by the vanishing just
proved. Since $(r,s)$ is proper and $X\times X$ is compact, the arrow space $G$ is compact. It remains to treat circle coefficients. Since $G$ is
compact, the compact-open topology on $Z^1(G;\mathbb{T})$ is the uniform
topology. If $\sigma\in Z^1(G;\mathbb{T})$ is sufficiently uniformly close
to $1$, its principal argument is a continuous function

$$
a=\operatorname{Arg}(\sigma):G\longrightarrow(-\pi/3,\pi/3).
$$

For composable $\gamma,\eta$, one has

$$
a(\gamma\eta)-a(\gamma)-a(\eta)\in2\pi\mathbb{Z}.
$$

The absolute value of the left-hand side is strictly less than $\pi$, so it
vanishes. Therefore $a\in Z^1(G;\mathbb{R})$, and the preceding averaging
argument gives $a=\partial b$ for some $b\in C(X,\mathbb{R})$. Consequently

$$
\sigma=\partial^\times\exp_i(b)\in B^1(G;\mathbb{T}).
$$

Thus $B^1(G;\mathbb{T})$ contains an identity neighbourhood and is an open,
hence closed, subgroup of $Z^1(G;\mathbb{T})$. Its phantom length is zero,
which completes {eq}`eq-gcl-proper-haar-averaging-lengths`; and an open
subgroup of the separable group $Z^1(G;\mathbb{T})$ has countable index, so $H^{1}(G;\mathbb{T})$ is countable.
:::

(sec-gcl-vanishing-at-the-boundary)=
### Vanishing-at-the-boundary cohomology

Let $G$ be a topological groupoid. For $Y\subseteq G^{(0)}$, write $G|_{Y}:=r^{-1}(Y)\cap s^{-1}(Y)$. Let $U\subseteq G^{(0)}$ be invariant and
open, and put $F=G^{(0)}\smallsetminus U$. For a topological abelian group $M$ and $n\geq 0$, define

$$
C_{0}^{n}(G|_{U},M):=\left\{ c\in C((G|_{U})^{(n)},M):\widetilde{c}\in
C(G^{(n)},M)\right\} ,
$$

where $\widetilde{c}$ is equal to $c$ on $(G|_{U})^{(n)}$ and to $0$ on $(G|_{F})^{(n)}$. Thus a cochain vanishes at the boundary when its extension
by zero is continuous. When the spaces involved are metrizable, this says
equivalently that $c(x_{k})\longrightarrow 0$ whenever a sequence $x_{k}$ in
$(G|_{U})^{(n)}$ converges in $G^{(n)}$ to a point of $(G|_{F})^{(n)}$. The
subscript $0$ in this boundary complex is unrelated to the standard notation
$C_{0}(Y)$ for functions vanishing at infinity.

Invariance of $U$ gives the set-theoretic decomposition

$$
G^{(n)}=(G|_{U})^{(n)}\sqcup (G|_{F})^{(n)}
$$

and implies that extension by zero commutes with the continuous-bar
differential. Hence the groups $C_{0}^{n}(G|_{U},M)$ form a subcomplex. We
set

$$
\begin{aligned}
Z_{0}^{n}(G|_{U};M)& :=\ker (d^{n}:C_{0}^{n}(G|_{U},M)\longrightarrow
C_{0}^{n+1}(G|_{U},M)) , \\
B_{0}^{0}(G|_{U};M)& :=0, \\
B_{0}^{n}(G|_{U};M)& :=d^{n-1}C_{0}^{n-1}(G|_{U},M)\quad (n\geq 1), \\
H_{0}^{n}(G|_{U};M)& :=Z_{0}^{n}(G|_{U};M)/B_{0}^{n}(G|_{U};M).
\end{aligned}
$$

We call this the *vanishing-at-the-boundary continuous cohomology* of $G|_{U}$ relative to $G$. In degree zero we also write $C_{0}(U,M)$ for $C_{0}^{0}(G|_{U},M)$ and $H_{0}^{0}(U;M)$ for its subgroup of functions
constant on the $G|_{U}$-orbits. In degree one,

$$
H_{0}^{1}(G|_{U};M)=\frac{Z_{0}^{1}(G|_{U};M)}{\partial C_{0}(U,M)}.
$$

If $G$ is locally compact Polish and $M$ is Polish, extension by zero
identifies $C_{0}^{n}(G|_{U},M)$ with the closed subgroup of $C(G^{(n)},M)$
consisting of the cochains that vanish on $(G|_{F})^{(n)}$. Thus $C_{0}^{n}$
and $Z_{0}^{n}$ are Polish, and $H_{0}^{n}$ is canonically a group with a
Polish cover, with covering group $Z_{0}^{n}$ and Polish normal subgroup $B_{0}^{n}$.

(sec-gcl-exact-sequence)=
### The sequence of an invariant open set

Let $G$ be a locally compact Polish groupoid,
let $U\subseteq G^{(0)}$ be invariant and open, and let $F=G^{(0)}
\smallsetminus U$, which is invariant and closed. Since $U$ and $F$ are
invariant, every arrow of $G$ has both endpoints in $U$ or both in $F$, so

$$
G=G|_{U}\sqcup G|_{F}
$$

as sets, with $G|_{U}$ open and $G|_{F}$ closed in $G$. We use the groups
from [](#sec-gcl-vanishing-at-the-boundary).

:::{prf:proposition} Proposition 3.8 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-boundary-long-exact-sequence

Let $V$ be a separable Fréchet
space with trivial $G$-action. There is a long exact sequence of groups
with a Polish cover

$$
\begin{aligned}
0&\longrightarrow H_{0}^{0}(U) \longrightarrow H^{0}( G) \longrightarrow
H^{0}(F) \overset{\delta ^{0}}{\longrightarrow}H_{0}^{1}(U) \longrightarrow
H^{1}( G) \longrightarrow H^{1}(F) \\
&\overset{\delta ^{1}}{\longrightarrow}H_{0}^{2}(U) \longrightarrow H^{2}(G)
\longrightarrow H^{2}(F) \overset{\delta ^{2}}{\longrightarrow}\cdots ,
\end{aligned}
$$

or, equivalently, with degree-$n$ portion

$$
H_{0}^{n}(U) \longrightarrow H^{n}(G) \longrightarrow H^{n}(F) \overset{
\delta ^{n}}{\longrightarrow} H_{0}^{n+1}(U) .
$$

Every arrow in this sequence is an airomorphism. Here the coefficient $V$ is
suppressed: $H^{n}(F)$ means $H^{n}(G|_{F};V)$ and $H_{0}^{n}(U)$ means $H_{0}^{n}(G|_{U};V)$ relative to $G$.
:::

:::{prf:proof}
For every $n\geq 0$, $(G|_{F})^{(n)}$ is closed in $G^{(n)}$. The latter is
metrizable, so Michael's simultaneous extension theorem (Theorem 7.1 of {cite}`Michael1953`) shows that restriction

$$
\operatorname{res}_{n}:C^{n}(G;V) \longrightarrow C^{n}(G|_{F};V)
$$

is surjective. Its kernel consists of the cochains on $G$ that vanish on $(G|_{F})^{(n)}$ and is identified, by restriction to $(G|_{U})^{(n)}$, with $C_{0}^{n}(G|_{U},V)$. Since restriction and extension by zero commute with
the continuous-bar differential, there is a short exact sequence of cochain
complexes

$$
0\longrightarrow C_{0}^{\bullet}(G|_{U},V) \overset{j_{!}}{\longrightarrow}
C^{\bullet}(G;V) \overset{\operatorname{res}}{\longrightarrow}C^{\bullet}(G|_{F};V)
\longrightarrow 0.
$$ (eq-gcl-boundary-short-exact-complexes)

The long exact cohomology sequence associated with
{eq}`eq-gcl-boundary-short-exact-complexes` is the sequence in the statement.

More explicitly, let $z\in Z^{n}(G|_{F};V)$ and choose $\widetilde{z}\in
C^{n}(G;V)$ with $\operatorname{res}(\widetilde{z})=z$. Since $z$ is a cocycle, $d^{n}\widetilde{z}$ vanishes on $(G|_{F})^{(n+1)}$, and hence its
restriction to $(G|_{U})^{(n+1)}$ belongs to $Z_{0}^{n+1}(G|_{U};V)$. The
connecting homomorphism is

$$
\delta ^{n}([z])=[\left. d^{n}\widetilde{z}\right\vert _{(G|_{U})^{(n+1)}}].
$$ (eq-gcl-boundary-connecting-map)

Changing $\widetilde{z}$ changes the cocycle in
{eq}`eq-gcl-boundary-connecting-map` by an element of $B_{0}^{n+1}(G|_{U};V)$,
and replacing $z$ by a coboundary does the same. Thus the formula is well
defined.

It remains to verify the assertion about airomorphisms. The same extension
theorem gives, for every $n\geq 0$, a continuous linear right inverse

$$
E_{n}:C^{n}(G|_{F};V)\longrightarrow C^{n}(G;V)
$$

to $\operatorname{res}_{n}$. By part (c) of that theorem, these operators are
continuous for the topology of compact convergence. It follows that $\delta
^{n}$ has the continuous homomorphic lift

$$
\Delta _{n}:Z^{n}(G|_{F};V)\longrightarrow Z_{0}^{n+1}(G|_{U};V),\qquad
\Delta _{n}(z)=\left. d^{n}E_{n}(z)\right|_{(G|_{U})^{(n+1)}}.
$$ (eq-gcl-boundary-connecting-lift)

For completeness, if $n\geq 1$ and $z=d^{n-1}y$ is a coboundary, then

$$
w=E_{n}(z)-d^{n-1}E_{n-1}(y)
$$

vanishes on $(G|_{F})^{(n)}$ and satisfies $d^{n}w=d^{n}E_{n}(z)$. Hence $\Delta _{n}(z)\in B_{0}^{n+1}(G|_{U};V)$, as required for
{eq}`eq-gcl-boundary-connecting-lift` to lift the induced map of covered
quotients. All the other arrows have continuous homomorphic lifts between
the chosen Polish covers given by

$$
j_{!}:Z_{0}^{n}(G|_{U};V)\longrightarrow Z^{n}(G;V),\qquad \operatorname{res}
_{n}:Z^{n}(G;V)\longrightarrow Z^{n}(G|_{F};V).
$$

These lifts carry the corresponding coboundary subgroups into one another.
Thus every arrow in the long exact sequence is an airomorphism.
:::

(sec-gcl-cech-cohomology)=
### Čech cohomology and circle-valued functions

We recall the small part of Čech
cohomology used below. Let $K$ be a compact metrizable space and let $M$ be
an abelian group. For a finite open cover $\mathfrak{U}$ of $K$, let $N(
\mathfrak{U})$ denote its nerve. The *Čech cohomology* of $K$ with
coefficients in $M$ is

$$
\check{\mathrm{H}}^{q}(K;M):=\varinjlim_{\mathfrak{U}}\,\mathrm{H}^{q}\bigl(
N(\mathfrak{U});M\bigr),
$$ (eq-gcl-cech-cohomology-definition)

where the direct limit is taken over refinements of finite open covers. We
use the check accent throughout to distinguish this cohomology of the
underlying space from the continuous groupoid cohomology $H^{q}(G;M)$.
Standard references for Čech cohomology and its comparison with other
cohomology theories include (Sections 6.7–6.9 of {cite}`Spanier1966`); for the homotopy-classification viewpoint used here, see also Section 5 of {cite}`BergfalkLupiniPanagiotopoulos2024b`.

The case relevant to circle-valued cochains is $q=1$ and $M=\mathbb{Z}$. Let
$\eta\in\check{\mathrm{H}}^{1}(\mathbb{T};\mathbb{Z})\cong\mathbb{Z}$ be the
canonical generator. A continuous function $u:K\rightarrow\mathbb{T}$
determines its *Bruschlinsky class*

$$
\mathrm{br}_{K}(u):=u^{\ast}(\eta)\in \check{\mathrm{H}}^{1}(K;\mathbb{Z}).
$$

Bruschlinsky's theorem gives natural isomorphisms

$$
\frac{C(K,\mathbb{T})}{\exp_iC(K,\mathbb{R})} \cong [K,\mathbb{T}] \cong
\check{\mathrm{H}}^{1}(K;\mathbb{Z});
$$ (eq-gcl-bruschlinsky-identification)

for triangulable $K$ this is Chapter II, Theorem 7.1 of {cite}`Hu1959`
, and the compact metrizable case, with Čech cohomology, is
Chapter II, Exercise C of {cite}`Hu1959`. Huber's more general comparison
identifies, for a paracompact Hausdorff space $X$, the homotopical
cohomology group—the group of homotopy classes of continuous maps $X\rightarrow K(G,n)$ into an Eilenberg–MacLane space—with $\check{\mathrm{
H}}^{n}(X;G)$, provided either that $G$ is countable or that $X$ is a $k$
-space (pp. 73–76 of {cite}`Huber1961`). Both alternatives are
available here: the present $K$ is compact metrizable, hence a $k$-space,
the coefficient group $\mathbb{Z}$ is countable, and $\mathbb{T}$ is a $K(
\mathbb{Z},1)$. The first isomorphism in
{eq}`eq-gcl-bruschlinsky-identification` is the elementary fact that two
circle-valued maps are homotopic exactly when their quotient has a
continuous real logarithm. Equivalently, $\mathrm{br}_{K}$ is a surjective
homomorphism with kernel $\exp_iC(K,\mathbb{R})$. Thus $\mathrm{br}_{K}(u)=0$
precisely when $u$ has a continuous real logarithm. The kernel is open in $C(K,\mathbb{T})$: it contains every $u$ satisfying $\Vert u-1\Vert
_{\infty}<2$, since such a function has a continuous principal argument.
Consequently $\check{\mathrm{H}}^{1}(K;\mathbb{Z})$ is a countable discrete
group, and $\exp _{i}C(K,\mathbb{R})$ is an open subgroup of $C(K,\mathbb{T}
)$ of countable index.

(sec-gcl-exponentiation)=
### Exponentiation

Let $G$ be a locally compact Polish groupoid. Suppose that $G^{(0)}$ is
compact, and retain the notation and topology conventions of
[](#sec-gcl-real-closed-range).
Exponentiation carries $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ into $\operatorname{Ph}^{0}Z^{1}(G;\mathbb{T})$ and therefore induces an airomorphism

$$
\exp _{\mathrm{Ph}}:\operatorname{Ph}^{0}H_{\mathrm{b}}^{1}(G;\mathbb{R}
)\longrightarrow \operatorname{Ph}^{0}H^{1}(G;\mathbb{T}),\qquad \lbrack
c]\longmapsto \lbrack \exp _{i}(c)].
$$

One has, without any Bockstein hypothesis,

$$
\begin{split}
\ker (\exp _{\mathrm{Ph}})& =\frac{\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{
R})\cap \exp _{i}^{-1}(B^{1}(G;\mathbb{T}))}{B_{\mathrm{b}}^{1}(G;\mathbb{R})
}, \\
\operatorname{coker}(\exp _{\mathrm{Ph}})& =\frac{\operatorname{Ph}^{0}Z^{1}(G;\mathbb{T})}{
B^{1}(G;\mathbb{T})\exp _{i}\bigl(\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R
})\bigr)}.
\end{split}
$$ (eq-gcl-exponential-phantom-kernel-cokernel)

Consequently the map is injective exactly when

$$
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\cap \exp _{i}^{-1}(B^{1}(G;
\mathbb{T}))=B_{\mathrm{b}}^{1}(G;\mathbb{R}),
$$

and is surjective exactly when

$$
\operatorname{Ph}^{0}Z^{1}(G;\mathbb{T})=B^{1}(G;\mathbb{T})\exp _{i}(\operatorname{Ph}
^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})).
$$

By the *continuous-bar Bockstein segment* we mean the portion

$$
\begin{split}
H^{0}(G;\mathbb{R})& \longrightarrow H^{0}(G;\mathbb{T})\xrightarrow{\delta
_{0}}H^{1}(G;2\pi \mathbb{Z})\xrightarrow{\iota_*}H^{1}(G;\mathbb{R}) \\
& \xrightarrow{\exp_*}H^{1}(G;\mathbb{T})\xrightarrow{\beta}H^{2}(G;2\pi
\mathbb{Z})\xrightarrow{\iota_*}H^{2}(G;\mathbb{R})
\end{split}
$$ (eq-gcl-continuous-bar-bockstein-segment)

associated with the coefficient sequence $0\longrightarrow 2\pi \mathbb{Z}
\xrightarrow{\iota}\mathbb{R}\xrightarrow{\exp_i}\mathbb{T}\longrightarrow 0$
, and formed using the continuous-bar cochain complexes $C(G^{(\bullet )},-)$
.

:::{prf:remark} Bockstein terminology
:label: rem-gcl-bockstein-terminology

For a short exact coefficient sequence $0\to A\to B\to C\to 0$, the
connecting homomorphism $H^{n}(-;C)\to H^{n+1}(-;A)$ in the induced long
exact cohomology sequence is conventionally called a *Bockstein
homomorphism*; see Section 3.E of {cite}`Hatcher2002`. Thus $\delta
_{0}$ and $\beta$ in {eq}`eq-gcl-continuous-bar-bockstein-segment` are the
Bockstein maps associated with the exponential coefficient sequence. The
qualifier *continuous-bar* is essential: after applying $C(G^{(n)},-)$,
exactness on the right can fail because a continuous circle-valued cochain
need not admit a continuous real logarithm. Hence validity below is an
additional lifting and exactness requirement, rather than a formal
consequence of the short exact coefficient sequence.
:::

We say that this segment is *valid* when the connecting maps $\delta
_{0}$ and $\beta$ are defined on continuous-bar cohomology and the
displayed sequence is exact. Concretely, if $u\in Z^{1}(G;\mathbb{T})$ has a
continuous real lift $\widetilde{u}\in C_{\mathrm{cts}}^{1}(G,\mathbb{R})$,
then

$$
\beta ([u])=[d\widetilde{u}]\in H^{2}(G;2\pi \mathbb{Z});
$$

validity asserts, in particular, that this construction is available and
well defined for every class and that

$$
\ker (\exp _{\ast })=\operatorname{im}\,(\iota _{\ast }),\qquad \ker (\beta )=\operatorname{im}\,
(\exp _{\ast }).
$$

A simple sufficient condition for validity is that $C(G^{(n)},\mathbb{R})\rightarrow C(G^{(n)},\mathbb{T})$ be surjective for $n=0,1$.

If the continuous-bar Bockstein segment is valid, the identity

$$
\ker (\exp _{\mathrm{Ph}})=\frac{\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R}
)\cap \exp_i^{-1}(B^{1}(G;\mathbb{T}))}{B_{\mathrm{b}}^{1}(G;\mathbb{R})}
$$

may be rewritten, inside $H^{1}(G;\mathbb{R})$, as $\displaystyle\ker (\exp
_{\mathrm{Ph}}) =\operatorname{Ph}^{0}H_{\mathrm{b}}^{1}(G;\mathbb{R})\cap \operatorname{im}
\bigl(H^{1}(G;2\pi \mathbb{Z})\longrightarrow H^{1}(G;\mathbb{R})\bigr)$.

Thus injectivity is precisely the assertion that the integral image has
trivial intersection with the zeroth bounded phantom subgroup.

:::{prf:remark} Limits of the Bockstein comparison
:label: rem-gcl-bockstein-length-limits

The continuous-bar Bockstein segment,
even when valid, does not by itself identify $\overline{\ell}_{\mathrm{b}}^{1}(G;
\mathbb{R})$ with $\overline{\ell}^{1}(G;\mathbb{T})$. First, the inclusion $H_{\mathrm{
b}}^{1}(G;\mathbb{R})\to H^{1}(G;\mathbb{R})$ need not be onto: a continuous
real cocycle need not be bounded. Second, validity of the segment requires
continuous logarithms at the cochain level and is not a formal consequence
of the exact coefficient sequence. Third, algebraic exactness records the
kernel and cokernel in {eq}`eq-gcl-exponential-phantom-kernel-cokernel`, but
phantom length also depends on the intrinsic Polish topologies and on the
terminal canonical topology.

For example, a bijective Borel-definable homomorphism between the two
residual covered groups preserves their phantom lengths by
{prf:ref}`lem-gcl-airo2`(4); together with the appropriate first-stage
identifications, it gives equality of the cohomological lengths. The direct
stagewise cocycle arguments below, followed by the comparison in
[](#sec-gcl-scale-comparison), prove equality whenever the
bounded-real and circle lengths are both at least $1$, without any Bockstein
or residual-bijectivity hypothesis.
:::

(sec-gcl-sheaf-bockstein-and-exponentiation-criteria)=
### Sheaf-Bockstein and exponentiation criteria

The Bockstein obstruction disappears completely when its degree-one integral
image vanishes. Zero-dimensionality of the nerve spaces, for instance
ampleness of $G$, is only a convenient sufficient condition for the
cochain-level lifting discussed above; the comparison needs surjective
exponential lifting only in degrees zero and one. We record here a
lifting-free criterion obtained by combining continuous-bar degree one with
Tu's sheaf cohomology. For a topological abelian group $M$, write

$$
\mathrm{H}_{\mathrm{sh}}^n(G;M)
$$

for Tu's sheaf cohomology of the simplicial set $G_\bullet$, endowed
degreewise with its topology,
with coefficients in the simplicial sheaf of germs of continuous $M$-valued
functions. We continue to reserve $H^n(G;M)$ for the continuous-bar
cohomology of [](#sec-gcl-cohomological).

:::{prf:proposition} Mixed Tu–Bockstein exactness, Proposition 3.11 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-six-tu-mixed-bockstein

Let $G$ be a locally compact Polish
groupoid, and put $X=G^{(0)}$. There are natural maps for which

$$
\begin{split}
\mathrm{H}_{\mathrm{sh}}^1(G;2\pi\mathbb{Z}) &\xrightarrow{\iota_*}H^1(G;
\mathbb{R}) \xrightarrow{\exp_*}H^1(G;\mathbb{T}) \\
&\xrightarrow{\beta_{\mathrm{tr}}} \mathrm{H}_{\mathrm{sh}}^2(G;2\pi\mathbb{Z
}) \xrightarrow{\iota_*}\mathrm{H}_{\mathrm{sh}}^2(G;\mathbb{R})
\end{split}
$$ (eq-gcl-six-tu-mixed-bockstein)

is exact at the two continuous-bar terms $H^1(G;\mathbb{R})$ and $H^1(G;
\mathbb{T})$. Moreover,

$$
\operatorname{im}\,(\beta_{\mathrm{tr}}) \subseteq \ker\!(\mathrm{H}_{\mathrm{sh}
}^2(G;2\pi\mathbb{Z}) \longrightarrow\check{\mathrm{H}}^2(X;2\pi\mathbb{Z})).
$$ (eq-gcl-six-tu-bockstein-trivial-bundle-kernel)

No cochain-level logarithm hypothesis is required. Exactness at the
displayed sheaf degree-two term is not asserted.
:::

:::{prf:proof}
Every nerve space $G^{(n)}$ is Polish and hence paracompact. The exponential
sequence of simplicial sheaves

$$
0\longrightarrow\underline{2\pi\mathbb{Z}} \longrightarrow\mathcal{C}_{
\mathbb{R}} \overset{\exp_i}{\longrightarrow}\mathcal{C}_{\mathbb{T}}
\longrightarrow0
$$

is exact because circle-valued continuous functions admit logarithms
locally. Tu's long exact sequence gives

$$
\begin{split}
\mathrm{H}_{\mathrm{sh}}^1(G;2\pi\mathbb{Z}) &\longrightarrow\mathrm{H}_{
\mathrm{sh}}^1(G;\mathbb{R}) \longrightarrow\mathrm{H}_{\mathrm{sh}}^1(G;
\mathbb{T}) \\
&\overset{\beta}{\longrightarrow} \mathrm{H}_{\mathrm{sh}}^2(G;2\pi\mathbb{Z}
) \longrightarrow\mathrm{H}_{\mathrm{sh}}^2(G;\mathbb{R});
\end{split}
$$ (eq-gcl-six-tu-sheaf-bockstein)

see Corollary 4.13 and Proposition 7.1 of {cite}`Tu2006`; the latter
identifies Tu's Čech and derived sheaf cohomologies in the present
degreewise paracompact setting.

By Propositions 5.2 and 7.1 of {cite}`Tu2006`, $\mathrm{H}_{\mathrm{sh
}}^1(G;M)$ classifies $G$-equivariant locally trivial principal $M$-bundles
over $X$. Every principal $\mathbb{R}$-bundle over the paracompact space $X$
is trivial. Choosing a global section converts its equivariant structure
into a continuous real $1$-cocycle, and changing the section changes that
cocycle by a continuous-bar coboundary. Consequently there is a natural
isomorphism

$$
H^1(G;\mathbb{R})\cong\mathrm{H}_{\mathrm{sh}}^1(G;\mathbb{R}).
$$ (eq-gcl-six-real-bar-sheaf-degree-one)

A circle cocycle $\sigma$ similarly equips the trivial bundle $X\times
\mathbb{T}$ with the action

$$
\gamma\cdot(s(\gamma),z)=(r(\gamma),\sigma(\gamma)z).
$$

This construction gives an injective map

$$
j_{\mathbb{T}}:H^1(G;\mathbb{T}) \longrightarrow\mathrm{H}_{\mathrm{sh}}^1(G;
\mathbb{T}),
$$ (eq-gcl-six-circle-bar-sheaf-injection)

whose image consists exactly of the equivariant principal circle bundles
whose underlying principal bundle over $X$ is trivial. Indeed, an
equivariant isomorphism between two such trivial bundles is multiplication
by a function in $C(X,\mathbb{T})$ and therefore changes the corresponding
cocycle by a continuous-bar coboundary.

Use {eq}`eq-gcl-six-real-bar-sheaf-degree-one` to replace the real degree-one
term in {eq}`eq-gcl-six-tu-sheaf-bockstein`, restrict its circle term along
{eq}`eq-gcl-six-circle-bar-sheaf-injection`, and put $\beta_{\mathrm{tr}
}=\beta\circ j_{\mathbb{T}}$. Exactness at the real bar term follows
immediately. If $\beta_{\mathrm{tr}}([\sigma])=0$, sheaf exactness supplies
a class in $\mathrm{H}_{\mathrm{sh}}^1(G;\mathbb{R})$ whose exponential is $j_{\mathbb{T}}([\sigma])$. Represent it by a continuous real bar cocycle
using {eq}`eq-gcl-six-real-bar-sheaf-degree-one`; injectivity of $j_{\mathbb{T}
}$ then proves exactness at the circle bar term.

Finally, restriction to the unit groupoid sends $j_{\mathbb{T}}([\sigma])$
to the class of its underlying principal circle bundle. That bundle is
trivial, so naturality of the Bockstein gives
{eq}`eq-gcl-six-tu-bockstein-trivial-bundle-kernel`.
:::

:::{prf:corollary} Algebraic and covered exponentiation criteria, Corollary 3.12 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-six-tu-exponentiation-criteria

Under the hypotheses of
{prf:ref}`prop-gcl-six-tu-mixed-bockstein`, exponentiation

$$
\exp_*:H^1(G;\mathbb{R})\longrightarrow H^1(G;\mathbb{T})
$$

is injective if and only if

$$
\operatorname{im}\,(\mathrm{H}_{\mathrm{sh}}^1(G;2\pi\mathbb{Z}) \longrightarrow
H^1(G;\mathbb{R}))=0,
$$ (eq-gcl-six-tu-degree-one-image-zero)

and is surjective if and only if

$$
\beta_{\mathrm{tr}}=0.
$$ (eq-gcl-six-tu-trivial-bundle-bockstein-zero)

A sufficient condition for {eq}`eq-gcl-six-tu-trivial-bundle-bockstein-zero`
is that

$$
\mathrm{H}_{\mathrm{sh}}^2(G;2\pi\mathbb{Z}) \longrightarrow\mathrm{H}_{
\mathrm{sh}}^2(G;\mathbb{R})
$$

be injective on the kernel of restriction to $\check{\mathrm{H}}^2(X;2\pi
\mathbb{Z})$. Condition {eq}`eq-gcl-six-tu-degree-one-image-zero` holds, in
particular, when $\mathrm{H}_{\mathrm{sh}}^1(G;2\pi\mathbb{Z})$ is torsion.

Whenever exponentiation is algebraically bijective, it is canonically a
bijective airomorphism between the two groups with Polish covers. Hence
{prf:ref}`lem-gcl-airo2`(4) gives

$$
\ell^1(G;\mathbb R)=\ell^1(G;\mathbb T).
$$

It is an iso-airomorphism if and only if there exists a continuous
homomorphism

$$
L:Z^1(G;\mathbb T)\longrightarrow Z^1(G;\mathbb R)
$$

such that

$$
\begin{aligned}
L\bigl(B^1(G;\mathbb{T})\bigr)&\subseteq B^1(G;\mathbb{R}), \\
L(\exp_i c)-c&\in B^1(G;\mathbb{R}) \qquad(c\in Z^1(G;\mathbb{R})), \\
\exp_i(L\sigma)\,\overline{\sigma} &\in B^1(G;\mathbb{T}) \qquad(\sigma\in
Z^1(G;\mathbb{T})).
\end{aligned}
$$

Thus algebraically bijective exponentiation already preserves the two
lengths. The additional lift condition characterizes the stronger property
that its inverse is an airomorphism. When the unit space is compact, the
numerical equality will hold without these hypotheses by
{prf:ref}`thm-la-gcl-coefficients`; the point of the present
criterion is the stronger covered-group identification.
:::

:::{prf:proof}
The two algebraic equivalences are precisely exactness of
{eq}`eq-gcl-six-tu-mixed-bockstein`. Inclusion
{eq}`eq-gcl-six-tu-bockstein-trivial-bundle-kernel` and exactness of the sheaf
Bockstein prove the stated sufficient degree-two condition. The real bar
group is a real vector space, so a homomorphism into it from a torsion group
is zero.

The cochain exponential is a continuous homomorphism for the compact-open
topologies and carries real coboundaries to circle coboundaries. Hence an
algebraic bijection on the quotients is a bijective airomorphism.
{prf:ref}`lem-gcl-airo2`(4) gives the asserted equality of phantom lengths.

By {prf:ref}`def-gcl-airomorphism`, the inverse quotient map is an
airomorphism precisely when it has a continuous homomorphic lift $L:Z^1(G;
\mathbb{T})\to Z^1(G;\mathbb{R})$. Such a lift descends to cohomology
precisely when it carries circle coboundaries to real coboundaries, and it
induces the inverse of exponentiation precisely when the remaining two
displayed congruences hold. This proves the final assertion.
:::

(sec-gcl-real-circle-comparison)=
### Direct comparison of the bounded-real and circle-valued cohomological lengths

We now compare the bounded-real cohomological length with the circle-valued
cohomological length. The comparison is finer than the Bockstein discussion
of [](#sec-gcl-exponentiation): it uses the local logarithm
on the first uniform Solecki subspace and subgroup, rather than exactness of
the coefficient sequence. In particular, the proof in this subsection is
entirely at the level of groupoid cocycles.

Throughout this subsection, $G$ is a locally compact Polish groupoid with
compact unit space $X=G^{(0)}$, and the first uniform real and circle
Solecki subgroups carry the uniform Polish topologies identified in
{prf:ref}`prop-gcl-first-uniform-solecki-subgroups`. The circle group
$\operatorname{Ph}^{1}Z^{1}(G;\mathbb T)$ may be smaller than the compact-open
closure $\operatorname{Ph}^{0}Z^{1}(G;\mathbb T)$ used in
[](#sec-gcl-exponentiation).
For the comparisons below, set

$$
E=\operatorname{Ph}^{0}Z_{\mathrm b}^{1}(G;\mathbb R),\quad
N=B_{\mathrm b}^{1}(G;\mathbb R),\qquad
F=\operatorname{Ph}^{1}Z^{1}(G;\mathbb T),\quad M=B^{1}(G;\mathbb T),
$$

and write $q:E\to F$ for exponentiation, $q(c)=\exp_i(c)$.

:::{prf:remark}
:label: rem-gcl-exponential-phantom-comparison

The exponentiation map of
[](#sec-gcl-exponentiation) in fact has the canonical
factorization

$$
\operatorname{Ph}^{0}H_{\mathrm{b}}^{1}(G;\mathbb{R}) \longrightarrow \operatorname{Ph}
^{1}H^{1}(G;\mathbb{T}) \longrightarrow \operatorname{Ph}^{0}H^{1}(G;\mathbb{T}),
$$

where the second arrow is induced by $\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T}
)\subseteq \operatorname{Ph}^{0}Z^{1}(G;\mathbb{T})$. Thus the first arrow is
represented by

$$
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})/B_{\mathrm{b}}^{1}(G;\mathbb{R}
)\longrightarrow \operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})/B^{1}(G;\mathbb{T}),\qquad[
c]\longmapsto[\exp_i(c)].
$$

The first arrow has the same kernel as $\exp_{\mathrm{Ph}}$ in
{eq}`eq-gcl-exponential-phantom-kernel-cokernel`, whereas its cokernel is

$$
\frac{\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})} {B^{1}(G;\mathbb{T})\exp_i\bigl(
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\bigr)}.
$$

Thus the factorization does not make the first arrow injective or surjective.

It is important here that the uniform norm is taken over the whole arrow
space. For example, if an irrational rotation of the circle by $\vartheta$
is written as a transformation groupoid and $u_n(z)=z^n$, then

$$
(\partial ^{\times}u_n)(z,k)=\exp_i(2\pi nk\vartheta).
$$

The value on the generator $k=1$ can tend to $1$ along denominators of $\vartheta$, but for every $n\neq0$ the supremum over all $k\in\mathbb{Z}$ of
its distance from $1$ equals $2$. These coboundaries may converge
compact-open, but not uniformly. The nonzero winding numbers of the $u_{n}$
therefore create no contradiction with
{prf:ref}`prop-gcl-first-uniform-solecki-subgroups`; nor are the transfer functions $u_{n}$
intrinsically close to the identity in $B^{1}(G;\mathbb{T})$.
:::

The next lemma supplies the radial rigidity used in the real–circle
comparison. Its proof is elementary and does not use effectiveness.

:::{prf:lemma} Radial rigidity, Lemma 3.14 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-groupoid-radial-rigidity

Let $c\in Z_{\mathrm{b}}^{1}(G;\mathbb{R}
)$. If

$$
\{t\in\mathbb{R}:\exp_i(tc)\in B^{1}(G;\mathbb{T})\}
$$

is uncountable, then $c\in B_{\mathrm{b}}^{1}(G;\mathbb{R})$.
:::

:::{prf:proof}
Let

$$
Q=C(X,\mathbb{T})/I_{\mathbb{T}}.
$$

This is a Polish group, and $\partial ^{\times}$ induces a continuous
injective homomorphism from $Q$ onto $B^{1}(G;\mathbb{T})$. Consider the
closed subgroup

$$
\mathcal{R}_{c}=\{(t,[u])\in\mathbb{R}\times Q: \partial ^{\times}u=\exp
_{i}(tc)\}.
$$

Its projection onto the first coordinate is injective and, by hypothesis,
uncountable. Hence the Polish group $\mathcal{R}_{c}$ is uncountable and
cannot be discrete. We may therefore choose

$$
(t_{n},[u_{n}])\longrightarrow(0,1),\qquad t_{n}\neq0.
$$

Since the quotient map $C(X,\mathbb{T})\rightarrow Q$ is open, the
representatives may be chosen so that $u_{n}\rightarrow1$ uniformly. For
large $n$ write $u_{n}=\exp_i(f_{n})$ using the principal argument; then $f_{n}\in C(X,\mathbb{R})$ and $\Vert f_{n}\Vert _\infty\rightarrow0$. The
identity

$$
\exp_i(t_{n}c)=\partial ^{\times}u_{n} =\exp_i(\partial f_{n})
$$

shows that $t_{n}c-\partial f_{n}$ is $2\pi\mathbb{Z}$-valued. On the other
hand,

$$
\Vert t_{n}c-\partial f_{n}\Vert _\infty \leq |t_{n}|\Vert c\Vert
_\infty+2\Vert f_{n}\Vert _\infty\longrightarrow0.
$$

It is therefore zero for all sufficiently large $n$, and then $c=\partial(f_{n}/t_{n})$.
:::

:::{prf:lemma} Local exponential comparison, Lemma 3.15 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-groupoid-local-exponential-comparison

Fix $0<s<\pi$. Set

$$
C_{s}=\{c\in \operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R}):\Vert c\Vert
_\infty\leq s\}
$$

and give $B_{\mathrm{b}}^{1}(G;\mathbb{R})$ its quotient norm

$$
\Vert b\Vert _{B_{\mathrm{b}}^{1}(G;\mathbb{R})} =\inf\{\Vert f\Vert
_\infty:f\in C(X,\mathbb{R}),\ \partial f=b\}.
$$

Then exponentiation is a homeomorphism from $C_{s}$ onto a closed subset of $\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})$. Moreover,

$$
O_{s}=\{b\in B_{\mathrm{b}}^{1}(G;\mathbb{R}):\Vert b\Vert _{B_{\mathrm{b}
}^{1}(G;\mathbb{R})}<s/2\}
$$

is contained in $C_{s}$, and $\exp_i(O_{s})$ contains an intrinsic identity
neighbourhood of $B^{1}(G;\mathbb{T})$.
:::

:::{prf:proof}
The principal argument is the continuous inverse to exponentiation on the
arc with arguments in $[-s,s]$, so it proves injectivity and continuity of
the inverse on $C_{s}$. It also proves closedness: a uniform limit of
elements of $\exp_i(C_{s})$ has a principal logarithm that is the uniform
limit of the corresponding real cocycles, and hence belongs to $C_{s}$.
Furthermore $\Vert\partial f\Vert _\infty\leq2\Vert f\Vert _\infty$, so $O_{s}\subseteq C_{s}$. Finally, an intrinsic identity neighbourhood in $B^{1}(G;\mathbb{T})$ is obtained by applying $\partial ^{\times}$ to a
sufficiently small uniform neighbourhood of $1$ in $C(X,\mathbb{T})$. Every
function in that neighbourhood has a principal logarithm $f$ with $\Vert
f\Vert _\infty<s/2$, and

$$
\partial ^{\times}\exp_i(f)=\exp_i(\partial f)\in\exp_i(O_{s}).\qedhere
$$
:::

:::{prf:lemma} Lemma 3.16 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-abstract-exponential-comparison

Let $E$ and $F$ be Polish
abelian groups, and let $N\leq E$ and $M\leq F$ be Polish subgroups endowed
with their intrinsic Polish group topologies. Thus $E/N$ and $F/M$ are
abelian groups with a Polish cover. The four Polish groups $E,F,N,M$ admit
compatible complete two-sided-invariant (TSI) metrics because they
are abelian Polish groups. When a cited comparison theorem requires the
metrics of a cover to satisfy a particular normalisation, that
normalisation must still be checked; it is made explicit in the groupoid
application below. No TSI topology is asserted on the quotient objects
$E/N$ and $F/M$. The canonical Solecki stages introduced below, with their
canonical Polish topologies, are likewise abelian Polish groups and hence
TSI.

Assume that $E$ is a Polish real topological vector group and that $N$, in
its intrinsic topology, is a Polish real topological vector subgroup of
$E$. Assume also that scalar multiplication preserves every canonical
Solecki subspace

$$
E_{\xi }=s_{\xi }^{N}(E)\qquad (\xi <\omega _{1})
$$

and is continuous on it for the canonical Polish topology. Let $q:E\rightarrow F$ be a continuous homomorphism with $q(N)\subseteq M$,
assume that $q|_{N}:N\rightarrow M$ is continuous for the intrinsic Polish
topologies, and put $F_{\xi }=s_{\xi }^{M}(F)$. Suppose that:

1. for every $\xi<\omega_1$, $q(E_\xi)\subseteq F_\xi$ and $q|_{E_\xi}:E_\xi\to F_\xi$ is continuous;
2. for every $x\in E$,

   $$
   \{t\in\mathbb{R}:q(tx)\in M\}\text{ is uncountable} \quad\Longrightarrow
   \quad x\in N;
   $$
3. there is a closed set $C\subseteq E$, containing an identity
   neighbourhood, such that $q|_C$ is a homeomorphism onto a closed subset of $F$
   , and $q(C\cap N)$ contains an identity neighbourhood of $M$ in its intrinsic
   Polish topology.

Then, for every $\xi<\omega_1$:

- (a) $F_\xi=M$ implies $E_\xi=N$;
- (b) for every $2\leq\eta<\omega_1$ and every

  $$
  \Gamma\in\{\mathbf{\Sigma}^0_\eta,\mathbf{\Pi}^0_\eta,
  \mathbf{\Pi}^0_\eta\cup\mathbf{\Sigma}^0_\eta,D(\mathbf{\Pi}
  ^0_\eta)\},
  $$

  $$
  M\in\Gamma(F_\xi)\Longrightarrow N\in\Gamma(E_\xi);
  $$

  in particular $M\in\mathbf{\Sigma}^0_2(F_\xi)$ implies $N\in\mathbf{\Sigma}
  ^0_2(E_\xi)$, and $M\in D(\mathbf{\Pi}^0_2)(F_\xi)$ implies $N\in D(\mathbf{
  \Pi}^0_2)(E_\xi)$;
- (c) for every $2\leq\eta<\omega_1$,

  $$
  \begin{aligned}
  N\in\mathbf{\Sigma}^0_\eta(E) &\Longrightarrow M\in\mathbf{\Sigma}^0_\eta(F),
  \\
  N\in D(\mathbf{\Pi}^0_\eta)(E) &\Longrightarrow M\in\mathbf{\Sigma}
  ^0_{\eta+1}(F).
  \end{aligned}
  $$
:::

:::{prf:proof}
If $x\in E_\xi$ and $F_\xi=M$, then $q(tx)\in M$ for every $t\in\mathbb{R}$.
Assumption (2) gives $x\in N$, proving (a).

We prove (b) by a section-dichotomy argument that reflects each pointclass
from the circle pair to the real pair. Set $I=(0,1)$ and

$$
h:E_{\xi }\times I\longrightarrow F_{\xi },\qquad h(x,t)=q(tx),\qquad
S=h^{-1}(M).
$$

The map $h$ is continuous: scalar multiplication is jointly continuous on $E_{\xi }$ by hypothesis, and $q|_{E_{\xi }}$ is continuous by assumption (1).
Write $S_{x}=\{t\in I:h(x,t)\in M\}$ for the vertical sections. If $x\in N$,
then $tx\in N$ for every $t$ and $q(N)\subseteq M$, so $S_{x}=I$. If $x\notin
N$, then $S_{x}$ is countable, since otherwise assumption (2) would give $x\in N$. Thus the sections of $S$ obey the dichotomy *full or countable*
, and in particular

$$
N=S^{\Delta }=S^{\ast },
$$

where $S^{\Delta }$ and $S^{\ast }$ denote, respectively, the sets of $x\in
E_{\xi }$ whose section $S_{x}$ is nonmeager and comeager in $I$.

We use the category quantifier in the form of Exercise 22.22 of {cite}`Kechris1995`: for $2\leq \eta <\omega _{1}$, the operation $A\mapsto A^{\Delta }$ maps $\mathbf{\Sigma}^0_\eta(E_{\xi }\times I)$ into $\mathbf{\Sigma}^0_\eta(E_{\xi })$, and $A\mapsto A^{\ast }$ maps $\mathbf{\Pi}
^0_\eta(E_{\xi }\times I)$ into $\mathbf{\Pi}^0_\eta(E_{\xi })$. Fix $\eta
\geq 2$. If $M\in \mathbf{\Sigma}^0_\eta(F_{\xi })$, then $S\in \mathbf{\Sigma
}^0_\eta(E_{\xi }\times I)$ by continuity of $h$, and $N=S^{\Delta }\in
\mathbf{\Sigma}^0_\eta(E_{\xi })$. If $M\in \mathbf{\Pi}^0_\eta(F_{\xi })$,
then $S\in \mathbf{\Pi}^0_\eta(E_{\xi }\times I)$ and $N=S^{\ast }\in \mathbf{
\Pi}^0_\eta(E_{\xi })$.

For the difference case, write $M=B\setminus C^{\prime }$ with $B,C^{\prime
}\in \mathbf{\Pi}^0_\eta(F_{\xi })$, so that $S=P\setminus Q$ with $P=h^{-1}(B)$ and $Q=h^{-1}(C^{\prime })$ in $\mathbf{\Pi}^0_\eta(E_{\xi
}\times I)$. We claim that

$$
N=P^{\ast }\setminus Q^{\ast }.
$$

If $x\in N$, then $S_{x}=I$, hence $P_{x}=I$ is comeager and $Q_{x}=
\varnothing$ is not. If $x\notin N$ and $P_{x}$ is comeager, then $S_{x}=P_{x}\setminus Q_{x}$ is countable, hence meager, so $Q_{x}$ is
comeager as well and $x\notin P^{\ast }\setminus Q^{\ast }$. Both $P^{\ast }$
and $Q^{\ast }$ belong to $\mathbf{\Pi}^0_\eta(E_{\xi })$, so $N\in D(\mathbf{
\Pi}_{\eta }^{0})(E_{\xi })$. This proves (b).

We have avoided any appeal to the implication “$N\in \mathbf{
\Sigma}^0_3(E_{\xi })$ implies $N\in D(\mathbf{\Pi}_{2}^{0})(E_{\xi })$
” for Polish subgroups, asserted in Lemma 6.5 of {cite}`LupiniJEMS2026`. That implication is false: a counterexample, an
operator range that is $\mathbf{\Sigma}_{3}^{0}$ but not $\mathbf{\Pi}
_{3}^{0}$ in $\ell _{2}$, is given in Corollary 29 of {cite}`LupiniErratum2026`,
whose valid $\mathbf{\Delta}_{3}^{0}$ replacement for the subgroup assertion
of Lemma 6.5 requires the additional hypothesis $N\in \mathbf{\Pi}
_{3}^{0}(E_{\xi })$, which is not available here.

For (c), put $O=C\cap N$. If $N$ belongs to $\mathbf{\Sigma}^0_\eta(E)$,
then $O$ belongs to that class relative to $C$. Assumption (3), closedness
of $q(C)$, and the fact that $q|_C$ is a homeomorphism show that $q(O)$
belongs to $\mathbf{\Sigma}^0_\eta(F)$. Since $q(O)$ contains an intrinsic
identity neighbourhood in the separable group $M$, countably many translates
cover $M$, and therefore $M\in\mathbf{\Sigma}^0_\eta(F)$. The same argument
sends $D(\mathbf{\Pi}^0_\eta)$ into $D(\mathbf{\Pi}^0_\eta)\subseteq\mathbf{
\Sigma}^0_{\eta+1}$ and proves the second implication.
:::

We can now state the comparison in the ordinal scale fixed above.
The assumption that both lengths are at least $1$ is essential here: below
the first uniform stage, integral degree and logarithm obstructions may
contribute, as explained in [](#sec-gcl-exponentiation); the
endpoint analysis is carried out in [](#sec-gcl-endpoint-refinements).

:::{prf:theorem} Preliminary projected real–circle comparison, Theorem 3.17 of {cite}`LupiniGroupoidLength2026`
:label: thm-gcl-groupoid-real-circle-comparison

Let $G$ be a locally compact
Polish groupoid with compact unit space, and put

$$
\rho=\overline{\ell} _{\mathrm{b}}^{1}(G;\mathbb{R}),\qquad \tau=\overline{\ell} ^{1}(G;\mathbb{T}
).
$$

Suppose that $\rho\geq1$ and $\tau\geq1$. Let $\alpha<\omega _{1}$ and let $\lambda<\omega _{1}$ be either zero or a limit ordinal. Then:

1. $\rho\leq\tau$;
2.

   $$
   \rho\in[\alpha,\alpha+1)\quad\Longleftrightarrow\quad
   \tau\in[\alpha,\alpha+1);
   $$
3. $\tau=\alpha$ implies $\rho=\alpha$, while $\rho=\alpha$ implies

   $$
   \tau\in\{\alpha,\alpha+\tfrac12,\alpha+\tfrac12+\varepsilon\};
   $$
4. $\tau=\alpha+\tfrac12$ implies

   $$
   \rho\in\{\alpha,\alpha+\tfrac12\},
   $$

   while $\rho=\alpha+\tfrac12$ implies

   $$
   \tau\in\{\alpha+\tfrac12,\alpha+\tfrac12+\varepsilon\};
   $$
5. if $\rho=\lambda+\tfrac12$, then $\tau=\lambda+\tfrac12$;
6. if $\rho=\alpha+\tfrac12+\varepsilon$, then $\tau=\alpha+\tfrac12+
   \varepsilon$, while $\tau=\alpha+\tfrac12+\varepsilon$ implies

   $$
   \rho\in\{\alpha,\alpha+\tfrac12,\alpha+\tfrac12+\varepsilon\}.
   $$

Only clauses whose displayed values are at least $1$ are nonvacuous under
the standing hypothesis. The comparison in
[](#sec-gcl-scale-comparison) strengthens these preliminary bounds
and recovers the projected value-pair statement as a corollary.
:::

:::{prf:proof}
The covering groups $E,F$ and the intrinsic denominator groups $N,M$ are
all abelian Polish groups, hence all four are TSI as required in
{prf:ref}`lem-gcl-abstract-exponential-comparison`; the quotient objects are
not being given TSI topologies. The real pair has a separable Banach cover.
For $t\in\mathbb{R}$ write $m_t(x)=tx$. If $t\neq0$, then $m_t$ is an automorphism of the pair $(E,N)$ with inverse $m_{1/t}$; the map $m_0$ is constant. Functoriality of the Solecki
construction therefore gives, for every $\xi<\omega_1$,

$$
m_t(E_\xi)\subseteq E_\xi, \qquad E_\xi=s_\xi^N(E),
$$

with equality when $t\neq0$, and makes every $m_t|_{E_\xi}$ continuous for
the canonical Polish topology. Thus $E_\xi$ is algebraically a real vector
subspace.

We verify joint continuity. The canonical inclusion $E_\xi\to E$ is a
continuous injection between Polish spaces, so the Lusin–Souslin theorem
identifies the canonical Borel structure of $E_\xi$ with the Borel structure
inherited from $E$. Hence, for every $x\in E_\xi$, the orbit map

$$
\mathbb{R}\longrightarrow E_\xi, \qquad t\longmapsto tx,
$$

is Borel, because its composition with $E_\xi\to E$ is continuous. It is an
additive homomorphism, so automatic continuity of Borel homomorphisms
between Polish groups makes it continuous.

It remains to pass from separate to joint continuity. Fix an identity
neighbourhood $U$ in $E_\xi$ and choose a closed identity neighbourhood $W$
such that $W-W\subseteq U$. Set

$$
P=\bigcap_{r\in\mathbb{Q}\cap[-1,1]}m_r^{-1}(W).
$$

The set $P$ is closed. Continuity of the orbit maps and closedness of $W$
give

$$
P=\{x\in E_\xi:tx\in W\text{ for every }|t|\leq1\}.
$$

For each $x\in E_\xi$, continuity of $t\mapsto tx$ at zero yields an $n\geq1$
such that $x/n\in P$. Therefore

$$
E_\xi=\bigcup_{n\geq1}m_n(P).
$$

Since every $m_n$ is a homeomorphism, the Baire theorem implies that $P$ has
nonempty interior. Thus $P-P$ contains an identity neighbourhood $V$, and

$$
[-1,1]V\subseteq W-W\subseteq U.
$$

After rescaling $V$, the same conclusion holds with any bounded interval in
place of $[-1,1]$. To prove continuity at $(t_0,x_0)$, let $O$ be an
identity neighbourhood and choose an identity neighbourhood $U$ with $U+U\subseteq O$. Apply the preceding conclusion to a bounded interval
containing a neighbourhood of $t_0$ to obtain an identity neighbourhood $V$
such that $tV\subseteq U$ for every $t$ in that interval. Continuity of the
orbit map of $x_0$ gives a neighbourhood $J$ of $t_0$, contained in that
interval, such that $(t-t_0)x_0\in U$ for $t\in J$. Now

$$
tx-t_0x_0=t(x-x_0)+(t-t_0)x_0,
$$

so $(t,x)\in J\times(x_0+V)$ implies $tx-t_0x_0\in U+U\subseteq O$. Hence
scalar multiplication $\mathbb{R}\times E_\xi\to E_\xi$ is jointly
continuous for every $\xi$.

For later reference write

$$
 \Vert b\Vert_N=\inf\{\Vert f\Vert_\infty:\partial f=b\},
$$

and give $M$ the compatible complete quotient metric

$$
 d_M(\partial^\times u,\partial^\times v)
 =\inf\{\Vert u\overline v h-1\Vert_\infty:h\in I_{\mathbb T}\}.
$$

The normalised TSI hypothesis of
Definition 4.1 of {cite}`LupiniDerivationLength2026` is witnessed on the real
cover by

$$
 \varrho_0(c,c')=\min\{\tfrac12\Vert c-c'\Vert_\infty,1\},\qquad
 \varrho_\infty(b,b')=\min\{\Vert b-b'\Vert_N,1\},
$$

and on the circle cover by

$$
 \varrho_0(u,v)
 =\min\{\tfrac12\Vert u\overline v-1\Vert_\infty,1\},\qquad
 \varrho_\infty(w,w')=\min\{d_M(w,w'),1\}.
$$

These metrics are compatible, complete, two-sided invariant, and bounded by
$1$. On $N$ one has $\Vert b\Vert_\infty\leq2\Vert b\Vert_N$, and on $M$
one has $\Vert w\overline{w'}-1\Vert_\infty\leq2d_M(w,w')$; hence
$\varrho_0\leq\varrho_\infty$ on each denominator. Conjugation is trivial
because the groups are abelian. Thus both covers satisfy the normalised TSI
hypothesis used by the local-comparison theorem.

The map $q$ is a pseudomorphism in the sense of Definition 4.8 of {cite}`LupiniDerivationLength2026`. Indeed, $q(N)\subseteq M$ and

$$
\|q(c)-q(c^{\prime })\|_\infty\leq\|c-c^{\prime }\|_\infty.
$$

If $b=\partial f$, then

$$
d_M(q(b),1)\leq\|\exp_i(f)-1\|_\infty\leq\|f\|_\infty.
$$

Taking the infimum over all primitives proves the intrinsic continuity of $q|_N$. In Definition 4.8 of the cited paper take $W=E$, $U=N$, and
correction term $\kappa(b,x)=q(b)$. Then $q(b+x)=\kappa(b,x)q(x)$, and the
estimate proves the required uniformity in $b$, independently of $x$. The
local-comparison theorem (Proposition 4.9 of {cite}`LupiniDerivationLength2026`)
gives condition (1) of {prf:ref}`lem-gcl-abstract-exponential-comparison`.
Condition (2) is {prf:ref}`lem-gcl-groupoid-radial-rigidity`, and condition (3)
follows from {prf:ref}`lem-gcl-groupoid-local-exponential-comparison`, with $C=C_s$ for any $0<s<\pi$.

By {prf:ref}`prop-gcl-first-uniform-solecki-subgroups` and the shift identity
{eq}`eq-gcl-phantom-shift`, the hypotheses $\rho,\tau\geq1$ give

$$
\rho=1+\overline{\ell}_{\mathrm{Ph}}(E/N),\qquad \tau=1+\overline{\ell}_{\mathrm{Ph}}(F/M).
$$ (eq-gcl-real-circle-first-stage-shift)

{prf:ref}`lem-gcl-abstract-exponential-comparison`(a)–(b) gives all the upper
bounds from the circle pair to the real pair, while part (c) gives the
reverse bounds and accounts for the only possible one-step increase of the
terminal Borel class. Substitution in the phantom-length/Borel-class
dictionary (Amended Theorem 6.1 of {cite}`LupiniErratum2026`),
recorded in the form used here as Theorem 2.3 of {cite}`LupiniDerivationLength2026`,
gives precisely items (1)–(6). This final bookkeeping parallels
(Lemma 9.16, Proposition 9.28, and
Theorem 9.29 of {cite}`LupiniDerivationLength2026`); the preceding lemma directly verifies
every hypothesis needed in that argument. The ambiguity introduced by the
amended classification, namely the additive alternative in case (2d) of
Amended Theorem 6.1 of {cite}`LupiniErratum2026`, does not affect this
bookkeeping: on the projected scale
$\pi _{\mathrm{c}}(\omega _{1}^{\mathrm{Ph}})$ used in this theorem the
classes $\Gamma
_{\alpha +1/2}$ and $\Gamma _{\alpha +1/2+\varepsilon }$ coincide at every
successor index $\alpha$.
:::

(sec-gcl-endpoint-refinements)=
### Endpoint and low-value refinements

The preceding comparison starts at the first uniform stage. The results of
this subsection supply the missing endpoint information: a description of
the first residual circle Solecki subgroup by real data, the equivalence of
the two uniform closed-range conditions, the zero–half equivalence below
the first uniform stage, and the exclusion of nonzero limit values.
Throughout this subsection we keep the uniform Solecki subspace $\operatorname{Ph}
^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ and the uniform Solecki subgroup $\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})$ of
{prf:ref}`prop-gcl-first-uniform-solecki-subgroups`.

:::{prf:lemma} Degree decomposition, Lemma 3.18 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-value-degree-decomposition

Let $G$ be a locally compact Polish
groupoid with compact unit space $X$. There are $w_{k}\in C(X,\mathbb{T})$, $k\in \mathbb{N}$, such that

$$
B^{1}(G;\mathbb{T})=\bigcup_{k\in \mathbb{N}}\partial ^{\times }w_{k}\cdot
\exp _{i}(B_{\mathrm{b}}^{1}(G;\mathbb{R})).
$$ (eq-gcl-value-degree-decomposition)

If $\check{\mathrm{H}}^{1}(X;\mathbb{Z})$ is finite, only finitely many
distinct representatives $w_k$ are needed, and if $\check{\mathrm{H}}^{1}(X;
\mathbb{Z})=0$ one can take $w_k\equiv1$.
:::

:::{prf:proof}
By {eq}`eq-gcl-bruschlinsky-identification`, $\exp_i C(X,\mathbb{R})$ is an
open subgroup of $C(X,\mathbb{T})$ whose index is the cardinality of the
countable group $\check{\mathrm{H}}^{1}(X;\mathbb{Z})$. Choose one $w_k$
from each coset. Every $u\in C(X,\mathbb{T})$ has the form $u=w_k\exp_i(f)$
with $f\in C(X,\mathbb{R})$, and $\partial ^{\times }u=\partial ^{\times
}w_{k}\cdot \exp _{i}(\partial f)$; conversely every element of the
right-hand side of {eq}`eq-gcl-value-degree-decomposition` is of this form.
:::

:::{prf:theorem} Theorem 3.19 of {cite}`LupiniGroupoidLength2026`
:label: thm-gcl-value-stage-one-exponential-formula

Let $G$ be a locally compact
Polish groupoid with compact unit space $X=G^{(0)}$. For $\eta >0$ put

$$
\mathcal{B}_{\eta }=\{f\in C(X,\mathbb{R}):\Vert f\Vert _{\infty }\leq \eta
\},
$$

and define the first residual Solecki subspace and subgroup

$$
S_{\mathbb{R}}=s_{1}^{B_{\mathrm{b}}^{1}(G;\mathbb{R})}(\operatorname{Ph}^{0}Z_{
\mathrm{b}}^{1}(G;\mathbb{R})),\qquad S_{\mathbb{T}}=s_{1}^{B^{1}(G;\mathbb{T
})}(\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})).
$$

With the representatives $w_{k}$ from {prf:ref}`lem-gcl-value-degree-decomposition`, one has

$$
\begin{split}
S_{\mathbb{T}}& =\bigcap_{0<\eta <\pi /2}B^{1}(G;\mathbb{T})\mathbin{\cdot}
\exp _{i}\left( \overline{\partial \mathcal{B}_{\eta }}^{\,\operatorname{Ph}^{0}Z_{
\mathrm{b}}^{1}(G;\mathbb{R})}\right) \\
& =\bigcap_{0<\eta <\pi /2}\ \bigcup_{k\in \mathbb{N}}\partial ^{\times
}w_{k}\mathbin{\cdot}\exp _{i}\left( B_{\mathrm{b}}^{1}(G;\mathbb{R})+
\overline{\partial \mathcal{B}_{\eta }}^{\,\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})}\right) ,
\end{split}
$$ (eq-gcl-value-stage-one-exponential-formula)

where the displayed closures are taken in the uniform topology.
Consequently,

$$
B^{1}(G;\mathbb{T})\mathbin{\cdot}\exp _{i}(S_{\mathbb{R}})\subseteq S_{
\mathbb{T}}.
$$ (eq-gcl-value-stage-one-exponential-inclusion)
:::

:::{prf:proof}
For $\delta>0$ put
$\mathcal{U}_{\delta }=\{u\in C(X,\mathbb{T}):\Vert u-1\Vert _{\infty
}<\delta \}$. The sets $\partial\mathcal{B}_\eta$ and $\partial^\times\mathcal{U}_\delta$ form neighbourhood bases at the identity
for the two intrinsic coboundary topologies. The first-Solecki formula,
applied inside the uniform Solecki subspace and subgroup, therefore gives

$$
\begin{split}
S_{\mathbb{R}} &=\bigcap_{\eta>0} \left(B_{\mathrm{b}}^{1}(G;\mathbb{R})+
\overline{\partial\mathcal{B}_\eta}^{\,\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})}\right), \\
S_{\mathbb{T}} &=\bigcap_{\delta>0} B^{1}(G;\mathbb{T})\mathbin{\cdot}
\overline{\partial^\times\mathcal{U}_\delta}^{\,\operatorname{Ph}^{1}Z^{1}(G;\mathbb{
T})}.
\end{split}
$$ (eq-gcl-value-first-residual-solecki-formulas)

The two families of intrinsic balls interleave under exponentiation. Indeed,
if $0<\delta\leq1$ and $u\in\mathcal{U}_\delta$, then the principal argument
$f=\operatorname{Arg}(u)$ is continuous and satisfies

$$
\|f\|_\infty\leq\frac{\pi\delta}{2}, \qquad \partial^\times
u=\exp_i(\partial f).
$$

Thus

$$
\partial^\times\mathcal{U}_\delta \subseteq \exp_i\left(\partial\mathcal{B}
_{\pi\delta/2}\right).
$$

Conversely, $|\exp_i(t)-1|\leq|t|$ gives

$$
\exp_i(\partial\mathcal{B}_\eta) \subseteq\partial^\times\mathcal{U}
_{2\eta}\qquad(\eta>0),
$$

since $\Vert \exp _{i}(f)-1\Vert _{\infty }\leq \Vert f\Vert _{\infty }\leq
\eta <2\eta$ for $f\in \mathcal{B}_{\eta }$. The two families are therefore
cofinal in one another.

For $0<\eta<\pi/2$ one has $\partial\mathcal{B}_\eta\subseteq \{c\in \operatorname{Ph
}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R}):\|c\|_\infty\leq2\eta\}$. {prf:ref}`lem-gcl-groupoid-local-exponential-comparison`, applied with $s=2\eta<\pi$,
therefore yields

$$
\overline{\exp_i(\partial\mathcal{B}_\eta)}^{\,\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T
})} = \exp_i\left( \overline{\partial\mathcal{B}_\eta}^{\,\operatorname{Ph}^{0}Z_{
\mathrm{b}}^{1}(G;\mathbb{R})} \right).
$$ (eq-gcl-value-stage-one-ball-closure-correspondence)

Indeed, exponentiation is a homeomorphism on that closed $2\eta$-ball onto a
closed subset of $\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})$. The interleaving,
together with {eq}`eq-gcl-value-first-residual-solecki-formulas` and
{eq}`eq-gcl-value-stage-one-ball-closure-correspondence`, gives the first
equality in {eq}`eq-gcl-value-stage-one-exponential-formula`.

The degree decomposition

$$
B^{1}(G;\mathbb{T})=\bigcup_{k\in\mathbb{N}} \partial^\times w_k
\mathbin{\cdot}\exp_i(B_{\mathrm{b}}^{1}(G;\mathbb{R}))
$$

from {prf:ref}`lem-gcl-value-degree-decomposition` gives the second equality.
Finally, if $c\in S_{\mathbb{R}}$, then for every $\eta>0$,

$$
c\in B_{\mathrm{b}}^{1}(G;\mathbb{R})+ \overline{\partial\mathcal{B}_\eta}
^{\,\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})}.
$$

The first equality in {eq}`eq-gcl-value-stage-one-exponential-formula` implies
$\exp_i(c)\in S_{\mathbb{T}}$. Since $S_{\mathbb{T}}$ is a subgroup
containing $B^{1}(G;\mathbb{T})$, this proves
{eq}`eq-gcl-value-stage-one-exponential-inclusion`.
:::

:::{prf:remark}
:label: rem-gcl-value-stage-one-obstructions

Formula
{eq}`eq-gcl-value-stage-one-exponential-formula` describes the first residual
circle Solecki subgroup by real data, but it does not give the reverse
inclusion in {eq}`eq-gcl-value-stage-one-exponential-inclusion`. More
precisely, fix $\sigma \in S_{\mathbb{T}}$ and a sequence $\eta
_{m}\downarrow 0$, with $\eta _{m}<\pi /2$. The formula supplies $k_{m}\in
\mathbb{N}$ and

$$
c_{m}\in B_{\mathrm{b}}^{1}(G;\mathbb{R})+\overline{\partial \mathcal{B}
_{\eta _{m}}}^{\,\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})}
$$

such that

$$
\sigma =\partial ^{\times }w_{k_{m}}\mathbin{\cdot}\exp _{i}(c_{m})\qquad
(m\in \mathbb{N}).
$$

If some value $k$ occurs on an infinite set $S$ and $c_{m}-c_{m^{\prime
}}\in B_{\mathrm{b}}^{1}(G;\mathbb{R})$ for all $m,m^{\prime }\in S$, then,
fixing $m_{0}\in S$, the first formula in
{eq}`eq-gcl-value-first-residual-solecki-formulas` gives $c_{m_{0}}\in S_{
\mathbb{R}}$ and hence $\sigma \in B^{1}(G;\mathbb{T})\mathbin{\cdot}\exp
_{i}(S_{\mathbb{R}})$. Consequently, if $\sigma$ does not belong to this
latter group, every system of witnesses has either no coherently recurring
degree *(degree escape)*, or a recurring degree for which some
difference $c_{m}-c_{m^{\prime }}$ does not belong to $B_{\mathrm{b}}^{1}(G;
\mathbb{R})$. In the second case $\exp _{i}(c_{m}-c_{m^{\prime }})=1$, so
this difference is a non-coboundary $2\pi \mathbb{Z}$-valued cocycle; this
is the *integral-drift* obstruction. These are obstructions to the
displayed identity of residual subgroups, which is stronger than equality
of lengths. At a terminal successor stage,
{prf:ref}`lem-gcl-groupoid-terminal-separation` handles all cocycles whose
exponentials are circle coboundaries, without choosing a recurring degree;
this suffices for the numerical equality proved below.
:::

:::{prf:corollary} Corollary 3.21 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-value-stage-one-equality-no-obstructions

Let $G$ be a locally
compact Polish groupoid with compact unit space $X=G^{(0)}$. Retain the
notation of {prf:ref}`thm-gcl-value-stage-one-exponential-formula`. Suppose
that $\check{\mathrm{H}}^{1}(X;\mathbb{Z})$ is finite and that

$$
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\cap Z_{\mathrm{b}}^{1}(G;2\pi
\mathbb{Z})\subseteq B_{\mathrm{b}}^{1}(G;\mathbb{R}),
$$ (eq-gcl-value-no-integral-infinitesimals-stage-one)

that is, that every $2\pi\mathbb{Z}$-valued bounded cocycle that is a
uniform limit of real coboundaries is itself a real coboundary. Then

$$
S_{\mathbb{T}}=B^{1}(G;\mathbb{T})\mathbin{\cdot}\exp _{i}(S_{\mathbb{R}}).
$$ (eq-gcl-value-stage-one-exponential-equality)
:::

:::{prf:proof}
By the Bruschlinsky identification {eq}`eq-gcl-bruschlinsky-identification`,
the degree representatives in {prf:ref}`lem-gcl-value-degree-decomposition` may
be chosen from a finite list. Fix $\sigma\in S_{\mathbb{T}}$ and a sequence $\eta_m\downarrow0$ with $\eta_m<\pi/2$. As in {prf:ref}`rem-gcl-value-stage-one-obstructions`, choose a degree representative $w_{k_m}$
and

$$
c_m\in B_{\mathrm{b}}^{1}(G;\mathbb{R})+ \overline{\partial\mathcal{B}
_{\eta_m}}^{\,\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})}
$$

such that

$$
\sigma=\partial^\times w_{k_m}\mathbin{\cdot}\exp_i(c_m).
$$

After passing to an infinite subsequence, the degree representative is
constant. Hence, for any two indices $m,m^{\prime }$ in that subsequence,

$$
\exp_i(c_m-c_{m^{\prime }})=1.
$$

Thus $c_m-c_{m^{\prime }}$ belongs to $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})\cap Z_{\mathrm{b}}^1(G;2\pi\mathbb{Z})$, and therefore to $B_{
\mathrm{b}}^{1}(G;\mathbb{R})$ by
{eq}`eq-gcl-value-no-integral-infinitesimals-stage-one`. Fixing one index $m_0$
in the subsequence and using $\eta_m\downarrow0$ now gives

$$
c_{m_0}\in\bigcap_{\eta>0} \left(B_{\mathrm{b}}^{1}(G;\mathbb{R})+ \overline{
\partial\mathcal{B}_\eta}^{\,\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R}
)}\right) =S_{\mathbb{R}}.
$$

Thus $\sigma\in B^{1}(G;\mathbb{T})\cdot\exp_i(S_{\mathbb{R}})$. The reverse
inclusion is {eq}`eq-gcl-value-stage-one-exponential-inclusion`.
:::

:::{prf:theorem} Theorem 3.22 of {cite}`LupiniGroupoidLength2026`
:label: thm-gcl-value-uniform-closed-range

Let $G$ be a locally compact Polish
groupoid with compact unit space $X=G^{(0)}$. Then

$$
B_{\mathrm{b}}^{1}(G;\mathbb{R})\text{ is uniformly closed}\quad
\Longleftrightarrow \quad B^{1}(G;\mathbb{T})\text{ is uniformly closed}.
$$ (eq-gcl-value-uniform-closed-range)

Equivalently,

$$
\overline{\ell} _{\mathrm{b}}^{1}(G;\mathbb{R})\leq 1\quad \Longleftrightarrow \quad
\overline{\ell} ^{1}(G;\mathbb{T})\leq 1.
$$ (eq-gcl-value-level-one-equivalence)
:::

:::{prf:proof}
Suppose first that $B_{\mathrm{b}}^{1}(G;\mathbb{R})$ is uniformly closed.
The induced continuous linear bijection

$$
C(X,\mathbb{R})/I_{\mathbb{R}}\longrightarrow B_{\mathrm{b}}^{1}(G;\mathbb{R}
)
$$

is then an isomorphism of Banach spaces. The open mapping theorem gives $K\geq1$ such that

$$
\inf_{a\in I_{\mathbb{R}}}\|f-a\|_\infty \leq K\|\partial
f\|_\infty\qquad(f\in C(X,\mathbb{R})).
$$

Choose $C>K$. By the definition of the quotient norm, for every $f\in C(X,
\mathbb{R})$ there is $a\in I_{\mathbb{R}}$ with

$$
\|f-a\|_\infty\leq C\|\partial f\|_\infty.
$$ (eq-gcl-value-real-closed-range-estimate)

When $\partial f=0$, take $a=f$.

Let $u\in C(X,\mathbb{T})$ and put $\delta=\|\partial ^{\times }u-1\|_\infty$
. Applying {eq}`eq-gcl-value-real-closed-range-estimate` to the real and
imaginary parts of $u$, choose $a,b\in I_{\mathbb{R}}$ so that, for $z=a+ib$
,

$$
\|z-u\|_\infty\leq\sqrt2C\delta.
$$

If $\delta<(2\sqrt2C)^{-1}$, then $|z|\geq\tfrac12$, the function $h=z/|z|$
belongs to $I_{\mathbb{T}}$, and

$$
\|u-h\|_\infty\leq2\sqrt2C\|\partial ^{\times }u-1\|_\infty.
$$ (eq-gcl-value-circle-invariant-normalization)

Now let $\partial ^{\times }u_n$ converge uniformly. After passing to a
subsequence, its successive differences have summable norms small enough for
{eq}`eq-gcl-value-circle-invariant-normalization`. Applying that estimate to $u_{n+1}\overline{u_n}$ and multiplying $u_n$ by suitable invariant functions
gives uniformly Cauchy representatives. Their uniform limit is a continuous
transfer function for the limiting coboundary. Hence $B^{1}(G;\mathbb{T})$
is uniformly closed.

Conversely, suppose that $B^{1}(G;\mathbb{T})$ is uniformly closed and take $c\in \operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$. For every $t\in \mathbb{
R}$, $tc$ is a uniform limit of real coboundaries, so $\exp_i(tc)$ is a
uniform limit of circle coboundaries and therefore belongs to $B^{1}(G;
\mathbb{T})$. {prf:ref}`lem-gcl-groupoid-radial-rigidity` gives $c\in B_{
\mathrm{b}}^{1}(G;\mathbb{R})$. Thus $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})=B_{\mathrm{b}}^{1}(G;\mathbb{R})$, that is, $B_{\mathrm{b}
}^{1}(G;\mathbb{R})$ is uniformly closed.

For {eq}`eq-gcl-value-level-one-equivalence`, note that $\overline{\ell} _{\mathrm{b}
}^{1}(G;\mathbb{R})$ is either $0$ or at least $1$ by
{prf:ref}`def-la-bounded-cohomological-length`, and that it is $0$ or
$1$ exactly when $H_{\mathrm{b}}^{1}(G;\mathbb{R})=0$ or $\operatorname{Ph}^{0}H_{
\mathrm{b}}^{1}(G;\mathbb{R})=0$, that is, exactly when $B_{\mathrm{b}
}^{1}(G;\mathbb{R})$ is uniformly closed. On the circle side, $\overline{\ell} ^{1}(G;
\mathbb{T})\leq 1$ means, since $\theta$ preserves the interval $[0,1]$,
that the Borel length of $H^{1}(G;\mathbb{T})$ is at most $1$, that is, that
$B^{1}(G;\mathbb{T})$ is $\mathbf{\Pi }_{3}^{0}$ in $Z^{1}(G;\mathbb{T})$;
equivalently, the first Solecki subgroup $\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})$
equals $B^{1}(G;\mathbb{T})$, because the first Solecki subgroup is the
smallest $\mathbf{\Pi }_{3}^{0}$ Polish subgroup containing $B^{1}(G;\mathbb{
T})$ (Lemma 2.3 of {cite}`Solecki1999`). By
{prf:ref}`prop-gcl-first-uniform-solecki-subgroups`, this says that $B^{1}(G;\mathbb{T})$
is uniformly closed.
:::

:::{prf:proposition} Zero–half equivalence, Proposition 3.23 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-value-zero-half-equivalence

Let $G$ be a locally compact Polish
groupoid with compact unit space $X=G^{(0)}$. The following are equivalent:

1. $H_{\mathrm{b}}^{1}(G;\mathbb{R})=0$, that is, $\overline{\ell} _{\mathrm{b}
   }^{1}(G;\mathbb{R})=0$;
2. $B^{1}(G;\mathbb{R})$ is $\mathbf{\Sigma }_{2}^{0}$ in $Z^{1}(G;
   \mathbb{R})$ for the compact-open topology, that is, $\overline{\ell} ^{1}(G;\mathbb{R}
   )\leq \tfrac{1}{2}$;
3. $B^{1}(G;\mathbb{T})$ is $\mathbf{\Sigma }_{2}^{0}$ in $Z^{1}(G;
   \mathbb{T})$ for the compact-open topology, that is, $\overline{\ell} ^{1}(G;\mathbb{T}
   )\leq \tfrac{1}{2}$.

When these conditions hold, $\overline{\ell} ^{1}(G;\mathbb{R})=\overline{\ell} ^{1}(G;\mathbb{T}
)\in \{0,\tfrac{1}{2}\}$; when they fail, $\overline{\ell} ^{1}(G;\mathbb{R})$ and $\overline{\ell} ^{1}(G;\mathbb{T})$ are both at least $\tfrac{1}{2}+\varepsilon$. In
particular,

$$
\overline{\ell} _{\mathrm{b}}^{1}(G;\mathbb{R})=0\quad \Longleftrightarrow \quad \overline{\ell}
^{1}(G;\mathbb{R})\leq \tfrac{1}{2}\quad \Longleftrightarrow \quad \overline{\ell}
^{1}(G;\mathbb{T})\leq \tfrac{1}{2}.
$$ (eq-gcl-value-zero-half-equivalence)
:::

:::{prf:proof}
The parenthetical reformulations in (2) and (3) hold because a phantom
length at most $\tfrac{1}{2}$ is the same as a Borel length at most $\tfrac{1
}{2}$, no collapse occurring at base $0$ in {prf:ref}`lem-gcl-phantom-vs-delta`
, and $\Gamma _{0}\cup \Gamma _{1/2}=\mathbf{\Pi }_{1}^{0}\cup \mathbf{
\Sigma }_{2}^{0}=\mathbf{\Sigma }_{2}^{0}$.

(1)$\Rightarrow$(2) Since the unit space is compact, every real coboundary
is bounded, so (1) gives

$$
B^{1}(G;\mathbb{R})=Z_{\mathrm{b}}^{1}(G;\mathbb{R})=\operatorname{Ph}^{0}Z_{\mathrm{
b}}^{1}(G;\mathbb{R}).
$$

For $r>0$ put

$$
\mathcal{Z}_{r}:=\{c\in Z_{\mathrm{b}}^{1}(G;\mathbb{R}):\|c\|_\infty\leq
r\}.
$$

Each $\mathcal{Z}_{r}$ is compact-open closed in $Z^{1}(G;\mathbb{R})$,
since

$$
\mathcal{Z}_{r}=\bigcap_{\gamma\in G} \{c\in Z^{1}(G;\mathbb{R}
):|c(\gamma)|\leq r\},
$$

and evaluation at every $\gamma$ is compact-open continuous. Hence

$$
B^{1}(G;\mathbb{R})=\bigcup_{n\geq1}\mathcal{Z}_{n}
$$

is $\mathbf{\Sigma}^0_2$ in $Z^{1}(G;\mathbb{R})$.

(1)$\Rightarrow$(3) The group $B^{1}(G;\mathbb{R})$ is separable for the
uniform norm. Fix $0<s<\pi$ and choose a uniformly dense sequence $(c_j)$ in
$B^{1}(G;\mathbb{R})$. Since $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R}
)=Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ here, the set $C_{s}$ of {prf:ref}`lem-gcl-groupoid-local-exponential-comparison` is $C_{s}=\mathcal{Z}
_{s}\subseteq B^{1}(G;\mathbb{R})$, and $B^{1}(G;\mathbb{R}
)=\bigcup_j(c_j+C_s)$. The set $C_s$ is compact-open closed in $Z^{1}(G;
\mathbb{R})$, and exponentiation maps it homeomorphically onto a
compact-open closed subset of $Z^{1}(G;\mathbb{T})$: the principal argument
on the arc with arguments in $[-s,s]$ is a compact-open continuous inverse,
and a compact-open limit of elements of $\exp _{i}(C_{s})$ has a principal
logarithm which is the compact-open limit of the corresponding elements of $C_{s}$, hence lies in $\exp _{i}(C_{s})$. With the representatives $w_{k}$
of {prf:ref}`lem-gcl-value-degree-decomposition`,
{eq}`eq-gcl-value-degree-decomposition` gives

$$
B^{1}(G;\mathbb{T})=\bigcup_{j,k} \partial^\times
w_k\cdot\exp_i(c_j)\cdot\exp_i(C_s),
$$

so the circle coboundary group is also $\mathbf{\Sigma}^0_2$.

(3)$\Rightarrow$(1) Write $B^{1}(G;\mathbb{T})=\bigcup_{n}P_{n}$ with every
$P_{n}$ compact-open closed in $Z^{1}(G;\mathbb{T})$. The inclusion of $B^{1}(G;\mathbb{T})$, with its intrinsic Polish topology, into $Z^{1}(G;
\mathbb{T})$ is continuous, so each $P_{n}$ is intrinsically closed, and the
Baire category theorem provides $n$ and a nonempty intrinsically open $W\subseteq P_{n}$. Translating by an element of $W$, we obtain an intrinsic
identity neighbourhood $V$ of $B^{1}(G;\mathbb{T})$ that is compact-open
closed in $Z^{1}(G;\mathbb{T})$. For
$\mathcal{U}_{\delta }=\{u\in C(X,\mathbb T):\|u-1\|_\infty<\delta\}$,
choose $\delta >0$ such that
$\partial^{\times }\mathcal{U}_{\delta }\subseteq V$.

Let $c\in Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ be nonzero and put $t_{0}=\delta
/\Vert c\Vert _{\infty }$. For $0<t\leq t_{0}$, the bounded approximation
claim {eq}`eq-gcl-bounded-cocycle-compact-open-approximation`, applied to $tc$
, places $tc$ in the compact-open closure of $\partial \{f\in C(X,\mathbb{R}
):\Vert f\Vert _{\infty }\leq \delta /2\}$. Since $\exp _{i}:Z^{1}(G;\mathbb{
R})\rightarrow Z^{1}(G;\mathbb{T})$ is a continuous homomorphism for the
compact-open topologies and $\Vert \exp _{i}(f)-1\Vert _{\infty }\leq \Vert
f\Vert _{\infty }$, we obtain

$$
\exp _{i}(tc)\in \overline{\partial ^{\times }\exp _{i}\{f:\Vert f\Vert
_{\infty }\leq \delta /2\}}^{\,Z^{1}(G;\mathbb{T})}\subseteq \overline{
\partial ^{\times }\mathcal{U}_{\delta }}^{\,Z^{1}(G;\mathbb{T})}\subseteq
V\subseteq B^{1}(G;\mathbb{T}).
$$

Thus $\exp _{i}(tc)\in B^{1}(G;\mathbb{T})$ for uncountably many $t$, and
{prf:ref}`lem-gcl-groupoid-radial-rigidity` gives $c\in B_{\mathrm{b}}^{1}(G;
\mathbb{R})$. Hence $H_{\mathrm{b}}^{1}(G;\mathbb{R})=0$.

(2)$\Rightarrow$(1) If $B^{1}(G;\mathbb{R})$ is $\mathbf{\Sigma }_{2}^{0}$
in $Z^{1}(G;\mathbb{R})$, the same Baire argument gives $\delta >0$ such
that the compact-open closure of $\partial \{f:\Vert f\Vert _{\infty }\leq
\delta \}$ is contained in $B^{1}(G;\mathbb{R})$. By
{eq}`eq-gcl-bounded-cocycle-compact-open-approximation`, this closure contains
every $c\in Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ with $\Vert c\Vert _{\infty
}\leq 2\delta$. Since $B^{1}(G;\mathbb{R})$ is a vector space, rescaling
gives $Z_{\mathrm{b}}^{1}(G;\mathbb{R})=B_{\mathrm{b}}^{1}(G;\mathbb{R})$,
and again $H_{\mathrm{b}}^{1}(G;\mathbb{R})=0$.

The remaining assertions follow. If (1)–(3) hold, both compact-open lengths
belong to $\{0,\tfrac{1}{2}\}$, and they vanish simultaneously by {prf:ref}`thm-gcl-compact-open-real-closed-range`, so they are equal. If (1)–(3)
fail, then neither length is at most $\tfrac{1}{2}$, and the values of $\omega _{1}^{\mathrm{Ph}}$ that are not at most $\tfrac{1}{2}$ are those at
least $\tfrac{1}{2}+\varepsilon$.
:::

:::{prf:proposition} LogicArtificialis, Proposition 3.23 of {cite}`LupiniGroupoidLength2026`
:label: prop-la-gcl-zero-half

Let $G$ be a locally compact Polish groupoid with compact unit space. The
following are equivalent (Proposition 3.23 of {cite}`LupiniGroupoidLength2026`):

1. $H^1_{\mathrm b}(G;\mathbb{R})=0$, that is, $\ell^1_{\mathrm b}(G;\mathbb{R})=0$;
2. $B^1(G;\mathbb{R})$ is an $F_\sigma$ subset of $Z^1(G;\mathbb{R})$, that is,
   $\ell^1(G;\mathbb{R})\leq\tfrac12$;
3. $B^1(G;\mathbb{T})$ is an $F_\sigma$ subset of $Z^1(G;\mathbb{T})$, that is,
   $\ell^1(G;\mathbb{T})\leq\tfrac12$.

When they hold, $\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})\in\{0,\tfrac12\}$; when
they fail, both lengths are at least $\tfrac12+\varepsilon$.
:::

:::{prf:proof}
This is {prf:ref}`prop-gcl-value-zero-half-equivalence`, in which the
projection $\pi_{\mathrm c}$ fixes every value involved.
:::

*Proof summary.* If every bounded cocycle is a coboundary, $B^1(G;\mathbb{R})$
is the union of the compact-open closed sets of cocycles of norm at most $n$, and
exponentiation is a homeomorphism from a small closed ball onto a closed set of
circle cocycles, so both coboundary groups are $F_\sigma$. Conversely, the Baire
category theorem gives a closed identity neighbourhood of the coboundaries; the
approximation of {prf:ref}`prop-la-gcl-first-solecki` then puts $e^{itc}$
among the circle coboundaries for uncountably many $t$, for every bounded cocycle
$c$, and a radial rigidity lemma gives that $c$ is a coboundary. Equality at $0$
is {prf:ref}`thm-la-gcl-closed-range`.

:::{prf:example} The pair $(0,\tfrac{1}{2})$, Example 3.24 of {cite}`LupiniGroupoidLength2026`
:label: ex-gcl-best-irrational-rotation

Let $\vartheta$ be irrational, let $T$
be the rotation of $X=\mathbb{T}$ by $e^{2\pi i\vartheta }$, and let $G=X\rtimes _{T}\mathbb{Z}$ be the transformation groupoid. Then $\overline{\ell} _{
\mathrm{b}}^{1}(G;\mathbb{R})=0$ and $\overline{\ell} ^{1}(G;\mathbb{R})=\overline{\ell} ^{1}(G;
\mathbb{T})=\tfrac{1}{2}$.

Indeed, $G$ is a minimal topological groupoid with compact unit space, so
every bounded continuous real-valued cocycle on $G$ is a coboundary by
Renault's groupoid form of the Gottschalk–Hedlund theorem (Theorem 1.2 of {cite}`Renault2012`). Concretely, a continuous cocycle $c$ on $G$ is
determined by its generator $g=c(\cdot ,1)\in C(X,\mathbb{R})$, it is
bounded exactly when the Birkhoff sums of $g$ are uniformly bounded, and the
classical Gottschalk–Hedlund theorem (Theorem 14.11 of {cite}`GottschalkHedlund1955`) then makes $g$ a continuous coboundary $f\circ T-f$, so that $c=\partial f$. Hence $H_{\mathrm{b}}^{1}(G;
\mathbb{R})=0$, and {prf:ref}`prop-gcl-value-zero-half-equivalence` gives
$\overline{\ell} ^{1}(G;\mathbb{R})=\overline{\ell} ^{1}(G;\mathbb{T})\in \{0,\tfrac{1}{2}\}$.
Condition (2) of {prf:ref}`thm-gcl-compact-open-real-closed-range` fails: the
invariant continuous functions are the constants, every compact subset of $G$
is contained in $X\times \{-m,\ldots ,m\}$ for some $m$, and if $n_{k}$ are
the denominators of the continued fraction convergents of $\vartheta$ and $f_{k}(z)=\operatorname{Re}(z^{n_{k}})$, then $\inf_{a\in \mathbb{R}}\Vert
f_{k}-a\Vert _{\infty }=1$ while

$$
\sup_{|n|\leq m}\Vert f_{k}\circ T^{n}-f_{k}\Vert _{\infty }\leq 2\pi m\,
\operatorname{dist}(n_{k}\vartheta ,\mathbb{Z})\longrightarrow 0.
$$

Therefore $\overline{\ell} ^{1}(G;\mathbb{R})\neq 0$, and both compact-open lengths
equal $\tfrac{1}{2}$.
:::

:::{prf:lemma} No pure limit for the bounded residual, Lemma 3.25 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-bounded-residual-no-pure-limit

Let $G$ be a locally compact Polish groupoid with compact unit space, and put

$$
 Y=\operatorname{Ph}^0Z_{\mathrm b}^1(G;\mathbb R),\qquad
 N=B_{\mathrm b}^1(G;\mathbb R).
$$

Then $\ell_{\mathrm{Ph}}(Y/N)$ is not a nonzero limit ordinal.
:::

:::{prf:proof}
Suppose that $\ell_{\mathrm{Ph}}(Y/N)=\lambda$ is a nonzero limit ordinal.
The phantom subspace $Y$ is a separable Banach space and $N$ carries its intrinsic
Banach topology. The Solecki subspace of index $\lambda$ therefore equals
$N$ with that topology, whereas (Proposition 10.3 of {cite}`LupiniJEMS2026`) gives
Solecki rank strictly below $\lambda$, a contradiction. This is a direct
application of that proposition, whose statement and proof are unaffected by proof of Amended Theorem 1.4 of {cite}`LupiniErratum2026`; it does not pass through
(Corollary 10.4 of {cite}`LupiniJEMS2026`), whose proof the erratum
repairs. See also
Amended Theorem 10.2 of {cite}`LupiniErratum2026`, which likewise
excludes the multiplicative class $\mathbf{\Pi}_{1+\lambda}^0$ at a positive
limit $\lambda$ for a subspace carrying an intrinsic Banach topology inside
a separable Fréchet space.
:::

(sec-gcl-best-value-pairs)=
### Stagewise exponential transfer and the value pairs

The preliminary comparison transfers a $\mathbf\Sigma_2^0$ terminal class
from the circle side to the real side at every canonical index, but in the
other direction only at the level of the original cocycle Polish groups.
Transfinite chart reflection
removes that asymmetry. We then prove a twisted periodic-calculus estimate
and use it to transfer successor termination in the remaining direction.
Together with the endpoint results, these steps supply the structural input
for the comparison and its projected corollaries in
[](#sec-gcl-scale-comparison).

The chart-reflection argument is the cocycle-level form of
Lemmas 9.8–9.10 and Propositions 9.12–9.13 of {cite}`LupiniDerivationLength2026`.
Since exponentiation of cocycles is a homomorphism, it requires no
Hausdorff-series corrections. The terminal argument extends the periodic
calculus underlying (Subsections 9.4 and 9.5 of {cite}`LupiniDerivationLength2026`)
to arbitrary circle transfer functions.

Throughout this subsection, $G$ is a locally compact Polish groupoid with
compact unit space $X=G^{(0)}$. We retain the notation $E,N,F,M,q$ from
[](#sec-gcl-real-circle-comparison), and put

$$
E_{\xi }=s_{\xi }^{N}(E),\qquad F_{\xi }=s_{\xi }^{M}(F)\qquad (\xi <\omega
_{1}),
$$

each endowed with its canonical Polish topology. Since $N$ is dense in $E$
and $M$ is dense in $F$, $E_{0}=E$ and $F_{0}=F$, and they carry the uniform
topologies by {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`. The intrinsic Banach topology of $N$
is given by the quotient norm of {prf:ref}`lem-gcl-groupoid-local-exponential-comparison`, which we now abbreviate as

$$
\Vert b\Vert _{N}=\inf \{\Vert f\Vert _{\infty }:f\in C(X,\mathbb{R}),\
\partial f=b\},\qquad \text{so that}\qquad \Vert b\Vert _{\infty }\leq
2\Vert b\Vert _{N},
$$

and recall that the intrinsic Polish topology of $M$ is given by the
quotient metric

$$
d_{M}(\partial ^{\times }u,\partial ^{\times }v)=\inf \{\Vert u\overline{v}
h-1\Vert _{\infty }:h\in I_{\mathbb{T}}\},
$$

which is a compatible complete invariant metric. We write $\operatorname{Ball}
_{r}(N)=\{b\in N:\Vert b\Vert _{N}<r\}$ and $\operatorname{Ball}_{t}(M)=\{w\in
M:d_{M}(w,1)<t\}$ for the open intrinsic balls. The normalised TSI metrics
were verified before the appeal to the local-comparison theorem in the proof
of {prf:ref}`thm-gcl-groupoid-real-circle-comparison`. Since truncation does
not alter balls of radius at most $1$, and only such radii enter (S2)–(S5)
below, we work with the untruncated norm and metric. We use the phantom length in the
recursive form of Definition 2.2 of {cite}`LupiniDerivationLength2026`: for $\xi
<\omega _{1}$,

$$
\begin{aligned}
\overline{\ell} _{\mathrm{Ph}}(E/N)\leq \xi \Leftrightarrow E_{\xi }=N,\qquad \overline{\ell} _{
\mathrm{Ph}}(E/N)\leq \xi +\tfrac{1}{2}\Leftrightarrow N\in \mathbf{\Sigma }
_{2}^{0}(E_{\xi }), \\
\overline{\ell} _{\mathrm{Ph}}(E/N)\leq \xi +\tfrac{1}{2}+\varepsilon \Leftrightarrow
N\in D(\mathbf{\Pi }_{2}^{0})(E_{\xi }),
\end{aligned}
$$

and likewise for $F/M$. This agrees with the definition of [](#sec-gcl-phantom-groups), by {prf:ref}`lem-gcl-phantom-vs-delta` and the identity $\operatorname{Ph}^{\xi }(\operatorname{Ph}^{\beta }(E/N))=\operatorname{Ph}^{\beta +\xi }(E/N)$,
which follows from the uniqueness of Solecki's sequence (Theorem 2.1
and Remark 2.2 of {cite}`Solecki1999`). We fix once and for all $0<s<\pi$ and
put $R_{\ast }=s/2$. The closed set $C_{s}=\{c\in E:\Vert c\Vert _{\infty
}\leq s\}$ is the principal chart of {prf:ref}`lem-gcl-groupoid-local-exponential-comparison`: $q$ is injective on $C_{s}$ and
is a homeomorphism of $C_{s}$ onto a closed subset of $F$, and $\Vert b\Vert
_{N}\leq R_{\ast }$ implies $b\in C_{s}$. We shall use the following facts
about the canonical Solecki subspaces $E_{\xi }$ and Solecki subgroups $F_{\xi }$.

- (S1) For every $\xi <\omega _{1}$, $q(E_{\xi })\subseteq F_{\xi }$
  and $q|_{E_{\xi }}:E_{\xi }\rightarrow F_{\xi }$ is continuous. This is
  condition (1) of {prf:ref}`lem-gcl-abstract-exponential-comparison`, verified
  in the proof of {prf:ref}`thm-gcl-groupoid-real-circle-comparison` by means
  of Proposition 4.9 of {cite}`LupiniDerivationLength2026`; that verification, like
  those of the standing hypotheses of the lemma and of its conditions (2)
  and (3), does not use the hypothesis $\rho ,\tau \geq 1$ of the theorem.
- (S2) Let $\beta <\omega _{1}$ and put $V_{r}^{\beta }=\overline{\operatorname{
  Ball}_{r}(N)}^{\,E_{\beta }}$ for $0<r\leq 1$. An element $x\in E_{\beta }$
  belongs to $E_{\beta +1}=s_{1}^{N}(E_{\beta })$ if and only if $x\in
  N+V_{r}^{\beta }$ for every $0<r\leq 1$, and the sets $(x+V_{r}^{\beta
  })\cap E_{\beta +1}$, $0<r\leq 1$, form a neighbourhood basis at $x$ for the
  canonical topology of $E_{\beta +1}$. The same holds for $F$, with $W_{t}^{\beta }=\overline{\operatorname{Ball}_{t}(M)}^{\,F_{\beta }}$. The first
  assertion is Solecki's formula for the first Solecki subgroup (Lemma 2.3
  of {cite}`Solecki1999`), applied to the pair $(E_{\beta },N)$; the same
  formula, for the pairs $(Z^{1}(G;\mathbb{R}),B^{1}(G;\mathbb{R}))$ and $(Z^{1}(G;\mathbb{T}),B^{1}(G;\mathbb{T}))$, is used in the proof of
  {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`. The second is Solecki's description of
  the canonical topology of the first Solecki subgroup, established in the
  proof of Lemma 2.3 of {cite}`Solecki1999` and recorded in the proof of
  Lemma 4.2 of {cite}`LupiniDerivationLength2026`. Both apply at stage $\beta$
  because $E_{\beta }/N=\operatorname{Ph}^{\beta }(E/N)$ is again a TSI group with a
  Polish cover, with the same denominator $N$ and the same intrinsic metric
  (Lemma 4.2 of {cite}`LupiniDerivationLength2026`), and $E_{\beta +1}/N=\operatorname{Ph}
  ^{1}(E_{\beta }/N)$.
- (S3) For a limit ordinal $\lambda$, $E_{\lambda }=\bigcap_{\xi
  <\lambda }E_{\xi }$ carries the projective-limit topology, and for $\xi \leq
  \xi ^{\prime }$ the inclusion $E_{\xi ^{\prime }}\rightarrow E_{\xi }$ is
  continuous; likewise for $F$ (Theorem 2.1 and its proof of {cite}`Solecki1999`).
- (S4) If $E_{\xi }=N$ as sets, then the canonical topology of $E_{\xi
  }$ is the intrinsic topology of $N$. Indeed both are Polish group
  topologies on $N$ for which the inclusion into $E$ is continuous, so they
  have the Borel structure inherited from $E$ by the Lusin–Souslin theorem,
  and the identity map is a Borel isomorphism of Polish groups, hence a
  homeomorphism (Theorems 9.10 and 15.1 of {cite}`Kechris1995`).
- (S5) If $w\in \operatorname{Ball}_{t}(M)$ with $0<t\leq 1$, then $w=q(e)$ for
  some $e\in N$ with $\Vert e\Vert _{N}\leq \tfrac{\pi }{2}t$. Indeed, write $w=\partial ^{\times }u$ and choose $h\in I_{\mathbb{T}}$ with $\Vert
  uh-1\Vert _{\infty }<t\leq 1$. The principal argument $f=\operatorname{Arg}(uh)$ is
  then continuous with $\Vert f\Vert _{\infty }\leq \tfrac{\pi }{2}\Vert
  uh-1\Vert _{\infty }$, because $|\operatorname{Arg}(z)|=2\arcsin (|z-1|/2)\leq
  \tfrac{\pi }{2}|z-1|$ for $z\in \mathbb{T}$ by convexity of $\arcsin$ on $[0,1]$; and $w=\partial ^{\times }(uh)=\partial ^{\times }\exp
  _{i}(f)=q(\partial f)$ with $\Vert \partial f\Vert _{N}\leq \Vert f\Vert
  _{\infty }$.

:::{prf:lemma} Transfinite chart reflection for cocycles, Lemma 3.26 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-best-chart-reflection

Let $\xi <\omega _{1}$ and $0<R<R_{\ast }$
. Suppose that $d_{n}\in N$ satisfy $\Vert d_{n}\Vert _{N}\leq R$ for every $n$ and that $q(d_{n})$ converges to some $a$ in $F_{\xi }$. Then there is a
unique $d\in C_{s}$ with $q(d)=a$; moreover, $d\in E_{\xi }$ and $d_{n}\rightarrow d$ in $E_{\xi }$.
:::

:::{prf:proof}
Since $\Vert d_{n}\Vert _{\infty }\leq 2\Vert d_{n}\Vert _{N}\leq 2R<s$,
every $d_{n}$ belongs to $C_{s}$. Uniqueness follows from the injectivity of
$q$ on $C_{s}$. We prove existence, membership, and convergence by induction
on $\xi$, simultaneously for all $R\in (0,R_{\ast })$.

Let $\xi =0$. Then $F_{0}=F$ and $E_{0}=E$ carry the uniform topologies.
Since $q(C_{s})$ is closed in $F$ and $q|_{C_{s}}$ is a homeomorphism onto
it, $a=q(d)$ for some $d\in C_{s}$, and $d_{n}\rightarrow d$ uniformly, that
is, in $E_{0}$.

Let $\xi =\beta +1$, and suppose that $q(d_{n})\rightarrow a$ in $F_{\beta
+1}$. By (S3), $q(d_{n})\rightarrow a$ in $F_{\beta }$, so the induction
hypothesis at $\beta$ gives $d\in C_{s}$ with $q(d)=a$, $d\in E_{\beta }$,
and $d_{n}\rightarrow d$ in $E_{\beta }$. It remains to prove that $d\in
E_{\beta +1}$ and $d_{n}\rightarrow d$ in $E_{\beta +1}$. By the
neighbourhood description in (S2) applied to $F$, for every $m\geq 1$ there
is $n_{m}$ such that $q(d_{n})\in a\,W_{1/m}^{\beta }$ for all $n\geq n_{m}$
, and since $W_{1/m}^{\beta }$ is symmetric, $q(d-d_{n})=a\,q(d_{n})^{-1}\in
W_{1/m}^{\beta }$. Hence there are $\delta _{n}\downarrow 0$ such that $q(d-d_{n})\in W_{\delta _{n}}^{\beta }$ for all sufficiently large $n$. Fix $R^{\prime }$ with $R<R^{\prime }<R_{\ast }$; discarding finitely many
indices, we assume that, for every $n$, $q(d-d_{n})\in W_{\delta
_{n}}^{\beta }$ and $\pi \delta _{n}<\min \{2(R^{\prime }-R),1\}$; in
particular $\delta _{n}<1$. By definition of $W_{\delta _{n}}^{\beta }$ and
metrizability of $F_{\beta }$, for every $n$ there is a sequence $(w_{n,k})_{k}$ in $\operatorname{Ball}_{\delta _{n}}(M)$ with $w_{n,k}\rightarrow
q(d-d_{n})$ in $F_{\beta }$ as $k\rightarrow \infty$. By (S5), $w_{n,k}=q(e_{n,k})$ with $e_{n,k}\in N$ and $\Vert e_{n,k}\Vert _{N}\leq
\tfrac{\pi }{2}\delta _{n}<R^{\prime }-R$. Put $c_{n,k}=d_{n}+e_{n,k}\in N$.
Then $\Vert c_{n,k}\Vert _{N}<R^{\prime }$ and, since $F_{\beta }$ is a
topological group containing $q(d_{n})$,

$$
q(c_{n,k})=q(d_{n})\,w_{n,k}\longrightarrow q(d_{n})\,q(d-d_{n})=a\quad
\text{in }F_{\beta }\text{ as }k\rightarrow \infty .
$$

The induction hypothesis at $\beta$, applied with the radius $R^{\prime }$
to the sequence $(c_{n,k})_{k}$, produces $d^{\prime }\in C_{s}$ with $q(d^{\prime })=a$ and $c_{n,k}\rightarrow d^{\prime }$ in $E_{\beta }$. By
uniqueness, $d^{\prime }=d$. Therefore $e_{n,k}=c_{n,k}-d_{n}\rightarrow
d-d_{n}$ in $E_{\beta }$ as $k\rightarrow \infty$, and since $\Vert
e_{n,k}\Vert _{N}<r_{n}:=\pi \delta _{n}<1$,

$$
d-d_{n}\in V_{r_{n}}^{\beta }\qquad (n\in \mathbb{N}),\qquad
r_{n}\rightarrow 0.
$$ (eq-gcl-best-chart-reflection-correction)

Since $d=d_{n}+(d-d_{n})\in N+V_{r_{n}}^{\beta }$ and the sets $N+V_{r}^{\beta }$ decrease as $r$ decreases, (S2) gives $d\in E_{\beta +1}$
. Finally, given $0<r\leq 1$, choose $n_{1}$ with $r_{n}\leq r$ for $n\geq
n_{1}$; then {eq}`eq-gcl-best-chart-reflection-correction` and the symmetry of
$V_{r}^{\beta }$ give $d_{n}\in (d+V_{r}^{\beta })\cap E_{\beta +1}$ for all
$n\geq n_{1}$. By the neighbourhood description in (S2), $d_{n}\rightarrow d$
in $E_{\beta +1}$.

Let $\xi =\lambda$ be a limit ordinal, and suppose that $q(d_{n})\rightarrow a$ in $F_{\lambda }$. By (S3), $q(d_{n})\rightarrow a$
in $F_{\eta }$ for every $\eta <\lambda$. The induction hypothesis and
uniqueness in $C_{s}$ give a single $d\in C_{s}$ with $q(d)=a$ such that $d\in E_{\eta }$ and $d_{n}\rightarrow d$ in $E_{\eta }$ for every $\eta
<\lambda$. Hence $d\in E_{\lambda }$, and $d_{n}\rightarrow d$ in the
projective-limit topology of $E_{\lambda }$.
:::

:::{prf:proposition} Closed terminal exponential balls, Proposition 3.27 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-best-closed-terminal-ball

Let $\xi <\omega _{1}$ and suppose
that $E_{\xi }=N$. Then, for every $0<R<R_{\ast }$, the set

$$
K_{R}=\{q(d):d\in N,\ \Vert d\Vert _{N}\leq R\}
$$

is closed in $F_{\xi }$. Consequently $M$ is $\mathbf{\Sigma }_{2}^{0}$ in $F_{\xi }$, and $\overline{\ell} _{\mathrm{Ph}}(F/M)\leq \xi +\tfrac{1}{2}$.
:::

:::{prf:proof}
Let $d_{n}\in N$ with $\Vert d_{n}\Vert _{N}\leq R$ and $q(d_{n})\rightarrow
a$ in $F_{\xi }$. {prf:ref}`lem-gcl-best-chart-reflection` gives $d\in E_{\xi
}=N$ with $q(d)=a$ and $d_{n}\rightarrow d$ in $E_{\xi }$. By (S4) the
convergence takes place in the intrinsic norm of $N$, so $\Vert d\Vert
_{N}\leq R$ and $a\in K_{R}$. Thus $K_{R}$ is closed in $F_{\xi }$.

By {prf:ref}`lem-gcl-groupoid-local-exponential-comparison`, applied with $2R$
in place of $s$, the set $q(\{b\in N:\Vert b\Vert _{N}<R\})\subseteq K_{R}$
contains an intrinsic identity neighbourhood of $M$. Since $M$ is separable,
countably many translates $wK_{R}$, $w\in M$, cover $M$; translations are
homeomorphisms of the group $F_{\xi }$, so $M$ is $\mathbf{\Sigma }_{2}^{0}$
in $F_{\xi }$. The last assertion is the recursive form of the definition of
the phantom length (Definition 2.2 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proposition} Half-stage equivalence, Proposition 3.28 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-best-half-stage-equivalence

For every $\xi <\omega _{1}$,

$$
N\in \mathbf{\Sigma }_{2}^{0}(E_{\xi })\quad \Longleftrightarrow \quad M\in
\mathbf{\Sigma }_{2}^{0}(F_{\xi }).
$$
:::

:::{prf:proof}
The reverse implication is {prf:ref}`lem-gcl-abstract-exponential-comparison`
(b), whose hypotheses are verified in the proof of {prf:ref}`thm-gcl-groupoid-real-circle-comparison`.

For the forward implication, suppose that $N$ is $\mathbf{\Sigma }_{2}^{0}$
in $E_{\xi }$. Then $N$ is $\mathbf{\Pi }_{3}^{0}$ in $E_{\xi }$, so $E_{\xi
+1}=s_{1}^{N}(E_{\xi })=N$, the first Solecki subspace being the smallest $\mathbf{\Pi }_{3}^{0}$ Polish subgroup containing $N$. By (S4) the canonical
topology of $E_{\xi +1}$ is the intrinsic topology of $N$, and by (S2) the
sets $V_{r}^{\xi }\cap N$, $0<r\leq 1$, form a neighbourhood basis at $0$ for
it. Fix $0<R<R_{\ast }$ and choose $0<r\leq 1$ with

$$
B:=V_{r}^{\xi }\cap N\subseteq \operatorname{Ball}_{R}(N).
$$

Write $N=\bigcup_{m}P_{m}$ with every $P_{m}$ closed in $E_{\xi }$, and put $B_{m}=V_{r}^{\xi }\cap P_{m}$. Each $B_{m}$ is closed in $E_{\xi }$, and $B=\bigcup_{m}B_{m}$.

We claim that $q(B_{m})$ is closed in $F_{\xi }$. Let $d_{n}\in B_{m}$ with $q(d_{n})\rightarrow a$ in $F_{\xi }$. Since $\Vert d_{n}\Vert _{N}<R$, {prf:ref}`lem-gcl-best-chart-reflection` gives $d\in E_{\xi }$ with $q(d)=a$ and $d_{n}\rightarrow d$ in $E_{\xi }$. As $B_{m}$ is closed in $E_{\xi }$, $d\in
B_{m}$ and $a\in q(B_{m})$. Hence $q(B)=\bigcup_{m}q(B_{m})$ is $\mathbf{
\Sigma }_{2}^{0}$ in $F_{\xi }$.

Finally, $B$ is an intrinsic identity neighbourhood of $N$, hence contains $\{b\in N:\Vert b\Vert _{N}<s^{\prime }/2\}$ for some $0<s^{\prime }<\pi$,
and {prf:ref}`lem-gcl-groupoid-local-exponential-comparison` shows that $q(B)$
contains an intrinsic identity neighbourhood of $M$. Countably many
translates of $q(B)$ by elements of $M$ cover $M$, and translations are
homeomorphisms of $F_{\xi }$. Thus $M$ is $\mathbf{\Sigma }_{2}^{0}$ in $F_{\xi }$.
:::

:::{prf:corollary} Half-level equivalence, Corollary 3.29 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-best-half-level-equivalence

Suppose that $\rho =\overline{\ell} _{\mathrm{b}
}^{1}(G;\mathbb{R})\geq 1$ and $\tau =\overline{\ell} ^{1}(G;\mathbb{T})\geq 1$. Then,
for every countable ordinal $\alpha \geq 1$,

$$
\rho \leq \alpha +\tfrac{1}{2}\quad \Longleftrightarrow \quad \tau \leq
\alpha +\tfrac{1}{2}.
$$

Moreover, for every $\xi <\omega _{1}$,

$$
F_{\xi }=M\quad \Longrightarrow \quad E_{\xi }=N\quad \Longrightarrow \quad
F_{\xi +1}=M.
$$
:::

:::{prf:proof}
Write $\alpha =1+\xi$, with $\xi =\alpha -1$ if $\alpha$ is finite and $\xi =\alpha$ otherwise. Since $p\mapsto 1+p$ is strictly increasing on $\omega _{1}^{\mathrm{Ph}}$, the first-stage shift
{eq}`eq-gcl-real-circle-first-stage-shift`, valid under the hypothesis $\rho
,\tau \geq 1$, shows that $\rho \leq \alpha +\tfrac{1}{2}$ if and only if $\overline{\ell} _{\mathrm{Ph}}(E/N)\leq \xi +\tfrac{1}{2}$, which by
Definition 2.2 of {cite}`LupiniDerivationLength2026` means that $N$ is $\mathbf{\Sigma }
_{2}^{0}$ in $E_{\xi }$; the same applies to $\tau$, $F$, and $M$.
{prf:ref}`prop-gcl-best-half-stage-equivalence` gives the equivalence.
For the last assertion, the first implication is {prf:ref}`lem-gcl-abstract-exponential-comparison`(a), and the second is {prf:ref}`prop-gcl-best-closed-terminal-ball`, since a $\mathbf{\Sigma }_{2}^{0}$ Polish
subgroup is $\mathbf{\Pi }_{3}^{0}$ and is therefore its own first Solecki
subgroup.
:::

We next transfer termination at a successor stage without a further
shift. The additional ingredient is a periodic calculus twisted by a
circle-valued transfer function. It separates every real cocycle whose
exponential is a circle coboundary, including those for which the
transfer function has no continuous real logarithm.

For $\gamma<\omega_1$ and $a>0$, put

$$
 D_{\gamma,a}=\overline{\{b\in N:\|b\|_N\leq a\}}^{\,E_\gamma}.
$$

Let $p_\gamma$ be the Minkowski gauge of $D_{\gamma,1}$, and set
$V_\gamma=\{v\in E_\gamma:p_\gamma(v)<\infty\}$. The notation
$V_\gamma$ denotes this gauge space, whereas $V_r^\beta$ in (S2)
denotes the closure of an intrinsic open ball. Interleaving the radii of
open and closed balls in (S2) gives

$$
 E_{\gamma+1}=\bigcap_{a>0}(N+D_{\gamma,a}),\qquad
 F_{\gamma+1}=\bigcap_{t>0}M W_t^\gamma.
$$ (eq-gcl-groupoid-terminal-successor-formulas)

The real stages $E_\gamma$ are separable Fréchet spaces. This is the
cocycle instance of the Fréchet- and Banach-regularity observations for
Solecki subspaces under suitable hypotheses developed in
Section 9 of {cite}`LupiniDerivationLength2026`. Indeed,
joint continuity of scalar multiplication was established in the proof
of {prf:ref}`thm-gcl-groupoid-real-circle-comparison`; the neighbourhood
bases in (S2) are convex and balanced, and (S3) gives countable
projective limits at limit stages. Thus the canonical Polish vector
topologies are locally convex and complete. The inclusions
$N\to E_\gamma\to E$ are continuous.

:::{prf:lemma} Successor gauges, Lemma 3.30 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-groupoid-terminal-gauges

The space $(V_\gamma,p_\gamma)$ is Banach, is continuously included in
$E_\gamma$, and has closed radius-$a$ ball $D_{\gamma,a}$ for $a>0$.
Moreover,

$$
 \|v\|_\infty\leq2p_\gamma(v),\qquad
 p_\gamma(b)\leq\|b\|_N\quad(b\in N),\qquad
 E_{\gamma+1}=\overline N^{\,(V_\gamma,p_\gamma)},
$$ (eq-gcl-groupoid-terminal-gauges)

where the last equality respects the canonical topology. If
$E_{\gamma+1}=N$, then $N$ is $p_\gamma$-closed, and there is $C\geq1$
such that

$$
 \|b\|_N\leq C p_\gamma(b)\qquad(b\in N).
$$ (eq-gcl-groupoid-terminal-norm-estimate)
:::

:::{prf:proof}
The disks $D_{\gamma,a}$ are closed, balanced and convex, and
$D_{\gamma,a}=aD_{\gamma,1}$. For every continuous seminorm $h$ of
$E_\gamma$, continuity of $N\to E_\gamma$ gives a constant $C_h$ with
$h(b)\leq C_h\|b\|_N$ on $N$. Taking closures and then gauges gives
$h(v)\leq C_h p_\gamma(v)$ on $V_\gamma$. In particular,
$\|v\|_\infty\leq2p_\gamma(v)$, so the gauge is a norm and the inclusion
into $E_\gamma$ is continuous. Its closed radius-$a$ ball is precisely
$D_{\gamma,a}$: if $p_\gamma(v)\leq a$, then
$av/(a+\delta)\in D_{\gamma,a}$ for every $\delta>0$, and one lets
$\delta\downarrow0$ in $E_\gamma$.

A $p_\gamma$-Cauchy sequence is Cauchy for every continuous seminorm of
the Fréchet space $E_\gamma$, so has a limit there. Closedness of
the disks upgrades this convergence to $p_\gamma$-convergence and puts
the limit in $V_\gamma$. Hence $(V_\gamma,p_\gamma)$ is Banach.
Since $N\subseteq V_\gamma$, the first formula in
{eq}`eq-gcl-groupoid-terminal-successor-formulas` identifies
$E_{\gamma+1}$ as a set with the $p_\gamma$-closure of $N$. This closure
is separable, because $p_\gamma(b)\leq\|b\|_N$ on the separable space
$N$, and its inclusion into $E$ is continuous. Its Banach topology and
the canonical Polish topology therefore coincide: as in (S4), both
have the Borel structure inherited from $E$ by the Lusin–Souslin
theorem, and the identity is a Borel isomorphism of Polish groups, hence
a homeomorphism. Finally, if $E_{\gamma+1}=N$, the identity from
$(N,\|\cdot\|_N)$ to $(N,p_\gamma)$ is a bounded Banach-space
bijection. The open mapping theorem gives
{eq}`eq-gcl-groupoid-terminal-norm-estimate`.
:::

For $u\in C(X,\mathbb{T})$ and $f\in C(X,\mathbb{R})$, define

$$
 T_u^R(f)=\operatorname{Re}(u e^{-if}),\qquad
 T_u^I(f)=\operatorname{Im}(u e^{-if}).
$$

Both maps are $1$-Lipschitz in the supremum norm. If $c\in E$ and
$q(c)=\partial^\times u$, then

$$
 |\partial T_u^J(f)(g)|\leq|\partial f(g)-c(g)|
 \qquad(g\in G,\ J\in\{R,I\}).
$$ (eq-gcl-groupoid-terminal-twisted-pointwise)

Indeed, for $v=u e^{-if}$ one has
$v(r(g))=v(s(g))e^{i(c(g)-\partial f(g))}$, and
$|e^{it}-1|\leq|t|$.

:::{prf:lemma} Twisted periodic calculus, Lemma 3.31 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-groupoid-terminal-twisted-calculus

Fix $\gamma<\omega_1$, $c\in E_\gamma$, and
$u\in C(X,\mathbb{T})$ with $q(c)=\partial^\times u$.
For $J\in\{R,I\}$ the following hold:

1. If $\partial f_j\to c$ in $E_\gamma$, then
   $\partial T_u^J(f_j)\to0$ in $E_\gamma$.
2. If $\partial f-c\in V_\gamma$, then

   $$
    p_\gamma(\partial T_u^J(f))\leq p_\gamma(\partial f-c).
   $$ (eq-gcl-groupoid-terminal-twisted-gauge)

In particular, if $c\in V_\gamma$, then

$$
 p_\gamma(\partial\operatorname{Re}u)\leq p_\gamma(c),\qquad
 p_\gamma(\partial\operatorname{Im}u)\leq p_\gamma(c).
$$ (eq-gcl-groupoid-terminal-unit-gauge)
:::

:::{prf:proof}
We prove the two assertions simultaneously by transfinite induction.
At stage zero, assertion (1) follows from
{eq}`eq-gcl-groupoid-terminal-twisted-pointwise`, since $E_0$ carries the
uniform topology. Suppose that (1) holds at stage $\gamma$, and put
$d=\partial f-c\in V_\gamma$. Choose
$p_\gamma(d)<a'<a$. There are $b_j\in N$ with
$\|b_j\|_N\leq a'$ and $b_j\to d$ in $E_\gamma$. Choose
$g_j\in C(X,\mathbb{R})$ with $\partial g_j=b_j$ and
$\|g_j\|_\infty<a$. Then $\partial(f-g_j)\to c$, so (1) gives
$\partial T_u^J(f-g_j)\to0$ in $E_\gamma$. The Lipschitz estimate

$$
 \|T_u^J(f)-T_u^J(f-g_j)\|_\infty<a
$$

shows that $\partial T_u^J(f)$ is an $E_\gamma$-limit of elements of
$N$ of intrinsic norm at most $a$. Thus it belongs to $D_{\gamma,a}$.
Letting $a\downarrow p_\gamma(d)$ proves (2).

If $\partial f_j\to c$ in $E_{\gamma+1}$, then
{prf:ref}`lem-gcl-groupoid-terminal-gauges` gives
$p_\gamma(\partial f_j-c)\to0$. Assertion (2) at $\gamma$ now gives
$p_\gamma(\partial T_u^J(f_j))\to0$, which is assertion (1) at
$\gamma+1$, since all these derivatives belong to $N\subseteq
E_{\gamma+1}$. At a countable limit stage, (1) follows from convergence
in every earlier stage and (S3). The implication (1)$\Rightarrow$(2)
applies at every stage, including limits, completing the induction.
Taking $f=0$ proves {eq}`eq-gcl-groupoid-terminal-unit-gauge`.
:::

:::{prf:lemma} Terminal separation of exponential coboundaries, Lemma 3.32 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-groupoid-terminal-separation

Suppose that $E_{\gamma+1}=N$, let $C\geq1$ be as in
{eq}`eq-gcl-groupoid-terminal-norm-estimate`, and put $\eta=1/(8C)$.
If $c\in V_\gamma$, $q(c)\in M$, and

$$
 \inf_{b\in N}p_\gamma(c-b)<\eta,
$$

then $c\in N$.
:::

:::{prf:proof}
Subtracting an element of $N$ and adjusting the circle transfer
function reduces to $p_\gamma(c)<\eta$. Choose
$u\in C(X,\mathbb{T})$ with $q(c)=\partial^\times u$.
By {eq}`eq-gcl-groupoid-terminal-unit-gauge` and
{eq}`eq-gcl-groupoid-terminal-norm-estimate`,

$$
 \|\partial\operatorname{Re}u\|_N<\tfrac18,\qquad
 \|\partial\operatorname{Im}u\|_N<\tfrac18.
$$

With $I_{\mathbb{R}}=\ker\partial$, choose $a,b\in I_{\mathbb{R}}$
such that

$$
 \|a-\operatorname{Re}u\|_\infty<\tfrac18,\qquad
 \|b-\operatorname{Im}u\|_\infty<\tfrac18.
$$

The continuous invariant function $w=a+ib$ satisfies
$\|w-u\|_\infty<1/4$, so is nowhere zero. Its polar part $v=w/|w|$
is a continuous invariant circle-valued function, and
$\|v-u\|_\infty\leq2\|w-u\|_\infty<1/2$. Consequently $u\bar v$
has a continuous principal argument $\psi=\operatorname{Arg}(u\bar v)$,
with

$$
 \|\psi\|_\infty\leq\frac\pi2\|u\bar v-1\|_\infty<\frac\pi4.
$$

Invariance of $v$ gives
$q(\partial\psi)=\partial^\times u=q(c)$, so
$c-\partial\psi$ is $2\pi\mathbb{Z}$-valued. On the other hand,

$$
 \|c-\partial\psi\|_\infty
 \leq2p_\gamma(c)+2\|\psi\|_\infty
 <\frac1{4C}+\frac\pi2<2\pi.
$$

Hence $c=\partial\psi\in N$.
:::

The lemma requires no logarithm of $u$ itself: only the circle-valued
function $u\bar v$, which lies in a fixed arc, is lifted. Thus no
condition on $\check{\mathrm{H}}^1(X;\mathbb{Z})$ is involved.

:::{prf:lemma} Lifting small circle balls, Lemma 3.33 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-groupoid-terminal-small-balls

For every $\gamma<\omega_1$ and $0<t<\min\{1,2R_\ast/\pi\}$,

$$
 W_t^\gamma\subseteq q(D_{\gamma,\pi t/2}).
$$ (eq-gcl-groupoid-terminal-small-ball-lift)
:::

:::{prf:proof}
Let $z\in W_t^\gamma$, and choose $m_j\in M$ with
$d_M(m_j,1)<t$ and $m_j\to z$ in $F_\gamma$. By (S5),
$m_j=q(b_j)$ for some $b_j\in N$ with $\|b_j\|_N\leq\pi t/2$.
Since $\pi t/2<R_\ast$, {prf:ref}`lem-gcl-best-chart-reflection` gives
$b_j\to d$ in $E_\gamma$ with $q(d)=z$. Therefore
$d\in D_{\gamma,\pi t/2}$.
:::

:::{prf:proposition} Successor termination, Proposition 3.34 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-groupoid-successor-termination

For every countable ordinal $\gamma$,

$$
 E_{\gamma+1}=N\quad\Longrightarrow\quad F_{\gamma+1}=M.
$$
:::

:::{prf:proof}
Suppose that $E_{\gamma+1}=N$, put $p=p_\gamma$, and take
$z\in F_{\gamma+1}$. Choose $t_j\downarrow0$ small enough for
{prf:ref}`lem-gcl-groupoid-terminal-small-balls`. By
{eq}`eq-gcl-groupoid-terminal-successor-formulas` and
{eq}`eq-gcl-groupoid-terminal-small-ball-lift`, write

$$
 z=m_jq(d_j),\qquad m_j\in M,\quad
 d_j\in D_{\gamma,\pi t_j/2}.
$$

Thus $d_j\in V_\gamma$ and $p(d_j)\to0$. For all $j,k$,
$q(d_j-d_k)=m_j^{-1}m_k\in M$. When $j,k$ are sufficiently large,
$p(d_j-d_k)<\eta$, with $\eta$ as in
{prf:ref}`lem-gcl-groupoid-terminal-separation`; hence $d_j-d_k\in N$.
Fix such a $j$. As $k\to\infty$, $d_j-d_k\to d_j$ in
$(V_\gamma,p)$. Since $N$ is closed there by
{prf:ref}`lem-gcl-groupoid-terminal-gauges`, one has $d_j\in N$ and
therefore $z=m_jq(d_j)\in M$. The inclusion $M\subseteq F_{\gamma+1}$
is automatic.

For a principal AF groupoid with compact countable unit space,
Proposition 5.3 of {cite}`LupiniScattered2026` reaches the same conclusion by
another route: exponentiation is an open covering of the uniform circle
coboundary closure by a separable group of bounded real cocycles, with a
countable uniformly discrete kernel of integral cocycles
(Lemma 5.2 of {cite}`LupiniScattered2026`), and the periodic functional calculus of
Theorems 4.2–4.6 of {cite}`LupiniScattered2026` (see also
{prf:ref}`prop-dal-scalar-integral-saturation-termination`) shows that the lifted denominator
terminates at the same stage as the real one.
:::

The preceding stagewise results will be assembled on the scale $\omega_1^{\mathrm{Ph}}$ in
[](#sec-gcl-scale-comparison). Their projected numerical consequences
are recorded there only after the theorem in $\omega_1^{\mathrm{Ph}}$.

(sec-gcl-ordinary-real-circle-equality)=
### The initial ordinary coefficient threshold

The following elementary local criterion is also recorded in Proposition 11 of {cite}`LupiniErratum2026`. We include its proof to make the
initial-threshold transfer explicit.

:::{prf:lemma} A local difference-class criterion, Lemma 3.35 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-exc-local-difference-criterion

Let $H$ be a Polish subgroup of a Polish group $P$, with its
intrinsic Polish topology. Let $(V_n)$ be any countable identity
neighbourhood basis in $H$, and put $K_n=\overline{V_n}^{\,P}$.
The neighbourhoods need not be open. Then

$$
 H\in D(\mathbf\Pi^0_2)(P)
 \quad\Longleftrightarrow\quad
 H\cap K_n\text{ is }G_\delta\text{ in }K_n
 \text{ for some }n.
$$
:::

:::{prf:proof}
Suppose first that $H=(\bigcup_j F_j)\cap U$, where each $F_j$ is
closed in $P$ and $U$ is $G_\delta$ in $P$. The sets $F_j\cap H$ are
intrinsically closed and cover the Polish group $H$. Baire category
gives $j$, $h_0\in H$, and $n$ such that $h_0V_n\subseteq F_j$.
Thus $K_n\subseteq h_0^{-1}F_j$, and

$$
 H\cap K_n=K_n\cap h_0^{-1}U,
$$

as required.

Conversely, suppose that $H\cap K_n=K_n\cap U$ for a $G_\delta$
subset $U$ of $P$. Let $D$ be countable and intrinsically dense in
$H$, and define

$$
 A=\bigcup_{d\in D}dK_n,\qquad
 Q=\bigcap_{d\in D}\bigl((P\setminus dK_n)\cup dU\bigr).
$$

The set $A$ is $\mathbf{\Sigma}^0_2$, and $Q$ is $G_\delta$. Since $V_n$ is
an intrinsic identity neighbourhood, the sets $dV_n$, $d\in D$,
cover $H$, so $H\subseteq A$. If $h\in H\cap dK_n$, then
$d^{-1}h\in H\cap K_n\subseteq U$, whence $h\in Q$.
If $x\in A\cap Q$, choose $d\in D$ with $x\in dK_n$.
Membership in $Q$ gives $x\in dU$, so
$d^{-1}x\in K_n\cap U\subseteq H$. Consequently $H=A\cap Q$,
which belongs to $D(\mathbf\Pi^0_2)$.
:::

:::{prf:proposition} The initial real–circle difference threshold, Proposition 3.36 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-exc-real-circle-difference-threshold

Let $G$ be a locally compact Polish groupoid with compact unit space
$X$. Suppose that $N=B^1(G;\mathbb R)$ is uniformly closed in
$Z_{\mathrm b}^1(G;\mathbb R)$. Set $M=B^1(G;\mathbb T)$ and equip
$Z^1(G;\mathbb R)$ and $Z^1(G;\mathbb T)$ with their compact-open topologies. Then

$$
 N\in D(\mathbf\Pi^0_2)\bigl(Z^1(G;\mathbb R)\bigr)
 \quad\Longleftrightarrow\quad
 M\in D(\mathbf\Pi^0_2)\bigl(Z^1(G;\mathbb T)\bigr).
$$
:::

:::{prf:proof}
Write $I_{\mathbb R}$ and $I_{\mathbb T}$ for the invariant continuous
unit functions, and put

$$
 \mathcal Z_r=\{c\in Z_{\mathrm b}^1(G;\mathbb R):\|c\|_\infty\le r\}.
$$

We first establish a small-ball separation statement on all bounded
real cocycles, not merely on the uniform closure of the coboundaries.
Uniform closedness and the Banach open mapping theorem give a
constant $C\ge1$ such that, for every $f\in C(X,\mathbb R)$,
there is $a\in I_{\mathbb R}$ with

$$
 \|f-a\|_\infty\le C\|\partial f\|_\infty.
$$

Choose

$$
 r_* = \frac{1}{8(1+2\pi\sqrt2 C)}.
$$

Suppose that $c\in\mathcal Z_{r_*}$ and
$e^{ic}=\partial^\times u$ for $u\in C(X,\mathbb T)$.
Put $\delta=\|\partial^\times u-1\|_\infty\le r_*$.
The inequalities
$\|\partial\Re u\|_\infty,\|\partial\Im u\|_\infty\le\delta$
follow from $|u(r(g))-u(s(g))|=|\partial^\times u(g)-1|$.
Applying the displayed estimate to $\Re u$ and $\Im u$ gives
$a,b\in I_{\mathbb R}$ such that, with $z=a+ib$,

$$
 \|z-u\|_\infty\le\sqrt2 C\delta<\tfrac12.
$$

Thus $v=z/|z|$ is a continuous invariant circle function, and

$$
 \|u-v\|_\infty\le2\sqrt2 C\delta<1.
$$

The principal argument $\psi=\operatorname{Arg}(u\overline v)$
is continuous and satisfies

$$
 \|\psi\|_\infty
 \le\frac\pi2\|u-v\|_\infty
 \le\pi\sqrt2 C\|c\|_\infty.
$$

Now $c-\partial\psi$ takes its values in $2\pi\mathbb Z$, while

$$
 \|c-\partial\psi\|_\infty
 \le(1+2\pi\sqrt2 C)r_* =\tfrac18<2\pi.
$$

It vanishes. We have proved, writing $q(c)=e^{ic}$,

$$
 q^{-1}(M)\cap\mathcal Z_r=N\cap\mathcal Z_r
 \qquad(0<r\le r_*).
$$ (eq-gcl-exc-small-ball-separation)

For completeness, the intrinsic topology of $N$ is the quotient
Banach topology from $C(X,\mathbb R)/I_{\mathbb R}$; by uniform
closedness this agrees with the uniform topology on $N$.
The homomorphism $q:N\to M$ is intrinsically continuous, and
its image is open in $M$. Indeed,
$\exp_i C(X,\mathbb R)$ is open in $C(X,\mathbb T)$ because every
circle function sufficiently uniformly close to $1$ has a continuous
principal logarithm. Its image under the open quotient map
$\partial^\times:C(X,\mathbb T)\to M$ is $q(N)$.
The continuous surjection $N\to q(N)$ is open by the Polish-group
open mapping theorem. Consequently, for

$$
 r_n=2^{-n}r_*\quad(n\ge1),\qquad
 W_n=N\cap\mathcal Z_{r_n},\qquad V_n=q(W_n),
$$

the sets $(W_n)$ and $(V_n)$ are intrinsic identity neighbourhood
bases in $N$ and $M$, respectively.

The bounded approximation formula
{eq}`eq-gcl-bounded-cocycle-compact-open-approximation` gives

$$
 \overline{W_n}^{\,Z^1(G;\mathbb R)}=\mathcal Z_{r_n}.
$$ (eq-gcl-exc-real-neighborhood-closure)

Indeed, $\mathcal Z_{r_n}$ is compact-open closed, and every
$c\in\mathcal Z_{r_n}$ is a compact-open limit of elements of
$\partial\{f:\|f\|_\infty\le\|c\|_\infty/2\}$, all belonging
to $W_n$.

For every $0<r<\pi$, the restriction
$q:\mathcal Z_r\to q(\mathcal Z_r)$ is a homeomorphism for the
compact-open topologies, and its image is closed in
$Z^1(G;\mathbb T)$. To see the closed-image assertion, a
compact-open limit of such exponentials takes its values in the
closed arc $\{e^{it}:|t|\le r\}$. Principal argument is uniformly
continuous on this arc, so the logarithms converge compact-open.
Their limit is a real cocycle of norm at most $r$.
Thus {eq}`eq-gcl-exc-real-neighborhood-closure` also gives

$$
 \overline{V_n}^{\,Z^1(G;\mathbb T)}=q(\mathcal Z_{r_n}).
$$ (eq-gcl-exc-circle-neighborhood-closure)

By {eq}`eq-gcl-exc-small-ball-separation`, this homeomorphism identifies

$$
 N\cap\overline{W_n}^{\,Z^1(G;\mathbb R)}
 \quad\text{with}\quad
 M\cap\overline{V_n}^{\,Z^1(G;\mathbb T)}.
$$

The two intersections are therefore relatively $G_\delta$
simultaneously. Apply {prf:ref}`lem-gcl-exc-local-difference-criterion`
to the two neighbourhood bases to conclude.
:::

:::{prf:remark}
:label: rem-gcl-best-value-pairs-comments

(a) The projected alternative
$(0,\tfrac12)$ is realised by
irrational rotations; see {prf:ref}`ex-gcl-best-irrational-rotation`.
The equality above $1$ is parallel to
Theorem 9.29 of {cite}`LupiniDerivationLength2026`, where derivation and
automorphism lengths agree whenever the derivation length is positive.
Here the twisted calculus and successor-termination argument work directly
with groupoid cocycles and arbitrary circle transfer functions. No
effectiveness, étaleness, or restriction on the unit-space degrees is
required. The resulting equality is numerical; it does not
assert that residual exponentiation is a bijection.

(b) The projected alternative $(1,\tfrac12+\varepsilon)$ says that
$B_{\mathrm b}^1(G;\mathbb R)$ is a
proper uniformly closed subspace of $Z_{\mathrm b}^1(G;\mathbb R)$,
while both ordinary real and circle coboundary groups have Borel length
exactly $\tfrac12+\varepsilon$, that is, belong to $D(\mathbf\Pi^0_2)$ but
not to $\mathbf\Sigma^0_2$. Indeed, the projected coefficient
equality recorded in [](#sec-gcl-scale-comparison) gives

$$
\overline{\ell}^1(G;\mathbb R)=\overline{\ell}^1(G;\mathbb T)=\tfrac12+\varepsilon.
$$

{prf:ref}`thm-gcl-open-source-exclusion` below excludes this alternative
when the source map is open, and
{prf:ref}`cor-gcl-open-source-cartan-value-pairs` applies the exclusion
to all separable unital Cartan pairs. For groupoids whose source map is not
open,
realisation remains unresolved. {prf:ref}`prop-gcl-best-refined-half-comeager`
gives a necessary condition, whose abstract limitations are explained in
{prf:ref}`ex-gcl-exc-generic-closed-subspace`.

(c) At length $1$, equality when both lengths are at least $1$ already
follows from the uniform closed-range equivalence
({prf:ref}`thm-gcl-value-uniform-closed-range`). The new successor-termination
argument excludes the positive successor discrepancies at higher stages.
:::

(sec-gcl-generic-coboundaries-and-the-exceptional-pair)=
### Generic coboundaries and the exceptional pair

We record a necessary condition for the projected pair
$(1,\tfrac12+\varepsilon)$, recovered in
{prf:ref}`cor-gcl-best-value-pairs-comparison`. Recall from the proof of {prf:ref}`prop-gcl-value-zero-half-equivalence` the sets

$$
\mathcal{Z}_{r}=\{c\in Z_{\mathrm{b}}^{1}(G;\mathbb{R}):\Vert c\Vert
_{\infty }\leq r\}\qquad (r>0),
$$

each a compact-open closed, hence Polish, subset of $Z^{1}(G;\mathbb{R})$.
By the bounded approximation claim
{eq}`eq-gcl-bounded-cocycle-compact-open-approximation`, $B_{\mathrm{b}}^{1}(G;
\mathbb{R})\cap \mathcal{Z}_{r}$ is compact-open dense in $\mathcal{Z}_{r}$;
if $H_{\mathrm{b}}^{1}(G;\mathbb{R})\neq 0$, its complement is dense as
well: if $b\in B_{\mathrm{b}}^{1}(G;\mathbb{R})\cap \mathcal{Z}_{r}$ and $c\in \mathcal{Z}_{r}\setminus B_{\mathrm{b}}^{1}(G;\mathbb{R})$, then $(1-t)b+tc$ belongs to $\mathcal{Z}_{r}$, is not a coboundary for $0<t\leq 1$
, and converges uniformly to $b$ as $t\rightarrow 0$.

:::{prf:proposition} Initial fractional value and bounded cocycle balls, Proposition 3.38 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-best-refined-half-comeager

Let $G$ be a locally compact Polish groupoid with compact unit space.
Suppose that one, equivalently both, of $\overline{\ell}^1(G;\mathbb R)$ and
$\overline{\ell}^1(G;\mathbb T)$ is at most $\tfrac12+\varepsilon$.
Then, for every $r>0$, the set
$B_{\mathrm b}^1(G;\mathbb R)\cap\mathcal Z_r$ is a dense $G_\delta$ subset
of $\mathcal Z_r$ for the compact-open topology. In particular it is
Polish and comeager. If $H_{\mathrm b}^1(G;\mathbb R)\ne0$, its complement is dense.
:::

:::{prf:proof}
If either displayed length is at most $\tfrac12+\varepsilon$, the relevant
ordinary denominator is uniformly closed; {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`
and {prf:ref}`thm-gcl-value-uniform-closed-range` therefore make the real
denominator uniformly closed as well. The thresholds at $0$ and
$\tfrac12$ transfer by {prf:ref}`thm-gcl-compact-open-real-closed-range` and
{prf:ref}`prop-gcl-value-zero-half-equivalence`, while the threshold at
$\tfrac12+\varepsilon$ transfers by
{prf:ref}`prop-gcl-exc-real-circle-difference-threshold`. This proves the
equivalence of the two hypotheses.
Put $N=B_{\mathrm b}^1(G;\mathbb R)$. The real hypothesis places $N$ in
$D(\mathbf\Pi^0_2)$ in $Z^1(G;\mathbb R)$ and gives
$s_1^N(Z^1(G;\mathbb R))=N$. {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`
therefore makes $N$ uniformly closed. Its uniform topology agrees
with its intrinsic topology, and the closures of the neighbourhoods
$W_n=N\cap\mathcal Z_{2^{-n}}$ in $Z^1(G;\mathbb R)$ are
$\mathcal Z_{2^{-n}}$ by
{eq}`eq-gcl-bounded-cocycle-compact-open-approximation`.
{prf:ref}`lem-gcl-exc-local-difference-criterion` gives an $n$ for which
$N\cap\mathcal Z_{2^{-n}}$ is relatively $G_\delta$.
Scalar multiplication transfers this conclusion to every radius $r>0$.
Density and density of the complement were established above.
:::

:::{prf:remark}
:label: rem-gcl-best-refined-half-comeager

In the exceptional alternative, the coboundaries are a proper uniformly
closed subspace, but their intersections with bounded cocycle balls
are compact-open dense $G_\delta$ sets with dense complements.
The following example shows that this phenomenon is possible for
Banach function spaces, even with the ordinary supremum norm and
compact-open topology. Any exclusion in the remaining groupoid case
must use additional structure of cocycles and continuous unit functions.
:::

:::{prf:example} A closed subspace generic on every weakly topologized ball, Example 3.40 of {cite}`LupiniGroupoidLength2026`
:label: ex-gcl-exc-generic-closed-subspace

There are a separable Banach space $V$ and a proper norm-closed
subspace $N$ such that every closed norm ball of $V$ centreed at zero
is compact Polish for a weaker locally convex topology, and $N$ is
comeager with dense complement on every such ball of positive radius.
The example can be represented isometrically by bounded continuous
functions on a countable discrete locally compact Polish space,
with the weaker topology equal to compact-open convergence.
:::

:::{prf:proof}
Let $V$ be the real vector space of finite-variation sequences, and set

$$
 \operatorname{Var}(x)=\sum_{n=1}^{\infty}|x_n-x_{n+1}|,
 \qquad L(x)=\lim_nx_n,
 \qquad p(x)=\operatorname{Var}(x)+|L(x)|.
$$

Finite variation guarantees existence of the finite limit $L(x)$.
The map

$$
 V\longrightarrow\ell^1\oplus_1\mathbb R,
 \qquad x\longmapsto\bigl((x_n-x_{n+1})_n,L(x)\bigr)
$$

is an isometric linear bijection, with inverse
$x_n=L+\sum_{k\ge n}a_k$.
Consequently $(V,p)$ is a separable Banach space, and
$N=\ker L=\operatorname{bv}_0$ is a proper norm-closed subspace.

Equip $V$ with the topology inherited from $\mathbb R^{\mathbb N}$.
For every $x\in V$,

$$
 p(x)=\sup_{m\ge1}
 \left(\sum_{n<m}|x_n-x_{n+1}|+|x_m|\right).
$$ (eq-gcl-exc-variation-norm-supremum)

The expressions inside the supremum increase with $m$ and converge
to $\operatorname{Var}(x)+|L(x)|$.
In particular $|x_m|\le p(x)$ for every $m$.
For $r>0$, the ball $B_r=\{x\in V:p(x)\le r\}$ is exactly

$$
 \bigcap_{m\ge1}
 \left\{x\in[-r,r]^{\mathbb N}:
  \sum_{n<m}|x_n-x_{n+1}|+|x_m|\le r\right\}.
$$

The reverse inclusion follows because these inequalities bound the
total variation, and then {eq}`eq-gcl-exc-variation-norm-supremum`
applies. Thus $B_r$ is a closed subset of a compact metrizable cube.

For $x\in B_r$, truncate $x$ after its $m$th coordinate to obtain
$x^{(m)}$. Then $x^{(m)}\in N$ and

$$
 p(x^{(m)})=\sum_{n<m}|x_n-x_{n+1}|+|x_m|\le r,
 \qquad x^{(m)}\longrightarrow x
$$

coordinatewise. Hence $N\cap B_r$ is dense in $B_r$.
Furthermore,

$$
 N\cap B_r
 =B_r\cap\bigcap_{k,m\ge1}\bigcup_{n\ge m}
   \{x:|x_n|<1/k\},
$$

since every member of $B_r$ converges. This is a dense $G_\delta$,
so it is comeager in $B_r$.
Its complement is dense as well: if $x\in N\cap B_r$, let
$a=(r/2,r/2,\ldots)$ and put $x_t=(1-t)x+ta$ for $0<t<1$.
Then $p(x_t)\le r$, $L(x_t)=tr/2\ne0$, and $x_t\to x$
coordinatewise as $t\downarrow0$.

Finally, let $D$ be the countable discrete set consisting of the
coordinate evaluations and all functionals

$$
 \phi_{m,\epsilon}(x)
  =\sum_{n<m}\epsilon_n(x_n-x_{n+1})+\epsilon_mx_m,
 \qquad m\ge1,\quad\epsilon\in\{-1,1\}^{m}.
$$

Define $Jx\in C_{\mathrm b}(D,\mathbb R)$ by evaluating these functionals.
Equation {eq}`eq-gcl-exc-variation-norm-supremum` gives
$\|Jx\|_\infty=p(x)$.
The map $J$ is a topological embedding for coordinatewise
convergence: every displayed functional depends on finitely many
coordinates, and all coordinate evaluations were included in $D$.
Compact-open convergence on this discrete $D$ is coordinatewise
convergence. Since $V$ and $N$ are complete, $J(V)$ and $J(N)$ are
supremum-norm closed subspaces of $C_{\mathrm b}(D,\mathbb R)$.
They have all the asserted properties.
:::

:::{prf:remark}
:label: rem-gcl-generic-coboundaries-and-the-exceptional-pair

The same example also realises the initial difference class.
In $\mathbb R^{\mathbb N}$ the finite-variation space $V$ is
$\mathbf{\Sigma}^0_2$, because its variation sublevels are closed, whereas
$\{x:\liminf_n|x_n|=0\}$ is $G_\delta$.
Their intersection is $N$, so $N\in D(\mathbf\Pi^0_2)$.
It is not $\mathbf{\Sigma}^0_2$: if $N=\bigcup_jF_j$ with the $F_j$ closed
in the product space, Baire category in the Banach topology of $N$
gives $z\in N$, $\eta>0$, and $j$ with
$z+\{x\in N:p(x)<\eta\}\subseteq F_j$.
The product-closed set $F_j-z\subseteq N$ then contains, for any
$0<a<\eta$, all finite initial constant blocks
$(a,\ldots,a,0,0,\ldots)$.
Their coordinatewise limit is the nonzero constant sequence, which
does not belong to $N$, a contradiction.
This example does not assert realisation by groupoid coboundaries;
it shows why uniform closedness and the category conclusion alone
cannot exclude such a realisation.
:::

(sec-gcl-open-source-exclusion)=
### Open source maps

The positive-block argument for bounded cocycles in proof of Proposition 6.13 of {cite}`LupiniNormalizer2026` uses openness of the source map
(equivalently, by inversion, of the range map),
but not étaleness or effectiveness. We give the direct scalar proof
and its category consequence.

:::{prf:theorem} Exclusion for open source maps, Theorem 3.42 of {cite}`LupiniGroupoidLength2026`
:label: thm-gcl-open-source-exclusion

Let $G$ be a locally compact Polish groupoid with compact unit space $X$,
and suppose that its source map is open. If
$H_{\mathrm b}^1(G;\mathbb R)\ne0$, neither $B^1(G;\mathbb R)$ nor
$B^1(G;\mathbb T)$ is $\mathbf\Sigma^0_3$ in the corresponding
compact-open cocycle group. In particular,

$$
\overline{\ell}^1(G;\mathbb R)\ge1,\qquad \overline{\ell}^1(G;\mathbb T)\ge1,
$$

and neither of the exceptional value pairs $(1,\tfrac12+\varepsilon)$ and
$(\tfrac32,\tfrac32-\varepsilon)$ can occur; for the second, an exact value
$\ell^1(G;\mathbb T)=\tfrac32-\varepsilon$ would put $B^1(G;\mathbb T)$ in
$\mathbf\Sigma^0_3(Z^1(G;\mathbb T))$.
No assumption of effectivity, étaleness, or a Haar system is needed.
:::

:::{prf:proof}
We give the scalar version of the positive-block construction used in the relative Cartan comparison (proof of Proposition 6.13 of {cite}`LupiniNormalizer2026`), together with a direct Baire-category
argument for its complexity consequence.

The bounded linear map
$\partial:C(X,\mathbb R)\to Z_{\mathrm b}^1(G;\mathbb R)$ is not onto.
Consequently there is $c\in Z_{\mathrm b}^1(G;\mathbb R)$ with
$\|c\|_\infty\le1$ and

$$
d=\operatorname{dist}_\infty
 \bigl(c,\partial\operatorname{Ball}(C(X,\mathbb R))\bigr)>0.
$$

Indeed, if every vector in the closed unit ball of the target were in
the closure of the image of the closed unit ball, successive
approximations with errors decreasing by a factor of two would give a
convergent series of preimages for every target vector, proving
surjectivity.

Put $p(x)=\sup_{r(g)=x}c(g)$. Then $0\le p\le1$ and
$p(r(g))-p(s(g))=c(g)$. Since inversion then makes $r$ open, $p$ is lower
semicontinuous.
There are continuous $h_j:X\to[0,1]$ increasing pointwise to $p$.
For each compact $K\subseteq G$, $\partial h_j|_K$ converges weakly
to $c|_K$ in $C(K,\mathbb R)$, by the Riesz representation theorem
and bounded convergence. Fix an increasing compact exhaustion $(K_n)$
whose interiors cover $G$. Mazur's lemma allows us to choose successive
finite convex combinations $q_n$ of the $h_j$, with every index used
in $q_{n+1}$ larger than every index used in $q_n$, such that

$$
0\le q_n\le q_{n+1}\le1,\qquad
\|\partial q_n-c\|_{K_n}<2^{-n}.
$$

Thus $\sum_n\|\partial(q_{n+1}-q_n)\|_K<\infty$ for each compact $K$.

Since $\|c-\partial q_n\|_\infty\ge d$, pointwise convergence lets
us choose disjoint successive blocks
$y_k=q_{m_k}-q_{n_k}$, with $n_1<m_1<n_2<m_2<\cdots$, and arrows $g_k$
such that

$$
y_k\ge0,\quad \sum_k y_k(x)\le1\quad(x\in X),\qquad
|\partial y_k(g_k)|>d/2,
\quad \sum_k\|\partial y_k\|_K<\infty.
$$

Here the pointwise sum is understood as the supremum of finite partial
sums. For each $k$, the positive sequence
$f_k(j)=|\partial y_j(g_k)|$ has $\ell^1$-norm at most two.
Rosenthal's disjointness lemma (Lemma 1.1 of {cite}`Rosenthal1970`) supplies an infinite subsequence, which
we relabel, such that

$$
\sum_{j\ne k}|\partial y_j(g_k)|<d/4\qquad(k\in\mathbb N).
$$

For completeness, this elementary selection follows by partitioning an
infinite set $S$ into infinitely many infinite pieces. If every piece
contains an index $k$ with $f_k$-mass less than $d/4$ outside that piece
but inside $S$, select one such index from each piece. Otherwise restrict
to a piece all of whose indices have outside mass at least $d/4$, and
repeat. More than $8/d$ successive failures contradict the uniform
$\ell^1$ bound, since the successive discarded layers are disjoint.

Define

$$
T(a)(g)=\sum_k a_k\partial y_k(g)
 \qquad(a\in\ell^\infty(\mathbb N,\mathbb R)).
$$

The compact summability makes this a continuous cocycle and makes $T$
continuous from every bounded product cube to the compact-open cocycle
space. The positivity and separation estimates give

$$
\frac d4\|a\|_\infty\le\|T(a)\|_\infty\le2\|a\|_\infty.
$$

For $a\in c_0$, the series $f_a=\sum_k a_k y_k$ converges uniformly:
each finite tail has norm at most $\sup_{k\text{ in the tail}}|a_k|$.
Thus $f_a\in C(X,\mathbb R)$, $T(a)=\partial f_a$, and the linear map
$a\mapsto f_a$ is norm-continuous.

Suppose first that $B^1(G;\mathbb T)$ is
$\mathbf\Sigma^0_3$, and let $Q=[-1,1]^{\mathbb N}$ with its product
topology. The set

$$
H=\{a\in Q:\exp(iT(a))\in B^1(G;\mathbb T)\}
$$

is a countable union $\bigcup_n P_n$ of product-$G_\delta$ sets.
It contains the open unit ball $U$ of $c_0$. Each $P_n\cap U$ is
$G_\delta$ for the norm topology, so the Baire category theorem gives
an index $n$ and a norm-open ball

$$
a+\eta\operatorname{Ball}^{\circ}(c_0)\subseteq U,
 \qquad 0<\eta<\pi/4,
$$

in which $P_n$ is dense. The norm-open ball is product dense in
$Q'=a+[-\eta,\eta]^{\mathbb N}$, so $P_n\cap Q'$ is a dense
product-$G_\delta$ subset of $Q'$. It is therefore comeager in $Q'$.

On the other hand, if $v,w\in Q'$, then
$\|T(v-w)\|_\infty\le4\eta<\pi$, and hence

$$
\|\exp(iT(v))-\exp(iT(w))\|_\infty
 \ge\frac{2}{\pi}\|T(v-w)\|_\infty
 \ge\frac{d}{2\pi}\|v-w\|_\infty.
$$

The circle coboundaries are separable in the uniform metric, being
the continuous image of the separable space $C(X,\mathbb T)$.
The displayed estimate implies that $H\cap Q'$ is separable for the
supremum norm. Every norm-separable subset of the nontrivial product
cube $Q'$ is product meager: cover it by countably many closed supremum
balls of a fixed radius smaller than $\eta$; the intersection of each
such ball with $Q'$ is product closed and nowhere dense. This
contradicts the comeagerness of $P_n\cap Q'\subseteq H\cap Q'$.

The same proof with $T$ in place of $\exp(iT)$ excludes
$\mathbf\Sigma^0_3$ for the real coboundaries: their uniform
separability follows from the separability of $C(X,\mathbb R)$, and the
lower estimate for $T$ directly supplies the required metric separation.
The first-level classification of Polish subgroups gives the two
length bounds.
:::

:::{prf:theorem} LogicArtificialis, Theorem 3.42 of {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-open-source

Let $G$ be a locally compact Polish groupoid with compact unit space and open
source map. If $H^1_{\mathrm b}(G;\mathbb{R})\neq0$, then neither
$B^1(G;\mathbb{R})$ nor $B^1(G;\mathbb{T})$ is $\boldsymbol{\Sigma}^0_3$ in the
corresponding cocycle group. In particular $\ell^1(G;\mathbb{R})\geq1$ and
$\ell^1(G;\mathbb{T})\geq1$. No assumption of effectiveness, étaleness or a Haar
system is needed (Theorem 3.42 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-gcl-open-source-exclusion`; since $\pi_{\mathrm c}$ is
monotone and fixes $1$, a projected length is at least $1$ exactly when the
length is.
:::

*Proof summary.* If $H^1_{\mathrm b}(G;\mathbb{R})\neq0$, the bounded map
$f\mapsto f\circ r-f\circ s$ into the bounded cocycles is not onto, which gives a
bounded cocycle $c$ at positive distance from the coboundaries of functions in the
unit ball. Openness of the source map makes the potential
$p(x)=\sup_{r(\gamma)=x}c(\gamma)$ lower semicontinuous, hence an increasing limit
of continuous functions. Disjoint positive blocks of these approximations,
selected with Rosenthal's disjointness lemma, give a map $T$ from the bounded real
sequences to the cocycles that sends the null sequences to coboundaries and is
bounded below. If the coboundaries were $\boldsymbol{\Sigma}^0_3$, the Baire
category theorem on a product cube would make a norm-separable set comeager,
which is impossible.

The theorem also applies to non-effective étale groupoids, to continuous
transformation groupoids of locally compact Polish groups on compact
metrizable spaces, and to groupoids with a full-support Haar system.
Effectiveness alone does not imply openness, as the next example shows.

:::{prf:example} An effective groupoid with non-open source, Example 3.43 of {cite}`LupiniGroupoidLength2026`
:label: ex-gcl-nonopen-source-effective

Let $X=\{0\}\cup\{1/n:n\ge1\}$ and give its pair groupoid the topology

$$
G=X\ \sqcup\ \{(x,y)\in X^2:x\ne y\},
$$

where the unit sector retains its compact topology and every nonunit
arrow is isolated. This is a locally compact Polish groupoid.
The structure maps are continuous: nonunit arrows are isolated,
and multiplication near a pair of units is multiplication of units.
If exactly one factor is a fixed nonunit arrow, composability fixes
the adjoining unit. The groupoid is principal and its unit space is
open, so it is effective. Nevertheless, the open singleton arrow
$\{(1,0)\}$ has source image $\{0\}$, which is not open in $X$.

Define $h(0)=0$, $h(1/n)=(-1)^n$, and $c(x,y)=h(x)-h(y)$.
Then $c$ is a bounded continuous real cocycle. Every primitive differs
from $h$ by a constant, so none is lower semicontinuous at $0$.
In particular $p(x)=\sup_{r(g)=x}c(g)=h(x)+1$ is not lower
semicontinuous. Thus the monotone approximation used in
{prf:ref}`thm-gcl-open-source-exclusion` need not exist without openness.

This example has $(\rho,\tau)=(1,1)$, not the exceptional pair.
Fixing a primitive's value at $0$ identifies real cocycles with
$\mathbb R^{\mathbb N}$, bounded real cocycles with $\ell^\infty$
(with an equivalent oscillation norm), and real coboundaries with $c_0$.
Circle coboundaries identify with the sequences converging to $1$ in
$\mathbb T^{\mathbb N}$. Both ordinary denominators have the usual exact
$\mathbf\Pi^0_3$ convergence complexity.
:::

:::{prf:example} LogicArtificialis, Example 3.43 of {cite}`LupiniGroupoidLength2026`
:label: ex-la-gcl-nonopen

Let $X=\{0\}\cup\{1/n:n\geq1\}$, and give the pair groupoid $X\times X$ the
topology in which the units $\{(x,x):x\in X\}$ keep the topology of $X$ and every
other arrow is isolated. This is a principal, hence effective, locally compact
Polish groupoid whose source map is not open, and the potential
$p(x)=\sup_{r(\gamma)=x}c(\gamma)$ of the bounded cocycle $c(x,y)=h(x)-h(y)$, with
$h(0)=0$ and $h(1/n)=(-1)^n$, is not lower semicontinuous. Here
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(1,1)$
(Example 3.43 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`ex-gcl-nonopen-source-effective`.
:::

:::{prf:remark} Question
:label: rem-gcl-nonopen-exceptional-realization

Does a locally compact Polish groupoid with compact unit space realise

$$
\bigl(\overline{\ell}_{\mathrm b}^1(G;\mathbb R),\overline{\ell}^1(G;\mathbb R),\overline{\ell}^1(G;\mathbb T)\bigr)
=(1,\tfrac12+\varepsilon,\tfrac12+\varepsilon)?
$$
:::

Any realisation must have a non-open source map (equivalently, a non-open
range map), by
{prf:ref}`thm-gcl-open-source-exclusion`. This remaining question does not
affect the Cartan-pair conclusion of
{prf:ref}`cor-gcl-open-source-cartan-value-pairs`.

(sec-gcl-a-closed-integral-lattice-criterion-for-residual-exponentiation)=
### A closed integral-lattice criterion for residual exponentiation

The numerical comparison is proved unconditionally in
[](#sec-gcl-scale-comparison). The following criterion gives the
stronger conclusion that residual exponentiation itself is a bijective
airomorphism. Its logarithm and lattice hypotheses are conditions for that
identification of groups with Polish covers, rather than for numerical
length equality.

:::{prf:proposition} Proposition 3.45 of {cite}`LupiniGroupoidLength2026`
:label: prop-gcl-six-closed-integral-lattice-criterion

Let $G$ be a locally
compact Polish groupoid with compact unit space $X=G^{(0)}$. Assume that
real exponentiation lifts all circle coboundaries:

$$
B^{1}(G;\mathbb{T})=\exp _{i}\bigl(B^{1}(G;\mathbb{R})\bigr).
$$ (eq-gcl-six-unit-coboundary-logarithms)

Equivalently,

$$
C(X,\mathbb{T})=I_{\mathbb{T}}\exp _{i}C(X,\mathbb{R}).
$$

This hypothesis holds, in particular, if every circle-valued function on $X$
has a continuous real logarithm, equivalently if $\check{\mathrm{H}}^{1}(X;
\mathbb{Z})=0$; hence it holds when $X$ is zero-dimensional. Put $\Lambda
=Z_{\mathrm{b}}^{1}(G;2\pi \mathbb{Z})$. All closures below are taken in
$Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ for the supremum norm, so that
$\overline{B_{\mathrm{b}}^{1}(G;\mathbb{R})}=\operatorname{Ph}^{0}Z_{\mathrm{b}
}^{1}(G;\mathbb{R})$. Let

$$
\varpi :Z_{\mathrm{b}}^{1}(G;\mathbb{R})\longrightarrow
\frac{Z_{\mathrm{b}}^{1}(G;\mathbb{R})}{\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})}
$$

be the quotient map. Suppose that

$$
\begin{aligned}
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\cap \Lambda & \subseteq
B_{\mathrm{b}}^{1}(G;\mathbb{R}),
\end{aligned}
$$ (eq-gcl-six-no-integral-infinitesimals)

$$
\begin{aligned}
\varpi (\Lambda )& \text{ is closed in }
Z_{\mathrm{b}}^{1}(G;\mathbb{R})/\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R}).
\end{aligned}
$$ (eq-gcl-six-closed-integral-lattice)

The first of these conditions is {eq}`eq-gcl-value-no-integral-infinitesimals-stage-one`. Then residual exponentiation is a bijective airomorphism

$$
\operatorname{Ph}^{0}H_{\mathrm{b}}^{1}(G;\mathbb{R})\cong
\frac{\overline{B_{\mathrm{b}}^{1}(G;\mathbb{R})+\Lambda }}{B_{\mathrm{b}
}^{1}(G;\mathbb{R})+\Lambda },
$$ (eq-gcl-six-closed-lattice-residual-isomorphism)

where the quotient on the right carries the covered topology transported
from the first uniform circle residual. This airomorphism is represented on
the covering group and denominator by open quotient homomorphisms having the same
discrete closed kernel. It therefore preserves every phantom subgroup and,
in particular,

$$
\overline{\ell} _{\mathrm{Ph}}\!\left( \operatorname{Ph}^{0}H_{\mathrm{b}}^{1}(G;
\mathbb{R})\right) =\overline{\ell} _{\mathrm{Ph}
}\!\left( \frac{\overline{B_{
\mathrm{b}}^{1}(G;\mathbb{R})+\Lambda }}{B_{\mathrm{b}}^{1}(G;\mathbb{R}
)+\Lambda }\right) .
$$ (eq-gcl-six-closed-lattice-residual-length)

Both lattice conditions {eq}`eq-gcl-six-no-integral-infinitesimals` and
{eq}`eq-gcl-six-closed-integral-lattice` hold, in particular, if $\Lambda
\subseteq B_{\mathrm{b}}^{1}(G;\mathbb{R})$, or if the nontrivial integral
classes have positive quotient systole:

$$
\inf \bigl\{\operatorname{dist}(\lambda ,\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})):\lambda \in \Lambda \setminus B_{\mathrm{b}}^{1}(G;
\mathbb{R})\bigr\}>0.
$$ (eq-gcl-six-integral-positive-systole)
:::

:::{prf:proof}
Set

$$
L=B_{\mathrm{b}}^{1}(G;\mathbb{R})+\Lambda ,\qquad B_{\mathbb{T}}=B^{1}(G;
\mathbb{T}),
$$

and {prf:ref}`prop-gcl-first-uniform-solecki-subgroups` gives $\operatorname{Ph}
^{1}Z^{1}(G;\mathbb{T})=\overline{B}_{\mathbb{T}}^{\,\Vert \cdot \Vert
_{\infty }}$. Hypothesis {eq}`eq-gcl-six-unit-coboundary-logarithms` gives

$$
B^{1}(G;\mathbb{T})=\exp _{i}(B_{\mathrm{b}}^{1}(G;\mathbb{R})),\qquad \exp
_{i}^{-1}(B^{1}(G;\mathbb{T}))=L.
$$

The principal argument shows, for the uniform topology, that

$$
H:=\exp _{i}\bigl(Z_{\mathrm{b}}^{1}(G;\mathbb{R})\bigr)
$$

is an open, and hence closed, subgroup of $Z^{1}(G;\mathbb{T})$ and that
exponentiation identifies $Z_{\mathrm{b}}^{1}(G;\mathbb{R})/\Lambda$
topologically with $H$.
Since $B^{1}(G;\mathbb{T})\subseteq H$, its uniform closure lies in $H$, and
the first uniform circle residual is presented by

$$
\frac{\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})}{B^{1}(G;\mathbb{T})}\cong \frac{
\overline{L}/\Lambda }{L/\Lambda }\cong \frac{\overline{L}}{L}.
$$ (eq-gcl-six-circle-saturated-residual)

If $x=b+\lambda \in \operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\cap L$,
then $\lambda =x-b\in \operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\cap
\Lambda$. Hypothesis
{eq}`eq-gcl-six-no-integral-infinitesimals` therefore gives $\lambda \in B_{
\mathrm{b}}^{1}(G;\mathbb{R})$ and

$$
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\cap L
=B_{\mathrm{b}}^{1}(G;\mathbb{R}).
$$ (eq-gcl-six-closed-lattice-kernel-zero)

Since $\varpi (\Lambda )$ is closed,
$\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})+\Lambda
=\varpi ^{-1}(\varpi (\Lambda ))$ is closed. It contains $L$, and density of
$B_{\mathrm{b}}^{1}(G;\mathbb{R})$ in $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;
\mathbb{R})$ gives

$$
\overline{L}=\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})+\Lambda .
$$ (eq-gcl-six-closed-lattice-cokernel-zero)

Thus the residual exponential map is algebraically bijective. More
precisely, exponentiation restricts to a continuous surjection

$$
\mathcal{F}:\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\longrightarrow
\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})
$$

with kernel $B_{\mathrm{b}}^{1}(G;\mathbb{R})\cap \Lambda$, and
{eq}`eq-gcl-six-closed-lattice-kernel-zero` gives

$$
\mathcal{F}^{-1}(B^{1}(G;\mathbb{T}))=B_{\mathrm{b}}^{1}(G;\mathbb{R}).
$$

Both its domain and range are Polish: each is the closure, in a complete
uniform group, of the separable image of the appropriate unit-cochain group.
Hence $\mathcal{F}$ is open. Its restriction $B_{\mathrm{b}}^{1}(G;\mathbb{R}
)\rightarrow B^{1}(G;\mathbb{T})$ is likewise a continuous open surjection
for the intrinsic Polish coboundary topologies, with the same kernel

$$
D:=B_{\mathrm{b}}^{1}(G;\mathbb{R})\cap \Lambda .
$$

The kernel is discrete for the uniform topology: if $0\neq d\in D$, then $d$
takes a nonzero value in $2\pi \mathbb{Z}$ and therefore

$$
\Vert d\Vert _{\infty }\geq 2\pi .
$$

It is also discrete for the intrinsic topology of $B_{\mathrm{b}}^{1}(G;
\mathbb{R})$ because the intrinsic inclusion into the uniform Solecki
subspace is continuous, and it is countable, being a discrete subgroup of a
separable metrizable group. Since $\mathcal{F}$ is a continuous open
surjection between Polish groups, it admits a Borel section, so the induced
bijective group homomorphism of the two quotients is a bijective
Borel-definable homomorphism, with Borel-definable inverse; it is moreover an
airomorphism, since $\mathcal{F}$ itself is a continuous homomorphic lift.
{prf:ref}`lem-gcl-airo2`(4) now gives
{eq}`eq-gcl-six-closed-lattice-residual-length`. Notice that this proves
preservation of the entire phantom filtration, without asserting the
existence of a continuous homomorphic lift of the inverse.

Finally, $\Lambda\subseteq B_{\mathrm{b}}^{1}(G;\mathbb{R})$ plainly implies
both lattice conditions. Condition {eq}`eq-gcl-six-integral-positive-systole`
excludes integral infinitesimals and makes $\varpi(\Lambda)$ uniformly
discrete, and hence closed.
:::

:::{prf:corollary} Bounded integral torsion and residual exponentiation, Corollary 3.46 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-six-bounded-integral-torsion-criterion

Let $G$ be a locally
compact Polish groupoid with compact unit space $X=G^{(0)}$, and suppose
that $\check{\mathrm{H}}^1(X;\mathbb{Z})=0$. Suppose also that the
coefficient homomorphism

$$
H^1(G;2\pi\mathbb{Z})\longrightarrow H^1(G;\mathbb{R})
$$

vanishes on every class represented by a bounded cocycle. This second
hypothesis holds, in particular, if every class in $H^1(G;2\pi\mathbb{Z})$
represented by a bounded cocycle is torsion. Then residual exponentiation

$$
\operatorname{Ph}^0H_{\mathrm b}^1(G;\mathbb R)
\longrightarrow\operatorname{Ph}^1H^1(G;\mathbb T)
$$ (eq-gcl-six-bounded-integral-torsion-residual-isomorphism)

is a bijective airomorphism and preserves every phantom subgroup.
In particular,

$$
\overline{\ell}_{\mathrm{b}}^1(G;\mathbb{R})\geq1 \ \text{and}\ \overline{\ell}^1(G;\mathbb{T}
)\geq1 \quad\Longrightarrow\quad \overline{\ell}_{\mathrm{b}}^1(G;\mathbb{R})=\overline{\ell}^1(G;
\mathbb{T}).
$$ (eq-gcl-six-bounded-integral-torsion-length-equality)

The numerical equality {eq}`eq-gcl-six-bounded-integral-torsion-length-equality`
also holds without the hypotheses of this corollary, by
{prf:ref}`cor-gcl-best-value-pairs-comparison`; what the present criterion
adds is the identification of the two groups with Polish covers.
In particular, the conclusion applies when $X$ is zero-dimensional and the
bounded integral classes are torsion.
:::

:::{prf:proof}
The vanishing hypothesis says precisely that every element of $Z_{\mathrm{b}
}^1(G;2\pi\mathbb{Z})$ is a real coboundary. Thus, in the notation of
{prf:ref}`prop-gcl-six-closed-integral-lattice-criterion`, one has $\Lambda\subseteq B_{\mathrm{b}}^{1}(G;\mathbb{R})$. The vanishing of $\check{
\mathrm{H}}^1(X;\mathbb{Z})$ gives the coboundary-logarithm hypothesis
{eq}`eq-gcl-six-unit-coboundary-logarithms`, so the final clause of that
proposition gives the claimed residual isomorphism, and with the
first-stage shift identities {eq}`eq-gcl-real-circle-first-stage-shift` this
yields {eq}`eq-gcl-six-bounded-integral-torsion-length-equality`.

For the stated sufficient condition, $H^1(G;\mathbb{R})$ is a real vector
space and hence has no nonzero torsion. The coefficient homomorphism
therefore kills every torsion integral class. Finally, a zero-dimensional
compact metrizable space has vanishing first Čech cohomology with
integer coefficients.
:::

(sec-gcl-scale-comparison)=
## Comparison on the phantom scale

The main statements in this section use unbarred lengths and retain the
lower successor fractions; bars reappear only in the concluding projected
corollaries. The structural calculations above identify the projected
values but do not by themselves select an exact value in a two-element
half-fibre. The missing information is supplied by the additive complexity
of the coboundary group in the original cocycle Polish group.

:::{prf:theorem} LogicArtificialis, Theorem 4.1 of {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-coefficients

Let $G$ be a locally compact Polish groupoid with compact unit space, and give the
cocycle groups $E=Z^1(G;\mathbb{R})$ and $F=Z^1(G;\mathbb{T})$ the compact-open
topology. For every $2\leq\eta<\omega_1$, $B^1(G;\mathbb{R})$ is
$\boldsymbol{\Sigma}^0_\eta$ in $E$ if and only if $B^1(G;\mathbb{T})$ is
$\boldsymbol{\Sigma}^0_\eta$ in $F$. Consequently
$\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})$ in $\omega_1^{\mathrm{Ph}}$
(Theorem 4.1 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
*Additive equivalence.*
Fix $0<a<\pi$ and set
$C_a=\{c\in Z_{\mathrm b}^1(G;\mathbb R):\|c\|_\infty\leq a\}$.
This is closed in $E$. Exponentiation $q(c)=e^{ic}$ restricts to a
homeomorphism of $C_a$ onto a closed subset of $F$: the principal
argument is uniformly continuous on the closed arc with arguments
in $[-a,a]$, and a compact-open limit of the logarithms remains a
real cocycle. The set $q(N\cap C_a)$ contains a neighbourhood of
the identity in the Polish topology of $M$, since sufficiently
small unitary transfer functions have small real logarithms.
Thus $N\in\mathbf\Sigma^0_\eta(E)$ implies that
$q(N\cap C_a)\in\mathbf\Sigma^0_\eta(F)$; countably many
translates of this set cover $M$. This proves the forward implication.

For the converse, {prf:ref}`lem-gcl-groupoid-radial-rigidity` applies to
every $c\in C_a$: if $q(tc)\in M$ for uncountably many
$t\in\mathbb R$, then $c\in B_{\mathrm b}^1(G;\mathbb R)=N$.

The map $h:C_a\times(0,1)\to F$, $h(c,t)=q(tc)$, is continuous
for compact-open topologies. The sections of $h^{-1}(M)$ are
all of $(0,1)$ for $c\in N$, and countable otherwise. If
$M\in\mathbf\Sigma^0_\eta(F)$, the nonmeager-section
category quantifier therefore gives $N\cap C_a\in\mathbf\Sigma^0_\eta(C_a)$ (Exercise 22.22 of {cite}`Kechris1995`). Since $C_a$ is closed
and $\eta\geq2$, this is the same pointclass relative to $E$.
Every real coboundary is bounded, so
$N=\bigcup_{k\geq1}k(N\cap C_a)$ belongs to
$\mathbf\Sigma^0_\eta(E)$.

*Projected equality.*
We next assemble the projected comparison from the structural results
above. Put

$$
 \bar\rho=\overline{\ell}_{\mathrm b}^1(G;\mathbb R),\qquad
 \bar\sigma=\overline{\ell}^1(G;\mathbb R),\qquad
 \bar\tau=\overline{\ell}^1(G;\mathbb T).
$$

We claim that $\bar\sigma=\bar\tau$. Suppose first that $\bar\rho>1$.
{prf:ref}`cor-gcl-bounded` gives $\bar\sigma=\bar\rho$, while
{prf:ref}`thm-gcl-value-uniform-closed-range` gives $\bar\tau>1$. Write
$\bar\rho\in\{\alpha,\alpha+\tfrac12,
\alpha+\tfrac12+\varepsilon\}$ for a countable ordinal $\alpha\geq1$.
If $\bar\rho=\alpha+\tfrac12+\varepsilon$, then
{prf:ref}`thm-gcl-groupoid-real-circle-comparison`(6) gives
$\bar\tau=\bar\rho$. If $\bar\rho=\alpha+\tfrac12$, item (4) of that
theorem and {prf:ref}`cor-gcl-best-half-level-equivalence` again give
$\bar\tau=\bar\rho$.

Suppose that $\bar\rho=\alpha$. {prf:ref}`thm-gcl-groupoid-real-circle-comparison`(3)
and {prf:ref}`cor-gcl-best-half-level-equivalence` give
$\bar\tau\in\{\alpha,\alpha+\tfrac12\}$. The second possibility is
excluded for $\alpha=1$ by
{eq}`eq-gcl-value-level-one-equivalence`. It is also excluded when $\alpha$ is
a limit: the projection fixes $\alpha$, and the bounded normalisation would
force the bounded residual to have phantom length $\alpha$, contrary to
{prf:ref}`lem-gcl-bounded-residual-no-pure-limit`. Otherwise $\alpha\geq2$ is
a successor. Write $\alpha=1+\xi$, with $\xi=\alpha-1$ when $\alpha$ is finite
and $\xi=\alpha$ otherwise, so that $\xi=\gamma+1$ is a successor. Let
$\widehat E/\widehat N$ and $\widehat F/\widehat M$ denote the real and
circle first residual covers of
[](#sec-gcl-real-circle-comparison), and write
$\widehat E_\zeta=s_\zeta^{\widehat N}(\widehat E)$ and
$\widehat F_\zeta=s_\zeta^{\widehat M}(\widehat F)$. If
$\bar\tau=\alpha+\tfrac12$, the first-stage identities
{eq}`eq-gcl-real-circle-first-stage-shift` give

$$
 \overline{\ell}_{\mathrm{Ph}}(\widehat E/\widehat N)=\xi,
 \qquad
 \overline{\ell}_{\mathrm{Ph}}(\widehat F/\widehat M)=\xi+\tfrac12.
$$

Thus $\widehat E_\xi=\widehat N$, whereas
{prf:ref}`prop-gcl-groupoid-successor-termination` gives
$\widehat F_\xi=\widehat M$, a contradiction. Hence
$\bar\sigma=\bar\tau$ when $\bar\rho>1$.

If $\bar\rho\leq1$, the bounded-real denominator is uniformly closed.
{prf:ref}`prop-gcl-first-uniform-solecki-subgroups` and
{prf:ref}`thm-gcl-value-uniform-closed-range` give
$\bar\sigma,\bar\tau\leq1$. Their thresholds at $0$, $\tfrac12$, and
$\tfrac12+\varepsilon$ agree by
{prf:ref}`thm-gcl-compact-open-real-closed-range`,
{prf:ref}`prop-gcl-value-zero-half-equivalence`, and
{prf:ref}`prop-gcl-exc-real-circle-difference-threshold`, respectively.
These three tests force $\bar\sigma=\bar\tau$, proving the claim.

*Recovery of the unprojected equality.*
All fibres of $\pi_{\mathrm c}$ are singletons except the pairs
$\{\sigma+\tfrac12-\varepsilon,\sigma+\tfrac12\}$ with $\sigma$ a
successor. In such a fibre the length already exceeds $\sigma$, so the
multiplicative half of $\Gamma_{\sigma+\frac12-\varepsilon}$ is excluded and
membership reduces to the additive test; the preceding additive equivalence
at $\eta=1+\sigma+1$ then distinguishes the two possibilities in the same
way on both sides. Hence the unprojected lengths are equal as well.
:::

*Proof summary.* On the closed set of bounded cocycles of norm at most $a<\pi$,
exponentiation $c\mapsto e^{ic}$ is a homeomorphism onto a closed set of circle
cocycles whose image of the real coboundaries contains an identity neighbourhood
of the circle coboundaries; countably many translates give the forward
implication. For the converse, a real cocycle $c$ with $e^{itc}$ a circle
coboundary for uncountably many $t$ is a coboundary, and the category quantifier
transfers the Borel class back. The equality of the lengths is first proved up to
the projection that identifies $\sigma+\tfrac12-\varepsilon$ with
$\sigma+\tfrac12$ for successors $\sigma$, from a stagewise comparison of the
canonical filtrations under exponentiation; the additive equivalence then
separates the two values in each identified pair.

:::{prf:lemma} The uniform first-stage shift, Lemma 4.2 of {cite}`LupiniGroupoidLength2026`
:label: lem-gcl-uniform-shift

Let $M$ be the real or circle coboundary group in its compact-open
cocycle group $F$, and suppose $\ell_{\mathrm{Ph}}(F/M)>1$.
Let $Y=s_1^M(F)$ with its canonical uniform topology, and put
$b=\ell_{\mathrm{Ph}}(Y/M)$. Then either

$$
 \ell_{\mathrm{Ph}}(F/M)=1+b,
 \qquad\text{or}\qquad
 \bigl(\ell_{\mathrm{Ph}}(F/M),b\bigr)
                     =(\tfrac32-\varepsilon,\tfrac12).
$$
:::

:::{prf:proof}
Write

$$
 \hat b=\ell_{\mathrm{Ph}}(F/M),\qquad
 \pi=\pi_{\mathrm c}.
$$

Canonical iteration gives
$s_{1+\xi}^M(F)=s_\xi^M(Y)$, with equality of the canonical Polish
topologies. Hence, for every $\xi<\omega_1$ and
$i\in\{0,\tfrac12,\tfrac12+\varepsilon\}$,

$$
 \hat b\leq1+\xi+i
 \quad\Longleftrightarrow\quad
 b\leq\xi+i.
$$

It follows that

$$
 \pi(\hat b)=1+\pi(b).
$$ (eq-gcl-projected-shift)

We make explicit what remains hidden by this projection. The map
$p\mapsto1+p$ is an order isomorphism from $\omega_1^{\mathrm{Ph}}$ onto
the part of the scale at least $1$, with the single value
$\tfrac32-\varepsilon$ omitted. Indeed, every symbol shifts back by one
except this one: it would require the nonexistent symbol
$\tfrac12-\varepsilon$, whose lower ordinal index would be zero rather than
a successor. Moreover, the only nonsingleton fibres of $\pi$ are

$$
 \{\alpha+\tfrac12-\varepsilon,\alpha+\tfrac12\},
 \qquad \alpha\text{ a successor ordinal}.
$$

Thus {eq}`eq-gcl-projected-shift` already implies
$\hat b=1+b$ except possibly when the two sides lie in corresponding
nonsingleton fibres, or when $b=\tfrac12$ and
$\hat b\in\{\tfrac32-\varepsilon,\tfrac32\}$. The latter case gives either
$\hat b=1+b$ or precisely the exceptional pair in the statement.

It remains to compare the two choices in a nonsingleton fibre. Suppose
$\pi(b)=\alpha+\tfrac12$ for a successor $\alpha$, and put

$$
 \eta=1+\alpha+1\geq3.
$$

Since $\pi(b)=\alpha+\tfrac12$, both candidate values exceed $\alpha$, so
the multiplicative half of the lower fractional class is excluded and the
lower-fractional clause in the phantom-length/Borel-class dictionary reduces
to the additive tests:

$$
\begin{aligned}
b=\alpha+\tfrac12-\varepsilon
 &\quad\Longleftrightarrow\quad
 M\in\mathbf\Sigma^0_\eta(Y),
\end{aligned}
$$ (eq-gcl-residual-lower-test)

$$
\begin{aligned}
\hat b=(1+\alpha)+\tfrac12-\varepsilon
 &\quad\Longleftrightarrow\quad
 M\in\mathbf\Sigma^0_{1+\eta}(F).
\end{aligned}
$$ (eq-gcl-covering-lower-test)

These two additive tests are equivalent. For one direction, uniform closed
balls in $Y$ are compact-open closed in $F$. Since $Y$ is separable in its
uniform topology, every $Y$-open set is the trace of a
$\mathbf\Sigma^0_2$ subset of $F$; induction on the Borel rank shows that
every relatively $\mathbf\Sigma^0_\eta$ subset of $Y$ is the trace of a
$\mathbf\Sigma^0_{1+\eta}$ subset of $F$. The first Solecki subgroup $Y$ is
$\mathbf\Pi^0_3$ in $F$ (Lemma 2.3 of {cite}`Solecki1999`); since
$\eta\geq3$, intersecting with $Y$ does not raise the indicated additive
class. Consequently

$$
 M\in\mathbf\Sigma^0_\eta(Y)
 \quad\Longrightarrow\quad
 M\in\mathbf\Sigma^0_{1+\eta}(F).
$$

Conversely, apply the restriction theorem
(Corollary 5.3 of {cite}`LupiniJEMS2026`) to the first Solecki stage,
with its parameters chosen so that $1+\beta=\eta$; it gives

$$
 M\in\mathbf\Sigma^0_{1+\eta}(F)
 \quad\Longrightarrow\quad
 M\in\mathbf\Sigma^0_\eta(Y).
$$

This use of the restriction theorem is unaffected by the erratum, which
itself uses Corollary 5.3 for the same additive restriction step
(proof of Amended Theorem 6.1 of {cite}`LupiniErratum2026`).
Therefore {eq}`eq-gcl-residual-lower-test` and
{eq}`eq-gcl-covering-lower-test` agree, so the two
$\varepsilon$-bits agree and $\sigma=1+b$. This exhausts all cases.
:::

:::{prf:theorem} LogicArtificialis, Theorem 4.3 of {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-value-pairs

Let $G$ be a locally compact Polish groupoid with compact unit space, and put
$\rho=\ell^1_{\mathrm b}(G;\mathbb{R})$ and $\tau=\ell^1(G;\mathbb{T})$, which
equals $\ell^1(G;\mathbb{R})$. The only possible pairs $(\rho,\tau)$ with
$\rho\neq\tau$ are

$$
(0,\tfrac12),\qquad(1,\tfrac12+\varepsilon),\qquad(\tfrac32,\tfrac32-\varepsilon).
$$

The first is realized (see also {prf:ref}`ex-la-gcl-rotation`); the second and the third
are excluded when the source map is open, so that for groupoids with open source
map $\rho>0$ implies $\rho=\tau$, and $\rho=0$ implies $\tau\in\{0,\tfrac12\}$.
Neither $\rho$ nor $\tau$ is a nonzero limit ordinal
(Theorem 4.3 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
Put $\sigma=\ell^1(G;\mathbb R)$. {prf:ref}`thm-la-gcl-coefficients`
gives $\sigma=\tau$. Let

$$
 E=Z^1(G;\mathbb R),\qquad N=B^1(G;\mathbb R),\qquad
 Y=s_1^N(E)=\operatorname{Ph}^0Z_{\mathrm b}^1(G;\mathbb R),
$$

where the last equality, including the canonical uniform topology on $Y$,
is {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`. Set

$$
 b=\ell_{\mathrm{Ph}}(Y/N).
$$

If $H_{\mathrm b}^1(G;\mathbb R)=0$, then $\rho=0$, and
{prf:ref}`prop-gcl-value-zero-half-equivalence` gives the corresponding
projected ordinary lengths in $\{0,\tfrac12\}$. These projection fibres are
singletons, so $\sigma=\tau\in\{0,\tfrac12\}$; this gives equality or the
pair $(0,\tfrac12)$.

Suppose now that $H_{\mathrm b}^1(G;\mathbb R)\ne0$. By definition,

$$
 \rho=1+b.
$$ (eq-gcl-bounded-first-residual)

If $b=0$, then $N$, which is dense in $Y$, is closed in $Y$, and hence
$Y=N$. Thus $s_1^N(E)=N$ and $\sigma\leq1$. The zero–half equivalence and
$H_{\mathrm b}^1(G;\mathbb R)\ne0$ give
$\overline{\ell}^1(G;\mathbb R)>\tfrac12$. Since $\pi_{\mathrm c}$ fixes every
value at most $1$, one has $\sigma>\tfrac12$ and hence

$$
 \sigma=\tau\in\{\tfrac12+\varepsilon,1\}.
$$

Together with {eq}`eq-gcl-bounded-first-residual`, this gives either
equality or the pair $(1,\tfrac12+\varepsilon)$.

Finally suppose $b>0$. Then $Y\ne N$, so $\sigma>1$. Apply
{prf:ref}`lem-gcl-uniform-shift` to the ordinary real cover $E/N$.
Either

$$
 \sigma=1+b=\rho,
$$

or $(\sigma,b)=(\tfrac32-\varepsilon,\tfrac12)$. In the latter case
{eq}`eq-gcl-bounded-first-residual` gives
$(\rho,\tau)=(\tfrac32,\tfrac32-\varepsilon)$. This proves the asserted
list. The pair $(0,\tfrac12)$ is realised by
{prf:ref}`ex-gcl-best-irrational-rotation`.

If the source map is open, {prf:ref}`thm-gcl-open-source-exclusion` excludes
both positive unequal pairs. Indeed, in the pair
$(1,\tfrac12+\varepsilon)$ the ordinary coboundary group belongs to
$D(\mathbf\Pi^0_2)\subseteq\mathbf\Sigma^0_3$, while in the pair
$(\tfrac32,\tfrac32-\varepsilon)$ the exact value $\tau=\tfrac32-\varepsilon$
puts the circle coboundary group in $\Gamma_{3/2-\varepsilon}\setminus\Gamma_1
=\mathbf\Sigma^0_3\setminus\mathbf\Pi^0_3$, in particular in
$\mathbf\Sigma^0_3$, in the original cocycle Polish group;
in both cases
$H_{\mathrm b}^1(G;\mathbb R)\ne0$.

Finally, suppose that $\lambda$ is a nonzero limit ordinal. If
$\rho=\lambda$, then {eq}`eq-gcl-bounded-first-residual` forces
$b=\lambda$, contrary to
{prf:ref}`lem-gcl-bounded-residual-no-pure-limit`. If $\tau=\lambda$, then
$\sigma=\lambda>1$, so {prf:ref}`lem-gcl-uniform-shift`, applied to
$E/N$, gives $\lambda=1+b$; its exceptional alternative is fractional and
therefore cannot occur. Hence again $b=\lambda$, the same contradiction.
:::

*Proof summary.* Write $Y$ for the norm closure of the real coboundaries in
the bounded cocycles, so that $\rho=1+b$ with $b=\ell_{\mathrm{Ph}}(Y/B^1(G;\mathbb{R}))$
when $H^1_{\mathrm b}(G;\mathbb{R})\neq0$. If $H^1_{\mathrm b}(G;\mathbb{R})=0$,
{prf:ref}`prop-la-gcl-zero-half` gives $\tau\in\{0,\tfrac12\}$. If $b=0$,
the real coboundaries are closed in $Y$, which forces $\tau\in\{\tfrac12+\varepsilon,1\}$.
If $b>0$, a first-stage shift lemma for the uniform topology of $Y$ gives
$\tau=1+b=\rho$, except possibly for the pair $(\tfrac32,\tfrac32-\varepsilon)$.
In the two exceptional pairs above $0$ the coboundaries are
$\boldsymbol{\Sigma}^0_3$, which {prf:ref}`thm-la-gcl-open-source` excludes for
an open source map. A lemma on the bounded residual excludes nonzero limit
values.

:::{prf:example} LogicArtificialis, Example 3.24 of {cite}`LupiniGroupoidLength2026`
:label: ex-la-gcl-rotation

Let $\vartheta$ be irrational, let $T$ be the rotation of the circle $X=\mathbb{T}$ by
$e^{2\pi i\vartheta}$ and let $G=X\rtimes_T\mathbb{Z}$. Then
$\ell^1_{\mathrm b}(G;\mathbb{R})=0$ and
$\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})=\tfrac12$, which realizes the pair
$(0,\tfrac12)$ (Example 3.24 of {cite}`LupiniGroupoidLength2026`). Indeed $G$ is
minimal, so every bounded continuous real cocycle is a coboundary
({prf:ref}`thm-gottschalk-hedlund` and {prf:ref}`thm-renault-bounded-cocycles`),
while condition (2) of {prf:ref}`thm-la-gcl-closed-range` fails for the
functions $z\mapsto\operatorname{Re}(z^{n_k})$, where the $n_k$ are the
denominators of the continued fraction convergents of $\vartheta$.
:::

:::{prf:proof}
This is {prf:ref}`ex-gcl-best-irrational-rotation`; the projected values
$0$ and $\tfrac12$ found there are the lengths themselves.
:::

:::{prf:corollary} Projected compact-open coefficient equality, Corollary 4.4 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-exc-compact-open-coefficient-equality

Let $G$ be a locally compact Polish groupoid with compact unit space. Then

$$
 \overline{\ell}^1(G;\mathbb R)=\overline{\ell}^1(G;\mathbb T).
$$

In particular, if

$$
 \bigl(\overline{\ell}_{\mathrm b}^1(G;\mathbb R),\overline{\ell}^1(G;\mathbb T)\bigr)
 =(1,\tfrac12+\varepsilon),
$$

then $\overline{\ell}^1(G;\mathbb R)=\tfrac12+\varepsilon$.
:::

:::{prf:proof}
Apply $\pi_{\mathrm c}$ to the equality in
{prf:ref}`thm-la-gcl-coefficients`.
:::

:::{prf:corollary} Projected real–circle equality and value pairs, Corollary 4.5 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-best-value-pairs-comparison

Let $G$ be a locally compact Polish groupoid with compact unit space, and put

$$
 \bar\rho=\overline{\ell}_{\mathrm b}^1(G;\mathbb R),\qquad
 \bar\tau=\overline{\ell}^1(G;\mathbb T).
$$

If $\bar\rho\geq1$ and $\bar\tau\geq1$, then
$\bar\rho=\bar\tau$. More generally, exactly one of the following holds:

1. $\bar\rho=\bar\tau$;
2. $(\bar\rho,\bar\tau)=(0,\tfrac12)$;
3. $(\bar\rho,\bar\tau)=(1,\tfrac12+\varepsilon)$.

The two lengths therefore cross the same thresholds:

$$
\bar\rho=0\Leftrightarrow\bar\tau\leq\tfrac12,\qquad
\bar\rho\leq1\Leftrightarrow\bar\tau\leq1,\qquad
\bar\rho\leq\beta\Leftrightarrow\bar\tau\leq\beta
\quad(\beta\in\omega_1^{\mathrm{Ph}},\ \beta\geq1).
$$ (eq-gcl-best-value-thresholds)
:::

:::{prf:proof}
Apply $\pi_{\mathrm c}$ to {prf:ref}`thm-la-gcl-value-pairs`. The
pair $(\tfrac32,\tfrac32-\varepsilon)$ projects to equality, and
the other two exceptional pairs are fixed. The threshold statements follow
from the resulting alternatives.
:::

:::{prf:corollary} Groupoids with open source map and Cartan pairs, Corollary 4.6 of {cite}`LupiniGroupoidLength2026`
:label: cor-gcl-open-source-cartan-value-pairs

Let $G$ be a locally compact Polish groupoid with compact unit space and
open source map. Put $\bar\rho=\overline{\ell}_{\mathrm b}^1(G;\mathbb R)$ and
$\bar\tau=\overline{\ell}^1(G;\mathbb T)$. Then

$$
 \bar\rho=\bar\tau\qquad\text{or}\qquad
 (\bar\rho,\bar\tau)=(0,\tfrac12).
$$

Moreover,

$$
 \bar\rho>0\quad\Longrightarrow\quad
 \overline{\ell}_{\mathrm b}^1(G;\mathbb R)=\overline{\ell}^1(G;\mathbb R)=\overline{\ell}^1(G;\mathbb T),
 \qquad
 \bar\rho=1\quad\Longleftrightarrow\quad\bar\tau=1.
$$

When $G$ is the Weyl groupoid of a separable unital Cartan pair $(A,D)$,
these projected conclusions hold. There is, moreover, the following
operator-algebraic conclusion in $\omega_1^{\mathrm{Ph}}$. If
$\ell^1(G;\mathbb T)\geq1$, equivalently
$\ell_{\mathrm b}^1(G;\mathbb R)>0$, then

$$
 \ell_{\mathrm b}^1(G;\mathbb R)
 =\ell^1(G;\mathbb R)
 =\ell^1(G;\mathbb T)
 =\ell_{\mathrm{aut}}(A)
 =\ell_{\mathrm{Aut}}(A|D)
 =\ell_{\mathrm{Aut}}(A).
$$

Here $\ell_{\mathrm{aut}}(A)$ is the absolute derivation length of
Definition 6.3 of {cite}`LupiniDerivationLength2026`, while the last two terms are
the setwise relative and absolute automorphism lengths; these are the
operator-algebraic coordinates $d,p,q$ of
Section 2 of {cite}`LupiniCartanLength2026`. The five
terms obtained by omitting the auxiliary ordinary-real length
$\ell^1(G;\mathbb R)$ are the coordinates of the dynamical length of
$(A,D)$. In particular, the pair

$$
 \bigl(\ell_{\mathrm b}^1(G;\mathbb R),\ell^1(G;\mathbb T)\bigr)
 =(1,\tfrac12+\varepsilon)
$$

never occurs for a separable unital Cartan pair.
:::

:::{prf:proof}
{prf:ref}`thm-la-gcl-value-pairs` and
{prf:ref}`cor-gcl-exc-compact-open-coefficient-equality` give the groupoid
assertions. For a separable Cartan pair, Renault's reconstruction theorem
(Theorem 5.9 of {cite}`Renault2008`) gives a second countable, locally
compact Hausdorff, topologically principal étale Weyl groupoid $G$, with
a twist $\Sigma$ and an identification

$$
 (A,D)\cong\bigl(C_r^*(G;\Sigma),C_0(G^{(0)})\bigr).
$$

Its source map is a local homeomorphism, hence open. When $A$ is
unital, $D$ is unital and $G^{(0)}$ is compact, so the preceding conclusions
apply. Moreover, a Hausdorff étale groupoid that is topologically
principal is effective, so this Weyl groupoid also satisfies the
effectiveness hypothesis in the cited operator-algebraic comparison. The
open-source conclusion of {prf:ref}`thm-la-gcl-value-pairs`, together
with the operator-algebraic comparisons in
Theorem 4.1(4) of {cite}`LupiniCartanLength2026`, gives
equality of the bounded-real, circle, and three operator-algebraic lengths when
$\ell^1(G;\mathbb T)\geq1$; {prf:ref}`thm-la-gcl-coefficients`
inserts the auxiliary ordinary-real term.
:::

:::{prf:corollary} LogicArtificialis, Corollary 4.6 of {cite}`LupiniGroupoidLength2026`
:label: cor-la-gcl-cartan

Let $A$ be a separable unital C*-algebra, let $D$ be a Cartan subalgebra of $A$
(Definition 5.1 of {cite}`Renault2008`), and let $G$ be the Weyl groupoid of the pair
$(A,D)$ (Definition 4.11 of {cite}`Renault2008`). Then $G$ is a second countable,
locally compact Hausdorff, topologically principal étale groupoid
(Theorem 5.9 of {cite}`Renault2008`), whose unit space, the spectrum of $D$, is compact
because $D$ contains the unit of $A$; so the conclusions of
{prf:ref}`thm-la-gcl-value-pairs` for open source maps hold. If moreover
$\ell^1(G;\mathbb{T})\geq1$, equivalently $\ell^1_{\mathrm b}(G;\mathbb{R})>0$, then

$$
\ell^1_{\mathrm b}(G;\mathbb{R})=\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})
=\ell_{\mathrm{aut}}(A)=\ell_{\mathrm{Aut}}(A),
$$

and these also equal the setwise relative automorphism length
$\ell_{\mathrm{Aut}}(A|D)$ of Section 2 of {cite}`LupiniCartanLength2026`. In
particular the pair $(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))
=(1,\tfrac12+\varepsilon)$ never occurs for a separable unital Cartan pair
(Corollary 4.6 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
The groupoid assertions are those of {prf:ref}`thm-la-gcl-value-pairs` for groupoids
with open source map, and the rest is
{prf:ref}`cor-gcl-open-source-cartan-value-pairs`.
:::

*Proof summary.* By Renault's reconstruction theorem $(A,D)$ is the reduced
C*-algebra of a twist over its Weyl groupoid, with $D$ the functions on the unit
space; the groupoid is étale, so its source map is open, and its unit space is
compact because $D$ is unital. Being Hausdorff and topologically principal, it is
effective ({prf:ref}`prop-effective-topologically-principal`). The
groupoid assertions are {prf:ref}`thm-la-gcl-value-pairs`, and the
operator-algebraic equalities follow from the comparison of cohomological,
derivation and automorphism lengths in Theorem 4.1(4) of {cite}`LupiniCartanLength2026`
together with {prf:ref}`thm-la-gcl-coefficients`.

:::{prf:remark} Exactness of the additional initial test
:label: rem-gcl-exactness-of-the-additional-initial-test

Write $\rho=\ell_{\mathrm b}^1(G;\mathbb R)$ and
$\tau=\ell^1(G;\mathbb T)$. For a compact-unit groupoid with
$\rho=3/2$, equip
$Z^1(G;\mathbb R)$ with the compact-open topology. The projected ordinary
length is $3/2$.
Consequently

$$
 \tau=3/2-\varepsilon
 \quad\Longleftrightarrow\quad
 B^1(G;\mathbb R)\in\mathbf\Sigma^0_3\bigl(Z^1(G;\mathbb R)\bigr),
$$

and failure of this membership gives $\tau=3/2$.
This is the exact test in $Z^1(G;\mathbb R)$ left by the general first-stage
shift. It cannot be discarded by formal left addition. For groupoids
with open source map, {prf:ref}`thm-gcl-open-source-exclusion`
supplies its exclusion.
At higher successor bases the uniform change-of-topology argument
in {prf:ref}`lem-gcl-uniform-shift` handles the lower
fractional values as well.
:::

(sec-gcl-compact-scattered-unit-spaces)=
### Compact scattered unit spaces

A topological space is *scattered* if each of its nonempty subsets has an
isolated point. When the unit space is compact and scattered, the real
coboundaries form the image of a space of continuous functions on a countable
compact space, and classical rigidity of such operators leaves only ordinal
values of the real lengths, which are moreover not limits. A Banach space is
*$c_0$-saturated* if each of its infinite-dimensional closed subspaces
contains a closed subspace isomorphic to $c_0$.

:::{prf:theorem} Real rigidity, Theorem 3.3 of {cite}`LupiniScattered2026`
:label: thm-gcl-scattered-real-rigidity

Let $G$ be a locally compact Polish groupoid whose unit space $G^{(0)}$ is
compact and scattered. Then each of $\ell^1_{\mathrm b}(G;\mathbb R)$ and
$\ell^1(G;\mathbb R)$ is either $0$ or a countable successor ordinal
$\beta+1$.
:::

:::{prf:proof}
Put $K=G^{(0)}$, $I=C(K,\mathbb R)^G$ and $U=C(K,\mathbb R)/I$, a separable Banach
space with the quotient norm, and let $N=B^1(G;\mathbb R)$, a Banach space for the
norm $\|\partial f\|_N=\operatorname{dist}(f,I)$ that gives its Polish topology.
The coboundary map induces an isometric isomorphism $U\to N$.

*The space $U$ is $c_0$-saturated.* The space $K$ is compact metrizable, being
the unit space of a locally compact Polish groupoid. By
{prf:ref}`thm-cantor-bendixson-second-countable`, $K=V\cup D$ with $V$
countable and $D$ perfect; a nonempty perfect set has no isolated point, so
$D=\varnothing$ and $K$ is countable. By
{prf:ref}`lem-dlc-op-lem-fiber-quotient-norm`, $U$ is isometric to a closed
subspace of $C(F_\pi,\mathbb R)$, where $F_\pi$ is a closed subset of $K^2$, hence a
countable compact metrizable space. A countable compact Hausdorff space is
scattered: each nonempty closed subset is a countable compact Hausdorff space,
which has an isolated point by the Baire category theorem. Thus every
infinite-dimensional closed subspace of $C(F_\pi,\mathbb R)$ contains a closed
subspace isomorphic to $c_0$
(Main Theorem 11, implication from (a) to (d) of {cite}`LotzPeckPorta1979`), and so does
every infinite-dimensional closed subspace of $U$.

*Terminal stages.* Let $Y$ be a separable Fréchet space containing $N$,
with continuous inclusion, and write $Y_\gamma=s_\gamma^N(Y)$ for the canonical
stages. By {prf:ref}`thm-cc-characterize-solecki-frechet`, each $Y_\gamma$ is a
Fréchet subspace of $Y$, so its canonical topology is that of a separable
Fréchet space; $N$ is dense in $Y_\gamma$, and the inclusion of $N$ into
$Y_\gamma$ is continuous, since both are Polish subgroups of $Y$ and a Borel
homomorphism between Polish groups is continuous (Theorem 9.10 of {cite}`Kechris1995`).
We show that $\xi=\ell_{\mathrm{Ph}}(Y/N)$ is $0$ or a countable successor ordinal.

Suppose first that $\xi$ is fractional, with base $\gamma$; that is,
$\xi\in\{\gamma+\tfrac12,\gamma+\tfrac12+\varepsilon\}$, or $\gamma$ is a successor
and $\xi=\gamma+\tfrac12-\varepsilon$. In the first two cases the thresholds of
[](#sec-gcl-groups-with-a-polish-cover) give
$N\in D(\mathbf\Pi^0_2)(Y_\gamma)$. In the third,
$\ell_{\mathbf\Delta}(Y/N)\leq\gamma+\tfrac12-\varepsilon$, so $N$ is
$\mathbf\Pi^0_{1+\gamma+1}$ or $\mathbf\Sigma^0_{1+\gamma+1}$ in $Y$, and
{prf:ref}`cor-cc-relativize`, applied with the subgroup $N$ and the indices
$\gamma$ and $1$, makes $N$ a $\mathbf\Pi^0_2$ or $\mathbf\Sigma^0_2$ subset of
$Y_\gamma$; in all cases $N\in D(\mathbf\Pi^0_2)(Y_\gamma)\subseteq
\mathbf\Sigma^0_3(Y_\gamma)$. Since $\xi>\gamma$, $Y_\gamma\neq N$. The map
$U\to Y_\gamma$ induced by the coboundary is a continuous linear injection of a
separable $c_0$-saturated Banach space into a separable Fréchet space, with
image $N$. {prf:ref}`lem-dlc-op-lem-c0-small-image` makes $N$ closed in
$Y_\gamma$; being dense, it equals $Y_\gamma$, a contradiction. So $\xi$ is an
ordinal.

Suppose next that $\xi=\lambda$ is a nonzero limit ordinal. Then
$Y_\lambda=N$, whose canonical topology is its Banach topology, so the stage
$s_\lambda^N(Y)$ is a Banach space and {prf:ref}`prop-cc-banachable-limit`
gives $s_\beta^N(Y)=N$ for some $\beta<\lambda$, that is,
$\xi\leq\beta<\lambda$, a contradiction. Hence $\xi$ is $0$ or a successor.

*The two lengths.* For $Y=Z^1(G;\mathbb R)$, a separable Fréchet space for
the compact-open topology, $\ell^1(G;\mathbb R)=\ell_{\mathrm{Ph}}(Y/N)$ is $0$ or a
countable successor ordinal. For the bounded-real length, let $Y$ be the norm
closure of $N$ in $Z^1_{\mathrm b}(G;\mathbb R)$, a separable Banach space
containing $N$ continuously, since $\|\partial f\|_\infty\leq2\|\partial f\|_N$. If
$H^1_{\mathrm b}(G;\mathbb R)=0$, then $\ell^1_{\mathrm b}(G;\mathbb R)=0$. Otherwise
$\ell^1_{\mathrm b}(G;\mathbb R)=1+\xi$ with $\xi=\ell_{\mathrm{Ph}}(Y/N)$
({prf:ref}`def-la-bounded-cohomological-length`); since $\xi$ is $0$ or a
successor ordinal, so is $1+\xi$ a successor ordinal. The argument is that of
Theorem 3.3 of {cite}`LupiniScattered2026`; its potential quotient
(Lemma 3.1 of {cite}`LupiniScattered2026`) is the isometry of
{prf:ref}`lem-dlc-op-lem-fiber-quotient-norm`, and its operator-range input
(Lemma 3.2 of {cite}`LupiniScattered2026`) is the case of
{prf:ref}`lem-dlc-op-lem-c0-small-image` with
$D(\mathbf\Pi^0_2)$ ranges and domains embedded in $C(\Omega,\mathbb R)$ for a
scattered compact space $\Omega$.
:::

(sec-gcl-open-realisation-problems)=
### Open realisation problems

:::{prf:remark} Problem: The initial lower-fractional discrepancy
:label: rem-gcl-initial-lower-fractional-realization

Does there exist a locally compact Polish groupoid $G$ with compact
unit space such that

$$
 \bigl(\ell_{\mathrm b}^1(G;\mathbb R),\ell^1(G;\mathbb T)\bigr)
             =(\tfrac32,\tfrac32-\varepsilon)?
$$
:::

{prf:ref}`thm-gcl-open-source-exclusion` excludes this pair whenever
the source map is open, hence in particular for Weyl groupoids of
Cartan pairs. The other unresolved unequal pair is
$(1,1/2+\varepsilon)$, already posed in
Question {prf:ref}`rem-gcl-nonopen-exceptional-realization`. Any realisation
of either pair must have a non-open source map (equivalently, a non-open
range map).
Together these are the only unresolved unequal-pair possibilities in
{prf:ref}`thm-la-gcl-value-pairs`. The pair $(0,1/2)$ is realised.
These questions concern failure of equality between the two lengths;
determining which common fractional values $(L,L)$ occur is a separate
realisation problem.

:::{prf:remark} The two exceptional pairs
:label: rem-la-gcl-open-problems

The preprint asks whether a locally compact Polish groupoid with compact unit
space realizes either of the pairs
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(1,\tfrac12+\varepsilon)$
or $(\tfrac32,\tfrac32-\varepsilon)$; by {prf:ref}`thm-la-gcl-open-source` such a
groupoid would have a source map that is not open
(Question 3.44 and Problem 4.8 of {cite}`LupiniGroupoidLength2026`). A later preprint
of LogicArtificialis answers both questions: the first pair is realized by a
principal groupoid on the circle whose source map is not open
({prf:ref}`thm-la-dlc-exceptional-pair`), and the second pair never occurs
({prf:ref}`cor-la-dlc-no-lower-pair`).
:::
