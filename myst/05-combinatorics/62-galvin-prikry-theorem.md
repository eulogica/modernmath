(sec-galvin-prikry-theorem)=
# The Galvin–Prikry theorem

The Galvin–Prikry theorem says that, whenever the infinite sets of natural numbers are divided into finitely many Borel classes, there is an
infinite set all of whose infinite subsets lie in the same class. It extends Ramsey's theorem from finite subsets to infinite ones. For
example, let an infinite set $x=\{x_0<x_1<x_2<\cdots\}$ of natural numbers be red if $x_1>2x_0$, and blue otherwise. All infinite subsets of
$\{1,3,9,27,\dots\}$ are red. No infinite set has only blue infinite subsets, since one can remove elements of it until the second element
is more than twice the first. The condition on the classes cannot be left out: with the axiom of choice one divides the infinite sets into
two classes such that every infinite set has infinite subsets in both of them.

This page contains, as its main results, the Galvin–Prikry theorem for one Borel set ({prf:ref}`thm-galvin-prikry`) and for finite Borel
colourings ({prf:ref}`cor-galvin-prikry-colouring`); Ellentuck's theorem, which characterises by the Baire property in a finer topology the
sets for which a strong form of the conclusion holds ({prf:ref}`thm-ellentuck`); Silver's theorem, the extension to analytic sets
({prf:ref}`thm-analytic-completely-ramsey`); and the diagonal argument that treats countably many colourings at once
({prf:ref}`lem-diagonal-homogeneous`), by which every Borel map becomes continuous on the infinite subsets of some infinite set
({prf:ref}`prop-borel-map-continuous-on-cube`).

It also contains the definition of the space of infinite subsets and its cubes ({prf:ref}`def-cube-infinite-subsets`) and their topology
({prf:ref}`prop-cube-infinite-subsets`); the Ellentuck topology ({prf:ref}`def-ellentuck-topology` and {prf:ref}`prop-ellentuck-topology`);
completely Ramsey sets ({prf:ref}`def-completely-ramsey`); the two lemmas on the open and on the meagre sets of this topology
({prf:ref}`lem-ellentuck-open-ramsey` and {prf:ref}`lem-ramsey-null-sets`); the definition of a finite Borel colouring
({prf:ref}`def-finite-borel-colouring`); a colouring with infinitely many colours for which the theorem fails
({prf:ref}`ex-colouring-by-least-element`); the Nash-Williams theorem on partitions of thin families of finite sets
({prf:ref}`cor-nash-williams-thin-families`) and its relation to Ramsey's theorem ({prf:ref}`rem-galvin-prikry-ramsey`); and sets for which
the conclusion of the theorem fails ({prf:ref}`prop-set-not-ramsey`).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$, and $\omega$ is the first infinite ordinal. The axiom of choice is assumed. The Cantor space
$2^{\mathbb{N}}$ and the space $\mathcal{N}=\mathbb{N}^{\mathbb{N}}$ carry the product of the discrete topologies. The words *closed*,
*Borel*, *analytic*, and *continuous* refer to the usual topology of {prf:ref}`def-cube-infinite-subsets`, unless the Ellentuck topology is
named. The letters $s$, $t$, and $u$ stand for finite sets of natural numbers.

(sec-infinite-subsets-cubes)=
## Infinite subsets and cubes

:::{prf:definition} Infinite subsets and cubes
:label: def-cube-infinite-subsets

For an infinite set $M\subseteq\mathbb{N}$ let $[M]^\omega$ be the set of all infinite subsets of $M$. It carries the subspace topology of
the product $2^{\mathbb{N}}$ of discrete spaces, when a set is identified with its characteristic function; this is the *usual topology* of
$[M]^\omega$. The space $[M]^\omega$ is called the *cube* of $M$.

A finite set $s\subseteq\mathbb{N}$ is an *initial segment* of a set $x\subseteq\mathbb{N}$ if $s\subseteq x$ and every element of
$x\setminus s$ is greater than every element of $s$. For a set $M\subseteq\mathbb{N}$ and a finite set $s\subseteq\mathbb{N}$ let $M/s$ be
the set of the elements of $M$ that are greater than every element of $s$; so $M/\emptyset=M$. If $M$ is infinite, let

$$
[s,M]=\{x\in[\mathbb{N}]^\omega: s\text{ is an initial segment of }x\text{ and }x\setminus s\subseteq M\}.
$$

Thus $[\emptyset,M]=[M]^\omega$, and $[s,M]=[s,M/s]=\{s\cup w:w\in[M/s]^\omega\}$.
:::

If $L\subseteq M$ are infinite, then $[s,L]\subseteq[s,M]$. The set $[s,\mathbb{N}]$ consists of the infinite sets that have $s$ as an
initial segment.

:::{prf:proposition} Topology of the cubes
:label: prop-cube-infinite-subsets

Let $M\subseteq\mathbb{N}$ be infinite and $s\subseteq\mathbb{N}$ finite.

1. The sets $[t,\mathbb{N}]$, for $t\subseteq\mathbb{N}$ finite, are open and closed in $[\mathbb{N}]^\omega$, and they form a base of its
   topology.
1. The set $[s,M]$ is closed in $[\mathbb{N}]^\omega$. In particular $[M]^\omega$ is closed in $[\mathbb{N}]^\omega$.
1. $[\mathbb{N}]^\omega$ and $[M]^\omega$ are Polish spaces.
1. The map that sends $x\in[\mathbb{N}]^\omega$ to the sequence of its elements in increasing order is a homeomorphism of
   $[\mathbb{N}]^\omega$ onto the closed subspace of $\mathcal{N}=\mathbb{N}^{\mathbb{N}}$ that consists of the strictly increasing
   sequences.
1. If $m_0<m_1<\cdots$ are the elements of $M$, then $x\mapsto\{m_n:n\in x\}$ is a homeomorphism of $[\mathbb{N}]^\omega$ onto $[M]^\omega$.
   It maps $[L]^\omega$ onto $[\{m_n:n\in L\}]^\omega$ for every infinite $L\subseteq\mathbb{N}$.
1. The map $w\mapsto s\cup w$ is a homeomorphism of $[M/s]^\omega$ onto $[s,M]$.
:::

:::{prf:proof}
(1) By the definition of the product topology, the sets $\{x:x\cap\{0,\dots,k\}=r\}$ with $k\in\mathbb{N}$ and $r\subseteq\{0,\dots,k\}$
form a base of $[\mathbb{N}]^\omega$, and they are open and closed. If $t\neq\emptyset$ and $k=\max t$, then
$[t,\mathbb{N}]=\{x:x\cap\{0,\dots,k\}=t\}$, and $[\emptyset,\mathbb{N}]=[\mathbb{N}]^\omega$. So the sets $[t,\mathbb{N}]$ are open and
closed. Let $x\in[\mathbb{N}]^\omega$ and $x\cap\{0,\dots,k\}=r$. Since $x$ is infinite, it has an element $l\geq k$. For
$t=x\cap\{0,\dots,l\}$ we have $x\in[t,\mathbb{N}]\subseteq\{y:y\cap\{0,\dots,k\}=r\}$. Hence the sets $[t,\mathbb{N}]$ form a base
({prf:ref}`prop-topological-basis`(1)).

(2) The set $[s,M]$ is the intersection of $[s,\mathbb{N}]$ with the sets $\{x:n\notin x\}$ for all $n\in\mathbb{N}\setminus(s\cup M)$, and
all these sets are closed.

(3) The complement of $[\mathbb{N}]^\omega$ in $2^{\mathbb{N}}$ is the set of the finite subsets of $\mathbb{N}$, which is countable. So
$[\mathbb{N}]^\omega$ is a $G_\delta$ subset of the Polish space $2^{\mathbb{N}}$ ({prf:ref}`ex-polish-spaces`), and it is Polish by
{prf:ref}`thm-gdelta-polish`. The closed subspace $[M]^\omega$ is Polish by {prf:ref}`prop-polish-operations`(2).

(4) Let $I\subseteq\mathcal{N}$ be the set of the strictly increasing sequences. It is closed, since it is the intersection of the open and
closed sets $\{f:f(n)<f(n+1)\}$. The map is a bijection of $[\mathbb{N}]^\omega$ onto $I$. The nonempty sets among the $\{f\in
I:f(0)=a_0,\dots,f(k-1)=a_{k-1}\}$, with $k\in\mathbb{N}$ and $a_0,\dots,a_{k-1}\in\mathbb{N}$, are those with $a_0<\dots<a_{k-1}$, and they
form a base of $I$. The map sends $[t,\mathbb{N}]$, for $t=\{a_0<\dots<a_{k-1}\}$, onto the set of this base that belongs to
$a_0,\dots,a_{k-1}$. So the map and its inverse send the sets of a base to open sets, and the map is a homeomorphism.

(5) Write $m(x)=\{m_n:n\in x\}$ for $x\subseteq\mathbb{N}$. The map $x\mapsto m(x)$ is a bijection of $[\mathbb{N}]^\omega$ onto
$[M]^\omega$ that maps $[L]^\omega$ onto $[m(L)]^\omega$. A finite set $t$ is an initial segment of $x$ if and only if $m(t)$ is an initial
segment of $m(x)$, so the map sends $[t,\mathbb{N}]$ onto $[m(t),\mathbb{N}]\cap[M]^\omega$. By (1) and
{prf:ref}`prop-basis-constructions`(1), the sets $[r,\mathbb{N}]\cap[M]^\omega$ with $r$ finite form a base of $[M]^\omega$; if such a set
is nonempty, then $r\subseteq M$, and so $r=m(t)$ for a finite set $t$. As in (4), the map is a homeomorphism.

(6) The map is a bijection of $[M/s]^\omega$ onto $[s,M]$, with inverse $x\mapsto x\setminus s$. The nonempty sets $[r,\mathbb{N}]\cap[s,M]$
with $r$ finite form a base of $[s,M]$. If such a set contains $x$, then $r$ and $s$ are initial segments of $x$. So either $r$ is an
initial segment of $s$, and the set is $[s,M]$, or $r=s\cup t$ for a finite nonempty set $t\subseteq M/s$. In the first case the preimage of
the set is $[M/s]^\omega$, and in the second it is $[t,\mathbb{N}]\cap[M/s]^\omega$; every nonempty set $[t,\mathbb{N}]\cap[M/s]^\omega$
with $t$ finite and nonempty arises in this way. As in (4), the map is a homeomorphism.
:::

(sec-ellentuck-topology)=
## Completely Ramsey sets and the Ellentuck topology

:::{prf:definition} Ellentuck topology
:label: def-ellentuck-topology

The *Ellentuck topology* on $[\mathbb{N}]^\omega$ is the topology generated by the sets $[s,M]$, where $s\subseteq\mathbb{N}$ is finite and
$M\subseteq\mathbb{N}$ is infinite.
:::

:::{prf:proposition} Properties of the Ellentuck topology
:label: prop-ellentuck-topology

1. The Ellentuck topology is finer than the usual topology of $[\mathbb{N}]^\omega$.
1. The intersection of two sets $[s,M]$ and $[t,K]$ is empty or of the form $[r,M\cap K]$, where $r$ is one of the sets $s$ and $t$ and
   $M\cap K$ is infinite. Hence the sets $[s,M]$ form a base of the Ellentuck topology.
1. Let $U$ be open in the Ellentuck topology, $x\in U$, and let $s$ be a finite initial segment of $x$. Then there is a finite initial
   segment $t$ of $x$ with $s\subseteq t$ and $[t,x\setminus t]\subseteq U$.
:::

:::{prf:proof}
(1) The sets $[t,\mathbb{N}]$ form a base of the usual topology ({prf:ref}`prop-cube-infinite-subsets`(1)) and are open in the Ellentuck
topology.

(2) Let $x\in[s,M]\cap[t,K]$. Since $s$ and $t$ are initial segments of $x$, one of them is an initial segment of the other. We may suppose
that $s$ is an initial segment of $t$. The infinite set $x\setminus t$ is contained in $x\setminus s\subseteq M$ and in $K$, so $M\cap K$ is
infinite. We show that $[s,M]\cap[t,K]=[t,M\cap K]$. If $y$ belongs to the left side, then $t$ is an initial segment of $y$, and $y\setminus
t\subseteq(y\setminus s)\cap(y\setminus t)\subseteq M\cap K$. Conversely, let $y\in[t,M\cap K]$. Then $y\in[t,K]$. Moreover, $s$ is an
initial segment of $t$ and hence of $y$, and $y\setminus s=(t\setminus s)\cup(y\setminus t)\subseteq M$, since $t\setminus s\subseteq
x\setminus s\subseteq M$. So $y\in[s,M]$. The second assertion follows by {prf:ref}`prop-topological-basis`(4), because
$[\emptyset,\mathbb{N}]=[\mathbb{N}]^\omega$.

(3) By (2) there are a finite set $t_0$ and an infinite set $K$ with $x\in[t_0,K]\subseteq U$. Both $s$ and $t_0$ are initial segments of
$x$. Let $t$ be the larger of the two sets, and let $y\in[t,x\setminus t]$. Then $t_0$ is an initial segment of $t$ and hence of $y$, and
$y\setminus t_0=(t\setminus t_0)\cup(y\setminus t)\subseteq x\setminus t_0\subseteq K$. So $y\in[t_0,K]\subseteq U$.
:::

:::{prf:definition} Completely Ramsey set
:label: def-completely-ramsey

Let $P\subseteq[\mathbb{N}]^\omega$.

1. $P$ is *Ramsey* if there is an infinite set $L\subseteq\mathbb{N}$ with $[L]^\omega\subseteq P$ or $[L]^\omega\cap P=\emptyset$.
1. $P$ is *completely Ramsey* if for every finite set $s\subseteq\mathbb{N}$ and every infinite set $M\subseteq\mathbb{N}$ there is an
   infinite set $L\subseteq M$ with $[s,L]\subseteq P$ or $[s,L]\cap P=\emptyset$.
1. $P$ is *Ramsey null* if for every finite set $s\subseteq\mathbb{N}$ and every infinite set $M\subseteq\mathbb{N}$ there is an infinite
   set $L\subseteq M$ with $[s,L]\cap P=\emptyset$.
:::

A completely Ramsey set is Ramsey, by the case $s=\emptyset$ and $M=\mathbb{N}$. The complement of a completely Ramsey set is completely
Ramsey. Subsets of Ramsey null sets are Ramsey null, and Ramsey null sets are completely Ramsey.

:::{prf:lemma} Ellentuck-open sets are completely Ramsey
:label: lem-ellentuck-open-ramsey

Every subset of $[\mathbb{N}]^\omega$ that is open in the Ellentuck topology is completely Ramsey.
:::

:::{prf:proof}
Let $U$ be open in the Ellentuck topology. In this proof $K$, $L$, $M$, and $N$, with or without indices, are infinite subsets of
$\mathbb{N}$, and $s$ and $u$ are finite. We say that $M$ *accepts* $s$ if $[s,M]\subseteq U$, that $M$ *rejects* $s$ if no $L\subseteq M$
accepts $s$, and that $M$ *decides* $s$ if it accepts or rejects $s$. We use two facts.

(a) If $M$ accepts $s$ and $L/s\subseteq M$, then $L$ accepts $s$; if $M$ rejects $s$ and $L/s\subseteq M$, then $L$ rejects $s$. The first
assertion holds because $[s,L]=[s,L/s]\subseteq[s,M]$. For the second, if some $K\subseteq L$ accepted $s$, then $K/s\subseteq L/s\subseteq
M$ would accept $s$ by the first assertion, and so $M$ would not reject $s$.

(b) For all $s$ and $M$ there is $L\subseteq M$ that decides $s$. If $M$ rejects $s$, let $L=M$; otherwise some $L\subseteq M$ accepts $s$.

Now let $s$ and $M$ be given. We look for $L\subseteq M$ with $[s,L]\subseteq U$ or $[s,L]\cap U=\emptyset$. We replace $M$ by $M/s$, and so
we may suppose that every element of $M$ is greater than every element of $s$.

*Step 1: there is $N\subseteq M$ that decides $s\cup u$ for every finite $u\subseteq N$.* By (b) there is $M_0\subseteq M$ that decides $s$.
When $M_k$ and $n_0<\dots<n_{k-1}$ have been chosen, let $n_k$ be an element of $M_k$ that is greater than $n_{k-1}$ if $k\geq1$, and let
$M_{k+1}\subseteq M_k$ be a set that decides $s\cup u$ for each of the finitely many $u\subseteq\{n_0,\dots,n_k\}$. It is obtained by
applying (b) once for each $u$, since by (a) the sets decided earlier remain decided. Let $N=\{n_0,n_1,\dots\}$. Let $u\subseteq N$ be
finite. If $u=\emptyset$, let $k=0$, and otherwise let $k\geq1$ be such that $\max u=n_{k-1}$. Then $M_k$ decides $s\cup u$, and $N/(s\cup
u)=\{n_k,n_{k+1},\dots\}\subseteq M_k$. By (a), $N$ decides $s\cup u$.

If $N$ accepts $s$, then $[s,N]\subseteq U$, and $L=N$ has the required property. From now on we suppose that $N$ rejects $s$.

*Step 2: if $u\subseteq N$ is finite and $N$ rejects $s\cup u$, then $N$ rejects $s\cup u\cup\{n\}$ for all but finitely many $n\in N$.*
Otherwise the set $K$ of all $n\in N/(s\cup u)$ such that $N$ does not reject $s\cup u\cup\{n\}$ is infinite. By Step 1, $N$ accepts $s\cup
u\cup\{n\}$ for every $n\in K$. Let $x\in[s\cup u,K]$, and let $n$ be the least element of $x\setminus(s\cup u)$. Then $n\in K$ and
$x\in[s\cup u\cup\{n\},N]\subseteq U$. So $K\subseteq N$ accepts $s\cup u$, which contradicts the assumption that $N$ rejects $s\cup u$.

*Step 3: there is $L\subseteq N$ such that $N$ rejects $s\cup u$ for every finite $u\subseteq L$.* We choose $l_0<l_1<\cdots$ in $N$ such
that $N$ rejects $s\cup u$ for every $u\subseteq\{l_0,\dots,l_{k-1}\}$ and every $k$. For $k=0$ this holds because $N$ rejects $s$. If
$l_0,\dots,l_{k-1}$ have been chosen, then by Step 2, applied to the finitely many $u\subseteq\{l_0,\dots,l_{k-1}\}$, there is $l_k\in N$,
greater than $l_{k-1}$ if $k\geq1$, such that $N$ rejects $s\cup u\cup\{l_k\}$ for all these $u$. Let $L=\{l_0,l_1,\dots\}$.

*Step 4: $[s,L]\cap U=\emptyset$.* Suppose that $x\in[s,L]\cap U$. By {prf:ref}`prop-ellentuck-topology`(3) there is a finite initial
segment $t$ of $x$ with $s\subseteq t$ and $[t,x\setminus t]\subseteq U$. Then $u=t\setminus s$ is a finite subset of $x\setminus s\subseteq
L$, and the infinite set $x\setminus t\subseteq L\subseteq N$ accepts $t=s\cup u$. So $N$ does not reject $s\cup u$, which contradicts Step 3.
:::

:::{prf:lemma} Ramsey null sets
:label: lem-ramsey-null-sets

For a set $P\subseteq[\mathbb{N}]^\omega$ the following are equivalent.

1. $P$ is Ramsey null.
1. $P$ is nowhere dense in the Ellentuck topology.
1. $P$ is meagre in the Ellentuck topology.

In particular, the union of countably many Ramsey null sets is Ramsey null.
:::

:::{prf:proof}
All topological notions in this proof refer to the Ellentuck topology.

(1)$\Rightarrow$(2) Let $V$ be a nonempty open set. It contains a set $[s,M]$ ({prf:ref}`prop-ellentuck-topology`(2)), and there is an
infinite set $L\subseteq M$ with $[s,L]\cap P=\emptyset$. Since $[s,L]$ is a nonempty open subset of $V$ that is disjoint from $P$, the set
$V$ is not contained in the closure of $P$. So this closure has empty interior.

(2)$\Rightarrow$(1) Let $F$ be the closure of $P$. Its complement is open, and hence completely Ramsey by
{prf:ref}`lem-ellentuck-open-ramsey`; so $F$ is completely Ramsey. Given $s$ and $M$, there is an infinite set $L\subseteq M$ with
$[s,L]\subseteq F$ or $[s,L]\cap F=\emptyset$. The first case is impossible, since $[s,L]$ is open and nonempty and $F$ has empty interior.
So $[s,L]\cap P=\emptyset$.

(2)$\Rightarrow$(3) Every nowhere dense set is meagre ({prf:ref}`prop-meagre`(2)).

(3)$\Rightarrow$(1) Let $P\subseteq\bigcup_{j\in\mathbb{N}}P_j$ with nowhere dense sets $P_j$. They are Ramsey null, since (2) implies (1).
Let $s$ and $M$ be given; we may suppose that $M=M/s$. Choose an infinite set $M_0\subseteq M$ with $[s,M_0]\cap P_0=\emptyset$. When $M_k$
and $n_0<\dots<n_{k-1}$ have been chosen, let $n_k$ be an element of $M_k$ that is greater than $n_{k-1}$ if $k\geq1$, and let
$M_{k+1}\subseteq M_k$ be an infinite set with

$$
[s\cup u,M_{k+1}]\cap P_j=\emptyset\qquad\text{for all }u\subseteq\{n_0,\dots,n_k\}\text{ and all }j\leq k+1.
$$

It is obtained in finitely many steps, one for each pair $(u,j)$, because the condition for a pair is preserved when the infinite set is
made smaller. Let $L=\{n_0,n_1,\dots\}$. Suppose that $x\in[s,L]\cap P_j$ for some $j$. Let $u=x\cap\{n_0,\dots,n_{j-1}\}$. Then $s\cup u$
is an initial segment of $x$, and $x\setminus(s\cup u)\subseteq\{n_j,n_{j+1},\dots\}\subseteq M_j$. So $x\in[s\cup u,M_j]\cap P_j$, which is
empty by the choice of $M_j$. This contradiction shows that $[s,L]\cap P=\emptyset$.

The last assertion follows from the equivalence of (1) and (3), since countable unions of meagre sets are meagre
({prf:ref}`prop-meagre`(1)).
:::

:::{prf:theorem} Ellentuck's theorem
:label: thm-ellentuck

A subset of $[\mathbb{N}]^\omega$ is completely Ramsey if and only if it has the Baire property in the Ellentuck topology. Hence the
completely Ramsey sets form a $\sigma$-algebra on $[\mathbb{N}]^\omega$, which contains the sets that are open in the Ellentuck topology.
:::

:::{prf:proof}
All topological notions in this proof refer to the Ellentuck topology.

Let $P$ have the Baire property, and let $U$ be an open set such that the symmetric difference $Q=(P\setminus U)\cup(U\setminus P)$ is
meagre. Let $s$ be finite and $M$ infinite. By {prf:ref}`lem-ramsey-null-sets` there is an infinite set $K\subseteq M$ with $[s,K]\cap
Q=\emptyset$, and by {prf:ref}`lem-ellentuck-open-ramsey` there is an infinite set $L\subseteq K$ with $[s,L]\subseteq U$ or $[s,L]\cap
U=\emptyset$. The sets $P$ and $U$ have the same intersection with $[s,L]$. So $[s,L]\subseteq P$ or $[s,L]\cap P=\emptyset$.

Conversely, let $P$ be completely Ramsey, and let $U$ be its interior. We show that $P\setminus U$ is Ramsey null; then it is meagre by
{prf:ref}`lem-ramsey-null-sets`, and $P$ has the Baire property. Given $s$ and $M$, let $L\subseteq M$ be an infinite set with
$[s,L]\subseteq P$ or $[s,L]\cap P=\emptyset$. In the first case $[s,L]\subseteq U$, because $[s,L]$ is open. In both cases
$[s,L]\cap(P\setminus U)=\emptyset$.

The last assertion holds because the sets with the Baire property in a topological space form a $\sigma$-algebra that contains the open sets
({prf:ref}`prop-baire-property`(1)).
:::

(sec-galvin-prikry-borel)=
## The theorem for Borel sets

:::{prf:theorem} Galvin–Prikry theorem
:label: thm-galvin-prikry

Every Borel set $P\subseteq[\mathbb{N}]^\omega$, for the usual topology, is completely Ramsey: for every finite set $s\subseteq\mathbb{N}$
and every infinite set $M\subseteq\mathbb{N}$ there is an infinite set $L\subseteq M$ with

$$
[s,L]\subseteq P\qquad\text{or}\qquad[s,L]\cap P=\emptyset.
$$

In particular, every infinite set $M\subseteq\mathbb{N}$ has an infinite subset $L$ with $[L]^\omega\subseteq P$ or $[L]^\omega\cap
P=\emptyset$.
:::

:::{prf:proof}
By {prf:ref}`thm-ellentuck` the completely Ramsey sets form a $\sigma$-algebra that contains the sets that are open in the Ellentuck
topology. This topology is finer than the usual one ({prf:ref}`prop-ellentuck-topology`(1)). So the $\sigma$-algebra contains the sets that
are open in the usual topology, and hence the Borel sets. The last assertion is the case $s=\emptyset$.
:::

:::{prf:definition} Finite Borel colouring
:label: def-finite-borel-colouring

A *finite Borel colouring* of a topological space $X$ is a map $c\colon X\to C$ to a finite set $C$ such that $c^{-1}(\{d\})$ is a Borel
subset of $X$ for every $d\in C$. The elements of $C$ are called *colours*.
:::

The restriction of a finite Borel colouring of $X$ to a subspace of $X$ is a finite Borel colouring of the subspace.

:::{prf:corollary} Homogeneous sets for finite Borel colourings
:label: cor-galvin-prikry-colouring

Let $M\subseteq\mathbb{N}$ be infinite, and let $c$ be a finite Borel colouring of $[M]^\omega$. Then there is an infinite set $L\subseteq
M$ such that $c$ is constant on $[L]^\omega$.
:::

:::{prf:proof}
Let $d_1,\dots,d_k$ be the colours of $c$, and let $P_i=c^{-1}(\{d_i\})$. Since $[M]^\omega$ is closed in $[\mathbb{N}]^\omega$
({prf:ref}`prop-cube-infinite-subsets`(2)), its Borel subsets are Borel in $[\mathbb{N}]^\omega$. By {prf:ref}`thm-galvin-prikry` there are
infinite sets $M=L_0\supseteq L_1\supseteq\dots\supseteq L_k$ such that $[L_i]^\omega\subseteq P_i$ or $[L_i]^\omega\cap P_i=\emptyset$ for
$1\leq i\leq k$. The nonempty set $[L_k]^\omega$ is contained in $P_1\cup\dots\cup P_k$. So the second case does not hold for all $i$, and
there is $i$ with $[L_k]^\omega\subseteq[L_i]^\omega\subseteq P_i$. Hence $c$ is constant on $[L_k]^\omega$.
:::

If $c$ is constant on $[L]^\omega$, it is constant on $[K]^\omega$ for every infinite set $K\subseteq L$. So one can apply the corollary to
finitely many colourings of $[M]^\omega$ in turn, each time inside the infinite set found before, and gets one infinite set $L\subseteq M$
such that each of them is constant on $[L]^\omega$.

:::{prf:example} Infinitely many colours
:label: ex-colouring-by-least-element

The map $c\colon[\mathbb{N}]^\omega\to\mathbb{N}$ with $c(x)=\min x$ is continuous, since the set $c^{-1}(\{l\})=[\{l\},\mathbb{N}]$ is open
for every $l\in\mathbb{N}$ ({prf:ref}`prop-cube-infinite-subsets`(1)). For every infinite set $L\subseteq\mathbb{N}$ it takes each element
of $L$ as a value on $[L]^\omega$, since $c(\{l\}\cup L/\{l\})=l$ for $l\in L$. So {prf:ref}`cor-galvin-prikry-colouring` does not extend to
maps with infinitely many values, not even to continuous ones.
:::

A family $\mathcal{F}$ of finite subsets of $\mathbb{N}$ is called *thin* if no member of $\mathcal{F}$ is an initial segment of another
member.

:::{prf:corollary} Nash-Williams theorem on thin families
:label: cor-nash-williams-thin-families

Let $\mathcal{F}$ be a set of finite subsets of $\mathbb{N}$ such that no member of $\mathcal{F}$ is an initial segment of another member,
and let $\mathcal{F}=\mathcal{F}_1\cup\dots\cup\mathcal{F}_k$ with $k\geq1$. Then there are an infinite set $L\subseteq\mathbb{N}$ and
$i\in\{1,\dots,k\}$ such that every member of $\mathcal{F}$ that is a subset of $L$ belongs to $\mathcal{F}_i$.
:::

:::{prf:proof}
Replacing $\mathcal{F}_i$ by $\mathcal{F}_i\setminus(\mathcal{F}_1\cup\dots\cup\mathcal{F}_{i-1})$, we may suppose that the sets
$\mathcal{F}_i$ are pairwise disjoint. If two members of $\mathcal{F}$ are initial segments of the same $x\in[\mathbb{N}]^\omega$, one of
them is an initial segment of the other, and so they are equal. Hence we can define $c(x)=i$ if $x$ has an initial segment in
$\mathcal{F}_i$, and $c(x)=0$ if $x$ has no initial segment in $\mathcal{F}$. For $i\geq1$ the set
$c^{-1}(\{i\})=\bigcup_{s\in\mathcal{F}_i}[s,\mathbb{N}]$ is open ({prf:ref}`prop-cube-infinite-subsets`(1)), and so $c^{-1}(\{0\})$ is
closed. By {prf:ref}`cor-galvin-prikry-colouring` there are an infinite set $L$ and $i\in\{0,\dots,k\}$ with $c(x)=i$ for every
$x\in[L]^\omega$. Let $s\in\mathcal{F}$ with $s\subseteq L$. Then $s$ is an initial segment of $x=s\cup L/s\in[L]^\omega$, so
$s\in\mathcal{F}_{c(x)}=\mathcal{F}_i$. In particular $i\geq1$ if there is such an $s$; if there is none, the assertion holds for every
index.
:::

:::{prf:remark} Ramsey's theorem
:label: rem-galvin-prikry-ramsey

Let $n\geq1$. Of two different sets of natural numbers with $n$ elements, neither is an initial segment of the other. So
{prf:ref}`cor-nash-williams-thin-families` applies to the family of all these sets, and it gives Ramsey's theorem for infinite sets
({prf:ref}`thm-ramsey-infinite`) for the subsets of $\mathbb{N}$ with $n$ elements. The theorem for an arbitrary infinite set follows, since
such a set contains a countably infinite one.
:::

(sec-galvin-prikry-diagonal)=
## Countably many colourings

For a sequence of colourings there is in general no single infinite set that is good for all of them. For example, let $c_n(x)=1$ if $n\in
x$ and $c_n(x)=0$ otherwise. If $L$ is infinite and $n\in L$, then $c_n(L)\neq c_n(L\setminus\{n\})$, so $c_n$ is not constant on
$[L]^\omega$. By a diagonal choice one still finds an infinite set that is good for each colouring from some point on.

:::{prf:lemma} Diagonal choice of a homogeneous set
:label: lem-diagonal-homogeneous

Let $M\subseteq\mathbb{N}$ be infinite.

1. For every $n\in\mathbb{N}$ let $s_n\subseteq\mathbb{N}$ be finite and let $c_n$ be a finite Borel colouring of $[M/s_n]^\omega$. Let
   $M\supseteq M_0\supseteq M_1\supseteq\cdots$ be infinite sets. Then there are an infinite set $L\subseteq M$, numbers $b_n\in\mathbb{N}$
   with $b_n>\max s_n$ if $s_n\neq\emptyset$, and colours $d_n$ such that $L\setminus M_n$ is finite for every $n$, and

   $$
   c_n(w)=d_n\qquad\text{for all }n\in\mathbb{N}\text{ and all }w\in[L]^\omega\text{ with }\min w>b_n.
   $$
1. For every finite set $s\subseteq M$ let $c_s$ be a finite Borel colouring of $[M/s]^\omega$. Then there is an infinite set $L\subseteq M$
   such that $c_s$ is constant on $[L/s]^\omega$ for every finite set $s\subseteq L$.
:::

:::{prf:proof}
(1) Choose $p_0<p_1<\cdots$ with $p_n\in M_n$, and let $P=\{p_0,p_1,\dots\}$. If $j\geq n$, then $p_j\in M_j\subseteq M_n$. So $P\setminus
M_n\subseteq\{p_0,\dots,p_{n-1}\}$ is finite. Let $L_0=P$. When the infinite set $L_n\subseteq P$ has been chosen, apply
{prf:ref}`cor-galvin-prikry-colouring` to the infinite set $L_n/s_n\subseteq M/s_n$ and to the restriction of $c_n$ to $[L_n/s_n]^\omega$.
It gives an infinite set $L_{n+1}\subseteq L_n/s_n$ and a colour $d_n$ with $c_n(w)=d_n$ for all $w\in[L_{n+1}]^\omega$. Choose
$b_0<b_1<\cdots$ with $b_n\in L_{n+1}$, and let $L=\{b_0,b_1,\dots\}$. Then $L\subseteq P$, so $L\setminus M_n$ is finite, and $b_n>\max
s_n$ if $s_n\neq\emptyset$. Let $w\in[L]^\omega$ with $\min w>b_n$. Then $w\subseteq\{b_{n+1},b_{n+2},\dots\}\subseteq L_{n+1}$, and hence
$c_n(w)=d_n$.

(2) By {prf:ref}`cor-galvin-prikry-colouring` there is an infinite set $L_0\subseteq M$ such that $c_\emptyset$ is constant on
$[L_0]^\omega$. When $L_n$ and $l_0<\dots<l_{n-1}$ have been chosen, let $l_n$ be an element of $L_n$ that is greater than $l_{n-1}$ if
$n\geq1$. Applying the corollary once for each of the finitely many sets $s\subseteq\{l_0,\dots,l_n\}$ with $\max s=l_n$, we get an infinite
set $L_{n+1}\subseteq L_n/\{l_n\}$ such that $c_s$ is constant on $[L_{n+1}]^\omega$ for all these $s$; here $L_{n+1}\subseteq M/s$, because
$\max s=l_n$. Let $L=\{l_0,l_1,\dots\}$, and let $s\subseteq L$ be finite. If $s=\emptyset$, then $L/s=L\subseteq L_0$. If $\max s=l_n$,
then $L/s=\{l_{n+1},l_{n+2},\dots\}\subseteq L_{n+1}$. In both cases $c_s$ is constant on $[L/s]^\omega$.
:::

:::{prf:proposition} Borel maps are continuous on a cube
:label: prop-borel-map-continuous-on-cube

Let $M\subseteq\mathbb{N}$ be infinite, let $Y$ be a second countable topological space, and let $f\colon[M]^\omega\to Y$ be a Borel map.
Then there is an infinite set $L\subseteq M$ such that the restriction of $f$ to $[L]^\omega$ is continuous.
:::

:::{prf:proof}
Let $(V_n)_{n\in\mathbb{N}}$ be a sequence that lists the sets of a countable base of $Y$. For a finite set $s\subseteq M$ and
$w\in[M/s]^\omega$ let

$$
c_s(w)=\{n\in\mathbb{N}:n\leq|s|\text{ and }f(s\cup w)\in V_n\}.
$$

The map $w\mapsto s\cup w$ from $[M/s]^\omega$ to $[M]^\omega$ is continuous ({prf:ref}`prop-cube-infinite-subsets`(6)), and $f$ is Borel.
So $c_s$ is a finite Borel colouring of $[M/s]^\omega$, whose colours are the subsets of $\{0,\dots,|s|\}$. Let $L\subseteq M$ be the
infinite set of {prf:ref}`lem-diagonal-homogeneous`(2) for these colourings.

Let $x\in[L]^\omega$, and let $V\subseteq Y$ be an open set with $f(x)\in V$. There is $n$ with $f(x)\in V_n\subseteq V$. Let $s$ be the
initial segment of $x$ with $n$ elements. The set $[s,\mathbb{N}]\cap[L]^\omega$ is an open neighbourhood of $x$ in $[L]^\omega$. If $y$
belongs to it, then $y\setminus s$ and $x\setminus s$ belong to $[L/s]^\omega$, and so $c_s(y\setminus s)=c_s(x\setminus s)$. The number
$n=|s|$ belongs to $c_s(x\setminus s)$. Hence $f(y)\in V_n\subseteq V$. So the restriction of $f$ to $[L]^\omega$ is continuous at $x$.
:::

(sec-analytic-sets-ramsey)=
## Analytic sets

:::{prf:theorem} Silver's theorem on analytic sets
:label: thm-analytic-completely-ramsey

Every analytic subset of the Polish space $[\mathbb{N}]^\omega$ is completely Ramsey. Hence every set in the $\sigma$-algebra on
$[\mathbb{N}]^\omega$ that is generated by the analytic sets is completely Ramsey; in particular every coanalytic set is.
:::

:::{prf:proof}
The second assertion follows from the first, because the completely Ramsey sets form a $\sigma$-algebra ({prf:ref}`thm-ellentuck`).

Let $A\subseteq[\mathbb{N}]^\omega$ be analytic; we may suppose that $A\neq\emptyset$. There are a Polish space $Y$ and a continuous map of
$Y$ onto $A$, and $\mathcal{N}$ maps continuously onto $Y$ ({prf:ref}`thm-baire-space-surjection`). So there is a continuous map
$h\colon\mathcal{N}\to[\mathbb{N}]^\omega$ with $h(\mathcal{N})=A$. For a finite sequence $u$ of natural numbers let $\mathcal{N}_u$ be the
set of the $\sigma\in\mathcal{N}$ that extend $u$, let $A_u=h(\mathcal{N}_u)$, and let $B_u$ be the closure of $A_u$ in the Ellentuck
topology. Let $\sigma|n$ be the sequence of the first $n$ terms of $\sigma\in\mathcal{N}$, and let $u^\frown k$ be the sequence $u$ followed
by $k$. We use the following facts.

(a) $A_\emptyset=A$, and $A_u=\bigcup_{k\in\mathbb{N}}A_{u^\frown k}$ for every $u$.

(b) If $\sigma\in\mathcal{N}$ and $x\in B_{\sigma|n}$ for all $n$, then $x=h(\sigma)$, and so $x\in A$. Indeed, if $x\neq h(\sigma)$, there
is a set $V$ that is open and closed in the usual topology with $h(\sigma)\in V$ and $x\notin V$. Since $h$ is continuous, there is $n$ with
$A_{\sigma|n}\subseteq V$. The set $V$ is also closed in the Ellentuck topology, so $B_{\sigma|n}\subseteq V$ and $x\notin B_{\sigma|n}$.

(c) The set $D_u=B_u\setminus\bigcup_{k\in\mathbb{N}}B_{u^\frown k}$ is Ramsey null for every $u$. The sets $B_u$ and $B_{u^\frown k}$ are
completely Ramsey, as complements of open sets, and so $D_u$ is completely Ramsey ({prf:ref}`thm-ellentuck`). Given $s$ and $M$, let
$L\subseteq M$ be an infinite set with $[s,L]\subseteq D_u$ or $[s,L]\cap D_u=\emptyset$. In the first case the nonempty Ellentuck-open set
$[s,L]$ is contained in the closure $B_u$ of $A_u$, and so it meets $A_u$. This is impossible, since $D_u\cap A_u=\emptyset$ by (a). So
$[s,L]\cap D_u=\emptyset$.

There are countably many finite sequences $u$. By (c) and {prf:ref}`lem-ramsey-null-sets` the union $D$ of the sets $D_u$ is Ramsey null. We
show that $B_\emptyset\setminus D\subseteq A$. Let $x\in B_\emptyset\setminus D$. If $x\in B_u$, then $x\notin D_u$, and hence $x\in
B_{u^\frown k}$ for some $k$. By recursion we get $\sigma\in\mathcal{N}$ with $x\in B_{\sigma|n}$ for all $n$, and $x\in A$ by (b).

So $B_\emptyset\setminus A\subseteq D$ is Ramsey null and in particular completely Ramsey. Since $A\subseteq B_\emptyset$, we have
$A=B_\emptyset\setminus(B_\emptyset\setminus A)$, and $A$ is completely Ramsey by {prf:ref}`thm-ellentuck`.
:::

(sec-sets-not-ramsey)=
## Sets that are not Ramsey

:::{prf:proposition} Sets that are not Ramsey
:label: prop-set-not-ramsey

1. There is a set $P\subseteq[\mathbb{N}]^\omega$ such that every infinite set $L\subseteq\mathbb{N}$ has an infinite subset that belongs to
   $P$ and an infinite subset that does not belong to $P$. So $P$ is not Ramsey.
1. There is such a set $P$ that is nowhere dense in the usual topology. So a set with the Baire property in the usual topology need not be
   Ramsey.
:::

:::{prf:proof}
(1) For $x,y\in[\mathbb{N}]^\omega$ let $x\triangle y=(x\setminus y)\cup(y\setminus x)$, and let $x\sim y$ if $x\triangle y$ is finite. This
is an equivalence relation. By the axiom of choice there is a map $r\colon[\mathbb{N}]^\omega\to[\mathbb{N}]^\omega$ with $r(x)\sim x$ for
all $x$ and $r(x)=r(y)$ whenever $x\sim y$. Let $P$ be the set of all $x$ such that the number of elements of $x\triangle r(x)$ is even. Let
$L$ be infinite, and let $y=L\setminus\{\min L\}$. Then $y\sim L$ and $r(y)=r(L)$. The sets $y\triangle r(L)$ and $L\triangle r(L)$ differ
only in the element $\min L$, which belongs to exactly one of them. So exactly one of the two infinite subsets $L$ and $y$ of $L$ belongs to
$P$.

(2) Let $S$ be the set of all $x\in[\mathbb{N}]^\omega$ whose elements are all even or all odd. It is closed, as the intersection of the
closed sets $\{x:a\notin x\text{ or }b\notin x\}$ with $a$ even and $b$ odd. It contains no set $[s,\mathbb{N}]$, since $s\cup\mathbb{N}/s$
has even and odd elements. By {prf:ref}`prop-cube-infinite-subsets`(1) its interior is empty. So $S$ is nowhere dense. Let $P$ be as in (1),
and let $P'=P\cap S$, which is nowhere dense. An infinite set $L$ has an infinite subset $K$ in $S$, and then $[K]^\omega\subseteq S$. By
(1) there are infinite subsets of $K$ that belong to $P$, and hence to $P'$, and others that do not belong to $P$, and hence not to $P'$.
The set $P'$ is meagre ({prf:ref}`prop-meagre`(2)), so it has the Baire property.
:::

By {prf:ref}`thm-ellentuck`, a set as in (2) does not have the Baire property in the Ellentuck topology, although it is nowhere dense in the
usual one.

% history

Ramsey proved in a paper published in 1930 that, for every colouring of the subsets with $n$ elements of an infinite set with finitely many
colours, there is an infinite subset all of whose subsets with $n$ elements have the same colour (Theorem A of {cite}`Ramsey1930`). In 1952
Erdős and Rado asked what remains true for infinite subsets, and answered with a counterexample, which they obtained from a well-ordering of
the infinite subsets and which works for every infinite set (Example 1, p. 434 of {cite}`ErdosRado1952`); Todorcevic credits it to Rado (p.
26 of {cite}`Todorcevic2010`). A positive result came from the theory of well-quasi-orderings: Nash-Williams proved
{prf:ref}`cor-nash-williams-thin-families` in 1965 {cite:p}`NashWilliams1965`, as Galvin and Prikry report (Corollary 2, pp. 195–196 of
{cite}`GalvinPrikry1973`). Todorcevic calls it the first result of infinite-dimensional Ramsey theory (p. 25 of {cite}`Todorcevic2010`).

Scott suggested that all sufficiently definable sets should be Ramsey. Galvin announced in 1968 a generalisation of the theorem of
Nash-Williams that says, in effect, that open sets are Ramsey; Ehrenfeucht and Cohen found this independently. Galvin and Prikry published a
proof in 1973, together with the theorem for Borel sets (pp. 193–195 of {cite}`GalvinPrikry1973`). Silver then extended the theorem to the
$\sigma$-algebra generated by the analytic sets. His paper appeared earlier, in 1970 {cite:p}`Silver1970`; according to Galvin and Prikry,
it uses their result for open sets and deep metamathematical ideas, whereas their own proof uses only classical set theory. They also report
that Mathias showed that every set is Ramsey in Solovay's model of set theory without the axiom of choice (p. 193 of
{cite}`GalvinPrikry1973`).

Ellentuck gave a new proof of Silver's theorem in 1974 {cite:p}`Ellentuck1974`. For it he used the topology that now has his name, a case of
the Vietoris topology, and proved {prf:ref}`thm-ellentuck`, as reported by Kechris (p. 133 and note to 19.14, p. 360 of {cite}`Kechris1995`)
and by Todorcevic (pp. 1, 21, and 26 of {cite}`Todorcevic2010`). The sets $[s,M]$ are motivated by work of Mathias in forcing (p. 132 of
{cite}`Kechris1995`). That analytic sets have the Baire property in the Ellentuck topology is a case of a theorem of Nikodym: in every
topological space the class of the sets with the Baire property is closed under the Souslin operation (Corollary 29.14, p. 229 of
{cite}`Kechris1995`). Todorcevic extended the theory to other spaces of infinite sequences, among them spaces without a natural topology
that describes the admissible colourings (pp. 1–2 of {cite}`Todorcevic2010`).

The text follows Kechris (Sections 19.C and 19.D of {cite}`Kechris1995`). The proof of {prf:ref}`lem-ellentuck-open-ramsey` is that of
Galvin and Prikry, who credit its ideas to Nash-Williams, as explained to them by Laver (p. 194 of {cite}`GalvinPrikry1973`); Todorcevic
gives it for the Ellentuck topology (pp. 21–22 of {cite}`Todorcevic2010`). Galvin and Prikry call a set completely Ramsey if its preimages
under all continuous maps are Ramsey, and prove that such a set has the property of {prf:ref}`def-completely-ramsey` (Definition 5 and Lemma
7, pp. 194–195 of {cite}`GalvinPrikry1973`). The proof of {prf:ref}`thm-analytic-completely-ramsey` is the general argument for the Souslin
operation (Theorem 29.13 of {cite}`Kechris1995`), which is shorter here because the closure of a set can take the place of its measurable
cover. The proof of {prf:ref}`prop-set-not-ramsey` uses the arguments of Galvin and Prikry (Theorems 3 and 4, p. 197 of
{cite}`GalvinPrikry1973`).

The diagonal argument of {prf:ref}`lem-diagonal-homogeneous` goes back to Lemmas 8 and 9 of the paper of Galvin and Prikry. The first part
is stated in the form in which Lupini uses it for maps of the space of infinite sets that commute with the removal of the least element, in
a preprint of 2026 that has not been refereed (proof of Lemma 6.2 of {cite}`LupiniHypersmooth2026`).
