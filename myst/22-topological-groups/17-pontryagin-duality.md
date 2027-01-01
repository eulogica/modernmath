(sec-pontryagin-duality)=
# Pontryagin duality

The continuous characters of an abelian topological group, with the
compact-open topology, form its dual group. For locally compact abelian groups
the dual is again locally compact, compact groups and discrete groups are dual
to each other, and the Pontryagin–van Kampen duality theorem says that every
locally compact abelian group is canonically isomorphic to the dual of its
dual. On this page $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, written additively.

:::{prf:definition} Dual group
:label: def-dual-group

Let $G$ be an abelian topological group. A *character* of $G$ is a
homomorphism $G\to\mathbb{T}$. The *dual group* $\widehat G$ of $G$ is the
group of continuous characters, with the compact-open topology: the sets
$W(K,U)=\{\chi\in\widehat G:\chi(K)\subseteq U\}$, for $K\subseteq G$ compact
and $U$ a neighbourhood of $0$ in $\mathbb{T}$, form a basis of
neighbourhoods of $0$.
The group of all characters of an abelian group, with the topology of
pointwise convergence, is a closed subgroup of the compact group
$\mathbb{T}^G$.
:::

:::{prf:proposition}
:label: prop-dual-group-properties

Let $G$ be an abelian topological group. Then $\widehat G$ is a topological
group. If $G$
is compact, $\widehat G$ is discrete; if $G$ is discrete, $\widehat G$ is
compact. If
$G$ is locally compact, so is $\widehat G$; if moreover $G$ is metrizable,
$\widehat G$ is $\sigma$-compact, and if $G$ is $\sigma$-compact, $\widehat G$
is metrizable.
:::

:::{prf:example}
:label: ex-dual-groups

Every continuous endomorphism of $\mathbb{T}$ is $x\mapsto kx$ for some
$k\in\mathbb{Z}$.
The dual of $\mathbb{Z}$ is $\mathbb{T}$, the dual of $\mathbb{T}$ is
$\mathbb{Z}$, and the dual of $\mathbb{R}$ is $\mathbb{R}$, through the
characters $x\mapsto rx+\mathbb{Z}$, $r\in\mathbb{R}$; for a prime $p$, the
dual of the Prüfer group $\mathbb{Z}(p^\infty)$ is $\mathbb{J}_p$ and the dual
of $\mathbb{J}_p$ is $\mathbb{Z}(p^\infty)$.
:::

:::{prf:theorem}
:label: thm-characters-separate-points

The continuous characters of a locally compact abelian group separate its
points.
:::

:::{prf:theorem} Pontryagin–van Kampen duality
:label: thm-pontryagin-van-kampen

Let $G$ be a locally compact abelian group. The map
$\omega_G\colon G\to\widehat{\widehat G}$, $\omega_G(x)(\chi)=\chi(x)$, is a
topological isomorphism.
:::

:::{prf:proof}
The map $\omega_G$ is a continuous homomorphism, injective by
{prf:ref}`thm-characters-separate-points`.
It is a topological isomorphism when $G$ is compact or discrete and when $G$ is
$\mathbb{R}$, by {prf:ref}`ex-dual-groups`, and hence for the elementary
locally compact abelian groups. A compactly
generated $G$ has a compact subgroup with elementary quotient, and the duality
functor is exact, so $\omega_G$ is a continuous isomorphism, open by the open
mapping theorem ({prf:ref}`thm-open-mapping-locally-compact`) since $G$ is
$\sigma$-compact. In general $G$ has a compactly generated open subgroup, with
discrete quotient; the same exact sequences show that $\omega_G$ is a
continuous isomorphism, and its openness is checked on that open subgroup.
:::

:::{prf:corollary}
:label: cor-compact-discrete-duality

A locally compact abelian group is compact (respectively, discrete) if and
only if its dual group is discrete (respectively, compact). The Pontryagin–van Kampen duality is the only functorial duality
of the category of locally compact abelian groups: up to natural
isomorphism, the functor $G\mapsto\widehat G$ is the only contravariant functor from this category to
itself whose composite with itself is naturally isomorphic to the identity functor.
:::

The dual of a compact Hausdorff abelian group $G$ is the set of the frequencies of the Fourier series on $G$. If the elements of $\widehat
G$ are composed with the isomorphism $x+\mathbb{Z}\mapsto e^{2\pi ix}$ of $\mathbb{T}$ onto the group of the complex numbers of absolute
value $1$, they become continuous functions on $G$, and these functions form an orthonormal basis of the Hilbert space $L^2(G)$ for the
normalised Haar measure ({prf:ref}`thm-parseval-compact-abelian-group`). [](#sec-fourier-series-compact-abelian-groups) is about these
series and about the Fourier–Stieltjes transforms of measures on $G$.

% history

Pontryagin introduced the character group of a topological group in 1934
{cite:p}`Pontrjagin1934`. For a compact abelian group with a countable basis Pontryagin took the
continuous homomorphisms into the circle group, which form a countable discrete group, and for a
countable discrete group all homomorphisms into the circle, which form a compact group; the
first main theorem of the paper says that the character group of the character group of a
compact group is the group itself. Dimension and connectedness of a compact abelian group could
then be read off its discrete dual. That the continuous characters of a compact group separate
its points ({prf:ref}`thm-characters-separate-points`) was drawn from the work of Peter and Weyl
{cite:p}`PeterWeyl1927`, which applies to all compact groups with a countable basis because of
the invariant measure that Haar had constructed the year before {cite:p}`Haar1933`. The same
volume contains a paper of Alexander on the characters of discrete abelian groups, without a
restriction on their cardinality {cite:p}`Alexander1934`.

Van Kampen carried the duality over to locally compact groups. A note of 1934 states, for
separable locally compact abelian groups, that the character group is again locally compact and
that the group is its second dual {cite:p}`VanKampen1934`. The full paper of 1935 has no
assumption of countability {cite:p}`VanKampen1935`; the suggestion to remove it came from von
Neumann. Weil gave a new proof in 1940, from the elementary groups to their projective limits
and then to arbitrary locally compact abelian groups, and built the Fourier transform on the
duality {cite:p}`Weil1940`. Cartan and Godement went the other way in 1947 and deduced the
duality from the theory of the Fourier transform {cite:p}`CartanGodement1947`. These
contributions are sorted out in the notes to Section 24 of the book of Hewitt and Ross
{cite:p}`HewittRoss1979`.

In 1971 Roeder proved that the duality is the only functorial one {cite:p}`Roeder1971`, which is the last assertion of
{prf:ref}`cor-compact-discrete-duality`. Prodanov later found this result independently, in the wider setting of topological modules
(Section 16.2.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). The theorem of duality also holds for some groups that are not locally
compact. Kaplan proved in 1948 that it passes to infinite products {cite:p}`Kaplan1948`, and Smith in 1952 that it holds for the additive
groups of Banach spaces {cite:p}`Smith1952`.

The text follows Chapters 11 and 13 of the book of Außenhofer, Dikranjan, and Giordano Bruno
{cite:p}`AussenhoferDikranjanGiordanoBruno2022`, where further extensions are surveyed. There
the characters of compact abelian groups are obtained from a theorem of Følner, without Haar
measure.
