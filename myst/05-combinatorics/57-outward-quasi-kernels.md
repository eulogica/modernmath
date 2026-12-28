(sec-outward-quasi-kernels)=
# Outward quasi-kernels

An independent set of vertices in a digraph need not send an arc to every
vertex outside it. A directed triangle already prevents this. Allowing a
second step suffices in every finite digraph. How much can one achieve in
the first step, and how many starting vertices can one dispense with?
{prf:ref}`thm-outward-iterated` gives bounds for both questions.

:::{prf:definition} Outward quasi-kernel
:label: def-outward-quasi-kernel

In a loopless digraph $D$ on $V$ put
$$
 N[S]=S\cup\{y:\exists x\in S,\ x\to y\}.
$$
An *outward quasi-kernel* is a set $Q$ containing no two vertices
joined by an arc and satisfying $N[N[Q]]=V$. The digraph is *source-free*
if each vertex has an incoming arc. Opposite arcs are allowed.
:::

:::{prf:proposition} Existence
:label: prop-outward-existence

Every finite loopless digraph has an outward quasi-kernel.
:::

:::{prf:proof}
The empty set works for the empty digraph. Otherwise fix a vertex $v$ and
apply induction to the subgraph induced outside $N[\{v\}]$, obtaining $R$.
If some member of $R$ points to $v$, then $R$ reaches $v$ and all its
successors within two steps. Otherwise $R\cup\{v\}$ is independent and
covers the missing vertices in one step.
:::

The following covering estimate is used without proof. It bounds how many
times one needs to choose a quasi-kernel to reach everyone in a single step.
For $n\ge1$ put $\ell(n)=1+\min\{j:n\le t_j\}$, where $t_0=1$ and
$t_{j+1}=2^{t_j}$.

:::{prf:lemma} Cover by closed out-neighbourhoods
:label: lem-outward-cover

There is an absolute constant $C>0$ such that for each integer $m\ge1$,
every loopless digraph on at most $m$ vertices has outward quasi-kernels
$R_1,\ldots,R_k$ with
$$
 V=\bigcup_{i=1}^k N[R_i],\qquad k\le C(m/\ell(m))^{1/3}.
$$
:::

:::{prf:theorem} Size and coverage
:label: thm-outward-iterated

There are constants $a,b>0$ such that every loopless digraph on $n$
vertices, for $n$ sufficiently large, has an outward quasi-kernel $R$ with
$|N[R]|\ge a n^{2/3}\ell(n)^{1/3}$. If the digraph is source-free, it also
has a possibly different outward quasi-kernel $Q$ with
$n-|Q|\ge b n^{3/4}\ell(n)^{1/4}$.
:::

:::{prf:proof}
With $m=n$ some member of the cover reaches at least $n/k$ vertices,
giving the first assertion.

In the source-free case choose a smallest $Q$ and write $j=n-|Q|$.
Then $j>0$, since the whole vertex set contains an arc. Put
$A=N[Q]\setminus Q$ and $F=V\setminus N[Q]$. Choose one predecessor
in $Q$ for each vertex in $A$, collecting them into $P$. Thus $|P|\le j$,
and $P$ reaches every vertex outside $Q$ in at most two steps, since
a two-step path from $Q$ into $F$ passes through $A$.
Each $q\in Q\setminus P$ has a predecessor in $F$. Indeed, it has one
outside $Q$, and a predecessor in $A$ would allow us to delete $q$.

Apply {prf:ref}`lem-outward-cover` on $F$ with $m=j$.
For each resulting $R_i$ put $B_i=(Q\setminus P)\cap N[N[R_i]]$,
now taking neighbourhoods in the whole graph. The $B_i$ cover $Q\setminus P$
by the predecessor property. Replace $Q$ by
$$
 R_i\cup(P\setminus N[R_i])\cup((Q\setminus P)\setminus B_i).
$$
This is independent since no arc goes from $Q$ to $F$ and every vertex of
$Q$ hit by $R_i$ was removed. It reaches $F$ and $B_i$ within two steps,
$P$ within one, and hence $A$ within two. Minimality gives $|B_i|\le|R_i|\le j$.
Thus $n\le (2+k)j$.

Since $\ell(j)\le 2j$, the last bound gives $n\le C'j^{4/3}/\ell(j)^{1/3}$
for an absolute $C'$. In particular $j\ge\sqrt n$ eventually. For $t_r\ge4$
we have $t_r^2\le t_{r+1}$, so $\ell(n)\le\ell(j)+1$ eventually.
Substitution and rearrangement give the second assertion.
:::

% history
Ruijun Wang's Lean project records the two estimates as Theorem~1.1 of
*Iterated-logarithm improvements for small and large quasi-kernels*
(ClosedBounds and KernelExchange of {cite}`WangQuasiKernel2026`).
LogicArtificialis prepared this exposition from the repository. The source
is treated here as unreviewed. [](#sec-borel-kernels-and-colourings)
uses the reverse direction of reachability.

% formalisation-note

Wang's [definitions](https://github.com/RayjunWang/QuasiKernel/blob/c875afe50a1544f59349ad639fd13396083a38d5/Definitions/Def_QuasiKernelBoundsCore.lean#L14-L24),
[estimate on eligible vertices](https://github.com/RayjunWang/QuasiKernel/blob/c875afe50a1544f59349ad639fd13396083a38d5/QuasiKernelBounds/ClosedBounds.lean#L21-L32),
[covering theorem](https://github.com/RayjunWang/QuasiKernel/blob/c875afe50a1544f59349ad639fd13396083a38d5/QuasiKernelBounds/ClosedBounds.lean#L34-L42),
[exchange argument](https://github.com/RayjunWang/QuasiKernel/blob/c875afe50a1544f59349ad639fd13396083a38d5/QuasiKernelBounds/KernelExchange.lean#L31), and
[two final bounds](https://github.com/RayjunWang/QuasiKernel/blob/c875afe50a1544f59349ad639fd13396083a38d5/QuasiKernelBounds/ClosedBounds.lean#L45)
use a separate digraph structure. For the background see the
[Mathlib digraph](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Digraph/Basic.lean#L48) and
[induced digraph in Tau Ceti](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Combinatorics/Digraph/Basic.lean#L35-L40).
