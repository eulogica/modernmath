(sec-small-cancellation)=
# Small cancellation

A presentation satisfies a small cancellation condition when two relators, or two
cyclic permutations of relators, can overlap only in short subwords, the
*pieces*. Greendlinger's lemma then shows that every nontrivial word that is
trivial in the group contains most of a relator, and the presentation complex of a
$C(6)$ presentation, even an infinite one, is aspherical. The notation is that of
Lyndon and Schupp {cite}`LyndonSchupp2001` and, for the graphical conditions, Gruber
{cite}`Gruber2015`.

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
- $C(p)$: no element of $R$ is a product of fewer than $p$ pieces

(Chapter V, §2 of {cite}`LyndonSchupp2001`).
:::

:::{prf:proposition}
:label: prop-metric-small-cancellation

If a symmetrised set $R$ satisfies $C'(\lambda)$ with $\lambda\leq1/(p-1)$, then it
satisfies $C(p)$ (Chapter V, §2 of {cite}`LyndonSchupp2001`).
:::

:::{prf:theorem} Greendlinger's lemma
:label: thm-greendlinger

Let $R$ be a symmetrised subset of a free group $F$ satisfying $C'(\lambda)$ for some
$\lambda\leq1/6$, and let $N$ be the normal closure of $R$ in $F$. Then every
nontrivial element $w$ of $N$ contains a subword $s$ of some $r\in R$ with
$|s|>(1-3\lambda)|r|$ (Chapter V, Theorem 4.4 of {cite}`LyndonSchupp2001`).
:::

:::{prf:definition} Graphical small cancellation conditions
:label: def-graphical-small-cancellation

Let $S$ be a finite set. A *labelling* of a graph $\Gamma$ by $S$ is a choice of
orientation of each edge together with a label in $S$ for each oriented edge; it is
*reduced* if at every vertex any two oriented edges starting there have distinct
labels and any two oriented edges ending there have distinct labels. Reading the
labels along a path gives a word in $S^{\pm1}$, and the *group defined by*
$\Gamma$ is $F(S)$ modulo the normal closure of the words read on closed paths of
$\Gamma$ (§1.1 and Definition 1.1 of {cite}`Gruber2015`). A *piece* on $\Gamma$ is a
labelled path $p$ for which there are two distinct maps of labelled graphs
$p\to\Gamma$. For a natural number $n$ and a real number $\lambda>0$, $\Gamma$ satisfies

- $C(n)$: the labelling is reduced and no closed path that is not homotopic to a
  constant path is the concatenation of fewer than $n$ pieces;
- $C'(\lambda)$: the labelling is reduced and, for every simple closed path
  $\gamma$, every piece $p$ that is a subpath of $\gamma$ satisfies $|p|<\lambda|\gamma|$

(Definition 1.2 of {cite}`Gruber2015`).
:::

:::{prf:definition} Presentation complexes
:label: def-presentation-complex

The *presentation complex* of a presentation $\langle S\mid R\rangle$ is the
CW-complex with a single vertex $v$, one oriented loop at $v$ for each element of $S$,
labelled by it, and one $2$-cell for each relator $r\in R$, glued along the path read
by $r$ in the $1$-skeleton. A CW-complex is *aspherical* if its universal cover is
contractible (§2.4 of {cite}`Gruber2015`).
:::

:::{prf:theorem} Gruber
:label: thm-gruber-aspherical

Let $\Gamma$ be a graph labelled by a finite set $S$ satisfying the graphical $C(6)$
condition, and let $R$ be the set of cyclic reductions of the words read on free
generating sets of the fundamental groups of the connected components of $\Gamma$.
Then the presentation complex of $\langle S\mid R\rangle$ is aspherical
(Theorem 2.18 of {cite}`Gruber2015`).
:::

:::{prf:remark}
:label: rem-classical-asphericity

Gruber observes that {prf:ref}`thm-gruber-aspherical` generalises the classical
result for $C(6)$ presentations in which no relator is a proper power, for which he
refers to Ol'shanskii and to Chiswell, Collins and Huebschmann
(§2.4 of {cite}`Gruber2015`); Ol'shanskii proves that a presentation satisfying $C(6)$ is
aspherical in the diagrammatic sense of his book
(Theorem 13.3 of {cite}`Olshanskii1991`).
:::
