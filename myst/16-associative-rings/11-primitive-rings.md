(sec-primitive-rings)=
# Prime and primitive rings

In noncommutative rings the conditions on elements that define reduced rings,
domains, and fields have alternative generalisations, conditions on ideals
instead of elements: semiprime, prime, and primitive rings. A ring is left primitive if it has a faithful simple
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
\mathfrak{p}$ for every ideal $\mathfrak{A}$. The ring $R$ is *prime* (resp. *semiprime*) if
$0$ is a prime (resp. semiprime) ideal.
:::

:::{prf:proposition}
:label: prop-prime-ring

An ideal $\mathfrak{p}\neq R$ is prime if and only if $aRb\subseteq
\mathfrak{p}$ implies $a\in\mathfrak{p}$ or $b\in\mathfrak{p}$; so $R$ is prime if and only if $aRb=0$
implies $a=0$ or $b=0$. A ring is semiprime if and only if it has no non-zero
nilpotent ideal, if and only if it has no non-zero nilpotent left ideal. For commutative rings, the prime rings are
the integral domains and the semiprime rings are the reduced rings.
:::

:::{prf:definition} Primitive ring
:label: def-primitive-ring

A ring $R$ is *left primitive* (resp. *right primitive*) if it has a
faithful simple left (resp. right) module; such a ring is non-zero. An ideal
$\mathfrak{A}$ of $R$ is *left primitive* if $R/\mathfrak{A}$ is a left
primitive ring.
:::

:::{prf:proposition}
:label: prop-primitive-ideals

An ideal of $R$ is left primitive if and only if it is the annihilator of a
simple left $R$-module, and $\mathrm{rad}\,R$ is the intersection of the left
primitive ideals of $R$, and also of the right primitive ideals. A ring is J-semisimple if
and only if it has a faithful semisimple left module.
:::

:::{prf:proof}
If $\mathfrak{A}=\mathrm{ann}\,M$ for a simple module $M$, then $M$ is a
faithful simple $R/\mathfrak{A}$-module; conversely a faithful simple
$R/\mathfrak{A}$-module is a simple $R$-module with annihilator
$\mathfrak{A}$. The second statement then follows from
{prf:ref}`cor-jacobson-radical`. If $\mathrm{rad}\,R=0$, the direct sum
of a set of representatives of the simple modules is faithful; conversely the
radical annihilates every semisimple module.
:::

:::{prf:proposition}
:label: prop-primitive-implications

A simple ring is left and right primitive, and a left primitive ring is
J-semisimple and prime. J-semisimple rings
are semiprime, since the lower nilradical, the intersection of the prime
ideals, is a nil ideal and so lies in the Jacobson radical. A commutative ring is primitive
if and only if it is a field.
:::

:::{prf:proof}
A simple ring acts faithfully on every non-zero module. If $M$ is a faithful
simple left module, $\mathrm{rad}\,R$ annihilates $M$ and so vanishes; and for
non-zero ideals $\mathfrak{A},\mathfrak{B}$ faithfulness gives
$\mathfrak{A}M=M$ and $\mathfrak{B}M=M$, so $(\mathfrak{B}\mathfrak{A})M=M$
and $\mathfrak{B}\mathfrak{A}\neq0$. If $R$
is commutative and $M\cong R/\mathfrak{m}$ is faithful and simple, then
$\mathfrak{m}M=0$ forces $\mathfrak{m}=0$, so $R$ is a field.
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
it is prime.
:::

:::{prf:theorem}
:label: thm-primitive-minimal-ideal

Let $R$ be a ring with a minimal left ideal $\mathfrak{A}$. Then $R$ is prime
if and only if it is left primitive, if and only if it is right primitive. In
that case $R$ also has a minimal right ideal $\mathfrak{B}$, and every faithful
simple left (resp. right) $R$-module is isomorphic to $\mathfrak{A}$ (resp.
$\mathfrak{B}$).
:::

:::{prf:example}
:label: ex-primitive-rings

Let $k$ be a division ring and $V$ a non-zero right $k$-vector space. The ring
$E=\mathrm{End}(V_k)$ is left primitive, with the faithful simple module $V$;
it has a minimal left ideal, so it is also right primitive, and when
$\dim V_k$ is infinite it is neither simple nor left or right artinian. There are rings that
are left primitive but not right primitive. Over every field the free
algebra on at least two generators is left and right primitive.
:::

% history

The definition of prime ideals by products of ideals was introduced by Krull in 1928, for
commutative and for noncommutative rings. The second of the two papers carries the ideal theory
of commutative rings over to two-sided ideals {cite:p}`Krull1928Ideale`: decompositions into
primary components need not exist there, but the associated prime ideals do. Krull also
introduced the semiprime ideals of commutative rings, in 1929, and Nagata those of arbitrary
rings, in 1951 {cite:p}`Nagata1951`. McCoy described the intersection of the prime ideals of a
ring in 1949 {cite:p}`McCoy1949`, and Nagata and Levitzki showed independently that it is the
lower radical which Baer had defined in 1943 by means of nilpotent ideals {cite:p}`Baer1943`.
These origins are recorded by Goodearl and Warfield (Chapter 3, Notes of
{cite}`GoodearlWarfield2004`).

Primitive rings were introduced by Jacobson in 1945, in the paper on the radical
{cite:p}`Jacobson1945Radical`. They take the place that simple rings have in the theory with
chain conditions: primitive rings are dense rings of linear transformations ([](#sec-density)),
and J-semisimple rings are built from them. Rings with minimal left ideals had been studied by
Dieudonné in 1942. That paper defines the left and right socles of a ring, the sums of its
minimal left and right ideals, and extends Wedderburn's structure theorem to rings which are a
sum of isomorphic minimal left ideals {cite:p}`Dieudonne1942`.

Bergman constructed in 1964 a ring that is primitive on the right but not on the left
{cite:p}`Bergman1964`; its opposite is left but not right primitive. That the free algebra in
two variables over a field is left primitive is attributed to Samuel by Lam (Proposition 11.23
of {cite}`Lam2001`). Formanek showed that free algebras on at least two generators are primitive
over every field (p. 185 of {cite}`Lam2001`); the paper of 1973 treats the group rings of free
products {cite:p}`Formanek1973`.

The text follows Sections 10 and 11 of Lam's book {cite:p}`Lam2001`, where semiprime, prime, and
primitive rings are presented as generalisations of reduced rings, domains, and fields by
conditions on ideals in place of elements (p. 153 of {cite}`Lam2001`).
