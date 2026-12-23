---
description: "Artinian rings, nilpotence of the Jacobson radical, semiprimary rings, and the equivalence of the artinian and noetherian conditions for modules over a semiprimary ring."
---

(sec-hopkins-levitzki)=
# Artinian rings and the Hopkins–Levitzki theorem

In a left artinian ring the Jacobson radical is nilpotent and the quotient by
it is semisimple. This is enough to show that the descending chain condition
on left ideals implies the ascending one.

:::{prf:theorem}
:label: thm-artinian-radical-nilpotent

If $R$ is a left artinian ring, then $\mathrm{rad}\,R$ is nilpotent; it is the
largest nilpotent left ideal and the largest nilpotent right ideal of $R$. In particular every nil one-sided ideal of a
left artinian ring is nilpotent.
:::

:::{prf:proof}
Put $J=\mathrm{rad}\,R$. By the descending chain condition,
$J^k=J^{k+1}=\cdots=I$ for some $k$. If $I\neq0$, choose a left ideal
$\mathfrak{A}_0$ minimal among those with $I\mathfrak{A}_0\neq0$, and $a\in
\mathfrak{A}_0$ with $Ia\neq0$. Since $I(Ia)=I^2a=Ia\neq0$, minimality gives
$Ia=\mathfrak{A}_0$, so $a=ya$ for some $y\in J$; as $1-y$ is a unit, $a=0$,
a contradiction. Thus $J$ is nilpotent, and it contains every nil one-sided
ideal by {prf:ref}`lem-nil-radical`.
:::

:::{prf:definition} Semiprimary ring
:label: def-semiprimary

A ring $R$ is *semiprimary* if $\mathrm{rad}\,R$ is nilpotent and
$R/\mathrm{rad}\,R$ is semisimple.
:::

:::{prf:theorem} Hopkins–Levitzki theorem
:label: thm-hopkins-levitzki

Let $R$ be a semiprimary ring. For a left $R$-module $M$ the following are
equivalent: $M$ is noetherian; $M$ is artinian; $M$ has a composition series.
In particular, a ring is left artinian if and only if it is left noetherian
and semiprimary, and every finitely generated left module over a left
artinian ring has a composition series.
:::

:::{prf:proof}
A left artinian ring is semiprimary: its radical is nilpotent by
{prf:ref}`thm-artinian-radical-nilpotent`, and $R/\mathrm{rad}\,R$ is
J-semisimple and left artinian, hence semisimple by
{prf:ref}`thm-semisimple-j-semisimple`. A module with a composition series
is noetherian and artinian ({prf:ref}`prop-chain-conditions`).
Conversely, let $J^n=0$ and suppose that $M$ is noetherian or artinian. Each
factor $J^iM/J^{i+1}M$ of the filtration
$M\supseteq JM\supseteq\dots\supseteq J^nM=0$ is a module over the semisimple
ring $R/J$, so a direct sum of simple modules
({prf:ref}`thm-semisimple-ring`), and the chain condition makes the sum
finite; so each factor, and hence $M$, has a composition series.
:::

:::{prf:example}
:label: ex-triangular-semiprimary

The ring $R$ of upper triangular $n\times n$ matrices over a division ring $k$
is semiprimary: its radical is the ideal $J$ of strictly
upper triangular matrices, with $J^n=0$, and $R/J\cong k^n$ is semisimple. It
has exactly $n$ simple left modules up to isomorphism, all one-dimensional
over $k$, and the column space $V=k^n$ has the unique composition series
$0=V_0\subsetneq V_1\subsetneq\dots\subsetneq V_n=V$, where $V_i$ consists
of the columns whose last $n-i$ entries vanish.
:::

% history

Artin's extension of Wedderburn's structure theorems from algebras to rings, in 1927, assumed
both the ascending and the descending chain condition on one-sided ideals
({cite}`Artin1927Hyperkomplex`; p. 30 of {cite}`Lam2001`). That the second condition implies the
first was apparently known neither to Noether nor to Artin (pp. 19 and 55 of {cite}`Lam2001`).

Hopkins proved in 1938 that in a ring with the descending chain condition on left ideals every
subring of nilpotent elements is nilpotent {cite:p}`Hopkins1938`. This was known before for
rings with both conditions. It gives {prf:ref}`thm-artinian-radical-nilpotent`: the radical is
nilpotent and the quotient by it is semisimple, so that the structure theory needs the
descending condition alone. Levitzki proved the same theorem independently, for the condition on
right ideals and with a bound for the exponent, in a paper that appeared in 1939
{cite:p}`Levitzki1939`. In that year Hopkins derived the ascending condition from the descending
one {cite:p}`Hopkins1939`, as Goodearl and Warfield record (Chapter 4, Notes of
{cite}`GoodearlWarfield2004`). {prf:ref}`thm-hopkins-levitzki` carries both names; Lam dates it
to 1939 and credits Hopkins and Levitzki with independent proofs (p. 55 of {cite}`Lam2001`). For
commutative rings the implication was obtained a few years earlier by Akizuki, who compared the
two chain conditions in 1935 {cite:p}`Akizuki1935`.

The notion of radical is now that of Jacobson ([](#sec-jacobson-radical)), which makes the proof
short. The text follows Section 4 of Lam's book {cite:p}`Lam2001`, where the theorem is stated
for semiprimary rings.
