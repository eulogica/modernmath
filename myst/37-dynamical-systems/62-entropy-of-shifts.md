(sec-topological-entropy-of-shifts)=
# Topological entropy of shifts

The topological entropy of a subshift over a finite alphabet is the exponential growth rate of the number of words of a given length that
occur in its elements. For the set of all sequences over an alphabet with $k$ letters it is $\log k$. For the set of the infinite paths in a
finite digraph it is the logarithm of the largest real eigenvalue of the matrix of the digraph. If there are no such paths, then this
eigenvalue is $0$, and the entropy of the empty subshift is $\log0=-\infty$.

For example, let $f_n$ be the number of words of length $n$ in the letters $0$ and $1$ in which the word $11$ does not occur. These numbers
are $2,3,5,8,13,\dots$ for $n=1,2,3,4,5,\dots$, and from the third one on each of them is the sum of the two before it. So they grow like
the powers of the golden ratio $\frac{1+\sqrt5}2$, and the subshift of all sequences without the word $11$ has the entropy
$\log\frac{1+\sqrt5}2\approx0.481$. The golden ratio is the largest eigenvalue of the matrix $\begin{pmatrix}1&1\\1&0\end{pmatrix}$, which
says that $1$ is not followed by $1$. Entropy does not change under a homeomorphism that commutes with the shifts
({prf:ref}`cor-topological-invariance-of-entropy`). So no such homeomorphism maps this subshift onto the set of all sequences over a finite
alphabet, because the golden ratio is not an integer.

This page contains, as its main results, the theorem that the entropy of the shift on any set of one-sided sequences over a finite alphabet
is the upper growth rate of the number of its words ({prf:ref}`thm-entropy-and-numbers-of-words`); for one-sided and two-sided subshifts
over a finite alphabet, and for all other sets of sequences over a finite alphabet that the shift maps into themselves, the entropy as a
limit and as an infimum ({prf:ref}`thm-entropy-of-subshifts`); the entropy of the full shifts, the logarithm of the number of letters
({prf:ref}`thm-entropy-of-full-shifts`); the entropy of a topological Markov shift over a finite alphabet, the logarithm of the spectral
radius of its transition matrix ({prf:ref}`thm-entropy-of-markov-shifts`); the equality of the entropy of a subshift of finite type of
one-sided or two-sided sequences with the upper growth rate of the number of its periodic points
({prf:ref}`thm-entropy-and-periodic-points-of-finite-type`); and the entropy $\log2$ of the doubling map of the circle
({prf:ref}`thm-entropy-of-the-doubling-map`).

It also contains the relations of agreement on a set of positions ({prf:ref}`def-agreement-relation`) and their classes
({prf:ref}`prop-agreement-relations`), the fact that those for finite sets of positions form a fundamental system of entourages of the
product uniformity of a product of discrete spaces ({prf:ref}`prop-agreement-and-product-uniformity`), and their dynamical entourages for
shift maps ({prf:ref}`prop-agreement-and-shift-maps`); the equality of the numbers of dynamical covers and nets for these relations, for
finite sets of positions, with numbers of patterns ({prf:ref}`prop-covers-and-numbers-of-patterns`); for sets of sequences over a finite
alphabet the formula for the entropy with lower limits, and the reduction from two-sided to one-sided sequences
({prf:ref}`prop-entropy-of-two-sided-sequences`); the fact that a subshift over a finite alphabet that is not the full shift has a smaller
entropy ({prf:ref}`cor-entropy-of-proper-subshifts`); the entropy of the shift maps of the full shift over a group with a finite alphabet
({prf:ref}`prop-entropy-of-shift-maps-of-groups`); the spectral radius of a matrix ({prf:ref}`def-spectral-radius-of-a-matrix`), the growth
rate of the powers of a nonnegative matrix ({prf:ref}`thm-growth-of-powers-of-nonnegative-matrices`), the Perron–Frobenius theorem for
nonnegative matrices ({prf:ref}`thm-perron-frobenius-nonnegative`), the spectral radius of a nonnegative matrix that has an eigenvector with
positive entries ({prf:ref}`cor-positive-eigenvectors`), the Perron–Frobenius theorem for irreducible matrices
({prf:ref}`thm-perron-frobenius-for-irreducible-matrices`), and the upper growth rate of the traces of the powers of a nonnegative matrix
({prf:ref}`prop-growth-of-traces`); the entropy of edge shifts ({prf:ref}`cor-entropy-of-edge-shifts`); the fact that the entropy of a
nonempty subshift of finite type of sequences is the logarithm of an algebraic integer ({prf:ref}`cor-entropies-of-finite-type`); and
examples, among them the golden mean shift and the even shift ({prf:ref}`ex-entropy-of-subshifts`).

**Conventions.** The notation for full shifts is that of [](#sec-subshifts): for a monoid $M$, a set $A$, and $g\in M$ the shift map
$\sigma_g$ of $A^M$ is given by $(\sigma_gx)(h)=x(gh)$, $\sigma=\sigma_1$ is the shift of the one-sided or two-sided sequences, $L_U(F)$ is
the set of the restrictions of the elements of $F$ to $U$, and $W_n(F)$ is the set of the words $x_0x_1\cdots x_{n-1}$ with $x\in F$. The
topological Markov shifts $X_T^+$ and $X_T$ and admissible words are those of [](#sec-subshifts-of-finite-type). Every set $A$ that serves
as an alphabet carries the discrete uniformity ({prf:ref}`ex-uniformities`(1)), and $A^M$ carries the product uniformity, whose topology is
the product topology of {prf:ref}`def-full-shift` ({prf:ref}`prop-initial-uniformity`(2)). The entropies $h(T,F)$ and $h^-(T,F)$, with upper
and with lower limits, and the numbers $\mathrm{cov}_n(T,F,U)$ and $\mathrm{net}_n(T,F,U)$ are those of [](#sec-topological-entropy). For a
subshift $X$ the number $h(\sigma,X)$ is also the topological entropy of the restriction of $\sigma$ to $X$
({prf:ref}`cor-entropy-semiconjugacy`(2)). We have $\mathbb{N}=\{0,1,2,\dots\}$, $\log0=-\infty$, and $\log\infty=+\infty$, and $|E|=\infty$
for an infinite set $E$. The upper growth rate of a sequence $(a_n)_{n\geq1}$ in $[0,\infty]$ is the upper limit of the numbers
$\frac1n\log a_n$. If it is a limit, then it is called the growth rate. The index set of a matrix is finite and not empty. The eigenvalues
of a real matrix are its eigenvalues in $\mathbb{C}$. A matrix is nonnegative if its entries are nonnegative real numbers
({prf:ref}`def-matrix-digraph`).

(sec-agreement-of-configurations)=
## Agreement on finite sets of positions

Two configurations over a discrete alphabet are close to each other if they are equal on a large finite set of positions. The relations that
say this are equivalence relations, and their dynamical entourages for a shift map are relations of the same kind. So the entropy of a shift
map can be found by counting patterns.

:::{prf:definition} Agreement on a set of positions
:label: def-agreement-relation

Let $I$ and $A$ be sets, let $A^I$ be the set of all maps from $I$ to $A$, and let $S\subseteq I$. Two elements $x$ and $y$ of $A^I$ *agree*
on $S$ if $x(i)=y(i)$ for all $i\in S$. The relation of agreement on $S$ is

$$
E_S=\{(x,y)\in A^I\times A^I:x(i)=y(i)\text{ for all }i\in S\}.
$$
:::

:::{prf:proposition} Agreement and restrictions
:label: prop-agreement-relations

Let $I$ and $A$ be sets, and let $S,S'\subseteq I$.

1. The relation $E_S$ is an equivalence relation on $A^I$, and $E_{S\cup S'}=E_S\cap E_{S'}$. If $S\subseteq S'$, then
   $E_{S'}\subseteq E_S$.
1. If $A$ is not empty, then the map $x\mapsto x|_S$ induces a bijection from the set of the classes of $E_S$ onto the set of all maps from
   $S$ to $A$.
:::

:::{prf:proof}
(1) This is clear from the definition.

(2) The restrictions of $x$ and $y$ to $S$ are equal if and only if $(x,y)\in E_S$. Every map $w\colon S\to A$ is the restriction of an
element of $A^I$, for example of one that is constant on $I\setminus S$.
:::

:::{prf:proposition} Agreement and the product uniformity
:label: prop-agreement-and-product-uniformity

Let $(A_i)_{i\in I}$ be a family of sets that carry the discrete uniformity, and let $P=\prod_{i\in I}A_i$. For $S\subseteq I$ let $E_S$ be
the set of all $(x,y)\in P\times P$ with $x_i=y_i$ for all $i\in S$. The relations $E_S$ with a finite set $S\subseteq I$ form a fundamental
system of entourages of the product uniformity of $P$. If all sets $A_i$ are equal to $A$, then $P=A^I$, and $E_S$ is the relation of
agreement on $S$.
:::

:::{prf:proof}
For $i\in I$ the diagonal $\Delta_i$ of $A_i\times A_i$ is an entourage of $A_i$, and every entourage of $A_i$ contains it. For
$V\subseteq A_i\times A_i$ let $V^{(i)}$ be the set of all $(x,y)\in P\times P$ with $(x_i,y_i)\in V$. The finite intersections of the sets
$V^{(i)}$ with $i\in I$ and $\Delta_i\subseteq V\subseteq A_i\times A_i$ form a fundamental system of entourages of $P$. If $S$ is finite,
then $E_S$ is the intersection of the sets $\Delta_i^{(i)}$ with $i\in S$, and so it is an entourage. Conversely every finite intersection
of sets $V^{(i)}$ with $V\supseteq\Delta_i$ contains $E_S$, where $S$ is the finite set of the indices $i$ that occur. The last claim is
clear.
:::

:::{prf:proposition} Agreement and shift maps
:label: prop-agreement-and-shift-maps

Let $M$ be a monoid, let $A$ be a set, and let $g\in M$, $S\subseteq M$, and $n\in\mathbb{N}$. The dynamical entourage of the shift map
$\sigma_g$ of $A^M$, of the relation $E_S$, and of $n$ is

$$
(E_S)^{\sigma_g}_n=E_{S_n}\qquad\text{with}\qquad S_n=\bigcup_{0\leq k<n}g^kS .
$$
:::

:::{prf:proof}
By {prf:ref}`prop-powers-of-shift-maps`(1) we have $((\sigma_g)^kx)(h)=x(g^kh)$ for $k\in\mathbb{N}$ and $h\in M$. So a pair $(x,y)$ belongs
to the left-hand side if and only if $x(g^kh)=y(g^kh)$ for $0\leq k<n$ and all $h\in S$.
:::

For sequences, for $g=1$, and for $S=\{0\}$ this gives $S_n=\{0,1,\dots,n-1\}$. So two sequences are $(E_{\{0\}})^\sigma_n$-close if and
only if they have the same letters at the positions $0,\dots,n-1$. For an interval $S=\{a,a+1,\dots,a+c-1\}$ of $c\geq1$ positions and for
$n\geq1$ we get $S_n=\{a,a+1,\dots,a+n+c-2\}$, an interval of $n+c-1$ positions.

:::{prf:proposition} Covers, nets, and numbers of patterns
:label: prop-covers-and-numbers-of-patterns

Let $M$ be a monoid, let $A$ be a set, let $g\in M$ and $n\in\mathbb{N}$, let $S\subseteq M$ be finite, and let
$S_n=\bigcup_{0\leq k<n}g^kS$. For every set $F\subseteq A^M$

$$
\mathrm{cov}_n(\sigma_g,F,E_S)=\mathrm{net}_n(\sigma_g,F,E_S)=|L_{S_n}(F)|\in\mathbb{N}\cup\{\infty\}.
$$

In particular $\mathrm{cov}_n(\sigma,F,E_{\{0\}})=|W_n(F)|$ for every set $F$ of one-sided or of two-sided sequences.
:::

:::{prf:proof}
By {prf:ref}`prop-agreement-and-shift-maps` and {prf:ref}`prop-agreement-relations`(1) the dynamical entourage is the equivalence relation
$E_{S_n}$. Two elements of $F$ belong to the same class if and only if they have the same restriction to $S_n$. So $|L_{S_n}(F)|$ is the
number of the classes that meet $F$. A set is a dynamical cover of $F$ if and only if it contains an element of every class that meets $F$.
A subset of $F$ is a dynamical net if and only if its elements belong to different classes. So the least number of elements of a finite
dynamical cover and the supremum of the numbers of elements of the finite dynamical nets are both equal to the number of these classes. The
last claim is the case $g=1$ and $S=\{0\}$.
:::

If $A$ is infinite, then $\mathrm{cov}_n(\sigma,A^{\mathbb{N}},E_{\{0\}})=\infty$ for all $n\geq1$, and so
$h(\sigma,A^{\mathbb{N}})=+\infty$. The same holds for two-sided sequences. In the statements that follow the alphabets are finite.

(sec-entropy-and-numbers-of-words)=
## Entropy and numbers of words

For one-sided sequences over a finite alphabet the upper growth rate of the numbers of covers is the same for all sets of positions
$\{0,\dots,c-1\}$ with $c\geq1$. So the entropy is the upper growth rate for one position, and this is the upper growth rate of the number
of words.

:::{prf:theorem} Entropy and numbers of words
:label: thm-entropy-and-numbers-of-words

Let $A$ be a finite set, and let $F\subseteq A^{\mathbb{N}}$. The topological entropy of the shift on $F$ is

$$
h(\sigma,F)=\limsup_{n\to\infty}\frac1n\log|W_n(F)| .
$$
:::

:::{prf:proof}
For $c\geq1$ let $V_c=E_{\{0,\dots,c-1\}}$. Every finite subset of $\mathbb{N}$ is contained in $\{0,\dots,c-1\}$ for some $c\geq1$. So the
relations $V_c$ form a fundamental system of entourages of $A^{\mathbb{N}}$ by {prf:ref}`prop-agreement-relations`(1) and
{prf:ref}`prop-agreement-and-product-uniformity`. By {prf:ref}`prop-covers-and-numbers-of-patterns` we have
$\mathrm{cov}_n(\sigma,F,V_c)=|W_{n+c-1}(F)|$ for $n\geq1$. The numbers $|W_n(F)|$ do not decrease if $n$ increases
({prf:ref}`prop-number-of-patterns`). By {prf:ref}`lem-growth-rates-along-sequences`, applied to these numbers and to $m_n=n+c-1$, the cover
entropy $h_{\mathrm{cov}}(\sigma,F,V_c)$ is equal to the right-hand side of the claim. So this holds for every $c\geq1$, and $h(\sigma,F)$
is the supremum of these equal numbers by {prf:ref}`prop-entropy-basic`(4).
:::

The set $F$ need not be closed, and the shift need not map $F$ into itself. The formula holds also for an infinite set $A$, if the value
$\infty$ is allowed for $|W_n(F)|$: {prf:ref}`prop-covers-and-numbers-of-patterns` does not need a finite alphabet, and the numbers
$|W_n(F)|$ do not decrease, because every word of length $n$ of $F$ consists of the first $n$ letters of a word of length $n+1$ of $F$.

For the entropy with lower limits and for two-sided sequences there are corresponding formulas. A two-sided sequence can be replaced by its
part from the coordinate $0$ on, because a finite set of positions contains only finitely many negative ones, and the letters there change
the number of patterns only by a bounded factor.

:::{prf:proposition} Lower limits and two-sided sequences
:label: prop-entropy-of-two-sided-sequences

Let $A$ be a finite set.

1. For every $F\subseteq A^{\mathbb{N}}$ we have $h^-(\sigma,F)=\liminf_{n\to\infty}\frac1n\log|W_n(F)|$.
1. Let $F\subseteq A^{\mathbb{Z}}$, and let $\rho_0(F)\subseteq A^{\mathbb{N}}$ be the set of the sequences $(x_n)_{n\in\mathbb{N}}$ with
   $x\in F$. Then $W_n(\rho_0(F))=W_n(F)$ for all $n\in\mathbb{N}$, $h(\sigma,F)=h(\sigma,\rho_0(F))$, and
   $h^-(\sigma,F)=h^-(\sigma,\rho_0(F))$.
:::

:::{prf:proof}
(1) The proof of {prf:ref}`thm-entropy-and-numbers-of-words` applies with lower limits in place of upper limits.

(2) The words of length $n$ of $F$ and of $\rho_0(F)$ are the words $x_0\cdots x_{n-1}$ with $x\in F$. If $F$ is empty, then all entropies
are $-\infty$ ({prf:ref}`prop-entropy-basic`(1)). So let $F$ be nonempty. Then $|A|\geq1$. For $c\in\mathbb{N}$ let $S=\{-c,\dots,c\}$. By
{prf:ref}`prop-covers-and-numbers-of-patterns` we have $\mathrm{cov}_n(\sigma,F,E_S)=|L_{S_n}(F)|$ for $n\geq1$, where
$S_n=\{-c,\dots,n+c-1\}$. An element of $L_{S_n}(F)$ is determined by its restriction to $\{0,\dots,n+c-1\}$, which is an element of
$W_{n+c}(F)$, and by its $c$ letters at the negative positions. So

$$
|W_{n+c}(F)|\leq\mathrm{cov}_n(\sigma,F,E_S)\leq|A|^c\,|W_{n+c}(F)| .
$$

Since $\frac1n\log|A|^c\to0$, {prf:ref}`lem-growth-rates-along-sequences` with $m_n=n+c$ shows that the upper and the lower limit of
$\frac1n\log\mathrm{cov}_n(\sigma,F,E_S)$ are those of $\frac1n\log|W_n(F)|$. By {prf:ref}`prop-agreement-relations`(1) and
{prf:ref}`prop-agreement-and-product-uniformity` the relations $E_S$ with $c\in\mathbb{N}$ form a fundamental system of entourages of
$A^{\mathbb{Z}}$. So by {prf:ref}`prop-entropy-basic`(4) $h(\sigma,F)$ is the upper limit and $h^-(\sigma,F)$ is the lower limit of
$\frac1n\log|W_n(F)|$. The same holds for $\rho_0(F)$ by {prf:ref}`thm-entropy-and-numbers-of-words` and by (1).
:::

So the formula of {prf:ref}`thm-entropy-and-numbers-of-words` holds also for every set $F\subseteq A^{\mathbb{Z}}$. Here the alphabet has to
be finite. Let $A$ be infinite, let $a\in A$, and let $F$ be the set of all $x\in A^{\mathbb{Z}}$ with $x_n=a$ for all $n\geq0$. Then
$\sigma(F)\subseteq F$ and $|W_n(F)|=1$ for all $n$, but $\mathrm{cov}_n(\sigma,F,E_{\{-1\}})=\infty$ for $n\geq1$ by
{prf:ref}`prop-covers-and-numbers-of-patterns`, and so $h(\sigma,F)=+\infty$.

Let $A$ be finite again. A two-sided subshift $X\subseteq A^{\mathbb{Z}}$ and the one-sided subshift $\rho_0(X)$ that belongs to it by
{prf:ref}`thm-one-sided-and-two-sided-subshifts` have the same entropy. If the shift maps a set of sequences into itself, then every part of
a word of the set is again a word of the set. This turns the upper limit into a limit.

:::{prf:theorem} Entropy of subshifts
:label: thm-entropy-of-subshifts

Let $A$ be a finite set, and let $X$ be a subset of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$ with $\sigma(X)\subseteq X$, for example a
subshift. The sequence $\bigl(\frac1n\log|W_n(X)|\bigr)_{n\geq1}$ converges in $[-\infty,+\infty)$, and

$$
h(\sigma,X)=h^-(\sigma,X)=\lim_{n\to\infty}\frac1n\log|W_n(X)|=\inf_{n\geq1}\frac1n\log|W_n(X)| .
$$

If $X\neq\emptyset$, then $0\leq h(\sigma,X)\leq\log|A|$. If $X=\emptyset$, then $h(\sigma,X)=-\infty$.
:::

:::{prf:proof}
By {prf:ref}`thm-entropy-and-numbers-of-words` and {prf:ref}`prop-entropy-of-two-sided-sequences` the entropies $h(\sigma,X)$ and
$h^-(\sigma,X)$ are the upper and the lower limit of the numbers $\frac1n\log|W_n(X)|$. If $X$ is empty, then all these numbers are
$-\infty$. Let $X$ be nonempty, and let $m,n\geq1$. For $x\in X$ the word $x_0\cdots x_{m+n-1}$ consists of the word $x_0\cdots x_{m-1}$ and
of the first $n$ letters of $\sigma^mx$, and $\sigma^mx\in X$. So $|W_{m+n}(X)|\leq|W_m(X)|\cdot|W_n(X)|$. By {prf:ref}`lem-fekete` the
numbers $|W_n(X)|^{1/n}$ converge to their infimum. This infimum is at least $1$, because $X$ is nonempty, and it is at most
$|W_1(X)|\leq|A|$. Take logarithms.
:::

In other words, $|W_n(X)|\geq e^{n\,h(\sigma,X)}$ for every $n\geq1$, and $h(\sigma,X)$ is the largest number with this property. The
condition $\sigma(X)\subseteq X$ is needed for the convergence: in {prf:ref}`ex-products-of-sets-that-are-not-invariant` there is a set of
sequences of zeros and ones on which the shift has the entropy $\log2$, while the entropy with lower limits is $0$.

:::{prf:corollary} Entropy of proper subshifts
:label: cor-entropy-of-proper-subshifts

Let $A$ be a finite set, let $M$ be $\mathbb{N}$ or $\mathbb{Z}$, and let $X\subseteq A^M$ be a subshift with $X\neq A^M$. Then
$h(\sigma,X)<\log|A|$.
:::

:::{prf:proof}
Since $A^M$ has a proper subset, it is not empty, and $|A|\geq1$. By {prf:ref}`thm-languages-of-sequences`(1) there is a word over $A$ that
does not belong to $W(X)$, because otherwise $X$ would contain every sequence. If this word is empty, then $X=\emptyset$ and
$h(\sigma,X)=-\infty$. Otherwise let $m\geq1$ be its length. By {prf:ref}`thm-entropy-of-subshifts`

$$
h(\sigma,X)\leq\frac1m\log|W_m(X)|\leq\frac1m\log\bigl(|A|^m-1\bigr)<\log|A| .
$$
:::

The corollary fails for sets that are mapped into themselves by the shift but are not closed. The set of the periodic points of the shift of
$A^{\mathbb{N}}$ is an example if $A$ has at least two letters. It is different from $A^{\mathbb{N}}$, but it contains the periodic sequence
$www\cdots$ for every word $w$ of positive length, and so it has the entropy $\log|A|$ by {prf:ref}`thm-entropy-of-subshifts`.

:::{prf:theorem} Entropy of full shifts
:label: thm-entropy-of-full-shifts

Let $A$ be a finite set. Then

$$
h(\sigma,A^{\mathbb{N}})=h^-(\sigma,A^{\mathbb{N}})=\log|A|\qquad\text{and}\qquad
h(\sigma,A^{\mathbb{Z}})=h^-(\sigma,A^{\mathbb{Z}})=\log|A| .
$$
:::

:::{prf:proof}
If $A$ is empty, then both spaces are empty, and the entropies are $-\infty=\log0$ by {prf:ref}`thm-entropy-of-subshifts`. Otherwise every
word over $A$ is a word of both spaces. So $\frac1n\log|W_n(A^{\mathbb{N}})|=\frac1n\log|A|^n=\log|A|$ for all $n\geq1$, and the same holds
for $A^{\mathbb{Z}}$. The claim follows from {prf:ref}`thm-entropy-of-subshifts`.
:::

This has a consequence for maps between full shifts. Let $A$ and $B$ be finite sets with $|B|<|A|$. Then there is no continuous surjective
map $\varphi\colon B^{\mathbb{N}}\to A^{\mathbb{N}}$ with $\varphi\circ\sigma=\sigma\circ\varphi$. Since $B^{\mathbb{N}}$ is compact
({prf:ref}`thm-tychonoff`), such a map would be uniformly continuous by the Heine–Cantor theorem ({prf:ref}`thm-heine-cantor`(1)), and
{prf:ref}`cor-entropy-semiconjugacy`(1) would give $\log|A|\leq\log|B|$. The same holds for two-sided sequences.

If $\mathbb{Z}$ is replaced by an arbitrary group, then every element of the group gives a shift map. Its entropy on the full shift depends
only on the number of letters and on the subgroup that the element generates.

:::{prf:proposition} Shift maps over groups
:label: prop-entropy-of-shift-maps-of-groups

Let $\Gamma$ be a group, let $g\in\Gamma$, and let $A$ be a finite nonempty set. If $g$ has infinite order, then

$$
h(\sigma_g,A^\Gamma)=[\Gamma:\langle g\rangle]\,\log|A| ,
$$

where $[\Gamma:\langle g\rangle]\in\mathbb{N}\cup\{\infty\}$ is the index of the subgroup generated by $g$, and $\infty\cdot0=0$. If $g$ has
finite order, then $h(\sigma_g,A^\Gamma)=0$.
:::

:::{prf:proof}
Let $S\subseteq\Gamma$ be finite and nonempty, and let $S_n=\bigcup_{0\leq k<n}g^kS$. By {prf:ref}`prop-covers-and-numbers-of-patterns` and
{prf:ref}`prop-agreement-relations`(2) we have $\mathrm{cov}_n(\sigma_g,A^\Gamma,E_S)=|A|^{|S_n|}$, and so
$h_{\mathrm{cov}}(\sigma_g,A^\Gamma,E_S)=\log|A|\cdot\limsup_n\frac{|S_n|}n$. By {prf:ref}`prop-agreement-relations`(1),
{prf:ref}`prop-agreement-and-product-uniformity`, and {prf:ref}`prop-entropy-basic`(4) the entropy is the supremum of these numbers over all
finite nonempty sets $S$.

Let $g$ have finite order $m$. Then $|S_n|\leq m|S|$ for all $n$, and all these numbers are $0$.

Let $g$ have infinite order, and let $r$ be the number of the cosets $\langle g\rangle h$ with $h\in\Gamma$ that meet $S$. Choose an element
$h_i\in S$ in each of these cosets, $1\leq i\leq r$. The elements $g^kh_i$ with $0\leq k<n$ and $1\leq i\leq r$ are different, and they
belong to $S_n$. So $|S_n|\geq rn$. On the other hand there is $b\in\mathbb{N}$ such that every element of $S$ has the form $g^jh_i$ with
$|j|\leq b$. So every element of $S_n$ has the form $g^jh_i$ with $-b\leq j<n+b$, and $|S_n|\leq r(n+2b)$. Hence $\frac{|S_n|}n\to r$. If
$S$ runs through the finite nonempty subsets of $\Gamma$, then $r$ takes all values $r\geq1$ that are at most the number of all cosets
$\langle g\rangle h$, which is the index of $\langle g\rangle$.
:::

For $\Gamma=\mathbb{Z}$ and $g=1$ the index is $1$, and we get {prf:ref}`thm-entropy-of-full-shifts` again. If $\Gamma=\mathbb{Z}^2$ and
$|A|\geq2$, then every shift map $\sigma_g$ with $g\neq0$ has infinite entropy.

(sec-growth-of-nonnegative-matrices)=
## Powers of nonnegative matrices

The number of the admissible words with $n+1$ letters of a transition matrix $T$ is the sum of the entries of $T^n$
({prf:ref}`cor-number-of-admissible-words`). For every nonnegative matrix the exponential growth rate of these sums is the logarithm of the
largest absolute value of an eigenvalue.

:::{prf:definition} Spectral radius of a matrix
:label: def-spectral-radius-of-a-matrix

Let $I$ be a finite nonempty set, and let $T$ be a complex matrix with rows and columns indexed by $I$. The *spectral radius* $r(T)$ of $T$
is the largest absolute value of an eigenvalue of $T$ in $\mathbb{C}$.
:::

The maximum exists. The eigenvalues are the zeros of the characteristic polynomial, whose degree is $|I|\geq1$, and so there are only
finitely many of them, and at least one ({prf:ref}`thm-eigenvalues-as-zeros`). We have $r(T)=0$ if and only if $T$ is nilpotent
({prf:ref}`prop-nilpotent-endomorphisms`). The number $r(T)$ is also the spectral radius of $T$ in the algebra of all complex matrices with
the index set $I$, in the sense of {prf:ref}`def-spectrum`, for every norm that makes it a Banach algebra, because $\lambda1-T$ is not
invertible if and only if $\lambda$ is an eigenvalue of $T$ ({prf:ref}`thm-eigenvalues-as-zeros`(1)).

:::{prf:theorem} Growth of the powers of a nonnegative matrix
:label: thm-growth-of-powers-of-nonnegative-matrices

Let $I$ be a finite nonempty set, let $T$ be a nonnegative matrix with rows and columns indexed by $I$, and for $n\in\mathbb{N}$ let
$s_n=\sum_{a,b\in I}(T^n)_{ab}$ be the sum of the entries of $T^n$. Then

$$
\lim_{n\to\infty}\frac1n\log s_n=\log r(T) .
$$
:::

:::{prf:proof}
For a complex matrix $B$ with rows and columns indexed by $I$ let $\|B\|=\sum_{a,b}|B_{ab}|$. This is a norm, and

$$
\|BC\|\leq\sum_{a,b,c}|B_{ac}|\,|C_{cb}|\leq\sum_{a,c}|B_{ac}|\cdot\sum_{c',b}|C_{c'b}|=\|B\|\,\|C\| .
$$

The space of these matrices has finite dimension, and so it is complete ({prf:ref}`thm-finite-dimensional-norms`). Hence it is a Banach
algebra with a unit. The matrix $\lambda1-T$ with $\lambda\in\mathbb{C}$ is invertible if and only if $\lambda$ is not an eigenvalue of $T$
({prf:ref}`thm-eigenvalues-as-zeros`(1)). So $r(T)$ is the spectral radius of $T$ in the sense of {prf:ref}`def-spectrum`, and
$\|T^n\|^{1/n}\to r(T)$ by {prf:ref}`prop-spectral-radius`. The entries of $T^n$ are nonnegative, and so $\|T^n\|=s_n$. Take logarithms.
:::

The spectral radius of a real matrix need not be an eigenvalue: for the matrix $(-1)$ with one row it is $1$. For a nonnegative matrix it is
an eigenvalue, and there is an eigenvector without negative entries.

:::{prf:theorem} Perron–Frobenius theorem for nonnegative matrices
:label: thm-perron-frobenius-nonnegative

Let $I$ be a finite nonempty set, and let $T$ be a nonnegative matrix with rows and columns indexed by $I$. Then $r(T)$ is an eigenvalue of
$T$, and $T$ has an eigenvector $v\in\mathbb{R}^I$ for $r(T)$ whose entries are all nonnegative. In particular $r(T)$ is the largest real
eigenvalue of $T$.
:::

:::{prf:proof}
The eigenvector will be a limit of multiples of the vectors $(t1-T)^{-1}u$, where $u$ is the vector whose entries are all $1$ and where the
real number $t$ decreases to $r(T)$. The inverse matrix is a power series in $T$ with positive coefficients, and so its entries are
nonnegative.

Let $r=r(T)$, and let $s_n$ be the sum of the entries of $T^n$. Let $z\in\mathbb{C}$ with $|z|>r$, and choose $q$ with $r<q<|z|$. By
{prf:ref}`thm-growth-of-powers-of-nonnegative-matrices` we have $s_n\leq q^n$ for all large $n$, and no entry of $T^n$ is larger than $s_n$.
So the series

$$
R(z)=\sum_{n\in\mathbb{N}}z^{-n-1}T^n
$$

converges absolutely in every entry, and $R(z)(z1-T)=1$. For real numbers $t>r$ the entries of $R(t)$ are nonnegative. Let $m(t)$ be their
sum. It is positive, because $R(t)$ is invertible. For all $z$ with $|z|>r$ and $a,b\in I$ we have $|R(z)_{ab}|\leq R(|z|)_{ab}$.

We show that $m(t)\geq\frac1{t-r}$ for $t>r$. Let $\lambda$ be an eigenvalue of $T$ with $|\lambda|=r$, and let $w\in\mathbb{C}^I$ be an
eigenvector for $\lambda$. Let $z=\frac{t\lambda}r$ if $r>0$, and let $z=t$ if $r=0$. In both cases $|z|=t$ and $|z-\lambda|=t-r$. Since
$(z1-T)w=(z-\lambda)w$, we get $w=(z-\lambda)R(z)w$. Let $w_a$ be an entry of $w$ with the largest absolute value. Then

$$
|w_a|\leq(t-r)\sum_{b\in I}|R(z)_{ab}|\,|w_b|\leq(t-r)\sum_{b\in I}R(t)_{ab}\,|w_a|\leq(t-r)\,m(t)\,|w_a| ,
$$

and $w_a\neq0$.

For $t>r$ let $y(t)=\frac1{m(t)}R(t)u$. The entries of this vector are nonnegative, and their sum is $1$. Since $R(t)$ and $T$ commute,
$(t1-T)R(t)=1$, and so $t\,y(t)-T\,y(t)=\frac1{m(t)}u$. The set of the vectors in $\mathbb{R}^I$ with nonnegative entries and the sum $1$ is
closed and bounded, hence compact ({prf:ref}`thm-heine-borel`(3)). So there are numbers $t_k>r$ with $t_k\to r$ for which the vectors
$y(t_k)$ converge to a vector $v$ of this set ({prf:ref}`thm-sequentially-countably-compact`(2)). Since $\frac1{m(t_k)}\leq t_k-r\to0$, we
get $rv-Tv=0$, and $v\neq0$. No real eigenvalue is larger than the largest absolute value $r$ of an eigenvalue.
:::

An eigenvector of a nonnegative matrix whose entries are all positive can belong only to the spectral radius.

:::{prf:corollary} Positive eigenvectors
:label: cor-positive-eigenvectors

Let $I$ be a finite nonempty set, let $T$ be a nonnegative matrix with rows and columns indexed by $I$, and let $v\in\mathbb{R}^I$ be a
vector with positive entries and $\mu\in\mathbb{R}$ with $Tv=\mu v$. Then $r(T)=\mu$. In particular, if all rows of $T$ have the same sum
$\mu$, then $r(T)=\mu$.
:::

:::{prf:proof}
Let $c$ be the smallest and $C$ the largest entry of $v$, let $s$ be the sum of the entries of $v$, and let $s_n$ be the sum of the entries
of $T^n$. The entries of $Tv$ are nonnegative, and so $\mu\geq0$. The sum of the entries of $T^nv=\mu^nv$ is $\mu^ns$, and it lies between
$c\,s_n$ and $C\,s_n$. So $\frac{\mu^ns}C\leq s_n\leq\frac{\mu^ns}c$. Hence $\frac1n\log s_n\to\log\mu$, and $\mu=r(T)$ by
{prf:ref}`thm-growth-of-powers-of-nonnegative-matrices`. If all rows have the sum $\mu$, then $Tv=\mu v$ for the vector $v$ whose entries
are all $1$.
:::

By {prf:ref}`thm-perron-frobenius-nonnegative` the spectral radius $r(T)$ of a nonnegative matrix $T$ is an eigenvalue, and it has an
eigenvector with nonnegative entries. If $T$ is irreducible, then the entries of this eigenvector are positive, it is unique up to a factor,
and $r(T)$ is a simple zero of the characteristic polynomial.

:::{prf:theorem} Perron–Frobenius theorem for irreducible matrices
:label: thm-perron-frobenius-for-irreducible-matrices

Let $I$ be a finite nonempty set, and let $T$ be an irreducible nonnegative matrix with rows and columns indexed by $I$.

1. We have $r(T)>0$, and there is a vector $v\in\mathbb{R}^I$ with positive entries and $Tv=r(T)v$. Every vector $w\in\mathbb{C}^I$ with
   $Tw=r(T)w$ is a multiple of $v$.
1. If $w\in\mathbb{R}^I$ is a vector with nonnegative entries, $w\neq0$, and $Tw=\mu w$ for some $\mu\in\mathbb{R}$, then $\mu=r(T)$, and
   all entries of $w$ are positive.
1. There is a row $u$ with positive entries and $uT=r(T)u$, and it is unique up to a positive factor among the rows with positive entries
   that are eigenvectors of $T$ from the left.
1. The number $r(T)$ is a simple zero of the characteristic polynomial of $T$.
:::

:::{prf:proof}
(2) Let $j\in I$ with $w_j>0$, and let $i\in I$. By {prf:ref}`thm-irreducible-matrix-powers` there is $k\geq1$ with $(T^k)_{ij}>0$. So
$\mu^kw_i=(T^kw)_i\geq(T^k)_{ij}w_j>0$, and hence $w_i>0$. All entries of $w$ are therefore positive. By
{prf:ref}`cor-positive-eigenvectors` we have $\mu=r(T)$, and $\mu\neq0$ because $\mu^kw_i>0$.

(1) By {prf:ref}`thm-perron-frobenius-nonnegative` there is a vector $v\neq0$ with nonnegative entries and $Tv=r(T)v$. By (2) its entries
are positive, and $r(T)\neq0$. So $r(T)>0$. Let $w\in\mathbb{C}^I$ with $Tw=r(T)w$. Since $T$ and $r(T)$ are real, the real and the
imaginary part of $w$ satisfy the same equation. So we can assume that $w\in\mathbb{R}^I$. Let $t$ be the smallest of the numbers
$\frac{w_i}{v_i}$ with $i\in I$. The vector $w-tv$ has nonnegative entries, one of them is $0$, and $T(w-tv)=r(T)(w-tv)$. By (2) it is $0$,
and so $w=tv$.

(3) The transposed matrix is irreducible ({prf:ref}`prop-irreducible-matrix-transpose`(1)), and it has the same eigenvalues as $T$. So (3)
follows from (1) and (2) for the transposed matrix.

(4) Let $r=r(T)$, and let $v$ and $u$ be as in (1) and (3). Let $x\in\mathbb{C}^I$ with $(T-r)^2x=0$. By (1) there is $c\in\mathbb{C}$ with
$(T-r)x=cv$. We multiply by $u$ from the left and get $0=u(T-r)x=c\,uv$. Since $uv>0$, it follows that $c=0$, that is, $(T-r)x=0$. So the
kernels of $(T-r)^2$ and $T-r$ are equal. By induction the kernel of $(T-r)^k$ is equal to the kernel of $T-r$ for every $k\geq1$: if
$(T-r)^{k+1}x=0$, then $(T-r)^{k-1}x$ belongs to the kernel of $(T-r)^2$, and so $(T-r)^kx=0$. Hence the generalised eigenspace of $T$ for
$r$ consists of the multiples of $v$, and its dimension is $1$. This is the multiplicity of $r$ as a zero of the characteristic polynomial
({prf:ref}`prop-generalised-eigenspaces`(3)).
:::

The irreducibility cannot be omitted. For the matrix with the rows $(1,1)$ and $(0,1)$ the eigenvectors for $r(T)=1$ are the multiples of
the first unit vector, and none of them has only positive entries. Moreover $1$ is a double zero of the characteristic polynomial.

The traces of the powers of a nonnegative matrix can behave less regularly than the sums of all entries. For the matrix
$\begin{pmatrix}0&1\\1&0\end{pmatrix}$ they are $0$ for odd exponents. But their upper growth rate is the same.

:::{prf:proposition} Growth of the traces
:label: prop-growth-of-traces

Let $T$ be a nonnegative matrix with a finite nonempty index set. Then

$$
\limsup_{n\to\infty}\frac1n\log\operatorname{tr}(T^n)=\log r(T) .
$$
:::

:::{prf:proof}
Let $r=r(T)$, and let $d$ be the number of the rows of $T$. The trace of $T^n$ is at most the sum of all entries of $T^n$. So the upper
limit is at most $\log r$ by {prf:ref}`thm-growth-of-powers-of-nonnegative-matrices`. If $r=0$, then it is $-\infty=\log r$. Let $r>0$, and
suppose that the upper limit is less than $\log r$. Then there is a positive number $q<r$ with $\operatorname{tr}(T^n)\leq q^n$ for all
large $n$. So the series $f=\sum_{n\geq1}\frac{\operatorname{tr}(T^n)}n\,r^{-n}$ converges. By
{prf:ref}`lem-traces-of-powers-and-determinant` we have

$$
\exp\Bigl(\sum_{n\geq1}\frac{\operatorname{tr}(T^n)}n\,z^n\Bigr)\cdot\det(1-zT)=1
$$

in the ring of formal power series. All coefficients in the first factor are nonnegative. So we may put $z=\frac1r$ and rearrange the
series, and we get $e^f\det(1-\frac1rT)=1$. But $\det(1-\frac1rT)=r^{-d}\det(r1-T)=0$, because $r$ is an eigenvalue of $T$ by
{prf:ref}`thm-perron-frobenius-nonnegative`. This is a contradiction.
:::

(sec-entropy-of-finite-type)=
## Subshifts of finite type

The words of a topological Markov shift are admissible, and every admissible word becomes a word of the shift if a bounded number of letters
is removed at its ends. So the entropy is the growth rate of the number of admissible words, and no condition on the transition matrix is
needed.

:::{prf:theorem} Entropy of topological Markov shifts
:label: thm-entropy-of-markov-shifts

Let $A$ be a finite nonempty set, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$. Then

$$
h(\sigma,X_T^+)=h^-(\sigma,X_T^+)=h(\sigma,X_T)=h^-(\sigma,X_T)=\log r(T) .
$$
:::

:::{prf:proof}
For $n\in\mathbb{N}$ let $N_n$ be the number of the admissible words with $n+1$ letters. It is the sum of the entries of $T^n$
({prf:ref}`cor-number-of-admissible-words`), and so $\frac1n\log N_n\to\log r(T)$ by
{prf:ref}`thm-growth-of-powers-of-nonnegative-matrices`. Let $d=|A|$. By {prf:ref}`prop-halves-of-two-sided-sequences`(1) and
{prf:ref}`prop-numbers-of-words-and-admissible-words`

$$
d^{-2d}\,N_{n+2d}\leq|W_{n+1}(X_T)|\leq|W_{n+1}(X_T^+)|\leq N_n .
$$

If we take logarithms and divide by $n$, then the first and the last term converge to $\log r(T)$. So the terms in the middle do the same.
By {prf:ref}`thm-entropy-of-subshifts` their limits are $h(\sigma,X_T)=h^-(\sigma,X_T)$ and $h(\sigma,X_T^+)=h^-(\sigma,X_T^+)$, because
$X_T$ and $X_T^+$ are subshifts ({prf:ref}`prop-markov-shifts-are-subshifts`(1)) and $\frac{n+1}n\to1$.
:::

By {prf:ref}`thm-perron-frobenius-nonnegative` the number $r(T)$ is the largest real eigenvalue of $T$. If $T$ is nilpotent, then $r(T)=0$,
the shifts are empty ({prf:ref}`thm-nonempty-markov-shifts`), and both sides are $-\infty$. Otherwise the shifts are not empty, their
entropy is at least $0$, and so $r(T)\geq1$. For the matrix whose entries are all $1$ the rows have the sum $|A|$. So $r(T)=|A|$ by
{prf:ref}`cor-positive-eigenvectors`, in accordance with {prf:ref}`thm-entropy-of-full-shifts`. For an irreducible matrix $\log r(T)$ is
also the largest entropy of an invariant probability measure, and the Parry measure attains it
({prf:ref}`cor-largest-entropy-on-a-topological-markov-shift`).

A square matrix whose entries are arbitrary nonnegative integers describes a subshift of finite type as well, whose letters are the arrows
of a digraph.

:::{prf:corollary} Entropy of edge shifts
:label: cor-entropy-of-edge-shifts

Let $B$ be a square matrix of finite size whose entries are nonnegative integers. The two-sided edge shift of $B$, which consists of the
two-sided infinite paths in the digraph with $B_{ij}$ arrows from $i$ to $j$, has the topological entropy $\log r(B)$.
:::

:::{prf:proof}
Let $I$ be the index set of $B$, and let $E$ be the set of the arrows. If $B=0$, then $E$ and the edge shift are empty, and both sides are
$-\infty$. Let $B\neq0$. For $e,f\in E$ let $T_{ef}=1$ if $f$ begins where $e$ ends, and $T_{ef}=0$ otherwise. Then the edge shift is
$X_T\subseteq E^{\mathbb{Z}}$, and its entropy is $\log r(T)$ by {prf:ref}`thm-entropy-of-markov-shifts`. For $i\in I$ and $e\in E$ let
$R_{ie}=1$ if $e$ begins at $i$, let $S_{ei}=1$ if $e$ ends at $i$, and let all other entries of $R$ and $S$ be $0$. Then $(RS)_{ij}$ is the
number of the arrows from $i$ to $j$, and $(SR)_{ef}=T_{ef}$. So $RS=B$ and $SR=T$. By
{prf:ref}`prop-characteristic-polynomials-of-products` the characteristic polynomials of $B$ and $T$ differ only by a factor that is a power
of the variable. So $B$ and $T$ have the same eigenvalues different from $0$ ({prf:ref}`thm-eigenvalues-as-zeros`(1)), and $r(B)=r(T)$.
:::

The one-sided edge shift of $B$, which consists of the one-sided infinite paths, has the same entropy, by the same proof with $X_T^+$ in
place of $X_T$.

A subshift of finite type is a topological Markov shift up to a change of the alphabet. So its entropy is the logarithm of a zero of a
polynomial with integer coefficients, unless the subshift is empty.

:::{prf:corollary} Entropies of subshifts of finite type
:label: cor-entropies-of-finite-type

Let $A$ be a finite nonempty set, and let $X$ be a nonempty subshift of finite type of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$. Then
$h(\sigma,X)=\log\lambda$ for a real number $\lambda\geq1$ that is a zero of a monic polynomial with integer coefficients.
:::

:::{prf:proof}
By {prf:ref}`thm-recoding-by-blocks` there are a matrix $T$ with entries in $\{0,1\}$ and a homeomorphism of $X$ onto $X_T^+$ or $X_T$ that
commutes with the shift. Subshifts over finite alphabets are compact ({prf:ref}`prop-topology-of-subshifts`(1)). So $h(\sigma,X)=\log r(T)$
by {prf:ref}`cor-entropy-semiconjugacy`(2) and {prf:ref}`cor-topological-invariance-of-entropy` and {prf:ref}`thm-entropy-of-markov-shifts`.
Let $\lambda=r(T)$. Since $X$ is not empty, $\log\lambda\geq0$ by {prf:ref}`thm-entropy-of-subshifts`. By
{prf:ref}`thm-perron-frobenius-nonnegative` and {prf:ref}`thm-eigenvalues-as-zeros`(1) the number $\lambda$ is a zero of the characteristic
polynomial of $T$, which is monic and has integer coefficients ({prf:ref}`prop-characteristic-polynomial`(1)).
:::

A zero of a monic polynomial with integer coefficients is called an algebraic integer. There are only countably many of them. So the
entropies of all subshifts of finite type of sequences form a countable set.

A sequence $x$ with $\sigma^nx=x$ and $n\geq1$ is determined by the word $x_0x_1\cdots x_{n-1}$. So a subshift $X$ contains at most
$|W_n(X)|$ such sequences, and the upper growth rate of their number is at most the entropy ({prf:ref}`thm-entropy-of-subshifts`). For
subshifts of finite type the two numbers are equal.

:::{prf:theorem} Entropy and periodic points of subshifts of finite type
:label: thm-entropy-and-periodic-points-of-finite-type

Let $A$ be a finite nonempty set, and let $X$ be a subshift of finite type of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$. For $n\geq1$ let
$p_n$ be the number of the sequences $x\in X$ with $\sigma^nx=x$. Then

$$
\limsup_{n\to\infty}\frac1n\log p_n=h(\sigma,X) .
$$
:::

:::{prf:proof}
Let $T$ be a matrix with entries in $\{0,1\}$, and let $\varphi$ be a homeomorphism of $X$ onto $X_T^+$ or $X_T$ that commutes with the
shift ({prf:ref}`thm-recoding-by-blocks`). By {prf:ref}`prop-periodic-points`(3), applied to $\varphi$ and to $\varphi^{-1}$, and by
{prf:ref}`thm-periodic-points-and-traces` we have $p_n=\operatorname{tr}(T^n)$ for $n\geq1$. So the upper limit is $\log r(T)$ by
{prf:ref}`prop-growth-of-traces`. This is the entropy of the shift on $X_T^+$ and on $X_T$ by {prf:ref}`thm-entropy-of-markov-shifts`. The
spaces are compact ({prf:ref}`prop-topology-of-subshifts`(1)), and so it is also the entropy of the shift on $X$ by
{prf:ref}`cor-entropy-semiconjugacy`(2) and {prf:ref}`cor-topological-invariance-of-entropy`.
:::

The upper limit need not be a limit. The subshift with the two elements $\cdots0101\cdots$ and $\cdots1010\cdots$ belongs to the matrix
$\begin{pmatrix}0&1\\1&0\end{pmatrix}$. It has two periodic points of every even period and none of an odd period.

The following examples include a subshift that is not of finite type, and transition matrices with a letter that has no successor.

:::{prf:example} Golden mean shift, even shift, and other subshifts
:label: ex-entropy-of-subshifts

The rows and the columns of the matrices are indexed by $0$ and $1$ in this order.

1. For $T=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ the set $X_T$ is the golden mean shift, and
   $h(\sigma,X_T)=h(\sigma,X_T^+)=\log\frac{1+\sqrt5}2$.
1. The even shift, which is not of finite type, has the entropy $\log\frac{1+\sqrt5}2$ as well.
1. For $T=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ the set $X_T$ is infinite, and $|W_n(X_T)|=n+1$ for $n\geq1$. Here $r(T)=1$ and
   $h(\sigma,X_T)=0$.
1. For $T=\begin{pmatrix}1&1\\0&0\end{pmatrix}$, where $1$ has no successor, $X_T$ and $X_T^+$ have one element, $r(T)=1$, and the entropies
   are $0$. For $T=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ both sets are empty, $r(T)=0$, and the entropies are $-\infty$.
:::

:::{prf:proof}
(1) The golden ratio $\mu=\frac{1+\sqrt5}2$ satisfies $\mu^2=\mu+1$. So the vector $v$ with the entries $\mu$ and $1$ satisfies $Tv=\mu v$,
and $r(T)=\mu$ by {prf:ref}`cor-positive-eigenvectors`. The claim follows from {prf:ref}`ex-markov-shifts`(1) and
{prf:ref}`thm-entropy-of-markov-shifts`.

(2) By {prf:ref}`ex-even-shift` the even shift $X$ is not of finite type, and there is a continuous map $\psi$ that commutes with the shift
and maps the golden mean shift $Y$ onto $X$. It is given by $\psi(x)_n=1$ if $x_n=x_{n+1}=0$ and $\psi(x)_n=0$ otherwise. Let $x\in Y$ and
$y=\psi(x)$. If $y_n=1$, then $x_n=x_{n+1}=0$. If $y_n=0$, then $x_{n+1}=1-x_n$, because $x_n$ and $x_{n+1}$ are neither both $0$ nor both
$1$. So $x$ is determined by $y$ and by the letter $x_0$, and every $y\in X$ has at most two preimages in $Y$. The spaces $X$ and $Y$ are
compact Hausdorff spaces. So the shift has the same entropy on both of them by {prf:ref}`cor-entropy-of-factors-with-small-fibres`(1) and
{prf:ref}`cor-entropy-semiconjugacy`(2).

(3) By {prf:ref}`ex-markov-shifts`(2) the set $X_T$ is infinite. Its words of length $n$ are the words of $i$ zeros followed by $n-i$ ones
with $0\leq i\leq n$. The entropy is $\lim\frac1n\log(n+1)=0$ by {prf:ref}`thm-entropy-of-subshifts`. The matrix is triangular, and its only
eigenvalue is $1$.

(4) Both matrices are triangular. The first one has the eigenvalues $1$ and $0$, and the second one only the eigenvalue $0$. The sets $X_T$
and $X_T^+$ are described in {prf:ref}`ex-markov-shifts`(3) for the first matrix. The square of the second matrix is $0$, and so the sets
are empty for it by {prf:ref}`thm-nonempty-markov-shifts`. The entropies are given by {prf:ref}`thm-entropy-of-markov-shifts`.
:::

(sec-entropy-of-the-doubling-map)=
## The doubling map

The map $u\mapsto2u$ of the circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ deletes the first digit of a binary expansion. So the shift of the
sequences of zeros and ones describes this map. Different sequences can describe the same point, but this does not change the entropy. The
periodic points, the dense orbits, and the invariant measures of this map are the subject of [](#sec-doubling-map).

:::{prf:theorem} Entropy of the doubling map
:label: thm-entropy-of-the-doubling-map

Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ carry the metric of {prf:ref}`prop-circle-metric`. The topological entropy of the map
$D\colon\mathbb{T}\to\mathbb{T}$, $D(u)=2u$, is $\log2$.
:::

:::{prf:proof}
Let $X=\{0,1\}^{\mathbb{N}}$, let $s(x)=\sum_{n\in\mathbb{N}}x_n2^{-n-1}$ for $x\in X$, and let $\gamma(x)\in\mathbb{T}$ be the class of
$s(x)$. The map $s\colon X\to[0,1]$ is continuous and surjective ({prf:ref}`lem-binary-expansions`), and so $\gamma\colon X\to\mathbb{T}$ is
continuous and surjective ({prf:ref}`thm-circle-topology`(4)). We have $2s(x)=x_0+s(\sigma x)$, and $x_0$ is an integer. So
$D\circ\gamma=\gamma\circ\sigma$. The space $X$ is compact by Tychonoff's theorem ({prf:ref}`thm-tychonoff`), and so $\gamma$ is uniformly
continuous ({prf:ref}`thm-heine-cantor`(1)). By {prf:ref}`cor-entropy-semiconjugacy`(1) and {prf:ref}`thm-entropy-of-full-shifts` we get
$h(D,\mathbb{T})\leq h(\sigma,X)=\log2$.

Let $n\geq1$. We have $D^n(u)=u$ if and only if $(2^n-1)u=0$, and there are exactly $2^n-1$ such points $u$ by
{prf:ref}`prop-circle-torsion`(2). The map $D$ is positively expansive with the constant $\frac14$ ({prf:ref}`ex-expansive-maps`(1)). So
$h(D,\mathbb{T})\geq\limsup_{n\to\infty}\frac1n\log(2^n-1)=\log2$ by {prf:ref}`prop-periodic-points-and-entropy`.
:::

The entropy with lower limits is $h^-(D,\mathbb{T})=\log2$ as well, because $D$ maps $\mathbb{T}$ into itself
({prf:ref}`thm-entropy-inf-sup`). The map $D$ is continuous, and so it is uniformly continuous, because $\mathbb{T}$ is compact
({prf:ref}`thm-heine-cantor`(1)). So by the power rule ({prf:ref}`thm-entropy-of-iterates`(2)) the map $u\mapsto2^ku$ of $\mathbb{T}$ has
the entropy $k\log2$ for every $k\geq1$. More generally, for every integer $m\neq0$ and every $d\in\mathbb{N}$ the map $u\mapsto mu$ of the
torus $\mathbb{T}^d$ has the entropy $d\log|m|$ ({prf:ref}`ex-entropy-of-toral-endomorphisms`(2)). There the entropy is found from the
volumes of the sets of points whose orbits stay close to each other. The entropy of $D$ for the Haar measure is $\log2$ as well
({prf:ref}`ex-entropy-of-affine-circle-maps`).

% history

The growth rate of the number of words was studied before topological entropy was defined. In 1948 Shannon defined the capacity of a
discrete noiseless channel as the exponential growth rate of the number of the allowed signals of a given duration. If the channel has
finitely many states, and if the symbols that are possible in a state are the lines of a graph, then the capacity is the logarithm of the
largest real root of an equation with a determinant (Section 1 and Theorem 1, pp. 382–384 of {cite}`Shannon1948`). If every symbol has the
duration one, then the roots of this equation are the eigenvalues different from zero of the matrix of the graph. Lind writes that Shannon
was the first to compute the entropy of the topological Markov shifts whose matrix has a power with positive entries only, under the name
channel capacity (p. 283 of {cite}`Lind1984`). Parry considered in 1964 stochastic processes with finitely many states and the growth rate
of the number of their words of positive probability, called the absolute entropy. For an intrinsic Markov chain that is transitive of order
one it is the logarithm of the greatest eigenvalue of a matrix with entries $0$ and $1$ (pp. 62–63, with Theorem 7 of {cite}`Parry1964`).
Marcus ascribes the formula for the entropy of an edge shift to Shannon and Parry, for finite digraphs in which edges enter and leave every
vertex (p. 434 and Theorem 2, p. 436 of {cite}`Marcus2023`).

Adler, Konheim, and McAndrew introduced topological entropy in 1965. One of their examples is the shift of the two-sided sequences of zeros
and ones. They find its entropy $\log2$ by means of covers by cylinders, and they remark that the entropy is $\log N$ for $N$ symbols and
infinite if the finite alphabet is replaced by an infinite compact Hausdorff space (Example 3 and Remark, pp. 315–316 of
{cite}`AdlerKonheimMcAndrew1965`). In 1966 Parry defined the absolute entropy of a compact set of one-sided sequences that the shift maps
onto itself, over a finite alphabet with at least two letters, as the growth rate of the number of its words, and remarked without a proof
that it is equal to the topological entropy (footnote on p. 368, and pp. 369 and 371 of {cite}`Parry1966`). Walters's book proves this
equality for closed sets of two-sided sequences that the shift maps onto themselves. It proves the formula for the entropy of a two-sided
topological Markov shift for irreducible matrices, where the sum of the absolute values of the entries is used as a norm and the spectral
radius formula is applied, as on this page. It adds that irreducibility is not needed and that the results hold also for one-sided sequences
(Theorems 7.12 and 7.13 and the remarks after them, pp. 177–178 of {cite}`Walters1982`). {prf:ref}`thm-entropy-and-numbers-of-words`, for
arbitrary sets of one-sided sequences, has the form that it has in Tau Ceti.

Perron proved in 1907 that a matrix with positive entries has a positive eigenvalue that is a simple root of the characteristic equation and
exceeds the absolute values of all other roots. In the proof this eigenvalue is the limit of the quotients of corresponding entries of two
successive powers of the matrix. Perron added that the theorem remains true for matrices with nonnegative entries that have a power with
positive entries only (pp. 261–262 of {cite}`Perron1907`). Frobenius gave a proof without such limits in 1908. The paper adds that
considerations of continuity extend the results, with modifications, to matrices with nonnegative entries, and that the greatest root of
such a matrix is real and not negative (§ 1, p. 471, and § 4, p. 475 of {cite}`Frobenius1908`). It also shows that the greatest root of a
matrix with positive entries lies between the least and the greatest sum of a row (p. 476 of {cite}`Frobenius1908`); for equal sums this is
a case of {prf:ref}`cor-positive-eigenvectors`.

A second paper of Frobenius, of 1909, proves that no root of a complex matrix is greater in absolute value than the greatest real root of
the matrix of the absolute values of its entries. So no root of a matrix with nonnegative entries is greater in absolute value than its
greatest real root (§ 5, pp. 515–516 of {cite}`Frobenius1909`). The paper also shows that the greatest root of a matrix with positive
entries is the only root that has an eigenvector whose entries are nonnegative (§ 5, p. 514 of {cite}`Frobenius1909`). The entries of such
an eigenvector are positive, and so this is a case of {prf:ref}`cor-positive-eigenvectors` as well. A paper of Frobenius of 1912 shows that
the equations for an eigenvector that belongs to the greatest root of a matrix with nonnegative entries have a solution whose entries are
nonnegative and not all zero (§ 1, pp. 457–458 of {cite}`Frobenius1912`). The same paper defines when a matrix is decomposable, and it
studies the matrices with nonnegative entries that are not, that is, the irreducible ones (there also the matrix $(0)$ with one row) (§ 2,
p. 458 of {cite}`Frobenius1912`). For an irreducible matrix the greatest root is a simple root of the characteristic equation (§ 4, p. 460
of {cite}`Frobenius1912`), it has, up to a factor, only one eigenvector on either side, whose entries can be taken positive, and no other
root has an eigenvector whose entries are all nonnegative (§ 7, pp. 464–465 of {cite}`Frobenius1912`). This is
{prf:ref}`thm-perron-frobenius-for-irreducible-matrices`. In Walters's book {prf:ref}`thm-perron-frobenius-nonnegative` is a part of the
Perron–Frobenius theorem, which also says that for an irreducible matrix the greatest eigenvalue is simple and has eigenvectors with
positive entries on both sides (Theorem 0.16, p. 16 of {cite}`Walters1982`).

Marcus's survey of symbolic dynamics treats subshifts of two-sided sequences over finite alphabets. It defines their entropy by the number
of words, and gives the entropies of the golden mean shift and of the even shift (pp. 435–436 of {cite}`Marcus2023`). It states that the
entropy of a subshift of finite type, and more generally of the image of such a subshift under a continuous map that commutes with the
shift, is the upper growth rate of the number of its periodic points, and it mentions that for other subshifts this growth rate can be
smaller than the entropy (pp. 436–437, with Theorem 4 of {cite}`Marcus2023`). The equation between the traces of the powers of a matrix and
a determinant, on which the proof of {prf:ref}`prop-growth-of-traces` rests, belongs to the zeta function of an edge shift, for which the
survey refers to a paper of 1970 by Bowen and Lanford (p. 437 of {cite}`Marcus2023`). We have not seen this paper
{cite:p}`BowenLanford1970`. The survey also states that every proper subshift of an irreducible subshift of finite type has a smaller
entropy (p. 442 of {cite}`Marcus2023`). For full shifts this is {prf:ref}`cor-entropy-of-proper-subshifts`.

Lind determined in 1984 which numbers occur in {prf:ref}`cor-entropies-of-finite-type`. A Perron number is an algebraic integer
$\lambda\geq1$ that is greater than the absolute values of all its other conjugates. The Perron numbers are the spectral radii of the
matrices with nonnegative integer entries that have a power with positive entries only (p. 283 and Theorem 1, p. 285 of {cite}`Lind1984`),
and the spectral radii of all square matrices with nonnegative integer entries are the number $0$ and the numbers $\lambda^{1/k}$ with a
Perron number $\lambda$ and an integer $k\geq1$ (Corollary, p. 292 of {cite}`Lind1984`). For arbitrary subshifts there is no such
restriction. Every positive real number is the entropy of a one-sided subshift: the logarithms of the integers $k\geq2$ belong to the full
shifts, and for every real number $\beta>1$ that is not an integer Walters's book constructs a one-sided subshift with the entropy
$\log\beta$ (pp. 178–179 of {cite}`Walters1982`).

The entropy of the doubling map is contained in a theorem of Bowen of 1971: the topological entropy of an endomorphism of a Lie group, for a
right invariant metric, is the sum of the logarithms of the absolute values greater than one of the eigenvalues of its derivative at the
identity (Corollary 16, p. 409 of {cite}`Bowen1971`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, and to Mathlib for the definition of the spectral radius and for general facts on
the entropy of a set that the map sends into itself. The entropy of shifts is in the directory `TauCeti/Dynamics/Entropy` (by the Tau Ceti
contributors): the formula for sets of one-sided sequences in `Language.lean`, the full shifts in `FullShift.lean`, one-sided topological
Markov shifts in `FiniteType.lean`, two-sided ones in `FiniteType/TwoSided.lean`, and the doubling map in `Doubling.lean`. These files use
the relations of agreement in `TauCeti/Dynamics/SymbolicDynamics/Basic.lean`, the fundamental system of entourages in
`TauCeti/Topology/UniformSpace/DiscreteUniformity.lean` (by Chris Birkbeck), and the definition of the topological entropy in Mathlib, in
the directory `Mathlib/Dynamics/TopologicalEntropy` (by Damien Thomine and Pietro Monticone). The powers of nonnegative matrices are in the
directory `TauCeti/LinearAlgebra/Matrix/PerronFrobenius`: their growth in `Growth.lean`, the Perron–Frobenius theorem for nonnegative
matrices in `Nonnegative.lean`, positive eigenvectors in `Positive.lean`, and irreducible matrices in `Irreducible.lean`. Mathlib has
irreducible and primitive matrices, but not the Perron–Frobenius theorem. The author named in the headers of `Language.lean`,
`FullShift.lean`, `FiniteType.lean`, and `Growth.lean` is Claude. The proof of the Perron–Frobenius theorem in Tau Ceti approximates a
nonnegative matrix by positive ones. The entropy of a topological Markov shift is expressed there by the spectral radius over the real
numbers, that is, by the real eigenvalues only; by {prf:ref}`thm-perron-frobenius-nonnegative` this is the same number. The golden mean
shift and matrices with a letter that has no successor or no predecessor are examples in `TauCeti/Examples/Dynamics/Entropy`, in the files
`FiniteType.lean` and `FiniteType/TwoSided.lean`. The numbers of covers for arbitrary monoids, the lower limits for sets that the shift does
not map into themselves, the entropy of arbitrary sets of two-sided sequences, the infimum formula, proper subshifts, the shift maps over
groups, the traces of the powers, edge shifts, the algebraic integers, the periodic points, and the even shift are not in these files.
