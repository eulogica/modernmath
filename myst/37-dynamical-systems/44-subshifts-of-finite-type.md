(sec-subshifts-of-finite-type)=
# Subshifts of finite type

A subshift of finite type is the set of all infinite sequences over a finite alphabet in which none of finitely many given words occurs.
After a change of the alphabet such a set consists of the infinite paths in a finite directed graph. Many of its properties can then be read
off from the matrix of this graph, a square matrix with entries $0$ and $1$.

For example, the sequences of zeros and ones in which the word $11$ does not occur belong to the matrix
$T=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, whose rows and columns are indexed by $0$ and $1$. The entry $0$ says that $1$ is never followed
by $1$. The number of the words of length $n+1$ that occur is the sum of the entries of $T^n$. It is $2,3,5,8,\dots$ for $n=0,1,2,3,\dots$.
The number of the sequences that are periodic with the period $n\geq1$ is the trace of $T^n$.

This page contains, as its main results, the theorem that a subshift over a countable monoid and a finite alphabet is of finite type if and
only if every decreasing sequence of subshifts whose intersection is the given subshift reaches it after finitely many steps
({prf:ref}`thm-finite-type-and-decreasing-sequences`); and, for the topological Markov shift of a finite square matrix with entries $0$ and
$1$, which consists of the infinite paths in the digraph of the matrix, the criteria for it to be nonempty
({prf:ref}`thm-nonempty-markov-shifts`), the number of its periodic points ({prf:ref}`thm-periodic-points-and-traces`), and its zeta
function ({prf:ref}`thm-zeta-function-of-markov-shifts`). Every subshift of finite type of sequences is a topological Markov shift up to a
change of the alphabet ({prf:ref}`thm-recoding-by-blocks`). If the matrix has no zero row and no zero column, then it is irreducible if and
only if for all nonempty open subsets $V$ and $V'$ of the topological Markov shift some power $\sigma^n$ with $n\geq0$ maps a point of $V$
into $V'$ ({prf:ref}`thm-transitive-markov-shifts`).

It also contains subshifts of finite type over a monoid and the finite windows through which they are recognised
({prf:ref}`def-subshift-of-finite-type` and {prf:ref}`prop-windows`); for sequences, the description of these subshifts by finitely many
forbidden words ({prf:ref}`prop-finite-type-and-words`); topological Markov shifts over a discrete alphabet, which are subshifts
({prf:ref}`def-topological-markov-shift` and {prf:ref}`prop-markov-shifts-are-subshifts`); the admissible words of a matrix and the question
which of them occur in a one-sided or in a two-sided sequence ({prf:ref}`prop-admissible-words`, {prf:ref}`prop-pruning`, and
{prf:ref}`prop-numbers-of-words-and-admissible-words`, {prf:ref}`lem-closing-a-cycle`, and {prf:ref}`cor-words-of-two-sided-markov-shifts`);
the composition of a two-sided sequence from two halves ({prf:ref}`prop-halves-of-two-sided-sequences`); the number of admissible words with
given ends ({prf:ref}`prop-admissible-words-with-given-ends`), with equal ends ({prf:ref}`cor-admissible-words-with-equal-ends`), and in all
({prf:ref}`cor-number-of-admissible-words`); the zeta function of a map ({prf:ref}`def-dynamical-zeta-function`); the relation between the
traces of the powers of a matrix $T$ and the determinant of $1-zT$ ({prf:ref}`lem-traces-of-powers-and-determinant`); the zeta function and
the existence of periodic points for subshifts of finite type ({prf:ref}`cor-zeta-functions-of-finite-type`); and examples: matrices with
two rows, the even shift, which is not of finite type, and the colourings of a Cayley graph ({prf:ref}`ex-markov-shifts`,
{prf:ref}`ex-even-shift`, and {prf:ref}`ex-colourings-of-cayley-graphs`).

**Conventions.** The conventions and the notation are those of [](#sec-subshifts). In particular $\mathbb{N}=\{0,1,2,\dots\}$, $\sigma_g$ is
the shift map with $(\sigma_gx)(h)=x(gh)$, $\sigma=\sigma_1$ is the shift of sequences, $L_U(X)$ is the set of the restrictions of the
elements of $X$ to $U$, $W_n(X)$ is the set of the words of length $n$ of a set $X$ of sequences, $[p]$ is the cylinder of a pattern $p$,
$X_P$ is the set of all configurations in which no element of the set $P$ of patterns occurs, and $\rho_c$ sends a two-sided sequence $x$ to
the one-sided sequence $(x_{c+n})_{n\in\mathbb{N}}$. The index set of a matrix is never empty, and $1$ also denotes an identity matrix.

(sec-finite-type-over-a-monoid)=
## Finite type over a monoid

:::{prf:definition} Subshift of finite type
:label: def-subshift-of-finite-type

Let $M$ be a monoid, and let $A$ be a finite nonempty set. A subshift $X\subseteq A^M$ is *of finite type* if there is a finite set $P$ of
patterns over $M$ with letters in $A$ such that $X=X_P$. A *window* of a subshift $X\subseteq A^M$ is a finite set $U\subseteq M$ with the
following property: every $x\in A^M$ with $(\sigma_gx)|_U\in L_U(X)$ for all $g\in M$ belongs to $X$.
:::

If $U$ is a window of $X$, then one can decide whether $x$ belongs to $X$ by looking at $x$ through all translates of $U$. In this case

$$
X=\{x\in A^M:(\sigma_gx)|_U\in L_U(X)\text{ for all }g\in M\},
$$

because the elements of $X$ satisfy the condition, as $X$ is invariant.

:::{prf:proposition} Windows
:label: prop-windows

Let $M$ be a monoid, let $A$ be a finite nonempty set, and let $X\subseteq A^M$ be a subshift.

1. The following are equivalent: $X$ is of finite type; $X$ has a window; there are a finite set $U\subseteq M$ and a set $S\subseteq A^U$
   such that $X$ is the set of all $x\in A^M$ with $(\sigma_gx)|_U\in S$ for all $g\in M$.
1. Every finite subset of $M$ that contains a window of $X$ is a window of $X$. If $M$ is a group and $U$ is a window of $X$, then $hU$ is a
   window of $X$ for every $h\in M$.
1. The intersection of two subshifts of finite type over $M$ with the alphabet $A$ is of finite type.
:::

:::{prf:proof}
(1) Let $X=X_P$ with a finite set $P$ of patterns. Let $U$ be the union of their supports, and let $S$ be the set of all maps
$q\colon U\to A$ whose restriction to the support of $p$ is different from $p$ for every $p\in P$. For $x\in A^M$ and $g\in M$ we have
$(\sigma_gx)|_U\in S$ if and only if no pattern in $P$ occurs in $x$ at $g$. So the third condition holds.

Let the third condition hold for $U$ and $S$. For $x\in X$ we have $x|_U=(\sigma_1x)|_U\in S$, and so $L_U(X)\subseteq S$. Hence $U$ is a
window of $X$. Finally let $U$ be a window of $X$, and let $P$ be the set of all maps from $U$ to $A$ that do not belong to $L_U(X)$. It is
finite, because $U$ and $A$ are finite, and $X=X_P$.

(2) Let $U$ be a window, and let $U'\supseteq U$ be finite. If $(\sigma_gx)|_{U'}\in L_{U'}(X)$ for all $g\in M$, then
$(\sigma_gx)|_U\in L_U(X)$ for all $g\in M$, and so $x\in X$. Let $M$ be a group, let $h\in M$, and let $x\in A^M$ satisfy
$(\sigma_gx)|_{hU}\in L_{hU}(X)$ for all $g\in M$. For $g\in M$ there is $y\in X$ with $x(ghu)=y(hu)$ for all $u\in U$. This means that
$(\sigma_{gh}x)|_U=(\sigma_hy)|_U$, and $\sigma_hy\in X$. As $g$ runs through $M$, so does $gh$. Hence $(\sigma_kx)|_U\in L_U(X)$ for all
$k\in M$, and $x\in X$.

(3) If $X=X_P$ and $Y=X_Q$, then $X\cap Y=X_{P\cup Q}$.
:::

For sequences it does not matter whether finitely many patterns or finitely many words are forbidden.

:::{prf:proposition} Subshifts of finite type and forbidden words
:label: prop-finite-type-and-words

Let $A$ be a finite nonempty set, and let $X$ be a subshift of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$. The following are equivalent:

- (a) $X$ is of finite type;
- (b) $X=X_P$ for a finite set $P$ of words over $A$;
- (c) there is $N\geq1$ such that $\{0,\dots,N-1\}$ is a window of $X$;
- (d) there are $N\geq1$ and a set $P$ of words of length $N$ over $A$ with $X=X_P$.
:::

:::{prf:proof}
Let (a) hold. By {prf:ref}`prop-windows`(1) there is a window $U$ of $X$. For two-sided sequences all translates of $U$ are windows by
{prf:ref}`prop-windows`(2), and so we can choose $U\subseteq\mathbb{N}$. Let $N\geq1$ be such that $U\subseteq\{0,\dots,N-1\}$. By
{prf:ref}`prop-windows`(2) the larger set is a window as well. So (c) holds.

Let (c) hold, and let $P$ be the set of all words of length $N$ over $A$ that do not belong to $W_N(X)$. No word in $P$ occurs in a sequence
$x$ if and only if $(\sigma_gx)|_{\{0,\dots,N-1\}}$ belongs to $L_{\{0,\dots,N-1\}}(X)$ for every position $g$. This holds for the elements
of $X$, because $X$ is invariant, and it holds for no other sequence, because $\{0,\dots,N-1\}$ is a window. So $X=X_P$, which gives (d).

There are only finitely many words of length $N$ over $A$, and words are patterns. So (d) implies (b), and (b) implies (a).
:::

:::{prf:theorem} Finite type and decreasing sequences of subshifts
:label: thm-finite-type-and-decreasing-sequences

Let $M$ be a monoid, let $A$ be a finite nonempty set, and let $X\subseteq A^M$ be a subshift.

1. Let $X$ be of finite type. If $X_0\supseteq X_1\supseteq X_2\supseteq\cdots$ are subshifts of $A^M$ with $\bigcap_nX_n=X$, then $X_n=X$
   for some $n$.
1. Let $M$ be countable. If for all subshifts $X_0\supseteq X_1\supseteq X_2\supseteq\cdots$ of $A^M$ with $\bigcap_nX_n=X$ there is $n$
   with $X_n=X$, then $X$ is of finite type.
:::

:::{prf:proof}
(1) Let $U$ be a window of $X$ ({prf:ref}`prop-windows`(1)). The sets $L_U(X_n)$ are finite, and they decrease. So there are $m$ and a set
$E$ with $L_U(X_n)=E$ for all $n\geq m$. Let $p\in E$. For $n\geq m$ the set $X_n\cap[p]$ is not empty. It is a closed subset of the compact
space $A^M$ by {prf:ref}`prop-topology-of-subshifts`(1) and {prf:ref}`prop-occurrences-of-patterns`(1), and it decreases if $n$ increases.
By {prf:ref}`prop-compact-intersections`(2) the intersection $X\cap[p]$ of these sets is not empty, and so $p\in L_U(X)$. Hence
$L_U(X_m)=E\subseteq L_U(X)$. For $x\in X_m$ and $g\in M$ we have $\sigma_gx\in X_m$ and therefore $(\sigma_gx)|_U\in L_U(X)$. Since $U$ is
a window of $X$, it follows that $x\in X$. So $X_m=X$.

(2) There are only countably many patterns over $M$ with letters in $A$. By {prf:ref}`thm-subshifts-and-forbidden-patterns`(3) there is a
set $P$ of patterns with $X=X_P$. If $P$ is finite, then we are done. Otherwise let $p_0,p_1,\dots$ be its elements, and let $X_n$ be the
subshift with the forbidden patterns $p_0,\dots,p_n$ ({prf:ref}`prop-forbidden-patterns-define-subshifts`). Then $X_n\supseteq X_{n+1}$ and
$\bigcap_nX_n=X_P=X$. By the hypothesis $X=X_n$ for some $n$, and $X_n$ is of finite type.
:::

(sec-topological-markov-shifts)=
## Topological Markov shifts

:::{prf:definition} Topological Markov shifts and admissible words
:label: def-topological-markov-shift

Let $A$ be a nonempty discrete space, and let $T=(t_{ab})_{a,b\in A}$ be a matrix with entries in $\{0,1\}$. The *one-sided* and the
*two-sided topological Markov shift* with the *transition matrix* $T$ are the sets

$$
\begin{aligned}
X_T^+&=\{x\in A^{\mathbb{N}}:t_{x_nx_{n+1}}=1\text{ for all }n\in\mathbb{N}\},\\
X_T&=\{x\in A^{\mathbb{Z}}:t_{x_nx_{n+1}}=1\text{ for all }n\in\mathbb{Z}\}.
\end{aligned}
$$

A word $a_0a_1\cdots a_n$ over $A$ with $n\geq0$ is *admissible* for $T$ if $t_{a_ka_{k+1}}=1$ for $0\leq k<n$. If $t_{ab}=1$, then $b$ is
called a *successor* of $a$, and $a$ is called a *predecessor* of $b$.
:::

In the digraph $D(T)$ of the matrix ({prf:ref}`def-matrix-digraph`) there is an arrow $a\to b$ if and only if $t_{ab}=1$. So the admissible
words of length $n+1$ are the sequences of the vertices of the paths of length $n$ in $D(T)$, and the elements of $X_T$ are the paths that
are infinite in both directions. If $A$ is finite, then topological Markov shifts are also called topological Markov chains, vertex shifts,
or one-step shifts of finite type. Every letter has a successor if and only if no row of $T$ is zero, and every letter has a predecessor if
and only if no column is zero.

:::{prf:proposition} Topological Markov shifts are subshifts
:label: prop-markov-shifts-are-subshifts

Let $A$ be a nonempty discrete space, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$.

1. The set $X_T^+$ is a subshift of $A^{\mathbb{N}}$, and $X_T$ is a subshift of $A^{\mathbb{Z}}$. If all entries of $T$ are $1$, then they
   are the full shifts.
1. If $A$ is finite, then $X_T^+$ and $X_T$ are of finite type.
:::

:::{prf:proof}
Let $P$ be the set of the words $ab$ with $t_{ab}=0$. Then $X_T^+$ and $X_T$ are the sets of all one-sided and of all two-sided sequences in
which no element of $P$ occurs. So they are subshifts by {prf:ref}`prop-forbidden-patterns-define-subshifts`. If all entries of $T$ are $1$,
then $P$ is empty. If $A$ is finite, then $P$ is finite.
:::

The entries of a transition matrix only say whether a letter may follow another one. A nonzero square matrix $(t_{ab})$ of finite size whose
entries are arbitrary nonnegative integers describes a subshift of finite type as well. It belongs to a digraph with $t_{ab}$ arrows from
$a$ to $b$, and its alphabet is the set of these arrows. The subshift consists of the two-sided sequences of arrows in which every arrow
begins where the arrow before it ends. It is the edge shift of the matrix in {prf:ref}`def-strong-shift-equivalence`. If all entries are $0$
or $1$, then the arrows are the admissible words of length two, and an element $x$ of $X_T$ corresponds to the sequence of the words
$x_nx_{n+1}$.

(sec-admissible-words)=
## Admissible words

An admissible word satisfies the condition on neighbouring letters, but it occurs in an element of $X_T^+$ only if it can be continued
without end. This is possible if every letter has a successor. For $X_T$ one needs predecessors as well.

:::{prf:proposition} Words of one-sided topological Markov shifts
:label: prop-admissible-words

Let $A$ be a nonempty discrete space, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$.

1. Every nonempty word of $X_T^+$ is admissible.
1. If every letter has a successor, then every admissible word $a_0\cdots a_n$ has an extension $x\in X_T^+$ with $x_i=a_i$ for
   $0\leq i\leq n$. So the nonempty words of $X_T^+$ are the admissible words.
:::

:::{prf:proof}
(1) The word $x_0\cdots x_n$ is admissible for every $x\in X_T^+$. (2) Choose a successor $f(a)$ for every $a\in A$. Let $x_i=a_i$ for
$0\leq i\leq n$ and $x_{n+k}=f^k(a_n)$ for $k\geq1$. Then $x\in X_T^+$.
:::

The hypothesis in (2) cannot be omitted. For $T=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ the words $0$, $1$, and $01$ are admissible, but the
letter $1$ has no successor, and it does not occur in an element of $X_T^+$.

:::{prf:proposition} The two halves of a two-sided sequence
:label: prop-halves-of-two-sided-sequences

Let $A$ be a nonempty discrete space, let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$, and let
$T^{\mathrm T}$ be its transpose.

1. We have $\rho_c(X_T)\subseteq X_T^+$ for every $c\in\mathbb{Z}$.
1. Let $y\in X_T^+$ and $z\in X_{T^{\mathrm T}}^+$ with $y_0=z_0$. The sequence $x\in A^{\mathbb{Z}}$ with $x_n=y_n$ and $x_{-n}=z_n$ for
   $n\in\mathbb{N}$ belongs to $X_T$.
1. If every letter has a predecessor, then $\rho_c(X_T)=X_T^+$ for every $c\in\mathbb{Z}$.
:::

:::{prf:proof}
(1) is clear from the definitions. (2) For $n\geq0$ we have $t_{x_nx_{n+1}}=t_{y_ny_{n+1}}=1$. For $n<0$ let $k=-n-1\geq0$. Then
$t_{x_nx_{n+1}}$ is $t_{z_{k+1}z_k}$, which is the entry of $T^{\mathrm T}$ in the row $z_k$ and the column $z_{k+1}$, and so it is $1$.

(3) Let $y\in X_T^+$, and choose a predecessor $f(a)$ for every $a\in A$. The sequence $z$ with $z_n=f^n(y_0)$ belongs to
$X_{T^{\mathrm T}}^+$. By (2) there is $x\in X_T$ with $\rho_0(x)=y$. Since $X_T$ is invariant
({prf:ref}`prop-markov-shifts-are-subshifts`(1)), it contains $\sigma_{-c}x$, and $\rho_c(\sigma_{-c}x)=\rho_0(x)=y$.
:::

:::{prf:corollary} Words of two-sided topological Markov shifts
:label: cor-words-of-two-sided-markov-shifts

Let $A$ be a nonempty discrete space, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$. Suppose
that every letter has a successor and a predecessor. Then the nonempty words of $X_T$ are the admissible words. For every admissible word
$a_0\cdots a_n$ and every $c\in\mathbb{Z}$ there is $x\in X_T$ with $x_{c+i}=a_i$ for $0\leq i\leq n$.
:::

:::{prf:proof}
Nonempty words of $X_T$ are admissible by definition. The second statement contains the converse. For it choose $y\in X_T^+$ with $y_i=a_i$
for $0\leq i\leq n$ by {prf:ref}`prop-admissible-words`(2), and $x\in X_T$ with $\rho_c(x)=y$ by
{prf:ref}`prop-halves-of-two-sided-sequences`(3).
:::

If the alphabet is finite, then no condition on $T$ is needed: an admissible word is a word of the subshift if it can be extended far enough
in an admissible way. The reason is that a long admissible word contains a cycle.

:::{prf:lemma} Closing a cycle
:label: lem-closing-a-cycle

Let $A$ be a nonempty discrete space, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$. Let
$a_0a_1\cdots a_q$ be an admissible word with $a_p=a_q$ for some $p<q$. Then there is $x\in X_T^+$ with $x_i=a_i$ for $0\leq i\leq q$.
:::

:::{prf:proof}
Let $x$ begin with $a_0\cdots a_{p-1}$ and continue with repetitions of the word $a_pa_{p+1}\cdots a_{q-1}$. Since $a_{q-1}$ has the
successor $a_q=a_p$, all pairs of consecutive terms of $x$ are pairs of consecutive terms of $a_0\cdots a_q$. So $x\in X_T^+$, and
$x_q=a_p=a_q$.
:::

:::{prf:proposition} Words that can be extended
:label: prop-pruning

Let $A$ be a finite set with $d\geq1$ elements, let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$, and
let $n\in\mathbb{N}$.

1. Let $a_0\cdots a_m$ be an admissible word with $m\geq n+d$. Then there is $x\in X_T^+$ with $x_i=a_i$ for $0\leq i\leq n$.
1. Let $c\geq d$, and let $a_0\cdots a_{n+2c}$ be an admissible word. Then there is $x\in X_T$ with $x_i=a_{c+i}$ for $0\leq i\leq n$.
:::

:::{prf:proof}
(1) Two of the $d+1$ letters $a_n,\dots,a_{n+d}$ are equal, say $a_p=a_q$ with $n\leq p<q\leq n+d$. By {prf:ref}`lem-closing-a-cycle`,
applied to $a_0\cdots a_q$, there is $x\in X_T^+$ with $x_i=a_i$ for $0\leq i\leq q$, and $n<q$.

(2) By (1), applied to the word $a_c\cdots a_{n+2c}$ with $n+c+1$ letters, there is $y\in X_T^+$ with $y_i=a_{c+i}$ for $0\leq i\leq n$. The
word $a_ca_{c-1}\cdots a_0$ is admissible for the transpose $T^{\mathrm T}$. By (1), applied to this word and to the number $0$ in place of
$n$, there is $z\in X_{T^{\mathrm T}}^+$ with $z_0=a_c=y_0$. {prf:ref}`prop-halves-of-two-sided-sequences`(2) gives the sequence $x$.
:::

:::{prf:proposition} Numbers of words and of admissible words
:label: prop-numbers-of-words-and-admissible-words

Let $A$ be a finite set with $d\geq1$ elements, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$.
For $n\in\mathbb{N}$ let $N_n$ be the number of the admissible words with $n+1$ letters. Then

$$
\begin{aligned}
|W_{n+1}(X_T^+)|&\leq N_n,\\
N_{n+d}&\leq d^d\,|W_{n+1}(X_T^+)|,\\
N_{n+2d}&\leq d^{2d}\,|W_{n+1}(X_T)|.
\end{aligned}
$$
:::

:::{prf:proof}
The first inequality is {prf:ref}`prop-admissible-words`(1). An admissible word with $n+d+1$ letters is determined by its first $n+1$
letters and its last $d$ letters. The first ones form a word of $X_T^+$ by {prf:ref}`prop-pruning`(1), and there are $d^d$ possibilities for
the last ones. An admissible word with $n+2d+1$ letters is determined by its $n+1$ letters in the middle and by the $d$ letters on each
side. The letters in the middle form a word of $X_T$ by {prf:ref}`prop-pruning`(2) with $c=d$.
:::

By {prf:ref}`prop-halves-of-two-sided-sequences`(1) we also have $|W_{n+1}(X_T)|\leq|W_{n+1}(X_T^+)|$. So the numbers of the admissible
words and of the words of $X_T$ and $X_T^+$ grow at the same exponential rate. This rate is the topological entropy of the shift on both
sets ({prf:ref}`thm-entropy-of-markov-shifts`).

:::{prf:theorem} Nonempty topological Markov shifts
:label: thm-nonempty-markov-shifts

Let $A$ be a finite set with $d\geq1$ elements, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$.
The following are equivalent:

- (a) $X_T$ is not empty;
- (b) $X_T^+$ is not empty;
- (c) there is an admissible word with $d+1$ letters;
- (d) in the digraph $D(T)$ there is a path of positive length from some letter to itself;
- (e) $X_T$ contains a periodic point of the shift;
- (f) $T^k\neq0$ for every $k\geq1$, that is, $T$ is not nilpotent.
:::

:::{prf:proof}
(a) implies (b) by {prf:ref}`prop-halves-of-two-sided-sequences`(1), and (b) implies (c), because the first $d+1$ letters of an element of
$X_T^+$ form an admissible word. Two letters of an admissible word with $d+1$ letters are equal, and so (c) implies (d). Let
$c_0,c_1,\dots,c_k$ with $k\geq1$ and $c_k=c_0$ be the vertices of a path as in (d). The two-sided sequence $x$ with $x_m=c_r$, where $r$ is
the remainder of $m$ modulo $k$, belongs to $X_T$, and it is a periodic point of period $k$ by
{prf:ref}`prop-periodic-points-of-shift-maps`. So (d) implies (e). Clearly (e) implies (a).

Admissible words with $d+1$ letters correspond to paths of length $d$ in $D(T)$. So (c) holds if and only if $T^d\neq0$, by
{prf:ref}`thm-matrix-powers-paths`. By {prf:ref}`prop-nilpotent-endomorphisms` this is equivalent to (f).
:::

(sec-counting-in-markov-shifts)=
## Counting words and periodic points

:::{prf:proposition} Admissible words with given ends
:label: prop-admissible-words-with-given-ends

Let $A$ be a finite nonempty set, let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$, let $a,b\in A$,
and let $n\in\mathbb{N}$. The number of the admissible words $a_0\cdots a_n$ with $a_0=a$ and $a_n=b$ is the entry $(T^n)_{ab}$ of the
matrix $T^n$.
:::

:::{prf:proof}
We use induction on $n$. For $n=0$ there is one such word if $a=b$, and none otherwise. The admissible words $a_0\cdots a_{n+1}$ with
$a_0=a$ and $a_{n+1}=b$ consist of an admissible word $a_0\cdots a_n$ with $a_0=a$ and of the letter $b$, where $t_{a_nb}=1$. If the claim
holds for $n$, then their number is $\sum_{c\in A}(T^n)_{ac}t_{cb}=(T^{n+1})_{ab}$.
:::

For the walks in a graph and its adjacency matrix compare {prf:ref}`thm-adjacency-matrix-powers`.

:::{prf:corollary} Admissible words with equal ends
:label: cor-admissible-words-with-equal-ends

Let $A$ be a finite nonempty set, let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$, and let $n\geq1$.
The number of the words $a_0a_1\cdots a_{n-1}$ over $A$ for which the word $a_0a_1\cdots a_{n-1}a_0$ is admissible is
$\operatorname{tr}(T^n)$.
:::

:::{prf:proof}
By {prf:ref}`prop-admissible-words-with-given-ends` the number of these words with the first letter $a$ is $(T^n)_{aa}$. The sum over all
$a\in A$ is the trace of $T^n$.
:::

:::{prf:corollary} Number of admissible words
:label: cor-number-of-admissible-words

Let $A$ be a finite nonempty set, let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$, and let
$n\in\mathbb{N}$. The number of all admissible words with $n+1$ letters is the sum $\sum_{a,b\in A}(T^n)_{ab}$ of the entries of $T^n$.
:::

:::{prf:proof}
Take the sum over all $a,b\in A$ in {prf:ref}`prop-admissible-words-with-given-ends`.
:::

By {prf:ref}`prop-admissible-words` this is also the number of the words of length $n+1$ of $X_T^+$ if every letter has a successor, and by
{prf:ref}`cor-words-of-two-sided-markov-shifts` it is the number of those of $X_T$ if every letter has also a predecessor.

:::{prf:theorem} Periodic points and traces
:label: thm-periodic-points-and-traces

Let $A$ be a finite nonempty set, let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$, and let $n\geq1$.
The shift has exactly $\operatorname{tr}(T^n)$ periodic points of period $n$ in $X_T$, and it has the same number of them in $X_T^+$.
:::

:::{prf:proof}
By {prf:ref}`thm-periodic-sequences`(1) the periodic points of period $n$ of the full shift, one-sided or two-sided, are the sequences
$w^\infty$ for the words $w=a_0\cdots a_{n-1}$ over $A$, and $w$ is determined by $w^\infty$. The pairs of consecutive terms of $w^\infty$
are the pairs $(a_k,a_{k+1})$ with $0\leq k<n-1$ and the pair $(a_{n-1},a_0)$. So $w^\infty$ belongs to $X_T$, or to $X_T^+$, if and only if
the word $a_0\cdots a_{n-1}a_0$ is admissible. By {prf:ref}`cor-admissible-words-with-equal-ends` there are $\operatorname{tr}(T^n)$ words
$w$ with this property.
:::

The numbers of the periodic points of all periods are collected in one power series.

:::{prf:definition} Zeta function of a map
:label: def-dynamical-zeta-function

Let $f\colon X\to X$ be a map of a set into itself such that $f$ has only finitely many periodic points of period $n$ for every $n\geq1$,
and let $|\mathrm{Per}_n(f)|$ be their number. The *zeta function* of $f$ is the formal power series

$$
\zeta_f(z)=\exp\Bigl(\sum_{n\geq1}\frac{|\mathrm{Per}_n(f)|}{n}\,z^n\Bigr)
$$

with rational coefficients. Here $\exp(h)=\sum_{k\geq0}\frac{h^k}{k!}$ for a formal power series $h$ without constant term.
:::

The zeta function determines all numbers $|\mathrm{Per}_n(f)|$. It is the same for $f$ and for $\varphi\circ f\circ\varphi^{-1}$ if
$\varphi$ is a bijection of $X$ onto another set. It is a product over the periodic orbits of $f$
({prf:ref}`thm-product-formula-for-zeta-functions`).

If the numbers $|\mathrm{Per}_n(f)|$ are the traces of the powers of a matrix, then the following fact of linear algebra expresses the zeta
function by a determinant.

:::{prf:lemma} Traces of powers and a determinant
:label: lem-traces-of-powers-and-determinant

Let $K$ be a field of characteristic $0$, and let $T$ be a square matrix with entries in $K$. In the ring $K[[z]]$ of formal power series

$$
\exp\Bigl(\sum_{n\geq1}\frac{\operatorname{tr}(T^n)}{n}\,z^n\Bigr)\cdot\det(1-zT)=1,
$$

where $1-zT$ is formed with the identity matrix $1$, and where $\exp(h)=\sum_{k\geq0}\frac{h^k}{k!}$ for a formal power series $h$ without
constant term.
:::

:::{prf:proof}
The field $K$ is contained in an algebraically closed field ({prf:ref}`thm-algebraic-closure-existence`), and the equation does not change
if $K$ is replaced by this field. So we assume that $K$ is algebraically closed. By {prf:ref}`thm-triangularisable-endomorphisms` there is
an invertible matrix $P$ over $K$ such that $R=P^{-1}TP$ is upper triangular. Let $\lambda_1,\dots,\lambda_d$ be the diagonal entries of
$R$. For $n\geq1$ the matrix $R^n=P^{-1}T^nP$ is upper triangular with the diagonal entries $\lambda_1^n,\dots,\lambda_d^n$, and so
$\operatorname{tr}(T^n)=\operatorname{tr}(R^n)=\lambda_1^n+\dots+\lambda_d^n$ by {prf:ref}`prop-trace-of-a-product`. Moreover
$1-zR=P^{-1}(1-zT)P$, and so $\det(1-zT)=\det(1-zR)=(1-\lambda_1z)\cdots(1-\lambda_dz)$ by {prf:ref}`thm-determinant-product` and
{prf:ref}`prop-determinant-rules`(4).

For $\lambda\in K$ let $F_\lambda=\exp\bigl(\sum_{n\geq1}\frac{\lambda^n}nz^n\bigr)$. The derivative of $\exp(h)$ is $\exp(h)\,h'$, and so
$F_\lambda'=F_\lambda\sum_{n\geq1}\lambda^nz^{n-1}$. This gives $(1-\lambda z)F_\lambda'=\lambda F_\lambda$. Hence the derivative
$-\lambda F_\lambda+(1-\lambda z)F_\lambda'$ of $(1-\lambda z)F_\lambda$ is $0$. Since $K$ has characteristic $0$, the series
$(1-\lambda z)F_\lambda$ is equal to its constant term, which is $1$. By the binomial formula $\exp(h+k)=\exp(h)\exp(k)$ for formal power
series $h$ and $k$ without constant term. Therefore

$$
\exp\Bigl(\sum_{n\geq1}\frac{\operatorname{tr}(T^n)}{n}\,z^n\Bigr)\cdot\det(1-zT)=\prod_{i=1}^dF_{\lambda_i}\,(1-\lambda_iz)=1.
$$
:::

:::{prf:theorem} Zeta function of a topological Markov shift
:label: thm-zeta-function-of-markov-shifts

Let $A$ be a finite nonempty set, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$. The zeta
function of the shift on $X_T$, and also that of the shift on $X_T^+$, is

$$
\zeta(z)=\frac1{\det(1-zT)},
$$

where $1$ is the identity matrix. In particular the shift of the sequences over an alphabet with $d$ letters has the zeta function
$\frac1{1-dz}$.
:::

:::{prf:proof}
By {prf:ref}`thm-periodic-points-and-traces` the shift has $\operatorname{tr}(T^n)$ periodic points of period $n$ for every $n\geq1$, both
in $X_T$ and in $X_T^+$. So the formula is that of {prf:ref}`lem-traces-of-powers-and-determinant` for $K=\mathbb{Q}$. The shift of all
sequences over $d$ letters has $d^n$ periodic points of period $n$ by {prf:ref}`thm-periodic-sequences`(2). This is the trace of the $n$-th
power of the matrix with the single entry $d$, and the lemma gives $\frac1{1-dz}$.
:::

(sec-recoding-finite-type)=
## Recoding

A condition on words of a fixed length becomes a condition on two neighbouring letters if these words are taken as the letters of a new
alphabet. In this way every subshift of finite type of sequences becomes a topological Markov shift.

:::{prf:theorem} Subshifts of finite type as topological Markov shifts
:label: thm-recoding-by-blocks

Let $A$ be a finite nonempty set, and let $X$ be a subshift of finite type of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$. There are a finite
nonempty set $B$, a matrix $T$ with entries in $\{0,1\}$ and with rows and columns indexed by $B$, and a homeomorphism $\varphi$ of $X$ onto
the one-sided shift $X_T^+$ or onto the two-sided shift $X_T$, respectively, such that $\varphi\circ\sigma=\sigma\circ\varphi$.
:::

:::{prf:proof}
By {prf:ref}`prop-finite-type-and-words` the subshift $X$ has a window $\{0,\dots,N-1\}$ for some $N\geq1$. Let $S=W_N(X)$ be the set of the
words of length $N$ of $X$, and let $B=A^N$ be the set of all words of length $N$ over $A$. For $u=u_0\cdots u_{N-1}$ and
$v=v_0\cdots v_{N-1}$ in $B$ let $t_{uv}=1$ if $u,v\in S$ and $u_{i+1}=v_i$ for $0\leq i<N-1$, and let $t_{uv}=0$ otherwise. For $x\in X$
let $\varphi(x)$ be the sequence with the terms

$$
\varphi(x)_n=x_nx_{n+1}\cdots x_{n+N-1}\in B.
$$

All these words belong to $S$, because $X$ is invariant, and so $\varphi(x)$ is in $X_T^+$ or in $X_T$. It is clear that
$\varphi(\sigma x)=\sigma(\varphi(x))$.

Let $y$ be an element of $X_T^+$ or of $X_T$, and let $x_n$ be the first letter of the word $y_n$. For $0\leq i<N$ the letter with the
number $i$ of $y_n$ is the first letter of $y_{n+i}$, by the definition of $T$ and induction on $i$. So $y_n=x_nx_{n+1}\cdots x_{n+N-1}$,
and this word belongs to $S$. Hence $(\sigma_nx)|_{\{0,\dots,N-1\}}$ belongs to $L_{\{0,\dots,N-1\}}(X)$ for every position $n$, and so
$x\in X$. We get $\varphi(x)=y$, and $x$ is the only element of $X$ with this property, because $x_n$ is the first letter of $\varphi(x)_n$.
So $\varphi$ is bijective. Each term of $\varphi(x)$ depends only on finitely many terms of $x$, and each term of $\varphi^{-1}(y)$ depends
only on one term of $y$. By {prf:ref}`prop-product-continuity`(1) both maps are continuous.
:::

:::{prf:corollary} Periodic points of subshifts of finite type
:label: cor-zeta-functions-of-finite-type

Let $A$ be a finite nonempty set, and let $X$ be a subshift of finite type of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$.

1. There is a square matrix $T$ with entries in $\{0,1\}$ such that the shift has $\operatorname{tr}(T^n)$ periodic points of period $n$ in
   $X$ for every $n\geq1$. Its zeta function on $X$ is $\frac1{\det(1-zT)}$, the reciprocal of a polynomial with integer coefficients.
1. If $X$ is not empty, then $X$ contains a periodic point of the shift.
:::

:::{prf:proof}
Let $T$ and $\varphi$ be as in {prf:ref}`thm-recoding-by-blocks`. By {prf:ref}`prop-periodic-points`(3), applied to $\varphi$ and to
$\varphi^{-1}$, the map $\varphi$ sends the periodic points of period $n$ in $X$ bijectively onto those in $X_T^+$ or $X_T$. So (1) follows
from {prf:ref}`thm-periodic-points-and-traces` and {prf:ref}`thm-zeta-function-of-markov-shifts`. For (2) it is enough to show that $X_T^+$
or $X_T$ contains a periodic point if it is not empty. By {prf:ref}`thm-nonempty-markov-shifts` there is a periodic point $x$ in $X_T$ in
both cases. By {prf:ref}`prop-reading-from-a-coordinate`, {prf:ref}`prop-periodic-points`(3), and
{prf:ref}`prop-halves-of-two-sided-sequences`(1) the sequence $\rho_0(x)$ is a periodic point in $X_T^+$.
:::

(sec-transitive-markov-shifts)=
## Transitivity

A path in the digraph of $T$ leads from one letter to another one, and a forward orbit of the shift leads from one open set to another one.
If every letter has a successor and a predecessor, then all pairs of letters are joined by paths if and only if all pairs of nonempty open
sets are joined by forward orbits.

:::{prf:theorem} Transitive topological Markov shifts
:label: thm-transitive-markov-shifts

Let $A$ be a nonempty discrete space, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$. Suppose
that every letter has a successor and a predecessor. The following are equivalent:

- (a) the matrix $T$ is irreducible ({prf:ref}`def-irreducible-matrix`);
- (b) for all nonempty open sets $V,V'\subseteq X_T$ there is $n\in\mathbb{N}$ with $\sigma^n(V)\cap V'\neq\varnothing$;
- (c) for all nonempty open sets $V,V'\subseteq X_T^+$ there is $n\in\mathbb{N}$ with $\sigma^n(V)\cap V'\neq\varnothing$.

If they hold, then the periodic points of the shift are dense in $X_T$ and in $X_T^+$.
:::

:::{prf:proof}
Let (a) hold, and let $V,V'\subseteq X_T$ be nonempty and open. By {prf:ref}`prop-product-topology`(2) there are $x\in V$, $x'\in V'$, and
$k\in\mathbb{N}$ such that $V$ contains every $y\in X_T$ with $y_i=x_i$ for $|i|\leq k$, and $V'$ contains every $y\in X_T$ with $y_i=x'_i$
for $|i|\leq k$. Since $T$ is irreducible, there is a path of some length $r\geq1$ from $x_k$ to $x'_{-k}$ in $D(T)$. So there is an
admissible word

$$
x_{-k}\cdots x_k\,c_1\cdots c_{r-1}\,x'_{-k}\cdots x'_k,
$$

and by {prf:ref}`cor-words-of-two-sided-markov-shifts` there is $y\in X_T$ such that this word occurs in $y$ at $-k$. Then $y\in V$. The
letter $x'_{-k}$ stands at the position $k+r$ in $y$, so that $\sigma^{2k+r}y\in V'$. This proves (b). The proof of (c) is the same, with
the initial words $x_0\cdots x_k$ and $x'_0\cdots x'_k$ and with {prf:ref}`prop-admissible-words`(2).

Let (b) or (c) hold, and let $a,b\in A$. Choose a predecessor $b'$ of $b$. Let $V$ be the set of all $x$ in $X_T$ or in $X_T^+$ with
$x_0=a$, and let $V'$ be the set of all $x$ with $x_0=b'$ and $x_1=b$. These sets are open, and they are not empty by
{prf:ref}`cor-words-of-two-sided-markov-shifts` and {prf:ref}`prop-admissible-words`(2). So there are $n\in\mathbb{N}$ and $x\in V$ with
$\sigma^nx\in V'$. The letters $x_0,x_1,\dots,x_{n+1}$ are the vertices of a path of length $n+1\geq1$ from $a$ to $b$ in $D(T)$. Hence $T$
is irreducible.

Finally let (a) hold, let $V\subseteq X_T$ be nonempty and open, and choose $x\in V$ and $k$ as above. There is a path of some length
$r\geq1$ from $x_k$ to $x_{-k}$, with the vertices $x_k,c_1,\dots,c_{r-1},x_{-k}$. Let $y$ be the two-sided sequence of period $2k+r$ in
which the word $x_{-k}\cdots x_kc_1\cdots c_{r-1}$ occurs at $-k$. Then $y\in X_T$ and $y\in V$, and $y$ is a periodic point by
{prf:ref}`prop-periodic-points-of-shift-maps`. So the periodic points are dense in $X_T$. The map $\rho_0$ is continuous and commutes with
the shift ({prf:ref}`prop-reading-from-a-coordinate`). So it sends periodic points to periodic points by {prf:ref}`prop-periodic-points`(3),
and it sends a dense subset of $X_T$ to a dense subset of $\rho_0(X_T)$ by {prf:ref}`thm-continuity-criteria`. Since $\rho_0(X_T)=X_T^+$ by
{prf:ref}`prop-halves-of-two-sided-sequences`(3), the periodic points are dense in $X_T^+$.
:::

Condition (b) says that the action of the monoid $\mathbb{N}$ on $X_T$ by the powers $\sigma^n$ is topologically transitive in the sense of
{prf:ref}`def-minimal-action`. The action of the group $\mathbb{Z}$ on $X_T$ can be topologically transitive although $T$ is not
irreducible, as {prf:ref}`ex-markov-shifts`(2) shows. The hypothesis on the letters cannot be omitted. For the matrix of
{prf:ref}`ex-markov-shifts`(3) each of the spaces $X_T$ and $X_T^+$ has only one point, so that (b) and (c) hold, but the matrix is not
irreducible.

(sec-finite-type-examples)=
## Examples

:::{prf:example} Transition matrices with two letters
:label: ex-markov-shifts

Let $A=\{0,1\}$, and let the rows and the columns of the matrices be indexed by $0$ and $1$ in this order. Let $N_n$ be the number of the
admissible words with $n+1$ letters.

1. For $T=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ the set $X_T$ is the golden mean shift of {prf:ref}`ex-subshifts`(1). The matrix is
   irreducible. We have $N_0=2$, $N_1=3$, and $N_{n+2}=N_{n+1}+N_n$. The number $\operatorname{tr}(T^n)$ of the periodic points of period
   $n$ is $1$ for $n=1$, it is $3$ for $n=2$, and it satisfies the same recursion. The zeta function of the shift is $\frac1{1-z-z^2}$.
1. For $T=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ the set $X_T$ consists of the two constant sequences and of the sequences $\sigma_mx$ with
   $m\in\mathbb{Z}$, where $x_n=0$ for $n<0$ and $x_n=1$ for $n\geq0$. The matrix is not irreducible, but for all nonempty open sets
   $V,V'\subseteq X_T$ there is $n\in\mathbb{Z}$ with $\sigma_n(V)\cap V'\neq\varnothing$. The periodic points of the shift are not dense in
   $X_T$.
1. For $T=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ the sets $X_T$ and $X_T^+$ contain only the sequence of zeros, but $N_n=2$ for every $n$.
:::

:::{prf:proof}
(1) There are paths of positive length between any two letters, since $1\to0$, $0\to1$, and $0\to0$ are arrows. The matrix satisfies
$T^2=T+1$, and so $T^{n+2}=T^{n+1}+T^n$. The sum of the entries is $2$ for $T^0$ and $3$ for $T$, and the traces of $T$ and $T^2$ are $1$
and $3$. The statements on the numbers follow with {prf:ref}`cor-number-of-admissible-words` and {prf:ref}`thm-periodic-points-and-traces`.
The determinant of $1-zT$ is $(1-z)-z^2$.

(2) After a $1$ only $1$ can follow, which gives the description of $X_T$. There is no path from $1$ to $0$. The sequences $\sigma_mx$
converge to the constant sequence $1$ for $m\to\infty$ and to the constant sequence $0$ for $m\to-\infty$. So every nonempty open set
contains some $\sigma_mx$. If $\sigma_mx\in V$ and $\sigma_{m'}x\in V'$, then $\sigma_n(V)$ meets $V'$ for $n=m'-m$. The set of all
$y\in X_T$ with $y_{-1}=0$ and $y_0=1$ is open, and its only element is $x$, which is not periodic.

(3) The letter $1$ has no successor. So it does not occur in a sequence of $X_T$ or $X_T^+$, and the admissible words with $n+1$ letters are
the word of $n+1$ zeros and the word of $n$ zeros followed by $1$.
:::

:::{prf:example} The even shift is not of finite type
:label: ex-even-shift

The even shift of {prf:ref}`ex-subshifts`(2) is not of finite type. It is the image of the golden mean shift, which is of finite type, under
the continuous map $\psi\colon\{0,1\}^{\mathbb{Z}}\to\{0,1\}^{\mathbb{Z}}$ with $\psi(x)_n=1$ if $x_n=x_{n+1}=0$ and with $\psi(x)_n=0$
otherwise. This map commutes with the shift.
:::

:::{prf:proof}
Let $X$ be the even shift. Suppose that it is of finite type. By {prf:ref}`prop-finite-type-and-words` it has a window $U=\{0,\dots,N-1\}$
with $N\geq1$. Let $x\in\{0,1\}^{\mathbb{Z}}$ be the sequence with $x_0=x_{2N}=1$ and with $x_n=0$ for all other $n$. Let $g\in\mathbb{Z}$.
At most one of the positions $0$ and $2N$ belongs to $\{g,\dots,g+N-1\}$. So there is a sequence $y$ with at most one term equal to $1$ and
with $(\sigma_gx)|_U=y|_U$. Then $y\in X$ and $(\sigma_gx)|_U\in L_U(X)$. Since $U$ is a window, we get $x\in X$. But there are $2N-1$ zeros
between the two successive ones of $x$, and this number is odd.

Each term of $\psi(x)$ depends only on two terms of $x$, so $\psi$ is continuous by {prf:ref}`prop-product-continuity`(1), and clearly
$\psi\circ\sigma=\sigma\circ\psi$. Let $x$ be in the golden mean shift, and let $i<j$ be such that $\psi(x)_i=\psi(x)_j=1$ and $\psi(x)_n=0$
for $i<n<j$. Then $x_{i+1}=x_j=0$, and two consecutive terms among $x_{i+1},\dots,x_j$ are always different. So the number $j-i$ of these
terms is odd, and $\psi(x)$ has the even number $j-i-1$ of zeros between $i$ and $j$. Hence $\psi(x)\in X$.

Conversely let $y\in X$. If $y$ has no term equal to $1$, then $y=\psi(x)$ for the sequence $x$ with $x_n=1$ exactly for even $n$. Otherwise
let $x_n=x_{n+1}=0$ whenever $y_n=1$. If $i<j$ are the positions of two successive ones of $y$, then $j-i$ is odd, and we can choose
$x_{i+1},\dots,x_j$ such that zeros and ones alternate and such that the first and the last term are $0$. If $y$ has a last one at $i$, then
let zeros and ones alternate in $x_{i+1},x_{i+2},\dots$, beginning with $0$. If $y$ has a first one at $j$, then let zeros and ones
alternate in $\dots,x_{j-1},x_j$, ending with $0$. Then $x$ is in the golden mean shift, and $\psi(x)=y$.
:::

So the image of a subshift of finite type under a continuous map that commutes with the shift need not be of finite type. Over finite
alphabets the images of subshifts of finite type under such maps are called sofic shifts.

:::{prf:example} Colourings of Cayley graphs
:label: ex-colourings-of-cayley-graphs

Let $\Gamma$ be a group, let $S\subseteq\Gamma$ be finite, and let $A$ be a finite nonempty set. The set $X$ of all colourings
({prf:ref}`def-graph-colouring`) of the Cayley graph $\operatorname{Cay}(\Gamma,S)$ ({prf:ref}`def-cayley-graph`) with colours in $A$ is a
subshift of finite type of $A^\Gamma$. For $\Gamma=\mathbb{Z}^2$, $S=\{(1,0),(0,1)\}$, and $|A|=2$ it has exactly two elements.
:::

:::{prf:proof}
Two different elements of $\Gamma$ are adjacent if and only if they are $g$ and $gs$ for some $g\in\Gamma$ and $s\in S\setminus\{1\}$. So
$X=X_P$, where $P$ is the finite set of the constant maps from $\{1,s\}$ to $A$ with $s\in S\setminus\{1\}$. In the second case let
$A=\{0,1\}$. A colouring $x$ satisfies $x(m+1,n)=x(m,n+1)=1-x(m,n)$. So it is determined by $x(0,0)$, and $x(m,n)\equiv x(0,0)+m+n$ modulo
$2$. Both maps of this kind are colourings.
:::

% history

The two-sided sequences by which Morse described geodesics on surfaces of negative curvature in 1921 form a subshift of finite type: they
are sequences of finitely many symbols, and the only condition is that no symbol is followed by its inverse (p. 90 of
{cite}`Morse1921Recurrent`). Morse and Hedlund's paper of 1938 calls this the restriction of inverses. It treats more generally the
sequences all of whose blocks are admissible, for sets of blocks that satisfy four conditions (pp. 822–823 of {cite}`MorseHedlund1938`).
Coven and Nitecki remark that the rules for admissible blocks in this paper appear to be of finite type, but that the four conditions
exclude much more (p. 233 of {cite}`CovenNitecki2008`). In 1948 Shannon described the sequences of symbols that can be sent through a
channel by a graph, whose vertices are the finitely many states of the channel and whose lines are the symbols that are possible in a state.
The symbols may have different durations. A theorem of this paper says that the exponential growth rate of the number of the possible
sequences of a given duration is the logarithm of the largest real root of an equation with a determinant (Section 1 and Theorem 1, pp.
382–384 of {cite}`Shannon1948`).

Parry introduced the sequences of {prf:ref}`def-topological-markov-shift` in 1964, together with a measure, under the name intrinsic Markov
chain. The paper considers one-sided sequences over a finite set and a probability measure on them. A matrix with entries $0$ and $1$
records which pairs of letters have positive probability (Definitions 1, 3, and 7, pp. 55–56 of {cite}`Parry1964`). If the measure is
intrinsically Markovian and transitive of order one, then the words of a given length with positive probability are counted by the powers of
this matrix, and the exponential growth rate of their number is proved to be the logarithm of the greatest eigenvalue of the matrix (Theorem
7, p. 63 of {cite}`Parry1964`). Parry and Pollicott refer to this paper for the introduction of shifts of finite type, and they note that
the Russian school preferred the name topological Markov chain (p. 18 of {cite}`ParryPollicott1990`).

The term subshift of finite type is in Smale's survey of 1967. There it denotes the set of all two-sided sequences over a finite set that
contain none of finitely many blocks; a subshift is required to have dense periodic points (pp. 786–787 of {cite}`Smale1967`). The survey
also contains the zeta function of a diffeomorphism (p. 764 of {cite}`Smale1967`). It follows a paper of Artin and Mazur of 1965, which
counts the isolated periodic points of a map (pp. 3 and 5 of the Russian translation of {cite}`ArtinMazur1965`). Smale states the theorem of
Lanford that the zeta function of a subshift of finite type is rational (Theorem 9.5, p. 787 of {cite}`Smale1967`). In a paper of 1970,
which we have not seen, Bowen and Lanford described these subshifts by matrices with entries $0$ and $1$ and proved the formula of
{prf:ref}`thm-zeta-function-of-markov-shifts` for two-sided sequences {cite:p}`BowenLanford1970`. This is reported by Williams, who adds
that the idea of the matrix goes back to Parry (p. 439 of {cite}`Williams1971Symbol`).

The space of the two-sided sequences of a matrix with entries $0$ and $1$ is defined in this form in Williams's paper of 1971, which studies
when two such spaces are homeomorphic by a map that commutes with the shift (p. 440 of {cite}`Williams1971Symbol`). Marcus's survey contains
the passage from an arbitrary subshift of finite type of two-sided sequences to a topological Markov shift (p. 434 of {cite}`Marcus2023`).
It works with the sequences of the edges of a digraph instead of the sequences of its vertices, and it counts words and periodic points in
this form (pp. 436–437 of {cite}`Marcus2023`). It states that the space of the edge sequences of a finite digraph in which edges enter and
leave every vertex is irreducible if and only if there are paths from every vertex to every vertex. Irreducible means here that for any two
words $u$ and $w$ of the space there is a word $v$ such that $uvw$ is a word of the space (p. 434 of {cite}`Marcus2023`). The survey derives
from a cycle in the digraph that a subshift of finite type of two-sided sequences is not empty if and only if it contains a periodic point
(p. 449 of {cite}`Marcus2023`). It also contains the even shift (pp. 431 and 433–434 of {cite}`Marcus2023`) and the sofic shifts (pp.
434–435 of {cite}`Marcus2023`).

For arbitrary groups, subshifts of finite type and their windows are treated in the exercises of the book of Ceccherini-Silberstein and
Coornaert, where a window is called a memory set (Exercise 1.24 of {cite}`CeccheriniSilbersteinCoornaert2010`). The characterisation by
decreasing sequences is called well known for finite alphabets in a paper of Ceccherini-Silberstein, Coornaert, and Phung, who prove an
analogue over countable groups for linear subshifts whose alphabet is a vector space of finite dimension (Introduction and Theorem 1.1 of
{cite}`CeccheriniSilbersteinCoornaertPhung2022`).

The tilings of the plane by translates of finitely many given unit squares with coloured edges, in which the vertices of the squares have
integer coordinates and abutting edges have the same colour, form a subshift of finite type over the group $\mathbb{Z}^2$. Wang asked whether
there is a method to decide which finite sets of squares admit such a tiling (p. 177 of {cite}`Robinson1971`). Berger proved in a memoir of 1966
that there is none (Corollary 4-1, p. 36 of {cite}`Berger1966`). The memoir reports that Moore and Wang had shown, in unpublished notes, that
there would be such a method if every finite set of squares that admits tilings of the plane admitted a periodic one (p. 3 of
{cite}`Berger1966`), and it gives a finite set of squares that admits tilings of the plane but no periodic ones (Theorem 3-7, p. 27 of
{cite}`Berger1966`). It has $20426$ squares, most of which occur in no tiling (p. 12 of {cite}`Berger1966`); Robinson reduced the number of the
squares in such a set to $52$ (pp. 178 and 180 of {cite}`Robinson1971`). So {prf:ref}`cor-zeta-functions-of-finite-type`(2) fails over
$\mathbb{Z}^2$: a nonempty subshift of finite type need not contain a configuration with a finite orbit. Moreover, no algorithm decides whether
finitely many forbidden patterns define a nonempty subshift over $\mathbb{Z}^2$ (pp. 448–449 of {cite}`Marcus2023`).

% formalisation-note

The formalisation links on this page point to Tau Ceti. The topological Markov shifts of a relation on an arbitrary alphabet are defined in
the directory `TauCeti/Dynamics/SymbolicDynamics` (by the Tau Ceti contributors), the one-sided ones in `FiniteType.lean`, and the two-sided
ones in `FiniteType/TwoSided.lean`. These files contain the results on admissible words, on the extension of words, on the two halves of a
two-sided sequence, and on the number of admissible words. The last one rests on the sum of the path weights of a matrix in
`TauCeti/LinearAlgebra/Matrix/PathWeight.lean`. The entries and the traces of the powers of a matrix are written as sums over words in
`TauCeti/LinearAlgebra/Matrix/Trace/Pow.lean`. {prf:ref}`lem-traces-of-powers-and-determinant` is in
`TauCeti/LinearAlgebra/Matrix/Charpoly/Zeta.lean`, where it is proved for matrices over any commutative algebra over the rational numbers.
The zeta function of a family of periodic orbits is in the directory `TauCeti/RingTheory/NovikovSeries/OrbitZeta`. It is defined in
`Basic.lean`, and `FixedPoint.lean` writes its logarithm as a sum over the periodic points of a map. The logarithm of the zeta function of
the one-sided full shift is a special case of a result on weighted words in `ReturnWord.lean`. The matrices of
{prf:ref}`ex-markov-shifts`(1) and (3), and the one-sided shift in (3), are in `TauCeti/Examples/Dynamics/Entropy/FiniteType.lean`.
Subshifts of finite type over a monoid are defined neither in Mathlib nor in Tau Ceti. The number of periodic points of a topological Markov
shift, its zeta function for an arbitrary matrix, the passage from subshifts of finite type to topological Markov shifts, and the criterion
for transitivity are not in these files.
