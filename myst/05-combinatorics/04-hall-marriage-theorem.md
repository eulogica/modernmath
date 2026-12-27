(sec-hall-marriage-theorem)=
# Hall's marriage theorem and Rado's selection principle

Hall's marriage theorem says when it is possible to choose pairwise different elements from the sets of a
family of finite sets, one from each: this is possible if and only if every finite number of the sets
together have at least as many elements as there are sets. For example, from the sets $\{1,2\}$,
$\{2,3\}$, and $\{1,3\}$ we can choose the elements $1$, $2$, and $3$, but three copies of the set $\{1,2\}$
have only two elements together. The name comes from the interpretation in which each of a
group of people chooses a partner among finitely many acquaintances, and no two of them choose the same
partner. For infinitely many sets the theorem follows from the finite case by Rado's selection principle,
which allows us to pass from choices on finite sets to a choice on an infinite set.

This page contains the following statements.

* {prf:ref}`thm-rado-selection`: Rado's selection principle.
* {prf:ref}`thm-de-bruijn-erdos`: the De Bruijn–Erdős theorem on colourings of infinite graphs.
* {prf:ref}`def-distinct-representatives`: systems of distinct representatives and Hall's
  condition.
* {prf:ref}`lem-hall-finite`: Hall's theorem for finitely many sets.
* {prf:ref}`thm-hall-selection`: Hall's theorem for arbitrary families of finite sets.
* {prf:ref}`ex-hall-infinite-set`: one infinite set in the family can make the theorem false.
* {prf:ref}`cor-hall-relations`: the version for relations, and bijections contained in a relation.
* {prf:ref}`cor-hall-matchings`: matchings in bipartite graphs.

In the form for maps ({prf:ref}`cor-hall-relations`) the theorem is also called Hall's selection theorem,
and it is used in this form for [quasi-isometries of groups](#sec-quasi-isometries). Rado's selection
principle is deduced from Tychonoff's theorem below. [Kőnig's infinity lemma](#sec-koenig-infinity-lemma) serves the same purpose for sequences of finite sets. Colourings of
graphs are defined in {prf:ref}`def-graph-colouring`, and matchings in {prf:ref}`def-graph-matching`.

:::{prf:theorem} Rado's selection principle
:label: thm-rado-selection

Let $X$ be a set and $(Y_x)_{x\in X}$ a family of finite sets. For every finite set $F\subseteq X$ let
$f_F$ be a function on $F$ with $f_F(x)\in Y_x$ for every $x\in F$. Then there is a function $f$ on $X$ with
$f(x)\in Y_x$ for every $x\in X$ and with the following property: for every finite set $F\subseteq X$ there
is a finite set $G$ with $F\subseteq G\subseteq X$ such that $f(x)=f_G(x)$ for every $x\in F$.
:::

:::{prf:proof}
We give every set $Y_x$ the discrete topology. A finite space is compact
({prf:ref}`prop-compact-sets`), so the product $Y=\prod_{x\in X}Y_x$ is compact by Tychonoff's theorem
({prf:ref}`thm-tychonoff`). For every finite set $F\subseteq X$ let $g_F\in Y$ be the function with
$g_F(x)=f_F(x)$ for $x\in F$ and $g_F(x)=f_{\{x\}}(x)$ for $x\notin F$. Let $C_F$ be the set of the
$g\in Y$ for which there is a finite set $G$ with $F\subseteq G\subseteq X$ such that $g(x)=f_G(x)$ for every
$x\in F$. Whether $g$ belongs to $C_F$ depends only on the values $g(x)$ for $x\in F$. For given values
$y_x\in Y_x$, for $x\in F$, the set of the $g\in Y$ with $g(x)=y_x$ for every $x\in F$ is open
({prf:ref}`prop-product-topology`), and $Y\setminus C_F$ is a union of such sets. So $C_F$ is closed.

We have $g_F\in C_F$, and $C_{F'}\subseteq C_F$ if $F\subseteq F'$. So $C_{F_1}\cap\dots\cap C_{F_n}$ contains
the nonempty set $C_{F_1\cup\dots\cup F_n}$ for all finite sets $F_1,\dots,F_n\subseteq X$. Since $Y$ is
compact, there is an element $f$ that belongs to $C_F$ for every finite set $F\subseteq X$
({prf:ref}`thm-compact-criteria`).
:::

:::{prf:theorem} De Bruijn–Erdős theorem
:label: thm-de-bruijn-erdos

Let $G$ be a graph with vertex set $V$ and let $k\in\mathbb{N}$. Suppose that for every finite set
$F\subseteq V$ the induced subgraph $G[F]$ is $k$-colourable. Then $G$ is $k$-colourable.
:::

:::{prf:proof}
For every finite set $F\subseteq V$ let $f_F$ be a $k$-colouring of $G[F]$. Let $f\colon V\to\{1,\dots,k\}$ be the function that {prf:ref}`thm-rado-selection` gives. If $v$ and
$w$ are adjacent vertices, there is a finite set $G'\supseteq\{v,w\}$ of vertices such that $f$ and $f_{G'}$
agree on $\{v,w\}$. So $f(v)=f_{G'}(v)\neq f_{G'}(w)=f(w)$.
:::

For countable graphs this is {prf:ref}`prop-countable-graph-colouring`, which follows from
Kőnig's infinity lemma.

:::{prf:definition} Distinct representatives, Hall's condition
:label: def-distinct-representatives

Let $(S_i)_{i\in I}$ be a family of sets. A *system of distinct representatives* of the family is an
injective function $f$ on $I$ with $f(i)\in S_i$ for every $i\in I$. The family satisfies *Hall's
condition* if

$$
\Bigl|\bigcup_{i\in F}S_i\Bigr|\geq|F|\quad\text{for every finite set }F\subseteq I.
$$
:::

The sets of the family need not be different. Hall's condition is necessary: if $f$ is a system of distinct
representatives, $\bigcup_{i\in F}S_i$ contains the set $f(F)$, which has as many elements as $F$.

:::{prf:lemma} Hall's theorem for finitely many sets
:label: lem-hall-finite

Let $I$ be a finite set and $(S_i)_{i\in I}$ a family of finite sets that satisfies Hall's condition. Then the
family has a system of distinct representatives.
:::

:::{prf:proof}
We use induction on the number of elements of $I$. The assertion is trivial if $I$ is empty. Let
$I\neq\emptyset$, and for $F\subseteq I$ write $S(F)=\bigcup_{i\in F}S_i$.

Suppose first that $|S(F)|>|F|$ for every nonempty set $F\subsetneq I$. Let $i_0\in I$. By Hall's condition
there is an element $y\in S_{i_0}$. For every nonempty set $F\subseteq I\setminus\{i_0\}$ the set
$S(F)\setminus\{y\}$ has at least $|F|$ elements. So the family of the sets $S_i\setminus\{y\}$ with
$i\neq i_0$ satisfies Hall's condition. By the induction hypothesis it has a system of distinct
representatives, and together with $y\in S_{i_0}$ we obtain one of the given family.

Otherwise there is a nonempty set $F\subsetneq I$ with $|S(F)|=|F|$. By the induction hypothesis the family
$(S_i)_{i\in F}$ has a system of distinct representatives, and its values lie in $S(F)$. For
$i\in I\setminus F$ let $S_i'=S_i\setminus S(F)$. For every set $H\subseteq I\setminus F$ we have

$$
\Bigl|\bigcup_{i\in H}S_i'\Bigr|=|S(H\cup F)|-|S(F)|\geq|H\cup F|-|F|=|H|.
$$

By the induction hypothesis the family $(S_i')_{i\in I\setminus F}$ has a system of distinct representatives.
Its values do not lie in $S(F)$, so both systems together are a system of distinct representatives of the
given family.
:::

:::{prf:theorem} Hall's marriage theorem
:label: thm-hall-selection

A family $(S_i)_{i\in I}$ of finite sets, with an arbitrary index set $I$, has a system of distinct
representatives if and only if it satisfies Hall's condition.
:::

:::{prf:proof}
If $f$ is a system of distinct representatives and $F\subseteq I$ is finite, the set $\bigcup_{i\in F}S_i$
contains $f(F)$, which has $|F|$ elements. Conversely, suppose that Hall's condition holds. By
{prf:ref}`lem-hall-finite` there is for every finite set $F\subseteq I$ a system of distinct representatives
$f_F$ of $(S_i)_{i\in F}$. Let $f$ be the function that {prf:ref}`thm-rado-selection` gives. Then
$f(i)\in S_i$ for every $i\in I$. If $i,j\in I$ are different, there is a finite set $G\supseteq\{i,j\}$ such that
$f(i)=f_G(i)\neq f_G(j)=f(j)$. So $f$ is injective.
:::

:::{prf:example} An infinite set in the family
:label: ex-hall-infinite-set

Let $S_0=\{1,2,3,\dots\}$ and $S_i=\{i\}$ for $i\geq1$. The family $(S_i)_{i\in\mathbb{N}}$ satisfies Hall's
condition. It has no system of distinct representatives, because the representative of $S_0$ would also be
the representative of one of the other sets. So it is essential in {prf:ref}`thm-hall-selection` that all
the sets are finite.
:::

:::{prf:corollary} Hall's theorem for relations
:label: cor-hall-relations

Let $X$ and $Y$ be sets and $R\subseteq X\times Y$. For $F\subseteq X$ let $R(F)$ be the set of the $y\in Y$
with $(x,y)\in R$ for some $x\in F$, and for $H\subseteq Y$ let $R^{-1}(H)$ be the set of the $x\in X$ with
$(x,y)\in R$ for some $y\in H$. Suppose that $R(\{x\})$ is finite for every $x\in X$.

1. There is an injective map $f\colon X\to Y$ with $(x,f(x))\in R$ for every $x\in X$ if and only if
   $|R(F)|\geq|F|$ for every finite set $F\subseteq X$.
1. Suppose that $R^{-1}(\{y\})$ is also finite for every $y\in Y$. There is a bijection $h\colon X\to Y$ with
   $(x,h(x))\in R$ for every $x\in X$ if and only if $|R(F)|\geq|F|$ for every finite set $F\subseteq X$ and
   $|R^{-1}(H)|\geq|H|$ for every finite set $H\subseteq Y$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-hall-selection` for the family of the sets $R(\{x\})$ with $x\in X$.

(2) The conditions are necessary by (1), applied to $h$ and to its inverse map. Conversely, by (1) they give
injective maps $f\colon X\to Y$ and $g\colon Y\to X$ with $(x,f(x))\in R$ for every $x\in X$ and $(g(y),y)\in R$
for every $y\in Y$. By {prf:ref}`thm-schroeder-bernstein` there is a bijection $h\colon X\to Y$ with
$(x,h(x))\in R$ for every $x\in X$.
:::

:::{prf:corollary} Matchings in bipartite graphs
:label: cor-hall-matchings

Let $G$ be a locally finite bipartite graph with the bipartition $(X,Y)$. For a set $F$ of vertices let $N(F)$ be the set of the
vertices that are adjacent to an element of $F$.

1. There is a matching of $G$ that covers every vertex in $X$ if and only if $|N(F)|\geq|F|$ for every
   finite set $F\subseteq X$.
1. There is a perfect matching of $G$ if and only if $|N(F)|\geq|F|$ for every finite set $F$ of vertices.
:::

:::{prf:proof}
Let $R$ be the set of the pairs $(x,y)\in X\times Y$ such that $x$ and $y$ are adjacent. If
$f\colon X\to Y$ is an injective map with $(x,f(x))\in R$ for every $x\in X$, the sets $\{x,f(x)\}$ form a
matching that covers every vertex in $X$. Every matching that covers every vertex in $X$ arises in this way,
because each of its edges contains an element of $X$, and it is perfect if and only if $f$ is bijective. For
$F\subseteq X$ and $H\subseteq Y$ we have $N(F)=R(F)$ and $N(H)=R^{-1}(H)$. So (1) and one direction of (2) follow from {prf:ref}`cor-hall-relations`. For the other direction let $M$ be a
perfect matching and $F$ a finite set of vertices. The map that sends $v\in F$ to the other element of the
edge in $M$ that contains $v$ is injective, and its values belong to $N(F)$.
:::

% history

Philip Hall proved the theorem in 1935 for finitely many sets, which need not be finite, and generalised with it a theorem of
Kőnig on common representatives of two divisions of a set into classes of the same size (Theorems 1 and 3 of {cite}`Hall1935`).
In 1948 Marshall Hall extended it to infinitely many finite sets, and gave {prf:ref}`ex-hall-infinite-set`, in which one set is
infinite (Section 1 and Theorem 1 of {cite}`Hall1948`). The version for maps is called Hall's selection theorem by Whyte, who
used it in 1999 for quasi-isometries (Theorem 4.3 of {cite}`Whyte1999`). The version for matchings is stated as in the book of
Ceccherini-Silberstein and Coornaert, which also has the proof given here for finitely many sets (Appendix H of
{cite}`CeccheriniSilbersteinCoornaert2010`).

The selection principle is from a paper of Rado of 1949 on rank in infinite sets (Lemma 1, p. 338 of {cite}`Rado1949`). Gottschalk
deduced it in 1951 from Tychonoff's theorem (p. 172 of {cite}`Gottschalk1951`; Section 2 of {cite}`HalesJewett1963`). In the same
year De Bruijn and Erdős published their theorem on colourings of infinite graphs. They deduced it from the principle of Rado, which
had appeared in the meantime, and report that Szekeres had simplified their original proof and that Rabson and Stone had indicated
another one, by Tychonoff's theorem (Section 1 of {cite}`DeBruijnErdos1951`).

% formalisation-note

Rado's selection principle is formalised in Mathlib in the file
`Mathlib/Combinatorics/Compactness.lean` by Bhavik Mehta, and Hall's theorem, for families and for
relations, in the folder `Mathlib/Combinatorics/Hall` by Alena Gusakov, Bhavik Mehta, and Kyle Miller.
The theorem of De Bruijn and Erdős is contained in a theorem on homomorphisms of graphs in
`Mathlib/Combinatorics/SimpleGraph/Finsubgraph.lean` by Joanna Choules, and the versions for matchings are in
`Mathlib/Combinatorics/SimpleGraph/Hall.lean` by Vlad Tsyrklevich. That the conditions for the matchings are also necessary is
formalised in Tau Ceti, in the files `Basic.lean` and `Konig.lean` of the folder
`TauCeti/Combinatorics/SimpleGraph/Matching` (by the Tau Ceti contributors).
{prf:ref}`ex-hall-infinite-set` is not in Mathlib.
