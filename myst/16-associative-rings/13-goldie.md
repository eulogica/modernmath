(sec-goldie)=
# Goldie's theorem

Goldie's theorem says which rings have a semisimple classical ring of
quotients: those without non-zero nilpotent ideals that satisfy two finiteness
conditions on right ideals, finite dimension and the ascending chain
condition on right annihilators. In particular every semiprime right
noetherian ring has a semisimple classical right ring of quotients, just as
every right noetherian domain has a division ring of right fractions. The
statements are about right ideals and right modules.

:::{prf:definition} Goldie's conditions
:label: def-goldie-conditions

Let $A$ be a ring. A right ideal $I$ of $A$ is *essential* if it meets
every non-zero right ideal non-trivially. The ring $A$ is *right
finite-dimensional* if no right ideal of $A$ is the direct sum of infinitely
many non-zero right ideals. The
*right annihilator* of a subset $X$ is $r(X)=\{a\in A:Xa=0\}$, and the
left annihilator $l(X)$ is defined symmetrically; $A$ satisfies *ACC on
right annihilators* if the right ideals of the form $r(X)$ satisfy the
ascending chain condition. The *singular
right ideal* is $Z(A)=\{a\in A:r(a)\text{ is essential}\}$, a two-sided
ideal, and $A$ is *right non-singular* if $Z(A)=0$. The ring $A$ is said to have
max-rc if it is right finite-dimensional and max-ra if the right annihilators
$r(x)$ of single elements satisfy the ascending chain condition; rings
with both properties are called Goldie rings.
:::

:::{prf:lemma}
:label: lem-singular-nilpotent

If $A$ satisfies ACC on right annihilators, then its singular right ideal is
nilpotent.
:::

:::{prf:proof}
Put $Z=Z(A)$; it suffices to show that $r(Z^{n-1})\subsetneq r(Z^n)$ whenever
$Z^n\neq0$. By the chain condition, choose $a\in Z$ with $Z^{n-1}a\neq0$ and
$r(a)$ maximal among such elements. For $b\in Z$, $r(b)$ is essential, so
$r(b)\cap aA\neq0$: there is $c$ with $ac\neq0$ and $bac=0$, so $r(ba)\supsetneq r(a)$ and the choice of
$a$ gives $Z^{n-1}ba=0$. Hence $Z^na=0$, and $a\in r(Z^n)\setminus
r(Z^{n-1})$.
:::

:::{prf:lemma}
:label: lem-goldie-nil

If $A$ satisfies ACC on right annihilators and has no non-zero nilpotent
ideals, then every nil right or left ideal of $A$ is zero. It suffices that $A$ is semiprime and has
max-ra, by the argument below.
:::

:::{prf:proof}
Since $Aa$ is nil if and only if $aA$ is, it suffices to treat a nil left
ideal $Aa\neq0$. Choose $b\neq0$ in $Aa$ with $r(b)$ maximal. For $c\in A$
let $k$ be such that $(cb)^k=0\neq(cb)^{k-1}$. If $k\geq2$, then
$(cb)^{k-1}$ is a non-zero element of $Aa$ and $r(b)\subseteq
r((cb)^{k-1})$, so equality holds, and $cb\in r((cb)^{k-1})=r(b)$; if $k=1$,
then $cb=0$. Thus
$bAb=0$, so $(AbA)^2=0$ and $b=0$, a contradiction.
:::

:::{prf:lemma}
:label: lem-goldie-essential

If $A$ is right finite-dimensional and $r(c)=0$, then $cA$ is an essential
right ideal.
:::

:::{prf:proof}
If $I$ is a right ideal with $cA\cap I=0$, then the sum
$I+cI+c^2I+\cdots$ is direct, because $r(c)=0$; so $I=0$ by finite
dimension.
:::

:::{prf:theorem} Goldie's theorem
:label: thm-goldie

For a ring $A$ the following are equivalent:

1. the classical right ring of quotients of $A$ exists and is semisimple;
1. $A$ is right finite-dimensional and right non-singular, and has no
   non-zero nilpotent ideals;
1. $A$ is right finite-dimensional, satisfies ACC on right annihilators,
   and has no non-zero nilpotent ideals;
1. $A$ is right finite-dimensional and every essential right ideal of $A$
   contains a non-zero-divisor.

Condition (1) is also equivalent to the form of (3) in which the chain
condition is required only for the right annihilators of single elements:
the classical right ring of quotients of $A$ exists and is semisimple if and
only if $A$ is a semiprime ring with max-ra and max-rc.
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
contains $cA$, so $x\in Z(A)=0$, and $c$ is a non-zero-divisor. The remaining implications, which follow from the theory of the maximal right ring
of quotients, are given here without proof.
:::

:::{prf:corollary}
:label: cor-goldie-noetherian

Every semiprime right noetherian ring has a classical right ring of quotients,
and it is semisimple. This is a direct consequence of
{prf:ref}`thm-goldie`, deduced below; it also follows from the form
of the theorem for semiprime Goldie rings, since every right noetherian ring is a Goldie ring.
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

% history

For domains the question was settled by Ore in 1931 ({prf:ref}`thm-ore`). For rings with zero
divisors Asano showed in 1939 when the ring of quotients exists {cite:p}`Asano1939`, but no
condition on the ideals was known that would guarantee it and describe the quotients.

Goldie found such conditions in 1958. A ring has a classical ring of quotients on both sides
which is a matrix ring over a division ring if and only if it is prime and satisfies, on both
sides, the ascending chain condition on annihilators and the condition that direct sums of
ideals are finite {cite:p}`Goldie1958`. The one-sided version for prime rings is due to Lesieur
and Croisot, who modified Goldie's methods {cite:p}`LesieurCroisot1959`. In 1960 Goldie
characterised the rings with a semisimple classical right ring of quotients, as in
{prf:ref}`thm-goldie`, and proved on the way that the essential right ideals of a semiprime ring
with these conditions contain non-zero-divisors {cite:p}`Goldie1960`. The modules of finite
dimension and their dimension also come from these papers. This account follows the notes of
Goodearl and Warfield, which give the places in the papers (Chapters 5 and 6, Notes of
{cite}`GoodearlWarfield2004`).

The singular ideal was introduced by Johnson in 1951 {cite:p}`Johnson1951`. That it is nilpotent
under the ascending chain condition on right annihilators, {prf:ref}`lem-singular-nilpotent`,
comes from a proof of Mewborn and Winton {cite:p}`MewbornWinton1969`. {prf:ref}`lem-goldie-nil`
is close to a theorem of Levitzki of 1945, that the nil one-sided ideals of a right noetherian
ring are nilpotent {cite:p}`Levitzki1945`.

The text follows Section 22 of Stenström's lecture notes {cite:p}`Stenstrom1971`, which prove
the theorem by means of the maximal right ring of quotients. The names max-ra, max-rc, and Goldie
ring are used here as in Passman's book (Chapter 10 of {cite}`Passman1977`), where the chain
condition is required only for the annihilators of single elements and Goldie is credited with
the theorem in this form.
