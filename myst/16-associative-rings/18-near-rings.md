(sec-near-rings)=
# Near-rings

A near-ring satisfies the axioms of a ring except two: addition need not be
commutative, and only one distributive law is required. The basic example
is the set of all maps of a group into itself, with pointwise addition and
composition; every near-ring is a near-ring of such maps. Maps are written
here on the left of their arguments, and the near-rings are right
near-rings. When maps are written on the right, one obtains left near-rings.
Interchanging left and right turns the results of one theory into those of
the other.

:::{prf:definition} Near-ring
:label: def-near-ring

A *near-ring* is a set $N$ with two operations $+$ and $\cdot$ such
that $(N,+)$ is a group, not necessarily abelian, with neutral element $0$,
$(N,\cdot)$ is a semigroup, and the right distributive law
$(n_1+n_2)n_3=n_1n_3+n_2n_3$ holds. More
precisely these are *right near-rings*; *left near-rings*
satisfy $n_1(n_2+n_3)=n_1n_2+n_1n_3$ instead. The right distributive law is the
one that holds for near-rings
of maps and of polynomials when maps are written on the
left, and left modules over near-rings
require it. A near-ring is
*abelian* if $(N,+)$ is abelian, and a *near-field* if
$N\setminus\{0\}$ is a group under multiplication. Subnear-rings and homomorphisms are
defined as for rings.
:::

:::{prf:example}
:label: ex-near-rings

1. Let $\Gamma$ be a group, written additively but not necessarily
     abelian, with neutral element $o$. The set $M(\Gamma)$ of all maps
     $\Gamma\to\Gamma$, with pointwise addition and composition, is a
     near-ring, and so are its subsets $M_0(\Gamma)=\{f:f(o)=o\}$ and
     $M_c(\Gamma)$, the constant maps; for a topological group $\Gamma$, so is
     the set of continuous maps. Here
     $(f+g)\circ h=f\circ h+g\circ h$ always holds, whereas $f\circ(g+h)=f\circ
     g+f\circ h$ for all $g,h$ only when $f$ is an endomorphism.
1. For a commutative ring $R$ with identity, the polynomials $R[x]$, with
     addition and substitution $(f\circ g)(x)=f(g(x))$, form a near-ring, and
     so do the affine maps of a vector space with pointwise addition and
     composition. For formal power
     series $f,g\in R[[x]]$ the substitution $f(g(x))$ is not always defined (take $f=\sum_nx^n$ and $g=1+x$ over $\mathbb{Z}$), but the series with constant term $0$ form a near-ring under addition
     and substitution; over a field, a series is
     invertible in this near-ring if and
     only if its coefficient of $x$ is not zero.
1. Every ring is a near-ring, and every group $\Gamma$ is a near-ring
     with the zero multiplication $\gamma\delta=o$.
1.  Changing
     the multiplication of a suitable field gives near-fields that are
     not fields, the Dickson near-fields. The
     finite near-fields have prime-power order and, with seven
     exceptions, are Dickson near-fields.
:::

:::{prf:proposition}
:label: prop-near-ring-basic

In a near-ring, $0n=0$ and $(-n)n'=-(nn')$ for all $n,n'$. The equations $n0=0$ and
$n(-n')=-(nn')$ fail in general: in $M(\Gamma)$, the first says that $n$
fixes $o$, and the second, for all $n'$, that $n$ is an odd map.
:::

:::{prf:proof}
By right distributivity $0n=(0+0)n=0n+0n$, so $0n=0$, and
$nn'+(-n)n'=(n-n)n'=0n'=0$.
:::

:::{prf:definition} Zero-symmetric and constant parts
:label: def-zero-symmetric

Let $N$ be a near-ring. Its *zero-symmetric part* is
$N_0=\{n\in N:n0=0\}$ and its *constant part* is $N_c=\{n\in
N:n0=n\}$, which is the set of $n$ with $nn'=n$ for every $n'$. The
near-ring $N$ is *zero-symmetric* if $N=N_0$ and *constant* if
$N=N_c$. An element $d$ is
*distributive* if $d(n+n')=dn+dn'$ for all $n,n'$, and $N$ is
*distributive* if all its elements are). Thus $M(\Gamma)_0=M_0(\Gamma)$ and
$M(\Gamma)_c=M_c(\Gamma)$; rings and the near-rings $M_0(\Gamma)$ are
zero-symmetric, $M_c(\Gamma)$ is constant, and $M(\Gamma)$ and $R[x]$ are
in general neither.
:::

:::{prf:proposition}
:label: prop-near-ring-decomposition

Let $N$ be a near-ring. Then $N_0$ and $N_c$ are subnear-rings of $N$, and
every $n\in N$ can be written uniquely as $n=n_0+n_c$ with $n_0\in N_0$ and
$n_c\in N_c$, namely with $n_c=n0$; so $(N,+)=N_0+N_c$ and $N_0\cap
N_c=\{0\}$. Moreover
$N_0$ is a normal subgroup of $(N,+)$, which is therefore a split
extension of $N_0$ by $N_c$. The decomposition corresponds to
the Peirce decomposition of a ring with respect to the idempotent $0$, and is
also called the *C–Z decomposition*.
:::

:::{prf:proof}
Put $n_c=n0$ and $n_0=n-n0$. Then $n_cn'=n(0n')=n0=n_c$ for every $n'$ by
{prf:ref}`prop-near-ring-basic`, so $n_c\in N_c$, and
$n_00=n0+(-(n0))0=n0-n0=0$, so $n_0\in N_0$. If $n=n_0'+n_c'$ is another
such decomposition, multiplying on the right by $0$ gives
$n0=n_0'0+n_c'0=n_c'$.
:::

:::{prf:theorem}
:label: thm-near-ring-embedding

Every near-ring $N$ embeds in $M(\Gamma)$ for some group $\Gamma$. Indeed,
if $\Gamma$ is any group properly containing $(N,+)$, then $n\mapsto f_n$,
with $f_n(\gamma)=n\gamma$ for $\gamma\in N$ and $f_n(\gamma)=n$ for
$\gamma\notin N$, is an embedding. If $N$ is abelian, $\Gamma$ can be
chosen abelian; if $N$ is finite, finite; a zero-symmetric near-ring embeds
in some $M_0(\Gamma)$ and a constant one in some $M_c(\Gamma)$.
:::

% history

Near-fields were the first near-rings to be studied (Remarks 1.16 of {cite}`Pilz1983`). In 1905
Dickson changed the multiplication of a field so that only one distributive law was left, and
used the examples to show that the second distributive law does not follow from the other
axioms; the paper on finite algebras examines the finite systems of this kind
{cite:p}`Dickson1905`. Veblen and Wedderburn took number systems of Dickson with one
distributive law in 1907 to construct finite projective planes in which the theorem of Desargues
fails {cite:p}`VeblenWedderburn1907`. Zassenhaus determined all finite near-fields in 1935
{cite:p}`Zassenhaus1935`.

Axioms for systems like the near-rings of this section were considered in the 1930s by Ore, by
Furtwängler and Taussky, and by Taussky. Wielandt announced structure theorems in 1938 under the
name *Stamm*. The name near-ring was used by Zassenhaus in 1936 and by Blackett and P. Jordan in
1950 (Remarks 1.16 of {cite}`Pilz1983`). Most of the results of Wielandt remained unpublished
until Betsch, a student of Wielandt, took up the work in the 1960s; Blackett had started
independently on similar lines in the early 1950s (Introduction of {cite}`Meldrum1985`). The
papers of the two are the subject of the History of [](#sec-n-groups).

{prf:ref}`thm-near-ring-embedding` has several proofs, among them those of Berman and Silverman
and of Nöbauer. The one in the text is that of Heatherly and Malone
{cite:p}`HeatherlyMalone1969`, which Pilz and Meldrum give as well. Pilz takes the description
of the invertible power series from a book of Cartan (Examples 1.12 of {cite}`Pilz1983`), and
lists the near-ring of all formal power series where the text has the series with constant term
$0$.

The text follows Pilz {cite:p}`Pilz1983`, who writes maps on the left and uses right near-rings.
Meldrum writes maps on the right and uses left near-rings (pp. 3–4 of {cite}`Meldrum1985`), and
remarks that most authors in the field do so. The name C–Z decomposition is Meldrum's.
