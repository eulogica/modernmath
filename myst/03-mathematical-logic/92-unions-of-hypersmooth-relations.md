(sec-increasing-unions-of-hypersmooth-equivalence-relations)=
# Increasing unions of hypersmooth equivalence relations

A hypersmooth equivalence relation is the union of an increasing sequence of smooth equivalence relations, but the union of an increasing
sequence of hypersmooth equivalence relations need not be hypersmooth. The iterates of one map show this. There is a continuous map $T$ of
Cantor space onto itself such that the relations $H_r$, by which two points $x$ and $y$ are equivalent if $T^r(x)$ and $T^r(y)$ are
eventually equal sequences, increase with $r$, each of them has the same Borel degree as the relation $E_0$ of eventual equality, and their
union is not hypersmooth.

This page contains, as its main results, the construction of such a map, for which neither of the two extensions of $E_0$ by the map is
hypersmooth ({prf:ref}`thm-union-not-hypersmooth`); the resulting sequence of relations of the least possible Borel degree whose union is
not hypersmooth ({prf:ref}`cor-union-hyperfinite`); a homeomorphism of Cantor space with the same property for another base relation
({prf:ref}`cor-homeomorphism-union`); and the lemma on which the proof rests: if a finite set of numbers is chosen in a Borel way at every
time, and the choice depends only on the strictly increasing maps that are applied from that time on, then for some sequence of such maps
some trajectory avoids all the finite sets ({prf:ref}`lem-trajectory-selection`).

It also contains the definition of trajectories ({prf:ref}`def-trajectories-of-increasing-maps`), a Baire space of arrays
({prf:ref}`lem-prefix-topology-baire`), and a remark on the hypotheses of the lemma on trajectories
({prf:ref}`rem-trajectory-selection-hypotheses`); the effect of changing one term of a sequence on the values of a countable-to-one Borel
map ({prf:ref}`lem-bit-flip-difference`); the transport map, from which the example is made, and its properties
({prf:ref}`def-transport-map` and {prf:ref}`def-prescribed-transports`, {prf:ref}`lem-transport-map`, {prf:ref}`lem-transport-identities`,
and {prf:ref}`lem-transport-slice`); a remark on the rank of the union ({prf:ref}`rem-union-hypersmooth-rank`); a set of measure one on
which both extensions are hypersmooth ({prf:ref}`prop-union-conull-hypersmooth`); and the comparison of both extensions with $E_1$
({prf:ref}`prop-union-above-e1`).

**Conventions.** On this page $\mathbb{N}=\{0,1,2,\dots\}$. Hypersmooth relations and $E_1$ are those of {prf:ref}`def-e1`, and $E_0(E,T)$
and $E_t(E,T)$ are the extensions of an equivalence relation $E$ by an endomorphism $T$ at equal and at unequal iterates
({prf:ref}`def-endomorphism-extension`). For a map $T$ of a set into itself, $T^n$ is the $n$th iterate, and $T^0$ is the identity. The sum
of $b,b'\in2^{\mathbb{N}}$ modulo $2$ in every term is written $b\oplus b'$. The *fair measure* $\lambda$ on $2^{\mathbb{N}}$ is the product
measure for which every term is $0$ or $1$ with probability $1/2$ each. For $j\in\mathbb{N}$, the map
$s_j\colon2^{\mathbb{N}}\to2^{\mathbb{N}}$ changes the term with the index $j$ of a sequence and no other term. The measures on topological
spaces are defined on their Borel sets.

(sec-trajectories-that-avoid-finite-sets)=
## Trajectories that avoid finite sets

A sequence of strictly increasing maps, applied one after the other, moves every number through $\mathbb{N}$. Suppose that at every time $i$
finitely many numbers are marked, and that the marks depend in a Borel way on the maps that are applied from time $i$ on, but not on the
earlier maps. The result of this section is that, for some sequence of maps, some number is moved without ever meeting a mark.

:::{prf:definition} Trajectories
:label: def-trajectories-of-increasing-maps

Let $\Omega$ be the set of all strictly increasing maps $p\colon\mathbb{N}\to\mathbb{N}$ with the topology of pointwise convergence. It is a
closed subspace of $\mathbb{N}^{\mathbb{N}}$, so $\Omega$ and the product space $\Omega^{\mathbb{N}}$ are Polish. For
$p=(p_0,p_1,\dots)\in\Omega^{\mathbb{N}}$ and $i\in\mathbb{N}$ let

$$
p_{\geq i}=(p_i,p_{i+1},p_{i+2},\dots)\in\Omega^{\mathbb{N}}.
$$

The *trajectory* of a number $k\in\mathbb{N}$ under $p$ is the sequence $k_0,k_1,k_2,\dots$ with $k_0=k$ and $k_{i+1}=p_i(k_i)$ for all
$i\in\mathbb{N}$.
:::

The proof of the lemma on trajectories uses a topology on a set of arrays that is finer than the product topology: an open set may restrict
all rows of the array at the same time, each of them by a finite initial segment.

:::{prf:lemma} Arrays with prescribed initial segments of the rows
:label: lem-prefix-topology-baire

Let $\Lambda$ be a nonempty set, and let $Y=\Lambda^{\mathbb{N}\times\mathbb{N}}$ be the set of all arrays $x=(x_j(t))_{j,t\in\mathbb{N}}$
with entries in $\Lambda$; the sequence $x_j=(x_j(t))_t$ is the *row* $j$ of $x$. A *box* is a set of the form

$$
\{x\in Y:x_j(t)=w_j(t)\text{ for all }j\in\mathbb{N}\text{ and all }t<\ell_j\},
$$

where $\ell_j\in\mathbb{N}$ and $w_j(t)\in\Lambda$ for $t<\ell_j$ are arbitrary; the numbers $\ell_j$ may be unbounded. The boxes form a
basis of a topology on $Y$. With this topology $Y$ is a Baire space, and the map $\sigma\colon Y\to Y$ that deletes the row $0$,
$\sigma(x)_j=x_{j+1}$, is continuous, open, and onto.
:::

:::{prf:proof}
The whole space is a box, with $\ell_j=0$ for all $j$. The intersection of two boxes is empty, or it is a box whose row $j$ is prescribed up
to the larger of the two lengths. So the boxes are a basis. Since $\Lambda$ is not empty, no box is empty.

Let $D_0,D_1,\dots$ be dense open sets, and let $V_0$ be a box. For $n=0,1,\dots$ choose a box $V_{n+1}\subseteq V_n\cap D_n$, which exists
because $D_n$ is open and meets $V_n$, and extend its prescribed initial segments so that each row is prescribed up to a length of at least
$n+1$. The boxes $V_n$ are decreasing, so their prescriptions are compatible, and together they prescribe all entries. The array $x$ with
these entries belongs to all $V_n$, hence to $V_0\cap\bigcap_nD_n$. So $\bigcap_nD_n$ is dense.

If $V$ is a box with prescribed segments $w_0,w_1,w_2,\dots$, then $\sigma(V)$ is the box with the prescribed segments $w_1,w_2,\dots$, and
$\sigma^{-1}(V)$ is the box with the prescribed segments $\emptyset,w_0,w_1,\dots$. So $\sigma$ is open and continuous, and $\sigma(Y)=Y$.
:::

:::{prf:lemma} A trajectory that avoids finite sets
:label: lem-trajectory-selection

For every $i\in\mathbb{N}$ let $G_i$ be a map from $\Omega^{\mathbb{N}}$ to the countable set of all finite subsets of $\mathbb{N}$ that is
Borel, that is, the set $\{q\in\Omega^{\mathbb{N}}:G_i(q)=F\}$ is Borel for every finite set $F\subseteq\mathbb{N}$. Then there are
$p\in\Omega^{\mathbb{N}}$ and $k\in\mathbb{N}$ such that the trajectory $(k_i)_{i\in\mathbb{N}}$ of $k$ under $p$ satisfies

$$
k_i\notin G_i(p_{\geq i})\qquad\text{for every }i\in\mathbb{N}.
$$
:::

:::{prf:proof}
Fix an uncountable set $\Lambda$, whose elements are called letters, and let $Y$, its topology, and $\sigma\colon Y\to Y$ be as in
{prf:ref}`lem-prefix-topology-baire`. The idea is to read a sequence of maps from an array: the map $p_j$ follows the occurrences of the
letters of the row $j$ in the row $j+1$, so that a trajectory follows one letter through all rows.

*Maps from arrays.* For $j,t,L\in\mathbb{N}$ let $D_{j,t,L}$ be the set of all $x\in Y$ such that $x_{j+1}(u)=x_j(t)$ for some $u\geq L$.
This set is open, because the condition for one $u$ depends only on one entry in each of two rows. It is dense: inside a given box one can
first prescribe $x_j(t)$, if it is not prescribed yet, and then extend the prescribed segment of the row $j+1$ up to a place $u\geq L$
outside it, with the letter $x_j(t)$ at $u$. Hence $C=\bigcap_{j,t,L}D_{j,t,L}$ is comeagre in $Y$, and it is a Borel set. For $x\in C$ and
$j\in\mathbb{N}$ let $p_j\colon\mathbb{N}\to\mathbb{N}$ be given by

$$
\begin{aligned}
p_j(0)&=\min\{u:x_{j+1}(u)=x_j(0)\},\\
p_j(t+1)&=\min\{u>p_j(t):x_{j+1}(u)=x_j(t+1)\}.
\end{aligned}
$$

These numbers exist by the definition of $C$, and $p_j$ is strictly increasing. Let $\pi(x)=(p_0,p_1,\dots)\in\Omega^{\mathbb{N}}$. The map
$\pi\colon C\to\Omega^{\mathbb{N}}$ is continuous, because the value $p_j(t)$ is determined by finite initial segments of the rows $j$ and
$j+1$. By construction

$$
x_{j+1}(p_j(t))=x_j(t)\qquad(x\in C,\ j,t\in\mathbb{N}).
$$ (eq-letters-along-trajectories)

If $x\in C$, then $\sigma(x)\in C$, since the conditions for the rows of $\sigma(x)$ are among those for the rows of $x$. The maps that are
read from $\sigma^i(x)$ are $p_i,p_{i+1},\dots$, so

$$
\pi(\sigma^i(x))=\pi(x)_{\geq i}\qquad(x\in C,\ i\in\mathbb{N}).
$$ (eq-suffixes-of-arrays)

*Constant choices on boxes.* For $i\in\mathbb{N}$ let $B_i(x)=G_i(\pi(x))$ for $x\in C$, and $B_i(x)=\emptyset$ for $x\in Y\setminus C$. For
every finite set $F$ the set $\{x\in Y:B_i(x)=F\}$ is Borel in $Y$, so it has the Baire property ({prf:ref}`prop-baire-property`). We claim
that for every $i$ and every box $V$ there are a box $V'\subseteq V$ and a finite set $J\subseteq\mathbb{N}$ such that $\{x\in V':B_i(x)\neq
J\}$ is meagre. The box $V$ is a nonempty open subset of a Baire space, so it is not meagre ({prf:ref}`prop-baire-space-equivalences`). It
is the union of the countably many sets $A_F=\{x\in V:B_i(x)=F\}$, so some set $A_J$ is not meagre. It has the Baire property, so there is
an open set $O$ such that $A_J\setminus O$ and $O\setminus A_J$ are meagre. If $O\cap V$ were empty, then $A_J=A_J\setminus O$ would be
meagre. So there is a box $V'\subseteq O\cap V$, and $\{x\in V':B_i(x)\neq J\}=V'\setminus A_J\subseteq O\setminus A_J$ is meagre.

*A decreasing sequence of boxes.* We choose boxes $V^0\supseteq V^1\supseteq\cdots$ and finite sets $J_0,J_1,\ldots\subseteq\mathbb{N}$. Let
$V^0=Y$. If $V^i$ is given, then $\sigma^i(V^i)$ is a box. By the claim there are a box $V'\subseteq\sigma^i(V^i)$ and a finite set $J_i$
such that $\{y\in V':B_i(y)\neq J_i\}$ is meagre. This remains true if the box $V'$ is made smaller, so we can suppose that the prescribed
segment of its row $0$ contains all places $t\in J_i$. Let

$$
V^{i+1}=\{x\in V^i:\sigma^i(x)\in V'\}.
$$

This is the box whose rows $0,\dots,i-1$ are prescribed as in $V^i$, and whose row $i+j$ is prescribed as the row $j$ of $V'$, for every
$j\in\mathbb{N}$. So the prescribed segment of the row $j$ is changed only in the steps $i\leq j$, and it is the same in all boxes $V^{i}$
with $i>j$. Therefore $V=\bigcap_iV^i$ is again a box.

*The trajectory.* Only countably many letters occur in the prescribed segments of $V$. Let $\alpha\in\Lambda$ be a letter that does not
occur in them, let $k$ be the length of the prescribed segment of the row $0$ of $V$, and let $V^*=\{x\in V:x_0(k)=\alpha\}$, which is a
box. For every $i$ the set

$$
M_i=\{x\in V:B_i(\sigma^i(x))\neq J_i\}
$$

is contained in the preimage under $\sigma^i$ of a meagre set, so it is meagre by {prf:ref}`prop-meagre`(5), because $\sigma^i$ is
continuous and open. Since $V^*$ is not meagre and $C$ is comeagre, there is $x\in V^*\cap C$ that belongs to no $M_i$. Let $p=\pi(x)$, and
let $(k_i)$ be the trajectory of $k$ under $p$. By {eq}`eq-suffixes-of-arrays`,

$$
G_i(p_{\geq i})=G_i(\pi(\sigma^i(x)))=B_i(\sigma^i(x))=J_i\qquad\text{for every }i.
$$

By {eq}`eq-letters-along-trajectories`, $x_{i+1}(k_{i+1})=x_{i+1}(p_i(k_i))=x_i(k_i)$ for every $i$, so $x_i(k_i)=x_0(k)=\alpha$ for every
$i$. But if $t\in J_i$, then the place $t$ is in the prescribed segment of the row $i$ of $V^{i+1}$, and hence of $V$, so
$x_i(t)\neq\alpha$. Therefore $k_i\notin J_i=G_i(p_{\geq i})$ for every $i$.
:::

:::{prf:remark} The hypotheses on the choice of the finite sets
:label: rem-trajectory-selection-hypotheses

Three observations show what {prf:ref}`lem-trajectory-selection` depends on.

1. The finite set at time $i$ depends only on the maps that are applied from time $i$ on. If it were allowed to depend on all of $p$, the
   lemma would be false. For the set of the places at time $i$ of the trajectories of $0,1,\dots,i$ under $p$ depends continuously on
   $p_0,\dots,p_{i-1}$, and it contains the place at time $i$ of the trajectory of $k$ for all $i\geq k$.
1. The set of the sequences $p$ with the property of the lemma can be meagre in $\Omega^{\mathbb{N}}$, so $p$ cannot be found by a category
   argument in this space. Let $G_i(q)=\{0,1,\dots,q_0(0)\}$ for all $i$, so that $G_i(p_{\geq i})=\{0,1,\dots,p_i(0)\}$. For
   $k,n\in\mathbb{N}$ let $O_{k,n}$ be the set of all $p$ for which the trajectory $(k_i)$ of $k$ satisfies $k_i\leq p_i(0)$ for some $i\geq
   n$. This set is open, because $k_i$ depends on finitely many values of $p_0,\dots,p_{i-1}$. It is dense: a basic open set restricts only
   $p_0,\dots,p_{i-1}$ for some $i\geq n$; choose these maps in the set, and then $p_i$ with $p_i(0)\geq k_i$. So for all $p$ in the
   comeagre set $\bigcap_{k,n}O_{k,n}$, every trajectory meets the chosen sets infinitely often.
1. For every Borel probability measure $\nu$ on $\Omega^{\mathbb{N}}$ the maps $G_i$ can be chosen such that this set is a null set of
   $\nu$. For each $i$ there is a number $M_i$ such that, with $\nu$-probability at least $1-2^{-i}$, the trajectories of $0,1,\dots,i$ are
   in $\{0,1,\dots,M_i\}$ at time $i$. By {prf:ref}`lem-finite-membership`, for $\nu$-almost every $p$ every trajectory meets the constant
   sets $G_i=\{0,1,\dots,M_i\}$ for all sufficiently large $i$.
:::

(sec-changing-one-term-of-a-sequence)=
## Changing one term of a sequence

A Borel map on $2^{\mathbb{N}}$ with countable fibres detects, for most sequences, that a term far out has been changed.

:::{prf:lemma} Countable-to-one maps detect changes of a term
:label: lem-bit-flip-difference

Let $f\colon2^{\mathbb{N}}\to Z$ be a Borel map to a standard Borel space such that $f^{-1}(z)$ is countable for every $z\in Z$. Let
$\lambda$ be the fair measure on $2^{\mathbb{N}}$, that is, the product measure for which every term is $0$ or $1$ with probability $1/2$
each, and let $s_j\colon2^{\mathbb{N}}\to2^{\mathbb{N}}$ be the map that changes the term with the index $j$ of a sequence and no other
term. Then

$$
\lim_{j\to\infty}\lambda(\{b\in2^{\mathbb{N}}:f(b)\neq f(s_j(b))\})=1.
$$
:::

:::{prf:proof}
The set $P=\{(z,b)\in Z\times2^{\mathbb{N}}:f(b)=z\}$ is Borel, and its sections $P_z=f^{-1}(z)$ are countable. By
{prf:ref}`thm-lusin-novikov`, $P=\bigcup_nP_n$, where $P_n$ is the graph of a Borel map $g_n\colon Z_n\to2^{\mathbb{N}}$ on a Borel set
$Z_n\subseteq Z$. For $b\in2^{\mathbb{N}}$ let $r(b)$ be the least $n$ with $(f(b),b)\in P_n$, that is, with $f(b)\in Z_n$ and
$g_n(f(b))=b$. The map $r\colon2^{\mathbb{N}}\to\mathbb{N}$ is Borel. If $f(b)=f(b')$ and $r(b)=r(b')=n$, then $b=g_n(f(b))=g_n(f(b'))=b'$.
Since $s_j(b)\neq b$, it follows that

$$
r(b)=r(s_j(b))\implies f(b)\neq f(s_j(b)).
$$ (eq-flip-and-index)

We show next that $\lambda(A\mathbin{\triangle}s_j(A))\to0$ as $j\to\infty$, for every Borel set $A\subseteq2^{\mathbb{N}}$. Let
$\varepsilon>0$. The sets that depend on finitely many terms form an algebra that generates the Borel sets. By
{prf:ref}`thm-approximation-by-generators` there is such a set $B$ with $\lambda(A\mathbin{\triangle}B)<\varepsilon$. For all $j$ larger
than the indices of these terms, $s_j(B)=B$. The map $s_j$ is a bijection equal to its inverse, and it preserves $\lambda$
({prf:ref}`prop-rules-for-infinite-products`(3)). So

$$
\lambda(A\mathbin{\triangle}s_j(A))\leq\lambda(A\mathbin{\triangle}B)+\lambda(s_j(B)\mathbin{\triangle}s_j(A))<2\varepsilon .
$$

Let $A_n=\{b:r(b)=n\}$. If $b\in A_n\cap s_j(A_n)$, then $r(b)=n=r(s_j(b))$. So for every $N\in\mathbb{N}$

$$
\lambda(\{b:r(b)=r(s_j(b))\})\geq\sum_{n<N}\lambda(A_n\cap s_j(A_n))\geq\sum_{n<N}\bigl(\lambda(A_n)-\lambda(A_n\mathbin{\triangle}s_j(A_n))\bigr).
$$

For $j\to\infty$ the right-hand side tends to $\sum_{n<N}\lambda(A_n)$, and this sum tends to $1$ for $N\to\infty$. Hence the left-hand side
tends to $1$, and {eq}`eq-flip-and-index` gives the result.
:::

(sec-transport-map)=
## The transport map

The points of the space on which the example is defined consist of two arrays. The rows of the first array, the control rows, contain
instructions, and the rows of the second one, the data rows, contain zeros and ones. The map moves the terms of the first data row to the
places that the first control row prescribes, adds the result to the second data row, and deletes the first row of both arrays.

:::{prf:definition} Transport map
:label: def-transport-map

Let $\mathcal{A}=\prod_{k\in\mathbb{N}}\{0,1,\dots,2^{k+1}-1\}$ be the space of all sequences $c$ of natural numbers with $c(k)<2^{k+1}$ for
all $k$, with the product of the discrete topologies.

1. Let $c\in\mathcal{A}$. For $j\in\mathbb{N}$ let $\tau_c(j)$ be the least $k\geq j$ with $c(k)=j$, if there is such a $k$; otherwise
   $\tau_c(j)$ is not defined. Since $c(\tau_c(j))=j$, the partial map $\tau_c$ is injective. For $b\in2^{\mathbb{N}}$ let
   $R_c(b)\in2^{\mathbb{N}}$ be the sequence with $R_c(b)(\tau_c(j))=b(j)$ for every $j$ in the domain of $\tau_c$, and with $R_c(b)(k)=0$
   for every $k$ that is not a value of $\tau_c$.
1. Let $X=\mathcal{A}^{\mathbb{N}}\times(2^{\mathbb{N}})^{\mathbb{N}}$ with the product topology. A point $(a,d)$ of $X$ consists of the
   *control rows* $a_i\in\mathcal{A}$ and the *data rows* $d_i\in2^{\mathbb{N}}$, with $i\in\mathbb{N}$. The *transport map* $T\colon X\to
   X$ is

   $$
     T(a,d)=\bigl((a_1,a_2,a_3,\dots),(d_1\oplus R_{a_0}(d_0),d_2,d_3,\dots)\bigr),
   $$

   where $b\oplus b'$ is the sum of $b,b'\in2^{\mathbb{N}}$ modulo $2$ in every term.
1. Let $E$ be the equivalence relation on $X$ by which two points are equivalent if they differ in only finitely many of the entries
   $a_i(k)$ and $d_i(k)$ with $i,k\in\mathbb{N}$.
1. Let $m$ be the product measure on $X$ for which every entry is uniformly distributed, the entry $a_i(k)$ in $\{0,1,\dots,2^{k+1}-1\}$,
   and the entry $d_i(k)$ in $\{0,1\}$.
1. Write every number $a_i(k)<2^{k+1}$ with $k+1$ binary digits, and fix a bijection of $\mathbb{N}$ with the countable set that consists of
   the places of all these digits and the places of all entries $d_i(k)$. The *coding* $\beta\colon X\to2^{\mathbb{N}}$ maps a point to the
   sequence of its digits and data entries in the order given by this bijection.
:::

For example, let $c(2j)=j$ and $c(2j+1)=2j+2$ for all $j$. Then $\tau_c(j)=2j$ for all $j$, and $R_c(b)=(b(0),0,b(1),0,b(2),0,\dots)$. If
$c(k)=k+1$ for all $k$, then $\tau_c$ is nowhere defined, and $R_c(b)=0$ for all $b$.

:::{prf:lemma} Properties of the transport map
:label: lem-transport-map

Let $X$, $T$, $E$, $m$, and $\beta$ be as in {prf:ref}`def-transport-map`. Let $K=\mathcal{A}\times2^{\mathbb{N}}$, and let $S$ be the shift
of $K^{\mathbb{N}}$, $S(z)_i=z_{i+1}$.

1. The space $K$ is homeomorphic to $2^{\mathbb{N}}$. The coding $\beta$ is a homeomorphism of $X$ onto $2^{\mathbb{N}}$, it takes $m$ to
   the fair measure on $2^{\mathbb{N}}$, the product measure for which every term is $0$ or $1$ with probability $1/2$ each, and
   $x\mathrel{E}y$ if and only if $\beta(x)\mathrel{E_0}\beta(y)$, for all $x,y\in X$.
1. $T$ is continuous, and $x\mathrel{E}y$ implies $T(x)\mathrel{E}T(y)$ for all $x,y\in X$.
1. For $x=(a,d)\in X$ let $b_0=d_0$ and $b_{i+1}=d_{i+1}\oplus R_{a_i}(b_i)$ for $i\in\mathbb{N}$, and let
   $\Theta(x)=((a_i,b_i))_{i\in\mathbb{N}}$. Then $\Theta$ is a homeomorphism of $X$ onto $K^{\mathbb{N}}$ with $\Theta\circ
   T=S\circ\Theta$, and for every $r\in\mathbb{N}$

   $$
     T^r(a,d)=\bigl((a_r,a_{r+1},a_{r+2},\dots),(b_r,d_{r+1},d_{r+2},\dots)\bigr).
   $$
1. $T$ is open and maps $X$ onto $X$, and $T^{-1}(x)$ is uncountable for every $x\in X$. For every $r\in\mathbb{N}$ there is a continuous
   map $\varrho_r\colon X\to X$ such that $T^r(\varrho_r(x))=x$ for all $x\in X$.
1. $T$ preserves $m$.
:::

:::{prf:proof}
(1) The binary digits give a bijection of $\{0,1,\dots,2^{k+1}-1\}$ with $\{0,1\}^{k+1}$, which takes the uniform measure to the uniform
measure, that is, to the product of $k+1$ uniform measures on $\{0,1\}$. So $\mathcal{A}$ and $K$ are homeomorphic to products of countably
many copies of $\{0,1\}$, that is, to $2^{\mathbb{N}}$, and $\beta$ is a homeomorphism. By {prf:ref}`prop-rules-for-infinite-products`(3)
and (4) it takes $m$ to the fair measure. Two points of $X$ differ in finitely many entries if and only if they differ in finitely many
digits and data entries.

(2) Let $c,c'\in\mathcal{A}$ and $b,b'\in2^{\mathbb{N}}$. Whether a given $k$ is a value $\tau_c(j)$ depends only on $c(0),\dots,c(k)$, and
if it is, then $j=c(k)\leq k$. So $R_c(b)(k)$ depends only on the first $k+1$ terms of $c$ and of $b$. Hence $R_c(b)$ depends continuously
on $(c,b)$, and $T$ is continuous.

Suppose that the set $F$ of the $k$ with $c(k)\neq c'(k)$ and the set $D$ of the $j$ with $b(j)\neq b'(j)$ are finite. We show that $R_c(b)$
and $R_{c'}(b')$ differ in only finitely many terms. Let $J=D\cup\{c(k):k\in F\}\cup\{c'(k):k\in F\}$, a finite set. If $j\notin J$, then
the sets $\{k:c(k)=j\}$ and $\{k:c'(k)=j\}$ are disjoint from $F$, so they are equal, and $\tau_c(j)=\tau_{c'}(j)$, where both sides may be
undefined. Let $k$ be a number that is not of the form $\tau_c(j)$ or $\tau_{c'}(j)$ with $j\in J$; all but finitely many $k$ are such. If
$k=\tau_c(j)$ or $k=\tau_{c'}(j)$, then $j\notin J$, so $k=\tau_c(j)=\tau_{c'}(j)$ and $R_c(b)(k)=b(j)=b'(j)=R_{c'}(b')(k)$. If $k$ is a
value of neither map, both terms are $0$.

If $(a,d)\mathrel{E}(a',d')$, apply this to $c=a_0$, $c'=a'_0$, $b=d_0$, and $b'=d'_0$. It follows that $d_1\oplus R_{a_0}(d_0)$ and
$d'_1\oplus R_{a'_0}(d'_0)$ differ in only finitely many terms, so $T(a,d)\mathrel{E}T(a',d')$.

(3) The map $\Theta$ is continuous, and it has the continuous inverse that maps $((a_i,b_i))_i$ to the point $(a,d)$ with $d_0=b_0$ and
$d_{i+1}=b_{i+1}\oplus R_{a_i}(b_i)$. Let $T(a,d)=(a',d')$ and $\Theta(a',d')=((a'_i,b'_i))_i$. Then $a'_i=a_{i+1}$ and $b'_0=d'_0=d_1\oplus
R_{a_0}(d_0)=b_1$. If $b'_i=b_{i+1}$, then $b'_{i+1}=d'_{i+1}\oplus R_{a'_i}(b'_i)=d_{i+2}\oplus R_{a_{i+1}}(b_{i+1})=b_{i+2}$. So
$\Theta(T(a,d))=S(\Theta(a,d))$. Hence $T^r(a,d)=\Theta^{-1}(((a_{r+i},b_{r+i}))_i)$. By the formula for $\Theta^{-1}$ its first data row is
$b_r$, and its data row with the index $i+1$ is $b_{r+i+1}\oplus R_{a_{r+i}}(b_{r+i})=d_{r+i+1}$.

(4) The shift $S$ is open, since it maps a basic open set $\prod_iU_i$, with $U_i=K$ for all but finitely many $i$ and all $U_i$ nonempty,
onto $\prod_iU_{i+1}$. It is onto, and $S^{-1}(z)=\{(w,z_0,z_1,\dots):w\in K\}$ is uncountable. By (3) the same holds for $T$. Fix $w\in K$,
and let $\zeta_r(z)=(w,\dots,w,z_0,z_1,\dots)$ with $r$ terms $w$ in front. Then $S^r\circ\zeta_r$ is the identity, and
$\varrho_r=\Theta^{-1}\circ\zeta_r\circ\Theta$ has the required property.

(5) Let $\nu$ be the product of the uniform measures on $K$, that is, on the entries of one control row and one data row. Identify $X$ with
$K^{\mathbb{N}}$ by $(a,d)\mapsto((a_i,d_i))_i$. Then $m$ is the product $\nu^{\otimes\mathbb{N}}$ by
{prf:ref}`prop-rules-for-infinite-products`(4), and $\Theta$ is the map of $K^{\mathbb{N}}$ into itself that sends $((a_i,d_i))_i$ to
$((a_i,b_i))_i$. We show that it preserves $m$.

For $n\in\mathbb{N}$ let $m_n$ be the product of $n+1$ copies of $\nu$ on $K^{n+1}$. The terms $(a_i,b_i)$ with $i\leq n$ depend only on the
terms $(a_i,d_i)$ with $i\leq n$, so they define a map $\Theta_n\colon K^{n+1}\to K^{n+1}$. The map $\Theta_0$ is the identity. For $y\in
K^{n+1}$ let $g(y)=R_{a_n}(b_n)$, where $(a_n,b_n)$ is the last term of $\Theta_n(y)$. Then

$$
\Theta_{n+1}(y,(a,d))=\bigl(\Theta_n(y),(a,d\oplus g(y))\bigr)\qquad(y\in K^{n+1},\ (a,d)\in K).
$$

For fixed $e\in2^{\mathbb{N}}$ the map $d\mapsto d\oplus e$ preserves the fair measure, because it exchanges $0$ and $1$ in some terms and
leaves the other terms unchanged ({prf:ref}`prop-rules-for-infinite-products`(3)). So $(a,d)\mapsto(a,d\oplus g(y))$ preserves $\nu$ for
every $y$, by {prf:ref}`prop-rules-for-product-measures`(2). By {prf:ref}`prop-skew-products`, if $\Theta_n$ preserves $m_n$, then
$\Theta_{n+1}$ preserves $m_{n+1}=m_n\otimes\nu$. By induction $\Theta_n$ preserves $m_n$ for all $n$.

For a Borel set $B\subseteq K^{n+1}$ let $[B]$ be the set of all $z\in K^{\mathbb{N}}$ with $(z_0,\dots,z_n)\in B$. Then
$\Theta^{-1}([B])=[\Theta_n^{-1}(B)]$. By {prf:ref}`prop-rules-for-infinite-products`(2),

$$
m(\Theta^{-1}([B]))=m_n(\Theta_n^{-1}(B))=m_n(B)=m([B]).
$$

The sets $[B]$ form a $\pi$-system that generates the Borel sets of $K^{\mathbb{N}}$ ({prf:ref}`prop-borel-sets-of-products` and
{prf:ref}`prop-maps-into-products`). So $\Theta$ preserves $m$, by {prf:ref}`prop-measure-preserving-on-generators`. The shift $S$ preserves
$m$ by {prf:ref}`prop-rules-for-infinite-products`(2). Since $T=\Theta^{-1}\circ S\circ\Theta$, $T$ preserves $m$ by
{prf:ref}`prop-rules-for-measure-preserving-maps`.
:::

The control rows can prescribe any strictly increasing map. The following notation describes the points of $X$ whose control rows prescribe
a given sequence of such maps from a certain time on, and prescribe nothing before that time.

:::{prf:definition} Prescribed transports
:label: def-prescribed-transports

Let $P=(2^{\mathbb{N}})^{\mathbb{N}}$, and let $\mu$ be the product measure on $P$ for which every entry is $0$ or $1$ with probability
$1/2$ each. Let $j\in\mathbb{N}$, and let $p$ be an element of the space $\Omega$ of {prf:ref}`def-trajectories-of-increasing-maps`.

1. The map $F_j\colon P\to P$ changes the term with the index $j$ of the row $0$ and no other entry.
1. For $b\in2^{\mathbb{N}}$ let $W_p(b)\in2^{\mathbb{N}}$ be the sequence with $W_p(b)(p(l))=b(l)$ for all $l\in\mathbb{N}$, and with
   $W_p(b)(k)=0$ for every $k$ that is not a value of $p$. Let $U_p\colon P\to P$ be the map

   $$
     U_p(d)=(d_1\oplus W_p(d_0),d_2,d_3,\dots).
   $$
1. Let $c_p(p(l))=l$ for all $l\in\mathbb{N}$, and $c_p(k)=k+1$ for every $k$ that is not a value of $p$. Let $\bar{e}(k)=k+1$ for all
   $k\in\mathbb{N}$. Since $l\leq p(l)<2^{p(l)+1}$ and $k+1<2^{k+1}$ for all $l,k\in\mathbb{N}$, the sequences $c_p$ and $\bar{e}$ belong to
   $\mathcal{A}$.
1. For $i\in\mathbb{N}$, $q=(q_0,q_1,\dots)\in\Omega^{\mathbb{N}}$, and $d\in P$ let $L_i(q,d)$ be the point of $X$ with the control rows
   $\bar{e},\dots,\bar{e},c_{q_0},c_{q_1},\dots$ and the data rows $0,\dots,0,d_0,d_1,\dots$, with $i$ rows $\bar{e}$ and $i$ rows $0$ in
   front.
:::

:::{prf:lemma} Rules for prescribed transports
:label: lem-transport-identities

In the notation of {prf:ref}`def-transport-map` and {prf:ref}`def-prescribed-transports`, let $p\in\Omega$, $q\in\Omega^{\mathbb{N}}$, $d\in
P$, and $i,j\in\mathbb{N}$.

1. The sequences $c_p$ and $\bar{e}$ belong to $\mathcal{A}$, and $R_{c_p}(b)=W_p(b)$ and $R_{\bar{e}}(b)=0$ for all $b\in2^{\mathbb{N}}$.
1. $U_p$ preserves $\mu$, and $U_p\circ F_j=F_{p(j)}\circ U_p$.
1. The maps $L_i\colon\Omega^{\mathbb{N}}\times P\to X$ and $\Omega\times P\to P$, $(p,d)\mapsto U_p(d)$, are continuous. Moreover
   $T^i(L_i(q,d))=L_0(q,d)$, $T(L_0(q,d))=L_0(q_{\geq1},U_{q_0}(d))$, and

   $$
     T^{i+1}(L_i(q,d))=T^{i+1}(L_{i+1}(q_{\geq1},U_{q_0}(d))).
   $$
:::

:::{prf:proof}
(1) A strictly increasing map $p$ of $\mathbb{N}$ satisfies $p(l)\geq l$ for all $l$. So $c_p(p(l))=l\leq p(l)<2^{p(l)+1}$. Also
$k+1<2^{k+1}$ for all $k\in\mathbb{N}$. Hence $c_p,\bar{e}\in\mathcal{A}$. There is no $k$ with $\bar{e}(k)\leq k$, so $\tau_{\bar{e}}$ is
nowhere defined, and $R_{\bar{e}}(b)=0$. The numbers $k$ with $c_p(k)\leq k$ are the values $k=p(l)$ of $p$, and $c_p(p(l))=l$. So for every
$j$ the only $k\geq j$ with $c_p(k)=j$ is $p(j)$. Thus $\tau_{c_p}=p$, and $R_{c_p}(b)=W_p(b)$.

(2) Let $b\in2^{\mathbb{N}}$. The sequence $W_p(s_j(b))$ differs from $W_p(b)$ exactly in the term with the index $p(j)$. So $U_p(F_j(d))$
differs from $U_p(d)$ exactly in the term with the index $p(j)$ of the row $0$. By {prf:ref}`prop-rules-for-infinite-products`(4), $\mu$ is
the product of the measures $\lambda$ on $2^{\mathbb{N}}$ and $\mu$ on $P$, if $d$ is identified with $(d_0,(d_1,d_2,\dots))$. For fixed
$d_0$ the map $(d_1,d_2,d_3,\dots)\mapsto(d_1\oplus W_p(d_0),d_2,d_3,\dots)$ preserves $\mu$, because it only exchanges $0$ and $1$ in some
of the entries ({prf:ref}`prop-rules-for-infinite-products`(3)). So for every Borel set $B\subseteq P$, by {prf:ref}`thm-tonelli`,

$$
\begin{aligned}
\mu(U_p^{-1}(B))&=\int_{2^{\mathbb{N}}}\mu(\{(d_1,d_2,\dots):(d_1\oplus W_p(d_0),d_2,\dots)\in B\})\,d\lambda(d_0)\\
&=\int_{2^{\mathbb{N}}}\mu(B)\,d\lambda=\mu(B).
\end{aligned}
$$

(3) Since $p(l)\geq l$, the number $c_p(k)$ depends only on $p(0),\dots,p(k)$. So $c_p$ depends continuously on $p$, and $L_i$ is
continuous. Likewise $W_p(b)(k)$ depends only on $p(0),\dots,p(k)$ and $b(0),\dots,b(k)$, so $U_p(d)$ depends continuously on $(p,d)$. If
$i\geq1$, then the first control row of $L_i(q,d)$ is $\bar{e}$, so by (1) the map $T$ only deletes the first row of both arrays, and
$T(L_i(q,d))=L_{i-1}(q,d)$. This gives $T^i(L_i(q,d))=L_0(q,d)$. The point $L_0(q,d)$ has the control rows $c_{q_0},c_{q_1},\dots$ and the
data rows $d_0,d_1,\dots$, so by (1) the point $T(L_0(q,d))$ has the control rows $c_{q_1},c_{q_2},\dots$ and the data rows $d_1\oplus
W_{q_0}(d_0),d_2,\dots$, that is, $T(L_0(q,d))=L_0(q_{\geq1},U_{q_0}(d))$. Hence

$$
T^{i+1}(L_i(q,d))=T(L_0(q,d))=L_0(q_{\geq1},U_{q_0}(d))=T^{i+1}(L_{i+1}(q_{\geq1},U_{q_0}(d))).
$$
:::

:::{prf:lemma} Eventual equality in the first data row
:label: lem-transport-slice

In the notation of {prf:ref}`def-transport-map` and {prf:ref}`def-prescribed-transports`, let $i\in\mathbb{N}$, $q\in\Omega^{\mathbb{N}}$,
and $d_1,d_2,\ldots\in2^{\mathbb{N}}$, and for $b\in2^{\mathbb{N}}$ let $x_b=L_i(q,(b,d_1,d_2,\dots))\in X$. Let $b,b'\in2^{\mathbb{N}}$.

1. For every $n\geq i$ the points $T^n(x_b)$ and $T^n(x_{b'})$ have the same control rows and, apart from the row $0$, the same data rows.
   Their data rows with the index $0$ differ in exactly as many terms as $b$ and $b'$, finitely many or infinitely many.
1. $x_b\mathrel{E_0(E,T)}x_{b'}$ if and only if $b\mathrel{E_0}b'$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-transport-identities`(3), $T^{i+r}(x_b)=T^r(L_0(q,(b,d_1,d_2,\dots)))$ is the point $L_0(q_{\geq r},d^r)$ with
$d^r=(b_r,d_{r+1},d_{r+2},\dots)$, where $b_0=b$ and $b_{r+1}=d_{r+1}\oplus W_{q_r}(b_r)$. Define $b'_r$ from $b'$ in the same way. The map
$W_{q_r}$ is additive, so

$$
b_{r+1}\oplus b'_{r+1}=W_{q_r}(b_r)\oplus W_{q_r}(b'_r)=W_{q_r}(b_r\oplus b'_r).
$$

Since $q_r$ is injective, $W_{q_r}(e)$ has as many terms $1$ as $e$, for every $e\in2^{\mathbb{N}}$. By induction $b_r\oplus b'_r$ has as
many terms $1$ as $b\oplus b'$.

(2) If $b\mathrel{E_0}b'$, then $x_b$ and $x_{b'}$ differ in only finitely many entries, so $x_b\mathrel{E}x_{b'}$, and hence
$x_b\mathrel{E_0(E,T)}x_{b'}$. Conversely, let $T^n(x_b)\mathrel{E}T^n(x_{b'})$ for some $n$. Since $T$ preserves $E$
({prf:ref}`lem-transport-map`(2)), we can suppose that $n\geq i$. By (1), $b$ and $b'$ differ in as many terms as the first data rows of
$T^n(x_b)$ and $T^n(x_{b'})$, that is, in finitely many terms.
:::

(sec-union-that-is-not-hypersmooth)=
## A union that is not hypersmooth

:::{prf:theorem} Extensions of $E_0$ that are not hypersmooth
:label: thm-union-not-hypersmooth

Let $T\colon X\to X$ be the transport map and $\beta\colon X\to2^{\mathbb{N}}$ the coding of {prf:ref}`def-transport-map`. The map
$\widehat{T}=\beta\circ T\circ\beta^{-1}$ of $2^{\mathbb{N}}$ into itself has the following properties.

1. $\widehat{T}$ is continuous, open, and onto, and it is topologically conjugate to the shift of $(2^{\mathbb{N}})^{\mathbb{N}}$: there is
   a homeomorphism $\Phi\colon2^{\mathbb{N}}\to(2^{\mathbb{N}})^{\mathbb{N}}$ with $\Phi(\widehat{T}(x))_i=\Phi(x)_{i+1}$ for all
   $x\in2^{\mathbb{N}}$ and $i\in\mathbb{N}$.
1. $x\mathrel{E_0}y$ implies $\widehat{T}(x)\mathrel{E_0}\widehat{T}(y)$ for all $x,y\in2^{\mathbb{N}}$, so $\widehat{T}$ is an endomorphism
   of $E_0$, and $\widehat{T}$ preserves the fair measure on $2^{\mathbb{N}}$, the product measure for which every term is $0$ or $1$ with
   probability $1/2$ each.
1. The equivalence relations $E_0(E_0,\widehat{T})$ and $E_t(E_0,\widehat{T})$ are $F_\sigma$ subsets of
   $2^{\mathbb{N}}\times2^{\mathbb{N}}$, and neither of them is hypersmooth.
:::

:::{prf:proof}
By {prf:ref}`lem-transport-map`(1), $\beta$ is an isomorphism of $E$ with $E_0$ and takes $m$ to the fair measure. So (2) is
{prf:ref}`lem-transport-map`(2) and (5). Let $K$ and $\Theta$ be as in this lemma, let $\gamma\colon K\to2^{\mathbb{N}}$ be a homeomorphism,
and let $\Phi(x)_i=\gamma(\Theta(\beta^{-1}(x))_i)$. Then {prf:ref}`lem-transport-map`(3) and (4) give (1). The relation $E_0$ is the union
over $n$ of the closed sets of all pairs $(x,y)$ with $x(k)=y(k)$ for all $k\geq n$. So it is $F_\sigma$, and both extensions are $F_\sigma$
by {prf:ref}`prop-endomorphism-extension-basic`(3).

Write $H=E_0(E,T)$, an equivalence relation on $X$. The homeomorphism $\beta$ takes it to $E_0(E_0,\widehat{T})$. So it remains to show that
$H$ is not hypersmooth: then $E_0(E_0,\widehat{T})$ is not hypersmooth by {prf:ref}`prop-hypersmooth-closure`(1), and $E_t(E_0,\widehat{T})$
is not hypersmooth by {prf:ref}`cor-unequal-iterates-hypersmooth`.

Suppose that $H$ is the union of smooth equivalence relations $Q_0\subseteq Q_1\subseteq\cdots$, and let $h_n\colon X\to2^{\mathbb{N}}$ be a
Borel reduction of $Q_n$ to equality. Then, for all $x,y\in X$,

$$
\begin{aligned}
x\mathrel{H}y&\implies h_n(x)=h_n(y)\text{ for all sufficiently large }n,
\end{aligned}
$$ (eq-classifiers-agree-eventually)

$$
\begin{aligned}
h_n(x)=h_n(y)\text{ for some }n&\implies x\mathrel{H}y.
\end{aligned}
$$ (eq-classifiers-separate)

We use the notation of {prf:ref}`def-prescribed-transports`.

*Two probabilities.* For $i,n,j\in\mathbb{N}$ and $q\in\Omega^{\mathbb{N}}$ let

$$
\begin{aligned}
\delta_{i,n}(q,j)&=\mu(\{d\in P:h_n(L_i(q,d))\neq h_n(L_i(q,F_j(d)))\}),\\
\varepsilon_{i,n}(q)&=\mu(\{d\in P:h_n(L_i(q,d))\neq h_n(L_{i+1}(q_{\geq1},U_{q_0}(d)))\}).
\end{aligned}
$$

The first one is the probability that $h_n$ detects a change of the term with the index $j$ in the data row $i$ of $L_i(q,d)$, which is
$d_0$. By {prf:ref}`lem-transport-identities`(3), the pairs $(q,d)$ for which the conditions in braces hold form Borel subsets of
$\Omega^{\mathbb{N}}\times P$, whose Borel sets are the product $\sigma$-algebra ({prf:ref}`prop-borel-sets-of-products`). So
$\delta_{i,n}(q,j)$ and $\varepsilon_{i,n}(q)$ are Borel functions of $q$, by {prf:ref}`lem-measures-of-sections`. We show that, for all
$i,n,j\in\mathbb{N}$ and $q\in\Omega^{\mathbb{N}}$,

$$
\begin{aligned}
\lim_{n\to\infty}\delta_{i,n}(q,j)&=0,
\end{aligned}
$$ (eq-detection-late-classifier)

$$
\begin{aligned}
\lim_{j\to\infty}\delta_{i,n}(q,j)&=1,
\end{aligned}
$$ (eq-detection-late-term)

$$
\begin{aligned}
\lim_{n\to\infty}\varepsilon_{i,n}(q)&=0,
\end{aligned}
$$ (eq-padding-error)

$$
\begin{aligned}
|\delta_{i,n}(q,j)-\delta_{i+1,n}(q_{\geq1},q_0(j))|&\leq2\varepsilon_{i,n}(q).
\end{aligned}
$$ (eq-adjacent-times)

For {eq}`eq-detection-late-classifier`, the points $L_i(q,d)$ and $L_i(q,F_j(d))$ differ in one entry, so they are $H$-equivalent. By
{eq}`eq-classifiers-agree-eventually`, every $d$ belongs to the set that defines $\delta_{i,n}(q,j)$ for only finitely many $n$. So the
indicator functions of these sets tend to $0$ at every point, and {prf:ref}`thm-dominated-convergence` gives the limit of their integrals.
Likewise, $L_i(q,d)$ and $L_{i+1}(q_{\geq1},U_{q_0}(d))$ are $H$-equivalent by {prf:ref}`lem-transport-identities`(3), and this gives
{eq}`eq-padding-error`.

For {eq}`eq-detection-late-term`, let $d'=(d_1,d_2,\dots)\in P$ and let $f(b)=h_n(L_i(q,(b,d_1,d_2,\dots)))$ for $b\in2^{\mathbb{N}}$. If
$f(b)=f(b')$, then $b\mathrel{E_0}b'$ by {eq}`eq-classifiers-separate` and {prf:ref}`lem-transport-slice`(2). So every fibre of the Borel
map $f$ is contained in a class of $E_0$, and hence it is countable. By {prf:ref}`lem-bit-flip-difference`, the measure

$$
\varphi_j(d')=\lambda(\{b:f(b)\neq f(s_j(b))\})
$$

tends to $1$ as $j\to\infty$, for every $d'\in P$. Since $\mu$ is the product of $\lambda$ for the row $0$ and $\mu$ for the other rows
({prf:ref}`prop-rules-for-infinite-products`(4)), {prf:ref}`thm-tonelli` gives $\delta_{i,n}(q,j)=\int_P\varphi_j\,d\mu$. This tends to $1$
as $j\to\infty$, by {prf:ref}`thm-dominated-convergence`.

For {eq}`eq-adjacent-times`, write $u(d)=h_n(L_i(q,d))$, $v(d)=h_n(L_{i+1}(q_{\geq1},d))$, and $U=U_{q_0}$. Let $M=\{d:u(d)\neq v(U(d))\}$,
so $\mu(M)=\varepsilon_{i,n}(q)$. If neither $d$ nor $F_j(d)$ belongs to $M$, then $u(d)\neq u(F_j(d))$ if and only if $v(U(d))\neq
v(U(F_j(d)))$, and $U(F_j(d))=F_{q_0(j)}(U(d))$ by {prf:ref}`lem-transport-identities`(2). So the sets

$$
\{d:u(d)\neq u(F_j(d))\}\qquad\text{and}\qquad U^{-1}(\{d:v(d)\neq v(F_{q_0(j)}(d))\})
$$

differ only in points of $M\cup F_j^{-1}(M)$, whose measure is at most $2\varepsilon_{i,n}(q)$, because $F_j$ preserves $\mu$
({prf:ref}`prop-rules-for-infinite-products`(3)). The first set has the measure $\delta_{i,n}(q,j)$. The second one has the measure
$\delta_{i+1,n}(q_{\geq1},q_0(j))$, because $U$ preserves $\mu$.

*The finite sets.* Let $t_i=1-2^{-i-1}$ for $i\in\mathbb{N}$, so that $t_i<t_{i+1}<1$. For $i,n\in\mathbb{N}$ and $q\in\Omega^{\mathbb{N}}$
let

$$
J_{i,n}(q)=\{j\in\mathbb{N}:\delta_{i,n}(q,j)\leq t_i\}.
$$

This set is finite by {eq}`eq-detection-late-term`. Let $N_i(q)$ be the least integer $N\geq i+1$ such that
$2\varepsilon_{i,n}(q)<t_{i+1}-t_i$ for all $n\geq N$, which exists by {eq}`eq-padding-error`. If $n\geq N_i(q)$ and $j\in J_{i,n}(q)$, then
$\delta_{i+1,n}(q_{\geq1},q_0(j))\leq t_i+2\varepsilon_{i,n}(q)<t_{i+1}$ by {eq}`eq-adjacent-times`. So

$$
q_0(j)\in J_{i+1,n}(q_{\geq1})\qquad\text{for all }j\in J_{i,n}(q)\text{ and all }n\geq N_i(q).
$$ (eq-finite-sets-move)

Let

$$
G_i(q)=\bigcup_{i\leq n<N_i(q)}J_{i,n}(q),
$$

which is a finite subset of $\mathbb{N}$. For each $j$ the set of all $q$ with $j\in G_i(q)$ is Borel, because the functions
$\delta_{i,n}(\cdot,j)$ and $\varepsilon_{i,n}$ are Borel, and $N_i(q)\leq N$, for $N\geq i+1$, means that
$2\varepsilon_{i,n}(q)<t_{i+1}-t_i$ for all $n\geq N$. Hence $\{q:G_i(q)=F\}$ is Borel for every finite set $F\subseteq\mathbb{N}$.

*The contradiction.* By {prf:ref}`lem-trajectory-selection` there are $p\in\Omega^{\mathbb{N}}$ and a trajectory $(k_i)$ under $p$ with
$k_i\notin G_i(p_{\geq i})$ for all $i$. By {eq}`eq-detection-late-classifier` there is $n$ with $\delta_{0,n}(p,k_0)\leq1/2=t_0$, that is,
$k_0\in J_{0,n}(p)$. Let $i$ be the least number with $N_i(p_{\geq i})>n$. It exists, and $i\leq n$, because $N_n(p_{\geq n})\geq n+1$. We
show by induction that $k_r\in J_{r,n}(p_{\geq r})$ for $0\leq r\leq i$. This holds for $r=0$. If it holds for some $r<i$, then $n\geq
N_r(p_{\geq r})$, and {eq}`eq-finite-sets-move`, for $p_{\geq r}$ in place of $q$, gives $k_{r+1}=p_r(k_r)\in J_{r+1,n}(p_{\geq r+1})$. So
$k_i\in J_{i,n}(p_{\geq i})$, and $i\leq n<N_i(p_{\geq i})$. Hence $k_i\in G_i(p_{\geq i})$, a contradiction.
:::

:::{prf:corollary} An increasing sequence whose union is not hypersmooth
:label: cor-union-hyperfinite

Let $\widehat{T}\colon2^{\mathbb{N}}\to2^{\mathbb{N}}$ be the map of {prf:ref}`thm-union-not-hypersmooth`, and for $r\in\mathbb{N}$ let

$$
H_r=\{(x,y)\in2^{\mathbb{N}}\times2^{\mathbb{N}}:\widehat{T}^r(x)\mathrel{E_0}\widehat{T}^r(y)\}.
$$

1. $H_0,H_1,H_2,\dots$ are $F_\sigma$ equivalence relations on $2^{\mathbb{N}}$ with $E_0=H_0\subsetneq H_1\subsetneq H_2\subsetneq\cdots$.
1. $H_r\leq_cE_0$ and $E_0\leq_cH_r$ for every $r$. In particular, every $H_r$ is hypersmooth.
1. The union $\bigcup_rH_r=E_0(E_0,\widehat{T})$ is an $F_\sigma$ equivalence relation that is not hypersmooth.
1. For $r\geq1$ all classes of $H_r$ are uncountable. So $H_r$ is not hyperfinite.
:::

:::{prf:proof}
By {prf:ref}`prop-endomorphism-union`(1), the $H_r$ are equivalence relations with $E_0=H_0\subseteq H_1\subseteq\cdots$ and
$\bigcup_rH_r=E_0(E_0,\widehat{T})$. The set $H_r$ is the preimage of the $F_\sigma$ set $E_0$ under the continuous map
$(x,y)\mapsto(\widehat{T}^r(x),\widehat{T}^r(y))$, so it is $F_\sigma$ ({prf:ref}`prop-hierarchy-closure`). Assertion (3) is part of
{prf:ref}`thm-union-not-hypersmooth`(3).

The map $\widehat{T}^r$ is a continuous reduction of $H_r$ to $E_0$. Let $\varrho_r$ be as in {prf:ref}`lem-transport-map`(4), and let
$\widehat{\varrho}_r=\beta\circ\varrho_r\circ\beta^{-1}$. Then $\widehat{T}^r(\widehat{\varrho}_r(x))=x$ for all $x$, so
$\widehat{\varrho}_r$ is a continuous reduction of $E_0$ to $H_r$. The relation $E_0$ is hypersmooth, because agreement from the $n$th term
on is a smooth relation for every $n$. So $H_r$ is hypersmooth by {prf:ref}`prop-hypersmooth-closure`(1). This proves (2).

By definition, $(x,y)\in H_{r+1}$ if and only if $(\widehat{T}(x),\widehat{T}(y))\in H_r$. So $H_r=H_{r+1}$ implies $H_{r+1}=H_{r+2}$, and
by induction $H_s=H_r$ for all $s\geq r$. Then the union of the sequence would be the hypersmooth relation $H_r$, which contradicts (3).
This proves (1).

(4) If $r\geq1$, the class of $x$ in $H_r$ contains the set $\widehat{T}^{-1}(\widehat{T}(x))$, which is uncountable by
{prf:ref}`lem-transport-map`(4). The classes of a hyperfinite relation are countable.
:::

So the class of hypersmooth relations is not closed under increasing unions, and the statements (1) and (2) of
{prf:ref}`cor-endomorphism-union-closure` are false. The relations $H_r$ have uncountable classes for $r\geq1$, and $\widehat{T}$ is not
countable-to-one. So {prf:ref}`cor-union-hyperfinite` does not say anything about increasing unions of hyperfinite relations, or about
extensions of hyperfinite relations by countable-to-one maps.

:::{prf:remark} The degrees of the relations and the rank of the union
:label: rem-union-hypersmooth-rank

Let $F_0\subseteq F_1\subseteq\cdots$ be hypersmooth equivalence relations whose union is not hypersmooth. Only finitely many of them are
smooth, since otherwise the union would be the union of an increasing sequence of smooth relations. By {prf:ref}`thm-kechris-louveau`, all
the others are Borel bireducible with $E_0$ or with $E_1$, and $E_0\leq_BE_1$ by {prf:ref}`prop-hypersmooth-closure`(3). So the relations of
{prf:ref}`cor-union-hyperfinite` have the least possible degree.

Call smooth equivalence relations *$0$-hypersmooth*, and for $n\geq1$ call an equivalence relation *$n$-hypersmooth* if it is the union of
an increasing sequence of $(n-1)$-hypersmooth relations. The $1$-hypersmooth relations are the hypersmooth ones. By
{prf:ref}`cor-union-hyperfinite`, the relation $E_0(E_0,\widehat{T})$ is $2$-hypersmooth but not $1$-hypersmooth.
:::

(sec-union-hypersmoothness-almost-everywhere)=
## Hypersmoothness almost everywhere and a lower bound

The map of {prf:ref}`thm-union-not-hypersmooth` preserves the fair measure, but this measure does not see that the two extensions are not
hypersmooth. For almost every point, all control rows prescribe only finitely many transports, and then the iterates of the map are, up to
finite changes, deletions of rows.

:::{prf:proposition} Hypersmoothness on a set of measure one
:label: prop-union-conull-hypersmooth

Let $\widehat{T}$ be the map of {prf:ref}`thm-union-not-hypersmooth`. Let $\lambda$ be the fair measure on $2^{\mathbb{N}}$, that is, the
product measure for which every term is $0$ or $1$ with probability $1/2$ each. There is a Borel set $Z\subseteq2^{\mathbb{N}}$ with
$\lambda(Z)=1$ that is a union of classes of $E_t(E_0,\widehat{T})$, such that the restrictions of $E_0(E_0,\widehat{T})$ and of
$E_t(E_0,\widehat{T})$ to $Z$ are hypersmooth.
:::

:::{prf:proof}
By {prf:ref}`lem-transport-map`(1) we can work with $X$, $T$, $E$, and $m$ in place of $2^{\mathbb{N}}$, $\widehat{T}$, $E_0$, and the fair
measure. Call a sequence $c\in\mathcal{A}$ *finitary* if $c(k)\leq k$ for only finitely many $k$. Let $Z$ be the set of all $(a,d)\in X$ for
which $a_i$ is finitary for all but finitely many $i$. This is a Borel set. For every $i$ and $k$ the entry $a_i(k)$ is at most $k$ with
probability $(k+1)2^{-k-1}$, and $\sum_k(k+1)2^{-k-1}<\infty$. By {prf:ref}`lem-finite-membership`, for every $i$ the row $a_i$ is finitary
for almost every $(a,d)$. So for almost every $(a,d)$ all rows $a_i$ are finitary, and $m(Z)=1$.

Suppose that $T^n(a,d)\mathrel{E}T^l(a',d')$. By {prf:ref}`lem-transport-map`(3), the control rows $a_{n+s}$ and $a'_{l+s}$ differ in only
finitely many terms, for every $s\in\mathbb{N}$. So $a_{n+s}$ is finitary if and only if $a'_{l+s}$ is, and $(a,d)\in Z$ if and only if
$(a',d')\in Z$. Hence $Z$ is a union of classes of $E_t(E,T)$.

Let $\Delta\colon X\to X$ be the continuous map that deletes the first control row and the first data row. We show that

$$
T^r(x)\mathrel{E}\Delta^r(x)\qquad\text{for all }x\in Z\text{ and all sufficiently large }r.
$$ (eq-transport-and-deletion)

Let $x=(a,d)$, and let $b_r$ be as in {prf:ref}`lem-transport-map`(3). By this lemma the points $T^r(x)$ and $\Delta^r(x)$ have the same
rows, except that the first data row of $T^r(x)$ is $b_r$ and that of $\Delta^r(x)$ is $d_r$. If $r\geq1$, then $b_r=d_r\oplus
R_{a_{r-1}}(b_{r-1})$, and $R_{a_{r-1}}(b_{r-1})$ is $0$ at every place $k$ with $a_{r-1}(k)>k$. If $a_{r-1}$ is finitary, then $b_r$ and
$d_r$ differ in only finitely many terms. This holds for all sufficiently large $r$.

Now let $x,y\in Z$ and $n,l\in\mathbb{N}$. If $T^n(x)\mathrel{E}T^l(y)$, then $T^{n+s}(x)\mathrel{E}T^{l+s}(y)$ for all $s$, so
$\Delta^{n+s}(x)\mathrel{E}\Delta^{l+s}(y)$ for some $s$, by {eq}`eq-transport-and-deletion`. These two points differ in only finitely many
entries, and these are in finitely many rows. So $\Delta^{n+s'}(x)=\Delta^{l+s'}(y)$ for some $s'\geq s$. Conversely, if
$\Delta^n(x)=\Delta^l(y)$, then $\Delta^{n+s}(x)=\Delta^{l+s}(y)$ for all $s$, and $T^{n+s}(x)\mathrel{E}T^{l+s}(y)$ for all sufficiently
large $s$, by {eq}`eq-transport-and-deletion`. In both directions $n=l$ gives $n+s=l+s$. So on $Z$ the relations $E_0(E,T)$ and $E_t(E,T)$
agree with $E_0(\Delta)$ and $E_t(\Delta)$. The last two are hypersmooth by {prf:ref}`thm-tail-hypersmooth`, and so are their restrictions
to $Z$, by {prf:ref}`prop-hypersmooth-closure`(2).
:::

:::{prf:proposition} Comparison with $E_1$
:label: prop-union-above-e1

Let $\widehat{T}$ be the map of {prf:ref}`thm-union-not-hypersmooth`, and let $H=E_0(E_0,\widehat{T})$ and $D=E_t(E_0,\widehat{T})$.

1. $E_1\sqsubseteq_cH$ and $E_1\sqsubseteq_cD$. Moreover $E_1<_BH$ and $E_1<_BD$.
1. There is a homeomorphism of $2^{\mathbb{N}}$ onto $(2^{\mathbb{N}})^{\mathbb{N}}$ that takes the relation
   $E_0(\widehat{T})=\{(x,y):\widehat{T}^n(x)=\widehat{T}^n(y)\text{ for some }n\}$ to $E_1$. This relation is contained in $H$ and in $D$,
   and every class of $H$ and every class of $D$ is the union of countably many classes of $E_0(\widehat{T})$. Some class of $E_0$, and
   hence some class of $H$ and some class of $D$, meets infinitely many classes of $E_0(\widehat{T})$.
1. $H$ is the union of a sequence of smooth equivalence relations, although it is not the union of an increasing sequence of them.
:::

:::{prf:proof}
As before, we replace $2^{\mathbb{N}}$, $\widehat{T}$, and $E_0$ by $X$, $T$, and $E$, by means of the homeomorphism $\beta$
({prf:ref}`lem-transport-map`(1)).

(1) Fix a bijection $(l,t)\mapsto\langle l,t\rangle$ of $\mathbb{N}\times\mathbb{N}$ with $\mathbb{N}$. For $s\in\mathbb{N}$ and
$z\in2^{\mathbb{N}}$ let $u_{s,z}\in2^{\mathbb{N}}$ consist of $s$ zeros, a one, and then the terms of $z$, and let
$w_{s,z}\in2^{\mathbb{N}}$ be given by $w_{s,z}(\langle l,t\rangle)=u_{s,z}(l)$. The sequence $u_{s,z}$ determines $s$ and $z$. So for
$(s,z)\neq(s',z')$ the sequences $u_{s,z}$ and $u_{s',z'}$ differ in some term $l$, and $w_{s,z}$ and $w_{s',z'}$ differ in the infinitely
many terms $\langle l,t\rangle$ with $t\in\mathbb{N}$.

For $z=(z_s)_s\in(2^{\mathbb{N}})^{\mathbb{N}}$ let $g(z)\in X$ be the point all of whose control rows are the sequence $\bar{e}$ of
{prf:ref}`def-prescribed-transports`, and whose data row with the index $s$ is $w_{s,z_s}$. The map $g$ is continuous and injective. Since
$R_{\bar{e}}=0$ ({prf:ref}`lem-transport-identities`(1)), $T^n(g(z))$ has the data rows $w_{n+s,z_{n+s}}$ with $s\in\mathbb{N}$, and again
all control rows equal to $\bar{e}$. If $z\mathrel{E_1}z'$, then $z_s=z'_s$ for all $s\geq n$ and some $n$, and $T^n(g(z))=T^n(g(z'))$, so
$g(z)$ and $g(z')$ are equivalent under $E_0(E,T)$ and under $E_t(E,T)$. Conversely, let $T^n(g(z))\mathrel{E}T^l(g(z'))$. For every $s$ the
sequences $w_{n+s,z_{n+s}}$ and $w_{l+s,z'_{l+s}}$ differ in only finitely many terms, so $n+s=l+s$ and $z_{n+s}=z'_{l+s}$. Thus $n=l$, and
$z\mathrel{E_1}z'$. So $g$ is a continuous embedding of $E_1$ into $E_0(E,T)$ and into $E_t(E,T)$. By
{prf:ref}`prop-hypersmooth-closure`(3), a relation that is Borel reducible to $E_1$ is hypersmooth. So neither $H\leq_BE_1$ nor
$D\leq_BE_1$, by {prf:ref}`thm-union-not-hypersmooth`.

(2) By {prf:ref}`thm-union-not-hypersmooth`(1) the homeomorphism $\Phi$ takes $\widehat{T}$ to the shift $S$ of
$(2^{\mathbb{N}})^{\mathbb{N}}$, so it takes $E_0(\widehat{T})$ to $E_0(S)$, which is $E_1$ ({prf:ref}`ex-shift-extensions`). Since equality
is contained in $E_0$, $E_0(\widehat{T})\subseteq H\subseteq D$. The class of $x$ in $D$ is the union over $n,l\in\mathbb{N}$ and over the
countably many $z$ with $z\mathrel{E_0}\widehat{T}^n(x)$ of the sets $\{y:\widehat{T}^l(y)=z\}$, and any two points of one of these sets are
equivalent under $E_0(\widehat{T})$. So the class of $x$ in $D$ is the union of countably many classes of $E_0(\widehat{T})$, and so is
every class of $H$, because it is a union of classes of $E_0(\widehat{T})$ and is contained in a class of $D$.

For the last assertion, choose $q\in\Omega^{\mathbb{N}}$, let $b^j\in2^{\mathbb{N}}$ be the sequence whose only term $1$ has the index $j$,
and let $x^j=L_0(q,(b^j,0,0,\dots))\in X$. Any two of these points differ in two entries, so they are $E$-equivalent. If $j\neq j'$, then
the first data rows of $T^n(x^j)$ and $T^n(x^{j'})$ differ in exactly two terms for every $n$, by {prf:ref}`lem-transport-slice`(1). So
$T^n(x^j)\neq T^n(x^{j'})$ for all $n$, and $x^j$ and $x^{j'}$ are in different classes of $E_0(T)$.

(3) By {prf:ref}`cor-union-hyperfinite`, $H$ is the union of the hypersmooth relations $H_r$, each of which is a union of a sequence of
smooth relations. So $H$ is the union of countably many smooth relations. It is not hypersmooth.
:::

By (2), a Borel equivalence relation all of whose classes are unions of countably many classes of one hypersmooth relation need not be
hypersmooth. In the other direction, a Borel subrelation of countable index of a hypersmooth relation is hypersmooth: compare
{prf:ref}`lem-countable-index-hypersmooth`.

(sec-union-homeomorphism)=
## A homeomorphism

The map $\widehat{T}$ is not injective. If one passes to two-sided sequences, the map becomes a homeomorphism. The base relation is then no
longer $E_0$, but it is still bireducible with $E_0$.

:::{prf:corollary} A homeomorphism whose extensions are not hypersmooth
:label: cor-homeomorphism-union

There are an equivalence relation $E'$ on $2^{\mathbb{N}}$ and a homeomorphism $V$ of $2^{\mathbb{N}}$ onto itself with the following
properties.

1. $E'$ is $F_\sigma$ in $2^{\mathbb{N}}\times2^{\mathbb{N}}$, $E'\leq_cE_0$, and $E_0\leq_cE'$. In particular, $E'$ is hypersmooth.
1. $x\mathrel{E'}y$ implies $V(x)\mathrel{E'}V(y)$ for all $x,y\in2^{\mathbb{N}}$, but the inverse map $V^{-1}$ does not have this property.
1. The equivalence relations $E_0(E',V)$ and $E_t(E',V)$ are $F_\sigma$, and neither of them is hypersmooth.
:::

:::{prf:proof}
Let $X$, $T$, $E$, $K$, $S$, and $\Theta$ be as in {prf:ref}`lem-transport-map`. The space $K^{\mathbb{Z}}$ is homeomorphic to
$2^{\mathbb{N}}$, so it suffices to find $E'$ and $V$ on $K^{\mathbb{Z}}$. Let $V$ be the homeomorphism of $K^{\mathbb{Z}}$ with
$V(y)_i=y_{i+1}$, and let

$$
\kappa\colon K^{\mathbb{Z}}\to X,\qquad\kappa(y)=\Theta^{-1}((y_i)_{i\geq0}).
$$

The map $\kappa$ is continuous. It has a continuous right inverse $\eta\colon X\to K^{\mathbb{Z}}$, $\kappa\circ\eta=\mathrm{id}_X$, which
is given by $\eta(x)_i=\Theta(x)_i$ for $i\geq0$ and $\eta(x)_i=w$ for $i<0$, with a fixed $w\in K$. Since $\Theta\circ T=S\circ\Theta$,

$$
\kappa(V(y))=\Theta^{-1}(S((y_i)_{i\geq0}))=T(\kappa(y))\qquad(y\in K^{\mathbb{Z}}).
$$

Let $y\mathrel{E'}y'$ if $\kappa(y)\mathrel{E}\kappa(y')$. The map $\kappa$ is a continuous reduction of $E'$ to $E$, and $\eta$ is a
continuous reduction of $E$ to $E'$. By {prf:ref}`lem-transport-map`(1), $E$ is isomorphic to $E_0$ by the homeomorphism $\beta$. So
$E'\leq_cE_0$ and $E_0\leq_cE'$, and $E'$ is $F_\sigma$, as a preimage of an $F_\sigma$ set under a continuous map. The relation $E_0$ is
hypersmooth ({prf:ref}`cor-union-hyperfinite`(2) with $r=0$), and so $E'$ is hypersmooth by {prf:ref}`prop-hypersmooth-closure`(1). This
proves (1).

If $y\mathrel{E'}y'$, then $\kappa(V(y))=T(\kappa(y))\mathrel{E}T(\kappa(y'))=\kappa(V(y'))$, because $T$ preserves $E$. So $V$ preserves
$E'$. For all $n,l\in\mathbb{N}$, one has $V^n(y)\mathrel{E'}V^l(y')$ if and only if $T^n(\kappa(y))\mathrel{E}T^l(\kappa(y'))$. Hence

$$
\begin{aligned}
y\mathrel{E_0(E',V)}y'&\iff\kappa(y)\mathrel{E_0(E,T)}\kappa(y'),\\
y\mathrel{E_t(E',V)}y'&\iff\kappa(y)\mathrel{E_t(E,T)}\kappa(y').
\end{aligned}
$$

Since $\kappa(\eta(x))=x$ for $x\in X$, $\eta$ is a continuous reduction of $E_0(E,T)$ to $E_0(E',V)$ and of $E_t(E,T)$ to $E_t(E',V)$. The
relations $E_0(E,T)$ and $E_t(E,T)$ are not hypersmooth, by {prf:ref}`thm-union-not-hypersmooth`, so $E_0(E',V)$ and $E_t(E',V)$ are not
hypersmooth either, by {prf:ref}`prop-hypersmooth-closure`(1). They are $F_\sigma$ by {prf:ref}`prop-endomorphism-extension-basic`(3). This
proves (3).

If $V^{-1}$ also preserved $E'$, then $V(y)\mathrel{E'}V(y')$ would imply $y\mathrel{E'}y'$ for all $y$ and $y'$. In this case $E_0(E',V)$
would be equal to $E'$ by {prf:ref}`prop-endomorphism-extension-basic`(6), and so it would be hypersmooth. This proves (2).
:::

If a homeomorphism $V$ and its inverse both preserve a relation $E'$, then $E_0(E',V)=E'$, so the extension at equal iterates of a
hypersmooth relation by such a map is hypersmooth. The extension at unequal iterates need not be: compare
{prf:ref}`prop-automorphism-unequal-iterates`.

% history

In 1994 Dougherty, Jackson, and Kechris asked whether the union of an increasing sequence of
hyperfinite equivalence relations is hyperfinite (p. 194 and Section 5, p. 208 of
{cite}`DJK1994`). They recall that the answer is positive up to a null set of any given measure.
In the same paper they ask whether the extension of a hypersmooth relation by a Borel endomorphism
at unequal iterates is hypersmooth, and they write the union of an increasing sequence of
hyperfinite relations as a restriction of an extension at equal iterates (Section 8, pp. 214–215
of {cite}`DJK1994`). In 1997 Kechris and Louveau proved the dichotomy of
{prf:ref}`thm-kechris-louveau` (Theorem 1, p. 216 of {cite}`KechrisLouveau1997`), and they stated
as a basic open problem whether the union of an increasing sequence of hypersmooth relations is
hypersmooth (Problem 1.2, p. 219 of {cite}`KechrisLouveau1997`). Kechris's book on countable Borel
equivalence relations has the problem on endomorphisms for both extensions, and it lists the
problem on unions of hyperfinite relations as open (Problems 7.24 and 7.39 of
{cite}`Kechris2024`).

The answers for hypersmooth relations date from December 2026, and they are contained in preprints
that have not been refereed. Wang (Theorem 1.1 of {cite}`Wang2026`) and, independently, Bursics,
Imolay-Kocsis, Lyons, and Vidnyánszky (Theorem 1.1 of
{cite}`BursicsImolayKocsisLyonsVidnyanszky2026`) constructed commuting maps that generate
relations which are not hypersmooth, and this settles the question about unequal iterates (compare
{prf:ref}`ex-commuting-maps-extension`). The latter authors also define the ranks of
{prf:ref}`rem-union-hypersmooth-rank`, for all countable ordinals in place of $n$ (Section 2.2, p.
3 of {cite}`BursicsImolayKocsisLyonsVidnyanszky2026`).

The negative answer to the question of Kechris and Louveau is due to Lupini, in a preprint of 25
December 2026 {cite:p}`LupiniHypersmooth2026`. All results of this page are taken from it: the
transport map, {prf:ref}`thm-union-not-hypersmooth`, and {prf:ref}`cor-union-hyperfinite` (Theorem
1.1 and Corollary 1.2 of {cite}`LupiniHypersmooth2026`), the lemma on trajectories (Lemma 2.1 of
{cite}`LupiniHypersmooth2026`), the lemma on countable-to-one maps (Lemma 4.1 of
{cite}`LupiniHypersmooth2026`), and {prf:ref}`prop-union-conull-hypersmooth` and
{prf:ref}`prop-union-above-e1` and {prf:ref}`cor-homeomorphism-union` (Propositions 4.2 and 4.3
and Corollary 5.1 of {cite}`LupiniHypersmooth2026`). That the topology of
{prf:ref}`lem-prefix-topology-baire` makes the space of arrays a Baire space was known. White
stated in 1975 that arbitrary box products of weakly $\alpha$-favourable spaces are weakly
$\alpha$-favourable, and that these spaces are Baire spaces, with the remark that the proofs are
omitted (Theorem, (1) and (4), p. 478, and p. 479 of {cite}`White1975`). Telgársky refers for this
also to a paper of White of 1974, which we have not seen (pp. 234–235 of {cite}`Telgarsky1987`).
The spaces of the rows are complete metric spaces, and so they belong to this class. Fleissner and
Kunen noted in 1978 that the usual argument of completeness applies to box products of complete
spaces (Section 1, p. 230 of {cite}`FleissnerKunen1978`). The preprint marks the control rows with
their dates, so that its argument applies directly to both extensions, and it uses trajectories of
maps with even values. The proof on this page needs no marks, because it obtains the result for
unequal iterates from that for equal iterates by {prf:ref}`cor-unequal-iterates-hypersmooth`. The
same preprint has a second example, on the space of infinite sets of natural numbers; compare
[](#sec-shift-commuting-maps-of-infinite-sets-of-integers).

Schneider proved, in a preprint of November 2026, that a Borel equivalence relation which contains
$E_1$ and each of whose classes consists of finitely many classes of $E_1$ is hypersmooth (Theorem
3.9, p. 15 of {cite}`Schneider2026`). {prf:ref}`prop-union-above-e1`(2) shows that this fails for
countably many classes. In view of {prf:ref}`prop-union-conull-hypersmooth`, Lupini asks whether,
for a given Borel probability measure, the union of an increasing sequence of hypersmooth
relations is always hypersmooth on a Borel set of measure one (Section 4 of
{cite}`LupiniHypersmooth2026`).

% formalisation-note

The formalisation link on this page points to Tau Ceti: the file
`TauCeti/Topology/Instances/CantorSpace.lean` (by the Tau Ceti contributors) defines the
homeomorphism of Cantor space that changes one term of a sequence, and
`TauCeti/SetTheory/Descriptive/EZero.lean` shows that it moves every sequence within its class of
$E_0$. The link does not cover the statement of {prf:ref}`lem-bit-flip-difference`. Hypersmooth
relations, the extensions of a relation by an endomorphism, and the transport map are treated
neither there nor in Mathlib. The Lean project that is described on [](#sec-quadrant-shifts)
concerns the relations of commuting shifts, and not the extensions of this page.