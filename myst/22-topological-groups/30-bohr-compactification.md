(sec-bohr-compactification)=
# The Bohr compactification and minimally almost periodic groups

The Bohr compactification of a topological group is the largest compact group that contains a dense image of the group under a
continuous homomorphism. For example, the group $\mathbb{Z}$ of integers has homomorphisms with dense image to infinite
compact groups, such as the circle, in which the multiples of an irrational rotation are dense, and all these compact groups are quotients
of the Bohr compactification of $\mathbb{Z}$. At the other extreme are the minimally almost periodic groups, for which this largest
compact group is trivial.

This page contains the following statements.

- {prf:ref}`def-bohr-compactification`: the Bohr compactification.
- {prf:ref}`thm-compact-group-representations`: finite-dimensional unitary representations separate the points of
  a compact group.
- {prf:ref}`thm-bohr-compactification`: existence, uniqueness, and a construction of the Bohr compactification.
- {prf:ref}`def-minimally-almost-periodic`: minimally and maximally almost periodic groups.
- {prf:ref}`prop-minimally-almost-periodic-criteria`: characterisations of minimally almost periodic groups.
- {prf:ref}`prop-minimally-almost-periodic-permanence`: dense images, unions, extreme amenability, and
  connected groups of finite exponent.
- {prf:ref}`ex-minimally-almost-periodic`: classical limit groups and free Boolean groups.
- {prf:ref}`thm-bohr-locally-compact-abelian`: the Bohr compactification of a locally compact abelian group as a
  dual group.
- {prf:ref}`def-bohr-topology`: the Bohr topology and Bohr neighbourhoods.
- {prf:ref}`prop-bohr-topology`: a basis of Bohr neighbourhoods of the identity.
- {prf:ref}`ex-bohr-integers`: the integers.

Compact groups are Hausdorff, and other topological groups are not assumed to be so. The group of unitary $d\times d$
matrices is $U(d)$, and a continuous homomorphism $G\to U(d)$ with $d\geq1$ is a finite-dimensional unitary
representation of $G$ ({prf:ref}`def-unitary-representation`). A homomorphism is *trivial* if it maps every element to the identity. On this page the circle group $\mathbb{T}$ is
identified with $U(1)$, the group of complex numbers of absolute value $1$.

## The Bohr compactification

:::{prf:definition} Bohr compactification
:label: def-bohr-compactification

Let $G$ be a topological group. A *Bohr compactification* of $G$ is a compact group $bG$ with a continuous homomorphism
$b\colon G\to bG$ whose image is dense, such that for every continuous homomorphism $f\colon G\to K$ to a compact group $K$
there is exactly one continuous homomorphism $\bar f\colon bG\to K$ with $\bar f\circ b=f$.
:::

:::{prf:theorem} Finite-dimensional representations of compact groups
:label: thm-compact-group-representations

Let $K$ be a compact group and let $k\in K$ be different from the identity. Then there are $d\geq1$ and a continuous
homomorphism $\pi\colon K\to U(d)$ with $\pi(k)\neq1$.
:::

:::{prf:proof}
Suppose that $\pi(k)=1$ for every continuous homomorphism $\pi$ from $K$ to a group $U(d)$. Let $m$ be the Haar measure of
$K$ with $m(K)=1$, which is invariant under left and right translations ({prf:ref}`thm-haar-integral`). Let $V$ be a
neighbourhood of the identity $e$ with $V=V^{-1}$ and $k\notin VV$. Since $K$ is completely regular
({prf:ref}`thm-groups-completely-regular`), there is a continuous function $\psi\colon K\to[0,1]$ with $\psi(e)=1$ and
$\psi=0$ outside $V$. Let $\varphi(x)=\psi(x)\psi(x^{-1})$, so that $\varphi(x^{-1})=\varphi(x)$. For $f\in L^2(K,m)$ and
$x\in K$ let

$$
(Tf)(x)=\int_K\varphi(y^{-1}x)f(y)\,dm(y).
$$

*The operator $T$ is compact and self-adjoint on $L^2(K,m)$, and its values are continuous functions.* Let $x_0\in K$
and $\varepsilon>0$. By the tube lemma ({prf:ref}`thm-tube-lemma`) there is a neighbourhood $U$ of $x_0$ with
$|\varphi(y^{-1}x)-\varphi(y^{-1}x_0)|<\varepsilon$ for all $x\in U$ and $y\in K$. Then
$|(Tf)(x)-(Tf)(x_0)|\leq\varepsilon\|f\|_2$ for $x\in U$, and $|(Tf)(x)|\leq\|f\|_2$ for every $x$, since $m(K)=1$. So the
functions $Tf$ with $\|f\|_2\leq1$ form a bounded equicontinuous set of continuous functions. This set has compact closure in the
space of continuous functions with the maximum norm ({prf:ref}`thm-arzela-ascoli`), and hence in $L^2(K,m)$. So $T$ is
compact. It is self-adjoint because $\varphi(y^{-1}x)=\varphi(x^{-1}y)$ is real.

*The eigenspaces of $T$.* For $g\in K$ let $(\lambda(g)f)(x)=f(g^{-1}x)$. This defines a homomorphism from $K$ to the
unitary group of $L^2(K,m)$. The substitution $y\mapsto gy$ shows that $T\lambda(g)=\lambda(g)T$. Let $c\neq0$ and let $E_c$ be the
space of the $f\in L^2(K,m)$ with $Tf=cf$. It is finite-dimensional ({prf:ref}`thm-riesz-compact`), it is invariant under all
$\lambda(g)$, and it consists of (classes of) continuous functions, since $f=c^{-1}Tf$. If $f$ is continuous, then
$\lambda(g)f$ converges to $f$ uniformly as $g$ tends to $e$, by the tube lemma. So $g\mapsto\lambda(g)|_{E_c}$ is a continuous homomorphism from
$K$ to the unitary group of the finite-dimensional space $E_c$. By our assumption $\lambda(k)f=f$ for every $f\in E_c$.

*Conclusion.* Let $E$ be the closed linear span of the spaces $E_c$ with $c\neq0$. Since $T$ is self-adjoint and maps $E$ to
$E$, it maps $E^\perp$ to $E^\perp$. The restriction $T'$ of $T$ to $E^\perp$ is compact ({prf:ref}`prop-compact-restriction`)
and self-adjoint. If $T'$ were not $0$, then $T'-cI$ would not be invertible for $c=\|T'\|$ or for $c=-\|T'\|$
({prf:ref}`prop-rayleigh-norm`(iii)), and $c$ would be an eigenvalue of $T'$ by the Fredholm alternative
({prf:ref}`thm-fredholm-alternative`). This is impossible, since $E^\perp$ contains no eigenvector of $T$ with nonzero eigenvalue. So
$T$ vanishes on $E^\perp$ and $T(L^2(K,m))\subseteq E$. Hence $\lambda(k)T\varphi=T\varphi$ in $L^2(K,m)$. Both sides are continuous
functions, and nonempty open sets have positive measure, so $(T\varphi)(k^{-1}x)=(T\varphi)(x)$ for every $x\in K$. For $x=e$ this gives

$$
\int_K\varphi(y^{-1}k^{-1})\varphi(y)\,dm(y)=\int_K\varphi(y^{-1})\varphi(y)\,dm(y)=\int_K\varphi(y)^2\,dm(y)>0 .
$$

So there is $y\in V$ with $y^{-1}k^{-1}\in V$. Then $k^{-1}=y(y^{-1}k^{-1})\in VV$, and $k\in(VV)^{-1}=VV$, a contradiction.
:::

:::{prf:theorem} Existence and uniqueness
:label: thm-bohr-compactification

Let $G$ be a topological group.

1. Let $R$ be the set of the continuous homomorphisms $\rho\colon G\to U(d_\rho)$ with $d_\rho\geq1$. The closure of the image
   of the homomorphism

   $$
     G\to\prod_{\rho\in R}U(d_\rho),\qquad g\mapsto(\rho(g))_{\rho\in R},
   $$

   with this homomorphism as the map $b$, is a Bohr compactification of $G$.
1. If $b\colon G\to bG$ and $b'\colon G\to b'G$ are Bohr compactifications of $G$, there is exactly one isomorphism of topological groups
   $h\colon bG\to b'G$ with $h\circ b=b'$.
:::

:::{prf:proof}
(i) The product $P$ of the compact groups $U(d_\rho)$ is a compact group by Tychonoff's theorem ({prf:ref}`thm-tychonoff`).
Let $b\colon G\to P$ be the given homomorphism. It is continuous, and the closure $bG$ of $b(G)$ is a closed subgroup of $P$
({prf:ref}`prop-closures-in-groups`), hence a compact group. Let $f\colon G\to K$ be a continuous homomorphism to a compact
group. Let $R'$ be the set of the continuous homomorphisms $\pi\colon K\to U(d_\pi)$ with $d_\pi\geq1$, and let
$j\colon K\to\prod_{\pi\in R'}U(d_\pi)$ be the continuous homomorphism $k\mapsto(\pi(k))_\pi$. It is injective by
{prf:ref}`thm-compact-group-representations`, so it is a homeomorphism of the compact space $K$ onto a closed subset of
the product ({prf:ref}`thm-compact-sets-hausdorff`). If $\pi\in R'$, then $\pi\circ f\in R$, and

$$
p\colon P\to\prod_{\pi\in R'}U(d_\pi),\qquad(u_\rho)_{\rho\in R}\mapsto(u_{\pi\circ f})_{\pi\in R'},
$$

is a continuous homomorphism with $p\circ b=j\circ f$. So $p(bG)$ is contained in the closure of $j(f(G))$, and hence in
$j(K)$. The homomorphism $\bar f=j^{-1}\circ p|_{bG}$ is continuous and satisfies $\bar f\circ b=f$. It is the only one, because
$b(G)$ is dense in $bG$ and $K$ is Hausdorff.

(ii) The universal properties give exactly one continuous homomorphism $h\colon bG\to b'G$ with $h\circ b=b'$ and exactly one
$h'\colon b'G\to bG$ with $h'\circ b'=b$. Then $h'\circ h\circ b=b$, so $h'\circ h$ is the identity by uniqueness, and in the same way
$h\circ h'$ is the identity.
:::

So one speaks of the Bohr compactification $bG$ of $G$. If $G$ is compact, it is its own Bohr compactification. In general $b$ need not be
injective, and it is a homeomorphism onto its image only for the groups that have a compact completion.

## Minimally almost periodic groups

:::{prf:definition} Minimally and maximally almost periodic groups
:label: def-minimally-almost-periodic

Let $G$ be a topological group. It is *minimally almost periodic* if every continuous homomorphism $G\to U(d)$ with
$d\geq1$ is trivial. It is *maximally almost periodic* if for every $g\in G$ different from the identity there is a
continuous homomorphism $\rho\colon G\to U(d)$ with $d\geq1$ and $\rho(g)\neq1$.
:::

For locally compact groups, {prf:ref}`prop-minimally-almost-periodic-criteria`(i) shows that the second notion is that of
{prf:ref}`def-moore-group`.

:::{prf:proposition} Characterisations
:label: prop-minimally-almost-periodic-criteria

Let $G$ be a topological group with Bohr compactification $b\colon G\to bG$.

1. The kernel of $b$ is the intersection of the kernels of the continuous homomorphisms $G\to U(d)$ with $d\geq1$. So $G$ is maximally
   almost periodic if and only if $b$ is injective.
1. The following are equivalent: (a) $G$ is minimally almost periodic; (b) every continuous homomorphism from $G$ to a compact group is
   trivial; (c) the group $bG$ is trivial.
1. If $G$ is abelian, then $G$ is minimally almost periodic if and only if every continuous homomorphism from $G$ to $\mathbb{T}$ is
   trivial, and maximally almost periodic if and only if these homomorphisms separate the points of $G$.
:::

:::{prf:proof}
(i) This follows from the construction of $bG$ in {prf:ref}`thm-bohr-compactification`(i).

(ii) If (a) holds, $b(G)$ is trivial by (i), and $bG$ is trivial because $b(G)$ is dense and $bG$ is Hausdorff. If (c) holds,
every continuous homomorphism from $G$ to a compact group is trivial, since it factors through $bG$. The groups $U(d)$ are compact, so (b)
implies (a).

(iii) Let $G$ be abelian and $\rho\colon G\to U(d)$ a continuous homomorphism. The matrices $\rho(g)$ and their adjoints
$\rho(g^{-1})$ commute with one another, so the self-adjoint matrices $\rho(g)+\rho(g)^*$ and $i(\rho(g)-\rho(g)^*)$ with
$g\in G$ commute. By {prf:ref}`thm-simultaneous-diagonalisation` there is a unitary matrix $u$ such that all matrices
$u\rho(g)u^{-1}$ are diagonal. Their entries are continuous homomorphisms $\chi_1,\dots,\chi_d$ from $G$ to $\mathbb{T}$, and
$\rho(g)=1$ if and only if $\chi_i(g)=1$ for every $i$. Both statements follow.
:::

:::{prf:proposition} Sufficient conditions
:label: prop-minimally-almost-periodic-permanence

Let $G$ be a topological group.

1. If there is a continuous homomorphism with dense image from a minimally almost periodic group to $G$, then $G$ is minimally almost
   periodic.
1. If $G$ has a set of minimally almost periodic subgroups whose union generates a dense subgroup of $G$, then $G$ is minimally almost
   periodic.
1. If $G$ is extremely amenable, then it is minimally almost periodic.
1. If $G$ is connected and there is $n\geq1$ such that $g^n$ is the identity for every $g\in G$, then $G$ is minimally almost periodic.
1. If $G$ is minimally almost periodic, and if it is compact or if it is locally compact and abelian, then $G$ is trivial.
:::

:::{prf:proof}
Let $\rho\colon G\to U(d)$ be a continuous homomorphism with $d\geq1$. The kernel of $\rho$ is closed.

(i), (ii) If $f\colon H\to G$ is a continuous homomorphism and $H$ is minimally almost periodic, then $\rho\circ f$ is trivial. So
the kernel of $\rho$ contains the closure of $f(H)$. For (ii), apply this to the inclusions of the given subgroups: the kernel of
$\rho$ contains all of them, and the closure of the subgroup that they generate.

(iii) The compact space $bG$ is a $G$-flow for the action $g\cdot x=b(g)x$. If $x$ is a fixed point, then $b(g)x=x$, and so $b(g)$ is the
identity, for every $g\in G$. So $b(G)$ is trivial, and so is $bG$. Now apply
{prf:ref}`prop-minimally-almost-periodic-criteria`(ii).

(iv) Let $g\in G$. The eigenvalues of $\rho(g)$ are $n$-th roots of unity, so the trace of $\rho(g)$ is a sum of $d$ such roots. There
are finitely many sums of this kind. The map $g\mapsto\operatorname{tr}\rho(g)$ is continuous on the connected space $G$, so it is constant, with the value $d$ that
it takes at the identity ({prf:ref}`thm-connected-image`). Since $\rho(g)$ is unitary, the sum of the squares
of the absolute values of the entries of $\rho(g)-1$ is $\operatorname{tr}\bigl((\rho(g)-1)^*(\rho(g)-1)\bigr)=2d-2\operatorname{Re}\operatorname{tr}\rho(g)=0$. So
$\rho(g)=1$.

(v) The finite-dimensional unitary representations separate the points of a compact group by
{prf:ref}`thm-compact-group-representations`, and the continuous homomorphisms to $\mathbb{T}$ separate the points of a locally compact
abelian group by {prf:ref}`thm-characters-separate-points`.
:::

:::{prf:example}
:label: ex-minimally-almost-periodic

The groups $SU(\infty)$, $SO(\infty)$, and $Sp(\infty)$ with their final topologies are minimally almost periodic
({prf:ref}`prop-ind-bohr-classical`). Let $X$ be a connected Tychonoff space. The group $B_{\mathrm{even}}(X)$ of the finite subsets of $X$ with an
even number of elements is connected, and all its elements are their own inverses
({prf:ref}`prop-free-boolean-even`). So it is minimally almost periodic by
{prf:ref}`prop-minimally-almost-periodic-permanence`(iv). Products of minimally almost periodic groups are minimally almost periodic
({prf:ref}`lem-st-minap-tools`).
:::

## Abelian groups and the Bohr topology

:::{prf:theorem} Locally compact abelian groups
:label: thm-bohr-locally-compact-abelian

Let $G$ be a locally compact abelian group with dual group $\widehat G$, and let $\widehat G_d$ be the group $\widehat G$ with
the discrete topology. The dual $bG$ of $\widehat G_d$, which is the group of all homomorphisms from $\widehat G$ to $\mathbb{T}$ with the
topology of pointwise convergence, with the homomorphism $b\colon G\to bG$ given by $b(g)(\chi)=\chi(g)$, is a Bohr compactification of $G$, and $b$ is
injective.
:::

:::{prf:proof}
The group $bG$ is compact, since $\widehat G_d$ is discrete ({prf:ref}`prop-dual-group-properties`). The homomorphism $b$ is
continuous because every $\chi\in\widehat G$ is continuous, and it is injective by {prf:ref}`thm-characters-separate-points`.

*The image is dense.* Let $N$ be the closure of $b(G)$, and suppose that $N\neq bG$. The quotient $bG/N$ is a nontrivial compact abelian
group, so by {prf:ref}`thm-characters-separate-points` it has a nontrivial continuous homomorphism to $\mathbb{T}$. This gives a
nontrivial continuous homomorphism $\xi\colon bG\to\mathbb{T}$ that is trivial on $N$. By
{prf:ref}`thm-pontryagin-van-kampen`, applied to $\widehat G_d$, there is $\chi\in\widehat G$ with $\xi(x)=x(\chi)$ for every $x\in bG$. For
$g\in G$ we obtain $\chi(g)=b(g)(\chi)=\xi(b(g))=1$. So $\chi$ is trivial, and then $\xi$ is trivial, a contradiction.

*The universal property.* Let $f\colon G\to K$ be a continuous homomorphism to a compact group. The closure of $f(G)$ is a
compact group ({prf:ref}`prop-closures-in-groups`), and it is abelian because $K$ is Hausdorff. So we may assume that $K$ is abelian. Let $x\in bG$. The map
$\psi\mapsto x(\psi\circ f)$ is a homomorphism from the discrete group $\widehat K$ to $\mathbb{T}$. By {prf:ref}`thm-pontryagin-van-kampen` there is exactly
one $\bar f(x)\in K$ with $\psi(\bar f(x))=x(\psi\circ f)$ for every $\psi\in\widehat K$. The map $\bar f\colon bG\to K$ is a homomorphism. It
is continuous, because $K$ has the coarsest topology for which all $\psi\in\widehat K$ are continuous, as the dual of the discrete
group $\widehat K$, and $x\mapsto x(\psi\circ f)$ is continuous on $bG$. For $g\in G$ we have $\psi(\bar f(b(g)))=\psi(f(g))$ for every $\psi$, so $\bar f\circ b=f$. Since
$b(G)$ is dense and $K$ is Hausdorff, $\bar f$ is the only such map.
:::

:::{prf:definition} Bohr topology
:label: def-bohr-topology

Let $G$ be a topological group with Bohr compactification $b\colon G\to bG$. The *Bohr topology* of $G$ is the inverse image
under $b$ of the topology of $bG$. A *Bohr neighbourhood* of $g\in G$ is a neighbourhood of $g$ for the Bohr topology.
:::

:::{prf:proposition} Bohr neighbourhoods
:label: prop-bohr-topology

Let $G$ be a topological group. The Bohr topology is a group topology on $G$ that is coarser than the given one. It is the coarsest topology for
which all continuous homomorphisms $G\to U(d)$ with $d\geq1$ are continuous. If $G$ is abelian, the sets

$$
\{g\in G:|\chi_i(g)-1|<\varepsilon\text{ for }i=1,\dots,k\}
$$

with $k\geq1$, $\varepsilon>0$, and continuous homomorphisms $\chi_1,\dots,\chi_k\colon G\to\mathbb{T}$ form a basis of the Bohr
neighbourhoods of the identity.
:::

:::{prf:proof}
The inverse image of a group topology under a homomorphism is a group topology, and this one is coarser than the given topology
because $b$ is continuous. By {prf:ref}`thm-bohr-compactification`(i) the topology of $bG$ is the coarsest one for which the projections to the factors
$U(d_\rho)$ are continuous. So the Bohr topology is the coarsest topology for which all $\rho\in R$ are continuous. Let $G$ be
abelian. By the proof of {prf:ref}`prop-minimally-almost-periodic-criteria`(iii) every $\rho\in R$ has the form $u^{-1}\operatorname{diag}(\chi_1,\dots,\chi_d)u$ with a unitary
matrix $u$ and continuous homomorphisms $\chi_i\colon G\to\mathbb{T}$. So the Bohr topology is the coarsest topology for which all
continuous homomorphisms $G\to\mathbb{T}$ are continuous, and the sets in the statement are the finite intersections of inverse images of basic
neighbourhoods of $1$.
:::

:::{prf:example} The integers
:label: ex-bohr-integers

The dual of the discrete group $\mathbb{Z}$ is $\mathbb{T}$. By {prf:ref}`thm-bohr-locally-compact-abelian` the group $b\mathbb{Z}$ is
the group of all homomorphisms from $\mathbb{T}$ to $\mathbb{T}$, whether continuous or not, and $n\in\mathbb{Z}$ corresponds to
$z\mapsto z^n$. For $t\in\mathbb{R}$ let $\|t\|$ be the distance from $t$ to the nearest integer. A set $U\subseteq\mathbb{Z}$ is a Bohr
neighbourhood of $0$ if and only if there are $k\geq1$, $\alpha_1,\dots,\alpha_k\in\mathbb{R}$, and $\varepsilon>0$ such that $U$ contains
all $n\in\mathbb{Z}$ with $\|n\alpha_i\|<\varepsilon$ for $i=1,\dots,k$ ({prf:ref}`prop-bohr-topology`). For example, the set of the
multiples of a positive integer $q$ is a Bohr neighbourhood of $0$, with $\alpha_1=1/q$ and $\varepsilon=1/q$. The Bohr topology of
$\mathbb{Z}$ is not discrete, because $b(\mathbb{Z})$ is an infinite dense subgroup of a compact group.
:::

The closures in $b\mathbb{Z}$ of infinite sets of integers can be large or small. The closure of $b(\mathbb{Z})$ is the whole group. On the
other hand, if $E\subseteq\mathbb{Z}$ is a Sidon set in the sense of harmonic analysis ({prf:ref}`def-sidon-set-harmonic-analysis`), for
example the set of the powers of $2$ ({prf:ref}`ex-powers-sidon-constant`), then $E$ is closed and discrete in the Bohr topology of
$\mathbb{Z}$, and the closure of $b(E)$ in $b\mathbb{Z}$ has Haar measure $0$. This is a part of {prf:ref}`thm-bohr-closure-sidon`, whose
proof rests on a covering theorem for lattices that is stated without proof on [](#sec-characters-of-a-lattice-small-vectors).

% history

Bohr published the theory of almost periodic functions of a real variable in the 1920s, and proved that they are the uniform limits of finite
trigonometric sums (Satz XVI, p. 163 of {cite}`Bohr1925`). Peter and Weyl proved in 1927 that the finite-dimensional representations of a
compact Lie group separate its points {cite:p}`PeterWeyl1927`. Von Neumann extended the theory of almost periodic functions to arbitrary groups
in 1934. The same paper defines the maximally and the minimally almost periodic groups, and shows that locally compact abelian groups with a
countable base are of the first kind and the groups $\mathrm{SL}(n,\mathbb{R})$ with $n\geq2$ of the second (Definitions 1 and 16, Theorem 36,
and p. 483 of {cite}`vonNeumann1934`). Weil's book of 1940 treats almost periodic functions together with the representations of compact groups
{cite:p}`Weil1940`. In the same year von Neumann and Wigner gave countable examples: the fractional linear transformations with rational
coefficients and determinant $1$ form a minimally almost periodic group, and those with integer coefficients a maximally almost periodic one
(Section 5 of {cite}`vonNeumannWigner1940`). Anzai and Kakutani described the Bohr compactifications of locally compact abelian groups by their
dual groups in 1943 (Theorem 4, p. 480 of {cite}`AnzaiKakutani1943`). An article of Holm of 1964 defines the Bohr compactification by its
universal property, and obtains it from the finest precompact uniformity that is compatible with the group and its topology (Section 1, pp.
34–35 of {cite}`Holm1964`). Bekka described the Bohr compactifications of semidirect products of locally compact groups in 2024, and gave there
the construction by finite-dimensional representations {cite:p}`Bekka2024`.

The proof of {prf:ref}`thm-compact-group-representations` uses integral operators, as the original one does. The description of Bohr
neighbourhoods of integers is that of Katznelson (Lemma 2.1 of {cite}`Katznelson2001`). The definition of minimally almost periodic groups
and part of the proof of {prf:ref}`prop-minimally-almost-periodic-criteria` follow a manuscript of Codenotti, Geiß, and Lupini of December
2026, which has not been refereed (Appendix A of {cite}`CodenottiGeissLupini2026`). The theorem on the closures of Sidon sets of integers
that is mentioned after {prf:ref}`ex-bohr-integers` is from a preprint of Lupini of December 2026, which has not been refereed either
(Theorem 4.4 of {cite}`LupiniSidon2026`).
