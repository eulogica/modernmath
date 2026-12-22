(sec-ore)=
# Ore localisation

A commutative ring has a field of fractions exactly when it is an integral
domain; for noncommutative rings being a domain is necessary for an embedding in a
division ring, but not sufficient. The Ore condition is a simple sufficient
condition: fractions $as^{-1}$ can be added and multiplied as soon as every
left fraction $s^{-1}a$ can be rewritten as a right fraction. Rings of
fractions are constructed here on the right; the left
versions are symmetric.

:::{prf:definition} Right Ore set
:label: def-ore-set

Let $R$ be a ring and $S$ a multiplicative subset, that is, $1\in S$ and $S$
is closed under products. Then $S$ is a *right Ore set* if

1. for all $a\in R$ and $s\in S$ there are $b\in R$ and $t\in S$ with
   $at=sb$ ($S$ is *right permutable*), and
1. for all $a\in R$ and $s\in S$, $sa=0$ implies $at=0$ for some $t\in S$
   ($S$ is *right reversible*), and $0\notin S$.

The two conditions are called right permutability and right
reversibility.
:::

:::{prf:definition} Right ring of fractions
:label: def-ring-of-fractions

Let $S$ be a multiplicative subset of a ring $R$. A *right ring of
fractions* of $R$ with respect to $S$ is a ring $R[S^{-1}]$ with a ring
homomorphism $\varphi\colon R\to R[S^{-1}]$ such that $\varphi(s)$ is
invertible for every $s\in S$, every element of $R[S^{-1}]$ has the form
$\varphi(a)\varphi(s)^{-1}$ with $a\in R$ and $s\in S$, and $\varphi(a)=0$ if
and only if $as=0$ for some $s\in S$. It is unique up to isomorphism, and
every ring homomorphism $\psi\colon R\to B$ with $\psi(S)$ invertible factors
uniquely through $\varphi$.
:::

:::{prf:theorem} Ore's theorem
:label: thm-ore

Let $S$ be a multiplicative subset of a ring $R$. A right ring of fractions
$R[S^{-1}]$ exists if and only if $S$ is right permutable and right
reversible. If $S$ is a right Ore set,
then $R[S^{-1}]$ is the universal $S$-inverting ring, every element of it is
of the form $as^{-1}$, and the natural map $R\to R[S^{-1}]$ is injective when
the elements of $S$ are not zero divisors.
:::

:::{prf:proof}
On $R\times S$ put $(a_1,s_1)\sim(a_2,s_2)$ if $s_1t_1=s_2t_2\in S$ and
$a_1t_1=a_2t_2$ for some $t_1,t_2\in R$; write $a/s$ for the class of
$(a,s)$. By permutability any two fractions have a common denominator, and
one puts $a_1/s+a_2/s=(a_1+a_2)/s$; to multiply $a_1/s_1$ and $a_2/s_2$ one
chooses $a_3\in R$ and $s_3\in S$ with $s_1a_3=a_2s_3$ and puts
$(a_1/s_1)(a_2/s_2)=a_1a_3/(s_2s_3)$. Checking that these operations are
well defined and satisfy the ring axioms is routine, and $a\mapsto a/1$ is
the required homomorphism, whose kernel is $\{a:at=0\text{ for some }t\in
S\}$. Conversely, if $R[S^{-1}]$
exists, writing $\varphi(s)^{-1}\varphi(a)$ as $\varphi(b)\varphi(t)^{-1}$
gives permutability, and $sa=0$ gives $\varphi(a)=0$, hence reversibility.
:::

:::{prf:definition} Classical ring of quotients
:label: def-classical-quotients

The *classical right ring of quotients* $Q_{\mathrm{cl}}(R)$ of a ring $R$
is the right ring of fractions with respect to the set of non-zero-divisors
of $R$, when it exists. It exists if and only if $R$ satisfies the right Ore
condition: for every $a\in R$ and every non-zero-divisor $s$ there are $b\in
R$ and a non-zero-divisor $t$ with $sb=at$. Then $R$
embeds in $Q_{\mathrm{cl}}(R)$.
:::

:::{prf:definition} Ore domain
:label: def-ore-domain

A domain $R$ is a *right Ore domain* if the set of its non-zero elements
is a right Ore set, that is, if $aR\cap bR\neq0$ for all non-zero
$a,b\in R$; left Ore domains are defined symmetrically, and every commutative
domain is a left and right Ore domain.
:::

:::{prf:corollary}
:label: cor-ore-domain

A right Ore domain $R$ embeds in a division ring $K$ every element of which
has the form $ab^{-1}$ with $a,b\in R$, $b\neq0$. This division ring of right
fractions is unique up to isomorphism over $R$, and it is the universal ring
in which the non-zero elements of $R$ become invertible.
:::

:::{prf:proposition}
:label: prop-non-ore

Let $R$ be a domain that is not right Ore, and let $a,b\neq0$ with
$aR\cap bR=0$. Then the elements $a^nb$, $n\geq0$, are right linearly
independent, so $\sum_na^nbR$ is a direct sum of non-zero right ideals, each
isomorphic to $R$. Consequently every right
noetherian domain is a right Ore domain.
:::

:::{prf:proof}
If $\sum_ia^ibc_i=0$ with not all $c_i$ zero, cancel as many factors $a$ on
the left as possible to get $bc_0+abc_1+\dots+a^rbc_r=0$ with $c_0\neq0$;
then $bc_0\in aR\cap bR$, a contradiction. In a right noetherian ring the
chain $bR\subseteq bR\oplus abR\subseteq\cdots$ must stop.
:::

:::{prf:example}
:label: ex-non-ore

Free associative algebras on at least two generators are domains that are not
Ore domains. By {prf:ref}`prop-non-ore`,
Weyl algebras over fields of characteristic zero, which are noetherian
domains, are left and right Ore
domains, and the skew polynomial rings $k[x;\sigma]$ over a division ring $k$,
which are left noetherian domains, are left Ore
domains by the left version of the proposition. Embeddings in division rings
can also come from other constructions: group rings of ordered groups over
division rings embed in division rings of formal power series, by the Mal'cev– Neumann construction ({prf:ref}`cor-malcev-neumann`).
:::

% history

In 1931 Ore wanted to solve linear equations over noncommutative rings, and defined for this
purpose the rings without zero divisors in which any two elements have a common multiple. Ore
showed that these are the domains that have a division ring of fractions {cite:p}`Ore1931`; this
is {prf:ref}`cor-ore-domain`, and the condition of {prf:ref}`def-ore-domain` bears Ore's name.
Two years later the condition appeared in Littlewood's study of algebras with an infinite basis,
which constructs division algebras of fractions for the first Weyl algebras over the real and
the complex numbers {cite:p}`Littlewood1933`, and Ore developed the theory of the skew
polynomials of {prf:ref}`ex-non-ore` {cite:p}`Ore1933`.

That some domains do not embed in any division ring was shown by Mal'cev in 1937. The example is
the algebra of a semigroup that does not embed in a group {cite:p}`Malcev1937`.

The Ore condition was then carried over from domains to other rings. Asano proved in 1939 that a
ring has a classical right ring of quotients if and only if its non-zero-divisors satisfy the
Ore condition {cite:p}`Asano1939`, and in 1949 the same for a multiplicative set of
non-zero-divisors {cite:p}`Asano1949`. The general form of {prf:ref}`thm-ore`, with the
condition of reversibility for sets that contain zero divisors, was given by Gabriel in 1962
{cite:p}`Gabriel1962`. These origins are recorded by Goodearl and Warfield (Chapters 2, 4, 6 and
10, Notes of {cite}`GoodearlWarfield2004`). That a right noetherian domain is a right Ore domain
is also a consequence of Goldie's theorem of 1958 ([](#sec-goldie)).

The text follows Cohn's book {cite:p}`Cohn2006`, which attributes the conditions of
{prf:ref}`thm-ore` to Ore, and Section 15 of Stenström's lecture notes {cite:p}`Stenstrom1971`,
from which the terms permutable and reversible are taken. The examples are also in Lam's book
{cite:p}`Lam2001`.
