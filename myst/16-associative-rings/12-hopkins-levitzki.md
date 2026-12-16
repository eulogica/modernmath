---
description: "Artinian rings, nilpotence of the Jacobson radical, semiprimary rings, and the Hopkins–Levitzki theorem relating artinian and noetherian modules."
---

(sec-hopkins-levitzki)=
# Artinian rings and the Hopkins–Levitzki theorem

In a left artinian ring the Jacobson radical is nilpotent and the quotient by
it is semisimple. This is enough to show that the descending chain condition
on left ideals implies the ascending one, a fact that, as Lam notes, was
unknown to Noether and Artin and was proved some years later by Hopkins and
by Levitzki (p. 19 of {cite}`Lam2001`). Artin himself worked with rings satisfying
both chain conditions (p. 30 of {cite}`Lam2001`).

:::{prf:theorem}
:label: thm-artinian-radical-nilpotent

If $R$ is a left artinian ring, then $\mathrm{rad}\,R$ is nilpotent; it is the
largest nilpotent left ideal and the largest nilpotent right ideal of $R$
(Theorem 4.12 of {cite}`Lam2001`). In particular every nil one-sided ideal of a
left artinian ring is nilpotent (Corollary 4.13 of {cite}`Lam2001`).
:::

:::{prf:proof}
Put $J=\mathrm{rad}\,R$. By the descending chain condition,
$J^k=J^{k+1}=\cdots=I$ for some $k$. If $I\neq0$, choose a left ideal
$\mathfrak{A}_0$ minimal among those with $I\mathfrak{A}_0\neq0$, and $a\in
\mathfrak{A}_0$ with $Ia\neq0$. Since $I(Ia)=I^2a=Ia\neq0$, minimality gives
$Ia=\mathfrak{A}_0$, so $a=ya$ for some $y\in J$; as $1-y$ is a unit, $a=0$,
a contradiction. Thus $J$ is nilpotent, and it contains every nil one-sided
ideal by {prf:ref}`lem-nil-radical` (Theorem 4.12 of {cite}`Lam2001`).
:::

:::{prf:definition} Semiprimary ring
:label: def-semiprimary

A ring $R$ is *semiprimary* if $\mathrm{rad}\,R$ is nilpotent and
$R/\mathrm{rad}\,R$ is semisimple (Theorem 4.15 of {cite}`Lam2001`).
:::

:::{prf:theorem} Hopkins–Levitzki theorem
:label: thm-hopkins-levitzki

Let $R$ be a semiprimary ring. For a left $R$-module $M$ the following are
equivalent: $M$ is noetherian; $M$ is artinian; $M$ has a composition series.
In particular, a ring is left artinian if and only if it is left noetherian
and semiprimary, and every finitely generated left module over a left
artinian ring has a composition series (Theorem 4.15 of {cite}`Lam2001`). Lam
dates the theorem to 1939 and says that Hopkins and Levitzki obtained it
independently (pp. 19 and 55 of {cite}`Lam2001`).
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
finite; so each factor, and hence $M$, has a composition series
(Theorem 4.15 of {cite}`Lam2001`).
:::

:::{prf:example}
:label: ex-triangular-semiprimary

The ring $R$ of upper triangular $n\times n$ matrices over a division ring $k$
is semiprimary: its radical is the ideal $J$ of strictly
upper triangular matrices, with $J^n=0$, and $R/J\cong k^n$ is semisimple. It
has exactly $n$ simple left modules up to isomorphism, all one-dimensional
over $k$, and the column space $V=k^n$ has the unique composition series
$0=V_0\subsetneq V_1\subsetneq\dots\subsetneq V_n=V$, where $V_i$ consists
of the columns whose last $n-i$ entries vanish (p. 57 of {cite}`Lam2001`).
:::
