(sec-goldie)=
# Goldie's theorem

Goldie's theorem says which rings have a semisimple classical ring of
quotients: those without non-zero nilpotent ideals that satisfy two finiteness
conditions on right ideals, finite dimension and the ascending chain
condition on right annihilators. In particular every semiprime right
noetherian ring has a semisimple classical right ring of quotients, just as
every right noetherian domain has a division ring of right fractions. The
statements follow Stenström, who works with right modules.

:::{prf:definition} Goldie's conditions
:label: def-goldie-conditions

Let $A$ be a ring. A right ideal $I$ of $A$ is *essential* if it meets
every non-zero right ideal non-trivially. The ring $A$ is *right
finite-dimensional* if no right ideal of $A$ is the direct sum of infinitely
many non-zero right ideals (Section 11, Exercise 4 of {cite}`Stenstrom1971`). The
*right annihilator* of a subset $X$ is $r(X)=\{a\in A:Xa=0\}$, and the
left annihilator $l(X)$ is defined symmetrically; $A$ satisfies *ACC on
right annihilators* if the right ideals of the form $r(X)$ satisfy the
ascending chain condition (p. 124 of {cite}`Stenstrom1971`). The *singular
right ideal* is $Z(A)=\{a\in A:r(a)\text{ is essential}\}$, a two-sided
ideal, and $A$ is *right non-singular* if $Z(A)=0$ (Section 3,
Proposition 3.3 and pp. 14–17 of {cite}`Stenstrom1971`). Passman says that $A$ has
max-rc if it is right finite-dimensional and max-ra if the right annihilators
$r(x)$ of single elements satisfy the ascending chain condition, calls rings
with both properties Goldie rings, and proves that the singular right ideal
is an ideal (Chapter 10, pp. 452 and 455, and Lemma 4.6 of {cite}`Passman1977`).
:::

:::{prf:lemma}
:label: lem-singular-nilpotent

If $A$ satisfies ACC on right annihilators, then its singular right ideal is
nilpotent (Lemma 22.3 of {cite}`Stenstrom1971`).
:::

:::{prf:proof}
Put $Z=Z(A)$; it suffices to show that $r(Z^{n-1})\subsetneq r(Z^n)$ whenever
$Z^n\neq0$. By the chain condition, choose $a\in Z$ with $Z^{n-1}a\neq0$ and
$r(a)$ maximal among such elements. For $b\in Z$, $r(b)$ is essential, so
$r(b)\cap aA\neq0$: there is $c$ with $ac\neq0$ and $bac=0$, so $r(ba)\supsetneq r(a)$ and the choice of
$a$ gives $Z^{n-1}ba=0$. Hence $Z^na=0$, and $a\in r(Z^n)\setminus
r(Z^{n-1})$ (Lemma 22.3 of {cite}`Stenstrom1971`).
:::

:::{prf:lemma}
:label: lem-goldie-nil

If $A$ satisfies ACC on right annihilators and has no non-zero nilpotent
ideals, then every nil right or left ideal of $A$ is zero
(Lemma 22.7 of {cite}`Stenstrom1971`). Passman proves this for semiprime rings with
max-ra, by the argument below (Chapter 10, Lemma 4.7 of {cite}`Passman1977`).
:::

:::{prf:proof}
Since $Aa$ is nil if and only if $aA$ is, it suffices to treat a nil left
ideal $Aa\neq0$. Choose $b\neq0$ in $Aa$ with $r(b)$ maximal. For $c\in A$
let $k$ be such that $(cb)^k=0\neq(cb)^{k-1}$. If $k\geq2$, then
$(cb)^{k-1}$ is a non-zero element of $Aa$ and $r(b)\subseteq
r((cb)^{k-1})$, so equality holds, and $cb\in r((cb)^{k-1})=r(b)$; if $k=1$,
then $cb=0$. Thus
$bAb=0$, so $(AbA)^2=0$ and $b=0$, a contradiction
(Lemma 22.7 of {cite}`Stenstrom1971`).
:::

:::{prf:lemma}
:label: lem-goldie-essential

If $A$ is right finite-dimensional and $r(c)=0$, then $cA$ is an essential
right ideal (Lemma 22.8 of {cite}`Stenstrom1971`).
:::

:::{prf:proof}
If $I$ is a right ideal with $cA\cap I=0$, then the sum
$I+cI+c^2I+\cdots$ is direct, because $r(c)=0$; so $I=0$ by finite
dimension (Lemma 22.8 of {cite}`Stenstrom1971`).
:::

:::{prf:theorem} Goldie's theorem
:label: thm-goldie

For a ring $A$ the following are equivalent
(Theorem 22.6 of {cite}`Stenstrom1971`):

1. the classical right ring of quotients of $A$ exists and is semisimple;
1. $A$ is right finite-dimensional and right non-singular, and has no
   non-zero nilpotent ideals;
1. $A$ is right finite-dimensional, satisfies ACC on right annihilators,
   and has no non-zero nilpotent ideals;
1. $A$ is right finite-dimensional and every essential right ideal of $A$
   contains a non-zero-divisor.

Stenström calls this Goldie's theorem and refers to the work of Goldie
(p. 126 and Section 22, References of {cite}`Stenstrom1971`). Passman attributes
to Goldie the equivalence of (1) with the form of (3) in which the chain
condition is required only for the right annihilators of single elements:
the classical right ring of quotients of $A$ exists and is semisimple if and
only if $A$ is a semiprime ring with max-ra and max-rc
(Chapter 10, Theorem 4.10 of {cite}`Passman1977`).
:::

:::{prf:proof}
For (3)$\Rightarrow$(2), $Z(A)$ is a nilpotent ideal by
{prf:ref}`lem-singular-nilpotent`, hence zero. For (3)$\Rightarrow$(4), let
$I$ be an essential right ideal. By {prf:ref}`lem-goldie-nil`, $I$ is not
nil, and the chain condition gives $a_1\neq0$ in $I$ with $r(a_1)=r(a_1^2)$;
if $I\cap r(a_1)\neq0$, choose $a_2\neq0$ there with $r(a_2)=r(a_2^2)$, and so
on. The sum $a_1A+\dots+a_kA$ is direct at each step, so by finite dimension
$I\cap r(a_1)\cap\dots\cap r(a_k)=0$ for some $k$, and since $I$ is essential,
$r(a_1)\cap\dots\cap r(a_k)=0$. As the sum is direct, $c=a_1+\dots+a_k\in I$
has $r(c)=r(a_1)\cap\dots\cap r(a_k)=0$, so
$cA$ is essential by {prf:ref}`lem-goldie-essential`; if $xc=0$, then $r(x)$
contains $cA$, so $x\in Z(A)=0$, and $c$ is a non-zero-divisor. Stenström
derives the remaining implications from the theory of the maximal right ring
of quotients (Theorem 20.2 and Propositions 19.7, 22.1
and 22.5 of {cite}`Stenstrom1971`).
:::

:::{prf:corollary}
:label: cor-goldie-noetherian

Every semiprime right noetherian ring has a classical right ring of quotients,
and it is semisimple. This is a direct consequence of
{prf:ref}`thm-goldie`, deduced below; it also follows from Passman's form
of the theorem, since every right noetherian ring is a Goldie ring
(Chapter 10, p. 455 and Theorem 4.10 of {cite}`Passman1977`).
:::

:::{prf:proof}
A right noetherian ring is right finite-dimensional, since an infinite direct
sum $I_1\oplus I_2\oplus\cdots$ of non-zero right ideals gives the strictly
ascending chain $I_1\subsetneq I_1\oplus I_2\subsetneq\cdots$, and it
satisfies ACC on right annihilators, which are right ideals. A semiprime ring
has no non-zero nilpotent ideals ({prf:ref}`prop-prime-ring`), so
condition (3) of {prf:ref}`thm-goldie` holds.
:::

:::{prf:remark}
:label: rem-goldie-domains

For a domain, right finite dimension already implies the right Ore
condition: by {prf:ref}`prop-non-ore` a domain that is not right Ore
contains an infinite direct sum of non-zero right ideals. A right
finite-dimensional domain therefore has a division ring of right fractions
({prf:ref}`cor-ore-domain`), in accordance with Goldie's theorem, since a
domain has no non-zero nilpotent ideals and is right non-singular: if $r(a)$
is essential, it is non-zero, and $a=0$.
:::
