(sec-semistandard-tableaux)=
# Semistandard Young tableaux

A semistandard Young tableau is a filling of the cells of a Young diagram with nonnegative integers that increase weakly along the rows
and strictly down the columns. The numbers of such fillings with a given content are the Kostka numbers. This page contains the first
properties of tableaux, the relation of the Kostka numbers to the dominance order of partitions, and the theorem that they do not depend
on the order in which the content is given.

This page contains the following statements.

* {prf:ref}`def-semistandard-tableau`: semistandard Young tableaux.
* {prf:ref}`prop-semistandard-monotone`: comparison of two entries.
* {prf:ref}`prop-highest-weight-tableau`: the tableau with the smallest entries.
* {prf:ref}`def-kostka-number`: content, standard tableaux, and Kostka numbers.
* {prf:ref}`def-dominance-order`: the dominance order.
* {prf:ref}`thm-kostka-dominance`: Kostka numbers and the dominance order.
* {prf:ref}`thm-kostka-symmetric`: the Kostka numbers do not depend on the order of the content.
* {prf:ref}`ex-semistandard-tableaux`: the tableaux with three cells in two rows.

Young diagrams are as in {prf:ref}`def-young-diagram`. The set $\mathbb{N}$ contains $0$, and the rows and columns are numbered from
$0$.

:::{prf:definition} Semistandard Young tableau
:label: def-semistandard-tableau

Let $\mu$ be a Young diagram. A *semistandard Young tableau* of shape $\mu$ is a map $T\colon\mu\to\mathbb{N}$ with the following
properties.

1. If $(i,j)\in\mu$ and $j'<j$, then $T(i,j')\leq T(i,j)$.
1. If $(i,j)\in\mu$ and $i'<i$, then $T(i',j)<T(i,j)$.

The numbers $T(i,j)$ are the *entries* of $T$.
:::

So the entries are weakly increasing in each row and strictly increasing in each column. Often the entries are required to be positive.
The two conventions are translated into each other by adding $1$ to all entries.

:::{prf:proposition} Comparison of entries
:label: prop-semistandard-monotone

Let $T$ be a semistandard Young tableau of shape $\mu$, and let $(i,j)\in\mu$, $i'\leq i$, and $j'\leq j$. Then $T(i',j')\leq T(i,j)$. If
$i'<i$, then $T(i',j')<T(i,j)$.
:::

:::{prf:proof}
The cells $(i',j')$ and $(i',j)$ belong to $\mu$. We have $T(i',j')\leq T(i',j)$ by the first property, and $T(i',j)\leq T(i,j)$ by the
second property, with strict inequality for $i'<i$.
:::

:::{prf:proposition} Tableau with the smallest entries
:label: prop-highest-weight-tableau

Let $\mu$ be a Young diagram. The map $T_\mu(i,j)=i$ is a semistandard Young tableau of shape $\mu$. Every semistandard Young tableau $T$
of shape $\mu$ satisfies $T(i,j)\geq i$ for all $(i,j)\in\mu$.
:::

:::{prf:proof}
The entries of $T_\mu$ are constant in each row and strictly increasing in each column. For the second statement, the entries
$T(0,j)<T(1,j)<\dots<T(i,j)$ are strictly increasing nonnegative integers, and so $T(i,j)\geq i$.
:::

The tableau $T_\mu$ is called the *highest weight tableau* of shape $\mu$.

:::{prf:definition} Content, Kostka numbers
:label: def-kostka-number

Let $T$ be a semistandard Young tableau of shape $\mu$. The *content* of $T$ is the sequence $\alpha=(\alpha_0,\alpha_1,\dots)$ for
which $\alpha_m$ is the number of the cells with the entry $m$. The tableau is *standard* if its entries are the numbers
$0,1,\dots,|\mu|-1$, each of them once. Let $\alpha=(\alpha_0,\alpha_1,\dots)$ be a sequence of nonnegative integers with only finitely
many positive terms. The *Kostka number* $K_{\mu,\alpha}$ is the number of the semistandard Young tableaux of shape $\mu$ with the
content $\alpha$.
:::

The number $K_{\mu,\alpha}$ is finite, because the entries belong to the finite set of the numbers $m$ with $\alpha_m>0$. It is $0$ if
$\sum_m\alpha_m\neq|\mu|$. The number of the standard tableaux of shape $\mu$ is $K_{\mu,\alpha}$ for $\alpha=(1,\dots,1,0,0,\dots)$ with
$|\mu|$ terms equal to $1$. The content is also called the *weight* of the tableau.

For a Young diagram $\nu$ let $\nu_i$ be the length of its row $i$. The sequence $(\nu_0,\nu_1,\dots)$ of all row lengths can be the
content of a tableau, and then we write $K_{\mu,\nu}$ for the Kostka number. By {prf:ref}`cor-young-diagrams-partitions` the diagrams
of size $n$ correspond to the partitions of $n$.

:::{prf:definition} Dominance order
:label: def-dominance-order

Let $\mu$ and $\nu$ be Young diagrams of the same size. We write $\nu\trianglelefteq\mu$ and say that $\mu$ *dominates* $\nu$ if

$$
\nu_0+\nu_1+\dots+\nu_k\leq\mu_0+\mu_1+\dots+\mu_k\qquad\text{for all }k\geq0.
$$
:::

The dominance order is a partial order on the set of the Young diagrams of a given size, because the sums $\mu_0+\dots+\mu_k$ determine
the numbers $\mu_i$ and hence $\mu$. It is not a total order in general. For example, neither of the partitions $4+1+1$ and $3+3$ of $6$
dominates the other one.

:::{prf:theorem} Kostka numbers and dominance
:label: thm-kostka-dominance

Let $\mu$ and $\nu$ be Young diagrams of the same size. If $K_{\mu,\nu}\neq0$, then $\nu\trianglelefteq\mu$. We have $K_{\mu,\mu}=1$, and
the only semistandard Young tableau of shape $\mu$ with the content $(\mu_0,\mu_1,\dots)$ is the highest weight tableau $T_\mu$.
:::

:::{prf:proof}
Let $T$ be a semistandard Young tableau of shape $\mu$ with the content $(\nu_0,\nu_1,\dots)$, and let $k\geq0$. There are
$\nu_0+\dots+\nu_k$ cells with an entry of at most $k$. By {prf:ref}`prop-highest-weight-tableau` these cells $(i,j)$ satisfy
$i\leq T(i,j)\leq k$. So they lie in the rows $0,\dots,k$, which have $\mu_0+\dots+\mu_k$ cells. Hence $\nu\trianglelefteq\mu$.

The tableau $T_\mu$ has the content $(\mu_0,\mu_1,\dots)$. Let $T$ be any tableau of shape $\mu$ with this content. Then for every $k$ the
number of the cells with an entry of at most $k$ is equal to the number of the cells in the rows $0,\dots,k$, and so these two sets of
cells are equal. Hence $T(i,j)\leq i$ for every cell $(i,j)$, and $T(i,j)\geq i$ by {prf:ref}`prop-highest-weight-tableau`. So
$T=T_\mu$.
:::

:::{prf:theorem} Symmetry of the Kostka numbers
:label: thm-kostka-symmetric

Let $\mu$ be a Young diagram. Let $\alpha$ and $\beta$ be sequences of nonnegative integers with only finitely many positive terms. If
$\beta$ is a rearrangement of $\alpha$, then $K_{\mu,\alpha}=K_{\mu,\beta}$.
:::

:::{prf:proof}
There is an $N$ with $\alpha_m=\beta_m=0$ for all $m\geq N$. Then $(\beta_0,\dots,\beta_{N-1})$ is a rearrangement of
$(\alpha_0,\dots,\alpha_{N-1})$, and it is obtained by repeated exchanges of two neighbouring terms. So we can assume that $\beta$ arises
from $\alpha$ by the exchange of $\alpha_m$ and $\alpha_{m+1}$ for some $m\geq0$. We construct a map from the set of the semistandard
Young tableaux of shape $\mu$ to itself that exchanges the numbers of the entries $m$ and $m+1$ and does not change the other entries.

Let $T$ be a semistandard Young tableau of shape $\mu$. In every column there is at most one entry $m$ and at most one entry $m+1$. If a
column contains both, then $m+1$ is directly below $m$, because the entries are strictly increasing. We call these two cells
*paired*. The other cells with an entry $m$ or $m+1$ are called *free*.

We consider the cells of a row $i$ with the entries $m$ and $m+1$. Let $(i,j)$ be a cell with the entry $m$. The entry below it is at
least $m+1$, if there is one, and $(i,j)$ is paired if and only if this entry is $m+1$. If $(i,j)$ is paired and $j'<j$ is such that
$(i,j')$ has the entry $m$ too, then the entry of $(i+1,j')$ is at least $m+1$ and at most $T(i+1,j)=m+1$, and so $(i,j')$ is paired. So
the paired cells with the entry $m$ are to the left of the free cells with the entry $m$. In the same way, the entry above a cell with the
entry $m+1$ is at most $m$, and the paired cells with the entry $m+1$ are to the right of the free cells with the entry $m+1$. So the free
cells of the row $i$ are consecutive. Let $b$ of them have the entry $m$, and let $c$ of them have the entry $m+1$. We replace the entries
of these $b+c$ cells from left to right by $c$ entries $m$ followed by $b$ entries $m+1$. We do this in every row, and we get a map
$T^*\colon\mu\to\mathbb{N}$.

The rows of $T^*$ are weakly increasing. For the columns we look at a free cell. The entry of $T$ above it is at most $m-1$, and the entry
of $T$ below it is at least $m+2$, because otherwise the cell would be paired. These two entries are not changed, and so the column of the
cell is strictly increasing in $T^*$. So $T^*$ is a semistandard Young tableau. A cell is paired in $T^*$ if and only if it is paired in
$T$. Hence $(T^*)^*=T$, and the map $T\mapsto T^*$ is a bijection. There are as many paired cells with the entry $m$ as paired cells with
the entry $m+1$. So if $T$ has the content $\alpha$, then $T^*$ has the content $\beta$.
:::

By this theorem, all Kostka numbers of shape $\mu$ are numbers $K_{\mu,\nu}$ for Young diagrams $\nu$, because every content is a
rearrangement of a weakly decreasing sequence. In the language of symmetric functions, the theorem says that the generating function of
the semistandard tableaux of shape $\mu$ by their content is symmetric. It is called the *Schur function* of $\mu$.

:::{prf:example} Three cells in two rows
:label: ex-semistandard-tableaux

Let $\mu$ be the Young diagram of the partition $2+1$. The semistandard Young tableaux of shape $\mu$ with entries in $\{0,1,2\}$ are

$$
\begin{array}{cc}0&0\\1&\end{array}\qquad
\begin{array}{cc}0&0\\2&\end{array}\qquad
\begin{array}{cc}0&1\\1&\end{array}\qquad
\begin{array}{cc}0&1\\2&\end{array}
$$

and

$$
\begin{array}{cc}0&2\\1&\end{array}\qquad
\begin{array}{cc}0&2\\2&\end{array}\qquad
\begin{array}{cc}1&1\\2&\end{array}\qquad
\begin{array}{cc}1&2\\2&\end{array}
$$

The first one is the highest weight tableau. The fourth and the fifth tableau are standard, and $K_{\mu,(1,1,1,0,\dots)}=2$. Each of the
six rearrangements of $(2,1,0)$ is the content of exactly one of the other tableaux. There is no tableau with the content $(3,0,0,\dots)$,
in accordance with {prf:ref}`thm-kostka-dominance`, because the partition $3$ is not dominated by $2+1$.
:::

% history

Tableaux were introduced by Alfred Young in his papers on quantitative substitutional analysis (Section I.1, Notes and
references of {cite}`Macdonald1995`). Macdonald calls the tableaux of this page column-strict tableaux, or simply tableaux, and he proves
{prf:ref}`thm-kostka-symmetric` with symmetric functions. The bijection in the proof on this page is called a Bender–Knuth move or a
Bender–Knuth involution (Section 1 of {cite}`ChmutovGlickPylyavskyy2020`). Bender and Knuth counted several classes of plane partitions with a
correspondence for tableaux that Knuth had found two years before {cite:p}`Stanley2021`.

% formalisation-note

Semistandard Young tableaux are formalised in Mathlib by Jake Levinson in the file
`Mathlib/Combinatorics/Young/SemistandardTableau.lean`, with the highest weight tableau. There a tableau is a function on
$\mathbb{N}\times\mathbb{N}$ that is $0$ outside the diagram. The Kostka numbers are not in this file.
