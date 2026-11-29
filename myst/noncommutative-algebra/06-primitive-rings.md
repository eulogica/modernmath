(sec-primitive-rings)=
# Prime and primitive rings

In noncommutative rings the conditions on elements that define reduced rings,
domains and fields have alternative generalisations, conditions on ideals
instead of elements: semiprime, prime and primitive rings
(p. 153 of {cite}`Lam2001`). A ring is left primitive if it has a faithful simple
left module; the J-semisimple rings are the rings with a faithful semisimple
module, and the Jacobson radical is the intersection of the primitive
ideals. For left artinian rings these notions reduce to semisimple and simple
rings.

:::{prf:definition} Prime and semiprime ideals and rings
:label: def-prime-ring

An ideal $\mathfrak{p}$ of a ring $R$ is *prime* if $\mathfrak{p}\neq R$
and $\mathfrak{A}\mathfrak{B}\subseteq\mathfrak{p}$ implies
$\mathfrak{A}\subseteq\mathfrak{p}$ or $\mathfrak{B}\subseteq\mathfrak{p}$ for
ideals $\mathfrak{A},\mathfrak{B}$ of $R$; it is *semiprime* if
$\mathfrak{A}^2\subseteq\mathfrak{p}$ implies $\mathfrak{A}\subseteq
\mathfrak{p}$ for every ideal $\mathfrak{A}$ (Definitions 10.1
and 10.8 of {cite}`Lam2001`). The ring $R$ is *prime* (resp. *semiprime*) if
$0$ is a prime (resp. semiprime) ideal (Definition 10.15 of {cite}`Lam2001`).
:::

:::{prf:proposition}
:label: prop-prime-ring

An ideal $\mathfrak{p}\neq R$ is prime if and only if $aRb\subseteq
\mathfrak{p}$ implies $a\in\mathfrak{p}$ or $b\in\mathfrak{p}$
(Proposition 10.2 of {cite}`Lam2001`); so $R$ is prime if and only if $aRb=0$
implies $a=0$ or $b=0$. A ring is semiprime if and only if it has no non-zero
nilpotent ideal, if and only if it has no non-zero nilpotent left ideal
(Proposition 10.16 of {cite}`Lam2001`). For commutative rings, the prime rings are
the integral domains and the semiprime rings are the reduced rings
(p. 158 of {cite}`Lam2001`).
:::

:::{prf:definition} Primitive ring
:label: def-primitive-ring

A ring $R$ is *left primitive* (resp. *right primitive*) if it has a
faithful simple left (resp. right) module; such a ring is non-zero. An ideal
$\mathfrak{A}$ of $R$ is *left primitive* if $R/\mathfrak{A}$ is a left
primitive ring (Definitions 11.2 and 11.3 of {cite}`Lam2001`).
:::

:::{prf:proposition}
:label: prop-primitive-ideals

An ideal of $R$ is left primitive if and only if it is the annihilator of a
simple left $R$-module, and $\mathrm{rad}\,R$ is the intersection of the left
primitive ideals of $R$, and also of the right primitive ideals
(Proposition 11.4 and Corollary 11.5 of {cite}`Lam2001`). A ring is J-semisimple if
and only if it has a faithful semisimple left module
(Proposition 11.1 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $\mathfrak{A}=\mathrm{ann}\,M$ for a simple module $M$, then $M$ is a
faithful simple $R/\mathfrak{A}$-module; conversely a faithful simple
$R/\mathfrak{A}$-module is a simple $R$-module with annihilator
$\mathfrak{A}$. The second statement then follows from
{prf:ref}`cor-jacobson-radical`. If $\mathrm{rad}\,R=0$, the direct sum
of a set of representatives of the simple modules is faithful; conversely the
radical annihilates every semisimple module
(Propositions 11.1 and 11.4 of {cite}`Lam2001`).
:::

:::{prf:proposition}
:label: prop-primitive-implications

A simple ring is left and right primitive, and a left primitive ring is
J-semisimple and prime (Proposition 11.6 of {cite}`Lam2001`). J-semisimple rings
are semiprime, since the lower nilradical, the intersection of the prime
ideals, is a nil ideal and so lies in the Jacobson radical
(Definition 10.13 and (10.14) of {cite}`Lam2001`). A commutative ring is primitive
if and only if it is a field (Proposition 11.8 of {cite}`Lam2001`).
:::

:::{prf:proof}
A simple ring acts faithfully on every non-zero module. If $M$ is a faithful
simple left module, $\mathrm{rad}\,R$ annihilates $M$ and so vanishes; and for
non-zero ideals $\mathfrak{A},\mathfrak{B}$ faithfulness gives
$\mathfrak{A}M=M$ and $\mathfrak{B}M=M$, so $(\mathfrak{B}\mathfrak{A})M=M$
and $\mathfrak{B}\mathfrak{A}\neq0$ (Proposition 11.6 of {cite}`Lam2001`). If $R$
is commutative and $M\cong R/\mathfrak{m}$ is faithful and simple, then
$\mathfrak{m}M=0$ forces $\mathfrak{m}=0$, so $R$ is a field
(Proposition 11.8 of {cite}`Lam2001`).
:::

:::{figure} ../../figures/ring-classes.svg
:name: fig-ring-classes
:figclass: enc-figure
:alt: Implications between classes of rings: semisimple implies J-semisimple implies semiprime; simple implies left primitive implies prime; left primitive implies J-semisimple and prime implies semiprime; a simple left artinian ring is semisimple; for left artinian rings the horizontal implications are equivalences
:width: 100%

Implications between classes of rings, as in {prf:ref}`prop-primitive-implications` and {prf:ref}`prop-artinian-primitive`: simple rings are left primitive, left primitive rings are prime and J-semisimple, semisimple rings are J-semisimple, and J-semisimple and prime rings are semiprime; simple left artinian rings are semisimple. For left artinian rings each horizontal implication is an equivalence.
:::

:::{prf:proposition}
:label: prop-artinian-primitive

Let $R$ be a left artinian ring. Then $R$ is semisimple if and only if it is
J-semisimple, if and only if it is semiprime; and $R$ is simple if and only if
it is left primitive, if and only if it is right primitive, if and only if
it is prime (Proposition 11.7 of {cite}`Lam2001`).
:::

:::{prf:theorem}
:label: thm-primitive-minimal-ideal

Let $R$ be a ring with a minimal left ideal $\mathfrak{A}$. Then $R$ is prime
if and only if it is left primitive, if and only if it is right primitive. In
that case $R$ also has a minimal right ideal $\mathfrak{B}$, and every faithful
simple left (resp. right) $R$-module is isomorphic to $\mathfrak{A}$ (resp.
$\mathfrak{B}$) (Theorem 11.11 of {cite}`Lam2001`).
:::

:::{prf:example}
:label: ex-primitive-rings

Let $k$ be a division ring and $V$ a non-zero right $k$-vector space. The ring
$E=\mathrm{End}(V_k)$ is left primitive, with the faithful simple module $V$;
it has a minimal left ideal, so it is also right primitive, and when
$\dim V_k$ is infinite it is neither simple nor left or right artinian
(pp. 174–175 of {cite}`Lam2001`). Lam reports that G. Bergman constructed, in
1965, a ring that is left primitive but not right primitive
(p. 172 of {cite}`Lam2001`). Free algebras on at least two generators are primitive: for every field $k$, the
free algebra in two non-commuting variables is left primitive, by a
construction of Samuel, and E. Formanek proved that over every field the free
algebra on at least two generators is left and right primitive
(Proposition 11.23 and p. 185 of {cite}`Lam2001`).
:::
