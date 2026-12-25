(sec-sylow-theorems)=
# Finite $p$-groups and Sylow's theorems

Sylow's theorems say that a finite group has, for every prime number $p$, a subgroup whose order is the highest power of $p$ that divides the
order of the group, and that any two such subgroups are conjugate. These subgroups are called the Sylow $p$-subgroups of the group. For example, a
group of order $15$ has a subgroup of order $3$ and a subgroup of order $5$. The theorem on the number of Sylow subgroups shows that both are
normal, so every group of order $15$ is cyclic.

A finite group whose order is a power of $p$ is called a finite $p$-group. The proofs of Sylow's theorems on this page use one observation about
these groups: if a finite $p$-group acts on a finite set $X$, then the number of fixed points is congruent to $|X|$ modulo $p$, because every orbit
with more than one element has a number of elements that is divisible by $p$.

This page contains the following statements.

* {prf:ref}`def-p-group`: $p$-groups.
* {prf:ref}`prop-p-group-permanence`: subgroups, quotients, and extensions of $p$-groups, and the order of a finite $p$-group.
* {prf:ref}`lem-p-group-fixed-points`: the number of fixed points of a $p$-group.
* {prf:ref}`thm-p-group-centre`: the centre of a finite $p$-group.
* {prf:ref}`def-sylow-subgroup`: Sylow $p$-subgroups.
* {prf:ref}`thm-sylow-existence`: the existence of subgroups of prime power order.
* {prf:ref}`thm-sylow-conjugacy`: the conjugacy of the Sylow $p$-subgroups.
* {prf:ref}`thm-sylow-number`: the number of Sylow $p$-subgroups.
* {prf:ref}`prop-sylow-normal-subgroups`: Sylow subgroups of normal subgroups and of quotients.
* {prf:ref}`thm-frattini-argument`: the Frattini argument.
* {prf:ref}`prop-sylow-fusion`: conjugate elements of the centraliser of a Sylow subgroup.
* {prf:ref}`thm-normal-sylow-subgroups`: finite groups whose Sylow subgroups are normal.
* {prf:ref}`ex-sylow-subgroups`: groups whose order is a product of two primes, the symmetric group $S_4$, and an infinite group.

Throughout the page $p$ is a prime number. Groups are written multiplicatively with identity $1$, and they may be infinite, unless a statement
says that they are finite. The notation is that of [](#sec-group-actions): $|X|$ is the number of elements of a set $X$, $[G:H]$ is the
index of a subgroup, $X^G$ is the set of fixed points of an action, $Z(G)$ is the centre, and $N_G(H)$ and $C_G(H)$ are the normaliser and the
centraliser of a subgroup $H$. The versions of Sylow's theorems for profinite groups are in {prf:ref}`thm-profinite-sylow`.

:::{prf:definition} $p$-groups
:label: def-p-group

A group $G$ is a *$p$-group* if the order of every element of $G$ is a power of $p$, that is, if for every $g\in G$ there is an integer
$k\ge0$ with $g^{p^k}=1$. A *$p$-subgroup* of a group is a subgroup that is a $p$-group.
:::

The trivial group is a $p$-group for every prime number $p$. The direct sum of infinitely many cyclic groups of order $p$ is an infinite $p$-group.

:::{prf:proposition} Permanence properties of $p$-groups
:label: prop-p-group-permanence

1. A finite group is a $p$-group if and only if its order is a power of $p$.
1. Subgroups and quotients of $p$-groups are $p$-groups.
1. If $N$ is a normal subgroup of a group $G$, and if $N$ and $G/N$ are $p$-groups, then $G$ is a $p$-group.
1. If $P$ and $Q$ are $p$-subgroups of a group $G$ and $P\subseteq N_G(Q)$, then $PQ$ is a $p$-subgroup of $G$.
1. If a subgroup $H$ of a $p$-group has finite index, then the index is a power of $p$.

:::

:::{prf:proof}
(1) If $|G|$ is a power of $p$, then by {prf:ref}`thm-lagrange`(3) the order of every element is a power of $p$. If $|G|$ is not a power
of $p$, then it is divisible by a prime number $q\ne p$. By {prf:ref}`thm-cauchy-prime-order` the group $G$ has an element of order $q$,
so it is not a $p$-group.

(2) This follows directly from the definition.

(3) Let $g\in G$. There is $k$ with $g^{p^k}\in N$, and there is $l$ with $g^{p^{k+l}}=(g^{p^k})^{p^l}=1$.

(4) Since $P$ normalises $Q$, the set $PQ$ is a subgroup of $G$ and $Q$ is normal in $PQ$. The group $PQ/Q$ is a quotient of $P$, because
the homomorphism $P\to PQ/Q$, $x\mapsto xQ$, is surjective. Now apply (2) and (3).

(5) Let $N$ be the core of $H$ in the $p$-group $G$. By {prf:ref}`prop-subgroup-core` the index $[G:N]$ is finite. By (1) and (2) it
is a power of $p$, and by {prf:ref}`thm-lagrange`(2) it is divisible by $[G:H]$.
:::

:::{prf:lemma} Fixed points of $p$-groups
:label: lem-p-group-fixed-points

Let $P$ be a finite $p$-group that acts on a finite set $X$. Then $|X^P|\equiv|X|$ modulo $p$. In particular, if $p$ does not divide $|X|$,
then $P$ has a fixed point in $X$. If $p$ divides $|X|$ and $P$ has a fixed point in $X$, then $P$ has at least $p$ fixed points in $X$.
:::

:::{prf:proof}
By {prf:ref}`prop-p-group-permanence`(1) the order of $P$ is a power of $p$. By {prf:ref}`thm-orbit-stabiliser`(1) the number of
elements of every orbit divides $|P|$. So it is $1$ or divisible by $p$. The orbits with one element are the sets $\{x\}$ with $x\in X^P$.
Hence $|X|-|X^P|$ is divisible by $p$. The other claims follow.
:::

:::{prf:theorem} The centre of a finite $p$-group
:label: thm-p-group-centre

Let $P$ be a finite $p$-group.

1. If $N\ne\{1\}$ is a normal subgroup of $P$, then $N\cap Z(P)\ne\{1\}$. In particular, if $P\ne\{1\}$, then $Z(P)\ne\{1\}$.
1. If $|P|=p^2$, then $P$ is abelian.

:::

:::{prf:proof}
(1) The group $P$ acts on $N$ by conjugation, and the set of fixed points is $N\cap Z(P)$. By {prf:ref}`prop-p-group-permanence` the
number $|N|$ is divisible by $p$. Since $1$ is a fixed point, there are at least $p$ fixed points by {prf:ref}`lem-p-group-fixed-points`.

(2) Suppose that some $x\in P$ is not in $Z(P)$. By (1) the centre has at least $p$ elements. The centraliser of $x$ contains $Z(P)$
and $x$, so its order is larger than $p$, and it divides $p^2$ by {prf:ref}`thm-lagrange`(1). So the centraliser is $P$, and $x\in Z(P)$. This
is a contradiction.
:::

:::{prf:definition} Sylow $p$-subgroups
:label: def-sylow-subgroup

A *Sylow $p$-subgroup* of a group $G$ is a maximal $p$-subgroup, that is, a $p$-subgroup of $G$ that is not properly contained in another
$p$-subgroup of $G$. The set of all Sylow $p$-subgroups of $G$ is denoted by $\operatorname{Syl}_p(G)$. If it is finite, then $n_p(G)$ is the
number of its elements.
:::

Every $p$-subgroup $Q$ of a group $G$ is contained in a Sylow $p$-subgroup. For finite $G$ this is clear, and in general it follows from Zorn's
lemma ({prf:ref}`thm-zorn-lemma`(2)), because the union of a chain of $p$-subgroups is a $p$-subgroup. In particular $\operatorname{Syl}_p(G)$
is never empty. If $P$ is a Sylow $p$-subgroup and $\alpha$ is an automorphism of $G$, then $\alpha(P)$ is a Sylow $p$-subgroup. In particular
the conjugates of $P$ are Sylow $p$-subgroups.

:::{prf:theorem} Existence of subgroups of prime power order
:label: thm-sylow-existence

Let $G$ be a finite group of order $p^am$, where $p$ does not divide $m$.

1. If $Q$ is a $p$-subgroup of $G$, then $[N_G(Q):Q]\equiv[G:Q]$ modulo $p$.
1. If $Q$ is a subgroup of $G$ of order $p^b$ with $b<a$, then there is a subgroup $R$ of $G$ of order $p^{b+1}$ in which $Q$ is a normal
   subgroup.
1. The group $G$ has a subgroup of order $p^b$ for every $b$ with $0\le b\le a$.
1. A subgroup of $G$ is a Sylow $p$-subgroup if and only if its order is $p^a$. This holds if and only if it is a $p$-subgroup whose index is
   not divisible by $p$.

:::

:::{prf:proof}
(1) Let $Q$ act on $G/Q$ by $x\cdot gQ=xgQ$. The coset $gQ$ is a fixed point if and only if $g^{-1}Qg\subseteq Q$. Since $Q$ is finite, this
means that $g\in N_G(Q)$. So the number of fixed points is $[N_G(Q):Q]$, and the claim is {prf:ref}`lem-p-group-fixed-points`.

(2) The index $[G:Q]=p^{a-b}m$ is divisible by $p$. By (1) the order of the group $N_G(Q)/Q$ is divisible by $p$. By
{prf:ref}`thm-cauchy-prime-order` it has a subgroup of order $p$. The inverse image $R$ of this subgroup in $N_G(Q)$ has order $p^{b+1}$ and
contains $Q$ as a normal subgroup.

(3) This follows from (2) by induction, starting with the trivial subgroup.

(4) By {prf:ref}`prop-p-group-permanence`(1) and {prf:ref}`thm-lagrange` the $p$-subgroups of $G$ are the subgroups of order $p^b$
with $0\le b\le a$. By (2) such a subgroup is a maximal $p$-subgroup if and only if $b=a$. Its index is $p^{a-b}m$, and this is not divisible by
$p$ if and only if $b=a$.
:::

:::{prf:theorem} Conjugacy of Sylow subgroups
:label: thm-sylow-conjugacy

Let $G$ be a group with only finitely many Sylow $p$-subgroups. This holds in particular if $G$ is finite.

1. Any two Sylow $p$-subgroups of $G$ are conjugate in $G$.
1. If $P$ is a Sylow $p$-subgroup and $Q$ is a $p$-subgroup of $G$, then $Q\subseteq gPg^{-1}$ for some $g\in G$.
1. A Sylow $p$-subgroup of $G$ is a normal subgroup if and only if it is the only Sylow $p$-subgroup of $G$.

:::

:::{prf:proof}
We first show the following. Let $P$ and $R$ be Sylow $p$-subgroups of $G$. If $P\subseteq N_G(R)$, then $P=R$. Indeed, $PR$ is a $p$-subgroup by
{prf:ref}`prop-p-group-permanence`(4). It contains $P$ and $R$, and both are maximal. So $P=PR=R$.

(1) Let $P$ be a Sylow $p$-subgroup, and let $X$ be the set of the conjugates of $P$ in $G$. The set $X$ is finite and consists of Sylow
$p$-subgroups. The group $P$ acts on $X$ by conjugation. By what we have just shown, $P$ is the only fixed point of this action. Let $Y$ be an
orbit in $X$. The number $|Y|$ is the index of a stabiliser in $P$, so it is a power of $p$ by {prf:ref}`prop-p-group-permanence`(5).
If $Y\ne\{P\}$, then this power is not $1$. Hence $|X|\equiv1$ modulo $p$.

Now let $R$ be a Sylow $p$-subgroup that is not in $X$. It also acts on $X$ by conjugation, and it has no fixed point in $X$. So all orbits of
$R$ have a number of elements that is divisible by $p$, and $|X|\equiv0$ modulo $p$. This is a contradiction. So $X$ contains all Sylow
$p$-subgroups.

(2) The group $Q$ is contained in a Sylow $p$-subgroup, which is a conjugate of $P$ by (1).

(3) By (1) the Sylow $p$-subgroups are the conjugates of any one of them. A subgroup is normal if and only if it is its only conjugate.
:::

If a Sylow $p$-subgroup $P$ of such a group $G$ is normal, then by {prf:ref}`thm-sylow-conjugacy`(2) it contains all $p$-subgroups of $G$. So $P$
consists of all elements of $G$ whose order is a power of $p$.

:::{prf:theorem} The number of Sylow subgroups
:label: thm-sylow-number

Let $G$ be a group with only finitely many Sylow $p$-subgroups, and let $P$ be one of them.

1. $n_p(G)\equiv1$ modulo $p$.
1. $n_p(G)=[G:N_G(P)]$. If $G$ is finite of order $p^am$ and $p$ does not divide $m$, then $n_p(G)$ divides $m$.

:::

:::{prf:proof}
By {prf:ref}`thm-sylow-conjugacy`(1) the number $n_p(G)$ is the number of conjugates of $P$, and this is $[G:N_G(P)]$ by
{prf:ref}`prop-number-of-conjugates`(2). If $G$ is finite, then it divides $[G:P]$, and $[G:P]=m$ by
{prf:ref}`thm-sylow-existence`(4). This proves (2).

For (1) let $P$ act on $\operatorname{Syl}_p(G)$ by conjugation. If $R$ is a fixed point, then $P\subseteq N_G(R)$, and $PR$ is a $p$-subgroup by
{prf:ref}`prop-p-group-permanence`(4). It contains the maximal $p$-subgroups $P$ and $R$, so $P=PR=R$. So $P$ is the only fixed point. By
{prf:ref}`thm-orbit-stabiliser`(1) and {prf:ref}`prop-p-group-permanence`(5) the numbers of elements of the other orbits are divisible by $p$.
:::

:::{prf:proposition} Sylow subgroups of normal subgroups and quotients
:label: prop-sylow-normal-subgroups

Let $G$ be a finite group, $P$ a Sylow $p$-subgroup of $G$, and $N$ a normal subgroup of $G$. Then $P\cap N$ is a Sylow $p$-subgroup of $N$, and
$PN/N$ is a Sylow $p$-subgroup of $G/N$.
:::

:::{prf:proof}
By {prf:ref}`prop-p-group-permanence`(2) both groups are $p$-groups. By {prf:ref}`thm-isomorphism-theorems`, for groups with the
discrete topology, the groups $PN/N$ and $P/(P\cap N)$ are isomorphic. So $|PN|\cdot|P\cap N|=|P|\cdot|N|$, and hence
$$
[N:P\cap N]=[PN:P].
$$
By {prf:ref}`thm-lagrange`(2) this number divides $[G:P]$, and also $[G/N:PN/N]=[G:PN]$ divides $[G:P]$. By
{prf:ref}`thm-sylow-existence`(4) the number $[G:P]$ is not divisible by $p$, and the same theorem gives both claims.
:::

For a subgroup $H$ of $G$ that is not normal, $P\cap H$ need not be a Sylow $p$-subgroup of $H$. An example is a Sylow $p$-subgroup $P$ that is
not normal, together with a conjugate $H\ne P$ of $P$.

:::{prf:theorem} Frattini argument
:label: thm-frattini-argument

Let $G$ be a group.

1. Let $N$ be a normal subgroup of $G$ that has only finitely many Sylow $p$-subgroups, for example a finite normal subgroup, and let $P$ be a
   Sylow $p$-subgroup of $N$. Then $G=N\cdot N_G(P)$.
1. Let $G$ have only finitely many Sylow $p$-subgroups, let $P$ be one of them, and let $H$ be a subgroup of $G$ with $N_G(P)\subseteq H$. Then
   $N_G(H)=H$. In particular $N_G(N_G(P))=N_G(P)$.

:::

:::{prf:proof}
(1) Let $g\in G$. Then $gPg^{-1}$ is a Sylow $p$-subgroup of $gNg^{-1}=N$. By {prf:ref}`thm-sylow-conjugacy`(1) there is $n\in N$ with
$gPg^{-1}=nPn^{-1}$. So $n^{-1}g\in N_G(P)$ and $g\in N\cdot N_G(P)$.

(2) We have $P\subseteq N_G(P)\subseteq H$, and $P$ is a Sylow $p$-subgroup of $H$. A Sylow $p$-subgroup of $H$ is the intersection of $H$ with a
Sylow $p$-subgroup of $G$ that contains it, so $H$ has only finitely many Sylow $p$-subgroups. We apply (1) to the group $N_G(H)$ and its normal
subgroup $H$. It gives $N_G(H)=H\cdot N_{N_G(H)}(P)\subseteq H\cdot N_G(P)=H$.
:::

:::{prf:proposition} Fusion in the centraliser of a Sylow subgroup
:label: prop-sylow-fusion

Let $G$ be a finite group, and let $P$ be a Sylow $p$-subgroup of $G$. If two elements of $C_G(P)$ are conjugate in $G$, then they are conjugate in
$N_G(P)$. In particular, if $P$ is abelian and two elements of $P$ are conjugate in $G$, then they are conjugate in $N_G(P)$.
:::

:::{prf:proof}
Let $x$ and $y=gxg^{-1}$ be elements of $C_G(P)$. Then $P\subseteq C_G(y)$. Since $P\subseteq C_G(x)$, also $gPg^{-1}\subseteq C_G(gxg^{-1})=C_G(y)$.
So $P$ and $gPg^{-1}$ are Sylow $p$-subgroups of $C_G(y)$. By {prf:ref}`thm-sylow-conjugacy`(1) there is $c\in C_G(y)$ with
$cgPg^{-1}c^{-1}=P$. Then $n=cg$ is an element of $N_G(P)$, and $nxn^{-1}=cyc^{-1}=y$. If $P$ is abelian, then $P\subseteq C_G(P)$.
:::

:::{prf:theorem} Finite groups with normal Sylow subgroups
:label: thm-normal-sylow-subgroups

Let $G$ be a finite group, let $p_1,\dots,p_r$ be the different prime divisors of $|G|$, and for every $i$ let $P_i$ be a Sylow $p_i$-subgroup of
$G$. The following are equivalent.

1. All the subgroups $P_1,\dots,P_r$ are normal in $G$.
1. The map $(x_1,\dots,x_r)\mapsto x_1x_2\cdots x_r$ is an isomorphism from $P_1\times\dots\times P_r$ to $G$.
1. Any two elements of $G$ whose orders are coprime commute.

:::

:::{prf:proof}
(1)$\Rightarrow$(2). Let $i\ne j$. By {prf:ref}`thm-lagrange` we have $P_i\cap P_j=\{1\}$. If $x\in P_i$ and $y\in P_j$, then $xyx^{-1}y^{-1}$
lies in $P_i\cap P_j$, because both subgroups are normal. So $x$ and $y$ commute. Hence the map in (2) is a homomorphism. Its image contains every
$P_i$, so its order is divisible by every $|P_i|$, and hence by their product, which is $|G|$. So the map is surjective. Since both groups have
the order $|G|$, it is an isomorphism.

(2)$\Rightarrow$(3). Let $x=(x_1,\dots,x_r)$ and $y=(y_1,\dots,y_r)$ be elements of $P_1\times\dots\times P_r$ whose orders are coprime. The order
of $x_i$ is a power of $p_i$ and divides the order of $x$, and the same holds for $y$. So for every $i$ one of $x_i$ and $y_i$ is $1$. Hence $x$
and $y$ commute.

(3)$\Rightarrow$(1). By (3) every $P_j$ with $j\ne i$ is contained in $C_G(P_i)$, and so in $N_G(P_i)$. Also $P_i\subseteq N_G(P_i)$. So
$|N_G(P_i)|$ is divisible by the order of every Sylow subgroup $P_j$, and hence by $|G|$.
:::

:::{prf:example} Sylow subgroups
:label: ex-sylow-subgroups

1. Let $p<q$ be prime numbers, and let $G$ be a group of order $pq$. The number $n_q(G)$ divides $p$ and is congruent to $1$ modulo $q$, so it is
   $1$, and the Sylow $q$-subgroup is normal. The number $n_p(G)$ is $1$ or $q$. If $p$ does not divide $q-1$, then it is $1$. In this case $G$ is the
   direct product of a group of order $p$ and a group of order $q$ by {prf:ref}`thm-normal-sylow-subgroups`, so $G$ is cyclic.
1. The group $S_4$ has order $24=2^3\cdot3$. The eight cycles of length $3$ are the elements of order $3$, and every subgroup of order $3$ contains
   two of them. So $n_3(S_4)=4$. The Sylow $2$-subgroups have order $8$. Their number is $1$ or $3$, and it is not $1$, because the six
   transpositions and the six cycles of length $4$ all lie in Sylow $2$-subgroups, and they are more than $8$ elements. So $n_2(S_4)=3$.
1. For infinite groups {prf:ref}`thm-sylow-conjugacy` can fail. Let $D$ be the group of all maps $x\mapsto\varepsilon x+b$ from $\mathbb Z$ to
   $\mathbb Z$ with $\varepsilon\in\{1,-1\}$ and $b\in\mathbb Z$. The map $s_b\colon x\mapsto-x+b$ has order $2$, and the translations
   $x\mapsto x+b$ with $b\ne0$ have infinite order. The product of $s_b$ and $s_c$ is a translation. So the Sylow $2$-subgroups of $D$ are the groups
   $\{1,s_b\}$ with $b\in\mathbb Z$. A conjugate of $s_b$ is a map $s_c$ with $c\equiv b$ modulo $2$. Hence $\{1,s_0\}$ and $\{1,s_1\}$ are Sylow
   $2$-subgroups that are not conjugate.

:::

% history

Sylow published the theorems in 1872, in a paper on groups of substitutions {cite:p}`Sylow1872`.
He begins with the known fact that a group whose order is divisible by a prime number $n$ contains
an element of order $n$, and says that it is contained in a more general theorem. This theorem
says that the group contains a subgroup whose order is the highest power of $n$ that divides the
order of the group. The first two theorems of the paper also contain the conjugacy of these
subgroups and the formula for their number (pp. 584–588 of {cite}`Sylow1872`). The proofs use
rational functions of the letters that are permuted, and the values that such a function takes.
Sylow then shows that a group whose order is
a power of $n$ has an element of order $n$ in the centre, and he concludes that equations whose groups have prime power order are solvable by radicals (pp.
588–589 of {cite}`Sylow1872`).

The Frattini argument ({prf:ref}`thm-frattini-argument`) has its name from a paper of 1885, in
which Frattini studies the elements of a finite group that are superfluous in every system of
generators. He uses the argument to show that these elements form a group in which all Sylow
subgroups are normal, and he says that the theorem behind it is essentially due to Capelli
(Proposition 5 of {cite}`Frattini1885`).

Burnside's book of 1897 devotes a chapter to the proof and the consequences of Sylow's theorem.
Its proof of the existence of the subgroups starts from the class equation (§§76–78 of
{cite}`Burnside1897`). The book also shows that two elements of the centre of a Sylow subgroup
that are conjugate in the group are conjugate in the normaliser of the Sylow subgroup (§81 of
{cite}`Burnside1897`). The same proof works for the elements of the centraliser, and gives
{prf:ref}`prop-sylow-fusion`.

The proofs on this page follow the book of Robinson, with counting arguments for actions of
$p$-groups (Sections 1.6 and 5.2 of {cite}`Robinson1996`). In Section 1.6 of that book a $p$-group
is a finite group whose order is a power of $p$, while {prf:ref}`def-p-group` includes infinite
groups. A later section defines the Sylow $p$-subgroups of an infinite group as its maximal
$p$-subgroups, as here, and shows that they need not be isomorphic (Section 14.3 of
{cite}`Robinson1996`). The conjugacy theorem for infinite groups is attributed there to Dicman,
Kurosh, and Uzkov. Its hypothesis is that one Sylow $p$-subgroup has only finitely many conjugates
(14.3.2 of {cite}`Robinson1996`).

% formalisation-note

The $p$-groups and Sylow's theorems were formalised in Mathlib by Chris Hughes and Thomas Browning, and Snir Broshi also contributed to the file on
$p$-groups. As on this page, a Sylow subgroup is a maximal $p$-subgroup of a group that may be infinite, and the conjugacy theorem assumes only that
there are finitely many Sylow subgroups.
