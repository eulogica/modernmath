(sec-small-cancellation)=
# Small cancellation

A presentation satisfies a small cancellation condition when two relators, or two
cyclic permutations of relators, can overlap only in short subwords, the
*pieces*. Greendlinger's lemma then shows that every nontrivial word that is
trivial in the group contains most of a relator, and the presentation complex of a
$C(6)$ presentation, even an infinite one, is aspherical.

:::{prf:definition} Presentations and the classical small cancellation conditions
:label: def-small-cancellation

Let $F=F(S)$ be the free group with basis $S$, whose elements are the freely reduced
words in $S^{\pm1}$; $|w|$ is the length of the word $w$, and $w$ is
*cyclically reduced* if every cyclic permutation of $w$ is freely reduced. For a
subset $R$ of $F$, the group with *presentation* $\langle S\mid R\rangle$ is
$F/N$, where $N$ is the normal closure of $R$ in $F$. A subset $R$ of $F$ is
*symmetrised* if its elements are cyclically reduced and, for each $r\in R$, all
cyclically reduced conjugates of $r$ and of $r^{-1}$ belong to $R$. A nonempty word $b$
is a *piece* (relative to $R$) if there are distinct elements $r_1,r_2\in R$ with
$r_1=bc_1$ and $r_2=bc_2$, without cancellation in these products. For a real number
$\lambda>0$ and a natural number $p$, $R$ satisfies

- $C'(\lambda)$: if $r\in R$ and $r=bc$ without cancellation, where $b$ is a piece,
  then $|b|<\lambda|r|$;
- $C(p)$: no element of $R$ is a product of fewer than $p$ pieces.
:::

:::{prf:proposition}
:label: prop-metric-small-cancellation

If a symmetrised set $R$ satisfies $C'(\lambda)$ with $\lambda\leq1/(p-1)$, then it
satisfies $C(p)$.
:::

:::{prf:theorem} Greendlinger's lemma
:label: thm-greendlinger

Let $R$ be a symmetrised subset of a free group $F$ satisfying $C'(\lambda)$ for some
$\lambda\leq1/6$, and let $N$ be the normal closure of $R$ in $F$. Then every
nontrivial element $w$ of $N$ contains a subword $s$ of some $r\in R$ with
$|s|>(1-3\lambda)|r|$.
:::

:::{prf:definition} Graphical small cancellation conditions
:label: def-graphical-small-cancellation

Let $S$ be a finite set. A *labelling* of a graph $\Gamma$ by $S$ is a choice of
orientation of each edge together with a label in $S$ for each oriented edge; it is
*reduced* if at every vertex any two oriented edges starting there have distinct
labels and any two oriented edges ending there have distinct labels. Reading the
labels along a path gives a word in $S^{\pm1}$, and the *group defined by*
$\Gamma$ is $F(S)$ modulo the normal closure of the words read on closed paths of
$\Gamma$. A *piece* on $\Gamma$ is a
labelled path $p$ for which there are two distinct maps of labelled graphs
$p\to\Gamma$. For a natural number $n$ and a real number $\lambda>0$, $\Gamma$ satisfies

- $C(n)$: the labelling is reduced and no closed path that is not homotopic to a
  constant path is the concatenation of fewer than $n$ pieces;
- $C'(\lambda)$: the labelling is reduced and, for every simple closed path
  $\gamma$, every piece $p$ that is a subpath of $\gamma$ satisfies $|p|<\lambda|\gamma|$.
:::

:::{prf:definition} Presentation complexes
:label: def-presentation-complex

The *presentation complex* of a presentation $\langle S\mid R\rangle$ is the
CW-complex with a single vertex $v$, one oriented loop at $v$ for each element of $S$,
labelled by it, and one $2$-cell for each relator $r\in R$, glued along the path read
by $r$ in the $1$-skeleton. A CW-complex is *aspherical* if its universal cover is
contractible.
:::

:::{prf:theorem} Asphericity for graphical small cancellation
:label: thm-gruber-aspherical

Let $\Gamma$ be a graph labelled by a finite set $S$ satisfying the graphical $C(6)$
condition, and let $R$ be the set of cyclic reductions of the words read on free
generating sets of the fundamental groups of the connected components of $\Gamma$.
Then the presentation complex of $\langle S\mid R\rangle$ is aspherical.
:::

:::{prf:remark}
:label: rem-classical-asphericity

{prf:ref}`thm-gruber-aspherical` generalises the classical
result for $C(6)$ presentations in which no relator is a proper power. The word
aspherical is also used in another sense, defined through diagrams, and every presentation satisfying $C(6)$ is
aspherical in that sense.
:::

% history

Small cancellation goes back to Dehn, who posed the word problem, the conjugacy problem, and the
isomorphism problem for finitely presented groups {cite:p}`Dehn1911`, and who solved the first
two for the fundamental groups of closed surfaces with a simple algorithm {cite:p}`Dehn1912`.
The algorithm for the word problem rests on the fact that a nontrivial word that is trivial in
the group contains more than half of the defining relator or of its inverse, up to cyclic
permutation. Dehn deduced this from the hyperbolic metric. According to Lyndon and Schupp,
Reidemeister pointed out in 1932 that it follows from combinatorial properties of the
tessellation of the plane (Chapter V, §4 of {cite}`LyndonSchupp2001`).

The algebraic theory begins with Tartakovskiĭ, who solved the word problem in 1949 for quotients
of free products of cyclic groups under the condition $C(7)$ {cite:p}`Tartakovskii1949`.
Greendlinger proved the lemma of {prf:ref}`thm-greendlinger` in 1960 {cite:p}`Greendlinger1960`.
Lyndon gave the theory its geometric form in 1966, with diagrams in the plane and a formula for
their curvature {cite:p}`Lyndon1966`; van Kampen had already used such diagrams in 1933. These
credits are those of the notes in the book of Lyndon and Schupp (Chapter V, §4 of
{cite}`LyndonSchupp2001`).

Gromov extended the theory to labelled graphs in 2003, in order to construct finitely generated
groups that contain prescribed graphs in a metric sense {cite:p}`Gromov2003`. Ollivier wrote out
a proof of Gromov's theorem for the analogue of the condition $C'(1/6)$ in 2006
{cite:p}`Ollivier2006`. Gruber treated the conditions $C(6)$ and $C(7)$ on graphs in 2015;
according to Gruber, {prf:ref}`thm-gruber-aspherical` had been stated before, but no proof had
been published (Theorem 2.18 of {cite}`Gruber2015`). For the classical result on $C(6)$
presentations without proper powers, in {prf:ref}`rem-classical-asphericity`, Gruber refers to
Ol'shanskiĭ, who works with diagrams (Theorem 13.3 of {cite}`Olshanskii1991`), and to Chiswell,
Collins, and Huebschmann {cite:p}`ChiswellCollinsHuebschmann1981`.

The text follows the fifth chapter of the book of Lyndon and Schupp {cite:p}`LyndonSchupp2001`
for the classical conditions and the paper of Gruber {cite:p}`Gruber2015` for the graphical
ones.
