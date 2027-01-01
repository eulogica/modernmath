(sec-ideals-natural-numbers)=
# Ideals on the natural numbers

An ideal on a countably infinite set is a family of subsets that contains the finite sets
and is closed under subsets and finite unions. Identified with the set of characteristic functions
of its members, it is a subset of a Cantor space, and so it has a place in the Borel
hierarchy. The ideals $\mathrm{Fin}$, $\mathrm{Fin}^{\omega}$, and
$\mathrm{Fin}\otimes\mathrm{Fin}$ are complete for the classes
$\boldsymbol{\Sigma}^0_2$, $\boldsymbol{\Pi}^0_3$, and $\boldsymbol{\Sigma}^0_4$
({prf:ref}`ex-complete-sets` and {prf:ref}`prop-fin-fin-complete`). Lower
semicontinuous submeasures describe two large classes of ideals: by Mazur's theorem the
$\boldsymbol{\Sigma}^0_2$ ideals are the ideals $\mathrm{Fin}(\varphi)$
({prf:ref}`thm-mazur-fsigma`), which gives a criterion for an ideal to be contained in one of
the ideals of each countable cover of it by $\boldsymbol{\Sigma}^0_2$ ideals
({prf:ref}`prop-fsigma-cover-detection`), and by Solecki's theorem the analytic P-ideals are the
ideals $\mathrm{Exh}(\varphi)$, and also the ideals that are Polish subgroups of
$(\mathcal{P}(\mathbb{N}),\triangle)$ ({prf:ref}`thm-solecki-analytic-p-ideals`). An analytic
P-ideal is either $\boldsymbol{\Sigma}^0_2$ or $\boldsymbol{\Pi}^0_3$-complete
({prf:ref}`cor-analytic-p-ideal-complexity`). Nonpathological submeasures, the suprema of
the measures they dominate, define nonpathological ideals in two senses
({prf:ref}`def-nonpathological-submeasure` and {prf:ref}`def-nonpathological-ideal`); summable
ideals and Farah ideals are examples ({prf:ref}`def-summable-farah-ideals`), and a proper
ideal that is nonpathological in the first sense is an intersection of summable ideals ({prf:ref}`lem-nonpathological-summable-extension`). No proper ideal is
$\boldsymbol{\Pi}^0_2$ ({prf:ref}`prop-proper-ideal-not-gdelta`), and an ideal that
is the intersection of a
$\boldsymbol{\Sigma}^0_2$ set and a $\boldsymbol{\Pi}^0_2$ set is already
$\boldsymbol{\Sigma}^0_2$ ({prf:ref}`thm-ideal-fsigma-gdelta`); hence no ideal is
homeomorphic to $\mathbb{Q}\times\mathcal{N}$
({prf:ref}`cor-ideal-not-rationals-baire`). An analytic ideal fails to be a
P$^+$-ideal exactly when a copy of $\mathrm{Fin}^{\omega}$ sits in it on pairwise disjoint
finite cells ({prf:ref}`lem-finite-cells-p-plus`); the cells come from the Jalali-Naini–Talagrand
theorem on meagre hereditary families
({prf:ref}`thm-hereditary-nonmeagre`).

This page contains:

- [](#sec-ideals-borel-classes): ideals, P-ideals, and tall ideals, the ideals
  $\mathrm{Fin}$, $\mathrm{Fin}^{\omega}$, and $\mathrm{Fin}\otimes\mathrm{Fin}$ and their
  Borel classes, ideals that are the intersection of a $\boldsymbol{\Sigma}^0_2$ set and a
  $\boldsymbol{\Pi}^0_2$ set, and orthogonal ideals and Fréchet ideals;
- [](#sec-ideals-submeasures): lower semicontinuous submeasures, Mazur's theorem and
  countable covers by $\boldsymbol{\Sigma}^0_2$ ideals, Solecki's theorem, the $\boldsymbol{\Sigma}^0_2$ P-ideals, and the density-zero ideal;
  nonpathological submeasures and ideals, summable and Farah ideals, and summable extensions of
  nonpathological ideals; isomorphisms and direct sums of ideals;
- [](#sec-ideals-finite-cells): P$^+$-ideals, finite-cell schemes, the Jalali-Naini–Talagrand
  theorem, and partitions into finite cells of meagre hereditary
  families.

(sec-ideals-borel-classes)=
## Ideals and their Borel classes

:::{prf:definition} Ideals on a countably infinite set
:label: def-ideal-countable-set

Let $M$ be a countably infinite set. An *ideal* on $M$ is a family
$\mathcal{I}\subseteq\mathcal{P}(M)$ that contains every finite subset of $M$ and is closed
under subsets and finite unions: if $A\subseteq B\in\mathcal{I}$, then $A\in\mathcal{I}$, and
if $A,B\in\mathcal{I}$, then $A\cup B\in\mathcal{I}$. It is *proper* if
$M\notin\mathcal{I}$. A set $A\subseteq M$ is *$\mathcal{I}$-positive* if
$A\notin\mathcal{I}$, and the *restriction* of $\mathcal{I}$ to $A$ is
$\mathcal{I}\upharpoonright A=\mathcal{I}\cap\mathcal{P}(A)$. Write $A\subseteq^*B$ if
$A\setminus B$ is finite. A *pseudointersection* of a family of subsets of $M$ is a set
$B\subseteq M$ with $B\subseteq^*A$ for every member $A$ of the family. An ideal
$\mathcal{I}$ is a *P-ideal* if for every sequence $(A_n)$ in $\mathcal{I}$ there is
$A\in\mathcal{I}$ with $A_n\subseteq^*A$ for every $n$. It is *tall*
if every infinite subset of $M$ has an infinite subset that belongs to $\mathcal{I}$.

Identifying each subset of $M$ with its characteristic function identifies $\mathcal{P}(M)$
with the space $2^M$, the product of the discrete topologies, which is compact, metrizable,
and zero-dimensional. With this topology a family of subsets of $M$ is open, closed,
$\boldsymbol{\Sigma}^0_\xi$, $\boldsymbol{\Pi}^0_\xi$, or analytic if it is so as a subset of
$2^M$. A map from $\mathcal{P}(M)$ to
$\mathcal{P}(M')$, for a countable set $M'$, is continuous if and only if for each $m\in M'$
the set of $A$ whose image contains $m$ is clopen.
:::

:::{prf:definition} The ideals $\mathrm{Fin}$, $\mathrm{Fin}^{\omega}$, and $\mathrm{Fin}\otimes\mathrm{Fin}$
:label: def-fin-ideals

The ideal of finite subsets of $\mathbb{N}$ is denoted by $\mathrm{Fin}$. For
$a\subseteq\mathbb{N}\times\mathbb{N}$ and $i\in\mathbb{N}$, the *$i$th row* of $a$ is
$a_i=\{j\in\mathbb{N}:(i,j)\in a\}$. The ideals
$\mathrm{Fin}^{\omega}$ and $\mathrm{Fin}\otimes\mathrm{Fin}$ on $\mathbb{N}\times\mathbb{N}$
are

$$
\begin{aligned}
\mathrm{Fin}^{\omega}&=\{a\subseteq\mathbb{N}\times\mathbb{N}:a_i\text{ is finite for every }i\},\\
\mathrm{Fin}\otimes\mathrm{Fin}&=\{a\subseteq\mathbb{N}\times\mathbb{N}:a_i\text{ is finite for all but finitely many }i\}.
\end{aligned}
$$

Under the identification of a set with its characteristic function, $\mathrm{Fin}$ is the set of
$x\in2^{\mathbb{N}}$ with $x(n)=0$ for all but finitely many $n$, and
$\mathrm{Fin}^{\omega}$ is the set of $0$-$1$ matrices every row of which is eventually $0$,
so that by {prf:ref}`ex-complete-sets` the first is $\boldsymbol{\Sigma}^0_2$-complete
and the second is $\boldsymbol{\Pi}^0_3$-complete.
:::

:::{prf:proposition}
:label: prop-fin-fin-complete

The ideal $\mathrm{Fin}\otimes\mathrm{Fin}\subseteq\mathcal{P}(\mathbb{N}\times\mathbb{N})$
is $\boldsymbol{\Sigma}^0_4$-complete and not $\boldsymbol{\Pi}^0_4$.
:::

:::{prf:proof}
For $i,N\in\mathbb{N}$ the set of $a$ with $a_i\subseteq\{0,\dots,N\}$ is closed, as the
intersection of the clopen sets $\{a:(i,j)\notin a\}$ for $j>N$. So the set of $a$ whose
$i$th row is finite is $\boldsymbol{\Sigma}^0_2$, and

$$
\mathrm{Fin}\otimes\mathrm{Fin}=\bigcup_{k}\bigcap_{i\geq k}\{a:a_i\text{ is finite}\}
$$

is $\boldsymbol{\Sigma}^0_4$, by {prf:ref}`prop-hierarchy-inclusions`
and {prf:ref}`prop-hierarchy-closure`.

Let $X$ be a zero-dimensional Polish space; it has a basis of clopen sets
({prf:ref}`thm-zero-dimensional`). First, every $\boldsymbol{\Sigma}^0_2$ set
$V\subseteq X$ is the union of a sequence of pairwise disjoint closed sets. Indeed,
$V=\bigcup_nF_n$ with $F_n$ closed, and replacing $F_n$ by $F_0\cup\dots\cup F_n$ we may
assume that $(F_n)$ is increasing. The open set $X\setminus F_{n-1}$ (with $F_{-1}=\emptyset$)
is a union of clopen sets, and since $X$ is second countable, of countably many of them,
$W_0,W_1,\dots$; the sets $W_m\setminus(W_0\cup\dots\cup W_{m-1})$ are clopen, pairwise
disjoint, with the same union. So $F_n\setminus F_{n-1}$ is the union of the pairwise
disjoint closed sets $F_n\cap(W_m\setminus(W_0\cup\dots\cup W_{m-1}))$, and $V$ is the
union of all these sets. Second, every $\boldsymbol{\Sigma}^0_3$ set $U\subseteq X$ is the
union of a sequence of pairwise disjoint $\boldsymbol{\Pi}^0_2$ sets. Indeed,
$U=\bigcup_nG_n$ with $G_n\in\boldsymbol{\Pi}^0_2(X)$, which we may assume increasing by
{prf:ref}`prop-hierarchy-closure`. With $G_{-1}=\emptyset$, the set
$X\setminus G_{n-1}$ is $\boldsymbol{\Sigma}^0_2$, hence the union of pairwise disjoint
closed sets $H_{n,m}$, and $U$ is the union of the pairwise disjoint sets $G_n\cap H_{n,m}$,
which are $\boldsymbol{\Pi}^0_2$ by {prf:ref}`prop-hierarchy-inclusions`
and {prf:ref}`prop-hierarchy-closure`.

Now let $B\in\boldsymbol{\Sigma}^0_4(X)$. Then $B=\bigcup_kC_k$ with
$C_k\in\boldsymbol{\Pi}^0_3(X)$ ({prf:ref}`def-borel-hierarchy` and
{prf:ref}`prop-hierarchy-inclusions`), and we may assume that $(C_k)$ is increasing.
Each set $X\setminus C_k$ is $\boldsymbol{\Sigma}^0_3$, so it is the union of pairwise
disjoint $\boldsymbol{\Pi}^0_2$ sets $G_{k,m}$, $m\in\mathbb{N}$. The set
$Z=\{z\in2^{\mathbb{N}}:z(n)=0\text{ for infinitely many }n\}$ is
$\boldsymbol{\Pi}^0_2$-complete ({prf:ref}`ex-complete-sets`), so there are continuous
maps $u_{k,m}\colon X\to2^{\mathbb{N}}$ with $G_{k,m}=u_{k,m}^{-1}(Z)$. Fix a bijection
$\pi\colon\mathbb{N}\to\mathbb{N}\times\mathbb{N}$ and define

$$
g(x)=\{(i,j)\in\mathbb{N}\times\mathbb{N}:u_{\pi(i)}(x)(j)=0\}\qquad(x\in X),
$$

where $u_{\pi(i)}$ stands for $u_{k,m}$ and $G_{\pi(i)}$ for $G_{k,m}$ when $\pi(i)=(k,m)$. Each
condition $(i,j)\in g(x)$ depends continuously on $x$, so $g$ is continuous. The
$i$th row of $g(x)$ is infinite if and only if $u_{\pi(i)}(x)\in Z$, that is, if and only
if $x\in G_{\pi(i)}$. For each $k$ at most one of the disjoint sets $G_{k,m}$ contains $x$,
and one does if and only if $x\notin C_k$. Hence the number of infinite rows of $g(x)$ is
the number of $k$ with $x\notin C_k$. Since $(C_k)$ is increasing, $x\in B$ if and only if
$x\in C_k$ for all but finitely many $k$, if and only if $g(x)\in\mathrm{Fin}\otimes\mathrm{Fin}$.
So $g$ is a continuous reduction of $B$ to $\mathrm{Fin}\otimes\mathrm{Fin}$, and
$\mathrm{Fin}\otimes\mathrm{Fin}$ is $\boldsymbol{\Sigma}^0_4$-hard, hence
$\boldsymbol{\Sigma}^0_4$-complete ({prf:ref}`def-complete-set`). It is not
$\boldsymbol{\Pi}^0_4$ by {prf:ref}`thm-wadge-complete`, since
$2^{\mathbb{N}\times\mathbb{N}}$ is a zero-dimensional Polish space.
:::

:::{prf:proposition}
:label: prop-proper-ideal-not-gdelta

Let $\mathcal{I}$ be a proper ideal on a countably infinite set $M$. Then $\mathcal{I}$ is not
$\boldsymbol{\Pi}^0_2$ in $\mathcal{P}(M)$. In particular, if $\mathcal{I}$ is
$\boldsymbol{\Sigma}^0_2$, then it is $\boldsymbol{\Sigma}^0_2$-complete.
:::

:::{prf:proof}
Every nonempty basic open subset $\{B:B\cap T_0=s\}$ of $\mathcal{P}(M)$, with $T_0\subseteq M$
finite and $s\subseteq T_0$, contains the finite set $s$, which belongs to $\mathcal{I}$; so
$\mathcal{I}$ is dense. Suppose that $\mathcal{I}$ is $\boldsymbol{\Pi}^0_2$, the intersection
of a sequence of open sets $U_n$. Each $U_n$ is dense, since it contains $\mathcal{I}$, so its
complement is closed with empty interior, hence nowhere dense
({prf:ref}`prop-nowhere-dense`), and $\mathcal{I}$ is comeagre
({prf:ref}`prop-meagre`). The map $B\mapsto M\setminus B$ is a homeomorphism of
$\mathcal{P}(M)$, so the family $\{B:M\setminus B\in\mathcal{I}\}$ is comeagre as well, and so
is its intersection with $\mathcal{I}$. The space $\mathcal{P}(M)$ is compact metrizable, hence
Polish ({prf:ref}`ex-polish-spaces`), so by the Baire category theorem
({prf:ref}`thm-baire-category`) a comeagre subset of it, which contains the intersection of
a sequence of dense open sets, is nonempty. If $B$ lies in this intersection, then $B$ and
$M\setminus B$ belong to $\mathcal{I}$, and so does their union $M$, a contradiction.

If $\mathcal{I}$ is $\boldsymbol{\Sigma}^0_2$, it is therefore in
$\boldsymbol{\Sigma}^0_2\setminus\boldsymbol{\Pi}^0_2$, and it is
$\boldsymbol{\Sigma}^0_2$-complete by {prf:ref}`thm-wadge-complete`, since $\mathcal{P}(M)$
is a zero-dimensional Polish space.
:::

The intersections of a $\boldsymbol{\Sigma}^0_2$ set and a $\boldsymbol{\Pi}^0_2$ set are
the differences of two $\boldsymbol{\Pi}^0_2$ sets. The next theorem shows that a family
closed under subsets and finite unions that is such an intersection is already
$\boldsymbol{\Sigma}^0_2$.

:::{prf:theorem} Intersections of $F_\sigma$ and $G_\delta$ sets
:label: thm-ideal-fsigma-gdelta

Let $\mathcal{I}\subseteq\mathcal{P}(\mathbb{N})$ be a nonempty family that is closed under
subsets and finite unions. If $\mathcal{I}=F\cap G$ with $F$ a
$\boldsymbol{\Sigma}^0_2$ set and $G$ a $\boldsymbol{\Pi}^0_2$ set in
$\mathcal{P}(\mathbb{N})=2^{\mathbb{N}}$, then $\mathcal{I}$ is
$\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}
Suppose first that $\mathcal{I}$ contains all finite sets. Write $F=\bigcup_jF_j$ with closed
sets $F_j$. For $j,N\in\mathbb{N}$ and $p\subseteq\{0,\dots,N-1\}$ put

$$
K_{j,N,p}=\{A\subseteq\mathbb{N}:p\cup B\in F_j\text{ for every }B\subseteq A\setminus\{0,\dots,N-1\}\}.
$$

Each $K_{j,N,p}$ is closed. Let $A_l\to A$ with $A_l\in K_{j,N,p}$, and let
$B\subseteq A\setminus\{0,\dots,N-1\}$. Then $B_l=B\cap A_l$ is contained in
$A_l\setminus\{0,\dots,N-1\}$, and $B_l\to B$ coordinatewise because $B\subseteq A$. Hence
the sets $p\cup B_l\in F_j$ converge to $p\cup B$, which therefore lies in the closed set
$F_j$.

Each $K_{j,N,p}$ is contained in $\mathcal{I}$. Let $A\in K_{j,N,p}$ and
$D=A\setminus\{0,\dots,N-1\}$; we show that $D\in\mathcal{I}$, which gives
$A=D\cup(A\cap\{0,\dots,N-1\})\in\mathcal{I}$. If $D$ is finite, this holds. Otherwise
$H=\mathcal{I}\cap\mathcal{P}(D)$ is a subgroup of the group $\mathcal{P}(D)$ under
symmetric difference, since $B\triangle B'\subseteq B\cup B'$, and it is dense in the
compact metrizable space $\mathcal{P}(D)$, since it contains every finite subset of $D$. For
$B\subseteq D$ we have $B\in\mathcal{I}$ if and only if $p\cup B\in\mathcal{I}$, because $p$
is finite; moreover $p\cup B\in F_j\subseteq F$ by the choice of $A$, so $p\cup
B\in\mathcal{I}$ if and only if $p\cup B\in G$. Thus $H$ is the preimage of $G$ under the
continuous map $B\mapsto p\cup B$, and so it is a dense $\boldsymbol{\Pi}^0_2$ subset of
$\mathcal{P}(D)$ ({prf:ref}`prop-hierarchy-closure`). Its complement is the union of
a sequence of closed sets with empty interior, which are nowhere dense
({prf:ref}`prop-nowhere-dense`), so $H$ is comeagre
({prf:ref}`prop-meagre`). For $C\subseteq D$ the map $B\mapsto C\triangle B$ is a
homeomorphism of $\mathcal{P}(D)$, so $C\triangle H$ is comeagre as well. The space
$\mathcal{P}(D)$ is Polish ({prf:ref}`ex-polish-spaces`), so by the Baire category theorem
({prf:ref}`thm-baire-category`) the comeagre set $H\cap(C\triangle H)$, which contains
the intersection of a sequence of dense open sets, is nonempty. If $B$ lies in it, then
$B\in H$ and $C\triangle B\in H$, so $C\subseteq B\cup(C\triangle B)\in\mathcal{I}$. Hence
$H=\mathcal{P}(D)$, and $D\in\mathcal{I}$.

Finally, $\mathcal{I}\subseteq\bigcup_{j,N,p}K_{j,N,p}$. Let $A\in\mathcal{I}$. Then
$\mathcal{P}(A)\subseteq\mathcal{I}\subseteq\bigcup_jF_j$, and $\mathcal{P}(A)$ is a compact
metrizable space, the union of its closed subsets $F_j\cap\mathcal{P}(A)$. By the Baire
category theorem, one of them has nonempty interior in $\mathcal{P}(A)$. A nonempty
relatively open subset of $\mathcal{P}(A)$ contains a set of the form
$\{p\cup B:B\subseteq A\setminus\{0,\dots,N-1\}\}$ with $p\subseteq A\cap\{0,\dots,N-1\}$,
which says exactly that $A\in K_{j,N,p}$. Hence $\mathcal{I}$ is the union of the countably
many closed sets $K_{j,N,p}$, and it is $\boldsymbol{\Sigma}^0_2$.

For the general case, put $A_0=\{n:\{n\}\in\mathcal{I}\}$. Then
$\emptyset\in\mathcal{I}$, $\mathcal{I}\subseteq\mathcal{P}(A_0)$, and $\mathcal{I}$
contains every finite subset of $A_0$. If $A_0$ is finite, then
$\mathcal{I}=\mathcal{P}(A_0)$ is finite, hence closed. Otherwise let
$e\colon\mathbb{N}\to A_0$ be the increasing enumeration of $A_0$, and let
$\iota\colon\mathcal{P}(\mathbb{N})\to\mathcal{P}(\mathbb{N})$ be the continuous map
$\iota(B)=e(B)$. The family $\mathcal{J}=\iota^{-1}(\mathcal{I})$ contains all finite sets,
is closed under subsets and finite unions, and equals $\iota^{-1}(F)\cap\iota^{-1}(G)$, the
intersection of a $\boldsymbol{\Sigma}^0_2$ set and a $\boldsymbol{\Pi}^0_2$ set. By the
first case $\mathcal{J}$ is the union of a sequence of closed, hence compact, sets, and
$\mathcal{I}=\iota(\mathcal{J})$ is the union of their images, which are compact, hence
closed. So $\mathcal{I}$ is $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:corollary} Ideals and $\mathbb{Q}\times\mathcal{N}$
:label: cor-ideal-not-rationals-baire

No family $\mathcal{I}\subseteq\mathcal{P}(\mathbb{N})$ that is closed under subsets and
finite unions is homeomorphic to $\mathbb{Q}\times\mathcal{N}$, where $\mathbb{Q}$ carries
its usual topology and $\mathcal{N}=\mathbb{N}^{\mathbb{N}}$ is the Baire space.
:::

:::{prf:proof}
Let $E\subseteq2^{\mathbb{N}}$ be a subspace and $h\colon\mathbb{Q}\times\mathcal{N}\to E$
a homeomorphism. For $q\in\mathbb{Q}$ put $E_q=h(\{q\}\times\mathcal{N})$, which is closed
in $E$ and homeomorphic to $\mathcal{N}$. Each $E_q$ is Polish
({prf:ref}`ex-polish-spaces`), hence a $\boldsymbol{\Pi}^0_2$ subset of $2^{\mathbb{N}}$
({prf:ref}`thm-gdelta-polish`), so $\overline{E_q}\setminus E_q$ is
$\boldsymbol{\Sigma}^0_2$ and

$$
P=2^{\mathbb{N}}\setminus\bigcup_{q\in\mathbb{Q}}\bigl(\overline{E_q}\setminus E_q\bigr)
$$

is $\boldsymbol{\Pi}^0_2$ ({prf:ref}`prop-hierarchy-closure`). Since $E_q$ is closed
in $E$, we have $\overline{E_q}\cap E=E_q$; hence $E\subseteq P$ and
$\overline{E_q}\cap P=E_q$ for every $q$. Thus
$E=\bigl(\bigcup_q\overline{E_q}\bigr)\cap P$ is the intersection of a
$\boldsymbol{\Sigma}^0_2$ set and a $\boldsymbol{\Pi}^0_2$ set.

If $E$ were closed under subsets and finite unions, {prf:ref}`thm-ideal-fsigma-gdelta`
would make it $\boldsymbol{\Sigma}^0_2$ in $2^{\mathbb{N}}$, that is, the union of a
sequence of closed, hence compact, sets $L_n$. Then $\mathcal{N}$, which is homeomorphic to
the closed subset $E_0$ of $E$, would be the union of the compact sets $E_0\cap L_n$. This
is impossible. If $K\subseteq\mathcal{N}$ is compact, then for each $n$ the set
$S_n=\{x(n):x\in K\}$ is compact in the discrete space $\mathbb{N}$, hence finite, so $K$
is contained in the closed set $\prod_nS_n$, which has empty interior: every nonempty
basic open set, determined by finitely many coordinates, contains a point $x$ with
$x(n)\notin S_n$ for some larger $n$. So a $\sigma$-compact subset of $\mathcal{N}$ is
meagre ({prf:ref}`prop-nowhere-dense` and {prf:ref}`prop-meagre`), whereas $\mathcal{N}$
is a nonempty Polish space ({prf:ref}`ex-polish-spaces`), which is not meagre in itself
by the Baire category theorem ({prf:ref}`thm-baire-category`).
:::

:::{prf:definition} Orthogonal ideals and Fréchet ideals
:label: def-orthogonal-ideal

Let $\mathcal{I}$ be an ideal on a countably infinite set $M$. Its *orthogonal* is

$$
\mathcal{I}^\perp=\{B\subseteq M:A\cap B\text{ is finite for every }A\in\mathcal{I}\},
$$

and $\mathcal{I}^{\perp\perp}=(\mathcal{I}^\perp)^\perp$. The family $\mathcal{I}^\perp$ is an
ideal on $M$, as $A\cap(B\cup B')=(A\cap B)\cup(A\cap B')$, and
$\mathcal{I}\subseteq\mathcal{I}^{\perp\perp}$, by the symmetry of the definition. The ideal
$\mathcal{I}$ is *Fréchet* if $\mathcal{I}=\mathcal{I}^{\perp\perp}$. Moreover
$\mathcal{I}$ is tall if and only if $\mathcal{I}^\perp$ consists of the finite subsets of $M$.
Indeed, if $\mathcal{I}$ is tall, every infinite $B\subseteq M$ contains an infinite
$A\in\mathcal{I}$, and $A\cap B=A$ is infinite, so $B\notin\mathcal{I}^\perp$. If $\mathcal{I}$ is
not tall, some infinite $B\subseteq M$ has only finite subsets in $\mathcal{I}$; then
$A\cap B\in\mathcal{I}$ is finite for every $A\in\mathcal{I}$, and $B\in\mathcal{I}^\perp$.
:::

(sec-ideals-submeasures)=
## Submeasures

:::{prf:definition} Lower semicontinuous submeasures
:label: def-lsc-submeasure

A *submeasure* on $\mathbb{N}$ is a map
$\varphi\colon\mathcal{P}(\mathbb{N})\to[0,\infty]$ with $\varphi(\emptyset)=0$ that is
monotone, $\varphi(A)\leq\varphi(B)$ for $A\subseteq B$, subadditive,
$\varphi(A\cup B)\leq\varphi(A)+\varphi(B)$, and finite on singletons. It is *lower
semicontinuous* if $\varphi(A)=\lim_n\varphi(A\cap\{0,\dots,n-1\})$ for every
$A\subseteq\mathbb{N}$, equivalently, for a submeasure, if it is lower semicontinuous as a
function on $2^{\mathbb{N}}$; it is *finite* if $\varphi(\mathbb{N})<\infty$. A lower
semicontinuous submeasure $\varphi$ defines the ideals

$$
\mathrm{Fin}(\varphi)=\{A\subseteq\mathbb{N}:\varphi(A)<\infty\},\qquad
\mathrm{Exh}(\varphi)=\Bigl\{A\subseteq\mathbb{N}:\lim_n\varphi(A\setminus\{0,\dots,n-1\})=0\Bigr\},
$$

and $\mathrm{Exh}(\varphi)\subseteq\mathrm{Fin}(\varphi)$.
:::

:::{prf:theorem} Mazur's theorem
:label: thm-mazur-fsigma

An ideal $\mathcal{I}$ on $\mathbb{N}$ is $\boldsymbol{\Sigma}^0_2$ if and only if
$\mathcal{I}=\mathrm{Fin}(\varphi)$ for some lower semicontinuous submeasure $\varphi$ on
$\mathbb{N}$.
:::

:::{prf:proof}
If $\mathcal{I}=\mathrm{Fin}(\varphi)$, then $\mathcal{I}$ is the union over $k\in\mathbb{N}$
of the sets $\{A:\varphi(A)\leq k\}=\bigcap_n\{A:\varphi(A\cap\{0,\dots,n-1\})\leq k\}$,
which are closed, as intersections of clopen sets; so $\mathcal{I}$ is
$\boldsymbol{\Sigma}^0_2$. Conversely, let $\mathcal{I}$ be $\boldsymbol{\Sigma}^0_2$. If
$\mathcal{I}=\mathcal{P}(\mathbb{N})$, take $\varphi=0$. Otherwise $\mathcal{I}$ is proper,
and we use without proof that there is a map $f$ from the finite subsets
of $\mathbb{N}$ to $[0,\infty)$ such that $f(a)\leq f(b)$ for $a\subseteq b$,
$f(a\cup b)\leq f(a)+f(b)$, and
$\mathcal{I}=\{A:\lim_nf(A\cap\{0,\dots,n-1\})<\infty\}$. Let $f'(\emptyset)=0$ and $f'(a)=f(a)$
for $a\neq\emptyset$; then $f'$ has the same two properties, and
$\varphi(A)=\sup_nf'(A\cap\{0,\dots,n-1\})$ is a lower semicontinuous submeasure with
$\mathrm{Fin}(\varphi)=\mathcal{I}$, since $f'(A\cap\{0,\dots,n-1\})$ increases with $n$
and differs from $f(A\cap\{0,\dots,n-1\})$ only while $A\cap\{0,\dots,n-1\}$ is empty.
:::

:::{prf:proposition} Countable covers by $\boldsymbol{\Sigma}^0_2$ ideals
:label: prop-fsigma-cover-detection

For an ideal $\mathcal{I}$ on $\mathbb{N}$ the following are equivalent.

1. For every sequence of sets $B_k\in\mathcal{I}$ and lower semicontinuous submeasures
   $\varphi_k$ on $\mathbb{N}$ with $\varphi_k(B_k)=\infty$, $k\in\mathbb{N}$, there is
   $D\in\mathcal{I}$ with $\varphi_k(D\cap B_k)=\infty$ for every $k$.
2. Whenever $\mathcal{I}\subseteq\bigcup_{k\in\mathbb{N}}\mathcal{J}_k$ for
   $\boldsymbol{\Sigma}^0_2$ ideals $\mathcal{J}_k$ on $\mathbb{N}$, some $\mathcal{J}_k$ contains
   $\mathcal{I}$.
:::

:::{prf:proof}
Assume (1), and let $\mathcal{I}\subseteq\bigcup_k\mathcal{J}_k$ with $\boldsymbol{\Sigma}^0_2$
ideals $\mathcal{J}_k$. If no $\mathcal{J}_k$ contains $\mathcal{I}$, choose
$B_k\in\mathcal{I}\setminus\mathcal{J}_k$, and by {prf:ref}`thm-mazur-fsigma` lower
semicontinuous submeasures $\varphi_k$ with $\mathcal{J}_k=\mathrm{Fin}(\varphi_k)$; then
$\varphi_k(B_k)=\infty$. By (1) some $D\in\mathcal{I}$ has $\varphi_k(D\cap B_k)=\infty$, hence
$D\notin\mathcal{J}_k$, for every $k$, a contradiction.

Assume (2), and let $B_k$ and $\varphi_k$ be as in (1). The map
$\psi_k(A)=\varphi_k(A\cap B_k)$ is a lower semicontinuous submeasure, so
$\mathcal{J}_k=\mathrm{Fin}(\psi_k)$ is a $\boldsymbol{\Sigma}^0_2$ ideal
({prf:ref}`thm-mazur-fsigma`), and $B_k\in\mathcal{I}\setminus\mathcal{J}_k$. By (2),
$\mathcal{I}\not\subseteq\bigcup_k\mathcal{J}_k$, so some $D\in\mathcal{I}$ lies in no
$\mathcal{J}_k$, that is, $\varphi_k(D\cap B_k)=\infty$ for every $k$.
:::

:::{prf:definition} Finite-to-one reductions
:label: def-finite-to-one-reduction

Let $\mathcal{I}$ be an ideal on $\mathbb{N}$ and $\mathcal{J}$ an ideal on a countably
infinite set $M$. Then $\mathcal{J}\leq_f\mathcal{I}$ if there is a finite-to-one map
$h\colon\mathbb{N}\to M$ such that $A\in\mathcal{J}$ if and only if
$h^{-1}(A)\in\mathcal{I}$, for every $A\subseteq M$. The map
$A\mapsto h^{-1}(A)$ from $\mathcal{P}(M)$ to $\mathcal{P}(\mathbb{N})$ is then a continuous
reduction of $\mathcal{J}$ to $\mathcal{I}$.
:::

:::{prf:theorem} Solecki's theorem
:label: thm-solecki-analytic-p-ideals

For an ideal $\mathcal{I}$ on $\mathbb{N}$ the following are equivalent:

1. $\mathcal{I}$ is a Polish subgroup of the compact group $(\mathcal{P}(\mathbb{N}),\triangle)$,
   where $\triangle$ is symmetric difference;
2. $\mathcal{I}$ is an analytic P-ideal;
3. $\mathcal{I}=\mathrm{Exh}(\varphi)$ for some finite lower semicontinuous submeasure
   $\varphi$ on $\mathbb{N}$.
:::

The first condition can be stated in another way: $\mathcal{I}$ is
*Polishable*, that is, some Polish group topology on $\mathcal{I}$ has as its Borel sets
the Borel subsets of $\mathcal{I}$ for the topology inherited from $\mathcal{P}(\mathbb{N})$.
This is the same as being a Polish subgroup ({prf:ref}`rem-cc-terminology`). A Polish group
topology on a Polish subgroup generates the inherited Borel structure
({prf:ref}`prop-cc-polish-subgroup-ranges`). Conversely, if $\tau$ is a Polish group
topology on $\mathcal{I}$ whose Borel sets are the Borel subsets of $\mathcal{I}$, the
inclusion of $(\mathcal{I},\tau)$ in $\mathcal{P}(\mathbb{N})$ is an injective Borel map, so
$\mathcal{I}$ is Borel by {prf:ref}`thm-lusin-souslin`, and the open sets of $\tau$ are
Borel in $\mathcal{P}(\mathbb{N})$.

:::{prf:theorem} Dichotomy for analytic P-ideals
:label: thm-solecki-dichotomy

Let $\mathcal{I}$ be an analytic P-ideal on $\mathbb{N}$. Then exactly one of the following
holds:

1. $\mathrm{Fin}^{\omega}\leq_f\mathcal{I}$;
2. there is a lower semicontinuous submeasure $\psi$ on $\mathbb{N}$ with
   $\mathcal{I}=\mathrm{Fin}(\psi)=\mathrm{Exh}(\psi)$.
:::

:::{prf:corollary} Borel complexity of analytic P-ideals
:label: cor-analytic-p-ideal-complexity

Every analytic P-ideal on $\mathbb{N}$ is $\boldsymbol{\Pi}^0_3$. Moreover, it is either
$\boldsymbol{\Pi}^0_3$-complete or $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}
Let $\mathcal{I}$ be an analytic P-ideal. By {prf:ref}`thm-solecki-analytic-p-ideals`,
$\mathcal{I}=\mathrm{Exh}(\varphi)$ for a lower semicontinuous submeasure $\varphi$, and

$$
\mathrm{Exh}(\varphi)=\bigcap_{k\geq1}\bigcup_n\{A:\varphi(A\setminus\{0,\dots,n-1\})\leq1/k\},
$$

where each set $\{A:\varphi(A\setminus\{0,\dots,n-1\})\leq1/k\}$ is closed by lower
semicontinuity, as in the proof of {prf:ref}`thm-mazur-fsigma`. So $\mathcal{I}$ is
$\boldsymbol{\Pi}^0_3$ ({prf:ref}`prop-hierarchy-closure`
and {prf:ref}`prop-hierarchy-inclusions`). By {prf:ref}`thm-solecki-dichotomy`, either
$\mathrm{Fin}^{\omega}\leq_f\mathcal{I}$, and then $\mathcal{I}$ is
$\boldsymbol{\Pi}^0_3$-hard, since $\mathrm{Fin}^{\omega}$ is $\boldsymbol{\Pi}^0_3$-complete
({prf:ref}`def-fin-ideals` and {prf:ref}`ex-complete-sets`) and reduces continuously to $\mathcal{I}$
({prf:ref}`def-finite-to-one-reduction`), hence $\boldsymbol{\Pi}^0_3$-complete; or
$\mathcal{I}=\mathrm{Fin}(\psi)$ for a lower semicontinuous submeasure $\psi$, and then
$\mathcal{I}$ is $\boldsymbol{\Sigma}^0_2$ by {prf:ref}`thm-mazur-fsigma`.
:::

:::{prf:corollary} $\boldsymbol{\Sigma}^0_2$ P-ideals
:label: cor-fsigma-p-ideals

An ideal $\mathcal{I}$ on $\mathbb{N}$ is a $\boldsymbol{\Sigma}^0_2$ P-ideal if and only if
$\mathcal{I}=\mathrm{Fin}(\psi)=\mathrm{Exh}(\psi)$ for some lower semicontinuous
submeasure $\psi$ on $\mathbb{N}$.
:::

:::{prf:proof}
Suppose that $\mathcal{I}=\mathrm{Fin}(\psi)=\mathrm{Exh}(\psi)$. Then $\mathcal{I}$ is
$\boldsymbol{\Sigma}^0_2$ by {prf:ref}`thm-mazur-fsigma`. The map
$\psi'=\min(\psi,1)$ is a finite lower semicontinuous submeasure (for subadditivity, note
that $\min(\psi(A\cup B),1)\leq1$ when $\psi(A)\geq1$ or $\psi(B)\geq1$), and
$\mathrm{Exh}(\psi')=\mathrm{Exh}(\psi)$, so $\mathcal{I}$ is a P-ideal by
{prf:ref}`thm-solecki-analytic-p-ideals`. Conversely, let $\mathcal{I}$ be a
$\boldsymbol{\Sigma}^0_2$ P-ideal. It is Borel, hence analytic
({prf:ref}`prop-analytic-closure`). If $\mathrm{Fin}^{\omega}\leq_f\mathcal{I}$, then
$\mathcal{I}$ would be $\boldsymbol{\Pi}^0_3$-hard, since $\mathrm{Fin}^{\omega}$ is
$\boldsymbol{\Pi}^0_3$-complete ({prf:ref}`def-fin-ideals` and
{prf:ref}`ex-complete-sets`) and reduces continuously to $\mathcal{I}$
({prf:ref}`def-finite-to-one-reduction`), hence not $\boldsymbol{\Sigma}^0_3$ by
{prf:ref}`thm-wadge-complete`; but $\boldsymbol{\Sigma}^0_2$ sets are
$\boldsymbol{\Sigma}^0_3$ ({prf:ref}`prop-hierarchy-inclusions`). So the second
alternative of {prf:ref}`thm-solecki-dichotomy` holds.
:::

:::{prf:definition} The density-zero ideal
:label: def-density-zero-ideal

The *density-zero ideal* is

$$
\mathcal{Z}=\Bigl\{A\subseteq\mathbb{N}:\lim_{n\to\infty}\frac{|A\cap\{0,1,\dots,n\}|}{n+1}=0\Bigr\},
$$

the ideal of sets of asymptotic density zero.
:::

:::{prf:proposition}
:label: prop-density-zero-ideal

The density-zero ideal $\mathcal{Z}$ is a tall P-ideal; it is $\boldsymbol{\Pi}^0_3$ and not
$\boldsymbol{\Sigma}^0_2$. Hence it is
$\boldsymbol{\Pi}^0_3$-complete.
:::

:::{prf:proof}
For $A\subseteq\mathbb{N}$ put $d_n(A)=|A\cap\{0,\dots,n\}|/(n+1)$ and $\varphi(A)=\sup_nd_n(A)$.
Each $d_n$ is monotone and subadditive, has values in $[0,1]$, and depends only on
$A\cap\{0,\dots,n\}$; so $\varphi$ is a finite lower semicontinuous submeasure. For all $m$ and $n$,

$$
d_n(A)\leq\frac{m}{n+1}+\varphi(A\setminus\{0,\dots,m-1\}),\qquad
\varphi(A\setminus\{0,\dots,m-1\})\leq\sup_{k\geq m}d_k(A),
$$

the second because $d_k(A\setminus\{0,\dots,m-1\})=0$ for $k<m$. Hence
$\mathcal{Z}=\mathrm{Exh}(\varphi)$, which is an analytic P-ideal by
{prf:ref}`thm-solecki-analytic-p-ideals` and $\boldsymbol{\Pi}^0_3$ by
{prf:ref}`cor-analytic-p-ideal-complexity`. It is tall: an infinite set has elements
$b_0<b_1<\cdots$ with $b_k\geq2^k$, and $d_n(\{b_0,b_1,\dots\})\leq(1+\log_2(n+1))/(n+1)$, which tends
to $0$.

Suppose that $\mathcal{Z}$ is $\boldsymbol{\Sigma}^0_2$. Then $\mathcal{Z}=\mathrm{Fin}(\psi)$ for a
lower semicontinuous submeasure $\psi$ ({prf:ref}`thm-mazur-fsigma`). Let $X_k$ be the set of all
$n$ such that $2^k$ divides $n+1$. Then $d_n(X_k)\leq2^{-k}$, with equality when $2^k$ divides $n+1$.
So $X_k\notin\mathcal{Z}$, that is, $\psi(X_k)=\infty$, and there is a finite set $F_k\subseteq X_k$
with $\psi(F_k)\geq k$. Let $F=\bigcup_kF_k$. Then $\psi(F)=\infty$, so $F\notin\mathcal{Z}$. But
$X_j\subseteq X_k$ for $j\geq k$, so $F\setminus X_k\subseteq F_0\cup\dots\cup F_{k-1}$ is finite, and
$\limsup_nd_n(F)\leq2^{-k}$. This holds for every $k$, so $F\in\mathcal{Z}$, a contradiction. Hence
$\mathcal{Z}$ is not $\boldsymbol{\Sigma}^0_2$, and it is $\boldsymbol{\Pi}^0_3$-complete by
{prf:ref}`cor-analytic-p-ideal-complexity`.
:::

:::{prf:definition} Nonpathological submeasures
:label: def-nonpathological-submeasure

Let $M$ be $\mathbb{N}$ or a nonempty finite set. Submeasures on $\mathbb{N}$ are as in
{prf:ref}`def-lsc-submeasure`; for finite $M$, a *submeasure* on $M$ is a map
$\varphi\colon\mathcal{P}(M)\to[0,\infty)$ with $\varphi(\emptyset)=0$ that is monotone and
subadditive. For $w\colon M\to[0,\infty)$ the *measure* $\mu_w$ on $M$ is
$\mu_w(A)=\sum_{n\in A}w(n)$. For maps $\psi,\varphi\colon\mathcal{P}(M)\to[0,\infty]$ write
$\psi\leq\varphi$ if $\psi(A)\leq\varphi(A)$ for every $A\subseteq M$. A submeasure $\varphi$ on $M$
is *nonpathological* if

$$
\varphi(A)=\sup\{\mu_w(A):\mu_w\leq\varphi\}\qquad(A\subseteq M),
$$

and *pathological* otherwise. If $W$ is a set of maps $w\colon\mathbb{N}\to[0,\infty)$ with
$\sup_{w\in W}w(n)<\infty$ for every $n$, then $\varphi(A)=\sup_{w\in W}\mu_w(A)$ is a
nonpathological lower semicontinuous submeasure on $\mathbb{N}$: it vanishes at $\emptyset$, it is
monotone and subadditive because every $\mu_w$ is, it is finite on singletons by assumption, it is
lower semicontinuous because
$\varphi(A)=\sup_{w\in W}\sup_n\mu_w(A\cap\{0,\dots,n-1\})=\sup_n\varphi(A\cap\{0,\dots,n-1\})$,
and $\mu_w\leq\varphi$ for every $w\in W$. In particular a nonpathological submeasure on
$\mathbb{N}$ is lower semicontinuous, taking for $W$ the set of $w$ with $\mu_w\leq\varphi$, and
every measure $\mu_w$ is a nonpathological submeasure. The supremum is sometimes taken over all
finitely additive measures $\mu\leq\varphi$ on $M$; for lower semicontinuous submeasures this gives
the same notion.
:::

:::{prf:definition} Nonpathological ideals
:label: def-nonpathological-ideal

An ideal $\mathcal{I}$ on $\mathbb{N}$ is *nonpathological in the $\mathrm{Fin}$ sense* if
$\mathcal{I}=\mathrm{Fin}(\varphi)$ for a nonpathological submeasure $\varphi$ on $\mathbb{N}$, and
*nonpathological in the $\mathrm{Exh}$ sense* if $\mathcal{I}=\mathrm{Exh}(\varphi)$ for a
nonpathological submeasure $\varphi$ on $\mathbb{N}$.
:::

:::{prf:definition} Summable and Farah ideals
:label: def-summable-farah-ideals

For $h\colon\mathbb{N}\to[0,\infty)$ the *summable ideal* of $h$ is

$$
\mathcal{I}_h=\Bigl\{A\subseteq\mathbb{N}:\sum_{n\in A}h(n)<\infty\Bigr\}
=\mathrm{Fin}(\mu_h)=\mathrm{Exh}(\mu_h),
$$

the last equality because the tails of a convergent series tend to $0$. Let $(P_k)_{k\in\mathbb{N}}$
be a partition of $\mathbb{N}$ into finite nonempty sets and, for each $k$, let $\vartheta_k$ be a
submeasure on $P_k$ ({prf:ref}`def-nonpathological-submeasure`). The *Farah ideal* of
$(\vartheta_k)$ is

$$
\mathcal{J}=\Bigl\{A\subseteq\mathbb{N}:\sum_k\vartheta_k(A\cap P_k)<\infty\Bigr\}.
$$

The map $\varphi(A)=\sum_k\vartheta_k(A\cap P_k)$ is a lower semicontinuous submeasure, as every
$P_k$ is finite, and $\mathcal{J}=\mathrm{Fin}(\varphi)=\mathrm{Exh}(\varphi)$: if
$\varphi(A)<\infty$, then $\varphi(A\setminus\{0,\dots,n-1\})$ is at most the sum of
$\vartheta_k(A\cap P_k)$ over the $k$ with $P_k\not\subseteq\{0,\dots,n-1\}$, which tends to $0$ as
$n\to\infty$. Partitioning $\mathbb{N}$ into singletons shows that summable ideals are Farah ideals.
:::

:::{prf:lemma} Summable ideals containing a nonpathological ideal
:label: lem-nonpathological-summable-extension

Let $\psi$ be a nonpathological submeasure on $\mathbb{N}$, and let $X\subseteq\mathbb{N}$ with
$X\notin\mathrm{Fin}(\psi)$. There is $h\colon\mathbb{N}\to[0,\infty)$ with
$\mathrm{Fin}(\psi)\subseteq\mathcal{I}_h$ and $X\notin\mathcal{I}_h$. In particular a proper ideal
that is nonpathological in the $\mathrm{Fin}$ sense is contained in a proper summable ideal, and it is
the intersection of the summable ideals that contain it.
:::

:::{prf:proof}
As $\psi(X)=\infty$ and $\psi$ is lower semicontinuous, for every $l\geq1$ there is a finite
$F_l\subseteq X$ with $\psi(F_l)>2^l$, and as $\psi$ is nonpathological there is $w_l$ with
$\mu_{w_l}\leq\psi$ and $\mu_{w_l}(F_l)\geq2^l$. Let $h(n)=\sum_{l\geq1}2^{-l}w_l(n)$; then
$h(n)\leq\sum_l2^{-l}\psi(\{n\})=\psi(\{n\})<\infty$. For $A\subseteq\mathbb{N}$,
$\sum_{n\in A}h(n)=\sum_l2^{-l}\mu_{w_l}(A)\leq\psi(A)$, so $\mathrm{Fin}(\psi)\subseteq\mathcal{I}_h$;
and $\sum_{n\in X}h(n)\geq\sum_l2^{-l}\mu_{w_l}(F_l)\geq\sum_l1=\infty$. If
$\mathcal{I}=\mathrm{Fin}(\psi)$ is proper, taking $X=\mathbb{N}$ gives a proper summable ideal
containing $\mathcal{I}$, and taking every $X\notin\mathcal{I}$ shows that $\mathcal{I}$ is the
intersection of the summable ideals containing it.
:::

:::{prf:definition} Isomorphic ideals and direct sums
:label: def-ideal-isomorphism

Ideals $\mathcal{I}$ on a countably infinite set $M$ and $\mathcal{J}$ on a countably infinite set
$N$ are *isomorphic* if there is a bijection $f\colon N\to M$ such that, for every
$A\subseteq M$, $f^{-1}[A]\in\mathcal{J}$ if and only if $A\in\mathcal{I}$. The *direct sum* of
$\mathcal{I}$ and $\mathcal{J}$ is the ideal

$$
\mathcal{I}\oplus\mathcal{J}=\bigl\{A\subseteq(\{0\}\times M)\cup(\{1\}\times N):A(0)\in\mathcal{I},\
A(1)\in\mathcal{J}\bigr\}
$$

on $(\{0\}\times M)\cup(\{1\}\times N)$, where $A(0)=\{m:(0,m)\in A\}$ and $A(1)=\{n:(1,n)\in A\}$.
Isomorphism of ideals is also defined with an arbitrary map $f\colon N\to M$ in place of a
bijection; here $f$ is a bijection.
:::

(sec-ideals-finite-cells)=
## Finite cells and P$^+$-ideals

:::{prf:definition} P$^+$-ideals
:label: def-p-plus-ideal

An ideal $\mathcal{I}$ on a countably infinite set $M$ is a *P$^+$-ideal* if every
decreasing sequence $(X_n)$ of $\mathcal{I}$-positive sets has an $\mathcal{I}$-positive
pseudointersection: a set $X\notin\mathcal{I}$ with $X\setminus X_n$ finite for every $n$.
:::

:::{prf:lemma}
:label: lem-fsigma-p-plus

Every $\boldsymbol{\Sigma}^0_2$ ideal on $\mathbb{N}$ is a P$^+$-ideal.
:::

:::{prf:proof}
Let $\mathcal{I}$ be a $\boldsymbol{\Sigma}^0_2$ ideal on $\mathbb{N}$. By
{prf:ref}`thm-mazur-fsigma`, $\mathcal{I}=\mathrm{Fin}(\varphi)$ for a lower
semicontinuous submeasure $\varphi$. Let $(X_n)$ be a decreasing sequence of
$\mathcal{I}$-positive sets. Then $\varphi(X_n)=\infty$, so by lower semicontinuity there is
a finite set $E_n\subseteq X_n$ with $\varphi(E_n)\geq n$. Put $X=\bigcup_nE_n$. For each $n$,
$X\setminus X_n\subseteq E_0\cup\dots\cup E_{n-1}$, since $E_k\subseteq X_k\subseteq X_n$
for $k\geq n$; so $X\setminus X_n$ is finite. And $\varphi(X)\geq\varphi(E_n)\geq n$ for
every $n$, so $X\notin\mathcal{I}$.
:::

:::{prf:definition} Finite-cell schemes
:label: def-finite-cell-scheme

Let $\mathcal{I}$ be an ideal on a countably infinite set $M$, and let $\mathcal{K}$ be one
of the ideals $\mathrm{Fin}^{\omega}$ and $\mathrm{Fin}\otimes\mathrm{Fin}$ on
$\mathbb{N}\times\mathbb{N}$. For a family $(F_{i,j})_{i,j\in\mathbb{N}}$ of subsets of $M$ and
$a\subseteq\mathbb{N}\times\mathbb{N}$, the *cell union* of $a$ is
$\bigcup_{(i,j)\in a}F_{i,j}$. A *finite-cell $\mathcal{K}$-scheme* for $\mathcal{I}$
is a family $(F_{i,j})_{i,j\in\mathbb{N}}$ of pairwise disjoint nonempty finite subsets of
$M$ such that, for every $a\subseteq\mathbb{N}\times\mathbb{N}$, the cell union of $a$
belongs to $\mathcal{I}$ if and only if $a\in\mathcal{K}$. The map sending $a$ to its cell union is then
a continuous reduction of $\mathcal{K}$ to $\mathcal{I}$.
:::

:::{prf:theorem} Jalali-Naini–Talagrand theorem
:label: thm-hereditary-nonmeagre

Let $\mathcal{J}$ be a family of subsets of $\mathbb{N}$ that contains every subset of each of its members.

1. The family $\mathcal{J}$ is not meagre in $2^{\mathbb{N}}$ if and only if for every sequence
   $(s_i)_{i\geq1}$ of disjoint finite subsets of $\mathbb{N}$ there is an infinite set $a\subseteq\mathbb{N}$ with
   $\bigcup_{i\in a}s_i\in\mathcal{J}$.
2. If moreover $\mathcal{J}$ contains all finite sets, is closed under finite unions, and does not contain
   $\mathbb{N}$, then $\mathcal{J}$ is meagre if and only if it has the Baire property.
:::

:::{prf:lemma}
:label: lem-meagre-hereditary-cells

Let $A$ be a countably infinite set and $\mathcal{H}\subseteq\mathcal{P}(A)$ a family that
is closed under subsets and meagre in $\mathcal{P}(A)$. There is a partition
$(F_j)_{j\in\mathbb{N}}$ of $A$ into nonempty finite sets such that the union of any infinitely
many of the sets $F_j$ does not belong to $\mathcal{H}$.
:::

:::{prf:proof}
If $\mathcal{H}$ is empty, the partition of $A$ into singletons will do; so let $\mathcal{H}$
be nonempty, and hence $\emptyset\in\mathcal{H}$. Enumerate $A=\{a_0,a_1,\dots\}$ without
repetitions. The bijection $k\mapsto a_k$ induces a homeomorphism from $2^{\mathbb{N}}$ onto
$\mathcal{P}(A)$, which carries a family $\mathcal{H}'$ of subsets of $\mathbb{N}$ onto
$\mathcal{H}$; this family contains every subset of each of its members and is meagre in
$2^{\mathbb{N}}$ ({prf:ref}`prop-meagre`). By {prf:ref}`thm-hereditary-nonmeagre`(1)
there is a sequence $(s_i)_{i\geq1}$ of disjoint finite subsets of $\mathbb{N}$ such that
$\bigcup_{i\in a}s_i\notin\mathcal{H}'$ for every infinite set $a$. Only finitely many $s_i$
are empty, since the union of infinitely many empty ones is $\emptyset\in\mathcal{H}'$. Let
$t_0,t_1,\dots$ be the nonempty sets $s_i$, in their order, and let $r_0,r_1,\dots$ be the
elements of $\mathbb{N}$ outside $\bigcup_it_i$, finitely or infinitely many. Put
$F_j=\{a_k:k\in t_j\}\cup\{a_{r_j}\}$ if $r_j$ is defined, and
$F_j=\{a_k:k\in t_j\}$ otherwise. The sets $F_j$, $j\in\mathbb{N}$, are nonempty, finite, and
pairwise disjoint, and they cover $A$. A union of infinitely many of them contains the set
$\{a_k:k\in t_j\text{ for some }j\in J\}$ for an infinite set $J$, which does not belong to
$\mathcal{H}$; since $\mathcal{H}$ is closed under subsets, neither does the union.
:::

:::{prf:lemma} Finite cells and P$^+$-ideals
:label: lem-finite-cells-p-plus

Let $\mathcal{I}$ be an analytic ideal on a countably infinite set $M$. Then $\mathcal{I}$ is
not a P$^+$-ideal if and only if $\mathcal{I}$ has a finite-cell
$\mathrm{Fin}^{\omega}$-scheme.
:::

:::{prf:proof}
Suppose that $(F_{i,j})$ is a finite-cell $\mathrm{Fin}^{\omega}$-scheme for $\mathcal{I}$.
Put $H_i=\bigcup_jF_{i,j}$ and $Y_k=\bigcup_{i\geq k}H_i$. Each $Y_k$ is positive, since it
contains $H_k$, the cell union of $\{k\}\times\mathbb{N}$, which has an infinite row. Let $B\subseteq^*Y_k$
for every $k$. Then $B\setminus Y_0$ is finite, and $B\cap H_i\subseteq B\setminus Y_{i+1}$
is finite for every $i$. So the set $a$ of pairs $(i,j)$ with $F_{i,j}\cap B\neq\emptyset$
has finite rows, its cell union belongs to $\mathcal{I}$ and contains $B\cap Y_0$, and
$B$, the union of $B\cap Y_0$ and the finite set $B\setminus Y_0$, belongs to
$\mathcal{I}$. Thus the decreasing sequence $(Y_k)$ of positive sets has no positive
pseudointersection, and $\mathcal{I}$ is not a P$^+$-ideal.

Conversely, we use the following claim: if $T$ is a countably infinite set, every proper
analytic ideal $\mathcal{J}$ on $T$ is meagre in $\mathcal{P}(T)$. Indeed, $\mathcal{J}$ has
the Baire property ({prf:ref}`def-baire-property`). A bijection from $\mathbb{N}$ onto
$T$ induces a homeomorphism of $2^{\mathbb{N}}$ onto $\mathcal{P}(T)$, which carries a family
of subsets of $\mathbb{N}$ satisfying the hypotheses of
{prf:ref}`thm-hereditary-nonmeagre`(2) onto $\mathcal{J}$; that family has the Baire
property, so it is meagre, and so is $\mathcal{J}$ ({prf:ref}`prop-meagre`).

Now let $(X_n)$ be a decreasing sequence of positive sets with no positive
pseudointersection. Its intersection $X_\infty$ is a pseudointersection, so it belongs to
$\mathcal{I}$. The sets $X_n\setminus X_\infty$ form a decreasing sequence of positive sets,
since $X_n$ is the union of $X_n\setminus X_\infty$ and $X_\infty\in\mathcal{I}$, and every
pseudointersection of this sequence is one of $(X_n)$, hence belongs to $\mathcal{I}$.
Replacing $X_n$ by $X_n\setminus X_\infty$, we may therefore assume that the intersection is
empty. The sets $D_n=X_n\setminus X_{n+1}$ then partition $X_0$, some of them possibly
empty. Then

$$
B\subseteq X_0\text{ and }B\cap D_n\text{ is finite for every }n\implies B\in\mathcal{I}.
$$ (eq-pplus-row-finite-small)

Indeed, for such a set $B$ and every $n$, $B\setminus X_n\subseteq B\cap(D_0\cup\dots\cup D_{n-1})$
is finite, so $B$ is a pseudointersection of $(X_n)$.

We find pairwise disjoint positive sets $H_i\subseteq X_0$, $i\in\mathbb{N}$, such that each
$D_n$ meets at most one of them. If infinitely many $D_n$ are positive, let the $H_i$ be these
sets. Otherwise there is $N$ with $D_n\in\mathcal{I}$ for every $n\geq N$; consider the
ideal on $T=\{N,N+1,\dots\}$

$$
\mathcal{J}=\Bigl\{S\subseteq T:\bigcup_{n\in S}D_n\in\mathcal{I}\Bigr\}.
$$

It is analytic, as the preimage of $\mathcal{I}$ under the continuous map
$S\mapsto\bigcup_{n\in S}D_n$ ({prf:ref}`prop-analytic-closure`); it contains the
finite sets, and it is proper because $\bigcup_{n\geq N}D_n=X_N\notin\mathcal{I}$. Every
$\mathcal{J}$-positive set $S$ is the union of two disjoint $\mathcal{J}$-positive sets.
Otherwise $\mathcal{J}\upharpoonright S$, which is analytic by
{prf:ref}`prop-analytic-closure`, would be a proper ideal on the infinite set $S$
such that exactly one of $B$ and $S\setminus B$ belongs to it for every $B\subseteq S$. Then
the homeomorphism $B\mapsto S\setminus B$ of $\mathcal{P}(S)$ would map
$\mathcal{J}\upharpoonright S$ onto its complement. By the claim
$\mathcal{J}\upharpoonright S$ is meagre, so its complement would be meagre as well, and
$\mathcal{P}(S)$ would be meagre in itself, contrary to the Baire category theorem
({prf:ref}`thm-baire-category`). Splitting $T$, then the second piece, and so on, gives
pairwise disjoint $\mathcal{J}$-positive sets $T_i$, and the sets
$H_i=\bigcup_{n\in T_i}D_n$ have the required properties.

For each $i$ the ideal $\mathcal{I}\upharpoonright H_i$ on the infinite set $H_i$ is analytic
and proper, hence meagre in $\mathcal{P}(H_i)$ by the claim. By
{prf:ref}`lem-meagre-hereditary-cells` there is a partition $(F_{i,j})_{j\in\mathbb{N}}$ of
$H_i$ into nonempty finite sets such that no union of infinitely many of them belongs to
$\mathcal{I}$. The sets $F_{i,j}$, $i,j\in\mathbb{N}$, are pairwise disjoint. If
$a\subseteq\mathbb{N}\times\mathbb{N}$ has an infinite row $a_i$, the cell union of $a$
contains the positive set $\bigcup_{j\in a_i}F_{i,j}$. If every row of $a$ is finite, the cell
union $U$ of $a$ meets each $H_i$ in a finite set; since each $D_n$ meets at most one $H_i$,
$U\cap D_n$ is finite for every $n$, and $U\in\mathcal{I}$ by {eq}`eq-pplus-row-finite-small`.
So $(F_{i,j})$ is a finite-cell $\mathrm{Fin}^{\omega}$-scheme for $\mathcal{I}$.
:::

% history

The first theorems on ideals that are Borel or analytic sets concern Baire category. A proper ideal
with the Baire property is meagre: Just and Krawczyk, who prove this, ascribe it to Sierpiński
(Proposition 4.1, p. 427 of {cite}`JustKrawczyk1984`). Mathias showed in 1975 that no analytic set
is a rare filter (p. 1095 of {cite}`Mathias1975`); the argument, with a theorem of Silver that the
paper quotes, also shows that analytic filters are feeble (pp. 1095–1096 of {cite}`Mathias1975`). For
ideals this says that every analytic ideal has partitions into finite cells like those of
{prf:ref}`lem-meagre-hereditary-cells`, a theorem that Talagrand credits to Mathias and Baumgartner
(p. 29 of {cite}`Talagrand1980`), and Farah to Mathias (p. 12 of {cite}`Farah2000`). Jalali-Naini,
in an Oxford thesis of 1976, and Talagrand, in 1980 (Théorème 21, pp. 28–29 of
{cite}`Talagrand1980`), independently characterised all ideals with this property: they are the
meagre ones, and also those with the Baire property (p. 12, and Corollary 3.10.2, p. 92 of
{cite}`Farah2000`). Farah proved the form for families closed under subsets by similar arguments
(Theorem 3.10.1(a), p. 91 of {cite}`Farah2000`).

Submeasures entered with Mazur's paper of 1991 on gaps in quotients of $\mathcal{P}(\mathbb{N})$,
where {prf:ref}`thm-mazur-fsigma` is implicit (Lemma 1.2, p. 104 of {cite}`Mazur1991`; p. 340 of
{cite}`Solecki1996`); the proof above uses condition (iii) of the lemma. P-ideals appear in the
paper of Just and Krawczyk of 1984, as the ideals with property $\Delta$ (Definition 0.2, p. 413 of
{cite}`JustKrawczyk1984`), and Todorcevic studied analytic P-ideals and orthogonal families in 1996
(pp. 55–56 and 62 of {cite}`Todorcevic1996`). Kechris and Louveau were the first, according to
Solecki (p. 340 of {cite}`Solecki1996`), to study the ideals that carry a Polish group topology
{cite:p}`KechrisLouveau1997`. Solecki proved that they are the analytic P-ideals, and that both
classes come from submeasures ({prf:ref}`thm-solecki-analytic-p-ideals`). Solecki's paper of 1996
announces this, with a sketch of the proof, together with the dichotomy and the bound on the Borel
class (Theorems 3.1 and 3.3, and Corollary 3.4, pp. 342–343 of {cite}`Solecki1996`), and it also has
the statement of {prf:ref}`cor-fsigma-p-ideals` (p. 343 of {cite}`Solecki1996`); the proofs followed
in 1999 (Theorems 2.1, 3.1, and 3.4, pp. 53–63 of {cite}`SoleckiAnalyticIdeals1999`). The
submeasures, the ideal $\mathrm{Fin}^{\omega}$, and the relation $\leq_f$ are defined as in the
paper of 1996 (pp. 339–340 of {cite}`Solecki1996`), where the ideals in the first condition are
called Polishable.

Just and Krawczyk studied the quotients of $\mathcal{P}(\mathbb{N})$ by the density-zero ideal and
by other ideals from number theory (pp. 411–412 of {cite}`JustKrawczyk1984`). Kechris asked
whether the density-zero ideal is $\boldsymbol{\Pi}^0_3$-complete, and Ki and Linton proved this
in 1994 (Theorem 3, p. 169 of {cite}`KiLinton1994`). Buck spoke in 1946 of the ideal of the sets
of density zero (p. 574 of {cite}`Buck1946`). That it is a P-ideal follows from a theorem of the
same paper: for sets $A_1\subseteq A_2\subseteq\cdots$ of positive integers there is a set that
contains each $A_n$ up to a finite set, and whose upper density is the limit of the upper
densities of the $A_n$ (Theorem 9 and its Corollary, p. 573 of {cite}`Buck1946`). Freedman and
Sember proved in 1981 that the sets of density zero form a P-ideal also for the density given by
any nonnegative regular matrix; they speak of an additivity property (Proposition 3.2, pp. 298–299
of {cite}`FreedmanSember1981`). Farah obtains the density-zero ideal from the lower semicontinuous
submeasure of the proof above (Lemma 1.2.2, p. 7, and pp. 8–9 of {cite}`Farah2000`). In 1985
Lutzer, van Mill, and Pol used filters to construct function spaces of arbitrarily high Borel
class (Theorems 2.1 and 3.1, pp. 122–125 of {cite}`LutzerVanMillPol1985`). Van Engelen reports
that Calbrix then constructed filters of high Borel complexity, and that Zafrany studied the Borel
classes of natural ideals (p. 177 of {cite}`VanEngelen1994`). That
$\mathrm{Fin}\otimes\mathrm{Fin}$ is not $\boldsymbol{\Pi}^0_4$ also follows from the rank that
Debs and Saint Raymond attached in 2009 to every analytic filter (Theorems 6.5 and 9.1, pp.
203–204 and 208 of {cite}`DebsSaintRaymond2009`). The P$^+$-ideals appear in Grigorieff's paper of
1971, as the ideals that are p-points: the paper defines them by partitions and proves that this
is the condition on decreasing sequences (Definition 1.8 and Proposition 1.9, p. 365 of
{cite}`Grigorieff1971`). That $\boldsymbol{\Sigma}^0_2$ ideals are P$^+$-ideals is proved, as
folklore, in the thesis of Meza-Alcántara (Lemma 3.2.4, p. 74 of {cite}`MezaAlcantara2009`), and
by Hrušák, Meza-Alcántara, Thümmel, and Uzcátegui, who think that Just and Krawczyk were probably
the first to prove it (Lemma 3.3, p. 2028 of {cite}`HrusakMezaThummelUzcategui2017`). What Just
and Krawczyk prove is that the quotients of $\mathcal{P}(\mathbb{N})$ by these ideals are
$\aleph_1$-saturated Boolean algebras (Section 1, p. 415 of {cite}`JustKrawczyk1984`); their Lemma
1.2, applied to $\mathcal{I}\oplus\mathcal{I}$, gives the positive pseudointersection (Section
1.2, p. 6 of {cite}`LupiniCriticalIdeals2026`).

Farah introduced the degree of pathology of a submeasure in a memoir of 2000 (p. 21 of
{cite}`Farah2000`; p. 942 of {cite}`MartinezMezaUzcategui2024`); the submeasures of degree 1, the
suprema of the measures that they dominate, are the nonpathological ones. The memoir also calls an
analytic P-ideal nonpathological when it is $\mathrm{Exh}(\varphi)$, and a
$\boldsymbol{\Sigma}^0_2$ ideal when it is $\mathrm{Fin}(\varphi)$, for a nonpathological lower
semicontinuous submeasure $\varphi$ (pp. 25 and 53 of {cite}`Farah2000`). Later papers study the
first notion (Section 4, pp. 10–11 of {cite}`BorodulinNadziejaFarkas2020`), the second (Definition
3.1, p. 945 of {cite}`MartinezMezaUzcategui2024`), and both (Definition 8.3, p. 17 of
{cite}`FilipowTryba2024`). Filipów and Tryba define nonpathological submeasures with finitely
additive measures, which gives the same notion for lower semicontinuous submeasures (Definition
3.1, p. 4, and Proposition 4.1(7)(a), pp. 7–8 of {cite}`FilipowTryba2024`). The summable ideals
were introduced by Mathias, according to Farah (p. 8 of {cite}`Farah2000`), and studied by Mazur
(p. 105 of {cite}`Mazur1991`). Borodulin-Nadzieja and Farkas introduced the Farah ideals, a class
that contains the summable ideals, after an example of Farah of a $\boldsymbol{\Sigma}^0_2$
P-ideal that is not summable (Example 2.2, p. 5 of {cite}`BorodulinNadziejaFarkas2020`). In a
preprint of 2024, which has not been refereed, Filipów and Tryba proved that a nonpathological
$\boldsymbol{\Sigma}^0_2$ ideal is the intersection of the summable ideals that contain it
(Theorem 11.2 and Corollary 11.3, pp. 22–23 of {cite}`FilipowTryba2024`):
{prf:ref}`lem-nonpathological-summable-extension` is this theorem, with its proof, which is also
in Lupini's preprint (Lemma 7.9, p. 56 of {cite}`LupiniCriticalIdeals2026`). The text follows that
preprint for isomorphisms of ideals (Section 1.2, p. 5 of {cite}`LupiniCriticalIdeals2026`), which
Kechris already defined in this way in 1998 (p. 197 of {cite}`Kechris1998`), and the paper of
Kwela and Swaczyna for direct sums (Section 1.1, p. 2 of {cite}`KwelaSwaczyna2025`).

Van Engelen described in 1994 the homogeneous Borel spaces of first category that are homeomorphic
to an ideal {cite:p}`VanEngelen1994`. The list contains $\mathbb{Q}\times\mathcal{N}$, which
{prf:ref}`cor-ideal-not-rationals-baire` excludes; Lupini locates the gap in the argument (Remark
5.24, pp. 37–38 of {cite}`LupiniCriticalIdeals2026`). That corollary,
{prf:ref}`thm-ideal-fsigma-gdelta`, and {prf:ref}`prop-fsigma-cover-detection` are due to Lupini
(Theorem 5.22 and Corollary 5.23, pp. 36–37, and Remark 8.10, p. 70 of
{cite}`LupiniCriticalIdeals2026`). They come from a preprint of 2026, posted on Zenodo, which has
not been refereed. Balcerzak, Głąb, and Leonetti proved that $\mathrm{Fin}^{\omega}$ is below an
ideal with the hereditary Baire property, in the Rudin–Blass ordering, if the set of limit points
of some sequence along the ideal is not closed (Lemma 2.8, p. 8 of
{cite}`BalcerzakGlabLeonetti2026`); by a theorem of He, Zhang, and Zhang that they quote, this
happens exactly when the ideal is not a P$^+$-ideal (Theorem 1.3(ii), p. 3 of
{cite}`BalcerzakGlabLeonetti2026`). Filipów, Kwela, and Leonetti proved that an ideal with the
hereditary Baire property, and so every analytic ideal, fails to be a P$^+$-ideal if and only if
$\mathrm{Fin}^{\omega}$ is below it in the Rudin–Blass ordering (Theorem 7.1, pp. 29–32 of
{cite}`FilipowKwelaLeonetti2026`). {prf:ref}`lem-finite-cells-p-plus` is the form of this theorem
in Lupini's preprint, with finite cells and another proof (Lemma 5.11, pp. 31–32 of
{cite}`LupiniCriticalIdeals2026`). The text follows that preprint for the terminology (Sections
1.2 and 5.3, pp. 5–6 and 31 of {cite}`LupiniCriticalIdeals2026`) and for
{prf:ref}`prop-fin-fin-complete` and {prf:ref}`prop-proper-ideal-not-gdelta` and
{prf:ref}`lem-fsigma-p-plus` and {prf:ref}`lem-meagre-hereditary-cells`, which are recalled there
from earlier work or proved in passing, and for orthogonal ideals and Fréchet ideals (Section 8.4,
p. 67 of {cite}`LupiniCriticalIdeals2026`).