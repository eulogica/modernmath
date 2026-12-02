(sec-jacobson-radical)=
# The Jacobson radical and Nakayama's lemma

The Jacobson radical of a ring is the intersection of its maximal left ideals;
it is the set of elements that act as zero on every simple module. Rings with
zero radical, the J-semisimple rings, generalise the semisimple rings to rings
without chain conditions, and a ring is semisimple exactly when it is
J-semisimple and left artinian. Nakayama's lemma, the most used property of
the radical, says that the radical cannot cover a non-zero finitely generated
module. Lam places Jacobson's paper of 1945 at the origin of the general
theory (p. 49 of {cite}`Lam2001`).

:::{prf:definition} Jacobson radical
:label: def-jacobson-radical

The *Jacobson radical* $\mathrm{rad}\,R$ of a non-zero ring $R$ is the
intersection of all maximal left ideals of $R$; for $R=0$ it is $0$
(p. 50 of {cite}`Lam2001`). The *annihilator* of a left $R$-module $M$ is the
ideal $\mathrm{ann}\,M=\{r\in R:rM=0\}$ (p. 50 of {cite}`Lam2001`).
:::

:::{prf:lemma}
:label: lem-jacobson-radical

For an element $y$ of a ring $R$ the following are equivalent
(Lemmas 4.1 and 4.3 of {cite}`Lam2001`):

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
units (Lemmas 4.1 and 4.3, and Corollary 4.2 of {cite}`Lam2001`).
:::

:::{prf:corollary}
:label: cor-jacobson-radical

For every ring $R$, $\mathrm{rad}\,R$ is the intersection of the annihilators
of the simple left $R$-modules; in particular it is an ideal. It is the
largest left ideal $\mathfrak{A}$ with $1+\mathfrak{A}$ contained in the group
of units, and it is also the intersection of the maximal right ideals of $R$
(Corollaries 4.2 and 4.5 of {cite}`Lam2001`).
:::

:::{prf:definition} J-semisimple ring
:label: def-j-semisimple

A ring $R$ is *Jacobson semisimple*, or *J-semisimple*, or
*semiprimitive*, if $\mathrm{rad}\,R=0$ (Definition 4.7 of {cite}`Lam2001`).
If $\mathfrak{A}$ is an ideal contained in $\mathrm{rad}\,R$, then
$\mathrm{rad}(R/\mathfrak{A})=(\mathrm{rad}\,R)/\mathfrak{A}$; in particular
$R/\mathrm{rad}\,R$ is J-semisimple, and it has the same simple left modules
as $R$ (Propositions 4.6 and 4.8 of {cite}`Lam2001`).
:::

:::{prf:remark}
:label: rem-semisimple-terminology

Lam warns that many books and papers call J-semisimple rings semisimple; in
the entries on rings and modules, as in his book, a semisimple ring is one whose modules are all
semisimple ({prf:ref}`def-semisimple-ring`) (p. 52 of {cite}`Lam2001`). The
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
of $n$ of its elements vanish (Definition 4.9 of {cite}`Lam2001`). Every nil left
or right ideal is contained in $\mathrm{rad}\,R$ (Lemma 4.11 of {cite}`Lam2001`).
A finite sum of nilpotent left ideals is nilpotent
(Lemma 4.10 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $\mathfrak{A}$ is a nil left ideal and $y\in\mathfrak{A}$, then $xy$ is
nilpotent for every $x$, so $1-xy$ is invertible with inverse
$\sum_i(xy)^i$, and $y\in\mathrm{rad}\,R$ by {prf:ref}`lem-jacobson-radical`;
right ideals are handled by the left-right symmetry of
{prf:ref}`cor-jacobson-radical`. If $\mathfrak{A}^n=\mathfrak{B}^n=0$,
every product of $2n$ elements of $\mathfrak{A}+\mathfrak{B}$ expands into
products with at least $n$ factors from $\mathfrak{A}$ or $n$ factors from
$\mathfrak{B}$, which vanish since these are left ideals
(Lemmas 4.10 and 4.11 of {cite}`Lam2001`).
:::

:::{prf:theorem} Nakayama's lemma
:label: thm-nakayama

For a left ideal $J$ of a ring $R$ the following are equivalent
(Lemma 4.22 of {cite}`Lam2001`):

1. $J\subseteq\mathrm{rad}\,R$;
1. for every finitely generated left $R$-module $M$, $JM=M$ implies
   $M=0$;
1. for all left $R$-modules $N\subseteq M$ with $M/N$ finitely generated,
   $N+JM=M$ implies $N=M$.

Lam reports that the idea goes back to W. Krull in the commutative case, with
the module-theoretic forms due to G. Azumaya and T. Nakayama, and that
Nakayama himself suggested the names Krull–Azumaya and Jacobson–Azumaya
for the commutative and noncommutative cases (p. 61 of {cite}`Lam2001`).
:::

:::{prf:proof}
For (1)$\Rightarrow$(2), suppose $JM=M\neq0$ and let $m_1,\dots,m_k$ be a
minimal set of generators. Then $m_1=r_1m_1+\dots+r_km_k$ with $r_i\in
JR\subseteq\mathrm{rad}\,R$, since $\mathrm{rad}\,R$ is an ideal
({prf:ref}`cor-jacobson-radical`); since $1-r_1$ is a unit,
$m_1\in Rm_2+\dots+Rm_k$, a contradiction. Applying
(2) to $M/N$ gives (3). For (3)$\Rightarrow$(1), if $y\in J$ lies outside a
maximal left ideal $\mathfrak{m}$, then $\mathfrak{m}+JR=R$, and (3) with
$M=R$ and $N=\mathfrak{m}$ gives $\mathfrak{m}=R$, a contradiction
(Lemma 4.22 of {cite}`Lam2001`).
:::

:::{prf:theorem}
:label: thm-semisimple-j-semisimple

For a ring $R$ the following are equivalent
(Theorem 4.14 of {cite}`Lam2001`):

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
{prf:ref}`prop-semisimple-module`. Lam also proves (3)$\Rightarrow$(1)
(Theorem 4.14 and p. 55 of {cite}`Lam2001`).
:::

:::{prf:proposition}
:label: prop-regular-j-semisimple

Von Neumann regular rings are J-semisimple (Corollary 4.24 of {cite}`Lam2001`). A ring is semisimple if and only
if it is left noetherian and von Neumann regular (Theorem 4.25 of {cite}`Lam2001`).
For a semisimple right module $M$ over a ring $k$, the ring $\mathrm{End}(M_k)$
is von Neumann regular (Proposition 4.27 of {cite}`Lam2001`); for instance, the
endomorphism ring of an infinite-dimensional vector space is von Neumann
regular but not semisimple (p. 63 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $a=axa$ and $a\in\mathrm{rad}\,R$, then $a(1-xa)=0$ with $1-xa$ a unit,
so $a=0$ (Corollary 4.24 of {cite}`Lam2001`). In a left noetherian von Neumann
regular ring every left ideal is finitely generated, hence generated by an
idempotent and a direct summand of ${}_RR$ (Theorems 4.23
and 4.25 of {cite}`Lam2001`).
:::

:::{prf:example}
:label: ex-radicals

The following computations are in (pp. 56–58 and Corollaries 4.16
and 4.17 of {cite}`Lam2001`).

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
$R$ (Proposition 4.18 and Corollary 4.19 of {cite}`Lam2001`). The same conclusion
holds whenever $\dim_kR$ is smaller than the cardinality of $k$, for instance
for countably generated algebras over uncountable fields; Lam attributes this
to Amitsur (Theorem 4.20 and Corollary 4.21 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $x\in\mathrm{rad}\,R$ satisfies $x^r+a_1x^{r+1}+\dots+a_nx^{r+n}=0$, then
$x^r(1+a_1x+\dots+a_nx^n)=0$, and the second factor is a unit by
{prf:ref}`lem-jacobson-radical`, so $x^r=0$. For an algebraic algebra the
radical is therefore nil, and it contains every nil ideal by
{prf:ref}`lem-nil-radical` (Proposition 4.18 and
Corollary 4.19 of {cite}`Lam2001`).
:::
