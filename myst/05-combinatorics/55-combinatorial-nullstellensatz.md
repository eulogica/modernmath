(sec-combinatorial-nullstellensatz)=
# The combinatorial Nullstellensatz

A nonzero polynomial in one variable of degree $t$ over a field has at most $t$ zeros, so it does not vanish on a set with more than $t$
elements. The combinatorial Nullstellensatz is a similar statement for polynomials in several variables: if a certain coefficient is not
zero, the polynomial does not vanish on a product of sets with sufficiently many elements. To apply it to a combinatorial problem, one
describes the problem by a polynomial and computes one coefficient. The page contains the theorem and three applications: to coverings of
the vertices of a cube by hyperplanes, to regular subgraphs of multigraphs, and to matrices with nonzero permanent.

This page contains the following statements.

* {prf:ref}`lem-polynomial-vanishing-grid`: polynomials that vanish on a large product of sets.
* {prf:ref}`thm-combinatorial-nullstellensatz-ideal`: polynomials that vanish on a product of sets.
* {prf:ref}`thm-combinatorial-nullstellensatz`: the combinatorial Nullstellensatz.
* {prf:ref}`ex-combinatorial-nullstellensatz`: the condition on the degree.
* {prf:ref}`thm-cube-hyperplanes`: hyperplanes that cover all vertices of a cube but one.
* {prf:ref}`thm-regular-subgraph`: regular subgraphs of multigraphs.
* {prf:ref}`thm-permanent-lemma`: the permanent lemma.

In this page $R$ is an integral domain, that is, a commutative ring with $1\neq0$ and without zero divisors, for example a field. The
degree of the monomial $x_1^{t_1}\cdots x_n^{t_n}$ is $t_1+\dots+t_n$. The degree $\deg f$ of a nonzero polynomial $f\in R[x_1,\dots,x_n]$
is the maximal degree of the monomials with nonzero coefficients in $f$, and $\deg_if$ is the maximal exponent of $x_i$ in these
monomials. A statement of the form $\deg f\leq d$ or $\deg_if\leq d$ includes the case $f=0$. The number of elements of a finite set $S$
is denoted by $|S|$.

:::{prf:lemma} Vanishing on a large product
:label: lem-polynomial-vanishing-grid

Let $f\in R[x_1,\dots,x_n]$, and let $S_1,\dots,S_n$ be finite subsets of $R$ with $\deg_if<|S_i|$ for all $i$. If $f(s_1,\dots,s_n)=0$
for all $(s_1,\dots,s_n)\in S_1\times\dots\times S_n$, then $f=0$.
:::

:::{prf:proof}
We use induction on $n$. For $n=0$ the polynomial $f$ is a constant, and its value is $0$ by assumption. Let $n\geq1$, and let

$$
f=\sum_{j=0}^{|S_n|-1}f_jx_n^j\qquad\text{with }f_j\in R[x_1,\dots,x_{n-1}].
$$

Let $(s_1,\dots,s_{n-1})\in S_1\times\dots\times S_{n-1}$. The polynomial $\sum_jf_j(s_1,\dots,s_{n-1})x_n^j$ in one variable has degree
less than $|S_n|$, and it vanishes on $S_n$. A nonzero polynomial of degree $d$ in one variable over an integral domain has at most $d$
zeros. So all coefficients $f_j(s_1,\dots,s_{n-1})$ are $0$. Hence every $f_j$ vanishes on $S_1\times\dots\times S_{n-1}$, and
$\deg_if_j\leq\deg_if<|S_i|$ for $i<n$. By the induction hypothesis $f_j=0$ for all $j$, and so $f=0$.
:::

:::{prf:theorem} Vanishing on a product
:label: thm-combinatorial-nullstellensatz-ideal

Let $S_1,\dots,S_n$ be finite nonempty subsets of $R$, and let

$$
g_i=\prod_{s\in S_i}(x_i-s)\in R[x_1,\dots,x_n]\qquad(1\leq i\leq n).
$$

Let $f\in R[x_1,\dots,x_n]$ be a nonzero polynomial with $f(s_1,\dots,s_n)=0$ for all $(s_1,\dots,s_n)\in S_1\times\dots\times S_n$. Then
there are polynomials $h_1,\dots,h_n\in R[x_1,\dots,x_n]$ with $\deg h_i\leq\deg f-|S_i|$ for all $i$ with $h_i\neq0$ and

$$
f=\sum_{i=1}^nh_ig_i.
$$
:::

:::{prf:proof}
Let $d_i=|S_i|$. First we show that for every nonzero $f$, whether it vanishes on the product or not, there are $h_1,\dots,h_n$ and $r$
with $f=\sum_ih_ig_i+r$, with $\deg h_i\leq\deg f-d_i$ for all $i$ with $h_i\neq0$, and with $\deg_ir<d_i$ for all $i$. It is enough to
show this for monomials $f=u$, and we use induction on $\deg u$. If the exponent of $x_i$ in $u$ is less than $d_i$ for all $i$, we take
$h_i=0$ and $r=u$. Otherwise there is an $i$ with $u=x_i^{d_i}w$ for a monomial $w$ of degree $\deg u-d_i$. Then

$$
u=wg_i-w\,(g_i-x_i^{d_i}).
$$

The polynomial $g_i-x_i^{d_i}$ contains only powers of $x_i$ with exponents less than $d_i$. So $w(g_i-x_i^{d_i})$ is a linear combination
of monomials of smaller degree than $u$, and the induction hypothesis applies to them.

Now let $f$ vanish on $S_1\times\dots\times S_n$. Each $g_i$ vanishes there too, and hence so does $r=f-\sum_ih_ig_i$. By
{prf:ref}`lem-polynomial-vanishing-grid` we get $r=0$.
:::

Conversely, every polynomial of the form $\sum_ih_ig_i$ vanishes on $S_1\times\dots\times S_n$. The theorem is an analogue of Hilbert's
Nullstellensatz, in which only a power of $f$ is a combination of the given polynomials.

:::{prf:theorem} Combinatorial Nullstellensatz
:label: thm-combinatorial-nullstellensatz

Let $f\in R[x_1,\dots,x_n]$, and let $t_1,\dots,t_n$ be nonnegative integers with $\deg f=t_1+\dots+t_n$ such that the coefficient of
$x_1^{t_1}\cdots x_n^{t_n}$ in $f$ is not $0$. Let $S_1,\dots,S_n$ be finite subsets of $R$ with $|S_i|>t_i$ for all $i$. Then there is an
element $(s_1,\dots,s_n)\in S_1\times\dots\times S_n$ with $f(s_1,\dots,s_n)\neq0$.
:::

:::{prf:proof}
We can replace the sets $S_i$ by subsets, and so we assume that $|S_i|=t_i+1$. Suppose that $f$ vanishes on $S_1\times\dots\times S_n$.
Let $f=\sum_ih_ig_i$ as in {prf:ref}`thm-combinatorial-nullstellensatz-ideal`. We have $g_i=x_i^{t_i+1}+g_i'$, where $g_i'$ contains
only smaller powers of $x_i$. Since $\deg h_i\leq\deg f-(t_i+1)$, all monomials of $h_ig'_i$ have a degree less than $\deg f$. So the
monomials of degree $\deg f$ in $h_ig_i$ come from $h_ix_i^{t_i+1}$, and they are divisible by $x_i^{t_i+1}$. The monomial
$x_1^{t_1}\cdots x_n^{t_n}$ has the degree $\deg f$ and is not divisible by $x_i^{t_i+1}$ for any $i$. So its coefficient in
$f=\sum_ih_ig_i$ is $0$. This is a contradiction.
:::

:::{prf:example} The condition on the degree
:label: ex-combinatorial-nullstellensatz

Let $f=x^2-x\in R[x]$ and $S=\{0,1\}$. The coefficient of $x$ in $f$ is $-1$, and $|S|>1$, but $f$ vanishes on $S$. So the condition that
$\deg f$ is equal to $t_1+\dots+t_n$ cannot be omitted in {prf:ref}`thm-combinatorial-nullstellensatz`. The bound for the sizes of the
sets is the best possible one, even for a single set: if $t_1\geq1$, $|S_1|=t_1$, and $S_2,\dots,S_n$ are any finite sets, the polynomial
$\prod_{s\in S_1}(x_1-s)\cdot x_2^{t_2}\cdots x_n^{t_n}$ has the degree $t_1+\dots+t_n$ and the coefficient $1$ at
$x_1^{t_1}\cdots x_n^{t_n}$, and it vanishes on $S_1\times\dots\times S_n$.
:::

A *hyperplane* in $K^n$, for a field $K$, is a set of the form $\{x\in K^n:a_1x_1+\dots+a_nx_n=b\}$ with $a_1,\dots,a_n,b\in K$ such
that not all $a_i$ are $0$.

:::{prf:theorem} Covering the vertices of a cube
:label: thm-cube-hyperplanes

Let $K$ be a field and $n\geq1$. Let $H_1,\dots,H_m$ be hyperplanes in $K^n$ whose union contains all elements of $\{0,1\}^n$ except
exactly one. Then $m\geq n$.
:::

:::{prf:proof}
The map that replaces $x_i$ by $1-x_i$ maps $\{0,1\}^n$ to itself and hyperplanes to hyperplanes. By applying such maps, we can assume
that the element outside the union is $0$. Let $H_j$ be the set of the solutions of $\ell_j(x)=b_j$, where $\ell_j$ is a linear form. Then
$b_j\neq0$ since $0\notin H_j$. We consider the polynomial

$$
f=\prod_{j=1}^m\bigl(1-b_j^{-1}\ell_j(x)\bigr)-\prod_{i=1}^n(1-x_i).
$$

We have $f(0)=1-1=0$. Let $x\in\{0,1\}^n$ with $x\neq0$. Then $x\in H_j$ for some $j$, and so the first product is $0$ at $x$. The second
product is $0$ at $x$ because $x_i=1$ for some $i$. So $f$ vanishes on $\{0,1\}^n$.

Suppose that $m<n$. Then the first product has a degree less than $n$, and so $\deg f=n$ and the coefficient of $x_1x_2\cdots x_n$ in $f$
is $-(-1)^n\neq0$. By {prf:ref}`thm-combinatorial-nullstellensatz` with $t_i=1$ and $S_i=\{0,1\}$, the polynomial $f$ does not vanish
on $\{0,1\}^n$. This is a contradiction.
:::

The number $n$ is the best possible one, because the $n$ hyperplanes $x_i=1$ contain all elements of $\{0,1\}^n$ except $0$. All elements
of $\{0,1\}^n$ are covered by the two hyperplanes $x_1=0$ and $x_1=1$.

The *degree* of a vertex of a finite multigraph without loops is the number of the edges that are incident with it. The multigraph is
*$k$-regular* if all its vertices have the degree $k$.

:::{prf:theorem} Regular subgraphs
:label: thm-regular-subgraph

Let $p$ be a prime number. Let $G$ be a finite multigraph without loops and with at least one vertex. Suppose that every vertex of $G$ has
a degree of at most $2p-1$ and that the average of the degrees is greater than $2p-2$. Then $G$ has a $p$-regular subgraph with at least
one vertex.
:::

:::{prf:proof}
Let $V$ be the set of the vertices and $E$ the set of the edges of $G$. Let $\mathbb{F}_p$ be the field with $p$ elements. For every edge
$e$ we take a variable $x_e$, and we consider the polynomial

$$
f=\prod_{v\in V}\Bigl(1-\bigl(\sum_{e\ni v}x_e\bigr)^{p-1}\Bigr)-\prod_{e\in E}(1-x_e)
$$

over $\mathbb{F}_p$, where the sum is over the edges $e$ that are incident with $v$. The sum of the degrees of the vertices is $2|E|$,
because $G$ has no loops. So the condition on the average means that $2|E|>(2p-2)|V|$. The first product has the degree at most
$(p-1)|V|<|E|$. Hence $\deg f=|E|$, and the coefficient of $\prod_ex_e$ in $f$ is $-(-1)^{|E|}\neq0$. By
{prf:ref}`thm-combinatorial-nullstellensatz` with $t_e=1$ and $S_e=\{0,1\}$ there is an $x\in\{0,1\}^E$ with $f(x)\neq0$.

We have $f(0)=1-1=0$, and so $x\neq0$. Hence the second product is $0$ at $x$, and the first product is not $0$ at $x$. Since $a^{p-1}=1$
for all nonzero $a\in\mathbb{F}_p$, this means that $\sum_{e\ni v}x_e=0$ in $\mathbb{F}_p$ for all $v\in V$. Let $H$ be the subgraph of
$G$ whose edges are the edges $e$ with $x_e=1$ and whose vertices are the ends of these edges. The degree of every vertex of $H$ is
divisible by $p$, it is positive, and it is at most $2p-1$. So it is $p$. Since $x\neq0$, there is at least one edge in $H$.
:::

For example, a finite multigraph without loops in which one vertex or more have the degree $5$ and all other vertices have the degree $4$
has a $3$-regular subgraph.

:::{prf:theorem} Permanent lemma
:label: thm-permanent-lemma

Let $A=(a_{ij})$ be an $n\times n$ matrix over a field $K$ with $n\geq1$ whose permanent ({prf:ref}`def-permanent`)

$$
\operatorname{per}(A)=\sum_{\sigma}a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)}
$$

is not $0$, where $\sigma$ runs through the permutations of $\{1,\dots,n\}$. Let $b\in K^n$, and let $S_1,\dots,S_n$ be subsets of $K$
with two elements each. Then there is a vector $x\in S_1\times\dots\times S_n$ such that $(Ax)_i\neq b_i$ for all $i$.
:::

:::{prf:proof}
Let

$$
f=\prod_{i=1}^n\Bigl(\sum_{j=1}^na_{ij}x_j-b_i\Bigr).
$$

This is a polynomial of degree at most $n$. The coefficient of $x_1x_2\cdots x_n$ is the sum over all ways to choose one variable from
each factor such that every variable is chosen once. So it is $\operatorname{per}(A)\neq0$, and $\deg f=n$. By
{prf:ref}`thm-combinatorial-nullstellensatz` with $t_i=1$ there is an $x\in S_1\times\dots\times S_n$ with $f(x)\neq0$. This means that
$(Ax)_i\neq b_i$ for all $i$.
:::

For $S_i=\{0,1\}$ the lemma says that for every $b\in K^n$ there is a set of columns of $A$ whose sum differs from $b$ in all coordinates.

The combinatorial Nullstellensatz has many applications in additive combinatorics. For example, it gives another proof of
{prf:ref}`thm-cauchy-davenport`. If $A$ and $B$ are nonempty subsets of $\mathbb{Z}/p\mathbb{Z}$ with $|A|+|B|\leq p$ and
$A+B\subseteq C$ for a set $C$ with $|A|+|B|-2$ elements, then the polynomial $\prod_{c\in C}(x+y-c)$ vanishes on $A\times B$. Its degree
is $|A|+|B|-2$, and the coefficient of $x^{|A|-1}y^{|B|-1}$ is the binomial coefficient $\binom{|A|+|B|-2}{|A|-1}$, which is not divisible
by $p$. This contradicts {prf:ref}`thm-combinatorial-nullstellensatz`.

% history

Alon published {prf:ref}`thm-combinatorial-nullstellensatz-ideal` and {prf:ref}`thm-combinatorial-nullstellensatz` in 1999, together with a
survey of their applications in combinatorial number theory and in graph theory. Many of these results were known before, and Alon gives
unified proofs of them {cite:p}`Alon1999`. The theorem on the vertices of the cube is due to Alon and Füredi, who answered a question of
Komjáth (Section 6 of {cite}`Alon1999`).

{prf:ref}`thm-regular-subgraph` was proved by Alon, Friedland, and Kalai in 1984, also for powers of prime numbers instead of $p$
{cite:p}`AlonFriedlandKalai1984`. It is related to a conjecture of Berge and Sauer, which says that every $4$-regular graph without parallel
edges has a $3$-regular subgraph. This conjecture was proved by Taškinov, and it is false for multigraphs. Alon wrote in 1999 that it was
not known whether {prf:ref}`thm-regular-subgraph` holds for every integer $p\geq2$ (Section 6 of {cite}`Alon1999`).

% formalisation-note

{prf:ref}`lem-polynomial-vanishing-grid` and {prf:ref}`thm-combinatorial-nullstellensatz-ideal`
and {prf:ref}`thm-combinatorial-nullstellensatz` are formalised in Mathlib by Antoine Chambert-Loir in the file
`Mathlib/Combinatorics/Nullstellensatz.lean`, for all integral domains and with the division of polynomials with respect to a
monomial order. The applications on this page are not in this file.
