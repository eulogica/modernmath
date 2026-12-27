(sec-hales-jewett-theorem)=
# The Hales–Jewett theorem

The Hales–Jewett theorem says that, whenever the words of a given length over a finite alphabet
are coloured with a given number of colours, all words of some combinatorial line have the same
colour, provided that the words are long enough. A combinatorial line consists of the words that are
obtained from a pattern such as $1v3v$ when each letter of the alphabet is written in the places of
the variable $v$; for the alphabet $\{1,2,3\}$ these are the words $1131$, $1232$, and $1333$. The words
of length two over this alphabet are the squares of the board of noughts and crosses, and the
combinatorial lines are the rows, the columns, and one of the two diagonals. The theorem implies van der
Waerden's theorem on arithmetic progressions.

This page contains the following statements.

* {prf:ref}`def-combinatorial-line`: variable words, combinatorial lines, and combinatorial
  subspaces.
* {prf:ref}`ex-combinatorial-lines`: the lines of the plane over three letters, and the number of
  lines in general.
* {prf:ref}`prop-combinatorial-lines`: basic properties, and lines over an alphabet of words.
* {prf:ref}`thm-hales-jewett`: the Hales–Jewett theorem.
* {prf:ref}`thm-hales-jewett-multidimensional`: the version for combinatorial subspaces.
* {prf:ref}`cor-homothetic-copies`: homothetic copies of a finite set in a commutative
  semigroup.
* {prf:ref}`thm-van-der-waerden`: van der Waerden's theorem.
* {prf:ref}`ex-no-infinite-progression`: there need not be an infinite progression.
* {prf:ref}`rem-noughts-and-crosses`: noughts and crosses in many dimensions.

The theorem is proved by induction on the number of letters. For a fixed alphabet the proof constructs
more and more lines that meet in one word and, apart from this word, have pairwise different colours. The
number of colours is finite, so this must come to an end, and it ends with a line of one colour. The version for
subspaces follows from the theorem for lines over an alphabet of words. [Hindman's theorem](#sec-hindman-theorem) is another theorem on finite colourings of semigroups.

On this page a *colouring* of a set $X$ with a set $K$ of colours is a map $c\colon X\to K$, and a
set $Y\subseteq X$ is *monochromatic* for $c$ if $c$ is constant on $Y$. For sets $A$ and $I$ the
elements of $A^I$ are the maps from $I$ to $A$, and $A^n=A^{\{1,\dots,n\}}$ is the set of the words of
length $n$ over the alphabet $A$. If $I$ and $I'$ are disjoint, $A^{I\cup I'}$ is identified with
$A^I\times A^{I'}$; in particular $A^{m+n}$ is identified with $A^m\times A^n$.

:::{prf:definition} Combinatorial lines and subspaces
:label: def-combinatorial-line

Let $A$, $I$, and $J$ be sets with $A\cap J=\emptyset$. A *variable word* over $A$, with places $I$ and
variables $J$, is a map $w\colon I\to A\cup J$ such that every $j\in J$ is equal to $w(i)$ for at least one
$i\in I$. For $x\in A^J$ let $w(x)\in A^I$ be the element that is obtained when $x_j$ is written in
the places of each variable $j$, that is,

$$
w(x)_i=
\begin{cases}
w(i)&\text{if }w(i)\in A,\\
x_j&\text{if }w(i)=j\in J.
\end{cases}
$$

The set $\{w(x):x\in A^J\}$ is a *combinatorial subspace* of $A^I$. If $J$ has $m$ elements, it is
a subspace of *dimension* $m$. If there is only one variable, $J=\{v\}$, we write $w(a)$ for the
element of $A^I$ that is obtained when $a\in A$ is written in the places of $v$, and
$\{w(a):a\in A\}$ is a *combinatorial line* of $A^I$.
:::

:::{prf:example} Lines
:label: ex-combinatorial-lines

There are $(k+1)^n-k^n$ variable words of length $n$ in one variable $v$ over an alphabet with $k$
letters, because $k^n$ of the maps from $\{1,\dots,n\}$ to $A\cup\{v\}$ do not take the value $v$. If
$k\geq2$, different variable words have different lines
({prf:ref}`prop-combinatorial-lines`), so this is the number of the combinatorial lines of $A^n$.
For $A=\{1,2,3\}$ and $n=2$ there are seven lines. The variable words $1v$, $2v$, and $3v$ and the variable
words $v1$, $v2$, and $v3$ give the rows and the columns, and $vv$ gives the diagonal
$\{11,22,33\}$. The other diagonal $\{13,22,31\}$ is not a combinatorial line.
:::

:::{prf:proposition} Basic properties of variable words
:label: prop-combinatorial-lines

Let $A$, $I$, and $J$ be sets with $A\cap J=\emptyset$, and let $w$ be a variable word over $A$ with places $I$
and variables $J$.

1. The map $x\mapsto w(x)$ from $A^J$ to $A^I$ is injective.
1. Suppose that $A$ has at least two elements. If $w'$ is a variable word over $A$ with places $I$ and
   variables $J$, and $w'(x)=w(x)$ for every $x\in A^J$, then $w'=w$. If there is only one variable, this
   holds already if $\{w'(a):a\in A\}=\{w(a):a\in A\}$.
1. Let $I'$ be a set with $I\cap I'=\emptyset$. Every map $w''\colon I\cup I'\to A\cup J$ whose
   restriction to $I$ is $w$ is a variable word. In particular, if
   $b\in A^{I'}$, then $\{(w(x),b):x\in A^J\}$ is a combinatorial subspace of $A^{I\cup I'}$.
1. Let $u$ be a variable word over the alphabet $A^J$ with places $I$ and one variable $v$. The map
   $\widehat{u}\colon I\times J\to A\cup J$ with $\widehat{u}(i,j)=u(i)_j$ if $u(i)\in A^J$ and
   $\widehat{u}(i,j)=j$ if $u(i)=v$ is a variable word over $A$ with variables $J$. If $(A^J)^I$ is
   identified with $A^{I\times J}$, then $u(x)=\widehat{u}(x)$ for every $x\in A^J$. So every combinatorial
   line of $(A^J)^I$ is a combinatorial subspace of $A^{I\times J}$ with variables $J$.
:::

:::{prf:proof}
(1) Let $x,y\in A^J$ with $x_j\neq y_j$, and let $i\in I$ with $w(i)=j$. Then
$w(x)_i=x_j\neq y_j=w(y)_i$.

(2) Let $i\in I$. If $w(i)=a\in A$, then $w(x)_i=a$ for all $x$. If $w(i)=j\in J$, then $w(x)_i=x_j$
takes all values in $A$, and for $j'\neq j$ there is $x\in A^J$ with $x_{j'}\neq x_j$. Since $A$ has at
least two elements, these cases can be told apart by the values $w(x)_i$ for $x\in A^J$, so $w(i)$ is
determined by them. If there is only one variable, the set of the values $w(a)_i$ for $a\in A$ has one
element if $w(i)\in A$, and then this element is $w(i)$; and it is equal to $A$ if $w(i)=v$. So $w$ is
determined by the set $\{w(a):a\in A\}$.

(3) Every $j\in J$ is a value of $w$, and hence of $w''$.

(4) There is $i\in I$ with $u(i)=v$, and then $\widehat{u}(i,j)=j$ for every $j\in J$. So $\widehat{u}$ is a
variable word. For $x\in A^J$ the component of $u(x)$ with the index $(i,j)$ is $u(i)_j$ if
$u(i)\in A^J$, and $x_j$ if $u(i)=v$. This is the component of $\widehat{u}(x)$.
:::

:::{prf:theorem} Hales–Jewett theorem
:label: thm-hales-jewett

Let $A$ be a finite set and $r\geq1$. There is $n\geq1$ such that for every $N\geq n$ and every colouring of
$A^N$ with $r$ colours there is a monochromatic combinatorial line of $A^N$.
:::

:::{prf:proof}
If $A$ has at most one element, take $n=1$: for every $N\geq1$ the variable word with $v$ in all places
gives a line with at most one element. If $A$ is not empty, it suffices to find $n$ such that every
colouring of $A^n$ with $r$ colours has a monochromatic combinatorial line. Indeed, let $N>n$, let
$c$ be a colouring of $A^N$ with $r$ colours, and let $b\in A^{N-n}$. If the line of $w$ is monochromatic
for the colouring $x\mapsto c(x,b)$ of $A^n$, the line $\{(w(a),b):a\in A\}$ is monochromatic for $c$
({prf:ref}`prop-combinatorial-lines`).

We use induction on the number of elements of $A$. Suppose that $A$ has at least two elements and that the
theorem holds, for every number of colours, for alphabets with fewer elements. Let $K$ be a set of $r$
colours, let $z\in A$ and $A'=A\setminus\{z\}$. For a colouring $c\colon A^n\to K$ we say that the
variable words $w_1,\dots,w_s$ of length $n$ over $A$, in one variable, are *focused* at $f\in A^n$ if

* $w_j(z)=f$ for every $j\in\{1,\dots,s\}$;
* for every $j$ the set $\{w_j(a):a\in A'\}$ is monochromatic, of a colour $k_j$, and the colours
  $k_1,\dots,k_s$ are pairwise different.

We show by induction on $s$ that for every $s\in\{0,\dots,r\}$ there is $n_s\geq1$ such that every
colouring $c\colon A^{n_s}\to K$ has a monochromatic combinatorial line or $s$ variable words that are
focused at some $f$. For $s=r$ this proves the theorem with $n=n_r$. Indeed, $r$ different colours
$k_1,\dots,k_r$ are all the colours, so $c(f)=k_j$ for some $j$, and the line of $w_j$ is monochromatic,
since $f=w_j(z)$.

For $s=0$ take $n_0=1$; there is nothing to show. Let $s<r$ and suppose that $n=n_s$ has been found. The set
$K^{A^n}$ of the maps from $A^n$ to $K$ is finite. By the induction hypothesis on alphabets there is $m\geq1$
such that every colouring of $A'^m$ with the colours $K^{A^n}$ has a monochromatic combinatorial line. Put
$n_{s+1}=m+n$, and let $c\colon A^m\times A^n\to K$ be a colouring. By the choice of $m$ there are a variable
word $u$ of length $m$ over $A'$ and a map $c_0\colon A^n\to K$ with

$$
c(u(a),y)=c_0(y)\quad\text{for all }a\in A'\text{ and }y\in A^n.
$$

We regard $u$ as a variable word over $A$, and apply the choice of $n$ to the colouring $c_0$. If there is
a variable word $w$ of length $n$ whose line is monochromatic for $c_0$, choose $a'\in A'$. Then the line
$\{(u(a'),w(a)):a\in A\}$ is monochromatic for $c$. Otherwise there are variable words
$w_1,\dots,w_s$ that are focused at some $f\in A^n$ for $c_0$, with the colours $k_1,\dots,k_s$. We have
$c_0(f)\neq k_j$ for every $j$, because otherwise the line of $w_j$ would be monochromatic for $c_0$.
We take the same variable $v$ in all these words and consider the variable words $(u,w_1),\dots,(u,w_s)$ and
$(u,f)$ of length $m+n$ ({prf:ref}`prop-combinatorial-lines`). For $a=z$ they all give
$(u(z),f)$. For $a\in A'$ we have $c(u(a),w_j(a))=c_0(w_j(a))=k_j$ and $c(u(a),f)=c_0(f)$. So these
$s+1$ variable words are focused at $(u(z),f)$ for $c$.
:::

:::{prf:theorem} Multidimensional Hales–Jewett theorem
:label: thm-hales-jewett-multidimensional

Let $A$ be a finite set, $m\geq1$, and $r\geq1$. There is $n\geq1$ such that for every $N\geq n$ and every
colouring of $A^N$ with $r$ colours there is a monochromatic combinatorial subspace of $A^N$ of dimension
$m$.
:::

:::{prf:proof}
Let $J$ be a set with $m$ elements and $A\cap J=\emptyset$. By {prf:ref}`thm-hales-jewett`, applied
to the alphabet $A^J$, there is $p\geq1$ such that every colouring of $(A^J)^p$ with $r$ colours has a
monochromatic combinatorial line. By {prf:ref}`prop-combinatorial-lines` this line is a
combinatorial subspace of $A^{\{1,\dots,p\}\times J}$ of dimension $m$. So $n=pm$ has the required property
for $N=n$. For $N>n$ it follows as in the proof of {prf:ref}`thm-hales-jewett`, if $A$ is not empty. If
$A$ is empty, the empty set is a combinatorial subspace of dimension $m$ of $A^N$ for every
$N\geq m$, and it is monochromatic.
:::

:::{prf:corollary} Homothetic copies of a finite set
:label: cor-homothetic-copies

Let $H$ be a commutative semigroup, written additively, $S\subseteq H$ a nonempty finite set, and
$c$ a colouring of $H$ with finitely many colours. There are $b\in H$ and an integer $d\geq1$ such that the
set $\{b+ds:s\in S\}$ is monochromatic.
:::

:::{prf:proof}
Let $s_0\in S$. By {prf:ref}`thm-hales-jewett`, applied to the alphabet $S$, there is $n\geq1$ such that the
colouring $x\mapsto c(s_0+x_1+\dots+x_n)$ of $S^n$ has a monochromatic combinatorial line. Let $w$ be its
variable word, $d\geq1$ the number of the places of the variable, and $b$ the sum of $s_0$ and of the letters
in the other places. The sum of $s_0$ and of the letters of $w(s)$ is $b+ds$, for every $s\in S$.
:::

:::{prf:theorem} Van der Waerden's theorem
:label: thm-van-der-waerden

1. For all integers $k,r\geq1$ there is $N\geq1$ such that for every colouring of $\{1,\dots,N\}$ with
   $r$ colours there are integers $b,d\geq1$ for which the arithmetic progression
   $b,b+d,\dots,b+(k-1)d$ lies in $\{1,\dots,N\}$ and is monochromatic.
1. If the set of the positive integers is the union of finitely many sets $A_1,\dots,A_r$, one of them
   contains arithmetic progressions of every finite length.
:::

:::{prf:proof}
(1) Let $A=\{1,\dots,k\}$. By {prf:ref}`thm-hales-jewett` there is $n\geq1$ such that every colouring of
$A^n$ with $r$ colours has a monochromatic combinatorial line. Put $N=kn$, and let $c$ be a colouring of
$\{1,\dots,N\}$ with $r$ colours. The numbers $x_1+\dots+x_n$ with $x\in A^n$ lie in $\{1,\dots,N\}$. Let
$w$ be the variable word of a line that is monochromatic for the colouring $x\mapsto c(x_1+\dots+x_n)$ of
$A^n$. Let $d\geq1$ be the number of the places of the variable, and let $b'\geq0$ be the sum of the letters in
the other places. The sum of the letters of $w(a)$ is $b'+da$, for $a\in\{1,\dots,k\}$. So the assertion holds
with $b=b'+d$.

(2) Colour every positive integer $x$ with the smallest $i$ such that $x\in A_i$. By (1) there is for every
$k\geq1$ a number $i(k)\in\{1,\dots,r\}$ such that $A_{i(k)}$ contains an arithmetic progression of length
$k$. Some $i$ is equal to $i(k)$ for infinitely many $k$. A progression of length $k$ contains progressions of
every smaller length, so $A_i$ contains arithmetic progressions of every finite length.
:::

:::{prf:example} No infinite progression
:label: ex-no-infinite-progression

In the second part of {prf:ref}`thm-van-der-waerden` the length cannot be infinite. For
$n\in\mathbb{N}$ let $B_n=\{x:2^n\leq x<2^{n+1}\}$, and divide the positive integers into the union of the
$B_n$ with $n$ even and the union of the $B_n$ with $n$ odd. Let $b,d\geq1$. If $2^n\geq d$ and $2^n>b$, then
$B_n$ contains a term of the progression $b,b+d,b+2d,\dots$, because $B_n$ consists of $2^n\geq d$
consecutive integers greater than $b$. So the progression meets both classes.
:::

:::{prf:remark} Noughts and crosses
:label: rem-noughts-and-crosses

Consider the game in which two players in turn choose points of $\{1,\dots,k\}^n$ that have
not been chosen before, and a player wins by choosing all $k$ points of a straight line. For $k=3$ and $n=2$
this is noughts and crosses, also called tic-tac-toe. Every combinatorial line is a straight line, so by
{prf:ref}`thm-hales-jewett`, with two colours, the game cannot end in a draw if $n$ is large enough for
the given $k$. It follows that the first player can force a win: one of the
players can, and if it were the second one, the first player could begin with an arbitrary move and then
follow the strategy of the second player, since an additional point is never a disadvantage.
:::

% history

In 1927 van der Waerden proved the theorem on arithmetic progressions {cite:p}`VanDerWaerden1927`. The question had been
proposed in Göttingen, for a division of the positive integers into two sets, and van der Waerden answered it by
proving the statement on finite intervals, as Hales and Jewett report (Section 2 of {cite}`HalesJewett1963`).

Hales and Jewett found the theorem on words in 1963, in a paper on games in which the players try to occupy all points of
a line {cite:p}`HalesJewett1963`. They derived from it {prf:ref}`cor-homothetic-copies`, the theorem of van der Waerden,
and the results of {prf:ref}`rem-noughts-and-crosses` on noughts and crosses. Their proof is by induction on the number
of letters and, for a fixed alphabet, on the number of colours. Hindman and Strauss deduce the theorem from the algebra
of the ultrafilters on the semigroup of all words (Corollary 14.8 of {cite}`HindmanStrauss2012`).

Combinatorial subspaces are also called parameter sets. They are due to Graham and Rothschild, whose theorem of 1971
colours the subspaces of a given dimension in place of the words (Section 7, Theorem, p. 270 of {cite}`GrahamRothschild1971`;
Section 3.1 and Theorem 5.1 of {cite}`Promel2013`). The case of dimension $0$ is
{prf:ref}`thm-hales-jewett-multidimensional`, and they deduce the theorem of Hales and Jewett from it (Corollary 9, p. 286 of
{cite}`GrahamRothschild1971`). The statement here is that of the book of Prömel (Theorem 4.2 of {cite}`Promel2013`), and the
terminology for words is that of Dodos, Kanellopoulos, and Tyros (Sections 1 and 2 of {cite}`DodosKanellopoulosTyros2014`).

% formalisation-note

The Hales–Jewett theorem, its version for subspaces, and {prf:ref}`cor-homothetic-copies`, for
commutative monoids, are formalised in Mathlib, in the file
`Mathlib/Combinatorics/HalesJewett.lean` by David Wärn, with a proof on the same lines. The second part
of {prf:ref}`thm-van-der-waerden` follows from the corollary; the file lists the first part, for finite
intervals, as still to be done. The two examples and {prf:ref}`rem-noughts-and-crosses` are not in Mathlib.
