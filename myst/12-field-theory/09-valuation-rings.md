(sec-valuation-rings)=
# Valuations and valuation rings

A valuation of a field is a map to an ordered abelian group, with the value $\infty$ at $0$, which
takes products to sums and for which the value of a sum is at least the smaller of the two values.
Valuations generalise the divisibility by the powers of a prime number $p$: the exponent of $p$ in
the factorisation of a rational number is a valuation of $\mathbb{Q}$. The elements with a value
$\geq0$ form a valuation ring, that is, a subring that contains $x$ or $x^{-1}$ for every nonzero
$x$ in the field. In the example they are the rational numbers that have a denominator not
divisible by $p$. The ring determines the valuation up to an isomorphism of ordered groups, so
valuations and valuation rings are two descriptions of the same thing.

This page contains

* the definitions, the first rules, and the extension of a valuation from a domain to its field of fractions ({prf:ref}`def-valuation`, {prf:ref}`def-valuation-ring`,
  {prf:ref}`prop-elementary-valuation-rules`, and {prf:ref}`lem-valuations-and-fractions`);
* the ring of a valuation and four characterisations of valuation rings ({prf:ref}`prop-ring-of-a-valuation` and
  {prf:ref}`thm-valuation-ring-characterisations`);
* the valuation of a valuation ring, and the equivalence of valuations ({prf:ref}`thm-valuation-of-a-valuation-ring`,
  {prf:ref}`def-equivalent-valuations`, and {prf:ref}`thm-equivalent-valuations`);
* the rings that contain a valuation ring, the prime ideals, and the convex subgroups of the value group ({prf:ref}`thm-overrings-of-a-valuation-ring`
  and {prf:ref}`thm-convex-subgroups-and-prime-ideals`), and the composition of valuations ({prf:ref}`thm-composition-of-valuations`);
* valuations with real values and discrete valuations ({prf:ref}`prop-rank-one-valuations` and {prf:ref}`thm-noetherian-valuation-rings`);
* the valuation rings between a Dedekind domain and its field of fractions, all valuations of $\mathbb{Q}$, and all valuations of a field of rational functions $k(X)$ that are trivial on $k$
  ({prf:ref}`prop-valuation-rings-over-dedekind-domain` and {prf:ref}`cor-valuations-of-rational-numbers-and-functions`);
* a valuation with a given value group, and a valuation ring with exactly three prime ideals ({prf:ref}`ex-monomial-valuations`).

**Conventions.** All rings on this page are commutative with an identity element. An integral domain is not the zero ring, and its elements are identified with their images in its field of
fractions. For a ring $A$ we write $A^\times$ for the group of its invertible elements, and $K^\times=K\setminus\{0\}$ for a field $K$. An *ordered abelian group* is an abelian group, written additively, with a bi-order
({prf:ref}`def-bi-order`); the trivial group is one of them. An isomorphism of ordered groups is an isomorphism of groups that preserves the order. For an ordered abelian group $\Gamma$ we add an element $\infty$ to $\Gamma$ and put $\gamma<\infty$ and
$\gamma+\infty=\infty+\gamma=\infty+\infty=\infty$ for all $\gamma\in\Gamma$.

Valuations are written additively here. In the multiplicative notation, which is also common, the group is written multiplicatively and its order is reversed, and $0$ takes the place of $\infty$. Then a
valuation satisfies $|xy|=|x||y|$ and $|x+y|\leq\max\{|x|,|y|\}$, and $|x|\leq1$ takes the place of $v(x)\geq0$.

:::{prf:definition} Valuations
:label: def-valuation

Let $K$ be a field, and let $\Gamma$ be an ordered abelian group. A *valuation* of $K$ with values in $\Gamma$ is a map $v\colon K\to\Gamma\cup\{\infty\}$ such that

1. $v(x)=\infty$ if and only if $x=0$;
1. $v(xy)=v(x)+v(y)$ for all $x,y\in K$;
1. $v(x+y)\geq\min\{v(x),v(y)\}$ for all $x,y\in K$.

The subgroup $\Gamma_v=v(K^\times)$ of $\Gamma$ is the *value group* of $v$. The valuation is *trivial* if $\Gamma_v=0$, and *discrete* if $\Gamma_v$ is isomorphic to $\mathbb{Z}$ as an ordered group. If $v$ is
discrete, an element of $K$ whose value is the least positive element of $\Gamma_v$ is a *uniformiser* of $v$, and $v$ is *normalised* if $\Gamma_v=\mathbb{Z}$. We write

$$
\mathcal{O}_v=\{x\in K:v(x)\geq0\}\qquad\text{and}\qquad\mathcal{M}_v=\{x\in K:v(x)>0\}.
$$
:::

:::{prf:definition} Valuation rings
:label: def-valuation-ring

Let $K$ be a field. A *valuation ring* of $K$ is a subring $A$ of $K$ such that $x\in A$ or $x^{-1}\in A$ for every $x\in K^\times$. An integral domain is a *valuation ring* if it is a valuation ring of its field of
fractions.
:::

If $A$ is a valuation ring of $K$, then $K$ is the field of fractions of $A$, since every $x\in K^\times$ is $x/1$ or $1/x^{-1}$. The field $K$ is a valuation ring of $K$.

:::{prf:proposition} First rules
:label: prop-elementary-valuation-rules

Let $v$ be a valuation of a field $K$, and let $x,x_1,\dots,x_n\in K$ with $n\geq1$.

1. If $x^m=1$ for some $m\geq1$, then $v(x)=0$. In particular $v(1)=v(-1)=0$ and $v(-x)=v(x)$ for all $x\in K$. If $x\neq0$, then $v(x^{-1})=-v(x)$.
1. We have $v(x_1+\cdots+x_n)\geq\min\{v(x_1),\dots,v(x_n)\}$. Equality holds if the minimum is attained for exactly one index $i$.
1. If $n\geq2$, $x_1+\cdots+x_n=0$, and not all $x_i$ are $0$, then the minimum of $v(x_1),\dots,v(x_n)$ is attained for at least two indices $i$.

:::

:::{prf:proof}
(1) By (2) of {prf:ref}`def-valuation` the map $v\colon K^\times\to\Gamma$ is a homomorphism of groups. If $x^m=1$, then $mv(x)=0$, and $v(x)=0$, because $\gamma>0$ implies $m\gamma>0$ and $\gamma<0$ implies $m\gamma<0$. The other statements follow.

(2) The inequality follows from (3) of {prf:ref}`def-valuation` by induction. Let the minimum be attained only for $i=1$, and let $y=x_2+\cdots+x_n$, so that $v(y)>v(x_1)$; this includes the case $n=1$, with $y=0$. If $v(x_1+y)>v(x_1)$, then $v(x_1)=v((x_1+y)-y)\geq\min\{v(x_1+y),v(y)\}>v(x_1)$, a
contradiction.

(3) If the minimum were attained for only one index, it would be equal to $v(0)=\infty$, by (2). Then all $x_i$ would be $0$.
:::

:::{prf:lemma} Extension to the field of fractions
:label: lem-valuations-and-fractions

Let $A$ be an integral domain with field of fractions $K$, let $\Gamma$ be an ordered abelian group, and let $v\colon A\to\Gamma\cup\{\infty\}$ be a map that satisfies conditions (1)–(3) of {prf:ref}`def-valuation` for all $x,y\in A$. Then there
is exactly one valuation of $K$ with values in $\Gamma$ that extends $v$. It takes $a/b$ to $v(a)-v(b)$ for $a,b\in A$ with $b\neq0$, where $\infty-\gamma=\infty$ for $\gamma\in\Gamma$.
:::

:::{prf:proof}
By {prf:ref}`prop-elementary-valuation-rules`(1) an extension has to be given by this formula. If $a/b=c/d$, then $ad=bc$ and $v(a)+v(d)=v(b)+v(c)$, so $v(a)-v(b)=v(c)-v(d)$. So the formula defines a map
$w\colon K\to\Gamma\cup\{\infty\}$. It extends $v$, since $v(1)=v(1)+v(1)$ gives $v(1)=0$, and it satisfies (1) and (2). Two elements of $K$ have a common denominator, and
$w(a/b+c/b)=v(a+c)-v(b)\geq\min\{v(a),v(c)\}-v(b)=\min\{w(a/b),w(c/b)\}$.
:::

:::{prf:proposition} The ring of a valuation
:label: prop-ring-of-a-valuation

Let $v$ be a valuation of a field $K$.

1. $\mathcal{O}_v$ is a valuation ring of $K$, and $\mathcal{O}_v^\times=\{x\in K:v(x)=0\}$.
1. $\mathcal{O}_v$ is a local ring with maximal ideal $\mathcal{M}_v$. The field $\mathcal{O}_v/\mathcal{M}_v$ is called the *residue field* of $v$.
1. For $x,y\in K$ we have $x\in y\mathcal{O}_v$ if and only if $v(x)\geq v(y)$.
1. $v$ is trivial if and only if $\mathcal{O}_v=K$.

:::

:::{prf:proof}
(1) By {prf:ref}`def-valuation` and {prf:ref}`prop-elementary-valuation-rules`(1) the set $\mathcal{O}_v$ contains $1$ and $-1$ and is closed under sums and products. So it is a subring. If $x\in K^\times$, then $v(x^{-1})=-v(x)$. So $v(x)\geq0$
or $v(x^{-1})\geq0$, and both hold if and only if $v(x)=0$.

(2) By (1) the elements of $\mathcal{O}_v$ that are not invertible form the set $\mathcal{M}_v$, which is an ideal of $\mathcal{O}_v$. So $\mathcal{O}_v$ is local with maximal ideal $\mathcal{M}_v$, by {prf:ref}`prop-local-ring-criterion`.

(3) For $y=0$ both conditions say that $x=0$. For $y\neq0$ we have $x\in y\mathcal{O}_v$ if and only if $v(x/y)\geq0$, and $v(x/y)=v(x)-v(y)$.

(4) If $\mathcal{O}_v=K$, then $K^\times=\mathcal{O}_v^\times$, and $\Gamma_v=0$ by (1). The converse is clear.
:::

For the valuation of a non-Archimedean absolute value the first two parts are also in {prf:ref}`prop-valuation-ring`.

:::{prf:theorem} Characterisations of valuation rings
:label: thm-valuation-ring-characterisations

Let $A$ be an integral domain. The following are equivalent:

1. $A$ is a valuation ring;
1. for all $a,b\in A$, $a$ divides $b$ or $b$ divides $a$;
1. the ideals of $A$ are totally ordered by inclusion;
1. $A$ is a local ring, and every finitely generated ideal of $A$ is generated by one element.

:::

:::{prf:proof}
(1)$\Rightarrow$(2): If $a=0$ or $b=0$, then one of the elements divides the other. Otherwise $b/a\in A$ or $a/b\in A$.

(2)$\Rightarrow$(3): Let $I$ and $J$ be ideals with $I\not\subseteq J$, and let $a\in I\setminus J$. No element $b\in J$ divides $a$, so $a$ divides every $b\in J$. Hence $J\subseteq I$.

(3)$\Rightarrow$(4): The ring $A$ has a maximal ideal, by {prf:ref}`cor-maximal-ideals-exist`, and it has only one, because of two different maximal ideals neither contains the other. Let $I$ be generated by $a_1,\dots,a_n$; we may assume
that $n\geq1$. One of the ideals $(a_1),\dots,(a_n)$ contains the others, and it is $I$.

(4)$\Rightarrow$(1): A nonzero element of the field of fractions has the form $a/b$ with nonzero $a,b\in A$. Let $d$ generate the ideal $(a,b)$. Then $d\neq0$, and there are $a',b',r,s\in A$ with $a=a'd$, $b=b'd$, and $d=ra+sb$. So
$1=ra'+sb'$. Since $A$ is local, $ra'$ or $sb'$ is invertible, by {prf:ref}`prop-local-ring-criterion`, and so $a'$ or $b'$ is. So $b/a=b'/a'$ or $a/b=a'/b'$ is in $A$.
:::

:::{prf:theorem} The valuation of a valuation ring
:label: thm-valuation-of-a-valuation-ring

Let $A$ be a valuation ring of a field $K$. The group $\Gamma_A=K^\times/A^\times$, written additively, is an ordered abelian group with

$$
xA^\times\leq yA^\times\quad\text{if and only if}\quad y/x\in A,
$$

and the map $v_A\colon K\to\Gamma_A\cup\{\infty\}$ with $v_A(x)=xA^\times$ for $x\neq0$ and $v_A(0)=\infty$ is a valuation of $K$ with value group $\Gamma_A$ and ring $\mathcal{O}_{v_A}=A$. In particular every valuation ring of $K$ is a local ring.
:::

:::{prf:proof}
The relation does not depend on the choice of $x$ and $y$ in their classes, since $A$ is closed under multiplication by elements of $A^\times$. It is reflexive, and it is transitive because $A$ is closed under products. If $y/x$ and $x/y$ are in $A$, then
$y/x\in A^\times$, and the classes are equal. Any two classes are comparable, because $A$ is a valuation ring, and the relation is preserved by multiplication of $x$ and $y$ by the same element of $K^\times$. So $\Gamma_A$ is an ordered abelian group.

Conditions (1) and (2) of {prf:ref}`def-valuation` are clear for $v_A$. For (3) we may assume that $x$, $y$, and $x+y$ are not $0$ and that $v_A(x)\leq v_A(y)$. Then $(x+y)/x=1+y/x\in A$, so
$v_A(x+y)\geq v_A(x)$. Since $0=1A^\times$ in $\Gamma_A$, we have $v_A(x)\geq0$ if and only if $x\in A$. The last statement follows from {prf:ref}`prop-ring-of-a-valuation`(2).
:::

:::{prf:definition} Equivalent valuations
:label: def-equivalent-valuations

Two valuations $v$ and $w$ of a field $K$ are *equivalent* if $\mathcal{O}_v=\mathcal{O}_w$.
:::

:::{prf:theorem} Equivalence of valuations
:label: thm-equivalent-valuations

Let $v$ and $w$ be valuations of a field $K$. The following are equivalent:

1. $v$ and $w$ are equivalent;
1. for all $x,y\in K$ we have $v(x)\geq v(y)$ if and only if $w(x)\geq w(y)$;
1. there is an isomorphism of ordered groups $\varphi\colon\Gamma_v\to\Gamma_w$ with $w(x)=\varphi(v(x))$ for all $x\in K^\times$;
1. $\mathcal{M}_v=\mathcal{M}_w$.

If they hold, $\varphi$ is unique. Every valuation ring of $K$ is the ring of a valuation of $K$, and this valuation is unique up to equivalence.
:::

:::{prf:proof}
(1)$\Rightarrow$(2): By {prf:ref}`prop-ring-of-a-valuation`(3) both conditions in (2) say that $x$ is in $y\mathcal{O}_v=y\mathcal{O}_w$.

(2)$\Rightarrow$(3): By (2) we have $v(x)=v(y)$ if and only if $w(x)=w(y)$. So $v(x)\mapsto w(x)$ defines a bijection $\varphi\colon\Gamma_v\to\Gamma_w$. It is a homomorphism, because $v$ and $w$ are homomorphisms on $K^\times$, and it preserves the order by (2). Since $v$
maps $K^\times$ onto $\Gamma_v$, there is no other $\varphi$.

(3)$\Rightarrow$(4) is clear, since $\varphi(\gamma)>0$ if and only if $\gamma>0$.

(4)$\Rightarrow$(1): An element $x\in K$ is not in $\mathcal{O}_v$ if and only if $x\neq0$ and $x^{-1}\in\mathcal{M}_v$, by {prf:ref}`prop-elementary-valuation-rules`(1).

The last statement is {prf:ref}`thm-valuation-of-a-valuation-ring` and {prf:ref}`def-equivalent-valuations`.
:::

:::{prf:theorem} The rings that contain a valuation ring
:label: thm-overrings-of-a-valuation-ring

Let $A$ be a valuation ring of a field $K$, with maximal ideal $M$.

1. $A$ is integrally closed.
1. Every ring $B$ with $A\subseteq B\subseteq K$ is a valuation ring of $K$. Its maximal ideal $M_B$ is contained in $M$ and is a prime ideal of $A$, and $B=A_{M_B}$.
1. $P\mapsto A_P$ is a bijection from the set of the prime ideals of $A$ to the set of the rings $B$ with $A\subseteq B\subseteq K$. It reverses inclusions, its inverse is $B\mapsto M_B$, and both sets are totally ordered by inclusion.

:::

:::{prf:proof}
(1) Let $x\in K$ and $x^n+a_1x^{n-1}+\cdots+a_n=0$ with $n\geq1$ and $a_i\in A$. If $x\notin A$, then $x^{-1}\in A$, and
$x=-(a_1+a_2x^{-1}+\cdots+a_nx^{-(n-1)})\in A$, a contradiction.

(2) It is clear that $B$ is a valuation ring of $K$. Let $x\in M_B$ be nonzero. Then $x^{-1}\notin B$, so $x^{-1}\notin A$. So $x$ is an element of $A$ that is not invertible in $A$, and $x\in M$. Hence $M_B\subseteq M$, and $M_B=M_B\cap A$ is a prime ideal of $A$, by
{prf:ref}`prop-prime-ideal-quotients`. The elements of $A\setminus M_B$ are invertible in $B$, so $A_{M_B}\subseteq B$. Conversely let $x\in B$. If $x\in A$, then $x\in A_{M_B}$. If $x\notin A$, then
$x^{-1}\in A$, and $x^{-1}\notin M_B$, because $x^{-1}$ is invertible in $B$. So $x=1/x^{-1}\in A_{M_B}$.

(3) Let $P$ be a prime ideal of $A$, and let $B=A_P$. The maximal ideal of $B$ is $S^{-1}P$ with $S=A\setminus P$, by {prf:ref}`thm-localisation-at-a-prime`, and $S^{-1}P\cap A=P$ by {prf:ref}`thm-primes-of-a-localisation`. Since
$M_B\subseteq A$ by (2), we get $M_B=P$. Together with (2) this shows that the two maps are inverse to each other. If $P\subseteq Q$, then $A\setminus Q\subseteq A\setminus P$ and $A_Q\subseteq A_P$. If $B\subseteq C$, then (2), applied to $C$ and the valuation ring $B$, gives $M_C\subseteq M_B$. The prime
ideals of $A$ are totally ordered by {prf:ref}`thm-valuation-ring-characterisations`.
:::

:::{prf:theorem} Convex subgroups and prime ideals
:label: thm-convex-subgroups-and-prime-ideals

Let $v$ be a valuation of a field $K$ with ring $A$ and value group $\Gamma$. For a convex subgroup $\Delta$ of $\Gamma$ let

$$
P_\Delta=\{x\in K:v(x)>\delta\text{ for all }\delta\in\Delta\}.
$$

1. $\Delta\mapsto P_\Delta$ is a bijection from the set of the convex subgroups of $\Gamma$ to the set of the prime ideals of $A$. It reverses inclusions, and its inverse is $P\mapsto v(A_P^\times)$. In particular $P_\Gamma=0$ and
   $P_0=\mathcal{M}_v$.
1. Let $\Delta$ be a convex subgroup and $P=P_\Delta$. Then $A_P=\{x\in K:v(x)\geq\delta\text{ for some }\delta\in\Delta\}$, and

   $$
   v_\Delta\colon K\to\Gamma/\Delta\cup\{\infty\},\qquad v_\Delta(x)=v(x)+\Delta\text{ for }x\neq0,
   $$

   is a valuation of $K$ with ring $A_P$ and value group $\Gamma/\Delta$.
1. With the same notation, $\bar v(x+P)=v(x)$ for $x\in A_P\setminus P$ defines a valuation $\bar v$ of the field $A_P/P$ with ring $A/P$ and value group $\Delta$.

:::

:::{prf:proof}
Let $\Delta$ be a convex subgroup of $\Gamma$. By {prf:ref}`prop-convex-quotient` the group $\Gamma/\Delta$ is ordered, and $\gamma\leq\gamma'$ implies $\gamma+\Delta\leq\gamma'+\Delta$. So $v_\Delta$ is a valuation with value group
$\Gamma/\Delta$. Let $B$ be its ring and $x\in K^\times$. We have $v_\Delta(x)\geq0$ if and only if $v(x)\in\Delta$ or $v(x)>0$, and this holds if and only if $v(x)\geq\delta$ for some $\delta\in\Delta$: if $v(x)\geq\delta$, then
$v(x)+\Delta\geq\delta+\Delta=0$. Next, $v_\Delta(x)>0$ if and only if $v(x)>0$ and $v(x)\notin\Delta$, and this means that $x\in P_\Delta$: if $v(x)$ is positive and not in $\Delta$, then there is no $\delta\in\Delta$ with
$0<v(x)\leq\delta$, because $\Delta$ is convex. So $P_\Delta$ is the maximal ideal of $B$. Since $A\subseteq B$, {prf:ref}`thm-overrings-of-a-valuation-ring`(2) shows that $P_\Delta$ is a prime ideal of $A$ and that $B=A_{P_\Delta}$. This proves
(2). We also see that $B^\times=\{x\in K^\times:v(x)\in\Delta\}$, so that $\Delta=v(B^\times)$.

(1) By what we have proved, $\Delta=v(A_{P_\Delta}^\times)$. Now let $P$ be a prime ideal of $A$, $B=A_P$, and $\Delta=v(B^\times)$. This is a subgroup of $\Gamma$. It is convex: let $v(x)<v(y)<v(z)$ with $x,z\in B^\times$ and $y\in K^\times$. Then $y/x$ and $z/y$ are in $A\subseteq B$, so $y=x(y/x)$ and
$y^{-1}=z^{-1}(z/y)$ are in $B$, and $v(y)\in\Delta$. We show that $B$ is the ring $\{x\in K:v(x)\geq\delta\text{ for some }\delta\in\Delta\}$ of $v_\Delta$. If $v(x)\geq v(u)$ with $u\in B^\times$, then $x\in uA\subseteq B$. Conversely let $x\in B$. If $x\in A$, then $v(x)\geq0$. If $x\notin A$, then
$x^{-1}\in A\subseteq B$, so $x\in B^\times$ and $v(x)\in\Delta$. So $A_P=B=A_{P_\Delta}$, and $P=P_\Delta$ by {prf:ref}`thm-overrings-of-a-valuation-ring`(3). It is clear that $\Delta\subseteq\Delta'$ implies $P_{\Delta'}\subseteq P_\Delta$, and if $P\subseteq Q$, then
$A_Q\subseteq A_P$ and $v(A_Q^\times)\subseteq v(A_P^\times)$.

(3) Let $x\in A_P\setminus P=A_P^\times$ and $y\in P$. Then $v(x)\in\Delta$ and $v(y)>v(x)$, so $v(x+y)=v(x)$ by {prf:ref}`prop-elementary-valuation-rules`(2). So $\bar v$ is well defined, and it inherits the properties of a valuation from $v$. Its value group is $v(A_P^\times)=\Delta$. Its
ring consists of the classes of the $x\in A_P$ with $x\in P$ or $v(x)\geq0$, so it is $A/P$, because $P\subseteq A$.
:::

:::{prf:theorem} Composition of valuations
:label: thm-composition-of-valuations

Let $B$ be a valuation ring of a field $K$, with maximal ideal $M_B$, and let $\pi\colon B\to k$ be the canonical map to its residue field $k=B/M_B$.

1. $A\mapsto\pi(A)$ is a bijection, which preserves inclusions, from the set of the valuation rings $A$ of $K$ with $A\subseteq B$ to the set of the valuation rings of $k$. Its inverse is $\bar A\mapsto\pi^{-1}(\bar A)$.
1. Let $\bar A$ be a valuation ring of $k$ and $A=\pi^{-1}(\bar A)$. Let $v$ be a valuation of $K$ with ring $A$. Its value group has a convex subgroup $\Delta$ such that $\Delta$ is isomorphic to the value group of every valuation of $k$ with ring $\bar A$ and
   $\Gamma_v/\Delta$ is isomorphic to the value group of every valuation of $K$ with ring $B$, as ordered groups. The residue fields of $A$ and $\bar A$ are isomorphic.

The valuation $v$ in (2), which is determined up to equivalence, is called the *composition* of the valuations with the rings $B$ and $\bar A$.
:::

:::{prf:proof}
(1) Let $A\subseteq B$ be a valuation ring of $K$. Then $M_B\subseteq A$ by {prf:ref}`thm-overrings-of-a-valuation-ring`(2), so $A=\pi^{-1}(\pi(A))$. A nonzero element of $k$ is $\pi(x)$ with $x\in B^\times$, and $x\in A$ or $x^{-1}\in A$. So
$\pi(A)$ is a valuation ring of $k$. Conversely let $\bar A$ be a valuation ring of $k$, and let $A=\pi^{-1}(\bar A)$. This is a subring of $B$ that contains $M_B$, and $\pi(A)=\bar A$. Let $x\in K^\times$. If $x\in M_B$, then $x\in A$. If $x\notin B$, then $x^{-1}\in M_B\subseteq A$. If
$x\in B^\times$, then $\pi(x)$ or $\pi(x)^{-1}=\pi(x^{-1})$ is in $\bar A$, so $x\in A$ or $x^{-1}\in A$.

(2) By {prf:ref}`thm-overrings-of-a-valuation-ring` and {prf:ref}`thm-convex-subgroups-and-prime-ideals` the ring $B$ is $A_P$ with $P=M_B=P_\Delta$ for a convex subgroup $\Delta$ of $\Gamma_v$. The valuation $v_\Delta$ has the ring $B$ and the value group
$\Gamma_v/\Delta$, and $\bar v$ has the ring $A/P=\bar A$ and the value group $\Delta$. By {prf:ref}`thm-equivalent-valuations` the value groups of all other valuations with these rings are isomorphic to them. If $M$ is the maximal ideal of $A$, then $M/P$ is the maximal ideal
of $\bar A=A/P$, and the residue field of $\bar A$ is $(A/P)/(M/P)$, which is isomorphic to $A/M$.
:::

:::{prf:proposition} Valuations of rank one
:label: prop-rank-one-valuations

Let $v$ be a valuation of a field $K$ that is not trivial, with ring $A$ and value group $\Gamma$. The following are equivalent:

1. $\Gamma$ is isomorphic, as an ordered group, to a subgroup of $\mathbb{R}$;
1. $0$ and $\Gamma$ are the only convex subgroups of $\Gamma$;
1. $0$ and $\mathcal{M}_v$ are the only prime ideals of $A$;
1. $A$ and $K$ are the only rings $B$ with $A\subseteq B\subseteq K$.

If they hold, one says that $v$ has *rank one*.
:::

:::{prf:proof}
{prf:ref}`thm-holder` and {prf:ref}`prop-archimedean-no-convex` show that (1) and (2) are equivalent. By {prf:ref}`thm-convex-subgroups-and-prime-ideals` the convex subgroups correspond to the prime ideals of $A$, with $\Gamma$ and $0$ corresponding to
$0$ and $\mathcal{M}_v$, and by {prf:ref}`thm-overrings-of-a-valuation-ring` the prime ideals correspond to the rings $B$, with $0$ and $\mathcal{M}_v$ corresponding to $K$ and $A$.
:::

:::{prf:theorem} Noetherian valuation rings
:label: thm-noetherian-valuation-rings

Let $v$ be a valuation of a field $K$ that is not trivial, with ring $A$. The following are equivalent:

1. $A$ is Noetherian;
1. $A$ is a principal ideal domain;
1. $A$ is a discrete valuation ring;
1. $v$ is discrete.

Let these conditions hold, and let $\pi$ be a uniformiser of $v$. Then every $x\in K^\times$ has a unique representation $x=u\pi^n$ with $u\in A^\times$ and $n\in\mathbb{Z}$, and $v(x)=nv(\pi)$. The nonzero ideals of $A$ are the
ideals $\pi^nA$ with $n\geq0$, and these are pairwise different.
:::

:::{prf:proof}
(1)$\Rightarrow$(2): Every ideal is finitely generated, and it is generated by one element, by {prf:ref}`thm-valuation-ring-characterisations`.

(2)$\Rightarrow$(3): The ring $A$ is local, and it is not a field, since $A\neq K$ and $K$ is its field of fractions.

(3)$\Rightarrow$(4): By {prf:ref}`thm-discrete-valuation-rings` there is $t\in A$ which is not invertible and such that every nonzero element of $A$ is $ut^n$ with $u\in A^\times$ and $n\geq0$. So every $x\in K^\times$ is $ut^n$ with $u\in A^\times$ and $n\in\mathbb{Z}$, and
$v(x)=nv(t)$. Since $v(t)>0$, the map $n\mapsto nv(t)$ is an isomorphism of ordered groups from $\mathbb{Z}$ to $\Gamma_v$.

(4)$\Rightarrow$(1): Let $v$ be discrete. By {prf:ref}`thm-equivalent-valuations` we may assume that $v$ is normalised, because an isomorphism of ordered groups takes least positive elements to least positive elements. Let $\pi$ be a uniformiser, so that $v(\pi)=1$. If $x\in K^\times$ and $n=v(x)$, then
$u=x\pi^{-n}$ has the value $0$, and $u\in A^\times$. If $x=u'\pi^m$ with $u'\in A^\times$, then $m=v(x)=n$ and $u'=u$. Let $I$ be a nonzero ideal of $A$, and let $n\geq0$ be the least value of its elements. Then $\pi^n\in I$, because $I$ contains an element $u\pi^n$ with
$u\in A^\times$, and $I\subseteq\{x\in K:v(x)\geq n\}=\pi^nA$ by {prf:ref}`prop-ring-of-a-valuation`(3). So $I=\pi^nA$. In particular every ideal is finitely generated, and the ideals $\pi^nA$ are pairwise different, since $n$ is the least value of the elements of $\pi^nA$.
:::

:::{prf:proposition} Valuation rings that contain a Dedekind domain
:label: prop-valuation-rings-over-dedekind-domain

Let $A$ be a Dedekind domain with field of fractions $K$. The valuation rings of $K$ that contain $A$ are $K$ and the localisations $A_P$ at the nonzero prime ideals $P$ of $A$. The rings $A_P$ are discrete valuation rings, and they are pairwise different.
:::

:::{prf:proof}
Let $P$ be a nonzero prime ideal of $A$. By {prf:ref}`thm-dedekind-localisation` the ring $A_P$ is a discrete valuation ring. Every nonzero element of $A_P$ is $ut^n$ with $u\in A_P^\times$, $n\geq0$, and a fixed $t\in A_P$, by {prf:ref}`thm-discrete-valuation-rings`. So of two elements of
$A_P$ one divides the other, and $A_P$ is a valuation ring of $K$. Its maximal ideal intersects $A$ in $P$, by {prf:ref}`thm-localisation-at-a-prime` and {prf:ref}`thm-primes-of-a-localisation`. So $A_P$ determines $P$.

Conversely let $B\neq K$ be a valuation ring of $K$ with $A\subseteq B$, and let $P=M_B\cap A$ for its maximal ideal $M_B$. This is a prime ideal, and the elements of $A\setminus P$ are invertible in $B$, so $A_P\subseteq B$. Since $A_0=K$, we have $P\neq0$. The only prime ideals of $A_P$ are $0$ and its
maximal ideal, by {prf:ref}`thm-discrete-valuation-rings`. So $A_P$ and $K$ are the only rings between $A_P$ and $K$, by {prf:ref}`thm-overrings-of-a-valuation-ring`(3), and $B=A_P$.
:::

:::{prf:corollary} Valuations of $\mathbb{Q}$ and of $k(X)$
:label: cor-valuations-of-rational-numbers-and-functions

1. For every prime number $p$ there is a unique valuation $v_p$ of $\mathbb{Q}$ with values in $\mathbb{Z}$ that takes every integer $n\geq1$ to the number $v_p(n)$ of {prf:ref}`def-p-adic-valuation`. It is normalised, its ring is the localisation $\mathbb{Z}_{(p)}$, and its residue field is isomorphic to $\mathbb{Z}/p$. It is called the
   *$p$-adic valuation*. Every valuation of $\mathbb{Q}$ that is not trivial is equivalent to $v_p$ for exactly one $p$.
1. Let $k$ be a field. For every monic irreducible polynomial $P\in k[X]$ there is a unique valuation $v_P$ of $k(X)$ with values in $\mathbb{Z}$ that is trivial on $k$ and takes $P$ to $1$ and all other monic irreducible polynomials to $0$. It is normalised, its ring is $k[X]_{(P)}$, and its residue field is isomorphic to
   $k[X]/(P)$. The map $v_\infty$ with $v_\infty(f/g)=\deg g-\deg f$ for nonzero $f,g\in k[X]$ and $v_\infty(0)=\infty$ is a normalised valuation of $k(X)$ that is trivial on $k$, and its residue field is isomorphic to $k$. Every valuation of $k(X)$ that is trivial on $k$ and not trivial is equivalent to $v_\infty$ or to $v_P$ for some $P$, and
   these valuations are pairwise not equivalent.

:::

:::{prf:proof}
Let $R$ be $\mathbb{Z}$ or $k[X]$. This is a principal ideal domain that is not a field. Its nonzero prime ideals are the ideals $(q)$ for the prime numbers $q$, or for the monic irreducible polynomials $q$, and different $q$ give different ideals. By {prf:ref}`prop-dedekind-principal` the ring $R$ is a Dedekind domain. Let $F$ be its field of fractions. By
{prf:ref}`prop-valuation-rings-over-dedekind-domain` the valuation rings of $F$ that contain $R$ are $F$ and the different discrete valuation rings $R_{(q)}$.

Let $q$ be one of these elements, and let $v_q$ be the normalised valuation of $F$ with the ring $R_{(q)}$, which exists by {prf:ref}`thm-valuation-of-a-valuation-ring`, {prf:ref}`thm-noetherian-valuation-rings`, and {prf:ref}`thm-equivalent-valuations`. The maximal ideal of $R_{(q)}$ is generated by $q$, so
$v_q(q)=1$. The other elements $q'$ of the same kind and the elements of $R^\times$ are not in $(q)$, so they are invertible in $R_{(q)}$ and have the value $0$. Since every nonzero element of $R$ is a product of an element of $R^\times$ and of such elements, this determines $v_q$, and for $R=\mathbb{Z}$ and $n\geq1$ the number $v_q(n)$ is the exponent
of $q$ in the factorisation of $n$. By {prf:ref}`thm-localisation-at-a-prime` the residue field of $R_{(q)}$ is isomorphic to the field of fractions of $R/(q)$, which is a field.

(1) Every valuation ring of $\mathbb{Q}$ contains $\mathbb{Z}$. So the ring of a valuation that is not trivial is $\mathbb{Z}_{(p)}$ for exactly one $p$.

(2) Let $v$ be a valuation of $k(X)$ that is trivial on $k$ and not trivial, and let $A$ be its ring. Then $k\subseteq A\neq k(X)$. If $X\in A$, then $k[X]\subseteq A$, and $A=k[X]_{(P)}$ for exactly one $P$. If $X\notin A$, then $Y=X^{-1}$ is in the maximal ideal of $A$. We apply the first part of the proof to the ring $k[Y]$, whose field of
fractions is $k(X)$. It shows that $A=k[Y]_{(Y)}$, because this is the only one of the rings $k[Y]_{(q)}$ whose maximal ideal contains $Y$. Conversely this ring does not contain $X$, so it is different from all rings $k[X]_{(P)}$. Let $w$ be the normalised valuation with the ring $k[Y]_{(Y)}$. It is trivial on $k$ and $w(X)=-1$. If $f=a_nX^n+\cdots+a_0$ with
$a_n\neq0$, then $w(a_nX^n)=-n$, and the other summands have larger values. So $w(f)=-\deg f$ by {prf:ref}`prop-elementary-valuation-rules`(2), and $w=v_\infty$. The residue field of $v_\infty$ is isomorphic to $k[Y]/(Y)$, and so to $k$.
:::

:::{prf:example} Valuations with given value groups
:label: ex-monomial-valuations

Let $k$ be a field and $\Gamma$ an ordered abelian group. Let $R$ be the group algebra of $\Gamma$ over $k$, with the basis $X^\gamma$ for $\gamma\in\Gamma$ and the products $X^\gamma X^\delta=X^{\gamma+\delta}$. For $f=\sum_\gamma a_\gamma X^\gamma\neq0$ let $v(f)$ be the least $\gamma$ with $a_\gamma\neq0$, and let $v(0)=\infty$. If
$v(f)=\gamma$ and $v(g)=\delta$, then the coefficient of $X^{\gamma+\delta}$ in $fg$ is the product of the coefficients of $X^\gamma$ in $f$ and of $X^\delta$ in $g$, and the coefficients of all smaller elements are $0$. So $R$ is an integral domain, and $v(fg)=v(f)+v(g)$. It is clear that $v(f+g)\geq\min\{v(f),v(g)\}$. By
{prf:ref}`lem-valuations-and-fractions` $v$ extends to a valuation of the field of fractions $K$ of $R$, and its value group is $\Gamma$. So every ordered abelian group is a value group. The residue field is $k$: the field $k$ is a subring of $\mathcal{O}_v$, and if $v(f/g)=0$, then we may multiply $f$ and $g$ by the same $X^\gamma$ and assume that $v(f)=v(g)=0$. For the coefficients
$a$ and $b$ of $X^0$ in $f$ and $g$ we have $v(bf-ag)>0$, and so $f/g-a/b=(bf-ag)/(bg)$ is in $\mathcal{M}_v$.

Now let $\Gamma=\mathbb{Z}^2$ with the lexicographic order, in which $(m,n)<(m',n')$ if $m<m'$, or $m=m'$ and $n<n'$. With $X=X^{(1,0)}$ and $Y=X^{(0,1)}$ the field $K$ is the field $k(X,Y)$ of rational functions. A convex subgroup of $\Gamma$ that contains $(m,n)$ with $m\neq0$ is equal to $\Gamma$, because each element of $\Gamma$ lies
between two multiples of $(m,n)$. In the same way a convex subgroup that contains $(0,n)$ with $n\neq0$ contains $\Delta=0\times\mathbb{Z}$. So $0$, $\Delta$, and $\Gamma$ are the convex subgroups. By {prf:ref}`thm-convex-subgroups-and-prime-ideals` the ring $A=\mathcal{O}_v$ has exactly three prime ideals

$$
0\subsetneq P\subsetneq\mathcal{M}_v,\qquad P=\{x\in K:v(x)=(m,n)\text{ with }m\geq1\}\cup\{0\}.
$$

So $v$ does not have rank one, and $A$ is not Noetherian, by {prf:ref}`thm-noetherian-valuation-rings`, since $\Gamma$ is not isomorphic to $\mathbb{Z}$. One can also see this directly: the ideals $(X)\subsetneq(XY^{-1})\subsetneq(XY^{-2})\subsetneq\cdots$ form an infinite ascending chain. The maximal ideal $\mathcal{M}_v$ is generated by $Y$, since $(0,1)$ is the least positive
element of $\Gamma$. The valuation $v_\Delta$ takes $X$ to $1$ and is trivial on $k(Y)$, so it is the valuation $v_X$ of $k(Y)(X)$ for the irreducible polynomial $X$. Its residue field is $k(Y)$, on which $\bar v$ is the valuation $v_Y$. So $v$ is the composition of $v_X$ and $v_Y$.
:::

% history

Matsumura writes that valuation theory began with Hensel's $p$-adic numbers, that its main object
was at first the valuations that generalise the absolute value of a number, and that Krull defined
and studied valuation rings from a more ring-theoretic point of view (Chapter 4, p. 71 of
{cite}`Matsumura1986`). Kürschák gave the axioms for these valuations with real values, which are
the absolute values of {prf:ref}`def-absolute-value`, in a paper of 1913 (pp. 211–212 of
{cite}`Kuerschak1913`). Roquette ascribes the general concept of a valuation of arbitrary rank to
Krull (Introduction and Section 2.1 of {cite}`Roquette2002`).

In his paper of 1932 Krull defines the valuations of a field with values in any linearly ordered
abelian group, without the trivial one, and calls the ring of the elements with a value that is
not negative the valuation ring (p. 164 of {cite}`Krull1932`). The paper contains the
characterisation by divisibility in {prf:ref}`thm-valuation-ring-characterisations` and the
construction of the valuation in {prf:ref}`thm-valuation-of-a-valuation-ring` (Satz 1, p. 165 of
{cite}`Krull1932`), the uniqueness of this valuation, the bijection between the prime ideals and
the convex subgroups of the value group, which Krull calls isolated subgroups (Satz 3, p. 167 of
{cite}`Krull1932`), and the construction of a field with a given value group in
{prf:ref}`ex-monomial-valuations` (p. 164 of {cite}`Krull1932`).

The text follows the books of Engler and Prestel (Chapter 2 of {cite}`EnglerPrestel2005`) and
Matsumura (Sections 10 and 11 of {cite}`Matsumura1986`). Engler and Prestel require that a
valuation maps the field onto the ordered group and $\infty$, so that the group is the value
group. They call an ordered group discrete if it has a least positive element (p. 27, footnote of
{cite}`EnglerPrestel2005`), whereas the value group of a discrete valuation is isomorphic to
$\mathbb{Z}$ on this page. Matsumura defines a discrete valuation ring as a valuation ring whose
value group is isomorphic to $\mathbb{Z}$, and {prf:ref}`thm-noetherian-valuation-rings` shows
that it is the same as a discrete valuation ring in the sense of
{prf:ref}`def-discrete-valuation-ring`.

The exercises of Atiyah and Macdonald contain the relation between valuations, valuation rings,
and convex subgroups, which they call isolated subgroups, and the construction of a valuation with
a given value group (Exercises 5.27–5.33, pp. 72–73 of {cite}`AtiyahMacdonald1969`). Neukirch
treats valuations with values in $\mathbb{R}$ (Chapter II, Section 3 of {cite}`Neukirch1999`).
That a local integral domain in which every finitely generated ideal is principal is a valuation
ring is contained in a lemma of Lombardi and Quitté (Lemma IV.7.1, p. 201 of
{cite}`LombardiQuitte2015`), and it is also in the Stacks Project (Tag 090Q of
{cite}`StacksProject`). {prf:ref}`prop-valuation-rings-over-dedekind-domain` is in the book of
Jacobson (Section 10.4, pp. 635–636 of {cite}`Jacobson1989`).

% formalisation-note

Mathlib writes valuations multiplicatively: they are maps to a linearly ordered commutative monoid with zero, the
order is reversed, and $0$ takes the place of $\infty$. They are defined in
`Mathlib/RingTheory/Valuation/Basic.lean` by Kevin Buzzard, Johan Commelin, Patrick Massot, and Filippo A.
E. Nuccio, which also has the additive form. The valuation rings are treated as a class of integral domains in
`Mathlib/RingTheory/Valuation/ValuationRing.lean` by Adam Topaz, and as subrings of a field in
`Mathlib/RingTheory/Valuation/ValuationSubring.lean` by Adam Topaz, Junyan Xu, and Jack McKoen, where the
rings between a valuation ring and its field of fractions are described by the prime ideals. The discrete valuations
are in `Mathlib/RingTheory/Valuation/Discrete/Basic.lean` by María Inés de Frutos-Fernández and
Filippo A. E. Nuccio, the discrete valuation rings in `Mathlib/RingTheory/DiscreteValuationRing/Basic.lean`
by Kevin Buzzard, and the valuations of the field of rational functions in
`Mathlib/NumberTheory/RatFunc/Ostrowski.lean` by María Inés de Frutos-Fernández and Xavier
Généreux.

Convex subgroups of the value group and the composition of valuations were not found in Mathlib, but they are in Tau
Ceti, in `TauCeti/Algebra/Order/Group/ConvexSubgroup.lean` and
`TauCeti/RingTheory/Valuation/Coarsen.lean` by Chris Birkbeck, and in
`TauCeti/RingTheory/Valuation/Composite/Basic.lean` by the Tau Ceti contributors. The classification of the
valuation rings that contain a Dedekind domain follows from
`TauCeti/RingTheory/Valuation/LocalizationAtCenter.lean`, and the valuations of $k(X)$ that are trivial on
$k$ are classified, with their residue fields, in
`TauCeti/FieldTheory/FunctionField/Place/RatFunc/Basic.lean`. Both files are also by the Tau Ceti
contributors. The bijection between the convex subgroups and the prime ideals in
{prf:ref}`thm-convex-subgroups-and-prime-ideals`(1) was found in neither library.
