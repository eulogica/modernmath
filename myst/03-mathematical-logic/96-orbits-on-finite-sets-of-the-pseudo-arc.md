(sec-orbits-on-finite-sets-of-the-pseudo-arc)=
# Orbits on finite sets of the pseudo-arc

The homeomorphism group of the pseudo-arc has only finitely many orbits on the sets of $n$ points of the pseudo-arc, for every number $n$, and only finitely many orbits on the compact subsets with $n$ connected components. The orbit of such a set with at least two components is determined by three things: which components are single points, which pairs of components are contained in no proper subcontinuum, and which other components belong to the smallest subcontinuum that contains two given components. This page describes the orbits in this way, counts them, and determines the Borel complexity of the orbit equivalence relations. The homeomorphisms that map every composant onto itself form a dense subgroup for which the answer is different: its orbit equivalence relation on these sets is not smooth, and it has exactly the Borel complexity of the relation $E_1$ of eventual agreement of sequences of real numbers. The last part is about a compact group that acts on the pseudo-arc. It has continuum many dense countable subgroups whose orbit equivalence relations on finite sets are pairwise incomparable with respect to Borel reducibility, although all of them have the same closed invariant families of finite sets.

This page contains

1. the theorem that homeomorphisms between proper subcontinua in different composants have a common extension to the pseudo-arc ({prf:ref}`thm-extension-from-different-composants`);
2. the classification of the orbits of finite sequences of disjoint subcontinua, for all homeomorphisms ({prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua`) and for those that preserve the composants ({prf:ref}`thm-orbits-within-composants`), and a criterion for the extension of a homeomorphism that tests three points at a time ({prf:ref}`cor-three-point-criterion`), with an example in which the tests with two points do not suffice ({prf:ref}`ex-two-points-do-not-suffice`);
3. the numbers of orbits on finite sets ({prf:ref}`thm-number-of-orbits-on-finite-sets`);
4. the Borel class of the orbit equivalence relation of the whole group ({prf:ref}`thm-borel-class-of-the-orbit-relation`);
5. the theorem that the relation of lying in the same composant, and the orbit equivalence relation of the group of the homeomorphisms that preserve the composants, are Borel bireducible with $E_1$ ({prf:ref}`prop-composant-relation-and-e1` and {prf:ref}`thm-orbit-relation-of-composant-preserving-homeomorphisms`), so that this group is not a Polish subgroup of the homeomorphism group ({prf:ref}`cor-stable-subgroup-not-polish`);
6. a rigidity theorem for the translations of a profinite group by a dense subgroup with property (T) ({prf:ref}`thm-rigidity-of-translations-property-t`), and its application to dense countable subgroups of a compact group that acts on the pseudo-arc ({prf:ref}`thm-finite-sets-under-semifree-actions` and {prf:ref}`thm-incomparable-orbit-relations` and {prf:ref}`cor-incomparable-dense-subgroups-pseudo-arc`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), so the sets with one point are subcontinua. For a continuum $X$ the letter $d$ stands for a metric that defines its topology, and $\mathcal{C}(X)$ is the compact space of the subcontinua of $X$ ({prf:ref}`thm-space-of-subcontinua`). If $X$ is nondegenerate and hereditarily indecomposable and $w$ is a normalised Whitney map on $\mathcal{C}(X)$, then $D_t(x)$ is the only subcontinuum of $X$ that contains $x$ and has the value $w(D_t(x))=t$ ({prf:ref}`prop-whitney-levels`). A Whitney map is strictly increasing, so a proper subcontinuum of $X$ has a value smaller than $1$. The group $\mathrm{Homeo}(P)$ of the homeomorphisms of a pseudo-arc $P$ is a Polish group ({prf:ref}`def-homeomorphism-group`), and it acts continuously on $P$, on the powers $P^n$, and on the space $\mathcal{K}(P)$ of the nonempty compact subsets of $P$ ({prf:ref}`prop-vietoris-maps`).

(sec-least-subcontinua-and-incidence-types)=
## Least subcontinua and incidence types

In a hereditarily indecomposable continuum two subcontinua that meet are comparable. So every nonempty set is contained in a least subcontinuum.

:::{prf:proposition} Least subcontinua
:label: prop-least-subcontinua

Let $X$ be a hereditarily indecomposable continuum.

1. For every nonempty set $A\subseteq X$ the intersection $[A]$ of all subcontinua of $X$ that contain $A$ is a subcontinuum of $X$. So $[A]$ is the least subcontinuum of $X$ that contains $A$. For points $x,y\in X$ we write $[x,y]=[\{x,y\}]$. If $h$ is a homeomorphism from $X$ to a continuum $X'$, then $h([A])=[h(A)]$.
2. Let $C$ and $E$ be disjoint subcontinua of $X$, and let $F$ be a subcontinuum of $X$ with $C\subseteq F$. Then $E\subseteq F$ or $E\cap F=\emptyset$.
3. Let $C$ and $E$ be disjoint subcontinua of $X$, $x\in C$, and $y\in E$. Then $[C\cup E]=[x,y]$.
4. Let $C_1,\dots,C_m$ be subcontinua of $X$ with $m\geq2$. There is an index $i\geq2$ with $[C_1\cup\dots\cup C_m]=[C_1\cup C_i]$.
5. Let $D$ be a nondegenerate subcontinuum of $X$, and let $C$ and $E$ be proper subcontinua of $D$. Each of $C$ and $E$ is contained in exactly one composant of $D$. They are contained in the same composant of $D$ if and only if $[C\cup E]\neq D$.
:::

:::{prf:proof}
(1) The subcontinua that contain $A$ have a common point, so any two of them are comparable by {prf:ref}`prop-hereditarily-indecomposable`(1). The continuum $X$ is one of them. So their intersection is a subcontinuum by {prf:ref}`prop-nested-continua`. The continuum $X'$ is hereditarily indecomposable too, and $h$ maps the subcontinua of $X$ that contain $A$ to the subcontinua of $X'$ that contain $h(A)$.

(2) Suppose that $E$ meets $F$ and is not contained in $F$. By {prf:ref}`prop-hereditarily-indecomposable`(1), $F\subseteq E$. So $C\subseteq E$, which is impossible because $C$ and $E$ are disjoint and $C\neq\emptyset$.

(3) Let $F=[x,y]$. It meets $C$, and it is not contained in $C$ because $y\in F\setminus C$. So $C\subseteq F$. In the same way $E\subseteq F$. Hence $[C\cup E]\subseteq F$, and the other inclusion is clear.

(4) The continua $[C_1\cup C_i]$ with $2\leq i\leq m$ contain $C_1$, so they form a chain. The largest of them contains all $C_i$.

(5) The continuum $D$ is indecomposable, so its composants are pairwise disjoint ({prf:ref}`thm-composants`(2)). By {prf:ref}`def-composant` the proper subcontinuum $C$ is contained in the composant of each of its points. So it is contained in exactly one composant, and so is $E$. If $[C\cup E]\neq D$, then $[C\cup E]$ is a proper subcontinuum of $D$, and one composant contains it. Conversely, let $C$ and $E$ be contained in the same composant. Choose $x\in C$ and $y\in E$. There is a proper subcontinuum $F$ of $D$ with $x,y\in F$. The sets $C$ and $F$ meet, so they are comparable, and the larger one, $F'$, is a proper subcontinuum of $D$ that contains $C$ and $y$. The sets $F'$ and $E$ meet, and the larger one is a proper subcontinuum of $D$ that contains $C\cup E$. So $[C\cup E]\neq D$.
:::

If $A$ is contained in a subcontinuum $Y$ of $X$, then $[A]\subseteq Y$, and $[A]$ is also the least subcontinuum of $Y$ that contains $A$. So the notation does not need to mention the ambient continuum.

:::{prf:definition} Incidence type
:label: def-incidence-type

Let $X$ be a hereditarily indecomposable continuum, and let $(C_1,\dots,C_m)$ with $m\geq1$ be a sequence of pairwise disjoint subcontinua of $X$. The *incidence type* of $(C_1,\dots,C_m)$ in $X$ is the triple $(S,T,R)$ of the following sets, where $i,j,k\in\{1,\dots,m\}$ and $[A]$ is the least subcontinuum that contains $A$ ({prf:ref}`prop-least-subcontinua`(1)):

$$
\begin{aligned}
S&=\{i:C_i\text{ has only one point}\},\\
T&=\{(i,j):[C_i\cup C_j]=X\},\\
R&=\{(i,j,k):C_k\subseteq[C_i\cup C_j]\}.
\end{aligned}
$$

The incidence type of a sequence $(x_1,\dots,x_m)$ of distinct points is that of $(\{x_1\},\dots,\{x_m\})$.
:::

The pair $(i,i)$ belongs to $T$ if and only if $C_i=X$, and this can only happen for $m=1$. For $i\neq j$ and points $x_l\in C_l$ we have $[C_i\cup C_j]=[x_i,x_j]$ by {prf:ref}`prop-least-subcontinua`(3), and $C_k\subseteq[C_i\cup C_j]$ if and only if $x_k\in[x_i,x_j]$ by {prf:ref}`prop-least-subcontinua`(2). So $T$ and $R$ can be read off from one point of each of the continua if $m\geq2$.

(sec-extension-from-different-composants)=
## Extension from subcontinua in different composants

A homeomorphism between two proper subcontinua of a pseudo-arc $P$ extends to $P$ ({prf:ref}`prop-extending-homeomorphisms-between-subcontinua`(1)), and so does every bijection between two finite sets of points in pairwise different composants ({prf:ref}`thm-points-in-different-composants`). We combine these two results. To pass from points to subcontinua, we use the quotients of $P$ by the partitions into subcontinua of the same size, which are again pseudo-arcs.

:::{prf:theorem} Extension from subcontinua in different composants
:label: thm-extension-from-different-composants

Let $P$ and $Q$ be pseudo-arcs and $m\geq1$. Let $A_1,\dots,A_m$ be proper subcontinua of $P$ that are contained in pairwise different composants of $P$, and let $B_1,\dots,B_m$ be proper subcontinua of $Q$ that are contained in pairwise different composants of $Q$. For $1\leq i\leq m$ let $f_i\colon A_i\to B_i$ be a homeomorphism. There is a homeomorphism $h\colon P\to Q$ with $h|_{A_i}=f_i$ for $1\leq i\leq m$.
:::

:::{prf:proof}
Any two pseudo-arcs are homeomorphic ({prf:ref}`thm-pseudo-arc-unique`). So {prf:ref}`prop-extending-homeomorphisms-between-subcontinua`(1) and {prf:ref}`thm-points-in-different-composants` also hold for homeomorphisms from a pseudo-arc to another one. The first of them is the case $m=1$.

Let $w$ and $w'$ be normalised Whitney maps on $\mathcal{C}(P)$ and $\mathcal{C}(Q)$ ({prf:ref}`lem-whitney-map-exists`). Choose $s<1$ larger than all numbers $w(A_i)$ and $s'<1$ larger than all numbers $w'(B_i)$. Let $A_i^+$ be the subcontinuum of $P$ with $A_i\subseteq A_i^+$ and $w(A_i^+)=s$, and let $B_i^+$ be the subcontinuum of $Q$ with $B_i\subseteq B_i^+$ and $w'(B_i^+)=s'$ ({prf:ref}`prop-whitney-levels`). These are pseudo-arcs by {prf:ref}`thm-pseudo-arc-subcontinua`(1), and $A_i$ and $B_i$ are proper subcontinua of them. By the case of one subcontinuum $f_i$ has an extension to a homeomorphism $f_i^+\colon A_i^+\to B_i^+$.

Let $q\colon P\to P_s$ and $q'\colon Q\to Q_{s'}$ be the quotient maps for the partitions of $P$ and $Q$ into the subcontinua with the values $s$ and $s'$. By {prf:ref}`thm-whitney-level-decomposition` the spaces $P_s$ and $Q_{s'}$ are pseudo-arcs, and the maps $q$ and $q'$ are open and continuous with pseudo-arcs as fibres. Let $a_i$ be the point of $P_s$ with $q^{-1}(\{a_i\})=A_i^+$, and let $b_i$ be the point of $Q_{s'}$ with $q'^{-1}(\{b_i\})=B_i^+$.

The points $a_1,\dots,a_m$ belong to pairwise different composants of $P_s$. Indeed, suppose that a proper subcontinuum $F$ of $P_s$ contains $a_i$ and $a_j$ with $i\neq j$. The map $q$ is a quotient map with connected fibres, so the closed set $q^{-1}(F)$ is connected ({prf:ref}`prop-connected-fibres`). It is a subcontinuum of $P$, and it is proper because $q$ is surjective. It contains $A_i$ and $A_j$, and this contradicts {prf:ref}`prop-least-subcontinua`(5). In the same way $b_1,\dots,b_m$ belong to pairwise different composants of $Q_{s'}$.

By {prf:ref}`thm-points-in-different-composants` there is a homeomorphism $u\colon P_s\to Q_{s'}$ with $u(a_i)=b_i$ for all $i$. The homeomorphisms $f_i^+$ together form a homeomorphism from $q^{-1}(\{a_1,\dots,a_m\})=\bigcup_iA_i^+$ to $\bigcup_iB_i^+$ over $u$. By {prf:ref}`thm-lifting-homeomorphisms-of-decompositions`(2), applied to the closed set $\{a_1,\dots,a_m\}$, there is a homeomorphism $h\colon P\to Q$ with $q'h=uq$ that agrees with $f_i^+$ on $A_i^+$ for every $i$. So $h|_{A_i}=f_i$.
:::

The hypothesis on the composants says that no proper subcontinuum of $P$ contains two of the sets $A_i$ ({prf:ref}`prop-least-subcontinua`(5)). In other words, $P$ is irreducible between any two of them.

(sec-orbits-of-sequences-of-subcontinua)=
## Finite sequences of disjoint subcontinua

Without a hypothesis on the composants, the incidence type is the only obstruction to an extension.

:::{prf:theorem} Orbits of finite sequences of subcontinua
:label: thm-orbits-of-finite-sequences-of-subcontinua

Let $P$ and $Q$ be pseudo-arcs and $m\geq1$. Let $(C_1,\dots,C_m)$ be a sequence of pairwise disjoint subcontinua of $P$, let $(C_1',\dots,C_m')$ be a sequence of pairwise disjoint subcontinua of $Q$, and for $1\leq i\leq m$ let $f_i\colon C_i\to C_i'$ be a homeomorphism. The following are equivalent.

1. There is a homeomorphism $h\colon P\to Q$ with $h|_{C_i}=f_i$ for $1\leq i\leq m$.
2. There is a homeomorphism $h\colon P\to Q$ with $h(C_i)=C_i'$ for $1\leq i\leq m$.
3. The incidence type of $(C_1,\dots,C_m)$ in $P$ is equal to the incidence type of $(C'_1,\dots,C'_m)$ in $Q$.
:::

:::{prf:proof}
Clearly (1) implies (2), and (2) implies (3) by {prf:ref}`prop-least-subcontinua`(1). Assume (3). We have to find $h$ as in (1).

Let $m=1$. Since the types agree, $C_1=P$ if and only if $C_1'=Q$. If $C_1=P$, take $h=f_1$. Otherwise {prf:ref}`thm-extension-from-different-composants` gives $h$.

Let $m\geq2$. Then all $C_i$ and $C_i'$ are proper subcontinua. For $i\neq j$ let $D_{ij}=[C_i\cup C_j]$ and $D'_{ij}=[C'_i\cup C'_j]$. For a subcontinuum $D$ of $P$ let $I(D)=\{k:C_k\subseteq D\}$, and for a subcontinuum $D'$ of $Q$ let $I'(D')=\{k:C_k'\subseteq D'\}$. By (3) we have $I(D_{ij})=I'(D'_{ij})$ for $i\neq j$.

*Claim. For all $i\neq j$ there is a homeomorphism from $D_{ij}$ to $D'_{ij}$ that extends $f_k$ for every $k\in I(D_{ij})$.* We use induction on the number of elements of $I(D_{ij})$, which is at least $2$. Let $D=D_{ij}$, $D'=D'_{ij}$, and $K=I(D)$. The continua $D$ and $D'$ contain two disjoint subcontinua, so they are nondegenerate, and they are pseudo-arcs by {prf:ref}`thm-pseudo-arc-subcontinua`(1). Let $k,l\in K$ with $k\neq l$. Then $D_{kl}\subseteq D$, and $D_{kl}=D$ if and only if $i,j\in I(D_{kl})$. By {prf:ref}`prop-least-subcontinua`(5), $C_k$ and $C_l$ are contained in the same composant of $D$ if and only if $i$ and $j$ do not both belong to $I(D_{kl})$. The same holds for $C'_k$, $C'_l$, and $D'$. So for $k,l\in K$ the sets $C_k$ and $C_l$ are contained in the same composant of $D$ if and only if $C'_k$ and $C'_l$ are contained in the same composant of $D'$. This is an equivalence relation on $K$, and $i$ and $j$ are not equivalent.

To every equivalence class $J\subseteq K$ we assign a proper subcontinuum $E_J$ of $D$, a proper subcontinuum $E'_J$ of $D'$, and a homeomorphism $g_J\colon E_J\to E_J'$ that extends $f_k$ for all $k\in J$. If $J=\{k\}$, let $E_J=C_k$, $E'_J=C'_k$, and $g_J=f_k$. Let $J$ have at least two elements. By {prf:ref}`prop-least-subcontinua`(4) there are $k\neq l$ in $J$ with $[\bigcup_{n\in J}C_n]=D_{kl}$. Then $D_{kl}\neq D$, since $k$ and $l$ are equivalent, and $J\subseteq I(D_{kl})$. Conversely, if $n\in I(D_{kl})$, then $n\in K$, and the proper subcontinuum $D_{kl}$ of $D$ contains $C_n$ and $C_k$. So $n\in J$. This shows that $I(D_{kl})=J$, which has fewer elements than $K$. By the induction hypothesis there is a homeomorphism $g_J$ from $E_J=D_{kl}$ to $E'_J=D'_{kl}$ that extends $f_n$ for all $n\in J$. The continuum $D'_{kl}$ is proper in $D'$, because $C'_k$ and $C'_l$ are contained in the same composant of $D'$.

For different classes $J$ the continua $E_J$ are contained in different composants of $D$, and the continua $E'_J$ are contained in different composants of $D'$. By {prf:ref}`thm-extension-from-different-composants` there is a homeomorphism from $D$ to $D'$ that extends all $g_J$. It extends $f_k$ for all $k\in K$, and the claim is proved.

We finish the proof in the same way with $P$ and $Q$ in place of $D$ and $D'$. For $k\neq l$ the sets $C_k$ and $C_l$ are contained in the same composant of $P$ if and only if $(k,l)\notin T$, where $T$ is the second member of the common incidence type, and the same holds for $C_k'$, $C_l'$, and $Q$. So we obtain the same equivalence relation on $\{1,\dots,m\}$ for both sequences. Let $J$ be an equivalence class with at least two elements. As before, there are $k\neq l$ in $J$ with $[\bigcup_{n\in J}C_n]=D_{kl}\neq P$ and $I(D_{kl})=J$, and $D'_{kl}\neq Q$. Let $g_J\colon D_{kl}\to D'_{kl}$ be the homeomorphism of the claim. If $J=\{k\}$, let $g_J=f_k$. The homeomorphisms $g_J$ are defined on proper subcontinua of $P$ in different composants, and their images are proper subcontinua of $Q$ in different composants. {prf:ref}`thm-extension-from-different-composants` gives a homeomorphism $h\colon P\to Q$ that extends all of them.
:::

:::{prf:corollary} Finitely many orbits
:label: cor-finitely-many-orbits-pseudo-arc

Let $P$ be a pseudo-arc and $n\geq1$.

1. The group $\mathrm{Homeo}(P)$ has only finitely many orbits on $P^n$.
2. The group $\mathrm{Homeo}(P)$ has only finitely many orbits on the set of the compact subsets of $P$ with exactly $n$ connected components.
:::

:::{prf:proof}
(1) Let $x,y\in P^n$ be such that $x_i=x_j$ if and only if $y_i=y_j$, and such that the sequences that we obtain from $x$ and $y$ by leaving out repetitions have the same incidence type. By {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua` there is $h\in\mathrm{Homeo}(P)$ with $h(x_i)=y_i$ for all $i$. There are only finitely many possibilities for the set $\{(i,j):x_i=x_j\}$ and for the incidence type.

(2) Let $(C_1,\dots,C_n)$ and $(C_1',\dots,C_n')$ be enumerations of the components of two such sets $A$ and $A'$. They are pairwise disjoint subcontinua of $P$. Suppose that they have the same incidence type. Then $C_i$ has only one point if and only if $C'_i$ has only one point. Since all nondegenerate subcontinua of $P$ are homeomorphic ({prf:ref}`thm-pseudo-arc-subcontinua`(1)), there are homeomorphisms $f_i\colon C_i\to C_i'$. By {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua` there is $h\in\mathrm{Homeo}(P)$ with $h(A)=A'$. There are only finitely many incidence types of sequences of length $n$.
:::

The orbits on $P^2$ are the diagonal, the set of the pairs of distinct points of one composant, and the set of the pairs of points in different composants ({prf:ref}`cor-orbits-of-point-stabiliser-pseudo-arc`(2)).

The next theorem is the version for the homeomorphisms that map every composant onto itself. By {prf:ref}`thm-composant-preserving-homeomorphisms` they are the products of homeomorphisms each of which is the identity on a nonempty open set. In the situation of the theorem one such factor is enough.

:::{prf:theorem} Orbits within composants
:label: thm-orbits-within-composants

Let $P$ be a pseudo-arc and $m\geq1$. Let $(C_1,\dots,C_m)$ and $(C_1',\dots,C_m')$ be sequences of pairwise disjoint proper subcontinua of $P$, and for $1\leq i\leq m$ let $f_i\colon C_i\to C_i'$ be a homeomorphism. The following are equivalent.

1. There is a homeomorphism $h\colon P\to P$ that maps every composant of $P$ onto itself and satisfies $h|_{C_i}=f_i$ for $1\leq i\leq m$.
2. The sequences $(C_1,\dots,C_m)$ and $(C'_1,\dots,C'_m)$ have the same incidence type in $P$, and for every $i$ the sets $C_i$ and $C'_i$ are contained in the same composant of $P$.
3. There is a homeomorphism $h\colon P\to P$ that is the identity on a nonempty open subset of $P$ and satisfies $h|_{C_i}=f_i$ for $1\leq i\leq m$.
:::

:::{prf:proof}
By {prf:ref}`thm-composant-preserving-homeomorphisms` a homeomorphism that is the identity on a nonempty open set maps every composant onto itself. So (3) implies (1). If $h$ is as in (1), the incidence types agree by {prf:ref}`prop-least-subcontinua`(1), and $C_i'=h(C_i)$ is contained in the composant that contains $C_i$. So (1) implies (2).

Assume (2). Let $\kappa_1,\dots,\kappa_r$ be the composants of $P$ that contain at least one of the sets $C_i$, and let $I_l=\{i:C_i\subseteq\kappa_l\}$. By (2) we also have $I_l=\{i:C_i'\subseteq\kappa_l\}$. Let $w$ be a normalised Whitney map on $\mathcal{C}(P)$.

Fix $l$. Let $H_l$ be the least subcontinuum of $P$ that contains $C_i\cup C'_i$ for all $i\in I_l$. By {prf:ref}`prop-least-subcontinua`(4) it is the least subcontinuum that contains two of these sets, and so $H_l\neq P$ by {prf:ref}`prop-least-subcontinua`(5). Choose $s$ with $w(H_l)<s<1$, and let $B_l$ be the subcontinuum with $H_l\subseteq B_l$ and $w(B_l)=s$. Then $B_l$ is a proper subcontinuum of $P$ that is contained in $\kappa_l$, and it is a pseudo-arc by {prf:ref}`thm-pseudo-arc-subcontinua`(1). The sequences $(C_i)_{i\in I_l}$ and $(C'_i)_{i\in I_l}$ have the same incidence type in $B_l$: the first and the third members do not depend on the ambient continuum, and the second members are empty, because all the continua $[C_i\cup C_j]$ and $[C_i'\cup C_j']$ with $i,j\in I_l$ are contained in $H_l\neq B_l$. By {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua` there is a homeomorphism $g_l\colon B_l\to B_l$ that extends $f_i$ for all $i\in I_l$.

The continua $B_1,\dots,B_r$ are contained in different composants, so they are disjoint. Their union is not $P$: for $r=1$ this is clear, and for $r\geq2$ it follows since $P$ is connected. Let $p$ be a point outside the union. There are pairwise disjoint open sets $O_l\supseteq B_l$ whose closures do not contain $p$. By {prf:ref}`thm-supported-extension` the homeomorphism $g_l$ has an extension $h_l\in\mathrm{Homeo}(P)$ that is the identity outside $O_l$. The product $h=h_1\cdots h_r$ is the identity on the neighbourhood $P\setminus\bigcup_l\overline{O_l}$ of $p$, and it agrees with $h_l$ on $O_l$. So $h|_{C_i}=f_i$ for all $i$, and (3) holds.
:::

(sec-three-point-criterion)=
## A criterion with three points

A homeomorphism $T\colon A\to A'$ between compact subsets of a pseudo-arc $P$ can only have an extension to $P$ if its restrictions to the finite subsets of $A$ have extensions. We show that it is enough to test the subsets with at most three points if $A$ and $A'$ have only finitely many components. Tests with two points do not suffice.

:::{prf:example} Two points do not suffice
:label: ex-two-points-do-not-suffice

Let $P$ be a pseudo-arc, and let $D$ be a proper nondegenerate subcontinuum of $P$ ({prf:ref}`cor-growing-subcontinua`). By {prf:ref}`thm-composants` the continuum $D$ has infinitely many composants, and they are dense in $D$. Let $a$, $b$, and $c$ be points of three different composants of $D$, and let $c'\neq a$ be a point of the composant of $a$ in $D$. Let

$$
T\colon\{a,b,c\}\to\{a,b,c'\},\qquad T(a)=a,\quad T(b)=b,\quad T(c)=c'.
$$

For every subset $B$ of $\{a,b,c\}$ with at most two points the restriction $T|_B$ extends to a homeomorphism of $P$. Indeed, for two distinct points $x$ and $y$ of $D$ we have $[x,y]\subseteq D\neq P$. So the incidence type of $(x,y)$ in $P$ does not depend on the choice of $x$ and $y$ in $D$, and the claim follows from {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua`.

However, $T$ does not extend to a homeomorphism of $P$, and no homeomorphism of $P$ maps $\{a,b,c\}$ onto $\{a,b,c'\}$. Indeed $[x,y]=D$ for any two distinct points $x$ and $y$ of $\{a,b,c\}$, by {prf:ref}`prop-least-subcontinua`(5). In the same way $[a,b]=D$, but $[a,c']\neq D$. A homeomorphism that maps $\{a,b,c\}$ onto $\{a,b,c'\}$ would map $D$ to each of the sets $[a,b]$ and $[a,c']$.
:::

:::{prf:corollary} Extension criterion with three points
:label: cor-three-point-criterion

Let $P$ be a pseudo-arc, let $A$ and $A'$ be nonempty compact subsets of $P$ with finitely many connected components, and let $T\colon A\to A'$ be a homeomorphism.

1. The map $T$ extends to a homeomorphism of $P$ if and only if, for every set $B\subseteq A$ with at most three points, $T|_B$ extends to a homeomorphism of $P$.
2. Let $A\neq P$ and $A'\neq P$, and let $M\subseteq A$ be a set that contains exactly one point of each component of $A$. If $T|_B$ extends to a homeomorphism of $P$ for every set $B\subseteq M$ with at most three points, then $T$ extends to a homeomorphism of $P$.
:::

:::{prf:proof}
(2) Let $C_1,\dots,C_m$ be the components of $A$, and let $x_i$ be the point of $M\cap C_i$. The components of $A'$ are the sets $C'_i=T(C_i)$. Let $x'_i=T(x_i)$. By {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua` it is enough to show that $(C_1,\dots,C_m)$ and $(C_1',\dots,C'_m)$ have the same incidence type. Clearly $C_i$ has only one point if and only if $C'_i$ has only one point. Since $A\neq P$ and $A'\neq P$, no $C_i$ and no $C_i'$ is equal to $P$.

Let $i\neq j$. A homeomorphism of $P$ that extends the restriction of $T$ to $\{x_i,x_j\}$ maps $[x_i,x_j]$ onto $[x'_i,x'_j]$. So $[x_i,x_j]=P$ if and only if $[x'_i,x'_j]=P$. By {prf:ref}`prop-least-subcontinua`(3) this means that $[C_i\cup C_j]=P$ if and only if $[C'_i\cup C'_j]=P$. Let also $k\notin\{i,j\}$. A homeomorphism that extends the restriction of $T$ to $\{x_i,x_j,x_k\}$ shows that $x_k\in[x_i,x_j]$ if and only if $x'_k\in[x'_i,x'_j]$. By {prf:ref}`prop-least-subcontinua`(2) and (3) this means that $C_k\subseteq[C_i\cup C_j]$ if and only if $C'_k\subseteq[C'_i\cup C'_j]$. If $k\in\{i,j\}$, both inclusions hold. Finally, $C_k\subseteq[C_i\cup C_i]=C_i$ if and only if $k=i$, and the same is true for $C'_k$ and $C'_i$.

(1) Only one direction needs a proof. Let the restrictions of $T$ to the sets with at most three points have extensions. By (2) we may assume that $A=P$ or $A'=P$. Suppose that $A=P$ and $A'\neq P$. Then $A'$ is a proper subcontinuum of $P$. Let $x$ and $y$ be points of different composants of $P$ ({prf:ref}`thm-composants`). Then $[x,y]=P$ and $[T(x),T(y)]\subseteq A'\neq P$, so the restriction of $T$ to $\{x,y\}$ has no extension, a contradiction. If $A'=P$ and $A\neq P$, the same argument applies to $T^{-1}$. So $A=A'=P$, and $T$ is a homeomorphism of $P$.
:::

If $A$ has at most two components, then no condition on three points occurs in the proof, and it is enough to test the sets $B$ with at most two points. By {prf:ref}`ex-two-points-do-not-suffice` this is not true for sets $A$ with three components. If $A$ has $n\geq4$ components, then every set of at most three points of $A$ is contained in a set of $n-1$ points of $A$. So in this case it is also enough to test the sets with $n-1$ points.

(sec-number-of-orbits-on-finite-sets)=
## The number of orbits on finite sets

The incidence types of sequences of points correspond to systems of nested sets. We use them to count the orbits.

:::{prf:definition} Hierarchies
:label: def-hierarchy-on-a-finite-set

Let $N$ be a finite nonempty set. A *hierarchy* on $N$ is a set $\mathcal{H}$ of subsets of $N$ with the following properties: every member of $\mathcal{H}$ has at least two elements; if $N$ has at least two elements, then $N\in\mathcal{H}$; and any two members of $\mathcal{H}$ are disjoint, or one of them contains the other. Hierarchies $\mathcal{H}$ on $N$ and $\mathcal{H}'$ on $N'$ are *isomorphic* if there is a bijection $\sigma\colon N\to N'$ with $\mathcal{H}'=\{\sigma(J):J\in\mathcal{H}\}$. For $n\geq1$ let $h_n$ be the number of the hierarchies on $\{1,\dots,n\}$, and let $t_n$ be the number of their isomorphism classes.
:::

For example $h_1=t_1=1$ and $h_2=t_2=1$. On $\{1,2,3\}$ there are four hierarchies, $\{\{1,2,3\}\}$ and $\{\{1,2,3\},J\}$ for the three sets $J$ with two elements. So $h_3=4$ and $t_3=2$.

:::{prf:theorem} The number of orbits on finite sets
:label: thm-number-of-orbits-on-finite-sets

Let $P$ be a pseudo-arc and $n\geq2$. For a sequence $x=(x_1,\dots,x_n)$ of distinct points of $P$ let $\mathcal{H}(x)$ be the set of all $J\subseteq\{1,\dots,n\}$ with at least two elements such that $J=\{k:x_k\in D\}$ for some subcontinuum $D$ of $P$. Let $e(x)=1$ if $[\{x_1,\dots,x_n\}]=P$, and $e(x)=0$ otherwise.

1. The set $\mathcal{H}(x)$ is a hierarchy on $\{1,\dots,n\}$. Every pair of a hierarchy on $\{1,\dots,n\}$ and an element of $\{0,1\}$ is equal to $(\mathcal{H}(x),e(x))$ for some $x$. For two sequences $x$ and $y$ of $n$ distinct points there is a homeomorphism $h\colon P\to P$ with $h(x_i)=y_i$ for all $i$ if and only if $\mathcal{H}(x)=\mathcal{H}(y)$ and $e(x)=e(y)$.
2. The group $\mathrm{Homeo}(P)$ has $2h_n$ orbits on the set of the sequences of $n$ distinct points of $P$, it has $2t_n$ orbits on the set $[P]^n$ of the subsets of $P$ with $n$ points, and it has $1+2(t_2+\dots+t_n)$ orbits on the set $F_n(P)$ of the nonempty subsets with at most $n$ points.
3. The formal power series $H(z)=\sum_{k\geq1}h_k\frac{z^k}{k!}$ and $T(z)=\sum_{k\geq1}t_kz^k$ satisfy

   $$
   e^{H(z)}=1-z+2H(z)\qquad\text{and}\qquad\prod_{k\geq1}(1-z^k)^{-t_k}=1-z+2T(z).
   $$

   These equations determine the numbers $h_k$ and $t_k$. The numbers $h_1,\dots,h_5$ are $1,1,4,26,236$, and the numbers $t_1,\dots,t_5$ are $1,1,2,5,12$. In particular $\mathrm{Homeo}(P)$ has $2$, $4$, $10$, and $24$ orbits on $[P]^2$, $[P]^3$, $[P]^4$, and $[P]^5$, and it has $3$, $7$, $17$, and $41$ orbits on $F_2(P)$, $F_3(P)$, $F_4(P)$, and $F_5(P)$.
:::

:::{prf:proof}
For a sequence $x=(x_i)_{i\in N}$ of distinct points and a subcontinuum $D$ of $P$ let $I_x(D)=\{k\in N:x_k\in D\}$.

(1) The set $\{1,\dots,n\}=I_x(P)$ belongs to $\mathcal{H}(x)$. If $I_x(D)$ and $I_x(D')$ have a common element, then $D$ and $D'$ meet, so they are comparable by {prf:ref}`prop-hereditarily-indecomposable`(1), and so are $I_x(D)$ and $I_x(D')$. Hence $\mathcal{H}(x)$ is a hierarchy. A homeomorphism $h$ of $P$ permutes the subcontinua of $P$, so $\mathcal{H}$ and $e$ take the same values at $x$ and at $(h(x_1),\dots,h(x_n))$.

Let $\mathcal{H}(x)=\mathcal{H}(y)$ and $e(x)=e(y)$. We show that $x$ and $y$ have the same incidence type, so that {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua` gives $h$. Let $i\neq j$. Every subcontinuum that contains $x_i$ and $x_j$ contains $[x_i,x_j]$. So $I_x([x_i,x_j])$ is the smallest member of $\mathcal{H}(x)$ that contains $i$ and $j$, and the set $\{k:x_k\in[x_i,x_j]\}$ is determined by $\mathcal{H}(x)$. Moreover $[x_i,x_j]=P$ if and only if $I_x([x_i,x_j])=\{1,\dots,n\}$ and $e(x)=1$. So the incidence type of $x$ is determined by $\mathcal{H}(x)$ and $e(x)$.

It remains to realise all pairs. *Claim. Let $D$ be a pseudo-arc and $\mathcal{H}$ a hierarchy on a finite set $N$ with at least two elements. There is a sequence $x=(x_i)_{i\in N}$ of distinct points of $D$ with $[\{x_i:i\in N\}]=D$ such that the sets $I_x(F)$ with at least two elements, for the subcontinua $F$ of $D$, are exactly the members of $\mathcal{H}$.* We use induction on the number of elements of $N$. Let $J_1,\dots,J_r$ be the maximal elements of $\mathcal{H}\setminus\{N\}$ and the sets $\{i\}$ for those $i\in N$ that belong to no member of $\mathcal{H}\setminus\{N\}$. These sets form a partition of $N$, and $r\geq2$. Let $\kappa_1,\dots,\kappa_r$ be different composants of $D$ ({prf:ref}`thm-composants`(2)). If $J_l=\{i\}$, let $x_i$ be any point of $\kappa_l$. If $J_l$ has at least two elements, choose a proper subcontinuum $E_l$ of $D$ with at least two points that is contained in $\kappa_l$, for example one that contains two given points of $\kappa_l$. The set $\mathcal{H}_l=\{J\in\mathcal{H}:J\subseteq J_l\}$ is a hierarchy on $J_l$, and $J_l$ has fewer elements than $N$. Since $E_l$ is a pseudo-arc ({prf:ref}`thm-pseudo-arc-subcontinua`(1)), the induction hypothesis gives points $x_i\in E_l$ for $i\in J_l$ with the properties of the claim for $E_l$ and $\mathcal{H}_l$.

Let $F$ be a subcontinuum of $D$ such that $I_x(F)$ has at least two elements. If $F=D$, then $I_x(F)=N$. Otherwise $F$ is contained in one composant $\kappa_l$ of $D$. So $I_x(F)\subseteq J_l$, and $J_l$ has at least two elements. The continua $F$ and $E_l$ meet. If $F\subseteq E_l$, then $I_x(F)\in\mathcal{H}_l$. If $E_l\subseteq F$, then $I_x(F)=J_l\in\mathcal{H}$. In particular no proper subcontinuum of $D$ contains all points $x_i$, because $J_l\neq N$. Conversely, every member of $\mathcal{H}$ is $N=I_x(D)$ or a member of some $\mathcal{H}_l$, and hence of the form $I_x(F)$. This proves the claim.

Let $\mathcal{H}$ be a hierarchy on $\{1,\dots,n\}$. The claim for $D=P$ gives a sequence $x$ with $\mathcal{H}(x)=\mathcal{H}$ and $e(x)=1$. Let $D$ be a proper nondegenerate subcontinuum of $P$ ({prf:ref}`cor-growing-subcontinua`). It is a pseudo-arc, and the claim gives a sequence $x$ in $D$ with $[\{x_1,\dots,x_n\}]=D$. So $e(x)=0$. If $F$ is a subcontinuum of $P$ such that $I_x(F)$ has at least two elements, then $F$ meets $D$. Hence $F\subseteq D$ and $I_x(F)\in\mathcal{H}$, or $D\subseteq F$ and $I_x(F)=\{1,\dots,n\}\in\mathcal{H}$. So $\mathcal{H}(x)=\mathcal{H}$.

(2) The first number follows from (1). Two sequences $x$ and $y$ of distinct points have the property that some homeomorphism maps $\{x_1,\dots,x_n\}$ onto $\{y_1,\dots,y_n\}$ if and only if, for some permutation $\sigma$ of $\{1,\dots,n\}$, there is a homeomorphism that maps $x_i$ to $y_{\sigma(i)}$ for all $i$. By (1) this holds if and only if $e(x)=e(y)$ and $\mathcal{H}(x)$ and $\mathcal{H}(y)$ are isomorphic. So there are $2t_n$ orbits on $[P]^n$. The set $F_n(P)$ is the disjoint union of the invariant sets $[P]^k$ with $1\leq k\leq n$, and there is one orbit on $[P]^1$ by {prf:ref}`thm-pseudo-arc-homogeneous`(1).

(3) Let $N$ have at least two elements. For a hierarchy $\mathcal{H}$ on $N$ let $J_1,\dots,J_r$ and $\mathcal{H}_l=\{J\in\mathcal{H}:J\subseteq J_l\}$ be as in the proof of (1), where $\mathcal{H}_l=\emptyset$ if $J_l$ has only one element. Then $\mathcal{H}=\{N\}\cup\mathcal{H}_1\cup\dots\cup\mathcal{H}_r$. In this way the hierarchies on $N$ correspond bijectively to the partitions of $N$ into at least two sets together with a hierarchy on each of these sets. The coefficient of $z^k/k!$ in $e^{H(z)}$ is, for $k\geq1$, the number of the partitions of $\{1,\dots,k\}$ together with a hierarchy on each of the sets. The partitions into one set contribute $H(z)$, and the other ones contribute $H(z)-z$, since $k\geq2$ for them and $h_1=1$. So $e^{H(z)}=1+H(z)+(H(z)-z)$.

The isomorphism class of $\mathcal{H}$ corresponds to the multiset of the isomorphism classes of $\mathcal{H}_1,\dots,\mathcal{H}_r$. So for $k\geq2$ the number $t_k$ is the number of the finite multisets with at least two elements of isomorphism classes of hierarchies for which the numbers of points have the sum $k$. The coefficient of $z^k$ in $\prod_{k\geq1}(1-z^k)^{-t_k}$ is the number of all such multisets with the sum $k$, the empty one for $k=0$. The multisets with one element contribute $T(z)$, and the others contribute $T(z)-z$. This is the second equation.

In both equations the coefficients of index $k\geq2$ have the form $a+(\text{an expression in the numbers of smaller index})=2a$, where $a$ is $h_k/k!$ or $t_k$. So they determine the numbers recursively. For example, we sort the partitions of a set with $k$ elements into at least two sets by the sizes of these sets and obtain

$$
\begin{aligned}
h_3&=3h_2+1=4,\\
h_4&=4h_3+3h_2^2+6h_2+1=26,\\
h_5&=5h_4+10h_3h_2+10h_3+15h_2^2+10h_2+1=236.
\end{aligned}
$$

In the same way

$$
\begin{aligned}
t_3&=t_2+1=2,\\
t_4&=t_3+\tfrac12t_2(t_2+1)+t_2+1=5,\\
t_5&=t_4+t_3t_2+t_3+\tfrac12t_2(t_2+1)+t_2+1=12.
\end{aligned}
$$

The remaining numbers follow from (2).
:::

The two orbits on $[P]^2$ consist of the pairs of points in different composants and of the pairs in one composant. The four orbits on $[P]^3$ are as follows. Three points can lie in three different composants of $P$, or exactly two of them can lie in the same composant of $P$. If all three lie in one composant of $P$, let $D$ be the least subcontinuum that contains them. Then they lie in three or in exactly two different composants of $D$.

(sec-compact-sets-with-finitely-many-components)=
## Spaces of compact sets with finitely many components

:::{prf:definition} Compact sets with $m$ components
:label: def-compact-sets-with-m-components

Let $X$ be a compact metrizable space and $m\geq1$. The space $\mathcal{K}_m(X)$ is the set of the compact subsets of $X$ with exactly $m$ connected components, as a subspace of the space $\mathcal{K}(X)$ of the nonempty compact subsets of $X$ with the Vietoris topology.
:::

So $\mathcal{K}_1(X)$ is the space $\mathcal{C}(X)$ of the subcontinua, and $[X]^m$ is the subspace of the sets in $\mathcal{K}_m(X)$ with $m$ points ({prf:ref}`def-finite-subset-hyperspaces`).

:::{prf:proposition} Local enumeration of the components
:label: prop-local-enumeration-of-components

Let $X$ be a compact metrizable space and $m\geq1$.

1. The set of the nonempty compact subsets of $X$ with at most $m$ components is closed in $\mathcal{K}(X)$. So $\mathcal{K}_m(X)$ is locally closed in the compact metrizable space $\mathcal{K}(X)$, and it is a Polish space.
2. There are countably many open subsets of $\mathcal{K}_m(X)$ that cover $\mathcal{K}_m(X)$ such that on each of them, $W$, there are continuous maps $c_1,\dots,c_m\colon W\to\mathcal{C}(X)$ with the property that $c_1(A),\dots,c_m(A)$ are the components of $A$, in some order and without repetition, for all $A\in W$.
:::

:::{prf:proof}
Let $A$ be a compact subset of $X$ with at least $m$ components. Then $A$ is the union of $m$ disjoint nonempty closed sets, by {prf:ref}`cor-clopen-neighbourhoods-components` applied repeatedly, and we can take the components of $A$ for these sets if there are exactly $m$. Choose pairwise disjoint open sets $U_1,\dots,U_m$ of $X$ that contain these closed sets, and let

$$
W'=\{B\in\mathcal{K}(X):B\subseteq U_1\cup\dots\cup U_m\text{ and }B\cap U_i\neq\emptyset\text{ for }1\leq i\leq m\}.
$$

This is an open subset of $\mathcal{K}(X)$ that contains $A$. If $B\in W'$, then $B$ is the union of the disjoint nonempty sets $B\cap U_i$, which are open and closed in $B$. So $B$ has at least $m$ components. Hence the sets with at least $m$ components form an open subset of $\mathcal{K}(X)$. This holds for all $m$, and the first assertion of (1) follows. The set $\mathcal{K}_m(X)$ is the intersection of an open and a closed set. So it is $G_\delta$ in the compact metrizable space $\mathcal{K}(X)$ ({prf:ref}`thm-hausdorff-vietoris`), and it is Polish by {prf:ref}`thm-gdelta-polish`.

(2) Let $A$ have exactly $m$ components, and let $W'$ be as above and $W=W'\cap\mathcal{K}_m(X)$. For $B\in W$ every set $c_i(B)=B\cap U_i$ is a nonempty union of components of $B$, and there are $m$ of these sets and $m$ components. So $c_1(B),\dots,c_m(B)$ are the components of $B$. The map $c_i$ is continuous: for an open set $V\subseteq X$ and $B\in W$ we have $c_i(B)\subseteq V$ if and only if $B\subseteq(V\cap U_i)\cup\bigcup_{j\neq i}U_j$, and $c_i(B)\cap V\neq\emptyset$ if and only if $B\cap(V\cap U_i)\neq\emptyset$. Since $\mathcal{K}_m(X)$ has a countable base, countably many of the sets $W$ cover it.
:::

:::{prf:lemma} Incidence types in the Borel hierarchy
:label: lem-incidence-types-in-the-borel-hierarchy

Let $X$ be a hereditarily indecomposable continuum and $m\geq1$. Let $Q_m\subseteq\mathcal{C}(X)^m$ be the set of the sequences $(C_1,\dots,C_m)$ of pairwise disjoint subcontinua of $X$. This set is open in $\mathcal{C}(X)^m$. For all sets $S\subseteq\{1,\dots,m\}$, $T\subseteq\{1,\dots,m\}^2$, and $R\subseteq\{1,\dots,m\}^3$ the set of the $\gamma\in Q_m$ whose incidence type in $X$ is $(S,T,R)$ is $\boldsymbol{\Delta}^0_3$ in $Q_m$.
:::

:::{prf:proof}
Let $d_H$ be the Hausdorff metric on $\mathcal{C}(X)$. Two subcontinua $C$ and $E$ are disjoint if and only if $\min_{z\in C}d(z,E)>0$, and this is an open condition. The set of the subcontinua with only one point is closed. For $C,E\in\mathcal{C}(X)$ we have $[C\cup E]\neq X$ if and only if, for some $r\geq1$, there is $D\in\mathcal{C}(X)$ with $C\cup E\subseteq D$ and $d_H(D,X)\geq1/r$. For $C,E,F\in\mathcal{C}(X)$ we have $F\not\subseteq[C\cup E]$ if and only if, for some $r\geq1$, there is $D\in\mathcal{C}(X)$ with $C\cup E\subseteq D$ and $\max_{z\in F}d(z,D)\geq1/r$. For fixed $r$ these conditions define the projections of compact subsets of $\mathcal{C}(X)^3$ and $\mathcal{C}(X)^4$ along the coordinate $D$, and the projections are compact. So the sets $\{(C,E):[C\cup E]=X\}$ and $\{(C,E,F):F\subseteq[C\cup E]\}$ are $G_\delta$. Hence the set of the $\gamma\in Q_m$ with a given incidence type is a finite intersection of closed sets, $G_\delta$ sets, and complements of such sets. All of them are $\boldsymbol{\Delta}^0_3$, and the claim follows from {prf:ref}`prop-hierarchy-closure`.
:::

(sec-borel-class-of-the-orbit-relation)=
## The Borel class of the orbit equivalence relation

By {prf:ref}`cor-finitely-many-orbits-pseudo-arc` the orbit equivalence relation of $\mathrm{Homeo}(P)$ on $\mathcal{K}_m(P)$ has only finitely many classes. So it is of no interest from the point of view of Borel reducibility. Its position in the Borel hierarchy can be determined.

:::{prf:theorem} Borel class of the orbit equivalence relation
:label: thm-borel-class-of-the-orbit-relation

Let $P$ be a pseudo-arc and $G=\mathrm{Homeo}(P)$.

1. For every $m\geq1$ the relation $E^{\mathcal{K}_m(P)}_G$ has finitely many classes, and it is a $\boldsymbol{\Delta}^0_3$ subset of $\mathcal{K}_m(P)\times\mathcal{K}_m(P)$. For $m=1$ it is $\boldsymbol{\Delta}^0_2$, and its classes are the set of the subcontinua with one point, the set of the proper nondegenerate subcontinua, and $\{P\}$.
2. For $m\geq2$ the relation $E^{\mathcal{K}_m(P)}_G$ and its restriction $E^{[P]^m}_G$ are neither $\boldsymbol{\Sigma}^0_2$ nor $\boldsymbol{\Pi}^0_2$.
3. For $n\geq1$ the relation $E^{F_n(P)}_G$ is $\boldsymbol{\Delta}^0_3$. For $n\geq2$ it is neither $\boldsymbol{\Sigma}^0_2$ nor $\boldsymbol{\Pi}^0_2$.
:::

:::{prf:proof}
(1) There are finitely many classes by {prf:ref}`cor-finitely-many-orbits-pseudo-arc`(2). Let $Q_m$ be the set of the sequences of $m$ pairwise disjoint subcontinua of $P$, and for $\gamma\in Q_m$ let $\tau(\gamma)$ be its incidence type in $P$. By {prf:ref}`lem-incidence-types-in-the-borel-hierarchy`, for every incidence type $\tau_0$, the set $\{\gamma\in Q_m:\tau(\gamma)=\tau_0\}$ is $\boldsymbol{\Delta}^0_3$ in $Q_m$.

Let $W$ and $W'$ be open sets as in {prf:ref}`prop-local-enumeration-of-components`(2), with continuous enumerations $c=(c_1,\dots,c_m)\colon W\to Q_m$ and $c'\colon W'\to Q_m$ of the components. For a permutation $\sigma$ of $\{1,\dots,m\}$ and $\gamma=(C_1,\dots,C_m)$ let $\gamma^\sigma=(C_{\sigma(1)},\dots,C_{\sigma(m)})$. By {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua`, and since two subcontinua of $P$ are homeomorphic if both or neither of them have only one point, $A\in W$ and $A'\in W'$ are in the same orbit if and only if there is $\sigma$ with $\tau(c(A))=\tau(c'(A')^\sigma)$. So the restriction of $E=E^{\mathcal{K}_m(P)}_G$ to $W\times W'$ is a finite union of sets of the form

$$
\{A\in W:\tau(c(A))=\tau_0\}\times\{A'\in W':\tau(c'(A')^\sigma)=\tau_0\}.
$$

It is $\boldsymbol{\Delta}^0_3$ in $W\times W'$ by {prf:ref}`prop-hierarchy-closure`. The set $W\times W'$ is open in $\mathcal{K}_m(P)^2$, so $E\cap(W\times W')$ and $(W\times W')\setminus E$ are $\boldsymbol{\Sigma}^0_3$ in $\mathcal{K}_m(P)^2$. Countably many of the sets $W\times W'$ cover $\mathcal{K}_m(P)^2$. So $E$ and its complement are $\boldsymbol{\Sigma}^0_3$.

Let $m=1$. A subcontinuum $C$ of $P$ has the incidence type with $S=\{1\}$ or $S=\emptyset$, $T=\{(1,1)\}$ if $C=P$ and $T=\emptyset$ otherwise, and $R=\{(1,1,1)\}$. This gives the three classes. The first and the third are closed, so each of them is $\boldsymbol{\Delta}^0_2$, and so is $E$.

(2) The set $[P]^m$ is invariant, so it is enough to consider $E^{[P]^m}_G$. Choose points $x,z_1,\dots,z_{m-2}$ in pairwise different composants of $P$. Let $\kappa$ be the composant of $x$, let $\kappa_i$ be the composant of $z_i$, and let

$$
B=P\setminus(\{x\}\cup\kappa_1\cup\dots\cup\kappa_{m-2}).
$$

By {prf:ref}`thm-composants`(1) every composant of $P$ is the union of a sequence of proper subcontinua, which are closed and nowhere dense ({prf:ref}`prop-indecomposable-interior`). So $B$ is $G_\delta$ in $P$ and comeagre, and by {prf:ref}`thm-baire-category` it is dense in $P$. It is a Polish space ({prf:ref}`thm-gdelta-polish`). Let $K=B\cap\kappa=\kappa\setminus\{x\}$. Since $\kappa$ is dense in $P$ and $P$ has no isolated points, $K$ is dense in $P$, and hence in $B$. On the other hand, $K$ is meagre in $B$: if $F$ is a closed nowhere dense subset of $P$, then $F\cap B$ is closed in $B$, and it has no interior point in $B$, since $B$ is dense in $P$.

The map $\varphi\colon B\to[P]^m$, $\varphi(y)=\{x,y,z_1,\dots,z_{m-2}\}$, is continuous ({prf:ref}`prop-vietoris-maps`(4)). If $y\in B\setminus K$, then the points of $\varphi(y)$ are in different composants of $P$, so $[u,v]=P$ for any two distinct points $u$ and $v$ of $\varphi(y)$. If $y\in K$, then $[x,y]\neq P$, and $[x,y]\subseteq\kappa$ contains none of the points $z_i$, while $[u,v]=P$ for all other pairs of distinct points $u$ and $v$ of $\varphi(y)$. So the incidence type of $(x,y,z_1,\dots,z_{m-2})$ takes one value for $y\in K$ and one value for $y\in B\setminus K$. By {prf:ref}`thm-orbits-of-finite-sequences-of-subcontinua` the sets $\varphi(y)$ with $y\in K$ lie in one orbit, and so do the sets $\varphi(y)$ with $y\in B\setminus K$. The two orbits are different, because the number of the pairs $\{u,v\}\subseteq\varphi(y)$ with $[u,v]\neq P$ is $1$ in the first case and $0$ in the second case.

Choose $y_0\in K$ and $y_1\in B\setminus K$. Then

$$
K=\{y\in B:\varphi(y)\mathrel{E}\varphi(y_0)\}\qquad\text{and}\qquad B\setminus K=\{y\in B:\varphi(y)\mathrel{E}\varphi(y_1)\}
$$

for $E=E^{[P]^m}_G$. If $E$ were $\boldsymbol{\Pi}^0_2$, the first equation would show that $K$ is $G_\delta$ in $B$. If $E$ were $\boldsymbol{\Sigma}^0_2$, the second equation would show the same. But a dense $G_\delta$ set is comeagre ({prf:ref}`prop-comeagre`(2)), and $K$ is meagre in the nonempty Polish space $B$. This contradicts {prf:ref}`thm-baire-category`.

(3) The sets $F_k(P)$ are closed in $\mathcal{K}(P)$, as images of the compact spaces $P^k$ ({prf:ref}`prop-vietoris-maps`(4)). So $L_k=[P]^k\times[P]^k$ is the difference of two closed subsets of $F_n(P)^2$ for $k\leq n$, and $E'=E^{F_n(P)}_G$ is the union of the sets $E^{[P]^k}_G\subseteq L_k$. By (1) the set $E^{[P]^k}_G$ is $\boldsymbol{\Delta}^0_3$ in $L_k$. A $\boldsymbol{\Sigma}^0_3$ set of a subspace is the intersection of the subspace with a $\boldsymbol{\Sigma}^0_3$ set of the whole space. Since $L_k$ is $\boldsymbol{\Delta}^0_2$ in $F_n(P)^2$, both $E^{[P]^k}_G$ and $L_k\setminus E^{[P]^k}_G$ are $\boldsymbol{\Sigma}^0_3$ in $F_n(P)^2$. The complement of $E'$ is the union of the sets $L_k\setminus E^{[P]^k}_G$ and of the sets $[P]^k\times[P]^l$ with $k\neq l$. So $E'$ is $\boldsymbol{\Delta}^0_3$. For $n\geq2$ the restriction of $E'$ to $[P]^2$ is neither $\boldsymbol{\Sigma}^0_2$ nor $\boldsymbol{\Pi}^0_2$ by (2), and so neither is $E'$.
:::

(sec-composants-and-e1)=
## Composants and $E_1$

The relation of lying in the same composant of a hereditarily indecomposable continuum is the union of an increasing sequence of closed equivalence relations, whose classes are the subcontinua of a fixed size. We show that this relation is not essentially countable. This follows from a general fact on such unions.

:::{prf:lemma} Increasing unions of closed relations
:label: lem-increasing-unions-of-closed-relations

Let $X$ be a nonempty Polish space, and let ${\sim_0}\subseteq{\sim_1}\subseteq{\sim_2}\subseteq\cdots$ be equivalence relations on $X$ with the union $\sim$ that have the following properties for all $n\geq0$:

1. $\sim_n$ is closed in $X\times X$;
2. for every open set $U\subseteq X$ the set of the points $x\in X$ with $x\sim_nu$ for some $u\in U$ is open;
3. for every $x\in X$ the $\sim_n$-class of $x$ is nowhere dense in the $\sim_{n+1}$-class of $x$.

Let $F$ be a countable Borel equivalence relation on a standard Borel space $Y$, and let $f\colon X\to Y$ be a Borel map such that $x\sim y$ implies $f(x)\mathrel{F}f(y)$. Then there are $x,y\in X$ with $f(x)=f(y)$ and $x\not\sim y$. In particular $\sim$ is not essentially countable.
:::

:::{prf:proof}
We write $[x]_n$ for the $\sim_n$-class of $x$. It is closed in $X$, so it is a Polish space. We may assume that $Y$ is a Polish space.

*Step 1. If $A\subseteq X$ is comeagre, then for comeagre many $x\in X$ the set $A\cap[x]_n$ is comeagre in $[x]_n$ for every $n$.* It is enough to treat one $n$ and a dense open set $A$. For $B\subseteq X$ let $B^*$ be the set of the points $x$ with $x\sim_nb$ for some $b\in B$. Let $V$ be a member of a countable base of $X$. The sets $V^*$ and $(A\cap V)^*$ are open by (2). Let $U$ be a nonempty open subset of $V^*$. Then $U^*\cap V$ is open and not empty, so it contains a point $a\in A$. Hence $U$ contains a point $u$ with $u\sim_na$, and $u\in(A\cap V)^*$. This shows that $(A\cap V)^*$ is dense in $V^*$, and $V^*\setminus(A\cap V)^*$ is nowhere dense. Let $x$ be a point outside the union of these countably many nowhere dense sets. If $V\cap[x]_n\neq\emptyset$, then $x\in V^*$, so $x\in(A\cap V)^*$, and $A\cap V\cap[x]_n\neq\emptyset$. So the open subset $A\cap[x]_n$ of $[x]_n$ is dense in $[x]_n$.

*Step 2. Every comeagre set $A\subseteq X$ contains a comeagre set $A_\infty$ such that $A_\infty\cap[x]_n$ is comeagre in $[x]_n$ for all $x\in A_\infty$ and all $n$.* Let $A_0=A$, and let $A_{k+1}$ be the set of the $x\in A_k$ such that $A_k\cap[x]_n$ is comeagre in $[x]_n$ for every $n$. By Step 1 and induction all $A_k$ are comeagre. Let $A_\infty=\bigcap_kA_k$. For $x\in A_\infty$ every set $A_k\cap[x]_n$ is comeagre in $[x]_n$, and so is their intersection.

*Step 3. The function $f$ is locally constant on most classes.* For every member $V$ of a countable base of $Y$ there is an open set $O_V\subseteq X$ such that $f^{-1}(V)$ and $O_V$ differ by a meagre set ({prf:ref}`prop-baire-property`(1)). So there is a dense $G_\delta$ set $C\subseteq X$ with $f^{-1}(V)\cap C=O_V\cap C$ for all $V$, and $f|_C$ is continuous. Let $L_n$ be the set of the $y\in C$ for which there is an open set $V\subseteq X$ with $y\in V$ such that $f$ is constant on $V\cap C\cap[y]_n$. We show that $L_n$ is comeagre in $X$.

First let $x\in X$ be a point such that $C\cap[x]_n$ is comeagre in $[x]_n$. The set $C\cap[x]_n$ is a $G_\delta$ set in $[x]_n$, so it is a Polish space ({prf:ref}`thm-gdelta-polish`). The continuous map $f$ takes only countably many values on it, because $f(y)\mathrel{F}f(x)$ for $y\in[x]_n$. So $C\cap[x]_n$ is the union of countably many relatively closed sets on each of which $f$ is constant. By {prf:ref}`thm-baire-category`, applied to the open subsets of $C\cap[x]_n$, the union of their relative interiors is dense in $C\cap[x]_n$. This union is contained in $L_n$. A dense open subset of the comeagre subset $C\cap[x]_n$ of $[x]_n$ is comeagre in $[x]_n$. Hence $L_n\cap[x]_n$ is comeagre in $[x]_n$.

A point $y\in C$ does not belong to $L_n$ if and only if, for every member $V$ of a countable base of $X$ with $y\in V$, there is $z\in V\cap C$ with $y\sim_nz$ and $f(z)\neq f(y)$. So $C\setminus L_n$ is the intersection of countably many analytic sets. It is analytic, and it has the Baire property ({prf:ref}`def-baire-property`). Suppose that $C\setminus L_n$ is not meagre. Then there is a nonempty open set $O\subseteq X$ such that $L_n\cap O$ is meagre. By Step 1, applied to the comeagre sets $C$ and $X\setminus(L_n\cap O)$, there is a point $x\in O$ such that $C\cap[x]_n$ and $[x]_n\setminus(L_n\cap O)$ are comeagre in $[x]_n$. So $L_n\cap[x]_n$ is comeagre in $[x]_n$, and its intersection with the nonempty open subset $O\cap[x]_n$ of $[x]_n$ is meagre in $[x]_n$. This contradicts {prf:ref}`thm-baire-category`.

*Step 4. Construction of $x$ and $y$.* Let $A_\infty$ be the set that Step 2 gives for the comeagre set $A=C\cap\bigcap_nL_n$. Let $C=\bigcap_{n\geq1}O_n$ with open sets $O_n\subseteq X$, and fix a complete metric that defines the topology of $X$. We construct points $y_0,y_1,\dots$ of $A_\infty$ and open sets $V_0,V_1,\dots$ with $y_n\in V_n$ such that, for all $n\geq0$,

$$
y_{n+1}\sim_{n+1}y_n,\qquad f(y_{n+1})=f(y_n),\qquad\overline{V_{n+1}}\subseteq(V_n\cap O_{n+1})\setminus[y_0]_n,
$$

and the diameter of $V_n$ is at most $2^{-n}$. Let $y_0$ be any point of $A_\infty$, and let $V_0$ be a small ball with the centre $y_0$. Suppose that $y_0,\dots,y_n$ and $V_0,\dots,V_n$ have been found. Then $y_n\sim_ny_0$. Since $y_n\in L_{n+1}$, there is an open set $V$ with $y_n\in V\subseteq V_n$ such that $f$ is constant on $V\cap C\cap[y_n]_{n+1}$. The set $V\cap[y_n]_{n+1}$ is open in $[y_n]_{n+1}$ and not empty, $[y_n]_n$ is closed and nowhere dense in $[y_n]_{n+1}$ by (1) and (3), and $A_\infty\cap[y_n]_{n+1}$ is comeagre in $[y_n]_{n+1}$. So there is a point $y_{n+1}\in A_\infty\cap V\cap[y_n]_{n+1}$ with $y_{n+1}\notin[y_n]_n=[y_0]_n$. Then $f(y_{n+1})=f(y_n)$. Since $y_{n+1}$ belongs to the open set $(V_n\cap O_{n+1})\setminus[y_0]_n$, there is a set $V_{n+1}$ as required.

The sequence $(y_n)$ converges to a point $y$, which belongs to $\bigcap_n\overline{V_{n+1}}$. So $y\in C$, and $y\notin[y_0]_n$ for every $n$. Hence $y\not\sim y_0$. Since $f|_C$ is continuous, $f(y)=\lim_nf(y_n)=f(y_0)$. So $x=y_0$ and $y$ have the required properties.

If $\sim$ were essentially countable, there would be $F$ and $f$ as in the lemma such that also $f(x)\mathrel{F}f(y)$ implies $x\sim y$. This is impossible for $x$ and $y$ with $f(x)=f(y)$ and $x\not\sim y$.
:::

:::{prf:proposition} The composants and $E_1$
:label: prop-composant-relation-and-e1

Let $X$ be a nondegenerate hereditarily indecomposable continuum, and let $N\subseteq X$ be the union of countably many composants of $X$, where $N=\emptyset$ is allowed. Then $X\setminus N$ is a nonempty Polish space, and the equivalence relation of lying in the same composant of $X$ is, on $X\setminus N$, Borel bireducible with $E_1$.
:::

:::{prf:proof}
By {prf:ref}`thm-composants` the composants of $X$ are $F_\sigma$ sets, they are pairwise disjoint, and there are uncountably many. So $B=X\setminus N$ is a nonempty $G_\delta$ set in $X$, and it is Polish by {prf:ref}`thm-gdelta-polish`. Let $w$ be a normalised Whitney map on $\mathcal{C}(X)$, and let $0<s_0<s_1<\cdots$ be a sequence with the limit $1$. For $x,y\in B$ let $x\sim_ny$ if $D_{s_n}(x)=D_{s_n}(y)$. For $x\in B$ the proper subcontinuum $D_{s_n}(x)$ is contained in the composant of $x$, and hence in $B$. By {prf:ref}`prop-whitney-levels` it is the $\sim_n$-class of $x$, and ${\sim_n}\subseteq{\sim_{n+1}}$. Two points $x,y\in B$ belong to the same composant if and only if a proper subcontinuum $F$ of $X$ contains both. If this is the case and $w(F)\leq s_n$, then $F\subseteq D_{s_n}(x)$, and $x\sim_ny$. So the relation of lying in the same composant is the union $\sim$ of the relations $\sim_n$.

The map $x\mapsto D_{s_n}(x)$ from $B$ to $\mathcal{C}(X)$ is continuous ({prf:ref}`prop-whitney-levels`(3)). So $\sim_n$ is smooth, and $\sim$ is hypersmooth and Borel. By {prf:ref}`prop-hypersmooth-closure`(3) it is Borel reducible to $E_1$.

We check the hypotheses of {prf:ref}`lem-increasing-unions-of-closed-relations` for the space $B$. The relation $\sim_n$ is closed, because $x\mapsto D_{s_n}(x)$ is continuous. Let $U\subseteq X$ be open. The set of the $x\in B$ with $x\sim_nu$ for some $u\in U\cap B$ is $\{x\in B:D_{s_n}(x)\cap U\neq\emptyset\}$, which is open by the continuity of $x\mapsto D_{s_n}(x)$ for the Vietoris topology. Finally, $D_{s_n}(x)$ is a proper subcontinuum of $D_{s_{n+1}}(x)$, which is indecomposable. So it is nowhere dense in $D_{s_{n+1}}(x)$ by {prf:ref}`prop-indecomposable-interior`. By the lemma $\sim$ is not essentially countable. The relation $E_0$ is countable, so $\sim$ is not Borel reducible to $E_0$. By {prf:ref}`thm-kechris-louveau` $E_1$ is Borel reducible to $\sim$.
:::

:::{prf:theorem} Orbits of the homeomorphisms that preserve the composants
:label: thm-orbit-relation-of-composant-preserving-homeomorphisms

Let $P$ be a pseudo-arc, and let $S(P)$ be the group of the homeomorphisms of $P$ that map every composant onto itself, which is the group of the stable homeomorphisms. For every $m\geq1$ the orbit equivalence relation of $S(P)$ on $\mathcal{K}_m(P)$ and its restriction to $[P]^m$ are Borel bireducible with $E_1$.
:::

:::{prf:proof}
By {prf:ref}`thm-composant-preserving-homeomorphisms` the two descriptions of $S(P)$ agree. The set $[P]^m$ is an invariant Borel subset of $\mathcal{K}_m(P)$. So it is enough to show that the relation on $\mathcal{K}_m(P)$ is Borel reducible to $E_1$, and that $E_1$ is Borel reducible to the relation on $[P]^m$.

*Upper bound.* Let $w$ be a normalised Whitney map on $\mathcal{C}(P)$, and let $0<s_0<s_1<\cdots$ be a sequence with the limit $1$. For $C\in\mathcal{C}(P)$ with $w(C)\leq s_j$ let $\lambda_j(C)$ be the subcontinuum of $P$ with $C\subseteq\lambda_j(C)$ and $w(\lambda_j(C))=s_j$. If $w(C)>s_j$, let $\lambda_j(C)=P$. The set $\{C:w(C)\leq s_j\}$ is compact, and on it the graph of $\lambda_j$ is the compact set of the pairs $(C,D)$ with $C\subseteq D$ and $w(D)=s_j$. So $\lambda_j$ is continuous on this set, and $\lambda_j\colon\mathcal{C}(P)\to\mathcal{C}(P)$ is a Borel map. We need the following two facts about proper subcontinua $C$ and $C'$ of $P$. If they are contained in the same composant, then $\lambda_j(C)=\lambda_j(C')$ for all sufficiently large $j$. Indeed, $H=[C\cup C']$ is proper ({prf:ref}`prop-least-subcontinua`(5)), and if $s_j\geq w(H)$, then $\lambda_j(C)=\lambda_j(H)=\lambda_j(C')$. Conversely, if $\lambda_j(C)=\lambda_j(C')\neq P$ for one $j$, then $C$ and $C'$ are contained in the same composant.

Let $\mathcal{T}$ be the finite set of the triples $(S,T,R)$ of sets $S\subseteq\{1,\dots,m\}$, $T\subseteq\{1,\dots,m\}^2$, and $R\subseteq\{1,\dots,m\}^3$. A permutation $\sigma$ of $\{1,\dots,m\}$ acts on sequences by $(C_1,\dots,C_m)^\sigma=(C_{\sigma(1)},\dots,C_{\sigma(m)})$, and on $\mathcal{T}$ by the replacement of the sets $S$, $T$, and $R$ by their inverse images under $\sigma$. For a sequence $\gamma$ of $m$ pairwise disjoint subcontinua of $P$ let $\tau(\gamma)\in\mathcal{T}$ be its incidence type in $P$. Then $\tau(\gamma^\sigma)=\tau(\gamma)^\sigma$. The symmetric group acts in this way on the compact metrizable space $Z=\mathcal{T}\times\mathcal{C}(P)^m$ by homeomorphisms. The orbits are finite, and the saturation of an open set is open. By {prf:ref}`prop-closed-classes-selector` the orbit equivalence relation on $Z$ has a Borel selector. By {prf:ref}`thm-isomorphism-theorem` there is an injective Borel map from $Z$ to $2^{\mathbb{N}}$. The composition is a Borel map $\beta\colon Z\to2^{\mathbb{N}}$ such that $\beta(z)=\beta(z')$ if and only if $z$ and $z'$ are in the same orbit.

For $A\in\mathcal{K}_m(P)$ let $\gamma=(C_1,\dots,C_m)$ be an enumeration of the components of $A$, and let

$$
\Phi(A)=\bigl(\beta(\tau(\gamma),\lambda_j(C_1),\dots,\lambda_j(C_m))\bigr)_{j\geq0}\in(2^{\mathbb{N}})^{\mathbb{N}}.
$$

This does not depend on the enumeration. By {prf:ref}`prop-local-enumeration-of-components`(2) there are countably many open sets that cover $\mathcal{K}_m(P)$ on which the enumeration can be chosen continuously. The incidence type is a Borel function of $\gamma$ by {prf:ref}`lem-incidence-types-in-the-borel-hierarchy`. So $\Phi$ is a Borel map.

Let $h\in S(P)$ and $A'=h(A)$. The components of $A'$ are $h(C_1),\dots,h(C_m)$, and this sequence has the same incidence type as $\gamma$. If $A\neq P$, then $C_i$ and $h(C_i)$ are proper subcontinua in the same composant, so $\lambda_j(C_i)=\lambda_j(h(C_i))$ for all $i$ if $j$ is large. So $\Phi(A)\mathrel{E_1}\Phi(A')$. If $A=P$, then $A'=P$.

Conversely, let $\Phi(A)\mathrel{E_1}\Phi(A')$, and let $\gamma=(C_1,\dots,C_m)$ and $\gamma'=(C'_1,\dots,C'_m)$ be enumerations of the components. Choose $j$ so large that the members of $\Phi(A)$ and $\Phi(A')$ with the index $j$ agree and that $w(C)\leq s_j$ for every component $C\neq P$ of $A$ or $A'$. There is a permutation $\sigma$ with $\tau(\gamma')=\tau(\gamma)^\sigma$ and $\lambda_j(C'_i)=\lambda_j(C_{\sigma(i)})$ for all $i$. We change the enumeration $\gamma$ and assume that $\sigma$ is the identity. If $A=P$ or $A'=P$, then $m=1$ and $(1,1)$ belongs to the second member of the common incidence type, so $A=A'=P$. Otherwise all $C_i$ and $C'_i$ are proper subcontinua, and $\lambda_j(C_i)=\lambda_j(C_i')\neq P$. So $C_i$ and $C_i'$ are contained in the same composant. Either both of them have only one point or both are pseudo-arcs ({prf:ref}`thm-pseudo-arc-subcontinua`(1)), so there are homeomorphisms $f_i\colon C_i\to C'_i$. By {prf:ref}`thm-orbits-within-composants` there is $h\in S(P)$ with $h(C_i)=C'_i$ for all $i$, and $h(A)=A'$. So $\Phi$ is a reduction to $E_1$.

*Lower bound.* Let $z_1,\dots,z_{m-1}$ be points of pairwise different composants $\kappa_1,\dots,\kappa_{m-1}$ of $P$, and let $B=P\setminus(\kappa_1\cup\dots\cup\kappa_{m-1})$. By {prf:ref}`prop-composant-relation-and-e1` it is enough to show that the continuous map $\psi\colon B\to[P]^m$, $\psi(y)=\{y,z_1,\dots,z_{m-1}\}$, is a reduction from the relation of lying in the same composant to the orbit equivalence relation of $S(P)$. Let $y,y'\in B$ belong to the same composant. Both sequences $(y,z_1,\dots,z_{m-1})$ and $(y',z_1,\dots,z_{m-1})$ consist of points in pairwise different composants. So $[u,v]=P$ for any two different members $u$ and $v$ of one of them, and they have the same incidence type. By {prf:ref}`thm-orbits-within-composants` there is $h\in S(P)$ with $h(y)=y'$ and $h(z_i)=z_i$ for all $i$. Conversely, let $h\in S(P)$ with $h(\psi(y))=\psi(y')$. The point $h(z_i)$ belongs to $\psi(y')\cap\kappa_i=\{z_i\}$, so $h(z_i)=z_i$ for all $i$. Hence $h(y)=y'$, and $y$ and $y'$ belong to the same composant.
:::

:::{prf:corollary} No Polish topology on the stable subgroup
:label: cor-stable-subgroup-not-polish

Let $P$ be a pseudo-arc and $m\geq1$. There is no Polish group topology on the stable subgroup $S(P)$ for which the action $S(P)\times\mathcal{K}_m(P)\to\mathcal{K}_m(P)$ is a Borel map. The group $S(P)$ is a Borel subgroup of $\mathrm{Homeo}(P)$, but not a Polish subgroup.
:::

:::{prf:proof}
If the action were Borel for a Polish group topology on $S(P)$, then $\mathcal{K}_m(P)$ would be a Borel $S(P)$-space whose orbit equivalence relation is Borel bireducible with $E_1$ ({prf:ref}`thm-orbit-relation-of-composant-preserving-homeomorphisms`). This contradicts {prf:ref}`thm-e1-orbit`.

By {prf:ref}`thm-stable-homeomorphisms-dense`(2) the set $S(P)$ is $F_\sigma$ in $\mathrm{Homeo}(P)$. Suppose that it is a Polish subgroup. Then it has a Polish group topology whose open sets are Borel in $\mathrm{Homeo}(P)$. By {prf:ref}`thm-lusin-souslin` the identity map is a Borel isomorphism from $S(P)$ with the Borel structure of a subset of $\mathrm{Homeo}(P)$ to $S(P)$ with the Borel structure of this topology. The action of $\mathrm{Homeo}(P)$ on $\mathcal{K}_1(P)$ is continuous, so the action of $S(P)$ on $\mathcal{K}_1(P)$ is a Borel map for the new topology. This contradicts the first part.
:::

The stable subgroup is dense in $\mathrm{Homeo}(P)$ ({prf:ref}`thm-stable-homeomorphisms-dense`(1)). So a dense subgroup of $\mathrm{Homeo}(P)$ can have an orbit equivalence relation that is Borel bireducible with $E_1$ on the same spaces on which $\mathrm{Homeo}(P)$ has only finitely many orbits.

(sec-rigidity-of-translations)=
## Rigidity of translations

In the rest of the page we compare the orbit equivalence relations of different countable subgroups of one compact group. The tool is the following theorem. It says that a Borel map that takes the cosets of a countable dense subgroup $\Lambda$ of a profinite group to the cosets of a countable group $\Gamma$ is, on an open subgroup, a continuous homomorphism up to translations, if $\Lambda$ has property (T). Here $\Lambda$ has property (T) as a group with the discrete topology ({prf:ref}`def-property-t`).

:::{prf:theorem} Rigidity of translations by groups with property (T)
:label: thm-rigidity-of-translations-property-t

Let $U$ be a profinite group with a countable base, let $\lambda$ be its Haar measure with $\lambda(U)=1$, and let $\Lambda$ be a countable dense subgroup of $U$ that has property (T). Let $\Gamma$ be a countable subgroup of a Polish group $L$, and let $\theta\colon U\to L$ be a Borel map such that, for every $g\in\Lambda$, $\theta(gu)\in\Gamma\theta(u)$ for almost every $u\in U$. Then there are an open subgroup $V$ of $U$, a continuous homomorphism $\delta\colon V\to L$, and an element $b\in L$ such that $\delta(V\cap\Lambda)\subseteq\Gamma$ and

$$
\theta(v)\in\Gamma\,\delta(v)\,b\qquad\text{for almost every }v\in V.
$$
:::

:::{prf:proof}
The measure $\lambda$ is also invariant under right translations, by {prf:ref}`prop-unimodular-groups`(2). The action of $\Lambda$ on $U$ by left translations is ergodic for $\lambda$ ({prf:ref}`thm-countable-dense-subgroups-act-ergodically`). So every $\Lambda$-invariant measurable map from $U$ to a Polish space is equal to a constant almost everywhere ({prf:ref}`thm-invariant-functions-of-ergodic-actions`).

*The cocycle.* Let $U_0$ be the set of the $u\in U$ with $\theta(gu)\in\Gamma\theta(u)$ for all $g\in\Lambda$. This is a Borel set with $\lambda(U_0)=1$, and $gU_0=U_0$ for all $g\in\Lambda$. For $g\in\Lambda$ and $u\in U_0$ let $c(g,u)=\theta(gu)\theta(u)^{-1}\in\Gamma$. Then $c(gh,u)=c(g,hu)c(h,u)$ for $g,h\in\Lambda$.

For $a\in U$ let $X_a=\{u\in U_0:ua\in U_0\}$. This is a Borel set that is invariant under $\Lambda$, and $\lambda(X_a)=1$. For $g\in\Lambda$ let

$$
\tau_g\colon X_a\times\Gamma\to X_a\times\Gamma,\qquad \tau_g(u,\gamma)=\bigl(gu,\;c(g,u)\,\gamma\,c(g,ua)^{-1}\bigr).
$$

By the identity for $c$ we have $\tau_{gh}=\tau_g\tau_h$, and $\tau_g$ preserves the product $\nu$ of $\lambda$ and the counting measure of $\Gamma$. So $\pi_a(g)\zeta=\zeta\circ\tau_g^{-1}$ defines a unitary representation $\pi_a$ of the discrete group $\Lambda$ on $L^2(X_a\times\Gamma,\nu)$. Let $\xi_a$ be the indicator function of $X_a\times\{1\}$. It is a unit vector, and $\pi_a(g)\xi_a$ is the indicator function of the set of the points $(gu,c(g,u)c(g,ua)^{-1})$ with $u\in X_a$. Hence

$$
\|\pi_a(g)\xi_a-\xi_a\|^2=2\lambda(\{u\in X_a:c(g,u)\neq c(g,ua)\}).
$$ (eq-displacement-of-the-diagonal)

*Almost invariance.* By {prf:ref}`prop-kazhdan-pair`(1) there are a finite set $Q\subseteq\Lambda$ and an $\varepsilon>0$ such that $(Q,\varepsilon)$ is a Kazhdan pair for $\Lambda$. For $g\in Q$ and $\gamma\in\Gamma$ let $B_{g,\gamma}=\{u\in U_0:c(g,u)=\gamma\}$. For fixed $g$ these Borel sets form a partition of $U_0$. So there is a finite set $\Gamma_0\subseteq\Gamma$ such that the sets $B_{g,\gamma}$ with $\gamma\in\Gamma_0$ cover $U$ up to a set of small measure. By {prf:ref}`lem-continuity-of-preimages-in-measure`, applied to the right translations, the sets $B_{g,\gamma}$ and $\{u:ua\in B_{g,\gamma}\}$ differ by a set of small measure for all $\gamma\in\Gamma_0$ and $g\in Q$ if $a$ is close to $1$. By {prf:ref}`thm-profinite-characterisation` there is an open subgroup $N$ of $U$ such that, for all $a\in N$ and $g\in Q$, the number in {eq}`eq-displacement-of-the-diagonal` is at most $(\varepsilon/8)^2$.

Let $a\in N$, and let $\eta$ be the orthogonal projection of $\xi_a$ to the space of the invariant vectors of $\pi_a$. By {prf:ref}`prop-kazhdan-pair`(2), $\|\xi_a-\eta\|\leq\frac18$. For every $g\in\Lambda$ we have $\eta\circ\tau_g=\eta$ almost everywhere. For almost every $u$ the map $\gamma\mapsto c(g,u)\gamma c(g,ua)^{-1}$ is a bijection of $\Gamma$, so the function $u\mapsto\sum_{\gamma\in\Gamma}|\eta(u,\gamma)|^2$ is $\Lambda$-invariant almost everywhere. Hence it is equal almost everywhere to a constant, and the constant is $\|\eta\|^2\leq1$. Let $Y_a$ be the set of the $u\in X_a$ for which there is $\gamma\in\Gamma$ with $|\eta(u,\gamma)|^2>\frac12$. For almost every $u\in Y_a$ there is only one such $\gamma$, and we call it $\varphi_a(u)$. The invariance of $\eta$ shows that, for every $g\in\Lambda$ and almost every $u\in X_a$, $gu\in Y_a$ if and only if $u\in Y_a$, and in this case

$$
\varphi_a(gu)=c(g,u)\,\varphi_a(u)\,c(g,ua)^{-1}.
$$ (eq-cocycles-are-cohomologous)

On the set of the $u$ with $|\eta(u,1)|^2\leq\frac12$ we have $|\xi_a(u,1)-\eta(u,1)|\geq1-\frac1{\sqrt2}>\frac14$. Since $\|\xi_a-\eta\|^2\leq\frac1{64}$, the measure of this set is at most $\frac14$. So $\varphi_a(u)=1$ for all $u$ in a set of measure at least $\frac34$. In particular $\lambda(Y_a)>0$, and $\lambda(Y_a)=1$ by ergodicity.

*The homomorphism $k$.* Let $a\in N$. By {eq}`eq-cocycles-are-cohomologous` and the definition of $c$, for every $g\in\Lambda$ and almost every $u$,

$$
\begin{aligned}
\theta(gu)^{-1}\varphi_a(gu)\theta(gua)
&=\theta(u)^{-1}c(g,u)^{-1}\,c(g,u)\varphi_a(u)c(g,ua)^{-1}\,c(g,ua)\theta(ua)\\
&=\theta(u)^{-1}\varphi_a(u)\theta(ua).
\end{aligned}
$$

So there is $k(a)\in L$ with $\theta(u)^{-1}\varphi_a(u)\theta(ua)=k(a)$ for almost every $u\in U$. Hence

$$
\theta(ua)=\varphi_a(u)^{-1}\theta(u)k(a)\in\Gamma\theta(u)k(a)\qquad\text{for almost every }u\in U,
$$ (eq-right-translates)

and the set of the $u\in U$ with $\theta(ua)=\theta(u)k(a)$ has measure at least $\frac34$.

Let $a,a'\in N$. Each of the three sets of the $u\in U$ with $\theta(ua)=\theta(u)k(a)$, with $\theta(uaa')=\theta(ua)k(a')$, and with $\theta(uaa')=\theta(u)k(aa')$ has measure at least $\frac34$. So they have a common point, and $k(aa')=k(a)k(a')$. We show that the homomorphism $k\colon N\to L$ is continuous. It is enough to show this at $1$. Let $O$ be a neighbourhood of $1$ in $L$, and let $O_1$ be an open neighbourhood of $1$ with $O_1^{-1}O_1\subseteq O$. Since $L$ is separable, there are a partition of $L$ into Borel sets $L_1,L_2,\dots$ and elements $l_1,l_2,\dots$ of $L$ with $L_i\subseteq l_iO_1$. Choose $r$ such that the sets $\theta^{-1}(L_1),\dots,\theta^{-1}(L_r)$ cover a set of measure greater than $\frac78$. By {prf:ref}`lem-continuity-of-preimages-in-measure` there is a neighbourhood $M\subseteq N$ of $1$ such that, for every $a\in M$, the set of the $u$ for which $\theta(u)$ and $\theta(ua)$ belong to the same set $L_i$ has measure greater than $\frac34$. Since $\theta(ua)=\theta(u)k(a)$ on a set of measure at least $\frac34$, this equality holds for one of these points $u$. So $k(a)=\theta(u)^{-1}\theta(ua)\in O_1^{-1}l_i^{-1}l_iO_1\subseteq O$.

*Conclusion.* The set of the pairs $(u,a)\in U\times N$ with $\theta(ua)\in\Gamma\theta(u)k(a)$ is Borel, because $\Gamma$ is countable. By {eq}`eq-right-translates` and {prf:ref}`thm-tonelli`, for almost every $u\in U$ the pair $(u,a)$ belongs to this set for almost every $a\in N$. Since $\lambda(N)>0$, we can choose such a point $u_0$ in $N$. The left translation by $u_0$ preserves $\lambda$ and maps $N$ onto $N$. So for almost every $v\in N$ we can put $a=u_0^{-1}v$ and obtain

$$
\theta(v)\in\Gamma\theta(u_0)k(u_0)^{-1}k(v)=\Gamma\,\delta(v)\,b
$$

for $b=\theta(u_0)k(u_0)^{-1}$ and $\delta(v)=b\,k(v)\,b^{-1}$.
The map $\delta\colon N\to L$ is a continuous homomorphism. Let $g\in N\cap\Lambda$. For almost every $v\in N$ we have $\theta(gv)\in\Gamma\theta(v)=\Gamma\delta(v)b$ and $\theta(gv)\in\Gamma\delta(gv)b=\Gamma\delta(g)\delta(v)b$. So $\Gamma\delta(v)=\Gamma\delta(g)\delta(v)$, and $\delta(g)\in\Gamma$. The theorem holds with $V=N$.
:::

We apply the theorem to congruence subgroups of $\operatorname{SL}_3(\mathbb{Z})$.

:::{prf:definition} Congruence subgroups
:label: def-congruence-subgroups-sl3

For a prime number $p$ let $\mathbb{Z}_p$ be the ring of $p$-adic integers, and let

$$
U_p=\{A\in\operatorname{SL}_3(\mathbb{Z}_p):A\equiv1\bmod p\},\qquad\Lambda_p=\{A\in\operatorname{SL}_3(\mathbb{Z}):A\equiv1\bmod p\}.
$$

The group $U_p$ is a topological group with the topology of a subspace of $\mathbb{Z}_p^9$. We regard $\Lambda_p$ as a subgroup of $U_p$.
:::

:::{prf:lemma} Congruence subgroups and dense free subgroups
:label: lem-congruence-subgroups-and-dense-free-subgroups

Let $p$ be an odd prime number.

1. The group $U_p$ is an infinite profinite group with a countable base, and it is torsion-free. If $V$ is an open subgroup of $U_p$ and $M$ is an open normal subgroup of $V$, then $V/M$ is a finite $p$-group.
2. The group $\Lambda_p$ is an infinite countable dense subgroup of $U_p$, and every subgroup of finite index of $\Lambda_p$ has property (T).
3. The group $U_p$ has a countable dense subgroup that is a free group.
4. Let $V$ be an open subgroup of $U_p$. For every odd prime number $q\neq p$, every continuous homomorphism from $V$ to $U_q$ is trivial. Every homomorphism from $V\cap\Lambda_p$ to a free group is trivial.
:::

:::{prf:proof}
For $r\geq1$ let $U_p(r)=\{A\in U_p:A\equiv1\bmod p^r\}$. These are open normal subgroups of $U_p$ that form a base of neighbourhoods of $1$.

(1) The group $U_p$ is closed in the compact metrizable totally disconnected space $\mathbb{Z}_p^9$. So it is profinite ({prf:ref}`thm-profinite-characterisation`). It is infinite, since it contains the matrices $E_{12}(p^r)$ with $r\geq1$. Let $A=1+p^rB$ with $r\geq1$ and $B\in M_3(\mathbb{Z}_p)$, and let $m\geq1$. Then

$$
A^m=1+mp^rB+\sum_{k=2}^m\binom mkp^{rk}B^k.
$$

For $k\geq2$ we have $rk\geq r+1$, so $A^m\equiv1+mp^rB\bmod p^{r+1}$. Let $m=p$. For $2\leq k<p$ the number $\binom pkp^{rk}$ is divisible by $p^{1+2r}$, and so by $p^{r+2}$. Since $p\geq3$, $p^{rp}$ is divisible by $p^{3r}$, and so by $p^{r+2}$. Hence $A^p\equiv1+p^{r+1}B\bmod p^{r+2}$.

If $A\in U_p(r)\setminus U_p(r+1)$, then $B\not\equiv0\bmod p$. So $A^p\in U_p(r+1)\setminus U_p(r+2)$, and $A^m\notin U_p(r+1)$ if $m$ is not divisible by $p$. By induction $A^{m}\neq1$ for every $m\geq1$. Every $A\in U_p$ with $A\neq1$ belongs to one of the sets $U_p(r)\setminus U_p(r+1)$, so $U_p$ is torsion-free.

Let $V$ and $M$ be as in the statement. Then $V/M$ is finite. For $A\in V$ we have $A^{p^j}\in U_p(j+1)$ for all $j\geq0$, so $A^{p^j}\in M$ for large $j$. Hence every element of $V/M$ has an order that is a power of $p$, and the order of $V/M$ is a power of $p$ by {prf:ref}`thm-cauchy-prime-order`.

(2) Let $A\in U_p$ and $r\geq1$. By {prf:ref}`thm-structure-p-adic-integers`(3) and {prf:ref}`thm-reduction-special-linear`(1) there is $A'\in\operatorname{SL}_3(\mathbb{Z})$ with $A'\equiv A\bmod p^r$. So $A'\in\Lambda_p$ and $A^{-1}A'\in U_p(r)$. This shows that $\Lambda_p$ is dense. It is infinite, because it contains the matrices $E_{12}(pn)$ with $n\in\mathbb{Z}$. As the kernel of a homomorphism to a finite group, $\Lambda_p$ has finite index in $\operatorname{SL}_3(\mathbb{Z})$. The claim follows from {prf:ref}`thm-sl3-property-t` and {prf:ref}`prop-property-t-finite-index`.

(3) Let $w$ be a nontrivial reduced word in the letters $x_1,\dots,x_k$ and their inverses. For a group $H$ and $a\in H^k$ let $w(a)\in H$ be the value of $w$ at $a$.

*There is $a\in\operatorname{SL}_3(\mathbb{Q}_p)^k$ with $w(a)\neq1$.* Let $x=E_{12}(2)$ and $y=E_{21}(2)$, and let $a_i=x^iyx^{-i}$ for $1\leq i\leq k$. Write $w=x_{i_1}^{e_1}\cdots x_{i_l}^{e_l}$ with $l\geq1$, $i_j\neq i_{j+1}$, and $e_j\neq0$. Then

$$
w(a)=x^{i_1}y^{e_1}x^{i_2-i_1}y^{e_2}\cdots x^{i_l-i_{l-1}}y^{e_l}x^{-i_l},
$$

and all exponents are different from $0$. The entries of these matrices are integers, and they act on the vectors $(s,t,0)\in\mathbb{Z}^3$ by $x^n(s,t,0)=(s+2nt,t,0)$ and $y^n(s,t,0)=(s,t+2ns,0)$. Let $S_1$ be the set of these vectors with $|s|>|t|$ and $S_2$ the set of those with $|s|<|t|$. If $n\neq0$ and $|s|<|t|$, then $|s+2nt|\geq2|t|-|s|>|t|$. So $x^n(S_2)\subseteq S_1$, and in the same way $y^n(S_1)\subseteq S_2$. Hence $w(a)$ maps $S_2$ to $S_1$. As $S_1$ and $S_2$ are disjoint and $S_2$ is not empty, $w(a)\neq1$.

*The closed set $\{a\in U_p^k:w(a)=1\}$ has no interior point.* Suppose that it contains a nonempty open subset $O$ of $U_p^k$, and let $a\in O$. Let $b\in\operatorname{SL}_3(\mathbb{Q}_p)^k$ be arbitrary. By {prf:ref}`thm-special-linear-group-transvections`(1) every $a_i^{-1}b_i$ is a product of matrices $E_{jj'}(c)$ with $j\neq j'$ and $c\in\mathbb{Q}_p$. For $t\in\mathbb{Q}_p$ let $b_i(t)$ be the product of $a_i$ and the matrices $E_{jj'}(tc)$ in the same order. So $b(0)=a$ and $b(1)=b$. The entries of $b_i(t)$ and of $b_i(t)^{-1}$ are polynomials in $t$ with coefficients in $\mathbb{Q}_p$, and so are the entries of $w(b(t))-1$. If $t$ is close to $0$, then $b(t)\in O$, because $U_p$ is open in $\operatorname{SL}_3(\mathbb{Q}_p)$. So these polynomials have infinitely many zeros, and they are $0$. Hence $w(b)=w(b(1))=1$. Since $b$ was arbitrary, this contradicts the first step.

*Conclusion.* The space $U_p^{\mathbb{N}}$ of the sequences $(a_i)_{i\in\mathbb{N}}$ is compact and metrizable. For a nontrivial reduced word $w$ in the letters $x_i$ with $i\in\mathbb{N}$ the sequences with $w(a)\neq1$ form an open dense set, by the second step. For a nonempty open set $B\subseteq U_p$ the sequences with $a_i\in B$ for some $i$ form an open dense set. There are countably many words, and we let $B$ run over a countable base. By {prf:ref}`thm-baire-category` there is a sequence that belongs to all these sets. Its members are a basis of a free subgroup of $U_p$, which is countable and dense.

(4) Let $f\colon V\to U_q$ be a continuous homomorphism, and let $r\geq1$. The subgroup $f^{-1}(U_q(r))$ is open and normal in $V$. By (1) its quotient group is a finite $p$-group, and it is isomorphic to a subgroup of the finite $q$-group $U_q/U_q(r)$. So it is trivial, and $f(V)\subseteq U_q(r)$. Since $r$ was arbitrary, $f$ is trivial.

The group $V$ has finite index in $U_p$ ({prf:ref}`prop-profinite-subgroups`). So $V\cap\Lambda_p$ has finite index in $\Lambda_p$, and it has property (T) by (2). Let $f$ be a homomorphism from $V\cap\Lambda_p$ to a free group. Its image is a free group by {prf:ref}`thm-schreier`. If the image were not trivial, it would have a surjective homomorphism to $\mathbb{Z}$, and we would obtain a nontrivial homomorphism from $V\cap\Lambda_p$ to $\mathbb{Z}$. This contradicts {prf:ref}`cor-property-t-abelianisation`(1).
:::

(sec-dense-countable-subgroups)=
## Dense countable subgroups of a compact group

Let $K$ be a compact group that acts on a pseudo-arc $P$ with one fixed point and freely outside this point. Such actions are called *semifree*. They exist for many profinite groups ({prf:ref}`thm-profinite-semifree-actions`). We first describe the closed families of finite sets that are invariant under a dense subgroup of $K$.

:::{prf:theorem} Finite sets under semifree actions
:label: thm-finite-sets-under-semifree-actions

Let $K$ be a torsion-free compact metrizable group with more than one element that acts continuously on a pseudo-arc $P$, and let $a\in P$ be a point such that $ka=a$ for all $k\in K$ and $kx\neq x$ for all $x\in P\setminus\{a\}$ and $k\in K\setminus\{1\}$. Let $\Gamma$ be a dense subgroup of $K$, and let $n\geq1$.

1. The relatively closed subsets of $F_n(P)$ and of $[P]^n$ that are invariant under $\Gamma$ are invariant under $K$. For every $A\in F_n(P)$ with $A\neq\{a\}$ and every $k\in K\setminus\{1\}$ we have $kA\neq A$. So $\{a\}$ is the only element of $F_n(P)$ that is fixed by $\Gamma$.
2. Every subcontinuum of $P$ that is mapped onto itself by some $k\in K\setminus\{1\}$ contains $a$. In particular every $\Gamma$-invariant subcontinuum of $P$ contains $a$.
3. If $n\geq2$, there is a $\Gamma$-invariant subcontinuum of $F_n(P)$ that contains no element that is fixed by $\Gamma$.
4. If $n\geq2$, no subcontinuum of $[P]^n$ is invariant under $\Gamma$.
:::

:::{prf:proof}
(1) Let $\mathcal{B}$ be a relatively closed $\Gamma$-invariant subset of one of the two spaces, and let $A\in\mathcal{B}$. The map $k\mapsto kA$ is continuous, so $\{k\in K:kA\in\mathcal{B}\}$ is closed in $K$. It contains $\Gamma$, and so it is equal to $K$. Now let $A\in F_n(P)$ and $k\in K$ with $A\neq\{a\}$ and $kA=A$. Let $x\in A\setminus\{a\}$. Since $k$ permutes the finite set $A$, there is $m\geq1$ with $k^mx=x$. So $k^m=1$, and $k=1$ because $K$ is torsion-free. The last assertion follows, as $\Gamma$ has more than one element.

(2) Let $D$ be a subcontinuum of $P$ with $kD=D$ and $k\neq1$. The continuum $D$ is chainable ({prf:ref}`thm-chainable-permanence`(1)). By {prf:ref}`thm-chainable-coincidence` there is $x\in D$ with $kx=x$, and so $x=a$. By (1), for $n=1$, a $\Gamma$-invariant subcontinuum of $P$ is invariant under $K$.

(3) Let $b\in P\setminus\{a\}$, and let

$$
\mathcal{B}=\{\{kb,x\}:k\in K,\ x\in P\}\subseteq F_2(P)\subseteq F_n(P).
$$

This is an invariant set, and it is compact as a continuous image of $K\times P$. For $k\in K$ the set $\mathcal{B}_k=\{\{kb,x\}:x\in P\}$ is connected, and $\{kb,k'b\}\in\mathcal{B}_k\cap\mathcal{B}_{k'}$ for $k,k'\in K$. So $\mathcal{B}$ is connected. Every element of $\mathcal{B}$ contains a point $kb\neq a$. So $\{a\}\notin\mathcal{B}$, and the claim follows from (1).

(4) Suppose that $\mathcal{B}$ is a $\Gamma$-invariant subcontinuum of $[P]^n$. By (1) it is invariant under $K$. Let $q\colon P^n\to F_n(P)$ be the map $(x_1,\dots,x_n)\mapsto\{x_1,\dots,x_n\}$, and let $Z=q^{-1}(\mathcal{B})$. This is a compact subset of $P^n$, and the coordinates of every element of $Z$ are pairwise different. The group of the permutations of $\{1,\dots,n\}$ acts on $Z$ by permutation of the coordinates, and it acts transitively on the $n!$ elements of each set $q^{-1}(\{A\})$ with $A\in\mathcal{B}$.

Let $W$ be a nonempty open and closed subset of $Z$, and let $W'$ be the union of its images under the permutations. The compact sets $q(W')=q(W)$ and $q(Z\setminus W')$ are disjoint, and their union is the connected space $\mathcal{B}$. So $q(W)=\mathcal{B}$. A component $C$ of $Z$ is the intersection of the open and closed sets that contain it ({prf:ref}`thm-quasi-components-compact`). For $A\in\mathcal{B}$ each of these sets meets the finite set $q^{-1}(\{A\})$, and the intersection of two of them is again such a set. So $C$ meets $q^{-1}(\{A\})$. Hence $Z$ has at most $n!$ components.

The group $K$ acts on $Z$ by $k(x_1,\dots,x_n)=(kx_1,\dots,kx_n)$, and it permutes the components of $Z$. Choose $k_0\in K\setminus\{1\}$, and let $k=k_0^{(n!)!}$. Then $k\neq1$, since $K$ is torsion-free, and $k$ maps every component of $Z$ onto itself. Let $C$ be one of them, and let $C_i\subseteq P$ be its image under the projection to the $i$-th coordinate for $i\in\{1,2\}$. The sets $C_1$ and $C_2$ are subcontinua of $P$ with $kC_i=C_i$. By (2) both contain $a$, so one of them contains the other ({prf:ref}`prop-hereditarily-indecomposable`(1)). Let $C_2\subseteq C_1$; the other case is the same. The two projections are continuous maps from $C$ to the chainable continuum $C_1$, and the first is surjective. By {prf:ref}`thm-chainable-coincidence` there is an element of $C$ whose first and second coordinates are equal. This is a contradiction.
:::

So the dense subgroups of $K$ cannot be distinguished by their closed invariant families. Their orbit equivalence relations on the same spaces can be very different. We show this for a product of congruence subgroups.

:::{prf:theorem} Incomparable orbit equivalence relations
:label: thm-incomparable-orbit-relations

Let $K=\prod_pU_p$, where $p$ runs over the odd prime numbers. For every odd prime number $p$ let $D_p$ be a countable dense subgroup of $U_p$ that is a free group ({prf:ref}`lem-congruence-subgroups-and-dense-free-subgroups`(3)). For a set $I$ of odd prime numbers let $\Gamma_I$ be the group of the elements $(k_p)_p$ of $K$ with $k_p=1$ for all but finitely many $p$, $k_p\in\Lambda_p$ for $p\in I$, and $k_p\in D_p$ for $p\notin I$.

Let $K$ act continuously on a pseudo-arc $P$ such that, for some point $a\in P$, $ka=a$ for all $k\in K$ and $kx\neq x$ for all $x\in P\setminus\{a\}$ and $k\in K\setminus\{1\}$. Let each of $X$ and $Y$ be one of the spaces $F_n(P)$ and $[P]^n$ with $n\geq1$.

1. For every set $I$ of odd prime numbers $\Gamma_I$ is a countable dense subgroup of $K$.
2. If $I$ and $J$ are sets of odd prime numbers with $I\not\subseteq J$, then $E^X_{\Gamma_I}\not\leq_BE^Y_{\Gamma_J}$.
3. There is a set $\mathcal{F}$ of $2^{\aleph_0}$ sets of odd prime numbers such that, for any two different $I,J\in\mathcal{F}$, neither of the relations $E^X_{\Gamma_I}$ and $E^Y_{\Gamma_J}$ is Borel reducible to the other.
:::

:::{prf:proof}
By {prf:ref}`lem-congruence-subgroups-and-dense-free-subgroups`(1) the group $K$ is compact, metrizable, and torsion-free, so {prf:ref}`thm-finite-sets-under-semifree-actions` applies.

(1) The groups $\Lambda_p$ and $D_p$ are countable, and every element of $\Gamma_I$ has only finitely many coordinates different from $1$. So $\Gamma_I$ is countable. Every nonempty open subset of $K$ contains a product $\prod_pO_p$ of nonempty open sets $O_p\subseteq U_p$ with $O_p=U_p$ for all $p$ outside a finite set $F$. For $p\in F$ there is $k_p\in O_p$ with $k_p\in\Lambda_p$ if $p\in I$ and $k_p\in D_p$ if $p\notin I$, because $\Lambda_p$ and $D_p$ are dense in $U_p$ ({prf:ref}`lem-congruence-subgroups-and-dense-free-subgroups`(2)). With $k_p=1$ for $p\notin F$ we obtain an element of $\Gamma_I$ in the open set.

(2) Let $p\in I\setminus J$, and suppose that $f\colon X\to Y$ is a Borel reduction of $E^X_{\Gamma_I}$ to $E^Y_{\Gamma_J}$. Let $U=U_p$ and $\Lambda=\Lambda_p$. We regard $U$ as a subgroup of $K$. Then $\Gamma_I\cap U=\Lambda$. Let $\lambda$ be the Haar measure of $U$ with $\lambda(U)=1$. Since $U$ is infinite and compact, countable subsets of $U$ have measure $0$ ({prf:ref}`prop-haar-measure-properties`(3)). Choose $A\in X$ with $A\neq\{a\}$. By {prf:ref}`thm-finite-sets-under-semifree-actions`(1) the stabiliser of $A$ in $K$ is trivial. So for $u,u'\in U$ the sets $uA$ and $u'A$ belong to the same $\Gamma_I$-orbit if and only if $u'u^{-1}\in\Lambda$. Let $g\colon U\to Y$ be the Borel map $g(u)=f(uA)$. Then

$$
g(u)\text{ and }g(u')\text{ belong to the same }\Gamma_J\text{-orbit}\iff u'\in\Lambda u.
$$ (eq-restricted-reduction)

*The image is almost contained in one orbit of $K$.* Let $m\geq1$ be such that $Y\subseteq F_m(P)$. The group $K$ acts continuously on the compact metrizable space $F_m(P)$. The map $B\mapsto KB=\{kB:k\in K\}$ from $F_m(P)$ to $\mathcal{K}(F_m(P))$ is continuous, because $KB$ is the image of $K\times\{B\}$ under the action ({prf:ref}`prop-vietoris-maps`(1)–(3)). So $u\mapsto K\,g(u)$ is a Borel map from $U$ to a compact metrizable space. It is invariant under the left translations by elements of $\Lambda$, because $\Gamma_J\subseteq K$. By {prf:ref}`thm-countable-dense-subgroups-act-ergodically` and {prf:ref}`thm-invariant-functions-of-ergodic-actions` there is $B\in F_m(P)$ such that the set $U_0=\{u\in U:g(u)\in KB\}$ has measure $1$.

Suppose that $B=\{a\}$. Then $g(u)=\{a\}$ for all $u\in U_0$. By {eq}`eq-restricted-reduction` the set $U_0$ is contained in one coset $\Lambda u$, which is countable. This is a contradiction. So $B\neq\{a\}$, and the stabiliser of $B$ in $K$ is trivial. By {prf:ref}`thm-compact-to-hausdorff` the map $k\mapsto kB$ is a homeomorphism from $K$ to $KB$. Let $\theta\colon U\to K$ be the Borel map with $\theta(u)B=g(u)$ for $u\in U_0$ and $\theta(u)=1$ for $u\notin U_0$. Let $h\in\Lambda$ and $u\in U_0$. Then $hu\in U_0$, since $K\,g(hu)=K\,g(u)$, and $g(hu)=\gamma g(u)$ for some $\gamma\in\Gamma_J$. So $\theta(hu)B=\gamma\theta(u)B$, and $\theta(hu)=\gamma\theta(u)\in\Gamma_J\theta(u)$.

*Application of the rigidity theorem.* By {prf:ref}`lem-congruence-subgroups-and-dense-free-subgroups`(1) and (2) the hypotheses of {prf:ref}`thm-rigidity-of-translations-property-t` are satisfied for $U$, $\Lambda$, $L=K$, $\Gamma=\Gamma_J$, and $\theta$. So there are an open subgroup $V$ of $U$, a continuous homomorphism $\delta\colon V\to K$ with $\delta(V\cap\Lambda)\subseteq\Gamma_J$, and $b\in K$ with $\theta(v)\in\Gamma_J\delta(v)b$ for almost every $v\in V$. For $q\neq p$ the component $V\to U_q$ of $\delta$ is trivial by {prf:ref}`lem-congruence-subgroups-and-dense-free-subgroups`(4). Since $p\notin J$, the component $V\to U_p$ of $\delta$ maps $V\cap\Lambda$ to the free group $D_p$. So it is trivial on $V\cap\Lambda$ by the same lemma. As $V\cap\Lambda$ is dense in $V$, this component is trivial too. So $\delta$ is trivial, and $\theta(v)\in\Gamma_Jb$ for almost every $v\in V$. Hence for almost every $v\in V$ the set $g(v)=\theta(v)B$ belongs to the $\Gamma_J$-orbit of $bB$. By {eq}`eq-restricted-reduction` almost every $v\in V$ belongs to one coset $\Lambda u$. So $\lambda(V)=0$, which contradicts {prf:ref}`prop-haar-measure-properties`(1).

(3) Choose a partition of the set of the odd prime numbers into infinitely many pairs, and let $\mathcal{F}$ be the set of all sets $I$ that contain exactly one element of each pair. This set has $2^{\aleph_0}$ elements. If $I,J\in\mathcal{F}$ are different, there is a pair $\{p,p'\}$ with $p\in I\setminus J$ and $p'\in J\setminus I$. So $I\not\subseteq J$ and $J\not\subseteq I$, and the claim follows from (2).
:::

:::{prf:corollary} Existence
:label: cor-incomparable-dense-subgroups-pseudo-arc

Let $P$ be a pseudo-arc. There are a compact subgroup $K$ of $\mathrm{Homeo}(P)$ and a set of $2^{\aleph_0}$ countable dense subgroups of $K$ with the following property. If $\Gamma$ and $\Gamma'$ are different elements of this set and each of $X$ and $Y$ is one of the spaces $F_n(P)$ and $[P]^n$ with $n\geq1$, then neither of the relations $E^X_\Gamma$ and $E^Y_{\Gamma'}$ is Borel reducible to the other, while $\Gamma$ and $\Gamma'$ have the same relatively closed invariant subsets of $X$.
:::

:::{prf:proof}
Let $K=\prod_pU_p$, $D_p$, and $\Gamma_I$ be as in {prf:ref}`thm-incomparable-orbit-relations`. By {prf:ref}`lem-congruence-subgroups-and-dense-free-subgroups`(1) and {prf:ref}`thm-profinite-characterisation` the group $K$ is compact, Hausdorff, and totally disconnected, and it has a countable base. So it is a profinite group. Let $M$ be an open normal subgroup of $K$. It contains the product of the groups $U_p$ for all but finitely many $p$. So $K/M$ is a quotient of a finite product of groups $U_p/(U_p\cap M)$, which are finite $p$-groups by {prf:ref}`lem-congruence-subgroups-and-dense-free-subgroups`(1). By {prf:ref}`prop-nilpotent-permanence` the group $K/M$ is nilpotent, and so it is solvable.

*The group $K$ is the limit of an inverse sequence of finite solvable groups.* By {prf:ref}`thm-profinite-characterisation` the open normal subgroups of $K$ form a base of neighbourhoods of $1$. The intersection of two of them is again an open normal subgroup. Since $K$ has a countable base, there are open normal subgroups $M_0\supseteq M_1\supseteq\cdots$ of $K$ that form a base of neighbourhoods of $1$. Let $G$ be the limit of the inverse sequence of the finite solvable groups $K/M_i$ with the natural homomorphisms $K/M_{i+1}\to K/M_i$ ({prf:ref}`def-inverse-limit-sequence`). The homomorphism $k\mapsto(kM_i)_{i\in\mathbb{N}}$ from $K$ to $G$ is continuous, because the groups $M_i$ are open, and it is injective, because $\bigcap_iM_i=\{1\}$. Let $(k_iM_i)_{i\in\mathbb{N}}\in G$. Then $k_{i+1}M_{i+1}\subseteq k_{i+1}M_i=k_iM_i$ for all $i$. So the compact sets $k_iM_i$ have a common point $k$ ({prf:ref}`prop-compact-intersections`(2)), and $(kM_i)_{i\in\mathbb{N}}=(k_iM_i)_{i\in\mathbb{N}}$. Hence the homomorphism is bijective, and it is a homeomorphism by {prf:ref}`thm-compact-to-hausdorff`.

Let $a\in P$. By {prf:ref}`thm-profinite-semifree-actions`, applied to the groups $K/M_i$, there is a continuous action of $K$ on $P$ with $ka=a$ for all $k\in K$ and $kx\neq x$ for all $x\in P\setminus\{a\}$ and $k\in K\setminus\{1\}$. It gives an injective homomorphism from $K$ to $\mathrm{Homeo}(P)$. The action $K\times P\to P$ is uniformly continuous, because $K\times P$ is compact, so this homomorphism is continuous. It is a homeomorphism onto its image ({prf:ref}`thm-compact-to-hausdorff`). The groups $\Gamma_I$ with $I\in\mathcal{F}$ have the required properties by {prf:ref}`thm-incomparable-orbit-relations`(1) and (3) and {prf:ref}`thm-finite-sets-under-semifree-actions`(1).
:::

% history

Under which conditions does a homeomorphism between two closed subsets of the pseudo-arc extend to the whole pseudo-arc? Lehner studied this question in a doctoral thesis written under Bing and published the results in 1961 {cite:p}`Lehner1961`. Theorem 6 of that paper is {prf:ref}`thm-extension-from-different-composants`, for at least two subcontinua on each side. The proof there matches chains on the two sides. The proof given here derives the theorem from the lifting of homeomorphisms to decompositions ({prf:ref}`thm-lifting-homeomorphisms-of-decompositions`) and from the case of points ({prf:ref}`thm-points-in-different-composants`). Theorem 7 of the same paper is a criterion for homeomorphisms between compact sets with $n$ components: it is enough that the restrictions to sets of $\max\{2,n-1\}$ points extend. This is correct for all $n\neq3$. For $n=3$ one has to test three points, as {prf:ref}`ex-two-points-do-not-suffice` shows. The example, and the criterion of {prf:ref}`cor-three-point-criterion` with three points for every $n$, are from a preprint of Codenotti and Lupini posted on Zenodo {cite:p}`CodenottiLupiniFixed2026`. It has not been refereed.

Krupiński deduced from Lehner's extension theorem that the homeomorphism group of the pseudo-arc has only finitely many orbits on $P^n$ for every $n$ (Lemma 4.3, pp. 3516–3517 of {cite}`Krupinski2010`). This was an example in the model theory of Polish structures, where the property is called smallness. Calderón, Hernández-Gutiérrez, and Illanes proved in 2017 that every homeomorphism of $F_2(P)$ is induced by a homeomorphism of $P$, and that the homeomorphism group of $F_2(P)$ has exactly three orbits on $F_2(P)$ (Corollaries 3.6 and 4.1, p. 447 of {cite}`CalderonHernandezIllanes2017`). They asked for the number of orbits of the homeomorphism group of $F_n(P)$ on $F_n(P)$ for $n\geq3$, and whether all homeomorphisms of $F_n(P)$ are induced (Questions 4.3 and 4.4, p. 447 of {cite}`CalderonHernandezIllanes2017`). By {prf:ref}`thm-number-of-orbits-on-finite-sets` the number of orbits is at most $1+2(t_2+\dots+t_n)$, and it is equal to this number if all homeomorphisms are induced. For $n=3$ the bound is $7$.

The classification of the orbits by incidence types, for all homeomorphisms and for those that preserve the composants, is from the preprint of Codenotti and Lupini {cite:p}`CodenottiLupiniFixed2026`, and so are the numbers of orbits on $[P]^3$ and $F_3(P)$. The general formula for the number of orbits is added here. The preprint also determines the Borel class of the orbit equivalence relation on the sets with $n$ points, which is extended here to the spaces $\mathcal{K}_m(P)$ and $F_n(P)$.

Solecki studied the relation of lying in the same composant of an indecomposable continuum in 2002, and showed that it is Borel bireducible with $E_0$ or with $E_1$, and with $E_1$ if the continuum is hereditarily indecomposable (pp. 152–153, and Corollary 4.4, p. 166 of {cite}`Solecki2002Composants`). The relation is hypersmooth, and it is not smooth. Every hypersmooth relation is Borel reducible to $E_1$ (Proposition 1.3, p. 220 of {cite}`KechrisLouveau1997`), and by the dichotomy of Kechris and Louveau a hypersmooth relation that is not smooth is Borel bireducible with $E_0$ or with $E_1$ (Theorem 2.1, p. 223 of {cite}`KechrisLouveau1997`). In the preprint of Codenotti and Lupini the theorem of Solecki gives the complexity of the orbit equivalence relation of the stable subgroup, and by a theorem of Kechris and Louveau (Theorem 4.2, p. 239 of {cite}`KechrisLouveau1997`) it follows that this group has no suitable Polish topology. Solecki constructed a continuous embedding of $E_1$. Here the lower bound is deduced from the dichotomy and from {prf:ref}`lem-increasing-unions-of-closed-relations`, whose proof follows the argument of Kechris and Louveau for the relation $E_1$ itself (Theorem 1.5, pp. 221–223 of {cite}`KechrisLouveau1997`).

Gefter and Golodets compared in 1988 the translations by an arithmetic group on products of $p$-adic groups for different sets of prime numbers. They proved, for a class of groups that contains $\operatorname{SL}_n(\mathbb{Z})$ for $n\geq3$, that no two of these actions are orbit equivalent, even in a stable sense (Propositions A.5 and A.7, p. 842 of {cite}`GefterGolodets1988`). Thomas proved that the orbit equivalence relations are incomparable under Borel reducibility in 2003, for the groups $\operatorname{SL}_n(\mathbb{Z})$ with odd $n\geq3$ (Theorem 5.1, p. 251 of {cite}`Thomas2003Superrigidity`). Ioana proved in 2016 a rigidity theorem for translations of profinite groups under the hypothesis of spectral gap (Theorem 4.1, pp. 2753–2754 of {cite}`Ioana2016`). {prf:ref}`thm-rigidity-of-translations-property-t` is the case of groups with property (T). For these groups the proof becomes shorter, because a Kazhdan pair replaces the results on cocycles that are used in general. The preprint of Codenotti and Lupini applies the theorem of Ioana to a compact group that acts on the pseudo-arc with one fixed point and freely outside it (Theorem 14 of {cite}`CodenottiLupiniFixed2026`). This page follows the preprint in the choice of the groups, and it separates the statements on a given action from the existence of the action, which is given by {prf:ref}`thm-profinite-semifree-actions`.
