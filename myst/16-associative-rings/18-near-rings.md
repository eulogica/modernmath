(sec-near-rings)=
# Near-rings

A near-ring satisfies the axioms of a ring except two: addition need not be
commutative, and only one distributive law is required. The basic example
is the set of all maps of a group into itself, with pointwise addition and
composition; every near-ring is a near-ring of such maps. The sources
differ on the side of the distributive law. Pilz, whom these entries
follow, writes maps on the left of their arguments and uses right
near-rings; Meldrum writes maps on the right and uses left near-rings;
interchanging left and right turns the results of one theory into those of
the other (Remark 1.2 of {cite}`Pilz1983`; pp. 3–4 of {cite}`Meldrum1985`).

:::{prf:definition} Near-ring
:label: def-near-ring

A *near-ring* is a set $N$ with two operations $+$ and $\cdot$ such
that $(N,+)$ is a group, not necessarily abelian, with neutral element $0$,
$(N,\cdot)$ is a semigroup, and the right distributive law
$(n_1+n_2)n_3=n_1n_3+n_2n_3$ holds (Definition 1.1 of {cite}`Pilz1983`). More
precisely these are *right near-rings*; *left near-rings*
satisfy $n_1(n_2+n_3)=n_1n_2+n_1n_3$ instead. Pilz chooses right
near-rings because the left distributive law is unnatural for near-rings
of maps and of polynomials, and because left modules over near-rings
require them (Remark 1.2 of {cite}`Pilz1983`); Meldrum, writing maps on the
right, uses left near-rings, as he says most workers in the field do
(Definition 1.1 and p. 3 of {cite}`Meldrum1985`). A near-ring is
*abelian* if $(N,+)$ is abelian, and a *near-field* if
$N\setminus\{0\}$ is a group under multiplication
(Definition 1.14 of {cite}`Pilz1983`). Subnear-rings and homomorphisms are
defined as for rings (Definitions 1.21 and 1.25 of {cite}`Pilz1983`).
:::

:::{prf:example}
:label: ex-near-rings

1. Let $\Gamma$ be a group, written additively but not necessarily
     abelian, with neutral element $o$. The set $M(\Gamma)$ of all maps
     $\Gamma\to\Gamma$, with pointwise addition and composition, is a
     near-ring, and so are its subsets $M_0(\Gamma)=\{f:f(o)=o\}$ and
     $M_c(\Gamma)$, the constant maps; for a topological group $\Gamma$, so is
     the set of continuous maps (Examples 1.4 of {cite}`Pilz1983`). Here
     $(f+g)\circ h=f\circ h+g\circ h$ always holds, whereas $f\circ(g+h)=f\circ
     g+f\circ h$ for all $g,h$ only when $f$ is an endomorphism
     (p. ix of {cite}`Pilz1983`).
1. For a commutative ring $R$ with identity, the polynomials $R[x]$, with
     addition and substitution $(f\circ g)(x)=f(g(x))$, form a near-ring, and
     so do the affine maps of a vector space with pointwise addition and
     composition (Examples 1.4 of {cite}`Pilz1983`). Pilz lists the formal power
     series $R[[x]]$ there as well; but $f(g(x))$ is not defined for all series
     $f$ and $g$ (take $f=\sum_nx^n$ and $g=1+x$ over $\mathbb{Z}$), and it
     is the series with constant term $0$ that form a near-ring under addition
     and substitution; over a field, Pilz records Cartan's description of the
     invertible elements of this near-ring (Examples 1.12 of {cite}`Pilz1983`).
1. Every ring is a near-ring, and every group $\Gamma$ is a near-ring
     with the zero multiplication $\gamma\delta=o$ (Examples 1.4 of {cite}`Pilz1983`).
1. The near-fields were the first near-rings to be studied: Dickson
     constructed in 1905 the first near-fields that are not fields, by changing
     the multiplication of a field, and in 1936 Zassenhaus determined all
     finite near-fields; they have prime-power order and, with seven
     exceptions, are of Dickson's type. Veblen and Wedderburn used near-fields
     to coordinatise certain geometric planes (Remarks 1.16 of {cite}`Pilz1983`).
:::

:::{prf:proposition}
:label: prop-near-ring-basic

In a near-ring, $0n=0$ and $(-n)n'=-(nn')$ for all $n,n'$
(Proposition 1.5 of {cite}`Pilz1983`). The equations $n0=0$ and
$n(-n')=-(nn')$ fail in general: in $M(\Gamma)$, the first says that $n$
fixes $o$, and the second, for all $n'$, that $n$ is an odd map
(Remark 1.6 of {cite}`Pilz1983`).
:::

:::{prf:proof}
By right distributivity $0n=(0+0)n=0n+0n$, so $0n=0$, and
$nn'+(-n)n'=(n-n)n'=0n'=0$ (Proposition 1.5 of {cite}`Pilz1983`).
:::

:::{prf:definition} Zero-symmetric and constant parts
:label: def-zero-symmetric

Let $N$ be a near-ring. Its *zero-symmetric part* is
$N_0=\{n\in N:n0=0\}$ and its *constant part* is $N_c=\{n\in
N:n0=n\}$, which is the set of $n$ with $nn'=n$ for every $n'$. The
near-ring $N$ is *zero-symmetric* if $N=N_0$ and *constant* if
$N=N_c$ (Definitions 1.7 and 1.9 of {cite}`Pilz1983`). An element $d$ is
*distributive* if $d(n+n')=dn+dn'$ for all $n,n'$, and $N$ is
*distributive* if all its elements are (Definitions 1.11
and 1.14 of {cite}`Pilz1983`). Thus $M(\Gamma)_0=M_0(\Gamma)$ and
$M(\Gamma)_c=M_c(\Gamma)$; rings and the near-rings $M_0(\Gamma)$ are
zero-symmetric, $M_c(\Gamma)$ is constant, and $M(\Gamma)$ and $R[x]$ are
in general neither (Examples 1.8 and 1.10 of {cite}`Pilz1983`).
:::

:::{prf:proposition}
:label: prop-near-ring-decomposition

Let $N$ be a near-ring. Then $N_0$ and $N_c$ are subnear-rings of $N$, and
every $n\in N$ can be written uniquely as $n=n_0+n_c$ with $n_0\in N_0$ and
$n_c\in N_c$, namely with $n_c=n0$; so $(N,+)=N_0+N_c$ and $N_0\cap
N_c=\{0\}$ (Proposition 1.13 and Examples 1.22 of {cite}`Pilz1983`). Moreover
$N_0$ is a normal subgroup of $(N,+)$, which is therefore a split
extension of $N_0$ by $N_c$ (Examples 1.22 and
Proposition 1.32 of {cite}`Pilz1983`; Theorem 1.15 of {cite}`Meldrum1985`). Meldrum
compares this decomposition, which he calls the C–Z decomposition, with
the Peirce decomposition of a ring with respect to the idempotent $0$
(p. 11 of {cite}`Meldrum1985`).
:::

:::{prf:proof}
Put $n_c=n0$ and $n_0=n-n0$. Then $n_cn'=n(0n')=n0=n_c$ for every $n'$ by
{prf:ref}`prop-near-ring-basic`, so $n_c\in N_c$, and
$n_00=n0+(-(n0))0=n0-n0=0$, so $n_0\in N_0$. If $n=n_0'+n_c'$ is another
such decomposition, multiplying on the right by $0$ gives
$n0=n_0'0+n_c'0=n_c'$ (Proposition 1.13 of {cite}`Pilz1983`).
:::

:::{prf:theorem}
:label: thm-near-ring-embedding

Every near-ring $N$ embeds in $M(\Gamma)$ for some group $\Gamma$. Indeed,
if $\Gamma$ is any group properly containing $(N,+)$, then $n\mapsto f_n$,
with $f_n(\gamma)=n\gamma$ for $\gamma\in N$ and $f_n(\gamma)=n$ for
$\gamma\notin N$, is an embedding; Pilz and Meldrum follow the proof of
Heatherly and Malone (Theorem 1.86 of {cite}`Pilz1983`; Theorem 1.18 of {cite}`Meldrum1985`). If $N$ is abelian, $\Gamma$ can be
chosen abelian; if $N$ is finite, finite; a zero-symmetric near-ring embeds
in some $M_0(\Gamma)$ and a constant one in some $M_c(\Gamma)$
(Corollaries 1.88 of {cite}`Pilz1983`).
:::
