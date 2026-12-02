(sec-ore)=
# Ore localisation

A commutative ring has a field of fractions exactly when it is an integral
domain; for noncommutative rings being a domain is necessary but, as Mal'cev
showed, not sufficient (p. 37 of {cite}`Cohn2006`). Ore found a simple sufficient
condition: fractions $as^{-1}$ can be added and multiplied as soon as every
left fraction $s^{-1}a$ can be rewritten as a right fraction. Rings of
fractions are constructed here on the right, as in the sources; the left
versions are symmetric.

:::{prf:definition} Right Ore set
:label: def-ore-set

Let $R$ be a ring and $S$ a multiplicative subset, that is, $1\in S$ and $S$
is closed under products. Then $S$ is a *right Ore set*
(p. 38 of {cite}`Cohn2006`) if

1. for all $a\in R$ and $s\in S$ there are $b\in R$ and $t\in S$ with
   $at=sb$ ($S$ is *right permutable*), and
1. for all $a\in R$ and $s\in S$, $sa=0$ implies $at=0$ for some $t\in S$
   ($S$ is *right reversible*), and $0\notin S$.

Stenström calls the two conditions right permutability and right
reversibility (Section 15, axioms S3 and S5 of {cite}`Stenstrom1971`).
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
uniquely through $\varphi$ (Section 15, Proposition 15.4 and
Corollary 15.5 of {cite}`Stenstrom1971`).
:::

:::{prf:theorem} Ore's theorem
:label: thm-ore

Let $S$ be a multiplicative subset of a ring $R$. A right ring of fractions
$R[S^{-1}]$ exists if and only if $S$ is right permutable and right
reversible (Proposition 15.7 of {cite}`Stenstrom1971`). If $S$ is a right Ore set,
then $R[S^{-1}]$ is the universal $S$-inverting ring, every element of it is
of the form $as^{-1}$, and the natural map $R\to R[S^{-1}]$ is injective when
the elements of $S$ are not zero divisors (Theorem 0.7.1 of {cite}`Cohn2006`).
Cohn attributes these conditions to Ore (1931) (p. 37 of {cite}`Cohn2006`).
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
S\}$ (Theorem 0.7.1 and p. 39 of {cite}`Cohn2006`). Conversely, if $R[S^{-1}]$
exists, writing $\varphi(s)^{-1}\varphi(a)$ as $\varphi(b)\varphi(t)^{-1}$
gives permutability, and $sa=0$ gives $\varphi(a)=0$, hence reversibility
(Proposition 15.7 of {cite}`Stenstrom1971`).
:::

:::{prf:definition} Classical ring of quotients
:label: def-classical-quotients

The *classical right ring of quotients* $Q_{\mathrm{cl}}(R)$ of a ring $R$
is the right ring of fractions with respect to the set of non-zero-divisors
of $R$, when it exists. It exists if and only if $R$ satisfies the right Ore
condition: for every $a\in R$ and every non-zero-divisor $s$ there are $b\in
R$ and a non-zero-divisor $t$ with $sb=at$
(Section 15, Example 2 and Proposition 15.9 of {cite}`Stenstrom1971`). Then $R$
embeds in $Q_{\mathrm{cl}}(R)$.
:::

:::{prf:definition} Ore domain
:label: def-ore-domain

A domain $R$ is a *right Ore domain* if the set of its non-zero elements
is a right Ore set, that is, if $aR\cap bR\neq0$ for all non-zero
$a,b\in R$; left Ore domains are defined symmetrically, and every commutative
domain is a left and right Ore domain (p. 39 of {cite}`Cohn2006`).
:::

:::{prf:corollary}
:label: cor-ore-domain

A right Ore domain $R$ embeds in a division ring $K$ every element of which
has the form $ab^{-1}$ with $a,b\in R$, $b\neq0$. This division ring of right
fractions is unique up to isomorphism over $R$, and it is the universal ring
in which the non-zero elements of $R$ become invertible
(Theorem 0.7.1 and Corollary 0.7.2 of {cite}`Cohn2006`).
:::

:::{prf:proposition}
:label: prop-non-ore

Let $R$ be a domain that is not right Ore, and let $a,b\neq0$ with
$aR\cap bR=0$. Then the elements $a^nb$, $n\geq0$, are right linearly
independent, so $\sum_na^nbR$ is a direct sum of non-zero right ideals, each
isomorphic to $R$ (Proposition 0.7.6 of {cite}`Cohn2006`). Consequently every right
noetherian domain is a right Ore domain (Corollary 0.7.7 of {cite}`Cohn2006`).
:::

:::{prf:proof}
If $\sum_ia^ibc_i=0$ with not all $c_i$ zero, cancel as many factors $a$ on
the left as possible to get $bc_0+abc_1+\dots+a^rbc_r=0$ with $c_0\neq0$;
then $bc_0\in aR\cap bR$, a contradiction. In a right noetherian ring the
chain $bR\subseteq bR\oplus abR\subseteq\cdots$ must stop
(Proposition 0.7.6 and Corollary 0.7.7 of {cite}`Cohn2006`).
:::

:::{prf:example}
:label: ex-non-ore

Free associative algebras on at least two generators are domains that are not
Ore domains (p. 41 of {cite}`Cohn2006`). By {prf:ref}`prop-non-ore`,
Weyl algebras over fields of characteristic zero, which are noetherian
domains (Corollary 3.17 and p. 43 of {cite}`Lam2001`), are left and right Ore
domains, and the skew polynomial rings $k[x;\sigma]$ over a division ring $k$,
which are left noetherian domains (Example 1.25 of {cite}`Lam2001`), are left Ore
domains by the left version of the proposition. Embeddings in division rings
can also come from other constructions: group rings of ordered groups over
division rings embed in division rings of formal power series, by the
construction of Mal'cev and Neumann ({prf:ref}`cor-malcev-neumann`).
:::
