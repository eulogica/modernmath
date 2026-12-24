(sec-very-small-doubling)=
# Sets of very small doubling

If a finite set $A$ in a group satisfies $|AA|=|A|$, then $A$ is a coset of a subgroup. If the doubling $|AA|/|A|$ is a little larger
than $1$, the set $A$ is still close to a finite subgroup. For doubling less than $3/2$, the set $A^{-1}A$ is a subgroup, and $A$
fills more than two thirds of one of its cosets. As long as the doubling stays below $2$ by a fixed amount, $A$ is covered by a
bounded number of cosets of a finite subgroup. For all sets with doubling less than $2$ there is no common bound, as the
arithmetic progressions in the integers show.

This page contains the following statements.

* {prf:ref}`prop-no-doubling`: sets with $|AA|=|A|$.
* {prf:ref}`lem-very-small-doubling`: representations as quotients.
* {prf:ref}`thm-doubling-three-halves`: doubling less than $3/2$.
* {prf:ref}`thm-doubling-golden-ratio`: quotient sets and the golden ratio.
* {prf:ref}`lem-hamidoune-connectivity`: Hamidoune's connectivity.
* {prf:ref}`thm-doubling-less-than-two`: doubling less than $2$.
* {prf:ref}`ex-very-small-doubling`: the bounds $3/2$ and $2$ cannot be improved.

The number of elements of a finite set $A$ is denoted by $|A|$, and $A^{-1}$ is the set of the inverses of the elements of $A$. A *left
coset* of a subgroup $H$ is a set $gH$, and a *right coset* is a set $Hg$.

:::{prf:proposition} Sets with no doubling
:label: prop-no-doubling

Let $A$ be a nonempty finite subset of a group $G$. Then $|AA|=|A|$ if and only if there is a finite subgroup $H$ of $G$ such that
$A=aH=Ha$ for every $a\in A$. In this case $H=\{g\in G:gA=A\}$.
:::

:::{prf:proof}
If $A=aH=Ha$ for an element $a$ and a subgroup $H$, then $AA=aHHa=aHa=a(aH)$, and this set has $|H|=|A|$ elements. Conversely let
$|AA|=|A|$, and let $H=\{g\in G:gA=A\}$, which is a subgroup. For every $a\in A$ the sets $aA$ and $Aa$ are contained in $AA$ and have $|A|$
elements, so $aA=AA=Aa$. Let $a\in A$. If $x\in A$, then $xA=AA=aA$, so $a^{-1}xA=A$ and $a^{-1}x\in H$. Hence $A\subseteq aH$. If
$h\in H$, then $ha\in A$, and so $(ah)a=a(ha)\in aA=Aa$. Hence $ah\in A$, and $aH\subseteq A$. So $A=aH$, and $|H|=|A|$. Since
$Ha\subseteq A$ by the definition of $H$ and $|Ha|=|A|$, we also have $A=Ha$. If $A=aH'$ for a subgroup $H'$, then $H'=a^{-1}A=H$.
:::

:::{prf:lemma} Representations as quotients
:label: lem-very-small-doubling

Let $A$ and $B$ be nonempty finite subsets of a group.

1. Every $x\in B^{-1}B$ has at least $2|A|-|BA|$ representations $x=ab^{-1}$ with $a,b\in A$.
1. If $|AA|<2|A|$, then $AA^{-1}=A^{-1}A$.
:::

:::{prf:proof}
(1) Let $x=u^{-1}v$ with $u,v\in B$. By {prf:ref}`prop-representation-function` (2) the number of the representations is
$r_{A,A^{-1}}(u^{-1}v)=|uA\cap vA|$. Since $uA\cup vA\subseteq BA$, we have $|uA\cap vA|=2|A|-|uA\cup vA|\geq2|A|-|BA|$.

(2) By (1) for $B=A$, every element of $A^{-1}A$ has a representation as an element of $AA^{-1}$. So $A^{-1}A\subseteq AA^{-1}$. The set
$A^{-1}A^{-1}$ consists of the inverses of the elements of $AA$, so $A^{-1}$ satisfies the assumption too, and we obtain
$AA^{-1}\subseteq A^{-1}A$.
:::

:::{prf:theorem} Doubling less than three halves
:label: thm-doubling-three-halves

Let $A$ be a finite subset of a group with $|AA|<\frac32|A|$. Then $H=A^{-1}A=AA^{-1}$ is a finite subgroup, and for every $a\in A$ we have

$$
A\subseteq aH=Ha\qquad\text{and}\qquad AA=aHa.
$$

In particular, $|H|=|AA|<\frac32|A|$.
:::

:::{prf:proof}
The set $A$ is not empty, because $|AA|<\frac32|A|$. By {prf:ref}`lem-very-small-doubling` (2) we have $A^{-1}A=AA^{-1}$. Let $H$ be
this set. It
contains $1$ and is closed under inverses. By {prf:ref}`lem-very-small-doubling` (1) for $B=A$, every $z\in H$ has more than $\frac12|A|$
representations $z=ab^{-1}$ with $a,b\in A$, so $|A\cap zA|>\frac12|A|$ by {prf:ref}`prop-representation-function` (2).

Let $g,h\in H$. Then $A\cap g^{-1}A$ and $A\cap hA$ are subsets of $A$ with more than $\frac12|A|$ elements, so they have a common element
$g^{-1}a=hb$ with $a,b\in A$. Hence $gh=ab^{-1}\in H$, and $H$ is a subgroup. There are $|A|^2$ pairs $(a,b)\in A\times A$, and every
$z\in H$ is
equal to $ab^{-1}$ for more than $\frac12|A|$ of them. So $\frac12|A|\,|H|<|A|^2$, and $|H|<2|A|$.

Let $a\in A$. Since $a^{-1}A\subseteq H$ and $Aa^{-1}\subseteq H$, we have $A\subseteq aH$ and $A\subseteq Ha$. So the set $a^{-1}A$
is contained in the
subgroup $H\cap a^{-1}Ha$ of $H$. This subgroup has at least $|A|>\frac12|H|$ elements, so it is equal to $H$. Hence $H=a^{-1}Ha$, and
$aH=Ha$. It follows that $AA\subseteq aHHa=aHa$. Conversely let $z\in aHa$. Since $A^{-1}\subseteq a^{-1}H$, we have
$zA^{-1}\subseteq aHaa^{-1}H=aH$. So $A$ and $zA^{-1}$ are two subsets of $aH$ with $|A|>\frac12|aH|$ elements, and they have a common element
$x=zy^{-1}$ with $x,y\in A$. Hence $z=xy\in AA$. This shows that $AA=aHa$, and $|AA|=|H|$.
:::

:::{prf:theorem} Quotient sets and the golden ratio
:label: thm-doubling-golden-ratio

Let $\varphi=(1+\sqrt5)/2$ and $\psi=(1-\sqrt5)/2$, and let $K$ be a real number with $1<K<\varphi$. Let $A$ be a finite subset of a
group $G$ with
$|A^{-1}A|\leq K|A|$ and $|AA^{-1}|\leq K|A|$. Then there are a finite subgroup $H$ of $G$ and a finite set $Z\subseteq G$ such that

$$
AA^{-1}=HZ\qquad\text{and}\qquad|Z|\leq\frac{K(2-K)}{(\varphi-K)(K-\psi)}.
$$
:::

:::{prf:proof}
If $A$ is empty, we take $H=\{1\}$ and $Z=\emptyset$. Let $A$ be nonempty, let $S=AA^{-1}$, and let $H=\{g\in G:gS=S\}$. Then $H$ is a
subgroup and $HS=S$, so $S$ is a union of right cosets of $H$. Since $S$ is finite and not empty, $H$ is finite. We choose one
element in each of
the right cosets that are contained in $S$. For the set $Z$ of these elements we have $HZ=S$ and $|Z|=|S|/|H|$.

For $z\in G$ let $r(z)$ be the number of the pairs $(a,b)\in A\times A$ with $ab^{-1}=z$. By
{prf:ref}`prop-representation-function` (2)
we have $r(z)=|A\cap zA|$, and so $r(z^{-1})=|A\cap z^{-1}A|=|zA\cap A|=r(z)$. {prf:ref}`lem-very-small-doubling` (1) for the set
$B=A^{-1}$ says that $r(w)\geq2|A|-|A^{-1}A|\geq(2-K)|A|$ for every $w\in AA^{-1}=S$.

We show that every $z\in S$ with $r(z)>(K-1)|A|$ belongs to $H$. Let $w\in S$. The sets $A\cap z^{-1}A$ and $A\cap wA$ are subsets of
$A$, and the
sum of their numbers of elements is $r(z)+r(w)>|A|$. So they have a common element $z^{-1}a=wb$ with $a,b\in A$, and
$zw=ab^{-1}\in S$. Hence $zS\subseteq S$. Since these sets have the same number of elements, $zS=S$ and $z\in H$.

Let $\ell$ be the number of the elements $z\in S$ with $r(z)>(K-1)|A|$. Then $\ell\leq|H|$. Since $r(z)\leq|A|$ for all $z$, we have

$$
|A|^2=\sum_{z\in S}r(z)\leq\ell\,|A|+(|S|-\ell)(K-1)|A|,
$$

and therefore $|A|\leq(2-K)\ell+(K-1)|S|$. With $|S|\leq K|A|$ we obtain $|S|\leq K(2-K)\ell+K(K-1)|S|$, that is,
$(1+K-K^2)|S|\leq K(2-K)\ell\leq K(2-K)|H|$. Since $\varphi+\psi=1$ and $\varphi\psi=-1$, we have $1+K-K^2=(\varphi-K)(K-\psi)$, and
this number is positive.
This is the bound for $|Z|=|S|/|H|$.
:::

:::{prf:lemma} Hamidoune's connectivity
:label: lem-hamidoune-connectivity

Let $S$ be a nonempty finite subset of a group $G$, let $K$ be a real number, and let $c(X)=|XS|-K|X|$ for every finite subset $X$ of $G$.

1. We have $c(X\cup Y)+c(X\cap Y)\leq c(X)+c(Y)$ for all finite subsets $X$ and $Y$ of $G$.
1. If $K<1$, then there is a finite subgroup $H$ of $G$ such that $c(H)\leq c(X)$ for every nonempty finite subset $X$ of $G$.
:::

:::{prf:proof}
(1) We have $(X\cup Y)S=XS\cup YS$ and $(X\cap Y)S\subseteq XS\cap YS$. So

$$
|(X\cup Y)S|+|(X\cap Y)S|\leq|XS\cup YS|+|XS\cap YS|=|XS|+|YS|.
$$

We subtract $K$ times the equation $|X\cup Y|+|X\cap Y|=|X|+|Y|$.

(2) By {prf:ref}`prop-sumset-size` we have $|XS|\geq|X|$, and so $c(X)\geq(1-K)|X|$. Hence for every real number $m$ the sets $X$ with
$c(X)\leq m$ have a bounded number of elements. Since $|XS|\leq|X|\,|S|$, the function $c$ takes only finitely many values that are
at most $m$. So
among the nonempty finite sets there are sets $X$ for which $c(X)$ is as small as possible. Let $\kappa$ be this smallest value, and
let $n$ be the
smallest number of elements of a nonempty finite set $X$ with $c(X)=\kappa$. In this proof an atom is a set $X$ with $c(X)=\kappa$
and $|X|=n$.

Let $X$ and $Y$ be atoms with $X\cap Y\neq\emptyset$. By (1) we have $c(X\cup Y)+c(X\cap Y)\leq2\kappa$. Both terms are at least $\kappa$, so
$c(X\cap Y)=\kappa$. Hence $|X\cap Y|\geq n$, and $X=X\cap Y=Y$. If $X$ is an atom and $g\in G$, then $gX$ is an atom, because
$c(gX)=c(X)$. So there
is an atom $H$ with $1\in H$. Let $x\in H$. Then $x^{-1}H$ is an atom that contains $1$, and so $x^{-1}H=H$. In particular
$x^{-1}\in H$, and $xH=H$. So $H$ is a subgroup.
:::

:::{prf:theorem} Doubling less than two
:label: thm-doubling-less-than-two

Let $A$ and $S$ be nonempty finite subsets of a group with $|S|\leq|A|$ and $|AS|\leq(2-\varepsilon)|S|$ for a real number $\varepsilon$ with
$0<\varepsilon\leq1$. Then there is a finite subgroup $H$ with $|H|\leq(2/\varepsilon-1)|S|$ such that $S$ is covered by at most
$2/\varepsilon-1$ right
cosets of $H$. In particular, this holds for $S=A$ if $|AA|\leq(2-\varepsilon)|A|$.
:::

:::{prf:proof}
Let $K=1-\varepsilon/2$, let $c$ be the function of {prf:ref}`lem-hamidoune-connectivity`, and let $H$ be the finite subgroup of
part (2). Since $K>0$ and
$|A|\geq|S|$, we have

$$
c(H)\leq c(A)=|AS|-K|A|\leq(2-\varepsilon)|S|-\left(1-\frac{\varepsilon}2\right)|S|=\left(1-\frac{\varepsilon}2\right)|S|.
$$

By {prf:ref}`prop-sumset-size` we have $c(H)=|HS|-K|H|\geq(1-K)|H|=\frac{\varepsilon}2|H|$. The two inequalities together give
$|H|\leq(2/\varepsilon-1)|S|$. Moreover, $S\subseteq HS$, and so

$$
|HS|=K|H|+c(H)\leq\left(1-\frac{\varepsilon}2\right)|H|+\left(1-\frac{\varepsilon}2\right)|HS|.
$$

Hence $|HS|\leq(2/\varepsilon-1)|H|$. The set $HS$ is a union of right cosets of $H$, and their number is $|HS|/|H|\leq2/\varepsilon-1$.
:::

:::{prf:example} The bounds cannot be improved
:label: ex-very-small-doubling

We consider subsets of the additive group $\mathbb{Z}$, whose only finite subgroup is $\{0\}$.

1. The set $A=\{0,1\}$ satisfies $|A+A|=\frac32|A|$, and $A-A=\{-1,0,1\}$ is not a subgroup. So the number $\frac32$ in
   {prf:ref}`thm-doubling-three-halves` cannot be replaced by a larger one.
1. For $n\geq1$ the set $A=\{1,\dots,n\}$ satisfies $|A+A|=2n-1=(2-\frac1n)|A|$, and it is not covered by fewer than $n$ cosets of
   a finite subgroup.
   So the number of cosets in {prf:ref}`thm-doubling-less-than-two` cannot be bounded independently of $\varepsilon$.
:::

:::{prf:proof}
(1) We have $A+A=\{0,1,2\}$, and $1+1\notin A-A$.

(2) We have $A+A=\{2,\dots,2n\}$. The cosets of $\{0\}$ have one element.
:::

% history

{prf:ref}`thm-doubling-three-halves` is due to Freiman (Remark 1.8 of {cite}`Breuillard2016`). In a paper of 2012, which gives a detailed
proof, Freiman writes that the structure of the sets with doubling less than $1.6$ was found in 1973, in a Russian publication with very
short proofs (p. 2997 of {cite}`Freiman2012`). According to Tao, the result of 1973 is for doubling less than $(1+\sqrt5)/2$
(Section 1 of {cite}`Tao2013`). We have not seen the paper of 1973.
{prf:ref}`thm-doubling-golden-ratio` is about the two quotient sets $A^{-1}A$ and $AA^{-1}$. Hamidoune writes that Tao gave a
short argument for a
theorem of this kind on the web, and that Tao doubted that the golden ratio is the best possible bound
(Section 1 of {cite}`Hamidoune2013`). Mathlib refers to
the same argument, and the statement of this page is the one of Mathlib. Hamidoune replaced the golden ratio by $5/3$: if
$|A^{-1}A|<\frac53|A|$, then $A^{-1}A$ is a subgroup or a union of at most six cosets of a subgroup
(Theorem 5.1 of {cite}`Hamidoune2013`).

For abelian groups, Kneser's theorem gives a stronger form of {prf:ref}`thm-doubling-less-than-two`, in which $A+A$ itself is
covered by at most
$2/\varepsilon-1$ cosets of a finite subgroup. Kneser's theorem fails in groups that are not abelian (Section 1 of {cite}`Tao2013`). The paper
of 1953 to which Tao refers for it is about the lower asymptotic density of the sum of sets of integers. Kneser remarks there that the
main theorem can be applied to unions of residue classes modulo an integer, which gives results on the addition of residue classes
(pp. 461 and 463 of {cite}`Kneser1953`). Tao proved
{prf:ref}`thm-doubling-less-than-two` with the methods of Hamidoune, who had studied the function $c$ for $K=1$. In his version we
have $|H|\leq|S|$,
unless $S$ is contained in one right coset of $H$ (Sections 1 and 2 of {cite}`Tao2013`). According to Breuillard, it is due to Hamidoune
that sets with
doubling at most $K<2$ are contained in a bounded number of cosets of a finite subgroup (Remark 1.10 of {cite}`Breuillard2016`). For
larger doubling, other sets
appear. A theorem of Breuillard, Green, and Tao describes them in terms of nilpotent groups (Theorem 1.11 of {cite}`Breuillard2016`).

% formalisation-note

The results of this page are formalised in Mathlib by Yaël Dillies, Patrick Luo, and Bhavik Mehta, in the file `VerySmallDoubling.lean`
of the folder `Mathlib/Combinatorics/Additive`. {prf:ref}`lem-hamidoune-connectivity` and the first part of
{prf:ref}`lem-very-small-doubling` are auxiliary statements in this file.
