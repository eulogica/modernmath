(sec-normal-spaces)=
# Normal spaces

A space is normal if any two disjoint closed sets are separated by neighbourhoods
({prf:ref}`def-normal-space`). This property does not pass to subspaces in general,
and the spaces all of whose subspaces are normal are the completely normal spaces
({prf:ref}`thm-completely-normal`). Regular Lindelöf spaces are normal
({prf:ref}`thm-regular-lindelof-normal`), and the perfectly normal spaces, those normal
spaces in which every closed set is a $G_\delta$ set, are completely normal
({prf:ref}`prop-perfectly-normal`). By Jones' lemma, a closed discrete subspace of a
normal space is small compared with the dense sets ({prf:ref}`thm-jones-lemma`).

Normal spaces need not be $T_1$ spaces here; elsewhere they are often required to be. Separation
by neighbourhoods is defined in {prf:ref}`def-separated-by-neighbourhoods`, and $G_\delta$ sets
in {prf:ref}`def-gdelta`.

:::{prf:definition} Normal and $T_4$ spaces
:label: def-normal-space

A topological space $X$ is *normal* if every two disjoint closed subsets of $X$ are
separated by neighbourhoods. A *$T_4$ space* is a normal $T_1$ space.
:::

:::{prf:proposition} Neighbourhoods of closed sets in normal spaces
:label: prop-normal-criteria

Let $X$ be a topological space.

1. The space $X$ is normal if and only if, for all closed sets $A,B\subseteq X$, every
   neighbourhood of $A\cap B$ contains $U\cap V$ for some neighbourhood $U$ of $A$ and some
   neighbourhood $V$ of $B$.
1. Let $X$ be normal, $F\subseteq X$ closed, and $U$ an open set that contains $F$. Then
   there is an open set $V$ with $F\subseteq V\subseteq\overline{V}\subseteq U$. So the closed neighbourhoods of $F$ form a
   fundamental system of neighbourhoods of $F$.

:::

:::{prf:proof}
(1) Let $X$ be normal, $A$ and $B$ closed, and $W$ an open set that contains $A\cap B$. The
closed sets $A\setminus W$ and $B\setminus W$ are disjoint, so they are contained in
disjoint open sets $U'$ and $V'$. Then $U=U'\cup W$ and $V=V'\cup W$ are neighbourhoods of
$A$ and $B$ with $U\cap V=(U'\cap V')\cup W=W$. Conversely, if the condition holds and $A$
and $B$ are disjoint closed sets, then $\emptyset$ is a neighbourhood of
$A\cap B=\emptyset$, so $A$ and $B$ have disjoint neighbourhoods.

(2) The closed sets $F$ and $X\setminus U$ are contained in disjoint open sets $V$ and $W$.
Then $\overline{V}\subseteq X\setminus W\subseteq U$, since $X\setminus W$ is closed.
:::

The condition in (2) characterises normal spaces: if $A$ and $B$ are disjoint closed sets
and $V$ is an open set with $A\subseteq V\subseteq\overline{V}\subseteq X\setminus B$, then
$V$ and $X\setminus\overline{V}$ are disjoint open sets that contain $A$ and $B$.

:::{prf:proposition} Closed subspaces of normal spaces
:label: prop-normal-permanence

1. If there is a closed embedding of a topological space $X$ into a normal space, or
   into a $T_4$ space, then $X$ is a normal space, or a $T_4$ space. In particular, closed
   subspaces of normal spaces are normal.
1. Every $T_4$ space is a $T_3$ space.

:::

:::{prf:proof}
(1) Let $f\colon X\to Y$ be a closed embedding, $Y$ normal, and $A,B\subseteq X$ closed and
disjoint. The sets $f(A)$ and $f(B)$ are closed ({prf:ref}`prop-open-closed-embeddings`)
and disjoint, so they are separated by neighbourhoods, and so are their inverse images $A$
and $B$ ({prf:ref}`prop-separated-by-neighbourhoods`). If $Y$ is $T_1$, so is $X$ by
{prf:ref}`prop-t0-t1-permanence`. If $X$ is a closed subspace, take the inclusion.

(2) In a $T_1$ space the sets $\{x\}$ are closed, so a normal $T_1$ space is regular; and it
is a $T_0$ space by {prf:ref}`thm-t1-criteria`.
:::

:::{prf:lemma} Separating sequences of open sets
:label: lem-separating-sequences

Subsets $A$ and $B$ of a topological space $X$ are separated by neighbourhoods if and only
if there are sequences $(U_n)_{n\in\mathbb{N}}$ and $(V_n)_{n\in\mathbb{N}}$ of open sets
such that $A\subseteq\bigcup_nU_n$, $B\subseteq\bigcup_nV_n$, and
$\overline{U_n}\cap B=\emptyset$ and $\overline{V_n}\cap A=\emptyset$ for every $n$.
:::

:::{prf:proof}
If $U\supseteq A$ and $V\supseteq B$ are disjoint open sets, the constant sequences $U_n=U$
and $V_n=V$ have these properties by {prf:ref}`prop-separated-by-neighbourhoods`,
applied to the sets $U$ and $V$. Conversely, given the two sequences, put
$$
U_n'=U_n\setminus\bigcup_{m\leq n}\overline{V_m}\qquad\text{and}\qquad
V_n'=V_n\setminus\bigcup_{m\leq n}\overline{U_m}.
$$
These sets are open, and $A\subseteq\bigcup_nU_n'$ and $B\subseteq\bigcup_nV_n'$, because
the sets $\overline{V_m}$ do not meet $A$ and the sets $\overline{U_m}$ do not meet $B$. If
$n\leq m$, then $U_n'\cap V_m'=\emptyset$, since $U_n'\subseteq U_n$ and $V_m'$ does not
meet $U_n$; if $m\leq n$, the same holds, since $V_m'\subseteq V_m$ and $U_n'$ does not meet
$V_m$. So $\bigcup_nU_n'$ and $\bigcup_nV_n'$ are disjoint.
:::

:::{prf:definition} Completely normal and $T_5$ spaces
:label: def-completely-normal

A topological space $X$ is *completely normal* if every two sets $A,B\subseteq X$ with
$\overline{A}\cap B=\emptyset$ and $A\cap\overline{B}=\emptyset$ are separated by
neighbourhoods. A *$T_5$ space* is a completely normal $T_1$ space. Elsewhere the
completely normal spaces are those whose subspaces are all normal, which is equivalent
(cf. {prf:ref}`thm-completely-normal`).
:::

:::{prf:theorem} Completely normal spaces
:label: thm-completely-normal

Let $X$ be a topological space.

1. The following are equivalent:
   - (a) $X$ is completely normal;
   - (b) every open subspace of $X$ is normal;
   - (c) every subspace of $X$ is normal.

1. If there is an inducing map from $X$ to a completely normal space, then $X$ is
   completely normal.
1. The space $X$ is a $T_5$ space if and only if every subspace of $X$ is a $T_4$ space.
   In particular every $T_5$ space is a $T_4$ space.

:::

:::{prf:proof}
(2) Let $f\colon X\to Y$ be inducing with $Y$ completely normal, and let
$\overline{A}\cap B=\emptyset$ and $A\cap\overline{B}=\emptyset$ in $X$. Since
$\overline{A}=f^{-1}(\overline{f(A)})$ by {prf:ref}`prop-embeddings`, the sets
$\overline{f(A)}$ and $f(B)$ are disjoint, and so are $f(A)$ and $\overline{f(B)}$. So
$f(A)$ and $f(B)$ are separated by neighbourhoods, and so are the sets $A$ and $B$, which
are contained in their inverse images
({prf:ref}`prop-separated-by-neighbourhoods`).

(1) (a) implies (c): subspaces of $X$ are completely normal by (2), and a completely normal
space is normal, since disjoint closed sets $A$ and $B$ satisfy
$\overline{A}\cap B=A\cap B=A\cap\overline{B}=\emptyset$. (c) implies (b) trivially. (b)
implies (a): let $\overline{A}\cap B=\emptyset$ and $A\cap\overline{B}=\emptyset$. The set
$E=X\setminus(\overline{A}\cap\overline{B})$ is open and contains $A$ and $B$. The sets
$\overline{A}\cap E$ and $\overline{B}\cap E$ are disjoint and closed in $E$, so they are
contained in disjoint open subsets of the normal space $E$, which are open in $X$.

(3) If every subspace of $X$ is $T_4$, then $X$ is $T_1$ and completely normal by (1).
Conversely, subspaces of $T_1$ spaces are $T_1$ ({prf:ref}`prop-t0-t1-permanence`),
and (1) applies.
:::

:::{prf:theorem} Regular Lindelöf spaces
:label: thm-regular-lindelof-normal

1. Every regular Lindelöf space is normal.
1. Every regular second countable space is completely normal.

:::

:::{prf:proof}
(1) Let $X$ be a regular Lindelöf space and let $A$ and $B$ be disjoint closed sets. By
{prf:ref}`thm-regular-criteria`, every $a\in A$ has an open neighbourhood $U_a$ with
$\overline{U_a}\cap B=\emptyset$. The closed set $A$ is a Lindelöf set
({prf:ref}`prop-lindelof-sets`), so countably many of the sets $U_a$ cover $A$. In
the same way $B$ is covered by countably many open sets whose closures do not meet $A$. So
$A$ and $B$ are separated by neighbourhoods by {prf:ref}`lem-separating-sequences`.

(2) Subspaces of a regular second countable space are regular
({prf:ref}`prop-regular-permanence`) and second countable
({prf:ref}`prop-second-countable`), so they are Lindelöf spaces by
{prf:ref}`thm-second-countable-lindelof` and normal by (1).
{prf:ref}`thm-completely-normal` applies.
:::

:::{prf:definition} Perfectly normal and $T_6$ spaces
:label: def-perfectly-normal

A topological space $X$ is *perfectly normal* if it is normal and every closed subset
of $X$ is a $G_\delta$ set. A *$T_6$ space* is
a perfectly normal $T_0$ space.
:::

:::{prf:proposition} Perfectly normal spaces
:label: prop-perfectly-normal

1. Every perfectly normal space is completely normal and an $R_0$ space. In particular
   every $T_6$ space is a $T_5$ space.
1. If there is an inducing map from a topological space $X$ to a perfectly normal space,
   then $X$ is perfectly normal. In particular, subspaces of perfectly normal spaces are
   perfectly normal, and subspaces of $T_6$ spaces are $T_6$ spaces.

:::

:::{prf:proof}
(1) Let $X$ be perfectly normal and let $C\subseteq X$ be closed, so $C=\bigcap_nG_n$ with
$G_n$ open. By {prf:ref}`prop-normal-criteria` there are open sets $H_n$ with
$C\subseteq H_n\subseteq\overline{H_n}\subseteq G_n$. The sets $U_n=X\setminus\overline{H_n}$
are open, their union is $X\setminus C$, since $\bigcap_n\overline{H_n}=C$, and
$\overline{U_n}\subseteq X\setminus H_n$ does not meet $C$.

Now let $\overline{A}\cap B=\emptyset$ and $A\cap\overline{B}=\emptyset$. Taking
$C=\overline{B}$ gives open sets $U_n$ that cover $A$ and whose closures do not meet $B$,
and taking $C=\overline{A}$ gives open sets $V_n$ that cover $B$ and whose closures do not
meet $A$. So $A$ and $B$ are separated by neighbourhoods by
{prf:ref}`lem-separating-sequences`, and $X$ is completely normal.

Let $x\rightsquigarrow y$ in $X$ and let $C$ be a closed set that contains $y$. Then $C$ is
an intersection of open sets, each of which contains $y$ and hence $x$, so $x\in C$. By
{prf:ref}`prop-specialisation-criteria`, $y\rightsquigarrow x$. So $X$ is $R_0$, and
if $X$ is also $T_0$, it is $T_1$ by {prf:ref}`thm-t1-criteria`.

(2) Let $f\colon X\to Y$ be inducing and $Y$ perfectly normal. By (1) and
{prf:ref}`thm-completely-normal`, $X$ is completely normal, hence normal. A closed set of
$X$ is $f^{-1}(C)$ for a closed set $C\subseteq Y$, and it is a $G_\delta$ set because $C$
is. The assertion on $T_6$ spaces follows from {prf:ref}`prop-t0-t1-permanence`.
:::

:::{prf:theorem} Jones' lemma
:label: thm-jones-lemma

Let $X$ be a normal space, $D\subseteq X$ a dense set, and $S\subseteq X$ a closed set that is
discrete as a subspace.

1. $2^{|S|}\leq2^{|D|}$, and in particular $|S|<2^{|D|}$.
1. If $X$ is separable, then $2^{|S|}\leq2^{\aleph_0}$, and in particular
   $|S|<2^{\aleph_0}$.

Consequently, a separable space that contains a closed discrete subspace of cardinality at
least $2^{\aleph_0}$ is not normal.
:::

:::{prf:proof}
(1) Every subset of $S$ is closed in $S$, hence in $X$. For $T\subseteq S$ the closed set
$T$ is contained in the open set $X\setminus(S\setminus T)$, so by
{prf:ref}`prop-normal-criteria` there is an open set $U_T\supseteq T$ whose closure
does not meet $S\setminus T$. The map $T\mapsto U_T\cap D$ from the subsets of $S$ to the
subsets of $D$ is injective: let $T\neq T'$ be subsets of $S$, and suppose that there is
$x\in T\setminus T'$, the other case being the same. Since $D$ is dense and $U_T$ is open,
$\overline{U_T\cap D}=\overline{U_T}$ contains $x$, while $\overline{U_{T'}\cap D}\subseteq
\overline{U_{T'}}$ does not, as $x\in S\setminus T'$. So $U_T\cap D\neq U_{T'}\cap D$. This
gives $2^{|S|}\leq2^{|D|}$, and $|S|<2^{|S|}$ by {prf:ref}`thm-cantor-cardinality`.

(2) Take $D$ countable in (1); then $2^{|D|}\leq2^{\aleph_0}$. The last assertion follows.
:::

% history

Normality first appears as a theorem on compact spaces: in 1921 Vietoris showed that disjoint
closed sets of a compact space have disjoint neighbourhoods {cite:p}`Vietoris1921`. Tietze made
this property an axiom in 1923, and with it the stronger one that defines the completely normal
spaces ({cite}`Tietze1923`; Section 5 of {cite}`Reitberger1997`). Normal spaces were also
defined by Alexandroff and Urysohn in 1924 {cite:p}`AlexandroffUrysohn1924`.

The main properties of these spaces are in Urysohn's paper of 1925 on the cardinality of
connected sets. For Hausdorff spaces it contains the equivalence of (a) and (c) in
{prf:ref}`thm-completely-normal` (Section 18, p. 284 of {cite}`Urysohn1925`), the complete
normality of the normal second countable spaces (Section 19, p. 285 of {cite}`Urysohn1925`), and
that of the normal spaces in which every closed set is a $G_\delta$ set (Section 20, p. 286 of
{cite}`Urysohn1925`). Tychonoff completed the second result shortly afterwards by showing that
every regular second countable space is normal (Section 2 of {cite}`Tychonoff1926`). Kelley
states the theorem for all regular Lindelöf spaces and attributes it to Tychonoff (Chapter 4,
Lemma 1 of {cite}`Kelley1975`). The perfectly normal spaces were studied by Alexandroff and
Urysohn among the compact spaces {cite:p}`AlexandroffUrysohn1929`, and defined in general by
Čech in 1932, for the purposes of dimension theory {cite:p}`Cech1932`; for these credits see
Engelking's notes (p. 47 of {cite}`Engelking1989`).

Jones proved in 1937 that in a separable normal space every set of the cardinality of the
continuum has a limit point, and that every uncountable set has one if
$2^{\aleph_0}<2^{\aleph_1}$ (Theorem 1 of {cite}`Jones1937`). It follows that separable normal
Moore spaces are metrisable under this hypothesis, and in the same paper Jones conjectured that
all normal Moore spaces are metrisable; Rudin describes the long history of this question
(Section 1 of {cite}`Rudin1997Jones`).

The text follows Section 15 of Willard's book {cite:p}`Willard1970` and Chapter 4 of Kelley's
book {cite:p}`Kelley1975`, where normal spaces need not be $T_1$ spaces. Willard defines the
completely normal spaces by the normality of all subspaces. The separation by sequences of open
sets, the characterisation of completely normal spaces by their open subspaces, and the
permanence of perfect normality are taken from Engelking's book, where normal spaces are $T_1$
spaces (Sections 1.5 and 2.1 of {cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Separation/SeparatedNhds.lean`,
`Topology/Separation/Regular.lean`, and `Topology/Separation/GDelta.lean`, by
Johannes Hölzl and Mario Carneiro, and `Topology/Separation/NotNormal.lean`, by Yury
Kudryashov and Tian Chen.
