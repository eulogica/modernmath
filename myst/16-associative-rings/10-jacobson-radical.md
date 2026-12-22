(sec-jacobson-radical)=
# The Jacobson radical and Nakayama's lemma

The Jacobson radical of a ring is the intersection of its maximal left ideals;
it is the set of elements that act as zero on every simple module. Rings with
zero radical, the J-semisimple rings, generalise the semisimple rings to rings
without chain conditions, and a ring is semisimple exactly when it is
J-semisimple and left artinian. Nakayama's lemma, the most used property of
the radical, says that the radical cannot cover a non-zero finitely generated
module.

:::{prf:definition} Jacobson radical
:label: def-jacobson-radical

The *Jacobson radical* $\mathrm{rad}\,R$ of a non-zero ring $R$ is the
intersection of all maximal left ideals of $R$; for $R=0$ it is $0$. The *annihilator* of a left $R$-module $M$ is the
ideal $\mathrm{ann}\,M=\{r\in R:rM=0\}$.
:::

:::{prf:lemma}
:label: lem-jacobson-radical

For an element $y$ of a ring $R$ the following are equivalent:

1. $y\in\mathrm{rad}\,R$;
1. $1-xy$ has a left inverse for every $x\in R$;
1. $yM=0$ for every simple left $R$-module $M$;
1. $1-xyz$ is a unit of $R$ for all $x,z\in R$.
:::

:::{prf:proof}
If $y\in\mathrm{rad}\,R$ and $1-xy$ had no left inverse, then $R(1-xy)$ would
lie in a maximal left ideal $\mathfrak{m}$, which also contains $y$, hence
$1$. If (2) holds and $ym\neq0$ for some $m$ in a simple module $M$, then
$Rym=M$, so $m=xym$ for some $x$ and $(1-xy)m=0$, whence $m=0$. If (3) holds,
$y$ annihilates $R/\mathfrak{m}$ for every maximal left ideal $\mathfrak{m}$,
so $y\in\mathfrak{m}$. By (1)$\Leftrightarrow$(3), $\mathrm{rad}\,R$ is the
intersection of the annihilators of the simple modules, hence an ideal. So
(1) gives $yz,xyz\in\mathrm{rad}\,R$; by (2) there is $u$ with
$u(1-xyz)=1$, and $u=1+uxyz$ has a left inverse too, so $u$ and $1-xyz$ are
units.
:::

:::{prf:corollary}
:label: cor-jacobson-radical

For every ring $R$, $\mathrm{rad}\,R$ is the intersection of the annihilators
of the simple left $R$-modules; in particular it is an ideal. It is the
largest left ideal $\mathfrak{A}$ with $1+\mathfrak{A}$ contained in the group
of units, and it is also the intersection of the maximal right ideals of $R$.
:::

:::{prf:definition} J-semisimple ring
:label: def-j-semisimple

A ring $R$ is *Jacobson semisimple*, or *J-semisimple*, or
*semiprimitive*, if $\mathrm{rad}\,R=0$.
If $\mathfrak{A}$ is an ideal contained in $\mathrm{rad}\,R$, then
$\mathrm{rad}(R/\mathfrak{A})=(\mathrm{rad}\,R)/\mathfrak{A}$; in particular
$R/\mathrm{rad}\,R$ is J-semisimple, and it has the same simple left modules
as $R$.
:::

:::{prf:remark}
:label: rem-semisimple-terminology

The word *semisimple* is also used for J-semisimple rings. In
the entries on rings and modules a semisimple ring is one whose modules are all
semisimple ({prf:ref}`def-semisimple-ring`). The
entries on C*-algebras use the other convention: {prf:ref}`cor-semisimple`
there says that the kernels of the algebraically irreducible representations
of a C*-algebra intersect in $0$. For a unital C*-algebra $A$ it follows that
$\mathrm{rad}\,A=0$: a non-zero algebraically irreducible representation
makes its Hilbert space a simple left $A$-module, whose annihilator is the
kernel of the representation, so $\mathrm{rad}\,A$ lies in the kernel of every
algebraically irreducible representation, by
{prf:ref}`cor-jacobson-radical`.
:::

:::{prf:lemma}
:label: lem-nil-radical

A one-sided ideal is *nil* if all its elements are nilpotent, and
*nilpotent* if $\mathfrak{A}^n=0$ for some $n$, that is, if all products
of $n$ of its elements vanish. Every nil left
or right ideal is contained in $\mathrm{rad}\,R$.
A finite sum of nilpotent left ideals is nilpotent.
:::

:::{prf:proof}
If $\mathfrak{A}$ is a nil left ideal and $y\in\mathfrak{A}$, then $xy$ is
nilpotent for every $x$, so $1-xy$ is invertible with inverse
$\sum_i(xy)^i$, and $y\in\mathrm{rad}\,R$ by {prf:ref}`lem-jacobson-radical`;
right ideals are handled by the left-right symmetry of
{prf:ref}`cor-jacobson-radical`. If $\mathfrak{A}^n=\mathfrak{B}^n=0$,
every product of $2n$ elements of $\mathfrak{A}+\mathfrak{B}$ expands into
products with at least $n$ factors from $\mathfrak{A}$ or $n$ factors from
$\mathfrak{B}$, which vanish since these are left ideals.
:::

:::{prf:theorem} Nakayama's lemma
:label: thm-nakayama

For a left ideal $J$ of a ring $R$ the following are equivalent:

1. $J\subseteq\mathrm{rad}\,R$;
1. for every finitely generated left $R$-module $M$, $JM=M$ implies
   $M=0$;
1. for all left $R$-modules $N\subseteq M$ with $M/N$ finitely generated,
   $N+JM=M$ implies $N=M$.

:::

:::{prf:proof}
For (1)$\Rightarrow$(2), suppose $JM=M\neq0$ and let $m_1,\dots,m_k$ be a
minimal set of generators. Then $m_1=r_1m_1+\dots+r_km_k$ with $r_i\in
JR\subseteq\mathrm{rad}\,R$, since $\mathrm{rad}\,R$ is an ideal
({prf:ref}`cor-jacobson-radical`); since $1-r_1$ is a unit,
$m_1\in Rm_2+\dots+Rm_k$, a contradiction. Applying
(2) to $M/N$ gives (3). For (3)$\Rightarrow$(1), if $y\in J$ lies outside a
maximal left ideal $\mathfrak{m}$, then $\mathfrak{m}+JR=R$, and (3) with
$M=R$ and $N=\mathfrak{m}$ gives $\mathfrak{m}=R$, a contradiction.
:::

:::{prf:theorem}
:label: thm-semisimple-j-semisimple

For a ring $R$ the following are equivalent:

1. $R$ is semisimple;
1. $R$ is J-semisimple and left artinian;
1. $R$ is J-semisimple and satisfies DCC on principal left ideals.
:::

:::{prf:proof}
If $R$ is semisimple, write $R=\mathrm{rad}\,R\oplus\mathfrak{B}$; if
$\mathrm{rad}\,R\neq0$, then $\mathfrak{B}$ lies in a maximal left ideal,
which then contains $\mathrm{rad}\,R+\mathfrak{B}=R$; and $R$ is left artinian
by {prf:ref}`cor-semisimple-chain`. Conversely, if $R$ is left artinian
and $\mathrm{rad}\,R=0$, the descending chain condition makes $0$ the
intersection of finitely many maximal left ideals
$\mathfrak{m}_1,\dots,\mathfrak{m}_n$, so $R$ embeds in the semisimple module
$\bigoplus_iR/\mathfrak{m}_i$ and is semisimple by
{prf:ref}`prop-semisimple-module`. The implication (3)$\Rightarrow$(1) is given here
without proof.
:::

:::{prf:proposition}
:label: prop-regular-j-semisimple

Von Neumann regular rings are J-semisimple. A ring is semisimple if and only
if it is left noetherian and von Neumann regular.
For a semisimple right module $M$ over a ring $k$, the ring $\mathrm{End}(M_k)$
is von Neumann regular; for instance, the
endomorphism ring of an infinite-dimensional vector space is von Neumann
regular but not semisimple.
:::

:::{prf:proof}
If $a=axa$ and $a\in\mathrm{rad}\,R$, then $a(1-xa)=0$ with $1-xa$ a unit,
so $a=0$. In a left noetherian von Neumann
regular ring every left ideal is finitely generated, hence generated by an
idempotent and a direct summand of ${}_RR$.
:::

:::{prf:example}
:label: ex-radicals

The radicals of some rings are as follows).

1. The ring $\mathbb{Z}$ is J-semisimple, and so is every simple ring.
1. If $k$ is a division ring and $R$ is the ring of upper triangular
   $n\times n$ matrices over $k$, then $\mathrm{rad}\,R$ is the ideal $J$ of
   strictly upper triangular matrices: $J^n=0$, and $R/J\cong k\times\dots\times
   k$ is semisimple.
1. For every ring $R$, $\mathrm{rad}\,M_n(R)=M_n(\mathrm{rad}\,R)$.
1. Free rings over a division ring $k$, polynomial rings in commuting
   variables over $k$, and the skew polynomial rings $k[x;\sigma]$ and
   $k[x;\delta]$, for an endomorphism $\sigma$ and a derivation $\delta$ of $k$,
   are J-semisimple.
:::

:::{prf:proposition}
:label: prop-algebraic-radical

Let $R$ be an algebra over a field $k$. An element of $\mathrm{rad}\,R$ is
algebraic over $k$ if and only if it is nilpotent; hence if every element of
$R$ is algebraic over $k$, then $\mathrm{rad}\,R$ is the largest nil ideal of
$R$. The same conclusion
holds whenever $\dim_kR$ is smaller than the cardinality of $k$, for instance
for countably generated algebras over uncountable fields.
:::

:::{prf:proof}
If $x\in\mathrm{rad}\,R$ satisfies $x^r+a_1x^{r+1}+\dots+a_nx^{r+n}=0$, then
$x^r(1+a_1x+\dots+a_nx^n)=0$, and the second factor is a unit by
{prf:ref}`lem-jacobson-radical`, so $x^r=0$. For an algebraic algebra the
radical is therefore nil, and it contains every nil ideal by
{prf:ref}`lem-nil-radical`.
:::

% history

The radical of a ring was at first its largest nilpotent ideal. Lam tells how this notion came
about (pp. 48–49 of {cite}`Lam2001`). Cartan had defined the radical of a Lie algebra as its
largest solvable ideal, and Wedderburn gave the structure theory of associative algebras of
finite dimension with the largest nilpotent ideal in its place {cite:p}`Wedderburn1908`. In 1927
Artin extended the theory to rings with chain conditions {cite:p}`Artin1927Hyperkomplex`. For
rings without such conditions a largest nilpotent ideal need not exist. In 1930 Köthe therefore
gave the name to a largest nil ideal which contains all one-sided nil ideals, and studied the
rings that have one with a completely reducible quotient {cite:p}`Koethe1930`.

Perlis characterised the radical of an algebra of finite dimension by its units in 1942: it
consists of the elements $z$ such that $u+z$ is a unit for every unit $u$ {cite:p}`Perlis1942`.
Jacobson defined the radical of an arbitrary ring in 1945, as the sum of the right ideals $I$
such that $1+z$ has a right inverse for all $z\in I$, and proved that the definition is
symmetric and gives the intersection of the maximal right ideals {cite:p}`Jacobson1945Radical`.
Lam places this paper at the origin of the general theory (p. 49 of {cite}`Lam2001`). The
history of these results, with the places in the papers, is in the notes of Goodearl and
Warfield (Chapter 3, Notes of {cite}`GoodearlWarfield2004`). That a ring is semisimple if and
only if it is artinian without nilpotent ideals other than zero, a form of
{prf:ref}`thm-semisimple-j-semisimple`, goes back to Noether {cite:p}`Noether1929`.

Nakayama's lemma was first proved by Jacobson, for right ideals of the ring that are contained
in the radical. Azumaya carried the proof over to finitely generated modules in 1951
{cite:p}`Azumaya1951`, and Nakayama derived it from a more general result in the same year
{cite:p}`Nakayama1951`. For ideals of commutative rings it was used before by Krull (p. 61 of
{cite}`Lam2001`). Lam reports that Nakayama proposed to name it after Krull and Azumaya in the
commutative case, and after Jacobson and Azumaya otherwise.

The second part of {prf:ref}`prop-algebraic-radical`, on algebras whose dimension is smaller
than the cardinality of the field, is due to Amitsur {cite:p}`Amitsur1956`. The text follows
Section 4 of Lam's book, where J-semisimple rings are kept apart from semisimple rings; Lam
warns that many books and papers call the former semisimple (p. 52 of {cite}`Lam2001`). The
regular rings of {prf:ref}`prop-regular-j-semisimple` come from von Neumann
([](#sec-regular-rings)).
