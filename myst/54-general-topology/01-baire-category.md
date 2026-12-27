---
description: "A meagre set is contained in a countable union of nowhere dense sets. Definitions and properties of meagre and comeagre sets and Baire spaces."
---

(sec-baire-category)=
# Baire category

A subset of a topological space is small in the sense of Baire category when it
is meagre, contained in a countable union of nowhere dense sets, and large when
it is comeagre. In a Baire space no nonempty open set is meagre, so a property
that holds on a comeagre set holds at some point: this is the source of the
existence proofs by category. Completely metrizable spaces
({prf:ref}`thm-baire-category`) and locally compact Hausdorff spaces
({prf:ref}`thm-baire-locally-compact`) are Baire spaces. This page sets out
the $G_\delta$ sets ({prf:ref}`def-gdelta`), the nowhere dense, meagre, and
comeagre sets ({prf:ref}`def-nowhere-dense` and
{prf:ref}`prop-nowhere-dense`, {prf:ref}`prop-meagre`, and {prf:ref}`prop-comeagre`),
and the Baire spaces ({prf:ref}`def-baire-space`): their characterisations
({prf:ref}`prop-baire-space-equivalences`), their behaviour under countable
operations ({prf:ref}`prop-baire-countable` and {prf:ref}`prop-baire-comeagre`),
the subspaces and images of Baire spaces that are Baire
({prf:ref}`prop-baire-subspaces`), and the theorem that when countably many
closed sets cover a Baire space, their interiors have dense union
({prf:ref}`thm-baire-closed-cover`). Meagre sets and the sets with the Baire
property are defined with the Vaught transforms
({prf:ref}`def-baire-property`), where the sets with the Baire property are
shown to form a $\sigma$-algebra ({prf:ref}`prop-baire-property`).

On this page no separation axiom is assumed unless it is stated. A family is
*countable* if its index set is finite or countably infinite. For a subset
$A$ of a topological space $X$, $\overline{A}$ is its closure and
$\operatorname{int}(A)$ its interior, and $A$ is *dense* if
$\overline{A}=X$. A map $f\colon X\to Y$ of topological spaces is *open* if
$f(U)$ is open for every open $U\subseteq X$, and *inducing* if the open
subsets of $X$ are exactly the sets $f^{-1}(V)$ with $V\subseteq Y$ open; an
*open embedding* is an injective inducing map with open image, that is, a
homeomorphism onto an open subspace of $Y$.

(sec-gdelta-sets)=
## $G_\delta$ sets

:::{prf:definition} $G_\delta$ set
:label: def-gdelta

A subset of a topological space $X$ is a *$G_\delta$ set* if it is the
intersection of a sequence $(U_n)_{n\in\mathbb{N}}$ of open subsets of $X$. Equivalently, it is the intersection of a
countable family of open subsets of $X$, where the intersection of the empty
family is $X$.
:::

:::{prf:proposition}
:label: prop-gdelta-operations

Let $X$ and $Y$ be topological spaces.

1. Every open subset of $X$ is a $G_\delta$ set.
1. The intersection of a countable family of $G_\delta$ subsets of $X$ is a
   $G_\delta$ set.
1. The union of a finite family of $G_\delta$ subsets of $X$ is a $G_\delta$
   set.
1. If $f\colon X\to Y$ is continuous and $B\subseteq Y$ is a $G_\delta$ set,
   then $f^{-1}(B)$ is a $G_\delta$ set.
:::

:::{prf:proof}
(1) An open set $U$ is the intersection of the constant sequence $U,U,\dots$.
(2) If $A_i=\bigcap_nU_{i,n}$ with $U_{i,n}$ open, for $i$ in a countable set $I$,
then $\bigcap_iA_i=\bigcap_{(i,n)\in I\times\mathbb{N}}U_{i,n}$, the intersection of
a countable family of open sets.
(3) The empty union is the open set $\emptyset$, and by induction it is enough to
consider two sets $A=\bigcap_mU_m$ and $B=\bigcap_nV_n$ with $U_m,V_n$ open. Then
$A\cup B=\bigcap_{m,n}(U_m\cup V_n)$: the inclusion $\subseteq$ is clear, and if
$x\notin A\cup B$, there are $m$ and $n$ with $x\notin U_m$ and $x\notin V_n$, so
$x\notin U_m\cup V_n$.
(4) $f^{-1}(\bigcap_nU_n)=\bigcap_nf^{-1}(U_n)$, and each $f^{-1}(U_n)$ is open.
:::

:::{prf:proposition}
:label: prop-gdelta-t1

Let $X$ be a topological space in which every point is closed (a $T_1$ space).

1. The complement of every countable subset of $X$ is a $G_\delta$ set.
1. If moreover every point of $X$ has a countable neighbourhood basis ($X$ is
   first countable), then every finite subset of $X$, in particular every point, is
   a $G_\delta$ set.
:::

:::{prf:proof}
(1) If $C\subseteq X$ is countable, $X\setminus C=\bigcap_{c\in C}(X\setminus\{c\})$
is the intersection of a countable family of open sets.
(2) Let $x\in X$ and let $(W_n)$ be a countable basis of open neighbourhoods of
$x$. If $y\neq x$, then $X\setminus\{y\}$ is an open neighbourhood of $x$, so it
contains some $W_n$, and $y\notin W_n$. Hence $\{x\}=\bigcap_nW_n$ is a $G_\delta$
set, and so is every finite set, by {prf:ref}`prop-gdelta-operations` (3).
:::

:::{prf:proposition}
:label: prop-closed-gdelta

In a metrizable space every closed set is a $G_\delta$ set.
:::

:::{prf:proof}
Let $d$ be a compatible metric on the space $X$ and $F\subseteq X$ closed; we may
assume $F\neq\emptyset$. The map $x\mapsto d(x,F)=\inf_{y\in F}d(x,y)$ is
continuous, since $|d(x,F)-d(y,F)|\leq d(x,y)$, so the sets
$B_n=\{x:d(x,F)<1/(n+1)\}$ are open. As $F$ is closed, $d(x,F)=0$ if and only if
$x\in F$, so $F=\bigcap_nB_n$.
:::

:::{prf:proposition}
:label: prop-continuity-gdelta

Let $X$ be a topological space, $Y$ a metrizable space, and $f\colon X\to Y$ a map.
The set of points of $X$ at which $f$ is continuous is a $G_\delta$ set.
:::

:::{prf:proof}
Let $d$ be a compatible metric on $Y$, and for $x\in X$ let $\omega(x)$ be the
infimum of the diameters of the sets $f(U)$, $U$ an open neighbourhood of $x$. If
$f$ is continuous at $x$ and $\varepsilon>0$, there is an open neighbourhood $U$
of $x$ with $f(U)$ inside the ball of radius $\varepsilon/3$ about $f(x)$, so
$\omega(x)<\varepsilon$; conversely, if $\omega(x)=0$ and $\varepsilon>0$, there is
an open neighbourhood $U$ of $x$ with $f(U)$ of diameter less than $\varepsilon$,
so $f(U)$ lies in the ball of radius $\varepsilon$ about $f(x)$. Hence $f$ is
continuous at $x$ if and only if $\omega(x)=0$. The set
$A_\varepsilon=\{x:\omega(x)<\varepsilon\}$ is open: if $\omega(x)<\varepsilon$,
there is an open neighbourhood $U$ of $x$ with $f(U)$ of diameter less than
$\varepsilon$, and then $\omega(y)<\varepsilon$ for every $y\in U$. So the set of
points of continuity is $\bigcap_nA_{1/(n+1)}$.
:::

(sec-meagre-sets)=
## Nowhere dense, meagre, and comeagre sets

:::{prf:definition} Nowhere dense set
:label: def-nowhere-dense

A subset $A$ of a topological space $X$ is *nowhere dense* if its closure has
empty interior, $\operatorname{int}(\overline{A})=\emptyset$; equivalently,
$X\setminus\overline{A}$ is dense.
:::

:::{prf:proposition}
:label: prop-nowhere-dense

Let $X$ and $Y$ be topological spaces and $A,B\subseteq X$.

1. The empty set is nowhere dense, a subset of a nowhere dense set is nowhere
   dense, and the union of finitely many nowhere dense sets is nowhere dense: the
   nowhere dense subsets of $X$ form an ideal.
1. $A$ is nowhere dense if and only if $\overline{A}$ is nowhere dense. Hence every nowhere dense set is contained in a
   closed nowhere dense set.
1. A closed set $F\subseteq X$ is nowhere dense if and only if
   $\operatorname{int}(F)=\emptyset$, if and only if $X\setminus F$ is dense (it is
   open). So $F$ is closed and nowhere dense if and only if $X\setminus F$ is open
   and dense.
1. $A$ is nowhere dense if and only if $A\cap\operatorname{int}(\overline{A})=\emptyset$.
1. If $f\colon X\to Y$ is inducing and $A$ is nowhere dense in $X$, then $f(A)$
   is nowhere dense in $Y$. In particular, if $Z\subseteq X$ is a subspace, a subset
   of $Z$ that is nowhere dense in $Z$ is nowhere dense in $X$.
:::

:::{prf:proof}
(1) The closure of $\emptyset$ is $\emptyset$. If $A\subseteq B$, then
$\overline{A}\subseteq\overline{B}$, so
$\operatorname{int}(\overline{A})\subseteq\operatorname{int}(\overline{B})$. For a
union of two nowhere dense sets, $\overline{A\cup B}=\overline{A}\cup\overline{B}$;
if $U=\operatorname{int}(\overline{A}\cup\overline{B})$, then
$U\setminus\overline{A}$ is an open subset of $\overline{B}$, hence empty, so
$U\subseteq\overline{A}$ and $U\subseteq\operatorname{int}(\overline{A})=\emptyset$.
Finite unions follow by induction.
(2) $\overline{\overline{A}}=\overline{A}$, and $A\subseteq\overline{A}$.
(3) $\overline{F}=F$, and $\operatorname{int}(F)=X\setminus\overline{X\setminus F}$.
(4) If $\operatorname{int}(\overline{A})$ is disjoint from $A$, it is an open set
disjoint from $\overline{A}$ and contained in $\overline{A}$, hence empty.
(5) By (4) it is enough to show that no point $f(x)$, $x\in A$, is interior to
$\overline{f(A)}$. Suppose that $V$ is an open set with
$f(x)\in V\subseteq\overline{f(A)}$. Then $f^{-1}(V)$ is an open neighbourhood of
$x$, and $f^{-1}(V)\subseteq\overline{A}$: if $z\in f^{-1}(V)$ and $W$ is an open
neighbourhood of $z$, then $W=f^{-1}(V')$ with $V'\subseteq Y$ open, and the open
neighbourhood $V\cap V'$ of $f(z)$ meets $f(A)$, say at $f(a)$ with $a\in A$, so
$a\in W\cap A$. Hence $x\in A\cap\operatorname{int}(\overline{A})$, contradicting
(4). The inclusion of a subspace is inducing.
:::

:::{prf:proposition}
:label: prop-meagre

Let $X$ and $Y$ be topological spaces, with meagre and comeagre sets as in
{prf:ref}`def-baire-property`.

1. The empty set is meagre, a subset of a meagre set is meagre, and the union
   of a countable family of meagre sets is meagre: the meagre subsets of $X$ form a
   $\sigma$-ideal.
1. Every nowhere dense set is meagre, and a set is meagre if and only if it is
   the union of a sequence of nowhere dense sets.
1. Every non-meagre set is nonempty.
1. If $f\colon X\to Y$ is inducing and $A\subseteq X$ is meagre in $X$, then
   $f(A)$ is meagre in $Y$. In particular, a subset of a subspace $Z\subseteq X$
   that is meagre in $Z$ is meagre in $X$.
1. If $f\colon X\to Y$ is continuous and open and $B\subseteq Y$ is meagre in
   $Y$, then $f^{-1}(B)$ is meagre in $X$.
:::

:::{prf:proof}
(1) The empty set is contained in the empty union. If $A_i\subseteq\bigcup_nN_{i,n}$
with $N_{i,n}$ nowhere dense, for $i$ in a countable set $I$, then
$\bigcup_iA_i\subseteq\bigcup_{i,n}N_{i,n}$.
(2) If $A\subseteq\bigcup_nN_n$ with $N_n$ nowhere dense, then
$A=\bigcup_n(A\cap N_n)$, and each $A\cap N_n$ is nowhere dense by
{prf:ref}`prop-nowhere-dense` (1); a countable family of nowhere dense sets
can be listed as a sequence, adding copies of $\emptyset$ if it is finite.
(3) The empty set is meagre.
(4) If $A\subseteq\bigcup_nN_n$, then $f(A)\subseteq\bigcup_nf(N_n)$, and each
$f(N_n)$ is nowhere dense by {prf:ref}`prop-nowhere-dense` (5).
(5) By {prf:ref}`prop-nowhere-dense` (2), $B$ is contained in a countable
union of closed nowhere dense sets $N_n$, and
$f^{-1}(B)\subseteq\bigcup_nf^{-1}(N_n)$. Each $f^{-1}(N_n)$ is closed, and its
interior $U$ is empty, since otherwise $f(U)$ would be a nonempty open subset of
$N_n$. So $f^{-1}(N_n)$ is nowhere dense by {prf:ref}`prop-nowhere-dense` (3).
:::

:::{prf:proposition}
:label: prop-comeagre

Let $X$ be a topological space and $A\subseteq X$.

1. $A$ is comeagre if and only if it contains the intersection of a sequence of
   dense open subsets of $X$, if and only if it contains the intersection of a
   countable family of dense open subsets of $X$.
1. Every dense open set and every dense $G_\delta$ set is comeagre. A set that
   contains a comeagre set is comeagre, and the intersection of a countable family
   of comeagre sets is comeagre.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-nowhere-dense` (2), $X\setminus A$ is meagre if and
only if $X\setminus A\subseteq\bigcup_nF_n$ for a countable family of closed
nowhere dense sets $F_n$, that is, if and only if
$A\supseteq\bigcap_n(X\setminus F_n)$; and by
{prf:ref}`prop-nowhere-dense` (3) the sets $X\setminus F_n$ are exactly the
dense open sets. A nonempty countable family can be listed as a sequence, and the
intersection of the empty family is $X$, the intersection of the constant sequence
$X,X,\dots$.
(2) A dense open set $U$ contains the intersection of the constant sequence
$U,U,\dots$. If $G=\bigcap_nU_n$ is dense with $U_n$ open, then each $U_n\supseteq G$
is dense, so $G$ is comeagre by (1). The last two assertions are
{prf:ref}`prop-meagre` (1) for the complements.
:::

:::{prf:lemma}
:label: lem-locally-closed-boundary

Let $X$ be a topological space and $A\subseteq X$ a locally closed set
({prf:ref}`def-locally-closed`), the intersection of an open set and a closed set. Then $\overline{A}\setminus A$ is
closed and nowhere dense; in particular it is meagre, so the symmetric difference
of $\overline{A}$ and $A$ is meagre. This applies to every open set $A$.
:::

:::{prf:proof}
Let $A=U\cap F$ with $U$ open and $F$ closed. Since $\overline{A}\subseteq F$, a
point of $\overline{A}$ lies in $A$ if and only if it lies in $U$, so
$\overline{A}\setminus A=\overline{A}\cap(X\setminus U)$, which is closed. A
nonempty open set $W\subseteq\overline{A}\setminus A$ would meet $A$, as it lies in
$\overline{A}$, while it is disjoint from $U\supseteq A$. So
$\overline{A}\setminus A$ has empty interior and is nowhere dense by
{prf:ref}`prop-nowhere-dense` (3), hence meagre by
{prf:ref}`prop-meagre` (2).
:::

(sec-baire-spaces)=
## Baire spaces

:::{prf:definition} Baire space
:label: def-baire-space

A topological space $X$ is a *Baire space* if the intersection of every
sequence of dense open subsets of $X$ is dense in $X$.
:::

:::{prf:lemma}
:label: lem-finite-dense-open

1. In every topological space, the intersection of finitely many dense open sets
   is dense and open.
1. Every finite topological space is a Baire space.
:::

:::{prf:proof}
(1) The empty intersection is the whole space. If $U$ and $V$ are dense and open
and $W$ is a nonempty open set, then $W\cap U$ is a nonempty open set, which meets
$V$; so $U\cap V$ is dense, and the general case follows by induction.
(2) The terms of a sequence of subsets of a finite space take finitely many
values, so the intersection of a sequence of dense open sets is the intersection of
finitely many of them, which is dense by (1).
:::

:::{prf:proposition}
:label: prop-baire-space-equivalences

For a topological space $X$ the following are equivalent:

1. $X$ is a Baire space;
1. the union of every sequence of closed nowhere dense subsets of $X$ has empty
   interior;
1. every nonempty open subset of $X$ is non-meagre;
1. every comeagre subset of $X$ is dense.

:::

:::{prf:proof}
(1)$\Leftrightarrow$(2) By {prf:ref}`prop-nowhere-dense` (3), a set $F$ is
closed and nowhere dense if and only if $X\setminus F$ is open and dense, and
$\bigcup_nF_n$ has empty interior if and only if
$X\setminus\bigcup_nF_n=\bigcap_n(X\setminus F_n)$ is dense.
(1)$\Rightarrow$(4) A comeagre set contains the intersection of a sequence of dense
open sets, by {prf:ref}`prop-comeagre` (1), which is dense by (1).
(4)$\Rightarrow$(3) If a nonempty open set $U$ were meagre, $X\setminus U$ would be
comeagre and so dense, but it does not meet $U$.
(3)$\Rightarrow$(1) Let $(U_n)$ be dense open sets. Their intersection $G$ is
comeagre by {prf:ref}`prop-comeagre` (1). If $G$ were not dense, a nonempty
open set $V$ would be disjoint from $G$, so contained in the meagre set
$X\setminus G$, and meagre by {prf:ref}`prop-meagre` (1), contradicting (3).
:::

:::{prf:proposition}
:label: prop-baire-countable

Let $X$ be a Baire space.

1. The intersection of every countable family of dense open subsets of $X$ is
   dense.
1. The union of every countable family of closed nowhere dense subsets of $X$
   has empty interior.
1. The intersection of every countable family of dense $G_\delta$ subsets of $X$
   is a dense $G_\delta$ set.
:::

:::{prf:proof}
(1) The intersection of the empty family is $X$, and a nonempty countable family
can be listed as a sequence.
(2) By {prf:ref}`prop-nowhere-dense` (3), the complements of closed nowhere
dense sets are dense and open, and the interior of a union is empty if and only if
the complement of the union, the intersection of the complements, is dense; apply
(1).
(3) Let $G_i=\bigcap_nU_{i,n}$ with $U_{i,n}$ open, for $i$ in a countable set $I$,
and each $G_i$ dense. Each $U_{i,n}$ contains $G_i$, so it is dense, and
$\bigcap_iG_i=\bigcap_{i,n}U_{i,n}$ is dense by (1). It is a $G_\delta$ set by
{prf:ref}`prop-gdelta-operations` (2).
:::

:::{prf:proposition}
:label: prop-baire-comeagre

Let $X$ be a Baire space.

1. A subset of $X$ is comeagre if and only if it contains a dense $G_\delta$ set.
1. If $X$ is nonempty, no subset of $X$ is both comeagre and meagre. In
   particular, if $X$ is nonempty, every comeagre set and every dense $G_\delta$ set
   is non-meagre, and so nonempty.
:::

:::{prf:proof}
(1) A comeagre set contains the intersection $G$ of a sequence of dense open sets
by {prf:ref}`prop-comeagre` (1); $G$ is a $G_\delta$ set, and it is dense as
$X$ is a Baire space. The converse is {prf:ref}`prop-comeagre` (2).
(2) If $A$ were comeagre and meagre, then $A$ and $X\setminus A$ would both be
comeagre, so $\emptyset=A\cap(X\setminus A)$ would be comeagre by
{prf:ref}`prop-comeagre` (2), hence dense by
{prf:ref}`prop-baire-space-equivalences`, which is impossible when $X$ is
nonempty. Dense $G_\delta$ sets are comeagre by {prf:ref}`prop-comeagre` (2).
:::

:::{prf:theorem}
:label: thm-baire-closed-cover

Let $X$ be a Baire space, $G\subseteq X$ a dense $G_\delta$ set, and $(F_i)_{i\in I}$
a countable family of closed subsets of $X$ with $G\subseteq\bigcup_iF_i$. Then
$\bigcup_i\operatorname{int}(F_i)$ is dense in $X$. In particular, if countably many
closed sets cover $X$, the union of their interiors is dense, and if moreover $X$
is nonempty, one of them has nonempty interior.
:::

:::{prf:proof}
For a closed set $F$, the set $F\setminus\operatorname{int}(F)$ is closed, and an open
set contained in it lies in $F$, hence in $\operatorname{int}(F)$, so it is empty.
By {prf:ref}`prop-nowhere-dense` (3) the sets
$U_i=X\setminus(F_i\setminus\operatorname{int}(F_i))$ are dense and open, hence dense
$G_\delta$ sets by {prf:ref}`prop-gdelta-operations` (1), and
$H=G\cap\bigcap_iU_i$ is dense by {prf:ref}`prop-baire-countable` (3). If
$x\in H$, then $x\in F_i$ for some $i$, as $x\in G$, and $x\in U_i$, so
$x\in\operatorname{int}(F_i)$. Hence $H\subseteq\bigcup_i\operatorname{int}(F_i)$,
which is therefore dense. For the second statement take $G=X$; a dense subset of a
nonempty space is nonempty.
:::

:::{prf:proposition}
:label: prop-baire-subspaces

Let $X$ be a Baire space.

1. If $p\colon Y\to X$ is an open embedding, then $Y$ is a Baire space. In
   particular, every open subspace of $X$ is a Baire space.
1. Every dense $G_\delta$ subset of $X$, with the subspace topology, is a Baire
   space.
1. If $f\colon X\to Y$ is a continuous open surjection, then $Y$ is a Baire
   space.
:::

:::{prf:proof}
(1) Being a Baire space is invariant under homeomorphism, so it is enough to
consider an open subspace $U\subseteq X$. Let $(V_n)$ be dense open subsets of $U$;
they are open in $X$, and so are the sets $W_n=V_n\cup(X\setminus\overline{U})$.
Each $W_n$ is dense in $X$: a nonempty open set $O\subseteq X$ either meets
$X\setminus\overline{U}$, or lies in $\overline{U}$, and then $O\cap U$ is a
nonempty open subset of $U$, which meets $V_n$. So
$\bigcap_nW_n=(\bigcap_nV_n)\cup(X\setminus\overline{U})$ is dense in $X$. A
nonempty open subset of $U$ is open in $X$ and disjoint from $X\setminus\overline{U}$,
so it meets $\bigcap_nV_n$, which is therefore dense in $U$.
(2) Let $G=\bigcap_nU_n$ be dense with $U_n$ open in $X$, and let $(O_n)$ be dense
open subsets of $G$. Write $O_n=G\cap g_n$ with $g_n$ open in $X$. Each $g_n$ is
dense in $X$: a nonempty open set $W\subseteq X$ meets $G$, and $W\cap G$ is a
nonempty open subset of $G$, which meets $O_n\subseteq g_n$. The sets
$g_n\cap U_n$ are dense and open by {prf:ref}`lem-finite-dense-open` (1), as
$U_n\supseteq G$ is dense, and $\bigcap_n(g_n\cap U_n)=\bigcap_nO_n$. So
$\bigcap_nO_n$ is dense in $X$, and a nonempty open subset $W\cap G$ of $G$, with
$W$ open in $X$ and nonempty, meets it.
(3) Let $(V_n)$ be dense open subsets of $Y$. The sets $f^{-1}(V_n)$ are open, as
$f$ is continuous, and dense, as $f$ is open: a nonempty open $W\subseteq X$ has a
nonempty open image, which meets $V_n$. So $f^{-1}(\bigcap_nV_n)=\bigcap_nf^{-1}(V_n)$
is dense in $X$. If $O\subseteq Y$ is open and nonempty, $f^{-1}(O)$ is open and
nonempty, as $f$ is surjective, so it meets $f^{-1}(\bigcap_nV_n)$, and $O$ meets
$\bigcap_nV_n$.
:::

:::{prf:theorem} Second Baire theorem
:label: thm-baire-locally-compact

Let $X$ be a Hausdorff space in which every point has a compact neighbourhood (a
locally compact Hausdorff space, see {prf:ref}`def-locally-compact-space`). Then
$X$ is a Baire space, and so is every $G_\delta$ subset of $X$.
:::

:::{prf:proof}
First, if $x\in X$ and $U$ is an open neighbourhood of $x$, there is an open
neighbourhood $V$ of $x$ with $\overline{V}$ compact and contained in $U$. Indeed,
let $K$ be a compact neighbourhood of $x$ and $U'=U\cap\operatorname{int}(K)$. The
set $K\setminus U'$ is compact, so, as $X$ is Hausdorff, there are disjoint open
sets $O\ni x$ and $P\supseteq K\setminus U'$. Then $V=O\cap U'$ is contained in the
closed set $K\setminus P$, so $\overline{V}\subseteq K\setminus P\subseteq U'$, and
$\overline{V}$ is compact, as a closed subset of $K$ (compact sets are closed in a
Hausdorff space).

Let $(U_n)$ be dense open sets and $W$ a nonempty open set. Choose a nonempty open
set $B_0$ with $\overline{B_0}$ compact and $\overline{B_0}\subseteq W\cap U_0$, and,
given $B_n$, a nonempty open set $B_{n+1}$ with $\overline{B_{n+1}}$ compact and
$\overline{B_{n+1}}\subseteq B_n\cap U_{n+1}$; this is possible as
$B_n\cap U_{n+1}$ is nonempty and open. The sets $\overline{B_n}$ form a decreasing
sequence of nonempty closed subsets of the compact set $\overline{B_0}$, so their
intersection is nonempty, and it is contained in $W\cap\bigcap_nU_n$. So
$\bigcap_nU_n$ is dense.

Let $G\subseteq X$ be a $G_\delta$ set. Its closure $\overline{G}$ is a Hausdorff
space in which every point has a compact neighbourhood (the intersection of
$\overline{G}$ with a compact neighbourhood in $X$), so it is a Baire space by the
first part, and $G$ is a dense $G_\delta$ subset of $\overline{G}$ (the intersection
with $\overline{G}$ of open subsets of $X$). So $G$ is a Baire space by
{prf:ref}`prop-baire-subspaces` (2).
:::

% history

The theorem on countable intersections of dense open sets was first proved for the real line by
Osgood, in a paper of 1897 on the integration of series term by term {cite:p}`Osgood1897`, and,
independently, for Euclidean spaces by Baire, in the thesis of 1899 on functions of real
variables {cite:p}`Baire1899`; the credit is Bourbaki's (Historical Note to Chapter IX of
{cite}`Bourbaki1989b`). Baire divided the sets of points into those of the first and of the
second category, which are the meagre sets and the sets that are not meagre, and characterised
by means of these notions the limits of sequences of continuous functions. Hausdorff took the
two categories into the book of 1914, with credit to Baire, and proved there that the theorem
holds in every complete metric space (Chapter VIII, §9, pp. 327–328 of {cite}`Hausdorff1914`).

The $G_\delta$ sets appear in papers of W. H. Young of 1903, under the name of inner limiting
sets: these are the sets of the points that lie, for every member of a sequence of families of
intervals, inside at least one interval of the family {cite:p}`Young1903`. In the same year
Young studied how the points of continuity of a function can be distributed on the line
{cite:p}`Young1903Stetigkeitspunkte`. The notation $G_\delta$ is in Hausdorff's book, with the
proofs that a closed set in a metric space is a $G_\delta$ set and that the points of continuity
of a function form one (Chapter VIII, §7 and Chapter IX, §3 of {cite}`Hausdorff1914`).

Čech proved the category theorem in 1937 for the spaces that are $G_\delta$ sets in a compact
Hausdorff space {cite:p}`Cech1937`. They include the completely metrizable spaces and the
locally compact Hausdorff spaces of {prf:ref}`thm-baire-locally-compact` (Section 3.9 of
{cite}`Engelking1989`). The words meagre set and Baire space are those of Bourbaki, who defined
Baire spaces in 1948 by the conclusion of the theorem ({cite}`Bourbaki1948`; notes to Section
3.9 of {cite}`Engelking1989`). A product of two Baire spaces need not be a Baire space; the
first example was given by Oxtoby in 1961, with the continuum hypothesis as an assumption
({cite}`Oxtoby1961`; Exercise 3.9.J of {cite}`Engelking1989`).

The text follows Kechris's book on descriptive set theory (Sections 3 and 8 of
{cite}`Kechris1995`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Topology/GDelta/Basic.lean` (by Sébastien Gouëzel and Yury
Kudryashov), `Mathlib/Topology/GDelta/MetrizableSpace.lean` (Gouëzel,
Kudryashov, and Aaron Liu), `Mathlib/Topology/Separation/GDelta.lean`
(Johannes Hölzl and Mario Carneiro), `Mathlib/Topology/Baire/Lemmas.lean`
(Gouëzel), `Mathlib/Topology/Baire/LocallyCompactRegular.lean` (Damien
Thomine), and `Mathlib/Topology/Baire/BaireMeasurable.lean` (Felix
Weilacher), with the class of Baire spaces in
`Mathlib/Topology/Defs/Basic.lean` (Hölzl, Carneiro, and Jeremy Avigad).
