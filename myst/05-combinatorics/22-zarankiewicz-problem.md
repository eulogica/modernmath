(sec-zarankiewicz-problem)=
# The Zarankiewicz problem

How many entries of a matrix with $m$ rows and $n$ columns can be equal to $1$ if all entries are $0$ or $1$ and no $s$
rows and $t$ columns meet only in entries $1$? In the language of graphs, this asks for the largest number of edges of a
bipartite graph that does not contain a complete bipartite graph with parts of given sizes. The exact answer is not known
in general. This page proves an upper bound. It implies the Kővári–Sós–Turán theorem: a graph with $n$ vertices that does not
contain a given bipartite graph has at most $Cn^{2-\varepsilon}$ edges, where the constants $C$ and $\varepsilon>0$
depend only on the bipartite graph.

This page contains the following statements.

* {prf:ref}`def-zarankiewicz-number`: the Zarankiewicz numbers.
* {prf:ref}`prop-zarankiewicz-number`: their relation to extremal numbers.
* {prf:ref}`thm-zarankiewicz-bound`: an upper bound.
* {prf:ref}`cor-kovari-sos-turan`: the Kővári–Sós–Turán theorem on extremal numbers of bipartite graphs.

Graphs are defined in {prf:ref}`def-graph`, copies and extremal numbers in {prf:ref}`def-extremal-number`. We
write $K_{s,t}$ for a complete bipartite graph with a bipartition $(A,B)$ such that $|A|=s$ and $|B|=t$.

:::{prf:definition} Zarankiewicz number
:label: def-zarankiewicz-number

Let $m,n\geq0$ and $s,t\geq1$ be integers. The *Zarankiewicz number* $z(m,n;s,t)$ is the largest number of edges of
a $K_{s,t}$-free graph that has a bipartition $(X,Y)$ with $|X|=m$ and $|Y|=n$.
:::

The edgeless graph is $K_{s,t}$-free, so there is such a graph. In a copy of $K_{s,t}$ the part with $s$ vertices may be
contained in $X$ or in $Y$. There is another
version of the definition, which corresponds to the question on matrices: only the copies are forbidden in which this part is
contained in $X$. The largest number of edges for that version is at least $z(m,n;s,t)$, and the two numbers are equal if
$s=t$.

:::{prf:proposition} Zarankiewicz numbers and extremal numbers
:label: prop-zarankiewicz-number

Let $m,n\geq0$ and $s,t\geq1$ be integers.

1. We have $z(m,n;s,t)\leq\mathrm{ex}(m+n,K_{s,t})$.
1. We have $2\,\mathrm{ex}(n,K_{s,t})\leq z(n,n;s,t)\leq\mathrm{ex}(2n,K_{s,t})$.
:::

:::{prf:proof}
(1) A graph with a bipartition into sets with $m$ and $n$ elements has $m+n$ vertices.

(2) The second inequality is a special case of (1). The edgeless graph with $n$ vertices is $K_{s,t}$-free, so there is
an extremal graph $G$ for $K_{s,t}$ with $n$ vertices by {prf:ref}`prop-extremal-number`. Let $G'$ be the graph with vertex set $V(G)\times\{0,1\}$ in which
$(v,0)$ and $(w,1)$ are adjacent if and only if $v$ and $w$ are adjacent in $G$, and in which there are no other edges. It
has a bipartition into two sets with $n$ elements. Every edge $vw$ of $G$ gives the two edges $(v,0)(w,1)$ and
$(w,0)(v,1)$, so $G'$ has $2\,\mathrm{ex}(n,K_{s,t})$ edges.

We show that $G'$ is $K_{s,t}$-free. Suppose that there are disjoint sets $A$ and $B$ of vertices of $G'$ with $s$ and $t$
elements such that every element of $A$ is adjacent to every element of $B$. The elements of $B$ are adjacent to an
element of $A$, so they have the same second component, and the elements of $A$ have the other one. Let $A_0$ and $B_0$ be
the sets of the first components. They have $s$ and $t$ elements, and every element of $A_0$ is adjacent to every element
of $B_0$ in $G$. So they are disjoint, and $G$ contains a copy of $K_{s,t}$, a contradiction.
:::

:::{prf:theorem} Upper bound for the Zarankiewicz numbers
:label: thm-zarankiewicz-bound

Let $m\geq1$, $s,t\geq1$, and $n\geq t$ be integers. Then

$$
z(m,n;s,t)\leq(s-1)^{1/t}(n-t+1)\,m^{1-1/t}+(t-1)\,m.
$$
:::

:::{prf:proof}
Let $G$ be a $K_{s,t}$-free graph with a bipartition $(X,Y)$ such that $|X|=m$ and $|Y|=n$, and let $z$ be the number of its
edges. By {prf:ref}`prop-bipartite-degree-sum` the mean of the degrees of the elements of $X$ is $y=z/m$. If
$y\leq t-1$, then $z\leq(t-1)m$. So let $y>t-1$.

We count the pairs $(x,T)$ where $x\in X$ and where $T$ is a set of $t$ neighbours of $x$. For a given $T\subseteq Y$ there
are at most $s-1$ such vertices $x$, because $G$ is $K_{s,t}$-free. For real $u$ let
$f(u)=\frac{1}{t!}\,u(u-1)\cdots(u-t+1)$ if $u\geq t-1$, and $f(u)=0$ if $u<t-1$. This function is convex, and
$f(d)=\binom dt$ for every integer $d\geq0$. So

$$
m\,f(y)\leq\sum_{x\in X}\binom{d(x)}{t}\leq(s-1)\binom nt.
$$

We have $y\leq n$, and for $0\leq i\leq t-1$

$$
(y-i)(n-t+1)-(y-t+1)(n-i)=(t-1-i)(n-y)\geq0.
$$

Therefore

$$
\Bigl(\frac{y-t+1}{n-t+1}\Bigr)^t\leq\prod_{i=0}^{t-1}\frac{y-i}{n-i}=\frac{f(y)}{\binom nt}\leq\frac{s-1}{m}.
$$

So $y\leq(s-1)^{1/t}(n-t+1)\,m^{-1/t}+t-1$, and the assertion follows because $z=my$.
:::

:::{prf:corollary} Kővári–Sós–Turán theorem
:label: cor-kovari-sos-turan

1. Let $s,t\geq1$ and $n\geq t$ be integers. Then

   $$
   \mathrm{ex}(n,K_{s,t})\leq\frac{(s-1)^{1/t}}{2}\,n^{2-1/t}+\frac{t-1}{2}\,n.
   $$

1. Let $H$ be a graph that has a bipartition $(A,B)$ such that $|B|=t\geq1$ and such that $A$ is finite. Then there is
   a constant $C$ such that $\mathrm{ex}(n,H)\leq C\,n^{2-1/t}$ for all $n\geq1$. In particular, $\pi(H)=0$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-zarankiewicz-number` we have $2\,\mathrm{ex}(n,K_{s,t})\leq z(n,n;s,t)$. We apply
{prf:ref}`thm-zarankiewicz-bound` with $m=n$ and use that $n-t+1\leq n$.

(2) Let $s$ be the maximum of $|A|$ and $1$. The graph $H$ is isomorphic to a subgraph of $K_{s,t}$, so
$\mathrm{ex}(n,H)\leq\mathrm{ex}(n,K_{s,t})$ by {prf:ref}`prop-extremal-number`. For $n\geq t$ we use (1) and
$n\leq n^{2-1/t}$. For the finitely many $n<t$ we use that $\mathrm{ex}(n,H)$ is finite. Finally, the quotient of
$n^{2-1/t}$ and $\binom n2$ converges to $0$.
:::

% history

In 1951 Zarankiewicz asked the following question. Let $n>3$, and let $n^2$ points be arranged in $n$ rows and $n$
columns. What is the least number $k_2(n)$ such that every set of $k_2(n)$ of these points contains four points that lie
in only two rows and two columns? In general he asked for the least number $k_j(n)$ such that every set of $k_j(n)$ of
these points contains $j^2$ points that lie in only $j$ rows and $j$ columns (p. 301 of {cite}`Zarankiewicz1951`). For
$j\leq n$ this number is $z(n,n;j,j)+1$. The *Handbook of combinatorics* reports the question only for $s=t=3$ and
$m=n=4,5,6$, and it says that the general problem was named after Zarankiewicz (Chapter 23, Section 1.3 of
{cite}`HandbookCombinatorics1995`).

Kővári, Sós, and Turán treated the case $m=n$ and $s=t$ in 1954. For $2\leq t\leq n-1$ they proved that
$z(n,n;t,t)\leq(t-1)^{1/t}n^{2-1/t}+tn$ ((1.5), p. 50, and Section 4, pp. 53–54 of {cite}`KovariSosTuran1954`). In their
inequality (1.5) the exponent $1/t$ is printed as $t$; it is right in (4.1), at the beginning of the proof. The bound of
{prf:ref}`thm-zarankiewicz-bound` for $m=n$ and $s=t$ has the same main term and is slightly smaller. They deduced that
a graph with $n\geq2t$ vertices that contains no copy of $K_{t,t}$ has at most
$\frac12\bigl((t-1)^{1/t}n^{2-1/t}+tn+1\bigr)$ edges ((3.1), p. 52 of {cite}`KovariSosTuran1954`). This is the case $s=t$ of
{prf:ref}`cor-kovari-sos-turan`(1), again with a slightly larger term of lower order. They remark, without
proof, that the same reasoning applies to other values of $m$, $n$, $s$, and $t$
(pp. 51–52 of {cite}`KovariSosTuran1954`). {prf:ref}`cor-kovari-sos-turan`(2) is not in the paper. A note says that Erdős found most of the results independently
(p. 50, note 3 of {cite}`KovariSosTuran1954`). Zhao attributes the bound of {prf:ref}`cor-kovari-sos-turan` to this paper
(Section 1.4 of {cite}`Zhao2023`).

The proof given here, which counts the pairs $(x,T)$, is the one of the *Handbook*. There only one of the two
positions of $K_{s,t}$ is forbidden, and the proof bounds this larger number. The proof of 1954 counts the same pairs, with
Hölder's inequality in place of the convexity of $f$. {prf:ref}`def-zarankiewicz-number`, in which both positions are
forbidden, is the one of Diestel (Chapter 7, Exercise 11 of {cite}`Diestel2025`).

Kővári, Sós, and Turán proved that $z(n,n;2,2)/n^{3/2}$ converges to $1$, and thought it very probable that the exponent
$2-1/t$ is the right one for $z(n,n;t,t)$ also if $t>2$ ((1.3), p. 50, and Sections 5 and 6, pp. 54–56 of
{cite}`KovariSosTuran1954`). The *Handbook* says that {prf:ref}`thm-zarankiewicz-bound` is conjectured to be
essentially best possible for $m=n$ and $s=t$ (Chapter 23, Section 1.3 of {cite}`HandbookCombinatorics1995`). Zhao states a
conjecture of the same kind for the extremal numbers of $K_{s,t}$ (Conjecture 1.4.4 of {cite}`Zhao2023`).

% formalisation-note

The Zarankiewicz numbers and {prf:ref}`prop-zarankiewicz-number` are formalised in Mathlib in the file
`Mathlib/Combinatorics/SimpleGraph/Extremal/Zarankiewicz.lean` by Mitchell Horner. The upper bound of
{prf:ref}`thm-zarankiewicz-bound` is not in Mathlib at the version used here.
